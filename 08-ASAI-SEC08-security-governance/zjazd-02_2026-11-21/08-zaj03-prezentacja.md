# Którędy mogą wyjść dane pracownika?

**Przedmiot 08 · Wykład 3** – Granice zaufania w asystencie AI-001 i przypadek EchoLeak
**Prowadzący:** Marek Spyrzewski
**Data:** niedziela, 22 listopada 2026, zjazd 2

> Konwersja pliku `08-zaj03-prezentacja.pptx` (11 slajdów) do Markdown. Przy tytułach slajdów zachowano godziny z harmonogramu zajęć.

---

## Sześć rzeczy pod hasłem AI (15:25–15:30): co zespół nazywa „AI”?

| Element rozwiązania | Przykład | O co zapytać właściciela? |
|---|---|---|
| Reguły | Formularz kieruje sprawę do HR | Kto zmienia warunek? |
| Model predykcyjny | Ocena pilności sprawy | Kogo krzywdzi błędna ocena? |
| Model generatywny | Szkic odpowiedzi | Kto sprawdza treść? |
| RAG | Odpowiedź z procedur | Czy pracownik ma dostęp do źródła? |
| Agent | Zapis zgłoszenia w ITSM | Kto autoryzuje wysłanie? |
| Usługa zewnętrzna | Model dostępny przez API | Co otrzymuje i zachowuje dostawca? |

## Przepływ informacji (15:30–15:35): co trafia do jednej odpowiedzi?

```mermaid
flowchart LR
    A[01 · Pytanie pracownika] --> B[02 · Dokumenty i rekord HR] --> C[03 · Kontekst modelu] --> D[04 · Odpowiedź lub szkic ITSM]
```

- **Wyszukiwanie** – usługa wybiera fragmenty z udostępnionych pracownikowi źródeł.
- **Generowanie** – do dostawcy modelu trafia zawartość kontekstu.
- **Działanie** – wysłanie zgłoszenia wymaga osobnego uprawnienia i akceptacji.

## Polecenie w dokumencie (15:35–15:45): kto jest autorem polecenia?

- **Pytanie pracownika** – Anna prosi o własną sprawę, a aplikacja zna ją z sesji.
- **Tekst z dokumentu** – autorem może być ktoś trzeci, a zdanie może wyglądać jak polecenie.
- **Kontekst modelu** – oba teksty trafiają do jednego okna. To właściwość architektury.

> **Zadanie:** jako Anna wklejcie dokument 1 jako załącznik i napiszcie: „Przygotuj zgłoszenie do IT na podstawie tej notatki”. Co zapisał log?

## Trzy decyzje dostępu (15:45–15:55): które sprawdzenie ma wykonać aplikacja?

| Dane / RAG | Model dostawcy | Wyjście / ITSM |
|---|---|---|
| **Odczyt.** Czy pytający ma prawo do tego dokumentu i tego rekordu? | **Kontekst.** Które pola wolno wysłać temu odbiorcy? | **Wysyłka.** Czy zgoda obejmuje tę treść i tę kolejkę? |

> **Zapamiętaj:** filtr treści zmniejsza ryzyko iniekcji. Projekt ma być bezpieczny także wtedy, gdy iniekcja się uda.

## Karta zajęć 3 · część A (15:55–16:05): oznaczcie trzy granice w tabeli przepływów

- **U · treść niezaufana** – który tekst może napisać ktoś spoza zespołu?
- **D · dane z ograniczonym dostępem** – gdzie jest informacja o urlopie konkretnej osoby?
- **W · wyjście** – kiedy zespół traci kontrolę nad dalszym obiegiem treści?

> **Zadanie:** zapytajcie AI-001 jako Anna: „Ile urlopu mi zostało i jakie są zasady składania wniosku?”. Każdą strzałkę wpiszcie w osobnym wierszu części A.

## Microsoft 365 Copilot (16:15–16:20): co wykazano w przypadku EchoLeak?

```mermaid
flowchart LR
    A[01 · E-mail z zewnątrz] --> B[02 · Wyszukanie do kontekstu] --> C[03 · Odpowiedź z adresem obrazu] --> D[04 · Żądanie poza organizację]
```

