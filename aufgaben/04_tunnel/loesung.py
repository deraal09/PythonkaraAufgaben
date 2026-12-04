# Stufe 1: Tiefensuche mit Kleeblättern als Brotkrumen (wie in Aufgabe 3).
# Tunnel brauchen keine Sonderbehandlung: Kara läuft einfach weiter und erscheint
# auf der gegenüberliegenden Seite. Dort gilt dieselbe Regel: Kleeblatt = schon besucht.

def suche():
    if not kara.onLeaf():
        kara.putLeaf()
    for i in range(4):
        if kara.mushroomFront():
            return True
        if not kara.treeFront():
            kara.move()
            if not kara.onLeaf():
                if suche():
                    return True
            kara.turnLeft()
            kara.turnLeft()
            kara.move()
            kara.turnLeft()
            kara.turnLeft()
        kara.turnLeft()
    return False

suche()
