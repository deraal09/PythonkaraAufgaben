# Rechte-Hand-Regel: darf hier NICHT zum Pilz führen. Die Tunnel zerschneiden die
# Außenwand, Kara läuft nur an einem Teil der Wände entlang und kommt nie zum Pilz.

while not kara.mushroomFront():
    if not kara.treeRight():
        kara.turnRight()
        kara.move()
    elif not kara.treeFront():
        kara.move()
    else:
        kara.turnLeft()
