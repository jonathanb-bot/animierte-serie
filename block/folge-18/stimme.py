# Stimme Folge 18 „Zeit anhalten“: Puck (Akku-Tonlage 206 Hz, nur Auswahl), Opa Gacrux – unbearbeitet (Issue #41). Eine Fassung (≤ 85 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {0: 0.15, 1: 0.1, 2: 0.05, 6: 0.1, 7: 0.15, 8: 0.15, 11: 0.1, 12: 0.15, 13: 0.1, 15: 0.15}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
