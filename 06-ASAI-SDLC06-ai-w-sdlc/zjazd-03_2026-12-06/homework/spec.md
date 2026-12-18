# Feature Specification: Formularz zgłoszenia szkody

> Format: GitHub Spec Kit, plik `specs/001-zgloszenie-szkody/spec.md` w repozytorium `polaris-claims`.
> Etap **Specify** (co i dlaczego). Plan techniczny (`plan.md`) i zadania (`tasks.md`) powstają w kolejnych krokach.
> Obowiązują zasady z [constitution.md](constitution.md).

**Feature Branch:** `001-zgloszenie-szkody`
**Created:** 2026-12-16
**Status:** Draft
**Wersja specyfikacji:** 0.1.0
**Input:** „Klient zgłasza szkodę w aplikacji w 15 minut, ze zdjęciami, tak jak u konkurenta. Agent może zgłosić szkodę za klienta w portalu agenta.”

**Kontekst biznesowy (Polaris TU S.A.):**

- Dziś zgłoszenie szkody trwa średnio 2 dni.
- Konkurent przyjmuje zgłoszenie w aplikacji w 15 minut, ze zdjęciami.
- Polaris ma ok. 310 tys. zgłoszeń szkód rocznie.
- Formularz to pierwszy krok procesu likwidacji: zebrane w nim dane trafiają do likwidatora i do core'u polisowo-szkodowego na mainframe.

## User Scenarios & Testing *(mandatory)*

### User Story 1 – Klient zgłasza szkodę komunikacyjną w aplikacji (Priority: P1)

Klient ma polisę AC w Polaris i miał kolizję. Otwiera aplikację mobilną i wybiera polisę. Podaje datę, miejsce i opis zdarzenia, dodaje zdjęcia uszkodzeń i wysyła zgłoszenie. Od razu dostaje numer szkody.

**Why this priority:** to jest odpowiedź na ruch konkurenta i główny cel biznesowy („w 15 minut, ze zdjęciami”). Szkody komunikacyjne to największa grupa zgłoszeń.

**Independent Test:** zalogowany klient testowy z aktywną polisą AC wysyła kompletne zgłoszenie z 3 zdjęciami. Dostaje numer szkody, a likwidator widzi zgłoszenie ze zdjęciami.

**Acceptance Scenarios:**

1. **Given** klient zalogowany z aktywną polisą AC, **When** wypełni wymagane pola, doda 3 zdjęcia i wyśle zgłoszenie, **Then** zobaczy numer szkody i potwierdzenie z listą przekazanych danych, a potwierdzenie przyjdzie też na e-mail.
2. **Given** klient wybrał datę zdarzenia spoza okresu ochrony polisy, **When** przejdzie dalej, **Then** formularz wskaże pole daty z komunikatem, że polisa nie obejmowała tego dnia, i nie pozwoli wysłać zgłoszenia.
3. **Given** klient wysłał zgłoszenie i z powodu słabego zasięgu nie zobaczył potwierdzenia, **When** wyśle je ponownie, **Then** system nie utworzy drugiej szkody, tylko pokaże numer już przyjętego zgłoszenia.
4. **Given** klient zaznaczył, że w zdarzeniu ucierpiały osoby, **When** przejdzie dalej, **Then** formularz przyjmie zgłoszenie szkody w pojeździe i poinformuje, że szkodę osobową obsługuje konsultant, który oddzwoni, bez zbierania danych o zdrowiu.

---

### User Story 2 – Agent zgłasza szkodę w imieniu klienta w portalu agenta (Priority: P1)

Agent ubezpieczeniowy przyjmuje zgłoszenie od klienta (telefonicznie lub w biurze) i wprowadza je w portalu agenta. Używa tego samego formularza i tych samych reguł co klient.

**Why this priority:** portal agentów to istniejący kanał z dużym wolumenem. Jeden formularz i jedne reguły dla obu kanałów zmniejszają koszt utrzymania i rozjazd danych.

