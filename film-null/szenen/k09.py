"""Szene 9: Der zwölfte Thron."""
from szenen.werkzeug import *
LE, MI, FI, KA = Vector((-1.2, -3.6, .04)), Vector((3.6, -3.0, .04)), Vector((-5.4, -2.4, .04)), Vector((11.2, 1.6, .04))      # Plätze vor dem Portal
FREI = ((7.2, -1.2, 3.4), (8.6, -5.6, 3.8), (11, 1.6, 4.5), (12.5, -1.5, 4.5), (11, -6, 3.5))      # hier steht niemand aus der Klasse: Mira, Kael und die Kameras davor


def platz(menge=True, nah=False, portal=True, frei=FREI):
    """Portalplatz bei Tag mit der Klasse. nah = die Klasse drängt sich um Leon."""
    p = W.portalplatz('tag', portal=portal)
    if menge:
        rnd = random.Random(3); P_ = []
        if nah:
            for r, n in ((5.6, 9), (8.2, 13), (10.8, 16)):
                for i in range(n): a = -pi * 1.02 + pi * 1.04 * (i + .5) / n + (.0 if r < 7 else .08); P_.append((LE.x + C(a) * r, LE.y - .5 + S(a) * r, .04, math.atan2(-C(a), S(a))))
            P_ = [q for q in P_ if all(math.hypot(q[0] - x, q[1] - y) > w for x, y, w in frei)]
        else: P_ = [(-15 + 2.9 * i + .9 * (j % 2), -14.5 - 2.7 * j, .04, pi) for i in range(11) for j in range(4)]
        p['klasse'] = Publikum(P_, ('jubelt', 'faust', 'klatscht', 'jubelt') if nah else ('staunt', 'mund_zu', 'steht', 'staunt'), 10, 5 if nah else 3, 1.)
    return p


def vier(z):
    l, m, f, k = leon(), mira(), finn(), kael(); grund(l, ort=LE, drehung=.12, **P['boden']); grund(m, ort=MI, drehung=-.25, **P['locker']); grund(f, ort=FI, drehung=.35, **P['boden']); grund(k, ort=KA, drehung=-.75, **P['taschen']); return l, m, f, k


def trage(ort, d):
    e = leer('Trage', ort=ort); e.rotation_euler = (0, 0, d); kasten('TrB', (2.0, 6.0, .18), .06, eltern=e, ort=(0, 0, 2.0), mats=[mat('TrStoff', (.80, .22, .03), rau=.9)]); [rohr('TrS', [(x, -4.0, 2.0), (x, 4.0, 2.0)], .09, eltern=e, mats=[mat('TrMet', (.6, .6, .62), rau=.3, metall=1)]) for x in (-1.0, 1.0)]; return e


@szene(901)
def s901(z):
    p = platz(); l, m, f, k = vier(z); R = [retter(0), retter(1)]; tg = trage((0, 0, 0), 0); a = z.d * .50; licht3(LE + Vector((1, 0, 3)), .45, 0, abstand=11); wi = E.druckring((0, 4, .9), .1, 16, .9, (.75, .9, 1), 1.6)
    z.nachher = lambda t: dict(blitz=1 - raus(t, .02, .95))

    def pose(t):
        p['portal'].pose(t, 1 - weich(t, .5, z.d * .82)); p['klasse'].pose(t, .05); wi(t); x = raus(t, .3, 1.2)
        lebe(l, t, wind=1 - x); schau(l, LE + Vector((0, -6, 1.5)), .8, neigen=.10); l.mimik('zu' if t < .9 else 'muede', 'strich'); lebe(m, t, wind=1.1 * (1 - x), rumpf=(.20 * (1 - x), 0, 0)); m.mimik('zu' if t < .7 else 'weit', 'klein'); lebe(f, t, wind=1 - x); f.mimik('kneif' if t < 1.0 else 'angst', 'welle'); lebe(k, t, wind=.9 * (1 - x)); k.mimik(bl(k, t, 'genervt'), 'strich'); schau(k, (0, 10, 6), .6 * (1 - weich(t, 1.2, 1.8)))
        y = -25 + 8 * t
        for i, r in enumerate(R): grund(r, ort=(-11.5 + 3.6 * t, y + (3.9 if i else -3.9), .04), drehung=pi - .42); lebe(r, t, **{**r.gehen(t + .3 * i), 'armR': (-.15, .2, .2), 'armL': (-.15, -.2, -.2), 'ellR': .5, 'ellL': .5}); r.mimik('weit', 'strich')
        tg.location = (-11.5 + 3.6 * t, y, .2); tg.rotation_euler = (0, 0, -.42)
    z.cam(0, (4.5, -13.0, 3.0), (-.3, 2, 5.2), (3.4, -11.4, 3.2), (-.3, 1, 4.4), linse=23)
    z.cam(a, (-14, -6.5, 1.5), (-3.0, -5, 3.2), (-12.6, -5.2, 1.7), (-1.2, -4, 2.9), linse=27); return pose


