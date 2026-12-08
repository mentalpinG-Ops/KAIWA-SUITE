"""Release-ZIPs fuer KAIWA SUITE: ein ZIP je Anbieter und Sprache, dazu die Pakete Skill, Plugin und Projekt-Set.

Teil des Pakets KAIWA (Denis Pokropski, student, Uniwersytet Wroclawski, kontakt zob. strone pakietu https://mentalping-ops.github.io/KAIWA-SUITE/index.pl.html). Wersja robocza, nie wydana.

Der Dateisatz steht in release/sets.json (einzige Quelle, auch fuer die Paketseite). Gebaut wird aus dem Git-Baum eines
Commits (Vorgabe HEAD), so nimmt ein Release nie unversionierte Dateien mit. Gleicher Commit ergibt gleiche Bytes.

Sprachen (X1 08.12.2026): jedes Paket entsteht in en, pl und de. Die Sprache waehlt die Quelle, nicht den Namen im ZIP:
gibt es X.<sprache>.<endung>, liegt dessen Inhalt auch als X.<endung> im ZIP. Dateien ohne Zusatz sind englisch.

Aufruf (aus dem Repo, Python 3.8 oder neuer, nur Standardbibliothek):
  python -I tools/release.py bauen [--stand <Commit>] [--ausgabe dist/release]   baut ZIPs, SHA256SUMS.txt, release-manifest.json
  python -I tools/release.py pruefen [--stand <Commit>]                          baut zweimal und vergleicht, prueft Inhalt
  python -I tools/release.py bauen --arbeitsbaum                                 liest die Dateien von der Platte (fuer Tests)
Ausgang 0 = in Ordnung, 1 = Befund, 2 = Aufruf oder Umgebung falsch.
"""
import argparse
import hashlib
import io
import json
import re
import subprocess
import sys
import time
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ANBIETER = ("copilot", "gemini", "chatgpt", "claude", "any")
PAKETE = ("copilot-skill", "copilot-plugin", "chatgpt-plugin", "chatgpt-project-kit", "gemini-skill")
SPRACHEN = ("en", "pl", "de")
# Diese polnischen Dateien laden die Anweisungen an die Assistenten beim Namen. Sie bleiben in jedem Sprachpaket.
POLNISCH_IMMER = ("3-templates/", "1-start/context.pl.md", "4-without-ai/README.pl.md")
FEST = 1767225600  # 2026-01-01 00:00:00 UTC, Zeitstempel im Arbeitsbaum-Modus
PLATZHALTER = "⟨commit⟩"
STUMM = ("__pycache__/", ".pyc")


class Quelle:
    """Dateien eines Git-Commits oder des Arbeitsbaums."""

    def __init__(self, stand=None):
        self.stand = stand
        if stand:
            self.paths = self._git("ls-tree", "-r", "--name-only", stand).decode("utf-8").split("\n")
            self.paths = [p for p in self.paths if p]
            self.zeit = int(self._git("show", "-s", "--format=%ct", stand).decode().strip())
            self.hash = self._git("rev-parse", "--short=7", stand).decode().strip()
        else:
            pfade = []
            for p in sorted(ROOT.rglob("*")):
                if not p.is_file():
                    continue
                rel = p.relative_to(ROOT).as_posix()
                if rel.startswith((".git/", "dist/")) or any(s in rel for s in STUMM):
                    continue
                pfade.append(rel)
            self.paths = pfade
            self.zeit = FEST
            self.hash = "arbeitsbaum"
        self.set = set(self.paths)

    @staticmethod
    def _git(*args):
        r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True)
        if r.returncode != 0:
            raise RuntimeError("git " + " ".join(args) + ": " + r.stderr.decode("utf-8", "replace").strip())
        return r.stdout

    def lies(self, pfad):
        if self.stand:
            return self._git("cat-file", "blob", self.stand + ":" + pfad)
        return (ROOT / pfad).read_bytes()

    def unter(self, praefix):
        return sorted(p for p in self.paths if p.startswith(praefix) and not any(s in p for s in STUMM))


def zeitstempel(sekunden):
    t = time.gmtime(max(sekunden, 315532800))  # ZIP kennt nichts vor 1980
    return (t.tm_year, t.tm_mon, t.tm_mday, t.tm_hour, t.tm_min, t.tm_sec - t.tm_sec % 2)


def sets(q):
    return json.loads(q.lies("release/sets.json").decode("utf-8"))


def version(q):
    return json.loads(q.lies("product.json").decode("utf-8"))["version"]


