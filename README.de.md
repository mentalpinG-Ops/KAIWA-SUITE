# KAIWA

<picture><source media="(prefers-color-scheme: dark)" srcset="design/logo/kaiwa-logo-hell.svg"><img src="design/logo/kaiwa-logo.svg" alt="KAIWA" width="240"></picture>

**Sprachen:** [English](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/README.md) · [Polski](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/README.pl.md) · Deutsch

**Paketseite:** [https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html](https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html)

**Erstkontakt:** [https://mentalping-ops.github.io/KAIWA-SUITE/1-start/first-contact.de.html](https://mentalping-ops.github.io/KAIWA-SUITE/1-start/first-contact.de.html)

**Download:** Ab Version 0.2.3 gibt es jedes ZIP auf Englisch, Polnisch und Deutsch: `KAIWA-SUITE-<paket>-<en|pl|de>-<version>.zip`. Je Anbieter bietet die [Paketseite](https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html) ein Paket an: `copilot`, `gemini-skill`, `chatgpt-plugin`, `claude`, und `any` für die Arbeit ohne KI. Die anderen Pakete liegen nur in den [Releases](https://github.com/mentalpinG-Ops/KAIWA-SUITE/releases). Schritte je Assistent: `get/copilot.de.html`, `get/gemini.de.html`, `get/chatgpt.de.html`, `get/claude.de.html` auf der Paketseite.

Kit for Academic Inquiry With AI. Auf Japanisch heißt *kaiwa* Gespräch.

Produkt 26.01, Version 0.2.3 (Entwurf), noch nicht veröffentlicht. Der zuletzt veröffentlichte Entwurf ist Version 0.2.2 (GitHub-Release v0.2.2, 25.11.2026).
Herausgeber: Denis Pokropski, BA in Philosophie (Universität Wrocław, 2019), Masterstudent am Kolleg für interdisziplinäre Individualstudien (KMSI) der Universität Wrocław, Leitfach komunikacja wizerunkowa, zweite Disziplin Kulturwissenschaft. Kontakt: 285421@student.uwr.edu.pl.

Ein Paket zum Erproben einer Methode für die Arbeit mit KI in den Geistes- und Sozialwissenschaften: Laut gesprochene Gedanken werden wörtlich mit einem SHA-256-Hash festgehalten (der Hash beweist nicht, dass richtig abgeschrieben wurde, siehe Einrichtung), die Themen aus den Diktaten bilden eine Kontextkarte, Artefakte werden nach einer Triage (einer ersten Einordnung, was das Artefakt ist und welche Rahmen dazu passen) mit deklarierten Rahmen (vorab beschriebenen Analyseweisen) untersucht, und Literatur wird im Open Access gesucht, mit einer Prüfstufe für jeden Treffer.

## Copilot-Agenten

| Ordner | Agent |
|---|---|
| `2-agents/copilot/stream/` | KAIWA: Bewusstseinsstrom |
| `2-agents/copilot/map/` | KAIWA: Kontextkarte |
| `2-agents/copilot/analysis/` | KAIWA: Analyse (Triage, nächster Schritt, Ausgabesprache und kultureller Kontext, Rahmen, Block zur Kulturprüfung) |
| `2-agents/copilot/sources/` | KAIWA: Quellen (Open Access) |

Einrichtung: `1-start/setup.de.md` beschreibt alle vier Agenten.

**Teststand (Entwurf).** Ausprobiert (Oktober und November 2026, Universitätskonto): das Anlegen eines Agenten und ein erster Test des Stream-Agenten ohne Protokoll. Nicht ausprobiert: Kontextkarte, Analyse und Quellen in dieser Form. Beachte: Für eine Kontextkarte ist nur die Prüfung auf dem eigenen Rechner verlässlich, und Excel-Dateien tragen den Namen der Person, der das Konto gehört.

## Gemini-Module

| Ordner | Modul |
|---|---|
| `2-agents/gemini/` | Dieselben vier Module für Google Gemini, mit `2-agents/gemini/setup.de.md`, `setup-dialog.md` und `SKILL.md` |

**Teststand (Entwurf).** Ausprobiert (November 2026): Hochladen, Aktivierung und die Analyse mit einem Skill gleichen Aufbaus sowie der Start einer Stream-Sitzung mit einer früheren Version. Nicht ausprobiert: das Ende einer Stream-Sitzung, Kontextkarte, Quellen, der Weg über einen Gem. Beachte: Gemini hat angegeben, dass es im Chat mit dem Skill keinen Code ausführen kann (eine Aussage des Modells). Dann gibt es keine Hashes und keine Excel-Datei. Verlass dich nicht auf die Behauptung, etwas sei gespeichert worden.

## ChatGPT-Plugin und ChatGPT-Projekte

| Ordner | Plugin oder Projekt |
|---|---|
| `2-agents/chatgpt/plugin/` | Die vier Module als ein ChatGPT-Plugin mit vier Skills, in jedem Chat des Kontos verfügbar, Bau: `python tools/chatgpt_plugin.py` |
| `2-agents/chatgpt/` | Dieselben vier Module als ChatGPT-Projekte (Go-Konto), mit `2-agents/chatgpt/setup.de.md`, in jedem Ordner `PROJECT.md`, `INSTRUCTIONS.txt` und `files.txt` |

**Teststand (Entwurf).** Ausprobiert (November 2026, ChatGPT-Go-Konto): die Installation des Plugins und dass es mit seinem Symbol im Plusmenü steht, außerdem die Analyse in einer früheren Version. In diesen Läufen hielt die Analyse nicht jede Regel ein: Das Menübild fehlte, ein Schritt wurde übersprungen, der Kontext wurde nicht wörtlich übernommen, ein Rahmen wurde ohne seinen Volltext angewendet. Die Anweisungen wurden danach korrigiert und nicht erneut ausgeführt. Nicht ausprobiert: Bewusstseinsstrom, Kontextkarte, Quellen, das Projekt-Set, die vier Projekte. Beachte: Prüfe jede Datei und jeden Hash, den ChatGPT erzeugt.

## Claude-Projekte und Claude-Skills

| Ordner | Projekt oder Skill |
|---|---|
| `2-agents/claude/` | Dieselben vier Module als Projekte in claude.ai (im Browser, die Desktop-App ist ungeprüft) und als Skills in Claude Code (`2-agents/claude/code/kaiwa-*/SKILL.md`), mit `2-agents/claude/setup.de.md`, in jedem Ordner `PROJECT.md`, `INSTRUCTIONS.txt` und `files.txt` |

**Teststand (Entwurf).** In Claude nicht ausprobiert.

## Weitere Dateien

| Datei oder Ordner | Inhalt |
|---|---|
| `index.html`, `get/` | Paketseite (GitHub Pages) mit einer Download-Karte je Anbieter und einer Seite mit Schritten je Assistent. Je Sprache eine eigene Seite: `index.html`, `index.pl.html`, `index.de.html` und `get/<name>.html`, `get/<name>.pl.html`, `get/<name>.de.html` |
| `1-start/first-contact.de.html` | Seite für den Erstkontakt im visuellen System |
| `1-start/context.de.md` | Kontextkarte: Methode |
| `3-templates/research-problem-card.de.md` | Karte zum Forschungsproblem: acht Felder und eine Kriterienliste |
| `3-templates/after-triage.de.md` | Nach der Triage: nächster Schritt und Ausgabesprache, mit Text zum Einfügen |
| `3-templates/cultural-check.de.md` | Kulturprüfung: Frage nach dem Kontext, Block am Ende des Ergebnisses, Checkliste, Text zum Einfügen |
| `3-templates/tool-disclosure.de.md` | Offenlegung des Werkzeugs: Plattform, Modell, Zahl der Codeläufe, Aufwand, mit Checkliste |
| `method/prompts/` | Triage, Katalog und die 16 Rahmen des Katalogs (Kulturwissenschaften, Sozialwissenschaften, Philosophie), Kopien aus prompt-library (mentalpinG-Ops, CC BY-SA 4.0) |
| `method/protocols/` | Acht Protokolle aus humanities-ai-methodology (Denis Pokropski, CC BY-SA 4.0) |
| `4-without-ai/` | Die Protokolle in Word und Excel ohne KI: Anleitung `README.de.md`, Register `registers.de.xlsx` |
| `4-without-ai/kaiwa-template.de.docx` | Word-Vorlage mit den Formatvorlagen von KAIWA SUITE (Farben, Schrift, Kopfzeile, Fußzeile mit ⟨commit⟩), gebaut von `tools/office.py` |
| [`DISCLOSURE.de.md`](DISCLOSURE.de.md) | Offenlegung der KI-Werkzeuge, mit denen das Paket entstanden ist, Entwurf |
| `design/logo/` | Logo KAIWA „K.“: Zeichen K mit Quadrat, Wortmarke KAIWA und Unterzeile, standardmäßig schwarzweiß, wahlweise die Modi spectrum und SHIFT, Statusanzeige im Quadrat (`status/`, `tools/logo_status.py`) |
| `design/design-system/` | Visuelles System KAIWA SUITE (Claude Design): Tokens und Manifest, Lizenz der Schrift warp noch offen |
| `design/video-prompt.en.md` | Promptblock für 10-Sekunden-Videos in Gemini: Farben, Beschreibung des Zeichens, Bewegung (auf Englisch) |
| `release/`, `tools/release.py` | Dateisatz der Release-ZIPs (`release/sets.json`) und das Skript, das sie baut, siehe `release/README.md` |
| `tools/` | Python-Skripte, optional, nur im vollständigen Paket. Ein Release ohne Skripte lässt sie weg, dann überspringe jeden Hinweis auf `tools/` |
| `tools/dictation_ledger.py` | Hash-Register für ein Journal in Markdown |
| `tools/context.py` | Prüfung der Kartendatei, braucht openpyxl |
| `tools/search.py` | Suche in OpenAlex, Crossref und DOAJ (offene Kataloge wissenschaftlicher Publikationen), nur Standardbibliothek |
| `tools/office.py` | Baut die Excel-Register (braucht openpyxl) und die Word-Vorlage (braucht python-docx) in `4-without-ai/` |
| `tools/pdf.py` | Baut ein PDF der Paketdokumente (Liste im Skript) im Design KAIWA SUITE nach `dist/pdf/` (nicht im Repository), braucht die Markdown-Dateien des Pakets und den Browser Edge oder Chrome |
| `tools/test_package.py` | Pakettests |

Die Anweisungen an die Assistenten laden einige polnische Dateien beim Namen, deshalb liegen diese Dateien in jedem Sprachpaket: `1-start/context.pl.md`, `3-templates/research-problem-card.pl.md`, `3-templates/after-triage.pl.md`, `3-templates/cultural-check.pl.md`, `3-templates/tool-disclosure.pl.md` und `4-without-ai/README.pl.md`.

## Wenn etwas nicht funktioniert

Jeder Agent hat in seinen Anweisungen Ersatzwege: zuerst die Copilot-Agenten, dann ein beliebiger KI-Assistent mit den Paketdateien, dann Word und Excel ohne KI (`4-without-ai/README.de.md`).

## Lizenzen

Die eigenen Inhalte des Pakets sind doppelt lizenziert: CC BY-NC-SA 4.0 und eine kommerzielle Lizenz auf Anfrage (mentalpingoperator@gmail.com), Bedingungen in [`LICENSE-COMMERCIAL.de.md`](LICENSE-COMMERCIAL.de.md). `method/prompts/` und `method/protocols/` bleiben unter CC BY-SA 4.0, die Schrift in `design/fonts/` steht unter der SIL Open Font License 1.1. Geltungsbereich nach Ordnern und voller Text: `LICENSE`.

Sprint und Übertragung ins Polnische folgen nach den Entscheidungen des Autors.

Vor der Veröffentlichung: Der Autor prüft den polnischen Text, die Agenten werden in Copilot getestet, eine Prüfung vor der Publikation.