@szene(902)
def s902(z):
    p = platz(portal=False); l, m, f, k = vier(z); le = lehrer(klemmbrett=False); b = z.s[1] - .05; T = LE + Vector((1.9, -5.0, 0)); licht3(T + Vector((0, 0, 4.4)), .55, pi - .35, abstand=8); licht3(LE + Vector((0, 0, 3)), .35, 0, abstand=9)

    def pose(t):
        p['klasse'].pose(t, .04); lebe(l, t); schau(l, kopfort(le), .8); l.mimik('muede', 'strich'); lebe(m, t); schau(m, kopfort(le), .5); m.mimik(bl(m, t), 'strich'); lebe(f, t); f.mimik('angst', 'welle'); lebe(k, t); k.mimik('genervt', 'strich')
        q = raus(t, 0, .75); o = T + Vector((2.2, -8.5, 0)) * (1 - q); grund(le, ort=o, drehung=pi + .30 - .1 * q); lebe(le, t, wind=.8 * (1 - q), **(le.gehen(t) if t < .55 else dict(rumpf=(.20 + .05 * S(t * 6), 0, .05 * S(t * 3)), armR=(-.9 - .25 * z.laut(t), .35, .1), armL=(-.9 - .30 * z.laut(t), -.35, -.1), ellR=1.0, ellL=1.0))); le.hand_offen('R', True); le.hand_offen('L', True); schau(le, kopfort(l), .8); le.mimik('schock' if t > b else 'weit', z.mund(t, 'klein', laut_=True))
    z.cam(0, LE + Vector((-2.6, 4.6, 4.3)), LE + Vector((1.3, -4.4, 3.5)), LE + Vector((-2.0, 3.9, 4.4)), LE + Vector((1.5, -4.6, 3.7)), linse=29)
    z.cam(b, T + Vector((-1.5, 5.0, 4.4)), T + Vector((0, .2, 4.55)), T + Vector((-1.1, 4.1, 4.4)), T + Vector((0, .2, 4.6)), linse=40, blende=1.0); return pose


@szene(903)
def s903(z):
    p = platz(portal=False); l, m, f, k = vier(z); a, b = z.bei('Boss') - .15, z.bei('ultimativen') - .1; le = lehrer(klemmbrett=False); grund(le, ort=LE + Vector((6.0, -4.2, 0)), drehung=pi + 1.0, **P['staunt'] if 'staunt' in P else P['laden']); licht3(LE + Vector((0, 0, 4)), .5, .1, abstand=8); HE = LE + Vector((0, 0, 0))

    def pose(t):
        p['klasse'].pose(t, .03); x = weich(t, a - .1, a + .55); y = raus(t, b, b + .4); g = {k_: misch(P['boden'].get(k_, v), v, x) for k_, v in dict(huefte=(0, 0, 0), beinR=0., beinL=0., knieR=0., knieL=0., armR=(.05, .16, .45), armL=(-.05, -.16, -.45), ellR=.35, ellL=.3).items()}
        if y > 0: g = {k_: misch(g[k_], v, y) for k_, v in dict(huefte=(0, 0, 0), beinR=0., beinL=0., knieR=0., knieL=0., armR=(.35, .55, .9), armL=(.35, -.55, -.9), ellR=1.5, ellL=1.5).items()}; g['rumpf'] = (-.10 * y, 0, 0)
        grund(l, ort=HE, drehung=.12); lebe(l, t, wind=.35 * y, **g); schau(l, HE + Vector((.3, -6, 2.0 + 3 * x)), .7, neigen=.14 * (1 - x))
        if t < a: greif(l, 'R', kopfort(l) + Vector((-.75, -.1, .55)), x=.9 * (1 - weich(t, a - .5, a - .1)))
        l.mimik('muede' if t < a - .4 else ('braue' if t < b else bl(l, t, 'offen')), z.mund(t, 'strich' if t < b else 'smirk')); lebe(le, t); le.mimik('weit', 'o'); lebe(m, t); m.mimik('angst', 'strich'); lebe(f, t); f.mimik('weit', 'klein'); schau(f, kopfort(l), .8); lebe(k, t); k.mimik('genervt', 'strich')
    z.cam(0, HE + Vector((2.6, -5.6, 2.6)), HE + Vector((0, 0, 3.1)), HE + Vector((2.1, -4.8, 2.7)), HE + Vector((0, 0, 3.2)), linse=36, blende=1.2)
    z.cam(a, HE + Vector((-2.4, -5.8, 3.4)), HE + Vector((0, 0, 3.9)), HE + Vector((-1.8, -4.8, 4.3)), HE + Vector((0, 0, 4.6)), linse=38, blende=1.2)
    z.cam(b, HE + Vector((1.4, -6.6, 1.1)), HE + Vector((0, 0, 4.4)), HE + Vector((.8, -5.8, 1.2)), HE + Vector((0, 0, 4.7)), linse=27); return pose


