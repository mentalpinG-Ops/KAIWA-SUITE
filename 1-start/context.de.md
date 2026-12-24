# Kontextkarte

Arbeitsergänzung zum KAIWA-Paket (Kit for Academic Inquiry With AI), 22.11.2026. Nicht veröffentlicht. Herausgeber: Denis Pokropski, B. A. in Philosophie (Universität Wrocław, 2019), Masterstudent, Kolleg für fächerübergreifende Individualstudien (Kolegium Międzydziedzinowych Studiów Indywidualnych, KMSI), Universität Wrocław, Leitfach komunikacja wizerunkowa, zweite Disziplin Kulturwissenschaft, Kontakt: siehe die [Paketseite](https://mentalping-ops.github.io/KAIWA-SUITE/index.de.html).

## Wozu

Wer täglich seine Gedanken diktiert, hat nach einigen Wochen Hunderte Einträge. Die Kontextkarte sammelt daraus Themen, hält fest, woher jedes Thema stammt, und zeigt, wie die Themen miteinander und mit Zielen verbunden sind. Sie leistet drei Dinge:

1. Sie soll eigene Gedanken von dem trennen, was der KI-Assistent ergänzt hat (der Agent ist nicht getestet). Das ist bei jeder Studienarbeit wichtig.
2. Sie zeigt Lücken: Themen ohne Verbindungen und Themengruppen, die sich nicht berühren. Eine Lücke ist eine Frage an dich, keine Aufgabe für den Assistenten.
3. Sie hilft, die Reihenfolge der Arbeit festzulegen: was mit deinen Zielen zusammenhängt und was eine Kleinigkeit ohne Wirkung auf das Ganze ist.

## Kontext, keine Regeln

Die Karte sagt, worüber du nachdenkst und wie die Themen zusammenhängen. Sie sagt nicht, was du tun sollst. Ein Assistent, der sie nutzt, verbindet seine Antworten mit deinen Themen und sagt offen, wenn ein Vorschlag mit ihnen nicht zusammenhängt. Er bewertet deine Themen nicht und fügt keine eigenen hinzu.

## Was in der Karte steht

Eine Excel-Datei im Format `kontekst-1` (ein fester Aufbau aus Blättern und Spalten, den `tools/context.py` prüft) mit vier Blättern. Die Namen der Blätter und die Werte in den Zellen sind polnisch, weil die Prüfung sie genau so liest:

1. „tematy“ (Themen): Kennung (zum Beispiel A1), Thema in deinen Worten, Gruppe, Quelle (zum Beispiel Diktatdatei und Nummer des Eintrags), Herkunft.
2. „połączenia“ (Verbindungen): von, zu, Art, Begründung, Datum der Bestätigung.
3. „cele“ (Ziele): Kennung (zum Beispiel CEL1), Horizont, Ziel, Frist, Quelle.
4. „rejestr“ (Register): der SHA-256-Hash jeder Zeile. Er zeigt später, ob sich eine Zeile seit dem Speichern geändert hat.

Herkunft eines Themas:

1. `własne` (eigen): ein Gedanke aus deinen Worten, der Assistent hat ihn nur festgehalten
2. `własne+asystent` (eigen plus Assistent): der Inhalt ist von dir, Anordnung oder Ergänzung vom Assistenten
3. `asystent` (Assistent): ein Vorschlag des Assistenten, der nicht in deinen Worten vorkam
4. `sesja` (Sitzung): das Thema entstand im Gespräch mit der KI und die Anteile lassen sich nicht trennen
5. `niejasne` (unklar): keine Angabe zur Herkunft

Diese Kategorien entsprechen den Zeichen aus dem Herkunftsprotokoll (`method/protocols/provenance-protocol.md`): `własne` ist [H], `własne+asystent` ist [AI+], `asystent` ist [AI], `sesja` ist [H+AI]. Behandle `niejasne` vorsichtshalber wie [AI], denn das Protokoll verlangt, im Zweifel eher der KI als dir selbst zuzuschreiben.

Art der Verbindung:

1. `jawne` (ausdrücklich): die Notiz nennt den Zusammenhang selbst
2. `treściowe` (inhaltlich): der Assistent sieht den Zusammenhang, die Notizen nennen ihn nicht
3. `rozmowa` (Gespräch): ein Zusammenhang, den du im Gespräch bestätigt hast, mit Datum der Bestätigung

Horizont eines Ziels: `krótki` (kurz), `średni` (mittel) oder `długi` (lang), nach deiner Einschätzung. Eine Verbindung kann von einem Thema zu einem Ziel führen. So zeigt die Karte, welche Themen auf welches Ziel hinarbeiten.

## Wie es mit den Agenten läuft

1. Der Agent „KAIWA: Bewusstseinsstrom“ speichert Diktate in Excel-Dateien.
2. Der Agent „KAIWA: Kontextkarte“ liest diese Dateien, schlägt Themen und Verbindungen vor und trägt nur ein, was du mit Nummern bestätigst.
3. Auf die Frage „was als Nächstes“ ordnet der Agent die Aufgaben, die du nennst, zuerst nach den Zielen, mit denen sie verbunden sind, dann nach der Zahl der Verbindungen ihres Themas. Eine Aufgabe ohne Verbindung zur Karte steht am Ende und ist so beschrieben. Ohne das Blatt der Ziele legt der Agent keine Reihenfolge fest.
4. Die Kartendatei kannst du auch anderen Gesprächen mit einem KI-Assistenten als Kontext beifügen.

Einrichtung des zweiten Agenten: für Copilot `1-start/setup.de.md`, Teil „Zweiter Agent: Kontextkarte“. Andere Anbieter: das Modul „Kontextkarte“ in der Einrichtung des Anbieters (Copilot `1-start/setup.de.md`, Gemini `2-agents/gemini/setup.de.md`, ChatGPT `2-agents/chatgpt/setup.de.md`, Claude `2-agents/claude/setup.de.md`).

## Prüfen

Füge in Copilot die Kartendatei bei und schreibe `sprawdź mapę` (prüfe die Karte). Auf dem eigenen Rechner: `python tools/context.py sprawdz <Kartendatei>` (braucht das Paket openpyxl). In Copilot kann der Agent eigenen Code schreiben oder ihn nicht ausführen und erkennt dann eine Änderung in der Karte nicht (siehe `1-start/setup.de.md`). Verlässlich ist nur die Prüfung auf dem eigenen Rechner. Beide Wege nutzen dieselben Regeln, ein Test des Pakets achtet darauf, dass sie nicht auseinanderlaufen.

## Grenzen

1. Die Karte enthält deine Gedanken und Ziele. Sie bleibt dort, wo du deine Dateien speicherst. Gib sie nicht unbedacht weiter.
2. Füge die Karte nicht als Wissen des Agenten hinzu. Ohne Copilot-Lizenz nutzt ein Agent nur Anweisungen und öffentliche Webseiten, andere Wissensquellen brauchen eine Lizenz oder kostenpflichtige Abrechnung nach Verbrauch (Microsoft Learn, Copilot overview, geprüft 22.11.2026). Füge die Datei dem Gespräch bei.
3. Ein Hash zeigt nur, dass eine Zeile seit dem Speichern nicht geändert wurde. Er zeigt weder, dass das Thema gut benannt ist, noch dass die Herkunft stimmt. Die Herkunft bestimmst du.

## Woher die Idee stammt

Der Autor führt eine solche Karte für seine eigenen Forschungsnotizen und nutzt sie als Kontext in der Arbeit mit einem KI-Assistenten. Diese Ergänzung gibt die Vorgehensweise weiter, nicht den Inhalt.

## Stand

Entwurf. Rückmeldungen sind willkommen: welcher Assistent, was funktioniert hat und was nicht. Schreib an **mentalpingoperator@gmail.com** mit dem Betreff „KAIWA feedback“.
