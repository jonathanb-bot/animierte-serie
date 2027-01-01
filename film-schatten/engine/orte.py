"""Schauplätze innen."""
import math, random
import bpy, bmesh
from mathutils import Vector, Matrix, noise
from .basis import *
from .basis import _fertig, _mats
from . import kulisse as K
from .kulisse import stein, fliesen, holz, strahl, staub, schiffslaterne, bullauge, rahmen, teppich
from .requisiten import *
from .tier import Flachtier, UMRISS

ALLE_TIERE = list(UMRISS)


def sockelring(name, r0, r1, h, z, mats, a0=0., a1=2 * math.pi, n=48, **kw):
    """Ringstück mit rechteckigem Querschnitt (Stufen, Ränge, Gesimse)."""
    bm = bmesh.new(); R = []; m = max(3, int(n * (a1 - a0) / (2 * math.pi))); voll = abs(a1 - a0 - 2 * math.pi) < 1e-3
    for i in range(m + (0 if voll else 1)):
        a = a0 + (a1 - a0) * i / m; c, s = math.cos(a), math.sin(a); R.append([bm.verts.new((r * c, r * s, zz)) for r, zz in ((r0, z), (r1, z), (r1, z + h), (r0, z + h))])
    for i in range(m if voll else m):
        A, B = R[i], R[(i + 1) % len(R)]
        for j in range(4): bm.faces.new((A[j], B[j], B[(j + 1) % 4], A[(j + 1) % 4]))
    if not voll: bm.faces.new(R[0]); bm.faces.new(R[-1][::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return objekt(name, _fertig(bm, name, False), mats=mats, **kw)


class GrosseLampe:
    """Die hellste Lampe der Welt: Messingring, gestufte Glasringe, glühender Kern. Leuchtet nach -Y."""

    def __init__(s, ort, r=7.0, dreh_z=0., hell=1.0, licht_st=5000, farbe=(1, .80, .48), neig=0., strahlen=True):
        B = messing(); s.wurzel = leer('GrLampeA', ort=ort); s.wurzel.rotation_euler = (0, 0, dreh_z); e = s.kopf = leer('GrLampe', s.wurzel); e.rotation_euler = (neig, 0, 0); s.r = r
        s.regler = []
        for i in range(7):
            rr = r * (.94 - i * .122); m, st = leuchtregler('LGlas%d' % i, tuple(misch(c, 1, .12 * i) for c in farbe), 1); s.regler.append((st, (.42, 1.5)[i % 2] + i * .16)); ring('LR', rr, r * .060, n=72, eltern=e, ort=(0, -.10 * i, 0), mats=[m]); ring('LRk', rr - r * .061, r * .010, n=72, eltern=e, ort=(0, -.10 * i - .15, 0), mats=[B])
        m, st = leuchtregler('LKern', tuple(misch(c, 1, .55) for c in farbe), 1); s.regler.append((st, 6)); kugel('LK', r * .17, eltern=e, ort=(0, -.5, 0), skal=(1, .55, 1), n=36, mats=[m]); s.kernmat = m
        m, st = leuchtregler('LGrund', farbe, 1); s.regler.append((st, .30)); walze('LG', r * .97, .1, n=72, achse='Y', eltern=e, ort=(0, .35, 0), mats=[m])
        ring('LRand', r * 1.03, r * .075, n=80, eltern=e, mats=[B]); ring('LRand2', r * 1.03, r * .045, n=80, eltern=e, ort=(0, -.45, 0), mats=[B]); walze('LGeh', r * 1.02, 2.6, r2=r * .80, n=64, achse='Y', eltern=e, ort=(0, 1.9, 0), mats=[mat('LampenGehaeuse', (.05, .055, .06), rau=.3, metall=.9)])
        for i in range(16): w = i * math.pi / 8; kugel('LN', r * .030, eltern=e, ort=(math.cos(w) * r * 1.03, -.62, math.sin(w) * r * 1.03), n=10, mats=[B])
        for i in range(4): w = math.pi / 4 + i * math.pi / 2; kasten('LSt', (r * .05, .12, r * .80), .02, eltern=e, ort=(math.sin(w) * r * .58, -.75, math.cos(w) * r * .58), dreh=(0, w, 0), mats=[B])
        for x in (-1, 1): kasten('LBock', (r * .16, r * .30, r * 1.5), .15, eltern=s.wurzel, ort=(x * r * 1.16, .6, -r * .55), mats=[eisen()]); walze('LLager', r * .15, r * .22, achse='X', eltern=s.wurzel, ort=(x * r * 1.16, .4, 0), mats=[B])
        s.l = licht('AREA', (0, -1.3, 0), licht_st, farbe, r * 1.5, eltern=e, ziel=None); s.l.rotation_euler = (math.pi / 2, 0, 0); s.l.data.shape = 'DISK'; s.st = licht_st
        s.setze(hell)

    def setze(s, x, licht=None):
        for st, g in s.regler: st(g * x)
        s.l.data.energy = s.st * (x if licht is None else licht)


def rang(name, r0, tiefe, hoehe, stufen, z0, a0, a1, mat_, brueste=None):
    """Zuschauerränge als Kreisbogen. Gibt Sitzplätze (x, y, z, Blickrichtung zur Mitte) zurück."""
    pl = []
    for i in range(stufen):
        r = r0 + i * tiefe; z = z0 + i * hoehe; sockelring(name, r, r + tiefe * (1.02 if i < stufen - 1 else 1.3), hoehe + (z0 if i == 0 else .3), z - (z0 if i == 0 else .3), [mat_], a0, a1, n=96); n = int((a1 - a0) * (r + tiefe * .55) / 2.55)
        for k in range(n):
            a = a0 + (a1 - a0) * (k + .5) / n; pl.append((math.cos(a) * (r + tiefe * .55), math.sin(a) * (r + tiefe * .55), z + hoehe, a + math.pi / 2 + math.pi))
    return pl


def halle(lampe=1.0, publikum=None, licht_=1.0):
    """Prüfungshalle: runde Steinhalle, große Lampe bei +Y, Projektionswand bei -Y, Ränge links und rechts.
    Gibt (Lampe, Sitzplätze) zurück."""
    W = stein(); H = holz(); B = messing(); R = 33; HD = holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75)
    kasten('Boden', (80, 80, .4), 0, ort=(0, 0, -.2), mats=[fliesen('FliesenHalle', (.014, .034, .055), (.085, .135, .170), 2.6)])
    for r, d in ((7.5, .12), (8.2, .06), (13, .10)): ring('BR', r, d, n=90, ort=(0, 0, 0), dreh=(math.pi / 2, 0, 0), mats=[B])
    for i in range(16):
        a = i * math.pi / 8; l = 7.2 if i % 4 == 0 else 5.2 if i % 2 == 0 else 3.4; c, s_ = math.cos(a), math.sin(a); flaeche('BS', [(0, .6 * (1 if i % 2 == 0 else .7)), (l, 0), (0, -.6 * (1 if i % 2 == 0 else .7))], 0, ort=(0, 0, .02 + i * .0015), dreh=(math.pi / 2, 0, a), mats=[mat('Kompass%d' % (i % 2), ((.55, .33, .10), (.030, .070, .105))[i % 2], rau=.18, metall=.5 * (1 - i % 2))])
    n = 20
    for i in range(n):
        a = 2 * math.pi * (i + .5) / n; x, y = math.cos(a) * R, math.sin(a) * R; kasten('HW', (R * 2 * math.sin(math.pi / n) + .6, .8, 26), 0, ort=(x, y, 13), dreh=(0, 0, a + math.pi / 2), mats=[W])
        b = 2 * math.pi * i / n; pw = math.sin(b) < 0 and abs(math.cos(b)) * R < 13      # vor der Projektionswand keine Pfeiler
        if not pw: kasten('HP', (1.1, 1.3, 24), .15, ort=(math.cos(b) * (R - .8), math.sin(b) * (R - .8), 12), dreh=(0, 0, b + math.pi / 2), mats=[W]); kasten('HK', (1.6, 1.9, .6), .15, ort=(math.cos(b) * (R - .9), math.sin(b) * (R - .9), 24), dreh=(0, 0, b + math.pi / 2), mats=[B])
        rohr('HB', [(math.cos(b) * (R - .9) * math.cos(q * math.pi / 2), math.sin(b) * (R - .9) * math.cos(q * math.pi / 2), 24 + 13 * math.sin(q * math.pi / 2)) for q in [k / 8 for k in range(9)]], .42, mats=[H])
        if abs(math.sin(a)) < .8: bullauge((math.cos(a) * (R - .5), math.sin(a) * (R - .5), 18.5), 2.2, a - math.pi / 2 + math.pi * 0, hell=1.5)
    sockelring('HGes', R - 1.4, R, .7, 14.5, [B]); kugelkuppel = sockelring('HD', 0.1, R, .3, 37.5, [HD])
    pl = []
    for a0, a1 in ((-.95, .95), (math.pi - .95, math.pi + .95)): pl += rang('HR', 17, 2.6, 1.5, 5, .9, a0, a1, mat('Rangstein', (.040, .070, .100), rau=.6, korn=.3, fleck=.25)); sockelring('HBr', 16.6, 16.9, 2.3, 0, [HD], a0, a1, n=96); sockelring('HBr2', 16.5, 17.0, .2, 2.3, [B], a0, a1, n=96)
    # Projektionswand
    kasten('PW', (24, .5, 17), .2, ort=(0, -R + 2.4, 9.2), mats=[mat('Leinwandstein', (.42, .44, .46), rau=.9, korn=.25, korngroesse=3, fleck=.10)])
    for z in (.6, 17.9): kasten('PR', (25, .8, .6), .15, ort=(0, -R + 2.5, z), mats=[B])
    for x in (-12.3, 12.3): kasten('PR', (.6, .8, 17.6), .15, ort=(x, -R + 2.5, 9.2), mats=[B]); rohr('PT', [(x, -R + 3.1, 17.6), (x * 1.03, -R + 3.3, 12), (x * .99, -R + 3.2, 6), (x * 1.02, -R + 3.2, .6)], .16, mats=[mat('Tau', (.55, .40, .22), rau=.9, korn=.8, korngroesse=18)])
    L = GrosseLampe((0, R - 5.5, 9.2), 7.2, 0, hell=lampe, licht_st=9000 * licht_); kasten('LPod', (19, 6, 1.2), .2, ort=(0, R - 4.5, .6), mats=[W]); handrad((10.2, R - 7.8, 4.2), 1.4)
    for x in (-1, 1):
        for y in (-14, 0, 14): schiffslaterne((x * 15.3, y, 13), 1.3, licht_an=abs(y) < 1, st=420 * licht_)
    licht('AREA', (-20, -12, 24), 5200 * licht_, (.45, .66, 1), 12, ziel=(6, 4, 2)); licht('AREA', (20, -14, 24), 4200 * licht_, (.45, .66, 1), 12, ziel=(-6, 4, 2)); licht('AREA', (0, 0, 30), 2600 * licht_, (.6, .75, 1), 20, ziel=(0, 0, 0))
    return L, pl


def speisesaal(nacht=True, lebendig=(), hell=None):
    """Länge entlang Y (-6..62), Breite 20. Bilderwand links (-X). Gibt Liste (Leer, Flachtier, Ort) zurück."""
    st = hell if hell is not None else (.32 if nacht else 1.0); W = stein(); HD = holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75); B = messing(); L, hb, hh = 68, 10, 12.5; m = 28
    kasten('Boden', (21, L, .4), 0, ort=(0, m, -.2), mats=[fliesen('FliesenSaal', (.016, .030, .044), (.060, .095, .125), 2.2)])
    for s in (-1, 1): kasten('Wand', (.6, L, hh), 0, ort=(s * (hb + .3), m, hh / 2), mats=[W]); kasten('Taefel', (.18, L, 2.4), .03, ort=(s * (hb - .06), m, 1.2), mats=[HD]); kasten('Leiste', (.3, L, .2), .05, ort=(s * (hb - .10), m, 2.45), mats=[B])
    kasten('WandE', (21, .6, hh + 6), 0, ort=(0, -6, hh / 2), mats=[W]); kasten('WandE2', (21, .6, hh + 6), 0, ort=(0, 62, hh / 2), mats=[W]); kasten('Decke', (21, L, .5), 0, ort=(0, m, hh + .2), mats=[HD])
    for k in range(12): kasten('Balken', (21, .7, .8), .1, ort=(0, -4 + k * 6, hh - .3), mats=[holz()])
    bilder = []; rnd = random.Random(5); seq = ['hirsch', 'wal', 'drache', 'fuchs', 'eule', 'hase', 'krake', 'hirsch', 'eule', 'wal', 'fuchs', 'drache', 'krake', 'hase', 'eule', 'wal']
    for r in range(2):
        for i in range(16 - r):
            o = (-hb + .22, -2.6 + i * 4.0 + r * 2.0, 4.9 + r * 3.9); tier = seq[(i * (1 + 2 * r) + r * 3) % 16] if not (r == 0 and i in (3, 4, 5)) else ('wal', 'hirsch', 'drache')[i - 3]
            e, f = rahmen(o, 3.0, 3.0, math.pi / 2, tier, lebendig=lebendig == 'alle' or (r, i) in lebendig, hell=.10 if nacht else .04); bilder.append((e, f, o))
    for k in range(5): tisch((3.6, 4 + k * 12, 0), 8.5, 2.6).rotation_euler = (0, 0, math.pi / 2)
    for k in range(6):
        y = 1 + k * 11; schiffslaterne((1.5, y, 10.6), 1.2, licht_an=not nacht, st=300)
        bullauge((hb - .22, y + 5, 6.6), 1.9, -math.pi / 2, hell=.9 if nacht else 3.0, farbe=(.50, .66, 1) if nacht else (1, .9, .72))
        if k < 5: strahl('saal%d' % nacht, (hb - .5, y + 5, 6.8), (-6.5, y + 2.5, -.2), 1.6, 3.2, (.50, .68, 1) if nacht else (1, .86, .62), .10 if nacht else .07)
    licht('AREA', (hb - 1, 12, 9), 1500 * st * (1 if nacht else 1.4), (.42, .62, 1) if nacht else (1, .86, .66), 9, ziel=(-6, 12, 3)); licht('AREA', (hb - 1, 42, 9), 1300 * st * (1 if nacht else 1.4), (.42, .62, 1) if nacht else (1, .86, .66), 9, ziel=(-6, 42, 3))
    if not nacht: licht('AREA', (0, 20, 11.5), 1400, (1, .78, .5), 10, ziel=(0, 20, 0))
    return bilder


