# Stimme Folge 07 „Handy-Zentimeter“: Puck (Akku-Tonlage 206 Hz), Mama Kore, Papa Orus, Opa Gacrux – alles unbearbeitet (Issue #41). Eine Fassung (≤ 89 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {1: 0.25, 2: 0.3, 3: 0.4, 5: 0.25, 7: 0.2, 8: 0.35, 9: 0.4, 11: 0.3, 12: 0.3, 13: 0.3, 14: 0.35, 15: 0.4, 16: 0.35, 18: 0.35, 19: 0.3, 20: 0.4, 21: 0.3, 22: 0.4}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
