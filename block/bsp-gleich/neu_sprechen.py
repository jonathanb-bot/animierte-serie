# Eine Erzähler-Zeile neu sprechen, wenn Gemini ein Wort falsch gesagt hat (z. B. „dreiundsiebzig“ statt „zweiundsiebzig“).
# Auswahl nach Spracherkennung UND Tonlage (#41: nur auswählen, nie bearbeiten; nur eine feste Verstärkung wie abschnitt_neu.py).
#   python3 neu_sprechen.py ZEILE "muster1" ["muster2" …] [--versuche N]
# Jedes Muster (Regex, ohne Groß/klein) muss in der Erkennung vorkommen. Danach laufen die Pausen (zusammen) neu.
import sys, os, json, re, shutil
from pathlib import Path
import numpy as np, soundfile as sf
os.chdir(Path(__file__).resolve().parent); sys.path[:0] = [str(Path("..").resolve()), str(Path("../..").resolve()), "."]
import stimme as ST
from ton import gemini as G, audio as A
from zeilen import zeilen, EXTRA

arg = sys.argv[1:]; N = 4
if "--versuche" in arg: i = arg.index("--versuche"); N = int(arg[i + 1]); del arg[i:i + 2]
L, muss = int(arg[0]), arg[1:]
assert ST.sprecher(zeilen[L])[0] is None, "nur Erzähler-Zeilen"
G.stimm_kette = lambda y: y; G._rauschtor = lambda y, **k: y.astype(np.float32); G.MAX_PAUSE = 0.35
G.figur_setzen(ST.COOL); G.STIL = G.STIL.replace(G.NORMAL, ST.VOLL); MARKE = "Nur den Text sprechen"; basis = G.STIL

from faster_whisper import WhisperModel
import scipy.signal as ss
M = WhisperModel("medium", device="cpu", compute_type="int8")
def hoeren(y):
    segs, _ = M.transcribe(ss.resample_poly(y, 1, 3).astype(np.float32), language="de", beam_size=5)
    return " ".join(s.text for s in segs).strip()

gewaehlt = None
for v in range(20, 20 + N):   # eigene Versuchsnummern → eigene Zwischenspeicher-Schlüssel (erzeugen nutzt 0…)
    G.STIL = basis.replace(MARKE, " " * (v + 11) + MARKE)
    o = G.sprechen([zeilen[L]], [0], stimme=ST.COOL_STIMME, anfragen=1)
    y = np.concatenate([g.audio for g in o]); fs = ST._f0s(y, A.SR); f0 = float(np.median(fs)); ab = abs(12 * np.log2(f0 / ST.COOL_HZ))
    h = hoeren(y); ok = all(re.search(m, h, re.I) for m in muss) and ab <= ST.COOL_HT and len(fs) >= 20
    print(f"Versuch {v}: {f0:.0f} Hz ({ab:.1f} HT) | {h} | {'OK' if ok else 'nein'}", flush=True)
    if ok: gewaehlt = o[0]; break
G.STIL = basis
if not gewaehlt: sys.exit("kein passender Versuch – mit --versuche mehr probieren")

neu, abk = ST._ruhe_kuerzen(gewaehlt.audio, A.SR)
p = json.load(open("plan.json")); x, sr = sf.read("stimme.wav", dtype="float32"); x = x.mean(1) if x.ndim > 1 else x; assert sr == A.SR
stueck = lambda a, z: a[int(z["start"] * sr):int((z["start"] + z["dauer"]) * sr)]
def pegel(a): r = np.sqrt(np.convolve(a ** 2, np.ones(2400) / 2400, "same")[::1200]); return float(np.median(r[r > r.max() * 0.15]))
sp = [ST.sprecher(z)[0] for z in zeilen]
rest = [pegel(stueck(x, z)) for i, z in enumerate(p["zeilen"]) if not sp[i] and i != L]
k = float(np.median(rest)) / pegel(neu); k = min(k, 0.89 / float(np.abs(neu).max()))   # eine feste Verstärkung, sonst nichts
shutil.copy("stimme.wav", f"stimme_vor{L}.wav"); shutil.copy("plan.json", f"plan_vor{L}.json")
t, teile, zl = 0.0, [], []
for i, z in enumerate(p["zeilen"]):
    if i == L: s = neu * k; w = [[t + a - abk, t + b - abk, wd] for a, b, wd, *_ in gewaehlt.woerter]
    else: s = stueck(x, z); w = [[a + t - z["start"], b + t - z["start"], wd] for a, b, wd in z["woerter"]]
    zl.append({**z, **({"text": zeilen[L]} if i == L else {}), "start": t, "dauer": len(s) / sr, "woerter": w}); teile += [s.astype(np.float32), np.zeros(int(ST.PAUSE * sr), np.float32)]; t += len(s) / sr + int(ST.PAUSE * sr) / sr
z = np.concatenate(teile); sf.write("stimme.wav", z, sr); p["zeilen"] = zl; p["dauer"] = len(z) / sr
json.dump(p, open("plan.json", "w"), ensure_ascii=False, indent=1); print(f"Zeile {L} ersetzt, Verstärkung {k:.2f}")
ST.zusammen(".", extra=EXTRA)
