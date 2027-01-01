"""Szene 4: Das Geheimnis. Kael sitzt im Schreibtischstuhl bei SITZ, Blick D (zum Bett und Fenster). Das Statusfenster schwebt bei FE vor ihm."""
from szenen.werkzeug import *

SITZ = Vector((-4.0, 2.7, .42)); D = 1.65
FE = rel(SITZ, D, -.75, -3.45, 4.25)            # Mitte der Fenster
TUER = Vector((-8.5, -3.6, 0)); BLAU = (.16, .62, 1.0)


def zimmer(zeit='abend', gang=False, sessel=True):
    """Zimmer samt Kael. d['stuhl'](dreh, weg) dreht den Stuhl mit ihm, gang=True öffnet die Wand hinter der Tür."""
    r = W.zimmer(zeit); k = kael(); d = dict(r=r, k=k); st = r['stuhl']; r['lose'][7].parent = leer('DoseV', ort=(1.3, -.5, 0))
    def stuhl(dreh=D, ort=SITZ): st.location = (ort[0], ort[1], 0); st.rotation_euler = (0, 0, dreh - pi)
    stuhl(); d['stuhl'] = stuhl
    if sessel: grund(k, ort=SITZ, drehung=D, **P['sitzt'])
    if gang:
        for o in bpy.context.scene.objects:
            if o.name.startswith('ZiW') and o.type == 'MESH' and abs(o.location.x + 8.65) < .01: o.hide_render = True; o.location.z = -60
            if o.name.startswith('ZiLe') and abs(o.location.x + 8.45) < .01: o.location.z = -60
        M = bpy.data.materials['ZiWand']; H = mat('GangWand', (.36, .27, .18), rau=.9); [kasten('GaW', g, 0, ort=o, mats=[M]) for g, o in (((.3, 2.1, 9.5), (-8.65, -6.45, 4.75)), ((.3, 9.4, 9.5), (-8.65, 2.8, 4.75)), ((.3, 3.5, 2.1), (-8.65, -3.65, 8.45)))]; [kasten('GaG', g, 0, ort=o, mats=[H]) for g, o in (((.3, 9, 9.5), (-13.2, -3.6, 4.7)), ((4.6, .3, 9.5), (-11, -7.6, 4.7)), ((4.6, .3, 9.5), (-11, .6, 4.7)), ((4.6, 9, .3), (-11, -3.6, 9.3)), ((4.6, 9, .3), (-11, -3.6, -.15)))]; licht('AREA', (-11, -3.6, 8.9), 420, (1, .74, .44), 2.5, ziel=(-10.5, -3.6, 0))
        T = r['tuer']; e = leer('Angel', ort=(-8.5, -5.35, 0)); T.parent = e; T.location = (0, 1.72, 3.7); kl = next(o for o in bpy.context.scene.objects if o.name.startswith('ZiKl')); kl.parent = e; kl.location = (.16, 3.05, 3.6); d['tuer'] = lambda x: setattr(e, 'rotation_euler', (0, 0, -1.75 * x))
    return d


def gesicht(st=.5, dreh=D, ort=SITZ, **kw): return licht3(Vector(ort) + Vector((0, 0, 3.5)), st, dreh, abstand=6, warm=(1, .72, .48), kalt=(.42, .56, 1), **kw)


def fenster(art, b=4.6, gr=1., **kw):
    if art == 'blau': f = Fenster(paare(STATUS_FALSCH, .35), 'blau', b, kopf='STATUS', **kw)
    elif art == 'wahr': f = Fenster(paare(STATUS_WAHR, .35), 'schwarz', 6.2, kopf='WAHRE STATUSWERTE FREIGESCHALTET', **kw)
    else: f = Fenster([('WARNUNG!', .95, 'titel'), ('DIE REALITÄT ERKENNT', .46, 'titel'), ('IHRE EXISTENZ NICHT AN.', .46, 'titel')], 'rot', 6.9, **kw)
    if art == 'wahr':
        for n in f.platte.data.materials[0].node_tree.nodes:
            if n.type == 'MIX': n.inputs[7].default_value = (.16, .17, .22, 1)
    f.wurzel.location = FE; f.wurzel.rotation_euler = (0, 0, D + pi); f.wurzel.scale = (gr,) * 3; return f


def schultercam(z, ab, x0=-3.0, lin=25, ziel=(0, 0, 0), y=(2.0, 1.55), **kw):
    """Über Kaels rechte Schulter auf das Fenster, sein Kopf steht am linken Rand und verdeckt keine Werte."""
    z.cam(ab, rel(SITZ, D, x0, y[0], 4.75), fe(ziel[0] - .55, 0, ziel[2] - .05), rel(SITZ, D, x0 + .1, y[1], 4.65), fe(ziel[0] - .5, 0, ziel[2] - .08), linse=lin, blende=6, fokus=FE, **kw)


