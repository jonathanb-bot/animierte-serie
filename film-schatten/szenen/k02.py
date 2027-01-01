"""Kapitel 2: Die Laterne."""
from szenen.werkzeug import *


def wandschatten(f, y=.06):
    """Flacher Schattenriss einer Figur als eigene Figur (schwarz, platt)."""
    f.faerben(mat('Wandschatten', (.004, .005, .012), rau=1, dunst=False)); f.wurzel.scale = (f.wurzel.scale.x, .03, f.wurzel.scale.z); f.unsichtbar_fuer_schatten(); return f


@szene(11)
def s11(z):
    L, pl = O.halle(lampe=.9); pub = Publikum(pl, ('sitzt', 'sitzt', 'staunt', 'sitzt'), 8, 3, dz=.35, zurueck=.7); a = z.bei('stellst'); b = z.bei('und dein')
    k = Figur('Kind', 'kerze', haar=('wuschel', (.62, .40, .16)), saat=33); k.wurzel.scale = (.86,) * 3; licht3((0, 1, 4), .9, pi); s1_ = wandschatten(Figur('Riss', 'kerze', haar=('wuschel', (.62, .40, .16)), saat=33)); c = Tier('katze', 2.3); licht3((0, -24, 6), .9, pi, abstand=14); dr = E.druckring((0, -27, 3), b + .70, 11, .6, (.55, .75, 1), 3, (0, 0, 0)); licht('AREA', (0, 4, 12), 2400, (1, .82, .55), 4, ziel=(0, -28, 6))

    def pose(t):
        pub.pose(t); y = misch(-17, -1, rampe(t, 0, a + .2)); grund(k, ort=(0 if t < b else -1.5, y if t < b else -12, 0), drehung=pi)
        if t < a + .2: lebe(k, t, wind=.2, **k.gehen(t))
        else: lebe(k, t, wind=.25 if t < b else .1, **P['locker']); schau(k, (0, 20, 9), 1); greif(k, 'R', rel((0, -1, 0), pi, -.35, -1.2, 4.55), x=weich(t, a + .25, a + .7) if t < b else 0); k.hand_offen('R', t < b)
        x = weich(t, b + .05, b + .65); auf = weich(t, b + .62, b + .80); g = 1.75 + .55 * x; s1_.pose(ort=(0, -30.1 + 2.6 * x, 1.2), drehung=pi, armR=(0, .3 + 1.5 * x, .2), armL=(0, -.3 - 1.5 * x, -.2)); s1_.wurzel.scale = (g, .03 + .2 * x, g); sicht = t >= b and auf < .5
        for o in s1_.wurzel.children_recursive:
            if o.type in ('MESH', 'CURVE') and 'Offen' not in (o.parent.name if o.parent else '') : o.hide_render = not sicht or (o.parent is not None and o.parent.name.startswith('Offen'))
        h = -60 if auf < .5 else 0; c.wurzel.location = (0, -25.5 + 1.0 * auf, h); c.wurzel.rotation_euler = (0, 0, pi); c.steh(t, .02, wedeln=.5); c.wurzel.scale = (2.3 * raus(t, b + .70, b + .95) + .01,) * 3; dr(t); k.mimik('offen' if t < b + 1.1 else 'froh', 'strich' if t < b + .25 else ('o' if t < b + 1.1 else 'grins'))
        if t >= b: schau(k, (1.5, 6, 4.6), 1 - weich(t, b + .2, b + .55)); k.kopf.rotation_euler.z -= .95 * weich(t, b + .75, b + 1.0)
    z.cam(0, (7.5, -25, 9.5), (-1.5, 6, 5.2), (4.5, -25.5, 7.0), (-.5, 8, 5.8), linse=22, kurve='lin')
    z.cam(a, (-1.9, -9.5, 2.6), (.2, 10, 6.5), (-1.3, -6.4, 3.1), (.2, 10, 6.9), linse=26)
    z.cam(b, (4.8, -3.0, 2.2), (-.3, -26, 6.8), (3.4, -5.2, 2.6), (-.3, -26, 6.6), linse=27)
    return pose


@szene(12)
def s12(z):
    L, pl = O.halle(lampe=.9); w = z.bei('was du'); pub = Publikum(pl, ('staunt', 'sitzt', 'zeigt', 'sitzt'), 8, 4, dz=.35, zurueck=.7); a = z.s[1]; licht3((0, 0, 4), 1.1, pi * .9, abstand=12); F = []
    for i, (art, x, y, g, rg, hr) in enumerate((('katze', -5.2, -3.5, 1.1, 'laterne', ('bob', (.55, .30, .10))), ('fuchs', -.4, -1.5, 1.55, 'fackel', ('zopf', (.35, .07, .03))), ('pferd', 6.0, -2.5, .95, 'leuchtfeuer', ('wuschel', (.012, .010, .012))))):
        k = Figur('Kind%d' % i, rg, haar=hr, saat=40 + i, haut=[(1, .6, .4), (.95, .55, .36), (.24, .11, .06)][i]); k.wurzel.scale = (.86,) * 3; grund(k, ort=(x - 2.2, y - 1.2, 0), drehung=pi * .5 + .5 + pi * .5); tr = Tier(art, g, saat=6 + i); tr.wurzel.location = (x + .6, y + .5, 0); tr.wurzel.rotation_euler = (0, 0, pi - .5); F.append((k, tr))

    def pose(t):
        pub.pose(t, .5 * weich(t, .3, .8), 1.6)
        for i, (k, tr) in enumerate(F):
            x = raus(t, .08 + i * .27, .34 + i * .27); tr.wurzel.scale = ((1.1, 1.55, .95)[i] * max(.001, x) * (1 + feder(t, .30 + i * .27, .1)),) * 3; tr.steh(t + i, .03, wedeln=.6, kopf=(.1 * S(t * 2 + i), 0, 0)); lebe(k, t, **(P['stolz'] if i == 2 and t >= a else P['jubel'] if t > .34 + i * .27 else P['locker'])); k.mimik('froh' if t > .34 + i * .27 else 'offen', 'grins')
        if t >= a:
            q = weich(t, a + .05, a + .5) * (1 - weich(t, w - .55, w - .2)); pf = F[2][1]; pf.leib.rotation_euler = (-.62 * q, 0, 0); pf.leib.location.z += .55 * q; pf._bein(0, misch(.08, -1.1 + .25 * S(t * 9), q), misch(-.10, 1.3, q)); pf._bein(1, misch(.08, -.8 - .25 * S(t * 9), q), misch(-.10, 1.5, q)); pf._bein(2, -.12 + .5 * q, .22); pf._bein(3, -.12 + .5 * q, .22)
            for i in (0, 1): F[i][0].wurzel.location.z = F[i][1].wurzel.location.z = -90
        else:
            for i in (0, 1): F[i][1].wurzel.location.z = 0
    z.cam(0, (-3.5, 12.8, 3.0), (.6, -2, 3.4), (-1.8, 12.0, 3.0), (.8, -2, 3.6), linse=25)
    z.cam(a, (-3.4, 12.5, 1.7), (5.0, -3, 4.9), (-2.0, 11.0, 1.9), (5.2, -3, 5.3), linse=26, rolle=-.04)
    q = (3.8, -3.7, 0); z.cam(w, rel(q, pi + .5, .9, -6.2, 4.0), rel(q, pi + .5, .55, 0, 4.1), rel(q, pi + .5, .6, -5.0, 4.0), rel(q, pi + .5, .45, 0, 4.1), linse=34, blende=1.2)
    return pose


