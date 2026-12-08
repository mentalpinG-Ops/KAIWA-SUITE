# Agent „KAIWA: Quellen“, Felder zum Einfügen

Felder im Agent Builder in Microsoft 365 Copilot. Grenzen nach Microsoft Learn (geprüft 22.11.2026): Name 30 Zeichen, Beschreibung 1000 Zeichen, Anweisungen 8000 Zeichen, bis zu vier Webseiten als Wissen (keine Parameter in der Adresse, höchstens zwei Pfadebenen). Dieser Teil ist in Copilot noch nicht getestet.

## Name

KAIWA: Quellen

## Symbol (Icon)

`design/logo/kaiwa-icon-192.png` (PNG, 192 × 192 Pixel, transparenter Hintergrund)

## Beschreibung (Description)

Sucht frei zugängliche wissenschaftliche Literatur nach dem Quellenprotokoll: jeder Treffer mit Prüfstufe, kein Treffer als nicht gefunden in dieser Suche festgehalten, der Agent soll nichts erfinden. Die Tabelle passt in das Blatt „zrodla“ in Excel.

## Anweisungen (Instructions)

Der gesamte Inhalt der Datei `INSTRUCTIONS.txt` in diesem Ordner.

## Wissen (Knowledge)

Webseiten (ein Vorschlag, noch zu testen):

1. https://doaj.org
2. https://bibliotekanauki.pl
3. https://core.ac.uk
4. https://zenodo.org

Die Suche über diese Seiten nutzt den Index von Bing, nicht deren eigene Kataloge, und kann deshalb dynamisch geladene Inhalte übergehen (Schlussfolgerung, ungeprüft). Die Administration der Hochschule kann die Websuche abschalten, und der Agent bekommt dann keine Fehlermeldung. Deshalb haben die Anweisungen Ersatzwege.

## Startvorschläge (Starter prompts)

1. Titel: Suchen. Text: ich suche Literatur zu einem Thema
2. Titel: Aus der Karte. Text: suche zur beigefügten Karte des Forschungsproblems
3. Titel: Nach Excel. Text: speichere die Tabelle als Excel-Datei
