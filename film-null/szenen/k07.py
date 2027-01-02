"""Szene 7: Die wahre Kraft (701–726). Höhepunkt des Films im Thronsaal.
Für andere Szenen nützlich: verstreut(sm, u) = Schwerter nach 711 (u=99: liegen still), nachriss(x) = feine Risse in der Luft nach 719, saal(z, …) = gleicher Aufbau mit allen Figuren."""
from szenen.werkzeug import *
from szenen.k06 import klinge, krater, BEWUSSTLOS

K0, MI, FI, LE0 = Vector((0, -42, 0)), Vector((2.9, -46.4, 0)), Vector((-4.2, -51, 0)), Vector((29.5, -42, 0))
M1, M2, KN = Vector((2, -24.5, 0)), Vector((0, -14, 0)), Vector((0, -23.5, 0))        # Malzar beim Schlag, nach dem Sprung, Kael ab 717
FING = K0 + Vector((.90, 1.35, 5.50))                                                # hier halten die zwei Finger der rechten Hand die Klinge (wie 616)
HEFT = K0 + Vector((.25, 13.7, 7.6))                                                # Malzars Griff, rührt sich nicht
ZIEL = K0 + Vector((0, 0, 4.6))
V = lambda x, y, z: Vector((x, y, z))


def freie_sicht(z, pose, sm, r=1.35, nah=2.2):
    """Blendet pro Einstellung die Schwerter aus, die der Kamera im Weg stehen (zwischen Linse und drei Vierteln der Strecke zum Ziel)."""
    import numpy as np
    weg = []; L = np.array([5.6 * o.scale[0] for o, *_ in sm.o])
    for k, e in enumerate(z.einst):
        bis = z.einst[k + 1]['ab'] if k + 1 < len(z.einst) else z.d; raus_ = np.zeros(len(sm.o), bool)
        for x in (.02, .2, .35, .5, .7, .85, .98):
            t = e['ab'] + (bis - e['ab']) * x; pose(t); a = np.array([o.location[:] for o, *_ in sm.o]); u = np.array([(o.rotation_quaternion @ Vector((0, 0, 1)))[:] for o, *_ in sm.o])
            c, zi = (np.array(e['bahn'](x, t)[i][:]) if e['bahn'] else np.array(misch(tuple(e[('ort', 'ziel')[i]]), tuple(e[('ort2', 'ziel2')[i]]), x)) for i in (0, 1))
            for zz, q in [(zi, q) for q in np.linspace(0, .75, 12)] + [(np.array(f[:]), q) for f in z.wichtig(t) for q in np.linspace(.1, .9, 10) if np.linalg.norm(np.array(f[:]) - c) > 7]:
                P_ = c + (zz - c) * q; w = np.clip(((P_ - a) * u).sum(1), 0, L); raus_ |= np.linalg.norm(a + u * w[:, None] - P_, axis=1) < (r if q else 5.5 if k in getattr(z, 'weit', ()) else nah)
        weg.append(raus_)

    def neu_(t):
        pose(t); h = weg[z.aktiv(t)]
        for (o, *_), x in zip(sm.o, h): o.hide_render = bool(x)
    return neu_


def szene7(nr):
    def d(fn):
        def bau(z): pose = fn(z); return freie_sicht(z, pose, z.sm, nah=2.2 if nr in (709, 710, 711) else 5.5)
        bau.__name__ = fn.__name__; szene(nr)(bau); return fn
    return d


# ------------------------------------------------------------ Aufbau
def saal(z, n=650, wer='KMZF', malzar=M2, kael_ort=K0, kapuze=False, schwert=True, licht_k=.64, licht_m=1.4, leon_=False):
    """wer: K = Kael, M = Mira, Z = Malzar, F = Finn. Gibt ein dict mit Figuren und Kulisse zurück."""
    s = W.thronsaal(n, frei_=[(0, -45, 12, 12), (0, -18, 8, 9)]); d = dict(s=s); z.sm = s['schwerter']; licht('AREA', (0, -58, 34), 26000, (.42, .20, 1), 16, ziel=(0, -80, 10)); [licht('POINT', (x, -74, 7), 2600, (.62, .20, 1), 2) for x in (-15, 15)]
    if 'K' in wer: k = d['k'] = kael(kapuze); grund(k, ort=kael_ort, drehung=pi, **P['taschen']); d['lk'] = licht3(kael_ort + V(0, 0, 4.4), licht_k, pi, abstand=8)
    if 'Z' in wer:
        m = d['m'] = Malzar(); grund(m, ort=malzar, drehung=0, **P['locker']); ks = d['ks'] = Koenigsschwert(); d['lm'] = licht3(malzar + V(0, 0, 9), licht_m, 0, warm=(1, .78, .62), kalt=(.55, .30, 1), abstand=18, gr=4)
        alt = m.mimik; m.mimik = lambda a=1., mu=0., *_: (alt(a, mu), m._auge(.45 + .45 * a if a > .5 else 1.3 * a))      # Augen bleiben rot statt weiß auszubrennen
        if not schwert: ks.bruch(99)
    if 'M' in wer: mi = d['mi'] = mira(); grund(mi, ort=MI, drehung=pi + .2, **P['kniet']); licht3(MI + V(0, 0, 3.5), .28, pi, abstand=7)
    if 'F' in wer: f = d['f'] = finn(); grund(f, ort=FI, drehung=pi - .2, **P['kniet']); licht3(FI + V(0, 0, 3), .36, pi, abstand=7)
    if 'M' in wer: rucksack(None, MI + V(1.9, .2, .1), (.78, .78, .82), .95, (0, 0, .4))
    if leon_:
        l = d['l'] = leon(); grund(l, ort=LE0, drehung=-pi / 2, **BEWUSSTLOS); l.mimik('zu', 'klein'); licht3(LE0 + V(0, 0, 3), .5, -pi / 2, abstand=7); krater()
    z.wichtig = lambda t: [d[n].wurzel.location + V(0, 0, h) for n, h in (('k', 4.5), ('k', 2.2), ('m', 9.5), ('m', 5)) if n in d and d[n].wurzel.location.z > -5]; return d


def finger(k, x=1.):
    """Kaels rechte Hand hält die Klinge mit zwei Fingern (Anschluss an 616)."""
    k.hand('R', 'zwei' if x > .02 else 'faust'); sch = basis_matrix(k.rumpf) @ V(-1.30, 0, 1.72); greif(k, 'R', FING - (FING - sch).normalized() * .34, pol=(-1, .1, -.6), x=x)


def halten(d, t, zerr=0., zwei=1., wind=.3):
    """Malzar zerrt am Schwert, Klinge und Griff bleiben wie eingemauert. zerr 0..1 = Zurücklehnen, zwei = linke Hand am Griff."""
    m, k, ks = d['m'], d['k'], d['ks']; u = (FING - HEFT).normalized(); z_ = zerr
    lebe(m, t, wind=wind, beinR=-.55 + .1 * z_, knieR=.55, beinL=.45, knieL=.35, huefte=(-.28, .06 + .16 * z_, -.20 - .08 * z_), rumpf=(.30 - .30 * z_, .03 * S(t * 31) * z_, .36), kopf=(.10 + .15 * z_, .04 * S(t * 37) * z_, -.1), armL=(-.9, -.5, -.3), ellL=.9)
    greif(m, 'R', HEFT); greif(m, 'L', HEFT - u * 1.35, x=zwei); klinge(ks, m, FING)
    lebe(k, t, wind=wind * .6, drehung=pi + .25); finger(k)


def steht(d, t, zeig=(-.8, -.45, .25), **kw):
    """Malzar nach dem Sprung: breitbeinig, Griff ohne Klinge in der rechten Faust."""
    m = d['m']; lebe(m, t, **{**dict(beinR=-.30, beinL=.28, knieR=.32, knieL=.28, huefte=(0, 0, -.10), rumpf=(.16, 0, 0), armR=(-.35, .30, .4), ellR=.7, armL=(-.35, -.35, -.5), ellL=.8), **kw}); griff(d, zeig)


def griff(d, v=(-.75, -.35, -.55)):
    m = d['m']; schwert_zu(d['ks'], m, basis_matrix(m.unterarm['R']) @ V(0, -.10, -1.04) + Vector(v) * 9)


KNIET = dict(huefte=(0, 0, -.98), beinR=-1.45, beinL=.10, knieR=1.5, knieL=1.50, rumpf=(.20, 0, 0), armR=(-.55, .15, .25), ellR=.75, armL=(-.30, -.25, -.4), ellL=.6)


