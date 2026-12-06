# Persony interesariuszy – PGP Fenestra S.A.

- **Przedmiot:** ASAI-INT03 – Integracja systemów AI z architekturą enterprise
- **Zjazd:** 2 (21–22.11.2026), prowadzący: Marcin Makowski
- **Źródło:** `wyklad-2.pptx`, slajd 11 „Pięć person: sprzeczne interesy w firmie”; uzupełnienia ze slajdów 6–12 i z ładu architektonicznego ze zjazdu 1 (`pryncypia-i-lad-architektoniczny.md`, pkt 3.2 i 3.6)

Slajd 11 pokazuje pięć ról, które w każdym projekcie AI w PGP ciągną w inną stronę. Wszystkie pięć zasiada w **ARB** (Architecture Review Board), więc każdy ADR musi odpowiedzieć na ich obiekcje.

## Podsumowanie

| Persona | Obszar | Główny interes | Główna obawa | Siła w ARB |
|---|---|---|---|---|
| Sponsor | Biznes | szybki efekt i ROI | Shadow AI, konkurencja, utracony czas | uzasadnienie biznesowe, budżet |
| CISO | Bezpieczeństwo | ochrona danych i zgodność z prawem | jailbreak, wyciek marż i know-how | **może wstrzymać** decyzję (P5) |
| Head of Platform | Operacje | stabilność produkcji i systemów | awarie i dyżury 24/7 przy zewnętrznym LLM | **może wstrzymać** decyzję (P4) |
| CDO | Dane | jakość i własność danych | stare, niczyje dane jako źródło dla AI | opinia obowiązkowa przy danych |
| Lead EA | Architektura | spójność i kontrolowany dług | doraźne obejścia, dług w ERP | przewodniczy ARB, rozstrzyga spory |

## 1. Sponsor (biznes)

> „Wdróżmy od razu asystenta dla klientów i automatyczne wyceny!”

**Kim jest:** przedstawiciel zarządu lub dyrektor obszaru, który chce wdrożenia i za nie płaci. W case study PGP to najczęściej **CCO** (dyrektor handlowy), który chce narzędzia do wycen dla 450 dealerów „na wczoraj” (slajd 32).

**Za co odpowiada:**
- uzasadnienie biznesowe projektu (business case), KPI i zwrot z inwestycji,
- budżet i priorytet sprawy, którą wnosi do ARB (uczestniczy w ARB przy swojej sprawie),
- w ścieżce awaryjnej CCO (lub COO) może sam podjąć decyzję, z ADR spisanym po fakcie.

**Jak z nim rozmawiać (slajd 12):** o wartości biznesowej i time-to-market, o ryzyku Shadow AI, o mierzalnych KPI i o tym, ile kosztuje brak działania.

**Typ w modelu Salience:** dominujący (władza + prawomocność). Gdy grozi zakupem SaaS kartą firmową poza IT, zyskuje pilność i realną siłę nacisku.

## 2. CISO (bezpieczeństwo)

> „Wykluczone. Klienci obejdą blokady (jailbreak), a wyceny ujawnią marże.”

**Kim jest:** Chief Information Security Officer, odpowiada za bezpieczeństwo informacji w firmie.

**Za co odpowiada:**
- określa wymagania bezpieczeństwa i prawne (RODO, EU AI Act) dla każdego rozwiązania (P5),
- ustala z właścicielami danych zasady dostępu (P10), chroni dane poufne i know-how,
- opiniuje obowiązkowo sprawy bezpieczeństwa, prawa i know-how; audytuje dostawców.

**Obawa na slajdzie:** zewnętrzni użytkownicy (dealerzy, klienci) przez jailbreak lub prompt injection obejdą zabezpieczenia modelu i wyciągną marże oraz rabaty.

**Siła:** **może wstrzymać** decyzję niezgodną z wymaganiami bezpieczeństwa lub prawa. Według slajdu 10 przesuwa się z typu dominującego do **ostatecznego**: tuż przed wdrożeniem dochodzi pilność i jedno weto CISO zatrzymuje projekt. Dlatego trzeba go włączyć już przy ustalaniu zakresu.

**Jak z nim rozmawiać (slajd 12):** model zagrożeń (threat model), filtry, nadzór człowieka (human-in-the-loop), pełne logowanie zapytań do audytu.

## 3. Head of Platform (operacje)

> „Kto weźmie dyżur 24/7 przy niestabilnym API zewnętrznego LLM?”

**Kim jest:** szef zespołu platformy i utrzymania, czyli infrastruktury i systemów produkcyjnych (w tym ERP).