def tuer(ort, dreh_z=0., b=3.6, h=7.4, farbe=(.045, .085, .115), schild=None, offen=0., bogen=True):
    """Holztür mit Bullauge und Messing. Front nach -Y, Angel links. Gibt (Leer, Flügel) zurück."""
    e = leer('TuerE', ort=ort); e.rotation_euler = (0, 0, dreh_z); HD = holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75); B = messing(); T = mat('Tuer%.3f%.3f' % farbe[:2], farbe, rau=.45, korn=.25, korngroesse=6, fleck=.2)
    for x in (-b / 2 - .25, b / 2 + .25): kasten('TRa', (.5, .7, h + .3), .08, eltern=e, ort=(x, 0, h / 2), mats=[HD])
    kasten('TRo', (b + 1.0, .7, .5), .08, eltern=e, ort=(0, 0, h + .25), mats=[HD]); f = leer('Fluegel', e, (-b / 2, 0, 0)); f.rotation_euler = (0, 0, offen)
    kasten('TB', (b, .26, h), .05, eltern=f, ort=(b / 2, 0, h / 2), mats=[T])
    for z in (.9, h - .9): kasten('TBa', (b * .96, .34, .26), .05, eltern=f, ort=(b / 2, 0, z), mats=[B])
    ring('TBu', .55, .08, n=36, eltern=f, ort=(b / 2, -.14, h * .74), mats=[B]); walze('TGl', .52, .29, n=30, achse='Y', eltern=f, ort=(b / 2, 0, h * .74), mats=[mat('TuerGlas', (.02, .05, .08), rau=.08, lack=1)]); kugel('TKn', .17, eltern=f, ort=(b * .88, -.28, h * .46), mats=[B]); kugel('TKn2', .17, eltern=f, ort=(b * .88, .28, h * .46), mats=[B])
    if schild: kasten('TSch', (1.3, .06, .5), .03, eltern=f, ort=(b / 2, -.16, h * .58), mats=[B]); schrift(schild, .34, F_SERIF, .005, eltern=f, ort=(b / 2, -.20, h * .58), dreh=(math.pi / 2, 0, 0), mats=[tusche()])
    return e, f


