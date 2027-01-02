"""Szene 2: Die Erweckung (201–223). 201–204 kleine eigene Sets, ab 205 die Arena mit festen Plätzen."""
import bmesh
from szenen.werkzeug import *
from engine import system as SY
from engine.basis import _fertig
from engine.figur import stoffbahn, verdicken

SY.STIL['alarm'] = ((.10, .002, .005), .95, (1.0, .07, .05), (1.0, .88, .84), 1.9)
SY.STIL['grau'] = ((.030, .032, .038), .78, (.50, .53, .58), (.80, .82, .86), 1.15)
V = Vector
BU = V((-.55, -.95, 1.5))           # Platz am Kristall, Blick +Y
LP = V((5.0, -.6, 1.5))             # Platz des Lehrers
LEON_U = V((-7.4, -9.0, 0))         # Leon nach seinem Auftritt, unten am Bühnenrand
HAND = V((-.02, .66, 5.85))         # Berührungspunkt am Kristall
SITZ, KD = 8, pi * .35              # Kaels Platz in der letzten Reihe
RUHIG = ('sitzt', 'sitzt', 'sitzt', 'arme', 'sitzt')
JUBEL = ('jubelt', 'klatscht', 'faust', 'jubelt', 'staunt')
LACHT = ('sitzt_lacht', 'lacht', 'sitzt_lacht', 'zeigt', 'lacht')
STARR = ('sitzt', 'sitzt', 'mund_zu', 'sitzt', 'arme')


# ------------------------------------------------------------ Helfer
def plaetze(frei=()):
    """Alle Sitzplätze der Arena (wie W.arena), ohne die Umgebung der Punkte in frei = [(Ort, Radius)]."""
    a0, a1 = -pi / 2 + .20, 1.5 * pi - .20; P = []
    for i in range(9):
        r = 31 + i * 2.9; k = int((a1 - a0) * (r + 1.9) / 2.35)
        for j in range(k):
            a = a0 + .05 + (a1 - a0 - .1) * (j + .5) / k; p = (C(a) * (r + 1.95), S(a) * (r + 1.95), 2.2 + i * 1.55, a - pi / 2)
            if all((V(p[:3]) - V(o)).length > d for o, d in frei): P.append(p)
    return P


def rund(haltung=RUHIG, frei=(), spalier=None, zweite=None, kristall=True):
    """Arena mit eigenem Publikum. zweite = Haltungen einer zweiten, umschaltbaren Menge auf denselben Plätzen."""
    a = W.arena(publikum=False, kristall=kristall); P = plaetze(frei); a['pub'] = Publikum(P, haltung, 10, 1, .95); a['pub2'] = Publikum(P, zweite, 10, 1, .95) if zweite else None
    if kristall: a['kristall'].ort = V((0, 1.5, 8.1))
    R = [(v * (7.3 + 2.2 * j), -12.5 - 2.3 * i - .9 * j, 0, v * pi / 2 * -1) for v in (-1, 1) for j in range(2) for i in range(8)]; sp = spalier or haltung; sp = tuple({'sitzt': 'steht', 'sitzt_lacht': 'lacht', 'sitzt_jubelt': 'jubelt'}.get(h, h) for h in sp); a['spalier'] = Publikum(R, sp, 8, 3, 1)
    a['welt_an'] = a['sonne'].data.energy; return a


def kr(a, t, glut=1., schwarz=0.):
    """Kristall bewegen. Die Ringe bleiben flach und die kleinen Steine hoch, damit niemand am Kristall hineingerät."""
    k = a['kristall']; k.pose(t, glut, schwarz, .06)
    for i, r in enumerate(k.ringe): r.rotation_euler = (pi / 2 + .10 * S(t * .7 + i * 2), 0, 0); r.location = (0, 0, .15 + .5 * i)
    for i, e in enumerate(k.klein): e.children[0].location.z = .85 + .35 * S(i * 2.1 + t * .8)


def zeilen(f, t, zeiten, tempo=30):
    """Jede Zeile des Fensters tippt ab ihrer eigenen Sekunde."""
    for (o, tx), a in zip(f.zeilen, zeiten): o.data.body = tx[:max(0, int((t - a) * tempo))]; o.hide_render = f.platte.hide_render or not o.data.body


def vor_kamera(f, kam, ziel, u, v, d, gr=1.):
    """Stellt ein Fenster ins Bild: u nach rechts, v nach oben, d Abstand, Vorderseite zur Kamera."""
    y = (V(ziel) - V(kam)).normalized(); x = y.cross(V((0, 0, 1))).normalized(); z_ = x.cross(y); f.wurzel.location = V(kam) + y * d + x * u + z_ * v; f.wurzel.rotation_euler = Matrix((x, y, z_)).transposed().to_euler(); f.wurzel.scale = (gr,) * 3


def brot(k):
    """Angebissenes Sandwich in Kaels linker Hand."""
    s = sandwich(None, gr=.95); halte(k, 'L', s, (0, -.50, -1.12), (pi / 2 + .15, 0, pi)); return s


def iss(k, x): greif(k, 'L', basis_matrix(k.kopf) @ V((.46, -1.28, -.40)), pol=(.9, .1, -1), x=x)
def kaut(t): return 'kau' if int(t * 5) % 2 else 'kau2'


def am_kristall(k, x=1.): k.hand('R', 'offen'); greif(k, 'R', HAND, x=x)


def zucken(t, i=0): return abs(S(t * 9.5 + i * 1.3))


def lacht(f, t, i=0, **p):
    """Lautes Lachen: Oberkörper federt, Kopf fliegt zurück."""
    q = zucken(t, i); h = {**HALTUNG[('lacht', 'zeigt', 'lacht')[i % 3]], **p}; r = h.get('rumpf', (0, 0, 0)); ko = h.get('kopf', (0, 0, 0)); h['rumpf'] = (r[0] + .09 * q, r[1], r[2]); h['kopf'] = (ko[0] - .12 * q, .10 * S(t * 3 + i), ko[2]); lebe(f, t, **h); f.mimik('froh' if i % 3 != 1 else 'kneif', 'schrei' if q > .55 else 'grins')


def dunkel(farbe=(.020, .016, .030), rau=.22, gr=90):
    W.DUNST.update(dichte=0); W.himmel('hoehle', .6); kasten('DuB', (gr, gr, .4), 0, ort=(0, 0, -.2), mats=[mat('DuB%.3f' % farbe[0], farbe, rau=rau)])


def buchstabe(t, gr, ort, farbe, st=1.5): o = karte(t, gr, farbe, st, ort); o.data.align_y = 'CENTER'; o.visible_shadow = False; o.data.materials.clear(); o.data.materials.append(leuchtmat('Bu%s%.2f' % (farbe, st), farbe, st)); return o


