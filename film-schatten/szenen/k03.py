"""Kapitel 3: Kap Lumen."""
from szenen.werkzeug import *


@szene(28)
def s28(z):
    k = D.kueste('hell'); T = k['turm']; a = z.s[1]; b = z.bei('keine'); h = T['e'].location.z + T['z']; dr = T['dreh']; [K.strahl('Finger%d' % i, (0, -16, h), (330 * C(w), -16 + 330 * S(w), h - 46), 2.5, 34, (1, .84, .55), .30) for i, w in enumerate((-.45, -2.35, 1.1))]
    v = [D.boot((-20 + i * 46, -150 - i * 22, 0), .4 + i, 1.4) for i in range(3)]; moe = [Kraehe(2.2) for _ in range(7)]; W = mat('Moewe', (.85, .86, .88), rau=.8)
    for m in moe: alles_faerben(m.wurzel, W)

    def pose(t):
        for i, m in enumerate(moe): m.flieg(t, 2.2, i); w = .5 * t + i * .9; m.wurzel.location = (-60 + 26 * C(w) + 9 * i, -190 + 20 * S(w), 82 + 4 * i + 3 * S(t + i)); m.wurzel.rotation_euler = (0, 0, w + pi)
    z.cam(0, (-205, -345, 78), (18, 10, 52), (-176, -318, 104), (18, 10, 50), linse=31)
    z.cam(a, (-58, -128, 66), (2, -16, 88), (-44, -112, 62), (2, -16, 97), linse=33, rolle=-.04)
    z.cam(b - .5, (176, 96, 58), (20, -12, 66), (150, 84, 50), (20, -12, 70), linse=34)
    return pose


@szene(29)
def s29(z):
    D.hauswand(); a = z.bei('Zähneputzen'); m = Figur('Mann', 'pyjama', mantel=((.62, .60, .55), (.20, .30, .55), (.30, .22, .18)), haar=('wuschel', (.30, .30, .31)), saat=31, haut=(1, .62, .44)); grund(m, ort=(0, 2.0, 0), drehung=.05); sonnenbrille(m.kopf); zb = zahnbuerste(None); kopfkind(m, zb, (-.74, -.80, .40), (0, .10, pi)); licht3((0, 1.2, 4.6), 1.0, .15, abstand=7)
    S_ = mat('Schaum', (.95, .96, .98), rau=.9); sch = [kugel('Sch', .07 + .03 * (i % 3), eltern=m.kopf, ort=(-.16 + .075 * i, -.62 - .02 * (i % 2), .30 - .035 * (i % 3)), n=10, mats=[S_]) for i in range(5)]; kr = Kraehe(.8); alles_faerben(kr.wurzel, mat('Moewe', (.85, .86, .88), rau=.8)); kr.wurzel.location = (-1.9, -1.2, 1.95); kr.wurzel.rotation_euler = (0, 0, .5)

    def pose(t):
        p = S(t * 21); lebe(m, t, wind=.08, armL=(-.5, -.35, -.5), ellL=1.3); m.kopf.rotation_euler = (.02 * p, .05 * S(t * 3), .14 + .03 * p); zb.location.x = -.74 + .10 * p; greif(m, 'R', basis_matrix(m.kopf) @ Vector((-1.30 + .10 * p, -.90, .26))); m.mimik('offen', 'schrei'); kr.gelandet(1, t); kr.wurzel.rotation_euler = (0, 0, .5 + .5 * weich(t, a, a + .3))
        for i, o in enumerate(sch): o.scale = (1 + .2 * S(t * 9 + i),) * 3
    z.cam(0, (3.3, -12.5, 4.9), (.1, 1, 4.0), (2.3, -10.0, 4.7), (.1, 1, 4.1), linse=34)
    z.cam(a, (-.9, -4.4, 4.6), (0, 1.6, 4.55), (-.7, -3.7, 4.6), (0, 1.6, 4.6), linse=42, blende=.5)
    return pose


