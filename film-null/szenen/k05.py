"""Szene 5: Die Dungeon-Prüfung (501–522). Erst der Platz vor dem Portal, ab 513 die Kristallhöhle."""
from szenen.werkzeug import *

# ------------------------------------------------------------ Plätze
# Vor dem Portal (alle Blick +Y zum Lehrer), die Klasse dahinter
MP, LP, KP, FP = Vector((-3.7, -4.6, 0)), Vector((0, -4.6, 0)), Vector((3.7, -4.7, 0)), Vector((7.1, -4.6, 0))
LEP = Vector((4.0, 3.4, .70))
# In der Höhle (Blick +Y, das Portal liegt hinter ihnen)
LH, MH, FH, KH = Vector((-4.3, -8, 0)), Vector((0, -9.6, 0)), Vector((3.9, -9.0, 0)), Vector((1.9, -14.5, 0))
WEISSER = dict(ort=(0, 1.0, 1.15), farbe=(.78, .78, .82), gr=.95, dreh=(0, 0, pi))
ROT = dict(warm=(1, .50, .36), kalt=(1, .10, .07))


def tasche(f):
    """Leons weißer Rucksack auf dem Rücken von f."""
    return rucksack(f.rumpf, **WEISSER)


def nah(z, ab, O, d, x=.9, r=4.9, h=4.66, linse=42, bl_=.8, dz=.12, vor=.5, tief=0., w=1.):
    """Ruhige Nahaufnahme mit kleiner Fahrt. h = Gesichtshöhe, x = Seite, tief = Kamera nach unten versetzt."""
    z.cam(ab, rel(O, d, x, -r, h + dz - tief), rel(O, d, 0, 0, h), rel(O, d, x * .72, -(r - vor), h + dz - tief), rel(O, d, 0, 0, h + .02), linse=linse, blende=bl_, w=w)


class Gestell:
    """Licht für eine Figur, das sich in pose mitnehmen lässt: g(ort, drehung)."""

    def __init__(s, st=1., abstand=8., gr=2.6, **farben):
        s.e = leer('Gestell'); s.l = licht3((0, 0, 0), st, 0, abstand=abstand, gr=gr, **farben); s.st = [o.data.energy for o in s.l]; s.f = [tuple(o.data.color) for o in s.l]
        for o in s.l: o.parent = s.e

    def __call__(s, ort, d, hell=1., rot=0.):
        s.e.location = Vector(ort) + Vector((0, 0, 4)); s.e.rotation_euler = (0, 0, d)
        for o, e, f, r in zip(s.l, s.st, s.f, ((1, .46, .32), (1, .10, .07), (1, .35, .28))): o.data.energy = e * hell; o.data.color = misch(f, r, rot)


def ins_gesicht(f, hy, seite='R', hoch=.34, vor=-.26):
    """Handy in die Hand, Bildschirm zum Gesicht. In pose nach lebe aufrufen."""
    o = basis_matrix(f.unterarm[seite]) @ Vector((0, vor, -1.10)) + Vector((0, 0, hoch)); hy.parent = None; hy.location = o; hy.rotation_euler = (kopfort(f) - o).to_track_quat('-Y', 'Z').to_euler()


def leb(f, t, p, **mehr): lebe(f, t, **{**p, **mehr})


# ------------------------------------------------------------ Platz vor dem Portal
def hof(z, klasse=True, gruppe=True, tasche_bei='leon', lehrer_licht=1., gruppen_licht=1., tafel='ganz'):
    """Platz, Klasse, die vier in der ersten Reihe und der Lehrer. Gibt ein dict mit Figuren und ruhe(t) zurück."""
    p = W.portalplatz('morgen'); h = dict(p=p, rot=E.Portal((0, 9.9, 6.9), 6.35, 'rot', licht_st=9000)); rnd = random.Random(7)
    if klasse:
        pl = [(-12.4 + 2.75 * i + .9 * (j % 2), -9.2 - 2.9 * j, 0, pi + rnd.uniform(-.25, .25)) for i in range(10) for j in range(4)]
        h['pu'] = Publikum(pl, ('steht', 'tuschelt', 'arme', 'steht', 'zeigt', 'faust'), 10, 5)
    le = h['le'] = lehrer(); grund(le, ort=LEP, drehung=-.22, **P['locker'])
    if gruppe:
        l, m, f, k = h['l'], h['m'], h['f'], h['k'] = leon(), mira(), finn(), kael()
        grund(l, ort=LP, drehung=pi, **P['stolz']); grund(m, ort=MP, drehung=pi, **P['locker']); grund(f, ort=FP, drehung=pi, **P['locker']); grund(k, ort=KP, drehung=pi, **P['taschen'])
        if tasche_bei == 'leon': h['ta'] = tasche(l)
        elif tasche_bei == 'kael': h['ta'] = tasche(k)
        if gruppen_licht: h['gl'] = licht3((1.7, -4.6, 4.2), (.34 if tasche_bei else .30) * gruppen_licht, pi, abstand=12, gr=4, kalt=(.45, .68, 1))
    if lehrer_licht: licht3(LEP + Vector((0, 0, 4.2)), .42 * lehrer_licht, -.22, abstand=8)
    # Die letzte Zeile der Tafel hängt nach 504 schief
    alt = next(o for o in bpy.context.scene.objects if o.type == 'FONT' and o.data.body.startswith('MEHRFACH')); e = leer('TaZeile', alt.parent, (-1.98, -.12, 3.45)); neu_ = schrift('MEHRFACH GEPRÜFT', .30, FETT, 0, eltern=e, dreh=(pi / 2, 0, 0), mats=[alt.data.materials[0]]); neu_.data.align_x = 'LEFT'; alt.hide_render = True
    h['zeile'] = lambda w: setattr(e, 'rotation_euler', (0, w, 0)); h['zeile'](.42 if tafel == 'schief' else 0)

    def ruhe(t, rot=0., hell=1.):
        p['portal'].pose(t, hell if rot < .5 else .001); h['rot'].pose(t, 1. if rot >= .5 else .001)
        for o in (p['portal'].li, p['portal'].l2): o.data.energy *= .22
        if klasse: h['pu'].pose(t)
        lebe(le, t)
        if gruppe:
            lebe(l, t); l.mimik(bl(l, t, 'offen'), 'smirk'); lebe(m, t, wind=.12); m.mimik(bl(m, t, 'offen'), 'strich'); lebe(f, t); f.mimik(bl(f, t, 'angst'), 'welle'); lebe(k, t); k.mimik(bl(k, t, 'genervt'), 'strich')
    h['ruhe'] = ruhe; return h


def vorlesen(le, t, **p):
    """Lehrer hält das Klemmbrett vor sich."""
    lebe(le, t, **{**dict(armL=(-.75, -.05, -.35), ellL=1.05, armR=(.05, .2, .5), ellR=.5), **p})


@szene(501)
def s501(z):
    h = hof(z); a = z.d * .56; hy = h

    def pose(t):
        h['ruhe'](t); k, l, m, f, le = (h[x] for x in ('k', 'l', 'm', 'f', 'le')); vorlesen(le, t); le.mimik('ernst', 'strich')
        for q, zi in ((l, (0, 10, 7)), (m, (0, 10, 7)), (f, (0, 10, 9))): schau(q, zi, .8)
        f.mimik('weit', 'o'); m.mimik(bl(m, t), 'klein'); lebe(k, t, kopf=(.22, .10, 0)); k.mimik('muede' if t % 1.9 < 1.5 else 'zu', 'klein')
    z.cam(0, (-10, -26, 4.6), (1.0, 6, 6.2), (-6.5, -23, 8.6), (1.2, 6, 6.0), linse=25, kurve='raus')
    z.cam(a, (-1.2, 5.0, 4.2), (1.6, -5, 4.0), (-.4, 4.0, 4.3), (1.8, -5, 4.0), linse=26); return pose


