# Stimme Folge 08 „Mitternacht“: Puck (Akku-Tonlage 206 Hz), Papa Orus, Opa Gacrux, Mama Kore – alles unbearbeitet (Issue #41). Eine Fassung (≤ 89 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {1: 0.35, 2: 0.25, 3: 0.2, 4: 0.3, 5: 0.25, 7: 0.3, 8: 0.35, 9: 0.2, 10: 0.25, 11: 0.2, 12: 0.35, 13: 0.35, 14: 0.4, 15: 0.3, 16: 0.4, 17: 0.4, 18: 0.35, 19: 0.25, 20: 0.35, 21: 0.3, 22: 0.3, 23: 0.3}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
