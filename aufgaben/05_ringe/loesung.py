# Kara läuft im Uhrzeigersinn durch den Gang zwischen zwei Ringen, der Pilz-Mittelpunkt
# liegt dabei immer rechts. Drei Fälle, in dieser Reihenfolge:
#   1. Baum vorne        -> Ecke des Gangs: nach rechts abbiegen UND einen Schritt weiter
#                           (direkt nach dem Abbiegen ist rechts die Zelle, aus der Kara
#                           kommt, und die sähe sonst wie eine Lücke aus)
#   2. rechts ist frei   -> Lücke im inneren Ring: hindurch
#   3. sonst             -> ein Feld vorwärts

while not kara.mushroomFront():
    if kara.treeFront():
        kara.turnRight()
        kara.move()
    elif not kara.treeRight():
        kara.turnRight()
        kara.move()                  # in die Lücke
        if not kara.mushroomFront():  # im innersten Ring steht jetzt der Pilz vor Kara
            kara.move()              # durch die Lücke hindurch
            kara.turnLeft()          # im nächsten Gang wieder im Uhrzeigersinn
    else:
        kara.move()
