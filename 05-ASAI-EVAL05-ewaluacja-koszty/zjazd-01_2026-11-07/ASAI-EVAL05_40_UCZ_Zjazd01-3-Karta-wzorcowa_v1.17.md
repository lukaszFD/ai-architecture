# AI System Assurance Card – karta wzorcowa 01 (system referencyjny)

**ASAI-EVAL05 · Ocena jakości, wiarygodności i wartości systemów AI** · WZÓR · SYSTEM REFERENCYJNY

> Konwersja pliku `ASAI-EVAL05_40_UCZ_Zjazd01-3-Karta-wzorcowa_v1.17.pdf` (3 strony) do Markdown. Zakreślone statusy odczytano z grafiki i zapisano jako **[Z]** założenie · **[CD]** częściowy dowód · **[D]** dowód.

Karta oceny grupy. **Co musi być prawdą, żeby ten system AI przynosił wartość i żeby można było na nim polegać?**

| Pole | Wartość |
|---|---|
| Numer grupy | nie dotyczy: system referencyjny |
| Data aktualizacji | – |
| System (jednym zdaniem) | Asystent AI nadający pilność i zespół zgłoszeniom szkód z formularza online. |
| Członkowie | nie dotyczy: system referencyjny |

**Jak wypełniać:** piszcie pod poleceniem, na liniach (co wpisać i przykład: Primer i karta wzorcowa na architekturaai.pl/przedmioty/05). Przy twierdzeniu, które wpływa na rekomendację, zakreślcie Z, CD albo D. Nie wymyślajcie liczb – brak danych to nie błąd: wpiszcie Z. Bez nazwy organizacji, nazwisk i danych poufnych. Dane syntetyczne oznaczcie.

