"""Szene 6: Der vergessene König (601–618). Helfer hier benutzt auch Szene 8."""
from szenen.werkzeug import *
from mathutils import Quaternion

# ------------------------------------------------------------ Plätze (REGIE.md)
V = Vector
K_, MI, FI, LW = V((0, -42, 0)), V((2.9, -46.4, 0)), V((-4.2, -51, 0)), V((29.5, -42, 0))
LE0, KB = V((-.6, -36.5, 0)), V((3.9, -55.5, 0))              # Leon steht vorn, Kael trödelt hinten
M1 = V((2, -24.5, 0))                                        # Malzar beim Schlag
FAUST, SPITZE = V((-5.5, -1.3, 11.2)), V((-7.6, -12.2, .2))   # Schwert am Thron
KOPF_TH = V((0, .8, 15.0))                                   # Malzars Gesicht im Sitzen
FING, HEFT = K_ + V((.90, 1.35, 5.50)), K_ + V((.25, 13.7, 7.6))   # wie in Szene 7: hier klemmt die Klinge zwischen Kaels Fingern


def mixp(a, b, x):
    """Zwei Haltungen mischen."""
    out = {}
    for k in set(a) | set(b):
        n = (0, 0, 0) if isinstance(a.get(k, b.get(k)), tuple) else 0.
        out[k] = misch(a.get(k, n), b.get(k, n), x)
    return out


def saal(n=600, frei_=(), **kw): return W.thronsaal(n, frei_=[(-10, -46, 9, 12), (18, -47, 13, 9), *frei_], **kw)


def malzlicht(ziel, dreh=0., st=.62, abstand=15): return licht3(ziel, st, dreh, warm=(1, .66, .46), kalt=(.52, .32, 1), abstand=abstand, gr=3.2, kante=1.3)


def kinderlicht(ort, dreh=pi, st=.6, h=4.2, abstand=7): return licht3(V(ort) + V((0, 0, h)), st, dreh, abstand=abstand, warm=(1, .74, .55), kalt=(.55, .40, 1))


def sack(k): return rucksack(k.rumpf, (0, 1.0, 1.15), (.78, .78, .82), .95, (0, 0, pi))


def rotaugen(m):
    """Malzars Augen wirklich rot statt überstrahlt weiß."""
    alt = m._auge; m._auge = lambda x: alt(min(x, 1.25) * .40); m.mimik(); return m


def speer(name, lang, r, saat):
    """Gerader Eisspeer (eiszapfen verdreht lange Zapfen in sich, deshalb klein bauen und vergrößern)."""
    f = lang / .5; o = eiszapfen(name, .5, r / f, saat=saat); o['f'] = f; return o


def koenig(s, **kw):
    """Malzar mit Schwert auf dem Thron."""
    m = rotaugen(Malzar(**kw)); grund(m, ort=s['thron_sitz'], drehung=0, **P['sitzt']); return m, Koenigsschwert()


def sitzen(m, ks, t, stuetz=1., augen=1., maul=0., kopf=(.05, .10, .06), faust=None, **p):
    """Der König sitzt: rechte Faust am Schwertgriff, das Kinn gelangweilt auf der linken."""
    lebe(m, t, kopf=kopf, **p); greif(m, 'R', faust or FAUST); schwert_zu(ks, m, SPITZE)
    if stuetz > 0: greif(m, 'L', KOPF_TH + V((1.62, -.10, -2.15)), x=stuetz, pol=(1, -.1, -1))
    m.mimik(augen, maul)


def klinge(ks, m, ziel, rolle=pi / 2):
    """Schwert in der Faust, Spitze auf ziel, Schneide nach unten gedreht."""
    schwert_zu(ks, m, ziel); ks.wurzel.rotation_euler = (ks.wurzel.rotation_euler.to_quaternion() @ Quaternion((0, 1, 0), rolle)).to_euler()


def hieb(m, ks, t, x):
    """Malzar bei M1: x = 0 Schwert hoch über dem Kopf, 1 = Klinge zwischen Kaels Fingern."""
    a = dict(beinL=-.15, knieL=.15, beinR=.15, knieR=.10, huefte=(0, 0, -.03), rumpf=(-.14, 0, .10)); b = dict(beinL=-.5, knieL=.5, beinR=.35, knieR=.3, huefte=(0, 0, -.15), rumpf=(.36, 0, -.15))
    lebe(m, t, **mixp(a, b, x), armR=(-2.1, .1, .25), ellR=.25, armL=(-.5, -.5, -.5), ellL=.9, wind=.25 + .5 * x * (1 - x) * 4)
    f0, f1 = V((-2.9, -25.2, 13.9)), HEFT; greif(m, 'R', f0.lerp(f1, x)); o = handort(m, 'R'); d1 = (FING - f1).normalized(); w = misch(-.45, math.atan2(-d1.y, d1.z), x); r = d1.x * x + .10 * (1 - x); d = V((r, -S(w) * (1 - r * r) ** .5, C(w) * (1 - r * r) ** .5)); klinge(ks, m, o + d.lerp((FING - o).normalized(), min(1, x) ** 4) * 20)      # am Ende genau auf die Finger


def haelt(k, t, wind=0., **p):
    """Kael hält die Klinge mit zwei Fingern der rechten Hand fest."""
    lebe(k, t, wind=wind, **p); k.hand('R', 'zwei'); sch = basis_matrix(k.rumpf) @ V((-1.30, 0, 1.72)); greif(k, 'R', FING - (FING - sch).normalized() * .34, pol=(-1, .1, -.6))


def fliegen(a, b, c, u): return V(a).lerp(V(b), u).lerp(V(b).lerp(V(c), u), u)


def krater(ruhig=True):
    """Aufprallstelle an der rechten Wand mit Rissen und Brocken. Gibt zeige(an) zurück."""
    e = leer('Krater', ort=(31.95, -42, 8.6)); D = mat('KraterD', (.012, .011, .016), rau=.95, korn=.6, korngroesse=3); B_ = mat('KraterB', (.075, .068, .095), rau=.85, korn=.6, korngroesse=2); rnd = random.Random(12); o = [kugel('KrM', 2.5, eltern=e, skal=(.10, 1, 1.12), mats=[D])]
    for i in range(20):
        a = 2 * pi * i / 20 + rnd.uniform(-.1, .1); r = rnd.uniform(2.2, 3.2); g = rnd.uniform(.5, 1.3); q = brocken('KrB', (.5, g, g * .8), saat=i, eltern=e, ort=(-.12, C(a) * r, S(a) * r), mats=[B_]); q.rotation_euler = (a, rnd.uniform(-.5, .5), 0); o.append(q)
    for i in range(16): g = rnd.uniform(.25, .8); o.append(brocken('KrF', (g, g * 1.2, g * .8), saat=40 + i, ort=(rnd.uniform(27.3, 31.2), -42 + rnd.choice((-1, 1)) * rnd.uniform(1.7, 4.6), g * .3), mats=[B_]))
    r = Risse((31.9, -42, 8.6), 8.5, n=11, saat=7, farbe=(.004, .003, .007), st=1, dick=.055, dreh=(0, 0, pi / 2)); r.pose(1)
    def zeige(an):
        for q in o: q.hide_render = not an
        r.pose(1 if an else 0)
    return zeige


