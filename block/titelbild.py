#!/usr/bin/env python3
"""Eigenes Titelbild (1080×1920) für eine kurze Folge, falls Jonathan keins schickt.
    python3 block/titelbild.py <rohbild.png> <ziel.jpg> "ZEILE 1" ["ZEILE 2"] [--y 0.27]     (Rohbild: FOLGE=… node block/thumbnail.cjs 1)
*Wort* wird rot. Text liegt im sicheren Feld (oben Platz für die Instagram-Vorschau: mittlere 1350 Pixel)."""
import re, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
a = sys.argv[1:]; y = 0.27
if "--y" in a: i = a.index("--y"); y = float(a[i + 1]); del a[i:i + 2]
im = Image.open(a[0]).convert("RGB").resize((1080, 1920), Image.LANCZOS); im = ImageEnhance.Color(im).enhance(1.18); im = ImageEnhance.Contrast(im).enhance(1.06)
d = ImageDraw.Draw(im); F = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; yy = int(1920 * y)
for z in a[2:]:
    teile = [(w.strip("*"), "#ff2a2a" if w.startswith("*") else "#ffffff") for w in re.findall(r"\*[^*]+\*|[^*]+", z)]; text = "".join(t for t, _ in teile); g = 260
    while d.textlength(text, ImageFont.truetype(F, g)) > 930: g -= 4
    f = ImageFont.truetype(F, g); x = 540 - d.textlength(text, f) / 2; st = max(12, g // 9)
    xx = x
    for t, c in teile: d.text((xx, yy), t, font=f, fill="#0c0c10", stroke_width=st, stroke_fill="#0c0c10", anchor="ls"); xx += d.textlength(t, f)
    xx = x
    for t, c in teile: d.text((xx, yy), t, font=f, fill=c, anchor="ls"); xx += d.textlength(t, f)
    yy += int(g * 0.98)
im.save(a[1], quality=92); print(a[1], im.size)
