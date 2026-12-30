"""Bilder für film_bmw.py (Logo, Stofflogo, Strafzettel, Filmklappe) mit Pillow malen."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); Z = os.path.join(H, "bilder"); S = os.path.join(H, "..", "schriften")
fo = lambda n, g: ImageFont.truetype(os.path.join(S, n), g)


def logo(g=1024):
    n = g * 2
    im = Image.new("RGB", (n, n), "#d9dde1"); d = ImageDraw.Draw(im); c = n / 2
    kreis = lambda r, f: d.ellipse((c - r, c - r, c + r, c + r), fill=f)
    kreis(c, "#d9dde1"); kreis(c * 0.965, "#16181b"); kreis(c * 0.605, "#e6eaee"); kreis(c * 0.575, "#ffffff")
    r = c * 0.575
    for a in (180, 0):          # blau oben links und unten rechts
        d.pieslice((c - r, c - r, c + r, c + r), a, a + 90, fill="#1c86cf")
    d.rectangle((c - 5, c - r, c + 5, c + r), fill="#e6eaee"); d.rectangle((c - r, c - 5, c + r, c + 5), fill="#e6eaee")
    f = fo("Montserrat-Black.ttf", int(n * 0.155))
    for ch, w in (("B", -45), ("M", 0), ("W", 45)):
        t = Image.new("RGBA", (n, n), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
        b = td.textbbox((0, 0), ch, font=f)
        td.text((c - (b[0] + b[2]) / 2, c - c * 0.775 - (b[1] + b[3]) / 2), ch, font=f, fill="#ffffff")
        im.paste(t.rotate(-w, resample=Image.BICUBIC, center=(c, c)), (0, 0), t.rotate(-w, resample=Image.BICUBIC, center=(c, c)))
    return im.resize((g, g), Image.LANCZOS)


def stoff(g=1024):
    im = Image.new("RGB", (g, g), "#f3efe2"); d = ImageDraw.Draw(im)
    rnd = random.Random(1)
    for k in range(0, g, 6):      # Leinwand-Gewebe
        a = rnd.randint(0, 9); d.line((0, k, g, k), fill=(236 - a, 231 - a, 216 - a)); d.line((k, 0, k, g), fill=(247 - a, 243 - a, 231 - a))
    L = logo(int(g * 0.86)); m = Image.new("L", L.size, 0); ImageDraw.Draw(m).ellipse((4, 4, L.size[0] - 4, L.size[1] - 4), fill=255)
    im.paste(L, (int(g * 0.07), int(g * 0.07)), m)
    d.rectangle((3, 3, g - 4, g - 4), outline="#d5cdb6", width=9)
    for k in range(14):           # Naht
        for s in ((k * g / 14 + 10, 14, k * g / 14 + 44, 14), (k * g / 14 + 10, g - 15, k * g / 14 + 44, g - 15)): d.line(s, fill="#b8ad90", width=5)
    return im


def zettel(b=750, h=1050):
    im = Image.new("RGB", (b, h), "#fffdf2"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, b, 190), fill="#f4c62b"); d.rectangle((14, 14, b - 15, h - 15), outline="#2a2a2a", width=7)
    mi = lambda y, t, f, c="#1d1f24": d.text((b / 2, y), t, font=f, fill=c, anchor="mm")
    mi(78, "STRAFZETTEL", fo("Montserrat-Black.ttf", 82)); mi(148, "Stadt München", fo("Montserrat-ExtraBold.ttf", 42))
    f = fo("Montserrat-ExtraBold.ttf", 44)
    for i, (a, w) in enumerate((("Falschparker", False), ("Zu schnell", False), ("Logo am Haus", True))):
        y = 262 + i * 92; d.rectangle((70, y - 30, 130, y + 30), outline="#1d1f24", width=6)
        if w: d.line((76, y - 4, 98, y + 22), fill="#d4342a", width=13); d.line((96, y + 22, 148, y - 46), fill="#d4342a", width=13)
        d.text((165, y), a, font=f, fill="#1d1f24", anchor="lm")
    d.line((60, 560, b - 60, 560), fill="#1d1f24", width=5)
    mi(632, "Bitte zahlen: über", f); mi(752, "110.000", fo("Montserrat-Black.ttf", 150), "#d4342a"); d.text((62, 905), "MARK", font=fo("Montserrat-Black.ttf", 96), fill="#d4342a", anchor="lm")
    st = Image.new("RGBA", (340, 122), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); sd.rounded_rectangle((6, 6, 333, 115), 18, outline=(40, 90, 170, 205), width=8)
    sd.text((170, 61), "AUTSCH", font=fo("Montserrat-Black.ttf", 60), fill=(40, 90, 170, 205), anchor="mm"); st = st.rotate(9, expand=True, resample=Image.BICUBIC)
    im.paste(st, (372, 838), st)
    return im


def klappe(b=1080, h=750):
    im = Image.new("RGB", (b, h), "#1b1d21"); d = ImageDraw.Draw(im); w = "#ffffff"
    d.rectangle((16, 16, b - 17, h - 17), outline=w, width=8)
    d.text((b / 2, 118), "DER VIERZYLINDER", font=fo("Montserrat-Black.ttf", 92), fill=w, anchor="mm"); d.line((16, 215, b - 17, 215), fill=w, width=8)
    for k, (a, t) in enumerate((("SZENE", "1"), ("ETAGE", "echt"), ("CHEF", "?"))):
        x = 16 + (b - 33) / 3 * (k + 0.5); d.text((x, 285), a, font=fo("Montserrat-ExtraBold.ttf", 46), fill="#b9c0c8", anchor="mm"); d.text((x, 395), t, font=fo("Montserrat-Black.ttf", 120), fill="#ffd23c", anchor="mm")
        if k: d.line((16 + (b - 33) / 3 * k, 215, 16 + (b - 33) / 3 * k, 500), fill=w, width=8)
    d.line((16, 500, b - 17, 500), fill=w, width=8); d.text((b / 2, 612), "BÜRO, INNEN, TAG", font=fo("Montserrat-Black.ttf", 84), fill=w, anchor="mm")
    return im


def schild100(b=1332, h=372):
    im = Image.new("RGB", (b, h), "#fffdf2"); d = ImageDraw.Draw(im); d.rectangle((12, 12, b - 13, h - 13), outline="#d4342a", width=20)
    d.text((b / 2, h / 2 - 6), "100 METER", font=fo("Montserrat-Black.ttf", 196), fill="#d4342a", anchor="mm"); return im


def waage(g=1400):
    """Zifferblatt der Hängewaage: 0 bis 20.000 Tonnen auf einem 270-Grad-Bogen (0 unten links)."""
    im = Image.new("RGB", (g, g), "#fffdf2"); d = ImageDraw.Draw(im); c = g / 2
    for k in range(0, 101):
        a = math.radians(-135 + 2.7 * k); gross = k % 25 == 0; mittel = k % 5 == 0
        r1, r0 = c * 0.93, c * (0.76 if gross else 0.82 if mittel else 0.87)
        d.line((c + r0 * math.sin(a), c - r0 * math.cos(a), c + r1 * math.sin(a), c - r1 * math.cos(a)), fill="#1d1f24", width=22 if gross else 11 if mittel else 5)
    f = fo("Montserrat-Black.ttf", 118)
    for k, t in enumerate(("0", "5.000", "10.000", "15.000", "20.000")):
        a = math.radians(-135 + 67.5 * k); r = c * (0.60 if k in (0, 4) else 0.50 if k in (1, 3) else 0.64)
        d.text((c + r * math.sin(a), c - r * math.cos(a)), t, font=f, fill="#1d1f24", anchor="mm")
    d.text((c, c * 1.86), "TONNEN", font=fo("Montserrat-Black.ttf", 130), fill="#d4342a", anchor="mm")
    return im


def banner72(b=2400, h=366):
    im = Image.new("RGB", (b, h), "#fffdf2"); d = ImageDraw.Draw(im); d.rectangle((0, 0, b, 26), fill="#2f7fc4"); d.rectangle((0, h - 27, b, h), fill="#2f7fc4")
    d.text((b / 2, h / 2 - 4), "OLYMPIA 1972", font=fo("Montserrat-Black.ttf", 268), fill="#1d3f73", anchor="mm"); return im


if __name__ == "__main__":
    os.makedirs(Z, exist_ok=True)
    logo().save(Z + "/bmw_logo.png"); stoff().save(Z + "/bmw_logo_stoff.png"); zettel().save(Z + "/strafzettel.png"); klappe().save(Z + "/filmklappe.png"); schild100().save(Z + "/schild100.png"); waage().save(Z + "/waage.png"); banner72().save(Z + "/banner72.png")
    b = Image.new("RGB", (1640, 420), "#8899aa"); x = 10
    for n in ("strafzettel", "waage", "banner72"):
        i = Image.open(Z + "/%s.png" % n); i.thumbnail((500, 400)); b.paste(i, (x, 10)); x += i.size[0] + 15
    b.save("/tmp/claude-0/s/599339812815/scratchpad/neu2/bmw_bilder.jpg")