def saal_leute(saat=6, ohne=(), voll=.85):
    """Schüler auf den Bänken im Speisesaal."""
    pl = []
    for k in range(5):
        if k in ohne: continue
        for y in (-2.9, 0, 2.9): pl += [(5.9, 4 + 12 * k + y, 0, -pi / 2), (1.3, 4 + 12 * k + y, 0, pi / 2)]
    return Publikum(pl, ('sitzt', 'sitzt', 'sitzt'), 7, saat, voll=voll, dz=.42)


@szene(30)
def s30(z):
    B_ = O.speisesaal(False); pub = saal_leute(); n = nilo(); a, b, c = z.bei('Ein'), z.bei('ein', 1), z.bei('ein', 2); licht3((-6, 9, 4), .9, pi * .6)
    if not (a < b < c): a = z.s[1]; b = a + (z.sprich - a) * .33; c = a + (z.sprich - a) * .62
    c = max(c, b + .55); licht('AREA', (2, -2, 11), 2600, (1, .84, .62), 9, ziel=(-3, 16, 1)); licht('AREA', (2, 30, 11.5), 2600, (1, .84, .62), 9, ziel=(-3, 20, 1)); [licht('AREA', (-5.5, -2.6 + 4 * i - 1.5, 7.5), 130, (1, .84, .62), 2, ziel=(-9.8, -2.6 + 4 * i, 4.9)) for i in (3, 4, 5)]

    def pose(t):
        pub.pose(t); grund(n, ort=(-6.1, 1.0 + 2.1 * t if t < a else -4, 0), drehung=pi); lebe(n, t, wind=.2, **n.gehen(t)); schau(n, (-9.8, 6 + 2.1 * t, 5.2), .9); n.mimik(bl(n, t), 'strich')
    z.cam(0, (-3.0, -3.6, 4.6), (-7.9, 9, 4.6), (-3.4, -.6, 4.6), (-8.2, 12, 4.7), linse=27, blende=1.0)
    for ab, i, dy in ((a, 4, 1.0), (b, 3, -1.0), (c, 5, 1.0)):
        y = -2.6 + 4 * i; z.cam(ab, (-4.9, y + dy, 4.7), (-9.8, y, 4.9), (-5.7, y + dy * .5, 4.8), (-9.8, y, 4.9), linse=38, blende=.7)
    return pose


def kinderschar(mitte, r=2.9, n=5, saat=60, spanne=2.4):
    """Echte Figuren rund um eine Person, Gesicht zu ihr."""
    F = []
    for i in range(n):
        w = -spanne / 2 + spanne * i / max(1, n - 1); w += .25 if w > 0 else -.25; x, y = mitte[0] + S(w) * r, mitte[1] + C(w) * r * .55; f = Figur('Kind%d' % i, ('fackel', 'laterne', 'leuchtfeuer', 'kerze', 'laterne')[i % 5], haar=[('bob', (.45, .22, .08)), ('stachel', (.05, .03, .02)), ('wuschel', (.72, .48, .20)), ('zopf', (.30, .07, .03)), ('lang', (.02, .015, .015))][i % 5], haut=[(1, .62, .42), (.30, .14, .07), (1, .66, .48), (.95, .58, .40), (.62, .34, .20)][i % 5], saat=saat + i)
        f.wurzel.scale = (.84,) * 3; grund(f, ort=(x, y, 0), drehung=-w * .55); f.wi = w; F.append(f)
    return F


