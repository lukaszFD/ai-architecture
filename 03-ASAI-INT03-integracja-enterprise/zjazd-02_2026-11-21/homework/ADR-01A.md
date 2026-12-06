# ADR-01A: Ograniczenie chatbota wycen dla dealerów B2B

| Pole | Wartość |
|---|---|
| Status | Proposed |
| Data zgłoszenia | 2026-11-28 |
| Autor | Michał K., Szymon J., Łukasz D., Witold M., Dmytro D., Grzegorz G., Grzegorz F., Adam G. |
| Sponsor biznesowy | CCO |
| Poziom ryzyka i ścieżka | wysokie – pełna |
| Decydent | ARB |
| Data i dowód zatwierdzenia | oczekuje |

## 1. Kontekst - problem i siły napędowe
- **Potrzeba biznesowa:** zarząd proponuje: „Uruchommy chatbota AI dla 450 zewnętrznych dealerów, podpiętego bezpośrednio do bazy ERP i aktualnych cenników z rabatami”. Wyceny są wolne i niedokładne, bo ceny i rabaty są rozproszone w lokalnych arkuszach handlowców i ERP. Bez decyzji CCO może kupić narzędzie AI poza kontrolą IT (Shadow AI). Decyzja dotyczy wyłącznie wyceny z rabatami.
- **Ograniczenia:** ERP ma 15 lat i nie ma API. Rabaty trafiają do ERP dopiero po podpisaniu umowy. Jedna trzecia z 40 000 indeksów w ERP to duplikaty. W IT nie ma osób z doświadczeniem we wdrażaniu modeli językowych.
- **Regulacje i bezpieczeństwo:** dane cenowe i rabatowe są poufne (P10). Chatbot dla dealerów podlega obowiązkowi informowania, że rozmawiają z AI (EU AI Act).
- **Powiązane pryncypia:** P4, P5, P6, P7, P8, P10, P11, P12, P13, P14, P15, P16.
- **Pytanie decyzyjne:** Czy i w jakim zakresie udostępnić dealerom chatbota AI z bezpośrednim dostępem do ERP, cenników i rabatów?

### Zdolność biznesowa a zdolności modelu

Firma potrzebuje **szybkiej, dokładnej i powtarzalnej wyceny dla dealera**. Pomysł zarządu utożsamia ją ze zdolnością modelu do prowadzenia rozmowy, choć wycena składa się z kroków o różnych wymaganiach:

| Krok wyceny | Wymagana zdolność | Czy LLM się nadaje? |
|---|---|---|
| Zrozumienie zapytania dealera | rozumienie tekstu w różnych językach | Tak |
| Obliczenie ceny | dokładne i powtarzalne obliczenie według reguł | Nie: model nie gwarantuje powtarzalnego wyniku nawet przy pełnych danych, a przy niepełnych generuje wiarygodnie brzmiące, lecz błędne ceny (halucynacje) |
| Zastosowanie rabatu dealera | egzekwowanie ustalonych warunków rabatowych | Nie: rabat wynika z warunków ustalonych przez handlowca, a nie z interpretacji tekstu |
| Ochrona rabatów innych dealerów | kontrola dostępu | Nie: model nie chroni danych, do których ma dostęp |
| Odpowiedź dla dealera | redagowanie tekstu | Tak, jeśli liczby pochodzą z systemu |

**Wniosek:** LLM może być interfejsem wyceny, ale nie jej źródłem.

### Ryzyka szczątkowe

