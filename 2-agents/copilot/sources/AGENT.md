# Agent “KAIWA: sources”, fields to paste

Fields in Agent Builder in Microsoft 365 Copilot. Limits according to Microsoft Learn (checked 22 November 2026): name 30 characters, description 1000 characters, instructions 8000 characters, up to four websites as knowledge (no parameters in the address, at most two levels of path). This part has not been tested in Copilot yet.

## Name

KAIWA: sources

## Icon

`design/logo/kaiwa-icon-192.png` (PNG, 192 × 192 pixels, transparent background)

## Description

Searches for open access scholarly literature by the source protocol: every hit with a verification level, no hits recorded as none in that search, the agent is to invent nothing. The table fits the sheet “zrodla” in Excel.

## Instructions

The whole content of the file `INSTRUCTIONS.txt` in this folder.

## Knowledge

Websites (a proposal, to be tested):

1. https://doaj.org
2. https://bibliotekanauki.pl
3. https://core.ac.uk
4. https://zenodo.org

Searching through these sites uses the Bing index, not their own catalogues, so it can miss content that is loaded dynamically (an inference, unverified). A university administrator can switch off web search, and the agent then gets no error message. That is why the instructions have fallback ways.

## Starter prompts

1. Title: Search. Text: I am looking for literature on a topic
2. Title: From the card. Text: search for the attached research problem card
3. Title: To Excel. Text: save the table as an Excel file
