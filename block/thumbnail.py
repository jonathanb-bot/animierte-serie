"""YouTube-Thumbnail für die langen Videos (Jonathan 16.12.: „immer bei den langen Videos ein Thumbnail hinzufügen, was interessant und
spannend ist und dazu passt“). Nimmt ein Rohbild aus thumbnail.cjs (3D-Bild ohne Untertitel) und macht daraus ein klickstarkes Thumbnail:
kräftigere Farben und Kontrast, dunkler Verlauf hinter dem Text, 1–2 Zeilen großer Text (Inter Display Black, gelb/weiß mit dickem
schwarzem Rand), optional ein roter Pfeil auf das Wichtigste. 1280×720 JPEG unter 2 MB (YouTube-Grenze).

    python3 block/thumbnail.py <rohbild.png> <ziel.jpg> "ZEILE 1" ["ZEILE 2"] [--pfeil x,y] [--links]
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


def main(a):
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
    if pfeil:   # roter Pfeil mit weißem Rand, zeigt auf (x, y)
        d = ImageDraw.Draw(img); x, y = pfeil; sx = -1 if x > W / 2 else 1
        pts = [(x, y), (x + sx * 70, y - 60), (x + sx * 70, y - 28), (x + sx * 190, y - 28), (x + sx * 190, y + 28), (x + sx * 70, y + 28), (x + sx * 70, y + 60)]
        d.polygon(pts, fill="#e8242a", outline="#ffffff", width=7)
    img = img.convert("RGB"); img.save(ziel, "JPEG", quality=92, optimize=True)
    import os; kb = os.path.getsize(ziel) // 1024; assert kb < 2000, f"{kb} KB – zu groß für YouTube"
    print(f"{ziel}: {W}×{H}, {kb} KB")


if __name__ == "__main__":
    main(sys.argv[1:])
