# Projekt „KAIWA: Analyse“, Felder zum Einfügen (ChatGPT)

Projekt in ChatGPT (Projects). Entwurf, in ChatGPT nicht getestet. Einrichtung: `2-agents/chatgpt/setup.de.md`.

## Name des Projekts

KAIWA: Analyse

## Beschreibung (für dich, ChatGPT verlangt sie nicht)

Artefaktanalyse mit erklärten Rahmen: zuerst die Triage, dann die Wahl des nächsten Schritts (weiter, Kommentar oder Forschungsproblem), dann Ausgabesprache und kultureller Kontext, dann die Analyse nach den beigefügten Rahmendateien, am Ende der Block „Kontrola kulturowa“ (kulturelle Prüfung). Verarbeitet auf Englisch und gibt das Ergebnis in der gewählten Sprache aus.

## Anweisungen des Projekts (Project settings)

Der gesamte Inhalt der Datei `2-agents/chatgpt/analysis/INSTRUCTIONS.txt`.

## Projektdateien (10, ein Upload)

1. `method/prompts/core/artifact-triage.md`
2. `method/prompts/framework-catalog.md`
3. `3-templates/after-triage.pl.md`
4. `3-templates/cultural-check.pl.md`
5. `3-templates/research-problem-card.pl.md`
6. `3-templates/tool-disclosure.pl.md`
7. `2-agents/chatgpt/analysis/SUIT-START-MENU.md` (Startmenü)
8. `2-agents/chatgpt/analysis/kaiwa-start-menu.png` (Bild des Menüs)
9. `method/protocols/interpretive-frame-protocol.md` (für die kulturelle Prüfung)
10. `method/protocols/actant-self-check.md` (für die kulturelle Prüfung)

Dieselbe Liste steht in `files.txt`.

## Erste Nachricht in einem neuen Chat

Füge das Artefakt (eine Datei) bei und schreibe:

```text
start
```

ChatGPT zeigt zuerst das Startmenü (Bild und Textmenü) und wartet auf deine Wahl. Startwörter auf Polnisch, Englisch und Deutsch: `SUIT-START-MENU.md`.

## Was du im Chat beifügst

Das Artefakt und nach der Triage die Rahmendateien aus `method/prompts/cultural-scientific/`, `method/prompts/social-science/` oder `method/prompts/philosophical/`, die die Triage empfiehlt.
