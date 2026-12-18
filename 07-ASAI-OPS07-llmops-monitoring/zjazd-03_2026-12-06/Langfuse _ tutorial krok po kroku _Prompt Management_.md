# Langfuse – tutorial krok po kroku (Prompt Management)

Dec 5, 2026 · @Mietek Suska

## Wprowadzenie

Po tym tutorialu potrafisz przenieść prompty aplikacji LLM do Langfuse, wersjonować je, przełączać między wersjami bez redeploymentu i zmieniać model AI z poziomu interfejsu – bez dotykania kodu.

Pracujemy na przykładzie biura podróży **Wielbłądex** i aplikacji **ai-travel-concierge**, która generuje plan zwiedzania miasta (plik `trip_planner.py`).

### Czego się nauczysz

- tworzyć organizację, projekt i zarządzać rolami użytkowników,
- generować klucze API i podłączać klienta Python,
- migrować `system_prompt` do Langfuse oraz pobierać go w kodzie,
- korzystać z wersji, etykiet (`latest`, `production`, własne), cache i rollbacku,
- składać prompty z mniejszych części i używać zmiennych,
- zapewnić działanie aplikacji, gdy Langfuse jest niedostępny (fallback),
- trzymać konfigurację modelu w prompcie (`config`) i testować prompty w Playground.

### Wymagania wstępne

- Docker i Docker Compose,
- lokalnie uruchomiony Langfuse pod adresem `http://localhost:3000` (self-hosted),
- Python z menedżerem pakietów `uv`,
- aplikacja `ai-travel-concierge` z plikiem `trip_planner.py` (agent oparty o `create_agent`),
- opcjonalnie: klucze do dostawców LLM (OpenAI, Google AI, OpenRouter) lub lokalna Ollama – potrzebne w części o Playground.

> **Bezpieczeństwo:** klucze API (`sk-lf-...`, `pk-lf-...` oraz klucze dostawców LLM) trzymaj wyłącznie w pliku `.env`. Nie wklejaj ich do czatów, repozytoriów ani zrzutów ekranu. Dodaj `.env` do `.gitignore`.

## Część 1: Organizacja, projekt i klucze API

### Krok 1. Utwórz organizację i projekt

1. Zaloguj się do Langfuse (`http://localhost:3000`) i utwórz nową organizację o nazwie `wielbladex-travel-agency`.
2. W tej organizacji utwórz projekt o nazwie `ai-travel-concierge`.
3. Dodaj użytkowników zgodnie z tabelą poniżej (Settings → Members).

| E-mail | Rola | Co może |
| --- | --- | --- |
| owner@wielbladex.pl | Owner | pełna kontrola nad organizacją |
| admin@wielbladex.pl | Admin | zarządzanie projektami i członkami |
| mietek@wielbladex.pl | Member | praca w projektach |
| reviewer@wielbladex.pl | Read only | tylko podgląd |

