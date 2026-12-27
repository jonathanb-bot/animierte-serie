# Ton „Das Meme-Gesetz“: Musik nach ART (lustig), Stimme unbearbeitet (#41). Englisch über lang.py --ton (SPRACHE=en)
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"also": "so", "heute": "today", "aber": "but", "er": "he", "schreie": "scream", "sogar": "even", "dann": "then", "bitte": "please", "dreht": "turns"}
T = Ton()
def w(wort, z, frac=0.4):
    try: return T.wz(W.get(wort, wort) if EN else wort, z)
    except StopIteration: return T.Z[z] + frac * (T.E[z] - T.Z[z])
T.musik(stimmungen[:len(T.Z)])
def ball(t0, t1, g=0.035):   # Prellen wie im Bild (1,5-mal pro Sekunde)
    k = 0
    while t0 + k / 1.5 < t1: T.fx(t0 + k / 1.5, T.boom(0.22), g); k += 1
def pop(t, g=0.04): T.fx(t, T.sweep(420, 980, 0.12), g)
def sieg(t, g=0.05):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.11, T.glocke(m, 1.2), g)
pop(0.35); ball(T.Z[3], w("huss", 3, 0.62)); pop(w("huss", 3, 0.62), 0.03)
for k in range(5): T.fx(T.Z[2] + k * 0.3, T.rausch(0.14, 2500, 8000), 0.02)
T.fx(T.Z[1] + 0.3, T.glocke(88, 1.4), 0.04); pop(w("heute", 1, 0.62), 0.03)
T.fx(w("er", 4, 0.82), T.sweep(500, 220, 0.5), 0.03); T.fx(T.Z[5], T.klick(0.8), 0.05); T.fx(w("nur", 5, 0.5), T.sweep(400, 180, 0.6), 0.025)
for k in range(2): T.fx(w("schreie", 6, 0.55) - 0.75 + k * 0.18, T.klick(0.5), 0.05)
sieg(T.Z[7]); T.jubel(T.Z[7] + 0.3, 1.6); T.fx(T.Z[8] - 0.05, T.boom(0.8), 0.07); T.jubel(T.Z[8] + 0.9, 1.4)
for k in range(12): T.fx(T.Z[9] + 0.2 + k * 0.33, T.klick(0.4), 0.025)
for z0, z1 in ((10, 10),): T.fx(T.Z[z0], T.rausch(max(1.2, T.E[z1] - T.Z[z0]), 300, 2200), 0.035)
T.fx(T.Z[11], T.sweep(300, 160, 0.8), 0.02); pop(T.Z[13], 0.03); T.fx(w("dann", 13, 0.42), T.sweep(600, 200, 0.6), 0.03)
T.fx(T.Z[14] + 0.55, T.klick(1.1), 0.07); T.fx(T.Z[14] + 0.62, T.sweep(500, 1500, 0.35), 0.035)
T.fx(w("bitte", 15, 0.55), T.glocke(72, 2.0), 0.04); T.jubel(T.Z[16], 1.4)
for k in range(2): T.fx(w("sogar", 16, 0.5) + k * 0.5, T.sweep(520, 760, 0.24), 0.03); T.fx(w("sogar", 16, 0.5) + 0.25 + k * 0.5, T.sweep(760, 520, 0.24), 0.03)
T.fx(w("sogar", 16, 0.5) + 0.2, T.rausch(max(1.2, T.E[16] - w("sogar", 16, 0.5)), 900, 6000), 0.03)
for k in range(4): T.fx(w("dreht", 17, 0.6) + 0.2 + k * 0.28, T.boom(0.15), 0.025)
T.mischen()
