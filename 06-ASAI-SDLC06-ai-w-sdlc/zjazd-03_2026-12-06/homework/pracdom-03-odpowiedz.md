# ASAI-SDLC06, zjazd 3 – praca domowa 03: specyfikacja formularza zgłoszenia szkody

Treść zadania: `pracdom 03.md`
Kontekst firmy i user stories: `../../zjazd-01_2026-11-07/homework/pracdom 01.md`

## Zadanie

Napisać specyfikację „naszego formularza zgłoszeniowego” w wybranym formacie. To formularz rejestracji szkody z ćwiczenia na wykładzie 1, osadzony w case'ie Polaris TU S.A. (serwis `polaris-claims`, aplikacja mobilna, portal agentów).

Zadanie było przewidziane dla zespołów; wykonałem je samodzielnie. Role z ćwiczenia na wykładzie 1 pokryłem sam:

| Rola | Za co odpowiada w specyfikacji |
|---|---|
| PM / PO | user stories z priorytetami, kryteria sukcesu, zakres (Out of Scope) |
| Architekt | wymagania bezpieczeństwa wg OWASP Top 10, integracja z mainframe, konstytucja |
| Deweloper | kontrakt pól (tabela „Key Entities”), przypadki brzegowe, testowalność scenariuszy |

## Wybór formatu: GitHub Spec Kit

### Dlaczego Spec Kit

| Argument z wykładu | Jak pasuje do Polaris |
|---|---|
| Niezależność od agenta, ponad 30 środowisk (slajdy 14 i 39) | Pilotaż 40 licencji w IDE, 35% programistów korzysta prywatnie z ChatGPT/Claude, 14 zespołów i 2 dostawców. Narzucenie jednego IDE (Kiro) nie przejdzie. Specyfikacja w Markdown działa z każdym narzędziem. |
| **Constitution:** niezmienne zasady dołączane do każdego promptu (slajd 22) | Wymagania KNF, DORA, RODO i OWASP nie mogą zależeć od tego, czy ktoś pamiętał o nich w prompcie. Trafiają raz do konstytucji i obowiązują we wszystkich funkcjach `polaris-claims`. |
| Tryb Spec-Anchored (slajdy 10 i 14) | `polaris-claims` to serwis na lata. Spec-First grozi rozjazdem z kodem w projekcie wielosprintowym (slajd 37). |
| Etapy specify → plan → tasks → implement → converge (slajd 14) | Etap „specify” (co i dlaczego) oddziela wymagania biznesowe od technologii. Tego brakowało w tradycyjnej dokumentacji (slajd 6). |
| Lokalne repozytorium, darmowe narzędzie (slajd 36) | Formularz dotyczy jednego serwisu. Narzędzie cross-repo (Augment Cosmos) to za dużo na ten zakres. |

Jeden element pożyczyłem z NLSpec: ograniczenia pól w tabeli „Key Entities” zapisałem w stylu kontraktów `CONSTRAINT` (`NOT_EMPTY`, `RANGE`, `PATTERN`, `UNIQUE`, slajd 20). Dzięki temu agent nie improwizuje walidacji, a aplikacja i portal mają jedną definicję reguł (FR-003).

### Dlaczego nie inne formaty

| Format | Powód odrzucenia |
|---|---|
| Amazon Kiro (EARS) | Najlepszy dla greenfield na AWS i wymaga własnego IDE (slajd 38). Polaris nie ma wskazania na AWS, a zespoły używają różnych narzędzi. Składnia EARS byłaby jednak dobrym stylem pisania wymagań funkcjonalnych. |
| NLSpec (Spec-as-Source) | Najwyższy rygor i najwyższy koszt (slajd 11). Zespół zaczynający pilotaż AI nie jest gotowy na repozytorium bez kodu. Do tego dochodzi niedeterminizm LLM przy kodzie, który obsługuje regulowany proces. |
| OpenSpec (Delta Specs) | Najlepszy dla brownfield (slajd 39), ale formularz to nowa funkcja. OpenSpec przyda się przy specyfikowaniu zmian w istniejącym `polaris-claims`, np. integracji z mainframe. |
| BMAD Method | Odwzorowuje role zespołowe na agenty; przy jednym formularzu to nadmiarowy narzut. |

## Co powstało

1. [constitution.md](constitution.md): 7 zasad dla całego serwisu `polaris-claims`, w tym:
   - specyfikacja jako źródło prawdy z wersjonowaniem semantycznym,
   - OWASP, RODO i DORA,
   - nienaruszalny kontrakt z mainframe,
   - zakaz zmieniania testów przez agenta,
   - wzorzec 2-LLM,
   - proporcjonalność.