def kniend(d, t, **kw): lebe(d['m'], t, **{**KNIET, **kw}); griff(d, (-.30, -.25, -.90))


def angst(d, t, blick_=None, wind=0., mi=('weit', 'o'), f=('angst', 'welle')):
    """Mira und Finn schauen gebannt zu."""
    blick_ = blick_ or M2 + V(0, 0, 11)
    if 'mi' in d: lebe(d['mi'], t, wind=wind, armR=(-.9, .25, .4), armL=(-.9, -.25, -.4), ellR=1.3, ellL=1.3); schau(d['mi'], blick_, .8); d['mi'].mimik(bl(d['mi'], t, mi[0]), mi[1])
    if 'f' in d: lebe(d['f'], t, wind=wind, armR=(-.8, .2, .5), armL=(-.8, -.2, -.5), ellR=1.7, ellL=1.7, rumpf=(.1, .015 * S(t * 41), 0)); schau(d['f'], blick_, .8); d['f'].mimik(bl(d['f'], t, f[0]), f[1])


# ------------------------------------------------------------ Schwerter
def _bleibt(x, y, rnd):
    """Landeplatz so schieben, dass Figuren und Kaels Weg frei bleiben."""
    if abs(x) < 3.4 and -48 < y < -19: x = math.copysign(3.4 + 7 * rnd.random(), x or 1)
    for c, r in ((M2, 7.5), (MI, 4.2), (FI, 4.2), (K0, 4.5)):
        v = V(x - c.x, y - c.y, 0)
        if v.length < r + 2: v = (v.normalized() if v.length > .01 else V(1, 0, 0)) * (r + 2 + 3 * rnd.random()); x, y = c.x + v.x, c.y + v.y
    return x, y


def verstreut(sm, u=99., halt=2., tief=12.):
    """Schwerter aus dem Stillstand rund um Kael klirrend zu Boden fallen lassen. u = Sekunden seit dem Loslassen, 99 = liegen still."""
    if u > 50 and getattr(sm, 'ruhe', False): return
    sm.pose(0, 1, 1, ZIEL, halt, tief); rnd = random.Random(77); sm.ruhe = u > 50
    for i, (o, p, q, h, r, f, w) in enumerate(sm.o):
        a = o.location.copy(); qa = o.rotation_quaternion.copy(); x, y = _bleibt(a.x + rnd.gauss(0, 4.4), a.y + rnd.gauss(0, 4.4), rnd); st = i % 5 == 0 and abs(x) > 10; wi = rnd.uniform(0, 6.28); g = o.scale[0]
        if st: e = V(x, y, -.9 * g); qe = (Matrix.Rotation(wi, 3, 'Z') @ Matrix.Rotation(rnd.uniform(.15, .6), 3, 'X')).to_quaternion()
        else: e = V(x, y, .10 + .05 * (i % 3)); qe = V(C(wi), S(wi), .0).to_track_quat('Z', 'Y')
        v = u - .22 * r; T = math.sqrt(2 * max(.5, a.z) / 30.)
        if v <= 0: continue
        k = min(1., v / T); o.location = V(misch(a.x, e.x, k), misch(a.y, e.y, k), misch(a.z, e.z, k * k)); o.rotation_quaternion = qa.slerp(qe, weich(k, .15, 1.))
        if v > T and not st: n = v - T; h_ = abs(S(n * 11)) * math.exp(-7 * n) * .9; o.location.z += h_; o.rotation_quaternion = (Euler((h_ * .25 * S(w), h_ * .25 * C(w), 0)).to_quaternion()) @ o.rotation_quaternion


def nachriss(x=1., st=2.2):
    """Feine weiße Risse, die nach 719 in der Luft hängen bleiben."""
    R = [Risse(o, g, 6, sa, (1, .96, 1), st, .030, dreh=dr) for o, g, sa, dr in ((V(-13, -6, 17), 10, 4, (0, 0, .2)), (V(14, -9, 21), 11, 8, (0, .4, -.3)), (V(-17, -30, 15), 8, 12, (0, 0, .9)), (V(17, -33, 17), 8, 15, (0, 0, -.9)))]; [r.pose(x) for r in R]; return R


def bodenstaub(o, zeit, n=40, gr=.45, kraft=11, saat=3): return E.Teilchen(o, n, zeit, kraft, 'brocken', groesse=gr, richtung=(0, 0, .5), schwer=26, saat=saat, mats=[mat('StaubBr', (.05, .045, .06), rau=.9)], dauer=1.6)


# ------------------------------------------------------------ 701–703 Das Schwert rührt sich nicht
@szene7(701)
def s701(z):
    d = saal(z, 450, malzar=M1, kapuze=True, wer='KMZ'); a, b, c = z.d * .27, z.d * .50, z.d * .72; m, k = d['m'], d['k']; fu = V(.75, -27.6, .1); F = bodenstaub(fu, b + .15, 26, .22, 7); R = Risse(V(.75, -28.0, .09), 4.5, 7, 5, (.60, .22, 1), 2, .05, dreh=(pi / 2, 0, 0))
    def pose(t):
        d['s']['flackern'](t); d['s']['schwerter'].pose(t); ruck = max(0, S(t * 7.5)) ** 2; zwei = weich(t, a - .25, a + .15); ze = (.35 + .45 * ruck) if t < a else .55 + .45 * ruck
        halten(d, t, ze * weich(t, 0, .35), zwei); m.mimik(1.5 + .5 * ruck, .35 + .35 * ruck)
        schau(k, k.wurzel.location + V(-6, 3.5, 5.6), .85); k.mimik(bl(k, t, 'genervt'), 'strich'); angst(d, t, ZIEL + V(0, 4, 3)); F.pose(t); R.pose(weich(t, b + .1, b + .7) * .8)
    z.cam(0, K0 + V(-18, 3.0, 3.2), K0 + V(.6, 9.0, 7.0), K0 + V(-17, 4.0, 3.2), K0 + V(.6, 9.2, 7.1), linse=25)
    z.cam(a, HEFT + V(-8.4, -6.6, 2.2), HEFT + V(.5, 1.6, 1.0), HEFT + V(-7.6, -5.9, 2.0), HEFT + V(.5, 1.6, 1.0), linse=34)
    z.cam(b, fu + V(-4.2, -4.6, .9), fu + V(-.2, .6, 1.3), fu + V(-3.5, -4.1, .8), fu + V(-.2, .6, 1.3), linse=30)
    z.cam(c, K0 + V(-2.5, 5.7, 4.5), K0 + V(.45, 0, 4.85), K0 + V(-2.2, 5.0, 4.6), K0 + V(.45, 0, 4.9), linse=36, blende=1.2); return pose


@szene7(702)
def s702(z):
    d = saal(z, 450, malzar=M1, kapuze=True, wer='KMZ', licht_m=1.8); m, k = d['m'], d['k']; b = z.s[1] - .05
    def pose(t):
        d['s']['flackern'](t); d['s']['schwerter'].pose(t); ruck = max(0, S(t * 8)) ** 2; halten(d, t, .45 + .5 * ruck); schau(m, K0 + V(0, 0, 5), .7); m.mimik(1.9, z.laut(t)); schau(k, K0 + V(-6, 3.5, 5.6), .8); k.mimik(bl(k, t, 'genervt'), 'strich'); angst(d, t, K0 + V(0, 2, 5))
    z.cam(0, M1 + V(5.6, -11.5, 12.2), M1 + V(-.1, -1, 10.6), M1 + V(5.0, -10.3, 12.2), M1 + V(-.1, -1, 10.8), linse=36)
    z.cam(b, K0 + V(-5.4, -6.0, 3.6), K0 + V(1.0, 9, 7.2), K0 + V(-4.9, -5.3, 3.4), K0 + V(1.0, 9, 7.5), linse=25)
    z.cam(z.bei('magische') - .05, M1 + V(4.4, -9.4, 12.4), M1 + V(-.2, -1.2, 11.0), M1 + V(3.9, -8.2, 12.4), M1 + V(-.2, -1.2, 11.1), linse=42); return pose


@szene7(703)
def s703(z):
    d = saal(z, 350, malzar=M1, kapuze=True, wer='KMZ'); k, m = d['k'], d['m']
    def pose(t):
        d['s']['flackern'](t); d['s']['schwerter'].pose(t); halten(d, t, .5 + .3 * max(0, S(t * 8))); m.mimik(1.5, .4); schau(k, K0 + V(-5, 6, 5.2), .6); k.mimik(bl(k, t, 'genervt'), z.mund(t, ruhig=True)); angst(d, t, K0 + V(0, 2, 5))
    z.cam(0, K0 + V(-1.7, 5.7, 4.8), K0 + V(.45, 0, 4.8), K0 + V(-1.6, 5.1, 4.8), K0 + V(.45, 0, 4.83), linse=40, blende=1.0); return pose