**Independent Test:** agent testowy wysyła zgłoszenie dla klienta ze swojego portfela. Zgłoszenie ma numer szkody i ślad audytowy z identyfikatorem agenta i kanałem „portal agenta”.

**Acceptance Scenarios:**

1. **Given** agent zalogowany w portalu, **When** wyszuka klienta ze swojego portfela i wyśle zgłoszenie do jego polisy, **Then** zgłoszenie dostaje numer szkody, a w śladzie audytowym zapisuje się agent jako zgłaszający i klient jako ubezpieczony.
2. **Given** agent zalogowany w portalu, **When** spróbuje otworzyć polisę klienta spoza swojego portfela (np. zmieniając identyfikator w adresie), **Then** system odmówi dostępu i zapisze próbę w logu bezpieczeństwa.
3. **Given** agent wysłał zgłoszenie za klienta, **When** proces się zakończy, **Then** klient dostaje potwierdzenie z numerem szkody na swój kontakt z polisy, nie na kontakt agenta.

---

### User Story 3 – Klient zgłasza szkodę mieszkaniową (Priority: P2)

Klient z polisą mieszkaniową zgłasza zalanie, kradzież lub inną szkodę w mieszkaniu. Zdjęcia są zalecane, ale nie są wymagane, bo przy kradzieży nie zawsze jest co sfotografować.

**Why this priority:** drugi co do wielkości produkt Polaris, ale ten sam formularz z innym zestawem pól, więc można go wdrożyć po US1.

**Independent Test:** klient testowy z polisą mieszkaniową wysyła zgłoszenie zalania bez zdjęć i dostaje numer szkody.

**Acceptance Scenarios:**

1. **Given** klient z aktywną polisą mieszkaniową, **When** wybierze rodzaj zdarzenia „zalanie” i wyśle zgłoszenie bez zdjęć, **Then** zgłoszenie zostaje przyjęte.
2. **Given** klient wybrał rodzaj zdarzenia „kradzież”, **When** przejdzie dalej, **Then** formularz zapyta, czy zdarzenie zgłoszono na policję, i pozwoli podać numer sprawy.

---

### User Story 4 – Klient wraca do niedokończonego zgłoszenia (Priority: P3)

Klient przerywa wypełnianie (brak zasięgu, brak zdjęć pod ręką) i wraca później. Wprowadzone dane czekają na niego.

**Why this priority:** zwiększa liczbę ukończonych zgłoszeń, ale bez tej funkcji formularz i tak działa.

**Independent Test:** klient testowy wypełnia połowę formularza, zamyka aplikację i po ponownym otwarciu widzi wprowadzone dane.

**Acceptance Scenarios:**

1. **Given** klient wypełnił część formularza, **When** zamknie aplikację i wróci w ciągu 30 dni, **Then** zobaczy szkic z wprowadzonymi danymi i zdjęciami.
2. **Given** szkic nie był otwierany przez 30 dni, **When** minie ten termin, **Then** szkic i zdjęcia zostają trwale usunięte.

---

### Edge Cases

- **Polisa nieaktywna** w dniu zdarzenia (wygasła, jeszcze nie zaczęła się, zawieszona): blokada wysłania z wyjaśnieniem i numerem infolinii.
- **Data zdarzenia w przyszłości** lub data starsza niż początek ochrony: błąd walidacji.
- **Podwójne wysłanie** (podwójny klik, ponowienie po zerwanym połączeniu): jedno zgłoszenie, jeden numer szkody.
- **Duplikat merytoryczny:** ta sama polisa, ta sama data i podobne miejsce co zgłoszenie z ostatnich 7 dni. Zgłoszenie jest przyjmowane, ale oznaczane do sprawdzenia przez likwidatora (klient nie jest blokowany).
- **Przerwany upload zdjęcia:** pozostałe zdjęcia i dane formularza nie giną; klient może ponowić tylko brakujące zdjęcie.
- **Plik niebędący zdjęciem** (zmienione rozszerzenie, plik wykonywalny, plik z wirusem): odrzucony z komunikatem, reszta zgłoszenia nie ginie.
- **Core na mainframe niedostępny** (okno wsadowe, awaria): klient dostaje potwierdzenie przyjęcia, a zgłoszenie jest przekazywane po przywróceniu dostępności. Żadne wysłane zgłoszenie nie może przepaść.
- **Wygasła sesja** w trakcie wypełniania: po ponownym zalogowaniu klient wraca do szkicu.
- **Opis zawiera dane osób trzecich lub dane o zdrowiu**, mimo że formularz o nie nie pyta: zgłoszenie jest przyjmowane, a podpowiedź przy polu opisu prosi, by nie wpisywać takich danych.

