#include "game.h"

// Spieler 1 (rot, 'R') beginnt das Spiel.
Game::Game() : aktueller_spieler(Board::SPIELER_1) {}

bool Game::playTurn(int spalte) {
    if (!brett.placeStone(spalte, aktueller_spieler)) {
        return false;  // Spalte voll oder ungültig: kein Zug, kein Spielerwechsel
    }
    switchPlayer();
    return true;
}

char Game::checkWin() const {
    // Die vier Richtungen für "vier in einer Reihe" als (d_spalte, d_reihe):
    // horizontal, vertikal sowie beide Diagonalen.
    static constexpr int richtungen[4][2] = {
        {1, 0},   // horizontal
        {0, 1},   // vertikal
        {1, 1},   // Diagonale aufwärts
        {1, -1},  // Diagonale abwärts
    };

    for (int spalte = 1; spalte <= Board::SPALTEN; ++spalte) {
        for (int reihe = 0; reihe < Board::REIHEN; ++reihe) {
            const char stein = brett.getStone(spalte, reihe);
            if (stein == Board::LEER) {
                continue;
            }
            // Prüfen, ob ab diesem Feld vier gleiche Steine in eine Richtung
            // laufen. Außerhalb des Bretts liefert getStone() LEER, dadurch
            // bricht die Prüfung automatisch ab.
            for (const auto& direction : richtungen) {
                bool vier_in_reihe = true;
                for (int schritt = 1; schritt < 4; ++schritt) {
                    const int pruef_spalte = spalte + direction[0] * schritt;
                    const int pruef_reihe = reihe + direction[1] * schritt;
                    if (brett.getStone(pruef_spalte, pruef_reihe) != stein) {
                        vier_in_reihe = false;
                        break;
                    }
                }
                if (vier_in_reihe) {
                    return stein;
                }
            }
        }
    }
    return '\0';  // kein Sieger
}

char Game::getCurrentPlayer() const {
    return aktueller_spieler;
}

void Game::switchPlayer() {
    aktueller_spieler =
        (aktueller_spieler == Board::SPIELER_1) ? Board::SPIELER_2
                                                : Board::SPIELER_1;
}

bool Game::isGameOver() const {
    return checkWin() != '\0' || brett.isFull();
}

const Board& Game::getBrett() const {
    return brett;
}
