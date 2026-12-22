# Ton q06 „Wer zuletzt schläft“: Musik nach Stimmung je Zeile (fester Hintergrundsound, Issue #44), Geräusche, Stimme 12 LU darüber (unbearbeitet, Issue #41)
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import numpy as np
from tonbib import Ton, SR
from zeilen import stimmungen
T = Ton()
T.musik(stimmungen)
Z = T.Z
def sicher(f):
    try: f()
    except Exception as e: print("Geräusch übersprungen:", e)
def wz(w, i, d=0.0): return T.wz(w, i) + d
def klingeln(t0, d, g=0.05, fr=2600):           # Wecker: schnelles Klingeln
    k = 0.0
    while k < d: T.fx(t0 + k, T.piep(fr + 120 * np.sin(k * 7), 0.045), g); k += 0.06
def schnarch(t0, d=1.6, g=0.06):                 # tiefes Schnarchen (Brummen, ein- und ausatmen)
    T.fx(t0, T.brumm(d * 0.55, 62), g); T.fx(t0 + d * 0.6, T.rausch(d * 0.35, 200, 900), g * 0.5)
def knarr(t0, g=0.08): T.fx(t0, T.sweep(260, 140, 0.5), g); T.fx(t0, T.brumm(0.5, 90), g * 0.5)
def vibrieren(t0, n=3, g=0.06):
    for k in range(n): T.fx(t0 + k * 0.35, T.brumm(0.22, 160), g)
def trompete(t0, d=1.6, g=0.07):
    t = np.arange(int(d * SR)) / SR; fr = 466; y = sum(np.sin(2 * np.pi * fr * h * t) / h ** 0.9 for h in range(1, 9)); y *= np.clip(t / 0.05, 0, 1) * np.clip((d - t) / 0.2, 0, 1) / 3
    T.fx(t0, y, g)
def summen(t0, g=0.035):                          # „Stille Nacht“ gesummt (tiefe Fläche, Melodie)
    noten = [(67, 1.2), (69, 0.4), (67, 0.8), (64, 2.0), (67, 1.2), (69, 0.4), (67, 0.8), (64, 2.0), (74, 1.6), (74, 0.8), (71, 2.0)]; k = t0
    for m, d in noten: T.fx(k, T.flaeche([m - 12, m], d + 0.3, hell=3, a=0.15, r=0.4), g); k += d
