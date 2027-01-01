"""Kapitel 7: Der Eisberg."""
from szenen.werkzeug import *
from szenen.k05 import turmfuss

HAARK = [('wuschel', (.012, .010, .012)), ('bob', (.55, .30, .10)), ('stachel', (.30, .10, .03)), ('lang', (.05, .025, .015))]
PLATZ_PIA, PLATZ_KON = (3, 9), (4, 6)
KINDER = [(1, 3), (1, 6), (1, 10), (1, 12), (2, 2), (2, 5), (2, 8), (2, 11), (2, 13), (3, 4), (3, 6), (3, 12), (4, 3), (4, 9), (4, 11), (4, 14), (5, 2), (5, 5), (5, 7), (5, 10), (5, 13), (6, 4), (6, 8), (6, 12), (7, 3), (7, 6), (7, 10), (7, 13), (8, 7)]      # 29 und dazu Pia und Konrad
STRAHLF = [(1, .78, .42), (.40, .85, 1), (.70, .52, 1), (1, .50, .62), (.55, 1, .68)]


def im_sessel(p): return (p[0], p[1] - .15, p[2] + 1.28)


def kino_voll(z=None, leinwand=1.0, projektor=.8, licht_=1.0, echte=True, strahlen=True, tiere=True, ohne=(), saat=17, tempo=.16):
    """Kino mit 31 schlafenden Kindern, aus jedem Kopf ein Strahl zur Leinwand, darin läuft der Schatten. Gibt dict und pose(t) zurück."""
    k = D.kino(leinwand, projektor, licht_); b = Besetzung(('sitzt',), 8, saat); koepfe = []; fig = {}
    for i, s in enumerate(KINDER):
        if s in ohne: continue
        p = im_sessel(k['sitze'][s]); b.stelle(i, p, 0, .98); koepfe.append((p[0], p[1] - .4, p[2] + 3.9))
    if echte:
        for name, s, f in (('pia', PLATZ_PIA, pia()), ('konrad', PLATZ_KON, konrad())): p = im_sessel(k['sitze'][s]); grund(f, ort=p, drehung=0, **P['sitzt']); f.mimik('offen', 'strich'); koepfe.append((p[0], p[1] - .4, p[2] + 3.9)); fig[name] = f
    rnd = random.Random(saat); T_ = []; arten = ['hase', 'fuchs', 'eule', 'wal', 'hirsch', 'krake', 'drache']
    for i, h in enumerate(koepfe):
        h = Vector(h); n = Vector((h.x * .50 + rnd.uniform(-2, 2), -34, rnd.uniform(8.5, 17.5))); c = STRAHLF[i % 5]
        if strahlen: K.strahl('kopf%d' % (i % 5), h, n, .28, 2.5, c, .62, flaechen=2)
        if tiere and (i % 2 == 0 or i >= len(koepfe) - 2):
            f = Flachtier(arten[i % 7], 1.0, .08, augenfarbe=(.95, .97, 1)); d = (n - h); f.wurzel.rotation_euler = (0, 0, math.atan2(d.y, d.x)); T_.append((f, h, n, rnd.random()))

    def pose(t):
        for f in fig.values(): lebe(f, t * .5, atem=1.6)
        for i, (f, h, n, p) in enumerate(T_): x = (t * tempo + p) % 1; q = h.lerp(n, x); f.wurzel.location = (q.x, q.y, q.z + .22 * abs(S(t * 8 + i)) * (.4 + x)); g = .30 + 1.5 * x; f.wurzel.scale = (g * min(1, x * 9 + .05),) * 3; f.pose(t)
    k.update(fig=fig, koepfe=koepfe, pose=pose, tiere=T_); return k