@szene(904)
def s904(z):
    SO_ = LE + Vector((7.0, -12.5, 0)); p = platz(nah=True, portal=False, frei=((SO_.x, SO_.y, 5), (7.2, -1.2, 3.2), (11, 1.6, 4))); l, m, f, k = vier(z); F = [freund(0), freund(1)]; s = schueler('Rufer', 2); grund(s, ort=SO_, drehung=.35); a = z.bei('besiegt') - .1; licht3(SO_ + Vector((0, 0, 4)), .5, .35, abstand=8); licht3(LE + Vector((0, 0, 7)), .6, 0, abstand=10); rnd = random.Random(8); KO = [(kugel('Konf', .12, n=6, mats=[mat('Konf%d' % (i % 4), [(1, .5, .05), (.1, .4, 1), (.9, .1, .2), (.2, .8, .3)][i % 4], rau=.6)]), rnd.uniform(-9, 9), rnd.uniform(-9, 4), rnd.uniform(0, 1), rnd.uniform(0, 6)) for i in range(70)]

    def pose(t):
        p['klasse'].pose(t, .55); h = raus(t, a - .25, a + .35); q = .30 * abs(S(t * 5.2))
        grund(s, ort=SO_ + Vector((0, 0, .5 * abs(S(t * 7)))), drehung=.35 + pi * 0); lebe(s, t, armR=(-2.5 - .2 * S(t * 9), .1, .2), ellR=.6, armL=(-.9, -.3, .1), ellL=1.3); s.mimik('froh' if t > .5 else 'sterne' if False else 'weit', z.mund(t, 'grins', laut_=True))
        for i, r in enumerate(F): grund(r, ort=LE + Vector(((-1.5, 1.5)[i], .2, 0)), drehung=(.25, -.25)[i]); lebe(r, t, armR=(-2.95, .1, .05), armL=(-2.95, -.1, -.05), ellR=.15, ellL=.15, huefte=(0, 0, -.15 * abs(S(t * 5.2)))); r.mimik('froh', 'schrei')
        grund(l, ort=LE + Vector((0, .1, 5.0 * h + q * h)), drehung=.0); lebe(l, t, wind=.3, **{**P['sitzt'], 'huefte': (0, 0, -.6), 'armR': (-2.8, .3, .1), 'armL': (-2.7, -.3, -.1), 'ellR': .25, 'ellL': .25}); l.mimik('froh', 'grins')
        for o, x, y, ph, w in KO: u = (ph + t * .30) % 1; o.location = (LE.x + x + .5 * S(w + t * 3), LE.y + y, 13 - 12.5 * u); o.scale = (1, .25, 1); o.rotation_euler = (w + t * 5, t * 4, 0); o.hide_render = t < a - .3
        lebe(m, t); m.mimik('offen', 'strich'); lebe(f, t); f.mimik('weit', 'klein'); lebe(k, t); k.mimik('genervt', 'strich')
    z.cam(0, rel(SO_, .35, .9, -5.2, 4.2), rel(SO_, .35, -.3, 0, 4.7), rel(SO_, .35, .7, -4.5, 4.2), rel(SO_, .35, -.3, 0, 4.8), linse=33, blende=1.6)
    z.cam(a, LE + Vector((7.5, -17.5, 8.5)), LE + Vector((0, 0, 6.0)), LE + Vector((4.5, -15.0, 9.5)), LE + Vector((0, 0, 7.4)), linse=27); return pose


