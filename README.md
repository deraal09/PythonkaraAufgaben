# Python-Kara-Aufgaben

Aufgabensammlung für [Kara](https://www.swisseduc.ch/informatik/karatojava/) mit Python,
in unterschiedlichen Schwierigkeitsstufen.

## Aufgaben

| Nr. | Aufgabe                                   | Stufe | Thema                          |
| --- | ----------------------------------------- | ----- | ------------------------------ |
| 1   | [Der Gang](aufgaben/01_gang/aufgabe.md)           | ⭐    | `for`, `while`, `if`, Sensoren    |
| 2   | [Das Labyrinth](aufgaben/02_labyrinth/aufgabe.md) | ⭐⭐  | `while`, `if/elif/else`, Sensoren |
| 3   | [Das Labyrinth mit Inseln](aufgaben/03_inseln/aufgabe.md) | ⭐⭐⭐⭐ | Funktionen, Rekursion, Markierungen |

## Aufbau einer Aufgabe

```
aufgaben/NN_name/
├── aufgabe.md    Beschreibung für die Lernenden (Markdown)
├── welt.world    Kara-Welt – wird in Kara geöffnet
├── welt.txt      lesbare Quelle der Welt (ASCII), aus ihr wird welt.world erzeugt
├── loesung*.py   Musterlösung(en), z. B. loesung_a.py für Teil A (nicht an die Lernenden weitergeben)
└── falsch*.py    (optional) naheliegende Strategie, die in dieser Welt scheitern MUSS
```

Die Skripte greifen auf das globale Objekt `kara` zu (`kara.move()`, `kara.treeFront()`, …).

## Welten bearbeiten

`welt.world` wird **nicht von Hand** geschrieben, sondern aus `welt.txt` erzeugt:

```bash
python3 tools/kara_werkzeug.py bauen aufgaben/02_labyrinth
```

Zeichen in `welt.txt` (Zeile 1 legt die Blickrichtung fest: `richtung: nord|west|sued|ost`):

| Zeichen | Bedeutung                       |
| ------- | ------------------------------- |
| `#`     | Baum                            |
| `L`     | Kleeblatt                       |
| `P`     | Pilz                            |
| `K`     | Kara                            |
| `k`     | Kara, der auf einem Kleeblatt steht |
| `.`     | leeres Feld                     |

## Lösungen prüfen

Der Simulator führt jede `loesung*.py` in einer nachgebauten Kara-Welt aus. Er meldet, wenn
Kara gegen einen Baum läuft, in einer Endlosschleife hängt oder am Ende nicht vor dem
Pilz steht. Dateien `falsch*.py` werden umgekehrt geprüft: Sie dürfen die Aufgabe
**nicht** lösen (z. B. die Rechte-Hand-Regel in Aufgabe 3). So bleibt die Besonderheit
einer Welt auch nach Änderungen erhalten.

```bash
python3 tools/kara_werkzeug.py pruefen aufgaben/02_labyrinth
python3 tools/kara_werkzeug.py alle        # alle Aufgaben bauen und prüfen
```

Er kennt nur Sensoren, `move`, `turnLeft/Right` und `putLeaf/removeLeaf` – für neue
Aufgaben mit weiteren Befehlen muss `SimKara` ergänzt werden.
