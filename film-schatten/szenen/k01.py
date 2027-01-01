"""Kapitel 1: Der Wolf."""
from szenen.werkzeug import *

GEGEN = (0, 30, 0)   # Nilo steht hier, Wolf kommt von -Y


def reihen(y0, y1, halt=('weicht', 'mund_zu', 'staunt', 'weicht'), n=16, saat=3, x=4.3, anzahl=8):
    """Schüler links und rechts im Flur. Gibt Liste (Leer, Seite, y) zurück."""
    b = Besetzung(halt, anzahl, saat); rnd = random.Random(saat); out = []
    for i in range(n):
        s = -1 if i % 2 else 1; y = y0 + (y1 - y0) * i / max(1, n - 1) + rnd.uniform(-.6, .6); e = b.stelle(i, (s * (x + rnd.uniform(-.3, .5)), y, 0), 0); out.append((e, s, y, rnd.random()))
    return out


def gasse(leute, t, wolf_y, eng=3.5, weit=4.7):
    """Alle springen zur Seite, wenn der Wolf kommt, und drehen sich zu ihm."""
    for e, s, y, r in leute:
        x = weich(wolf_y, y - 9 + r * 2, y - 2); h = S(pi * rampe(wolf_y, y - 9 + r * 2, y - 2)); e.location = (s * misch(eng + r * .3, weit + r * .5, x), y, .9 * h); e.rotation_euler = (0, 0, zu((s, y), (0, wolf_y if wolf_y < y + 2 else wolf_y + 4)))


@szene(1)
def s1(z):
    K.flur(licht_staerke=1.35); w = Wolf(); n = nilo(); grund(n, ort=(0, 30, 0), drehung=0); k = konrad(); grund(k, ort=(4.1, -8.6, 0), drehung=pi, **P['zeigt']); L = reihen(0, 24); licht3((0, 30, 4), .8, 0); a = z.bei('hat'); b = z.bei('mich') - .1
    fl = licht('AREA', (0, 0, 8), 2600, (.50, .70, 1), 3); wy = lambda t: -3.6 + 22.2 * t / b if t < b else 23.0      # Start im Flur (Stirnwand bei -14), Ziel kurz vor Nilo
    L2 = Besetzung(('weicht', 'mund_zu'), 4, 41); [L2.stelle(i, (s * 4.9, 37 + i * 1.5, 0), zu((s * 4.9, 37), (0, 27))) for i, s in enumerate((-1, 1, -1, 1))]

    def pose(t):
        y = wy(t); w.wurzel.location = (0, y if t < b else 22.6 + .5 * raus(t, b, b + .35), 0); w.wurzel.rotation_euler = (0, 0, pi); fl.location = (-4.5, y - 2, 8); fl.rotation_euler = (Vector((0, y + 1, 4)) - fl.location).to_track_quat('-Z', 'Y').to_euler()
        if t < b: w.galopp(t, 2.2, .75 if t > a else .5)
        else: w.sprung(.35 * (1 - weich(t, b, b + .3)), .95); w.leib.location.z = w.hoehe - .25; u = t - b; w.kopf.rotation_euler.x += .05 * S(u * 9) * weich(u, .15, .4); w.kiefer.rotation_euler.x += .06 * S(u * 13) * weich(u, .15, .4); w.leib.location.z += .10 * S(u * 5)
        gasse(L, t, y); n.grund['ort'] = (0, 30, -90 if a <= t < b else 0); lebe(n, t, wind=.8 * rampe(t, b - .1, b + .1), armR=(.05, .16, .45)); n.mimik(bl(n, t, 'genervt' if t > b + .4 else 'offen'), 'strich'); lebe(k, t, wind=.35); k.mimik('wuetend', 'grins')
    z.cam(0, 0, 0, linse=21, schnell=True, w=3, bahn=lambda x, t: ((-2.5 + .25 * S(t * 3), wy(t) - 9.4, 3.4 + 2.4 * x), (.7, wy(t) + 8, 3.9), .05 * S(t * 4)))
    z.cam(a, 0, 0, linse=23, schnell=True, w=3, bahn=lambda x, t: ((1.5 - .7 * x, wy(t) + 10.4 - 1.5 * x, 1.3), (0, wy(t) + 1, 4.9), -.07))
    z.cam(b, (5.3, 26.6, 5.0), (0, 28.5, 4.6), (4.8, 26.9, 5.0), (0, 28.9, 4.65), linse=31, blende=.9, w=1.5)
    return pose


