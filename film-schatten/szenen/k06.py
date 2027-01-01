"""Kapitel 6: Das Lichterfest."""
from szenen.werkzeug import *
BZ = 1.2        # Höhe der Bühne
TURM = Vector((-38, -60, 72))


def fest(saat=11, zeit='hell', lampe=1.0, pub=('sitzt', 'sitzt', 'staunt', 'sitzt'), frei=(), voll=.97, strahl_=True):
    """Hafentheater mit Publikum. lampe(x) regelt Turmlicht, Bühnenlicht und Strahl gemeinsam."""
    pl, T, l = D.theater(zeit=zeit); pl = [p for p in pl if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > q[2] ** 2 for q in frei)]; pu = Publikum(pl, pub, 9, saat, voll, dz=.35, zurueck=.7) if pub else None; h = T['z'] - 2; so = []
    if strahl_: vor = {o.name for o in bpy.context.scene.objects}; K.strahl('Fest', (-38, -60, h), (0, 0, BZ), 3.2, 14, (1, .84, .55), .42); so = [o for o in bpy.context.scene.objects if o.name not in vor]

    def lampe_(x, strahl=None):
        T['setze'](x); l.data.energy = 900000 * x
        for o in so: o.hide_render = (x if strahl is None else strahl) < .25
    lampe_(lampe); return dict(T=T, l=l, pub=pu, pl=pl, lampe=lampe_)


def riese(w, g, ort, rz=pi): w.wurzel.scale = (g,) * 3; w.wurzel.location = ort; w.wurzel.rotation_euler = (0, 0, rz)


@szene(64)
def s64(z):
    K.flur(); a, c = z.s[1], z.s[3]; M = Vector((6.15, 14, 5.5)); plakat(M, -pi / 2, 1.0); b = Besetzung(('staunt', 'zeigt', 'steht', 'mund_zu'), 7, 83); [b.stelle(i, (x, y, 0), zu((x, y), (6, 14)), .96) for i, (x, y) in enumerate(((1.7, 10.8), (1.9, 17.4), (-.2, 9.0), (-.4, 19.2), (-1.6, 17.2)))]; n = nilo(); p = pia(); m = Maus(.62); m.wurzel.parent = p.rumpf; m.wurzel.location = (-1.40, -.10, 2.0); grund(n, ort=(.2, 12.8, 0), drehung=pi / 2 + .05); grund(p, ort=(.2, 15.2, 0), drehung=pi / 2 - .05); licht('AREA', (1.0, 14, 10.2), 460, (1, .84, .62), 3, ziel=M)

    def pose(t):
        weg_ = -90 if t >= a else 0
        for f, y in ((n, 12.8), (p, 15.2)): f.grund['ort'] = (.2, y, weg_); lebe(f, t, **P['locker']); schau(f, M, .8)
        m.pose(t, 0, 0, kopf=(0, 0, .2 * S(t * 3)))
    z.cam(0, (-5.3, 11.0, 7.2), (4.6, 14.0, 5.0), (-3.6, 12.6, 7.1), (4.9, 14.0, 5.2), linse=30)
    z.cam(a, (1.2, 13.4, 6.6), (M.x, 14, 6.5), (2.0, 14.1, 5.2), (M.x, 14, 4.9), linse=27)
    z.cam(c, (3.0, 13.7, 3.6), (M.x, 13.9, 3.3), (3.7, 13.8, 3.3), (M.x, 13.9, 3.08), linse=33, blende=1.0)
    return pose


@szene(65)
def s65(z):
    D.festmeile('hell'); a, b = z.bei('Ja') - .1, z.bei('Aber') - .12; n = nilo(); p = pia(); m = Maus(.62); m.wurzel.parent = p.rumpf; m.wurzel.location = (1.40, -.10, 2.0); kl = zuckerwatte(None, gr=.34, farbe=(.45, .75, 1), saat=2); gr_ = zuckerwatte(None, gr=1.25, saat=1); gr_.parent = None; pz = zuckerwatte(None, gr=.85, farbe=(1, .62, .30), saat=3); grund(n, ort=(-1.75, 4, 0), drehung=.10); grund(p, ort=(1.95, 4, 0), drehung=-.12); licht3((0, 4, 4), .85, .1, abstand=9); be = Besetzung(('steht', 'zeigt', 'lacht', 'steht'), 8, 91); rnd = random.Random(4)
    for i in range(26): y = rnd.uniform(14, 52); x = rnd.uniform(-7, 7); be.stelle(i, (x, y, 0), rnd.uniform(-.7, .7) + (pi if i % 3 == 0 else 0))
    bart = [kugel('Bart', rnd.uniform(.10, .17), eltern=n.kopf, ort=(rnd.uniform(-.34, .34), -.60, rnd.uniform(.12, .36)), n=12, mats=[mat('Watte0.4', (1, .36, .55), rau=1, haut=.5, samt=.8, korn=.6, korngroesse=14)]) for _ in range(12)]; c = b + .62

    def pose(t):
        lebe(p, t, **P['locker']); greif(p, 'R', rel((1.95, 4), -.12, -1.1, -1.3, 2.6)); q = handort(p, 'R'); pz.location = (q.x, q.y - .05, q.z + .25); lebe(n, t, **P['locker']); h = weich(t, b, c); bi = weich(t, c, c + .15) * (1 - weich(t, c + .35, c + .55)); ab = weich(t, c + .32, c + .70); greif(n, 'R', rel((-1.75, 4), .10, -misch(misch(1.1, .40, h), 1.35, ab), -1.55 + .25 * bi, misch(misch(1.2, 2.45, h), 1.05, ab)), x=1 if t >= b - .05 else 0); q = handort(n, 'R'); gr_.location = (q.x, q.y - .05, q.z + .25 - (90 if t < b - .05 else 0)); gr_.rotation_euler = (.10 * h + .25 * bi, -.15 * h - .50 * ab, 0)
        schau(p, (-1.5, -2, 4.6) if t < a else (-1.75, 3, 4.6), .7); schau(n, (.4, -8, 4.6), .7); p.mimik(bl(p, t, 'offen' if t < b else 'genervt'), spr(p, t, .05, z.bei('sagte') - .1, 'strich', 'o') if t < a else 'strich'); n.mimik('froh' if bi > .3 else bl(n, t, 'genervt' if t < b else 'offen'), 'o' if a + .05 < t < a + .3 else ('laecheln' if t > c else 'strich'))
        for o in bart: o.hide_render = t < c + .25
        m.pose(t, 0, 0, kopf=(.15, 0, 0)); m.arme[0].rotation_euler = m.arme[1].rotation_euler = (-.9, 0, 0); M_ = basis_matrix(m.leib) @ Vector((0, -.34, .55)); kl.location = (M_.x, M_.y, M_.z)
    z.cam(0, (1.1, -2.6, 4.5), (2.2, 4, 4.35), (1.3, -1.9, 4.5), (2.25, 4, 4.4), linse=37, blende=.8)
    z.cam(a, (-1.5, -.5, 4.6), (-1.75, 4, 4.5), (-1.55, .1, 4.6), (-1.75, 4, 4.5), linse=40, blende=.6)
    z.cam(b, (-.1, -5.8, 4.3), (-.2, 4, 4.1), (-.2, -4.8, 4.3), (-.25, 4, 4.15), linse=35, blende=1.0)
    return pose