def weg_da(d, t, von, bis):
    """Kamera sieht mit Kaels Augen: er und der Stuhl sind in dieser Einstellung aus dem Bild."""
    if von <= t < bis: d['k'].wurzel.location.z = -90; d['r']['stuhl'].location.z = -90
    else: d['r']['stuhl'].location.z = 0


SEITE = (rel(SITZ, D, -6.4, -2.0, 4.3), rel(SITZ, D, 0, -1.75, 3.75), rel(SITZ, D, -5.9, -1.9, 4.25), rel(SITZ, D, 0, -1.7, 3.75))     # Kael und Fenster im Profil


def fe(x=0., y=0., z=0.):
    """Punkt am Fenster aus Kaels Sicht: x nach rechts, y zu Kael hin, z nach oben."""
    return rel(FE, D + pi, x, -y, z)


def finger(k, t, x, vor=-1.75, hoch=3.35, seite=.95):
    k.hand('R', 'zeige'); greif(k, 'R', rel(SITZ, D, -seite, vor, hoch), x=x, pol=(-.8, .4, -1))


def dunkel(d, x):
    """x = 1 normal, 0 = nur noch kaltes Restlicht (alles schwebt)."""
    d['r']['lampen'](.07 + .93 * x); welt(.30 + .70 * x)


# ------------------------------------------------------------ 401 Heimkommen
@szene(401)
def s401(z):
    d = zimmer(gang=True); r, k = d['r'], d['k']; T = z.d; wurf = T * .24; a, b = T * .33, T * .53; ru = rucksack(None, farbe=(.05, .09, .16)); E0 = Vector((-7.1, .9, .98)); auf = a + .17 * T * .35; do = r['lose'][7]; d0 = do.location.copy(); licht('AREA', (-2, -6, 6), 260, (1, .76, .55), 3, ziel=(-7, -2, 3)); licht('AREA', (-3.5, -3, 4), 90, (1, .78, .58), 2, ziel=E0); V0 = Vector((-10.6, -3.6, 0)); V1 = Vector((-5.9, -2.5, 0)); sitz = b + T * .17
    def pose(t):
        d['tuer'](raus(t, -.25, .55)); p = V0.lerp(V1, rampe(t, 0, a)); w = rampe(t, wurf - .35, wurf)
        if t < b:
            lebe(k, t, ort=p, drehung=pi / 2 + .25, **{**k.gehen(t, 1.2, .5), 'kopf': (.22, .06, 0)}); aus = weich(t, wurf - .30, wurf - .08); greif(k, 'R', rel(p, pi / 2 + .25, misch(-1.45, -1.9, aus), misch(.3, -1.4, aus), misch(1.9, 3.2, aus))); k.mimik('muede', 'strich'); d['stuhl'](pi - .15, SITZ + Vector((0, .5, 0)))
        else:
            u = rampe(t, b + .12, sitz) ** 2; q = raus(t, sitz - .1, T * .98); dr = misch(3.5, D, q); S_ = SITZ + Vector((0, .5 * (1 - q), 0)); fe_ = feder(t, sitz, .16, 2.2, 5); lebe(k, t, ort=(S_.x, S_.y, misch(0, .42, u)), drehung=dr, haar=.6 * u * (1 - weich(t, sitz, sitz + .5)), **{'huefte': (0, 0, -.95 * u - fe_), 'beinR': -1.5 * u, 'beinL': -1.5 * u, 'knieR': 1.5 * u, 'knieL': 1.5 * u, 'armR': (-.25 - .2 * u - .9 * S(pi * u), .55, .2), 'armL': (-.25 - .2 * u - .9 * S(pi * u), -.55, -.2), 'ellR': .8, 'ellL': .8, 'rumpf': (-.10 * u, 0, 0), 'kopf': (misch(.1, -.28, weich(t, sitz, sitz + .4)), .08, 0)}); k.mimik('muede' if t < sitz + .35 else 'zu', 'strich' if t < sitz + .25 else 'o' if t < sitz + 1.1 else 'strich'); d['stuhl'](dr, S_)
        fl = rampe(t, wurf, auf); au_ = weich(t, wurf - .30, wurf - .08); H = rel(handort(k, 'R'), pi / 2 + .25, -.25 - .35 * au_, -.15 - 1.0 * au_, -1.05 + .5 * au_) if t < b else E0
        if t < wurf: ru.location = H; ru.rotation_euler = (.2, .1, pi / 2); ru['l'] = 1
        else:
            s0 = rel(V0.lerp(V1, rampe(wurf, 0, a)), pi / 2 + .25, -2.3, -3.3, 2.5); n = max(0, t - auf); ru.location = s0.lerp(E0, fl) + Vector((0, 0, 1.9 * S(pi * fl) + .5 * math.exp(-5 * n) * abs(S(n * 9)) * (n > 0))); ru.rotation_euler = (-.28 * fl + 2 * pi * (fl - 1), .25 * (1 - math.exp(-4 * n)) * (n > 0), .5 + 2.2 * fl)
        n = max(0, t - auf); x = 1 - math.exp(-2.1 * n); do.location = d0 + Vector((-1.25 * (1 - x), .2 * (1 - x), .9 * max(0, S(n * 6.5)) * (n < .48))); do.rotation_euler = (pi / 2, -7 * x + 7, 2.1 - 1.5 * (1 - x))
        if a <= t < b: k.wurzel.location.z = -90
    z.cam(0, (-.6, -6.3, 4.3), (-8.0, -2.6, 3.5), (-1.2, -5.8, 4.3), (-7.0, -2.2, 3.5), linse=25)
    z.cam(a, (-3.3, -2.6, 1.0), (-6.6, 1.1, 1.0), (-3.6, -2.2, .9), (-6.3, 1.1, .8), linse=30)
    z.cam(b, (2.9, -4.6, 5.4), (-3.3, 3.2, 3.0), (2.0, -3.3, 4.9), (-3.6, 2.9, 3.3), linse=27); return pose


