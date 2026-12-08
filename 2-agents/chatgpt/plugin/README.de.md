# KAIWA SUITE: ChatGPT-Plugin

Ein ChatGPT-Plugin mit den vier KAIWA-Skills, verfügbar in jedem Chat des Kontos, ohne Projekte.

| Skill | Modul | Ablauf |
|---|---|---|
| `artifact-analysis` | Analyse | `2-agents/chatgpt/analysis/INSTRUCTIONS.txt` |
| `context-map` | Kontextkarte | `2-agents/chatgpt/map/INSTRUCTIONS.txt` |
| `research-sources` | Quellen | `2-agents/chatgpt/sources/INSTRUCTIONS.txt` |
| `stream-of-consciousness` | Bewusstseinsstrom | `2-agents/chatgpt/stream/INSTRUCTIONS.txt` |

## Bau

`python tools/chatgpt_plugin.py` erzeugt `dist/KAIWA-SUITE-chatgpt-plugin.zip`. Die Dateien unter `references/` jedes Skills sind unveränderte Kopien von Paketdateien: die Anweisung des Moduls, die Dateien aus seiner `files.txt` und aus der `extra.txt` des Skills. Derselbe Paketstand ergibt dieselben ZIP-Bytes.

`python tools/chatgpt_plugin.py --check DATEI.zip` vergleicht ein ZIP mit dem Paket.

## Installation

In ChatGPT: Plugins, die Schaltfläche zum Hinzufügen, Plugin-Archiv hochladen, Datei `dist/KAIWA-SUITE-chatgpt-plugin.zip`. In der deutschen Oberfläche hießen die Beschriftungen am 24.11.2026 „Hinzufügen“ und „Plugin-Archiv hochladen“, andere Sprachen sind ungeprüft. Entferne zuerst ein älteres Plugin `kaiwa-suite` mit höherer Versionsnummer.

## Stand

Version `0.2.3-chatgpt.1`, Entwurf, in ChatGPT nicht getestet. Ohne MCP-Werkzeuge und ohne lokale Skripte.
