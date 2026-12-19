# Cyber Sentinel — building bloki agenta

Rozpisanie Cyber Sentinel na klasyczne bloki budulcowe agenta AI: rdzeń, rule engine, inner memory, outer memory, baza wiedzy, narzędzia i akcje oraz orkiestracja z guardrails. Opis odpowiada głównemu workflow `Automated Domain & IP Reputation Guard`. Stan według [dokumentacji projektu](https://lukaszfd.github.io/cyber-sentinel/) (release v2.6.2 z 10 grudnia 2026) i gałęzi `main` z 14 grudnia 2026.

![Building bloki agenta Cyber Sentinel](cyber-sentinel-building-blocks.svg)

## Orkiestracja

- Steruje n8n, nie model. Gemini jest jednym krokiem w stałym przepływie: kolejka → enrichment → rule engine → AI Agent → zapis → akcje. Jeden run obsługuje jedną obserwablę (domena + IP), workflow uruchamia się co minutę.
- Kolejka to widok `v_pending_observables` (pary domena + IP z `dns_queries`, bez prywatnych adresów, allow-listy (Tranco i ręcznej) i par przeanalizowanych w ciągu `cache_ttl_days`, domyślnie 7) oraz funkcja `claim_next_observable()`, która pobiera jedną obserwablę i nic nie zwraca, gdy wyczerpie się budżet VirusTotal. Koordynacja przez Postgresa zamiast webhooków (odporność na słabym sprzęcie).
- Konfiguracja (progi, prompty, przełączniki, nazwa modelu) jest w bazie i edytowana w AI Config UI (`ai-config-ui`). Workflow czyta ją na początku każdego runu, nic nie jest zapisane na stałe w workflow.
- W n8n działa 7 workflow: główny, Deep Recon, Blocklist Candidates, Blocklist Publish, API Usage Monitor, Sandbox Scan i Failure Guard (opis w sekcji [Inner loop / outer loop](#inner-loop--outer-loop)).

## Rule engine

- `compute_threat_score()` w SQL liczy score 1–5 deterministycznie: VirusTotal jako źródło główne, ThreatFox jako potwierdzenie, URLhaus jako modyfikator +1, cap na 2 dla zaufanej infrastruktury bez rodziny malware w ThreatFox.
- Progi są w `ai_settings` (`vt_low_max`, `vt_medium_max`, `vt_big_player_noise_max`, `tf_active_days`, `tf_active_vt_min`), a skala w `dic_threat_levels`.
- Wynik zawiera `rule_score` i krok po kroku `rule_trace`.

## Rdzeń

- Model: Gemini przez API, w węźle AI Agent n8n (bez lokalnych modeli). Nazwa modelu ma jedno źródło: ustawienie `ai_model` (domyślnie `gemini-3.1-flash-lite`), wspólne dla trzech workflow z LLM ([#144](https://github.com/lukaszFD/cyber-sentinel/issues/144)). Parametry: temperature 0.2, do 2048 tokenów wyjścia, do 5 iteracji agenta, structured output.
- Agent uruchamia się tylko dla obserwabli, które przejdą bramkę VirusTotal (`vt_gate_min_malicious`, domyślnie 10). Pozostałe dostają werdykt czysto regułowy bez wywołania AI.
- Rola agenta: wyjaśnić `rule_score` i ewentualnie zaproponować korektę o najwyżej `ai_max_deviation` (domyślnie 1) punkt, z podaniem powodu. Wynik w stałym schemacie JSON: etykieta, podsumowanie EN, primary evidence, supporting context, analiza PL, `proposed_score`, powód odchylenia i przywołane wcześniejsze werdykty. Workflow przycina wynik do limitu bez względu na to, co zaproponuje model.
- Gdy agent zawiedzie lub zwróci niepoprawny wynik, zapisywany jest score regułowy z `ai_status = 'failed'`. Przełącznik `ai_enabled = 0` wyłącza wywołania Gemini: werdykt jest regułowy (`ai_status = 'skipped'`), alerty dalej wychodzą ([#117](https://github.com/lukaszFD/cyber-sentinel/issues/117)).
- Prompt systemowy jest w `prompt_templates` (wersjonowany, jeden aktywny). Każdy werdykt zapisuje `prompt_sha256` i model, a wersja promptu, która dała werdykty, jest zablokowana do edycji ([#75](https://github.com/lukaszFD/cyber-sentinel/issues/75)).

## Inner memory (krótkoterminowa, w ramach jednej analizy)

- Obserwabla z kolejki: domena, IP, liczba zapytań DNS, first/last seen. Kontekst urządzenia (`source_ip`) nie trafia do agenta.
- Evidence zebrane w danym runie: VirusTotal, Shodan InternetDB (dla każdej obserwabli, przed bramką), a po bramce ThreatFox, URLhaus i wyszukanie istniejących skanów w urlscan (search, bez submitu).
- Wynik rule engine (`rule_score`, `rule_trace`).
- Po zapisie werdyktu kontekst runu znika z n8n; trwałe kopie lądują w outer memory.

## Outer memory (długoterminowa)

- Tabele werdyktów: `ai_analysis_results` (werdykt, etykieta, opisy EN/PL), `verdict_audit` (rule score, final score, `proposed_score`, deviation_reason, evidence, rule_trace, `historical_match_ids`, model, wersja i `prompt_sha256` promptu), `threat_indicators` oraz surowe payloady CTI w `threat_data_raw` (JSONB).
- **RAG działa:** pamięć wektorowa `verdict_vectors` w pgvector z embeddingami Gemini (3072 wymiary). Każdy udany werdykt jest embedowany i zapisywany. Agent ma narzędzie `historical_verdicts` (wyszukiwanie podobnych werdyktów, tylko do odczytu) i wywołuje je raz na analizę. Brak indeksu HNSW, bo pgvector indeksuje najwyżej 2000 wymiarów; przy wolumenie homelabu wystarcza exact scan. Zmiana modelu embeddingów wymaga wyczyszczenia tabeli.
- Zapis robi workflow po każdym werdykcie, nie decyzja agenta.
- **Hurtownia `cyber_sentinel_dw`** ([#74](https://github.com/lukaszFD/cyber-sentinel/issues/74)): trwałe fakty do ewaluacji promptów i trendów, bez partycji i retencji. `fact_verdict` (jeden wiersz na werdykt, bez evidence JSON, z wynikiem Deep Recon), `dim_prompt` (teksty wszystkich wersji promptów z hashem), `fact_dns_daily` (tylko liczniki, bez domen i IP klientów), `fact_api_daily`, `etl_log`. Ładuje ją pg_cron (`dw_load_recent`, codziennie 02:30 UTC). Dane przetrwają reset werdyktów i retencję partycji.
- Retencja: pg_cron usuwa partycje starsze niż 3 miesiące w `dns_queries`, `threat_indicators`, `network_events`, `api_call_log` oraz w tabelach sandboxa (`url_events`, `dns_queries`). Werdykty, audyt i wektory nie są partycjonowane.
- Strona Verdicts w AI Config UI pokazuje werdykty z filtrami i statystykami per wersja promptu ([#76](https://github.com/lukaszFD/cyber-sentinel/issues/76)).
- Docelowo: kolejka ręcznej oceny werdyktów `verdict_review` w hurtowni ([#79](https://github.com/lukaszFD/cyber-sentinel/issues/79)) i feedback analityka (FP/TP) wracający do pamięci wektorowej jako potwierdzone przykłady.

## Baza wiedzy (planowana)

- Sentinel Engram ([#41](https://github.com/lukaszFD/cyber-sentinel/issues/41)): osobny projekt, który ładuje werdykty AI, aktywność DNS i blocklisty Pi-hole do grafu CTI w Vertex Synapse (z widokiem Neo4j). Czyta bazę Cyber Sentinel przez rolę tylko do odczytu (`engram_reader`) i tunel SSH, nigdy do niej nie pisze.
- Plan po stronie agenta: n8n pyta graf przez MCP (MCP Client Tool w AI Agent → Synapse Cortex `/api/v1/mcp`) o powiązaną infrastrukturę, podobne wzorce i tagi. Dostęp przez dedykowanego użytkownika tylko do odczytu, klucz API w Vault, fallback, gdy Engram jest wyłączony.
- Projekt nie ma bazy wiedzy w RAG (np. MITRE ATT&CK w Postgresie). MalwareBazaar jest używany tylko jako lookup hashy w Sandbox Scan, nie jako baza wiedzy dla agenta.

## Narzędzia i akcje

| Typ | Elementy |
|---|---|
| Narzędzie agenta | `historical_verdicts` (jedyne narzędzie, które agent wywołuje sam; tylko do odczytu) |
| Enrichment (stałe kroki n8n) | VirusTotal (budżet 500 wywołań dziennie, 4 na minutę), Shodan InternetDB, ThreatFox, URLhaus, urlscan search |
| Enrichment poza głównym runem | Deep Recon: RDAP, crt.sh, urlscan (strona); Sandbox Scan: ThreatFox, URLhaus, MalwareBazaar, urlscan |
| Akcje | Dodanie domeny do denylisty Pi-hole, gdy `pihole_block_enabled = 1`, VirusTotal malicious ≥ `pihole_block_min_vt_malicious` (domyślnie 5) i obserwabla nie jest zaufaną infrastrukturą (log w `pihole_block_log`); alerty e-mail od `email_min_score` (domyślnie 3), najwyżej jeden na werdykt |
| Brak | Automatyczne odblokowanie: robi się ręcznie w Pi-hole |
| Planowane | Narzędzia Sentinel Engram (MCP), agent-chosen enrichment, agent-decided actions z twardymi limitami ([#42](https://github.com/lukaszFD/cyber-sentinel/issues/42)) |

O blokadzie decyduje próg VirusTotal, nie werdykt AI. Domeny z VT 5–9 są blokowane bez udziału agenta, bo jego bramka to 10.

## Guardrails

- Sekrety w HashiCorp Vault (klucze API, poświadczenia, certyfikaty TLS z Vault PKI).
- Do Gemini trafiają tylko domena, jej IP, liczniki i daty zapytań DNS, evidence CTI bez surowych payloadów, wynik rule engine i podobne werdykty z pamięci. Nie trafia: urządzenie, które pytało (`source_ip`), adresy IP domowników, sekrety ani treść ruchu. AI widzi tylko obserwable powyżej bramki VT.
- Prompt traktuje evidence jako niezaufane dane z internetu i zabrania wykonywania zawartych w nich instrukcji. W Deep Recon tekst strony jest czyszczony (bez komentarzy i skryptów, URL-e zdefangowane, do 6000 znaków), a analityk nie ma narzędzi.
- Korekta score przez AI ograniczona do ±`ai_max_deviation`; przycina ją workflow, nie model.
- Nowe prompty są wstawiane jako nieaktywne szkice i aktywowane przez człowieka w AI Config UI. Aktywna i użyta wersja promptu jest tylko do odczytu; pilnują tego triggery w bazie. Planowany agent tuningu ma działać tak samo.
- AI Config UI łączy się rolą o minimalnych uprawnieniach (`ai_config_editor`), a zmiany konfiguracji są logowane (`config_change_log`).
- Deep Recon wysyła e-mail przy różnicy ocen, ale nie zmienia werdyktu automatycznie.
- Kill switch: `ai_enabled = 0` przełącza na werdykty regułowe bez wysyłania danych do Gemini. Kill criterion (np. ponad 20% `ai_status = 'failed'` przez 3 dni) jest opisany w AI Inventory jako propozycja do potwierdzenia.
- Planowane: egress proxy z allow-listą i `egress_log` ([#83](https://github.com/lukaszFD/cyber-sentinel/issues/83)) oraz golden set z przypadkami prompt injection w evidence ([#80](https://github.com/lukaszFD/cyber-sentinel/issues/80)).

## Inner loop / outer loop

- **Inner loop:** pojedynczy run analizy obserwabli: enrichment → rule engine → AI Agent (z `historical_verdicts`) → zapis → akcje. Tu należą też planowane agent-chosen enrichment i agent-decided actions, bo zmieniają przebieg pojedynczego runu.
- **Outer loop (działa):**
  - Deep Recon: co godzinę ponownie ocenia werdykty od `recon_min_score` (domyślnie 3) na podstawie urlscan, RDAP i crt.sh, z osobnym promptem Gemini.
  - Failure Guard: po 10 błędach z rzędu dezaktywuje workflow i wysyła alarm.
  - API Usage Monitor: zużycie limitów API.
  - Blocklist Candidates: Gemini klasyfikuje kandydatów.
  - Blocklist Publish: publikacja przez pull request, który człowiek merguje ręcznie.
  - Sandbox Scan: co 2 minuty sprawdza obserwable z przeglądarkowego sandboxa.
  - Nocne ładowanie hurtowni `cyber_sentinel_dw`.
- **Outer loop (planowany, [#42](https://github.com/lukaszFD/cyber-sentinel/issues/42)):**
  - health agent;
  - verdict review i auto-unblock;
  - feedback analityka;
  - tuning promptów i progów z replayem na zapisanym evidence ([#81](https://github.com/lukaszFD/cyber-sentinel/issues/81));
  - retro-hunting nowych IOC z ThreatFox w `dns_queries`.

## Stan dojrzałości

| Blok | Stan |
|---|---|
| Orkiestracja | Działa |
| Rule engine | Działa |
| Rdzeń | Działa (z kill switchem `ai_enabled`) |
| Inner memory | Działa |
| Outer memory | Działa: tabele, RAG nad historią werdyktów i hurtownia `cyber_sentinel_dw`; bez feedbacku analityka |
| Narzędzia i akcje | Częściowo: agent ma jedno narzędzie; enrichment i akcje to stałe kroki workflow |
| Guardrails | Działa; egress proxy i golden set prompt injection planowane |
| Baza wiedzy | Planowana (Sentinel Engram przez MCP) |

Dziś Cyber Sentinel jest bliżej pipeline'u z LLM niż pełnego agenta: przepływ jest stały, score liczy rule engine, a agent ma jedno narzędzie i może korygować wynik o jeden punkt. Pamięć długoterminowa z RAG nad historią werdyktów już działa, a hurtownia daje dane do ewaluacji promptów. Brakuje autonomii agenta (wybór narzędzi i akcji w runie) oraz bazy wiedzy (graf CTI w Engram).

## Powiązania

- Przedmiot: [README](../README.md)
- [GENAI02 · wykład 3: agenci AI](../../02-ASAI-GENAI02-rag-agenci/zjazd-03_2026-12-06/z_03_Agenci_ai.md) – bloki agenta z wykładu
- [OPS07 · praca domowa: Cyber Sentinel](../../07-ASAI-OPS07-llmops-monitoring/zjazd-01_2026-11-07/homework/praca-domowa-cyber-sentinel.md) – opis projektu dla LLMOps
- [SEC08 · zajęcia 3: granice zaufania](../../08-ASAI-SEC08-security-governance/zjazd-02_2026-11-21/08-zaj03-prezentacja.md) – guardrails i granice zaufania
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa powiązań kursu z backlogiem
- Cyber Sentinel [#41 Epic: Sentinel Engram](https://github.com/lukaszFD/cyber-sentinel/issues/41) – baza wiedzy: graf CTI przez MCP
- Cyber Sentinel [#42 Epic: Agentic development](https://github.com/lukaszFD/cyber-sentinel/issues/42) – kolejni agenci w outer loop
- Cyber Sentinel [#72 Epic: AI observability and evaluation](https://github.com/lukaszFD/cyber-sentinel/issues/72) – hurtownia, Verdicts, verdict review
- Cyber Sentinel [#83 egress proxy (intent vs evidence)](https://github.com/lukaszFD/cyber-sentinel/issues/83) – kontrola tego, co wychodzi z n8n
