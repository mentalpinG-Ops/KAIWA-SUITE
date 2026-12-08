# Projekt „KAIWA: Bewusstseinsstrom“, Felder zum Einfügen (Claude)

Projekt in Claude (Projects, claude.ai, Desktop-App ungeprüft). Entwurf, in Claude nicht getestet. Einrichtung: `2-agents/claude/setup.de.md`.

## Name des Projekts

KAIWA: Bewusstseinsstrom

## Beschreibung (für dich, Claude verlangt sie nicht)

Hält einen Bewusstseinsstrom fest, ohne zu unterbrechen. Du sprichst oder schreibst frei, der Agent hält jeden Gedanken wörtlich fest und stellt keine Fragen. Am Ende speichert er eine Excel-Datei mit den Einträgen und mit einem Register aus SHA-256-Hashes, das später zeigt, ob der Text unverändert ist.

## Anweisungen des Projekts (Set project instructions)

Der gesamte Inhalt der Datei `2-agents/claude/stream/INSTRUCTIONS.txt`.

## Projektdateien (1, Projektwissen „Project knowledge“)

1. `3-templates/tool-disclosure.pl.md`

Dieselbe Liste steht in `files.txt`.

## Erste Nachricht in einem neuen Chat

```text
start
```

## Was du im Chat beifügst

Nichts. Der Agent erzeugt die Datei `dictation-JJJJ-MM-TT-HHMM.xlsx`, die du herunterlädst.
