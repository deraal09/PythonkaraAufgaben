# Aufgabe 1: Das Labyrinth

**Schwierigkeit:** ⭐⭐☆☆☆ (Schleifen und Bedingungen)
**Welt:** [`welt.world`](welt.world) (11 × 11 Felder)

## Ausgangslage

Kara ist in ein Labyrinth geraten. Am **Eingang** (oben links) steht Kara auf einem
**Kleeblatt** 🍀. Am **Ausgang** (unten rechts) wartet ein **Pilz** 🍄. Die Bäume 🌳 bilden
die Wände des Labyrinths.

```
###########
#k......#.#      k = Kara auf dem Kleeblatt (Eingang)
#######.#.#      P = Pilz (Ausgang)
#...#...#.#      # = Baum
#.###.###.#
#.....#...#
#.#######.#
#...#.....#
###.###.#.#
#.......#P#
###########
```

> Die Karte zeigt die Welt nur zur Orientierung. **Kara kennt sie nicht** – sie
> darf in deinem Programm nicht vorkommen.

## Aufgabe

Schreibe ein Python-Programm, mit dem Kara **vom Kleeblatt bis vor den Pilz** läuft.

Das Programm ist fertig, wenn `kara.mushroomFront()` den Wert `True` liefert.

## Regeln

- Kara darf nicht gegen einen Baum laufen.
- Dein Programm muss **ohne Kenntnis der Karte** funktionieren: Es darf nur mit den
  Sensoren von Kara arbeiten (`treeFront()`, `treeLeft()`, `treeRight()`,
  `mushroomFront()`, `onLeaf()`). Ein festes Abzählen wie
  `kara.move()` · `kara.move()` · `kara.turnLeft()` … gilt nicht.
- Das Programm soll auch in einem **anderen Labyrinth** funktionieren, solange es
  einen Weg vom Eingang zum Pilz gibt und alle Wände mit dem Rand verbunden
  sind.

## Benötigte Befehle

| Befehl                  | Bedeutung                                   |
| ----------------------- | ------------------------------------------- |
| `kara.move()`           | ein Feld vorwärts                           |
| `kara.turnLeft()`       | 90° nach links drehen                       |
| `kara.turnRight()`      | 90° nach rechts drehen                      |
| `kara.treeFront()`      | `True`, wenn direkt vor Kara ein Baum steht |
| `kara.treeLeft()`       | `True`, wenn links von Kara ein Baum steht  |
| `kara.treeRight()`      | `True`, wenn rechts von Kara ein Baum steht |
| `kara.mushroomFront()`  | `True`, wenn direkt vor Kara ein Pilz steht |

## Tipps

<details>
<summary>Tipp 1 – Wie läuft man durch ein Labyrinth, das man nicht kennt?</summary>

Stell dir vor, du legst die **rechte Hand an die Wand** und gehst los, ohne sie
loszulassen. In einem Labyrinth ohne Inseln führt dich das irgendwann zum Ausgang –
auch wenn es Umwege und Sackgassen gibt.

</details>

<details>
<summary>Tipp 2 – Wie wird daraus ein Programm?</summary>

Kara wiederholt solange, bis der Pilz vor ihr steht (`while not …`), immer dieselben
drei Fragen in dieser Reihenfolge:

1. Ist **rechts** frei? → nach rechts drehen und ein Feld vorwärts.
2. Sonst: Ist **vorne** frei? → ein Feld vorwärts.
3. Sonst: nach **links** drehen.

</details>

<details>
<summary>Tipp 3 – Typischer Fehler</summary>

Die Reihenfolge der Fragen ist wichtig. Prüfe zuerst *rechts*, dann *vorne*.
Wer zuerst nach vorne schaut, läuft geradeaus an Abzweigungen vorbei und kann das
Labyrinth nicht mehr vollständig erkunden.

</details>

## Zusatzaufgaben

1. **Spurensuche:** Kara soll auf jedem Feld, auf dem sie *wendet* (also in jeder
   Sackgasse), ein Kleeblatt ablegen (`kara.putLeaf()`).
2. **Rückweg:** Nachdem Kara den Pilz erreicht hat, soll sie wieder zum Eingang
   zurückfinden. (Wie erkennt Kara den Eingang? – Daran ist das Kleeblatt gedacht!)
3. **Linke Hand:** Schreibe das Programm so um, dass Kara die *linke* Hand an die Wand
   legt. Ist der Weg kürzer oder länger?
