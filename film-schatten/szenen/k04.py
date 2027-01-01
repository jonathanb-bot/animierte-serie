"""Kapitel 4: Nicht auffallen."""
from szenen.werkzeug import *


def sternzimmer():
    """Zimmer der Sterne: ganz oben, Gold, Panoramafenster mit Meer. 20 x 16, Fenster bei +Y."""
    W = mat('SternWand', (.10, .17, .22), rau=.7, korn=.3, korngroesse=3, fleck=.12); G = messing(); WS = mat('SternWeiss', (.80, .78, .72), rau=.5); kasten('SZB', (24, 20, .4), 0, ort=(0, 0, -.2), mats=[fliesen_hell()])
    for x in (-11, 11): kasten('SZW', (.4, 20, 14), 0, ort=(x, 0, 7), mats=[W]); [kasten('SZP', (.5, .9, 13), .12, ort=(x * .98, y, 6.5), mats=[WS]) for y in (-4, 2, 8)]
    kasten('SZD', (24, 20, .4), 0, ort=(0, 0, 14), mats=[WS]); kasten('SZF', (24, .8, 1.0), .1, ort=(0, 9.6, .5), mats=[WS]); kasten('SZF', (24, .8, 2.4), .1, ort=(0, 9.6, 13), mats=[WS])
    for x in (-10.5, -6.3, -2.1, 2.1, 6.3, 10.5): kasten('SZS', (.35, .5, 11.5), .08, ort=(x, 9.5, 6.4), mats=[G])
    kasten('SZS', (24, .4, .25), .05, ort=(0, 9.5, 8.6), mats=[G]); R = mat('SternSamt', (.34, .05, .07), rau=.95, samt=.8)
    for x in (-9.6, 9.6): [rohr('SZV', [(x + k * .5, 8.8, 12.4), (x + k * .5 + .1, 8.7, 8), (x + k * .5, 8.8, 3), (x + k * .52, 8.7, .2)], .34, mats=[R]) for k in (-1, 0, 1)]
    for r, z in ((1.9, 10.4), (1.2, 11.3)):
        ring('SZK', r, .10, n=50, ort=(-1, 2, z), dreh=(pi / 2, 0, 0), mats=[G]); [kugel('SZKl', .20, ort=(-1 + r * C(w), 2 + r * S(w), z + .35), n=12, mats=[leuchtmat('Kronlicht', (1, .74, .42), 16)]) for w in [i * pi / 4 for i in range(8)]]
    walze('SZKs', .07, 3, n=10, ort=(-1, 2, 12.6), mats=[G]); licht('POINT', (-1, 2, 9.6), 900, (1, .78, .50), 1.2); return G, WS, R


def fliesen_hell(): return K.fliesen('FliesenHell', (.26, .25, .23), (.52, .50, .46), 3.2)


