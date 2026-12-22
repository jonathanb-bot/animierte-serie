# Ton „Atomkrieg“-Test: ernst.wav automatisch (ART), Stimme unbearbeitet (#41). Stille beim weißen Himmel, dann tiefes Grollen.
import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
import os
EN = os.environ.get("SPRACHE") == "en"
W = {"in": "all", "dreißig": "thirty", "weiß": "white", "fällt": "goes", "zerspringen": "shatter", "knall": "bang", "mindestens": "least", "neunzig": "ninety", "schmilzt": "melts"}
T = Ton()
def w(wort, z, frac=0.4):
    try: return T.wz(W.get(wort, wort) if EN else wort, z)
    except StopIteration: return T.Z[z] + frac * (T.E[z] - T.Z[z])
T.musik(stimmungen[:len(T.Z)])
T.voegel(0, 2.4)
for k in range(3): T.fx(T.Z[1] + 0.1 + k * 0.32, T.piep(1500 if k % 2 else 1150, 0.2), 0.05)
ts = w("in", 1, 0.45); T.fx(ts, T.sirene(1.7), 0.03)
for k in range(6): T.fx(T.Z[2] + 0.35 + k * 0.28, T.sweep(300 + 60 * k, 900 + 60 * k, 0.4), 0.018)
T.fx(w("dreißig", 2, 0.8) - 0.2, T.boom(1.6), 0.06); T.fx(T.Z[3], T.sirene(2.0), 0.016)
T.schritte(T.Z[4], T.E[4] - T.Z[4], abst=0.19, g=0.07)
T.fx(w("weiß", 5, 0.4) - 0.35, T.sweep(180, 1500, 0.8), 0.022)   # danach still: Licht kommt vor dem Ton
T.fx(T.Z[7], T.piep(420, 0.12), 0.03); ta = w("fällt", 7, 0.6); T.fx(ta, T.klick(1.0), 0.09); T.fx(ta, T.sweep(500, 60, 0.7), 0.045)
T.fx(T.Z[8] + 0.1, T.sweep(40, 190, max(1.0, T.E[8] - T.Z[8])), 0.06); T.fx(T.Z[8] + 0.1, T.rausch(T.E[8] - T.Z[8] + 0.6, 80, 700), 0.06)
T.fx(T.Z[9], T.rausch(1.6, 200, 2600), 0.06); tz = w("zerspringen", 9, 0.75) - 0.05
for k in range(26): T.fx(tz + 0.045 * k + 0.02 * (k % 3), T.glocke(98 + (k * 7) % 17, 0.35), 0.03 * (1 - k / 32))
T.fx(tz, T.rausch(0.5, 3000, 11000), 0.05)
for k in range(12): T.fx(T.Z[10] + 0.05 + k * 0.13, T.klick(0.6), 0.03)
tk = w("knall", 10, 0.88) - 0.1; T.fx(tk, T.boom(3.6), 0.16); T.fx(tk, T.rausch(1.4, 40, 400), 0.09); T.fx(tk + 0.3, T.brumm(2.0, 36), 0.05)
T.fx(T.Z[11], T.rausch(T.E[11] - T.Z[11] + 0.4, 60, 420), 0.05); T.fx(T.Z[12], T.brumm(T.E[12] - T.Z[12] + 0.3, 40), 0.045)
T.fx(T.Z[13], T.zisch(1.2), 0.014); T.uhr(w("mindestens", 13, 0.4), 2.4, 0.05)
T.fx(T.Z[14], T.brumm(2.4, 42), 0.035); T.fx(T.Z[15], T.sweep(260, 90, 2.4), 0.035)
T.glitzer(T.Z[16], 2.6, dichte=6, g=0.012); T.fx(w("neunzig", 17, 0.55) - 0.3, T.sweep(700, 160, 1.1), 0.04); T.fx(w("neunzig", 17, 0.55) + 0.8, T.boom(1.4), 0.06)
T.fx(T.Z[18], T.rausch(2.4, 120, 900), 0.04); T.fx(w("schmilzt", 19, 0.8) - 0.2, T.zisch(1.0), 0.04)
T.fx(T.Z[20], T.glocke(67, 3.0), 0.035)
for k in range(5): T.fx(T.Z[21] + 0.5 + k * 0.5, T.piep(880, 0.22), 0.035)
T.fx(T.Z[22], T.glocke(79, 2.0), 0.04); T.glitzer(T.Z[22] + 1.3, 1.2, dichte=6, g=0.012)
T.voegel(T.Z[23], T.DAUER - T.Z[23])
for k, m in enumerate([84, 88, 91, 96]): T.fx(T.Z[23] + 0.4 + k * 0.12, T.glocke(m, 1.4), 0.035)
T.mischen()
