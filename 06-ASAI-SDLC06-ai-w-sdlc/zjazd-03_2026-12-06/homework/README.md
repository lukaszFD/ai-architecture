# Praca domowa 03 – specyfikacja formularza zgłoszenia szkody (Spec-Driven Development)

- **Przedmiot:** ASAI-SDLC06 – AI w procesie wytwarzania oprogramowania i pracy zespołów IT
- **Zjazd:** III (5–6 grudnia 2026), wykład 3 „Spec-Driven Development w AI SDLC”
- **Prowadzący:** Krzysztof Luks
- **Źródło zadania:** `wyklad-03-sdd cz1.pdf`, slajd 42 „Do domu” (wersja Markdown: [wyklad-03-sdd cz1.md](../wyklad-03-sdd%20cz1.md))

## Zadanie

Napisać specyfikację „naszego formularza zgłoszeniowego” w wybranym formacie. To formularz zgłoszenia szkody z ćwiczenia na wykładzie 1, w case'ie Polaris TU S.A. Zadanie było zespołowe; wykonałem je samodzielnie.

## Do oddania

| Plik | Zawartość |
|---|---|
| [pracdom 03.md](pracdom%2003.md) | Treść zadania i wskazanie materiałów, z których wynika kontekst. |
| [pracdom-03-odpowiedz.md](pracdom-03-odpowiedz.md) | Wybór formatu (GitHub Spec Kit) z uzasadnieniem na podstawie slajdów, odrzucone alternatywy i powiązanie specyfikacji z sytuacją w Polaris. |
| [constitution.md](constitution.md) | Konstytucja Spec Kit dla serwisu `polaris-claims`: 7 niezmiennych zasad (OWASP, RODO, DORA, kontrakt z mainframe, testy, proporcjonalność). |
| [spec.md](spec.md) | Specyfikacja formularza w szablonie Spec Kit: user stories z Given/When/Then, przypadki brzegowe, 24 wymagania, kontrakt pól, kryteria sukcesu. |

## Wnioski i uwagi

- **Format:** GitHub Spec Kit, bo Polaris ma 14 zespołów, 2 dostawców i shadow AI na różnych narzędziach (wykład, slajd 39). Wymagania regulacyjne trafiają do konstytucji, więc obowiązują przy każdym prompcie. Ograniczenia pól zapisałem w stylu kontraktów `CONSTRAINT` z NLSpec (slajd 20).
- **Braki w materiałach:**
  - Slajd mówi o „naszym formularzu”, ale materiały nie definiują jego pól. Treść wynika z ćwiczenia na wykładzie 1 („formularz rejestracji reklamacji/szkody”) i z case'u Polaris z prac domowych 1–2.
  - Brakujące decyzje biznesowe oznaczyłem `[NEEDS CLARIFICATION]` (3 sztuki: nadawanie numeru szkody, EXIF GPS ze zdjęć, zgłoszenia od osób spoza Polaris), a limity techniczne opisałem jako założenia.
- **Praca samodzielna:** role z ćwiczenia (PM, Architekt, Deweloper) pokryłem sam. W pliku odpowiedzi jest tabela, która część specyfikacji wynika z której roli.
- **Uwaga do slajdów:** drobne błędy w PDF (np. „Pętla w w NLSpec”, „(bo i dlaczego)” przy kroku specify) opisałem w wersji Markdown wykładu.

## Powiązania

- Przedmiot: [README](../../README.md)
- [SDLC06 · wykład 3: Spec-Driven Development](../wyklad-03-sdd%20cz1.md) – wykład