# ------------------------------------------------------------ 402–405 Die falschen Werte
@szene(402)
def s402(z):
    d = zimmer(); k = d['k']; gesicht(.33); a = z.bei('öffnen') - .05
    def pose(t): x = weich(t, a - .3, a) - .5 * weich(t, a + .1, a + .4); lebe(k, t, rumpf=(-.10, 0, 0), kopf=(.02, .06, .06)); finger(k, t, x * .96, -1.25, 3.45, 1.55); k.mimik('muede', z.mund(t, ruhig=True))
    z.cam(0, rel(SITZ, D, 1.3, -5.0, 3.9), rel(SITZ, D, -.25, 0, 3.55), rel(SITZ, D, 1.1, -4.5, 3.9), rel(SITZ, D, -.25, 0, 3.55), linse=38, blende=1.2); return pose


@szene(403)
def s403(z):
    d = zimmer(); k = d['k']; gesicht(.28); f = fenster('blau'); T = z.d; a, b = T * .24, T * .74; bl_ = licht('AREA', fe(0, .3, .2), 0, BLAU, 3, ziel=rel(SITZ, D, 0, 0, 3.6))
    def pose(t): f.pose(t, .08, tippen=.22, tempo=62); bl_.data.energy = 130 * raus(t, .08, .35); lebe(k, t, rumpf=(-.08, 0, 0), kopf=(.02, 0, .0)); schau(k, fe(0, 0, misch(1.0, -1.2, rampe(t, a, b))), .5); k.mimik(bl(k, t, 'genervt'), 'strich'); weg_da(d, t, b, 99)
    z.cam(0, *SEITE, linse=27)
    schultercam(z, a, -2.6, 28)
    z.cam(b, fe(.5, 4.6, .2), fe(.1, 0, -.35), fe(.3, 3.9, -.9), fe(.05, 0, -1.25), linse=29); return pose


@szene(404)
def s404(z):
    d = zimmer(); k = d['k']; gesicht(.30); f = fenster('blau'); a = z.bei('nerven') - .15; licht('AREA', fe(0, .3, .2), 130, BLAU, 3, ziel=rel(SITZ, D, 0, 0, 3.6))
    def pose(t): f.pose(t, -9, -9); u = weich(t, .0, .35) - weich(t, .35, .9); y = weich(t, a, a + .3); lebe(k, t, rumpf=(-.08 - .05 * u, 0, 0), kopf=(.02 - .10 * u + .10 * y, -.10 * y, -.42 * y)); k.mimik('genervt' if t < a else 'muede', z.mund(t, ruhig=True))
    z.cam(0, rel(SITZ, D, -1.4, -4.9, 3.6), rel(SITZ, D, .30, 0, 3.55), rel(SITZ, D, -1.25, -4.5, 3.65), rel(SITZ, D, .30, 0, 3.55), linse=40, blende=1.2, w=.5)
    z.cam(a, rel(SITZ, D, -2.6, -3.0, 3.75), rel(SITZ, D, .35, -.3, 3.55), rel(SITZ, D, -2.4, -2.8, 3.75), rel(SITZ, D, .35, -.3, 3.55), linse=27, blende=2, w=.5); return pose


