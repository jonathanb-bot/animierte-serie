"""Szene 3: Der Schwächste der Schule (301–320). Schulhof, Kael bei K_, Leon bei L_ (am Kragen: N_), Mira bei M_, zum Schluss vor Kael bei MV_."""
from types import SimpleNamespace
from szenen.werkzeug import *

K_, L_, N_, M_, MV_ = Vector((0, 4, 0)), Vector((0, 9.5, 0)), Vector((0, 6.05, 0)), Vector((-5.4, 4.9, 0)), Vector((-.5, 8.1, 0))
K2 = Vector((.45, 3.1, 0))      # hier landet Kael, wenn Leon ihn loslässt (313–317)
F0, F1 = Vector((-3.4, 10.7, 0)), Vector((3.4, 10.7, 0))
UHR, TUER = Vector((0, 45.7, 29.5)), Vector((0, 45, 5))
DM = zu(M_, N_)      # Miras Blick zu Leon


# ------------------------------------------------------------ Aufbau
def hof(uhr=12.95):
    """Hof ohne die zufälligen Gruppen, dazu Flügeltüren der Mensa: s['tuer'](x) 0 zu, 1 offen."""
    s = W.schulhof(publikum=False); s['uhr'](uhr); AN = []
    for q in s['blueten'].l: [setattr(o, 'hide_render', True) for o in q]
    s['blueten'] = W.Glut((0, 5, 7), (50, 70, 14), 170, (.95, .42, .52), 1.0, .042, 5, -.7)      # kleinere Blätter, damit vor der Linse keine Scheiben hängen
    teile = [o for o in bpy.context.scene.objects if o.name.startswith('Tuer') and o.parent is None]
    for x in (-1, 1):
        e = leer('Angel', ort=(x * 2.8, 45.85, 0)); AN.append((e, x))
        for o in [o for o in teile if o.parent is None and o.location.x * x > 0]:
            o.location = o.location - e.location; o.parent = e
    kasten('MensaInnen', (5.5, .04, 7.9), 0, ort=(0, 46.07, 4.2), mats=[leuchtmat('MensaInnen', (1, .58, .22), 1.15)])
    def tuer(x):
        for e, v in AN: e.rotation_euler = (0, 0, v * 1.75 * x)
    tuer(1); s['tuer'] = tuer; return s


def menge(plaetze, blick_, haltungen, saat=3, anzahl=7):
    """Zuschauer, die alle zu blick_ schauen."""
    return Publikum([(x, y, 0, zu((x, y), blick_)) for x, y in plaetze], haltungen, anzahl, saat, 1.)


def ring_():
    """Plätze rund um den Streit, im Westen bleibt Miras Gasse frei, im Norden die Sicht zur Mensa."""
    P_ = [(-8.4 + 2.4 * i + .5 * (j % 2), -4.6 - 2.5 * j - .5 * abs(i - 3.5) * -.35) for i in range(8) for j in range(2)]
    P_ += [(11.2, -1.2), (11.8, 1.6), (12.8, 4.2), (13.8, 11.6), (11.9, 13.6), (11.0, 16.2), (13.9, 15.2), (14.6, 1.0), (-11.6, 8.6), (-12.2, 11.2), (-11.0, 13.8), (-14.2, 9.8), (-14.0, 12.8), (-9.4, 16.2), (-11.9, 16.6), (8.6, 18.2)]
    return P_


LACHT, STAUNT = ('lacht', 'zeigt', 'tuschelt', 'lacht', 'arme', 'zeigt', 'steht'), ('staunt', 'mund_zu', 'steht', 'mund_zu', 'staunt', 'steht', 'mund_zu')


def streit(mit_mira=False, zweit=False, haltungen=LACHT, lk=.42, ll=.20):
    """Alle Beteiligten an ihren Plätzen. o.grund(t, tc) stellt Hof, Menge und Freunde (tc = Zeit für alles, was beim Ablehnen stehen bleibt)."""
    o = SimpleNamespace(); o.s = hof(); o.k = kael(); uhr_schirm(o.k); o.l = leon(); o.f = [freund(0), freund(1)]; o.pu = menge(ring_(), (0, 6.5), haltungen); o.pu2 = menge(ring_(), (0, 6.5), STAUNT, 11) if zweit else None
    grund(o.k, ort=K_, drehung=pi, **P['taschen']); grund(o.l, ort=L_, drehung=0, **P['locker'])
    for f, p, v in zip(o.f, (F0, F1), (1, -1)): grund(f, ort=p, drehung=zu(p, K_), **P['verschraenkt'])
    if mit_mira: o.m = mira(); grund(o.m, ort=M_, drehung=DM, **P['locker'])
    if lk: licht3(K_ + Vector((0, 0, 4.4)), lk, pi, abstand=7, warm=(1, .86, .70))
    if ll: licht3(L_ + Vector((0, 0, 4.4)), ll, 0, abstand=8, warm=(1, .86, .70), kante=.6)
    def g(t, tc=None, baff=False):
        tc = t if tc is None else tc; o.s['blueten'].pose(tc); (o.pu2 if baff else o.pu).pose(tc, 0 if baff else .05)
        if o.pu2: o.pu.zeige(not baff); o.pu2.zeige(baff)
        lebe(o.k, t); lebe(o.l, tc)
        for i, f in enumerate(o.f): lebe(f, tc); schau(f, K_ + Vector((0, 0, 4.6)), .6); f.mimik('schock' if baff else 'froh', 'o' if baff else ('grins', 'smirk')[i])
        if mit_mira: lebe(o.m, t, wind=.35)
    o.grund = g; return o


class Ball:
    """Leons Feuerball mit Flammenschweif. pose(ort, gr, flug 0..1)"""
    def __init__(s, licht_st=2600, n=3):
        s.e, s.setze = E.energiekugel('Feuerball', (1, .58, .10), (1, .085, .003), 1.25, 1., licht_st); s.fl = blatt('Schweif', 3.1, 4.2, [E.flammenmat(st=1.15)], n, unten=.0, eltern=s.e); s.fl.visible_shadow = False

    def pose(s, ort, gr, flug=0., hell=1.):
        s.setze(gr, hell); s.fl.hide_render = gr <= .004; s.e.location = ort; s.e.rotation_euler = (-pi / 2 * flug, 0, 0); s.fl.scale = (1, 1, 1 + .5 * flug)