# ------------------------------------------------------------ 201–204 Die Regeln der Welt
@szene(201)
def s201(z):
    """Sechzehn Kerzen, aus der letzten Flamme wird Magie."""
    dunkel((.075, .035, .020), .5); wa = mat('ZiWand', (.16, .055, .050), rau=.9, korn=.2, korngroesse=5); kasten('Wand', (40, .4, 16), 0, ort=(0, 7, 8), mats=[wa]); rnd = random.Random(3)
    kasten('Tisch', (7.6, 2.7, .25), .08, ort=(0, .1, 2.78), mats=[K.holz('TischH')]); [kasten('TiB', (.3, .3, 2.7), .05, ort=(x, y, 1.35), mats=[K.holz('TischH')]) for x in (-3.5, 3.5) for y in (-.9, 1.1)]
    creme, rosa = mat('Creme', (.92, .78, .62), rau=.6, korn=.2, korngroesse=12), mat('Guss', (.80, .12, .16), rau=.35, lack=.4); O = V((0, -.1, 2.9)); walze('Teller', 1.35, .06, rund=.02, ort=O + V((0, 0, .04)), mats=[mat('Teller', (.75, .76, .8), rau=.2)]); walze('Kuchen', 1.06, .72, rund=.10, ort=O + V((0, 0, .42)), mats=[creme]); walze('Guss', 1.10, .18, rund=.08, ort=O + V((0, 0, .74)), mats=[rosa])
    for i in range(18): w = i * pi / 9; kugel('Tropf', .11, ort=O + V((S(w) * 1.05, C(w) * 1.05, .62 - .10 * (i % 3))), skal=(1, 1, 1.5), n=12, mats=[rosa])
    o = schrift('16', .46, TITEL, .02, ort=O + V((0, -1.09, .34)), dreh=(pi / 2, 0, 0), mats=[mat('Zahl', (1, .70, .15), rau=.4, leucht=.25)]); o.data.align_x = 'CENTER'; o.data.align_y = 'CENTER'
    FL = leuchtmat('KFlamme', (1, .42, .05), 1.5); fl = []
    for i in range(16):
        w = i * pi / 8 + .2; p = O + V((S(w) * .84, -C(w) * .84, .82)); walze('Kerze', .045, .42, n=10, ort=p + V((0, 0, .21)), mats=[mat('Kerze%d' % (i % 3), ((.9, .9, .85), (.25, .55, .9), (.95, .7, .2))[i % 3], rau=.5)]); f = kugel('KFl', .068, ort=p + V((0, 0, .54)), skal=(.8, .8, 1.7), n=12, mats=[FL]); f.visible_shadow = False; fl.append((f, f.location.copy(), i))
    k = Mensch('Kind', 'hoodie', farbe=(.62, .22, .03), hemd=(.9, .85, .7), haut=(1, .62, .44), haar=('bob', (.20, .07, .025)), saat=12, iris='braun'); grund(k, ort=(0, 2.35, 0), drehung=0, **P['locker']); F = []
    for i, (x, fa, ha) in enumerate(((-3.0, (.05, .22, .30), ('stachel', (.05, .03, .02))), (3.0, (.30, .06, .22), ('lang', (.55, .30, .10))))): f = Mensch('Gast%d' % i, 'hoodie', farbe=fa, haut=((.42, .20, .11), (1, .66, .48))[i], haar=ha, saat=14 + i); grund(f, ort=(x, 2.7, 0), drehung=zu((x, 2.7), (0, 0)) * .6, **P['locker']); F.append(f)
    for f, c in zip([k, *F], ((.9, .12, .1), (.95, .7, .1), (.1, .55, .85))): kopfkind(f, walze('Hut', .36, .85, r2=.02, n=24, mats=[mat('Hut%.2f' % c[0], c, rau=.4)]), (0, .05, 1.86 if f is not F[0] else 2.15), (-.10, 0, 0))
    for i in range(23): x = -11 + i; kugel('Lichterk', .10, ort=(x, 6.6, 8.6 - .9 * abs(S(x * pi / 5.5))), n=10, mats=[leuchtmat('LK%d' % (i % 3), ((1, .45, .12), (1, .75, .3), (1, .25, .2))[i % 3], 2.2)])
    for x, h, c in ((-6.3, 7.4, (.75, .05, .07)), (-5.2, 6.3, (.95, .5, .05)), (5.4, 6.8, (.08, .35, .75)), (6.6, 7.7, (.75, .05, .07))): kugel('Ballon', .72, ort=(x, 5.0, h), skal=(1, 1, 1.18), mats=[mat('Ballon%.2f' % c[1], c, rau=.18, lack=.6)]); rohr('BaSchnur', [(x, 5, h - .8), (x + .2, 5, h - 2.5), (x, 5, h - 5)], .015, mats=[creme])
    ke = licht('POINT', O + V((0, -.3, 1.6)), 120, (1, .52, .20), .5); licht('AREA', (-7, -8, 9), 420, (1, .52, .30), 4, ziel=(0, 2, 4)); licht('AREA', (8, 5.5, 9), 520, (.55, .40, 1), 3, ziel=(0, 2, 4)); licht('AREA', (0, 2, 12), 260, (1, .45, .2), 5, ziel=(0, 7, 6))
    b = z.bei('sechzehnten') - .1; c = z.bei('übernatürliche') - .25; HA = V((-.95, 1.05, 5.0)); ku, setze = E.energiekugel('Magie', (.35, .80, 1), (.02, .22, 1), .85, .46, 130); T = E.Teilchen(HA, 34, c + .55, 5, farbe=(.25, .70, 1), st=5, groesse=.07, schwer=-1.2, dauer=2.); dr = E.druckring(HA, c + .55, 2.2, .5, (.15, .5, 1), 1.2)
    aus = b + .55 * (c - b)
    def pose(t):
        x = weich(t, c - .1, c + .5); m = weich(t, c + .40, c + .85); pu = weich(t, aus - .5, aus - .15) * (1 - weich(t, aus + .1, aus + .5))
        lebe(k, t, **{**P['locker'], 'rumpf': (.20 * pu, 0, 0), 'kopf': (.10 - .22 * pu, 0, 0)}); k.hand('R', 'offen' if x > .1 else 'faust'); greif(k, 'R', HA + V((0, .1, -.72)), pol=(-1, .2, -.8), x=x)
        if x > .05: schau(k, HA, x * .6); k.mimik('weit', 'o' if m < .9 else 'grins')
        else: k.mimik('kneif' if pu > .3 else 'froh', 'o' if pu > .3 else 'laecheln')
        for i, f in enumerate(F):
            lebe(f, t, **(HALTUNG['klatscht'] if m < .1 else dict(armR=(-1.1, .75, .3), armL=(-1.1, -.75, -.3), ellR=1.2, ellL=1.2, rumpf=(-.14, 0, 0)))); schau(f, HA if m > .1 else O + V((0, 0, 1)), .8); f.mimik('froh' if m < .1 else 'weit', 'grins' if m < .1 else 'schrei')
        for f, p, i in fl:
            letzte = i == 15; da = 1 - weich(t, aus + .012 * i, aus + .012 * i + .12) * (0 if letzte else 1); f.scale = (max(.001, da * (1 + .12 * S(t * 17 + i))),) * 3; f.location = p + V((.02 * S(t * 11 + i), .16 * pu, 0))
            if letzte: f.location = f.location.lerp(HA, x) + V((0, 0, .5 * S(x * pi))); f.scale = (max(.001, (1 + x) * (1 - m)),) * 3
        ku.location = HA + V((0, 0, .06 * S(t * 3))); setze(m * (1 + .35 * math.exp(-5 * max(0, t - c - .8)))); ke.data.energy = 120 * (1 - .8 * weich(t, aus, aus + .2)); T.pose(t); dr(t)
    z.cam(0, (2.3, -4.3, 4.9), (.15, .6, 4.05), (1.0, -4.7, 4.55), (.0, .6, 4.0), linse=33, blende=2.2, fokus=(0, -.9, 3.7))
    z.cam(b, (-.9, -3.5, 4.75), (-.05, 1.6, 4.45), (-.5, -3.1, 4.7), (0, 1.6, 4.5), linse=36)
    z.cam(c, (1.5, -7.2, 4.3), (-.1, 1.4, 4.35), (.7, -5.6, 4.1), (-.25, 1.4, 4.6), linse=30); return pose


@szene(202)
def s202(z):
    """Das System tastet sieben Gesichter ab und verteilt Ränge."""
    dunkel((.012, .012, .020), .16); N_ = ('F', 'E', 'D', 'C', 'B', 'A', 'S'); F = [schueler('Tast%d' % i, (7, 1, 2, 3, 0, 5, 10)[i]) for i in range(7)]; X = [(i - 3) * 2.9 for i in range(7)]; au = leuchtmat('ScanG', (1, .50, .08), 1.3, .16); au2 = leuchtmat('ScanK', (1, .78, .35), 3.)
    for i, (f, x) in enumerate(zip(F, X)): grund(f, ort=(x, .5 * (i % 2), 0), drehung=0, **P['locker']); licht('AREA', (x - 1.6, -5, 7), 150, (1, .72, .42), 1.6, ziel=(x, 0, 4.2)); licht('AREA', (x + 1.2, 4.5, 7), 260, (.40, .55, 1), 1.5, ziel=(x, 0, 4.2))
    sch = leer('Scan'); sch.rotation_euler = (0, 0, .5); q = kasten('ScP', (.02, 5, 7), 0, eltern=sch, ort=(0, 0, 3.5), mats=[au]); q.visible_shadow = False
    for h in range(15): e = kasten('ScL', (.05, 5, .025), 0, eltern=sch, ort=(0, 0, .1 + h * .5), mats=[au2]); e.visible_shadow = False
    sl = licht('POINT', (0, -2.2, 4.5), 260, (1, .60, .18), .5, eltern=sch)
    RA = leer('Rad', ort=(0, 9, 7.5)); g = leuchtmat('RadG', (1, .50, .10), .75); [ring('RaR', r, d, n=90, eltern=RA, mats=[g]) for r, d in ((6.2, .05), (7.0, .03), (8.6, .09))]; [kasten('RaS', (.12, .05, 1.1 if i % 3 == 0 else .5), 0, eltern=RA, ort=(S(i * pi / 18) * 7.7, 0, C(i * pi / 18) * 7.7), dreh=(0, i * pi / 18, 0), mats=[g]) for i in range(36)]
    fa = ((.22, .24, .30), (.16, .30, .42), (.04, .42, .50), (.05, .50, .16), (.05, .22, 1), (.45, .08, 1), (1, .42, .03)); B_ = [buchstabe(n, 2.1 if i < 6 else 3.1, (x, .2, 7.1 if i < 6 else 7.6), fa[i], 1.0) for i, (n, x) in enumerate(zip(N_, X))]
    a = z.bei('bewertet') - .1; b = z.bei('ordnet') - .15; hr = [ring('Hals%d' % i, 1.0, .018, n=60, mats=[au2]) for i in range(3)]; fe = Fenster([('STÄRKE', .40, 'titel'), ('000', .78, 'titel')], 'gold', 2.9); m = 3; kopf = V((X[m], .5, 4.66)); A = [b + .15 + i * .5 * (z.d - b - .5) / 3.5 for i in range(7)]
    def pose(t):
        sch.location = (misch(-13, 13, rampe(t, .1, a + .1)), 0, 0) if t < a else (0, 0, -90); RA.rotation_euler = (0, t * .25, 0)
        for i, f in enumerate(F):
            lebe(f, t, ort=(X[i], .5 * (i % 2), -90 if i == m + 1 and a <= t < b else 0)); nah = abs(sch.location.x - X[i]) < 1.6; schau(f, (X[i], -9, 4.6 + (3.4 if t > A[i] else 0)), .7); an = t > A[i]
            f.mimik('zu' if nah else ('weit' if t < b or not an else ('traurig_' if i < 2 else 'offen')).replace('traurig_', 'muede'), 'strich' if not an or t < b else ('traurig' if i < 2 else 'o' if i < 5 else 'grins'))
            if i == 6 and t > A[6]: lebe(f, t, **P['stolz'])
        for i, o in enumerate(hr): o.hide_render = not a <= t < b; o.location = kopf + V((0, 0, .9 * S(t * 4 + i * 2.1))); o.rotation_euler = (pi / 2, 0, 0)
        p = rampe(t, a + .25, b - .25); fe.zahl(1, '%03d' % (misch(0, 437, p) if p < 1 else 437)); fe.pose(t if a <= t < b else -5, a + .05, tippen=a + .1, tempo=60); fe.wurzel.location = (X[m] + 2.15, -.9, 4.8); fe.wurzel.rotation_euler = (0, 0, -.30)
        for i, o in enumerate(B_): u = raus(t, A[i], A[i] + .16); o.hide_render = t < A[i]; o.scale = (2.4 - 1.4 * u,) * 3; o.location.y = .2 - 3 * (1 - u)
    z.cam(0, (-5.5, -11.5, 4.2), (-1.2, 0, 4.9), (-1.0, -10.2, 4.5), (.8, 0, 4.9), linse=30)
    z.cam(a, (X[m] - .5, -5.1, 4.8), (X[m] + 1.45, 0, 4.75), (X[m] - .2, -4.5, 4.8), (X[m] + 1.45, 0, 4.75), linse=33)
    z.cam(b, (-7.5, -11.0, 3.2), (-5.2, 0, 5.6), (4.4, -11.5, 3.0), (4.6, 0, 5.7), linse=29); return pose


