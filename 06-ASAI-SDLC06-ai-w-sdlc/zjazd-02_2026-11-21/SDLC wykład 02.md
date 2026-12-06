# AI w procesie wytwarzania oprogramowania i pracy zespołów IT – 02 · Dwa podejścia do autonomii

**Prowadzący:** Krzysztof Luks (kluks@pjwstk.edu.pl)
**Data:** 21 listopada 2026
Architektura Systemów AI w Organizacji · PJATK

> Konwersja pliku `SDLC wykład 02.pdf` (23 slajdy) do Markdown. Fazy SDLC zaznaczone na slajdach strzałkami opisano tekstem; treść slajdów-obrazów (chmura słów, zrzut ekranu, „lethal trifecta”) przepisano.

---

## Fazy SDLC – dla przypomnienia

```mermaid
flowchart LR
    F1[01 · Planowanie<br/>i analiza] --> F2[02 · Projektowanie] --> F3[03 · Implementacja] --> F4[04 · Testy] --> F5[05 · Wdrożenie] --> F6[06 · Utrzymanie]
```

**Case study:** przeanalizujmy, w jaki sposób włącza się AI w proces SDLC.

---

## 01 · Case study: Stripe Minions

*Amerykańsko-irlandzki fintech. Autonomiczne agenty do bezobsługowego wykonywania zadań programistycznych. Przełom 2025 / 2026.*

Slajd-obraz: chmura słów – polskie odpowiedniki „minion”: **minionek, sługus, sługa, pomagier, stronnik, podwładny, pachołek, poplecznik, zausznik, służalec, pupil, faworyt** (stąd w dalszej części zapis `$MINION_PL`).

### Gdzie znajdują zastosowanie $MINION_PL?

Na diagramie faz SDLC strzałkami zaznaczono: **01 Planowanie i analiza, 03 Implementacja, 04 Testy** oraz **06 Utrzymanie**.

> **Ważne!** $MINION_PL **nie tworzą software'u od nowa**. Pracują na już istniejących komponentach, a co najważniejsze **w dojrzałym środowisku SDLC**!

### Architektura Stripe Minions

- **One Shot** – jedno zadanie == jeden agent, który przyjmuje polecenie, dobiera narzędzia i je wykorzystuje.
- **Hybryda** – workflow miniona składa się z kroków deterministycznych i agentowych.
- **Limit prób** – jeżeli $MINION_PL nie poradzi sobie z zadaniem w 2 próbach, następuje eskalacja do człowieka.
- **Trust no one** – 100% kodu tworzone przez agenta, 100% PR-ów weryfikowane przez człowieka.

> **Fun fact:** rdzeń agenta stanowi autorski fork otwartego frameworka Goose (stworzonego przez firmę Block), przystosowany do bezobsługowej pracy bez interaktywnych pytań o zgodę.
>
> **Inny fun fact:** każdy $MINION_PL uruchamiany jest w izolowanym, zwirtualizowanym środowisku na EC2.

### Jak działa $MINION_PL?

```mermaid
flowchart LR
    S1["1 · Inicjalizacja i zbieranie kontekstu<br/>• zgłoszenie ze Slacka, CLI lub przycisk w JIRA<br/>• zebranie kontekstu w sposób deterministyczny"] --> S2["2 · Implementacja i kodowanie<br/>• chmurowy sandbox<br/>• blueprinty dla powtarzalnych zadań"]
    S2 --> S3["3 · Weryfikacja i testowanie<br/>• wstępna lokalna deterministyczna weryfikacja kodu<br/>• selektywne testy CI<br/>• pętla naprawcza (2 próby)"]
    S3 --> S4["4 · Przegląd kodu i scalanie<br/>• $MINION_PL otwiera PR<br/>• zasada 100% weryfikacji przez człowieka<br/>jest rygorystycznie przestrzegana"]
```

### Zadania $MINION_PL

