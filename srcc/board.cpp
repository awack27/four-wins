#include "board.h"

#include <iostream>
#include <sstream>

Board::Board() {
    // Startzustand: alle Felder leer.
    for (auto& spalte : feld) {
        spalte.fill(LEER);
    }
}

bool Board::placeStone(int spalte, char spieler) {
    if (spalte < 1 || spalte > SPALTEN) {
        return false;  // ungültige Spaltennummer
    }
    // Schwerkraft: unterste freie Position suchen und den Stein dort legen.
    for (int reihe = 0; reihe < REIHEN; ++reihe) {
        if (feld[spalte - 1][reihe] == LEER) {
            feld[spalte - 1][reihe] = spieler;
            return true;
        }
    }
    return false;  // Spalte ist voll
}

bool Board::isColumnFull(int spalte) const {
    if (spalte < 1 || spalte > SPALTEN) {
        return true;  // ungültige Spalte: es kann nichts mehr platziert werden
    }
    for (int reihe = 0; reihe < REIHEN; ++reihe) {
        if (feld[spalte - 1][reihe] == LEER) {
            return false;  // mindestens eine freie Position vorhanden
        }
    }
    return true;
}

bool Board::isFull() const {
    for (int spalte = 1; spalte <= SPALTEN; ++spalte) {
        if (!isColumnFull(spalte)) {
            return false;
        }
    }
    return true;
}

char Board::getStone(int spalte, int reihe) const {
    if (spalte < 1 || spalte > SPALTEN || reihe < 0 || reihe >= REIHEN) {
        return LEER;  // außerhalb des Bretts: als leer behandeln
    }
    return feld[spalte - 1][reihe];
}

std::string Board::toString() const {
    std::ostringstream ausgabe;

    // Spaltenüberschrift: Ziffern mittig über den Spalten.
    ausgabe << "  ";
    for (int spalte = 1; spalte <= SPALTEN; ++spalte) {
        if (spalte > 1) {
            ausgabe << "   ";
        }
        ausgabe << spalte;
    }
    ausgabe << "\n";

    // Trennlinie zwischen den Zeilen: "+---+---+…---+".
    std::string trennlinie = "+";
    for (int i = 0; i < SPALTEN; ++i) {
        trennlinie += "---+";
    }

    // Zeilen von oben (höchste Reihe) nach unten ausgeben.
    for (int reihe = REIHEN - 1; reihe >= 0; --reihe) {
        std::string zeile = "|";
        for (int spalte = 0; spalte < SPALTEN; ++spalte) {
            zeile += " ";
            zeile += feld[spalte][reihe];
            zeile += " |";
        }
        ausgabe << zeile << "\n" << trennlinie << "\n";
    }

    return ausgabe.str();
}

void Board::print() const {
    std::cout << toString();
}
