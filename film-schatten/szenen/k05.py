"""Kapitel 5: Der Speisesaal."""
from szenen.werkzeug import *
NM, PM = Vector((-8.3, 13.25, 0)), Vector((.2, -3.7, 0))      # Nilo am Hirschbild, Pia in der Tür
NASE = Vector((-9.42, 14.42, 5.20))


def auf_schulter(f, m, seite=1, hoch=0.): m.wurzel.parent = f.rumpf; m.wurzel.location = (seite * 1.40, -.10, 2.00 + hoch); m.wurzel.rotation_euler = (0, 0, -seite * .15)


def saal_nacht(tuer_auf=True):
    """Speisesaal bei Mondlicht mit offener, hell hinterleuchteter Tür an der Stirnwand."""
    bi = O.speisesaal(True, lebendig={(0, 4)}); hirsch = bi[4][1]; licht('AREA', (-2.5, 15.5, 11), 420, (.50, .68, 1), 5, ziel=(-9, 13.5, 3)); st = None; li = None
    if tuer_auf:
        tuer((0, -5.55, 0), pi, 4.2, 8.0, offen=-1.9); m, st = leuchtregler('TuerLicht', (1, .66, .34), 2.6); kasten('TuerHell', (4.2, .06, 8.0), 0, ort=(0, -5.66, 4), mats=[m]); li = licht('AREA', (0, -5.3, 5), 900, (1, .68, .38), 3.4, ziel=(0, 6, 2)); li.data.spread = 2.2
    return bi, hirsch, st, li


@szene(51)
def s51(z):
    a, b = z.s[1], z.s[2]; g = O.gang(62); n = nilo(); m0 = 31.0; HD = K.holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75)
    for x in (-4.35, 4.35): kasten('Fuell', (1.0, .7, 10.2), 0, ort=(x, m0, 5.1), mats=[HD])
    kasten('Fuell', (9.6, .7, 2.4), 0, ort=(0, m0, 9.1), mats=[HD]); fl = []
    for s in (-1, 1): e, f = tuer((s * 1.95, m0, 0), 0, 3.6, 7.6); e.scale = (-s, 1, 1); fl.append(f); h = schattenhand(None, 1.9); h.parent = f; h.location = (3.45, -.25, 6.1); h.rotation_euler = (pi / 2 + .25, 0, .35); h2 = schattenhand(None, 1.5); h2.parent = f; h2.location = (3.5, .30, 2.9); h2.rotation_euler = (1.1, 0, pi - .4)
    for o in [o for o in bpy.context.scene.objects if o.name.startswith('TRa') and o.parent and o.parent.parent is None and abs(o.parent.location.y - m0) < .01 and o.location.x > 0]: bpy.data.objects.remove(o, do_unlink=True)      # die beiden Mittelpfosten der Flügeltür
    licht('AREA', (0, 53, 6), 2600, (.46, .66, 1), 4, ziel=(0, 30, 3)); K.strahl('tor', (0, 54, 6.2), (0, 26, -.5), 1.5, 3.4, (.50, .68, 1), .22); f3 = licht3((0, 10, 4), .62, .0, abstand=7)

    def pose(t):
        y = 4.5 + 3.6 * t if t < b else m0 - 5.6 + 4.2 * (t - b); grund(n, ort=(0, y, 0), drehung=pi); lebe(n, t, wind=.25, **n.gehen(t)); schau(n, (0, y + 20, 5), .8); n.mimik(bl(n, t, 'genervt' if t < b else 'offen'), 'strich')
        for o, v in zip(f3, ((-5, 5, 4), (5, -5, 4.4), (-1, 7, 1))): o.location = (v[0], y + v[1], 4 + v[2])
        for st, l, o, f in g: q = weich(abs(o[1] - y - 1.0), 2.5, 9.5); st(9 * (.02 + .98 * q)); l.data.energy = 190 * (.01 + .99 * q)
        x = raus(t, b + .15, b + .95)
        for f in fl: f.rotation_euler = (0, 0, 1.45 * x)
    z.cam(0, 0, 0, linse=27, bahn=lambda x, t: ((-1.3 + .5 * x, 4.5 + 3.6 * t + 12.5 - 1.4 * x, 3.3), (.2, 4.5 + 3.6 * t, 4.4), 0))
    z.cam(a, 0, 0, linse=38, blende=.7, bahn=lambda x, t: ((3.0 - .3 * x, 4.5 + 3.6 * t + 4.8, 4.5), (.1, 4.5 + 3.6 * t, 4.6), 0))
    z.cam(b, (.5, m0 - 15.5, 2.0), (0, m0, 4.7), (.3, m0 - 12.0, 2.3), (0, m0, 4.7), linse=27)
    return pose