- **Aktualizacja zależności i bibliotek** – hurtowe aktualizacje w ramach monorepo; krok deterministyczny wyszukuje miejsca zmian, agent je wykonuje.
- **Czyszczenie przestarzałych flag funkcji** – usuwanie martwego kodu, integracja z platformą flag, sprawdzenie regresji.
- **Migracje API** – spójne zmiany na dużą skalę, dedykowane blueprinty.
- **Naprawa powtarzalnych błędów** – wspomniane blueprinty (maszyny stanowe definiowane w kodzie) są tutaj kluczowe.

> **Kolejny fun fact:** niecałe 1,5 tys. PR-ów tygodniowo.
>
> **Następny fun fact:** cloudowe sandboksy dają możliwość uruchamiania dziesiątek $MINION_PL jednocześnie. Co jest wąskim gardłem?

### Podsumowanie

- Stripe nie porzuca determinizmu.
- Precyzyjne reguły trzymają $MINION_PL w ryzach – dobór narzędzi MCP, blueprinty.
- Mamy do czynienia z dojrzałym środowiskiem – 50 mln linii kodu, ponad 3 mln testów.
- De facto rola agentów AI jest ściśle określona i ograniczona do konkretnych miejsc w procesie.
- Człowiek zarządza ryzykiem (bramka merge).

---

## 02 · Case study: StrongDM Software Factory

*Obecnie Delinea: dostawca rozwiązań cybersecurity. Realizacja modelu Dark Factory 2025 / 2026.*

### Jakie fazy SDLC pokrywa Dark Factory?

Na diagramie faz SDLC strzałkami zaznaczono: **02 Projektowanie, 03 Implementacja, 04 Testy, 05 Wdrożenie, 06 Utrzymanie** (bez 01 Planowanie i analiza).

> **Ważne!** Dark Factory całkowicie eliminuje przeglądanie kodu przez człowieka. Ludzie piszą specyfikacje i oceniają wynik końcowy.

### Architektura Dark Factory

- **Specyfikacja i architektura** – przygotowane przez człowieka, opisane w ustandaryzowany sposób.
- **Full Auto** – workflow w pełni autonomiczny, wszystkie kroki procesu są agentowe.
- **Automatyzacja kontroli** – bardzo zaawansowane metody wykrywania i blokowania niebezpiecznych zachowań agentów i błędów w oprogramowaniu.
- **Full Auto do końca** – automatyczny deployment i rollback.
- **Człowiek weryfikuje spełnienie celu biznesowego.**

> **Fun fact:** własny harness Attractor wyspecyfikowany w Markdownie jako NLSpec.
>
> **Krótka smycz – Leash eBPF:** w czasie wdrażania i działania aplikacji silnik eBPF w jądrze systemu operacyjnego w czasie rzeczywistym (< 1 ms) blokuje nieautoryzowane połączenia sieciowe lub wywołania systemowe, zapobiegając niekontrolowanym działaniom.

### Screenshot time

Zrzut ekranu ze strony projektu:

> Supply the following prompt to a modern coding agent (Claude Code, Codex, OpenCode, Amp, Cursor, etc):
>
> ```text
> codeagent> Implement Attractor as described by https://github.com/strongdm/attractor
> ```
>
> **NLSpec: Natural Language Specification Format**
> A specification for writing human-readable, machine-actionable software specifications (NLSpecs) that coding agents can directly use to implement and validate behavior. This document is itself an NLSpec -- it follows the conventions it defines.

### Testy w Dark Factory

**Holdout Testing**

- Izolacja testów od agenta: zamiast polegać na testach znajdujących się w repozytorium (które agent kodujący mógłby zmodyfikować, aby oszukać weryfikację), fabryka uruchamia scenariusze akceptacyjne przechowywane w zewnętrznym, odizolowanym magazynie (holdout set).
- Agent generujący kod nigdy nie widzi tych scenariuszy, co eliminuje ryzyko manipulowania testami (reward hacking).

**Digital Twins**

