# Agent „KAIWA: Analyse“, Felder zum Einfügen

Felder im Agent Builder in Microsoft 365 Copilot. Grenzen nach Microsoft Learn (geprüft 22.11.2026): Name 30 Zeichen, Beschreibung 1000 Zeichen, Anweisungen 8000 Zeichen. Die Anweisungen verweisen auf die Triage in `method/prompts/core/artifact-triage.md` (prompt-library, mentalpinG-Ops, CC BY-SA 4.0, siehe `method/prompts/LICENSE.md`). Diese Datei fügst du dem Gespräch bei.

## Name

KAIWA: Analyse

## Symbol (Icon)

`design/logo/kaiwa-icon-192.png` (PNG, 192 × 192 Pixel, transparenter Hintergrund)

## Beschreibung (Description)

Artefaktanalyse mit erklärten Rahmen: zuerst die Triage, dann die Wahl des nächsten Schritts (weiter, Kommentar oder Forschungsproblem), dann Ausgabesprache und kultureller Kontext, dann die Analyse nach den beigefügten Rahmendateien, am Ende der Block „Kontrola kulturowa“ (kulturelle Prüfung). Verarbeitet auf Englisch und gibt das Ergebnis in der gewählten Sprache aus.

## Anweisungen (Instructions)

Der gesamte Inhalt der Datei `INSTRUCTIONS.txt` in diesem Ordner.

## Wissen (Knowledge)

Füge nichts hinzu. Die Dateien aus dem Ordner `method/prompts/` fügst du dem Gespräch bei. Dateien aus OneDrive oder SharePoint als Wissen brauchen eine Copilot-Lizenz oder kostenpflichtige Abrechnung nach Verbrauch.

## Startvorschläge (Starter prompts)

1. Titel: Triage. Text: mache die Triage des beigefügten Artefakts
2. Titel: Forschungsproblem. Text: ich will ein Forschungsproblem formulieren
3. Titel: Liste der Rahmen. Text: zeige die im Paket verfügbaren Rahmen
