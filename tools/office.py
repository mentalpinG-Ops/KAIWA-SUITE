"""Builds the Excel registers and the Word template in 4-without-ai/ in three languages: the protocols of the package,
usable without AI. English has no suffix (registers.xlsx), Polish and German carry .pl and .de (registers.pl.xlsx).
The names of the sheets are the same in every language, because the instructions of the assistants name them.

Part of the KAIWA package by Denis Pokropski (student, University of Wroclaw, contact see the package page https://mentalping-ops.github.io/KAIWA-SUITE/). Draft, not yet released.

Each sheet operationalises one protocol from method/protocols/ (CC BY-SA 4.0, author Denis Pokropski):
  zrodla          source-protocol.md  sections 2, 3, 5 (source kind, verification level, verified attribute)
  pochodzenie     provenance-protocol.md section 2.1 and 3 (markers [H] [AI] [AI+] [H+AI], learned or scaffolded)
  decyzje         interpretive-frame-protocol.md sections 2.3 and 3 (coding-decision log, operation declaration)
  przed_publikacja writing-protocol.md section 3 and actant-self-check.md section 2 (six re-check steps)
  falsyfikacja    falsification-protocol.md section 3 (operational tests OT-1 to OT-10)
  narzedzie       no protocol of the package. Tool, model and computational effort of each AI-assisted session, by
                  analogy with the Leiden Declaration (Zenodo 20302944, 2 June 2026), the recommendation "Disclose tool use".
                  The Declaration addresses mathematics, for this package it is an analogy only.
Run:  python tools/office.py   (needs openpyxl, for the Word template also python-docx)
"""
import datetime
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "4-without-ai"
SPRACHEN = ("en", "pl", "de")
# Farben und Schrift aus design/design-system/tokens.css (KAIWA SUITE). Space Grotesk liegt in design/fonts,
# warp steht im Font-Stack, eine Datei dafür gibt es nicht. Ohne installierte Schrift ersetzt Office sie.
TINTE, PAPIER, SIGNAL, GEDAEMPFT, LINIE, HINWEIS, ENTWURF = "14171F", "F1EFE9", "FFED00", "4A4F5A", "7C796F", "E6E2D4", "8A3B12"
SCHRIFT = "Space Grotesk"
FIXED = datetime.datetime(2026, 11, 5, 0, 0, 0)

LISTS = {
    "rodzaj": ["pierwotne", "wtórne", "trzeciorzędne"],
    "poziom": ["deep-read", "abstract", "agent-reported", "aggregator-only"],
    "atrybut": ["istnienie", "brzmienie", "data", "status", "liczba"],
    "tak_nie": ["tak", "nie"],
    "znacznik": ["[H]", "[AI]", "[AI+]", "[H+AI]"],
    "nauka": ["nauczone", "rusztowanie", "jeszcze nie oceniono"],
    "model_zrodlo": ["wg czatu", "wpisane przez osobę", "nieznane"],
}

