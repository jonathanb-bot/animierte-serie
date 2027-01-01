"""Regie: Zeitplan nach der Stimme, Kameraeinstellungen mit Schnitten, Rendern Bild für Bild."""
import json, math, os, sys, time, traceback
import bpy, numpy as np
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
from zeitplan import zeitplan, satzzeiten, bei as _bei, FPS


class Satz:
    """Alles, was eine Szene über ihren Satz wissen muss, plus die Kameraeinstellungen."""

    def __init__(z, e):
        z.nr, z.d, z.sprich, z.s, z.text = e['nr'], e['bis'] - e['von'], e['sprich'], e['saetze'] + [99] * 12, e['text']; z.einst = []; z.nachher = None; z.worte = e.get('worte'); z.huelle = e.get('huelle'); z.wer = e.get('wer'); z.bilder = e['bilder']

    def cam(z, ab, ort, ziel, ort2=None, ziel2=None, linse=32, linse2=None, rolle=0., rolle2=None, w=1.0, blende=None, kurve='sanft', bahn=None, schnell=False, fokus=None):
        """Neue Einstellung ab Sekunde ab. bahn(x, t) -> (ort, ziel, rolle) ersetzt die gerade Fahrt."""
        ka = kamera(linse, blende); ka.name = 'K%d' % len(z.einst)
        z.einst.append(dict(ab=ab, ka=ka, ort=ort, ziel=ziel, ort2=ort2 or ort, ziel2=ziel2 or ziel, linse=linse, linse2=linse2 or linse, rolle=rolle, rolle2=rolle if rolle2 is None else rolle2, w=w, kurve=kurve, bahn=bahn, schnell=schnell, fokus=fokus))

    def bei(z, wort, nr=1):
        """Sekunde, in der ein Wort (Teiltext) gesprochen wird. Gemessen, wenn die Stimme da ist, sonst geschätzt."""
        return _bei(dict(text=z.text, worte=z.worte, sprich=z.sprich), wort, nr)

    def laut(z, t):
        """Lautstärke der Stimme 0..1 in Sekunde t (gemessen, sonst im Silbentakt geschätzt)."""
        if not 0 <= t < z.sprich: return 0.
        if z.huelle: i = t * 24; k = int(i); a = z.huelle[min(k, len(z.huelle) - 1)]; b = z.huelle[min(k + 1, len(z.huelle) - 1)]; return a + (b - a) * (i - k)
        return max(0., .55 + .55 * math.sin(t * 27) * math.cos(t * 9.1 + 1)) if z.text else 0.

    def mund(z, t, zu='strich', laut_=False, ruhig=False, von=0., bis=99.):
        """Mundbild zur Stimme: f.mimik('genervt', z.mund(t)). laut_=True für Schreien, ruhig=True für kleine, unbeteiligte Mundbewegungen (Kael)."""
        t = math.floor(t * 12) / 12 + .03; x = z.laut(t) if von <= t < bis else 0.; k = int(t * 12) * 7919 % 5
        if x < .14: return zu
        if laut_: return 'schrei' if x > .45 else ('a' if k % 2 else 'e')
        if ruhig: return 'klein' if x < .6 else ('o', 'klein', 'e', 'o', 'klein')[k]
        return 'klein' if x < .34 else ('o', 'e', 'a', 'e', 'klein')[k] if x < .72 else ('a', 'e', 'a', 'o', 'a')[k]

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


def _roh(z, pose, t, roh):
    """Ein Rohbild in 16 Bit rendern und als Zahlenfeld zurückgeben."""
    sc = bpy.context.scene; z.jetzt = t; B.zeit_setzen(t); pose(t); z.stelle(t); sc.camera = z.einst[z.aktiv(t)]['ka']
    sc.render.filepath = roh; bpy.ops.render.render(write_still=True); a = nach.laden(roh); os.remove(roh); return a


def _ein(z, pose, t, ziel, roh=None, bild=0, wisch=0):
    """Ein fertiges Bild. wisch = Zahl der Teilbilder für Bewegungsunschärfe (nur schnelle Einstellungen), sonst 0."""
    sc = bpy.context.scene; roh = roh or ziel + '.roh.png'; k = z.aktiv(t); c = sc.cycles; c.seed = SAAT(bild)
    if wisch and z.einst[k]['schnell']:
        ende = (z.einst[k + 1]['ab'] if k + 1 < len(z.einst) else z.d) - 1e-4; alt = c.samples; c.samples = max(4, round(alt * 1.5 / wisch)); su = 0
        for j in range(wisch): c.seed = SAAT(bild) + j; su = su + np.clip(_roh(z, pose, min(ende, t + j / wisch * .5 / FPS), roh), 0, 1) ** 2.2
        a = (su / wisch) ** (1 / 2.2); c.samples = alt
    else: a = _roh(z, pose, t, roh)
    nach.nachbearbeiten(a, ziel, saat=bild, **(z.nachher(t) if z.nachher else {}))


SAAT = lambda bild: bild   # Rauschmuster pro Bild


