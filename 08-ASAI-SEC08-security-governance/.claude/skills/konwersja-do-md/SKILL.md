---
name: konwersja-do-md
description: Konwertuje każdy wklejony lub dodany do folderu przedmiotu plik inny niż .md (pdf, docx, doc, pptx, ppt, xlsx, xls, odt, odp, ods, rtf) na plik Markdown obok oryginału. Użyj zawsze, gdy użytkownik wkleja, dodaje lub wskazuje taki plik (prezentację, materiał od prowadzącego, pracę domową) albo prosi o konwersję do .md.
---

# Konwersja plików do Markdown

W tym repo do gita trafiają tylko pliki `.md` z treścią. Dokumenty (pdf, docx, pptx, xlsx itd.) są w `.gitignore`,
więc ich treść musi zostać przeniesiona do pliku `.md`, inaczej nie trafi do repozytorium.

## Kiedy

Po każdym wklejonym, dodanym lub wskazanym pliku o rozszerzeniu innym niż `.md`, w szczególności:
`.pdf`, `.docx`, `.doc`, `.pptx`, `.ppt`, `.xlsx`, `.xls`, `.odt`, `.odp`, `.ods`, `.rtf`.

Nie konwertuj kodu ani danych, które mają działać jako pliki (`.py`, `.js`, `.html`, `.css`, `.csv`, `.json`) – one zostają w repo bez zmian.

## Gdzie zapisać wynik

- Ta sama nazwa i ten sam folder co oryginał, tylko rozszerzenie `.md`, np. `wyklad-2.pptx` → `wyklad-2.md`.
- Plik w `materialy/` – zapytaj, czy `.md` ma powstać obok, bo materiały prowadzącego są tylko do odczytu.
- Jeśli `.md` o tej nazwie już istnieje – nie nadpisuj, zapytaj.
- Oryginału nie usuwaj, chyba że użytkownik o to poprosi (i tak jest ignorowany przez gita).

## Jak wyciągnąć treść

Rób to w katalogu tymczasowym (scratchpad), nie w repo. Brakujące biblioteki instaluj w osobnym venv:

```bash
python3 -m venv "$TMP/venv" && "$TMP/venv/bin/pip" -q install python-pptx python-docx openpyxl
```

| Format | Narzędzie |
|---|---|
| `.pptx` | python-pptx (lub skill `pptx` → `scripts/slide_text.py`) – tekst, tabele, notatki prelegenta per slajd |
| `.docx` | python-docx – akapity ze stylami nagłówków, tabele |
| `.pdf` | `pdftotext -layout plik.pdf -`; skany lub strony z diagramami → `pdftoppm -png -r 100` i obejrzyj obrazy |
| `.xlsx` | openpyxl – każdy arkusz jako osobna tabela; formuły zapisz obok wartości, jeśli są istotne |
| `.doc`, `.ppt`, `.xls`, `.odt`, `.odp`, `.ods`, `.rtf` | najpierw `soffice --headless --convert-to docx/pptx/xlsx`, potem jak wyżej |

Obrazy osadzone w pliku (`ppt/media/`, `word/media/`) obejrzyj. Jeśli niosą treść (ulotka, zrzut ekranu, diagram), przepisz ją
tekstem lub w Mermaid. Logotypy i ozdobniki szablonu pomiń.

## Jak ma wyglądać plik .md

- Po polsku, terminy techniczne zostają po angielsku.
- Nagłówek: tytuł, przedmiot / nr wykładu, prowadzący, data – jeśli są w pliku.
- Pod nagłówkiem notka: `> Konwersja pliku <nazwa> do Markdown.`
- Spis treści, gdy dokument ma więcej niż kilka sekcji.
- Struktura według dokumentu: sekcje prezentacji / rozdziały → `##`, slajdy / podrozdziały → `###`.
- Tabele → tabele Markdown; kod, ścieżki, polecenia → bloki kodu z językiem.
- Diagramy (schematy, przepływy, warstwy) → Mermaid bezpośrednio w pliku. Rekonstruuj je z pozycji tekstów i strzałek.
- Linki klikalne, źródła kursywą pod sekcją, której dotyczą.
- Nie dopisuj własnych treści ani interpretacji. Oczywiste błędy w oryginale (zły link, skopiowany tekst, puste „Źródło”)
  zostaw lub pomiń i opisz krótką uwagą w pliku.
- Nie przepisuj danych osobowych ani poufnych, które nie powinny trafić do repo – zapytaj użytkownika.

## Na koniec

1. Sprawdź, czy żaden slajd / strona / arkusz nie został pominięty (porównaj liczbę slajdów lub stron).
2. Sprawdź, czy oryginał jest ignorowany: `git check-ignore -v <plik>`. Jeśli nie – zgłoś to użytkownikowi.
3. W odpowiedzi podaj: ścieżkę nowego pliku, co przepisano z obrazów, co pominięto i jakie błędy znaleziono w oryginale.
4. Nie commituj bez prośby.
