"""Szene 1: Eine zerstörte Welt. Monster bei (0, 0, 0), Kael sitzt auf dem umgekippten Auto bei SITZ, das Handy bleibt die ganze Szene am rechten Ohr, links sind Chips und der eine Finger."""
from szenen.werkzeug import *

SITZ = Vector((6.1, 62.4, 3.96))      # Oberseite des umgekippten Autos
WEG, HIN = pi - .35, .10              # Kael mit dem Rücken zum Monster (bis 105), ab 106 ihm zugewandt
VOR = Vector((0, 20, 0))              # ab 107 steht das Monster einen Schritt näher, Blick zu Kael
ROT, GLUTROT = (1, .30, .12), (1, .16, .05)
BLICK_KAEL = dict(rumpf=(.34, 0, 0), kopf=(.46, 0, 0))


# ------------------------------------------------------------ Aufbau
def strasse(z, leute=False, wolken=True):
    """Stadt mit allem, was sich ständig bewegt. d['lebt'](t) bewegt Glut und Licht, t einfrieren = Stillstand."""
    w = W.stadt(); d = dict(w=w)
    if leute:
        rnd = random.Random(5); pl = []
        for i in range(150):
            x, y = rnd.uniform(-13, 13), rnd.uniform(-112, -13)
            if all(math.hypot(x - a[0], y - a[1]) > 4.3 for a in pl) and math.hypot(x - 9, y + 34) > 7: pl.append((x, y, .05, rnd.uniform(0, 6.28)))
        d['leute'] = Publikum(pl, ('liegt', 'liegt2', 'liegt', 'liegt2'), 9, 4, 1, art='kaempfer', liegen=True)
        st = schwertnetz('KampfSchwert', 4.0, .40, stahl=mat('KampfStahl', (.55, .55, .60), rau=.22, metall=.9), gold=mat('KampfGold', (.75, .48, .16), rau=.3, metall=1)); M = []
        while len(M) < 46:
            x, y = rnd.uniform(-13.5, 13.5), rnd.uniform(-112, -11)
            if all(math.hypot(x - a[0], y - a[1]) > 1.5 for a in pl) and math.hypot(x + 5.5, y + 54) > 5: M.append(Matrix.Translation((x, y, -.9)) @ Matrix.Rotation(rnd.uniform(0, 6.28), 4, 'Z') @ Matrix.Rotation(rnd.gauss(0, .24), 4, 'X') @ Matrix.Scale(rnd.uniform(.9, 1.3), 4))
        vielfach('KampfSchwerter', [(st, None)], M); d['plaetze'] = pl
        for y in (-95, -64, -34): licht('AREA', (-10, y, 17), 5200, (1, .42, .20), 12, ziel=(1, y + 4, 0)); licht('AREA', (13, y + 14, 12), 3000, (.72, .30, 1), 8, ziel=(-1, y, 0))
    def lebt(t, kam=(0, -60, 8), x=1.): w['glut'].pose(t); w['flackern'](t, x); w['rauch'].pose(kam, 1 if wolken else 0)
    d['lebt'] = lebt; return d


def kael_auto(dreh=HIN, licht_=1., tuete=True):
    """Kael auf dem Auto, Tüte im Schoß, Handy am Ohr. d['pose'](t, …) setzt alles."""
    k = kael(); grund(k, ort=SITZ, drehung=dreh, **P['boden']); tu = chipstuete(None, (0, 0, 0), .95); hy, _ = handy(None, gr=.9, bild='anruf'); L = licht3(SITZ + Vector((0, 0, 3.0)), .62 * licht_, dreh, abstand=7, warm=(1, .56, .30), kalt=(1, .30, .14)); d = dict(k=k, tuete=tu, licht=L, e=[l.data.energy for l in L])
    def hell(x): [setattr(l.data, 'energy', e * x) for l, e in zip(L, d['e'])]
    def pose(t, dr=None, wind=.12, atem=1., links=None, x=1., **p):
        dr = dreh if dr is None else dr; k.grund['drehung'] = dr; lebe(k, t, wind=wind, haar=wind, atem=atem, unruhe=.3, **{**dict(rumpf=(.06, 0, 0), armL=(-.55, -.1, -.05), ellL=1.3), **p}); tu.location = rel(SITZ, dr, .28, -1.06, 1.46); tu.rotation_euler = (-.20, .06, dr)
        if links is not None: greif(k, 'L', links, x=x)
    d.update(pose=pose, hell=hell, hy=hy, rein=lambda dr: rel(SITZ, dr, .42, -1.12, 2.02)); return d


def fingerspitze(k, seite='L'): return basis_matrix(k.unterarm[seite]) @ Vector((-.245 if seite == 'L' else .245, -.10, -1.86))


# Der eine Finger: Hand vor und neben dem Gesicht, Finger zeigt zum Monster hoch
def finger_hoch(kd, dr=HIN, x=1.):
    k = kd['k']; k.hand('L', 'zeige'); greif(k, 'L', rel(SITZ, dr, 1.85, -1.45, 2.85), pol=(.8, .4, -1), x=x)


def monster():
    """Monster mit tieferem, farbigerem Schlund (reinweiß wirkt flach)."""
    m = Monster(4.5); n = next(q for q in bpy.data.materials['MonsterMaul'].node_tree.nodes if q.type == 'EMISSION'); n.inputs['Strength'].default_value = .62; n.inputs['Color'].default_value = (1, .17, .015, 1); return m