@szene(905)
def s905(z):
    p = platz(nah=True, portal=False); l, m, f, k = vier(z); a = z.d * .5; grund(f, ort=FI + Vector((-3.6, 2.2, 0)), drehung=.5, **P['boden']); licht3(f.grund['ort'] + Vector((0, 0, 2.6)), .5, .5, abstand=7); M_ = MI + Vector((3.6, 1.8, 0)); grund(m, ort=M_, drehung=.15); licht3(M_ + Vector((0, 0, 4)), .5, .15, abstand=8); grund(l, ort=LE + Vector((0, 0, 5)), drehung=0, **P['sitzt'])

    def pose(t):
        p['klasse'].pose(t, .5); lebe(f, t, rumpf=(.05, 0, .05)); greif(f, 'R', kopfort(f) + Vector((-.45, .25, .62)) + Vector((.08 * S(t * 9), 0, 0))); schau(f, FI + Vector((6 * S(t * 1.6), -6, 3)), .7, neigen=.15); f.mimik(bl(f, t, 'weit'), 'welle'); O_ = M_ + Vector((0, 0, 0)); lebe(m, t, wind=.15); v = .05 * S(t * 2.2)
        for s_, x in (('R', -.42), ('L', .42)): greif(m, s_, rel(M_, .15, x, -1.25, 3.05 + v)); m.hand_offen(s_, True)
        schau(m, rel(M_, .15, 0, -1.3, 2.6), .9); m.mimik(bl(m, t, 'angst'), 'klein'); lebe(l, t, **{**P['jubel'], **{k_: P['sitzt'][k_] for k_ in ('beinR', 'beinL', 'knieR', 'knieL')}}); l.mimik('froh', 'grins'); lebe(k, t); k.mimik('genervt', 'strich')
    FO = FI + Vector((-3.6, 2.2, 0)); z.cam(0, rel(FO, .5, .9, -4.4, 2.7), rel(FO, .5, 0, 0, 2.6), rel(FO, .5, .6, -3.8, 2.7), rel(FO, .5, 0, 0, 2.65), linse=36, blende=1.2)
    z.cam(a, rel(M_, .15, 1.7, -4.9, 4.9), rel(M_, .15, 0, -.3, 3.9), rel(M_, .15, 1.2, -4.2, 5.0), rel(M_, .15, 0, -.4, 3.9), linse=36, blende=1.2); return pose


@szene(906)
def s906(z):
    p = platz(nah=True, portal=False); l, m, f, k = vier(z); d = -.95; grund(k, ort=KA, drehung=d, **P['taschen']); a = z.bei('ihre') - .1; licht3(KA + Vector((0, 0, 4.4)), .55, d, abstand=8, kalt=(.5, .7, 1)); grund(l, ort=LE + Vector((0, 0, 5)), drehung=0, **P['sitzt']); grund(m, ort=MI + Vector((3.6, 1.8, 0)), drehung=.15, **P['locker'])

    def pose(t):
        p['klasse'].pose(t, .5); lebe(k, t, wind=.22); schau(k, LE + Vector((0, 0, 7)), .75); k.mimik(bl(k, t, 'genervt' if t < a else 'ernst'), z.mund(t, ruhig=True)); lebe(l, t, **{**P['jubel'], **{k_: P['sitzt'][k_] for k_ in ('beinR', 'beinL', 'knieR', 'knieL')}}); l.mimik('froh', 'grins'); lebe(m, t); m.mimik('angst', 'strich'); lebe(f, t); f.mimik('weit', 'klein')
    z.cam(0, KA + Vector((4.6, 3.4, 4.9)), KA + Vector((-12.4, -5.0, 6.0)), KA + Vector((4.0, 3.0, 4.9)), KA + Vector((-12.4, -5.0, 6.0)), linse=27, blende=2.4, fokus=KA + Vector((0, 0, 4.7)))
    z.cam(a, rel(KA, d, -1.4, -5.0, 4.5), rel(KA, d, 0, 0, 4.6), rel(KA, d, -1.0, -4.0, 4.6), rel(KA, d, 0, 0, 4.66), linse=42, blende=1.0); return pose


