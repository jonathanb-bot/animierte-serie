"""YouTube-Thumbnail für die langen Videos (Jonathan 16.12.: „immer bei den langen Videos ein Thumbnail hinzufügen, was interessant und
spannend ist und dazu passt“). Nimmt ein Rohbild aus thumbnail.cjs (3D-Bild ohne Untertitel) und macht daraus ein klickstarkes Thumbnail:
kräftigere Farben und Kontrast, dunkler Verlauf hinter dem Text, 1–2 Zeilen großer Text (Inter Display Black, gelb/weiß mit dickem
schwarzem Rand), optional ein roter Pfeil auf das Wichtigste. 1280×720 JPEG unter 2 MB (YouTube-Grenze).

    python3 block/thumbnail.py <rohbild.png> <ziel.jpg> "ZEILE 1" ["ZEILE 2"] [--pfeil x,y] [--links]
Split-Format (24.12., Packaging-Regeln aus der TikTok-Analyse, reports/Packaging – Titel und Thumbnail …): zwei Rohbilder, je eine große
Hauptfigur, schräge weiße Trennlinie genau durch die Mitte, Text oben in jeder Hälfte, Zahlen rot (schlecht) oder grün (gut):
    python3 block/thumbnail.py --split <links.png> <rechts.png> <ziel.jpg> "TEXT LINKS" "TEXT RECHTS" [--fokus x,y x,y] [--zoom 1.6]
                               [--rot links|rechts] [--gruen links|rechts] [--pfeil x,y]
  --fokus: Bildpunkt (0…1, 0…1) der Hauptfigur im jeweiligen Rohbild, um den herangezoomt wird (Standard Mitte); --zoom: wie nah (Standard 1,6).
Regeln für den Text: höchstens 5 Wörter, die Zahl oder das unmögliche Ding aus dem Titel, nicht den Titel wiederholen
(z. B. Titel „72 Stunden im Hochhaus eingeschlossen“ → Thumbnail „STUNDE 71“ / „ER IST NOCH DA“). Englisch eigene Fassung.
"""
import sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
W, H = 1280, 720


