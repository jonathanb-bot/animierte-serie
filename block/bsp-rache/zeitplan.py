# Zeitleiste wie im Original: Zeilen aus stimme.wav (plan.json) unverändert an eigene Einsätze legen (#41: nur verschieben, nie bearbeiten).
# Pausen: Spannung im Dschungel, 13 s Verfolgung ohne Worte nach „Das hier ist es.“, Schwarzblende vor der Insel. → stimme_final.wav + plan_final.json
import json, numpy as np, soundfile as sf
p = json.load(open("plan.json")); x, sr = sf.read("stimme.wav", dtype="float32"); x = x.mean(1) if x.ndim > 1 else x
NACH = {0: 0.55, 1: 0.35, 2: 0.4, 3: 1.25, 4: 13.0, 5: 0.3, 6: 0.3, 7: 0.35, 8: 0.45, 9: 0.3, 10: 0.3, 11: 1.9, 12: 0.4, 13: 0.45, 14: 0.4}   # Luft NACH der Zeile (s)
t = 0.35; zl = []; teile = []
for i, z in enumerate(p["zeilen"]):
    a, b = int(z["start"] * sr), int((z["start"] + z["dauer"]) * sr); s = x[a:b]; off = t - z["start"]
    zl.append({**z, "start": round(t, 4), "dauer": round(len(s) / sr, 4), "woerter": [[round(w0 + off, 4), round(w1 + off, 4), w] for w0, w1, w in z["woerter"]]})
    teile.append((int(t * sr), s)); t += len(s) / sr + NACH.get(i, 0.3)
n = int((zl[-1]["start"] + zl[-1]["dauer"] + 1.6) * sr); y = np.zeros(n, np.float32)
for a, s in teile: y[a:a + len(s)] += s
sf.write("stimme_final.wav", y, sr); json.dump({**{k: v for k, v in p.items() if k != "zeilen"}, "dauer": round(n / sr, 3), "zeilen": zl}, open("plan_final.json", "w"), ensure_ascii=False, indent=1)
for i, z in enumerate(zl): print(f"{i:2d} {z['start']:6.2f}–{z['start'] + z['dauer']:6.2f}  {z['text'][:70]}")
print("Video", round(n / sr, 2), "s")
