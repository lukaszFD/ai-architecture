# Cyber Sentinel — building bloki agenta

Rozpisanie Cyber Sentinel na klasyczne bloki budulcowe agenta AI: rdzeń, rule engine, inner memory, outer memory, baza wiedzy, narzędzia i akcje oraz orkiestracja z guardrails. Opis odpowiada głównemu workflow `Automated Domain & IP Reputation Guard` według stanu repozytorium z grudnia 2026.

![Building bloki agenta Cyber Sentinel](cyber-sentinel-building-blocks.svg)

## Orkiestracja

- Steruje n8n, nie model. Gemini jest jednym krokiem w stałym przepływie: kolejka → enrichment → rule engine → AI Agent → zapis → akcje.
- Kolejka to widok `v_pending_observables` (pary domena + IP z `dns_queries`, bez prywatnych adresów, allow-listy i par przeanalizowanych w ciągu `cache_ttl_days`) oraz funkcja `claim_next_observable()`, która pobiera jedną obserwablę pod advisory lockiem i z uwzględnieniem budżetu VirusTotal. Koordynacja przez Postgresa zamiast webhooków (odporność na słabym sprzęcie).
- Konfiguracja (progi, prompty, przełączniki) jest w bazie i edytowana w ai-config-ui, a nie w workflow.

## Rule engine

- `compute_threat_score()` w SQL liczy score 1–5 deterministycznie: VirusTotal jako źródło główne, ThreatFox jako potwierdzenie, URLhaus jako modyfikator +1, cap dla zaufanej infrastruktury.
- Progi są w `ai_settings` (`vt_low_max`, `vt_medium_max`, `vt_big_player_noise_max`, `tf_active_days`, `tf_active_vt_min`), a skala w `dic_threat_levels`.
- Wynik zawiera `rule_score` i krok po kroku `rule_trace`.

## Rdzeń

- Model: `gemini-3.1-flash-lite` przez API, w węźle AI Agent n8n (bez lokalnych modeli).
- Agent uruchamia się tylko dla obserwabli, które przejdą bramkę VirusTotal (`vt_gate_min_malicious`, domyślnie 10). Pozostałe dostają werdykt czysto regułowy (`ai_status = 'skipped'`).
- Rola agenta: wyjaśnić `rule_score` i ewentualnie zaproponować korektę o najwyżej `ai_max_deviation` (domyślnie 1) punkt, z podaniem powodu. Wynik: etykieta, podsumowanie EN, analiza PL, `proposed_score`.
- Prompt systemowy jest w `prompt_templates` (wersjonowany, jeden aktywny).

## Inner memory (krótkoterminowa, w ramach jednej analizy)

- Obserwabla z kolejki: domena, IP, liczba zapytań DNS, first/last seen. Kontekst urządzenia nie trafia do agenta.
- Evidence zebrane w danym runie: VirusTotal, Shodan InternetDB (dla każdej obserwabli, przed bramką), a po bramce ThreatFox, URLhaus i wyszukanie istniejących skanów w urlscan (search, bez submitu).
- Wynik rule engine (`rule_score`, `rule_trace`).
- Po zapisie werdyktu kontekst runu znika z n8n; trwałe kopie lądują w outer memory.

## Outer memory (długoterminowa)

- `ai_analysis_results` (werdykt, etykieta, opisy EN/PL), `verdict_audit` (rule score, final score, deviation_reason, evidence, rule_trace, `historical_match_ids`, model, wersja promptu), `threat_indicators` oraz surowe payloady CTI w `threat_data_raw` (JSONB).
- RAG-A działa: `verdict_vectors` w pgvector z embeddingami Gemini (3072 wymiary). Agent ma narzędzie `historical_verdicts` i wywołuje je raz na analizę. Brak indeksu HNSW, bo pgvector indeksuje najwyżej 2000 wymiarów; przy wolumenie homelabu wystarcza exact scan.
- Zapis robi workflow po każdym werdykcie, nie decyzja agenta.
- Retencja: pg_cron usuwa partycje starsze niż 3 miesiące, ale tylko w `dns_queries`, `network_events` i `threat_indicators`. Werdykty, audyt i wektory nie są partycjonowane.
- Docelowo: feedback analityka i decyzje verdict review / auto-unblock.

## Baza wiedzy (planowana)

- RAG-B: MITRE ATT&CK i MalwareBazaar w tym samym Postgresie, importowane automatycznie.
- Sentinel Engram (Vertex Synapse) przez MCP jako graf CTI z relacjami. Engram będzie też zasilany werdyktami Cyber Sentinel i blocklistami, więc nie jest wyłącznie źródłem tylko do odczytu.
- Docelowo: Sentinel Codex / News Radar jako świeży kontekst o kampaniach.

## Narzędzia i akcje

