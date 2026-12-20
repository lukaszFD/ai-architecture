---
name: konwersja-do-md
description: Konwertuje każdy wklejony lub dodany do folderu przedmiotu plik inny niż .md (pdf, docx, doc, pptx, ppt, xlsx, xls, odt, odp, ods, rtf) na plik Markdown: oryginał materiału z zajęć przenosi do materialy/ (poza gitem), a .md zapisuje w folderze zjazdu. Użyj zawsze, gdy użytkownik wkleja, dodaje lub wskazuje taki plik (prezentację, materiał od prowadzącego, pracę domową) albo prosi o konwersję do .md. Do każdego pliku .md tworzy też powiązania (linki do innych .md) widoczne w grafie Obsidiana, w tym do issues projektu Cyber Sentinel.
---

# Konwersja plików do Markdown

W tym repo do gita trafiają tylko pliki `.md` z treścią. Oryginały od prowadzącego (pdf, docx, pptx, xlsx itd.) leżą
w `zjazd-NN_<data>/materialy/`, który jest w `.gitignore`, więc ich treść musi zostać przeniesiona do pliku `.md`,
inaczej nie trafi do repozytorium.

## Kiedy

Po każdym wklejonym, dodanym lub wskazanym pliku o rozszerzeniu innym niż `.md`, w szczególności:
`.pdf`, `.docx`, `.doc`, `.pptx`, `.ppt`, `.xlsx`, `.xls`, `.odt`, `.odp`, `.ods`, `.rtf`.

Nie konwertuj kodu ani danych, które mają działać jako pliki (`.py`, `.js`, `.html`, `.css`, `.csv`, `.json`) – one zostają w repo bez zmian.

## Gdzie zapisać wynik

Oryginał i wynik leżą w różnych miejscach:

```
zjazd-NN_<data>/
├── materialy/          # oryginały od prowadzącego – tylko lokalnie (.gitignore), nie edytuj
│   └── wyklad-2.pptx
├── wyklad-2.md         # konwersja – ta sama nazwa, folder zjazdu, trafia do gita
└── homework/
```

- **Materiał z zajęć** (prezentacja, konspekt, szablon od prowadzącego):
  1. Jeśli oryginał leży bezpośrednio w folderze zjazdu, najpierw przenieś go do `materialy/` (utwórz folder, jeśli go nie ma).
  2. Wynik zapisz w folderze zjazdu (poziom wyżej niż `materialy/`) pod tą samą nazwą z rozszerzeniem `.md`,
     np. `materialy/wyklad-2.pptx` → `wyklad-2.md`.
- **Plik w `homework/`** (Twoja wypełniona praca, dane testowe, szablon do oddania): zostaje w `homework/`,
  a `.md` powstaje obok niego. Do `materialy/` nie przenoś.
- Nie wiesz, czy to materiał zajęć, czy praca domowa? Zapytaj.
- Nie zapisuj żadnych `.md` w `materialy/`, bo cały folder jest poza gitem.
- Jeśli `.md` o tej nazwie już istnieje, nie nadpisuj, zapytaj.
- Oryginału nie usuwaj, chyba że użytkownik o to poprosi.
- W notce pod nagłówkiem i w odwołaniach podawaj samą nazwę oryginału (`wyklad-2.pptx`), bez linku.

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

## Powiązania (graf w Obsidianie i Cyber Sentinel)

Każdy nowy plik `.md` musi mieć powiązania widoczne w grafie Obsidiana. Mają one pokazać, co z kursu można wdrożyć
w projekcie [Cyber Sentinel](https://github.com/lukaszFD/cyber-sentinel). Model powiązań opisuje notatka
`09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md`.

Zasady linków:

- Linkuj **tylko do plików `.md`** zwykłym linkiem względnym `[tekst](../sciezka/plik.md)`. Nie linkuj do pdf, docx ani pptx,
  bo są tylko lokalnie; ich treść jest w wersji `.md` obok. Nie używaj wikilinków `[[...]]`, bo GitHub ich nie renderuje.
- Linkuj tylko do plików, które istnieją. Po zapisaniu sprawdź każdy link.
- Linki tylko tam, gdzie relacja jest prawdziwa: ta sama koncepcja, kontynuacja tematu albo zastosowanie w Cyber Sentinel.
  Nie dodawaj linków „na zapas”.
- Powiązania dodajesz w nowym pliku. Istniejących notatek nie zmieniasz bez pytania; jeśli link zwrotny ma sens, zaproponuj go.

Na końcu pliku dodaj sekcję:

```markdown
## Powiązania

- Przedmiot: [README](../README.md)
- Pojęcia: [Prompt injection](../../glossary.md) – 1 zdanie, gdzie pojawia się w tym materiale
- Inne przedmioty: [SEC08 zaj. 3](../../08-.../08-zaj03-prezentacja.md) – co łączy oba materiały
- Cyber Sentinel: [analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md);
  issue [#83 egress proxy](https://github.com/lukaszFD/cyber-sentinel/issues/83) – co z materiału można wdrożyć
```

Jak znaleźć powiązania:

1. **Pojęcia:** porównaj treść z `glossary.md`. Nowe pojęcia zaproponuj do słownika (definicja i link do tego pliku `.md`).
2. **Inne przedmioty:** wyszukaj kluczowe pojęcia (`grep -ril` po plikach `*.md` w repo) i wybierz najwyżej kilka najmocniejszych powiązań.
3. **Cyber Sentinel:** pobierz otwarte issues (`curl -s "https://api.github.com/repos/lukaszFD/cyber-sentinel/issues?state=open&per_page=100"`)
   i wskaż te, które materiał uzasadnia lub pomaga wdrożyć. Podaj numer, tytuł i jedno zdanie „co wdrożyć”. Jeśli
   nic nie pasuje, napisz „brak powiązań z Cyber Sentinel”, nie wymyślaj.
4. W odpowiedzi wypisz propozycje: nowe pojęcia do słownika, linki zwrotne w istniejących notatkach, wiersze do tabeli
   „Gdzie jest wartość” w `cyber-sentinel-powiazania.md`.

## Na koniec

1. Sprawdź, czy żaden slajd / strona / arkusz nie został pominięty (porównaj liczbę slajdów lub stron).
2. Sprawdź, czy oryginał leży w `materialy/` (materiał zajęć) albo w `homework/` i czy jest ignorowany:
   `git check-ignore -v <plik>`. Jeśli nie jest ignorowany, zgłoś to użytkownikowi.
3. Sprawdź, czy sekcja „Powiązania” istnieje i czy każdy link względny wskazuje istniejący plik `.md`.
4. W odpowiedzi podaj: ścieżkę nowego pliku, powiązania (w tym z Cyber Sentinel), co przepisano z obrazów, co pominięto i jakie błędy znaleziono w oryginale.
5. Nie commituj bez prośby.
6. Jeśli prezentacja zadaje pracę domową i użytkownik prosi o jej zrobienie, dalej użyj skilla `praca-domowa`
   (README z linkiem do repozytorium i wiadomość do prowadzącego w `.tmp/`).