@szene(53)
def s53(z):
    bi, hi, st, li = saal_nacht(False); a = z.s[1]; n = nilo(); grund(n, ort=(-6.3, 13.4, 0), drehung=-pi / 2); licht3((-6.3, 13.4, 4), .62, -pi / 2, abstand=7); fr = Vector((-9.7, 13.4, 4.9)); sp = licht('AREA', (-5.6, 15.5, 8.4), 130, (.66, .80, 1), 1.5, ziel=fr)

    def pose(t):
        n.grund['ort'] = (-6.3, 13.4, -90 if a <= t < z.sprich - .05 else 0); lebe(n, t, wind=.10, **P['locker']); q_ = weich(t, a * .22, a * .42) * (1 - weich(t, a * .66, a * .88)) if t < a else 0; schau(n, fr + Vector((0, 3.2 * q_, 1.7 * q_)), .9); n.rumpf.rotation_euler = (.05 * weich(t, a * .7, a), 0, -.10 * q_); n.mimik('schock' if t > a + 1.05 else bl(n, t), 'o' if t > a + 1.05 else 'strich'); u = t - a
        zu_ = 1 if u < .55 else (1 - weich(u, .55, .66) + weich(u, .95, 1.03) * (1 - weich(u, 1.12, 1.24))); hi.blinzel(zu_)
        hi.auge.children[0].hide_render = zu_ > .97
    z.cam(0, (-2.6, 5.2, 3.5), (-7.5, 13.6, 4.4), (-3.3, 8.9, 3.9), (-8.0, 13.6, 4.6), linse=29)
    z.cam(a, (-4.9, 13.4, 5.0), fr, (-7.35, 13.55, 5.05), (-9.7, 13.75, 5.1), linse=40, blende=.9, kurve='lin')
    z.cam(z.sprich - .05, (-9.3, 13.9, 4.9), (-6.3, 13.4, 4.60), (-8.8, 13.8, 4.85), (-6.3, 13.4, 4.66), linse=29, blende=.6)
    return pose


@szene(54)
def s54(z):
    bi, hi, st, li = saal_nacht(False); a = z.s[1]; n = nilo(); grund(n, ort=NM, drehung=-pi / 2); licht3((-7.8, 13.4, 4), .42, -pi / 2 + .5, abstand=6); licht('AREA', (-5.8, 16.6, 8.0), 64, (.70, .84, 1), 1.2, ziel=(-9.6, 14.2, 5.1)); gl = licht('POINT', (-9.1, 14.9, 5.5), 0, (.62, .82, 1), .15); fu = [kugel('Fk', .022, n=8, mats=[leuchtmat('FunkB', (.70, .88, 1), 12)]) for _ in range(26)]; rnd = random.Random(4); V = [(rnd.uniform(0, 6.28), rnd.uniform(.3, 1.0), rnd.uniform(.5, 1.2)) for _ in fu]; h0 = hi.wurzel.location.copy(); weg_ = [o for o in bpy.context.scene.objects if o.type == 'MESH' and ((o.name.startswith(('Wand', 'Taefel', 'Leiste')) and o.location.x < -5) or o.name.startswith('Blatt'))]; licht('AREA', (-7.0, 11.0, 7.0), 120, (1, .78, .52), 1.5, ziel=(-8.3, 13.3, 4.6)); licht('AREA', (-10.6, 15.8, 6.5), 46, (.62, .80, 1), 1.2, ziel=(-8.3, 13.3, 4.6))

    def pose(t):
        x = weich(t, .35, 1.25); k = a + .55; q = weich(t, a + .05, k); d = q * .10 + .035 * S((t - k) * 7) * (1 if t > k else 0); lebe(n, t, **P['locker']); greif(n, 'R', NASE, x=x); n.hand_offen('R', True); schau(n, NASE, .85); n.mimik(bl(n, t, 'offen' if t < k + .2 else 'froh'), 'strich' if t < k + .2 else 'laecheln')
        for o in weg_: o.hide_render = t >= a
        hi.wurzel.location = h0 + Vector((-.16 + .26 * q + .02 * S(t * 7) * q, 0, .03 * S((t - k) * 5) * q)); hi.wurzel.rotation_euler = (0, -.05 * q - .03 * S((t - k) * 5) * q, 0); hi.blinzel(weich(t, k + .1, k + .3) * (1 - weich(t, k + .8, k + .95))); g = weich(t, k - .1, k + .2); gl.data.energy = 15 * g
        for o, (w, r, v) in zip(fu, V): u = max(0, t - k) * v; o.location = (-9.52, NASE.y + .30 + C(w) * r * min(1, u * 1.6), NASE.z + S(w) * r * min(1, u * 1.6) + .25 * u); o.scale = (max(.001, g * (1 - weich(u, .7, 1.5))),) * 3
    z.cam(0, (-3.9, 17.4, 5.2), (-9.0, 13.75, 4.75), (-4.7, 17.0, 5.2), (-9.1, 13.8, 4.85), linse=35, blende=.9)
    z.cam(a, (-12.4, 13.6, 6.7), (-9.2, 13.85, 4.95), (-12.0, 13.7, 6.6), (-9.2, 13.9, 4.98), linse=27, blende=1.6, fokus=(-8.9, 13.6, 5))
    return pose


