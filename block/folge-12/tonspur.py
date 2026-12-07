# Ton „Gemüse“: fester Hintergrundsound (Issue #44/#48), Stimme unbearbeitet (Issue #41).
# Geräusche: Kasse bei „fünfzig Euro“, tiefer Ton bei „älter“, Rascheln/Klicks beim Gummibärchen-Essen, Zeit-Sweep + Boom bei „einundfünfzig“,
# Pling beim Lehrer, Geheimnis-Pling, Knack-Klicks + Kassen beim Karotten-Essen, Motor-Sweep bei „Ferrari“, Jubel/Menge an der Schlange,
# Boom bei „Halloween“, Pling beim Kleingedruckten, Glitzer bei „jünger“, Kassen + Rückwärts-Sweep + Fanfare + Konfetti bei „elf“,
# schnelle Klicks bei Opas neunzig Rosenkohl, Glocke bei „Klasse“.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton, env
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"euro": "dollars", "älter": "older", "gummibärchen": "gummy", "einundfünfzig": "fifty", "lehrer": "teacher", "weg": "way", "karotten": "carrots",
     "fünfzehntausend": "thousand", "ferrari": "ferrari", "ausverkauft": "out", "gurke": "cucumber", "halloween": "halloween", "opa": "grandpa",
     "kleingedruckte": "print", "jünger": "younger", "zweitausend": "thousand", "elf": "eleven", "neunzig": "ninety", "klasse": "class", "acht": "eight"}
T = Ton()
def w(wort, zeile, ende=False):
    try: return T.wz(W.get(wort, wort) if EN else wort, zeile, ende)
    except StopIteration: return T.Z[zeile] + 0.3
T.musik(stimmungen[:len(T.Z)])

def pling(t, g=0.07): T.fx(t, T.glocke(96, 1.0), g); T.fx(t + 0.09, T.glocke(103, 0.9), g * 0.7)
def kasse(t, g=0.06): T.fx(t, T.klick(1.0), g); T.fx(t + 0.06, T.glocke(100, 0.8), g)
def knack(t, g=0.04): T.fx(t, T.klick(1.0), g)
def sieg(t, g=0.06):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.12, T.glocke(m, 1.2), g)

# 0 Hook: Kasse bei Euro, tiefer Ton bei älter
kasse(w("euro", 0) - 0.1); T.glitzer(w("euro", 0) - 0.1, 0.7, dichte=5, g=0.02); T.fx(w("älter", 0), T.boom(1.2), 0.03)
# 1 Gummibärchen: Kau-Klicks
for k in range(6): knack(w("gummibärchen", 1) + k * 0.18, 0.025)
# 2 einundfünfzig: Sweep nach oben + Boom
te = w("einundfünfzig", 2); T.fx(te - 0.6, T.sweep(300, 1400, 0.6) * env(0.6, 0.05, 0.1), 0.035); T.fx(te, T.boom(1.6), 0.05)
# 4 Lehrer: Pling
pling(w("lehrer", 4), 0.04)
# 5 Geheimnis
pling(T.Z[5] + 0.3, 0.04)
# 6 Karotten knacken, Kassen
for k in range(8): knack(w("karotten", 6) + k * 0.12, 0.03)
for k in range(4): kasse(w("fünfzehntausend", 6) - 0.4 + k * 0.15, 0.035)
# 7 Ferrari: Motor-Sweep
tf = w("ferrari", 7); T.fx(tf, T.sweep(120, 420, 0.9) * env(0.9, 0.05, 0.3), 0.04)
# 8 Ausverkauft: Boom
T.fx(w("ausverkauft", 8), T.boom(1.2), 0.04)
# 9 Schlange: Menge murmelt (Jubel leise)
T.jubel(T.Z[9] + 0.2, T.E[9] - T.Z[9] + 0.2)
# 10 Halloween abgesagt: Boom
T.fx(w("halloween", 10), T.boom(2.0), 0.05)
# 11 „Opa“: Kinderlachen als kurzer Jubel
T.jubel(w("opa", 11) - 0.1, 1.0)
# 12 Kleingedrucktes: Pling; 13 jünger: Glitzer
pling(w("kleingedruckte", 12), 0.05); T.glitzer(w("jünger", 13) - 0.2, 1.2, dichte=6, g=0.025)
# 15 vierzig Rosenkohl: Klicks, Kassen, Rückwärts-Sweep, Fanfare bei elf
t0 = T.Z[15] + 0.3; tel = w("elf", 15)
for k in range(10): knack(t0 + k * (tel - t0) / 10, 0.025)
for k in range(4): kasse(w("zweitausend", 15) - 0.3 + k * 0.15, 0.035)
T.fx(tel - 0.7, T.sweep(1400, 300, 0.6) * env(0.6, 0.05, 0.1), 0.03); sieg(tel); T.jubel(tel, T.E[15] - tel + 0.6); T.glitzer(tel, 1.2, dichte=6, g=0.02)
# 16 Opa neunzig Rosenkohl: schnelle Klicks
tn = w("neunzig", 16)
for k in range(14): knack(tn + k * 0.1, 0.025)
# 17 Klasse: Schulglocke
for k in range(3): T.fx(w("klasse", 17) + k * 0.25, T.glocke(100, 0.6), 0.03)
T.mischen()
