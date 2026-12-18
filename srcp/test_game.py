"""Unit-Tests für die Spiellogik von Vier Gewinnt.

Abgedeckt: Sieg horizontal, vertikal und auf beiden Diagonalen,
Unentschieden (volles Feld), volle Spalte, Eingabe-Validierung,
sauberes Ende bei EOF/Strg+C sowie eine simulierte Partie ohne
interaktive Eingabe.

Aufruf:
    python3 srcp/test_game.py
oder:
    python3 -m unittest discover srcp
"""

import contextlib
import io
import unittest
from unittest import mock

from board import Board, REIHEN, SPALTEN
from game import Game


def brett_aufbauen(brett, zuege):
    """Hilfsfunktion: legt Steine direkt aufs Brett (ohne Zug-Logik).

    `zuege` ist eine Liste von (spalte, spieler)-Paaren; die Steine
    folgen dabei dem Schwerkraft-Prinzip von place_stein().
    """
    for spalte, spieler in zuege:
        brett.place_stein(spalte, spieler)


class TestSiegPruefung(unittest.TestCase):
    """gewinn_pruefen() in allen vier Richtungen."""

    def test_sieg_horizontal(self):
        # R belegt die unterste Reihe in den Spalten 1 bis 4
        game = Game()
        for spalte in (1, 7, 2, 7, 3, 7, 4):
            self.assertTrue(game.zug_ausführen(spalte))
        self.assertEqual(game.gewinn_pruefen(), "R")
        self.assertTrue(game.spiel_vorbei())

    def test_sieg_vertikal(self):
        # R stapelt vier Steine in Spalte 1
        game = Game()
        for spalte in (1, 2, 1, 2, 1, 2, 1):
            self.assertTrue(game.zug_ausführen(spalte))
        self.assertEqual(game.gewinn_pruefen(), "R")
        self.assertTrue(game.spiel_vorbei())

    def test_sieg_diagonale(self):
        # R verbindet (Reihe 1, Sp. 1), (2, 2), (3, 3), (4, 4)
        # – diagonal aufsteigend; G dient nur als Unterbau.
        brett = Board()
        brett_aufbauen(brett, [
            (1, "R"),                       # R: Reihe 1, Spalte 1
            (2, "G"),                       # G als Unterbau
            (2, "R"),                       # R: Reihe 2, Spalte 2
            (3, "G"), (3, "G"),             # G als Unterbau (2 Stein hoch)
            (3, "R"),                       # R: Reihe 3, Spalte 3
            (4, "G"), (4, "G"), (4, "G"),   # G als Unterbau (3 Stein hoch)
            (4, "R"),                       # R: Reihe 4, Spalte 4 -> Sieg
        ])
        game = Game(brett)
        self.assertEqual(game.gewinn_pruefen(), "R")
        self.assertTrue(game.spiel_vorbei())

    def test_sieg_gegen_diagonale(self):
        # R verbindet (Reihe 1, Sp. 7), (2, 6), (3, 5), (4, 4)
        # – diagonal absteigend; G dient nur als Unterbau.
        brett = Board()
        brett_aufbauen(brett, [
            (7, "R"),
            (6, "G"),
            (6, "R"),
            (5, "G"), (5, "G"),
            (5, "R"),
            (4, "G"), (4, "G"), (4, "G"),
            (4, "R"),
        ])
        game = Game(brett)
        self.assertEqual(game.gewinn_pruefen(), "R")

    def test_kein_sieg_am_anfang(self):
        # Leeres Brett: kein Sieger, Spiel läuft
        game = Game()
        self.assertIsNone(game.gewinn_pruefen())
        self.assertFalse(game.spiel_vorbei())
        self.assertFalse(game.unentschieden())


class TestUnentschieden(unittest.TestCase):
    """Volles Feld ohne Vierer-In-Reihe."""

    def test_unentschieden_volles_feld(self):
        # Brett komplett füllen – aber in einem Muster, das in keiner
        # der vier Richtungen eine Vierer-Reihe entsteht:
        # Farbe wechselt im Rhythmus 2-2 (Muster (spalte + 2*reihe) % 4).
        brett = Board()
        for spalte in range(1, SPALTEN + 1):
            for reihe in range(REIHEN - 1, -1, -1):  # von unten nach oben
                farbe = "R" if ((spalte - 1 + 2 * reihe) % 4) < 2 else "G"
                brett.place_stein(spalte, farbe)
        self.assertTrue(brett.ist_voll())
        game = Game(brett)
        self.assertIsNone(game.gewinn_pruefen())  # niemand hat vier in Reihe
        self.assertTrue(game.spiel_vorbei())
        self.assertTrue(game.unentschieden())


