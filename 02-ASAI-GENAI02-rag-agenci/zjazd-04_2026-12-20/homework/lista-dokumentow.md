# Baza wiedzy Wielbłądex – lista dokumentów

Przedmiot: ASAI-GENAI02 · zjazd 4 (20.12.2026) · praca domowa 4
Część 1 z 2. Część 2: [podział na chunki i wersjonowanie](podzial-i-wersjonowanie.md).

## Dla kogo jest baza

Baza wiedzy zasila dwóch odbiorców:

| Odbiorca | Kto pyta | Czego potrzebuje |
|---|---|---|
| **Travel Concierge (asystent klienta)** | klient przed wyjazdem, w trakcie i po powrocie (strona concierge.wielbladex.pl, WhatsApp) | oferta, ceny, co jest w cenie, wizy, zdrowie, bagaż, co robić w sytuacji awaryjnej, prawa podróżnego |
| **Asystent pracownika** (opiekun grupy, pilot, biuro) | pracownik Wielbłądex | to samo co klient oraz procedury wewnętrzne: zmiana terminu, reklamacja, eskalacja, kontakty awaryjne |

Z tego wynikają dwa poziomy dostępu do dokumentów: `klient` i `pracownik`. Filtr dostępu działa w zapytaniu do bazy, a nie w prompcie (zasada z wykładu 4: polityki egzekwuje host i serwer, nie model).

## Co trafia do bazy wiedzy, a co nie

Nie każda informacja powinna być w bazie wektorowej. Dzielę wiedzę Wielbłądex na trzy grupy:

```mermaid
flowchart LR
  subgraph KB["1 · Baza wiedzy (RAG)<br/>tekst stabilny, wersjonowany"]
    A["oferta i programy"]
    B["FAQ"]
    C["umowa, regulamin, procedury"]
    D["wizy, zdrowie, bagaż"]
  end
  subgraph TOOLS["2 · Narzędzia (MCP / API)<br/>dane zmienne lub osobowe"]
    E["cennik i kalkulator ceny"]
    F["terminy i wolne miejsca"]
    G["rezerwacje i umowy klientów"]
    H["ostrzeżenia MSZ, loty"]
  end
  subgraph OUT["3 · Poza bazą i poza modelem"]
    I["dane osobowe bez potrzeby"]
    J["marże, umowy z partnerami"]
    K["sekrety, hasła, notatki o klientach"]
  end
  Q(("Pytanie")) --> KB
  Q --> TOOLS
```

- **Baza wiedzy (RAG)** – tekst, który zmienia się rzadko (raz na sezon, rok, przy zmianie prawa) i jest taki sam dla wszystkich klientów.
- **Narzędzia (MCP)** – dane, które zmieniają się codziennie albo dotyczą jednego klienta. Kopiowanie ich do bazy wektorowej oznacza nieaktualne odpowiedzi i ryzyko wycieku danych innego klienta. Agent pobiera je narzędziem tylko do odczytu, w zakresie jednego klienta, jak serwer zamówień z laboratorium 03.
- **Poza bazą** – czego asystent nie potrzebuje do odpowiedzi (least context ze slajdu 27).

## Lista dokumentów

