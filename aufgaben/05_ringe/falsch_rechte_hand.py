# Rechte-Hand-Regel: darf hier NICHT zum Pilz führen. Jeder Ring ist eine freistehende
# Insel, Kara kreist im Gang an der Außenwand und kommt nie zum Pilz.

while not kara.mushroomFront():
    if not kara.treeRight():
        kara.turnRight()
        kara.move()
    elif not kara.treeFront():
        kara.move()
    else:
        kara.turnLeft()
