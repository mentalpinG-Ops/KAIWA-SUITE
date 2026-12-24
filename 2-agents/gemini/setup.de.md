# KAIWA: Einrichtungsanleitung (Google Gemini)

<picture><source media="(prefers-color-scheme: dark)" srcset="../../design/logo/kaiwa-logo-hell.svg"><img src="../../design/logo/kaiwa-logo.svg" alt="KAIWA" width="240"></picture>

**Sprachen:** [English](setup.en.md) · [Polski](setup.pl.md) · [Deutsch](setup.de.md)

Produkt 26.01, Version 0.2.3 (Entwurf), 07.12.2026. Nicht veröffentlicht. Herausgeber: Denis Pokropski, B. A. in Philosophie (Universität Wrocław, 2019), Masterstudent, Kolleg für fächerübergreifende Individualstudien (Kolegium Międzydziedzinowych Studiów Indywidualnych, KMSI), Universität Wrocław, Leitfach komunikacja wizerunkowa, zweite Disziplin Kulturwissenschaft, Kontakt: siehe die [Paketseite](https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html). Dieses Paket überträgt die KAIWA-Methode auf Google Gemini (Skills und Gems sind in Gemini gespeicherte feste Anweisungen, die du in einem Chat aufrufst, dazu kommen gewöhnliche Gemini-Chats mit Dateianhängen).

## Paket herunterladen

Für den Gemini-Skill öffne die Paketseite https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html, drücke auf der Karte „Gemini“ den Download-Knopf und lade das ZIP so hoch, wie es ist (Weg 2). Die Paketseite bietet für Gemini nur dieses Skill-ZIP an. Die anderen Wege brauchen die Dateien des Pakets: lade `KAIWA-SUITE-gemini-de-<version>.zip` aus den Releases unter https://github.com/mentalpinG-Ops/KAIWA-SUITE/releases herunter und entpacke es in einen Ordner deiner Wahl. Alle Pfade in dieser Anleitung beginnen in diesem Ordner.

## Was du brauchst

1. Ein Google-Konto mit Zugang zu Google Gemini (privates Konto ab 18 Jahren, Google-AI-Abonnement oder Google-Workspace-Konto der Hochschule oder Arbeit, Kontoarten ungeprüft).
2. Etwa fünf Minuten für die Einrichtung (oder eine Minute im reinen Chat mit einem Anhang).
3. Python 3.8 oder neuer, nur wenn du Dateien auf dem eigenen Rechner prüfen willst. Das ist freiwillig.

## Den Weg wählen (nach Arbeitsweise und Kontoart)

Google Gemini unterstützt vier Wege der Nutzung, passend zu den Einstellungen, die in deinem Konto eingeschaltet sind:

1. **Weg 1, Chat mit Anhang (ohne Einrichtung, in Gemini ungetestet):** Hänge `2-agents/gemini/setup-dialog.md` an einen neuen Gemini-Chat an und schreibe „start“. Der Assistent führt dich durch die Wahl des Moduls und gibt dir Anweisungen zum Einfügen.
2. **Weg 2, Skill oder Gem (dauerhafte Einrichtung):**
   - **Private Konten ab 18 Jahren (Gemini im Web oder als App):** Lade `KAIWA-SUITE-gemini-skill-de-<version>.zip` von der Paketseite herunter. Öffne in der Gemini-Web-App **Skills**, wähle **Erstellen** und **Hochladen**, wähle das ZIP aus und schließe mit **Erstellen** ab. Google nimmt eine Datei `SKILL.md`, einen Ordner oder ein ZIP mit `SKILL.md` im Hauptordner an, bis 100 MB (Google-Hilfeseite zu Skills, gelesen am 25.11.2026). Der Skill enthält die vier Module, 16 Theorierahmen und die Protokolle, keine Skripte. Erprobt (November 2026): Hochladen, Aktivieren und die Analyse mit einem Skill gleicher Struktur sowie der Beginn einer Strom-Sitzung mit einer früheren Fassung. Nicht erprobt: das Ende einer Strom-Sitzung, Kontextkarte, Quellen, der Weg über ein Gem.
   - **Google-Workspace-Konten der Hochschule oder Arbeit (wo Gems aktiv sind):** Öffne **Gems entdecken** (Menüname ungeprüft), wähle **Neuer Gem** (deutscher Name ungeprüft, englisch „New Gem“) und füge Name, Beschreibung und Anweisungen aus dem Ordner des gewählten Moduls ein (`2-agents/gemini/stream/`, `2-agents/gemini/map/`, `2-agents/gemini/analysis/`, `2-agents/gemini/sources/`).
