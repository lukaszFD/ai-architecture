# Baza wiedzy Wielbłądex – podział na chunki i wersjonowanie

Przedmiot: ASAI-GENAI02 · zjazd 4 (20.12.2026) · praca domowa 4
Część 2 z 2. Część 1: [lista dokumentów](lista-dokumentow.md). Przykład metadanych: [metadane-chunkow-przyklad.yaml](metadane-chunkow-przyklad.yaml).

## 1. Zasady podziału (chunking)

### Zasada ogólna: dziel według struktury dokumentu, nie według liczby znaków

Dokumenty Wielbłądex mają naturalne jednostki: pytanie w FAQ, paragraf umowy, dzień programu. Podział „co 500 tokenów” przeciąłby odpowiedź w FAQ albo połączył koniec § 7 z początkiem § 8. Wtedy asystent zacytuje warunek z jednego paragrafu ze skutkiem z innego.

Reguły dla wszystkich dokumentów:

1. **Jedna jednostka znaczeniowa = jeden chunk** (pytanie z odpowiedzią, paragraf, dzień, kraj × temat).
2. **Rozmiar docelowy 150–500 tokenów.** Jednostkę dłuższą niż ok. 800 tokenów dzielę na ustępy lub akapity. Bardzo krótkie (np. dzień programu, 60 słów) łączę z sąsiednimi, jeśli dotyczą tego samego.
3. **Nagłówek kontekstowy w każdym chunku.** Przed treścią dopisuję ścieżkę: dokument › sekcja › podsekcja oraz wersję. Bez niego chunk „Dzień 3 – Mapungubwe…” nie mówi, z której wycieczki pochodzi. Nagłówek jest częścią tekstu, który trafia do embeddingu i do wyszukiwania pełnotekstowego.
4. **Overlap tylko dla ciągłej prozy** (10–15%), np. opis trasy. W FAQ, umowie i tabelach overlap jest zbędny, bo jednostki są zamknięte, a powtórzenia psują ranking.
5. **Tabele nie są dzielone w poprzek wierszy.** Mała tabela (do ok. 15 wierszy) to jeden chunk z nagłówkiem kolumn. Duże tabele (cennik) trafiają do bazy danych i narzędzia, a nie do RAG.
6. **Czyszczenie przed podziałem:** usuwam sekcje redakcyjne („Uwagi do materiału”), spisy treści, stopki, linki-kotwice i duplikaty (ten sam plik w `.md` i `.pdf` – ładuję tylko jedno źródło).
7. **Wyszukiwanie hybrydowe:** embeddingi + BM25. Pytania klientów zawierają nazwy i liczby („§ 8”, „Devil’s Pool”, „KAZA”), które wyszukiwanie wektorowe znajduje gorzej niż pełnotekstowe.

### Podział według typu dokumentu