def text_bild(img, zeilen, links):
    d = ImageDraw.Draw(img)
    # Schriftgröße so groß wie möglich, Breite höchstens 56 % (Text links oder rechts, das Motiv bleibt frei)
    groesse = 170
    while groesse > 60:
        f = ImageFont.truetype(FONT, groesse)
        if max(d.textlength(z, font=f) for z in zeilen) <= W * 0.56 and groesse * 1.05 * len(zeilen) <= H * 0.62: break
        groesse -= 4
    f = ImageFont.truetype(FONT, groesse); rand = max(6, groesse // 11)
    hoehe = int(groesse * 1.05 * len(zeilen)); y = int(H * 0.5 - hoehe / 2)
    for i, z in enumerate(zeilen):
        b = d.textlength(z, font=f); x = 48 if links else W - 48 - b
        farbe = "#ffd23a" if i == 0 else "#ffffff"
        d.text((x + 8, y + 10), z, font=f, fill=(0, 0, 0, 160))                                 # Schlagschatten
        d.text((x, y), z, font=f, fill=farbe, stroke_width=rand, stroke_fill="#000000")
        y += int(groesse * 1.05)


def pfeil_malen(img, pfeil):   # roter Pfeil mit weißem Rand, zeigt auf (x, y)
    d = ImageDraw.Draw(img); x, y = pfeil; sx = -1 if x > W / 2 else 1
    pts = [(x, y), (x + sx * 70, y - 60), (x + sx * 70, y - 28), (x + sx * 190, y - 28), (x + sx * 190, y + 28), (x + sx * 70, y + 28), (x + sx * 70, y + 60)]
    d.polygon(pts, fill="#e8242a", outline="#ffffff", width=7)


def haelfte(pfad, fokus, zoom, breite):
    """Rohbild so zuschneiden, dass die Hauptfigur groß wird: Ausschnitt um den Fokuspunkt, Seitenverhältnis der Hälfte."""
    im = Image.open(pfad).convert("RGB"); iw, ih = im.size; fx, fy = fokus
    ch = ih / zoom; cw = min(iw, ch * breite / H); ch = cw * H / breite
    x0 = min(max(0, fx * iw - cw / 2), iw - cw); y0 = min(max(0, fy * ih - ch / 2), ih - ch)
    im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((breite, H), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.35); im = ImageEnhance.Contrast(im).enhance(1.15); return ImageEnhance.Sharpness(im).enhance(1.3)


def split(a):
    """Split-Thumbnail: zwei Gegenpole, Hauptfiguren groß, Trennlinie genau in der Mitte (TikTok-Analyse 24.12.)."""
    opt = {}
    for k, n in (("--fokus", 2), ("--zoom", 1), ("--rot", 1), ("--gruen", 1), ("--pfeil", 1)):
        if k in a: i = a.index(k); opt[k] = a[i + 1:i + 1 + n]; a = a[:i] + a[i + 1 + n:]
    li, re_, ziel, tl, tr = a[1], a[2], a[3], a[4].upper(), a[5].upper()
    fok = [tuple(float(v) for v in p.split(",")) for p in opt.get("--fokus", ["0.5,0.5", "0.5,0.5"])]; zoom = float(opt.get("--zoom", ["1.6"])[0])
    S = 44                                                   # halbe Schräge der Trennlinie (oben rechts der Mitte, unten links)
    L = haelfte(li, fok[0], zoom, W // 2 + S); R = haelfte(re_, fok[1], zoom, W // 2 + S)
    img = Image.new("RGB", (W, H)); img.paste(R, (W // 2 - S, 0))
    maske = Image.new("L", (W, H), 0); ImageDraw.Draw(maske).polygon([(0, 0), (W // 2 + S, 0), (W // 2 - S, H), (0, H)], fill=255)
    links_voll = Image.new("RGB", (W, H)); links_voll.paste(L, (0, 0)); img = Image.composite(links_voll, img, maske)
    # oben dunkler Verlauf hinter dem Text
    v = Image.new("L", (1, H)); [v.putpixel((0, y), int(150 * max(0.0, 1 - y / (H * 0.34)) ** 1.3)) for y in range(H)]
    img = Image.composite(Image.new("RGB", (W, H), "black"), img, v.resize((W, H))).convert("RGBA")
    d = ImageDraw.Draw(img)
    d.line([(W // 2 + S, -10), (W // 2 - S, H + 10)], fill="#ffffff", width=16)     # Trennlinie mit leichtem Schatten
    d.line([(W // 2 + S + 9, -10), (W // 2 - S + 9, H + 10)], fill=(0, 0, 0, 90), width=4)
    farben = {"links": "#ffffff", "rechts": "#ffffff"}
    for k, f in (("--rot", "#ff2a2a"), ("--gruen", "#35e24a")):
        if k in opt: farben[opt[k][0]] = f
    for text, seite in ((tl, "links"), (tr, "rechts")):
        x0, x1 = (36, W // 2 - 20) if seite == "links" else (W // 2 + 20 + S, W - 36)
        g = 150
        while g > 56 and (d.textlength(text, font=ImageFont.truetype(FONT, g)) > x1 - x0 or g > H * 0.24): g -= 4
        f = ImageFont.truetype(FONT, g); rand = max(6, g // 11); x = x0 + (x1 - x0 - d.textlength(text, font=f)) / 2; y = 22
        for ch in text:   # Ziffern, €, % in der Seitenfarbe (rot = schlecht, grün = gut), Rest weiß
            fa = farben[seite] if (ch.isdigit() or ch in "€%.,+-∞") else "#ffffff"
            d.text((x + 7, y + 9), ch, font=f, fill=(0, 0, 0, 150)); d.text((x, y), ch, font=f, fill=fa, stroke_width=rand, stroke_fill="#000000"); x += d.textlength(ch, font=f)
    if "--pfeil" in opt: pfeil_malen(img, tuple(int(v) for v in opt["--pfeil"][0].split(",")))
    img = img.convert("RGB"); img.save(ziel, "JPEG", quality=92, optimize=True)
    import os; kb = os.path.getsize(ziel) // 1024; assert kb < 2000, f"{kb} KB – zu groß für YouTube"
    print(f"{ziel}: {W}×{H}, {kb} KB (Split)")


def main(a):
    if a and a[0] == "--split": return split(a)
    pfeil = None; links = "--links" in a
    if "--pfeil" in a: i = a.index("--pfeil"); pfeil = tuple(int(v) for v in a[i + 1].split(",")); a = a[:i] + a[i + 2:]
    a = [x for x in a if x != "--links"]
    roh, ziel, zeilen = a[0], a[1], [z.upper() for z in a[2:4]]
    img = Image.open(roh).convert("RGB").resize((W, H), Image.LANCZOS)
    img = ImageEnhance.Color(img).enhance(1.35); img = ImageEnhance.Contrast(img).enhance(1.15); img = ImageEnhance.Sharpness(img).enhance(1.3)
    # dunkler Verlauf auf der Textseite, damit der Text immer lesbar ist
    v = Image.new("L", (W, 1)); [v.putpixel((x, 0), int(170 * max(0.0, 1 - (x if links else W - x) / (W * 0.62)) ** 1.4)) for x in range(W)]
    img = Image.composite(Image.new("RGB", (W, H), "black"), img, v.resize((W, H)))
    img = img.convert("RGBA"); text_bild(img, zeilen, links)
    if pfeil: pfeil_malen(img, pfeil)
    img = img.convert("RGB"); img.save(ziel, "JPEG", quality=92, optimize=True)
    import os; kb = os.path.getsize(ziel) // 1024; assert kb < 2000, f"{kb} KB – zu groß für YouTube"
    print(f"{ziel}: {W}×{H}, {kb} KB")


if __name__ == "__main__":
    main(sys.argv[1:])
