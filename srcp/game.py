"""Spiellogik für Vier Gewinnt.

Kernstück ist die Siegprüfung in allen vier Richtungen
(horizontal, vertikal und beide Diagonalen) sowie die
Unentschieden-Erkennung über das volle Brett (board.py).
"""

from board import Board, LEER, REIHEN, SPALTEN

SPIELER = ("R", "G")  # Spieler 1 (rot) beginnt, Spieler 2 (gelb) ist zweiter


class Game:
    """Kapselt das Spiel: Brett, aktueller Spieler und Spielregeln."""

    def __init__(self, brett=None):
        # Entweder ein eigenes frisches Brett oder (für Tests) ein übergebenes Brett
        self.brett = brett if brett is not None else Board()
        self._aktueller_spieler = SPIELER[0]  # Spieler 1 ("R") beginnt

    def aktueller_spieler(self):
        """Gibt den Spieler ("R" oder "G") zurück, der am Zug ist."""
        return self._aktueller_spieler

    def spieler_wechseln(self):
        """Lässt den Spieler wechseln (R wird G, G wird R)."""
        if self._aktueller_spieler == SPIELER[0]:
            self._aktueller_spieler = SPIELER[1]
        else:
            self._aktueller_spieler = SPIELER[0]

    def zug_ausführen(self, spalte):
        """Führt den Zug des aktuellen Spielers aus.

        Der Stein wird in der Spalte (1-7) platziert und danach der
        Spieler gewechselt. Gibt True zurück, wenn der Zug ausführbar
        war, sonst False (Spalte voll oder ungültige Spalte – in dem
        Fall bleibt der aktuelle Spieler unverändert).
        """
        if self.brett.place_stein(spalte, self._aktueller_spieler):
            self.spieler_wechseln()
            return True
        return False

    def gewinn_pruefen(self):
        """Prüft das gesamte Brett auf vier Steine in einer Reihe.

        Durchsuchte Richtungen: horizontal, vertikal sowie beide
        Diagonalen. Gibt den Gewinner ("R" oder "G") zurück oder
        None, wenn noch niemand vier in einer Reihe hat.
        """
        # Richtungen: nach rechts, nach unten, Diag. rechts-unten,
        # Diag. links-unten (abgedeckt sind damit alle Vierer-Linien)
        richtungen = ((0, 1), (1, 0), (1, 1), (1, -1))
        for reihe in range(REIHEN):
            for spalte in range(SPALTEN):
                spieler = self.brett.feld[reihe][spalte]
                if spieler == LEER:
                    continue
                for dr, ds in richtungen:
                    # prüfen, ob die Vierer-Linie ins Brett passt
                    end_reihe = reihe + 3 * dr
                    end_spalte = spalte + 3 * ds
                    if not (0 <= end_reihe < REIHEN
                            and 0 <= end_spalte < SPALTEN):
                        continue
                    if all(self.brett.feld[reihe + i * dr][spalte + i * ds]
                           == spieler for i in range(4)):
                        return spieler
        return None

    def spiel_vorbei(self):
        """Gibt True zurück, wenn das Spiel vorbei ist.

        Das ist der Fall, wenn jemand gewonnen hat oder das Feld voll
        ist (Unentschieden).
        """
        return self.gewinn_pruefen() is not None or self.brett.ist_voll()

    def unentschieden(self):
        """Gibt True zurück, wenn das Spiel vorbei ist und niemand gewonnen hat."""
        return self.gewinn_pruefen() is None and self.brett.ist_voll()