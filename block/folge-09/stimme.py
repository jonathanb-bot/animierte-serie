# Stimme Folge 09 „Gehalt“: Puck (Akku-Tonlage 206 Hz), Papa Orus, Mama Kore, Opa Gacrux – alles unbearbeitet (Issue #41). Eine Fassung (≤ 89 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {1: 0.15, 6: 0.15, 10: 0.2, 11: 0.1, 13: 0.1, 14: 0.2, 17: 0.1, 20: 0.2}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
