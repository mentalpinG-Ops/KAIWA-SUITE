# Die Protokolle in Word und Excel, ohne KI

Teil des KAIWA-Pakets, Produkt 26.01, Version 0.2.3 (Entwurf), 07.12.2026.

Die Protokolle im Ordner `method/protocols/` (auf Englisch, CC BY-SA 4.0) beschreiben, wie man verantwortlich mit KI arbeitet: woher ein Gedanke stammt, wie gut eine Quelle geprüft ist, was vor der Veröffentlichung zu prüfen ist. Mit diesem Ordner lassen sie sich auch anwenden, wenn die Copilot-Agenten nicht funktionieren oder wenn du ohne KI arbeitest.

## Reihenfolge der Wege

1. **Die Agenten aus dem Paket.** Der volle Weg, beschrieben in der Einrichtung deines Anbieters: Copilot `1-start/setup.de.md`, Gemini `2-agents/gemini/setup.de.md`, ChatGPT `2-agents/chatgpt/setup.de.md`, Claude `2-agents/claude/setup.de.md`.
2. **Ein beliebiger KI-Assistent.** Prompts und Protokolle hängen nicht vom Modell ab. Füge die Datei und den Text aus `3-templates/after-triage.de.md` ein oder hänge sie an.
3. **Word und Excel ohne KI.** Die Register unten und die Protokolle zum Lesen in `method/protocols/`.

## Die Datei `registers.xlsx`

Fünf Blätter übertragen je ein Protokoll in eine Tabelle, das sechste hält das Werkzeug fest. Felder mit Auswahlliste nehmen nur die Wörter aus dem Protokoll an. Die Namen der Blätter sind in jeder Sprache gleich, weil die Anweisungen an die Assistenten sie nennen.

1. **zrodla** (source-protocol): Quelle, Link oder DOI, Art (primär, sekundär, tertiär), Prüfstufe (deep-read: von dir vollständig gelesen, abstract: nur die Zusammenfassung, agent-reported: von einem Assistenten zusammengefasst, aggregator-only: nur ein Katalogeintrag), geprüftes Merkmal (Existenz, Wortlaut, Datum, Status, Zahl), Datum, wörtliches Zitat, ob die Quelle tragend ist. Vor einer Synthese hebst du die Einträge agent-reported und aggregator-only auf deep-read oder nimmst sie aus den tragenden Argumenten.
2. **pochodzenie** (provenance-protocol): Begriff oder Behauptung, Zeichen [H] (von dir), [AI] (von der KI eingeführt), [AI+] (von dir, von der KI weiterentwickelt), [H+AI] (gemeinsam), Ort der Einführung, ob der Begriff schon gelernt ist oder noch ein Gerüst.
3. **decyzje** (interpretive-frame-protocol): Protokoll der Kodierentscheidungen, also Begriff, erwogene Alternativen, Begründung, Name der analytischen Operation und was diese Operation nicht leistet.
4. **przed_publikacja** (writing-protocol, actant-self-check): sechs Prüfschritte vor der Abgabe eines Textes, jeder mit Datum.
5. **falsyfikacja** (falsification-protocol): zehn Testfragen OT-1 bis OT-10. Im Zweifel entscheidet das Original im Protokoll.
6. **narzedzie** (ohne Protokoll, `3-templates/tool-disclosure.de.md`): eine Zeile je Sitzung mit KI, also Datum, Werkzeug, Modell und Herkunft seines Namens (laut Chat, von der Person eingetragen, unbekannt), Codeläufe, Sitzungsdauer, Rechenaufwand.

Die Arbeitsmappe erzeugt das Skript `tools/office.py`, sie lässt sich also nach einer Änderung eines Protokolls neu bauen.

## In Word

1. Setze das Herkunftszeichen als Kommentar an den Absatz: [H], [AI], [AI+] oder [H+AI].
2. Füge Änderungen, die ein Assistent vorschlägt, mit eingeschalteter Änderungsverfolgung ein. Dann ist sichtbar, was du übernommen hast.
3. Gehe vor der Abgabe das Blatt przed_publikacja durch und mache den Schritt „Lektüre in anderem Format“ an einem PDF, nicht im Editor.

## Kontextkarte ohne KI

Die Kartendatei aus dem Agenten ist eine gewöhnliche Excel-Datei. Du kannst sie öffnen und von Hand ergänzen. Nach einer Änderung von Hand zeigt das Hash-Register die geänderten Zeilen, bis der Agent die Karte neu speichert. Die Herkunft der Themen in der Karte entspricht den Zeichen aus dem Protokoll: `własne` (eigen) ist [H], `własne+asystent` (eigen plus Assistent) ist [AI+], `asystent` (Assistent) ist [AI], `sesja` (Sitzung) ist [H+AI], `niejasne` (unklar) behandle vorsichtshalber wie [AI].
