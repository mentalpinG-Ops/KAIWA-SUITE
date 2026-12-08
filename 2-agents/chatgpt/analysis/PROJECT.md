# Project “KAIWA: analysis”, fields to paste (ChatGPT)

Project in ChatGPT (Projects). Draft, untested in ChatGPT. Setup: `2-agents/chatgpt/setup.en.md`.

## Project name

KAIWA: analysis

## Description (for you, ChatGPT does not require it)

Artefact analysis with declared frameworks: first the triage, then the choice of the next step (continue, comment or research problem), then the output language and the cultural context, then the analysis with the attached framework files, and at the end the block “Kontrola kulturowa” (cultural check). Processes in English and gives the result in the chosen language.

## Project instructions (Project settings)

The whole content of the file `2-agents/chatgpt/analysis/INSTRUCTIONS.txt`.

## Project files (10, one upload)

1. `method/prompts/core/artifact-triage.md`
2. `method/prompts/framework-catalog.md`
3. `3-templates/after-triage.pl.md`
4. `3-templates/cultural-check.pl.md`
5. `3-templates/research-problem-card.pl.md`
6. `3-templates/tool-disclosure.pl.md`
7. `2-agents/chatgpt/analysis/SUIT-START-MENU.md` (start menu)
8. `2-agents/chatgpt/analysis/kaiwa-start-menu.png` (menu picture)
9. `method/protocols/interpretive-frame-protocol.md` (for the cultural check)
10. `method/protocols/actant-self-check.md` (for the cultural check)

The same list is in `files.txt`.

## First message in a new chat

Attach the artefact (a file) and write:

```text
start
```

ChatGPT first shows the start menu (picture and text menu) and waits for your choice. Start words in Polish, English and German: `SUIT-START-MENU.md`.

## What you attach in the chat

The artefact and, after the triage, the framework files from `method/prompts/cultural-scientific/`, `method/prompts/social-science/` or `method/prompts/philosophical/` that the triage recommends.
