"""Vergleichs-Thumbnail (Jonathan 20.12., Vorbild „0 LÜGEN | 99.999 LÜGEN“): zwei Hälften, je eine große freigestellte Figur
mit leuchtendem Rand, große Zahl + Wort oben, Pfeil, „!!“, Glitzer, schräge Trennlinie."""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont, ImageChops
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; W, H = 1280, 720

def freistellen(pfad):
    a = np.asarray(Image.open(pfad).convert("RGB")).astype(np.int16); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    gruen = (g - np.maximum(r, b)); al = np.clip(255 - (gruen - 25) * 6, 0, 255).astype(np.uint8)
    a2 = a.copy(); spill = g > np.maximum(r, b); a2[..., 1] = np.where(spill, np.maximum(r, b), g)   # Grünschimmer weg
    im = Image.fromarray(a2.astype(np.uint8)).convert("RGBA"); m = Image.fromarray(al).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    im.putalpha(m); im = im.crop(m.getbbox()); P = 60; neu = Image.new("RGBA", (im.width + 2 * P, im.height + 2 * P), (0, 0, 0, 0)); neu.paste(im, (P, P)); neu.info['P'] = P; return neu

def hintergrund(pfad, farbe, saet, hell):
    im = Image.open(pfad).convert("RGB").resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.5))
    im = ImageEnhance.Color(im).enhance(saet); im = ImageEnhance.Brightness(im).enhance(hell)
    return Image.blend(im, Image.new("RGB", (W, H), farbe), 0.22)

def strahlen(img, mitte, farbe, n=18, alpha=70):
    o = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(o)
    for i in range(n):
        a = i / n * 2 * math.pi; b = a + math.pi / n * 0.8; R = 1600
        d.polygon([mitte, (mitte[0] + R * math.cos(a), mitte[1] + R * math.sin(a)), (mitte[0] + R * math.cos(b), mitte[1] + R * math.sin(b))], fill=farbe + (alpha,))
    img.alpha_composite(o.filter(ImageFilter.GaussianBlur(2)))