3. **Weg 3, verbundener Google-Drive-Ordner (Workspace-Anbindung):** Wenn in deinem Konto die Google-Workspace-Erweiterung eingeschaltet ist, kannst du `method/protocols/` und `method/prompts/` in Google Drive ablegen (ungeprüft) und im Chat direkt darauf verweisen.
4. **Weg 4, Prüfung auf dem eigenen Rechner ohne KI:** Führe die Skripte in `tools/` aus (`dictation_ledger.py`, `context.py`, `search.py`) oder nutze `4-without-ai/registers.xlsx`.

## Schnelle Einrichtung der vier Module

Jedes Modul hat in `2-agents/gemini/` einen eigenen Unterordner mit zwei Dateien: `SKILL.md` mit den Feldern zur Einrichtung und `INSTRUCTIONS.txt` mit den vollständigen Anweisungen.

Ob Gemini Code ausführt: Gemini hat angegeben, im Chat mit dem Skill keinen Code ausführen zu können (eine Aussage des Modells, nicht unabhängig geprüft). Dann gibt es keine Hashes und keine Excel-Datei. Verlass dich nicht auf die Behauptung, etwas sei gespeichert worden. Das kann je nach Konto, Modell und Einstellung verschieden sein. Dein erster Test zeigt, was dein Konto tut.

| Modul | Ordner | Code-Interpreter nötig | Stand |
|---|---|---|---|
| KAIWA: Bewusstseinsstrom (`strumień świadomości`) | `2-agents/gemini/stream/` | ja, für SHA-256-Hashes und `.xlsx`, aber Gemini hat angegeben, keinen Interpreter zu haben (Aussage des Modells, ungeprüft) | Entwurf, nur der Beginn einer Sitzung erprobt (frühere Fassung), das Ende einer Sitzung nicht erprobt |
| KAIWA: Kontextkarte (`mapa kontekstu`) | `2-agents/gemini/map/` | ja, für die Prüfung `kontekst-1`, den Aufbau der Kartendatei aus `1-start/context.de.md` und `.xlsx`, aber Gemini hat angegeben, keinen Interpreter zu haben (Aussage des Modells, ungeprüft) | Entwurf, in Gemini ungetestet |
| KAIWA: Analyse (`analiza`) | `2-agents/gemini/analysis/` | nein | Entwurf, mit einem Skill gleicher Struktur erprobt |
| KAIWA: Quellen (`źródła`) | `2-agents/gemini/sources/` | wahlweise (für den Export als `.xlsx`) | Entwurf, in Gemini ungetestet |

### Schritte für ein Modul (Skill oder Gem)

1. Öffne Gemini im Browser (`gemini.google.com`).
2. Lege im Bereich **Skills** (private Konten) oder **Gems** (Workspace-Konten) einen neuen Eintrag an.
3. Übernimm Name und Beschreibung aus der Datei `SKILL.md` im gewählten Unterordner. Wenn Gemini ein Icon erlaubt, nimm `design/logo/kaiwa-icon-192.png` (in Gemini nicht geprüft).
4. Füge den ganzen Inhalt von `INSTRUCTIONS.txt` in das Anweisungsfeld ein. Die Anweisungen zum Bewusstseinsstrom (`stream/INSTRUCTIONS.txt`) sind englisch und bleiben so, weil sie Text für das Modell sind (ein Prompt), nicht für Lesende. Sie wurden aus den Copilot-Anweisungen abgeleitet und sind auf dieser Plattform ungetestet. Sie sagen dem Agenten, er solle in der Sprache der nutzenden Person antworten, ihre festen kurzen Antworten sind aber englisch.
5. Unter Wissen (Knowledge) musst du nichts dauerhaft hinzufügen: Dateien aus `method/prompts/`, Diktate und die Karte hängst du direkt an das jeweilige Gespräch an.
6. Speichere die Einrichtung.

## Aufbau des Skill-Pakets

Das Skill-ZIP hat keinen umschließenden Ordner. `SKILL.md` liegt im Hauptordner, daneben die Lizenzdateien, das Icon und die Ordner `analysis/`, `map/`, `method/`, `sources/` und `stream/`.

