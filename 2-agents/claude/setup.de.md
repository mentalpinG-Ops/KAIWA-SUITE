# KAIWA: Einrichtungsanleitung (Claude)

<img src="../../design/logo/kaiwa-logo.svg" alt="KAIWA" width="96">

**Sprachen:** [English](setup.en.md) · [Polski](setup.pl.md) · [Deutsch](setup.de.md)

Produkt 26.01, Version 0.2.3 (Entwurf), 07.12.2026. Nicht veröffentlicht. Herausgeber: Denis Pokropski, B. A. in Philosophie (Universität Wrocław, 2019), Masterstudent, Kolleg für fächerübergreifende Individualstudien (Kolegium Międzydziedzinowych Studiów Indywidualnych, KMSI), Universität Wrocław.

Stand: Entwurf, in Claude ungetestet. Diese Anleitung beschreibt zwei Wege: Projekte in claude.ai (im Browser, die Desktop-App von Claude ist ungetestet) und Skills in Claude Code. Die Anweisungen wurden aus dem ChatGPT-Weg dieses Pakets abgeleitet.

## Paket herunterladen

Öffne die Paketseite https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html, wähle den Anbieter „Claude“ und drücke den Download-Knopf. Entpacke die ZIP-Datei in einen Ordner deiner Wahl. Alle Pfade in dieser Anleitung beginnen in diesem Ordner.

Welcher Weg zu dir passt: Weg A braucht nur einen Browser und passt für die meisten. Weg B ist für Menschen, die schon Claude Code benutzen, ein Programm, das Claude in einem Terminal auf dem eigenen Rechner laufen lässt.

## Was du brauchst

1. Weg A, claude.ai: ein Claude-Konto. Projekte gibt es in allen Tarifen, ein kostenloses Konto kann bis zu fünf Projekte anlegen. Die Einstellung „Code execution and file creation“ (im neueren Aufbau der Einstellungen „Create and edit files“) muss eingeschaltet sein (Settings, Capabilities), sonst können die Excel-Dateien nicht erzeugt werden.
2. Weg B, Claude Code: Claude Code auf deinem Rechner, Python 3.8 oder neuer und das Python-Paket openpyxl (`pip install openpyxl`).
3. Etwa zehn Minuten für die vier Module.

## Vier Module

| Modul | Weg A: Projektordner | Weg B: Skill | Projektdateien | Stand |
|---|---|---|---|---|
| KAIWA: Bewusstseinsstrom | `2-agents/claude/stream/` | `2-agents/claude/code/kaiwa-stream/` | 1 | Entwurf, in Claude ungetestet |
| KAIWA: Kontextkarte | `2-agents/claude/map/` | `2-agents/claude/code/kaiwa-map/` | 3 | Entwurf, in Claude ungetestet |
| KAIWA: Analyse | `2-agents/claude/analysis/` | `2-agents/claude/code/kaiwa-analysis/` | 8 | Entwurf, in Claude ungetestet |
| KAIWA: Quellen | `2-agents/claude/sources/` | `2-agents/claude/code/kaiwa-sources/` | 2 | Entwurf, in Claude ungetestet |

Jeder Projektordner enthält `PROJECT.md` (Name, Beschreibung, erste Nachricht), `INSTRUCTIONS.txt` (Projektanweisungen) und `files.txt` (Projektdateien). Jeder Skill-Ordner enthält eine Datei `SKILL.md` mit denselben Anweisungen und einem kurzen Vorspann für Claude Code. Ein Skill ist ein Ordner mit Anweisungen, die Claude Code lädt, wenn du ihn aufrufst. Das Projektwissen eines Projekts in claude.ai ist die Menge der Dateien, die Claude in jedem Chat dieses Projekts liest.

## Weg A: ein Projekt in claude.ai einrichten

1. Lege in claude.ai ein neues Projekt an und gib ihm den Namen aus `PROJECT.md`. Die Desktop-App sollte dieselben Projekte anbieten, das ist ungeprüft.
2. Wähle „Set project instructions“ (der Name des Knopfs in der Oberfläche ist ungeprüft) und füge den ganzen Inhalt von `INSTRUCTIONS.txt` ein. Die Anweisungen zum Bewusstseinsstrom (`stream/INSTRUCTIONS.txt`) sind englisch und bleiben so, weil sie Text für das Modell sind (ein Prompt), nicht für Lesende.
3. Füge die in `files.txt` genannten Dateien dem Projektwissen hinzu („+“ im Wissensbereich des Projekts, Name ungeprüft).
4. Beginne im Projekt einen neuen Chat mit der ersten Nachricht aus `PROJECT.md`.

Auf den geprüften Hilfeseiten haben wir keine Längengrenze für Projektanweisungen gefunden. Die Anweisungen in diesem Ordner bleiben innerhalb von 8 000 Zeichen, der Grenze von Copilot.

## Weg B: die Skills in Claude Code installieren