SHEETS = [
    ("zrodla", "Źródła (source-protocol.md, sekcje 2, 3, 5). Przed syntezą każdy wpis agent-reported albo "
               "aggregator-only podnieś do deep-read albo usuń z argumentów nośnych.",
     [("Źródło (autor, tytuł, rok)", None, 36), ("Link albo DOI", None, 30), ("Rodzaj źródła", "rodzaj", 16),
      ("Poziom weryfikacji", "poziom", 18), ("Sprawdzony atrybut", "atrybut", 18), ("Data sprawdzenia", None, 16),
      ("Cytat dosłowny", None, 40), ("Nośne w argumencie", "tak_nie", 14), ("Uwagi", None, 30)], []),
    ("pochodzenie", "Pochodzenie (provenance-protocol.md, sekcje 2.1 i 3). Znacznik przy pierwszym wprowadzeniu i przy "
                    "każdym przepisaniu. W razie wątpliwości ostrożniej: raczej [AI] niż [AI+], raczej [AI+] niż [H].",
     [("Data", None, 12), ("Pojęcie, twierdzenie albo krok metodyczny", None, 44), ("Znacznik", "znacznik", 10),
      ("Gdzie wprowadzone", None, 30), ("Nauczone czy rusztowanie", "nauka", 24), ("Uwagi", None, 30)], []),
    ("decyzje", "Decyzje kodowania (interpretive-frame-protocol.md, sekcje 2.3 i 3). Dla każdej decyzji: termin, "
                "alternatywy, uzasadnienie, nazwa operacji i to, czego operacja nie daje.",
     [("Data", None, 12), ("Element", None, 24), ("Użyty termin", None, 20), ("Rozważone alternatywy", None, 30),
      ("Uzasadnienie", None, 36), ("Operacja", None, 24), ("Czego operacja nie daje", None, 30)], []),
    ("przed_publikacja", "Przed publikacją (writing-protocol.md, sekcja 3, actant-self-check.md, sekcja 2). "
                         "Sześć kroków jako osobny etap, nie jako ogólna korekta.",
     [("Krok", None, 30), ("Co sprawdzasz", None, 44), ("Wobec czego", None, 34), ("Zrobione", "tak_nie", 10),
      ("Data", None, 12), ("Uwagi", None, 30)],
     [["Kontrola źródeł", "każdy cytat i każde przywołane twierdzenie", "oryginał źródła, nie wcześniejszy szkic"],
      ["Kontrola artefaktu", "każde twierdzenie „to pokazuje X“", "sam artefakt, nie jego widok w narzędziu"],
      ["Lektura w innym formacie", "tekst w wersji do publikacji", "świeżo wygenerowana wersja w innym formacie niż edytor"],
      ["Audyt czasowników", "czasowniki, które przypisują działanie albo winę", "to, co aktor rzeczywiście zrobił"],
      ["Audyt adresata", "do kogo mówi tekst, kto jest „my“, kto „oni“", "zamierzona publiczność"],
      ["Ochrona przed ramą dyskredytującą", "miejsca, które łatwo odczytać jako atak", "możliwe odczytania krytyków"]]),
    ("falsyfikacja", "Testy falsyfikacji (falsification-protocol.md, sekcja 3). W razie wątpliwości "
                     "rozstrzyga oryginał w protokole.",
     [("Test", None, 10), ("Pytanie", None, 70), ("Odpowiedź", None, 50), ("Data", None, 12)],
     [["OT-1", "Co sfalsyfikowałoby to nośne twierdzenie?"],
      ["OT-2", "Czy twierdzenie ma formę ogólną? Jeśli tak, czy brzmi „sprawdzone w N przypadkach, falsyfikowalne przez Z“?"],
      ["OT-3", "Czy dodana reguła albo poprawka zwiększa to, czego metoda zabrania?"],
      ["OT-4", "Czy wykonano ratunek ad hoc? Jeśli tak, czy sprawdzono cały system, a nie tylko poprawkę?"],
      ["OT-5", "Czy zmiana metody opiera się na jednym błędzie czy na powtarzalnym wzorze?"],
      ["OT-6", "Czy dla każdego nośnego twierdzenia jest odpowiedź na pytanie „jak to jest testowane?“, a nie tylko „na czym to się opiera?“"],
      ["OT-7", "Czy etykiety „stabilne“, „kanoniczne“, „ostateczne“ mają podane warunki falsyfikacji?"],
      ["OT-8", "Czy bramka walidacji (klucz odniesienia, zestaw przeciwny) była ustalona przed obejrzeniem danych?"],
      ["OT-9", "Czy trudność materiału testowego jest zadeklarowana i zróżnicowana (co najmniej 2 poziomy) albo wniosek zawężony?"],
      ["OT-10", "Czy bramka zawiera te same treści z przełączoną tylko badaną cechą (para minimalna)?"]]),
    ("narzedzie", "Narzędzie (bez protokołu, analogia do Leiden Declaration, rekomendacja „Disclose tool use“). Jeden wiersz na sesję "
                  "z AI. Model wpisz tak, jak podaje czat, i zaznacz skąd to wiesz. Czego nie wiesz, zostaje „nieznane“. "
                  "Copilot i darmowe czaty zwykle nie pokazują tokenów, a model może podać swoją wersję błędnie.",
     [("Data", None, 12), ("Narzędzie (platforma i agent)", None, 34), ("Model", None, 24),
      ("Skąd nazwa modelu", "model_zrodlo", 20), ("Uruchomienia kodu", None, 12), ("Czas sesji (min)", None, 12),
      ("Nakład obliczeniowy (tokeny, jeśli widoczne)", None, 24), ("Do czego użyte", None, 30), ("Uwagi", None, 30)], []),
]

