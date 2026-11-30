# Einzelne Zeilen neu anfragen, wenn ein Abschnitt außerhalb der Akku-Tonlage (197–215 Hz) lag, und in stimme.wav + plan.json einsetzen.
# Aufruf: python3 neu_abschnitt.py A B [A B …]  (Zeilen A … B-1; GRUPPE = Zeilen pro Anfrage, Standard 2). Stimme unbearbeitet (Issue #41):
# nur ausgeschnitten und aneinandergelegt, gleiche Spitze wie die alte Spur (ein fester Faktor).
import sys, json, os, shutil; sys.path.insert(0, "..")
import numpy as np, soundfile as sf
from stimme import erzeugen
import tempfile; from pathlib import Path; from ton import gemini as G; G.CACHE = Path(tempfile.mkdtemp())
from zeilen import zeilen
args = [int(a) for a in sys.argv[1:] if not a.startswith("--")]
if not os.path.exists("stimme_vorher.wav"): shutil.copy("stimme.wav", "stimme_vorher.wav"); shutil.copy("plan.json", "plan_vorher.json")
for A, B in sorted(zip(args[::2], args[1::2]), reverse=True):   # von hinten, damit die Zeiten davor gleich bleiben
    os.makedirs(f"neu_{A}", exist_ok=True)
    erzeugen(zeilen[A:B], f"neu_{A}", gruppe=int(os.environ.get("GRUPPE", "2")))
    alt, sr = sf.read("stimme.wav", dtype="float32"); neu, sr2 = sf.read(f"neu_{A}/stimme.wav", dtype="float32"); assert sr == sr2
    pa = json.load(open("plan.json")); pn = json.load(open(f"neu_{A}/plan.json"))
    t0 = pa["zeilen"][A]["start"]; t1 = pa["zeilen"][B]["start"] if B < len(zeilen) else len(alt) / sr
    neu = neu * (np.abs(alt).max() / max(1e-6, np.abs(neu).max()))
    y = np.concatenate([alt[:int(t0 * sr)], neu, alt[int(t1 * sr):]]); d = len(neu) / sr - (t1 - t0)
    z = []
    for i, zl in enumerate(pa["zeilen"]):
        if A <= i < B:
            n = pn["zeilen"][i - A]; z.append({**zl, "text": n["text"], "start": n["start"] + t0, "dauer": n["dauer"], "woerter": [[w[0] + t0, w[1] + t0, w[2]] for w in n["woerter"]]})
        elif i >= B: z.append({**zl, "start": zl["start"] + d, "woerter": [[w[0] + d, w[1] + d, w[2]] for w in zl["woerter"]]})
        else: z.append(zl)
    sf.write("stimme.wav", y, sr)
    ab = pa.get("abschnitte", []); ab.append({"neu": [A, B], "f0": pn["abschnitte"]})
    json.dump({**pa, "dauer": len(y) / sr, "zeilen": z, "abschnitte": ab}, open("plan.json", "w"), ensure_ascii=False, indent=1)
    print(f"Zeilen {A}–{B - 1} eingesetzt: {pn['abschnitte']}, Länge {len(y) / sr:.2f} s", flush=True)
