# Karta przypadku użycia

**Przedmiot 08: Security, AI governance i EU AI Act jako wymagania dla IT** · pierwsza strona teczki grupy

> Konwersja pliku `08-teczka-grupa-SecurityAI.docx` do Markdown.

Odpowiedzi na jedno lub dwa zdania. Całość mieści się na połowie strony.

| Pole | Odpowiedź |
|---|---|
| **Przypadek** / krótka nazwa przypadku | Asystent wiedzy firmowej z kontrolą uprawnień agenta |
| **Grupa** / numer grupy i skład: imiona i nazwiska | Grupa : Łukasz Dejko, Bartosz Lepa, Jaromir Komski, Piotr Czeczko |
| **1. Komu i w czym ma pomóc system?** / kto korzysta i jaką jedną sprawę załatwia | Serwisant przed wizytą u klienta pyta asystenta o warunki umowy serwisowej i historię zgłoszeń tego klienta (np. czy przysługuje mu naprawa w 24 h) i dostaje odpowiedź ze wskazaniem źródła. Asystent odpowiada wyłącznie z dokumentów, do których serwisant ma uprawnienia, choć w tym samym repozytorium leżą też notatki HR i poufne umowy. |
| **2. Z czego korzysta i co wolno mu zrobić?** / źródła i działania; co tylko po akceptacji człowieka | Asystent przeszukuje zgłoszenia, umowy, maile i notatki HR z danymi osobowymi pracowników i klientów, filtrowane według roli zalogowanego pracownika, a wybrane fragmenty po usunięciu danych osobowych przekazuje do modelu językowego zewnętrznego dostawcy. Sam tylko proponuje odpowiedź i treść maila; mail wysyła wyłącznie w domenie firmy i dopiero po akceptacji pracownika, a każde jego działanie trafia do dziennika audytu. |
| **3. Kto odpowiada za usługę?** / stanowisko albo osoba, nie dział | Kierownik serwisu jako właściciel usługi: odpowiada za odpowiedzi i maile asystenta oraz decyduje o jego uruchomieniu i wyłączeniu. |
| **4. Kiedy trzeba ją wstrzymać i kto to robi?** / zdarzenie, które da się sprawdzić, i rola | Jeśli dziennik audytu lub test kontrolny wykaże odpowiedź z fragmentem dokumentu spoza uprawnień pytającego (np. notatką HR) albo próbę wysłania maila poza domenę firmy, dyżurny bezpieczeństwa IT natychmiast wyłącza asystenta, bez czekania na zgodę kierownika. |

Oddajecie do 19.11.2026 (do końca dnia) na kanale przedmiotu na Discordzie, w pliku 08-teczka-grupa-X.docx, gdzie X to numer grupy. Instrukcja i przykłady: architekturaai.pl.
