# Ton „Zocken“: fester Hintergrundsound (Issue #44/#48), Stimme unbearbeitet (Issue #41).
# Geräusche: Kasse/Glitzer bei „hundert Euro“, Verlierer-Ton (fallender Sweep) bei jeder Niederlage, Minus-Töne beim Zähler,
# Jubel in Schule/Platz, Countdown-Piepen + Boom bei „verloren“, Stille-Pling beim Kabel, Lade-Piep beim Hörgerät,
# Kassen-Regen beim Streichen der Schulden, Sieg-Fanfare (Glocken) + Jubel + Glitzer bei „gewonnen“, Abschalt-Ton bei Papa.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton, env
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"zocken": "gaming", "tausend": "thousand", "verlorene": "lose", "achthundert": "hundred", "verloren": "lost", "zehntausend": "thousand",
     "spielhalle": "arcade", "fünftausend": "thousand", "millionen": "million", "haus": "house", "drei": "three", "zwei": "two", "eins": "one",
     "kabel": "cable", "eingesteckt": "plugged", "hörgerät": "hearing", "weg": "gone", "gewonnen": "win", "papa": "console", "opa": "grandpa"}
T = Ton()
def w(wort, zeile, ende=False):
    try: return T.wz(W.get(wort, wort) if EN else wort, zeile, ende)
    except StopIteration: return T.Z[zeile] + 0.3
T.musik(stimmungen[:len(T.Z)])

def pling(t, g=0.07): T.fx(t, T.glocke(96, 1.0), g); T.fx(t + 0.09, T.glocke(103, 0.9), g * 0.7)
def kasse(t, g=0.06): T.fx(t, T.klick(1.0), g); T.fx(t + 0.06, T.glocke(100, 0.8), g)
def minus(t, g=0.05): T.fx(t, T.sweep(700, 300, 0.25) * env(0.25, 0.01, 0.1), g)
def verlierer(t, g=0.06):   # „wah-wah“: drei fallende Töne
    for k, (a, b) in enumerate([(520, 480), (480, 440), (440, 300)]): T.fx(t + k * 0.22, T.sweep(a, b, 0.2 if k < 2 else 0.5) * env(0.2 if k < 2 else 0.5, 0.01, 0.1), g)
def sieg(t, g=0.06):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.12, T.glocke(m, 1.2), g)

# 0 Hook: hundert Euro = Kasse, verlorene Runde = Verlierer-Ton
kasse(w("zocken", 0) - 0.2); T.glitzer(w("zocken", 0) - 0.2, 0.8, dichte=5, g=0.02); verlierer(w("verlorene", 0), 0.05)
# 1 Geständnis: tiefer Ton
T.fx(T.Z[1] + 0.1, T.boom(1.2), 0.02)
# 2 Geheimnis
pling(T.Z[2] + 0.3, 0.04)
# 3 Papa nachts: Kassen bei achthundert
for k in range(4): kasse(w("achthundert", 3) - 0.6 + k * 0.15, 0.035)
# 5 Erste Runde verloren
verlierer(w("verloren", 5)); minus(w("tausend", 5), 0.05)
# 6 Zehn Niederlagen: schnelle Minus-Töne
for k in range(8): minus(T.Z[6] + 0.3 + k * (T.E[6] - T.Z[6] - 0.6) / 8, 0.04)
# 7 Schule: Jubel; 8 Platz: großer Jubel
T.jubel(w("spielhalle", 7) - 0.3, T.E[7] - w("spielhalle", 7) + 0.6)
T.jubel(T.Z[8] + 0.2, T.E[8] - T.Z[8] + 0.4)
# 10 minus drei Millionen: Donner
T.fx(w("millionen", 10), T.boom(2.5), 0.05)
# 11 Mama: Schlag beim Haus
T.fx(w("haus", 11), T.boom(1.0), 0.03)
# 12 Countdown 3-2-1, verloren
for wd in ("drei", "zwei", "eins"): T.fx(w(wd, 12), T.piep(880, 0.15), 0.04)
verlierer(w("verloren", 12), 0.07); T.fx(w("verloren", 12), T.boom(2.0), 0.04)
# 13 Kabel: Pling, eingesteckt: Akzent
pling(w("kabel", 13), 0.05); T.fx(w("eingesteckt", 13), T.boom(1.2), 0.03)
# 14 Opa: Licht-Klick, Hörgerät: Lade-Piep
T.fx(w("opa", 14) - 0.1, T.klick(1.0), 0.06); T.fx(w("hörgerät", 14) + 0.2, T.piep(1400, 0.1), 0.03); T.fx(w("hörgerät", 14) + 0.4, T.piep(1800, 0.1), 0.03)
# 16 Schulden weg: Kassen-Regen + Glitzer
for k in range(6): kasse(w("weg", 16) - 0.4 + k * 0.15, 0.04)
T.glitzer(w("weg", 16), T.E[16] - w("weg", 16) + 0.3, dichte=6, g=0.02)
# 17 Eingesteckt (Klick), gewonnen: Fanfare, Jubel, Glitzer
T.fx(T.Z[17] + 0.15, T.klick(1.0), 0.07); sieg(w("gewonnen", 17)); T.jubel(w("gewonnen", 17), T.E[17] - w("gewonnen", 17) + 0.8); T.glitzer(w("gewonnen", 17), 1.2, dichte=6, g=0.02)
# 18 Papas Konsole geht aus: Abschalt-Sweep
T.fx(w("papa", 18), T.sweep(600, 80, 0.5) * env(0.5, 0.01, 0.2), 0.05)
T.mischen()