class Eis:
    """Eis, das von a nach b über das Pflaster kriecht (t0 bis t1) und dann an den Füßen bei b hochwächst."""
    def __init__(s, a, b, t0, t1, schuhe=(), saat=4, nur_flach=False):
        rnd = random.Random(saat); a, b = Vector(a), Vector(b); q = (b - a).normalized().cross(Vector((0, 0, 1))); s.t0, s.t1 = t0, t1; s.l = []; s.h = []
        m = mat('EisBoden', (.50, .80, .98), rau=.12, lack=1, korn=.35, korngroesse=3, fleck=.25, leucht=.10, leuchtfarbe=(.3, .7, 1))
        for i in range(34):
            x = (i + .5) / 34; r = rnd.uniform(.7, 1.15) * (1 + .7 * x); p = a.lerp(b, x * 1.03) + q * rnd.uniform(-.55, .55) * (1 + x); n = 9
            o = flaeche('EisF', [(C(2 * pi * j / n) * r * rnd.uniform(.62, 1.2), S(2 * pi * j / n) * r * rnd.uniform(.62, 1.2)) for j in range(n)], .04, ort=p + Vector((0, 0, .055 + .0012 * i)), dreh=(-pi / 2, 0, 0), mats=[m]); s.l.append((o, x))
        if not nur_flach:
            for i in range(58):
                x = rnd.random() ** .8 * .90; p = a.lerp(b, x) + q * rnd.uniform(-1, 1) * (.75 + .5 * x); h = rnd.uniform(.25, .85) * (.7 + .6 * x); o = eiszapfen('EisZ', h, h * .22, ort=p, saat=i); o.rotation_euler = (rnd.uniform(-.5, .5), rnd.uniform(-.2, .6), 0); s.l.append((o, x))
        for k, c in enumerate(schuhe):
            c = Vector(c)
            for v in (-.5, .5):
                o = kasten('EisSchuh', (1.10, 1.36, 1.15), .16, mitte=(0, 0, .55), ort=c + Vector((v, -.10, 0)), mats=[eismat()]); s.h.append((o, .10 * k))
                for i in range(7): w = 2 * pi * i / 7 + k; h = rnd.uniform(.7, 1.5); o = eiszapfen('EisH', h, .17, ort=c + Vector((v + S(w) * .62, -.10 + C(w) * .74, 0)), saat=70 + i); o.rotation_euler = (-C(w) * .22, S(w) * .22, 0); s.h.append((o, .10 * k + rnd.uniform(0, .25)))

    def front(s, t): return rampe(t, s.t0, s.t1)

    def pose(s, t, schuhe=1.):
        f = s.front(t) * 1.25
        for o, x in s.l: k = raus(f, x, x + .22); o.scale = (max(.001, k),) * 3; o.hide_render = k < .01
        for o, v in s.h: k = raus(t, s.t1 + v - .05, s.t1 + v + .35) * schuhe; o.scale = (max(.001, .6 + .4 * k), max(.001, .6 + .4 * k), max(.001, k)); o.hide_render = k < .01


class Frost:
    """Glitzernde Eiskristalle kreisen um Miras Hand."""
    def __init__(s, n=26):
        rnd = random.Random(8); m = leuchtmat('FrostK', (.30, .72, 1), 1.25); s.l = [(eiszapfen('Frost', .10, .03, saat=i), rnd.uniform(.35, .95), rnd.uniform(0, 6.28), rnd.uniform(-.5, .8), rnd.uniform(1.2, 2.6)) for i in range(n)]
        for o, *_ in s.l: o.data.materials.clear(); o.data.materials.append(m)
        s.li = licht('POINT', (0, 0, 0), 60, (.35, .75, 1), .4)

    def pose(s, ort, t, x=1.):
        s.li.location = ort; s.li.data.energy = 60 * x
        for o, r, w, h, v in s.l: a = w + t * v; o.location = Vector(ort) + Vector((S(a) * r, C(a) * r, h + .12 * S(t * 2 + w))); o.rotation_euler = (a, w, t); o.scale = (max(.001, x),) * 3


def atemwolke(): return E.Rauch([(0, 0, 0, 1.0), (0, 0, 0, .75)], name='Atem', farbe=(.55, .62, .70), glut=(1, 1, 1), deckung=.34)


def atme(r, f, kam, t, takt=1.1, x=1.):
    """Atemwölkchen vor dem Mund von f."""
    M = basis_matrix(f.kopf)
    for i, (o, g) in enumerate(r.l): u = ((t / takt) + .5 * i) % 1; o.location = M @ Vector((.10 * (i * 2 - 1), -.95 - .75 * u, .36 + .28 * u))
    r.pose(kam, 1, 1)
    for i, (o, g) in enumerate(r.l): u = ((t / takt) + .5 * i) % 1; o.scale = (.35 + .8 * u,) * 3; o.color = (x * S(pi * u), 1, 1, 1)


def bluete(n='EinBlatt'): return kugel(n, .075, skal=(1, .62, .16), n=12, mats=[mat('BluetenB', (.95, .42, .55), rau=.6, leucht=.25, leuchtfarbe=(.95, .42, .52))])


def zur_mensa(k, t, x=.8): schau(k, (1.5, 45, 14), x)


def uhr_schirm(k):
    """Dunkles Zifferblatt mit Uhrzeit auf Kaels Armbanduhr, damit man sie lesen kann."""
    for o in k.unterarm['L'].children_recursive:
        if o.name.startswith('AuS'): o.data.materials[0] = leuchtmat('AuDunkel', (.01, .045, .09), 1.)
    ue = schrift('12:57', .122, TECH, .002, eltern=k.unterarm['L'], ort=(.57, -.02, -.80), mats=[leuchtmat('AuZahl', (.45, .92, 1), 1.9)]); ue.rotation_euler = Matrix(((0, 0, 1), (0, -1, 0), (1, 0, 0))).to_euler()


def ruhig(k, t, z=None, augen='genervt', mund=None): k.mimik(bl(k, t, augen), mund or (z.mund(t, ruhig=True) if z else 'strich'))


# ------------------------------------------------------------ 301–303: der Weg
def weg_hof(y0, frei=None):
    """Hof mit Gruppen links und rechts des Wegs, Kael geht ab y0. gib.geh(t)"""
    s = hof(); k = kael(); uhr_schirm(k); PL = []
    for x, y in ((-10.5, -23), (10.8, -25), (-13, -18), (13, -12), (-9.8, -7.5), (10.6, 2), (-11.5, 6), (12.5, 12), (-9.5, 20), (10.5, 30), (-8.5, 31), (19, -20), (-20, -10), (21, 6), (-22, 1)):
        if frei and math.hypot(x - frei[0], y - frei[1]) < frei[2]: continue
        for j in range(3): a = 2 * pi * j / 3 + x; PL.append((x + 1.7 * C(a), y + 1.7 * S(a)))
    pu = Publikum([(x, y, 0, zu((x, y), (0, y + 2 + (i % 3) * 2)) + ((i % 3) - 1) * .25) for i, (x, y) in enumerate(PL)], ('tuschelt', 'zeigt', 'lacht', 'arme', 'lacht', 'zeigt', 'steht'), 7, 5, 1.)
    L = licht3((0, y0 + 3, 4.4), .42, pi, abstand=7, warm=(1, .86, .70)); L0 = [o.location.copy() for o in L]
    def geh(t):
        o = Vector((0, y0 + 4 * t, 0)); g = k.gehen(t, 1.1, .45); [g.pop(n) for n in ('armR', 'armL', 'ellR', 'ellL')]; lebe(k, t, **{**P['taschen'], **g}, ort=o, drehung=pi)
        for a, b in zip(L, L0): a.location = b + Vector((0, 4 * t - 3, 0))
        s['blueten'].pose(t); pu.pose(t, .05); return o
    return SimpleNamespace(s=s, k=k, geh=geh)


@szene(301)
def s301(z):
    Y0 = -17.; w = weg_hof(Y0); k = w.k; b = z.d * .50
    F = [(schueler('A%d' % i, n), Vector((x, y, 0)), h) for i, (n, x, y, h) in enumerate(((7, -5.0, -8.2, 'tuschelt'), (4, -6.6, -6.6, 'zeigt'), (2, 5.2, -9.4, 'zeigt'), (5, 6.5, -7.6, 'lacht'), (6, 4.9, -13.6, 'arme'), (8, -5.3, -13.4, 'lacht')))]
    for f, p, h in F: grund(f, ort=p, drehung=zu(p, (0, p.y - 1.0)), **HALTUNG[h])
    def pose(t):
        o = w.geh(t); schau(k, (0, 41, 12), .8); ruhig(k, t)
        for i, (f, p, h) in enumerate(F): lebe(f, t); schau(f, o + Vector((0, .6, 4.6)), .9); f.mimik(('froh', 'offen')[i % 2 and t < .5], ('grins', 'klein', 'grins', 'grins', 'smirk', 'grins')[i])
    z.cam(0, (1.7, Y0 - 6.4, 2.6), (-.1, Y0 + 12, 6.6), (1.5, Y0 - 2.6, 3.0), (0, Y0 + 15, 6.6), linse=25)
    z.cam(b, (-1.5, Y0 + 4 * b + 6.6, 4.5), (.2, Y0 + 4 * b, 3.9), (-1.2, Y0 + 4 * z.d + 5.4, 4.6), (.1, Y0 + 4 * z.d, 4.1), linse=33)
    return pose


