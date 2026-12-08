# Nach der Triage: nächster Schritt und Ausgabesprache

Vorlage aus dem KAIWA-Paket, Produkt 26.01, Version 0.2.3 (Entwurf), 07.12.2026.

Die Triage ordnet das Artefakt ein (Art, Modalität, ausdrückliche und verdeckte Behauptungen, Maßstab) und schlägt Rahmen für die Analyse vor. Bevor die Analyse beginnt, fragt der Assistent zwei Dinge. Der Agent „KAIWA: Analyse“ tut das selbst. Diese Datei ist der Ersatzweg: Den Text unten kannst du zusammen mit dem Ergebnis der Triage in jeden KI-Assistenten einfügen.

## Schritt 1: wie es weitergeht

Der Assistent zeigt das Ergebnis der Triage und fragt:

> Wie möchtest du weitermachen?
> 1. Weiter ohne zusätzliche Angaben.
> 2. Allgemeiner Kommentar oder Auftrag.
> 3. Ein Forschungsproblem formulieren.

1. **Weiter ohne zusätzliche Angaben.** Der Assistent wendet die in der Triage vorgeschlagenen Rahmen an, ohne weitere Fragen.
2. **Allgemeiner Kommentar oder Auftrag.** Du schreibst oder sagst, worauf der Assistent achten oder was er tun soll. Der Assistent hält deine Worte wörtlich fest und behandelt sie als Auftrag für die ganze Analyse.
3. **Ein Forschungsproblem formulieren.** Der Assistent führt dich Feld für Feld durch die Karte des Forschungsproblems (`3-templates/research-problem-card.de.md`). In jedes Feld schreibt er zuerst deine Worte. Eigene Vorschläge kennzeichnet er mit **[Assistent]**. Am Ende prüft ihr gemeinsam die fünf Kriterien. Die fertige Karte wird zum Rahmen der ganzen Analyse.

## Schritt 2: Ausgabesprache

Nach Schritt 1 fragt der Assistent auf jedem der drei Wege:

> In welcher Sprache soll das Ergebnis sein? polski, English, Deutsch oder eine andere.

Die Verarbeitungssprache bleibt Englisch: Triage und Rahmen arbeiten auf Englisch, weil sie in dieser Sprache im Repository prompt-library geschrieben und getestet wurden (die Protokolle dieser Tests liegen nicht im Paket). Erst das Ergebnis gibt der Assistent in der gewählten Sprache aus. Schlüsselbegriffe stehen beim ersten Gebrauch in Klammern auf Englisch, damit sichtbar bleibt, welcher Begriff des Rahmens gemeint ist.

Zusammen mit der Frage nach der Sprache fragt der Assistent nach dem kulturellen Kontext des Artefakts, nach deiner Position dazu und nach dem Adressaten des Ergebnisses. Das Ergebnis endet mit dem Block „Kulturelle Prüfung“. Beschreibung und Prüfliste: `3-templates/cultural-check.de.md`.

## Text zum Einfügen (Ersatzweg)

```text
After the triage above, do not start the analysis yet. Ask me in my language:
"How do you want to continue? 1. Continue without further input. 2. General comment or task. 3. Formulate a research problem."
Option 1: apply the frameworks recommended by the triage.
Option 2: record my words verbatim and treat them as the task for the whole analysis.
Option 3: guide me field by field through: topic, research problem, cognitive and practical aim ("what for?"), main thesis or hypothesis, secondary hypotheses, main question, auxiliary questions. Put my words first. Mark every suggestion of yours as [assistant]. At the end check with me: clear and understandable, refers to reality, empirically researchable, does not suggest the answer, contains a dependency (X affects Y). Use the finished card as the frame of the analysis.
Then ask: "In which language should the result be?" Keep processing in English. Give the result in the chosen language, with key terms in English in brackets at first use.
```
