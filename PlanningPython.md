# Planung: Vier Gewinnt in Python

Geplante Umsetzung von GitHub-Issue #1 ("planning") für die Python-Variante
des Spiels "Four Wins".

## 1. Kurze Spielbeschreibung

**Vier Gewinnt / Connect 4** ist ein Abstraktionsspiel für zwei Spieler, das
hier als Konsolenspiel umgesetzt wird.

- Das Spielfeld hat **7 Spalten und 6 Reihen** (7x6).
- Die Spieler sind **Spieler 1 (rot, `R`)** und **Spieler 2 (gelb, `G`)**.
- Die Spieler sind **abwechselnd am Zug** und wählen pro Zug eine **Spalte
  (1–7)**, die über die Konsole eingegeben wird (`input()`).
- Der Spielstein "fällt" in die Spalte und belegt die **unterste freie
  Position** (Schwerkraft-Prinzip, wie beim echten Connect-4-Spiel).
- **Gewonnen** hat, wer zuerst **vier Steine in einer Reihe** verbindet —
  horizontal, vertikal oder auf einer der **beiden Diagonalen**.
- Ist das Feld voll, ohne dass jemand vier in einer Reihe hat, endet das Spiel
  **unentschieden**.
- Eingaben werden validiert (nur Zahlen 1–7, Spalte muss frei sein); bei
  ungültiger Eingabe wird die Frage wiederholt.
- Später ist optional eine **KI-Gegenstelle** denkbar; die Architektur wird
  so vorbereitet (Logik getrennt von Ein-/Ausgabe, keine externen Libraries,
  reines Python 3, standardkonform).

Beispielhafter Spielverlauf auf der Konsole:

```text
Willkommen bei Vier Gewinnt!
Spieler 1 (R) vs. Spieler 2 (G)

 1   2   3   4   5   6   7
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   | G |
+---+---+---+---+---+---+---+
|   |   |   |   |   | R | G |
+---+---+---+---+---+---+---+
|   |   |   | R | G | R | G |
+---+---+---+---+---+---+---+
|   | R | G | R | G | R | G |
+---+---+---+---+---+---+---+

Spiele Stein in Spalte (1-7): _
```

## 2. ASCII-Grafik: Spielaufbau und Spielablauf

### Aufbau des Spiels (Zusammenspiel der Module)

```text
        +------------------+
        |     main.py      |  Programmstart, Spiel-Loop
        +--------+---------+
                 | ruft auf
        +--------v---------+
        |     game.py      |  Spielregeln: Zug prüfen,
        |  Spiellogik      |  Sieg/Unentschieden erkennen
        +---+--------+-----+
            |        |
   +-------+--+  +---v-------+
   | board.py |  | input.py  |
   | Brett/   |  | Konsolen- |
   | Feldzustand| Ein-/Ausgabe
   +----------+  +-----------+
```

### Beispielhafter Brett-Zustand (7x6)

Zeilen 6 (oben) bis 1 (unten), `R` = Spieler 1, `G` = Spieler 2,
`·` = leer:

```text
     1    2    3    4    5    6    7     <- Spaltennummern
  +----+----+----+----+----+----+----+
6 | ·  | ·  | ·  | ·  | ·  | ·  | ·  |
  +----+----+----+----+----+----+----+
5 | ·  | ·  | ·  | ·  | ·  | ·  | ·  |
  +----+----+----+----+----+----+----+
4 | ·  | ·  | ·  | R  | ·  | ·  | ·  |
  +----+----+----+----+----+----+----+
3 | ·  | ·  | ·  | G  | ·  | ·  | ·  |
  +----+----+----+----+----+----+----+
2 | ·  | ·  | ·  | ·  | ·  | ·  | ·  |
  +----+----+----+----+----+----+----+
1 | ·  | ·  | ·  | ·  | ·  | ·  | ·  |
  +----+----+----+----+----+----+----+
        Sieg-Prüfung: horizontal, vertikal, Diagonalen
```

### Ablaufdiagramm des Spielrunden-Loop

```text
   +------------------+
   | Spiel-Loop       |
   +---------+--------+
             |
   +---------v--------+     ungültig
   | Eingabe Spalte    |------------------+
   | (input.py)        |                  |
   +---------+--------+                   |
             | gültig                      |
   +---------v--------+      +-------------+
   | Stein platzieren |      | Fehler-     |
   | (board.py)       |      | meldung     |
   +---------+--------+      | neu fragen  |
             |               +-------------+
   +---------v--------+
   | Sieg / Unentsch.?|
   | (game.py)        |
   +---+---------+----+
       |         |
   Spiel vorbei  |  weiter,
   (Ausgabe)     |  Spieler wechseln
                 +--> nächster Zug
```

## 3. Geplanter Dateibaum

