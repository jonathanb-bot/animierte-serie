# Stimme Folge 13 „Festhalten“: Puck (Akku-Tonlage 206 Hz), Papa Orus, Opa Gacrux, Mama Kore – alles unbearbeitet (Issue #41). Eine Fassung (≤ 89 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {1: 0.1, 2: 0.15, 4: 0.2, 6: 0.1, 10: 0.15, 12: 0.15, 13: 0.15, 15: 0.15, 16: 0.1, 18: 0.15, 19: 0.2}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
