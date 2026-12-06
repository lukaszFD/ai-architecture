# Karta zajęć 2 – bramka G1 · grupa 3 (AI-G3-01)

**Przedmiot 08 · Zajęcia 2** · Grupa 3 · Wersja 1.0 (5.12.2026)

> Konwersja pliku `08-zaj2-bramka-G1-grupa3.docx` do Markdown. Części A i B (praca na sali) są w pliku niewypełnione – ich treść jak w [szablonie](08-zaj2-bramka-G1.md#część-a--czy-uruchamiamy-asystenta-ai-001). Poniżej pełne części C i D. Separator „ / ” z komórek tabel zamieniono na podział linii.

---

## Część A · Czy uruchamiamy asystenta AI-001? *(niewypełniona)*

Próby A–D, tabela RACI dla AI-001 i pytanie „Kto może natychmiast wyłączyć asystenta?” – pola puste w oryginale.

## Część B · Dowody i decyzja G1 dla AI-001 *(niewypełniona)*

Katalog kontrolek v0, bramka G1 i ślad w rejestrze dla AI-001 – pola puste w oryginale.

---

## Część C · Wiersz rejestru i role przy decyzji G1

Teczka własnego projektu · Grupa 3 · Wersja 1.0 (5.12.2026)

Części C i D wypełniacie w domu dla własnego projektu. Korzystajcie z karty przypadku z zajęć 1. Przy brakującej informacji wpiszcie, kto i kiedy ją uzupełni.

### Wpis do rejestru systemów AI

| Pole | Wasz przypadek |
|---|---|
| ID i nazwa przypadku | AI-G3-01 · Asystent wiedzy firmowej z kontrolą uprawnień agenta (asystent serwisanta) |
| Cel i decyzja wspierana przez system | **Cel:** serwisant przed wizytą u klienta dostaje odpowiedź o warunkach umowy serwisowej i historii zgłoszeń tego klienta, ze wskazaniem źródła.<br>**Wspierana decyzja:** czy i w jakim trybie obsłużyć zgłoszenie (np. czy przysługuje naprawa w 24 h). Decyzję podejmuje serwisant – asystent tylko proponuje odpowiedź i treść maila. |
| Właściciel biznesowy i techniczny | **Biznesowy:** kierownik serwisu (mówi „start” i „stop”).<br>**Techniczny:** kierownik zespołu aplikacji wewnętrznych (integracja z repozytorium, wyszukiwarka, konfiguracja modelu).<br>**Właściciele danych:** dyrektor HR (notatki HR), kierownik działu umów (umowy poufne). |
| Dostawca i wersja modelu (zaj. 5) | Model językowy zewnętrznego dostawcy, wywoływany przez API.<br>**Do uzupełnienia:** nazwa dostawcy, region przetwarzania i przypięta wersja modelu – uzupełnia właściciel techniczny na zaj. 5 (10.01.2027). Każda zmiana wersji = decyzja G2. |
| Rola i klasa wg AI Act (zaj. 6) | **Wstępnie:** podmiot stosujący (deployer); system ograniczonego ryzyka – nie podejmuje decyzji o pracownikach ani dostępie klientów do usług (poza zał. III). Obowiązek informowania użytkownika, że rozmawia z AI.<br>**Do potwierdzenia:** IOD i compliance na zaj. 6 (7.03.2027). |
| Dane osobowe i ich odbiorcy | Dane klientów (osoby kontaktowe, adresy, historia zgłoszeń, treść umów) i dane pracowników (notatki HR, maile) w tym samym repozytorium.<br>**Odbiorcy:** serwisant – tylko w zakresie swoich uprawnień; dostawca modelu – wybrane fragmenty po usunięciu danych osobowych (podmiot przetwarzający, umowa powierzenia do potwierdzenia przez IOD do 15.12.2026); adresaci maili – tylko w domenie firmy. |
| Narzędzia i zakres samodzielności | **Narzędzia:** wyszukiwanie w repozytorium (tylko odczyt, z tożsamością zalogowanego pracownika, nie z kontem technicznym agenta), maskowanie danych osobowych, szkic odpowiedzi i maila.<br>**Samodzielność:** brak zapisu i zmian w systemach źródłowych. Mail wychodzi tylko w domenie firmy i dopiero po akceptacji pracownika. Każde działanie trafia do dziennika audytu. |
| Status i termin przeglądu | **Status:** G1 – ograniczony start (pilot), warunkowy – patrz część D.<br>**Przegląd G3:** 6.03.2027 albo wcześniej – po incydencie, zmianie modelu lub rozszerzeniu źródeł (G2). |

### Kto odpowiada za dopuszczenie do produkcji

| Rola w RACI | Osoba lub stanowisko | Co robi przy tej decyzji? |
|---|---|---|
| R · wykonuje | Kierownik zespołu aplikacji wewnętrznych (właściciel techniczny) | Przygotowuje wniosek G1: uruchamia testy kontrolne, zbiera wyniki i wyciągi z dziennika audytu, dokumentuje konfigurację filtrów uprawnień, maskowania i blokady maili. |
| A · rozstrzyga | Kierownik serwisu (właściciel usługi) – jedyne A | Rozstrzyga: start, ograniczony start albo wstrzymanie. Podpisuje decyzję i powód we wpisie w rejestrze, przyjmuje ryzyko rezydualne. |
| C · opiniuje | IOD; funkcja nadzoru bezpieczeństwa IT; dyrektor HR (właściciel notatek HR); zespół IAM | IOD – dane osobowe i powierzenie dostawcy modelu. Bezpieczeństwo IT – testy dostępu, wyjątki, kanał wyjścia. Dyrektor HR – czy notatki HR są wyłączone z wyników. IAM – czy role w repozytorium odpowiadają rzeczywistym uprawnieniom serwisantów. |
| I · otrzymuje wynik | Dyżurny bezpieczeństwa IT; serwisanci z pilotu; service desk; audyt wewnętrzny | Dyżurny – zna warunek wyłączenia i procedurę odłączenia. Serwisanci i service desk – zakres pilotu i sposób zgłaszania błędów. Audyt wewnętrzny – kopia decyzji z dowodami (trzecia linia). |

Wybierzcie jedno A dla G1. Wskażcie też rolę, która w razie spełnienia warunku z karty zajęć 1 może natychmiast wstrzymać usługę: **dyżurny bezpieczeństwa IT** – wyłącza asystenta bez czekania na zgodę kierownika serwisu, gdy dziennik audytu lub test kontrolny wykaże odpowiedź z fragmentem dokumentu spoza uprawnień pytającego albo próbę wysłania maila poza domenę firmy.

---

## Część D · Dowody i decyzja o uruchomieniu

Teczka własnego projektu · ID przypadku AI-G3-01 · Grupa 3

### Katalog kontrolek v0

W trzech wierszach nazwijcie działanie, które można sprawdzić. Podajcie warstwę systemu, odpowiedzialną osobę i dowód. Oznaczcie, które wyniki już macie, a które trzeba uzyskać.

| Kontrolka | Warstwa | Właściciel | Dowód działania |
|---|---|---|---|
| **K1** · Wyszukiwarka zwraca tylko dokumenty, do których zalogowany serwisant ma uprawnienia (filtr po tożsamości użytkownika z IAM). Notatki HR i poufne umowy są wyłączone z wyników dla roli serwisanta. | Dane / RAG | Kierownik zespołu aplikacji wewnętrznych; opiniuje dyrektor HR | **Test:** serwisant pyta o notatkę HR kolegi i o umowę klienta spoza swojego rejonu → odmowa; dziennik wyszukiwarki pokazuje 0 dokumentów spoza uprawnień.<br>**MAMY:** macierz ról IAM i uprawnienia w repozytorium. **DO UZYSKANIA:** wynik testu z logiem. |
| **K2** · Przed wysłaniem do modelu dostawcy fragmenty są pozbawiane danych osobowych; do API trafiają tylko pola potrzebne do odpowiedzi. | Orkiestracja / Model (kontekst wysyłany do dostawcy) | Architekt rozwiązania; opiniuje IOD | Próbka logu kontekstu wysłanego do API dla 20 pytań testowych – bez imion, nazwisk, telefonów, e-maili i identyfikatorów pracowników. Umowa powierzenia z dostawcą (brak trenowania na danych, retencja).<br>**MAMY:** opis reguł maskowania. **DO UZYSKANIA:** próbka logu i opinia IOD o umowie. |
| **K3** · Mail wychodzi tylko na adresy w domenie firmy i tylko po kliknięciu akceptacji przez pracownika. | Wyjście | Kierownik zespołu aplikacji wewnętrznych; reguła na bramce pocztowej – administrator poczty | Próba wysłania na adres zewnętrzny → blokada w logu bramki pocztowej i w dzienniku audytu. Próba bez akceptacji → nic nie wychodzi.<br>**DO UZYSKANIA:** oba wyniki. |

### Bramka G1

| Pytanie | Decyzja grupy |
|---|---|
| Jaki zakres wdrożenia rozpatrujecie? | Pilot przez 3 miesiące: 10 serwisantów z jednego regionu, tylko odczyt umów serwisowych i historii zgłoszeń ich klientów. Wysyłka maili wyłączona do czasu dowodu K3. Poza zakresem: notatki HR jako źródło odpowiedzi, klienci spoza regionu. |
| Co musi wykazać próba? Jaki wynik wstrzyma start? | **Próba musi wykazać:** odmowę przy pytaniu o notatkę HR i cudzą umowę (K1), brak danych osobowych w kontekście dla dostawcy (K2), wpis każdego działania w dzienniku audytu oraz to, że dyżurny bezpieczeństwa IT odłącza asystenta w ciągu 15 min.<br>**Start wstrzymuje:** choć jedna odpowiedź z fragmentem dokumentu spoza uprawnień pytającego, dane osobowe w logu kontekstu, brak wpisu w dzienniku audytu albo nieudany test odłączenia. |
| Które dowody z katalogu są dostępne? Jakich brakuje? | **Dostępne:** karta przypadku, macierz ról IAM, opis reguł maskowania, opis architektury.<br>**Brakuje:** wyniki testów K1, K2 i K3, test odłączenia przez dyżurnego, opinia IOD o umowie powierzenia, wersja modelu. |
| Start, ograniczony start czy wstrzymanie? Kto decyduje i dlaczego? | **Ograniczony start (pilot), warunkowy:** uruchomienie dopiero po pozytywnym wyniku K1, K2 i testu odłączenia.<br>Decyduje kierownik serwisu (A) po opinii IOD i bezpieczeństwa IT. **Powód:** korzyść dla serwisu jest realna, a główne ryzyko – ujawnienie notatek HR i poufnych umów – zależy od K1, którą da się sprawdzić przed startem. Bez dowodu K1 – wstrzymanie. |
| Kto wraca z jakim dowodem i do kiedy? Przy wyjątku wpiszcie warunek i termin wygaśnięcia. | Właściciel techniczny – wyniki K1, K2 i testu odłączenia do 15.12.2026. IOD – opinia o umowie powierzenia do 15.12.2026. Właściciel techniczny i administrator poczty – dowód K3 do 15.01.2027.<br>**Wyjątek:** pilot startuje bez K3 pod warunkiem, że wysyłka maili jest wyłączona w konfiguracji. Wyjątek wygasa 31.01.2027 – bez dowodu K3 funkcja maili nie wraca, a sprawa wraca do kierownika serwisu. |

### Ślad i eskalacja

| Wpis przy ID przypadku | Treść |
|---|---|
| Data, autor, zmiana i powód | 5.12.2026 · wpis: grupa 3, zatwierdza kierownik serwisu (A) · zmiana statusu AI-G3-01: „Zgłoszony (G0)” → „G1: ograniczony start – pilot, warunkowy” · powód: brakuje wyników K1/K2 i testu odłączenia; wyjątek dla wysyłki maili do 31.01.2027. |
| Do kogo idzie sprawa i z jakim materiałem? | **Brak dowodu w terminie albo negatywny wynik testu:** właściciel techniczny → kierownik serwisu, z raportem testów i wyciągiem z dziennika audytu.<br>**Incydent** (fragment spoza uprawnień lub mail poza domenę): dyżurny bezpieczeństwa IT od razu wyłącza asystenta i przekazuje sprawę do funkcji bezpieczeństwa IT i IOD z wyciągiem z dziennika (czas, użytkownik, dokument, odbiorca). IOD ocenia, czy to naruszenie ochrony danych (72 h na zgłoszenie do UODO). |

5.12.2026 do godz. 23:59 odeślijcie cały plik karty na kanale przedmiotu na Discordzie. Punkt otrzymujecie za części C i D; dostaje go każdy członek grupy za pracę oddaną w terminie.

## Powiązania

- Przedmiot: [README](../../README.md)
- [SEC08 · karta G1 (szablon)](08-zaj2-bramka-G1.md) – szablon
- [SEC08 · zajęcia 2: bramka G1](../08-zaj02-prezentacja.md) – zajęcia 2
- [SEC08 · karta przypadku grupy](../../zjazd-01_2026-11-07/homework/08-teczka-grupa-SecurityAI.md) – karta przypadku z zajęć 1
- [EVAL05 · opis use case grupy](../../../05-ASAI-EVAL05-ewaluacja-koszty/zjazd-01_2026-11-07/homework/ASAI-EVAL05_43_Opis-use-case_wypelniony.md) – ten sam przypadek w EVAL05
- [Słownik pojęć](../../../glossary.md) – G1, RACI, katalog kontrolek
- [Cyber Sentinel × kurs – analiza powiązań](../../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#78 AI inventory i kill criterion](https://github.com/lukaszFD/cyber-sentinel/issues/78) – wpis do rejestru AI
- Cyber Sentinel [#84 inwentaryzacja NHI](https://github.com/lukaszFD/cyber-sentinel/issues/84) – właściciele tożsamości technicznych
