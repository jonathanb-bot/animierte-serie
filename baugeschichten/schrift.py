"""Untertitel und große Zahlen über ein fertiges Bildvideo legen (Modellvideos: Schrift kommt erst hier dazu, nicht in Blender).

    python3 baugeschichten/schrift.py <folge> <bilder.mp4> <ziel.mp4> [ton.flac]
    python3 baugeschichten/schrift.py <folge> --bild 12.4 <bild.png> <ziel.png>       (ein einzelnes Bild prüfen)
    python3 baugeschichten/schrift.py <folge> --liste                                   (alle Untertitel mit Zeiten)

Je Folge ein Ordner mit stimme/stimme.json (Wortzeiten, auch wenn das Video ohne Stimme erscheint) und schrift.json:
    {"stil": "mitte" | "gross", "karten": [{"zeile": 1, "wort": "200.000", "bis": 1.6, "zahl": "200.000", "text": "TONNEN", "y": 0.2}, …]}
„mitte“ = 1–3 Wörter weiß in der Bildmitte (Vorbild „Tencent Helix“), „gross“ = Großbuchstaben unten + gelbe Zahlen oben (Vorbild @stherline350).
Dazu „knopf“: {"zeile": 16, "auf": "folg", "druck": "sonst", "y": 0.32} = Knopf FOLGEN springt beim Wort „folg“ auf und wird bei „sonst“ zu GEFOLGT.
Farben: Der iMac schreibt BT.601 ohne Kennung; hier wird genau gelesen und als BT.709 gespeichert. Ton wird nur verpackt (#41).
"""
from __future__ import annotations
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = Path(__file__).resolve().parent
B, H, FPS = 1080, 1920, 30
STILE = {
    "mitte": dict(schrift="Poppins-Bold.ttf", groesse=66, y=0.5, gross=False, rand=5, randfarbe=(20, 26, 34, 215), schatten=9, sperrung=1.5, zeichen=17, woerter=3),
    "gross": dict(schrift="Montserrat-Black.ttf", groesse=80, y=0.70, gross=True, rand=11, randfarbe=(0, 0, 0, 255), schatten=5, sperrung=0.0, zeichen=15, woerter=2),
}


def ordner(folge):
    if os.path.exists(os.path.join(folge, "schrift.json")):
        return Path(folge)
    folge = {"elphi": "elbphilharmonie", "zebra": "zebraschiff"}.get(folge, folge)
    d = [p for p in HIER.glob("folge*-*") if p.name.endswith(folge)]
    assert d, "Folge nicht gefunden: " + folge
    return d[0]


def binden(woerter):
    """Zahl und Einheit gehören zusammen („16.800 Tonnen“, „99 Meter 50“): zu einem Stück verbinden."""
    out, i = [], 0
    while i < len(woerter):
        a, b, w = woerter[i]
        j = i
        if w[0].isdigit() and w[-1] not in ".,!?:;" and i + 1 < len(woerter) and len(woerter[i + 1][2]) <= 10:
            j = i + 1
            if w.isdigit() and woerter[j][2] == "Meter" and j + 1 < len(woerter) and woerter[j + 1][2].isdigit():
                j += 1
        out.append((a, woerter[j][1], " ".join(x[2] for x in woerter[i:j + 1])))
        i = j + 1
    return out


def stuecke(stimme, st):
    """Untertitel: [(start, ende, text)] aus den Wortzeiten."""
    out = []
    for z in stimme["zeilen"]:
        cur = []
        W = binden(z["woerter"])
        for k, (a, b, w) in enumerate(W):
            cur.append((z["start"] + a, z["start"] + b, w))
            naechst = W[k + 1][2] if k + 1 < len(W) else None
            text = " ".join(x[2] for x in cur)
            ende = w[-1] in ".,!?:;" and w[-1:] != "" or naechst is None
            zu_lang = naechst is not None and (len(cur) >= st["woerter"] or len(text) + 1 + len(naechst) > st["zeichen"])
            if ende or zu_lang:
                out.append([cur[0][0], cur[-1][1], text])
                cur = []
    # sehr kurze Stücke (unter 0,2 s) mit dem nächsten Wort zusammenlegen
    i = 0
    while i < len(out) - 1:
        if out[i + 1][0] - out[i][0] < 0.2 and len(out[i][2]) + len(out[i + 1][2]) + 1 <= st["zeichen"] + 5 and out[i][2][-1] not in ".!?:":
            out[i:i + 2] = [[out[i][0], out[i + 1][1], out[i][2] + " " + out[i + 1][2]]]
        else:
            i += 1
    for i, s in enumerate(out):
        s[0] = max(0.0, s[0] - 0.04)
    for i, s in enumerate(out):
        s[1] = min(s[1] + 0.45, out[i + 1][0]) if i + 1 < len(out) else s[1] + 0.6
    out[0][0] = 0.0                     # erstes Bild (Vorschau) schon mit Text
    return [tuple(s) for s in out]


