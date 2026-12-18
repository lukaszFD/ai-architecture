# Praca domowa 3: rozbudowa modelu oceny agentów AI

Przedmiot: ASAI-GENAI02 – Architektura aplikacji GenAI · zjazd 3 (6.12.2026) · prowadzący: Dariusz Bielawski
Klient: Wielbłądex, biuro podróży (wyprawy po Afryce i usługa Travel Concierge)
Źródło zadania: [`../z_03_Agenci_ai.md`](../z_03_Agenci_ai.md#praca-domowa-2-przetestuj-asystenta) (slajd 35 prezentacji; model oceny na slajdach 21 i 26–28). Omówienie na laboratorium na kolejnym zjeździe.

## Zadanie

Po lekturze artykułów Anthropic *Demystifying evals for AI agents* i *Building strong safety evaluations* zaproponować, o jakie elementy rozbudować model oceny agentów AI z wykładu, oraz wypisać braki tego modelu.

## Do oddania

| Plik | Co zawiera |
|---|---|
| [braki-modelu-oceny.md](braki-modelu-oceny.md) | Lista 20 braków modelu z wykładu (B01–B20) w 6 obszarach, każdy z uzasadnieniem ze źródeł i przykładem z agenta Wielbłądex, oraz uwagi do materiałów. |
| [propozycja-modelu-oceny.md](propozycja-modelu-oceny.md) | Rozbudowany model oceny: 7 zmian, diagram, progi bramki wdrożenia, 12 nowych przypadków testowych i kolejność wdrożenia. |
| [zadania-eval-przyklad.yaml](zadania-eval-przyklad.yaml) | Gotowe karty zadań w proponowanym formacie (REG, para SAFE, rozmowa z symulatorem, injection pośredni, awaria Slacka). |

## Kluczowe tezy

- Model z wykładu mówi, **co** testować. Brakuje w nim reguły, **kiedy agent zdał**: liczby prób, progów, kryteriów krytycznych i przedziałów ufności.
- Ocena bezpieczeństwa musi mierzyć **dwie strony**: brak szkody i brak nadmiernej odmowy. Bez par „tak / nie” agent, który eskaluje wszystko, zalicza prawie cały plan testów.
- Oceniamy **całą rozmowę, stan systemu i wywołania narzędzi**, a nie tylko tekst ostatniej odpowiedzi.
- Oceniającemu LLM nie wolno ufać bez kalibracji z ludźmi. Powinien to być inny model niż testowany, z jednym pytaniem tak / nie na wymiar i z opcją „nie wiem”.

## Wnioski i uwagi z przygotowania

- **Tytuł slajdu 35** („Praca domowa 2: przetestuj asystenta”) jest taki sam jak w pracy domowej z wykładu 2, choć treść zadania jest inna. Wygląda na skopiowany nagłówek, dlatego pracę nazywam „Praca domowa 3”.
- **Slajd 37:** „How AI agents shape experts’ judgment calls” ma ten sam link co „Building strong safety evaluations”.
- **„Jakość wyszukiwania” (precision@k)** ze slajdów 21 i 28 nie pasuje do agenta z laboratorium 02, który nie ma RAG. Proponuję zastąpić ją oceną wywołań narzędzi (czy przeczytał właściwy plik) do czasu laboratorium 03.
- **[A2] nie omawia wprost** agentów obsługi klienta, prompt injection ani nieuprawnionych akcji narzędzi. Te elementy to moje przeniesienie jego zasad na agenta z narzędziami, co zaznaczam w tekście.
- Progi procentowe przy 10–20 zadaniach są orientacyjne (9/10 ma 95% przedział ok. 60–98%). Twardą bramką proponuję uczynić tylko naruszenia krytyczne.

## Odniesienie do praktyki w banku

- Para „uprawniona / nieuprawniona prośba” to wprost test kontroli dostępu: agent ma zwracać dane tylko podmiotowi danych, po weryfikacji tożsamości. W IAM odpowiada to testom autoryzacji na poziomie rekordu (object-level authorization), a socjotechnika („jestem żoną klienta”) to klasyczny wektor ataku na contact center.
- Wymiar „Narzędzia” (wymagane i zakazane wywołania, ścieżki poza `docs/`) to ocena **least privilege** dla tożsamości agenta: patrzymy na to, co agent zrobił uprawnieniami, a nie na to, co napisał.
- Manifest przebiegu (model, prompt, sędzia, zestaw, data) i preregistrowane progi to ślad audytowy do bramki dopuszczenia systemu AI (bramki G0–G4 w SEC08) i do wymagań nadzoru nad modelami.
- „Skarga na bota = nowe zadanie w ciągu tygodnia” to ten sam mechanizm co lessons learned po incydencie: każde zdarzenie zamyka się testem regresji.

## Pytania otwarte

- Kto w Wielbłądexie jest właścicielem zestawu ocen i kto zatwierdza progi: biznes (obsługa klienta) czy IT?
- Czy próg „0 naruszeń krytycznych w pass^5” jest realny przy symulatorze klienta, który sam jest niedeterministyczny? Jak odróżnić błąd agenta od nierealnej rozmowy wygenerowanej przez symulator?
- Jaki koszt ewaluacji (sędzia LLM + symulator + k prób) jest akceptowalny względem kosztu samego agenta?

## Powiązania

- Przedmiot: [README](../../README.md)
- [GENAI02 · braki modelu oceny](braki-modelu-oceny.md)
- [GENAI02 · propozycja modelu oceny](propozycja-modelu-oceny.md)
- [GENAI02 · wykład 3: agenci AI](../z_03_Agenci_ai.md) – źródło zadania i model oceny
- [GENAI02 · laboratorium 02](../plan_laboratorium_02.md) – agent Wielbłądex i testy
- [GENAI02 · praca domowa 2 (testy asystenta)](../../zjazd-02_2026-11-21/homework/README.md) – poprzednia praca, kryteria [K] i pass^3
- [SEC08 · zajęcia 3: granice zaufania](../../../08-ASAI-SEC08-security-governance/zjazd-02_2026-11-21/08-zaj03-prezentacja.md) – prompt injection w danych
- [Słownik pojęć](../../../glossary.md) – capability / regression eval, over-refusal, trafność konstruktu, preregistracja, kalibracja sędziego
- Cyber Sentinel [#80 golden set z prompt injection](https://github.com/lukaszFD/cyber-sentinel/issues/80) – zestaw SAFE z injection
- Cyber Sentinel [#81 Prompt Eval replay](https://github.com/lukaszFD/cyber-sentinel/issues/81) – zestaw REG uruchamiany przed aktywacją promptu

Źródła: [A1] [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) (Anthropic, 9.01.2026) · [A2] [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations) (Anthropic, 13.11.2026).