BEWUSSTLOS = {**P['boden'], 'kopf': (.42, .22, .12), 'rumpf': (-.10, .05, 0), 'armR': (-.15, .30, .3), 'armL': (-.22, -.35, -.3), 'ellR': .25, 'ellL': .35}


class Kinder:
    """Die vier an ihren Plätzen. wer = Auswahl aus 'KLMF', knie = Finn kniet, lage = Leon liegt schon an der Wand."""
    ORT = dict(L=LE0, M=MI, F=FI, K=KB); BAU = dict(L=leon, M=mira, F=finn, K=lambda: kael(True))
    def __init__(s, wer='KLMF', knie=True, lage=False, hell=.55, ort={}):
        s.f = {}; s.knie, s.lage = knie, lage
        for n in wer:
            f = s.BAU[n](); o = V(ort.get(n, s.ORT[n])); d = pi; h = 'locker'
            if n == 'K': h = 'taschen'; sack(f)
            if n == 'F' and knie: h = 'kniet'
            if n == 'L' and lage: o, d = LW, -pi / 2; grund(f, ort=o, drehung=d, **BEWUSSTLOS)
            else: grund(f, ort=o, drehung=d, **P[h])
            s.f[n] = f; setattr(s, n, f)
            if hell: kinderlicht(o, d, hell, 4.2 if n != 'F' else 2.8)

    def pose(s, t, wind=0., nicht=''):
        for n, f in s.f.items():
            if n in nicht: continue
            if n == 'F': lebe(f, t, wind, **(dict(armR=(-.75, .2, .55), armL=(-.75, -.2, -.55), ellR=1.25, ellL=1.25, rumpf=(.08 + .02 * S(t * 31), 0, 0)) if s.knie else dict(rumpf=(.05, .02 * S(t * 33), 0)))); f.mimik(bl(f, t, 'angst'), 'welle')
            elif n == 'M': lebe(f, t, wind, armR=(-.35, .15, .3), ellR=.8, armL=(-.3, -.15, -.3), ellL=.7); f.mimik(bl(f, t, 'angst'), 'strich'); schau(f, KOPF_TH, .8)
            elif n == 'L': lebe(f, t, wind if not s.lage else 0, atem=1.4); f.mimik('zu', 'klein') if s.lage else f.mimik(bl(f, t, 'offen'), 'strich')
            else: lebe(f, t, wind * .7); f.mimik(bl(f, t, 'genervt'), 'strich')


def gesicht(o, d, x=.8, ab=5., h=4.66, dz=.25, ziel=None):
    """Ort und Ziel einer Gesichtsaufnahme: ab = Abstand, x seitlich."""
    return rel(o, d, x, -ab, h + dz), ziel or rel(o, d, 0, 0, h - .05)


# ------------------------------------------------------------ 601 Die Steintür
@szene(601)
def s601(z):
    h = W.hoehle(portal=False); h['rot'](1, .8); O = dict(L=V((-2.2, 50, 0)), M=V((1.0, 49, 0)), F=V((3.9, 47.2, 0)), K=V((-4.9, 47.6, 0))); ki = Kinder(knie=False, hell=0, ort=O); d = z.d; a, b = d * .42, d * .70
    vi = licht('AREA', (0, 64, 10), 0, (.60, .26, 1), 12, ziel=(0, 48, 3)); kl = [licht('AREA', (s * 9, 42, 8), 900, (1, .16, .10), 4, ziel=(0, 48, 3)) for s in (-1, 1)]; F = E.Teilchen((0, 71, 29), 46, .25, 5, 'brocken', groesse=.45, richtung=(0, -.5, .2), streu=1.4, schwer=8, dauer=3.5, mats=[mat('TorBr', (.05, .048, .06), rau=.9)])
    def pose(t):
        x = weich(t, .15, d * 1.15); h['tuer'](x); vi.data.energy = 5200 * min(1, x * 1.5); F.pose(t); ki.pose(t, .35 * x)
        for f in ki.f.values(): schau(f, (0, 74, 13), .8)
        ki.L.mimik(bl(ki.L, t, 'weit'), 'klein'); ki.M.mimik(bl(ki.M, t, 'weit'), 'o'); ki.F.mimik('schock', 'welle')
    z.cam(0, (-7, 28, 2.6), (0, 74, 14.5), (-5, 31, 2.9), (0, 74, 15), linse=22, bahn=erschuettert((-4.5, 33, 3.4), (0, 72, 10.5), (-3.0, 36, 3.2), (0, 72, 12.5), .2, .16))
    z.cam(a, (3.2, 62.5, 3.6), (-.5, 48, 4.0), (2.0, 61.0, 3.8), (-.5, 48, 4.1), linse=30, blende=3)
    z.cam(b, (0, 33, 7.2), (0, 74, 9.0), (0, 36, 6.6), (0, 74, 9.8), linse=24); return pose


# ------------------------------------------------------------ 602 Flug durch den Saal
@szene(602)
def s602(z):
    s = saal(950, frei_=[(-13, -50, .1, .1)]); m, ks = koenig(s); malzlicht((0, 1, 12), 0, .5); d = z.d; a, b = d * .46, d * .66
    def pose(t): s['flackern'](t); sitzen(m, ks, t, 0, augen=0, kopf=(.42, .06, 0)); s['schwerter'].pose(t)
    def flug(x, t): e = .55 * x + .45 * weich(x); return (misch(-15.5, -7, e), misch(-69, -33, e), 7.0 + .9 * S(e * pi)), (misch(-3, 0, e), misch(-20, 0, e), misch(7.5, 11, e)), misch(-.10, .04, e)
    z.cam(0, (0, 0, 0), (0, 0, 1), linse=22, bahn=flug)
    z.cam(a, (14.5, -50.5, 7.6), (30.5, -49, 12.4), (16.5, -49, 8.4), (30.5, -49, 13.6), linse=29)
    z.cam(b, (1.5, -27, 4.6), (0, 0, 12.4), (.6, -18.5, 7.4), (0, 0, 13.2), linse=27); return pose