# SHEETS und LISTS oben sind die polnische Fassung (tools/search.py hat dieselben Spalten wie "zrodla").
# Englisch und Deutsch: gleiche Blattnamen, gleiche Spaltenfolge, gleiche Listen je Spalte.
LISTS_BY_LANG = {
    "pl": LISTS,
    "en": {
        "rodzaj": ["primary", "secondary", "tertiary"],
        "poziom": LISTS["poziom"],
        "atrybut": ["existence", "wording", "date", "status", "count"],
        "tak_nie": ["yes", "no"],
        "znacznik": LISTS["znacznik"],
        "nauka": ["learned", "scaffolded", "not yet assessed"],
        "model_zrodlo": ["stated by chat", "entered by user", "unknown"],
    },
    "de": {
        "rodzaj": ["primär", "sekundär", "tertiär"],
        "poziom": LISTS["poziom"],
        "atrybut": ["Existenz", "Wortlaut", "Datum", "Status", "Zahl"],
        "tak_nie": ["ja", "nein"],
        "znacznik": LISTS["znacznik"],
        "nauka": ["gelernt", "Gerüst", "noch nicht beurteilt"],
        "model_zrodlo": ["laut Chat", "von der Person eingetragen", "unbekannt"],
    },
}

# je Blatt: (Hinweiszeile, Spaltenköpfe, vorausgefüllte Zeilen)
TEXTE = {
    "en": {
        "zrodla": ("Sources (source-protocol.md, sections 2, 3, 5). Before a synthesis, raise every agent-reported or "
                   "aggregator-only entry to deep-read or remove it from the load-bearing arguments.",
                   ["Source (author, title, year)", "Link or DOI", "Kind of source", "Verification level",
                    "Verified attribute", "Date of check", "Verbatim quote", "Load-bearing in the argument", "Notes"], []),
        "pochodzenie": ("Provenance (provenance-protocol.md, sections 2.1 and 3). Set the mark at first introduction and at "
                        "every rewriting. In case of doubt be careful: rather [AI] than [AI+], rather [AI+] than [H].",
                        ["Date", "Concept, claim or methodological step", "Mark", "Where introduced",
                         "Learned or scaffolded", "Notes"], []),
        "decyzje": ("Coding decisions (interpretive-frame-protocol.md, sections 2.3 and 3). For every decision: the term, "
                    "the alternatives, the reason, the name of the operation and what the operation does not give.",
                    ["Date", "Element", "Term used", "Alternatives considered", "Reason", "Operation",
                     "What the operation does not give"], []),
        "przed_publikacja": ("Before publication (writing-protocol.md, section 3, actant-self-check.md, section 2). "
                             "Six steps as a stage of their own, not as general proof-reading.",
                             ["Step", "What you check", "Against what", "Done", "Date", "Notes"],
                             [["Source re-check", "every quotation and every cited claim", "the original source, not an earlier draft"],
                              ["Artefact re-check", "every claim “this shows X”", "the artefact itself, not its view in a tool"],
                              ["Composition self-read", "the text in the version for publication", "a freshly rendered version in a format other than the editor"],
                              ["Verb audit", "verbs that assign an action or blame", "what the actor really did"],
                              ["Addressee audit", "whom the text speaks to, who is “we”, who is “they”", "the intended audience"],
                              ["Discrediting-frame inoculation", "places that are easy to read as an attack", "possible readings by critics"]]),
        "falsyfikacja": ("Falsification tests (falsification-protocol.md, section 3). In case of doubt the original in the "
                         "protocol decides.",
                         ["Test", "Question", "Answer", "Date"],
                         [["OT-1", "What would falsify this load-bearing claim?"],
                          ["OT-2", "Is the claim universal in form? If so, does it read “tested in N cases, falsifiable by Z”?"],
                          ["OT-3", "Does the added rule or patch increase what the method forbids?"],
                          ["OT-4", "Was an ad hoc save performed? If so, was the whole system tested again, not only the patch?"],
                          ["OT-5", "Does the change of method rest on one failure or on a reproducible pattern?"],
                          ["OT-6", "For every load-bearing claim, is there an answer to “how is this tested?”, not only to “what is this grounded on?”"],
                          ["OT-7", "Do the labels “stable”, “canonical”, “final” state their conditions of falsification?"],
                          ["OT-8", "Was the validation gate (reference key, flip set) fixed before the data were seen?"],
                          ["OT-9", "Is the difficulty of the test material declared and varied (at least 2 levels), or is the conclusion narrowed?"],
                          ["OT-10", "Does the gate hold the same content with only the tested property switched (minimal pair)?"]]),
        "narzedzie": ("Tool (no protocol, an analogy to the Leiden Declaration, recommendation “Disclose tool use”). One row per "
                      "session with AI. Enter the model as the chat states it and mark how you know it. What you do not know stays "
                      "“unknown”. Copilot and free chats usually do not show tokens, and a model can state its version wrongly.",
                      ["Date", "Tool (platform and agent)", "Model", "Source of the model name", "Code runs",
                       "Session time (min)", "Computational effort (tokens, if visible)", "Used for", "Notes"], []),
    },
    "de": {
        "zrodla": ("Quellen (source-protocol.md, Abschnitte 2, 3, 5). Vor einer Synthese hebe jeden Eintrag agent-reported "
                   "oder aggregator-only auf deep-read oder nimm ihn aus den tragenden Argumenten.",
                   ["Quelle (Autor, Titel, Jahr)", "Link oder DOI", "Art der Quelle", "Prüfstufe", "Geprüftes Merkmal",
                    "Datum der Prüfung", "Wörtliches Zitat", "Tragend im Argument", "Anmerkungen"], []),
        "pochodzenie": ("Herkunft (provenance-protocol.md, Abschnitte 2.1 und 3). Das Zeichen steht bei der ersten Einführung und "
                        "bei jedem Umschreiben. Im Zweifel vorsichtiger: eher [AI] als [AI+], eher [AI+] als [H].",
                        ["Datum", "Begriff, Behauptung oder Methodenschritt", "Zeichen", "Wo eingeführt",
                         "Gelernt oder Gerüst", "Anmerkungen"], []),
        "decyzje": ("Kodierentscheidungen (interpretive-frame-protocol.md, Abschnitte 2.3 und 3). Zu jeder Entscheidung: Begriff, "
                    "Alternativen, Begründung, Name der Operation und was die Operation nicht leistet.",
                    ["Datum", "Element", "Verwendeter Begriff", "Erwogene Alternativen", "Begründung", "Operation",
                     "Was die Operation nicht leistet"], []),
        "przed_publikacja": ("Vor der Veröffentlichung (writing-protocol.md, Abschnitt 3, actant-self-check.md, Abschnitt 2). "
                             "Sechs Schritte als eigene Arbeitsstufe, nicht als allgemeines Korrekturlesen.",
                             ["Schritt", "Was du prüfst", "Wogegen", "Erledigt", "Datum", "Anmerkungen"],
                             [["Prüfung der Quellen", "jedes Zitat und jede angeführte Behauptung", "die Originalquelle, nicht ein früherer Entwurf"],
                              ["Prüfung des Artefakts", "jede Behauptung „das zeigt X“", "das Artefakt selbst, nicht seine Ansicht in einem Werkzeug"],
                              ["Lektüre in anderem Format", "der Text in der Fassung für die Veröffentlichung", "eine frisch erzeugte Fassung in einem anderen Format als im Editor"],
                              ["Prüfung der Verben", "Verben, die eine Handlung oder Schuld zuschreiben", "was der Akteur wirklich getan hat"],
                              ["Prüfung der Adressaten", "zu wem der Text spricht, wer „wir“ ist, wer „sie“", "das gemeinte Publikum"],
                              ["Schutz gegen abwertende Rahmung", "Stellen, die sich leicht als Angriff lesen lassen", "mögliche Lesarten von Kritikern"]]),
        "falsyfikacja": ("Falsifikationstests (falsification-protocol.md, Abschnitt 3). Im Zweifel entscheidet das Original im "
                         "Protokoll.",
                         ["Test", "Frage", "Antwort", "Datum"],
                         [["OT-1", "Was würde diese tragende Behauptung falsifizieren?"],
                          ["OT-2", "Hat die Behauptung eine allgemeine Form? Wenn ja, lautet sie „in N Fällen geprüft, falsifizierbar durch Z“?"],
                          ["OT-3", "Vergrößert die ergänzte Regel oder Korrektur das, was die Methode verbietet?"],
                          ["OT-4", "Wurde eine Ad-hoc-Rettung vorgenommen? Wenn ja, wurde das ganze System neu geprüft, nicht nur die Korrektur?"],
                          ["OT-5", "Stützt sich die Änderung der Methode auf einen einzelnen Fehler oder auf ein wiederholbares Muster?"],
                          ["OT-6", "Gibt es zu jeder tragenden Behauptung eine Antwort auf „wie wird das geprüft?“, nicht nur auf „worauf stützt es sich?“"],
                          ["OT-7", "Nennen die Etiketten „stabil“, „kanonisch“, „endgültig“ ihre Bedingungen der Falsifikation?"],
                          ["OT-8", "Stand die Schwelle zur Validierung (Referenzschlüssel, Gegenmenge) fest, bevor die Daten gesehen wurden?"],
                          ["OT-9", "Ist die Schwierigkeit des Testmaterials erklärt und variiert (mindestens 2 Stufen), oder ist der Schluss eingeschränkt?"],
                          ["OT-10", "Enthält die Schwelle dieselben Inhalte, bei denen nur die geprüfte Eigenschaft umgeschaltet ist (Minimalpaar)?"]]),
        "narzedzie": ("Werkzeug (ohne Protokoll, Analogie zur Leiden Declaration, Empfehlung „Disclose tool use“). Eine Zeile je "
                      "Sitzung mit KI. Trage das Modell so ein, wie der Chat es angibt, und vermerke, woher du es weißt. Was du nicht "
                      "weißt, bleibt „unbekannt“. Copilot und kostenlose Chats zeigen Tokens meist nicht, und ein Modell kann seine "
                      "Version falsch angeben.",
                      ["Datum", "Werkzeug (Plattform und Agent)", "Modell", "Herkunft des Modellnamens", "Codeläufe",
                       "Sitzungsdauer (min)", "Rechenaufwand (Tokens, falls sichtbar)", "Wofür genutzt", "Anmerkungen"], []),
    },
}