def gang(laenge=60, tueren=True, licht_an=True):
    """Schlafgang entlang Y, Breite 9. Gibt Liste (Regler, Licht, Ort, Flügel) der Nachtlichter zurück."""
    W = stein('SteinGang', (.030, .064, .092), (.044, .088, .122)); HD = holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75); L = laenge; m = L / 2 - 6; out = []
    kasten('Boden', (9.6, L, .4), 0, ort=(0, m, -.2), mats=[holz('Dielen', (.045, .022, .012), (.10, .050, .024), rau=.35, richtung=(2.2, .25, 2))]); teppich(-6, L - 6, 3.4); kasten('Decke', (9.6, L, .4), 0, ort=(0, m, 10.2), mats=[HD])
    for s in (-1, 1): kasten('Wand', (.6, L, 10), 0, ort=(s * 4.8, m, 5), mats=[W]); kasten('Leiste', (.2, L, .2), .05, ort=(s * 4.45, m, 1.5), mats=[HD])
    kasten('WandE', (9.6, .5, 10), 0, ort=(0, L - 6, 5), mats=[W]); bullauge((0, L - 6.4, 6.2), 1.7, 0, hell=1.6, farbe=(.5, .7, 1))
    for k in range(int(L / 7)):
        y = 1 + k * 7
        for s in (-1, 1):
            f = tuer((s * 4.35, y, 0), -s * math.pi / 2, schild=str(200 + k * 2 + (s > 0)))[1] if tueren else None
            m_, st = leuchtregler('NL%d%d' % (k, s), (1, .62, .26), 9); kugel('NLk', .30, ort=(s * 4.1, y, 8.35), mats=[m_]); ring('NLr', .33, .05, n=24, ort=(s * 4.1, y, 8.35), dreh=(math.pi / 2, 0, 0), mats=[messing()]); l = licht('POINT', (s * 3.2, y, 7.8), 190, (1, .66, .34), .4); out.append((st, l, (s * 4.1, y, 8.35), f))
    for k in range(int(L / 7)): kasten('Spant', (9.2, .5, .6), .1, ort=(0, 4.5 + k * 7, 9.8), mats=[holz()])
    return out