# ------------------------------------------------------------ 603 Statusfenster
@szene(603)
def s603(z):
    s = saal(260); m, ks = koenig(s); malzlicht((0, 1, 12), 0, .5); d = z.d; b = d * .70
    f = Fenster([('MALZAR', 1.15, 'titel'), ('DER VERGESSENE KÖNIG', .74, 'm'), ('LEVEL|9.999', .82, 'paar'), ('RANG|SS', .82, 'paar'), ('PASSIVE FÄHIGKEIT:', .68, 'm'), ('ABSOLUTE', .92, 'titel'), ('UNSTERBLICHKEIT', .92, 'titel')], 'lila', 6.8, abstand=1.22); f.wurzel.location = (6.0, -7.0, 11.9); f.wurzel.rotation_euler = (0, 0, .16); f.wurzel.scale = (1.06,) * 3
    def pose(t):
        s['flackern'](t); au = weich(t, b + .12, b + .30) * (1 + feder(t, b + .3, .7, 4, 7)) if t > b else 0.; kp = weich(t, b, b + .45)
        sitzen(m, ks, t, 0, augen=au * 1.3, kopf=(misch(.40, .02, kp), misch(.06, 0, kp), 0)); f.pose(t, .02, .10, tempo=110)
    z.cam(0, (2.6, -20.5, 11.0), (3.4, 0, 12.2), (2.8, -19.6, 11.1), (3.5, 0, 12.2), linse=28)
    z.cam(b, (1.5, -7.6, 13.6), (0, .6, 15.0), (1.1, -6.6, 13.9), (0, .6, 15.1), linse=36, blende=2); return pose


# ------------------------------------------------------------ 604 Die Stimme
@szene(604)
def s604(z):
    s = saal(420); m, ks = koenig(s); malzlicht((0, 1, 12), 0, .55); ki = Kinder(knie=False); a = z.bei('schickt') - .05; b = z.bei('Kinder') + .12; f = ki.F; H = K_ + V((0, 0, 24)); D1 = E.Teilchen((1.5, -33, 20), 60, .25, 5, 'brocken', groesse=.17, richtung=(0, 0, -.2), streu=1.6, schwer=5, dauer=4, mats=[mat('Riesel', (.20, .18, .25), rau=.9)]); D2 = E.Teilchen((-7, -56, 9), 46, b - .5, 3, 'brocken', groesse=.11, richtung=(0, 0, -.2), streu=1.6, schwer=4, dauer=3, mats=[mat('Riesel', (.20, .18, .25), rau=.9)])
    def pose(t):
        s['flackern'](t); sitzen(m, ks, t, 1, 1.1, z.laut(t)); ki.pose(t, 0, 'F'); D1.pose(t); D2.pose(t); x = weich(t, b + .10, b + .42); w = feder(t, b + .42, .10, 4, 6)
        lebe(f, t, **mixp(dict(armR=(-.1, .2, .4), armL=(-.1, -.2, -.4), ellR=.4, ellL=.4, rumpf=(.02, .03 * S(t * 34), 0)), {**P['kniet'], 'armR': (-.75, .2, .55), 'armL': (-.75, -.2, -.55), 'ellR': 1.25, 'ellL': 1.25, 'rumpf': (.10, .02 * S(t * 37), 0)}, x)); f.wurzel.location.z = -abs(w) * .0; f.mimik('angst' if x < .5 else 'schock', 'welle'); ki.L.mimik('weit', 'strich')
    z.cam(0, (2.2, -10.5, 12.4), (.3, .6, 14.3), (1.7, -9.2, 12.8), (.3, .6, 14.4), linse=33, blende=2.8, w=1.5)
    z.cam(a, (7.0, -3.2, 17.0), (.2, -45, 1.4), (5.6, -5.4, 15.8), (.2, -45, 1.8), linse=44, w=1.6)
    z.cam(b, rel(FI, pi, -2.6, -6.6, 3.1), rel(FI, pi, 0, 0, 3.0), rel(FI, pi, -2.2, -5.7, 2.6), rel(FI, pi, 0, 0, 2.5), linse=32, blende=2, w=1.5); return pose


# ------------------------------------------------------------ 605 Leon überspielt seine Angst
@szene(605)
def s605(z):
    s = saal(420); m, ks = koenig(s); malzlicht((0, 1, 12), 0, .55); ki = Kinder(); l = ki.L; a = z.s[1]; b = z.bei('Haufen') - .05; c = z.bei('einschüchtern') - .05; T = Tropfen(l); LE = LE0
    def pose(t):
        s['flackern'](t); sitzen(m, ks, t, 1); ki.pose(t, 0, 'L'); zi = .060 * S(t * 46) * (1 if t > a else .5); x = weich(t, a - .1, a + .25); y = weich(t, c - .30, c)
        p = mixp(P['stolz'], dict(armR=(-1.5, .05, .1), ellR=.05, armL=(.35, -.55, -.9), ellL=1.5, rumpf=(.05, 0, .10)), x); p = mixp(p, dict(armR=(-.55, .35, .45), ellR=1.75, armL=(.25, -.4, -.5), ellL=.9, rumpf=(.04, 0, .05)), y)
        lebe(l, t, **{**p, 'beinR': zi * 2, 'knieR': abs(zi) * 2.4, 'beinL': -zi * .8}); l.hand('R', 'zeige' if a < t < c else 'faust'); schau(l, KOPF_TH, .55); l.mimik(bl(l, t, 'wuetend'), z.mund(t, zu='zaehne', laut_=t > a)); T.pose((t / z.d * 1.3) % 1)
    z.cam(0, *gesicht(LE, pi, 1.5, 5.4), *gesicht(LE, pi, 1.2, 4.8), linse=36, blende=1.6)
    z.cam(a, rel(LE, pi, -2.6, 9.4, 5.6), (-.9, -2, 8.6), rel(LE, pi, -2.3, 8.3, 5.5), (-.9, -2, 9.2), linse=26)
    z.cam(b, rel(LE, pi, 2.0, -4.6, 1.2), rel(LE, pi, 0, 0, 1.05), rel(LE, pi, 1.6, -4.2, 1.2), rel(LE, pi, 0, 0, 1.1), linse=36, blende=2)
    z.cam(c, rel(LE, pi, -1.9, -6.2, 2.7), rel(LE, pi, 0, 0, 4.0), rel(LE, pi, -1.6, -5.2, 2.9), rel(LE, pi, 0, 0, 4.2), linse=30, blende=2); return pose


# ------------------------------------------------------------ 606–608 Solar Explosion
def sonne(r=3.0, st=42000): return E.energiekugel('Sonne', (1, .88, .50), (1, .30, .02), 1.9, r, licht_st=st)
HOCH = {**P['jubel'], 'rumpf': (-.10, 0, 0), 'kopf': (-.10, 0, 0)}


