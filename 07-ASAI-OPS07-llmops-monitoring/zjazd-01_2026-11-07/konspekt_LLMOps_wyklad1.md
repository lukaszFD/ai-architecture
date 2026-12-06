# Podsumowanie prezentacji: LLMOps – ewaluacja jakości, monitoring i utrzymanie systemów AI – Zjazd 1

**Przedmiot:** Architektura systemów AI w organizacji (PJATK)
**Termin:** 7 listopada 2026
**Prowadzący:** Mieczysław Suska, Capgemini

> Konwersja pliku `konspekt_LLMOps_wyklad1.pdf` (5 stron) do Markdown. Diagram architektury odtworzony w Mermaid na podstawie opisu pod nim; ilustracja „trzy różne odpowiedzi na »hej«” opisana tekstem. Numeracja sekcji jak w oryginale (brak 2 i 9).

---

## 1. Prowadzący

- Managing Delivery Architect, Capgemini; branża finansowa (Financial Services).
- Kontakt:
  - mieczyslaw.suska@pjwstk.edu.pl
  - LinkedIn: linkedin.com/in/mieczyslaw-suska
  - GitHub: github.com/msuskadev
  - Discord: Mieczysław Suska / m_suska_15400

## Modele LLM

- Modele językowe są czymś nieprzewidywalnym, co trzeba w jakiś sposób okiełznać, by mieć nad nimi kontrolę – tylko wtedy można wykorzystać pełen potencjał technologii.

## 3. Aplikacje LLM – typowa architektura

```mermaid
flowchart LR
    subgraph UI[Interfejsy użytkownika]
        U1[Aplikacja mobilna iOS/Android]
        U2[Aplikacja webowa]
        U3[Terminal CLI]
        U4[Komunikatory Slack, Teams]
        U5[API / integracje]
    end
    subgraph BE[Backend – serwis aplikacji + SDK]
        B1[Uwierzytelnianie i autoryzacja]
        B2[Orkiestracja: agent, workflow]
        B3[Prompty – wersjonowanie]
        B4[Guardrails – walidacja, limity]
        B5[SDK LLM: LangChain, OpenAI SDK, Anthropic SDK]
    end
    subgraph TD[Narzędzia i dane]
        T1[(RAG – baza wektorowa)]
        T2[(Bazy danych i API)]
        T3[Narzędzia – MCP]
    end
    subgraph M[Modele językowe]
        M1[Chmura: OpenAI GPT, Claude, Azure OpenAI]
        M2[Lokalnie: Ollama, LM Studio]
    end
    UI <-- "HTTPS / WebSocket / SSE" --> BE
    BE <--> TD
    BE <-- "HTTPS API / streaming" --> M
    OPS[[Warstwa LLMOps: monitoring · ewaluacja · koszty · bezpieczeństwo]] -.- BE
```

- **Interfejsy użytkownika:** aplikacja mobilna (iOS/Android), aplikacja webowa, terminal (CLI), komunikatory (Slack, Teams), API / integracje.
- **Backend (serwis aplikacji + SDK):** uwierzytelnianie i autoryzacja, orkiestracja (agent, workflow), prompty (wersjonowanie), guardrails (walidacja, limity); SDK LLM: LangChain, OpenAI SDK, Anthropic SDK.
- **Narzędzia i dane:** RAG (baza wektorowa), bazy danych i API, narzędzia (MCP).
- **Modele językowe:** OpenAI GPT, Claude, Azure OpenAI (chmura); Ollama, LM Studio (lokalnie).
- **Komunikacja:** HTTPS / WebSocket / SSE (interfejs ↔ backend); HTTPS API / streaming (backend ↔ modele).
- **Warstwa LLMOps:** monitoring · ewaluacja · koszty · bezpieczeństwo.

## 4. Problemy z aplikacjami LLM

### Problem 1 – Niedeterministyczny wynik

Na to samo wejście („hej”) model za każdym razem odpowiada inaczej. *(W PDF ilustracja: trzy różne odpowiedzi na ten sam komunikat „hej”.)*

### Problem 2 – Prompt jako ruchomy element układanki

Zachowanie aplikacji zależy nie tylko od promptu, ale również od:

- modyfikacji promptu – dodanie myślnika, przecinka, wyrazu,
- podmiany modelu i jego wersji – wymieniony przykład: „strawberry” w GPT-4o,
- zmiany danych dostarczanych do promptu,
- zmiany narzędzi dostępnych agentowi,
- zmiany danych pobieranych z zewnętrznych źródeł.

### Problem 3 – Nieprecyzyjne i rozmyte pojęcie poprawnej odpowiedzi