@szene(502)
def s502(z):
    h = hof(z); le = h['le']; b = z.bei('Prüfung') - .1; c = z.s[1]; e = z.bei('Dungeon') - .15

    def pose(t):
        h['ruhe'](t); x = weich(t, c - .1, c + .3); vorlesen(le, t, rumpf=(-.05, 0, .05 * S(t * 1.6)))
        if t < b: greif(le, 'R', rel(LEP, -.22, -1.5 - .15 * S(t * 2.4), -1.5, 4.0 + .12 * S(t * 4)), x=weich(t, .1, .5)); le.hand('R', 'offen')
        else: le.hand('R', 'zeige'); greif(le, 'R', rel(LEP, -.22, -1.15, -1.25, 5.0 + .14 * abs(S(t * 5))), x=x)
        le.mimik(bl(le, t, 'ernst'), z.mund(t)); schau(le, rel(LEP, 0, -1.5, -8, 4), .5); h['l'].mimik(bl(h['l'], t, 'froh'), 'grins'); schau(h['l'], h['m'].wurzel.location + Vector((0, 0, 4.4)), .7)
        h['m'].mimik('genervt', 'strich')
    z.cam(0, LEP + Vector((-3.0, -6.1, 1.5)), LEP + Vector((-1.2, 0, 4.1)), LEP + Vector((-2.5, -5.7, 1.7)), LEP + Vector((-1.0, 0, 4.2)), linse=23)
    z.cam(b, (-7.4, 0.2, 4.9), (-.5, -6.5, 4.0), (-6.4, .4, 4.9), (.6, -6.5, 4.0), linse=30)
    nah(z, c, LEP, -.22, x=-1.0, r=5.4, h=4.8, linse=32)
    z.cam(e, (-8.0, -3.2, 3.6), (-10.0, 3.6, 4.3), (-8.3, -2.2, 3.8), (-10.0, 3.6, 4.35), linse=34)
    z.cam(z.bei('betreten') - .1, (-4.5, -24, 8.2), (1.0, 6, 6.0), (-3.0, -21.5, 7.6), (1.2, 6, 5.9), linse=30); return pose


@szene(503)
def s503(z):
    h = hof(z); le = h['le']; l, f = h['l'], h['f']; a = z.bei('zehn') - .1; b = z.bei('und') - .05; c = z.bei('Ausgang') - .1
    ku, setze = E.energiekugel('Flamme503', r=.34, licht_st=90); flamme = leer('Fl')

    def pose(t):
        h['ruhe'](t); vorlesen(le, t); le.hand('R', 'offen'); greif(le, 'R', rel(LEP, -.22, -1.9, -1.0, 3.6 + .25 * S(t * 3.2)), x=.9); le.mimik(bl(le, t, 'ernst'), z.mund(t)); schau(le, (0, -6, 4), .6)
        x = raus(t, a + .15, a + .45) * (t < b + .05); lebe(l, t, rumpf=(0, 0, 0)); greif(l, 'R', rel(LP, pi, -.95, -1.35, 3.55)); l.hand('R', 'offen'); ku.location = handort(l, 'R') + Vector((0, 0, .75 + .05 * S(t * 9))); setze(x * (1 + .08 * S(t * 23))); l.mimik('froh' if x < .3 else 'offen', 'smirk'); schau(l, ku.location, .35)
        lebe(f, t, rumpf=(.06, 0, .04 * S(t * 31)), kopf=(.12, 0, .05 * S(t * 27))); f.mimik('angst', 'welle' if t % .4 < .2 else 'zaehne'); greif(f, 'R', rel(FP, pi, -.30, -1.0, 2.55)); greif(f, 'L', rel(FP, pi, .30, -1.0, 2.5))
    z.cam(0, LEP + Vector((-5.4, -4.6, 4.4)), LEP + Vector((.2, .4, 3.9)), LEP + Vector((-4.6, -4.9, 4.4)), LEP + Vector((.2, .4, 4.0)), linse=34)
    nah(z, a, LP, pi, x=-1.3, r=5.4, h=4.45, linse=38, bl_=1.2)
    nah(z, b, FP, pi, x=.8, r=4.6, h=3.72, linse=40)
    z.cam(c, LEP + Vector((-2.0, -5.6, 3.5)), LEP + Vector((-.3, 0, 4.2)), LEP + Vector((-1.8, -5.0, 3.6)), LEP + Vector((-.25, 0, 4.25)), linse=36); return pose


@szene(504)
def s504(z):
    """Die Zeile „MEHRFACH GEPRÜFT“ löst sich, das Portal zuckt rot. Nur Kael merkt es und gähnt."""
    h = hof(z); le, k = h['le'], h['k']; a = z.bei('mehrfach') - .1; b = z.s[1] - .12; r = z.bei('keinerlei'); g = max(z.sprich - .15, r + .9); los = a + (b - a) * .42; funk = E.Teilchen((-8.3, 2.9, 3.5), 12, los, 2.2, groesse=.05, st=4)

    def zuckt(t): u = t - r; return 1. if 0 <= u < .16 or .26 <= u < .62 or g + .05 <= t < g + .22 else 0.

    def pose(t):
        h['ruhe'](t, zuckt(t)); u = t - los; h['zeile'](0 if u < 0 else .42 * (1 - math.exp(-5 * u) * C(u * 15))); funk.pose(t)
        vorlesen(le, t); le.hand('R', 'offen'); le.hand('L', 'faust')
        if t >= b: lebe(le, t, armL=(-.45, -.75, -.3), ellL=.55, rumpf=(-.06, 0, 0), kopf=(0, -.10, 0)); greif(le, 'R', rel(LEP, -.22, -2.3, -1.0, 3.5 + .1 * S(t * 4)), x=weich(t, b, b + .3)); le.mimik('froh', z.mund(t, 'grins'))
        else: greif(le, 'R', rel(LEP, -.22, -1.1, -1.3, 4.4)); le.mimik(bl(le, t, 'ernst'), z.mund(t))
        x = weich(t, g - .05, g + .25); lebe(k, t, kopf=(-.24 * x, .06, 0), rumpf=(-.05 * x, 0, 0)); k.mimik('zu' if x > .55 else 'muede', 'schrei' if x > .45 else 'klein')
    z.cam(0, LEP + Vector((-.6, -6.0, 2.9)), LEP + Vector((-.3, 0, 4.2)), LEP + Vector((-.9, -5.4, 3.0)), LEP + Vector((-.3, 0, 4.25)), linse=32)
    z.cam(a, (-8.5, -2.6, 3.2), (-9.9, 3.6, 3.9), (-8.7, -1.9, 3.2), (-9.8, 3.6, 3.85), linse=36)
    z.cam(b, LEP + Vector((-2.6, -6.1, 1.9)), LEP + Vector((-1.9, 0, 4.6)), LEP + Vector((-2.5, -5.6, 2.0)), LEP + Vector((-1.8, 0, 4.6)), linse=20)
    nah(z, g, KP, pi, x=-.5, r=4.7, linse=38, vor=.2); return pose


@szene(505)
def s505(z):
    h = hof(z, tafel='schief'); le, l, m, f, k = (h[x] for x in ('le', 'l', 'm', 'f', 'k')); n = [z.bei(w) - .06 for w in ('Leon', 'Mira', 'Finn', 'Kael')]

    def pose(t):
        h['ruhe'](t); vorlesen(le, t, kopf=(.34, 0, .12), armL=(-.95, .05, -.1), ellL=1.1); le.hand('R', 'zeige'); greif(le, 'R', basis_matrix(le.brett) @ Vector((-.2, -.25, .35 - .12 * min(4, t * 1.4))), x=.9); le.mimik('ernst', z.mund(t))
        x = weich(t, n[0], n[0] + .22); lebe(l, t, kopf=(-.10 * x, 0, 0)); l.mimik('offen', 'grins')
        lebe(m, t, wind=.25); schau(m, rel(MP, pi, -1, -6, 4.5), weich(t, n[1], n[1] + .2)); m.mimik('offen', 'strich')
        x = feder(t, n[2], .12, 5, 7); lebe(f, t, huefte=(0, 0, abs(x)), rumpf=(-.05, 0, 0)); f.mimik('schock', 'o')
        x = weich(t, n[3] + .22, n[3] + .5); lebe(k, t, kopf=(.10, 0, 0)); k.mimik('zu' if t < n[3] + .2 else 'muede' if t < n[3] + .4 else 'genervt', 'strich')
    nah(z, 0, LEP, -.22, x=-1.5, r=6.0, h=4.3, linse=36, dz=-.2)
    nah(z, n[0], LP, pi, x=.9, r=4.7, linse=40, vor=.35); nah(z, n[1], MP, pi, x=-.9, r=4.5, h=4.43, linse=40, vor=.35); nah(z, n[2], FP, pi, x=.5, r=4.4, h=3.72, linse=40, vor=.35); nah(z, n[3], KP, pi, x=-.3, r=5.0, linse=40, vor=.3); return pose


DL, DK = pi / 2 + .15, -pi / 2 - .15      # Leon und Kael stehen sich gegenüber


def streit(z, **kw):
    """Leon hat sich zu Kael gedreht, Mira links dahinter, Finn rechts hinter Kael."""
    h = hof(z, tafel='schief', gruppen_licht=.9, **kw); h['l'].grund.update(drehung=DL, **P['locker']); h['k'].grund.update(drehung=DK); h['m'].grund.update(drehung=pi / 2 + .5); h['f'].grund.update(drehung=-pi / 2 - .5); return h


