# Agent “KAIWA: analysis”, fields to paste

Fields in Agent Builder in Microsoft 365 Copilot. Limits according to Microsoft Learn (checked 22 November 2026): name 30 characters, description 1000 characters, instructions 8000 characters. The instructions refer to the triage in `method/prompts/core/artifact-triage.md` (prompt-library, mentalpinG-Ops, CC BY-SA 4.0, see `method/prompts/LICENSE.md`). You attach this file to the conversation.

## Name

KAIWA: analysis

## Icon

`design/logo/kaiwa-icon-192.png` (PNG, 192 × 192 pixels, transparent background)

## Description

Artefact analysis with declared frameworks: first the triage, then the choice of the next step (continue, comment or research problem), then the output language and the cultural context, then the analysis with the attached framework files, and at the end the block “Kontrola kulturowa” (cultural check). Processes in English and gives the result in the chosen language.

## Instructions

The whole content of the file `INSTRUCTIONS.txt` in this folder.

## Knowledge

Add nothing. You attach the files of the folder `method/prompts/` to the conversation. OneDrive or SharePoint files as knowledge need a Copilot licence or paid metered usage.

## Starter prompts

1. Title: Triage. Text: run a triage of the attached artefact
2. Title: Research problem. Text: I want to formulate a research problem
3. Title: List of frameworks. Text: show the frameworks available in the package