@szene(43)
def s43(z):
    a, b, c, e = z.s[1], z.s[2], z.s[3], z.s[4]; D.himmel('hell'); DUNST.update(dichte=0)
    # Reihe der Ränge
    with Ort((-600, 0, 0)):
        kasten('Wand', (60, .5, 16), 0, ort=(8, 5, 8), mats=[K.stein()]); kasten('Bod', (60, 30, .4), 0, ort=(8, 0, -.2), mats=[K.fliesen('FliesenHalle', (.014, .034, .055), (.085, .135, .170), 2.6)]); [K.schiffslaterne((x, 3.6, 8.6), 1.1, st=300) for x in (-2, 6, 14, 22)]; licht('AREA', (8, -12, 12), 2600, (1, .82, .60), 10, ziel=(8, 0, 3)); licht('AREA', (8, 4, 11), 900, (.45, .66, 1), 12, ziel=(8, 0, 3))
    R = []
    for i, r in enumerate(('kerze', 'laterne', 'fackel', 'leuchtfeuer', 'stern')): f = Figur('Rang%d' % i, r, haar=[('wuschel', (.50, .28, .12)), ('bob', (.03, .02, .02)), ('zopf', (.50, .12, .04)), ('lang', (.55, .36, .16)), ('stachel', (.86, .76, .50))][i], haut=[(1, .62, .44), (.36, .17, .09), (1, .66, .48), (.62, .34, .20), (1, .62, .44)][i], saat=120 + i); R.append(f)
    # Sternzimmer
    with Ort((-300, 0, 0)): G, WS, RS = sternzimmer(); kasten('Liege', (4.2, 9.0, .9), .3, ort=(2.5, 1.5, 1.2), mats=[RS]); kasten('LiegeL', (4.2, 1.4, 3.0), .4, ort=(2.5, 5.9, 2.2), dreh=(-.35, 0, 0), mats=[RS]); [walze('LF', .18, .8, n=14, ort=(2.5 + x, y, .4), mats=[G]) for x in (-1.8, 1.8) for y in (-2.4, 5)]; kasten('Hocker', (1.6, 1.6, 2), .2, ort=(6.2, .5, 1), mats=[WS]); walze('Glas', .32, .9, n=20, ort=(6.2, .5, 2.5), mats=[glas()]); walze('Saft', .28, .6, n=20, ort=(6.2, .5, 2.4), mats=[leuchtmat('Saft', (1, .35, .05), .9)])
    D.meer(-40, (.05, .075, .10), 1600, mitte=(-300, 840)); k = konrad(); sonnenbrille(k.kopf); grund(k, ort=(-297.5, -1.0, .85), drehung=0)
    licht('AREA', (-300, -8, 9), 700, (1, .84, .66), 6, ziel=(-298, 2, 2))
    # Besenkammer
    bk = O.besenkammer(); gv = bk['gustav'].location.copy(); n = nilo(); g = [c for o in list(bk['augen']) + [bk['mund']] for c in o.children]; koffer = leer('Koffer'); kasten('Kof', (1.7, .7, 1.2), .1, eltern=koffer, ort=(0, 0, .6), mats=[mat('Koffer', (.22, .09, .03), rau=.6)]); ring('KofG', .22, .05, eltern=koffer, ort=(0, 0, 1.3), mats=[eisen()]); koffer.location = (-.9, -1.6, 0); licht('AREA', (1.5, -5, 7.5), 300, (1, .76, .50), 2.5, ziel=(.5, 2, 2)); bs = besen((1.7, 1.0, 0)); pin = leer('Pinsel'); walze('PiS', .05, 1.3, n=10, eltern=pin, ort=(0, 0, .2), mats=[mat('HolzHell', (.80, .58, .32), rau=.7)]); kugel('PiH', .10, eltern=pin, ort=(0, 0, .95), skal=(.8, .8, 1.7), n=12, mats=[tusche()]); halte(n, 'L', pin, (0, -.30, -1.04), (pi / 2, 0, 0)); licht('AREA', (-1.8, -1.2, 4.6), 190, (1, .78, .52), 1.6, ziel=(gv.x, gv.y, 1.2)); gv = bk['gustav'].location.copy()

    def pose(t):
        for i, f in enumerate(R): grund(f, ort=(-600 + i * 4.6, 0, 0), drehung=pi / 2 - .25); lebe(f, t, wind=.1, **(P['stolz'] if i == 4 else P['locker'])); f.mimik(bl(f, t), ('traurig', 'strich', 'strich', 'laecheln', 'grins')[i])
        k.pose(**{**k.grund, 'rumpf': (-.62, 0, 0), 'beinR': -1.5, 'beinL': -1.35, 'knieR': .1, 'knieL': .25, 'huefte': (0, .6, -.55), 'armR': (-2.7, .75, .2), 'armL': (-2.7, -.75, -.2), 'ellR': 1.6, 'ellL': 1.6, 'kopf': (.35, 0, .2 * S(t))}); k.stoff(t); k.mimik('offen', 'grins')
        pin.hide_render = t < e
        for o in pin.children: o.hide_render = t < e + .0
        for i, o in enumerate(g): o.hide_render = t < e + .35 + i * .28
        if t < e: grund(n, ort=(.4, -.9, 0 if t < c else -90), drehung=.05); lebe(n, t, **P['locker']); schau(n, (1.5, -4, 3.5 if t > b + .6 else 5), .7); n.mimik(bl(n, t, 'genervt' if t < c else 'offen'), 'strich')
        else: grund(n, ort=(3.45, 2.75, 0), drehung=-pi / 2 + .12, **P['kniet']); lebe(n, t); u = t - e; zx = (gv.x + .25 + .16 * S(u * 9), gv.y - 1.0, 1.05 + .10 * C(u * 9)); greif(n, 'L', zx, x=1 - weich(u, 1.5, 1.9)); schau(n, (gv.x, gv.y, 1.1), .9); n.mimik('froh' if u > 1.3 else 'offen', 'laecheln')
        x = raus(t, b + .35, b + .75); bs.rotation_euler = (.1, .12 + 1.15 * x, .5); bs.location = (1.8 + .0 * x, .4, .05)
    z.cam(0, (-603.0, -8.3, 3.9), (-601.3, 0, 3.8), (-581.5, -7.4, 3.9), (-580.9, 0, 4.1), linse=34, blende=.9, kurve='weich')
    z.cam(a, (-306.8, -9.6, 3.6), (-297.2, 3, 3.6), (-304.6, -8.6, 3.4), (-297.2, 3, 3.5), linse=25)
    z.cam(b, (.9, -7.6, 4.3), (.5, 2, 3.6), (.8, -6.6, 4.2), (.5, 2, 3.7), linse=25)
    z.cam(c, (.2, -1.4, 2.1), (gv.x, gv.y, .95), (.35, -.5, 1.9), (gv.x, gv.y, .95), linse=36, blende=.6)
    z.cam(e, (-2.3, -3.0, 3.0), (gv.x + 1.15, gv.y - .5, 1.95), (-1.9, -2.2, 2.8), (gv.x + 1.05, gv.y - .4, 1.9), linse=32, blende=1.0)
    return pose