def figur(img, fig, cx, unten, hoehe, glanz):
    s = hoehe / (fig.height - 120); fig = fig.resize((int(fig.width * s), int(hoehe)), Image.LANCZOS); x, y = int(cx - fig.width / 2), int(unten - fig.height)
    al = fig.split()[3]
    for rad, farbe, blur in [(26, glanz, 14), (10, (255, 255, 255), 2)]:   # leuchtender Rand, dann weiße Kontur
        m = al.filter(ImageFilter.MaxFilter(rad // 2 * 2 + 1)).filter(ImageFilter.GaussianBlur(blur))
        lay = Image.new("RGBA", fig.size, farbe + (0,)); lay.putalpha(m); img.alpha_composite(lay, (x, y))
    img.alpha_composite(fig, (x, y)); return x, y, s

def text(img, x, y, teile, groesse, rand=14, rechts=False, maxb=590):
    d = ImageDraw.Draw(img)
    while True:
        f = ImageFont.truetype(FONT, groesse); abst = groesse * 0.18
        if sum(d.textlength(t, font=f) for t, _ in teile) + abst * (len(teile) - 1) <= maxb or groesse < 40: break
        groesse -= 2
    rand = max(8, groesse // 8)
    breite = sum(d.textlength(t, font=f) for t, _ in teile) + abst * (len(teile) - 1)
    if rechts: x -= breite
    for t, farbe in teile:
        d.text((x + 6, y + 9), t, font=f, fill=(0, 0, 0, 200), stroke_width=rand, stroke_fill=(0, 0, 0, 200))
        d.text((x, y), t, font=f, fill=farbe, stroke_width=rand, stroke_fill="#111111"); x += d.textlength(t, font=f) + abst
    return breite

def stern(d, x, y, r, farbe=(255, 240, 120, 255)):
    p = []
    for i in range(8): a = i * math.pi / 4 - math.pi / 2; rr = r if i % 2 == 0 else r * 0.28; p.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(p, fill=farbe, outline=(255, 255, 255, 255))

def pfeil(img, von, nach, farbe=(235, 30, 30)):
    o = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(o); dx, dy = nach[0] - von[0], nach[1] - von[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    k = 70; sp = (nach[0] - ux * k, nach[1] - uy * k)
    def poly(w, kw, verl):
        a = (von[0] - ux * verl, von[1] - uy * verl); e = (sp[0] + ux * verl * 0.2, sp[1] + uy * verl * 0.2); t = (nach[0] + ux * verl, nach[1] + uy * verl)
        return [(a[0] + nx * w, a[1] + ny * w), (e[0] + nx * w, e[1] + ny * w), (e[0] + nx * kw, e[1] + ny * kw), t, (e[0] - nx * kw, e[1] - ny * kw), (e[0] - nx * w, e[1] - ny * w), (a[0] - nx * w, a[1] - ny * w)]
    d.polygon(poly(30, 64, 9), fill=(255, 255, 255, 255)); d.polygon(poly(20, 50, 0), fill=farbe + (255,))
    sch = o.split()[3].filter(ImageFilter.GaussianBlur(6)); s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s.putalpha(sch.point(lambda v: v * 0.6))
    img.alpha_composite(s, (6, 8)); img.alpha_composite(o)

def main(links_bg, links_fig, rechts_bg, rechts_fig, ziel):
    L = hintergrund(links_bg, (255, 200, 60), 1.5, 1.12).convert("RGBA"); R = hintergrund(rechts_bg, (40, 50, 160), 1.3, 0.85).convert("RGBA")
    strahlen(L, (330, 430), (255, 255, 230), alpha=60); strahlen(R, (960, 430), (120, 150, 255), alpha=35)
    # Mond rechts oben
    dR = ImageDraw.Draw(R); dR.ellipse((1150, 150, 1230, 230), fill=(250, 248, 230, 255)); R.alpha_composite(R.filter(ImageFilter.GaussianBlur(0)))
    maske = Image.new("L", (W, H), 0); ImageDraw.Draw(maske).polygon([(0, 0), (680, 0), (600, H), (0, H)], fill=255)
    img = R.copy(); img.paste(L, (0, 0), maske)
    figur(img, freistellen(links_fig), 320, H + 60, 560, (255, 220, 60))
    rf = freistellen(rechts_fig); fx, fy, s = figur(img, rf, 975, H + 50, 560, (90, 170, 255))
    # Trennlinie mit Leuchten
    o = Image.new("RGBA", (W, H)); ImageDraw.Draw(o).line([(680, -10), (600, H + 10)], fill=(255, 255, 255, 255), width=16)
    img.alpha_composite(o.filter(ImageFilter.GaussianBlur(10))); img.alpha_composite(o)
    d = ImageDraw.Draw(img)
    for x, y, r in [(70, 330, 34), (560, 250, 28), (90, 610, 22), (540, 560, 30), (230, 200, 18)]: stern(d, x, y, r)
    text(img, 24, 22, [("+1 €", "#3ee84a"), ("LACHEN", "#ffffff")], 110, maxb=560)
    text(img, W - 24, 22, [("-100 €", "#ff2a2a"), ("TRÄNE", "#ffffff")], 110, rechts=True, maxb=560)
    # „!!“ und Pfeil auf die Träne
    # große Comic-Tränen an Opas Augen (Position aus dem Freisteller: Brille ~ 42 %/58 % der Breite, 44 % der Höhe)
    for ax in (0.40, 0.60):
        tx, ty = fx + (60 + (rf.width - 120) * ax) * s, fy + (60 + (rf.height - 120) * 0.375) * s
        for k in range(2):
            yy = ty + k * 46; d.ellipse((tx - 11, yy, tx + 11, yy + 26), fill=(80, 190, 255, 255), outline=(255, 255, 255, 255), width=3)
            d.polygon([(tx - 9, yy + 8), (tx, yy - 12), (tx + 9, yy + 8)], fill=(80, 190, 255, 255))
    f = ImageFont.truetype(FONT, 140); d.text((690, 230), "!!", font=f, fill="#ff2a2a", stroke_width=12, stroke_fill="#ffffff")
    pfeil(img, (1245, 650), (fx + (60 + (rf.width - 120) * 0.60) * s + 30, fy + (60 + (rf.height - 120) * 0.375) * s + 40))
    img.convert("RGB").save(ziel, quality=92); print(ziel)

if __name__ == "__main__": main(*sys.argv[1:6])
