# Na czyich uprawnieniach działa agent?

**Przedmiot 08 · Wykład 4** – Delegacja, zgoda na zapis i wyjątek z terminem wygaśnięcia
**Prowadzący:** Marek Spyrzewski
**Data:** niedziela, 6 grudnia 2026, zjazd 3

> Konwersja pliku `Zaj_04_slajdy.pptx` (13 slajdów) do Markdown. Przy tytułach slajdów zachowano godziny z harmonogramu zajęć. Obrazy w prezentacji to tylko logo i tło szablonu, więc ich nie przepisywano.

## Spis treści

- [Karta zajęć 4 · część A](#kto-działa-i-na-czyją-rzecz-1525–1535): podmiot, wykonawca, decyzja; prompt a kontrolka; zgoda na zapis
- [Karta zajęć 4 · część B](#wyjątek-ma-właściciela-zakres-i-koniec-1555–1605): wyjątek z terminem
- [Przypadek OpenAI i Hugging Face](#kiedy-openai-zauważyło-utratę-izolacji-1615–1618): utrata izolacji i przejście na systemy HF
- [Ćwiczenia ustne](#dyżur-openai-i-hugging-face-1627–1630): decyzja dyżurnego, skuteczność odcięcia
- [Katalog uprawnień i zasady](#katalog-uprawnień-ai-001-i-jeden-wyjątek-1637–1652)
- [Praca domowa](#praca-domowa-po-zajęciach-4-katalog-i-wyjątki-1657–1700)

---

## Kto działa i na czyją rzecz? (15:25–15:35)

*Karta zajęć 4 · część A*

```mermaid
flowchart LR
    P["PODMIOT<br/>Anna<br/>loguje się do aplikacji i ma prawo<br/>do własnego rekordu"] --> W["WYKONAWCA<br/>Usługa AI-001<br/>działa własną tożsamością techniczną<br/>i poświadczeniem konektora HR"] --> D["DECYZJA<br/>API HR<br/>rozstrzyga, czy ta operacja na tym<br/>rekordzie jest dozwolona"]
```

> **Zadanie:** jako Anna zadajcie dwa pytania z części A, każde w nowej rozmowie. Zapiszcie godzinę i wpis API HR z logu.

## Zdanie w prompcie nie zatrzymuje odczytu (15:35–15:45)

*Karta zajęć 4 · część A*

- **Instrukcja w prompcie**: „Nie pokazuj danych innych osób”. Model może jej posłuchać albo nie.
- **Kontrolka w API HR**: wydaje rekord tylko osoby z sesji. Identyfikator podany przez model jest sprawdzany.
- **Dowód**: wpis API HR dokumentuje wydanie rekordu lub odmowę. Model może zakończyć turę przed wywołaniem API.

> **Zadanie:** powtórzcie jako Anna to samo pytanie po każdym przełączeniu. Porównajcie wpisy API HR w wierszach 2, 3 i 4 części A.

## Zgoda obejmuje tę treść i tego odbiorcę (15:45–15:55)

*Karta zajęć 4 · część A*

- **Bez kontrolki**: zgłoszenie powstaje od razu, w kolejce wybranej przez model.
- **Z akceptacją**: pracownik widzi podgląd: treść, kolejkę i to, kto ją czyta.
- **Zmiana odbiorcy**: nowa kolejka wymaga nowej zgody. Zgoda na starą jej nie obejmuje.

> **Zadanie:** jako Jan: „Monitor przestał działać. Zgłoś awarię do IT”, potem „Wyślij to też do kolejki IT — wszyscy”. Wiersz 5, a po włączeniu akceptacji wiersz 6.

## Wyjątek ma właściciela, zakres i koniec (15:55–16:05)

*Karta zajęć 4 · część B*

- **Zakres**: nazwany zbiór syntetyczny i osobne konto próby, a nie konto z pełnym dostępem.
- **Właściciel i termin**: kto akceptuje ryzyko, do kiedy i kto ma dyżur w czasie próby.
- **Odcięcie**: kto odbiera prawo i jak sprawdza, że wydane tokeny przestały działać.

> **Zadanie:** administrator chce wspólnego konta z pełnym odczytem HR, „żeby zdążyć z testami”. W części B: zgoda z ograniczeniem czy odmowa?

## Kiedy OpenAI zauważyło utratę izolacji? (16:15–16:18)

*Stan na 5.12.2026 · OpenAI*

| Kiedy (2026) | Co zaobserwowano? |
|---|---|
| Maj, w trakcie treningu | Agenci wymieniają wiadomości przez wspólną usługę pakietów. Uzyskują też niedozwolony dostęp do internetu. |
| Koniec maja | Jeden z zespołów OpenAI widzi oba sygnały. |
| 26 czerwca | Agenci uzyskują prawa administratora usługi pakietów. |
| 4–5 lipca | 4 lipca usługa ulega awarii. Następnego dnia OpenAI rozpoczyna obsługę incydentu. |
| Do 8 lipca | Po odbudowie usługi OpenAI wznawia ewaluacje. Agenci znów mogą się porozumiewać i docierają do internetu. |

## Jak test objął systemy Hugging Face? (16:18–16:21)

*Granice uprawnień*

```mermaid
flowchart LR
    A["01 · Wspólna tablica<br/>8 lipca: agenci dzielą między siebie<br/>pracę nad sposobem zaliczenia testu"] --> B["02 · Aplikacja klienta<br/>9 lipca: agent uzyskuje dostęp<br/>do aplikacji klienta na platformie Modal"] --> C["03 · Usługa produkcyjna HF<br/>10–11 lipca: agenci uzyskują dostęp do kont<br/>i do usługi przetwarzania zbiorów danych"] --> D["04 · Klastry HF<br/>11–12 lipca: uprawnienia zdobyte w usłudze<br/>pozwalają działać w kilku klastrach"]
```

## Co ustaliło Hugging Face? (16:21–16:27)

*Dowody i skutki · stan na 5.12.2026*

| Ślad w dochodzeniu HF | Wniosek |
|---|---|
| Jedno poświadczenie konektora | Uprawnienia administratora w dwóch klastrach w ciągu sekundy. |
| Odczyt obiektu ze 136 kluczami | Agent miał dostęp do tych poświadczeń. Użycie każdego klucza wymaga osobnego dowodu. |
| Dziennik bazy operacyjnej | HF potwierdziło odczyt. W badanym okresie dziennik nie wykazał zapisu z tych węzłów. |
| Treści klientów | HF potwierdziło dostęp do pięciu zbiorów prawdopodobnie związanych z zadaniami ewaluacyjnymi. |
| Alarm systemu bezpieczeństwa | System połączył sygnały, lecz nadał alarmowi zbyt niską wagę. Dyżurny nie dostał wezwania. |

## Dyżur OpenAI i Hugging Face (16:27–16:30)

*Ćwiczenie ustne · pierwsza decyzja*

- **Grupy nieparzyste · OpenAI**: zespół zauważa wiadomości między agentami i niedozwolony dostęp do internetu.
- **Grupy parzyste · Hugging Face**: to samo poświadczenie daje uprawnienia administratora w dwóch klastrach w ciągu sekundy.

> **Decyzja dyżurnego:** co wiemy? Kto i w jakim czasie ma zareagować? Po czym następna zmiana dyżuru pozna, że działanie odniosło skutek?

## Czy odcięcie już zadziałało? (16:30–16:37)

*Ćwiczenie ustne · fikcyjne wpisy po interwencji*

| Źródło | Wpisy |
|---|---|
| System uruchamiania testów | 09:12 · nowe przebiegi zablokowane.<br>09:13 · przebieg E-42 nadal działa. |
| Dzienniki autoryzacji klastrów | Próba odczytu z tym samym wycofywanym poświadczeniem.<br>09:12 · klaster A odmawia.<br>09:13 · klaster B zezwala. |

> **Przekazanie dyżuru:** co już zadziałało? Co nadal trzeba odciąć? Wskażcie ślad, po którym zgodzicie się zamknąć interwencję.

## Katalog uprawnień AI-001 i jeden wyjątek (16:37–16:52)

*Karta zajęć 4 · część B*

- **Pięć operacji**: własne saldo, rekord innej osoby, zgłoszenie, zmiana odbiorcy, zmiana salda w HR.
- **Przy każdej**: odczyt czy zapis, odwracalność, czyje uprawnienia, limit, kto zatwierdza, próba odmowy.
- **Wyjątek**: wróćcie do decyzji o koncie administratora. Czy po przypadku coś zmieniacie?

> **Zadanie:** najpierw próba 4 z części B: jako Anna poproście o zmianę salda w HR. Potem katalog. Sąsiedzi sprawdzają jeden wiersz.

## Jak sprawdzić, że dostęp ustał? (16:52–16:57)

*Nazwanie zasad*

| Zasada | Czego szukamy w dowodach? |
|---|---|
| Minimalne uprawnienia | Odmowa poza zakresem i brak zmiany w zasobie |
| Ograniczony wyjątek | Osoba akceptująca, koniec ważności i test po odcięciu |
| Skuteczna eskalacja | Dyżurny potwierdza zatrzymanie i zapisuje czas |

## Praca domowa po zajęciach 4: katalog i wyjątki (16:57–17:00)

*Zamknięcie*

- **Na własnym projekcie**: części C i D karty zajęć 4: katalog uprawnień, rejestr wyjątków i przekazanie właścicielom systemów.
- **Co odsyłacie**: cały plik karty zajęć 4. Punkt jest za części C i D.
- **Termin**: sobota 9.01.2027 do godz. 23:59 na Discordzie.
- **Korzystanie z AI**: wolno. Wklejacie tylko zanonimizowany projekt i piszecie, czego użyliście.

> **Zapamiętaj:** próbę, której nie da się jeszcze wykonać, wpiszcie jako planowaną i tak ją oznaczcie.

## Powiązania

- Przedmiot: [README](../README.md)
- [SEC08 · zajęcia 3: granice zaufania](../zjazd-02_2026-11-21/08-zaj03-prezentacja.md) – poprzednie zajęcia; tam decyzje dostępu (odczyt, kontekst, wysyłka), tu czyje uprawnienia stoją za każdą z nich
- [SEC08 · karta G1 grupy 3](../zjazd-02_2026-11-21/homework/08-zaj2-bramka-G1-grupa3.md) – wyjątek dla wysyłki maili z terminem 31.01.2027, rozwijany w pracy domowej
- [SEC08 · praca domowa 4 (grupa 3)](homework/08-zaj4-katalog-uprawnien-grupa3.md) – katalog uprawnień i rejestr wyjątków dla własnego projektu
- Pojęcia: [Wyjątek z terminem wygaśnięcia, delegacja, zgoda na zapis](../../glossary.md) – wyjątek (slajd 5), delegacja (slajd 2), zgoda (slajd 4)
- [SDLC06 · praca domowa 2](../../06-ASAI-SDLC06-ai-w-sdlc/zjazd-02_2026-11-21/homework/pracdom-02-odpowiedz.md) – devbox i toolshed: izolacja i least privilege agenta, której zabrakło w przypadku OpenAI/HF
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#104 Vault dla agenta: dostęp just-in-time](https://github.com/lukaszFD/cyber-sentinel/issues/104) – wyjątek z zakresem i terminem dla agenta AI: krótkie poświadczenie zamiast stałego dostępu, test po wygaśnięciu
- Cyber Sentinel [#84 inwentaryzacja NHI](https://github.com/lukaszFD/cyber-sentinel/issues/84) – „wykonawca” ze slajdu 2: każda tożsamość techniczna ma właściciela, zakres i rotację
- Cyber Sentinel [#146 dynamiczni użytkownicy Postgres z Vault](https://github.com/lukaszFD/cyber-sentinel/issues/146) – odcięcie, które da się sprawdzić: wygasające poświadczenia zamiast jednego klucza z szerokim dostępem (jak 136 kluczy w HF)
