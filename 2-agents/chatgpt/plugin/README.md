# KAIWA SUITE: ChatGPT plugin

A ChatGPT plugin with the four KAIWA skills, available in every chat of the account, without projects.

| Skill | Module | Procedure |
|---|---|---|
| `artifact-analysis` | analysis | `2-agents/chatgpt/analysis/INSTRUCTIONS.txt` |
| `context-map` | context map | `2-agents/chatgpt/map/INSTRUCTIONS.txt` |
| `research-sources` | sources | `2-agents/chatgpt/sources/INSTRUCTIONS.txt` |
| `stream-of-consciousness` | stream of consciousness | `2-agents/chatgpt/stream/INSTRUCTIONS.txt` |

## Build

`python tools/chatgpt_plugin.py` creates `dist/KAIWA-SUITE-chatgpt-plugin.zip`. The files under each skill's `references/` are unchanged copies of package files: the instructions of the module, the files of its `files.txt` and of the skill's `extra.txt`. The same package state gives the same ZIP bytes.

`python tools/chatgpt_plugin.py --check FILE.zip` compares a ZIP with the package.

## Installation

In ChatGPT: Plugins, the add button, upload a plugin archive, file `dist/KAIWA-SUITE-chatgpt-plugin.zip`. In the German interface on 24 November 2026 the labels were “Hinzufügen” and “Plugin-Archiv hochladen”, other languages are unverified. Remove an older `kaiwa-suite` plugin with a higher version number first.

## Status

Version `0.2.3-chatgpt.1`, draft, untested in ChatGPT. No MCP tools and no local scripts.