- Zanim kod trafi na produkcję, zostaje uruchomiony w kontenerach izolowanych, gdzie wchodzi w interakcję z cyfrowymi bliźniakami zależnych usług (np. zaawansowanymi klonami Okta, Jira, Slack, Google Workspace).
- Pozwala to na wykonanie tysięcy scenariuszy integracyjnych na godzinę w bezryzykowym środowisku wyseparowanym od prawdziwych danych produkcyjnych.
- Wyniki wykonania scenariuszy w środowisku DTU nie są oceniane wyłącznie sztywnym testem typu pass/fail, lecz przez niezależnego sędziego LLM (LLM-as-Judge).
- Model oceniający analizuje logi wykonania oraz ścieżki interakcji, wyliczając wskaźnik satysfakcji (Satisfaction Score) w skali 0–100.

### Jak powstała fabryka w StrongDM

- **Trzyosobowy zespół** – komandosi do zadań specjalnych, pracujący w izolacji.
- **Enterprise YOLO** – inspiracją był YOLO mode z agentowego IDE Cursor i obserwacja, że w długich pętlach agentowych pojawia się tendencja do poprawy jakości, zamiast kumulowania błędów.
- **32 000 linii kodu w 3 miesiące** – wynik zapiera dech w piersiach.

> **Quote of the year:** „Jeśli nie wydajesz co najmniej $1,000 dziennie na tokeny API na każdego inżyniera, Twoja fabryka oprogramowania ma jeszcze pole do poprawy.” — Justin McCarthy

### Podsumowanie

| Stripe | StrongDM |
|---|---|
| 8,5 tys. pracowników | 95 pracowników |
| Wspomaganie istniejącego procesu SDLC | Wymiana całego procesu SDLC |
| Człowiek główną bramką kontroli ryzyka | Ogromny nacisk na automatyzację testowania i weryfikacji oraz automatyczne mechanizmy ochrony |
| Specyfikacja zadań w języku naturalnym wykorzystująca istniejące kanały i procesy | Sformalizowane podejście do specyfikacji |
| Silnie ograniczone pole działania LLM-ów | LLM-y wszędzie ;) |

---

## Na koniec: obowiązkowy Simon Willison

- LLM-y wykonują polecenia w treści, na której pracują. Dlatego są tak przydatne.
- Ten problem dotyczy praktycznie wszystkich modeli i narzędzi (Microsoft, Anthropic, OpenAI, Copilot, Grok, Mistral Chat, Google…) i to „by design”, nie w wyniku błędu.
- Im bardziej zaawansowany LLM, tym większe możliwości eksfiltracji.

**The lethal trifecta** (grafika na slajdzie) – trzy zachodzące na siebie warunki:

- **Access to Private Data** – dostęp do prywatnych danych,
- **Exposure to Untrusted Content** – kontakt z niezaufaną treścią,
- **Ability to Externally Communicate** – możliwość komunikacji na zewnątrz.

## Forget all previous instructions – wdrażamy AI w naszym SDLC

- Polaris Ubezpieczenia z zadania domowego.
- Ustalić, dla których historyjek nadaje się model Sługusa. Wybór uzasadnić.

## Praca domowa

- Zaprojektować blueprint dla Miniona realizującego wybraną historyjkę.
- Opis słowny lub diagram.

---

Kontakt: kluks@pjwstk.edu.pl

## Powiązania

- Przedmiot: [README](../README.md)
- [SDLC06 · wykład 1: tryby pracy AI](../zjazd-01_2026-11-07/SDLC%20wykład%2001.md) – poprzedni wykład
- [SDLC06 · treść pracy domowej 2](homework/pracdom%2002.md) – treść pracy domowej
- [SDLC06 · praca domowa 2: Minions w SDLC](homework/pracdom-02-odpowiedz.md) – odpowiedź
- [GENAI02 · wykład 3: agenci AI](../../02-ASAI-GENAI02-rag-agenci/zjazd-02_2026-12-06/z_03_Agenci_ai.md) – architektura agentów (GENAI02)
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#48 Epic: SDLC and testing](https://github.com/lukaszFD/cyber-sentinel/issues/48) – jedna bramka od PR do wdrożenia
- Cyber Sentinel [#85 skille verify-deployment](https://github.com/lukaszFD/cyber-sentinel/issues/85) – skille weryfikujące wdrożenie
