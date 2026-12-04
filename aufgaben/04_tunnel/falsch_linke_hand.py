# Dasselbe mit der linken Hand: auch das führt hier nicht zum Pilz.

while not kara.mushroomFront():
    if not kara.treeLeft():
        kara.turnLeft()
        kara.move()
    elif not kara.treeFront():
        kara.move()
    else:
        kara.turnRight()
