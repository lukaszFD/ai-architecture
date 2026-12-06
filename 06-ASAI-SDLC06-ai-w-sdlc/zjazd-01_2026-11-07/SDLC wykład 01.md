# AI w procesie wytwarzania oprogramowania i pracy zespołów IT – Wprowadzenie do SDLC, tryby pracy AI

**Prowadzący:** Krzysztof Luks (kluks@pjwstk.edu.pl)
**Data:** 8 listopada 2026
Architektura Systemów AI w Organizacji · PJATK

> Konwersja pliku `SDLC wykład 01.pdf` (22 slajdy) do Markdown. Diagramy faz i poziomów autonomii odtworzone w Mermaid.

---

## 01 · Software Development Life Cycle

*Podział procesu tworzenia oprogramowania na serię dobrze zdefiniowanych następujących po sobie faz.*

### SDLC ma każdy, nawet jeżeli o tym nie wie

- **Metodyka** – ustrukturyzowany, powtarzalny i iteracyjny framework zespołów inżynierii oprogramowania obejmujący całość procesu.
- **Fazy** – planowanie, budowa, testy, wdrożenie i utrzymanie jako połączone etapy z jasnymi celami i wynikami.
- **Produkty wyjściowe** – każda faza ma zdefiniowane deliverables, które razem tworzą roadmapę projektu.
- **Równowaga** – SDLC godzi wymagania biznesowe, zasoby i złożone środowisko IT.

> **Zapamiętaj:** SDLC ma każdy, nawet jeżeli o tym nie wie. Pytanie, czy jest on świadomy i przemyślany, czy chaotyczny i nieefektywny.
>
> **Zapamiętaj:** SDLC to rama procesu, nie konkretna jego odmiana (waterfall, agile, devops).

### Pięć korzyści z dobrego SDLC

| Obszar | Korzyść | Opis |
|---|---|---|
| Koszty | **Przewidywalność** | Jasne fazy pozwalają szacować budżet i czas oraz unikać drogich zmian na końcu. |
| Jakość | **Wyższa jakość** | CI/CD, code review i testy automatyczne wykrywają błędy wcześnie. |
| Zespół | **Przejrzystość** | Wszyscy wiedzą, na jakim etapie jest projekt i kto za co odpowiada. |
| Skala | **Standaryzacja** | Jednolite procedury ułatwiają onboarding i utrzymanie kodu. |
| Ryzyko | **Bezpieczeństwo** | Wczesne wykrywanie zagrożeń (Shift Left) i zgodność z RODO czy ISO. |

### Fazy SDLC

```mermaid
flowchart LR
    F1[01 · Planowanie<br/>i analiza] --> F2[02 · Projektowanie] --> F3[03 · Implementacja] --> F4[04 · Testy] --> F5[05 · Wdrożenie] --> F6[06 · Utrzymanie]
```

- **Planowanie i analiza** – cel lub potrzeba biznesowa i wymagania powstają, zanim ruszy implementacja.
- **Projektowanie, kod, testy, wdrożenie** – te fazy zamieniają wymagania w działający system.
- **Utrzymanie i wycofanie** – pamiętajmy, że SDLC obejmuje całość życia oprogramowania.

---

## 02 · Fazy i role

*Kto odpowiada za co w każdej fazie.*

### Od celu biznesowego do kodu

| Faza | Produkty | Kluczowe role |
|---|---|---|
| Planowanie | karta projektu, harmonogram, studium wykonalności | Sponsor / PO, PM, Tech Lead |
| Analiza | specyfikacja wymagań (SRS/BRD), mapy procesów, backlog | BA / SA, PO, UX Researcher |
| Projektowanie | SDD, model danych, makiety, model zagrożeń | Architekt, UI/UX, Security Engineer |
| Implementacja | kod, testy jednostkowe i integracyjne, dokumentacja | Programiści, Tech Lead, DevOps |

### Od testów do utrzymania

| Faza | Produkty | Kluczowe role |
|---|---|---|
| Testy | scenariusze, raporty testów i błędów | QA, pentesterzy, użytkownicy (UAT) |
| Wdrożenie | artefakty, pipeline'y, plany wdrożenia i rollbacku | DevOps / Release Manager, SRE, QA |
| Utrzymanie | metryki, raporty, instrukcje operacyjne | SRE, wsparcie L2/L3, PO / analityk |

---

## 03 · Tryby pracy AI

*Od podpowiadacza w IDE do fabryki oprogramowania.*

### Zapamiętaj: gdzie w procesie SDLC można zastosować AI?

> Krótka odpowiedź: **wszędzie**.
> Trudniejsze pytanie: **jak?**

### Sześć poziomów autonomii AI

```mermaid
flowchart LR
    L0[0 · Podpowiadacz] --> L1[1 · Stażysta] --> L2[2 · Junior] --> L3[3 · Programista] --> L4[4 · Zespół] --> L5[5 · Dark factory]
```

| Poziomy | Rola człowieka |
|---|---|
| 0–2 | Człowiek pisze, kieruje i na bieżąco sprawdza. |
| 3 | Człowiek zarządza i weryfikuje kod generowany przez AI. |
| 4–5 | AI działa bez nadzoru; człowiek ocenia wynik albo wyznacza cele. |

