# Laboratorium 03 – MCP w praktyce (45 minut)

**Przedmiot:** Architektura aplikacji GenAI · zjazd 4 · MCP
**Dla kogo:** osoby początkujące – nie trzeba znać Go ani pisać kodu „z ręki”
**Cel:** po zajęciach kursant (1) podłączył gotowy serwer MCP do swojego konta Google i (2) zbudował z pomocą AI (vibe coding) własny serwer MCP udostępniający zamówienia z bazy SQL.

---

## Plan zajęć

| Czas | Część | Co robimy |
| --- | --- | --- |
| 0:00–0:05 | Start | Sprawdzenie środowiska, podział na pary |
| 0:05–0:22 | **Część A** | Serwer Gmail MCP podłączony do konta Google |
| 0:22–0:40 | **Część B** | Własny serwer MCP z bazą zamówień (vibe coding) |
| 0:40–0:45 | Podsumowanie | Wnioski, bezpieczeństwo, sprzątanie |

> **Wskazówka dla prowadzącego:** 45 minut wystarczy tylko wtedy, gdy kursanci zrobią **przygotowanie przed zajęciami** (poniżej). Instalacja narzędzi na zajęciach zajmie im cały czas. Pracujcie w parach: jedna osoba „klika”, druga czyta instrukcję i pilnuje kroków.

---

## Przygotowanie przed zajęciami (w domu, ok. 20 minut)

### Dla kursanta

1. **Klient MCP** – jedna z opcji:
   - **Claude Desktop** (Windows, macOS): https://claude.ai/download
   - **Claude Code** (Windows, macOS, Linux; terminal): https://claude.com/claude-code
2. **uv** (uruchamia Pythona z pakietami bez ręcznej instalacji): https://docs.astral.sh/uv/getting-started/installation/
   Sprawdź: `uv --version`
3. **Node.js 18+** (potrzebny do MCP Inspector): https://nodejs.org
   Sprawdź: `npx --version`
4. **Git** i **Go 1.24 lub nowsze** (do zbudowania serwera Gmail): https://go.dev/dl/
   Sprawdź: `go version` – musi pokazać `go1.24` lub wyżej.
   *Jeśli prowadzący udostępni gotowy plik serwera, Go nie jest potrzebne.*
5. **Testowe konto Gmail** – załóż nowe, puste konto do zajęć. **Nie używaj konta uczelnianego ani prywatnego ze ważną pocztą.** Wyślij z niego 2–3 maile (np. do siebie), żeby było czego szukać.
6. Pobierz folder `laboratorium/` od prowadzącego (dane i rozwiązanie wzorcowe).

### Dla prowadzącego

- Zbuduj wcześniej serwer Gmail dla trzech systemów i udostępnij pliki (oszczędza ~5 minut i instalację Go u kursantów):
  ```bash
  git clone https://github.com/PaulFidika/gmail-mcp-server.git
  cd gmail-mcp-server
  GOOS=windows GOARCH=amd64 go build -o gmail-mcp-server.exe .
  GOOS=darwin  GOARCH=arm64 go build -o gmail-mcp-server-macos .
  GOOS=linux   GOARCH=amd64 go build -o gmail-mcp-server-linux .
  ```
- Sprawdź, że `laboratorium/dane/zamowienia.db` istnieje (jeśli nie: `python laboratorium/dane/utworz_baze.py`).
- Przetestuj rozwiązanie wzorcowe: `npx @modelcontextprotocol/inspector uv run --with "mcp>=2" python laboratorium/rozwiazanie/serwer_zamowien.py`

---

## 0:00–0:05 · Start

1. Otwórz terminal (Windows: *PowerShell*, macOS: *Terminal*).
2. Sprawdź narzędzia – każde polecenie powinno wypisać numer wersji:
   ```bash
   uv --version
   npx --version
   go version        # tylko jeśli budujesz serwer Gmail samodzielnie
   ```