# Hook: Schritte im Schnee, Bett, Geschenke, Telefon
T.schritte(Z[0], 4.0, 0.4, 0.05); schnarch(Z[1] + 1.0); sicher(lambda: vibrieren(wz("Opa", 2), 2))
sicher(lambda: klingeln(wz("Wecker", 3), 1.4, 0.03)); T.jubel(Z[4] + 0.5, 1.2)
# Ankunft, Schlüssel, Tür, Krall, Bello
T.schritte(Z[6], 3.0, 0.4, 0.06); sicher(lambda: T.fx(wz("Schlüssel", 7), T.klick(1.0), 0.1)); sicher(lambda: T.fx(wz("passt", 7), T.klick(0.8), 0.1))
sicher(lambda: T.fx(wz("Tür", 8), T.sweep(320, 200, 0.7), 0.05))
for k in range(4): sicher(lambda k=k: T.fx(wz("bellt", 11) + k * 0.4, T.knurren(0.25), 0.08))
sicher(lambda: T.fx(wz("Vorhang", 11), T.rausch(0.6, 800, 4000), 0.04))
sicher(lambda: T.uhr(wz("acht", 14), 2.0, 0.05)); sicher(lambda: T.fx(wz("zu", 15), T.boom(0.6), 0.12)); sicher(lambda: T.uhr(wz("vierzehn", 16), 2.4, 0.05))
sicher(lambda: vibrieren(wz("Handy", 17), 3, 0.05))
# 19:30: Leiter, Fenster, Schnee auf Papas Mütze, Schnarchen, Treppe
for k in range(6): T.fx(Z[18] + 1.2 + k * 0.5, T.klick(0.6), 0.05)
sicher(lambda: T.fx(wz("springt", 19), T.klick(1.2), 0.12)); sicher(lambda: T.fx(wz("Schnee", 19) + 0.4, T.rausch(0.4, 300, 2000), 0.06))
schnarch(Z[20] + 2.0); schnarch(Z[21] + 0.2); schnarch(Z[21] + 2.0)
sicher(lambda: schnarch(wz("Sofa", 22), 1.4, 0.05)); sicher(lambda: T.fx(wz("Badewanne", 22), T.rausch(0.8, 400, 2000), 0.03))
sicher(lambda: knarr(wz("knarrt", 27))); T.schritte(Z[28], 2.6, 0.5, 0.08); sicher(lambda: T.fx(wz("Schnee", 28), T.rausch(0.5, 200, 1500), 0.08))
sicher(lambda: T.fx(wz("dabehalten", 29) + 0.4, T.boom(0.5), 0.1))
sicher(lambda: T.fx(wz("springt", 30), T.brumm(5.0, 46), 0.09))
# 20:00 Verfolgung: Schlitten, Zaun, Schneemann, Bremsen, Schneewehe
sicher(lambda: T.fx(wz("reiße", 31), T.klick(1.2), 0.12)); T.fx(Z[32], T.rausch(5.0, 300, 2500), 0.04); T.fx(Z[32], T.brumm(5.0, 44), 0.05)
T.fx(Z[33], T.rausch(5.5, 300, 2600), 0.045); sicher(lambda: T.fx(wz("Gartenzaun", 33), T.boom(0.5), 0.1)); sicher(lambda: T.fx(wz("Schneemann", 33), T.boom(0.7), 0.13))
T.fx(Z[35], T.rausch(5.0, 300, 2500), 0.045); sicher(lambda: T.fx(wz("bremst", 35), T.zisch(1.4), 0.07)); sicher(lambda: T.fx(wz("dreht", 35), T.rausch(1.2, 200, 1200), 0.06))
T.fx(Z[36] + 1.2, T.boom(1.5), 0.16); T.jubel(Z[37], 2.0)
sicher(lambda: vibrieren(wz("vibriert", 42), 3, 0.07)); sicher(lambda: T.fx(wz("Pssst", 43), T.zisch(0.8), 0.03))
# 22:00: Anrufe, Autos, Wecker sammeln, Kuckuck, Leitern
for k in range(4): sicher(lambda k=k: T.fx(wz("ruft", 44) + k * 1.2, T.piep(440, 0.4), 0.025))
T.fx(Z[45], T.brumm(2.4, 52), 0.06); T.schritte(Z[46], 3.0, 0.45, 0.05)
for k in range(3): schnarch(Z[47] + k * 1.4, 1.2, 0.04)
sicher(lambda: klingeln(wz("Wecker", 49), 1.0, 0.04))
for k in range(8): T.fx(Z[50] + 0.6 + k * 0.7, T.klick(0.8), 0.06)
for k in range(3): sicher(lambda k=k: T.fx(wz("Kuckucksuhren", 51) + k * 0.6, T.glocke(76 - 4 * (k % 2), 0.6), 0.04))
for k, w in enumerate(["Fünfzig", "Hundert", "Zweihundert", "vierhundert"]): sicher(lambda w=w: T.glitzer(wz(w, 52), 0.8))
for k in range(8): T.fx(Z[53] + 0.5 + k * 0.55, T.klick(0.6), 0.05)
sicher(lambda: T.uhr(wz("dreißig", 55), 2.2, 0.06))
# 4:00: 400 Wecker, Schläfer fliegen raus, wir rennen rein
klingeln(Z[56], 6.0, 0.06); klingeln(Z[56] + 0.03, 6.0, 0.04, 3100); klingeln(Z[57], 2.4, 0.04)
T.fx(Z[57] + 0.2, T.rausch(1.0, 300, 3000), 0.05); sicher(lambda: T.fx(wz("Schnee", 58), T.rausch(0.6, 200, 1500), 0.08))
sicher(lambda: T.fx(wz("gegeneinander", 58), T.boom(0.5), 0.12)); T.schritte(Z[59], 3.0, 0.22, 0.08); T.jubel(Z[61], 3.0)
schnarch(Z[63] + 0.3); schnarch(Z[63] + 2.2)
sicher(lambda: T.fx(wz("rausgestellt", 66), T.rausch(0.5, 200, 1500), 0.06)); T.fx(Z[67], T.brumm(3.0, 40), 0.04)
# 7:30: Schnarchen aus dem Dach, Dachboden, Gewitter
sicher(lambda: schnarch(wz("Schnarchen", 71), 1.6, 0.08)); schnarch(Z[72] + 1.6, 1.6, 0.07); schnarch(Z[73] + 1.0, 1.6, 0.07); schnarch(Z[74] + 1.0)
sicher(lambda: T.fx(wz("Gewitter", 75), T.boom(2.0), 0.14)); schnarch(Z[76] + 1.0, 1.4, 0.05)
# 7:55: Ohrstöpsel, Treppe, Leiter, Trompete, Schnee rutscht, Summen, Stempel
sicher(lambda: T.fx(wz("reißt", 80), T.klick(1.0), 0.08)); T.schritte(Z[82], 3.0, 0.22, 0.09)
sicher(lambda: T.fx(wz("ziehe", 83), T.sweep(500, 300, 0.8), 0.04)); sicher(lambda: T.fx(wz("springt", 83), T.boom(0.4), 0.08))
sicher(lambda: trompete(wz("geblasen", 84) - 0.2, 1.8, 0.08)); sicher(lambda: T.fx(wz("Schnee", 84), T.rausch(1.6, 200, 1600), 0.07)); sicher(lambda: T.fx(wz("runtergerutscht", 84) + 0.4, T.boom(1.0), 0.12))
schnarch(Z[85] + 0.2, 1.2, 0.05); sicher(lambda: summen(wz("Summen", 86), 0.03)); schnarch(Z[88] + 1.0)
sicher(lambda: T.fx(wz("klingelt", 90), T.glocke(79, 0.8), 0.06)); sicher(lambda: T.fx(wz("klingelt", 90) + 0.5, T.glocke(76, 1.0), 0.06))
sicher(lambda: T.fx(wz("gestempelt", 92), T.boom(0.4), 0.14)); sicher(lambda: T.fx(wz("gestempelt", 92), T.klick(1.2), 0.1))
T.jubel(Z[93], 3.2); sicher(lambda: T.glitzer(wz("gejubelt", 93), 1.4)); schnarch(Z[96] + 1.4, 1.4, 0.05)
T.mischen()
