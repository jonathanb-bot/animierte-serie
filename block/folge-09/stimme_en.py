# Englische Fassung (SPRACHE=en python3 stimme_en.py): Puck in der Akku-Tonlage (nur Auswahl), Papa Orus, Mama Kore, Opa Gacrux – unbearbeitet (Issue #41) → en/.
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {1: 0.15, 6: 0.15, 10: 0.2, 14: 0.2, 20: 0.2}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "3")))
zusammen("en", extra=EXTRA)
