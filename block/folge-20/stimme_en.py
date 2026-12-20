# Englische Fassung (SPRACHE=en python3 stimme_en.py): Puck (Akku-Tonlage, nur Auswahl), Mama Kore, Papa Orus – unbearbeitet (#41) → en/.
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {0: 0.15, 1: 0.1, 3: 0.05, 5: 0.1, 6: 0.1, 7: 0.15, 9: 0.1, 10: 0.1, 13: 0.1, 14: 0.15, 15: 0.15, 16: 0.2}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "2")))
zusammen("en", extra=EXTRA)