@szene(44)
def s44(z):
    a = z.s[1]; kasten('Br', (30, .4, 20), 0, ort=(0, .3, 5), mats=[K.holz('Bretter', (.070, .034, .018), (.16, .080, .040), rau=.7, richtung=(4, 4, .45))]); ze, tx = zettel(['1. Ida finden', '2. Öl finden', '3. nicht auffallen'], (0, 0, 5), 5.6, 4.4, (0, .04, 0), F_HAND, .68, abstand=1.75); kugel('Nagel2', .09, ort=(0, -.1, 7.0), mats=[messing()]); licht('POINT', (2.6, -2.6, 6.8), 130, (1, .68, .36), .3); licht('AREA', (-4, -4, 8), 120, (.45, .62, 1), 3, ziel=(0, 0, 5)); TI = mat('Kreide', (.75, .09, .04), rau=.8)
    with Ort((500, 0, 0)): K.flur(licht_staerke=1.2); L = None
    n = nilo(); ti = [Tier('katze', 1.0, saat=2), Tier('fuchs', 1.15, saat=3), Tier('katze', .8, saat=5), Wolf()]; kr = [Kraehe(.9) for _ in range(5)]; b = Besetzung(('staunt', 'mund_zu', 'zeigt', 'steht'), 8, 51); U = []
    for i in range(12): s = -1 if i % 2 else 1; p = (500 + s * 4.9, 6 + i * 2.6); U.append((b.stelle(i, (*p, 0), 0), p))
    ma = Maus(.6); licht3((500, 20, 4), .7, .0, abstand=9)

    def pose(t):
        y = 30 - 5.0 * (t - a); grund(n, ort=(500, y, 0), drehung=0); lebe(n, t, wind=.25, **n.gehen(t)); schau(n, (500 + 2 * S(t * 1.5), y - 20, 5), .5); n.mimik(bl(n, t, 'genervt' if t > a + 1.1 else 'offen'), 'strich')
        for i, q in enumerate(ti): q.wurzel.location = (500 + (-1.9, 1.6, -.9, .5)[i], y + (5.2, 6.4, 9.4, 17.5)[i], 0); q.geh(t + i * .3, t + i * .3, (2.0, 1.8, 2.2, 1.1)[i]) if False else q.geh(t + i * .3, (2.0, 1.8, 2.2, 1.1)[i]); q.wurzel.rotation_euler = (0, 0, .05 * S(t + i))
        for i, q in enumerate(kr): q.flieg(t, 2.8, i * .37); q.wurzel.location = (500 - 2.6 + i * 1.3, y + 6 + (i % 2) * 2, 7.0 + .4 * S(t * 3 + i) + .5 * (i % 3))
        ma.wurzel.location = (500.9, y + 2.9, 0); ma.lauf(t)
        for e, p in U: e.rotation_euler = (0, 0, zu(p, (500, y)))
    z.cam(0, (-.9, -7.6, 5.5), (.1, 0, 5.1), (-.3, -6.2, 5.2), (.1, 0, 4.9), linse=38, blende=.6)
    z.cam(a, 0, 0, linse=25, bahn=lambda x, t: ((500 - 1.5 + .8 * x, 30 - 5.0 * (t - a) - 9.5 + .8 * x, 3.4), (500.2, 30 - 5.0 * (t - a) + 6, 4.6), 0))
    return pose