2. [spec.md](spec.md): specyfikacja funkcji `001-zgloszenie-szkody` zgodna z szablonem Spec Kit:
   - 4 user stories z priorytetami P1–P3 i scenariuszami Given / When / Then,
   - przypadki brzegowe,
   - 24 wymagania funkcjonalne,
   - kontrakt pól,
   - 6 mierzalnych kryteriów sukcesu,
   - założenia i zakres,
   - checklista kompletności.

## Jak specyfikacja odpowiada na sytuację w Polaris

| Kto / co | Odpowiedź w specyfikacji |
|---|---|
| Zarząd i konkurent („15 minut, ze zdjęciami”) | US1 (P1) i SC-001: 90% zgłoszeń w aplikacji w ≤ 15 min. SC-002: z 2 dni do ≤ 1 dnia. |
| CFO („zwrot, a nie liczba linii kodu”) | Kryteria sukcesu mierzą efekt biznesowy (czas, kompletność zgłoszeń), a nie wynik pracy programistów. |
| CISO („każdy agent to nowa tożsamość; DORA – kto co zmienił”) | Konstytucja, zasada IV: podpisane commity agenta, merge tylko przez człowieka. FR-022: ślad audytowy złożenia zgłoszenia. |
| RODO (zdjęcia, dane medyczne) | Każde pole ma cel. Dane o zdrowiu poza zakresem (FR-009). Szkic usuwany po 30 dniach. Zakaz danych osobowych w logach (FR-023). Otwarta decyzja w sprawie EXIF GPS. |
| Mainframe i Pan Zdzisław | Konstytucja, zasada V, oraz FR-015 i FR-016: kontrakt interfejsu jest nienaruszalny, a niedostępność core'u nie gubi zgłoszeń. Zmiany w `LIKWSZK` poza zakresem. |
| US-01 (etykieta w formularzu) | Konstytucja, zasada VII: mikropoprawka w i18n bez nowej specyfikacji. To odpowiedź na pułapkę „biurokracji” ze slajdu 40. |

## Pułapki z wykładu (slajd 40) i jak ich uniknąłem

- **Biurokracja:** specyfikacja dotyczy całej funkcji, a nie pojedynczych poprawek. Drobne zmiany obsługuje zasada proporcjonalności.
- **Przeinżynierowanie:** limity (15 MB, 10 zdjęć, 30 dni) są opisane jako założenia startowe, a nie jako wynik analizy. W Spec Kit decyzje, których nie da się podjąć bez biznesu, oznacza się `[NEEDS CLARIFICATION]` (najwyżej 3); tu są 3.
- **Pozorna kontrola:** każdy scenariusz akceptacyjny ma przełożyć się na test automatyczny (konstytucja, zasada VI). Specyfikację weryfikują testy, a nie czytanie tekstu.

## Następne kroki w cyklu SDD

```mermaid
flowchart LR
    C["/speckit.clarify<br/>3 otwarte decyzje:<br/>likwidacja, IOD, antyfraud"] --> P["/speckit.plan<br/>architektura, API,<br/>kolejka do mainframe"] --> T["/speckit.tasks"] --> I["/speckit.implement<br/>agent L3 (PR, człowiek merguje)"] --> V["/speckit.converge<br/>+ niezależny weryfikator (2-LLM)"]
```

## Pytania otwarte

- Kto nadaje numer szkody: mainframe czy `polaris-claims`? Od tego zależy, czy klient dostaje numer tymczasowy (FR-005).
- EXIF GPS ze zdjęć: minimalizacja danych (RODO) czy dowód dla antyfraudu (FR-014)?
- Czy poszkodowany spoza Polaris (szkoda z OC sprawcy) ma dostać formularz bez logowania w tej wersji, czy później?
- Kto jest właścicielem konstytucji `polaris-claims`: architekt serwisu czy centralny zespół architektury? Zasady I–V dotyczą wszystkich 14 zespołów.

## Powiązania

- Przedmiot: [README](../../README.md)
- [SDLC06 · treść pracy domowej 3](pracdom%2003.md) – treść zadania
- [SDLC06 · wykład 3: Spec-Driven Development](../wyklad-03-sdd%20cz1.md) – formaty specyfikacji i poziomy rygoru
- [SDLC06 · wykład 1: tryby pracy AI](../../zjazd-01_2026-11-07/SDLC%20wykład%2001.md) – ćwiczenie z formularzem zgłoszenia szkody i rolami PM / Architekt / Deweloper
- [SDLC06 · praca domowa 1: poziomy autonomii](../../zjazd-01_2026-11-07/homework/pracdom-01-odpowiedz.md) – US-01 i poziomy autonomii (L3: człowiek merguje)
- [SDLC06 · praca domowa 2: Minions w SDLC](../../zjazd-02_2026-11-21/homework/pracdom-02-odpowiedz.md) – guardrail „agent nie zmienia testów kontraktowych” przeniesiony do konstytucji
- [Słownik pojęć](../../../glossary.md) – Spec-Driven Development, Constitution, Spec-Anchored, `[NEEDS CLARIFICATION]`