# ------------------------------------------------------------ 704–706 Das Schwert zerspringt
@szene7(704)
def s704(z):
    d = saal(z, 450, malzar=M1, kapuze=True, wer='KMZ'); m, k, ks = d['m'], d['k'], d['ks']; b = z.d * .27; c = b + .62; l = c + .72
    u = (FING - HEFT).normalized(); R = [Risse(FING - u * .5 + n * .30, 1.05, 8, 4 + i, (.95, .80, 1), 2.4, .16) for i, n in enumerate((V(-1, 0, 0), V(1, 0, 0)))]
    for r in R: r.wurzel.rotation_euler = u.to_track_quat('X', 'Z').to_euler()
    FU = E.Teilchen(FING, 60, b, 20, groesse=.13, st=4, farbe=(.75, .35, 1), dauer=.9); ST = bodenstaub(M2 + V(0, -2, .2), l, 46, .30, 12); SP = [Risse(V(x, -17.5, .07), 7, 3, 6 + i, (.02, .015, .03), 0, .10, dreh=(pi / 2, 0, 0)) for i, x in enumerate((-2.2, 2.2))]
    def pose(t):
        d['s']['flackern'](t); d['s']['schwerter'].pose(t); angst(d, t, K0 + V(0, 3, 6), .8 * (t > b))
        if t < c: halten(d, t, .55 + .3 * max(0, S(t * 8)) if t < b else min(1., .6 + 2 * (t - b)), wind=.3 if t < b else 1.)
        else:      # Sprung zurück, rutscht aus
            x = rampe(t, c, l); q = raus(t, l, l + .55); o = Vector(misch(M1, M2 + V(0, -3.2, 0), x)) + V(0, 3.2 * q, 0); o.z = 15 * x * (1 - x) * .55 * (1 - q); ho = 1 - weich(t, l + .25, l + .6)
            lebe(m, t, ort=o, wind=-.0, schweben=.6 * ho, beinR=-.75 * ho - .30 * (1 - ho), knieR=.9 * ho + .3 * (1 - ho), beinL=.45, knieL=.7 * ho + .3 * (1 - ho), huefte=(0, 0, -.10 - .40 * ho * x), rumpf=(.45 * ho + .16, 0, 0), kopf=(-.25, 0, 0), armR=(-.2, 1.0 * ho + .3, .4), ellR=.6, armL=(-.9 * ho - .3, -.7, -.5), ellL=.4); griff(d, (-.35, .8, -.35)); lebe(k, t, wind=.3, drehung=pi + .25 * (1 - weich(t, c, c + .4))); finger(k, 1 - weich(t, c + .2, c + .8))
        ks.bruch(None if t < b else t - b, (0, 0, 0)); m.mimik(1.6 if t < b else 2., .4 if t < b else 1.); schau(k, K0 + V(-2, 6, 6.2), .5); k.mimik(bl(k, t, 'genervt'), 'strich'); FU.pose(t); ST.pose(t)
        for r in R: r.pose(weich(t, .15, b) if t < b else 0)
        for r in SP: r.pose(weich(t, l, l + .5))
    z.cam(0, FING + V(-3.9, 2.3, .6), FING + V(.05, -.1, 0), FING + V(-3.2, 1.9, .5), FING + V(.05, 0, 0), linse=42, blende=1.6)
    z.cam(b, V(0, 0, 0), V(0, 0, 0), linse=24, bahn=erschuettert(K0 + V(-14.5, 5.0, 3.6), K0 + V(.4, 6.3, 6.4), K0 + V(-16.4, 4.8, 3.4), K0 + V(.4, 6.3, 6.4), b, .5))
    z.cam(c, V(-11.5, -35, 2.4), V(1, -22, 8.0), V(-10, -34.5, 2.2), V(0, -15, 7.0), linse=26, kurve='raus'); return pose


@szene7(705)
def s705(z):
    d = saal(z, 450, kapuze=True, schwert=False, licht_m=1.8); m, k = d['m'], d['k']; b = z.bei('ein Wesen') if 'ein Wesen' in z.text else z.sprich * .55
    def pose(t):
        d['s']['flackern'](t); d['s']['schwerter'].pose(t); a = weich(t, .0, .25); steht(d, t, wind=.25, rumpf=(.30, 0, -.12), huefte=(0, 0, -.22), armL=(-1.45 * a, -.1, -.2), ellL=.15 + .5 * (1 - a), kopf=(-.12, 0, .1)); m.hand('L', 'zeige'); m.mimik(1.9, z.laut(t)); lebe(k, t); k.mimik(bl(k, t, 'genervt'), 'strich'); angst(d, t, M2 + V(0, 0, 10))
    z.cam(0, M2 + V(-3.4, -12.5, 8.0), M2 + V(.2, -1, 10.3), M2 + V(-3.0, -11.0, 8.2), M2 + V(.2, -1, 10.6), linse=34)
    z.cam(b, M2 + V(.6, 10, 21), K0 + V(0, 12, 5), M2 + V(.6, 8.6, 20), K0 + V(0, 10, 5), linse=30); return pose


@szene7(706)
def s706(z):
    d = saal(z, 400, kapuze=True, schwert=False, wer='KMF', licht_k=.68); k = d['k']; q = max(.22, z.bei('Schüler')); b, c = z.s[1] - .04, z.bei('zehn') - .08
    def pose(t):
        d['s']['flackern'](t); d['s']['schwerter'].pose(t); auf = t < q; lebe(k, t, haar=.5 * math.exp(-5 * max(0, t - q)) if not auf else 0); k.kapuze(auf); x = weich(t, -.25, q - .08) * (1 - weich(t, q + .05, q + .55)); rueck = weich(t, q - .06, q + .18)
        for s_, v in (('R', -1), ('L', 1)): greif(k, s_, basis_matrix(k.kopf) @ V(v * (.98 + .1 * rueck), -.10 + .75 * rueck, 1.00 - .35 * rueck), pol=(v * 1, .2, -.6), x=x)
        k.kopf.rotation_euler.x += .16 * math.exp(-((t - q) / .14) ** 2); schau(k, M2 + V(0, 0, 9), .35 * weich(t, b, b + .3)); k.mimik(bl(k, t, 'genervt'), z.mund(t, ruhig=True)); angst(d, t, K0 + V(0, 0, 4.6), mi=('weit', 'strich'), f=('weit', 'o'))
    z.cam(0, K0 + V(-1.6, 7.0, 4.3), K0 + V(0, 0, 4.25), K0 + V(-1.4, 6.3, 4.4), K0 + V(0, 0, 4.35), linse=37, blende=1.4)
    z.cam(b, K0 + V(1.4, 4.9, 4.8), K0 + V(-.1, 0, 4.72), K0 + V(1.2, 4.4, 4.8), K0 + V(-.1, 0, 4.74), linse=44, blende=.9)
    z.cam(c, K0 + V(-5.2, 10.5, 3.4), K0 + V(.2, -3.0, 3.6), K0 + V(-4.6, 9.6, 3.4), K0 + V(.2, -3.0, 3.6), linse=33); return pose


