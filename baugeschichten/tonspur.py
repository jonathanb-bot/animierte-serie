"""Sprechspur einer Baugeschichten-Folge zusammensetzen: jede Zeile (unbearbeitet, #41) an ihren Platz im Takt legen.

    python3 baugeschichten/tonspur.py museum      # → baugeschichten/folge01-museum/stimme/stimme_spur.flac
Musik und Geräusche (von Jonathan als MP3) kommen später dazu; die Stimme wird dabei nie verändert.
"""
import ast
import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL / "baugeschichten" / "blender"))
import takt  # noqa: E402

FOLGEN = {"museum": ("baugeschichten/blender/film_museum.py", "baugeschichten/folge01-museum")}


def einst_laden(pfad):
    baum = ast.parse(open(WURZEL / pfad).read())
    for k in baum.body:
        if isinstance(k, ast.Assign) and getattr(k.targets[0], "id", "") == "EINST":
            return ast.literal_eval(k.value)
    raise RuntimeError("EINST nicht gefunden")


def bauen(folge):
    film, ordner = FOLGEN[folge]
    einst = einst_laden(film)
    stimme = json.load(open(WURZEL / ordner / "stimme" / "stimme.json"))
    sch = takt.schnitte(einst, stimme)
    sr = None
    spur = None
    for k, z in enumerate(stimme["zeilen"]):
        y, r = sf.read(str(WURZEL / ordner / "stimme" / z["datei"]), dtype="float32")
        if y.ndim > 1:
            y = y.mean(axis=1)
        if spur is None:
            sr = r
            spur = np.zeros(int(round(sch[-1][1] * sr)) + 1, dtype=np.float32)
        a = int(round(sch[k][2] * sr))
        b = min(len(spur), a + len(y))
        spur[a:b] += y[:b - a]
    ziel = WURZEL / ordner / "stimme" / "stimme_spur.flac"
    sf.write(str(ziel), spur, sr, subtype="PCM_24")
    print("Sprechspur %.2f s, Spitze %.2f → %s" % (len(spur) / sr, float(np.abs(spur).max()), ziel.relative_to(WURZEL)))
    return ziel


if __name__ == "__main__":
    bauen(sys.argv[1] if len(sys.argv) > 1 else "museum")
