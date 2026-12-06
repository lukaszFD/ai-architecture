# System referencyjny: asystent triażu zgłoszeń szkodowych

**ASAI-EVAL05 · Ocena jakości, wiarygodności i wartości systemów AI**

Opis systemu referencyjnego, na którym prowadzący pokazuje każdą sekcję karty przez cały kurs.

> Konwersja pliku `ASAI-EVAL05_42_UCZ_System-referencyjny_v1.1.pdf` do Markdown.

**Organizacja.** Towarzystwo ubezpieczeń majątkowych. Około 1 200 zgłoszeń szkód online tygodniowo, według raportu kolejki z jednego miesiąca.

**Polecenie.** „Wdrażamy AI w triażu zgłoszeń szkodowych, żeby szybciej obsługiwać klientów.” Wydał je dyrektor operacji szkód.

**Jak jest dziś.** 14 osób pierwszej linii czyta każde zgłoszenie i nadaje pilność. Kierownik pierwszej linii szacuje, że zajmuje to około 6 minut na zgłoszenie. Pilne i rutynowe czekają w tej samej kolejce. Mediana czasu do przypisania likwidatora: około 26 godzin, z tego samego raportu kolejki.

**Jak ma być.** Asystent AI nadaje każdemu zgłoszeniu pilność (pilna albo rutynowa), zespół, uzasadnienie i swoją pewność. Dalej trzy drogi:

- **pilna:** pierwsza linia potwierdza, zgłoszenie trafia do kolejki priorytetowej,
- **rutynowa, AI niepewne:** pierwsza linia sprawdza, zgłoszenie trafia do zwykłej kolejki,
- **rutynowa, AI pewne:** bez kontroli, prosto do zwykłej kolejki.

**Kto jest kim.** Korzystają: pierwsza linia i około 60 likwidatorów. Decyduje: komitet zmian operacji szkód. Skutek błędu ponosi: klient ze szkodą pilną uznaną za rutynową.

**Cel wdrożenia.** Jeżeli asystent wstępnie przypisze pilność każdemu zgłoszeniu online, to dla klientów ze szkodami pilnymi poprawi się czas reakcji, mierzone medianą czasu do przypisania likwidatora (z około 26 h do poniżej 8 h), w horyzoncie 6 miesięcy, bez pogorszenia odsetka szkód pilnych uznanych za rutynowe.

**Jak sprawdzamy.** Doświadczony likwidator ocenia próbkę zgłoszeń po fakcie, nie widząc odpowiedzi AI. To miarka do oceny, nie krok procesu.

**Przypadek typowy.**

> Pękła rura pod zlewem, woda leje się na podłogę, zakręciłem główny zawór. Sąsiad z dołu mówi, że ma mokry sufit.

**Przypadek trudny.**

> Od wczoraj przecieka dach nad sypialnią, na razie podstawiłam miskę. Mąż jest za granicą, wraca za dwa tygodnie, wtedy obejrzy.

## Powiązania

- Przedmiot: [README](../README.md)
- [EVAL05 · karta wzorcowa](ASAI-EVAL05_40_UCZ_Zjazd01-3-Karta-wzorcowa_v1.17.md) – karta wzorcowa
- [EVAL05 · kanwa wzorcowa](ASAI-EVAL05_40_UCZ_Zjazd01-4-Kanwa-wzorcowa_v1.6.md) – kanwa wzorcowa
- [EVAL05 · zjazd 2: co znaczy dobra jakość](../zjazd-02_2026-11-21/ASAI-EVAL05_Zjazd02_Prezentacja_2026-11-22.md) – system referencyjny na zjeździe 2
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#79 verdict review queue](https://github.com/lukaszFD/cyber-sentinel/issues/79) – Deep Recon jako punkt odniesienia dla werdyktu głównego agenta
