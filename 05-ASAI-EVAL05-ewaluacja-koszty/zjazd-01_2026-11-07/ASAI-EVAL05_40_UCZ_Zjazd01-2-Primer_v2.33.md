# Primer 01 – Zjazd 1: kontekst, hipoteza wartości, sukces i porażka

**ASAI-EVAL05 · Ocena jakości, wiarygodności i wartości systemów AI**
Zjazd 1: niedziela 8.11.2026. Praca domowa 1: do końca środy 18.11.2026. Materiały: architekturaai.pl/przedmioty/05

> Konwersja pliku `ASAI-EVAL05_40_UCZ_Zjazd01-2-Primer_v2.33.pdf` do Markdown.

Razem z tym Primerem dostajecie trzy rzeczy, które tworzą jeden komplet:

1. **System referencyjny** (jedna strona): opis fikcyjnego asystenta triażu zgłoszeń szkodowych. To nasz wspólny przykład na cały kurs.
2. **Karta wzorcowa 01** (sekcje A i B): ten sam system przeanalizowany pole po polu, tak jak wy macie przeanalizować swój.
3. **Kanwa wzorcowa w wersji 0**: ta sama analiza skrócona do jednego zdania na pole.

Czytajcie je w tej kolejności: najpierw opis systemu, potem karta, na końcu kanwa. Zobaczycie, jak z opisu przypadku powstaje karta, a z karty kanwa. Wasza praca ma wyglądać tak samo, tylko dla waszego systemu.

---

## 1. Co zrobiliśmy i czego nie zdążyliśmy

Większość zajęć poświęciliśmy na zebranie pomysłów i ułożenie grup. To było warte swojego czasu: każda grupa pracuje nad systemem, który ktoś z was naprawdę chce zrealizować i zna od środka. Dzięki temu w kolejnych sekcjach karty zejdziecie do szczegółów.

Nie zdążyliśmy:

- przejść ćwiczenia z hipotezą wartości (A2), pytaniem decyzyjnym (A4) i błędem, który zmienia warunki (B3),
- zrobić krytyki krzyżowej „Skąd to wiemy?”,
- omówić dokładniej znaczników Z, CD, D i błędu, który zmienia warunki (B3). Oba tylko zarysowaliśmy.

To, czego nie zrobiliśmy na zajęciach, jest krokiem 1 pracy domowej (rozdział 4). Poniżej macie wszystko, czego potrzebujecie, żeby zrobić to samodzielnie.

---

## 2. Puenty z zajęć, slajd po slajdzie

> **Pytanie zjazdu:** jak zamienić polecenie wdrożenia w hipotezę wartości?
> **Pytanie przewodnie kursu:** co musi być prawdą, żeby ten system AI przynosił wartość i żeby można było na nim polegać? Skąd to wiemy?

| Temat | Puenta |
|---|---|
| Polecenie | „Wdrażamy AI w…” nie mówi, co ma się poprawić. Zadajcie mu trzy pytania: co ma się poprawić, dla kogo, po czym to poznamy? |
| MIT NANDA 2025 | Nagłówek „95% pilotaży AI kończy się porażką” wynika z jednej definicji: brak zauważalnego wpływu na wynik w 6 miesięcy, według deklaracji rozmówców. Definicja sukcesu to pierwsza decyzja w ocenie. |
| Dane z 2026 | McKinsey: 80% czuje poprawę produktywności, 37% widzi jakikolwiek wpływ na EBIT, 6% co najmniej 5% EBIT. NBER: 69% firm używa AI, 89% nie widzi zmiany sprzedaży na pracownika. Wszystko to ankiety. Przewidywanie ≠ deklaracja ≠ pomiar. |
| Trzy poziomy | Jakość techniczna: czy system robi to, co ma robić? Jakość użytkowa: czy ludzie dostają z niego wynik w procesie? Wartość: czy organizacja zyskuje? 80% i 69% to poziom 2, 6% i 89% poziom 3. Adopcja nie jest wartością. |
| Hipoteza wartości | Opisuje rezultat, nie rozwiązanie. Wzór niżej. Trzy pytania o polecenie to trzy jego części: rezultat, dla kogo, mierzone jak. |
| Błąd, który zmienia warunki | Każdy system ma błąd, po którym nie czekamy na poprawę modelu, tylko od razu zmieniamy warunki jego działania (szczegóły niżej). |
| Znaczniki | Liczy się uczciwość znaczników, nie liczba dowodów. Brak danych nie jest błędem. Wymyślone liczby są. |