def schlafsaal():
    """Pias Zimmer: Steinwand, rundes Fenster mit Regen, Nachtlicht, Bett mit Kopfende zur Wand."""
    W = K.stein('SteinGang', (.030, .064, .092), (.044, .088, .122)); kasten('Bo', (16, 18, .3), 0, ort=(0, -3, -.15), mats=[K.holz('Dielen', (.045, .022, .012), (.10, .050, .024), rau=.35, richtung=(2.2, .25, 2))]); kasten('Wa', (16, .5, 10), 0, ort=(0, 5.2, 5), mats=[W]); [kasten('Wb', (.5, 18, 10), 0, ort=(x, -3, 5), mats=[W]) for x in (-7.5, 7.5)]; kasten('De', (16, 18, .3), 0, ort=(0, -3, 9.6), mats=[K.holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75)]); teppich_ = kasten('Tep', (4.4, 6.5, .06), .02, ort=(4.2, 0, .04), mats=[mat('TeppichG', (.05, .22, .17), rau=.95, samt=.5)])
    b = bett((0, 1.3, 0), (.05, .32, .24)); K.bullauge((4.4, 4.9, 5.6), 1.5, 0, hell=1.3, farbe=(.50, .66, .95)); m, st = leuchtregler('PiaNacht', (1, .62, .26), 9); nl = leer('PN', ort=(-3.3, 4.7, 4.3)); kugel('PNb', .26, eltern=nl, mats=[m]); kasten('PNs', (.5, .5, .2), .06, eltern=nl, ort=(0, .1, -.35), mats=[messing()]); l = licht('POINT', (0, -.9, .2), 300, (1, .62, .30), .35, eltern=nl); kasten('Nt', (1.9, 1.5, 2.2), .08, ort=(-3.3, 4.1, 1.1), mats=[K.holz()]); [kasten('Bu', (1.1, .8, .22), .03, ort=(-3.3 + .1 * i, 3.9, 2.3 + .23 * i), dreh=(0, 0, .25 * i), mats=[mat('Buch%d' % i, [(.45, .08, .05), (.05, .20, .24), (.50, .32, .08)][i], rau=.6)]) for i in range(3)]
    licht('AREA', (4.2, 3.4, 6.6), 150, (.50, .68, 1), 2, ziel=(.5, -1, 1.5)); return b, st, l


@szene(84)
def s84(z):
    a, c = z.s[1], z.s[2]; (e, ki, de), st, l = schlafsaal(); n = nilo(); m = Maus(.62); ma = ki.matrix_basis.translation; M0 = Vector((.1, 1.3 + 2.35, 1.98)); de.rotation_euler = (de.rotation_euler.x, de.rotation_euler.y, .45); de.location = de.location + Vector((1.1, -.5, -.05)); grund(n, ort=(-1.5, -5.6, 0), drehung=pi); licht('AREA', (-4, -6, 6.5), 120, (1, .72, .44), 2.5, ziel=(0, 3, 2)); tr = [kugel('MTr', .026, skal=(1, 1, 1.35), n=12, mats=[mat('TraeneM', (.30, .58, .90), rau=.05, lack=1, leucht=.35, leuchtfarbe=(.45, .75, 1))]) for _ in range(2)]

    def pose(t):
        f = 1 if (t * 2.1) % 1 > .18 or (t * 9) % 1 > .5 else .25; f *= .8 + .2 * S(t * 31); st(9 * f); l.data.energy = 300 * f
        lebe(n, t, **P['locker']); schau(n, (0, 4, 2), .8); m.wurzel.location = M0; m.wurzel.rotation_euler = (0, 0, .15); m.pose(t, 0, 1.0 if t > a else .4, kopf=(.10, 0, .25 * S(t * 1.1))); m.arme[0].rotation_euler = m.arme[1].rotation_euler = (-1.0, 0, 0)
        for i, o in enumerate(tr): u = (t * .8 + i * .5) % 1; p = basis_matrix(m.kopf) @ Vector(((-1) ** i * .17, -.35, .0 - .35 * u)); o.location = p; o.scale = (1 if t > c else .001,) * 3
    z.cam(0, (2.9, -11.6, 6.0), (-.2, 1.6, 2.3), (2.5, -10.4, 5.8), (-.1, 1.8, 2.2), linse=28)
    z.cam(a, (1.6, -1.2, 3.5), (.05, 3.7, 2.15), (1.3, -.3, 3.2), (.05, 3.7, 2.2), linse=38, blende=.7)
    z.cam(c, (.55, .9, 2.55), (.08, 3.6, 2.38), (.45, 1.5, 2.5), (.08, 3.6, 2.42), linse=46, blende=.4)
    return pose


