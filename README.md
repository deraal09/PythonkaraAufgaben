# Python-Kara-Aufgaben

Aufgabensammlung für [Kara](https://www.swisseduc.ch/informatik/karatojava/) mit Python,
in unterschiedlichen Schwierigkeitsstufen.

## Aufgaben

| Nr. | Aufgabe                                   | Stufe | Thema                          |
| --- | ----------------------------------------- | ----- | ------------------------------ |
| 1   | [Der Gang](aufgaben/01_gang/aufgabe.md)           | ⭐    | `for`, `while`, `if`, Sensoren    |
| 2   | [Das Labyrinth](aufgaben/02_labyrinth/aufgabe.md) | ⭐⭐  | `while`, `if/elif/else`, Sensoren |
| 3   | [Das Labyrinth mit Inseln](aufgaben/03_inseln/aufgabe.md) | ⭐⭐⭐⭐ | Funktionen, Rekursion, Markierungen |
| 4   | [Das Tunnel-Labyrinth](aufgaben/04_tunnel/aufgabe.html) | ⭐⭐⭐⭐⭐ (Expertenaufgabe) | Rekursion, Karte im Programm, Breitensuche, Torus |
| 5   | [Der Pilz im Zentrum](aufgaben/05_ringe/aufgabe.html) | ⭐⭐⭐ | Strukturen erkennen, Ecke/Lücke unterscheiden |

## Aufbau einer Aufgabe

```
aufgaben/NN_name/
├── aufgabe.md    Beschreibung für die Lernenden (Markdown; nur Aufgaben 1–3, ab 4 nur HTML)
├── aufgabe.html  dieselbe Aufgabe als HTML für Moodle (Quelle, Bild als welt.png verlinkt)
├── aufgabe_moodle.html  GENERIERT: wie aufgabe.html, Bild als Base64 eingebettet
├── welt.png      GENERIERT: nachgezeichnetes Bild der Welt für die Aufgabenbeschreibung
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

## Bilder und Moodle-Fassung

Die Bilder in den Aufgabentexten sind **keine Kara-Screenshots**, sondern aus `welt.txt`
nachgezeichnet (Bäume, Kleeblatt, Pilz, Kara-Marienkäfer, Legende):

```bash
python3 tools/welt_bild.py alle          # schreibt aufgaben/*/welt.png
python3 tools/moodle_bauen.py alle       # schreibt aufgaben/*/aufgabe_moodle.html
```

`aufgabe.html` ist die Quelle (Moodle-tauglich: nur Inline-Styles, kein `<style>`,
`<script>` oder `<details>`, weil Moodle das beim Speichern entfernen kann). `moodle_bauen.py`
bettet die Bilder als Base64 ein und prüft, dass die Tags sauber verschachtelt sind, jedes
Bild einen alt-Text hat und nichts Verbotenes vorkommt. Die Datei `aufgabe_moodle.html` wird
im Moodle-Editor in der HTML-Ansicht (`<>`) eingefügt. Wird das Bild dabei nicht
übernommen, `welt.png` über den Bild-Button hochladen und `src` entsprechend ersetzen.

## Aufgabe 4 (Tunnel-Labyrinth): Besonderheiten

- Die Welt (21 × 21) nutzt, dass die Kara-Welt ein **Torus** ist: Freie Randfelder sind
  „Tunnel“ zur gegenüberliegenden Seite. Der Simulator rechnet so. **Bitte einmal in Kara
  gegenprüfen**, dass Kara durch eine Randlücke wirklich auf der anderen Seite herauskommt,
  bevor die Aufgabe verteilt wird.
- Die Welt wurde per Zufallssuche gefunden:
  lange Sackgassen (34 und 20 Felder), beide Handregeln und die Gang-Regel scheitern
  (`falsch_*.py`), Tiefensuche (`loesung.py`, 2510 Aktionen) findet den Pilz.
- Stufe 2 (`loesung_kuerzester_weg.py`): erst alles erkunden und eine Karte bauen, dann auf
  dem kürzesten Weg zum Pilz. Der kürzeste Weg ist **46** Schritte lang, der Weg, den die
  Tiefensuche beim ersten Fund zurückgelegt hat, **147**. Beides wurde unabhängig per
  Breitensuche nachgerechnet.
- Download-Link zur Welt in Moodle: `id=52930` (in `aufgabe.html` eingetragen).

## Aufgabe 5 (Ringe): Besonderheiten

- 27 × 27, Pilz genau in der Mitte, **6 Ringe** (Radius 1, 3, 5, 7, 9, 11), jeder Ring mit
  **genau 2 Lücken**; alle 12 Lücken liegen an verschiedenen Positionen (an der fertigen
  `welt.txt` nachgezählt). Kara startet im äußersten Gang auf dem Kleeblatt und schaut nach Osten.
- Regeln beim Bau: Lücken mindestens 1 Baum von der Ringecke entfernt (sonst scheitert die
  Spiral-Regel: 97 von 259 zufälligen Welten mit 6–9 Ringen; mit dem Abstand 200 von 200 gelöst),
  Lücken zweier Nachbarringe nie genau hintereinander (sonst entsteht ein gerader Durchgang
  und die Spiral-Regel scheitert, im Test bestätigt),
  die beiden Lücken des innersten Rings liegen nicht gegenüber (sonst ließe sich der Pilz
  durchschieben).
- `loesung.py`: Uhrzeigersinn durch den Gang, drei Fälle (Baum vorne = Ecke → abbiegen **und**
  einen Schritt weiter; rechts frei = Lücke → hindurch; sonst vorwärts), 856 Aktionen.
  `loesung_dfs.py` (allgemeine Tiefensuche) löst die Welt ebenfalls, aber mit 4817 Aktionen.
  Rechte Hand, linke Hand und Gang-Regel scheitern (`falsch_*.py`).
- Der Prüfer verlangt jetzt für alle Aufgaben zusätzlich, dass der Pilz am Ende nicht verschoben ist.
- Download-Link zur Welt in Moodle: `id=52932` (in `aufgabe.html` eingetragen).
