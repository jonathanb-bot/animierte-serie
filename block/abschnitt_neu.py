#!/usr/bin/env python3
"""Einzelne Zeilen neu sprechen und in stimme.wav einsetzen, wenn ein Abschnitt neben der Tonlage liegt (#41: nur auswählen, nie bearbeiten).
    [SPRACHE=en] [VERSUCHE=3] python3 abschnitt_neu.py folge-NN VON BIS      Zeilennummern ab 0, BIS eingeschlossen, nur Erzähler-Zeilen
Schon gesprochene Versuche kommen aus dem Zwischenspeicher: VERSUCHE=5 heißt 2 neue Anfragen, wenn es vorher 3 waren.
Ersetzt nur, wenn die neue Fassung näher am Ziel liegt. Alte Fassung bleibt als stimme_alt.wav / plan_alt.json. Danach laufen die Pausen (zusammen) neu."""
import json, os, shutil, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
hier = Path(__file__).parent; ordner = hier / sys.argv[1]; von, bis = int(sys.argv[2]), int(sys.argv[3]); EN = os.environ.get("SPRACHE") == "en"
os.chdir(ordner); sys.path[:0] = [str(hier), "."]
import stimme as ST
from zeilen import zeilen, EXTRA
if EN: zeilen = json.load(open("zeilen_en.json"))
ziel = Path("en" if EN else "."); teil = zeilen[von:bis + 1]
assert all(ST.sprecher(z)[0] is None or not ST.sprecher(z)[0] for z in teil), "nur Erzähler-Zeilen"
p = json.load(open(ziel / "plan.json")); x, sr = sf.read(ziel / "stimme.wav", dtype="float32"); x = x.mean(1) if x.ndim > 1 else x
# Abschnitt in der alten Liste finden (gleiche Einteilung wie erzeugen: Gruppen zu 3, Wechsel bei Sprecher)
sp = [ST.sprecher(z)[0] for z in zeilen]; GR = [0]
for i in range(1, len(zeilen)):
    if sp[i] != sp[i - 1] or i - GR[-1] >= 3: GR.append(i)
g = GR.index(von); assert (GR + [len(zeilen)])[g + 1] == bis + 1, f"Abschnitte beginnen bei {GR}"
alt = p["abschnitte"][g][0]; ab = lambda f: abs(12 * np.log2(f / ST.COOL_HZ))
with tempfile.TemporaryDirectory() as d:
    ST.erzeugen(teil, d, gruppe=len(teil), normieren=False); n = json.load(open(Path(d) / "plan.json")); y, sy = sf.read(Path(d) / "stimme.wav", dtype="float32")
y = y.mean(1) if y.ndim > 1 else y; assert sy == sr; neu = n["abschnitte"][0]
if ab(neu[0]) >= ab(alt): sys.exit(f"behalte alt ({alt} Hz), neu wäre {neu[0]} Hz")
stueck = lambda a, z: a[int(z["start"] * sr):int((z["start"] + z["dauer"]) * sr)]
def pegel(a): r = np.sqrt(np.convolve(a ** 2, np.ones(2400) / 2400, "same")[::1200]); return float(np.median(r[r > r.max() * 0.15]))
rest = [pegel(stueck(x, z)) for i, z in enumerate(p["zeilen"]) if not sp[i] and not von <= i <= bis]
k = float(np.median(rest)) / float(np.median([pegel(stueck(y, z)) for z in n["zeilen"]])); k = min(k, 0.89 / float(np.abs(y).max()))   # eine feste Verstärkung, sonst nichts
for f in ("stimme.wav", "plan.json"): shutil.copy(ziel / f, ziel / f.replace(".", "_alt."))
t, teile, zl = 0.0, [], []
for i, z in enumerate(p["zeilen"]):
    q, a = (n["zeilen"][i - von], y * k) if von <= i <= bis else (z, x); s = stueck(a, q); off = t - q["start"]
    zl.append({**z, "start": t, "dauer": len(s) / sr, "woerter": [[w[0] + off, w[1] + off, w[2]] for w in q["woerter"]]}); teile += [s, np.zeros(int(ST.PAUSE * sr), np.float32)]; t += len(s) / sr + int(ST.PAUSE * sr) / sr
z = np.concatenate(teile); sf.write(ziel / "stimme.wav", z, sr); p["abschnitte"][g] = neu; p["zeilen"] = zl; p["dauer"] = len(z) / sr
json.dump(p, open(ziel / "plan.json", "w"), ensure_ascii=False, indent=1); print(f"ersetzt: {alt} → {neu[0]} Hz, Verstärkung {k:.2f}"); ST.zusammen(str(ziel), extra=EXTRA)
