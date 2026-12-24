# Ton zum 1:1-Nachbau OHNE Stimme: leichte, durchlaufende Instrumentalmusik (hintergrund.wav, wie im Vorbild) + Geräusche auf jeder Tat:
# Schlürfen, Tasse fällt, Porzellan klirrt, Comic-Quietschen bei jedem Schrumpfen, Plopp beim Zurückwachsen, Scherbe klirrt leise. Am Ende ausgeblendet.
#   python3 tonspur.py  → ton.m4a (−15 LUFS, fester Faktor über ../lautheit.py)
import sys, os, subprocess; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import numpy as np, soundfile as sf
from tonbib import Ton, SR
from zeilen import stimmungen
T = Ton("plan_final.json")
def w(wort, z, frac=0.4):
    try: return T.wz(wort, z)
    except StopIteration: return T.Z[z] + frac * (T.E[z] - T.Z[z])
T.musik(stimmungen)
# Zeiten wie in szene.js
tFall = w("zerbrach", 1, 0.3) - 0.05; tBruch = tFall + 0.36
tS = [w("sofort", 2, 0.6) + 0.05, w("kleiner", 3, 0.85), w("kleiner", 4, 0.85)]; tG = w("normal", 8, 0.65); tB = w("leider", 9, 0.1)
for k in range(3): T.fx(0.95 + k * 0.5, T.rausch(0.32, 300, 1400), 0.012)   # Schlürfen
T.fx(tFall + 0.05, T.sweep(950, 520, 0.3), 0.02); T.fx(tFall + 0.1, T.zisch(0.25), 0.015)   # Tasse rutscht und fällt
T.fx(tBruch, T.rausch(0.22, 2500, 9000), 0.08); T.fx(tBruch, T.boom(0.35), 0.05)            # Porzellan zerspringt
for k, n in enumerate([98, 103, 96, 101, 105, 99, 94]): T.fx(tBruch + 0.01 + k * 0.04, T.glocke(n, 0.5), 0.05 * (1 - k * 0.09))
for t in tS:   # Comic-Quietschen beim Schrumpfen (unter 0,5 s)
    T.fx(t, T.sweep(1250, 360, 0.24), 0.05); T.fx(t + 0.02, T.boom(0.22), 0.04); T.fx(t, T.klick(1.1), 0.04)
T.fx(tG, T.sweep(320, 1350, 0.3), 0.05); T.fx(tG + 0.28, T.boom(0.3), 0.06); T.fx(tG + 0.28, T.klick(1.3), 0.05)   # Plopp zurück auf normal
T.fx(tB + 0.95, T.glocke(101, 0.4), 0.03); T.fx(tB + 1.0, T.glocke(96, 0.4), 0.025)   # Scherbe aufheben
mix = 0.5 * T.bett_st + 1.6 * T.f[:, None]   # Musik dezent (−6 dB), Geräusche deutlich hörbar wie im Vorbild
sf.write("mix.wav", mix.astype(np.float32), SR)
print("Musik", round(20 * np.log10(np.sqrt((T.bett_st ** 2).mean()) + 1e-9), 1), "dB, Geräusche (Spitze)", round(20 * np.log10(np.abs(T.f).max() + 1e-9), 1), "dB")
subprocess.run([sys.executable, "../lautheit.py", "mix.wav", "mix15.wav", "-15"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "mix15.wav", "-ar", "48000", "-c:a", "aac", "-b:a", "256k", "ton.m4a"], check=True)
for f in ("mix.wav", "mix15.wav"): os.remove(f)
print("fertig: ton.m4a")
