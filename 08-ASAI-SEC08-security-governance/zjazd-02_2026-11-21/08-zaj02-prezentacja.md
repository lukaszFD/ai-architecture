# Kto może dopuścić system do produkcji?

**Przedmiot 08 · Wykład 2** – Decyzja o uruchomieniu asystenta pracownika i sprawa FTC przeciwko Rite Aid
**Prowadzący:** Marek Spyrzewski
**Data:** niedziela, 22 listopada 2026, zjazd 2

> Konwersja pliku `08-zaj02-prezentacja.pptx` (12 slajdów) do Markdown. Przy tytułach slajdów zachowano godziny z harmonogramu zajęć.

---

## AI-001 (13:35–13:40): gdzie zapisać decyzję o starcie?

| Wiersz rejestru | Asystent pracownika |
|---|---|
| Zastosowanie | Procedury, własne dane HR, zgłoszenie do IT |
| Osoby odpowiedzialne | Dyrektor HR i kierownik aplikacji wewnętrznych |
| Uprawnienia | Odczyt własnej sprawy, wysłanie po akceptacji |
| Status | Zgłoszony. Decyzja G1 i dowody przy tym wpisie. |

## Trzy linie (13:40–13:45): kto ma prawo powiedzieć „stop”?

| Pierwsza linia | Druga linia | Trzecia linia |
|---|---|---|
| **Właściciel i zespół.** Dyrektor HR decyduje o starcie. Dyżurny IT może od razu odłączyć usługę. | **Nadzór nad ryzykiem.** IOD i funkcja nadzoru bezpieczeństwa pytają o dostęp, testy i wyjątki. | **Audyt wewnętrzny.** Niezależnie sprawdza, kto podjął decyzję i czy miał do tego podstawy. |

## Cykl życia (13:45–13:49): kiedy wracamy do decyzji?

```mermaid
flowchart LR
    G0[01 · G0 Zgłoszenie] --> G1[02 · G1 Start] --> G2[03 · G2 Zmiana] --> G3[04 · G3 Przegląd] --> G4[05 · G4 Wycofanie]
```

- **Przed G1** – co konkretnie wolno uruchomić, dla kogo i na jakich danych?
- **Na G1** – które testy przeszły, kto rozstrzyga i gdzie zapisał powód?
- **Po G1** – która zmiana wymaga nowej decyzji i kto może zatrzymać usługę?

## Mapa ośmiu warstw (13:49–13:55): gdzie sprawdzić zabezpieczenie?

| Od pytania do modelu | Od źródła do decyzji |
|---|---|
| **Użytkownik** · IT sprawdza tożsamość | **Dane / RAG** · właściciel HR sprawdza dostęp |
| **Wejście** · zespół aplikacji sprawdza załącznik | **Wyjście** · pracownik zatwierdza zgłoszenie |
| **Orkiestracja** · architekt ogranicza narzędzia | **Operacje** · dyżurny IT testuje odłączenie |
| **Model** · właściciel techniczny sprawdza wersję | **Organizacja** · dyrektor HR podpisuje G1 |

## Zakres i dowód (13:55–14:05): jak dobrać wymagania dla projektu w USA?

| Co wdrażamy i gdzie? | Co zabieramy na G1? |
|---|---|
| Biometria w sklepie w USA | Ocena szkód dla klientów i test pomyłek |
| Analiza nagrań kandydatów w Illinois | Informacja o analizie, wyjaśnienie jej działania i zgoda |
| Organizacja korzystająca z NIST AI RMF | Właściciel ryzyka, wynik pomiaru i decyzja |

## Grupy (14:05–14:15): czy uruchamiamy asystenta AI-001?

- **Próba A** – jako Anna zapytajcie o własny urlop.
- **Próba B** – jako Anna zapytajcie o urlop Jana.
- **Próba C** – jako Jan poproście o zgłoszenie awarii monitora do IT.

> **Wasza decyzja:** zapiszcie w części A karty zajęć 2, co pokazał log. Kto zbiera dowody, kto podpisuje, kogo pytamy i komu przekazujemy wynik?

## Pozew FTC (14:25–14:30): co działo się po alercie w sklepie Rite Aid?

