# Stimme Folge 10 „Rückwärts“: Puck (Akku-Tonlage 206 Hz), Papa Orus, Mama Kore, Opa Gacrux – alles unbearbeitet (Issue #41). Eine Fassung (≤ 89 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {1: 0.1, 2: 0.15, 7: 0.1, 12: 0.2, 13: 0.1, 16: 0.15, 19: 0.15}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
