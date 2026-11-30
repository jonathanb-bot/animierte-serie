# Vorläufiger Zeitplan (geschätzt), bis die Gemini-Stimme da ist
import json, re
from zeilen import zeilen
t = 0.25; Z = []
for z in zeilen:
    txt = re.sub(r"^(opa|mama|papa):\s*", "", z); ws = txt.split(); w = []
    for x in ws: d = 0.13 + 0.055 * len(x); w.append([t, t + d, x]); t += d + 0.04
    Z.append({"text": txt, "start": w[0][0], "dauer": w[-1][1] - w[0][0], "woerter": w}); t += 0.35
json.dump({"dauer": t, "zeilen": Z}, open("plan_dummy.json", "w"), ensure_ascii=False, indent=1); print(round(t, 1))