@szene(86)
def s86(z):
    a = z.s[1]; g = O.gang(62); n = nilo(); m = Maus(.75); V = 7.4; D.himmel('sturm'); n2 = n
    st, l = turmfuss(1000); r = D.Regen((1000, -18, 0), (40, 34, 24), 900); T = None; licht('AREA', (980, -26, 16), 2600, (.42, .60, 1), 8, ziel=(1000, -14, 2)); licht('AREA', (1012, -34, 9), 700, (1, .72, .42), 4, ziel=(1000, -18, 3)); sp = [kugel('Spr', .05, n=8, mats=[leuchtmat('SpritzM', (.66, .80, 1), .9)]) for _ in range(40)]; rnd = random.Random(5); SV = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(1.5, 3.5), rnd.random()) for _ in sp]
    for s in (-1, 1): K.schiffslaterne((1000 + s * 9, -22, 7.5), 1.1, st=300); walze('Mast', .14, 7.6, n=12, ort=(1000 + s * 9, -21.4, 3.8), mats=[eisen()])

    def lauf(t): d = n.gehen(t, 2.7, 1.05); d.update(rumpf=(.30, 0, d['rumpf'][2] * 1.6), ellR=1.3, ellL=1.3); return d

    def pose(t):
        if t < a: y = 44 - V * t; grund(n, ort=(.2, y, 0), drehung=0); ym = y - 5.4; m.wurzel.location = (.3 + .5 * S(t * 2.2), ym, 0); m.wurzel.rotation_euler = (0, 0, .25 * C(t * 2.2)); ziel = (.3, ym, .5)
        else: y = -33 + V * (t - a); grund(n, ort=(1000, y, 0), drehung=pi); ym = y + 5.2; m.wurzel.location = (1000.2 + .5 * S(t * 2.2), ym, 0); m.wurzel.rotation_euler = (0, 0, pi + .25 * C(t * 2.2)); ziel = (1000, 0, 2)
        lebe(n, t, wind=.8, **lauf(t)); schau(n, ziel, .7); n.mimik('offen', 'o' if S(t * 9) > 0 else 'strich'); m.lauf(t, 7); r.pose(t)
        for o, (x, q, v, p) in zip(sp, SV): u = (t * 2.7 * .5 + p) % .5; fx = 1000 + (.5 if p > .5 else -.5); o.location = (fx + x * u * 2.2, y + .4 + q * u * 2.2, max(0, v * u - 9 * u * u)) if t >= a else (0, 0, -90)
        for st_, l_, o, f in g: k = .35 + .65 * weich(abs(o[1] - (y if t < a else 99)), 2, 9); st_(9 * k); l_.data.energy = 190 * k
    z.cam(0, 0, 0, linse=23, bahn=lambda x, t: ((.9 - .6 * x, 44 - V * t - 11.2 + 1.2 * x, .85), (.2, 44 - V * t - 2, 2.0 + .3 * x), .03))
    z.cam(a, 0, 0, linse=25, bahn=lambda x, t: ((1003.6 - 2 * x, -33 + V * (t - a) - 10.5 + 1.5 * x, 2.2), (999.6, -33 + V * (t - a) + 9, 4.9), -.03))
    return pose