def standbilder(nummern, ordner, anteile=(.45,), breite=640, proben=8, geraet='AUTO'):
    """Ein kleines Prüfbild pro Einstellung."""
    os.makedirs(ordner, exist_ok=True); plan = {e['nr']: e for e in zeitplan()}; plan.update({n: dict(nr=n, von=0, bis=2., bilder=48, sprich=0., saetze=[0.], text='', worte=[0.], wer=None) for n in range(1, 100)})      # 1–99 sind Proben (szenen/k00.py)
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


def satzordner(ordner, nr): return os.path.join(ordner, '%03d' % nr)


def offen(ordner, e):
    """Bildnummern eines Satzes, die noch fehlen. Hat sich die Länge oder die Sprechzeit geändert, zählt der Satz als neu."""
    d = satzordner(ordner, e['nr']); p = os.path.join(d, 'plan.json'); soll = json.dumps([e['bilder'], [round(x, 3) for x in e['saetze']], [round(x, 3) for x in e['worte'] or []]])
    if os.path.exists(p) and open(p).read() != soll:
        for x in os.listdir(d): os.remove(os.path.join(d, x))
    if not os.path.exists(p): os.makedirs(d, exist_ok=True); open(p, 'w').write(soll)
    da = set(os.listdir(d)); return [i for i in range(e['bilder']) if '%04d.jpg' % i not in da]


def satz_rendern(e, ordner, breite=1280, proben=24, geraet='AUTO', wisch=6, melden=None, nur=None):
    """Rendert alle fehlenden Bilder eines Satzes nach <ordner>/NNN/0000.jpg. Ein Abbruch kostet höchstens ein Bild."""
    fehlt = [i for i in offen(ordner, e) if nur is None or i in nur]
    if not fehlt: return 0
    d = satzordner(ordner, e['nr']); z, pose = baue(e, breite=breite, hoehe=breite * 9 // 16, proben=proben, geraet=geraet); start = round(e['von'] * FPS)
    for k, i in enumerate(fehlt):
        t0 = time.time(); ziel = os.path.join(d, '%04d.jpg' % i); tmp = ziel + '.%d.jpg' % os.getpid(); _ein(z, pose, i / FPS, tmp, bild=start + i, wisch=wisch); os.replace(tmp, ziel)
        if melden: melden(e, k + 1, len(fehlt), time.time() - t0)
    return len(fehlt)


def ablauf(e, ordner, takt=6, breite=320, proben=3, geraet='CPU', spalten=8):
    """Bewegungsprüfung: jedes takt-te Bild eines Satzes klein gerendert und als Streifen gespeichert. Rote Linie = Schnitt, dazu die Zeit im Satz und das gesprochene Wort."""
    from PIL import Image, ImageDraw
    os.makedirs(ordner, exist_ok=True); z, pose = baue(e, breite=breite, hoehe=breite * 9 // 16, proben=proben, geraet=geraet); h = breite * 9 // 16; zeiten = sorted({i / FPS for i in range(0, e['bilder'], takt)} | {min(e['bilder'] - 1, math.ceil(ab * FPS)) / FPS for ab in z.schnitte()} | {(e['bilder'] - 1) / FPS})
    im = Image.new('RGB', (spalten * breite, (len(zeiten) + spalten - 1) // spalten * (h + 16))); d = ImageDraw.Draw(im); k0 = -1; w = e['text'].split(); ws = e['worte'] or [0.] * len(w); tmp = os.path.join(ordner, 'tmp%d.png' % os.getpid())
    for i, t in enumerate(zeiten):
        _ein(z, pose, t, tmp, bild=i); p = (i % spalten * breite, i // spalten * (h + 16)); im.paste(Image.open(tmp), p); k = z.aktiv(t); wort = next((w[j] for j in range(len(w) - 1, -1, -1) if ws[j] <= t + .01), '') if e['worte'] and t <= e['sprich'] else ''
        d.text((p[0] + 4, p[1] + h + 2), '%03d  %.2f s  E%d  %s' % (e['nr'], t, k, wort), fill=(255, 220, 90))
        if k != k0: d.rectangle([p[0], p[1], p[0] + 3, p[1] + h], fill=(255, 40, 40)); k0 = k
    os.remove(tmp); ziel = os.path.join(ordner, '%03d.jpg' % e['nr']); im.save(ziel, quality=88); return ziel


def kontaktbogen(ordner, ziel, muster=None, spalten=4, breite=480):
    from PIL import Image, ImageDraw
    n = sorted(x for x in os.listdir(ordner) if x.endswith('.png') and (muster is None or muster(x))); h = breite * 9 // 16
    im = Image.new('RGB', (spalten * breite, ((len(n) + spalten - 1) // spalten) * h)); d = ImageDraw.Draw(im)
    for i, x in enumerate(n):
        b = Image.open(os.path.join(ordner, x)).convert('RGB').resize((breite, h), Image.LANCZOS); p = (i % spalten * breite, i // spalten * h); im.paste(b, p); d.rectangle([p[0], p[1], p[0] + 50, p[1] + 14], fill=(0, 0, 0)); d.text((p[0] + 3, p[1] + 1), x[:-4], fill=(255, 220, 90))
    im.save(ziel, quality=90)