@szene(405)
def s405(z):
    d = zimmer(); k = d['k']; gesicht(.30); f = fenster('blau'); a = z.bei('meiner') - .08; b = max(a + .5, min(z.bei('ab.'), z.sprich - .2)); licht('AREA', fe(0, .3, .2), 130, BLAU, 3, ziel=rel(SITZ, D, 0, 0, 3.6)); ri = Risse(fe(-.35, .06, .2), 3.0, 7, 5, (.75, .93, 1), 2.6, .05, (0, 0, D + pi))
    def pose(t): f.pose(t, -9, -9, flackern=.0 if t < b else .25); t >= a or [setattr(o, 'hide_render', True) for o, _ in f.zeilen]; ri.pose(.45 * raus(t, b, z.d)); lebe(k, t, atem=.5, rumpf=(-.04, 0, 0), kopf=(.02, 0, 0)); finger(k, t, weich(t, .15, .85), misch(-1.70, -1.92, weich(t, b - .2, b)), 3.75, 1.20); k.mimik('ernst', z.mund(t, ruhig=True))
    z.cam(0, rel(SITZ, D, .5, -5.6, 3.7), rel(SITZ, D, -.45, 0, 3.6), rel(SITZ, D, .45, -5.2, 3.7), rel(SITZ, D, -.45, 0, 3.6), linse=32, blende=3, w=.2)
    schultercam(z, a, -3.0, 27, w=.2); return pose


# ------------------------------------------------------------ 406 Es zerbricht
@szene(406)
def s406(z):
    d = zimmer(); r, k = d['r'], d['k']; L = gesicht(.30); T = z.d; f = fenster('blau', splitter=True, saat=4); br = .16; a, b, c = T * .25, T * .53, T * .74; bl_ = licht('AREA', fe(0, .3, .2), 130, BLAU, 3, ziel=rel(SITZ, D, 0, 0, 3.6)); ri = Risse(fe(-.35, .06, .2), 3.0, 7, 5, (.75, .93, 1), 2.6, .05, (0, 0, D + pi)); kalt = licht('AREA', (1, -2, 8.5), 0, (.34, .46, 1), 6, ziel=(-1, 3, 2)); uh = licht('AREA', r['uhr_ort'] + Vector((1.5, -3.5, .5)), 0, (.50, .64, 1), 1.5, ziel=r['uhr_ort']); kante = licht('AREA', SITZ + Vector((-2.6, 2.6, 5.2)), 0, (.50, .30, 1), 2, ziel=SITZ + Vector((0, 0, 3.5))); e0 = [l.data.energy for l in L]; halt_ = b + .42
    def pose(t):
        f.pose(t, -9, -9, bruch=br, schwer=1.0); [setattr(o, 'hide_render', True) for o, _ in f.zeilen]; ri.wurzel.location = fe(-.35, .06, .2) if t < br else (0, 0, -80); ri.pose(.45 + .55 * rampe(t, 0, br)); x = 1 - weich(t, br, br + .55); dunkel(d, x); bl_.data.energy = 130 * (t < br); [setattr(l.data, 'energy', e * (.6 + .4 * x)) for l, e in zip(L, e0)]; n = 1 - x; kalt.data.energy = 150 * n; uh.data.energy = 60 * n; kante.data.energy = 260 * n
        r['schweben'](t, weich(t, a - .1, c + .6)); r['uhr'](21.4, 11 + min(t, halt_) * 2.4 if t < halt_ else 11 + math.floor(halt_ * 2.4)); lebe(k, t, haar=.25 * n, schweben=.3 * n, rumpf=(-.04, 0, 0), kopf=(.02, 0, .0)); finger(k, t, 1 - weich(t, a, a + .5), -1.92, 3.55, 1.75); k.mimik('ernst' if t < a else 'genervt', 'strich')
    z.cam(0, fe(.9, -2.6, -.1), rel(SITZ, D, 0, 0, 3.75), fe(.8, -2.9, -.1), rel(SITZ, D, 0, 0, 3.75), linse=28, schnell=True)
    z.cam(a, (3.4, -6.2, 3.2), (-1.8, 3.2, 3.7), (2.8, -5.6, 3.5), (-1.8, 3.2, 3.8), linse=23)
    z.cam(b, r['uhr_ort'] + Vector((.6, -3.9, -.5)), r['uhr_ort'], r['uhr_ort'] + Vector((.5, -3.4, -.4)), r['uhr_ort'], linse=38, w=.2)
    z.cam(c, (3.0, .2, 2.2), (-3.8, 3.5, 4.2), (2.6, .6, 2.2), (-3.8, 3.5, 4.3), linse=24); return pose


# ------------------------------------------------------------ 407–409 Die wahren Werte
def schwebend(z, L=.35):
    """Das dunkle Zimmer, in dem alles schwebt (407–409)."""
    d = zimmer(); d['L'] = gesicht(L * .8); dunkel(d, 0); d['r']['uhr'](21.4, 17); licht('AREA', (1, -2, 8.5), 150, (.34, .46, 1), 6, ziel=(-1, 3, 2)); licht('AREA', SITZ + Vector((-2.6, 2.6, 5.2)), 170, (.50, .30, 1), 2, ziel=SITZ + Vector((0, 0, 3.5)))
    R = d['r']; alt = R['schweben']; los = R['lose']

    def schweben(t, x, tempo=1.):
        alt(t, x, tempo)
        for i, o in enumerate(los):
            if i < 14 and i != 7: o.location.x = 1.1 + .28 * i; o.location.z += .5      # nichts treibt vor der Schrift, der Rest schwebt hinter dem Fenster
    R['schweben'] = schweben; return d