def teile(pfad):
    """('a/setup.pl.md') -> ('a/setup.md', 'pl'), ohne Sprachzusatz -> (pfad, None)."""
    m = re.match(r"^(.*)\.(en|pl|de)(\.[A-Za-z0-9]+)$", pfad)
    return (m.group(1) + m.group(3), m.group(2)) if m else (pfad, None)


def variante(pfad, sprache):
    basis, punkt, endung = pfad.rpartition(".")
    return "%s.%s.%s" % (basis, sprache, endung) if punkt else None


def quelle_fuer(q, pfad, sprache):
    v = variante(pfad, sprache)
    return v if v in q.set else pfad


def sprachsatz(q, pfade, sprache):
    """Name im ZIP -> Quelldatei fuer eine Sprache."""
    out = {}
    for p in pfade:
        basis, eigene = teile(p)
        if eigene is None:
            quelle = quelle_fuer(q, p, sprache)
            out[p] = quelle
            out[quelle] = quelle  # Verweise auf den Namen mit Sprachzusatz bleiben gueltig
        elif (eigene == "pl" and p.startswith(POLNISCH_IMMER)) or (eigene == sprache and basis not in q.set):
            out[p] = p
    return dict(sorted(out.items()))


def dateisatz(q, s, anbieter):
    """Pfade eines Anbieters ueber alle Sprachen: immer + Eintraege des Anbieters + Eintraege ohne Anbieter, ohne Ausschluss."""
    aus = set(s.get("ausschluss", []))
    out = set()
    muster = list(s["immer"]) + [e["p"] for e in s["eintraege"] if e["v"] in (anbieter, "any")]
    for m in muster:
        for p in ([m.replace("{lang}", l) for l in SPRACHEN] if "{lang}" in m else [m]):
            if p.endswith("/"):
                out.update(q.unter(p))
            elif p in q.set:
                out.add(p)
    out.update(v for p in list(out) for v in (variante(p, l) for l in SPRACHEN) if v in q.set)
    return sorted(out - aus)


INHALT = {
    "en": ("# KAIWA SUITE: package for {name}",
           "This ZIP holds only the files for {name}, the files without vendor, the licences and the scripts. README.md describes the whole package, the folders of the other vendors are in the repository {repo}.",
           "Start with: {start}",
           "Version: {ver}, commit {stand}.",
           "Tests: python tools/test_package.py (skips parts not in this package).",
           "tools/pdf.py and tools/logo_status.py need files from design/ that are only in the full package.",
           "Files with .pl in the name that you did not expect are loaded by the instructions of the assistants, so they are part of every language package.",
           "Files without this file: {zahl}"),
    "pl": ("# KAIWA SUITE: pakiet dla {name}",
           "Ten plik ZIP zawiera tylko pliki dla dostawcy {name}, pliki bez dostawcy, licencje i skrypty. README.md opisuje cały pakiet, foldery innych dostawców są w repozytorium {repo}.",
           "Zacznij od: {start}",
           "Wersja: {ver}, commit {stand}.",
           "Testy: python tools/test_package.py (pomija części, których nie ma w tym pakiecie).",
           "tools/pdf.py i tools/logo_status.py potrzebują plików z design/, które są tylko w pełnym pakiecie.",
           "Pliki z .pl w nazwie ładują instrukcje asystentów, dlatego są w każdym pakiecie językowym.",
           "Liczba plików bez tego pliku: {zahl}"),
    "de": ("# KAIWA SUITE: Paket für {name}",
           "Dieses ZIP enthält nur die Dateien für {name}, die Dateien ohne Anbieter, die Lizenzen und die Skripte. README.md beschreibt das ganze Paket, die Ordner der anderen Anbieter liegen im Repository {repo}.",
           "Beginne mit: {start}",
           "Version: {ver}, Commit {stand}.",
           "Tests: python tools/test_package.py (überspringt Teile, die nicht in diesem Paket sind).",
           "tools/pdf.py und tools/logo_status.py brauchen Dateien aus design/, die nur im vollständigen Paket liegen.",
           "Dateien mit .pl im Namen laden die Anweisungen an die Assistenten, deshalb liegen sie in jedem Sprachpaket.",
           "Zahl der Dateien ohne diese Datei: {zahl}"),
}
OHNE_ANBIETER = {"en": "no vendor", "pl": "bez dostawcy", "de": "ohne Anbieter"}