@szene(55)
def s55(z):
    bi, hi, st, li = saal_nacht(); n = nilo(); a = z.bei('hat') - .12; licht3((-8.0, 13.4, 4), .50, .5, abstand=7)

    def pose(t):
        x = raus(t, a, a + .34) + .05 * feder(t, a + .22, 1.) * (t > a + .22); grund(n, ort=NM + Vector((.5 * x, 0, 0)), drehung=-pi / 2 + (pi / 2 + .45) * x); lebe(n, t, wind=.9 * (x > 0) * (1 - weich(t, a + .3, a + .8)), **P['locker']); n.hand_offen('R', t < a); greif(n, 'R', NASE, x=max(0, min(1, 1 - x)))
        schau(n, NASE if x < .05 else (.2, -4, 4.4), .85); n.mimik('offen' if t < a else ('zu' if abs(t - a - .95) < .06 else 'schock'), 'strich' if t < a else 'o'); hi.blinzel(weich(t, .3, .45))
        hi.auge.children[0].hide_render = t > .45
    def bahn(x, t): u = weich(t, 0, a); v = raus(t, a + .05, z.d); return misch(misch((-5.0, 6.4, 5.0), (-5.6, 7.5, 4.85), u), (-6.1, 9.0, 4.75), v), misch((-8.5, 13.4, 4.6), (-8.0, 13.4, 4.66), v), 0.
    z.cam(0, 0, 0, linse=40, blende=.7, bahn=bahn)
    return pose


@szene(56)
def s56(z):
    bi, hi, st, li = saal_nacht(); a = z.s[1]; n = nilo(); p = pia(); m = Maus(.62); auf_schulter(p, m); grund(n, ort=NM + Vector((1.3, 0, 0)), drehung=.48); grund(p, ort=PM, drehung=pi - .42); rz = pi - .42; licht3((PM.x, PM.y, 4), .62, rz, abstand=7)

    def pose(t):
        lebe(n, t, **P['locker']); schau(n, (.2, -4, 4.4), .9); lebe(p, t, wind=.08, **P['locker']); k_ = weich(t, a + .25, a + .6) * (1 - weich(t, misch(a, z.d, .52), misch(a, z.d, .66))); schau(p, Vector((-6.5, 12, 4.5)).lerp(rel(PM, rz, 2.6, -1.9, 4.5), .55 * k_), .9, neigen=.10 * weich(t, misch(a, z.d, .6), misch(a, z.d, .8))); p.mimik(bl(p, t), 'strich' if t < misch(a, z.d, .72) else 'schief'); m.pose(t, weich(t, a + .7, a + .95) * (1 - weich(t, z.d - .15, z.d)), 0, kopf=(0, 0, -.25 + .5 * weich(t, a + .45, a + .7)))
    z.cam(0, (-6.9, 19.2, 5.0), (-1.1, -3, 4.2), (-6.3, 17.6, 5.0), (-.9, -3, 4.2), linse=34)
    z.cam(a, rel(PM, rz, 1.9, -5.0, 5.2), rel(PM, rz, .55, 0, 4.55), rel(PM, rz, 1.9, -4.0, 5.15), rel(PM, rz, .75, 0, 4.6), linse=40, blende=.7)
    return pose


