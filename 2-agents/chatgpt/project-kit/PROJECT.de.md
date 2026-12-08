# Projekt-Set für ChatGPT: KAIWA in jedem Themenprojekt

Teil des KAIWA-Pakets, Produkt 26.01, Version 0.2.3 (Entwurf), 07.12.2026. Entwurf, in ChatGPT nicht getestet.

Das Plugin KAIWA Suite arbeitet in jedem Chat des Kontos, auch in Projekten. Das Projekt-Set ergänzt, was das Plugin nicht mitbringt: den dauerhaften Stand eines Themas. Jedes Themenprojekt bekommt dieselben Dateien und dieselben Anweisungen, hat aber seinen eigenen Stand, eigene Karten und eigene Chats.

## Vor der ersten Nutzung

1. Installiere das Plugin `KAIWA-SUITE-chatgpt-plugin-de-<Version>.zip` einmal für das Konto (Plugins, hinzufügen, Plugin-Archiv hochladen).
2. Entpacke `KAIWA-SUITE-chatgpt-project-kit-de-<Version>.zip`. Die Dateien liegen nebeneinander, ohne Unterordner.

## Für jedes neue Themenprojekt

1. In ChatGPT: neues Projekt mit dem Namen deines Themas.
2. Füge in den Einstellungen des Projekts (Project settings, Instructions) den gesamten Inhalt der Datei `INSTRUCTIONS.txt` ein.
3. Lade drei Dateien in einem Upload hoch: `registers.xlsx`, `kaiwa-template.docx`, `README.pl.md`.
4. Neuer Chat im Projekt. Wähle KAIWA Suite im Chatfeld (Pluszeichen oder @) und schreibe das Startwort.

## Erste Nachricht in einem Chat

```text
start. Modul: <Analyse, Kontextkarte, Quellen oder Bewusstseinsstrom>. Gültige Kartendatei: <Dateiname oder „neue Karte“>.
```

## Den Stand sichern

ChatGPT ändert keine Projektdateien. Lade nach einem Chat mit Karte, Diktat oder Register die neue Datei herunter und ersetze sie im Projekt von Hand: alte Datei löschen, neue hochladen. Der Stand eines Themas sind seine Projektdateien. Zwei Projekte teilen keinen Stand.

## Zweites Thema

Lege ein zweites Projekt an und wiederhole die vier Schritte mit denselben Dateien. Nichts aus dem ersten Projekt geht in das zweite über, außer dem Plugin, das im Konto liegt.

## Was das Projekt-Set nicht enthält

Die Skripte aus dem Ordner `tools/`: Die Suche `search.py` braucht das Netz, das Python in ChatGPT nicht hat, und `dictation_ledger.py` führt ein Diktatarchiv auf deinem Rechner. Du nutzt sie lokal mit dem vollständigen Paket. Die Prüfung der Karte und der SHA-256-Hash eines Diktats stecken in den Skills des Plugins.

## Liste der Projektdateien

Dieselbe Liste steht in `files.txt` (Pfade im vollständigen Paket). Im ZIP liegen die Dateien nebeneinander:

1. `registers.xlsx`
2. `kaiwa-template.docx`
3. `README.pl.md`

Im ZIP liegt auch `README.md`, die Anleitung zum Weg ohne KI zum Lesen. Du musst sie nicht hochladen.