def contents(anbieter, files, ver, stand, sprache):
    start = {"copilot": "1-start/setup.%s.md" % sprache, "any": "4-without-ai/README.md"}.get(
        anbieter, "2-agents/%s/setup.%s.md" % (anbieter, sprache))
    name = {"copilot": "Microsoft 365 Copilot", "gemini": "Google Gemini", "chatgpt": "ChatGPT", "claude": "Claude",
            "any": OHNE_ANBIETER[sprache]}[anbieter]
    werte = dict(name=name, repo="https://github.com/mentalpinG-Ops/KAIWA-SUITE", start=start, ver=ver, stand=stand, zahl=len(files))
    return "\n\n".join(z.format(**werte) for z in INHALT[sprache]) + "\n\n" + "".join("- `%s`\n" % p for p in files)


def zip_bytes(eintraege, zeit):
    """eintraege: Liste (Name im ZIP, Bytes), schon in Reihenfolge. Feste Zeit, feste Attribute."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, data in eintraege:
            zi = zipfile.ZipInfo(name, zeitstempel(zeit))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            zi.create_system = 3
            z.writestr(zi, data)
    return buf.getvalue()


def zip_bytes_mit_ordnern(eintraege, zeit):
    """Nur fuer gemini-skill (X1 26.11.2026): Form einer Datei, die sich hochladen liess, Soll-Liste in
    release/gemini-skill-struktur.json. Unkomprimiert, Erzeugersystem 0, benoetigte Version 1.0, vor der ersten Datei
    eines Ordners ein Ordnereintrag, Reihenfolge wie uebergeben, ein Zeitstempel. Welche dieser Eigenschaften fuer den
    Upload noetig ist, ist nicht belegt."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        ordner = set()

        def schreibe(name, data):
            zi = zipfile.ZipInfo(name, zeitstempel(zeit))
            zi.compress_type = zipfile.ZIP_STORED
            zi.create_system = 0
            zi.create_version = 20
            zi.extract_version = 10
            z.writestr(zi, data)
            zi.external_attr = 0x10 if name.endswith("/") else 0  # erst jetzt: zipfile setzt beim Schreiben Unix-Rechte

        for name, data in eintraege:
            teile = name.split("/")[:-1]
            for n in range(1, len(teile) + 1):
                pfad = "/".join(teile[:n]) + "/"
                if pfad not in ordner:
                    ordner.add(pfad)
                    schreibe(pfad, b"")
            schreibe(name, data)
    return buf.getvalue()


def anbieter_zip(q, s, anbieter, ver, sprache):
    satz = sprachsatz(q, dateisatz(q, s, anbieter), sprache)
    wurzel = "KAIWA-SUITE-%s/" % anbieter
    eintr = []
    for ziel, quelle in satz.items():
        data = q.lies(quelle)
        if quelle.startswith("1-start/first-contact") and PLATZHALTER.encode("utf-8") in data:
            data = data.replace(PLATZHALTER.encode("utf-8"), q.hash.encode("utf-8"))
        eintr.append((wurzel + ziel, data))
    eintr.append((wurzel + "ZIP-CONTENTS.md", contents(anbieter, list(satz), ver, q.hash, sprache).encode("utf-8")))
    eintr.sort(key=lambda e: e[0])
    return zip_bytes(eintr, q.zeit), len(satz) + 1


def paket_zip(q, paket, sprache):
    eintr = []
    for ziel, quelle in paket["dateien"]:
        if isinstance(quelle, dict):
            kopf = json.loads(q.lies(quelle["kopf"]).decode("utf-8"))[quelle["name"]]
            body = q.lies(quelle["koerper"]).decode("utf-8")
            text = "---\nname: %s\ndescription: %s\n---\n\n%s" % (kopf["name"], json.dumps(kopf["description"], ensure_ascii=False), body)
            data = text.encode("utf-8")
        else:
            data = q.lies(quelle_fuer(q, quelle, sprache))
        eintr.append((ziel, data))
    if paket.get("form") == "mit-ordnern":
        return zip_bytes_mit_ordnern(eintr, q.zeit), len(eintr)
    eintr.sort(key=lambda e: e[0])
    return zip_bytes(eintr, q.zeit), len(eintr)


