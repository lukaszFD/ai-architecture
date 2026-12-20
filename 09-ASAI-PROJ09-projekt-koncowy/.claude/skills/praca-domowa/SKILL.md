---
name: praca-domowa
description: Przygotowuje pracę domową w folderze homework/ zjazdu (README.md z linkiem do repozytorium) i gotową wiadomość do prowadzącego zapisaną w .tmp/<KOD>_zjazd-<NN>_<data>.md. Użyj zawsze, gdy użytkownik prosi o zrobienie, dokończenie lub poprawienie pracy domowej, albo o wiadomość do prowadzącego.
---

# Praca domowa i wiadomość do prowadzącego

Zasady ogólne są w `.claude/CLAUDE.md` (sekcja „Prace domowe”). Ten skill opisuje, jak je wykonać krok po kroku.

## Gdzie

- Folder: `<NN-KOD-przedmiot>/<zjazd-NN_data>/homework/`, w zjeździe, na którym pracę **zadano**.
- Źródło zadania (prezentacja) leży w `zjazd-NN_<data>/materialy/`, a jego konwersja `.md` w folderze zjazdu. Jeśli konwersji
  jeszcze nie ma, najpierw zrób ją skillem `konwersja-do-md`. W README jako źródło podawaj nazwę oryginału i link względny
  do jego wersji `.md` (np. `../wyklad-2.md`), nigdy do pliku w `materialy/`.

## Linki do repozytorium

Repozytorium: `https://github.com/lukaszFD/ai-architecture`, gałąź `main`. Nigdy nie zostawiaj placeholdera `[LINK]`.

| Co | Wzór linku |
|---|---|
| Folder pracy | `https://github.com/lukaszFD/ai-architecture/tree/main/<przedmiot>/<zjazd>/homework` |
| Plik pracy | `https://github.com/lukaszFD/ai-architecture/blob/main/<przedmiot>/<zjazd>/homework/<plik>` |

- Spacje w nazwach plików w linku zamieniaj na `%20`.
- W treści notatek (`.md` w repo) linkuj względnie do plików `.md`. Linki do GitHuba są tylko w `README.md` pracy (link do folderu) i w wiadomości do prowadzącego.

## README.md pracy

1. Nagłówek: przedmiot, zjazd, prowadzący, źródło zadania (plik i nr slajdu), termin.
2. `Link do repozytorium: <link do folderu homework/>`.
3. Treść zadania w 1–2 zdaniach.
4. Tabela „Do oddania”: plik (link względny) i jedno zdanie, co zawiera.
5. Wnioski i uwagi z przygotowania (np. braki w materiałach prowadzącego).
6. Odniesienie do praktyki w banku i sekcja „Powiązania” (jak w `konwersja-do-md`).

## Wiadomość do prowadzącego

Zapisz w `.tmp/` w katalogu głównym repo (folder jest w `.gitignore`, nie commituj go) i wypisz też w odpowiedzi.

- Nazwa pliku: `<KOD>_zjazd-<NN>_<data>.md`, gdzie `<KOD>` to skrót przedmiotu bez `ASAI-` (`LLM01`, `GENAI02`, `INT03`, `PM04`,
  `EVAL05`, `SDLC06`, `OPS07`, `SEC08`, `PROJ09`), a `zjazd-<NN>_<data>` to dokładna nazwa folderu zjazdu.
  Przykład: `.tmp/OPS07_zjazd-03_2026-12-06.md`.
- Jeśli plik już istnieje (np. druga praca z tego samego zjazdu), nie nadpisuj: dodaj sufiks `_pd<N>` i powiedz o tym.
- Zwykły tekst do wklejenia (bez nagłówków Markdown), dokładnie w tej formie:

```markdown
Dzień dobry,

przesyłam pracę domową z przedmiotu <nazwa> (ASAI-<KOD>), zjazd <N> „<tytuł pracy / zajęć>”, <slajd lub źródło zadania>. <opcjonalnie 1 zdanie o podejściu>
Link do repozytorium: https://github.com/lukaszFD/ai-architecture/tree/main/<przedmiot>/<zjazd>/homework

Zawartość folderu homework/:
- [README.md](https://github.com/lukaszFD/ai-architecture/blob/main/<przedmiot>/<zjazd>/homework/README.md) – opis pracy i tabela plików do oddania.
- [<plik>](https://github.com/lukaszFD/ai-architecture/blob/main/<przedmiot>/<zjazd>/homework/<plik>) – <jedno zdanie, co zawiera>.

<1–2 zdania o najważniejszych uwagach, jeśli są.>

Pozdrawiam,
Łukasz Dejko
```

## Na koniec

1. Sprawdź, że każdy link względny w plikach pracy wskazuje istniejący plik `.md`.
2. Sprawdź, że każdy plik z listy w wiadomości istnieje w `homework/` i że lista obejmuje wszystkie pliki `.md` i kod z tego folderu.
3. Linki do GitHuba działają dopiero po pushu. Przypomnij o tym, jeśli pliki nie są jeszcze w `origin/main`.
4. Nie commituj bez prośby.