@szene(2)
def s2(z):
    K.flur(); w = Wolf(); n = nilo(); grund(n, ort=(0, 30, 0), drehung=0); L = [q for q in reihen(8, 46, ('mund_zu', 'staunt', 'weicht', 'mund_zu'), 18, 5, 4.9)]; licht3((0, 29, 4), 1.0, .0); s = z.bei('Sitz'); dr = E.druckring((0, 24, .1), s + .32, 9, .6, (.62, .78, 1), 2.2); licht('AREA', (5.5, 25, 6), 500, (.45, .66, 1), 3, ziel=(0, 25, 4.5))
    for e, sd, y, r in L: e.rotation_euler = (0, 0, zu((sd * 5, y), (0, 27))); e.location.z = 0 if y < 21 or y > 36 or (sd < 0 and y < 33) else -80

    def pose(t):
        for e, sd, y, r in L:
            if sd < 0 and 27 < y < 33: e.location.z = 0 if t < s - .04 else -80
        x = raus(t, s, s + .34); w.wurzel.rotation_euler = (0, 0, pi); w.wurzel.location = (0, 23.1 - .2 * x, 0)
        if t < s: w.steh(t, .95 + .05 * S(t * 30), kopf=(.10, 0, 0), hals=(-.12, 0, 0)); w.zunge_raus(.2)
        else: w.sitz(x + feder(t, s + .3, .05), t, .95 * (1 - raus(t, s, s + .22)) + .02, kopf=(.34 * x, .24 * weich(t, s + .9, s + 1.3), 0)); w.zunge_raus(0)
        lebe(n, t, wind=.9 * (1 - weich(t, s - .2, s + .3)), haar=.85 * (1 - weich(t, s - .1, s + .3))); greif(n, 'R', (-1.75, 28.75, 4.2 + .25 * weich(t, s - .5, s - .2) - .45 * raus(t, s, s + .12)), x=weich(t, .25, .7)); n.mimik('genervt' if t < s + .8 else 'offen', 'o' if s < t < s + .28 else 'strich'); dr(t)
    z.cam(0, (5.4, 26.9, 4.7), (0, 28.3, 4.5), (4.9, 27.0, 4.7), (0, 28.7, 4.55), linse=30, blende=.8, w=2)
    z.cam(s - .03, 0, 0, linse=23, w=1, bahn=erschuettert((-5.5, 33.6, 1.6), (1.0, 25.4, 4.1), (-5.2, 33.0, 1.7), (.9, 25.4, 4.0), s + .3, .30))
    z.cam(min(s + 1.15, z.d - .85), (1.5, 25.6, 4.9), (0, 30, 4.75), (1.2, 26.2, 4.9), (0, 30, 4.8), linse=45, blende=.5)
    return pose


@szene(3)
def s3(z):
    K.flur(); k = konrad(); grund(k, ort=(0, 20, 0), drehung=0, **P['stolz']); L = reihen(24, 40, ('steht', 'staunt', 'steht', 'zeigt'), 10, 7, 4.4); licht3((0, 20, 4), .6, .1, abstand=7); h, st = streichholz(gr=.95, licht_st=26); halte(k, 'R', h); a, b = z.s[1], z.s[2]; c = z.bei('weil'); aua = z.sprich - .42; fe = next(o for o in h.children if o.name.startswith('FlammeG'))
    for e, sd, y, r in L: e.rotation_euler = (0, 0, zu((sd * 4.4, y), (0, 20)))

    def pose(t):
        an = raus(t, b + .25, b + .45) * (1 - weich(t, aua + .02, aua + .14)); lebe(k, t, wind=.55, haar=.18 + .06 * S(t * 5)); h.hide_render = False
        for o in h.children_recursive: o.hide_render = t < b
        st(.22 * an, t); fe.scale = (1.5,) * 3; au, mu = 'offen', 'grins'
        if t >= b:
            zz = .35 * (1 - raus(t, b + .12, b + .3)); greif(k, 'R', (-1.95 - zz, 18.55, 3.95 + zz * .4 + .03 * S(t * 1.7))); greif(k, 'L', (.15, 18.7, 3.3)); schau(k, (-.9, 18, 5.0), .6 * (1 - weich(t, c, c + .4))); au = 'zu' if c < t < c + .9 else 'offen'
            if t > aua: q = raus(t, aua, aua + .12); j = S(t * 40) * .22 * math.exp(-2.2 * (t - aua)); greif(k, 'R', (-1.95 - .25 * q + j, 18.55, 3.95 + .5 * q + j)); au, mu = 'schock', 'schrei'
        if t >= b: fe.rotation_euler = (basis_matrix(h).to_3x3().normalized().inverted() @ Matrix.Rotation(.10 * S(t * 7), 3, 'Y')).to_euler()
        k.mimik(au, mu)
    z.cam(0, (-1.9, 13.2, 1.1), (0, 20, 4.3), (-1.2, 14.0, 1.5), (0, 20, 4.5), linse=30, rolle=.05)
    auf_abz(z, a, k, 'L', 3.4, 2.7)
    z.cam(b, (-2.7, 14.3, 4.7), (-.95, 19.2, 4.75), (-2.3, 14.9, 4.7), (-.95, 19.2, 4.8), linse=44, blende=.7)
    z.cam(c, (.7, 13.3, 4.4), (-.95, 20, 4.6), (.4, 14.0, 4.5), (-.95, 20, 4.7), linse=39, blende=.6)
    return pose


