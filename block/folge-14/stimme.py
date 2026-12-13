# Stimme Folge 14 „Kinder-Bürgermeister“: Puck (Akku-Tonlage 206 Hz, nur Auswahl), Papa Orus, Opa Gacrux, Mama Kore – unbearbeitet (Issue #41). Eine Fassung (≤ 85 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {1: 0.05, 4: 0.05, 6: 0.1, 8: 0.1, 9: 0.15, 10: 0.1, 12: 0.1, 13: 0.1, 14: 0.1, 16: 0.1, 17: 0.1, 18: 0.15, 19: 0.1}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