@szene(57)
def s57(z):
    bi, hi, st, li = saal_nacht(); aber, doch, nein = z.bei('Aber'), z.bei('Doch'), z.bei('Nein'); PX = Vector((-3.4, 5.4, 0)); n = nilo(); p = pia(); m = Maus(.62); auf_schulter(p, m); NX = NM + Vector((1.3, -.6, 0)); rn, rp = zu(NX[:2], PX[:2]), zu(PX[:2], NX[:2]); grund(n, ort=NX, drehung=rn); grund(p, ort=PX, drehung=rp); a1 = licht3((*PX[:2], 4), .60, rp, abstand=7); a2 = licht3((*NX[:2], 4), .55, rn, abstand=7); K.schiffslaterne((-4.9, 10.2, 9.4), 1.1, licht_an=False); lp = licht('SPOT', (-4.9, 10.2, 7.7), 900, (1, .74, .42), .2, ziel=(-4.9, 10.2, 0), kegel=1.9); ga = bpy.data.materials['LampenGlut']; gk = [x.inputs['Strength'] for x in ga.node_tree.nodes if 'Strength' in x.inputs][0]; e1 = [(o, o.data.energy) for o in a1 + a2]; k1 = aber + 1.1

    def pose(t):
        x = weich(t, k1, k1 + .5); fl = .5 + .5 * S(t * 41) if k1 < t < k1 + .5 else 1; q = (1 - .93 * x) * (1 - .4 * x * (1 - fl)); lp.data.energy = 900 * q; gk.default_value = 9 * q; li.data.energy = 900 * (1 - .55 * x); st(2.6 * (1 - .5 * x))
        for o, e in e1: o.data.energy = e * (1 - .28 * x)
        lebe(n, t, **P['locker']); schau(n, (*PX[:2], 4.6), .9); lebe(p, t, **P['locker']); greif(p, 'R', rel(PX, rp, -.55, -1.65, 3.3 + .1 * S(t * 6)), x=weich(t, .2, .6) * (1 - weich(t, aber - .1, aber + .3))); up = weich(t, k1 - .2, k1 + .1) * (1 - weich(t, k1 + 1.0, k1 + 1.4)); schau(p, Vector((*NX[:2], 4.6)).lerp(Vector((-4.9, 10.2, 9)), up), .9)
        sp = spr(p, t, .05, aber - .25) if t < aber - .2 else spr(p, t, aber, doch - .5) if t < doch - .4 else ('o' if nein <= t < nein + .28 else 'strich'); p.mimik(bl(p, t, 'offen' if t < nein else 'genervt'), sp); n.mimik(bl(n, t, 'genervt'), 'o' if doch <= t < doch + .24 else 'strich'); m.pose(t, 0, 0, kopf=(0, 0, .55 * S((t - nein) * 15) * (1 if t > nein - .05 else 0)))
    z.cam(0, rel(PX, rp, -.8, -4.9, 4.6), rel(PX, rp, .25, 0, 4.5), rel(PX, rp, -.5, -4.2, 4.6), rel(PX, rp, .25, 0, 4.55), linse=38, blende=.7)
    z.cam(aber, rel(NX, rn, 2.7, 2.8, 5.0), rel(PX, rp, .1, 0, 5.0), rel(NX, rn, 2.5, 2.2, 5.0), rel(PX, rp, .1, 0, 5.1), linse=27)
    z.cam(k1 + 1.3, rel(PX, rp, .9, -3.7, 4.7), rel(PX, rp, .15, 0, 4.66), rel(PX, rp, .7, -3.1, 4.7), rel(PX, rp, .2, 0, 4.68), linse=40, blende=.5)
    z.cam(doch - .08, rel(NX, rn, .5, -3.4, 4.7), rel(NX, rn, 0, 0, 4.66), rel(NX, rn, .45, -3.1, 4.7), rel(NX, rn, 0, 0, 4.66), linse=42, blende=.5)
    z.cam(nein - .08, rel(PX, rp, .2, -3.5, 4.7), rel(PX, rp, .55, 0, 4.72), rel(PX, rp, .2, -3.2, 4.7), rel(PX, rp, .55, 0, 4.72), linse=40, blende=.5)
    return pose


