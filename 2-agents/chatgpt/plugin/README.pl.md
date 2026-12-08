# KAIWA SUITE: wtyczka ChatGPT

Wtyczka ChatGPT z czterema skillami KAIWA, dostępnymi w każdym czacie konta, bez projektów.

| Skill | Moduł | Procedura |
|---|---|---|
| `artifact-analysis` | analiza | `2-agents/chatgpt/analysis/INSTRUCTIONS.txt` |
| `context-map` | mapa kontekstu | `2-agents/chatgpt/map/INSTRUCTIONS.txt` |
| `research-sources` | źródła | `2-agents/chatgpt/sources/INSTRUCTIONS.txt` |
| `stream-of-consciousness` | strumień świadomości | `2-agents/chatgpt/stream/INSTRUCTIONS.txt` |

## Budowa

`python tools/chatgpt_plugin.py` tworzy `dist/KAIWA-SUITE-chatgpt-plugin.zip`. Pliki w `references/` każdego skilla są niezmienionymi kopiami plików pakietu: instrukcja modułu, pliki z jego `files.txt` i z `extra.txt` skilla. Ten sam stan pakietu daje te same bajty ZIP.

`python tools/chatgpt_plugin.py --check PLIK.zip` porównuje ZIP z pakietem.

## Instalacja

W ChatGPT: Plugins, przycisk dodawania, przesłanie archiwum wtyczki, plik `dist/KAIWA-SUITE-chatgpt-plugin.zip`. W niemieckim interfejsie 24.11.2026: „Hinzufügen”, „Plugin-Archiv hochladen”, inne języki niesprawdzone. Starszą wtyczkę `kaiwa-suite` z wyższym numerem wersji usuń najpierw.

## Stan

Wersja `0.2.3-chatgpt.1`, robocza, nieprzetestowana w ChatGPT. Bez narzędzi MCP i bez skryptów lokalnych.
