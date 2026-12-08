# Projekt „KAIWA: Analyse“, Felder zum Einfügen (Claude)

Projekt in Claude (Projects, claude.ai, Desktop-App ungeprüft). Entwurf, in Claude nicht getestet. Einrichtung: `2-agents/claude/setup.de.md`.

## Name des Projekts

KAIWA: Analyse

## Beschreibung (für dich, Claude verlangt sie nicht)

Artefaktanalyse mit erklärten Rahmen: zuerst die Triage, dann die Wahl des nächsten Schritts (weiter, Kommentar oder Forschungsproblem), dann Ausgabesprache und kultureller Kontext, dann die Analyse nach den beigefügten Rahmendateien, am Ende der Block „Kontrola kulturowa“ (kulturelle Prüfung). Verarbeitet auf Englisch und gibt das Ergebnis in der gewählten Sprache aus.

## Anweisungen des Projekts (Set project instructions)

Der gesamte Inhalt der Datei `2-agents/claude/analysis/INSTRUCTIONS.txt`.

## Projektdateien (8, Projektwissen „Project knowledge“)

1. `method/prompts/core/artifact-triage.md`
2. `method/prompts/framework-catalog.md`
3. `3-templates/after-triage.pl.md`
4. `3-templates/cultural-check.pl.md`
5. `3-templates/research-problem-card.pl.md`
6. `3-templates/tool-disclosure.pl.md`
7. `method/protocols/interpretive-frame-protocol.md` (für die kulturelle Prüfung)
8. `method/protocols/actant-self-check.md` (für die kulturelle Prüfung)

Dieselbe Liste steht in `files.txt`.

## Erste Nachricht in einem neuen Chat

```text
start. Ich füge das Artefakt bei: <Datei oder Text>.
```

## Was du im Chat beifügst

Das Artefakt und nach der Triage die Rahmendateien aus `method/prompts/cultural-scientific/`, `method/prompts/social-science/` oder `method/prompts/philosophical/`, die die Triage empfiehlt.
