# KAIWA: Einrichtungsanleitung (Microsoft 365 Copilot)

<picture><source media="(prefers-color-scheme: dark)" srcset="../design/logo/kaiwa-logo-hell.svg"><img src="../design/logo/kaiwa-logo.svg" alt="KAIWA" width="240"></picture>

**Sprachen:** [English](setup.en.md) · [Polski](setup.pl.md) · [Deutsch](setup.de.md)

Produkt 26.01, Version 0.2.3 (Entwurf), 07.12.2026. Nicht veröffentlicht. Herausgeber: Denis Pokropski, B. A. in Philosophie (Universität Wrocław, 2019), Masterstudent, Kolleg für fächerübergreifende Individualstudien (Kolegium Międzydziedzinowych Studiów Indywidualnych, KMSI), Universität Wrocław, Leitfach komunikacja wizerunkowa, zweite Disziplin Kulturwissenschaft, Kontakt: siehe die [Paketseite](https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html). Das Paket lädt dazu ein, eine Methode zu erproben: laut ausgesprochene Gedanken werden wörtlich festgehalten, und jeder Eintrag bekommt einen SHA-256-Hash, der später zeigt, ob der Text in der Datei zum Hash passt.

## Paket herunterladen

Öffne die Paketseite https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html, wähle den Anbieter „Microsoft 365 Copilot“ und drücke den Download-Knopf. Entpacke die ZIP-Datei in einen Ordner deiner Wahl. Alle Pfade in dieser Anleitung beginnen in diesem Ordner.

## Was du brauchst

1. Ein Hochschulkonto mit Zugang zu Microsoft 365 Copilot Chat. Eine Copilot-Lizenz ist nicht nötig.
2. Etwa zehn Minuten für die Einrichtung. Beginne das Gespräch in dem Feld, das den Namen des Agenten trägt (zum Beispiel „Nachricht an KAIWA SUITE senden“). Wenn im Feld nur „Copilot“ steht, läuft das Gespräch außerhalb des Agenten und seine Regeln gelten nicht.
3. Python 3.8 oder neuer, nur wenn du Dateien auf dem eigenen Rechner prüfen willst. Das ist freiwillig.

## Den Agenten einrichten

Die Beschriftungen der Knöpfe können je nach Sprache der Oberfläche abweichen. Unten stehen die englischen aus der Microsoft-Dokumentation.

1. Öffne Copilot im Browser, wähle links „Agents“ und dann „New agent“.
2. Wähle die manuelle Einrichtung („Configure“, „Skip to configure“).
3. Füge Name, Beschreibung und Startvorschläge aus `2-agents/copilot/stream/AGENT.md` ein.
4. Lade als Icon („Icon“, „Upload“) die Datei `design/logo/kaiwa-icon-192.png` hoch. Microsoft nimmt eine PNG-Datei bis 192 × 192 Pixel und 1 MB an.
5. Füge den ganzen Inhalt von `2-agents/copilot/stream/INSTRUCTIONS.txt` in das Anweisungsfeld ein. Die Anweisungen sind englisch und bleiben so, weil sie Text für das Modell sind (ein Prompt), nicht für Lesende. Ein erster Test des Strom-Agenten fand im Oktober 2026 auf einem Hochschulkonto statt (ohne Protokoll), die jetzige Fassung ist ungetestet. Die Anweisungen sagen dem Agenten, er solle in der Sprache der nutzenden Person antworten, ihre festen kurzen Antworten sind aber englisch.
6. Füge unter Wissen nichts hinzu.
7. Speichere den Agenten („Create“).

## Erster Test

1. Öffne den Agenten und schreibe „start“.
2. Der Agent sollte ein kurzes Stück Code und das Ergebnis „OK“ zeigen. Das spricht dafür, dass der Agent Code ausführt. Das „OK“ allein beweist es nicht, deshalb prüfe nach der Sitzung die Datei.
3. Wenn du stattdessen eine Warnung siehst, dass Hashes nicht möglich sind, wird die Sitzung ohne sie gespeichert. Der Agent darf dann keine Hashes erfinden.
4. Sprich oder tippe zwei Sätze, dann „end“. Der Agent zeigt eine Liste der Themen und den Namen der Excel-Datei.

## Warnhinweise zur Nutzung