class TestSpaltenUndZuege(unittest.TestCase):
    """place_stein(), volle Spalten, Spielerwechsel."""

    def test_spalte_voll(self):
        brett = Board()
        # Spalte 1 komplett füllen
        for _ in range(REIHEN):
            self.assertTrue(brett.place_stein(1, "R"))
        self.assertTrue(brett.spalte_voll(1))
        # siebter Stein in volle Spalte wird abgelehnt
        self.assertFalse(brett.place_stein(1, "G"))
        # andere Spalten sind noch frei
        self.assertFalse(brett.spalte_voll(2))
        # ungültige Spalten werden abgelehnt
        self.assertFalse(brett.place_stein(0, "R"))
        self.assertFalse(brett.place_stein(SPALTEN + 1, "R"))

    def test_stein_faellt_nach_unten(self):
        brett = Board()
        brett.place_stein(3, "R")
        brett.place_stein(3, "G")
        # unterste Zelle von Spalte 3 zuerst belegt, darüber frei
        self.assertEqual(brett.feld[REIHEN - 1][2], "R")
        self.assertEqual(brett.feld[REIHEN - 2][2], "G")
        self.assertEqual(brett.feld[REIHEN - 3][2], " ")

    def test_spieler_wechseln_nach_zug(self):
        game = Game()
        self.assertEqual(game.aktueller_spieler(), "R")
        game.zug_ausführen(1)
        self.assertEqual(game.aktueller_spieler(), "G")
        game.zug_ausführen(2)
        self.assertEqual(game.aktueller_spieler(), "R")

    def test_zug_in_voller_spalte_ablehnen(self):
        game = Game()
        # Spalte 1 abwechselnd sechs Steine lang füllen
        for _ in range(REIHEN):
            self.assertTrue(game.zug_ausführen(1))
        self.assertTrue(game.brett.spalte_voll(1))
        spieler_danach = game.aktueller_spieler()
        # weiterer Zug in die volle Spalte: abgelehnt, Spieler bleibt gleich
        self.assertFalse(game.zug_ausführen(1))
        self.assertEqual(game.aktueller_spieler(), spieler_danach)


class TestSimuliertePartie(unittest.TestCase):
    """Komplettes Spiel ohne interaktive Eingabe."""

    def test_partie_endet_mit_sieger(self):
        # Skriptierte Partie: R zieht Spalten 1,2,3,4 (G füllt Spalte 7),
        # R gewinnt horizontal in der untersten Reihe.
        game = Game()
        for spalte in (1, 7, 2, 7, 3, 7, 4):
            self.assertTrue(game.zug_ausführen(spalte))
        self.assertEqual(game.gewinn_pruefen(), "R")
        self.assertTrue(game.spiel_vorbei())


class TestEingabeValidierung(unittest.TestCase):
    """lese_spalte() fragt bei ungültiger Eingabe neu."""

    def test_lese_spalte_validiert(self):
        # nacheinander: Buchstaben, leer, zu klein, zu groß, gültig
        eingaben = ["abc", "", "0", "8", "4"]
        with mock.patch("builtins.input", side_effect=eingaben), \
                contextlib.redirect_stdout(io.StringIO()):
            from input import lese_spalte
            self.assertEqual(lese_spalte(), 4)


class TestEingabeRobustheit(unittest.TestCase):
    """EOF (Strg+D / erschöpfte Pipe) und Strg+C dürfen nie crashen."""

    def test_lese_spalte_bei_eof_systemexit(self):
        stdout = io.StringIO()
        with mock.patch("builtins.input", side_effect=EOFError), \
                contextlib.redirect_stdout(stdout):
            from input import lese_spalte
            with self.assertRaises(SystemExit) as ctx:
                lese_spalte()
        self.assertEqual(ctx.exception.code, 0)
        self.assertIn("Eingabe beendet", stdout.getvalue())

    def test_lese_spalte_bei_keyboardinterrupt_systemexit(self):
        stdout = io.StringIO()
        with mock.patch("builtins.input", side_effect=KeyboardInterrupt), \
                contextlib.redirect_stdout(stdout):
            from input import lese_spalte
            with self.assertRaises(SystemExit) as ctx:
                lese_spalte()
        self.assertEqual(ctx.exception.code, 0)

    def test_frage_wiederholung_bei_eof_liefert_false(self):
        with mock.patch("builtins.input", side_effect=EOFError), \
                contextlib.redirect_stdout(io.StringIO()):
            from input import frage_wiederholung
            self.assertFalse(frage_wiederholung())

    def test_frage_wiederholung_bei_keyboardinterrupt_systemexit(self):
        stdout = io.StringIO()
        with mock.patch("builtins.input", side_effect=KeyboardInterrupt), \
                contextlib.redirect_stdout(stdout):
            from input import frage_wiederholung
            with self.assertRaises(SystemExit) as ctx:
                frage_wiederholung()
        self.assertEqual(ctx.exception.code, 0)


if __name__ == "__main__":
    unittest.main()