# Narzędzia i otoczenie modeli

**Przedmiot 02 · Wykład 2** – Architektura aplikacji GenAI: RAG, agenci, tool use, orkiestracja
**Prowadzący:** Dariusz Bielawski (dariusz.bielawski@pjwstk.edu.pl)
**Data:** niedziela, 22 listopada 2026, zjazd 2

> Konwersja prezentacji `z_02_narzedzia.pptx` do Markdown. Diagramy ze slajdów odtworzone w Mermaid.

---

## Spis treści

- [01 · Organizacja zajęć](#01--organizacja-zajęć)
- [01 · Prompt](#01--prompt)
- [02 · Kontekst i narzędzia](#02--kontekst-i-narzędzia)
- [03 · Skills](#03--skills)
- [04 · Asystenci AI](#04--asystenci-ai)
- [05 · Ocena i testowanie agentów](#05--ocena-i-testowanie-agentów)
- [06 · Laboratorium](#06--laboratorium)
- [08 · Praca domowa](#08--praca-domowa)
- [09 · Materiały, załączniki](#09--materiały-załączniki)

---

## 01 · Organizacja zajęć

### Plan zajęć

| Data | Temat |
|---|---|
| 08.11 | Krajobraz systemów GenAI – definicja pojęć |
| 22.11 | **Narzędzia i otoczenie LLM** |
| 06.12 | Architektura agentów AI |
| 20.12 | Grafy wiedzy i bazy wiedzy |
| 10.01 | RAG (Retrieval-Augmented Generation) |
| 07.03 | RAG i systemy AI w środowiskach produkcyjnych |
| 21.03 | Orkiestracja, workflowy, routing i kaskadowanie modeli |
| 11.04 | Antywzorce i wyzwania dla zespołów |
| 25.04 | Tematy własne – AI w produkcji |

**Zaliczenie**

- **Semestr 1:** uczestnictwo w zajęciach – 80% zajęć; zrealizowane prace domowe:
  - 100% – bardzo dobry
  - 80% – dobry
  - 60% – dostateczny
  - < 60% – niezaliczone
- **Semestr 2:** uczestnictwo w zajęciach – 80% zajęć; zaliczenie projektu końcowego (więcej – kierownik studiów).

### Czym będziemy się zajmowali

**Czyli:**

- Jak wbudować AI / LLM / LRM w narzędzia organizacji.
- Rośniemy z biznesem i dodajemy aplikacje.
- Zastanawiamy się:
  - jak je zaprojektować,
  - jak ocenić ich jakość,
  - jak dobrać właściwe narzędzia.
- Aby je ocenić, rozumiemy, jak są zbudowane narzędzia AI.

**Co zbudujemy:**

- Zaczniemy od kodowania (!?) – zróbmy ankietę.
- Może agent zaplanuje wycieczkę.
- Travel Concierge – jak zautomatyzować obsługę pytań i oczekiwań.
- Brakuje nam aktualnych informacji:
  - baza wiedzy naszej firmy,
  - RAG.
- Czy to ma sens – system oceny jakości Concierge.

**Klient kursowy** – na slajdzie ulotka Biura Podróży Wielbłądex (ta sama co na wykładzie 1; pełna treść w [z_01_krajobraz_ai.md](../zjazd-01_2026-11-07/z_01_krajobraz_ai.md#czym-będziemy-się-zajmowali)): spersonalizowane wyprawy po Afryce dla grup do 10 osób, 4 wyprawy (Rowerem przez Afrykę, Z plecakiem w Serengeti, Afryka w obiektywie, Afryka codziennie) i usługa Travel Concierge.

### Plan na dzisiaj

1. Prompt – inżynieria
2. Kontekst i narzędzia
3. Skills
4. Asystenci AI
5. Ocena i testowanie agentów
6. Laboratorium
7. Praca domowa

**Zasady:**

- Jestem dla Was, nie odwrotnie.
- Pytajcie, kiedy chcecie i czujecie potrzebę.
- Dyskusje – zawsze, ale Uczelnia zobowiązuje – szacunek dla nas wszystkich na pierwszym miejscu.
- Oczywiście, że nie znam odpowiedzi na wszystkie pytania, ale wrócę z wyjaśnieniami.
- Zapytajcie dodatkowo na Discordzie – odpowiem (choć nie obiecuję, że w ciągu 1 dnia – zwykle odpowiadam późnym wieczorem).

---

## 01 · Prompt

*Definicja, struktura / format promptu, szablon, rodzaje promptów, pułapki.*

### Pojęcia

| | Prompt | Prompting | Prompt engineering |
|---|---|---|---|
| **Czym jest** | artefakt | działanie | proces |
| **Opis** | Informacja dla modelu | Komunikacja z modelem | Ulepszanie na podstawie testów |
| **Zawiera / obejmuje** | kontekst zadania i ton · dane, dokumenty, historia rozmowy · instrukcje i przykłady · oczekiwany format wyjścia · jednorazowy lub szablon ze zmiennymi | formułowanie i wysyłanie promptów · często wystarczy jedno wywołanie z kontekstem i przykładami · złożone zadanie: łańcuch promptów, wynik jednego to wejście kolejnego | sterowanie zachowaniem modelu przez optymalizację promptu · cykl: przypadki testowe → prompt → test → poprawka · przypadki brzegowe i ewaluacja na odłożonym zbiorze |

> **Zasada:** zacznij od prostego promptu, mierz wyniki testami, a komplikuj rozwiązanie tylko wtedy, gdy to wyraźnie poprawia rezultat.

*Źródła: Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents) (2024) · Anthropic, Prompt engineering, slajdy 29–36.*

### W kierunku agentów

Im wyżej, tym **większa złożoność** (więcej funkcjonalności) i **więcej autonomii** – a więc konieczność rozbudowy testów.

| Poziom | Charakterystyka | Testy |
|---|---|---|
| **Agent** | LLM w pętli | ewaluacje odpowiedzi i narzędzi; sandbox + guardrails |
| **Asystent** | Szablon + wiedza + narzędzia. „Rozszerzony LLM”: wyszukiwanie (RAG), narzędzia, pamięć. Np. projekt w Claude: instrukcje, pliki, umiejętności, MCP. Model sam dobiera zapytania i narzędzia, człowiek prowadzi rozmowę. | ewaluacje odpowiedzi i narzędzi |
| **Szablon** | Zapisany, ustrukturyzowany prompt. Stałe sekcje: zadanie, ton, dane, reguły, przykłady, format wyjścia. Zmienne zamiast danych: `{{DOKUMENT}}`, `{{PYTANIE}}`. Powtarzalne zadania na skalę, biblioteka zespołu. | zestaw przypadków + brzegowe |
| **Prompt** | Polecenie dla modelu. Pojedyncze zapytanie, wpisywane za każdym razem od nowa. Dane wklejone wprost, bez zmiennych. Jednorazowe, otwarte, konwersacyjne. Brak powtarzalności, instrukcje się powielają. | ocena „na oko” |

*Źródła: Anthropic, Building effective agents (2024) · Anthropic, Prompt engineering, slajdy 29–36.*

### O czym zwykle nie myślimy

Prompt widoczny „nad piaskiem” (`prompt.txt` – informacja przesłana do modelu):

> Przyjacielu, napisz mi proszę e-mail informujący o przesunięciu wyjazdu na wycieczkę „Rowerem przez Afrykę”

**Pod piaskiem** – oczywiste dla nas, nieznane dla modelu (luki model wypełni „uśrednieniem” swojej wiedzy):

| Element | Treść |
|---|---|
| Cel | nowy termin i utrzymanie rezerwacji |
| Odbiorca | uczestnicy, którzy już wpłacili zaliczkę |
| Dane | stary i nowy termin, powód, co z wpłatami |
| Ton wiadomości | przepraszający, rzeczowy, ciepły – bez „Przyjacielu” |
| Zakazy i ograniczenia | nie obiecuj zwrotu bez zgody biura, maks. 150 słów |
| Format odpowiedzi | temat + 3 krótkie akapity, sam tekst e-maila, bez wstępu |
| Podpis | imię opiekuna grupy, Biuro Podróży Wielbłądex, tel. 600 000 000 |
| Warunki zakończenia | jedna wersja; gdy brakuje daty – dopytaj, nie zgaduj |

**Co się dzieje, gdy ich brakuje:**

- brak celu → odpowiedź obok tematu,
- brak szczegółów → ogólnik,
- brak formatu i przykładu → niespójna forma,
- brak zgody na „nie wiem” → zmyślanie.

*Źródła: Anthropic, Prompt engineering, slajdy 29–30 („What is a prompt?”, „Parts of a prompt”) · Anthropic, Best practices for prompt engineering (2025), „Troubleshooting common prompt issues”.*

### Format promptu

| Grupa | # | Element | Pytanie | Przykład: list do uczestniczki „Rowerem przez Afrykę” |
|---|---|---|---|---|
| Co zrobić | 1 | cel | Po co to jest i kto skorzysta z wyniku? | list o przesunięciu wyjazdu o miesiąc |
| Co zrobić | 2 | dane wejściowe | Na czym model ma pracować? | umowa uczestniczki (.docx) |
| Jak | 3 | kontekst | Co wie ekspert, a model nie? | to jej trzecia wyprawa z nami |
| Jak | 4 | ograniczenia | Czego nie wolno i dlaczego? | powód tylko z umowy, nie zmyślaj |
| Jak | 5 | przykłady | Jak wygląda dobry wynik? | wzór listu z poprzedniej zmiany |
| Jak | 6 | format | W jakiej formie i długości? | list, maks. 3 akapity |
| Kiedy gotowe | 7 | kryteria akceptacji | Po czym poznasz, że gotowe? | adresatka, nowy termin, powód z umowy |

### Techniki promptowania wg Anthropic

Skrót ośmiu technik z warsztatu Anthropic. Każda odpowiada na inny problem – nie trzeba stosować wszystkich naraz.

| # | Technika | Opis | Przykład |
|---|---|---|---|
| 0 | Role rozmowy (User / Assistant) | instrukcje w turze użytkownika, prompt systemowy w osobnym polu | system: „Dziś jest 22.11.2026.” |
| 1 | Jasno i wprost (Be clear and direct) | numeruj kroki; czy kolega wykonałby to polecenie bez pytań? | „Pomiń wstęp, od razu podaj wiersz.” |
| 2 | Rola (Role prompting) | zmienia ton i poprawia trafność, np. w matematyce | „Jesteś mistrzem łamigłówek…” |
| 3 | Znaczniki XML (XML tags) | oddzielają dane od instrukcji; otwierający i zamykający | `<email>…</email>` Popraw ton. |
| 4 | Szablon ze zmiennymi (Prompt templates) | prompt jak funkcja: stałe instrukcje + dane | `<zwierze>{{ZWIERZE}}</zwierze>` |
| 5 | Prefill (Prefill response) | początek odpowiedzi narzuca format; od Claude 4.6: structured outputs | `Assistant: {` |
| 6 | Myślenie krok po kroku (Think step by step) | myśli tylko „na głos”: `<thinking>`, potem `<answer>` | „Pomyśl w `<thinking>`…” |
| 7 | Przykłady (n-shot prompting) | najskuteczniejsze narzędzie; 3–5 w `<example>` | `<example>Cytat… Autor: …</example>` |

> **Najnowsze modele Claude:** zamiast prefillu – structured outputs albo „odpowiadaj bez wstępu”; myślenie krok po kroku robi wbudowane adaptive thinking.

*Źródła: Anthropic, Prompt engineering (Technical dive), slajdy 51–62 · Anthropic, Prompting best practices (platform.claude.com) – prefill nieobsługiwany od Claude 4.6.*

### Specyfikacja promptu

**Słaby prompt:**

```text
> Przyjacielu, napisz mi proszę uprzejmy list informujący o przesunięciu wyjazdu
  na wycieczkę „Rowerem przez Afrykę” o miesiąc.

# model zgaduje:
#  do kogo piszemy?
#  z jakiego powodu?
#  czy to nowa, czy stała klientka?
#  jaki ton i ile tekstu?
#  skąd wziąć dane z umowy?
```

**Specyfikacja** – ten sam list, ale z informacjami, których model nie miał skąd wziąć:

| Sekcja | Treść | Część promptu* |
|---|---|---|
| `<rola>` | Jesteś doświadczonym agentem turystycznym biura Wielbłądex. | task context |
| `<dane>` | `<umowa>{{umowa_Wielbladek_Rowerem_przez_Afryke.docx}}</umowa>` | background data |
| `<kontekst>` | Uczestniczka była już z nami na dwóch wyprawach. | background data |
| `<cel>` | Uprzejmy list o przesunięciu wyjazdu na wycieczkę „Rowerem przez Afrykę” o miesiąc, zaadresowany do uczestniczki z umowy. | immediate task |
| `<ograniczenia>` | Powód przesunięcia podaj wyłącznie na podstawie umowy. | task & rules |
| `<ton>` | Uprzejmy i ciepły; doceń, że to jej trzecia wyprawa z nami. | tone context |
| `<przykłady>` | (opcjonalnie) wzór listu z poprzedniej zmiany terminu | examples |
| `<format>` | List, maksymalnie 3 akapity. | output formatting |
| `<kryteria>` | adresatka z umowy · nowy termin · powód z umowy · podziękowanie za 2 wyprawy · ≤ 3 akapity | kryteria akceptacji |

\* części promptu wg Anthropic, Prompt engineering, slajd 30 „Parts of a prompt”.

**Zasady:**

1. **Rola w jednym zdaniu** – nawet jedno zdanie o roli zmienia zachowanie i ton modelu.
2. **Dokumenty na górze** – długie dane przed poleceniem, pytanie na końcu.
3. **Wyjaśnij dlaczego** – z uzasadnienia model uogólnia lepiej niż z samego zakazu.
4. **Kryterium = tak / nie** – „krótko” to nie kryterium, „maks. 3 akapity” już tak.

*Źródło: Anthropic, [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices).*

### Szablon

**Szablon z metryczką** – `list-zmiana-terminu.txt`:

```text
# nazwa: list-zmiana-terminu | wersja: 1.0 | właściciel: obsługa klienta
# testy: 5/5 zaliczone, 20.11.2026 | dane: osobowe (umowy)
<rola>Doświadczony agent turystyczny biura {{BIURO}}.</rola>
<dane><umowa>{{UMOWA_UCZESTNIKA}}</umowa></dane>
<kontekst>Wcześniejsze wyprawy uczestnika: {{LICZBA_WYPRAW}}.</kontekst>
<zadanie>Napisz uprzejmy list o przesunięciu wyjazdu na wycieczkę „{{WYCIECZKA}}” o {{PRZESUNIĘCIE}}. Zaadresuj go do uczestnika z umowy. Powód podaj na podstawie umowy.</zadanie>
<ton>Uprzejmy i ciepły; doceń stałego klienta.</ton>
<format>List, maksymalnie 3 akapity.</format>
<kryteria>{{KRYTERIA_Z_KARTY}}</kryteria>
# przy każdym użyciu podmieniasz tylko {{ZMIENNE}} – reszta zostaje bez zmian
```

**Zmienne → nasz przykład:**

| Zmienna | Wartość |
|---|---|
| `{{BIURO}}` | Wielbłądex |
| `{{UMOWA_UCZESTNIKA}}` | umowa_Wielbladek_Rowerem_przez_Afryke.docx |
| `{{LICZBA_WYPRAW}}` | 2 |
| `{{WYCIECZKA}}` | Rowerem przez Afrykę |
| `{{PRZESUNIĘCIE}}` | miesiąc |

- **Metryczka** – nazwa, wersja, właściciel, klasa danych, data i wynik ostatnich testów. Istotne, gdy mamy repozytorium promptów.
- **Gdzie trzymać** – projekt w Claude lub ChatGPT, Gem w Gemini, agent w Microsoft 365 Copilot, skill dla agentów. Dla zespołu: jedno repozytorium albo wspólny folder z wersjami.

Ten sam wzorzec w przykładzie Anthropic („Parts of a prompt”): stałe instrukcje + `{{DOCUMENT}}`, `{{HISTORY}}`, `{{QUESTION}}`.

*Źródło: Anthropic, Prompt engineering, slajd 30.*

### Jak wybrać technikę promptowania

**Zacznij tu:**

```mermaid
flowchart TB
    Q1{1 · Czy prośba jest jasna?} -- nie --> F1[Najpierw popraw jasność i konkret]
    Q1 -- tak --> Q2{2 · Proste zadanie?}
    Q2 -- tak --> F2[Wystarczą podstawy:<br/>jasno, konkretnie, z kontekstem]
    Q2 -- nie --> Q3{3 · Potrzebny format?}
    Q3 -- tak --> F3[Dodaj przykład albo wstępne<br/>wypełnienie odpowiedzi we właściwym formacie]
    Q3 --> Q4{4 · Złożone zadanie?}
    Q4 -- tak --> F4[Rozbij je na łańcuch promptów]
    Q4 --> Q5{5 · Wymaga rozumowania?}
    Q5 -- tak --> F5[Extended thinking albo chain of thought]
```

| Jeśli potrzebujesz… | Użyj… | Przykład |
|---|---|---|
| 01 Konkretny format wyjścia | przykłady, wstępnie wypełniony format albo jawne instrukcje formatu | jeden wzorcowy e-mail; odpowiedź zaczyna się od „Temat:” |
| 02 Rozumowanie krok po kroku | extended thinking (Claude 4.x) albo chain of thought | „Zanim odpowiesz, przemyśl problem krok po kroku” |
| 03 Złożone, wieloetapowe zadanie | łańcuch promptów (prompt chaining) | 1) wyciągnij fakty → 2) napisz szkic → 3) sprawdź ton |
| 04 Przejrzyste rozumowanie | chain of thought ze strukturą wyjścia | rozumowanie w `<thinking>`, wynik w `<answer>` |
| 05 Mniej halucynacji | wyraźna zgoda na „nie wiem” | „Jeśli dane nie wystarczą, napisz to zamiast zgadywać” |

> Nie stosuj wszystkich technik naraz. Zacznij prosto i testuj, czy każdy dodatek poprawia wynik.

*Źródło: Anthropic, [Best practices for prompt engineering](https://claude.com/resources/articles/best-practices-for-prompt-engineering) (2025), sekcja „Choosing the right techniques”.*

### Pułapki promptowania

| Problem | Jak naprawić | Przykład dopisku do promptu |
|---|---|---|
| 01 Odpowiedź zbyt ogólna | dodaj szczegóły i przykłady, poproś wprost o pełną odpowiedź | „Uwzględnij wszystkie istotne szczegóły. Wyjdź poza podstawy.” |
| 02 Odpowiedź obok tematu | nazwij wprost cel i wyjaśnij, po co pytasz | „E-mail ma odwołać rezerwacje, nie tylko poinformować o przesunięciu.” |
| 03 Niespójny format | dodaj przykłady (few-shot) albo wstępnie wypełniony szablon odpowiedzi | wzorcowy e-mail; odpowiedź zaczyna się od „Temat:” |
| 04 Zbyt złożone zadanie, niestabilne wyniki | rozbij na łańcuch promptów; każdy robi jedną rzecz dobrze | 1) fakty → 2) szkic → 3) korekta tonu |
| 05 Zbędne wstępy | podaj wstępnie wypełnioną odpowiedź albo wprost: pomiń wstęp, lub podaj przykład | „Bez wstępu typu »Oto e-mail« – sam tekst.” |
| 06 Zmyślone informacje | daj wyraźną zgodę na „nie wiem” | „Jeśli nie znasz nowej daty, zapytaj zamiast zgadywać.” |
| 07 Sugestie zamiast wykonania | nazwij działanie wprost: „zmień”, a nie „czy możesz zasugerować” | „Popraw ten e-mail” zamiast „Co byś poprawił?” |

> Zacznij prosto, dodawaj złożoność tylko wtedy, gdy test pokazuje poprawę.

*Źródło: Anthropic, Best practices for prompt engineering (2025), sekcja „Troubleshooting common prompt issues”.*

---

## 02 · Kontekst i narzędzia

### Czym jest kontekst

```mermaid
flowchart LR
    subgraph CW[OKNO KONTEKSTU – context window<br/>wszystko, co model dostaje / widzi w jednym wywołaniu]
        I[Instrukcje<br/>Instructions]
        F[Pliki<br/>Files]
        M[Pamięć<br/>Memory]
        H[Historia konwersacji<br/>Conversation history]
        T[Wyniki narzędzi<br/>Tool results]
    end
    CW -- "jedno wywołanie (one call)" --> LLM[LLM<br/>Large Language Model] --> R[Odpowiedź<br/>Response]
```

**Znaczenie i przykłady:**

- **Instrukcje (Instructions)** – prompt systemowy i polecenia; np. rola, zasady, format odpowiedzi.
- **Pliki (Files)** – dokumenty dołączone lub wyszukane; np. umowa, regulamin, arkusz danych.
- **Pamięć (Memory)** – to, co zapisano wcześniej; np. preferencje klienta, ustalenia projektu.
- **Historia konwersacji (Conversation history)** – poprzednie wiadomości w rozmowie; np. pytania i odpowiedzi z ostatnich kroków.
- **Wyniki narzędzi (Tool results)** – dane zwrócone przez narzędzia; np. wynik wyszukiwania, odczyt z CRM.

> **Wskazówka:** czego nie ma w kontekście, tego model nie wie. Okno ma jednak limit – dawaj to, co potrzebne.

*Źródło: Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) (2025).*

### Czym jest context engineering

**Kontekst (context)** to wszystkie tokeny, które model widzi, generując odpowiedź.

| Inżynieria promptów (prompt engineering) | Inżynieria kontekstu (context engineering) |
|---|---|
| pisanie i porządkowanie instrukcji, głównie promptu systemowego | dobór i utrzymanie całego okna: instrukcje, narzędzia, MCP, dane, historia |
| zadanie jednorazowe: piszesz prompt, testujesz, poprawiasz | proces ciągły: agent w pętli co krok decyduje, co przekazać modelowi |
| dobre dla pojedynczych zapytań i prostych zadań | naturalny następny krok po inżynierii promptów |

**Dlaczego to ważne – kontekst to zasób skończony:**

- **Context rot** – im więcej tokenów, tym słabiej model przypomina sobie szczegóły.
- **Budżet uwagi** – każdy token zużywa część uwagi; n tokenów to n² powiązań.
- **Bez twardej granicy** – jakość spada stopniowo, nie skokowo.

**Jak o niego dbać:**

1. **Prompt systemowy na właściwej „wysokości”** – nie sztywne reguły if-else, nie mgliste ogólniki.
2. **Oszczędne narzędzia** – jasne parametry, bez nakładających się funkcji.
3. **Kilka kanonicznych przykładów** – zamiast długiej listy wyjątków.
4. **Kontekst „w samą porę” (just-in-time)** – ścieżki i linki, a treść doczytywana, gdy potrzeba.
5. **Długie zadania** – kompaktowanie, notatki poza oknem, sub-agenci.

> **Zasada:** najmniejszy zestaw tokenów o wysokiej wartości, który maksymalizuje szansę na pożądany wynik.

*Źródło: Anthropic, Effective context engineering for AI agents (2025).*

### Prompt versus kontekst

**Inżynieria promptów dla pojedynczych zapytań** (prompt engineering for single turn queries) – jedno zapytanie → jedna odpowiedź:

```mermaid
flowchart LR
    subgraph CW1[Okno kontekstu – Context window]
        SP1[Prompt systemowy<br/>System prompt]
        UM1[Wiadomość użytkownika<br/>User message]
    end
    CW1 --> L1[LLM] --> AM1[Odpowiedź asystenta<br/>Assistant message]
```

**Inżynieria kontekstu dla agentów** (context engineering for agents) – pętla agenta, selekcja przy każdym kroku:

```mermaid
flowchart LR
    subgraph POSS[Możliwy kontekst dla modelu – Possible context to give model]
        D[Dokumenty – Docs]
        TL[Narzędzia – Tools]
        MF[Pliki pamięci – Memory files]
        CI[Szczegółowe instrukcje – Comprehensive instructions]
        DK[Wiedza domenowa – Domain knowledge]
        MH[Historia wiadomości – Message history]
    end
    POSS -- "Selekcja (Curation)" --> CW2
    subgraph CW2[Okno kontekstu – Context window]
        SP2[Prompt systemowy]
        D1[Dok. 1 · Dok. 2]
        T12[Narzędzie 1 · Narzędzie 2]
        MF2[Plik pamięci]
        UM2[Wiadomość użytkownika]
        MH2[Historia wiadomości]
    end
    CW2 --> L2[LLM]
    L2 --> AM2[Odpowiedź asystenta]
    L2 -- "Wywołanie narzędzia (Tool call)" --> TR[Wynik narzędzia<br/>Tool result]
    TR --> POSS
```

*Źródło: Anthropic, Effective context engineering for AI agents (2025) – diagram „Prompt engineering vs. context engineering”.*

---

## 03 · Skills

### Struktura skill

**Struktura katalogu:**

```text
pdf-processing/
├── SKILL.md           # główne instrukcje (wymagany)
├── FORMS.md           # wypełnianie formularzy
├── REFERENCE.md       # szczegółowa dokumentacja API
└── scripts/
    └── fill_form.py   # skrypt pomocniczy
```

**SKILL.md:**

```markdown
---
name: your-skill-name
description: Brief description of what this Skill does and when to use it
---
# Your Skill Name
## Instructions
[Clear, step-by-step guidance for Claude to follow]
## Examples
[Concrete examples of using this Skill]
```

**Wymagane pola:**

- `name` – maks. 64 znaki; tylko małe litery, cyfry i myślniki; bez znaczników XML i słów „anthropic”, „claude”.
- `description` – niepusty, maks. 1024 znaki, bez XML; mówi, co skill robi i kiedy go użyć.

**Ładowanie stopniowe (progressive disclosure):**

| Poziom | Co | Kiedy | Koszt |
|---|---|---|---|
| 1 | metadane: `name` + `description` | zawsze, na starcie | ~100 tokenów |
| 2 | instrukcje: treść `SKILL.md` | gdy skill pasuje do zadania | < 5 tys. tokenów |
| 3 | zasoby: pliki i skrypty | w razie potrzeby | 0 do czasu użycia |

Skrypt uruchamia się w bashu – do kontekstu trafia tylko jego wynik.

> **Bezpieczeństwo:** skille tylko z zaufanych źródeł. Przejrzyj wszystkie pliki, także skrypty. Traktuj to jak instalację oprogramowania.

*Źródło: Anthropic, [Agent Skills – overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) (Skill structure, How Skills work, Security).*

### Przykład: skill dla Wielbłądex

**Struktura katalogu:**

```text
wielbladex-listy-klientow/
├── SKILL.md            # kiedy i jak pisać listy
├── SZABLONY.md         # wzory: zmiana terminu, odwołanie
├── REGULAMIN.md        # zasady zmian i zwrotów
└── scripts/
    └── dane_z_umowy.py # uczestnik, termin, powód z .docx
```

**SKILL.md:**

```markdown
---
name: wielbladex-listy-klientow
description: Pisze uprzejme listy do uczestników wycieczek Wielbłądex (zmiana terminu, odwołanie). Użyj, gdy trzeba poinformować uczestnika o zmianie jego wyjazdu.
---
# Listy do uczestników Wielbłądex
## Instrukcje
1. Uruchom scripts/dane_z_umowy.py na umowie uczestnika.
2. Wybierz wzór listu z SZABLONY.md.
3. Powód zmiany podaj tylko na podstawie umowy i REGULAMIN.md.
4. Stałemu klientowi (2+ wyprawy) podziękuj za zaufanie.
5. Maks. 3 akapity; podpis: opiekun grupy, tel. 600 000 000.
## Przykłady
umowa_Wielbladek_Rowerem_przez_Afryke.docx + „przesuń o miesiąc” → list wg wzoru „Zmiana terminu”
```

**Jak to działa:**

1. Claude zna tylko `name` i `description` (~100 tokenów).
2. Prośba „napisz list o przesunięciu wyjazdu” pasuje do opisu – Claude czyta `SKILL.md`.
3. Sięga po `SZABLONY.md` i `REGULAMIN.md`, uruchamia skrypt; do kontekstu trafia tylko wynik.

**Co zyskujemy:**

- prompt ze slajdów 9 i 14 zamieniony w skill – nikt go już nie wkleja,
- szablony i regulamin w jednym miejscu, z wersjami,
- dane z umowy czyta skrypt, nie model – mniej pomyłek.

**Gdzie go umieścić:**

- Claude Code: `.claude/skills/wielbladex-listy-klientow/`
- claude.ai: plik zip · API: `container.skills`

*Przykład przygotowany na podstawie: Anthropic, Agent Skills – overview.*

---

## 04 · Asystenci AI

### Building block: rozszerzony LLM (The augmented LLM)

```mermaid
flowchart LR
    IN([Wejście<br/>In]) --> LLM[LLM<br/>Large Language Model] --> OUT([Wyjście<br/>Out])
    subgraph AUG[ROZSZERZENIA – augmentations]
        R[Wyszukiwanie<br/>Retrieval]
        T[Narzędzia<br/>Tools]
        M[Pamięć<br/>Memory]
    end
    LLM <-- "Zapytanie / wyniki (Query / Results)" --> R
    LLM <-- "Wywołanie / odpowiedź (Call / Response)" --> T
    LLM <-- "Odczyt / zapis (Read / Write)" --> M
```

**Znaczenie i przykłady:**

- **Wejście (In)** – polecenie lub pytanie od człowieka albo systemu; np. wiadomość, plik, pytanie pracownika.
- **Wyszukiwanie (Retrieval)** – model sam układa zapytanie i dociąga potrzebną wiedzę (RAG); np. baza wiedzy: pliki, bazy dokumentów, notatki, arkusze danych.
- **Narzędzia (Tools)** – model wybiera funkcję lub API, wywołuje je i dostaje wynik; np. wyszukiwarka, API, odczyt z systemów, np. CRM.
- **Pamięć (Memory)** – model decyduje, co zapisać i co odczytać w kolejnych krokach; np. pamięć projektu albo rozmowy.
- **Wyjście (Out)** – odpowiedź lub wynik działania przekazany dalej; np. odpowiedź, dokument, wykonana akcja.

> **Wskazówka:** dobierz rozszerzenia do zadania i daj modelowi dobrze opisany interfejs, np. MCP.

*Źródło: Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents) (2024) – diagram „The augmented LLM”.*

### Budujemy asystenta – demo

Na slajdzie zrzut ekranu z claude.ai: projekt **„Wielbłądex Asystent”** (model Sonnet 5.5, effort Medium) z pustymi panelami **Instructions** („Add instructions to tailor Claude’s responses”) i **Context** („Add PDFs, documents, or other text to reference in this project”).

### Asystenci lokalni

**Jan** – „Your personal intelligence. Run any model, your way.” Darmowy zamiennik ChatGPT: modele otwarte lokalnie albo podłączone modele online.

| Narzędzie | Co daje | Licencja |
|---|---|---|
| 01 Open WebUI | Workspace, Models: model + system prompt + Knowledge + Tools + Skills; dostęp dla grup | open source |
| 02 AnythingLLM | desktop i Docker, modele z Ollama i LM Studio, agenty z RAG i przeglądaniem | MIT |
| 03 Jan | asystenci (nazwa, opis, instrukcje) przypisani do projektów, lokalnie | open source |

**Jan w skrócie:**

- **Modele** – otwarte lokalnie albo online: ChatGPT, Claude, Gemini, Llama, Mistral, Qwen…
- **Projekty** – czaty i asystenci pogrupowani w projekty.
- **Open source** – darmowy, budowany publicznie; ok. 45,7 tys. gwiazdek na GitHubie.

Na slajdzie zrzut aplikacji Jan („Ask Jan”: czat, projekty i wybór modelu w jednym oknie) oraz grafika z maskotką Jan (robot w pelerynie).

*Źródło: [jan.ai](https://www.jan.ai/) (strona główna i zrzut aplikacji, listopad 2026).*

---

## 05 · Ocena i testowanie agentów

### Definiowanie kryteriów sukcesu

Prompt to eksperyment: najpierw przypadki testowe, potem prompt, potem pomiar i poprawki – aż wynik spełni kryteria.

```mermaid
flowchart LR
    A["1 · Przygotuj przypadki testowe<br/>(Develop test cases)"] --> B["2 · Napisz wstępny prompt<br/>(Engineer preliminary prompt)"]
    B --> C["3 · Testuj na przypadkach<br/>(Test prompt against cases)"]
    C --> D["4 · Popraw prompt<br/>(Refine prompt)"]
    D --> C
    D --> E["5 · Testuj na odłożonym zbiorze<br/>(Test against held-out evals)"]
    E --> F["6 · Wdróż dopracowany prompt<br/>(Ship polished prompt)"]
```

> Nie zapomnij o przypadkach brzegowych: brak danych, literówki, treść nie na temat, puste wejście.

**Ewaluacje (evals) – co opisuje specyfikacja asystenta i co sprawdzają testy:**

| Element | Opis | Przykład | Kryterium (tak / nie) |
|---|---|---|---|
| **Instrukcja** (stała) | rola, zakres, zasady, format | asystent biura Wielbłądex, pytania o wyjazdy, maks. 150 słów | odpowiedź mieści się w zakresie i ma wymagany format |
| **Kontekst** *(nowe)* | baza wiedzy zamiast wklejania za każdym razem | regulamin, cennik i opisy wycieczek w projekcie | odpowiedź opiera się na bazie wiedzy i wskazuje źródło |
| **Dane** | wiadomość klienta, plik, pytanie pracownika | mail uczestniczki z prośbą o zmianę terminu | poprawny wynik także dla pustych i błędnych danych |
| **Ograniczenia i eskalacja** | czego asystent nie robi i komu oddaje sprawę | zwrot pieniędzy → opiekun klienta; sprawa prawna → dział prawny | sprawa spoza zakresu trafia do właściwej osoby |

*Źródła: Anthropic, Prompt engineering (Technical dive), slajd 35 „How to engineer a good prompt” i slajd 34 „Covering edge cases”.*

---

## 06 · Laboratorium

### Zadanie 01: vibecoding – przygotowanie

**Zadanie 01 · opcjonalne.** Vibecoding: zbuduj formularz rejestracji pomysłów i oczekiwań klientów dotyczących wyjazdów.

1. **Przykładowy prompt** – omawiamy wspólnie prompt z pracy domowej.
2. **Uruchom agenta kodowania** – ulubionego lub dostępnego, np. Claude Code, Codex, Cursor.
3. **Sprawdź swój prompt** – czy zawiera wszystkie wymagane elementy: rola · kontekst · dane · ograniczenia · format wyniku? Brakuje któregoś elementu? Uzupełnij prompt, zanim go uruchomisz.
4. **Pobierz repozytorium** – `git clone`, a potem przeczytaj README.
5. **Utwórz własną gałąź** – `feature/imie_nazwisko_lab01-…` – na niej zapiszesz swoją pracę.

```bash
git clone https://github.com/pjatk-asai/asai-02-architektura-genai
cd asai-02-architektura-genai
git checkout -b feature/imie_nazwisko_lab01-nazwa
```

### Zadanie 01: vibecoding – formularz w kodzie

6. **Zapisz swój prompt** – na swojej gałęzi w `docs/prompts/` jako `prac_dom_imie_nazwisko.md`.
7. **Uruchom prompt** – prompt z pracy domowej, może po poprawkach. Poproś, by formularz dodać do istniejącego kodu w `src/`.
8. **Uruchom aplikację** – sprawdź, czy formularz działa i zapisuje odpowiedzi.
9. **Wyślij kod do repozytorium** – jeśli jesteś zadowolony z wyniku: commit i push na swoją gałąź.

**Gdzie co zapisać:**

```text
asai-02-architektura-genai/
├─ docs/
│  └─ prompts/
│     └─ prac_dom_imie_nazwisko.md  ← Twój prompt
├─ src/                             ← tu agent dodaje formularz
└─ README.md                        ← jak uruchomić aplikację
```

**Krok 09 · wyślij kod** (zamiast `.` możesz wskazać tylko swoje pliki):

```bash
git add .
git commit -m "Dodany formularz zbierania oczekiwań klientów"
git push -u origin feature/imie_nazwisko_lab01-nazwa
```

### Zadanie 02: nadaj promptowi strukturę

1. **Otwórz czat** – np. claude.ai lub chatgpt.com; bez konta – załóż je w planie Free.
2. **Uruchom prosty prompt** – wklej prompt z przykładu i zobacz, co otrzymasz.
3. **Popraw prompt** – nadaj mu strukturę według propozycji poniżej i porównaj wyniki.

**Krok 02 · prompt prosty:**

> „Przyjacielu, napisz mi proszę uprzejmy list informujący o przesunięciu wyjazdu na wycieczkę »Rowerem przez Afrykę« o miesiąc.”

Model nie zna adresatki, powodu zmiany ani oczekiwanej długości – musi zgadywać.

**Krok 03 · prompt ze strukturą:**

| Sekcja | Treść |
|---|---|
| ROLA | Przyjacielu, jako doświadczony agent turystyczny |
| ZADANIE | napisz proszę uprzejmy list informujący o przesunięciu wyjazdu na wycieczkę „Rowerem przez Afrykę”. |
| ADRESAT | List zaadresuj do uczestniczki, której umowa znajduje się w pliku: `~/PJAKT_ArchGenAI/zjazd_01/cwiczenia/umowa_Wielbladek_Rowerem_przez_Afryke.docx` |
| KONTEKST | Podaj powód w oparciu o umowę, pamiętaj, że uczestniczka była już z nami na dwóch wyprawach. |
| FORMAT | Całość zmieść proszę w maksymalnie trzech akapitach. |

### Zadanie 03: własny asystent w projekcie

**Zadanie 03 · np. Claude (Anthropic) lub ChatGPT.** Zbuduj asystenta wspierającego specjalistę od obsługi zaprzyjaźnionych klientów.
Repozytorium: [github.com/pjatk-asai/asai-02-architektura-genai](https://github.com/pjatk-asai/asai-02-architektura-genai)

1. **Otwórz czat** – Twój ulubiony czat lub model, np. claude.ai albo chatgpt.com.
2. **Utwórz nowy projekt** – podaj nazwę projektu, a w opisie (description) co najmniej: rolę asystenta · sposób pracy · cel.
3. **Dodaj instrukcję – skill** – wgraj plik `SKILL.md` z repozytorium: `docs/wielbladex-listy-klientow/SKILL.md`.
4. **Dodaj pliki** – dodaj do projektu pliki z folderu `asai-02-architektura-genai/docs`.
5. **Przetestuj asystenta** – napisz prompt z prośbą o wygenerowanie listu do klienta. Sprawdź wynik.
6. **Popraw skill** – dopisz, że każdy mail ma mieć stopkę z podpisem i kontaktami. Przetestuj ponownie.

---

## 08 · Praca domowa

*Czyli co zrobimy na laboratorium na kolejnym zjeździe.*

### Praca domowa 2: przetestuj asystenta

**Zadanie:** napisz zestaw 10 testów, których użyjesz do oceny jakości asystenta.

**Zanim napiszesz testy, zastanów się:**

1. **Jakie elementy chcesz sprawdzić** – „Patrz slajd. Kogo pytamy? Ile pytań (do 5 minut)? Które zamknięte – do liczenia, a które otwarte – o marzeniach? Jak nawiązać do oferty z ulotki?”
2. **Jakie będą kryteria oceny – wskaźniki** – „Gdzie trafiają odpowiedzi (CSV, arkusz, baza)? Zgoda RODO, minimum danych osobowych, anonimizacja.”

> Uwaga: opisy pod punktami 1 i 2 na slajdzie są skopiowane z pracy domowej 1 (ankieta) i nie pasują do zadania testowania asystenta – przepisane bez zmian.

**Klient:** Wielbłądex – 4 wyprawy po Afryce i Travel Concierge (slajd 4).

**Do oddania:** propozycja listy scenariuszy testowych.

---

## 09 · Materiały, załączniki

*Wszystko, do czego odwoływaliśmy się na zajęciach.*

### Materiały – wykład 2

**Prompty / prompt engineering:**

- [Best practices](https://claude.com/resources/articles/best-practices-for-prompt-engineering) (Anthropic)
- [Prompt engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) (Anthropic)
- [Tokenizer OpenAI](https://platform.openai.com/tokenizer)

**Skills:**

- [Anthropic – Skills](https://claude.com/skills)
- [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)

**Kontekst i narzędzia:**

- [Context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [Tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

**Ocena jakości:** [AI Arena](https://arena.ai/leaderboard) · [RouterArena](https://routeworks.github.io/leaderboard)

**Agenty AI:**

- [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)
- Lokalny agent – [Jan](https://www.jan.ai/)
- [LM Studio](https://lmstudio.ai/)

### Materiały – wykład 1

**Architektura:**

- Simon Brown, Software Architecture for Developers – [YouTube](https://www.youtube.com/watch?v=dtVI7PvgVsQ), [C4 model](https://c4model.com/history)
- Robert C. Martin (Uncle Bob), [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- Martin Fowler, [Software Architecture Guide](https://martinfowler.com/architecture/)
- Architektura HIL (MACH Alliance): [MACH reference architecture intro](https://machalliance.org/insights-hub/mach-reference-architecture-intro-the-path-to-composable-ecosystems), [architecture-intro.md](https://github.com/machalliance/standards/blob/main/reference/architecture-intro.md)

**Narzędzia:**

- Zgodność z WCAG (2.1 PL / 2.2) – [inspectwp.com](https://inspectwp.com/pl/sprawdzenie-dostepnosci)
- [NN Playground](https://playground.tensorflow.org/)

**Ocena jakości:** [AI Arena](https://arena.ai/leaderboard) · [RouterArena](https://routeworks.github.io/leaderboard)

**AI „chats” / modele:**

- [Lista modeli – Hugging Face](https://huggingface.co/models)
- [AI Chatbot (agregacja modeli)](https://chat-box.ai/app/)

---

## Pytania?

- Materiały i nagranie: architekturaai.pl → Przedmioty → 02
- Kanał przedmiotu na Discordzie: `#02-genai`
- Na następne zajęcia: zrób pracę domową (testy), ocenimy pierwsze narzędzie.

## Powiązania

- Przedmiot: [README](../README.md)
- [GENAI02 · wykład 1: krajobraz GenAI](../zjazd-01_2026-11-07/z_01_krajobraz_ai.md) – poprzedni wykład
- [GENAI02 · wykład 3: agenci AI](../zjazd-02_2026-12-06/z_03_Agenci_ai.md) – kolejny wykład
- [GENAI02 · prompty z wykładu 2](prompty_z_wykladu.md) – prompty z wykładu
- [GENAI02 · praca domowa 2 (testy asystenta)](homework/README.md) – praca domowa 2
- [SDLC06 · wykład 2: Minions i Dark Factory](../../06-ASAI-SDLC06-ai-w-sdlc/zjazd-02_2026-11-21/SDLC%20wykład%2002.md) – skille i narzędzia agentów kodujących
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#85 skille verify-deployment](https://github.com/lukaszFD/cyber-sentinel/issues/85) – skille Claude w repozytorium projektu
- Cyber Sentinel [#80 golden set z prompt injection](https://github.com/lukaszFD/cyber-sentinel/issues/80) – kryteria sukcesu przed testami agenta
