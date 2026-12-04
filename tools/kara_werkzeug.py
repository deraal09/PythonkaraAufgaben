#!/usr/bin/env python3
"""Werkzeug für die Kara-Aufgaben.

    python3 tools/kara_werkzeug.py bauen  aufgaben/02_labyrinth
    python3 tools/kara_werkzeug.py pruefen aufgaben/02_labyrinth
    python3 tools/kara_werkzeug.py alle

bauen   erzeugt <ordner>/welt.world aus <ordner>/welt.txt
pruefen führt jede <ordner>/loesung*.py in einer simulierten Welt aus und prüft,
        ob Kara am Ende vor dem Pilz steht; <ordner>/falsch*.py müssen dagegen
        scheitern (zeigt, dass eine naheliegende Strategie hier nicht reicht)

Format von welt.txt (Zeile 1: Blickrichtung, danach die Karte, y=0 ist oben):

    richtung: ost        (nord | west | sued | ost)
    #  Baum              K / k  Kara (k = Kara steht auf einem Kleeblatt)
    L  Kleeblatt         P      Pilz
    .  leeres Feld
"""
import os
import sys
import xml.etree.ElementTree as ET

# Annahme (Kara-Konvention): direction 0=Nord, 1=West, 2=Süd, 3=Ost
RICHTUNGEN = {"nord": 0, "west": 1, "sued": 2, "ost": 3}
DELTA = {0: (0, -1), 1: (-1, 0), 2: (0, 1), 3: (1, 0)}


def lies_karte(ordner):
    with open(os.path.join(ordner, "welt.txt"), encoding="utf-8") as f:
        zeilen = f.read().rstrip("\n").split("\n")
    kopf, karte = zeilen[0], zeilen[1:]
    if not kopf.startswith("richtung:"):
        raise ValueError("welt.txt: erste Zeile muss 'richtung: ...' sein")
    richtung = RICHTUNGEN[kopf.split(":", 1)[1].strip()]
    if len({len(z) for z in karte}) != 1:
        raise ValueError("welt.txt: alle Kartenzeilen müssen gleich lang sein")
    welt = {"sizex": len(karte[0]), "sizey": len(karte), "richtung": richtung,
            "baeume": set(), "pilze": set(), "blaetter": set(), "kara": None}
    for y, zeile in enumerate(karte):
        for x, c in enumerate(zeile):
            if c == "#":
                welt["baeume"].add((x, y))
            elif c == "P":
                welt["pilze"].add((x, y))
            elif c == "L":
                welt["blaetter"].add((x, y))
            elif c in "Kk":
                welt["kara"] = (x, y)
                if c == "k":
                    welt["blaetter"].add((x, y))
            elif c != ".":
                raise ValueError(f"welt.txt: unbekanntes Zeichen {c!r} bei ({x},{y})")
    if welt["kara"] is None:
        raise ValueError("welt.txt: kein Kara (K oder k) gefunden")
    return welt


