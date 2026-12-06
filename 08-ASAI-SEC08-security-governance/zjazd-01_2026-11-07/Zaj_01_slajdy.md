# „Wdrażamy AI dla pracowników”

**Przedmiot 08 · Wykład 1**
**Prowadzący:** Marek Spyrzewski
**Data:** sobota, 7 listopada 2026, zjazd 1

> Konwersja pliku `Zaj_01_slajdy.pptx` (13 slajdów) do Markdown. Przy tytułach slajdów zachowano oznaczenia minut z harmonogramu zajęć.

Zarząd: „…żeby HR i IT przestały w kółko odpowiadać na te same pytania”. **Co musielibyście wiedzieć, zanim zgodzicie się poprowadzić ten projekt?**

---

## 02 · Organizacja (0–10′): jak pracujemy przez dwa semestry?

| Grupa | Przypadek | Teczka |
|---|---|---|
| **Jedna grupa.** Stała grupa na oba semestry. Powstaje jutro na Projektach AI; w tym przedmiocie może być inna. | **Jeden przypadek.** Jedno zastosowanie AI: co może pójść źle, jak temu zapobiec i kto decyduje, gdy pojawi się problem. | **Jedna teczka.** Wszystko zapisujecie w jednej teczce. Pierwsza strona to karta przypadku; po każdych zajęciach dochodzi następna. |

> **Dziś:** ćwiczymy w grupach roboczych, jak siedzicie. Temat na pierwszą pracę domową wybiera już stała grupa.

## 03 · Zakres asystenta (10–22′): co może zrobić asystent pracownika?

```mermaid
flowchart LR
    A[01 · Pracownik pyta] --> B[02 · Asystent czyta<br/>dozwolone źródła] --> C[03 · Asystent przygotowuje<br/>zgłoszenie] --> D[04 · Pracownik<br/>zatwierdza wysłanie]
```

- **Pyta** – pracownik pyta o procedurę albo o swoją sprawę kadrową, np. jak poprawić własne dane w HR.
- **Czyta** – tylko dozwolone źródła: procedury i własny rekord HR pytającego. Odpowiedź pisze model dostawcy.
- **Przygotowuje** – zgłoszenie w systemie zgłoszeń (ITSM), gotowe do wysłania.
- **Zatwierdza** – nic nie wychodzi bez zgody pracownika. Asystent nie zmienia danych w HR.

## 04 · Karta przypadku (22–37′): cztery pytania o nasz przypadek

1. **Komu i w czym ma pomóc system?** Kto pyta i jaką jedną sprawę załatwia. Jedno zastosowanie, nie „AI dla firmy”.
2. **Z czego korzysta i co wolno mu zrobić?** Źródła, z których czyta, i działania, które wykonuje. Co dzieje się tylko po akceptacji człowieka.
3. **Kto odpowiada za usługę?** Stanowisko albo osoba, nie dział. Ta osoba mówi „start” i „stop”.
4. **Kiedy trzeba ją wstrzymać i kto to robi?**

## 05 · Ćwiczenie w grupach (do 37′, omówienie 37–45′): spróbujmy na asystencie

- **Organizacja** – ok. 2000 pracowników z kontem firmowym. Setki pytań miesięcznie do HR i service desku o sprawy opisane w procedurach.
- **Źródła i działania** – ok. 400 procedur w intranecie, rekord HR pytającego, model zewnętrznego dostawcy. Zgłoszenie w systemie zgłoszeń po akceptacji pracownika.
- **Kto za to odpowiada?** – Zarząd nie powiedział. Projekt prowadzi IT, procedury piszą działy, pytania obsługuje HR.

> **Zadanie:** na jednej kartce zapiszcie odpowiedzi na pytania 1–3, jedno lub dwa zdania na pytanie. Kartka wraca po przerwie.

## 06 · Przypadek: chatbot MyCity, Nowy Jork (55–63′) – jakiej odpowiedzi udzielił MyCity?

| Cel | Odpowiedź | Reakcja |
|---|---|---|
| **Po co powstał.** Chatbot na portalu MyCity miał odpowiadać przedsiębiorcom na pytania o prowadzenie firmy w Nowym Jorku. Uruchomiony jesienią 2023 r. | **Co powiedział.** W teście dziennikarzy The Markup i THE CITY (marzec 2024) stwierdził, że pracodawca może zabierać pracownikom część napiwków. W Nowym Jorku to nielegalne. | **Co zrobiło miasto.** Burmistrz zapowiedział poprawki. Na stronie pojawiło się zastrzeżenie, że odpowiedzi nie są poradą prawną. Bot odpowiadał dalej. |

## 07 · Dyskusja (63–71′): co zrobilibyście po takiej odpowiedzi?

**Udokumentowane:**

- 2024: zastrzeżenie „to nie porada prawna”, zapowiedź poprawek, bot odpowiada dalej.
- Testy i raporty urzędu były; audyt z grudnia 2025 r. zalecił ustrukturyzowane testy, urząd się nie zgodził.
- Styczeń 2026: nowa administracja wyłącza bota przy przeglądzie oszczędności.

**Propozycje sali:**

- Czy po tym zdarzeniu wstrzymujecie odpowiedzi bota w tym obszarze?
- Kto powinien móc o tym zdecydować?
- Jedno zdanie od grupy: kto, co i kiedy.