| Typ dokumentu | Jednostka chunku | Rozmiar | Nagłówek kontekstowy (przykład) | Uwagi |
|---|---|---|---|---|
| **Program wycieczki** (A1) | 1 chunk „przegląd trasy” (opis, region, termin, kondycja) + 1 chunk na **2–3 kolejne dni** planu + 1 chunk „dłuższe warianty” + 1 chunk na każdą pozycję „warto wiedzieć” | 200–400 | `Program › Rowerem przez Afrykę (v2027.1) › Plan dzień po dniu › Dni 3–5` | Wzorzec **parent–child**: wyszukujemy małe chunki dni, ale do modelu można dołączyć przegląd trasy (rodzica), żeby nie pomylić wycieczek. Tabela cen z programu – pominięta, ceny daje narzędzie. |
| **Karta wycieczki** (A2) | cały dokument = 1 chunk | 150–250 | `Karta wycieczki › Afryka w obiektywie (v2027.1)` | Krótkie fakty w formie listy; dobrze odpowiada na pytania porównawcze. |
| **FAQ** (D1) | **1 pytanie z odpowiedzią = 1 chunk** | 80–400 | `FAQ (v2027.2) › 6. Odwołanie lub przesunięcie › 34. Czy organizator może przesunąć termin?` | Nigdy nie oddzielać pytania od odpowiedzi. Treść pytania dodatkowo jako pole `pytanie` do dopasowania pytanie–pytanie. 47 pytań = 47 chunków. |
| **Wzór umowy** (C1) i **załączniki** (C2–C4) | **1 paragraf = 1 chunk**; paragraf dłuższy niż ok. 800 tokenów dzielę na ustępy, a numer i tytuł paragrafu powtarzam w każdej części | 150–600 | `Umowa – wzór v2 (obowiązuje od 2026-10-01) › § 8 Przesunięcie terminu imprezy › ust. 1–3` | Odwołania („zgodnie z § 7 ust. 4”) zapisuję w metadanych `odwolania`, żeby retriever mógł dociągnąć wskazany paragraf. Tabela opłat za odstąpienie (Załącznik 2) jest jednym chunkiem. |
| **Wyciąg zasad / regulamin / procedury** (C6, C7, F1, F2, F4) | 1 sekcja (`##`) = 1 chunk | 150–400 | `Procedura › Zmiana terminu (v3) › Powiadomienie klienta` | Kroki procedury nie są dzielone – kolejność kroków musi zostać razem. |
| **Wizy, zdrowie** (E1, E2) | **1 kraj × 1 temat = 1 chunk** | 150–350 | `Wizy › Zambia (sprawdzono 2026-12-15, źródło: gov.pl)` | Data sprawdzenia i źródło w nagłówku, żeby model mógł je zacytować. Krótki termin ważności (`przeglad_do`). |
| **OWU ubezpieczenia** (E3) | 1 artykuł OWU = 1 chunk | 200–600 | `OWU KL/NNW (wersja ubezpieczyciela 2027) › Art. 9 Wyłączenia` | Wyłączenia odpowiedzialności zawsze jako osobne chunki – to o nie klienci pytają. |
| **Listy do spakowania, przewodniki po krajach** (E5, E6) | 1 kategoria (np. „sprzęt foto”, „waluta i płatności”) = 1 chunk | 100–300 | `Przewodnik › Kenia › Waluta i płatności` | |
| **Zasady rabatów** (B1) | 1 reguła lub poziom = 1 chunk + 1 chunk z przykładem liczbowym | 100–300 | `Rabaty 2027 › Łączenie z rabatem lojalnościowym (limit 20%)` | Przykład liczbowy tylko jako ilustracja; wycenę robi narzędzie. |
| **Cennik** (B3) | nie dzielimy | – | – | Wiersze cennika → tabela SQL → narzędzie MCP `wycena`. W RAG tylko chunk „jak czytać cennik i co wiąże”. |

### Przykład podziału programu wycieczki

```mermaid
flowchart TB
  DOC["Program: Rowerem przez Afrykę<br/>doc_id: program-rowerem · wersja 2027.1"]
  DOC --> P["chunk 0 – przegląd trasy (rodzic)<br/>region, 14 dni, kondycja średnia, maj–październik"]
  DOC --> D1["chunk 1 – dni 1–3"]
  DOC --> D2["chunk 2 – dni 4–6"]
  DOC --> D3["… chunk 5 – dni 13–14"]
  DOC --> W["chunk 6 – dłuższe warianty 21 / 28 dni"]
  DOC --> X["chunk 7…n – „warto wiedzieć”<br/>po jednym na temat"]
  DOC -. pominięte .-> C["tabela cen → narzędzie wycena"]
  D2 -. parent_id .-> P
```

Pytanie „czy w Botswanie jedziemy rowerem wśród słoni?” trafia w chunk „dni 4–6” (Mashatu). Do kontekstu modelu dochodzi też przegląd trasy, więc odpowiedź podaje nazwę wycieczki i poziom kondycji.

## 2. Metadane chunku

Każdy chunk ma ten sam zestaw metadanych. Służą do filtrowania (dostęp, wersja, trasa), do cytowania źródła w odpowiedzi i do audytu.