@szene(506)
def s506(z):
    h = streit(z); l, m, f, k = (h[x] for x in ('l', 'm', 'f', 'k')); a = z.s[1] - .1; b = z.bei('nutzlosen') - .1; c = z.bei('F-Rang') - .05; d = z.bei('schleppen') - .55

    def pose(t):
        h['ruhe'](t); q = weich(t, a - .25, a + .15)
        leb(l, t, (P['stolz'] if t < a else P['locker']), drehung=misch(pi, DL, q), kopf=(-.22 * (1 - q), .14 * (1 - q), 0)); l.mimik('genervt' if t < a else 'wuetend' if t > b else 'genervt', z.mund(t, 'schief'))
        if t >= a: schau(l, KP + Vector((0, 0, 4.6)), .8); l.hand('R', 'zeige'); greif(l, 'R', rel(LP, DL, -.5, -1.85, 3.9 + .1 * S(t * 9)), x=weich(t, b - .1, b + .15))
        schau(k, rel(KP, DK, -3, -5, 5.4), .5); k.mimik(bl(k, t, 'genervt'), 'strich'); f.mimik('angst', 'traurig'); schau(f, LP + Vector((0, 0, 4.5)), .7); schau(m, LP + Vector((0, 0, 4.5)), .8); m.mimik('wuetend', 'schmoll')
    nah(z, 0, LP, pi, x=.7, r=5.0, linse=38)
    z.cam(a, (1.2, 3.9, 4.3), (2.0, -5, 4.0), (1.7, 3.2, 4.3), (2.1, -5, 4.0), linse=30)
    z.cam(c, LP + Vector((-1.5, 2.9, 4.9)), KP + Vector((-.2, 0, 4.5)), LP + Vector((-1.2, 2.9, 4.9)), KP + Vector((-.2, 0, 4.5)), linse=40, blende=1.2, fokus=KP + Vector((0, 0, 4.6)))
    nah(z, max(d, c + .8), LP, DL, x=1.5, r=4.7, linse=38, vor=.3); return pose


@szene(507)
def s507(z):
    h = streit(z); f = h['f']; tr = Tropfen(f); a = z.bei('bestimmt') - .15
    f.grund.update(drehung=pi + .2)

    def pose(t):
        h['ruhe'](t); q = weich(t, a - .1, a + .25); lebe(f, t, kopf=(misch(.42, .02, q), 0, .04 * S(t * 30) * (1 - q)), rumpf=(.05, 0, .02 * S(t * 33))); d = .05 * S(t * 16)
        greif(f, 'R', rel(FP, pi + .2, -.20 + d, -.98, 2.50)); greif(f, 'L', rel(FP, pi + .2, .22 + d, -1.02, 2.38)); f.mimik('angst' if q < .6 else 'froh', z.mund(t, 'welle' if q < .6 else 'laecheln')); tr.pose(rampe(t, .1, z.d))
    nah(z, 0, FP, pi + .2, x=-.7, r=5.0, h=3.62, linse=38, tief=.35, vor=.9); return pose


@szene(508)
def s508(z):
    """Der weiße Rucksack klatscht Kael in die Arme."""
    h = streit(z, tasche_bei=None); l, k = h['l'], h['k']; a = z.bei('und') - .1; st = max(a + .25, z.bei('trägst') - .02); ru = rucksack(None, farbe=WEISSER['farbe'], gr=.95); H0 = rel(LP, DL, -.55, -1.45, 3.0); H1 = LP.lerp(KP, .63) + Vector((0, 0, 2.95))

    def pose(t):
        h['ruhe'](t); hol = weich(t, st - .28, st - .12) * (1 - weich(t, st - .12, st)); x = rampe(t, st - .12, st) ** 2; n = feder(t, st, .9, 2.4, 5); ab = weich(t, st + .55, st + .95)
        lebe(l, t, rumpf=(.16 * x * (1 - ab) - .10 * hol, 0, 0), ort=LP + Vector((.35 * x * (1 - ab), 0, 0)), drehung=DL + .9 * ab); schau(l, KP + Vector((0, 0, 4.6)), .9 * (1 - ab)); l.mimik('wuetend', z.mund(t, 'smirk'))
        p = misch(H0, H1, x); p = Vector(p) + Vector((-.5 * hol + .22 * max(0, n), 0, .25 * hol)); ru.location = p; ru.rotation_euler = (.06 * n, 0, misch(DL + pi, -pi / 2, x))
        for s_, v in (('R', -1), ('L', 1)):
            if ab < 1: greif(l, s_, p + Vector((-.45, -v * .80 * (1 if s_ == 'L' else 1), .05)), x=1 - ab)
        leb(k, t, (P['taschen'] if t < st - .08 else P['laden']), rumpf=(-.16 * max(0, n) - .03, 0, 0)); schau(k, p + Vector((0, 0, .4)) if st < t else LP + Vector((0, 0, 4.6)), .5); k.mimik('muede' if st < t < st + .22 else 'genervt', 'o' if st < t < st + .2 else 'strich')
        if t >= st - .08:
            for s_, v in (('R', 1), ('L', -1)): greif(k, s_, p + Vector((.05, v * .82, -.55)))
        m = h['m']; schau(m, KP + Vector((0, 0, 4.4)), .8); m.mimik('weit' if t > st else 'offen', 'klein')
    nah(z, 0, LP, DL, x=1.7, r=5.2, h=4.3, linse=34, vor=.3)
    z.cam(a, (2.0, 3.0, 4.0), (1.95, -4.7, 3.7), (2.0, 2.4, 3.9), (2.0, -4.7, 3.65), linse=32, bahn=erschuettert((2.0, 3.0, 4.0), (1.95, -4.7, 3.7), (2.0, 2.4, 3.9), (2.0, -4.7, 3.65), st, .16)); return pose


@szene(509)
def s509(z):
    h = streit(z, tasche_bei=None); k = h['k']; ru = rucksack(None, farbe=WEISSER['farbe'], gr=.95); d = -pi / 2 - .45; h['l'].grund.update(ort=LP + Vector((-5, 8, 0)))

    def pose(t):
        h['ruhe'](t); p = rel(KP, d, 0, -1.22, 2.95); ru.location = p; ru.rotation_euler = (0, 0, d); lebe(k, t, drehung=d)
        for s_, v in (('R', -1), ('L', 1)): greif(k, s_, rel(KP, d, v * .80, -1.18, 2.45))
        k.mimik('genervt', z.mund(t, ruhig=True))
    nah(z, 0, KP, d, x=.35, r=5.2, h=4.35, linse=38, vor=.15, w=.6); return pose


def zu_zweit(z):
    """Mira ist zu Kael getreten, Leon steht schon weiter vorn am Portal."""
    h = hof(z, tafel='schief', tasche_bei='kael', gruppen_licht=.95); M_ = Vector((-.3, -4.2, 0)); h['M'], h['dm'], h['dk'] = M_, pi / 2 + .05, -pi / 2 - .3
    h['m'].grund.update(ort=M_, drehung=h['dm']); h['k'].grund.update(drehung=h['dk'], **P['locker']); h['l'].grund.update(ort=(-3.4, 3.0, .7), drehung=pi); h['f'].grund.update(drehung=pi + .6); return h


@szene(510)
def s510(z):
    h = zu_zweit(z); m, k = h['m'], h['k']; M_, dm = h['M'], h['dm']; a = z.bei('gefallen') - .1

    def pose(t):
        h['ruhe'](t); x = raus(t, .05, .4); lebe(m, t, wind=.25, rumpf=(.07 * x, 0, 0)); schau(m, KP + Vector((0, 0, 4.66)), .85)
        for s_, v in (('R', -1), ('L', 1)): m.hand(s_, 'offen'); greif(m, s_, rel(M_, dm, v * 1.55, -1.15, 2.75 + .10 * S(t * 7)), x=x)
        m.mimik('weit' if t < .5 else 'wuetend', z.mund(t, 'schmoll')); schau(k, rel(KP, h['dk'], -2, -5, 4.9), .6); k.mimik(bl(k, t, 'genervt'), 'strich')
    nah(z, 0, M_, dm, x=1.5, r=5.0, h=4.35, linse=36, vor=.5)
    z.cam(a, M_ + Vector((-1.3, 3.1, 4.8)), KP + Vector((-.3, 0, 4.4)), M_ + Vector((-1.0, 3.1, 4.8)), KP + Vector((-.3, 0, 4.4)), linse=36, blende=1.1, fokus=KP + Vector((0, 0, 4.6))); return pose


