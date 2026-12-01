# Ton „Handy-Zentimeter“: fester Hintergrundsound (Issue #44/#48), Stimme unbearbeitet (Issue #41).
# Geräusche: Schrumpf-Ton (fallender Sweep) bei jedem Schrumpfen, Handy-Klicks, Donner beim „schlimm“, Gemurmel der Menge,
# Nachrichten-Jingle, Bus-Brummen, Jubel beim Bürgermeister, Geschenk-Pling, Uhr-Ticken im Zeitraffer, Funkeln am Schluss.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import numpy as np
from tonbib import Ton, env, SR
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"zehn": "ten", "minecraft": "minecraft", "küchentisch": "table", "opa": "grandpa", "zack": "boom", "hund": "dog", "schlimm": "bad",
     "hydrant": "hydrant", "stufe": "step", "rednerpult": "podium", "milliarden": "billion", "nie": "never", "bürgermeister": "mayor", "später": "later", "groß": "size"}
T = Ton()
_wz = T.wz; T.wz = lambda wort, zeile, *a, **k: _wz(W.get(wort, wort) if EN else wort, zeile, *a, **k)
T.musik(stimmungen[:len(T.Z)])

def schrumpf(t, g=0.06, d=0.45):   # Schrumpf-Ton: fallender Sweep
    T.fx(t, T.sweep(900, 260, d) * env(d, 0.01, 0.2), g)
def pling(t, g=0.07): T.fx(t, T.glocke(96, 1.0), g); T.fx(t + 0.09, T.glocke(103, 0.9), g * 0.7)
def jingle(t, g=0.05):
    for i, fr in enumerate((660, 880, 1320)): T.fx(t + i * 0.14, T.piep(fr, 0.12), g)
def tipp(t0, d, g=0.02, abst=0.35):   # Handy-Tippen
    t = t0
    while t < t0 + d: T.fx(t, T.klick(0.5), g); t += abst

# 0 Regel: Schrumpf bei „zehn“; 1 Minecraft-Tippen, Schrumpf bei „Minecraft“; 2 Staunen
tipp(T.Z[0] + 0.2, T.E[0] - T.Z[0] - 0.3); schrumpf(T.wz("zehn", 0)); tipp(T.Z[1], T.E[1] - T.Z[1]); schrumpf(T.wz("minecraft", 1), 0.07, 0.7)
# 3 Opa – Geheimnis: Pling
pling(T.wz("opa", 3), 0.05)
# 4/5 Mama tippt, „Zack“ schrumpft sie
tipp(T.Z[4], T.E[4] - T.Z[4]); schrumpf(T.wz("zack", 5), 0.08)
# 6 Papa schrumpft im Zeitraffer: drei kleine Schrumpf-Töne, Jubel aus dem Handy (Fußball) leise
for i in range(3): schrumpf(T.Z[6] + 0.3 + i * (T.E[6] - T.Z[6]) / 3, 0.04, 0.35)

# 8 Hund: Pling beim Hund
pling(T.wz("hund", 8), 0.05)
# 9 Donner; 10 Gemurmel + Schrumpf; 11 Pling beim Hydranten
T.fx(T.wz("schlimm", 9) - 0.3, T.boom(2.4), 0.1); T.jubel(T.Z[10], T.E[10] - T.Z[10] + 0.2); schrumpf(T.Z[10] + 0.4, 0.06, 1.4); pling(T.wz("hydrant", 11), 0.05)
# 12 Bus brummt; 14 Nachrichten-Jingle
T.fx(T.Z[12] - 0.1, T.brumm(T.E[12] - T.Z[12] + 0.3), 0.05); jingle(T.Z[14] + 0.05)
# 15–16 schwere Schritte (Opa), Pling bei „nie“; 18 Jubel Bürgermeister
T.schritte(T.Z[15], T.E[15] - T.Z[15]); pling(T.wz("nie", 16), 0.06); T.jubel(T.Z[18], T.E[18] - T.Z[18] + 0.4)
# 19–20 Geschenk: Glitzer + Pling; 22 Uhr tickt + Schrumpf; 23 Funkeln
T.glitzer(T.Z[19], T.E[19] - T.Z[19], dichte=4, g=0.015); pling(T.Z[20] + 0.05, 0.07)
T.uhr(T.Z[22], T.E[22] - T.Z[22] + 0.3); schrumpf(T.Z[22] + 0.2, 0.06, 1.2); T.glitzer(T.wz("groß", 23), T.DAUER - T.wz("groß", 23), dichte=4, g=0.015)
T.mischen()
