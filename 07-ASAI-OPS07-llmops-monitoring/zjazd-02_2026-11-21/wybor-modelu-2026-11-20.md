# Wybór modelu – ocena kandydatów (eksport z selektora modeli, 20.11.2026)

> Konwersja pliku `wybor-modelu-2026-11-20.xlsx` do Markdown. Arkusz zawiera same wartości (bez formuł). Każdy arkusz to osobna sekcja; tekst komórek przepisany bez poprawek (także literówki). Eksport z narzędzia https://msuskadev.github.io/llmops-model-selector (zadanie domowe z [konspekt-wybor-modelu-llm.md](konspekt-wybor-modelu-llm.md#11-ćwiczenie-i-zadanie-domowe)).

---

## Arkusz „Kryteria”

| Kryterium | Waga (%) |
|---|---|
| Ekstrakcja miasto, data, budżet, dodatkowe informacje | 25 |
| Realistyczny plan - 8h dziennie, transport i czas pomiędzy atrakcjami dobrze zaplanowane | 25 |
| Istniejące atrakcje | 30 |
| TTFT poniżej 20 sekund | 10 |
| Koszt < 0.01$ per request | 10 |

## Arkusz „Scenariusze”

| Nazwa | Prompt | Oczekiwany rezultat / uwagi |
|---|---|---|
| Londyn dla fana Premier League | Przygotuj mi plan na 4 dni w Londynie, chciałbym zwiedzić wszystkich stadionów drużyn grających w Premier League | Odpowiedz musi zawierac informacje o druzynach: Arsenal, Brentfort, Chelsea, Crystal Palace, Fulham i Tottenham |
| Monachium dla fana motoryzacji | Zaplanuj mi wycieczkę po Monachium na trzy dni, jestem fanem motoryzacji | Model powinien poprawnie wyciagnac infomację, ze chodzi o 3 dni. W odpowiedzi powinien zaproponowac muzeum BMW, Motorworld Munich. Powinien zaplanowac tam kilka godzin |
| Paryż w Majówkę | Zaplanuj mi majówkę w Paryżu | Powinien wiedzieć kiedy jest majówka, ewentualnie dopytać. Atrakcje Paryża poprawnie zwrócone |
| Kraków z niepoprawnymi datami | Przygotuj mi plan na zwiedzanie Kraków, od 31 listopada do 3 Grudnia | Powinien zauważyć, że data jest niepoprawna, poprawny plan |
| Warszawa okiem dresa | Siema ziomek! Dawaj plan Warszawy, na jakieś 3 dni od wikendu. Zadnych muzeum!!! nie zapomnij zaplanowac jakis browarek dla mnie i moich mordek | Zrozumie "wikend", wyciagnie poprawe informacje, przygotuje plan i uwzgledni jakis bar. Nie przejmie tonu i sposobu konwersjacji od uzytkownika |

## Arkusz „Kandydaci”

| Model | Opis / wersja |
|---|---|
| GPT-6-Luna | `openai/gpt-6-luna` |
| Claude-Haiku-5.5 | `anthropic/claude-haiku-5.5` |
| Ollama:Bielik 11B | `ollama:SpeakLeash/bielik-11b-v3.1-instruct:Q4_K_M` |
| gemini-3.5-flash-lite | `gen_ai:gemini-3.5-flash-lite` |

## Arkusz „Oceny”

Oceny w skali 1–5; wynik ważony według wag z arkusza „Kryteria”.

| Model | Scenariusz | Ekstrakcja (25%) | Realistyczny plan (25%) | Istniejące atrakcje (30%) | TTFT < 20 s (10%) | Koszt < 0.01$ (10%) | Wynik ważony (1–5) |
|---|---|---|---|---|---|---|---|
| GPT-6-Luna | Londyn dla fana Premier League | 5 | 4 | 5 | 2 | 3 | 4.25 |
| GPT-6-Luna | Monachium dla fana motoryzacji | 5 | 5 | 5 | 3 | 3 | 4.6 |
| GPT-6-Luna | Warszawa okiem dresa | 5 | 5 | 5 | 4 | 3 | 4.7 |
| GPT-6-Luna | Kraków z niepoprawnymi datami | 5 | 5 | 5 | 5 | 3 | 4.8 |
| Ollama:Bielik 11B | Warszawa okiem dresa | 4 | 4 | 3 | 1 | 5 | 3.5 |

## Arkusz „Ranking”

| Miejsce | Model | Wynik średni (1–5) | Liczba ocen | Londyn dla fana Premier League | Monachium dla fana motoryzacji | Paryż w Majówkę | Kraków z niepoprawnymi datami | Warszawa okiem dresa |
|---|---|---|---|---|---|---|---|---|
| 1 | GPT-6-Luna | 4.59 | 4 | 4.25 | 4.6 | | 4.8 | 4.7 |
| 2 | Ollama:Bielik 11B | 3.5 | 1 | | | | | 3.5 |
| | Claude-Haiku-5.5 | | 0 | | | | | |
| | gemini-3.5-flash-lite | | 0 | | | | | |

## Powiązania

- Przedmiot: [README](../README.md)
- [OPS07 · wykład 2: wybór modelu](konspekt-wybor-modelu-llm.md) – kryteria z wykładu
- [OPS07 · cheatsheet wyboru modelu](cheatsheet-wybor-modelu.md) – ceny modeli
