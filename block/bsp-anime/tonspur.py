# Ton zum Anime-Endkampf (bsp-anime, 24.12.): KEINE Stimme. Epische Musik (geschichte.wav: Trommeln/Streicher) mit Spannungsbogen –
# leise Ankunft, voll im Kampf, fast Stille am Boden und beim Wegstecken des Schwerts, Anschwellen vor dem Zerbersten, Ausblenden –
# und Geräusche auf jeder Aktion (Schritte, Knurren, Klinge ziehen, Einschläge, Funken, Brüllen, Aura, Klingenklang, Zerbersten, Glut).
#   python3 tonspur.py  → ton.m4a (weicher Begrenzer auf Musik/Geräusch, −15 LUFS über ../lautheit.py)
import sys, os, subprocess; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import numpy as np, soundfile as sf
from tonbib import Ton, SR, BETTEN, env
T = Ton("plan_final.json"); N = T.n; t = np.arange(N) / SR; rng = np.random.default_rng(3)
T.bett(BETTEN["geschichte"])
def rampe(a, b): u = np.clip((t - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
# Lautstärke-Verlauf der Musik
laut = 0.45 + 0.25 * rampe(3.2, 4.4) + 0.3 * rampe(9.4, 9.8)
laut *= 1 - 0.78 * rampe(17.4, 17.8) * (1 - rampe(19.1, 21.4))          # am Boden fast still
laut *= 1 - 0.85 * rampe(27.5, 28.0) * (1 - rampe(30.2, 31.15))         # Landung, Wegstecken: Stille
laut *= 1 - rampe(35.6, T.DAUER - 0.2)                                  # Ende ausblenden
T.bett_st *= laut[:, None]
def tiefpass(x, hi): X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); X[fr > hi] = 0; return np.fft.irfft(X, len(x))
def wusch(t0, d=0.4, g=0.05, lo=200, hi=3000): T.fx(t0, T.rausch(d, lo, hi) * env(d, d * 0.55, d * 0.45), g)
def einschlag(t0, g=0.12, d=1.2): T.fx(t0, T.boom(d), g); T.fx(t0, T.klick(1.6), g * 0.8); T.fx(t0 + 0.01, T.rausch(0.9, 150, 4000) * env(0.9, 0.005, 0.8), g * 0.55)
def klang(t0, g=0.06, tiefe=(55, 62), hoehe=(96, 101, 104)):   # Metall auf Metall
    T.fx(t0, T.klick(2.2), g); [T.fx(t0 + 0.003 * i, T.glocke(m, 2.2), g * 0.5) for i, m in enumerate(tiefe)]; [T.fx(t0 + 0.002 * i, T.glocke(m, 1.4), g * 0.35) for i, m in enumerate(hoehe)]
def knistern(t0, t1, dichte=6, g=0.006):
    x = t0
    while x < t1: T.fx(x, T.klick(1.0 + rng.random()), g * (0.4 + rng.random())); x += rng.random() / dichte
# durchgehend: Wind, Glut knistert
T.fx(0, T.rausch(T.DAUER, 60, 700) * (0.7 + 0.3 * np.sin(2 * np.pi * np.arange(int(T.DAUER * SR)) / SR / 5.3)) * env(T.DAUER, 1.0, 1.5), 0.012)
knistern(0.0, T.DAUER - 0.5)
# 1) Ankunft: Schritte
T.schritte(0.3, 3.0, 0.42, 0.025)
# 2) Kopf hebt sich: Knurren, Dampf, Augen glühen auf
T.fx(3.55, T.knurren(1.6, 1.0), 0.05); T.fx(3.9, T.zisch(0.9), 0.015); T.fx(4.25, T.sweep(55, 110, 0.9), 0.03); T.fx(4.25, T.brumm(1.0, 42), 0.02)
# 3) meine Augen leuchten
T.fx(5.55, T.sweep(1800, 3200, 0.35), 0.008); T.fx(5.6, T.glocke(103, 1.8), 0.012)
# 4) Schwert ziehen: Gleiten, Klingen, Summen
T.fx(6.75, T.rausch(0.75, 2500, 9000) * env(0.75, 0.05, 0.3), 0.025); T.fx(7.48, T.glocke(106, 2.0), 0.025); T.fx(7.5, T.glocke(99, 1.6), 0.015); T.fx(7.0, T.brumm(1.2, 110), 0.006)
# 5) der Dämon holt aus und schlägt zu
wusch(7.85, 1.0, 0.04, 80, 900); T.fx(8.0, T.sweep(160, 90, 0.8), 0.015); T.fx(9.05, T.sweep(380, 70, 0.55), 0.04); wusch(9.1, 0.5, 0.07, 100, 2000)
# 6) Einschlag, ich weiche aus
einschlag(9.6, 0.16, 1.6); T.fx(9.62, T.sweep(500, 2400, 0.22), 0.03); wusch(9.62, 0.3, 0.05, 800, 6000)
for k in range(10): T.fx(9.75 + k * 0.09 + 0.03 * rng.random(), T.klick(1.2), 0.03)   # Trümmer prasseln
# 7) die Klinge und den Arm hinauf
x = 10.85
while x < 12.55: T.fx(x, T.klick(1.6), 0.03); T.fx(x, T.glocke(int(rng.integers(92, 99)), 0.2), 0.006); x += 0.13
wusch(10.8, 1.8, 0.02, 300, 3000)
# 8) Zeitlupe: Sprung, Drehung, Hieb, Horn bricht
T.fx(12.6, T.sweep(220, 110, 1.6), 0.02); wusch(12.6, 2.0, 0.025, 60, 500); T.fx(13.62, T.sweep(600, 2600, 0.4), 0.035); wusch(13.62, 0.45, 0.05, 1000, 7000)
T.fx(13.9, T.klick(2.4), 0.09); T.fx(13.9, T.boom(0.9), 0.06); klang(13.9, 0.04, (48, 53), (94,)); T.fx(13.92, T.zisch(0.8), 0.03)
# 9) Gebrüll
T.fx(14.82, T.knurren(1.3, 1.6), 0.09); T.fx(14.82, T.brumm(1.2, 38), 0.05); T.fx(14.85, T.rausch(1.1, 120, 1800) * env(1.1, 0.08, 0.6), 0.05)
# 10) Rückhand, Flug, Aufprall an der Säule
wusch(16.05, 0.4, 0.06, 80, 1200); T.fx(16.35, T.boom(0.5), 0.09); T.fx(16.35, T.klick(1.8), 0.06); wusch(16.4, 0.6, 0.04, 400, 3500); einschlag(16.95, 0.13, 1.3)
for k in range(8): T.fx(17.05 + k * 0.08, T.klick(1.0), 0.025)
# 11) am Boden: Herzschlag, Staub
for k in range(5): T.fx(17.75 + k * 0.5, T.puls(28, 0.25), 0.07); T.fx(17.9 + k * 0.5, T.puls(28, 0.2), 0.045)
T.fx(17.6, T.rausch(1.5, 200, 2500) * env(1.5, 0.3, 1.0), 0.008)
# 12) Aura: Anschwellen, Knistern, Grollen der schwebenden Steine
T.fx(19.3, T.sweep(70, 420, 2.2), 0.035); T.fx(19.3, T.brumm(2.3, 55), 0.025); T.fx(19.6, T.rausch(2.0, 40, 300) * env(2.0, 0.8, 0.6), 0.03)
x = 19.8
while x < 21.5: T.fx(x, T.zisch(0.08), 0.02 * rng.random() + 0.01); x += 0.07 + 0.08 * rng.random()
# 13) Flammen über die Riesenklinge
T.fx(21.65, T.rausch(1.4, 120, 2500) * env(1.4, 0.3, 0.6), 0.05); T.fx(21.7, T.knurren(1.2, 1.0), 0.05)
# 14) Ansturm – die Klinge fährt herab
T.fx(23.0, T.sweep(500, 2500, 0.75), 0.03); wusch(23.0, 0.8, 0.05, 600, 6000); T.fx(23.8, T.sweep(420, 60, 0.8), 0.05); wusch(23.8, 0.8, 0.06, 60, 900)
# 15) Zusammenprall
einschlag(24.85, 0.12, 1.4); klang(24.85, 0.11); T.fx(24.87, T.zisch(1.0), 0.03); T.fx(24.9, T.glocke(91, 3.5), 0.03)
# 16) die Riesenklinge bricht, Hieb nach oben
T.fx(25.85, T.klick(2.4), 0.08); klang(25.85, 0.06, (46,), (89, 92)); T.fx(25.95, T.sweep(300, 3000, 1.0), 0.035); wusch(25.95, 1.0, 0.05, 900, 8000)
T.fx(26.4, T.rausch(1.0, 3000, 9000) * env(1.0, 0.05, 0.8), 0.012)
# 17) Landung, Schwert zurück (Klick)
T.fx(27.85, T.boom(0.5), 0.07); wusch(27.85, 0.7, 0.03, 200, 1500)
T.fx(29.0, T.rausch(0.48, 2500, 8500) * env(0.48, 0.05, 0.2), 0.022); T.fx(29.48, T.klick(1.8), 0.06); T.fx(29.49, T.glocke(100, 0.5), 0.02)
# 18) Lichtlinie flammt auf – Zerbersten
T.fx(30.4, T.sweep(90, 900, 0.75), 0.03); T.fx(30.45, T.glocke(103, 1.2), 0.015)
einschlag(31.1, 0.17, 2.6); T.fx(31.12, T.rausch(3.0, 80, 5000) * env(3.0, 0.02, 2.6), 0.05); T.fx(31.2, T.zisch(2.5), 0.03)
for k in range(24): T.fx(31.2 + k * 0.11 + 0.05 * rng.random(), T.klick(1.3), 0.03 * (1 - k / 30))
knistern(31.2, T.DAUER - 0.3, 14, 0.012)
# 19) ich gehe
T.schritte(33.5, 2.8, 0.44, 0.022)
mix = 0.85 * T.bett_st + 1.6 * T.f[:, None]
# Ohne Stimme darf Musik + Geräusch begrenzt werden (#41 betrifft nur die Stimme): weicher Spitzenbegrenzer, damit −15 LUFS erreichbar sind
from scipy.ndimage import maximum_filter1d, uniform_filter1d
mix *= 0.9 / np.abs(mix).max(); pk = uniform_filter1d(maximum_filter1d(np.abs(mix).max(1), int(0.04 * SR)), int(0.03 * SR)); thr = 0.5
mix *= (thr / np.maximum(thr, pk))[:, None]; mix *= 0.9 / np.abs(mix).max(); sf.write("mix.wav", mix.astype(np.float32), SR)
subprocess.run([sys.executable, "../lautheit.py", "mix.wav", "mix15.wav", "-15"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "mix15.wav", "-ar", "48000", "-c:a", "aac", "-b:a", "256k", "ton.m4a"], check=True)
for f_ in ("mix.wav", "mix15.wav"): os.remove(f_)
print("fertig: ton.m4a", round(T.DAUER, 2), "s")
