# Teil B: Kara schaut selbst, wohin der Gang abbiegt.

while not kara.mushroomFront():
    if kara.treeFront():
        if kara.treeLeft():
            kara.turnRight()
        else:
            kara.turnLeft()
    else:
        kara.move()