def schlund(m): return basis_matrix(m.kopf) @ Vector((0, -1.75, -.42))
def auge(m, i): return basis_matrix(m.augen[i]).translation


def strahl_zu(e, a, b):
    a, b = Vector(a), Vector(b); d = b - a; e.l = d.length; e.wurzel.location = a; e.wurzel.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()


def pranke(m, seite, ziel, pol=None, runden=5):
    """Arm des Monsters zum Ziel (Mitte der Pranke), tastet sich in wenigen Schritten heran."""
    s = -1 if seite == 'R' else 1; Z = Vector(ziel); A, U = m.arm[seite], m.unterarm[seite]; a, b = 2.75, 2.75; q = Z.copy()
    for _ in range(runden):
        v = basis_matrix(m.rumpf).inverted() @ q - Vector((s * 2.9, 0, 3.7)); d = max(1.2, min(a + b - .05, v.length)); e = math.acos(max(-1, min(1, (d * d - a * a - b * b) / (2 * a * b)))); hl = Vector((s * .45, -b * S(e), -a - b * C(e))); u1 = hl.normalized(); el = Vector((0, 0, -a)); w1 = (el - u1 * el.dot(u1)).normalized() if e > .02 else Vector((0, 1, 0)); u2 = v.normalized(); po = Vector(pol or (s * 1.2, .6, .2)); w2 = (po - u2 * po.dot(u2)).normalized()
        M1, M2 = (Matrix((u, w, u.cross(w))).transposed() for u, w in ((u1, w1), (u2, w2))); A.rotation_euler = (M2 @ M1.transposed()).to_euler('XYZ'); U.rotation_euler = (-e, 0, 0); q += Z - basis_matrix(U) @ Vector((0, -.15, -2.9))


class Bruch:
    """Aufgerissene Straße zwischen Monster und Auto. pose(vorn): alles mit y < vorn ist schon aufgebrochen."""
    def __init__(s, w, y0=30., y1=57.):
        rnd = random.Random(8); A = bpy.data.materials['Asphalt']; s.p = []; s.h = []; G, s.glut = leuchtregler('BruchGlut', (1, .16, .02), 1.5)
        bahn = [(1.5 + rnd.uniform(-.7, .7) + (y - y0) * .13, y) for y in range(int(y0) - 4, int(y1) + 1, 2)]; s.gr = []
        for (a, b), (c, d) in zip(bahn, bahn[1:]): wi = rnd.uniform(1.0, 1.9) * (1 if d < y1 - 2 else .5); o = flaeche('BruchG', [(a - wi, b - .1), (a + wi * .8, b - .1), (c + wi, d + .1), (c - wi * .7, d + .1)], 0, ort=(0, 0, .035), dreh=(-pi / 2, 0, 0), mats=[G]); o.scale = (1, 1, -1); s.gr.append((o, d))
        for i in range(74):
            y = rnd.uniform(y0, y1); seite = rnd.choice((-1, 1)); x = 1.5 + (y - y0) * .13 + seite * rnd.uniform(2.1, 5.4); g = rnd.uniform(1.2, 3.0); o = brocken('Scholle', (g, g * rnd.uniform(.7, 1.2), .55), .08, i, .16, mats=[A]); s.p.append((o, Vector((x, y, -1.2)), Vector((x + seite * rnd.uniform(.2, 1.2), y, rnd.uniform(.3, 1.3))), Vector((rnd.uniform(-.3, .3), seite * rnd.uniform(-.95, -.3), rnd.uniform(0, 3)))))
        for h in w['haeuser']:
            x, y = h.location.x, h.location.y
            if 12 < y < 75: s.h.append((h, h.rotation_euler.copy(), math.copysign(rnd.uniform(.10, .30), x), y))

    def pose(s, vorn, zeit=None):
        for o, d in s.gr: o.hide_render = d > vorn
        for o, a, b, r in s.p: x = raus(vorn - a.y, 0, 5); o.hide_render = x <= 0; o.location = a.lerp(b, x) + Vector((0, 0, 2.2 * S(pi * x) * (1 - x))); o.rotation_euler = r * x
        for h, r, k, y in s.h: x = weich(vorn - y * .55 - 12, 0, 38); h.rotation_euler = (r.x + k * .2 * x, r.y + k * x, r.z)


def kaputt(d):
    """Zustand der Straße nach dem Strahl (109–112)."""
    b = Bruch(d['w']); b.pose(99); return b


