# Ton „Gleich!“ (Beispiel 24.12.): Musik nach ART (lustig), Stimme unbearbeitet (#41). Geräusch auf jeder Tat wie im Vorbild:
# Handyspiel, Plopp bei jeder Verwandlung, Rücken knackt, Uhr tickt, Sack schleift + Stock tockt, Raketenschnecke, Deckel knallt, „Wah-wah“ zur Pointe.
import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
T = Ton()
def w(wort, z, frac=0.4):
    try: return T.wz(wort, z)
    except StopIteration: return T.Z[z] + frac * (T.E[z] - T.Z[z])
T.musik(stimmungen[:len(T.Z)])
def plopp(t, g=1.0):   # Verwandlung: Zischen + dumpfer Plopp + kurzer Ton nach oben
    T.fx(t - 0.06, T.zisch(0.32), 0.05 * g); T.fx(t, T.boom(0.45), 0.07 * g); T.fx(t + 0.02, T.sweep(260, 820, 0.16), 0.05 * g)
for k in range(6): T.fx(0.45 + k * 0.52, T.piep(1800 + 300 * (k % 3), 0.05), 0.018)   # Handyspiel im Hook
plopp(w("zack", 2, 0.5) - 0.05)
plopp(T.E[4] + 0.08)
tr = w("rücken", 5, 0.6); T.fx(tr + 0.12, T.klick(2.0), 0.08); T.fx(tr + 0.2, T.klick(1.6), 0.06)   # Rücken knackt
plopp(T.E[6] + 0.12, 1.2)
T.uhr(T.Z[8], T.E[8] - T.Z[8] + 0.2, 0.05)   # die Zeit läuft (noch ein „Gleich“ …)
t0 = T.Z[9]
for k in range(7): T.fx(t0 + 0.2 + k * 0.62, T.klick(0.55), 0.035); T.fx(t0 + 0.35 + k * 0.62, T.rausch(0.45, 150, 900), 0.02)   # Stock tockt, Sack schleift
ts = T.Z[9] + 3.75; T.fx(ts + 0.25, T.sweep(380, 1350, 1.0), 0.05); T.fx(ts + 0.3, T.zisch(0.9), 0.04)   # Turbo zischt vorbei
td = w("zu", 10, 0.4) - 0.02; T.fx(td, T.boom(0.6), 0.1); T.fx(td + 0.01, T.klick(1.4), 0.09)   # Deckel knallt
plopp(T.Z[10] + 0.95)
th = w("zehn", 10, 0.5) - 0.1; T.fx(th, T.sweep(480, 1500, 0.28), 0.035)   # Hüpfer
tb = w("geblieben", 11, 0.7) + 0.35
for k, m in enumerate([67, 66, 65, 64]): T.fx(tb + k * 0.32, T.klavier(m, 0.9 if k == 3 else 0.32), 0.05)   # Wah-wah zur Pointe
T.mischen()
