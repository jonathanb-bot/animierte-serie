# Stimme Folge 06 „Nein“: Puck (Akku-Tonlage 206 Hz), Mama Kore, Opa Gacrux, Papa Orus – alles unbearbeitet (Issue #41). Eine Fassung (≤ 89 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {1: 0.3, 2: 0.2, 3: 0.35, 5: 0.2, 7: 0.2, 8: 0.35, 9: 0.35, 10: 0.2, 12: 0.2, 13: 0.35, 15: 0.3, 16: 0.35, 17: 0.4, 18: 0.3, 19: 0.4, 20: 0.3, 21: 0.4, 22: 0.3, 23: 0.4}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
