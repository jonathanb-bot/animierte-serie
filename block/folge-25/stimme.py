# Stimme: Erzähler Zubenelgenubi (#60), Figuren eigene Stimmen – Gemini, unbearbeitet (#41). Eine Fassung (≤ 89 s).
import sys; sys.path.insert(0, "..")
from stimme import erzeugen, zusammen
from zeilen import zeilen, EXTRA
if "--nur-zusammen" not in sys.argv: erzeugen(zeilen, ".", gruppe=3)
zusammen(".", extra=EXTRA)