def tuscheln(z, seite, wer, zweite, dritte, y):
    """Gruppe im Vordergrund (bei x = seite · 8), Kael geht unscharf dahinter vorbei."""
    X = seite * 8.; kx = X + seite * 5.6; w = weg_hof(y - 4 * z.d * (.22 if seite > 0 else .66), (kx - seite * 2, y, 7.)); k = w.k
    for q in w.s['blueten'].l: [setattr(o, 'delta_location', (-seite * 33, 0, 0)) for o in q]      # Blüten nur im Hintergrund, nie vor den Gesichtern
    pl = (Vector((X, y + seite * 1.9, 0)), Vector((X + seite * .1, y - seite * 1.95, 0)), Vector((X - seite * 2.6, y + seite * 4.2, 0))); F = [schueler('T%d' % i, n) for i, n in enumerate((wer, zweite, dritte))]
    for f, p in zip(F[:2], pl): grund(f, ort=p, drehung=zu(p, (X + seite * 1.9, y)), **HALTUNG['steht'])
    grund(F[2], ort=pl[2], drehung=zu(pl[2], (0, y)), **HALTUNG['lacht']); licht3((X, y, 4.4), .34, zu((X, y), (kx, y)), abstand=7, warm=(1, .86, .70))
    return w, F, pl, X, kx


@szene(302)
def s302(z):
    y = -9.; w, F, pl, X, kx = tuscheln(z, 1, 7, 6, 5, y); b = z.bei('nutzlosesten') - .1
    def pose(t):
        o = w.geh(t); schau(w.k, (0, 41, 12), .8); ruhig(w.k, t); H = o + Vector((0, 0, 4.6)); q = weich(t, .35, .75) * (1 - .0 * t); a = .6 * S(t * 5)
        lebe(F[0], t, armR=(-.8, .1, .45), ellR=1.45, armL=(-.2 - .5 * weich(t, b, b + .3), -.3, -.3), ellL=.9, rumpf=(.10, 0, -.10), kopf=(0, 0, 0)); schau(F[0], Vector((kx, y - .8, 4.7)), .62 * q); F[0].mimik(bl(F[0], t, 'froh' if t > b else 'offen'), z.mund(t, zu='grins'))
        lebe(F[1], t, armR=(-.9, .15, .55), ellR=1.5 + .03 * a, rumpf=(.06 + .05 * abs(S(t * 9)) * (t > b), 0, .10)); schau(F[1], misch(tuple(H), tuple(kopfort(F[0])), weich(t, .5, .9)), .75); F[1].mimik('froh' if t > b else 'braue', 'grins' if t > b else 'smirk')
        lebe(F[2], t, **HALTUNG['lacht']); schau(F[2], H, .7); F[2].mimik('froh', 'grins')
    z.cam(0, (kx, y - .5, 4.9), (0, y, 4.2), (kx - .5, y - .3, 4.85), (0, y + .2, 4.25), linse=34, blende=1.6, fokus=(X, y, 4.6))
    z.cam(b, (kx - 1.2, y - 2.3, 4.7), tuple(pl[0] + Vector((0, -.2, 4.5))), (kx - 1.6, y - 2.0, 4.75), tuple(pl[0] + Vector((0, -.2, 4.55))), linse=44, blende=1.0, fokus=tuple(pl[0] + Vector((0, 0, 4.6))))
    return pose


@szene(303)
def s303(z):
    y = -5.; w, F, pl, X, kx = tuscheln(z, -1, 4, 5, 6, y); b = z.bei('schwach') - .15
    def pose(t):
        o = w.geh(t); schau(w.k, (0, 41, 12), .8); ruhig(w.k, t, augen='genervt'); ki = abs(S(t * 10)) * .05
        lebe(F[0], t, armR=(-.9, .15, .55), ellR=1.5, armL=(-.5, -.2, .2), ellL=1.0, rumpf=(.06 + ki * (t > b), 0, .08)); schau(F[0], misch(tuple(o + Vector((0, 0, 4.6))), (kx, y + .8, 4.7), weich(t, .30, .65)), .62); F[0].mimik(bl(F[0], t, 'froh' if t > b else 'offen'), z.mund(t, zu='laecheln'))
        lebe(F[1], t, **{**HALTUNG['mund_zu'], 'rumpf': (.12 + ki, 0, -.05)}); schau(F[1], tuple(kopfort(F[0])), .6); F[1].mimik('froh', 'grins')
        lebe(F[2], t, **HALTUNG['zeigt']); schau(F[2], o + Vector((0, 0, 4.6)), .7); F[2].mimik('froh', 'grins')
    z.cam(0, (kx + 1.4, y + 2.1, 4.75), tuple(pl[0] + Vector((0, .3, 4.5))), (kx + 1.0, y + 1.8, 4.7), tuple(pl[0] + Vector((0, .4, 4.5))), linse=42, blende=1.0, fokus=tuple(pl[0] + Vector((0, 0, 4.6))))
    z.cam(b, (kx, y + .4, 4.6), (0, y, 4.25), (kx + .6, y + .2, 4.6), (0, y + .2, 4.3), linse=34, blende=1.8, fokus=lambda x, t: (misch(X, 0., weich(x, .25, .6)), y, 4.6))
    return pose


# ------------------------------------------------------------ 304–311: Leon
@szene(304)
def s304(z):
    o = streit(); b = z.d * .64; h = .62; k, l = o.k, o.l
    def pose(t):
        o.grund(t); q = min(t, h); r = h - q
        for f, p, v, hp in ((l, L_, 0., 'stolz'), (o.f[0], F0, .05, 'verschraenkt'), (o.f[1], F1, -.05, 'verschraenkt')):
            u = weich(t, h, h + .3); g = f.gehen(t + v, 1.5, .55); H = {**dict(beinR=0, beinL=0, knieR=0, knieL=0, huefte=(0, 0, 0), rumpf=(0, 0, 0)), **P[hp]}
            lebe(f, t, **{n: misch(g[n], H[n], u) for n in g}, ort=p + Vector((0, 6.5 * r / h * h, 0)))
        schau(l, K_ + Vector((0, 0, 4.6)), .7); l.mimik(bl(l, t, 'offen'), 'smirk')
        yk = 4 - 4 * max(0, .5 - t) ; g = k.gehen(t - .5, 1.1, .45); u = weich(t, .42, .62); lebe(k, t, **{**P['taschen'], **{n: misch(g[n], P['taschen'].get(n, (0, 0, 0) if n in ('huefte', 'rumpf') else 0.), u) for n in ('beinR', 'beinL', 'knieR', 'knieL', 'huefte', 'rumpf')}}, ort=(0, yk, 0)); zur_mensa(k, t); ruhig(k, t, augen='braue' if t > h + .2 else 'genervt')
    z.cam(0, None, None, linse=27, bahn=lambda x, t: ((2.3, 5.5 - .2 * weich(t, h, b), .55 + 1.5 * weich(t, h, b - .15)), (0, 9.8, .9 + 3.4 * weich(t, h - .05, b - .25)), 0.))
    z.cam(b, (4.6, -1.2, 5.6), (-.4, 8.2, 3.7), (4.0, -.8, 5.4), (-.3, 8.2, 3.8), linse=27)
    return pose


