# Ton „Zehn Sekunden zurück“: Musik nach ART (lustig), Stimme unbearbeitet (#41). Englisch über lang.py --ton (SPRACHE=en)
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"zehn": "ten", "zerbricht": "breaks", "drücke": "push", "weicht": "dodges", "rutsche": "slip", "taste": "button", "kracht": "crashes", "fliegt": "flying", "noch": "one", "kein": "no", "eis": "ice", "gürtel": "belt", "jubeln": "cheers"}
T = Ton()
def w(wort, z, frac=0.4):
    try: return T.wz(W.get(wort, wort) if EN else wort, z)
    except StopIteration: return T.Z[z] + frac * (T.E[z] - T.Z[z])
T.musik(stimmungen[:len(T.Z)])
def pling(t, g=0.055): T.fx(t, T.glocke(93, 1.3), g)
def spul(t, d=0.9):   # Taste + Rückspulen
    T.fx(t, T.klick(1.2), 0.08); T.fx(t + 0.06, T.boom(0.5), 0.05); k = 0
    while k * 0.09 < d: T.fx(t + 0.12 + k * 0.09, T.sweep(1500 - 60 * k, 700 - 30 * k, 0.08), 0.022); k += 1
def scherben(t, g=0.04):
    for k, n in enumerate([98, 103, 96, 101, 105, 99]): T.fx(t + k * 0.045, T.glocke(n, 0.5), g * (1 - k * 0.1))
    T.fx(t, T.rausch(0.2, 2500, 8000), 0.05)
def dosen(t, n=11):
    for k in range(n): T.fx(t + k * 0.07 + 0.02 * (k % 3), T.glocke(76 + (k * 5) % 9, 0.25), 0.03); T.fx(t + k * 0.07, T.klick(0.8), 0.045)
spul(w("zehn", 0, 0.4) - 0.05, 1.3); scherben(w("zerbricht", 1, 0.42) + 0.15); spul(w("drücke", 1, 0.62) + 0.1); pling(T.E[1] - 0.25, 0.04)
T.jubel(T.Z[3] + 0.2, 1.4); dosen(w("weicht", 4, 0.42) + 0.95)
T.fx(w("rutsche", 6, 0.2) + 0.7, T.sweep(500, 1500, 0.35), 0.045); spul(w("taste", 6, 0.78) - 0.05, 0.6)
dosen(w("kracht", 7, 0.25) - 0.05); spul(w("taste", 7, 0.8) - 0.05, 0.7)
for k in range(3): pling(T.Z[8] + 1.2 + k * 0.45, 0.03)
T.jubel(T.E[8] - 1.0, 1.2); tf = w("fliegt", 9, 0.62) - 0.15; T.fx(tf, T.sweep(400, 1300, 0.9), 0.045); T.fx(tf + 1.15, T.boom(0.8), 0.1); T.fx(tf + 1.17, T.klick(1.2), 0.07)
T.fx(w("noch", 10, 0.7) - 0.1, T.glocke(60, 1.6), 0.05); T.uhr(T.Z[11], T.E[12] - T.Z[11], 0.045)
spul(w("drücke", 13, 0.5) + 0.2, 0.8); pling(T.Z[14] - 0.12, 0.07); T.jubel(T.Z[15] + 0.6, 1.8)
pling(w("eis", 16, 0.55), 0.045); T.fx(w("gürtel", 17, 0.35), T.boom(0.7), 0.07); pling(T.E[17] + 0.1, 0.04)
T.mischen()
