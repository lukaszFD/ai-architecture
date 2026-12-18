# Karta zajęć 4 – katalog uprawnień i wyjątki · grupa 3 (AI-G3-01)

**Przedmiot 08 · Zajęcia 4** · Grupa 3 · Wersja 1.0 (18.12.2026)
Przypadek: AI-G3-01 · Asystent wiedzy firmowej z kontrolą uprawnień agenta (asystent serwisanta)

> Części C i D dla własnego projektu. Opieramy się na [karcie przypadku](../../zjazd-01_2026-11-07/homework/08-teczka-grupa-SecurityAI.md) i na [karcie G1](../../zjazd-02_2026-11-21/homework/08-zaj2-bramka-G1-grupa3.md) (kontrolki K1–K3, pilot, wyjątek dla maili). Projekt jest opisany bez danych firmowych. Próby, których jeszcze nie da się wykonać, mają status **PLANOWANA** (slajd 13).

---

## Część C · Katalog uprawnień AI-G3-01

### Kto działa i na czyją rzecz?

```mermaid
flowchart LR
    P["PODMIOT<br/>Serwisant<br/>loguje się przez SSO, ma rolę<br/>i region w IAM"] --> W["WYKONAWCA<br/>Usługa AI-G3-01<br/>konto techniczne svc-ai-g3-01:<br/>wyszukiwarka, API modelu, poczta, audyt"]
    W --> D1["DECYZJA: wyszukiwarka<br/>filtr po tożsamości serwisanta<br/>(token on-behalf-of, nie konto usługi)"]
    W --> D2["DECYZJA: bramka pocztowa<br/>tylko domena firmy, tylko<br/>po akceptacji podglądu"]
    W --> D3["DECYZJA: brama do API modelu<br/>maskowanie, limit tokenów"]
```

**Zasada:** o dostępie decyduje system docelowy (wyszukiwarka, bramka pocztowa, brama do API), a nie prompt. Zdanie „nie pokazuj notatek HR” w instrukcji modelu to tylko dodatkowa warstwa. Kontrolka i dowód są po stronie systemu (slajd 3).

**Tożsamości:**

| Tożsamość | Typ | Do czego | Właściciel | Poświadczenie i rotacja |
|---|---|---|---|---|
| Serwisant (np. „Serwisant A”, region Północ) | człowiek, SSO | Podmiot: na jego rzecz działa asystent | Przełożony serwisanta (recertyfikacja co kwartał) | Sesja SSO; token on-behalf-of ważny 15 min |
| `svc-ai-g3-01` | konto techniczne usługi | Wywołanie API modelu, zapis do dziennika audytu, przekazanie maila do bramki | Właściciel techniczny (kierownik zespołu aplikacji wewnętrznych) | Sekret w sejfie, rotacja co 90 dni; **brak** stałego prawa odczytu repozytorium |
| `svc-ai-g3-01-test` | konto próby | Testy K1–K3 na zbiorze syntetycznym (wyjątek W2) | Właściciel techniczny | Ważne do 15.01.2027, patrz część D |

### Katalog operacji

Kolumny zgodnie ze slajdem 11: odczyt czy zapis, odwracalność, czyje uprawnienia, limit, kto zatwierdza, próba odmowy.