@szene(13)
def s13(z):
    DUNST.update(farbe=(.012, .022, .06), dichte=.02, start=14); R = ['kerze', 'laterne', 'fackel', 'leuchtfeuer', 'stern']; A = [None, ('katze', 1.3), ('fuchs', 1.35), ('pferd', .92), ('wolf', .92)]; F = []; farb = [(1, .62, .25), (.25, 1, .72), (1, .30, .08), (.62, .30, 1), (1, .72, .20)]
    for i, r in enumerate(R):
        x0 = i * 60; walze('Podest', 5.2 + i * .6, .8, rund=.08, n=70, ort=(x0, 0, -.4), mats=[K.fliesen('PodF', (.012, .030, .050), (.060, .10, .14), 2)]); ring('PodR', 5.2 + i * .6, .09, n=80, ort=(x0, 0, 0), dreh=(pi / 2, 0, 0), mats=[messing()]); k = Figur('R%d' % i, r, haar=[('wuschel', (.35, .18, .08)), ('bob', (.55, .30, .10)), ('zopf', (.35, .07, .03)), ('lang', (.05, .025, .015)), ('stachel', (.10, .05, .03))][i], saat=50 + i, haut=[(1, .6, .4), (.42, .2, .11), (.95, .55, .36), (1, .66, .48), (.24, .11, .06)][i]); grund(k, ort=(x0, -.8, 0), **(P['stolz'] if i > 2 else P['locker']))
        m, st = leuchtregler('Sy%d' % i, farb[i], 1.3); sy = symbol(r, (x0, 7, 11.6 + i * .15), 3.5 + i * .55, m); licht('AREA', (x0, 5, 6), 900 + 900 * i, farb[i], 5, ziel=(x0, 0, 3)); licht3((x0, 0, 4), .6, 0)
        tr = None
        if A[i]: tr = Tier(A[i][0], A[i][1], saat=3 + i); tr.wurzel.location = (x0 + (2.6, 2.7, 3.1, 4.0, 5.0)[i], (0, -.6, .2, 1.6, 2.0)[i], 0); tr.wurzel.rotation_euler = (0, 0, -.45)
        F.append((k, tr, sy, 3.5 + i * .55, A[i][1] if tr else 1))

    def pose(t):
        for i, (k, tr, sy, g, tg) in enumerate(F):
            u = t - z.s[i]; lebe(k, t, wind=.15 + .12 * i); k.mimik('offen' if i < 4 else 'wuetend', ['schief', 'laecheln', 'laecheln', 'grins', 'grins'][i]); sy.scale = (g * (.7 + .3 * raus(u, 0, .25)),) * 3; sy.rotation_euler = (0, .25 * (1 - raus(u, 0, .35)), 0)
            if tr: tr.steh(t, .05 if i < 4 else .35 * weich(u, .2, .5), wedeln=.4); tr.wurzel.scale = (tg * (.02 + .98 * raus(u, .02, .24) + feder(u, .2, .06, 4)),) * 3
    for i in range(5): z.cam(z.s[i], (i * 60 - .8 + .3 * i, -14.6 - i * .55, 3.0 - .3 * i), (i * 60 + .5 + .2 * i, 2, 5.6 + .1 * i), (i * 60 - .6 + .3 * i, -13.0 - i * .55, 2.9 - .3 * i), (i * 60 + .5 + .2 * i, 2, 5.7 + .1 * i), linse=29, kurve='raus')
    return pose