# ------------------------------------------------------------ 707–712 Tausend Schwerter
@szene7(707)
def s707(z):
    d = saal(z, 800, schwert=False, licht_m=1.8); m, k = d['m'], d['k']; b, c = z.d * .27, z.d * .56; sm = d['s']['schwerter']; nahe = V(-14.5, -34, 0)
    spot(nahe + V(9, -8, 15), nahe + V(0, 1, 2), 26000, (.70, .55, 1), .7, 2); licht('AREA', (0, -36, 9), 15000, (.55, .36, 1), 14, ziel=(0, -32, 30))
    def pose(t):
        d['s']['flackern'](t, 1 + .4 * weich(t, 0, z.d)); a = weich(t, 0, .7); steht(d, t, wind=.5 * a, schweben=.4 * a, rumpf=(.05 - .15 * a, 0, 0), armR=(-.4 - 2.1 * a, .35 - .95 * a, .35 - .1 * a), ellR=.7 - .4 * a, armL=(-.4 - 2.1 * a, -.35 + .95 * a, -.35 + .1 * a), ellL=.7 - .4 * a, kopf=(-.1, 0, 0)); m.hand('L', 'offen'); m.mimik(1.6 + .8 * a, .35)
        x = .42 * weich(t, b - .3, c) + .58 * weich(t, c - .15, z.d * .96); sm.pose(t, x, 0, ZIEL)
        if t < c:
            for o, *_ in sm.o: o.location.x += .03 * S(t * 61 + o.scale[0] * 90); o.location.y += .03 * S(t * 53 + o.scale[0] * 70)
        lebe(k, t, wind=.25 * a); schau(k, V(0, -20, 18), .5 * weich(t, c, c + .6)); k.mimik(bl(k, t, 'genervt'), 'strich'); angst(d, t, V(0, -28, 24), .4 * a)
    z.cam(0, M2 + V(4.4, -15, 3.0), M2 + V(0, 0, 9.2), M2 + V(4.0, -13.5, 2.8), M2 + V(0, 0, 9.8), linse=28)
    z.cam(b, nahe + V(6.5, -6.5, 2.0), nahe + V(-.5, 1.5, 2.6), nahe + V(6.0, -5.8, 2.2), nahe + V(-.5, 1.5, 5.0), linse=28)
    z.cam(c, V(-1.0, -61, 7.6), V(0, -38, 8.4), V(-.9, -59.6, 7.0), V(0, -38, 10.2), linse=21); return pose


@szene7(708)
def s708(z):
    d = saal(z, 800, schwert=False, licht_m=1.9); m, k = d['m'], d['k']; sm = d['s']['schwerter']; q = z.bei('stirb')
    def pose(t):
        d['s']['flackern'](t, 1.4); x = weich(t, q - .12, q + .12); a = weich(t, -.3, q - .15); steht(d, t, wind=.5, rumpf=(-.14 * a + .40 * x, 0, .12 * x), armR=(-2.6 * (1 - x) - 1.25 * x, -.55 * (1 - x), .2 - .55 * x), ellR=.25, zeig=(-.3, -.5, .8 - 1.1 * x), armL=(.1, -.5, -.6), ellL=.8, huefte=(0, 0, -.10 - .15 * x), kopf=(-.1 - .15 * x, 0, 0)); m.mimik(2.2, z.laut(t)); sm.pose(t, 1, .12 * weich(t, q, z.d), ZIEL); lebe(k, t); k.mimik('genervt', 'strich'); angst(d, t)
    z.cam(0, M2 + V(-3.2, -14.5, 3.6), M2 + V(.2, 0, 9.8), M2 + V(-2.8, -12.0, 3.4), M2 + V(.2, -.5, 10.3), linse=27, bahn=erschuettert(M2 + V(-3.2, -14.5, 3.6), M2 + V(.2, 0, 9.8), M2 + V(-2.8, -12, 3.4), M2 + V(.2, -.5, 10.3), q, .25)); return pose


@szene7(709)
def s709(z):
    d = saal(z, 800, schwert=False); m, k = d['m'], d['k']; sm = d['s']['schwerter']; a, b, c = z.d * .24, z.d * .50, z.d * .74
    def pose(t):
        d['s']['flackern'](t, 1.3); steht(d, t, wind=.5, rumpf=(.4, 0, .12), armR=(-1.35, .15, .2), ellR=.1); m.mimik(2, .6); sm.pose(t, 1, .10 + .66 * rampe(t, 0, z.d) ** 1.4, ZIEL, 2., 12.)
        x = weich(t, a + .05, a + .45); lebe(k, t, wind=.5 * rampe(t, a, z.d)); tp, lo = P['taschen'], P['locker']; k.arm['R'].rotation_euler = misch(lo['armR'], tp['armR'], x); k.arm['L'].rotation_euler = misch(lo['armL'], tp['armL'], x); k.unterarm['R'].rotation_euler.x = k.unterarm['L'].rotation_euler.x = -misch(.3, .95, x); k.mimik(bl(k, t, 'genervt'), 'strich'); angst(d, t, V(0, -34, 14), .7, mi=('schock', 'schrei'), f=('kneif', 'schrei'))
    z.cam(0, V(10, -16, 29), K0 + V(0, 0, 3), V(7.5, -21, 24), K0 + V(0, 0, 3), linse=24, kurve='rein')
    z.cam(a, K0 + V(2.4, 6.6, 3.5), K0 + V(0, 0, 4.0), K0 + V(2.0, 5.2, 3.9), K0 + V(0, 0, 4.3), linse=28)
    z.cam(b, MI + V(3.3, 5.4, 3.0), MI + V(-2.2, -1.4, 3.5), MI + V(3.0, 4.9, 3.0), MI + V(-2.2, -1.4, 3.5), linse=30)
    z.cam(c, K0 + V(-13, 17, 13), ZIEL, K0 + V(-6, 8, 7.2), ZIEL, linse=25, kurve='rein'); return pose


def nahschwert():
    o = objekt('Nah', schwertnetz('NahS', 4.4, .34, stahl=mat('NahStahl', (.30, .29, .38), rau=.22, metall=.9))); o.rotation_euler = (-pi / 2 + .10, 0, .10); return o


SPITZE = K0 + V(.215, .74, 4.72)


@szene7(710)
def s710(z):
    d = saal(z, 800, schwert=False, licht_k=.64); m, k = d['m'], d['k']; sm = d['s']['schwerter']; q = z.bei('lehne'); b = max(q + .45, z.bei('ab')- .05); nah = nahschwert()
    def pose(t):
        t_ = min(t, q); x = weich(t, 0, q) if q > .05 else 1.; d['s']['flackern'](t_, 1.2); sm.pose(t_, 1, .76 + .24 * x, ZIEL, 2., 12.); nah.location = SPITZE + V(.1, 1, -.1) * 9 * (1 - x); steht(d, t_, wind=.4, rumpf=(.4, 0, .12), armR=(-1.35, .15, .2), ellR=.1); m.mimik(2, .5)
        lebe(k, t, haar=.35 * (1 - x)); k.mimik(bl(k, t, 'genervt'), z.mund(t, ruhig=True)); angst(d, t_, ZIEL, .5 * (1 - x))
    z.cam(0, rel(K0, pi, 2.9, -5.2, 4.0), rel(K0, pi, -.15, 0, 4.75), rel(K0, pi, 2.6, -4.6, 4.1), rel(K0, pi, -.15, 0, 4.75), linse=31, blende=1.6, fokus=rel(K0, pi, 0, -.6, 4.7))
    z.cam(b, V(-19, -24, 11), K0 + V(0, 1, 5), V(-18.4, -24.8, 10.8), K0 + V(0, 1, 5), linse=27, w=.2); return pose


@szene7(711)
def s711(z):
    d = saal(z, 800, schwert=False, licht_k=.64, leon_=True); m, k = d['m'], d['k']; sm = d['s']['schwerter']; a, b, c = z.d * .33, z.d * .60, z.d * .64; nah = nahschwert(); kreis = bogen(ZIEL, 5.6, pi - 1.2, pi + .9, 2.7, 3.8, ziel=ZIEL + V(0, 0, .1)); nahc = K0 + V(-1.7, 4.5, 5.0)
    ST = bodenstaub(K0 + V(0, 8, .2), c + .8, 30, .2, 10)
    def pose(t):
        d['s']['flackern'](0, 1.2); u = t - c; x = weich(t, a + .30, a + .95)
        if u <= 0: sm.pose(0, 1, 1, ZIEL, 2., 12.)
        else: verstreut(sm, u)
        steht(d, 0 if u < 0 else u, rumpf=(.3, 0, .1), armR=(-1.0, .15, .2), ellR=.3); m.mimik(1.6, .7)
        lebe(k, t); schau(k, K0 + V(.2, 6, 4.5), .5); p = SPITZE + V(.95 * x, .25 * x, .08 * x); nah.location = p; nah.rotation_euler = (-pi / 2 + .10, 0, .10 - .75 * x)
        if u > 0: nah.location = p - V(0, 0, min(p.z - .12, 15 * u * u)); nah.rotation_euler = (-pi / 2 + .10 * (1 - min(1, 2 * u)), 0, -.65 + u if u < .55 else -.1)
        hi = weich(t, a - .1, a + .30) * (1 - weich(t, c - .05, c + .5)); k.hand('R', 'zeige' if hi > .02 else 'faust'); greif(k, "R", p + V(.14, .62, -.78), x=hi, pol=(-.5, -.1, -1)); k.mimik(bl(k, t, 'genervt'), 'strich'); angst(d, 0 if u < 0 else u, ZIEL, mi=('schock', 'o'), f=('weit', 'o')); ST.pose(t)
    z.cam(0, None, None, linse=27, bahn=kreis, ort2=(0, 0, 0), ziel2=(0, 0, 0)); z.cam(a, nahc, K0 + V(.40, .3, 4.60), nahc + V(.3, -.4, 0), K0 + V(.40, .3, 4.62), linse=42, blende=1.8, fokus=K0 + V(0, .6, 4.7))
    z.cam(b, K0 + V(-9.5, 15, 5.5), K0 + V(.3, 0, 4.4), K0 + V(-8.7, 13.8, 5.0), K0 + V(.3, 0, 3.6), linse=26, w=.5); z.weit = (2,); return pose


