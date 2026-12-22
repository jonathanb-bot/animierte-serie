# Deutsch: Abschnitt (Zeilen A … B-1) neu anfragen (kleinere Gruppen, frische Versuche) und in stimme.wav + plan.json einsetzen,
# nur wenn die neue Tonlage näher an der Akku-Tonlage (206 Hz) liegt. Stimme unbearbeitet (Issue #41): nur ausgeschnitten und aneinandergelegt.
import sys, json, os, shutil; sys.path.insert(0, ".."); sys.path.insert(0, "../..")
import numpy as np, soundfile as sf
import os
if os.path.exists("szene.js") and "zweiD" not in open("szene.js").read(): os.environ.setdefault("ERZAEHLER", "puck")   # alte Blockfiguren-Folge: Puck behalten (seit 20.12. Zubenelgenubi)
from stimme import erzeugen
import tempfile; from pathlib import Path; from ton import gemini as G; G.CACHE = Path(tempfile.mkdtemp())
A, B = int(sys.argv[1]), int(sys.argv[2])
ns = {}; exec(open("zeilen.py", encoding="utf-8").read(), ns); zeilen = [z[0] for z in ns["Z"]]
os.makedirs("neu", exist_ok=True)
if "--nur-einsetzen" not in sys.argv: erzeugen(zeilen[A:B], "neu", gruppe=int(os.environ.get("GRUPPE", 3)))
alt, sr = sf.read("stimme.wav", dtype="float32"); neu, sr2 = sf.read("neu/stimme.wav", dtype="float32"); assert sr == sr2
pa = json.load(open("plan.json")); pn = json.load(open("neu/plan.json"))
print("alt:", pa["abschnitte"][:3], "neu:", pn["abschnitte"])
t0 = pa["zeilen"][A]["start"]; t1 = pa["zeilen"][B]["start"] if B < len(zeilen) else len(alt) / sr
neu = neu * (np.abs(alt).max() / max(1e-6, np.abs(neu).max()))   # gleicher fester Faktor wie die alte Spur
y = np.concatenate([alt[:int(t0 * sr)], neu, alt[int(t1 * sr):]]); d = len(neu) / sr - (t1 - t0)
z = []
for i, zl in enumerate(pa["zeilen"]):
    if A <= i < B:
        n = pn["zeilen"][i - A]; z.append({"text": n["text"], "start": n["start"] + t0, "dauer": n["dauer"], "woerter": [[w[0] + t0, w[1] + t0, w[2]] for w in n["woerter"]]})
    elif i >= B: z.append({**zl, "start": zl["start"] + d, "woerter": [[w[0] + d, w[1] + d, w[2]] for w in zl["woerter"]]})
    else: z.append(zl)
if not os.path.exists("stimme_vorher.wav"): shutil.copy("stimme.wav", "stimme_vorher.wav"); shutil.copy("plan.json", "plan_vorher.json")
sf.write("stimme.wav", y, sr)
json.dump({**pa, "dauer": len(y) / sr, "zeilen": z, "abschnitte": pn["abschnitte"] + pa["abschnitte"][1:]}, open("plan.json", "w"), ensure_ascii=False, indent=1)
print("eingesetzt, Länge", round(len(y) / sr, 2))
