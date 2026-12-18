# Krajobraz systemów GenAI

**Przedmiot 02 · Wykład 1** – Architektura aplikacji GenAI: RAG, agenci, tool use, orkiestracja
**Prowadzący:** Dariusz Bielawski (dariusz.bielawski@pjwstk.edu.pl)
**Data:** niedziela, 8 listopada 2026, zjazd 1

> Konwersja prezentacji `z_01_krajobraz_ai.pptx` do Markdown. Diagramy ze slajdów odtworzone w Mermaid.

---

## Spis treści

- [01 · Organizacja zajęć](#01--organizacja-zajęć)
- [02 · Podstawowe pojęcia](#02--podstawowe-pojęcia)
- [03 · Radosna przygoda z AI](#03--radosna-przygoda-z-ai)
- [04 · Architektura AI w organizacji](#04--architektura-ai-w-organizacji)
- [05 · Architektura systemów AI](#05--architektura-systemów-ai)
- [06 · Ocena jakości rozwiązania](#06--ocena-jakości-rozwiązania)
- [07 · Obserwowalność](#07--obserwowalność)
- [08 · Praca domowa](#08--praca-domowa)
- [09 · Materiały, załączniki](#09--materiały-załączniki)

---

## 01 · Organizacja zajęć

*Plan wykładów, laboratoria, prace domowe, zaliczenia.*

### Plan zajęć

| Data | Temat |
|---|---|
| 08.11 | **Krajobraz systemów GenAI – definicja pojęć** |
| 22.11 | Narzędzia i otoczenie LLM |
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

1. Organizacja
2. Podstawowe pojęcia
3. Zaczynamy radosną przygodę z AI
4. Architektura AI w organizacji
5. Architektura systemów AI
6. Ocena jakości rozwiązania
7. Obserwowalność
8. Praca domowa

**Zasady:**

- Jestem dla Was, nie odwrotnie.
- Pytajcie, kiedy chcecie i czujecie potrzebę.
- Dyskusje – zawsze, ale Uczelnia zobowiązuje – szacunek dla nas wszystkich na pierwszym miejscu.
- Oczywiście, że nie znam odpowiedzi na wszystkie pytania, ale wrócę z wyjaśnieniami.
- Zapytajcie dodatkowo na Discordzie – odpowiem (choć nie obiecuję, że w ciągu 1 dnia – zwykle odpowiadam późnym wieczorem).

---

## 02 · Podstawowe pojęcia

*Czym jest architektura i czy AI jest jej częścią.*

### Czym jest architektura

**Simon Brown** (Software Architecture for Developers – [YouTube](https://www.youtube.com/watch?v=dtVI7PvgVsQ), [C4 model](https://c4model.com/history)):

- **Struktura** – podział rozwiązania na komponenty, moduły oraz ich wzajemne interakcje.
- **Działanie** – proces zrozumienia, budowania wizji, podejmowania decyzji napędzanych wymaganiami, komunikacji oraz sprawowania przywództwa technicznego.

**Martin Fowler** ([Software Architecture Guide](https://martinfowler.com/architecture/)):

- **Decyzje trudne do odwrócenia** – architektura skupia się na rzeczach o dużej wadze (np. wybór technologii, główny szkielet systemu, podział na komponenty), których zmiana w późniejszej fazie jest kosztowna.
- **Wspólna wizja** – nie jest dokumentem stworzonym raz na zawsze przez „architekta w wieży z kości słoniowej”, lecz żywym kontraktem zespołu. Wszyscy deweloperzy powinni rozumieć kierunek, w jakim zmierza system.
- **Ekonomia oprogramowania** – dobra architektura zmniejsza tzw. *cruft* (bałagan i dług techniczny), obniża koszty rozwoju w długim terminie i przyspiesza dostarczanie nowych funkcji.

### Obszary zainteresowania architektury systemów AI

| Obszar | Architektura (klasyczna) | Architektura systemów AI |
|---|---|---|
| 01 Użytkownicy | Kto jest odbiorcą systemu: role, uprawnienia, ścieżki użytkownika. | Kto rozmawia z AI i w jakiej roli (prompt systemowy); czyje uprawnienia dziedziczy model lub agent; człowiek w pętli. |
| 02 Aplikacje (warstwa aplikacji) | Komponenty, aplikacje wewnętrzne, interfejsy (API, UI). | Asystenci, agenci, narzędzia (tool use), serwery MCP, harness agenta; interfejs konwersacyjny. |
| 03 Systemy zewnętrzne | Otoczenie rozwiązania: integracje, uwierzytelnianie i autoryzacja systemów zewnętrznych. | Dostawcy modeli (API), zewnętrzne narzędzia i serwery MCP; zakres uprawnień agenta (OAuth, zasada minimalnych uprawnień). |
| 04 Orkiestracja i automatyzacja | Procesy biznesowe, workflow, integracja usług (kolejki, BPM). | Łańcuchy promptów, workflow z LLM, pętle agentowe, współpraca agentów; routing i kaskadowanie modeli. |
| 05 Dane | Integracje, dostępność, wolumeny, kategorie danych (RODO), ochrona i udostępnianie. | Bazy wiedzy i RAG (embeddingi, bazy wektorowe), aktualność i pochodzenie danych; co trafia do promptu i do dostawcy. |
| 06 Modele | Silniki reguł i logika biznesowa (algorytmy deterministyczne). | Wybór modelu: lokalny czy w chmurze (API), plany i limity, fine-tuning, wersjonowanie i wymiana modeli. |
| 07 Infrastruktura | Chmura czy on-premise, wolumetria, capacity planning, skalowalność, wysoka dostępność, centra zapasowe, firewalle, IDP (IDS/IPS, wykrywanie włamań). | Jak obok, a do tego: GPU lub API dostawcy, limity tokenów i zapytań, opóźnienia odpowiedzi, brama AI (AI gateway). |
| 08 Bezpieczeństwo | OWASP Top 10, zarządzanie tożsamością i sekretami, ochrona systemów wrażliwych. | OWASP Top 10 for LLM: prompt injection, wyciek danych, nadmierne uprawnienia agentów; guardrails, DLP (Data Loss Prevention – blokowanie wycieku danych). |
| 09 Monitoring i ewaluacja (ocena rozwiązań) | Jakość komponentów, stabilność, logi, metryki, SLA. | Ocena jakości odpowiedzi (ewaluacja, LLM-as-a-judge), halucynacje, śledzenie promptów i wywołań narzędzi (tracing). |
| 10 Koszty | Całkowity koszt posiadania (TCO): licencje, infrastruktura, utrzymanie. | TCO plus koszt tokenów; optymalizacja przez routing modeli, dobór modelu do zadania i cache. |
| 11 Regulacje i governance | RODO, dostępność: WCAG, EAA (Europejski akt o dostępności); DORA (odporność cyfrowa finansów), NIS2 (cyberbezpieczeństwo). | AI Act (klasy ryzyka, przejrzystość), firmowe zasady użycia AI, rejestr systemów AI, ISO/IEC 42001. |

### Czym się nie zajmiemy

| # | Poza zakresem przedmiotu 02 | Gdzie tego szukać | Czym się zajmiemy w przedmiocie 02 |
|---|---|---|---|
| 01 | **Architekturą jako taką** – perspektywy architektoniczne, notacje UML i C4 (możemy z nich korzystać, ale ich nie uczymy). | zakładamy podstawy | ✓ Architekturą aplikacji GenAI: RAG, agenci, tool use, orkiestracja |
| 02 | **Architekturą korporacyjną** – krajobraz aplikacyjny, decyzje build / buy / SaaS, governance inicjatyw AI. | → przedmiot 03 | ✓ Umiejscowieniem aplikacji AI w organizacji |
| 03 | **Wdrożeniem i utrzymaniem** – otoczenie modelu na produkcji: LLM gateway (np. LiteLLM), proxy, monitoring, CI/CD. | → przedmiot 07 | ✓ Wyborem rozwiązania: kiedy proste wystarczy, a kiedy złożoność jest niezbędna |
| 04 | **Bezpieczeństwem i regulacjami** – prompt injection, shadow AI, EU AI Act i RODO jako wymagania – w szczegółach. | → przedmiot 08 | ✓ Eksperymentem: składamy systemy z gotowych komponentów i obserwujemy, jak działają |

---

## 03 · Radosna przygoda z AI

*Gdzie zaczyna się używanie LLM/AI w organizacji.*

### Różne możliwości, trzy częste drogi

| Prompting | Vibe coding | Shadow AI |
|---|---|---|
| **Jak szybko dostarczam.** Rozmawiam z AI zgodnie z moją najlepszą wiedzą i doświadczeniem. | **Piszę oprogramowanie.** Proces developerski oparty na mojej wiedzy, tutorialach. Liczy się dostarczenie produktu, sukces zamiast np. testów bezpieczeństwa. | **Mam własne AI.** Omijam blokady lub w organizacji ich nie ma (np. openai.com) – telefon? Korzystam z własnego dostępu. Realizuję prace zlecone w firmie w zewnętrznych narzędziach. |

> **Rozważ konsekwencje:** to podejście uczy i sprawia frajdę, ale generuje ryzyko.

### Konsekwencje

1. **Koszty** – przekraczamy budżety na systemy AI albo sami płacimy (!?). Kradzież budżetu, wyciek kluczy API.
2. **Wycieki danych** – dane firmy, informacje wrażliwe trafiają do zewnętrznych modeli – nasza własność intelektualna może zostać użyta do trenowania publicznych modeli.
3. **Wynik oparty na moim doświadczeniu** – wyniki oparte na doświadczeniu, umiejętnościach, praktykach / podejściu poszczególnych osób. Nieustrukturyzowane wyniki, produkty bez oparcia w procesach / praktykach / frameworkach.
4. **Ukryte podatności** – ataki na „warstwę logiki”, manipulacje instrukcjami modelu, brak zgodności z regulacjami wewnętrznymi i zewnętrznymi, wstrzyknięcie „surowego” wyjścia do systemów.

> **Rozważ:** brak kontroli nad promptami (użyciem AI) – utrata kontroli nad danymi firmy, jakością i bezpieczeństwem.

### Architektura „Shadow AI”

```mermaid
flowchart LR
    P[Pracownik<br/>chce szybciej dowieźć wynik]
    subgraph FIRMA[W FIRMIE – reguły, uprawnienia, kontrola]
        GW[Firmowa brama AI<br/>SSO · DLP · logi · limity]
        M[Zatwierdzony model AI<br/>umowa, dane nie trenują modelu]
        GW --> M
        subgraph DANE[MA DOSTĘP DO]
            D1[Dokumenty firmy]
            D2[Kod źródłowy]
            D3[Dane klientów]
        end
    end
    subgraph POZA[POZA FIRMĄ – zewnętrzne AI · BEZ KONTROLI FIRMY]
        A[Publiczny czat LLM<br/>prywatne konto, często z telefonu]
        B[Prywatny klucz API<br/>płaci pracownik, firma nie widzi ruchu]
        C[Zewnętrzny agent / wtyczka<br/>dostaje pliki, maile i uprawnienia firmy]
    end
    P -- "✓ zgodnie z regułami firmy" --> GW
    P -- "A · omijam blokady: prywatny telefon" --> A
    P -- "B · korzystam z własnego dostępu" --> B
    P -- "C · praca firmowa w obcym narzędziu" --> C
    DANE -. "!" .-> POZA
```

**Skutki:** brak logów i audytu · wyciek danych firmy · koszty poza budżetem · ukryte podatności.

---

## 04 · Architektura AI w organizacji

*Jakie podejścia do zarządzania architekturą AI.*

### Adopcja AI zgodnie z regułami firmy

```mermaid
flowchart TB
    APP[Aplikacje<br/>systemy firmy] --> GW
    AG[Agenci AI<br/>automatyzacje] --> GW
    U[Użytkownicy<br/>czat, IDE, biuro] --> GW
    subgraph GW[FIRMOWA BRAMA AI – AI GATEWAY · jedno API zgodne z OpenAI]
        direction LR
        S1[01 Bezpieczeństwo<br/>SSO, DLP, guardrails]
        S2[02 Ruch<br/>limity, kolejki, cache semantyczny]
        S3[03 Routing<br/>wybór modelu, fallback]
        S4[04 Budżet<br/>koszty per zespół, alerty]
    end
    GW --> CL[CHMURA<br/>OpenAI · Anthropic · Google<br/>dostawcy z umową, dane nie trenują modeli]
    GW --> SH[SELF-HOSTED<br/>Ollama · vLLM<br/>modele lokalne, dane zostają w firmie]
```

**Dlaczego centralizacja:**

- ✓ **Wspólny cache semantyczny** – to samo pytanie nie kosztuje dwa razy.
- ✓ **Jedno miejsce na poświadczenia** – klucze API nie krążą po zespołach.
- ✓ **Jeden punkt egzekwowania** – polityki, limity i logi w jednym miejscu.

> **Wniosek:** jedno miejsce governance = jedno miejsce audytu. To przeciwieństwo Shadow AI – każde użycie AI przechodzi przez bramę.

### HIL – Horizontal Integration Layers

```mermaid
flowchart TB
    subgraph KAN[KANAŁY CYFROWE]
        direction LR
        K1[Strony WWW]
        K2[Sklep online]
        K3[Agenci i interfejsy AI]
        K4[POS]
        K5[Aplikacja mobilna]
    end
    FE[Kompozycja doświadczeń i frontend<br/>dostarczanie i skalowanie]
    subgraph DOL[DATA ORCHESTRATION LAYER = AI HIL]
        direction LR
        O1[API Orchestration<br/>routing, sekwencje, cache]
        O2[Content & Data Delivery<br/>RAG, kontekst i pamięć agentów]
        O3[AI / Experience Orchestration<br/>routing modeli, MCP / A2A]
        O4[Zero-Trust Barrier<br/>PII, auth, polityki OPA]
    end
    subgraph DOM[USŁUGI DOMENOWE]
        direction LR
        U1[Treści]
        U2[Sprzedaż]
        U3[Wyszukiwanie]
        U4[Lojalność]
        U5[Zaangażowanie]
    end
    subgraph DIL[DATA INTEGRATION LAYER – integracja z systemami źródłowymi]
        direction LR
        S1[MDM]
        S2[ERP]
        S3[OMS]
        S4[CRM]
        S5[BI]
    end
    KAN --> FE --> DOL --> DOM --> DIL
```

*Na podstawie: MACH Alliance Reference Architecture Diagram for Agentic Commerce, Interoperability WG, październik 2025.*

### HIL: warstwy zamiast point-to-point

```mermaid
flowchart LR
    subgraph P2P["Point-to-point: M × N = 9 połączeń"]
        direction LR
        a1[K1] --- b1[S1]
        a1 --- b2[S2]
        a1 --- b3[S3]
        a2[K2] --- b1
        a2 --- b2
        a2 --- b3
        a3[K3] --- b1
        a3 --- b2
        a3 --- b3
    end
    subgraph HILX["HIL: M + N = 6 połączeń"]
        direction LR
        c1[K1] --- H((HIL))
        c2[K2] --- H
        c3[K3] --- H
        H --- d1[S1]
        H --- d2[S2]
        H --- d3[S3]
    end
```

**MACH Alliance wskazuje powody:**

1. **Brak wąskiego gardła** – bez warstwy pośredniej API-first daje M × N połączeń.
2. **Różne tempo zmian** – frontend zmienia się codziennie, ERP raz na rok.
3. **Plug-and-play** – każdy komponent wdrażany, skalowany i wymieniany osobno.
4. **Izolacja bezpieczeństwa** – systemy źródłowe za barierą zero-trust, nie w internecie.
5. **Kompozycyjność** – doświadczenie złożone z najlepszych komponentów.

> **MACH Alliance:** „Traktuj tę warstwę jak produkt infrastrukturalny zespołu platformowego – mierzony opóźnieniem, niezawodnością i zgodnością z politykami, a nie liczbą funkcji.”

### Architektura AI Native

**Cel:** atrybuty jakościowe – wydajność · modyfikowalność · utrzymywalność · dostępność – w ograniczeniach biznesowych: koszt (CAPEX i OPEX) · czas · regulacje.

**Harnessability** – co sprawia, że agenci AI dobrze pracują z naszym kodem:

1. **Kontekst** – modularyzacja: strategiczna (bounded contexts), taktyczna (elementy konstrukcyjne), techniczna (porty i adaptery). Język wymagań = język kodu.
2. **Wspólne zrozumienie** – mniej „magii” frameworków: konwencji, proxy, automatycznych maperów. Kod zrozumiały w jednym miejscu.
3. **Weryfikowalność** – agent wciąż halucynuje, więc potrzebne są bramki deterministyczne: kompilator i typy, analiza statyczna, testy architektury.
4. **Przygotowanie dla AI** – narzędzia z własnymi skillami i serwerami MCP; popularne, stabilne i niezbyt złożone.

**Fundament:** architektury oparte o SDK, warstwy np. HIL – nowe funkcje jako pluginy, rozbudowa SDK / frameworku.

> To my proponujemy architekturę – agent pracuje w jej obrębie. Nie chodzi o to samo, tylko szybciej, ale o wykorzystanie przewag AI.

---

## 05 · Architektura systemów AI

*Wzorce, klasy aplikacji, hierarchia rozwiązań AI.*

### Hierarchia rozwiązań AI

```mermaid
flowchart TB
    AI["01 · AI – sztuczna inteligencja<br/>systemy symulujące ludzką inteligencję: rozpoznają reguły i wzorce"]
    ML["02 · ML – uczenie maszynowe<br/>systemy uczące się na podstawie danych"]
    DL["03 · DL – głębokie uczenie<br/>wielowarstwowe sieci neuronowe"]
    GEN["04 · GenAI – generatywne AI<br/>tworzy nowe treści: tekst, obraz, dźwięk, kod"]
    LLM["05 · LLM – duże modele językowe<br/>generują tekst, przewidując kolejny token"]
    LRM["06 · LRM – duże modele rozumujące<br/>najpierw planują („myślą”), potem odpowiadają"]
    AI --> ML --> DL --> GEN --> LLM --> LRM
    LRM --> A1
    subgraph APPS[07 · ROSNĄCA AUTONOMIA I ZŁOŻONOŚĆ]
        direction LR
        A1[07/1 Asystent / Chat<br/>odpowiada na pytania w jednym kroku] --> A2[07/2 RAG / Narzędzia<br/>sięga do wiedzy firmy i wywołuje API]
        A2 --> A3[07/3 Agent<br/>sam planuje kroki i podejmuje działania]
        A3 --> A4[07/4 Systemy wieloagentowe<br/>zespół współpracujących agentów]
    end
```

### Klasy aplikacji AI

| Kategoria | Cechy | Poziom autonomii |
|---|---|---|
| **Chat / asystent** (LLM) | Przetwarza i generuje tekst w jednym kroku: odpowiada na pytania, streszcza, tłumaczy. | **Niski** – brak decyzji, odpowiada na polecenie |
| **RAG** (Retrieval-Augmented Generation) | Przed odpowiedzią wyszukuje fragmenty w bazie wiedzy i dołącza je do promptu; może cytować źródła. | **Niski** – wykonuje tylko wyszukiwanie i odpowiedź |
| **MCP** (Model Context Protocol) | Otwarty standard łączenia modeli z narzędziami i danymi. Sam nie decyduje – korzysta z niego aplikacja lub agent. | **Niski** – ale słaba autoryzacja grozi podatnościami i wyciekiem danych |
| **Workflow / automatyzacja** (LLM w zaplanowanych krokach) | Wykonuje kroki zaplanowane z góry w scenariuszu; LLM realizuje pojedyncze zadania, np. klasyfikację. | **Niski** – decyzje zaplanował człowiek / programista |
| **Agent AI** (LLM + narzędzia + pętla) | Planuje, używa narzędzi i podejmuje decyzje w pętli: plan → działanie → obserwacja → refleksja. | **Średni** – sam wybiera drogę do celu; bez ograniczeń (harness) nawet wysoki |
| **Systemy wieloagentowe** (zespół agentów) | Kilka agentów z podziałem ról: koordynacja, wzajemna weryfikacja i orkiestracja zadań. | **Wysoki** – decyzje w złożonych procesach, np. analizach inwestycyjnych |

---

## 06 · Ocena jakości rozwiązania

*Ocena jakości, metryki.*

### Metryki aplikacji AI – obszary

**Cel:** wartość biznesowa – czas, koszt obsługi, konwersja – wszystkie obszary razem.

| Obszar | Pytanie | Metryki | Jak mierzymy |
|---|---|---|---|
| 01 Kod i CI/CD | Czy kod i prompty są poprawne? | pass rate testów · pokrycie scenariuszy · asserty BAML · regresja vs baseline | OFFLINE – testy automatyczne (CI) |
| 02 Operacyjne | Czy działa szybko i niezawodnie? | latency p50/p95 · dostępność · przepustowość · błędy i timeouty | ONLINE – telemetria i tracing |
| 03 Koszty | Ile to kosztuje? | tokeny na zapytanie · koszt interakcji · cache hit ratio · wydatki na modele | ONLINE + OFFLINE |
| 04 Jakość odpowiedzi | Czy odpowiedź jest trafna i oparta na źródłach? | trafność · wierność · jakość wyszukiwania · ugruntowanie | OFFLINE + PRÓBKI – LLM-as-a-judge |
| 05 Ocena użytkownika | Czy użytkownik jest zadowolony? | gwiazdki 1–5 · kciuk w górę / w dół · eskalacje do człowieka · porzucone rozmowy | ONLINE – ocena ludzi |

### Metryki operacyjne

```mermaid
flowchart LR
    U[Użytkownik] --> A[Aplikacja] --> G[Brama AI] --> M[Model<br/>dostawca]
```

Punkty pomiaru: **aplikacja** (cała ścieżka) i **brama AI** (każde wywołanie modelu) – tracing łączy je w jeden ślad.

**Rozkład latency – przykład, p95 = 3,2 s:** wyszukiwanie (RAG) 0,4 s → 0,1 s → czas do 1. tokenu 0,9 s → generowanie odpowiedzi 1,6 s → 0,2 s.

| # | Metryka | Opis | Przykładowe SLO |
|---|---|---|---|
| 01 | Latency | p50 / p95 / p99, czas do pierwszego tokenu | p95 < 3 s |
| 02 | Availability | odsetek udanych wywołań w oknie czasu; zależy od dostawcy → fallback | 99,9% |
| 03 | Throughput | zapytania na sekundę, tokeny na minutę; limity dostawcy (RPM, TPM) | pojemność vs szczyt |
| 04 | Errors | odsetek błędów 4xx/5xx, błędów parsowania i odmów modelu | < 1% |
| 05 | Timeouts | odsetek przekroczeń limitu czasu; retry, mniejszy model, odpowiedź częściowa | < 0,5% |

> Wartości SLO i rozkład latency są przykładowe – ustal je z biznesem dla własnego przypadku użycia.

### Metryki kosztów

- **Wydatki na modele (model spend)** = liczba interakcji × koszt interakcji
- **Koszt interakcji (cost per interaction)** = Σ wywołań modelu w interakcji (agent może wywołać model wiele razy) + narzędzia i RAG:
  - tokeny wejściowe × cena – prompt, historia, kontekst RAG,
  - tokeny wyjściowe × cena – zwykle droższe niż wejściowe,
  - − oszczędność z cache – tokeny z cache są tańsze lub darmowe,
  - \+ narzędzia i wyszukiwanie – embeddingi, baza wektorowa, API.

| Metryka | Opis |
|---|---|
| Tokens per request | tokeny wejściowe i wyjściowe na zapytanie; długi kontekst dominuje |
| Cost per interaction | koszt jednej sprawy użytkownika, z pętlami agenta |
| Cache hit ratio | odsetek trafień w cache promptów i cache semantyczny |
| Model spend | wydatki per zespół, model i dzień; budżety i alerty w bramie AI |

> **Dźwignie:** routing do tańszego modelu · cache · krótszy kontekst · limity tokenów · mniej kroków agenta.

### Metryki jakości odpowiedzi

**Triada RAG + ocena użytkownika:**

```mermaid
flowchart LR
    Q[Pytanie] -- jakość wyszukiwania --> C[Kontekst]
    C -- "wierność · ugruntowanie" --> A[Odpowiedź]
    Q -- trafność --> A
    A -. "★ ocena użytkownika" .-> U((Użytkownik))
```

- **Trafność** (answer relevance) – czy odpowiedź odpowiada na zadane pytanie?
- **Wierność** (faithfulness) – czy odpowiedź nie przeczy kontekstowi i niczego nie zmyśla?
- **Jakość wyszukiwania** (retrieval quality) – czy pobrano właściwe fragmenty? precision@k, recall@k, trafność kontekstu.
- **Ugruntowanie** (groundedness) – czy każde twierdzenie ma wskazane, wiarygodne źródło?
- **Ocena użytkownika** (gwiazdki, kciuki) – gwiazdki 1–5, kciuk w górę / w dół, komentarz; odsetek ocen negatywnych.

Przykładowe narzędzia: Ragas, TruLens, DeepEval – liczą te metryki m.in. przez LLM-as-a-judge.

### LLM-as-a-Judge

```mermaid
flowchart LR
    IN["WEJŚCIE<br/>pytanie · kontekst (fragmenty)<br/>odpowiedź systemu<br/>odpowiedź wzorcowa (opcjonalnie)"] --> J["SĘDZIA LLM<br/>prompt z rubryką: kryteria (np. wierność),<br/>skala 1–5, przykłady ocen<br/>najpierw uzasadnienie, potem ocena<br/>temperatura 0, inny model niż oceniany"]
    J --> OUT["WYNIK<br/>ocena + uzasadnienie<br/>{ score: 4, reason: … }"]
    OUT --> AGG["AGREGACJA<br/>średnia, % ocen ≥ próg<br/>→ bramka w CI<br/>→ dashboard jakości produkcji"]
```

**Tryby oceny:**

- **Punktowa** – jedna odpowiedź, skala 1–5.
- **Porównanie par** – A vs B: który lepszy?
- **Z wzorcem** – zgodność z odpowiedzią wzorcową.

**Pułapki:** kolejność odpowiedzi, preferencja dłuższych, faworyzowanie własnego modelu, niestabilność ocen → zamieniaj kolejność A/B, oceniaj kilka razy, użyj innego modelu niż oceniany.

> **Kalibracja:** porównaj sędziego z ocenami ludzi na próbce (zgodność, np. kappa Cohena), zanim zaufasz wynikom; w produkcji oceniaj próbkę ruchu.

### Piramida testów aplikacji AI

Im wyżej, tym **więcej realizmu** – drożej, wolniej, probabilistycznie.

| Warstwa (od góry) | Co testujemy | Metryki |
|---|---|---|
| **Produkcja: canary i A/B** | ruch rzeczywistych użytkowników | latency p95, błędy i timeouty, koszt interakcji, ocena użytkownika (gwiazdki, kciuki), wygrana wariantu A/B |
| **Regresja i ewaluacja** | golden dataset, LLM-as-a-judge | trafność, wierność, jakość wyszukiwania, ugruntowanie – LLM-as-a-judge, delta vs baseline |
| **Testy integracyjne** | LLM + narzędzia + RAG | pass rate scenariuszy end-to-end, skuteczność wywołań narzędzi, recall@k wyszukiwania, kontrakty API |
| **Testy promptów (BAML)** | prompt jako funkcja z typem | pass rate `@@assert`, wynik `@@check`, odsetek poprawnie sparsowanych odpowiedzi, tokeny na zapytanie i latency |
| **Testy jednostkowe kodu** | LLM zastąpiony mockiem | pokrycie kodu, pass rate, czas wykonania – testy w pełni deterministyczne |

> Im niżej, tym więcej testów, szybciej i deterministycznie. Każda warstwa zakłada, że niższe są zielone.

### Hierarchia i zależności metryk

```mermaid
flowchart BT
    subgraph KOMP[KOMPONENTY – kod, prompty, integracje]
        K1[Kod<br/>pass rate testów, pokrycie kodu]
        K2[Prompty<br/>@@assert, @@check, poprawne parsowanie]
        K3[Integracje<br/>wywołania narzędzi, recall@k, kontrakty]
    end
    OFF["OFFLINE – CI, przed wdrożeniem<br/>Ewaluacja offline: trafność · wierność · jakość wyszukiwania ·<br/>ugruntowanie (LLM-as-a-judge) · koszt i latency na zestawie testowym"]
    subgraph ON[ONLINE – produkcja]
        O1[Operacyjne<br/>latency p95, dostępność, błędy i timeouty]
        O2[Koszty<br/>koszt interakcji, wydatki na modele, cache hit ratio]
        O3[Jakość i użytkownik<br/>ocena użytkownika, wygrana A/B, eskalacje do człowieka]
    end
    CEL[CEL – biznes<br/>Wartość biznesowa: oszczędzony czas, konwersja, koszt obsługi sprawy]
    KOMP --> OFF --> ON --> CEL
```

> Strzałka = „wpływa na”. Metryka wyższego poziomu nie poprawi się trwale, jeśli niższe są czerwone.

### Metryki w pipeline CI/CD

```mermaid
flowchart LR
    subgraph CI[CI · OFFLINE · PRZED WDROŻENIEM]
        S1["01 Commit / PR<br/>lint, analiza statyczna, typy<br/>🚧 0 błędów"] --> S2["02 Testy jednostkowe<br/>kod z mockiem LLM<br/>🚧 100% zielonych, pokrycie ≥ próg"]
        S2 --> S3["03 Testy promptów<br/>BAML: baml-cli test<br/>🚧 asserty 100%, checki ≥ próg"]
        S3 --> S4["04 Testy integracyjne<br/>narzędzia, RAG, API<br/>🚧 scenariusze ≥ próg, recall@k"]
        S4 --> S5["05 Ewaluacja regresyjna<br/>golden dataset, LLM-as-a-judge<br/>🚧 trafność, wierność ≥ baseline"]
    end
    subgraph CD[CD · ONLINE]
        S6["06 Canary 5%<br/>część ruchu<br/>🚧 latency, błędy, koszt ≤ stabilna"] --> S7["07 A/B → 100%<br/>pełne wdrożenie<br/>🚧 ocena użytkownika, KPI"]
    end
    S5 --> S6
    S6 -. "rollback, gdy canary wypada gorzej" .-> S5
```

> **Zależność:** bramki są szeregowe – niezaliczony etap zatrzymuje kolejne. Progi i baseline wersjonujemy razem z kodem i promptami.

### BAML: prompt jako testowalna funkcja

`invoice.baml`:

```baml
class Invoice {
  number   string
  total    float
  currency string
}

function ExtractInvoice(text: string) -> Invoice {
  client GatewayClient
  prompt #"
    Wyodrębnij dane z faktury.
    {{ ctx.output_format }}
    {{ text }}
  "#
}

test faktura_prosta {
  functions [ExtractInvoice]
  args { text "FV/12/2026, do zapłaty 1230 PLN" }
  @@assert(kwota, {{ this.total == 1230 }})
  @@check(waluta, {{ this.currency == "PLN" }})
}
```

**Co mierzymy z testów BAML:**

| Element | Znaczenie | Metryka |
|---|---|---|
| `@@assert` | twardy warunek – test pada | → pass rate → bramka w CI |
| `@@check` | miękki warunek – tylko raport | → odsetek spełnionych → trend jakości |
| Typ wyniku | parsowanie odpowiedzi do klasy | → odsetek poprawnych struktur |
| Koszt testu | tokeny i czas wywołania | → tokeny na zapytanie i latency promptu |

> **W CI:** `baml-cli test` – testy promptów jak testy jednostkowe; lokalnie w playgroundzie VS Code.

### Metryki AI a tradycyjne miary jakości kodu

| Tradycyjna miara jakości kodu | Odpowiednik w aplikacji AI | Jak mierzymy |
|---|---|---|
| Pokrycie kodu | Pokrycie scenariuszy: % intencji i przypadków brzegowych w golden datasecie | zestaw ewaluacyjny, testy BAML |
| Pass rate testów jednostkowych | Pass rate asercji promptów i odsetek poprawnie sparsowanych odpowiedzi | `@@assert` / `@@check`, `baml-cli test` |
| Testy regresyjne | Regresja jakości odpowiedzi: delta wyniku ewaluacji względem baseline | golden dataset, LLM-as-a-judge |
| Gęstość defektów | Odpowiedzi niewierne źródłom (wierność) lub błędne na 100 zapytań | LLM-as-a-judge, ocena użytkownika |
| Wydajność i niezawodność | Latency p50/p95, dostępność, przepustowość, błędy i timeouty | tracing, brama AI |
| Koszt (TCO) | Tokeny na zapytanie, koszt interakcji, cache hit ratio, wydatki na modele | brama AI, logi tokenów |
| Złożoność / utrzymywalność | Długość i złożoność promptu, liczba narzędzi, rozmiar kontekstu w tokenach | prompty jako kod (BAML), przegląd |
| DORA: change failure rate, MTTR | Odsetek wycofanych wdrożeń modelu lub promptu, czas rollbacku canary | canary, flagi funkcji |

---

## 07 · Obserwowalność

*Monitoring: jak zaprojektować i wbudować metryki w rozwiązanie.*

### Obserwowalność aplikacji AI – co zbierać

> **Dlaczego inaczej:** systemy AI są probabilistyczne – ten sam input daje różne wyniki. Czas pracy i odsetek błędów nie mówią nic o jakości odpowiedzi.

Klasyczne filary (logi, metryki, ślady) rozszerzone o sygnały natywne dla AI **+ nowe filary** (ewaluacja, ład i baseline):

| Filar | Po co | Co zbierać |
|---|---|---|
| **Logi** | kto, kiedy, w jakiej rozmowie | tożsamość i ID rozmowy / przebiegu · wejście użytkownika i odpowiedź · źródła pobrane przez RAG · wywołania narzędzi: nazwa, argumenty, uprawnienia, wynik |
| **Metryki** | jak działa i ile kosztuje | tokeny i koszt interakcji · latency p50 / p95 · odsetek błędów i timeoutów · liczba wywołań narzędzi i modelu |
| **Ślady** | cała podróż żądania | każdy krok agenta jako span · zależności między usługami · decyzje agenta i guardrails · rekonstrukcja incydentu |
| **Ewaluacja** *(nowy)* | czy odpowiedzi są dobre | trafność, wierność, bezpieczeństwo · poprawne użycie narzędzi · bramki wydań i regresja · ciągle, na próbce ruchu |
| **Ład i baseline** *(nowy)* | czy zachowanie jest normalne | wzorzec „normalności” · alerty o odchyleniach · rejestr agentów i modeli · wykrywanie nadużyć |

> **Umowa danych:** co zapisujemy i jak długo – prywatność, minimalizacja, rezydencja, retencja, szyfrowanie i kontrola dostępu.

### Obserwowalność AI – jak wdrożyć

**Kroki:** 1. Loguj kontekst i wykonanie → 2. Metryki i ślady w OTel → 3. Ewaluacja ciągła → 4. Baseline i alerty → 5. Kontrola i guardrails → 6. Standard w całej firmie.

```mermaid
flowchart LR
    SRC["ŹRÓDŁA<br/>aplikacja · agenci<br/>brama AI · RAG · narzędzia"] --> OTEL["INSTRUMENTACJA<br/>OpenTelemetry<br/>konwencje semantyczne GenAI"]
    OTEL --> MON[Monitoring<br/>dashboardy, APM, SLO]
    OTEL --> EV[Ewaluacja<br/>jakość i bezpieczeństwo]
    OTEL --> SIEM[Bezpieczeństwo – SIEM<br/>korelacja, nadużycia]
    OTEL --> AUD[Audyt<br/>logi audytowe, retencja]
```

**Kluczowe wskaźniki wdrożenia:**

| Wskaźnik | Definicja |
|---|---|
| Zakres obserwowalności | % systemów AI wysyłających logi i ślady |
| Wydania przez ewaluację | % wydań, które przeszły standardowy pakiet ewaluacji |
| Pokrycie scenariuszy nadużyć | % scenariuszy (np. prompt injection, eksfiltracja) z telemetrią |

**Na dashboardzie:** tokeny, koszt, latency p95, błędy, wywołania narzędzi, wynik ewaluacji, alerty bezpieczeństwa.

**Przykład śladu (trace) – jedno pytanie użytkownika:**

```text
invoke_agent  asystent              3,2 s
├─ chat          model              0,9 s
├─ execute_tool  szukaj_dokumentów  0,6 s
└─ chat          model              1,5 s
```

Atrybuty: `gen_ai.request.model` · `gen_ai.usage.input_tokens` · `gen_ai.usage.output_tokens` · `gen_ai.tool.name`

*Na podstawie: Microsoft Learn – „Obserwowalność w generatywnej AI i agentowych systemach AI” (Zero Trust / SFI).*

---

## 08 · Praca domowa

*Czyli co zrobimy na laboratorium na kolejnym zjeździe.*

### Praca domowa 1: ankieta marzeń o podróży

**Zadanie:** napisz prompt, który zleci agentowi AI zakodowanie ankiety online: o czym marzą klienci Wielbłądexu, planując idealną podróż, i czego oczekują.

**Zanim napiszesz prompt, zastanów się:**

1. **Zakres ankiety** – kogo pytamy? Ile pytań (do 5 minut)? Które zamknięte – do liczenia, a które otwarte – o marzeniach? Jak nawiązać do oferty z ulotki?
2. **Zbieranie wyników** – gdzie trafiają odpowiedzi (CSV, arkusz, baza)? Zgoda RODO, minimum danych osobowych, anonimizacja.
3. **Analiza wyników** – jakie wskaźniki policzysz? Jak pogrupujesz odpowiedzi otwarte (np. z pomocą LLM)? Jak pokażesz wnioski dla oferty?

**Klient:** Wielbłądex – 4 wyprawy po Afryce i Travel Concierge (ulotka na slajdzie 4, przepisana wyżej w sekcji „Czym będziemy się zajmowali”).

**Do oddania:**

1. propozycja promptu,
2. opis zakresu zbieranych danych i sposobu analizy wyników,
3. chętni omówią pomysł podczas laboratorium.

---

## 09 · Materiały, załączniki

*Wszystko, do czego odwoływaliśmy się na zajęciach.*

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
- Na następne zajęcia: zrób pracę domową (prompt), zbudujemy pierwsze narzędzie.

## Powiązania

- Przedmiot: [README](../README.md)
- [GENAI02 · praca domowa 1 (ankieta)](homework/README.md) – praca domowa 1 z tego wykładu
- [GENAI02 · wykład 2: narzędzia](../zjazd-02_2026-11-21/z_02_narzedzia.md) – kolejny wykład
- [OPS07 · wykład 1: LLMOps](../../07-ASAI-OPS07-llmops-monitoring/zjazd-01_2026-11-07/konspekt_LLMOps_wyklad1.md) – architektura aplikacji LLM i obserwowalność
- [EVAL05 · zjazd 2: co znaczy dobra jakość](../../05-ASAI-EVAL05-ewaluacja-koszty/zjazd-02_2026-11-21/ASAI-EVAL05_Zjazd02_Prezentacja_2026-11-22.md) – metryki jakości odpowiedzi
- [INT03 · wykład 2: interesariusze i dług](../../03-ASAI-INT03-integracja-enterprise/zjazd-02_2026-11-21/wyklad-2.md) – Shadow AI i interesariusze
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#72 Epic: AI observability and evaluation](https://github.com/lukaszFD/cyber-sentinel/issues/72) – metryki operacyjne, kosztów i jakości oraz obserwowalność
- Cyber Sentinel [#81 Prompt Eval replay](https://github.com/lukaszFD/cyber-sentinel/issues/81) – testy promptu w pipeline (LLM-as-a-Judge, BAML)