@szene(87)
def s87(z):
    a, b, c = z.s[1], z.s[2], z.s[3]; D.himmel('sturm'); st, l = turmfuss(0, spalt=1.3); r = D.Regen((0, -7, 0), (26, 20, 22), 520); n = nilo(); m = Maus(.75); NP = (1.1, -6.2, 0); grund(n, ort=NP, drehung=pi, **P['kniet']); licht('AREA', (-14, -16, 12), 1300, (.42, .60, 1), 6, ziel=(0, -4, 2)); fl = licht('AREA', (1.1, -3.5, .5), 60, (1, .62, .28), 2.4, ziel=(1.1, -6.2, 3.6)); g = Figur('NachtNilo', 'kerze', laterne=False); g.faerben(E.nachthaut()); g.unsichtbar_fuer_schatten(); ss = sternst(150, (0, -4.4, 1.0), (5, 4, 2.2)); wo = Nachtwolke(110, 8)

    def pose(t):
        r.pose(t); f = .85 + .15 * S(t * 5); st(18 * f); l.data.energy = 78 * f; fl.data.energy = 60 * f; weg_ = t >= c + .12; n.grund['ort'] = (NP[0], NP[1], -90 if weg_ or b <= t < c else 0); lebe(n, t); greif(n, 'R', (-.1, -4.0, .55), x=.9 if t < a else .5); greif(n, 'L', (2.3, -4.1, .5), x=.9 if t < a else .5); schau(n, (.8, -3.3, .1) if t < a else ((1.5, -3.4, 2.9) if t < b else (1.0, -3.3, 0)), .9); n.mimik(bl(n, t, 'offen'), 'strich')
        u = weich(t, b + .15, b + .75); y = misch(-6.4, -1.2, u ** 1.2) if t >= b else -4.3; q = weich(y, -4.9, -3.9) if t >= b else 0; m.lauf(t, 6 if t >= b else 0); m.wurzel.location = (.2 if t >= b else -1.3, y if t >= b else -4.6, .012); m.wurzel.rotation_euler = (0, 0, pi if t >= b else .9); m.wurzel.scale = (.75 * (1 + 1.1 * q), .75 * (1 + .9 * q), .75 * (1 - .93 * q))
        k = weich(t, c + .12, c + .62); v = weich(t, c + .55, c + 1.45); g.pose(ort=(1.1, -6.2, 0 if weg_ and k < .99 else -90), drehung=pi, **P['kniet']); g.wurzel.scale = (1 + .25 * k, 1 + .25 * k, 1 - .96 * k); wo.pose(t, (1.1, -6.1, .22), 0 if not weg_ else max(.02, k), 5.6, .40, (-.05, 1, -.03), .20, .55)
        ss.hide_render = not weg_; ss.location = (0, 3.0 * v, -.9 * v); ss.scale = (1, 1, 1 - .8 * v)
    z.cam(0, (-5.8, -11.4, 1.5), (.7, -5.0, 2.5), (-5.2, -10.6, 1.2), (.7, -4.8, 2.3), linse=29, blende=1.4)
    z.cam(a, (1.5, -3.0, 3.1), (1.15, -6.3, 3.55), (1.45, -3.3, 3.15), (1.15, -6.3, 3.6), linse=33, blende=.7)
    z.cam(b, (2.5, -7.6, .8), (.1, -3.3, .35), (2.1, -6.9, .6), (.1, -3.3, .25), linse=33, blende=.8)
    z.cam(c, (-3.9, -12.0, 4.9), (.7, -4.6, .9), (-3.0, -10.4, 3.6), (.7, -3.9, .5), linse=31)
    return pose


def sternst(n, mitte, groesse, saat=6, r=.03, st=7): return K.staub(mitte, groesse, n, r=r, farbe=(.72, .86, 1), st=st, saat=saat, name='SternSt%d' % saat)


