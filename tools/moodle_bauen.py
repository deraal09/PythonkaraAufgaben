#!/usr/bin/env python3
"""Erzeugt aus aufgabe.html die Moodle-Fassung aufgabe_moodle.html.

    python3 tools/moodle_bauen.py aufgaben/03_inseln
    python3 tools/moodle_bauen.py alle

- Bilder (<img src="welt.png">) werden als Base64-Daten eingebettet, die Datei ist
  dadurch eigenständig und lässt sich im Moodle-Editor in der HTML-Ansicht einfügen.
- Geprüft wird: Tags sauber verschachtelt, keine Elemente, die Moodle beim Speichern
  entfernt (style, script, details), jedes Bild vorhanden und mit alt-Text.
"""
import base64
import mimetypes
import os
import re
import sys
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kara_werkzeug as kw  # noqa: E402

LEER = {"img", "br", "hr", "meta", "link", "input"}
VERBOTEN = {"style", "script", "details", "summary", "iframe", "form"}


class Pruefer(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stapel, self.fehler, self.bilder = [], [], []

    def handle_starttag(self, tag, attrs):
        if tag in VERBOTEN:
            self.fehler.append(f"Zeile {self.getpos()[0]}: <{tag}> wird von Moodle ggf. entfernt")
        if tag == "img":
            a = dict(attrs)
            self.bilder.append(a.get("src", ""))
            if not a.get("alt"):
                self.fehler.append(f"Zeile {self.getpos()[0]}: <img> ohne alt-Text")
        if tag not in LEER:
            self.stapel.append((tag, self.getpos()[0]))

    def handle_endtag(self, tag):
        if tag in LEER:
            return
        if not self.stapel or self.stapel[-1][0] != tag:
            offen = self.stapel[-1] if self.stapel else None
            self.fehler.append(f"Zeile {self.getpos()[0]}: </{tag}> passt nicht zu {offen}")
            return
        self.stapel.pop()


def bauen(ordner):
    quelle = os.path.join(ordner, "aufgabe.html")
    with open(quelle, encoding="utf-8") as f:
        html = f.read()
    p = Pruefer()
    p.feed(html)
    fehler = list(p.fehler) + [f"<{t}> aus Zeile {z} nicht geschlossen" for t, z in p.stapel]

    def einbetten(m):
        pfad = os.path.join(ordner, m.group(1))
        if not os.path.exists(pfad):
            fehler.append(f"Bild fehlt: {m.group(1)}")
            return m.group(0)
        typ = mimetypes.guess_type(pfad)[0] or "image/png"
        with open(pfad, "rb") as f:
            return f'src="data:{typ};base64,' + base64.b64encode(f.read()).decode("ascii") + '"'

    html = re.sub(r'src="([^"]+\.(?:png|jpg|jpeg|gif))"', einbetten, html)
    if fehler:
        raise ValueError("; ".join(fehler))
    if 'href="#"' in html:
        print(f"WARNUNG: {ordner}: Platzhalter-Link href=\"#\" ist noch nicht ersetzt")
    ziel = os.path.join(ordner, "aufgabe_moodle.html")
    with open(ziel, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    return ziel, len(p.bilder), len(html)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    ordner = kw.aufgaben_ordner() if argv[1] == "alle" else [argv[1]]
    fehler = 0
    for o in ordner:
        try:
            ziel, n, groesse = bauen(o)
            print(f"ok:      {ziel} ({n} Bild(er), {groesse // 1024} KB)")
        except (ValueError, OSError) as e:
            fehler += 1
            print(f"FEHLER:  {o}: {e}")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
