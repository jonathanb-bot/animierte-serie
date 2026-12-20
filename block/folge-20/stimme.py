# Stimme Folge 20 „Eltern-Tausch“: Puck (Akku-Tonlage 206 Hz, nur Auswahl), Mama Kore, Papa Orus – unbearbeitet (Issue #41). Eine Fassung (≤ 85 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {0: 0.15, 1: 0.1, 3: 0.05, 5: 0.1, 6: 0.1, 7: 0.15, 9: 0.1, 10: 0.1, 13: 0.1, 14: 0.15, 15: 0.15, 16: 0.2}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
