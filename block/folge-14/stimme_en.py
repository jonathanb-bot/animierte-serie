# Englische Fassung (SPRACHE=en python3 stimme_en.py): Puck in der Akku-Tonlage (nur Auswahl), Papa Orus, Opa Gacrux, Mama Kore – unbearbeitet (Issue #41) → en/.
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {1: 0.05, 4: 0.05, 6: 0.1, 8: 0.1, 9: 0.15, 10: 0.1, 12: 0.1, 13: 0.1, 14: 0.1, 16: 0.1, 17: 0.1, 18: 0.15, 19: 0.1}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "2")))
zusammen("en", extra=EXTRA)
