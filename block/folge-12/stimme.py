# Stimme Folge 12 „Gemüse“: Puck (Akku-Tonlage 206 Hz), Mama Kore, Papa Orus, Opa Gacrux – alles unbearbeitet (Issue #41). Eine Fassung (≤ 89 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {1: 0.1, 2: 0.15, 4: 0.1, 5: 0.15, 11: 0.15, 12: 0.15, 13: 0.2, 15: 0.1}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
