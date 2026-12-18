// Einstiegspunkt des Spiels "Vier Gewinnt": Programmstart und Spiel-Loop.
// Bewusst KEINE Spielregeln in dieser Datei — die Regeln liegen in Game/Board,
// die Ein-/Ausgabe im Modul input (gemäß PlanningCpp.md).
#include "board.h"
#include "game.h"
#include "input.h"

#include <iostream>

int main() {
    std::cout << "Willkommen bei Vier Gewinnt!\n"
              << "Spieler 1 (R) vs. Spieler 2 (G)\n\n";

    Game spiel;

    // Spiel-Loop: Eingabe einlesen → Zug ausführen → Zustand prüfen;
    // endet, wenn das Spiel vorbei ist (Sieg oder Unentschieden).
    while (!spiel.isGameOver()) {
        input::printBoard(spiel.getBrett());
        int spalte = input::readColumn();

        // Zug des aktuellen Spielers ausführen; bei voller Spalte wird die
        // Meldung ausgegeben und in der nächsten Runde neu gefragt.
        if (!spiel.playTurn(spalte)) {
            input::zeigeSpalteVoll();
            continue;
        }
    }

    // Endzustand ausgeben und Ergebnis melden.
    input::printBoard(spiel.getBrett());
    const char sieger = spiel.checkWin();
    if (sieger == Board::SPIELER_1) {
        input::zeigeGewinn(1);
    } else if (sieger == Board::SPIELER_2) {
        input::zeigeGewinn(2);
    } else {
        input::zeigeUnentschieden();
    }

    return 0;
}