@szene(66)
def s66(z):
    auf, nix, run = z.bei('raufgehen') - .1, z.bei('nichts') - .1, z.bei('runtergehen') - .1; a, e = z.s[1], z.s[3]; f = fest(pub=None); n = nilo(); licht3((0, 1, BZ + 4), .55, pi, abstand=9)
    with Ort((-600, 0, 0)):
        kasten('Tb', (30, 18, .4), 0, ort=(0, 0, -.2), mats=[K.holz()]); kasten('Tw', (40, .4, 20), 0, ort=(0, 7, 8), mats=[K.stein()]); g = GrosseLaterne((0, 0, 0), 1.35, oel=.10, licht_st=170); licht('AREA', (6, -4, 7), 420, (1, .86, .66), 3, ziel=(0, 0, 1.2)); licht('AREA', (-5, 2, 6), 260, (.45, .62, 1), 3, ziel=(0, 0, 1.2))
    tr = [kugel('OelTr', .045, skal=(.8, .8, 1.5), n=12, mats=[mat('Oel', (.90, .42, .03), rau=.08, leucht=.55, leuchtfarbe=(1, .42, .03), lack=.8)]) for _ in range(2)]

    def pose(t):
        g.glut(.75 + .25 * S(t * 23) * S(t * 7), t); g.setze_oel(.13 - .03 * t / max(.1, a))
        for i, o in enumerate(tr): u = (t * .9 + i * .5) % 1; o.location = (-600 + .12 * (-1) ** i, -.18, 1.20 - .78 * u * u)
        if t < nix: x, rz, p = 9.0 * (t - nix), pi / 2 * (1 + weich(t, nix - .14, nix)), n.gehen(t)
        elif t < run: x, rz, p = 0, pi, P['locker']
        elif t < e: x, rz, p = 9.0 * (t - run), pi - pi / 2 * weich(t, run, run + .14), n.gehen(t)
        else: x, rz, p = 0, pi, P['locker']
        grund(n, ort=(x, 1, BZ), drehung=rz); lebe(n, t, wind=.3, **p); schau(n, (x + (20 if rz < 2 else 0), 20, 6), .6 if rz < 2 else .9); n.mimik(bl(n, t, 'offen' if t < e else 'genervt'), 'laecheln' if t > e + .7 else 'strich')
    z.cam(0, (-599.1, -5.2, 2.0), (-600, 0, .95), (-599.3, -3.6, 1.2), (-600, 0, .62), linse=42, blende=.7)
    z.cam(a, (0, 18.0, 5.0), (0, 0, 4.9), (0, 16.6, 5.0), (0, 0, 4.9), linse=27)
    z.cam(e, (.7, 6.2, BZ + 4.7), (0, 1, BZ + 4.5), (.5, 4.9, BZ + 4.7), (0, 1, BZ + 4.62), linse=40, blende=.6)
    return pose


@szene(67)
def s67(z):
    f = fest(pub=('sitzt', 'jubelt' if 'jubelt' in HALTUNG else 'staunt', 'sitzt', 'zeigt'), strahl_=False); moe = [Kraehe(2.0) for _ in range(6)]; W = mat('Moewe', (.85, .86, .88), rau=.8); [alles_faerben(m.wurzel, W) for m in moe]; kon = E.Teilchen((0, 0, -90), 1, 99)

    def pose(t):
        f['pub'].pose(t, .28, 2.4)
        for i, m in enumerate(moe): m.flieg(t, 2.2, i * .3); w = .6 * t + i * 1.0; m.wurzel.location = (-16 + 16 * C(w) + 5 * i, -24 + 12 * S(w), 30 + 2.5 * i); m.wurzel.rotation_euler = (0, 0, w + pi)
    z.cam(0, 0, 0, linse=24, bahn=lambda x, t: ((14 - 10 * x, 76 - 20 * x, 34.6 + 3.6 * weich(x)), (-7 - 3 * x, -12, 9 - 5 * x), .05 * (1 - x)))
    return pose


@szene(68)
def s68(z):
    f = fest(); a = z.s[1]; b = z.bei('Bitte'); k = konrad(); w = Wolf(); WO = Vector((-2.3, -3.6, BZ)); n = nilo(); p = pia(); grund(n, ort=(11.0, 6.5, BZ), drehung=-pi / 2 - .4); grund(p, ort=(12.2, 9.4, BZ), drehung=-pi / 2 - .2); licht3((0, 2, BZ + 4), .85, pi - .5, abstand=9)

    def pose(t):
        f['pub'].pose(t, .10); riese(w, 1, WO); w.steh(t, .03, kopf=(.10, 0, 0), hals=(.35 * weich(t, a - .2, a + .3), 0, 0), wedeln=.3); w.blinzel(1 if (t * .6) % 1 < .06 else 0)
        for g in (n, p): lebe(g, t, **P['locker']); schau(g, (0, 2, BZ + 5), .8); g.mimik(bl(g, t), 'strich')
        if t < a: y = -6 + 3.2 * t; grund(k, ort=(3.0, y, BZ), drehung=pi); lebe(k, t, wind=.2, **k.gehen(t)); k.mimik(bl(k, t, 'offen'), 'strich'); riese(w, 1, (-2.0, y - 4.4, BZ)); w.geh(t, .9)
        else: grund(k, ort=(.45, 2.35, BZ), drehung=-pi / 2 - .80); lebe(k, t, **P['locker'], rumpf=(.12, 0, 0)); greif(k, 'R', (-.95, 2.95, BZ + 3.75)); schau(k, (-3, 3.0, BZ + 4.6), .6); k.mimik('traurig' if 'traurig' in getattr(k, 'AUGEN', ()) else bl(k, t, 'zu' if t > b + 1.1 else 'offen'), spr(k, t, b, z.sprich - .05, 'traurig', 'o'))
    z.cam(0, (4.6, -19.5, 5.4), (.4, 6, 7.0), (4.0, -17.0, 5.4), (.4, 6, 7.0), linse=26)
    z.cam(a, (-1.6, 9.4, BZ + 4.9), (-.95, 2.0, BZ + 4.45), (-1.5, 8.0, BZ + 4.9), (-.85, 2.0, BZ + 4.6), linse=40, blende=.7)
    z.cam(b - .12, (-1.35, 6.5, BZ + 4.75), (-.25, 2.4, BZ + 4.55), (-1.0, 5.7, BZ + 4.7), (-.2, 2.4, BZ + 4.6), linse=44, blende=.6)
    return pose


@szene(69)
def s69(z):
    G = D.galerie('hell', .55); s = sonntag(); a = z.bei('Lampe') - .25; R = (2.3, -7.55, 3.55); rad = handrad(R, 1.35); kasten('RadB', (.7, .9, 3.0), .1, ort=(2.3, -7.0, 1.5), mats=[eisen()]); SO = (2.0, -9.9, 0); grund(s, ort=SO, drehung=pi - .10); licht('AREA', (7.5, -13, 7), 520, (1, .80, .56), 3, ziel=(2.2, -9, 3.6)); licht('AREA', (-5, -14, 8), 420, (.62, .60, 1), 4, ziel=(1, -9, 4)); gl = licht('AREA', (-1.5, -7.2, 7.5), 0, (1, .86, .60), 3.5, ziel=(1.5, -13, 3))

    def pose(t):
        w = 2.6 * weich(t, .15, z.sprich + .1); rad.rotation_euler = (0, -w, 0); x = weich(t, a - .2, a + .8); G(.55 + 2.6 * x); gl.data.energy = 2600 * x
        if t < a: lebe(s, t, wind=.3, **P['locker']); v = .5 * S(w * 2); greif(s, 'R', (R[0] - 1.1 * C(w * .8 - .5), R[1] - .45, R[2] + 1.1 * S(w * .8 - .5) + .2)); greif(s, 'L', (R[0] + 1.1 * C(w * .8 - .5), R[1] - .45, R[2] - 1.1 * S(w * .8 - .5) + .2)); schau(s, R, .6)
        else: grund(s, ort=(SO[0] - 1.2, SO[1] - .6, 0), drehung=.10); lebe(s, t, wind=.55, **P['locker']); schau(s, (-2, -40, -8), .7)
        s.mimik('froh' if t > a + .45 else 'offen', 'laecheln')
    z.cam(0, (6.5, -6.5, 5.6), (1.9, -9.1, 4.2), (5.8, -6.8, 5.4), (1.95, -9.2, 4.3), linse=33, blende=1.0, fokus=(2.0, -9.3, 4.6))
    z.cam(a, (-1.5, -17.4, 3.2), (.9, -9, 4.9), (-.9, -15.6, 3.3), (.9, -9, 5.0), linse=30, blende=1.4)
    return pose


