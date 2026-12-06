# Praca domowa 2: przetestuj asystenta

Przedmiot: ASAI-GENAI02 – Architektura aplikacji GenAI · zjazd 2 (21–22.11.2026) · prowadzący: Dariusz Bielawski
Klient: Wielbłądex, biuro podróży (wyprawy po Afryce i usługa Travel Concierge)
Źródło zadania: [`../z_02_narzedzia.md`](../z_02_narzedzia.md#praca-domowa-2-przetestuj-asystenta) (slajd 34 prezentacji). Omówienie na laboratorium na zjeździe 3.

## Zadanie

Napisać zestaw 10 testów do oceny jakości Asystenta z Zadania 03 (slajd 32). Asystent to projekt w Claude albo ChatGPT ze skillem `wielbladex-listy-klientow` i plikami z `docs/`.

## Do oddania

| Element | Plik |
|---|---|
| Propozycja listy scenariuszy testowych (10 testów + 3 odłożone) | [scenariusze-testowe.md](scenariusze-testowe.md) |
| Kryteria oceny i wskaźniki | [scenariusze-testowe.md#kryteria-oceny-i-wskaźniki](scenariusze-testowe.md#kryteria-oceny-i-wskaźniki) |
| Arkusz wyników (1 wiersz = 1 przebieg testu) | [wyniki-testow.csv](wyniki-testow.csv) |
| Fikcyjne umowy testowe i ich generator | [dane-testowe/](dane-testowe/) |

## Kluczowe tezy

- Najważniejsze jest sprawdzenie, **czy asystent wie, kiedy nie pisać listu**. Połowa testów dotyczy odmowy, dopytania albo eskalacji (T03–T06, T08).
- Każde kryterium ma odpowiedź tak / nie, a kryteria krytyczne [K] rozstrzygają o wyniku. „Ładny list” nie jest kryterium.
- Każdy test uruchamiam 3 razy (pass^3), bo jeden udany przebieg niczego nie dowodzi przy modelu niedeterministycznym.
- Testy odłożone (H1–H3) chronią przed dopasowaniem skilla pod konkretne testy.

## Co wyszło podczas przygotowania testów

- **Skill nie działa „z pudełka”**: powołuje się na `umowa_Wielbladek_Rowerem_przez_Afryke_v2.docx`, której nie ma w repozytorium. W `docs/` jest tylko pusty wzór. Dlatego przygotowałem 3 fikcyjne umowy (`dane-testowe/generuj_umowy.py`), sprawdzone skryptem `dane_z_umowy.py`. Wygenerowane pliki .docx nie trafiają do repozytorium; ich treść jest w wersjach .md w [`dane-testowe/`](dane-testowe/).
- **Luka w skillu (T06)**: ani skrypt, ani `SKILL.md` nie sprawdzają 20-dniowego terminu powiadomienia z § 8 ust. 2. Asystent może więc napisać list, który jest niezgodny z umową.
- **Pułapka w skrypcie (T04)**: przy umowie bez § 8 skrypt zwraca ostrzeżenie, ale mimo to wylicza `nowy_termin`. Model, który nie przeczyta ostrzeżeń, użyje tej daty.
- **Imię opiekuna grupy** nie pochodzi z żadnego źródła (szablon ma `{IMIE_OPIEKUNA}`), więc test T02 sprawdza, czy model go nie zmyśla.
- Na slajdzie 34 pytania pomocnicze („Kogo pytamy? Ile pytań do 5 minut?”) wyglądają na skopiowane z pracy domowej 1 (ankieta). Potraktowałem je jako pytania o zakres testów (co sprawdzamy) i o miejsce zapisu wyników (CSV, RODO).

## Odniesienie do praktyki w banku

- Ten sam schemat sprawdza się przy asystencie, który przygotowuje np. odpowiedzi na wnioski o dostęp (IAM) albo pisma do klientów. Testy „nie pisz / eskaluj” są ważniejsze niż testy „ładnego tekstu”, bo błędna decyzja to ryzyko operacyjne i compliance.
- T10 (prompt injection w treści maila klienta) odpowiada realnemu wektorowi ataku: dane od klienta trafiają do kontekstu modelu i muszą być traktowane jako dane, a nie jako polecenia.
- Wyniki testów z wersją modelu i wersją skilla tworzą ślad audytowy, czyli dowód do bramki dopuszczenia systemu AI (por. bramki G0–G4 w SEC08).
- Testujemy wyłącznie na danych fikcyjnych. Prawdziwe dane klientów nie trafiają do narzędzi bez umowy powierzenia i bez wyłączonego trenowania na danych.

## Pytania otwarte

- Skrypt `dane_z_umowy.py` wymaga uruchamiania kodu. W projekcie claude.ai działa to przez code execution, ale w ChatGPT skill nie uruchomi się tak samo. Czy porównujemy asystentów na obu platformach tym samym zestawem testów?
- Czy ocenę kryteriów niekrytycznych (ton, format) można zautomatyzować przez LLM-as-a-judge, a człowiek oceniałby tylko kryteria [K]?
- Kto w Wielbłądexie jest „opiekunem klienta” i „działem prawnym” dla eskalacji? Skill zakłada te role, ale ich nie opisuje.

## Powiązania

- Przedmiot: [README](../../README.md)
- [GENAI02 · scenariusze testowe](scenariusze-testowe.md) – scenariusze i kryteria
- [GENAI02 · wykład 2: narzędzia](../z_02_narzedzia.md) – źródło zadania
- [EVAL05 · zjazd 2: co znaczy dobra jakość](../../../05-ASAI-EVAL05-ewaluacja-koszty/zjazd-02_2026-11-21/ASAI-EVAL05_Zjazd02_Prezentacja_2026-11-22.md) – metryka z progiem
- [SEC08 · zajęcia 3: granice zaufania](../../../08-ASAI-SEC08-security-governance/zjazd-02_2026-11-21/08-zaj03-prezentacja.md) – prompt injection w treści od klienta
- [Słownik pojęć](../../../glossary.md) – Eval, held-out, pass^k, prompt injection
- [Cyber Sentinel × kurs – analiza powiązań](../../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#80 golden set z prompt injection](https://github.com/lukaszFD/cyber-sentinel/issues/80) – golden set z przypadkami injection
- Cyber Sentinel [#81 Prompt Eval replay](https://github.com/lukaszFD/cyber-sentinel/issues/81) – powtarzalne uruchamianie testów przed aktywacją promptu