@szene(14)
def s14(z):
    PA = papier(); H = K.holz(); kasten('Tisch', (40, 30, .5), 0, ort=(0, 0, -.9), mats=[H]); D = mat('Einband', (.030, .055, .16), rau=.6, korn=.4, korngroesse=12); b = z.bei('Aber'); TI = tusche(); kasten('Deckel', (16.4, 10.6, .25), .1, ort=(0, 0, -.45), mats=[D])
    for s in (-1, 1):
        bm = bmesh.new(); n = 24; G = [[bm.verts.new((s * (.05 + 7.7 * i / n), y, .10 + .75 * math.exp(-i / n * 4.5) * S(pi * min(1, i / n * 3 + .18)))) for y in (-5, 5)] for i in range(n + 1)]
        for A_, B_ in zip(G, G[1:]): bm.faces.new((A_[0], B_[0], B_[1], A_[1]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = objekt('Seite', B._fertig(bm, 'Seite'), mats=[PA]); kasten('Block', (7.7, 10, .3), .03, ort=(s * 3.9, 0, -.2), mats=[mat('Block', (.62, .55, .42), rau=.9)])
    for i, (tx, g, y) in enumerate((('Die Nacht', 1.05, 3.1), ('Ganz oben, über allen Sternen,', .44, 1.5), ('wohnt einer, der hat', .44, .75), ('den größten Schatten der Welt.', .44, .0), ('Wenn er die Augen zumacht,', .44, -1.1), ('wird es dunkel.', .44, -1.85))): schrift(tx, g, F_SERIF, .004, ort=(-4.2, y, .22 if i else .24), mats=[TI])
    bg = kasten('Bild', (6.3, 8.2, .04), 0, ort=(4.3, 0, .17), mats=[leuchtmat('BuchNacht', (.035, .075, .26), 1.0)]); rnd = random.Random(6); SM = leuchtmat('BuchStern', (1, .86, .52), 2.4)
    for i in range(70): x, y = rnd.uniform(1.4, 7.2), rnd.uniform(-3.8, 3.9); g = rnd.choice((.04, .05, .07, .12)); o = flaeche('St', [(S(k * pi / 4) * (g if k % 2 == 0 else g * .35), C(k * pi / 4) * (g if k % 2 == 0 else g * .35)) for k in range(8)], 0, ort=(x, y, .20), dreh=(-pi / 2, 0, 0), mats=[SM])
    ring('Mond', .9, .02, n=40, ort=(6.1, 2.7, .2), dreh=(pi / 2, 0, 0), mats=[SM]); kugel('MondF', .82, ort=(6.1, 2.7, .19), skal=(1, 1, .02), mats=[SM])
    hg = flaeche('Hügel', [(-3.15, -1.2), (-2, -.6), (-.6, -.9), (.9, -.35), (2.2, -.8), (3.15, -.5), (3.15, -1.2)][::1], 0, ort=(4.3, -2.9, .21), dreh=(-pi / 2, 0, 0), mats=[leuchtmat('BuchH', (.010, .020, .07), 1)]); j = nachtfigur(Figur('Nachtjunge', 'kerze', haar=('wuschel', (.2, .1, .1)), saat=1)); e = leer('J', ort=(4.55, -2.9, .30)); e.rotation_euler = (-pi / 2, 0, 0); j.wurzel.parent = e; j.wurzel.scale = (.84, .05, .84); hl = ring('Saum', 1, .01, ort=(0, 0, -50))
    licht('AREA', (-9, -5, 10), 900, (1, .74, .42), 3, ziel=(0, 0, 0)); licht('AREA', (8, 8, 12), 380, (.5, .66, 1), 5, ziel=(0, 0, 0)); la = GrosseLaterne((-10.5, 5.5, -.65), 1.3, licht_st=160)

    def pose(t):
        la.glut(1, t); j.pose(ort=(0, 0, 0), drehung=pi * 0, armR=(0, 2.25 + (.30 * S((t - b) * 9) if t > b + .5 else .10 * S(t * 2)), .1), armL=(0, -.5, -.3)); j.wurzel.rotation_euler = (pi * 0, 0, 0); nacht_blinzel(j, 1 if abs(t - b - 1.2) < .09 or abs(t - z.d + .55) < .08 else 0)
    z.cam(0, (-3.4, -14.0, 11.0), (-.6, -.3, 0), (-.6, -12.0, 10.6), (.6, -.2, 0), linse=33, blende=.7)
    z.cam(b, (4.0, -6.0, 8.0), (4.1, -.4, 0), (4.3, -3.6, 6.3), (4.4, .1, .2), linse=38, blende=.6)
    return pose


@szene(15)
def s15(z):
    H = D.wiese(); a = z.s[1]; i = ida(); i.wurzel.location = (0, 0, H(0, 0)); grund(i, ort=(0, 0, H(0, 0)), drehung=.15); licht3((0, 0, H(0, 0) + 4), .75, .15, warm=(1, .80, .58)); g = Gluehwurm(1.0, 130); zl = a - .55

    def pose(t):
        lebe(i, t, wind=.35, **P['locker']); x = weich(t, a - .35, a + .15); hz = H(0, 0); greif(i, 'R', (-2.35, -1.35, hz + 3.75), x=x); i.hand_offen('R', t > a - .2); v = g.pose(t, 1); q = rampe(t, .1, zl + .5); w = 2.9 - 5.0 * q; p0 = Vector((2.7 * S(w), -2.3 * C(w) - .2, hz + 5.7 - 1.0 * S(q * pi * 1.5))); p1 = Vector((-2.25, -1.50, hz + 4.55)); g.wurzel.location = p0.lerp(p1, weich(t, zl, a + .35)) + v * (1 if t < a else .3); g.setze(3.2)
        schau(i, g.wurzel.location, (.25 + .55 * weich(t, .5, 1.0)), grenze=.8); i.mimik('offen' if t < .3 else bl(i, t, 'offen' if t < a + .8 else 'froh'), 'laecheln')
    z.cam(0, (-3.4, -11.5, H(0, 0) + 2.0), (.1, 0, H(0, 0) + 4.0), (-2.4, -10.2, H(0, 0) + 2.4), (.0, 0, H(0, 0) + 4.1), linse=34, blende=.7)
    z.cam(a, (-.7, -8.2, H(0, 0) + 4.3), (-1.0, -.6, H(0, 0) + 4.45), (-.9, -7.2, H(0, 0) + 4.4), (-1.05, -.6, H(0, 0) + 4.5), linse=44, blende=.5)
    return pose


@szene(16)
def s16(z):
    H = D.wiese(); a = z.s[1]; hz = H(0, 0); i = ida(); grund(i, ort=(-1.1, 0, hz), drehung=pi * .86); licht3((0, 0, hz + 4), .45, pi * .9); g = Gluehwurm(1.0, 60); so = licht('POINT', (0, 6, hz + 9), 0, (1, .50, .10), 2.0); so2 = licht('AREA', (0, 14, hz + 26), 0, (1, .48, .08), 30, ziel=(0, 10, 0)); b = z.bei('leuchtet'); c = max(b - .35, a + 1.3)
    m, st = leuchtregler('Funkel', (1, .66, .20), 0); rnd = random.Random(5); fl = []
    for k in range(90): o = kugel('Fk', rnd.uniform(.05, .11), ort=(rnd.uniform(-18, 18), rnd.uniform(-4, 30), hz + rnd.uniform(.5, 8)), n=8, mats=[m]); fl.append((o, o.location.copy(), rnd.random()))

    def pose(t):
        x = weich(t, a + .25, a + 1.25); h = 7.5 * weich(t, a - .1, a + 1.5); v = g.pose(t, 1 + 2.5 * x); g.setze(3.0 + 1.5 * x); g.wurzel.location = Vector((.3, 2 + h * .35, hz + 4.9 + h)) + v; g.wurzel.scale = (1 + 1.2 * x,) * 3; nah = .07 if t >= c else 1; so.data.energy = 32000 * x * nah; so.location = (0, 6, hz + 6 + h); so2.data.energy = 130000 * x * nah; st(3.2 * x); lebe(i, t, wind=.3 + .3 * x, **P['locker']); greif(i, 'R', (-2.0, 1.2, hz + 5.9), x=weich(t, a + .2, a + .8) * (t < c)); schau(i, g.wurzel.location, 1 if t < c else .75)
        for o, p, r in fl: o.hide_render = x < .04; o.scale = (max(.01, x),) * 3; o.location = p + Vector((.4 * S(t * 1.3 + r * 9), .3 * S(t + r * 5), .9 * x + .3 * S(t * 1.7 + r * 7)))
        i.mimik('offen' if t < b + .55 else 'froh', 'laecheln')
    z.cam(0, (4.5, -1.3, hz + 4.9), (.15, 1.1, hz + 4.55), (3.9, -1.0, hz + 4.9), (.15, 1.2, hz + 4.6), linse=34, blende=1.0)
    z.cam(a, (-2.5, -13, hz + 1.6), (0, 6, hz + 6.2), (-1.2, -15.5, hz + 2.4), (0, 8, hz + 9.5), linse=24)
    z.cam(c, (-.1, 6.0, hz + 4.3), (-1.1, 0, hz + 4.55), (-.5, 4.9, hz + 4.4), (-1.1, 0, hz + 4.65), linse=38, blende=.8)
    return pose


@szene(17)
def s17(z):
    a, b = z.s[2], z.bei('kein Zimmer'); D.himmel('nacht'); DUNST.update(dichte=0)
    with Ort((-900, 0, 0)): O.kinderzimmer(); be = bett((0, 0, 0), (.42, .15, .07)); be[2].location.z = 2.35; be[2].scale.z = 2.2; licht('AREA', (0, 7, 7), 420, (.45, .60, 1), 5, ziel=(0, 0, 2)); la = licht('POINT', (-4.5, -2, 5), 260, (1, .62, .32), .5); tisch((5.0, 3.6, 0), 3, 2, 2.2, False); w1 = walze('Glas', .35, .8, n=20, ort=(5.0, 3.6, 2.75), mats=[glas()])
    n = klein(); tp = Tropfen(n); i = ida(False); R = mat('Rahmen', (.10, .045, .02), rau=.6); e = leer('Tuer', ort=(0, -3, 0)); licht3((-900, 0, 3), .5, 0)
    for x in (-2.3, 2.3): kasten('TR', (.5, .5, 8.2), .08, eltern=e, ort=(x, 0, 4.1), mats=[R])
    kasten('TR', (5.1, .5, .5), .08, eltern=e, ort=(0, 0, 8.4), mats=[R]); fl = leer('TF', e, (-2.05, 0, 0)); kasten('TB', (4.1, .22, 8.0), .06, eltern=fl, ort=(2.05, 0, 4.05), mats=[K.holz('HeimHolz', (.15, .070, .030), (.30, .150, .066), rau=.6, richtung=(1.2, 1.2, .35))]); kugel('TK', .18, eltern=fl, ort=(3.7, -.3, 3.9), mats=[messing()]); kasten('Diele', (5.6, 7, .4), .05, ort=(0, -6.3, -.2), mats=[K.holz('Dielen', (.045, .022, .012), (.10, .050, .024), rau=.45, richtung=(2.2, .25, 2))])
    b2, ki, de = bett((1.0, 13, 1.7), (.42, .15, .07), .5, .8); m = bpy.data.materials; nk = klein('NiloS'); nachtfigur(nk, True, 10); wl = licht('AREA', (0, -9, 7), 700, (1, .66, .34), 3, ziel=(0, -3, 4)); el = licht('AREA', (1.5, 1.5, 5.5), 0, (.66, .80, 1), 3, ziel=(-.2, -4.6, 4)); licht('AREA', (-8, 8, 10), 2600, (.50, .66, 1), 6, ziel=(1, 13, 3.5)); licht('AREA', (4, 6, 6), 700, (1, .78, .5), 3, ziel=(1, 13, 4)); rnd = random.Random(3); sch = []
    for k in range(26): o = kugel('Brocken', rnd.uniform(.05, .16), ort=(rnd.uniform(-14, 14), rnd.uniform(4, 34), rnd.uniform(-9, 12)), n=10, mats=[leuchtmat('SternNah', (.75, .88, 1), 8)]); sch.append((o, o.location.copy(), rnd.random()))

    def pose(t):
        n.pose(ort=(-900, -.75, 2.15), drehung=0); n.wurzel.rotation_euler = (-pi / 2 + .22, 0, 0); n.mimik('kneif' if S(t * 3) > -.3 else 'zu', 'welle'); tp.pose((t * .6) % 1); n.kopf.rotation_euler = (0, 0, .25 * S(t * 2.1)); n.atmen(t, 3)
        x = weich(t, a + .05, a + .62); wl.data.energy = 260; el.data.energy = 270 * x if t < b - .35 else 0; fl.rotation_euler = (0, 0, 1.75 * x); lebe(i, t, wind=.12, ort=(-.2, -4.6, 0), drehung=pi, **P['locker']); greif(i, 'R', (1.55 - 1.9 * x, -3.45 + 1.0 * x, 3.1), x=1 - weich(t, a + .50, a + .90)); schau(i, (1, 13, 5), weich(t, a + .45, a + .85)); i.mimik('offen' if t < a + .75 else 'schock', 'strich' if t < a + .6 else 'o')
        if t < z.s[1]: lebe(i, t, ort=(-897.45, 3.35, 0), drehung=-1.2, rumpf=(.36, 0, 0), armR=(-.3, .2, .3), ellR=.6); schau(i, kopfort(n), .5); greif(i, 'L', misch((-898.65, 1.55, 3.2), (-899.22, 2.55 + .10 * S(t * 2.6), 3.46), weich(t, .35, 1.0)), pol=(.5, .4, -1)); i.hand_offen('L', True); i.mimik(bl(i, t), 'traurig')
        else:
            i.hand_offen('L', False)
            if t < a: i.wurzel.location.z = -90
        b2.location = (1.0, 13, 1.7 + .5 * S(t * .9)); b2.rotation_euler = (.10 * S(t * .7), .12 * S(t * .5 + 1), .5 + .1 * t); nk.pose(ort=(1.0, 12.0, 4.55 + .5 * S(t * .9)), drehung=.5 + .1 * t, **HALTUNG['sitzt']); nk.wurzel.scale = (.62,) * 3
        for o, p, r in sch: o.location = p + Vector((S(t * .5 + r * 9), 0, C(t * .4 + r * 7))) * .5
    z.cam(0, (-902.9, -4.4, 6.0), (-899.0, 2.4, 3.5), (-901.9, -2.9, 5.5), (-899.0, 2.5, 3.6), linse=33, blende=.9)
    z.cam(z.s[1], (-897.6, -.6, 6.0), (-900, 2.6, 2.9), (-898.2, -.3, 5.8), (-900, 2.7, 2.9), linse=38, blende=.5)
    z.cam(a, (4.4, 6.5, 4.6), (-.4, -4, 4.3), (3.6, 7.5, 4.6), (-.4, -4, 4.3), linse=32, blende=.9)
    z.cam(b - .35, (-1.9, -9.5, 5.4), (.6, 10, 3.0), (-3.2, -16.5, 7.4), (.6, 12, 2.6), linse=24, kurve='raus')
    return pose


@szene(18)
def s18(z):
    d = D.daecher('nacht'); a, b = z.s[1], z.s[2]; m, st = leuchtregler('Himmelsauge', (.72, .86, 1), 0); A = [auge_am_himmel((x, 260, 92), 46, m) for x in (-72, 72)]; pu = mat('HPupille', (.004, .008, .03), rau=1, dunst=False); P_ = [kugel('HP', 8, eltern=e, ort=(0, -.3, 0), skal=(.032, .004, .05), mats=[pu]) for e in A]
    f = klein(); grund(f, ort=(0, .4, -.15), drehung=0, **P['boden']); licht3((0, 0, 2.5), .65, .2); l = licht('AREA', (0, 120, 90), 0, (.5, .68, 1), 60, ziel=(0, 0, 0))

    def pose(t):
        lebe(f, t, wind=.15, haar=.1); f.mimik(bl(f, t), 'strich' if t < a else 'laecheln'); schau(f, misch((3, -6, 3.2), (.5, -6, 6.5), weich(t, a - .9, a - .3)), .6)
        x = weich(t, b - .15, b + .35) * (1 - S(pi * rampe(t, b + .95, b + 1.25)) * .97); st(2.0 * weich(t, b - .2, b + .3)); l.data.energy = 60000 * x
        for e in A: e.scale = (46, 46, max(.02, 46 * x))
        for o in P_: o.location.x = misch(.30, 0, weich(t, b + .35, b + .75))
    z.cam(0, (-2.6, -6.6, 3.9), (.0, .3, 2.5), (-2.0, -6.0, 3.9), (.0, .3, 2.6), linse=42, blende=.5)
    z.cam(a, (-1.5, -9, 4.5), (.5, 6, 3.2), (-2.0, -24, 10), (.5, 30, 9), linse=28, kurve='rein')
    z.cam(b - .1, (-2.0, -27, 9), (.5, 60, 26), (-2.0, -31, 10), (.5, 60, 31), linse=23, kurve='lin')
    return pose


@szene(19)
def s19(z):
    O.kinderzimmer(); a = z.s[1]; H = K.holz(); kasten('Werkbank', (9, 4, .4), .08, ort=(0, 2, 3.0), mats=[H]); [kasten('WBein', (.5, .5, 3), .06, ort=(x, y, 1.5), mats=[H]) for x in (-4, 4) for y in (.5, 3.5)]; b = z.bei('ein bisschen') - .05; g = GrosseLaterne((1.15, 1.2, 3.2), .92, oel=.0, licht_st=0); g.glut(0); i = ida(False); grund(i, ort=(-.9, 3.9, 0), drehung=.12); licht('POINT', (-3.2, 1.6, 6.8), 420, (1, .68, .36), .3); licht3((0, 2.5, 4.5), .55, 0); kugel('Birne', .26, ort=(-3.2, 1.6, 6.9), mats=[leuchtmat('Werklampe', (1, .7, .36), 12)]); licht('AREA', (0, 7, 7), 260, (.45, .60, 1), 5, ziel=(0, 0, 3))
    Z_ = mat('Werkzeug', (.45, .48, .52), rau=.3, metall=1)
    for k, (x, w) in enumerate(((-2.9, .4), (-2.1, -.3), (3.0, .9))): walze('Dreher', .09, 1.3, n=12, achse='X', ort=(x, .7, 3.3), dreh=(0, 0, w), mats=[Z_]); walze('Griff', .16, .7, n=14, achse='X', ort=(x - .9 * C(w), .7 - .9 * S(w), 3.34), dreh=(0, 0, w), mats=[mat('RadGriff', (.35, .05, .03), rau=.3, lack=.6)])
    hm = leer('Hammer'); walze('HSt', .08, 1.6, n=12, eltern=hm, ort=(0, 0, .5), mats=[mat('HolzHell', (.80, .58, .32), rau=.7)]); kasten('HK', (.9, .34, .34), .06, eltern=hm, ort=(0, 0, 1.3), mats=[Z_]); halte(i, 'R', hm); f = E.Teilchen((.75, .9, 4.7), 18, .55, 5, 'funken', saat=2, groesse=.05, dauer=.6); f2 = E.Teilchen((.75, .9, 4.7), 18, 1.15, 5, 'funken', saat=3, groesse=.05, dauer=.6)
    w = Gluehwurm(1.15, 60); TR = leuchtmat('Lichttropfen', (1, .55, .10), 4); tr = [kugel('LT', .09, skal=(.8, .8, 1.4), n=12, mats=[TR]) for _ in range(5)]; n = klein(); grund(n, ort=(3.9, 3.6, .78), drehung=-.5); kasten('Hocker', (1.9, 1.6, .7), .08, ort=(3.9, 3.6, .42), mats=[H])

    def pose(t):
        lebe(i, t); lebe(n, t, **P['locker'])
        for o in hm.children: o.hide_render = t >= a
        if t < a:
            q = abs(S((t + .05) * pi / .6)); greif(i, 'R', (.05 - .9 * q, 1.75, 4.6 + 1.2 * q)); greif(i, 'L', (.9, 2.4, 3.9)); schau(i, (1.0, 1.1, 4.2), .8); i.mimik(bl(i, t), 'schief'); schau(n, (.6, 1.2, 4.4), 1); n.mimik('offen', 'o'); w.wurzel.location = (0, 0, -50); w.pose(t, 0); g.setze_oel(0); g.offen(0)
        else:
            u = t - a; greif(i, 'R', (-.9, 1.7, 3.55)); greif(i, 'L', (.35, 1.7, 3.55)); schau(i, (1.1, .6, 4.5), .9); i.mimik('froh', 'laecheln'); schau(n, (.6, 1.2, 4.6), 1); n.mimik('froh', 'grins'); v = w.pose(t, 1.3, .06); w.setze(3.2); w.wurzel.location = Vector((.97, .30, 4.95)) + v; g.offen(1); g.setze_oel(.08 + .5 * weich(u, .5, z.d - a)); g.glut(.12 + .40 * weich(u, .6, 2.4), t)
        for k, o in enumerate(tr): u = ((t * 1.1 + k / 5) % 1); o.location = (1.05, .9 * u + .35 * (1 - u), 4.9 - .95 * u * u); o.scale = (1 if t >= a + .2 else .001,) * 3
        f.pose(t); f2.pose(t)
    z.cam(0, (.1, -6.6, 5.7), (1.0, 2.2, 4.2), (-.4, -5.5, 5.4), (.9, 2.2, 4.3), linse=32, blende=.9)
    z.cam(a, (-.2, -4.9, 5.0), (.5, 1.2, 4.4), (.1, -4.3, 4.9), (.9, 1.2, 4.4), linse=34, blende=.7)
    z.cam(b, (.2, -2.6, 4.9), (1.1, 1.0, 4.35), (.55, -2.2, 4.3), (1.12, 1.0, 3.95), linse=36, blende=.8)
    return pose


def ida_nilo(z, abendrot=True):
    k = O.kinderzimmer(); D.himmel('sonne' if abendrot else 'nacht'); i, n = ida(False), klein(laterne=False); licht('AREA', (0, 7.5, 7), 900, (1, .60, .30), 5, ziel=(0, 0, 2.5)); licht3((0, 1, 3.5), .75, 0); return i, n


@szene(20)
def s20(z):
    i, n = ida_nilo(z); g = GrosseLaterne((0, 0, 0), .50, oel=.55, licht_st=34); grund(n, ort=(1.5, 1.2, 0), drehung=-pi / 2 + .45); grund(i, ort=(-1.7, .9, 0), drehung=pi / 2 - .35, **P['kniet']); a = z.bei('hat sie'); e = z.bei('bist')

    def pose(t):
        g.glut(1, t); x = weich(t, .3, 1.2); q = misch((-.1, -.2, 2.25), (.72, .0, 1.95), x); g.wurzel.location = (q[0], q[1], q[2] - .6); lebe(i, t); los = t >= e - .1; i.mimik(bl(i, t), spr(i, t, 0, a, 'laecheln', 'o') if t < a else spr(i, t, e, z.sprich, 'laecheln', 'o')); lebe(n, t, **P['locker'])
        if los: greif(n, 'R', (q[0] + .03, q[1] + .1, q[2] + .6))
        else: greif(i, 'R', (q[0] - .25, q[1] - .1, q[2] + .9)); greif(i, 'L', (q[0] + .15, q[1] + .5, q[2] + .9))
        schau(i, kopfort(n), .9); schau(n, Vector((q[0], q[1], q[2] + .3)).lerp(kopfort(i), weich(t, e - .55, e - .05)), .9); n.mimik(bl(n, t), 'laecheln')
    z.cam(0, (1.0, -7.2, 3.7), (-.1, 1, 2.95), (.6, -6.1, 3.7), (-.1, 1, 3.05), linse=34, blende=.8)
    z.cam(e - .1, (-1.7, -3.1, 4.1), (1.25, 1.2, 3.3), (-1.4, -2.5, 4.05), (1.3, 1.2, 3.38), linse=42, blende=.55)
    return pose


@szene(21)
def s21(z):
    i, n = ida_nilo(z); g = GrosseLaterne((.72, 0, 1.4), .50, oel=.55, licht_st=34); grund(n, ort=(1.5, 1.2, 0), drehung=-pi / 2 + .45); grund(i, ort=(-1.7, .9, 0), drehung=pi / 2 - .35, **P['kniet']); a, b = z.s[1], z.s[2]; c = z.sprich

    def pose(t):
        g.glut(1, t); lebe(n, t, **P['locker']); greif(n, 'R', (.75, .1, 2.55)); lach = weich(t, c - .7, c - .4); schau(n, kopfort(i), .9); lebe(i, t); schau(i, kopfort(n), .9)
        n.mimik('traurig' if False else bl(n, t, 'froh' if lach > .5 else 'offen'), spr(n, t, 0, a - .1, 'traurig', 'o') if t < b else ('grins' if lach > .5 else 'strich'))
        x = weich(t, a + .05, a + .35) * (1 - weich(t, b - .1, b + .2)); greif(i, 'R', (-.62, -.05, 3.05), x=x); i.kopf.rotation_euler.x -= .28 * x; i.kopf.rotation_euler.z -= .35 * x
        i.mimik('froh' if lach > .5 else ('offen' if x < .5 else 'genervt'), 'schief' if x > .5 else (spr(i, t, b, c - .2, 'laecheln', 'o') if lach < .5 else 'grins'))
        if lach > 0: [setattr(f.rumpf, 'rotation_euler', (.10 * S(t * 17) * lach, 0, 0)) for f in (i, n)]
    z.cam(0, (-2.4, -2.4, 3.9), (1.3, 1.2, 3.35), (-2.1, -2.0, 3.9), (1.3, 1.2, 3.4), linse=46, blende=.5)
    z.cam(a, (2.9, -2.6, 4.1), (-1.5, .9, 3.5), (2.6, -2.3, 4.1), (-1.5, .9, 3.5), linse=42, blende=.5)
    z.cam(b + .5, (.8, -7.4, 3.6), (-.1, 1, 3.0), (.5, -6.3, 3.6), (-.1, 1, 3.05), linse=34, blende=.8)
    return pose


@szene(22)
def s22(z):
    a = z.s[1]; T = D.strassenband('sonne'); b = bus((-2.4, 0, 0), pi); i = ida(); hf = leer('IB', b, (3.0, 6.0, 0)); i.wurzel.parent = b; i.wurzel.scale = (.85,) * 3; licht('POINT', (0, 0, 0), 0)
    with Ort((-900, 0, 0)): O.kinderzimmer(); licht3((0, 4, 3.5), .55, pi * .9); licht('AREA', (0, 9.5, 7), 500, (1, .55, .30), 5, ziel=(0, 2, 3))
    n = klein(); grund(n, ort=(-900, 5.0, 0), drehung=pi); D.meer(-30, (.05, .065, .09), 900, mitte=(-900, 480)); T2 = D.leuchtturm((-893, 330, -32), 46, 6, .7); stl = K.strahl('fern', (-893, 329, 18), (-960, 130, 10), 2, 16, (1, .82, .5), .35)

    def pose(t):
        y = 10 + 11 * t; b.location = (-2.4, y, .04 * S(t * 19)); i.pose(drehung=pi / 2, rumpf=(.35, 0, 0), armR=(-2.7, .5 - .4 * S(t * 12), 0), ellR=.25, armL=(-.9, 0, -.3), ellL=.6); i.wurzel.location = (3.1, -3.1, 2.15); i.stoff(t, .2); i.haarwind(.8); i.mimik('froh', 'grins')
        lebe(n, t, **P['locker']); greif(n, 'L', (-901.0, 6.7, 2.9)); greif(n, 'R', (-899.0, 6.7, 2.9)); T2['setze'](.55 + .35 * max(0, S(t * 2.2)) ** 2); schau(n, (-893, 330, 20), .8)
    z.cam(0, 0, 0, linse=30, bahn=lambda x, t: ((-17 + 2 * x, 2 + 11 * t * .75, 5.5), (-3, 13 + 11 * t * .95, 4.6), .0))
    z.cam(a, (-901.9, -1.6, 4.2), (-898.5, 12, 5.1), (-901.2, .2, 4.3), (-898.0, 12, 5.3), linse=27, blende=1.2)
    z.cam(z.bei('bis') - .05, (-901.6, 1.9, 4.75), (-893, 330, 27), (-901.5, 2.5, 4.75), (-893, 330, 23), linse=52, linse2=60)
    return pose


def fenster_nacht(z, licht_=1., regen=False):
    D.himmel('nacht' if not regen else 'sturm'); DUNST.update(dichte=0); k = O.kinderzimmer(); D.meer(-30, (.006, .02, .05), 900, mitte=(0, 480)); T = D.leuchtturm((6, 300, -32), 50, 6.5, 1.0); m, st = leuchtregler('Blinkstern', (1, .84, .52), 0); g = kugel('Blink', 6.5, ort=(6, 292, T['z'] - 32 + 32 - 32 + 32), mats=[m]); g.location.z = T['e'].location.z + T['z']; bl_ = licht('SPOT', (6, 60, 14), 0, (1, .84, .54), 1.0, ziel=(0, 4, 3.2), kegel=.35); n = klein(); return T, st, g, bl_, n


@szene(24)
def s24(z):
    T, st, g, L, n = fenster_nacht(z); a = z.bei('Dreimal'); b = z.s[2]; c = z.s[3]; grund(n, ort=(-.2, 5.2, 0), drehung=pi); be = bett((-5.2, 1.5, 0), (.42, .15, .07)); licht3((0, 4, 3.4), .35, pi * .8); f = licht('AREA', (0, 10.5, 7), 120, (.45, .60, 1), 5, ziel=(0, 3, 3)); v = licht('AREA', (1.5, 8.2, 4.5), 0, (1, .84, .54), 1.6, ziel=(-.2, 5, 3.6))

    def pose(t):
        h = E.idas_zeichen(t, a) + (E.idas_zeichen(t, c - .1) if t > c - .2 else 0); T['setze'](.06 + 1.6 * h); st(20 * h); g.scale = (.05 + h,) * 3; L.data.energy = 9000 * h; v.data.energy = 42 * h
        lebe(n, t, **P['locker']); greif(n, 'L', (-1.2, 6.8, 3.0)); greif(n, 'R', (.9, 6.8, 3.0)); schau(n, (6, 300, 20), .9)
        n.hand_offen('R', t > c + .1)
        if t > c: x = weich(t, c, c + .35); greif(n, 'R', (1.55 + .24 * S((t - c) * 12) * x, 6.0, 4.1), x=x)
        n.mimik('sterne' if h > .5 and b < t < c else (bl(n, t) if t < c + .6 else 'froh'), 'laecheln')
    z.cam(0, (-1.5, -1.8, 4.2), (1.2, 14, 5.5), (-1.1, -.4, 4.3), (1.2, 14, 5.6), linse=29)
    z.cam(a - .15, (.4, 4.4, 5.2), (4.6, 100, 11), (.4, 5.4, 5.3), (4.6, 100, 11.5), linse=46)
    z.cam(b, (.9, 10.3, 3.9), (.10, 5.2, 3.5), (.6, 9.7, 3.9), (.10, 5.2, 3.55), linse=38, blende=.6)
    return pose


@szene(25)
def s25(z):
    T, st, g, L, n = fenster_nacht(z, regen=True); grund(n, ort=(-1.0, 5.2, 0), drehung=pi); licht3((0, 4, 3.4), .55, pi * .8); licht('AREA', (-4, -2, 7), 60, (.45, .60, 1), 4, ziel=(-1, 5, 3)); licht('AREA', (0, 10.5, 7), 170, (.45, .60, 1), 5, ziel=(0, 3, 3)); r = D.Regen((0, 14, -6), (26, 8, 22), 420, laenge=1.6); rnd = random.Random(2); tr = []
    G = mat('Regentropfen', (.5, .65, .8), rau=.05, lack=1)
    for i in range(34): w, q = rnd.uniform(0, 6.28), math.sqrt(rnd.random()) * 2.9; o = kugel('RT', rnd.uniform(.03, .07), ort=(C(w) * q, 7.7, 6 + S(w) * q), skal=(1, .5, 1.5), n=8, mats=[G]); tr.append((o, o.location.copy(), rnd.random()))

    def pose(t):
        T['setze'](.55); st(5); g.scale = (.55,) * 3; L.data.energy = 9000; r.pose(t); lebe(n, t, **P['locker']); greif(n, 'L', (-1.9, 6.8, 3.0)); greif(n, 'R', (-.1, 6.8, 3.0)); schau(n, (6, 300, 16), .9 - .5 * weich(t, 1.5, 2.3)); n.mimik('offen', 'traurig')
        for o, p, q in tr: o.location = p - Vector((0, 0, ((t * (.2 + q * .5) + q) % 1) * .9))
    z.cam(0, (-.4, -2.4, 4.3), (1.0, 14, 5.3), (-.4, -4.6, 4.6), (1.0, 14, 5.0), linse=30, kurve='lin')
    return pose


@szene(26)
def s26(z):
    a = z.s[1]; kasten('T', (30, 20, .4), 0, ort=(0, 0, -.2), mats=[K.holz()]); br, tx = zettel(['Ihre Tochter Ida', 'ist weggelaufen.', '', 'gez. Kap Lumen'], (0, 0, .06), 4.6, 5.6, (-pi / 2, 0, .12), F_SERIF, .58); symbol('leuchtfeuer', (1.45, -1.75, .12), 1.15, mat('Siegel', (.50, .05, .03), rau=.5)).rotation_euler = (-pi / 2, 0, .12); la = GrosseLaterne((-4.6, 2.2, 0), 1.0, oel=.5, licht_st=150); licht('AREA', (5, 4, 7), 260, (.45, .62, 1), 4, ziel=(0, 0, 0))
    D.himmel('nacht'); rnd = random.Random(4); i = ida(False); n = klein('NS'); nachtfigur(n, True, 10); grund(i, ort=(298.6, .2, 0), drehung=-.15 + .5, **P['locker']); grund(n, ort=(301.4, 0, .1), drehung=-.5); licht3((299.4, 0, 4), .8, 0); sch = []
    for k in range(40): o = kugel('SN', rnd.uniform(.04, .13), ort=(300 + rnd.uniform(-14, 14), rnd.uniform(3, 22), rnd.uniform(-6, 13)), n=10, mats=[leuchtmat('SternNah', (.75, .88, 1), 8)]); sch.append((o, o.location.copy(), rnd.random()))
    wm = mat('Nass', (.58, .52, .40), rau=.10, lack=1); tr = kugel('Traenentropfen', .10, n=14, mats=[mat('TropfenG', (.35, .48, .62), rau=.05, lack=1)]); nf = kugel('NasserFleck', 1, n=28, mats=[wm]); nf.location = (.95, .22, .075); nm, wg, ni = E.nachthaut(), z.bei('Aber'), z.bei('Nicht mal')

    def pose(t):
        la.glut(1, t); f = z.bei('weggelaufen'); q = rampe(t, f - .45, f); tr.location = (.95, .22, misch(6, .1, q * q) if 0 < q < 1 else -50); u = .24 * raus(t, f, f + .25); nf.scale = (max(.001, u), max(.001, u * .9), .004); s = .25 * S(t * 1.1); i.grund['ort'] = (298.6, .2, s); n.grund['ort'] = (301.4, 0, .1 + s * 1.2); lebe(i, t, wind=.1, schweben=.35); lebe(n, t, schweben=.5); p = (300.25, -.75, 2.2 + s); greif(i, 'L', (p[0] + .02, p[1] - .10, p[2] + .24)); greif(n, 'R', (p[0] + .20, p[1] + .08, p[2] - .24)); schau(i, kopfort(n), .8 if t > ni else .3); schau(n, kopfort(i), .8); i.mimik(bl(i, t), 'laecheln')
        for o, q, r in sch: o.location = q + Vector((S(t * .5 + r * 9), 0, C(t * .4 + r * 7))) * .5
    z.cam(0, (.9, -5.2, 7.0), (.0, -.1, 0), (.4, -4.2, 5.9), (.1, -.1, 0), linse=36, blende=.6)
    z.cam(wg, (297.6, -9.6, 3.6), (300, 1, 3.3), (298.4, -8.4, 3.6), (300, 1, 3.4), linse=32, blende=.9)
    z.cam(ni, (298.7, -4.6, 2.6), (300.25, -.7, 2.4), (299.0, -4.0, 2.6), (300.25, -.7, 2.4), linse=48, blende=.5)
    return pose


@szene(27)
def s27(z):
    a = z.s[1]; kasten('T', (30, 20, .4), 0, ort=(0, 0, -.2), mats=[K.holz()]); g = GrosseLaterne((0, 0, 0), 1.35, oel=.95, licht_st=170); kasten('Wa', (40, .4, 20), 0, ort=(0, 9, 8), mats=[K.stein()]); tag = licht('AREA', (7, -4, 8), 600, (1, .9, .7), 4, ziel=(0, 0, 1.5)); b = z.bei('neun') - .3; m = z.bei('ankam') - .1; lh = licht('AREA', (396, 12, 9), 500, (1, .84, .55), 4, ziel=(398.5, 0, 4))
    with Ort((400, 0, 0)): T = D.strassenband('sonne'); B_ = bus((-2.4, 26, 0), pi)
    D.himmel('hell'); DUNST.update(dichte=.001); n = nilo(); n.licht.data.energy = 30; grund(n, ort=(398.5, 0, 0), drehung=pi * .93); licht3((398.5, 0, 4), .9, pi * .9)

    def pose(t):
        x = weich(t, .1, a); s = S(t * 16) * .5 + .5; tag.data.energy = 500 * s + 60; tag.data.color = misch((.45, .6, 1), (1, .85, .6), s); g.setze_oel(misch(.95, .17, x) if t < a else .13); g.glut(1 if t < a else .75, t); lebe(n, t, wind=.5, **P['locker']); schau(n, misch((398, 30, 3), (392, 30, 15), weich(t, m + .1, m + .6)), .8); n.mimik('zu' if abs(t - m - .55) < .06 else 'offen', 'strich' if t < m + .5 else 'o'); B_.location.y = 26 + 9 * max(0, t - a) * 1.0
    z.cam(0, (-2.9, -6.0, 2.4), (0, 0, 1.1), (-1.4, -5.0, 1.5), (0, 0, .85), linse=36, blende=.7)
    z.cam(a, (401.6, -6.8, 2.0), (395.5, 20, 7.5), (401.0, -5.6, 2.2), (395.0, 20, 8.2), linse=26)
    O_ = (398.5, 0, 0); z.cam(m, rel(O_, pi * .93, 1.3, -5.6, 3.6), rel(O_, pi * .93, .25, 0, 4.0), rel(O_, pi * .93, .9, -4.7, 3.7), rel(O_, pi * .93, .2, 0, 4.15), linse=36, blende=1.1)
    z.cam(b + .1, (-1.3, -3.9, 1.5), (0, 0, .72), (-1.1, -3.4, 1.35), (0, 0, .70), linse=44, blende=.5)
    return pose
