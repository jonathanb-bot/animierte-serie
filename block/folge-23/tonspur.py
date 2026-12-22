# Ton „Zehn Kilo“: fester Hintergrundsound, Stimme unbearbeitet (#41). Englisch über lang.py --ton (SPRACHE=en)
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"zehn": "twenty", "auch": "one", "papas": "dad's", "bens": "ben's", "omas": "grandma's", "welchen": "which", "aber": "but", "unter": "and", "mit": "with", "hier": "here", "das": "the", "punkt": "six"}
T = Ton()
def w(wort, z, frac=0.4):
    try: return T.wz(W.get(wort, wort) if EN else wort, z)
    except StopIteration: return T.Z[z] + frac * (T.E[z] - T.Z[z])
T.musik(stimmungen[:len(T.Z)])
def plumps(t, g=0.09): T.fx(t - 0.3, T.sweep(1200, 300, 0.28), g * 0.25); T.fx(t, T.boom(0.9), g); T.fx(t, T.klick(1.0), g * 0.8)
def broesel(t, d=0.7, g=0.03):
    for k in range(int(d / 0.045)): T.fx(t + k * 0.045 + 0.012 * (k % 3), T.klick(0.35 + 0.1 * (k % 4)), g * (1 - 0.6 * k * 0.045 / d))
    T.fx(t, T.zisch(0.5), g * 0.6)
def platsch(t, g=0.07): T.fx(t, T.rausch(1.1, 300, 5000), g * 0.9); T.fx(t, T.boom(1.2), g)
def sieg(t, g=0.045):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.11, T.glocke(m, 1.2), g)
def ding(t, g=0.045): T.fx(t, T.glocke(88, 1.4), g); T.fx(t + 0.25, T.glocke(84, 1.6), g)
T.voegel(0.0, T.E[7]); plumps(w("zehn", 0, 0.8) + 0.12, 0.11)
for k in range(5): T.fx(T.Z[1] + 0.1 + k * 0.38, T.klick(0.5), 0.025)
plumps(T.E[1] - 0.35)
g1, g2 = w("bens", 2, 0.65) - 0.1, w("omas", 2, 0.83) - 0.1
plumps(w("papas", 2, 0.45) + 0.1, 0.07); plumps(g1 + 0.45, 0.07); plumps(g2 + 0.45, 0.07)
T.fx(w("welchen", 4, 0.62) - 0.1, T.sweep(700, 300, 0.25), 0.03)
broesel(w("aber", 6, 0.42) + 0.48, 0.9, 0.045); T.glitzer(w("aber", 6, 0.42) + 0.6, 0.7, dichte=7, g=0.014)
T.fx(T.Z[7], T.brumm(max(0.6, w("unter", 7, 0.32) - T.Z[7]), 46), 0.035); tb = w("unter", 7, 0.32) + 0.6
T.fx(tb, T.boom(2.6), 0.12); broesel(tb, 1.0, 0.06); platsch(tb + 0.35, 0.09)
tm = w("mit", 8, 0.4) + 0.3; platsch(tm + 0.2, 0.05)
for k in range(8): T.fx(tm + 0.7 + k * 0.13, T.sweep(260 + 40 * (k % 3), 520, 0.09), 0.022)
T.fx(T.Z[9] + 0.15, T.glocke(60, 2.6), 0.05); T.uhr(T.Z[10], T.E[10] - T.Z[10], 0.05)
T.fx(T.Z[11], T.sweep(110, 330, max(0.8, T.E[11] - T.Z[11])), 0.04)
T.fx(T.Z[12] + 0.75, T.klick(0.9), 0.05)
h = w("hier", 13, 0.72) - 0.15
for t in (T.Z[13] + 0.1, T.Z[13] + (h - T.Z[13]) * 0.5, h): ding(t)
broesel(T.Z[14] + 0.75, 1.1, 0.05); T.fx(w("das", 14, 0.4), T.rausch(1.0, 300, 2500), 0.02); ts = w("punkt", 14, 0.62); sieg(ts - 0.1, 0.05); T.jubel(ts, 1.4)
T.fx(T.Z[16] - 0.05, T.glocke(72, 2.2), 0.03); T.glitzer(T.Z[16] + 0.3, 0.9, dichte=6, g=0.012)
plumps(T.E[16] + 0.12 + 0.75, 0.1)
T.mischen()