@szene(88)
def s88(z):
    a, b, c = z.s[1], z.s[2], z.s[3]
    ek = D.eisberg()
    with Ort((4000, 0, 0)): ort_ = D.treppe(150)
    n = nilo(); m = Maus(.75)
    lp = licht('POINT', (4000, 0, -20), 900, (.60, .74, 1), 1.0); V = 7.2

    def pose(t):
        i = (4 + V * t) if t < a else ((46 + V * (t - a)) if t < b else 100 + V * (t - b)); x, y, q, w = ort_(i); nx, ny, _, _ = ort_(i + 1); q = -i * .72 + .0; grund(n, ort=(4000 + x, y, q), drehung=zu((x, y), (nx, ny))); lebe(n, t, wind=.35, **n.gehen(t, 2.2, .75)); schau(n, (4000 + nx, ny, q + 2.5), .5); n.mimik(bl(n, t), 'strich'); j = i + 4; x, y, _, w = ort_(j); nx, ny, _, _ = ort_(j + 1); m.wurzel.location = (4000 + x, y, -j * .72 + .1); m.wurzel.rotation_euler = (0, 0, zu((x, y), (nx, ny))); m.lauf(t, 6); lp.location = (4000, 0, -i * .72 + 3)
    def mit(i0, t0, dw, r, h, zh):
        def b_(x, t): i = i0 + V * (t - t0); w = -i * 2 * pi / 22 + dw; return (4000 + C(w) * r, S(w) * r, -i * .72 + h), (4000 + C(-i * 2 * pi / 22) * 6.5, S(-i * 2 * pi / 22) * 6.5, -i * .72 + zh), .05
        return b_
    z.cam(0, 0, 0, linse=25, bahn=mit(4, 0, pi * .88, 7.6, 4.2, 2.2))
    z.cam(a, 0, 0, linse=23, bahn=lambda x, t: ((4000 + 1.2, .8, -46 * .72 + 17 - 6 * x), (4000 + .5, .2, -46 * .72 - 30), .25 * x))
    z.cam(b, 0, 0, linse=24, bahn=lambda x, t: ((4000 - 1, -2.4, -(100 + V * (t - b)) * .72 - 8.5), (4000 + 2.2, 1.8, -(100 + V * (t - b)) * .72 + 6), -.12))
    z.cam(c, (0, -74, 30), (0, 20, 14), (0, -330, -96), (0, 20, -108), linse=30, kurve='weich')
    return pose


@szene(90)
def s90(z):
    a = z.bei('Kino') - .25; k = kino_voll(leinwand=1.0, projektor=.55, tiere=False, strahlen=True)
    with Ort((2000, 0, 0)):
        W = K.stein('SchachtStein', (.040, .070, .095), (.060, .098, .130), (.015, .025, .04), .5); kasten('Bo', (22, 30, .4), 0, ort=(0, -8, -.2), mats=[mat('KinoBoden', (.050, .014, .020), rau=.6, samt=.3)]); [kasten('Wa', (8, .7, 16), 0, ort=(x, 0, 8), mats=[W]) for x in (-8.1, 8.1)]; kasten('Wa', (24, .7, 8), 0, ort=(0, 0, 13.0), mats=[W]); fl = []
        for s in (-1, 1): e, f = tuer((s * 2.05, 0, 0), 0, 3.8, 8.0, farbe=(.24, .015, .02)); e.scale = (-s, 1, 1); fl.append(f)
        tx = schrift('KINO', 2.0, F_PLAKAT, .12, ort=(0, -.62, 10.6), dreh=(pi / 2, 0, 0), mats=[leuchtmat('KinoSchrift', (1, .30, .12), 7)]); BI = leuchtmat('Birnen', (1, .76, .40), 11); [kugel('Bi', .16, ort=(x, -.55, q), n=12, mats=[BI]) for x in [-4.2 + .84 * i for i in range(11)] for q in (9.3, 12.0)]; [kugel('Bi', .16, ort=(x, -.55, q), n=12, mats=[BI]) for x in (-4.2, 4.2) for q in (10.2, 11.1)]; licht('AREA', (0, -2.5, 10.6), 500, (1, .36, .16), 4, ziel=(0, -7, 2)); hl, sl = leuchtregler('KinoSpalt', (1, .55, .35), 2.0); kasten('Hell', (9, .1, 9), 0, ort=(0, 4.5, 4.5), mats=[hl]); ll = licht('AREA', (0, 3.9, 4.5), 900, (1, .50, .30), 6, ziel=(0, -10, 2)); licht('AREA', (-6, -14, 9), 260, (.50, .66, 1), 4, ziel=(0, -5, 3))
    n = nilo(); m = Maus(.62); m.wurzel.parent = n.rumpf; m.wurzel.location = (1.40, -.10, 2.0); grund(n, ort=(2000, -6.0, 0), drehung=pi)

    def pose(t):
        k['pose'](t); x = weich(t, .1, a + .2); sl(2.0); ll.data.energy = 300 + 2600 * x; lebe(n, t, wind=.15 * x, **P['locker']); schau(n, (2000, 10, 6), .8); m.pose(t, 0, .6)
        for f in fl: f.rotation_euler = (0, 0, 1.35 * x)
    z.cam(0, (2000.9, -15.5, 3.1), (2000, 0, 6.0), (2000.5, -12.6, 3.3), (2000, 0, 5.9), linse=25, kurve='rein')
    z.cam(a + .12, (5.5, 33.5, 21.5), (-.5, -20, 7.5), (3.0, 29.5, 20.0), (-.5, -20, 8.0), linse=23)
    return pose


