# Stimme Folge 21 „Die Geisterarmee“: Geschichts-Folge → neutraler Erzähler Orus (THEMA = "geschichte", Jonathan 16.12.), Opa Gacrux –
# Gemini, unbearbeitet (Issue #41). Eine Fassung (≤ 85 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen
EXTRA = {0: 0.2, 1: 0.1, 2: 0.15, 3: 0.15, 4: 0.1, 5: 0.15, 6: 0.1, 7: 0.15, 8: 0.2, 9: 0.1, 11: 0.15, 12: 0.1, 13: 0.15, 14: 0.15, 15: 0.1, 16: 0.15, 17: 0.1, 18: 0.05}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
