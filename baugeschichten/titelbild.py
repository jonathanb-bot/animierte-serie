#!/usr/bin/env python3
"""Titelbild (Cover) für eine Baugeschichte: Rohbild aus `film_….py -- titel` + zwei Zeilen Schrift im festen Stil
(erste Zeile weiß, zweite rot, dicker schwarzer Rand mit runden Ecken). Gleicher Stil wie Folge 1 „MEIN KLO?!“.

    python3 baugeschichten/titelbild.py roh.png baugeschichten/folge02-…/titelbild.jpg "EIN" "ZEBRA?!" [--y 0.15]

Regeln: höchstens 5 Wörter, nicht der Titel (Packaging, Issue #66). Schrift nie ins untere Fünftel (Knöpfe von TikTok/Reels)
und nie über ein Gesicht; TikTok zeigt im Profil nur die Mitte (3:4), deshalb bleibt alles Wichtige zwischen 12 % und 88 % der Höhe.
"""
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
B, H = 1080, 1920
FARBEN = ("#ffffff", "#ff2b2b")


def main():
    a = sys.argv[1:]
    y0 = 0.15
    if "--y" in a:
        i = a.index("--y")
        y0 = float(a[i + 1])
        a = a[:i] + a[i + 2:]
    if len(a) < 3:
        print(__doc__)
        return 2
    roh, ziel, zeilen = a[0], a[1], a[2:4]
    im = Image.open(roh).convert("RGB").resize((B, H), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.12)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    y = int(H * y0)
    for k, z in enumerate(zeilen):
        gr = 300
        while ImageDraw.Draw(im).textlength(z, font=ImageFont.truetype(FONT, gr)) > B * 0.80:
            gr -= 4
        gr = min(gr, 250)
        f = ImageFont.truetype(FONT, gr)
        rand = max(14, gr // 9)
        lage = Image.new("L", (B, H), 0)
        d = ImageDraw.Draw(lage)
        kasten = d.textbbox((0, 0), z, font=f)
        x = (B - (kasten[2] - kasten[0])) // 2 - kasten[0]
        d.text((x, y - kasten[1]), z, font=f, fill=255, stroke_width=rand, stroke_fill=255)
        im.paste((12, 10, 14), (0, 0), lage)
        ImageDraw.Draw(im).text((x, y - kasten[1]), z, font=f, fill=FARBEN[k % 2])
        y += (kasten[3] - kasten[1]) + int(rand * 2.2)
    im.save(ziel, quality=92)
    print("Titelbild", ziel, im.size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