@szene(31)
def s31(z):
    O.speisesaal(False); a = z.s[1]; m = (1.5, 34, 0); unter_lampe(m, 9.6, 90); s = sonntag(); licht('AREA', (-2, 22, 11), 260, (1, .84, .62), 7, ziel=(1, 35, 2)); grund(s, ort=m, drehung=0); pub = saal_leute(9, ohne=(2,)); F = kinderschar((1.5, 33.9), 4.3, 5, spanne=2.9); licht3((1.5, 34, 4), .20, .1, abstand=9)

    def pose(t):
        pub.pose(t); lebe(s, t, wind=.12); q = .5 + .5 * S(t * 2); greif(s, 'R', (-.75 + .22 * S(t * 7), 32.9, 4.9)); s.hand_offen('R', True); greif(s, 'L', (3.2, 32.6, 2.7 + .12 * (1 - q))); s.hand_offen('L', True); schau(s, (-1, 28, 4.6) if t < a + .7 else (4, 28, 4.4), .6); s.mimik('froh' if t > a else bl(s, t), 'laecheln')
        for i, f in enumerate(F): lebe(f, t, **(P['locker'] if i % 2 == 0 else dict(armR=(-2.9 + .15 * S(t * 9 + i), -.25, .1), armL=(-2.9 - .15 * S(t * 9 + i), .25, -.1), ellR=.4, ellL=.4))); f.wurzel.location.z = .16 * abs(S(t * 5 + i)) * (1 if t > a else .3); schau(f, kopfort(s), .8); f.mimik('froh' if i != 3 else bl(f, t), 'grins')
    z.cam(0, (-3.6, 21.5, 2.2), (.9, 34, 4.9), (-3.0, 23.5, 2.5), (1.0, 34, 4.7), linse=31)
    z.cam(a, (-2.3, 26.4, 4.6), (1.4, 34, 4.25), (-1.9, 27.2, 4.6), (1.4, 34, 4.35), linse=36, blende=.7)
    return pose


@szene(32)
def s32(z):
    a = z.bei('und jeden'); b = z.s[1]; G = D.galerie('hell'); s = sonntag(); licht('AREA', (-9.5, -15.5, 7), 420, (1, .84, .64), 3, ziel=(-3.4, -7.6, 4)); SP, KP = (500.3, 15.2, 0), (497.3, 12.9, 0); rs = zu(SP, KP); mi = b + max(1.2, (z.d - b) * .52)
    with Ort((500, 0, 0)): N_ = O.gang(56); tu = N_[4][3]
    hl = [licht('AREA', (500, y, 9.6), 90, (.42, .58, 1), 7, ziel=(500, y, 0)) for y in (0, 16, 32)]; li3 = licht3((500, 20, 4), .7, 0, abstand=7); li0 = [o.location.copy() for o in li3]; k = Figur('Kind', 'pyjama', mantel=((.22, .42, .30), (.9, .95, .9), (.5, .7, .5)), haar=('wuschel', (.55, .30, .12)), saat=71); k.wurzel.scale = (.80,) * 3; grund(k, ort=KP, drehung=zu(KP, SP))
    wy = lambda t: 41 - 5.2 * (t - a); tb = wy(b)

    def pose(t):
        if t < a: grund(s, ort=(-3.4, -7.6, 0), drehung=.35); lebe(s, t, wind=.5); greif(s, 'R', (-4.5 + .4 * S(t * 7), -9.1, 3.2 + .35 * C(t * 7))); greif(s, 'L', (-2.0, -9.2, 3.0)); schau(s, (-4, -14, 5), .5); s.mimik(bl(s, t), 'laecheln')
        elif t < b: grund(s, ort=(500, wy(t), 0), drehung=0); lebe(s, t, wind=.3, **s.gehen(t, .55) if False else s.gehen(t)); schau(s, (500 + 4 * S(t * 2.6), wy(t) - 6, 5), .6); s.mimik('froh', 'laecheln')
        else: grund(s, ort=SP, drehung=rs); lebe(s, t, wind=.05, rumpf=(.12, 0, 0)); greif(s, 'R', rel(SP, rs, -.75, -1.75, 3.35 + .10 * S(t * 4)), x=weich(t, b + .2, b + .8)); s.hand_offen('R', True); schau(s, kopfort(k), .9); s.mimik('froh' if t > b + 2 else 'offen', spr(s, t, b, z.sprich - .5, 'laecheln', 'o'))
        lebe(k, t, **P['locker']); schau(k, kopfort(s), .9); k.mimik(bl(k, t), 'laecheln')
        y = s.wurzel.location.y if a <= t < b else -99
        for st, l, o, f in N_:
            an = 1 if t >= b else raus(o[1] - y, -1.5, 0) if t >= a else 0; st(9 * an); l.data.energy = 210 * an
        for o, p in zip(li3, li0): o.location = p + Vector((0, (y if a <= t < b else 14) - 20, 0))
    z.cam(0, (-9.6, -18.0, 8.6), (-2.6, -6, 4.3), (-8.4, -17.2, 8.2), (-2.6, -6, 4.3), linse=33)
    z.cam(a, 0, 0, linse=27, bahn=lambda x, t: ((500 - .9 + .6 * x, wy(t) - 11.5 + 1.5 * x, 3.4), (500, wy(t) + 5, 4.9), 0))
    nl = z.bei('Nachtlicht') - .28; yl = 1 + 7 * round((wy(nl + .45) - 1) / 7); z.cam(nl, (500.6, yl - 8.2, 5.6), (502.0, yl, 6.3), (500.4, yl - 9.6, 5.3), (501.6, yl, 6.0), linse=30)
    z.cam(b, (498.4, 5.6, 4.5), (499.0, 14.2, 3.9), (498.5, 6.6, 4.5), (499.0, 14.2, 4.0), linse=35, blende=1.0, fokus=(500.3, 15.2, 4.5))
    z.cam(mi, rel(SP, rs, 1.3, -5.2, 4.3), rel(SP, rs, 0, -.3, 4.4), rel(SP, rs, 1.0, -4.4, 4.35), rel(SP, rs, 0, -.3, 4.5), linse=40, blende=.6)
    return pose