@szene(91)
def s91(z):
    a, b, c = z.s[1], z.s[2], z.s[3]; k = kino_voll(projektor=.5, strahlen=False, tiere=False, echte=False, ohne=((5, 5), (5, 7), (4, 9), (4, 6))); S1 = im_sessel(k['sitze'][5, 7]); ki = Figur('Schlaf1', 'fackel', haar=('bob', (.72, .48, .20)), haut=(1, .66, .48), saat=71); grund(ki, ort=S1, drehung=0, **P['sitzt']); k2 = Figur('Schlaf2', 'laterne', haar=('wuschel', (.05, .03, .02)), haut=(.42, .20, .11), saat=72); S2 = im_sessel(k['sitze'][5, 5]); grund(k2, ort=S2, drehung=0, **P['sitzt']); licht('AREA', (S1[0] - 1, S1[1] - 8, S1[2] + 7), 420, (1, .90, .74), 3, ziel=(S1[0], S1[1], S1[2] + 3.6)); y5 = k['sitze'][5, 7][1]; z5 = k['sitze'][5, 7][2]
    for s in ((5, 7),):
        pass
    gl = [kugel('GlanzA', .032, eltern=ki.kopf, ort=(x + .045, -.655, .80), n=10, mats=[leuchtmat('AugGlanz', (1, .96, .86), 7)]) for x in (-.235, .235)]; fd = licht('AREA', (S1[0], S1[1] - 5, S1[2] + 4.6), 0, (1, .92, .78), 1.4, ziel=(S1[0], S1[1], S1[2] + 3.7))

    def pose(t):
        for f in (ki, k2): lebe(f, t * .45, atem=2.2); f.mimik('offen', 'strich'); f.kopf.rotation_euler = (-.06 + .02 * S(t), .05, 0)
        fl = .6 + .4 * abs(S(t * 5.3)) * abs(S(t * 2.1 + 1)); fd.data.energy = 150 * fl if t >= c else 60; k['leinwand'](.75 + .35 * fl)
    z.cam(0, (19, 20.6, 12.6), (3, -4, 5.4), (9, 19.6, 12.0), (-3, -4, 5.4), linse=30, blende=2.4)
    z.cam(a, (-13.5, y5 - 9.4, z5 + 4.0), (-7.0, y5 + 1, z5 + 4.3), (-3.5, y5 - 8.8, z5 + 4.0), (1.5, y5 + 1, z5 + 4.3), linse=32, blende=1.6)
    z.cam(b, (S1[0] - 2.9, S1[1] - 5.6, S1[2] + 4.3), (S1[0] - .5, S1[1], S1[2] + 3.25), (S1[0] - 2.3, S1[1] - 5.0, S1[2] + 4.2), (S1[0] - .4, S1[1], S1[2] + 3.3), linse=36, blende=.8)
    z.cam(c, (S1[0] + .55, S1[1] - 3.3, S1[2] + 3.9), (S1[0], S1[1], S1[2] + 3.70), (S1[0] + .25, S1[1] - 2.25, S1[2] + 3.85), (S1[0], S1[1], S1[2] + 3.74), linse=42, blende=.45)
    return pose


@szene(92)
def s92(z):
    a = z.bei('und in') - .05; k = kino_voll(leinwand=1.15, projektor=.45, licht_=.8); licht('AREA', (0, 16, 20), 1500, (.55, .55, 1), 10, ziel=(0, 0, 3))

    def pose(t): k['pose'](t + 3)
    z.cam(0, (-13.5, -19.5, 3.0), (2.5, 3, 6.3), (-11.0, -19.5, 3.6), (3.0, 3, 6.4), linse=25)
    z.cam(a, (18.5, 20.5, 14.5), (-3, -30, 10.8), (12.0, 13.5, 12.6), (-3, -32, 11.5), linse=27)
    return pose


