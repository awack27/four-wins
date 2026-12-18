#pragma once

#include <array>
#include <string>

// Klasse Board: Verwaltet den Zustand des 7x6-Spielfelds ("Vier Gewinnt").
// Reine Datenhaltung ohne Eingabe und ohne UI-Entscheidungen;
// die Ein-/Ausgabe liegt in input.h/input.cpp.
class Board {
public:
    // Festlegungen des Spielfelds gemäß PlanningCpp.md: 7 Spalten, 6 Reihen.
    static constexpr int SPALTEN = 7;
    static constexpr int REIHEN = 6;

    // Feldzeichen: leer sowie die beiden Spieler (1 = rot, 2 = gelb).
    static constexpr char LEER = ' ';
    static constexpr char SPIELER_1 = 'R';
    static constexpr char SPIELER_2 = 'G';

    Board();

    // Legt den Stein des Spielers in die unterste freie Position der Spalte
    // (Schwerkraft-Prinzip). Spalte: 1–7.
    // Rückgabe: false, wenn die Spalte voll oder die Spaltennummer ungültig ist.
    bool placeStone(int spalte, char spieler);

    // Prüft, ob die angegebene Spalte keine freie Position mehr hat.
    // Ungültige Spalten gelten als voll (es kann nichts mehr platziert werden).
    bool isColumnFull(int spalte) const;

    // Prüft, ob das gesamte Brett voll ist (Grund für ein Unentschieden).
    bool isFull() const;

    // Liefert das Feldzeichen an (spalte, reihe); Spalte 1–7, Reihe 0–5
    // (0 = unterste Reihe). Außerhalb des Bretts wird LEER geliefert —
    // das vereinfacht die Siegrecherche in Game::checkWin().
    char getStone(int spalte, int reihe) const;

    // ASCII-Darstellung des Bretts als Text (Zeilen von oben nach unten).
    std::string toString() const;

    // Gibt die ASCII-Darstellung des Bretts auf der Konsole aus.
    void print() const;

private:
    // Feldzustand: feld[spalte][reihe] mit 0-basierter Spalte (0–6)
    // und 0-basierter Reihe (0 = unten … 5 = oben).
    std::array<std::array<char, REIHEN>, SPALTEN> feld;
};