| Klasyczne aplikacje | Aplikacje LLM |
|---|---|
| Łatwo określić, czy wynik jest poprawny: 2+2 = 4; API zwróciło 200/201; zapis do bazy danych / pliku udał się. | Prośba o „teorię względności” daje kilka różnych odpowiedzi – różnią się treścią, długością i stylem. |

> **Zapamiętaj:** wszystkie odpowiedzi są poprawne. Zamiast jednej poprawnej odpowiedzi mamy spektrum poprawnych odpowiedzi – to utrudnia testowanie i ewaluację.

### Problem 4 – Nowe obszary podatności na ataki

- prompt injection,
- data leakage,
- niebezpieczne użycie narzędzi agenta,
- naruszenie granic zaufania,
- nieprzewidywalne zachowanie.

> **Uwaga:** LLM jest fundamentem aplikacji, ale stworzył go zewnętrzny zespół. Nie jesteśmy w stanie w 100% zagwarantować i przewidzieć zasad jego działania – to rodzi potencjalne problemy.

### Problem 5 – Wymykające się spod kontroli koszty

- **Każde tokeny kosztują** – także te zużyte na rozbudowane prompty, historię rozmowy i wyniki narzędzi.
- **Agenci mnożą koszty** – jedno zapytanie użytkownika może uruchomić wiele wywołań modeli i podagentów.
- **Pętle i ponowienia** – błędne działanie agenta może generować kolejne wywołania bez wartości dla użytkownika.
- **Skala zmienia wszystko** – koszt 10 zapytań dziennie to nie koszt 10 000.
- **Brak kontroli to ryzyko** – bez monitoringu i limitów rachunek może zaskoczyć.

## 5. „Wszystko zaczyna się od DEMO”

Przed wdrożeniem na środowisko produkcyjne poniższe pytania powinny zostać postawione:

- Skąd wiemy, że wyniki są poprawne i wystarczająco dobre?
- Co się stanie, gdy model otrzyma nieprzewidziane dane wejściowe?
- Ile to będzie kosztować przy 10 000 zapytań dziennie zamiast 10?
- Czy o 2 w nocy będziemy wiedzieć, dlaczego aplikacja przestała działać?
- Kto ponosi odpowiedzialność, gdy aplikacja wygeneruje coś, czego nie powinna?

## 6. Definicja LLMOps

- Zbiór praktyk pozwalających przekształcić działający prototyp aplikacji LLM w system, który można uruchamiać, mierzyć i któremu można ufać na produkcji.
- Dyscyplina, uporządkowane podejście, które umożliwia tworzenie i utrzymywanie produkcyjnych systemów opartych na LLM.
- Różnica między „demo działa” a „możemy to uruchomić na produkcji” to przestrzeń, którą wypełnia LLMOps.

## 7. Elementy LLMOps

1. Wybór modeli i dostępu do nich
2. Zarządzanie promptami
3. Monitorowanie i obserwowalność
4. Ewaluacja promptów
5. Kontrola i optymalizacja kosztów
6. Bezpieczeństwo LLM
7. Nadzór i zarządzanie
8. Wdrażanie i CI/CD

## 8. Organizacja przedmiotu

| Zjazd | Data | Temat |
|---|---|---|
| 2 | 21 listopada 2026 | Wybór modeli i dostępu do nich; Zarządzanie promptami |
| 3 | 5 grudnia 2026 | Monitorowanie i obserwowalność |
| 4 | 19 grudnia 2026 | Ewaluacja promptów, cz. 1 |
| 5 | 9 stycznia 2027 | Ewaluacja promptów, cz. 2 |
| 6 | 6 marca 2027 | Kontrola i optymalizacja kosztów |
| 7 | 20 marca 2027 | Bezpieczeństwo LLM |
| 8 | 10 kwietnia 2027 | Nadzór i zarządzanie |
| 9 i 10 | 24 kwietnia i 15 maja 2027 | Wdrażanie i CI/CD |

**Zaliczenie:** sesja egzaminacyjna – test, 23–24 stycznia 2027; wymagana frekwencja 80%.

| Wynik | Ocena |
|---|---|
| 0–50% | 2,0 |
| 51–60% | 3,0 |
| 61–70% | 3,5 |
| 71–80% | 4,0 |
| 81–90% | 4,5 |
| 91–95% | 5,0 |
| 95%–100% | 5,5 |

## LangChain – korzyści płynące z używania tego frameworka

Dokumentacja: docs.langchain.com/oss/python/langchain/overview

