# ASAI-OPS07, zjazd 3 – praca domowa: zarządzanie promptami

- Przedmiot: LLMOps, ewaluacja jakości, monitoring i utrzymanie systemów AI
- Zjazd: 3 (6 grudnia 2026)
- Prowadzący: Mieczysław Suska
- Repozytorium: [07-ASAI-OPS07-llmops-monitoring/zjazd-03_2026-12-06/homework](https://github.com/lukaszFD/ai-architecture/tree/main/07-ASAI-OPS07-llmops-monitoring/zjazd-03_2026-12-06/homework)
- Źródło zadania: `Langfuse _ tutorial krok po kroku _Prompt Management_.md` (tutorial z zajęć) oraz konspekt `Zjazd - Zarządzanie promptami - konspekt.pdf`

## Zadanie

Tutorial: przeniesienie promptów aplikacji do Langfuse, wersjonowanie, etykiety, rollback, fallback i konfiguracja modelu w prompcie.
Zamiast implementacji Langfuse (jak na zjeździe 1) opisuję zarządzanie promptami we własnym projekcie Cyber Sentinel i porównuję je z funkcjami Langfuse.

## Do oddania

| Plik | Zawartość |
|---|---|
| [zarzadzanie-promptami-cyber-sentinel.md](zarzadzanie-promptami-cyber-sentinel.md) | Jak Cyber Sentinel przechowuje, wersjonuje, aktywuje i audytuje prompty, porównanie z Langfuse, znane luki i plan |

## Wnioski i uwagi

- Materiały nie zawierają osobnego polecenia pracy domowej. Za zadanie przyjąłem tutorial Langfuse.
- Cyber Sentinel pokrywa większość funkcji z checklisty tutoriala (wersje, rollback, diff, zmienne, audit trail) własną tabelą w PostgreSQL i UI. Brakuje konfiguracji modelu przy prompcie, etykiety `staging` i testu przed aktywacją.
- Langfuse nie wdrażam: self-hosting v3 wymaga ok. 21 GiB RAM (Raspberry Pi 5 tego nie udźwignie), a chmura odpada ze względu na prywatność danych DNS.
- Konspekt jest tylko w PDF. Wersji `.md` jeszcze nie ma, więc nie linkuję go z notatek.

## Powiązania

- Przedmiot: [README](../../README.md)
