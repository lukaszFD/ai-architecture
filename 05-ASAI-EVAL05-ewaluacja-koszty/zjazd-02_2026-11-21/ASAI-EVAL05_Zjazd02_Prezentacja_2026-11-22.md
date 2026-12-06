# Co znaczy dobra jakość?

**ASAI-EVAL05 · Zjazd 2** – Ocena jakości, wiarygodności i wartości systemów AI
**Prowadzący:** Sewer Orłow (sewer.orlow@pjwstk.edu.pl · linkedin.com/in/sewer-orlow)
**Data:** niedziela, 22 listopada 2026
Materiały: architekturaai.pl/przedmioty/05

> Konwersja pliku `ASAI-EVAL05_Zjazd02_Prezentacja_2026-11-22.pdf` (16 slajdów) do Markdown.

---

## Z pracy domowej 1: wasze hipotezy wartości

Grupy I · II · III · IV · V · VI · VII – po każdej hipotezie jedno pytanie:

> **Jaki rezultat tu mierzymy?**

## Gdzie jesteśmy: od hipotezy do metryki

```mermaid
flowchart LR
    AB["A, B · kanwa 1–5<br/>Hipoteza i porażka<br/>(zrobione)"] --> C["C · kanwa 6<br/>Jakość i metryki<br/>(dziś)"] --> DL["D–L · kanwa 7–11<br/>Wartość, dowody, decyzja<br/>(zjazdy 3–10)"]
```

> „Co musi być prawdą, żeby ten system AI przynosił wartość i żeby można było na nim polegać?” „Skąd to wiemy?”

Dziś odpowiadamy: **po czym poznamy, że hipoteza jest prawdziwa?**

## Z prac domowych · system referencyjny: jedna rzecz, która wróciła w kilku pracach

> **Uwaga:** „Bez pogorszenia” ma pilnować tego, co nie może się pogorszyć.

| Było | Lepiej |
|---|---|
| „bez pogorszenia jakości obsługi” | „bez wzrostu odsetka pilnych uznanych za rutynowe ponad dzisiejszy poziom” |

**Trzy części dobrego „bez pogorszenia”:**

| Miara: co liczymy | Ochrona: nie gorzej | Odniesienie: wobec dziś |
|---|---|---|
| „odsetek pilnych uznanych za rutynowe” | „bez wzrostu” | „ponad dzisiejszy poziom” |

## Skąd to wiemy? · punkt odniesienia · system referencyjny: kiedy źródło wystarcza?

| Twierdzenie 1 | Twierdzenie 2 | Twierdzenie 3 |
|---|---|---|
| „Pierwsza linia dziś to 14 osób, grafik działu z listopada.” | „Pracownik nadaje pilność w 6 minut.” | „Mediana roczna 26 h, raport kolejki z października.” |
| Z · CD · D ? | Z · CD · D ? | Z · CD · D ? |

## Google AI Overviews: jedna funkcja, dwie oceny

| Pytania quizowe | Pytania o zdrowie |
|---|---|
| **91%** | **?** |
| Krótkie pytania o fakty, każde z jedną wzorcową odpowiedzią. Zgodność z wzorcem oceniał inny model AI. | Procentu nikt nie policzył. Eksperci ocenili przykłady: normy badań wątroby podane tak, jakby obowiązywały każdego. |
| *Oumi dla „New York Timesa”, benchmark SimpleQA, II 2026* | *„The Guardian”, I 2026* |

## System referencyjny · demo: czy ten system działa?

| Zgodność z ekspertem | Szkody pilne wykryte | Pilne bez kontroli |
|---|---|---|
| ? | ? | ? |

**Cel wdrożenia (system referencyjny):** Jeżeli asystent wstępnie przypisze pilność każdemu zgłoszeniu online, to dla klientów ze szkodami pilnymi poprawi się czas reakcji, mierzone medianą czasu do likwidatora (z ok. 26 h do poniżej 8 h), w horyzoncie 6 miesięcy, bez pogorszenia odsetka szkód pilnych uznanych za rutynowe.

Demo → aiclaimstriage.cherrycapp.pro

## Puenta: „Działa” nic nie znaczy bez miarki spoza systemu

| Trafność (Accuracy) | Czułość (Recall) |
|---|---|
| trafne ze wszystkich zgłoszeń | wykryte z wszystkich ważnych |
| **9 z 10** zgodnych z ekspertem | **2 z 3** szkód pilnych wykrytych |

> Jedyny błąd okazał się tym najdroższym.

## Jakość: dobry system czy dobry wynik?

| | ISO/IEC 25010 · Jakość produktu | ISO/IEC 25019 · Jakość w użyciu |
|---|---|---|
| Co opisuje | Cechy systemu: poprawność, przejrzystość, możliwość interwencji | Wynik ludzi w procesie: skuteczność, efektywność, unikanie ryzyka |
| Przykładowa miara | **Pass rate** – ile odpowiedzi spełnia kryterium | **Task completion** – czy zadanie wykonano w procesie |
| W demo | 9 z 10 zgodnych z ekspertem | ? czy pilna szkoda szybciej trafia do likwidatora |