@szene(93)
def s93(z):
    a = z.s[1]; bi = O.speisesaal(True, lebendig='alle'); hi = bi[4][1]; licht('AREA', (-4.6, 15.5, 8.4), 150, (.70, .82, 1), 1.5, ziel=(-9.7, 13.4, 4.9)); licht('AREA', (-1, 30, 11.5), 700, (.50, .68, 1), 6, ziel=(-9.5, 26, 5)); h0 = hi.wurzel.location.copy(); rnd = random.Random(3); ph = [(.0 if i == 4 else a + .25 + abs(o[1] - 6) * .020 + rnd.uniform(0, .10)) for i, (e, f, o) in enumerate(bi)]; at = flaeche('Hauch', [(.16 * C(i * pi / 9) * 1.3, .16 * S(i * pi / 9)) for i in range(18)], 0, ort=(-9.60, 14.45, 5.18), dreh=(0, 0, pi / 2), mats=[leuchtmat('HauchM', (.75, .85, 1), .5, .35)])

    def pose(t):
        d = .5 + .5 * S(t * 6.5); hi.wurzel.location = h0 + Vector((.08 + .06 * d, 0, .02 * S(t * 9))); hi.wurzel.rotation_euler = (0, -.06 - .05 * d, 0); at.scale = (.6 + .8 * d,) * 3
        for i, (e, f, o) in enumerate(bi): w = weich(t, ph[i], ph[i] + .10) if i != 4 else 1; f.blinzel(1 - w); f.auge.children[0].hide_render = w < .05; [setattr(c_, 'hide_render', w < .05) for c_ in f.auge.children]
    z.cam(0, (-5.6, 15.2, 5.2), (-9.7, 13.9, 4.95), (-6.5, 14.9, 5.2), (-9.7, 14.0, 5.0), linse=38, blende=.8)
    z.cam(a, (4.5, -3.6, 5.6), (-9.0, 16.5, 6.0), (-.5, 1.2, 5.9), (-9.3, 18, 6.3), linse=24)
    return pose


def reihenschild(nr, ort):
    e = leer('RSch', ort=ort); kasten('RSt', (1.5, .10, 1.0), .10, eltern=e, mats=[messing()]); schrift(str(nr), .78, F_SERIF, .01, eltern=e, ort=(0, -.07, 0), dreh=(pi / 2, 0, 0), mats=[tusche()]); return e


@szene(94)
def s94(z):
    a, b = z.s[1], z.s[2]; k = kino_voll(leinwand=1.1, projektor=.45, licht_=.9, tiere=False, strahlen=True, ohne=((3, 12), (4, 9), (5, 10), (5, 13), (6, 12))); pf, kf = k['fig']['pia'], k['fig']['konrad']; pp, pk = im_sessel(k['sitze'][PLATZ_PIA]), im_sessel(k['sitze'][PLATZ_KON]); pe = k['sitze'][6, 14]; n = nilo(); m = Maus(.62); reihenschild(3, (pp[0] + 2.2, pp[1] - 1.9, pp[2] + 1.35)); reihenschild(4, (pk[0] - 2.2, pk[1] - 1.9, pk[2] + 1.35)); reihenschild(6, (pe[0] - 2.2, pe[1] - 1.9, pe[2] + 2.6)); NP = (pe[0] - 3.0, pe[1] - 2.4, pe[2]); grund(n, ort=NP, drehung=zu(NP[:2], (pe[0], pe[1]))); licht3((pe[0] - 1.5, pe[1] - 1, pe[2] + 3.5), .5, 0, abstand=8)
    for q in (pp, pk): licht('AREA', (q[0] - 1.5, q[1] - 7, q[2] + 6), 300, (1, .90, .74), 2.4, ziel=(q[0], q[1], q[2] + 3.5))

    def pose(t):
        k['pose'](t); [f.mimik('offen', 'strich') for f in (pf, kf)]; lebe(n, t, **P['locker']); greif(n, 'L', (pe[0] - 1.3, pe[1] - .9, pe[2] + 2.95), x=weich(t, b + .5, b + 1.1)); schau(n, (pe[0], pe[1], pe[2] + 2.2), .9); n.mimik(bl(n, t, 'offen'), 'traurig'); x, y, q = (pp[0] + 1.0, pp[1] - 1.0, pp[2] + .98); m.wurzel.location = (x, y, q + .15); m.wurzel.rotation_euler = (0, 0, pi * .78); m.pose(t, 0, 1, kopf=(-.4, 0, 0))
    z.cam(0, (pp[0] + 2.3, pp[1] - 6.4, pp[2] + 4.0), (pp[0] + .75, pp[1], pp[2] + 2.9), (pp[0] + 1.9, pp[1] - 5.5, pp[2] + 3.9), (pp[0] + .7, pp[1], pp[2] + 2.95), linse=34, blende=.9)
    z.cam(a, (pk[0] - 2.3, pk[1] - 6.4, pk[2] + 4.0), (pk[0] - .75, pk[1], pk[2] + 2.9), (pk[0] - 1.9, pk[1] - 5.5, pk[2] + 3.9), (pk[0] - .7, pk[1], pk[2] + 2.95), linse=34, blende=.9)
    z.cam(b, (pe[0] - 6.6, pe[1] - 8.6, pe[2] + 5.0), (pe[0] - 1.5, pe[1] - .8, pe[2] + 3.1), (pe[0] - 5.8, pe[1] - 7.8, pe[2] + 4.8), (pe[0] - 1.4, pe[1] - .8, pe[2] + 3.1), linse=30, blende=1.4)
    return pose