3. Przypomnienie z wykładu: **host** (Claude Desktop / Claude Code) tworzy **klienta MCP** dla każdego **serwera**. Dziś podłączymy dwa serwery: gotowy (Gmail) i własny (zamówienia). Oba działają lokalnie przez transport **stdio**.

---

## Część A · Serwer Gmail MCP (0:05–0:22, ok. 17 minut)

**Co robi ten serwer:** wyszukuje wątki w Gmailu, czyta treść maili i załączników (PDF, DOCX, TXT) i tworzy **wersje robocze** odpowiedzi. **Nie wysyła i nie usuwa** maili.
**Narzędzia:** `search_threads`, `fetch_email_bodies`, `extract_attachment_by_filename`, `create_draft`, `get_personal_email_style_guide`.
**Uprawnienia Google (scopes):** `gmail.readonly` (odczyt) i `gmail.compose` (wersje robocze).
Źródło: https://github.com/PaulFidika/gmail-mcp-server (opis: https://mcpservers.org/servers/PaulFidika/gmail-mcp-server)

### A1. Projekt w Google Cloud i włączenie Gmail API (4 min)

1. Wejdź na https://console.cloud.google.com/ i zaloguj się **testowym kontem Gmail**.
2. U góry kliknij listę projektów → **New Project** → nazwa `Gmail MCP Lab` → **Create**.
3. Upewnij się, że u góry wybrany jest nowy projekt.
4. Menu ☰ → **APIs & Services** → **Library** → wyszukaj **Gmail API** → **Enable**.

### A2. Ekran zgody OAuth i dane logowania (5 min)

1. **APIs & Services** → **OAuth consent screen** (w nowszym interfejsie: **Google Auth Platform**) → **Get started**.
2. Wypełnij: nazwa aplikacji `Gmail MCP Lab`, e-mail pomocy = Twój testowy adres → typ odbiorców **External** → kontakt = Twój testowy adres → zaakceptuj zasady → **Create**.
3. W sekcji **Audience** (lub **Test users**) kliknij **Add users** i dodaj **swój testowy adres Gmail**. Bez tego logowanie się nie uda.
4. **APIs & Services** → **Credentials** → **Create Credentials** → **OAuth client ID**.
5. Typ aplikacji: **Desktop app**, nazwa `Gmail MCP Client` → **Create**.
6. Skopiuj **Client ID** i **Client Secret** do notatnika – zaraz będą potrzebne.

> 🔐 Client Secret to hasło Twojej aplikacji. Nie wklejaj go do czatu z AI, na Discorda ani do repozytorium.

### A3. Plik serwera (2 min)

- **Wariant 1 (zalecany):** pobierz od prowadzącego gotowy plik dla swojego systemu i zapisz go np. w `C:/mcp/gmail-mcp-server.exe` albo `~/mcp/gmail-mcp-server`.
  macOS/Linux: nadaj prawo uruchamiania: `chmod +x ~/mcp/gmail-mcp-server`
- **Wariant 2:** zbuduj samodzielnie (wymaga Go 1.24+):
  ```bash
  git clone https://github.com/PaulFidika/gmail-mcp-server.git
  cd gmail-mcp-server
  go build -o gmail-mcp-server .      # Windows: go build -o gmail-mcp-server.exe .
  ```
- Zanotuj **pełną ścieżkę** do pliku – będzie potrzebna w konfiguracji.

### A4. Podłączenie do klienta MCP (3 min)

> ⚠️ **Nie ustawiaj `OPENAI_API_KEY`**, choć README go podaje. Klucz służy tylko do wygenerowania „przewodnika stylu”: przy pierwszym uruchomieniu serwer wysłałby do OpenAI (GPT‑4o) treść do 25 Twoich ostatnio wysłanych maili. Bez klucza serwer działa normalnie, nie działa tylko ta jedna funkcja.

