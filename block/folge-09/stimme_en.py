# Englische Fassung (SPRACHE=en python3 stimme_en.py): Puck in der Akku-Tonlage (nur Auswahl), Papa Orus, Mama Kore, Opa Gacrux – unbearbeitet (Issue #41) → en/.
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {1: 0.35, 2: 0.3, 3: 0.25, 5: 0.3, 6: 0.35, 7: 0.25, 8: 0.25, 9: 0.3, 10: 0.35, 11: 0.3, 13: 0.3, 14: 0.35, 15: 0.3, 16: 0.25, 17: 0.3, 18: 0.3, 19: 0.3, 20: 0.4, 21: 0.3, 22: 0.25}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "3")))
zusammen("en", extra=EXTRA)
