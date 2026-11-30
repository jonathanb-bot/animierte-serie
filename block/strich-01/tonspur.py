# Ton strich-01: fester Hintergrundsound (Issue #44), Geräusche, Mischung mit Stimme 12 LU darüber (Stimme unverändert, #41)
import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import numpy as np
from tonbib import Ton, env
from zeilen import stimmungen
T = Ton(); T.musik(stimmungen)
def pling(t, g=0.12): T.fx(t, T.glocke(96, 1.2), g); T.fx(t + 0.04, T.glocke(103, 1.0), g * 0.8); T.fx(t, T.sweep(600, 2400, 0.25) * env(0.25, 0.01, 0.2), g * 0.5)
kasse = lambda t, g=0.08: (T.fx(t, T.glocke(96, 0.9), g), T.fx(t + 0.07, T.glocke(100, 0.7), g * 0.7), T.fx(t, T.klick(0.8), 1))
alle_pling = [w[0] for z in T.p["zeilen"] for w in z["woerter"] if w[2].strip(".,!?").lower() == "pling"]
for t in alle_pling: pling(t)
# Maschine summt leise, solange sie an ist (bis Opa den Stecker zieht)
aus = T.wz("stecker", 13) + 0.2
T.fx(0.0, T.brumm(aus, 60) * env(aus, 0.3, 0.3), 0.025)
for w in ("zehn", "zwanzig", "vierzig"): kasse(T.wz(w, 2))
T.fx(T.wz("keks", 1), T.klick(0.6), 0.6)
# Schritte beim Hereinkommen
T.schritte(T.Z[3], 1.6, 0.34, 0.07); T.schritte(T.Z[7], 1.6, 0.3, 0.07); T.schritte(T.Z[11], 2.4, 0.5, 0.06)
# Strahl: Zischen vor dem Pling
T.fx(T.Z[5] + 0.6, T.zisch(T.wz("pling", 5) - T.Z[5] - 0.5), 0.08)
T.fx(T.wz("knopf", 9), T.klick(1.0), 1)
# Stecker gezogen: Klick + absteigender Ton
T.fx(aus, T.klick(1.0), 1); T.fx(aus, T.sweep(500, 60, 0.9), 0.12)
T.mischen()
