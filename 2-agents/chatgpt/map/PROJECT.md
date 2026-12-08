# Project “KAIWA: context map”, fields to paste (ChatGPT)

Project in ChatGPT (Projects). Draft, untested in ChatGPT. Setup: `2-agents/chatgpt/setup.en.md`.

## Project name

KAIWA: context map

## Description (for you, ChatGPT does not require it)

Keeps a context map: topics from your dictations and notes, their provenance, the connections between them and your goals. Proposes, enters only what you approve, and saves an Excel file with a register of SHA-256 hashes. The map is context, not a set of rules.

## Project instructions (Project settings)

The whole content of the file `2-agents/chatgpt/map/INSTRUCTIONS.txt`.

## Project files (3, one upload)

1. `1-start/context.pl.md`
2. `3-templates/tool-disclosure.pl.md`
3. `2-agents/chatgpt/map/sprawdz-mape.md` (map check code)

The same list is in `files.txt`.

## First message in a new chat

```text
start. The active map file in this session: <file name or “new map”>. I also attach the dictation files: <names>.
```

## What you attach in the chat

The active map file (`mapa-….xlsx`) and the dictation files (`dictation-….xlsx`) of the current work. After every change you download the new map file.