# ------------------------------------------------------------ 101 Flug durch die brennende Stadt
@szene(101)
def s101(z):
    d = strasse(z, True); m = monster(); T = z.d; a, b = T * .37, T * .66; B_ = Vector((-2.6, -47, 0)); f = kaempfer('Vorn', 2); grund(f, ort=(B_.x, B_.y, .62), drehung=0, **P['liegt']); f.wurzel.rotation_euler = (-pi / 2, 0, 1.25); f.mimik('zu', 'traurig'); sw = objekt('SwVorn', bpy.data.meshes['KampfSchwert'], ort=(-.4, -43.5, -.8), dreh=(.10, .16, .5)); sw.scale = (1.35,) * 3; kante = licht('AREA', (0, 22, 46), 90000, (1, .22, .08), 22, ziel=(0, 0, 30)); vo = licht('AREA', (-16, -36, 9), 21000, (1, .34, .14), 9, ziel=(0, 0, 34))
    def pose(t):
        d['lebt'](t, (0, -80, 6)); hoch = weich(t, a * .55, b + .25); au = [weich(t, b + .12 + .17 * i, b + .26 + .17 * i) for i in range(3)]; sch = .5 + .5 * weich(t, b + .1, b + .5)
        m.pose(t, ort=(0, 0, 0), drehung=0., rumpf=(misch(.95, .04, hoch), 0, .05 * S(t)), kopf=(misch(.55, .34, hoch) - .12 * S(pi * weich(t, b + .5, T)), 0, 0), huefte=(0, 0, misch(-1.1, 0, hoch)), armR=(misch(-.9, -.35, hoch), .25 + .25 * hoch, .15), armL=(misch(-.9, -.35, hoch), -.25 - .25 * hoch, -.15), ellR=misch(.3, .9, hoch), ellL=misch(.3, .9, hoch), maul=.12 + .55 * weich(t, b + .6, T - .1), augen=1.5 * sch)
        for s in 'RL': m.bein[s].rotation_euler = (misch(-.75, 0, hoch), 0, 0); m.knie[s].rotation_euler = (misch(1.25, 0, hoch), 0, 0)
        for i, o in enumerate(m.augen): o.scale = (1.12, 1, max(.02, au[i // 2]) * 1.15)
        d['leute'].pose(t)
    licht('AREA', (7, -112, 13), 6000, (1, .50, .26), 9, ziel=(0, -96, 0)); licht('AREA', (-11, -100, 8), 1800, (.60, .35, 1), 6, ziel=(0, -96, 0))
    def flug(x, t): y = misch(-106, -56, x ** .9); return (1.2 + 2.4 * S(x * 2.4), y, 3.5 + .9 * S(x * 3.0)), (-.5, y + 30, 5.2 + 3.5 * x), .10 * S(x * 4.2)
    z.cam(0, 0, 0, linse=19, bahn=flug, schnell=True)
    z.cam(a, (4.5, -66, 5.2), (0, -12, 17), (3.6, -61, 4.6), (0, -12, 22.5), linse=20)
    z.cam(b, 0, 0, linse=36, linse2=40, bahn=erschuettert((8, -44, 29), (0, -6, 39.8), (4, -36, 30), (0, -6, 39.8), b + .6, .5)); return pose


# ------------------------------------------------------------ 102, 103 Das Monster spricht
@szene(102)
def s102(z):
    d = strasse(z, True); m = monster(); a, b = z.bei('niemand') - .25, z.bei('mir') - .12; f = kaempfer('Letzter', 1); O_ = Vector((-3.5, -41, 0)); sw = objekt('SwBruch', schwertnetz('Stumpf', 1.5, .42, stahl=bpy.data.materials['KampfStahl'], gold=bpy.data.materials['KampfGold'])); licht('AREA', (-16, -36, 9), 24000, (1, .34, .14), 9, ziel=(0, 0, 32)); licht('AREA', (0, 22, 46), 90000, (1, .22, .08), 22, ziel=(0, 0, 30)); licht('AREA', (-8, -48, 6), 420, (1, .62, .40), 3, ziel=O_ + Vector((0, 0, 2.5))); licht('AREA', (1, -34, 8), 900, (1, .25, .08), 3, ziel=O_ + Vector((0, 0, 2.5)))
    def pose(t):
        v = z.laut(t); d['lebt'](t); d['leute'].pose(t); m.pose(t, ort=(0, 0, 0), drehung=.0, rumpf=(.10 + .05 * S(t * 1.3), 0, .07 * S(t * .9)), kopf=(.52 - .10 * v, 0, .16 * S(t * .8 + .4)), maul=.10 + .62 * v, augen=1.4, armR=(-.45, .45, .15), armL=(-.45, -.45, -.15), ellR=.9, ellL=.9)
        u = weich(t, b - .2, b + .55) - weich(t, z.sprich - .15, z.sprich + .1); lebe(f, t, wind=.3, ort=O_, drehung=pi - .55, **{**P['kniet'], 'rumpf': (.75 - .45 * u, .10, 0), 'kopf': (.30 - .65 * u, 0, 0), 'armL': (-.55, -.3, -.3), 'ellL': .3, 'armR': (-1.0, .1, .1), 'ellR': .25}); H = handort(f, 'R'); sw.location = H + Vector((.05, .10, -1.72)); sw.rotation_euler = (0, 0, .6); f.mimik('angst', 'zaehne')
    z.cam(0, (-7, -57, 2.4), (0, 0, 25), (-4.5, -50, 2.8), (0, 0, 27), linse=21)
    z.cam(a, (8, -40, 20), (0, -8, 38.6), (5, -36, 21), (0, -8, 38.8), linse=36)
    z.cam(b, O_ + Vector((-3.6, -9.0, 1.7)), O_ + Vector((1.5, 6, 8.9)), O_ + Vector((-3.0, -8.2, 1.8)), O_ + Vector((1.5, 6, 9.6)), linse=20); return pose


@szene(103)
def s103(z):
    d = strasse(z, True); m = monster(); a, b = z.bei('was') - .1, z.bei('bieten') - .1; licht('AREA', (-16, -36, 9), 24000, (1, .34, .14), 9, ziel=(0, 0, 32)); licht('AREA', (0, 22, 46), 90000, (1, .22, .08), 22, ziel=(0, 0, 30))
    def pose(t):
        v = z.laut(t); d['lebt'](t); d['leute'].pose(t); x = raus(t, a - .15, a + .55) + feder(t, a + .45, .06); m.pose(t, ort=(0, 0, 0), drehung=0., rumpf=(.30 - .42 * x, 0, .05 * S(t)), kopf=(.52 - .02 * x - .1 * v, 0, .2 * S(t * .8) * (1 - x)), maul=.10 + .75 * v, augen=1.5, armR=(-.45 - .55 * x, .45 + .85 * x, .15), armL=(-.45 - .55 * x, -.45 - .85 * x, -.15), ellR=.9 - .35 * x, ellL=.9 - .35 * x)
        if t < a - .02: pranke(m, 'L', Vector((13, -37, 23)) + Vector((-7 * weich(t, 0, a), -2, 1.5 * S(t * 2))), pol=(1.5, .4, .2))
    licht('AREA', (-4, -50, 40), 42000, (1, .50, .34), 14, ziel=(0, -56, 0)); z.cam(0, (-3, -27.5, 37), (1.5, -58, 0), (-2, -28.5, 35), (1.0, -62, 0), linse=21)
    z.cam(a, (0, -64, 3.2), (0, 0, 24.5), (0, -58, 3.4), (0, 0, 26), linse=19)
    z.cam(b, 0, 0, linse=40, bahn=erschuettert((-8, -38, 21), (0, -7, 38.0), (-5.5, -32, 22.5), (0, -7, 38.2), b + .1, .28)); return pose


# ------------------------------------------------------------ 104–106 Die Chipstüte
@szene(104)
def s104(z):
    d = strasse(z); kd = kael_auto(WEG); k = kd['k']; m = monster(); a = z.d * .50; licht('AREA', SITZ + Vector((4.5, 5, 5.5)), 260, (1, .80, .60), 2.5, ziel=rel(SITZ, WEG, .3, -1, 2.0)); licht('AREA', (-14, -36, 24), 16000, (1, .34, .14), 9, ziel=(0, -4, 40)); T_ = rel(SITZ, WEG, .30, -1.1, 1.72)
    def pose(t):
        d['lebt'](t, (9, 76, 6)); r = S(t * 34) * .5 + S(t * 21); H = kd['rein'](WEG) + Vector((.05 * r, .03 * S(t * 27), .05 * S(t * 25) + .10)); kd['pose'](t, links=H); am_ohr(k, kd['hy']); k.mimik('genervt', 'kau'); kd['tuete'].rotation_euler = (-.20 + .025 * r, .06 + .03 * S(t * 29), WEG)
        y = weich(t, a + .22, a + .36); m.pose(t if t < a else a, ort=(0, 0, 0), drehung=0., rumpf=(.1, 0, 0), kopf=(.18, 0, 0), maul=.30 - .2 * y, augen=1.5)
        for i, o in enumerate(m.augen): p = o.children[0]; r_ = (.25, .20, .16)[i // 2]; p.location = (.60 * r_ * y, -r_ * misch(.68, .55, y), 0); o.scale = (1.1, 1, 1.1 * (1 - .35 * y))
    z.cam(0, T_ + Vector((1.6, 3.4, 1.5)), T_, T_ + Vector((1.35, 2.9, 1.3)), T_ + Vector((0, 0, .1)), linse=48, blende=1.2)
    z.cam(a, 0, 0, linse=50, w=.3, bahn=lambda x, t: (auge(m, 1) + Vector((3.2, -13 + x, .8)), auge(m, 1) + Vector((.9, 0, -.1)), 0.)); return pose


@szene(105)
def s105(z):
    d = strasse(z); kd = kael_auto(WEG, 1.05); k = kd['k']; m = monster(); a = z.s[1] - .12; O_ = SITZ; licht('AREA', (18, 44, 30), 62000, (1, .30, .10), 12, ziel=(0, 0, 36))
    def pose(t):
        d['lebt'](t, (9, 76, 6)); y = weich(t, a - .2, z.d); m.pose(t, ort=(0, 0, 0), drehung=.0, rumpf=(.06, 0, .62 * y), kopf=(.15, 0, 1.15 * y), maul=.12 + .2 * y, augen=1.6)
        u = weich(t, a - .25, a + .15); kd['pose'](t, links=kd['rein'](WEG), kopf=(-.02, -.10, .10 - .42 * u)); am_ohr(k, kd['hy']); k.mimik(bl(k, t, 'genervt' if t < a else 'muede'), z.mund(t, ruhig=True))
    z.cam(0, rel(O_, WEG, 2.0, -7.0, 2.7), rel(O_, WEG, -1.7, 0, 5.0), rel(O_, WEG, 1.8, -6.3, 2.8), rel(O_, WEG, -1.6, 0, 4.9), linse=24)
    z.cam(a, (10.3, 68.2, 6.3), (6.9, 58.6, 9.8), (10.0, 67.6, 6.4), (6.8, 58.1, 9.7), linse=22); return pose


@szene(106)
def s106(z):
    d = strasse(z); kd = kael_auto(WEG, 2.2); k = kd['k']; m = monster(); T = z.d; licht('AREA', (18, 50, 26), 42000, (1, .32, .12), 12, ziel=(0, 6, 30)); c = chip(None, gr=.9); ST = E.Rauch([(-9, 6, 3, 16), (9, 10, 3, 15), (0, 14, 2, 14)], 'TrittStaub', farbe=(.10, .05, .04), glut=(.35, .08, .03), deckung=.6)
    def pose(t):
        d['lebt'](t, (-9, 86, 8)); x = weich(t, .05, T * .86); m.pose(t, ort=(0, 7 * x, 0), drehung=pi * x, rumpf=(.10 + .22 * x, 0, .55 * (1 - x) + .12 * S(pi * x)), kopf=(.15 + .25 * x, 0, 1.05 * (1 - x)), maul=.25 + .25 * x, augen=1.7, armR=(-.3, .35, .15), armL=(-.3, -.35, -.15), ellR=.9, ellL=.9)
        for s, p in (('R', 0), ('L', .5)): u = max(0, S(2 * pi * (x * 1.0 + p))) * (0 < x < 1); m.bein[s].rotation_euler = (-.5 * u, 0, 0); m.knie[s].rotation_euler = (.75 * u, 0, 0)
        ST.pose((-9, 86, 8), .9 * weich(t, T * .4, T * .6), .7 + .5 * rampe(t, T * .4, T)); dr = misch(WEG, HIN, weich(t, T * .18, T * .80)); mu = rampe(t, T * .5, T * .8); kd['pose'](t, dr, links=kd['rein'](dr).lerp(rel(SITZ, dr, .25, -.85, 3.0), weich(mu))); am_ohr(k, kd['hy']); c.location = handort(k, 'L') + Vector((0, 0, .5)); c.hide_render = mu <= .05 or mu >= 1; k.mimik('genervt', 'kau' if int(t * 5) % 2 else 'kau2')
    def b(x, t): w = wackel(t, T * .42, .22) + wackel(t, T * .80, .34); return Vector((misch(-7.5, -6.5, x), misch(84, 81.5, x), 7.6)) + w, Vector((1.8, 30, 17.0)) + w * .5, 0.
    z.cam(0, 0, 0, linse=21, bahn=b); return pose


# ------------------------------------------------------------ 107 Du wagst es?!
@szene(107)
def s107(z):
    d = strasse(z); kd = kael_auto(HIN); k = kd['k']; m = monster(); a = max(.5, z.d * .50); hit = a + .16; F_ = Vector((-5.2, 59.5, 2.2)); G = [mat('Betonbruch', (.050, .038, .038), rau=.95)]; br = E.Teilchen((F_.x, F_.y, .6), 60, hit, 21, 'brocken', groesse=.55, mats=G, streu=.8, dauer=2.5); fu = E.Teilchen((F_.x, F_.y, .6), 50, hit, 24, groesse=.16, st=4, streu=.9, saat=4); ST = E.Rauch([(-10, 56, 3, 12), (-4, 53, 2, 11), (-11, 64, 3, 12)], 'TrittStaub', farbe=(.10, .05, .04), glut=(.35, .08, .03), deckung=.55); licht('AREA', (-9, 46, 20), 9000, (1, .36, .16), 9, ziel=(0, 32, 33)); licht('AREA', (17, 42, 14), 15000, (1, .32, .12), 8, ziel=F_ + Vector((0, 0, 6)))
    def pose(t):
        d['lebt'](t, (9, 46, 9)); v = z.laut(t); x = rampe(t, a - .05, hit) ** 2; zwei = t >= a
        m.pose(t, ort=VOR + Vector((0, 24 if zwei else 0, 0)), drehung=pi, huefte=(0, 0, -1.3 * zwei), rumpf=(.30 + .05 * zwei + .28 * x * zwei, 0, 0), kopf=(.44 - .12 * v, 0, .05 * S(t * 31) * v), maul=.25 + .75 * v, augen=2.0, armL=(-.5, -.5, -.1), ellL=1.1, armR=(.9, .5, .1))
        if zwei: pranke(m, 'R' if F_.x > 0 else 'L', Vector((-13, 54, 26)).lerp(F_, x), pol=(1.5, .3, .8))
        h = feder(t, hit, .5, 2.2, 6); br.pose(t); fu.pose(t); ST.pose((9, 46, 9), .95 * weich(t, hit, hit + .1), .5 + 1.1 * raus(t, hit, hit + .6)); kd['pose'](t, wind=.1 + .9 * weich(t, hit, hit + .08) * (1 - .6 * weich(t, hit + .2, hit + .6)), links=kd['rein'](HIN), ort=SITZ + Vector((0, 0, max(0, h)))); am_ohr(k, kd['hy']); k.mimik('genervt', 'strich')
    M_ = VOR + Vector((0, 15, 35))
    z.cam(0, 0, 0, linse=28, linse2=34, bahn=lambda x, t: (schlund(m) + Vector((misch(3, 2, x), misch(16, 12.5, x), misch(-10, -8.5, x))) + wackel(t % .3, 0, .22, d=2), schlund(m) + Vector((0, 0, 2.2)), .04 * S(t * 11)))
    z.cam(a, 0, 0, linse=22, bahn=erschuettert((15.5, 51, 6.6), (1.6, 61.5, 7.2), (15.2, 51.6, 6.5), (1.6, 61.5, 7.1), hit, 1.0)); return pose


# ------------------------------------------------------------ 108 Der Energiestrahl
@szene(108)
def s108(z):
    d = strasse(z); w = d['w']; kd = kael_auto(HIN); k = kd['k']; m = monster(); T = z.d; A1, A2, A3, A4, A5 = (T * q for q in (.15, .31, .47, .64, .79)); A6 = T * .89; B = Bruch(w); e = E.Energiestrahl((0, 0, 0), (0, 10, 0), 2.5, st=4.5, kern=(1, .78, .55), saum=(1, .05, .012)); _, ku = E.energiekugel('Maulglut', (1, .50, .12), (1, .05, .008), 1.15, 3.3, licht_st=42000); auf, hof = E.energiekugel('Aufprall', (1, .80, .55), (1, .09, .015), 2.4, 1.0, licht_st=5200)
    be = Vector((0, 6, 0)); G = [mat('Betonbruch', (.050, .038, .038), rau=.95)]; br = [E.Teilchen((1.5 + i * .9, 32 + 6 * i, .5), 26, A1 + .12 + (A3 - A1) * i / 5, 20, 'brocken', groesse=.7, mats=G, streu=.65, dauer=2.2, saat=i) for i in range(5)]; fu = E.Teilchen((5.6, 58.6, 7.6), 90, A5 + .05, 22, groesse=.15, st=4, streu=.9, richtung=(0, .5, .2), dauer=1.2, schwer=3); rl = licht('AREA', SITZ + Vector((-3.5, -9, 7)), 0, (1, .30, .10), 5, ziel=SITZ + Vector((0, 0, 3))); vl = licht('AREA', (-9, 48, 22), 9000, (1, .36, .16), 9, ziel=(0, 32, 33)); gl = []
    for o in w['haeuser']:
        if 20 < o.location.y < 80: x = o.location.x; gl.append(E.Teilchen((math.copysign(27, x), o.location.y, 40), 22, A1 + .3 + (o.location.y - 20) * .012, 24, 'brocken', groesse=1.9, mats=G, streu=.6, richtung=(-math.copysign(1, x), .2, .3), dauer=2.6, saat=int(o.location.y)))
    def pose(t):
        d['lebt'](t, (6, 90, 10)); la = weich(t, 0, A1); sch = t >= A1; halt_ = t >= A5; maul = .25 + .75 * weich(t, 0, A1 * .8); m.pose(t, ort=VOR, drehung=pi, atem=.5, maul=maul, augen=1.6 + la, armR=(.25, .55, .1), armL=(.25, -.55, -.1), ellR=.9, ellL=.9, rumpf=(.24 - .22 * S(pi * la) + .12 * sch, 0, .012 * S(t * 47) * sch), kopf=(.34 - .28 * S(pi * la) + .12 * sch, 0, 0)); M_ = schlund(m); _.location = M_; ku(max(.02, .18 + .82 * la) if not sch else .9)
        v = rampe(t, A1, A3) if t < A3 else 1.; vorn = misch(28, 56, v); B.pose(vorn if sch else -99); w_ = .1 if t < A1 + .1 else misch(.3, 1., rampe(t, A1, A3)); u = raus(t, A4 + .12, A4 + .42) + feder(t, A4 + .36, .06, 3, 7)
        es = 'kau' if int(t * 5) % 2 else 'kau2'; kd['pose'](t, wind=w_, links=kd['rein'](HIN)); k.hand('L', 'faust')
        if t >= A4: finger_hoch(kd, x=max(0., min(1.06, u)))
        am_ohr(k, kd['hy']); k.mimik('genervt' if not (A3 + .55 < t < A3 + .68) else 'zu', es if t < A3 + (A4 - A3) * .55 else 'strich'); kd['hell'](1 - .35 * sch); rl.data.energy = 380 * (.25 + .75 * weich(t, A1, A4)) * (t > A1) * (1 + .12 * S(t * 43))
        FS = fingerspitze(k); Z_ = Vector((1.5 + .13 * (vorn - 30), vorn, .3)); Z_ = Z_.lerp(FS, .12 * rampe(t, A3, A5 - .06) + .88 * rampe(t, A5 - .06, A5)) if t >= A3 else Z_
        if halt_: Z_ = FS + (M_ - FS).normalized() * .35
        strahl_zu(e, M_, Z_); e.pose(t, raus(t, A1, A1 + .12), (1.15 if not halt_ else .95 if t < A6 else .62) * (1 + .08 * S(t * 57)), 9000 if t < A3 else 700 if t < A5 else 5000 if t < A6 else 1100); auf.location = Z_; hof((.9 + .15 * S(t * 51)) * (3.6 if not halt_ else 1.15 if t < A6 else .5) if sch and not A3 <= t < A5 else .0005)
        for q in (*br, *gl, fu): q.pose(t)
    M0 = VOR + Vector((0, 14, 33))
    z.cam(0, M0 + Vector((-7, 25, -14)), M0 + Vector((0, 0, 1)), M0 + Vector((-5, 20, -12)), M0, linse=29)
    z.cam(A1, 0, 0, linse=18, bahn=erschuettert((-12.5, 62, 4.0), (2.5, 30, 15), (-12.5, 64, 4.6), (2.5, 34, 14), A1 + .05, .9), schnell=True)
    z.cam(A2, 0, 0, linse=20, bahn=lambda x, t: (Vector((7.6, 76 - 2.5 * x, 10.5)) + wackel(t % .35, 0, .22, d=2), Vector((1.5, 30, 14)) + wackel(t % .35, 0, .1, d=2), .03 * S(t * 9)), schnell=True)
    z.cam(A3, rel(SITZ, HIN, -1.3, -5.6, 3.5), rel(SITZ, HIN, .15, 0, 2.95), rel(SITZ, HIN, -1.0, -4.4, 3.4), rel(SITZ, HIN, .15, 0, 3.0), linse=42, blende=1.2)
    z.cam(A4, rel(SITZ, HIN, -.9, -6.0, 2.9), rel(SITZ, HIN, .75, -.6, 3.2), rel(SITZ, HIN, -.7, -5.3, 3.0), rel(SITZ, HIN, .85, -.6, 3.45), linse=36)
    z.cam(A5, 0, 0, linse=19, bahn=erschuettert((-12, 70, 5.2), (3.0, 48, 12.5), (-11, 69, 5.0), (3.2, 49, 12), A5 + .02, .8))
    z.cam(A6, rel(SITZ, HIN, -3.7, -5.1, 2.7), rel(SITZ, HIN, .85, -.9, 3.55), rel(SITZ, HIN, -3.5, -4.7, 2.7), rel(SITZ, HIN, .85, -.9, 3.55), linse=31); return pose


# ------------------------------------------------------------ 109–110 Abgelehnt.
def danach(z, hell=1.):
    d = strasse(z); kd = kael_auto(HIN, hell); m = monster(); kaputt(d); vl = licht('AREA', (-9, 48, 22), 9000, (1, .36, .16), 9, ziel=(0, 32, 33)); d.update(kd=kd, k=kd['k'], m=m, vl=vl); return d


@szene(109)
def s109(z):
    d = danach(z); k, kd, m = d['k'], d['kd'], d['m']; weg_ = z.sprich * .58; e = E.Energiestrahl((0, 0, 0), (0, 10, 0), 2.3, st=4.2, kern=(1, .78, .55), saum=(1, .05, .012)); auf, hof = E.energiekugel('Aufprall', (1, .80, .55), (1, .09, .015), 2.2, .55, licht_st=620); rl = licht('AREA', SITZ + Vector((-3, -9, 7)), 900, (1, .30, .10), 5, ziel=SITZ + Vector((0, 0, 3)))
    def pose(t):
        an = t < weg_; q = t if an else weg_; d['lebt'](q, (6, 76, 8)); m.pose(q, ort=VOR, drehung=pi, atem=.5, maul=1, augen=2, armR=(.25, .55, .1), armL=(.25, -.55, -.1), ellR=.9, ellL=.9, rumpf=(.36, 0, 0), kopf=(.46, 0, 0)); kd['pose'](q, wind=.9 if an else .10, atem=.4, links=None); finger_hoch(kd); am_ohr(k, kd['hy']); k.mimik('genervt', z.mund(t, ruhig=True)); FS = fingerspitze(k); M_ = schlund(m); Z_ = FS + (M_ - FS).normalized() * .30
        strahl_zu(e, M_, Z_); e.pose(t, 1. if an else 0., .62 + .05 * S(t * 57), 1100); auf.location = Z_; hof(1 + .15 * S(t * 51) if an else .0005); rl.data.energy = 900 * an
        import engine.basis as B_; B_.zeit_setzen(q)
    z.cam(0, rel(SITZ, HIN, -3.5, -4.7, 2.7), rel(SITZ, HIN, .85, -.9, 3.55), rel(SITZ, HIN, -3.4, -4.55, 2.7), rel(SITZ, HIN, .85, -.9, 3.55), linse=31, w=.3); return pose


@szene(110)
def s110(z):
    d = danach(z, 1.7); k, kd, m = d['k'], d['kd'], d['m']; a = z.d * .52; c = chip(None, gr=1.25, saat=3); L0 = Vector((7.57, 61.9, 3.74)); K.staub((2, 52, 9), (22, 34, 14), 170, .045, (.95, .60, .42), .9); licht('AREA', SITZ + Vector((3, -6, 4)), 300, (1, .70, .5), 2.5, ziel=L0); u0 = a + .42
    def pose(t):
        B.zeit_setzen(.4); d['lebt'](.4, (0, 90, 10)); m.pose(0, ort=VOR, drehung=pi, atem=0, maul=.85, augen=1.3, armR=(.25, .55, .1), armL=(.25, -.55, -.1), ellR=.9, ellL=.9, rumpf=(.30, 0, 0), kopf=(.42, 0, 0)); kd['pose'](.4, wind=.02, atem=0); finger_hoch(kd); am_ohr(k, kd['hy']); k.mimik('zu' if z.d * .30 < t < z.d * .35 else 'genervt', 'strich')
        h = 2.2; x = (t - a + .10) / (u0 - a + .10); n = t - u0
        if x < 0: c.location = (0, 0, -90)
        elif n < 0: c.location = L0 + Vector((-.25 * (1 - x), 0, h * (1 - x * x))); c.rotation_euler = (5 * x, 2 * x, 1)
        else: q = math.exp(-5 * n); c.location = L0 + Vector((.22 * (1 - q), -.08 * (1 - q), .45 * q * abs(S(n * 9)))); c.rotation_euler = (5 + 1.28 * (1 - q) + .5 * q * S(n * 26), 2 * q, 1 + .6 * (1 - q))
    z.cam(0, (-9.5, 80, 6.4), (2.2, 40, 13.5), (-9.3, 79.4, 6.4), (2.2, 40, 13.5), linse=20, w=.15)
    z.cam(a, L0 + Vector((2.3, -3.2, 1.15)), L0 + Vector((-.2, .2, .45)), L0 + Vector((2.2, -3.05, 1.05)), L0 + Vector((-.2, .2, .40)), linse=42, blende=.9, w=.2); return pose


# ------------------------------------------------------------ 111–112 Rang F.
@szene(111)
def s111(z):
    d = danach(z); k, kd, m = d['k'], d['kd'], d['m']; a = max(z.bei('bist') - .12, z.d * .46)
    def pose(t):
        d['lebt'](t, (0, 70, 20)); v = z.laut(t); x = weich(t, 0, z.d * .9); u = weich(t, a - .05, a + .35); m.pose(t, ort=VOR + Vector((0, -2 - 9 * x, 0)), drehung=pi, rumpf=(.10 - .14 * u, 0, .025 * S(t * 38)), kopf=(.50 - .12 * u, 0, .05 * S(t * 33)), maul=.15 + .5 * v, augen=1.9, armR=(-1.35 + .3 * u, .25, .55), armL=(-1.35 + .3 * u, -.25, -.55), ellR=1.25, ellL=1.25)
        for s, q in (('R', 1), ('L', -1)): pranke(m, s, Vector((q * (7.5 + 2 * u) + .3 * S(t * 37 + q), m.wurzel.location.y + 13.5, 24 + 3 * u)), pol=(1.4, .8, -.4))
        for i, o in enumerate(m.augen): o.scale = (1.25, 1, 1.75); o.children[0].scale = (.24, .5, .75)
        for s, p in (('R', 0), ('L', .5)): q = max(0, S(2 * pi * (x * 1.0 + p))) * (0 < x < 1); m.bein[s].rotation_euler = (.45 * q, 0, 0); m.knie[s].rotation_euler = (.5 * q, 0, 0)
        kd['pose'](t, links=kd['rein'](HIN)); am_ohr(k, kd['hy']); k.mimik('genervt', 'strich')
    Q = VOR + Vector((0, 12, 33))
    z.cam(0, Q + Vector((-7, 27, 3)), Q + Vector((0, 0, .5)), Q + Vector((-6, 23, 3.5)), Q + Vector((0, -3, .5)), linse=27)
    z.cam(a, (10.0, 74.5, 8.6), (2.5, 30, 18), (10.2, 75.5, 8.8), (2.2, 28, 17), linse=21); return pose


@szene(112)
def s112(z):
    d = danach(z); k, kd, m = d['k'], d['kd'], d['m']; a = z.s[1] - .10; c = chip(None, gr=1.1, saat=5); T = z.d; biss = z.sprich + .32
    def pose(t):
        d['lebt'](t, (4, 52, 7)); m.pose(t, ort=VOR + Vector((0, -11, 0)), drehung=pi, augen=1.5); x = weich(t, .05, a - .05); u = weich(t, z.sprich + .05, biss); zw = rel(SITZ, HIN, 1.45, -1.45, 2.25); mu = rel(SITZ, HIN, .55, -1.25, 2.30); ziel = kd['rein'](HIN).lerp(zw, x).lerp(mu, u); hoch = weich(t, .0, .2) * (1 - weich(t, a - .12, a + .03)); kd['pose'](t, links=ziel, kopf=(-.02 - .30 * hoch, .12 * hoch, .02 - .28 * hoch)); schau(k, rel(SITZ, HIN, .5, -6, 3.2), 1 - hoch); am_ohr(k, kd['hy']); c.location = handort(k, 'L') + rel((0, 0, 0), HIN, -.20, -.30, .42); c.rotation_euler = (1.2, .2, HIN); c.hide_render = x < .25; c.scale = (1.1 * (1 if t < biss else .6),) * 3
        k.mimik('braue' if t < a - .05 else bl(k, t, 'genervt'), z.mund(t, ruhig=True) if t < z.sprich + .1 else ('a' if t < biss else 'kau' if int(t * 6) % 2 else 'kau2'))
    z.cam(0, rel(SITZ, HIN, 2.1, -6.2, 2.9), rel(SITZ, HIN, .25, 0, 2.95), rel(SITZ, HIN, 1.9, -5.8, 2.9), rel(SITZ, HIN, .25, 0, 2.95), linse=36, blende=1.4)
    z.cam(a, rel(SITZ, HIN, .55, -5.2, 3.3), rel(SITZ, HIN, .10, 0, 3.05), rel(SITZ, HIN, .5, -4.7, 3.3), rel(SITZ, HIN, .10, 0, 3.05), linse=42, blende=1.0, w=.4); return pose


# ------------------------------------------------------------ 113 DREI TAGE ZUVOR
@szene(113)
def s113(z):
    W.DUNST.update(dichte=0); W.himmel('schwarz'); T = z.d; o = karte('DREI TAGE ZUVOR', 1.15, abstand=1.12, st=1.5); s = W.Glut((0, 3, 0), (13, 5, 8), 60, st=1.6, r=.012)
    def pose(t): o.hide_render = t < .32 or (.32 < t < 1.1 and S(t * 71) * S(t * 27.3 + 1) > .62); s.pose(t)
    z.cam(0, (0, -12, 0), (0, 0, 0), (0, -11, 0), (0, 0, 0), linse=34, w=.1); z.nachher = lambda t: dict(blitz=rampe(t, T - .34, T - .02) ** 2, schwarz=.12 * (S(t * 53) > .8), gluehen=.8); return pose