@szene(511)
def s511(z):
    h = zu_zweit(z); m, k = h['m'], h['k']; M_, dm, dk = h['M'], h['dm'], h['dk']; e = z.sprich + .02

    def pose(t):
        h['ruhe'](t); leb(k, t, P['taschen'], kopf=(0, .05, 0)); schau(k, M_ + Vector((0, 0, 4.5)), .7); k.mimik(bl(k, t, 'muede') if t < z.sprich * .8 else 'zu', z.mund(t, 'laecheln', ruhig=True)); schau(m, KP + Vector((0, 0, 4.6)), .85); m.mimik('zu' if .12 < t - e < .20 else 'leer', 'klein')
    nah(z, 0, KP, dk, x=-.9, r=5.0, linse=40, vor=.3, w=.6)
    nah(z, e, M_, dm, x=1.0, r=4.5, h=4.43, linse=42, vor=.1, w=.4); return pose


@szene(512)
def s512(z):
    """Kapuze auf, vier Silhouetten gehen ins Blau."""
    h = hof(z, tafel='schief', tasche_bei='kael', gruppen_licht=.0, lehrer_licht=0); k, l, m, f = h['k'], h['l'], h['m'], h['f']; a = z.d * .36; zu_ = a * .55; licht3(KP + Vector((0, 0, 4.4)), .95, pi, abstand=8)
    h['le'].grund.update(ort=(8.6, 5.4, .35), drehung=-pi / 2 - .9); SO = [(o, o.data.energy) for o in bpy.context.scene.objects if o.type == 'LIGHT' and o.data.type == 'SUN']; B = ((l, -2.6, 1.5, -.9, 0.), (m, 2.5, .5, .8, .42), (f, -3.0, -1.4, -.6, .95), (k, 2.3, -3.0, .5, 1.45)); v = 6.2

    def pose(t):
        h['ruhe'](t, hell=1. if t < a else 1.0 + .03 * S(t * 20)); u = t - a; welt(1 if u < 0 else .42)
        for o, e in SO: o.data.energy = e * (1 if u < 0 else .10)
        if u < 0:
            x = weich(t, .02, zu_ - .05) * (1 - weich(t, zu_ + .12, a)); lebe(k, t, kopf=(.16 * weich(t, zu_ - .1, zu_ + .1), 0, 0)); k.kapuze(t >= zu_); k.mimik('genervt', 'strich')
            for s_, v_ in (('R', -1), ('L', 1)): greif(k, s_, rel(KP, pi, v_ * .95, misch(.35, -.25, weich(t, zu_ - .25, zu_ + .05)), 5.0), x=x, pol=(v_, .3, -.6))
            for o in (l, m, f): o.wurzel.location.z = 0
            l.wurzel.location = (-4.5, 2.5, .0); m.wurzel.location = (-6.5, -1.0, 0); f.wurzel.location = (8.5, -1, 0); return
        k.kapuze(True)
        for o, x0, y0, x1, _ in B:
            y = y0 + v * u; q = weich(y, -2.0, 8.2); r_ = math.hypot(misch(x0, x1, q), y - 10); g = .70 * weich(-r_, -10.1, -9.3) if r_ > 9.3 else .70
            lebe(o, t, **o.gehen(t + x0, 1.45, .55), wind=.3, drehung=pi, ort=(misch(x0, x1, q), y, g if y < 10.3 else -90))
        lebe(h['le'], t, armR=(-.4, .9, .2), ellR=1.9)
    nah(z, 0, KP, pi, x=-.7, r=5.1, linse=36, vor=.4)
    z.cam(a, (-1.0, -7.9, 1.6), (0, 9, 6.0), (-.5, -6.9, 1.8), (0, 9, 6.0), linse=23); return pose


# ------------------------------------------------------------ Kristallhöhle
def grotte(z, rot=0., wer='lmfk', portal=True, licht_=1., tor=False, dicht=1.):
    """Höhle mit den vieren an ihren Plätzen. rot = 0 blau, 1 rot. ruhe(t, rot, hell, portal)."""
    h = W.hoehle(portal=portal, tuer=tor, dicht=dicht); g = dict(h=h); O = dict(l=LH, m=MH, f=FH, k=KH); fn = dict(l=leon, m=mira, f=finn, k=lambda: kael(True)); ha = dict(l='stolz', m='locker', f='locker', k='handy')
    for x in wer: g[x] = fn[x](); grund(g[x], ort=O[x], drehung=pi, **P[ha[x]])
    if 'k' in wer: tasche(g['k']); g['hy'], g['hl'] = handy(None, gr=1.05, bild='spiel'); g['hl'].data.energy = 26
    f_ = ROT if rot > .5 else dict(warm=(1, .80, .60), kalt=(.30, .62, 1))
    if licht_: g['gl'] = [licht3(O[x] + Vector((0, 0, 4.0)), dict(l=.30, m=.07, f=.42, k=.42)[x] * licht_, pi, abstand=7, **f_) for x in wer]

    def ruhe(t, ro=rot, hell=1., po=0. if rot > .5 else 1.):
        h['rot'](ro, hell); h['staub'].location = (.3 * S(t * .4), .2 * t, .2 * S(t * .5))
        if portal: h['portal'].pose(t, po)
        for x in wer: lebe(g[x], t, wind=.1)
        if 'l' in wer: g['l'].mimik(bl(g['l'], t), 'smirk')
        if 'm' in wer: g['m'].mimik(bl(g['m'], t), 'strich')
        if 'f' in wer: g['f'].mimik(bl(g['f'], t, 'angst'), 'welle')
        if 'k' in wer: ins_gesicht(g['k'], g['hy']); g['k'].mimik(bl(g['k'], t, 'genervt'), 'strich')
    g['ruhe'] = ruhe; return g


@szene(513)
def s513(z):
    g = grotte(z); l, m, f, k = (g[x] for x in 'lmfk'); a = z.d * .58

    def pose(t):
        g['ruhe'](t); q = S(t * .9) * .5
        schau(l, LH + Vector((-5, 9, 9)), .8); l.mimik('offen', 'o'); schau(m, MH + Vector((3 + 5 * q, 9, 6.5)), .8); m.mimik('weit', 'laecheln'); schau(f, FH + Vector((-4, 8, 10)), .9); f.mimik('weit', 'a'); greif(f, 'R', rel(FH, pi, -.5, -1.3, 2.9)); f.hand('R', 'offen')
    z.cam(0, (4.8, 6.5, 2.4), (-.3, -14, 6.4), (2.2, 3.6, 2.8), (-.2, -14, 5.9), linse=23, kurve='raus')
    z.cam(a, (4.4, -3.6, 3.9), (1.5, -10.6, 4.2), (3.5, -3.3, 3.9), (1.3, -10.6, 4.3), linse=34); return pose


class Zaehler:
    """Kleines Systemfenster oben links im Bild, hängt an der Kamera der Einstellung."""

    def __init__(s, z, k):
        s.f = Fenster([('MONSTER', .34, 'm'), ('0 / 10', .62, 'titel')], 'blau', 2.5); ka = z.einst[k]['ka']; d = 2.; x = 18 / ka.data.lens * d; w = s.f.wurzel; w.parent = ka; w.location = (-x * .74, x * .385, -d); w.rotation_euler = (-pi / 2, 0, 0); w.scale = (x * .165,) * 3; s.f.le = 0; s.k, s.z = k, z

    def pose(s, t, n, wann=-9):
        s.f.zahl(1, '%d / 10' % n); s.f.pose(t, -9, -9); s.f.innen.scale = (1 + feder(t, wann, .22, 3, 7),) * 3
    def weg(s): s.f.pose(0, auf=9)


class Puff:
    """Kleine Explosion: Feuerball, Funken, Druckring."""

    def __init__(s, name, ort, zeit, gr=1., eis=False):
        c = (.45, .80, 1) if eis else (1, .42, .08); s.t0, s.gr = zeit, gr; s.T = E.Teilchen(ort, 26, zeit, 9 * gr, 'funken', c, 4, .15 * gr, streu=1.2, dauer=.7, saat=len(name)); s.e, s.setze = E.energiekugel(name, (.9, .97, 1) if eis else (1, .88, .5), c, 2.2, 1., 1600 * gr, ort=ort); s.r = E.druckring(ort, zeit, 3.2 * gr, .35, c, 2.5)

    def pose(s, t): x = t - s.t0; s.setze(0 if x < 0 or x > .42 else s.gr * 1.75 * raus(x, -.02, .14) * (1 - weich(x, .12, .42))); s.T.pose(t); s.r(t)


