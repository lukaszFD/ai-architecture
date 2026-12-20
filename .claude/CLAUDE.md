# CLAUDE.md

## Kontekst repozytorium
Notatki, materiały i projekty ze studiów podyplomowych „Architektura AI w Organizacji”:
projektowanie rozwiązań AI w przedsiębiorstwie, wdrożenia, bezpieczeństwo, governance.

Właściciel: Team Lead / senior engineer (automatyzacja, IAM, PAM) w sektorze bankowym.
Perspektywa: praktyczna, enterprise, z naciskiem na bezpieczeństwo i tożsamość (w tym tożsamości agentów AI).

## Struktura
Repo jest podzielone per przedmiot (`NN-<KOD>-<nazwa>/`), a wewnątrz per zjazd:

```
<NN-KOD-przedmiot>/
├── README.md                 # kod, prowadzący, ECTS, powiązania
├── .claude/skills/           # konwersja-do-md, praca-domowa
└── zjazd-01_2026-11-07/      # zjazd-<NN>_<data dnia, w którym przedmiot miał zajęcia>
    ├── materialy/            # oryginały od prowadzącego (pdf, pptx, docx…) – tylko lokalnie (.gitignore), nie edytuj
    ├── <materiał>.md         # konwersja oryginału z materialy/ (ta sama nazwa) – to jest notatka z zajęć
    ├── <notatka>.md          # opcjonalnie własne notatki i ćwiczenia z zajęć
    └── homework/             # praca domowa ZADANA na tym zjeździe (README.md + pliki pracy)
```

- Gdy w folderze zjazdu pojawi się plik pdf, pptx, docx, xlsx itp., przenieś go do `materialy/` i przekonwertuj skillem
  `konwersja-do-md`; `.md` zapisz w folderze zjazdu. Pliki w `homework/` (wypełnione prace, dane testowe) zostają na miejscu,
  a ich `.md` powstaje obok. Na GitHub trafiają tylko pliki `.md` i kod.
- Projekt końcowy (Cyber Sentinel) jest w przedmiocie `09-ASAI-PROJ09`, nie w folderach `projekt/` innych przedmiotów.

- Data w nazwie folderu to dzień zjazdu (sobota albo niedziela), w którym **ten przedmiot** miał zajęcia, więc
  ten sam zjazd może mieć w różnych przedmiotach różną datę (np. `zjazd-03_2026-12-05` w INT03 i `zjazd-03_2026-12-06` w GENAI02).
  Jeśli przedmiot miał zajęcia w oba dni, bierzemy datę soboty. Numer zjazdu `NN` jest zawsze zgodny z harmonogramem.
- Folder zjazdu zakładamy dopiero, gdy przedmiot faktycznie miał zajęcia na tym zjeździe (bez pustych folderów na zapas).
- Homework trafia do zjazdu, na którym został **zadany**, nie oddany.
- `glossary.md` (root) – słownik pojęć (AI governance, MLOps, RAG, agenci itp.)

Przedmioty: `01-ASAI-LLM01` fundamenty LLM · `02-ASAI-GENAI02` RAG/agenci · `03-ASAI-INT03` integracja enterprise ·
`04-ASAI-PM04` zarządzanie projektami · `05-ASAI-EVAL05` ewaluacja i koszty · `06-ASAI-SDLC06` AI w SDLC ·
`07-ASAI-OPS07` LLMOps · `08-ASAI-SEC08` security i governance · `09-ASAI-PROJ09` projekt końcowy.