WORD = {
    "pl": {"titel": "KAIWA SUITE %s, wersja %s", "version": "wersja", "entwurf": " WERSJA ROBOCZA ", "seite": "strona",
           "hinweis": "Wskazówka", "pruefen": "Do sprawdzenia", "dokument": "Tytuł dokumentu", "h1": "Nagłówek 1",
           "text": "Tekst. Zażółć gęślą jaźń.", "hinweistext": "Uwaga: wskazówka.", "pruefentext": "Do sprawdzenia.",
           "spalten": ("Fragment", "Pochodzenie", "Sprawdzenie")},
    "en": {"titel": "KAIWA SUITE %s, version %s", "version": "version", "entwurf": " DRAFT ", "seite": "page",
           "hinweis": "Note", "pruefen": "To be checked", "dokument": "Document title", "h1": "Heading 1",
           "text": "Text. The quick brown fox jumps over the lazy dog.", "hinweistext": "Note: a hint.", "pruefentext": "To be checked.",
           "spalten": ("Passage", "Provenance", "Check")},
    "de": {"titel": "KAIWA SUITE %s, Version %s", "version": "Version", "entwurf": " ENTWURF ", "seite": "Seite",
           "hinweis": "Hinweis", "pruefen": "Zu prüfen", "dokument": "Titel des Dokuments", "h1": "Überschrift 1",
           "text": "Text. Zwölf Boxkämpfer jagen Viktor quer über den großen Sylter Deich.", "hinweistext": "Hinweis: eine Anmerkung.",
           "pruefentext": "Zu prüfen.", "spalten": ("Textstelle", "Herkunft", "Prüfung")},
}