@szene(514)
def s514(z):
    """Montage: acht schnelle Einstellungen, ganz hinten Kael am Handy."""
    g = grotte(z, licht_=0); l, m, f, k = (g[x] for x in 'lmfk'); G1, G2 = Gestell(.62, 7, warm=(1, .80, .60), kalt=(.30, .62, 1)), Gestell(.85, 7, warm=(1, .80, .60), kalt=(.30, .62, 1)); M = [Kleinmonster(i, 1.15 + .1 * (i % 2), i) for i in range(4)]; ML = licht('AREA', (0, 0, 9), 500, (.7, .85, 1), 6)
    u = z.d / 8.; A = [0, .85 * u, 2.0 * u, 3.1 * u, 4.55 * u, 5.55 * u, 6.55 * u]; WEG = (0, 0, -90)
    t1, t2 = A[1] + .42, A[1] + .84; P1, P2 = Vector((3.7, -2.4, 2.1)), Vector((.4, .6, 2.2)); F1, s1 = E.energiekugel('Ball1', r=.55, licht_st=700); F2, s2 = E.energiekugel('Ball2', r=.55, licht_st=700); X = [Puff('PuffA', P1, t1, .62), Puff('PuffBB', P2, t2, .62)]
    OL, OM = Vector((-1.5, -6.5, 0)), Vector((1.8, -6.5, 0)); te = A[2] + .48; Z1, Z2 = Vector((1.2, -.2, 0)), Vector((-3.6, -3.3, 0)); za = []
    for zi, sa in ((Z1, 1), (Z2, 2)):
        rnd = random.Random(sa); von = OM + Vector((-.9, 1.6, 0))
        for i in range(9): q = (i + 1) / 10; o = eiszapfen('Za', rnd.uniform(.9, 1.9) * (.6 + .5 * q), .26, ort=von.lerp(zi, q) + Vector((rnd.uniform(-.3, .3), rnd.uniform(-.2, .2), -.05)), saat=i + sa); o.rotation_euler = (rnd.uniform(-.45, .1), rnd.uniform(-.4, .4), 0); za.append((o, te - .32 + .32 * q + .10 * (sa - 1)))
    X += [Puff('PuffCCC', Z1 + Vector((0, 0, 2)), te, .35, True), Puff('PuffDDDD', Z2 + Vector((0, 0, 2)), te + .12, .35, True)]
    vor = set(bpy.context.scene.objects); E.feuer([(C(2 * pi * i / 12), S(2 * pi * i / 12), 0, 2.6) for i in range(12)]); FL = [o for o in bpy.context.scene.objects if o not in vor]; tr = A[4] + .30; RI = E.druckring((0, -6, 1.2), tr, 8, .5, (1, .45, .1), 2.5); R_ = Vector((0, -6, 0)); RL = licht('POINT', (0, -6, 3), 0, (1, .45, .12), 2)
    FO = Vector((3.2, -8.2, 0)); tf = A[5] + .36; MF = Vector((-5.2, -10.2, 0)); X += [Puff('PuffEEEEE', FO + Vector((-2.6, 3.4, 3.4)), tf, .3, True)]; tb = tf + .30
    tl = A[6] + .45; X += [Puff('PuffFFFFFF', Vector((3.9, -3.6, 2.2)), tl, .65), Puff('PuffGGGGGGG', Vector((-5.8, -8.4, 2.0)), tl + .45, .6)]

    def flieg(F, s_, von, nach, ab, an, t): x = rampe(t, ab, an); F.location = Vector(von).lerp(Vector(nach), x); s_(0 if t < ab - .18 or t >= an else weich(t, ab - .18, ab) * (1 + .1 * S(t * 40)))

    def pose(t):
        g['ruhe'](t, hell=.9); i = sum(t >= a for a in A) - 1; c = t - A[i]; [p.pose(t if e_ == i else -9) for p, e_ in zip(X, (1, 1, 2, 2, 5, 6, 6))]; RI(t)
        for o in (l, m, f, k): o.wurzel.location = WEG
        for o in M: o.eis(False); o.wurzel.rotation_euler = (0, 0, 0); o.pose(t, ort=WEG)
        for o, ab in za: o.scale = (max(.001, raus(t, ab, ab + .12)),) * 3; o.hide_render = not (i == 2 and t >= ab)
        for o in FL: o.hide_render = True
        flieg(F1, s1, (-.5, -4.5, 3.9), P1, t1 - .17, t1, t); flieg(F2, s2, (-2.4, -4.5, 3.9), P2, t2 - .17, t2, t); RL.data.energy = 0; G2(WEG, 0, 0); hyp = g['hy']; hyp.location = WEG; g['hl'].data.energy = 0; ML.location = (0, 2, 9)
        def handy_an(): ins_gesicht(k, hyp); g['hl'].data.energy = 26; k.mimik(bl(k, t, 'genervt'), 'strich')
        if i == 0:
            for j, o in enumerate(M): q = (c * 1.5 + j * .27) % 1; o.pose(t, huepf=0, ort=((-4.6, -1.5, 1.7, 4.9)[j] * (1 - .12 * c), 12.5 - 2.2 * (j % 2) - 10.5 * c, 2.6 * 4 * q * (1 - q)), drehung=.06 * (j - 1.5)); o.k.rotation_euler = (.25 * (q - .5), 0, 0)
            ML.location = (0, 1, 7); G1((0, 4, 0), 0, .5)
        elif i == 1:
            a, b = weich(t, t1 - .42, t1 - .28) * (1 - weich(t, t1 - .24, t1 - .14)), weich(t, t2 - .36, t2 - .26) * (1 - weich(t, t2 - .24, t2 - .14)); lk = t > t1 + .06; leb(l, t, P['wirft'], ort=OL, drehung=pi + .25 * (1 if lk else -1), wind=.5)
            greif(l, 'R', rel(OL, pi, -1.0, misch(-2.1, .6, a), misch(3.9, 4.6, a)), x=0 if lk else 1); greif(l, 'L', rel(OL, pi, .9, misch(-2.1, .6, b), misch(3.9, 4.6, b)), x=1 if lk else 0); [l.hand(s_, 'offen') for s_ in 'RL']; l.mimik('wuetend', 'grins'); G1(OL, pi)
            for o, zi, tt, v in ((M[0], P1, t1, 1), (M[1], P2, t2, -1)):
                x = (t - tt); o.pose(t, huepf=0, ort=zi + Vector((v * .9 * -x * 1.6, 6.0 * -x, -1.1 - 4 * x * x)) if x < 0 else zi + Vector((v * 3 * x, 14 * x, -1.1 + 6 * x - 10 * x * x)), drehung=0); o.wurzel.rotation_euler = (-9 * max(0, x), 0, 0)
                if x > .5: o.wurzel.location = WEG
        elif i == 2:
            x = raus(t, te - .42, te - .25); leb(m, t, P['wirft'], ort=OM, drehung=pi, wind=.9); greif(m, 'R', rel(OM, pi, -.7, -2, misch(4.6, 3.3, x))); m.hand('R', 'offen'); m.mimik('ernst', 'strich'); G1(OM, pi)
            for o, zi, ab in ((M[2], Z1, te), (M[3], Z2, te + .12)):
                x = t - ab; fest = x >= 0; hh = 2.0 if not fest else max(0., 2.0 - 9 * max(0, x - .12) ** 2); o.pose(ab if fest else t, huepf=0, ort=zi + Vector((0 if o is M[2] else 5 * min(0, x), (7 if o is M[2] else 1.5) * max(0, -x), (hh + 2.5 * max(0, -x) * (1 - 2.5 * max(0, -x))) if not fest else hh)), drehung=.1); o.eis(fest); o.wurzel.rotation_euler = (.16 if fest else 0, .05, .1)
        elif i == 3:
            y = -19.6 + 4.3 * c; qx = math.exp(-((y + 15.3) / 1.9) ** 2); O = Vector((-.2 + 3.0 * qx, y, 0)); lebe(k, t, **{**k.gehen(t, 1.1, .45), **{n: P['handy'][n] for n in ('armR', 'ellR', 'kopf')}}, ort=O, drehung=pi - 1.0 * 2 * (-(y + 15.3) / 1.9 ** 2) * qx * .55); handy_an(); G1(O, pi, 1.1)
            mo = Vector((-.3, -15.2, 0)); d_ = zu(mo, O); d_ = d_ if d_ > -2.8 else d_ + 2 * pi; o = M[1]; o.pose(t, huepf=.35 if y < -16.5 else .05, ort=mo, drehung=d_, tempo=3.2); ML.location = (-2, -9, 7)
        elif i == 4:
            x = weich(t, tr - .25, tr + .22); lebe(l, t, ort=R_, drehung=pi + 2 * pi * x - .9, wind=1, armR=(-1.5, .9, .2), armL=(-1.5, -.9, -.2), ellR=.1, ellL=.1, beinR=.3, beinL=-.4, knieL=.4, knieR=.3, huefte=(0, 0, -.15)); l.mimik('froh', 'schrei' if t > tr - .1 else 'grins'); G1(R_, pi - .5); q = t - tr; RL.data.energy = 9000 * max(0, 1 - abs(q - .1) / .4)
            for j, o in enumerate(FL): r_ = 1.2 + 9 * max(0, q); w = 2 * pi * j / 12 + .3; o.hide_render = not 0 <= q < .5; o.location = R_ + Vector((C(w) * r_, S(w) * r_, 0)); o.scale = (max(.01, S(pi * rampe(q, 0, .5))),) * 3
            for j, w in enumerate((.5, 2.3, 4.3)):
                tt = tr + .18; x = t - tt; r_ = 3.6 + 5 * max(0, -x) if x < 0 else 3.6 + 10 * x; n = Vector((C(w), S(w), 0)); M[j].pose(t, huepf=.8 if x < 0 else 0, ort=R_ + n * r_ + Vector((0, 0, max(0, 9 * x - 13 * x * x) if x > 0 else 0)), drehung=zu(n, (0, 0)))
                if x > 0: M[j].wurzel.rotation_euler = (-8 * x, 0, zu(n, (0, 0)))
        elif i == 5:
            lebe(f, t, **{**P['kniet'], **{n: P['laden'][n] for n in ('armR', 'armL', 'ellR', 'ellL')}}, ort=FO, drehung=pi - .75, rumpf=(.1, 0, .05 * S(t * 40))); f.mimik('kneif' if t < tb + .12 else 'weit', 'schrei' if t < tf + .1 else 'welle' if t < tb + .12 else 'o'); G1(FO, pi); o = M[0]; x = t - tf; zi = FO + Vector((-2.6, 2.6, 0)); fest = x >= 0
            hh = 2.2 + 3 * min(0, x) * -1 * (1 + 2.5 * min(0, x)) if not fest else max(0., 2.2 - 24 * max(0, t - tb + .02) ** 2); o.pose(tf if fest else t, huepf=0, ort=zi + Vector((0, 8.5 * max(0, -x), hh)), drehung=.6); o.eis(fest); o.wurzel.rotation_euler = (.2 * (1 - weich(t, tb, tb + .25)), 0, .6)
            leb(m, t, P['zeigt'], ort=MF, drehung=zu(MF, zi), wind=.5); m.hand('R', 'offen'); m.mimik('ernst', 'strich'); G2(MF, zu(MF, zi), .7)
        else:
            O = Vector((.5, -19.5 + 4.2 * c, 0)); lebe(k, t, **{**k.gehen(t, 1.1, .45), **{n: P['handy'][n] for n in ('armR', 'ellR', 'kopf')}}, ort=O, drehung=pi); handy_an(); G1(O, pi, 1.25); LO = Vector((-3.5, -7.4, 0)); dl = pi / 2 + .5; x = t - tl
            leb(l, t, P['wirft'], ort=LO, drehung=dl, wind=.8); greif(l, 'R', rel(LO, dl, -.9, misch(.4, -2, weich(t, tl - .28, tl - .15)), 4.0)); l.hand('R', 'offen'); l.mimik('froh', 'schrei'); flieg(F1, s1, rel(LO, dl, -.9, -2, 4), (3.9, -3.6, 2.2), tl - .15, tl, t); G2(LO, dl, .6)
            M[1].pose(t, huepf=.7 if x < 0 else 0, ort=Vector((3.9, -3.6, 0)) + (Vector((7 * x, 2 * x, max(0, 9 * x - 12 * x * x))) if x > 0 else Vector((0, 0, 0))), drehung=-pi / 2)
            if x > 0: M[1].wurzel.rotation_euler = (0, 7 * x, -pi / 2)
            M[3].pose(0, huepf=0, ort=(4.6, -12.5, 0), drehung=-.4); M[3].eis(True); M[2].pose(0, huepf=0, ort=(-4.4, -14, 0), drehung=.3); M[2].eis(True)
        n, wann = {0: (0, -9), 1: (1, -9), 2: (3, -9), 3: (4, -9), 4: (4, -9), 5: (7, -9), 6: (8, -9)}[i]
        for ab, nn in ((t1, 1), (t2, 2), (te, 3), (te + .12, 4), (tr + .18, 7), (tf, 8), (tl, 9)):
            if t >= ab: n, wann = nn, ab
        n = n if t >= t1 else 0; [q.weg() for q in ZA]; ZA[i].pose(t, n, wann)
    z.cam(A[0], (.4, -3.0, 1.1), (0, 8, 2.4), (.2, -4.6, 1.3), (0, 8, 2.4), linse=24)
    z.cam(A[1], LP, LP, linse=29, bahn=erschuettert((7.4, 5.6, 2.3), (.2, -3.4, 3.0), (6.6, 5.9, 2.4), (.2, -3.4, 2.9), t1, .2))
    z.cam(A[2], (-7.0, 4.4, 2.2), (.5, -3.2, 2.9), (-6.3, 5.0, 2.2), (.5, -3.0, 2.8), linse=29)
    z.cam(A[3], (-2.6, -5.8, 3.9), (.8, -16.5, 3.3), (-2.4, -5.6, 3.9), (2.0, -16, 3.4), linse=33, w=.5)
    z.cam(A[4], (0, 0, 0), (0, 0, 0), linse=24, bahn=bogen((0, -6, 0), 9.5, pi + .5, pi - .25, 2.4, 3.4, ziel=(0, -6, 2.9)))
    z.cam(A[5], LP, LP, linse=27, bahn=erschuettert((7.8, -3.4, 2.5), (.9, -7.3, 2.8), (7.4, -3.4, 2.5), (1.0, -7.3, 2.7), tb + .17, .2))
    z.cam(A[6], (.3, 2.0, 3.3), (.2, -14, 3.9), (.3, .8, 3.4), (.25, -14, 3.8), linse=32); ZA = [Zaehler(z, i) for i in range(7)]; return pose


