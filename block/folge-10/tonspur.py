# Ton „Rückwärts“: fester Hintergrundsound (Issue #44/#48), Stimme unbearbeitet (Issue #41).
# Geräusche: Glitzer/Kasse bei „gratis“, Minus-Töne bei jedem Schritt nach vorne, Motor beim Sportwagen, Einkaufswagen-Klappern,
# Rückfahr-Piepen der Busse, Jubel beim Marathon, Flugzeug-Rauschen, Bus-Hupe + Piepen bei der Gefahr, Schritte beim Rennen,
# Bremsen + Stille, Donner bei „pleite“, Schritte der Menge + Kassen-Regen beim Twist, Fanfare-Glitzer am Ende.
# Englisch: SPRACHE=en PLAN=en/plan_yt.json STIMME=en/stimme_yt.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton, env
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"gratis": "free", "tausend": "thousand", "null": "zero", "sportwagen": "sports", "einkaufswagen": "shopping", "bäcker": "bakery",
     "fünftausend": "five", "busse": "buses", "zehntausend": "ten", "flugzeuge": "planes", "bus": "bus", "rennen": "run",
     "trotzdem": "anyway", "schreie": "scream", "hält": "stops", "pleite": "broke", "millionen": "million", "vorne": "forward"}
T = Ton()
def w(wort, zeile, ende=False):
    try: return T.wz(W.get(wort, wort) if EN else wort, zeile, ende)
    except StopIteration: return T.Z[zeile] + 0.3
T.musik(stimmungen[:len(T.Z)])

def pling(t, g=0.07): T.fx(t, T.glocke(96, 1.0), g); T.fx(t + 0.09, T.glocke(103, 0.9), g * 0.7)
def kasse(t, g=0.06): T.fx(t, T.klick(1.0), g); T.fx(t + 0.06, T.glocke(100, 0.8), g)
def minus(t, g=0.05): T.fx(t, T.sweep(700, 300, 0.25) * env(0.25, 0.01, 0.1), g)
def rueckpiep(t, n=3, g=0.03):
    for k in range(n): T.fx(t + k * 0.5, T.piep(1000, 0.25), g)

# 0 Hook: gratis – Glitzer
pling(w("gratis", 0)); T.glitzer(w("gratis", 0), 1.2, dichte=5, g=0.02)
# 1 Schritt nach vorne: Minus-Ton
minus(w("tausend", 1), 0.06)
# 2 Geheimnis
pling(T.Z[2] + 0.3, 0.04)
# 3 Sportwagen null Euro: Kasse + Glitzer; 4 Papa fährt: Motor
kasse(w("null", 3)); T.glitzer(w("null", 3), 1.0, dichte=5, g=0.02)
T.fx(T.Z[4], T.brumm(T.E[4] - T.Z[4] + 0.3, 45) * 0.6, 0.03)
# 5 Einkaufswagen: Klappern; 6 Mama: Kasse
for k in range(8): T.fx(T.Z[5] + 0.3 + k * 0.28, T.klick(0.8), 0.04)
kasse(w("null", 6), 0.07)
# 7 Ein Schritt: Minus; 8 viermal stolpern: 4 Minus-Töne
minus(w("tausend", 7), 0.07)
for k in range(4 if T.E[8] - T.Z[8] > 0.1 else 0): minus(T.Z[8] + 0.2 + k * 0.35, 0.05)
# 9 Busse: Rückfahr-Piepen
rueckpiep(w("busse", 9) - 0.1, 3)
# 10 Marathon: Jubel + Schritte
T.jubel(T.Z[10] + 0.2, T.E[10] - T.Z[10] + 0.4); T.schritte(T.Z[10], T.E[10] - T.Z[10], abst=0.18, g=0.04)
# 11 Flugzeuge: Rauschen
if T.E[11] - T.Z[11] > 0.1: T.fx(T.Z[11], T.rausch(T.E[11] - T.Z[11] + 0.5, 150, 1200) * env(T.E[11] - T.Z[11] + 0.5, 0.6, 0.8), 0.04)
# 12 Geheimnis-Pling
pling(T.Z[12] + 0.2, 0.04)
# 13 Bus kommt: Rückfahr-Piepen + Hupe
rueckpiep(T.Z[13] + 0.2, 5, 0.04); T.fx(w("bus", 13), T.brumm(0.6, 220), 0.03)
# 15/16 Rennen: Schritte
T.schritte(w("trotzdem", 16) - 0.4, T.E[16] - T.Z[16] + 0.6, abst=0.16, g=0.06)
# 17 Schrei, Bremsen, Stopp
T.fx(w("hält", 17, True), T.rausch(0.6, 2000, 6000) * env(0.6, 0.02, 0.3), 0.04); T.fx(w("hält", 17, True) + 0.1, T.boom(0.8), 0.03)
# 18 pleite: Minus + Donner
minus(T.Z[18] + 0.2, 0.06); T.fx(w("pleite", 18), T.boom(2.5), 0.05)
# 19 Menge dreht sich um: Schritte der Menge
T.schritte(T.E[19] - 1.2, 1.0, abst=0.25, g=0.06); T.jubel(T.E[19] - 0.6, 0.6)
# 20 Zehn Millionen: Kassen-Regen + Jubel + Glitzer
for k in range(6): kasse(w("millionen", 20) - 0.3 + k * 0.18, 0.04)
T.jubel(w("millionen", 20), T.E[20] - w("millionen", 20) + 0.5); T.glitzer(w("millionen", 20), T.E[20] - w("millionen", 20), dichte=6, g=0.02)
# 21 Opa: Pling
pling(T.E[21] - 0.2, 0.05)
T.mischen()
