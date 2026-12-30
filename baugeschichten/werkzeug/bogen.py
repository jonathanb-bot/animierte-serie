"""Prüfbögen: viele Standbilder mit Zeitangabe auf einem Blatt.
    python3 baugeschichten/werkzeug/bogen.py <video.mp4> <ziel-anfang> [spalten 7] [breite 400] [bilder je blatt 21] [t1,t2,…]
        ohne Zeiten: alle 0,67 s ein Bild → <ziel-anfang>_1.jpg, _2.jpg …
    python3 baugeschichten/werkzeug/bogen.py <ordner/frames> <ziel-anfang> [spalten] [breite] [je blatt] [bildnummern]
        Probebilder f_0001.png … (Bildnummern mit Komma oder alle)"""
import glob, io, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
q, z = sys.argv[1:3]
sp, b, je = (int(sys.argv[k]) if len(sys.argv) > k else v for k, v in ((3, 7), (4, 400), (5, 21)))
wahl = sys.argv[6].split(",") if len(sys.argv) > 6 else None
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", max(14, b // 20))
I = []
if os.path.isdir(q):
    nr = [int(x) for x in wahl] if wahl else sorted(int(os.path.basename(p)[2:6]) for p in glob.glob(q + "/f_????.png"))
    for n in nr:
        p = "%s/f_%04d.png" % (q, n)
        if os.path.exists(p):
            I.append((Image.open(p).convert("RGB"), "%d  %.2f s" % (n, (n - 1) / 30)))
else:
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", q], capture_output=True, text=True).stdout)
    for t in ([float(x) for x in wahl] if wahl else [k / 1.5 for k in range(int(d * 1.5))]):
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", "%.3f" % t, "-i", q, "-frames:v", "1", "-vf", "scale=%d:-2" % b, "-f", "mjpeg", "-q:v", "3", "-"], capture_output=True).stdout
        if r:
            I.append((Image.open(io.BytesIO(r)).convert("RGB"), "%.2f s" % t))
for k in range(0, len(I), je):
    teil = [(i.resize((b, round(b * i.size[1] / i.size[0]))), s) for i, s in I[k:k + je]]
    w, h = teil[0][0].size
    g = Image.new("RGB", (sp * (w + 4), ((len(teil) + sp - 1) // sp) * (h + 4)), "#222")
    for n, (i, s) in enumerate(teil):
        dr = ImageDraw.Draw(i)
        dr.rectangle((0, 0, dr.textlength(s, font=f) + 8, f.size + 6), fill="#000")
        dr.text((4, 2), s, font=f, fill="#fff")
        g.paste(i, ((n % sp) * (w + 4), (n // sp) * (h + 4)))
    ziel = "%s_%d.jpg" % (z, k // je + 1)
    g.save(ziel, quality=86)
    print(ziel, len(teil), "Bilder")
