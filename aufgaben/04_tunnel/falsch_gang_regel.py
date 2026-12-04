# Die Regel aus Aufgabe 1 (geradeaus, an Bäumen abbiegen). Sie darf hier NICHT zum
# Pilz führen: Sie ignoriert alle Abzweigungen und Tunnel-Verzweigungen.

while not kara.mushroomFront():
    if kara.treeFront():
        if kara.treeLeft():
            kara.turnRight()
        else:
            kara.turnLeft()
    else:
        kara.move()