@szene(407)
def s407(z):
    d = schwebend(z); r, k = d['r'], d['k']; f = fenster('wahr', gr=1.04); T = z.d; a, g, b, c = T * .15, T * .42, T * .54, T * .76; hl = licht('AREA', fe(0, .3, .2), 0, (.80, .84, 1), 4, ziel=rel(SITZ, D, 0, 0, 3.5))
    def pose(t): r['schweben'](t + 4, 1); f.pose(t, .10, tippen=.45, tempo=58); hl.data.energy = 95 * raus(t, .1, .5); lebe(k, t, haar=.22, schweben=.3, rumpf=(-.06, 0, 0)); schau(k, fe(0, 0, misch(1.2, -1.2, rampe(t, a, T))), .5); k.mimik(bl(k, t, 'genervt'), 'strich'); weg_da(d, t, b, 99)
    z.cam(0, rel(SITZ, D, -7.6, -1.0, 2.2), rel(SITZ, D, 0, -1.8, 4.1), rel(SITZ, D, -7.0, -1.0, 2.3), rel(SITZ, D, 0, -1.8, 4.1), linse=23)
    schultercam(z, a, -3.5, 22)
    z.cam(g, rel(SITZ, D, -2.3, -3.0, 3.6), rel(SITZ, D, .25, -.3, 3.6), rel(SITZ, D, -2.2, -2.85, 3.6), rel(SITZ, D, .25, -.3, 3.6), linse=29, blende=2, w=.4)
    z.cam(b, fe(.5, 6.0, 1.0), fe(.0, 0, 1.15), fe(.3, 5.1, 1.0), fe(.0, 0, 1.1), linse=27, w=.5)
    z.cam(c, fe(-.4, 5.3, .3), fe(.0, 0, .2), fe(-.3, 5.1, -1.1), fe(.0, 0, -1.35), linse=27, w=.5, kurve='weich'); return pose


def warnung(z, d):
    f = fenster('wahr', gr=1.04); g = fenster('warnung', gr=1.05); g.wurzel.location = fe(0, .55, .1); rl = licht('AREA', fe(0, .9, .2), 0, (1, .10, .06), 4, ziel=rel(SITZ, D, 0, 0, 3.5)); ra = licht('POINT', fe(0, 1.2, 2.2), 0, (1, .08, .05), 1.5)
    def pose(t, auf=-9, zu=None): p = .72 + .28 * S(t * 7.0); f.pose(t, -9, -9, zu=zu); [setattr(o, 'hide_render', True) for o, _ in f.zeilen]; g.pose(t, auf, tippen=auf + .12, tempo=85, zu=zu); an = raus(t, auf, auf + .2) * (1 if zu is None else 1 - raus(t, zu, zu + .2)); rl.data.energy = 190 * an * p; ra.data.energy = 130 * an * p; s_ = 1.05 * (1 + .018 * S(t * 7.0) + feder(t, auf, .10, 4, 7)); g.wurzel.scale = (s_,) * 3
    return pose


@szene(408)
def s408(z):
    d = schwebend(z); r, k = d['r'], d['k']; w = warnung(z, d); T = z.d; a = T * .62
    def pose(t): r['schweben'](t + 11, 1, 1.); w(t, .06); lebe(k, t, haar=.25, schweben=.3, rumpf=(-.06, 0, 0)); schau(k, fe(0, 0, .2), .5); k.mimik(bl(k, t, 'genervt'), 'strich'); weg_da(d, t, 0, a)
    z.cam(0, 0, 0, linse=27, linse2=25, bahn=lambda x, t: (fe(.3, misch(6.1, 5.3, x), .1) + wackel(t, .06, .16), fe(0, 0, .1), .035 * S(t * 2.6)))
    z.cam(a, 0, 0, linse=17, linse2=22, bahn=lambda x, t: (rel(SITZ, D, misch(-8.2, -6.6, x), misch(-.2, -.6, x), 3.4), rel(SITZ, D, 0, -1.7, 3.9), .06 * S(t * 3.1))); return pose