## Requirements *(mandatory)*

### Functional Requirements

**Zgłoszenie**

- **FR-001:** System MUSI pozwolić zalogowanemu klientowi zgłosić szkodę do jednej ze swoich aktywnych polis komunikacyjnych (AC, OC jako sprawca) lub mieszkaniowych.
- **FR-002:** System MUSI pozwolić agentowi zgłosić szkodę wyłącznie do polis klientów ze swojego portfela.
- **FR-003:** System MUSI użyć tych samych reguł walidacji w aplikacji mobilnej i w portalu agenta (jedna definicja pól, tabela w „Key Entities”).
- **FR-004:** System MUSI sprawdzić, czy data zdarzenia mieści się w okresie ochrony wybranej polisy.
- **FR-005:** System MUSI nadać zgłoszeniu unikalny numer szkody i pokazać go zgłaszającemu po wysłaniu. [NEEDS CLARIFICATION: numer nadaje core na mainframe (wtedy przy jego niedostępności klient dostaje numer tymczasowy), czy `polaris-claims` jest systemem rejestrującym, a mainframe dostaje gotowy numer?]
- **FR-006:** System MUSI wysłać potwierdzenie zgłoszenia na e-mail z polisy. Potwierdzenie zawiera numer szkody i podsumowanie danych, ale nie zawiera zdjęć ani numeru rachunku.
- **FR-007:** System MUSI traktować ponowne wysłanie tego samego zgłoszenia jako jedno zgłoszenie (klucz idempotencji).
- **FR-008:** System MUSI oznaczać do sprawdzenia przez likwidatora zgłoszenia podobne do zgłoszenia z ostatnich 7 dni (ta sama polisa i data zdarzenia).
- **FR-009:** Gdy zgłaszający zaznaczy, że ucierpiały osoby, system MUSI przekazać zgłoszenie do kontaktu telefonicznego z konsultantem i NIE MOŻE zbierać danych o zdrowiu w tym formularzu.
- **FR-010:** System MUSI zachować szkic niewysłanego zgłoszenia przez 30 dni od ostatniej edycji, a potem trwale go usunąć razem ze zdjęciami.

**Pliki (zdjęcia)**

- **FR-011:** System MUSI przyjmować zdjęcia JPEG, PNG i HEIC, rozpoznając typ po zawartości pliku, a nie po rozszerzeniu.
- **FR-012:** System MUSI odrzucić plik większy niż 15 MB, plik innego typu i plik zablokowany przez skaner antywirusowy. Zdjęcie jest dostępne dla likwidatora dopiero po skanie.
- **FR-013:** System MUSI pozwolić na ponowienie wysyłki pojedynczego zdjęcia bez utraty danych formularza.
- **FR-014:** System MUSI przechowywać zdjęcia tak, żeby nie były dostępne publicznym linkiem; dostęp mają tylko zgłaszający i uprawnieni pracownicy likwidacji. [NEEDS CLARIFICATION: dane lokalizacji ze zdjęć (EXIF GPS) usuwamy (minimalizacja danych) czy zachowujemy jako dowód dla antyfraudu? Decyzja IOD i działu antyfraudowego.]

**Integracja**

- **FR-015:** System MUSI przekazać przyjęte zgłoszenie do core'u polisowo-szkodowego w formacie zgodnym z obecnym kontraktem interfejsu (konstytucja, zasada V).
- **FR-016:** System MUSI przyjąć zgłoszenie także wtedy, gdy core jest niedostępny, i przekazać je po przywróceniu dostępności, bez udziału zgłaszającego.

