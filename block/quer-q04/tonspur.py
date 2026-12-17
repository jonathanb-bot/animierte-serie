# Ton q04 „Strom um 22 Uhr“: Musik nach Stimmung je Zeile (fester Hintergrundsound, Issue #44), Geräusche, Stimme 12 LU darüber (unbearbeitet, Issue #41)
# Englisch: SPRACHE=en … (lang.py setzt PLAN/STIMME/MIX). Englische Stichwörter beim Freitag-Teil in W eintragen.
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"17:zieht": "pulls", "51:foto": "picture", "75:schlüssel": "key", "77:aufgeschlossen": "unlocked", "86:gezogen": "pulled", "91:zange": "cutters"}
w = lambda x, i: W.get(f"{i}:{x}", W.get(x, x)) if EN else x
T = Ton()
T.musik(stimmungen)
Z = T.Z
def sicher(f):
    try: f()
    except Exception as e: print("Geräusch übersprungen:", e)
# Hook: Strom geht aus (tiefer Abschalt-Ton), Menge
T.fx(Z[0] + 1.6, T.sweep(900, 120, 0.9), 0.04); T.fx(Z[0] + 2.4, T.boom(0.5), 0.04)
T.jubel(Z[3] + 0.3, 2.4)
# Montag: Uhr schlägt zehn, Abschalt-Welle, Haus leuchtet
for i in range(3): T.fx(Z[9] + 0.6 + i * 0.6, T.glocke(52, 1.6), 0.06)
T.fx(Z[10] + 0.1, T.sweep(1200, 100, 1.4), 0.04); T.fx(Z[10] + 1.2, T.klick(0.4), 0.05); T.fx(Z[10] + 2.0, T.klick(0.4), 0.05)
T.glitzer(Z[12] + 0.2, 1.4)
T.fx(Z[13] + 0.6, T.brumm(2.4, 50), 0.04)
# Kraftwerk: Hebel
T.fx(Z[16] + 0.4, T.brumm(3.0, 60), 0.05)
sicher(lambda: T.fx(T.wz(w("zieht", 17), 17) + 0.2, T.boom(0.6), 0.08))
T.fx(Z[17] + 1.4, T.sweep(1000, 100, 1.0), 0.04)
# Opa: Uhr tickt, Keller-Surren, Atmen
T.uhr(Z[20], 2.6)
T.fx(Z[22] + 0.6, T.brumm(4.0, 90), 0.05)
T.fx(Z[25] + 1.0, T.brumm(3.6, 85), 0.06); T.fx(Z[26] + 0.2, T.rausch(1.0, 200, 700), 0.03); T.fx(Z[26] + 1.4, T.rausch(1.0, 200, 700), 0.03)
T.schritte(Z[27], 1.8)
# Dienstag: Klingel, Leute kommen
T.fx(Z[29] + 2.0, T.glocke(76, 0.5), 0.05); T.fx(Z[29] + 2.35, T.glocke(72, 0.7), 0.05)
T.fx(Z[30] + 0.8, T.piep(600, 0.2), 0.03)
T.schritte(Z[32] + 0.3, 3.0)
T.fx(Z[34] + 0.4, T.brumm(2.0, 45), 0.04)
T.fx(Z[35] + 0.2, T.zisch(1.0), 0.03)
# Mittwoch: Menge, Kino, Party
T.jubel(Z[39] + 0.4, 2.0); T.jubel(Z[44] + 0.1, 3.0); T.jubel(Z[45] + 0.2, 2.2)
T.fx(Z[46] + 0.4, T.brumm(3.0, 90), 0.05)
# Donnerstag: Foto-Klick, viral, Hubschrauber, Limousine
sicher(lambda: T.fx(T.wz(w("foto", 51), 51), T.klick(0.8), 0.15))
T.glitzer(Z[53] + 0.2, 1.2)
for i in range(6): T.fx(Z[54] + 0.6 + i * 0.4, T.piep(2400 + i * 150, 0.06), 0.025)
T.fx(Z[55] + 0.2, T.brumm(4.0, 28), 0.08)
for i in range(4): T.fx(Z[56] + 0.4 + i * 0.5, T.piep(1500, 0.18), 0.03)
T.fx(Z[58] + 0.3, T.brumm(3.0, 40), 0.06)
# Freitag: Menge, Wagen fährt ab, Treppe, Schlüssel, Tür
T.jubel(Z[69] + 0.2, 2.6); T.jubel(Z[70] + 0.2, 2.0)
T.fx(Z[71] + 2.6, T.brumm(2.4, 45), 0.05)
T.uhr(Z[73], 2.4)
sicher(lambda: T.fx(T.wz(w("schlüssel", 75), 75), T.klick(0.5), 0.05))
sicher(lambda: T.fx(T.wz(w("aufgeschlossen", 77), 77), T.klick(0.6), 0.1)); T.fx(Z[77] + 2.0, T.rausch(1.2, 150, 500), 0.03)
# Keller: Striche, Rückblick (Baby weint leise nicht – nur Glitzern beim Licht)
T.glitzer(Z[84] + 1.6, 1.4)
for i in range(3): T.fx(Z[86] + 0.5 + i * 0.6, T.glocke(52, 1.6), 0.06)
sicher(lambda: T.fx(T.wz(w("gezogen", 86), 86), T.boom(0.6), 0.08))
T.fx(Z[87] + 0.2, T.sweep(1200, 100, 1.4), 0.04)
T.fx(Z[88] + 0.2, T.brumm(5.0, 70), 0.06); T.fx(Z[89] + 0.2, T.sweep(200, 1200, 1.2), 0.04); T.glitzer(Z[89] + 2.0, 1.6)
T.jubel(Z[90] + 0.1, 2.6)
sicher(lambda: T.fx(T.wz(w("zange", 91), 91) + 0.3, T.zisch(0.4), 0.1))
T.fx(Z[93] + 0.1, T.boom(0.4), 0.04)
T.schritte(Z[94] + 0.2, 2.6)
T.fx(Z[95] + 0.2, T.brumm(4.0, 60), 0.05)
T.fx(Z[101] + 1.6, T.sweep(800, 80, 1.2), 0.04)
# Klingeln (Fahrradklingeln)
for i in range(10): T.fx(Z[103] + 1.4 + i * 0.22, T.glocke(88 + (i % 3) * 2, 0.35), 0.035)
for i in range(6): T.fx(Z[104] + 0.05 + i * 0.18, T.glocke(90 + (i % 2) * 3, 0.3), 0.04)
# 22:15: Treten, Strom zurück, Jubel
T.jubel(Z[107] + 0.4, 2.4)
T.fx(Z[110] + 0.4, T.brumm(5.0, 55), 0.06)
T.fx(Z[111] + 0.2, T.sweep(150, 1400, 1.4), 0.04); T.glitzer(Z[112] + 0.2, 2.0, dichte=12)
T.jubel(Z[113] + 0.2, 3.0); T.jubel(Z[114] + 0.2, 2.0)
# Seitdem
T.jubel(Z[116] + 0.3, 1.6); T.fx(Z[117] + 0.2, T.sweep(1000, 100, 0.8), 0.03); T.glitzer(Z[117] + 2.6, 1.4)
T.glitzer(Z[120] + 1.2, 2.0)
T.glitzer(Z[126] + 0.4, 1.8)
T.mischen()