@szene7(712)
def s712(z):
    d = saal(z, 500, schwert=False, wer='KMFZ'); sm = d['s']['schwerter']; k, f = d['k'], d['f']; b = z.bei('F-Rang') - .1; df = pi - .15; T = Tropfen(f)
    def pose(t):
        d['s']['flackern'](t); verstreut(sm); steht(d, t); d['m'].mimik(1.3, .4); lebe(k, t); k.mimik('genervt', 'strich'); angst(d, t, K0 + V(0, 0, 4.6)); f.mimik('weit' if t < b else bl(f, t, 'angst'), z.mund(t, 'welle')); T.pose(rampe(t, .1, z.d))
        zg = weich(t, b - .25, b + .1); f.hand('R', 'zeige'); greif(f, 'R', rel(FI, df, -1.15, -1.55, 2.5), x=zg); f.rumpf.rotation_euler.y += .012 * S(t * 47)
    z.cam(0, rel(FI, df, 1.5, -4.6, 3.1), rel(FI, df, -.1, 0, 2.85), rel(FI, df, 1.3, -4.0, 3.1), rel(FI, df, -.1, 0, 2.88), linse=40, blende=1.2)
    z.cam(b, rel(FI, df, 2.6, 4.4, 4.2), rel(FI, df, -1.6, -8, 3.6), rel(FI, df, 2.5, 3.9, 4.2), rel(FI, df, -1.6, -8, 3.6), linse=27); return pose


# ------------------------------------------------------------ 713–718 Zwei Ablehnungen
KUGEL = M2 + V(0, -1.5, 25)


def kugel_dunkel():
    """Schwarze Sonne: pechschwarzer Kern, brennender violetter Rand, zwei kreisende Ringe."""
    e, setze = E.energiekugel('Ende', (.85, .35, 1), (.34, .03, .85), 2.2, r=7.5, licht_st=42000, dunkel=True, ort=KUGEL)
    for o in e.children:
        if 'Hof' in o.name: o.location = (0, 0, -999)
    m = leuchtmat('EndeRing', (.62, .16, 1), 2.0); ri = [ring('EndeR', r, dk, n=90, eltern=e, mats=[m]) for r, dk in ((9.2, .13), (10.6, .06), (8.3, .05))]
    for o in ri: o.visible_shadow = False
    def s_(x, hell=1., t=0.):
        setze(x, hell)
        for i, o in enumerate(ri): o.rotation_euler = (1.25 + .25 * i + .1 * S(t * 2 + i), .35 * (-1) ** i, t * (2 + i)); o.hide_render = x <= .004
    return e, s_


def steine(z, zeiten, x=(-20, 20), y=(-40, -4)):
    rnd = random.Random(9); St = mat('FallStein', (.060, .054, .075), rau=.85, korn=.4, korngroesse=2); L = [(brocken('Fall', (rnd.uniform(1, 2.6), rnd.uniform(1, 2.2), rnd.uniform(.8, 1.8)), .2, i, .25, mats=[St]), rnd.uniform(*x), rnd.uniform(*y), rnd.uniform(*zeiten), rnd.uniform(-3, 3)) for i in range(20)]
    def pose(t, halt=99.):
        for o, a, b, t0, w in L:
            if abs(a) < 7: a = math.copysign(7 + abs(a), a)
            u = max(0, min(t, halt) - t0); o.location = (a, b, max(.5, 45 - 15 * u * u)); o.rotation_euler = (w * u, w * .7 * u, 0); o.hide_render = u <= 0
    return pose


def beschwoert(d, t, a=1.): steht(d, t, wind=.7 * a, schweben=.5 * a, rumpf=(-.12 * a, .02 * S(t * 33) * a, 0), armR=(-2.55 * a, -.60, .15), ellR=.35, armL=(-2.55 * a, .60, -.15), ellL=.35, kopf=(-.12, 0, 0)); griff(d, (-.3, -.2, .9)); d['m'].hand('L', 'offen')


@szene7(713)
def s713(z):
    d = saal(z, 500, schwert=False, licht_m=1.8); sm = d['s']['schwerter']; m, k = d['m'], d['k']; e, setze = kugel_dunkel(); b, c = z.bei('diesen') - .05, z.bei('vernichten') - .25; fs = steine(z, (b - .5, z.d - .3))
    def pose(t):
        d['s']['flackern'](t, 1 - .4 * rampe(t, 0, z.d)); verstreut(sm); beschwoert(d, t, weich(t, -.1, .45)); m.mimik(2.3, z.laut(t)); setze(.10 + .90 * weich(t, .1, z.sprich), .9 + .2 * S(t * 23), t); fs(t); lebe(k, t, wind=.9); k.mimik(bl(k, t, 'genervt'), 'strich'); angst(d, t, KUGEL, .9, mi=('schock', 'o'), f=('kneif', 'schrei'))
    z.cam(0, M2 + V(3.2, -13, 6.6), M2 + V(0, 0, 11.2), M2 + V(2.8, -11.4, 6.4), M2 + V(0, 0, 11.9), linse=33)
    def b1(o1, z1, o2, z2):
        def f(x, t): w = V(S(t * 47), S(t * 39 + 1), S(t * 53 + 2)) * .07; return Vector(misch(o1, o2, x)) + w, Vector(misch(z1, z2, x)) + w, .01 * S(t * 31)
        return f
    z.cam(b, V(0, 0, 0), V(0, 0, 0), linse=20, bahn=b1(V(-1, -61, 7.6), V(0, -22, 11.5), V(-.9, -59, 7.2), V(0, -22, 12.6)))
    z.cam(c, V(0, 0, 0), V(0, 0, 0), linse=24, bahn=b1(V(-10, -33, 2.4), V(0, -15, 15), V(-9, -31.5, 2.0), V(0, -15, 17))); return pose


@szene7(714)
def s714(z):
    d = saal(z, 500, schwert=False, licht_k=.42); sm = d['s']['schwerter']; m, k = d['m'], d['k']; e, setze = kugel_dunkel(); q = z.bei('Energie') + .05; fs = steine(z, (-1.4, q)); li = licht('AREA', K0 + V(0, 14, 16), 5200, (.55, .15, 1), 9, ziel=K0 + V(0, 0, 4)); b = q - .28; flo = [(kasten('Chip', (.10, .10, .06), .02, mats=[mat('FallStein')]), i) for i in range(1)]
    def pose(t):
        an = t < q; t_ = min(t, q); d['s']['flackern'](t_, .65 if an else .9); verstreut(sm); beschwoert(d, t_, 1 if an else 1); m.umhang(t_, .7 if an else max(0, .7 - 2.5 * (t - q))); m.mimik(2.2 if an else 1.5, .5); setze(1. if an else 0., 1., t); li.data.energy = 1000 * (1 + .2 * S(t * 25)) * an; fs(t, q)
        lebe(k, t, haar=.75 * (1 + .2 * S(t * 12)) * (1 if an else math.exp(-6 * (t - q)))); k.mimik(bl(k, t, 'genervt'), z.mund(t, ruhig=True)); angst(d, t_, KUGEL if an else M2 + V(0, 0, 12), .9 * an)
    z.cam(0, K0 + V(1.7, 6.2, 4.3), K0 + V(0, 0, 4.55), K0 + V(1.4, 4.9, 4.5), K0 + V(0, 0, 4.68), linse=38, blende=1.2)
    z.cam(b, V(-1, -60, 7.6), V(0, -22, 11.8), V(-1, -59.7, 7.6), V(0, -22, 11.8), linse=21, w=.3); return pose


