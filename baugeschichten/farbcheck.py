#!/usr/bin/env python3
"""Farbcheck für Baugeschichten: mittlere Helligkeit und Sättigung eines Videos oder Bildordners gegen die Zielwerte
aus baugeschichten/FORMAT.md (Abschnitt 3). Nimmt alle 1,5 s ein Bild.

    python3 baugeschichten/farbcheck.py video.mp4
    python3 baugeschichten/farbcheck.py ordner_mit_pngs/
"""
import glob
import os
import subprocess
import sys

import numpy as np
from PIL import Image

ZIEL_HELL = (0.58, 0.68)
ZIEL_SATT = (0.37, 0.52)
MAX_SCHWARZ = 0.03   # Anteil fast schwarzer Bildpunkte (V < 0,08)


def bilder(quelle):
    if os.path.isdir(quelle):
        dateien = sorted(glob.glob(os.path.join(quelle, "*.png")) + glob.glob(os.path.join(quelle, "*.jpg")))
        schritt = max(1, len(dateien) // 40)
        for f in dateien[::schritt]:
            yield f, Image.open(f).convert("RGB")
        return
    roh = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", quelle, "-vf", "fps=1/1.5,scale=180:-2",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    w = 180
    info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                           "-of", "csv=p=0", quelle], capture_output=True, text=True).stdout.strip().split(",")
    h = int(round(int(info[1]) * w / int(info[0]) / 2) * 2)
    n = len(roh) // (w * h * 3)
    for i in range(n):
        a = np.frombuffer(roh[i * w * h * 3:(i + 1) * w * h * 3], np.uint8).reshape(h, w, 3)
        yield "%.1f s" % (i * 1.5), Image.fromarray(a)


def werte(im):
    im = im.resize((180, max(1, int(180 * im.size[1] / im.size[0]))))
    a = np.asarray(im).reshape(-1, 3) / 255.0
    mx, mn = a.max(1), a.min(1)
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    return float(mx.mean()), float(s.mean()), float((mx < 0.08).mean())


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    rows = [(n, *werte(im)) for n, im in bilder(sys.argv[1])]
    if not rows:
        print("keine Bilder gefunden")
        return 2
    H = np.mean([r[1] for r in rows])
    S = np.mean([r[2] for r in rows])
    K = np.mean([r[3] for r in rows])
    for n, h, s, k in rows:
        warn = []
        if h < ZIEL_HELL[0] - 0.08:
            warn.append("dunkel")
        if k > MAX_SCHWARZ * 2:
            warn.append("schwarz")
        print("%-28s hell %.2f  satt %.2f  %s" % (os.path.basename(str(n)), h, s, " ".join(warn)))
    ok_h = ZIEL_HELL[0] <= H <= ZIEL_HELL[1]
    ok_s = ZIEL_SATT[0] <= S <= ZIEL_SATT[1]
    ok_k = K <= MAX_SCHWARZ
    print("\nMittel: Helligkeit %.2f (Ziel %.2f–%.2f) %s | Sättigung %.2f (Ziel %.2f–%.2f) %s | fast schwarz %.1f %% %s" % (
        H, *ZIEL_HELL, "OK" if ok_h else "NICHT OK", S, *ZIEL_SATT, "OK" if ok_s else "NICHT OK", K * 100, "OK" if ok_k else "NICHT OK"))
    return 0 if (ok_h and ok_s and ok_k) else 1


if __name__ == "__main__":
    sys.exit(main())
