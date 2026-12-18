#pragma once

#include "board.h"

// Modul für Konsolen-Ein-/Ausgabe: Einlesen und Validieren der Benutzereingabe
// sowie Ausgabe von Brett und Spiel-Meldungen. Die Spiellogik liegt in
// Game/Board und bleibt von der Ein-/Ausgabe getrennt.
namespace input {

// Liest eine gültige Spaltennummer (1–7) von std::cin ein.
// Bei ungültiger Eingabe (keine Zahl, außerhalb 1–7) wird der Eingabe-Puffer
// bereinigt und neu gefragt. Bei Eingabe-Ende (EOF, z. B. aufgebrauchte Pipe)
// wird das Spiel mit einer Meldung sauber beendet.
int readColumn();

// Gibt das Brett auf der Konsole aus (delegiert an Board::print()).
void printBoard(const Board& brett);

// Ausgabe der Spiel-Meldungen.
void zeigeSpalteVoll();               // "Spalte voll!"
void zeigeGewinn(int spielernummer);  // "Spieler 1 gewinnt!" / "Spieler 2 gewinnt!"
void zeigeUnentschieden();            // "Unentschieden!"

}  // namespace input
