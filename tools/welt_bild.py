#!/usr/bin/env python3
"""Zeichnet aus <ordner>/welt.txt das Bild <ordner>/welt.png (Kara-Stil, mit Legende).

    python3 tools/welt_bild.py aufgaben/03_inseln
    python3 tools/welt_bild.py alle

Das ist KEIN Screenshot aus Kara, sondern eine nachgezeichnete Darstellung der Welt
(Bäume, Kleeblatt, Pilz, Kara). Sie dient als Abbildung in den Aufgabentexten.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kara_werkzeug as kw  # noqa: E402

ZELLE = 48          # Pixel pro Feld im fertigen Bild
SS = 4              # Supersampling für glatte Kanten
RAND = 12
LEGENDE_H = 64

HINTERGRUND = (244, 246, 232)
GITTER = (214, 219, 190)
KRONE = (46, 125, 50)
KRONE_HELL = (102, 187, 106)
STAMM = (109, 76, 65)
KLEE = (67, 160, 71)
TUNNEL = (255, 224, 178)
PILZ_HUT = (211, 47, 47)
PILZ_STIEL = (250, 245, 230)
KARA_KOERPER = (229, 57, 53)
SCHWARZ = (33, 33, 33)
TEXT = (36, 50, 71)


def schrift(groesse):
    for pfad in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                 "/usr/share/fonts/dejavu/DejaVuSans.ttf"):
        if os.path.exists(pfad):
            return ImageFont.truetype(pfad, groesse)
    return ImageFont.load_default()


def baum(d, x, y, c):
    d.rectangle([x + .43 * c, y + .62 * c, x + .57 * c, y + .92 * c], fill=STAMM)
    d.ellipse([x + .10 * c, y + .06 * c, x + .90 * c, y + .72 * c], fill=KRONE)
    d.ellipse([x + .22 * c, y + .14 * c, x + .50 * c, y + .38 * c], fill=KRONE_HELL)


def kleeblatt(d, x, y, c, gross=False):
    """gross=True: Blätter reichen bis an den Feldrand (wenn Kara darauf steht)."""
    f = 1.45 if gross else 1.0
    cx, cy, r = x + .5 * c, y + .5 * c, .19 * c * f
    for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        mx, my = cx + dx * .17 * c * f, cy + dy * .17 * c * f
        d.ellipse([mx - r, my - r, mx + r, my + r], fill=KLEE)
    d.line([cx, cy, cx + .18 * c * f, cy + .36 * c * f], fill=(46, 125, 50), width=int(.06 * c))


def pilz(d, x, y, c):
    d.rectangle([x + .38 * c, y + .52 * c, x + .62 * c, y + .88 * c], fill=PILZ_STIEL, outline=(180, 170, 150))
    d.pieslice([x + .10 * c, y + .12 * c, x + .90 * c, y + .92 * c], 180, 360, fill=PILZ_HUT)
    d.rectangle([x + .10 * c, y + .50 * c, x + .90 * c, y + .56 * c], fill=PILZ_HUT)
    for dx, dy, r in ((.30, .34, .07), (.52, .26, .06), (.68, .40, .06)):
        d.ellipse([x + (dx - r) * c, y + (dy - r) * c, x + (dx + r) * c, y + (dy + r) * c], fill="white")


def kara(d, x, y, c, richtung):
    """Marienkäfer; richtung 0=Nord, 1=West, 2=Süd, 3=Ost (Kara-Konvention)."""
    vx, vy = {0: (0, -1), 1: (-1, 0), 2: (0, 1), 3: (1, 0)}[richtung]
    cx, cy = x + .5 * c, y + .5 * c
    px, py = -vy, vx  # quer zur Blickrichtung

    def p(laengs, quer):
        return cx + (vx * laengs + px * quer) * c, cy + (vy * laengs + py * quer) * c

    def kreis(laengs, quer, r, farbe):
        mx, my = p(laengs, quer)
        d.ellipse([mx - r * c, my - r * c, mx + r * c, my + r * c], fill=farbe)

    for quer in (-.2, 0, .2):                      # Beinchen
        for seite in (-1, 1):
            d.line([p(quer, seite * .18), p(quer, seite * .38)], fill=SCHWARZ, width=int(.05 * c))
    for l in (-.04, 0.0):                          # Körper (zwei Kreise ergeben ein Oval)
        for q in (-.12, .12):
            kreis(l, q, .22, KARA_KOERPER)
    kreis(-.04, 0, .26, KARA_KOERPER)
    d.line([p(-.30, 0), p(.20, 0)], fill=SCHWARZ, width=int(.04 * c))   # Flügelnaht
    for l, q in ((-.12, -.12), (-.12, .12), (.06, -.10), (.06, .10)):
        kreis(l, q, .045, SCHWARZ)
    kreis(.27, 0, .13, SCHWARZ)                    # Kopf zeigt in Blickrichtung
    for q in (-.06, .06):
        kreis(.31, q, .03, "white")


def zeichne(welt, ziel):
    n_x, n_y = welt["sizex"], welt["sizey"]
    c = ZELLE * SS
    breite = n_x * c + 2 * RAND * SS
    hoehe = n_y * c + 2 * RAND * SS + LEGENDE_H * SS
    bild = Image.new("RGB", (breite, hoehe), "white")
    d = ImageDraw.Draw(bild)
    ox = oy = RAND * SS
    d.rectangle([ox, oy, ox + n_x * c, oy + n_y * c], fill=HINTERGRUND)
    for i in range(n_x + 1):
        d.line([ox + i * c, oy, ox + i * c, oy + n_y * c], fill=GITTER, width=SS)
    for j in range(n_y + 1):
        d.line([ox, oy + j * c, ox + n_x * c, oy + j * c], fill=GITTER, width=SS)
    # Tunnel: freie Randfelder (die Welt ist ein Torus, man kommt gegenüber wieder heraus)
    tunnel = [(x, y) for x in range(n_x) for y in range(n_y)
              if (x in (0, n_x - 1) or y in (0, n_y - 1))
              and (x, y) not in welt["baeume"]]
    for (x, y) in tunnel:
        d.rectangle([ox + x * c + SS, oy + y * c + SS, ox + (x + 1) * c - SS, oy + (y + 1) * c - SS], fill=TUNNEL)
    for (x, y) in welt["baeume"]:
        baum(d, ox + x * c, oy + y * c, c)
    for (x, y) in welt["blaetter"]:
        kleeblatt(d, ox + x * c, oy + y * c, c, gross=(x, y) == welt["kara"])
    for (x, y) in welt["pilze"]:
        pilz(d, ox + x * c, oy + y * c, c)
    x, y = welt["kara"]
    if (x, y) in welt["blaetter"]:      # Kara kleiner, damit das Kleeblatt darunter sichtbar bleibt
        k = c * .6
        kara(d, ox + x * c + (c - k) / 2, oy + y * c + (c - k) / 2, k, welt["richtung"])
    else:
        kara(d, ox + x * c, oy + y * c, c, welt["richtung"])

    # Legende
    ly = oy + n_y * c + 14 * SS
    f = schrift(15 * SS)
    cl = 32 * SS
    sx = ox
    for name, zeichner in (("Kara", lambda dd, xx, yy: kara(dd, xx, yy, cl, welt["richtung"])),
                           ("Baum", lambda dd, xx, yy: baum(dd, xx, yy, cl)),
                           ("Kleeblatt", lambda dd, xx, yy: kleeblatt(dd, xx, yy, cl)),
                           ("Pilz", lambda dd, xx, yy: pilz(dd, xx, yy, cl)),
                           ("Tunnel", lambda dd, xx, yy: dd.rectangle([xx + 4 * SS, yy + 4 * SS, xx + cl - 4 * SS, yy + cl - 4 * SS], fill=TUNNEL, outline=GITTER))):
        if name == "Tunnel" and not tunnel:
            continue
        if name == "Pilz" and not welt["pilze"]:
            continue
        zeichner(d, sx, ly)
        d.text((sx + cl + 6 * SS, ly + cl / 2), name, font=f, fill=TEXT, anchor="lm")
        sx += cl + 6 * SS + d.textlength(name, font=f) + 22 * SS
    bild = bild.resize((breite // SS, hoehe // SS), Image.LANCZOS)
    bild.save(ziel, optimize=True)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    ordner = kw.aufgaben_ordner() if argv[1] == "alle" else [argv[1]]
    for o in ordner:
        zeichne(kw.lies_karte(o), os.path.join(o, "welt.png"))
        print(f"gezeichnet: {o}/welt.png")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