@szene(606)
def s606(z):
    s = saal(420); m, ks = koenig(s); malzlicht((0, 1, 12), 0, .4); ki = Kinder(); l = ki.L; d = z.d; a, b = d * .40, d * .74; e, sz = sonne(); G = W.Glut(LE0 + V((0, 0, 7)), (9, 9, 14), 210, (1, .42, .05), 1.7, .028, 3, 5); so = LE0 + V((0, .6, 10.6))
    def pose(t):
        x = weich(t, .1, d * .95); s['flackern'](t, 1 - .5 * x); sitzen(m, ks, t, 1); ki.pose(t, .7 * x, 'L'); G.pose(t); e.location = so + V((0, 0, .15 * S(t * 9))); e.rotation_euler = (0, 0, t * 2); sz(misch(.10, 1, x), 1 + .2 * S(t * 23))
        lebe(l, t, wind=.9 * x, **mixp(P['stolz'], HOCH, weich(t, -.28, .22))); l.hand('R', 'offen'); l.hand('L', 'offen'); l.mimik('wuetend', 'zaehne'); ki.K.mimik('kneif' if t > b + .25 else 'genervt', 'strich'); ki.M.mimik('weit', 'o')
    z.cam(0, rel(LE0, pi, 2.4, -9.0, 2.0), rel(LE0, pi, 0, 0, 6.3), rel(LE0, pi, 2.0, -10.4, 1.8), rel(LE0, pi, 0, 0, 7.0), linse=22)
    z.cam(a, (-13.5, -55, 6.6), (1.2, -24, 9.0), (-12.0, -53, 7.0), (1.2, -24, 9.4), linse=23)
    z.cam(b, rel(KB, pi, -1.5, -6.3, 4.5), rel(KB, pi, 0, 0, 4.2), rel(KB, pi, -1.3, -5.7, 4.5), rel(KB, pi, 0, 0, 4.25), linse=34, blende=2); return pose


@szene(607)
def s607(z):
    s = saal(420); m, ks = koenig(s); malzlicht((0, 1, 12), 0, .5); ki = Kinder(); l = ki.L; e, sz = sonne(); b = max(.42, min(z.bei('Explosion') + .06, z.d - .5)); so = LE0 + V((0, .6, 10.6)); zi = V((0, -3, 12)); T = E.tempostriche(26, farbe=(1, .75, .35), st=1.5)
    def pose(t):
        x = weich(t, b - .22, b + .08); u = max(0, t - b) / max(.3, z.d - b); s['flackern'](t, .5); sitzen(m, ks, t, 1); ki.pose(t, .8, 'L'); e.location = so.lerp(zi, min(1, u ** 1.5) * .86); e.rotation_euler = (0, 0, t * 3); sz(1 + .12 * S(t * 30), .42)
        lebe(l, t, wind=1, **mixp({**HOCH, 'rumpf': (-.22, 0, 0)}, {**P['wirft'], 'armL': (-1.5, -.1, -.1), 'ellL': .1, 'kopf': (0, 0, 0)}, x)); [l.hand(q, 'offen') for q in 'RL']; l.mimik('wuetend', z.mund(t, zu='schrei', laut_=True))
    z.cam(0, rel(LE0, pi, .9, -4.8, 3.6), rel(LE0, pi, 0, 0, 4.9), rel(LE0, pi, .7, -4.0, 3.9), rel(LE0, pi, 0, 0, 4.85), linse=29, blende=2.4, w=2)
    z.cam(b, rel(LE0, pi, -3.0, 9.5, 4.4), (0, -3, 9.5), rel(LE0, pi, -2.6, 7.6, 4.2), (0, -3, 10.6), linse=25, w=3, schnell=True); return pose


@szene(608)
def s608(z):
    s = saal(420); ki = Kinder(); d = z.d; h = .16; a, b = d * .34, d * .66; zi = V((0, -3.5, 11)); e, sz = sonne(st=90000); rnd = random.Random(4); R = E.Rauch([(rnd.uniform(-15, 15), rnd.uniform(-14, -5), rnd.uniform(4, 19), rnd.uniform(14, 21)) for _ in range(26)], 'SonnenRauch', farbe=(.10, .075, .07), glut=(1.0, .42, .07), deckung=.9)
    R2 = E.Rauch([(rnd.uniform(-14, 14), rnd.uniform(-34, -22), rnd.uniform(1, 9), rnd.uniform(10, 16)) for _ in range(14)], 'SonnenRauch'); F = E.Teilchen(zi, 130, h, 40, 'funken', (1, .55, .12), 6, .34, (0, -.6, .2), 1.1, 6, dauer=2.4); B1 = E.Teilchen(zi, 60, h, 30, 'brocken', groesse=.8, richtung=(0, -.7, .3), streu=.9, schwer=14, dauer=3.2, mats=[mat('ExBr', (.06, .05, .07), rau=.9)]); D = [E.druckring(zi, h + .05 * i, 26 - 5 * i, .8, (1, .50, .12), 1.5, ax) for i, ax in enumerate(((0, 0, 0),))]
    def pose(t):
        u = t - h; x = raus(t, h, h + .55); s['flackern'](t, .4); e.location = zi; e.rotation_euler = (0, 0, t * 2); sz(misch(.9, 2.5, x) * (1 - weich(t, h + .35, h + .9)), 2.2 * math.exp(-max(0, u - .4) * 1.0)); di = weich(t, h + .1, h + .7); R.pose((0, -60, 8), di, .5 + .7 * raus(t, h, h + 2.2), 2.5 * max(0, u)); FE.pose((10, -50, 8), rampe(t, h, h + .08) * (1 - .9 * weich(t, a + .1, b + .3)), .35 + 1.0 * raus(t, h, h + .9), 2.0 * max(0, u)); gl.data.energy = 8500 * rampe(t, h, h + .1) * (1 - .93 * weich(t, a + .3, b + .4)); R2.pose((0, -60, 8), weich(t, a, b) * .9, .6 + .5 * raus(t, a, d), 1.0 * max(0, u)); F.pose(t); B1.pose(t); [q(t) for q in D]
        st = 1 - weich(t, b + .3, d); ki.pose(t, 1.0 * st, 'LMF')
        for n, f in (('L', ki.L), ('M', ki.M), ('F', ki.F)):
            g = {**P['locker'], **({} if n != 'F' else P['kniet'])}; lebe(f, t, 1.0 * st, **{**g, 'armR': (-.85, .45, .5), 'armL': (-.35, -.5, -.5), 'ellR': 1.05, 'ellL': .9, 'rumpf': (.22 * st, 0, 0), 'kopf': (.1, 0, 0)}); f.mimik('kneif', 'zaehne')
        lebe(ki.K, t, .9 * st); ki.K.mimik('kneif' if st > .5 else 'genervt', 'strich')
    FE = E.Rauch([(3.2 * C(i * 2.4) * (1 + i % 3), -4.5 - (i % 4) * 1.6, 11 + 2.6 * S(i * 2.4) * (1 + i % 3), 9 + 4 * (i * .618 % 1)) for i in range(20)], 'FeuerWolke', farbe=(.42, .05, .004), glut=(2.4, 1.05, .22), deckung=1.0); gl = licht('AREA', (0, -14, 12), 0, (1, .50, .12), 12, ziel=(0, -44, 3)); fo0 = [V(o.location) for o, g in FE.l]
    z.nachher = lambda t: dict(blitz=max(0, 1 - abs(t - h - .05) / .16) * .95 + .35 * max(0, 1 - abs(t - a) / .10), gluehen=.8)
    z.cam(0, (0, 0, 0), (0, 0, 1), linse=22, w=2, bahn=erschuettert((12, -44, 6.5), (0, -4, 10.5), (13, -49, 7.2), (0, -4, 10.5), h, .9))
    z.cam(a, (0, 0, 0), (0, 0, 1), linse=25, w=3, bahn=erschuettert((3.9, -27.5, 4.1), (.2, -42, 3.7), (3.6, -28.5, 4.1), (.2, -42, 3.7), a, .7))
    z.cam(b, (7.0, -66, 6.6), (0, -20, 7.6), (6.0, -64, 6.2), (0, -20, 7.9), linse=25, w=1.5); return pose


