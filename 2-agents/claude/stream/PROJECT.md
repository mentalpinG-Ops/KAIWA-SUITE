# Project “KAIWA: stream of consciousness”, fields to paste (Claude)

Project in Claude (Projects, claude.ai, desktop app unverified). Draft, untested in Claude. Setup: `2-agents/claude/setup.en.md`.

## Project name

KAIWA: stream of consciousness

## Description (for you, Claude does not require it)

Records a stream of consciousness without interrupting. You speak or type freely, the agent writes down every thought verbatim and asks no questions. At the end it saves an Excel file with the entries and with a register of SHA-256 hashes that shows later whether the text has stayed unchanged.

## Project instructions (Set project instructions)

The whole content of the file `2-agents/claude/stream/INSTRUCTIONS.txt`.

## Project files (1, project knowledge)

1. `3-templates/tool-disclosure.pl.md`

The same list is in `files.txt`.

## First message in a new chat

```text
start
```

## What you attach in the chat

Nothing. The agent creates the file `dictation-YYYY-MM-DD-HHMM.xlsx`, which you download.