@szene(305)
def s305(z):
    o = streit(); k, l = o.k, o.l; a = z.s[1]; c = z.bei('unglaubliche') - .12
    def pose(t):
        o.grund(t); zur_mensa(k, t, .8); ruhig(k, t); nach = .10 * S(t * 2.4)
        u = weich(t, a, a + .3); v = weich(t, c, c + .22)
        lebe(l, t, armR=misch(P['stolz']['armR'], (-.95, -.25, .35), u), ellR=misch(1.5, 1.5, u), armL=misch(P['stolz']['armL'], (-.95, .25, -.35), v), ellL=1.5, rumpf=(.10 + .03 * S(t * 4), .03, .05 * S(t * 2)), kopf=(0, .12, 0)); schau(l, K_ + Vector((0, 0, 4.5)), .8, neigen=.14); l.mimik(bl(l, t, 'braue' if t < a else 'froh' if t > c else 'offen'), z.mund(t, zu='smirk'))
        if t > a: [greif(l, n, L_ + Vector((v * 1.72, -.80, 4.35 + .10 * S(t * 15) * (t > c))), x=w_, pol=(v * .6, -.3, -1)) for n, v, w_ in (('R', -1, v), ('L', 1, v))]
        if t > c: [l.hand(s, 'zwei') for s in 'RL']
        else: [l.hand(s, 'faust') for s in 'RL']
        for i, f in enumerate(o.f): lebe(f, t, rumpf=(.10 + .07 * abs(S(t * 9 + i)) * (t > a), 0, 0)); schau(f, K_ + Vector((0, 0, 4.6)), .6); f.mimik('froh', 'grins' if t > a else 'smirk')
    z.cam(0, (2.9, .9, 5.6), (-.1, 9.2, 4.3), (2.7, 1.5, 5.5), (-.1, 9.2, 4.35), linse=38, blende=2.2, fokus=tuple(L_ + Vector((0, 0, 4.6))))
    z.cam(a, rel(K_, pi, 1.2, -4.3, 4.9), rel(K_, pi, 0, 0, 4.45), rel(K_, pi, 1.1, -3.9, 4.85), rel(K_, pi, 0, 0, 4.5), linse=40, blende=1.2, fokus=tuple(K_ + Vector((0, .5, 4.6))))
    z.cam(c, (-1.5, 4.9, 4.3), (.2, 9.5, 4.2), (-1.2, 5.3, 4.35), (.15, 9.5, 4.25), linse=32, blende=2, fokus=tuple(L_ + Vector((0, 0, 4.6))))
    return pose


@szene(306)
def s306(z):
    o = streit(); k = o.k
    def pose(t):
        o.grund(t); q = weich(t, .0, .35); lebe(k, t, rumpf=(.03, .10 * q, 0)); schau(k, (4, 45, 13), .85, neigen=.10 * q); ruhig(k, t, z)
        o.l.mimik('offen', 'smirk')
    z.cam(0, rel(K_, pi, -1.0, -4.3, 4.85), rel(K_, pi, 0, 0, 4.5), rel(K_, pi, -.9, -4.0, 4.85), rel(K_, pi, 0, 0, 4.55), linse=40, blende=1.2, fokus=tuple(K_ + Vector((0, .5, 4.6))))
    return pose


@szene(307)
def s307(z):
    o = streit(ll=.16); k, l = o.k, o.l; a = z.bei('das') - .15; B_ = Ball(1500); H = L_ + Vector((-1.75, -1.35, 4.15)); F = E.Teilchen(H + Vector((0, 0, .9)), 22, a, 5, groesse=.07, st=3)
    def pose(t):
        o.grund(t); zur_mensa(k, t); ruhig(k, t); u = weich(t, .1, a); lebe(l, t, rumpf=(.04, 0, .10 * u), armL=(.1, -.3, -.6), ellL=.8); l.hand('R', 'offen'); greif(l, 'R', H, x=u, pol=(-1, .6, -1)); schau(l, misch(tuple(K_ + Vector((0, 0, 4.6))), tuple(H + Vector((0, 0, .6))), .25 * u), .8); l.mimik(bl(l, t, 'wuetend' if t > a else 'offen'), z.mund(t, zu='grins'))
        g = raus(t, a, a + .35) * .62 * (1 + .05 * S(t * 17)) + feder(t, a + .1, .12); B_.pose(H + Vector((0, 0, .55 + .5 * g)), max(0, g)); F.pose(t)
        for i, f in enumerate(o.f): schau(f, H, .6 * u); f.mimik('froh', 'grins')
    z.cam(0, (1.7, 4.3, 5.0), (-.1, 9.5, 4.3), (1.5, 4.7, 4.95), (-.2, 9.5, 4.35), linse=36, blende=2, fokus=tuple(L_ + Vector((0, 0, 4.6))))
    z.cam(a, (-2.5, 4.5, 3.1), (-.75, 9.4, 4.75), (-2.3, 5.1, 3.2), (-.75, 9.4, 4.85), linse=30)
    return pose


@szene(308)
def s308(z):
    o = streit(zweit=True, ll=.16); k, l = o.k, o.l; d = z.d; a = .57 * d; w0 = .13 * d; B_ = Ball(2600); H = L_ + Vector((-1.75, -1.35, 5.0)); bl_ = bluete(); ZI = Vector((0, 6.75, 4.7)); F = E.Teilchen(H, 26, w0, 9, groesse=.08, st=3, richtung=(.3, -1, .2), streu=.5)
    def pose(t):
        tc = min(t, a); weg_ = t >= a; o.grund(t, tc, baff=weg_ and t > .78 * d); u = weich(tc, w0 - .14, w0 + .10); aus_ = weich(tc, 0, w0 - .12) * (1 - u); lebe(l, tc, **{n: misch(P['kampf'][n], P['wirft'][n], u) for n in P['wirft']}, kopf=(0, 0, 0)); l.hand('R', 'offen')
        if u < 1: greif(l, 'R', H + Vector((-.2, 1.5 * aus_, .2 * aus_ - .8)), x=1 - u)
        schau(l, K_ + Vector((0, 0, 4.6)), .9); l.mimik('wuetend' if not weg_ else 'offen', 'grins')
        zur_mensa(k, t, .7); nah = weich(tc, .3 * d, a) * (not weg_); lebe(k, t, wind=.5 * nah); zur_mensa(k, t, .7); ruhig(k, t, augen='zu' if a + .32 < t < a + .46 else 'genervt')
        y = weg([(0, tuple(H)), (w0, tuple(H)), (.40 * d, tuple(ZI + Vector((0, 1.9, .1)))), (a, tuple(ZI))], tc) if tc > w0 else tuple(H); g = misch(.62, 1.75, weich(tc, w0, a)); B_.pose(Vector(y), 0 if weg_ else g, weich(tc, w0, w0 + .15), 1.1); F.pose(tc if not weg_ else 99)
        q = max(0, t - a); bl_.location = (1.0 + .35 * S(q * 3.1), 5.75 + .12 * S(q * 2), 5.9 - 1.05 * q); bl_.rotation_euler = (q * 2.2, .5 * S(q * 4), q * 1.3); bl_.hide_render = not weg_
    z.cam(0, (2.5, 5.5, 3.0), (-.5, 9.5, 4.7), (2.2, 5.0, 3.0), (-.5, 9.0, 4.6), linse=26)
    z.cam(.23 * d, (3.3, -1.2, 5.9), (.5, 8, 4.6), (3.0, -.6, 5.8), (.5, 8, 4.6), linse=30)
    z.cam(.40 * d, (5.6, 8.9, 4.5), (.2, 5.2, 4.55), (5.2, 8.7, 4.55), (.2, 5.0, 4.6), linse=32)
    z.cam(.78 * d, (-9.3, 6.9, 4.6), (0, 6.6, 3.5), (-9.0, 6.9, 4.6), (0, 6.6, 3.5), linse=25)
    return pose