def out_path(name, lang):
    """registers.xlsx ist englisch, die anderen Sprachen tragen den Zusatz vor der Endung."""
    stamm, endung = name.rsplit(".", 1)
    return OUT_DIR / (name if lang == "en" else "%s.%s.%s" % (stamm, lang, endung))


def sheets(lang):
    """SHEETS in einer Sprache: (Blattname, Hinweis, [(Kopf, Liste, Breite)], Zeilen)."""
    if lang == "pl":
        return SHEETS
    out = []
    for name, _, cols, _ in SHEETS:
        note, heads, rows = TEXTE[lang][name]
        if len(heads) != len(cols):
            raise ValueError("%s %s: Zahl der Spalten weicht ab" % (lang, name))
        out.append((name, note, [(h, lst, width) for h, (_, lst, width) in zip(heads, cols)], rows))
    return out


def build(path=None, lang="pl"):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.worksheet.datavalidation import DataValidation
    path = path or out_path("registers.xlsx", lang)
    wb = Workbook()
    wb.properties.creator = "KAIWA (Denis Pokropski)"
    wb.properties.created = FIXED
    wb.properties.modified = FIXED
    for name, note, cols, rows in sheets(lang):
        ws = wb.create_sheet(name)
        ws.append([note])
        ws["A1"].font = Font(name=SCHRIFT, italic=True, color=GEDAEMPFT, size=10)
        ws.append([c[0] for c in cols])
        for cell in ws[2]:
            cell.font = Font(name=SCHRIFT, bold=True, color=PAPIER, size=10)
            cell.fill = PatternFill("solid", fgColor=TINTE)
            cell.border = Border(bottom=Side(style="thick", color=SIGNAL))
            cell.alignment = Alignment(wrap_text=True, vertical="top")
        for r in rows:
            ws.append(r)
        for i, (_, lst, width) in enumerate(cols):
            letter = ws.cell(row=2, column=i + 1).column_letter
            ws.column_dimensions[letter].width = width
            if lst:
                dv = DataValidation(type="list", formula1='"%s"' % ",".join(LISTS_BY_LANG[lang][lst]), allow_blank=True)
                ws.add_data_validation(dv)
                dv.add("%s3:%s500" % (letter, letter))
        for row in ws.iter_rows(min_row=3):
            for cell in row:
                cell.alignment = Alignment(wrap_text=True, vertical="top")
                cell.font = Font(name=SCHRIFT, color=TINTE, size=10)
                cell.border = Border(bottom=Side(style="thin", color=LINIE))
        ws.sheet_properties.tabColor = TINTE
        ws.freeze_panes = "A3"
    del wb["Sheet"]
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
    return path