@szene(33)
def s33(z):
    a = z.s[1] if len(z.s) > 1 else z.bei('Sie'); d = (z.d - a) / 3; O_ = [(0, 20, 0), (497.4, 34, 0), (1000, 15, 0)]
    K.flur(licht_staerke=.55)
    with Ort((500, 0, 0)): O.speisesaal(True, hell=.5)
    with Ort((1000, 0, 0)): O.gang(56, licht_an=True)
    [unter_lampe(o, 9.0, 560, 1.35) for o in O_]; licht('AREA', (497.4, 23, 6.5), 260, (1, .84, .62), 2.5, ziel=(497.4, 34, 4.3)); s = sonntag(); n = nilo(); grund(n, ort=(2.2, 9.5, 0), drehung=pi - .15); licht3((2.2, 9.5, 4), .8, pi * .9); b = Besetzung(('steht', 'zeigt', 'steht'), 6, 77); leute = [b.stelle(i, (o[0] + x, o[1] + y, 0), zu((x, y), (0, 0))) for i, (o, x, y) in enumerate((O_[0], -4.3, 1.5), ) ] if False else []
    for j, o in enumerate(O_):
        for i, (x, y) in enumerate(((-3.6, 2.4), (3.4, 3.4))): leute.append(b.stelle(i + 2 * j, (o[0] + x, o[1] + y, 0), zu((x, y), (0, 0))))

    def pose(t):
        i = 0 if t < a + d else 1 if t < a + 2 * d else 2; grund(s, ort=O_[i], drehung=0); lebe(s, t, wind=.05, armR=(-.55, .1, .75), armL=(-.55, -.1, -.75), ellR=1.25, ellL=1.25); schau(s, (O_[i][0], O_[i][1] - 20, 4.4), .5); s.mimik(bl(s, t, 'froh' if i == 1 else 'offen'), 'laecheln')
        n.grund['ort'] = (2.2, 9.5, 0 if t < a else -90); lebe(n, t, **P['locker']); schau(n, (-.5, 20, 4.4), .7); n.mimik('genervt' if t > .9 else bl(n, t), 'schief')
    z.cam(0, (3.9, 13.9, 4.6), (1.7, 9.0, 4.5), (3.5, 13.5, 4.6), (1.7, 9.0, 4.55), linse=40, blende=.6)
    for i, o in enumerate(O_): z.cam(a + i * d, (o[0], o[1] - 15.5, 5.0), (o[0], o[1], 5.3), (o[0], o[1] - 14.3, 5.0), (o[0], o[1], 5.3), linse=27, kurve='lin')
    return pose