@szene(45)
def s45(z):
    D.hof(False, 'hell'); a = z.s[1]; w = Tier('baer', 1.12, saat=3); n = nilo(); k = Figur('Baerenkind', 'leuchtfeuer', haar=('stachel', (.12, .05, .02)), saat=81, haut=(.62, .34, .20)); b = Besetzung(('mund_zu', 'staunt', 'zeigt', 'steht'), 8, 61); U = []
    for i in range(18): v = i / 18 * 2 * pi + .15; p = (S(v) * 13.5, C(v) * 12.5 + 2); U.append((b.stelle(i, (*p, 0), zu(p, (0, 2))), v))
    U = [u for u in U if not (2.5 < u[1] < 3.9) or u[0].__setattr__('location', (0, 0, -90))]; licht('AREA', (9, -14, 15), 4200, (1, .76, .50), 8, ziel=(0, 3, 3)); licht3((0, 0, 4), .6, .2); rs = E.druckring((0, 5, .1), a + .32, 9, .6, (1, .8, .55), 1.6)

    def pose(t):
        w.wurzel.rotation_euler = (0, 0, 0)
        if t < a: h = weich(t, .5, 1.3); w.wurzel.location = (0, 7.5, 0); w.steh(t, .15 + .8 * h, kopf=(.25 * h, 0, 0)); w.leib.rotation_euler = (-1.0 * h, 0, 0); w.leib.location.z = w.hoehe + 2.6 * h; w._bein(0, -1.3 * h, .9 * h); w._bein(1, -1.5 * h + .2 * S(t * 6) * h, .8 * h); grund(n, ort=(-2.4, -.6, 0), drehung=pi - .25)
        else: w.wurzel.location = (0, 5.0, 0); w.wurzel.rotation_euler = (0, 0, -pi / 2 + .25); w.ruecken(raus(t, a, a + .4), t, 1.0); grund(n, ort=(-.6, .9, 0), drehung=pi - .25)
        lebe(n, t, wind=.15, **P['locker'])
        if t > a: q = .35 * S(t * 11); greif(n, 'R', (.35 + q, 2.6, 3.2 + .1 * C(t * 11)), x=weich(t, a + .35, a + .75)); schau(n, (0, 6, 3.5), .6); n.mimik('genervt' if t < a + 1.2 else 'froh', 'strich' if t < a + 1.2 else 'laecheln')
        else: schau(n, (0, 7, 8.5), .8); n.mimik('offen', 'strich')
        K0 = (7.2, 6.5) if t < a else (6.2, -.8); grund(k, ort=(*K0, 0), drehung=zu(K0, (0, 4))); lebe(k, t, **(P['zeigt'] if t < a + .2 else P['zuckt'])); k.mimik('wuetend' if t < a + .2 else 'schock', 'grins' if t < a + .2 else 'o'); rs(t)
    z.cam(0, (2.6, -11.0, 1.5), (-.6, 6, 5.6), (2.1, -9.6, 1.4), (-.6, 6, 6.0), linse=23, rolle=.05)
    licht('AREA', (-7, 17, 13), 3600, (1, .80, .56), 7, ziel=(0, 2, 3)); z.cam(a, (1.8, 14.6, 10.2), (.1, 2.4, 2.9), (1.2, 13.2, 9.6), (.1, 2.4, 3.0), linse=30)
    return pose