def kind(name='FestKind', ort=(0, 0, 0), dreh=0., haar=('bob', (.45, .22, .08)), haut=(1, .62, .44), saat=21):
    f = Figur(name, 'kerze', haar=haar, haut=haut, saat=saat); f.wurzel.scale = (.74,) * 3; grund(f, ort=ort, drehung=dreh); return f


@szene(70)
def s70(z):
    KI = (2.2, 21.3, .9); f = fest(frei=[(KI[0], KI[1], 2.7)]); a = z.s[1]; w = Wolf(); k = konrad(); grund(k, ort=(5.2, 2.4, BZ), drehung=pi - .2); ki = kind(ort=KI, dreh=0.0); wa = zuckerwatte(None, gr=.52, saat=5); fr = licht('AREA', (9, 24, 13), 3000, (1, .82, .60), 7, ziel=(0, 0, 6)); kl = licht('AREA', (-1, 14, 9), 420, (1, .84, .58), 2.2, ziel=(KI[0], KI[1], 4.2)); dr = E.druckring((-1.5, -1, BZ + .1), .4, 11, .7, (1, .85, .6), 1.2)

    def pose(t):
        f['pub'].pose(t, .08); g = 1 + .30 * raus(t, .25, .75) + .30 * raus(t, .95, 1.5) + .32 * raus(t, 1.75, 2.3) + .6 * weich(t, a, z.d); riese(w, g, (-1.8, -3.8 - 5.2 * (g - 1), BZ)); w.steh(t, .10 + .25 * weich(t, a, z.d), kopf=(-.05, 0, 0)); dr(t); lebe(k, t, wind=.35, **P['zuckt']); schau(k, (-1.8, 0, BZ + 5 * g), .9); k.mimik('schock', 'o')
        lebe(ki, t, **P['locker']); greif(ki, 'R', rel(KI, 0, -1.25, -1.0, 2.05)); q = handort(ki, 'R'); wa.location = (q.x, q.y - .05, q.z + .15); schau(ki, (0, 0, misch(6, 22, weich(t, a, z.d))), .95); ki.mimik('offen' if t < a + .5 else 'schock', 'laecheln' if t < a + .5 else 'o'); kl.data.energy = 420 * (1 - .9 * weich(t, a + .25, a + 1.1))
    z.cam(0, (-6.4, 19.0, 2.6), (.5, 0, 6.2), (-5.6, 18.6, 2.3), (.3, 0, 8.3), linse=23)
    z.cam(a, (.9, 15.9, 4.1), (KI[0] + .1, KI[1], 4.25), (1.2, 16.9, 4.1), (KI[0] + .1, KI[1], 4.35), linse=40, blende=.7)
    return pose


def haeuschen(ort, b=9., t_=8., h=9.):
    e = leer('Haeuschen', ort=ort); W = mat('HausPutz', (.62, .50, .36), rau=.8, korn=.4, korngroesse=2, fleck=.15); R = mat('HausDach', (.36, .07, .04), rau=.7, korn=.4, korngroesse=3); F = leuchtmat('HausFenster', (1, .74, .40), 3.5); kasten('HaK', (b, t_, h), .1, eltern=e, ort=(0, 0, h / 2), mats=[W]); d = flaeche('HaD', [(-b * .58, 0), (b * .58, 0), (0, b * .52)], t_ * 1.1, eltern=e, ort=(0, -t_ * .55, h), mats=[R])
    for x in (-.25, .25):
        for q in (.28, .68): kasten('HaF', (b * .18, .1, h * .17), .03, eltern=e, ort=(x * b, t_ / 2 + .03, q * h), mats=[F])
    kasten('HaT', (b * .17, .1, h * .30), .03, eltern=e, ort=(0, t_ / 2 + .03, h * .15), mats=[mat('HolzDunkel', (.022, .012, .008), rau=.7)]); kasten('HaS', (1.1, 1.1, 2.6), .05, eltern=e, ort=(b * .28, 0, h + b * .33), mats=[W]); return e


@szene(71)
def s71(z):
    f = fest(pub=('sitzt', 'staunt', 'mund_zu', 'sitzt')); a, b, c = z.s[1], z.s[2], z.s[3]; w = Wolf(); m, st = leuchtregler('WolfAugeG', (.80, .93, 1), 9); w.augenmat(m); k = konrad(); bu = bus((9.2, -3.5, BZ), pi); ha = haeuschen((9.5, -6, BZ)); fr = licht('AREA', (10, 30, 20), 7000, (1, .82, .60), 9, ziel=(0, 0, 9)); fr2 = licht('AREA', (16, 26, 46), 14000, (1, .84, .62), 10, ziel=(0, 4, 32)); wo = [kugel('Wolke', 5, ort=(x, y, q), skal=(2.2, 1, .5), n=18, mats=[mat('Wolken', (.72, .56, .60), rau=1, haut=.3, samt=.5)]) for x, y, q in ((-26, -30, 30), (30, -38, 35), (14, -50, 24), (-44, -48, 42))]

    def pose(t):
        f['pub'].pose(t, .05); bu.location.z = BZ if t < a else -90; ha.location.z = BZ if a <= t < b else -90; fr2.data.energy = 14000 if t >= b else 0
        grund(k, ort=(2.6, 5.5, BZ) if t < b else (0, 8, BZ), drehung=pi - .1); lebe(k, t, wind=.4, **P['zuckt']); schau(k, (-2, -2, 14), .9); k.mimik('schock', 'o')
        if t < a: riese(w, 1.80 + .1 * raus(t, 0, .3), (-4.4, -12.5, BZ)); w.steh(t, .12)
        elif t < b: riese(w, 2.35 + .25 * raus(t, a, a + .35), (-7.0, -11.5, BZ)); w.steh(t, .18, kopf=(.1, 0, 0))
        elif t < c: riese(w, 6.0 + .5 * raus(t, b, b + .4), (2, -34, -3)); w.steh(t, .25, kopf=(.25, .05 * S(t * 2), 0))
        else: riese(w, 6.5, (2, -34, -3)); w.steh(t, .10 + .25 * weich(t, c + 1.5, z.d), kopf=(.22, .10 * S(t * 1.3), .12 * S(t * .9)))
        u = t - c; q_ = t - z.bei('vergessen') - .12; v = weich(q_, 0, .22) * (1 - weich(q_, .26, .38)) + weich(q_, .50, .80); st(9 * (1 - .93 * v) if u > 0 else 9); w.blinzel((1 if .30 < u < .42 else 0))
    z.cam(0, (1.2, 19.0, 2.7), (1.8, -3, 7.0), (1.2, 18.4, 2.5), (1.8, -3, 7.3), linse=23, kurve='raus')
    z.cam(a, (1.6, 18.8, 2.3), (1.2, -4, 9.6), (1.6, 18.2, 2.1), (1.2, -4, 10.0), linse=21, kurve='raus')
    z.cam(b, (6.5, 46, 22.4), (1.2, 0, 22.0), (6.0, 44, 21.4), (1.2, 0, 23.0), linse=21, kurve='raus')
    ve = z.bei('vergessen') - .12; KM = lambda p: tuple(basis_matrix(w.kopf) @ Vector(p))
    z.cam(c, (15, 34, 27), (2, 4, 33), (11.0, 27, 29), (2, 4, 34.5), linse=33)
    z.cam(ve, 0, 0, linse=38, bahn=lambda x, t: (KM((misch(1.5, .9, x), misch(-6.6, -5.4, x), 1.5)), KM((0, -1.5, .30)), .04))
    return pose