@szene(34)
def s34(z):
    k = O.besenkammer(); st, l = k['nachtlicht']; n = nilo(); a = z.bei('ausgemacht') - .05; grund(n, ort=(.9, 2.9, 0), drehung=pi * .93); blau = licht('AREA', (-4.4, -2.5, 7.4), 330, (.38, .56, 1), 3, ziel=(.5, 3, 3)); licht('AREA', (3.8, -4, 6), 40, (.45, .62, 1), 3, ziel=(0, 3, 4)); f = licht('POINT', (1.7, 1.7, 2.3), 22, (1, .56, .20), .25)

    def pose(t):
        an = 1 if t < a else 0; st(9 * an); l.data.energy = 420 * an; x = weich(t, .1, a - .05) * (1 - weich(t, a + .12, a + .50)); lebe(n, t, **P['locker']); greif(n, 'L', (-.25, 4.45 - .12 * weich(t, a - .1, a), 4.35), x=x); w = weich(t, a + .15, a + .60); n.pose(**{**n.grund, **P['locker'], 'drehung': pi * .93 + 2.5 * w}) if x <= 0 else None
        if x > 0: n.wurzel.rotation_euler = (0, 0, pi * .93 + 2.5 * w)
        schau(n, (-.3, 4.9, 4.3) if t < a + .3 else (-3.0, -4, 4.8), .8); n.mimik(bl(n, t), 'strich' if t < a else 'laecheln')
    z.cam(0, (-3.6, -3.4, 5.0), (.5, 3.6, 4.1), (-2.9, -2.6, 4.9), (.6, 3.6, 4.15), linse=32, blende=.9)
    return pose


def pruefung(z, lampe=1.0, pub=('sitzt', 'sitzt', 'zeigt', 'sitzt'), saat=3, n_=True, frei=(), licht_=1.0):
    L, pl = O.halle(lampe=lampe, licht_=licht_); pl = [p for p in pl if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 7 for q in frei)]; P_ = Publikum(pl, pub, 8, saat, dz=.35, zurueck=.7); n = None
    if n_: n = nilo(); grund(n, ort=(0, 0, 0), drehung=pi)
    return L, pl, P_, n


@szene(35)
def s35(z):
    L, pl, pub, n = pruefung(z); a = z.s[1]; licht3((0, -6, 4), .7, pi); F = E.Teilchen((0, 0, -90), 1, 99)

    def pose(t):
        pub.pose(t, .12 if t > a else .03); grund(n, ort=(0, -17 + 4.2 * t, 0), drehung=pi); lebe(n, t, wind=.25, **n.gehen(t)); n.mimik(bl(n, t), 'strich')
    z.cam(0, 0, 0, linse=23, bahn=lambda x, t: ((1.7 - .9 * x, -26.5 + 4.2 * t, 2.6 + .6 * x), (-.2, 10, 6.4), 0))
    z.cam(a, 0, 0, linse=24, bahn=lambda x, t: ((-5 + 7 * x, -8 + 2 * x, 9.5 + 5 * x), (20 - 2 * x, 3 + 4 * x, 3.2), .04))
    return pose


@szene(36)
def s36(z):
    L, pl, pub, n = pruefung(z); licht3((0, 0, 4.4), 1.0, pi, abstand=6.5); a = z.s[1]; tp = Tropfen(n); tp2 = Tropfen(n)

    def pose(t):
        pub.pose(t); s = rampe(t, .2, z.sprich); z_ = .020 * S(t * 47) * (.4 + s); lebe(n, t, atem=.2, armR=(.05, .10, .30), armL=(-.05, -.10, -.30), ellR=.25, ellL=.25); n.kopf.rotation_euler = (-.10 * s + z_, z_ * 1.6, z_ * .8); n.rumpf.location = (0, 0, .05 * s); u = t % 1.9
        n.mimik('kneif' if t > a or 1.0 < t < 1.9 else 'wuetend', 'welle'); tp.pose((t * .42) % 1); tp2.pose((t * .42 + .55) % 1); tp2.o.location.x *= -1
    z.cam(0, (1.4, 7.6, 4.3), (0, 0, 4.25), (1.1, 6.4, 4.4), (0, 0, 4.35), linse=42, blende=.7)
    z.cam(a, (-.5, 4.3, 4.75), (0, 0, 4.68), (-.35, 3.1, 4.72), (0, 0, 4.70), linse=45, blende=.45, w=1.4)
    return pose


