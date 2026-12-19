# Englische Fassung Folge 19 (SPRACHE=en python3 stimme_en.py): Geschichte → Orus (neutral, THEMA), Papa Charon, Opa Gacrux – unbearbeitet (#41) → en/
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {0: 0.15, 1: 0.1, 2: 0.15, 3: 0.05, 4: 0.1, 5: 0.15, 6: 0.2, 7: 0.1, 9: 0.15, 10: 0.1, 11: 0.15, 12: 0.1, 13: 0.2, 15: 0.1, 16: 0.15}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "2")))
zusammen("en", extra=EXTRA)