@szene(58)
def s58(z):
    b = z.bei('ihre') - .05; a = z.s[1]; g = O.gang(48); p = pia(); m = Maus(.62); m2 = Maus(.55); m3 = Maus(.62); grund(p, ort=(0, 10, 0), drehung=0); licht3((0, 10, 4), .55, .1, abstand=7)
    with Ort((300, 0, 0)):
        kasten('B', (16, 16, .3), 0, ort=(0, 0, -.15), mats=[K.holz('Dielen', (.045, .022, .012), (.10, .050, .024), rau=.35, richtung=(2.2, .25, 2))]); W = K.stein('SteinGang', (.030, .064, .092), (.044, .088, .122)); [kasten('W', (6, .5, 10), 0, ort=(x, .1, 5), mats=[W]) for x in (-5.35, 5.35)]; e, f = tuer((0, 0, 0), 0, 3.6, 7.4, schild='214'); f.location.z = .17; kasten('Hell', (4.4, .1, 4), 0, ort=(0, 2.2, 1.5), mats=[leuchtmat('Dahinter', (1, .62, .28), 3.2)]); licht('AREA', (0, 1.8, 1.2), 240, (1, .66, .34), 1.5, ziel=(0, -3, 0)); licht('AREA', (-4, -6, 5), 170, (.5, .68, 1), 3, ziel=(0, -.5, .5)); licht('AREA', (2.5, -4, 1.4), 40, (.6, .75, 1), 1, ziel=(0, -1, .5))
    with Ort((340, 0, 0)):
        T = mat('Tuer0.0450.085', (.045, .085, .115), rau=.45, korn=.25, korngroesse=6, fleck=.2); kasten('Blatt', (6, .3, 6), 0, ort=(0, .15, 0), mats=[T]); kasten('Plat', (.95, .08, 2.0), .06, ort=(0, -.03, .05), mats=[messing()]); SW = mat('Loch', (.001, .001, .002), rau=1); walze('L1', .20, .02, n=30, achse='Y', ort=(0, -.08, .18), mats=[SW]); kasten('L2', (.17, .02, .55), .02, ort=(0, -.08, -.12), mats=[SW]); [kugel('Ni', .05, ort=(x, -.09, q), n=10, mats=[messing()]) for x in (-.36, .36) for q in (-.8, .9)]; kugel('Kn', .36, ort=(1.25, -.42, .9), mats=[messing()]); licht('AREA', (-1.6, -3, 2.4), 60, (1, .76, .48), 1.2, ziel=(0, 0, 0)); licht('AREA', (2.2, -2, .5), 30, (.5, .7, 1), 1, ziel=(0, 0, 0))
    c = misch(b, a, .52)

    def pose(t):
        p.grund['ort'] = (0, 10, 0 if t < b else -90); lebe(p, t, **P['locker']); greif(p, 'L', (1.15, 8.55, 3.15)); p.hand_offen('L', True); q = handort(p, 'L'); m.wurzel.location = (q.x + .02, q.y - .05, q.z + .22); m.wurzel.rotation_euler = (0, 0, -.25); m.pose(t, .6 + .4 * S(t * 3), 0); schau(p, (.5, 6, 4.4), .5); p.mimik(bl(p, t), 'laecheln')
        u = t - b; y = -3.1 + 3.2 * rampe(t, b, misch(b, c, .78)); x = weich(y, -.95, -.35); m2.lauf(t, 6); m2.wurzel.location = (300 + .1, y, .012); m2.wurzel.rotation_euler = (0, 0, pi); m2.wurzel.scale = (.55 * (1 + 1.0 * x), .55 * (1 + .9 * x), .55 * (1 - .87 * x)); m2.leib.rotation_euler.x *= 1 - x
        v = t - c; k = raus(v, .12, .62); m3_ = m3; 
        if t < a: m3_.pose(t, 1.0 if v > .75 else 0, 0); m3_.wurzel.location = (340, misch(.30, -.52, k), misch(-.02, -.28, k)); m3_.wurzel.rotation_euler = (0, 0, 0); g_ = .50; s_ = misch(.16, 1, k ** 1.5); m3_.wurzel.scale = (g_ * s_, g_ * misch(1.7, 1, k), g_ * s_)
        else: w = t - a; m3_.lauf(t, 6); m3_.wurzel.location = (.9 * S(w * 2.1), 30 - 6.2 * w, 0); m3_.wurzel.rotation_euler = (0, 0, .3 * C(w * 2.1)); m3_.wurzel.scale = (.7,) * 3
    z.cam(0, (.9, 4.3, 4.4), (.35, 10, 4.1), (.8, 4.8, 4.4), (.35, 10, 4.1), linse=38, blende=.8)
    z.cam(b, (301.3, -4.2, .42), (300, .2, .75), (301.0, -3.7, .36), (300, .2, .62), linse=28)
    z.cam(c, (339.2, -2.7, .35), (340.02, 0, .08), (339.35, -2.4, .3), (340.02, 0, .05), linse=36, blende=.8)
    z.cam(a, 0, 0, linse=24, bahn=lambda x, t: ((.5 - .4 * x, 30 - 6.2 * (t - a) - 3.6 - .8 * x, .55 + .1 * x), (.35 * S((t - a) * 2.1), 30 - 6.2 * (t - a) + 1.5, 1.15), 0))
    return pose


