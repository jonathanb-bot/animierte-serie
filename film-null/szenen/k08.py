"""Szene 8: Die verbotene Wahrheit (801–816)."""
from szenen.werkzeug import *
from szenen.k06 import rotaugen, MI, FI, LW, BEWUSSTLOS, krater, kinderlicht, malzlicht, mixp, gesicht
from engine.basis import verschmelzen

V = Vector
MA_, KA = V((0, -14, 0)), V((0, -23.5, 0))                   # Malzar kniet (Blick −Y), Kael steht (Blick +Y)
STAUB = {806: (0, 0), 807: (0, .17), 808: (.17, .24), 809: (.24, .30), 810: (.30, .33), 811: (.33, .36), 812: (.36, .38), 813: (.38, .44), 814: (.44, .52), 815: (.52, 1.08)}   # Fortschritt der Löschung
KNIET = {**P['kniet'], 'armR': (-.95, .10, .05), 'ellR': .75, 'armL': (-.55, -.25, -.1), 'ellL': .35, 'rumpf': (.30, 0, 0), 'kopf': (.34, 0, 0)}
GEFESSELT = {**P['kniet'], 'armR': (.10, .30, .2), 'ellR': .55, 'armL': (.10, -.30, -.2), 'ellL': .55, 'rumpf': (.04, 0, 0), 'kopf': (-.12, 0, 0)}


class Halle:
    """Thronsaal nach dem Kampf: verstreute Schwerter, feine weiße Risse, Malzar ohne Krone kniet vor Kael, hinten Mira und Finn."""
    def __init__(s, z, hinten=True, staub_=False, ketten=False, n=260, mst=.62, kst=.8, leon_=False, rot=False):
        s.z = z; s.s = W.thronsaal(n); sm = s.s['schwerter']; sm.pose(0, 1, 1, V((0, -42, 4.5)), 3., 15.); sm.fallen(5); [setattr(q[0], 'hide_render', True) for q in sm.o if (q[0].location.y > -30.5 and abs(q[0].location.x) < 13) or min((q[0].location - MI).length, (q[0].location - FI).length) < 3.3]; s.m = rotaugen(Malzar(krone=False)); grund(s.m, ort=MA_, drehung=0, **KNIET); s.k = kael(); grund(s.k, ort=KA, drehung=pi, **P['locker'])
        s.ml = malzlicht(MA_ + V((0, 0, 8)), 0, mst, 14); s.kl = kinderlicht(KA, pi, kst, 4.3); s.kle = [l.data.energy for l in s.kl]; s.mle = [l.data.energy for l in s.ml]
        s.risse = [Risse(o, g, n=5, saat=i + 2, st=1.1, dick=.014, dreh=(0, 0, w)) for i, (o, g, w) in enumerate((((-13, -4, 16), 8, .2), ((14, -12, 21), 9, -.4), ((-16, -34, 12), 7, .9), ((9, -50, 17), 8, .3), ((19, -30, 9), 6, 1.2)))]; [r.pose(1) for r in s.risse]
        s.hint = []
        if hinten:
            a, b = mira(), finn(); grund(a, ort=MI, drehung=pi, **P['locker']); grund(b, ort=FI, drehung=pi, **P['kniet']); rucksack(None, MI + V((1.9, .2, .1)), (.78, .78, .82), .95, (0, 0, .4)); s.hint = [a, b]; kinderlicht(MI, pi, .45); kinderlicht(FI, pi, .4, 2.6)
        if leon_: l = leon(); grund(l, ort=LW, drehung=-pi / 2, **BEWUSSTLOS); l.mimik('zu', 'klein'); krater(); kinderlicht(LW, -pi / 2, .6, 3, 9); lebe(l, 0)
        s.setze = None; s.v = STAUB.get(z.nr, (0, 0))
        if staub_:
            s.setze = wandel(s.m, 'staub', .55, (1, .07, .04), (0, 12.5)); n_ = s.m.augen[0].data.materials[0].node_tree.nodes['staerke']; s.m._auge = lambda x: setattr(n_.outputs[0], 'default_value', min(x, 1.25) * .40)
            for o in s.m.wurzel.children_recursive:        # Saum glutrot statt weiß
                for mt in (o.data.materials if o.type in ('MESH', 'CURVE') else ()):
                    for n in mt.node_tree.nodes:
                        if n.type == 'EMISSION' and abs(n.inputs[1].default_value - 9) < .01 and not n.inputs[1].is_linked: n.inputs[1].default_value = .85
        s.ketten = Ketten() if ketten else None
        s.alarm = [licht('AREA', o, 0, (1, .035, .02), 10, ziel=zi) for o, zi in (((-17, -19, 18), (0, -17, 4)), ((17, -22, 16), (0, -17, 4)), ((0, -36, 20), (0, -23, 3)))] if rot else []
        s.teil = Aufstieg() if staub_ else None

    def pose(s, t, maul=0., augen=1., blickm=True, k_=None, wind=0., kette=1., zug=.5, alarm=1., m_=None, staub_=None, dunkel=1.):
        puls = .55 + .45 * S(2 * pi * (t + .2) * 1.5); rot = bool(s.alarm); s.s['flackern'](t, dunkel * (.45 if rot else 1)); lebe(s.m, t, .25 if rot else .05, **(m_ or {})); s.m.mimik(augen, maul); lebe(s.k, t, wind, **(k_ or {}))
        for l in s.alarm: l.data.energy = 4600 * alarm * (.35 + .65 * puls)
        if rot:
            for l, e in zip(s.ml + s.kl, s.mle + s.kle): l.data.energy = e * (1 - .35 * alarm)
        x = misch(*s.v, t / s.z.d) if staub_ is None else staub_
        if s.setze: s.setze(x); s.teil.pose(t + s.z.nr % 100 * 3.1, x)
        if s.ketten: s.ketten.pose(t, kette, zug)
        for i, f in enumerate(s.hint):
            lebe(f, t, wind * .4, **(dict(armR=(-1.3, .2, .5), armL=(-1.3, -.2, -.5), ellR=1.3, ellL=1.3) if i else dict(armR=(-.9, .2, .5), ellR=1.3, armL=(-.5, -.2, -.3), ellL=.8))); schau(f, MA_ + V((0, 0, 8)), .7); f.mimik(bl(f, t, 'weit'), 'o')

    def koepfe(s, x=1.): schau(s.k, kopfort(s.m), x)