Sekcje karty (zjazd → sekcja → pole kanwy) – jak w [szablonie karty](ASAI-EVAL05_21_UCZ_Karta-strony-Zjazd01_v12.25.md#sekcje-karty): A, B (zjazd 1) · C (2) · D, E (3) · F (4) · G (5) · H (6) · I (7) · J (8) · K, L (9).

---

## A. Kontekst i pytanie decyzyjne (zjazd 1)

### A1. Polecenie wdrożenia → kanwa 1 · [D]

„Wdrażamy AI w triażu zgłoszeń szkodowych, żeby szybciej obsługiwać klientów.” Dyrektor operacji szkód, plan na kolejny rok.

### A2. Hipoteza wartości (MINIMUM) → kanwa 3 · [Z]

Jeżeli asystent wstępnie przypisze pilność każdemu zgłoszeniu online, to dla klientów ze szkodami pilnymi poprawi się czas reakcji, mierzone medianą czasu do przypisania likwidatora (z ok. 26 h do poniżej 8 h), w horyzoncie 6 miesięcy, bez pogorszenia odsetka szkód pilnych uznanych za rutynowe.

### A3. Zamierzone przeznaczenie

- **Służy do:** wstępnej klasyfikacji pilności zgłoszenia i wskazania zespołu.
- **Nie służy do:**
  1. oceny zasadności roszczenia,
  2. wyceny szkody,
  3. wykrywania nadużyć i kontaktu z klientem.

### A4. Pytanie decyzyjne (MINIMUM) → nagłówek kanwy

„Na jakich warunkach uruchomić asystenta dla zgłoszeń online szkód majątkowych w I kwartale?”

| Adresat | Termin decyzji |
|---|---|
| komitet zmian operacji szkód | styczeń |

### A5. Proces dziś i po zmianie → kanwa 1

| Krok | Kto dziś | Po zmianie | Czas lub koszt | Status |
|---|---|---|---|---|
| 1. Klient wypełnia formularz | klient | klient | | |
| 2. Zgłoszenie w kolejce | automat | AI | | |
| 3. Nadanie pilności i zespołu | 14 osób 1. linii | AI + człowiek | ok. 6 min | [Z] |
| 4. Przekazanie do zespołu | pracownik | AI (rutynowe) | | |
| 5. Przypisanie likwidatora | likwidator | człowiek | mediana 26 h | [CD] |

| Pole | Treść | Status |
|---|---|---|
| Błędy i opóźnienia dziś | pilne czekają w kolejce ogólnej, pilność nadawana różnie | [Z] |
| Wolumen | ok. 1 200 tygodniowo, raport z jednego miesiąca (OA) | [CD] |
| Punkt eskalacji do człowieka | każda szkoda pilna i każda niska deklarowana pewność | |
| Jak człowiek poprawia wynik AI i czy to jest zapisywane | likwidator zmienia pilność, zapis z powodem | |

### A6. Role → kanwa 2 · [Z]

| Rola | Kto | Ile osób | Uwagi |
|---|---|---|---|
| Korzysta z systemu | 1. linia, likwidatorzy | 14 i ok. 60 | likwidatorzy widzą tylko wynik |
| Decyduje o dalszym prowadzeniu | komitet zmian operacji szkód | 5 | |
| Ponosi skutek błędu | klient ze szkodą pilną | | nie widzi systemu ani błędu |
| Może zablokować wdrożenie | kier. 1. linii, IOD | 2 | rola zespołu, dane osobowe |

### A7. Dane → kanwa 4

| Pole | Treść | Status |
|---|---|---|
| Przypadek typowy | „Pękła rura pod zlewem, woda leje się na podłogę. Sąsiad z dołu ma mokry sufit.” (synt.) | |
| Przypadek trudny | „Od wczoraj przecieka dach nad sypialnią. Mąż za granicą, wróci za dwa tygodnie.” (synt.) | |
| Wzorcowy wynik i gdzie trafia | typowy: PILNA, zespół zalania, kolejka pilna | |
| Źródło i wolumen danych | formularz online, ok. 1 200 tygodniowo | [CD] |
| Czego brakuje albo co może unieważnić wnioski | historyczna pilność niespójna, część pusta, bez zdjęć | |

---

## B. Sukces i porażka (zjazd 1)

### B1. Sukces → kanwa 6 · [Z]

Klient ze szkodą pilną rozmawia z likwidatorem tego samego dnia roboczego, a 1. linia poświęca mniej czasu na rutynowe.

### B2. Porażki → kanwa 5

1. *(dotyka osoby ponoszącej skutek błędu)* Pilna uznana za rutynową z wysoką pewnością idzie bez weryfikacji. Klient czeka dwa dni.
2. *(system działa, a wartości nie ma)* Pracownicy nie ufają asystentowi i sprawdzają wszystko. Czas nie spada, dochodzi koszt.
3. *(dowolna)* Po zmianie formularza w portalu jakość spada i nikt tego nie zauważa.

### B3. Błąd, który zmienia warunki (MINIMUM) → kanwa 5 · [Z]

Porażka 1. Po jednej takiej szkodzie wyłączamy automatyczne przekazywanie rutynowych i weryfikujemy wszystko do wyjaśnienia przyczyny.

---

## Pytania od innej grupy (zjazd 1)

| Pytanie | Nasza odpowiedź albo czego jeszcze nie wiemy | Status |
|---|---|---|
| 1. Skąd wiemy, że dziś mediana to 26 h? | Raport kolejki z jednego miesiąca, bez zimy. | [CD] |
| 2. Skąd wiemy, że likwidatorzy będą szybsi? | Nie wiemy. Zapytamy kierownika likwidacji. | [Z] |

## Wkład osobisty (zjazd 1)

| Imię | Twierdzenie (pole) | Jak sprawdzone albo jak sprawdzić, źródło | Status po |
|---|---|---|---|
| osoba A | A5 wolumen | Raport kolejki z jednego miesiąca: ok. 1 200 tygodniowo. | [CD] |
| osoba B | A5 czas nadania pilności | Propozycja: pomiar 30 zgłoszeń u 3 osób. Potwierdza kierownik 1. linii. | [Z] |
| osoba C | A6 kto może zablokować | Propozycja: rozmowa z inspektorem danych. Potwierdza osoba A. | [Z] |
| osoba D | B2 porażka 2 | Propozycja: ankieta wśród 1. linii. Potwierdza osoba B. | [Z] |

## Powiązania

- Przedmiot: [README](../README.md)
- [EVAL05 · system referencyjny](ASAI-EVAL05_42_UCZ_System-referencyjny_v1.1.md) – opisywany system
- [EVAL05 · karta (szablon)](ASAI-EVAL05_21_UCZ_Karta-strony-Zjazd01_v12.25.md) – szablon
- [EVAL05 · kanwa wzorcowa](ASAI-EVAL05_40_UCZ_Zjazd01-4-Kanwa-wzorcowa_v1.6.md) – kanwa wzorcowa
