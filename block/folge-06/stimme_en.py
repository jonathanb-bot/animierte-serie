# Englische Fassung (SPRACHE=en python3 stimme_en.py): Puck in der Akku-Tonlage (206 Hz, nur Auswahl), Mama Kore, Opa Gacrux, Papa Orus,
# alles unbearbeitet (Issue #41) → en/. Englisch liegt Puck tiefer, deshalb kleine Abschnitte (gruppe=2).
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {1: 0.3, 2: 0.2, 3: 0.35, 5: 0.2, 7: 0.2, 8: 0.35, 9: 0.35, 10: 0.2, 12: 0.2, 13: 0.35, 15: 0.3, 16: 0.35, 17: 0.4, 18: 0.3, 19: 0.4, 20: 0.3, 21: 0.4, 22: 0.3, 23: 0.4}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "2")))
zusammen("en", extra=EXTRA)
