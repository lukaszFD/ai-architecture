# Czy ten projekt w ogóle potrzebuje AI?

**Przedmiot 04 · Zjazd 1** – Projekty AI: praktyka zarządzania
**Prowadzący:** Michał Denka, EMBA, PMP, MBCS
**Data:** niedziela, 8 listopada 2026, zjazd 1

> Konwersja pliku `Zjazd_01_Prezentacja.pptx` do Markdown. Notatki prelegenta są w zwijanych sekcjach „Notatki prelegenta”. Pominięto portret prowadzącego.

---

## Spis treści

- [01 · O kursie](#01--o-kursie)
- [02 · Jak myśleć o projekcie AI](#02--jak-myśleć-o-projekcie-ai)
- [03 · Hipoteza i kryterium stop](#03--hipoteza-i-kryterium-stop)
- [04 · Case](#04--case)
- [05 · Warsztat](#05--warsztat)
- [Połączmy się](#połączmy-się)

<details><summary>Notatki prelegenta (slajd tytułowy)</summary>

Otwarcie (0–5 min razem ze slajdem 2). Kurs jest o decyzjach, nie o technologii.

</details>

---

## 01 · O kursie

### Jak pracujemy w tym kursie

> „Dostałem projekt, w którym AI jest istotnym elementem. Jak nim kierować, skoro AI zachowuje się inaczej niż klasyczne IT?”

| Przypadek | Teczka | Role |
|---|---|---|
| **Jeden case na grupę.** 10 zjazdów, „psuty” niespodziankami. | **Teczka i dziennik.** Wersje artefaktów – nic nie nadpisujemy. | **Cztery role.** R1 dostarczenie · R2 wartość · R3 inżynieria · R4 dane i ryzyko |

| Finał | Przedmiot 08 | Poza zakresem |
|---|---|---|
| **Pytanie na koniec:** „Daliśmy wam 2 miliony. Czy to był sukces?” | **Wspólnie z 08.** Te same grupy i ta sama karta architektury. | **Czego tu nie uczymy.** Modeli, metryk i prawa – od tego są inne przedmioty. |

<details><summary>Notatki prelegenta</summary>

Kurs jest o decyzjach, nie o technologii. Na każdym zjeździe każda rola w grupie ma swoje zadanie – technicy nie będą siedzieć obok tematów zarządczych.
Grupy są te same co u Marka (przedmiot 08); kartę architektury prowadzicie wspólnie dla obu przedmiotów.

</details>

### Skąd ja to wiem

**Michał Denka** · EMBA, PMP, MBCS · Project Management · Data & AI Delivery · linkedin.com/in/mdenka

| Liczba | Opis |
|---|---|
| 40+ | PM-ów i specjalistów PMO w zespole |
| ~80 | specjalistów w domenie Data & AI |
| €10M+ | portfel transformacji i innowacji |
| 40 000+ | użytkowników ERGO GPT w Europie |

**Wdrożenia AI · ML i LLM**

- AI Factory – platforma do budowy i operacjonalizacji modeli ML.
- Platforma danych dla underwriterów – 700+ użytkowników, 20+ spółek, 16 krajów; rozbudowa o LLM do pracy z bazą.
- ERGO GPT – roll-out GenAI dla 40 000+ osób z governance przypadków użycia.
- LLM dla IFRS 17 – jeden z najbardziej złożonych standardów sprawozdawczych.

**Duże programy i wdrożenia**

- Portal klienta ERGO – interim Program Director: €3M+ dowiezione w 90 dni.
- CRM i contact center dla ogólnopolskiej sieci DIY (Dynamics 365, Genesys) – w zakresie, terminie i budżecie.
- Oliver Wyman – Dynamics 365 dla zespołów globalnych; scoring kredytowy w CEE; zgodność z PIPL.

**Regulacje, prawo, governance**

- Audyty BaFin – obsługa pytań niemieckiego nadzoru finansowego.
- Legal, compliance, governance – w harmonogramie od pierwszego dnia.
- Audyt i wyjaśnialność – AI w procesie regulowanym, zero istotnych incydentów.
- Grupa robocza ds. AI – Ministerstwo Cyfryzacji (2024–2025).

**Nagrody · The Digital Insurer:** EMEA Insurer Innovation Award 2022 – zwycięzca; EMEA Insurer Innovation Award 2024 – finalista.

**Certyfikaty i członkostwa:** PMP® (PMI) · AgilePM® Practitioner (APMG) · Executive MBA (Koźmiński) · MBCS – członek BCS, The Chartered Institute for IT (UK).

<details><summary>Notatki prelegenta</summary>

4 minuty. Nie czytaj slajdu – on ma działać sam. Ty mówisz tylko trzy rzeczy.

1. „Nie trenuję modeli. Moja praca to decydowanie, co robimy, czego nie robimy, kogo potrzebujemy i co mówimy zarządowi – i dowiezienie tego.”
2. Dwa różne projekty AI, dwa różne pytania: w underwritingu (klasyczny ML) pytanie brzmiało „jaki rodzaj AI” – dlaczego NIE LLM: [wyjaśnialność, regulator, audyt]. W ERGO GPT (LLM) – „który z setek pomysłów naprawdę potrzebuje AI”: bramka dla przypadków użycia [jak działała]. Dziś wypełnicie tę samą kartę decyzji.
3. Regulacje są w harmonogramie od pierwszego dnia: zapytania BaFin, legal i compliance to nie formalność na końcu (zapowiedź Z8).

Na koniec: „Jestem na LinkedInie – zaproście mnie, chętnie zostanę w kontakcie także po kursie.”

Persony: P1 i P3 – lider AI bez formalnego przygotowania technicznego; P4/P5 – o sukcesie decydowała platforma (AI Factory); P6 – regulator i audyt; P8 – skala 40 000 osób, adopcja to nie wartość.

Poufność: tylko fakty publiczne (jak na LinkedInie); bez kwot wewnętrznych, nazw jednostek, ludzi i treści zapytań BaFin.

</details>

---

## 02 · Jak myśleć o projekcie AI

### Teza zjazdu

> **AI nie unieważniła zarządzania projektami.**
> Zmienił się materiał, nie kontrakt. Termin, budżet i wymagania zostają.

<details><summary>Notatki prelegenta</summary>

Jedno zdanie, pauza. To, co umiecie z klasycznych projektów, nadal działa – zmienia się to, z czego budujecie.

</details>

### Co się zmienia

| Zakres | Koszt | Wynik |
|---|---|---|
| **Zakres to hipoteza.** Wracamy do tego na Zjeździe 4. | **Koszt rośnie z użyciem.** Wracamy do tego na Zjazdach 3 i 6. | **Wynik bywa negatywny – i to normalne.** Wracamy do tego na Zjeździe 5. |

> **Zapamiętaj:** zakres przestaje być listą funkcji, koszt nie kończy się z wdrożeniem, a „nie wyszło” jest pełnoprawnym wynikiem.

<details><summary>Notatki prelegenta</summary>

Trzy rzeczy, które się zmieniają – i gdzie w kursie do nich wrócimy. Zakres przestaje być listą funkcji, staje się hipotezą do sprawdzenia. Koszt nie kończy się z wdrożeniem. A „nie wyszło” jest pełnoprawnym wynikiem.

</details>

### Demo to nie wdrożenie

| Demo · na konferencji lub u dostawcy | Prawdziwe życie · firma, 8 tys. osób |
|---|---|
| **10 przykładów, 10 minut – działa** | **240 tys. pytań rocznie** |
| przykłady wybrane tak, żeby wyszło | skala: każde pytanie kosztuje – to pozycja w budżecie |
| dane przygotowane i wyczyszczone wcześniej | dane wrażliwe: wynagrodzenia, urlopy, wypowiedzenia |
| jeden użytkownik, żadnych połączeń z systemami firmy | integracje: system zgłoszeń IT i system kadrowy |
| nikt nie pyta, ile to kosztuje i co, gdy się pomyli | uprawnienia: nikt nie może zobaczyć danych kolegi |
| | odpowiedzialność: błędna odpowiedź = zobowiązanie pracodawcy |

> **Gartner · 07.2024:** co najmniej 30% projektów GenAI porzuconych po PoC do końca 2025 r. Przyczyny: dane, kontrola ryzyka, koszty, niejasna wartość.
> Żadna nie brzmi „model był za słaby”. Różnicę robi gotowość organizacji.

<details><summary>Notatki prelegenta</summary>

Pytanie do sali na start: „Kto z was widział demo AI, które działało idealnie?” – i: „Ile z tych rzeczy z prawej było w tym demo?”

Lewa kolumna to dokładnie to, co widział sponsor z maila w waszych case’ach. Prawa – przykład demonstracyjny (asystent dla pracowników), na którym pokazuję liczby na wszystkich slajdach.

„Organizacja gotowa – dane opisane i dostępne, integracje, właściciel procesu – zrobi pierwszy PoC w tydzień. Nieprzygotowana wyda dużo pieniędzy, żeby zbudować wszystko od zera, i dopiero wtedy odkryje, że projekt nie ma sensu.”

Dlatego w karcie decyzji jest osobny punkt o gotowości organizacji (punkt 3).

Źródło: Gartner, komunikat z 29.07.2024.

</details>

### Dobry problem dla AI czy „zarząd chce AI”?

| Sygnały za – dobry problem | Sygnały ostrzegawcze – „zarząd chce AI” |
|---|---|
| duży wolumen pracy poznawczej | rozwiązanie znane przed problemem |
| zmienne wejście | brak baseline’u |
| tolerancja na błąd albo tani sposób jego wyłapania | zero tolerancji błędu bez nadzoru |
| mierzalny baseline | problem regułowy |
| dane z prawem do użycia | „konkurencja ma” |
| właściciel procesu chce zmiany | sukces = „wdrożyliśmy” |

<details><summary>Notatki prelegenta</summary>

Brak 4 z 6 sygnałów nie znaczy „nie róbcie”, tylko „zacznijcie od tego, czego brakuje”.

Do sceptyków (P1, P2, P5): sceptycyzm po Big Data i RPA to kapitał. Pułapka to trzecia runda analizy ryzyka zamiast taniego 4-tygodniowego eksperymentu.

Inne branże: klasyfikacja reklamacji konsumenckich (FMCG) – tak; „AI samo uzna gwarancję” (automotive) – nie.

Twoja historia (30 s): rozmowa z zespołem Della na konferencji AI w Amsterdamie (2024) – [ok. 700 zidentyfikowanych przypadków użycia AI, realizowane 3, bo tylko te miały dodatni zwrot – potwierdź liczby]. „Lista pomysłów to nie portfel. Portfel to lista pomysłów po filtrze wartości.”

</details>

### Prosta zasada

> „Don’t be afraid to launch a product without machine learning.”
> — Google, *Rules of Machine Learning* – reguła nr 1

> „Najprostsze rozwiązanie, które działa. Złożoność tylko wtedy, gdy jest potrzebna.”
> — Anthropic, *Building effective agents* (2024)

<details><summary>Notatki prelegenta</summary>

30 sekund. Dwie firmy, które żyją z AI, mówią: zacznij bez niej.

</details>

### Reguły, klasyczny ML czy LLM – i hybryda

| | Reguły | Klasyczny ML | LLM (API) |
|---|---|---|---|
| Pierwszy sygnał | dni | miesiące (dane, trening, walidacja) | dni (prototyp na API) |
| Koszt stały | niski | wysoki | niski do średniego |
| Koszt zmienny | bliski zera | niski | rośnie z użyciem |
| Przewidywalność | wysoka | średnia | niska do średniej |
| Gdzie siedzi ryzyko | wyjątki, utrzymanie reguł | „model nie wyjdzie” po roku R&D | integracja, dane, gotowość organizacji, ewaluacja na skali |
| Najlepsze do | struktury, formularzy, progów | klasyfikacji na długiej historii, wyjaśnialności | zmiennego tekstu, szkiców, ekstrakcji |

> Najczęściej **hybryda**: reguły dla struktury, ML lub LLM dla zmiennego wejścia, człowiek dla niepewnych przypadków i wysokiego ryzyka.

<details><summary>Notatki prelegenta</summary>

W klasycznym ML pieniądze idą w R&D, zanim zobaczysz efekt – i mogą przepaść. W LLM efekt widać szybko, ale to złudzenie postępu: miesiące zjada integracja z systemami i warstwa danych, nie model. W domenach krytycznych (medycyna, część finansów) nadal częściej klasyczny ML albo dotrenowanie – wyjaśnialność i walidacja wygrywają z szybkością. „Projekt AI” często okazuje się w 40% projektem porządkowania formularzy. Persona P3.

</details>

### Build, buy, API, self-hosting – decyzja zarządcza

| | Build | Buy | API | Self-hosting |
|---|---|---|---|---|
| Co to jest | własny model | funkcja dostawcy | model + integracja | model u siebie |
| Koszt | wysoki, stały | za użycie lub abonament | rośnie z wolumenem | GPU i zespół platformowy |
| Czas | miesiące | tygodnie | tygodnie | tygodnie do miesięcy |
| Ryzyko | „model nie wyjdzie”, utrzymanie | dane i zmiany u dostawcy | dane, zmiana modelu | utrzymanie, wydajność, wersje |
| Kontrola | pełna | niska | średnia | pełna, z danymi |

> **Uwaga:** „Buy” często przychodzi samo – dostawca włącza funkcję AI w zwykłej aktualizacji.

<details><summary>Notatki prelegenta</summary>

Self-hosting: przykład z rynku (bez nazwy firmy) – ubezpieczyciel z ok. 120 serwerami GPU i lokalnymi modelami dla developerów, rozbudowywanymi od lat. Ta opcja wróci jako jedna z odpowiedzi na Zjeździe 8. Persony P2, P4.

Twoja historia (2 min): transformacja CRM i contact center (Dynamics 365, Genesys) dla ogólnopolskiej sieci handlowej – jak w RFP odróżniałeś demo od wykonalności: [scenariusze na własnych danych, referencje produkcyjne, pytanie „co się stanie, gdy…”]. Persony P2, P6, P1.

Inne branże: dostawca MES z „AI do kontroli jakości”, platforma e-commerce z „AI do rekomendacji”.

</details>

---

## 03 · Hipoteza i kryterium stop

### Hipoteza wartości – szablon

> Wierzymy, że **[rozwiązanie]** dla **[kogo]** spowoduje **[mierzalną zmianę]** względem **[baseline]**, co sprawdzimy do **[termin]** za **[kwota]**.
>
> Jeśli do **[termin]** nie osiągniemy **[próg]**, to **[stop / zmiana kierunku]**, a decyduje **[kto]**.

<details><summary>Notatki prelegenta</summary>

Dwa zdania. Pierwsze mówi, co sprawdzamy. Drugie – kiedy przestajemy i kto o tym decyduje. Drugie zdanie piszemy dziś, nie po wynikach.

</details>

### Życzenie czy hipoteza?

**Życzenie:**

> „Asystent AI zastąpi Service Desk i dział kadr odpowie sam.”

**Hipoteza:**

> Asystent odpowie na pytania o procedury IT i kadrowe i założy zgłoszenie w ITSM, skracając rozwiązanie prostych spraw z 2 dni do 2 godzin dla ok. 40% pytań, bez wzrostu odsetka zgłoszeń otwieranych ponownie ponad dzisiejsze 9%. Sprawdzimy w PoC do końca marca za maks. 250 tys. zł. Mniej niż 85% poprawnych odpowiedzi na próbce 500 pytań lub koszt powyżej 1 zł za pytanie → stop. Decydują dyrektor HR i CIO.

Przykład demonstracyjny: asystent AI dla pracowników. Waszej hipotezy tu nie ma – napiszecie ją za chwilę.

<details><summary>Notatki prelegenta</summary>

„Zwróćcie uwagę na strukturę, nie na liczby.”

Dlaczego stop piszemy teraz: kryterium stop pisane po wynikach to negocjacja. Dziś nikt nic nie zainwestował – to najtańszy moment (eskalacja zaangażowania wraca na Zjeździe 3).

Twoja historia, jeśli jest czas (1–2 min): [przypadek użycia, który odrzuciliście w governance ERGO GPT – co, dlaczego, co zyskaliście].

</details>

---

## 04 · Case

### Trzy projekty, jedna lekcja

| Epoka klasycznego ML | Epoka LLM · udany | Epoka LLM · cofnięty |
|---|---|---|
| **IBM Watson × MD Anderson, 2012–2017** | **Octopus Energy, od 2023** | **Commonwealth Bank of Australia, 2025** |
| ok. 62 mln USD | AI odpowiada na ponad 1/3 e-maili klientów | voicebot zamiast 45 konsultantów |
| 6 z 7 umów bez przetargu | satysfakcja ok. 80% vs ok. 65% u pracowników | miało być 2 000 połączeń tygodniowo mniej – było więcej |
| opłaty tuż poniżej progu zgody rady | własna platforma i dane o procesie | decyzja cofnięta, bank przyznał błąd w ocenie |
| brak integracji z nowym systemem EHR | liczby z wypowiedzi CEO, nie z audytu | |
| audyt University of Texas, 2017 | | |

Tło 2026: 55% pracodawców żałuje zwolnień uzasadnianych AI (Forrester, Predictions 2026).

*Źródła: Cancer Letter 2017 · IEEE Spectrum 2019 · Sifted 2023 · Bloomberg 08.2025 · Forrester 10.2025.*

<details><summary>Notatki prelegenta</summary>

12 minut. Watson: „To projekt sprzed LLM. Mechanika ryzyka była inna – lata R&D, zanim cokolwiek było widać. Pokazuję go, bo lekcja o braku hipotezy wartości i ominiętych bramkach jest ponadczasowa.”

CBA: bank argumentował spadkiem liczby połączeń o 2 000 tygodniowo; w praktyce liczba połączeń rosła, potrzebne były nadgodziny i odbieranie telefonów przez liderów zespołów. Po sprzeciwie związku zawodowego bank przyznał, że ocena „nie uwzględniła odpowiednio wszystkich istotnych czynników biznesowych”, i cofnął decyzję.

Wnioski: Watson – technologia i ambicja zamiast sprawdzalnej hipotezy; ominięte bramki to sygnał ostrzegawczy; organizacja (integracja z EHR) zabiła projekt bardziej niż technologia. CBA – ta sama lekcja w epoce LLM, w tygodniach, nie latach. Octopus – własna platforma i dane o procesie (do P4), zaczęli od części wolumenu, porównali z ludźmi.

</details>

### Cztery pytania do tych projektów

1. Jaka była hipoteza wartości – i czy ktoś ją zapisał sprawdzalnie?
2. Kiedy był pierwszy moment, żeby powiedzieć „stop”?
3. Kto miał interes, żeby tego nie mówić?
4. Co miał Octopus, czego nie miały MD Anderson ani CBA?

<details><summary>Notatki prelegenta – odpowiedzi</summary>

**1. Jaka była hipoteza wartości i czy dało się ją sprawdzić?**

- Watson: sprawdzalnej hipotezy nie było, była tylko wizja, że system „doradzi onkologom”. Nikt nie zapisał, co ma się poprawić, względem czego i do kiedy.
- CBA: hipoteza była i nawet miała liczbę: „voicebot zmniejszy liczbę połączeń o 2 000 tygodniowo, więc potrzebujemy 45 osób mniej”. Nikt jej jednak nie sprawdził, zanim zapadła decyzja o etatach.
- Octopus: hipoteza była sprawdzalna: część e-maili pisze AI, a satysfakcję klientów porównuje się z odpowiedziami pracowników. Był miernik, było porównanie z ludźmi, a obietnicy zwolnień nie było.

**2. Kiedy był pierwszy moment na „stop” albo „jeszcze nie”?**

- Watson: już na starcie, gdy pierwszą umowę zawarto bez przetargu i bez zgody IT. Później przy każdym z kilkunastu przedłużeń umowy. Najpóźniej przy decyzji o wdrożeniu nowego systemu dokumentacji (Epic): od tej chwili było wiadomo, że pilot pracuje na danych, które znikną.
- CBA: między „voicebot działa” a „zwalniamy”. Wystarczyło kilka tygodni obserwowania łącznej liczby połączeń.

**3. Kto miał interes, żeby tego nie mówić?**

- Watson: sponsorka i jej instytut (prestiż), kierownictwo szpitala i darczyńcy, IBM (flagowy przykład marketingowy) i PwC (płatne doradztwo, im dłużej, tym lepiej). Na słowie „stop” nikt w tym układzie nie zarabiał.
- CBA: zarząd, który chciał pokazać rynkowi, że „AI się opłaca” i tnie koszty.

**4. Co miał Octopus, czego nie miały MD Anderson ani CBA?**

- Własną platformę i dane o procesie, więc integracja nie była osobnym projektem.
- Start od części wolumenu (e-maile, nie wszystkie kanały).
- Porównanie z ludźmi na tym samym mierniku.
- Człowieka w pętli od pierwszego dnia.
- Wartość opisaną jako przepustowość i jakość, a nie jako etaty, więc nie miał sporu takiego jak CBA.

**Podsumowanie w jednym zdaniu:** Watson nie miał hipotezy, CBA miało hipotezę, ale jej nie sprawdziło, a Octopus sprawdzał ją na małej skali, zanim cokolwiek obiecał.

</details>

---

## 05 · Warsztat

*Wasze case’y i karta decyzji „AI czy nie”.*

<details><summary>Notatki prelegenta</summary>

Blok 2 – 45 minut. Przed przerwą rozdaj karty grup i karty architektury v0.

</details>

### Wasze case’y: pięć firm, jeden problem

Duży strumień korespondencji, sponsor z obietnicą, budżet 2 mln zł – i to samo pytanie na koniec kursu.

| Case | Branża | Strumień korespondencji |
|---|---|---|
| A | Ubezpieczenia | pisma klientów ubezpieczyciela |
| B | E-commerce | wiadomości klientów sklepu internetowego |
| C | Automotive | zgłoszenia gwarancyjne dealerów |
| D | Energetyka | pisma odbiorców energii |
| E | Spółka komunalna | pisma mieszkańców do wodociągów |

> **Na dziś:** każda karta ma coś, co łatwo przeoczyć. Nie powiem co.

<details><summary>Notatki prelegenta</summary>

3 minuty. Rozdanie kart grup i kart architektury v0 – każda grupa swój case. Na slajdzie tylko branże, żadnych liczb. Grupy z własnym case’em (ścieżka u Marka) dziś pracują na przydzielonym; decyzja o ścieżce zapada do Zjazdu 2.

</details>

### Warsztat: każda rola ma swoje zadanie

Harmonogram: 25 min równolegle · 5 min składania karty decyzji · 15 min: dwie grupy po 5 min i kontra sponsora.

| Rola | Zadanie |
|---|---|
| **R1 · Dostarczenie** | Hipoteza wartości v1 i kryterium stop według szablonu. Kto decyduje. |
| **R2 · Wartość i produkt** | Rozbicie procesu × kanał: reguły, ML, LLM czy człowiek – na próbce 10 pism z karty. |
| **R3 · Inżynieria i platforma** | Czy mamy dane i platformę na PoC w 4 tygodnie? Build, buy, API czy self-hosting – z karty architektury. |
| **R4 · Dane, ryzyko i infrastruktura** | Funkcja AI dostawcy z waszego case’u: 5 pytań, zanim przetworzy pierwsze dane. Kto musi to zobaczyć? |

<details><summary>Notatki prelegenta</summary>

Blok 2. 0–2 min: karty ról. Funkcja AI dostawcy dla R4: A – GenAI w contact center; B – „AI Agent” w helpdesku; C – moduł AI w systemie warsztatowym dealerów; D – voicebot na infolinii; E – moduł AI dostawcy GIS.

Kontra sponsora: „Za mało ambitne, konkurencja już to ma.” · „Po co kryterium stop – planujecie porażkę?” · „Dostawca mówi, że wystarczy włączyć jego funkcję” (odpowiada R4). Grupom, które dotarły do wiersza z celami, strategią lub umową w karcie faktów: „Skąd ten wiersz w waszej hipotezie? Ja mówiłem o etatach.” Czerwona flaga: powrót do obietnicy z maila sponsora.

</details>

### Karta decyzji „AI czy nie”

| # | Punkt | Rola |
|---|---|---|
| 1 | Problem biznesowy – jedno zdanie, bez słowa „AI” | |
| 2 | Baseline dziś: koszt, czas, jakość – z liczbami | |
| 3 | Gotowość organizacji: dane, integracje, właściciel procesu | R3 + R4 |
| 4 | Rozbicie procesu: krok × kanał → reguły / ML / LLM / człowiek | R2 |
| 5 | Czy to projekt AI? Tak / częściowo – w jakim % / nie | |
| 6 | Build / buy / API / self-hosting – koszt, czas, kontrola | R3 |
| 7 | Funkcja AI dostawcy – 5 pytań i kogo zapytać | R4 |
| 8 | Czego nie wiemy – trzy najważniejsze rzeczy | |
| 9 | Hipoteza v1 | R1 |
| 10 | Kryterium stop: jeśli do … nie osiągniemy … to … – decyduje … | R1 |

> **Podstawa:** wszystko na podstawie waszej karty grupy i karty architektury.

<details><summary>Notatki prelegenta</summary>

Ten slajd zostaje na ekranie przez cały warsztat. Wydrukowana karta (handout H4) jest w teczce każdej grupy. Punkt 3 (gotowość organizacji) jest nowy po review zespołu prowadzących.

</details>

### Praca własna przed kolejnym zjazdem

Następne zajęcia: niedz. 6 grudnia 2026 · w listopadzie pracujecie z Markiem.

| Teczka | Karta architektury v1 |
|---|---|
| **Karta decyzji i hipoteza v1** – w czystej wersji + pierwsze wpisy w dzienniku decyzji. | **Poprawiona v0** – zgodnie z decyzją build / buy / API – wspólna z przedmiotem 08. |

| Indywidualnie | Lektura |
|---|---|
| **Projekt z własnej organizacji** – przez sześć sygnałów dobrego problemu: 5–10 zdań. | **Case na Zjazd 2** – Amazon i narzędzie rekrutacyjne. |

<details><summary>Notatki prelegenta</summary>

Ostatnie 3 minuty. Między Zjazdem 1 a 2 są cztery tygodnie – w listopadzie grupy mają zajęcia u Marka. Karta architektury v1 będzie podstawą jego zajęć o granicach zaufania. Przypomnij o decyzji, czy grupa pracuje na case’ie z kursu, czy na własnym.

</details>

---

## Połączmy się

Pytanie między zjazdami, projekt z własnej firmy albo po prostu chęć pozostania w kontakcie po kursie – piszcie śmiało.

- **E-mail:** michal.denka@pjwstk.edu.pl
- **LinkedIn:** linkedin.com/in/mdenka

<details><summary>Notatki prelegenta</summary>

Zostaw ten slajd na ekranie na pytania końcowe i wyjście z sali. „Jestem na LinkedInie – zaproście mnie, odpiszę. Sprawy kursu: mail uczelniany.” Oba adresy są klikalne w PDF i w trybie prezentacji.

</details>

## Powiązania

- Przedmiot: [README](../README.md)
- [EVAL05 · zjazd 1: hipoteza wartości](../../05-ASAI-EVAL05-ewaluacja-koszty/zjazd-01_2026-11-07/ASAI-EVAL05%20Zjazd%201.md) – hipoteza wartości (EVAL05)
- [INT03 · wykład 2: interesariusze i dług](../../03-ASAI-INT03-integracja-enterprise/zjazd-02_2026-11-21/wyklad-2.md) – kiedy powiedzieć „nie”
- [OPS07 · wykład 2: wybór modelu](../../07-ASAI-OPS07-llmops-monitoring/zjazd-02_2026-11-21/konspekt-wybor-modelu-llm.md) – build, buy, API a wybór modelu
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#78 AI inventory i kill criterion](https://github.com/lukaszFD/cyber-sentinel/issues/78) – kryterium stop jako kill criterion