def besenkammer(nachtlicht=True):
    """Nilos Zimmer: 9 x 10, Blick nach +Y, Bett links, leere Wand rechts hinten. Gibt dict mit den Teilen zurück."""
    Hz = holz('Bretter', (.070, .034, .018), (.16, .080, .040), rau=.7, richtung=(4, 4, .45)); HD = holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75)
    kasten('Boden', (10, 11, .3), 0, ort=(0, 0, -.15), mats=[holz('Dielen', (.045, .022, .012), (.10, .050, .024), rau=.45, richtung=(2.2, .25, 2))])
    for x in (-5, 5): kasten('W', (.3, 11, 9), 0, ort=(x, 0, 4.5), mats=[Hz])
    kasten('W', (10, .3, 9), 0, ort=(0, 5.5, 4.5), mats=[Hz]); kasten('De', (10, 11, .3), 0, ort=(0, 0, 9), mats=[HD])
    for x in range(-4, 6): kasten('Fuge', (.03, .05, 9), 0, ort=(x, 5.33, 4.5), mats=[tusche()])
    kasten('Regal', (3.6, 1.1, .16), .03, ort=(3.0, 4.7, 5.6), mats=[HD]); kasten('Regal', (3.6, 1.1, .16), .03, ort=(3.0, 4.7, 7.2), mats=[HD])
    rnd = random.Random(8)
    for z in (5.7, 7.3):
        x = 1.5
        while x < 4.5: r = rnd.uniform(.16, .32); h = rnd.uniform(.5, 1.1); walze('Dose', r, h, rund=.04, n=20, ort=(x + r, 4.7, z + h / 2), mats=[mat('Dose%d' % rnd.randrange(5), rnd.choice([(.45, .08, .05), (.06, .22, .26), (.55, .34, .08), (.20, .22, .24), (.10, .14, .30)]), rau=.35, metall=.3)]); x += r * 2 + .08
    besen((4.3, 2.9, 0), (.10, .12, .5)); besen((4.5, 1.9, 0), (-.05, .16, 1.2)); b, ki, de = bett((-2.9, 1.5, 0), (.09, .16, .24)); g, au, mu = eimer((1.0, 3.7, 0), 1.0, dreh=-.25); schrift('GUSTAV', .20, F_HAND, .004, ort=(1.0, 3.0, 2.1), dreh=(math.pi / 2, 0, 0)).hide_render = True
    m_, st = leuchtregler('NLk', (1, .62, .26), 9); nl = leer('NL', ort=(-.3, 4.9, 4.2)); kugel('NLb', .26, eltern=nl, mats=[m_]); kasten('NLs', (.5, .5, .2), .06, eltern=nl, ort=(0, .1, -.35), mats=[messing()]); l = licht('POINT', (0, -.9, .2), 420, (1, .62, .30), .35, eltern=nl)
    if not nachtlicht: st(0); l.data.energy = 0
    bullauge((-2.9, 5.28, 6.2), .85, 0, hell=1.2, farbe=(.5, .7, 1))
    return dict(bett=b, kissen=ki, decke=de, gustav=g, augen=au, mund=mu, nachtlicht=(st, l), nl=nl)