@szene(515)
def s515(z):
    """Leon posiert auf einem besiegten Monster."""
    g = grotte(z); l, m, f, k = (g[x] for x in 'lmfk'); a = z.s[1] + .0; b = z.bei('Dungeon') - .1; c = z.bei('Kinderspiel') - .1; mo = Kleinmonster(1, 1.15, 2); O = LH + Vector((0, 0, 1.72)); ei = [Kleinmonster(i, 1.1, i) for i in (0, 3)]; ku, setze = E.energiekugel('Spiel', r=.32, licht_st=180); rote = licht('POINT', (-9, -3, 3), 0, (1, .05, .03), 1.)

    def pose(t):
        g['ruhe'](t); mo.pose(0, huepf=0, ort=LH + Vector((0, -.75, 1.0)), drehung=0); mo.wurzel.rotation_euler = (pi / 2 - .0, 0, pi); mo.wurzel.location = LH + Vector((0, -1.15, .84)); [o.pose(0, huepf=0, ort=p, drehung=d) or o.eis(True) for o, p, d in zip(ei, ((-.5, -13.6, 0), (6.9, -12.4, 0)), (.3, -.5))]
        leb(l, t, P['stolz'], ort=O, rumpf=(-.08, 0, .05 * S(t * 2))); x = weich(t, b - .2, b + .2)
        greif(l, 'R', rel(O, pi, -1.1, -1.35, 3.6), x=x); l.hand('R', 'offen' if x > .5 else 'faust'); ku.location = handort(l, 'R') + Vector((0, 0, .6 + .55 * abs(S((t - b) * 5)))); setze(x * (1 + .08 * S(t * 31))); l.mimik('froh' if t < z.s[1] else 'offen', z.mund(t, 'grins'))
        leb(m, t, P['stolz']); schau(m, O + Vector((0, 0, 4.5)), .8); m.mimik('genervt', 'schief'); leb(f, t, HALTUNG['klatscht']); q = abs(S(t * 13)); greif(f, 'R', rel(FH, pi, -.12 - .22 * q, -1.25, 2.9)); greif(f, 'L', rel(FH, pi, .12 + .22 * q, -1.25, 2.9)); [f.hand(s_, 'offen') for s_ in 'RL']; schau(f, O + Vector((0, 0, 4)), .8); f.mimik('froh', 'laecheln')
        rote.data.energy = 2600 * (1 if c + .30 < t < c + .38 or c + .48 < t < c + .56 or t > z.d - .12 else 0)
    z.cam(0, LH + Vector((4.0, 8.8, 1.9)), LH + Vector((.4, 0, 3.5)), LH + Vector((3.1, 8.0, 2.0)), LH + Vector((.3, 0, 3.6)), linse=25)
    z.cam(max(z.s[1] + .25, .9), (-1.2, -2.5, 4.3), (1.9, -10, 3.7), (-.8, -2.8, 4.3), (2.0, -10, 3.7), linse=33)
    nah(z, b, O, pi, x=-1.2, r=5.6, h=4.45, linse=35, tief=.5, vor=.6); return pose


