# Englische Fassung (SPRACHE=en python3 stimme_en.py): Puck in der Akku-Tonlage (nur Auswahl), Papa Orus, Opa Gacrux, Mama Kore – unbearbeitet (Issue #41) → en/.
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {0: 0.1, 1: 0.1, 2: 0.05, 3: 0.1, 4: 0.1, 5: 0.15, 11: 0.1, 12: 0.1, 14: 0.05, 15: 0.1, 16: 0.1, 17: 0.15, 18: 0.25}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "2")))
zusammen("en", extra=EXTRA)
