# Ton „Der Tunnel“ (b17): fester Hintergrundsound (tonbib), Stimme unbearbeitet (Issue #41).
# Geräusche: Hubschrauber-Brummen + Schritte (Hook), Stiefel, Sprung in den Busch, Klappe knarrt/klickt, Stiefel über mir, Kriechen,
# Boom bei „zehn Meter“ und „200 km“, Glitzer bei Küche/Nebel, Zisch für Rauch, Hund knurrt/bellt, Licht-Sweep, Wasser-Rauschen beim Tauchen,
# Platschen beim Auftauchen, sanfte Glocken bei „sechzig Jahren“, Fanfare am Schluss.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton, env
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"soldaten": "soldiers", "stiefel": "boots", "näher": "closer", "busch": "bush", "leere": "nothing", "holzklappe": "trapdoor", "zu": "shut",
     "zehn": "ten", "drei": "three", "küche": "kitchen", "morgennebel": "fog", "termitenhügel": "termite", "zweihundert": "two", "hund": "dog",
     "licht": "light", "hand": "hand", "wasser": "water", "tauchen": "dive", "saigon": "saigon", "sechzig": "sixty", "breiter": "wider"}
T = Ton()
def R(d, lo, hi): return T.rausch(d, lo, hi) * env(d, 0.06, 0.3)   # weich ein/aus, kein Knacken
def w(wort, zeile, ende=False):
    try: return T.wz(W.get(wort, wort) if EN else wort, zeile, ende)
    except StopIteration: return T.Z[zeile] + 0.3
T.musik(stimmungen[:len(T.Z)])
def sieg(t, g=0.06):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.12, T.glocke(m, 1.2), g)
# 0 Hook: Hubschrauber fern, rennende Schritte
T.fx(T.Z[0], T.brumm(T.E[0] - T.Z[0] + 0.5, 28), 0.03); T.schritte(T.Z[0] + 0.1, T.E[0] - T.Z[0], abst=0.2, g=0.03); T.fx(w("soldaten", 0) - 0.1, T.boom(1.4), 0.04)
# 1 Stiefel kommen näher
T.schritte(T.Z[1], T.E[1] - T.Z[1] + 0.3, abst=0.42, g=0.05); T.fx(w("näher", 1), T.boom(1.2), 0.035)
# 2 Sprung in den Busch, Hand ins Leere
T.fx(w("busch", 2) - 0.1, R(0.5, 400, 3000) * 0.6, 0.05); T.fx(w("leere", 2), T.sweep(600, 200, 0.6), 0.03)
# 3 Holzklappe
T.fx(w("holzklappe", 3) - 0.2, T.klick(1.0), 0.05); T.glitzer(w("holzklappe", 3), 1.0, dichte=5, g=0.02)
# 4 Klappe zu, Stiefel über mir
T.fx(w("zu", 4), T.klick(1.0), 0.06); T.fx(w("zu", 4) + 0.05, T.boom(1.0), 0.04); T.schritte(w("stiefel", 4) - 0.3, 1.6, abst=0.45, g=0.06)
# 5 offene Frage
T.glitzer(T.Z[5] + 0.2, 1.4, dichte=5, g=0.02)
# 6 Kriechen, zehn Meter tief
T.schritte(T.Z[6] + 0.1, T.E[6] - T.Z[6], abst=0.25, g=0.025); T.fx(w("zehn", 6) - 0.1, T.boom(1.8), 0.05)
# 7 drei Etagen
T.fx(w("drei", 7) - 0.1, T.boom(1.4), 0.04)
# 8 Küche
T.glitzer(w("küche", 8), 1.0, dichte=5, g=0.02)
# 9 Rauch: Zischen, Nebel
T.fx(T.Z[9] + 0.3, T.zisch(1.6), 0.03); T.glitzer(w("morgennebel", 9) - 0.2, 1.0, dichte=5, g=0.018)
# 10 Termitenhügel
T.fx(w("termitenhügel", 10), T.boom(1.0), 0.03)
# 11 200 km
T.fx(w("zweihundert", 11), T.boom(2.0), 0.05); sieg(w("zweihundert", 11) + 0.4, 0.035)
# 12 Hund, Licht
T.fx(w("hund", 12) - 0.1, T.knurren(0.8, 1.0), 0.06); T.fx(w("licht", 12) - 0.2, T.sweep(300, 1400, 0.7), 0.035)
# 13 Hand gepackt
T.fx(w("hand", 13), T.boom(1.2), 0.04)
# 15 Wasser
T.fx(w("wasser", 15) - 0.2, R(1.5, 150, 900) * 0.5, 0.04)
# 16 Tauchen: Wasserrauschen
T.fx(w("tauchen", 16) - 0.3, R(T.E[16] - T.Z[16] + 0.6, 120, 700) * 0.6, 0.05)
# 17 Auftauchen: Platschen, Sieg
T.fx(T.Z[17] + 0.05, R(0.5, 500, 5000) * 0.7, 0.06); sieg(w("saigon", 17), 0.04)
# 18 sechzig Jahre
T.glitzer(w("sechzig", 18) - 0.2, 1.4, dichte=6, g=0.022)
# 19 breiter: Fanfare
sieg(w("breiter", 19) - 0.1, 0.05)
T.mischen()