# ------------------------------------------------------------ 609–611 Enttäuschend
def rauchrest(saat=4, n=18):
    rnd = random.Random(saat); return E.Rauch([(rnd.uniform(-12, 12), rnd.uniform(-13, -5), rnd.uniform(3, 17), rnd.uniform(9, 14)) for _ in range(n)], 'RestRauch', farbe=(.085, .070, .095), glut=(.50, .22, .12), deckung=.9)


@szene(609)
def s609(z):
    s = saal(420); ki = Kinder(); l = ki.L; R = rauchrest(); g = W.Glut(LE0 + V((0, 4, 5)), (14, 14, 12), 90, (1, .45, .08), 2.2, .04, 6, 1)
    def pose(t):
        s['flackern'](t, .8); R.pose(LE0 + V((0, -8, 5)), 1, 1.1, .5 * t); ki.pose(t, .1, 'L'); g.pose(t); q = S(t * 7.5)
        lebe(l, t, .15, atem=5, **mixp(P['locker'], dict(armR=(-.55, .25, .2), armL=(-.55, -.25, -.2), ellR=.5, ellL=.5, rumpf=(.22 + .05 * q, 0, 0), kopf=(-.16 - .03 * q, .06, 0), huefte=(0, 0, -.10), beinR=.22, beinL=-.28, knieR=.25, knieL=.30), 1)); l.mimik('zu' if z.sprich * .8 < t < z.sprich * .8 + .09 else 'offen', z.mund(t, zu='grins'))
    z.cam(0, *gesicht(LE0, pi, 1.7, 6.0, 4.4, -.1), *gesicht(LE0, pi, 1.3, 5.0, 4.4, 0), linse=36, blende=1.6); return pose


@szene(610)
def s610(z):
    s = saal(420); m, ks = koenig(s); malzlicht((0, 1, 12), 0, .6); R = rauchrest(); d = z.d; b = d * .56; ST = kugel('Korn', .13, mats=[mat('Korn', (.5, .46, .5), rau=.9)]); knie = V((1.35, -1.1, 9.15)); au = licht('POINT', (0, -3.5, 15), 900, (1, .08, .04), 1)
    def pose(t):
        s['flackern'](t, .9); x = weich(t, -.3, b * .95); R.pose((0, -34, 5), (1 - x) * .95, 1.1 + .5 * x, 4 * x); au.data.energy = 900 * (1 - x)
        y = weich(t, b + .05, b + .35); w = weich(t, b + .55, b + .75); sitzen(m, ks, t, 1 if t < b else 0, 1.5 if t < b else 1., kopf=misch((.05, .10, .06), (.34, .04, .22), y)); p = knie + V((-.1 + 1.5 * w, -.1, .75 + .5 * S(w * pi)))
        if t >= b: greif(m, 'L', (KOPF_TH + V((1.62, -.10, -2.15))).lerp(p, y) + V((1.9, -1.1, 0)) * S(y * pi), pol=(1, -.1, -1))      # im Bogen außen herum, nicht durchs Kinn
        m.hand('L', 'offen'); q = max(0, t - b - .64); ST.location = knie + V((.1, -.3, .35)) + V((5 * q, -1.5 * q, 2.2 * q - 5 * q * q)); ST.hide_render = t < b
    z.cam(0, (-2.6, -35, 3.4), (0, 0, 11.8), (-1.8, -28, 4.6), (0, 0, 12.6), linse=30)
    z.cam(b, (5.0, -14.6, 12.3), (.6, -.6, 11.6), (4.5, -13.6, 12.4), (.7, -.6, 11.7), linse=32, blende=3); return pose


@szene(611)
def s611(z):
    s = saal(260); m, ks = koenig(s); malzlicht((0, 1, 13.5), .1, .6, 13)
    def pose(t): s['flackern'](t); sitzen(m, ks, t, 1, 1.0, z.laut(t) * .8, kopf=(.07, .16, .08))
    z.cam(0, (-1.9, -8.6, 13.9), (.2, .6, 14.55), (-1.6, -7.8, 14.0), (.2, .6, 14.6), linse=34, blende=2.4, w=.5); return pose


