# KAIWA: Einrichtungsanleitung (ChatGPT)

<picture><source media="(prefers-color-scheme: dark)" srcset="../../design/logo/kaiwa-logo-hell.svg"><img src="../../design/logo/kaiwa-logo.svg" alt="KAIWA" width="240"></picture>

**Sprachen:** [English](setup.en.md) · [Polski](setup.pl.md) · [Deutsch](setup.de.md)

Produkt 26.01, Version 0.2.3 (Entwurf), 07.12.2026. Nicht veröffentlicht. Herausgeber: Denis Pokropski, B. A. in Philosophie (Universität Wrocław, 2019), Masterstudent, Kolleg für fächerübergreifende Individualstudien (Kolegium Międzydziedzinowych Studiów Indywidualnych, KMSI), Universität Wrocław, Leitfach komunikacja wizerunkowa, zweite Disziplin Kulturwissenschaft, Kontakt: siehe die [Paketseite](https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html). Das Paket bringt die KAIWA-Methode zu ChatGPT. Jeder der vier Agenten ist ein eigenes Projekt (Projects), ein Ordner in ChatGPT mit eigenen Anweisungen, Dateien und Chats.

Stand: Entwurf. Der Abschnitt „Erprobter Stand“ unten sagt, was in ChatGPT ausprobiert wurde, alles andere ist in ChatGPT ungetestet. Diese Anleitung gilt für ein Konto ChatGPT Go. Eigene GPTs (Custom GPTs) nutzt das Paket nicht.

## Paket herunterladen

Öffne die Paketseite https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html, drücke auf der Karte „ChatGPT“ den Download-Knopf und lass die ZIP-Datei gepackt. Das ist das Plugin (Weg 1), die Paketseite bietet für ChatGPT nur diese Datei an. Die beiden anderen Wege brauchen die Dateien des Pakets: lade `KAIWA-SUITE-chatgpt-de-<version>.zip` aus den Releases unter https://github.com/mentalpinG-Ops/KAIWA-SUITE/releases und entpacke sie in einen Ordner deiner Wahl. Alle Pfade in dieser Anleitung beginnen in diesem Ordner.

## Was du brauchst

1. Ein Konto ChatGPT Go mit Zugang zu Projekten (Projects).
2. Etwa zehn Minuten für die vier Projekte.
3. Python 3.8 oder neuer, nur wenn du Dateien auf dem eigenen Rechner prüfen willst. Das ist freiwillig.

## Drei Wege

1. **Plugin für das ganze Konto.** Das Plugin KAIWA Suite enthält die vier Module als Skills und funktioniert in jedem Chat des Kontos, auch in einem Projekt. ZIP `KAIWA-SUITE-chatgpt-plugin-de-<version>.zip` von der Paketseite, Installation über Plugins, hinzufügen, Plugin-Archiv hochladen. Quellen in `2-agents/chatgpt/plugin/`, gebaut mit `tools/chatgpt_plugin.py`.
2. **Projekt-Set für jedes Themenprojekt.** Was das Plugin nicht tragen kann, kommt in ein Projekt: `2-agents/chatgpt/project-kit/` enthält die Projektanweisungen (`INSTRUCTIONS.txt`), die Register `registers.xlsx`, die Word-Vorlage und die Anleitung ohne KI. Jedes Themenprojekt bekommt dieselben Dateien und hat seinen eigenen Stand. Schritte in `project-kit/PROJECT.md`. ZIP `KAIWA-SUITE-chatgpt-project-kit-de-<version>.zip` aus den Releases.
3. **Vier Projekte (der erste Weg dieser Anleitung).** Ein Projekt je Modul, die Abschnitte unten.

## Erprobter Stand