class Ketten:
    """Rote Ketten aus dem Nichts: schießen auf Malzar zu und wickeln sich um seinen Körper."""
    def __init__(s, n=7):
        q = mat('RotKette', (.30, .006, .005), rau=.32, metall=.55, leucht=.42, leuchtfarbe=(1, .02, .01)); rnd = random.Random(5); s.k = []; s.ri = []
        for i in range(n):
            a = 2 * pi * i / n + .35; aus = MA_ + V((S(a) * 21, C(a) * 13 + (3 if C(a) > 0 else 0), 9 + 11 * (i % 3) / 2 + 3 * (i % 2))); aus.y = min(11, aus.y); h = 2.3 + .72 * i; w0 = pi / 2 - a; dr = 1 if i % 2 else -1
            an = MA_ + V((C(w0) * 5, S(w0) * 3.6, h)); s.k.append((Kette(s._f(aus, an, h, w0, dr, 1.05, 0, 0), .52, .125, q, anzahl=36), aus, an, h, w0, dr, .07 * i, i))
            e = leer('KetTor', ort=aus); e.rotation_euler = (MA_ + V((0, 0, h)) - aus).to_track_quat('-Y', 'Z').to_euler(); R = leuchtmat('KetRing', (1, .05, .03), 2.2); D = mat('KetLoch', (.004, 0, 0), rau=1); ring('KeR', 1.5, .07, n=40, eltern=e, mats=[R]); ring('KeR2', 1.9, .025, n=40, eltern=e, mats=[R]); walze('KeL', 1.45, .03, n=32, eltern=e, dreh=(pi / 2, 0, 0), mats=[D]); s.ri.append(e)

    def _f(s, aus, an, h, w0, dr, wind, zit, zieh):
        def f(u):
            g = .50
            if u < g: v = u / g; return aus.lerp(an, v) + V((0, 0, -1.4 * S(pi * v) * (1 - zieh))) + V((zit * S(v * 19), 0, zit * C(v * 23))) * S(pi * v)
            v = (u - g) / (1 - g); w = w0 + dr * 2 * pi * wind * v; r = 1 - .13 * zieh; return MA_ + V((C(w) * 5.0 * r, S(w) * 3.5 * r - .5, h + .6 * v * dr))
        return f

    def pose(s, t, x=1., zug=.5):
        for (k, aus, an, h, w0, dr, ab, i), e in zip(s.k, s.ri):
            y = max(0., min(1., x * 1.5 - ab)) if x < 1 else 1.; k.pose(s._f(aus, an, h, w0, dr, 1.05, .10 * zug * S(t * 31 + i * 2), zug), y); q = min(1, x * 6); e.scale = (q * (1 + .05 * S(t * 9 + i)),) * 3
            for c in e.children: c.hide_render = x <= .005
            if x <= .005: [setattr(o, 'hide_render', True) for o in k.o]


class Aufstieg:
    """Schwarze Partikel mit glühendem Rand steigen von der Auflösungsgrenze auf."""
    def __init__(s, n=210):
        rnd = random.Random(8); A, B_ = mat('PartS', (.010, .008, .014), rau=.4, metall=.4), leuchtmat('PartR', (1, .06, .035), 1.7); s.o = []
        for i in range(n): g = rnd.uniform(.05, .26) * (1 if i % 3 else .55); o = kasten('Part', (g, g * .8, g), 0, mats=[A if i % 3 else B_]); o['beweglich'] = 1; o.visible_shadow = False; s.o.append((o, rnd.uniform(0, 2 * pi), rnd.random() ** .6, rnd.random(), rnd.uniform(.25, .55), rnd.uniform(-4, 4)))

    def pose(s, t, x):
        zg = max(0., min(11., (x * 1.75 - .45) / .75 * 12.5)); viel = min(1, x * 5)
        for i, (o, w, r, p, v, d) in enumerate(s.o):
            q = (t * v + p) % 1; z = zg * (.35 + .65 * ((i * 37 % 100) / 100)) + 15 * q ** 1.3; rr = r * (3.6 - .5 * q) + .9 * q; o.location = MA_ + V((C(w + d * .25 * q) * rr, S(w + d * .25 * q) * rr * .8 - .8, .4 + z)); o.rotation_euler = (d * t, d * t * .7, w); k = S(pi * q) ** .5 if (i % 100) / 100 < viel else 0; o.scale = (max(.0005, k),) * 3; o.hide_render = k <= .01