def erinnerung(v):
    """Das Bild aus 616 als Erinnerung: schwarzer Raum, Klinge, zwei Finger, Kael."""
    V = Vector(v); kasten('ErB', (90, 90, 60), 0, ort=V, mats=[leuchtmat('ErSchwarz', (.030, .010, .070), 1)]); k = kael(True, 'KaelE'); grund(k, ort=V, drehung=pi + .25, **P['locker']); m = Malzar(); grund(m, ort=V + Vector((2, 17.5, 0)), drehung=.1, huefte=(0, 0, -.15), rumpf=(.36, 0, -.15)); ks = Koenigsschwert(); Fi = V + Vector((-1.95, .95, 5.75)); licht('AREA', V + Vector((-9, -5, 11)), 4200, (.80, .60, 1), 3, ziel=V + Vector((0, 0, 5))); licht('AREA', V + Vector((-9, 10, 20)), 15000, (.62, .30, 1), 5, ziel=V + Vector((1, 14, 10))); licht('AREA', V + Vector((8, 6, 8)), 3600, (.55, .35, 1), 3, ziel=V + Vector((0, 0, 5))); F = E.Teilchen(Fi, 40, 0, 12, groesse=.08, st=2.4)

    def pose(t, u):
        lebe(m, t, armR=(-2.1, .1, .25), ellR=.25, armL=(-.5, -.5, -.5), ellL=.9, wind=.3); greif(m, 'R', V + Vector((-.6, 12.4, 12.4))); schwert_zu(ks, m, Fi); m.mimik(1.5, .5); lebe(k, t, wind=.6); k.hand('L', 'zwei'); greif(k, 'L', Fi + Vector((.02, -.06, -.52))); schau(k, V + Vector((-6, -3, 4.6)), .8); k.mimik('genervt', 'strich'); F.pose(max(0, u))
    return V, pose


@szene(907)
def s907(z):
    V, er = erinnerung((400, 0, 0)); p = platz(nah=True, portal=False); W.himmel('tag'); M_ = MI + Vector((3.6, 1.8, 0)); m = mira(); d = .15; grund(m, ort=M_, drehung=d); l = leon(); grund(l, ort=LE + Vector((0, 0, 5)), drehung=0, **P['sitzt']); a, b, c = z.d * .24, z.d * .52, z.d * .76; licht3(M_ + Vector((0, 0, 4)), .5, d, abstand=8); sp = splitter_krone(None, (0, 0, 0), .95); gl = licht('POINT', (0, 0, 0), 0, (.70, .25, 1), .1); tasche = rel(M_, d, .62, -.62, 2.42)
    z.nachher = lambda t: dict(saettigung=.35, toenung=((.80, .60, 1.0), .45), blitz=max(0, 1 - (t - b) * 7) * .9 + weich(t, c - .09, c) * .9, kontrast=1.2) if b <= t < c else dict(blitz=max(0., 1 - (t - c) * 6) * .9) if t >= c else dict(toenung=((.85, .60, 1.), .35 * weich(t, b - .4, b)), blitz=.5 * weich(t, b - .07, b))

    def pose(t):
        p['klasse'].pose(t, .5); er(t, t - b + .1); lebe(m, t, wind=.15 + .5 * (t > b)); x = weich(t, a * .55, a + .25); pu = misch(tuple(tasche + Vector((0, 0, -.1 * S(t * 9) * (1 - x)))), tuple(rel(M_, d, .30, -1.35, 3.45)), x); greif(m, 'L', pu); m.hand_offen('L', t > a * .8); H_ = handort(m, 'L')
        sp.location = H_ + Vector((-.05, -.42, .22)); sp.rotation_euler = (1.2, t * .6, .5); sp.scale = (.95 * (t > a * .7) + .001,) * 3; gl.location = H_ + Vector((0, -.3, .7)); gl.data.energy = 26 * weich(t, a + .2, b)
        schau(m, H_, .9 if t < c else .9 * (1 - weich(t, c + .1, c + .6))); m.mimik('offen' if t < a + .3 else 'weit' if t < b else 'schock', 'strich' if t < a + .3 else 'klein'); lebe(l, t, **{**P['jubel'], **{k_: P['sitzt'][k_] for k_ in ('beinR', 'beinL', 'knieR', 'knieL')}}); l.mimik('froh', 'grins')
    z.cam(0, rel(M_, d, 2.3, -4.6, 3.6), rel(M_, d, .3, -.3, 2.9), rel(M_, d, 1.9, -3.9, 3.6), rel(M_, d, .3, -.4, 3.0), linse=38, blende=1.4)
    z.cam(a, rel(M_, d, 1.35, -4.1, 5.0), rel(M_, d, .30, -1.3, 3.60), rel(M_, d, 1.1, -3.5, 4.7), rel(M_, d, .30, -1.3, 3.62), linse=44, blende=.9)
    z.cam(b, V + Vector((-10.5, -6, 3.6)), V + Vector((.4, 3.4, 6.5)), V + Vector((-8.8, -4.9, 4.0)), V + Vector((0, 2.4, 6.2)), linse=23)
    z.cam(c, rel(M_, d, .7, -4.2, 4.6), rel(M_, d, 0, 0, 4.4), rel(M_, d, .5, -3.3, 4.55), rel(M_, d, 0, 0, 4.45), linse=42, blende=.9); return pose