## 08 · Test karty (71–86′): dopiszcie jedno zdanie do karty asystenta

```mermaid
flowchart LR
    A[01 · Dopiszcie zdanie] --> B[02 · Oddajcie kartkę sąsiadom] --> C[03 · Sąsiedzi dostają incydent] --> D[04 · Kto i co ma teraz zrobić?]
```

- **Zdanie** – pytanie 4 na tej samej kartce: kiedy wstrzymujecie asystenta i kto to robi.
- **Wymiana** – kartka idzie do grupy obok. Sąsiedzi czytają tylko to, co na niej jest.
- **Incydent** – prowadzący daje sąsiadom jeden przykład zdarzenia z asystentem.
- **Odpowiedź** – jedno zdanie: kto i co ma teraz zrobić według karty. Jeśli nie wiadomo, karta ma lukę.

## 09 · Omówienie (86–92′): czy nasz zapis działa?

| | Zapis | Ocena |
|---|---|---|
| **Przed poprawką** | „Wyłączamy asystenta, gdy będzie działał źle, a decyzję podejmuje komitet ds. AI” | Nie wiadomo, co sprawdzić. Nie wiadomo, kto i jak szybko. |
| **Po poprawce** | „Jeśli asystent pokaże pracownikowi cudze dane kadrowe bez uprawnienia, dyżurny IT natychmiast go wstrzymuje” | Warunek da się sprawdzić. Decyduje stanowisko, nie gremium. |

## 10 · Wybór tematu (92–100′): jaki temat wybrać?

- **Model językowy** – system pisze albo rozumie tekst dzięki modelowi językowemu.
- **Dane osobowe** – przetwarza dane konkretnych osób: klientów, pracowników, mieszkańców.
- **Działanie** – zapisuje, wysyła albo zakłada coś w innym systemie.
- **Zewnętrzny dostawca** – model albo usługa pochodzi od dostawcy spoza organizacji.
- **Bez nazw** – własny przypadek opisujecie bez nazw firm, systemów i danych, po których można rozpoznać organizację.

> **Przykład spoza HR:** asystent reklamacji przygotowuje odpowiedź na podstawie sprawy klienta na modelu zewnętrznego dostawcy i zapisuje ją w CRM po akceptacji konsultanta.

## 11 · Zadanie i pytania (do 100′): co oddajecie do 19 listopada?

| Data | Etap |
|---|---|
| 7.11 | dziś |
| 19.11 | karta waszego przypadku |
| 22.11 | decyzja o temacie |
| 29.11 | ewentualna korekta |

- **Co** – jedna krótka karta: nazwa przypadku, skład grupy i cztery odpowiedzi, jedno lub dwa zdania na każdą.
- **Jak** – plik `08-teczka-grupa-X.docx` (X = numer grupy) na kanale przedmiotu na Discordzie, do końca dnia 19.11.
- **Skąd** – szablon, instrukcja z przykładami i materiały na kolejne zajęcia: architekturaai.pl.
- **Za co punkt** – 1 pkt dla każdego w grupie za kartę w terminie. Zaliczenie: obecność na co najmniej 4 z 5 zajęć.

---

## Dodatek: harmonogram kursu

**Semestr 1 · Przedmiot 1**

| # | Data | Temat |
|---|---|---|
| 1 | 7.11.2026 (sob.) | Przypadek użycia z właścicielem |
| 2 | 22.11.2026 | Role, bramki, kontrolki |
| 3 | 6.12.2026 | Mapa ryzyk I: prompt injection |
| 4 | 20.12.2026 | Mapa ryzyk II: agenci, uprawnienia |
| 5 | 10.01.2027 | Dostawcy i łańcuch dostaw AI |

**Semestr 2 · Przedmiot 2**

| # | Data | Temat |
|---|---|---|
| 6 | 7.03.2027 | AI Act jako źródło wymagań |
| 7 | 21.03.2027 | RODO, ocena skutków, nadzór człowieka |
| 8 | 11.04.2027 | Polityka użycia AI, shadow AI, kompetencje |
| 9 | 25.04.2027 | Cykl życia i zmiana systemu |
| 10 | 16.05.2027 | Incydent, dowody i przegląd |

## Dodatek: zasady zaliczenia

**Punkty w semestrze** (warunek: obecność na co najmniej 80% zajęć, czyli 4 z 5):

- 1 pkt za każde zajęcia, na których jesteście.
- 1 pkt za każdą pracę domową oddaną do następnych zajęć, dla każdego członka grupy.
- Maksimum 10 pkt; semestry liczone osobno.

| Punkty | Ocena |
|---|---|
| 5 pkt | dostateczna |
| 6 pkt | dostateczna plus |
| 7 pkt | dobra |
| 8 pkt | dobra plus |
| 9 pkt | bardzo dobra |

## Powiązania

- Przedmiot: [README](../README.md)
- [SEC08 · karta przypadku grupy](homework/08-teczka-grupa-SecurityAI.md) – karta przypadku grupy
- [SEC08 · zajęcia 2: bramka G1](../zjazd-02_2026-11-21/08-zaj02-prezentacja.md) – kolejne zajęcia
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#78 AI inventory i kill criterion](https://github.com/lukaszFD/cyber-sentinel/issues/78) – warunek wstrzymania usługi
