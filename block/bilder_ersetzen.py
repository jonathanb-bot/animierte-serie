#!/usr/bin/env python3
"""Einzelne falsche Bilder (Aussetzer) im fertigen Video durch ein sauberes Nachbarbild ersetzen, Ton unverändert.
  python3 block/bilder_ersetzen.py <video> <ziel> 450=449 8550=8551 …   (kaputtes Bild = Ersatzbild, höchstens 3 Bilder weiter)
Finden: block/blitzer.py; häufig ist das ERSTE Bild eines Renderteils falsch (Vielfache von 450 quer / 300 hoch)."""
import subprocess, sys
v, z = sys.argv[1:3]
tausch = {int(a): int(b) for a, b in (x.split('=') for x in sys.argv[3:])}
assert all(abs(a - b) <= 3 and b not in tausch for a, b in tausch.items())
def ff(k): return subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', f'stream={k}', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout.strip()
w, h, n = int(ff('width')), int(ff('height')), int(ff('nb_frames')); g = w * h * 3 // 2
rate, puf = ('12M', '24M') if w > h else ('8M', '16M')   # wie im Render-Workflow
farbe = []
for opt, k in (('-colorspace', 'color_space'), ('-color_primaries', 'color_primaries'), ('-color_trc', 'color_transfer'), ('-color_range', 'color_range')):
    if ff(k) not in ('', 'unknown', 'N/A'): farbe += [opt, ff(k)]
ein = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', v, '-map', '0:v', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE)
aus = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{w}x{h}', '-r', '30', *farbe, '-i', '-', '-i', v, '-map', '0:v', '-map', '1:a',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-maxrate', rate, '-bufsize', puf, '-pix_fmt', 'yuv420p', *farbe, '-c:a', 'copy', '-movflags', '+faststart', z], stdin=subprocess.PIPE)
puffer, i, raus = {}, 0, 0
while True:
    b = ein.stdout.read(g)
    if len(b) == g: puffer[i] = b; i += 1
    while raus < i and (raus + 3 < i or len(b) < g):
        aus.stdin.write(puffer[tausch.get(raus, raus)]); puffer.pop(raus - 3, None); raus += 1
    if len(b) < g: break
aus.stdin.close(); assert aus.wait() == 0 and raus == n, (raus, n)
print(z, raus, 'Bilder, ersetzt:', tausch)
