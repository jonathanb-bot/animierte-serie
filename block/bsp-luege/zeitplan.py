# Zeitplan OHNE Stimme: jede Zeile so lange, wie man sie bequem mitliest (~2,8 Wörter/s, etwa so schnell wie der Erzähler im Vorbild),
# Wörter nach Länge verteilt (für die Untertitel Wort für Wort und für die Zeitpunkte in szene.js/tonspur.py).
import json, re, sys
sys.path.insert(0, "."); from zeilen import Z, PAUSEN
t = 0.3; out = []
for i, (text, _) in enumerate(Z):
    w = text.split(); d = max(1.8, len(w) / 2.8 + 0.35)
    gew = [len(re.sub(r"\W", "", x)) + 3 for x in w]; s = sum(gew); a = t; ws = []
    for x, g in zip(w, gew): b = a + d * g / s; ws.append([round(a, 3), round(b - 0.02, 3), x]); a = b
    out.append({"text": text, "start": round(t, 3), "dauer": round(d, 3), "woerter": ws}); t += d + PAUSEN.get(i, 0.2)
json.dump({"dauer": round(t, 3), "zeilen": out, "ohneStimme": True}, open("plan_final.json", "w"), ensure_ascii=False, indent=1)
print("Video", round(out[-1]["start"] + out[-1]["dauer"] + 1.6, 2), "s")
for i, z in enumerate(out): print(i, z["start"], round(z["start"] + z["dauer"], 2), z["text"])