def broetchen(eltern=None): e = leer('Br', eltern); kugel('BrK', .30, eltern=e, skal=(1.25, .9, .7), n=18, mats=[mat('Broetchen', (.72, .36, .10), rau=.6, fleck=.4, korngroesse=5)]); [rohr('BrS', [(-.16 + i * .16, -.16, .17), (-.10 + i * .16, .0, .21), (-.04 + i * .16, .16, .17)], .018, eltern=e, mats=[mat('BrSchnitt', (.92, .72, .40), rau=.8)]) for i in range(3)]; return e
def becher(eltern=None): e = leer('Be', eltern); walze('BeK', .24, .50, rund=.05, n=24, eltern=e, ort=(0, 0, .25), mats=[mat('BecherW', (.85, .82, .74), rau=.3, lack=.6)]); walze('BeT', .20, .02, n=24, eltern=e, ort=(0, 0, .50), mats=[mat('Kakao', (.12, .045, .015), rau=.2)]); ring('BeH', .15, .04, n=20, eltern=e, ort=(.32, 0, .26), mats=[mat('BecherW', (.85, .82, .74), rau=.3, lack=.6)]); return e
def marmelade(eltern=None): e = leer('Ma', eltern); walze('MaG', .24, .42, rund=.05, n=22, eltern=e, ort=(0, 0, .21), mats=[mat('MaRot', (.50, .020, .030), rau=.15, lack=.8)]); walze('MaD', .25, .10, rund=.02, n=22, eltern=e, ort=(0, 0, .46), mats=[messing()]); return e
def gabel(eltern=None): e = leer('Ga', eltern); M = mat('Silber', (.75, .78, .82), rau=.2, metall=1); kasten('GaS', (.06, .04, .9), .01, eltern=e, mats=[M]); kasten('GaK', (.22, .04, .08), .01, eltern=e, ort=(0, 0, .46), mats=[M]); [kasten('GaZ', (.03, .03, .26), .01, eltern=e, ort=(x, 0, .62), mats=[M]) for x in (-.09, -.03, .03, .09)]; return e


@szene(46)
def s46(z):
    D.hof(False, 'hell'); a = z.s[1]; n = nilo(); licht('AREA', (9, -14, 15), 4200, (1, .76, .50), 8, ziel=(0, 3, 3)); licht3((0, 0, 4), .7, .2); H = K.holz(); kasten('Bank', (8, 1.6, .3), .08, ort=(0, .9, 1.45), mats=[H]); kasten('BankL', (8, .25, 1.6), .08, ort=(0, 1.75, 2.9), dreh=(-.12, 0, 0), mats=[H]); [kasten('BankB', (.35, 1.4, 1.4), .06, ort=(x, .9, .7), mats=[eisen()]) for x in (-3.4, 3.4)]
    rnd = random.Random(9); kr = [Kraehe(rnd.uniform(.8, 1.15)) for _ in range(54)]; W = [(rnd.uniform(0, 6.28), rnd.uniform(3, 11), rnd.uniform(0, 14), rnd.uniform(.7, 1.3)) for _ in kr]; sitz = [(-3.4, 1.8, 4.0, .3), (-2.3, 1.8, 4.0, .1), (2.6, 1.8, 4.0, -.3), (3.6, 1.8, 4.0, -.2), (-2.9, .7, 1.9, .7), (-4.9, -1.6, .35, 1.0), (4.6, -1.9, .35, -1.0), (-3.0, -3.0, .35, .8)]; brt = broetchen(); bec = becher(); tab = [broetchen(), marmelade(), gabel(), becher()]; fliegt = {8: tab[0], 9: tab[1], 10: tab[2], 11: tab[3]}

    def pose(t):
        if t < a: grund(n, ort=(0, -2.5, 0), drehung=.1); lebe(n, t, wind=.5 + .4 * weich(t, .3, 1.5), **P['locker']); schau(n, (-3, -8, 12), .7); n.mimik('offen', 'o' if t > .6 else 'strich')
        else: grund(n, ort=(0, .55, .05), drehung=0, **P['sitzt']); lebe(n, t); ka = .5 + .5 * S(t * 9); greif(n, 'R', (-1.15, -1.0, 3.62)); greif(n, 'L', (1.0, -1.05, 3.15)); n.mimik(bl(n, t, 'froh' if t > a + 1 else 'offen'), 'laecheln' if ka > .5 else 'strich'); schau(n, (2, -9, 5), .3 * S(t))
        brt.location = (-1.05, -1.38, 3.72); bec.location = (1.0, -1.45, 2.95)
        for o in (brt, bec): o.location.z -= 0 if t >= a else 90
        for i, q in enumerate(kr):
            w, r, h, v = W[i]
            if t >= a and i < 8: p = sitz[i]; q.wurzel.location = p[:3]; q.wurzel.rotation_euler = (0, 0, p[3]); q.gelandet(1, t + i)
            elif t >= a and i in fliegt: j = i - 8; x = raus(t, a + .1 + j * .3, a + 1.5 + j * .3); q.flieg(t, 3.2, j * .3); q.wurzel.location = (misch((-9, 9, -7, 8)[j], (-2.2, 2.3, -1.5, 3.3)[j], x), misch(-9, -2.4 - .3 * j, x), misch(9, 3.6 + .5 * (j % 2), x) + .15 * S(t * 7 + j)); q.wurzel.rotation_euler = (0, 0, zu(q.wurzel.location[:2], (0, .6)))
            else: u = w + t * 1.7 * v; rr = r * (1.25 - .55 * weich(t, 0, a) if t < a else 1.8); q.flieg(t, 3.0 * v, w); q.wurzel.location = (C(u) * rr, -2 + S(u) * rr, (3.2 if t < a else 9) + h * (1 - .45 * weich(t, 0, a)) ); q.wurzel.rotation_euler = (0, 0, u + pi)
        for i, o in fliegt.items(): p = kr[i].wurzel.location; o.location = (p.x, p.y, p.z - .75) if t >= a else (0, 0, -90)
    z.cam(0, (2.2, -11.5, 1.5), (0, -2, 5.6), (1.6, -10.0, 1.6), (0, -2, 5.2), linse=24, rolle=.06)
    z.cam(a, (2.2, -10.4, 3.9), (.1, .5, 3.4), (1.6, -8.8, 3.8), (.1, .5, 3.5), linse=32, blende=1.2)
    return pose


