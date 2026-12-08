# Offenlegung des Werkzeugs: Plattform, Modell, Aufwand

Vorlage aus dem KAIWA-Paket, Produkt 26.01, Version 0.2.3 (Entwurf), 07.12.2026.

Das Herkunftszeichen (`method/protocols/provenance-protocol.md`) sagt, ob ein Gedanke von einem Menschen oder von der KI stammt. Es sagt nicht, welches Werkzeug und welches Modell beteiligt waren und wie hoch der Rechenaufwand war. Diese Vorlage ergänzt diese Angaben. Sie ist eine Analogie zur Leiden Declaration (Zenodo 20302944, 02.06.2026), Empfehlung „Disclose tool use“ (https://leidendeclaration.ai/, Abruf 22.11.2026). Die Erklärung betrifft die Mathematik, für das Paket ist sie nur ein Muster.

## Felder

1. **Werkzeug**: Plattform und Agent, zum Beispiel Microsoft 365 Copilot Chat und der Agent „KAIWA: Analyse“.
2. **Modell**: nur so, wie der Chat es angibt, oder von dir eingetragen.
3. **Herkunft des Modellnamens**: „laut Chat“, „von der Person eingetragen“ oder „unbekannt“.
4. **Datum.**
5. **Codeläufe**: ihre Zahl im Gespräch. Der Agent für den Bewusstseinsstrom führt zweimal Code aus, der Analyse-Agent in der Regel gar nicht.
6. **Sitzungsdauer** in Minuten, falls du sie kennst.
7. **Rechenaufwand**: Tokens, nur wenn die Plattform sie zeigt.

Was nicht bekannt ist, bleibt „unbekannt“ (auf Englisch `unknown`). Kein Feld wird erfunden.

## Wohin diese Felder kommen

1. Agent „Bewusstseinsstrom“: das Blatt „tool“ in der Datei `dictation-JJJJ-MM-TT-HHMM.xlsx`, neben den Blättern „entries“ und „register“.
2. Agenten „Analyse“ und „Quellen“: eine Zeile „Werkzeug“ (in den Anweisungen `Narzędzie` genannt) am Ende des Ergebnisses.
3. Excel ohne KI: das Blatt „narzedzie“ in `4-without-ai/registers.xlsx`, eine Zeile je Sitzung.
4. In einer Studienarbeit: ein Satz oder ein kurzer Abschnitt der Art „Ich habe das Werkzeug X, Modell Y (laut Chat), am Datum Z verwendet.“ Die Regeln der Hochschule und der Lehrperson gehen dieser Vorlage vor.

## Wie man prüft (Liste für Studierende oder Lehrende)

1. Ist die Zeile oder das Blatt da und hat sie alle Felder, bei Lücken mit „unbekannt“?
2. Steht beim Modell, woher der Name bekannt ist?
3. Stimmt die Zahl der Codeläufe mit dem überein, was im Gespräch zu sehen ist? Der Chatverlauf zeigt es.
4. Stehen im Feld für den Aufwand nur dann Zahlen, wenn die Plattform sie gezeigt hat?

## Text zum Einfügen (Ersatzweg)

```text
At the very end of your answer add one line "Tool": platform and agent, model (only as the chat itself states it, or "entered by user", otherwise "unknown"), date, number of code runs in this conversation, computational effort (tokens, only if the platform shows them, otherwise "unknown"). Never give a model name from your memory of what you are. Never invent a version or a token count.
```

## Grenzen

1. Copilot und kostenlose Chats zeigen Tokens in der Regel nicht (ungeprüft). Das Feld für den Aufwand bleibt dann „unbekannt“.
2. Ein Modell kann seine Version falsch angeben. Ein Name „laut Chat“ ist eine Auskunft darüber, was der Chat gesagt hat, kein Beweis.
3. Das Blatt „tool“ hat keinen SHA-256-Hash. Ein Eintrag lässt sich von Hand ändern und nichts zeigt es an. Der Hash im Blatt „register“ betrifft nur die Diktateinträge.
4. Die Sitzungsdauer kennt der Agent nur, wenn du sie ihm nennst.