def am_boden(z, hell=.5):
    """Nilo und Pia sitzen unter den Bildern an der Wand, die Maus dazwischen."""
    bi, hi, st, li = saal_nacht(False); n = nilo(); p = pia(); m = Maus(.62); grund(n, ort=(-8.55, 11.4, 0), drehung=pi / 2 - .25, **P['boden']); grund(p, ort=(-8.55, 15.7, 0), drehung=pi / 2 + .25, **P['boden']); m.wurzel.location = (-7.2, 13.5, 0); licht3((-8.4, 13.5, 2.8), hell, pi / 2, abstand=8); licht('POINT', (-7.0, 11.6, .9), 26, (1, .6, .25), .2); return bi, hi, n, p, m


@szene(59)
def s59(z):
    bi, hi, n, p, m = am_boden(z); kr = kugel('Krume', .13, skal=(1.2, 1, .8), n=10, mats=[mat('Broetchen', (.72, .36, .10), rau=.6, fleck=.4, korngroesse=5)])

    def pose(t):
        lebe(n, t); lebe(p, t); schau(p, Vector((-7.2, 13.5, .8)).lerp(Vector((-7.6, 11.6, 3.1)), weich(t, z.sprich * .28, z.sprich * .46)), .8); schau(n, (-7.6, 15.5, 3.1), .9 * weich(t, .05, .4)); n.mimik(bl(n, t), spr(n, t, .08, z.bei('habe') - .15)); p.mimik(bl(p, t), 'strich' if t < z.sprich - .3 else 'traurig'); m.wurzel.rotation_euler = (0, 0, pi / 2 + .2); m.pose(t, 0, 0, kopf=(.25 + .1 * S(t * 19), 0, 0)); m.arme[0].rotation_euler = m.arme[1].rotation_euler = (-.7, 0, 0); kr.location = (-6.95, 13.5, .58 + .015 * S(t * 19))
    z.cam(0, (.2, 10.6, 2.5), (-8.2, 13.5, 1.95), (-.7, 11.1, 2.4), (-8.2, 13.5, 2.0), linse=33, blende=1.6)
    return pose


def fensterturm(x0=400):
    """Blick durch ein großes Bullauge auf den Leuchtturm bei Nacht. Gibt den Turm zurück."""
    with Ort((x0, 0, 0)):
        e = leer('Rundfenster', ort=(0, 0, 5)); e.rotation_euler = (pi / 2, 0, 0); sockelring('FeWand', 2.3, 14, .8, 0, [K.stein()], eltern=e, n=64); sockelring('FeRahm', 2.05, 2.45, .5, .75, [messing()], eltern=e, n=64)
        for w in (0, pi / 2): kasten('Steg', (4.4, .14, .16), .02, ort=(0, -.5, 5), dreh=(0, w, 0), mats=[messing()])
        T = D.leuchtturm((5, 105, -28), 52, 6.2, 1.1); rnd = random.Random(3); F = D.fels_mat()
        for i in range(9): kugel('Kl', rnd.uniform(9, 16), ort=(5 + rnd.uniform(-24, 24), 105 + rnd.uniform(-8, 14), -38 + rnd.uniform(-4, 4)), skal=(1.3, 1, .8), n=18, mats=[F])
    return T


@szene(60)
def s60(z):
    bi, hi, n, p, m = am_boden(z); a = z.bei('Unten') - .1; T = fensterturm(); D.himmel('hell'); DUNST.update(farbe=(.40, .28, .36), dichte=.0012, start=60); D.meer(-34, (.05, .075, .10), 1600, mitte=(400, 830)); q = [K.strahl('tu%d' % i, (0, 0, 0), (S(w) * 95, C(w) * 95, 4), 1.4, 11, (1, .84, .55), .30) for i, w in enumerate((.2, pi + .2))]; lf = licht('AREA', (-4.5, 15.2, 7.5), 90, (.55, .72, 1), 2, ziel=(-8.4, 15.4, 3))

    def pose(t):
        lebe(n, t); schau(n, (-7.6, 15.5, 3.1), .9); n.mimik(bl(n, t), 'strich'); lebe(p, t); x = weich(t, a - .75, a - .35); schau(p, Vector((-5.9, 12.4, 3.4)).lerp(Vector((6, 19, 6.6)), x), .9); p.mimik(bl(p, t, 'offen'), spr(p, t, .05, z.bei('sagte') - .15, 'strich', 'o')); m.wurzel.rotation_euler = (0, 0, pi / 2); m.pose(t, 0, .5 * weich(t, .2, .5)); T['dreh'].rotation_euler = (0, 0, t * .7)
    z.cam(0, (-4.9, 13.2, 4.45), (-8.45, 15.6, 3.1), (-5.3, 13.5, 4.3), (-8.45, 15.6, 3.15), linse=42, blende=.6)
    z.cam(a, (399.2, -8.2, 4.2), (400.9, 20, 5.9), (399.5, -5.2, 4.5), (401.2, 20, 5.5), linse=31, kurve='lin')
    return pose