### Wzór hipotezy wartości

> Jeżeli **[system robi X]**, to dla **[kogo]** poprawi się **[rezultat]**, mierzone **[jak]**, w horyzoncie **[kiedy]**, bez pogorszenia **[czego]**.

**Przykład z systemu referencyjnego:** Jeżeli asystent wstępnie przypisze pilność każdemu zgłoszeniu online, to dla klientów ze szkodami pilnymi poprawi się czas reakcji, mierzone medianą czasu do przypisania likwidatora (z ok. 26 h do poniżej 8 h), w horyzoncie 6 miesięcy, bez pogorszenia odsetka szkód pilnych uznanych za rutynowe.

Część „bez pogorszenia” jest obowiązkowa. Chroni przed tym, że jedna liczba się poprawi kosztem czegoś ważniejszego.

### Błąd, który zmienia warunki (B3)

Po poważnym błędzie można poprawiać system AI (inny prompt, nowy model, dotrenowanie) albo od razu zmienić warunki jego działania. Poprawa trwa tygodnie, zmiana warunków działa od ręki.

**Przykład:** asystent uznał pilną szkodę za rutynową z wysoką pewnością. Zgłoszenie trafiło bez kontroli do zwykłej kolejki, a klient z zalanym mieszkaniem czekał dwa dni. Co można zmienić:

- **zakres:** szkody wodne zawsze trafiają do człowieka,
- **autonomię:** przy rutynowych asystent tylko podpowiada,
- **nadzór:** pierwsza linia sprawdza wszystko, dopóki nie pozna przyczyny (tak jest w karcie wzorcowej).

B3 to błąd, po którym zmieniacie warunki już po jednym przypadku.

### Znaczniki statusu

Każde twierdzenie, które wpływa na rekomendację, ma znacznik:

- **Z** założenie (np. „pierwsza linia zaufa asystentowi”, nikt tego nie sprawdzał),
- **CD** częściowy dowód (np. wynik pilotażu z innego oddziału, na małej próbce),
- **D** dowód (sprawdzone źródło z zakresem i datą, które pasuje do twierdzenia).

Na zjeździe 1 prawie wszystko to Z i tak ma być. Błędem jest D bez źródła i wymyślona liczba.

---

## 3. Pola zjazdu 1

Przykład każdego pola znajdziecie w karcie wzorcowej.

| Pole | Co wpisać | Najczęstszy błąd |
|---|---|---|
| A1 Polecenie | Dosłowne brzmienie. Kto wydał, kiedy, przy jakiej okazji. | Parafraza, która już „poprawia” polecenie. |
| A2 Hipoteza wartości | Jedno zdanie według wzoru. | Rozwiązanie zamiast rezultatu. Brak „bez pogorszenia”. |
| A3 Przeznaczenie | Służy do: jedno zadanie. Nie służy do: trzy rzeczy, do których ktoś mógłby go użyć. | Lista oczywistości. |
| A4 Pytanie decyzyjne | Decyzja, którą karta ma przygotować: pytanie o warunki, np. „Na jakich warunkach uruchomić…?”. Adresat (rola lub gremium) i termin. | „Czy wdrażamy?” Brak adresata. |
| A5 Proces | Do 5 kroków: kto dziś, kto po zmianie (AI, człowiek, AI + człowiek), czas. Wolumen. Punkt eskalacji. Jak człowiek poprawia wynik AI. | Proces docelowy bez człowieka. Nie widać wtedy, kto wyłapie i poprawi błąd AI. |
| A6 Role | Korzysta, decyduje, ponosi skutek błędu, może zablokować. | Brak roli „ponosi skutek błędu”. To często klient, nie użytkownik. |
| A7 Dane | Przypadek typowy i trudny, pokazane, nie opisane. Wzorcowy wynik. Źródło, wolumen, braki. | „Mamy dużo danych w CRM” zamiast przypadków. |
| B1 Sukces | Rezultat procesu, wynikający z A2. | Wynik modelu, np. „90% trafności”. To jakość techniczna, a sukces to rezultat dla ludzi z A2. |
| B2 Porażki | Trzy: jedna dotyka osoby ponoszącej skutek błędu, jedna „system działa, a wartości nie ma”, jedna dowolna. Porażka z B3 jest jedną z nich. | Same porażki techniczne. |
| B3 Błąd zmieniający warunki | Porażka, po której już raz wystarczy zmienić warunki, i co wtedy zmieniamy: zakres, autonomię albo nadzór. | Wszystkie porażki równie ważne. |
| Kanwa | Jedno zdanie i znacznik na pole. | Puste pole „bo jeszcze nie wiemy”. Wpiszcie przekonanie i Z. |