@szene(908)
def s908(z):
    p = platz(nah=True, portal=False); M_ = MI + Vector((3.6, 1.8, 0)); KO = Vector((21, 1.0, .04)); m = mira(); d1 = zu(M_, KO); k = kael(); l = leon(); grund(l, ort=LE + Vector((0, 0, 5)), drehung=0, **P['sitzt']); a = z.sprich + .12; licht3(M_ + Vector((0, 0, 4.4)), .55, d1, abstand=8); dk = zu(KO, M_) ; grund(k, ort=KO, drehung=dk, **P['taschen']); licht3(KO + Vector((0, 0, 4.4)), .5, dk, abstand=8); sp = splitter_krone(None, (0, 0, 0), .8)

    def pose(t):
        p['klasse'].pose(t, .5); x = weich(t, 0, .9); grund(m, ort=M_, drehung=misch(.15, d1, x)); lebe(m, t, wind=.35); greif(m, 'L', rel(M_, m.grund['drehung'], .35, -1.0, 2.9)); sp.location = handort(m, 'L') + Vector((0, 0, .3)); schau(m, kopfort(k), .9 * x); m.mimik(bl(m, t, 'ernst'), z.mund(t, ruhig=True))
        lebe(k, t, wind=.25); y = weich(t, a + .35, a + .8); schau(k, kopfort(m), .8 * (1 - y)); k.kopf.rotation_euler.z += .75 * y; k.mimik('ernst' if t < a + .35 else 'genervt', 'strich'); lebe(l, t, **{**P['jubel'], **{k_: P['sitzt'][k_] for k_ in ('beinR', 'beinL', 'knieR', 'knieL')}}); l.mimik('froh', 'grins')
    z.cam(0, rel(M_, d1, -1.9, -5.2, 4.3), rel(M_, d1, 0, 0, 4.1), rel(M_, d1, -1.1, -3.9, 4.5), rel(M_, d1, 0, 0, 4.42), linse=40, blende=1.0)
    z.cam(a, rel(M_, d1, -1.4, 3.2, 5.0), KO + Vector((0, 0, 4.2)), rel(M_, d1, -1.3, 1.6, 4.9), KO + Vector((0, 0, 4.4)), linse=42, blende=1.6, fokus=KO + Vector((0, 0, 4.6))); return pose


# ------------------------------------------------------------ Götter
def raum():
    h = W.himmelsraum(); W.DUNST; h['alle'] = []
    def pose(t, offen=None, kopf=None):
        """offen = {nr: 0..1} Augen, kopf = {nr: (x, y, z)}"""
        for i, (g, o, d) in enumerate(h['goetter']):
            g.augen((offen or {}).get(i, 1.)); lebe(g, t, atem=.5, unruhe=.15, kopf=(kopf or {}).get(i, (.05, 0, .05 * S(t * .4 + i))))
        h['staub'].location = (S(t * .3), C(t * .25), .6 * S(t * .4)); h['riss'].pose(0); h['inschrift_hell'](0.)
    h['pose'] = pose; return h


def gk(h, i, x, y, z_): _, o, d = h['goetter'][i]; return rel(o, d, x, y, z_)      # Punkt vor einem Gott (y negativ = zur Mitte), z ab Sitzhöhe


@szene(909)
def s909(z):
    h = raum(); a = z.d * .42; z.nachher = lambda t: dict(blitz=max(0, 1 - t * 1.6) * .85 + .55 * weich(t, a - .25, a) * (1 - raus(t, a, a + .5)))
    def pose(t): h['pose'](t, {i: 0. for i in range(11)})
    z.cam(0, (60, -300, 4), (0, 0, 4), (22, -170, 16), (0, 0, 16), linse=30, kurve='rein')
    z.cam(a, (0, -92, 92), (0, 6, 0), (0, -44, 48), (0, 20, 6), linse=24, kurve='raus'); return pose


@szene(910)
def s910(z):
    h = raum(); a = z.bei('erwacht') - .55; licht('AREA', gk(h, 0, 14, -26, 30), 16000, (1, .80, .50), 12, ziel=gk(h, 0, 0, 0, 16))
    def pose(t): x = weich(t, a, a + .45); h['pose'](t, {**{i: 0. for i in range(11)}, 0: x}, {0: (.34 * (1 - x), 0, .0)})
    z.cam(0, (-3, -16, 5), (14, 46, 17), (-1, -8, 6), (14, 46, 18), linse=27)
    z.cam(a - .25, gk(h, 0, 4.5, -19, 15.5), gk(h, 0, 0, 0, 16.6), gk(h, 0, 3, -15, 16), gk(h, 0, 0, 0, 17.0), linse=42); return pose


