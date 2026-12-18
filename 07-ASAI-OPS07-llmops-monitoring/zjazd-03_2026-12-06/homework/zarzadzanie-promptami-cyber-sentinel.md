# Zarządzanie promptami w Cyber Sentinel

- Przedmiot: ASAI-OPS07 – LLMOps, ewaluacja jakości, monitoring i utrzymanie systemów AI
- Zjazd: 3 (6 grudnia 2026), temat: zarządzanie promptami
- Prowadzący: Mieczysław Suska
- Autor: Łukasz Dejko

Zamiast przejścia tutoriala Langfuse opisuję, jak zarządzam promptami we własnym projekcie
[Cyber Sentinel](https://github.com/lukaszFD/cyber-sentinel) i jak to się ma do pojęć z wykładu
(etykiety, rollback, cache, fallback, config, RBAC, audit trail).

## Kluczowe tezy

- W Cyber Sentinel prompty są w **bazie danych** (PostgreSQL), czyli w wariancie 4.3 z konspektu, a nie w kodzie workflow n8n.
  Brakujące elementy Prompt Management System (UI, wersje, diff, audyt, RBAC) dobudowałem sam: aplikacja **ai-config-ui** i triggery w bazie.
- Zmiana promptu **nie wymaga deploymentu**. Aktywacja nowej wersji w UI działa od następnego uruchomienia workflow (co minutę).
- Odpowiednik etykiety `production` to flaga `is_active`. **Dokładnie jedna** wersja jest aktywna, a pilnuje tego baza, nie aplikacja.
- Rollback = aktywacja poprzedniej wersji, tak jak w Langfuse (przeniesienie etykiety `production`).
- Langfuse świadomie **nie** wdrażam: self-hosting v3 jest za ciężki na Raspberry Pi 5, a dane (domeny z sieci domowej) nie mogą trafić do chmury.

## Trzy rodziny promptów

| Rodzina | Tabela | Workflow n8n | Rola modelu |
|---|---|---|---|
| Główny agent | `cyber_sentinel_ai.prompt_templates` | Automated Domain & IP Reputation Guard | Analityk CTI: wyjaśnia wynik reguł i może go skorygować o maks. `ai_max_deviation` |
| Deep Recon | `cyber_sentinel_ai.recon_prompt_templates` | Deep Recon | Druga opinia dla wysokich werdyktów (RDAP, crt.sh, skan strony) |
| Klasyfikator blocklist | `cyber_sentinel_ai.blocklist_prompt_templates` | Blocklist classifier | Klasyfikacja domen telemetrycznych do publicznych blocklist |

Każda tabela ma ten sam schemat:

```sql
CREATE TABLE cyber_sentinel_ai.prompt_templates (
    version       VARCHAR(20) PRIMARY KEY,   -- e.g. 1.0, 1.1, 2.0
    system_prompt TEXT NOT NULL,
    is_active     BOOLEAN NOT NULL DEFAULT FALSE,
    notes         TEXT,                      -- changelog: what changed and why
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
-- at most one active row
CREATE UNIQUE INDEX uq_prompt_templates_one_active
    ON cyber_sentinel_ai.prompt_templates (is_active) WHERE is_active;
```

Wersja startowa (seed) jest w pliku SQL w repozytorium i wgrywana przez Ansible
(`INSERT ... ON CONFLICT (version) DO NOTHING`), więc nowa instalacja zawsze ma działający prompt.
Kolejne wersje powstają już w UI.

## Cykl życia wersji promptu

```mermaid
flowchart LR
    A[Aktywna wersja 1.1] -->|Kopiuj| B[Szkic 1.2<br/>is_active = false]
    B -->|Edycja + podgląd<br/>z podstawionymi zmiennymi| B
    B -->|Diff z 1.1| C{Placeholdery OK?}
    C -->|nie| B
    C -->|tak| D[Aktywuj 1.2<br/>1 transakcja: 1.1 off, 1.2 on]
    D --> E[n8n: następny run<br/>czyta aktywną wersję]
    D -.->|problem na produkcji| F[Rollback:<br/>aktywuj 1.1]
```

1. **Kopia.** Nowa wersja zawsze powstaje jako kopia istniejącej (domyślnie aktywnej). UI sam proponuje kolejny numer (`1.1` → `1.2`), a w `notes` wpisuje „Na bazie 1.1”.
2. **Szkic.** Nowa wersja ma `is_active = false`, więc produkcja jej nie widzi. Można ją dowolnie edytować i usuwać.
3. **Podgląd.** UI renderuje prompt z podstawionymi zmiennymi (`[[THREAT_SCALE]]` z tabeli poziomów zagrożenia, `[[MAX_DEVIATION]]` z ustawień), czyli dokładnie to, co dostanie model.
4. **Diff.** Strona „Diff” pokazuje unified diff względem dowolnej innej wersji (odpowiednik Prompt Diff w Langfuse).
5. **Aktywacja.** Dwa `UPDATE` w jednej transakcji: stara wersja off, nowa on. Przed aktywacją UI sprawdza placeholdery:
   brak wymaganego (`[[THREAT_SCALE]]`, `[[MAX_DEVIATION]]`) lub nieznany placeholder blokuje aktywację.
6. **Rollback.** Aktywacja poprzedniej wersji, bez deploymentu i bez zmiany kodu.

## Zabezpieczenia w bazie (nie tylko w UI)

Reguły są w triggerach PostgreSQL, więc obowiązują także przy zmianach z psql czy z n8n, nie tylko z UI.

| Trigger / mechanizm | Co blokuje | Po co |
|---|---|---|
| `trg_prompt_guard` | Edycję tekstu i usunięcie **aktywnej** wersji, zmianę nazwy dowolnej wersji | Produkcyjny prompt jest niezmienny. `verdict_audit.prompt_version` odwołuje się do nazwy wersji |
| `trg_prompt_one_active` (deferred, sprawdzany przy `COMMIT`) | Stan z zerową liczbą aktywnych wersji | Razem z unikalnym indeksem: **dokładnie jedna** aktywna wersja. Workflow nie zostanie bez promptu |
| `trg_config_change_log` | – (zapisuje) | Każda zmiana promptu: kto, kiedy, stary i nowy wiersz jako JSONB |
| Fingerprint w formularzu | Nadpisanie cudzej zmiany | Jeśli ktoś zmienił wersję w międzyczasie, zapis jest odrzucany |

Takie same triggery mają tabele Deep Recon i klasyfikatora blocklist.

## Jak workflow pobiera prompt

Workflow nie ma promptu w kodzie. Na początku każdego uruchomienia węzeł `Load AI configuration` czyta jednym zapytaniem
ustawienia, skalę zagrożeń i aktywny prompt:

```sql
SELECT
    (SELECT jsonb_object_agg(key, value) FROM cyber_sentinel_ai.ai_settings) AS settings,
    (SELECT string_agg(formatted_line, E'\n' ORDER BY score)
       FROM cyber_sentinel.v_threat_scale_for_agent)                         AS threat_scale,
    p.version AS prompt_version,
    p.system_prompt
FROM (SELECT 1) AS one
LEFT JOIN cyber_sentinel_ai.prompt_templates p ON p.is_active;
```

Następnie węzeł `Build AI prompt` buduje dwie wiadomości:

| Wiadomość | Źródło | Zawartość |
|---|---|---|
| system | aktywna wersja z `prompt_templates` | rola, zasady, skala zagrożeń, limit odchylenia |
| user | dane z bieżącego uruchomienia | JSON: `observable`, `evidence` (VirusTotal, ThreatFox, URLhaus, urlscan.io, Shodan), `rule_engine` |

Instrukcje są oddzielone od danych. Dane z threat intelligence trafiają tylko do user message, a prompt mówi wprost,
że `evidence` to dane niezaufane (ochrona przed prompt injection z treści CTI i stron WWW).

Zmienne mają składnię `[[NAZWA]]` zamiast `{{nazwa}}` jak w Langfuse, bo podwójne nawiasy klamrowe zjadłby Jinja2 w Ansible.
Workflow **nie wyśle** promptu, w którym został niepodstawiony placeholder:

```js
// Refuse to send a prompt with an unresolved placeholder.
const leftover = systemMessage.match(/\[\[[A-Z_]+\]\]/);
if (leftover) {
  throw new Error(`Unresolved placeholder ${leftover[0]} in prompt version ${config.prompt_version}`);
}
```

## Atrybucja: która wersja wyprodukowała werdykt

Przy każdym werdykcie w `cyber_sentinel_ai.verdict_audit` zapisuję `prompt_version` i `ai_model`,
obok wyniku reguł, wyniku AI, powodu odchylenia i zebranych dowodów. Dzięki temu mogę porównywać wersje promptu
(odsetek błędów, jak często AI podnosi lub obniża wynik, zgodność z Deep Recon) prostym `GROUP BY prompt_version`.

## Porównanie z Langfuse (pojęcia z wykładu)

| Funkcja Langfuse | Cyber Sentinel | Ocena |
|---|---|---|
| Prompt poza kodem, edycja w UI | Tabela w PostgreSQL + strona „Prompts” w ai-config-ui | ✅ |
| Wersje | `version` + `notes` jako changelog | ✅ |
| Etykieta `production` | `is_active` (dokładnie jedna, pilnuje baza) | ✅ |
| `latest`, `staging`, własne etykiety | Brak. Szkic to po prostu nieaktywna wersja | ⚠️ jeden poziom „produkcja / reszta” |
| Rollback przez przeniesienie etykiety | Aktywacja poprzedniej wersji | ✅ |
| Prompt Diff | Strona „Diff” (unified diff, wybór wersji do porównania) | ✅ |
| Zmienne `{{var}}` + `compile()` | `[[VAR]]` podstawiane w n8n, walidacja w UI i w workflow | ✅ |
| Kompozycja (referencje do innych promptów) | Brak. Wspólne fragmenty (skala zagrożeń) pochodzą z tabeli słownikowej | ⚠️ wystarcza przy 3 promptach |
| Cache (domyślnie 60 s) | Brak cache. Prompt czytany raz na uruchomienie workflow (co minutę) | ✅ baza jest lokalna, ten sam host |
| Fallback | Prompt i baza to jeden komponent: gdy nie ma bazy, nie ma też danych do oceny. Fallback jest na poziomie **modelu**: przy błędzie LLM zapisuje się werdykt regułowy (`ai_status = 'failed'`) | ✅ inny poziom fallbacku |
| Config modelu w prompcie | Model i temperatura są w węźle n8n (`gemini-3.1-flash-lite`, `temperature 0.2`), limity w `ai_settings` | ❌ zmiana modelu wymaga edycji workflow |
| RBAC | Osobna rola bazy dla UI z minimalnymi uprawnieniami; logowanie do UI | ⚠️ jeden użytkownik, bez rozdziału „edytuje” / „promuje” |
| Audit trail (w Langfuse tylko Enterprise) | `config_change_log`: kto, kiedy, stary i nowy wiersz | ✅ za darmo, bo w bazie |
| Integracja z ewaluacją | `prompt_version` przy każdym werdykcie, zapytania SQL per wersja | ⚠️ brak replay na golden set |

## Dlaczego nie Langfuse

- **Zasoby.** Self-hosting Langfuse v3 to Web, Worker, Postgres, Redis, ClickHouse i S3, w praktyce ok. 21 GiB RAM. Nie zmieści się na Raspberry Pi 5.
- **Prywatność.** Trace'y zawierałyby domeny i adresy IP z sieci domowej, czyli historię przeglądania domowników. Wersja chmurowa odpada.
- **Jedno źródło prawdy.** Langfuse przejąłby tylko tekst promptu. Ustawienia AI, skala zagrożeń i progi zostałyby w bazie, więc konfiguracja byłaby w dwóch miejscach.
- **n8n** ma node Langfuse do pobierania promptów, ale nie ma natywnego tracingu, więc główna korzyść (tracing + eval w jednym miejscu) i tak by nie wystąpiła.

Wrócę do tematu, gdy będę potrzebował pełnego tracingu i ewaluacji. Wtedy Langfuse (albo Arize Phoenix) postawię na osobnej maszynie w sieci domowej, nie w chmurze.

## Znane luki i plan

| Luka | Ryzyko | Plan |
|---|---|---|
| Nieaktywną wersję, która była już używana, da się edytować | Werdykty z `prompt_version = '1.1'` wskazują na inny tekst niż ten, który je wyprodukował. Narusza zasadę immutable versioning z wykładu | Blokada edycji wersji występujących w `verdict_audit` albo `prompt_sha256` przy werdykcie (issue #75) |
| Nazwa modelu to stała w kodzie, ręcznie zgrana z węzłem Gemini | Zmiana modelu bez zmiany stałej daje błędną atrybucję w audycie | Model w `ai_settings`, odpowiednik `config` z Langfuse |
| Brak tokenów, latencji i kosztu per wersja promptu | Nie wiadomo, ile kosztuje nowa wersja | `api_call_log.prompt_version`, `tokens_in`, `tokens_out`, `latency_ms` (epik #72) |
| Brak testu przed aktywacją | Nowa wersja jest testowana dopiero na produkcji | Workflow „Prompt Eval”: replay zapisanych `evidence` na golden set przed aktywacją (#80, #81) |

## Odniesienie do praktyki w banku

- **Zmiana promptu to zmiana w systemie produkcyjnym.** W banku aktywacja wersji powinna przejść przez change management: kto zatwierdził, na podstawie jakich wyników testów. U mnie jest log zmian, ale brakuje kroku akceptacji.
- **Rozdział obowiązków (SoD).** Osoba, która edytuje prompt, nie powinna móc go sama wypromować na produkcję. To ta sama zasada co w PAM: rola „edytor promptów” bez prawa do aktywacji, osobna rola „release”.
- **Audit trail jest wymaganiem, nie dodatkiem.** W Langfuse audit trail jest tylko w wersji Enterprise. Trigger w bazie, który zapisuje stary i nowy stan, daje ten sam efekt bez dodatkowej licencji.
- **Niezmienność wersji** jest potrzebna do wyjaśnienia decyzji po fakcie: przy reklamacji lub kontroli trzeba pokazać dokładnie ten prompt, który wydał decyzję.

## Pytania otwarte

- Czy w organizacji z wieloma zespołami własna tabela + UI ma jeszcze sens, czy od pewnej skali Prompt Management System (Langfuse, MLflow) jest tańszy w utrzymaniu?
- Gdzie trzymać konfigurację modelu: przy prompcie (jak `config` w Langfuse) czy w osobnych ustawieniach? Model i prompt testowane są razem, więc zmiana modelu to też nowa „wersja”.
- Czy etykieta `staging` jest potrzebna, jeśli przed aktywacją będzie replay na golden set?

## Powiązania

- [OPS07 · Langfuse – tutorial krok po kroku (Prompt Management)](../Langfuse%20_%20tutorial%20krok%20po%20kroku%20_Prompt%20Management_.md) – instrukcja z zajęć
- [OPS07 · praca domowa 1: Cyber Sentinel](../../zjazd-01_2026-11-07/homework/praca-domowa-cyber-sentinel.md) – opis całego projektu
- [Cyber Sentinel × kurs – analiza powiązań](../../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – co z kursu wdrażam w Cyber Sentinel