1. Öffne ein Terminal im Ordner des KAIWA-Pakets (der Ordner mit `README.md`).
2. Kopiere die vier Ordner aus `2-agents/claude/code/` in den Ordner `.claude/skills/` im Paketordner, sodass zum Beispiel `.claude/skills/kaiwa-stream/SKILL.md` vorhanden ist. Ein Ordner, dessen Name mit einem Punkt beginnt, kann in deinem Dateimanager verborgen sein. Unter Windows (PowerShell): `New-Item -ItemType Directory -Force .claude/skills; Copy-Item -Recurse 2-agents/claude/code/* .claude/skills/`. Unter macOS und Linux: `mkdir -p .claude/skills && cp -r 2-agents/claude/code/* .claude/skills/`.
3. Starte Claude Code im Paketordner und schreibe zum Beispiel `/kaiwa-stream` oder „start“ mit einem kurzen Hinweis, welches Modul du willst.

Die Skills lesen die Projektdateien aus dem Paketordner und speichern die Excel-Dateien im aktuellen Ordner. Sie installieren nichts. Wenn openpyxl fehlt, sagt der Skill das.

Die Skills sind für Claude Code geschrieben. In claude.ai nutze die Projekte von Weg A.

## Erster Test

1. Schreibe im Modul „Bewusstseinsstrom“ das Wort „start“. Claude sollte ein kurzes Stück Python-Code ausführen und „OK“ zeigen. Das „OK“ allein beweist nicht, dass der Code läuft, deshalb prüfe nach der Sitzung die Datei.
2. Gib zwei Testsätze ein und schreibe dann „koniec“ (Ende). Prüfe die Datei `dictation-YYYY-MM-DD-HHMM.xlsx` und ihre Blätter „entries“, „register“ und „tool“.

## Dateien zwischen den Sitzungen

1. Weg A: lade die Dateien, die Claude in einem Chat erzeugt, sofort herunter. Nimm nicht an, dass sie nach dem Ende des Chats verfügbar bleiben (in Claude ungeprüft).
2. Kontextkarte: kläre zu Beginn jeder Sitzung mit Claude, welche Kartendatei in dieser Sitzung gilt. Hänge sie in claude.ai an den Chat an, nenne in Claude Code ihren Pfad. Bewahre nach jeder Änderung die neue Datei auf.
3. Was Claude sich aus früheren Chats merkt, ist kein Nachweis der Herkunft. Die Herkunft steht nur in den Spalten der Kartendatei.

## Warnhinweise zur Nutzung

1. Eine per Stimme diktierte Nachricht gilt als dein Originalwortlaut. Die Transkription kann trotzdem von dem abweichen, was du gesagt hast, deshalb lies die Datei nach der Sitzung.
2. Der SHA-256-Hash zeigt, ob der Text in der Datei zum Hash passt. Er zeigt nicht, dass das Modell deine Worte genau abgeschrieben hat. Der Hash „sha256“ wird nach der Unicode-Normalisierung (NFC) und dem Zusammenziehen von Leerzeichen und Zeilenumbrüchen berechnet. Der zweite Hash „sha256_raw“ wird aus den exakten Bytes des Textes berechnet. Von Hand mit dem Text verglichen zeigt er auch Änderungen an Leerzeichen, die Prüfung im Agenten vergleicht nur „sha256“. Beide Hashes schützen den Text so, wie das Modell ihn übernommen hat, nicht das, was du gesagt hast.
3. Führe die Zeile „tool“ (Blatt „tool“, Zeile „Narzędzie“) für jeden Chat oder jede Sitzung getrennt. Der Modellname stammt aus dem Chat und ist kein unabhängiger Nachweis.
4. Der Block „Kontrola kulturowa“ (Kulturcheck) in der Analyse ist eine Selbstauskunft des Modells, keine unabhängige Prüfung.
5. Die Open-Access-Seiten im Quellen-Modul sind eine Vorliebe bei der Suche, keine technische Beschränkung. Die Websuche in claude.ai hängt vom Konto und seinen Einstellungen ab (für dieses Paket ungeprüft).
6. Führe das Skript `tools/search.py` auf dem eigenen Rechner aus. Es liegt nur im vollständigen Paket, ein Release ohne Skripte lässt es weg.

## Quellen zur Plattform

Gelesen am 22.11.2026 von einem KI-Assistenten (der Autor hat sie nicht gesondert geprüft):

1. „What are projects?“, https://support.claude.com/en/articles/9517075-what-are-projects: Projekte in allen Tarifen, kostenlose Konten bis zu fünf Projekte.
2. „How can I create and manage projects?“, https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects: Projektanweisungen und Projektwissen.
3. „Create and edit files with Claude“, https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude: Codeausführung und Erzeugen von Dateien, im Web und am Desktop, Settings, Capabilities.
4. Dokumentation zu Claude Code, https://code.claude.com/docs/en/skills: Skills in `.claude/skills/<name>/SKILL.md` und `~/.claude/skills/`.

Die Hilfeseiten beschreiben die Desktop-App nur für die Codeausführung und das Erzeugen von Dateien. Dass Projekte dort genauso funktionieren, ist ungeprüft.

## Regeln der Hochschule

Bevor du aufgenommene Texte in Studienarbeiten verwendest, prüfe die Regeln deiner Hochschule und deiner Lehrperson zum Einsatz von KI.

## Rückmeldung

Rückmeldungen sind willkommen: welcher Assistent, was funktioniert hat und was nicht. Schreib an **mentalpingoperator@gmail.com** mit dem Betreff „KAIWA feedback“.

KAIWA SUITE · 26.01 · Version 0.2.3 · Entwurf