@szene(72)
def s72(z):
    f = fest(pub=('sitzt', 'mund_zu', 'sitzt', 'staunt')); a = z.s[1]; w = Wolf(); riese(w, 6.5, (3.6, -21, BZ)); m, st = leuchtregler('WolfAugeG', (.80, .93, 1), 1.2); w.augenmat(m); k = konrad(); KP = (-3.2, 4.2, BZ); KD = zu(KP, (1.5, -14)); grund(k, ort=KP, drehung=KD); licht3((KP[0], KP[1], BZ + 4), .7, KD - .3, abstand=9); licht('AREA', (10, 26, 16), 3200, (1, .82, .60), 8, ziel=(0, -4, 6)); licht('AREA', (-16, 8, 12), 2400, (.42, .60, 1), 6, ziel=(-2, -8, 5))

    def pose(t):
        f['pub'].pose(t, .0); w.steh(t, .15, kopf=(.3, 0, 0)); lebe(k, t, wind=.45, **P['locker']); greif(k, 'L', rel(KP, KD, .5, -1.7, 3.9), x=weich(t, .25, .7)); k.hand_offen('L', True); schau(k, (1, -3, 30), .95); k.mimik(bl(k, t, 'offen'), spr(k, t, .05, a - .25, 'traurig', 'o') if t < a else 'traurig')
    z.cam(0, (-15.0, 4.6, 2.3), (-.4, .2, 6.4), (-13.6, 4.2, 2.2), (-.4, .1, 7.0), linse=24)
    z.cam(a, (-.9, -1.9, 20), (KP[0], KP[1], 3.6), (-1.2, -1.2, 16.5), (KP[0], KP[1], 4.0), linse=36, blende=2.0)
    return pose


PIA_S = Vector((.6, 21.2, .9))       # Pias Platz in der ersten Reihe


def pia_reihe1():
    p = pia(); m = Maus(.62); m.wurzel.parent = p.rumpf; m.wurzel.location = (1.40, -.10, 2.0); grund(p, ort=PIA_S, drehung=.0, **P['sitzt']); return p, m


def sprungwolf(w, x, g=5.2):
    """Der Riesenwolf im Sprung über die Bühne ins Publikum, x = 0 Absprung, x = 1 über der ersten Reihe."""
    riese(w, g, (1.5, misch(-44, -7, x), misch(-6, -12, x) + 15 * S(pi * .5 * min(1, x * 1.15)))); w.sprung(1, .85)


@szene(73)
def s73(z):
    f = fest(pub=('staunt', 'mund_zu', 'sitzt', 'staunt'), frei=[(PIA_S.x, PIA_S.y, 2.6)]); a, b = z.s[1], z.s[2]; w = Wolf(); m, st = leuchtregler('WolfAugeG', (.80, .93, 1), 2.5); w.augenmat(m); p, ma = pia_reihe1(); v = .62; pl = licht('AREA', (-2, 13, 9), 520, (1, .84, .58), 2.4, ziel=(PIA_S.x, PIA_S.y, 4.5)); licht('AREA', (10, 20, 24), 5200, (1, .82, .60), 9, ziel=(0, -6, 14)); kl = licht('AREA', (6, 15, 6), 130, (.50, .68, 1), 3, ziel=(PIA_S.x, PIA_S.y, 4.5))

    TL = [(o, o.data.energy) for o in bpy.context.scene.objects if o.type == 'LIGHT' and o.data.type == 'AREA' and o.data.energy > 10000]      # Himmelslicht des Theaters

    def pose(t):
        if t < v: riese(w, 5.2, (1.5, -44, -6)); w.verbeug(.75 * weich(t, 0, .4), t)
        elif t < a: sprungwolf(w, misch(0, .92, (t - v) / max(.1, a - v)))
        elif t < b: riese(w, 5.2, (0, 0, -900))      # ist über der Kamera, man sieht nur, wie es dunkel wird
        else: sprungwolf(w, 1.0)
        d = weich(t, a + .05, a + .75) if t < b else .55 + .45 * weich(t, b + .2, b + 1.1); f['lampe'](1 - .86 * d, 0 if t > a else 1); welt(1 - .72 * d); [setattr(o.data, 'energy', e_ * (1 - .85 * d)) for o, e_ in TL]; pl.data.energy = 520 * (1 - .93 * d); f['pub'].pose(t, .10 if t > a else 0, 3)
        lebe(p, t); greif(p, 'L', rel(PIA_S, 0, .55, -1.15, 2.35)); schau(p, (.6, 4, misch(9, 24, weich(t, b, b + .9))), .95); p.mimik('offen' if t < b + .55 else 'schock', 'strich' if t < b + .55 else 'o'); ma.pose(t, 0, 1, kopf=(-.45, 0, 0))
    z.cam(0, 0, 0, linse=21, schnell=True, bahn=lambda x, t: (Vector((4.5, 16.5, 3.0)) + wackel(t, v, .5), (1.5, misch(-16, 3, weich(t, v, a)), misch(16, 21, weich(t, v, a))), .06))
    z.cam(a, 0, 0, linse=23, bahn=lambda x, t: (Vector(misch((-4, 4.0, 9.5), (-2, 8.5, 6.8), x)) + wackel(t, a + .15, .22, 7, 3), misch((5, 42, 15.0), (5, 42, 16.5), x), .05 * x))
    z.cam(b, (-.7, 15.0, 4.3), (PIA_S.x + .35, PIA_S.y, 4.85), (-.2, 16.4, 4.2), (PIA_S.x + .35, PIA_S.y, 4.9), linse=38, blende=.7)
    return pose


def nachtkugel(name='NachtK'):
    """Ein Stück Nacht zum Herausquellen: Kugel voller Sterne mit weichem, welligem Rand."""
    bm = bmesh_kugel(4); 
    for v in bm.verts: n_ = noise.fractal(v.co * 1.3, 1, 2, 4); v.co *= 1 + .30 * n_
    return objekt(name, B._fertig(bm, name), mats=[E.nachthaut()])


def bmesh_kugel(u=4):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=u, radius=1); return bm


def nachtaugen(f, glanz=8):
    """Sternenweiße Augen, die über die normalen gelegt und umgeschaltet werden. Gibt schalte(an, zu=0) zurück."""
    m = leuchtmat('NachtAuge', (.82, .93, 1), glanz); A = [kugel('NA', .105, eltern=f.kopf, ort=(x, -.60, .70), skal=(1.15, .5, 1.55), n=16, mats=[m]) for x in (-.235, .235)]

    def s(an, zu_=0.):
        for o in A: o.hide_render = not an; o.scale = (1, 1, max(.05, 1 - zu_))
    s(False); return s


def sternstaub(n, mitte, groesse, saat=6, r=.03, st=7, farbe=(.72, .86, 1)):
    return K.staub(mitte, groesse, n, r=r, farbe=farbe, st=st, saat=saat, name='SternSt%d' % saat)


