# Ton „Eltern-Tausch“: fester Hintergrundsound (Issue #44/#48/#53), Stimme unbearbeitet (Issue #41).
# Geräusche: Platz (Vögel), Unterschrift-Klick + Fanfare bei 24 Stunden, Wecker-Piepen, Uhr bei jeder Uhrzeit, Boom bei der Sechs, Glitzer beim
# Brokkoli, Jubel + Plopps bei den 50 Pizzen, tiefer Ton beim Grinsen, Jubel der Stadt, Fanfare im Fernsehen, Kassen-Booms bei den Rechnungen,
# Klingeln beim Chef, Zocken-Piepser, Uhr um 23 Uhr, Fanfare + Glitzer um Mitternacht, Booms beim Kleingedruckten.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"kinder": "kids", "unterschrieben": "signed", "vierundzwanzig": "twenty-four", "wecke": "wake", "ranzen": "backpack", "sieben": "seven", "sechs": "f",
     "drei": "three", "pommes": "fries", "fünfzig": "fifty", "straße": "street", "grinst": "grinning", "stadt": "town", "zwei": "two", "miete": "rent",
     "strom": "power", "pizzen": "pizzas", "chef": "boss", "mitternacht": "midnight", "koche": "cook", "zocken": "gaming", "fünf": "five", "elf": "eleven",
     "vorbei": "over", "endlich": "finally", "kleingedruckte": "print", "automatisch": "automatically", "jahr": "year"}
T = Ton()
def w(wort, zeile, ende=False):
    try: return T.wz(W.get(wort, wort) if EN else wort, zeile, ende)
    except StopIteration: return T.Z[zeile] + 0.3
T.musik(stimmungen[:len(T.Z)])
def sieg(t, g=0.05):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.12, T.glocke(m, 1.2), g)
def plopp(t, g=0.05): T.fx(t, T.sweep(900, 300, 0.08), g)
def kling(t, n=3, g=0.04):
    for k in range(n): T.fx(t + k * 0.32, T.piep(1320, 0.1), g); T.fx(t + k * 0.32 + 0.12, T.piep(1660, 0.1), g)

# 0 Hook (Platz): Vögel, tiefer Ton bei „Kinder“
T.voegel(T.Z[0], T.E[1] - T.Z[0]); T.fx(w("kinder", 0), T.boom(1.6), 0.04)
# 1 Unterschrift: Klick + Glitzer, 24 Stunden: Fanfare
T.fx(w("unterschrieben", 1) - 0.1, T.klick(1.0), 0.08); T.glitzer(w("unterschrieben", 1), 0.8, dichte=6, g=0.02); sieg(w("vierundzwanzig", 1), 0.04)
# 2 Wecker (Piepen), dann Platz mit Vögeln
for k in range(4): T.fx(T.Z[2] + 0.1 + k * 0.25, T.piep(2200, 0.12), 0.035)
T.voegel(w("ranzen", 2) - 0.2, T.E[2] - w("ranzen", 2) + 0.4)
# 3 Klasse: Uhr, Kreide-Klick, Boom bei der Sechs
T.uhr(T.Z[3], 0.8, 0.05); T.fx(w("sieben", 3, ) - 0.1, T.klick(1.0), 0.05); T.fx(w("sechs", 3), T.boom(1.8), 0.05)
# 4 Brokkoli: Glitzer; 5 Pommes: Plopp
T.glitzer(w("drei", 4) - 0.2, 1.0, dichte=6, g=0.02); plopp(w("pommes", 5), 0.05)
# 6 Bestellung: Klick, „Straße“: Jubel + Plopps + Fanfare
T.fx(w("fünfzig", 6) - 0.1, T.klick(1.0), 0.07); ts = w("straße", 6) - 0.2
T.jubel(ts, T.E[6] - ts + 0.4); T.voegel(ts, T.E[6] - ts + 0.4)
for k in range(10): plopp(ts + k * 0.08, 0.03)
sieg(ts + 0.1, 0.04)
# 7 Papa grinst: tiefer Ton, Glitzer
T.fx(w("grinst", 7) - 0.1, T.boom(1.6), 0.045); T.glitzer(w("grinst", 7), 0.8, dichte=5, g=0.018)
# 8 Stadt: Jubel + Schritte
T.jubel(T.Z[8], T.E[8] - T.Z[8] + 0.3); T.schritte(T.Z[8], T.E[8] - T.Z[8], g=0.05)
# 9 Fernsehen: Fanfare, „zwei“: Boom
sieg(T.Z[9] + 0.1, 0.04); T.fx(w("zwei", 9), T.boom(1.6), 0.04)
# 10 Rechnungen: Uhr, drei Booms mit fallendem Sweep
for wort in ("miete", "strom", "pizzen"): t0 = w(wort, 10); T.fx(t0, T.sweep(700, 200, 0.3), 0.025)
T.fx(w("pizzen", 10, True), T.boom(1.4), 0.045)
# 11 Chef ruft an: Klingeln, Mitternacht: Boom
kling(T.Z[11] + 0.05, 3, 0.035); T.fx(w("mitternacht", 11), T.boom(1.8), 0.045)
# 12 Kochen (Zisch), Zocken: Piepser
T.fx(w("koche", 12), T.zisch(0.5), 0.03); tz = w("zocken", 12)
for k in range(6): T.fx(tz - 0.3 + k * 0.16, T.piep(880 + 220 * (k % 3), 0.08), 0.03)
# 13 Papa bettelt: Piepser im Hintergrund
for k in range(5): T.fx(T.Z[13] + 0.2 + k * 0.4, T.piep(660 + 220 * (k % 2), 0.07), 0.022)
# 14 23 Uhr: Uhr tickt langsam
T.uhr(T.Z[14], T.E[14] - T.Z[14], 0.05)
# 15 Mitternacht: Glocke, „Endlich!“: Fanfare + Glitzer + Plopps (Konfetti)
T.fx(T.Z[15] + 0.05, T.glocke(72, 2.0), 0.05); te = w("endlich", 15); sieg(te - 0.1, 0.05); T.glitzer(te, 1.4, dichte=8, g=0.022)
for k in range(6): plopp(te + k * 0.1, 0.03)
# 16 Kleingedrucktes: tiefer Ton
T.fx(w("kleingedruckte", 16), T.boom(1.8), 0.045)
# 17 automatisch: Sweep runter, Jahr: großer Boom; Eltern jubeln (Zocken-Piepser)
T.fx(w("automatisch", 17) - 0.2, T.sweep(800, 120, 0.7), 0.035); tj = w("jahr", 17); T.fx(tj, T.boom(2.4), 0.06)
T.jubel(tj + 0.1, T.E[17] - tj + 1.0)
T.mischen()
