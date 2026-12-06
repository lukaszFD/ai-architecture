# AI System Assurance Card – karta oceny: szablon (strony zjazdu 1)

**ASAI-EVAL05 · Ocena jakości, wiarygodności i wartości systemów AI**

> Konwersja pliku `ASAI-EVAL05_21_UCZ_Karta-strony-Zjazd01_v12.25.pdf` (3 strony A4) do Markdown. Pusty formularz – pola do wypełnienia oznaczono „…”. Przy polach ze statusem: **Z** założenie · **CD** częściowy dowód · **D** dowód.

Karta oceny grupy. **Co musi być prawdą, żeby ten system AI przynosił wartość i żeby można było na nim polegać?**

| Pole | Wartość |
|---|---|
| Numer grupy | … *(od I do VII)* |
| Data aktualizacji | … *(przy każdej zmianie)* |
| System (jednym zdaniem) | … |

### Członkowie

| Imię | Rola: czym się zajmuję | Czego oczekuję od kursu lub projektu |
|---|---|---|
| … | … | … |

### Jak wypełniać

- Piszcie pod poleceniem, na liniach. Co wpisać i przykład: Primer i karta wzorcowa na architekturaai.pl/przedmioty/05.
- Przy twierdzeniu, które wpływa na rekomendację, zakreślcie **Z** założenie, **CD** częściowy dowód albo **D** dowód.
- Nie wymyślajcie liczb. Brak danych to nie błąd: wpiszcie Z.
- Bez nazwy organizacji, nazwisk i danych poufnych. Dane syntetyczne oznaczcie.

### Sekcje karty

| Zjazd | Sekcja | Pole kanwy | Status |
|---|---|---|---|
| 1 | A. Kontekst i pytanie decyzyjne | nagłówek, 1, 2, 3, 4 | dołączona |
| 1 | B. Sukces i porażka | 5, 6 | dołączona |
| 2 | C. Profil jakości i metryki | 6 | dołączona |
| 3 | D. Baseline i alternatywa bez AI | 7 | dołączona |
| 3 | E. Drzewo wartości | 3 | dołączona |
| 4 | F. Ekonomia błędu | 5 | dołączona |
| 5 | G. Plan oceny | 4 | dołączona |
| 6 | H. Plan dowodowy | 8 | dołączona |
| 7 | I. Jakość dowodów | 8 | dołączona |
| 8 | J. Ekonomia | 9 | dołączona |
| 9 | K. Pilotaż i ponowna ocena | 10 | dołączona |
| 9 | L. Plan sterowania wdrożeniem | 11 | dołączona |

> **Skąd to wiemy?**

---

## A. Kontekst i pytanie decyzyjne (zjazd 1)

### A1. Polecenie wdrożenia → kanwa 1 · status: Z / CD / D

Od czego zaczęło się wdrożenie: zlecenie albo pomysł. Słowo w słowo, bez poprawiania. Kto je wydał, kiedy, przy jakiej okazji.

…

### A2. Hipoteza wartości (MINIMUM) → kanwa 3 · status: Z / CD / D

Co ma się poprawić dzięki systemowi, zapisane tak, żeby dało się to sprawdzić: Jeżeli **[system robi X]**, to dla **[kogo]** poprawi się **[rezultat]**, mierzone **[jak]**, w horyzoncie **[kiedy]**, bez pogorszenia **[czego]**. Rezultat dla ludzi, nie opis systemu.

…

### A3. Zamierzone przeznaczenie

Granice systemu. Służy do: jedno zadanie. Nie służy do: rzeczy, do których ktoś mógłby go użyć, a nie powinien.

- **Służy do:** …
- **Nie służy do:**
  1. …
  2. …
  3. …

### A4. Pytanie decyzyjne (MINIMUM) → nagłówek kanwy

Decyzja, którą ta karta ma przygotować, i kto ją podejmie. Pytamy o warunki, nie o tak lub nie, np. „Na jakich warunkach uruchomić…?”

…

| Adresat (rola lub gremium, które decyduje) | Termin decyzji |
|---|---|
| … | … |

### A5. Proces dziś i po zmianie → kanwa 1

Jak ta praca wygląda dziś i po wdrożeniu. Do 5 kroków: kto robi krok dziś i po zmianie (AI, człowiek, AI + człowiek), ile to trwa lub kosztuje.

