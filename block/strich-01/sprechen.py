# Stimme für strich-01, Abschnitt für Abschnitt gesichert (30.11.: Kontingent war mitten im Lauf aufgebraucht, alles verloren).
# Jeder Abschnitt landet in teile/NN/ (stimme.wav + plan.json); vorhandene werden übersprungen. Danach zusammenfügen,
# EINE gleichmäßige Verstärkung der ganzen Spur (Spitze −1 dBFS, Issue #41), dann zusammen() wie immer.
#   python3 sprechen.py            # fehlende Abschnitte erzeugen + zusammenfügen
#   python3 sprechen.py --neu 3    # Abschnitt 3 verwerfen und neu erzeugen
import sys, json, shutil
sys.path.insert(0, "..")
from pathlib import Path
import numpy as np, soundfile as sf
from stimme import erzeugen, zusammen, sprecher, PAUSE
from zeilen import zeilen
EXTRA = {0: 0.3, 1: 0.2, 2: 0.3, 4: 0.2, 5: 0.3, 6: 0.35, 8: 0.2, 9: 0.3, 10: 0.4, 12: 0.35, 13: 0.4, 14: 0.45}
GRUPPE = 3
sp = [sprecher(z)[0] for z in zeilen]; GR = [0]
for i in range(1, len(zeilen)):
    if sp[i] != sp[i - 1] or i - GR[-1] >= GRUPPE: GR.append(i)
GR.append(len(zeilen))
if "--neu" in sys.argv: shutil.rmtree(f"teile/{int(sys.argv[sys.argv.index('--neu') + 1]):02d}", ignore_errors=True)
if "--nur-zusammen" not in sys.argv:
    for n in range(len(GR) - 1):
        d = Path(f"teile/{n:02d}")
        if (d / "plan.json").exists(): print("Abschnitt", n, "vorhanden"); continue
        d.mkdir(parents=True, exist_ok=True); print("Abschnitt", n, "Zeilen", GR[n], "bis", GR[n + 1] - 1, flush=True)
        erzeugen(zeilen[GR[n]:GR[n + 1]], d, gruppe=99, normieren=False)
teile, plan, t, info = [], [], 0.0, []
for n in range(len(GR) - 1):
    d = Path(f"teile/{n:02d}"); y, sr = sf.read(d / "stimme.wav", dtype="float32"); p = json.load(open(d / "plan.json"))
    for z in p["zeilen"]: plan.append({**z, "start": z["start"] + t, "woerter": [[a + t, b + t, w] for a, b, w in z["woerter"]]})
    info += p.get("abschnitte", []); teile.append(y); t += len(y) / sr
x = np.concatenate(teile); x = x * (10 ** (-1 / 20) / max(1e-6, float(np.abs(x).max())))
sf.write("stimme.wav", x, sr); json.dump({"dauer": len(x) / sr, "zeilen": plan, "abschnitte": info}, open("plan.json", "w"), ensure_ascii=False, indent=1)
print("Abschnitte (F0, Spanne) / Figuren:", info)
zusammen(".", extra=EXTRA)
