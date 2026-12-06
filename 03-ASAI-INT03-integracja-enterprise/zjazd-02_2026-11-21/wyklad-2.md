# Interesariusze, dług i granice projektów AI

**Przedmiot 03 · Wykład 2** – Analiza interesariuszy, stan obecny (As-Is) i wybór pierwszego wdrożenia AI (TOGAF: fazy A i B)
**Prowadzący:** Marcin Makowski
**Data:** sobota, 21 listopada 2026, zjazd 2

> Konwersja pliku `wyklad-2.pptx` do Markdown. Diagramy odtworzone w Mermaid, diagram Salience (Venn) opisany tabelą.

---

## Spis treści

- [01 · Start i powiązanie z TOGAF](#01--start-i-powiązanie-z-togaf)
- [02 · Interesariusze w projektach AI](#02--interesariusze-w-projektach-ai)
- [03 · Stan obecny (As-Is) i dług techniczny](#03--stan-obecny-as-is-i-dług-techniczny)
- [04 · Wybór zakresu: kiedy powiedzieć „nie”](#04--wybór-zakresu-kiedy-powiedzieć-nie)
- [05 · Pierwsza decyzja: ADR-01](#05--pierwsza-decyzja-adr-01)
- [06 · Prace domowe przed zjazdem 3](#06--prace-domowe-przed-zjazdem-3)

---

## 01 · Start i powiązanie z TOGAF

*Przechodzimy do faz A i B cyklu ADM.*

### Cykl ADM: wchodzimy w fazy A i B

```mermaid
flowchart LR
    P[01 · Wstępna] --> A[02 · Faza A: wizja] --> B[03 · Faza B: biznes] --> C[04 · Faza C: systemy] --> D[05 · Faza D: technologia]
    style A stroke-width:3px
    style B stroke-width:3px
```

- **Faza A: wizja** – kluczowi interesariusze, cele biznesowe i granice projektu.
- **Faza B: biznes** – mapa procesów, podział ról i rzetelna inwentaryzacja stanu obecnego (As-Is).
- **Iteracyjny cykl** – TOGAF ADM nie działa kaskadowo; wszystkie fazy łączy ciągłe zarządzanie wymaganiami.
- **Efekt etapu** – uzgodniony zakres projektu AI z formalną akceptacją biznesu i komitetu ARB.

### Najczęstszy błąd na starcie projektu AI

> „Najgorszy błąd architekta to budowanie genialnego rozwiązania problemu, który nie istnieje — albo którego nikt w firmie nie chce rozwiązać.”
> — na podst. Gregora Hohpego, *The Software Architect Elevator*

---

## 02 · Interesariusze w projektach AI

*Kto w firmie podejmuje decyzje, kto zyskuje, a kto traci na wdrożeniu AI.*

### W projektach AI nie ma neutralnych interesariuszy

- **Sponsorzy i zarząd** – oczekują szybkiego zwrotu z inwestycji (ROI) i wyraźnego obniżenia kosztów.
- **Użytkownicy końcowi** – obawiają się utraty kontroli, spadku znaczenia swojej pracy lub kolejnego narzędzia narzuconego z góry.
- **Właściciele systemów** – boją się destabilizacji produkcji, naruszenia spójności baz danych i nocnych awarii.
- **Prawnicy i compliance** – odpowiadają za ryzyko prawne, RODO, wymogi EU AI Act i możliwość audytu decyzji modeli.

> **Zasada EA:** każda korzyść dla jednej grupy budzi opór lub obawy w innej części organizacji.

### Macierz Power-Interest w projektach AI

| | **Niskie zainteresowanie** | **Wysokie zainteresowanie** |
|---|---|---|
| **Wysoki wpływ** | **Eksperci i CISO – dbaj o akceptację.** CISO, dział prawny i DPO. Wysoki wpływ, mniejsze bieżące zainteresowanie; bez nich projekt stanie na audycie. | **Kluczowi gracze – współpracuj ściśle.** Sponsor i zarząd. Wysoki wpływ i zainteresowanie; oczekują jasnych KPI i regularnych raportów. |
| **Niski wpływ** | **Otoczenie – obserwuj.** Podmioty zewnętrzne i działy poboczne; wystarczy minimum komunikacji. | **Użytkownicy – informuj i angażuj.** Inżynierowie i pracownicy operacyjni. Niski formalny wpływ, ale to od nich zależy, czy narzędzie się przyjmie. |

### Model Salience: 3 atrybuty zamiast siatki 2×2

1. **Władza (power)** – możliwość przeforsowania decyzji: budżet, prawo weta, kontrola dostępu lub przymus (coercive power).
2. **Prawomocność (legitimacy)** – formalny mandat, umowa lub podstawa prawna roszczeń (np. CISO, DPO, regulator).
3. **Pilność (urgency)** – presja czasu wymagająca natychmiastowej reakcji: awaria, incydent, wyciek, bliski termin.

> **Dlaczego w AI?** Macierz Power-Interest pomija pilność (kryzys, Shadow AI) i prawomocność (EU AI Act, DPO).

### Cztery kluczowe typy interesariuszy w projektach AI

| Typ | Atrybuty | Przykłady w AI |
|---|---|---|
| **Ostateczny** | 3: władza + prawomocność + pilność | Regulator (EU AI Act), CISO i DPO przy wdrożeniu lub incydencie. Pełna władza pod presją czasu. |
| **Dominujący** | 2: władza + prawomocność | Sponsor, CIO, CISO na starcie, ARB. Mają budżet lub mandat, ale nie goni ich jeszcze termin. |
| **Niebezpieczny** | 2: władza + pilność | Dostawca LLM (lock-in) lub eskalacja Shadow AI. Bez formalnego mandatu, ale z realną siłą nacisku. |
| **Wymagający** | 1: pilność | Użytkownicy Shadow AI na początku projektu. Mają pilną potrzebę biznesową, ale brak im formalnej władzy. |

Pozostałe 3 typy (niższy priorytet na starcie): **uśpiony** (władza: rada nadzorcza, PE) · **dyskrecjonalny** (prawomocność: CSR) · **zależny** (prawomocność + pilność: zespoły, HR).

### Interesariusze przesuwają się do środka

Diagram Venna (władza · prawomocność · pilność) ze slajdu:

| Obszar diagramu | Typ | Kto |
|---|---|---|
| tylko władza | Uśpiony | Rada Nadzorcza · PE |
| tylko prawomocność | Dyskrecjonalny | CSR · Green AI |
| prawomocność + pilność | Zależny | Zespoły · HR |
| tylko pilność | Wymagający | Shadow AI (start) |
| władza + prawomocność | Dominujący | Sponsor · CIO · CISO |
| władza + pilność | Niebezpieczny | Dostawca · Shadow AI |
| środek (wszystkie trzy) | ★ Ostateczny | EU AI Act · CISO / DPO |

```mermaid
flowchart LR
    DOM[Dominujący<br/>Sponsor · CIO · CISO] -- "CISO + pilność" --> OST[★ OSTATECZNY<br/>EU AI Act · CISO / DPO]
    WYM[Wymagający<br/>Shadow AI start] -- "Shadow AI + przymus" --> NIE[Niebezpieczny<br/>Dostawca · Shadow AI]
```

- **CISO: dominujący → ostateczny** – ma władzę i mandat od początku; tuż przed wdrożeniem dochodzi pilność i projekt może stanąć jednym wetem.
- **Shadow AI: wymagający → niebezpieczny** – przez fakty dokonane i ryzyko wycieku danych zyskuje narzędzie przymusu (coercive power).
- **Wniosek dla architekta** – mapa z fazy A szybko się dezaktualizuje; włączaj CISO i DPO już przy ustalaniu zakresu, zanim powstanie kod.

### Pięć person: sprzeczne interesy w firmie

| Obszar | Persona | Głos |
|---|---|---|
| Biznes | Sponsor | „Wdróżmy od razu asystenta dla klientów i automatyczne wyceny!” |
| Bezpieczeństwo | CISO | „Wykluczone. Klienci obejdą blokady (jailbreak), a wyceny ujawnią marże.” |
| Operacje | Head of Platform | „Kto weźmie dyżur 24/7 przy niestabilnym API zewnętrznego LLM?” |
| Dane | CDO | „Pliki PDF nie mają właściciela i leżą w nich stare cenniki.” |
| Architektura | Lead EA | „Spiszmy kompromis w ADR-01 i nie dokładajmy długu do ERP.” |

### Jak rozmawiać z każdą ze stron

| Z biznesem i sponsorem | Z IT i bezpieczeństwem |
|---|---|
| mów o wartości biznesowej i czasie wdrożenia (time-to-market) | mów o interfejsach API, SLA i konkretnych metrykach |
| pokaż realne zagrożenia związane z Shadow AI | przedstaw model zagrożeń (threat model) |
| ustal mierzalne wskaźniki sukcesu (KPI) | zaprojektuj filtry i nadzór człowieka (human-in-the-loop) |
| policz, ile firmę kosztuje brak działania | zapewnij pełne logowanie zapytań na potrzeby audytu |

---

## 03 · Stan obecny (As-Is) i dług techniczny

*Dlaczego AI nie działa w próżni i jak zmapować obecne systemy przed wdrożeniem.*

### Zanim dobierzesz model, zmapuj obecne systemy

- **Katalog stanu obecnego (As-Is)** – spis działających aplikacji, baz danych, interfejsów, arkuszy Excela i doraźnych skryptów.
- **Mapa zależności i punktów awarii** – pokazuje, skąd moduł AI weźmie dane i które systemy ucierpią, gdy popełni błąd.
- **Fundament pod fazy C i D** – zanim dobierzemy model czy bazę wektorową, musimy znać ograniczenia obecnych systemów (legacy).

> **Przestroga:** wdrożenie AI na bałagan w systemach nie usuwa chaosu – tylko automatyzuje powstawanie błędów.

### Trzy obszary długu technicznego w projektach AI

| Architektura | Dane | Infrastruktura |
|---|---|---|
| **Monolity bez API.** 15-letnie systemy ERP/CRM z bezpośrednimi zapytaniami do bazy zamiast jawnych interfejsów API. | **Silosy i brak właścicieli.** Nieuporządkowane pliki na dyskach, powielone dokumenty i brak wersjonowania. | **Brak monitoringu.** Brak centralnej telemetrii, kontroli kosztów tokenów i nadzoru nad wywołaniami zewnętrznych API. |

### Specyficzny dług AI: CACE i narzut operacyjny

| Brak izolacji | Dane | Zależności | Koszt ciągły |
|---|---|---|---|
| **Zasada CACE.** Changing Anything Changes Everything: zmiana promptu lub danych potrafi zepsuć resztę systemu. | **Pipelines Hell.** Łańcuchy doraźnych skryptów łączących (glue code) bez testów i dokumentacji. | **Ukryci odbiorcy.** Inne zespoły podpinają się pod wyniki modelu bez ewidencji i uzgodnionego SLA. | **Narzut operacyjny AI.** Stały koszt ewaluacji, zabezpieczeń (guardrails) i nadzoru człowieka. |

### Nasze case study: Polska Grupa Przemysłowa

**Systemy i dług techniczny:**

- monolit ERP sprzed 15 lat, modyfikowany bez dokumentacji,
- systemy SCADA i sterowniki maszyn odizolowane w sieciach zakładowych,
- brak centralnej bramki API i szyny zdarzeń.

**Ludzie i wiedza:**

- 3500 pracowników w 3 fabrykach i salonach partnerskich,
- instrukcje DTR w papierowych segregatorach i skanach PDF,
- handlowcy korzystają z lokalnych arkuszy Excela i publicznych czatów AI.

### Gartner TIME: porządkujemy obecne systemy

| | **Wysoka jakość** | **Niska jakość** |
|---|---|---|
| **Wysoka wartość** | **Invest.** Portal B2B w chmurze AWS. Nowoczesny kanał dla 450 dealerów – warto go skalować i rozwijać. | **Migrate / Replace.** 15-letni ERP (obuduj warstwą odczytową) oraz kluczowe arkusze MegaCalc i Shadow AI – zastąp, zamiast zakazywać. |
| **Niska wartość** | **Tolerate.** Stabilne narzędzia pomocnicze, gdzie AI nie daje przewagi. Wystarczą poprawki bezpieczeństwa. | **Eliminate.** Powielone moduły raportowe, porzucone skrypty i stare kopie plików na dyskach. Do wygaszenia. |

### Dlaczego nie podpina się LLM wprost do starego ERP

```mermaid
flowchart LR
    N["01 · Naiwny pomysł<br/>„Podłączmy agenta AI bezpośrednio<br/>do produkcyjnej bazy ERP”"] --> Z["02 · Zderzenie z ERP<br/>blokady tabel, brak kontroli uprawnień,<br/>ryzyko destrukcyjnych zapytań (DROP TABLE)"]
    Z --> O["03 · Chaotyczne obejścia<br/>doraźne kopie bazy i nieudokumentowane<br/>skrypty – rosnący dług techniczny"]
    O --> S["04 · Architektura EA (standard)<br/>wydzielony model odczytowy (read model),<br/>bramka API i rozdzielenie uprawnień"]
```

---

## 04 · Wybór zakresu: kiedy powiedzieć „nie”

*Jak wybrać właściwy zakres (scoping) i odrzucić projekty pozorne.*

### Pułapka „AI do wszystkiego” (AI-washing)

- **Presja mody** – oczekiwanie zarządu na wdrożenie AI bez wskazanego problemu biznesowego.
- **Młotek i gwoździe** – używanie modeli językowych tam, gdzie wystarczy prosta reguła albo zapytanie SQL.
- **Niedoszacowanie TCO** – patrzenie wyłącznie na cenę tokenów, z pominięciem kosztów integracji, utrzymania i audytu.

> **80%** projektów AI nie trafia na produkcję przez źle dobrany zakres i brak integracji (RAND Corp., 2024).

### Zdolność biznesowa to nie zdolność modelu

| Zdolność biznesowa (co robimy) | Zdolność modelu (czym ją wspieramy) |
|---|---|
| stabilna w czasie i niezależna od narzędzi | zmienna technika lub funkcja (RAG, wywoływanie narzędzi) |
| np. utrzymanie ciągłości linii produkcyjnej | np. wyszukiwanie semantyczne w bazie DTR |
| opisuje realną wartość dla organizacji | element architektury aplikacji, nie cel sam w sobie |
| punkt wyjścia dla faz A i B w TOGAF 10 | wzmacnia wybraną zdolność biznesową |

### Trzy kryteria oceny pomysłu na AI

| Wartość | Wykonalność | Ryzyko |
|---|---|---|
| **Wpływ biznesowy.** Czy usuwamy realne wąskie gardło, które powoduje konkretne straty lub wysokie koszty? | **Gotowość danych i API.** Czy mamy dane w wersji cyfrowej i stabilne interfejsy do integracji z systemami? | **Koszt błędu modelu.** Jakie będą skutki finansowe, prawne i dla BHP, jeśli model się pomyli? Czy wyłapiemy błąd na czas? |

> **Zasada ryzyka:** odrzuć lub zawęź projekt, jeśli ryzyko szczątkowe (prawdopodobieństwo × koszt) mimo zabezpieczeń przekracza akceptowalny poziom.

### Polska Grupa Przemysłowa: przegląd opcji

**Pomysły odrzucone:**

- **Autonomiczne ofertowanie B2B** – błędny rabat podany przez model grozi wielomilionową stratą na kontrakcie.
- **Automatyzacja księgowości** – proces deterministyczny; OCR i reguły są 10× tańsze i pewniejsze.

**Wybrana opcja (MVP z zabezpieczeniami) – asystent serwisu i utrzymania ruchu:**

- tryb citation-first: cytaty i numery stron z tekstowych DTR,
- zakaz generowania procedur BHP i bezpiecznego wyłączania maszyn bez źródła,
- wymierny efekt: krótsze przestoje w fabryce (40 tys. zł/h).

### Odrzucenie złego pomysłu to zysk, nie porażka

> „Istotą strategii jest wybór tego, czego nie robić.”
> — Michael Porter, *Harvard Business Review* (1996)

---

## 05 · Pierwsza decyzja: ADR-01

*Jak zapisać wybór pierwszego projektu i uzasadnić odrzucone opcje.*

### Dlaczego zapisujemy wybór zakresu w ADR-01?

- **Ochrona przed amnezją** – za rok nikt nie będzie pamiętał, dlaczego nie zautomatyzowaliśmy księgowości.
- **Koniec debat w kółko** – spisana decyzja ucina wracanie do tych samych sporów na każdym posiedzeniu komitetu.
- **Rola w TOGAF (faza A)** – strategiczny ADR uzupełnia Architecture Vision i Business Case, zapisując granice techniczne i kompromisy dla ARB.

> **Cel ADR-01:** strategiczny ADR określa granice zakresu, uzasadnia odrzucone opcje i wyznacza warunki brzegowe projektu.

### Cztery elementy dobrego ADR-01

| Kontekst | Decyzja | Odrzucone | Konsekwencje |
|---|---|---|---|
| **Stan As-Is i problem.** Przestoje linii (40 tys. zł/h), instrukcje DTR w segregatorach i w skanach PDF bez warstwy tekstu. | **Zakres etapowy (MVP).** Etap 1: niezależny asystent RAG (citation-first) na tekstowych DTR – bez ERP i schematów CAD. | **Opcje alternatywne.** Automatyczne ofertowanie (zbyt duże ryzyko) oraz bezpośrednia integracja MVP z 15-letnim ERP. | **Koszty i zobowiązania.** OCR tekstowych DTR, właściciel danych (UR), analiza EU AI Act oraz etap 2 (read model + modele analizujące obrazy). |

### Szkic decyzji ADR-01 dla naszej firmy

| Pole | Treść |
|---|---|
| Tytuł | ADR-01: wybór zakresu projektu AI – asystent utrzymania ruchu (etap 1: MVP). |
| Status | proponowany (proposed), do akceptacji przez Architecture Review Board. |
| Kontekst | awarie linii kosztują 40 tys. zł/h; dokumentacja techniczno-ruchowa (DTR) leży w segregatorach i skanach PDF bez warstwy tekstu na NAS. |
| Decyzja | etap 1 (niezależne MVP): wyszukiwanie citation-first w tekstowej DTR po OCR – bez ERP, schematów CAD (komputerowe wspomaganie projektowania) i EPLAN. Etap 2: read model do ERP i modele analizujące obrazy. |
| Odrzucone alternatywy | autonomiczne ofertowanie B2B (ryzyko błędnych rabatów), automatyzacja księgowości przez LLM (proces deterministyczny) oraz bezpośrednia integracja MVP z 15-letnim ERP. |
| Konsekwencje | dział utrzymania ruchu (UR) zostaje właścicielem bazy DTR; zakaz generowania procedur BHP i bezpiecznego wyłączania maszyn bez źródła oraz analiza wymogów EU AI Act. |

---

## 06 · Prace domowe przed zjazdem 3

*Cztery zadania do wspólnego dossier firmy (przydział zadań do grup na Discordzie).*

### Wspólny fundament, własne projekty na zaliczenie

```mermaid
flowchart LR
    A["01 · Prace domowe grup<br/>grupy dzielą się zadaniami i razem budują<br/>opis firmy, systemów, procesów i framework"] --> B["02 · Wspólne dossier firmy<br/>efekty trafiają na Discorda –<br/>wspólna baza wiedzy dla wszystkich"]
    B --> C["03 · Własny HLD i ADR-y<br/>każda grupa korzysta z fundamentu<br/>przy budowie własnego HLD i ADR-ów"]
    C --> D[04 · Obrona projektu]
```

### Praca domowa 1: rozbrojenie konfliktu interesariuszy

- **Scenariusz kryzysowy** – dyrektor handlowy (CCO) żąda narzędzia AI do wycen dla 450 dealerów „na wczoraj” i grozi zakupem usługi SaaS kartą firmową (limit 10 tys. zł poza IT).
- **Sprzeczne interesy** – założyciel (58% akcji) wetuje amerykańską chmurę ze strachu o utratę know-how, a fundusz private equity (37%) naciska na szybki wzrost zysku przed sprzedażą firmy (2027–2028).
- **Zadanie** – przygotuj z perspektywy architekta plan negocjacji dla 3 stron: dyrektora handlowego, założyciela i dyrektora ds. bezpieczeństwa informacji (CISO).
- **Zakres planu** – co każda strona dostaje, z czego rezygnuje oraz jak zatrzymać Shadow AI bez paraliżowania biznesu.

### Praca domowa 2 (wariant A): ADR-01A – weto dla bota B2B

- **Pomysł zarządu** – „Uruchommy chatbota AI dla 450 zewnętrznych dealerów, podpiętego bezpośrednio do bazy ERP i aktualnych cenników z rabatami”.
- **Zadanie** – przygotuj dokument ADR-01A, w którym jako architekt uzasadniasz odrzucenie tego pomysłu lub mocne ograniczenie jego zakresu.
- **Wymagane elementy** – rozdzielenie zdolności biznesowej od zdolności modelu, oszacowanie ryzyka szczątkowego błędów modelu (błędny rabat, ujawnienie marż) oraz ryzyka integracji z ERP.
- **Alternatywy** – przedstaw co najmniej 2 bezpieczniejsze warianty (w tym jeden bez modelu językowego) wraz z ich konsekwencjami.

### Praca domowa 3 (wariant B): ADR-01B – zakres asystenta

- **Obszar biznesowy** – zespół reklamacji i serwisu gwarancyjnego (lub konstruktorzy z fabryki aluminium) tonie w mailach, zdjęciach usterek i wielostronicowych specyfikacjach w plikach PDF.
- **Zadanie** – zaprojektuj bezpieczny zakres wdrożenia asystenta AI i zapisz go w dokumencie ADR-01B do akceptacji przez komitet architektoniczny (ARB).
- **Wymagane elementy** – konkretny problem i miara sukcesu, model współpracy z człowiekiem (human-in-the-loop), wskazanie właściciela danych oraz granice dostępu do systemów źródłowych.
- **Odrzucone opcje** – opisz co najmniej 2 odrzucone warianty (np. pełną automatyzację decyzji bez człowieka oraz zakup gotowego narzędzia bez integracji z bazą wiedzy).

### Praca domowa 4: mapa procesów biznesowych (As-Is)

- **Punkt wyjścia** – na podstawie opisu firmy PGP Fenestra S.A. wskaż kluczowe procesy biznesowe (m.in. ofertowanie, produkcję, utrzymanie ruchu, reklamacje) i zależności między nimi.
- **Zadanie** – pokaż te procesy oraz przepływ danych między rolami, systemami (ERP, portal B2B, NAS) i obejściami (Excel / MegaCalc, WhatsApp, PDF).
- **Wymagane elementy** – diagramy w Mermaid w pliku Markdown (.md) oraz wskazanie głównych wąskich gardeł i miejsc utraty danych.
- **Wniosek dla AI** – oznacz na mapie kroki, w których AI ma realny sens, oraz te, których nie należy oddawać modelowi językowemu.

---

## Pytania?

- Materiały i szablony ADR: architekturaai.pl → Przedmioty → 03
- Kanał przedmiotu na Discordzie: `#03-integracja`
- Termin oddania prac domowych: środa przed zjazdem 3, godz. 23:59 (na wskazanym kanale na Discordzie).
- Przydział zadań do grup pojawi się na Discordzie; pytania zadawajcie na kanale `#03-integracja`.

Do zobaczenia na zjeździe 3!

## Powiązania

- Przedmiot: [README](../README.md)
- [INT03 · wykład 1: Enterprise Architecture](../zjazd-01_2026-11-07/wyklad-1-v2.md) – poprzedni wykład
- [INT03 · ADR-01A](homework/ADR-01A.md) – praca domowa ADR-01
- [INT03 · persony interesariuszy](homework/persony-interesariusze.md) – praca domowa: persony
- [PM04 · zjazd 1: czy projekt potrzebuje AI](../../04-ASAI-PM04-zarzadzanie-projektami/zjazd-01_2026-11-07/Zjazd_01_Prezentacja.md) – kiedy powiedzieć „nie” projektowi AI
- [Słownik pojęć](../../glossary.md) – ARB, Model Salience
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#48 Epic: SDLC and testing](https://github.com/lukaszFD/cyber-sentinel/issues/48) – ADR w repozytorium projektu