@szene7(715)
def s715(z):
    d = saal(z, 500, schwert=False, licht_m=1.7); sm = d['s']['schwerter']; m, k = d['m'], d['k']; a, q, b = z.d * .30, z.d * .44, z.d * .62; ST = bodenstaub(M2 + V(2.2, -1.5, .2), q, 34, .30, 9); R = Risse(M2 + V(1.5, -1.5, .07), 6.5, 8, 11, (.01, .008, .014), 0, .14, dreh=(pi / 2, 0, 0))
    def pose(t):
        d['s']['flackern'](t, .8); verstreut(sm); x = weich(t, a - .12, q) if t < q else 1.; s_ = weich(t, 0, a); y = 1 - s_
        A = dict(huefte=(0, 0, -.10), beinR=-.30, beinL=.28, knieR=.32, knieL=.28, rumpf=(-.12 * y + .10 * s_, 0, 0), armR=(-2.55 * y - .45 * s_, -.60 * y + .25 * s_, .15), ellR=.35 + .75 * s_, armL=(-2.55 * y - .45 * s_, .60 * y - .25 * s_, -.15), ellL=.35 + .75 * s_); B_ = {**KNIET, 'rumpf': (.34 - .1 * weich(t, q, q + .5), 0, 0)}
        lebe(m, t, **{n: misch(A[n], B_[n], x) for n in A}); griff(d); m.huefte.location.z += .05 * feder(t, q, 1, 4, 6); m.hand('L', 'offen'); schau(m, M2 + V(1, -7, 7), .5 * s_ * (1 - x)); fl = 1.2 * (.35 + .65 * (S(t * 31) * S(t * 17 + 1) > -.15)) if t > q else 1.4; m.mimik(fl, .5 if t < q else .7); ST.pose(t); R.pose(weich(t, q, q + .25)); lebe(k, t); k.mimik('genervt', 'strich'); angst(d, t)
    z.cam(0, M2 + V(-8.5, -15.5, 5.5), M2 + V(0, -.5, 7.4), M2 + V(-7.8, -14.6, 4.6), M2 + V(0, -.5, 6.0), linse=27, bahn=erschuettert(M2 + V(-8.5, -15.5, 5.5), M2 + V(0, -.5, 7.6), M2 + V(-7.8, -14.6, 4.6), M2 + V(0, -.5, 5.8), q, .45))
    z.cam(b, M2 + V(2.2, -10.4, 8.2), M2 + V(0, -1.2, 8.6), M2 + V(1.9, -9.2, 8.2), M2 + V(0, -1.2, 8.7), linse=42); return pose


@szene7(716)
def s716(z):
    d = saal(z, 500, schwert=False, licht_m=1.8); sm = d['s']['schwerter']; m, k = d['m'], d['k']; a, b, c, e = z.s[1] - .05, z.bei('unsterblich') - .15, z.s[2] - .05, z.bei('konnten') - .1
    def pose(t):
        d['s']['flackern'](t, .9); verstreut(sm); w = weich(t, b - .2, b + .25) * (1 - weich(t, c + .6, c + 1.1)); kniend(d, t, wind=.15, rumpf=(.24 - .36 * w, .01 * S(t * 29), 0), armR=(-.55 - .35 * w, .15 + .55 * w, .25 - .85 * w), ellR=.75 - .5 * w, armL=(-.30 - .6 * w, -.25 - .55 * w, -.4 + 1.0 * w), ellL=.6 - .35 * w, kopf=(-.12 - .12 * w, 0, 0)); m.hand('L', 'offen')
        if t > c + .5: x = weich(t, c + .6, c + 1.1); greif(m, 'L', M2 + V(.7, -2.3, 5.9), x=x * .9); m.hand('L', 'faust')
        m.mimik(1.3 + .9 * w, z.laut(t)); lebe(k, t); k.mimik(bl(k, t, 'muede'), 'strich'); angst(d, t, M2 + V(0, 0, 9))
    z.cam(0, M2 + V(-3.4, -12.6, 7.4), M2 + V(0, -1, 8.9), M2 + V(-3.0, -11.4, 7.5), M2 + V(0, -1, 9.0), linse=36)
    z.cam(a, K0 + V(-1.9, -4.6, 5.9), M2 + V(.6, 0, 5.4), K0 + V(-1.8, -4.1, 5.8), M2 + V(.6, 0, 5.4), linse=36)
    z.cam(z.bei('könntest') - .10, K0 + V(1.4, 5.0, 4.7), K0 + V(0, 0, 4.66), K0 + V(1.3, 4.6, 4.7), K0 + V(0, 0, 4.68), linse=40, blende=1.0)
    z.cam(b, M2 + V(4.2, -13.0, 2.4), M2 + V(0, 0, 8.0), M2 + V(3.8, -11.6, 2.2), M2 + V(0, 0, 8.4), linse=28)
    z.cam(c, V(13, -34, 9), V(-1, -20, 7), V(11.5, -33, 8.4), V(-1, -20, 7), linse=25)
    z.cam(e, M2 + V(1.8, -12.0, 8.4), M2 + V(0, -1, 8.9), M2 + V(1.2, -9.6, 8.6), M2 + V(0, -1, 9.0), linse=40); return pose


@szene7(717)
def s717(z):
    d = saal(z, 500, schwert=False, kael_ort=KN, licht_k=.55); sm = d['s']['schwerter']; m, k = d['m'], d['k']; b = z.sprich + .06; an = b + .42
    for o in d['lk']: o['v'] = list(o.location - KN)
    def pose(t):
        d['s']['flackern'](t, .9); verstreut(sm); y = KN.y - 8 * max(0, an - t) if t < an else KN.y; o = V(0, y, 0); x = 1 - weich(t, an - .16, an + .16); g = k.gehen(t); lebe(k, t, **P['taschen'], ort=o)
        for n, w in g.items():
            if n in ('beinR', 'beinL', 'knieR', 'knieL'): (k.bein if 'bein' in n else k.knie)[n[-1]].rotation_euler.x = w * x
        k.huefte.location.z += g.get('huefte', (0, 0, 0))[2] * x
        for q in d['lk']: q.location = o + Vector(q['v'])
        schau(k, M2 + V(0, -2, 9), .55); k.mimik(bl(k, t, 'genervt'), z.mund(t, ruhig=True)); kniend(d, t, kopf=(.05, 0, 0)); m.mimik(1.1, .3); angst(d, t, KN + V(0, 0, 5))
    y0 = KN.y - 8 * an; y1 = KN.y - 8 * (an - b)
    z.cam(0, V(1.3, y0 + 5.6, 4.5), V(0, y0, 4.5), V(1.3, y1 + 5.4, 4.5), V(0, y1, 4.5), linse=36, blende=1.2, kurve='lin')
    z.cam(b, V(-16.5, -24.5, 3.4), V(.5, -18.6, 5.9), V(-16.0, -24.3, 3.4), V(.5, -18.6, 5.9), linse=27, w=.4); return pose


@szene7(718)
def s718(z):
    d = saal(z, 450, schwert=False, kael_ort=KN, licht_k=.62); sm = d['s']['schwerter']; m, k = d['m'], d['k']; b = z.bei('deine') - .05
    def pose(t):
        d['s']['flackern'](t, .9); verstreut(sm); lebe(k, t); x = weich(t, .1, b + .1); k.hand('R', 'zeige' if x > .05 else 'faust'); greif(k, 'R', KN + V(1.46, .95, 4.25), x=x, pol=(-.2, -.7, -1)); schau(k, M2 + V(0, -2, 9), .35); k.mimik(bl(k, t, 'genervt') if t < b else 'ernst', z.mund(t, ruhig=True)); kniend(d, t); m.mimik(1.1, .3); angst(d, t, KN + V(0, 0, 5))
    z.cam(0, KN + V(-1.9, 5.9, 4.1), KN + V(.3, 0, 4.3), KN + V(-1.6, 5.2, 4.3), KN + V(.3, 0, 4.4), linse=32, blende=1.6, w=.4, kurve='weich')
    z.cam(b, KN + V(-1.3, 5.0, 4.5), KN + V(.42, 0, 4.60), KN + V(-.9, 3.9, 4.65), KN + V(.35, 0, 4.66), linse=38, blende=1.4, w=.3, kurve='lin'); return pose


