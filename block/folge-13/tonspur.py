# Ton „Festhalten“: fester Hintergrundsound (Issue #44/#48), Stimme unbearbeitet (Issue #41).
# Geräusche: Tick-Takt beim Zählen (Eis, Schlüssel, Zaun, Opa-Hand, 8-9-10), Pling bei „MEINS“, Motor-Sweep beim Auto, Boom bei „ganzes Haus“,
# Kasse bei Miete/Joghurt, Menge jubelt am Bus, Boom bei „Paris“, Geheimnis-Pling beim Zaubertrick, tiefer Ton bei „gehöre ich Opa“,
# Fanfare + Jubel bei „Opa mir“, Kassen + Geldregen bei „zwei Millionen“, tiefer Ton bei „neun Sekunden“.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton, env
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"zehn": "ten", "festhältst": "hold", "autoschlüssel": "keys", "auto": "car", "elf": "eleven", "menschen": "person", "gartenzaun": "fence", "haus": "house",
     "miete": "rent", "joghurt": "yogurt", "fünf": "five", "dreihundert": "three", "bus": "bus", "paris": "paris", "zaubertrick": "trick", "hand": "hand",
     "gehöre": "belong", "acht": "eight", "neun": "nine", "mir": "mine", "millionen": "million", "jetzt": "now"}
T = Ton()
def w(wort, zeile, ende=False):
    try: return T.wz(W.get(wort, wort) if EN else wort, zeile, ende)
    except StopIteration: return T.Z[zeile] + 0.3
T.musik(stimmungen[:len(T.Z)])

def pling(t, g=0.07): T.fx(t, T.glocke(96, 1.0), g); T.fx(t + 0.09, T.glocke(103, 0.9), g * 0.7)
def kasse(t, g=0.06): T.fx(t, T.klick(1.0), g); T.fx(t + 0.06, T.glocke(100, 0.8), g)
def tick(t0, t1, n=10, g=0.03):
    for k in range(n): T.fx(t0 + k * (t1 - t0) / n, T.klick(1.0), g)
def sieg(t, g=0.06):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.12, T.glocke(m, 1.2), g)

# 0 Hook: Ticken 1…10, Pling bei „MEINS“
tz = w("zehn", 0); tf = w("festhältst", 0); tick(tz - 0.3, tf + 0.2); pling(tf + 0.25, 0.05)
# 1 Schlüssel: Ticken bis zum Zeilenende
ta = w("autoschlüssel", 1); tick(ta - 0.2, T.E[1] - 0.5, 8, 0.025)
# 2 Auto: Motor-Sweep + Pling
tau = w("auto", 2); T.fx(tau, T.sweep(120, 420, 0.9) * env(0.9, 0.05, 0.3), 0.04); pling(tau + 0.2, 0.04)
# 4 Geheimnis
pling(w("menschen", 4), 0.04)
# 5 Zaun: Ticken; 6 Haus: Boom
tick(w("zehn", 5) - 0.2, T.E[5] - 0.3, 10, 0.025); T.fx(w("haus", 6), T.boom(1.4), 0.045)
# 7 Miete: Kassen
for k in range(3): kasse(w("miete", 7) + k * 0.15, 0.035)
# 8 Joghurt: Kasse
kasse(w("fünf", 8) - 0.1, 0.045)
# 9 Bus: Menge jubelt
T.jubel(T.Z[9] + 0.2, T.E[9] - T.Z[9] + 0.3)
# 10 Paris: Boom
T.fx(w("paris", 10), T.boom(1.8), 0.05)
# 11 Zaubertrick: Glitzer
T.glitzer(w("zaubertrick", 11) - 0.2, 1.0, dichte=6, g=0.025)
# 13 Ticken, tiefer Ton bei „gehöre“
tick(T.Z[13], w("gehöre", 13) - 0.2, 8, 0.025); T.fx(w("gehöre", 13), T.boom(1.4), 0.04)
# 15 schläft: leiser Pling
pling(T.Z[15] + 0.4, 0.03)
# 16 acht, neun, zehn: Klicks, Fanfare bei zehn
for wort in ("acht", "neun"): T.fx(w(wort, 16), T.klick(1.0), 0.04)
tzz = w("zehn", 16); sieg(tzz, 0.05)
# 17 Opa mir: Fanfare, Jubel, Glitzer
tm = w("mir", 17); sieg(tm, 0.06); T.jubel(tm, T.E[17] - tm + 0.4); T.glitzer(tm, 1.2, dichte=6, g=0.02)
# 18 zwei Millionen: Kassen
for k in range(5): kasse(w("millionen", 18) - 0.6 + k * 0.14, 0.035)
# 19 neun Sekunden: tiefer Ton; 20 jetzt: Boom
T.fx(w("neun", 19), T.boom(1.2), 0.04); T.fx(w("jetzt", 20) + 0.1, T.boom(1.6), 0.045)
T.mischen()