# ------------------------------------------------------------ 612 Ein Finger
@szene(612)
def s612(z):
    s = saal(420); m, ks = koenig(s); malzlicht((0, 1, 12), 0, .6); ki = Kinder(); l = ki.L; zg = krater(); d = z.d; sn = d * .20; a = d * .27; im = d * .56; b = d * .46; wa = V((31.25, -42, 5.3)); kinderlicht(LW, -pi / 2, .9, 5, 9); F1 = E.Teilchen((31.2, -42, 8.8), 46, im, 13, 'brocken', groesse=.5, richtung=(-1, 0, .2), streu=.8, schwer=14, dauer=2.2, mats=[mat('KraterB', (.075, .068, .095), rau=.85)]); R = E.Rauch([(30 - i % 3, -42 + 2.3 * (i - 3), 5 + (i * 2.7) % 6, 6.5) for i in range(7)], 'WandStaub', farbe=(.12, .11, .15), glut=(.16, .14, .20), deckung=.75); D = E.druckring((-1, -30, 7), sn + .02, 7, .35, (.66, .30, 1), 1.2, (0, 0, 0)); D2 = E.druckring((31.5, -42, 8.6), im, 5, .3, (.85, .75, 1), .9, (0, 0, pi / 2))
    def pose(t):
        s['flackern'](t); sitzen(m, ks, t, 0, 1.3); x = weich(t, 0, sn - .05); y = raus(t, sn, sn + .09); greif(m, 'L', misch((4.9, -.9, 15.3), (4.3, -3.0, 14.6), y), x=x, pol=(.6, 0, -1)); m.hand('L', 'zeige' if t > sn - .25 else 'faust'); ki.pose(t, .9 * max(0, 1 - abs(t - a) / .5), 'L'); D(t); D2(t); F1.pose(t); R.pose((16, -50, 6), rampe(t, im, im + .12) * (1 - .55 * weich(t, im + .2, d)), .6 + .6 * raus(t, im, d)); zg(t >= im)
        if t < im:
            u = rampe(t, a + .08, im) ** 1.15; lebe(l, t, .9, armR=(-1.5, .3, .2), armL=(-1.6, -.3, -.2), ellR=.2, ellL=.2, beinR=-1.0, beinL=-.8, knieR=.3, knieL=.5, rumpf=(.35, 0, 0)) if u > 0 else lebe(l, t, .1, **P['locker']); l.wurzel.location = fliegen(LE0, (26, -33.5, 10), wa, u); l.wurzel.rotation_euler = (-.5 * S(u * pi), .6 * S(u * pi), misch(pi, 3 * pi / 2, weich(u, 0, .5))); l.mimik('schock', 'schrei')
        else:
            y = weich(t, im + .30, min(d - .15, im + .85)); lebe(l, t, 0, **mixp(dict(armR=(-.3, 1.3, .2), armL=(-.3, -1.3, -.2), ellR=.3, ellL=.3, beinR=-.2, beinL=-.3, knieR=.2, knieL=.3, kopf=(-.15, 0, 0)), BEWUSSTLOS, y)); l.wurzel.location = wa.lerp(LW, y); l.wurzel.rotation_euler = (0, 0, -pi / 2); l.mimik('kneif' if t < im + .3 else 'zu', 'zaehne' if t < im + .3 else 'klein')
    z.cam(0, (4.6, -12.0, 13.6), (2.3, -1.0, 14.5), (4.4, -11.4, 13.6), (2.3, -1.0, 14.5), linse=35, blende=2.6)
    z.cam(a, (0, 0, 0), (0, 0, 1), linse=23, schnell=True, w=2, bahn=lambda x, t: ((-10, -49, 5.2), fliegen(LE0 + V((0, 0, 4)), (24, -34, 11), (29, -40, 9), .15 + .75 * x), .06))
    z.cam(b, (0, 0, 0), (0, 0, 1), linse=27, w=1.5, bahn=erschuettert((20.0, -52.0, 6.4), (30.6, -42.3, 7.0), (20.8, -51.6, 5.0), (30.4, -42.3, 4.2), im, .55)); return pose


@szene(613)
def s613(z):
    s = saal(420); ki = Kinder('MFK'); f = ki.M
    def pose(t):
        s['flackern'](t); ki.pose(t, 0, 'M'); lebe(f, t, .35, armR=(-1.1, .3, .1), ellR=.5, armL=(-.5, -.3, -.3), ellL=.8, rumpf=(.10, 0, -.30)); schau(f, LW + V((0, 0, 3)), .8); f.mimik('schock', z.mund(t, zu='schrei', laut_=True))
    d = pi - .75; z.cam(0, rel(MI, d, -.9, -5.2, 4.5), rel(MI, d, 0, 0, 4.35), rel(MI, d, -.7, -4.4, 4.5), rel(MI, d, 0, 0, 4.4), linse=34, blende=1.6, w=2); return pose


# ------------------------------------------------------------ 614 Eisspeere
@szene(614)
def s614(z):
    s = saal(500); m, ks = koenig(s); malzlicht((0, -1, 12), 0, .6); ki = Kinder('MFK'); f = ki.M; d = z.d; a, b, c, e_ = d * .24, d * .42, d * .66, d * .84; N = 7; E0, T0, AU = [], [], V((0, -1.6, 13)); EM = eismat(); fr = licht('POINT', MI + V((0, -1, 9)), 2600, (.40, .75, 1), 2); fm = licht('POINT', (0, -10, 12), 0, (.45, .75, 1), 2)
    steh = V((0, -1.6, 5.85)); SP = []; BR = []; RI = []; G = K.staub(MI + V((0, 0, 5)), (9, 8, 9), 150, .05, (.6, .88, 1), 1.8, 3, 'Frost')
    for i in range(N):
        w = (i - 3) / 3; p = MI + V((w * 10.5 - 1.4, -3.6, 13.2 - 5.4 * w * w)); zi = V((w * 5.2, -9.6 - .9 * (i % 2), 13 - 2.2 * abs(w) + 1.4 * (i % 3 - 1))); o = speer('Speer%d' % i, 9.5, .85, i + 1); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (zi - p).to_track_quat('Z', 'Y'); ab = a + .10 + .07 * i; an = b + .28 + .13 * i; SP.append((o, p, zi, ab, an)); BR.append(E.Teilchen(zi, 20, an, 12, 'brocken', groesse=.60, richtung=(0, -.8, .2), streu=1.0, schwer=11, dauer=2.6, saat=i, mats=[EM])); RI.append(E.druckring(zi, an, 2.6, .28, (.62, .22, 1), 1.0, (0, 0, 0)))
    R = E.Rauch([(w * 2.2 - 6, -11 - (w % 3), 7 + (w * 3.1) % 7, 6) for w in range(6)], 'EisNebel', farbe=(.20, .27, .36), glut=(.30, .42, .55), deckung=.5)
    def pose(t):
        s['flackern'](t); au = weich(t, b, b + .9)
        lebe(m, t, .3 * au, **{**mixp(P['sitzt'], dict(armL=(-.15, -.35, -.5), armR=(-.3, .3, .3), ellL=.4, ellR=.4, huefte=(0, 0, 0), beinR=0., beinL=0., knieR=0., knieL=0.), au), 'rumpf': (.28 * S(au * pi), 0, 0)}); m.wurzel.location = s['thron_sitz'].lerp(steh, au); greif(m, 'R', FAUST.lerp(V((-5.4, -4.2, 12.5)), au)); schwert_zu(ks, m, SPITZE); m.mimik(1 + .7 * au, 0); m.umhang(t, .25 * au, .5 * au)
        for (o, p, zi, ab, an), br, ri in zip(SP, BR, RI):
            g = raus(t, .15 + .06 * SP.index((o, p, zi, ab, an)), a * .85); u = rampe(t, ab, an); o.scale = (max(.001, g * o['f']),) * 3; pos = p + V((0, 0, .15 * S(t * 5 + p.x))) * (u <= 0); sp = o.rotation_quaternion @ V((0, 0, 9.5 * g)); o.location = pos.lerp(zi - sp, u ** 1.7); o.hide_render = t >= an or g <= .01; br.pose(t); ri(t)
        x = weich(t, .0, .35); y = weich(t, a - .08, a + .12); z_ = weich(t, e_ - .1, e_ + .2); ki.pose(t, .4, 'M'); hoch = dict(armR=(-2.7, .35, .1), armL=(-2.7, -.35, -.1), ellR=.3, ellL=.3, rumpf=(-.10, 0, 0)); vor = {**P['wirft'], 'armL': (-1.45, -.1, -.1), 'ellL': .15}; lebe(f, t, .7 * (1 - z_) + .1, **mixp(mixp(mixp(P['locker'], hoch, x), vor, y), dict(armR=(-.7, .2, .4), armL=(-.7, -.2, -.4), ellR=1.1, ellL=1.1, rumpf=(-.10, 0, 0), beinL=.25, knieL=.2), z_)); [f.hand(q, 'offen') for q in 'RL']; f.mimik('wuetend' if t < e_ else 'schock', 'zaehne' if t < e_ else 'o'); fr.data.energy = 2600 * raus(t, 0, a) * (1 - .6 * weich(t, a, b)); fm.data.energy = 5000 * max(0, min(1, (t - b - .2) * 4)) * math.exp(-max(0, t - c)); R.pose((3, -24, 9), weich(t, b + .4, c) * .7, 1 + .3 * weich(t, b, d), 0)
        schau(f, AU, .6)
    z.cam(0, rel(MI, pi, 1.7, -9.0, 2.2), rel(MI, pi, 0, 0, 7.0), rel(MI, pi, 1.4, -10.4, 2.0), rel(MI, pi, 0, 0, 7.8), linse=22)
    z.cam(a, (.3, -59.5, 7.0), (.2, -14, 8.6), (.3, -56.5, 6.6), (.2, -14, 9.2), linse=24, w=2, schnell=True)
    z.cam(b, (-9.5, -24, 6.5), (.2, -5, 12.8), (-8.0, -22.5, 6.2), (.2, -5, 13.6), linse=25, w=2)
    z.cam(c, (2.9, -9.6, 14.6), (0, -1.6, 16.8), (2.3, -8.9, 14.7), (0, -1.6, 17.0), linse=23, blende=3)
    z.cam(e_, *gesicht(MI, pi, -1.1, 5.2, 4.43), *gesicht(MI, pi, -.9, 4.5, 4.43), linse=36, blende=1.6); return pose