def mittwoch(z):
    r = D.hof(True); n = nilo(); w = Wolf(); k = konrad(); b = Besetzung(('steht', 'mund_zu', 'staunt', 'zeigt'), 8, 71); U = []
    for i in range(20): v = i / 20 * 2 * pi + .1; p = (S(v) * 14, C(v) * 12.5); U.append((b.stelle(i, (*p, 0), zu(p, (0, 0))), v))
    licht('AREA', (-9, -12, 14), 2400, (.62, .78, 1), 7, ziel=(0, 0, 3)); return r, n, w, k, U


@szene(47)
def s47(z):
    r, n, w, k, U = mittwoch(z); a, b = z.bei('Fass'), z.bei('FASS', 1); N0, K0, W0 = (-.8, 5.5), (5.4, -7.2), (-7.4, -4.6); rz = zu(K0, N0); grund(n, ort=(*N0, 0), drehung=zu(N0, (1, -16))); grund(k, ort=(*K0, 0), drehung=rz); licht3((*K0, 4), .9, rz - .3); licht('POINT', (N0[0], N0[1] - 1.3, 2.6), 60, (1, .6, .25), .3); licht3((*N0, 4), .5, .2)
    if b <= a + .1: b = z.sprich - .7
    for e, v in U:
        if 2.6 < v < 3.75: e.location.z = -90

    def pose(t):
        r.pose(t); lebe(n, t, wind=.35, **P['locker']); n.mimik(bl(n, t, 'genervt'), 'strich'); w.wurzel.location = (*W0, 0); w.wurzel.rotation_euler = (0, 0, zu(W0, N0) - .9 * weich(t, b + .1, b + .5)); w.steh(t, .04, kopf=(.15, .42 * weich(t, a + .5, a + .9) * (1 - 2 * weich(t, b + .2, b + .5)), .2), wedeln=.3)
        f = raus(t, a, a + .16) if t < b else .55 + .45 * raus(t, b, b + .14); lebe(k, t, wind=.5, armR=(-1.5 * f, .05, .1), ellR=.4 * (1 - f), armL=(.25, -.45, -.7), ellL=1.2, rumpf=(.16 * f, 0, .10)); k.mimik('wuetend', 'schrei' if a < t < a + .5 or b < t else ('grins' if t < a else 'strich'))
        k.kopf.rotation_euler = (-.12 * f + (.02 * S(t * 40) if t > b else 0), 0, 0)
    z.cam(0, (1.2, -17.0, 7.6), (-.8, 0, 2.9), (.6, -15.2, 6.8), (-.8, 0, 3.0), linse=26)
    z.cam(a - .08, rel(K0, rz, 1.3, -8.6, 4.1), rel(K0, rz, .2, -.2, 4.4), rel(K0, rz, 1.2, -7.6, 4.2), rel(K0, rz, .2, -.2, 4.45), linse=42, blende=.6, w=1.5)
    z.cam(b - .05, rel(K0, rz, .6, -4.8, 4.4), rel(K0, rz, 0, -.2, 4.6), rel(K0, rz, .5, -4.3, 4.45), rel(K0, rz, 0, -.2, 4.65), linse=46, blende=.45, w=2.5)
    return pose


