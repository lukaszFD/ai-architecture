# Praca domowa 4: katalog uprawnień i wyjątki

Przedmiot: ASAI-SEC08 – Security, AI governance i EU AI Act jako wymagania dla IT · zjazd 3 (6.12.2026) · prowadzący: Marek Spyrzewski
Grupa 3 · przypadek AI-G3-01: asystent wiedzy firmowej z kontrolą uprawnień agenta (asystent serwisanta)
Źródło zadania: [`../Zaj_04_slajdy.md`](../Zaj_04_slajdy.md#praca-domowa-po-zajęciach-4-katalog-i-wyjątki-1657–1700) (slajd 13 prezentacji `Zaj_04_slajdy.pptx`). Termin: sobota 9.01.2027, 23:59, Discord.
Link do repozytorium: https://github.com/lukaszFD/ai-architecture/tree/main/08-ASAI-SEC08-security-governance/zjazd-03_2026-12-06/homework

## Zadanie

Dla własnego projektu wypełnić części C i D karty zajęć 4: katalog uprawnień agenta, rejestr wyjątków i przekazanie wymagań właścicielom systemów. Próby, których jeszcze nie da się wykonać, oznaczyć jako planowane.

## Do oddania

| Plik | Co zawiera |
|---|---|
| [08-zaj4-katalog-uprawnien-grupa3.md](08-zaj4-katalog-uprawnien-grupa3.md) | Część C: tożsamości i katalog 9 operacji asystenta (odczyt/zapis, odwracalność, czyje uprawnienia, limit, zatwierdzający, próba odmowy). Część D: rejestr dwóch wyjątków, przekazanie wymagań do 6 systemów i dowody, że dostęp ustał. |

## Kluczowe tezy

- **Odczyt danych idzie na uprawnieniach serwisanta (on-behalf-of), a nie konta usługi.** Konto techniczne asystenta ma tylko trzy wąskie prawa: zamaskowany kontekst do API, przekazanie maila do bramki i dopisanie wpisu w dzienniku audytu.
- **O dostępie decyduje system docelowy, a nie prompt.** Każdy wiersz katalogu ma właściciela systemu, który wdraża kontrolkę i oddaje dowód.
- **Wspólne konto z pełnym odczytem do testów: odmowa.** Zamiast niego jest osobne konto próby na zbiorze syntetycznym, z terminem i testem po odcięciu wykonanym tym samym tokenem.
- **Zgoda na wysyłkę obejmuje tę treść i tych odbiorców.** Zmiana odbiorcy wymaga nowej akceptacji.

## Wnioski i uwagi z przygotowania

- **Brak pliku karty zajęć 4.** Slajd 13 każe odesłać „cały plik karty zajęć 4”, ale tego pliku nie ma w materiałach w repo. Strukturę części C i D odtworzyłem ze slajdów 5, 11, 12 i 13 (C: katalog uprawnień, D: wyjątki i przekazanie). Przed oddaniem treść trzeba przenieść do oficjalnego szablonu.
- **Wszystkie próby mają status PLANOWANA.** W karcie G1 wyniki K1, K2 i testu odłączenia miały być gotowe do 15.12.2026. W repo nie ma tych wyników, więc ich nie wpisuję. Jeśli grupa je ma, zmienić statusy prób O1–O4.
- **Przypadek OpenAI / Hugging Face zmienił decyzję o wyjątku W2.** Zamknięcie wyjątku wymaga testu tym samym tokenem we wszystkich systemach, a alarm o odczycie poza zakresem musi od razu wzywać dyżurnego.
- Limity (8 fragmentów, 20 maili dziennie, 15 minut na odłączenie) to propozycje grupy do potwierdzenia z właścicielami systemów.

## Odniesienie do praktyki w banku

- Rozdzielenie **podmiotu i wykonawcy** to w IAM wzorzec delegacji (OAuth token exchange / on-behalf-of). Pozwala to uniknąć problemu „confused deputy”, czyli konta technicznego o szerokich uprawnieniach, które wykonuje polecenia użytkownika o węższych.
- Konto próby z datą wygaśnięcia, właścicielem i testem po odcięciu to praktyka PAM: dostęp just-in-time i break-glass z rozliczeniem zamiast stałych kont serwisowych.
- Tabela tożsamości z części C to gotowy wpis do inwentarza tożsamości nieludzkich (NHI) i do recertyfikacji uprawnień.

## Powiązania

- Przedmiot: [README](../../README.md)
- [SEC08 · zajęcia 4](../Zaj_04_slajdy.md) – źródło zadania
- [SEC08 · karta G1 grupy 3](../../zjazd-02_2026-11-21/homework/08-zaj2-bramka-G1-grupa3.md) – poprzednia praca: kontrolki K1–K3 i wyjątek dla maili
