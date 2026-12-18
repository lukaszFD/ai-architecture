# Constitution – polaris-claims

> Format: GitHub Spec Kit, plik `.specify/memory/constitution.md` w repozytorium `polaris-claims`.
> Zasady niezmienne, dołączane do każdego promptu agenta (wykład 3, slajd „Trwała pamięć chroni projekt przed amnezją agenta”).
> Specyfikacja formularza, która z nich korzysta: [spec.md](spec.md).

**Wersja:** 1.0.0 · **Przyjęta:** 2026-12-16 · **Ostatnia zmiana:** 2026-12-16

## Zasady

### I. Specyfikacja jest źródłem prawdy (Spec-Anchored)

- Każda funkcja ma specyfikację w `specs/NNN-<nazwa>/spec.md`, zanim powstanie kod.
- Zmiana zachowania w kodzie wymaga zmiany specyfikacji **w tym samym Pull Requeście**. PR bez zmiany specyfikacji, który zmienia zachowanie, jest odrzucany w review.
- Specyfikacje mają wersję semantyczną: PATCH (doprecyzowanie, nowy scenariusz), MINOR (nowe wymaganie zgodne wstecz), MAJOR (zmiana pola, formatu lub interfejsu; wymusza pełne testy).

*Uzasadnienie: zespół i dwóch dostawców pracują w różnych narzędziach; wiedza z czatu znika po zamknięciu sesji.*

### II. Bezpieczeństwo od projektu (OWASP Top 10)

- Każda specyfikacja z interfejsem użytkownika lub API ma sekcję wymagań bezpieczeństwa opartą na OWASP Top 10.
- Walidacja danych zawsze po stronie serwera. Walidacja w aplikacji i portalu służy tylko wygodzie użytkownika.
- Użytkownik widzi i zmienia wyłącznie swoje dane (kontrola dostępu do każdego obiektu, nie tylko do ekranu).
- Pliki od użytkowników są niezaufane: sprawdzany typ po zawartości, limit rozmiaru, skan antywirusowy przed udostępnieniem komukolwiek.

### III. Minimalizacja danych osobowych (RODO)

- Zbieramy tylko pola, które są potrzebne do likwidacji szkody. Każde pole w specyfikacji ma cel.
- Dane szczególnej kategorii (dane o zdrowiu przy szkodach osobowych) wymagają osobnej specyfikacji z oceną skutków (DPIA). Nie wolno ich dodać „przy okazji”.
- Dane osobowe nie trafiają do logów aplikacyjnych, do środowisk deweloperskich ani do promptów narzędzi AI. Testy używają danych syntetycznych.
- Każdy rodzaj danych ma okres retencji zapisany w specyfikacji.

### IV. Rozliczalność zmian (DORA)

- Każda zmiana w repozytorium ma autora: człowieka albo tożsamość agenta, z podpisanym commitem i wskazaniem, kto zlecił zadanie agentowi.
- Merge do gałęzi głównej wykonuje wyłącznie człowiek po review. Agent nie merguje i nie wdraża.
- Każda operacja biznesowa (złożenie zgłoszenia, zmiana statusu) zapisuje ślad audytowy: kto, kiedy, co, z jakiego kanału.

### V. Kontrakt z mainframe jest nienaruszalny

- Interfejs `polaris-claims` ↔ core polisowo-szkodowy (w tym `LIKWSZK`) jest opisany testami kontraktowymi.
- Zmiana formatu danych przekazywanych do mainframe to zmiana MAJOR i wymaga zgody zespołu utrzymania mainframe.
- Niedostępność mainframe nie może powodować utraty danych od klienta.

### VI. Testy wynikają z kryteriów akceptacji

- Każdy scenariusz akceptacyjny w specyfikacji ma test automatyczny.
- Agent w trybie implementacji lub naprawy **nie zmienia** testów akceptacyjnych, testów kontraktowych ani kryteriów w specyfikacji. Taka zmiana przerywa zadanie i wraca do człowieka (wykład 3, slajd „Twarde reguły trybów blokują oszukiwanie testów”).
- Weryfikację zgodności kodu ze specyfikacją wykonuje inny agent lub inny model niż ten, który pisał kod (wzorzec 2-LLM).

### VII. Proporcjonalność

- Mikropoprawki (literówka, etykieta, tekst w pliku i18n, np. US-01) nie wymagają nowej specyfikacji, wystarczy opis w PR.
- Koszt doprecyzowania specyfikacji musi być niższy niż koszt poprawiania źle napisanego kodu (wykład 3, „Reguła proporcji”).

## Ograniczenia technologiczne

- Backend: Python (serwis `polaris-claims`). Nowe zależności przechodzą skan podatności w CI.
- Kanały: aplikacja mobilna, portal agentów. Teksty interfejsu tylko w plikach tłumaczeń (i18n).
- Środowiska deweloperskie i agentowe nie mają dostępu do danych produkcyjnych.

## Zarządzanie konstytucją

- Konstytucja ma pierwszeństwo przed specyfikacjami funkcji i planami. Konflikt rozstrzyga się zmianą specyfikacji albo formalną zmianą konstytucji.
- Zmiana konstytucji: PR z uzasadnieniem, akceptacja architekta i CISO, podniesienie wersji (MAJOR – usunięcie lub osłabienie zasady, MINOR – nowa zasada, PATCH – doprecyzowanie).
- Przegląd zgodności: raz na kwartał oraz przy każdej zmianie regulacji (KNF, DORA, RODO).