1. Copilot Chat ohne Lizenz hat Nutzungsgrenzen. Die Microsoft-Dokumentation sagt „Usage limits apply to all included features“ (Zitat ungeprüft) und nennt keine Zahlen. Der Strom-Agent führt nur zweimal je Sitzung Code aus, am Anfang und am Ende, um den Verbrauch niedrig zu halten. Der Karten-Agent führt ihn beim Start, beim Lesen von Dateien, beim Speichern und beim Prüfen aus, und auch die Prüfung einer Diktatdatei führt Code aus.
2. Füge keine Dateien aus OneDrive oder SharePoint als Wissen hinzu. Ohne Copilot-Lizenz funktioniert das nicht oder wird nach Verbrauch abgerechnet.
3. Eine lange Sitzung ist weniger verlässlich. Nach zwanzig Einträgen schlägt der Agent vor, zu beenden. Beende dann die Sitzung und beginne eine neue.
4. Der Hash zeigt, dass sich der Text in der Datei seit dem Ende der Sitzung nicht geändert hat. Er zeigt nicht, dass das Modell deine Worte genau abgeschrieben hat. Der Hash „sha256“ wird nach der Unicode-Normalisierung (NFC) und dem Zusammenziehen von Leerzeichen und Zeilenumbrüchen berechnet, deshalb bleiben reine Änderungen an Leerzeichen oder Zeilenumbrüchen unentdeckt. Der zweite Hash „sha256_raw“ wird aus den exakten Bytes des Textes berechnet. Von Hand mit dem Text verglichen zeigt er auch solche Änderungen, die Prüfung im Agenten vergleicht nur „sha256“. Lies die Datei nach der Sitzung einmal.

## Wo die Dateien liegen

Jede Sitzung ergibt eine Datei `dictation-YYYY-MM-DD-HHMM.xlsx` mit drei Blättern: „entries“ (die Einträge mit Text), „register“ (Hashes, Zahl der Zeichen und Wörter, ohne Text) und „tool“ (siehe unten). Eine Datei aus Copilot trägt in ihren Eigenschaften den vollen Namen der Person, der das Konto gehört (Autor, zuletzt geändert von). Prüfe das, bevor du sie weitergibst. Excel-Dateien aus dem Code-Interpreter landen gewöhnlich von selbst in deinem OneDrive, im Ordner Copilot (in der Microsoft-Dokumentation nicht bestätigt). So war es in einem Test auf einem Hochschulkonto (Oktober 2026), Microsoft sichert das aber nicht zu. Das Blatt „tool“ hält Werkzeug, Modell (so, wie der Chat es angibt), die Zahl der Codeläufe und den Rechenaufwand fest, mit „unknown“, wo nichts bekannt ist. Es trägt keinen Hash, deshalb lies es einmal (`3-templates/tool-disclosure.de.md`). Der Agent bietet die Datei immer auch zum Herunterladen an. Copilot überschreibt keine Dateien (ungeprüft), deshalb wirkt der Ordner wie ein Register, das nur wächst. Du kannst die Dateien in einen eigenen Ordner verschieben, zum Beispiel „KAIWA“.

## Prüfen

1. Hänge in Copilot eine Sitzungsdatei an ein Gespräch mit dem Agenten an und schreibe „prüfe diese Datei“. Der Agent berechnet die Hashes noch einmal und meldet für jeden Eintrag, ob sich der Text geändert hat.
2. Auf dem eigenen Rechner, wenn du ein Journal in Markdown-Dateien führst: `python tools/dictation_ledger.py init <folder>`, dann `scan <folder>` und `verify <folder>`. Das Skript liest Dateien `journal/YYYY-MM-DD.md` mit Zeilen `Wortlaut (diktiert): „...“` und liest die `.xlsx`-Dateien des Agenten nicht. Das Skript benutzt dieselbe Hash-Regel wie der Agent.

## Zweiter Agent: Kontextkarte

Freiwillig. Methode: `1-start/context.de.md`. Dieser Teil wurde in Copilot in dieser Form nicht erprobt.

1. Lege einen zweiten Agenten so an wie den ersten.
2. Nimm Name, Beschreibung und Startvorschläge aus `2-agents/copilot/map/AGENT.md`, die Anweisungen aus `2-agents/copilot/map/INSTRUCTIONS.txt`.
3. Füge nichts als Wissen hinzu. Dateien hängst du an das Gespräch an.
4. Schreibe „start“. Der Agent sollte „Mapa gotowa. Skróty działają.“ antworten (Karte bereit, Hashes funktionieren).
5. Hänge eine Diktatdatei des ersten Agenten an und schreibe „dodaj dołączone dyktaty do mapy“ (füge die angehängten Diktate der Karte hinzu). Bestätige die Vorschläge per Nummer und schreibe dann „zapisz“ (speichern).
6. Prüfung in Copilot: hänge die Kartendatei und `2-agents/copilot/map/sprawdz-mape.md` an und schreibe „sprawdź mapę“ (prüfe die Karte). Der Agent schreibt womöglich eigenen Code oder führt keinen aus, und dann erkennt er eine veränderte Karte nicht. Vertraue nur der Antwort „MAPA OK“ oder einer Fehlerliste aus Code, der wirklich gelaufen ist (öffne das Feld mit den Denkschritten und prüfe, dass der Code aus der Datei ausgeführt wurde). Verlässlich ist nur die Prüfung auf dem eigenen Rechner: `python tools/context.py sprawdz <Kartendatei>` (braucht openpyxl).