> **Uwaga:** role na poziomie *projektu* (a nie tylko organizacji) są dostępne wyłącznie w planach Pro (z dodatkową wtyczką), Enterprise oraz w self-hosted w edycji Enterprise. Szczegóły: [dokumentacja RBAC – Project-level roles](https://langfuse.com/docs/administration/rbac#project-level-roles).

### Krok 2. Wygeneruj klucze API

1. Wybierz projekt `ai-travel-concierge`.
2. Wejdź w **Settings** i otwórz sekcję **API Keys**.
3. Kliknij **Create new API keys** i uzupełnij:
   - Name: `ai-travel-concierge-app`,
   - Expiration: *No Expiration* (na szkoleniu może być, w produkcji **niezalecane** – ustaw termin ważności),
   - Permission: *Application*.
4. Skopiuj wygenerowane zmienne do pliku `.env` w katalogu aplikacji:

```bash
LANGFUSE_SECRET_KEY="sk-lf-<twoj-sekretny-klucz>"
LANGFUSE_PUBLIC_KEY="pk-lf-<twoj-publiczny-klucz>"
LANGFUSE_BASE_URL="http://localhost:3000"
```

Secret key wyświetla się tylko raz – jeśli go zgubisz, wygeneruj nową parę kluczy.

### Krok 3. Zainstaluj klienta Langfuse

W katalogu projektu uruchom:

```bash
uv add langfuse
uv sync
```

Następnie dodaj do pliku `trip_planner.py` import i utworzenie klienta:

```python
from langfuse import Langfuse

langfuse_client = Langfuse()
```

Klient sam odczyta zmienne `LANGFUSE_*` ze środowiska (upewnij się, że plik `.env` jest ładowany, np. przez `python-dotenv` lub `uv run --env-file .env`).

**Punkt kontrolny:** aplikacja startuje bez błędów, a w Langfuse widzisz pusty projekt `ai-travel-concierge`.

## Część 2: Migracja promptu do Langfuse

### Krok 4. Przenieś system prompt do Langfuse

1. W menu bocznym otwórz sekcję **Prompts**.
2. Kliknij **Create prompt**.
3. W polu nazwy wpisz `trip_planner/system_prompt`. Ukośnik automatycznie utworzy folder `trip_planner`.
4. Skopiuj treść zmiennej `system_prompt` z pliku `trip_planner.py` i wklej ją jako treść promptu.
5. Zapisz prompt (**Create prompt**).
6. Zwróć uwagę na etykiety przy wersji: **latest** (zawsze najnowsza wersja) oraz **production** (wersja, którą domyślnie pobiera kod).
7. Otwórz zakładkę **Use prompt** – pokazuje gotowe fragmenty kodu do pobrania promptu.

**Punkt kontrolny:** w Prompts widzisz folder `trip_planner` z promptem `system_prompt` w wersji 1 z etykietami `latest` i `production`.

### Krok 5. Pobierz prompt w kodzie

W `trip_planner.py` zastąp lokalny `system_prompt` pobraniem z Langfuse:

```python
langfuse_client = Langfuse()
prompt = langfuse_client.get_prompt("trip_planner/system_prompt").compile()
```

Domyślnie `get_prompt` zwraca wersję z etykietą `production`. Metoda `compile()` zwraca gotowy tekst promptu (podstawia zmienne – o nich w części 4).

Uruchom aplikację i sprawdź, czy plan zwiedzania generuje się tak samo jak przed migracją.

## Część 3: Wersje, etykiety i rollback

### Krok 6. Przetestuj prompt bazowy

Uruchom aplikację z danymi testowymi: **Nowy Jork, okres Bożego Narodzenia, 4 osoby**. Zapisz (lub zrób zrzut ekranu) wygenerowany plan – posłuży jako punkt odniesienia.

### Krok 7. Utwórz nową wersję promptu

1. W Langfuse otwórz prompt `trip_planner/system_prompt` i utwórz jego nową wersję (wersja 2).
2. Zmień linię z datą:

```text
Data: <data>
```

na:

```text
Data: <data> (w formacie YYYY-MM-DD, jeżeli kilka dni to pokaż przedział dat w formacie od YYYY-MM-DD do YYYY-MM-DD)
```

3. Zapisz. Nowa wersja dostaje etykietę `latest`, a `production` nadal wskazuje wersję 1.
4. W kodzie pobierz najnowszą wersję po etykiecie:

```python
prompt = langfuse_client.get_prompt("trip_planner/system_prompt", label="latest").compile()
```

5. Uruchom aplikację z tymi samymi danymi (Nowy Jork, Boże Narodzenie, 4 osoby) i porównaj wynik – daty powinny mieć teraz format `YYYY-MM-DD`.

### Krok 8. Rollback w kodzie

Wróć do pobierania wersji produkcyjnej:

```python
prompt = langfuse_client.get_prompt("trip_planner/system_prompt").compile()
```

Aplikacja znów używa wersji 1 – zmiana nie wymagała edycji promptu, tylko wskazania innej etykiety.

### Krok 9. Awansuj wersję 2 na produkcję (bez zmiany kodu)

1. W Langfuse nadaj etykietę `production` wersji 2 (przy wersji w widoku historii dodaj etykietę).
2. Uruchom aplikację ponownie bez zmian w kodzie.

Możesz zauważyć, że aplikacja **nadal używa starego promptu**. To efekt cache po stronie klienta SDK – prompt jest przechowywany lokalnie przez określony czas. Skróć go parametrem `cache_ttl_seconds`:

```python
prompt = langfuse_client.get_prompt("trip_planner/system_prompt", cache_ttl_seconds=30).compile()
```

Po upływie 30 sekund klient pobierze zaktualizowany prompt. Przy testach możesz ustawić niską wartość, a w produkcji dobrać kompromis między świeżością promptu a liczbą zapytań do Langfuse.

### Krok 10. Własna etykieta `staging`

1. Przy wybranej wersji promptu utwórz własną etykietę `staging` i przypisz ją do wersji.
2. Wróć do listy **Prompts**.
3. Wyszukaj prompty po etykiecie `staging` i sprawdź, że filtr działa.

Po etykiecie możesz pobierać prompt w kodzie, np. `label="staging"` w środowisku testowym.

### Krok 11. Porównaj wersje (Prompt Diff)

Otwórz historię wersji promptu i skorzystaj z widoku porównania (diff). Zobaczysz, które linie zostały dodane i usunięte między wersjami – przydatne przy przeglądzie zmian i szukaniu przyczyny pogorszenia jakości odpowiedzi.

**Punkt kontrolny:** potrafisz (a) przełączyć aplikację między wersjami przez etykietę, (b) wytłumaczyć, dlaczego zmiana etykiety nie działa natychmiast, (c) znaleźć prompt po etykiecie i pokazać diff dwóch wersji.

## Część 4: Kompozycja promptów i zmienne

### Krok 12. Utwórz prompt współdzielony `general/footer`

W **Prompts → Create prompt** utwórz prompt o nazwie `general/footer` z treścią:

```text
Dodaj stopkę do zwróconego rezultatu:

„Plan wygenerowany przez AI. Wszelkie prawa zastrzeżone dla Wielbłądex.”
```

### Krok 13. Dołącz go jako referencję do głównego promptu

1. Utwórz kolejne wersje promptu `trip_planner/system_prompt` (łącznie w historii powinny być 3 wersje).
2. W edycji nowej wersji kliknij **Add reference prompt**.
3. Wybierz `general/footer` i zmień wskazanie z wersji na etykietę `latest`.
4. Zapisz i uruchom aplikację – wygenerowany plan powinien kończyć się stopką.

Dzięki referencji stopkę utrzymujesz w jednym miejscu. Zmiana `general/footer` (nowa wersja z etykietą `latest`) zaktualizuje wszystkie prompty, które się do niej odwołują.

### Krok 14. Dodaj zmienne do promptu

Prompty w Langfuse obsługują zmienne w składni `{{nazwa}}` ([dokumentacja: Variables](https://langfuse.com/docs/prompt-management/features/variables)).

1. Utwórz nową wersję promptu `general/footer` z rokiem jako zmienną:

```text
Dodaj stopkę do zwróconego rezultatu:

„Plan wygenerowany przez AI. Wszelkie prawa zastrzeżone dla Wielbłądex © {{footer_year}}.”
```

2. Upewnij się, że ta wersja ma etykietę `latest`.
3. Zmień kod tak, aby przekazywał wartość zmiennej do `compile()`:

```python
from datetime import date

prompt = langfuse_client.get_prompt(
    "trip_planner/system_prompt",
    cache_ttl_seconds=30,
).compile(footer_year=date.today().year)
```

4. Uruchom aplikację – stopka powinna zawierać bieżący rok.

**Punkt kontrolny:** plan kończy się stopką z poprawnym rokiem. Jeśli w wyniku widzisz dosłownie `{{footer_year}}`, sprawdź, czy przekazujesz `footer_year` do `compile()` i czy składnia zmiennej ma dokładnie dwie klamry z każdej strony.

## Część 5: Fallback i konfiguracja modelu

### Krok 15. Zapewnij działanie, gdy Langfuse jest niedostępny

Aplikacja nie powinna przestać działać tylko dlatego, że serwer Langfuse padł. Zdefiniuj w kodzie awaryjny prompt, który wyświetli klientowi uprzejmy komunikat:

```python
FALLBACK_PROMPT = """
Wyświetl tylko poniższy komunikat, niczego nie dodawaj od siebie:

W tym momencie nie jesteśmy w stanie przygotować planu zwiedzania.
Może zainteresujesz się naszymi ofertami specjalnymi: https://wielbladex.pl/oferty-specjalne
"""
```

Przekaż go do `get_prompt` przez parametr `fallback`:

```python
prompt = langfuse_client.get_prompt(
    "trip_planner/system_prompt",
    cache_ttl_seconds=30,
    fallback=FALLBACK_PROMPT,
)
```

### Krok 16. Przetestuj awarię

1. W Dockerze zatrzymaj kontenery Langfuse (np. `docker compose stop` w katalogu z Langfuse).
2. **Aplikacja uruchomiona wcześniej, bez restartu:** nadal działa na starym cache – cache nie jest usuwany po wygaśnięciu TTL, gdy serwer nie odpowiada.
3. **Aplikacja uruchomiona ponownie:** nie ma czego użyć z cache, więc odpowiada komunikatem z `FALLBACK_PROMPT`.
4. Uruchom kontenery z powrotem (`docker compose up -d`) i sprawdź, że aplikacja znów używa promptu z Langfuse.

### Krok 17. Zapisz konfigurację modelu w prompcie (`config`)

Każda wersja promptu ma pole **Config** (JSON). Wpisz tam model dla wersji promptu:

```json
{
    "model": "google_genai:gemini-3.5-flash-lite"
}
```

Zmień kod tworzący agenta tak, aby czytał model z konfiguracji promptu:

```python
def create_trip_planner_agent():
    prompt = langfuse_client.get_prompt(
        "trip_planner/system_prompt",
        cache_ttl_seconds=30,
        fallback=FALLBACK_PROMPT,
    )
    system_prompt = prompt.compile(footer_year=date.today().year)

    config = prompt.config
    model = config.get("model", "gpt-6-luna")

    return create_agent(
        name="trip_planner_agent",
        model=model,
        system_prompt=system_prompt,
    )
```

Jeśli w konfiguracji nie ma klucza `model`, użyty zostanie model domyślny (`gpt-6-luna`).

### Krok 18. Zmień model bez zmiany kodu

Dane testowe: **Madryt, okres po świętach do Sylwestra, rodzina 2+2**.

1. Uruchom aplikację z modelem z kroku 17 i zapisz wynik.
2. W Langfuse utwórz nową wersję promptu ze zmienionym polem `model` na jeden z poniższych i nadaj jej etykietę `production`:
   - `deepseek/deepseek-v4.1-flash`
   - `google/gemini-3.8-flash`
3. Odczekaj dłużej niż `cache_ttl_seconds` i uruchom aplikację ponownie z tymi samymi danymi.
4. Porównaj jakość, styl i czas odpowiedzi modeli.

> **Uwaga:** format nazwy modelu musi być zgodny z tym, co rozpoznaje `create_agent` w Twojej aplikacji (np. prefiks dostawcy `google_genai:`). Jeśli model nie startuje, sprawdź zapis nazwy i skonfigurowanego dostawcę.

**Punkt kontrolny:** zmieniłeś model wyłącznie w Langfuse, a aplikacja po wygaśnięciu cache zaczęła go używać.

## Część 6: Playground i połączenia z modelami LLM

Playground pozwala uruchamiać prompty z Langfuse bezpośrednio w przeglądarce. Wymaga skonfigurowania co najmniej jednego połączenia z dostawcą modeli (**LLM Connection**).

### Krok 19. Dodaj LLM Connection

Połączenie możesz dodać na poziomie organizacji lub projektu (Settings → LLM Connections). Dla każdego dostawcy **wyłącz opcję Enable default models** i wskaż własną listę interesujących Cię modeli – dzięki temu lista w Playground jest krótka i kontrolowana.

| Dostawca | LLM Adapter | Provider name | API Key | API Base URL |
| --- | --- | --- | --- | --- |
| OpenAI | openai | openai | Twój klucz OpenAI | domyślny |
| Google AI | google-ai-studio | google\_genai | Twój klucz Google AI Studio | domyślny |
| OpenRouter | openai (obsługa standardu OpenAI) | openrouter | Twój klucz OpenRouter | Custom: `https://openrouter.ai/api/v1` |
| Ollama (lokalnie) | openai | Ollama-local | `ollama` (wartość symboliczna) | Custom: `http://host.docker.internal:11434/v1` |

Po zapisaniu dodaj do każdego połączenia listę modeli (Custom models), np. dla OpenRouter `deepseek/deepseek-v4.1-flash` i `google/gemini-3.8-flash`.

> **Bezpieczeństwo:** klucze dostawców wpisuj tylko w formularzu Langfuse. Nie umieszczaj ich w notatkach, czatach ani w repozytorium.

### Krok 20. Skonfiguruj Docker Compose (wymagane dla Ollama)

Langfuse działa w kontenerach, więc domyślnie blokuje połączenia z hostem lokalnym. Aby Playground mógł łączyć się z Ollamą uruchomioną na Twoim komputerze, dopuść ten host:

1. Przejdź do katalogu z Langfuse i otwórz plik `docker-compose.yml`.
2. We wspólnej sekcji środowiskowej usług `langfuse-worker` i `langfuse-web` dodaj zmienną:

```yaml
LANGFUSE_LLM_CONNECTION_WHITELISTED_HOST: host.docker.internal
```

3. Odtwórz oba kontenery:

```bash
docker compose up -d --force-recreate langfuse-web langfuse-worker
```

### Krok 21. Przetestuj prompt w Playground

1. Otwórz prompt `trip_planner/system_prompt` i wybierz uruchomienie w Playground.
2. Wybierz połączenie i model (np. lokalny model z Ollamy albo model z OpenRouter).
3. Uzupełnij zmienne (np. `footer_year`) oraz wiadomość użytkownika, np. *Madryt, okres po świętach do Sylwestra, rodzina 2+2*.
4. Uruchom i porównaj odpowiedzi różnych modeli.

**Punkt kontrolny:** w Playground widzisz listę swoich modeli i potrafisz uruchomić prompt na co najmniej jednym z nich.

## Podsumowanie i checklista

Prompty, konfiguracja modelu i teksty współdzielone żyją teraz w Langfuse, a kod pobiera je po etykiecie – zmiana promptu lub modelu nie wymaga nowego wdrożenia.

### Checklista końcowa

- [ ] Organizacja `wielbladex-travel-agency` i projekt `ai-travel-concierge` istnieją, użytkownicy mają przypisane role
- [ ] Klucze API są w `.env`, a plik jest wykluczony z repozytorium
- [ ] Klient `langfuse` jest zainstalowany i skonfigurowany w `trip_planner.py`
- [ ] Prompt `trip_planner/system_prompt` jest w Langfuse i pobierany w kodzie
- [ ] Umiesz przełączać wersje przez etykiety (`latest`, `production`, `staging`) i porównać je w diff
- [ ] Rozumiesz działanie cache i ustawiasz `cache_ttl_seconds`
- [ ] Stopka `general/footer` jest dołączona jako referencja, a rok trafia jako zmienna `footer_year`
- [ ] Fallback działa po zatrzymaniu kontenerów Langfuse i restarcie aplikacji
- [ ] Model jest odczytywany z `config` promptu i zmieniony bez edycji kodu
- [ ] Playground działa z co najmniej jednym połączeniem LLM

### Typowe problemy

| Objaw | Prawdopodobna przyczyna | Co zrobić |
| --- | --- | --- |
| Aplikacja używa starej wersji promptu | Cache klienta | Poczekaj na `cache_ttl_seconds` lub zmniejsz jego wartość |
| Błąd uwierzytelnienia przy starcie | Brak lub błędne zmienne `LANGFUSE_*` | Sprawdź `.env` i adres `LANGFUSE_BASE_URL` |
| W wyniku widać `{{footer_year}}` | Zmienna nie została przekazana | Dodaj `footer_year=...` w `compile()` |
| Aplikacja pokazuje komunikat awaryjny | Langfuse niedostępny i pusty cache | Uruchom kontenery Langfuse i zrestartuj aplikację |
| Playground nie łączy się z Ollamą | Host nie jest dopuszczony | Dodaj `LANGFUSE_LLM_CONNECTION_WHITELISTED_HOST` i odtwórz kontenery |

### Źródła

- [Langfuse – Project-level roles (RBAC)](https://langfuse.com/docs/administration/rbac#project-level-roles)
- [Langfuse – Prompt variables](https://langfuse.com/docs/prompt-management/features/variables)
