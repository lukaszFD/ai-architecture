# Wybór modelu LLM – cheatsheet

Na podstawie prezentacji „V12 vs 1.9 TDI… Jak wybierać modele LLM i zarządzać dostępem do nich” · M. Suska · Architektura systemów AI w organizacji, PJATK (zjazd 21–22.11.2026). Ceny: USD za 1 mln tokenów (wejście / wyjście), zgodnie z prezentacją.

> Konwersja pliku `cheatsheet-wybor-modelu.pdf` (2 strony A4) do Markdown.

---

## Ceny komercyjnych modeli (flagowiec → mały/tani)

| Poziom | OpenAI | Anthropic | Google | DeepSeek (API) |
|---|---|---|---|---|
| **Flagowiec** | GPT-6 Astra<br>$10 / $50 | Claude Fable 5.2<br>$8 / $40 | Gemini 4 Carbon/Argon<br>$2 / $10 do 30.11.2026, potem $4 / $20 | – |
| **Wysoki środek** | GPT-6.1 Sol<br>$2 / $10 | Claude Opus 5.5<br>$4 / $20 | Gemini 4 Neon (NOWOŚĆ)<br>$3 / $15 | DeepSeek V4 Pro<br>$0.66 / $1.98 poza szczytem, $1.32 / $3.96 w szczycie |
| **Środek** | GPT-6.1 Terra<br>$1 / $5 | Claude Sonnet 5.5<br>$2 / $10 | Gemini 4 Hydrogen<br>$1.5 / $7.5 | – |
| **Mały / tani** | GPT-6 Luna<br>$0.10 / $0.50 | Claude Haiku 5.5<br>$0.10 / $0.50 (prompt do 100K tokenów) | Gemini 3.5 Flash-Lite<br>$0.30 / $2.50 | DeepSeek V4.1 Flash<br>$0.15 / $0.60 poza szczytem, $0.30 / $1.20 w szczycie |

## Koszt zadania: 1000 tokenów wej. / 10 000 tokenów wyj.

**Wzór:** koszt = 0.001 × cena wejścia + 0.01 × cena wyjścia

| Model | Założone ceny ($/1M, wej. / wyj.) | Koszt 1 żądania | Koszt 1 000 żądań |
|---|---|---|---|
| GPT-6 Luna | 0.10 / 0.50 | $0.0051 | $5.10 |
| Claude Haiku 5.5 | 0.10 / 0.50 | $0.0051 | $5.10 |
| DeepSeek V4.1 Flash (poza szczytem / szczyt) | 0.15 / 0.60 (szczyt ×2) | $0.00615 / $0.0123 | $6.15 / $12.30 |
| DeepSeek V4 Pro (poza szczytem / szczyt) | 0.66 / 1.98 (szczyt ×2) | $0.02046 / $0.04092 | $20.46 / $40.92 |
| Gemini 3.8 Flash (do 31.12.2026 / od 1.01.2027) | 0.75 / 3.75 (od 2027 ×2) | $0.03825 / $0.0765 | $38.25 / $76.50 |
| GPT-6.1 Sol | 2 / 10 | $0.102 | $102 |
| Claude Sonnet 5.5 | 2 / 10 | $0.102 | $102 |
| Gemini 4 Argon (do 30.11.2026 / od 1.12.2026) | 2 / 10 (od grudnia ×2) | $0.102 / $0.204 | $102 / $204 |
| Claude Opus 5.5 | 4 / 20 | $0.204 | $204 |
| Claude Fable 5.2 | 8 / 40 | $0.408 | $408 |
| GPT-6 Astra | 10 / 50 | $0.51 | $510 |

## Kalendarz zmian cen i wycofań

| Data | Zdarzenie |
|---|---|
| 30.11.2026 | Koniec ceny promocyjnej Gemini 4 Argon; od 1.12: $4 / $20 |
| 30.11.2026 | Koniec promocyjnej ceny GPT-5.6 Sol (tak w prezentacji; w tabeli cen model nazywa się GPT-6.1 Sol) |
| 31.12.2026 | Koniec promocji Astra for Law (co najmniej do tej daty) |
| 1.01.2027 | Gemini 3.8 / 3.7 / 3.6 Flash: wejście $0.75 → $1.50 |
| 7.05.2027 | Najwcześniejsze wygaszenie Gemini 3.1 Flash-Lite |
| na bieżąco | DeepSeek: ceny szczyt / poza szczytem |

## Linki: dokumentacja dostawców i katalogi modeli

| Co | Link |
|---|---|
| OpenAI – wybór modelu | https://developers.openai.com/api/docs/guides/model-selection |
| Anthropic – wybór modelu | https://platform.claude.com/docs/en/about-claude/models/choosing-a-model |
| Google – najnowsze modele | https://aistudio.google.com/docs/latest-model |
| DeepSeek – cennik | https://api-docs.deepseek.com/quick_start/pricing/ |
| Hugging Face – katalog modeli | https://huggingface.co/models |

## Leaderboards

| Serwis | Na czym się opiera | Link |
|---|---|---|
| Arena.ai | Głosowanie ludzi | https://arena.ai/leaderboard |
| Artificial Analysis | Własny, ważony Intelligence Index z ujednoliconych testów | https://artificialanalysis.ai/leaderboards/models |
| OpenRouter | Realny wolumen tokenów według modelu (co ludzie faktycznie wdrażają) | https://openrouter.ai/rankings |

## Narzędzia i dostęp do modeli

| Co | Link / adres |
|---|---|
| Ćwiczenie – selektor modeli | https://msuskadev.github.io/llmops-model-selector |
| Liczenie tokenów | https://howmanytokens.org/ |
| Hugging Face (główna) | https://huggingface.co |
| HF 1 – Inference Providers | https://huggingface.co/inference/models |
| HF 2 – Inference Endpoints | https://endpoints.huggingface.co/ |
| HF 3 – Spaces | https://huggingface.co/spaces |
| Ollama – endpoint zgodny z OpenAI | `http://localhost:11434/v1` |

---

*Ceny i nazwy modeli przepisane z prezentacji (stan: listopad 2026); przed decyzją zakupową sprawdź je w dokumentacji dostawców powyżej.*

## Powiązania

- Przedmiot: [README](../README.md)
- [OPS07 · wykład 2: wybór modelu](konspekt-wybor-modelu-llm.md) – wykład
- [OPS07 · ocena kandydatów (selektor modeli)](wybor-modelu-2026-11-20.md) – ocena kandydatów
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#72 Epic: AI observability and evaluation](https://github.com/lukaszFD/cyber-sentinel/issues/72) – jedno źródło `AI_MODEL` i koszt tokenów