@szene(48)
def s48(z):
    r, n, w, k, U = mittwoch(z); grund(n, ort=(0, 1.0, 0), drehung=0); grund(k, ort=(8.5, 2.5, 0), drehung=zu((8.5, 2.5), (0, 0))); licht3((0, 1, 4), .95, .2); licht('POINT', (1.1, -.4, 2.4), 60, (1, .6, .25), .3); a = z.bei('geschnarcht') - .3; bro = broetchen(); bl_ = kugel('Blase', .5, n=20, mats=[glas('BlaseG', (.7, .85, 1), .25, .02)])
    for e, v in U:
        if 2.4 < v < 3.9: e.location.z = -90

    def pose(t):
        r.pose(t); x = raus(t, .15, .8); w.wurzel.location = (-3.0 + .6 * (1 - x), -1.2, 0); w.wurzel.rotation_euler = (0, 0, pi / 2 + .22); w.lieg(x, t, .03 + .10 * max(0, S(t * 2.4)), wedeln=.15); w.leib.scale = (1 + .025 * S(t * 2.4),) * 3; w.blinzel(1 if t > a - .5 else 0)
        lebe(n, t, **P['locker']); greif(n, 'R', (-.72, -.62, 3.95 + .12 * S(t * 3.2))); q = handort(n, 'R'); bro.location = q + Vector((.16, -.28, .12)); schau(n, (0, -6, 4.4 - 2.2 * weich(t, 1.0, 1.5) * (1 - weich(t, 2.2, 2.7))), .7); n.mimik(bl(n, t, 'genervt' if t < 1.3 else 'offen'), 'strich' if S(t * 9) > 0 else 'laecheln')
        lebe(k, t, wind=.3, **P['zuckt']); k.mimik('schock', 'schrei'); g = .15 + .55 * (.5 + .5 * S(t * 2.4 - 1.2)); bl_.scale = (g,) * 3; bl_.location = (4.35 + g * .4, -1.9 - g * .4, 1.35)
    z.cam(0, (3.4, -11.8, 4.1), (.3, .5, 2.7), (2.4, -10.4, 3.9), (.4, .5, 2.8), linse=30)
    return pose


@szene(49)
def s49(z):
    r, n, w, k, U = mittwoch(z); w.wurzel.location = (-3.0, 7.5, 0); w.wurzel.rotation_euler = (0, 0, pi / 2); grund(k, ort=(.4, -2, 0), drehung=-.12); h, st = streichholz(gr=.95, licht_st=20); halte(k, 'R', h); licht3((.4, -2, 4), .8, .15, kalt=(.5, .7, 1)); tr = Traenen(k, 2); a = z.s[1]; rau = [kugel('Rauch', .12, n=10, mats=[leuchtmat('RauchG', (.35, .42, .5), .5, .35)]) for _ in range(6)]; grund(n, ort=(0, 7.9, 0), drehung=0); aus = a - .45

    def pose(t):
        r.pose(t); w.lieg(1, t, .03); w.blinzel(1); lebe(n, t, **P['locker']); lebe(k, t, wind=.2, haar=.05); greif(k, 'R', (-1.15, -3.5, 3.55)); greif(k, 'L', (.9, -3.3, 2.9)); st((1 if t < aus else 0) * (1 + .3 * S(t * 30)) * raus(t, .1, .25), t); schau(k, (-1.0, -3.9, 4.1) if aus - .1 < t < a + .5 else (.2, -9, 4.4), .6); k.mimik('wuetend' if t < aus - .3 else ('zu' if t > a + 1.6 else 'offen'), spr(k, t, .1, z.bei('hat') - .1, 'strich', 'o') if t < aus - .4 else 'welle'); tr.pose(t, weich(t, a, a + .6)); p = basis_matrix(k.unterarm['R']) @ Vector((0, -.26 - 1.0, -1.04))
        for i, o in enumerate(rau): u = ((t - aus) * .8 - i * .12); o.location = p + Vector((.15 * S(u * 7 + i), 0, 1.6 * max(0, u))); o.scale = (max(.001, min(1, u * 3) * (1 - min(1, max(0, u) / 1.3))) if t > aus else .001,) * 3
    z.cam(0, (1.1, -9.6, 4.2), (.1, -2, 4.0), (.8, -8.4, 4.3), (.1, -2, 4.15), linse=42, blende=.6)
    z.cam(a, (-.7, -6.9, 4.5), (.35, -2, 4.55), (-.5, -6.2, 4.55), (.35, -2, 4.6), linse=46, blende=.45)
    return pose


