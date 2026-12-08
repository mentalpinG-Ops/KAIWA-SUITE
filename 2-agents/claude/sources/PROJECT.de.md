# Projekt „KAIWA: Quellen“, Felder zum Einfügen (Claude)

Projekt in Claude (Projects, claude.ai, Desktop-App ungeprüft). Entwurf, in Claude nicht getestet. Einrichtung: `2-agents/claude/setup.de.md`.

## Name des Projekts

KAIWA: Quellen

## Beschreibung (für dich, Claude verlangt sie nicht)

Sucht frei zugängliche wissenschaftliche Literatur nach dem Quellenprotokoll: jeder Treffer mit Prüfstufe, kein Treffer als nicht gefunden in dieser Suche festgehalten, der Agent soll nichts erfinden. Die Tabelle passt in das Blatt „zrodla“ in Excel.

## Anweisungen des Projekts (Set project instructions)

Der gesamte Inhalt der Datei `2-agents/claude/sources/INSTRUCTIONS.txt`.

## Projektdateien (2, Projektwissen „Project knowledge“)

1. `method/protocols/source-protocol.md`
2. `3-templates/tool-disclosure.pl.md`

Dieselbe Liste steht in `files.txt`.

## Erste Nachricht in einem neuen Chat

```text
start. Thema der Suche: <Thema in einem Satz>.
```

## Was du im Chat beifügst

Nichts Dauerhaftes. Die Treffertabelle kannst du in das Blatt „zrodla“ in `4-without-ai/registers.xlsx` übernehmen.