def sm(z, a, b): return lambda t: weich(t, a, b)


# ------------------------------------------------------------ Visionen (eigene Orte weit weg)
GOLD = (1, .66, .24)


def umriss(ort, gr=1., dreh=pi):
    """Ein Umriss von Kinder-Größe, tiefschwarz vor dem Licht."""
    k = kael(name='Umriss'); k.wurzel.scale = (gr,) * 3; k.faerben(mat('UmrissM', (.0015, .001, .002), rau=1, glanz=0)); grund(k, ort=ort, drehung=dreh, **P['locker']); return k


def vision_welt(O):
    """Eine Welt entsteht: glühende Kugel, Ringe, Brocken, davor ein kleiner Umriss."""
    with Ort(O):
        e, sz = E.energiekugel('Weltkugel', (.55, .90, 1), (.03, .16, .75), 1.15, 11, licht_st=0, ort=(0, 34, 8)); K.staub((0, 30, 8), (90, 50, 50), 500, .06, (1, .86, .60), 2.0, 4, 'VSterne'); rg = [ring('VRing', r, .07 + .05 * (i == 1), n=120, ort=(0, 34, 8), mats=[leuchtmat('VRing', GOLD, 1.9)]) for i, r in enumerate((15, 18.5, 23))]; bo = kasten('VFels', (9, 7, 1.4), .5, ort=(0, 0, -.7), mats=[mat('VFels', (.03, .026, .035), rau=.9, korn=.6)]); u = umriss((0, 0, 0)); rnd = random.Random(3); br = [brocken('VBr', tuple(rnd.uniform(.5, 2.4) for _ in range(3)), saat=i, ort=(C(i * .9) * rnd.uniform(14, 24), 30 + rnd.uniform(-8, 8), 8 + S(i * .9) * rnd.uniform(11, 20)), mats=[mat('VFels2', (.14, .10, .09), rau=.9)]) for i in range(16)]; li = licht('AREA', (0, 20, 10), 9000, (.5, .75, 1), 12, ziel=(0, 0, 3)); licht('AREA', (0, 14, 26), 8000, GOLD, 12, ziel=(0, 30, 8))
    u.grund['ort'] = V(O); br0 = [b.location.copy() for b in br]; mi = V(O) + V((0, 34, 8))
    def pose(t, x):
        sz(misch(.72, 1.02, x)); e.rotation_euler = (.3, 0, t * .5); [setattr(r, 'rotation_euler', (1.2 + .25 * i + .2 * t, .35 * i + .3 * t, .1)) for i, r in enumerate(rg)]
        for b, p in zip(br, br0): b.location = mi + (p - mi) * misch(1.35, .86, x); b.rotation_euler = (t * .5, t * .3 + p.x, 0)
        lebe(u, t, .35, armR=(-1.0, .5, .3), armL=(-1.0, -.5, -.3), ellR=.3, ellL=.3, kopf=(-.15, 0, 0))
    return pose


def vision_regen(O):
    """Licht regnet auf die Menschen."""
    with Ort(O):
        kasten('VBod', (90, 90, 1), 0, ort=(0, 10, -.5), mats=[mat('VBod', (.05, .035, .04), rau=.6)]); pu = Publikum([(-13 + 2.5 * i + .7 * (j % 2), 2.9 * j, 0, 0) for i in range(11) for j in range(6)], ('staunt', 'jubelt', 'steht'), 9, 5); tr = [(walze('VTr', .035, 2.4, r2=.0, n=6, mats=[leuchtmat('VTr', GOLD, 2.6)]), (i * 7.3) % 30 - 15, (i * 4.7) % 20 - 2, (i * .377) % 1) for i in range(130)]
        for i in range(5): K.strahl('vis', (-12 + 6 * i, 14, 30), (-14 + 7 * i, 6, 0), 1.0, 3.6, GOLD, .22)
        licht('AREA', (0, -6, 24), 17000, GOLD, 14, ziel=(0, 7, 2)); licht('AREA', (0, 34, 14), 9000, (1, .5, .25), 16, ziel=(0, 6, 3))
    o0 = V(O)
    def pose(t, x):
        pu.pose(t, .12); [setattr(g, 'location', g.location + o0) for g in pu.g]
        for o, a, b, p in tr: q = (t * 1.1 + p) % 1; o.location = o0 + V((a, b, 27 - 23 * q)); o.scale = (1, 1, 1)
    return pose


