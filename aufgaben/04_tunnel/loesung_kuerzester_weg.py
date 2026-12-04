# Stufe 2: Erst die GANZE Welt erkunden und dabei eine Karte bauen, dann auf dem
# kürzesten Weg zum Pilz laufen.
#
# Warum nicht schon beim ersten Fund laufen? Die Tiefensuche findet irgendeinen Weg,
# und der ist oft ein riesiger Umweg. Abkürzungen (Schleifen, Tunnel) kennt Kara erst,
# wenn sie alles erkundet hat.
#
# Koordinaten sind relativ zum Start: Eingang = (0, 0), Blickrichtung am Start = Ost.
# Weil die Welt ein Torus ist, rechnet Kara modulo BREITE (Tunnel = Umbruch).

BREITE = 21
RICHTUNG = [(1, 0), (0, -1), (-1, 0), (0, 1)]    # Ost, Nord, West, Süd (linksherum)

x = 0
y = 0
blick = 0                    # Index in RICHTUNG
nachbarn = {}                # Feld -> Felder, zwischen denen Kara schon gelaufen ist
pilz_davor = None            # Feld, von dem aus der Pilz direkt vor Kara steht
pilz_blick = 0


def drehe_links():
    global blick
    kara.turnLeft()
    blick = (blick + 1) % 4


def vorwaerts():
    global x, y
    alt = (x, y)
    kara.move()
    x = (x + RICHTUNG[blick][0]) % BREITE
    y = (y + RICHTUNG[blick][1]) % BREITE
    neu = (x, y)
    nachbarn.setdefault(alt, [])
    nachbarn.setdefault(neu, [])
    if neu not in nachbarn[alt]:
        nachbarn[alt].append(neu)
    if alt not in nachbarn[neu]:
        nachbarn[neu].append(alt)


def erkunde():
    global pilz_davor, pilz_blick
    if not kara.onLeaf():
        kara.putLeaf()
    nachbarn.setdefault((x, y), [])
    for i in range(4):
        if kara.mushroomFront():
            # Pilz merken, aber NICHT hineinlaufen (sonst würde Kara ihn schieben)
            pilz_davor = (x, y)
            pilz_blick = blick
        elif not kara.treeFront():
            vorwaerts()
            if not kara.onLeaf():
                erkunde()
            drehe_links()
            drehe_links()
            vorwaerts()
            drehe_links()
            drehe_links()
        drehe_links()


def kuerzester_weg(start, ziel):
    # Breitensuche auf der selbst gezeichneten Karte
    vorgaenger = {start: None}
    warteschlange = [start]
    i = 0
    while i < len(warteschlange):
        feld = warteschlange[i]
        i = i + 1
        for n in nachbarn[feld]:
            if n not in vorgaenger:
                vorgaenger[n] = feld
                warteschlange.append(n)
    weg = []
    feld = ziel
    while feld is not None:
        weg.insert(0, feld)
        feld = vorgaenger[feld]
    return weg


def schritt(vonx, vony, nachx, nachy):
    # Richtungsindex für einen Schritt; Umbruch am Rand berücksichtigen
    dx = (nachx - vonx + BREITE // 2) % BREITE - BREITE // 2
    dy = (nachy - vony + BREITE // 2) % BREITE - BREITE // 2
    return RICHTUNG.index((dx, dy))


erkunde()                                     # alles erkunden, Kara endet am Eingang
weg = kuerzester_weg((x, y), pilz_davor)      # kürzester Weg zum Pilz
for feld in weg[1:]:
    ziel = schritt(x, y, feld[0], feld[1])
    while blick != ziel:
        drehe_links()
    vorwaerts()
while blick != pilz_blick:                    # zum Pilz hindrehen
    drehe_links()