**Bezpieczeństwo (OWASP Top 10)**

- **FR-017:** System MUSI sprawdzać przy każdym żądaniu, czy zgłaszający ma prawo do wskazanej polisy i zgłoszenia (A01 Broken Access Control).
- **FR-018:** System MUSI walidować wszystkie pola po stronie serwera według tabeli w „Key Entities”. Walidacja w interfejsie jest tylko pomocnicza (A03 Injection, A04 Insecure Design).
- **FR-019:** System MUSI wyświetlać opis i inne pola tekstowe likwidatorowi jako tekst, bez interpretacji HTML ani skryptów (A03, XSS).
- **FR-020:** System MUSI ograniczać liczbę wysłanych zgłoszeń i plików na użytkownika w czasie (np. 10 zgłoszeń na dobę), żeby zablokować masowe nadużycia.
- **FR-021:** System MUSI zapisywać zdarzenia bezpieczeństwa (odmowa dostępu, odrzucony plik, przekroczony limit) w logu bezpieczeństwa (A09 Security Logging and Monitoring Failures).

**Audyt i dane osobowe (DORA, RODO)**

- **FR-022:** System MUSI zapisać ślad audytowy złożenia zgłoszenia: zgłaszający (klient lub agent), ubezpieczony, kanał, czas, wersja formularza.
- **FR-023:** System NIE MOŻE zapisywać w logach aplikacyjnych treści opisu, numeru rachunku, danych kontaktowych ani zdjęć.
- **FR-024:** Przed wysłaniem system MUSI pokazać klauzulę informacyjną RODO i wymagać potwierdzenia prawdziwości danych.

### Key Entities

**Zgłoszenie szkody** – dane przekazywane do likwidacji. Ograniczenia pól zapisane w stylu kontraktów `CONSTRAINT` (wykład 3, slajd 20), żeby agent nie wymyślał reguł walidacji.

| Pole | Wymagane | Ograniczenia | Cel (RODO) |
|---|---|---|---|
| `polisa` | tak | NOT_EMPTY; tylko aktywne polisy zgłaszającego (lub klienta z portfela agenta) | identyfikacja umowy |
| `rodzaj_szkody` | tak | ENUM: `komunikacyjna_AC`, `komunikacyjna_OC_sprawca`, `mieszkaniowa`; zgodny z produktem polisy | zakres likwidacji |
| `rodzaj_zdarzenia` | tak | ENUM zależny od rodzaju szkody, np. kolizja, parkingowa, szyba / zalanie, kradzież, pożar, inne | kierowanie do likwidatora |
| `data_zdarzenia` | tak | RANGE: ≤ teraz i w okresie ochrony polisy | ustalenie odpowiedzialności |
| `miejsce_zdarzenia` | tak | NOT_EMPTY: miejscowość + ulica albo punkt na mapie | ustalenie okoliczności |
| `opis` | tak | długość 20–2000 znaków; czysty tekst | ustalenie okoliczności |
| `osoby_poszkodowane` | tak | BOOLEAN; `true` uruchamia FR-009 | skierowanie do konsultanta |
| `drugi_pojazd_nr_rej` | nie | PATTERN: 2–10 znaków A–Z, 0–9 (także tablice zagraniczne) | szkody komunikacyjne |
| `policja_na_miejscu` / `nr_sprawy_policji` | nie | BOOLEAN / tekst do 50 znaków | szkody komunikacyjne i kradzieże |
| `zdjecia` | AC: tak, pozostałe: nie | RANGE: AC 1–10, pozostałe 0–10; każde ≤ 15 MB; JPEG, PNG, HEIC po zawartości | ocena szkody |
| `rachunek_wyplaty` | nie | PATTERN: IBAN PL (28 znaków) z poprawną sumą kontrolną; właściciel rachunku NOT_EMPTY, gdy podano rachunek | wypłata odszkodowania |
| `kontakt_telefon`, `kontakt_email` | tak | wstępnie z polisy; PATTERN numeru i adresu e-mail | kontakt likwidatora |
| `oswiadczenie_prawdziwosci` | tak | musi być `true` | podstawa zgłoszenia |
| `numer_szkody` | system | UNIQUE | identyfikacja szkody |
| `klucz_idempotencji` | system | UNIQUE w ramach zgłaszającego | ochrona przed duplikatem (FR-007) |
| `kanal`, `zglaszajacy`, `wersja_formularza` | system | ENUM kanału: `aplikacja`, `portal_agenta` | ślad audytowy (FR-022) |