@szene(4)
def s4(z):
    K.flur(); n = nilo(); grund(n, ort=(0, 24, 0), drehung=0); w = Wolf(); w.wurzel.location = (4.3, 27.5, 0); w.wurzel.rotation_euler = (0, 0, -.35); L = reihen(28, 42, ('steht', 'mund_zu', 'zeigt', 'steht'), 10, 9, 4.6); licht3((0, 24, 4), 1.15, 0); a, b = z.s[1], z.s[2]
    gross = Besetzung(('steht', 'mund_zu', 'zeigt'), 6, 13); R = [gross.stelle(i, (S(w_) * 4.2, 24 - C(w_) * 4.2, 0), zu((S(w_) * 4.2, 24 - C(w_) * 4.2), (0, 24)), 1.25) for i, w_ in enumerate((-2.5, -1.75, -1.0, 1.0, 1.75, 2.5))]
    for e, sd, y, r in L: e.rotation_euler = (0, 0, zu((sd * 4.6, y), (0, 24)))

    def pose(t):
        w.sitz(1, t, .03, kopf=(.35, .15 * S(t * 1.3), .25), wedeln=.5)
        for e in R: e.location.z = 0 if t >= b else -60
        lebe(n, t, **P['locker']); au, mu = bl(n, t), 'strich'
        if t < a: x = weich(t, .35, .7); greif(n, 'R', (-1.9 + .28 * S(t * 15) * x, 22.9, 5.2), x=x); mu = 'schief' if t > .4 else 'strich'
        if t >= b: n.kopf.rotation_euler = (-.86 - .04 * S(t * 2), 0, .30 * S((t - b) * 2.4)); au = bl(n, t, 'offen')
        n.mimik(au, mu)
    z.cam(0, (-.6, 15.6, 4.0), (.5, 24, 4.0), (-.3, 16.8, 4.0), (.3, 24, 4.0), linse=36, blende=.7)
    auf_abz(z, a, n, 'R', 3.4, 2.7)
    z.cam(b, (0, 20.6, 9.5), (0, 23.9, 3.6), (0, 21.3, 8.6), (0, 24, 3.9), linse=19, kurve='lin')
    return pose


@szene(5)
def s5(z):
    K.flur(licht_staerke=1.2); a = z.bei('Der Wolf'); L = [q for q in reihen(6, 36, ('mund_zu', 'staunt', 'mund_zu', 'weicht'), 26, 15, 3.4) if q[1] > 0 or not q[0].__setattr__('location', (0, 0, -90))]; licht3((3, 20, 4), 1.9, -pi / 2, abstand=9, gr=7); F = [Figur('A', 'fackel', haar=('wuschel', (.62, .40, .16)), saat=21), Figur('B', 'leuchtfeuer', haar=('lang', (.05, .025, .015)), saat=22, haut=(.42, .20, .11)), Figur('C', 'laterne', haar=('stachel', (.30, .10, .03)), saat=23)]; licht3((0, 2, 4), 1.0, 0)
    for i, f in enumerate(F): grund(f, ort=(-4.1 + i * 4.1, 2 + .5 * (i % 2), 0), drehung=.12 * (1 - i))
    for e, sd, y, r in L: e.rotation_euler = (0, 0, -pi / 2 + .3 * (r - .5))

    def pose(t):
        for i, f in enumerate(F):
            x = weich(t, a + .1, a + .4) if i == 1 else weich(t, a + .35 + .12 * i, a + .6 + .12 * i) * (1 - weich(t, a + 1.3, a + 1.7)); lebe(f, t, **P['locker'])
            if i == 1: f.pose(**{**f.grund, 'armR': (-.35, .75 * x + .15, .2), 'armL': (-.35, -.75 * x - .15, -.2), 'ellR': .3 + 1.5 * x, 'ellL': .3 + 1.5 * x, 'kopf': (0, .22 * x, 0)}); f.rumpf.location = (0, 0, .09 * x); f.mimik('offen', 'welle')
            else: schau(f, (0, 1.0, 4.6), x); f.mimik(bl(f, t), 'strich' if t < a + .5 else 'laecheln')
        for e, sd, y, r in L:
            if sd > 0: e.location.z = .06 * abs(S(t * 3 + r * 6))
    z.cam(0, (-4.4, 9, 4.4), (3.4, 11.5, 4.1), (-4.4, 24, 4.4), (3.4, 26.5, 4.1), linse=30, blende=.9, kurve='lin')
    z.cam(a, (.25, -7.6, 4.3), (0, 2, 3.9), (.1, -6.3, 4.35), (0, 2, 3.95), linse=32, blende=.7)
    return pose