def oben_am_projektor(k, x=-3.4):
    """Steg vor dem Projektor und Frau Sonntag darauf im Gegenlicht."""
    H = K.holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75); kasten('Steg', (22, 7, .5), .08, ort=(0, 31.2, 9.7), mats=[H]); [kasten('StegB', (.6, .6, 9.6), .05, ort=(q, 28.4, 4.8), mats=[eisen()]) for q in (-9, 0, 9)]
    rohr('StegG', [(-11, 28, 12.9), (11, 28, 12.9)], .12, mats=[messing()]); [walze('StegS', .07, 3, n=10, ort=(q, 28, 11.4), mats=[messing()]) for q in range(-10, 11, 2)]
    s = sonntag(); so = Vector((x, 30.4, 9.95)); grund(s, ort=so, drehung=0); return s, so


@szene(95)
def s95(z):
    a = z.bei('Schau') - .1; k = kino_voll(leinwand=.9, projektor=1.1, licht_=.9, tiere=False); s, so = oben_am_projektor(k, 0.0); pe = k['sitze'][6, 14]; n = nilo(); NP = (-.5, pe[1] - 2.5, pe[2] - 1.15); grund(n, ort=NP, drehung=.2); licht3((NP[0], NP[1], NP[2] + 4), .45, .2, abstand=7); hl = licht('AREA', (NP[0], NP[1] + 12, NP[2] + 12), 1600, (1, .84, .58), 4, ziel=(NP[0], NP[1], NP[2] + 4)); k['projektor'].setze(1.15)

    def pose(t):
        x = weich(t, z.bei('sagte') - .2, z.bei('sagte') + .45); k['pose'](t); grund(n, ort=NP, drehung=.2 + (pi - .2) * x); lebe(n, t, wind=.25 * x, **P['locker']); schau(n, (pe[0], pe[1], pe[2]) if x < .05 else (0, 31, 15), .8); n.mimik('schock' if .05 < x < .9 else bl(n, t, 'offen'), 'strich'); lebe(s, t, **P['locker']); schau(s, (NP[0], NP[1], NP[2] + 4), .8); s.mimik('froh', 'laecheln')
    z.cam(0, (NP[0] + 1.3, NP[1] - 5.6, NP[2] + 4.4), (NP[0], NP[1], NP[2] + 4.4), (NP[0] + 1.1, NP[1] - 4.8, NP[2] + 4.3), (NP[0], NP[1], NP[2] + 4.5), linse=36, blende=.7)
    z.cam(a, (NP[0] + 3.0, NP[1] - 6.0, NP[2] + 5.2), (-.1, 31, 13.0), (NP[0] + 2.2, NP[1] - 3.6, NP[2] + 5.6), (-.1, 31, 14.2), linse=29)
    return pose
