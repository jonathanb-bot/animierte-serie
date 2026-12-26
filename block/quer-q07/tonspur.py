# Ton q07 „Silvester-Los“: Musik nach Stimmung je Zeile (ART = "lustig" → hintergrund.wav), Geräusche, Stimme unbearbeitet darüber (Issue #41)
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
def knall(t0, g=0.05): T.fx(t0, T.boom(1.2), g); T.fx(t0 + 0.05, T.zisch(0.5), g * 0.4)
def feuerwerk(t0, d, g=0.04, abst=0.55):
    k = 0.0; r = np.random.default_rng(int(t0 * 10))
    while k < d: knall(t0 + k + r.uniform(0, 0.25), g * r.uniform(0.6, 1.0)); k += abst
def hupe(t0, g=0.07):
    t = np.arange(int(0.35 * SR)) / SR; y = (np.sign(np.sin(2 * np.pi * 330 * t)) * 0.5 + np.sign(np.sin(2 * np.pi * 415 * t)) * 0.5) * np.clip(t / 0.02, 0, 1) * np.clip((0.35 - t) / 0.05, 0, 1) * 0.4
    T.fx(t0, y, g)
def motor(t0, d, g=0.05): T.fx(t0, T.brumm(d, 55), g); T.fx(t0, T.brumm(d, 82), g * 0.5)
def klopfen(t0, n=2, g=0.12):
    for k in range(n): T.fx(t0 + k * 0.22, T.klick(1.0), g)
# Kapitel 1: Schnee, Schritte, Dose, Pling, Toast
sicher(lambda: feuerwerk(Z[0], 3.2, 0.035)); sicher(lambda: T.jubel(Z[0] + 0.3, 2.6))
sicher(lambda: feuerwerk(Z[1] + 0.2, 2.0, 0.03)); sicher(lambda: motor(wz("fünf", 1), 2.0, 0.03))
sicher(lambda: T.schritte(Z[5] + 0.2, 2.6, 0.42, 0.07))
sicher(lambda: T.fx(wz("geknackt", 8, -0.1), T.klick(1.4), 0.14))
sicher(lambda: pling(wz("pling", 11)))
sicher(lambda: pling(wz("diesmal", 14, -0.6))); sicher(lambda: T.fx(wz("papa", 14, 0.0), T.klick(0.9), 0.1))
# Kapitel 2: Zaun, Klappe, Rad, Toast gegen Gold, Taschenlampe, Fall in den Schnee
sicher(lambda: [T.fx(Z[15] + 1.0 + k * 0.4, T.klick(0.5), 0.05) for k in range(5)])
sicher(lambda: T.fx(wz("klappe", 19), T.sweep(420, 260, 0.6), 0.04))
sicher(lambda: T.fx(wz("abgerissen", 23), T.rausch(0.35, 1500, 6000), 0.06)); sicher(lambda: T.fx(wz("draufgeklebt", 23), T.klick(0.6), 0.06))
sicher(lambda: T.fx(Z[25] + 0.3, T.sweep(80, 140, 3.0), 0.05)); sicher(lambda: T.fx(Z[26], T.brumm(E_ := (Z[28] - Z[26]), 70), 0.04))
sicher(lambda: T.fx(wz("toast", 27, 0.3), T.piep(1200, 0.25), 0.07)); sicher(lambda: pling(wz("pling", 30)))
sicher(lambda: T.fx(wz("schnee", 31, -0.2), T.rausch(0.5, 200, 1500), 0.08))
# Kapitel 3: Countdown, Feuerwerk, Jubel
sicher(lambda: T.jubel(Z[33], 3.0)); sicher(lambda: feuerwerk(Z[35], (Z[44] - Z[35]), 0.03, 0.8)); sicher(lambda: T.jubel(Z[35], 6.0))
sicher(lambda: T.glitzer(wz("bürgermeister", 41), 1.5)); sicher(lambda: T.fx(wz("monokel", 42, 0.6), T.klick(0.7), 0.08))
sicher(lambda: T.jubel(Z[43], 5.0)); sicher(lambda: T.jubel(Z[44], 2.0))
# Kapitel 4: Stift, Bus rollt an
sicher(lambda: [T.fx(Z[47] + 0.5 + k * 0.45, T.rausch(0.12, 2000, 6000), 0.025) for k in range(8)])
sicher(lambda: motor(Z[58], Z[60] - Z[58], 0.045)); sicher(lambda: T.fx(Z[58] + 3.0, T.zisch(0.6), 0.05))
# Kapitel 5: Papier, Raketen, Klopfen, Toast, Motor an
sicher(lambda: T.fx(wz("stücke", 61, -0.4), T.rausch(0.45, 1200, 7000), 0.08))
sicher(lambda: T.fx(wz("angezündet", 66, 0.4), T.zisch(2.4), 0.06)); sicher(lambda: feuerwerk(wz("angezündet", 66, 1.2), 2.4, 0.04, 0.3))
sicher(lambda: klopfen(Z[72] + 0.1, 2)); sicher(lambda: pling(wz("gesicht", 73, -0.5))); sicher(lambda: T.fx(wz("gesicht", 73, -0.05), T.klick(0.8), 0.1))
sicher(lambda: motor(wz("motor", 82), Z[83] - wz("motor", 82) + 6.0, 0.04))
# Kapitel 6: Stille, Rufe, Bus fährt, Hupe, Rakete, Pling, Knopf, Bremse
sicher(lambda: T.jubel(wz("platz", 88), 1.6)); sicher(lambda: motor(Z[91], 3.5, 0.05))
sicher(lambda: hupe(wz("gehupt", 95))); sicher(lambda: hupe(wz("zweimal", 95)))
sicher(lambda: knall(wz("explodiert", 98, -0.1), 0.08)); sicher(lambda: pling(Z[100] + 0.05, 0.08))
sicher(lambda: T.fx(wz("getroffen", 101), T.klick(1.2), 0.12)); sicher(lambda: T.glitzer(wz("getroffen", 101) + 0.1, 1.2))
sicher(lambda: T.fx(Z[102], T.sweep(90, 160, 2.5), 0.05)); sicher(lambda: T.fx(wz("gebremst", 104), T.rausch(0.9, 1500, 5000), 0.05))
# Kapitel 7: Jubel, Feuerwerk, Morgen
sicher(lambda: T.jubel(Z[105], 4.0)); sicher(lambda: feuerwerk(Z[105], 4.0, 0.025, 0.9)); sicher(lambda: T.jubel(wz("toni", 106), 2.5))
sicher(lambda: T.voegel(Z[108], 8.0))
T.mischen()
