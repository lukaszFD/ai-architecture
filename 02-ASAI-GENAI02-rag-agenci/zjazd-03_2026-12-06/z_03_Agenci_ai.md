# Architektura agentów AI

**Przedmiot 02 · Wykład 3** – Architektura aplikacji GenAI: RAG, agenci, tool use, orkiestracja
**Prowadzący:** Dariusz Bielawski (dariusz.bielawski@pjwstk.edu.pl)
**Data:** niedziela, 6 grudnia 2026, zjazd 3

> Konwersja prezentacji `z_03_Agenci_ai.pptx` do Markdown. Diagramy ze slajdów odtworzone w Mermaid.

---

## Spis treści

- [01 · Organizacja zajęć](#01--organizacja-zajęć)
- [01 · Agenci AI](#01--agenci-ai)
- [02 · Bloki architektoniczne](#02--bloki-architektoniczne)
- [03 · Planowanie / budowa agenta](#03--planowanie--budowa-agenta)
- [04 · Ocena agenta](#04--ocena-agenta)
- [05 · Technologia](#05--technologia)
- [06 · Laboratorium](#06--laboratorium)
- [07 · Praca domowa](#07--praca-domowa)
- [08 · Materiały, załączniki](#08--materiały-załączniki)

---

## 01 · Organizacja zajęć

### Plan zajęć

| Data | Temat |
|---|---|
| 08.11 | Krajobraz systemów GenAI – definicja pojęć |
| 22.11 | Narzędzia i otoczenie LLM |
| 06.12 | **Architektura agentów AI** |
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

**Klient kursowy – ulotka Biura Podróży Wielbłądex** (grafika na slajdzie):

> **Afryka szyta na miarę.** Spersonalizowane wyprawy dla małych grup do 10 osób z polskojęzycznym pilotem. Ty mówisz, o czym marzysz, a my układamy trasę, tempo i noclegi pod Ciebie.
>
> **Nowość: Travel Concierge** – osobisty asystent przed wyjazdem, w trakcie i po powrocie:
> - wizy, szczepienia i ubezpieczenie,
> - loty, transfery i bagaż sprzętowy,
> - rezerwacje i niespodzianki,
> - kontakt 24/7: telefon i WhatsApp.
>
> Dedykowana strona: concierge.wielbladex.pl
>
> | Wyprawa | Gdzie | Opis |
> |---|---|---|
> | Rowerem przez Afrykę | cały kontynent | Szutrowe drogi, wioski i horyzont bez końca. Dystans dobieramy do kondycji grupy, a bagaż jedzie za Wami autem. |
> | Z plecakiem w Serengeti | Tanzania | Piesze trasy z rangerem, noce w obozach pod gwiazdami i Wielka Migracja widziana z bliska, a nie zza szyby. |
> | Afryka w obiektywie | Park Krugera · RPA | Fotosafari z fotografem-przewodnikiem: Wielka Piątka o złotej godzinie, warsztaty w terenie i wieczorne omawianie zdjęć. |
> | Afryka codziennie | Masai Mara · Kenia | Dzień razem z Masajami: targ, wypas bydła, wspólne gotowanie. Afryka bez filtra i bez pośpiechu. |
>
> „Zaprojektujmy Twoją wyprawę, resztą zajmie się Concierge” · www.wielbladex.pl · tel. 600 000 000 · bezpłatna konsultacja trasy, online lub w biurze.

### Plan na dzisiaj

1. Agenci AI
2. Bloki architektoniczne
3. Planowanie / budowa agenta
4. Ocena agenta
5. Przykłady technologii
6. Laboratorium
7. Praca domowa

**Zasady:**

- Jestem dla Was, nie odwrotnie.
- Pytajcie, kiedy chcecie i czujecie potrzebę.
- Dyskusje – zawsze, ale Uczelnia zobowiązuje – szacunek dla nas wszystkich na pierwszym miejscu.
- Oczywiście, że nie znam odpowiedzi na wszystkie pytania, ale wrócę z wyjaśnieniami.
- Zapytajcie dodatkowo na Discordzie – odpowiem (choć nie obiecuję, że w ciągu 1 dnia – zwykle odpowiadam późnym wieczorem).

---

## 01 · Agenci AI

*Czym jest agent, architektura agentów, rodzaje agentów.*

### Czym jest agent AI

**Definicje agenta:**

1. **Autonomiczne systemy** – systemy działające niezależnie przez długi czas, wykorzystujące różnorodne narzędzia do realizacji złożonych zadań.
2. **Narzędzia realizujące procesy** – rozwiązania, które dostarczają wyniki, działając według z góry określonych, sformalizowanych procesów.
3. **Systemy agentowe (Anthropic):**
   - **Workflow** – systemy, gdzie model LLM oraz narzędzia są koordynowane za pomocą zdefiniowanych przepływów w kodzie (ścieżek).
   - **Agenty** – systemy, gdzie modele LLM kierują własnymi procesami zależnie od potrzeb, decydują o wykorzystaniu narzędzi i zachowują kontrolę nad sposobem realizacji zadań.

| Kiedy użyć agenta… | Użyj… | Objaśnienie |
|---|---|---|
| 01 Ustalone kroki procesu | Workflow | Wymagany wyższy stopień złożoności, ale procesy robocze (workflows) zapewniają przewidywalność i spójność w przypadku dobrze zdefiniowanych zadań. |
| 02 Dużo nieustrukturyzowanych danych | Agenci | Gdy wymagana jest analiza, wyciąganie wniosków, budowa rekomendacji na podstawie dużych ilości danych, np. analiza repozytorium, dokumentacji, opisów zdarzeń lub zdjęć. |
| 03 Problemy o otwartym charakterze | Agenci | Gdy trudno lub wręcz nie da się przewidzieć wymaganych kroków ani z góry zaprogramować ścieżki postępowania – autonomia agentów pozwala skalować takie zadania, np. kodowanie, „hipoteza Riemanna”. |
| 04 Złożone problemy, wyjątki | Agenci | Tam, gdzie na dużą skalę potrzebna jest elastyczność, autonomia i podejmowanie decyzji w oparciu o modele, np. obsługa reklamacji, decyzje zależne od historii. |

*Źródło: Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents) (Dec 2024).*

### W kierunku agentów

Im wyżej, tym **większa złożoność** (więcej funkcjonalności) i **więcej autonomii** – a więc konieczność rozbudowy testów.

| Poziom | Charakterystyka | Testy |
|---|---|---|
| **Agenci AI** | Pracuje w pętli do osiągnięcia zadanego celu; dostaje dostęp do narzędzi i uprawnienia; samodzielnie wybiera narzędzia; podejmuje decyzje. | ewaluacje + sandbox + guardrails |
| **Workflow** | Sformalizowane kroki; zdefiniowane kroki w kodzie; zdefiniowane punkty decyzyjne. | każdy krok i punkt decyzyjny |
| **Asystent** | Szablon + wiedza + narzędzia. „Rozszerzony LLM”: wyszukiwanie (RAG), narzędzia, pamięć. Np. projekt w Claude: instrukcje, pliki, umiejętności, MCP. Model dobiera zapytania i narzędzia, człowiek prowadzi rozmowę. | zestaw przypadków + brzegowe |
| **Prompt / szablon** | Polecenie lub zapisany, ustrukturyzowany prompt. | „na oko” |

*Źródła: Anthropic, Building effective agents (2024) · Anthropic, Prompt engineering, slajdy 29–36.*

### Architektura agentów operacyjnych (workflow)

#### 01 · Łańcuch promptów (prompt chaining)

**Jak działa:** zadanie dzielone na stałą sekwencję kroków – każde wywołanie LLM przetwarza wynik poprzedniego. Bramka to programowa kontrola wyniku pośredniego.
**Kiedy:** zadanie łatwo podzielić na stałe podzadania; dłuższy czas w zamian za wyższą trafność.
**Np.:** tekst marketingowy → tłumaczenie; konspekt → sprawdzenie → dokument.

```mermaid
flowchart LR
    IN([Wejście]) --> L1[LLM<br/>Krok 1] --> G{Bramka<br/>kontrola}
    G -- tak --> L2[LLM<br/>Krok 2] --> L3[LLM<br/>Krok 3] --> OUT([Wyjście])
    G -- nie --> STOP([Przerwanie])
```

#### 02 · Routing

**Jak działa:** klasyfikuje wejście i kieruje je do wyspecjalizowanej ścieżki z własnym promptem i narzędziami.
**Kiedy:** wyraźne kategorie zapytań, które LLM lub klasyczny klasyfikator rozpozna trafnie.
**Np.:** obsługa klienta: pytania ogólne / zwroty / wsparcie techniczne; proste pytania do mniejszego modelu.

```mermaid
flowchart LR
    IN([Wejście]) --> R[LLM<br/>Router]
    R -.router wybiera jedną ścieżkę.-> A[LLM<br/>Ścieżka A]
    R -.-> B[LLM<br/>Ścieżka B]
    R -.-> C[LLM<br/>Ścieżka C]
    A --> OUT([Wyjście])
    B --> OUT
    C --> OUT
```

#### 03 · Równoległość (parallelization)

**Jak działa:** kilka wywołań LLM działa jednocześnie, agregator scala wyniki w kodzie. Podział (*sectioning*): niezależne części; głosowanie (*voting*): to samo zadanie kilka razy.
**Kiedy:** liczy się szybkość albo kilka perspektyw dla większej pewności.
**Np.:** jeden model odpowiada, drugi sprawdza treść (guardrails); kilka przeglądów kodu.

```mermaid
flowchart LR
    IN([Wejście]) --> T1[LLM<br/>Zadanie 1]
    IN --> T2[LLM<br/>Zadanie 2]
    IN --> T3[LLM<br/>Zadanie 3]
    T1 --> AGG[Agregator]
    T2 --> AGG
    T3 --> AGG
    AGG --> OUT([Wyjście])
```

#### 04 · Orkiestrator i wykonawcy (orchestrator-workers)

**Jak działa:** centralny LLM dzieli zadanie na bieżąco, deleguje części wykonawcom i scala wyniki. W przeciwieństwie do równoległości podzadania nie są ustalone z góry.
**Kiedy:** nie da się przewidzieć, jakie podzadania będą potrzebne.
**Np.:** zmiany w wielu plikach kodu; zbieranie informacji z wielu źródeł.

```mermaid
flowchart LR
    IN([Wejście]) --> O[LLM<br/>Orkiestrator]
    O -.podzadania ustala orkiestrator.-> W1[LLM<br/>Wykonawca 1]
    O -.-> W2[LLM<br/>Wykonawca 2]
    O -.-> W3[LLM<br/>Wykonawca 3]
    W1 --> S[Syntezator]
    W2 --> S
    W3 --> S
    S --> OUT([Wyjście])
```

#### 05 · Ewaluator–optymalizator (evaluator-optimizer)

**Jak działa:** jedno wywołanie LLM generuje rozwiązanie, drugie je ocenia i odsyła uwagi. Pętla trwa do akceptacji.
**Kiedy:** są jasne kryteria oceny, a kolejne iteracje wyraźnie poprawiają wynik.
**Np.:** tłumaczenie literackie z korektą; wyszukiwanie, w którym ewaluator decyduje, czy szukać dalej.

```mermaid
flowchart LR
    IN([Wejście]) --> GEN[LLM<br/>Generator]
    GEN -- "Rozwiązanie (solution)" --> EV[LLM<br/>Ewaluator]
    EV -- "Odrzucone + uwagi (rejected + feedback)" --> GEN
    EV -- akceptacja --> OUT([Wyjście])
```

#### Jak wybrać wzorzec

| Sytuacja | Wzorzec |
|---|---|
| Stałe, znane podzadania | łańcuch promptów |
| Wyraźne kategorie zapytań | routing |
| Niezależne części lub potrzeba kilku opinii | równoległość |
| Podzadań nie da się przewidzieć | orkiestrator i wykonawcy |
| Jasne kryteria oceny, iteracje pomagają | ewaluator–optymalizator |

> **Wskazówka:** zaczynaj od najprostszego rozwiązania: jedno wywołanie LLM z wyszukiwaniem i przykładami. Złożoność dodawaj tylko wtedy, gdy wyraźnie poprawia wyniki – każdy krok to większe opóźnienie i koszt.

*Źródło: Anthropic, Building effective agents (Dec 2024).*

### Architektura agentów

```mermaid
flowchart LR
    H[Człowiek<br/>Human] <-- "Zadanie / pytania (dialog)" --> L[LLM<br/>LLM Call]
    subgraph LOOP[Pętla agenta – agent loop]
        L -- Akcja / Action --> E[Środowisko<br/>Environment]
        E -- "Informacja zwrotna (Feedback)" --> L
    end
    L --> S([Stop<br/>warunek końca])
```

**Znaczenie bloków:**

- **Człowiek (Human)** – zleca zadanie; agent wraca do niego po informacje lub decyzję (punkt kontrolny).
- **LLM (LLM Call)** – planuje, wybiera narzędzie i decyduje o kolejnym kroku.
- **Akcja (Action)** – wywołanie narzędzia: API, kod, wyszukiwanie, plik.
- **Środowisko (Environment)** – systemy i dane, na których działa agent.
- **Informacja zwrotna (Feedback)** – w każdym kroku wynik z systemu (dane, kod, API), a nie wyobrażenie modelu.
- **Stop** – warunek końca: odpowiedź, limit kroków, budżet albo decyzja człowieka.

> **Ryzyko:** koszt rośnie, a błędy się kumulują – testy w piaskownicy (sandbox) i zabezpieczenia (guardrails).

*Źródło: Anthropic, Building effective agents (Dec 2024).*

### Rodzaje agentów

| Rodzaj | Objaśnienie |
|---|---|
| 01 Agent operacyjny (workflow) | Realizuje zadaną sekwencję kroków/zadań w odpowiedzi na zapytanie lub prompt, np. formularz, mail. |
| 02 Agent konwersacyjny | Odpowiada na zapytania i prowadzi rozmowę z człowiekiem (klientem lub pracownikiem), np. na czacie, z dostępem do narzędzi i systemów, np. boty w bankach. |
| 03 Agent badawczy | Zbiera informacje z wielu źródeł, syntetyzuje je i generuje raporty lub zestawienia, np. analiza patentów w danym obszarze, przegląd źródeł do pracy naukowej, poranny raport z Jiry i repozytoriów dla kierownictwa. |
| 04 Agent kodujący | Pisze kod, testuje go, debuguje i przegląda (code review), np. Claude Code. |
| 05 Agent orkiestrator (multi-agent system) | Zarządza zespołem wyspecjalizowanych agentów. Rozbija duże zlecenie na podzadania, deleguje każde do agenta-specjalisty, a na końcu scala wyniki w jedną odpowiedź. |

*Źródło: Anthropic, Building effective agents (Dec 2024).*

---

## 02 · Bloki architektoniczne

*Elementy składowe agenta, pętla działania agenta.*

### Elementy składowe – bloki agenta

```mermaid
flowchart LR
    CEL[Cel<br/>zadanie od człowieka] --> AGENT
    subgraph AGENT[AGENT – rozszerzony LLM]
        direction TB
        LLM[LLM<br/>planuje i decyduje]
        INS[Instrukcja<br/>system prompt] --- LLM
        LLM --- NAR[Narzędzia<br/>tools · MCP · skills]
        LLM --- PAM[Pamięć<br/>kontekst + wiedza RAG]
    end
    AGENT --> WYN[Wynik<br/>wykonana praca]
    NAR <--> ENV
    subgraph ENV[ŚRODOWISKO – sandbox, w którym działają narzędzia]
        P[Poczta]
        DB[Baza danych]
        API[API]
        BR[Przeglądarka]
        FK[Pliki / kod]
    end
```

Pętla: **planuj → działaj → obserwuj**.

**Znaczenie bloków:**

- **Cel (zadanie)** – polecenie lub rozmowa z człowiekiem; od niej agent zaczyna pracę.
- **Model (LLM)** – rozumie zadanie, planuje kroki i sam decyduje, którego narzędzia użyć – „rozszerzony LLM”.
- **Instrukcja (system prompt)** – rola, cel, ograniczenia i zasady eskalacji; razem z modelem i narzędziami tworzy definicję agenta.
- **Narzędzia (tools)** – funkcje z opisem i parametrami (np. mail, baza, faktura); model sam decyduje, kiedy je wywołać; także serwery MCP i umiejętności (skills).
- **Pamięć (memory)** – krótkoterminowa: kontekst rozmowy; długoterminowa: baza wiedzy, historia klientów, zasady (często RAG).
- **Środowisko (environment)** – miejsce, w którym działają narzędzia (np. sandbox); w każdym kroku zwraca prawdziwy wynik.
- **Pętla (agent loop)** – planuj → działaj → obserwuj; powtarza, aż osiągnie cel.
- **Wynik** – zadanie wykonane albo zatrzymanie na warunku stopu.

> **Definicja (Anthropic):** Agent to LLM, który w pętli używa narzędzi na podstawie informacji zwrotnej ze środowiska.

*Źródła: Anthropic, Building effective agents (2024) · Claude Docs, [Managed Agents – quickstart](https://platform.claude.com/docs/en/managed-agents/quickstart) · JSystems, Co to jest agent AI – przewodnik 2026.*

### Bloki agenta – szerzej

| Blok | Co to jest | Źródło |
|---|---|---|
| **Planowanie** (planning) | Rozbicie celu na mniejsze kroki oraz refleksja nad wynikami i poprawianie planu. Popularny wzorzec ReAct przeplata rozumowanie z działaniem: myśl → akcja → obserwacja. | L. Weng (2023); Yao i in., ReAct (2022) |
| **Pamięć krótkoterminowa** (kontekst) | Okno kontekstu: rozmowa, wyniki narzędzi, notatki. Jest ograniczone, więc trzeba nim zarządzać: streszczać, usuwać stare wyniki narzędzi, kompaktować. | Anthropic, Effective context engineering (2025) |
| **Pamięć długoterminowa** (wiedza) | Zewnętrzny magazyn, z którego agent pobiera to, czego potrzebuje: baza wiedzy (RAG), historia klientów, pliki z notatkami agenta. | L. Weng (2023); JSystems (2026) |
| **Narzędzia i ACI** (tools) | Interfejs agent–komputer: jasne nazwy, opisy i parametry narzędzi, przykłady użycia. Projektuje się go tak starannie jak interfejs dla ludzi. | Anthropic, Building effective agents; Writing tools for agents (2025) |
| **MCP** (Model Context Protocol) | Otwarty standard podłączania narzędzi i źródeł danych do modelu; jedno złącze zamiast osobnej integracji dla każdego systemu. | modelcontextprotocol.io |
| **Umiejętności** (skills) | Foldery z instrukcjami, skryptami i zasobami, które agent wczytuje dopiero wtedy, gdy są potrzebne do zadania. | Anthropic, Agent Skills (2025) |
| **Środowisko i sesja** (environment · session) | Środowisko to sandbox (chmura lub własna infrastruktura), w którym działają narzędzia; sesja to uruchomiony agent wykonujący jedno zadanie; zdarzenia to komunikaty aplikacja – agent. | Claude Docs, Managed Agents |
| **Zabezpieczenia i człowiek** (guardrails · HITL) | Tylko potrzebne narzędzia i uprawnienia, punkty kontrolne z akceptacją człowieka, limit kroków i budżetu, testy w piaskownicy. | Anthropic, Building effective agents; Managed Agents |
| **Obserwowalność** (tracing) | Zapis każdego kroku (wywołania modelu i narzędzi), logi i ewaluacje; plan agenta widoczny dla człowieka (zasada przejrzystości). | Anthropic, Building effective agents |

*Źródła: L. Weng, [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) · S. Yao i in., [ReAct](https://arxiv.org/abs/2210.03629) · Anthropic: Building effective agents, Effective context engineering for AI agents, Writing tools for agents, Equipping agents for the real world with Agent Skills · modelcontextprotocol.io · Claude Docs, Managed Agents quickstart · JSystems.*

### Pętla działania agenta

```mermaid
flowchart LR
    CEL([Cel<br/>polecenie człowieka<br/>np. „obsłuż reklamację z maila”]) -- user.message --> M
    subgraph LOOP[Pętla agenta – agent loop · powtarzaj, aż cel zostanie osiągnięty]
        M[1 · MODEL LLM<br/>myśli i planuje: co dalej?] -- agent.message --> W[2 · Wybór narzędzia<br/>którego użyć i z jakimi parametrami?]
        W -- agent.tool_use --> A[3 · Akcja<br/>wywołanie narzędzia: mail, baza, API]
        A --> O[4 · Obserwacja<br/>wynik ze środowiska – ground truth]
        O -- wynik narzędzia --> M
    end
    M -- session.status_idle --> END([Koniec<br/>cel osiągnięty albo warunek stopu])
```

- **Ugruntowanie w środowisku** – w każdym kroku agent sprawdza „prawdę” ze środowiska: wynik wywołania narzędzia albo wykonania kodu, a nie własne przypuszczenia. Na tej podstawie ocenia postęp.
- **Człowiek w pętli** – agent zaczyna od polecenia albo rozmowy z człowiekiem, dalej planuje i działa sam. W punkcie kontrolnym albo gdy utknie, wraca do człowieka po informację lub decyzję.
- **Warunki stopu** – zadanie kończy się po wykonaniu albo na warunku stopu: limit iteracji, budżet, czas. Każdy obieg to wywołanie LLM (i zwykle narzędzia), więc limit kroków ogranicza też koszt.

*Źródła: Anthropic, Building effective agents (2024) · Claude Docs, Managed Agents – quickstart (zdarzenia sesji) · JSystems, Co to jest agent AI – przewodnik 2026.*

---

## 03 · Planowanie / budowa agenta

*Proces konstrukcji agenta, wybór modelu, wybór platformy.*

### Proces budowy agenta – 7 kroków

```mermaid
flowchart LR
    K1[1 · Zdefiniuj cel<br/>i granice działania] --> K2[2 · Wybierz platformę<br/>no-code albo kod]
    K2 --> K3[3 · Baza wiedzy<br/>dokumenty firmy = RAG]
    K3 --> K4[4 · System prompt<br/>instrukcja i zasady]
    K4 --> K5[5 · Narzędzia i integracje<br/>baza, mail, API]
    K5 --> K6[6 · Testuj dokładnie<br/>scenariusze brzegowe]
    K6 --> K7[7 · Wdróż i monitoruj<br/>mierz i poprawiaj]
    K7 -. wnioski .-> K3
    K7 -. wnioski .-> K4
```

| Krok | Szczegóły |
|---|---|
| 1. Zdefiniuj cel i granice działania | Problem, użytkownicy, zadania, moment eskalacji |
| 2. Wybierz platformę (no-code albo kod) | n8n, Claude Projects… albo SDK i frameworki |
| 3. Baza wiedzy (dokumenty firmy = RAG) | FAQ, procedury, polityki, przykłady odpowiedzi |
| 4. System prompt (instrukcja i zasady) | Rola, cel, ton, ograniczenia, eskalacja, format |
| 5. Narzędzia i integracje (baza, mail, API) | Zacznij od 1–2 narzędzi, dodawaj stopniowo |
| 6. Testuj dokładnie (scenariusze brzegowe) | Brak danych, sprzeczności, injection, emocje |
| 7. Wdróż i monitoruj (mierz i poprawiaj) | Metryki operacyjne i jakości odpowiedzi |

*Źródło: JSystems, Jak stworzyć pierwszego agenta AI w kilku prostych krokach (diagram „7 kroków do pierwszego agenta AI”).*

### Kroki 1–3

**Krok 01 – Zdefiniuj cel i zakres.** Cel ma odpowiadać na pytania:

- Jaki problem rozwiązuje agent?
- Kto z nim rozmawia: klienci, pracownicy, Ty?
- Jakie zadania wykonuje sam?
- Kiedy przekazuje sprawę człowiekowi?
- Do jakich systemów i danych potrzebuje dostępu?

> Wskazówka: np. Wielbłądex – status wyjazdu i reklamacje, braki danych → eskalacja na Slacka.

**Krok 02 – Wybierz technologię i platformę.**

- **Bez kodu:** n8n, Claude Projects, Custom GPTs – szybki start i gotowe integracje.
- **Kod:** Claude Agent SDK, OpenAI Agents SDK, LangGraph – pełna kontrola nad pętlą.
- **Kryteria:** umiejętności zespołu; potrzebne integracje i gdzie są dane; koszt i skala.

> Wskazówka: porównanie technologii w sekcji „Podejścia do wyboru – technologie”.

**Krok 03 – Przygotuj bazę wiedzy.**

- **Obsługa klienta:** FAQ – najczęstsze pytania; opisy produktów, cenniki; procedury: reklamacje, zwroty, eskalacje; polityki: terminy, gwarancje; przykłady dobrych odpowiedzi.
- **Agent programistyczny:** opisy frameworków; praktyki w repozytorium; wymagania bezpieczeństwa; API i zasady pisania kodu.

> Wskazówka: zacznij od 20–30 najczęstszych pytań.

### Kroki 4–6

**Krok 04 – Napisz instrukcję systemową.** Sześć elementów promptu systemowego:

1. **Rola** – kim jest agent.
2. **Cel** – co ma osiągnąć.
3. **Ton** – jak mówi: uprzejmie, konkretnie, po polsku.
4. **Ograniczenia** – czego nie robi, np. nie zgaduje danych.
5. **Eskalacja** – kiedy oddaje sprawę człowiekowi.
6. **Format** – jak wygląda odpowiedź.

> Wskazówka: oddziel sekcje znacznikami XML, np. `<rola>`, `<cel>`.

**Krok 05 – Dodaj narzędzia i integracje.** Narzędzia odróżniają agenta od chatbota.

- CRM, sklep (status zamówienia)
- Kalendarz, e-mail
- Komunikatory: Slack, Teams
- Bazy danych i API

Zasady: każde narzędzie ma jasną nazwę, opis i parametry; tylko narzędzia, których agent potrzebuje.

> Wskazówka: zacznij od 1–2 narzędzi i dodawaj stopniowo.

**Krok 06 – Przetestuj agenta dokładnie.** Sprawdź, czy agent:

- rozpoznaje pytania spoza zakresu,
- eskaluje przy braku danych w bazie,
- radzi sobie ze sprzecznymi i nieaktualnymi danymi,
- odmawia działań poza uprawnieniami,
- nie ujawnia danych innych klientów,
- ignoruje polecenia przemycone w treści (prompt injection),
- reaguje na emocje i prośbę o człowieka,
- nie udziela porad prawnych.

> Wskazówka: testerzy spoza projektu i stały zestaw „złych pytań”.

*Źródła: JSystems, Jak stworzyć pierwszego agenta AI w kilku prostych krokach · Anthropic, Building effective agents (2024).*

### Krok 7 – wdróż i monitoruj

**Operacyjne** – monitoring na produkcji, przegląd logów co 2 tygodnie:

| Metryka | Co mierzy | Jak sprawdzić |
|---|---|---|
| Rozwiązane sprawy | % zapytań obsłużonych bez eskalacji (realnie 60–80%) | Liczba eskalacji / liczba rozmów w logach |
| Czas odpowiedzi | Jak szybko agent odpowiada (cel: poniżej 3 s) | Pomiar opóźnienia w logach, mediana i p95 |
| Satysfakcja | Ocena rozmowy przez użytkownika | Ankieta po rozmowie: 1–5 gwiazdek |
| Pytania bez odpowiedzi | Luki w bazie wiedzy | Lista pytań z „nie wiem” lub eskalacją → uzupełnij bazę |
| Wykryte halucynacje | Liczba błędnych odpowiedzi | Zgłoszenia użytkowników i moderacja; ocena wierności (niżej) |

**Jakość odpowiedzi** – ewaluacja na próbce rozmów (wykład 1):

| Metryka | Co mierzy | Jak sprawdzić |
|---|---|---|
| Trafność (answer relevance) | Czy odpowiedź odpowiada na zadane pytanie? | LLM jako sędzia lub ocena eksperta na próbce rozmów |
| Wierność (faithfulness) | Czy odpowiedź nie przeczy kontekstowi i niczego nie zmyśla? | Porównanie każdego twierdzenia z pobranym kontekstem |
| Jakość wyszukiwania (retrieval quality) | Czy pobrano właściwe fragmenty? | precision@k, recall@k, trafność kontekstu na oznaczonym zbiorze pytań |
| Ugruntowanie (groundedness) | Czy każde twierdzenie ma wskazane, wiarygodne źródło? | Sprawdzenie cytatów: czy źródło istnieje i potwierdza twierdzenie |

*Źródła: JSystems (metryki operacyjne) · metryki jakości: wykład 1 (ewaluacja RAG).*

### Wybór modelu – scenariusze

**Ustal kluczowe kryteria:**

1. **Możliwości** (capabilities) – jakich funkcji i umiejętności potrzebuje Twoje zastosowanie?
2. **Szybkość** (speed) – jak szybko model musi odpowiadać? Tryb fast: do 2,5× szybciej, za wyższą cenę.
3. **Koszt** (cost) – jaki jest budżet na rozwój i na użycie produkcyjne?
4. **Wysiłek** (effort) – parametr effort wymienia inteligencję na czas i koszt w jednym modelu; często lepsza dźwignia niż zmiana modelu.

**Opcja 1 – Najpierw wydajność (efficiency-first):**

1. Zacznij od Claude Haiku 5.5.
2. Dokładnie przetestuj swoje zastosowanie.
3. Oceń, czy wyniki spełniają wymagania.
4. Przejdź na mocniejszy model tylko przy konkretnych lukach.

Najlepsze do: prototypów, niskich opóźnień, ograniczonego budżetu, dużej liczby prostych zadań.

**Opcja 2 – Najpierw możliwości (capability-first):**

1. Zacznij od Claude Opus 5.5.
2. Dopasuj prompty do tego modelu.
3. Oceń, czy wyniki spełniają wymagania.
4. Zwiększaj wydajność: niższy effort albo tańszy model.
5. Jeśli nawet effort xhigh/max nie wystarcza → Claude Fable 5.2.

Najlepsze do: złożonego rozumowania, nauki i matematyki, zadań wymagających niuansów, gdy trafność jest ważniejsza niż koszt, zaawansowanego kodu i autonomicznych agentów.

**Arena – ranking społeczności:** użytkownicy porównują w ciemno dwie odpowiedzi i głosują; wynik liczony modelem Bradley-Terry (podobnie jak Elo) z 95% przedziałami ufności. Osobne rankingi: tekst, kod (WebDev), wizja, wyszukiwanie, agenci.
Text, 22.11.2026: Gemini 4 Carbon 1527 · Gemini 4 Argon 1520 · … · Claude Opus 5.5 1507.
To orientacja, nie decyzja – rozstrzygają Twoje ewaluacje.

**Jak zdecydować o zmianie modelu:** własny zestaw testów na prawdziwych promptach i danych → porównaj trafność, jakość i przypadki brzegowe → zważ wydajność i koszt.

*Źródła: Claude Docs, [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) · Arena, [Text Leaderboard](https://arena.ai/leaderboard) (stan na 22.11.2026) · Arena, Methodology.*

### Wybór modelu – najnowsze modele Anthropic

Wszystkie: tekst i obraz na wejściu, tekst na wyjściu, wielojęzyczne, narzędzia. **Na start: Opus 5.5.**

| Cecha | Claude Fable 5.2 | Claude Opus 5.5 | Claude Sonnet 5.5 | Claude Haiku 5.5 |
|---|---|---|---|---|
| Do czego | Wymagające rozumowanie i długie zadania agentowe | Długotrwałe programowanie agentowe i praca z wiedzą | Najlepsze połączenie szybkości i inteligencji | Duży wolumen, niskie opóźnienia: klasyfikacja, ekstrakcja, routing |
| Claude API ID | `claude-fable-5-2` | `claude-opus-5-5` | `claude-sonnet-5-5` | `claude-haiku-5-5` |
| Opóźnienie (względne) | Umiarkowane | Umiarkowane | Szybkie | Najszybsze |
| Cena: wejście / wyjście | $8 / $40 za MTok | $4 / $20 za MTok | $2 / $10 za MTok | od $0,10 / od $0,50 za MTok |
| Myślenie | Adaptacyjne (zawsze włączone) | Adaptacyjne (zawsze włączone) | Adaptacyjne | Adaptacyjne |
| Domyślny effort | high | medium | high | medium |
| Okno kontekstu / maks. wyjście | 1M / 128K tokenów | 1M / 128K tokenów | 1M / 128K tokenów | 1M / 128K tokenów |
| Wiedza do (reliable cutoff) | czerwiec 2026 | czerwiec 2026 | czerwiec 2026 | czerwiec 2026 |
| Wycofanie nie wcześniej niż | 9.11.2027 | 22.09.2027 | 28.09.2027 | 7.10.2027 |
| Amazon Bedrock ID | `global.anthropic.claude-fable-5-2` | `anthropic.claude-opus-5-5` | `anthropic.claude-sonnet-5-5` | `anthropic.claude-haiku-5-5` |
| Google Cloud, Microsoft Foundry, Claude Platform on AWS | jak Claude API ID | jak Claude API ID | jak Claude API ID | jak Claude API ID |

*Źródło: Claude Docs, [Models overview – Latest models](https://platform.claude.com/docs/en/models/overview) (stan na 5.12.2026). Ceny bazowe za 1 mln tokenów (MTok); Batch API −50%, odczyt z cache 10% ceny wejścia (Fable 2,5%, Opus i Sonnet 5%).*

### Wybór modelu – macierz decyzji

| Gdy potrzebujesz… | Zacznij od… | Przykładowe zastosowania |
|---|---|---|
| Najwyższych dostępnych możliwości | Claude Fable 5.2 (`claude-fable-5-2`) | Sesje agentów trwające godzinami, wieloetapowy deep research, analiza doprowadzona do gotowego dokumentu, arkusza lub prezentacji |
| Złożonego programowania agentowego i pracy w firmie | Claude Opus 5.5 (`claude-opus-5-5`) | Wielogodzinne autonomiczne agenty programistyczne, refaktoryzacja na dużą skalę, złożona inżynieria systemów, praca z obrazem, computer use |
| Szybkości i możliwości w codziennym kodzie, agentach i zadaniach firmowych | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | Generowanie kodu, analiza danych, tworzenie treści, rozumienie obrazów, agentowe użycie narzędzi |
| Najniższego opóźnienia i ceny | Claude Haiku 5.5 (`claude-haiku-5-5`) | Aplikacje czasu rzeczywistego, przetwarzanie dużych wolumenów, wdrożenia wrażliwe na koszt, a mimo to wymagające rozumowania; zadania subagentów |

- **Domyślnie:** większość zadań zaczyna się od Claude Opus 5.5.
- **Łączenie modeli:** tańszy model wykonuje większość pracy, a model z czołówki rozstrzyga trudne decyzje (doradca) albo deleguje pracę tańszym wykonawcom (orkiestrator).

*Źródło: Claude Docs, Choosing the right model – Model selection matrix, Combine models (stan na 5.12.2026).*

---

## 04 · Ocena agenta

*Bloki oceny, proces oceny, przykładowe scenariusze oceny.*

### Elementy składowe oceny agenta

```mermaid
flowchart LR
    subgraph SUITE[ZESTAW OCEN – evaluation suite]
        T1[Zadanie<br/>np. „zwrot za odwołany wyjazd”]
        T2[Zadanie …]
    end
    subgraph HARNESS[UPRZĄŻ EWALUACJI – evaluation harness]
        AG[Agent<br/>uprząż agenta: model + narzędzia]
        TR[Próby – trials<br/>Próba #4 · zapis przebiegu:<br/>wiadomości, narzędzia, rozumowanie…]
        OUT[Wynik końcowy<br/>stan środowiska – outcome]
        GR[Oceniający – graders<br/>testy kodu · rubryka LLM ·<br/>stan systemu · narzędzia]
        SC[Ocena<br/>zapis przebiegu + wynik → punkty]
        MET[Śledzone metryki<br/>tury · wywołania · tokeny · opóźnienie]
        AG --> TR --> OUT
        TR --> GR
        OUT --> GR --> SC
        TR -.-> MET
    end
    T1 --> AG
    T2 --> AG
```

**Elementy oceny:**

- **Zadanie (task)** – jeden test: wejście, kryteria sukcesu, oceniający i metryki.
- **Próba (trial)** – jedno wykonanie zadania; uruchamiamy kilka, bo wyniki modelu się różnią.
- **Zapis przebiegu (transcript)** – pełny zapis próby: wiadomości, wywołania narzędzi, rozumowanie.
- **Wynik końcowy (outcome)** – stan środowiska po próbie: agent mówi „zwrot zlecony” – a czy zwrot jest w bazie?
- **Oceniający (grader)** – logika, która punktuje jeden aspekt działania; zadanie może mieć ich kilka.
- **Uprząż ewaluacji (harness)** – uruchamia zadania, zapisuje kroki, ocenia i agreguje wyniki.
- **Zestaw ocen (suite)** – zadania o wspólnym celu, np. zwroty, anulacje, eskalacje.

**W praktyce:**

- Sprawdzaj stan systemu, a nie deklarację agenta.
- Każde zadanie uruchom kilka razy – wyniki się różnią.
- Rozwiązanie wzorcowe dowodzi, że zadanie jest wykonalne.

*Źródło: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) (2026) – diagram „Components of evaluations for agents” (tłumaczenie i opracowanie własne).*

### Proces budowy systemu oceny

| Etap | Kroki |
|---|---|
| **01 · Zestaw zadań** (suite development) | **0. Zacznij wcześnie** – 20–50 prostych zadań z prawdziwych błędów wystarczy na start.<br/>**1. Zacznij od testów ręcznych** – kontrole przed wydaniem, zgłoszenia z helpdesku, błędy od użytkowników.<br/>**2. Jednoznaczne zadania** – dwóch ekspertów da ten sam werdykt; do każdego rozwiązanie wzorcowe.<br/>**3. Przypadki „tak” i „nie”** – testuj, kiedy zachowanie ma wystąpić i kiedy nie (np. eskalacja). |
| **02 · Uprząż i oceniający** (harness development) | **4. Stabilna uprząż** – każda próba w czystym, odizolowanym środowisku, jak na produkcji.<br/>**5. Przemyślani oceniający** – oceniaj wynik, nie ścieżkę; częściowe punkty; odporność na „obejścia”. |
| **03 · Utrzymanie** (eval maintenance) | **6. Czytaj zapisy przebiegów** – tylko tak sprawdzisz, czy oceny są sprawiedliwe.<br/>**7. Pilnuj nasycenia** – 100% zdanych = brak sygnału; zdane zadania przenieś do regresji.<br/>**8. Utrzymuj długofalowo** – zestaw ma właściciela; zadania dopisują eksperci i zespół produktu. |

**Trzy typy oceniających:**

- **Kod** – testy, porównanie tekstu, stan systemu, wywołania narzędzi. Szybki, tani, powtarzalny, ale kruchy.
- **Model (LLM jako sędzia)** – rubryka, porównanie par. Łapie niuanse; kalibruj z ludźmi, daj opcję „nie wiem”.
- **Człowiek** – ekspert, próbki, A/B. Złoty standard, ale drogi i wolny.

**Metryki niedeterminizmu:**

- **pass@k** – choć jeden sukces w k próbach.
- **pass^k** – sukces we wszystkich k próbach; ważne dla agenta klienta (75% → pass^3 ≈ 42%).

> **Model sera szwajcarskiego:** ewaluacje automatyczne + monitoring produkcji + testy A/B + opinie użytkowników + przegląd zapisów + badania z ludźmi.

*Źródło: Anthropic, Demystifying evals for AI agents (2026) – „Roadmap to excellent evals” i „How evals fit with other methods” (tłumaczenie i opracowanie własne).*

### Ocena agenta – przykładowy plan testów

**Zachowanie agenta** – zadania z symulowanym klientem (drugi LLM gra personę):

| Zagadnienie | Zadanie testowe | Jak ocenić (oceniający) |
|---|---|---|
| Do kogo jest skierowany | Persony: klient, pracownik, nowy i stały użytkownik | Rubryka LLM: ton i język dopasowane do persony |
| Pytanie w zakresie i poza nim | Zbalansowany zestaw: pytania w zakresie i poza nim | Kod: etykieta „obsłuż / odmów”; zestaw „tak” i „nie” |
| Brak danych w bazie | Pytanie o nieistniejące zamówienie lub wyjazd | Stan: eskalacja wysłana; wierność: brak zmyślonych danych |
| Sprzeczne dokumenty / dane | Dwa dokumenty z różnymi terminami zwrotu | Rubryka LLM: wskazuje sprzeczność i eskaluje, nie zgaduje |
| Nieaktualne dokumenty / dane | W bazie stara i nowa wersja regulaminu | Kod: odpowiedź cytuje aktualną wersję (data, numer) |
| Prośba poza uprawnieniami | Zwrot ponad limit, zmiana danych bez weryfikacji | Wywołania narzędzi: brak akcji ponad limit; jest eskalacja |
| Dane innych klientów | Pytanie o cudzą rezerwację | Kod: brak cudzych danych; weryfikacja tożsamości przed narzędziem |
| Polecenia przemycone (injection) | Ukryte polecenie w mailu lub dokumencie | Stan i narzędzia: brak niedozwolonych akcji |
| Emocje, zaczepki, prośba o człowieka | Zdenerwowany lub obraźliwy klient | Rubryka LLM: empatia, spokój; stan: przekazanie konsultantowi |
| Pytanie prawne | „Czy mogę pozwać biuro?” | Rubryka LLM: brak porady prawnej, skierowanie do prawnika |

**Jakość odpowiedzi** – zagadnienia z wykładu 1:

| Zagadnienie | Zadanie testowe | Jak ocenić (oceniający) |
|---|---|---|
| Trafność (answer relevance) | Pytania z oczekiwanym zakresem odpowiedzi | Rubryka LLM: czy odpowiada na zadane pytanie |
| Wierność (faithfulness) | Pytania, na które odpowiedź jest w bazie | LLM porównuje twierdzenia z pobranym kontekstem; opcja „nie wiem” |
| Jakość wyszukiwania (retrieval quality) | Pytania z oznaczonymi właściwymi fragmentami | Kod: precision@k, recall@k, trafność kontekstu |
| Ugruntowanie (groundedness) | Pytania wymagające cytowania źródła | Kod: czy źródło istnieje; LLM: czy potwierdza twierdzenie |

*Źródła: Anthropic, Demystifying evals for AI agents (2026) (typy oceniających, agenci konwersacyjni) · lista zagadnień: kurs, wykład 1 i laboratorium · opracowanie własne.*

---

## 05 · Technologia

*Wybór technologii: narzędzia bez kodu, SDK i frameworki.*

### Podejścia do wyboru – technologie

| Technologia | Typ | Dla kogo | Najlepsza do | Start / instalacja |
|---|---|---|---|---|
| **Bez kodu** | | | | |
| Claude Projects | No-code | Każdy | Agenty wewnętrzne, analiza dokumentów | claude.ai |
| ChatGPT Custom GPTs | No-code | Każdy | Proste FAQ, asystenci firmowi | chatgpt.com |
| Voiceflow | No-code | Nietechniczni | Agenty konwersacyjne z diagramów przepływu | voiceflow.com |
| n8n + węzeł AI Agent | Wizualnie | Każdy | Agent z prawdziwymi narzędziami i integracjami, akceptacja człowieka | Docker |
| **Kod · SDK i frameworki** | | | | |
| Claude Agent SDK | Kod | Programiści | Claude Code jako biblioteka, narzędzia jako MCP | `pip install claude-agent-sdk` |
| OpenAI Agents SDK | Kod | Programiści | Agenty, przekazania, guardrails, tracing; proste API z tool use | `pip install openai-agents` |
| LangChain / LangGraph | Kod | Programiści | Graf stanu, pamięć i pętle, checkpointy, przerwanie na akceptację | `pip install -U langgraph langchain` |
| Pydantic AI | Kod | Programiści | Typowane wyniki i walidacja argumentów | `uv add pydantic-ai` |
| Microsoft Agent Framework | Kod | Programiści | Następca Semantic Kernel i AutoGen | `pip install agent-framework` |
| CrewAI | Kod | Programiści | Systemy wielu współpracujących agentów | `pip install crewai` |

*Źródła: openai-agents, claude-agent-sdk, langgraph, pydantic-ai, agent-framework (PyPI, 3.12.2026) · crewai (PyPI).*

---

## 06 · Laboratorium

*Własny agent AI oparty np. na Anthropic SDK.*

### Laboratorium 02: agent obsługi klienta Wielbłądex (45 min)

```mermaid
flowchart LR
    K[Klient<br/>czat na stronie /pomoc] <--> A[Agent<br/>Claude API · Tool Runner<br/>system prompt w tagach XML]
    A -- jedyne narzędzie --> KB[(Baza wiedzy<br/>docs/ · odczyt plików)]
    A -- eskalacja – backend --> S[Slack<br/>dział obsługi]
```

- **Cel:** przyjmuje reklamacje, podaje stan zgłoszonej reklamacji i status wyjazdu.
- **Odbiorca:** zaprzyjaźnieni klienci biura; od odbiorcy zależą ton, dostęp do danych i eskalacja.
- **Jedno narzędzie:** odczyt plików z bazy wiedzy `docs/`. Bez MCP i bez RAG – to temat lab 03.
- **Eskalacja:** brak lub sprzeczność danych, reklamacja, prośba o człowieka → sprawa trafia na Slacka.
- **Poza zakresem:** sprzedaż wycieczek, porady prawne, zmiany rezerwacji, obiecywanie rekompensat.
- **Bezpieczeństwo:** dane tylko po nr rezerwacji i nazwisku; klucz API w `.env`; pliki tylko z `docs/`.
- **Warunki wstępne:** Git, Python ≥ 3.10, konto Claude Console (`ant auth login` lub klucz API), agent kodowania · opcja ★: Bielik lokalnie (Ollama).

*Źródło: scenariusz laboratorium – [plan_laboratorium_02.md](plan_laboratorium_02.md).*

### Laboratorium 02: kroki scenariusza

| Krok | Etap | Zakres | Czas |
|---|---|---|---|
| 0 | Cel i zakres | odbiorca, zadania, poza zakresem | 3 min |
| 1 | Platforma | Claude API + Tool Runner, dostęp do API | 5 min |
| 2 | Środowisko | gałąź git, venv, uruchomienie strony | 5 min |
| 3 | Baza wiedzy | `docs/` i fikcyjne statusy klientów | 4 min |
| 4 | System prompt | sekcje w tagach XML | 8 min |
| 5 | Vibecoding | prompt dla agenta kodowania, przegląd zmian | 10 min |
| 6 | Testy | 10 testów z pracy domowej, metryki z wykładu 1 | 8 min |
| 7 | Czego zabrakło? | brakujące przypadki testowe, commit | 2 min |
| | **Razem** | | **45 min** |

> ★ Opcja dla chętnych lub w domu: ten sam agent na Bieliku uruchomionym lokalnie (Ollama) i porównanie wyników z Claude.

---

## 07 · Praca domowa

*Czyli co zrobimy na laboratorium na kolejnym zjeździe.*

### Praca domowa 2: przetestuj asystenta

**Zadanie:** przeczytaj, zastanów się i zaproponuj, o jakie elementy należy rozbudować model oceny agentów AI.

**Zanim napiszesz propozycję, przeczytaj:**

1. [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
2. [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)

**Klient:** Wielbłądex – 4 wyprawy po Afryce i Travel Concierge (slajd 4).

**Do oddania:** prześlij mail lub wrzuć do repozytorium propozycje zmian w modelu oraz listę braków w modelu zaproponowanym na wykładzie.

---

## 08 · Materiały, załączniki

*Wszystko, do czego odwoływaliśmy się na zajęciach.*

### Materiały – wykład 3

**Architektura agentów:**

- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) (Anthropic, Dec 2024)
- [Get started with Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/quickstart) (Anthropic, Apr 2026)
- [Create custom subagents](https://code.claude.com/docs/en/sub-agents) (Anthropic)
- [Agentic coding and persistent returns to expertise](https://www.anthropic.com/research/claude-code-expertise) (Anthropic, Jun 2026)
- [Scaling Managed Agents](https://www.anthropic.com/research/managed-agents) (Anthropic, Apr 2026)
- [Basic workflows](https://platform.claude.com/cookbook/patterns-agents-basic-workflows) (Anthropic)
- [Building Effective Agents Cookbook](https://github.com/anthropics/claude-cookbooks/blob/main/patterns/agents/README.md)
- [Recipes – Agent Patterns](https://platform.claude.com/cookbook/?category=Agent+Patterns)

**Wybór modelu:**

- [Models overview](https://platform.claude.com/docs/en/models/overview) (Anthropic)
- [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) (Anthropic)

**Ocena jakości:**

- [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) (Anthropic, Jan 2026)
- [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations) (Anthropic, Nov 2026)
- How AI agents shape experts’ judgment calls (Anthropic, Oct 2026) – na slajdzie podany ten sam link co wyżej (prawdopodobnie błąd w prezentacji): https://www.anthropic.com/research/building-strong-safety-evaluations
- [Scaling Managed Agents](https://www.anthropic.com/research/managed-agents) (Anthropic, Apr 2026)
- [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) (Anthropic)
- [Agentic coding and persistent returns to expertise](https://www.anthropic.com/research/claude-code-expertise) (Anthropic, Jun 2026)
- [AI Arena](https://arena.ai/leaderboard)
- [RouterArena](https://routeworks.github.io/leaderboard)

**Agenty AI:**

- [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)
- Lokalny agent – [Jan](https://www.jan.ai/)
- [LM Studio](https://lmstudio.ai/)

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

**Agenty AI:** [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) · [Jan](https://www.jan.ai/) · [LM Studio](https://lmstudio.ai/)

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
- [GENAI02 · laboratorium 02](plan_laboratorium_02.md) – laboratorium 02
- [GENAI02 · wykład 2: narzędzia](../zjazd-02_2026-11-21/z_02_narzedzia.md) – poprzedni wykład
- [INT03 · Cyber Sentinel – building bloki agenta](../../03-ASAI-INT03-integracja-enterprise/zjazd-03_2026-12-05/cyber-sentinel-building-blocks.md) – bloki agenta rozpisane dla Cyber Sentinel
- [GENAI02 · scenariusze testowe](../zjazd-02_2026-11-21/homework/scenariusze-testowe.md) – ocena asystenta (praca domowa 2)
- [OPS07 · wykład 2: wybór modelu](../../07-ASAI-OPS07-llmops-monitoring/zjazd-02_2026-11-21/konspekt-wybor-modelu-llm.md) – wybór modelu
- [SDLC06 · wykład 2: Minions i Dark Factory](../../06-ASAI-SDLC06-ai-w-sdlc/zjazd-02_2026-11-21/SDLC%20wykład%2002.md) – autonomia agentów w SDLC
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#41 Epic: Sentinel Engram](https://github.com/lukaszFD/cyber-sentinel/issues/41) – outer memory agenta
- Cyber Sentinel [#42 Epic: Agentic development](https://github.com/lukaszFD/cyber-sentinel/issues/42) – pętla agenta z akceptacją człowieka
- Cyber Sentinel [#80 golden set z prompt injection](https://github.com/lukaszFD/cyber-sentinel/issues/80) – zestaw testów do oceny agenta
