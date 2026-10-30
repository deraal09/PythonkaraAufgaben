# Aufgabe 1: Der Gang

**Schwierigkeit:** ⭐☆☆☆☆ (Wiederholung und einfache Bedingungen)
**Welt:** [`welt.world`](welt.world) (7 × 7 Felder)

## Ausgangslage

Kara steht am **Eingang** eines schmalen Ganges auf einem **Kleeblatt** 🍀. Der Gang
schlängelt sich in mehreren Kurven nach unten. Am **Ausgang** wartet ein **Pilz** 🍄.
Die Bäume 🌳 bilden die Wände. Der Gang hat keine Abzweigungen und keine Sackgassen.

```
#######
#k....#      k = Kara auf dem Kleeblatt (Eingang)
#####.#      P = Pilz (Ausgang)
#.....#      # = Baum
#.#####
#....P#
#######
```

## Aufgabe

Kara soll vom Kleeblatt bis **direkt vor den Pilz** laufen. Das Ziel ist erreicht,
wenn `kara.mushroomFront()` den Wert `True` liefert. Kara darf dabei nicht gegen
einen Baum laufen.

### Teil A: Der Weg ist bekannt

Schreibe ein Programm, das nur `kara.move()`, `kara.turnLeft()` und
`kara.turnRight()` benutzt. Zähle die Schritte auf der Karte ab.

Versuche, gleiche Abschnitte mit einer **Wiederholung** (`for i in range(…)`)
kürzer zu schreiben, statt `kara.move()` mehrfach untereinander zu tippen.

### Teil B: Der Weg ist unbekannt

Jetzt kennt Kara den Gang nicht. Schreibe ein Programm, das auch in einem **anderen
Gang** funktionieren würde (anders lang, mit anderen Kurven). Es darf nur die
Sensoren benutzen und keine Schritte abzählen.

Dein Programm soll solange laufen, bis der Pilz vor Kara steht
(`while not kara.mushroomFront():`).

## Benötigte Befehle

| Befehl                 | Bedeutung                                   |
| ---------------------- | ------------------------------------------- |
| `kara.move()`          | ein Feld vorwärts                           |
| `kara.turnLeft()`      | 90° nach links drehen                       |
| `kara.turnRight()`     | 90° nach rechts drehen                      |
| `kara.treeFront()`     | `True`, wenn direkt vor Kara ein Baum steht |
| `kara.treeLeft()`      | `True`, wenn links von Kara ein Baum steht  |
| `kara.treeRight()`     | `True`, wenn rechts von Kara ein Baum steht |
| `kara.mushroomFront()` | `True`, wenn direkt vor Kara ein Pilz steht |

## Tipps

<details>
<summary>Tipp für Teil A</summary>

Der Weg besteht aus fünf geraden Stücken. Nach jedem Stück musst du dich drehen –
manchmal nach rechts, manchmal nach links. Mach dir eine Skizze mit der Anzahl der
Schritte und der Drehrichtung.

</details>

<details>
<summary>Tipp für Teil B</summary>

Kara läuft geradeaus, solange vor ihr kein Baum steht. Steht ein Baum vor ihr, ist
sie an einer Kurve. Dann gibt es nur zwei Möglichkeiten: Der Gang geht nach links
oder nach rechts weiter. Wie findet Kara heraus, welche stimmt? Auf der einen Seite
steht ein Baum, auf der anderen nicht.

</details>

## Zusatzaufgabe

Kara soll auf jedem Eckfeld, an dem sie abbiegt, ein Kleeblatt ablegen
(`kara.putLeaf()`).

*Weiter geht es mit [Aufgabe 2: Das Labyrinth](../02_labyrinth/aufgabe.md).*