def vision_goetter(O):
    """Zwölf kniende Gestalten im Halbkreis, in der Mitte der kleine Umriss im Licht."""
    with Ort(O):
        kasten('VMar', (120, 120, 1), 0, ort=(0, 0, -.5), mats=[mat('VMar', (.10, .075, .07), rau=.22)]); g = Gott(0); [bpy.data.objects.remove(o) for o in list(g.huefte.children) if o.name.startswith(('Schossdecke', 'SchossS'))]; g.pose(**{**P['kniet'], 'rumpf': (.30, 0, 0), 'kopf': (.38, 0, 0), 'armR': (-.9, .1, .1), 'ellR': .8, 'armL': (-.5, -.2, -.1), 'ellL': .4}); bpy.context.view_layer.update(); me = verschmelzen('Knie12', g.wurzel); pl = []
        for i in range(12): a = pi * (i - 5.5) / 11 * .98; pl.append((S(a) * 17, 6 + C(a) * 11, 0, -a, 2.0))
        vielfach('Zwoelf', [(me, None)], pl); stu = [walze('VStu', 4.2 - .9 * i, .5, n=60, ort=(0, 2, .25 + .5 * i), mats=[mat('VStuf', (.30, .22, .14), rau=.4)]) for i in range(3)]; u = umriss((0, 2, 1.5)); K.strahl('vis2', (0, 2, 44), (0, 2, 1.5), 2.2, 3.6, GOLD, .85); licht('AREA', (0, 22, 24), 22000, GOLD, 12, ziel=(0, 4, 2)); licht('AREA', (0, -16, 14), 5200, (.45, .5, 1), 16, ziel=(0, 8, 3)); K.staub((0, 6, 10), (40, 30, 20), 260, .04, GOLD, 2, 6, 'VGold')
    u.grund['ort'] = V(O) + V((0, 2, 1.5))
    def pose(t, x): lebe(u, t, .3)
    return pose


def traum(z, teile):
    """Weicher Lichtschnitt in die Visionen: teile = [(von, bis)]."""
    def n(t):
        f = max([max(0, 1 - abs(t - g) / .09) for ab in teile for g in ab if 0 < g < z.d - .05] or [0]); an = any(a <= t < b for a, b in teile)
        return dict(blitz=.75 * f, gluehen=1.1 if an else .55, toenung=((1, .80, .52), .16) if an else None)
    return n


# ------------------------------------------------------------ 801–805 Die Wahrheit
@szene(801)
def s801(z):
    h = Halle(z); a = z.bei('habt') - .05; b = z.s[1] - .05; c = z.bei('ihre') - .05; v1 = vision_welt((500, 0, 0)); v2 = vision_regen((500, 400, 0)); O1, O2 = V((500, 0, 0)), V((500, 400, 0))
    def pose(t):
        h.pose(t, z.laut(t), .9, m_=dict(kopf=(.34 - .22 * weich(t, 0, a), .02 * S(t * 2), 0))); h.koepfe(.8); h.k.mimik(bl(h.k, t, 'genervt'), 'strich')
        if a - .1 <= t < b + .1: v1(t, rampe(t, a, b))
        if t >= c - .1: v2(t, rampe(t, c, z.d))
    z.nachher = traum(z, [(a, b), (c, z.d)])
    z.cam(0, (-7.5, -29.5, 3.2), (.5, -15.5, 6.6), (-6.6, -28.3, 3.4), (.4, -15.5, 6.8), linse=27)
    z.cam(a, O1 + V((-2.0, -15, 3.2)), O1 + V((0, 20, 6.8)), O1 + V((-1.2, -11.5, 3.6)), O1 + V((0, 20, 7.0)), linse=25)
    z.cam(b, *gesicht(KA, pi, .9, 5.0), *gesicht(KA, pi, .7, 4.4), linse=38, blende=1.5)
    z.cam(c, O2 + V((-3, -12, 7.6)), O2 + V((0, 6, 6.2)), O2 + V((-1, -10.5, 7.8)), O2 + V((0, 6, 7.0)), linse=25); return pose


@szene(802)
def s802(z):
    h = Halle(z); a = z.bei('zwölf') - .30; b = z.bei('und') - .05; c = z.sprich + .05; v = vision_goetter((500, 0, 0)); O = V((500, 0, 0))
    def pose(t):
        x = weich(t, b, z.sprich); h.pose(t, z.laut(t), .9 + .5 * x, m_=dict(kopf=(.14 - .10 * x, 0, 0), rumpf=(.30 - .16 * x, 0, 0), armR=(-.95 - .2 * x, .10 + .25 * x, .05), ellR=.75 - .3 * x)); h.koepfe(.8); h.k.mimik('zu' if c + .55 < t < c + .67 or c + .80 < t < c + .90 else 'genervt', 'strich'); h.k.kopf.rotation_euler.y = .14 * weich(t, c + .3, c + .8)
        if a - .1 <= t < b + .1: v(t, rampe(t, a, b))
    z.nachher = traum(z, [(a, b)])
    z.cam(0, (3.3, -23.2, 7.0), (0, -16.0, 8.3), (2.9, -22.2, 7.3), (0, -16.0, 8.4), linse=34, blende=2.4)
    z.cam(a, O + V((0, -24, 11)), O + V((0, 6, 4.2)), O + V((0, -19, 8.5)), O + V((0, 6, 4.6)), linse=23)
    z.cam(b, (-13.5, -20.5, 4.0), (.4, -18.2, 5.8), (-12.0, -20.5, 4.2), (.4, -18.2, 5.8), linse=27)
    z.cam(c, *gesicht(KA, pi, 0, 4.9), *gesicht(KA, pi, 0, 4.5), linse=39, blende=1.5, w=.3); return pose


@szene(803)
def s803(z):
    h = Halle(z); c = z.sprich + .02
    def pose(t): h.pose(t, 0, 1, m_=dict(kopf=(.06 + .05 * weich(t, c, c + .4), .10 * weich(t, c, c + .4), 0), rumpf=(.16, 0, 0))); h.koepfe(.7); h.k.mimik(bl(h.k, t + .4, 'genervt'), z.mund(t, ruhig=True))
    z.cam(0, *gesicht(KA, pi, -.5, 5.4), *gesicht(KA, pi, -.5, 5.1), linse=37, blende=1.5, w=.3)
    z.cam(c, rel(KA, pi, -1.7, 2.9, 5.0), (-.1, -15.6, 7.9), rel(KA, pi, -1.65, 2.7, 5.0), (-.1, -15.6, 7.9), linse=31, w=.3); return pose


