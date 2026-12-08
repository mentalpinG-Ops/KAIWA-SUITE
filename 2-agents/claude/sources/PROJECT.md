# Project “KAIWA: sources”, fields to paste (Claude)

Project in Claude (Projects, claude.ai, desktop app unverified). Draft, untested in Claude. Setup: `2-agents/claude/setup.en.md`.

## Project name

KAIWA: sources

## Description (for you, Claude does not require it)

Searches for open access scholarly literature by the source protocol: every hit with a verification level, no hits recorded as none in that search, the agent is to invent nothing. The table fits the sheet “zrodla” in Excel.

## Project instructions (Set project instructions)

The whole content of the file `2-agents/claude/sources/INSTRUCTIONS.txt`.

## Project files (2, project knowledge)

1. `method/protocols/source-protocol.md`
2. `3-templates/tool-disclosure.pl.md`

The same list is in `files.txt`.

## First message in a new chat

```text
start. Topic of the search: <topic in one sentence>.
```

## What you attach in the chat

Nothing permanent. You can move the table of hits into the sheet “zrodla” in `4-without-ai/registers.xlsx`.
