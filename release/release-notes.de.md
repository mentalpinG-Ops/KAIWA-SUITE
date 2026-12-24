KAIWA SUITE 26.01, Version 0.2.3 (Arbeitsentwurf)

[English](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/release/release-notes.md) · [Polski](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/release/release-notes.pl.md)

Dies ist ein Entwurf. Er wurde nicht extern geprüft, und die meisten Module sind in den unten genannten Assistenten ungetestet.

## Download

Jedes Paket gibt es in drei Sprachen: `en` Englisch, `pl` Polnisch, `de` Deutsch. Je Anbieter bietet die [Paketseite](https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html) ein Paket an: `copilot`, `gemini-skill`, `chatgpt-plugin`, `claude`, und `any` für die Arbeit ohne KI. Die anderen Pakete liegen nur hier im Release.

Lade den Gemini-Skill und das ChatGPT-Plugin so hoch, wie sie sind. Entpacke die anderen ZIPs der Anbieter in einen Ordner und folge `1-start/setup.de.md` (Copilot) oder `2-agents/<anbieter>/setup.de.md`. Ohne KI beginne mit `4-without-ai/README.de.md`.

| Datei | Für |
|---|---|
| `KAIWA-SUITE-copilot-<en\|pl\|de>-<version>.zip` | Microsoft 365 Copilot, Agent Builder (Name, Beschreibung und Anweisungen aus den Dateien kopieren) |
| `KAIWA-SUITE-gemini-skill-<en\|pl\|de>-<version>.zip` | Gemini-Skill zum Hochladen (Skills, Erstellen, Hochladen), `SKILL.md` im Hauptordner, `.md`- und `.txt`-Dateien und ein Symbol (`kaiwa-icon-192.png`), keine Skripte |
| `KAIWA-SUITE-chatgpt-plugin-<en\|pl\|de>-<version>.zip` | ChatGPT-Plugin mit vier Skills für jeden Chat des Kontos (Plugins, hinzufügen, Plugin-Archiv hochladen) |
| `KAIWA-SUITE-claude-<en\|pl\|de>-<version>.zip` | Claude (Projekte in claude.ai, Skills in Claude Code) |
| `KAIWA-SUITE-any-<en\|pl\|de>-<version>.zip` | Ohne Anbieter: Vorlagen, Protokolle, Skripte, Word und Excel |
| `KAIWA-SUITE-copilot-skill-<en\|pl\|de>-<version>.zip` | Copilot: „Plug-Ins“ > „Hinzufügen“ > „Hochladen“, eine `SKILL.md` im Hauptordner |
| `KAIWA-SUITE-copilot-plugin-<en\|pl\|de>-<version>.zip` | Copilot-Plugin-Paket (Cowork, Admin Center). Nicht verifiziert. Es braucht eine Lizenz oder einen Administrator. In einem Copilot-Chat-Konto der Universität nimmt der Dialog „Hochladen“ nur Skills an und weist dieses ZIP ab. |
| `KAIWA-SUITE-gemini-<en\|pl\|de>-<version>.zip` | Google Gemini, die Dateien für alle Wege mit der Anleitung |
| `KAIWA-SUITE-chatgpt-<en\|pl\|de>-<version>.zip` | ChatGPT (Go-Konto, Projekte) |
| `KAIWA-SUITE-chatgpt-project-kit-<en\|pl\|de>-<version>.zip` | ChatGPT-Projekt-Set für jedes Themenprojekt: Projektanweisungen, Register, Word-Vorlage, Anleitung |
| `SHA256SUMS.txt`, `release-manifest.json` | Prüfsummen und Dateiliste |

Dieselben Dateien ohne Version im Namen sind die festen Links.

## Teststand

**ChatGPT (Plugin).** Ausprobiert (November 2026, ChatGPT-Go-Konto): die Installation des Plugins und dass es mit seinem Symbol im Plusmenü steht, außerdem die Analyse in einer früheren Version. In diesen Läufen hielt die Analyse nicht jede Regel ein: Das Menübild fehlte, ein Schritt wurde übersprungen, der Kontext wurde nicht wörtlich übernommen, ein Rahmen wurde ohne seinen Volltext angewendet. Die Anweisungen wurden danach korrigiert und nicht erneut ausgeführt. Nicht ausprobiert: Bewusstseinsstrom, Kontextkarte, Quellen, das Projekt-Set, die vier Projekte. Beachte: Prüfe jede Datei und jeden Hash, den ChatGPT erzeugt.

**Gemini (Skill-ZIP).** Ausprobiert (November 2026): Hochladen, Aktivierung und die Analyse mit einem Skill gleichen Aufbaus sowie der Start einer Stream-Sitzung mit einer früheren Version. Nicht ausprobiert: das Ende einer Stream-Sitzung, Kontextkarte, Quellen, der Weg über einen Gem. Beachte: Gemini hat angegeben, dass es im Chat mit dem Skill keinen Code ausführen kann (eine Aussage des Modells). Dann gibt es keine Hashes und keine Excel-Datei. Verlass dich nicht auf die Behauptung, etwas sei gespeichert worden.

**Copilot (Bundle, Agent Builder).** Ausprobiert (Oktober und November 2026, Universitätskonto): das Anlegen eines Agenten und ein erster Test des Stream-Agenten ohne Protokoll. Nicht ausprobiert: Kontextkarte, Analyse und Quellen in dieser Form. Beachte: Für eine Kontextkarte ist nur die Prüfung auf dem eigenen Rechner verlässlich, und Excel-Dateien tragen den Namen der Person, der das Konto gehört.

**Claude (Bundle).** In Claude nicht ausprobiert.

## Hinweis

- Ziehe keine ZIP-Datei in das Chatfenster von Copilot, sie wird nicht als Anhang angenommen („Format wird nicht unterstützt“). Entpacke sie zuerst.
- Excel-Dateien, die Copilot erzeugt, tragen in den Dateieigenschaften den Namen der Person, der das Konto gehört. Prüfe sie, bevor du sie weitergibst.
- Ein Hash im Register zeigt, dass sich ein Text seit der Erfassung nicht geändert hat, nicht dass er richtig abgeschrieben wurde.

## Lizenz

Eigene Inhalte unter CC BY-NC-SA 4.0, Kopien in `method/` unter CC BY-SA 4.0, Schrift unter OFL. Kommerzielle Nutzung braucht eine eigene Lizenz, siehe `LICENSE-COMMERCIAL.de.md`. Die Beteiligung von KI steht in `DISCLOSURE.de.md`. Rückmeldungen sind willkommen: welcher Assistent, was funktioniert hat und was nicht. Schreib an **mentalpingoperator@gmail.com** mit dem Betreff „KAIWA feedback“.
