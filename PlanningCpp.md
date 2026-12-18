# Planung: Vier Gewinnt in C++

Geplante Umsetzung von GitHub-Issue #1 ("planning") für die C++-Variante des
Spiels "Four Wins".

## 1. Kurze Spielbeschreibung

**Vier Gewinnt / Connect 4** ist ein Abstraktionsspiel für zwei Spieler, das
hier als Konsolenspiel umgesetzt wird.

- Das Spielfeld hat **7 Spalten und 6 Reihen** (7x6).
- Die Spieler sind **Spieler 1 (rot, `R`)** und **Spieler 2 (gelb, `G`)**.
- Die Spieler sind **abwechselnd am Zug** und wählen pro Zug eine **Spalte
  (1–7)**, die über die Konsole eingegeben wird.
- Der Spielstein "fällt" in die Spalte und belegt die **unterste freie
  Position** (Schwerkraft-Prinzip, wie beim echten Connect-4-Spiel).
- **Gewonnen** hat, wer zuerst **vier Steine in einer Reihe** verbindet —
  horizontal, vertikal oder auf einer der **beiden Diagonalen**.
- Ist das Feld voll, ohne dass jemand vier in einer Reihe hat, endet das Spiel
  **unentschieden**.
- Eingaben werden validiert (nur Zahlen 1–7, Spalte muss frei sein); bei
  ungültiger Eingabe wird die Frage wiederholt.
- Später ist optional eine **KI-Gegenstelle** denkbar; die Architektur wird
  so vorbereitet (Logik getrennt von Ein-/Ausgabe).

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
        |     main.cpp     |  Programmstart, Spiel-Loop
        +--------+---------+
                 | ruft auf
        +--------v---------+
        |     game.cpp     |  Spielregeln: Zug prüfen,
        |  Spiellogik      |  Sieg/Unentschieden erkennen
        +---+--------+-----+
            |        |
   +-------+--+  +---v-------+
   | board.cpp|  | input.cpp |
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
   | (input.cpp)       |                  |
   +---------+--------+                   |
             | gültig                      |
   +---------v--------+      +-------------+
   | Stein platzieren |      | Fehler-     |
   | (board.cpp)      |      | meldung     |
   +---------+--------+      | neu fragen  |
             |               +-------------+
   +---------v--------+
   | Sieg / Unentsch.?|
   | (game.cpp)       |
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
├── PlanningCpp.md             (diese Datei)
├── PlanningPython.md
├── srcc/                      <- C++-Quellcode
│   ├── .gitkeep               (damit Git den Ordner trackt)
│   ├── CMakeLists.txt         (Build-Konfiguration, C++17)
│   ├── main.cpp               (Einstiegspunkt, Spiel-Loop)
│   ├── board.h                (Klasse Board: declarations)
│   ├── board.cpp              (Klasse Board: Implementation)
│   ├── game.h                 (Klasse Game: declarations)
│   ├── game.cpp               (Klasse Game: Implementation)
│   ├── input.h                (Funktionen für Konsolen-Eingabe)
│   └── input.cpp              (Eingabe-Validierung)
└── srcp/                      <- Python-Quellcode (siehe PlanningPython.md)
    └── .gitkeep
