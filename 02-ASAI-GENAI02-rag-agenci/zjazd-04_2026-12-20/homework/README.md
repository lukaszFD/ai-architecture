# Praca domowa 4: przygotuj dokumenty do bazy wiedzy

Przedmiot: ASAI-GENAI02 – Architektura aplikacji GenAI · zjazd 4 (20.12.2026) · prowadzący: Dariusz Bielawski
Klient: Wielbłądex, biuro podróży (wyprawy po Afryce i usługa Travel Concierge)
Źródło zadania: [`../z_04_MCP.md`](../z_04_MCP.md#praca-domowa-4-przygotuj-dokumenty-do-bazy-wiedzy) (slajd 32 prezentacji z_04_MCP.pptx). Omówienie na laboratorium na kolejnym zjeździe.

Link do repozytorium: https://github.com/lukaszFD/ai-architecture/tree/main/02-ASAI-GENAI02-rag-agenci/zjazd-04_2026-12-20/homework

## Zadanie

Zaproponować rodzaje i zestaw dokumentów do firmowej bazy wiedzy Wielbłądex, wskazać, jak podzielić je na porcje (chunks) przed załadowaniem do bazy, i jak wersjonować dokumenty w bazie.

## Do oddania

| Plik | Co zawiera |
|---|---|
| [lista-dokumentow.md](lista-dokumentow.md) | Lista dokumentów w 8 grupach (A–H) ze stanem, poziomem dostępu, autorytetem i częstotliwością aktualizacji; podział na bazę wiedzy, narzędzia MCP i dane poza modelem; kolejność wdrożenia. |
| [podzial-i-wersjonowanie.md](podzial-i-wersjonowanie.md) | Zasady podziału na chunki dla każdego typu dokumentu, schemat metadanych, wersjonowanie (daty obowiązywania, hash, blue/green indeksu), hierarchia źródeł przy sprzecznych dokumentach. |
| [metadane-chunkow-przyklad.yaml](metadane-chunkow-przyklad.yaml) | Przykładowe chunki z metadanymi dla FAQ, dwóch wersji umowy, programu wycieczki, wiz i procedury wewnętrznej oraz narzędzia poza indeksem. |

## Kluczowe tezy

- **Nie wszystko do bazy wektorowej.** Ceny, wolne miejsca i rezerwacje klientów zmieniają się codziennie albo są danymi osobowymi. Asystent pobiera je narzędziem MCP tylko do odczytu (jak serwer zamówień z laboratorium 03), a nie z chunków.
- **Dzielimy według struktury dokumentu:** pytanie z odpowiedzią w FAQ, paragraf umowy, 2–3 dni programu, kraj × temat dla wiz. Każdy chunk ma nagłówek kontekstowy (dokument › sekcja › wersja).
- **Wersja obowiązująca klienta, a nie najnowsza.** Prawa klienta wynikają z wersji umowy, którą podpisał. Stare wersje zostają w bazie jako archiwalne, a filtr wersji pochodzi z rezerwacji klienta.
- **Baza wektorowa to pochodna.** Źródłem prawdy jest repozytorium dokumentów; indeks da się odbudować, a każda odpowiedź zapisuje `chunk_id@wersja`.

## Wnioski i uwagi z przygotowania

- **Materiały klienta są ze sobą sprzeczne:** ulotka ma 4 trasy, programy i FAQ – 6; ulotka mówi „do 10 osób”, a fotosafari ma do 8; rabaty opisano w trzech miejscach. Dlatego proponuję hierarchię źródeł i jedno źródło dla każdej informacji.
- **Brakuje dokumentów, na które wskazuje umowa:** Załączniki nr 2 (tabela opłat za odstąpienie), 3 (RODO) i 4 (formularz informacyjny). Bez Załącznika nr 2 asystent nie odpowie na pytanie o koszt rezygnacji.
- **Brakuje wiedzy, którą obiecuje ulotka:** wizy, szczepienia, ubezpieczenie. Dziś asystent musiałby odpowiadać z wiedzy modelu, która może być nieaktualna.
- **`wielbladex_plany_wycieczek.md` kończy się sekcją „Uwagi do materiału”** (notatki autora). Bez czyszczenia trafiłaby do odpowiedzi dla klienta. Ten sam plik jest też w `.pdf` – ładuję tylko jedno źródło.
- **Treść zadania na slajdzie 32 ma literówki** („podzileić”, „wwrsjonować”, „porocje”), a tytuł slajdu ma numer sekcji „07”. Wykład dotyczył MCP, a temat bazy wiedzy z planu zajęć (20.12) wrócił w pracy domowej – dlatego łączę oba: baza wiedzy do RAG, dane zmienne przez MCP.

## Odniesienie do praktyki w banku

- **Klasyfikacja i właściciel dokumentu** (`dostep`, `wlasciciel`) to odpowiednik klasyfikacji informacji i data ownership. Bez właściciela nikt nie zatwierdza zmian ani nie usuwa sprzeczności.
- **Filtr uprawnień w zapytaniu, nie w prompcie** – to ACL-aware retrieval: model nie dostaje chunków, do których użytkownik nie ma prawa. To ta sama zasada co autoryzacja na poziomie rekordu w IAM.
- **Wersja obowiązująca w dniu zawarcia umowy** – w banku regulamin i tabela opłat obowiązujące w dniu podpisania umowy decydują o prawach klienta. Archiwum wersji to wymóg dowodowy przy reklamacji.
- **`chunk_id@wersja` w logu odpowiedzi** – ślad audytowy pozwalający odtworzyć, na jakiej podstawie asystent udzielił informacji.

## Pytania otwarte

- Kto w Wielbłądexie jest właścicielem bazy wiedzy jako całości, a kto poszczególnych dokumentów? Czy biuro ma kogoś, kto co miesiąc sprawdzi wizy i szczepienia?
- Czy wiedzę o trasach (kraje, parki, przejścia graniczne) warto zapisać jako graf wiedzy (temat 20.12 w planie zajęć), a nie tylko jako chunki tekstu? Pytania typu „które trasy przechodzą przez Zambię i wymagają KAZA UNIVISA?” graf obsłużyłby lepiej.
- Jak długo przechowywać archiwalne wersje umowy: do końca imprezy, do upływu terminu reklamacji czy do przedawnienia roszczeń?

## Powiązania

- Przedmiot: [README](../../README.md)
- [GENAI02 · wykład 4: MCP](../z_04_MCP.md) – źródło zadania; least context i narzędzia tylko do odczytu
- [GENAI02 · laboratorium 03: MCP w praktyce](../lab_03_scenariusz.md) – serwer zamówień jako wzór narzędzia dla danych zmiennych
- [GENAI02 · praca domowa 2 (testy asystenta)](../../zjazd-02_2026-11-21/homework/scenariusze-testowe.md) – testy na sprzeczne i nieaktualne dane, umowy v1 i v2
- [GENAI02 · praca domowa 3 (model oceny)](../../zjazd-03_2026-12-06/homework/propozycja-modelu-oceny.md) – testy regresji po każdej zmianie bazy wiedzy
- [Słownik pojęć](../../../glossary.md) – chunking, parent–child, ACL-aware retrieval, daty obowiązywania
- Cyber Sentinel: [analiza powiązań](../../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md);
  issue [#41 Sentinel Engram](https://github.com/lukaszFD/cyber-sentinel/issues/41) – wiedza historyczna podawana agentowi przez MCP, a nie kopiowana do kontekstu;
  issue [#141 snapshot i rollback ustawień AI](https://github.com/lukaszFD/cyber-sentinel/issues/141) – ta sama zasada co blue/green indeksu: nowa wersja obok starej i możliwość powrotu