@szene(309)
def s309(z):
    o = streit(haltungen=STAUNT); l = o.l; H = L_ + Vector((-.55, -1.45, 3.75))
    def pose(t):
        o.grund(t, 0); lebe(l, t, rumpf=(.06, 0, 0), armL=(.1, -.3, -.5), ellL=.5); l.hand('R', 'offen'); greif(l, 'R', H, pol=(-1, .4, -.6)); schau(l, H + Vector((0, 0, .1)), .75, neigen=.12); l.mimik('weit', z.mund(t, zu='klein')); zur_mensa(o.k, t); ruhig(o.k, t)
        for f in o.f: schau(f, H, .7); f.mimik('schock', 'o')
    z.cam(0, (1.35, 5.9, 4.6), (-.15, 9.5, 4.3), (1.25, 6.1, 4.6), (-.15, 9.5, 4.35), linse=36, blende=2, fokus=tuple(L_ + Vector((0, -.5, 4.5))))
    return pose


def uhrblick(k, t, x):
    """Kael hebt den linken Arm und schaut auf die Armbanduhr (x 0..1)."""
    M = basis_matrix(k.rumpf); greif(k, 'L', M @ Vector((.05, -1.50, 1.02)), x=x, pol=(1, .1, -.6)); schau(k, M @ Vector((.45, -1.7, 1.2)), .72 * x)


@szene(310)
def s310(z):
    o = streit(zweit=True, ll=.14, lk=.55); k, l = o.k, o.l; d = z.d; a = .57 * d; w0 = .31 * d; B_ = Ball(2600, 4); O_ = L_ + Vector((0, -.2, 8.5)); ZI = Vector((0, 7.1, 4.9)); F = E.Teilchen(O_ - Vector((0, 0, 1)), 30, .05 * d, 8, groesse=.09, st=3)
    duck = dict(huefte=(0, 0, -.98), beinR=-1.45, beinL=.10, knieR=1.5, knieL=1.5, rumpf=(.42, 0, 0), armR=(-2.5, .1, .55), armL=(-2.5, -.1, -.55), ellR=1.5, ellL=1.5, kopf=(.25, 0, 0)); steh = dict(huefte=(0, 0, 0), beinR=0., beinL=0., knieR=0., knieL=0., rumpf=(0, 0, 0), kopf=(0, 0, 0), **{n: P['verschraenkt'][n] for n in ('armR', 'armL', 'ellR', 'ellL')})
    def pose(t):
        tc = min(t, a); weg_ = t >= a; o.grund(t, tc, baff=weg_); u = weich(tc, w0 - .08, w0 + .18); hoch = raus(tc, 0, .3)
        lebe(l, tc, beinR=.35 * u, beinL=-.45 * u, knieR=.25 * u, knieL=.4 * u, huefte=(0, 0, -.14 * u), rumpf=(misch(-.16, .24, u), 0, 0), armR=misch((-2.9, .05, -.05), (-1.5, .05, -.15), u), armL=misch((-2.9, -.05, .05), (-1.5, -.05, .15), u), ellR=.1, ellL=.1); l.hand('R', 'offen'); l.hand('L', 'offen'); schau(l, K_ + Vector((0, 0, 4.6)), .8); l.mimik('wuetend' if not weg_ else 'weit', 'schrei' if not weg_ else 'e')
        for i, f in enumerate(o.f): q = weich(tc, .12 * d + .08 * i, .24 * d + .08 * i); lebe(f, tc, **{n: misch(steh[n], duck[n], q) for n in duck}); f.mimik('angst' if q > .3 else 'weit', 'welle' if q > .3 else 'o')
        nah = weich(tc, .36 * d, a) * (not weg_); lebe(k, t, wind=.8 * nah); zur_mensa(k, t, .7); q = weich(t, a + .30, a + .72); uhrblick(k, t, q); ruhig(k, t)
        g = misch(.9 + 1.1 * hoch, 2.25, weich(tc, w0, a)) * (1 + .03 * S(tc * 19)) * raus(tc, -.25, .2); y = weg([(w0, tuple(O_)), (a, tuple(ZI))], tc); B_.pose(Vector(y), 0 if weg_ else g, weich(tc, w0, w0 + .2), 1.); F.pose(tc if not weg_ else 99)
    z.cam(0, (2.3, 6.2, 1.0), (0, 9.5, 5.3), (2.0, 6.3, .9), (0, 9.5, 5.7), linse=16)
    z.cam(.30 * d, (8.6, 2.6, 3.2), (0, 7.6, 5.0), (8.2, 2.4, 3.1), (0, 6.8, 5.0), linse=22)
    z.cam(.43 * d, (4.3, -1.0, 3.6), (.9, 7.2, 4.4), (4.1, -.7, 3.6), (.9, 7.2, 4.4), linse=23)
    z.cam(.72 * d, rel(K_, pi, 1.3, -4.9, 4.6), rel(K_, pi, 0, 0, 4.1), rel(K_, pi, 1.2, -4.6, 4.6), rel(K_, pi, 0, 0, 4.15), linse=36, blende=1.6, fokus=tuple(K_ + Vector((0, .7, 4.3))))
    return pose


@szene(311)
def s311(z):
    o = streit(haltungen=STAUNT); k, l = o.k, o.l; a = z.bei('drei') - .25; b = z.s[1]; c = z.bei('morgen') - .1; e = z.bei('Minuten') - .1
    def pose(t):
        o.grund(t, 0); x = 1 - weich(t, b - .25, b + .2); zur_mensa(k, t, .7); uhrblick(k, t, x)
        if t < b: schau(k, L_ + Vector((0, 0, 4.6)), weich(t, e, e + .3))
        if t > b: schau(k, misch(tuple(L_ + Vector((0, 0, 4.6))), tuple(L_ + Vector((0, 0, 4.6))), weich(t, b, b + .3)), .9)
        ruhig(k, t, z, augen='genervt'); lebe(l, t, rumpf=(.05, 0, 0), armR=(-.5, .2, .4), armL=(-.45, -.2, -.4), ellR=.7, ellL=.7); l.hand('R', 'offen'); l.hand('L', 'offen'); schau(l, K_ + Vector((0, 0, 4.6)), .8); l.mimik(bl(l, t, 'weit'), 'klein' if t < c else 'e')
        for f in o.f: schau(f, L_ + Vector((0, 0, 4.6)) if t > c else K_ + Vector((0, 0, 4.6)), .7); f.mimik('schock', 'klein')
    def nah(x, t): M = basis_matrix(k.unterarm['L']); p = M @ Vector((.56, -.02, -.80)); n = (M.to_3x3() @ Vector((1, .12, .10))).normalized(); return tuple(p + n * (2.5 - .3 * x)), tuple(p), 0.
    z.cam(0, None, None, linse=46, bahn=nah, blende=1.6, fokus=lambda x, t: basis_matrix(k.unterarm['L']) @ Vector((.56, 0, -.8)))
    z.cam(a, rel(K_, pi, 1.0, -4.0, 4.9), rel(K_, pi, 0, 0, 4.45), rel(K_, pi, .9, -3.7, 4.85), rel(K_, pi, 0, 0, 4.5), linse=40, blende=1.4, fokus=tuple(K_ + Vector((0, .6, 4.6))))
    z.cam(b, (2.3, .2, 5.4), (-.2, 9.5, 4.6), (2.1, .5, 5.35), (-.2, 9.5, 4.65), linse=33)
    z.cam(c, rel(K_, pi, -.7, -3.8, 4.85), rel(K_, pi, 0, 0, 4.55), rel(K_, pi, -.6, -3.5, 4.85), rel(K_, pi, 0, 0, 4.6), linse=40, blende=1.2, fokus=tuple(K_ + Vector((0, .6, 4.6))))
    return pose