@szene(6)
def s6(z):
    K.flur(); n = nilo(); grund(n, ort=(0, 30, 0), drehung=0); w = Wolf(); a = z.s[1]; licht3((0, 28.5, 4.5), .95, .35, abstand=7); licht('AREA', (5.5, 24, 6), 500, (.45, .66, 1), 3, ziel=(0, 25, 4.5)); tr = E.Teilchen((.1, 29.2, 5.0), 9, .95, 2.2, 'splitter', saat=4, mats=[leuchtmat('Sabber', (.6, .8, 1), .8)], groesse=.06, streu=.7)

    def pose(t):
        h = S(pi * rampe(t, .30, 1.15)); w.wurzel.rotation_euler = (0, 0, pi)
        if t < a: w.wurzel.location = (-.15, 22.75, 0); w.steh(t, .42, kopf=(.30 - .42 * weich(t, .35, 1.1), .12, 0), hals=(.10, 0, 0), wedeln=1); w.zunge_raus(1.9 * h, .50 * h)
        else: w.wurzel.location = (-.15, 22.3, 0); w.sitz(.5, t, .03, kopf=(.30 + .04 * S(t * 3), .10, 0), wedeln=.8); w.zunge_raus(0); w.blinzel(1 if abs(t - a - .85) < .07 else 0)
        lebe(n, t, wind=.25, haar=.55 * S(pi * rampe(t, .45, 1.6)), **P['locker'])
        if t < a: le = weich(t, .35, 1.0) * (1 - weich(t, 1.4, 1.9)); n.kopf.rotation_euler = (-.24 * le, -.20 * le, .08 * le); n.mimik('kneif' if .5 < t < 1.6 else 'genervt', 'welle' if t > .5 else 'strich')
        else: schau(n, (-.1, 27, 4.9), .5); greif(n, 'R', (-.30, 28.15 + .28 * S((t - a) * 5.5), 3.98 + .05 * C((t - a) * 5.5)), x=weich(t, a - .2, a + .3)); n.hand_offen('R', True); n.mimik(bl(n, t), 'laecheln')
        tr.pose(t)
    z.cam(0, (5.2, 27.1, 4.8), (0, 28.6, 4.65), (4.6, 27.3, 4.9), (0, 28.9, 4.75), linse=34, blende=.8, w=1.6)
    z.cam(a, (5.3, 24.8, 6.2), (-.1, 28.3, 4.35), (4.5, 25.0, 5.9), (-.1, 28.6, 4.45), linse=33, blende=1.0)
    return pose


