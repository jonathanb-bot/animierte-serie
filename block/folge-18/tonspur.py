# Ton „Zeit anhalten“: fester Hintergrundsound (Issue #44/#48/#53), Stimme unbearbeitet (Issue #41).
# Geräusche: Fest auf dem Platz (Jubel, Vögel) bis zum Schnipsen, Schnips-Klick + tiefer Fall-Sweep beim Anhalten (danach still), Glitzer beim
# Eis, Niesen-Zisch, Kasse/Fanfare bei 30 Einsen, Ploppen bei den Ballons, tiefer Ton bei der leeren Tasse, Boom bei „Opa!“, Uhr-Ticken bei Opas
# Zahlen, Schnips + steigender Sweep beim Zurückschnipsen (Jubel/Vögel wieder da), Fanfare im Fernsehen, Glitzer zum Schluss.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"anhalten": "stop", "schnipsen": "snap", "alles": "everything", "vögel": "birds", "wasserstrahl": "water", "hundert": "hundred", "niest": "sneeze",
     "propellermütze": "propeller", "dreißig": "thirty", "zehntausend": "ten", "leer": "empty", "kopf": "head", "opa": "grandpa", "fünfzig": "fifty",
     "zehn": "ten", "sechzig": "sixty", "älter": "older", "schnipse": "snap", "weiter": "going", "welt": "world", "grinst": "grins", "papa": "dad", "haare": "hair"}
T = Ton()
def w(wort, zeile, ende=False):
    try: return T.wz(W.get(wort, wort) if EN else wort, zeile, ende)
    except StopIteration: return T.Z[zeile] + 0.3
T.musik(stimmungen[:len(T.Z)])
def sieg(t, g=0.05):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.12, T.glocke(m, 1.2), g)
def plopp(t, g=0.05): T.fx(t, T.sweep(900, 300, 0.08), g)
t_stop = w("alles", 1) - 0.1; t_los = w("schnipse", 13) + 0.15

# 0 Hook: eingefroren – leiser Glitzer, tiefer Ton
T.glitzer(T.Z[0] + 0.2, 2.0, dichte=6, g=0.02); T.fx(w("anhalten", 0), T.boom(1.6), 0.03)
# 1 Fest bis zum Schnipsen: Jubel + Vögel, dann Klick und fallender Sweep, Stille
T.jubel(T.Z[1], t_stop - T.Z[1]); T.voegel(T.Z[1], t_stop - T.Z[1])
T.fx(w("schnipsen", 1) - 0.1, T.klick(1.0), 0.09); T.fx(t_stop, T.sweep(900, 80, 0.9), 0.05); T.fx(t_stop, T.boom(1.8), 0.04)
# 2 Vögel/Wasser erstarrt: Glitzer
T.glitzer(w("wasserstrahl", 2) - 0.1, 1.2, dichte=7, g=0.022)
# 3 Eis: Glitzer + Fanfare bei hundert
T.glitzer(w("hundert", 3) - 0.3, 1.0, dichte=6, g=0.02); sieg(w("hundert", 3), 0.04)
# 4 Niesen (erstarrt) + Propellermütze: Zisch und kleiner Plopp
T.fx(T.Z[4] + 0.3, T.zisch(0.5), 0.03); plopp(w("propellermütze", 4), 0.05); T.glitzer(w("propellermütze", 4), 0.8, dichte=5, g=0.018)
# 5 Dreißig Einsen: Fanfare
sieg(w("dreißig", 5) - 0.1, 0.045)
# 6 Ballons: viele Plopps + Glitzer
for k in range(10): plopp(w("zehntausend", 6) - 0.4 + k * 0.14, 0.035)
T.glitzer(w("zehntausend", 6), 1.6, dichte=8, g=0.022)
# 7 leere Tasse: tiefer Ton
T.fx(w("leer", 7) - 0.1, T.boom(1.8), 0.045)
# 8 Kopf dreht sich: Sweep, „Opa!“: Boom
T.fx(w("kopf", 8) - 0.3, T.sweep(200, 600, 0.5), 0.03); T.fx(w("opa", 8), T.boom(1.6), 0.05)
# 10 zehn Stunden: Uhr; 11 sechzig: Glitzer; 12 älter: Boom
T.uhr(w("zehn", 10) - 0.2, 1.6, 0.05); T.glitzer(w("sechzig", 11) - 0.2, 1.0, dichte=6, g=0.02); T.fx(w("älter", 12), T.boom(1.8), 0.045)
# 13 Zurückschnipsen: Klick + steigender Sweep, danach Jubel und Vögel
T.fx(w("schnipse", 13) - 0.1, T.klick(1.0), 0.09); T.fx(t_los - 0.1, T.sweep(80, 900, 0.8), 0.045)
T.jubel(t_los, T.E[13] - t_los + 0.3); T.voegel(t_los, T.E[13] - t_los + 0.5)
# 14 Fernsehen: Fanfare, Welt: Boom
sieg(T.Z[14] + 0.1, 0.04); T.fx(w("welt", 14), T.boom(1.4), 0.035)
# 15 Opa grinst: Glitzer; 16 Papa: Boom + Klick (Hand hoch)
T.glitzer(w("grinst", 15) - 0.2, 0.9, dichte=5, g=0.018)
T.fx(w("papa", 16) - 0.1, T.boom(1.6), 0.04); T.fx(w("haare", 16), T.klick(1.0), 0.06); T.fx(w("haare", 16) + 0.3, T.boom(2.2), 0.05)
T.mischen()
