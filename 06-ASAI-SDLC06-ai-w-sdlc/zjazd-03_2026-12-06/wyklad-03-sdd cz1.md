# AI w procesie wytwarzania oprogramowania i pracy zespołów IT – 03 · Spec-Driven Development w AI SDLC

**Przedmiot:** 06 · wykład 3
**Prowadzący:** Krzysztof Luks
**Data:** sobota, 5 grudnia 2026 (zjazd III)
Architektura Systemów AI w Organizacji · PJATK

> Konwersja pliku `wyklad-03-sdd cz1.pdf` (42 slajdy, eksport z Keynote) do Markdown. Przepływy ze slajdów 9, 14 i 25 odtworzono w Mermaid. Grafiki na pozostałych slajdach to ozdobniki szablonu (logo, ikony, maski teatralne na slajdzie 17) i zostały pominięte.

## Spis treści

- [01 · Fundamenty Spec-Driven Development](#01--fundamenty-spec-driven-development)
- [02 · Narzędzia SDD i różnice architektoniczne](#02--narzędzia-sdd-i-różnice-architektoniczne)
- [03 · Kontrola agentów, kontekst i dowody](#03--kontrola-agentów-kontekst-i-dowody)
- [04 · Dobór narzędzi, pułapki i przyszłość](#04--dobór-narzędzi-pułapki-i-przyszłość)
- [Do domu](#do-domu)

---

## 01 · Fundamenty Spec-Driven Development

### SDD nie zostało wymyślone dla AI…

- **Kod był jedynym źródłem prawdy.** Dokumentacja i diagramy architektury szybko się dezaktualizowały.
- Próbą rozwiązania tego problemu jest podejście stawiające specyfikację na pierwszym miejscu: **Spec Driven Development**.
- **DSL w języku naturalnym :)**
  - różny poziom ustrukturyzowania i formalizacji.

> **Pamiętacie?** AI jako wzmacniacz dobrych i złych praktyk.

### …ale doskonale się z nim sprawdza

- **Ewolucja paradygmatu:** punkt ciężkości przesuwa się z kodu jako źródła prawdy na specyfikację jako główny artefakt wytwórczy.
- **Kryzys vibe codingu:** modele AI generują kod błyskawicznie, ale coraz trudniej utrzymać spójną architekturę i zweryfikować intencję biznesową. Dodatkowo **powracamy do silosów**.

> **Zwrot akcji:** opis intencji zamiast ręcznego kodowania. Rola inżyniera oprogramowania przesuwa się w stronę precyzyjnego formułowania kontraktów.

### Spec is the new code

| Kontrakt | Prawda | Wynik |
|---|---|---|
| **Specyfikacja** – opis wymagań i ograniczeń spisany w języku naturalnym lub ustrukturyzowanym przed rozpoczęciem implementacji. | **Jedno źródło prawdy** – agent AI traktuje specyfikację jako wiążącą instrukcję oraz granicę przestrzeni rozwiązań. | **Kod jako artefakt pochodny** – kod jest wtórnym wynikiem, wygenerowanym i zweryfikowanym w odniesieniu do specyfikacji. |

### Ale przecież dokumentację i specyfikacje już przedtem mieliśmy!

| Dokumentacja tradycyjna (HLD/LLD, PRD) | Specyfikacja wykonawcza SDD |
|---|---|
| pisana głównie dla ludzi jako pasywne źródło odniesienia | stanowi bezpośrednie wejście i kryterium weryfikacji dla agentów AI |
| opiera się na niepisanej wiedzy zespołu i domysłach | ściśle rozdziela „co” ma działać od tego, „jak” to zbudować |
| miesza wymagania biznesowe ze szczegółami wdrożenia | żyje w repozytorium Git jako czysty tekst (**Markdown is the King**) |
| szybko rozjeżdża się z aktualnym kodem | podlega wersjonowaniu i przeglądom w ramach Pull Requestów |

### Agenty działają pewniej na ustrukturyzowanej treści

| Kontekst | Precyzja | Testy |
|---|---|---|
| **Ochrona okna kontekstu** – podział specyfikacji na wyraźne bloki zapobiega przeładowaniu tokenami i gubieniu zasad. | **Mniej halucynacji** – jawne granice dziedzinowe i typowane kontrakty danych odbierają agentowi pole do zgadywania. | **Deterministyczna weryfikacja** – ustrukturyzowane kryteria akceptacji ułatwiają automatyczne generowanie testów. |

> **Mechanizm:** agent buduje kod wokół jawnych reguł z repozytorium, zamiast sięgać po skojarzenia z danych treningowych.

### SDD usuwa (wiele) słabości vibe codingu

| Vibe coding (praca na czacie) | Spec-Driven Development |
|---|---|
| rozmycie intencji wraz z wydłużaniem rozmowy z modelem | reguły zapisane raz w pliku pozostają wiążące w kolejnych iteracjach |
| lokalne poprawki błędów psujące sąsiednie moduły | każda zmiana kodu odnosi się do kontraktu architektonicznego |
| wiedza o decyzjach znika po zamknięciu sesji czatu | trwały i audytowalny ślad decyzji projektowych w Git |
| działa w szybkich prototypach, ale narasta dług techniczny | powtarzalność efektów niezależnie od historii czatu |

### Cztery etapy cyklu pracy w agentowym SDD

```mermaid
flowchart LR
    S["01 · Specify<br/>Określenie intencji"] --> P["02 · Plan<br/>Planowanie techniczne"] --> T["03 · Tasks<br/>Dekompozycja zadań"] --> I["04 · Implement & Validate<br/>Wykonanie i weryfikacja"]
```

| Etap | Co się dzieje |
|---|---|
| 01 · Specify | Zdefiniowanie funkcji, historyjek użytkownika oraz kryteriów akceptacji. |
| 02 · Plan | Przełożenie wymagań na architekturę, interfejsy i wybór technologii. |
| 03 · Tasks | Podział planu na małe, niezależne i rozliczalne jednostki pracy. |
| 04 · Implement & Validate | Wygenerowanie kodu przez agenta oraz sprawdzenie go weryfikatorem. |

### Trzy poziomy rygoru specyfikacji w SDD

| Poziom | Nazwa | Opis |
|---|---|---|
| 1 | **Spec-First** | Specyfikacja powstaje przed kodowaniem zadania; po wdrożeniu głównym źródłem prawdy staje się kod. |
| 2 | **Spec-Anchored** | Specyfikacja i kod ewoluują równolegle; każda zmiana kodu wymaga aktualizacji specyfikacji w Git. |
| 3 | **Spec-as-Source** | Człowiek edytuje wyłącznie specyfikację, a kod jest czysto wygenerowanym artefaktem wynikowym. |

### Wyższy rygor podnosi koszt utrzymania specyfikacji

| Poziom rygoru | Narzut synchronizacji | Gdzie sprawdza się najlepiej | Główne ryzyko |
|---|---|---|---|
| Spec-First | niski | krótkie, jednorazowe i stabilne zadania | agent przestaje ufać starej specyfikacji |
| Spec-Anchored | średni | długofalowe projekty wielozespołowe | koszt ciągłego uzgadniania z kodem |
| Spec-as-Source | wysoki rygor procesu | systemy o ścisłej automatyzacji i weryfikacji | niedeterminizm odpowiedzi modeli LLM |

---

## 02 · Narzędzia SDD i różnice architektoniczne

*Sześć różnych odpowiedzi na to samo pytanie: jak zmusić agenta do inżynierii.*

### NLSpec traktuje kod jako artefakt pośredni

| Rygor | Repozytorium | Struktura |
|---|---|---|
| **Spec-as-Source** – najwyższy poziom rygoru w ramach projektu Attractor (StrongDM). | **Brak plików kodu** – w głównym repozytorium leżą wyłącznie tekstowe pliki specyfikacji, bez plików źródłowych. | **Typowane bloki i graf** – nazwane bloki `RECORD`, `FUNCTION`, `SCENARIO`, `RULE` powiązane relacjami `USES` i `IMPORT`. |

> **Filozofia:** kod w repozytorium to jedynie zapisany wynik pracy agenta, a nie autorytatywne źródło systemu.

*Uwaga: w oryginale brakuje nawiasu zamykającego po „StrongDM”.*

### GitHub Spec Kit porządkuje pracę dowolnego agenta

```mermaid
flowchart LR
    C["01 · constitution<br/>(sztywne ramy)"] --> SP["02 · specify<br/>(co i dlaczego)"] --> PL["03 · plan<br/>(architektura)"] --> TA["04 · tasks"] --> IM["05 · implement"] --> CO["06 · converge<br/>(sprawdzenie wyniku)"]
```

| Poziom rygoru | Narzędzie CLI | Niezależność od agenta |
|---|---|---|
| Obsługuje tryb Spec-First oraz Spec-Anchored w ramach katalogu roboczego projektu. | Działa przez polecenia (slash commands) w edytorze agentowym i zapisuje artefakty w katalogu `.specify`. | Wspiera ponad 30 środowisk: Copilot, Claude Code, Cursor czy Gemini CLI. |

*Uwaga: na slajdzie przy kroku „specify” jest „(bo i dlaczego)” – prawdopodobnie literówka od „co i dlaczego”.*

### OpenSpec wprowadza przyrostowe Delta Specs

- **Poziom rygoru Spec-Anchored:** centralne drzewo specyfikacji w katalogu `openspec/specs` pozostaje stale zsynchronizowane z kodem.
- **Opisywanie samych różnic:** zamiast pełnego dokumentu zespół tworzy specyfikację delty z sekcjami `ADDED`, `MODIFIED` i `REMOVED`.
- **Naturalne wsparcie dla istniejących systemów (brownfield):** nie trzeba odtwarzać specyfikacji dla milionów linii starego kodu.
- **Przejrzysty cykl zmiany:** propozycja powstaje w katalogu `openspec/changes`, a po weryfikacji kodu scala się do głównego źródła prawdy (`archive-change`).

> **Brownfield:** przyrostowe delty pozwalają wdrożyć SDD w dojrzałej aplikacji bez przepisywania całej dokumentacji.

### Amazon Kiro wbudowuje SDD prosto w edytor

| Obszar | Opis |
|---|---|
| **Rygor: Spec-First we własnym IDE** | Środowisko oparte na Code OSS prowadzi proces SDD bezpośrednio w interfejsie edytora. Modele Anthropica. |
| **Składnia: wymagania w EARS** | Ustrukturyzowana składnia wymagań (Easy Approach to Requirements Syntax) ogranicza wieloznaczność. |
| **Struktura: trzy pliki na zadanie** | Sekwencja `requirements.md`, `design.md` i `tasks.md` z bramką zatwierdzenia przez człowieka. |
| **Mechanizmy: Steering, Hooks i SMT** | Stałe pliki pamięci projektu, wyzwalacze zdarzeń i analiza spójności solverem logicznym SMT. |

### BMAD Method przenosi role zespołowe na agenty

- **Poziom rygoru Spec-Anchored:** artefakty wymagań i architektury prowadzą zespół agentów przez cały cykl pracy.
- **Nazwane role agentowe:** model działa kolejno jako analityk, menedżer produktu, architekt, Scrum Master, programista i tester QA.
- **Skalowalny narzut dokumentacji:** zakres planowania dopasowuje się do wagi zadania, od mikropoprawki po pełne PRD i architekturę.
- **Praca w pełni lokalna:** cała metodyka działa na maszynie programisty bez konieczności korzystania z platformy chmurowej.

> **Zespół agentów:** rola zmienia perspektywę: agent architekt projektuje strukturę, a agent QA sprawdza wynik przed zamknięciem karty.

### SpecWeave wymusza twardy dowód ukończenia

- **Poziom rygoru Spec-Anchored:** postęp realizacji zadań jest ściśle powiązany z zapisaną specyfikacją.
- **Niezmienny rejestr zdarzeń:** plik `ledger.jsonl` zapisuje kolejne kroki prac oraz uruchamiane polecenia.
- **Przełączanie między agentami:** natywne przekazywanie kontekstu i stanu sesji (handoff i pickup) ułatwia zmianę narzędzia w trakcie pracy.

> **kod 0:** wynik testu w rejestrze `ledger.jsonl`. Bez niego narzędzie odrzuca zamknięcie zadania.

### Swobodny Markdown daje elastyczność, bloki dają precyzję

| Swobodny Markdown (Spec Kit, Kiro, OpenSpec) | Formalne bloki typowane (NLSpec) |
|---|---|
| opiera się na interpretacji tekstu naturalnego przez model LLM | jawne deklaracje `RECORD`, `FUNCTION`, `SCENARIO`, `RULE`, `TOKEN`, `CONSTRAINT` |
| szybki start i naturalna czytelność dla zespołu | elementy specyfikacji są adresowalne jak rekordy w bazie |
| nagłówki i szablony przejęte z praktyk zwinnych | możliwość parsowania i indeksowania bez wywoływania modelu LLM |
| większe ryzyko nadinterpretacji przy złożonych regułach | wyższy próg wejścia, ale przewidywalna struktura maszynowa |

### NLSpec: kontrakty CONSTRAINT zamykają pole do halucynacji

| Reguły pól | Schemat | Testy |
|---|---|---|
| **Deklaratywne ograniczenia** – zakresy `RANGE`, niepustość `NOT_EMPTY`, unikalność `UNIQUE` i wzorce `PATTERN` na poziomie pól. | **Odpowiednik schematu Avro i JSON** – precyzyjna definicja dopuszczalnej przestrzeni danych wejściowych zapisana w języku naturalnym. | **Pokrycie bez uruchamiania kodu** – deterministyczne wyznaczanie pokrycia warunków brzegowych jeszcze przed uruchomieniem programu. |

> **Efekt:** agent nie improwizuje reguł walidacji, tylko bierze je bezpośrednio ze specyfikacji.

### Sposób podawania kontekstu decyduje o skali

| Podejście | Przykłady | Co trafia do modelu | Skalowalność |
|---|---|---|---|
| Plikowe | Spec Kit, Kiro | całe pliki Markdown (`spec.md`, `design.md`) | dobra w małych zadaniach, szybko zapełnia okno |
| Przyrostowe | OpenSpec | małe delty dotyczące bieżącej zmiany | wysoka w dojrzałych bazach kodu (brownfield) |
| Grafowe | NLSpec | wycięty podgraf relacji `USES`, `USED BY`, `IMPORT` | wysoka – tylko powiązane fragmenty specyfikacji |

### Trwała pamięć chroni projekt przed amnezją agenta

| Narzędzie | Mechanizm | Opis |
|---|---|---|
| Spec Kit | **Constitution** | Zbiór niezmiennych zasad architektonicznych i jakościowych dołączanych do każdego promptu. |
| Kiro | **Steering** | Stałe pliki repozytorium opisujące produkt, technologię i strukturę (`product.md`, `tech.md`, `structure.md`). |
| OpenSpec | **Live Specs i ADR** | Wiedza utrzymywana w bieżącym drzewie specyfikacji oraz zapisach decyzji architektonicznych (ADR). |
| Augment Cosmos | **Shared Memory** | Pamięć na poziomie całej organizacji indeksowana semantycznie przez silnik kontekstu. |

---

## 03 · Kontrola agentów, kontekst i dowody

*Tryby operacyjne, cięcie kontekstu, skalowanie warstwowe i badania empiryczne.*

### Sterowanie agentem ogranicza przestrzeń rozwiązań

| Granice | Autonomia | Koszty |
|---|---|---|
| **Zawężanie swobody** – twarde wymagania specyfikacji ograniczają ryzyko samowolnych zmian w kodzie. | **Nadzór albo autopilot** – świadomy wybór między trybem nadzorowanym a pełną autonomią zależnie od ryzyka zadania. | **Routing modeli** – flagowe modele analizują i tworzą specyfikację, a tańsze generują kod z gotowego planu. |

### Agent poprawia rozbieżności, zanim zobaczy je człowiek

```mermaid
flowchart LR
    K["01 · Kod"] --> P["02 · Porównanie<br/>ze specyfikacją"] --> A["03 · Autokorekta"] --> H["04 · Przegląd człowieka"]
```

- **Wczesne wykrywanie:** zgodność kodu ze specyfikacją sprawdzana jest na każdym etapie, nie dopiero na końcu.
- **Autokorekta agenta:** agent sam usuwa wykryte rozbieżności z kontraktem, zanim odda wynik.
- **Mniejsze obciążenie recenzenta:** człowiek ogląda dopiero spójne i zweryfikowane propozycje zmian.

### Pętla w NLSpec

| Nr | Tryb | Co wolno, czego nie |
|---|---|---|
| 01 | **SPEC** | Tworzenie i edycja specyfikacji, zakaz dotykania kodu. |
| 02 | **DESCRIBE** | Analiza i porządkowanie struktury specyfikacji. |
| 03 | **IMPLEMENT** | Budowa kodu ze specyfikacji, zakaz zmiany wymagań. |
| 04 | **FIX** | Naprawa błędu bez ruszania niepowiązanych modułów. |
| 05 | **VALIDATE** | Uruchamianie testów i scenariuszy akceptacyjnych. |
| 06 | **CONSOLIDATE** | Scalanie i archiwizacja ukończonych elementów. |

*Uwaga: tytuł slajdu w oryginale to „Pętla w w NLSpec” (powtórzone „w”).*

### Twarde reguły trybów blokują oszukiwanie testów

- **Izolacja odpowiedzialności:** agent nie może zmienić testu ani kryterium akceptacji, żeby sztucznie zaliczyć sprawdzian.
- **Naruszenie granicy oznacza błąd:** próba wyjścia poza przydzielony zakres plików natychmiast przerywa wykonanie.
- **Ochrona intencji człowieka:** kryteria sukcesu zdefiniowane przez zespół pozostają nienaruszone podczas naprawy błędów.

> **Antywzorzec:** bez twardych granic trybu agent chętnie modyfikuje test zamiast kodu. To klasyczne naginanie wyniku.

### Przeładowany kontekst pogarsza jakość generowanego kodu

| Uwaga | Koszt | Cel |
|---|---|---|
| **Gubienie środka** – przy plikach liczących tysiące linii model „nie zauważa” informacji w środku pliku (efekt Lost in the Middle). | **Wyższe koszty i opóźnienia** – zbędny kontekst podnosi koszt tokenów oraz wydłuża czas każdej iteracji. | **Tylko niezbędne fakty** – agent powinien dostawać wyłącznie wymagania istotne dla bieżącego zadania. |

### Wycinanie podgrafu w NLSpec usuwa szum bez strat

- **Przechodzenie po grafie zależności:** algorytm śledzi jawne relacje `USES`, `USED BY`, `IMPORT` oraz `SEC`.
- **Dokładny wycinek dla zadania:** agent dostaje wyłącznie bloki rekordów i funkcji powiązane z modyfikowanym elementem.
- **Zero strat na streszczeniach:** do modelu trafiają oryginalne reguły `RULE` i kontrakty `CONSTRAINT` bez skrótów i zniekształceń.

> **300 linii zamiast 5000:** tyle dosłownego kontekstu trafia do agenta dzięki cięciu podgrafu.

### Specyfikacje wymagają wersjonowania semantycznego

| Wersja | Znaczenie | Przykład |
|---|---|---|
| **PATCH** | Korekta bez zmian API | Poprawki błędów w opisie lub nowy scenariusz testowy bez naruszania interfejsu. |
| **MINOR** | Rozszerzenie zgodne wstecz | Nowe funkcje (`FUNCTION`), rekordy albo punkty końcowe (`ENDPOINT`) zachowujące zgodność. |
| **MAJOR** | Zmiana łamiąca kontrakt | Modyfikacja struktur danych lub interfejsów; wymusza pełne testy albo regenerację kodu. |

> **Sygnał:** podniesienie wersji MAJOR jasno informuje agentów i zespół, że istniejący kod może już nie spełniać kontraktu.

### Wzorzec 2-LLM rozdziela wykonawcę od weryfikatora

- **Podział ról między dwa agenty:** osobny agent implementuje rozwiązanie, a niezależny weryfikator ocenia zgodność z kontraktem.
- **Koniec ze stronniczością autorską:** model, który wygenerował kod, nie sprawdza własnej pracy.
- **Blokujące bramki dowodowe (Evidence Gates):** Pull Request trafia do człowieka dopiero z niezależnym logiem weryfikacji (np. Okto Pulse, Augment Cosmos).

> **Zasada:** samodzielna weryfikacja przez autora kodu sprzyja ukrywaniu błędów. Potrzebny jest rywalizujący weryfikator.

### Podejście SDD znacząco podnosi jakość prostszych modeli

- Eskalacja do „dużego” (frontier) modelu następuje tylko wtedy, gdy walidator odrzuci odpowiedź „małego” modelu. To wyraźnie obniża koszt i skraca czas wykonania.
- Techniki ograniczania kontekstu w SDD znacząco podnoszą jakość wyników mniejszych modeli.
- Potencjalne znaczne ograniczenie kosztów, możliwość stosowania otwartych modeli lub nawet self-hosting.

---

## 04 · Dobór narzędzi, pułapki i przyszłość

*Macierz porównawcza, rekomendacje i pułapki.*

### Porównanie narzędzi: platforma i forma specyfikacji

| Narzędzie | Platforma | Forma specyfikacji |
|---|---|---|
| NLSpec | autonomiczna fabryka oprogramowania | czyste pliki NLSpec w repozytorium |
| GitHub Spec Kit | wielonarzędziowy CLI | sekwencyjne pliki Markdown (`spec.md`, `plan.md`) |
| OpenSpec | CLI i desktopowy | Delta Specs `ADDED`, `MODIFIED`, `REMOVED` |
| Amazon Kiro | własne środowisko IDE | zintegrowane pliki Markdown i składnia EARS |
| Augment Cosmos | chmurowa platforma enterprise | żywe specyfikacje w stanie współdzielonym |
| BMAD Method | lokalny CLI | zwinne specyfikacje zadań i ról agentowych |

### Porównanie narzędzi: synchronizacja i weryfikacja

| Narzędzie | Synchronizacja ze specyfikacją | Mechanizm weryfikacji |
|---|---|---|
| NLSpec | pełna regeneracja kodu ze specyfikacji | deterministyczny benchmark AttractorBench |
| GitHub Spec Kit | polecenie `/speckit.converge` krok po kroku | weryfikacja oparta na listach kontrolnych |
| OpenSpec | scalanie delt przez `/opsx:sync` | weryfikacja silnikiem grafowym |
| Amazon Kiro | dwukierunkowa synchronizacja na żywo | testy oraz logi CloudWatch |
| Augment Cosmos | ciągłe uzgadnianie żywej specyfikacji | rywalizujący agent (Adversarial Verifier) |

### Zasięg lokalny czy wiele repozytoriów?

| Lokalnie | Enterprise |
|---|---|
| **Jedno repozytorium (Workspace-Local):** Spec Kit, OpenSpec i BMAD trzymają pliki Markdown w pojedynczym repozytorium Git; są darmowe i szybkie we wdrożeniu. | **Wiele repozytoriów (Cross-Repository):** Augment Cosmos mapuje semantycznie zależności między setkami usług za pomocą silnika kontekstu. |

> **Kompromis:** narzędzia lokalne wystarczają dla monolitu lub osobnych usług, ale nie wykryją zmian łamiących interfejs w sąsiednim repozytorium.

### Statyczny projekt czy żywa specyfikacja?

| Statyczny projekt (Spec-First) | Żywa specyfikacja (Spec-Anchored) |
|---|---|
| specyfikacja powstaje raz, przed realizacją zadania | zmiany kodu są na bieżąco wpisywane z powrotem do specyfikacji |
| zmiany kodu w trakcie prac nie aktualizują dokumentu automatycznie | aktualizacja specyfikacji jest częścią scalania zmiany (OpenSpec, Cosmos) |
| sprawdza się przy krótkich, zamkniętych zadaniach | chroni przed dezaktualizacją kontraktu w długim cyklu życia |
| wysokie ryzyko rozjazdu w projektach wielosprintowych | wymaga dyscypliny i narzędzi do uzgadniania zmian |

### Dobór narzędzia dla systemów enterprise i nowych projektów

| Kontekst | Narzędzie | Dlaczego |
|---|---|---|
| Enterprise | **NLSpec albo Augment Cosmos** | NLSpec dla maksymalnego rygoru i fabryk oprogramowania; Cosmos dla zależności w wielu repozytoriach. |
| Chmura AWS | **Amazon Kiro** | Najlepszy start dla nowych projektów (greenfield) na AWS dzięki składni EARS, plikom Steering i integracji z chmurą. |
| Agile | **BMAD Method** | Dobry wybór dla zespołów pracujących zwinnie, które chcą odwzorować role PM, architekta i programisty. |

### Dobór narzędzia dla istniejących systemów i różnych edytorów

- **Istniejące bazy kodu (brownfield): OpenSpec.** Przyrostowe delty `ADDED` i `MODIFIED` pozwalają rozwijać system bez spisywania całości od zera.
- **Zespoły z różnymi edytorami: GitHub Spec Kit.** Niezależność narzędziowa i wsparcie ponad 30 agentów ułatwiają wdrożenie bez narzucania jednego IDE.
- **Krótkie cykle mikrousługowe: SpecWeave.** Twardy rejestr wykonanych testów daje dowód spełnienia kryteriów bez ciężkiej platformy.

> **Brownfield:** próba spisania pełnej specyfikacji starego kodu zwykle zawodzi, bo stary kod rzadko przechowuje pierwotną intencję.

### Bez umiaru SDD zamienia się w biurokrację

| Biurokracja | Przeinżynierowanie | Pozorna kontrola |
|---|---|---|
| **Narzut przy mikropoprawkach** – cztery historyjki i szesnaście kryteriów akceptacji dla zmiany jednej linii kodu paraliżują zespół. | **Dopieszczanie specyfikacji na zapas** – strata czasu na detale, które wyjaśniłyby się w kilka minut próbnej implementacji. | **Czytanie tekstu zamiast testów** – godziny nad obszernym tekstem wygenerowanym przez AI bez uruchamiania weryfikacji logicznej. |

> **Reguła proporcji:** koszt doprecyzowania specyfikacji musi być zawsze niższy niż koszt poprawiania źle napisanego kodu.

### Specyfikacja staje się głównym artefaktem inżynierskim

- **Nowa rola programisty:** inżynier przechodzi od ręcznego pisania kodu do roli architekta i weryfikatora specyfikacji.
- **Łączenie modeli z weryfikacją formalną:** przyszłość to współpraca modeli LLM i SLM z deterministycznymi walidatorami oraz solverami.
- **Od czatu do fabryk oprogramowania:** celem jest przejście od doraźnych asystentów do powtarzalnych, kontrolowanych potoków wytwórczych.

> **Wniosek:** gdy AI pisze kod w sekundy, przewagą inżyniera staje się precyzja intencji, ograniczeń i kryteriów akceptacji.

---

## Do domu

> W zespołach: napiszcie specyfikację naszego formularza zgłoszeniowego w wybranym formacie.

„Nasz formularz” to formularz zgłoszenia szkody z ćwiczenia na wykładzie 1 (case Polaris). Rozwiązanie: [README pracy domowej 3](homework/README.md).

## Powiązania

- Przedmiot: [README](../README.md)
- [SDLC06 · wykład 2: Minions i Dark Factory](../zjazd-02_2026-11-21/SDLC%20wykład%2002.md) – poprzedni wykład; blueprint i limit prób to ta sama idea co tryby i bramki SDD
- [SDLC06 · wykład 1: tryby pracy AI](../zjazd-01_2026-11-07/SDLC%20wykład%2001.md) – ćwiczenie z formularzem zgłoszenia szkody („Deweloper wajbuje”), do którego nawiązuje praca domowa
- [SDLC06 · treść pracy domowej 3](homework/pracdom%2003.md) – treść zadania
- [SDLC06 · praca domowa 3: specyfikacja formularza](homework/pracdom-03-odpowiedz.md) – specyfikacja formularza zgłoszenia szkody Polaris w formacie GitHub Spec Kit
- Pojęcia: [Słownik](../../glossary.md) – Spec-Driven Development, poziomy rygoru, Delta Specs, EARS, wzorzec 2-LLM
- Inne przedmioty: [INT03 · wykład 2](../../03-ASAI-INT03-integracja-enterprise/zjazd-02_2026-11-21/wyklad-2.md) – ADR jako trwała pamięć decyzji (slajd „Trwała pamięć…”)
- Inne przedmioty: [GENAI02 · model oceny](../../02-ASAI-GENAI02-rag-agenci/zjazd-03_2026-12-06/homework/propozycja-modelu-oceny.md) – sędzia z innego modelu niż testowany, czyli wzorzec 2-LLM
- Inne przedmioty: [OPS07 · wybór modelu LLM](../../07-ASAI-OPS07-llmops-monitoring/zjazd-02_2026-11-21/konspekt-wybor-modelu-llm.md) – routing modeli i koszt, eskalacja do modelu frontier
- Cyber Sentinel: [analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md)
- Cyber Sentinel [#86 feature-design skill z grill-me](https://github.com/lukaszFD/cyber-sentinel/issues/86) – etap Specify/Plan przed kodem: specyfikacja jako wynik skilla
- Cyber Sentinel [#151 ADR i skill adr](https://github.com/lukaszFD/cyber-sentinel/issues/151) – trwała pamięć decyzji (Live Specs i ADR)
- Cyber Sentinel [#149 skill prompt-change](https://github.com/lukaszFD/cyber-sentinel/issues/149) – kontrakt + golden set przed zmianą promptu, czyli spec jako kryterium weryfikacji
- Cyber Sentinel [#48 Epic: SDLC and testing](https://github.com/lukaszFD/cyber-sentinel/issues/48) – testy wygenerowane z kryteriów akceptacji specyfikacji
