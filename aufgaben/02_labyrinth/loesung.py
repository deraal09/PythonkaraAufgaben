# Rechte-Hand-Regel: Kara hält die rechte "Hand" immer an der Wand
# und läuft so zwangsläufig bis zum Ausgang.

while not kara.mushroomFront():
    if not kara.treeRight():
        kara.turnRight()
        kara.move()
    elif not kara.treeFront():
        kara.move()
    else:
        kara.turnLeft()
