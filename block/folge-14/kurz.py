# Eine Fassung ≤ 85 s (aktuell.md 12.12.): Zeilen 8 („Nur Opa wird ganz blass“) und 16 („Nur Opa grinst“) weglassen – Bild zeigt beides trotzdem.
# Stimme unbearbeitet (Issue #41), nur Zeilen weggelassen. → stimme_yt.wav + plan_yt.json (= einzige Fassung)
import sys, os, json; sys.path.insert(0, "..")
from stimme import zusammen
EN = os.environ.get("SPRACHE") == "en"
EXTRA = {1: 0.05, 4: 0.05, 6: 0.1, 8: 0.1, 9: 0.15, 10: 0.1, 12: 0.1, 13: 0.1, 14: 0.1, 16: 0.1, 17: 0.1, 18: 0.15, 19: 0.1}
zusammen("en" if EN else ".", extra=EXTRA, yt=True, ohne=[{8, 16}], ziel=float(os.environ.get("ZIEL", "83.3")))
