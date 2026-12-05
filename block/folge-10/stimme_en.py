# Englische Fassung (SPRACHE=en python3 stimme_en.py): Puck in der Akku-Tonlage (nur Auswahl), Papa Orus, Mama Kore, Opa Gacrux – unbearbeitet (Issue #41) → en/.
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {1: 0.1, 2: 0.15, 12: 0.2, 16: 0.15, 19: 0.15}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=int(os.environ.get("GRUPPE", "3")))
zusammen("en", extra=EXTRA)
# Über 89 s → Zeilen weglassen statt Stimme bearbeiten (Issue #41): erst Stolpern (8), dann Flugzeuge (11). Render/Ton mit en/plan_yt.json.
zusammen("en", extra=EXTRA, yt=True, ohne=[set(), {8}, {8, 11}])
