# Englische Fassung (SPRACHE=en python3 stimme_en.py): Puck in der Akku-Tonlage (nur Auswahl), Papa Orus, Mama Kore, Opa Gacrux – unbearbeitet (Issue #41) → en/.
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {13: 0.15}   # EN: Zusatzpausen raus, sonst über 89 s (YouTube)
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "2")))
zusammen("en", extra=EXTRA)
