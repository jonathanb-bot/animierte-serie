# Legt die Sprechzeilen auf die Szenenzeiten aus Jonathans Ablauf (AUFTRAG.md). Die Stimme wird nur verschoben, nie bearbeitet (#41).
# python3 zeitplan.py [ordner]  (ordner "." = Deutsch, "en" = Englisch; --probe = geschätzte Längen ohne Stimme)
import sys, json, numpy as np, soundfile as sf
O = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."; probe = "--probe" in sys.argv
if probe:
    sys.path.insert(0, "."); from zeilen import zeilen
    Ls = [{"text": z, "start": 0, "dauer": max(1.0, len(z.split()) / 2.9), "woerter": []} for z in zeilen]; x = None; sr = 48000
else:
    p = json.load(open(f"{O}/plan.json")); Ls = p["zeilen"]; x, sr = sf.read(f"{O}/stimme.wav", dtype="float32"); x = x.mean(1) if x.ndim > 1 else x
ZIEL = {0: 0.5, 1: 8.35, 4: 18.9, 5: 27.0, 6: 30.6, 7: 45.7, 8: 48.6}   # Szene 1, 2, 3, 4 (Tor auf), Jesko im Licht, Platz 1, Schluss
t = 0; neu = []; teile = []; ende = 0
for i, z in enumerate(Ls):
    st = max(ZIEL.get(i, 0), ende + (0.15 if i not in ZIEL else 0.2)) if i else ZIEL[0]
    if i in (2, 3, 9): st = ende + 0.18
    off = st - z["start"]; neu.append({"text": z["text"], "start": st, "dauer": z["dauer"], "woerter": [[w[0] + off, w[1] + off, w[2]] for w in z["woerter"]]}); ende = st + z["dauer"]
    if x is not None: teile.append((st, x[int(z["start"] * sr):int((z["start"] + z["dauer"]) * sr)]))
dauer = ende + 1.6
if dauer > 60: print("ACHTUNG: länger als 60 s:", round(dauer, 1))
if x is not None:
    y = np.zeros(int(dauer * sr) + sr, np.float32)
    for st, a in teile: y[int(st * sr):int(st * sr) + len(a)] = a
    sf.write(f"{O}/stimme_final.wav", y[:int(dauer * sr)], sr)
json.dump({"dauer": dauer, "zeilen": neu, **({"probe": True} if probe else {})}, open(f"{O}/plan_final.json", "w"), ensure_ascii=False, indent=1)
for i, z in enumerate(neu): print(f"{i}: {z['start']:5.1f}–{z['start'] + z['dauer']:5.1f}  {z['text'][:60]}")
print("Video", round(dauer, 1), "s")
