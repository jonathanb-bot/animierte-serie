# Ton „Der kommt nie wieder“: geschichte.wav automatisch (THEMA), Stimme unbearbeitet (#41). Englisch über lang.py --ton (SPRACHE=en)
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"schuld": "a", "gesperrt": "blocked", "essen": "food", "riechen": "smell", "ich": "i'll", "keins": "none", "links": "left", "drei": "three", "aber": "but", "nur": "just", "wartest": "wait", "samstag": "saturday", "schokolade": "chocolate", "vor": "at", "nie": "never"}
T = Ton()
def w(wort, z, frac=0.4):
    try: return T.wz(W.get(wort, wort) if EN else wort, z)
    except StopIteration: return T.Z[z] + frac * (T.E[z] - T.Z[z])
T.musik(stimmungen[:len(T.Z)])
def gack(t, n=3, g=0.035):   # Gackern: kurze, schnelle Töne nach oben
    for k in range(n): T.fx(t + k * 0.13, T.sweep(620 + 40 * (k % 2), 980 + (320 if k == n - 1 else 0), 0.08), g)
def ding(t, g=0.07): T.fx(t, T.glocke(86, 1.4), g); T.fx(t + 0.28, T.glocke(82, 1.6), g)
def motor(t, d, g=0.045): T.fx(t, T.brumm(d, 62), g); T.fx(t, T.rausch(d, 90, 500), g * 0.5)
def sieg(t, g=0.04):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.12, T.glocke(m, 1.2), g)
gack(T.Z[0] + 0.1); gack(T.Z[0] + 1.7, 4, 0.03); motor(w("schuld", 0, 0.76) - 0.1, 1.2, 0.03)
T.voegel(T.Z[1], T.E[1] - T.Z[1]); tg = w("gesperrt", 2, 0.45)
for k in range(3): T.fx(tg - 0.75 + k * 0.32, T.klick(1.0), 0.06); T.fx(tg - 0.75 + k * 0.32, T.boom(0.6), 0.045)
motor(w("essen", 2, 0.6), T.E[2] - w("essen", 2, 0.6)); T.fx(w("riechen", 3, 0.86) - 0.3, T.rausch(0.5, 900, 3500), 0.018)
T.fx(w("ich", 4, 0.68), T.sweep(300, 620, 0.35), 0.022); T.fx(w("ich", 4, 0.68) + 0.4, T.sweep(620, 300, 0.35), 0.022)
motor(T.Z[6], T.E[6] - T.Z[6] + 0.2, 0.05); motor(T.Z[7], T.E[7] - T.Z[7], 0.055); td = w("drei", 7, 0.5); T.glitzer(td - 0.2, 1.8, dichte=8, g=0.018); sieg(td - 0.1, 0.03)
T.schritte(T.Z[8], w("aber", 8, 0.42) - T.Z[8], abst=0.19, g=0.06)
for k in range(9): T.fx(T.Z[9] + 0.15 + k * 0.16, T.rausch(0.09, 1800, 5200), 0.022)
motor(T.Z[10], w("nur", 10, 0.68) - T.Z[10], 0.045); gack(w("nur", 10, 0.68) + 0.4, 2, 0.02)
gack(T.E[11] - 0.3, 6, 0.045); T.fx(T.E[11] - 0.3, T.boom(1.4), 0.05); gack(T.Z[12] + 2.0, 2, 0.02)
gack(T.Z[13] + 0.1, 4, 0.04); T.schritte(T.Z[13] + 0.2, 1.2, abst=0.16, g=0.03); tw = w("wartest", 13, 0.42); T.uhr(tw, T.E[13] - tw + 0.4, 0.06)
ding(T.Z[14] + 0.05); T.fx(w("schokolade", 15, 0.5) - 0.15, T.rausch(0.3, 1200, 5000), 0.03); sieg(w("schokolade", 15, 0.5), 0.05); gack(T.E[15] - 0.4, 3, 0.03)
ding(T.Z[16] + 0.7); T.voegel(T.Z[17], T.DAUER - T.Z[17]); sieg(w("nie", 17, 0.8) + 0.2, 0.045); gack(T.E[17] + 0.35, 3, 0.035)
T.mischen()
