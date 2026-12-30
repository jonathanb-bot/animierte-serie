"""Untertitel und große Zahlen über ein fertiges Bildvideo legen (Modellvideos: Schrift kommt erst hier dazu, nicht in Blender).

    python3 baugeschichten/schrift.py <folge> <bilder.mp4> <ziel.mp4> [ton.flac]
    python3 baugeschichten/schrift.py <folge> --bild 12.4 <bild.png> <ziel.png>       (ein einzelnes Bild prüfen)
    python3 baugeschichten/schrift.py <folge> --liste                                   (alle Untertitel mit Zeiten)

Je Folge ein Ordner mit stimme/stimme.json (Wortzeiten, auch wenn das Video ohne Stimme erscheint) und schrift.json:
    {"stil": "mitte" | "gross", "karten": [{"zeile": 1, "wort": "200.000", "worte": 2, "zahl": "200.000", "text": "TONNEN"}, …]}
Eine Karte ersetzt „worte“ Wörter im Untertitel: Das Einheiten-Wort steht genau in der Untertitel-Zeile, die Zahl groß und gelb direkt darüber
(nie dieselben Wörter zweimal im Bild; das haben drei Jury-Prüfer bemängelt, 30.12.). Mit „y“ sitzt die Karte woanders, „bis“ = Karte zusätzlich zum Untertitel.
„mitte“ = 1–3 Wörter weiß im unteren Drittel (Vorbild „Tencent Helix“; genau in der Mitte verdeckten sie die Bildwitze, Jury 30.12.), „gross“ = Großbuchstaben unten + gelbe Zahlen oben (Vorbild @stherline350).
„hoehen“: {"16": 0.5, "13:kassierst": 0.5} = andere Höhe für die Untertitel einer Zeile (oder erst ab einem Wort); „ersetzen“: {"99 Meter 50": "99,50 Meter"} = Lesetext statt Sprechtext.
Dazu „knopf“: {"zeile": 16, "auf": "folg", "druck": "bauen", "y": 0.32} = Knopf FOLGEN springt beim Wort „folg“ auf und wird nach dem Wort „druck“ zu GEFOLGT.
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
    "mitte": dict(schrift="Poppins-Bold.ttf", groesse=68, y=0.69, gross=False, rand=5, randfarbe=(20, 26, 34, 215), schatten=9, sperrung=1.5, zeichen=17, woerter=3),
    "gross": dict(schrift="Montserrat-Black.ttf", groesse=80, y=0.70, gross=True, rand=11, randfarbe=(0, 0, 0, 255), schatten=5, sperrung=0.0, zeichen=15, woerter=2),
}


def ordner(folge):
    if os.path.exists(os.path.join(folge, "schrift.json")):
        return Path(folge)
    folge = {"elphi": "elbphilharmonie", "zebra": "zebraschiff"}.get(folge, folge)
    d = [p for p in HIER.glob("folge*-*") if p.name.endswith(folge)]
    assert d, "Folge nicht gefunden: " + folge
    return d[0]


FEST = {("erst", "mal"), ("noch", "mal"), ("auch", "noch"), ("so", "viel"), ("falsch", "rum")}          # diese Paare nie trennen


def binden(woerter):
    """Zahl und Einheit gehören zusammen („16.800 Tonnen“, „99 Meter 50“): zu einem Stück verbinden."""
    out, i = [], 0
    while i < len(woerter):
        a, b, w = woerter[i]
        j = i
        if w[0].isdigit() and w[-1] not in ".,!?:;" and i + 1 < len(woerter) and len(woerter[i + 1][2]) <= 12:
            j = i + 1
            if w.isdigit() and woerter[j][2] == "Meter" and j + 1 < len(woerter) and woerter[j + 1][2].isdigit():
                j += 1
        elif i + 1 < len(woerter) and (w.lower(), woerter[i + 1][2].lower().strip(",.!?")) in FEST:
            j = i + 1
        out.append((a, woerter[j][1], " ".join(x[2] for x in woerter[i:j + 1])))
        i = j + 1
    return out


# Mit diesen Wörtern soll kein Untertitel aufhören („Haus im / Haus“): sie gehören zum nächsten Stück
OFFEN = set("der die das den dem des ein eine einen einem einer im in am an auf aus bei mit und oder als wie zu zum zur dass so von vom für nur nicht wegen dein deine deinen dir mir es sie er man "
            "kein keine jede jeder also denn doch noch mal erst ganz gerade soll ist hat wird sind zwei drei vier fünf sechs sieben acht neun zehn zwölf".split())
# Diese Wörter fangen lieber ein neues Stück an („und nennst sie“ statt „hin und nennst“)
VORN = set("und aber dass weil wie damit sonst bis dabei während sondern oder doch".split())


def lesezeit(out, schieben=0.3):
    """Videos ohne Stimme: Jedes Stück steht so lange, dass man es lesen kann (0,2 s + 0,026 s je Zeichen). Kurze Stücke borgen Zeit bei den
    Nachbarn, die genug haben; kein Anfang wandert mehr als „schieben“ Sekunden vom Wort weg (das Bild bleibt also passend)."""
    n = len(out)
    an = [s[0] for s in out] + [out[-1][1] + 0.6]
    t = list(an)
    noetig = [1.0 if s[2][0] == "\x01" else min(1.0, 0.2 + 0.026 * len(s[2])) for s in out]
    for _ in range(400):
        for i in range(n):
            fehlt = noetig[i] - (t[i + 1] - t[i])
            if fehlt <= 0.002:
                continue
            links = (t[i] - t[i - 1]) - noetig[i - 1] if i > 0 else 0.0
            rechts = (t[i + 2] - t[i + 1]) - noetig[i + 1] if i + 2 <= n else 0.0
            gl, gr = max(0.02, links), max(0.02, rechts)
            if i > 0:
                t[i] = max(an[i] - schieben, t[i] - 0.5 * fehlt * gl / (gl + gr))
            if i + 1 < n:
                t[i + 1] = min(an[i + 1] + schieben, t[i + 1] + 0.5 * fehlt * gr / (gl + gr))
    for i, s in enumerate(out):
        ende = t[i + 1] if i + 1 < n else s[1]
        s[0], s[1] = t[i], min(s[1] + max(0.0, t[i + 1] - an[i + 1]), ende) if i + 1 < n else s[1]


def karten_woerter(nr, woerter, karten):
    """Wörter, die eine Karte zeigt, werden zu einem einzigen Stück „\x01<Nummer der Karte>“."""
    for i, k in enumerate(karten):
        if k["zeile"] != nr + 1 or not k.get("worte"):
            continue
        a = next(j for j, w in enumerate(woerter) if w[2].lower().startswith(k["wort"].lower()))
        b = a + k["worte"] - 1
        woerter = woerter[:a] + [(woerter[a][0], woerter[b][1], "\x01%d" % i)] + woerter[b + 1:]
    return woerter


def stuecke(stimme, st, ruhig=False, karten=()):
    """Untertitel: [(start, ende, text)] aus den Wortzeiten. Je Zeile die beste Aufteilung (kleinste Kosten): Satzzeichen trennen immer, Sinn bleibt
    zusammen, kein Stück hört auf „im“, „die“, „wie“ auf, keins ist kürzer als rund 0,3 s."""
    out = []
    for nr, z in enumerate(stimme["zeilen"]):
        W = binden(karten_woerter(nr, [tuple(w) for w in z["woerter"]], karten))
        n = len(W)
        nach = z["start"] + W[-1][1] + 0.3
        an = [z["start"] + w[0] for w in W] + [nach]

        def kosten(i, j):          # Stück aus W[i:j]
            text = " ".join(w[2] for w in W[i:j])
            zahl = j - i
            if zahl > 1 and any(w[2][0] == "\x01" for w in W[i:j]):
                return None
            if zahl > 1 and (len(text) > st["zeichen"] + 4 or zahl > st["woerter"] + 1):
                return None
            k = 3.0 + (1.0 if zahl > st["woerter"] else 0.0) + (max(0, len(text) - st["zeichen"]) if zahl > 1 else 0)      # etwas länger geht, wird dann kleiner gesetzt
            k += sum(4.0 for w in W[i + 1:j] if w[2].lower() in VORN)
            for w in W[i:j - 1]:
                if w[2][-1] in ".!?:":
                    return None
                if w[2][-1] in ",;":
                    k += 9.0
            letzt = W[j - 1][2]
            if j < n and letzt[-1] not in ".,!?:;" and letzt.lower() in OFFEN:
                k += 6.5
            d = an[j] - an[i]
            k += (12.0 if d < 0.2 else 5.0 if d < 0.3 else 1.5 if d < 0.38 else 0.0) * (0.5 if ruhig else 1.0)      # ohne Stimme gleicht lesezeit() das aus
            if len(text) < 5 and letzt[-1] not in ".!?:" and letzt[0] != "\x01":
                k += 1.5
            return k
        best = [0.0] + [None] * n
        weg = [0] * (n + 1)
        for j in range(1, n + 1):
            for i in range(max(0, j - st["woerter"] - 1), j):
                if best[i] is None:
                    continue
                k = kosten(i, j)
                if k is not None and (best[j] is None or best[i] + k < best[j]):
                    best[j], weg[j] = best[i] + k, i
        teile, j = [], n
        while j > 0:
            teile.append((weg[j], j))
            j = weg[j]
        for i, j in reversed(teile):
            out.append([z["start"] + W[i][0], z["start"] + W[j - 1][1], " ".join(w[2] for w in W[i:j])])
    for i, s in enumerate(out):
        s[0] = max(0.0, s[0] - 0.04)
    if ruhig:
        lesezeit(out)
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
    unten = lagen[-1][1] + lagen[-1][0].size[1] / 2 - y / 2          # Abstand der untersten Zeile von der Bildmitte
    return im.rotate(k.get("dreh", -2.0), expand=True, resample=Image.BICUBIC), unten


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
        self.ut, self.karten, karten = [], [], self.plan.get("karten", [])
        zy = []                       # {"16": 0.5, "13:kassierst": 0.5}: Zeile 16 höher, Zeile 13 erst ab dem Wort „kassierst“
        for k, v in self.plan.get("hoehen", {}).items():
            nr, _, wort = k.partition(":")
            z = self.stimme["zeilen"][int(nr) - 1]
            zy.append((int(nr), next(z["start"] + a for a, b, w in z["woerter"] if w.lower().startswith(wort.lower())) - 0.35 if wort else -1.0, v))
        for a, b, t in stuecke(self.stimme, st, ruhig=self.plan.get("ohne_stimme", True), karten=karten):
            if t[0] == "\x01":
                k = karten[int(t[1:])]
                im, unten = karte_bild(k)
                self.karten.append((a, b, im, dict(k, mitte=k["y"] if "y" in k else st["y"] - unten / H + k.get("runter", 0.0))))
                continue
            for alt, neu in self.plan.get("ersetzen", {}).items():       # Lesetext statt Sprechtext („99,50 Meter“ statt „99 Meter 50“)
                t = t.replace(alt, neu)
            nr = max((i for i, z in enumerate(self.stimme["zeilen"]) if z["start"] <= (a + b) / 2), default=0) + 1
            s = t.upper().replace("ß", "SS") if st["gross"] else t
            im = zeile_bild(s, st["schrift"], st["groesse"], (255, 255, 255, 255), st["rand"], st["randfarbe"], st["schatten"], st["sperrung"])
            self.ut.append((a, b, np.asarray(im).astype(np.float32) / 255, t, next((v for n_, ab, v in reversed(zy) if n_ == nr and a >= ab), st["y"])))
        for k in karten:
            if k.get("worte"):
                continue
            z = self.stimme["zeilen"][k["zeile"] - 1]
            t0 = next(z["start"] + a for a, b, w in z["woerter"] if w.lower().startswith(k["wort"].lower())) + k.get("dazu", 0.0) - 0.05
            t1 = t0 + k["bis"]
            self.karten.append((t0, t1, karte_bild(k)[0], dict(k, mitte=k.get("y", 0.2))))

        self.knopf = None
        if self.plan.get("knopf"):          # {"zeile": 16, "auf": "folg", "druck": "sonst", "y": 0.32}
            k = self.plan["knopf"]
            z = self.stimme["zeilen"][k["zeile"] - 1]
            t0 = next(z["start"] + a for a, b, w in z["woerter"] if w.lower().startswith(k["auf"].lower()))
            t1 = next(z["start"] + b for a, b, w in z["woerter"] if w.lower().startswith(k["druck"].lower())) + 0.05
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
                aus = 0.07 if k.get("worte") else 0.12          # Karte im Untertitel macht schnell Platz für das nächste Wort
                s = feder((t - t0) / 0.22) if t < t1 - aus else max(0.0, (t1 - t) / aus)
                if s < 0.04:
                    continue
                w = 1.0 + 0.008 * math.sin(t * 5)
                g = im.resize((max(2, int(im.size[0] * s * w)), max(2, int(im.size[1] * s * w))), Image.BICUBIC)
                lege(np.asarray(g).astype(np.float32) / 255, B * k.get("x", 0.5), H * k["mitte"])
        if self.knopf and t >= self.knopf[0]:
            t0, t1, i1, i2, k = self.knopf
            im = i1 if t < t1 else i2
            s = max(0.04, feder((t - t0) / 0.24)) * (1 - 0.16 * max(0.0, 1 - abs(t - t1) / 0.13)) * k.get("gross", 1.0)
            g = im.resize((max(2, int(im.size[0] * s)), max(2, int(im.size[1] * s))), Image.BICUBIC)
            lege(np.asarray(g).astype(np.float32) / 255, B * k.get("x", 0.5), H * k.get("y", 0.3))
        for a, b, im, _, y in self.ut:
            if a <= t < b:
                lege(im, B / 2, H * y)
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
        for a, b, _, t, _ in E.ut:
            print("%6.2f–%6.2f  %.2f s  %s" % (a, b, b - a, t))
        for t0, t1, _, k in E.karten:
            print("Karte %6.2f–%6.2f  %s %s" % (t0, t1, k.get("zahl", ""), k.get("text", "")))
    elif sys.argv[2] == "--bild":
        t, q, z = float(sys.argv[3]), sys.argv[4], sys.argv[5]
        bild = np.asarray(Image.open(q).convert("RGB").resize((B, H), Image.LANCZOS)).astype(np.float32) / 255
        Image.fromarray((np.clip(Ebene(folge).auf(bild.copy(), t), 0, 1) * 255 + 0.5).astype(np.uint8)).save(z)
    else:
        video(folge, sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