def beben(t, a=0., st=.14): return Vector((S(t * 47), S(t * 39 + 1), S(t * 55 + 2))) * st * (1 if t >= a else 0)


@szene(516)
def s516(z):
    """Beben, das Portal fällt in sich zusammen, die Kristalle werden rot."""
    g = grotte(z, licht_=0); l, m, f, k = (g[x] for x in 'lmfk'); G = [Gestell((.34, .16, .42, .42)[i], 7, warm=(1, .80, .60), kalt=(.30, .62, 1)) for i in range(4)]; D = z.d; b, c, e = D * .27, D * .52, D * .76; zu_ = b + (c - b) * .78; rnd = random.Random(4); T = [E.Teilchen((rnd.uniform(-6, 6), rnd.uniform(-16, 4), 17), 16, .05 + .22 * i, 2.0, 'brocken', groesse=.20, richtung=(0, 0, -1), mats=[mat('Steinchen', (.05, .06, .09), rau=.9)], dauer=1.9, saat=i) for i in range(5)]; B = E.druckring((0, -25.5, 6.2), zu_, 7, .4, (.4, .75, 1), 3, (0, 0, 0))

    def pose(t):
        ro = weich(t, c + .08, c + .36); fl = .35 if t < c + .12 and S(t * 50) > .5 and t > b else 1.; warn = 1 if t < e else .62 + .55 * abs(S((t - e) * 7)); x = 1 if t < b else 1 - weich(t, b + .1, zu_) ** 1.5; x = x + .12 * S(t * 38) * (b < t < zu_ - .1); g['ruhe'](t, ro, fl * warn, max(0., x) if t < zu_ else 0.); [o.pose(t) for o in T]; B(t); w = beben(t, 0, .05)
        for q, O, gg in zip((l, m, f, k), (LH, MH, FH, KH), G): gg(O, pi, .9 if t < e else .75 + .35 * warn, ro); q.wurzel.location = O + Vector((w.x, w.y, 0))
        if t < b:
            x = raus(t, .15, .5); leb(l, t, P['laden'], rumpf=(.1, .10 * S(t * 15), 0)); l.mimik('schock', 'o'); schau(l, LH + Vector((3, 6, 12)), x); schau(m, (0, 4, 15), x); m.mimik('weit', 'klein'); leb(f, t, HALTUNG['mund_zu'], rumpf=(.1, .1 * S(t * 19), 0)); f.mimik('angst', 'schrei')
        elif t < c:
            for q, O, d in ((l, LH, -.25), (m, MH, .05), (f, FH, .15)): lebe(q, t, drehung=d, wind=.9 * (t < zu_), **P['laden'])
            lebe(k, t, drehung=pi)
        else:
            schau(l, (0, 10, 9 - 5 * (t > e)), .7); l.mimik('schock', 'zaehne'); schau(m, (4, 10, 10 - 6 * (t > e)), .7); m.mimik('weit', 'klein'); f.mimik('weit', 'schrei'); greif(f, 'R', rel(FH, pi, -.75, -.5, 4.2)); greif(f, 'L', rel(FH, pi, .75, -.5, 4.2))
        ins_gesicht(k, g['hy'])
    def b1(x, t): w = beben(t); return tuple(Vector(misch((2.6, 2.6, 3.2), (2.0, 1.8, 3.2), x)) + w), (-.2, -10, 4.6), .02 * S(t * 31)
    def b2(x, t): w = beben(t, 0, .08); return tuple(Vector(misch((-2.3, .2, 4.9), (-2.2, -2.2, 5.0), x)) + w), (-.5, -26, 5.7), 0.
    def b3(x, t): w = beben(t, 0, .10); return tuple(Vector(misch((-1.5, 2, 3.6), (0, 11, 4.0), x)) + w), (1.5, 42, 7.0), .05 * x
    z.cam(0, (0, 0, 0), (0, 0, 0), linse=27, bahn=b1); z.cam(b, (0, 0, 0), (0, 0, 0), linse=30, bahn=b2); z.cam(c, (0, 0, 0), (0, 0, 0), linse=20, bahn=b3)
    z.cam(e, (.2, -.6, 4.2), (-.1, -10, 4.0), (.0, -1.3, 4.2), (-.1, -10, 4.0), linse=25); return pose


def warnung(t): return .62 + .5 * abs(S(t * 4.2))


@szene(517)
def s517(z):
    g = grotte(z, 1.); a = z.s[1] - .05; e = z.bei('erkannt') + .1; f = Fenster([('WARNUNG', 1.05, 'titel'), ('UNBEKANNTE', .50, 'm'), ('DUNGEON-MUTATION', .70, 'titel'), ('ERKANNT', .50, 'm')], 'rot', 4.9, kopf='SYSTEM'); O = Vector((0, .5, 6.4)); f.wurzel.location = O

    def pose(t):
        g['ruhe'](t, hell=warnung(t)); tip = .0 if t < .16 else t - .16 if t < a else a - .16; f.pose(t, -.2, tip, tempo=46, flackern=.05 if t > .4 else 0); f.wurzel.scale = (1.5 + .018 * S(t * 26),) * 3
        for x in 'lmf': schau(g[x], O, .9)
        g['m'].wurzel.location.z = -90 if a <= t < e else 0; g['m'].mimik('weit', 'klein')
    z.cam(0, (-2.2, -16.5, 7.6), (0, 0, 5.0), (-1.6, -15.9, 7.5), (0, 0, 5.1), linse=29)
    z.cam(a, O + Vector((.9, -13.2, -.5)), O, O + Vector((.3, -12.2, -.2)), O, linse=35)
    nah(z, e, MH, pi, x=-.8, r=4.9, h=4.43, linse=38, vor=.5); return pose


@szene(518)
def s518(z):
    """Jeder Rang schlägt ein: E, C, A, S, SS."""
    g = grotte(z, 1.); l, m, f, k = (g[x] for x in 'lmfk'); D = z.d; O = Vector((0, 1.5, 7.2)); ab = [D * x for x in (0., .15, .36, .56, .73)]; ge = [D * .28, D * .48]; F_ = [(.25, 1, .45), (.30, .75, 1), (1, .55, .10), (1, .80, .18), (1, .06, .03)]
    ra = Fenster([('', 2.4, 'm')], 'rot', 4.7, h=4.3, kopf='DUNGEON-RANG'); ra.wurzel.location = O; B = []
    for i, tx in enumerate(('E', 'C', 'A', 'S', 'SS')): e = leer('Bu', ort=O + Vector((0, -.12, -.25))); o = schrift(tx, 5.2, TITEL, .12, eltern=e, dreh=(pi / 2, 0, 0), mats=[leuchtmat('Rang%d' % i, F_[i], 1.0)]); o.data.align_y = 'CENTER'; li = licht('POINT', (0, -2.5, 0), 0, F_[i], 2, eltern=e); B.append((e, o, li, E.druckring(O + Vector((0, -.2, 0)), ab[i] + .1, 8 + 5 * (i == 4), .4, F_[i], 1.5, (0, 0, 0))))

    def pose(t):
        g['ruhe'](t, hell=warnung(t) * (1.25 if t > ab[4] else 1)); ra.pose(t, -9, -9, flackern=.12 if t > ab[3] else 0); ra.wurzel.scale = (1.8 if t < ab[4] else 2.5,) * 3; j = sum(t >= a for a in ab) - 1
        for i, (e, o, li, dr) in enumerate(B): x = t - ab[i]; an = i == j; o.hide_render = not an; s_ = (misch(3.0, 1, rampe(x, 0, .10) ** 2) + feder(x, .10, .16, 6, 9)) * (1 if i < 4 else 1.35); e.scale = (max(.01, s_),) * 3; li.data.energy = (1500 + 5000 * math.exp(-7 * max(0, x - .1))) * an; dr(t)
        for q in (l, m, f): schau(q, O, .85)
        l.mimik('schock', 'zaehne' if t < ab[4] else 'o'); m.mimik('weit', 'klein'); f.mimik('schock', 'welle' if t < ge[0] + .3 else 'schrei')
    def voll(a, r0, r1):
        return lambda x, t: (tuple(O + Vector((.5 - x, -misch(r0, r1, x), -1.3)) + wackel(t, a + .1, .45)), tuple(O + wackel(t, a + .1, .2)), .03 * (1 - x))
    z.cam(ab[0], O, O, linse=30, bahn=voll(ab[0], 12.5, 11.8)); z.cam(ab[1], O, O, linse=32, bahn=voll(ab[1], 11.6, 11))
    nah(z, ge[0], FH, pi, x=.5, r=4.5, h=3.72, linse=40); z.cam(ab[2], O, O, linse=34, bahn=voll(ab[2], 10.8, 10.2))
    nah(z, ge[1], LH, pi, x=-.7, r=4.7, linse=38); z.cam(ab[3], O, O, linse=36, bahn=voll(ab[3], 10.0, 9.4))
    z.cam(ab[4], O, O, linse=25, bahn=lambda x, t: (tuple(Vector(misch((-1.0, -17.6, 8.4), (-.6, -16.4, 8.2), x)) + wackel(t, ab[4] + .1, .8, d=3)), (.1, 0, 5.7), 0.)); return pose