@szene(74)
def s74(z):
    from szenen.k02 import ida_nilo
    i, kn = ida_nilo(z); g = GrosseLaterne((.72, 0, 1.4), .50, oel=.55, licht_st=34); grund(kn, ort=(1.9, 1.3, 0), drehung=-pi / 2 + .55); grund(i, ort=(-1.5, .9, 0), drehung=pi / 2 - .35, **P['kniet']); a, b = z.s[1], z.s[2]; zu_ = z.bei('zumacht') - .15; D.himmel('schwarz')
    n = nilo(laterne=False); N0 = (800, 0, 0); grund(n, ort=N0, drehung=0); h = GrosseLaterne((800.05, -1.55, 1.72), .62, oel=.10, licht_st=70); na = nachtaugen(n); nk = Nachtwolke(80, 5); kl = licht('AREA', (796, -5, 7), 380, (.45, .62, 1), 3, ziel=(800, 0, 3.6)); wl = licht('AREA', (804, -4, 5.5), 260, (1, .74, .44), 2.4, ziel=(800, 0, 3.4)); kasten('Hint', (60, .5, 40), 0, ort=(800, 14, 8), mats=[K.stein()]); ss = sternstaub(260, (800, 1.0, 4.5), (11, 7, 8)); nl = licht('POINT', (800, -2.4, 2.3), 0, (.55, .74, 1), .3)

    def pose(t):
        g.glut(1, t); x = weich(t, zu_ - .45, zu_ + .1); g.offen(.85 * (1 - x)); lebe(kn, t, **P['locker']); greif(kn, 'R', (.95, .55, 2.75)); schau(kn, (.7, -.2, 2.2), .9); kn.mimik(bl(kn, t, 'offen'), 'strich' if x < .9 else 'laecheln'); lebe(i, t); q = Vector(misch((-.05, -1.1, 2.35), (.80, -.62, 2.1), x)); greif(i, 'R', q); schau(i, (.7, -.3, 2.1), .9); i.mimik(bl(i, t, 'offen'), 'laecheln')
        u = weich(t, a + .35, a + .75); v = weich(t, b, b + .8); h.offen(.10 * u + .14 * v); h.glut(1 - .62 * u, t); lebe(n, t, wind=.25 * u, haar=.5 * v, **P['locker']); greif(n, 'L', (800.55, -1.30, 1.75)); greif(n, 'R', (799.55 + .15 * u, -2.02 - .10 * u, 2.50)); schau(n, misch((800, -2.2, 2.4), (800, -8, 5.0), weich(t, b + .02, b + .30)), .8); an = t > b + .28; n.mimik('zu' if b + .16 < t else 'offen', 'strich'); na(an, 0 if t > b + .38 else .6)
        nk.pose(t, (800.12, -1.90, 2.40), 0 if t >= b else .25 * weich(t, a + .30, a + .45) + .75 * weich(t, a + .4, a + 1.5), 1.75, .19, (.62, -.25, .55), .50, .55); nl.data.energy = 45 * u + 90 * v; ss.location = (0, 0, .5 * (t - a)); ss.hide_render = t < a + .4; wl.data.energy = 260 * (1 - .8 * v); kl.data.energy = 380 * (1 - .3 * v)
    z.cam(0, (2.3, -4.3, 3.7), (.35, .1, 2.80), (1.9, -3.6, 3.5), (.4, .1, 2.75), linse=33, blende=.8)
    z.cam(zu_ - .62, (1.75, -2.15, 2.75), (.72, -.15, 2.02), (1.50, -1.75, 2.55), (.72, -.15, 2.02), linse=42, blende=.7)
    z.cam(a, (801.0, -5.9, 3.1), (800.0, -1.3, 2.55), (800.7, -4.9, 2.9), (800.05, -1.3, 2.5), linse=42, blende=.6)
    z.cam(b, (800.3, -5.2, 4.1), (800, 0, 4.45), (800.15, -3.7, 4.3), (800, 0, 4.55), linse=40, blende=.6)
    return pose


def standbild(saat=13, lampe=.10, pub=('staunt', 'mund_zu', 'sitzt', 'staunt'), frei=(), wolf=True, zeit='schwarz'):
    """Die angehaltene Welt: dunkelblau, Turmlicht klein, Wolf in der Luft, Nilo mit offenem Türchen in der Bühnenmitte."""
    f = fest(saat, zeit, lampe, pub, frei=[(PIA_S.x, PIA_S.y, 2.6), *frei], strahl_=False); w = Wolf(); m, st = leuchtregler('WolfAugeG', (.80, .93, 1), 4); w.augenmat(m)
    if wolf: sprungwolf(w, 1.0)
    else: riese(w, 1, (0, 0, -900))
    welt(3.2); licht('AREA', (-46, -34, 52), 90000, (.34, .54, 1), 26, ziel=(0, 20, 14)); licht('AREA', (52, 24, 46), 26000, (.50, .58, 1), 24, ziel=(0, 24, 8)); n = nilo(); NP = (-3.0, 7.0, BZ); grund(n, ort=NP, drehung=pi - .15); na = nachtaugen(n); nl = licht('POINT', (NP[0], NP[1] + 1.4, BZ + 2.2), 260, (.60, .78, 1), .4); f['nl'] = nl; return f, w, n, NP, na


@szene(75)
def s75(z):
    f, w, n, NP, na = standbild(); a = z.sprich + .05; k = licht3((NP[0], NP[1], BZ + 4), .55, pi, warm=(.62, .78, 1), abstand=7); ss = sternstaub(420, (NP[0], NP[1] - 3, BZ + 5), (16, 9, 11), 7, .035); ko = E.Teilchen((1.5, 20, 9), 1, 99)

    def pose(t):
        lebe(n, t, wind=.05, haar=.35 * (1 - weich(t, a, a + .4)), **P['locker']); greif(n, 'R', rel(NP, pi - .15, .25, -1.25, 2.35)); schau(n, (.5, 26, 9), .6); n.mimik('zu', 'o' if .08 < t < .08 + (z.sprich - .1) * .75 else 'strich'); na(True); ss.location = (0, 0, .25 * min(t, a))
        f['nl'].data.energy = 260 if t < a else 1500
    z.cam(0, rel(NP, pi - .15, .35, -3.9, BZ + 3.3), rel(NP, pi - .15, 0, 0, 4.58), rel(NP, pi - .15, .25, -3.4, BZ + 3.3), rel(NP, pi - .15, 0, 0, 4.6), linse=42, blende=.6)
    z.cam(a, (47, -23, 7.5), (-1, -1, 15.5), (43.5, -21.5, 7.2), (-1, -1, 15.8), linse=24, kurve='lin')
    return pose


def wellenmat():
    """Dunkles Wasser mit Rillen, zur Kante hin Schaum (Attribut 'schaum')."""
    m = mat('Welle', (.006, .055, .095), rau=.12, lack=1, leucht=.05, leuchtfarbe=(.02, .25, .42)); nt = m.node_tree; L = nt.links.new; P = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED')
    if 'Schaum' in nt.nodes: return m
    at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'schaum'; at.name = 'Schaum'; tc = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .55; n.inputs['Detail'].default_value = 9; n.inputs['Roughness'].default_value = .68; L(tc.outputs['Object'], n.inputs['Vector'])
    s = nt.nodes.new('ShaderNodeMath'); s.operation = 'ADD'; L(at.outputs['Fac'], s.inputs[0]); L(n.outputs[0], s.inputs[1]); r = nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value = .86; r.inputs[2].default_value = 1.08; L(s.outputs[0], r.inputs[0])
    w = nt.nodes.new('ShaderNodeTexWave'); w.bands_direction = 'X'; w.inputs['Scale'].default_value = .16; w.inputs['Distortion'].default_value = 7; w.inputs['Detail'].default_value = 4; L(tc.outputs['Object'], w.inputs['Vector']); b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .55; b.inputs['Distance'].default_value = .9; L(w.outputs[0], b.inputs['Height']); L(b.outputs[0], P.inputs['Normal'])
    for so, weiss in (('Base Color', (.60, .76, .86, 1)), ('Emission Color', (.30, .52, .72, 1))):
        q = P.inputs[so]; x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; L(r.outputs[0], x.inputs[0]); x.inputs[7].default_value = weiss
        if q.is_linked: alt = q.links[0].from_socket; L(alt, x.inputs[6])
        else: x.inputs[6].default_value = q.default_value[:]
        L(x.outputs[2], q)
    ro = nt.nodes.new('ShaderNodeMapRange'); ro.inputs[3].default_value = .12; ro.inputs[4].default_value = .75; L(r.outputs[0], ro.inputs[0]); L(ro.outputs[0], P.inputs['Roughness']); return m


