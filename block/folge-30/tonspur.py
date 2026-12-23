# Ton „Zehn Tage weg“: Musik Geschichte, Stimme unbearbeitet (#41). Englisch über lang.py --ton (SPRACHE=en)
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"wachst": "wake", "nicht": "doesn't", "in": "over", "papas": "dad's", "jetzt": "now", "lacht": "laughs", "aber": "but", "kaut": "chews", "schulden": "debts", "ihr": "you", "zehn": "ten"}
T = Ton()
def w(wort, z, frac=0.4):
    try: return T.wz(W.get(wort, wort) if EN else wort, z)
    except StopIteration: return T.Z[z] + frac * (T.E[z] - T.Z[z])
T.musik(stimmungen[:len(T.Z)])
def blaetter(t, n=10, d=0.2):
    for k in range(n): T.fx(t + k * d, T.rausch(0.1, 1800, 7000), 0.03); T.fx(t + k * d, T.klick(0.4), 0.025)
def glocke(t, n=2):
    for k in range(n): T.fx(t + k * 0.7, T.glocke(55, 2.6), 0.05)
glocke(0.15); T.fx(w("wachst", 0, 0.6), T.boom(1.0), 0.09); blaetter(T.Z[1] + 0.7, 10, 0.24); T.fx(w("nicht", 1, 0.85), T.sweep(700, 200, 0.4), 0.035)
blaetter(T.Z[2] + 0.4, 10, 0.24); T.uhr(T.Z[3], w("in", 3, 0.4) - T.Z[3], 0.05); blaetter(w("in", 3, 0.4), 8, 0.18)
T.fx(T.Z[5], T.rausch(max(1.5, T.E[5] - T.Z[5]), 200, 1200), 0.018)
for k in range(3): T.fx(T.Z[6] + 0.35 + k * 0.28, T.boom(0.35), 0.13); T.fx(T.Z[6] + 0.35 + k * 0.28, T.klick(1.1), 0.05)
T.fx(w("papas", 6, 0.42), T.rausch(0.18, 1500, 6000), 0.04); T.fx(w("jetzt", 7, 0.6), T.boom(1.0), 0.1)
t = T.Z[9]
while t < T.Z[9] + 0.42 * (T.E[9] - T.Z[9]): T.fx(t, T.klick(0.7), 0.045); t += 0.27
T.fx(T.Z[11], T.glocke(88, 1.2), 0.04); T.fx(T.E[12] + 0.1, T.klick(0.6), 0.04)
for k in range(3): T.fx(T.Z[13] + 0.15 + k * 0.24, T.rausch(0.08, 700, 3000), 0.045)
for k, m in enumerate([84, 88, 91, 96]): T.fx(w("schulden", 13, 0.45) + k * 0.11, T.glocke(m, 1.2), 0.045)
T.jubel(T.Z[14] + 0.3, 1.8); T.fx(T.Z[15] - 0.05, T.glocke(91, 1.4), 0.035); T.fx(w("zehn", 16, 0.62), T.boom(0.7), 0.07); T.fx(T.E[16], T.glocke(96, 1.4), 0.04)
T.mischen()
