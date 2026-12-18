# Cyber Sentinel × kurs – analiza powiązań i model wdrożenia

- Przedmiot: ASAI-PROJ09 (materiał wspólny dla wszystkich przedmiotów)
- Data: 2026-12-06
- Projekt: [Cyber Sentinel](https://github.com/lukaszFD/cyber-sentinel) – 41 issues, 11 epików, milestone'y v2.6.0–v2.8.0
- Cel: powiązać notatki z kursu z backlogiem Cyber Sentinel tak, żeby graf w Obsidianie pokazywał, co z kursu jest wdrożone, co nie i dlaczego.

## Kluczowe tezy

- Milestone'y **v2.7.0–v2.8.0** (AI observability, prompt evaluation) to zastosowanie trzech przedmiotów: SEC08, GENAI02 i EVAL05. Jedna praca może być jednocześnie pracą domową, specyfikacją issue i rozdziałem projektu końcowego.
- Graf daje wartość dopiero przy **notatkach-pojęciach**: tabela w `glossary.md` tworzy jeden centralny węzeł zamiast sieci.
- Krawędzie mają być **typowane** (definiuje / wdraża / uzasadnia), a nie dekoracyjne. To zgodne z zasadą „unikaj nadmiaru linków”.
- Notatki epików są **generowane z GitHuba**, nie edytowane ręcznie. GitHub zostaje jedynym źródłem prawdy dla backlogu.

## Stan wyjściowy (2026-12-06)

| Co | Stan | Problem dla grafu |
|---|---|---|
| Linki między notatkami | 41 linków względnych, brak wikilinków | Notatki to wyspy pogrupowane po przedmiotach |
| `glossary.md` | 18 pojęć w jednej tabeli | Jeden węzeł centralny. 8 linków wskazywało na `.docx` (naprawione w fazie 0) |
| Cyber Sentinel w notatkach | [building blocks (INT03)](../03-ASAI-INT03-integracja-enterprise/zjazd-03_2026-12-05/cyber-sentinel-building-blocks.md), [praca domowa (OPS07)](../07-ASAI-OPS07-llmops-monitoring/zjazd-01_2026-11-07/homework/praca-domowa-cyber-sentinel.md) | Brak połączenia z issues |
| Issues Cyber Sentinel | Etykiety `area:` / `type:` / `prio:`, epiki z checklistami, w #72 mapowanie na NIST AI RMF | Brak odniesienia do kursu |
| Widoczność | Oba repozytoria publiczne | Każdy link jest publiczny w obie strony |

## Model powiązań

```mermaid
flowchart LR
    W[Wykład / praca domowa] -- definiuje --> P[Pojęcie]
    E[Epik / issue Cyber Sentinel] -- wdraża --> P
    W -- uzasadnia --> E
    M[Przedmiot: README jako MOC] --> W
    CS[MOC: cyber-sentinel.md] --> E
```

| Typ notatki | Gdzie | Uwagi |
|---|---|---|
| Przedmiot (MOC) | `NN-.../README.md` | Istnieje, dopisać listę zjazdów |
| Wykład / praca domowa | `zjazd-NN_.../*.md` | Istnieje, dostaje frontmatter `pojecia:` |
| Pojęcie | `pojecia/<nazwa>.md` | Nowe, jedna notatka na pojęcie. `glossary.md` zostaje indeksem |
| Epik / milestone Cyber Sentinel | `cyber-sentinel/epiki/<nr>-<slug>.md` | Generowane skryptem z GitHub API. Ręcznie tylko sekcja „Z kursu” |

- **Powiązania tylko między plikami `.md`.** Dokumenty (pdf, docx, pptx, xlsx itd.) są tylko lokalnie i nie trafiają do git; ich treść jest w wersjach `.md` obok, więc linki zawsze wskazują wersję `.md`.
- Linki w treści: zwykłe linki względne `[...](../x.md)`. Działają w Obsidianie i na GitHubie (wikilinki GitHub pokazuje jako tekst).
- Metadane w frontmatter: `pojecia: ["[[Prompt injection]]"]`, `przedmiot:`, `milestone:`. Obsidian Properties pokazuje je w grafie, a core plugin Bases buduje z nich widoki.
- Notatki tylko dla epików i milestone'ów. Pojedyncze issues są w nich listą linków.

## Gdzie jest wartość

| Z kursu | Pojęcie | Issue / epik Cyber Sentinel | Wartość |
|---|---|---|---|
| [SEC08 zaj. 4](../08-ASAI-SEC08-security-governance/zjazd-03_2026-12-06/Zaj_04_slajdy.md): delegacja, zgoda na zapis, wyjątek z terminem; [katalog uprawnień grupy 3](../08-ASAI-SEC08-security-governance/zjazd-03_2026-12-06/homework/08-zaj4-katalog-uprawnien-grupa3.md) | Delegacja (on-behalf-of), wyjątek just-in-time, test po odcięciu | [#104](https://github.com/lukaszFD/cyber-sentinel/issues/104) Vault JIT dla agenta, [#84](https://github.com/lukaszFD/cyber-sentinel/issues/84) inwentaryzacja NHI, [#146](https://github.com/lukaszFD/cyber-sentinel/issues/146) dynamiczni użytkownicy Postgres | ★★★ – dostęp agenta z terminem i odcięcie sprawdzone tym samym tokenem |
| [SEC08 zaj. 3](../08-ASAI-SEC08-security-governance/zjazd-02_2026-11-21/08-zaj03-prezentacja.md): granice zaufania U/D/W, EchoLeak | Egress, exfiltracja dozwolonym kanałem | [#83](https://github.com/lukaszFD/cyber-sentinel/issues/83) egress proxy (intent vs evidence), [#73](https://github.com/lukaszFD/cyber-sentinel/issues/73) | ★★★ – lekcja z EchoLeak przeniesiona na n8n |
| [SEC08 zaj. 2](../08-ASAI-SEC08-security-governance/zjazd-02_2026-11-21/08-zaj02-prezentacja.md): rejestr AI, bramki G0–G4, katalog kontrolek | Rejestr AI, G1, kontrolka z dowodem | [#78](https://github.com/lukaszFD/cyber-sentinel/issues/78) AI inventory i kill criterion, [#84](https://github.com/lukaszFD/cyber-sentinel/issues/84) inwentaryzacja NHI | ★★★ – szablon karty G1 (części C i D) wypełniony dla Cyber Sentinel |
| [GENAI02 PD2](../02-ASAI-GENAI02-rag-agenci/zjazd-02_2026-11-21/homework/scenariusze-testowe.md): testy tak / nie, pass^k, held-out | Eval, golden set, prompt injection | [#80](https://github.com/lukaszFD/cyber-sentinel/issues/80) golden set z injection w CTI, [#81](https://github.com/lukaszFD/cyber-sentinel/issues/81) Prompt Eval replay | ★★★ – metodyka już gotowa |
| [EVAL05 zjazd 2](../05-ASAI-EVAL05-ewaluacja-koszty/zjazd-02_2026-11-21/ASAI-EVAL05_Zjazd02_Prezentacja_2026-11-22.md): system referencyjny, metryka z progiem | Metryka uruchamiająca decyzję | [#76](https://github.com/lukaszFD/cyber-sentinel/issues/76) Verdicts per wersja promptu, [#79](https://github.com/lukaszFD/cyber-sentinel/issues/79) review queue, [#66](https://github.com/lukaszFD/cyber-sentinel/issues/66) | ★★☆ – Deep Recon pełni rolę systemu referencyjnego |
| [OPS07](../07-ASAI-OPS07-llmops-monitoring/zjazd-02_2026-11-21/konspekt-wybor-modelu-llm.md): zarządzanie promptami, koszty, wybór modelu | Wersjonowanie promptów, koszt per wersja | [#75](https://github.com/lukaszFD/cyber-sentinel/issues/75) `prompt_sha256`, [#72](https://github.com/lukaszFD/cyber-sentinel/issues/72) tokeny per `prompt_version` | ★★☆ |
| [SDLC06](../06-ASAI-SDLC06-ai-w-sdlc/zjazd-02_2026-11-21/homework/pracdom-02-odpowiedz.md): shift-left, blueprint, devbox | Shift-left, devbox | [#48](https://github.com/lukaszFD/cyber-sentinel/issues/48), [#60](https://github.com/lukaszFD/cyber-sentinel/issues/60) pre-commit, [#57](https://github.com/lukaszFD/cyber-sentinel/issues/57) CI dla migracji, [#85](https://github.com/lukaszFD/cyber-sentinel/issues/85) | ★★☆ – UAT jako klon Proxmox to odpowiednik devboxa |
| [INT03](../03-ASAI-INT03-integracja-enterprise/zjazd-02_2026-11-21/wyklad-2.md): ADR, ARB, dług AI (CACE) | ADR, CACE | [#48](https://github.com/lukaszFD/cyber-sentinel/issues/48) (`docs/adr/` + STRIDE), [#41](https://github.com/lukaszFD/cyber-sentinel/issues/41) Engram, [#42](https://github.com/lukaszFD/cyber-sentinel/issues/42) | ★★☆ – „jedna zmiana na wersję promptu” chroni przed CACE |
| [PM04](../04-ASAI-PM04-zarzadzanie-projektami/zjazd-01_2026-11-07/Zjazd_01_Prezentacja.md): hipoteza wartości, kryterium stop, build/buy | Kill criterion | [#78](https://github.com/lukaszFD/cyber-sentinel/issues/78), decyzja Langfuse vs Phoenix w [#72](https://github.com/lukaszFD/cyber-sentinel/issues/72) | ★☆☆ |

- **Wykrywanie luk:**
  - pojęcie bez krawędzi „wdraża” to wiedza, której jeszcze nie stosuję,
  - epik bez krawędzi „uzasadnia” to praca bez podbudowy z kursu.
- **Ślad do projektu końcowego:** graf pokazuje, że decyzje architektoniczne wynikają z materiału kursu.
- **Mała wartość:** linkowanie każdego slajdu, synchronizacja zamkniętych issues, drobne poprawki (np. #93).

## Model wdrożenia

| Faza | Zakres | Nakład | Status |
|---|---|---|---|
| 0. Porządek | Linki `.docx` → `.md` w `glossary.md` (żaden link nie wskazuje już pliku lokalnego); `.obsidian/workspace*.json` w `.gitignore`; kontrola linków względnych | ~15 min | ✅ 2026-12-06 |
| 1. Pojęcia | `pojecia/`: 18 pojęć z glossary i nowe (egress, NHI, kill criterion, golden set, EchoLeak, granice zaufania); `glossary.md` jako indeks | ~2 h | ⏳ wymaga zmiany zasady w CLAUDE.md |
| 2. Most do Cyber Sentinel | Skrypt `sync-cyber-sentinel.py` (GitHub API → `cyber-sentinel/epiki/*.md`), który zachowuje sekcję „Z kursu”; MOC `cyber-sentinel.md` | ~2–3 h | ⏳ |
| 3. Frontmatter i widoki | `pojecia:` / `przedmiot:` w notatkach źródłowych; widoki Bases: „pojęcia bez wdrożenia”, „epiki bez uzasadnienia”, „pokrycie milestone'u” | ~2 h | ⏳ edycja istniejących notatek, wymaga zgody |
| 4. Druga strona | Sekcja „Background” w issues z linkiem do notatki; skill `powiazania` proponujący linki po dodaniu notatki | na bieżąco | ⏳ |

Pilot po fazie 0: jeden epik, [#72 AI observability](https://github.com/lukaszFD/cyber-sentinel/issues/72), bo łączy cztery przedmioty (SEC08, GENAI02, EVAL05, OPS07).

## Odniesienie do praktyki w banku

- Ten sam model (pojęcie ↔ kontrolka ↔ zadanie w backlogu ↔ dowód) to ścieżka audytowa: od wymagania regulacyjnego do wdrożonej kontrolki.
- Egress proxy (#83) i inwentaryzacja tożsamości nieludzkich (#84) odpowiadają praktyce PAM/IAM dla kont technicznych: właściciel, zakres, rotacja, log faktycznego użycia.
- Rozdział „intent vs evidence” (log aplikacji vs log proxy) to wzorzec do weryfikacji agentów AI w organizacji.

## Pytania otwarte

- Oba repozytoria są publiczne. Co z notatek kursu (materiały prowadzących, prace grupowe z nazwiskami) może być linkowane z issues?
- Czy `glossary.md` zmienia rolę z tabeli definicji na indeks notatek `pojecia/`? Wymaga to zmiany opisu w CLAUDE.md.
- Czy commitować wspólną konfigurację Obsidiana (`.obsidian/graph.json`, kolory grup), czy cały `.obsidian/` trzymać lokalnie?
- Czy notatki epików trzymać w tym repo, czy w cyber-sentinel (`docs/`)?
