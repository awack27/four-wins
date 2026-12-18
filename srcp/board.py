"""Brett / Spielfeldzustand für Vier Gewinnt.

Verwaltet das 7x6-Feld und die Stein-Platzierung nach dem
Schwerkraft-Prinzip (Steine fallen in die unterste freie Position).
Keine Spielregeln und keine Ein-/Ausgabe in diesem Modul.
"""

SPALTEN = 7  # Anzahl Spalten (vom Spieler mit 1-7 angegeben)
REIHEN = 6   # Anzahl Reihen (6 Reihen pro Spalte)
LEER = " "   # Zeichen für eine leere Zelle


class Board:
    """Verwaltet den Zustand des 7x6-Spielfelds.

    Intern liegt das Feld als `self.feld[reihe][spalte]` (Liste von
    Listen): `reihe` läuft von oben (0) nach unten (REIHEN - 1),
    `spalte` von links (0) nach rechts (SPALTEN - 1). Leere Zellen
    enthalten `LEER` (" "), belegte Zellen den Spieler ("R" oder "G").
    """

    def __init__(self):
        # Feld mit leeren Zellen befüllen
        self.feld = [[LEER] * SPALTEN for _ in range(REIHEN)]

    def place_stein(self, spalte, spieler):
        """Legt den Stein in die unterste freie Position der Spalte.

        `spalte` ist die vom Spieler eingelesene Nummer (1-7).
        Gibt True zurück, wenn der Stein gelegt wurde, sonst False
        (Spalte voll oder ungültige Spalte).
        """
        if not 1 <= spalte <= SPALTEN:
            return False  # ungültige Spalte
        if self.spalte_voll(spalte):
            return False
        spalte_index = spalte - 1
        # Von unten nach oben suchen: unterste freie Position
        for reihe in range(REIHEN - 1, -1, -1):
            if self.feld[reihe][spalte_index] == LEER:
                self.feld[reihe][spalte_index] = spieler
                return True
        return False  # unerreichbar, da volle Spalten oben abgefangen werden

    def spalte_voll(self, spalte):
        """Gibt True zurück, wenn die Spalte (1-7) keine freie Zelle mehr hat.

        Ungültige Spalten (außerhalb 1-7) gelten derart als "voll",
        dass kein Stein mehr platziert werden kann.
        """
        if not 1 <= spalte <= SPALTEN:
            return True
        return all(self.feld[reihe][spalte - 1] != LEER
                   for reihe in range(REIHEN))

    def ist_voll(self):
        """Gibt True zurück, wenn das gesamte Feld belegt ist.

        Grundlage für die Unentschieden-Erkennung.
        """
        return all(self.spalte_voll(s) for s in range(1, SPALTEN + 1))

    def __str__(self):
        """ASCII-Darstellung des Bretts für die Konsole.

        Aufbau (angelehnt an die Planung): Spaltenkopf, dann im
        Wechsel Zeilen und Trennlinien, von oben (Reihe 6) nach
        unten (Reihe 1).
        """
        trenner = "+" + "---+" * SPALTEN
        kopf = "  " + "   ".join(str(nr) for nr in range(1, SPALTEN + 1))
        zeilen = [kopf, trenner]
        for reihe in range(REIHEN):  # Anzeige von oben nach unten
            zellen = "".join(f" {zelle} |" for zelle in self.feld[reihe])
            zeilen.append("|" + zellen)
            zeilen.append(trenner)
        return "\n".join(zeilen)