## Puenta: dobry system to jeszcze nie dobry wynik

> **Wynik należy do procesu.**
> Pass rate: 9 z 10. Czy pilna szkoda szybciej trafia do likwidatora? Tego nikt nie zmierzył.

## Słownik do C1 i C2 · NIST AI RMF: siedem cech systemu godnego zaufania

| Cecha (NIST AI RMF) | Po polsku |
|---|---|
| **Valid and reliable** · *podstawa* | Poprawny i niezawodny – na nim stoją pozostałe |
| Safe | Bezpieczny |
| Secure, resilient | Odporny i chroniony |
| Accountable, transparent | Rozliczalny i przejrzysty |
| Explainable | Wyjaśnialny |
| Privacy | Chroniący prywatność |
| Fair | Sprawiedliwy |

> Profil jakości to wybór, nie katalog.

## Anatomia metryki · C3: metryka, która uruchamia decyzję

1. **Definicja** – co liczymy: ile z ilu.
2. **Wartość bazowa** – ile jest dziś, ze znacznikiem.
3. **Próg decyzyjny** – przy ilu reagujemy i co zmieniamy.

| | M1 · Rezultat z hipotezy | M2 · „Bez pogorszenia” |
|---|---|---|
| Nazwa | Czas do likwidatora, szkody pilne | Przeoczenia szkód pilnych |
| 1 Definicja | Mediana godzin od zgłoszenia do likwidatora | Pilne uznane za rutynowe ÷ wszystkie pilne |
| 2 Wartość bazowa | Dziś 26 h [CD] | Dziś brak pomiaru, szacunek ok. 3% [Z] |
| 3 Próg decyzyjny | Powyżej 12 h po 3 miesiącach: przegląd pracy likwidatorów | Powyżej 3%: wraca weryfikacja wszystkich rutynowych (B3) |

> Próg bez decyzji to tylko życzenie.

## Praca grup · 20 minut: na zajęciach rdzeń sekcji C

| Pole | Czas | Treść |
|---|---|---|
| **C1** · Atrybuty jakości | 8 min | Trzy cechy, dlaczego tu, znacznik |
| **C3, M1** · Metryka rezultatu z A2 | 12 min | Co liczymy, ile jest dziś, próg |

Reszta w domu, także ramka „Na kanwę”.

## Wymiana · 8 minut: sąsiednia grupa czyta waszą metrykę

Grupa 1 → grupa 2 → grupa 3 → … → 07: ostatnia czyta pierwszą.

Dwa pytania do waszej M1 – **„Skąd to wiemy?”**

## Praca domowa 2 – termin: środa 2.12

**Dokończcie sekcję C:**

- Dokończcie: C1, M1, kanwa 6.
- C3: M2 i M3, w tym „bez pogorszenia”.
- C2, C4 po jednej pozycji.
- Odpowiedzi na pytania innej grupy.
- Każdy osobno: jedna wartość bazowa sprawdzona.

**Dla chętnych:** zbudujcie prostą aplikację swojego use case'u. Niech rośnie razem z kartą.

**Zjazd 3 · niedz. 6.12** – Czy AI coś poprawiło? Alternatywa bez AI.

**Po zajęciach:** Primer 02 i karta wzorcowa sekcji C – architekturaai.pl/przedmioty/05.

## Zamknięcie · 3 minuty: metryka i jej próg

| Karta C3 · M1 – nasza metryka | Próg decyzyjny (wraca w sekcji K) |
|---|---|
| Ilu z ilu, ile dziś | Przy ilu zmieniamy warunki i co wtedy zmieniamy |

> Co musi być prawdą? Metryka i próg. Skąd to wiemy? Znacznik przy „ile dziś”.

## Powiązania

- Przedmiot: [README](../README.md)
- [EVAL05 · zjazd 1: hipoteza wartości](../zjazd-01_2026-11-07/ASAI-EVAL05%20Zjazd%201.md) – zjazd 1
- [EVAL05 · system referencyjny](../zjazd-01_2026-11-07/ASAI-EVAL05_42_UCZ_System-referencyjny_v1.1.md) – system referencyjny
- [GENAI02 · scenariusze testowe](../../02-ASAI-GENAI02-rag-agenci/zjazd-02_2026-11-21/homework/scenariusze-testowe.md) – kryteria tak / nie w praktyce (GENAI02)
- [GENAI02 · wykład 1: krajobraz GenAI](../../02-ASAI-GENAI02-rag-agenci/zjazd-01_2026-11-07/z_01_krajobraz_ai.md) – metryki jakości odpowiedzi (GENAI02)
- [Słownik pojęć](../../glossary.md) – Eval
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#76 Verdicts per wersja promptu](https://github.com/lukaszFD/cyber-sentinel/issues/76) – statystyki werdyktów per wersja promptu
- Cyber Sentinel [#79 verdict review queue](https://github.com/lukaszFD/cyber-sentinel/issues/79) – rozbieżności Deep Recon vs AI jako miarka spoza systemu
- Cyber Sentinel [#66 Deep Recon obniża 3/5 do 2/5](https://github.com/lukaszFD/cyber-sentinel/issues/66) – próg, który zmienia decyzję