# ------------------------------------------------------------ 719–726 Die Krone zerbricht
@szene7(719)
def s719(z):
    d = saal(z, 500, schwert=False, kael_ort=KN, licht_m=1.8, licht_k=.6, leon_=True); sm = d['s']['schwerter']; m, k = d['m'], d['k']; a, b, c, e = z.d * .17, z.d * .38, z.d * .60, z.d * .82; kr = b + .28; sw = c + .42; w_ = (1, .97, 1)
    R = [Risse(V(0, 5, 21), 34, 13, 3, w_, 3, .045), Risse(V(0, -23, .09), 32, 12, 9, w_, 3, .040, dreh=(pi / 2, 0, 0)), Risse(V(-31.7, -30, 20), 26, 9, 14, w_, 3, .045, dreh=(0, 0, pi / 2)), Risse(V(31.7, -24, 20), 26, 9, 16, w_, 3, .045, dreh=(0, 0, pi / 2))]; L = nachriss(0)
    D = [E.druckring(KN + V(0, 0, 0.5 + .6 * i), .03 + .16 * i, 42, 1.3, (1, .95, 1), 4) for i in range(3)]; lw = licht('AREA', V(0, -26, 34), 0, (1, .97, 1), 20, ziel=V(0, -20, 0))
    sk = splitter_krone(None, (0, 0, 0), 2.4); go = mat('MGold'); alt = [(o, list(o.data.materials)) for o in sk.children]; GO = objekt('SplGold', next(o for o in sk.children if o.type == 'MESH').data.copy(), eltern=sk, mats=()); GO.data.materials.clear(); GO.data.materials.append(go); F = E.Teilchen(V(0, 0, 0), 30, sw, 5, groesse=.06, st=4, farbe=(.7, .2, 1), dauer=.8, schwer=2); FK = E.Teilchen(M2 + V(0, -1, 12), 44, kr, 13, groesse=.10, st=3, farbe=(1, .75, .3), dauer=1.1); P0 = M2 + V(-4.6, -6.5, 8.6)
    for i, t_ in enumerate(F.teile): F.teile[i] = (t_[0], P0.copy(), *t_[2:])
    def pose(t):
        d['s']['flackern'](t, .9); verstreut(sm); st = math.exp(-2.4 * t); lw.data.energy = 60000 * (weich(t, 0, .06) * math.exp(-1.6 * t) + .10 * weich(t, a, z.d)); x = weich(t, .05, c)
        for i, r in enumerate(R): r.pose(x if i else min(1, x * 1.15))
        for r in L: r.pose(weich(t, b, e))
        for f in D: f(t)
        lebe(k, t, haar=.7 * st); k.hand('R', 'zeige' if t < a else 'faust'); greif(k, 'R', KN + V(.95, 2.1, 4.15), x=1 - weich(t, a, a + .5), pol=(-.2, -.7, -1)); schau(k, M2 + V(0, -2, 9), .35); k.mimik('ernst' if t < a else bl(k, t, 'genervt'), 'strich')
        u = t - kr; r_ = .35 * math.exp(-3 * max(0, u)) * (u > 0); kniend(d, t, wind=.8 * st, rumpf=(.20 - r_, .012 * S(t * 37), 0), kopf=(-.05 - .5 * r_, 0, .03 * S(t * 29)), armL=(-.9, -.35, -.3) if t >= a else (.1, -.4, -.3), ellL=.9 if t >= a else .2); m.hand('L', 'offen'); m.krone_bruch(u if u > 0 else None); m.mimik(1.9 if u < 0 else 1.0, .5 + .4 * (u > 0) * math.exp(-max(0, u))); FK.pose(t)
        y = max(0, t - c); sk.location = P0 + V(0, 0, .55 - .75 * y); sk.rotation_euler = (.3 * y, .5 * y + .3, 1.6 * y); sk.scale = (2.4 * (t > c - .02) + .001,) * 3; GO.hide_render = t >= sw
        for o, _ in alt: o.hide_render = t < sw
        F.pose(t); angst(d, t, M2 + V(0, 0, 10), .8 * st, mi=('schock', 'o'), f=('schock', 'o'))
    z.nachher = lambda t: dict(blitz=.85 * math.exp(-9 * t) if t < a else 0)
    z.cam(0, KN + V(-6.2, 2.6, 3.4), KN + V(.2, 0, 4.0), KN + V(-7.8, 3.0, 3.6), KN + V(.2, 0, 4.0), linse=27)
    z.cam(a, V(-9, -50, 20), V(0, -18, 8), V(-7, -51, 24), V(0, -18, 8), linse=23, w=.5)
    z.cam(b, M2 + V(-2.8, -10.8, 9.4), M2 + V(0, -.8, 10.0), M2 + V(-2.5, -9.8, 9.2), M2 + V(0, -.8, 9.9), linse=36)
    z.cam(c, P0 + V(-3.2, -3.5, .6), P0 + V(.2, 0, .20), P0 + V(-2.8, -3.0, -.1), P0 + V(.2, 0, -.25), linse=40, blende=.35, fokus=P0)
    z.cam(e, V(-15, -38, 4.2), V(0, -18, 8.5), V(-14.4, -37.4, 4.2), V(0, -18, 8.5), linse=23, w=.3); return pose


def nach719(z, **kw):
    """Aufbau nach dem Glockenschlag: Krone weg, feine Risse in der Luft, Kael vor dem knienden König."""
    d = saal(z, kw.pop('n', 450), schwert=False, kael_ort=KN, **kw); nachriss(1)
    if 'm' in d: d['m'].krone_bruch(9)
    return d


def ruhe(d, t, st=.9, kael_=True):
    d['s']['flackern'](t, st); verstreut(d['s']['schwerter'])
    if kael_ and 'k' in d: lebe(d['k'], t); schau(d['k'], M2 + V(0, -2, 9), .45); d['k'].mimik(bl(d['k'], t, 'genervt'), 'strich')


@szene7(720)
def s720(z):
    d = nach719(z); m, k = d['m'], d['k']; f = Fenster([('PASSIVE FÄHIGKEIT', .50, 'm'), ('ABSOLUTE UNSTERBLICHKEIT', .70, 'titel'), ('DAUERHAFT ENTFERNT', .66, 'titel')], 'lila', 7.4, abstand=1.2); O = KN + V(.3, 3.8, 7.0); f.wurzel.location = O; f.wurzel.rotation_euler = (-.10, 0, 0); q = z.bei('dauerhaft') - .05; o2, y2 = f.zeilen[1][0], f.zeilen[1][0].location.z; r = kasten('Strich', (1, .03, .06), 0, eltern=f.innen, ort=(0, -.08, y2), mats=[leuchtmat('StrichM', (1, .10, .16), 2.0)]); r.visible_shadow = False; letzte = f.zeilen[2][0]
    def pose(t):
        ruhe(d, t); kniend(d, t, kopf=(-.05, 0, .02 * S(t * 23))); m.mimik(.9, .35); f.pose(t, .0, .08, tempo=60); x = weich(t, q, q + .35); r.scale = (max(.001, 6.0 * x), 1, 1); r.location.x = -3.0 + 3.0 * x; r.hide_render = x <= 0; letzte.hide_render = t < q + .15
    z.cam(0, O + V(-1.4, -8.6, -.6), O + V(.05, 0, -.05), O + V(-1.1, -7.9, -.5), O + V(.05, 0, -.03), linse=35)
    z.cam(z.bei('Unsterblichkeit') + .35, KN + V(-1.0, 3.9, 4.7), KN + V(0, 0, 4.68), KN + V(-.8, 3.5, 4.7), KN + V(0, 0, 4.7), linse=38, blende=1.2)
    z.cam(z.bei('dauerhaft') - .30, O + V(-.6, -7.2, 0), O + V(0, 0, 0), O + V(-.5, -6.3, 0), O + V(0, 0, 0), linse=32); return pose


@szene7(721)
def s721(z):
    d = nach719(z, licht_m=1.9); m, k = d['m'], d['k']; b = z.bei('verspürt') - .1; H = M2 + V(2.5, -5.0, 6.3)
    def pose(t):
        ruhe(d, t, .8); zi = V(S(t * 43) + .5 * S(t * 71), S(t * 51 + 1), S(t * 47 + 2)) * .085; kniend(d, t, rumpf=(.26, .01 * S(t * 41), 0), kopf=(.22, 0, 0)); m.hand('L', 'offen'); greif(m, 'L', H + zi, pol=(.8, .2, -1)); greif(m, 'R', M2 + V(-2.9, -4.4, 5.4) - zi * .8); griff(d, (-.30, -.25, -.90)); schau(m, H, .6 * (1 - weich(t, b, b + .4))); schau(m, KN + V(0, 0, 4.7), weich(t, b + .2, b + .8) * .8); m.mimik(.75 + .2 * S(t * 19), .18 + .06 * S(t * 33)); angst(d, t, M2 + V(0, 0, 9))
    z.cam(0, M2 + V(3.4, -14.0, 7.6), M2 + V(.2, -3, 7.2), M2 + V(3.0, -12.8, 7.6), M2 + V(.2, -3, 7.4), linse=40, blende=.7, fokus=H)
    z.cam(b, M2 + V(-3.6, -11.6, 7.2), M2 + V(0, -1.6, 8.2), M2 + V(-3.2, -10.3, 7.4), M2 + V(0, -1.6, 8.4), linse=40); return pose


