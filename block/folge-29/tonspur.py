# Ton „Geldregen“: Musik nach ART (lustig), Stimme unbearbeitet (#41). Englisch über lang.py --ton (SPRACHE=en)
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"regnet": "rains", "eine": "one", "ein": "one", "zwei": "two", "tausend": "thousand", "um": "ten", "doch": "but", "jetzt": "now", "drücke": "push", "kein": "not", "geschafft": "did", "geldschein": "bill", "bekommst": "get", "klebt": "stuck"}
T = Ton()
def w(wort, z, frac=0.4):
    try: return T.wz(W.get(wort, wort) if EN else wort, z)
    except StopIteration: return T.Z[z] + frac * (T.E[z] - T.Z[z])
T.musik(stimmungen[:len(T.Z)])
def ding(t, g=0.04, n=91): T.fx(t, T.glocke(n, 1.4), g)
def flatter(t0, t1, g=0.02):
    k, t = 0, t0
    while t < t1: T.fx(t, T.rausch(0.09, 1800, 7000), g * (0.6 + 0.4 * (k % 3) / 2)); t += 0.11 + 0.03 * (k % 4); k += 1
def sieg(t, g=0.05):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.11, T.glocke(m, 1.2), g)
flatter(w("regnet", 0, 0.3) - 0.2, T.Z[2], 0.02); T.jubel(w("regnet", 0, 0.3), 1.6); ding(w("eine", 1, 0.42), 0.045)
ding(w("ein", 2, 0.6) + 0.2, 0.05, 96)
T.fx(w("klebt", 3, 0.38), T.klick(1.0), 0.05); T.fx(T.Z[4], T.boom(1.0), 0.08)
for k in range(3): T.fx(T.Z[5] + 0.35 + k * 0.5, T.sweep(520, 760, 0.24), 0.03); T.fx(T.Z[5] + 0.6 + k * 0.5, T.sweep(760, 520, 0.24), 0.03)
for k in range(6): T.fx(w("zwei", 5, 0.58) + k * 0.13, T.klick(0.9), 0.045)
for k in range(4): T.fx(w("tausend", 5, 0.78) + k * 0.1, T.klick(0.5), 0.04)
for k in range(9): T.fx(T.Z[6] + k * 0.17, T.klick(0.4), 0.028)
k = 0
while T.Z[6] + k / 1.5 < w("um", 6, 0.5) - 0.15: T.fx(T.Z[6] + k / 1.5, T.boom(0.22), 0.03); k += 1   # Ball prellt (Meme-Gag)
T.fx(w("um", 6, 0.5) + 0.4, T.boom(0.7), 0.09); T.fx(T.Z[7], T.glocke(60, 2.0), 0.045)
T.fx(T.Z[8] + 0.7, T.sweep(300, 1100, 0.3), 0.03); flatter(T.Z[8] + 0.7, T.Z[8] + 1.5, 0.025); td = w("doch", 8, 0.5); T.fx(td + 0.15, T.sweep(1100, 300, 0.3), 0.03); flatter(td + 0.15, td + 1.2, 0.03)
T.fx(T.Z[10] + 0.4, T.klick(0.35), 0.03); T.uhr(T.Z[11], T.E[12] - T.Z[11], 0.05)
tk = w("drücke", 13, 0.3) + 0.15; T.fx(tk, T.klick(1.2), 0.07); T.fx(tk + 0.05, T.brumm(1.9, 92), 0.05); T.fx(tk + 0.05, T.rausch(1.9, 900, 5000), 0.032)
for k in range(3): T.fx(T.Z[14] - 0.05 + k * 0.42, T.glocke(67, 1.8), 0.05)
sieg(w("geschafft", 14, 0.75) - 0.1); T.jubel(w("geschafft", 14, 0.75), 1.2)
T.fx(T.Z[15], T.rausch(max(1.8, T.E[15] - T.Z[15]), 200, 1400), 0.04); flatter(w("geldschein", 15, 0.5) - 0.8, w("geldschein", 15, 0.5) + 0.9, 0.03)
T.fx(w("bekommst", 16, 0.5), T.boom(1.0), 0.09); T.fx(T.E[16] - 0.3, T.sweep(700, 200, 0.6), 0.03)
for k in range(10): T.fx(T.Z[17] + 0.35 + k * 0.09, T.klick(0.5), 0.035)
for k in range(2): T.fx(T.E[17] + 0.25 + k * 0.5, T.sweep(520, 760, 0.24), 0.03); T.fx(T.E[17] + 0.5 + k * 0.5, T.sweep(760, 520, 0.24), 0.03)
T.mischen()
