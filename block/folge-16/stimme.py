# Stimme Folge 16 „Tunnel“: Puck (Akku-Tonlage 206 Hz, nur Auswahl), Papa Orus, Opa Gacrux, Mama Kore – unbearbeitet (Issue #41). Eine Fassung (≤ 85 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {1: 0.1, 3: 0.05, 5: 0.05, 8: 0.1, 9: 0.1, 10: 0.15, 11: 0.1, 13: 0.1, 14: 0.15, 15: 0.15, 16: 0.1}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
