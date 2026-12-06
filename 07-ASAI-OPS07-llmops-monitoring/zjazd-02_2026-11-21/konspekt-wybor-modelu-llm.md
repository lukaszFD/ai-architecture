# Podsumowanie prezentacji: Jak wybierać modele LLM i zarządzać dostępem do nich – Zjazd [numer do uzupełnienia]

**Przedmiot:** LLMOps, Polsko-Japońska Akademia Technik Komputerowych (PJATK)
**Termin:** 21–22 listopada 2026
**Prowadzący:** Mieczysław Suska, Capgemini

> Konwersja pliku `konspekt-wybor-modelu-llm.pdf` (8 stron) do Markdown. Placeholder „[numer do uzupełnienia]” w tytule pochodzi z oryginału.

---

## Spis treści

1. [Założenia wyboru modelu](#1-założenia-wyboru-modelu)
2. [Rodzaje modeli i ich typy](#2-rodzaje-modeli-i-ich-typy)
3. [Jak wybrać model – zasada](#3-jak-wybrać-model--zasada)
4. [Komercyjne modele](#4-komercyjne-modele)
5. [Katalog modeli otwartych](#5-katalog-modeli-otwartych)
6. [Rankingi modeli (leaderboards)](#6-rankingi-modeli-leaderboards)
7. [Proces wyboru modelu: kryteria eliminacyjne i punktowane](#7-proces-wyboru-modelu-kryteria-eliminacyjne-i-punktowane)
8. [Szacowanie kosztu wykonania zadania](#8-szacowanie-kosztu-wykonania-zadania)
9. [Pułapki przy szacowaniu kosztów modeli LLM](#9-pułapki-przy-szacowaniu-kosztów-modeli-llm)
10. [Sposoby komunikacji z modelami LLM](#10-sposoby-komunikacji-z-modelami-llm)
11. [Ćwiczenie i zadanie domowe](#11-ćwiczenie-i-zadanie-domowe)
12. [Pytania sprawdzające](#pytania-sprawdzające)

## Prowadzący

Mieczysław Suska, Capgemini.

## 1. Założenia wyboru modelu

Nie ma jednego „najlepszego” modelu. Wybór modelu jest kompromisem między pięcioma kryteriami:

1. jakość,
2. opóźnienie,
3. koszt,
4. prywatność danych,
5. licencja.

## 2. Rodzaje modeli i ich typy

| Wymiar | Typy |
|---|---|
| Architektura | decoder-only; encoder-only; encoder-decoder; modele gęste (dense); Mixture of Experts; hybrydy |
| Licencja | zamknięte; open-weight; open-source |
| Sposób trenowania | bazowe (base / pretrained); instrukcyjne (instruct / chat); rozumujące (reasoning); wyspecjalizowane – kod, prawo, medycyna |
| Modalność | tekstowe; multimodalne; omni / natywnie multimodalne |
| Rozmiar | małe (SML) – 1–10 mld parametrów; średnie – 10–70 mld parametrów; duże (frontier) |
| Zastosowanie | ogólne vs zadaniowe; agentowe; długi kontekst; RAG / narzędzia |
| Język i dane | wielojęzyczne; regionalne (np. Bielik) |

## 3. Jak wybrać model – zasada

> Należy zacząć od lekkiego modelu, porównać go na własnych danych i zostać przy najlżejszym ustawieniu, które spełnia próg jakości.

## 4. Komercyjne modele

### 4.1. Poziomy modeli i ceny

Poziomy: flagowiec → wysoki środek → środek → mały/tani. Ceny w USD za 1 mln tokenów (wejście / wyjście).

| Poziom | OpenAI | Anthropic | Google | DeepSeek (API) |
|---|---|---|---|---|
| Flagowiec | GPT-6 Astra – $10 / $50 | Claude Fable 5.2 – $8 / $40 | Gemini 4 Carbon/Argon – $2 / $10 do 30.11.2026, potem $4 / $20 | – |
| Wysoki środek | GPT-6.1 Sol – $2 / $10 | Claude Opus 5.5 – $4 / $20 | Gemini 4 Neon (NOWOŚĆ) – $3 / $15 | DeepSeek V4 Pro – $0.66 / $1.98 poza szczytem, $1.32 / $3.96 w szczycie |
| Środek | GPT-6.1 Terra – $1 / $5 | Claude Sonnet 5.5 – $2 / $10 | Gemini 4 Hydrogen – $1.5 / $7.5 | – |
| Mały / tani | GPT-6 Luna – $0.10 / $0.50 | Claude Haiku 5.5 – $0.10 / $0.50 (prompt do 100K tokenów) | Gemini 3.5 Flash-Lite – $0.30 / $2.50 | DeepSeek V4.1 Flash – $0.15 / $0.60 poza szczytem, $0.30 / $1.20 w szczycie |

### 4.2. Dokumentacja dostawców dotycząca wyboru modelu

- OpenAI: https://developers.openai.com/api/docs/guides/model-selection
- Anthropic: https://platform.claude.com/docs/en/about-claude/models/choosing-a-model
- Google: https://aistudio.google.com/docs/latest-model
- DeepSeek (cennik): https://api-docs.deepseek.com/quick_start/pricing/

## 5. Katalog modeli otwartych

Katalog modeli dostępny jest w serwisie Hugging Face: https://huggingface.co/models

## 6. Rankingi modeli (leaderboards)

- **Arena.ai** – opiera się na głosowaniu ludzi. https://arena.ai/leaderboard
- **Artificial Analysis** – publikuje własny, ważony Intelligence Index z ujednoliconych testów. https://artificialanalysis.ai/leaderboards/models
- **OpenRouter** – opiera się na realnym wolumenie tokenów według modelu, czyli na tym, co ludzie faktycznie wdrażają. https://openrouter.ai/rankings

## 7. Proces wyboru modelu: kryteria eliminacyjne i punktowane

### 7.1. Kryteria eliminacyjne (Mandatory Criteria / Non-negotiable)

**Definicja.** Kryteria określające minimalne, obowiązkowe wymagania, które model musi spełnić, aby zostać zakwalifikowanym do dalszego porównania. Niespełnienie któregokolwiek z nich powoduje odrzucenie modelu, niezależnie od jego wyników w pozostałych obszarach.

- Mają charakter binarny: spełnia / nie spełnia (Pass / Fail).
- Wynik nie podlega ważeniu ani punktowaniu.
- Weryfikowane są przed oceną punktową.
- Wynik negatywny oznacza eliminację kandydata.

**Przykłady:**

- obsługa wielu języków,
- obsługa wielu typów wejść (tekst, zdjęcia, dźwięk),
- obsługa narzędzi, np. web search,
- licencja: modele zamknięte vs open-weight,
- przetwarzanie danych: globalnie, UE, Chiny,
- itp.

### 7.2. Kryteria punktowane

**Definicja.** Kryteria służące do oceny i porównania modeli, które spełniły wymagania eliminacyjne. Pozwalają określić, który model najlepiej odpowiada potrzebom aplikacji, poprzez przypisanie ocen oraz wag odzwierciedlających znaczenie poszczególnych kryteriów.

- Mają charakter ilościowy (np. skala 1–5).
- Każde kryterium ma przypisaną wagę procentową.
- Wynik końcowy jest obliczany jako suma ważonych ocen.
- Wyższy wynik oznacza lepsze dopasowanie modelu do wymagań aplikacji.

**Przykład: AI Travel Concierge**

- ekstrakcja danych (miasto, data, budżet),
- jakość planowania – czy plan jest możliwy do zrealizowania,
- brak halucynacji,
- przestrzeganie ograniczeń – np. budżet, forma transportu,
- zwracanie rezultatu zgodnie z przyjętą strukturą (JSON, sformatowany tekst),
- czas oczekiwania na odpowiedź (TTFT – Time to First Token, TPOT – Time Per Output Token, End2End Latency),
- koszt kompletnego zadania (input / output),
- …

### 7.3. Pamiętaj

- W organizacji kryteria powinny adresować wymagania różnych interesariuszy.

## 8. Szacowanie kosztu wykonania zadania

Przykład: 1000 tokenów wejściowych i 10 000 tokenów wyjściowych.

> **Wzór:** Koszt = 0.001 × cena wejścia + 0.01 × cena wyjścia (ceny podawane są za 1 mln tokenów).

Narzędzie do liczenia tokenów: howmanytokens.org

## 9. Pułapki przy szacowaniu kosztów modeli LLM

- Promocje (zestawienie poniżej).
- „Najtańszy model” często bywa najdroższy w całości: ponowienia, dłuższe odpowiedzi, kaskady błędów, czas przeglądu.
- Tokeny myślenia podnoszą rachunek niezależnie od długości widocznej odpowiedzi.
- Darmowe poziomy: dane z darmowego Gemini mogą być używane do ulepszania produktów Google; w płatnym nie.
- Marże platform – np. AWS Bedrock w niektórych przypadkach nawet do 10% drożej niż np. API Anthropic.
- Koszty dookoła modelu – web-search tool ok. $10 / 1000 requestów.

**Promocje i zmiany cen:**

| Data | Zdarzenie |
|---|---|
| 30.11.2026 | Koniec ceny promocyjnej Gemini 4 Argon; od 1.12: $4 / $20 |
| 30.11.2026 | Koniec promocyjnej ceny GPT-5.6 Sol |
| 31.12.2026 | Koniec promocji Astra for Law (co najmniej do tej daty) |
| 1.01.2027 | Gemini 3.8 / 3.7 / 3.6 Flash: wejście $0.75 → $1.50 |
| 7.05.2027 | Najwcześniejsze wygaszenie Gemini 3.1 Flash-Lite |
| bieżąco | DeepSeek: ceny szczyt / poza szczytem |

## 10. Sposoby komunikacji z modelami LLM

### 10.1. API

**Jak to działa:** klucz API → żądanie HTTPS (lub SDK) → odpowiedź (opcjonalnie strumieniowana).

| Plusy | Minusy |
|---|---|
| Najkrótsza droga do najnowszych modeli i funkcji. | Osobna umowa, osobne DPA, osobny rachunek i osobne klucze per dostawca. |
| Prosty start (klucz + SDK), płatność za użycie, często darmowe kredyty testowe. | Dane opuszczają własną infrastrukturę (jurysdykcja dostawcy). |
| Pełny zestaw funkcji dostawcy (batch, cache, narzędzia, tryby szybkości). | Ryzyko zmian cen i wygaszania modeli. |
| Brak infrastruktury do utrzymania. | Vendor lock-in na poziomie API i funkcji. |
| | DeepSeek: hostowane API przetwarza dane w Chinach. |

**Organizacja – kiedy:** prototypy i PoC; gdy potrzebne są najnowsze modele i funkcje; gdy dane nie są wrażliwe albo umowa z dostawcą (DPA) jest zawarta; do ewaluacji modeli.

**Hobbysta – kiedy:** praktycznie zawsze na start – najprostsza droga. Dobry początek to darmowy poziom Gemini dla modeli Flash. Ważne: ustawić limity wydatków i trzymać klucze poza repozytorium. Ważne: nie wysyłać danych wrażliwych do hostowanego API DeepSeek.

### 10.2. Platformy chmurowe

Przykłady platform: Azure Foundry, Google Cloud (oraz AWS).

**Fakty:**

- Katalog obejmuje modele OpenAI, Anthropic, DeepSeek, Meta, Mistral i innych.
- Dwa główne tryby wdrożeń: **Serverless API** lub **Managed compute** – własne maszyny wirtualne dla modeli otwartych i własnych, rozliczane za godziny pracy VM.

| Plusy | Minusy |
|---|---|
| Jeden dostawca chmury, jedna faktura i subskrypcja Azure/AWS/Google. | Złożoność: wiele typów wdrożeń, kwot (quota) i regionów. |
| Spójne zarządzanie dostępem i zgodnością w ekosystemie Azure. | Dostępność modeli różni się w zależności od regionu i profilu. |
| Wiele modeli różnych dostawców w jednym miejscu. | Narzut +10% dla gwarantowanej lokalizacji inferencji (regionalne / geograficzne profile). |
| Opcje rezydencji danych (Data Zone, Standard regionalny) i rezerwacji przepustowości (PTU). | Nowe modele i funkcje mogą pojawiać się później niż u dostawcy bezpośrednio. |
| | Koszty „dookoła” modelu (AI Search, storage, sieć, VPN). |
| | Modele Anthropic średnio 10% drożej. |

**Organizacja – kiedy:** firma już na Azure/AWS/GCP i z istniejącymi wymaganiami governance; potrzebne SLA, rezydencja danych i integracja z resztą środowiska; przewidywalne, duże obciążenie (PTU).

**Hobbysta – kiedy:** raczej rzadko (próg wejścia wyższy, wymaga subskrypcji Azure); sensowne do nauki chmury.

### 10.3. Modele lokalne

Narzędzia do uruchamiania modeli lokalnie: Ollama, LM Studio, vLLM, llama.cpp.

- **Ollama** – narzędzie „CLI-first” do pobierania i uruchamiania modeli (opisane poniżej).
- **LM Studio** – aplikacja desktopowa z interfejsem graficznym do pobierania i uruchamiania modeli lokalnych, z możliwością uruchomienia lokalnego serwera API.
- **vLLM** – serwer inferencji modeli LLM nastawiony na wysoką przepustowość, stosowany przy produkcyjnym obsługiwaniu większego ruchu.
- **llama.cpp** – silnik inferencji napisany w C/C++, uruchamiający modele w formacie GGUF na CPU i GPU.

#### 10.3.1. Ollama

**Fakty:**

- Model „CLI-first”: jedno polecenie do pobrania i uruchomienia modelu; lekki serwer HTTP; endpoint zgodny z OpenAI pod `http://localhost:11434/v1`.
- Licencja MIT; obraz Docker; formaty: GGUF, od 2026 r. także silnik MLX dla Apple Silicon.
- Ollama Cloud (beta od stycznia 2026) umożliwia też inferencję w chmurze.

| Plusy | Minusy |
|---|---|
| Prywatność: dane nie opuszczają maszyny (po pobraniu modeli można pracować offline). | Jakość lokalnych modeli jest na ogół niższa niż flagowców chmurowych. |
| Brak kosztu za token po zakupie sprzętu. | Wymaga odpowiedniego sprzętu; duże modele (np. DeepSeek V4.1 Flash) wymagają ponad 100 GB pamięci. |
| Niezależność od cennika i wygaszania modelu przez dostawcę. | Ograniczona współbieżność i skalowalność. |
| Świetne do nauki, prototypów i pracy z danymi poufnymi. | Za bezpieczeństwo i aktualizacje odpowiada użytkownik. |
| Łatwe przełączanie: to samo API co w chmurze. | |

**Organizacja – kiedy:** dane poufne lub regulowane, które nie mogą trafić do zewnętrznego API; prototypy offline, środowiska odizolowane (air-gapped); modele otwarte uruchamiane lokalnie dla zespołów (najlepiej na serwerze z GPU, z kontrolą dostępu). Dla produkcji o większej skali zwykle potrzebny jest wyspecjalizowany serwer inferencji (np. vLLM).

**Hobbysta – kiedy:** idealne na start „za darmo”; nauka, eksperymenty, prywatny asystent, zabawa z modelami. Na laptopie z 16 GB pamięci sensownym punktem startu są modele ok. 20B (np. gpt-oss-20b).

#### 10.3.2. Ollama w praktyce – pobieranie i uruchamianie modeli (uzupełnienie do wykładu)

**Sprawdzenie, czy serwer działa (nasłuchuje na porcie 11434)**

bash:

```bash
curl http://localhost:11434
# odpowiedź: Ollama is running
```

PowerShell:

```powershell
Invoke-RestMethod http://localhost:11434
# odpowiedź: Ollama is running
```

Jeżeli serwer nie działa, można uruchomić go ręcznie (w bash i PowerShell polecenie jest takie samo):

```bash
ollama serve
```

Na Linuksie z usługą systemd (bash):

```bash
systemctl status ollama
sudo systemctl start ollama
```

**Pobieranie i uruchamianie modelu**

Polecenia klienta `ollama` są takie same w bash i w PowerShell. Nazwy i tagi modeli (np. `gpt-oss:20b`) pochodzą z biblioteki modeli: https://ollama.com/library

```bash
# pobranie modelu bez uruchamiania
ollama pull gpt-oss:20b

# uruchomienie czatu interaktywnego (pobiera model, jeśli go nie ma)
ollama run gpt-oss:20b
# w trybie interaktywnym: /bye kończy sesję

# jednorazowe zapytanie
ollama run gpt-oss:20b "Wyjaśnij w jednym zdaniu, czym jest token."
```

**Zarządzanie modelami (bash i PowerShell)**

```bash
ollama ls                   # lista pobranych modeli
ollama ps                   # modele aktualnie załadowane do pamięci
ollama show gpt-oss:20b     # szczegóły modelu
ollama stop gpt-oss:20b     # zwolnienie modelu z pamięci
ollama rm gpt-oss:20b       # usunięcie modelu z dysku
```

### 10.4. Hugging Face – własne i otwarte modele

Główna strona: https://huggingface.co

Trzy produkty inferencyjne:

- Inference Providers – https://huggingface.co/inference/models
- Inference Endpoints – https://endpoints.huggingface.co/
- Spaces – https://huggingface.co/spaces

| Plusy | Minusy |
|---|---|
| Ogromny katalog modeli otwartych i własnych. | Odpowiedzialność za wdrożenie, skalowanie, monitoring i bezpieczeństwo spada na użytkownika. |
| Możliwość fine-tuningu i własnej wersji modelu – OpenAI wygasza taką możliwość. | Dedykowane endpointy płacą za czas pracy GPU, także gdy nie ma ruchu (chyba że skalowanie do zera). |
| Elastyczność: od serverless po dedykowane GPU i self-hosting. | Jakość modeli otwartych bywa niższa niż flagowców zamkniętych. |
| Brak vendor lock-in na poziomie modelu (otwarte wagi). | Opłacalność dedykowanego GPU zależy od wykorzystania. |

**Organizacja – kiedy:** potrzebny fine-tuning lub własny model domenowy; wymagania co do kontroli nad danymi i wagami (self-hosting lub prywatna chmura); stałe, duże obciążenie, gdzie dedykowane GPU jest tańsze niż płatność za token.

**Hobbysta – kiedy:** do nauki – przeglądanie modeli, darmowe eksperymenty, małe modele na CPU lub niewielkim GPU; do projektów osobistych z własnym modelem – należy uważać na ciągłe naliczanie za działający endpoint.

### 10.5. OpenRouter i LiteLLM

**OpenRouter** to agregator / router API do modeli LLM. Jedno konto, jeden klucz API i jedno API zgodne z OpenAI, a za nim setki modeli od wielu dostawców: zamknięte (OpenAI, Anthropic, Google) i otwarte (Llama, DeepSeek, Qwen itd.), hostowane przez różnych providerów.

Główne cechy:

- **Jedno rozliczenie:** doładowuje się kredyty i płaci za wszystko w jednym miejscu.
- **Routing i fallback:** automatyczny wybór providera wg ceny, opóźnień lub dostępności, z przełączeniem na innego, gdy jeden przestanie działać.
- **Porównywanie** cen i wydajności tego samego modelu u różnych providerów.
- **Opłata platformy:** ceny modeli są zwykle przekazywane 1:1, ale OpenRouter pobiera prowizję (m.in. przy zakupie kredytów). Możliwy jest też tryb BYOK (własne klucze providerów).

**LiteLLM** to biblioteka open source (Python SDK) oraz serwer proxy (AI gateway), który hostuje się samodzielnie. Zapewnia jednolite API w stylu OpenAI dla ponad 100 providerów, ale używa się własnych kluczy (OpenAI, Anthropic, Azure, Bedrock, Vertex, modele lokalne itd.) i rozlicza bezpośrednio z każdym z nich.

**Koszt:** LiteLLM nie pobiera prowizji od tokenów, ale płaci się za utrzymanie infrastruktury i czas potrzebny na zarządzanie.

## 11. Ćwiczenie i zadanie domowe

- **Ćwiczenie.** Narzędzie do ćwiczenia: https://msuskadev.github.io/llmops-model-selector
- **Zadanie domowe.** Proszę uzupełnić formularz z kryteriami punktowanymi dla 5 scenariuszy i 3–4 modeli, a następnie wyeksportować wynik do Excela. Formularz: https://msuskadev.github.io/llmops-model-selector

## Pytania sprawdzające

1. Jaka zasada wyboru modelu jest zalecana?
   - A. Zacząć od najlepszego flagowca i obniżać jakość tylko w razie przekroczenia budżetu.
   - B. Zacząć od lekkiego modelu, porównać na własnych danych i zostać przy najlżejszym ustawieniu spełniającym próg jakości.
   - C. Wybrać model z najwyższym miejscem w jednym rankingu.
   - D. Wybrać najtańszy model dostępny w katalogu.
2. Który opis pasuje do kryteriów eliminacyjnych?
   - A. Mają charakter ilościowy i mają przypisane wagi procentowe.
   - B. Są weryfikowane po ocenie punktowej.
   - C. Mają charakter binarny (Pass / Fail), nie podlegają ważeniu i są weryfikowane przed oceną punktową.
   - D. Ich niespełnienie obniża wynik końcowy, ale nie eliminuje modelu.
3. Jak oblicza się wynik końcowy w kryteriach punktowanych?
   - A. Jako najniższą z ocen cząstkowych.
   - B. Jako średnią arytmetyczną bez wag.
   - C. Jako sumę ważonych ocen.
   - D. Jako liczbę spełnionych kryteriów.
4. Ile wynosi koszt jednego zadania (1000 tokenów wejściowych i 10 000 tokenów wyjściowych) dla modelu o cenach $2 / $10 za 1 mln tokenów (wejście / wyjście)?
   - A. $0.012
   - B. $0.102
   - C. $1.02
   - D. $0.0102
5. Która z pułapek przy szacowaniu kosztów polega na tym, że rachunek rośnie niezależnie od długości widocznej odpowiedzi?
   - A. Marże platform.
   - B. Darmowe poziomy.
   - C. Koszty dookoła modelu.
   - D. Tokeny myślenia.
6. Która wada dotyczy korzystania z hostowanego API DeepSeek?
   - A. Brak możliwości płatności za użycie.
   - B. Hostowane API przetwarza dane w Chinach.
   - C. Brak dostępu przez SDK.
   - D. Wymóg posiadania własnego GPU.
7. Jakie są dwa główne tryby wdrożeń modeli na platformach chmurowych?
   - A. Serverless API oraz Managed compute.
   - B. Open-weight oraz open-source.
   - C. Batch oraz streaming.
   - D. Base oraz instruct.
8. Zespół w firmie logistycznej buduje prototyp (PoC) asystenta. Dane nie są wrażliwe, potrzebne są najnowsze modele i funkcje dostawcy (batch, cache, narzędzia), a zespół nie chce utrzymywać żadnej infrastruktury. Który sposób dostępu do modelu jest najlepiej dopasowany?
   - A. API dostawcy modelu.
   - B. Model lokalny w Ollamie na serwerze z GPU.
   - C. Dedykowany endpoint z własnym GPU na Hugging Face.
   - D. Managed compute z własnymi maszynami wirtualnymi.
9. Pasjonat uczy się pracy z modelami na prywatnym laptopie z 16 GB pamięci. Chce eksperymentować za darmo, bez wysyłania danych do zewnętrznych usług i bez kosztu za token. Które rozwiązanie jest najlepszym punktem startu?
   - A. Platforma chmurowa z rezerwacją przepustowości (PTU).
   - B. Hostowane API DeepSeek.
   - C. Dedykowany endpoint na Hugging Face.
   - D. Ollama z modelem o rozmiarze ok. 20B (np. gpt-oss-20b).
10. Które polecenie Ollamy pobiera model na dysk bez uruchamiania czatu?
    - A. `ollama ps`
    - B. `ollama stop`
    - C. `ollama pull`
    - D. `ollama serve`
11. Licealista tworzy hobbystyczną aplikację do nauki słówek z rozmową w języku polskim. Nie ma budżetu, pracuje na starym laptopie z 8 GB RAM, a dane to wyłącznie ćwiczenia bez danych osobowych. Potrzebuje nowoczesnego modelu, który dobrze radzi sobie z polskim. Który sposób dostępu do modelu jest najlepiej dopasowany?
    - A. API z darmowym poziomem (np. Gemini dla modeli Flash).
    - B. Dedykowany endpoint z GPU na Hugging Face.
    - C. Platforma chmurowa z rezerwacją przepustowości (PTU).
    - D. Model ok. 20B uruchamiany lokalnie w Ollamie.
12. Biuro rachunkowe (5 osób) chce automatycznie klasyfikować dokumenty klientów. Umowy z klientami zabraniają przekazywania dokumentów poza firmę, ruch jest niewielki, a w serwerowni stoi serwer z GPU dostępny tylko z sieci wewnętrznej. Który sposób dostępu do modelu jest najlepiej dopasowany?
    - A. Hostowane API dostawcy z podpisaną umową DPA.
    - B. OpenRouter z routingiem do wielu providerów.
    - C. Platforma chmurowa w trybie Serverless API.
    - D. Model otwarty uruchamiany lokalnie (np. w Ollamie) na serwerze z GPU, z kontrolą dostępu.
13. Międzynarodowy ubezpieczyciel od lat korzysta z AWS i ma scentralizowane zarządzanie dostępem. Dane klientów muszą być przetwarzane w UE. Firma planuje asystenta dla 3 000 agentów, z dużym, stałym ruchem w godzinach pracy, a dział zgodności wymaga SLA i jednej faktury. Który sposób dostępu do modelu jest najlepiej dopasowany?
    - A. Ollama uruchamiana na laptopach agentów.
    - B. Platforma chmurowa (np. AWS Bedrock) z rezydencją danych i rezerwacją przepustowości.
    - C. Darmowy poziom API Gemini.
    - D. Hostowane API DeepSeek.
14. Zespół produktowy sklepu internetowego ma pięć dni na wybór modelu do wyszukiwarki. Chce porównać 12 modeli różnych dostawców (zamkniętych i otwartych) na własnych zapytaniach, nie ma czasu na formalności z każdym dostawcą i ma jedną kartę firmową. W produkcji potrzebuje automatycznego przełączania na inny model przy awarii oraz porównywania cen tego samego modelu u różnych providerów. Które rozwiązanie jest najlepiej dopasowane?
    - A. Osobne konto i osobny klucz API u każdego z dostawców.
    - B. Ollama uruchamiana na jednym serwerze.
    - C. OpenRouter.
    - D. Dedykowane endpointy na Hugging Face dla każdego modelu.
15. Wydawnictwo dotrenowało (fine-tuning) otwarty model na własnych tekstach w języku polskim. Model ma działać nieprzerwanie ze stałym, dużym obciążeniem, a wydawnictwo chce mieć pełną kontrolę nad wagami i nie zależeć od dostawcy, który może zakończyć obsługę modelu. Który sposób dostępu do modelu jest najlepiej dopasowany?
    - A. Hugging Face – dedykowany endpoint lub self-hosting własnego modelu.
    - B. Hostowane API zamkniętego modelu dużego dostawcy.
    - C. Darmowy poziom API Gemini.
    - D. OpenRouter z modelami zamkniętymi.

### Klucz odpowiedzi

1. **B** – zasada: zacząć od lekkiego modelu, porównać na własnych danych i zostać przy najlżejszym ustawieniu, które spełnia próg jakości.
2. **C** – kryteria eliminacyjne są binarne (Pass / Fail), nie podlegają ważeniu ani punktowaniu i są weryfikowane przed oceną punktową.
3. **C** – wynik końcowy to suma ważonych ocen.
4. **B** – 0.001 × 2 + 0.01 × 10 = $0.102.
5. **D** – tokeny myślenia podnoszą rachunek niezależnie od długości widocznej odpowiedzi.
6. **B** – hostowane API DeepSeek przetwarza dane w Chinach.
7. **A** – Serverless API oraz Managed compute.
8. **A** – prototypy i PoC, potrzeba najnowszych modeli i funkcji oraz brak infrastruktury do utrzymania wskazują na API dostawcy.
9. **D** – Ollama: dane nie opuszczają maszyny, brak kosztu za token, a na laptopie z 16 GB pamięci sensownym punktem startu są modele ok. 20B (np. gpt-oss-20b).
10. **C** – `ollama pull` pobiera model; `ollama run` pobiera (w razie potrzeby) i uruchamia czat.
11. **A** – brak budżetu i brak danych wrażliwych wskazują na API z darmowym poziomem; stary laptop z 8 GB RAM jest poniżej progu 16 GB wskazanego dla modeli ok. 20B. Należy ustawić limity wydatków i trzymać klucze poza repozytorium.
12. **D** – dokumenty nie mogą opuścić firmy, więc potrzebny jest model otwarty uruchamiany lokalnie na serwerze z GPU, z kontrolą dostępu; obciążenie jest niewielkie.
13. **B** – firma jest już w ekosystemie chmurowym (AWS) i wymaga rezydencji danych w UE, SLA, jednej faktury oraz obsługi przewidywalnego, dużego obciążenia (rezerwacja przepustowości).
14. **C** – OpenRouter: jedno konto, jeden klucz i jedno rozliczenie dla wielu modeli zamkniętych i otwartych, routing i fallback oraz porównywanie cen i wydajności tego samego modelu u różnych providerów.
15. **A** – własny, dotrenowany model otwarty, stałe duże obciążenie (dedykowane GPU bywa tańsze niż płatność za token), kontrola nad wagami i brak zależności od dostawcy wskazują na Hugging Face.

## Powiązania

- Przedmiot: [README](../README.md)
- [OPS07 · cheatsheet wyboru modelu](cheatsheet-wybor-modelu.md) – cheatsheet
- [OPS07 · ocena kandydatów (selektor modeli)](wybor-modelu-2026-11-20.md) – ocena kandydatów
- [OPS07 · wykład 1: LLMOps](../zjazd-01_2026-11-07/konspekt_LLMOps_wyklad1.md) – poprzedni wykład
- [GENAI02 · wykład 3: agenci AI](../../02-ASAI-GENAI02-rag-agenci/zjazd-02_2026-12-06/z_03_Agenci_ai.md) – wybór modelu dla agenta (GENAI02)
- [PM04 · zjazd 1: czy projekt potrzebuje AI](../../04-ASAI-PM04-zarzadzanie-projektami/zjazd-01_2026-11-07/Zjazd_01_Prezentacja.md) – build, buy, API (PM04)
- [Cyber Sentinel × kurs – analiza powiązań](../../09-ASAI-PROJ09-projekt-koncowy/cyber-sentinel-powiazania.md) – mapa kurs ↔ backlog
- Cyber Sentinel [#72 Epic: AI observability and evaluation](https://github.com/lukaszFD/cyber-sentinel/issues/72) – tokeny i koszt per wersja promptu
