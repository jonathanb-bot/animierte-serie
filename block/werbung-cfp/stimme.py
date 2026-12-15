# Stimme „Crash for Parts“: Puck (Akku-Tonlage, nur Auswahl, unbearbeitet #41), alle Zeilen in einer Anfrage (flüssig, spart Kontingent).
# Deutsch: python3 stimme.py   ·   Englisch: SPRACHE=en python3 stimme.py  → en/
import sys, os, json; sys.path.insert(0, "..")
from stimme import erzeugen
EN = os.environ.get("SPRACHE") == "en"; O = "en" if EN else "."; os.makedirs(O, exist_ok=True)
if EN: zeilen = json.load(open("zeilen_en.json"))
else: from zeilen import zeilen
erzeugen(zeilen, O, gruppe=int(os.environ.get("GRUPPE", "3")))
