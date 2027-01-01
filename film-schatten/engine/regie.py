"""Regie: Zeitplan nach der Stimme, Kameraeinstellungen mit Schnitten, Rendern Bild für Bild."""
import json, math, os, sys, time, traceback
import bpy
from mathutils import Vector
from .basis import *
from . import basis as B, nach

HIER = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, HIER)
import drehtext

SZENEN = {}


def szene(*nummern, **opt):
    """@szene(1) def s(z): ...  baut die Szene zu einem Satz und gibt pose(t) zurück."""
    def d(fn):
        for n in nummern: SZENEN[n] = (fn, opt)
        return fn
    return d


# ------------------------------------------------------------ Zeitplan
def satzzeiten(text, dauer):
    """Geschätzte Startzeit jedes Teilsatzes (an . ? ! : getrennt), solange keine Messung vorliegt."""
    import re
    teile = [x for x in re.split(r'(?<=[.?!:])[“"]?\s+', text) if x.strip()]; g = [drehtext.schaetzung(x) + .16 for x in teile]; su = sum(g); t = 0; out = []
    for x in g: out.append(round(t, 3)); t += x / su * dauer
    return out


def zeitplan():
    """Liste (nr, von, bis, Sprechbeginn, Teilsatzstarts). Nimmt ton/zeiten.json, wenn es die Stimme schon gibt."""
    p = os.path.join(HIER, 'ton', 'zeiten.json'); z = json.load(open(p)) if os.path.exists(p) else {}
    t, plan = 0.0, []
    for nr, (text, pause) in drehtext.T.items():
        e = z.get(str(nr)); d = e['dauer'] if e else drehtext.schaetzung(text); s = e['saetze'] if e else satzzeiten(text, d)
        plan.append(dict(nr=nr, von=t, bis=t + d + pause, sprich=d, saetze=s, text=text, worte=(e or {}).get('worte'))); t += d + pause
    return plan


class Satz:
    """Alles, was eine Szene über ihren Satz wissen muss, plus die Kameraeinstellungen."""

    def __init__(z, e):
        z.nr, z.d, z.sprich, z.s, z.text = e['nr'], e['bis'] - e['von'], e['sprich'], e['saetze'] + [99] * 12, e['text']; z.einst = []; z.nachher = None; z.worte = e.get('worte')

    def cam(z, ab, ort, ziel, ort2=None, ziel2=None, linse=32, linse2=None, rolle=0., rolle2=None, w=1.0, blende=None, kurve='sanft', bahn=None, schnell=False, fokus=None):
        """Neue Einstellung ab Sekunde ab. bahn(x, t) -> (ort, ziel, rolle) ersetzt die gerade Fahrt."""
        ka = kamera(linse, blende); ka.name = 'K%d' % len(z.einst)
        z.einst.append(dict(ab=ab, ka=ka, ort=ort, ziel=ziel, ort2=ort2 or ort, ziel2=ziel2 or ziel, linse=linse, linse2=linse2 or linse, rolle=rolle, rolle2=rolle if rolle2 is None else rolle2, w=w, kurve=kurve, bahn=bahn, schnell=schnell, fokus=fokus))

    def bei(z, wort, nr=1):
        """Sekunde, in der ein Wort (Teiltext) gesprochen wird. Gemessen, wenn die Stimme da ist, sonst geschätzt."""
        i = -1
        for _ in range(nr): i = z.text.index(wort, i + 1)
        w = len(z.text[:i].split()) if z.text[:i].endswith((' ', '„', '“')) or i == 0 else len(z.text[:i].split()) - 1
        if z.text[:i].endswith('„'): w -= 1
        if z.worte: return z.worte[max(0, min(w, len(z.worte) - 1))]
        g = [.6 + len(x) + (3 if x[-1] in '.?!:“' else 0) for x in z.text.split()]; return z.sprich * sum(g[:w]) / sum(g)

    def aktiv(z, t):
        i = 0
        for k, e in enumerate(z.einst):
            if t >= e['ab'] - 1e-6: i = k
        return i

    def stelle(z, t):
        for k, e in enumerate(z.einst):
            bis = z.einst[k + 1]['ab'] if k + 1 < len(z.einst) else z.d
            x = max(0., min(1., (t - e['ab']) / max(.01, bis - e['ab'])))
            x = {'lin': x, 'sanft': .5 * x + .5 * weich(x), 'weich': weich(x), 'raus': raus(x), 'rein': x * x}[e['kurve']]
            if e['bahn']: o, zi, ro = e['bahn'](x, t)
            else: o, zi, ro = misch(e['ort'], e['ort2'], x), misch(e['ziel'], e['ziel2'], x), misch(e['rolle'], e['rolle2'], x)
            e['ka'].data.lens = misch(float(e['linse']), float(e['linse2']), x); blick(e['ka'], o, zi, ro, t + k * 3.1, e['w'])
            if e['fokus'] is not None and e['ka'].data.dof.use_dof:
                f = e['fokus'](x, t) if callable(e['fokus']) else e['fokus']; e['ka'].data.dof.focus_distance = (Vector(f) - Vector(o)).length

    def schnitte(z): return [e['ab'] for e in z.einst[1:]]


def baue(e, **bild):
    fn, opt = SZENEN[e['nr']]; neu(**bild); z = Satz(e); pose = fn(z) or (lambda t: None)
    if not z.einst: z.cam(0, (0, -16, 4), (0, 0, 3))
    return z, pose


