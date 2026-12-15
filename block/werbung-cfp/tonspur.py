# Ton „Crash for Parts“: fester Hintergrundsound (tonbib, flüssig seit 14.12.), Stimme unbearbeitet (#41), Geräusche passend zu szene.js.
# Englisch: PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
T = Ton(); T.musik(stimmungen[:len(T.Z)])
def kasse(t, g=0.04): T.fx(t, T.klick(1.0), g); T.fx(t + 0.06, T.glocke(100, 0.8), g)
def muenzen(t, n=8, g=0.03):
    for k in range(n): T.fx(t + 0.08 + k * 0.07, T.glocke(98 + (k * 5) % 9, 0.5), g)
def pling(t, g=0.05): T.fx(t, T.glocke(96, 1.0), g); T.fx(t + 0.09, T.glocke(103, 0.9), g * 0.7)
for t0 in (8.0, 10.9, 13.8):                       # Montage: Rampe hoch (Zisch), Absprung, Crash (Boom + Metall + Münzen)
    T.fx(t0 + 0.1, T.zisch(0.7), 0.04); T.fx(t0 + 0.8, T.zisch(0.5), 0.05)
    tc = t0 + 1.85; T.fx(tc, T.boom(1.6), 0.07); T.fx(tc, T.klick(1.0), 0.06); muenzen(tc)
pling(16.95, 0.05)                                 # Turbo-Teil
T.fx(26.2, T.brumm(4.0) if hasattr(T, "brumm") else T.boom(4.0), 0.03)   # Rolltor fährt hoch
for k in range(3): T.fx(31.0 + k * 0.12 + 0.25, T.klick(1.0), 0.05)       # Werkzeuge fallen
T.fx(37.2, T.zisch(0.8), 0.05); T.fx(37.9, T.zisch(1.2), 0.06)            # Jesko: Rampe, Absprung
T.fx(44.4, T.boom(2.5), 0.09); T.fx(44.4, T.klick(1.0), 0.07); muenzen(44.4, 14, 0.035)   # riesiger Crash
for k in range(6): T.fx(44.8 + k * 0.17, T.klick(1.0), 0.025)                              # Weitenanzeige zählt
pling(46.75, 0.06); T.jubel(46.75, 2.0)            # Platz 1 + Konfetti
T.mischen()
