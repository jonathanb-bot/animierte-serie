# Ton „Gehalt“: fester Hintergrundsound (Issue #44/#48), Stimme unbearbeitet (Issue #41).
# Geräusche: Kasse/Geld-Glitzer beim Gehalt, Uhr-Piep 20:00, Achterbahn-Rauschen + Jubel, Jubel der Kinder, Kassen-Klick bei VERKAUFT,
# Brief-Zisch bei der Rechnung, Minus-Töne bei Miete/Strom/Essen, Knall + Rauch bei der kaputten Achterbahn, Donner bei „pleite“,
# Zauber-Pling beim einzigen Konto, Fanfare/Jubel vor dem Rathaus, Stopp-Ton vor dem Gesetz.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton, env
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"gehalt": "salary", "dreitausend": "thousand", "acht": "eight", "achterbahn": "coaster", "kinder": "kids", "einkaufsstraße": "street",
     "schule": "school", "rechnung": "bill", "miete": "rent", "strom": "power", "essen": "food", "kaputt": "broken", "pleite": "broke",
     "eins": "one", "euro": "dollar", "rathaus": "hall", "stadt": "town", "brei": "mush"}
T = Ton()
_wz = T.wz; T.wz = lambda wort, zeile, *a, **k: _wz(W.get(wort, wort) if EN else wort, zeile, *a, **k)
T.musik(stimmungen[:len(T.Z)])

def pling(t, g=0.07): T.fx(t, T.glocke(96, 1.0), g); T.fx(t + 0.09, T.glocke(103, 0.9), g * 0.7)
def kasse(t, g=0.06): T.fx(t, T.klick(1.0), g); T.fx(t + 0.06, T.glocke(100, 0.8), g)
def minus(t, g=0.05): T.fx(t, T.sweep(700, 300, 0.25) * env(0.25, 0.01, 0.1), g)

# 0 Hook: Geldregen, Glitzer
kasse(T.wz("gehalt", 0)); T.glitzer(T.wz("gehalt", 0), T.E[0] - T.wz("gehalt", 0) + 0.3, dichte=5, g=0.02)
# 1 Baby – Geheimnis-Pling
pling(T.Z[1] + 0.4, 0.04)
# 2 Zahltag: Kasse + Glitzer
kasse(T.wz("dreitausend", 2) - 0.3, 0.07); T.glitzer(T.Z[2], T.E[2] - T.Z[2], dichte=5, g=0.02)
# 3 Uhr 20:00: Piep
T.fx(T.wz("acht", 3), T.piep(1200, 0.2), 0.05)
# 5 Achterbahn: Zauber, Rauschen, Jubel
pling(T.wz("achterbahn", 5) - 0.1); T.fx(T.wz("achterbahn", 5), T.rausch(T.E[5] - T.wz("achterbahn", 5) + 0.3), 0.03)
# 6 alle Kinder: Jubel + Glitzer
T.jubel(T.wz("kinder", 6) - 0.2, T.E[6] - T.wz("kinder", 6) + 0.6); T.glitzer(T.wz("kinder", 6), 1.5, dichte=6, g=0.02)
# 7 Einkaufsstraße verkauft: Kasse
kasse(T.wz("einkaufsstraße", 7) - 0.3)
# 9 Schule verboten: Jubel der Kinder in der Aula
T.jubel(T.wz("schule", 9) - 0.2, T.E[9] - T.wz("schule", 9) + 0.5)
# 10 Rechnung: Zisch; 11 Minus-Töne, Knall + Rauch
T.fx(T.wz("rechnung", 10) - 0.2, T.zisch(0.4), 0.05)
for w in ("miete", "strom", "essen"): minus(T.wz(w, 11))
T.fx(T.wz("achterbahn", 11) - 0.25, T.boom(1.5), 0.06)
# 13 pleite: Donnergrollen
T.fx(T.Z[13] + 0.2, T.boom(2.5), 0.05)
# 14 bis auf eins: Pling
pling(T.wz("eins", 14) - 0.2, 0.07)
# 17 für einen Euro: Kassen-Klicks
for k in range(3): kasse(T.wz("euro", 17) - 0.3 + k * 0.35, 0.04)
# 18 drei Schnitte: je ein Kassen-Klick
kasse(T.Z[18] + 0.1, 0.05); kasse(T.wz("einkaufsstraße", 18) - 0.25, 0.05); kasse(T.wz("rathaus", 18) - 0.45, 0.05)
# 19 ganze Stadt: Jubel + Glitzer (Konfetti)
T.jubel(T.Z[19], T.E[19] - T.Z[19] + 0.4); T.glitzer(T.Z[19], T.E[19] - T.Z[19], dichte=6, g=0.02)
# 21 Brei: Stopp-Ton
T.fx(T.wz("brei", 21) - 0.3, T.sweep(800, 200, 0.5) * env(0.5, 0.01, 0.2), 0.05)
T.mischen()