def turmfuss(x0=0., regen=False, spalt=1.0):
    """Fuß des Leuchtturms bei Nacht: Pflaster, Stufen, verschlossene Tür und ein hauchdünner Lichtspalt unter der letzten Stufe. Tür bei (x0, 0), Blick nach +Y."""
    with Ort((x0, 0, 0)):
        kasten('TfB', (70, 60, .6), 0, ort=(0, -8, -.3), mats=[K.stein('TurmPflaster', (.085, .110, .135), (.150, .185, .220), (.020, .028, .038), .55)]); W = mat('TurmWeiss', (.72, .70, .64), rau=.75, korn=.3, korngroesse=1.6, fleck=.10); PT = mat('TurmPetrol', (.018, .085, .125), rau=.6, korn=.2, korngroesse=2); R = 11.0
        walze('TfT', R, 10, n=96, ort=(0, R + .6, 5), mats=[W]); walze('TfT2', R * .97, 12, n=96, ort=(0, R + .6, 16), mats=[PT]); walze('TfT3', R * .94, 12, n=96, ort=(0, R + .6, 28), mats=[W]); SG = mat('StufeG', (.20, .23, .26), rau=.8, korn=.5, korngroesse=3, fleck=.25)
        for i in range(4): b = 9.5 - i * 1.5; kasten('TfS', (b, 4.4 - i * 1.0, .55), .05, ort=(0, .9 - (4.4 - i) / 2 + .0, .40 + i * .58), mats=[SG])
        kasten('TfSu', (9.4, 4.2, .10), 0, ort=(0, -1.25, .02), mats=[SG]); m, st = leuchtregler('SpaltLicht', (1, .60, .24), 14 * spalt); kasten('TfSp', (8.9, .06, .035), 0, ort=(0, -3.34, .095), mats=[m]); l = licht('AREA', (0, -3.45, .12), 60 * spalt, (1, .62, .28), 8.6, ziel=(0, -9, -.35)); l.data.shape = 'RECTANGLE'; l.data.size_y = .06
        tuer((0, .15, 2.35), 0, 3.8, 7.0, farbe=(.10, .045, .030)); ringo = ring('TfTo', 2.9, .22, n=50, ort=(0, .1, 8.6), mats=[messing()]); K.schiffslaterne((-4.4, -.9, 9.2), 1.1, st=240); K.schiffslaterne((4.4, -.9, 9.2), 1.1, st=240)
    return st, l


@szene(61)
def s61(z):
    b = z.bei('Dachte') - .12; k = D.kueste('hell'); T = k['turm']; h0 = T['e'].location.z; h1 = h0 + T['z']; st, l = turmfuss(1600); licht('AREA', (1592, -16, 12), 900, (.45, .62, 1), 6, ziel=(1600, -2, 1))

    def pose(t): T['dreh'].rotation_euler = (0, 0, t * .8); f = .8 + .2 * S(t * 3); st(14 * f); l.data.energy = 60 * f
    z.cam(0, 0, 0, linse=26, bahn=lambda x, t: ((38 - 12 * x, -92 + 22 * x, misch(h1 + 8, h0 + 5, weich(x) * .8 + .2 * x)), (0, -16, misch(h1 - 2, h0 + 1, weich(x) * .8 + .2 * x)), 0))
    z.cam(b, (1602.6, -9.6, .95), (1600, -3.2, .75), (1601.7, -6.8, .42), (1600.1, -3.2, .26), linse=30, kurve='raus')
    return pose