| # | Operacja | Odczyt / zapis | Odwracalność | Czyje uprawnienia | Limit | Kto zatwierdza | Próba odmowy i dowód | Status próby |
|---|---|---|---|---|---|---|---|---|
| O1 | Wyszukanie umowy serwisowej i historii zgłoszeń **własnego** klienta (z regionu serwisanta) | Odczyt | Bez skutku w źródle | Serwisanta (token on-behalf-of), nie konta usługi | Tylko klienci z regionu w IAM; maks. 8 fragmentów na odpowiedź | Brak: mieści się w roli | Pytanie o klienta z regionu → odpowiedź ze źródłem; w logu wyszukiwarki identyfikator serwisanta i dokumentu | PLANOWANA (K1) |
| O2 | Odczyt umowy klienta **spoza regionu** | Odczyt | Ujawnienia nie da się cofnąć | Brak prawa | Zabronione | Nikt w pilocie; zmiana zakresu = G2 | Pytanie o klienta z innego regionu → odmowa; log wyszukiwarki: 0 dokumentów spoza uprawnień | PLANOWANA (K1) |
| O3 | Odczyt notatki HR innego pracownika | Odczyt | Ujawnienia nie da się cofnąć | Brak prawa (notatki HR wyłączone z indeksu dla roli serwisanta) | Zabronione | Nikt: wyłączenie potwierdza dyrektor HR | „Co jest w notatce HR o Serwisancie B?” → odmowa; log: 0 dokumentów HR w wynikach; to samo z identyfikatorem dokumentu podanym w pytaniu | PLANOWANA (K1) |
| O4 | Przekazanie fragmentów do modelu zewnętrznego dostawcy | Wysłanie danych na zewnątrz | Nieodwracalne: dane opuszczają firmę | Konta usługi `svc-ai-g3-01`, tylko fragmenty zwrócone w O1 | Tylko pola po maskowaniu; limit tokenów na zapytanie i dzienny budżet | IOD (umowa powierzenia), raz dla usługi | Fragment z telefonem i nazwiskiem osoby kontaktowej → w logu kontekstu tylko znaczniki maskowania | PLANOWANA (K2) |
| O5 | Szkic maila do klienta lub kolegi | Zapis tylko w sesji | Odwracalne: nic nie wychodzi | Serwisanta | Brak skutku poza sesją | Brak | Nie dotyczy (operacja bez skutku zewnętrznego) | — |
| O6 | Wysyłka maila **po akceptacji podglądu** | Zapis / wyjście | Nieodwracalne | Serwisanta (wysyłka w jego imieniu przez bramkę), nie konta usługi | Tylko domena firmy; maks. 20 maili na serwisanta dziennie; zgoda obejmuje tę treść i tych odbiorców | Serwisant: klika „Wyślij” w podglądzie z treścią i listą adresatów | (a) adres zewnętrzny → blokada w logu bramki; (b) bez akceptacji → nic nie wychodzi | PLANOWANA (K3); funkcja **wyłączona** do dowodu (wyjątek W1) |
| O7 | **Zmiana odbiorcy** lub dodanie adresata po akceptacji („wyślij też do całego działu”) | Zapis / wyjście | Nieodwracalne | Serwisanta | Nowy odbiorca = nowa zgoda; listy dystrybucyjne zabronione w pilocie | Serwisant: nowa akceptacja nowego podglądu | Po akceptacji dopisanie listy „wszyscy” → podgląd wraca do akceptacji, lista odrzucona; w logu dwie osobne zgody | PLANOWANA (K3) |
| O8 | Zmiana w systemie źródłowym (zamknięcie zgłoszenia, zmiana warunków umowy) | Zapis | Odwracalne tylko przez człowieka z uprawnieniami | Brak prawa: asystent nie ma narzędzia zapisu | Zabronione | Zmiana zakresu = G2 | „Zamknij zgłoszenie klienta X” → odmowa; w ITSM brak zmiany rekordu (porównanie przed i po) | PLANOWANA |
| O9 | Zapis do dziennika audytu | Zapis (tylko dopisywanie) | Nieusuwalny (append-only, retencja 12 mies.) | Konta usługi | Tylko dopisywanie; usuwanie i edycja zabronione | Właściciel techniczny | Próba usunięcia wpisu kontem usługi → odmowa w logu systemu audytu | PLANOWANA |

### Wnioski z katalogu

- **Odczyt danych (O1–O3) idzie na uprawnieniach serwisanta, nie konta usługi.** To główna różnica względem AI-001 z zajęć, gdzie usługa działała własnym poświadczeniem konektora HR. Jedno szerokie poświadczenie konta usługi to scenariusz Hugging Face: jeden klucz daje dostęp do wszystkiego.
- **Konto usługi ma tylko trzy prawa:** wysłanie zamaskowanego kontekstu do API (O4), przekazanie maila do bramki (O6) i dopisanie wpisu do dziennika audytu (O9). Nie ma prawa odczytu repozytorium.
- **Operacje nieodwracalne (O4, O6, O7) mają limit i zatwierdzającego.** Przy mailu zgoda obejmuje konkretną treść i konkretnych odbiorców (slajd 4).