@szene(804)
def s804(z):
    h = Halle(z); b = z.bei('Eure', 1) - .05
    def pose(t): x = weich(t, 0, .8); h.pose(t, z.laut(t) * .8, 1 - .35 * x, m_=dict(kopf=(.10 - .16 * x, .12 * x, 0), rumpf=(.18 - .04 * x, 0, 0))); h.koepfe(.8); y = t > b + .55; h.k.mimik(bl(h.k, t, 'offen' if y else 'genervt'), 'strich' if t < b + 1 else 'klein')
    z.cam(0, (-2.6, -21.6, 7.4), (0, -15.8, 8.6), (-2.1, -20.6, 7.8), (0, -15.8, 8.7), linse=35, blende=2.4)
    z.cam(b, *gesicht(KA, pi, 1.0, 5.6), *gesicht(KA, pi, .6, 4.2), linse=38, blende=1.4, w=.5); return pose


@szene(805)
def s805(z):
    h = Halle(z, kst=.55); k1 = licht('AREA', rel(KA, pi, -4.5, 2.6, 7), 2600, (.80, .74, 1), 1.2, ziel=KA + V((0, 0, 4.6)))
    def pose(t): h.pose(t, 0, .9); h.koepfe(.45); h.k.mimik('ernst', z.mund(t, ruhig=True)); k1.data.energy = 1500 * (.4 + .6 * weich(t, 0, .4))
    z.nachher = lambda t: dict(kontrast=1.14)
    z.cam(0, *gesicht(KA, pi, .35, 4.0), *gesicht(KA, pi, .25, 3.1), linse=40, blende=1.3, w=.3); return pose


# ------------------------------------------------------------ 806–811 Die Löschung
@szene(806)
def s806(z):
    h = Halle(z, ketten=True, rot=True); d = z.d; a, b, c = d * .20, d * .56, d * .76
    def pose(t):
        x = rampe(t, a, b + .15); g = weich(t, b - .15, b + .2); ze = .05 * S(t * 37) * (t > b - .1); h.pose(t, .55 * weich(t, .05, a) * (1 - g) + .9 * g, 1 + .8 * g, kette=x, zug=g, alarm=rampe(t, a - .05, a + .1), wind=.6 * (t > a), m_=mixp(dict(KNIET, rumpf=(.16, 0, 0), kopf=(-.02, 0, 0)), {**GEFESSELT, 'rumpf': (-.06, ze, 0), 'kopf': (-.30, ze, 0)}, g)); h.koepfe(.8); h.k.mimik('ernst' if t < a + .1 else 'weit', 'strich' if t < a + .2 else 'klein')
    z.nachher = lambda t: dict(blitz=.35 * max(0, 1 - abs(t - a) / .08), toenung=((1, .25, .2), .06 if t > a else 0))
    z.cam(0, (1.9, -21.4, 7.9), (0, -15.6, 8.5), (1.7, -20.8, 8.0), (0, -15.6, 8.6), linse=38, blende=2.4)
    z.cam(a, (0, 0, 0), (0, 0, 1), linse=20, w=2, schnell=True, bahn=erschuettert((-10.5, -35.5, 4.6), (.5, -15, 8.6), (-9.0, -33.5, 4.4), (.5, -15, 8.4), a, .5))
    z.cam(b, *gesicht(KA, pi, -.9, 3.9), *gesicht(KA, pi, -.7, 3.5), linse=31, blende=1.5, w=1.5)
    z.cam(c, (4.6, -24.8, 5.2), (0, -14.8, 7.9), (4.0, -23.6, 5.4), (0, -14.8, 8.0), linse=27, w=2.5); return pose


def ringen(t, st=1.): return {**GEFESSELT, 'rumpf': (.05 + .10 * S(t * 5.1) * st, .06 * S(t * 7.3) * st, .14 * S(t * 3.7) * st), 'kopf': (-.20 + .06 * S(t * 8), .10 * S(t * 5.3) * st, .16 * S(t * 4.1) * st), 'armR': (.10 - .35 * max(0, S(t * 6)) * st, .35, .2), 'armL': (.10 - .35 * max(0, S(t * 6 + 2)) * st, -.35, -.2)}


@szene(807)
def s807(z):
    h = Halle(z, staub_=True, ketten=True, rot=True); d = z.d; a = z.s[1] + .30; f = Fenster([('WARNUNG', 1.0, 'titel'), ('VERBOTENE INFORMATION', .58, 'm'), ('WEITERGEGEBEN', .58, 'm'), ('LÖSCHUNG|00 %', .84, 'paar')], 'rot', 6.8); f.wurzel.location = (-6.6, -19.6, 7.6); f.wurzel.rotation_euler = (0, 0, -.22)
    f2 = Fenster([('LÖSCHUNG|00 %', .84, 'paar')], 'rot', 6.2); f2.wurzel.location = (6.3, -15.5, 9.9); f2.wurzel.rotation_euler = (0, 0, .25); f2.wurzel.scale = (.9,) * 3
    def pose(t):
        x = misch(*h.v, t / d); p = '%02d %%' % min(99, round(x * 100)); f.zahl(4, p); f2.zahl(1, p); h.pose(t, .6 + .3 * S(t * 9), 1.5, m_=ringen(t)); h.koepfe(.9); h.k.mimik('weit', 'strich'); f.pose(t, .0, .08, tempo=70, zu=a - .05); f2.pose(t, a - .2, a - .15, tempo=99)
    z.nachher = lambda t: dict(toenung=((1, .25, .2), .05))
    z.cam(0, (-3.4, -33.6, 6.6), (-3.0, -16, 7.3), (-3.4, -32.4, 6.7), (-3.0, -16, 7.3), linse=29)
    z.cam(a, (5.6, -29.5, 3.0), (1.6, -15, 6.3), (5.2, -28.2, 2.7), (1.6, -15, 6.2), linse=27, w=1.5); return pose