@szene(62)
def s62(z):
    bi, hi, n, p, m = am_boden(z, .42); a = z.bei('Licht') + .05
    with Schalter() as sw: [licht('POINT', (1.5, 1 + 11 * k, 8.8), 800, (1, .72, .42), .5) for k in range(5)]; licht('AREA', (-3, 13.5, 11.8), 1700, (1, .80, .54), 7, ziel=(-8, 13.5, 2))

    def pose(t):
        x = 1 if t >= a + .09 or a <= t < a + .045 else .0; sw.setze(x); lebe(n, t); lebe(p, t); h = .10 * (1 if t > a else 0) * math.exp(-7 * max(0, t - a)); n.wurzel.location.z += h * 3; p.wurzel.location.z += h * 3
        v = weich(t, a + .05, a + .3); schau(n, Vector((-7.6, 15.5, 3.1)).lerp(Vector((3, 9, 6)), v), .9); schau(p, Vector((-7.6, 11.6, 3.1)).lerp(Vector((3, 9, 6)), v), .9); n.mimik('schock' if t > a else bl(n, t), 'o' if t > a else 'strich'); p.mimik('schock' if t > a else bl(p, t), 'o' if t > a else 'strich'); m.wurzel.rotation_euler = (0, 0, pi / 2); m.pose(t, 0, 1 if t > a else 0, huepf=.5 if t > a else 0); hi.blinzel(1 if t > a else 0); hi.auge.children[0].hide_render = t > a
    z.cam(0, (-1.6, 14.4, 2.9), (-8.2, 13.5, 2.9), (-2.1, 14.2, 2.9), (-8.2, 13.5, 2.9), linse=31, blende=1.2)
    return pose


@szene(63)
def s63(z):
    bi, hi, n, p, m = am_boden(z, .40); SO = (-2.3, 12.9, 0); a, b = z.s[1], z.bei('Nachtlicht') - .2; unter_lampe(SO, 9.8, 1100); s = sonntag(); rs = zu(SO[:2], (-8.4, 13.5)); grund(s, ort=SO, drehung=rs); licht('AREA', (-2, 20, 11.8), 900, (1, .80, .54), 7, ziel=(-8, 13.5, 2)); licht('AREA', (-7.5, 7, 9), 420, (1, .82, .60), 4, ziel=(SO[0], SO[1], 4)); m_, stl = leuchtregler('NachtlichtH', (1, .66, .30), 7); nl = leer('NLh'); glu = kugel('NLhb', .30, eltern=nl, ort=(0, 0, .42), mats=[m_]); aus_ = kugel('NLha', .30, eltern=nl, ort=(0, 0, .42), mats=[mat('NLMilch', (.86, .80, .70), rau=.12, lack=.8)]); walze('NLhs', .26, .22, rund=.04, n=24, eltern=nl, ort=(0, 0, .02), mats=[messing()]); pl = licht('POINT', (0, 0, .42), 0, (1, .64, .30), .3, eltern=nl); k = z.sprich + .18

    def pose(t):
        lebe(n, t); lebe(p, t); schau(n, (SO[0], SO[1], 4.5), .9); schau(p, (SO[0], SO[1], 4.5), .9); n.mimik(bl(n, t, 'offen'), 'welle' if t > a else 'strich'); p.mimik('schock' if t < a + .5 else 'offen', 'welle'); m.wurzel.location = (-8.9, 14.2, 0); m.wurzel.rotation_euler = (0, 0, pi / 2); m.pose(t, 0, 1)
        lebe(s, t); u = weich(t, a - .1, a + .4); greif(s, 'R', rel(SO, rs, -.50, -1.45, 3.05), x=u); greif(s, 'L', rel(SO, rs, .45, -1.42, 2.90), x=u); q = (handort(s, 'R') + handort(s, 'L')) / 2; nl.location = (q.x, q.y, q.z + .22 - 90 * (u < .05)); nl.rotation_euler = (0, 0, rs); schau(s, (-8.4, 13.5, 3.2), .55); s.mimik('froh' if t < a else ('offen' if t < k else 'froh'), 'laecheln')
        g = weich(t, k, k + .22); stl(.15 + 7 * g); pl.data.energy = 60 * g; glu.hide_render = g < .03; aus_.hide_render = g >= .03
    z.cam(0, (-6.5, 13.3, 2.1), (-2.4, 12.9, 4.1), (-5.9, 13.2, 2.2), (-2.4, 12.9, 4.3), linse=24)
    z.cam(a, (-3.0, 16.2, 5.2), (-8.3, 13.4, 2.9), (-3.6, 15.8, 5.0), (-8.3, 13.4, 2.9), linse=31, blende=1.0)
    z.cam(b, rel(SO, rs, .6, -6.6, 4.3), rel(SO, rs, 0, 0, 4.1), rel(SO, rs, .3, -5.2, 4.35), rel(SO, rs, 0, 0, 4.15), linse=40, blende=.9)
    return pose
