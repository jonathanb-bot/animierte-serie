# Englische Fassung (SPRACHE=en python3 stimme_en.py): Puck in der Akku-Tonlage (206 Hz, nur Auswahl), Mama Kore, Papa Orus, Opa Gacrux (Folge 07),
# alles unbearbeitet (Issue #41) → en/. Englisch liegt Puck tiefer, deshalb kleine Abschnitte (gruppe=2).
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {1: 0.25, 2: 0.3, 3: 0.4, 5: 0.25, 7: 0.2, 8: 0.35, 9: 0.4, 11: 0.3, 12: 0.3, 13: 0.3, 14: 0.35, 15: 0.4, 16: 0.35, 18: 0.35, 19: 0.3, 20: 0.4, 21: 0.3, 22: 0.4}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "2")))
zusammen("en", extra=EXTRA)