@szene(409)
def s409(z):
    d = schwebend(z); r, k = d['r'], d['k']; w = warnung(z, d); do = dose((0, 0, 0), farbe=(.05, .40, .85)); n = z.sprich; e0 = [l.data.energy for l in d['L']]; licht('AREA', rel(SITZ, D, -2.5, -2.6, 5.5), 30, (1, .80, .66), 2, ziel=rel(SITZ, D, 0, 0, 3.7))
    def pose(t):
        r['schweben'](t + 15, 1); w(t); u = weich(t, n - .35, n + .05); lebe(k, t, haar=.22, schweben=.3, rumpf=(-.08, 0, 0), kopf=(.02 - .22 * u, 0, .05)); H = rel(SITZ, D, 1.65, -1.5, 3.0).lerp(rel(SITZ, D, .46, -1.28, 3.42), u); greif(k, 'L', H, x=1); h = handort(k, 'L'); do.location = h + rel((0, 0, 0), D, -.44, -.05, -.25 + .10 * u); do.rotation_euler = (-1.05 * u, 0, D); k.mimik('genervt' if t < n else 'zu', z.mund(t, ruhig=True) if t < n else 'klein')
    z.cam(0, rel(SITZ, D, -2.3, -2.75, 3.6), rel(SITZ, D, .45, -.3, 3.55), rel(SITZ, D, -2.1, -2.6, 3.6), rel(SITZ, D, .45, -.3, 3.55), linse=25, blende=2, w=.5); return pose


# ------------------------------------------------------------ 410 Alles wieder normal
@szene(410)
def s410(z):
    d = zimmer(); r, k = d['r'], d['k']; L = gesicht(.35); e0 = [l.data.energy for l in L]; w = warnung(z, d); T = z.d; zu_ = .26; a = T * .27; fall = a + .30; kalt = licht('AREA', (1, -2, 8.5), 0, (.34, .46, 1), 6, ziel=(-1, 3, 2)); vi = licht('AREA', SITZ + Vector((-2.6, 2.6, 5.2)), 0, (.50, .30, 1), 2, ziel=SITZ + Vector((0, 0, 3.5))); do = r['lose'][2]; b = T * .66
    def pose(t):
        an = weich(t, fall - .08, fall + .06); dunkel(d, an); kalt.data.energy = 150 * (1 - an); vi.data.energy = 170 * (1 - an); [setattr(l.data, 'energy', e * (.45 + .55 * an)) for l, e in zip(L, e0)]; w(t, zu=zu_); u = rampe(t, a + .02, fall); r['schweben'](misch(17, 0, u), (1 - u * u) + (.05 * abs(S((t - fall) * 16)) * math.exp(-9 * (t - fall)) if t > fall else 0)); r['uhr'](21.4, 17 + max(0, t - fall) * 2.4)
        n = max(0, t - fall); q = .34 * math.exp(-1.9 * n) * S(n * 15) * (t > fall); do.rotation_euler = (do.rotation_euler.x, do.rotation_euler.y + q, do.rotation_euler.z); wi = weich(t, .02, zu_ + .05); ab_ = weich(t, zu_ + .15, zu_ + .6); lebe(k, t, haar=.2 * (1 - an), rumpf=(-.06, 0, 0), kopf=(.02, 0, .05)); k.hand('L', 'offen' if t < zu_ + .3 else 'faust'); greif(k, 'L', rel(SITZ, D, misch(-.3, 1.9, wi), -1.6, 3.0), x=1 - ab_); k.mimik('genervt', 'strich')
    P_ = Vector(r['lose'][2].location)
    z.cam(0, rel(SITZ, D, -4.6, -2.4, 4.1), rel(SITZ, D, .1, -1.4, 3.6), rel(SITZ, D, -4.5, -2.35, 4.1), rel(SITZ, D, .1, -1.4, 3.6), linse=24)
    z.cam(a, 0, 0, linse=23, bahn=erschuettert((3.4, -6.0, 3.9), (-1.6, 3.2, 3.3), (3.2, -5.8, 3.9), (-1.6, 3.2, 3.3), fall, .18))
    z.cam(b, P_ + Vector((1.3, -2.5, .9)), P_ + Vector((.1, 0, .30)), P_ + Vector((1.2, -2.3, .85)), P_ + Vector((.1, 0, .30)), linse=42, blende=1.6, w=.3); return pose


# ------------------------------------------------------------ 411–413 Im Bett und darunter
FUSS = Vector((5.5, -.25, 2.48)); KOPF = FUSS + Vector((0, 4.66, .55)); AUGE = Vector((6.4, .6, .50))


def decke_ueber(m):
    """Bettdecke, die sich über den liegenden Kael legt (Kinn frei)."""
    V, F = [], []; n, q = 44, 60
    for i in range(n + 1):
        for j in range(q + 1):
            x = -2.62 + 5.24 * i / n; y = -3.5 + 7.15 * j / q; k_ = weich(2.42 - abs(x), 0, .55) * weich(y + 1.3, -.9, .5); fu = math.exp(-((y + .25) / .6) ** 2) * .32 * weich(1.3 - abs(x), 0, .7); h = 1.98 + 1.36 * k_ + fu + .13 * noise.noise(Vector((x * 1.1, y * .7, 2))) + .07 * noise.noise(Vector((x * 2.9, y * 2.1, 5))); ab = max(0, abs(x) - 2.35) / .27; h -= .75 * ab ** 1.5; wulst = weich(y, 3.15, 3.5) * (1 - weich(y, 3.52, 3.66)); V.append((5.5 + x, y, h + .16 * wulst)); F += [(i * (q + 1) + j, (i + 1) * (q + 1) + j, (i + 1) * (q + 1) + j + 1, i * (q + 1) + j + 1)] if i < n and j < q else []
    me = bpy.data.meshes.new('DeckeK'); me.from_pydata(V, [], F); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = objekt('DeckeK', me, mats=[m]); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .14; so.offset = -1; return o