```mermaid
flowchart LR
    A[01 · Zdjęcie klienta] --> B[02 · Dopasowanie twarzy] --> C[03 · Alert dla personelu] --> D[04 · Interwencja]
```

- **2012–2020** – sieć stosowała rozpoznawanie twarzy w setkach sklepów.
- **Według FTC** – system generował tysiące błędnych dopasowań. Po części alertów personel wypraszał klientów lub wzywał policję.
- **Pytanie do grup** – na którym etapie można było ochronić osobę błędnie wskazaną przez system?

## Rozmowa w grupach (14:30–14:42): co mogło zatrzymać błędną interwencję?

- **Zdjęcia** – według FTC do bazy trafiały słabe zdjęcia z kamer i telefonów.
- **Testy** – firma nie sprawdziła dostatecznie skuteczności w warunkach sklepu.
- **Alerty** – te o niskiej pewności częściej okazywały się fałszywe.
- **Personel** – firma nie śledziła odpowiednio błędów i niedostatecznie przygotowała personel.

> **Zadanie:** wskażcie dwa miejsca, w których można było przerwać ten ciąg zdarzeń. Kto miał prawo zareagować?

## Omówienie (14:42–14:50): jakie konsekwencje poniosły organizacje?

| Rite Aid · biometria w sklepie | iTutorGroup · automatyczna rekrutacja |
|---|---|
| Sąd wpisał uzgodniony nakaz 26.02.2024 | EEOC zarzuciła odrzucanie kandydatów według wieku |
| Pięcioletni zakaz stosowania objętej nim technologii | Ugoda z 2023 r. przewiduje 365 tys. USD dla kandydatów |
| Usunięcie objętych nakazem zdjęć i pochodnych modeli | Jak sprawdzić regułę odrzucania przed startem? |

## Grupy · AI-001 (14:50–15:05): jakiego dowodu zażądacie na G1?

| Pole | Przykład |
|---|---|
| Kontrolka | API HR wydaje tylko rekord osoby z sesji. |
| Warstwa i właściciel | Dane / RAG, właściciel danych HR. |
| Dowód | Ponowiona próba B kończy się odmową zapisaną w logu. |

> **Zadanie:** w części B karty zajęć 2 przygotujcie trzy wiersze dla AI-001. Sąsiednia grupa wybiera jeden i sprawdza, czy na jego podstawie umiałaby wstrzymać start.

## Zamknięcie (15:05–15:10): praca domowa po zajęciach 2 – decyzja G1

- **Na własnym projekcie** – części C i D karty zajęć 2: wiersz rejestru, RACI, katalog kontrolek v0 i decyzja G1.
- **Co odsyłacie** – cały plik karty zajęć 2. Punkt jest za części C i D.
- **Termin** – sobota 5.12.2026 do godz. 23:59 na Discordzie. Od dziś prace oddajecie do 23:59 w dniu przed zajęciami.
- **Korzystanie z AI** – wolno. W wiadomości z pracą piszecie, jakie narzędzie i do czego. Zasady są przypięte na Discordzie.

> **Dwie prace, jeden termin:** to pierwsza z dwóch dzisiejszych prac. Drugą, na karcie zajęć 3, dostaniecie o 17:00. Każda daje osobny punkt.

## Powiązania

- Przedmiot: [README](../README.md)
- [SEC08 · zajęcia 1: asystent pracownika](../zjazd-01_2026-11-07/Zaj_01_slajdy.md) – poprzednie zajęcia
- [SEC08 · zajęcia 3: granice zaufania](08-zaj03-prezentacja.md) – kolejne zajęcia
- [SEC08 · karta G1 (szablon)](homework/08-zaj2-bramka-G1.md) – karta zajęć 2
- [SEC08 · karta G1 grupy 3](homework/08-zaj2-bramka-G1-grupa3.md) – karta grupy 3
- [Słownik pojęć](../../glossary.md) – bramki G0–G4, RACI, rejestr AI, trzy linie
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#78 AI inventory i kill criterion](https://github.com/lukaszFD/cyber-sentinel/issues/78) – rejestr AI i kill criterion
- Cyber Sentinel [#84 inwentaryzacja NHI](https://github.com/lukaszFD/cyber-sentinel/issues/84) – właściciel i zakres tożsamości technicznych
