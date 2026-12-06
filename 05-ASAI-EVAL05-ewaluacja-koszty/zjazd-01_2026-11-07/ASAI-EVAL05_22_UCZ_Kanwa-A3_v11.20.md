# AI System Assurance Card · kanwa (A3, szablon)

**ASAI-EVAL05 · Ocena jakości, wiarygodności i wartości systemów AI**

> Konwersja pliku `ASAI-EVAL05_22_UCZ_Kanwa-A3_v11.20.pdf` (kanwa A3) do Markdown. Pusty szablon. Każde pole ma status **Z / CD / D** – zakreśl najsłabszy status w polu. Pod polem w nawiasie: sekcje karty, z których pole czerpie, i wskazówka.

**Co musi być prawdą, żeby ten system AI przynosił wartość i żeby można było na nim polegać?**

| Grupa | System | Data | Wersja |
|---|---|---|---|
| … | … | … | 0 / przegląd / końcowa |

**Pytanie decyzyjne · adresat · termin (A4):** …

---

## Wiersz 1 · PRZEKONANIE

| 1 Polecenie i proces dziś | 2 Ludzie | 3 Hipoteza wartości | 4 Dane |
|---|---|---|---|
| Co nam polecono i jak ta praca wygląda dziś: kto ją robi, ile trwa, ile kosztuje? | Kto korzysta, kto decyduje, kto ponosi skutek błędu, kto może zablokować? | Jeżeli system robi X, to dla kogo poprawi się co, mierzone jak, kiedy, bez pogorszenia czego? | Jak wygląda typowy i trudny przypadek wejściowy oraz wzorcowy wynik? Czego w danych brakuje? |
| … | … | … | … |
| *A, D, J · wolumen na tydzień lub miesiąc, ze znacznikiem* | *A · konkretne stanowiska · ponoszący skutek błędu często nie korzysta* | *A, E · rezultat, nie opis systemu · „bez pogorszenia” jest obowiązkowe* | *A, G, H · same przypadki, nie opis danych · dane syntetyczne oznaczcie* |

## Wiersz 2 · SPRAWDZIAN

| 5 Porażka i koszt błędu | 6 Metryki | 7 Alternatywa bez AI | 8 Dowody |
|---|---|---|---|
| Jak wygląda porażka, także gdy system działa? Który błąd zmienia warunki prowadzenia? | Po czym poznamy, że hipoteza jest prawdziwa? 3–5 miar: ile dziś, ile ma być, do kiedy. | Co osiągnęlibyśmy bez AI, przy rozsądnym wysiłku? Względem czego mierzymy poprawę? | Na czym dziś opieramy przekonania i ile te dowody są warte? Kto je ocenił? |
| … | … | … | … |
| *B, F · kto i jak odczuje porażkę · który błąd zmienia warunki* | *C, E · miary rezultatu, nie użycia · adopcja nie jest wartością* | *D · np. lepsza organizacja pracy, prosta reguła, dodatkowa osoba* | *H, I · np. raport z systemu, pomiar, rozmowa, opinia eksperta* |

## Wiersz 3 · DECYZJA

| 9 Koszt udanego rezultatu | 10 Warunki prowadzenia | 11 Rekomendacja |
|---|---|---|
| Ile kosztuje jeden rzeczywiście udany rezultat, razem z pracą człowieka i kosztem błędów? | Na jakich warunkach system może ruszyć: w jakim zakresie, z jaką autonomią i nadzorem, i jak się wycofamy? | Co rekomendujemy, z jaką pewnością i od czego najbardziej zależy zmiana rekomendacji? |
| … | … | GO / GO WITH CONDITIONS / PILOT / REWORK / PIVOT / STOP / RETIRE<br>Pewność: wysoka / średnia / niska<br>… |
| *F, J · praca człowieka, system i błędy · jednorazowe i bieżące osobno* | *B, F, K · np. pilotaż w wąskim zakresie, trudne sprawy do człowieka* | *L · liczy się uzasadnienie, nie kierunek* |

---

**Z** założenie · **CD** częściowy dowód (źródło + ograniczenie) · **D** dowód (źródło, zakres, data). Zakreśl najsłabszy status w polu.

> **Skąd to wiemy?**

## Powiązania

- Przedmiot: [README](../README.md)
- [EVAL05 · kanwa wzorcowa](ASAI-EVAL05_40_UCZ_Zjazd01-4-Kanwa-wzorcowa_v1.6.md) – wzór wypełnienia
- [EVAL05 · kanwa grupy](homework/ASAI-EVAL05_22_Kanwa-A3_wypelniona.md) – kanwa grupy
- [EVAL05 · karta (szablon)](ASAI-EVAL05_21_UCZ_Karta-strony-Zjazd01_v12.25.md) – karta (szablon)