**Szkic zgłoszenia** – te same pola bez wymagalności, z datą ostatniej edycji. Usuwany po 30 dniach (FR-010).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001:** 90% klientów kończy zgłoszenie szkody komunikacyjnej w aplikacji (od otwarcia formularza do numeru szkody, ze zdjęciami) w czasie do 15 minut.
- **SC-002:** Czas od zdarzenia do zarejestrowania szkody spada ze średnio 2 dni do najwyżej 1 dnia dla zgłoszeń z aplikacji i portalu.
- **SC-003:** 99% zgłaszających widzi numer szkody (lub potwierdzenie przyjęcia) w ciągu 1 minuty od wysłania.
- **SC-004:** Żadne wysłane zgłoszenie nie ginie, także przy niedostępności core'u (0 utraconych zgłoszeń w miesiącu).
- **SC-005:** Co najmniej 80% zgłoszeń nie wymaga dopytywania klienta przez likwidatora o brakujące dane. Wartość wyjściową trzeba zmierzyć przed startem.
- **SC-006:** Test penetracyjny przed startem nie wykazuje dostępu do cudzej polisy, zgłoszenia ani zdjęcia.

## Assumptions

- Kanały w tej wersji to aplikacja mobilna i portal agentów. Infolinia korzysta z portalu agenta albo zostaje przy obecnym procesie.
- Zgłaszający jest zalogowany. Logowanie i konto klienta już istnieją i nie są częścią tej specyfikacji.
- Limity (15 MB, 10 zdjęć, 30 dni szkicu, 10 zgłoszeń na dobę, 7 dni dla duplikatu) to wartości startowe do potwierdzenia przez likwidację i bezpieczeństwo.
- Okres retencji wysłanych zgłoszeń i zdjęć wynika z polityki retencji akt szkodowych Polaris i nie jest ustalany w tej specyfikacji.
- Teksty interfejsu są w plikach i18n (zmiana etykiety, jak w US-01, to mikropoprawka bez zmiany specyfikacji – konstytucja, zasada VII).

## Out of Scope

- **Zgłoszenie szkody z OC sprawcy przez poszkodowanego, który nie jest klientem Polaris.** [NEEDS CLARIFICATION: czy w tej wersji wystarczy przekierowanie na infolinię, czy potrzebny jest formularz bez logowania? To osobna specyfikacja z inną oceną ryzyka nadużyć.]
- Dane o zdrowiu i dokumentacja medyczna przy szkodach osobowych. Wymagają osobnej specyfikacji z oceną skutków dla ochrony danych (DPIA, konstytucja, zasada III).
- Szkody firm (MŚP).
- Automatyczna wycena szkody ze zdjęć i automatyczna wypłata (US-03 z pracy domowej 1).
- Zmiany w obliczeniach `LIKWSZK`.

## Requirement Completeness Checklist

- [x] Brak szczegółów implementacji (języków, frameworków, nazw tabel) w wymaganiach.
- [x] Każde wymaganie da się przetestować; każdy scenariusz akceptacyjny przełoży się na test automatyczny.
- [x] Kryteria sukcesu są mierzalne i niezależne od technologii.
- [x] Przypadki brzegowe opisane.
- [x] Zakres ograniczony (Out of Scope).
- [ ] Wszystkie `[NEEDS CLARIFICATION]` rozstrzygnięte. Zostały 3: numer szkody (FR-005), EXIF GPS (FR-014), zgłoszenie od osoby spoza Polaris (Out of Scope). Kolejny krok to `/speckit.clarify` z likwidacją, IOD i antyfraudem.