@szene(37)
def s37(z):
    L, pl, pub, n = pruefung(z, 1.35); a = z.s[1]; b = z.bei('nichts') if 'nichts' in z.text else z.sprich - .5; wl = spot((0, -4, 13), (0, -30.6, 9.2), 90000, kegel=.62, gr=.3); wl.data.spot_blend = .12; k = licht3((0, 0, 4), .55, pi)

    def pose(t):
        pub.pose(t); lebe(n, t, wind=.25, **P['locker']); schau(n, (0, 27, 9), .6 if t < a else .2); n.mimik('kneif' if t < a + .8 else bl(n, t), 'strich')
    z.cam(0, (-1.6, -10.5, 1.7), (.2, 10, 7.2), (-1.0, -8.6, 1.9), (.1, 10, 7.0), linse=25)
    z.cam(a, (1.2, 11.5, 3.7), (-.5, -12, 6.0), (.9, 9.6, 3.9), (-.4, -12, 6.0), linse=30)
    z.cam(b - .12, (0, -2.5, 6.5), (0, -30, 9.0), (0, -6.5, 7.6), (0, -30, 9.1), linse=26, kurve='lin')
    return pose


@szene(38)
def s38(z):
    o = None; L, pl = O.halle(lampe=.9); vorn = sorted([p for p in pl if p[0] > 0 and math.hypot(p[0], p[1]) < 19.5], key=lambda p: abs(p[1]))[:5]; vorn.sort(key=lambda p: p[1]); vorn = vorn[::2]; pub = Publikum([p for p in pl if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 4 for q in vorn)], ('sitzt',), 8, 5, dz=.35, zurueck=.7); F = []; a = z.bei('gehustet') - .1
    for i, p in enumerate(vorn): f = Figur('V%d' % i, ('laterne', 'kerze', 'fackel')[i], haar=[('bob', (.55, .30, .10)), ('wuschel', (.05, .03, .02)), ('stachel', (.72, .50, .20))][i], haut=[(1, .62, .44), (.95, .60, .42), (.36, .17, .09)][i], saat=90 + i); grund(f, ort=(p[0] - S(p[3]) * .7, p[1] + C(p[3]) * .7, p[2] + .35), drehung=p[3], **HALTUNG['sitzt']); F.append(f)
    m = Vector(F[1].grund['ort']); r = Vector((-1, -m.y / m.x, 0)).normalized(); licht3(m + Vector((0, 0, 3)), 1.0, -pi / 2)

    def pose(t):
        pub.pose(t); h = sum(S(pi * rampe(t, x, x + .22)) for x in (a, a + .3)); lebe(F[1], t, rumpf=(.26 * h, 0, 0), kopf=(.22 * h, 0, 0)); q = basis_matrix(F[1].kopf) @ Vector((-.05, -.86, .28)); greif(F[1], 'R', q, x=weich(t, a - .25, a) * (1 - weich(t, a + .62, a + .95))); F[1].mimik('kneif' if h > .1 else bl(F[1], t), 'o' if h > .1 else 'strich')
        for f in (F[0], F[2]): lebe(f, t); schau(f, kopfort(F[1]), weich(t, a + .15, a + .4)); f.mimik(bl(f, t), 'strich')
    z.cam(0, m + r * 9.5 + Vector((0, 0, 3.6)), m + Vector((0, 0, 3.1)), m + r * 8.2 + Vector((0, 0, 3.6)), m + Vector((0, 0, 3.2)), linse=23, blende=1.2)
    return pose


