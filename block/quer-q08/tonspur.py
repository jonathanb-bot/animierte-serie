# Ton q08 „Zwei Zentimeter Opa“: Jonathans Song leise darunter (tonbib, #70), Geräusche, Stimme unbearbeitet darüber (Issue #41)
import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import numpy as np
from tonbib import Ton, SR
from zeilen import Z as ZEILEN
T = Ton()
T.musik([s for _, s in ZEILEN])
Z = T.Z
def sicher(f):
    try: f()
    except Exception as e: print("Geräusch übersprungen:", e)
def wz(w, i, d=0.0): return T.wz(w, i) + d
def pling(t0, g=0.06): T.fx(t0, T.piep(1760, 0.08), g); T.fx(t0 + 0.07, T.piep(2640, 0.14), g * 0.8)
def motor(t0, d, g=0.05): T.fx(t0, T.brumm(d, 55), g); T.fx(t0, T.brumm(d, 82), g * 0.5)
def hupe(t0, g=0.06):
    t = np.arange(int(0.35 * SR)) / SR; y = (np.sign(np.sin(2 * np.pi * 330 * t)) * 0.5 + np.sign(np.sin(2 * np.pi * 415 * t)) * 0.5) * np.clip(t / 0.02, 0, 1) * np.clip((0.35 - t) / 0.05, 0, 1) * 0.4
    T.fx(t0, y, g)
def stampf(t0, g=0.09): T.fx(t0, T.boom(1.0), g)
def wachsen(t0, d, g=0.045): T.fx(t0, T.sweep(90, 420, d), g)
def schrumpfen(t0, d, g=0.045): T.fx(t0, T.sweep(420, 90, d), g)
# Kapitel 1
sicher(lambda: stampf(wz("schuh", 4, -0.2), 0.08)); sicher(lambda: stampf(Z[5] + 0.3, 0.06))
sicher(lambda: T.fx(Z[6] + 0.2, T.rausch(1.8, 300, 1500), 0.03))
sicher(lambda: pling(wz("zwei", 8)))
sicher(lambda: motor(Z[13], Z[17] - Z[13], 0.05)); sicher(lambda: T.fx(Z[14], T.rausch(Z[17] - Z[14], 600, 4000), 0.025))
sicher(lambda: T.fx(wz("erwischt", 16), T.klick(1.0), 0.1))
# Kapitel 2
sicher(lambda: T.schritte(Z[18], 2.0, 0.24, 0.06))
sicher(lambda: T.fx(Z[20] + 0.3, T.klick(0.6), 0.07)); sicher(lambda: schrumpfen(wz("geschrumpft", 20), 0.6, 0.03))
sicher(lambda: [T.fx(Z[22] + 0.4 + k * 0.12, T.rausch(0.08, 2000, 7000), 0.03) for k in range(10)])
sicher(lambda: pling(Z[23] + 0.6)); sicher(lambda: pling(wz("zweites", 23, 0.8))); sicher(lambda: pling(Z[25] + 0.1, 0.09)); sicher(lambda: T.glitzer(Z[25], 1.4))
sicher(lambda: T.fx(wz("fallen", 26, 0.1), T.klick(1.2), 0.1))
sicher(lambda: wachsen(Z[28], Z[31] - Z[28], 0.04))
sicher(lambda: hupe(Z[30] + 0.3)); sicher(lambda: hupe(Z[30] + 1.0)); sicher(lambda: T.fx(wz("tauben", 30), T.rausch(1.2, 1500, 5000), 0.03))
sicher(lambda: T.glitzer(wz("gezwinkert", 31), 0.8))
# Kapitel 3
sicher(lambda: [T.fx(Z[34] + 0.6 + k * 1.2, T.boom(0.5), 0.05) for k in range(3)])
sicher(lambda: [T.fx(wz(w, 36), T.piep(1200, 0.1), 0.06) for w in ["eins"]]); sicher(lambda: [T.fx(Z[36] + 1.5 + k * 0.8, T.piep(1000, 0.1), 0.06) for k in range(3)])
sicher(lambda: T.fx(Z[37] + 1.0, T.klick(0.8), 0.08)); sicher(lambda: T.glitzer(wz("gold", 38), 1.2))
sicher(lambda: pling(Z[42] + 0.2)); sicher(lambda: schrumpfen(wz("geschrumpft", 42), 2.5)); sicher(lambda: wachsen(Z[43] + 0.3, 2.2))
sicher(lambda: T.fx(wz("geknackt", 43, -0.05), T.klick(1.6), 0.14))
# Kapitel 4
sicher(lambda: T.fx(wz("alles", 48), T.klick(1.2), 0.12)); sicher(lambda: pling(wz("alles", 48, 0.2)))
sicher(lambda: schrumpfen(Z[50] + 0.4, 2.8)); sicher(lambda: T.fx(Z[51], T.rausch(2.8, 200, 1500), 0.05))
sicher(lambda: wachsen(Z[52], Z[54] - Z[52], 0.05)); sicher(lambda: T.fx(wz("dach", 53, -0.2), T.boom(1.5), 0.09)); sicher(lambda: T.fx(wz("werkbank", 53, -0.2), T.klick(1.2), 0.08))
sicher(lambda: T.fx(Z[56] + 0.3, T.rausch(0.6, 200, 2000), 0.05))
sicher(lambda: T.fx(wz("gedonnert", 59), T.boom(2.5), 0.08))
# Kapitel 5
sicher(lambda: T.fx(wz("schlag", 67), T.boom(2.0), 0.12)); sicher(lambda: T.fx(wz("übergeschwappt", 67, -0.2), T.rausch(0.4, 400, 3000), 0.05))
sicher(lambda: T.schritte(Z[69] + 0.2, 3.0, 0.7, 0.07))
# Kapitel 6
sicher(lambda: motor(Z[78], Z[79] - Z[78] + 2.0, 0.05)); sicher(lambda: T.fx(wz("wolke", 79), T.rausch(0.8, 300, 1500), 0.05))
sicher(lambda: T.schritte(Z[82], 2.0, 0.24, 0.06)); sicher(lambda: [T.fx(Z[85] + 0.5 + k * 0.3, T.rausch(0.1, 2000, 6000), 0.025) for k in range(10)])
sicher(lambda: T.fx(wz("klick", 87), T.klick(1.6), 0.14)); sicher(lambda: T.glitzer(Z[88], 1.0))
sicher(lambda: [T.fx(Z[91] + 0.3 + k * 0.18, T.rausch(0.12, 2000, 6000), 0.03) for k in range(6)])
sicher(lambda: schrumpfen(wz("geschrumpft", 93), 2.8)); sicher(lambda: T.fx(wz("boden", 95, -0.3), T.rausch(1.2, 80, 600), 0.07))
sicher(lambda: motor(Z[97] - 2.0, 2.4, 0.04)); sicher(lambda: T.fx(Z[97] + 0.3, T.zisch(0.6), 0.05))
# Kapitel 7
sicher(lambda: T.fx(wz("aufgeklappt", 98), T.klick(0.8), 0.08)); sicher(lambda: pling(wz("senden", 99))); sicher(lambda: T.jubel(wz("gewachsen", 99), 3.0)); sicher(lambda: schrumpfen(wz("geschrumpft", 99), 1.5, 0.03))
sicher(lambda: T.voegel(Z[100], 6.0))
T.mischen()
