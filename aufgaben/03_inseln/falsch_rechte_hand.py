# Rechte-Hand-Regel aus Aufgabe 2. Sie darf hier NICHT zum Pilz führen:
# Kara läuft nur an der Außenwand entlang und kommt nie an die Insel mit dem Pilz.

while not kara.mushroomFront():
    if not kara.treeRight():
        kara.turnRight()
        kara.move()
    elif not kara.treeFront():
        kara.move()
    else:
        kara.turnLeft()