Erprobt (November 2026, Konto ChatGPT Go): das Installieren des Plugins und dass es mit seinem Icon im Plus-Menü zu finden ist, sowie die Analyse in einer früheren Fassung. In diesen Läufen hielt die Analyse nicht jede Regel ein: das Menübild fehlte, ein Schritt wurde übersprungen, der Kontext wurde nicht wörtlich übernommen, ein Theorierahmen wurde ohne seinen vollen Text angewandt. Die Anweisungen wurden danach berichtigt und nicht erneut ausgeführt.

Nicht erprobt: Bewusstseinsstrom, Kontextkarte, Quellen, das Projekt-Set, die vier Projekte.

Worauf du achten solltest: prüfe jede Datei und jeden Hash, den ChatGPT erzeugt.

## Vier Projekte

| Projekt | Ordner | Projektdateien | Stand |
|---|---|---|---|
| KAIWA: Bewusstseinsstrom | `2-agents/chatgpt/stream/` | 1 | Entwurf, in ChatGPT ungetestet |
| KAIWA: Kontextkarte | `2-agents/chatgpt/map/` | 3 | Entwurf, in ChatGPT ungetestet |
| KAIWA: Analyse | `2-agents/chatgpt/analysis/` | 10 | Entwurf, in ChatGPT ungetestet |
| KAIWA: Quellen | `2-agents/chatgpt/sources/` | 2 | Entwurf, in ChatGPT ungetestet |

Jeder Ordner enthält `PROJECT.md` (Name, Beschreibung, erste Nachricht), `INSTRUCTIONS.txt` (Projektanweisungen) und `files.txt` (Projektdateien).

## Ein Projekt einrichten

1. Lege in ChatGPT ein neues Projekt an und gib ihm den Namen aus `PROJECT.md`.
2. Wähle im Projektmenü (•••) „Project settings“ und füge den ganzen Inhalt von `INSTRUCTIONS.txt` in die Anweisungen ein. Die Anweisungen zum Bewusstseinsstrom (`stream/INSTRUCTIONS.txt`) sind englisch und bleiben so, weil sie Text für das Modell sind (ein Prompt), nicht für Lesende. Sie wurden aus den Copilot-Anweisungen abgeleitet und sind auf dieser Plattform ungetestet. Sie sagen dem Agenten, er solle in der Sprache der nutzenden Person antworten, ihre festen kurzen Antworten sind aber englisch.
3. Füge die in `files.txt` genannten Dateien dem Projekt hinzu. Jede Liste hat höchstens 10 Dateien, ein Hochladen genügt also.
4. Beginne im Projekt einen neuen Chat mit der ersten Nachricht aus `PROJECT.md`.

Länge der Anweisungen: die OpenAI-Hilfe „Projects in ChatGPT“ (geprüft am 22.11.2026) nennt keine Grenze. Berichte von Nutzenden erwähnen etwa 8 000 Zeichen (ungeprüft), Copilot hat diese Grenze. Die Anweisungen in diesem Ordner haben: Bewusstseinsstrom 7 130, Karte 7 481, Analyse 7 483 und Quellen 4 289 Zeichen, höchstens 7 483. Prüfe nach dem Speichern, ob die Anweisungen vollständig sind (in ChatGPT ungeprüft).

## Startmenü (Analyse)

Hänge im Projekt „KAIWA: Analyse“ eine Datei an und schreibe „start“ (auch auf Polnisch oder Englisch, Liste in `analysis/SUIT-START-MENU.md`). ChatGPT sollte zuerst das Bild `kaiwa-start-menu.png` und ein Textmenü zeigen: Triage, Analyse mit Theorierahmen, Forschungsproblem, andere Module. Es sollte die Datei nicht analysieren, bevor du gewählt hast. In ChatGPT ungetestet.

## Erster Test

1. Schreibe im Projekt „Bewusstseinsstrom“ das Wort „start“. Der Agent sollte ein kurzes Stück Python-Code ausführen und „OK“ zeigen. Das „OK“ allein beweist nicht, dass der Code läuft, deshalb prüfe nach der Sitzung die Datei.
2. Gib zwei Testsätze ein und schreibe dann „koniec“ (Ende). Lade die Datei `dictation-YYYY-MM-DD-HHMM.xlsx` herunter und prüfe die Blätter „entries“, „register“ und „tool“.

