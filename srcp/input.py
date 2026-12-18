"""Konsolen-Ein-/Ausgabe für Vier Gewinnt.

Validiertes Einlesen der Spalte (1-7) sowie alle Meldungen und
Ausgaben. Die Spiellogik (game.py, board.py) kennt diese Funktionen
nicht – sie bleibt bewusst von der Oberfläche getrennt.
"""

from board import SPALTEN

# Zuordnung Spieler -> Anzeigename auf der Konsole
SPIELER_NAMEN = {"R": "Spieler 1 (R)", "G": "Spieler 2 (G)"}


def lese_spalte():
    """Liest die Spalte (1-7) für den aktuellen Zug von der Konsole ein.

    Bei ungültiger Eingabe (leer, keine Zahl, außerhalb 1-7) wird eine
    Fehlermeldung ausgegeben und neu gefragt, bis eine gültige Spalte
    eingegeben wurde. Gibt die Spalte als int zurück.

    EOF (Strg+D oder erschöpfte Pipe) und Strg+C werden sauber
    abgefangen: Meldung ausgeben und das Programm mit Exit-Code 0
    beenden – niemals ein Python-Traceback.
    """
    while True:
        try:
            eingabe = input(f"Spiele Stein in Spalte (1-{SPALTEN}): ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            print("Eingabe beendet – Spiel wird verlassen.")
            raise SystemExit(0)
        if not eingabe:
            print("Keine Eingabe – bitte eine Zahl zwischen 1 und "
                  f"{SPALTEN} eingeben.")
            continue
        try:
            spalte = int(eingabe)
        except ValueError:
            print(f"«{eingabe}» ist keine Zahl – bitte eine Zahl zwischen "
                  f"1 und {SPALTEN} eingeben.")
            continue
        if not 1 <= spalte <= SPALTEN:
            print(f"Die Spalte muss zwischen 1 und {SPALTEN} liegen.")
            continue
        return spalte


def zeige_brett(board):
    """Gibt das Brett in ASCII-Form auf der Konsole aus."""
    print(board)


def zeige_am_zug(spieler):
    """Meldet, welcher Spieler gerade am Zug ist."""
    print(f"{SPIELER_NAMEN[spieler]} ist am Zug.")


def zeige_spalte_voll(spalte):
    """Meldet, dass die gewählte Spalte voll ist."""
    print(f"Spalte {spalte} ist voll! Bitte eine andere Spalte wählen.")


def zeige_gewinn(spieler):
    """Meldet den Sieger."""
    print(f"{SPIELER_NAMEN[spieler]} gewinnt! Glückwunsch!")


def zeige_unentschieden():
    """Meldet ein Unentschieden (volles Feld ohne Sieger)."""
    print("Unentschieden! Das Feld ist voll.")


def frage_wiederholung():
    """Fragt am Spielende, ob sofort wieder gespielt werden soll (j/n).

    EOF (Strg+D oder erschöpfte Pipe) wird abgefangen und liefert
    False, damit in main.py der reguläre "Auf Wiedersehen!"-Pfad
    greift. Strg+C wird sauber abgefangen (Meldung + Exit-Code 0).
    """
    while True:
        try:
            antwort = input("Nochmal spielen? (j/n): ").strip().lower()
        except EOFError:
            print()
            return False
        except KeyboardInterrupt:
            print()
            print("Eingabe beendet – Spiel wird verlassen.")
            raise SystemExit(0)
        if antwort in ("j", "ja"):
            return True
        if antwort in ("n", "nein"):
            return False
        print("Bitte mit «j» oder «n» antworten.")