@szene(39)
def s39(z):
    L, pl, pub, n = pruefung(z); l = lehrer(); grund(l, ort=(-6.5, 3.5, 0), drehung=zu((-6.5, 3.5), (0, 0))); br = klemmbrett(None); halte(l, 'L', br, (.15, -.55, -1.02), (1.0, 0, 0)); a = z.s[1] if len(z.s) > 1 else z.bei('Kerze'); licht3((-6.5, 3.5, 4), .85, zu((-6.5, 3.5), (0, 0)) - .3, abstand=7)

    def pose(t):
        pub.pose(t); lebe(n, t, **P['locker']); lebe(l, t); greif(l, 'L', (-4.75, 2.9, 2.75)); greif(l, 'R', (-5.35 + .12 * S(t * 9), 1.75, 3.1), x=1 if t < a else 1 - weich(t, a, a + .3)); bk = weich(t, a * .36, a * .44) * (1 - weich(t, a * .74, a * .82)) if a > 1.6 else 0; schau(l, (-4.8, 2.2, 3.1) if t < a - .1 else (0, 0, 4.4), .8); schau(l, (0, 0, 4.4), bk); l.mimik(bl(l, t, 'offen' if t < a else 'genervt'), 'o' if t < max(.35, min(.65, a * .25)) or a < t < a + .4 else 'schief')
    z.cam(0, (-1.0, -3.6, 4.5), (-6.3, 3.3, 4.0), (-1.7, -2.8, 4.5), (-6.3, 3.3, 4.15), linse=38, blende=.6)
    if a > 1.2: z.cam(a - .14, (-2.4, .1, 4.9), (-6.4, 3.4, 4.5), (-2.8, .4, 4.9), (-6.4, 3.4, 4.55), linse=44, blende=.5)
    return pose


@szene(40)
def s40(z):
    L, pl = O.halle(lampe=.95); a = z.bei('und alle'); p0 = min([p for p in pl if p[0] > 0 and math.hypot(p[0], p[1]) < 19.5], key=lambda p: abs(p[1] - 2)); pub = Publikum([p for p in pl if math.hypot(p[0] - p0[0], p[1] - p0[1]) > 3.4], ('lacht', 'zeigt', 'lacht', 'jubelt' if 'jubelt' in HALTUNG else 'lacht'), 8, 6, dz=.35, zurueck=.7); k = konrad(); o = Vector((p0[0] - .2, p0[1], p0[2])); grund(k, ort=o, drehung=p0[3]); licht3(o + Vector((0, 0, 4)), 1.05, -pi / 2)

    def pose(t):
        pub.pose(t, .28 if t > a else .06, 2.6); h = raus(t, .05, .3); lebe(k, t, wind=.3, armR=(-.35 * h, 2.25 * h, 0), armL=(-.35 * h, -2.25 * h, 0), ellR=.25, ellL=.25, rumpf=(-.10 + .20 * h, 0, 0), kopf=(-.18, 0, 0)); k.rumpf.location = (0, 0, .05 * S(t * 30) * (t < a)); ru = min(a - .5, z.bei('hat')); k.mimik('wuetend' if t < ru else 'froh', 'schrei' if t < ru else 'grins')
    z.cam(0, (7.4, p0[1] - 3.0, 2.6), (o.x, o.y, o.z + 3.9), (8.2, p0[1] - 2.6, 2.8), (o.x, o.y, o.z + 4.0), linse=30, rolle=-.07)
    z.cam(a, 0, 0, linse=30, schnell=True, w=2.5, bahn=lambda x, t: ((2, -3, 4.6), (2 + 20 * C(-.62 + 1.2 * x), -3 + 20 * S(-.62 + 1.2 * x), 5.6), .05 - .1 * x))
    return pose


