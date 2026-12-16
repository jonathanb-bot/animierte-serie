# Stimme Folge 17 „Der Tunnel“: Puck (Akku-Tonlage 206 Hz, nur Auswahl), Frau Kore (mama:), ich heute Opa Gacrux – unbearbeitet (Issue #41). Eine Fassung (≤ 85 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {0: 0.1, 1: 0.1, 2: 0.05, 3: 0.1, 4: 0.1, 5: 0.15, 11: 0.1, 12: 0.1, 14: 0.05, 15: 0.1, 16: 0.1, 17: 0.15, 18: 0.25}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