### Harmonogram zjazdów
| Zjazd | Folder (sobota / niedziela) | Daty |
|---|---|---|
| I | `zjazd-01_2026-11-07` / `zjazd-01_2026-11-08` | 7–8 listopada 2026 |
| II | `zjazd-02_2026-11-21` / `zjazd-02_2026-11-22` | 21–22 listopada 2026 |
| III | `zjazd-03_2026-12-05` / `zjazd-03_2026-12-06` | 5–6 grudnia 2026 |
| IV | `zjazd-04_2026-12-19` / `zjazd-04_2026-12-20` | 19–20 grudnia 2026 |
| V | `zjazd-05_2027-01-09` / `zjazd-05_2027-01-10` | 9–10 stycznia 2027 |
| VI | `zjazd-06_2027-01-23` / `zjazd-06_2027-01-24` | 23–24 stycznia 2027 |
| VII | `zjazd-07_2027-03-06` / `zjazd-07_2027-03-07` | 6–7 marca 2027 (semestr 2) |
| VIII | `zjazd-08_2027-03-20` / `zjazd-08_2027-03-21` | 20–21 marca 2027 |
| IX | `zjazd-09_2027-04-10` / `zjazd-09_2027-04-11` | 10–11 kwietnia 2027 |
| X | `zjazd-10_2027-04-24` / `zjazd-10_2027-04-25` | 24–25 kwietnia 2027 |
| XI | `zjazd-11_2027-05-15` / `zjazd-11_2027-05-16` | 15–16 maja 2027 |
| XII | `zjazd-12_2027-06-05` / `zjazd-12_2027-06-06` | 5–6 czerwca 2027 |

## Zasady pracy
- Notatki piszemy po polsku; terminy techniczne zostawiamy po angielsku (np. RAG, guardrails, ITDR).
- Komentarze w kodzie po angielsku.
- Nie zmieniaj istniejących notatek ani kodu bez pytania – najpierw opisz, co chcesz zmienić i dlaczego.
- Nie refaktoruj kodu bez wyraźnej zgody.
- Nie edytuj plików w `materialy/` (wolno je tylko tam przenosić i czytać przy konwersji).
- Przy nowych pojęciach dopisuj je do `glossary.md` (krótka definicja + link do notatki, w której się pojawiły).
- Unikaj nadmiaru linków w dokumentacji – tylko te, które naprawdę coś wnoszą.
- Preferuj praktyczne, gotowe do użycia rozwiązania zamiast teorii.

## Prace domowe
- Każda praca domowa ma w swoim folderze `homework/` plik `README.md` z opisem zawartości:
  - nagłówek: przedmiot, zjazd, prowadzący, źródło zadania (plik i nr slajdu),
  - treść zadania w 1–2 zdaniach,
  - tabela „Do oddania”: każdy plik lub folder z pracy + jedno krótkie zdanie, co się w nim znajduje,
  - wnioski i uwagi z przygotowania (np. braki w materiałach prowadzącego),
  - link do folderu pracy w repozytorium: `https://github.com/lukaszFD/ai-architecture/tree/main/<przedmiot>/<zjazd>/homework`.
- Praca domowa zawsze zawiera linki do repozytorium (README i wiadomość do prowadzącego), nigdy placeholder `[LINK]`.
- Na koniec generowania pracy domowej przygotuj gotową wiadomość do prowadzącego, zapisz ją w `.tmp/` (folder w `.gitignore`,
  nie trafia do repo) i wypisz ją też w odpowiedzi:
  - nazwa pliku: `<KOD>_zjazd-<NN>_<data>.md`, np. `.tmp/OPS07_zjazd-03_2026-12-06.md` (kod przedmiotu i folder zjazdu),
  - „Dzień dobry,”, jedno zdanie, co przesyłam (przedmiot, nr i tytuł pracy, slajd),
    `Link do repozytorium: <link do folderu homework/ na GitHubie>`,
  - lista zawartości folderu `homework/`: po jednym krótkim zdaniu na plik, każdy plik jako link do GitHuba,
  - 1–2 zdania o najważniejszych uwagach (jeśli są),
  - „Pozdrawiam,” i podpis: Łukasz Dejko.

## Format notatek
Dotyczy notatek pisanych samodzielnie. Konwersje materiałów mają format opisany w skillu `konwersja-do-md`.
- Nagłówek: przedmiot, data, prowadzący.
- Sekcje: Kluczowe tezy / Szczegóły / Odniesienie do praktyki w banku (IAM, compliance, ryzyko) / Pytania otwarte.
- Diagramy w Mermaid, bezpośrednio w pliku .md.

## Git
- Commity małe i opisowe, po polsku, np. `notatki: zjazd 3 – governance modeli`.
- Nie commituj niczego, co zawiera dane firmowe lub poufne.