_f = {}


def schrift(name, g):
    if (name, g) not in _f:
        _f[(name, g)] = ImageFont.truetype(str(HIER / "schriften" / name), g)
    return _f[(name, g)]


def zeile_bild(text, name, g, farbe, rand, randfarbe, schatten, sperrung=0.0, maxb=940):
    """Ein Textbild (RGBA) mit Rand und weichem Schatten; wird kleiner, wenn es zu breit ist."""
    while True:
        f = schrift(name, g)
        br = sum(f.getlength(c) + sperrung for c in text) if sperrung else f.getlength(text)
        if br <= maxb or g < 30:
            break
        g = int(g * min(0.96, maxb / br))
    p = rand + schatten * 3 + 6
    asc, desc = f.getmetrics()
    im = Image.new("RGBA", (int(br) + 2 * p, asc + desc + 2 * p), (0, 0, 0, 0))

    def mal(ziel, versatz, fuell, strich, sf):
        d = ImageDraw.Draw(ziel)
        if sperrung:
            x = p
            for c in text:
                d.text((x, p + versatz), c, font=f, fill=fuell, stroke_width=strich, stroke_fill=sf)
                x += f.getlength(c) + sperrung
        else:
            d.text((p, p + versatz), text, font=f, fill=fuell, stroke_width=strich, stroke_fill=sf)
    if schatten:
        s = Image.new("RGBA", im.size, (0, 0, 0, 0))
        mal(s, schatten * 0.6, (0, 0, 0, 170), rand, (0, 0, 0, 170))
        im = Image.alpha_composite(im, s.filter(ImageFilter.GaussianBlur(schatten)))
    r = Image.new("RGBA", im.size, (0, 0, 0, 0))
    mal(r, 0, randfarbe, rand, randfarbe)
    im = Image.alpha_composite(im, r)
    v = Image.new("RGBA", im.size, (0, 0, 0, 0))
    mal(v, 0, farbe, 0, None)
    return Image.alpha_composite(im, v)