@szene(519)
def s519(z):
    g = grotte(z, 1., 'lfk'); f = Fenster([('FLUCHT', .78, 'titel'), ('NICHT MÖGLICH', .78, 'titel'), ('ÜBERLEBENSWAHRSCHEINLICHKEIT', .42, 'm'), ('0,00 PROZENT', .95, 'titel')], 'rot', 4.9, kopf='SYSTEM'); O = Vector((0, .5, 6.4)); f.wurzel.location = O; f.wurzel.scale = (1.5,) * 3; a = z.d * .66; e = z.d * .60

    def pose(t):
        g['ruhe'](t, hell=warnung(t)); x = weich(t, .35, e); w = 87.3 * (1 - x) ** 1.6; f.zahl(3, ('%05.2f' % w if w >= 10 else '%.2f' % w).replace('.', ',') + ' PROZENT'); f.pose(t, -.3, -9, flackern=.04 if t > .3 else 0)
        for q in 'lf': schau(g[q], O, .9)
    z.cam(0, O + Vector((1.2, -13.6, -.7)), O, O + Vector((.6, -12.6, -.3)), O, linse=35)
    z.cam(a, O + Vector((-.5, -6.6, -1.2)), O + Vector((0, 0, -1.05)), O + Vector((-.3, -5.9, -1.3)), O + Vector((0, 0, -1.15)), linse=32); return pose


@szene(520)
def s520(z):
    g = grotte(z, 1., licht_=1.5); f = g['f']; tr = Traenen(f); a = z.bei('alle') - .1

    def pose(t):
        g['ruhe'](t, hell=warnung(t)); w = .04 * S(t * 44); lebe(f, t, kopf=(-.05, w, 1.2 * w), rumpf=(.06, w, 0)); greif(f, 'R', rel(FH, pi, -.98, -.10, 4.12)); greif(f, 'L', rel(FH, pi, .98, -.10, 4.12)); f.mimik('angst' if t < a else 'kneif', z.mund(t, 'welle', laut_=True)); tr.pose(t, 1)
        g['m'].mimik('ernst', 'strich'); g['l'].mimik('schock', 'zaehne')
    z.cam(0, rel(FH, pi, 1.2, -6.6, 3.5), rel(FH, pi, 0, 0, 3.5), rel(FH, pi, .5, -4.3, 3.7), rel(FH, pi, 0, 0, 3.68), linse=36, kurve='raus', blende=1.0); return pose


@szene(521)
def s521(z):
    """Leon wird kreidebleich, Mira zieht Eis in ihre Hände."""
    g = grotte(z, 1., licht_=1.15); l, m = g['l'], g['m']; a = z.d * .44; h = next(n for n in l.hautmat.node_tree.nodes if n.type == 'RGB').outputs[0]; tro = Tropfen(l); d = pi; rnd = random.Random(2); N = [eiszapfen('Ez', rnd.uniform(.9, 1.5), .15, saat=i) for i in range(10)]; ku, setze = E.energiekugel('EisK', (.9, .97, 1), (.25, .65, 1), 1.2, .30, 90); ku2, setze2 = E.energiekugel('EisK2', (.9, .97, 1), (.25, .65, 1), 1.2, .30, 90); bl_ = licht('AREA', rel(LH, d, 1, -4, 5), 0, (.72, .86, 1), 2, ziel=rel(LH, d, 0, 0, 4.6)); ka = licht('AREA', rel(MH, d, 0, -3, 2.2), 0, (.35, .72, 1), 2, ziel=rel(MH, d, 0, 0, 4.2))

    def pose(t):
        g['ruhe'](t, hell=warnung(t) * (1 if t < a else .75)); x = weich(t, .1, a * .8); h.default_value = (*misch((1.0, .60, .42), (.86, .88, .92), x), 1); leb(l, t, P['locker'], kopf=(.02, 0, .02 * S(t * 40) * x)); l.mimik('schock' if x < .8 else 'leer', 'zaehne' if x < .7 else 'welle'); tro.pose(rampe(t, .25, a + .2))
        u = raus(t, a + .05, a + .6); bl_.data.energy = 130 * x * (t < a); ka.data.energy = 60 * u; lebe(m, t, wind=.2 + .7 * u, rumpf=(.05, 0, 0))
        for i, s_ in enumerate('RL'): v = -1 if s_ == 'R' else 1; greif(m, s_, rel(MH, d, v * 1.35, -1.25, 2.9)); m.hand(s_, 'offen'); (ku, ku2)[i].location = handort(m, s_) + Vector((0, 0, .55))
        setze(u * .8); setze2(u * .8); m.mimik('ernst', 'strich')
        for i, o in enumerate(N): v = -1 if i % 2 else 1; w = t * 2.2 * v + i * 1.25; q = raus(t, a + .08 + .03 * i, a + .4 + .03 * i); mi = rel(MH, d, v * 1.35, -1.25, 3.3); o.location = mi + Vector((C(w) * .85, S(w) * .5, .15 * S(w * 2) - .2)); o.rotation_euler = (.15 * S(w), .2 * C(w), w); o.scale = (max(.001, q * .75),) * 3
    nah(z, 0, LH, pi, x=-.6, r=5.0, linse=38, vor=.8)
    z.cam(a, rel(MH, d, .5, -6.9, 3.3), rel(MH, d, 0, 0, 3.75), rel(MH, d, .3, -5.9, 3.4), rel(MH, d, 0, 0, 3.8), linse=33, kurve='raus'); return pose


@szene(522)
def s522(z):
    """Kael sucht Netz."""
    g = grotte(z, 1., licht_=2.1); k = g['k']; g['hy'].location = (0, 0, -90); hy, hl = handy(None, gr=1.25, bild='kein_netz'); hl.data.energy = 9; a = z.bei('Empfang') - .04

    def pose(t):
        g['ruhe'](t, hell=warnung(t)); g['hy'].location = (0, 0, -90); q = .22 * S(t * 4.5) if t < a else .1 * S(t * 2); ab = weich(t, z.sprich + .25, z.d - .1); p = rel(KH, pi, -1.0 + q, misch(-1.35, -1.45, ab), misch(5.35, 3.7, ab)); leb(k, t, P['locker']); greif(k, 'R', p); ins_gesicht(k, hy, hoch=.68 if t < a else .46); schau(k, hy.location, .85)
        if t < a: hy.rotation_euler = (rel(KH, pi, .5, 1.5, 7.1) - hy.location).to_track_quat('-Y', 'Z').to_euler()
        k.mimik(bl(k, t, 'genervt') if t < z.sprich + .2 else 'muede', z.mund(t, 'schief', ruhig=True))
        for x in 'lmf': schau(g[x], (0, 10, 6), .5)
    z.cam(0, rel(KH, pi, .5, 1.5, 7.1), rel(KH, pi, -.95, -1.4, 5.95), rel(KH, pi, .4, 1.2, 7.0), rel(KH, pi, -.95, -1.4, 5.95), linse=50, blende=2.5, fokus=rel(KH, pi, -1, -1.4, 5.6))
    nah(z, a, KH, pi, x=.9, r=6.0, h=5.0, linse=35, vor=.3, w=.6); return pose
