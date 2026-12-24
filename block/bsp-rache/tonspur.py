# Ton zum Nachbau „Rache“ (erste Minute von YouTube BQgftxQ0l5U, 24.12.): Stimme unbearbeitet (#41, Charon nach ART "ernst").
# Musik wie im Original: bedrohlich-episch bis zum Match-Cut (geschichte.wav: Trommeln/Streicher), ab der Rückblende melancholisch-düster
# (ernst.wav), weich übergeblendet. Geräusche auf jeder Tat: Grillen + Krabbeln der Leucht-Skorpione, Bruch durchs Dickicht, Stampfen,
# Scherenschläge, Rutschen, Bein-Einschlag, Stachel-Hieb + Fang, Tropfen; Regen, Donner zu jedem Blitz, Glas, Sturz, Wasser, Blasen.
#   python3 tonspur.py  → ton.m4a (Abstand Stimme–Hintergrund 10 LU, −15 LUFS über ../lautheit.py)
import sys, os, subprocess; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import numpy as np, soundfile as sf
from tonbib import Ton, SR, BETTEN, env
T = Ton("plan_final.json")
Z, E = T.Z, T.E
rng = np.random.default_rng(11)

# =================== Musik: zwei Betten, Übergang am Match-Cut ===================
T.bett(BETTEN["geschichte"]); a_st, a_m = T.bett_st.copy(), T.m.copy()
del T.bett_st; T.m[:] = 0
T.bett(BETTEN["ernst"]); b_st, b_m = T.bett_st.copy(), T.m.copy()
t = np.arange(T.n) / SR
def rampe(t0, t1): return np.clip((t - t0) / (t1 - t0), 0, 1) ** 2 * (3 - 2 * np.clip((t - t0) / (t1 - t0), 0, 1))
ueber = rampe(Z[5] - 0.5, Z[5] + 0.6)                          # 0 = episch, 1 = düster
laut = 0.62 + 0.38 * rampe(Z[4] - 0.6, Z[4] + 0.2)             # Spannung baut sich bis „Das hier ist es.“ auf
laut = laut * (1 - 0.15 * ueber)                               # Rückblende etwas leiser
laut = laut * (1 - 0.65 * rampe(Z[12] - 1.6, Z[12] - 1.35) * (1 - rampe(Z[12] - 0.15, Z[12] + 0.5)))   # Schwarzblende: Musik fast weg
T.bett_st = (a_st * (1 - ueber)[:, None] + b_st * ueber[:, None]) * laut[:, None]
T.m = (a_m * (1 - ueber) + b_m * ueber) * laut

# =================== Geräusch-Bausteine ===================
def tiefpass(x, hi):
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); X[fr > hi] = 0; return np.fft.irfft(X, len(x))
def zirpen(t0, t1, g=0.008):   # Grillen im nächtlichen Dschungel
    tt = t0
    while tt < t1:
        for k in range(3): T.fx(tt + k * 0.045, T.piep(4300 + 200 * rng.random(), 0.03), g)
        tt += 0.55 + 0.4 * rng.random()
def krabbeln(t0, t1, dichte=14, g=0.02):   # viele kleine Metallbeine
    tt = t0
    while tt < t1: T.fx(tt, T.klick(1.6 + rng.random()), g * (0.5 + rng.random())); tt += rng.random() / dichte
    T.fx(t0, T.rausch(t1 - t0, 3000, 9000) * env(t1 - t0, 0.3, 0.3), g * 0.35)
def stampf(t0, g=0.07): T.fx(t0, T.boom(0.5), g); T.fx(t0, T.klick(0.9), g * 0.6)
def servo(t0, d=0.35, f0=320, f1=880, g=0.018): T.fx(t0, T.sweep(f0, f1, d), g); T.fx(t0, T.rausch(d, 1500, 5000) * env(d, 0.02, 0.2), g * 0.4)
def schnapp(t0, g=0.05): T.fx(t0, T.klick(2.2), g); T.fx(t0 + 0.005, T.glocke(103, 0.25), g * 0.35)   # Schere schnappt (Metall)
def einschlag(t0, g=0.1): T.fx(t0, T.boom(0.9), g); T.fx(t0, T.klick(1.5), g * 0.8); T.fx(t0 + 0.02, T.rausch(0.6, 200, 2500) * env(0.6, 0.005, 0.5), g * 0.5)
def wusch(t0, d=0.35, g=0.04, lo=300, hi=2500): T.fx(t0, T.rausch(d, lo, hi) * env(d, d * 0.6, d * 0.4), g)
def donner(t0, g=0.08): T.fx(t0, T.boom(2.8), g); T.fx(t0 + 0.05, T.rausch(2.2, 40, 500) * np.exp(-np.arange(int(2.2 * SR)) / SR * 1.6), g * 0.9)
def regen(t0, t1, g=0.022): d = t1 - t0; T.fx(t0, T.rausch(d, 900, 7000) * env(d, 0.4, 0.6), g); T.fx(t0, T.rausch(d, 150, 900) * env(d, 0.4, 0.6), g * 0.5)
def wellen(t0, t1, g=0.03): d = t1 - t0; tt = np.arange(int(d * SR)) / SR; T.fx(t0, T.rausch(d, 80, 700) * (0.55 + 0.45 * np.sin(2 * np.pi * tt / 3.1)) * env(d, 0.4, 0.5), g)
def tropf(t0, g=0.02): T.fx(t0, T.glocke(int(rng.integers(98, 106)), 0.35), g)
def blubb(t0, g=0.02): T.fx(t0, T.sweep(280 + 120 * rng.random(), 900, 0.09), g)