# ------------------------------------------------------------ 615 Er ist plötzlich da
def schlagsatz(z, n=500, **kw):
    s = saal(n, frei_=[(12, -31, 8, 9), (-10, -30, 7, 8)]); m = rotaugen(Malzar()); grund(m, ort=M1, drehung=.1); ks = Koenigsschwert(); mi = mira(); grund(mi, ort=MI, drehung=pi + .2, **P['kniet']); fi = finn(); grund(fi, ort=FI, drehung=pi - .2, **P['kniet']); malzlicht(M1 + V((0, 0, 9)), .15, kw.get('mst', .62), 15); kinderlicht(MI, pi + .1, .6, 3.4); kinderlicht(FI, pi, .5, 2.6); return s, m, ks, mi, fi


ANGST = dict(armR=(-1.2, .3, .5), armL=(-1.1, -.3, -.5), ellR=1.2, ellL=1.2)


@szene(615)
def s615(z):
    s, m, ks, mi, fi = schlagsatz(z); d = z.d; a, b, c, e_ = d * .17, d * .37, d * .58, d * .79; Tr = Traenen(mi); leer_ = s['thron_sitz']
    wi = E.druckring(M1 + V((0, 0, 1)), a + .02, 16, .5, (.62, .28, 1), 2.2, (pi / 2, 0, 0))
    def pose(t):
        s['flackern'](t); kn = weich(t, a + .15, a + .60); xs = weich(t, e_ + .12, d - .04) ** 1.6
        if t < a: m.wurzel.location.z = -90; ks.wurzel.location = (0, 0, -90); lebe(m, t, ort=(0, 0, -90))
        else: m.grund['ort'] = M1; hieb(m, ks, t, xs if t >= e_ else -.12 * (1 - weich(t, a, b + .5)))
        m.mimik(1.7, .25); wi(t); lebe(fi, t, .3, armR=(-1.9, .1, .7), armL=(-1.9, -.1, -.7), ellR=1.3, ellL=1.3, rumpf=(.25, 0, 0)); fi.mimik('schock', 'schrei')
        st = dict(armR=(-.7, .2, .4), armL=(-.7, -.2, -.4), ellR=1.1, ellL=1.1, rumpf=(-.05, 0, 0)); lebe(mi, t, .2 + .5 * (a < t < a + .6) + .4 * xs, **mixp(st, {**P['kniet'], **ANGST, 'rumpf': (.06 + .012 * S(t * 40), 0, 0)}, kn)); schau(mi, (1, -26, 12 if t > a else 14), .85 * (1 - weich(t, c, c + .3)))
        zu_ = t > c + .30 or a - .09 < t < a + .01; mi.mimik('zu' if a - .09 < t < a + .01 else ('kneif' if zu_ else 'schock'), 'o' if t < c else 'welle'); Tr.pose(t, 1 if t > c else 0)
    z.nachher = lambda t: dict(schwarz=.95 * max(0, 1 - abs(t - a + .02) / .07) + rampe(t, d - .07, d - .02))
    z.cam(0, *gesicht(MI, pi, -.6, 4.9, 4.43), *gesicht(MI, pi, -.5, 4.2, 4.43), linse=37, blende=1.6)
    z.cam(a, (.2, -61.5, 1.5), M1 + V((-.6, 0, 7.6)), (.4, -59.5, 1.3), M1 + V((-.6, 0, 8.4)), linse=33, w=1.5)
    z.cam(b, (2.4, -12.5, 27.0), (.6, -40, 2.0), (2.4, -13.5, 25.5), (.9, -41, 2.0), linse=29)
    z.cam(c, *gesicht(MI, pi + .2, .7, 4.6, 3.48), *gesicht(MI, pi + .2, .5, 3.8, 3.48), linse=38, blende=1.5)
    z.cam(e_, (-16.0, -40.5, 4.4), (1.2, -35.0, 7.4), (-15.0, -41.5, 4.0), (1.4, -37.0, 6.4), linse=20, w=2, schnell=True); return pose


# ------------------------------------------------------------ 616 Zwei Finger
def haltesatz(z, n=500):
    s, m, ks, mi, fi = schlagsatz(z, n); k = kael(True); grund(k, ort=K_, drehung=pi + .25, **P['locker']); kinderlicht(K_, pi + .7, .85, 4.4, 7); return s, m, ks, mi, fi, k