@szene(808)
def s808(z):
    h = Halle(z, staub_=True, ketten=True, rot=True); b = z.s[1] - .05
    def pose(t): h.pose(t, max(.15, z.laut(t)), 1.8, zug=.7 + .3 * S(t * 6), m_=ringen(t, 1.5 if t < b else 1.)); h.koepfe(.9); h.k.mimik('weit', 'klein')
    z.nachher = lambda t: dict(toenung=((1, .25, .2), .05))
    z.cam(0, (2.6, -22.0, 6.2), (0, -14.8, 8.6), (2.3, -21.0, 6.4), (0, -14.8, 8.9), linse=30, w=3)
    z.cam(b, rel(KA, pi, 1.9, 4.9, 5.2), (-.2, -14.8, 7.6), rel(KA, pi, 1.7, 4.2, 5.2), (-.2, -14.8, 7.8), linse=29, w=2); return pose


@szene(809)
def s809(z):
    h = Halle(z, staub_=True, ketten=True, rot=True); a = z.bei('deine') - .05; b = z.sprich + .02; c = b + (z.d - b) * .45
    def pose(t):
        x = raus(t, 0, .28); hi = KA + V((.75, 1.75, 5.3)); h.pose(t, .7, 1.6, zug=.8, m_=ringen(t), wind=.35, k_=dict(rumpf=(.06 * x, 0, -.10 * x), beinL=-.18 * x, beinR=.15 * x)); h.koepfe(.7); greif(h.k, 'R', hi, x=x); h.k.hand('R', 'offen'); h.k.mimik('ernst' if t < b + .25 else ('weit' if t < c + .1 else 'schock'), z.mund(t) if t < b else ('strich' if t < c + .15 else 'klein'))
    z.nachher = lambda t: dict(toenung=((1, .25, .2), .05))
    z.cam(0, rel(KA, pi, 1.9, -5.9, 4.4), rel(KA, pi, -.25, 0, 4.6), rel(KA, pi, 1.6, -5.2, 4.5), rel(KA, pi, -.25, 0, 4.7), linse=33, blende=1.8, w=1.5)
    z.cam(a, rel(KA, pi, 2.3, 7.0, 4.2), (0, -15, 7.0), rel(KA, pi, 2.1, 6.0, 4.3), (0, -15, 7.1), linse=25, w=1)
    z.cam(b, (-10.5, -29.5, 3.2), (.2, -17.2, 6.4), (-10.0, -28.8, 3.2), (.2, -17.2, 6.4), linse=25, w=2)
    z.cam(c, *gesicht(KA, pi, .9, 4.3), *gesicht(KA, pi, .7, 3.6), linse=38, blende=1.4, w=1); return pose


@szene(810)
def s810(z):
    h = Halle(z, staub_=True, ketten=True, rot=True); b = z.sprich + .05
    def pose(t):
        x = raus(t, 0, .16); h.pose(t, .9, 1.8, zug=1, m_=ringen(t, 1.5), wind=.4, k_=dict(rumpf=(.16 * x, 0, 0), beinL=-.3 * x, beinR=.25 * x, huefte=(0, 0, -.05 * x))); h.koepfe(.6); [greif(h.k, q, KA + V((v * 1.15, 1.95, 4.7)), x=x) for q, v in (('R', 1), ('L', -1))]; [h.k.hand(q, 'offen') for q in 'RL']; h.k.mimik('schock', z.mund(t, zu='klein', laut_=True))
    z.nachher = lambda t: dict(toenung=((1, .25, .2), .06))
    z.cam(0, rel(KA, pi, .3, -5.0, 4.4), rel(KA, pi, 0, 0, 4.65), rel(KA, pi, .2, -4.2, 4.5), rel(KA, pi, 0, 0, 4.7), linse=28, blende=1.8, w=3)
    z.cam(b, (0, 0, 0), (0, 0, 1), linse=24, w=2, bahn=erschuettert((8.6, -32.5, 4.4), (0, -16.5, 6.6), (8.2, -31.5, 4.4), (0, -16.5, 6.6), b, .5)); return pose