- **Jedna abstrakcja, wielu dostawców:** ten sam kod działa z OpenAI, Claude, Azure OpenAI, Ollamą.
- **Zbiór gotowych funkcjonalności:** agenci i narzędzia, szablony promptów, structured output, RAG, pamięć rozmowy.
- **Obserwowalność:** integracje m.in. z Langfuse.
- **Pod spodem:** SDK dostawców (np. langchain-openai → OpenAI SDK).
- **Wady:** dodatkowa warstwa, więcej zależności, częste zmiany API, nowe funkcje dostawców pojawiają się z opóźnieniem.

## Zadanie domowe – przygotowanie środowiska

Proszę ściągnąć i zainstalować:

- Terminal (Windows: PowerShell),
- Git,
- Visual Studio Code,
- Python 3.13+,
- uv (zarządzanie Pythonem, zależnościami i uruchamianiem),
- Docker Desktop,
- Ollama (modele lokalnie),
- klucz API: Google Gemini, Anthropic lub OpenAI.

> **Uwaga:** wszystkie informacje dotyczące instalacji poszczególnych narzędzi znajdują się pod adresem: https://github.com/msuskadev/ai-travel-concierge/blob/main/README.md

## 10. Pytania sprawdzające

1. Wymień co najmniej trzy czynniki inne niż sam prompt, od których zależy zachowanie aplikacji LLM.
2. Na czym polega problem niedeterministycznego wyniku i dlaczego utrudnia on testowanie?
3. Czym różni się określanie poprawności wyniku w klasycznych aplikacjach od aplikacji LLM? Podaj przykład.
4. Wymień co najmniej cztery nowe obszary podatności na ataki w aplikacjach LLM.
5. W jaki sposób agenci i pętle ponowień mogą powodować niekontrolowany wzrost kosztów?
6. Zdefiniuj LLMOps własnymi słowami.
7. Wymień co najmniej sześć z ośmiu elementów LLMOps.
8. Z jakich głównych warstw składa się typowa aplikacja LLM i w której warstwie znajdują się guardrails?
9. Jakie zalety i jakie wady LangChain wskazano na wykładzie?

### Klucz odpowiedzi

1. Modyfikacja promptu, zmiana modelu/jego wersji, zmiana danych dostarczanych do promptu, zmiana narzędzi agenta, zmiana danych z zewnętrznych źródeł.
2. To samo wejście daje różne wyjścia; brak jednej powtarzalnej odpowiedzi utrudnia testowanie i ewaluację.
3. W klasycznych aplikacjach łatwo stwierdzić poprawność (2+2=4, kod 200/201, zapis do bazy). W LLM istnieje spektrum poprawnych odpowiedzi różniących się treścią, długością i stylem.
4. Prompt injection, data leakage, niebezpieczne użycie narzędzi agenta, naruszenie granic zaufania, nieprzewidywalne zachowanie.
5. Jedno zapytanie może uruchomić wiele wywołań modeli i podagentów; błędne działanie może generować kolejne wywołania bez wartości; koszt rośnie ze skalą, a bez monitoringu i limitów rachunek może zaskoczyć.
6. Zbiór praktyk / dyscyplina pozwalająca przekształcić działający prototyp w system, który można uruchamiać, mierzyć i któremu można ufać na produkcji.
7. Wybór modeli i dostępu; zarządzanie promptami; monitorowanie i obserwowalność; ewaluacja promptów; kontrola i optymalizacja kosztów; bezpieczeństwo LLM; nadzór i zarządzanie; wdrażanie i CI/CD.
8. Interfejsy użytkownika, backend (serwis + SDK), narzędzia i dane, modele językowe; guardrails znajdują się w backendzie.
9. Zalety: jedna abstrakcja dla wielu dostawców, gotowe funkcje (agenci, szablony promptów, structured output, RAG, pamięć), integracje obserwowalności (np. Langfuse). Wady: dodatkowa warstwa, więcej zależności, częste zmiany API, opóźnione wsparcie nowych funkcji dostawców.

## Powiązania

- Przedmiot: [README](../README.md)
- [OPS07 · praca domowa: Cyber Sentinel](homework/praca-domowa-cyber-sentinel.md) – praca domowa: Cyber Sentinel
- [OPS07 · wykład 2: wybór modelu](../zjazd-02_2026-11-21/konspekt-wybor-modelu-llm.md) – kolejny wykład
- [GENAI02 · wykład 1: krajobraz GenAI](../../02-ASAI-GENAI02-rag-agenci/zjazd-01_2026-11-07/z_01_krajobraz_ai.md) – architektura i obserwowalność (GENAI02)
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#72 Epic: AI observability and evaluation](https://github.com/lukaszFD/cyber-sentinel/issues/72) – elementy LLMOps w projekcie
- Cyber Sentinel [#75 audit attribution: prompt_sha256](https://github.com/lukaszFD/cyber-sentinel/issues/75) – prompt jako ruchomy element: atrybucja wersji