## Dritter Agent: Analyse

Freiwillig. Dieser Teil wurde in Copilot noch nicht getestet.

1. Lege einen Agenten aus den Feldern in `2-agents/copilot/analysis/AGENT.md` und den Anweisungen in `2-agents/copilot/analysis/INSTRUCTIONS.txt` an.
2. Hänge im Gespräch das Artefakt und die Dateien `method/prompts/core/artifact-triage.md` und `method/prompts/framework-catalog.md` an. Ohne die Triage-Datei fragt der Agent danach und macht weder die Triage noch empfiehlt er Theorierahmen.
3. Nach der Triage fragt der Agent nach dem nächsten Schritt (1 weiter, 2 Kommentar oder Auftrag, 3 Forschungsproblem), dann nach der Ausgabesprache und dem kulturellen Kontext des Artefakts. Jedes Ergebnis endet mit dem Block „Kontrola kulturowa“ (Kulturcheck), der die Annahmen aufzählt, die das Modell getroffen hat. Ablauf: `3-templates/after-triage.de.md`, Prüfliste: `3-templates/cultural-check.de.md`.
4. Wenn der Agent Theorierahmen empfiehlt, hänge ihre Dateien aus `method/prompts/cultural-scientific/`, `method/prompts/social-science/` oder `method/prompts/philosophical/` an.

## Vierter Agent: Quellen

Freiwillig. Dieser Teil wurde in Copilot noch nicht getestet.

1. Lege einen Agenten aus den Feldern in `2-agents/copilot/sources/AGENT.md` und den Anweisungen in `2-agents/copilot/sources/INSTRUCTIONS.txt` an.
2. Füge die vier Websites aus `AGENT.md` als Wissen hinzu. Ohne sie sucht der Agent im ganzen Netz und die Ergebnisse brauchen eine sorgfältigere Bewertung.
3. Die Anweisungen enthalten eine Kurzform des Quellenprotokolls. Du kannst die vollständige Datei `method/protocols/source-protocol.md` an das Gespräch anhängen.
4. Auf dem eigenen Rechner kannst du ohne Copilot suchen: `python tools/search.py "Begriff" --csv ergebnis.csv`. Die Datei hat die Spalten des Blatts „zrodla“ in `4-without-ai/registers.xlsx`.

Länge der Anweisungen der Agenten (Zeichen, Grenze 8 000): Bewusstseinsstrom 6223, Karte 7579, Analyse 6729, Quellen 4282. Füge sie unverändert aus der Datei ein, ein Editor mit CRLF-Zeilenenden kann Zeichen hinzufügen.

## Andere Plattformen

Dieselben Agenten als Gemini-Module: `2-agents/gemini/setup.de.md`, als ChatGPT-Projekte: `2-agents/chatgpt/setup.de.md`. Wenn die Agenten nicht funktionieren: Prompts und Protokolle funktionieren in jedem KI-Assistenten, und die Excel-Register funktionieren auch ohne KI. Beschreibung: `4-without-ai/README.de.md`.

## Regeln der Hochschule

Bevor du aufgenommene Texte in Studienarbeiten verwendest, prüfe die Regeln deiner Hochschule und deiner Lehrperson zum Einsatz von KI.

## Quellen zur Plattform

Gelesen am 22.11.2026 in der Dokumentation Microsoft Learn von einem KI-Assistenten (der Autor hat sie nicht gesondert geprüft):

1. Felder und Icon des Agenten (Name 30 Zeichen, Beschreibung 1000, Anweisungen 8000, PNG bis 192 × 192 Pixel und 1 MB): https://learn.microsoft.com/plugins/agent-builder-build-agents
2. Ohne Copilot-Lizenz sind Agenten mit Anweisungen und öffentlichen Websites enthalten, andere nur gegen Bezahlung nach Verbrauch: https://learn.microsoft.com/copilot/plan/copilot-overview
3. Auf den durchsuchten Seiten (22.11.2026) wurden keine bezifferten Nutzungsgrenzen gefunden: https://learn.microsoft.com/partner-center/announcements/2026-november

## Rückmeldung

Rückmeldungen sind willkommen: welcher Assistent, was funktioniert hat und was nicht. Schreib an **mentalpingoperator@gmail.com** mit dem Betreff „KAIWA feedback“.