def baue(q, ausgabe):
    s = sets(q)
    ver = version(q)
    ausgabe.mkdir(parents=True, exist_ok=True)
    dateien = []
    for sprache in SPRACHEN:
        for a in ANBIETER:
            daten, n = anbieter_zip(q, s, a, ver, sprache)
            dateien.append(("KAIWA-SUITE-%s" % a, sprache, daten, n))
        for key in PAKETE:
            daten, n = paket_zip(q, s["pakete"][key], sprache)
            dateien.append((s["pakete"][key]["zip"], sprache, daten, n))
    summen, manifest = [], []
    for basis, sprache, daten, n in dateien:
        for name in ("%s-%s-%s.zip" % (basis, sprache, ver), "%s-%s.zip" % (basis, sprache)):
            (ausgabe / name).write_bytes(daten)
            h = hashlib.sha256(daten).hexdigest()
            summen.append("%s  %s" % (h, name))
            manifest.append({"name": name, "sprache": sprache, "bytes": len(daten), "sha256": h, "dateien": n})
    (ausgabe / "SHA256SUMS.txt").write_text("\n".join(summen) + "\n", encoding="utf-8", newline="\n")
    m = {"produkt": "KAIWA SUITE", "version": ver, "commit": q.hash, "stand": "robocza / draft", "dateien": manifest}
    (ausgabe / "release-manifest.json").write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return m


def pruefe(q, ausgabe):
    """Baut zweimal (gleiche Bytes), vergleicht jeden ZIP-Inhalt mit der Quelle und die Zahlen mit dem Manifest."""
    befunde = []
    s = sets(q)
    ver = version(q)
    zweit = ausgabe.parent / (ausgabe.name + "-2")
    m1 = baue(q, ausgabe)
    m2 = baue(q, zweit)
    if m1 != m2:
        befunde.append("zwei Bauten ergeben verschiedene Pruefsummen")
    for e in m1["dateien"]:
        z = zipfile.ZipFile(ausgabe / e["name"])
        namen = z.namelist()
        dateinamen = [n for n in namen if not n.endswith("/")]  # Ordnereintraege zaehlen nicht (nur gemini-skill)
        if len(dateinamen) != e["dateien"]:
            befunde.append("%s: %d Dateien, Manifest nennt %d" % (e["name"], len(dateinamen), e["dateien"]))
        if len(set(namen)) != len(namen):
            befunde.append(e["name"] + ": doppelter Eintrag")
        if z.testzip() is not None:
            befunde.append(e["name"] + ": beschaedigt")
    for sprache in SPRACHEN:
        for a in ANBIETER:
            z = zipfile.ZipFile(ausgabe / ("KAIWA-SUITE-%s-%s-%s.zip" % (a, sprache, ver)))
            satz = sprachsatz(q, dateisatz(q, s, a), sprache)
            wurzel = "KAIWA-SUITE-%s/" % a
            erwartet = set(wurzel + p for p in satz) | {wurzel + "ZIP-CONTENTS.md"}
            if set(z.namelist()) != erwartet:
                befunde.append("%s %s: Dateimenge weicht vom Satz ab: %s" % (a, sprache, sorted(set(z.namelist()) ^ erwartet)[:5]))
                continue
            for ziel, quelle in satz.items():
                if not quelle.startswith("1-start/first-contact") and z.read(wurzel + ziel) != q.lies(quelle):
                    befunde.append("%s %s: %s weicht von der Quelle ab" % (a, sprache, ziel))
    return befunde, m1


def main(argv=None):
    ap = argparse.ArgumentParser(description="KAIWA SUITE: Release-ZIPs bauen und pruefen")
    ap.add_argument("befehl", choices=("bauen", "pruefen"))
    ap.add_argument("--stand", default="HEAD", help="Commit, aus dem gebaut wird (Vorgabe HEAD)")
    ap.add_argument("--arbeitsbaum", action="store_true", help="Dateien von der Platte lesen statt aus Git")
    ap.add_argument("--ausgabe", default="dist/release")
    a = ap.parse_args(argv)
    ausgabe = Path(a.ausgabe)
    if not ausgabe.is_absolute():
        ausgabe = ROOT / ausgabe
    try:
        q = Quelle(None if a.arbeitsbaum else a.stand)
        if a.befehl == "bauen":
            m = baue(q, ausgabe)
            for e in m["dateien"]:
                print("%-52s %9d Byte %3d Dateien  %s" % (e["name"], e["bytes"], e["dateien"], e["sha256"][:12]))
            print("Version %s, Commit %s, Ausgabe %s" % (m["version"], m["commit"], ausgabe))
            return 0
        befunde, m = pruefe(q, ausgabe)
        for b in befunde:
            print("BEFUND:", b)
        print("%d Befunde, %d ZIP-Dateien, Version %s, Commit %s" % (len(befunde), len(m["dateien"]), m["version"], m["commit"]))
        return 1 if befunde else 0
    except (RuntimeError, OSError, KeyError, ValueError) as e:
        print("Fehler:", e)
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