### Poziomy 0–2: człowiek nadal pisze i kontroluje

| Poziom | Nazwa | Opis |
|---|---|---|
| 0 | Podpowiadacz w IDE | „Volvo twoich starych w automacie”. Programista jest pełnym autorem kodu. |
| 1 | Stażysta | Asystent pasa ruchu. AI robi rutynę: komentarze, testy do gotowych metod. |
| 2 | Junior developer | Autopilot na autostradzie. Pair programming z AI, przegląd kodu na bieżąco. |

### Poziomy 3–5: człowiek przestaje pisać kod

| Poziom | Nazwa | Opis |
|---|---|---|
| 3 | Programista | Auto z „awaryjnym kierowcą”. Człowiek jest managerem i wąskim gardłem weryfikacji. |
| 4 | Zespół agentów | Robotaksówka. AI sama wykonuje i weryfikuje długie zadania; człowiek ocenia wynik. |
| 5 | Dark factory | Czarna skrzynka zmieniająca specyfikację w oprogramowanie. Człowiek zarządza celami. |

---

## 04 · Nie tak szybko

*Łyżka dziegciu: autonomia nie jest za darmo.*

### Trzy wnioski o autonomii

- **Pętla, nie firma** – poziom autonomii jest cechą konkretnej pętli pracy, a nie całego zespołu czy firmy.
- **Formalizacja pomaga** – im bardziej sformalizowany SDLC, tym lepiej nadaje się do automatyzacji przez AI.
- **Kodowanie intencją** – między poziomem 2 a 3 przechodzimy od pisania instrukcji do architektury i logiki biznesowej.
- **Specyfikowanie zadań** – na poziomie 4 i 5 człowiek jest autorem specyfikacji i oceniającym wyniki.

> **Specyfikacje:** specyfikacje, których nikt nigdy nie czytał, nagle stają się kluczowym elementem procesu.

### DORA: AI wzmacnia to, co już jest w procesie

| Dobre praktyki | Słabe praktyki |
|---|---|
| sprawna weryfikacja i testy | chaotyczny lub słaby SDLC |
| czytelne role i odpowiedzialność | brak weryfikacji i przejrzystości |
| AI wzmacnia dobre nawyki | AI potęguje problemy |

### Szybszy kod bez szybszej weryfikacji pogarsza sytuację

- **Podatek weryfikacyjny** – wynik AI trzeba sprawdzić, a to kosztuje czas człowieka.
- **Wąskie gardło** – przyspieszamy generowanie kodu, ale nie weryfikację.
- **Pytanie do sali** – czy wraz z obecnością AI w organizacjach zaufanie do jej wyników rośnie, czy maleje?

> **≈ 30%** respondentów DORA ufało wynikom AI w niewielkim stopniu albo wcale.

### Odczucie szybkości nie jest pomiarem

- **Pomiar** – w badaniu METR z 2025 r. doświadczeni programiści z AI pracowali wolniej.
- **Odczucie** – mimo to byli przekonani, że pracują szybciej.
- **Powtórzenie badania** – w lutym 2026 r. METR uznał wyniki za trudne do interpretacji: część programistów nie chciała pracować bez AI.

> **19%** wolniej pracowali doświadczeni programiści z AI (METR, 2025).

### Dwie pułapki: izolacja i utrata widoczności

| Deweloper sam z modelem | Czarna skrzynka |
|---|---|
| jedna osoba, jeden model, brak drugiej pary oczu | kod powstaje szybciej niż decyzje |
| wiedza o rozwiązaniu zostaje w czyjejś głowie | menedżerowie tracą metryki |
| „The guy who wrote this is gone on steroids” | architekci tracą wgląd w powstawanie rozwiązań |

---

## Kontakt i praca domowa

- **Kontakt:** kluks@pjwstk.edu.pl
- **Praca domowa:** mapa autonomii dla zadań z architekturaAI.pl

## Ćwiczenie

1. **Role:** Deweloper, Manager (PM), Architekt.
2. **Specyfikacja zadania:** utworzenie formularza rejestracji reklamacji/szkody.
3. PM szacuje czas potrzebny na implementację metodą „tradycyjną”.
4. Architekt przygotowuje listę wymagań od strony architektury (np. bezpieczeństwo na podstawie OWASP Top 10).
5. Deweloper wajbuje.
6. Manager porównuje swoje szacunki z faktycznym czasem zużytym na implementację. Jakie wnioski?
7. Architekt pyta o realizację wymagań przygotowanych wcześniej, o użyte biblioteki, bezpieczeństwo, obsługę błędów.
8. Deweloper odpowiada.

## Powiązania

- Przedmiot: [README](../README.md)
- [SDLC06 · treść pracy domowej 1](homework/pracdom%2001.md) – treść pracy domowej
- [SDLC06 · praca domowa 1: poziomy autonomii](homework/pracdom-01-odpowiedz.md) – odpowiedź
- [SDLC06 · wykład 2: Minions i Dark Factory](../zjazd-02_2026-11-21/SDLC%20wykład%2002.md) – kolejny wykład
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#48 Epic: SDLC and testing](https://github.com/lukaszFD/cyber-sentinel/issues/48) – SDLC projektu: od PR do wdrożenia
