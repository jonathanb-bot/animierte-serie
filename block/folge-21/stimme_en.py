# Englische Fassung Folge 21 (SPRACHE=en python3 stimme_en.py): Geschichte → Orus (neutral, THEMA), Opa Gacrux – unbearbeitet (#41) → en/
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {0: 0.2, 1: 0.1, 2: 0.15, 3: 0.15, 4: 0.1, 5: 0.15, 6: 0.1, 7: 0.15, 8: 0.2, 9: 0.1, 11: 0.15, 12: 0.1, 13: 0.15, 14: 0.15, 15: 0.1, 16: 0.15, 17: 0.1, 18: 0.05}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "3")))
zusammen("en", extra=EXTRA)
