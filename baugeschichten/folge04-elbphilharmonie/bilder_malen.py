"""Bilder für film_elphi.py (Kassenbon, Preisschild, Chipsdose, Fingerabdruck, Zettel „An: DICH“) mit Pillow malen."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); Z = os.path.join(H, "bilder"); S = os.path.join(H, "..", "schriften")
fo = lambda n, g: ImageFont.truetype(os.path.join(S, n), g)
SW, FE = "Montserrat-Black.ttf", "Montserrat-ExtraBold.ttf"


def bon(b=850, h=5300):
    """Verhältnis 17 × 106 m. Oben Kopf, dann Posten, ganz unten die Summe (Unterkante = v 0)."""
    im = Image.new("RGB", (b, h), "#fffdf4"); d = ImageDraw.Draw(im); m = b / 2
    mi = lambda y, t, g, f=SW, c="#20232a": d.text((m, y), t, font=fo(f, g), fill=c, anchor="mm")
    strich = lambda y: [d.rectangle((x, y, x + 26, y + 9), fill="#20232a") for x in range(50, b - 50, 44)]
    mi(210, "RECHNUNG", 128); mi(345, "Konzerthaus Hamburg", 62, FE); strich(440)
    y = 620
    posten = [("Lager aushöhlen", "1x"), ("Pfähle rammen", "621x"), ("Fenster", "1.100x"), ("davon krumm", "595x"), ("Stahlfedern", "362x")]
    for a, p in posten:
        d.text((55, y), a, font=fo(FE, 66), fill="#20232a", anchor="lm"); d.text((b - 55, y), p, font=fo(SW, 66), fill="#20232a", anchor="rm"); y += 165
    strich(y); y += 190
    mi(y, "GEPLANT", 104, SW, "#3a8a4d"); mi(y + 190, "77 MIO. €", 150, SW, "#3a8a4d"); y += 420; strich(y); y += 170
    mehr = [("Platten", "10.000x"), ("Rolltreppe", "krumm"), ("Beton", "viel"), ("noch mehr Beton", "ja"), ("Baustopp", "18 Mon."), ("Anwälte", "viele"), ("Kaffee", "sehr viel"), ("Nerven", "0 übrig")]
    k = (h - 900 - y) / len(mehr)
    for a, p in mehr:
        d.text((55, y + 20), a, font=fo(FE, 66), fill="#20232a", anchor="lm"); d.text((b - 55, y + 20), p, font=fo(SW, 66), fill="#20232a", anchor="rm"); y += k
    y = h - 830; strich(y); mi(y + 140, "SUMME", 130); mi(y + 375, "866", 330, SW, "#d8352a"); mi(y + 610, "MIO. €", 170, SW, "#d8352a"); strich(h - 90)
    return im


def preis(b=950, h=420):
    im = Image.new("RGB", (b, h), "#ffd43a"); d = ImageDraw.Draw(im); d.rounded_rectangle((16, 16, b - 17, h - 17), 40, outline="#20232a", width=16)
    d.text((b / 2, h / 2), "72.000 €", font=fo(SW, 185), fill="#20232a", anchor="mm"); return im


def chips(b=2000, h=1372):
    """Mantel der Dose: v 0…1 Höhe; Motiv zweimal um die Dose (u 0…2 → Kachel über EXTEND, deshalb mittig)."""
    im = Image.new("RGB", (b, h), "#d9402f"); d = ImageDraw.Draw(im)
    for x in range(-h, b, 220): d.polygon([(x, h), (x + 110, h), (x + 110 + h, 0), (x + h, 0)], fill="#e04b38")
    d.rectangle((0, 0, b, 95), fill="#ffd43a"); d.rectangle((0, h - 95, b, h), fill="#ffd43a")
    d.ellipse((b / 2 - 560, h / 2 - 330, b / 2 + 560, h / 2 + 330), fill="#fff6df"); d.text((b / 2, h / 2 - 30), "CHIPS", font=fo(SW, 330), fill="#d9402f", anchor="mm")
    d.text((b / 2, h / 2 + 190), "Sorte Elbe", font=fo(FE, 120), fill="#20232a", anchor="mm"); return im


def finger(n=900):
    h = int(n * 4.4 / 3.5); y, x = np.mgrid[0:h, 0:n].astype(np.float32); u, v = (x - n / 2) / (n / 2), (y - h / 2) / (h / 2)
    r = np.sqrt((u * 1.0) ** 2 + ((v + 0.12) * 1.02) ** 2); a = np.arctan2(v + 0.12, u)
    w = r * 27 + 1.1 * np.sin(a * 2 + r * 5) + 1.6 * np.maximum(0, v) * np.cos(u * 3)
    lin = np.clip((np.sin(w * 2 * np.pi / 2.0) + 0.12) * 3.2, 0, 1); aussen = np.clip((1 - np.sqrt((u / 0.94) ** 2 + (v / 0.95) ** 2)) * 16, 0, 1)
    al = (lin * aussen * 235).astype(np.uint8); im = np.zeros((h, n, 4), np.uint8); im[..., 0], im[..., 1], im[..., 2], im[..., 3] = 34, 92, 168, al
    return Image.fromarray(im).filter(ImageFilter.GaussianBlur(1.2))


def kakao(b=1360, h=340):
    im = Image.new("RGB", (b, h), "#7a4a2c"); d = ImageDraw.Draw(im)
    for y in range(0, h, 85): d.rectangle((0, y, b, y + 80), fill="#8a5735")
    d.rectangle((12, 12, b - 13, h - 13), outline="#ffe9c4", width=12); d.text((b / 2, h / 2 - 4), "KAKAO", font=fo(SW, 250), fill="#ffe9c4", anchor="mm"); return im


def saal(b=1450, h=290):
    im = Image.new("RGB", (b, h), "#fff6df"); d = ImageDraw.Draw(im); d.rounded_rectangle((10, 10, b - 11, h - 11), 30, outline="#20232a", width=12)
    d.text((b / 2, h / 2 - 4), "KONZERTSAAL", font=fo(SW, 172), fill="#20232a", anchor="mm"); return im


def dich(b=780, h=1050):
    im = Image.new("RGB", (b, h), "#fffdf4"); d = ImageDraw.Draw(im); mi = lambda y, t, g, f=SW, c="#20232a": d.text((b / 2, y), t, font=fo(f, g), fill=c, anchor="mm")
    d.rectangle((14, 14, b - 15, h - 15), outline="#20232a", width=9); mi(125, "RECHNUNG", 108); d.rectangle((60, 205, b - 60, 213), fill="#20232a")
    mi(305, "An:", 76, FE); mi(455, "DICH", 215, SW, "#d8352a"); d.rectangle((60, 600, b - 60, 608), fill="#20232a"); mi(700, "866", 190); mi(860, "MIO. €", 125); mi(975, "Bitte in bar.", 56, FE); return im


def stempel(b=960, h=432):
    """Grüner Stempel BEZAHLT, innen Papierfarbe, damit er über der Summe lesbar ist."""
    im = Image.new("RGBA", (b, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); gr = (30, 142, 68, 255)
    d.rounded_rectangle((14, 14, b - 15, h - 15), 52, fill=(255, 253, 244, 246), outline=gr, width=30)
    d.rounded_rectangle((60, 60, b - 61, h - 61), 28, outline=gr, width=9); d.text((b / 2, h / 2 - 4), "BEZAHLT", font=fo(SW, 176), fill=gr, anchor="mm")
    return im


if __name__ == "__main__":
    os.makedirs(Z, exist_ok=True); B = {"rechnung": bon(), "preis": preis(), "chips": chips(), "finger": finger(), "dich": dich(), "kakao": kakao(), "saal": saal(), "stempel": stempel()}
    for n, i in B.items(): i.save(Z + "/elphi_%s.png" % n)
    g = Image.new("RGB", (1500, 900), "#8899aa"); x = 8
    for n, i in B.items():
        j = i.convert("RGBA"); j.thumbnail((420, 880)); g.paste(j, (x, 8), j); x += j.size[0] + 12
    g.save("/tmp/claude-0/s/599339812815/scratchpad/neu2/elphi_bilder.jpg")