@szene(616)
def s616(z):
    s, m, ks, mi, fi, k = haltesatz(z); ru = sack(k); d = z.d; a, b, c, e_ = d * .15, d * .36, d * .50, d * .68; F = E.Teilchen(FING, 70, .08, 15, groesse=.10, st=4, dauer=1.6); F2 = E.Teilchen(FING, 26, b - .25, 4, groesse=.05, st=3, dauer=2.2, schwer=5); D = E.druckring(FING, .08, 11, .45, (1, .85, .65), 3.5, (0, .5, 0)); li = licht('POINT', FING + V((0, -.3, .5)), 0, (1, .8, .5), .5); ST = K.staub(K_ + V((0, 0, 4)), (16, 14, 9), 170, .028, (.8, .7, 1), 1.2, 9)
    def pose(t):
        s['flackern'](t); hieb(m, ks, t, 1 + .01 * math.exp(-4 * t) * S(t * 70)); m.mimik(1.6, .35 if t > c else .1); haelt(k, t, .7 * math.exp(-1.6 * t)); schau(k, K_ + V((-9, .5, 4.6)), .25 + .65 * weich(t, e_ - .1, e_ + .5)); k.mimik('genervt', 'strich'); F.pose(t); F2.pose(t); D(t); li.data.energy = 3500 * math.exp(-9 * max(0, t - .08)) * (t >= .08)
        lebe(mi, t, .7 * math.exp(-2 * t), **ANGST); schau(mi, FING, .5 * weich(t, a + .2, b)); o = t - a; mi.mimik('kneif' if o < .22 else ('zu' if .34 < o < .42 else 'weit'), 'welle' if o < .3 else 'o'); lebe(fi, t, .3, **dict(armR=(-1.3, .2, .6), armL=(-1.3, -.2, -.6), ellR=1.4, ellL=1.4)); fi.mimik('schock', 'o')
    z.nachher = lambda t: dict(schwarz=1. if t < .07 else 0., blitz=max(0, 1 - max(0, t - .07) / .20) if t >= .07 else 0.)
    z.cam(0, FING + V((-9.6, 3.6, 2.6)), FING + V((-.35, 6.9, 1.2)), FING + V((-9.2, 3.6, 2.5)), FING + V((-.35, 6.6, 1.15)), linse=34, w=4)
    z.cam(a, *gesicht(MI, pi + .2, .6, 4.2, 3.48), *gesicht(MI, pi + .2, .5, 3.9, 3.48), linse=38, blende=1.5, w=.5)
    z.cam(b, rel(K_, pi, 2.3, -5.0, .75), rel(K_, pi, 0, 0, .55), rel(K_, pi, 1.7, -4.9, .75), rel(K_, pi, 0, 0, .6), linse=34, blende=2, w=.4)
    z.cam(c, K_ + V((-2.3, 5.6, 4.6)), K_ + V((.55, .2, 5.1)), K_ + V((-2.1, 5.2, 4.65)), K_ + V((.55, .2, 5.1)), linse=38, blende=2, w=.4)
    z.cam(e_, K_ + V((-15.0, -1.2, 3.8)), K_ + V((.6, 5.4, 6.5)), K_ + V((-14.5, -1.2, 3.9)), K_ + V((.6, 5.2, 6.4)), linse=24, w=.4); return pose


@szene(617)
def s617(z):
    s, m, ks, mi, fi, k = haltesatz(z); sack(k); Tr = Traenen(mi)
    def pose(t): s['flackern'](t); hieb(m, ks, t, 1); haelt(k, t, .05); schau(k, K_ + V((-9, .5, 4.6)), .9); lebe(fi, t); lebe(mi, t, .05, **ANGST, rumpf=(.03, 0, 0)); schau(mi, kopfort(k), .7); mi.mimik('weit' if int(t * 24) % 50 > 3 else 'zu', z.mund(t, zu='o')); Tr.pose(t, .8)
    z.cam(0, K_ + V((2.5, .7, 4.5)), MI + V((0, 0, 3.55)), K_ + V((2.5, .3, 4.4)), MI + V((0, 0, 3.6)), linse=40, blende=1.6, w=.6); return pose


@szene(618)
def s618(z):
    """Kael dreht sich halb um, die Klinge bleibt zwischen den Fingern, mit der Linken hält er Mira den Rucksack hin."""
    s, m, ks, mi, fi, k = haltesatz(z); ru = sack(k); tr = rucksack(None, (0, 0, -90), (.78, .78, .82), .95); b = z.bei('Tasche') - .08; dr = pi + 1.50; HA = K_ + V((1.05, -2.70, 3.25)); nimm = max(b + .8, z.sprich + .25); ru_teile = [ru, *ru.children_recursive]; kinderlicht(K_, 2 * pi - .2, .5, 4.6, 7)
    def pose(t):
        s['flackern'](t); x = weich(t, -.35, .28); hieb(m, ks, t, 1 + .006 * S(t * 34)); m.mimik(1.5, .3); k.grund['drehung'] = misch(pi + .25, dr, x); da = t >= b; haelt(k, t, .0, rumpf=(0, 0, .12 * x), armL=(-.1, -.3, -.4)); schau(k, MI + V((0, 0, 3.6)), x, grenze=1.40); k.mimik(bl(k, t + .5, 'genervt'), z.mund(t, ruhig=True))
        for o in ru_teile: o.hide_render = da
        f = weich(t, nimm - .35, nimm); zi = weich(t, nimm, nimm + .35); h_ = HA + V((.18 * zi, -.22 * zi, -.10 * zi + .03 * S(t * 3)))
        if da: greif(k, 'L', h_, x=misch(.6, 1, weich(t, b, b + .2)), pol=(.5, .3, -1))
        p = h_ + V((.18, -.10, -1.22)); tr.location = p if da else (0, 0, -90); tr.rotation_euler = (.05 * S(t * 4), 0, .5)
        lebe(fi, t); lebe(mi, t, .05, **ANGST, rumpf=(.03 + .06 * f, 0, 0)); [greif(mi, q, p + V((v * .80, -.15, .05)), x=f) for q, v in (('R', 1), ('L', -1))]; schau(mi, kopfort(k) if t < nimm + .1 else p, .8); mi.mimik('weit' if t < nimm + .25 else ('zu' if t < nimm + .33 else 'offen'), 'o' if t < nimm + .25 else 'klein')
    z.cam(0, K_ + V((-.5, -6.2, 4.6)), K_ + V((.15, 0, 4.75)), K_ + V((-.4, -5.5, 4.65)), K_ + V((.15, 0, 4.8)), linse=36, blende=1.6, w=.5)
    z.cam(b, K_ + V((-8.4, -4.6, 4.0)), K_ + V((.9, -1.9, 3.6)), K_ + V((-7.7, -4.4, 4.0)), K_ + V((.9, -2.0, 3.5)), linse=29, w=.5); return pose