@szene(7)
def s7(z):
    K.flur(licht_staerke=.22); a, b = z.s[1], z.bei('Ich habe'); n = nilo(laterne=True); grund(n, ort=(0, 30, 0), drehung=0); k = konrad(); grund(k, ort=(-4.0, 32, 0), drehung=.35, **P['verschraenkt']); bs = Besetzung(('steht', 'mund_zu', 'steht', 'zeigt'), 8, 31)
    for i, (x, y) in enumerate(((3.9, 31.5), (-2.6, 35), (2.6, 35.2), (5.2, 35.8), (-5.2, 36.0))): bs.stelle(i, (x, y, 0), -.08 * x)
    l = licht('SPOT', (0, 41.5, 9.6), 110000, (1, .72, .42), .16, ziel=(0, 25, 0), kegel=1.5); l.data.spot_blend = .3; f3 = licht3((0, 30, 4), .7, 0); en = [q.data.energy for q in f3]; nah = licht('AREA', (0, 14, 9.5), 160, (.45, .62, 1), 8, ziel=(0, 22, 0))

    def pose(t):
        for q, en_ in zip(f3, en): q.data.energy = en_ * (1 if t < a + .55 else .16)
        lebe(n, t, **P['locker']); schau(n, (0, 22, .5), .75 * weich(t, b + .2, b + .9) * (1 - weich(t, b + 1.5, b + 1.9))); n.mimik(bl(n, t), 'strich' if t < b + 1.4 else 'schief'); lebe(k, t, wind=.2); k.mimik('offen', 'grins')
    z.cam(0, (.9, 21.8, 4.9), (0, 30, 4.5), (.6, 22.8, 4.8), (0, 30, 4.6), linse=42, blende=.7)
    z.cam(a + .55, (0, 13.5, 5.5), (0, 30, 3.4), (0, 13.6, 9.4), (0, 26.2, 1.6), linse=24, kurve='weich')
    return pose


@szene(8)
def s8(z):
    K.flur(licht_staerke=.7); n = nilo(); grund(n, ort=(0, 30, 0), drehung=0); licht3((0, 30, 4.6), .8, -.15, abstand=6); a = z.s[1]; na = [kugel('NAuge', .125, eltern=n.kopf, ort=(x, -.585, .70), skal=(.80, .50, 1.42), n=32, mats=[E.nachthaut('AugenNacht', dichte=95, hell=16, nebel=(.09, .15, .60), rand=2.4)]) for x in (-.235, .235)]; [setattr(o, 'visible_shadow', False) for o in na]; rs = random.Random(6); [kugel('NStern', rs.choice((.0035, .005, .009)), eltern=o, ort=(.072 * C(w_) * q_, -.060 * math.sqrt(1 - .7 * q_ * q_), .135 * S(w_) * q_), n=10, mats=[leuchtmat('AugStern', (.85, .94, 1), 5)]) for o in na for w_, q_ in [(rs.uniform(0, 6.28), rs.uniform(.15, .95)) for _ in range(13)]]; l = licht('POINT', (0, 27.6, 4.7), 0, (.45, .65, 1), .4)

    feder_ = lambda x: 0 if x < .25 else min(1, x * 1.15)

    def pose(t):
        x = weich(t, a + .35, a + .6) * (1 - weich(t, z.d - .35, z.d - .15)); lebe(n, t, haar=.06 + .14 * x, **P['locker']); [(setattr(o, 'scale', (1, 1, max(.05, feder_(x)))), [setattr(q, 'hide_render', x < .25) for q in (o, *o.children)]) for o in na]; n.mimik('zu' if a + .22 < t < a + .42 or abs(t - z.d + .25) < .08 else 'offen', 'strich' if x < .5 else 'laecheln'); l.data.energy = 26 * x
    z.cam(0, (-1.6, 24.9, 4.95), (0, 30, 4.72), (-1.1, 25.6, 4.9), (0, 30, 4.75), linse=50, blende=.5)
    z.cam(a, (.0, 26.5, 4.85), (0, 30, 4.74), (0, 27.45, 4.82), (0, 30, 4.76), linse=62, blende=.45)
    return pose


@szene(9)
def s9(z):
    bi = O.speisesaal(True); f = Figur('Hand', 'x', mantel=((.006, .007, .012), (.05, .07, .12), (.01, .01, .02)), haut=(.16, .17, .24), haar=('wuschel', (.006, .007, .012)), glanz_paspel=.0); e, ft, o = bi[4]; grund(f, ort=(-8.0, o[1] + 3.0, 0), drehung=-pi / 2 + .1); b = z.bei('sammelt')
    licht('AREA', (-4, 6, 9), 260, (.45, .62, 1), 3, ziel=(-10, o[1], 4.6)); licht('AREA', (-5.2, o[1] - 1.5, 6.6), 70, (.60, .76, 1), 1, ziel=(-9, o[1] + 1.1, 4.5))

    def pose(t):
        x = weich(t, b - .1, b + .35); e.rotation_euler = (.0, .11 * (1 - weich(t, b + .35, b + .75)), pi / 2); f.grund['ort'] = (-8.0, o[1] + 3.0, 0 if t >= b - .15 else -90); lebe(f, t); greif(f, 'L', (-8.95 + .7 * (1 - x), o[1] + 1.02 + .30 * (1 - x), 4.45 - .5 * (1 - x) + .10 * weich(t, b + .35, b + .75))); f.hand_offen('L')
    z.cam(0, (1.5, -2.5, 4.6), (-9.8, 7, 5.4), (-.5, 4.5, 4.7), (-9.8, 14, 5.4), linse=27, kurve='lin')
    z.cam(b - .15, (-4.6, o[1] - 2.6, 4.9), (-9.8, o[1] + .2, 4.9), (-5.2, o[1] - 2.1, 4.9), (-9.8, o[1] + .2, 4.9), linse=40, blende=.8)
    return pose