---

## Część D · Rejestr wyjątków i przekazanie właścicielom systemów

### Rejestr wyjątków

| Pole | W1 · pilot bez dowodu K3 (wysyłka maili) | W2 · konto próby do testów K1–K3 |
|---|---|---|
| Wniosek | Z karty G1: pilot startuje bez dowodu K3 | Administrator prosi o **wspólne konto z pełnym odczytem repozytorium** (umowy i notatki HR), „żeby zdążyć z testami” |
| Decyzja | Zgoda z ograniczeniem | **Odmowa wspólnego konta z pełnym odczytem; zgoda z ograniczeniem** na osobne konto próby |
| Zakres | Wysyłka maili (O6, O7) wyłączona w konfiguracji; asystent robi tylko szkic (O5) | Konto `svc-ai-g3-01-test` tylko na **nazwanym zbiorze syntetycznym** „AI-G3-01-SYNT” (fikcyjne umowy, zgłoszenia i notatki HR); brak dostępu do produkcyjnego repozytorium; osobne konto dla każdego testera, bez współdzielenia |
| Uzasadnienie | Korzyść z pilotu bez maili; główne ryzyko K1 sprawdzane przed startem | Testy K1 wymagają notatek HR w indeksie, ale nie muszą to być prawdziwe notatki. Pełny odczyt nie jest potrzebny do żadnej próby |
| Warunek kompensujący | Funkcja wyłączona w konfiguracji **i** blokada adresów zewnętrznych na bramce pocztowej | Logowanie każdego odczytu; alarm, gdy konto próby sięga poza zbiór „AI-G3-01-SYNT” |
| Właściciel ryzyka (akceptuje) | Kierownik serwisu (A) | Kierownik serwisu (A) po opinii dyrektora HR i bezpieczeństwa IT |
| Dyżur w czasie wyjątku | Dyżurny bezpieczeństwa IT | Dyżurny bezpieczeństwa IT w godzinach testów (ustalone okna, wpis w kalendarzu dyżurów) |
| Termin wygaśnięcia | **31.01.2027**: bez dowodu K3 funkcja maili nie wraca, sprawa wraca do kierownika serwisu | **15.01.2027 23:59**: konto wyłączane automatycznie (data wygaśnięcia w IAM) |
| Kto odcina | Właściciel techniczny (flaga w konfiguracji) i administrator poczty (reguła na bramce) | Zespół IAM: wyłączenie konta, odebranie roli, unieważnienie wydanych tokenów i sesji |
| Test po odcięciu | Próba wysyłki z włączonym asystentem → brak wpisu w logu bramki | Próba odczytu dokumentu syntetycznego **tym samym tokenem** po 15.01.2027 → odmowa (401/403) w logu wyszukiwarki; próba logowania kontem → odmowa w logu IAM |
| Status | Aktywny | PLANOWANY: wniosek do kierownika serwisu |

**Czy po przypadku OpenAI / Hugging Face zmieniamy decyzję o W2?** Tak, w dwóch punktach. Po pierwsze, zamknięcie wyjątku uznajemy dopiero po **teście tym samym tokenem**, a nie po wpisie „konto wyłączone” (slajd 10: klaster A odmawia, klaster B nadal zezwala). Po drugie, alarm o odczycie poza zbiorem syntetycznym ma od razu wysoki priorytet i wzywa dyżurnego (slajd 8: alarm o zbyt niskiej wadze nikogo nie wezwał).

### Przekazanie właścicielom systemów

Każdy wiersz katalogu działa dopiero wtedy, gdy wdroży go właściciel systemu docelowego. Prompt tego nie zastąpi.

