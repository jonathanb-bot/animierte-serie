"""Sucht Blitzer im fertigen Video: einzelne Bilder, die von beiden Nachbarn abweichen, während die Nachbarn sich gleichen (22.12.).
    python3 block/blitzer.py video.mp4 [grenze=2.5]   → Liste der Bilder und Sekunden, Ende mit Code 1, wenn etwas gefunden wurde"""
import subprocess, sys
import numpy as np
W, H, BL = 160, 90, 10
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-an", "-vf", f"scale={W}:{H}", "-pix_fmt", "gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
g = float(sys.argv[2]) if len(sys.argv) > 2 else 2.5
def kach(d): return abs(d).reshape(H // BL, BL, -1, BL).mean((1, 3))   # Kacheln, damit auch kleine Flächen auffallen
a = b = None; n = 0; funde = []
while (r := p.stdout.read(W * H)) and len(r) == W * H:
    c = np.frombuffer(r, np.uint8).reshape(H, W).astype(np.float32)
    if a is not None:
        x = np.minimum(kach(b - a), kach(b - c)); y = kach(a - c); m = (x > 14) & (x > g * y)
        if m.sum() >= 3: funde.append((n - 1, int(m.sum()), float(x[m].max())))
    a, b = b, c; n += 1
for k, z, s in funde: print(f"Blitzer Bild {k} ({k / 30:.2f} s): {z} Kacheln, Stärke {s:.0f}")
print(f"{n} Bilder geprüft, {len(funde)} Blitzer"); sys.exit(1 if funde else 0)
