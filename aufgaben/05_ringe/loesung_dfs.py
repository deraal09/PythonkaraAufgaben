# Alternative ohne die Ring-Struktur auszunutzen: die allgemeine Tiefensuche aus Aufgabe 3.
# Sie löst auch diese Welt, braucht aber ein Vielfaches an Schritten.

# Tiefensuche mit Kleeblättern als Brotkrumen:
# Ein Feld mit Kleeblatt ist schon besucht. Kara probiert von jedem Feld aus
# alle vier Richtungen. Führt ein Weg nicht zum Pilz, geht Kara zurück.

def suche():
    # Der Eingang hat schon ein Kleeblatt – auf einem Kleeblatt kann man keins ablegen.
    if not kara.onLeaf():
        kara.putLeaf()
    for i in range(4):
        if kara.mushroomFront():
            return True
        if not kara.treeFront():
            kara.move()
            if not kara.onLeaf():          # neues Feld: dort weitersuchen
                if suche():
                    return True
            # Sackgasse oder schon besucht: ein Feld zurück, Blickrichtung wie vorher
            kara.turnLeft()
            kara.turnLeft()
            kara.move()
            kara.turnLeft()
            kara.turnLeft()
        kara.turnLeft()
    return False

suche()