**Błędny rabat.** Prawdopodobieństwo jest wysokie, bo problem tkwi w danych: ERP nie zna aktualnych rabatów i zawiera duplikaty indeksów. Bot podawałby błędne ceny nawet przy bezbłędnym modelu, a dane o niskiej jakości nie mogą być podstawą automatycznych decyzji (P11). Dodatkowo dealerzy mają interes w tym, by przez prompt injection lub jailbreak skłonić model do naliczenia wyższego rabatu. Skutek jest wysoki, bo dealer potraktuje taką cenę jako ofertę PGP. Dla ilustracji skali: w MegaCalc zdarza się, że błąd zaokrąglenia zaniża wartość kontraktu fasadowego o 150 000 PLN. Możliwe zabezpieczenie to kontrola każdej wyceny przez handlowca, czyli zatwierdzanie wyników przez człowieka (P7). Obniża ono ryzyko, ale usuwa zysk na czasie, a przy rzadkich błędach prowadzi do odruchowej akceptacji. Nie naprawia też braku aktualnych rabatów w ERP. **Ryzyko szczątkowe: wysokie.**

**Ujawnienie marż.** Prawdopodobieństwo jest wysokie. Rabaty ustalają indywidualnie handlowcy we własnych arkuszach, więc różnią się między dealerami. Każdy z 450 zewnętrznych dealerów może wielokrotnie próbować wyciągnąć od bota rabaty przyznane innym dealerom oraz marże PGP, na przykład za pomocą prompt injection lub jailbreaku. Marże mogą być zapisane w cennikach i w ERP albo dać się z nich wyliczyć. Skutek jest wysoki, bo dealerzy, którzy poznają lepsze rabaty innych, mogą zażądać takich samych warunków. Możliwe zabezpieczenia to instrukcje dla modelu i filtry zapytań. Utrudniają atak, ale nie istnieje metoda, która go wyklucza, dopóki model ma dostęp do tych danych. **Ryzyko szczątkowe: wysokie.**

**Integracja z ERP.** Zapytania 450 dealerów trafiałyby bezpośrednio do produkcyjnej bazy w nieprzewidywalnej liczbie. Lead Enterprise Architect ostrzega, że wstrzyknięcie narzędzia AI do produkcyjnej bazy MSSQL „bez warstwy fasadowej po prostu zabije ten system pod obciążeniem”. Skutkiem byłby przestój planowania produkcji (P4). Możliwe zabezpieczenie to kopia bazy tylko do odczytu (Read-Model). Usuwa ona obciążenie produkcyjnego ERP, ale model nadal widziałby wszystkie skopiowane dane, w tym dane klientów, a rabaty i tak byłyby nieaktualne. **Ryzyko szczątkowe: wysokie.**

**Wniosek:** mimo zabezpieczeń wszystkie trzy ryzyka pomysłu zarządu pozostają wysokie, dlatego pomysł zostaje odrzucony w tej formie.

## 2. Decyzja - konkretny wybór
**Postanowiono:** Odrzucamy chatbota wyceniającego z dostępem do ERP, cenników i rabatów. Najpierw porządkujemy cennik i reguły rabatowe w jednym źródle z wyznaczonym właścicielem (P8) i budujemy deterministyczny kalkulator w portalu B2B (opcja C). Kalkulator nie odpytuje produkcyjnego ERP, a potrzebne dane, np. katalog produktów, pobiera z kopii tylko do odczytu (Read-Model, P15). Chatbot może powstać później, wyłącznie jako interfejs do kalkulatora bez dostępu do ERP, cenników i rabatów (opcja D), po osobnej akceptacji ARB. Wtedy kalkulator rozpoznaje dealera z jego sesji logowania, a cenę pokazuje bezpośrednio, nie w tekście modelu.

**Rozważane opcje:**

| Opcja | Zalety | Wady / powód odrzucenia |
|---|---|---|
| A - pomysł zarządu: chatbot z dostępem do ERP, cenników i rabatów | szybka odpowiedź dla dealera | **odrzucona:** błędne ceny, wyciek marż i rabatów, ryzyko dla ERP |
| B - nic nie zmieniamy | brak kosztów wdrożenia | **odrzucona:** wyceny dalej wolne i niedokładne, rośnie Shadow AI |
| C - kalkulator bez LLM na jednym źródle cen [wybrana jako pierwszy krok] | dokładne i powtarzalne ceny, brak ryzyka modelu | czas na uporządkowanie rabatów, opór handlowców tracących swobodę rabatową |
| D - chatbot jako interfejs do kalkulatora [dopuszczona warunkowo jako drugi krok] | wygoda rozmowy w wielu językach | wymaga najpierw C, koszt wywołań modelu, zależność od dostawcy |

