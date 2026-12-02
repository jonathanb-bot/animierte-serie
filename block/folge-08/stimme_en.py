# Englische Fassung (SPRACHE=en python3 stimme_en.py): Puck in der Akku-Tonlage (nur Auswahl), Papa Orus, Opa Gacrux, Mama Kore – unbearbeitet (Issue #41) → en/.
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {1: 0.35, 2: 0.25, 3: 0.2, 4: 0.3, 5: 0.25, 7: 0.3, 8: 0.35, 9: 0.2, 10: 0.25, 11: 0.2, 12: 0.35, 13: 0.35, 14: 0.4, 15: 0.3, 16: 0.4, 17: 0.4, 18: 0.35, 19: 0.25, 20: 0.35, 21: 0.3, 22: 0.3}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "3")))
zusammen("en", extra=EXTRA)