def welle(breite=64, hoehe=17, nx=90, nv=64):
    """Stehende Welle mit Überschlag nach +Y und Gischt aus Tropfen."""
    import bmesh
    bm = bmesh.new(); la = bm.verts.layers.float.new('schaum'); G = []
    for i in range(nx + 1):
        x = (i / nx - .5) * breite; h = hoehe * (.38 + .62 * math.exp(-(x / (breite * .27)) ** 2)) * (1 + .08 * S(x * .5)); r = h * .30; L_ = []
        for j in range(nv + 1):
            v = j / nv
            if v < .5: q = v / .5; y = -h * 1.5 * (1 - q) - .0; zq = (h - r * 0) * weich(q) * 1.0
            else: w = pi / 2 - (v - .5) / .5 * pi * 1.18; y = r * 1.25 * C(w); zq = h - r + r * S(w)
            k = noise.noise(Vector((x * .22, j * .10, 3))) * h * .06; L_.append(bm.verts.new((x + k, y + k, zq + k * .6)))
        G.append(L_)
    for A_, B_ in zip(G, G[1:]):
        for j in range(nv): bm.faces.new((A_[j], B_[j], B_[j + 1], A_[j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); [v.__setitem__(la, weich(j / nv, .50, .80)) for L_ in G for j, v in enumerate(L_)]
    e = leer('Welle'); o = objekt('WelleN', B._fertig(bm, 'WelleN'), eltern=e, mats=[wellenmat()]); so = o.modifiers.new('d', 'SOLIDIFY'); so.thickness = .5
    rnd = random.Random(5); bm = bmesh.new()
    for _ in range(900):
        i = rnd.randrange(nx); x = (i / nx - .5) * breite; h = hoehe * (.38 + .62 * math.exp(-(x / (breite * .27)) ** 2)); r = h * .30; w = pi / 2 - rnd.random() ** .6 * pi * 1.25; q = rnd.gauss(0, .10 * h); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rnd.choice((.03, .05, .07, .10, .15)) * h / 12, matrix=Matrix.Translation((x + rnd.gauss(0, .5), r * 1.25 * C(w) + abs(q) * .8 + .2, h - r + r * S(w) + q * .6)))
    objekt('Gischt', B._fertig(bm, 'Gischt'), eltern=e, mats=[mat('GischtW', (.62, .82, .95), rau=.15, lack=1, leucht=.28, leuchtfarbe=(.55, .80, 1))]); return e


@szene(76)
def s76(z):
    a, b = z.s[1], z.s[2]; f, w, n, NP, na = standbild(); p, ma = pia_reihe1(); licht3((PIA_S.x, PIA_S.y, 4.5), .55, .2, warm=(.66, .80, 1), abstand=8); ss = sternstaub(380, (1, 15, 9), (26, 20, 14), 8, .04)
    we = welle(); we.location = (4, -27.5, -3); licht('AREA', (26, -8, 22), 9000, (.48, .68, 1), 8, ziel=(4, -27, 8)); licht('AREA', (-14, -15, 3), 2600, (.30, .62, 1), 5, ziel=(2, -27, 9)); rnd = random.Random(12)
    with Ort((0, 0, 0)):
        M0 = Vector((15, 12.5, 7.5)); zu1 = zuckerwatte(None, (M0.x, M0.y, M0.z), 1.2, saat=4); zu1.rotation_euler = (.9, .5, .3); mo = Kraehe(1.5); alles_faerben(mo.wurzel, mat('Moewe', (.85, .86, .88), rau=.8)); mo.wurzel.location = (M0.x + 2.9, M0.y + 2.6, M0.z + 1.7); mo.wurzel.rotation_euler = (.1, .35, 1.0); hut = leer('Hut', ort=(M0.x - 2.6, M0.y + 1.2, M0.z + 1.1)); walze('HuK', .62, .8, r2=.50, n=28, eltern=hut, ort=(0, 0, .4), mats=[mat('HutR', (.5, .05, .04), rau=.9)]); walze('HuR', 1.05, .08, n=36, eltern=hut, mats=[mat('HutR', (.5, .05, .04), rau=.9)]); hut.rotation_euler = (.7, -.5, 0)
        F = [mat('Konf%d' % i, c_, rau=.6) for i, c_ in enumerate(((.9, .2, .15), (1, .65, .1), (.1, .55, .6), (.95, .9, .8), (1, .4, .6)))]
        for _ in range(170): kasten('Konf', (.16, .02, .11), 0, ort=(M0.x + rnd.uniform(-7, 7), M0.y + rnd.uniform(-3.5, 7), M0.z + rnd.uniform(-3.5, 4)), dreh=(rnd.uniform(0, 6), rnd.uniform(0, 6), rnd.uniform(0, 6)), mats=[rnd.choice(F)])
    licht('AREA', (M0.x - 4, M0.y - 7, M0.z + 5), 900, (.66, .80, 1), 3, ziel=M0)

    def pose(t):
        mo.flieg(.20, 1, 0); lebe(n, 0, **P['locker']); greif(n, 'R', rel(NP, pi - .15, .25, -1.25, 2.35)); schau(n, (.5, 26, 9), .6); n.mimik('zu', 'strich'); na(True); lebe(p, 0); schau(p, (.6, 8, 16), .95); p.mimik('schock', 'o'); ma.pose(0, 0, 0, kopf=(-.45, 0, 0))
    z.cam(0, 0, 0, linse=23, bahn=bogen((1.5, 17, 3), 19, 1.15, .45, 3.4, 2.6, (1.0, 15.0, 9.0), (1.0, 16.0, 9.5)))
    z.cam(a, (M0.x - 1.6, M0.y - 8.0, M0.z - .6), (M0.x + .2, M0.y + 3, M0.z + .7), (M0.x + .6, M0.y - 6.4, M0.z - .3), (M0.x + .2, M0.y + 3, M0.z + .8), linse=30, blende=1.2, kurve='lin')
    z.cam(b, (30, -6.0, 6.2), (2, -27, 6.0), (25, -8.0, 5.4), (2, -27, 6.6), linse=23, kurve='lin')
    return pose


@szene(77)
def s77(z):
    a, b, c = z.s[1], z.s[2], z.s[3]; f, w, n, NP, na = standbild(lampe=.10, pub=('staunt', 'sitzt', 'sitzt', 'mund_zu'), wolf=False); ba = Tier('baer', 1.5, saat=3); kr = [Kraehe(1.15) for _ in range(15)]; ka = [Tier('katze' if i % 4 else 'fuchs', .95 + .1 * (i % 3), saat=30 + i) for i in range(7)]; licht3((-3, 10, 4), .5, pi, warm=(.60, .76, 1), abstand=12); wl = licht('AREA', (13, 12, 9), 1500, (.52, .70, 1), 4, ziel=(-2, 12, 3)); bl_ = licht('AREA', (-22, 2, 10), 1900, (.52, .70, 1), 4, ziel=(-11, -3, 3)); H = K.holz(); stg = [walze('Stange', .16, 30, n=14, achse='X', ort=(0, 17.2, 5.0), mats=[messing()])] + [walze('StP', .16, 5, n=12, ort=(x, 17.2, 2.5), mats=[messing()]) for x in (-14, -7, 0, 7, 14)]; cl = licht('AREA', (4, 27 - 20, 9), 1100, (.52, .70, 1), 4, ziel=(0, -5, 1.5))

    def pose(t):
        for o in stg: o.hide_render = not b <= t < c
        lebe(n, t, **P['locker']); greif(n, 'R', rel(NP, pi - .15, .25, -1.25, 2.35)); schau(n, (-2.5, 13, 3), .8); n.mimik('zu', 'strich'); na(True); x = weich(t, .05, .75); g = misch(4.2, 1.25, x); riese(w, g, (-3.2, misch(20, 16.5, x), BZ + 6 * (1 - x) ** 2), 0); y = raus(t, .7, 1.25)
        if t < .72: w.sprung(1 - x, .4)
        else: w.lieg(y, t, .03)
        w.blinzel(weich(t, 1.3, 1.5)); u = weich(t, a + .1, a + .7); ba.wurzel.location = (-11, -3, BZ); ba.wurzel.rotation_euler = (0, 0, zu((-11, -3), (-4, 9))); ba.wurzel.location.z = BZ if t < c else -90; ba.lieg(u, t, .03); ba.blinzel(weich(t, a + .7, a + .85))
        for i, q in enumerate(kr):
            s_ = b + .03 * ((i * 7) % 15); k_ = raus(t, s_ - .55, s_ + .10); X = -8.4 + i * 1.2; q.wurzel.location = (X + (1 - k_) * 6 * (-1) ** i, 17.2 - 7 * (1 - k_), 5.45 + 9 * (1 - k_) ** 1.3); q.wurzel.rotation_euler = (.55 * weich(t, s_ + .2, s_ + .45), 0, pi)
            if k_ < .93: q.flieg(t, 3.4, i * .2)
            else: q.gelandet(1, 0); q.kopf.rotation_euler = (.9 * weich(t, s_ + .2, s_ + .45), 0, 0)
        for i, q in enumerate(ka): v = weich(t, c + .25 + i * .22, c + .55 + i * .22); q.wurzel.location = (-8.5 + i * 2.9, -7 + .5 * (i % 2), BZ); q.wurzel.rotation_euler = (0, 0, pi); q.lieg(v, t, .03); q.blinzel(weich(t, c + .6 + i * .22, c + .7 + i * .22))
        ss_ = t < a
        n.wurzel.location.z += 0 if ss_ else -90; w.wurzel.location.z += 0 if ss_ else -90
    z.cam(0, (11.5, 10.0, 4.4), (-3.1, 13.6, 5.6), (9.0, 10.2, 3.6), (-3.1, 13.0, 3.9), linse=26)
    z.cam(a, (-2.8, 9.0, 4.6), (-10.4, -2.2, 5.6), (-3.6, 7.6, 4.4), (-10.4, -2.2, 4.1), linse=27, blende=1.6)
    z.cam(b, (5.6, 8.2, 5.2), (-1.0, 17.4, 6.2), (4.2, 8.0, 5.2), (-1.4, 17.4, 6.0), linse=29, blende=1.8)
    z.cam(c, (-7.2, 1.6, 2.7), (-5.0, -7, 2.3), (7.2, 1.2, 2.5), (4.6, -7, 2.1), linse=29, blende=1.6)
    return pose


@szene(78)
def s78(z):
    f = fest(14, 'schwarz', .10, ('sitzt', 'staunt', 'sitzt', 'mund_zu'), strahl_=False); n = nilo(); NP = (0, 0, BZ); grund(n, ort=NP, drehung=pi); na = nachtaugen(n); licht('AREA', (-46, -34, 52), 80000, (.34, .54, 1), 26, ziel=(0, 20, 8)); licht('AREA', (40, 40, 60), 42000, (.52, .62, 1), 24, ziel=(0, 16, 2)); licht('SPOT', (0, 0, 30), 9000, (.80, .88, 1), .5, ziel=(0, 0, 0), kegel=.42); arten = []
    for i, (art, g) in enumerate((('wolf', .44), ('hirsch', .50), ('baer', .42), ('fuchs', .66), ('katze', .85), ('pferd', .46))):
        q = Tier(art, 1.0, saat=40 + i); q.steh(0); bpy.context.view_layer.update(); m1 = verschmelzen('Steh_' + art, q.wurzel, loeschen=False); q.verbeug(1); q.blinzel(1); bpy.context.view_layer.update(); m2 = verschmelzen('Beug_' + art, q.wurzel); arten.append((m1, m2, g))
    rnd = random.Random(7); TI = []; PL = [(C(w) * r, S(w) * r, BZ, 99) for r, k in ((5.8, 7), (9.9, 13), (13.6, 19)) for w in [2 * pi * (i + .5 * (r > 6)) / k for i in range(k)]] + [(p[0] * (1 - 1.15 / max(1, math.hypot(p[0], p[1]))), p[1] * (1 - 1.15 / max(1, math.hypot(p[0], p[1]))), p[2] + 1.0, 99) for p in f['pl'] if rnd.random() < .30]
    PL = [q for q in PL if math.hypot(q[0] - 2.6, q[1] + 4.3) > 4.2]
    for x, y, h, _ in PL:
        m1, m2, g = arten[rnd.randrange(6)]; r = math.hypot(x, y); g *= rnd.uniform(.85, 1.15) * (.85 if r > 16 else 1.05); e = leer('T78', ort=(x, y, h)); e.rotation_euler = (0, 0, zu((x, y), (0, 0))); e.scale = (g,) * 3; A_, B_ = objekt('A78', m1, eltern=e), objekt('B78', m2, eltern=e); TI.append((e, A_, B_, (.24 if r < 8 else 1.08 + (r - 9) * .030) + rnd.uniform(0, .10)))

    def pose(t):
        lebe(n, t, **P['locker']); greif(n, 'R', rel(NP, pi, .25, -1.25, 2.35)); na(True); n.mimik('zu', 'strich'); schau(n, (0, 30, 8), .6)
        for e, A_, B_, s_ in TI: x = t - s_; A_.hide_render = x > .06; B_.hide_render = x <= .06; e.rotation_euler.x = (.16 * weich(x, -.12, .06) if x < .06 else -.16 * (1 - weich(x, .06, .24)))
    z.cam(0, (2.7, -4.6, 6.1), (-1.0, 8, 3.0), (2.5, -4.1, 5.9), (-1.0, 8, 2.8), linse=27, blende=2.0, fokus=(-1, 5, 3))
    z.cam(.95, 0, 0, linse=24, bahn=lambda x, t: ((8 - 7 * x, -23 - 20 * x, 13 + 19 * x), (0, 8 + 3 * x, 3.5), .05 * (1 - x)))
    return pose


@szene(80)
def s80(z):
    a = z.bei('Müde') - .1; c = z.bei('zugemacht') - .05; f, w, n, NP, na = standbild(lampe=.10, wolf=False); k = konrad(); KP = (-2.6, 11.4, BZ); grund(n, ort=NP, drehung=pi - .1); grund(k, ort=KP, drehung=.10, **P['boden']); l1 = licht3((NP[0], NP[1], BZ + 4), .5, pi, warm=(.62, .78, 1), abstand=7); l2 = licht3((KP[0], KP[1], BZ + 2.5), .55, 0, warm=(.62, .78, 1), abstand=7); w1 = licht('AREA', (5, 15, 10), 0, (1, .80, .52), 3, ziel=(NP[0], NP[1], BZ + 4)); mo = E.Teilchen((-3, 9, BZ + 4), 46, c, 6, 'funken', (.66, .84, 1), 9, .05, (0, 0, .4), 1, 1.5, 3); g = GrosseLaterne((0, 0, 0), .46, oel=.05, licht_st=9); [setattr(o, 'hide_render', True) for o in n.laterne.children_recursive]; n.licht.data.energy = 0
    for o in l1 + l2: o.data.energy *= .55

    def pose(t):
        k.grund['ort'] = (KP[0], KP[1], KP[2] - (90 if a - .30 <= t < c - .35 else 0)); lebe(k, t); schau(k, kopfort(n), .9); k.mimik('schock', spr(k, t, .05, z.bei('hat') - .15, 'strich', 'o')); x = weich(t, c, c + .22); lebe(n, t, haar=.25 * (1 - x), wind=.5 * x * (1 - weich(t, c + .3, c + .9)), **P['locker']); greif(n, 'L', rel(NP, pi - .1, .55, -1.35, 2.05)); greif(n, 'R', rel(NP, pi - .1, misch(-.55, -.15, weich(t, c - .25, c)), -1.95, 2.55)); schau(n, kopfort(k), .8); an = t < a - .35; na(an, 0); n.mimik('zu' if an or t < a - .2 else 'genervt', spr(n, t, a, a + .5, 'strich', 'o') if t < c else 'strich')
        g.wurzel.location = rel(NP, pi - .1, .05, -1.60, 1.78); g.wurzel.rotation_euler = (0, 0, pi - .1); g.offen(.22 * (1 - x)); g.glut(.4 + .6 * x, t); f['lampe'](.10 + .8 * x); welt(3.2 + 3 * x); w1.data.energy = 110 * x; f['nl'].data.energy = 34 if t < c - .35 else 5; mo.pose(t); f['pub'].pose(t, .12 * x)
    z.cam(0, (-1.1, 8.0, BZ + 4.5), (-2.55, 11.4, BZ + 2.95), (-1.5, 8.5, BZ + 4.2), (-2.58, 11.4, BZ + 3.0), linse=36, blende=.7)
    z.cam(a - .30, (-2.3, 12.4, BZ + 3.9), (-3.0, 7, BZ + 4.45), (-2.5, 11.6, BZ + 4.1), (-3.0, 7, BZ + 4.55), linse=42, blende=.6)
    z.cam(c - .35, (-1.6, 11.3, BZ + 3.6), (-2.95, 8.4, BZ + 2.65), (-1.8, 11.0, BZ + 3.5), (-2.95, 8.4, BZ + 2.7), linse=42, blende=.7)
    return pose


def turmspitze(x0, blink=False):
    """Galerie mit Frau Sonntag neben der Lampe im Gegenlicht."""


@szene(81)
def s81(z):
    a, b = z.s[1], z.s[2]; f = fest(pub=None, strahl_=False); n = nilo(); NP = (-2, 4, BZ); grund(n, ort=NP, drehung=pi + .5); licht3((NP[0], NP[1], BZ + 4), .85, pi + .5, abstand=8); T = f['T']; h = T['z'] - 2; s = sonntag(); so = Vector((-38 + 4.6, -60 + 6.2, 74.9 - 2.0)); SD = zu(so[:2], NP[:2]); grund(s, ort=so, drehung=SD); gl = licht('AREA', (-38 + 14, -60 + 22, 84), 1900, (.66, .60, 1), 6, ziel=so + Vector((0, 0, 4))); M = (-38, -60, h)

    def pose(t):
        lebe(n, t, wind=.25, **P['locker']); schau(n, (-38, -60, 70), .62 * weich(t, .25, .9)); n.mimik(bl(n, t, 'offen'), 'strich'); lebe(s, t, wind=.75, **P['locker']); s.grund['armR'] = (-.3, .1, .6); schau(s, (NP[0], NP[1], 5), .55); s.mimik('offen', 'strich'); f['lampe'](.8)
    z.cam(0, rel(NP, pi + .5, 1.3, -4.9, 3.5), rel(NP, pi + .5, 0, 0, 4.65), rel(NP, pi + .5, 1.0, -4.3, 3.3), rel(NP, pi + .5, 0, 0, 4.75), linse=36, blende=.7)
    z.cam(a, (24, 30, 20), (-37, -58.5, 69), (21, 26, 20), (-36, -57.5, 74), linse=52, linse2=105, kurve='weich')
    z.cam(b, rel(so, SD, 2.6, -11, 1.6), rel(so, SD, -.9, 0, 4.1), rel(so, SD, 1.3, -6.6, 2.9), rel(so, SD, -.5, 0, 4.45), linse=36, blende=1.2)
    return pose


@szene(82)
def s82(z):
    G = D.galerie('hell', .8); s = sonntag(); SO = (.4, -11.6, 0); grund(s, ort=SO, drehung=.12); sp = licht('POINT', (0, -7.05, 7.2), 5200, (1, .80, .46), .10); be = besen((-3.2, -11.0, 0), (.02, .03, .3)); e = eimer((3.9, -11.3, 0), .9, gesicht=False); ho = leer('Hocker', ort=(-6.0, -11.4, 0)); walze('HoP', .9, .2, rund=.05, n=24, eltern=ho, ort=(0, 0, 2.0), mats=[K.holz()]); [walze('HoB', .09, 2, n=10, eltern=ho, ort=(.55 * C(w), .55 * S(w), 1), mats=[K.holz()]) for w in (.5, 2.6, 4.7)]; licht('AREA', (5, -24, 9), 520, (.62, .58, 1), 6, ziel=(0, -11, 3))

    def pose(t): lebe(s, t, wind=.75, **P['locker']); schau(s, (0, -40, -6), .5); s.mimik(bl(s, t, 'offen'), 'strich')
    z.cam(0, (1.2, -20.5, 9.5), (.1, -12.6, .3), (.7, -19.0, 6.6), (.2, -11.9, 2.6), linse=30, kurve='weich')
    return pose


@szene(83)
def s83(z):
    a, b = z.s[1], z.bei('Einmal') - .1; f = fest(pub=None, strahl_=False); n = nilo(); NP = (-2, 4, BZ); RZ = pi + .5; grund(n, ort=NP, drehung=RZ); licht3((NP[0], NP[1], BZ + 4), .42, RZ, abstand=8); vb = licht('AREA', rel(NP, RZ, -2.5, -7, 7.5), 0, (1, .86, .56), 2.0, ziel=(NP[0], NP[1], BZ + 4.5)); s = sonntag(); so = Vector((-38 + 4.6, -60 + 6.2, 72.9)); SD = zu(so[:2], NP[:2]); grund(s, ort=so, drehung=SD); gr = kugel('Blitz', 1, ort=(-38, -60, f['T']['z'] - 2 + 1.0), mats=[leuchtmat('Blitzlicht', (1, .88, .62), 20)])

    def pose(t):
        h = E.idas_zeichen(t, a); f['lampe'](.05 + 1.5 * h); f['l'].data.energy = 250000 * h; gr.scale = (.01 + 6.5 * h,) * 3; welt(.62); vb.data.energy = 720 * h; lebe(s, t, wind=.75, **P['locker']); s.mimik('offen', 'strich'); lebe(n, t, wind=.2, **P['locker']); schau(n, (-38, -60, 70), .55); k = weich(t, b + .9, b + 1.3); n.mimik('offen' if t < b + .5 else ('schock' if t > b + .9 else 'offen'), 'strich' if t < b + .5 else 'o')
    z.cam(0, (24, 30, 20), (-37, -59, 71), (21, 26, 20), (-37, -59, 72.5), linse=56, linse2=92, kurve='weich')
    z.cam(b - .05, rel(NP, RZ, .6, -4.4, 4.9), rel(NP, RZ, 0, 0, 4.62), rel(NP, RZ, .4, -3.3, 5.0), rel(NP, RZ, 0, 0, 4.68), linse=40, blende=.55)
    return pose
