# Ton „Nein“: fester Hintergrundsound (Issue #44/#48), Stimme unbearbeitet (Issue #41).
# Geräusche: Kassen-Klingeln bei jedem Nein (+10), fallender Ton + Rascheln beim Ja (−50), Geldregen-Funkeln, Donner beim „Problem“,
# Gemurmel der Menge, Bauchknurren, Nachrichten-Jingle, „Pling“ bei der Idee, leise Klicks beim Nicken, Minus-Ton bei −100, Schnarchen.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os, json; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import numpy as np
from tonbib import Ton, env, SR
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"nein": "no", "ja": "yes", "million": "million", "problem": "problem", "zweitausend": "thousand", "hunger": "hungry", "brot": "bread",
     "bauch": "stomach", "idee": "idea", "nicke": "nod", "null": "zero", "hand": "hand", "stunde": "hour", "morgen": "morning", "nicken": "nod", "nickt": "nods", "fernsehen": "TV"}
T = Ton()
_wz = T.wz; T.wz = lambda wort, zeile, *a, **k: _wz(W.get(wort, wort) if EN else wort, zeile, *a, **k)
T.musik(stimmungen[:len(T.Z)])
def alle(wort, zeile):
    w = W.get(wort, wort) if EN else wort
    return [x[0] for x in T.p["zeilen"][zeile]["woerter"] if x[2].strip(".,!?:„“\"").lower() == w]

def kasse(t, g=0.06):        # Ka-ching: Klick + zwei helle Glocken
    T.fx(t, T.klick(0.8), g * 0.6); T.fx(t + 0.02, T.glocke(100, 0.6), g); T.fx(t + 0.1, T.glocke(105, 0.9), g * 0.8)
def minus(t, g=0.06):        # Geld weg: fallender Ton
    T.fx(t, T.sweep(700, 220, 0.45) * env(0.45, 0.01, 0.2), g)
def rascheln(t, d, g=0.03): T.fx(t, T.rausch(d, 1500, 7000) * env(d, 0.05, 0.3), g)
def pling(t, g=0.07): T.fx(t, T.glocke(96, 1.0), g); T.fx(t + 0.09, T.glocke(103, 0.9), g * 0.7)
def jingle(t, g=0.05):       # Nachrichten-Jingle: drei Töne aufwärts
    for i, fr in enumerate((660, 880, 1320)): T.fx(t + i * 0.14, T.piep(fr, 0.12), g)
def schnarch(t0, d, g=0.04):
    n = int(d * SR); tt = np.arange(n) / SR; y = T.rausch(d, 90, 700) * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 0.9 - np.pi / 2)) ** 2
    T.fx(t0, y * env(d, 0.2, 0.3), g)

# 0 Nein → +10; 1 Ja → −50, Scheine fliegen davon; 2 Million: Kasse + Funkeln
kasse(T.wz("nein", 0)); minus(T.wz("ja", 1) + 0.1); rascheln(T.wz("ja", 1) + 0.1, 1.2)
kasse(T.Z[2] + 0.2, 0.05); kasse(T.wz("million", 2), 0.07); T.glitzer(T.Z[2] + 0.2, T.E[2] - T.Z[2], dichte=6, g=0.02); rascheln(T.Z[2] + 0.1, T.E[2] - T.Z[2], 0.02)
# 5 „Nein! Zehn Euro“ → Kasse; 7 Opa: Kasse bei jedem Nein; 8 Geldregen
kasse(T.wz("nein", 5))
for t in alle("nein", 7): kasse(t + 0.05, 0.045)
rascheln(T.Z[8], T.E[8] - T.Z[8] + 0.3, 0.025); T.glitzer(T.Z[8], T.E[8] - T.Z[8], dichte=5, g=0.018)
# 9 Donner beim Problem; 12/13 Gemurmel der Menge; 11 Papa: Kasse; 13 Bauch knurrt leise
T.fx(T.wz("problem", 9) - 0.2, T.boom(2.4), 0.1)
kasse(T.wz("nein", 11)); T.jubel(T.Z[12], T.E[12] - T.Z[12] + 0.2); T.fx(T.wz("hunger", 13), T.knurren(0.9), 0.06)
# 15 Eilmeldung: Jingle; 16 Bauch knurrt laut; 17 Idee: Pling
jingle(T.Z[15] + 0.05); T.fx(T.wz("bauch", 16) - 0.1, T.knurren(1.3), 0.11); pling(T.wz("idee", 17))
# 19 Nicken: zwei leise Klicks; 20 Pling bei „null“, Kasse bleibt still; 21 Jubel; 22 Jingle; 23 Minus bei „Nicken“
tn = T.wz("nicke", 19)
for i in range(2): T.fx(tn - 0.15 + i * 0.42 + 0.2, T.klick(0.6), 0.03)
pling(T.wz("null", 20)); T.jubel(T.Z[21], T.E[21] - T.Z[21] + 0.3); jingle(T.Z[22] + 0.05); minus(T.wz("nicken", 23) + 0.3, 0.07)
# 24 Opa nickt ein: jedes Nicken −100 (Minus-Ton im Takt 0,9 s), Schnarchen bis zum Ende
t0 = T.wz("nickt", 24) - 0.1; t = t0
while t < T.DAUER - 0.3: minus(t, 0.035); t += 0.9
schnarch(t0 + 0.5, T.DAUER - t0 - 0.5, 0.035)
T.mischen()
