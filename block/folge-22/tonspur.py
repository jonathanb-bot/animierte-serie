# Ton „Briefkasten MORGEN“: fester Hintergrundsound, Stimme unbearbeitet (#41). Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"morgen": "tomorrow", "darauf": "it", "schule": "school", "zahnarzttermin": "dentist", "eis": "ice", "mist": "darn", "stadt": "town", "abend": "evening", "bundeskanzler": "president", "klingelt": "rings", "doppelt": "doubled", "zwanzigtausend": "twenty", "aber": "but", "klingle": "ring", "frei": "clear"}
T = Ton()
def w(wort, z, frac=0.4):
    try: return T.wz(W.get(wort, wort) if EN else wort, z)
    except StopIteration: return T.Z[z] + frac * (T.E[z] - T.Z[z])
T.musik(stimmungen[:len(T.Z)])
def schluck(t, g=0.05): T.fx(t, T.sweep(900, 220, 0.22), g); T.fx(t + 0.2, T.boom(0.5), g * 0.9); T.fx(t + 0.22, T.klick(0.8), g)
def sieg(t, g=0.045):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.11, T.glocke(m, 1.2), g)
def ding(t, g=0.09): T.fx(t, T.glocke(88, 1.6), g); T.fx(t + 0.32, T.glocke(84, 1.9), g)
T.voegel(0.0, T.E[6]); schluck(w("morgen", 0, 0.6) + 0.1)
T.fx(w("darauf", 1, 0.55) - 0.15, T.glocke(72, 1.4), 0.03)
schluck(T.Z[2] + 0.9); T.fx(w("schule", 2) - 0.4, T.klick(0.6), 0.03)
schluck(w("zahnarzttermin", 3, 0.25) + 0.6, 0.045); te = w("eis", 3, 0.6); T.fx(te - 0.1, T.sweep(500, 1500, 0.3), 0.03); schluck(te + 0.55); T.fx(w("mist", 3, 0.92) - 0.2, T.boom(1.2), 0.04)
for k in range(4): schluck(T.Z[5] + 0.15 + k * 0.32, 0.028)
t1 = w("stadt", 5, 0.35) - 0.4; t2 = w("abend", 5, 0.6) - 0.35; T.jubel(t1, max(0.8, t2 - t1))
for k in range(5): schluck(t1 + 0.1 + k * 0.24, 0.02)
schluck(w("bundeskanzler", 5, 0.85) + 0.5, 0.04); T.fx(T.Z[6] + 0.2, T.boom(2.0), 0.035)
T.uhr(T.Z[7], max(0.5, w("klingelt", 7, 0.25) - T.Z[7]), 0.06); ding(w("klingelt", 7, 0.25) - 0.1)
td = w("doppelt", 7, 0.9); T.fx(td + 0.02, T.boom(1.2), 0.07); T.fx(td + 0.02, T.klick(1.0), 0.06)
tz = w("zwanzigtausend", 8, 0.2); T.fx(T.Z[8], T.boom(3.0), 0.06); T.glitzer(tz - 0.3, 1.2, dichte=8, g=0.016)
T.fx(T.Z[9] + 0.05, T.sirene(1.1), 0.02); T.uhr(T.Z[9] + 1.1, T.E[9] - T.Z[9] - 1.1, 0.05)
tm = w("aber", 12, 0.6); T.fx(tm - 0.15, T.sweep(120, 420, 1.0), 0.04); T.fx(tm + 0.8, T.boom(2.0), 0.055)
for k in range(5): T.fx(T.Z[14] + 0.15 + k * 0.16, T.klick(0.7), 0.035)
t1 = w("klingle", 14, 0.35) - 0.25; T.fx(t1 - 0.12, T.boom(1.3), 0.06); d = (T.E[14] + 0.1 - t1)
for k in (0, 0.36, 0.68): ding(t1 + k * d, 0.04)
T.voegel(T.Z[15], T.DAUER - T.Z[15] if hasattr(T, "DAUER") else 10); sieg(T.Z[15] + 0.1, 0.03); T.fx(T.Z[15] + 0.3, T.sirene(1.0), 0.016)
T.fx(T.Z[16], T.glocke(67, 1.8), 0.035); sieg(w("doppelt", 17, 0.8) - 0.1, 0.055)
T.mischen()
