# AI System Assurance Card · kanwa wzorcowa (system referencyjny, wersja 0)

**ASAI-EVAL05 · Ocena jakości, wiarygodności i wartości systemów AI** · WZÓR · SYSTEM REFERENCYJNY · WERSJA 0

> Konwersja pliku `ASAI-EVAL05_40_UCZ_Zjazd01-4-Kanwa-wzorcowa_v1.6.pdf` (kanwa A3) do Markdown. Zakreślone statusy odczytano z grafiki: **[Z]** założenie · **[CD]** częściowy dowód · **[D]** dowód. Pusty szablon: [ASAI-EVAL05_22_UCZ_Kanwa-A3_v11.20.md](ASAI-EVAL05_22_UCZ_Kanwa-A3_v11.20.md).

**Co musi być prawdą, żeby ten system AI przynosił wartość i żeby można było na nim polegać?**

| Grupa | System | Data | Wersja |
|---|---|---|---|
| przykład: system referencyjny | Asystent AI nadający pilność zgłoszeniom szkód online | 8.11.2026 | **0** |

**Pytanie decyzyjne · adresat · termin (A4):** Na jakich warunkach uruchomić asystenta dla zgłoszeń online szkód majątkowych w I kwartale? · komitet zmian operacji szkód · styczeń

---

## Wiersz 1 · PRZEKONANIE

### 1 Polecenie i proces dziś · [Z]

*Co nam polecono i jak ta praca wygląda dziś: kto ją robi, ile trwa, ile kosztuje?*

„Wdrażamy AI w triażu zgłoszeń szkodowych, żeby szybciej obsługiwać klientów.” Dziś 14 osób ręcznie nadaje pilność i zespół, ok. 6 min na zgłoszenie [Z]. Ok. 1 200 zgłoszeń tygodniowo [CD]. Mediana 26 h do przypisania likwidatora [CD].

### 2 Ludzie · [Z]

*Kto korzysta, kto decyduje, kto ponosi skutek błędu, kto może zablokować?*

**Korzysta:** 1. linia (14), likwidatorzy (ok. 60). **Decyduje:** komitet zmian operacji szkód. **Ponosi skutek:** klient ze szkodą pilną. **Może zablokować:** kierownik 1. linii, inspektor ochrony danych.

### 3 Hipoteza wartości · [Z]

*Jeżeli system robi X, to dla kogo poprawi się co, mierzone jak, kiedy, bez pogorszenia czego?*

Jeżeli asystent nada pilność każdemu zgłoszeniu online, to dla klientów ze szkodami pilnymi skróci się mediana czasu do likwidatora z 26 h do poniżej 8 h w 6 miesięcy, bez wzrostu odsetka pilnych uznanych za rutynowe.

### 4 Dane · [CD]

*Jak wygląda typowy i trudny przypadek wejściowy oraz wzorcowy wynik? Czego w danych brakuje?*

**Typowy:** „pękła rura pod zlewem, sąsiad z dołu ma mokry sufit”. **Trudny:** „przecieka dach nad sypialnią, mąż za granicą”. **Wzorcowy wynik:** PILNA, zalania, kolejka pilna. Historyczna pilność niespójna, część pusta.

---

## Wiersz 2 · SPRAWDZIAN

### 5 Porażka i koszt błędu · [Z]

*Jak wygląda porażka, także gdy system działa? Który błąd zmienia warunki prowadzenia?*

Pilna uznana za rutynową z wysoką pewnością idzie bez weryfikacji, klient czeka dwa dni. Po jednym takim przypadku wyłączamy automatyczne przekazywanie rutynowych.

### 6 Metryki · [Z]

*Po czym poznamy, że hipoteza jest prawdziwa? 3–5 miar: ile dziś, ile ma być, do kiedy.*

Mediana czasu do likwidatora dla pilnych. Odsetek pilnych uznanych za rutynowe.

### 7 Alternatywa bez AI · [Z]

*Co osiągnęlibyśmy bez AI, przy rozsądnym wysiłku? Względem czego mierzymy poprawę?*

Nie rozważaliśmy. Może dodatkowa osoba w 1. linii?

### 8 Dowody · [CD]

*Na czym dziś opieramy przekonania i ile te dowody są warte? Kto je ocenił?*

Raport kolejki z jednego miesiąca. Rozmowa z kierownikiem 1. linii.

---

## Wiersz 3 · DECYZJA

### 9 Koszt udanego rezultatu · [Z]

*Ile kosztuje jeden rzeczywiście udany rezultat, razem z pracą człowieka i kosztem błędów?*

Nie wiemy. Znamy tylko cenę licencji od dostawcy.

### 10 Warunki prowadzenia · [Z]

*Na jakich warunkach system może ruszyć: w jakim zakresie, z jaką autonomią i nadzorem, i jak się wycofamy?*

Każda pilna sprawdzana przez człowieka (z B3).

### 11 Rekomendacja · [Z]

*Co rekomendujemy, z jaką pewnością i od czego najbardziej zależy zmiana rekomendacji?*

W wersji 0 bez rekomendacji. Za mało wiemy.

**Największy znak zapytania [Z]:** czy likwidatorzy mają wolną pojemność, żeby obsłużyć pilne szybciej, gdy dostaną je wcześniej?

Rekomendacja: ☐ GO ☐ GO WITH CONDITIONS ☐ PILOT ☐ REWORK ☐ PIVOT ☐ STOP / RETIRE · Pewność: ☐ wysoka ☐ średnia ☐ niska *(w wersji 0 nie zaznaczone)*

---

**Z** założenie · **CD** częściowy dowód (źródło + ograniczenie) · **D** dowód (źródło, zakres, data). Zakreśl najsłabszy status w polu.

> **Skąd to wiemy?**

## Powiązania

- Przedmiot: [README](../README.md)
- [EVAL05 · system referencyjny](ASAI-EVAL05_42_UCZ_System-referencyjny_v1.1.md) – opisywany system
- [EVAL05 · kanwa (szablon)](ASAI-EVAL05_22_UCZ_Kanwa-A3_v11.20.md) – szablon
- [EVAL05 · karta wzorcowa](ASAI-EVAL05_40_UCZ_Zjazd01-3-Karta-wzorcowa_v1.17.md) – karta wzorcowa
