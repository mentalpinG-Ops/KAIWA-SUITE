# Project “KAIWA: context map”, fields to paste (Claude)

Project in Claude (Projects, claude.ai, desktop app unverified). Draft, untested in Claude. Setup: `2-agents/claude/setup.en.md`.

## Project name

KAIWA: context map

## Description (for you, Claude does not require it)

Keeps a context map: topics from your dictations and notes, their provenance, the connections between them and your goals. Proposes, enters only what you approve, and saves an Excel file with a register of SHA-256 hashes. The map is context, not a set of rules.

## Project instructions (Set project instructions)

The whole content of the file `2-agents/claude/map/INSTRUCTIONS.txt`.

## Project files (3, project knowledge)

1. `1-start/context.pl.md`
2. `3-templates/tool-disclosure.pl.md`
3. `2-agents/claude/map/sprawdz-mape.md` (map check code)

The same list is in `files.txt`.

## First message in a new chat

```text
start. The active map file in this session: <file name or “new map”>. I also attach the dictation files: <names>.
```

## What you attach in the chat

The active map file (`mapa-….xlsx`) and the dictation files (`dictation-….xlsx`) of the current work. After every change you download the new map file.
