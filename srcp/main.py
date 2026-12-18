"""Einstiegspunkt für Vier Gewinnt.

Enthält nur die Spiel-Loop: Eingabe einlesen -> Zug ausführen ->
Zustand prüfen -> bei Spielende ausgeben. Die Spielregeln liegen in
game.py, der Brettzustand in board.py, die Ein-/Ausgabe in input.py.
"""

from game import Game
from input import (frage_wiederholung, lese_spalte, zeige_am_zug,
                   zeige_brett, zeige_gewinn, zeige_spalte_voll,
                   zeige_unentschieden)


def eine_runde_spielen():
    """Spielt eine Partie bis zum Ende (Sieg oder Unentschieden)."""
    game = Game()
    while True:
        zeige_brett(game.brett)
        zeige_am_zug(game.aktueller_spieler())
        spalte = lese_spalte()
        if not game.zug_ausführen(spalte):
            # Spalte voll: melden und beim nächsten Schleifendurchlauf
            # erneut fragen
            zeige_spalte_voll(spalte)
            continue
        gewinner = game.gewinn_pruefen()
        if gewinner is not None:
            zeige_brett(game.brett)
            zeige_gewinn(gewinner)
            return
        if game.spiel_vorbei():
            # Feld voll, niemand hat vier in einer Reihe
            zeige_brett(game.brett)
            zeige_unentschieden()
            return


def main():
    """Hauptprogramm: Begrüßung und Spiel-Loop mit Wiederholung."""
    print("Willkommen bei Vier Gewinnt!")
    print("Spieler 1 (R) vs. Spieler 2 (G)")
    print("Wer vier Steine in einer Reihe verbindet (horizontal, "
          "vertikal oder diagonal), gewinnt.")
    print()
    while True:
        eine_runde_spielen()
        if not frage_wiederholung():
            print("Auf Wiedersehen!")
            return


if __name__ == "__main__":
    main()