@szene(41)
def s41(z):
    L, pl, pub, n = pruefung(z, .9); pub_ = None; w = Wolf(); W0 = Vector((2.6, -6.4, 0)); w.wurzel.location = W0; rz = zu(W0[:2], (0, 0)); w.wurzel.rotation_euler = (0, 0, rz); a = max(.95, z.bei('Schwanz') - .25); licht3((5, -14, 4), 1.2, .45, abstand=9); licht('AREA', (10, -22, 11), 3800, (.6, .75, 1), 5, ziel=(3, -10, 2)); h = Vector((S(rz), -C(rz), 0)); q = h.cross(Vector((0, 0, 1))); b = Besetzung(('lacht', 'zeigt', 'lacht'), 3, 44); ba = W0 - h * 8.4; U = [b.stelle(i, ba + q * (-3.3 + 3.3 * i) - h * (.6 if i == 1 else 0), zu((ba + q * (-3.3 + 3.3 * i))[:2], (0, 0))) for i in range(3)]; u0 = [u.rotation_euler.z for u in U]

    def pose(t):
        pub.pose(t, .2, 2.6); lebe(n, t, **P['locker']); w.sitz(.9, t, .10, kopf=(.10, 0, .12 * S(t * 2)), wedeln=1.6); w.zunge_raus(.5)
        for i, u in enumerate(U): x = raus(t, a + .20 * i, a + .20 * i + .4); u.rotation_euler = (-1.45 * x if i == 1 else 0, (0 if i == 1 else 1.45 if i == 0 else -1.45) * x, u0[i]); u.location.z = 1.5 * S(pi * min(1, x)) * .5 + .8 * x
    c = ba - h * 9.5; z.cam(0, W0 + h * 5.6 + q * 10.4 + Vector((0, 0, 4.2)), W0 + h * 4.6 + Vector((0, 0, 4.1)), W0 + h * 5.2 + q * 9.6 + Vector((0, 0, 4.3)), W0 + h * 4.6 + Vector((0, 0, 4.3)), linse=27)
    z.cam(a - .22, c - q * 3.6 + Vector((0, 0, 3.4)), ba + h * 6 + Vector((0, 0, 3.7)), c - q * 2.4 + Vector((0, 0, 3.6)), ba + h * 6 + Vector((0, 0, 3.8)), linse=27)
    return pose


@szene(42)
def s42(z):
    L, pl, pub, n = pruefung(z, 1.0, frei=((-17, -8),)); a, b = z.s[1], z.s[2]; s = sonntag(); o = (-11.5, -9.5, 0); grund(s, ort=o, drehung=zu(o, (0, -30)) + .55); unter_lampe(o, 11, 230, 1.4); licht3((o[0], o[1], 4), .28, zu(o, (0, -30)) + .5, abstand=7); m, st = schleier('WandDunkel', (.004, .010, .040), rand=.5); B_ = kasten('Dunkel', (2, .002, 2), 0, ort=(0, -30.28, 8.6), mats=[m]); B_.scale = (11.5, 1, 8.2); sm = leuchtmat('WandStern', (.75, .88, 1), 5); rnd = random.Random(7); ST = [(kugel('WSt', rnd.uniform(.05, .13), ort=(rnd.gauss(0, 4.6), -30.1, 8.6 + rnd.gauss(0, 3.2)), n=8, mats=[sm]), rnd.random()) for _ in range(46)]

    def pose(t):
        pub.pose(t); lebe(n, t, **P['locker']); lebe(s, t, wind=.05, armR=(-.55, .1, .75), armL=(-.55, -.1, -.75), ellR=1.25, ellL=1.25); schau(s, (-2, -30, 7), .75); s.mimik(bl(s, t, 'offen'), 'laecheln' if t < a else 'strich'); x = weich(t, b - .1, b + 1.0); st(.15 + 1.1 * x)
        for q, r in ST: q.scale = (max(.001, weich(x, .2 + .5 * r, .5 + .5 * r)),) * 3
    f = Vector(o); r = Vector((S(zu(o, (0, -30)) + .55), -C(zu(o, (0, -30)) + .55), 0)); z.cam(0, f + r * 8.5 + Vector((0, 0, 4.5)), f + Vector((0, 0, 4.4)), f + r * 5.0 + Vector((0, 0, 4.6)), f + Vector((0, 0, 4.55)), linse=42, blende=.6, kurve='lin')
    z.cam(a, (-7.5, 4.5, 6.4), (-2.5, -30, 7.2), (-6.5, 2.5, 6.4), (-1.8, -30, 7.4), linse=27)
    z.cam(b, (3.6, 8.8, 4.3), (-.4, -30, 8.2), (3.0, 6.2, 4.4), (-.4, -30, 8.6), linse=29, kurve='lin')
    return pose