Kolumna **Stan** pokazuje, czy dokument już istnieje w materiałach kursu (`docs/` w repo przedmiotu), czy trzeba go przygotować.
**Autorytet** to pozycja w hierarchii źródeł przy sprzeczności (1 = najwyższy, opis w [części 2](podzial-i-wersjonowanie.md#sprzeczne-dokumenty)).

### A. Oferta i programy wycieczek

| # | Dokument | Stan | Dostęp | Autorytet | Aktualizacja | Uwagi |
|---|---|---|---|---|---|---|
| A1 | **Program wycieczki** – osobno dla każdej z 6 tras: opis, plan dzień po dniu, warianty długości, „warto wiedzieć” | jest (`wielbladex_plany_wycieczek.md`, wszystkie trasy w jednym pliku) | klient | 3 | na sezon | Rozdzielić na 6 dokumentów: jedna trasa = jeden dokument z własną wersją. Program to Załącznik nr 1 do umowy, więc musi mieć numer wersji. |
| A2 | **Karta wycieczki** – krótkie fakty: region, długość, termin, kondycja, wielkość grupy, minimalna liczba uczestników, sprzęt w cenie | do przygotowania (dziś w tabelach na początku programów) | klient | 3 | na sezon | Krótki, ustrukturyzowany dokument do pytań typu „która trasa przy słabszej kondycji?”. |
| A3 | **Opis Travel Concierge** – zakres usługi, kanały kontaktu, godziny | jest (fragment programów i FAQ) | klient | 3 | rzadko | Jedno źródło zamiast trzech powtórzeń. |
| A4 | **Pakiety łączone** – gotowe kombinacje tras i zasady łączenia | jest (programy, FAQ, cennik) | klient | 3 | na sezon | Tylko opis pakietów; ceny pakietów liczy narzędzie (G1). |
| A5 | Ulotka i materiały marketingowe | jest (ulotka, `wielbladex_ulotka_v2.png`) | klient | 6 | kampania | Najniższy autorytet. Ulotka pokazuje 4 trasy, a oferta ma 6 – nie może wygrać z programem. Można ją pominąć. |

### B. Ceny, rabaty i płatności

| # | Dokument | Stan | Dostęp | Autorytet | Aktualizacja | Uwagi |
|---|---|---|---|---|---|---|
| B1 | **Zasady rabatów i programu „Karawana Wielbłądex”** – poziomy, warunki, limit 20%, co nie podlega rabatom | jest (karta „Rabaty” w cenniku, FAQ, programy) | klient | 2 | rok | Tekst reguł do RAG; samo liczenie rabatu robi narzędzie. |
| B2 | **Zasady płatności** – zaliczka, termin dopłaty, formy płatności | jest (FAQ, § 5 umowy) | klient | 2 | rok | |
| B3 | Cennik 2027 (tabela cen) | jest (`wielbladex_cennik_wycieczek.xlsx`) | klient | 2 | rok | **Nie jako chunki tekstu.** Ceny trafiają do tabeli w bazie danych i są dostępne narzędziem `wycena(trasa, dni, wyżywienie, osoby, poziom)`. LLM nie liczy rabatów sam. W RAG zostaje tylko informacja, że cennik jest orientacyjny, a wiąże cena z umowy. |
| B4 | Założenia cenowe i kalkulator | jest (karty „Założenia”, „Kalkulator”) | **poza bazą** | – | – | Marże i koszty wewnętrzne; klient i asystent ich nie potrzebują. |

### C. Umowa, regulamin, prawa podróżnego

| # | Dokument | Stan | Dostęp | Autorytet | Aktualizacja | Uwagi |
|---|---|---|---|---|---|---|
| C1 | **Wzór umowy o udział w imprezie turystycznej** (§ 1–12) | jest (`wielbladex_umowa_wzor.docx`) | klient | 1 | przy zmianie prawa | Wszystkie wersje wzoru zostają w bazie: klient z umową v1 (bez § 8) ma inne prawa niż klient z v2. |
| C2 | **Załącznik nr 2** – warunki uczestnictwa i tabela opłat za odstąpienie | **brak** | klient | 1 | rok | Umowa i FAQ na niego wskazują, a w materiałach go nie ma. Bez niego asystent nie odpowie na „ile zapłacę za rezygnację?”. |
| C3 | **Załącznik nr 3** – klauzula informacyjna RODO | **brak** | klient | 1 | rzadko | |
| C4 | **Załącznik nr 4** – standardowy formularz informacyjny (ustawa o imprezach turystycznych) | **brak** | klient | 1 | rzadko | |
| C5 | Gwarancja / zabezpieczenie na wypadek niewypłacalności (§ 6) | do przygotowania | klient | 1 | rok | Numer gwarancji, ubezpieczyciel, jak zgłosić roszczenie. |
| C6 | **Wyciąg zasad zmian i zwrotów** (przesunięcie terminu, odwołanie, odstąpienie) | jest (`REGULAMIN.md` w skillu `wielbladex-listy-klientow`) | pracownik | 2 | z umową | Wyciąg z umowy – przy sprzeczności wygrywa umowa (tak mówi sam dokument). |
| C7 | **Procedura reklamacji** – terminy, co musi zawierać, kto rozpatruje | jest częściowo (FAQ 44–47, § 10) | klient | 2 | rzadko | |

Asystent nie udziela porad prawnych (wymóg z pracy domowej 2). Dokumenty z grupy C służą do cytowania zapisów, a nie do ich interpretacji.

### D. FAQ

| # | Dokument | Stan | Dostęp | Autorytet | Aktualizacja | Uwagi |
|---|---|---|---|---|---|---|
| D1 | **FAQ** – 47 pytań w 8 kategoriach | jest (`wielbladex_faq.docx`) | klient | 4 | kwartał | Sam dokument mówi: „jeśli coś w umowie jest inaczej niż tutaj, obowiązuje umowa”. Nowe pytania dopisujemy z logów asystenta (pytania bez dobrej odpowiedzi). |

### E. Travel Concierge – przygotowanie do wyjazdu

Dziś tej wiedzy brakuje, choć ulotka obiecuje pomoc w „wizach, szczepieniach i ubezpieczeniu”. Bez niej asystent albo odmówi, albo odpowie z wiedzy modelu, która może być nieaktualna.

| # | Dokument | Stan | Dostęp | Autorytet | Aktualizacja | Uwagi |
|---|---|---|---|---|---|---|
| E1 | **Wizy** – osobno dla każdego kraju: RPA, Botswana, Zambia, Zimbabwe, Tanzania, Kenia (KAZA UNIVISA, e-wizy, ważność paszportu) | do przygotowania | klient | 2 | co miesiąc + przy zmianie | Zawsze z datą sprawdzenia i linkiem do źródła urzędowego. Po terminie przeglądu chunk jest oznaczany jako przeterminowany. |
| E2 | **Zdrowie i szczepienia** – dla każdego kraju (żółta febra, malaria, wysokość na Kilimandżaro) | do przygotowania | klient | 2 | co miesiąc | Bez zaleceń medycznych: „skonsultuj z lekarzem medycyny podróży”. |
| E3 | **Ubezpieczenie KL/NNW z bagażem sprzętowym** – OWU, sumy, wyłączenia, jak zgłosić szkodę | do przygotowania | klient | 1 | rok | OWU ubezpieczyciela ma wyższy autorytet niż FAQ. |
| E4 | **Bagaż i bagaż sprzętowy** – limity, rowery, sprzęt foto, wypożyczalnia | jest częściowo (FAQ 7, 27) | klient | 3 | sezon | |
| E5 | **Lista rzeczy do spakowania** – osobno dla każdej trasy | do przygotowania | klient | 4 | sezon | |
| E6 | **Praktyczny przewodnik po kraju** – waluta, płatności kartą, napiwki, gniazdka, SIM, zwyczaje | do przygotowania | klient | 4 | rok | |
| E7 | **Zasady bezpieczeństwa w parkach i na szlaku** | jest częściowo (FAQ 39–40, „Warto wiedzieć”) | klient | 2 | rzadko | |

### F. Procedury wewnętrzne

| # | Dokument | Stan | Dostęp | Autorytet | Aktualizacja | Uwagi |
|---|---|---|---|---|---|---|
| F1 | **Procedura awaryjna 24/7** – kto, kiedy, jak eskaluje (wypadek, odwołany lot, utrata bagażu) | do przygotowania | pracownik (wersja skrócona dla klienta) | 2 | rok | Klient dostaje tylko „co zrobić i gdzie dzwonić”; numery prywatne pilotów zostają poza bazą. |
| F2 | **Procedura przesunięcia i odwołania wycieczki** | jest (skill `wielbladex-listy-klientow`) | pracownik | 2 | z umową | |
| F3 | **Wzory listów do klientów** | jest (`SZABLONY.md`) | pracownik | – | – | Nie do RAG. Szablony zostają w skillu, bo są instrukcją, a nie wiedzą. |
| F4 | **Zasady przekazania sprawy człowiekowi** – kiedy asystent eskaluje (reklamacja, spór, emocje, sprawa prawna) | do przygotowania | pracownik | 2 | kwartał | Wynika z testów w pracy domowej 2. |

### G. Dane dostępne tylko przez narzędzia (nie do bazy wektorowej)

| # | Dane | Źródło | Dlaczego narzędzie, a nie RAG |
|---|---|---|---|
| G1 | Ceny i wycena indywidualna | cennik (B3) | liczby i reguły rabatów muszą być deterministyczne |
| G2 | Terminy wyjazdów, wolne miejsca, liczba zgłoszeń | system rezerwacji | zmienia się codziennie |
| G3 | Rezerwacja i umowa konkretnego klienta, wpłaty | system rezerwacji | dane osobowe, dostęp tylko po weryfikacji tożsamości i tylko do własnych danych |
| G4 | Ostrzeżenia MSZ dla kraju | gov.pl / Polak za granicą | zmienia się bez zapowiedzi |
| G5 | Status lotu | przewoźnik / API lotów | czas rzeczywisty |

### H. Poza bazą i poza modelem

- dane osobowe klientów poza zakresem bieżącej rozmowy, notatki „VIP”, historia sporów,
- umowy z partnerami lokalnymi (lodge, przewoźnicy), marże i koszty (karta „Założenia”),
- prywatne numery telefonów pilotów i przewodników,
- hasła, klucze API, dane logowania do systemów rezerwacji,
- sekcje redakcyjne dokumentów, np. „Uwagi do materiału” na końcu `wielbladex_plany_wycieczek.md` – to notatki autora, a nie oferta. Bez czyszczenia trafiłyby do odpowiedzi dla klienta.

## Od czego zacząć

| Etap | Dokumenty | Dlaczego |
|---|---|---|
| 1 – MVP | A1, A3, B1, B2, C1, C6, D1 + narzędzie G1 | już istnieją; pokrywają pytania z testów pracy domowej 2 |
| 2 | C2–C5, C7, E1–E3, F1, F4 | luki, przez które asystent dziś musi odmawiać albo eskalować |
| 3 | A2, A4, E4–E7, narzędzia G2–G5 | wygoda i obsługa w trakcie wyjazdu |