def kinderzimmer(stand='abend', fenster=True):
    """Nilos Zimmer zu Hause: warmes Holz, großes rundes Fenster bei +Y. 14 x 14."""
    Hz = holz('HeimHolz', (.15, .070, .030), (.30, .150, .066), rau=.6, richtung=(1.2, 1.2, .35)); HD = holz('HeimDunkel', (.070, .030, .014), (.13, .060, .028), rau=.6)
    kasten('Boden', (16, 16, .3), 0, ort=(0, 0, -.15), mats=[holz('Dielen', (.045, .022, .012), (.10, .050, .024), rau=.45, richtung=(2.2, .25, 2))])
    for x in (-8, 8): kasten('W', (.3, 16, 11), 0, ort=(x, 0, 5.5), mats=[Hz])
    # Rückwand mit rundem Loch
    bm = bmesh.new(); n = 40; r = 3.1; cz = 6.0; aus = []; inn = []
    for i in range(n):
        a = 2 * math.pi * i / n; c, s = math.cos(a), math.sin(a); q = max(abs(c) / 8, (s / 5.0 if s > 0 else -s / 6.0)); aus.append(bm.verts.new((c / q, 0, cz + s / q))); inn.append(bm.verts.new((c * r, 0, cz + s * r)))
    for i in range(n): bm.faces.new((aus[i], aus[(i + 1) % n], inn[(i + 1) % n], inn[i]))
    o = objekt('RW', _fertig(bm, 'RW', False), ort=(0, 8, 0), mats=[Hz]); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .5; so.offset = 0
    ring('FeR', r + .05, .22, n=56, ort=(0, 7.8, cz), mats=[HD]); [kasten('FeS', (r * 2, .16, .16), .03, ort=(0, 7.9, cz), dreh=(0, w, 0), mats=[HD]) for w in (0, math.pi / 2)]
    kasten('FeB', (7.4, 1.5, .25), .08, ort=(0, 7.3, cz - r - .2), mats=[HD]); kasten('De', (16, 16, .3), 0, ort=(0, 0, 11), mats=[HD])
    for x in (-6, -2, 2, 6): kasten('Bal', (.5, 16, .7), .08, ort=(x, 0, 10.6), mats=[HD])
    for x in (-4.2, 4.2): rohr('Vor', [(x, 7.3, 10.2), (x * 1.05, 7.1, 7), (x * 1.16, 7.3, 4), (x * 1.12, 7.2, 1.2)], .5, mats=[mat('Vorhang', (.24, .07, .05), rau=.95, samt=.6)])
    return dict(fenster=(0, 8, cz), r=r)