## Dateien zwischen den Sitzungen

1. Lade die Dateien, die der Agent in einem Chat erzeugt, sofort herunter. Nimm nicht an, dass sie nach dem Ende des Chats verfügbar bleiben (in ChatGPT ungeprüft).
2. Kontextkarte: kläre zu Beginn jeder Sitzung mit dem Agenten, welche Kartendatei in dieser Sitzung gilt, und hänge sie an den Chat an. Lade nach jeder Änderung die neue Datei herunter.
3. Ein Projekt kann frühere Chats als Kontext nutzen. Das ist kein Nachweis der Herkunft. Die Herkunft steht nur in den Spalten der Kartendatei.

## Warnhinweise zur Nutzung

1. Eine per Stimme diktierte Nachricht gilt als dein Originalwortlaut. Die Transkription kann trotzdem von dem abweichen, was du gesagt hast, deshalb lies die Datei nach der Sitzung.
2. Der SHA-256-Hash zeigt, ob der Text in der Datei zum Hash passt. Er zeigt nicht, dass das Modell deine Worte genau abgeschrieben hat. Der Hash „sha256“ wird nach der Unicode-Normalisierung (NFC) und dem Zusammenziehen von Leerzeichen und Zeilenumbrüchen berechnet, deshalb bleiben reine Änderungen an Leerzeichen oder Zeilenumbrüchen unentdeckt. Der zweite Hash „sha256_raw“ wird aus den exakten Bytes des Textes berechnet. Von Hand mit dem Text verglichen zeigt er auch solche Änderungen, die Prüfung im Agenten vergleicht nur „sha256“.
3. Führe die Zeile „Narzędzie“ (Blatt „tool“) für jeden Chat getrennt. Der Modellname stammt aus dem Chat und ist kein unabhängiger Nachweis.
4. Der Block „Kontrola kulturowa“ in der Analyse ist eine Selbstauskunft des Modells, keine unabhängige Prüfung.
5. Die Open-Access-Seiten im Quellen-Agenten sind eine Vorliebe bei der Suche, keine technische Beschränkung.
6. Führe das Skript `tools/search.py` auf dem eigenen Rechner aus, nicht in einem ChatGPT-Chat. Es liegt nur im vollständigen Paket, ein Release ohne Skripte lässt es weg.

## Quellen zur Plattform

Gelesen am 22.11.2026 von einem KI-Assistenten im Hilfeartikel von OpenAI „Projects in ChatGPT“, https://help.openai.com/en/articles/10169521-projects-in-chatgpt:

1. Konten Go und Plus: bis zu 25 Dateien je Projekt. 10 Dateien lassen sich gleichzeitig hochladen.
2. Projektanweisungen werden im Projektmenü (•••), „Project settings“, gesetzt. Sie gelten nur in diesem Projekt.
3. Projekte können ihre Chats und Dateien als Kontext für spätere Antworten nutzen.

Die übrigen Angaben zu ChatGPT stammen aus einem Kompatibilitätsbericht vom 21.11.2026, den ChatGPT über sich selbst geschrieben hat, und sind als ungeprüft gekennzeichnet.

## Regeln der Hochschule

Bevor du aufgenommene Texte in Studienarbeiten verwendest, prüfe die Regeln deiner Hochschule und deiner Lehrperson zum Einsatz von KI.

## Rückmeldung

Rückmeldungen sind willkommen: welcher Assistent, was funktioniert hat und was nicht. Schreib an **mentalpingoperator@gmail.com** mit dem Betreff „KAIWA feedback“.

KAIWA SUITE · 26.01 · Version 0.2.3 · Entwurf
