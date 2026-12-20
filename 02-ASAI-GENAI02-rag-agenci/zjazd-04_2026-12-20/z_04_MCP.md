# MCP – Model Context Protocol

Przedmiot 02 · wykład 4 – Architektura aplikacji GenAI: RAG, agenci, tool use, orkiestracja
Prowadzący: Dariusz Bielawski · niedziela, 20 grudnia 2026, zjazd 4

> Konwersja pliku z_04_MCP.pptx do Markdown.

## Spis treści

1. [Organizacja zajęć](#01--organizacja-zajęć)
2. [Co to jest MCP](#01--co-to-jest-mcp)
3. [Architektura MCP](#02--architektura-mcp)
4. [Funkcjonalności serwera MCP](#03--funkcjonalności-serwera-mcp)
5. [Podstawy protokołu MCP](#04--podstawy-protokołu-mcp)
6. [Funkcjonalności klienta MCP](#05--funkcjonalności-klienta-mcp)
7. [Wymagania dla MCP na produkcji](#06--wymagania-dla-mcp-na-produkcji)
8. [Laboratorium](#07--laboratorium)
9. [Praca domowa](#08--praca-domowa)
10. [Materiały](#09--materiały-załączniki)
11. [Uwagi do materiału](#uwagi-do-materiału)

## 01 · Organizacja zajęć

### Plan zajęć (slajd 2)

| Data | Temat |
|---|---|
| 08.11 | Krajobraz systemów GenAI – definicja pojęć |
| 22.11 | Narzędzia i otoczenie LLM |
| 06.12 | Architektura agentów AI |
| 20.12 | Grafy wiedzy i bazy wiedzy |
| 10.01 | RAG (Retrieval-Augmented Generation) |
| 07.03 | RAG i systemy AI w środowiskach produkcyjnych |
| 21.03 | Orkiestracja, workflowy, routing i kaskadowanie modeli |
| 11.04 | Antywzorce i wyzwania dla zespołów |
| 25.04 | Tematy własne – AI w produkcji |

**Zaliczenie**

- Semestr 1: uczestnictwo w zajęciach – 80% zajęć; zrealizowane prace domowe: 100% – b. dobry, 80% – dobry, 60% – dostateczny, < 60% – niezaliczone.
- Semestr 2: uczestnictwo w zajęciach – 80% zajęć; zaliczenie projektu końcowego – więcej: kierownik studiów.

### Czym będziemy się zajmowali (slajd 3)

**Czyli:** jak wbudować AI / LLM / LRM w narzędzia organizacji. Rośniemy z biznesem i dodajemy aplikacje. Zastanawiamy się, jak je zaprojektować, jak ocenić ich jakość i jak dobrać właściwe narzędzia. Aby je ocenić, rozumiemy, jak są zbudowane narzędzia AI.

**Co zbudujemy:** zaczniemy od kodowania (!?) – zróbmy ankietę. Może agent zaplanuje wycieczkę. Travel Concierge – jak zautomatyzować obsługę pytań i oczekiwań. Brakuje nam aktualnych informacji: baza wiedzy naszej firmy, RAG. Czy to ma sens – system oceny jakości Concierge.

Na slajdzie jest ulotka klienta (ta sama co na slajdzie 32):

> **Biuro Podróży Wielbłądex – „Afryka szyta na miarę”.** Spersonalizowane wyprawy dla małych grup do 10 osób z polskojęzycznym pilotem. Ty mówisz, o czym marzysz, a my układamy trasę, tempo i noclegi pod Ciebie.
>
> | Wycieczka | Region | Opis |
> |---|---|---|
> | Rowerem przez Afrykę | cały kontynent | Szutrowe drogi, wioski i horyzont bez końca. Dystans dobieramy do kondycji grupy, a bagaż jedzie za Wami autem. |
> | Z plecakiem w Serengeti | Tanzania | Piesze trasy z rangerem, noce w obozach pod gwiazdami i Wielka Migracja widziana z bliska, a nie zza szyby. |
> | Afryka w obiektywie | Park Krugera, RPA | Fotosafari z fotografem-przewodnikiem: Wielka Piątka o złotej godzinie, warsztaty w terenie i wieczorne omawianie zdjęć. |
> | Afryka codziennie | Masai Mara, Kenia | Dzień razem z Masajami: targ, wypas bydła, wspólne gotowanie. Afryka bez filtra i bez pośpiechu. |
>
> **Nowość: Travel Concierge** – osobisty asystent przed wyjazdem, w trakcie i po powrocie: wizy, szczepienia i ubezpieczenie; loty, transfery i bagaż sprzętowy; rezerwacje i niespodzianki; kontakt 24/7: telefon i WhatsApp. Dedykowana strona: concierge.wielbladex.pl.
>
> „Zaprojektujmy Twoją wyprawę, resztą zajmie się Concierge” · www.wielbladex.pl · tel. 600 000 000 · bezpłatna konsultacja trasy, online lub w biurze.

### Plan na dzisiaj i zasady (slajd 4)

01 Co to jest MCP · 02 Architektura MCP · 03 Funkcjonalności serwera MCP · 04 Podstawy protokołu MCP · 05 Funkcjonalności klienta · 06 Wymagania dla produkcji · 07 Laboratorium · 08 Praca domowa.

Zasady: jestem dla Was, nie odwrotnie; pytajcie, kiedy chcecie; dyskusje – zawsze, ale z szacunkiem dla wszystkich; nie znam odpowiedzi na wszystkie pytania, ale wrócę z wyjaśnieniami; pytajcie dodatkowo na Discordzie (odpowiedź zwykle późnym wieczorem, nie zawsze w ciągu 1 dnia).

## 01 · Co to jest MCP

*Definicja protokołu, kiedy używać MCP (slajd 5).*

### Czym jest MCP (slajd 6)

- **Otwarty standard** – MCP to otwarty (open source) sposób łączenia aplikacji AI, np. Claude lub ChatGPT, z systemami zewnętrznymi.
- **Serwer MCP** – program, który przez protokół udostępnia aplikacji AI kontekst i możliwości: źródła danych (pliki, bazy danych), narzędzia (wyszukiwarki, kalkulatory) i workflowy (gotowe prompty).
- **Kontrakt zamiast wtyczki** – serwer opisuje, jakie narzędzia ma, jakie są ich wejścia i wyjścia oraz jak je wywołać. Agent je odkrywa i wywołuje przez wspólny interfejs.
- Model nie integruje się bezpośrednio z usługami – integracja idzie przez neutralny protokół.
- **Efekt** – wymiana modelu, hosta lub narzędzi nie wymaga przepisywania warstwy integracyjnej; mniejsze ryzyko vendor lock-in.

```mermaid
flowchart LR
  subgraph APP["APLIKACJE AI – hosty MCP (korzystają z kontekstu i narzędzi)"]
    A1["Interfejsy czatu<br/>Claude Desktop, LibreChat"]
    A2["IDE i edytory kodu<br/>Claude Code, Goose"]
    A3["Inne aplikacje AI<br/>Sire, Superinterface"]
  end
  P{{"PROTOKÓŁ MCP<br/>ustandaryzowany, otwarty standard"}}
  subgraph SRV["DANE I NARZĘDZIA – serwery MCP (udostępniają dane i akcje)"]
    S1["Dane i systemy plików<br/>PostgreSQL, SQLite, GDrive"]
    S2["Narzędzia deweloperskie<br/>Git, Sentry itp."]
    S3["Narzędzia produktywności<br/>Slack, Google Maps itp."]
  end
  APP <-->|"dwukierunkowy przepływ danych"| P <--> SRV
```

**Analogia (modelcontextprotocol.io):** MCP jest dla aplikacji AI tym, czym port USB-C dla urządzeń: jednym standardowym sposobem podłączania do systemów zewnętrznych. Dla starszych: odpowiednik ODBC dla baz danych.

*Źródła: [What is the Model Context Protocol?](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) · [cognity.pl – MCP w praktyce](https://www.cognity.pl/mcp-model-context-protocol-w-praktyce-jak-podpiac-narzedzia-do-agentow-bez-vendor-lock-in) (Czym jest MCP)*

### Kiedy warto stosować MCP (slajd 7)

**Dlaczego MCP ma znaczenie** – korzyści zależą od miejsca w ekosystemie:

| # | Kto | Korzyść |
|---|---|---|
| 1 | Deweloperzy (developers) | Krótszy czas i mniejsza złożoność budowy aplikacji AI lub agenta – i integracji z nimi. |
| 2 | Aplikacje AI i agenci (AI applications, agents) | Dostęp do ekosystemu źródeł danych, narzędzi i aplikacji: większe możliwości i lepsze doświadczenie użytkownika. |
| 3 | Użytkownicy końcowi (end-users) | Bardziej użyteczni asystenci AI, którzy sięgają do danych użytkownika i w razie potrzeby działają w jego imieniu. |

**Kiedy MCP ma szczególny sens** – gdy agent ma działać produkcyjnie, a nie tylko jako demo:

1. **Wiele systemów** – agent korzysta z kilku źródeł danych i kilku aplikacji biznesowych.
2. **Zmiana dostawcy modelu** – spodziewasz się zmiany modelu albo chcesz zachować elastyczność negocjacyjną.
3. **Wspólne narzędzia** – te same narzędzia mają być udostępniane spójnie wielu agentom i aplikacjom.
4. **Zdefiniowane integracje** – łatwe w utrzymaniu, audytowalne, z możliwością ograniczania zakresu dostępu.

*Źródła: [What is MCP? – Why does MCP matter?](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) · [cognity.pl – Kiedy MCP ma szczególny sens](https://www.cognity.pl/mcp-model-context-protocol-w-praktyce-jak-podpiac-narzedzia-do-agentow-bez-vendor-lock-in)*

## 02 · Architektura MCP

*Bloki / komponenty, warstwy (slajd 8).*

### Architektura MCP (slajd 9)

**Komponenty główne (specyfikacja MCP · core components):**

```mermaid
flowchart LR
  subgraph LOCAL["MASZYNA LOKALNA"]
    subgraph HOSTP["PROCES APLIKACJI HOSTA"]
      H["HOST"] --> K1["Klient 1"] & K2["Klient 2"] & K3["Klient 3"]
    end
    K1 --> S1["Serwer 1<br/>pliki i Git"] --> RA[("Zasób lokalny A")]
    K2 --> S2["Serwer 2<br/>baza danych"] --> RB[("Zasób lokalny B")]
  end
  subgraph NET["INTERNET"]
    S3["Serwer 3<br/>zewnętrzne API"] --> RC[("Zasób zdalny C")]
  end
  K3 --> S3
```

Host tworzy osobnego klienta dla każdego serwera i nim zarządza. Serwery działają lokalnie (pliki, Git, baza danych) albo zdalnie w internecie (zewnętrzne API) i korzystają z własnych zasobów.

**Pojęcia MCP · uczestnicy (concepts of MCP):**

```mermaid
flowchart TB
  HOST["HOST MCP – aplikacja AI"] --> C1["Klient MCP 1"] & C2["Klient MCP 2"] & C3["Klient MCP 3"] & C4["Klient MCP 4"]
  C1 -->|"dedykowane połączenie"| SA["Serwer MCP A – lokalny<br/>np. system plików"]
  C2 -->|"dedykowane połączenie"| SB["Serwer MCP B – lokalny<br/>np. baza danych"]
  C3 -->|"dedykowane połączenie"| SC["Serwer MCP C – zdalny<br/>np. Sentry"]
  C4 -->|"dedykowane połączenie"| SC
```

Host MCP (aplikacja AI, np. Claude Code lub VS Code) tworzy jednego klienta MCP na każdy serwer; każdy klient utrzymuje dedykowane połączenie. Serwer lokalny (stdio) zwykle obsługuje jednego klienta, zdalny (Streamable HTTP) – wielu.

*Źródła: [specification/2026-07-28/architecture (Core Components)](https://modelcontextprotocol.io/specification/2026-07-28/architecture) · [learn/architecture (Concepts of MCP)](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture)*

### Komponenty MCP (slajd 10)

| Host (host process) – kontener i koordynator | Klient (client) – tworzony przez hosta, rozmawia z jednym serwerem | Serwer (server) – dostarcza wyspecjalizowany kontekst i możliwości |
|---|---|---|
| tworzy wiele instancji klientów i nimi zarządza | komunikuje się z dokładnie jednym serwerem | udostępnia zasoby, narzędzia i prompty przez prymitywy MCP |
| kontroluje uprawnienia połączeń klientów i ich cykl życia | do każdego żądania dołącza wersję protokołu i możliwości (capabilities) | działa niezależnie, ma wąsko określoną odpowiedzialność |
| egzekwuje polityki bezpieczeństwa i wymagania zgody | przekazuje komunikaty protokołu w obu kierunkach | prosi klienta o dane wejściowe (np. elicitation) przez `InputRequiredResult` w odpowiedzi |
| obsługuje decyzje użytkownika o autoryzacji | zarządza subskrypcjami i powiadomieniami | musi przestrzegać ograniczeń bezpieczeństwa |
| koordynuje integrację z AI/LLM | pilnuje granic bezpieczeństwa między serwerami | może być procesem lokalnym lub usługą zdalną |
| agreguje kontekst z wielu klientów | | |

**Relacja host · klient · serwer:** host tworzy wielu klientów i nimi zarządza; każdy klient ma relację 1:1 z jednym serwerem. Sampling i roots są od wersji 2026-07-28 wycofywane (deprecated).

*Źródło: [specification/2026-07-28/architecture (Host, Clients, Servers)](https://modelcontextprotocol.io/specification/2026-07-28/architecture)*

### Warstwy MCP (slajd 11)

```mermaid
flowchart TB
  subgraph T["WARSTWA TRANSPORTU – zewnętrzna"]
    subgraph D["WARSTWA DANYCH – wewnętrzna<br/>JSON-RPC 2.0: komunikaty, prymitywy, odkrywanie"]
    end
    X1["stdio"] ~~~ X2["Streamable HTTP"] ~~~ X3["autoryzacja"]
  end
```

**Warstwa danych (data layer)** – protokół wymiany oparty na JSON-RPC 2.0, definiuje strukturę i znaczenie komunikatów:

- **Odkrywanie** – klient pyta serwer o wersje protokołu, możliwości i tożsamość (`server/discover`).
- **Funkcje serwera** – narzędzia (akcje AI), zasoby (dane kontekstowe), prompty (szablony interakcji).
- **Funkcje klienta** – serwer może poprosić użytkownika o dane (elicitation).
- **Funkcje pomocnicze** – powiadomienia w czasie rzeczywistym, postęp długich operacji.

**Warstwa transportu (transport layer)** – zarządza kanałami komunikacji i uwierzytelnianiem między klientem a serwerem:

- **Połączenie** – nawiązanie zależne od transportu, ramkowanie komunikatów, bezpieczna komunikacja.
- **Abstrakcja** – ten sam format JSON-RPC 2.0 w każdym mechanizmie transportu.
- **Dwa mechanizmy** – stdio i Streamable HTTP:

| Mechanizm | Jak działa | Gdzie i dla kogo | Wydajność i uwierzytelnianie |
|---|---|---|---|
| stdio (stdio transport) | Standardowe strumienie wejścia/wyjścia – bezpośrednia komunikacja między procesami. | Procesy lokalne na tej samej maszynie; serwer lokalny zwykle obsługuje jednego klienta (np. serwer systemu plików). | Optymalna wydajność – brak narzutu sieciowego. |
| Streamable HTTP | HTTP POST dla komunikatów klient → serwer; opcjonalnie Server-Sent Events (SSE) do strumieniowania. | Komunikacja ze zdalnym serwerem; serwer zdalny zwykle obsługuje wielu klientów (np. serwer MCP Sentry). | Standardowe metody HTTP: tokeny bearer, klucze API, własne nagłówki. MCP zaleca OAuth do uzyskania tokenów. |

*Źródła: [learn/architecture (Layers)](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) · [specification/2026-07-28/architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture)*

### Pryncypia projektowe (slajd 12)

| 01 · Prostota | 02 · Kompozycja | 03 · Izolacja | 04 · Rozwój |
|---|---|---|---|
| Serwery mają być bardzo łatwe w budowie | Serwery mają się łatwo łączyć ze sobą | Serwer nie widzi całej rozmowy ani innych serwerów | Funkcje serwerów i klientów można dodawać stopniowo |
| złożoną orkiestrację przejmuje aplikacja hosta | każdy serwer dostarcza wąską funkcjonalność, w izolacji | serwer dostaje tylko niezbędny kontekst | rdzeń protokołu zawiera minimum wymaganych funkcji |
| serwer skupia się na konkretnych, dobrze określonych możliwościach | wiele serwerów można płynnie łączyć | pełna historia rozmowy zostaje w hoście | dodatkowe możliwości są negocjowane w razie potrzeby |
| proste interfejsy ograniczają koszt implementacji | wspólny protokół zapewnia interoperacyjność | każdy serwer jest odizolowany od pozostałych | serwery i klienci rozwijają się niezależnie |
| wyraźny podział odpowiedzialności ułatwia utrzymanie kodu | modułowa budowa ułatwia rozbudowę | interakcje między serwerami kontroluje host | protokół zaprojektowano z myślą o rozszerzalności |
| | | proces hosta egzekwuje granice bezpieczeństwa | zachowana jest zgodność wsteczna |

**Idea przewodnia (design principles):** złożoność zostaje w hoście; serwery są proste, odizolowane i łatwo się łączą, a protokół rośnie przez negocjację możliwości bez utraty zgodności.

*Źródło: [specification/2026-07-28/architecture (Design Principles)](https://modelcontextprotocol.io/specification/2026-07-28/architecture)*

## 03 · Funkcjonalności serwera MCP

*Funkcjonalności serwera, warstwy komunikacji (slajd 13).*

### Funkcjonalności serwera MCP (slajd 14)

```mermaid
flowchart LR
  S["PROGRAM<br/>Serwer MCP<br/>udostępnia możliwości"] --> P["Prompty (prompts)<br/>gotowe szablony lub instrukcje,<br/>które prowadzą interakcję z modelem"]
  S --> R["Zasoby (resources)<br/>ustrukturyzowane dane lub treści,<br/>które dają modelowi dodatkowy kontekst"]
  S --> T["Narzędzia (tools)<br/>wykonywalne funkcje, dzięki którym model<br/>wykonuje akcje lub pobiera informacje"]
```

Prymitywy serwera – elementy budujące kontekst dla modelu. Przykłady typowych serwerów MCP: system plików, baza danych, GitHub, Slack, kalendarz.

**Jak działa serwer.** Serwer dostarcza podstawowe elementy (prymitywy), które dodają kontekst modelom językowym i umożliwiają interakcję klienta, serwera i modelu.

- **Narzędzia** – odkrywanie i wywołanie: `tools/list`, `tools/call`; mogą wymagać zgody użytkownika.
- **Zasoby** – każdy ma unikalny URI; `resources/list`, `resources/read`, szablony URI z parametrami, nasłuch zmian.
- **Prompty** – wywoływane jawnie przez użytkownika: `prompts/list`, `prompts/get`.
- Podpowiedzi argumentów dla zasobów i promptów: `completion/complete`.
- Każde żądanie niesie w `_meta` wersję protokołu i możliwości klienta.

**Definicja (modelcontextprotocol.io):** serwery MCP to programy, które udostępniają aplikacjom AI określone możliwości przez ustandaryzowane interfejsy protokołu.

*Źródła: [specification/2026-07-28/server (Overview)](https://modelcontextprotocol.io/specification/2026-07-28/server) · [learn/server-concepts](https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts)*

### Odpowiedzialności (slajd 15)

| Prymityw | Czym jest | Przykłady | Kto kontroluje | Opis | Przykłady (specyfikacja) |
|---|---|---|---|---|---|
| Narzędzia / tools | Funkcje, które LLM może aktywnie wywoływać; sam decyduje, kiedy ich użyć, na podstawie próśb użytkownika. Mogą zapisywać do baz danych, wywoływać zewnętrzne API, modyfikować pliki lub uruchamiać inną logikę. | Wyszukaj loty / Wyślij wiadomość / Utwórz wydarzenie w kalendarzu | Model (model-controlled) | Funkcje udostępnione LLM do wykonywania akcji | żądania API POST, zapis plików |
| Zasoby / resources | Pasywne źródła danych dające dostęp tylko do odczytu, jako kontekst – np. zawartość plików, schematy baz danych, dokumentacja API. | Pobierz dokumenty / Przeszukaj bazę wiedzy / Odczytaj kalendarz | Aplikacja (application-controlled) | Dane kontekstowe dołączane i zarządzane przez klienta | zawartość plików, historia git |
| Prompty / prompts | Gotowe szablony instrukcji, które każą modelowi pracować z określonymi narzędziami i zasobami. | Zaplanuj urlop / Podsumuj moje spotkania / Napisz e-mail | Użytkownik (user-controlled) | Interaktywne szablony wywoływane wyborem użytkownika | polecenia slash (/), opcje menu |

Kolumny „Czym jest” i „Przykłady” pochodzą z core server features (learn/server-concepts), a „Kto kontroluje”, „Opis” i ostatnia kolumna – z hierarchii kontroli w specyfikacji.

**Kto decyduje o użyciu:** użytkownik wybiera prompt → aplikacja dobiera i dołącza zasoby → model sam wywołuje narzędzia. Nad narzędziami czuwa człowiek: zgoda na wykonanie, uprawnienia, log wywołań.

*Źródła: [learn/server-concepts (Core Server Features)](https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts) · [specification/2026-07-28/server (hierarchia kontroli prymitywów)](https://modelcontextprotocol.io/specification/2026-07-28/server)*

## 04 · Podstawy protokołu MCP

*Request, response, `_meta` (slajd 16).*

### Komunikaty JSON-RPC 2.0 (slajd 17)

**Żądanie (request · klient → serwer)** – rozpoczyna operację: `jsonrpc`, `id`, `method`, opcjonalnie `params`. `id` – tekst lub liczba, nigdy `null`; unikalne wśród żądań bez odpowiedzi. `_meta` w `params` – wersja protokołu i możliwości klienta w każdym żądaniu.

```json
{
  "jsonrpc": "2.0", "id": 2,
  "method": "tools/call",
  "params": {
    "name": "get_weather",
    "arguments": { "location": "New York" },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": { "name": "ExampleClient", "version": "1.0.0" },
      "io.modelcontextprotocol/clientCapabilities": {}
    }
  }
}
```

**Odpowiedź (response · serwer → klient)** – to samo `id` co w żądaniu; sukces w polu `result`, porażka w polu `error`. `result.resultType` – `complete` (gotowy wynik) lub `input_required` (potrzebne dane od klienta). Brak `resultType` klient traktuje jak `complete` (zgodność wstecz).

```json
{
  "jsonrpc": "2.0", "id": 2,
  "result": {
    "resultType": "complete",
    "content": [
      { "type": "text",
        "text": "Current weather in New York:\nTemperature: 72°F\nConditions: Partly cloudy" }
    ],
    "isError": false
  }
}
```

**Powiadomienie (notification · jednokierunkowe)** – bez `id`, odbiorca nie odpowiada. Przykłady: postęp długiej operacji, zmiany zasobów w subskrypcji. Przez HTTP serwer potwierdza je statusem `202 Accepted` bez treści.

*Źródło: [specification/2026-07-28/basic (Messages, General fields: _meta)](https://modelcontextprotocol.io/specification/2026-07-28/basic) · przykład: [server/tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)*

### Odpowiedzi, błędy i wzorce komunikacji (slajd 18)

**Odpowiedź z błędem** (`error`: `code`, `message`, `data`):

```json
{
  "jsonrpc": "2.0", "id": 1,
  "error": {
    "code": -32022,
    "message": "Unsupported protocol version",
    "data": { "supported": ["2026-07-28", "2025-11-25"],
              "requested": "1900-01-01" }
  }
}
```

| Kod | Nazwa | Znaczenie |
|---|---|---|
| -32700, -32600…-32603 | standard JSON-RPC | ogólne błędy, np. -32601 nieznana metoda, -32602 błędne parametry |
| -32000…-32019 | zakres historyczny | nie przydzielać nowych kodów (legacy) |
| -32020 | HeaderMismatch | nagłówki HTTP niezgodne z treścią żądania |
| -32021 | MissingRequiredClientCapability | brak wymaganej możliwości klienta |
| -32022 | UnsupportedProtocolVersion | nieobsługiwana wersja protokołu |

**`resultType` – pole wymagane w każdym `result`:**

- `complete` – żądanie zakończone, `result` zawiera ostateczną treść.
- `input_required` – żądanie niedokończone; serwer zwraca `InputRequiredResult` i czeka na dane od klienta (np. elicitation).
- Nieznany `resultType` klient traktuje jako błędny; rozszerzenia mogą dodawać własne wartości.

**Wzorce komunikacji (message patterns):**

1. Żądanie – odpowiedź: serwer odpowiada wynikiem albo błędem.
2. Wiele rund (MRTR): serwer potrzebuje dodatkowych danych od klienta, np. elicitation.
3. Subskrypcja i powiadomienia: klient subskrybuje strumień powiadomień (`subscriptions/listen`).

*Źródło: [specification/2026-07-28/basic (Responses, ResultType, Error Codes, Message Patterns)](https://modelcontextprotocol.io/specification/2026-07-28/basic) · przykład błędu: [basic/versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)*

### Bezstanowość i pola `_meta` (slajd 19)

**Bezstanowość (statelessness):**

- **Każde żądanie jest samowystarczalne** – niesie wszystko, co potrzebne do jego obsługi.
- **Serwer nie wnioskuje z poprzednich żądań** – wersja, możliwości i tożsamość klienta są w `_meta`.
- **Połączenie to nie sesja** – proces stdio ani połączenie HTTP nie oznaczają ciągłości rozmowy.
- **Stan między żądaniami tylko jawnie** – np. długie zadania przez identyfikator w każdym żądaniu.

**Pola `_meta` (per-request / per-response protocol fields):**

| Klucz `_meta` | Wymagane | Opis |
|---|---|---|
| `io.modelcontextprotocol/protocolVersion` | tak | wersja protokołu żądania, np. 2026-07-28 |
| `io.modelcontextprotocol/clientCapabilities` | tak | możliwości klienta istotne dla żądania |
| `io.modelcontextprotocol/clientInfo` | nie* | nazwa i wersja klienta (*zalecane w każdym żądaniu) |
| `io.modelcontextprotocol/logLevel` | nie | minimalny poziom logów dla żądania |
| `io.modelcontextprotocol/serverInfo` | w odp. | nazwa i wersja serwera – w `_meta` każdego `result` |

Brak wymaganego pola → błąd -32602 (HTTP 400). Brak możliwości klienta → -32021 z `data.requiredCapabilities`.

**Uwaga · bezpieczeństwo:** `clientInfo` i `serverInfo` są deklaracjami bez weryfikacji – służą do wyświetlania, logów i debugowania, nie do decyzji bezpieczeństwa.

*Źródło: [specification/2026-07-28/basic (Statelessness, _meta)](https://modelcontextprotocol.io/specification/2026-07-28/basic)*

### Wywołania przez HTTP – przykłady curl (slajd 20)

**1 · Odkrycie serwera** – `server/discover`, zamiast sesji i handshake:

```bash
curl -X POST https://example.com/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc": "2.0", "id": "discover-1", "method": "server/discover",
       "params": {"_meta": {
         "io.modelcontextprotocol/protocolVersion": "2026-07-28",
         "io.modelcontextprotocol/clientCapabilities": {}}}}'
```

Odpowiedź – wersje, możliwości, `serverInfo`:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{ "jsonrpc": "2.0", "id": "discover-1",
  "result": {
    "resultType": "complete",
    "supportedVersions": ["2026-07-28"],
    "capabilities": { "tools": {}, "resources": {} },
    "_meta": {
      "io.modelcontextprotocol/serverInfo":
        { "name": "ExampleServer", "version": "1.0.0" } },
    "instructions": "This server provides weather and resource utilities.",
    "ttlMs": 3600000, "cacheScope": "public" } }
```

**2 · Wywołanie narzędzia** – `tools/call`, `Mcp-Name` = `params.name`:

```bash
curl -X POST https://example.com/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get_weather" \
  -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/call",
       "params": {"name": "get_weather",
         "arguments": {"location": "Seattle, WA"},
         "_meta": {
           "io.modelcontextprotocol/protocolVersion": "2026-07-28",
           "io.modelcontextprotocol/clientCapabilities": {}}}}'
```

**Streamable HTTP · stdio:**

- **Nagłówki = treść** – `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name` muszą zgadzać się z body; inaczej 400 i -32020.
- **Odpowiedź** – `application/json` albo strumień SSE (`text/event-stream`); powiadomienie → 202.
- **stdio** – jeden komunikat JSON-RPC na linię; stdout tylko dla MCP, logi na stderr.

*Źródła: [transports/streamable-http](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http) (przykład HTTP przepisany na curl) · [server/discover](https://modelcontextprotocol.io/specification/2026-07-28/server/discover) · [transports/stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio)*

## 05 · Funkcjonalności klienta MCP

*Slajd 21 (podtytuł skopiowany ze slajdu 13 – patrz uwagi).*

### Cechy klienta: wywołanie serwera MCP (slajd 22)

**Wywołanie · przepływ** – serwer prosi użytkownika o dane w trakcie żądania (wzorzec MRTR):

```mermaid
sequenceDiagram
  participant K as Klient
  participant S as Serwer
  participant U as Użytkownik
  K->>S: 1 · tools/call (żądanie, id 1)
  S-->>K: 2 · input_required – InputRequiredResult z elicitation/create
  K->>U: 3 · formularz lub URL
  U-->>K: accept · decline · cancel
  K->>S: 4 · ponowny tools/call (id 2 + inputResponses + requestState)
```

- **Tryb form – dane w paśmie.** Dane strukturalne przechodzą przez klienta. `requestedSchema` to płaski obiekt: string (email, uri, date, date-time), number, boolean, enum. Użytkownik może przejrzeć i poprawić odpowiedź przed wysłaniem.
- **Tryb URL – poza pasmem.** Użytkownik otwiera stronę HTTPS serwera; dane wrażliwe (logowanie, OAuth do usług trzecich, płatności) omijają klienta i LLM. Accept oznacza zgodę na otwarcie, nie zakończenie.

**Bezpieczeństwo · MUST / SHOULD:**

- Nigdy w formularzu hasła, klucze API, tokeny, dane płatnicze – tylko tryb URL.
- Klient pokazuje, który serwer pyta, i zawsze pozwala odmówić lub anulować.
- URL – pełny adres i domena przed zgodą; bez automatycznego otwierania; strona poza zasięgiem klienta i LLM.
- Serwer nie wkłada do URL danych wrażliwych ani linków z gotowym uwierzytelnieniem.
- Ten sam użytkownik musi zacząć i dokończyć przepływ (phishing).
- `requestState` traktuj jak dane od atakującego: HMAC/AEAD, krótki TTL.
- Walidacja odpowiedzi względem schematu po obu stronach.

**Deklaracja w `_meta` · clientCapabilities:** `elicitation: { form: {}, url: {} }` – pusty obiekt `{}` oznacza tylko tryb form.

*Źródła: [client/elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation) · [basic/patterns/mrtr](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr) (InputRequiredResult, requestState)*

## 06 · Wymagania dla MCP na produkcji

*Slajd 23 (podtytuł skopiowany ze slajdu 13 – patrz uwagi).*

### Produkcja: dane, kontekst i uprawnienia (slajd 24)

```mermaid
flowchart LR
  SRC["ŹRÓDŁO<br/>Serwery narzędzi<br/>rekordy, dokumenty, wyniki zapytań"]
  subgraph HOST["HOST – warstwa integracji kontroluje przepływ"]
    D["Dane<br/>zostają po stronie hosta i narzędzi;<br/>nie każdy bajt trafia do modelu"]
    C["Kontekst<br/>wybrany, zredukowany, streszczony –<br/>tylko pola potrzebne do decyzji"]
    U["Uprawnienia<br/>które narzędzia i operacje,<br/>w czyim imieniu, z jakimi limitami"]
  end
  M["Model<br/>widzi tylko kontekst"]
  SRC --> D --> C -->|"kontekst"| M
```

**Trzy strumienie.** MCP oddziela to, co model widzi (kontekst), od tego, co może zrobić (uprawnienia i narzędzia). Bezpieczeństwo wynika głównie z kontroli przepływu: dostęp do danych i akcji pośredniczą host i serwery narzędzi, a nie sam model. Dostęp do narzędzia nie oznacza ujawnienia modelowi sekretów.

**Korzyści minimalizacji:** zgodność – łatwiej spełnić ograniczenia dotyczące danych wrażliwych; koszt – mniej tokenów w kontekście; jakość – mniejsze ryzyko halucynacji z przeładowanego kontekstu.

- **Least privilege – minimum uprawnień.** Tylko narzędzia i operacje potrzebne do zadania: odczyt bez zapisu, bez operacji destrukcyjnych, wybrane projekty i zasoby.
- **Least context – minimum kontekstu.** Do modelu tylko to, co potrzebne do decyzji: identyfikatory, streszczenia, wyciągi, pola zamaskowane.

*Źródło: [cognity.pl – MCP w praktyce](https://www.cognity.pl/mcp-model-context-protocol-w-praktyce-jak-podpiac-narzedzia-do-agentow-bez-vendor-lock-in), rozdz. 3.1–3.2*

### Produkcja: izolacja i zasady dostępu (slajd 25)

**Bezpieczny korytarz** – model proponuje, warstwa integracji sprawdza i wykonuje:

```mermaid
flowchart LR
  M["1 · MODEL<br/>intencja i parametry<br/>propozycja, nie wykonanie"] --> V["2 · HOST / SERWER<br/>walidacja: allowlista operacji,<br/>zakres, limity, polityki"]
  V --> T["3 · NARZĘDZIE<br/>wykonanie w kontrolowanym<br/>środowisku serwera MCP"]
  T --> H["4 · HOST<br/>odpowiedź do modelu:<br/>przefiltrowana, zamaskowana, zredukowana"]
```

- **Izolacja wykonawcza.** Narzędzia działają w kontrolowanym środowisku po stronie serwera MCP; model nie wykonuje kodu i nie ma własnego dostępu do sieci.
- **Izolacja danych.** Host decyduje, jakie dane i w jakiej formie trafiają do modelu: filtrowanie, maskowanie, redakcja, bezpieczne reprezentacje.

**Zasady dostępu · 3 pytania:**

1. **Tożsamość** – kto inicjuje akcję: użytkownik, system, zautomatyzowany proces?
2. **Zakres** – jakie zasoby i operacje: projekty, rekordy, okres, region?
3. **Delegacja** – czy agent działa w imieniu użytkownika, czy na koncie technicznym z własnymi politykami?

**Zalecany wzorzec:** delegacja uprawnień – użytkownik wyraża zgodę, a host lub serwer pilnuje zakresów i czasu ważności. Model nie przechowuje długowiecznych tokenów ani kluczy API.

**Zasada:** model to komponent o ograniczonym zaufaniu – polityki egzekwuje host i serwer, a nie instrukcje w prompcie.

*Źródło: [cognity.pl – MCP w praktyce](https://www.cognity.pl/mcp-model-context-protocol-w-praktyce-jak-podpiac-narzedzia-do-agentow-bez-vendor-lock-in), rozdz. 3.3–3.4*

### Produkcja: ryzyka i punkty kontrolne (slajd 26)

| # | Ryzyko | Na czym polega | Jak ograniczać w MCP · punkty kontrolne |
|---|---|---|---|
| 01 | Prompt injection / narzędziowe „namawianie” | Treść z zewnątrz próbuje wymusić niechciane akcje lub wyciek danych. | walidacja intencji i parametrów przed wykonaniem; allowlista operacji; oddzielenie danych od instrukcji |
| 02 | Eksfiltracja danych (data exfiltration) | Model ujawnia w odpowiedzi dane, które nie powinny trafić do użytkownika. | redakcja i maskowanie; polityki dostępu per użytkownik; limity kontekstu, klasyfikacja danych |
| 03 | Nadmierne uprawnienia (excessive permissions) | Agent ma dostęp do zbyt wielu operacji lub zasobów. | least privilege i zawężanie zakresu; osobne role do odczytu i zapisu; ograniczenia per narzędzie |
| 04 | Niezamierzone działania, np. masowe zmiany | Model generuje parametry prowadzące do kosztownych lub destrukcyjnych operacji. | limity i progi bezpieczeństwa; potwierdzenie dla operacji wysokiego ryzyka |
| 05 | Sekrety w promptach (secrets in context) | Tokeny lub klucze trafiają do kontekstu albo logów. | sekrety poza modelem; krótkotrwałe poświadczenia; filtrowanie logów |

**Gdzie są punkty kontrolne:** na hoście i serwerach narzędzi – tam, gdzie da się je wymusić niezależnie od tego, co „chce” model.

*Źródło: [cognity.pl – MCP w praktyce](https://www.cognity.pl/mcp-model-context-protocol-w-praktyce-jak-podpiac-narzedzia-do-agentow-bez-vendor-lock-in), rozdz. 3.5*

### Produkcja: co trafia do modelu i zasady na start (slajd 27)

| Tak – do modelu | Raczej nie – poza modelem |
|---|---|
| streszczenia i wyciągi | pełne dokumenty bez potrzeby |
| pola potrzebne do decyzji | dane wrażliwe |
| identyfikatory rekordów | długie listy rekordów |
| metadane i agregaty | surowe logi |
| statusy operacji | sekrety, tokeny, klucze API |

Narzędzie zwraca pełny obiekt zgłoszenia:

```json
{ "ticketId": "T-1042",
  "summary": "Brak dostępu do panelu",
  "customerEmail": "jan.kowalski@example.com",
  "internalNotes": "Klient VIP, eskalacja...",
  "status": "open" }
```

Host przekazuje modelowi wersję bez `customerEmail` i `internalNotes`:

```json
{ "ticketId": "T-1042",
  "summary": "Brak dostępu do panelu",
  "status": "open" }
```

Potrzebne szczegóły? Agent pobiera je narzędziem na żądanie, w ograniczonym zakresie – zamiast kopiować całe zasoby do kontekstu.

**Praktyczne zasady „na start” – wymagania dla serwera MCP na produkcji:**

1. **Bezpieczne domyślne** – narzędzia zwracają minimalne odpowiedzi; szczegóły tylko na wyraźne żądanie i w kontrolowanym zakresie.
2. **Model bez przywilejów** – bez stałych sekretów w promptach i bez „ukrytych furtek”.
3. **Polityki w jednym miejscu** – egzekwowane w warstwie hosta i narzędzi, nie przez instrukcje dla modelu.
4. **Oddziel kanały** – kontekst do rozumowania, dane źródłowe i poświadczenia to trzy osobne kanały.

*Źródło: [cognity.pl – MCP w praktyce](https://www.cognity.pl/mcp-model-context-protocol-w-praktyce-jak-podpiac-narzedzia-do-agentow-bez-vendor-lock-in), rozdz. 3.6–3.8 (przykład zgłoszenia ilustracyjny)*

## 07 · Laboratorium

*Serwery MCP w praktyce: Gmail i własny serwer zamówień (slajd 28).*

### Laboratorium 03: serwery MCP w praktyce (slajd 29)

```mermaid
flowchart LR
  H["Host MCP<br/>Claude Desktop / Claude Code"] -->|"TRANSPORT STDIO<br/>klienci MCP – jeden klient na serwer"| G["część A · gotowy<br/>Serwer Gmail<br/>OAuth Google"]
  H -->|"stdio"| Z["część B · vibe coding<br/>Serwer zamówień<br/>własny · SQLite / CSV"]
```

| | |
|---|---|
| **Cel** | Podłączyć gotowy serwer MCP do konta Google i zbudować z AI własny serwer MCP z bazą zamówień. |
| **Dane** | Testowe konto Gmail; tabela zamówień: numer, data, opis, e-mail zamawiającego (20 rekordów). |
| **Narzędzia serwerów** | Gmail: wyszukiwanie wątków, wersje robocze. Zamówienia: lista, szukaj, pobierz, zamówienia klienta. |
| **Testy** | MCP Inspector: lista narzędzi, maskowanie e-maili, próba SQL injection; potem pytania w Claude. |
| **Poza zakresem** | Wysyłanie i usuwanie maili, zapis do bazy, transport HTTP, publikacja serwera. |
| **Bezpieczeństwo** | Konto testowe; bez `OPENAI_API_KEY`; baza tylko do odczytu; po zajęciach odbierz dostęp aplikacji. |
| **Czas** | LAB 03 · MCP – 45 min |
| **Warunki wstępne (przed zajęciami)** | Claude Desktop lub Claude Code, uv, Node.js 18+, Git · Go 1.24+ albo gotowy plik serwera od prowadzącego · testowe konto Gmail |

*Źródło: scenariusz laboratorium – [lab_03_scenariusz.md](lab_03_scenariusz.md) · pliki: zjazd_04/laboratorium/*

### Laboratorium 03: kroki scenariusza (slajd 30)

| Krok | Część | Co robimy | Czas |
|---|---|---|---|
| 0 | Start | narzędzia, pary, host · klient · serwer | 5 min |
| 1 | Google Cloud | nowy projekt, włączenie Gmail API | 4 min |
| 2 | OAuth | ekran zgody, test user, klient Desktop app | 5 min |
| 3 | Gmail w Claude | konfiguracja bez `OPENAI_API_KEY`, logowanie, wersja robocza | 8 min |
| 4 | Baza zamówień | CSV → SQLite, 20 zamówień | 2 min |
| 5 | Vibe coding | prompt: SDK mcp 2.x, tylko odczyt, maskowanie e-maili | 7 min |
| 6 | Testy | MCP Inspector, podłączenie do Claude, pytania o zamówienia | 9 min |
| 7 | Podsumowanie | least privilege, least context, odebranie dostępu | 5 min |
| | **Razem** | | **45 minut** |

★ Wariant bez SQL: serwer czyta `zamowienia.csv`. Rozwiązanie wzorcowe (SDK mcp 2.x, przetestowane): `laboratorium/rozwiazanie/serwer_zamowien.py`.

*Źródło: scenariusz laboratorium – [lab_03_scenariusz.md](lab_03_scenariusz.md)*

## 08 · Praca domowa

*Czyli co zrobimy na laboratorium na kolejnym zjeździe (slajd 31).*

### Praca domowa 4: przygotuj dokumenty do bazy wiedzy (slajd 32)

- **Klient:** Wielbłądex – 4 wyprawy po Afryce i Travel Concierge (slajd 4 – odwołanie do ulotki z wykładu 1; w tej prezentacji ta sama ulotka jest na slajdach 3 i 32).
- **Zadanie:** zastanów się i zaproponuj rodzaje i zestaw dokumentów, jakie warto umieścić w firmowej bazie danych dla Wielbłądex.
- **Zanim napiszesz propozycję, zastanów się:**
  1. Jak podzielić dokumenty przed załadowaniem do bazy?
  2. Jak mogę wersjonować dokumenty w bazie?
- **Do oddania:** prześlij mail lub wrzuć do repozytorium propozycję listy dokumentów ze wskazaniem, jak można podzielić dokumenty na porcje (chunks).

Rozwiązanie: [praca domowa 4](homework/README.md).

## 09 · Materiały, załączniki

*Wszystko, do czego odwoływaliśmy się na zajęciach (slajd 33).*

### Materiały – wykład 4: MCP (slajd 34)

**MCP:**

- [What is the Model Context Protocol (MCP)?](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro)
- [Get started with Claude Managed Agents (Anthropic)](https://claude.com/docs/connectors/building/index)
- [MCP (Model Context Protocol) – cognity.pl](https://www.cognity.pl/mcp-model-context-protocol-w-praktyce-jak-podpiac-narzedzia-do-agentow-bez-vendor-lock-in)
- [Introducing MCP (Anthropic Academy)](https://academy.claude.com/courses/introduction-to-model-context-protocol/introducing-mcp)
- [FastMCP – quickstart](https://gofastmcp.com/docs/getting-started/quickstart)
- [Konfiguracja serwera MCP dla Gmail](https://developers.google.com/workspace/gmail/api/guides/configure-mcp-server?hl=pl)
- [Host an MCP server from a Teams agent](https://learn.microsoft.com/en-us/microsoftteams/platform/agents-in-teams/integrate-ai/mcp-server?pivots=teams-sdk-python)

**Docker:** [Docker Sandboxes](https://docs.docker.com/sandboxes/) · [MCP tools](https://docs.docker.com/sandboxes/mcp-tools/) · [Docker MCP Toolkit](https://docs.docker.com/ai/mcp-catalog-and-toolkit/toolkit/) · [MCP Gateway](https://docs.docker.com/ai/mcp-catalog-and-toolkit/mcp-gateway/)

**Katalogi serwerów MCP:** [MCP Market](https://mcpmarket.com/) · [Docker MCP Catalog](https://docs.docker.com/ai/mcp-catalog-and-toolkit/catalog/) i [hub.docker.com/mcp](https://hub.docker.com/mcp) · [Microsoft MCP servers](https://learn.microsoft.com/en-us/mcp-servers/reference/) · [Awesome MCP Servers](https://mcpservers.org/) · [Gmail MCP Server](https://mcpservers.org/servers/PaulFidika/gmail-mcp-server) · oficjalny serwer MCP dla Gmail: `https://gmailmcp.googleapis.com/mcp/v1`

**BAML:** [Quickstart](https://boundaryml.com/quickstart) · [GitHub BoundaryML/baml](https://github.com/BoundaryML/baml)

### Materiały – wykład 3 (slajd 35)

**Architektura agentów:**
[Building effective agents (Anthropic, XII 2024)](https://www.anthropic.com/research/building-effective-agents) ·
[Get started with Claude Managed Agents (IV 2026)](https://platform.claude.com/docs/en/managed-agents/quickstart) ·
[Create custom subagents](https://code.claude.com/docs/en/sub-agents) ·
[Agentic coding and persistent returns to expertise (VI 2026)](https://www.anthropic.com/research/claude-code-expertise) ·
[Scaling Managed Agents (IV 2026)](https://www.anthropic.com/research/managed-agents) ·
[Basic workflows](https://platform.claude.com/cookbook/patterns-agents-basic-workflows) ·
[Building Effective Agents Cookbook](https://github.com/anthropics/claude-cookbooks/blob/main/patterns/agents/README.md) ·
[Recipes](https://platform.claude.com/cookbook/?category=Agent+Patterns)

**Wybór modelu:** [Models overview](https://platform.claude.com/docs/en/models/overview) · [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)

**Ocena jakości:**
[Demystifying evals for AI agents (I 2026)](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) ·
[Building strong safety evaluations (XI 2026)](https://www.anthropic.com/research/building-strong-safety-evaluations) ·
How AI agents shape experts’ judgment calls (X 2026) – link na slajdzie błędny, patrz uwagi ·
[Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) ·
[AI Arena](https://arena.ai/leaderboard) · [RouterArena](https://routeworks.github.io/leaderboard)

**Agenty AI:** [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) · [Jan – lokalny agent](https://www.jan.ai/) · [LM Studio](https://lmstudio.ai/)

### Materiały – wykład 2 (slajd 36)

**Prompty / prompt engineering:** [Best practices (Anthropic)](https://claude.com/resources/articles/best-practices-for-prompt-engineering) · [Prompt engineering (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) · [Tokenizer OpenAI](https://platform.openai.com/tokenizer)

**Skills:** [claude.com/skills](https://claude.com/skills) · [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)

**Kontekst i narzędzia:** [Context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · [Tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

**Ocena jakości:** [AI Arena](https://arena.ai/leaderboard) · [RouterArena](https://routeworks.github.io/leaderboard)

**Agenty AI:** [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) · [Jan](https://www.jan.ai/) · [LM Studio](https://lmstudio.ai/)

### Materiały – wykład 1 (slajd 37)

**Architektura:** Simon Brown, Software Architecture for Developers – [YouTube](https://www.youtube.com/watch?v=dtVI7PvgVsQ), [C4 model](https://c4model.com/history) · Robert C. Martin, [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) · Martin Fowler, [Software Architecture Guide](https://martinfowler.com/architecture/) · Architektura MACH Alliance: [intro](https://machalliance.org/insights-hub/mach-reference-architecture-intro-the-path-to-composable-ecosystems), [GitHub](https://github.com/machalliance/standards/blob/main/reference/architecture-intro.md)

**Narzędzia:** [Zgodność z WCAG (2.1 PL / 2.2)](https://inspectwp.com/pl/sprawdzenie-dostepnosci) · [NN Playground](https://playground.tensorflow.org/)

**Ocena jakości:** [AI Arena](https://arena.ai/leaderboard) · [RouterArena](https://routeworks.github.io/leaderboard)

**AI „chats” / modele:** [Lista modeli (Hugging Face)](https://huggingface.co/models) · [AI Chatbot – agregacja modeli](https://chat-box.ai/app/)

### Pytania? (slajd 38)

Materiały i nagranie: architekturaai.pl → Przedmioty → 02. Kanał przedmiotu na Discordzie: #02-genai. Na następne zajęcia: zrób pracę domową (testy), ocenimy pierwsze narzędzie.

## Uwagi do materiału

- **Numeracja sekcji:** slajd 31 ma numer sekcji 08, a slajd 32 nagłówek „07 · Praca domowa”; slajdy 34–37 mają raz „09”, raz „08 · Materiały”. Slajd 34 jest podpisany „Materiały – wykład 3”, choć dotyczy MCP (wykład 4). W konwersji sekcje numeruję jak w planie ze slajdu 4.
- **Podtytuły slajdów 21 i 23** („Funkcjonalności serwera, warstwy komunikacji”) są skopiowane ze slajdu 13 i nie pasują do treści – pominąłem je.
- **Slajd 32:** literówki w treści zadania („podzileić”, „załadowanie”, „wwrsjonować”, „porocje”, „jako można”) poprawiłem. „Klient … (slajd 4)” to numer slajdu z ulotką w wykładzie 1; w tej prezentacji ulotka jest na slajdzie 3.
- **Slajd 35:** „How AI agents shape experts’ judgment calls” ma ten sam link co „Building strong safety evaluations” (ten sam błąd co w wykładzie 3).
- **Slajd 38:** „zrób pracę domową (testy)” to pozostałość z wykładu 2; pracą domową 4 jest baza wiedzy (slajd 32).
- **Plan zajęć (slajd 2):** 20.12 ma temat „Grafy wiedzy i bazy wiedzy”, a wykład dotyczy MCP; baza wiedzy wraca w pracy domowej.
- **Link Docker MCP Catalog** zawierał parametry śledzące Google Analytics (`?_gl=…`) – usunąłem je.
- Na każdym slajdzie stopka ma numer „4” (numer wykładu, nie slajdu) – pominięty. Obrazy: ulotka Wielbłądex (slajdy 3 i 32) przepisana tekstem, pozostałe to elementy szablonu.

## Powiązania

- Przedmiot: [README](../README.md)
- [GENAI02 · laboratorium 03: MCP w praktyce](lab_03_scenariusz.md) – scenariusz laboratorium z tego wykładu
- [GENAI02 · praca domowa 4 (baza wiedzy)](homework/README.md) – zadanie ze slajdu 32
- [GENAI02 · wykład 3: agenci AI](../zjazd-03_2026-12-06/z_03_Agenci_ai.md) – narzędzia agenta, które MCP standaryzuje
- [GENAI02 · wykład 2: narzędzia](../zjazd-02_2026-11-21/z_02_narzedzia.md) – tool use i kontekst przed MCP
- [SEC08 · zajęcia 3: granice zaufania](../../08-ASAI-SEC08-security-governance/zjazd-02_2026-11-21/08-zaj03-prezentacja.md) – prompt injection i granice zaufania (slajd 26)
- Pojęcia: [Prompt injection](../../glossary.md) – ryzyko 01 na slajdzie 26; nowe: MCP, least context, elicitation
- Cyber Sentinel: [analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md);
  issue [#41 Sentinel Engram](https://github.com/lukaszFD/cyber-sentinel/issues/41) – kontekst grafu dla agenta przez MCP z użytkownikiem tylko do odczytu (least privilege, least context);
  issue [#147 credential injection w egress proxy](https://github.com/lukaszFD/cyber-sentinel/issues/147) – sekrety poza modelem (zasada „oddziel kanały”, slajd 27)