```text
four-wins/
├── README.md                  (bestehend, wird nicht geändert)
├── PlanningCpp.md
├── PlanningPython.md          (diese Datei)
├── srcc/                      <- C++-Quellcode (siehe PlanningCpp.md)
│   └── .gitkeep
└── srcp/                      <- Python-Quellcode
    ├── .gitkeep               (damit Git den Ordner trackt)
    ├── main.py                (Einstiegspunkt, Spiel-Loop)
    ├── board.py               (Klasse Board: Feldzustand, ASCII-Ausgabe)
    ├── game.py                (Klasse Game: Spielregeln, Siegprüfung)
    └── input.py               (Konsolen-Ein-/Ausgabe, Validierung)
```

Startpunkt nach der Umsetzung: `python3 srcp/main.py`

## 4. Architektur- und Modulbeschreibung

Grundsatz: **Trennung von Spiellogik und Ein-/Ausgabe.** Dadurch kann später
eine KI oder ein Testspiel ohne Änderungen an der UI eingebaut werden.
Alle Dateien sind eigenständige Module mit klaren Verantwortlichkeiten;
keine externen Abhängigkeiten, nur Python 3 Standardbibliothek.

### `srcp/main.py` — Einstiegspunkt
- Enthält die Hauptschleife des Spiels (`def main()` + `if __name__ ==
  "__main__": main()`).
- Erstellt ein `Game`-Objekt und wiederholt: Eingabe einlesen → Zug ausführen
  → Zustand prüfen → bei Spielende ausgeben und beenden.
- Keine Spielregeln in dieser Datei.

### `srcp/board.py` — Brett / Spielfeldzustand
- Klasse `Board` verwaltet das 7x6-Feld als Liste von Listen
  (`list[list[str]]`, gefüllt mit `" "` für leer).
- Verantwortlichkeiten:
  - `place_stein(spalte, spieler)`: Stein in unterste freie Position legen;
    `False` zurückgeben, wenn Spalte voll/ungültig.
  - `spalte_voll(spalte)`: Spalten-Prüfung.
  - `ist_voll()`: Unentschieden-Erkennung.
  - `__str__()`: ASCII-Darstellung des Bretts für die Konsole.
- Keine UI-Entscheidung, keine Eingabe.

### `srcp/game.py` — Spiellogik
- Klasse `Game` hält das `Board` und den aktuellen Spieler (`"R"`/`"G"`).
- Verantwortlichkeiten:
  - `zug_ausführen(spalte)`: Kombination aus Zug ins Board + Spielerwechsel.
  - `gewinn_pruefen()`: Siegrecherche in allen 4 Richtungen
    (horizontal, vertikal, beide Diagonalen) — Kernstück der Regeln.
  - `aktueller_spieler()` / `spieler_wechseln()`: Zugreihenfolge.
  - `spiel_vorbei()`: Sieg oder Unentschieden?
  - Optional später: `gegen_ki_spiele()` als Erweiterung.

### `srcp/input.py` — Konsolen-Ein-/Ausgabe
- Funktionen zum Einlesen und Validieren:
  - `lese_spalte()`: Zahl 1–7 per `input()` einlesen, bei Fehler
    (nicht Zahl, außerhalb 1–7, leere Eingabe) neu nachfragen.
  - `zeige_brett(board)`: Ausgabe delegiert an `Board.__str__()`.
  - Meldungen ("Spalte voll!", "Spieler 1 gewinnt!").

## 5. Roadmap: Schrittweise Implementierung

1. **Ordner und Gerüst anlegen** (erledigt): `srcc/`, `srcp/`,
   `.gitkeep`, Planungsdateien.
2. **`Board` implementieren** (`board.py`): Datenstruktur, `place_stein()`,
   `spalte_voll()`, `ist_voll()` und die ASCII-Ausgabe `__str__()`; mit einem
   kurzen Skript manuell prüfen.
3. **Eingabe implementieren** (`input.py`): `lese_spalte()` mit Validierung
   (`ValueError` abfangen, Bereich 1–7 prüfen, bei Fehler erneut fragen).
4. **Spielregeln implementieren** (`game.py`): `zug_ausführen()`,
   Spielerwechsel, `gewinn_pruefen()` für alle vier Richtungen,
   Unentschieden-Erkennung.
5. **`main.py` verdrahten**: Spiel-Loop aus Eingabe → Zug → Prüfung →
   Ausgabe; Spielende mit Sieger-/Unentschieden-Meldung und optionalem
   "Nochmal?"-Prompt.
6. **Testen**: Manuelle Durchläufe (Sieg horizontal/vertikal/diagonal, volles
   Feld, ungültige Eingaben `0`, `8`, Buchstaben, leere Zeile), Randfälle
   prüfen.
7. **Feinschliff**: Code-Kommentare auf Deutsch, Benennung konsistent,
   Ausgabe übersichtlich formatieren.
8. **Späteres optionales Upgrade**: KI-Gegenstelle (z. B. minimax) als
   separates Modul, ohne Änderung an den Schnittstellen von `Board`/`Game`.