| Typ | Elementy |
|---|---|
| Narzędzie agenta | `historical_verdicts` (jedyne narzędzie, które agent wywołuje sam) |
| Enrichment (stałe kroki n8n) | VirusTotal (budżet 500 wywołań dziennie), Shodan InternetDB, ThreatFox, URLhaus, urlscan search |
| Akcje | Dodanie domeny do denylisty Pi-hole, gdy VirusTotal malicious ≥ `pihole_block_min_vt_malicious` (domyślnie 5) i obserwabla nie jest zaufaną infrastrukturą; alerty e-mail (green / amber / red) od `email_min_score` |
| Brak | Automatyczne odblokowanie: robi się ręcznie w Pi-hole |
| Planowane | Narzędzia Sentinel Engram, agent-chosen enrichment, agent-decided actions |

O blokadzie decyduje próg VirusTotal, nie werdykt AI. Domeny z VT 5–9 są blokowane bez udziału agenta, bo jego bramka to 10.

## Guardrails

- Sekrety w HashiCorp Vault.
- Do Gemini trafiają tylko dane, które nadają się do oceny przez zewnętrzny model (bez adresów urządzeń z sieci domowej).
- Prompt traktuje evidence jako niezaufane dane z internetu i zabrania wykonywania zawartych w nich instrukcji.
- Korekta score przez AI ograniczona do ±`ai_max_deviation`.
- Nowe prompty są wstawiane jako nieaktywne szkice i aktywowane przez człowieka w ai-config-ui; planowany agent tuningu ma działać tak samo.
- Deep Recon wysyła e-mail przy różnicy ocen, ale nie zmienia werdyktu automatycznie.
- Zmiany konfiguracji są logowane (`config_change_log`).

## Inner loop / outer loop

- **Inner loop:** pojedynczy run analizy obserwabli: enrichment → rule engine → AI Agent (z `historical_verdicts`) → zapis → akcje. Tu należą też planowane agent-chosen enrichment i agent-decided actions, bo zmieniają przebieg pojedynczego runu.
- **Outer loop (działa):** Deep Recon (ponowna ocena werdyktów od score 3 na podstawie urlscan submit, RDAP i crt.sh, z osobnym promptem Gemini), Failure Guard (wykrywa serie błędów workflow, alarmuje i potrafi zdezaktywować workflow), API Usage Monitor, Blocklist Candidates (Gemini klasyfikuje kandydatów) i Blocklist Publish.
- **Outer loop (planowany):** health agent, verdict review + auto-unblock, feedback analityka, tuning promptów i progów, retro-hunting.

## Stan dojrzałości

| Blok | Stan |
|---|---|
| Orkiestracja | Działa |
| Rule engine | Działa |
| Rdzeń | Działa |
| Inner memory | Działa |
| Outer memory | Działa: historia w tabelach i semantyczne przypominanie (RAG-A); bez feedbacku analityka |
| Narzędzia i akcje | Częściowo: agent ma jedno narzędzie; enrichment i akcje to stałe kroki workflow |
| Guardrails | Działa |
| Baza wiedzy | Planowana (RAG-B, Engram MCP) |

Dziś Cyber Sentinel jest bliżej pipeline'u z LLM niż pełnego agenta: przepływ jest stały, score liczy rule engine, a agent ma jedno narzędzie i może korygować wynik o jeden punkt. Pamięć długoterminowa już działa. Brakuje autonomii agenta (wybór narzędzi i akcji w runie) oraz bazy wiedzy.

## Powiązania

- Przedmiot: [README](../README.md)
- [GENAI02 · wykład 3: agenci AI](../../02-ASAI-GENAI02-rag-agenci/zjazd-02_2026-12-06/z_03_Agenci_ai.md) – bloki agenta z wykładu
- [OPS07 · praca domowa: Cyber Sentinel](../../07-ASAI-OPS07-llmops-monitoring/zjazd-01_2026-11-07/homework/praca-domowa-cyber-sentinel.md) – opis projektu dla LLMOps
- [SEC08 · zajęcia 3: granice zaufania](../../08-ASAI-SEC08-security-governance/zjazd-02_2026-11-21/08-zaj03-prezentacja.md) – guardrails i granice zaufania
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa powiązań kursu z backlogiem
- Cyber Sentinel [#41 Epic: Sentinel Engram](https://github.com/lukaszFD/cyber-sentinel/issues/41) – outer memory: graf CTI
- Cyber Sentinel [#42 Epic: Agentic development](https://github.com/lukaszFD/cyber-sentinel/issues/42) – kolejni agenci
- Cyber Sentinel [#83 egress proxy (intent vs evidence)](https://github.com/lukaszFD/cyber-sentinel/issues/83) – kontrola tego, co wychodzi z n8n