| Pole | Przykład | Do czego |
|---|---|---|
| `doc_id` | `umowa-wzor` | stały identyfikator dokumentu (nie zmienia się między wersjami) |
| `wersja` | `2` | numer wersji dokumentu |
| `chunk_id` | `umowa-wzor@2#par-08` | identyfikator chunku, stabilny między wersjami, jeśli jednostka się nie zmieniła |
| `parent_id` | `program-rowerem@2027.1#przeglad` | wzorzec parent–child |
| `typ` | `umowa`, `faq`, `program`, `wizy`… | filtr i reguły autorytetu |
| `sciezka` | `Umowa › § 8 › ust. 1–3` | nagłówek kontekstowy i cytowanie |
| `trasa`, `kraj` | `rowerem-przez-afryke`, `ZM` | filtr, gdy pytanie dotyczy jednej wycieczki |
| `dostep` | `klient` / `pracownik` | **filtr uprawnień w zapytaniu do bazy** |
| `status` | `aktywny`, `archiwalny`, `projekt` | domyślnie wyszukujemy tylko `aktywny` |
| `obowiazuje_od`, `obowiazuje_do` | `2026-10-01`, `null` | wybór wersji obowiązującej w danym dniu |
| `autorytet` | `1` | rozstrzyganie sprzeczności |
| `zrodlo`, `hash_tresci` | `docs/wielbladex_umowa_wzor.docx`, `sha256:…` | skąd chunk pochodzi; czy treść się zmieniła |
| `wlasciciel` | `dzial-prawny` | kto zatwierdza zmiany i odpowiada za treść |
| `przeglad_do` | `2027-01-15` | data, po której treść trzeba sprawdzić (wizy, zdrowie) |
| `odwolania` | `["umowa-wzor#par-07-ust-4"]` | dociąganie paragrafów, na które wskazuje tekst |
| `index_version` | `idx-2026-12-emb-v1` | wersja modelu embeddingów i parametrów podziału |

## 3. Wersjonowanie

### Zasady

1. **Źródłem prawdy nie jest baza wektorowa.** Dokumenty żyją w repozytorium (git) albo w systemie dokumentów (np. SharePoint) z historią i zatwierdzaniem zmian. Indeks wektorowy jest pochodną, którą da się w każdej chwili odbudować.
2. **Stały `doc_id` + numer wersji + daty obowiązywania.** Nowa wersja nie nadpisuje starej. Stara dostaje `status: archiwalny` i `obowiazuje_do`.
3. **Cykl życia:** `projekt` → `zatwierdzony` (przez właściciela) → `aktywny` → `archiwalny` → `usunięty` (po okresie retencji). Asystent widzi tylko `aktywny`, chyba że pytanie dotyczy konkretnej umowy klienta.
4. **Przyrostowa aktualizacja przez hash.** Przy nowej wersji dzielę dokument, liczę hash każdego chunku i przeliczam embeddingi tylko dla chunków zmienionych. Chunki bez zmian dostają nową wersję w metadanych bez ponownego embeddingu.
5. **Usunięcie działa od razu.** Wycofany dokument (np. zła informacja o wizach) dostaje `status: wycofany` i znika z wyszukiwania tego samego dnia. Nie czekam na pełną przebudowę indeksu.
6. **Wersja indeksu osobno od wersji dokumentów.** Zmiana modelu embeddingów albo parametrów podziału = nowy indeks budowany obok starego. Po testach przełączam alias (blue/green), a stary indeks zostaje do wycofania zmiany.
7. **Każda odpowiedź zapisuje, z czego powstała:** `chunk_id` z wersją (np. `faq@2027.2#q34`) i `index_version`. Pozwala to odtworzyć odpowiedź przy reklamacji („asystent powiedział mi, że…”).

### Wersja obowiązująca klienta, a nie najnowsza

Najważniejszy przypadek w Wielbłądex: **prawa klienta wynikają z umowy, którą podpisał, a nie z aktualnego wzoru.**

W danych testowych z pracy domowej 2 są dwie wersje umowy. Umowa Pana Kowalczyka (v1) nie ma § 8 o przesunięciu terminu, a umowa Pani Wielbłądek (v2) go ma. Jeśli asystent odpowie na podstawie najnowszego wzoru, obieca Panu Kowalczykowi przesunięcie terminu, którego jego umowa nie przewiduje.

Rozwiązanie:

- rezerwacja w systemie (narzędzie G3) zwraca `wersja_wzoru_umowy` i `data_zawarcia`,
- przy pytaniu o prawa z umowy asystent filtruje chunki umowy po tej wersji: `doc_id = umowa-wzor AND wersja = <wersja klienta>`,
- tak samo cennik: wiąże cena z umowy, a rabaty według zasad „obowiązujących w dniu zawarcia umowy” (§ 5 umowy), więc filtruję zasady rabatów po `obowiazuje_od <= data_zawarcia < obowiazuje_do`.

```mermaid
flowchart LR
  Q["Klient: czy mogą mi przesunąć wyjazd?"] --> T["narzędzie: rezerwacja klienta<br/>(po weryfikacji tożsamości)"]
  T -->|"wersja_wzoru_umowy = 1<br/>data_zawarcia = 2026-09-12"| F["filtr w bazie:<br/>doc_id = umowa-wzor, wersja = 1"]
  F --> R["chunki umowy v1<br/>(brak § 8)"]
  R --> A["Odpowiedź: Pana umowa nie przewiduje przesunięcia;<br/>przekazuję sprawę opiekunowi"]
```

### Sprzeczne dokumenty

Te same informacje są dziś w kilku dokumentach, które się różnią. Przykłady z materiałów kursu:

| Sprzeczność | Gdzie | Co wygrywa |
|---|---|---|
| Liczba tras: 4 w ulotce, 6 w programach i FAQ | ulotka vs `wielbladex_plany_wycieczek.md`, FAQ | program (autorytet 3) wygrywa z ulotką (6) |
| Wielkość grupy: „do 10 osób” w ulotce, „do 8 osób w 2 autach” na fotosafari | ulotka vs program „Afryka w obiektywie” i FAQ 2 | reguła szczegółowa dla trasy wygrywa z ogólną |
| Rabaty opisane w trzech miejscach | cennik (karta „Rabaty”), FAQ 12–13, programy („Pakiety i rabaty”) | jedno źródło: dokument B1; pozostałe linkują, a nie powtarzają |
| Zasady przesunięcia terminu | umowa § 8 vs `REGULAMIN.md` vs FAQ 34–35 | umowa klienta (autorytet 1); `REGULAMIN.md` sam mówi, że pierwszeństwo ma umowa |

**Hierarchia źródeł (autorytet):**

1. Umowa klienta i jej załączniki, OWU ubezpieczyciela
2. Regulaminy, zasady rabatów i płatności, procedury, wizy i zdrowie (ze źródłem urzędowym)
3. Programy i karty wycieczek
4. FAQ, listy do spakowania, przewodniki
5. (rezerwa)
6. Materiały marketingowe

Reguły w odpowiedzi asystenta:

- przy sprzecznych chunkach odpowiada na podstawie wyższego autorytetu, a przy równym – nowszej wersji obowiązującej,
- jeśli sprzeczność dotyczy pieniędzy lub praw klienta, nie rozstrzyga sam: podaje zapis z umowy i przekazuje sprawę opiekunowi,
- wykrytą sprzeczność zapisuje w logu, żeby właściciel dokumentu ją usunął. Sprzeczność to błąd w bazie wiedzy, a nie stały stan.

### Cykl przeglądów

| Dokumenty | Przegląd | Wyzwalacz poza kalendarzem |
|---|---|---|
| Wizy, zdrowie (E1, E2) | co miesiąc | zmiana przepisów, ostrzeżenie MSZ, epidemia |
| FAQ (D1) | co kwartał | pytania bez odpowiedzi w logach asystenta |
| Programy, karty, pakiety (A1, A2, A4) | przed sezonem | zmiana trasy lub partnera lokalnego |
| Cennik i rabaty (B1–B3) | raz w roku | nowy cennik na kolejny rok |
| Umowa i załączniki (C1–C5) | raz w roku | zmiana ustawy o imprezach turystycznych |

### Kontrola jakości po każdej zmianie

Po załadowaniu nowej wersji uruchamiam zestaw testów z pracy domowej 2 i 3 (pytania o sprzeczne i nieaktualne dane, brak danych, dane innych klientów). Nowy indeks wchodzi na produkcję tylko wtedy, gdy nie pogorszył wyników. Dodatkowo sprawdzam jakość wyszukiwania (precision@k, recall@k) na kilkunastu pytaniach z oznaczonymi właściwymi chunkami. Przy bazie wiedzy ta metryka z wykładu 1 wreszcie ma sens.
