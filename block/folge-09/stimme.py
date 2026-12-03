# Stimme Folge 09 „Gehalt“: Puck (Akku-Tonlage 206 Hz), Papa Orus, Mama Kore, Opa Gacrux – alles unbearbeitet (Issue #41). Eine Fassung (≤ 89 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {1: 0.35, 2: 0.3, 3: 0.25, 5: 0.3, 6: 0.35, 7: 0.25, 8: 0.25, 9: 0.3, 10: 0.35, 11: 0.3, 13: 0.3, 14: 0.35, 15: 0.3, 16: 0.25, 17: 0.3, 18: 0.3, 19: 0.3, 20: 0.4, 21: 0.3, 22: 0.25}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
