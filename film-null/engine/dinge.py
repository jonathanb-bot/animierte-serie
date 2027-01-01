"""Requisiten: Chipstüte, Handy, Sandwich, Rucksack, Uhr, Möbel, Auto, Kettenglieder …"""
import math, os, random
import bpy, bmesh
from mathutils import Vector, Matrix
from .basis import *
from .basis import _fertig, Knoten
from .system import TECH, FETT, TITEL
pi, S, C = math.pi, math.sin, math.cos


def chipstuete(eltern=None, ort=(0, 0, 0), gr=1.0):
    """Offene Chipstüte, Öffnung nach +Z, Vorderseite -Y, ca. .9 breit und 1.3 hoch. Marke frei erfunden: KRÄSH."""
    e = leer('Chips', eltern, ort); e.scale = (gr,) * 3; R = mat('ChipsRot', (.70, .035, .02), rau=.25, metall=.55, korn=.35, korngroesse=7); Gb = mat('ChipsGelb', (1, .58, .04), rau=.35); I = mat('ChipsInnen', (.50, .50, .54), rau=.25, metall=.9); W = mat('ChipsW', (1, .95, .85), rau=.5)
    bm = bmesh.new(); n = 28; K = []
    for z, b, t in ((-.66, .44, .03), (-.56, .45, .12), (-.1, .47, .24), (.35, .46, .25), (.62, .48, .27)): K.append([bm.verts.new((math.copysign(abs(C(w)) ** .6, C(w)) * b, S(w) * t, z + (.05 * S(5 * w) if z > .5 else 0))) for w in [2 * pi * i / n for i in range(n)]])
    for A, B in zip(K, K[1:]):
        for i in range(n): bm.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]))
    o = objekt('ChTuete', _fertig(bm, 'ChTuete'), eltern=e, mats=[R, I]); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .012; so.material_offset = 1
    walze('ChEtikett', .29, .02, n=30, achse='Y', eltern=e, ort=(0, -.262, .03), mats=[Gb]); schrift('KRÄSH', .20, TITEL, .004, eltern=e, ort=(0, -.285, .06), dreh=(pi / 2, 0, 0), mats=[R]); schrift('CHIPS', .085, FETT, .002, eltern=e, ort=(0, -.285, -.09), dreh=(pi / 2, 0, 0), mats=[R]); rnd = random.Random(3)
    for i in range(7): chip(e, (rnd.uniform(-.26, .26), rnd.uniform(-.1, .1), .50 + rnd.uniform(0, .16)), 1.1, i, (rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(0, 3)))
    return e


def chip(eltern=None, ort=(0, 0, 0), gr=1.0, saat=1, dreh=(0, 0, 0)):
    """Ein einzelner gewölbter Kartoffelchip, Durchmesser ca. .3."""
    bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=18, radius=.16); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=0); f = bm.faces[:]; bmesh.ops.poke(bm, faces=f)
    for v in bm.verts: v.co.z = .9 * (v.co.x ** 2 - .6 * v.co.y ** 2) * 2; v.co.x *= 1.2
    o = objekt('Chip', _fertig(bm, 'Chip'), eltern=eltern, ort=ort, dreh=dreh, mats=[mat('ChipGelb', (.95, .55, .10), rau=.5, korn=.3, korngroesse=30, fleck=.25)]); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .018; o.scale = (gr,) * 3; return o