**Za co odpowiada:**
- stabilność i dostępność systemów oraz ciągłość produkcji (P4),
- dyżury, obsługę awarii i plany wycofania zmian (rollback),
- monitoring, SLA i koszty wywołań zewnętrznych API.

**Obawa na slajdzie:** zewnętrzny LLM to nowa zależność bez kontrolowanego SLA, a ktoś musi przyjmować awarie w nocy. Do tego dochodzi obciążenie 15-letniego ERP zapytaniami od AI.

**Siła:** **może wstrzymać** decyzję, która nie ma planu wycofania albo wskazanej osoby przyjmującej awarie.

**Jak z nim rozmawiać (slajd 12):** konkretne API, SLA, metryki, plan wycofania, odpięcie AI od produkcji (read model zamiast bezpośrednich zapytań do ERP).

## 4. CDO (dane)

> „Pliki PDF nie mają właściciela i leżą w nich stare cenniki.”

**Kim jest:** Chief Data Officer, odpowiada za zarządzanie danymi w całej firmie (data governance).

**Za co odpowiada:**
- wspólne zasady zarządzania danymi; za konkretne dane odpowiada kierownik obszaru, którego dotyczą,
- wspólny słownik pojęć biznesowych,
- jakość danych i wskazanie właścicieli źródeł (P8, P11), np. porządek w katalogu produktów.

**Obawa na slajdzie:** AI dostanie dane bez właściciela i bez wersjonowania (PDF-y na NAS, stare cenniki, duplikaty indeksów w ERP), więc będzie pewnie podawać nieaktualne informacje. „Wdrożenie AI na bałagan w systemach automatyzuje powstawanie błędów” (slajd 14).

**Siła:** opiniuje obowiązkowo sprawy danych w ARB. Bez wskazanego właściciela źródła danych decyzja nie przejdzie.

## 5. Lead EA (architektura)

> „Spiszmy kompromis w ADR-01 i nie dokładajmy długu do ERP.”

**Kim jest:** Lead Enterprise Architect, główny architekt korporacyjny. To persona, z której perspektywy piszemy ADR-y.

**Za co odpowiada:**
- przewodniczy ARB i rozstrzyga spory, w których nie ma konsensusu ani weta CISO lub Head of Platform,
- prowadzi rejestr ADR i ewidencję długu technologicznego, nadzoruje plany jego spłaty (P14),
- potwierdza poziom ryzyka i ścieżkę decyzji, sprawdza zgodność z pryncypiami i zgodność wdrożenia.

**Postawa na slajdzie:** rola mediatora. Nie mówi ani „tak”, ani „nie”, tylko proponuje zapisanie kompromisu w ADR-01 i pilnuje, żeby AI nie było podpinane bezpośrednio do 15-letniego ERP (slajd 19: read model, bramka API, rozdzielenie uprawnień).

## Jak persony przekładają się na pracę domową ADR-01A

| Persona | Obiekcja wobec chatbota dla dealerów | Odpowiedź w ADR-01A |
|---|---|---|
| Sponsor (CCO) | potrzebuje szybkich i dokładnych wycen, inaczej kupi narzędzie poza IT | deterministyczny kalkulator w portalu B2B jako pierwszy krok, chatbot później jako interfejs |
| CISO | wyciek rabatów i marż przez jailbreak | model nie ma dostępu do cenników, rabatów ani ERP; audyt dostawcy przed opcją D |
| Head of Platform | obciążenie ERP, awarie, dyżury | brak zapytań do produkcyjnego ERP (Read-Model), chatbota można wyłączyć bez wpływu na wycenę |
| CDO | rabaty w lokalnych arkuszach, duplikaty indeksów | jedno źródło cen z właścicielem, porządkowanie katalogu przed wdrożeniem |
| Lead EA | dług w ERP i doraźne integracje | Read-Model jako nowy komponent z właścicielem, spłata długu arkuszy rabatowych |

## Powiązania

- Przedmiot: [README](../../README.md)
- [INT03 · wykład 2: interesariusze i dług](../wyklad-2.md) – źródło zadania
- [INT03 · ADR-01A](ADR-01A.md) – decyzja, przy której persony się ścierają
- [INT03 · wykład 1: Enterprise Architecture](../../zjazd-01_2026-11-07/wyklad-1-v2.md) – persony warsztatowe
- [SEC08 · zajęcia 2: bramka G1](../../../08-ASAI-SEC08-security-governance/zjazd-02_2026-11-21/08-zaj02-prezentacja.md) – trzy linie obrony (rola CISO)
- [Słownik pojęć](../../../glossary.md) – Model Salience, ARB