@szene(811)
def s811(z):
    h = Halle(z, staub_=True, ketten=True, rot=True, mst=.5); b = z.d * .70; f = Fenster([('ZUGRIFF', 1.0, 'titel'), ('VERWEIGERT', 1.0, 'titel'), ('EIN HÖHERER', .70, 'm'), ('ADMINISTRATOR', .78, 'm'), ('IST AKTIV', .70, 'm')], 'rot', 7.2); f.wurzel.location = KA + V((-1.7, 4.4, 6.9)); f.wurzel.rotation_euler = (0, 0, -.06); f.wurzel.scale = (.92,) * 3; ro = licht('AREA', KA + V((0, 3.0, 5.6)), 95, (1, .06, .04), 3, ziel=KA + V((0, 0, 4.5)))
    def pose(t):
        h.pose(t, .5, 1.3, zug=.9, m_=ringen(t, .8), wind=.2); h.koepfe(.25); x = 1 - weich(t, .1, .7); greif(h.k, 'R', KA + V((1.1, 1.8, 4.5)), x=x); h.k.hand('R', 'offen' if x > .4 else 'faust'); f.pose(t, .02, .10, tempo=60)
        if t >= b: f.wurzel.location.z = -90
        h.k.mimik('schock' if t < b + .5 else 'weit', 'klein' if t < b + .5 else 'o'); ro.data.energy = 95 * (1 + .3 * S(t * 9))
    z.nachher = lambda t: dict(toenung=((1, .25, .2), .04))
    z.cam(0, KA + V((-2.5, -8.0, 5.9)), KA + V((-.9, 3.4, 6.5)), KA + V((-2.3, -7.3, 6.0)), KA + V((-.9, 3.4, 6.6)), linse=31, w=.6)
    z.cam(b, *gesicht(KA, pi, 0, 3.9), *gesicht(KA, pi, 0, 3.3), linse=38, blende=1.3, w=.6); return pose


@szene(812)
def s812(z):
    h = Halle(z, staub_=True, ketten=True, rot=True); b = z.bei('hat') - .05; hk0 = V((.18, 1.62, 3.9)); hk1 = V((.60, 1.75, 3.50))
    def pose(t):
        hk = hk0 if t < b else hk1; zi = V((.030 * S(t * 47), .018 * S(t * 39 + 1), .030 * S(t * 53 + 2))); x = weich(t, 0, .5); h.pose(t, .35, 1.1, zug=.8, alarm=.7, m_=ringen(t, .6), k_=dict(rumpf=(.05, 0, 0))); greif(h.k, 'R', KA + V((.9, 1.5, 3.5)).lerp(hk, x) + zi, pol=(-1, .2, -.8)); h.k.hand('R', 'offen'); u = h.k.unterarm['R']; schau(h.k, KA + hk + V((0, 0, .5)), .9); h.k.mimik('weit' if t < b + .6 else 'angst', 'klein')
    z.nachher = lambda t: dict(saettigung=.85, toenung=((1, .25, .2), .06))
    z.cam(0, KA + V((-2.9, .1, 5.4)), KA + V((.1, 1.85, 4.2)), KA + V((-2.6, .2, 5.3)), KA + V((.1, 1.85, 4.25)), linse=34, blende=1.8, w=.6)
    z.cam(b, rel(KA, pi, 1.2, -4.4, 4.8), rel(KA, pi, -.05, 0, 4.2), rel(KA, pi, .9, -4.0, 4.8), rel(KA, pi, -.05, 0, 4.25), linse=28, blende=1.3, w=.6, fokus=lambda x, t: (KA + hk1 + V((0, 0, .3))).lerp(KA + V((0, .6, 4.66)), weich(x, .25, .6))); return pose


# ------------------------------------------------------------ 813–816 Abschied
def strecken(h, t, x, auf=0.):
    """Malzar streckt die rechte Hand nach Kael aus."""
    ziel = V((-1.5, -19.6, 5.5 - .3 * auf)) + V((.05 * S(t * 23), 0, .05 * S(t * 29))); greif(h.m, 'R', ziel, x=x, pol=(-.6, .6, -.6)); h.m.hand('R', 'offen')


@szene(813)
def s813(z):
    h = Halle(z, staub_=True, ketten=True, rot=True); a = z.bei('und') - .05; b = z.bei('ganz') + .05; c = max(b + .5, z.sprich - .35); so = [(o, o.location.copy()) for o in h.m.haende['R']['offen']]; rest = E.Teilchen((-1.5, -19.9, 5.4), 70, c, 3.2, 'brocken', groesse=.13, richtung=(0, 0, 1), streu=.9, schwer=-3, dauer=1.8, mats=[mat('PartS', (.010, .008, .014)), leuchtmat('PartR', (1, .06, .035), 1.7)])
    def pose(t):
        h.pose(t, max(.06, z.laut(t) * .6), .95 - .2 * rampe(t, 0, z.d), zug=.5, alarm=.7, m_={**GEFESSELT, 'rumpf': (.26, 0, 0), 'kopf': (-.20, .08, 0)}, k_=dict(rumpf=(.14 * weich(t, a, c), 0, -.08), beinL=-.3 * weich(t, a, c), beinR=.25 * weich(t, a, c))); h.koepfe(.7); strecken(h, t, 1); rest.pose(t)
        x = weich(t, a, c); y = weich(t, c, c + .25); greif(h.k, 'R', (-.9 + .1, -21.0 - .55 * (1 - x), 5.35), x=x); h.k.hand('R', 'faust' if y > .4 else 'offen'); h.k.mimik('weit' if t < c else 'schock', 'klein' if t < c else 'o')
        for o, p in so: u = rampe(t, c - .55 + .08 * so.index((o, p)), c + .05); o.scale = (max(.001, 1 - u),) * 3
    z.nachher = lambda t: dict(saettigung=.9, toenung=((1, .25, .2), .05))
    z.cam(0, rel(KA, pi, 2.2, 1.6, 5.3), (-.5, -16.0, 7.4), rel(KA, pi, 2.0, 1.1, 5.3), (-.5, -16.0, 7.5), linse=27, blende=3)
    z.cam(a, rel(KA, pi, -2.6, -4.7, 4.7), rel(KA, pi, -.2, 0, 4.6), rel(KA, pi, -2.4, -4.3, 4.7), rel(KA, pi, -.2, 0, 4.6), linse=29, blende=1.6)
    z.cam(b, (-8.2, -21.4, 5.6), (-.9, -20.8, 5.6), (-7.4, -21.3, 5.6), (-.9, -20.8, 5.6), linse=33, blende=2.4); return pose