# ------------------------------------------------------------ 312–317: Kragen, Eis, Mira
def packt(o, t, x=1., hoch=1., blick_=None):
    """Leon hält Kael am Kragen. x = Arm am Kragen, hoch = Kael angehoben."""
    k, l = o.k, o.l; lebe(k, t, ort=K_ + Vector((0, .12 * hoch, .30 * hoch)), rumpf=(-.05 * hoch, 0, 0), armR=misch(P['taschen']['armR'], (.02, .12, .32), hoch), armL=misch(P['taschen']['armL'], (.02, -.12, -.32), hoch), ellR=misch(.95, .12, hoch), ellL=misch(.95, .12, hoch), beinR=.10 * hoch + .05 * hoch * S(t * 2.3), beinL=-.08 * hoch + .05 * hoch * S(t * 2.3 + 1), knieR=.25 * hoch, knieL=.18 * hoch)
    lebe(l, t, ort=N_, rumpf=(.13 * x, 0, .12 * x), armL=(.35, -.35, -.5), ellL=1.35, beinR=.18 * x, beinL=-.16 * x, knieR=.06 * x); greif(l, 'R', basis_matrix(k.rumpf) @ Vector((.18, -.80, 1.52)), x=x, pol=(-1, .2, -.4))


@szene(312)
def s312(z):
    o = streit(haltungen=STAUNT, ll=0, lk=.36); k, l = o.k, o.l; licht3(N_ + Vector((0, 0, 4.4)), .22, .5, abstand=7); h = .30; b = z.bei('lustig') - .1; a = min(z.bei('du', 2) - .1, b - .5); a = max(.85, a)
    def pose(t):
        o.grund(t, t * .3); u = weich(t, 0, h); x = weich(t, .08, h); packt(o, t, x, weich(t, h - .02, h + .22) + feder(t, h + .15, .12)); l.wurzel.location = L_.lerp(N_, u)
        if t < h: g = l.gehen(t, 1.7, .5); [setattr(l.bein[s], 'rotation_euler', (g['bein' + s], 0, 0)) for s in 'RL']
        ru = .05 * S(t * 15) * (z.laut(t) > .5); schau(l, kopfort(k), .85); l.kopf.rotation_euler[0] += ru; l.mimik('wuetend', z.mund(t, zu='zaehne', laut_=t > a)); schau(k, kopfort(l) if t < b else (3, 45, 13), .55, neigen=.04); ruhig(k, t)
        for f in o.f: schau(f, kopfort(k), .7); f.mimik('offen', 'smirk')
    z.cam(0, None, None, linse=30, bahn=erschuettert((5.9, 2.0, 4.4), (.1, 5.9, 3.6), (5.3, 2.3, 4.5), (.1, 5.4, 3.8), h, .22))
    z.cam(a, (3.2, 2.7, 5.0), (.15, 5.6, 4.65), (2.9, 2.9, 5.0), (.15, 5.6, 4.7), linse=36, blende=2.5, fokus=(0, 5.6, 4.8))
    z.cam(b, (3.4, 7.3, 5.0), (-.05, 4.6, 4.7), (3.2, 7.1, 5.0), (-.05, 4.6, 4.75), linse=38, blende=2, fokus=tuple(K_ + Vector((0, .6, 4.9))))
    return pose


@szene(313)
def s313(z):
    o = streit(True, haltungen=STAUNT, ll=0, lk=.36); k, l, m = o.k, o.l, o.m; licht3(N_ + Vector((0, 0, 4.4)), .22, -.5, abstand=7); d = z.d; a, b = .42 * d, .70 * d; e = Eis(M_ + Vector((.9, .2, 0)), N_ + Vector((-.3, -.1, 0)), .06 * d, .45 * d, (N_, F0, F1)); F = Frost(); at = atemwolke(); KA = (-4.0, 4.3, 5.0)
    def pose(t):
        o.grund(t, t * .3); lo = weich(t, b - .04, b + .18); packt(o, t, 1 - lo, 1 - lo); k.wurzel.location = k.wurzel.location.lerp(K2, lo); schau(l, misch(tuple(kopfort(k)), (-3.5, 4.2, 2.6), weich(t, a + .05, a + .35)), .9); l.mimik('wuetend' if t < a else 'schock', 'zaehne' if t < a + .1 else 'e'); schau(k, (3, 45, 13), .6); ruhig(k, t)
        m.hand('R', 'offen'); lebe(m, t, wind=.6, ort=M_); greif(m, 'R', M_ + Vector((1.3, -.9, 2.6))); m.mimik('ernst', 'strich'); e.pose(t); F.pose(handort(m, 'R'), t); atme(at, l, KA, t, .9, weich(t, a, b))
        for f in o.f: schau(f, tuple(f.wurzel.location + Vector((0, -1, 0))), weich(t, a, a + .3)); f.mimik('schock', 'welle')
    def kriecht(x, t): p = (M_ + Vector((.9, .2, 0))).lerp(N_, e.front(t)); return (p.x - 2.4, p.y - 4.2, 1.5), (p.x + .5, p.y + .2, .75), .04
    z.cam(0, None, None, linse=26, bahn=kriecht)
    z.cam(a, (-4.4, 4.6, 1.7), (0, 6.3, 1.1), (-4.0, 4.7, 1.6), (0, 6.3, 1.2), linse=33)
    z.cam(b, KA, (0, 5.75, 4.55), (-3.7, 4.4, 4.9), (0, 5.75, 4.5), linse=36, blende=2.2, fokus=(0, 5.6, 4.7))
    return pose


def eisduell(z, lk=.36, schuhe=(N_, F0, F1)):
    """314–317: Eis liegt, Leon festgefroren bei N_, Kael daneben, Mira bei M_."""
    o = streit(True, haltungen=STAUNT, ll=0, lk=lk); licht3(N_ + Vector((0, 0, 4.4)), .24, -1.0, abstand=7); [setattr(x.data, 'energy', x.data.energy * .74) for x in bpy.context.scene.objects if x.type == 'LIGHT' and x.data.type == 'SUN']; licht3(M_ + Vector((0, 0, 4.3)), .05, DM, abstand=7, warm=(.86, .93, 1)); o.eis = Eis(M_ + Vector((.9, .2, 0)), N_ + Vector((-.3, -.1, 0)), -3, -2, schuhe); o.fr = Frost(); o.at = atemwolke(); g0 = o.grund
    def g(t, frost=1.):
        g0(t, t * .4); k, l, m = o.k, o.l, o.m; o.eis.pose(t); lebe(l, t, ort=N_, rumpf=(.04, 0, -.55), armR=(-.2, .25, .5), armL=(-.1, -.3, -.5), ellR=.8, ellL=.7); schau(l, kopfort(m), .95); lebe(k, t, ort=K2); zur_mensa(k, t, .7); ruhig(k, t)
        m.hand('R', 'offen'); lebe(m, t, wind=.45, ort=M_, drehung=DM, armL=(.1, -.3, -.75), ellL=1.2); greif(m, 'R', rel(M_, DM, -1.15, -1.0, 2.9), pol=(-1, .5, -.8)); schau(m, kopfort(l), .85); o.fr.pose(handort(m, 'R') + Vector((0, 0, .35)), t, frost)
        for f in o.f: schau(f, kopfort(m), .8); f.mimik('angst', 'welle')
    o.grund = g; return o


