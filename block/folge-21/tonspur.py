# Ton „Die Geisterarmee“: Geschichts-Folge → dramatischere Musik geschichte.wav automatisch (THEMA, tonbib.bett_thema), Stimme unbearbeitet (Issue #41).
# Geräusche: Vögel am Tag, tiefer Ton beim Hook, Ächzen/Sweep beim Hochheben, Glocke bei 30 Tonnen, Schritte nachts, Motoren-Brummen + Rasseln aus dem Wald,
# Lautsprecher-Brummen, Quietschen beim Drücken, Pumpen-Zischen, Funk-Piepser, Klick + tiefer Ton bei der Taschenlampe, Zähler-Glitzer, Stempel, Jubel am Schluss.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"panzer": "tank", "tonnen": "tons", "stark": "strong", "nacht": "night", "fünfzig": "fifty", "motoren": "engines", "lautsprecher": "speakers", "drückst": "push",
     "gummi": "rubber", "zweiundvierzig": "ninety-three", "aufgepumpt": "pumped", "geisterarmee": "ghost", "lärm": "noise", "funksprüchen": "radio", "taschenlampe": "flashlight",
     "entdeckt": "spotted", "wort": "word", "feind": "enemy", "sechshundert": "six", "echte": "real", "geheim": "secret", "allein": "myself"}
T = Ton()
def w(wort, zeile, ende=False, frac=0.4):
    try: return T.wz(W.get(wort, wort) if EN else wort, zeile, ende)
    except StopIteration: return T.Z[zeile] + frac * (T.E[zeile] - T.Z[zeile])
T.musik(stimmungen[:len(T.Z)])
def sieg(t, g=0.05):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.12, T.glocke(m, 1.2), g)
# 0–2 Tag: Vögel, tiefer Ton beim Hook, Hebe-Sweep
T.voegel(0.0, T.E[2]); T.fx(0.3, T.boom(1.8), 0.035); T.fx(0.2, T.sweep(160, 520, 1.3), 0.03); T.fx(w("panzer", 0), T.boom(1.6), 0.04)
T.fx(w("tonnen", 1), T.glocke(70, 1.6), 0.035); T.fx(w("stark", 2), T.sweep(500, 1400, 0.3), 0.02)
# 3 Opa: kleiner Ton
T.fx(T.Z[3] + 0.1, T.klick(0.8), 0.03)
# 4 Nacht: Schritte im Gras, leise
T.schritte(T.Z[4] + 0.1, T.E[4] - T.Z[4], abst=0.3, g=0.045)
# 5 fünfzig Panzer: tiefer Ton + Zähler
T.fx(w("fünfzig", 5) - 0.2, T.boom(2.2), 0.05); T.glitzer(w("fünfzig", 5) - 0.2, 0.9, dichte=6, g=0.016)
# 6 Motoren + Ketten aus dem Wald (Brummen, Rasseln = schnelle Klicks)
tm = w("motoren", 6) - 0.2; T.fx(tm, T.brumm(T.E[7] - tm, 42), 0.05); T.fx(tm, T.knurren(T.E[6] - tm + 0.6, 0.6), 0.03)
for k in range(int((T.E[6] - tm) / 0.09)): T.fx(tm + k * 0.09, T.klick(0.5), 0.018)
# 7 Lautsprecher: Brummen hält an, Sweep bei der Enthüllung
T.fx(w("lautsprecher", 7) - 0.5, T.sweep(220, 900, 0.5), 0.03)
# 8 Drücken: Quietschen (hoher Sweep hin und her), Gummi = Glocke
td = w("drückst", 8, frac=0.1) + 0.3; T.fx(td, T.sweep(700, 1300, 0.25), 0.025); T.fx(td + 0.28, T.sweep(1300, 800, 0.25), 0.022); T.fx(w("gummi", 8), T.glocke(79, 1.2), 0.04)
# 9 42 kg: Glitzer; Pumpe: Zischen im Takt
T.glitzer(w("zweiundvierzig", 9) - 0.2, 0.8, dichte=6, g=0.016)
ta = w("aufgepumpt", 9) - 0.3
for k in range(5): T.fx(ta + k * 0.42, T.zisch(0.3), 0.03)
# 10 Geisterarmee: geheimnisvolle Glocke
T.fx(w("geisterarmee", 10), T.glocke(67, 2.0), 0.035)
# 11 Gummi (Zischen), Lärm (Brummen), Funk (Piepser)
T.fx(T.Z[11] + 0.1, T.zisch(0.35), 0.03); T.fx(w("lärm", 11) - 0.1, T.brumm(0.9, 45), 0.05)
for k in range(5): T.fx(w("funksprüchen", 11) - 0.15 + k * 0.13, T.piep(1500 + 300 * (k % 2), 0.06), 0.02)
# 12 Taschenlampe: Klick + tiefer Ton
T.fx(w("taschenlampe", 12) - 0.3, T.klick(1.0), 0.08); T.fx(w("entdeckt", 12), T.boom(2.0), 0.05)
# 13 Psst: leises Zischen
T.fx(T.Z[13] + 0.6, T.zisch(0.6), 0.025)
# 14 Feind: tiefer Ton
T.fx(w("feind", 14), T.boom(1.8), 0.04)
# 15 600 Attrappen: Zähler-Glitzer + Glocke
T.glitzer(w("sechshundert", 15) - 0.3, 1.1, dichte=8, g=0.02); T.fx(T.Z[15] + 0.2, T.sweep(200, 700, 0.6), 0.02)
# 16 Karte: Pfeile (Sweeps), echte Armee: Sieg
T.fx(T.Z[16] + 0.3, T.sweep(300, 120, 1.2), 0.03); sieg(w("echte", 16), 0.035)
# 17 Stempel GEHEIM: Klick + Boom
tg = w("geheim", 17) - 0.3; T.fx(tg, T.klick(1.0), 0.09); T.fx(tg, T.boom(1.4), 0.04)
# 18–19 Schluss: Vögel, Jubel + Glocken bei „allein“
T.voegel(T.Z[18], T.E[19] - T.Z[18] + 1.6); T.jubel(w("allein", 19) + 0.3, 1.5); sieg(w("allein", 19) + 0.2, 0.045)
T.mischen()