@szene(814)
def s814(z):
    h = Halle(z, staub_=True, ketten=True, rot=True); b = z.bei('Himmel') + .25
    def pose(t): h.pose(t, max(.05, z.laut(t) * .7), 1.25 + .3 * S(t * 5), kette=.45 * (1 - weich(t, 0, z.d)) + .05, zug=0, alarm=.45, m_={**GEFESSELT, 'rumpf': (.20, 0, 0), 'kopf': (-.12 - .14 * weich(t, b - .5, b), .06, 0)}); h.koepfe(.9); h.k.mimik('ernst' if t > b + .3 else 'weit', 'strich')
    z.nachher = lambda t: dict(saettigung=.9)
    z.cam(0, (-2.0, -23.2, 7.4), (.0, -14.9, 8.6), (-1.6, -21.8, 7.8), (.0, -14.9, 8.9), linse=34, blende=2.6, w=.5)
    z.cam(b, *gesicht(KA, pi, 1.0, 4.8), *gesicht(KA, pi, .8, 4.3), linse=38, blende=1.4, w=.4); return pose


SCH = MI + V((-2.1, .95, 0))                                 # hier bleibt der Splitter liegen (neben Miras Schuh)


@szene(815)
def s815(z):
    h = Halle(z, staub_=True, ketten=False, rot=False); d = z.d; a, b = d * .27, d * .48; sp = splitter_krone(None, (0, 0, 0), 2.0); ga = licht('POINT', (0, 0, -90), 26, (.70, .22, 1), .2); mi = h.hint[0]; w1, w2, w3 = b + .50, b + .98, b + 1.26; bo = kinderlicht(SCH, pi, .35, .6, 5)
    def hoch(t):        # fällt, springt zweimal
        if t < w1: return max(0, 1 - ((t - b) / (w1 - b)) ** 2) * 5.0
        for u, v, g in ((w1, w2, 1.25), (w2, w3, .36)):
            if t < v: q = (t - u) / (v - u); return 4 * g * q * (1 - q)
        return 0.
    def pose(t):
        x = .10 * rampe(t, 0, a * .6) + .46 * rampe(t, a * .5, a + .6); h.pose(t, .05, 1.4 * (1 - weich(t, a * .55, a * .95)), staub_=.52 + x, alarm=0, m_={**GEFESSELT, 'rumpf': (.20, 0, 0), 'kopf': (-.26, .06, 0)}, dunkel=.9); schau(h.k, (0, -15, misch(8, 22, weich(t, a - .2, b))), .9); h.k.mimik('weit', 'klein'); q = rampe(t, b, w3 + .25); ru = (1 - q) ** 2; p = SCH + V((1.6 * (1 - q) ** 1.4 * -1, 4.6 * (1 - q) ** 1.4, .12 + hoch(t) if t >= b else -90)); sp.location = p; sp.rotation_euler = (pi / 2 * 1 + 9 * ru, 7 * ru, .7 + 5 * ru); ga.location = p + V((0, -.25, .35))
        lebe(mi, t, 0); mi.mimik('weit', 'o'); schau(mi, SCH if t > w1 else MA_ + V((0, 0, 8)), .8)
    z.cam(0, (-2.9, -21.6, 6.8), (.0, -14.8, 9.0), (-2.5, -20.8, 7.0), (.0, -14.8, 9.6), linse=31, blende=3, w=.5)
    z.cam(a, (3.0, -32.6, 2.4), (.0, -16.5, 8.6), (2.8, -31.6, 2.4), (.0, -16.5, 10.6), linse=23, w=.5)
    z.cam(b, SCH + V((-2.6, -4.2, 1.0)), SCH + V((.25, .5, .85)), SCH + V((-2.1, -3.2, .75)), SCH + V((.30, .2, .42)), linse=33, blende=2.2, w=.4, fokus=SCH); return pose


@szene(816)
def s816(z):
    h = Halle(z, leon_=True, n=420, kst=.9); b = z.sprich * .62
    def pose(t): h.pose(t, 0, 1); h.m.wurzel.location = (0, 0, -90); schau(h.k, (0, -13, 2.2 + 5 * weich(t, .2, 1.4)), .8); h.k.mimik(bl(h.k, t + .3, 'ernst'), z.mund(t, ruhig=True))
    z.nachher = lambda t: dict(saettigung=.85)
    z.cam(0, *gesicht(KA, pi, 1.2, 5.0), *gesicht(KA, pi, 1.0, 4.6), linse=36, blende=1.5, w=.4)
    z.cam(b, (4.5, -47, 27), (0, -19.5, 1), (5.5, -54, 33.5), (0, -20.5, 1), linse=24, w=.3); return pose