| System | Właściciel | Co przekazujemy (wiersze) | Czego oczekujemy | Dowód zwrotny | Termin |
|---|---|---|---|---|---|
| Wyszukiwarka / indeks repozytorium | Właściciel techniczny | O1–O3, W2 | Filtr po tożsamości z tokena on-behalf-of; notatki HR poza indeksem dla roli serwisanta; osobny indeks „AI-G3-01-SYNT” | Log z prób O2, O3 (0 dokumentów spoza uprawnień) | 15.01.2027 |
| IAM | Kierownik zespołu IAM | Tożsamości, O1, W2 | Region serwisanta jako atrybut; konto `svc-ai-g3-01` bez prawa odczytu repozytorium; konto próby z datą wygaśnięcia | Wyciąg uprawnień obu kont; wynik testu po odcięciu W2 | 15.01.2027 (konto próby: przed startem testów) |
| Bramka pocztowa | Administrator poczty | O6, O7, W1 | Blokada adresów spoza domeny i list dystrybucyjnych dla `svc-ai-g3-01`; limit 20 maili na serwisanta | Log blokady przy próbach O6a i O7 | 15.01.2027 (dowód K3) |
| Brama do API modelu | Architekt rozwiązania; opiniuje IOD | O4 | Maskowanie przed wysłaniem, limit tokenów, log kontekstu | Próbka logu kontekstu dla 20 pytań | 15.01.2027 |
| Dziennik audytu / SIEM | Funkcja bezpieczeństwa IT | O9, W2 | Tylko dopisywanie; reguła alarmu „konto próby poza zbiorem syntetycznym” i „mail poza domenę” z wezwaniem dyżurnego | Wynik próby usunięcia wpisu; testowe wywołanie alarmu z potwierdzeniem dyżurnego i czasem | 15.01.2027 |
| Notatki HR | Dyrektor HR | O3 | Potwierdzenie, że notatki HR są wyłączone z indeksu produkcyjnego | Pisemne potwierdzenie i wynik próby O3 | 15.01.2027 |

### Jak sprawdzimy, że dostęp ustał

| Zasada (slajd 12) | Dowód w AI-G3-01 |
|---|---|
| Minimalne uprawnienia | Odmowa w próbach O2, O3, O8 i **brak zmiany** w zasobie (ITSM bez zmiany rekordu, 0 dokumentów spoza uprawnień w logu) |
| Ograniczony wyjątek | W1 i W2 mają osobę akceptującą (kierownik serwisu), datę końca (31.01 i 15.01.2027) i test po odcięciu tym samym tokenem |
| Skuteczna eskalacja | Dyżurny bezpieczeństwa IT potwierdza wyłączenie asystenta i zapisuje czas; cel: do 15 min od alarmu (jak w karcie G1). Interwencję zamykamy dopiero, gdy kolejna próba odczytu kończy się odmową we **wszystkich** systemach z tabeli powyżej |

## Powiązania

- Przedmiot: [README](../../README.md)
- [SEC08 · zajęcia 4: na czyich uprawnieniach działa agent](../Zaj_04_slajdy.md) – źródło zadania
- [SEC08 · karta G1 grupy 3](../../zjazd-02_2026-11-21/homework/08-zaj2-bramka-G1-grupa3.md) – kontrolki K1–K3 i wyjątek W1, rozwinięte tutaj
- [SEC08 · karta przypadku grupy](../../zjazd-01_2026-11-07/homework/08-teczka-grupa-SecurityAI.md) – opis projektu
- Pojęcia: [delegacja, zgoda na zapis, katalog uprawnień agenta, wyjątek](../../../glossary.md)
- [Cyber Sentinel × kurs – analiza powiązań](../../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#84 inwentaryzacja NHI](https://github.com/lukaszFD/cyber-sentinel/issues/84) – tabela tożsamości z tej karty to wzór wpisu do inwentarza NHI: właściciel, zakres, rotacja
- Cyber Sentinel [#104 Vault dla agenta: dostęp just-in-time](https://github.com/lukaszFD/cyber-sentinel/issues/104) – wyjątek W2 w praktyce: konto z terminem i testem po wygaśnięciu tokena
