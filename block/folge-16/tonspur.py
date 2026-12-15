# Ton „Tunnel“: fester Hintergrundsound (Issue #44/#48/#52), Stimme unbearbeitet (Issue #41).
# Geräusche: Knarren/Klick der Luke, Hall-Boom beim langen Gang, Glitzer bei „warm“, Schritte im Querschnitt, Kriechen (Schritte leise),
# Pling beim Auftauchen in der Klasse, Boom bei „stecken“, Kassen bei Tickets/5.000 €, Jubel der Kinder, Fanfare „Welt“, tiefer Ton bei Opa,
# Glitzer beim Geheimnis, Zisch für den Rauch, Boom bei „Kühlschrank“, Kasse am Schluss.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"tunnel": "tunnel", "kilometer": "kilometers", "warm": "warm", "drei": "three", "kinder": "kids", "zwei": "two", "stecken": "stuck", "fünf": "five",
     "fünftausend": "five", "welt": "world", "blass": "pale", "vietnamkrieg": "vietnam", "zweihundert": "two", "nebel": "fog", "kocht": "cooking",
     "mama": "mom", "kühlschrank": "fridge", "ruhe": "peace", "zehn": "ten"}
T = Ton()
def w(wort, zeile, ende=False):
    try: return T.wz(W.get(wort, wort) if EN else wort, zeile, ende)
    except StopIteration: return T.Z[zeile] + 0.3
T.musik(stimmungen[:len(T.Z)])
def pling(t, g=0.07): T.fx(t, T.glocke(96, 1.0), g); T.fx(t + 0.09, T.glocke(103, 0.9), g * 0.7)
def kasse(t, g=0.06): T.fx(t, T.klick(1.0), g); T.fx(t + 0.06, T.glocke(100, 0.8), g)
def sieg(t, g=0.06):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.12, T.glocke(m, 1.2), g)
# 0 Luke + langer Gang
T.fx(T.Z[0] + 0.2, T.klick(1.0), 0.05); T.fx(w("tunnel", 0) - 0.1, T.boom(1.6), 0.045); T.fx(w("kilometer", 0) - 0.4, T.sweep(220, 900, 1.0), 0.03)
# 1 Ofen noch warm
T.glitzer(w("warm", 1) - 0.3, 1.2, dichte=6, g=0.022); T.fx(w("warm", 1), T.boom(1.2), 0.035)
# 2 drei Etagen: Schritte, Boom
T.schritte(T.Z[2] + 0.2, 2.5, g=0.035); T.fx(w("drei", 2) - 0.1, T.boom(1.4), 0.04)
# 3 nur Kinder: Pling
pling(w("kinder", 3), 0.045)
# 4 Kriechen, dann Auftauchen in der Klasse
T.schritte(T.Z[4] + 0.1, 1.8, abst=0.22, g=0.03); T.fx(w("zwei", 4) - 0.2, T.zisch(0.5), 0.04); sieg(w("zwei", 4), 0.04)
# 5/6 Papa steckt fest
T.fx(w("stecken", 5) - 0.1, T.boom(1.4), 0.05)
# 7 Tickets: Kasse
kasse(w("fünf", 7), 0.05)
# 8 tausend Kinder: Jubel + Kassen
T.jubel(T.Z[8], T.E[8] - T.Z[8] + 0.4)
for k in range(6): kasse(w("fünftausend", 8) - 0.7 + k * 0.12, 0.033)
# 9 Welt: Fanfare
sieg(w("welt", 9) - 0.2, 0.045)
# 10/11 Opa blass: tiefer Ton
T.fx(w("blass", 10) - 0.1, T.boom(1.6), 0.045); T.fx(w("vietnamkrieg", 11), T.boom(1.4), 0.03)
# 12 Cu Chi: Boom bei 200 km
T.fx(w("zweihundert", 12), T.boom(1.4), 0.035)
# 13 Rauch: Zischen, Glitzer bei Nebel
T.fx(T.Z[13] + 0.3, T.zisch(1.6), 0.03); T.glitzer(w("nebel", 13) - 0.2, 1.0, dichte=5, g=0.018)
# 14 wer kocht: Glitzer
T.glitzer(w("kocht", 14) - 0.2, 1.2, dichte=6, g=0.022)
# 15 Mama! / Kühlschrank
T.fx(T.Z[15] + 0.05, T.boom(1.4), 0.045); T.fx(w("kühlschrank", 15) - 0.1, T.klick(1.0), 0.05); pling(w("kühlschrank", 15) + 0.1, 0.04)
# 17 zehn Euro an Mama: Kasse + Boom
kasse(w("zehn", 17), 0.05); T.fx(w("mama", 17), T.boom(2.0), 0.05)
T.mischen()