```

## 4. Architektur- und Modulbeschreibung

Grundsatz: **Trennung von Spiellogik und Ein-/Ausgabe.** Dadurch kann später
eine KI oder ein Testspiel ohne Änderungen an der UI eingebaut werden.

### `srcc/main.cpp` — Einstiegspunkt
- Erstellt ein `Game`-Objekt.
- Startet die Hauptschleife: Eingabe einlesen → Zug ausführen → Zustand
  prüfen → bei Spielende ausgeben und beenden.
- Keine Spielregeln in dieser Datei.

### `srcc/board.h` / `srcc/board.cpp` — Brett / Spielfeldzustand
- Klasse `Board` verwaltet das 7x6-Feld (z. B. als
  `std::array<std::array<char, 6>, 7>` oder 2D-Vector).
- Verantwortlichkeiten:
  - `placeStone(int spalte, char spieler)`: Stein in unterste freie Position
    legen, `false` wenn Spalte voll/ungültig.
  - `isColumnFull(int spalte)`: Spalten-Prüfung.
  - `isFull()`: Unentschieden-Erkennung.
  - `toString()` / `print()`: ASCII-Darstellung des Bretts auf der Konsole.
- Keine UI-Entscheidung, keine Eingabe.

### `srcc/game.h` / `srcc/game.cpp` — Spiellogik
- Klasse `Game` hält das `Board` und den aktuellen Spieler (`R`/`G`).
- Verantwortlichkeiten:
  - `playTurn(int spalte)`: Kombination aus Zug ins Board + Spielerwechsel.
  - `checkWin()`: Siegrecherche in allen 4 Richtungen
    (horizontal, vertikal, beide Diagonalen) — Kernstück der Regeln.
  - `getCurrentPlayer()` / `switchPlayer()`: Zugreihenfolge.
  - `isGameOver()`: Sieg oder Unentschieden?
  - Optional später: `playAgainstAi()` als Erweiterung.

### `srcc/input.h` / `srcc/input.cpp` — Konsolen-Ein-/Ausgabe
- Funktionen zum Einlesen und Validieren:
  - `int readColumn()`: Zahl 1–7 von `std::cin` einlesen, bei Fehler
    (nicht Zahl, außerhalb 1–7) neu nachfragen (Eingabe-Puffer bereinigen).
  - `void printBoard(const Board&)`: Ausgabe delegiert an `Board::print()`.
  - Ausgabe von Meldungen ("Spalte voll!", "Spieler 1 gewinnt!").

### `srcc/CMakeLists.txt` — Build
- `cmake_minimum_required(VERSION 3.10)`, Projekt `four_wins_cpp`,
  Standard **C++17**, Ziel `four_wins` aus allen `.cpp`-Dateien.
- Alternatives, einfacheres Build ohne CMake: ein `Makefile` mit
  `g++ -std=c++17 -Wall -Wextra -o four_wins *.cpp` wäre ebenfalls möglich;
  geplant ist **CMake** als primärer Weg.

## 5. Roadmap: Schrittweise Implementierung

1. **Ordner und Gerüst anlegen** (erledigt): `srcc/`, `srcp/`,
   `.gitkeep`, Planungsdateien.
2. **`Board` implementieren** (`board.h`/`board.cpp`): Datenstruktur,
   `placeStone()`, `isColumnFull()`, `isFull()` und die ASCII-Ausgabe
   `print()`; mit einem kleinen Testprogramm manuell prüfen.
3. **Eingabe implementieren** (`input.h`/`input.cpp`): `readColumn()` mit
   Validierung (Zahl, Bereich 1–7, Eingabe-Puffer bei Fehler leeren).
4. **Spielregeln implementieren** (`game.h`/`game.cpp`):
   `playTurn()`, Spielerwechsel, `checkWin()` für alle vier Richtungen,
   Unentschieden-Erkennung.
5. **`main.cpp` verdrahten**: Spiel-Loop aus Eingabe → Zug → Prüfung →
   Ausgabe; Spielende mit Sieger-/Unentschieden-Meldung und optionalem
   "Nochmal?"-Prompt.
6. **Build-System einrichten**: `CMakeLists.txt` (C++17), Prüfen mit
   `cmake -B build && cmake --build build`; zusätzlich manuell mit
   `g++ -std=c++17 -Wall -Wextra` testen.
7. **Robustheit und Feinschliff**: Compiler-Warnungen ohne Fehler zum Laufen
   bringen, Randfälle testen (volle Spalte, volles Feld, Eingabe
   `0`, `8`, Buchstaben, leere Zeile).
8. **Späteres optionales Upgrade**: KI-Gegenstelle (z. B. minimax) als
   separates Modul, ohne Änderung an `Board`/`Game`-Schnittstellen.