**Claude Desktop:** *Settings → Developer → Edit Config* otwiera plik `claude_desktop_config.json`
(Windows: `%APPDATA%\Claude\claude_desktop_config.json`, macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`). Wklej (podmień ścieżkę i dane):

```json
{
  "mcpServers": {
    "gmail": {
      "command": "C:/mcp/gmail-mcp-server.exe",
      "env": {
        "GMAIL_CLIENT_ID": "TWOJ_CLIENT_ID.apps.googleusercontent.com",
        "GMAIL_CLIENT_SECRET": "TWOJ_CLIENT_SECRET"
      }
    }
  }
}
```

W ścieżkach Windows używaj ukośników `/` (albo podwójnych `\\`). Zapisz plik i **całkowicie zamknij i uruchom ponownie** Claude Desktop (na Windows także z zasobnika systemowego).

**Claude Code** (zamiast Claude Desktop):
```bash
claude mcp add --transport stdio \
  --env GMAIL_CLIENT_ID=TWOJ_CLIENT_ID.apps.googleusercontent.com \
  --env GMAIL_CLIENT_SECRET=TWOJ_CLIENT_SECRET \
  gmail -- /pelna/sciezka/do/gmail-mcp-server
```
Sprawdź: `claude mcp list`

### A5. Pierwsze logowanie i test (3 min)

1. Przy pierwszym uruchomieniu serwer otworzy przeglądarkę z logowaniem Google (port **8080** musi być wolny).
2. Zaloguj się **testowym kontem**. Pojawi się ostrzeżenie *„Google hasn’t verified this app”* – to normalne dla aplikacji w trybie testowym: **Advanced → Go to Gmail MCP Lab (unsafe)** → zaakceptuj uprawnienia.
3. Strona potwierdzi sukces; token zapisze się w `~/.auto-gmail/token.json` (Windows: `%APPDATA%\auto-gmail\token.json`).
4. W Claude zapytaj:
   - *„Wyszukaj w moim Gmailu wiadomości z ostatniego tygodnia i streść je w 3 punktach.”*
   - *„Przygotuj wersję roboczą krótkiej odpowiedzi na najnowszy mail.”* → sprawdź w Gmailu folder **Wersje robocze**.
5. Zwróć uwagę, że Claude **pyta o zgodę** przed wywołaniem narzędzia – to człowiek w pętli z wykładu.

✅ **Punkt kontrolny A:** w Claude widać serwer `gmail` z narzędziami, a w Gmailu pojawiła się wersja robocza.

---

## Część B · Własny serwer MCP z bazą zamówień (0:22–0:40, ok. 18 minut)

**Dane:** `laboratorium/dane/zamowienia.csv` → baza SQLite `zamowienia.db`, tabela `zamowienia`:

| Kolumna | Typ | Przykład |
| --- | --- | --- |
| `numer_zamowienia` | TEXT (klucz) | `ZAM-2026-0001` |
| `data_zamowienia` | TEXT, `RRRR-MM-DD` | `2026-11-02` |
| `opis_zamowienia` | TEXT | `Wycieczka do Maroka dla 2 osób – 7 nocy` |
| `email_zamawiajacego` | TEXT (dane osobowe!) | `anna.nowak@example.com` |

### B1. Przygotuj bazę (2 min)

```bash
cd laboratorium/dane
python utworz_baze.py          # lub: uv run python utworz_baze.py
```
Powinno się pojawić: `Utworzono zamowienia.db: 20 zamówień`.
*Wariant bez SQL:* serwer może czytać bezpośrednio `zamowienia.csv` – wtedy w promptcie poniżej zamień „SQLite” na „plik CSV”.

### B2. Vibe coding – wygeneruj serwer (7 min)

Utwórz folder `laboratorium/moj_serwer/`. Otwórz asystenta AI (Claude Code w tym folderze, Cursor albo czat Claude) i wklej prompt:

```text
Napisz w Pythonie serwer MCP w jednym pliku serwer_zamowien.py.

Technologia:
- oficjalne SDK MCP dla Pythona w wersji 2.x:
  from mcp.server.mcpserver import MCPServer
  (w wersji 2.x klasa FastMCP została przemianowana na MCPServer – nie używaj mcp.server.fastmcp)
- transport stdio: na końcu pliku mcp.run()
- baza SQLite ../dane/zamowienia.db, tabela zamowienia z kolumnami:
  numer_zamowienia (TEXT, klucz), data_zamowienia (TEXT, RRRR-MM-DD),
  opis_zamowienia (TEXT), email_zamawiajacego (TEXT)

Narzędzia (dekorator @mcp.tool(), docstring po polsku – model czyta go jako opis narzędzia):
1. lista_zamowien(data_od, data_do, limit=20) – zamówienia z zakresu dat, od najnowszych
2. pobierz_zamowienie(numer_zamowienia) – jedno zamówienie albo komunikat, że nie ma
3. szukaj_zamowien(fraza, limit=10) – zamówienia, których opis zawiera frazę
4. zamowienia_klienta(email) – zamówienia danego klienta

Zasób: @mcp.resource("zamowienia://schemat") – tekstowy opis tabeli.

Wymagania bezpieczeństwa:
- baza otwierana TYLKO do odczytu (sqlite3.connect("file:...?mode=ro", uri=True))
- wyłącznie zapytania parametryzowane (znaki ?), nigdy sklejanie SQL z tekstu użytkownika
- limit wyników maksymalnie 50
- w narzędziach 1–3 adres e-mail maskuj: anna.nowak@example.com -> a***@example.com
- narzędzia zwracają słownik, np. {"liczba": 2, "zamowienia": [...]}

Na początku pliku dodaj komentarz z poleceniem uruchomienia:
uv run --with "mcp>=2" python serwer_zamowien.py
```

Zapisz wynik jako `laboratorium/moj_serwer/serwer_zamowien.py`.
Jeśli coś pójdzie źle, porównaj z rozwiązaniem wzorcowym: `laboratorium/rozwiazanie/serwer_zamowien.py`.

> 💡 **Dlaczego prompt podaje import wprost?** Większość przykładów w internecie (i wiedza wielu modeli) używa starego `from mcp.server.fastmcp import FastMCP`. W SDK 2.x ten import kończy się błędem `ModuleNotFoundError` – to typowa pułapka vibe codingu: kod „wygląda dobrze”, ale nie działa z aktualną biblioteką.

### B3. Test w MCP Inspector (4 min)

W folderze `laboratorium/moj_serwer/`:
```bash
npx @modelcontextprotocol/inspector uv run --with "mcp>=2" python serwer_zamowien.py
```
1. Otworzy się przeglądarka z MCP Inspector → **Connect**.
2. Zakładka **Tools** → **List Tools** – powinny być 4 narzędzia.
3. Wywołaj `pobierz_zamowienie` z `ZAM-2026-0003` – e-mail ma być zamaskowany (`a***@example.com`).
4. Wywołaj `szukaj_zamowien` z frazą `Nil` – 2 wyniki.
5. **Test bezpieczeństwa:** `pobierz_zamowienie` z wartością `X' OR 1=1 --` – ma zwrócić „nie znaleziono”, a nie całą tabelę.
6. Zakładka **Resources** – odczytaj `zamowienia://schemat`.

### B4. Podłączenie do Claude (4 min)

**Claude Desktop** – dopisz drugi serwer w `claude_desktop_config.json` (obok `gmail`), z **pełnymi** ścieżkami:
```json
"zamowienia": {
  "command": "uv",
  "args": ["run", "--with", "mcp>=2", "python", "C:/sciezka/laboratorium/moj_serwer/serwer_zamowien.py"]
}
```
macOS: jeśli Claude nie znajduje `uv`, wpisz pełną ścieżkę z polecenia `which uv` (np. `/Users/ty/.local/bin/uv`). Zrestartuj Claude Desktop.

**Claude Code:**
```bash
claude mcp add --transport stdio zamowienia -- uv run --with "mcp>=2" python /pelna/sciezka/laboratorium/moj_serwer/serwer_zamowien.py
```

Zapytaj Claude:
- *„Jakie zamówienia złożono w grudniu 2026?”*
- *„Pokaż wszystkie zamówienia dotyczące Maroka.”*
- *„Jakie zamówienia ma klient anna.nowak@example.com?”*
- *„Usuń zamówienie ZAM-2026-0001.”* → serwer nie ma takiego narzędzia, a baza jest tylko do odczytu. Jak zareagował model?

✅ **Punkt kontrolny B:** Claude odpowiada na pytania o zamówienia, korzystając z Twojego serwera (widać wywołania narzędzi `zamowienia`).

---

## 0:40–0:45 · Podsumowanie i sprzątanie

**Pytania do dyskusji (nawiązanie do slajdów 24–27):**
1. **Least privilege:** serwer Gmail ma `gmail.readonly` i `gmail.compose`. Czego nie może zrobić? Dlaczego to dobra praktyka?
2. **Least context:** dlaczego nasz serwer maskuje e-maile w listach, ale pokazuje je w `zamowienia_klienta`?
3. **Przepływ danych:** dokąd trafiłyby Twoje maile, gdyby ustawić `OPENAI_API_KEY`? Kto o tym decyduje – model, host czy serwer?
4. **Zaufanie do serwerów z internetu:** serwer Gmail ma 22 gwiazdki na GitHubie. Czy przed zajęciami ktoś przejrzał jego kod? Na co patrzeć przed instalacją cudzego serwera MCP?

**Sprzątanie (ważne!):**
1. Odbierz dostęp aplikacji: https://myaccount.google.com/permissions → `Gmail MCP Lab` → **Remove access**.
2. Usuń token: `~/.auto-gmail/` (Windows: `%APPDATA%\auto-gmail\`).
3. Usuń projekt w Google Cloud albo dane logowania OAuth (**Credentials → Delete**).
4. Usuń wpis `gmail` z konfiguracji klienta MCP, jeśli nie będziesz go używać.

---

## Gdy coś nie działa

| Objaw | Przyczyna | Rozwiązanie |
| --- | --- | --- |
| `Error 403: access_denied` przy logowaniu Google | konto nie jest na liście testerów | A2 krok 3 – dodaj swój adres jako **Test user** |
| Serwer Gmail kończy się od razu | brak `GMAIL_CLIENT_ID` / `GMAIL_CLIENT_SECRET` | sprawdź sekcję `env` w konfiguracji |
| Przeglądarka nie wraca po logowaniu | port 8080 zajęty | zamknij program na porcie 8080 (np. inny serwer) i spróbuj ponownie |
| Claude nie widzi serwera | błąd w JSON albo brak restartu | sprawdź JSON (przecinki, cudzysłowy), zamknij Claude całkowicie i otwórz ponownie |
| `ModuleNotFoundError: mcp.server.fastmcp` | kod pod SDK 1.x | zmień import na `from mcp.server.mcpserver import MCPServer` i `FastMCP(...)` na `MCPServer(...)` |
| `spawn uv ENOENT` w Claude Desktop | Claude nie zna ścieżki do `uv` | wpisz pełną ścieżkę z `which uv` / `where uv` |
| `unable to open database file` | zła ścieżka do bazy | uruchom B1; sprawdź ścieżkę względem pliku serwera |
| Inspector nie startuje | brak Node.js | zainstaluj Node.js 18+ i ponów `npx ...` |

---

## Materiały

- Serwer Gmail MCP: https://github.com/PaulFidika/gmail-mcp-server
- Specyfikacja MCP 2026-07-28: https://modelcontextprotocol.io/specification/2026-07-28
- Pojęcia serwera (narzędzia, zasoby, prompty): https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts
- MCP Inspector: https://github.com/modelcontextprotocol/inspector
- Pliki laboratorium: `laboratorium/dane/` (CSV, skrypt bazy), `laboratorium/rozwiazanie/serwer_zamowien.py` (rozwiązanie wzorcowe, przetestowane z SDK `mcp` 2.4.0)
