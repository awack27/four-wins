#include "input.h"

#include <cstdlib>
#include <iostream>
#include <limits>

namespace input {

int readColumn() {
    int spalte = 0;
    for (;;) {
        std::cout << "Spiele Stein in Spalte (1-7): " << std::flush;

        std::cin >> spalte;
        if (std::cin.fail()) {
            if (std::cin.eof()) {
                // Eingabe aufgebraucht (z. B. Ende einer Pipe): Das Spiel
                // sauber beenden, damit nicht endlos neu gefragt wird.
                std::cout << "\nEingabe-Ende erreicht. Spiel wird beendet."
                          << std::endl;
                std::exit(0);
            }
            // Ungültige Eingabe (keine Zahl): Eingabe-Puffer bereinigen
            // (Rest der Zeile verwerfen) und neu fragen.
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
            std::cout << "Ungültige Eingabe! Bitte eine Zahl zwischen 1 und 7 "
                         "eingeben."
                      << std::endl;
            continue;
        }

        if (spalte < 1 || spalte > 7) {
            // Zahl außerhalb des gültigen Bereichs: neu fragen.
            std::cout << "Ungültige Eingabe! Bitte eine Zahl zwischen 1 und 7 "
                         "eingeben."
                      << std::endl;
            continue;
        }

        return spalte;
    }
}

void printBoard(const Board& brett) {
    brett.print();
}

void zeigeSpalteVoll() {
    std::cout << "Spalte voll!" << std::endl;
}

void zeigeGewinn(int spielernummer) {
    std::cout << "Spieler " << spielernummer << " gewinnt!" << std::endl;
}

void zeigeUnentschieden() {
    std::cout << "Unentschieden!" << std::endl;
}

}  // namespace input