@szene(911)
def s911(z):
    h = raum(); a = z.bei('töten') - .2; licht('AREA', gk(h, 1, -14, -24, 30), 15000, (.62, .80, 1), 12, ziel=gk(h, 1, 0, 0, 16))
    def pose(t): x = weich(t, .05, .6); h['pose'](t, {**{i: 0. for i in range(2, 11)}, 0: 1, 1: x}, {1: (.05, 0, .55 * weich(t, .2, .9))})
    z.cam(0, gk(h, 1, -6, -24, 12.5), gk(h, 1, 0, 0, 15.5), gk(h, 1, -5, -21, 13), gk(h, 1, 0, 0, 16), linse=34)
    z.cam(a, gk(h, 1, 1.5, -14, 15.8), gk(h, 1, 0, 0, 16.9), gk(h, 1, 1.0, -12, 16), gk(h, 1, 0, 0, 17.0), linse=44); return pose


@szene(912)
def s912(z):
    h = raum(); a, b = z.s[1] - .05, z.bei('wer') - .15; licht('AREA', gk(h, 0, 14, -26, 30), 16000, (1, .80, .50), 12, ziel=gk(h, 0, 0, 0, 16))
    def pose(t): x = .55 if t < a else 1.; q = z.laut(t); h['pose'](t, {0: x, **{i: weich(t, a + .25 * (i % 5), a + .4 + .25 * (i % 5)) for i in range(2, 11)}}, {0: (-.05 * q, 0, -.22 * weich(t, a, a + .9)), **{i: (.05, 0, .25 * S(i)) for i in range(1, 11)}})
    z.cam(0, gk(h, 0, -2.5, -13, 16.5), gk(h, 0, 0, 0, 17), gk(h, 0, -2.2, -12, 16.5), gk(h, 0, 0, 0, 17), linse=44)
    z.cam(a, 0, 0, linse=24, bahn=bogen((0, 6, 0), 46, -.55, .15, 15, 19, ziel=(0, 20, 10)))
    z.cam(b, gk(h, 0, 5.5, -17, 13.5), gk(h, 0, 0, 0, 16.4), gk(h, 0, 4.0, -14, 14.5), gk(h, 0, 0, 0, 16.8), linse=40); return pose


@szene(913)
def s913(z):
    h = raum(); a = z.sprich + .05; licht('AREA', gk(h, 5, 14, -24, 30), 15000, (1, .74, .45), 12, ziel=gk(h, 5, 0, 0, 16)); licht('AREA', gk(h, 5, -12, -20, 10), 5000, (.55, .72, 1), 10, ziel=gk(h, 5, 0, 0, 14))
    def pose(t): h['pose'](t, None, {5: (.22 - .15 * weich(t, .2, .9), 0, .10 * S(t * 1.4))}); g = h['goetter'][5][0]; g.unterarm['R'].rotation_euler.x -= .18 * weich(t, .3, .6)
    z.cam(0, gk(h, 5, 5, -19, 9.5), gk(h, 5, 0, 0, 15), gk(h, 5, 3.6, -15.5, 12.5), gk(h, 5, 0, 0, 16.2), linse=36); return pose


@szene(914)
def s914(z):
    h = raum(); a = z.bei('Götter') - .25; licht('AREA', gk(h, 0, 14, -26, 30), 16000, (1, .80, .50), 12, ziel=gk(h, 0, 0, 0, 16))
    def pose(t): h['pose'](t, None, {0: (.08, 0, -1.0 * weich(t, .1, .9))})
    z.cam(0, gk(h, 0, 5, -16, 15), gk(h, 0, 0, 0, 16.6), gk(h, 0, 4.2, -14, 15.5), gk(h, 0, 0, 0, 16.8), linse=40)
    z.cam(a, (36, 22, 23), (1, 50, 15), (32, 20, 22), (0, 50, 16), linse=32); return pose


def ketten_los(h, x, t=0.):
    """Die beiden schrägen Ketten sacken ab, sodass die Inschrift frei liegt."""
    for i in (0, 1, 2, 3):
        A, M_, B_ = (Vector(p) for p in h['kettenbahn'][i]); s_ = -11.5 if i != 2 else -9.0; f = lambda u, A=A, M_=M_, B_=B_, s_=s_: (A * (1 - u) ** 2 + M_ * 2 * u * (1 - u) + B_ * u ** 2) + Vector((.10 * S(t * 3 + u * 5) * x, -.8 * x * S(pi * u), s_ * x * S(pi * u) ** .8 * .55)); h['ketten'][i].pose(f)


