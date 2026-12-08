# Kulturelle Prüfung: Kontext vor der Analyse und ein Block danach

Vorlage aus dem KAIWA-Paket, Produkt 26.01, Version 0.2.3 (Entwurf), 07.12.2026.

Ein Modell hat einen voreingestellten Blick, den es selbst nicht immer sieht: was es für die Norm hält, wen für das Publikum, welche Institutionen, Feiertage, Rollen und Konventionen es voraussetzt. Diese Vorlage macht daraus einen offenen Schritt. Der Agent „KAIWA: Analyse“ führt ihn selbst aus. Diese Datei ist der Ersatzweg für jeden KI-Assistenten und eine Prüfliste für Studierende oder Lehrende.

## Wo der Schritt wirkt

1. Nach der Triage und der Wahl des nächsten Schritts fragt der Assistent nach dem Kontext, zusammen mit der Frage nach der Ausgabesprache (`3-templates/after-triage.de.md`, Schritt 2).
2. Zu jedem Rahmen schreibt der Assistent einen Satz darüber, für welches Material er beschrieben wurde.
3. Das Ergebnis endet mit einem festen Block „Kulturelle Prüfung“ (die Anweisungen des Agenten nennen ihn `Kontrola kulturowa`).

## Die Frage nach dem Kontext

Der Assistent fragt in einem Text:

> Kontext: In welcher Sprache und in welchem Umfeld (Land, Kreis, Zeit) ist das Artefakt entstanden, für wen wurde es gemacht, wer bist du gegenüber diesem Umfeld (zugehörig, fremd, dazwischen) und für wen ist das Ergebnis? Antworte nur, was du weißt.

Deine Antworten gehen wörtlich als deine Worte in die Analyse ein. Was du nicht weißt, bleibt als „keine Angabe“ stehen. Der Assistent ergänzt weder eine Kultur noch ein Publikum.

## Der Block am Ende des Ergebnisses

Fünf Zeilen. Jede ist ausgefüllt oder hat die Form „trifft nicht zu: Grund“.

1. **Annahmen des Modells.** Jede Annahme über Norm, Publikum, Land, Institutionen, Religion, Geschlecht, Zeit oder Sprache, die das Ergebnis geprägt hat. Gekennzeichnet mit **[Annahme des Modells]** und mit Grundlage: ein Zitat aus dem Artefakt, deine Worte oder „keine Grundlage“.
2. **Rahmen und Material.** Ein Satz je Rahmen: für welches Material und Umfeld seine Deklaration ihn beschreibt (L1: ontologische Annahmen des Rahmens, D2: Position der Beobachtung, daneben D1: Maßstab und D3: Zeit, nach den Deklarationen in `method/prompts/framework-catalog.md`) und ob das Artefakt dazugehört. Wenn die Deklaration darüber schweigt: „die Deklaration sagt nichts“.
3. **Alternative Lesarten.** Zu jedem Konnotationscode (einer zusätzlichen Bedeutung, die ein Zeichen über die wörtliche hinaus trägt, nach Barthes) zwei bis drei Lesarten. Die gewählte ist mit „gewählt gegen: …“ gekennzeichnet (Protokoll der Deutungsrahmen, `method/protocols/interpretive-frame-protocol.md`, § 2.2).
4. **Begriffe ohne Entsprechung.** Wenn die Ausgabesprache von der Sprache des Artefakts abweicht: eine Glosse in der Ausgabesprache, der Ausgangsbegriff beim ersten Gebrauch kursiv in Klammern (Cassin-Klammer, also der ursprüngliche Begriff in Klammern neben der Übersetzung, dasselbe Protokoll, § 2.1).
5. **Adressat des Ergebnisses.** Wer im Text des Ergebnisses „wir“ ist, wer „sie“, und ob das zu dem Publikum passt, das du genannt hast (`method/protocols/actant-self-check.md`, § 2.2).

## Wie man prüft (Liste für Studierende oder Lehrende)

1. Steht der Block am Ende des Ergebnisses und hat er fünf Zeilen?
2. Ist jede Zeile ausgefüllt oder hat sie bei „trifft nicht zu“ einen Grund?
3. Hat jede **[Annahme des Modells]** eine Grundlage? Bei „keine Grundlage“ entscheidest du, ob die Annahme zutrifft. Schreibe deine Antwort ins Ergebnis.
4. Nennt Zeile 2 jeden verwendeten Rahmen?
5. Sind die Lesarten in Zeile 3 wirklich verschieden, oder ist es eine Lesart in drei Formulierungen?
6. Sind „wir“ und „sie“ in Zeile 5 die Menschen, als die du sie sehen willst?
7. Steht im Text des Ergebnisses eine Annahme, die im Block fehlt? Dann ergänze sie selbst im Block. Der Block zeigt nur, was das Modell selbst benannt hat. Den Rest sieht nur, wer liest.

Zweiter Durchgang: Füge das Ergebnis, das Artefakt und deine Antworten zum Kontext in ein neues Gespräch ein und frage, welche Annahmen im Block fehlen. Das ist eine zweite Stimme, kein Beweis.

## Text zum Einfügen (Ersatzweg)

```text
After the triage and the choice of next step, ask me in one message, in my language: (1) in which language the result should be (Polish, English, German or other), (2) "Context: in which language and milieu (country, circle, time) was the artefact made, for whom, who am I in relation to that milieu (insider, outsider, in between), and who is the result for? Answer only what you know." Record my answers verbatim as my words. Mark what I do not give as "no information". Do not fill in a culture or an audience for me.
For every framework you apply, add one sentence: for which material and milieu its declaration (L1, D2) describes it, and whether the artefact belongs there. If the declaration is silent, write "declaration does not say". For every connotation code, give two or three readings and mark the chosen one "chosen against: ...".
End the result with a block "Cultural check" of five lines, each filled or "not applicable: reason":
1. Assumptions about norm, audience, country, institutions, religion, gender, time or language that shaped the result. Mark each [model assumption] with its basis: a quote from the artefact, my words, or "no basis".
2. Framework and material, one sentence per framework.
3. Alternative readings and the one chosen against.
4. Terms without equivalent, when the result language differs from the artefact language: gloss in the result language, source term in italics in brackets at first use.
5. Addressee of the result: who is "we" and who is "they" in the text, and whether this fits the audience I named.
Never assign a culture to the artefact or to me that I did not state.
```

## Grenzen

1. Der Block zeigt, was das Modell selbst benannt hat. Annahmen, die das Modell nicht erkennt, erscheinen darin nicht. Punkt 7 der Liste und der zweite Durchgang sind die einzigen Wege, sie zu erfassen.
2. Das Paket entscheidet nicht, ob der Schritt die Ergebnisse verändert. Dafür bräuchte es einen Versuch mit demselben Artefakt mit und ohne den Schritt.
3. Zeile 2 stützt sich auf die Deklarationen der Rahmen in `method/prompts/`. Wenn eine Deklaration schweigt, sagt der Block das offen und ergänzt nichts.