def frei(ka):
    """Abstand bis zum nächsten Gegenstand vor der Linse (Mitte und vier Nebenrichtungen), zum Aufspüren verdeckter Kameras."""
    dg = bpy.context.evaluated_depsgraph_get(); M = ka.matrix_world; o = M.translation; f = 18 / ka.data.lens; w = []
    for x, y in ((0, 0), (-.45, 0), (.45, 0), (0, .4), (0, -.4)):
        d = (M.to_3x3() @ Vector((x * f, y * f * .56, -1))).normalized(); r = bpy.context.scene.ray_cast(dg, o + d * .03, d); w.append((r[1] - o).length if r[0] else 999)
    return w


def _ein(z, pose, t, ziel, roh=None):
    """Ein Bild ohne Bewegungsunschärfe."""
    sc = bpy.context.scene; pose(t); z.stelle(t); sc.camera = z.einst[z.aktiv(t)]['ka']
    roh = roh or ziel + '.roh.png'; sc.render.filepath = roh; bpy.ops.render.render(write_still=True)
    nach.nachbearbeiten(roh, ziel, **(z.nachher(t) if z.nachher else {})); os.remove(roh)


def standbilder(nummern, ordner, anteile=(.45,), breite=640, proben=8, geraet='AUTO'):
    """Ein kleines Prüfbild pro Einstellung."""
    os.makedirs(ordner, exist_ok=True); plan = {e['nr']: e for e in zeitplan()}
    for nr in nummern:
        if nr not in SZENEN: print('fehlt', nr, flush=True); continue
        t0 = time.time()
        try:
            z, pose = baue(plan[nr], breite=breite, hoehe=breite * 9 // 16, proben=proben, geraet=geraet); tb = time.time() - t0
            for k, e in enumerate(z.einst):
                bis = z.einst[k + 1]['ab'] if k + 1 < len(z.einst) else z.d
                for a in anteile:
                    _ein(z, pose, e['ab'] + (bis - e['ab']) * a, os.path.join(ordner, '%03d_%d%s.png' % (nr, k, '' if len(anteile) == 1 else '_%02d' % (a * 100)))); w = frei(e['ka'])
                    if sorted(w)[1] < 1.1: print('   VERDECKT? %03d_%d  Abstände %s' % (nr, k, ' '.join('%.1f' % x for x in w)), flush=True)
            print('%03d  %d Einst.  Bau %.1fs  gesamt %.1fs' % (nr, len(z.einst), tb, time.time() - t0), flush=True)
        except Exception: print('FEHLER', nr, traceback.format_exc()[-900:], flush=True)


def rendern(nummern, ordner, breite=1280, proben=24, geraet='AUTO', fps=24, endung='.png'):
    """Rendert alle Bilder der Sätze. Vorhandene Bilder bleiben, ein Abbruch kostet also nichts."""
    os.makedirs(ordner, exist_ok=True); B.FPS = fps
    for e in zeitplan():
        if e['nr'] not in nummern or e['nr'] not in SZENEN: continue
        bilder = range(math.ceil(e['von'] * fps - 1e-6), math.ceil(e['bis'] * fps - 1e-6)); pfad = lambda f: os.path.join(ordner, '%06d%s' % (f, endung))
        offen = [f for f in bilder if not os.path.exists(pfad(f))]
        if not offen: continue
        z, pose = baue(e, breite=breite, hoehe=breite * 9 // 16, proben=proben, geraet=geraet); sc = bpy.context.scene; sc.render.fps = fps; t0 = time.time()
        zeit = lambda f: f / fps - e['von']
        gebacken = any(x['schnell'] for x in z.einst)
        if gebacken:
            letzte = [max(f for f in bilder if zeit(f) < ab - 1e-6) for ab in z.schnitte() if zeit(bilder[0]) < ab - 1e-6]
            backen(lambda f: (pose(zeit(f)), z.stelle(zeit(f))), bilder, letzte)
        for i, f in enumerate(offen):
            t = zeit(f); k = z.aktiv(t); roh = os.path.join(ordner, 'roh_%d_%d.png' % (os.getpid(), f))
            if gebacken:
                sc.frame_set(f); sc.camera = z.einst[k]['ka']; sc.render.use_motion_blur = z.einst[k]['schnell']; sc.render.filepath = roh; bpy.ops.render.render(write_still=True)
                tmp = pfad(f) + '.tmp.png'; nach.nachbearbeiten(roh, tmp, **(z.nachher(t) if z.nachher else {})); os.remove(roh)
            else: tmp = pfad(f) + '.tmp.png'; _ein(z, pose, t, tmp, roh)
            os.replace(tmp, pfad(f))
            if i % 12 == 0: print('Satz %d  Bild %d/%d  %.1f s/Bild' % (e['nr'], i + 1, len(offen), (time.time() - t0) / (i + 1)), flush=True)


def kontaktbogen(ordner, ziel, muster=None, spalten=4, breite=480):
    from PIL import Image, ImageDraw
    n = sorted(x for x in os.listdir(ordner) if x.endswith('.png') and (muster is None or muster(x))); h = breite * 9 // 16
    im = Image.new('RGB', (spalten * breite, ((len(n) + spalten - 1) // spalten) * h)); d = ImageDraw.Draw(im)
    for i, x in enumerate(n):
        b = Image.open(os.path.join(ordner, x)).convert('RGB').resize((breite, h), Image.LANCZOS); p = (i % spalten * breite, i // spalten * h); im.paste(b, p); d.rectangle([p[0], p[1], p[0] + 50, p[1] + 14], fill=(0, 0, 0)); d.text((p[0] + 3, p[1] + 1), x[:-4], fill=(255, 220, 90))
    im.save(ziel, quality=90)