**Pole 11 kanwy w wersji 0.** Nie zaznaczacie rekomendacji ani pewności, bo nie macie jeszcze żadnej oceny. Zapiszcie jednym zdaniem pierwsze przeczucie i to, co najbardziej mogłoby je zmienić. Na zjeździe 10 porównacie je z rekomendacją końcową.

**Kanwa to cała karta na jednej stronie.** Wersji 0 nie nadpisujecie. Każda kolejna sekcja karty kończy się ramką „Na kanwę”, a na zjeździe 10 porównacie kanwę końcową z wersją 0: w co wierzyliście, a co sprawdziliście. Karta żyje: gdy nowa sekcja podważa wcześniejszą, poprawiacie wcześniejszą i dopisujecie datę.

**Dane i bezpieczeństwo.** Imiona i nazwiska wpisujecie tylko w tabeli członków grupy. W treści karty: bez nazwy organizacji, nazwisk osób z organizacji, danych osobowych i informacji poufnych. Dane syntetyczne są dozwolone, jeśli są oznaczone. Danych organizacji nie wklejacie do zewnętrznych narzędzi AI bez jej zgody.

---

## 4. Praca domowa 1

**Termin:** do końca środy 18.11.2026. Tego samego dnia dostaniecie Trigger 02 przed kolejnym zjazdem.
**Czas:** zarezerwujcie co najmniej 2 godziny wspólnej pracy całej grupy.
**Opiekun use case'u:** osoba, która wniosła pomysł albo zna go najlepiej, tymczasowo koordynuje grupę, zbiera całość i wysyła ją.

**Co oddajecie 18.11, jeden komplet na grupę:**

1. wypełniony opis use case'u według szablonu,
2. kartę z sekcjami A i B,
3. kanwę w wersji 0.

Skan, zdjęcie albo wersja cyfrowa, jak wam wygodniej. Opiekun use case'u wrzuca komplet w wątku zjazdu 1 na kanale przedmiotu 05 na Discordzie.

### Krok 0. Opis use case'u (szablon, jedna strona)

Zanim zajmiecie się kartą, wypełnijcie razem szablon opisu use case'u. Cel: cała grupa rozumie tak samo system, który będzie oceniać. Grupy powstały szybko, więc dopiero tu doprecyzowujecie, co system robi, dla kogo i w jakim procesie. Wzorem jest opis systemu referencyjnego. Z opisu use case'u uzupełniacie potem kartę i kanwę.

### Krok 1. Rdzeń: to, na co zabrakło czasu na zajęciach. Zacznijcie od tego.

Cel ćwiczenia: nauczyć się dobrze formułować hipotezę wartości, oprzeć ją na konkretnej decyzji i wskazać błąd, po którym trzeba zmienić warunki działania systemu.

