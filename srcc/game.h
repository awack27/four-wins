#pragma once

#include "board.h"

// Klasse Game: Spiellogik von "Vier Gewinnt" (Connect 4).
// Hält das Brett und den aktuellen Spieler und stellt die Spielregeln bereit:
// Zug ausführen, Sieg in allen vier Richtungen prüfen, Unentschieden bei
// vollem Brett erkennen.
class Game {
public:
    Game();

    // Führt den Zug des aktuellen Spielers aus: Platzierung des Steins in der
    // Spalte (Schwerkraft) und anschließend Spielerwechsel.
    // Rückgabe: false, wenn der Zug nicht möglich war (Spalte voll/ungültig);
    // in diesem Fall findet KEIN Spielerwechsel statt.
    bool playTurn(int spalte);

    // Siegrecherche in allen vier Richtungen (horizontal, vertikal, beide
    // Diagonalen): Liefert 'R' oder 'G', wenn ein Spieler vier gleiche Steine
    // in einer Reihe hat, sonst '\0'. Da das Spiel sofort bei Sieg endet,
    // kann höchstens ein Spieler vier in einer Reihe besitzen.
    char checkWin() const;

    // Liefert den Spieler, der als Nächstes am Zug ist ('R' oder 'G').
    char getCurrentPlayer() const;

    // Tauscht den aktuellen Spieler.
    void switchPlayer();

    // True, wenn das Spiel vorbei ist: Sieg oder volles Brett (Unentschieden).
    bool isGameOver() const;

    // Zugriff auf das Spielbrett (für die Ausgabe).
    const Board& getBrett() const;

private:
    Board brett;             // Spielbrett (7x6)
    char aktueller_spieler;  // 'R' (Spieler 1, rot) oder 'G' (Spieler 2, gelb)
};
