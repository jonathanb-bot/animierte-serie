# Ton „Goldener Stift“: fester Hintergrundsound (Issue #44/#48), Stimme unbearbeitet (Issue #41).
# Geräusche: Kasse bei jeder Eins, Glitzer beim goldenen Stift, Jubel beim Geldregen und bei Papas erster Eins, Gemurmel/Jubel der Menge,
# Boom bei „Welt“, tiefer Ton bei Opa, Sirene-artiger Alarmton bei der Eilmeldung, fallende Kassen beim Minus-Zähler, Wurf-Zisch, Glitzer am Morgen.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"tausend": "thousand", "goldenen": "golden", "einsen": "a's", "mathe": "math", "deutsch": "english", "englisch": "spanish", "zehntausend": "ten",
     "führerscheinprüfung": "driving", "eine": "an", "haus": "house", "hundert": "hundred", "millionen": "million", "welt": "world", "opa": "grandpa",
     "grund": "reason", "eilmeldung": "breaking", "kostet": "costs", "mir": "me", "weg": "away", "werfe": "throw", "wieder": "again", "zehn": "ten", "arbeiten": "tests"}
T = Ton()
def w(wort, zeile, ende=False):
    try: return T.wz(W.get(wort, wort) if EN else wort, zeile, ende)
    except StopIteration: return T.Z[zeile] + 0.3
T.musik(stimmungen[:len(T.Z)])

def pling(t, g=0.07): T.fx(t, T.glocke(96, 1.0), g); T.fx(t + 0.09, T.glocke(103, 0.9), g * 0.7)
def kasse(t, g=0.06): T.fx(t, T.klick(1.0), g); T.fx(t + 0.06, T.glocke(100, 0.8), g)
def sieg(t, g=0.06):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.12, T.glocke(m, 1.2), g)

# 0 Hook: Kasse bei „tausend“
kasse(w("tausend", 0) - 0.3, 0.05); kasse(w("tausend", 0) - 0.15, 0.04)
# 1 goldener Stift: Glitzer + Pling
T.glitzer(w("goldenen", 1) - 0.2, 1.4, dichte=7, g=0.024); pling(w("einsen", 1), 0.04)
# 2 drei Einsen: je eine Kasse
for x in ("mathe", "deutsch", "englisch"): kasse(w(x, 2) + 0.25, 0.045)
# 3 zehntausend: Kassen + Jubel
for k in range(5): kasse(w("zehntausend", 3) - 0.6 + k * 0.13, 0.035)
T.jubel(T.Z[3], T.E[3] - T.Z[3] + 0.3)
# 4/5 Papa: kleine Fanfare zur ersten Eins
sieg(T.Z[5] + 0.1, 0.045)
# 6 halbe Stadt vor dem Haus: Gemurmel/Jubel leise
T.jubel(T.Z[6] + 0.3, T.E[7] - T.Z[6])
# 7 hundert Euro: Kasse
kasse(w("hundert", 7), 0.045)
# 8 fünf Millionen: viele Kassen + Jubel
T.jubel(T.Z[8], T.E[8] - T.Z[8] + 0.3)
for k in range(6): kasse(w("millionen", 8) - 0.7 + k * 0.12, 0.033)
# 9 klügste Stadt der Welt: Fanfare + Boom
sieg(w("welt", 9) - 0.2, 0.04); T.fx(w("welt", 9), T.boom(1.4), 0.035)
# 10 Opa starrt: tiefer Ton; 11 Geheimnis: Glitzer
T.fx(T.Z[10] + 0.2, T.boom(1.4), 0.04); T.glitzer(w("grund", 11) - 0.3, 1.0, dichte=6, g=0.02)
# 12 Eilmeldung: Alarm-Doppelton + Boom
te = w("eilmeldung", 12)
for k in range(3): T.fx(te - 0.3 + k * 0.28, T.glocke(91, 0.25), 0.05); T.fx(te - 0.16 + k * 0.28, T.glocke(86, 0.25), 0.05)
T.fx(T.E[12] - 0.1, T.boom(1.6), 0.045)
# 13 kostet: tiefer Boom
T.fx(w("kostet", 13), T.boom(1.6), 0.05)
# 14 alle wollen das Geld: fallende Kassen
for k in range(8): kasse(T.Z[14] + 0.3 + k * 0.3, 0.03)
# 16 Wurf: Zisch; 17 wieder da: Glitzer + Boom
T.fx(w("werfe", 16), T.zisch(0.8), 0.045); T.glitzer(w("wieder", 17) - 0.2, 1.4, dichte=7, g=0.024); T.fx(w("wieder", 17), T.boom(1.4), 0.04)
# 18 zehn Arbeiten: Kasse rot + Boom zum Schluss
kasse(w("zehn", 18) - 0.2, 0.04); T.fx(w("arbeiten", 18), T.boom(2.0), 0.05)
T.mischen()