**Kupić / zbudować / rozbudować istniejące (P12):** kalkulator jako rozbudowa istniejącego portalu B2B. Dla chatbota model kupowany przez API, a cenniki i reguły zostają w PGP.

## 3. Status - cykl życia
- **Historia statusu:** 2026-11-28 – Proposed – autor ADR – zgłoszenie do ARB.
- **Kiedy zrewidować:** po wdrożeniu jednego źródła cen i kalkulatora. Wtedy ARB ocenia osobny ADR dla chatbota (opcja D).

## 4. Konsekwencje - bilans kompromisów

| Obszar | Zyskujemy | Tracimy / ryzyko |
|---|---|---|
| Koszt całkowity (TCO), limity kosztów (P6) | kalkulator to rozbudowa istniejącego portalu | koszt porządkowania cennika, w opcji D koszt wywołań modelu wymaga limitu |
| Czas i opóźnienia | wycena z kalkulatora od razu po jego wdrożeniu | brak szybkiego efektu dla CCO, ryzyko Shadow AI trwa dłużej |
| Uzależnienie od dostawcy (P16) | w opcji C brak dostawcy modelu, w D model wymienny | w opcji D zależność od dostawcy modelu |
| Ciągłość produkcji: plan wycofania, kto przyjmuje awarie (P4) | brak zapytań do produkcyjnego ERP | osobę przyjmującą awarie kalkulatora wskazuje Head of Platform. Przy awarii kalkulatora wycenę przygotowują handlowcy jak dotychczas, a chatbota można wyłączyć bez wpływu na kalkulator |
| Bezpieczeństwo i zgodność z prawem (P5) | model bez dostępu do cenników i rabatów | przed opcją D audyt dostawcy przez CISO |
| Dane i know-how (P8–P11) | jedno źródło cen z właścicielem, katalog bez duplikatów | porządkowanie danych wymaga czasu i decyzji CCO i CFO |
| Dług technologiczny: zaciągany / spłacany, plan (P14) | spłacany: lokalne arkusze rabatowe zastępuje jedno źródło cen | zaciągany: brak, Read-Model to nowy komponent z właścicielem w zespole integracji |

- **Odstępstwa od pryncypiów:** brak.
- **Odpowiedź na obiekcje ARB:**
  - CISO – wyciek danych – model nie ma dostępu do cenników, rabatów ani ERP.
  - Head of Platform – stabilność i awarie – nic nie odpytuje produkcyjnego ERP, chatbot można wyłączyć bez wpływu na wycenę.
  - CDO – jakość danych – wycena powstaje dopiero na uporządkowanym cenniku z właścicielem.
- **Działania wymagane:** wskazanie właściciela cennika i reguł rabatowych (CCO i CFO), plan ujednolicenia rabatów (CCO), uporządkowanie katalogu produktów (CDO), projekt kalkulatora z udziałem przedstawicieli handlowców i dealerów, tak aby był co najmniej tak wygodny jak obecne arkusze (Dyrektor IT, P13).

## Powiązania

- Przedmiot: [README](../../README.md)
- [INT03 · wykład 2: interesariusze i dług](../wyklad-2.md) – źródło zadania
- [INT03 · persony interesariuszy](persony-interesariusze.md) – interesariusze decyzji
- [INT03 · pryncypia i ład architektoniczny](../../zjazd-01_2026-11-07/pryncypia-i-lad-architektoniczny.md) – szablon ADR
- [Słownik pojęć](../../../glossary.md) – ARB
- [Cyber Sentinel × kurs – analiza powiązań](../../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#48 Epic: SDLC and testing](https://github.com/lukaszFD/cyber-sentinel/issues/48) – ADR w repozytorium projektu
