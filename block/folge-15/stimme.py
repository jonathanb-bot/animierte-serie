# Stimme Folge 15 „Goldener Stift“: Puck (Akku-Tonlage 206 Hz, nur Auswahl), Papa Orus, Opa Gacrux, Mama Kore – unbearbeitet (Issue #41). Eine Fassung (≤ 85 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {1: 0.1, 3: 0.05, 5: 0.05, 8: 0.1, 10: 0.15, 11: 0.15, 12: 0.1, 14: 0.1, 16: 0.15, 17: 0.2}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