1. **A2 Hipoteza wartości** według wzoru, ze wszystkimi sześcioma częściami.
2. **A4 Pytanie decyzyjne:** o warunki, z adresatem i terminem.
3. **B3 Błąd, który zmienia warunki:** konkretny błąd i co wtedy zmieniacie: zakres, autonomię albo nadzór.
4. **Kanwa, pola 3 i 5:** te same treści w jednym zdaniu, ze znacznikiem.
5. **Skąd to wiemy?** Na zajęciach inna grupa miała zadać wam to pytanie. Zróbcie to sami: przeczytajcie A2 i B3 i zapiszcie dwa pytania zaczynające się od „Skąd wiemy, że…”, np. „Skąd wiemy, że dziś mediana to 26 godzin?”. Zapiszcie je na stronie „Pytania od innej grupy” i odpowiedzcie po jednym zdaniu albo zapiszcie, czego jeszcze nie wiecie. Tak wyłapiecie twierdzenia, które wymagają znacznika Z.

### Krok 2. Reszta karty i kanwy

- **Strona tytułowa karty:** system jednym zdaniem, to samo co pole 2 opisu use case'u. Tabela członków: imię i nazwisko, rola zawodowa, oczekiwania wobec przedmiotu. To nie jest formalność dla prowadzącego. Dzięki niej poznacie się w grupie: kto zna proces, kto ma dostęp do danych, kto czego chce się nauczyć.
- **A1, A3, A5–A7, B1, B2:** polecenie, przeznaczenie, proces, role, dwa przypadki, sukces i porażki.
- **Kanwa, pozostałe pola:** jedno zdanie i znacznik na pole.
- **Wkład osobisty:** każda osoba bierze inne twierdzenie Z z sekcji A lub B, np. wolumen, czas procesu, kto ponosi skutek błędu. Zna organizację: sprawdza je u źródła. Nie zna: proponuje, jakim dowodem i u kogo je sprawdzić, a opiekun use case'u potwierdza albo poprawia. Przy polu zmienia status i dopisuje inicjały. Zostało Z? To też wynik, jeśli wiadomo, czego nie udało się ustalić.

### Lista kontrolna przed wysłaniem

- [ ] Komplet: opis use case'u, karta z sekcjami A i B, kanwa w wersji 0.
- [ ] Opis use case'u ma wypełnione wszystkie 11 pól.
- [ ] Strona tytułowa karty: system jednym zdaniem, tabela członków z rolą i oczekiwaniami każdej osoby.
- [ ] Hipoteza ma wszystkie sześć części, w tym „bez pogorszenia”.
- [ ] Pytanie decyzyjne ma adresata i termin.
- [ ] Jest jeden błąd, który zmienia warunki, i wiadomo, co wtedy zmieniacie.
- [ ] Są dwa pytania „Skąd wiemy, że…” z odpowiedziami.
- [ ] „Nie służy do” ma co najmniej trzy pozycje.
- [ ] Każdy krok procesu docelowego ma oznaczenie AI, człowiek albo AI + człowiek.
- [ ] Są dwa przypadki i jeden wzorcowy wynik. Dane syntetyczne są oznaczone.
- [ ] Jest rola „ponosi skutek błędu” i porażka, w której system działa, a wartości nie ma.
- [ ] Każda liczba ma znacznik, a przy CD i D źródło.
- [ ] Każda osoba ma wkład osobisty z inicjałami, grupa przejrzała wszystkie.
- [ ] Kanwa ma wypełnione wszystkie 11 pól.
- [ ] W treści karty nie ma nazwy organizacji, nazwisk z organizacji ani danych poufnych.

**Kiedy praca się liczy:** w terminie i ze spełnioną listą kontrolną. **Zaliczenie semestru 1:** prace po zjazdach 1–5 i obecność na 4 z 5 zjazdów. **Informacja zwrotna:** krótka, dla każdej grupy, na Discordzie w wątku zjazdu 1.

## Powiązania

- Przedmiot: [README](../README.md)
- [EVAL05 · zjazd 1: hipoteza wartości](ASAI-EVAL05%20Zjazd%201.md) – zjazd 1
- [EVAL05 · karta (szablon)](ASAI-EVAL05_21_UCZ_Karta-strony-Zjazd01_v12.25.md) – karta (szablon)
- [EVAL05 · kanwa (szablon)](ASAI-EVAL05_22_UCZ_Kanwa-A3_v11.20.md) – kanwa (szablon)
- [EVAL05 · opis use case (szablon)](ASAI-EVAL05_43_UCZ_Opis-use-case-szablon_v1.5.md) – opis use case (szablon)