def karte_bild(k):
    """Große Karte: Zahl gelb mit schwarzem Rand, darunter weiß die Einheit; leicht gedreht."""
    teile = []
    if k.get("zahl"):
        teile.append(zeile_bild(k["zahl"], "Montserrat-Black.ttf", k.get("groesse", 172), (255, 211, 33, 255), 15, (0, 0, 0, 255), 6))
    if k.get("text"):
        teile.append(zeile_bild(k["text"], "Montserrat-Black.ttf", k.get("textgroesse", 88), (255, 255, 255, 255), 12, (0, 0, 0, 255), 5))
    b, y, h = max(t.size[0] for t in teile), 0, 0
    lagen = []
    for i, t in enumerate(teile):
        if i:
            y -= int(0.33 * teile[i - 1].size[1] * 0.62)
        lagen.append((t, y))
        y += t.size[1]
    im = Image.new("RGBA", (b, y), (0, 0, 0, 0))
    for t, yy in lagen:
        im.alpha_composite(t, ((b - t.size[0]) // 2, yy))
    return im.rotate(k.get("dreh", -2.0), expand=True, resample=Image.BICUBIC)


def knopf_bild(wort, farbe, schriftfarbe, haken=False):
    """Knopf für „folg mir“ (gleiches Aussehen wie in den Figuren-Folgen, figuren2d.knopf): runde Ecken, dunkler Rand, weicher Schatten."""
    f = schrift("Poppins-Bold.ttf", 74)
    b = int(f.getlength(wort)) + (110 if haken else 0) + 120
    h, p, ss = 142, 34, 3
    im = Image.new("RGBA", ((b + 2 * p) * ss, (h + 2 * p) * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    kasten = [p * ss, p * ss, (p + b) * ss, (p + h) * ss]
    s = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle([kasten[0], kasten[1] + 10 * ss, kasten[2], kasten[3] + 10 * ss], 38 * ss, fill=(0, 0, 0, 120))
    im = Image.alpha_composite(im, s.filter(ImageFilter.GaussianBlur(9 * ss)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(kasten, 38 * ss, fill=farbe, outline=(26, 20, 22, 255), width=9 * ss)
    im = im.resize((b + 2 * p, h + 2 * p), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    d.text((p + b / 2 - (52 if haken else 0), p + h / 2 + 2), wort, font=f, fill=schriftfarbe, anchor="mm")
    if haken:
        x, y = p + b - 118, p + h / 2
        d.line([(x, y), (x + 24, y + 26), (x + 66, y - 28)], fill=schriftfarbe, width=15, joint="curve")
        for q in ((x, y), (x + 66, y - 28)):
            d.ellipse([q[0] - 7, q[1] - 7, q[0] + 7, q[1] + 7], fill=schriftfarbe)
    return im


def feder(u):
    u = max(0.0, min(1.0, u))
    return 1 + 2.9 * (u - 1) ** 3 + 1.9 * (u - 1) ** 2


class Ebene:
    """Alle Schriftbilder einer Folge; auf(bild, t) legt sie auf ein RGB-Feld."""

    def __init__(self, folge):
        o = ordner(folge)
        self.stimme = json.load(open(o / "stimme" / "stimme.json"))
        self.plan = json.load(open(o / "schrift.json"))
        st = self.st = dict(STILE[self.plan.get("stil", "mitte")], **self.plan.get("anders", {}))
        self.ut = []
        for a, b, t in stuecke(self.stimme, st):
            s = t.upper().replace("ß", "SS") if st["gross"] else t
            im = zeile_bild(s, st["schrift"], st["groesse"], (255, 255, 255, 255), st["rand"], st["randfarbe"], st["schatten"], st["sperrung"])
            self.ut.append((a, b, np.asarray(im).astype(np.float32) / 255, t))
        self.karten = []
        for k in self.plan.get("karten", []):
            z = self.stimme["zeilen"][k["zeile"] - 1]
            t0 = next(z["start"] + a for a, b, w in z["woerter"] if w.lower().startswith(k["wort"].lower())) + k.get("dazu", 0.0) - 0.05
            t1 = t0 + k["bis"]
            self.karten.append((t0, t1, karte_bild(k), k))

        self.knopf = None
        if self.plan.get("knopf"):          # {"zeile": 16, "auf": "folg", "druck": "sonst", "y": 0.32}
            k = self.plan["knopf"]
            z = self.stimme["zeilen"][k["zeile"] - 1]
            t0, t1 = (next(z["start"] + a for a, b, w in z["woerter"] if w.lower().startswith(k[n].lower())) for n in ("auf", "druck"))
            self.knopf = (t0 - 0.05, t1 + 0.05, knopf_bild("FOLGEN", (239, 47, 79, 255), (255, 255, 255, 255)), knopf_bild("GEFOLGT", (240, 242, 244, 255), (42, 42, 48, 255), True), k)

    def auf(self, bild, t):
        """bild: float32 (H, B, 3) 0…1, wird verändert."""
        def lege(a, cx, cy):
            h, b = a.shape[:2]
            x0, y0 = int(round(cx - b / 2)), int(round(cy - h / 2))
            u0, v0 = max(0, -x0), max(0, -y0)
            u1, v1 = min(b, B - x0), min(h, H - y0)
            if u1 <= u0 or v1 <= v0:
                return
            q = a[v0:v1, u0:u1]
            z = bild[y0 + v0:y0 + v1, x0 + u0:x0 + u1]
            al = q[..., 3:4]
            z *= 1 - al
            z += q[..., :3] * al
        for t0, t1, im, k in self.karten:
            if t0 <= t < t1:
                s = feder((t - t0) / 0.22) if t < t1 - 0.12 else max(0.0, (t1 - t) / 0.12)
                if s < 0.04:
                    continue
                w = 1.0 + 0.008 * math.sin(t * 5)
                g = im.resize((max(2, int(im.size[0] * s * w)), max(2, int(im.size[1] * s * w))), Image.BICUBIC)
                lege(np.asarray(g).astype(np.float32) / 255, B * k.get("x", 0.5), H * k.get("y", 0.2))
        if self.knopf and t >= self.knopf[0]:
            t0, t1, i1, i2, k = self.knopf
            im = i1 if t < t1 else i2
            s = max(0.04, feder((t - t0) / 0.24)) * (1 - 0.16 * max(0.0, 1 - abs(t - t1) / 0.13)) * k.get("gross", 1.0)
            g = im.resize((max(2, int(im.size[0] * s)), max(2, int(im.size[1] * s))), Image.BICUBIC)
            lege(np.asarray(g).astype(np.float32) / 255, B * k.get("x", 0.5), H * k.get("y", 0.3))
        for a, b, im, _ in self.ut:
            if a <= t < b:
                lege(im, B / 2, H * self.st["y"])
                break
        return bild


def video(folge, quelle, ziel, ton=None, von=None, bis=None):
    E = Ebene(folge)
    n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", quelle], capture_output=True, text=True).stdout.strip().strip(","))
    kern = 4
    teile = [(n * i // kern, n * (i + 1) // kern) for i in range(kern)]
    if os.environ.get("TEIL") is None:       # vier Abschnitte gleichzeitig, danach verlustfrei aneinander
        import tempfile
        tmp = tempfile.mkdtemp()
        ps = [subprocess.Popen([sys.executable, __file__, folge, quelle, "%s/t%d.mkv" % (tmp, i)], env=dict(os.environ, TEIL="%d,%d" % t)) for i, t in enumerate(teile)]
        assert all(p.wait() == 0 for p in ps), "Abschnitt fehlgeschlagen"
        open(tmp + "/l.txt", "w").write("".join("file '%s/t%d.mkv'\n" % (tmp, i) for i in range(kern)))
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", tmp + "/l.txt"] + (["-i", ton] if ton else [])
        cmd += ["-map", "0:v"] + (["-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-ar", "48000"] if ton else [])
        cmd += ["-c:v", "libx264", "-preset", "slow", "-crf", "17", "-maxrate", "12M", "-bufsize", "24M", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30",
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart", ziel]
        subprocess.run(cmd, check=True)
        return
    a, b = map(int, os.environ["TEIL"].split(","))
    matrix = os.environ.get("QUELLMATRIX", "bt601")
    lies = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", "%.4f" % max(0, (a - 0.5) / FPS), "-i", quelle, "-frames:v", str(b - a),
                             "-vf", "scale=%d:%d:in_color_matrix=%s:in_range=tv:out_range=pc:flags=bicubic+accurate_rnd+full_chroma_int+full_chroma_inp,format=rgb24" % (B, H, matrix),
                             "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    schreib = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (B, H), "-r", str(FPS), "-i", "-",
                                "-vf", "scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int+full_chroma_inp,format=yuv420p",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "6", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", ziel], stdin=subprocess.PIPE)
    for i in range(a, b):
        roh = lies.stdout.read(B * H * 3)
        if len(roh) < B * H * 3:
            print("Bild %d fehlt" % i)
            break
        bild = np.frombuffer(roh, np.uint8).reshape(H, B, 3).astype(np.float32) / 255
        E.auf(bild, i / FPS)
        schreib.stdin.write((np.clip(bild, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
    schreib.stdin.close()
    lies.wait()
    assert schreib.wait() == 0


if __name__ == "__main__":
    folge = sys.argv[1]
    if sys.argv[2] == "--liste":
        E = Ebene(folge)
        for a, b, _, t in E.ut:
            print("%6.2f–%6.2f  %.2f s  %s" % (a, b, b - a, t))
        for t0, t1, _, k in E.karten:
            print("Karte %6.2f–%6.2f  %s %s" % (t0, t1, k.get("zahl", ""), k.get("text", "")))
    elif sys.argv[2] == "--bild":
        t, q, z = float(sys.argv[3]), sys.argv[4], sys.argv[5]
        bild = np.asarray(Image.open(q).convert("RGB").resize((B, H), Image.LANCZOS)).astype(np.float32) / 255
        Image.fromarray((np.clip(Ebene(folge).auf(bild.copy(), t), 0, 1) * 255 + 0.5).astype(np.uint8)).save(z)
    else:
        video(folge, sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