| Krok | Kto dziś | Po zmianie | Czas lub koszt | Status |
|---|---|---|---|---|
| 1. … | | | | Z / CD / D |
| 2. … | | | | Z / CD / D |
| 3. … | | | | Z / CD / D |
| 4. … | | | | Z / CD / D |
| 5. … | | | | Z / CD / D |

| Pole | Opis | Status |
|---|---|---|
| Błędy i opóźnienia dziś | gdzie sprawy utykają albo są robione źle | Z / CD / D |
| Wolumen | przypadki na tydzień lub miesiąc | Z / CD / D |
| Punkt eskalacji do człowieka | kiedy sprawa wraca do człowieka | |
| Jak człowiek poprawia wynik AI i czy to jest zapisywane | | |

### A6. Role → kanwa 2 · status: Z / CD / D

Kogo system dotyczy. Konkretne stanowiska, nie „biznes”. Skutek błędu często ponosi ktoś, kto systemu nie widzi, np. klient.

| Rola | Kto | Ile osób | Uwagi |
|---|---|---|---|
| Korzysta z systemu | | | |
| Decyduje o dalszym prowadzeniu | | | |
| Ponosi skutek błędu | | | |
| Może zablokować wdrożenie | | | |

### A7. Dane → kanwa 4

Na czym system pracuje. Same przypadki, tak jak trafiają do procesu, np. treść zgłoszenia, nie opis danych. Zaznaczcie: prawdziwy zanonimizowany albo syntetyczny.

| Pole | Treść | Status |
|---|---|---|
| Przypadek typowy | … | |
| Przypadek trudny | … | |
| Wzorcowy wynik i gdzie trafia | jak powinien wyglądać poprawny wynik | |
| Źródło i wolumen danych | … | Z / CD / D |
| Czego brakuje albo co może unieważnić wnioski | … | |

---

## B. Sukces i porażka (zjazd 1)

### B1. Sukces → kanwa 6 · status: Z / CD / D

Po czym poznamy, że wdrożenie się udało: zmiana dla ludzi z A2, nie wynik modelu, np. nie „90% trafności”.

…

### B2. Porażki → kanwa 5

Jak może wyglądać porażka, także gdy system technicznie działa. Konkretne sytuacje, nie „system nie działa”.

1. *(dotyka osoby ponoszącej skutek błędu)* …
2. *(system działa, a wartości nie ma)* …
3. *(dowolna)* …

### B3. Błąd, który zmienia warunki (MINIMUM) → kanwa 5 · status: Z / CD / D

Porażka tak poważna, że po jednym przypadku zmieniacie warunki: zakres, autonomię albo nadzór. Co konkretnie? To jedna z porażek B2.

…

---

## Pytania od innej grupy (zjazd 1)

Przepiszcie dwa pytania od innej grupy do pól oznaczonych „minimum” (A2, A4, B3) i odpowiedzcie na nie. „Tego jeszcze nie wiemy” też jest odpowiedzią.

| Pytanie | Nasza odpowiedź albo czego jeszcze nie wiemy | Status |
|---|---|---|
| 1. … | … | Z / CD / D |
| 2. … | … | Z / CD / D |

## Wkład osobisty (zjazd 1)

Każdy bierze inne twierdzenie Z: sprawdza je albo proponuje, jak sprawdzić. Status po: CD lub D, gdy sprawdzone, Z, gdy tylko propozycja. Zmieńcie go też przy polu.

| Imię | Twierdzenie (pole) | Jak sprawdzone albo jak sprawdzić, źródło | Status po |
|---|---|---|---|
| … | … | … | Z / CD / D |

## Powiązania

- Przedmiot: [README](../README.md)
- [EVAL05 · karta wzorcowa](ASAI-EVAL05_40_UCZ_Zjazd01-3-Karta-wzorcowa_v1.17.md) – wzór wypełnienia
- [EVAL05 · karta grupy](homework/ASAI-EVAL05_21_Karta-Zjazd01_wypelniona.md) – karta grupy
- [EVAL05 · Primer 01](ASAI-EVAL05_40_UCZ_Zjazd01-2-Primer_v2.33.md) – pola zjazdu 1
