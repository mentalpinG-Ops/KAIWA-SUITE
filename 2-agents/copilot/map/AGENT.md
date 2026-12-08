# Agent “KAIWA: context map”, fields to paste

Fields in Agent Builder in Microsoft 365 Copilot. Limits according to Microsoft Learn (checked 22 November 2026): name 30 characters, description 1000 characters, instructions 8000 characters. Description of the method: `1-start/context.en.md`.

## Name

KAIWA: context map

## Icon

`design/logo/kaiwa-icon-192.png` (PNG, 192 × 192 pixels, transparent background)

## Description

Keeps a context map: topics from your dictations and notes, their provenance, the connections between them and your goals. Proposes, enters only what you approve, and saves an Excel file with a register of SHA-256 hashes. The map is context, not a set of rules.

## Instructions

The whole content of the file `INSTRUCTIONS.txt` in this folder.

## Knowledge

Add nothing. You attach the dictation files and the map to the conversation, for the command `sprawdź mapę` also the file `sprawdz-mape.md` from this folder. OneDrive or SharePoint files as knowledge need a Copilot licence or paid metered usage.

## Starter prompts

1. Title: Start. Text: start
2. Title: Add dictations. Text: add the attached dictations to the map
3. Title: My goals. Text: I want to record my goals
4. Title: What next. Text: what next
5. Title: Check map. Text: `sprawdź mapę`