def schreibe_world(welt, pfad):
    def punkte(parent, tag, felder, **extra):
        for x, y in sorted(felder, key=lambda p: (p[1], p[0])):
            ET.SubElement(parent, tag, **extra, x=str(x), y=str(y))

    wurzel = ET.Element("XmlWorld", sizex=str(welt["sizex"]), sizey=str(welt["sizey"]),
                        version="KaraX 1.0 pythonkara")
    punkte(ET.SubElement(wurzel, "XmlWallPoints"), "XmlPoint", welt["baeume"])
    punkte(ET.SubElement(wurzel, "XmlObstaclePoints"), "XmlPoint", welt["pilze"])
    punkte(ET.SubElement(wurzel, "XmlPaintedfieldPoints"), "XmlPoint", welt["blaetter"], type="0")
    karas = ET.SubElement(wurzel, "XmlKaraList")
    x, y = welt["kara"]
    ET.SubElement(karas, "XmlKara", direction=str(welt["richtung"]), name="Kara", x=str(x), y=str(y))
    ET.SubElement(wurzel, "XmlStreetList")
    ET.indent(wurzel, space="    ")
    xml = ET.tostring(wurzel, encoding="unicode", short_empty_elements=True)
    xml = xml.replace(" />", "/>")  # ElementTree schreibt <Tag />, Kara <Tag/>
    with open(pfad, "w", encoding="UTF-8", newline="\n") as f:
        f.write('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + xml + "\n")


class KaraFehler(Exception):
    pass


class SimKara:
    """Minimale Nachbildung der PythonKara-API (nur was die Aufgaben brauchen)."""

    def __init__(self, welt, max_schritte=10000):
        self.w, self.n = welt, 0
        self.x, self.y = welt["kara"]
        self.d = welt["richtung"]
        self.baeume, self.pilze, self.blaetter = set(welt["baeume"]), set(welt["pilze"]), set(welt["blaetter"])
        self.max = max_schritte

    def _feld(self, richtung):
        dx, dy = DELTA[richtung % 4]
        return ((self.x + dx) % self.w["sizex"], (self.y + dy) % self.w["sizey"])  # Welt ist ein Torus

    def _tick(self):
        self.n += 1
        if self.n > self.max:
            raise KaraFehler("Zu viele Aktionen – Endlosschleife?")

    def treeFront(self):  self._tick(); return self._feld(self.d) in self.baeume
    def treeLeft(self):   self._tick(); return self._feld(self.d + 1) in self.baeume
    def treeRight(self):  self._tick(); return self._feld(self.d - 1) in self.baeume
    def mushroomFront(self): self._tick(); return self._feld(self.d) in self.pilze
    def onLeaf(self):     self._tick(); return (self.x, self.y) in self.blaetter
    def turnLeft(self):   self._tick(); self.d = (self.d + 1) % 4
    def turnRight(self):  self._tick(); self.d = (self.d - 1) % 4
    def putLeaf(self):    self._tick(); self.blaetter.add((self.x, self.y))
    def removeLeaf(self): self._tick(); self.blaetter.discard((self.x, self.y))

    def move(self):
        self._tick()
        ziel = self._feld(self.d)
        if ziel in self.baeume:
            raise KaraFehler(f"Kara läuft gegen einen Baum bei {ziel}")
        if ziel in self.pilze:
            dahinter = (ziel[0] + DELTA[self.d][0], ziel[1] + DELTA[self.d][1])
            dahinter = (dahinter[0] % self.w["sizex"], dahinter[1] % self.w["sizey"])
            if dahinter in self.baeume or dahinter in self.pilze:
                raise KaraFehler(f"Kara kann den Pilz bei {ziel} nicht schieben")
            self.pilze.remove(ziel)
            self.pilze.add(dahinter)
        self.x, self.y = ziel


def pruefe(ordner):
    welt = lies_karte(ordner)
    dateien = sorted(f for f in os.listdir(ordner) if f.startswith("loesung") and f.endswith(".py"))
    falsche = sorted(f for f in os.listdir(ordner) if f.startswith("falsch") and f.endswith(".py"))
    if not dateien:
        raise KaraFehler("keine loesung*.py gefunden")
    aktionen = []
    for name in dateien:
        kara = SimKara(welt)
        with open(os.path.join(ordner, name), encoding="utf-8") as f:
            code = f.read()
        try:
            exec(compile(code, name, "exec"), {"kara": kara})
            ok = kara.mushroomFront()
        except KaraFehler as e:
            raise KaraFehler(f"{name}: {e}")
        if not ok:
            raise KaraFehler(f"{name}: Kara steht bei ({kara.x},{kara.y}) nicht vor dem Pilz")
        if kara.pilze != welt["pilze"]:
            raise KaraFehler(f"{name}: Der Pilz wurde verschoben")
        aktionen.append(f"{name}: {kara.n} Aktionen")
    for name in falsche:
        # Falsche Strategien dürfen die Aufgabe nicht lösen (Absturz oder Endlosschleife zählt als gescheitert).
        kara = SimKara(welt)
        with open(os.path.join(ordner, name), encoding="utf-8") as f:
            code = f.read()
        try:
            exec(compile(code, name, "exec"), {"kara": kara})
            gelöst = kara.mushroomFront()
        except KaraFehler:
            gelöst = False
        if gelöst:
            raise KaraFehler(f"{name} löst die Aufgabe, obwohl sie scheitern soll")
        aktionen.append(f"{name}: scheitert wie erwartet")
    return ", ".join(aktionen)


def aufgaben_ordner():
    basis = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "aufgaben")
    return sorted(os.path.join(basis, d) for d in os.listdir(basis)
                  if os.path.exists(os.path.join(basis, d, "welt.txt")))


def main(argv):
    if len(argv) < 2 or argv[1] not in ("bauen", "pruefen", "alle"):
        print(__doc__)
        return 2
    ordner = aufgaben_ordner() if argv[1] == "alle" else [argv[2]]
    fehler = 0
    for o in ordner:
        try:
            if argv[1] in ("bauen", "alle"):
                schreibe_world(lies_karte(o), os.path.join(o, "welt.world"))
                print(f"gebaut:  {o}/welt.world")
            if argv[1] in ("pruefen", "alle"):
                print(f"ok:      {o} ({pruefe(o)})")
        except (KaraFehler, ValueError, OSError) as e:
            fehler += 1
            print(f"FEHLER:  {o}: {e}")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
