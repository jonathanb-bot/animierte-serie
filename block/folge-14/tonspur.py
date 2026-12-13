# Ton „Kinder-Bürgermeister“: fester Hintergrundsound (Issue #44/#48), Stimme unbearbeitet (Issue #41).
# Geräusche: Jubel der Kinder (Hook, Geldregen, Schluss), Zähl-Ticks bis 100 Gesetze, Pling bei „Bürgermeister“/„Hausaufgaben“, Kassen bei
# „tausend“/„Millionen“, Boom bei „190 Ländern“, „leer“, „Haus“, „22.000“, tiefer Ton bei „blass“, Glitzer beim Geheimnis, Uhr-Ticken bei 23:59,
# Fanfare bei „jeden Tag Montag“, drei Glockenschläge um Mitternacht, fallende Kassen beim Schulden-Zähler am Schluss.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton, env
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"bürgermeister": "mayor", "hundert": "hundred", "hausaufgaben": "homework", "tausend": "thousand", "millionen": "million", "hundertneunzig": "ninety",
     "blass": "pale", "sechzig": "sixty", "leer": "empty", "haus": "house", "neunundfünfzig": "fifty-nine", "montag": "monday", "mitternacht": "midnight",
     "grinst": "grins", "zweiundzwanzigtausend": "twenty-two", "jeden": "every", "zwölf": "twelve", "immer": "forever"}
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

# 0 Hook: Kinder jubeln, Pling bei „Bürgermeister“
T.jubel(T.Z[0], T.E[0] - T.Z[0] + 0.2); pling(w("bürgermeister", 0), 0.05)
# 1 hundert Gesetze: schnelle Ticks, Pling bei 100
th = w("hundert", 1); tick(th - 0.8, th + 0.2, 12, 0.022); pling(th + 0.25, 0.045)
# 2 Lehrer machen Hausaufgaben: Pling
pling(w("hausaufgaben", 2), 0.05)
# 3 Herr Bürgermeister: Pling; 4 Papa: kleine Fanfare nach dem Salut
pling(w("bürgermeister", 3), 0.04); sieg(T.E[4] + 0.05, 0.035)
# 5 tausend Euro: Kassen + Jubel
for k in range(3): kasse(w("tausend", 5) + k * 0.15, 0.04)
T.jubel(w("tausend", 5), T.E[5] - w("tausend", 5) + 0.3)
# 6 zwölf Millionen: Jubel, Kassen
T.jubel(T.Z[6], T.E[6] - T.Z[6] + 0.3)
for k in range(5): kasse(w("millionen", 6) - 0.6 + k * 0.14, 0.035)
# 7 190 Länder: Boom
T.fx(w("hundertneunzig", 7), T.boom(1.6), 0.045)
# 8 blass: tiefer Ton; 9 Geheimnis: Glitzer
T.fx(w("blass", 8), T.boom(1.4), 0.04); T.glitzer(w("sechzig", 9) - 0.2, 1.0, dichte=6, g=0.022)
# 10 leer: Boom; 11 Haus: Uhr-Ticken + Boom
T.fx(w("leer", 10), T.boom(1.6), 0.05)
tick(T.Z[11], w("haus", 11) - 0.2, 8, 0.022); T.fx(w("haus", 11), T.boom(1.4), 0.04)
# 13 23:59: Uhr-Ticken
tick(T.Z[13], T.E[13], 10, 0.025)
# 14 jeden Tag Montag: Fanfare
sieg(w("montag", 14), 0.06)
# 15 Mitternacht: drei Glockenschläge, dann Jubel bei „Montag“
tm = w("mitternacht", 15)
for k in range(3): T.fx(tm - 0.2 + k * 0.32, T.glocke(72, 1.6), 0.05)
T.jubel(w("montag", 15), T.E[15] - w("montag", 15) + 0.3); T.glitzer(w("montag", 15), 1.0, dichte=6, g=0.02)
# 16 Opa grinst: Pling
pling(T.Z[16] + 0.3, 0.03)
# 18 22.000 Tage: schnelle Ticks, Boom
tz = w("zweiundzwanzigtausend", 18); tick(T.Z[18] + 0.2, tz + 0.4, 14, 0.02); T.fx(tz + 0.45, T.boom(1.6), 0.045)
# 19 jeden Tag: Kasse + tiefer Ton
kasse(w("jeden", 19) - 0.1, 0.045); T.fx(w("jeden", 19), T.boom(1.2), 0.035)
# 20 Schulden-Zähler: fallende Kassen alle 0,45 s, Boom bei „für immer“
t20 = w("zwölf", 20)
for k in range(12):
    if t20 + k * 0.45 < T.E[20] + 0.6: kasse(t20 + k * 0.45, 0.03)
T.fx(w("immer", 20), T.boom(2.0), 0.05)
T.mischen()