@szene7(722)
def s722(z):
    d = nach719(z, licht_m=1.8); m, k = d['m'], d['k']; b = z.bei('Diese', 2) - .15; c = max(b + .9, z.bei('Präsenz') + .3); ho = leer('Kranz', None, KN + V(0, -1.6, 4.9)); LM, hell = leuchtregler('KranzL', (1, .90, .70), 0.); ri = [ring('KrR', r, dk, n=90, eltern=ho, mats=[LM]) for r, dk in ((1.75, .045), (2.15, .02))]; st = [flaeche('KrSt', [(-.09, 2.3), (.09, 2.3), (0, 3.5 if i % 3 else 4.3)], .01, eltern=ho, dreh=(0, 2 * pi * i / 12, 0), mats=[LM]) for i in range(12)]; lk = licht('POINT', KN + V(0, -2.2, 5.5), 0, (1, .86, .60), 1.0)
    for o in ri + st: o.visible_shadow = False
    def pose(t):
        ruhe(d, t, .85); x = weich(t, b + .12, b + .45) * (1 - weich(t, c - .12, c + .1)); hell(1.9 * x); ho.scale = (max(.001, .7 + .3 * x) if x > .01 else .001,) * 3; ho.rotation_euler = (0, .15 * t, 0); lk.data.energy = 1500 * x
        k.mimik('ernst' if x > .3 else bl(k, t, 'genervt'), 'strich'); w = weich(t, 0, z.d); kniend(d, t, rumpf=(.20 + .10 * w, 0, 0), kopf=(.02, 0, 0), armL=(-.35, -.35, -.3), ellL=.5); m.hand('L', 'offen'); schau(m, KN + V(0, 0, 4.7), .8); m.mimik(1. + .5 * w, z.laut(t) * .8); angst(d, t, KN + V(0, 0, 5))
    z.cam(0, M2 + V(-3.0, -13.4, 6.6), M2 + V(0, -1.8, 8.0), M2 + V(-2.7, -12.2, 6.7), M2 + V(0, -1.8, 8.1), linse=38)
    z.cam(b, KN + V(.6, 6.6, 4.5), KN + V(0, 0, 4.75), KN + V(.5, 5.6, 4.6), KN + V(0, 0, 4.8), linse=36)
    z.cam(c, M2 + V(1.5, -10.6, 7.4), M2 + V(0, -1.8, 8.1), M2 + V(1.2, -9.6, 7.5), M2 + V(0, -1.8, 8.2), linse=44); return pose


def verneigt(d, t, x=1., auf=0.):
    """Malzar verneigt sich: rechte Faust auf dem Boden, linke auf der Brust. auf = Kopf wieder heben."""
    m = d['m']; lebe(m, t, **{**KNIET, 'rumpf': (.20 + .42 * x - .22 * auf, 0, 0), 'kopf': (.10 + .45 * x - .75 * auf, 0, 0)}); greif(m, 'R', M2 + V(-3.9, -4.9, 1.75), x=x, pol=(-.8, .4, -.4)); greif(m, 'L', basis_matrix(m.rumpf) @ V(-.12, -.98, 1.25), x=x, pol=(1, .1, -.5)); m.hand('L', 'faust'); m.hand('R', 'faust')


@szene7(723)
def s723(z):
    d = nach719(z, licht_m=1.7); m, k, ks = d['m'], d['k'], d['ks']; a, b = z.d * .12, z.d * .40; A_ = M2 + V(-3.5, -5.6, 5.4); T = .58; F = bodenstaub(V(A_.x, A_.y, .1), a + T, 10, .12, 5)
    def pose(t):
        ruhe(d, t, .85); x = weich(t, b - .05, b + .95); verneigt(d, t, x)
        if t < a + .3: greif(m, 'R', A_, x=1 - weich(t, a + .15, a + .3)); m.hand('R', 'faust' if t < a else 'offen')
        u = t - a
        if u < 0: griff(d)
        else: p = min(1, u / T); n = max(0, u - T); h_ = abs(S(n * 9)) * math.exp(-5 * n) * 1.1; ks.wurzel.location = V(A_.x - .5 * min(u, 1.), A_.y - .6 * min(u, 1.), .55 + (A_.z - .8) * (1 - p * p) + h_); ks.wurzel.rotation_euler = (.9 * (1 - p) + .3 * h_, .25 * h_, .5 + 1.2 * min(u, 1.1)); ks.wurzel.scale = (2.5,) * 3
        if t < b: k.wurzel.location.z = -90
        m.mimik(.9, .1); F.pose(t); angst(d, t, M2 + V(0, 0, 8), mi=('weit', 'o'), f=('weit', 'o'))
    z.cam(0, V(-11.5, -23.6, 1.8), V(-3.4, -19.0, 2.9), V(-11.0, -23.4, 1.4), V(-3.6, -19.2, 1.7), linse=34)
    z.cam(b, V(-15, -30, 4.5), V(0, -17.2, 5.4), V(-13.6, -28.9, 4.2), V(0, -17.4, 4.9), linse=27, w=.5); return pose


def griff_liegt(d): ks = d['ks']; ks.wurzel.location = (-4.1, -20.2, .55); ks.wurzel.rotation_euler = (0, 0, 1.82); ks.wurzel.scale = (2.5,) * 3


@szene7(724)
def s724(z):
    d = nach719(z, licht_m=1.8); m, k = d['m'], d['k']; b = z.bei('zurückgekehrt') - .15
    def pose(t):
        ruhe(d, t, .9); verneigt(d, t, 1, weich(t, 0, .7)); griff_liegt(d); m.mimik(1.05, z.laut(t) * .7); angst(d, t, M2 + V(0, 0, 8))
    z.cam(0, None, None, linse=38, bahn=lambda x, t: (M2 + V(2.0 - .3 * x, -12.0 + x, 5.4), kopfort(m) + V(0, 0, -.5), 0.))
    z.cam(b, KN + V(5.0, -6.0, 3.8), M2 + V(-.6, -3, 5.4), KN + V(4.6, -5.4, 3.8), M2 + V(-.6, -3, 5.4), linse=28); return pose


@szene7(725)
def s725(z):
    d = nach719(z, licht_m=1.5, leon_=True, n=550); m, k = d['m'], d['k']; b = z.sprich + .1; li = spot(V(0, -20, 45), V(0, -18, 0), 30000, (.80, .74, 1), .42, 3)
    def pose(t):
        ruhe(d, t, .9); verneigt(d, t, 1, 1 - weich(t, 0, z.sprich)); griff_liegt(d); m.mimik(1., z.laut(t) * .7); angst(d, t, KN + V(0, 0, 5), mi=('schock', 'o'), f=('schock', 'o'))
    z.cam(0, None, None, linse=38, bahn=lambda x, t: (M2 + V(-3.2 + .3 * x, -12.0 + .8 * x, 4.9), kopfort(m) + V(0, 0, -.5), 0.))
    z.cam(b, V(-11, -37, 6.0), V(0, -18.5, 5.0), V(-14, -52, 13), V(0, -21, 5.5), linse=25, kurve='weich', w=.4); return pose


@szene7(726)
def s726(z):
    d = nach719(z, licht_k=.62); m, k = d['m'], d['k']; b = z.bei('was') if 'was' in z.text else z.sprich * .6; c = z.sprich + .22
    def pose(t):
        ruhe(d, t, .9, False); lebe(k, t); verneigt(d, t, 1); griff_liegt(d); m.mimik(1, .05); x = weich(t, c, c + .22) * (1 - weich(t, z.d - .30, z.d - .08)); schau(k, M2 + V(0, -4, 6), .5); k.kopf.rotation_euler.z += .85 * x; k.kopf.rotation_euler.y += .10 * weich(t, b - .15, b + .1) * (1 - x); k.mimik('weit' if t < .22 else ('zu' if abs(t - c - .03) < .05 else 'braue'), z.mund(t, 'klein' if t > b else 'strich', ruhig=t < b)); angst(d, t, KN + V(0, 0, 5), mi=('schock', 'o'), f=('schock', 'o'))
    z.cam(0, KN + V(-1.1, 5.0, 4.6), KN + V(0, 0, 4.66), KN + V(-.8, 4.1, 4.7), KN + V(0, 0, 4.72), linse=40, blende=1.1, kurve='raus'); return pose
