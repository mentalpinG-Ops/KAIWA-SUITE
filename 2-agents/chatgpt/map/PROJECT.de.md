# Projekt „KAIWA: Kontextkarte“, Felder zum Einfügen (ChatGPT)

Projekt in ChatGPT (Projects). Entwurf, in ChatGPT nicht getestet. Einrichtung: `2-agents/chatgpt/setup.de.md`.

## Name des Projekts

KAIWA: Kontextkarte

## Beschreibung (für dich, ChatGPT verlangt sie nicht)

Führt eine Kontextkarte: Themen aus deinen Diktaten und Notizen, ihre Herkunft, die Verbindungen zwischen ihnen und deine Ziele. Schlägt vor, trägt nur ein, was du bestätigst, und speichert eine Excel-Datei mit einem Register aus SHA-256-Hashes. Die Karte ist Kontext, keine Sammlung von Regeln.

## Anweisungen des Projekts (Project settings)

Der gesamte Inhalt der Datei `2-agents/chatgpt/map/INSTRUCTIONS.txt`.

## Projektdateien (3, ein Upload)

1. `1-start/context.pl.md`
2. `3-templates/tool-disclosure.pl.md`
3. `2-agents/chatgpt/map/sprawdz-mape.md` (Code zur Prüfung der Karte)

Dieselbe Liste steht in `files.txt`.

## Erste Nachricht in einem neuen Chat

```text
start. Gültige Kartendatei in dieser Sitzung: <Dateiname oder „neue Karte“>. Ich füge auch die Diktatdateien bei: <Namen>.
```

## Was du im Chat beifügst

Die gültige Kartendatei (`mapa-….xlsx`) und die Diktatdateien (`dictation-….xlsx`) der laufenden Arbeit. Nach jeder Änderung lädst du die neue Kartendatei herunter.