class Auge:
    """Riesiges rotes Auge. Blick nach -Y im eigenen Raum, Radius 1. pose(auf 0..1, pupille 0..1 eng..weit, lacheln 0..1, hell)."""
    def __init__(s, ort, groesse, dreh):
        s.e = leer('RAuge', ort=ort); s.e.rotation_euler = (0, 0, dreh); s.e.scale = groesse; q = Knoten('RAugeM'); X = q.xyz(); x, zz = X[0], X[2]; r = q.M('SQRT', q.M('ADD', q.M('MULTIPLY', x, x), q.M('MULTIPLY', zz, zz))); w = q.M('ARCTAN2', zz, x); pw, s.pup = q.regler('pup', .1); he, s.hell = q.regler('hell', 1.)
        fa = q.rausch(q.vek(q.M('MULTIPLY', q.M('COSINE', w), 5.), q.M('MULTIPLY', q.M('SINE', w), 5.), q.M('MULTIPLY', r, 1.1)), 2.6, 5, .6); ad = q.rausch(q.vek(x, zz, 3.), 5.5, 6, 2.2)
        iris = q.rampe(q.M('ADD', q.M('MULTIPLY', r, 1.28), q.M('MULTIPLY', q.M('SUBTRACT', fa, .5), .62)), [(.0, (1, .42, .05)), (.30, (1, .13, .012)), (.58, (.72, .010, .004)), (.82, (.10, .0, .0))]); skl = q.rampe(q.M('ABSOLUTE', q.M('SUBTRACT', ad, .5)), [(.0, (.60, .012, .008)), (.035, (.17, .006, .005)), (.16, (.060, .003, .004))])
        mx = q.neu('ShaderNodeMix'); mx.data_type = 'RGBA'; q.L(q.M('MULTIPLY', q.M('SUBTRACT', r, .60), 22., klemme=True), mx.inputs[0]); q.L(iris, mx.inputs[6]); q.L(skl, mx.inputs[7]); sl = q.M('MULTIPLY', pw, q.M('MAXIMUM', 0, q.M('SUBTRACT', 1, q.M('POWER', q.M('DIVIDE', zz, .52), 2)))); pu = q.M('MULTIPLY', q.M('SUBTRACT', q.M('ABSOLUTE', x), sl), 45., klemme=True); st = q.M('MULTIPLY', he, q.M('ADD', .004, q.M('MULTIPLY', pu, 1.5)))
        em = q.neu('ShaderNodeEmission'); q.L(mx.outputs[2], em.inputs[0]); q.L(st, em.inputs[1]); gl = q.neu('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .10; gl.inputs[0].default_value = (.10, .08, .08, 1); aa = q.neu('ShaderNodeAddShader'); q.L(em.outputs[0], aa.inputs[0]); q.L(gl.outputs[0], aa.inputs[1]); q.L(aa.outputs[0], q.aus.inputs[0]); s.k = kugel('RAk', 1, n=64, eltern=s.e, mats=[q.m]); s.k.visible_shadow = False
        m = mat('RLid', (.022, .004, .005), rau=.55, korn=.9, korngroesse=7, fleck=.4); s.lid = []
        for v in (1, -1):
            V, F = [], []; n, h = 40, 16
            for j in range(h + 1):
                f_ = (pi * .62) * j / h
                for i in range(n + 1): a = pi * i / n; R = 1.045 + .035 * math.exp(-(j / 1.6) ** 2) + .012 * S(a * 9 + j * .8); V.append((-C(a) * R, -S(a) * C(f_) * R, v * S(a) * S(f_) * R)); F += [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i)] if i < n and j < h else []
            me = bpy.data.meshes.new('RLid'); me.from_pydata(V, [], F); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = objekt('RLid', me, eltern=s.e, mats=[m]); o.visible_shadow = False; s.lid.append((o, v))
        s.li = licht('AREA', (0, -1.1, 0), 0, (1, .05, .02), 2.2, ziel=(0, -4, 0), eltern=s.e)

    def pose(s, auf, pupille=.5, lacheln=0., hell=1., licht_=30.):
        s.pup(misch(.03, .12, pupille)); s.hell(hell * min(1, auf * 3)); s.li.data.energy = licht_ * auf * hell
        for o, v in s.lid: o.rotation_euler = (-v * (.02 + (.86 - .22 * lacheln if v > 0 else .74 - .46 * lacheln) * auf), 0, 0); o.hide_render = False


