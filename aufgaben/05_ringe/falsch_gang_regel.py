# Die Regel aus Aufgabe 1 (geradeaus, an Bäumen abbiegen). Sie darf hier NICHT zum
# Pilz führen: Kara läuft nur im äußersten Gang im Kreis.

while not kara.mushroomFront():
    if kara.treeFront():
        if kara.treeLeft():
            kara.turnRight()
        else:
            kara.turnLeft()
    else:
        kara.move()