Google nennt die unterstützten Dateitypen, darunter Bilddateien, und verlangt `SKILL.md` im Hauptordner und insgesamt höchstens 100 MB: [Google-Hilfe zu Skills](https://support.google.com/gemini/answer/17094296?hl=en) (englisch, gelesen am 26.11.2026).

## Erster Test

1. Öffne den eingerichteten Skill oder Gem (oder beginne einen Chat mit angehängtem `2-agents/gemini/setup-dialog.md`) und schreibe „start“.
2. Bei **Bewusstseinsstrom** und **Kontextkarte** verlangen die Anweisungen, dass Gemini eine kurze Python-Prüfung ausführt und „OK“ ausgibt. Wenn Gemini keinen Interpreter hat (das hat es selbst angegeben, eine Aussage des Modells, nicht unabhängig geprüft), muss es sagen, dass dieser Chat keine Hashes berechnet. Es darf nicht „OK“ ausgeben und keinen Hash erfinden.
3. Wenn die Codeausführung in deiner Region oder im Konto deiner Einrichtung abgeschaltet ist, muss Gemini dich warnen, dass dieser Chat keine Hashes berechnet. Es legt dann keine Datei an und darf nicht sagen, dass etwas gespeichert ist (siehe Schritt 4). Es darf nie einen Hash erfinden.
4. Gib zwei Testsätze ein und schreibe „end“. Mit Code prüfe, ob die Themenliste, die herunterladbare `.xlsx`-Datei, die Zeile „Narzędzie“ (Werkzeugangabe) und die Fußzeile mit der Version erscheinen. Ohne Code gibt es keine Datei: der Bewusstseinsstrom liefert eine Markdown-Tabelle mit den wörtlichen Texten und eine Zeile, dass weder Datei noch Hash existieren, die Karte speichert nichts.

## Warnhinweise zur Nutzung und Grenzen der Plattform

1. **Einschränkungen nach Region und Einrichtung:** In manchen Regionen und in verwalteten Google-Workspace-Konten können Skills, das Teilen von Skills, Drive-Erweiterungen oder die Codeausführung aus Datenschutz- oder Verwaltungsgründen abgeschaltet sein (ungeprüft). Nutze dann Weg 1 (Anhang im Chat) oder als Ersatz `4-without-ai/README.de.md`.
2. **Getrennte Speicher:** Anweisungen in der Gemini-Web-App und die Personalisierung in der Seitenleiste von Workspace gleichen sich nicht von selbst ab (ungeprüft).
3. **Dateien von Hand herunterladen:** Dateien aus dem Code-Interpreter in Gemini müssen direkt aus der Chat-Antwort heruntergeladen (ungeprüft) und in deinem Arbeitsordner gespeichert werden (zum Beispiel `KAIWA/`).
4. **Länge der Sitzung:** Beende Sitzungen mit dem Bewusstseinsstrom nach zwanzig Einträgen, damit die wörtliche Aufnahme verlässlich bleibt.
5. **Hashes prüfen nur die Unversehrtheit der Datei:** Lies die erzeugte `.xlsx`-Datei nach jeder Sitzung einmal, um den genauen Wortlaut zu prüfen. Der Hash „sha256“ wird nach der Unicode-Normalisierung (NFC) und dem Zusammenziehen von Leerzeichen und Zeilenumbrüchen berechnet, deshalb bleiben reine Änderungen an Leerzeichen oder Zeilenumbrüchen unentdeckt. Der zweite Hash „sha256_raw“ wird aus den exakten Bytes des Textes berechnet. Von Hand mit dem Text verglichen zeigt er auch solche Änderungen, die Prüfung im Agenten vergleicht nur „sha256“.
6. **Kein Interpreter angegeben, Verhalten des Skills:** Gemini hat angegeben, im Chat mit dem Skill keinen Code ausführen zu können (eine Aussage des Modells, nicht unabhängig geprüft). Dann gibt es keine Hashes und keine Excel-Datei. Die Anweisungen für Bewusstseinsstrom und Karte benennen den Fall ohne Code (eine Tabelle mit den wörtlichen Texten oder kein Speichern, eine Zeile, dass weder Datei noch Hash existieren, nie die Behauptung, etwas sei gespeichert). Verlass dich nicht auf die Behauptung, etwas sei gespeichert worden.

## Prüfen auf dem eigenen Rechner

- Journal in Markdown: `python tools/dictation_ledger.py init <folder>`, `scan <folder>`, `verify <folder>`.
- Kontextkarte: `python tools/context.py sprawdz <Kartendatei>` (braucht `openpyxl`).
- Offene Suche: `python tools/search.py "Begriff" --csv ergebnis.csv`.

## Regeln der Hochschule

Bevor du aufgenommene Texte in Studienarbeiten verwendest, prüfe die Regeln deiner Hochschule und deiner Lehrperson zum Einsatz von KI.

## Rückmeldung

Rückmeldungen sind willkommen: welcher Assistent, was funktioniert hat und was nicht. Schreib an **mentalpingoperator@gmail.com** mit dem Betreff „KAIWA feedback“.

KAIWA SUITE · 26.01 · Version 0.2.3 · Entwurf