@szene(314)
def s314(z):
    o = eisduell(z); m, l = o.m, o.l; a = z.s[1]; b = z.bei('beeindruckend') + .18
    def pose(t):
        o.grund(t); q = weich(t, 0, .55); g = m.gehen(t, 1.5, .42); H = dict(beinR=0., beinL=0., knieR=0., knieL=0., huefte=(0, 0, 0))
        m.wurzel.location = M_ + Vector((-2.6, -.6, 0)) * (1 - raus(t, 0, .55))
        for s in 'RL': m.bein[s].rotation_euler = (misch(g['bein' + s], 0, q), 0, 0); m.knie[s].rotation_euler = (misch(g['knie' + s], 0, q), 0, 0)
        schau(m, kopfort(l), .85, neigen=.10 * weich(t, a, a + .3)); m.mimik(bl(m, t, 'ernst' if t < a else 'braue'), z.mund(t, zu='strich' if t < a else 'smirk')); l.mimik('weit', 'zaehne')
    z.cam(0, rel(M_, DM, 2.6, -3.9, 2.9), rel(M_, DM, 0, .3, 3.5), rel(M_, DM, 2.3, -3.8, 3.0), rel(M_, DM, 0, 0, 3.6), linse=24)
    z.cam(a, rel(M_, DM, -.9, -3.5, 4.5), rel(M_, DM, 0, 0, 4.25), rel(M_, DM, -.8, -3.2, 4.5), rel(M_, DM, 0, 0, 4.3), linse=42, blende=1.4, fokus=rel(M_, DM, 0, -.6, 4.4))
    z.cam(b, (-8.3, 2.9, 5.4), (.2, 6.4, 3.6), (-8.1, 2.9, 5.4), (.2, 6.4, 3.7), linse=30)
    return pose


@szene(315)
def s315(z):
    o = eisduell(z); l, m = o.l, o.m; a = z.bei('Mira') - .2
    def pose(t):
        o.grund(t); l.mimik(bl(l, t, 'wuetend'), z.mund(t, zu='zaehne')); l.kopf.rotation_euler[0] += .05 * z.laut(t); m.mimik('ernst', 'strich'); atme(o.at, l, (-4, 5.4, 4.8), t, .9, .9)
    z.cam(0, (-4.3, 7.1, 4.7), (.05, 5.5, 4.4), (-4.0, 7.0, 4.7), (.05, 5.5, 4.45), linse=36, blende=2.4, fokus=tuple(N_ + Vector((-.5, 0, 4.6))))
    z.cam(a, (-7.3, 6.7, 5.1), (-1.2, 5.3, 4.1), (-7.1, 6.6, 5.1), (-1.2, 5.3, 4.1), linse=32)
    return pose


@szene(316)
def s316(z):
    o = eisduell(z); m = o.m
    def pose(t): o.grund(t, 1.5); lebe(m, t, wind=.7, ort=M_, armL=(.1, -.3, -.75), ellL=1.2, rumpf=(.05, 0, 0)); greif(m, 'R', rel(M_, DM, -1.1, -1.35, 3.35), pol=(-1, .5, -.8)); schau(m, kopfort(o.l), .9); o.fr.pose(handort(m, 'R') + Vector((0, 0, .4)), t, 1.3); m.mimik('ernst', z.mund(t, ruhig=True))
    z.cam(0, rel(M_, DM, -.75, -3.3, 4.3), rel(M_, DM, 0, 0, 4.38), rel(M_, DM, -.6, -2.8, 4.32), rel(M_, DM, 0, 0, 4.42), linse=44, blende=1.1, fokus=rel(M_, DM, 0, -.6, 4.4)); return pose


@szene(317)
def s317(z):
    o = eisduell(z); k, l, m = o.k, o.l, o.m; d = z.d; a, b = .32 * d, .60 * d; r1, r2 = a + .22, a + .52; EM = [eismat()]; T_ = [E.Teilchen(N_ + Vector((s * .5, -.2, .4)), 22, r, 5.5, 'brocken', groesse=.17, mats=EM, saat=i + 3, streu=.8) for i, (s, r) in enumerate(((1, r1), (-1, r2)))]; ZI = N_ + Vector((7.4, 1.6, 0)); dg = zu(N_, ZI); eis_l = [(x, v) for x, v in o.eis.h if (x.location - N_).length < 1.9]; ST = [(0., N_), (0., N_)]
    def pose(t):
        o.grund(t, 1 - weich(t, b, b + .4)); m.mimik(bl(m, t, 'ernst'), 'strich' if t < b else 'smirk'); ruhig(k, t)
        for x, v in eis_l: x.hide_render = t >= (r1 if x.location.x > 0 else r2)
        [q.pose(t) for q in T_]; zi = .04 * S(t * 31) * (a < t < r2)
        if t < b:
            l.mimik('wuetend', 'zaehne'); u1 = S(pi * rampe(t, r1 - .02, r1 + .30)); u2 = S(pi * rampe(t, r2 - .02, b + .05)); l.bein['L'].rotation_euler = (-.75 * u1, 0, 0); l.knie['L'].rotation_euler = (.95 * u1, 0, 0); l.bein['R'].rotation_euler = (-.8 * u2, 0, 0); l.knie['R'].rotation_euler = (1.0 * u2, 0, 0); l.rumpf.rotation_euler = (.15 * (t > a), zi * 2, -.4); schau(l, kopfort(m) if t < a else N_ + Vector((0, -1.2, 0)), .9)
        else:
            q = t - b; p = N_.lerp(ZI, min(1, (q * 4.7 + .9) / 7.57)); lebe(l, t, **{**l.gehen(t, 1.5, .5), 'rumpf': (.14, 0, 0)}, ort=p, drehung=dg); schau(l, p + Vector((6, -1.5, 4.0)), .6); l.mimik('wuetend', 'zaehne')
            for i, (f, s) in enumerate(zip(o.f, ((1.6, 3.0), (3.9, 2.7)))): pf = Vector((s[0] + (-3.2 if i == 0 else -1.2), 6.8 + s[1], 0)) + Vector((q * 4.2, q * .6, 0)); lebe(f, t, **f.gehen(t + .2 * i, 1.6, .5), ort=pf, drehung=dg); schau(f, kopfort(m) if i else kopfort(l), .8); f.mimik('angst', 'welle')
    z.cam(0, (-9.6, 11.2, 4.6), (-2.9, 5.5, 3.8), (-9.2, 10.9, 4.6), (-2.9, 5.5, 3.85), linse=29)
    z.cam(a, None, None, linse=25, bahn=erschuettert((-3.3, 5.0, 1.7), (0, 6.2, 1.1), (-3.2, 5.1, 1.7), (0, 6.2, 1.2), r1, .12))
    z.cam(b, (10.2, 5.2, 4.5), (1.6, 6.8, 3.8), (10.6, 5.4, 4.5), (2.2, 6.8, 3.9), linse=27)
    return pose