# =================== A: Dschungel, Leucht-Skorpione (0 – 11,2 s) ===================
zirpen(0.0, 12.4); krabbeln(0.0, 4.0, 10, 0.012)
krabbeln(3.98, 8.89, 9, 0.022)                  # das eine klettert hoch (nah)
krabbeln(8.89, 11.2, 22, 0.022)                 # Kopf voller Skorpione
for tt in (2.1, 5.2, 7.6, 10.1): T.fx(tt, T.zisch(0.35), 0.008)   # leises Zischen
# =================== B: Riesen-Skorpion (11,2 – 20,5 s) ===================
T.fx(11.25, T.brumm(1.3, 36), 0.035)            # etwas Großes kommt (tiefes Grollen)
tB = 12.35; einschlag(tB + 0.25, 0.09); wusch(tB + 0.15, 1.1, 0.05, 200, 3500)   # Bruch durchs Dickicht, Blätter
for k in range(5): T.fx(tB + 0.2 + k * 0.17, T.klick(1.2), 0.05)   # Äste knacken
for k in range(4): stampf(tB + 0.3 + k * 0.24, 0.06)
servo(tB + 0.9, 0.5, 260, 760, 0.02); T.fx(tB + 1.0, T.sweep(1700, 650, 0.45), 0.012)   # Kreischen der Mechanik
tA = 13.7; servo(tA + 0.05, 0.2, 400, 1200, 0.02); einschlag(tA + 0.32, 0.11)   # Schere kracht in den Boden
for k in range(14): stampf(14.8 + k * 0.19, 0.045 + 0.01 * (k % 2))           # Jagd: schweres Stampfen
for k in range(6): schnapp(14.95 + k * 0.45)
T.schritte(14.8, 2.7, 0.15, 0.03)                                               # meine schnellen Schritte
tR = 17.5; einschlag(tR + 0.35, 0.09); einschlag(tR + 0.4, 0.07)                # Scheren schlagen links und rechts ein
wusch(tR, 1.8, 0.04, 300, 2200)                                                 # ich rutsche über den Boden
T.fx(18.4, T.brumm(0.9, 58), 0.02); servo(18.5, 0.6, 500, 300, 0.012)          # unter dem Bauch: Summen der Maschine
tL = 19.3; servo(tL + 0.05, 0.35, 300, 900, 0.018); einschlag(tL + 0.58, 0.13)  # Bein rammt neben meinen Kopf
# =================== C: Küste, der Stachel (20,5 – 26,1 s) ===================
wellen(20.5, 26.3, 0.03); T.fx(20.5, T.rausch(5.6, 300, 1800) * env(5.6, 0.5, 0.6), 0.008)   # Wind
T.fx(20.6, T.brumm(1.0, 44), 0.015)
tS = 21.5; wusch(tS + 0.2, 0.4, 0.06, 400, 4000); T.fx(tS + 0.25, T.sweep(300, 1400, 0.33), 0.02)   # Stachel zischt herab
tF = tS + 0.58; T.fx(tF, T.boom(0.6), 0.09); T.fx(tF, T.klick(2.0), 0.09); T.fx(tF + 0.01, T.glocke(91, 1.2), 0.03)   # Fang: dumpfer Schlag, Metall klingt nach
wusch(22.45, 0.9, 0.03, 150, 1200)                                              # Staub wirbelt auf
for k in range(6): tropf(22.4 + k * 0.08 + 0.05 * rng.random(), 0.012)
T.fx(23.6, T.sweep(210, 150, 1.0), 0.01)                                        # Metall knarzt unter dem Griff
for k in range(5): tropf(24.7 + k * 0.07, 0.014)
for k in range(4): tropf(25.4 + k * 0.08, 0.011)
T.fx(25.5, T.klick(0.7), 0.03)                                                  # Griff wird fester
# =================== D: Rückblende auf dem Schiff (26,1 – 43,2 s) ===================
regen(Z[5] - 0.1, Z[11] + 0.1, 0.02); wellen(Z[5], Z[11], 0.015)
for tt in (Z[5] + 0.8, Z[8] + 1.2, Z[9] + 2.4): donner(tt + 0.25, 0.05)
for tt in (27.0, 31.0, 36.0, 40.5): T.fx(tt, T.sweep(130, 95, 1.1), 0.008)       # Holz knarrt
T.fx(Z[5] + 2.0, T.glocke(100, 0.4), 0.012)                                     # Hand am Glas
for k in range(2): T.fx(Z[7] + 0.25 + k * 0.3, T.rausch(0.25, 300, 1400) * env(0.25, 0.05, 0.15), 0.01)   # Schluck
wusch(Z[7] + 1.65, 0.5, 0.02, 600, 3000)                                        # Glas kippt
T.fx(Z[8] + 0.35, T.glocke(101, 0.35), 0.03); T.fx(Z[8] + 0.36, T.klick(0.8), 0.02)   # er fängt das Glas
T.fx(Z[8] + 0.45, T.boom(0.45), 0.06); T.fx(Z[8] + 0.45, T.rausch(0.3, 100, 900) * env(0.3, 0.005, 0.25), 0.04)   # ich schlage auf dem Deck auf
tA2 = Z[10] + 1.15
for k, n in enumerate([100, 103, 98]): T.fx(tA2 + k * 0.025, T.glocke(n, 0.6), 0.03)   # Anstoßen
# =================== E: Über Bord (43,2 – 50 s) ===================
regen(Z[11], Z[12] - 1.45, 0.03); T.fx(Z[11], T.rausch(3.5, 200, 1400) * env(3.5, 0.3, 0.6), 0.02)   # Sturm
for tt in (Z[11] + 0.35, Z[11] + 1.5): donner(tt + 0.2, 0.07)
wusch(Z[11] + 0.55, 0.6, 0.04, 300, 2000)                                       # Wurf
T.fx(Z[11] + 1.9, T.sweep(1100, 350, 1.0), 0.012); wusch(Z[11] + 1.9, 1.0, 0.03, 400, 2500)   # Fall
tW = Z[11] + 2.9; T.fx(tW, T.rausch(1.0, 100, 6000) * env(1.0, 0.005, 0.8), 0.08); T.fx(tW, T.boom(0.7), 0.06)   # Aufschlag im Wasser
tU = Z[11] + 3.3; d = Z[12] - 1.4 - tU; T.fx(tU, tiefpass(T.rausch(d, 30, 400), 300) * env(d, 0.05, 0.4), 0.05)   # unter Wasser, dumpf
for k in range(14): blubb(tU + 0.1 + k * 0.14 + 0.05 * rng.random(), 0.012)
T.fx(tU + 0.8, tiefpass(T.boom(1.6), 120), 0.03)                                # Donner dumpf durchs Wasser
# =================== F: Meer, Insel, Polaroids (50 – Ende) ===================
a = Z[12] - 0.1; regen(a, Z[14] - 0.1, 0.028); wellen(a, Z[13] - 0.6, 0.04)
for tt in (a + 1.6, a + 2.0): donner(tt + 0.15, 0.07)
b = Z[13] - 0.6; wellen(b, Z[14] - 0.1, 0.03)
for tt in (b + 0.5, b + 2.3, b + 2.6): donner(tt + 0.1, 0.06)
for k in range(3): T.fx(b + 0.4 + k * 1.43, T.rausch(0.6, 60, 300) * env(0.6, 0.1, 0.3), 0.03)   # Stein schabt beim Heben
c = Z[14] - 0.1; T.fx(c, T.rausch(T.DAUER - c, 900, 5000) * env(T.DAUER - c, 0.6, 1.2), 0.006)   # drinnen: Regen nur leise
for i in range(4): wusch(c + i * 0.22, 0.45, 0.02, 800, 4000)                    # Fotos schweben herein

# =================== Mischen: Stimme unbearbeitet ===================
# Die Jagd (nach „Das hier ist es.“ bis zum Match-Cut) läuft ohne Worte: dort Musik und Geräusche +6,5 dB, damit sie so laut trägt wie die Sprechstellen
# (sonst ~6 dB leiser, weil der Hintergrund sonst 10 LU unter der Stimme liegt). Ausgleich über einen kleineren Gesamtabstand.
jagd = 1 + 1.11 * rampe(E[4] - 0.1, E[4] + 0.4) * (1 - rampe(Z[5] - 0.35, Z[5] + 0.05))
T.bett_st *= jagd[:, None]; T.m *= jagd; T.f *= jagd
T.mischen(abstand=float(os.environ.get("ABSTAND", 7.5)))
subprocess.run([sys.executable, "../lautheit.py", "mix.wav", "mix15.wav", "-15"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "mix15.wav", "-ar", "48000", "-c:a", "aac", "-b:a", "256k", "ton.m4a"], check=True)
for f_ in ("mix.wav", "mix15.wav"): os.remove(f_)
print("fertig: ton.m4a", round(T.DAUER, 2), "s")
