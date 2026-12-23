# Ton „Türen“: Musik nach ART (lustig), Stimme unbearbeitet (#41). Englisch über lang.py --ton (SPRACHE=en)
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"tür": "door", "kleiderschrank": "closet", "kühlschrank": "fridge", "türen": "doors", "auch": "even", "knalle": "slam", "peng": "bang", "aber": "but", "papas": "dad's", "stecke": "stick", "mit": "with"}
T = Ton()
def w(wort, z, frac=0.4):
    try: return T.wz(W.get(wort, wort) if EN else wort, z)
    except StopIteration: return T.Z[z] + frac * (T.E[z] - T.Z[z])
T.musik(stimmungen[:len(T.Z)])
def tuer(t, g=0.05): T.fx(t, T.sweep(260, 520, 0.28), g * 0.5); T.fx(t, T.klick(0.8), g)
def knall(t, g=0.11): T.fx(t, T.boom(0.7), g); T.fx(t, T.klick(1.3), g * 0.8)
def watschel(t0, t1, g=0.02):
    k, t = 0, t0
    while t < t1: T.fx(t, T.klick(0.25 + 0.06 * (k % 4)), g); t += 0.09 + 0.02 * (k % 3); k += 1
def wind(t, d, g=0.03): T.fx(t, T.rausch(d, 200, 1400), g)
def quak(t, g=0.03): T.fx(t, T.sweep(620, 380, 0.14), g); T.fx(t + 0.18, T.sweep(700, 420, 0.12), g * 0.8)
to = w("tür", 0, 0.35); tuer(to); T.voegel(to + 0.2, T.E[0]); quak(to + 0.9)
T.uhr(w("bevor", 1, 0.68), T.E[1] - w("bevor", 1, 0.68), 0.045)
tuer(T.Z[2]); tuer(w("kleiderschrank", 2, 0.33) - 0.1); T.voegel(w("kleiderschrank", 2, 0.33), w("kühlschrank", 2, 0.67)); tuer(w("kühlschrank", 2, 0.67) - 0.1); wind(w("kühlschrank", 2, 0.67), 1.0)
T.voegel(T.Z[3], T.E[3]); T.fx(w("türen", 4, 0.45) + 0.3, T.klick(1.1), 0.07)
for k in range(3): T.fx(T.Z[5] + 0.2 + k * 0.6, T.sweep(300, 210, 0.2), 0.025)
tuer(w("auch", 6, 0.55)); wind(w("auch", 6, 0.55) + 0.2, 1.4)
watschel(T.Z[7], T.E[7] + 0.1, 0.03)
for k in range(5): quak(T.Z[7] + 0.35 + k * 0.42, 0.028)
watschel(T.Z[8], w("knalle", 8, 0.25), 0.026); knall(w("knalle", 8, 0.25) + 0.3); tp = w("peng", 8, 0.52) - 0.1; wind(tp, 1.5, 0.035)
for k in range(3): knall(tp + 0.3 + k * 0.42, 0.1)
T.fx(T.Z[9], T.glocke(60, 2.6), 0.05)
tuer(T.Z[10] + 0.5, 0.06); wind(w("aber", 10, 0.45), max(1.2, T.E[10] - w("aber", 10, 0.45)), 0.04)
T.uhr(T.Z[11], w("papas", 11, 0.55) - T.Z[11], 0.05); tk = w("papas", 11, 0.55)
for k in range(3):
    for m in (88, 92, 95): T.fx(tk + k * 0.62 + (m - 88) * 0.028, T.glocke(m, 0.35), 0.035)
for k in range(3): T.fx(T.Z[12] + 0.3 + k * 0.55, T.sweep(300, 210, 0.2), 0.025)
ts = w("stecke", 14, 0.55); T.fx(T.Z[14], T.rausch(0.6, 700, 3000), 0.022); T.fx(ts, T.sweep(210, 330, 0.3), 0.035); T.fx(T.E[14] + 0.15, T.sweep(300, 1500, 0.35), 0.035)
T.fx(T.Z[15], T.rausch(2.6, 200, 2600), 0.032); T.voegel(T.Z[15], T.E[15]); T.fx(T.Z[16] + 1.2, T.rausch(2.4, 200, 2400), 0.026)
T.fx(w("mit", 17, 0.6), T.glocke(91, 1.4), 0.04); quak(T.E[17] + 0.5, 0.04); watschel(T.E[17] + 0.2, T.E[17] + 1.3, 0.022)
T.mischen()