# ------------------------------------------------------------ 318–320: Mira und Kael
def zuzweit(uhr=12.97, lk=.40):
    s = hof(uhr); k, m = kael(), mira(); uhr_schirm(k); o = SimpleNamespace(s=s, k=k, m=m); D = zu(MV_, K_); grund(k, ort=K_, drehung=pi, **P['taschen']); grund(m, ort=MV_, drehung=D, armR=(.35, .55, .9), armL=(.35, -.55, -.9), ellR=1.5, ellL=1.5); o.D = D
    licht3(K_ + Vector((0, 0, 4.4)), lk, pi, abstand=7, warm=(1, .86, .70)); licht3(MV_ + Vector((0, 0, 4.3)), .24, D, abstand=7, warm=(1, .90, .80), kante=.7); Eis(M_ + Vector((.9, .2, 0)), N_, -3, -2, nur_flach=True).pose(0)
    o.pu = Publikum([(x, y, 0, zu((x, y), (x * .3, 45))) for x, y in ((-10.5, 9), (-12.4, 11), (11.5, 13), (13.4, 12), (-8.5, 24), (-7, 22.6), (9.5, 27), (-12, -6), (-9.6, -8), (-6.5, -12), (-4.2, -11), (5.2, -9.5), (7.6, -8.2), (11, -6), (-14.5, 1), (13.5, 3))], ('steht', 'arme', 'tuschelt', 'steht'), 6, 9, 1.)
    o.g = [schueler('G%d' % i, n) for i, n in enumerate((2, 8, 6))]
    def g(t, t0=0.):
        s['blueten'].pose(t); o.pu.pose(t); lebe(k, t); lebe(m, t, wind=.15)
        for i, f in enumerate(o.g):      # die Letzten laufen in die Mensa
            y = 26 + 3.4 * i + 5.2 * (t + t0); da = y < 45.; lebe(f, t, **f.gehen(t + i * .3, 1.3, .5), ort=(-1.3 + 1.3 * i, y, 0) if da else (0, 0, -90), drehung=pi); f.mimik('froh', 'grins')
    o.grund = g; return o


@szene(318)
def s318(z):
    o = zuzweit(); k, m = o.k, o.m; w = z.bei('dich') - .1; a = z.s[1]; b = z.bei('machen') - .1; c = z.bei('nicht') - .15; HK = K_ + Vector((0, 0, 4.6)); MO = MV_ + Vector((-3.4, -.6, 0))
    def pose(t):
        o.grund(t); q = raus(t, 0, .6); p = MO.lerp(MV_, q); u = weich(t, .5, .8); g = m.gehen(t, 1.5, .42); z1 = weich(t, .45, .75) * (1 - weich(t, a - .15, a + .15)); au = weich(t, b, b + .3); D = misch(zu(MO, MV_), o.D, weich(t, .25, .7))
        lebe(m, t, wind=.3 * (1 - q), ort=p, drehung=D, rumpf=(.08 * z1, 0, 0), **({'bein' + s: misch(g['bein' + s], 0, u) for s in 'RL'} | {'knie' + s: misch(g['knie' + s], 0, u) for s in 'RL'}))
        if z1 > .01: m.hand('R', 'zeige'); greif(m, 'R', MV_ + Vector((-.55, -1.75, 3.35 + .16 * S(t * 7.5) * (z.laut(t) > .2))), x=z1, pol=(-1, .3, -.8))
        else: m.hand('R', 'faust')
        schau(m, HK, .85, neigen=.08 * S(t * 1.7)); m.mimik(bl(m, t, 'ernst' if t < a else 'braue'), z.mund(t, zu='strich' if t < a else 'schmoll'))
        schau(k, misch(tuple(MV_ + Vector((0, 0, 4.4))), tuple(UHR), weich(t, a - .5, a - .2)) if t < c else tuple(UHR), .75); ruhig(k, t)
    z.cam(0, (6.3, 5.0, 4.4), (-.5, 6.0, 3.9), (5.8, 5.2, 4.4), (-.3, 6.05, 4.0), linse=32)
    z.cam(w, (3.0, 1.6, 5.3), (.3, 8.1, 4.4), (2.8, 2.1, 5.2), (.25, 8.1, 4.45), linse=40, blende=3, fokus=tuple(MV_ + Vector((0, -.6, 4.4))))
    z.cam(a, (-3.5, 21, 17), (0, 45.7, 27.5), (-3.2, 23, 18), (0, 45.7, 28.8), linse=62)
    z.cam(b, (.95, 4.9, 4.55), (-.4, 8.1, 4.25), (.85, 5.1, 4.55), (-.4, 8.1, 4.3), linse=36, blende=2, fokus=tuple(MV_ + Vector((0, -.6, 4.4))))
    z.cam(c, rel(K_, pi, -1.9, -3.9, 4.7), rel(K_, pi, 0, 0, 4.5), rel(K_, pi, -1.75, -3.6, 4.7), rel(K_, pi, 0, 0, 4.55), linse=42, blende=1.3, fokus=tuple(K_ + Vector((0, .6, 4.6))))
    return pose


@szene(319)
def s319(z):
    o = zuzweit(12.985); k, m = o.k, o.m; a = .0
    def pose(t): o.grund(t, 2.2); u = weich(t, .30, .55); schau(k, misch((-2.5, 12, 8.5), tuple(MV_ + Vector((0, 0, 4.4))), u), .8, neigen=.07 * (1 - u)); k.mimik(bl(k, t, 'rechts' if u < .5 else 'genervt'), z.mund(t, ruhig=True)); schau(m, K_ + Vector((0, 0, 4.6)), .9); m.mimik('offen', 'strich')
    z.cam(0, rel(K_, pi, -.75, -3.6, 4.75), rel(K_, pi, .05, 0, 4.5), rel(K_, pi, -.65, -3.2, 4.75), rel(K_, pi, .05, 0, 4.55), linse=42, blende=1.3, fokus=tuple(K_ + Vector((0, .6, 4.6)))); return pose


@szene(320)
def s320(z):
    o = zuzweit(13.0); k, m, s = o.k, o.m, o.s; d = z.d; b = .60 * d; zu_ = .42 * d
    def pose(t):
        o.grund(t, 3.2); x = 1 - weich(t, .12 * d, zu_); s['tuer'](x + abs(feder(t, zu_, .06))); schau(m, K_ + Vector((0, 0, 4.6)), .9); m.mimik('zu' if .25 * d < t < .25 * d + .10 or .40 * d < t < .40 * d + .09 else 'offen' if t < .2 * d else 'weit', 'klein')
        u = weich(t, b + .12, b + .55); schau(k, misch(tuple(MV_ + Vector((1, 30, 4))), (.4, 7, 2.6), u), .75); k.rumpf.rotation_euler = (.03 + .17 * u, 0, 0); k.rumpf.location = (0, 0, -.03 * u); k.arm['R'].location.z = k.arm['L'].location.z = 1.72 - .16 * u; k.mimik('weit' if t < b + .25 else 'muede', 'strich' if t < b + .3 else 'traurig')
    z.cam(0, (1.05, 4.6, 4.5), (.05, 8.1, 4.45), (.98, 4.8, 4.5), (.05, 8.1, 4.45), linse=36, blende=7, fokus=tuple(MV_ + Vector((0, -.6, 4.4))))
    z.cam(b, (2.7, 11.4, 4.9), (-.1, 4.6, 3.9), (2.5, 11.0, 4.85), (-.1, 4.6, 3.8), linse=38, blende=1.6, fokus=tuple(K_ + Vector((0, .6, 4.5))))
    return pose