def nacht(z):
    d = zimmer('nacht', sessel=False); r, k = d['r'], d['k']; r['decke'].hide_render = True; r['decke'].location.z = -60; decke_ueber(bpy.data.materials['Bettzeug']); r['kissen'].rotation_euler = (.30, 0, .03); r['kissen'].location = (5.5, 4.95, 2.02); r['uhr'](23.6, 0); r['lampen'](.55); grund(k, ort=FUSS, drehung=0, armR=(.12, -.02, .2), armL=(.12, .02, -.2), ellR=.05, ellL=.05, kopf=(.30, 0, 0)); k.wurzel.rotation_euler = (-pi / 2, 0, 0); licht('AREA', (1.6, 6.2, 6.5), 120, (.46, .60, 1), 2.5, ziel=KOPF); d['warm'] = licht('AREA', (2.2, 1.0, 5.2), 42, (1, .70, .48), 2, ziel=KOPF); return d


def schlaf(k, t, **p): lebe(k, t, drehung=None, **p); k.wurzel.rotation_euler = (-pi / 2, 0, 0)


@szene(411)
def s411(z):
    d = nacht(z); k = d['k']; n = z.sprich; a = z.bei('nichts') - .1
    def pose(t): g = weich(t, 0, .25) - weich(t, .45, .8); schlaf(k, t, kopf=(.30 - .16 * g, .0, .22 - .22 * weich(t, a, a + .5))); k.mimik('muede' if t < n - .1 and not .1 < t < .5 else 'zu', z.mund(t, zu='klein' if t < n else 'strich'))
    z.cam(0, (2.7, 2.3, 7.4), (5.3, 3.9, 2.7), (3.0, 2.6, 7.0), (5.3, 4.0, 2.7), linse=29)
    z.cam(a, KOPF + Vector((-3.1, -1.9, 2.9)), KOPF + Vector((-.1, -.35, -.05)), KOPF + Vector((-2.8, -1.7, 2.7)), KOPF + Vector((-.1, -.35, -.05)), linse=36, blende=1.6); return pose


@szene(412)
def s412(z):
    d = nacht(z); k = d['k']; T = z.d; au = Auge(AUGE, (2.9, 1.0, .60), -pi / 2); K.staub((3.6, .8, .7), (3, 6, 1.2), 90, .005, (.75, .60, .60), .5); auf = T * .66
    def pose(t): schlaf(k, t, kopf=(.30, 0, 0)); k.mimik('zu', 'strich'); d['warm'].data.energy = 42 * (1 - .7 * weich(t, 0, T * .5)); d['r']['lampen'](misch(.55, .22, weich(t, 0, T * .55))); x = raus(t, auf, auf + .55); x = x * .55 + .45 * weich(t, auf + .55, T * .97); au.pose(x, misch(.9, .45, weich(t, auf + .2, T)), 0, 1.0, 34)
    licht('AREA', (1.5, -3.5, .9), 5, (.30, .40, .9), 1.2, ziel=(5, 1, .2))
    def b(x, t): u = weich(t, T * .05, T * .60); v = weich(t, T * .5, T); return Vector((-.2 - .35 * S(pi * u) + .5 * v, misch(-.6, .2, u), misch(5.0, .62, u))), Vector((5.4, misch(2.9, .6, u), misch(2.6, .50, u))), 0.
    z.cam(0, 0, 0, linse=26, linse2=30, bahn=b, w=.5); return pose


@szene(413)
def s413(z):
    d = nacht(z); k = d['k']; au = Auge(AUGE, (2.9, 1.0, .60), -pi / 2); a = z.bei('dich') - .15; n = z.sprich; d['r']['lampen'](.22); d['warm'].data.energy = 12; K.staub((3.6, .8, .7), (3, 6, 1.2), 90, .005, (.75, .60, .60), .5)
    def pose(t): schlaf(k, t); k.mimik('zu', 'strich'); bz = S(pi * rampe(t, .25, .55)) if t < .55 else 0; au.pose(1 - .75 * bz, misch(.45, .0, weich(t, a - .1, a + .25)) + .015 * S(t * 23), weich(t, a + .2, n + .3), 1.0 + .25 * z.laut(t), 34)
    z.cam(0, (1.9, .2, .62), (5.4, .6, .52), (2.3, .3, .60), (5.4, .6, .52), linse=30, w=.3)
    z.cam(a, (3.55, .6, .56), (5.4, .6, .50), (3.9, .6, .54), (5.4, .6, .50), linse=34, w=.3); z.nachher = lambda t: dict(schwarz=rampe(t, z.d - .30, z.d - .04)); return pose