def zacken(p0, p1, saat, d=.05, n=9):
    rnd = random.Random(saat); p0, p1 = V(p0), V(p1); w = (p1 - p0).length * .07; o = rohr('Blitz', [tuple(p0.lerp(p1, i / n) + (V([rnd.uniform(-w, w) for _ in range(3)]) if 0 < i < n else V((0, 0, 0)))) for i in range(n + 1)], d, aufl=1, mats=[leuchtmat('BlitzM', (.55, .75, 1), 6)]); o.data.splines[0].type = 'POLY'; o.visible_shadow = False; return o


@szene(203)
def s203(z):
    """Rang F: ein Löffel schwebt einen Zentimeter. Rang S: Umhang und Blitze."""
    dunkel((.030, .032, .038), .6); a = z.bei('absolute') - .1; s = z.s[1] - .05
    k = schueler('Loeffel', 6); grund(k, ort=(0, 1.9, 0), drehung=0, **P['locker']); H_ = mat('GrauTisch', (.16, .15, .15), rau=.7, korn=.3, korngroesse=8); kasten('Ti', (5.6, 2.4, .22), .06, ort=(0, 0, 2.55), mats=[H_]); [kasten('TiB', (.25, .25, 2.5), .04, ort=(x, .5, 1.25), mats=[H_]) for x in (-2.5, 2.5)]; walze('Schale', .36, .42, r2=.66, n=32, ort=(1.45, -.1, 2.88), mats=[mat('Schale', (.50, .52, .56), rau=.3)]); walze('Milch', .58, .02, n=32, ort=(1.45, -.1, 3.06), mats=[mat('Milch', (.85, .83, .78), rau=.4)])
    l = leer('Loe'); ME = mat('LoeM', (.72, .74, .78), rau=.15, metall=1); kasten('LoS', (1.0, .09, .035), .015, eltern=l, ort=(.18, 0, 0), mats=[ME]); kugel('LoK', .20, eltern=l, ort=(-.48, 0, 0), skal=(1.35, 1, .30), mats=[ME]); bf = buchstabe('F', 7.5, (-5.9, 7, 5.2), (.45, .48, .55), .50); licht('AREA', (-4, -6, 7), 420, (.80, .86, 1), 3, ziel=(0, 1.5, 4)); licht('AREA', (4, 6, 8), 260, (.6, .7, 1), 2, ziel=(0, 1.5, 4)); licht('AREA', (1, -5, 3), 90, (1, .8, .6), 2, ziel=(0, 1, 3.6))
    with Ort((300, 0, 0)):
        kasten('SB', (120, 120, .4), 0, ort=(0, 0, -.2), mats=[lavafels('SFels', (.020, .022, .035), (.060, .060, .085), (.20, .45, 1), .9, .35)[0]]); rnd = random.Random(5); ST = mat('SStein', (.050, .050, .075), rau=.8, korn=.5, korngroesse=4); br = []
        for i in range(26): w = rnd.uniform(0, 6.28); r = rnd.uniform(3.4, 9); o = brocken('SBr', (rnd.uniform(.3, 1.1),) * 3, .2, i, .3, ort=(S(w) * r, C(w) * r + 1, 0), mats=[ST]); br.append((o, rnd.uniform(.4, 5.5), rnd.uniform(.5, 1.6)))
        he = Figur('Held', 'heldS', mantel=((.020, .035, .11), (1, .58, .14), (.35, .02, .03)), haut=(1, .6, .42), haar=('stachel', (.80, .80, .86)), saat=33, iris='gold', glanz_paspel=.5); grund(he, ort=(0, 0, .35), drehung=-.15, **P['stolz']); he.grund['ort'] = (300, 0, .35); brocken('SPodest', (3.4, 3.0, .9), .2, 77, .12, ort=(0, 0, -.05), mats=[ST])
        um = stoffbahn('SUmhang', lambda u, v: V(((u - .5) * (2.2 + 3.4 * v) + .9 * v * v, .66 + 1.9 * v ** 1.3 + .24 * S(u * 15 + v * 4) * v, 1.95 - v * 2.9 + .5 * v * v)), 40, 14, [mat('SUmR', (.36, .012, .016), rau=.7, samt=.5), mat('SUmI', (.14, .008, .012), rau=.8), mat('SUmG', (1, .6, .16), rau=.3, metall=1)], he.rumpf, drehen=True); verdicken(um, .05)
        bs = buchstabe('S', 12.5, (-9.5, 13, 8.8), (1, .42, .03), 1.0); licht('AREA', (-5, -7, 8), 900, (1, .78, .5), 3, ziel=(0, 0, 4)); licht('AREA', (5, 6, 8), 2200, (.45, .65, 1), 2.5, ziel=(0, 0, 4)); licht('AREA', (-6, 7, 6), 1500, (1, .5, .12), 3, ziel=(0, 0, 4)); bl_ = licht('POINT', (3, 4, 9), 0, (.5, .7, 1), 1)
        L = [[zacken((x, 7 + y, 20), (x + d, 3 + y, 0), i * 9 + j, .09 - .03 * j) for j, d in enumerate((1.5, -2.2))] for i, (x, y) in enumerate(((4.5, 0), (-7, 2), (5.5, 3), (-3.5, 3), (3.5, 4)))]; ra = E.Rauch([(x, 16 + 2 * (i % 3), 3 + 2 * (i % 2), 14) for i, x in enumerate(range(-24, 25, 6))], 'SWolke', farbe=(.020, .026, .060), glut=(.20, .22, .50), deckung=.7)
    def pose(t):
        n = weich(t, a - .3, a + .2); fall = s - .32; hz = .16 + .025 * S(t * 9) if t < fall else max(.03, .16 - 9 * (t - fall) ** 2); l.location = (-.35, -.35, 2.67 + hz); l.rotation_euler = (.25 * S(t * 7) * (t < fall), .10 * S(t * 8.3) * (t < fall), .25)
        lebe(k, t, rumpf=(.18, 0, 0)); k.hand('R', 'offen'); k.hand('L', 'offen'); q = .05 * S(t * 23) * (1 - n); greif(k, 'R', (-1.5, -.1 + q, 3.35)); greif(k, 'L', (.80, -.1 - q, 3.45)); schau(k, (-.3, -.4, 2.9) if n < .5 else (.6, -5, 4.4), .8); k.mimik('kneif' if t < a * .6 else 'froh', 'zaehne' if t < a * .6 else 'grins'); bf.rotation_euler = (pi / 2, .10 * weich(t, a, a + .3), 0)
        x = t - s; lebe(he, t, wind=.95, rumpf=(-.10, 0, 0), armR=(-.2, .65, .7), ellR=.5, armL=(-.2, -.65, -.7), ellL=.5); he.mimik('ernst', 'smirk'); um.rotation_euler = (.07 * S(t * 7), 0, .05 * S(t * 5.3))
        for o, h, v in br: o.location.z = h * weich(x, -.3, .9) + .15 * S(t * 2 * v); o.rotation_euler = (t * v * .5, t * .3, 0)
        i = int(max(0, x) * 7); an = x > 0 and i % 2 == 0
        for j, g in enumerate(L):
            for o in g: o.hide_render = not (an and (i // 2 * 3) % 5 == j)
        bl_.data.energy = 5000 * an * (1 - (max(0, x) * 7) % 1); ra.pose((300, -10, 3))
    z.cam(0, (2.4, -6.8, 3.9), (-.7, 1.2, 4.0), (1.8, -6.2, 3.8), (-.7, 1.2, 4.0), linse=29)
    z.cam(a, (-2.6, -4.3, 3.15), (-.1, .4, 3.35), (-2.2, -3.9, 3.1), (-.1, .4, 3.35), linse=32, blende=3., fokus=(-.4, -.3, 2.9))
    z.cam(s, (303.6, -10.5, 1.0), (299.3, 0, 5.0), (302.2, -8.0, 1.2), (299.5, 0, 4.9), linse=26)
    z.cam(z.bei('legendäre') - .08, (301.9, -5.6, 3.9), (299.75, 0, 4.9), (301.3, -4.6, 4.1), (299.8, 0, 4.95), linse=33); return pose


def berg(name, r, h, ort, saat, tiefe=0, m=None):
    """Berg mit Schneekappe. tiefe > 0: in 2^tiefe Brocken zerschnitten, Schnittflächen glühen. Gibt [(Objekt, Mitte)] zurück."""
    rnd = random.Random(saat); bm = bmesh.new(); n = 26; K_ = []
    for j in range(8):
        v = j / 8; K_.append([bm.verts.new((S(w) * q, C(w) * q, v ** .9 * h + (rnd.uniform(-.03, .03) * h if j else -1))) for w, q in [(2 * pi * i / n + rnd.uniform(-.06, .06), r * (1 - v) ** 1.15 * (1 + .30 * noise.noise(V((S(2 * pi * i / n) * 1.6 + saat, C(2 * pi * i / n) * 1.6, v * 2.2))) + .10 * (i % 2))) for i in range(n)]])
    top = bm.verts.new((0, 0, h)); bm.faces.new(K_[0][::-1])
    for A, B_ in zip(K_, K_[1:]):
        for i in range(n): bm.faces.new((A[i], A[(i + 1) % n], B_[(i + 1) % n], B_[i]))
    for i in range(n): bm.faces.new((K_[-1][i], K_[-1][(i + 1) % n], top))
    bmesh.ops.triangulate(bm, faces=bm.faces[:]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    for f in bm.faces: f.material_index = 1 if f.calc_center_median().z > h * (.60 + .10 * S(f.index)) else 0
    teile = [bm]
    for _ in range(tiefe):
        neu_ = []
        for q in teile:
            c = sum((v.co for v in q.verts), V()) / max(1, len(q.verts)); no = V((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, .9))).normalized()
            for s in (1, -1):
                b = q.copy(); bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=c, plane_no=no * s, clear_outer=True); ra = [e for e in b.edges if e.is_boundary]
                if ra:
                    for f in bmesh.ops.holes_fill(b, edges=ra)['faces']: f.material_index = 2 if rnd.random() < .34 else 0
                if len(b.verts) > 3: neu_.append(b)
                else: b.free()
            q.free()
        teile = neu_
    out = []
    for i, q in enumerate(teile):
        c = sum((v.co for v in q.verts), V()) / len(q.verts)
        for v in q.verts: v.co -= c
        out.append((objekt(name + str(i), _fertig(q, name + str(i), False), ort=V(ort) + c, mats=m), V(ort) + c))
    return out


@szene(204)
def s204(z):
    """SSS: eine Gestalt hebt die Hand, ein Gebirge zerspringt."""
    W.DUNST.update(farbe=(.42, .14, .16), dichte=.0026, start=30.); W.himmel('abend', .8); m = [mat('BergF', (.045, .030, .050), rau=.95, korn=.5, korngroesse=.4), mat('BergS', (.55, .40, .45), rau=.8), leuchtmat('BergG', (1, .05, .004), .22)]; M0 = V((6, 150, -6)); T_ = berg('Gipfel', 62, 74, M0, 5, 6, m); [berg('Hin%d' % i, r, h, (x, y, -6), 20 + i, 0, m) for i, (x, y, r, h) in enumerate(((-95, 190, 55, 52), (105, 185, 60, 58), (-50, 215, 50, 60), (62, 225, 55, 66), (-160, 200, 60, 46), (175, 215, 60, 50)))]
    kasten('Ebene', (700, 500, 1), 0, ort=(0, 250, -7), mats=[mat('EbeneM', (.040, .022, .034), rau=.95)]); brocken('Klippe', (9, 10, 5), .3, 9, .12, ort=(0, 2.5, -2.45), mats=[m[0]])
    f = kaempfer('Gewalt', 5); O = V((0, 0, 0)); grund(f, ort=O, drehung=pi, **P['locker']); licht('AREA', (-5, 7, 8), 1100, (1, .32, .12), 3, ziel=(0, 0, 4)); licht('AREA', (6, 6, 6), 1100, (1, .24, .28), 3, ziel=(0, 0, 4)); licht('AREA', (2, -7, 5), 130, (.5, .4, 1), 4, ziel=(0, 0, 4)); vo = licht('AREA', (-2, 8, 6), 90, (1, .45, .2), 2, ziel=(0, 0, 4.5))
    L = [buchstabe('S', 112, (-122 + i * 112, 330, 205), (1, .05, .03), 1.1) for i in range(3)]; a = z.bei('besitzen') - .1; b = z.bei('ganze') - .15; kn = b + .30; R = random.Random(4); bl_ = licht('POINT', M0 + V((0, -40, 40)), 0, (1, .42, .12), 20); D_ = []
    for o, c in T_: v = c - (M0 + V((0, 25, 12))); D_.append((o, c, V((v.x, v.y * .5 - 9, abs(v.z) * 1.15 + 12)) * R.uniform(1., 2.2), V([R.uniform(-1, 1) for _ in range(3)])))
    ra = E.Rauch([(M0.x + x, 120 + y, 4 + h, 52) for x, y, h in ((-46, 0, 0), (-16, -8, 2), (18, -5, 0), (48, 2, 3), (0, -2, 22))], 'BergStaub', farbe=(.10, .045, .045), glut=(1, .28, .06), deckung=.85)
    def pose(t):
        x = weich(t, .25, a + .3); fa = weich(t, a + .35, b - .12); u = max(0, t - kn); lebe(f, t, wind=.55 + .45 * min(1, u * 3), rumpf=(-.05 * x, 0, 0)); greif(f, 'R', O + V((1.55, 1.75, 5.35)), pol=(-1, .3, -.6), x=x); f.hand('R', 'faust' if fa > .5 else 'offen'); f.mimik('ernst', 'strich')
        for i, (o, c, v, w) in enumerate(D_): q = raus(t, b - .05, kn) * .035; br = (1 - math.exp(-1.5 * u)) / 1.5; o.location = c + (c - M0 - V((0, 0, 20))) * q + v * br * 1.5 - V((0, 0, 7 * u * u)); o.rotation_euler = w * br * 1.6
        for i, o in enumerate(L): q = raus(t, .15 + i * .22, .40 + i * .22); o.hide_render = q <= 0 or t >= b; o.scale = (1.5 - .5 * q,) * 3
        bl_.data.energy = 4e6 * math.exp(-2.2 * u) * (t >= kn); ra.pose((0, -12, 3), min(1, u * 4), .35 + 1.1 * raus(u, 0, 1.3), 8 * u)
    z.nachher = lambda t: dict(blitz=.75 * math.exp(-14 * (t - kn)) if t >= kn else 0)
    z.cam(0, O + V((-3.2, -11.5, 1.6)), O + V((.6, 8, 9.6)), O + V((-2.6, -10.2, 1.5)), O + V((.6, 8, 9.8)), linse=20)
    z.cam(a, O + V((-2.6, 5.2, 5.3)), O + V((.55, .2, 4.75)), O + V((-2.1, 4.8, 5.2)), O + V((.55, .2, 4.8)), linse=36)
    z.cam(b, O + V((-4.4, -9.5, 3.4)), O + V((3.0, 40, 11)), linse=24, bahn=erschuettert(O + V((-4.4, -9.5, 3.4)), O + V((3, 40, 13)), O + V((-4.9, -10.6, 3.5)), O + V((3, 40, 13)), kn, .5)); return pose


# ------------------------------------------------------------ 205–211 Leon
@szene(205)
def s205(z):
    a = rund(('sitzt', 'sitzt_jubelt', 'sitzt', 'sitzt_lacht', 'klatscht')); le = lehrer(); grund(le, ort=LP, drehung=-.5, **P['locker']); licht3(LP + V((0, 0, 4)), .5, -.5); b = z.d * .64
    def pose(t): kr(a, t, 1.15); a['pub'].pose(t, .10); a['spalier'].pose(t, .08); lebe(le, t)
    z.cam(0, (0, 0, 0), (0, 0, 0), linse=22, kurve='raus', bahn=lambda x, t: (V((-78, -52, 50)).lerp(V((-15, -24, 15.5)), x) + V((0, 0, 11 * S(x * pi))), V((0, .5, 7.5)), 0.))
    z.cam(b, (-4.6, -11.5, 3.0), (.9, 1.5, 7.2), (-3.8, -10.2, 2.9), (.7, 1.5, 7.6), linse=25); return pose


@szene(206)
def s206(z):
    a = rund(RUHIG, spalier=('steht', 'klatscht', 'steht')); le = lehrer(); O = V((3.6, -3.6, 1.5)); d = -.25; grund(le, ort=O, drehung=d, **P['locker']); licht3(O + V((0, 0, 4)), .55, d); l = leon(); grund(l, drehung=pi, **P['locker']); licht3((0, -33, 4), .6, pi); b = z.bei('Leon') - .08
    def pose(t):
        kr(a, t); a['pub'].pose(t, .05); a['spalier'].pose(t, .05); x = raus(t, .05, .45); lebe(le, t, armR=(-.3, .3, .5), rumpf=(-.06 * x, 0, -.18 * x)); le.hand('R', 'offen'); greif(le, 'R', rel(O, d, -3.1, -1.2, 5.3), x=x); schau(le, (0, -30, 5), .6); le.mimik(bl(le, t, 'offen'), z.mund(t, laut_=True))
        y = -38 + 4.2 * t; lebe(l, t, ort=(0, y, 0), **l.gehen(t, 1.15, .46)); l.mimik('offen', 'smirk')
    z.cam(0, rel(O, d, .9, -6.2, 2.9), rel(O, d, -.75, 0, 4.3), rel(O, d, .5, -5.5, 2.9), rel(O, d, -.75, 0, 4.35), linse=29)
    z.cam(b, (0, 0, 0), (0, 0, 0), linse=32, bahn=lambda x, t: (V((2.3 - .8 * x, -38 + 4.2 * t + 9.0 - 1.6 * x, 2.5)), V((.25, -38 + 4.2 * t, 4.1)), 0.)); return pose


@szene(207)
def s207(z):
    a = rund(JUBEL, spalier=('jubelt', 'klatscht', 'jubelt', 'faust')); l = leon(); grund(l, drehung=pi, **P['locker']); F = [freund(0), freund(1)]; G = [schueler('Fan%d' % i, j) for i, j in enumerate((3, 1))]; le = lehrer(); grund(le, ort=LP, drehung=zu(LP, BU), **P['locker']); b, c = z.d * .38, z.d * .66
    for i, f in enumerate(F): grund(f, ort=(-4.6, (-16.1, -9.3)[i], 0), drehung=pi / 2 + (-.1, .1)[i], **P['locker'])
    for i, f in enumerate(G): grund(f, ort=(-4.6 - .3 * i, -13.9 + 2.3 * i, 0), drehung=pi / 2, **P['locker'])
    lw = licht3((0, 0, 4), .55, pi); W0 = [o.location.copy() for o in lw]; licht3((-4.6, -12.7, 4), .6, pi / 2, abstand=9); licht3(BU + V((0, 0, 4.4)), .55, pi)
    def pose(t):
        kr(a, t, 1 + 1.2 * weich(t, c + .4, z.d)); a['pub'].pose(t, .28); a['spalier'].pose(t, .30); lebe(le, t); le.mimik('offen', 'laecheln')
        if t < c: y = -23 + 6.4 * t + 3.2 * (t >= b); lebe(l, t, ort=(0, y, 0), **l.gehen(t, 1.5, .55)); x = weich(t, .15, .45) * (1 - weich(t, .85, 1.1)); greif(l, 'R', basis_matrix(l.kopf) @ V((-.62 + .25 * S(t * 7), -.18, 1.42)), pol=(-1, .1, .2), x=x); l.mimik('offen' if not .95 < t < 1.15 else 'kneif', 'smirk'); l.hand('R', 'offen')
        else: lebe(l, t, ort=BU, wind=.15, **P['locker']); am_kristall(l, weich(t, c - .1, c + .42)); l.mimik('offen', 'smirk')
        for o, q in zip(lw, W0): o.location = q + V((0, l.wurzel.location.y if t < c else -60, 0))
        for i, f in enumerate(G): h = .32 * abs(S(t * 7 + i)); lebe(f, t, ort=(-4.6 - .3 * i, -13.9 + 2.3 * i, h), **(HALTUNG['klatscht'] if i == 0 else HALTUNG['mund_zu'])); f.mimik('froh', 'schrei' if i != 1 else 'grins')
        for i, f in enumerate(F): h = HALTUNG['klatscht']; q = .28 * abs(S(t * 13 + i)); lebe(f, t, **{**h, 'armR': (-1.0, .1, .75 - q), 'armL': (-1.0, -.1, -.75 + q)}); f.mimik('froh', 'grins')
    z.cam(0, (-1.9, -13.4, 2.6), (.1, -23, 4.2), (-1.6, -7.6, 3.0), (.1, -16.3, 4.2), linse=33, kurve='lin')
    z.cam(b, (4.6, -11.2, 4.5), (-4.6, -12.7, 4.3), (4.2, -10.6, 4.5), (-4.6, -12.5, 4.3), linse=29)
    z.cam(c, (-4.6, 3.1, 6.6), (.0, -.2, 6.0), (-4.0, 2.8, 6.5), (.05, .0, 6.05), linse=33); return pose


@szene(208)
def s208(z):
    """Lichtsäule. Vier kurze Schnitte."""
    a = rund(JUBEL); l = leon(); grund(l, ort=BU, drehung=pi, **P['locker']); ls = W.lichtsaeule((0, 1.5, 1.5), 1.9, 230, st=2.6); le = lehrer(); O = LP; d = zu(O, (0, 1.5)); grund(le, ort=O, drehung=d, **P['locker']); licht3(BU + V((0, 0, 4)), .45, pi); licht3(O + V((0, 0, 4)), .5, d); k0 = z.d * .17; b, c, e = z.d * .25, z.d * .52, z.d * .78; HI = [E.druckring((0, 1.5, h), k0 + .25 + i * .12, r, 1.5, (1, .55, .12), 1.0) for i, (h, r) in enumerate(((75, 75), (110, 105), (150, 130)))]; nahring = [o for o in bpy.context.scene.objects if o.name.startswith('Druck') and o.location.z < 8]; fu = E.Teilchen((0, 1.5, 3), 60, k0, 16, farbe=(1, .62, .15), st=5, groesse=.16, streu=1.2, schwer=1.5, dauer=3.)
    def pose(t):
        x = raus(t, k0, k0 + .35); kr(a, t, 1 + 3 * weich(t, 0, k0) - 1.5 * x); weitw = 1.9 if b <= t < c else 1.; ls(t, x, min(1, x * 1.5) * weitw * (1 + .12 * S(t * 30)), 5200 if t < b or t >= e else 12000); a['pub'].pose(t, .22 * (t > k0)); a['spalier'].pose(t, .22); w = .95 * x; lebe(l, t, wind=w, **P['locker']); am_kristall(l); l.mimik('offen' if t < k0 + .3 else 'froh', 'smirk' if t < e else 'grins'); r = weich(t, k0, k0 + .3)
        lebe(le, t, wind=w, drehung=d if t < e else zu(O, (1.3, -3.7)) - .25, **{**HALTUNG['staunt'], 'rumpf': (-.16 * r, 0, 0), 'beinR': .3, 'knieR': .2, 'armL': (-.4, -.35, -.5), 'ellL': .6}); greif(le, 'R', basis_matrix(le.kopf) @ V((-.9, -.75, 1.1)), pol=(-1, 0, -.4)); le.mimik('schock', 'schrei'); [h(t) for h in HI]; fu.pose(t); [setattr(o, 'hide_render', o.hide_render or t >= c) for o in nahring]; a['sonne'].data.energy = a['welt_an'] * (1 - .45 * x); welt(1 - .45 * x)
    z.nachher = lambda t: dict(blitz=.8 * math.exp(-9 * (t - k0)) if t >= k0 else 0)
    z.cam(0, (-3.6, 2.2, 6.4), (.0, .4, 6.1), (-3.3, 2.0, 6.3), (.0, .4, 6.2), linse=34)
    z.cam(b, (0, 0, 0), (0, 0, 0), linse=23, bahn=erschuettert((-23, -33, 16.5), (0, 1, 16), (-25.5, -36.5, 19), (0, 1, 21), b, .9))
    z.cam(c, (0, 0, 0), (0, 0, 0), linse=24, bahn=erschuettert((-6.6, 3.0, 2.5), (.3, -.2, 6.5), (-5.9, 2.9, 2.6), (.3, -.2, 6.9), c, .16))
    z.cam(e, (1.1, -3.9, 5.5), (4.8, -.6, 6.0), (1.4, -3.6, 5.5), (4.8, -.6, 6.05), linse=32); return pose


@szene(209)
def s209(z):
    """Goldenes Fenster riesig über der Bühne."""
    a = rund(JUBEL, spalier=JUBEL); l = leon(); grund(l, ort=BU + V((0, -1.4, 0)), drehung=pi, **P['locker']); O = BU + V((0, -1.4, 0)); f = Fenster([('ERWECKUNG ERFOLGREICH', .74, 'titel'), ('RANG S', 2.05, 'titel'), ('SONNENHERRSCHER', .95, 'titel')], 'gold', 9.0, h=4.6, abstand=1.1, hell=1.25); f.wurzel.scale = (2.1,) * 3; f.wurzel.location = (0, 6, 18.5); f.wurzel.rotation_euler = (.16, 0, 0); licht3(O + V((0, 0, 4)), .5, pi); wl = licht('AREA', (0, 5, 15), 0, (1, .66, .22), 8, ziel=O + V((0, 0, 4))); ko = E.Teilchen((0, 4, 17), 70, z.s[1], 15, farbe=(1, .68, .2), st=3.5, groesse=.17, streu=1.3, schwer=3., dauer=3.5); b, c = z.s[1] - .06, z.s[2] - .06; Z = (.15, z.s[1], z.bei('Sonnenherrscher') - .05)
    def pose(t):
        kr(a, t, 1.4); a['pub'].pose(t, .36 * (t > z.s[1]) + .05); a['spalier'].pose(t, .3); f.pose(t, .02); zeilen(f, t, Z, 38); wl.data.energy = 3200 * raus(t, 0, .4); ko.pose(t);
        lebe(l, t, wind=.35, **P['stolz']); schau(l, (0, 6, 17), .8 if t < c else .28); l.mimik('offen', 'smirk' if t < z.s[2] + .5 else 'grins')
    z.cam(0, (-2.8, -18.5, 3.0), (0, 3, 13.4), (-2.0, -17, 3.0), (0, 3, 13.8), linse=26)
    z.cam(b, (-1.0, -13.5, 2.6), (.2, 6, 14.8), (-.6, -12.0, 2.5), (.2, 6, 15.2), linse=23)
    z.cam(c, (-3.4, 2.6, 5.7), (-.45, -2.35, 5.95), (-3.0, 2.1, 5.8), (-.5, -2.35, 6.0), linse=32)
    z.cam(Z[2] - .08, (2.4, -15.5, 4.6), (.1, 6, 17.6), (1.9, -13.6, 5.2), (.1, 6, 18.1), linse=33); return pose


@szene(210)
def s210(z):
    """Der Lehrer verliert fast die Brille."""
    a = rund(JUBEL, spalier=JUBEL); le = lehrer(); O = V((3.4, -3.4, 1.5)); d = -.20; grund(le, ort=O, drehung=d, **P['locker']); l = leon(); LO = V((-2.0, -2.2, 1.5)); grund(l, ort=LO, drehung=-.15, **P['stolz']); licht3(O + V((0, 0, 4)), .55, d); licht3(LO + V((0, 0, 4)), .45, -.15); br = next(o for o in le.kopf.children if o.name.startswith('Brille')); b0 = br.location.copy(); s1, s2 = z.s[1] - .06, z.s[2] - .06; s3 = z.bei('zwanzig') - .1
    def pose(t):
        kr(a, t); a['pub'].pose(t, .34); a['spalier'].pose(t, .3); q = abs(S(t * 8.5)); rutsch = weich(t, .25, .9) * (1 - weich(t, s3 + .25, s3 + .55)); br.location = b0 + V((.05 * S(t * 21) * rutsch, -.05 * rutsch, -.17 * rutsch)); br.rotation_euler = (0, .32 * rutsch, 0)
        if t < s1: lebe(le, t, wind=.2, armL=(-.5, -.3, -.6), kopf=(-.05 + .06 * q, 0, 0)); le.hand('R', 'offen'); greif(le, 'R', rel(O, d, -2.5, -1.0, 4.9 + .2 * q))
        elif t < s2: lebe(le, t, wind=.2, rumpf=(.04, 0, -.22), armL=(-.4, -.3, -.5), ellL=.8); le.hand('R', 'offen'); greif(le, 'R', O + V((-2.7, -.9, 3.7)))
        elif t < s3: lebe(le, t, wind=.2, ort=O + V((0, 0, .30 * q)), rumpf=(-.10, 0, 0)); le.hand('R', 'faust'); greif(le, 'R', O + V((-2.3, -.3, 5.4 + .3 * q))); greif(le, 'L', O + V((2.2, -.3, 4.9 + .3 * q)))
        else: lebe(le, t, wind=.2, ort=O, rumpf=(.06, 0, 0), armL=(-.3, -.2, -.5)); le.hand('R', 'offen'); greif(le, 'R', basis_matrix(le.kopf) @ V((-.78, -.95, .55)), pol=(-1, .1, -.7), x=weich(t, s3 + .05, s3 + .35))
        if t >= s3: le.wurzel.location = O
        le.mimik('schock' if t < s2 else 'weit' if t > s3 else 'froh', z.mund(t, zu='grins', laut_=True)); lebe(l, t); schau(l, O + V((0, 0, 4.4)) if s1 < t < s1 + .7 else LO + V((-1, -6, 4.5)), .6); l.mimik('genervt' if s1 + .1 < t < s1 + .6 else 'zu', 'smirk')
    z.cam(0, rel(O, d, -.6, -4.4, 4.9), rel(O, d, 0, 0, 4.75), rel(O, d, -.4, -3.6, 4.8), rel(O, d, 0, 0, 4.75), linse=36)
    z.cam(s1, (1.9, -11.2, 4.3), (1.0, -2.5, 5.2), (1.5, -10.4, 4.3), (1.0, -2.5, 5.2), linse=32)
    z.cam(s2, (-4.0, -14.6, 3.0), (1.4, -1, 7.2), (-3.0, -13.0, 3.0), (1.4, -1, 7.2), linse=26)
    z.cam(s3, rel(O, d, .7, -4.0, 4.6), rel(O, d, 0, 0, 4.7), rel(O, d, .5, -3.3, 4.6), rel(O, d, 0, 0, 4.72), linse=36); return pose


@szene(211)
def s211(z):
    """Leon geht, ohne sich umzusehen."""
    a = rund(JUBEL, spalier=JUBEL); l = leon(); grund(l, drehung=0, **P['locker']); le = lehrer(); O = V((4.6, -1.6, 1.5)); grund(le, ort=O, drehung=-.6, **P['locker']); L3 = licht3((0, 0, 5.4), .55, 0); W0 = [o.location.copy() for o in L3]; licht3(O + V((0, 0, 4)), .4, -.6); b = z.sprich * .84
    def ort(t): return V((-.3 - .15 * t, -1.9 - 2.4 * t, 1.5))
    def pose(t):
        kr(a, t); a['pub'].pose(t, .34); a['spalier'].pose(t, .3); p = ort(t); lebe(l, t, ort=p, wind=.1, **{**l.gehen(t, .95, .42), **{k: v for k, v in P['taschen'].items() if k not in ('rumpf', 'kopf')}}); l.mimik(bl(l, t, 'zu' if t < .5 else 'offen'), z.mund(t, zu='smirk'))
        for o, q in zip(L3, W0): o.location = q + V((p.x, p.y, 0))
        lebe(le, t, rumpf=(-.08, 0, 0)); q = abs(S(t * 8)); greif(le, 'R', rel(O, -.6, -2.3, -.3, 5.4 + .3 * q)); greif(le, 'L', rel(O, -.6, 2.3, -.3, 5.2 + .3 * q)); le.mimik('froh', 'schrei')
    z.cam(0, (0, 0, 0), (0, 0, 0), linse=37, bahn=lambda x, t: (ort(t) + V((.9 - .3 * x, -6.3 + .6 * x, 4.5)), ort(t) + V((.3, 0, 4.45)), 0.))
    z.cam(b, (1.0, -13.8, 2.5), (-.1, 0, 6.6), (.8, -14.6, 2.5), (-.1, 0, 6.6), linse=25); return pose


# ------------------------------------------------------------ 212–217 Kael
@szene(212)
def s212(z):
    a = rund(RUHIG, spalier=('steht', 'arme', 'steht')); le = lehrer(); O = V((3.4, -3.6, 1.5)); d = -.15; grund(le, ort=O, drehung=d, **P['locker']); licht3(O + V((0, 0, 4)), .55, d); b = z.sprich + .12; bt = leer('Blatt'); bt.scale = (1.9,) * 3; flaeche('BlF', [(0, .22), (.13, .05), (.08, -.16), (0, -.24), (-.08, -.16), (-.13, .05)], .012, eltern=bt, mats=[mat('BlattM', (.62, .22, .03), rau=.7)])
    def pose(t):
        kr(a, t, .9); a['pub'].pose(t * .4); a['spalier'].pose(t * .4); x = raus(t, .0, .35) * (1 - weich(t, z.sprich - .2, z.sprich + .15)); lebe(le, t, armR=(-.1, .2, .5), armL=(-.75, -.1, .1), ellL=1.0); le.hand('R', 'offen'); greif(le, 'R', rel(O, d, -2.8, -1.1, 4.3), x=x); schau(le, (-6, -40, 6) if t < b + .7 else (14, -40, 12), .55); le.mimik(bl(le, t, 'muede' if t < z.sprich else 'offen'), z.mund(t, zu='strich'))
        u = max(0, t - b + .2); bt.location = (-7.5 + 7.5 * u, -5.0 + .6 * u, 2.1 + .55 * abs(S(u * 3.1))); bt.rotation_euler = (u * 5, u * 3.3, u * 2)
    z.cam(0, rel(O, d, .8, -5.4, 4.2), rel(O, d, -.35, 0, 4.4), rel(O, d, .5, -4.9, 4.2), rel(O, d, -.35, 0, 4.4), linse=34)
    z.cam(b, (-5.4, -14.5, 2.6), (.3, 0, 5.0), (-5.1, -14.0, 2.6), (.3, 0, 5.0), linse=27); return pose


@szene(213)
def s213(z):
    a = rund(RUHIG); le = lehrer(); O = V((3.4, -3.6, 1.5)); d = -.15; grund(le, ort=O, drehung=d, **P['locker']); licht3(O + V((0, 0, 4)), .6, d)
    def pose(t): kr(a, t); a['pub'].pose(t); x = raus(t, 0, .12); lebe(le, t, rumpf=(.22 * x, 0, 0), kopf=(-.26 * x + .02 * S(t * 70), .03 * S(t * 61), 0), armR=(.3, .3, .6), armL=(.3, -.3, -.6)); le.mimik('wuetend', 'schrei' if t < max(z.sprich, .35) else 'zaehne')
    z.cam(0, rel(O, d, .15, -2.75, 4.15), rel(O, d, 0, -.3, 4.72), rel(O, d, .08, -2.25, 4.15), rel(O, d, 0, -.3, 4.70), linse=27, kurve='raus'); return pose


def oben(z, zweite=None, haltung=RUHIG):
    """Letzte Reihe: Kael an der Schulter eines fremden Mitschülers."""
    w = KD; probe = V((C(pi / 2 - w), S(pi / 2 - w), 0)); r = 31 + SITZ * 2.9 + 1.95; O = probe * r + V((0, 0, 2.2 + SITZ * 1.55)); d = pi / 2 - w - pi / 2
    a = rund(haltung, frei=[(O, 6.6), (O - probe * 2.9 + V((0, 0, -1.55)), 1.5)], zweite=zweite); k = kael(); grund(k, ort=O, drehung=d, **P['sitzt']); N = []
    for i, (x, j) in enumerate(((2.95, 0), (5.7, 5), (-3.5, 6), (-6.1, 1))): n = schueler('Nachbar%d' % i, j); grund(n, ort=rel(O, d, x, 0, 0), drehung=d, **P['sitzt']); N.append(n)
    licht3(O + V((0, 0, 3.4)), .55, d, abstand=7); return dict(a=a, k=k, N=N, O=O, d=d)


@szene(214)
def s214(z):
    o = oben(z); a, k, N, O, d = (o[x] for x in ('a', 'k', 'N', 'O', 'd')); w = z.d * .36
    def pose(t):
        kr(a, t); a['pub'].pose(t); x = raus(t, w, w + .14); fe = feder(t, w + .10, .10, 3, 5); at = .025 * S(t * 2.6)
        lebe(k, t, rumpf=(misch(.05 + at, -.10 + fe, x), misch(.40, 0, x), 0), kopf=(misch(.16, -.12 + fe, x), misch(.44, 0, x), 0), armR=(misch(-.5, -1.1, x), .2, .3), armL=(misch(-.5, -.9, x), -.2, -.3))
        if t > w + .45: schau(k, rel(O, d, misch(-7, 7, weich(t, w + .55, w + .8)), -6, 3.4), .6)
        k.mimik('zu' if t < w else 'weit', ('o' if S(t * 2.6) > 0 else 'klein') if t < w else 'welle')
        for i, n in enumerate(N):
            lebe(n, t, rumpf=(0, .10 * (1 - x) if i == 0 else 0, 0)); schau(n, basis_matrix(k.kopf) @ V((0, 0, .6)), .75 if i == 0 or x > .5 else .25); n.mimik(bl(n, t, 'genervt' if i == 0 and t < w else 'weit' if x > .5 else 'offen'), 'schief' if i == 0 and t < w else 'o' if x > .5 else 'strich')
    z.cam(0, rel(O, d, -1.3, -6.0, 4.7), rel(O, d, 1.0, 0, 3.55), rel(O, d, -1.0, -5.2, 4.6), rel(O, d, .95, 0, 3.55), linse=38)
    return pose


@szene(215)
def s215(z):
    o = oben(z); a, k, N, O, d = (o[x] for x in ('a', 'k', 'N', 'O', 'd')); brot(k)
    def pose(t):
        kr(a, t); a['pub'].pose(t); lebe(k, t, armL=(-.9, -.1, .1), ellL=1.35, kopf=(0, .10, 0)); iss(k, .45); schau(k, rel(O, d, misch(3, -2.5, weich(t, .2, 1.1)), -7, 3.6), .55, .10); k.mimik('muede' if t < z.sprich * .6 else bl(k, t, 'muede'), z.mund(t, ruhig=True))
        for i, n in enumerate(N):
            if t > z.sprich * .7 and i != 0: lacht(n, t, i, **{q: v for q, v in HALTUNG['sitzt_lacht'].items()})
            else: lebe(n, t); schau(n, kopfort(k), .9); n.mimik('weit' if i else 'genervt', 'strich')
    z.cam(0, rel(O, d, -1.0, -4.9, 4.2), rel(O, d, .15, 0, 3.65), rel(O, d, -.7, -4.6, 4.15), rel(O, d, .12, 0, 3.7), linse=33); return pose


@szene(216)
def s216(z):
    """Alle lachen, Kael schlurft kauend nach vorn."""
    b, c = z.d * .28, z.d * .68; OG = V((-5.2, -20, 0)); a = rund(LACHT, spalier=('lacht', 'zeigt', 'lacht')); k = kael(); brot(k); grund(k, drehung=pi, **P['taschen']); le = lehrer(); grund(le, ort=LP, drehung=-.5, **P['locker']); G = [schueler('Lach%d' % i, j) for i, j in enumerate((3, 0, 5, 2))]; L3 = licht3((0, 0, 4), .6, pi); W0 = [o.location.copy() for o in L3]
    for i, g in enumerate(G): grund(g, ort=(-5.0 - .5 * (i % 2), -28.5 + 2.35 * i, 0), drehung=pi / 2, **P['locker'])
    licht3((-5, -25, 4), .5, pi / 2)
    def ort(t): return V((.2, -27, -90)) if t < b else V((.2, -27 + 4.0 * t, 0)) if t < c else V((.2, -17.5 + 3.4 * (t - c), 0))
    def pose(t):
        kr(a, t); a['pub'].pose(t, .14, 3.); a['spalier'].pose(t, .12, 3.); p = ort(t); h = k.gehen(t, 1.05, .42); lebe(k, t, **{**h, 'ort': p, 'armR': P['taschen']['armR'], 'ellR': .95, 'rumpf': (.10, h['rumpf'][2] * .8, 0), 'kopf': (.06, .05 * S(t * 6), 0)}); iss(k, .35 + .65 * weich(t, b + .1, b + .35) * (1 - weich(t, b + .6, b + .85))); k.mimik(bl(k, t, 'muede'), kaut(t))
        for o, q in zip(L3, W0): o.location = q + V((p.x, p.y, 0))
        for i, g in enumerate(G): lacht(g, t, i); g.wurzel.rotation_euler = (0, 0, pi / 2)
        lebe(le, t, **P['verschraenkt']); le.mimik('genervt', 'schmoll')
    z.cam(0, (1.6, -21.4, 4.5), (-5.2, -25.2, 4.3), (1.2, -21.9, 4.5), (-5.2, -25.0, 4.3), linse=31)
    z.cam(b, (0, 0, 0), (0, 0, 0), linse=31, bahn=lambda x, t: (V((-1.9 + .5 * x, ort(t).y + 7.6 - .8 * x, 2.9)), ort(t) + V((.1, 0, 4.0)), 0.))
    z.cam(c, (-1.9, -25.5, 3.0), (.5, 0, 7.0), (-1.5, -23.7, 3.1), (.5, 0, 7.0), linse=27); return pose


@szene(217)
def s217(z):
    """Nase an Nase, Kael kaut weiter."""
    a = rund(LACHT); k = kael(); brot(k); KO, LO = V((-1.42, -3.2, 1.5)), V((1.42, -3.2, 1.5)); grund(k, ort=KO, drehung=pi / 2 - .55, **P['taschen']); le = lehrer(); grund(le, ort=LO, drehung=-pi / 2 + .75, **P['locker']); licht3(KO + V((.3, 0, 4.2)), .5, pi / 2 - .6); licht3(LO + V((-.3, 0, 4.2)), .5, -pi / 2 + .6); b = z.bei('zehn') - .1; c = z.bei('aufhören') - .08
    def pose(t):
        kr(a, t); a['pub'].pose(t, .08, 3.); q = weich(t, .0, .35); lebe(le, t, rumpf=(.20 * q, 0, 0), kopf=(-.20 * q + .05 * S(t * 9) * z.laut(t), 0, .15 if b <= t < c else -.35), armR=(.45, .35, .6), ellR=1.1, armL=(.2, -.3, -.5)); le.mimik('wuetend', z.mund(t, zu='zaehne'))
        lebe(k, t, **P['taschen']); iss(k, .30 + .70 * weich(t, c + .15, c + .45) * (1 - weich(t, c + 1.0, c + 1.3))); schau(k, LO + V((0, 0, 4.66)), .55); k.mimik(bl(k, t, 'genervt'), kaut(t) if t < z.d - .15 else 'strich')
    z.cam(0, (.3, -10.2, 5.6), (.05, -3.2, 5.75), (.2, -9.3, 5.7), (.05, -3.2, 5.8), linse=36)
    z.cam(b, (-1.5, -7.9, 6.0), (1.0, -3.3, 6.0), (-1.3, -7.4, 6.0), (1.0, -3.3, 6.05), linse=38)
    z.cam(c, (1.3, -7.9, 5.9), (-1.15, -3.3, 5.95), (1.1, -7.4, 5.9), (-1.15, -3.3, 6.0), linse=38); return pose


# ------------------------------------------------------------ 218–223 Die Messung
def messung(z, haltung=STARR, frei=()):
    a = rund(haltung, frei=frei); k = kael(); sw = brot(k); grund(k, ort=BU, drehung=pi, **P['locker']); le = lehrer(); grund(le, ort=LP, drehung=zu(LP, BU), **P['locker']); licht3(BU + V((0, 0, 4.4)), .55, pi); licht3(LP + V((0, 0, 4.2)), .45, zu(LP, BU)); return a, k, le, sw


@szene(218)
def s218(z):
    """Fünf peinliche Sekunden."""
    a, k, le, sw = messung(z, frei=[((C(pi / 2 - pi * .80) * 32.95, S(pi / 2 - pi * .80) * 32.95, 2.2), 2.9)]); armbanduhr(le, 'R'); T = [z.d * x for x in (0, .20, .36, .52, .70, .84)]; p = V((0, -33, 2.2)); w = pi * .80; r = 32.95; aw = pi / 2 - w; HO = V((C(aw) * r, S(aw) * r, 2.2)); hd = aw - pi / 2; hu = schueler('Huster', 7); grund(hu, ort=HO + V((-C(aw), -S(aw), 0)) * 1.4, drehung=hd, **P['locker']); HO = hu.wurzel.location.copy(); HO = rel(HO, hd, 0, 0, 0); licht3(HO + V((0, 0, 4)), .5, hd)
    def pose(t):
        kr(a, t, .9); a['pub'].pose(t * .5); a['spalier'].pose(t * .5); lebe(k, t, **P['locker']); am_kristall(k); x = weich(t, T[3] + .05, T[3] + .30) * (1 - weich(t, T[3] + .62, T[4] + .1)); iss(k, .25 + .75 * x); schau(k, (0, 1.2, 7.6) if t < T[1] else ((-7, 5, 6) if t > T[5] else (-.5, 6, 6.0)), .6); k.mimik(bl(k, t, 'offen' if t < T[1] else 'genervt'), kaut(t) if T[3] + .35 < t < T[5] else 'strich')
        u = weich(t, T[1] + .05, T[1] + .35) * (1 - weich(t, T[2] + .3, T[3])); lebe(le, t, armL=(-.1, -.2, -.5)); greif(le, 'R', basis_matrix(le.rumpf) @ V((-.55, -1.45, 1.45)), pol=(-1, .3, -.6), x=u); schau(le, handort(le, 'R'), .5 * u); le.mimik('muede' if u > .5 else 'genervt', 'schief')
        h = T[2] + .18; q = sum(math.exp(-7 * (t - j)) * (t >= j) for j in (h, h + .24)); lebe(hu, t, rumpf=(.16 * q, 0, 0), kopf=(.15 * q, 0, 0), armR=(-.3, .2, .4)); greif(hu, 'R', basis_matrix(hu.kopf) @ V((-.10, -1.10, .18)), pol=(-1, .2, -.6), x=weich(t, T[2] - .1, T[2] + .15)); hu.mimik('kneif' if q > .25 else 'links', 'o' if q > .25 else 'welle')
    z.cam(0, (-5.0, 3.2, 6.6), (.15, .0, 6.0), (-4.6, 3.0, 6.5), (.15, .0, 6.0), linse=34)
    d = zu(LP, BU); z.cam(T[1], rel(LP, d, -.8, -3.7, 4.8), rel(LP, d, -.1, 0, 4.15), rel(LP, d, -.7, -3.5, 4.8), rel(LP, d, -.1, 0, 4.15), linse=28)
    z.cam(T[2], rel(HO, hd, .9, -4.9, 4.7), rel(HO, hd, 0, 0, 4.2), rel(HO, hd, .8, -4.6, 4.7), rel(HO, hd, 0, 0, 4.25), linse=36)
    z.cam(T[3], (-3.9, 2.7, 6.2), (-.55, -.95, 5.9), (-3.6, 2.5, 6.2), (-.55, -.95, 5.95), linse=40)
    z.cam(T[4], (-5.2, -1.2, 3.0), (.1, .9, 7.7), (-5.0, -1.1, 3.0), (.1, .9, 7.8), linse=27)
    z.cam(T[5], (-13, -17, 9.5), (.6, 0, 5.6), (-12.6, -16.6, 9.4), (.6, 0, 5.6), linse=33); return pose


@szene(219)
def s219(z):
    """Ein Herzschlag Schwarz, dann die rote Meldung, die nur Kael sieht."""
    a, k, le, sw = messung(z); s0, s1 = .62, .98; f1 = 1.30; e = z.d - .78; f = Fenster([('SYSTEMFEHLER', .56, 'titel'), ('UNBEKANNTE EXISTENZ ERKANNT', .37, 'titel'), ('MESSUNG NICHT MÖGLICH', .37, 'titel'), ('ZUGRIFF VERWEIGERT', .46, 'titel')], 'alarm', 6.5, hell=1.1); k1, z1 = V((-5.7, 4.1, 6.5)), V((.25, 1.10, 5.95)); k2, z2 = V((-5.35, 3.95, 6.45)), V((.25, 1.05, 5.95)); rot = licht('AREA', (-.6, 2.6, 6.6), 0, (1, .05, .03), 2.2, ziel=BU + V((0, 0, 4.5)))
    def pose(t):
        fl = 1. if t < .12 else (.45 if S(t * 47) * S(t * 19 + 1) > .05 else 1.) if t < s0 else .28 if t < s1 else misch(.28, .62, weich(t, s1, s1 + .3)); sw_ = float(s0 <= t < s1); kr(a, t, fl * (.4 if f1 < t < e else 1), sw_); a['sonne'].data.energy = a['welt_an'] * fl; welt(fl); st = min(t, s0); a['pub'].pose(st); a['spalier'].pose(st); lebe(le, st); le.mimik('muede', 'schief')
        lebe(k, t, **P['locker']); am_kristall(k); iss(k, .25); x = weich(t, f1, f1 + .3); schau(k, (-.3, 3.2, 6.4) if t < e else (-.8, 4, 6.3), .5 + .2 * x); k.mimik('offen' if t < s0 else 'weit' if t < f1 + .9 else 'braue', 'strich' if t < f1 + .9 or t >= e else 'klein' if t < f1 + 1.1 else 'strich'); f.pose(t, f1, tippen=f1 + .12, tempo=170, flackern=.25 if t < f1 + .25 else 0); vor_kamera(f, k1, z1, -.80, .05, 4.1, .480); f.wurzel.location.z -= 90 * (t >= e); rot.data.energy = 210 * x
    z.nachher = lambda t: dict(saettigung=.55) if s0 <= t < s1 else {}
    z.cam(0, (-4.9, 1.9, 5.0), (.2, .6, 7.2), (-4.6, 1.8, 5.0), (.2, .6, 7.3), linse=27)
    z.cam(s0, (3.9, -4.0, 4.3), (-.1, 1.3, 7.7), (3.5, -3.6, 4.4), (-.1, 1.3, 7.8), linse=28)
    z.cam(f1 - .12, k1, z1, k2, z2, linse=29)
    z.cam(e, (-2.9, 2.55, 6.45), (-.5, -.95, 6.12), (-2.6, 2.25, 6.4), (-.5, -.95, 6.14), linse=42, blende=1.6, fokus=BU + V((0, .5, 4.7))); return pose


@szene(220)
def s220(z):
    """Graues Fenster, Rang F, Ablehnen. Stille."""
    a, k, le, sw = messung(z); f = Fenster([('ERWECKUNG ABGESCHLOSSEN', .72, 'titel'), ('RANG F', 1.9, 'titel'), ('ABLEHNEN', 1.0, 'titel')], 'grau', 9.2, h=4.4, abstand=1.1); f.wurzel.location = (0, 3.0, 15.3); f.wurzel.scale = (1.15,) * 3; f.wurzel.rotation_euler = (.12, 0, 0); b = z.s[2] - .05; c = z.sprich + .15; e = c + .5 * (z.d - c); Z = (.15, z.s[1], z.bei('Ablehnen') - .05); l = leon(); grund(l, ort=LEON_U, drehung=zu(LEON_U, BU), **P['verschraenkt']); dl = zu(LEON_U, BU); F = [freund(0), freund(1)]
    for i, q in enumerate(F): grund(q, ort=rel(LEON_U, dl, (-3.2, 3.2)[i], 1.9, 0), drehung=dl, **P['locker'])
    licht3(LEON_U + V((0, 0, 4)), .5, dl); G = plaetze()
    def pose(t):
        kr(a, t, .9); a['pub'].pose(t * .3); a['spalier'].pose(t * .3); f.pose(t, .02, flackern=.12 if t < .5 else 0); zeilen(f, t, Z, 34); lebe(k, t, **P['locker']); am_kristall(k, 1 - weich(t, b, b + .5)); iss(k, .25); schau(k, (0, 3, 11.5), .7); k.mimik(bl(k, t, 'genervt'), 'strich'); lebe(le, t); schau(le, (0, 3, 12), .7); le.mimik(bl(le, t, 'offen'), 'strich')
        lebe(l, t); schau(l, (0, 2, 12), .7); l.mimik('zu' if c + .2 < t < c + .28 else 'weit', 'klein')
        for q in F: lebe(q, t); schau(q, (0, 2, 12), .7); q.mimik('zu' if c + .28 < t < c + .36 else 'weit', 'o')
    z.cam(0, (-2.6, -14.5, 3.0), (0, 1.8, 11.0), (-2.2, -13.6, 3.0), (0, 1.8, 11.3), linse=26)
    z.cam(b, (-1.8, -13.5, 5.0), (.1, 3, 14.3), (-1.4, -12.2, 5.4), (.1, 3, 14.8), linse=34)
    z.cam(c, rel(LEON_U, dl, -.9, -6.6, 4.6), rel(LEON_U, dl, 0, .6, 4.3), rel(LEON_U, dl, -.8, -6.3, 4.6), rel(LEON_U, dl, 0, .6, 4.3), linse=33)
    z.cam(e, (-3.4, 6.0, 6.3), (1.7, -.9, 5.3), (-3.35, 5.9, 6.3), (1.7, -.9, 5.3), linse=29); return pose


@szene(221)
def s221(z):
    """Explosion aus Gelächter."""
    a = rund(LACHT, frei=[((C(pi * .5) * 33, 33, 2.2), 6.5)]); k = kael(); brot(k); grund(k, ort=BU, drehung=pi, **P['locker']); le = lehrer(); grund(le, ort=LP, drehung=zu(LP, BU), **P['locker']); licht3(BU + V((0, 0, 4)), .5, pi); b = z.d * .46; G = []
    for i, x in enumerate((-5.6, -2.8, 0, 2.8, 5.6)): g = schueler('Loud%d' % i, (1, 6, 3, 10, 5)[i]); grund(g, ort=(x, 31.9 + .1 * (x * x) ** .5 * -.3, 2.2), drehung=0, **P['locker']); G.append(g)
    for i, x in enumerate((-1.2, 1.2)): g = schueler('Hint%d' % i, (0, 2)[i]); grund(g, ort=(x * 1.2, 34.8, 3.75), drehung=0, **P['locker']); G.append(g)
    licht3((0, 32, 6.4), .55, 0, abstand=9)
    def pose(t): kr(a, t, .9); a['pub'].pose(t, .30, 3.2); a['spalier'].pose(t, .25, 3.2); lebe(k, t, **P['locker']); iss(k, .25); k.mimik('genervt', 'strich'); lebe(le, t); le.mimik('zu', 'schief'); [lacht(g, t, i) for i, g in enumerate(G)]
    z.cam(0, (-4.5, -12.5, 3.0), (.5, 8, 7.4), (-4.0, -11.0, 3.0), (.5, 8, 7.6), linse=25, kurve='raus')
    z.cam(b, (1.6, 23.2, 6.4), (0, 32.5, 6.3), (.9, 24.2, 6.4), (0, 32.5, 6.3), linse=31); return pose


@szene(222)
def s222(z):
    """Leon am Bühnenrand."""
    a = rund(LACHT, spalier=('lacht', 'zeigt', 'lacht')); d = zu(LEON_U, BU); O = LEON_U; l = leon(); grund(l, ort=O, drehung=d, **P['locker']); F = [freund(0), freund(1)]; FO = [rel(O, d, (-3.2, 3.2)[i], 1.9, 0) for i in range(2)]; k = kael(); brot(k); KO = BU; kd = zu(KO, O); grund(k, ort=KO, drehung=kd, **P['locker'])
    for q, p in zip(F, FO): grund(q, ort=p, drehung=d, **P['locker'])
    licht3(O + V((0, 0, 4)), .55, d); licht3(KO + V((0, 0, 4)), .5, kd); b = z.s[1] - .06; c = z.s[2] - .06
    def pose(t):
        kr(a, t, .9); a['pub'].pose(t, .12, 3.); a['spalier'].pose(t, .1, 3.); q = zucken(t)
        if t < b: lebe(l, t, rumpf=(-.08 + .05 * q * (t > .5), 0, 0), armR=(-.3, .5, .9), ellR=1.5, armL=(-.3, -.5, -.9), ellL=1.5)
        elif t < c: lebe(l, t, rumpf=(.06, 0, .10), armL=(.35, -.55, -.9), ellL=1.5); l.hand('R', 'zeige'); greif(l, 'R', rel(O, d, -2.2, -1.9, 4.9), x=raus(t, b, b + .18))
        else: lebe(l, t, rumpf=(-.05 + .07 * q * (t > z.sprich - .1), 0, 0), armR=(-.6, .55, -.2), armL=(-.6, -.55, .2), ellR=1.45, ellL=1.45); l.hand('R', 'offen'); l.hand('L', 'offen')
        l.mimik('braue' if t < b else 'offen' if t < c else 'froh', z.mund(t, zu='grins')); [lacht(g, t, i * 2, ort=FO[i]) for i, g in enumerate(F)]; lebe(k, t, **P['locker']); iss(k, .25); schau(k, O + V((0, 0, 4.6)), .4); k.mimik(bl(k, t, 'genervt'), 'strich')
    z.cam(0, rel(O, d, -1.2, -6.2, 4.9), rel(O, d, 0, 0, 4.25), rel(O, d, -1.0, -5.6, 4.85), rel(O, d, 0, 0, 4.3), linse=34)
    z.cam(b, rel(O, d, 1.5, 3.3, 5.9), rel(O, d, .1, -5.5, 5.3), rel(O, d, 1.4, 2.9, 5.9), rel(O, d, .1, -5.5, 5.3), linse=30)
    z.cam(c, rel(O, d, .9, -4.6, 4.5), rel(O, d, 0, 0, 4.4), rel(O, d, .7, -4.0, 4.5), rel(O, d, 0, 0, 4.45), linse=36); return pose


@szene(223)
def s223(z):
    """Kael betrachtet seine Hand. Hoffnung: Hausaufgaben."""
    a = rund(LACHT); k = kael(); d = -.30; O = BU + V((-.2, -1.5, 0)); grund(k, ort=O, drehung=d, **P['locker']); brot(k); licht3(O + V((0, 0, 4.3)), .55, d); b = z.s[1] - .05; st = z.sprich + .05; HA = rel(O, d, -.70, -1.60, 3.95)
    def pose(t):
        kr(a, t, .9); a['pub'].pose(t, .08, 3.); a['spalier'].pose(t); lebe(k, t, **P['locker']); k.hand('R', 'offen'); greif(k, 'R', HA + V((0, 0, .04 * S(t * 2))), pol=(-.9, .2, -1), x=weich(t, -.3, .35)); u = weich(t, b + .2, b + .6); schau(k, HA.lerp(rel(O, d, .7, -6, 5.0), u), .8); k.mimik(bl(k, t, 'offen') if t < b else 'weit', z.mund(t, zu='strich' if t < st else 'laecheln', ruhig=True))
    z.cam(0, rel(O, d, 1.5, -5.4, 5.2), rel(O, d, -.15, 0, 4.1), rel(O, d, 1.2, -4.9, 5.1), rel(O, d, -.15, 0, 4.15), linse=34)
    z.cam(b, rel(O, d, .4, -4.3, 4.75), rel(O, d, -.05, 0, 4.5), rel(O, d, .2, -3.1, 4.7), rel(O, d, 0, 0, 4.66), linse=36, blende=1.2, fokus=rel(O, d, 0, -.6, 4.66)); return pose