def build_word(path=None, lang="pl"):
    """Word-Vorlage mit Formatvorlagen der KAIWA SUITE: Kopfzeile mit Produkt und Entwurfsmarke,
    Fußzeile mit Commit-Platzhalter und Seitenzahl, Absatz- und Tabellenformate in Farben und Schrift des Systems."""
    import json
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Mm, Pt, RGBColor

    path = path or out_path("kaiwa-template.docx", lang)
    w = WORD[lang]
    produkt = json.loads((ROOT / "product.json").read_text(encoding="utf-8"))
    rgb = lambda h: RGBColor.from_string(h)
    doc = Document()
    cp = doc.core_properties
    cp.author = "KAIWA (Denis Pokropski)"
    cp.title = w["titel"] % (produkt["nummer"], produkt["version"])
    cp.created = cp.modified = FIXED
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.left_margin = sec.right_margin = Mm(16)
    sec.top_margin, sec.bottom_margin = Mm(18), Mm(22)

    def schrift(style, groesse, farbe=TINTE, fett=False, versal=False):
        f = style.font
        f.name, f.size, f.bold, f.all_caps = SCHRIFT, Pt(groesse), fett, versal
        f.color.rgb = rgb(farbe)
        rpr = style.element.get_or_add_rPr()
        fonts = rpr.find(qn("w:rFonts"))
        if fonts is None:
            fonts = OxmlElement("w:rFonts")
            rpr.append(fonts)
        for k in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            fonts.set(qn(k), SCHRIFT)

    st = doc.styles
    schrift(st["Normal"], 10.5)
    st["Normal"].paragraph_format.space_after = Pt(6)
    st["Normal"].paragraph_format.line_spacing = 1.3
    schrift(st["Title"], 26, fett=True, versal=True)
    schrift(st["Heading 1"], 16, fett=True)
    schrift(st["Heading 2"], 12.5, fett=True)
    schrift(st["Heading 3"], 11, fett=False)
    schrift(st["Caption"], 8.5, farbe=GEDAEMPFT)
    for name, farbe in ((w["hinweis"], TINTE), (w["pruefen"], ENTWURF)):
        s_ = st.add_style(name, 1)
        s_.base_style = st["Normal"]
        schrift(s_, 10, farbe=farbe)
        ppr = s_.element.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear"), shd.set(qn("w:color"), "auto"), shd.set(qn("w:fill"), HINWEIS)
        ppr.append(shd)

    def feld(run, code):
        for typ, text in (("begin", None), (None, code), ("end", None)):
            if typ:
                e = OxmlElement("w:fldChar")
                e.set(qn("w:fldCharType"), typ)
            else:
                e = OxmlElement("w:instrText")
                e.set(qn("xml:space"), "preserve")
                e.text = text
            run._r.append(e)

    kopf = sec.header.paragraphs[0]
    r = kopf.add_run("%s %s" % (produkt["name"], produkt.get("suite", "")))
    r.bold, r.font.size, r.font.color.rgb = True, Pt(11), rgb(TINTE)
    r = kopf.add_run("   %s · %s %s   " % (produkt["nummer"], w["version"], produkt["version"]))
    r.font.size, r.font.color.rgb = Pt(9), rgb(GEDAEMPFT)
    if produkt["version"].startswith("0."):
        r = kopf.add_run(w["entwurf"])
        r.bold, r.font.size, r.font.color.rgb = True, Pt(8), rgb(TINTE)
        r.font.highlight_color = 7  # gelb, nächster Ton zu signal
    fuss = sec.footer.paragraphs[0]
    r = fuss.add_run("KAIWA · %s · %s %s · commit ⟨commit⟩ · %s " % (produkt["nummer"], w["version"], produkt["version"], w["seite"]))
    r.font.size, r.font.color.rgb = Pt(8), rgb(GEDAEMPFT)
    r = fuss.add_run()
    r.font.size = Pt(8)
    feld(r, "PAGE")
    fuss.alignment = WD_ALIGN_PARAGRAPH.LEFT

    doc.add_paragraph(w["dokument"], style="Title")
    doc.add_paragraph(w["h1"], style="Heading 1")
    doc.add_paragraph(w["text"], style="Normal")
    doc.add_paragraph(w["hinweistext"], style=w["hinweis"])
    doc.add_paragraph(w["pruefentext"], style=w["pruefen"])
    t = doc.add_table(rows=2, cols=3)
    for i, txt in enumerate(w["spalten"]):
        c = t.rows[0].cells[i]
        c.text = txt
        run = c.paragraphs[0].runs[0]
        run.bold, run.font.color.rgb, run.font.size = True, rgb(PAPIER), Pt(9)
        tcpr = c._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear"), shd.set(qn("w:color"), "auto"), shd.set(qn("w:fill"), TINTE)
        tcpr.append(shd)
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)
    return path


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for sprache in SPRACHEN:
        print(build(lang=sprache))
    try:
        for sprache in SPRACHEN:
            print(build_word(lang=sprache))
    except ImportError:
        print("python-docx fehlt, Word-Vorlage nicht gebaut")
