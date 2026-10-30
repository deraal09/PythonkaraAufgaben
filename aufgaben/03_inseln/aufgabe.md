# Aufgabe 3: Das Labyrinth mit Inseln

**Schwierigkeit:** ⭐⭐⭐⭐☆ (Funktionen, Rekursion, Markierungen)
**Welt:** [`welt.world`](welt.world) (13 × 13 Felder)

## Ausgangslage

Wieder steht Kara am **Eingang** (oben links) auf einem **Kleeblatt** 🍀 und soll zum
**Pilz** 🍄. Doch dieses Labyrinth ist anders als in Aufgabe 2: Es hat **Schleifen**.
Manche Baumgruppen hängen nicht an der Außenwand, sondern stehen frei im Raum – wie
**Inseln** 🌳 im Wasser.

```
#############
#k..........#
#.#########.#
#...........#
###########.#
#.......#...#
#.#.###.#.###
#.....#.#...#
#.###.#.#.#.#
#.#P#...#...#
#.#.#.#.###.#
#...........#
#############
```

`k` = Kara auf dem Kleeblatt (Eingang), `P` = Pilz (Ausgang), `#` = Baum.
Auch hier gilt: Die Karte zeigt die Welt nur zur Orientierung. **Kara kennt sie nicht.**

## Aufgabe

### Teil A: Beobachten

Starte das Programm aus **Aufgabe 2** (Rechte-Hand-Regel) in dieser Welt und schau zu.

- Was passiert? Erreicht Kara den Pilz?
- Warum nicht? Zeichne Karas Weg auf der Karte ein.
- Ändert sich etwas, wenn Kara die **linke** Hand an die Wand legt?

### Teil B: Lösen

Schreibe ein Programm, das Kara **bis vor den Pilz** bringt. Es muss ohne Kenntnis der
Karte funktionieren und darf nur die Sensoren benutzen. Das Ziel ist erreicht, wenn
`kara.mushroomFront()` den Wert `True` liefert. Kara darf nicht gegen einen Baum laufen
und den Pilz nicht verschieben.

## Benötigte Befehle

| Befehl                 | Bedeutung                                       |
| ---------------------- | ----------------------------------------------- |
| `kara.move()`          | ein Feld vorwärts                               |
| `kara.turnLeft()`      | 90° nach links drehen                           |
| `kara.turnRight()`     | 90° nach rechts drehen                          |
| `kara.treeFront()`     | `True`, wenn direkt vor Kara ein Baum steht     |
| `kara.mushroomFront()` | `True`, wenn direkt vor Kara ein Pilz steht     |
| `kara.onLeaf()`        | `True`, wenn Kara auf einem Kleeblatt steht     |
| `kara.putLeaf()`       | Kleeblatt ablegen (nur auf einem leeren Feld)   |
| `kara.removeLeaf()`    | Kleeblatt aufheben                              |

## Tipps

Versuche es zuerst allein. Die Tipps bauen aufeinander auf.

<details>
<summary>Tipp 1 – Warum scheitert die Hand an der Wand?</summary>

Die Rechte-Hand-Regel führt nur dann zum Ziel, wenn Eingang und Ausgang an **derselben
zusammenhängenden Wand** liegen. Hier hängt der Pilz an einer Insel. Kara läuft aber
immer nur an der Wand entlang, an der sie gestartet ist, im Kreis, und kommt nie zur
Insel.

</details>

<details>
<summary>Tipp 2 – Was braucht Kara stattdessen?</summary>

Kara muss sich merken, **wo sie schon war** – wie Hänsel und Gretel mit ihren
Brotkrumen. Hier sind die Kleeblätter die Brotkrumen: Ein Feld mit Kleeblatt ist
schon besucht. Wenn Kara auf ein neues Feld kommt, legt sie dort ein Kleeblatt ab.

</details>

<details>
<summary>Tipp 3 – Kara kann nicht vorausschauen</summary>

Es gibt keinen Sensor, der verrät, ob **vor** Kara ein Kleeblatt liegt. Kara muss
das Feld betreten, mit `kara.onLeaf()` nachsehen und – falls es schon besucht ist –
umdrehen (zweimal `turnLeft()`) und ein Feld zurückgehen.

</details>

<details>
<summary>Tipp 4 – Sackgassen und der Rückweg</summary>

Kara probiert von jedem Feld aus **alle vier Richtungen**. Führt ein Weg in eine
Sackgasse, geht sie zum vorherigen Feld zurück und probiert dort die nächste Richtung.
Dieses „Probieren und Zurückgehen“ lässt sich elegant mit einer **Funktion**
schreiben, die sich selbst aufruft (Rekursion).

Gliederung:

```python
def suche():
    # 1. Feld markieren (falls noch kein Kleeblatt dort liegt)
    # 2. viermal: Steht der Pilz vor Kara? Dann fertig (True zurückgeben).
    #    Ist vorne frei? Dann ein Feld vor; ist das Feld neu, dort suche() aufrufen.
    #    Danach: zurück aufs alte Feld, Blickrichtung wie vorher.
    #    Nach links drehen.
    # 3. Wenn nichts gefunden wurde: False zurückgeben.
    ...

suche()
```

</details>

<details>
<summary>Tipp 5 – Typische Stolperfallen</summary>

- Der Eingang hat schon ein Kleeblatt. Prüfe mit `onLeaf()`, bevor du `putLeaf()`
  aufrufst.
- Kara muss nach dem Zurückgehen wieder in dieselbe Richtung schauen wie vor dem
  Hingehen – sonst stimmt das „viermal drehen“ nicht mehr.
- Wenn der Pilz gefunden ist, darf Kara **nicht** zurückgehen: Jeder Aufruf muss
  sofort `True` weitergeben.

</details>

## Zusatzaufgaben

1. **Aufräumen:** Nachdem Kara den Pilz gefunden hat, soll sie auf demselben Weg zum
   Eingang zurückgehen und dabei alle Kleeblätter auf diesem Weg einsammeln – nur das
   am Eingang bleibt liegen. (Die Kleeblätter in den Sackgassen bleiben liegen.)
2. **Eigene Welt:** Baue in Kara selbst ein Labyrinth mit Inseln, in dem deine Lösung
   funktioniert – und eins, in dem sie scheitert. Wann scheitert sie? Ist der Weg, den
   Kara findet, immer der kürzeste?

*Zurück zu [Aufgabe 2: Das Labyrinth](../02_labyrinth/aufgabe.md).*
