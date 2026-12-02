# Ton „Mitternacht“: fester Hintergrundsound (Issue #44/#48), Stimme unbearbeitet (Issue #41).
# Geräusche: Wecker-Ticken + Piep um Mitternacht, Zauber-Pling bei jedem „Zack“ (Geld, Pool, Auto, Torte, Hund), Geld-Glitzer,
# Gemurmel/Jubel der Menge, Nachrichten-Jingle, Raketenstart (Rauschen + Boom), Uhr-Ticken bis 00:59, Stopp-Ton, leises Funkeln am Schluss.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import numpy as np
from tonbib import Ton, env, SR
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"mitternacht": "midnight", "zack": "boom", "pool": "pool", "torte": "cake", "hund": "dog", "los": "off", "uhr": "o'clock",
     "stehen": "stops", "opa": "grandpa", "murmelt": "mumbles"}
T = Ton()
_wz = T.wz; T.wz = lambda wort, zeile, *a, **k: _wz(W.get(wort, wort) if EN else wort, zeile, *a, **k)
T.musik(stimmungen[:len(T.Z)])

def pling(t, g=0.07): T.fx(t, T.glocke(96, 1.0), g); T.fx(t + 0.09, T.glocke(103, 0.9), g * 0.7)
def zauber(t, g=0.06): T.fx(t, T.sweep(300, 1400, 0.35) * env(0.35, 0.02, 0.15), g * 0.6); pling(t + 0.2, g)
def jingle(t, g=0.05):
    for i, fr in enumerate((660, 880, 1320)): T.fx(t + i * 0.14, T.piep(fr, 0.12), g)

# 0 Hook: Jubel der Menge leise; 1 Opa – Geheimnis-Pling
T.jubel(T.Z[0], T.E[0] - T.Z[0], ); pling(T.wz("opa", 1), 0.05)
# 2 Countdown: Ticken, Piep bei Mitternacht
T.uhr(T.Z[2], T.wz("mitternacht", 2) - T.Z[2]); T.fx(T.wz("mitternacht", 2), T.piep(1200, 0.25), 0.06)
# 4 Geld: Zauber + Glitzer; 5 Pool; 7 Auto
zauber(T.wz("zack", 4), 0.08); T.glitzer(T.wz("zack", 4), T.E[4] - T.wz("zack", 4) + 0.3, dichte=5, g=0.02)
zauber(T.wz("zack", 5)); zauber(T.wz("zack", 7))
# 8 ganze Stadt ruft: Jubel; 9 Torte, 10 Hund: Zauber
T.jubel(T.Z[8], T.E[8] - T.Z[8] + 0.3); zauber(T.wz("torte", 9)); zauber(T.wz("hund", 10), 0.07)
# 12 Rakete: Rauschen ab dem Start, Boom beim Abheben
tl = T.wz("los", 12); T.fx(tl - 0.4, T.rausch(T.E[12] - tl + 1.0), 0.06); T.fx(tl - 0.1, T.boom(2.0), 0.08)
# 13 Nachrichten-Jingle; 15 Uhr tickt; 18 Stopp
jingle(T.Z[13] + 0.05); T.uhr(T.Z[15], T.E[15] - T.Z[15] + 0.2)
T.fx(T.wz("stehen", 18), T.sweep(800, 200, 0.5) * env(0.5, 0.01, 0.2), 0.05); T.glitzer(T.Z[19], T.E[19] - T.Z[19], dichte=4, g=0.015)
# 23 Zack ins Bett: Zauber, dann leises Funkeln
zauber(T.wz("zack", 23), 0.06); T.glitzer(T.wz("zack", 23) + 0.4, T.DAUER - T.wz("zack", 23), dichte=3, g=0.01)
T.mischen()