@szene(915)
def s915(z):
    h = raum(); a, b = z.d * .36, z.d * .58; T = h['thron12']; q = 4.2; I = Vector((0, 50 + 1.28 * q, T.z + 3.55 * q)); li = licht('AREA', I + Vector((0, -7, 3)), 0, (.72, .86, 1), 5, ziel=I); licht('AREA', (-16, 26, 26), 9000, (.80, .88, 1), 8, ziel=(0, 50, 14)); E_ = E.Teilchen((0, 50 - 1.5 * q, T.z + 3.1 * q), 34, b - .25, 7, 'brocken', groesse=.16, richtung=(0, -1, .3), mats=[mat('Kette', (.014, .013, .018), rau=.35, metall=.9)])

    def pose(t):
        h['pose'](t, None, {0: (.08, 0, -1.0), 10: (.08, 0, 1.0)}); h['riss'].pose(raus(t, a + .35, b)); x = weich(t, b - .15, b + .8); ketten_los(h, x, t); E_.pose(t); y = weich(t, b + .3, b + 1.1); h['inschrift_hell'](1.9 * y); li.data.energy = 900 * y; h['riss'].wurzel.hide_render = t > b
        if t >= b - .02: h['riss'].pose(0)
    z.cam(0, (0, -6, 10), (0, 50, 17), (0, 16, 12), (0, 50, 15.5), linse=30, kurve='sanft')
    z.cam(a, (-3.2, 50 - 3.6 * q, T.z + 3.3 * q), (0, 50 - 1.35 * q, T.z + 3.1 * q), (-1.6, 50 - 2.9 * q, T.z + 3.2 * q), (0, 50 - 1.35 * q, T.z + 3.1 * q), linse=38, blende=3)
    z.cam(b, I + Vector((1.4, -13, -.9)), I + Vector((0, 0, 0)), I + Vector((0, -8.6, 0)), I, linse=38, kurve='raus'); return pose


@szene(916)
def s916(z):
    h = raum(); q = 4.2; T = h['thron12']; I = Vector((0, 50 + 1.28 * q, T.z + 3.55 * q)); rnd = random.Random(4); ke = h['ketten'][2]; ab = .22; licht('AREA', I + Vector((0, -7, 3)), 900, (.72, .86, 1), 5, ziel=I); V = [(o.location.copy(), Vector((rnd.uniform(-5, 5), rnd.uniform(-26, -9), rnd.uniform(-2, 6))), Vector([rnd.uniform(-6, 6) for _ in range(3)])) for o in ke.o]; zu_ = z.d * .62; dr = E.druckring((0, 50 - 1.6 * q, T.z + 3.1 * q), ab, 14, .5, (.75, .88, 1), 2, (0, 0, 0)); z.nachher = lambda t: dict(blitz=.9 * max(0, 1 - abs(t - ab - .02) * 9), schwarz=1. if t >= zu_ else 0.)

    def pose(t):
        h['pose'](t); h['inschrift_hell'](1.9); x = 1.; ketten_los(h, x, t); dr(t); u = max(0, t - ab)
        ke.pose(h['kettenbahn'][2])
        for o, (p, v, w) in zip(ke.o, V):
            if u > 0: o.location = p + v * u * 1.7 - Vector((0, 0, 6 * u * u)); o.rotation_mode = 'XYZ'; o.rotation_euler = w * u * 1.6
    z.cam(0, I + Vector((0, -15, -2.5)), I + Vector((0, 0, -1.2)), I + Vector((0, -14, -2.4)), I + Vector((0, 0, -1.2)), linse=34, bahn=None); return pose


@szene(917)
def s917(z):
    W.DUNST.update(dichte=0); W.himmel('schwarz'); f = Fenster([('VERSIEGELUNG', .40, 'titel'), ('1 / 12', .78, 'titel'), ('AUFGEHOBEN', .40, 'titel')], 'rot', 5.0, kopf='SYSTEM'); a = z.bei('Versiegelungen') - .2
    def pose(t): f.pose(t, .0, .12, zu=z.d - .32, flackern=.10 if t < .5 else .0)
    z.cam(0, (0, -11.5, 0), (0, 0, 0), (0, -9.2, 0), (0, 0, 0), linse=36); return pose


@szene(918)
def s918(z):
    W.DUNST.update(dichte=0); W.himmel('schwarz'); k = karte('FORTSETZUNG FOLGT …', 1.0, abstand=1.08); z.nachher = lambda t: dict(schwarz=1 - weich(t, .0, .35) * (1 - weich(t, z.d - .4, z.d - .05)))
    z.cam(0, (0, -14.5, 0), (0, 0, 0), (0, -13.6, 0), (0, 0, 0), linse=32)