@szene(50)
def s50(z):
    K.flur(); a = z.s[1]; n = nilo(); grund(n, ort=(0, 20, 0), drehung=0); licht3((0, 20, 4), .95, .1); F = []
    for i, (x, y, rg, h, hr) in enumerate(((-2.7, 20.9, 'fackel', (.36, .17, .09), ('stachel', (.05, .03, .02))), (2.7, 20.8, 'laterne', (1, .62, .44), ('bob', (.72, .48, .20))), (-4.7, 22.6, 'leuchtfeuer', (1, .66, .48), ('zopf', (.5, .12, .04))), (4.7, 22.4, 'kerze', (.62, .34, .20), ('wuschel', (.03, .02, .02))))): f = Figur('Schnupper%d' % i, rg, haar=hr, haut=h, saat=130 + i); grund(f, ort=(x, y, 0), drehung=zu((x, y), (0, 18.9))); F.append(f)
    with Ort((600, 0, 0)):
        W = K.stein('HofStein2', (.050, .078, .105), (.075, .108, .140), (.02, .03, .045), .4); HD = K.holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75)
        for g, o in (((20, 1, 24), (-13.0, 0, 4)), ((20, 1, 24), (13.0, 0, 4)), ((6, .98, 12), (0, 0, 13.2)), ((6, .98, 10), (0, 0, -3.2))): kasten('PW', g, 0, ort=o, mats=[W])
        for g, o in (((6.4, 1.5, .4), (0, -.2, 1.8)), ((6.2, .7, .4), (0, -.3, 7.2)), ((.4, .7, 5.4), (-3, -.3, 4.5)), ((.4, .7, 5.4), (3, -.3, 4.5))): kasten('PF', g, .08, ort=o, mats=[HD])
        kasten('PR', (16, .4, 16), 0, ort=(0, 9, 4), mats=[K.holz()]); [kasten('PRe', (6, 1, .2), .03, ort=(-1, 8.3, z_), mats=[HD]) for z_ in (4, 6.2)]; [kasten('Buch', (.3, .8, 1.1 + .3 * (i % 3)), .03, ort=(-3.6 + i * .42, 8.2, 4.7 + 2.2 * (i % 2)), mats=[mat('Buch%d' % (i % 4), [(.45, .08, .05), (.05, .20, .24), (.50, .32, .08), (.12, .10, .28)][i % 4], rau=.6)]) for i in range(13)]; licht('POINT', (1.5, 3.8, 7.6), 420, (1, .70, .40), .5)
    p = pia(); grund(p, ort=(600, 1.6, 0), drehung=.05); m = Maus(.62); m.wurzel.location = (602.0, -.45, 2.02); m.wurzel.rotation_euler = (0, 0, -.6); kl = klemmbrett(None); halte(p, 'L', kl, (.10, -.55, -1.05), (1.15, 0, 0)); licht('AREA', (594, -12, 11), 1100, (.55, .74, 1), 5, ziel=(600, 1, 4.5)); r = D.Regen((600, -5, 2), (22, 5, 22), 340); D.himmel('sturm')

    def pose(t):
        lebe(n, t, **P['locker']); schau(n, (S(t * 2.3) * 4, 15, 4.6), .7); n.mimik(bl(n, t, 'genervt'), 'welle')
        for i, f in enumerate(F): q = .05 * max(0, S(t * 15 + i)); lebe(f, t, rumpf=(.30 + q, 0, 0), kopf=(-.35 + q, 0, 0), armR=(.35, .25, .4), armL=(.35, -.25, -.4)); f.mimik('froh' if i != 1 else 'zu', 'laecheln' if i % 2 else 'o')
        r.pose(t); lebe(p, t); greif(p, 'L', (600.9, .3, 3.0)); u = t - a; greif(p, 'R', (600.25 + .14 * S(t * 13), -.15, 3.35 + .05 * S(t * 21))); schau(p, (600.7, -.6, 2.6) if u < .9 else (597, -14, 2.2), .8); p.mimik(bl(p, t, 'offen' if u < .9 else 'genervt'), 'strich'); m.pose(t, 0, .2)
    z.cam(0, (.9, 11.8, 4.6), (0, 20, 4.3), (.4, 12.8, 4.5), (0, 20, 4.35), linse=32, blende=.9)
    z.cam(a, (597.2, -12.2, 3.4), (600.2, .5, 4.1), (597.9, -9.8, 3.7), (600.2, .5, 4.2), linse=36)
    return pose