def handy(eltern=None, ort=(0, 0, 0), dreh=(0, 0, 0), gr=1.0, bild='spiel'):
    """Handy, Bildschirm nach -Y, Höhe .86. bild: 'spiel', 'anruf', 'kein_netz'. Gibt (Leer, Licht) zurück."""
    e = leer('Handy', eltern, ort); e.rotation_euler = dreh; e.scale = (gr,) * 3; kasten('HyK', (.44, .055, .88), .05, eltern=e, mats=[mat('HyGeh', (.015, .016, .02), rau=.25, metall=.6)]); F = {'spiel': (.30, .75, 1), 'anruf': (.25, 1, .5), 'kein_netz': (.55, .62, .75)}[bild]; kasten('HyS', (.38, .01, .78), .02, eltern=e, ort=(0, -.028, 0), mats=[leuchtmat('HyS_' + bild, tuple(f * .35 for f in F), 1.3)]); W = leuchtmat('HyW', (1, 1, 1), 2.2); R = leuchtmat('HyR', (1, .12, .10), 3)
    if bild == 'kein_netz':
        for i in range(4): kasten('HyB', (.045, .004, .05 + .05 * i), 0, eltern=e, ort=(-.09 + .06 * i, -.037, .08 + .025 * i), mats=[leuchtmat('HyGrau', (.35, .38, .45), .8)])
        kasten('HyX', (.34, .004, .028), 0, eltern=e, ort=(0, -.040, .14), dreh=(0, .75, 0), mats=[R]); schrift('KEIN NETZ', .062, FETT, 0, eltern=e, ort=(0, -.038, -.10), dreh=(pi / 2, 0, 0), mats=[W])
    elif bild == 'spiel':
        rnd = random.Random(5)
        for i in range(12): kasten('HyP', (.055, .004, .055), .01, eltern=e, ort=(-.14 + .07 * (i % 5), -.037, -.30 + .075 * (i // 5) + .02 * rnd.random()), mats=[leuchtmat('HyP%d' % (i % 4), [(1, .4, .1), (.2, 1, .4), (1, .9, .2), (.9, .3, 1)][i % 4], 2.)])
        schrift('12 480', .07, FETT, 0, eltern=e, ort=(0, -.038, .30), dreh=(pi / 2, 0, 0), mats=[W])
    else: kugel('HyG', .10, eltern=e, ort=(0, -.032, .12), skal=(1, .05, 1), mats=[W]); walze('HyA', .06, .01, n=20, achse='Y', eltern=e, ort=(0, -.036, -.25), mats=[R])
    l = licht('AREA', (0, -.06, 0), 5 * gr * gr, F, .4 * gr, ziel=(0, -2, .1), eltern=e); return e, l


def sandwich(eltern=None, ort=(0, 0, 0), gr=1.0, biss=True):
    """Dreieckiges Sandwich, angebissen, ca. .9 breit, liegt in der XZ-Ebene."""
    e = leer('Sandwich', eltern, ort); e.scale = (gr,) * 3; B = mat('Brot', (.72, .42, .17), rau=.9, korn=.5, korngroesse=20); K = mat('Krume', (.95, .80, .55), rau=.95, korn=.5, korngroesse=26); P = [(-.5, -.25), (.5, -.25), (.30, .05), (.16, .08), (.10, .22), (-.02, .24), (-.06, .40), (-.5, .55)] if biss else [(-.5, -.25), (.5, -.25), (-.5, .6)]
    for y, m, s_, d in ((-.16, K, 1, .10), (-.055, mat('Salat', (.12, .50, .05), rau=.5, korn=.6, korngroesse=12), 1.07, .03), (-.02, mat('Kaese', (1, .58, .06), rau=.4), 1.04, .03), (.012, mat('Tomate', (.75, .05, .03), rau=.3), .98, .035), (.05, K, 1, .10)): flaeche('SwS', [(x * s_, z * s_) for x, z in P], d, eltern=e, ort=(0, y, 0), mats=[m])
    for y in (-.175, .14): flaeche('SwK', [(-.52, -.27), (.52, -.27), (.50, -.21), (-.46, -.21), (-.46, .56), (-.52, .57)], .03, eltern=e, ort=(0, y, 0), mats=[B])
    return e


def rucksack(eltern=None, ort=(0, 0, 0), farbe=(.10, .11, .13), gr=1.0, dreh=(0, 0, 0)):
    """Rucksack, Vorderseite -Y, 1.5 breit, 1.9 hoch, Ursprung in der Mitte."""
    e = leer('Rucksack', eltern, ort); e.rotation_euler = dreh; e.scale = (gr,) * 3; M = mat('Ruck_%.2f_%.2f' % farbe[:2], farbe, rau=.8, korn=.3, korngroesse=40); D = mat('RuckD', (.02, .02, .025), rau=.7); G = mat('RuckZ', (.6, .6, .62), rau=.3, metall=1); kasten('RuK', (1.45, .80, 1.9), .28, seg=5, eltern=e, mats=[M]); kasten('RuT', (1.10, .34, .78), .14, eltern=e, ort=(0, -.45, -.42), mats=[M]); rohr('RuZ', [(-.62, -.30, .2), (-.60, -.33, .75), (0, -.36, .93), (.60, -.33, .75), (.62, -.30, .2)], .022, eltern=e, mats=[G]); kasten('RuZ2', (.95, .02, .03), .005, eltern=e, ort=(0, -.63, -.12), mats=[G]); rohr('RuGr', [(-.16, .2, .92), (-.15, .2, 1.14), (.15, .2, 1.14), (.16, .2, .92)], .045, eltern=e, mats=[D])
    for v in (-1, 1): rohr('RuGu', [(v * .42, .36, .85), (v * .50, .78, .55), (v * .52, .70, -.3), (v * .45, .36, -.75)], .07, eltern=e, mats=[D])
    return e


def dose(ort, dreh=(0, 0, 0), farbe=(.05, .40, .85), eltern=None):
    e = leer('Dose', eltern, ort); e.rotation_euler = dreh; walze('DoK', .17, .56, rund=.03, n=24, eltern=e, ort=(0, 0, .28), mats=[mat('Dose_%.2f' % farbe[0], farbe, rau=.22, metall=.8)]); walze('DoD', .15, .02, n=24, eltern=e, ort=(0, 0, .565), mats=[mat('DoseD', (.6, .6, .63), rau=.25, metall=1)]); kasten('DoS', (.16, .01, .2), .01, eltern=e, ort=(0, -.168, .3), mats=[mat('DoseS', (1, 1, 1), rau=.4)]); return e


def wanduhr(ort, r=.95, dreh_z=0., eltern=None):
    """Gibt (Leer, stelle(stunde_dezimal, sekunden)) zurück. Blatt nach -Y."""
    e = leer('Uhr', eltern, ort); e.rotation_euler = (0, 0, dreh_z); D = mat('UhrD', (.01, .01, .012), rau=.4); walze('UhB', r, .10, n=48, achse='Y', eltern=e, mats=[mat('UhrB', (.85, .85, .82), rau=.5)]); ring('UhR', r, .07, n=56, eltern=e, ort=(0, -.05, 0), mats=[D]); Z = []
    for i in range(12): a = i * pi / 6; kasten('UhS', (.04 if i % 3 else .07, .02, .12 if i % 3 else .2), 0, eltern=e, ort=(S(a) * r * .82, -.06, C(a) * r * .82), dreh=(0, a, 0), mats=[D])
    for b, l, y, m in ((.075, .50, -.07, D), (.05, .74, -.085, D), (.022, .80, -.10, mat('UhrRot', (.8, .03, .02), rau=.4))): z = leer('UhZ', e, (0, y, 0)); kasten('UhZe', (b, .015, l * r), .004, eltern=z, ort=(0, 0, l * r * .42), mats=[m]); Z.append(z)
    kugel('UhM', .06, eltern=e, ort=(0, -.10, 0), n=12, mats=[D])
    def stelle(h, sek=0.): Z[0].rotation_euler = (0, (h % 12) * pi / 6, 0); Z[1].rotation_euler = (0, (h % 1) * 2 * pi, 0); Z[2].rotation_euler = (0, math.floor(sek) * pi / 30, 0)
    stelle(21.4); return e, stelle


def armbanduhr(f, seite='L'):
    """Uhr am Handgelenk einer Figur."""
    e = leer('Armbanduhr', f.unterarm[seite], (0, -.02, -.80)); ring('AuB', .47, .05, n=32, eltern=e, dreh=(pi / 2, 0, 0), mats=[mat('AuBand', (.02, .02, .025), rau=.6)]); s = 1 if seite == 'L' else -1; kasten('AuG', (.10, .40, .34), .05, eltern=e, ort=(s * .50, 0, 0), mats=[mat('HyGeh', (.015, .016, .02), rau=.25, metall=.6)]); kasten('AuS', (.02, .32, .26), .02, eltern=e, ort=(s * .555, 0, 0), mats=[leuchtmat('AuS', (.2, .8, 1), 1.6)]); return e


def auto(ort, dreh=(0, 0, 0), farbe=(.10, .16, .24), gr=1.0, kaputt=True):
    """Kompaktwagen, 9 lang (Y), 4 breit, 3.2 hoch, Ursprung unten Mitte. Umgekippt: dreh=(0, pi/2, …) und ort anheben (Breite/2 = 2)."""
    e = leer('Auto', ort=ort); e.rotation_euler = dreh; e.scale = (gr,) * 3; L = mat('Lack_%.2f_%.2f' % farbe[:2], farbe, rau=.32 if not kaputt else .5, metall=.5, lack=.5, korn=.1 if not kaputt else .5, korngroesse=3, fleck=.3 if kaputt else 0); D = mat('AutoD', (.012, .012, .015), rau=.6); Gl = mat('AutoGlas', (.02, .03, .045), rau=.08, lack=1); F = mat('Felge', (.35, .35, .38), rau=.3, metall=1)
    kasten('AuU', (3.9, 8.8, 1.25), .34, eltern=e, ort=(0, 0, 1.25), mats=[L]); o = kasten('AuO', (3.4, 4.6, 1.35), .36, eltern=e, ort=(0, .45, 2.45), mats=[Gl]); kasten('AuDach', (3.2, 3.5, .22), .10, eltern=e, ort=(0, .45, 3.12), mats=[L])
    for x in (-1, 1):
        for y in (-1.85, .35, 2.7): kasten('AuSaeu', (.16, .22, 1.25), .04, eltern=e, ort=(x * 1.66, y, 2.45), dreh=(.5 if y < -1 else -.5 if y > 2 else 0, 0, 0), mats=[L])
        for y in (-2.7, 2.7): walze('AuRad', .86, .55, rund=.12, n=30, achse='X', eltern=e, ort=(x * 1.80, y, .86), mats=[D]); walze('AuFel', .48, .58, n=18, achse='X', eltern=e, ort=(x * 1.82, y, .86), mats=[F])
        kasten('AuLi', (.75, .12, .34), .08, eltern=e, ort=(x * 1.35, -4.36, 1.45), mats=[mat('AutoLicht', (.7, .7, .65), rau=.15)]); kasten('AuRu', (.7, .12, .30), .08, eltern=e, ort=(x * 1.38, 4.36, 1.5), mats=[mat('AutoRueck', (.4, .01, .01), rau=.2)])
    kasten('AuGrill', (1.7, .10, .42), .05, eltern=e, ort=(0, -4.38, 1.28), mats=[D]); return e


def sitzbank(ort, dreh_z=0., b=5.0):
    e = leer('Bank', ort=ort); e.rotation_euler = (0, 0, dreh_z); H = mat('BankHolz', (.36, .16, .055), rau=.55, korn=.3, korngroesse=12, fleck=.2); D = mat('BankEisen', (.03, .035, .04), rau=.45, metall=.7); [kasten('BaS', (b, .34, .12), .03, eltern=e, ort=(0, -.45 + .42 * i, 1.35), mats=[H]) for i in range(3)]; [kasten('BaL', (b, .10, .32), .03, eltern=e, ort=(0, .75, 1.95 + .42 * i), dreh=(-.12, 0, 0), mats=[H]) for i in range(2)]; [kasten('BaF', (.16, 1.3, .14), .04, eltern=e, ort=(x * b * .4, 0, 1.2), mats=[D]) or kasten('BaF2', (.16, .16, 1.2), .03, eltern=e, ort=(x * b * .4, y, .6), mats=[D]) for x in (-1, 1) for y in (-.5, .6)]; kasten('BaLe', (.14, .14, 1.4), .03, eltern=e, ort=(-b * .4, .8, 1.8), mats=[D]); kasten('BaLe', (.14, .14, 1.4), .03, eltern=e, ort=(b * .4, .8, 1.8), mats=[D]); return e


# ------------------------------------------------------------ Ketten
def gliednetz(r=.5, d=.13, m=None):
    """Ein Kettenglied als Netz, lang in Z."""
    bm = bmesh.new(); n, k = 20, 8; K = []
    for i in range(n): a = 2 * pi * i / n; c = Vector((C(a) * r * .62, 0, S(a) * r + math.copysign(r * .28, S(a)) * (abs(S(a)) > .02))); t = Vector((C(a), 0, S(a))); K.append([bm.verts.new(c + t * C(b) * d + Vector((0, S(b) * d, 0))) for b in [2 * pi * j / k for j in range(k)]])
    for i in range(n):
        for j in range(k): bm.faces.new((K[i][j], K[(i + 1) % n][j], K[(i + 1) % n][(j + 1) % k], K[i][(j + 1) % k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = _fertig(bm, 'Glied'); me.materials.append(m or mat('Kette', (.014, .013, .018), rau=.35, metall=.9, korn=.25, korngroesse=6)); return me


class Kette:
    """Kette aus echten Gliedern entlang einer Kurve. punkte = Liste von Punkten oder Funktion u(0..1) -> Punkt.
    k.pose(punkte, x=1): neu legen (bewegte Ketten), x = sichtbarer Anteil von Anfang an."""
    def __init__(s, punkte, r=.5, d=.13, m=None, anzahl=None, eltern=None):
        s.r = r; me = gliednetz(r, d, m); f = s._f(punkte); L = sum((f((i + 1) / 60) - f(i / 60)).length for i in range(60)); s.n = anzahl or max(2, int(L / (r * 2.05))); s.o = [objekt('Ke', me, eltern=eltern) for _ in range(s.n)]; s.pose(punkte)

    def _f(s, p):
        if callable(p): return lambda u: Vector(p(u))
        q = [Vector(v) for v in p]; l = [0.]
        for a, b in zip(q, q[1:]): l.append(l[-1] + (b - a).length)
        def f(u):
            z = max(0., min(1., u)) * l[-1]
            for i in range(len(q) - 1):
                if z <= l[i + 1] or i == len(q) - 2: return q[i].lerp(q[i + 1], (z - l[i]) / max(1e-6, l[i + 1] - l[i]))
        return f

    def pose(s, punkte, x=1.0):
        f = s._f(punkte)
        for i, o in enumerate(s.o):
            u = (i + .5) / s.n; d = f(min(1, u + .004)) - f(max(0, u - .004)); o.location = f(u); q = (d if d.length > 1e-6 else Vector((0, 0, 1))).to_track_quat('Z', 'Y'); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q @ Matrix.Rotation(pi / 2 * (i % 2), 3, 'Z').to_quaternion(); o.hide_render = u > x; o.scale = (1, 1, 1)


def splitter_krone(eltern=None, ort=(0, 0, 0), gr=1.0):
    """Der kleine schwarze Splitter von Malzars Krone (ca. .5 lang), mit feinem violettem Glimmen."""
    e = leer('KSplitter', eltern, ort); e.scale = (gr,) * 3; m = mat('KSplitterM', (.006, .005, .009), rau=.12, metall=.7, lack=1); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=.16)
    rnd = random.Random(6)
    for v in bm.verts: v.co = Vector((v.co.x * .55, v.co.y * .35, v.co.z * 1.7)) * rnd.uniform(.75, 1.2)
    objekt('KSpK', _fertig(bm, 'KSpK', False), eltern=e, mats=[m]); rohr('KSpG', [(.0, -.055, -.16), (.03, -.07, 0), (-.01, -.05, .17)], .008, eltern=e, mats=[leuchtmat('KSpL', (.75, .25, 1), 9)]); return e
