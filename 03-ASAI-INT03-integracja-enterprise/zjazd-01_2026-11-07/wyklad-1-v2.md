# Enterprise Architecture – wprowadzenie

**Przedmiot 03 · Wykład 1** – Organizacja ładu korporacyjnego – podstawy
**Prowadzący:** Marcin Makowski
**Data:** sobota, 7 listopada 2026, zjazd 1

> Konwersja pliku `wyklad-1-v2.pptx` do Markdown. Notatki prelegenta oznaczone jako „Notatka”. Diagram TOGAF ADM odtworzony w Mermaid.

---

## Spis treści

- [01 · Zaczynamy](#01--zaczynamy)
- [02 · Kim jest Enterprise Architect](#02--kim-jest-enterprise-architect)
- [03 · Nasz framework pracy wzorowany na TOGAF](#03--nasz-framework-pracy-wzorowany-na-togaf)
- [04 · Nasza firma](#04--nasza-firma)
- [05 · Persony warsztatowe](#05--persony-warsztatowe)
- [Pytania i zadanie na następne zajęcia](#pytania)

---

## 01 · Zaczynamy

*O wykładzie, o zasadach, o mnie, o zaliczeniu.*

### Wykład: zasady i kontrakt ze studentami

- **10 spotkań w 2 semestrach** – semestr 1 (zjazdy 1–5): fundamenty EA (Enterprise Architecture) i architektury HLD (High-Level Design). Semestr 2 (zjazdy 6–10): platform engineering, governance i wdrożenie.
- **Kontrakt** – jasne zasady pomiędzy wykładowcą a studentami (zaraz go spiszemy!).
- **Interaktywny warsztat** – pracujemy w formie warsztatowej, dyskutując realne dylematy.
- **Prace domowe** – co zjazd, deadline: 72 h przed kolejnym wykładem (Discord / Google Drive).
- **Komunikacja** – wyłącznie Discord (sugeruję wiadomości na kanałach publicznych).

### Warsztat: praca w rolach i wymiana doświadczeń

- **5 person warsztatowych** – wcielamy się w nie na każdym wykładzie w losowych konfiguracjach.
- **Wymiana perspektyw** – każdy wnosi swoje doświadczenie, wątpliwości i pytania zawodowe.
- **Własna opinia** – celem jest wyrobienie sobie opinii opartej na wiedzy i doświadczeniach zebranych od innych.

### O mnie: trzy perspektywy, które wnoszę na warsztat

| Technologia | Biznes | Człowiek |
|---|---|---|
| **Od kodu do dużej skali.** Ponad 20 lat w branży technologicznej, od fintechów po wielkie korporacje. Interesuje mnie nie tylko to, co da się zaprojektować, ale co naprawdę działa w dużej skali. | **Od strategii do działania.** Łączę architekturę systemów z codziennym działaniem firmy: organizacja pracy, odpowiedzialność i decyzje przekładające się na efekty biznesowe. | **Od logiki do współpracy.** Informatyka i psychologia. Współpraca między ludźmi, negocjacje i porozumienie ponad różnicami. Po pracy: sport, podróże i motocykle. |

> Notatka: Head of Enterprise Architecture, Poland (ERGO Technology & Services). Poza architekturą i AI: motocykle, padel, podróże i lokalna kuchnia.

### Zasady zaliczenia: projekt z naszego przedmiotu w grupach

| Formuła | Etapowość | Artefakty | Zaliczenie |
|---|---|---|---|
| **Zespoły 3–4-osobowe.** Praca nad wspólnym projektem: semestr 1 (HLD i scoping), semestr 2 (integracja i governance). | **Krok po kroku.** Na każdym zjeździe dokładacie jeden element: od problemu biznesowego po architekturę integracji. | **Prezentacja + ADR.** Schemat architektury HLD integracji AI z enterprise oraz formalny zapis decyzji w formie ADR. | **Obrona etapowa.** Obrona HLD na 5. zjeździe (semestr 1) oraz symulacja wdrożeniowa przed komitetem ARB na zjeździe 10. |

> **Ważne:** projekt z naszego przedmiotu (03) to nie projekt końcowy całych studiów. Szczegóły dyplomu przekaże Pani Kierownik.
>
> Notatka: nie mylić z projektem końcowym studiów. Nie piszemy kodu – projektujemy i uzasadniamy kompromisy technologiczne, bezpieczeństwo oraz koszty w skali korporacyjnej.

### Zasady zaliczenia: odpowiedzialność grupowa

- **Ocena grupowa** – ocena z projektu jest co do zasady wspólna dla całego zespołu.
- **Obecność** – wymagane min. 80% obecności na zajęciach.
- **Ocena wkładu (peer-to-peer)** – bezpiecznik na sytuacje wyjątkowe: służy weryfikacji tylko wtedy, gdy ktoś „przeszedł obok projektu” i nie wniósł realnej pracy.
- **Warunek konieczny** – w skrajnym przypadku rażącego braku zaangażowania taka osoba nie otrzymuje zaliczenia wraz z grupą.

> **Zasada:** domyślnie gramy zespołowo i ufamy sobie. Ocena wkładu to wentyl bezpieczeństwa, a nie narzędzie do wzajemnego rozliczania każdej godziny.
>
> Notatka: chodzi o zabezpieczenie grupy przed zjawiskiem pasażera na gapę (free-ridera), nie o aptekarskie punkty.

### Jedna myśl na koniec sekcji

> „You dropped 150k on education you could get for 1,5 dollar in late fees at the public library […] Do you have any thoughts of your own on this matter?”
> — Will Hunting, 1997

---

## 02 · Kim jest Enterprise Architect

*Rola, odpowiedzialność i winda architektoniczna.*

### Architekt w organizacji: łącznik biznesu i technologii

- **Perspektywa Big Picture** – powiązanie celów biznesowych firmy z krajobrazem technologicznym i IT (Information Technology).
- **Winda architektoniczna** – płynne poruszanie się między zarządem (penthouse) a inżynierami (maszynownia).
- **Zarządzanie kompromisami** – formalizowanie i obrona trudnych decyzji architektonicznych za pomocą ADR (Architecture Decision Record – rejestr decyzji architektonicznych).

### Dlaczego AI rozsadza tradycyjne IT i wymaga EA?

| Niedeterminizm | Ekonomia skali | Shadow AI | Autonomia |
|---|---|---|---|
| **Koniec przewidywalności.** Klasyczne systemy są deterministyczne. Modele LLM wprowadzają prawdopodobieństwo, halucynacje i dryf. | **Koszty per token.** Zamiast stałego budżetu mamy zmienne koszty wywołań API i ryzyko ataków typu denial-of-wallet. | **Dzikie wdrożenia.** Działy biznesowe kupują narzędzia SaaS kartą kredytową i wklejają poufne dane poza kontrolą IT. | **Agenci z narzędziami.** AI to już nie tylko czat: zyskuje dostęp do API, baz i produkcji, działając w imieniu użytkownika. |

> **Rola architekta:** naszym celem nie jest blokowanie innowacji, lecz wbudowanie AI w ramy zapewniające bezpieczeństwo, dane i budżet.

### Jedna myśl na koniec sekcji

> „Architekt to nie ten, który zna wszystkie odpowiedzi, ale ten, który wie, jakie pytania zadać biznesowi i inżynierom.”
> — Gregor Hohpe, *The Software Architect Elevator*

---

## 03 · Nasz framework pracy wzorowany na TOGAF

*Od wizji biznesowej do nadzoru nad wdrożeniem w cyklu ADM.*

### Wprowadzenie do TOGAF 10 i cyklu ADM

**TOGAF** (The Open Group Architecture Framework) to najpopularniejszy na świecie standard i metodologia zarządzania architekturą korporacyjną, służąca płynnemu łączeniu celów biznesowych z procesami technologicznymi i infrastrukturą IT.

**Cykl ADM** (Architecture Development Method) to powtarzalny, iteracyjny proces. Funkcjonuje on jako „system operacyjny” dla działu IT, prowadząc krok po kroku od zdefiniowania problemu biznesowego aż po nadzór nad wdrożeniem.

```mermaid
flowchart TB
    P[Faza wstępna<br/>Preliminary] --> A
    A[A · Wizja architektury<br/>Architecture Vision] --> B[B · Architektura biznesowa<br/>Business Architecture]
    B --> C[C · Architektura systemów informacyjnych<br/>Information Systems Architectures]
    C --> D[D · Architektura technologiczna<br/>Technology Architecture]
    D --> E[E · Możliwości i rozwiązania<br/>Opportunities & Solutions]
    E --> F[F · Planowanie migracji<br/>Migration Planning]
    F --> G[G · Nadzór nad wdrożeniem<br/>Implementation Governance]
    G --> H[H · Zarządzanie zmianą<br/>Architecture Change Management]
    H --> A
    RM((Zarządzanie<br/>wymaganiami<br/>Requirements<br/>Management))
    RM <-.-> A & B & C & D & E & F & G & H
```

### Zasady pracy w cyklu ADM: zakres, wzorce i role

- Standard mocno naciska na ograniczanie zakresu (**Scoping**) – nie każda transformacja wymaga przechodzenia przez wszystkie punkty. Fazy i głębokość analizy dobiera się wybiórczo do danego problemu, unikając tworzenia zbędnej dokumentacji.
- Praca architektoniczna korzysta z koncepcji **Enterprise Continuum** (przechodzenie od ogółu do szczegółu) oraz zarządzania wzorcami (**Patterns**) składowanymi w centralnym **Architecture Repository**.
- Cały proces to praca zespołowa, w której różne typy architektów (Enterprise Architect, Solution Architect, Technical Architect) przejmują decyzyjny prym na odpowiednich dla siebie etapach.

### Zarządzanie wymaganiami: serce cyklu ADM

- Jest to centralny, nieprzerwany punkt napędzający cały cykl ADM (wizualizowany w środku okręgu faz).
- Wymagania (biznesowe, prawne, techniczne) są tutaj gromadzone, stale aktualizowane i weryfikowane bez przerwy na każdym innym etapie projektowym.
- Z perspektywy ról Enterprise Architect (EA) pełni ciągły nadzór nad poprawnym funkcjonowaniem tego obszaru.

### Faza wstępna: ustalenie reguł gry i ramy zarządcze

- Służy do przygotowania gruntu pod projekt. Zanim wystartuje planowanie rozwiązań, organizacja ustala tu „reguły gry” i ramy zarządcze. Główną rolę odgrywa tutaj Enterprise Architect skupiony na budowie procesów.
- Powoływane są tu **ciała decyzyjne** (Decision Bodies) – kluczowym z nich jest **Architecture Board** (Rada Architektury). Jej zadaniem jest weryfikacja projektów, rozstrzyganie sporów oraz akceptacja lub odrzucanie odstępstw od reguł (**waivers**).
- Definiowane są **pryncypia** (Architecture Principles) – nadrzędne, uniwersalne zasady (np. „Cloud-first”, „Buy before build”, „Security by design”). Stanowią one sztywny filtr dla wszelkich decyzji podejmowanych w późniejszych fazach projektowych (A–D).
- Budowany jest **Architecture Capability Framework**, czyli procesy i standardy pracy. Ustalane są narzędzia (np. repozytorium Enterprise Architect), języki modelowania (np. ArchiMate), szablony dokumentacji oraz sztywne procedury eskalacji.

### Faza A: Wizja architektury (Architecture Vision)

- Na tym etapie definiowany jest zakres konkretnego projektu oraz identyfikowani są jego kluczowi interesariusze.
- Enterprise Architect odpowiada tu za powiązanie celów technologicznych z celami biznesowymi firmy na wysokim poziomie („big picture”).
- Wynikiem prac jest zatwierdzona przez interesariuszy i zarząd wysokopoziomowa wizja tego, co organizacja chce osiągnąć, udokumentowana jako **Statement of Architecture Work**.

### Faza B: Architektura biznesowa (Business Architecture)

- Obejmuje analizę obecnego stanu procesów biznesowych organizacji (**As-Is**) oraz zaprojektowanie stanu docelowego (**To-Be**).
- Precyzuje, kto za co odpowiada (struktura organizacyjna) i w jaki sposób te działania wspierają realizację celów zdefiniowanych w fazie A.
- Na tym etapie architekci zaczynają czerpać z repozytorium abstrakcyjne wzorce projektowe, nazywane w TOGAF **ABB** (Architecture Building Blocks). Przykład: ogólny wzorzec „Mikroserwis autoryzacyjny”.

### Faza C: Architektura systemów informacyjnych

To tutaj znajduje się **Domena Informacji** (Information Domain) i zarządzanie kapitałem informacyjnym. Faza ta dzieli się na dwie główne części:

- **Architektura danych** – modelowanie danych całkowicie abstrahując od wybranej technologii bazodanowej. Definiowane są słowniki pojęć biznesowych, przepływy informacji między jednostkami, kategoryzacja i klasyfikacja danych. Ustala się zasady **Data Governance** (właścicielstwo, utrzymanie jakości) i buduje politykę lokalizacji **Single Source of Truth** (co wspiera nowoczesne koncepcje, np. Data Mesh czy Master Data Management).
- **Architektura aplikacji** – definiuje konkretne aplikacje i systemy informatyczne niezbędne do obsłużenia i zautomatyzowania procesów zaprojektowanych w fazie B.

Architekci nadal posługują się tu logicznymi, abstrakcyjnymi wzorcami z repozytorium – ABB.

### Faza D: Architektura technologiczna (Technology Architecture)

- W tej fazie główną odpowiedzialność przejmuje **Technical Architect** (lub Infrastructure Architect).
- Projektowana jest tu infrastruktura fizyczna i wirtualna gwarantująca płynne działanie aplikacji i baz danych z fazy C.
- Dobierane są klasy sprzętu, serwery, topologie sieci oraz rozwiązania chmurowe (np. strefy lądowania w chmurze – **Cloud Landing Zones**).
- Na tym etapie również projektuje się na poziomie abstrakcyjnych wzorców infrastrukturalnych (ABB).

### Faza E: Możliwości i rozwiązania (Opportunities & Solutions)

- Decydujący głos zaczyna mieć **Solution Architect** (SA). Jego rolą jest pobranie strategicznych wytycznych wypracowanych w fazach A–D i przełożenie ich na konkretne rozwiązania sprzętowe i programowe.
- Przeprowadzana jest **analiza luk** (Gap Analysis), wykazująca różnice między stanem obecnym (As-Is) a pożądanym (To-Be).
- Zapadają kluczowe decyzje zakupowe – czy dany element budować od zera wewnętrznie, modernizować stary system, czy kupić rozwiązanie gotowe z rynku (**COTS** – Commercial Off-The-Shelf).
- Dokonuje się krytycznej transformacji wzorców abstrakcyjnych we wdrożeniowe: Architecture Building Blocks (ABB) są zamieniane w **Solution Building Blocks** (SBB). Przykładowo, abstrakcyjny klocek „Relacyjna Baza Danych” zostaje przekuty w konkretny produkt: „Baza PostgreSQL na instancji AWS RDS”.

### Faza F: Planowanie migracji (Migration Planning)

- Solution Architect przygotowuje szczegółowy harmonogram wdrożenia wybranych rozwiązań SBB.
- Ogromne inicjatywy są tu dzielone i układane w logiczne, wykonalne pakiety prac (**Work Packages**).
- Gdy planowana zmiana (przepaść między As-Is a To-Be) jest zbyt duża, aby wdrożyć ją za jednym razem, architekci projektują tu tzw. **architektury przejściowe** (Transition Architectures), stanowiące bezpieczne „przystanki” w drodze do ostatecznego celu.

### Faza G: Nadzór nad wdrożeniem (Implementation Governance)

- Na tym etapie trwają realne prace zespołów deweloperskich i wdrożeniowych.
- Solution Architect pełni rolę bezwzględnego nadzorcy (nie koduje). Gwarantuje poprzez systematyczne audyty (**Architecture Compliance Reviews**), że budowane rozwiązania są w 100% zgodne z założeniami z faz projektowych.
- Zapewnia poszanowanie pryncypiów ustalonych w fazie wstępnej oraz eliminuje tworzenie tzw. długu technicznego i samowoli wdrożeniowej.
- Jeśli w toku prac zespół wypracuje nowy, udany wzorzec (SBB), jest on przekazywany z powrotem do firmowego repozytorium jako standard do wykorzystania przy kolejnych obrotach cyklu.

### Faza H: Zarządzanie zmianą (Architecture Change Management)

- Faza monitorowania żyjącego środowiska produkcyjnego po zakończeniu projektów wdrożeniowych.
- Enterprise Architect monitoruje otoczenie makro i mikro: poważne ewolucje technologii (nowe standardy na rynku) lub zmiany w modelu biznesowym samej organizacji.
- Gdy zidentyfikowana zmiana jest na tyle duża, że obecna architektura jej nie sprosta, EA zgłasza potrzebę transformacji, co jest oficjalnym sygnałem do ponownego uruchomienia całego cyklu ADM od fazy wstępnej.

### ADR: formalny zapis decyzji architektonicznych w erze AI

| Kontekst | Decyzja | Status | Konsekwencje |
|---|---|---|---|
| **Problem i siły napędowe.** Potrzeba biznesowa, ograniczenia legacy oraz regulacje (RODO, EU AI Act). | **Konkretny wybór.** Co dokładnie robimy (np. „Wdrożenie bramki LLM Gateway i centralnego monitoringu zamiast bezpośrednich wywołań API”). | **Cykl życia.** Proposed / Accepted / Rejected / Deprecated / Superseded. | **Bilans kompromisów.** Co zyskujemy, a co tracimy: kompromisy wokół kosztów TCO, opóźnień i vendor lock-in. |

> **Dlaczego to kluczowe w AI?** Ekosystem AI rotuje co kwartał. Dobry ADR to jedyny sposób, by za rok wiedzieć, dlaczego podjęto daną decyzję i kiedy należy ją zrewidować.

### Praca domowa: definicja naszego frameworku

- **Architektura danych** – jakie mamy zbiory danych w organizacji.
- **Architektura aplikacji** – jakie mamy systemy, ich abstrakcyjne nazwy i opis działania.
- **Pryncypia i ład** – pryncypia architektoniczne, szablon ADR i proces uzyskania akceptacji.
- **Wzorce budulcowe** – identyfikacja kluczowych komponentów architektonicznych (Architecture Building Blocks).
- **Wsparcie prowadzącego** – ja dostarczę resztę niezbędnych elementów frameworku.

> **Uwaga:** każda grupa wybiera jeden z powyższych obszarów do opracowania. Nie, nie będzie tego na egzaminie.

---

## 04 · Nasza firma

*Wspólne budowanie organizacji pod case study.*

### Profil naszej organizacji: co musimy zdefiniować?

- **Profil działalności** – czym firma się zajmuje i na jakim rynku operuje.
- **Skala i struktura** – wielkość organizacji, liczba pracowników i struktura właścicielska.
- **Rynkowy staż** – jak długo istnieje na rynku i jak wygląda jej dojrzałość organizacyjna.
- **Model finansowy** – na czym organizacja zarabia, a na co generuje największe wydatki.
- **Środowisko systemowe** – główne systemy centralne sprzed lat, aplikacje w chmurze, bazy danych i dług technologiczny.

> **Uwaga:** możliwe, że nasza firma będzie w trakcie roku przechodzić transformacje i zmiany właścicielskie.

### Case study: Polska Grupa Przemysłowa (propozycja bazowa)

| Biznes | Finanse | Technologia | Wiedza & AI |
|---|---|---|---|
| **Profil i skala.** Producent okien i drzwi: 3 500 pracowników, 3 fabryki w Polsce, sieć salonów partnerskich w Europie. | **Model i presja.** 1,2 mld PLN obrotu. Rosnące koszty energii i pracy. Presja na szybsze wyceny i wsparcie serwisu. | **Główne systemy.** Główny system firmy sprzed 15 lat, odcięte sterowanie maszynami na halach, arkusze kalkulacyjne. | **Potencjał i ryzyka.** Tysiące instrukcji maszyn w plikach PDF. Pracownicy wklejają oferty do czatów AI (ryzyko utraty tajemnic firmy!). |

> **Wyzwanie architektoniczne:** jak połączyć stare systemy i fabrykę z nową sztuczną inteligencją bez ryzyka przestojów i utraty tajemnic firmy?

---

## 05 · Persony warsztatowe

*Nasz wewnętrzny komitet architektoniczny (Rada Architektury – Architecture Review Board).*

### Pięć person: symulacja sprzecznych interesów w firmie

| Obszar | Persona | Interes |
|---|---|---|
| Biznes | **Business Sponsor** | Presja na czas, szybki zwrot z inwestycji i gotowe narzędzia w chmurze. |
| Security | **CISO** | Ochrona danych i tajemnic firmy, zgodność z prawem i minimalizacja ryzyk. |
| Ład IT | **Lead Architekt** | Spójność krajobrazu systemów, brak długu technologicznego i standardy. |
| Operacje | **Head of Platform** | Realia produkcyjne, ciągłość działania, stabilność i koszty platformy. |
| Dane | **Chief Data Officer** | Wiarygodne źródło prawdy, ład w danych i czyste dane dla modeli AI. |

> Każda decyzja architektoniczna to kompromis – persony zmuszają do obrony racji przed komitetem.

### Business Sponsor: Time-to-Market i presja na wynik

- **Główny cel** – wdrożenie rozwiązania na wczoraj, redukcja kosztów i szybkie ROI (Return on Investment – zwrot z inwestycji).
- **Preferowana strategia** – kupić gotowy SaaS (oprogramowanie w chmurze) lub wbudowane AI w obecne narzędzia biurowe.
- **Stosunek do procedur** – uważa komitety architektoniczne i security za zbędny hamulec.

> **Głos w debacie:** „Nie interesują mnie wasze frameworki. Kiedy to zadziała i ile na tym zaoszczędzimy?”
>
> Notatka: Sponsor reprezentuje zarząd i biznes. Jeśli IT będzie projektować system przez 9 miesięcy, biznes kupi Shadow AI kartą kredytową.

### CISO: ochrona danych i domyślne „nie” dla nowości

- **Główny cel** – ochrona tajemnic firmy, własności intelektualnej, danych wrażliwych i zgodność z prawem.
- **Kluczowe obawy** – wyciek danych klientów do modeli publicznych i błędne odpowiedzi niosące ryzyko prawne.
- **Wymagane standardy** – pełna audytowalność logów, anonimizacja w locie i odcięcie nieuprawnionych agentów.

> **Głos w debacie:** „Dopóki nie zobaczę analizy ryzyka i audytu dostawcy, nie podpiszę zgody na produkcję.”
>
> Notatka: CISO (Chief Information Security Officer) odpowiada karnie i finansowo za wycieki danych (przepisy RODO, bezpieczeństwo cyfrowe DORA, EU AI Act). Architekt musi dać mu twarde gwarancje techniczne.

### Lead Enterprise Architect: ład i brak długu w krajobrazie

- **Główny cel** – zapobieganie architekturze spaghetti i zachowanie spójności całego ekosystemu IT.
- **Wizja platformowa** – promowanie sprawdzonych wzorców (Golden Paths) zamiast dzikich integracji.
- **Ochrona przed lock-in** – unikanie uzależnienia od jednego dostawcy modeli czy zamkniętej chmury.

> **Głos w debacie:** „Wdrożymy to szybko, ale w sposób powtarzalny i sformalizowany w rekordzie ADR (Architecture Decision Record).”
>
> Notatka: Architekt to mediator. Łączy ogień ze sponsorami i wodę z security, dbając o to, by system dało się rozwijać także za 3 lata.

### Head of Platform: realia techniczne i utrzymanie 24/7

- **Główny cel** – niezawodność systemów, stabilne gwarancje dostępności (SLA) i wydajność platformy.
- **Twarde realia** – brak nowoczesnych interfejsów w starszych systemach firmy i nieprzewidywalne czasy modeli AI.
- **Ekonomia skali** – kontrola kosztów tokenów, limity infrastruktury i obciążenie zespołów inżynieryjnych.

> **Głos w debacie:** „Kto będzie odbierał alerty o 3 w nocy, gdy zewnętrzny model zmieni zachowanie?”
>
> Notatka: VP of Engineering / Head of Platform reprezentuje inżynierię i operacje. Przypomina, że Proof of Concept to 5% pracy, a 95% to stabilna eksploatacja w skali wielkiej firmy.

### Chief Data Officer: jakość danych i ład w Data Mesh

- **Główny cel** – zagwarantowanie wysokiej jakości danych i jasna odpowiedzialność za domeny.
- **Twardy sceptycyzm** – śmieciowe dane na wejściu oznaczają halucynacje i błędne decyzje agentów.
- **Zarządzanie uprawnieniami** – odcięcie silosów i kontrola dostępu do danych na poziomie atrybutów.

> **Głos w debacie:** „Skąd model weźmie dane, kto odpowiada za ich świeżość i co z synchronizacją?”
>
> Notatka: CDO (Chief Data Officer) przypomina, że architektura AI bez architektury danych nie ma racji bytu. Jeśli w bazach jest bałagan, AI tylko go zwielokrotni.

---

## Pytania?

- Materiały i nagranie: architekturaai.pl → Przedmioty → 03
- Kanał przedmiotu na Discordzie: `#03-integracja`

**Zadanie na następne zajęcia** (Discord, do 72 h przed zjazdem 2):

1. **Zespoły projektowe (3–4 osoby)** – rejestracja grup na dedykowanym kanale Discord.
2. **Definicja wybranego filaru frameworku** – każda grupa opisuje na Discordzie wylosowany obszar naszej firmy (dane, aplikacje, pryncypia i ład, komponenty architektoniczne).
3. **Nice to have** – rozwinięcie cech i potencjalnych obiekcji 5 person w odniesieniu do wybranej branży.

## Powiązania

- Przedmiot: [README](../README.md)
- [INT03 · wykład 2: interesariusze i dług](../zjazd-02_2026-11-21/wyklad-2.md) – kolejny wykład
- [INT03 · pryncypia i ład architektoniczny](pryncypia-i-lad-architektoniczny.md) – pryncypia PGP
- [INT03 · persony interesariuszy](../zjazd-02_2026-11-21/homework/persony-interesariusze.md) – persony warsztatowe
