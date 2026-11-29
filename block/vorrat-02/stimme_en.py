# Englische Fassung (SPRACHE=en python3 stimme_en.py): Puck in der Akku-Tonlage 206 Hz (stimme.py), unbearbeitet (Issue #41) → en/
# Ohne A/B/C-Frage (Issue #45): endet mit Zeile 20, eine Fassung für alle Plattformen (≤ 89 s).
import sys, json, os; sys.path.insert(0, ".."); os.makedirs("en", exist_ok=True)
from stimme import erzeugen, zusammen
zeilen = json.load(open("zeilen_en.json"))
EXTRA = {0: 0.15, 3: 0.3, 5: 0.25, 7: 0.35, 9: 0.25, 11: 0.25, 13: 0.3, 15: 0.35, 16: 0.3, 17: 0.45, 18: 0.2, 19: 0.3, 20: 0.45}
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, "en", gruppe=5)
zusammen("en", extra=EXTRA)