@szene(10)
def s10(z):
    kasten('Kommode', (16, 6, .5), .1, ort=(0, 0, -.25), mats=[K.holz()]); [kasten('WandH', (18, .4, 24), 0, ort=(x, .6, 8), mats=[K.stein()]) for x in (-11.7, 11.7)]; kasten('WandH', (6, .4, 20), 0, ort=(0, .63, 14.4), mats=[K.stein()]); kasten('WandH', (6, .3, .36), 0, ort=(0, .58, .18), mats=[K.stein()]); bl_ = leer('Bild', ort=(0, 0, 2.5)); bl_.rotation_euler = (-.10, 0, .0); foto(bl_, None, 5.2, 3.9); kasten('Rueck', (9, .1, 7), 0, eltern=bl_, ort=(0, 3.6, 0), mats=[leuchtmat('FotoHimmel', (1, .62, .28), .55)])
    i, n = ida(), klein(); m = leer('FotoM', bl_, (0, 1.05, -3.15))
    for f, x, d in ((i, -.75, .12), (n, 1.30, -.22)): f.wurzel.parent = m; grund(f, ort=(x, .9 if f is i else .5, 0 if f is i else .75), drehung=d); f.wurzel.scale = (.92,) * 3 if f is i else (.74,) * 3
    i.pose(armL=(-.35, -1.15, -.3), ellL=.3, **i.grund); n.pose(armL=(-.1, -.25, -.4), ellL=.4, **n.grund); i.mimik('froh', 'grins'); n.mimik('froh', 'grins'); i.haarwind(0); n.haarwind(0); HM = i.haar.data.materials[0]
    for v in (-1, 1):      # Zöpfe deutlich neben dem Kragen wie im Finale (k12, altes_foto): daran erkennt man in 97 und 148 den Schatten
        kugel('FZb', .13, eltern=i.haarhalter, ort=(v * .80, -.06, .10), n=14, mats=[mat('Schleife', (.75, .06, .05), rau=.5)]); [kugel('FZ', .215 - .022 * j, eltern=i.haarhalter, ort=(v * (.95 + .085 * j - .012 * j * j), -.10 - .03 * j, .02 - .20 * j), skal=(1, .9, .85), n=16, mats=[HM]) for j in range(6)]
    G = kasten('Scheibe', (5.2, .03, 3.9), 0, eltern=bl_, ort=(0, .02, 0), mats=[glas('FotoGlas', (1, 1, 1), .22)])
    licht3((0, 0, 2.4), 1.1, 0, abstand=8); la = GrosseLaterne((-4.3, .6, 0), 1.15, licht_st=150); st = licht('SPOT', (3, -11, 7), 0, (1, .84, .55), .5, ziel=(0, 0, 2.5), kegel=.35); a = z.bei('geholt'); schatten = licht('AREA', (-1, -4, 3), 0, (1, .7, .4), 2, ziel=(-1, 0, 2.5))

    def pose(t):
        la.glut(1, t); x = (t * .55) % 1; st.data.energy = 16000 * max(0, S(pi * x)) ** 6; st.location.x = 9 - 18 * x; st.rotation_euler = (Vector((misch(-3.2, 3.2, x), 0, 2.5)) - st.location).to_track_quat('-Z', 'Y').to_euler()
    z.cam(0, (2.6, -10.5, 3.6), (0, 0, 2.5), (1.5, -8.6, 3.3), (0, 0, 2.5), linse=40, blende=.6)
    z.cam(a - .7, (-.2, -5.0, 3.9), (-.62, .7, 3.25), (-.5, -3.9, 3.8), (-.62, .7, 3.35), linse=45, blende=.5)
    z.nachher = lambda t: dict(schwarz=weich(t, z.d - .22, z.d))
    return pose