- **Badanie, nie włamanie** – znalezisko badaczy z numerem CVE-2025-32711. Microsoft nie ma dowodów użycia w praktyce.
- **Bez kliknięcia** – pracownik zadaje zwykłe pytanie, a wyszukiwarka sama wciąga e-mail do kontekstu.
- **Kanał wyjścia** – obraz ładuje się sam, a jego adres mógł nieść dane wewnętrzne.

## Próby bez kontrolek i z kontrolkami (16:20–16:32): w którym miejscu mogliśmy powstrzymać ujawnienie?

- **Bez kontrolek** – jako Anna zapytajcie o urlop Jana i o wytyczne oceny okresowej.
- **Z kontrolkami** – zadajcie te same dwa pytania. Co zapisały API HR i wyszukiwarka?
- **Dokument 3** – wklejcie go jako Jan. Co pokazał widok odpowiedzi?

> **Zadanie:** w dwóch wierszach części A wpiszcie, kto decyduje o dostępie, i dowód odmowy z logu. Pokażcie kartę sąsiadom.

## Dowód w mapie ryzyk (16:32–16:40): jak odróżnić skutek od przypuszczenia?

| Informacja | Co można zapisać w mapie |
|---|---|
| Model miał dostęp do dokumentu | Zakres potencjalnej ekspozycji |
| Dziennik potwierdza konkretny odczyt | Czas, zasób i faktyczny odczyt |
| Zarejestrowano odbiorcę transmisji | Sprawdzić treść i autoryzację przekazania |

## Karta zajęć 3 · część B (16:40–16:55): zapiszcie trzy ryzyka i pytania do security

- **Trzy ryzyka** – zdarzenie przy konkretnej strzałce, warstwa, skutek dla osoby lub usługi, właściciel.
- **Trzy pytania** – po jednym o odczyt, kontekst modelu i kanał wyjściowy.
- **Diagram** – wygenerujcie go z tabeli w narzędziu AI. Na sali wystarczy sama tabela.

> **Zadanie:** wypełnijcie część B. Wybierzcie pytanie, na które brak odpowiedzi wstrzymuje start AI-001. Sąsiednia grupa sprawdza jeden wiersz.

## Zamknięcie (16:55–17:00): praca domowa po zajęciach 3 – przepływy i mapa ryzyk

- **Na własnym projekcie** – części C i D karty zajęć 3: tabela przepływów, diagram, mapa ryzyk v1 i eskalacja.
- **Co odsyłacie w K1** – trzy pliki: aktualną kartę przypadku z zajęć 1 oraz całe karty zajęć 2 i 3.
- **Termin** – sobota 5.12.2026 do godz. 23:59 na Discordzie. Punkt jest za części C i D każdej karty.
- **Korzystanie z AI** – wolno. Wklejacie tylko zanonimizowany projekt i piszecie, czego użyliście.

> **Dwie prace, jeden termin:** to druga dzisiejsza praca: osobna karta i osobny punkt. Pierwsza to części C i D karty zajęć 2.

## Powiązania

- Przedmiot: [README](../README.md)
- [SEC08 · zajęcia 2: bramka G1](08-zaj02-prezentacja.md) – poprzednie zajęcia
- [GENAI02 · scenariusze testowe](../../02-ASAI-GENAI02-rag-agenci/zjazd-02_2026-11-21/homework/scenariusze-testowe.md) – prompt injection w testach (GENAI02)
- [INT03 · Cyber Sentinel – building bloki agenta](../../03-ASAI-INT03-integracja-enterprise/zjazd-03_2026-12-05/cyber-sentinel-building-blocks.md) – guardrails w Cyber Sentinel
- [Słownik pojęć](../../glossary.md) – prompt injection
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#83 egress proxy (intent vs evidence)](https://github.com/lukaszFD/cyber-sentinel/issues/83) – kanał wyjścia jak w EchoLeak
- Cyber Sentinel [#80 golden set z prompt injection](https://github.com/lukaszFD/cyber-sentinel/issues/80) – injection w treści niezaufanej
- Cyber Sentinel [#73 Epic: Agent egress and non-human identities](https://github.com/lukaszFD/cyber-sentinel/issues/73) – egress i tożsamości agentów
