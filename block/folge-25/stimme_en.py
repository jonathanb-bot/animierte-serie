# Englische Fassung (SPRACHE=en python3 stimme_en.py): Stimmen wie deutsch, unbearbeitet (#41) → en/
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
from zeilen import EXTRA
if "--nur-zusammen" not in sys.argv: erzeugen(json.load(open("zeilen_en.json")), "en", gruppe=int(os.environ.get("GRUPPE", "3")))
zusammen("en", extra=EXTRA)
