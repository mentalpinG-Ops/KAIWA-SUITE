# Agent „KAIWA: Kontextkarte“, Felder zum Einfügen

Felder im Agent Builder in Microsoft 365 Copilot. Grenzen nach Microsoft Learn (geprüft 22.11.2026): Name 30 Zeichen, Beschreibung 1000 Zeichen, Anweisungen 8000 Zeichen. Beschreibung der Methode: `1-start/context.de.md`.

## Name

KAIWA: Kontextkarte

## Symbol (Icon)

`design/logo/kaiwa-icon-192.png` (PNG, 192 × 192 Pixel, transparenter Hintergrund)

## Beschreibung (Description)

Führt eine Kontextkarte: Themen aus deinen Diktaten und Notizen, ihre Herkunft, die Verbindungen zwischen ihnen und deine Ziele. Schlägt vor, trägt nur ein, was du bestätigst, und speichert eine Excel-Datei mit einem Register aus SHA-256-Hashes. Die Karte ist Kontext, keine Sammlung von Regeln.

## Anweisungen (Instructions)

Der gesamte Inhalt der Datei `INSTRUCTIONS.txt` in diesem Ordner.

## Wissen (Knowledge)

Füge nichts hinzu. Die Diktatdateien und die Karte fügst du dem Gespräch bei, für den Befehl `sprawdź mapę` auch die Datei `sprawdz-mape.md` aus diesem Ordner. Dateien aus OneDrive oder SharePoint als Wissen brauchen eine Copilot-Lizenz oder kostenpflichtige Abrechnung nach Verbrauch.

## Startvorschläge (Starter prompts)

1. Titel: Start. Text: start
2. Titel: Diktate hinzufügen. Text: füge die beigefügten Diktate zur Karte hinzu
3. Titel: Meine Ziele. Text: ich will meine Ziele festhalten
4. Titel: Wie weiter. Text: was als Nächstes
5. Titel: Karte prüfen. Text: `sprawdź mapę`
