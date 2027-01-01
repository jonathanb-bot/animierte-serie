"""Requisiten für Nahaufnahmen und Räume."""
import math, os, random
import bpy, bmesh
from mathutils import Vector, Matrix, noise
from .basis import *
from .basis import _fertig, _mats

TEX = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'texturen'))
F_SERIF, F_HAND, F_PLAKAT = (os.path.join(TEX, x) for x in ('Serif-Bold.ttf', 'Hand.ttf', 'Plakat.ttf'))


def messing(): return mat('Messing', (.85, .48, .14), rau=.25, metall=1)
def eisen(): return mat('Eisen', (.10, .11, .13), rau=.4, metall=.9, korn=.2)
def papier(): return mat('Papier', (.80, .72, .56), rau=.85, korn=.15, korngroesse=50)
def tusche(): return mat('Tusche', (.008, .009, .016), rau=.6)


def glas(name='Glas', farbe=(.8, .9, 1), deckung=.10, rau=.03):
    """Billiges Glas: durchsichtig mit Spiegelung am Rand."""
    if name in _mats: return _mats[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    aus = N('ShaderNodeOutputMaterial'); t = N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (*farbe, 1); g = N('ShaderNodeBsdfAnisotropic'); g.inputs[0].default_value = (1, 1, 1, 1); g.inputs['Roughness'].default_value = rau
    f = N('ShaderNodeFresnel'); f.inputs[0].default_value = 1.45; a = N('ShaderNodeMath'); a.inputs[1].default_value = deckung; L(f.outputs[0], a.inputs[0]); mi = N('ShaderNodeMixShader'); L(a.outputs[0], mi.inputs[0]); L(t.outputs[0], mi.inputs[1]); L(g.outputs[0], mi.inputs[2]); L(mi.outputs[0], aus.inputs[0])
    _mats[name] = m; return m


def flamme(eltern=None, ort=(0, 0, 0), gr=1.0, licht_st=60, farbe=(1, .50, .12)):
    """Flammentropfen mit hellem Kern und Licht. setze(hell, t) lässt sie flackern."""
    e = leer('FlammeG', eltern, ort); m, st = leuchtregler('FlammeM', (1, .30, .035), 5); m2, st2 = leuchtregler('FlammeK', (1, .72, .30), 11)
    def tropfen(r, h, mm):
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=18, v_segments=14, radius=1)
        for v in bm.verts:
            z = (v.co.z + 1) / 2; f = (1 - z) ** .55 * (1.25 if z < .4 else 1.25 - (z - .4) * .9); v.co.x *= r * f * 1.1; v.co.y *= r * f * 1.1; v.co.z = z * h
        o = objekt('Tropfen', _fertig(bm, 'Tropfen'), eltern=e, mats=[mm]); o.visible_shadow = False; return o
    a, b = tropfen(.16 * gr, .62 * gr, m), tropfen(.085 * gr, .36 * gr, m2); l = licht('POINT', (0, 0, .25 * gr), licht_st, (1, .56, .22), .06 * gr, eltern=e)

    def setze(hell, t=0.):
        fl = 1 + .10 * math.sin(t * 23) + .07 * math.sin(t * 37 + 1); h = max(0., hell); st(5 * h); st2(11 * h); l.data.energy = licht_st * h * fl
        g = max(.001, min(1.3, h ** .4)) * (1 if h > .003 else .001); a.scale = (g, g, g * (1 + .14 * math.sin(t * 19))); b.scale = (g, g, g * (1 + .10 * math.sin(t * 27))); a.rotation_euler = b.rotation_euler = (.08 * math.sin(t * 11), .08 * math.sin(t * 13 + 2), 0)
    e['setze'] = 1; setze(1); return e, setze


class GrosseLaterne:
    """Nilos Laterne für Nahaufnahmen, Höhe ca. 2,2. Türchen vorn (-Y) mit Riegel, Öl im Fuß, Flamme."""

    def __init__(s, ort=(0, 0, 0), gr=1.0, eltern=None, oel=.5, licht_st=120):
        B = messing(); s.wurzel = e = leer('GrLaterne', eltern, ort); e.scale = (gr,) * 3
        walze('Fuss', .62, .16, rund=.05, eltern=e, ort=(0, 0, .08), mats=[B]); walze('FussR', .54, .06, eltern=e, ort=(0, 0, .19), mats=[B])
        walze('Tank', .50, .44, eltern=e, ort=(0, 0, .43), mats=[glas('OelGlas', (1, .96, .88), .12)]); s.oel = walze('Oel', .46, .40, eltern=e, ort=(0, 0, .22), mitte=(0, 0, .20), mats=[mat('Oel', (.90, .42, .03), rau=.08, leucht=.55, leuchtfarbe=(1, .42, .03), lack=.8)]); s.setze_oel(oel)
        walze('Mitte', .54, .08, rund=.02, eltern=e, ort=(0, 0, .69), mats=[B]); walze('Dochthalter', .13, .16, r2=.08, eltern=e, ort=(0, 0, .80), mats=[B]); walze('Docht', .035, .10, n=10, eltern=e, ort=(0, 0, .91), mats=[mat('Docht', (.05, .04, .035), rau=.9)])
        for i in range(4):
            a = math.pi / 4 + i * math.pi / 2; kasten('Strebe', (.08, .08, .98), .02, eltern=e, ort=(.47 * math.cos(a), .47 * math.sin(a), 1.20), dreh=(0, 0, a), mats=[B])
        for a in (0, math.pi / 2, math.pi): kasten('Scheibe', (.64, .02, .92), 0, eltern=e, ort=(.46 * math.cos(a), .46 * math.sin(a), 1.20), dreh=(0, 0, a + math.pi / 2), mats=[glas()])
        walze('Dachring', .54, .09, rund=.03, eltern=e, ort=(0, 0, 1.72), mats=[B]); walze('Dach', .56, .38, r2=.16, n=8, eltern=e, ort=(0, 0, 1.95), mats=[B]); walze('Kamin', .13, .18, eltern=e, ort=(0, 0, 2.20), mats=[B]); kugel('Knauf', .09, eltern=e, ort=(0, 0, 2.33), mats=[B])
        rohr('Henkel', [(-.50, 0, 1.75), (-.66, 0, 2.2), (-.34, 0, 2.72), (0, 0, 2.84), (.34, 0, 2.72), (.66, 0, 2.2), (.50, 0, 1.75)], .035, eltern=e, mats=[B])
        s.tuer = leer('Tuer', e, (-.33, -.47, 1.20)); kasten('TuerGlas', (.56, .02, .84), 0, eltern=s.tuer, ort=(.33, 0, 0), mats=[glas()])
        for z in (-.43, .43): kasten('TuerR', (.66, .06, .07), .015, eltern=s.tuer, ort=(.33, 0, z), mats=[B])
        for x in (.03, .63): kasten('TuerS', (.07, .06, .92), .015, eltern=s.tuer, ort=(x, 0, 0), mats=[B])
        s.riegel = leer('Riegel', s.tuer, (.63, -.06, 0)); kasten('RiegelA', (.26, .05, .08), .02, eltern=s.riegel, ort=(.06, 0, 0), mats=[B]); kugel('RiegelK', .06, eltern=s.riegel, ort=(-.05, -.04, 0), mats=[B])
        s.flamme, s.glut = flamme(e, (0, 0, .93), 1.05, licht_st)

    def setze_oel(s, x): s.oel.scale = (1, 1, max(.004, x))
    def offen(s, x): s.tuer.rotation_euler = (0, 0, -1.9 * x); s.riegel.rotation_euler = (0, min(1, x * 6) * 1.1, 0)


def streichholz(eltern=None, ort=(0, 0, 0), gr=1.0, an=False, licht_st=50):
    """Zeigt nach +Z, Länge 1 * gr. Gibt (Leer, setze) zurück, setze(hell, t) entzündet es."""
    e = leer('Streichholz', eltern, ort); kasten('Holz', (.07 * gr, .07 * gr, 1.0 * gr), .008 * gr, eltern=e, ort=(0, 0, .5 * gr), mats=[mat('HolzHell', (.80, .58, .32), rau=.7)]); kugel('Kopf', .075 * gr, eltern=e, ort=(0, 0, 1.0 * gr), skal=(1, 1, 1.4), n=14, mats=[mat('Zuendkopf', (.55, .04, .02), rau=.6)])
    f, st = flamme(e, (0, 0, 1.0 * gr), .8 * gr, licht_st); st(1 if an else 0); return e, st


def schachtel(eltern=None, ort=(0, 0, 0), gr=1.0, offen=.0, anzahl=3):
    """Konrads Streichholzschachtel mit Stern."""
    e = leer('Schachtel', eltern, ort); W = mat('SchWeiss', (.85, .83, .78), rau=.6, korn=.1); G = mat('SchGold', (1, .55, .12), rau=.3, metall=.8); R = mat('SchReibe', (.10, .05, .04), rau=1, korn=.8, korngroesse=90)
    kasten('Huelle', (1.0 * gr, .62 * gr, .28 * gr), .02 * gr, eltern=e, mats=[W]); kasten('Reibe', (.98 * gr, .01 * gr, .2 * gr), 0, eltern=e, ort=(0, -.315 * gr, 0), mats=[R])
    st = [(math.sin(i * math.pi / 5) * (.20 if i % 2 == 0 else .085) * gr, math.cos(i * math.pi / 5) * (.20 if i % 2 == 0 else .085) * gr) for i in range(10)]; flaeche('SchStern', st, .01 * gr, eltern=e, ort=(0, 0, .15 * gr), dreh=(-math.pi / 2, 0, 0), mats=[G])
    l = leer('Lade', e, (offen * .8 * gr, 0, 0)); kasten('LadeK', (.94 * gr, .56 * gr, .20 * gr), .01 * gr, eltern=l, ort=(0, 0, -.01 * gr), mats=[papier()])
    for i in range(anzahl): kasten('SH', (.86 * gr, .05 * gr, .05 * gr), .01 * gr, eltern=l, ort=(.02 * gr, (-.18 + i * .09) * gr, .11 * gr), mats=[mat('HolzHell', (.80, .58, .32), rau=.7)]); kugel('SHK', .038 * gr, eltern=l, ort=(.44 * gr, (-.18 + i * .09) * gr, .11 * gr), n=10, mats=[mat('Zuendkopf', (.55, .04, .02), rau=.6)])
    return e, l


def eimer(ort=(0, 0, 0), gr=1.0, gesicht=True, dreh=0.):
    """Gustav. Gibt (Leer, [Augen], Mund) zurück."""
    e = leer('Gustav', ort=ort); e.scale = (gr,) * 3; e.rotation_euler = (0, 0, dreh); Z = mat('Zink', (.45, .50, .55), rau=.35, metall=.85, korn=.15, korngroesse=12, fleck=.25)
    bm = bmesh.new(); n = 48; prof = [(0, .04), (.66, .04), (.70, .0), (.92, 1.62), (1.0, 1.66), (1.0, 1.74), (.90, 1.74), (.84, 1.66), (.64, .12), (0, .12)]
    R = [[bm.verts.new((r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z)) for i in range(n)] if r else [bm.verts.new((0, 0, z))] for r, z in prof]
    for A, Bb in zip(R, R[1:]):
        for i in range(n):
            f = [x[i % len(x)] for x in (A,)] + ([A[(i + 1) % n]] if len(A) > 1 else []) + ([Bb[(i + 1) % n]] if len(Bb) > 1 else []) + [Bb[i % len(Bb)]]
            if len(set(f)) > 2: bm.faces.new(f)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); objekt('EimerK', _fertig(bm, 'E'), eltern=e, mats=[Z]); ring('Sicke', .80, .025, eltern=e, ort=(0, 0, .85), dreh=(math.pi / 2, 0, 0), mats=[Z])
    rohr('Henkel', [(-.98, 0, 1.6), (-1.02, .35, 1.2), (0, .99, .82), (1.02, .35, 1.2), (.98, 0, 1.6)], .035, eltern=e, mats=[Z]); au = []; mu = None
    if gesicht:
        T = tusche()
        for x in (-.28, .28): a = leer('GA', e, (x, -.80, 1.02)); kugel('GAu', .10, eltern=a, skal=(1, .35, 1.6), mats=[T]); au.append(a)
        mu = leer('GM', e, (0, -.765, .66)); rohr('GMu', [(-.24, .03, .08), (-.12, -.02, -.02), (0, -.035, -.05), (.12, -.02, -.02), (.24, .03, .08)], .032, eltern=mu, mats=[T])
    return e, au, mu


def zettel(zeilen, ort, b=2.2, h=2.8, dreh=(0, 0, 0), font=F_HAND, gr=.30, farbe=None, eltern=None, abstand=1.5):
    e = leer('Zettel', eltern, ort); e.rotation_euler = dreh; kasten('ZettelP', (b, .02, h), 0, eltern=e, mats=[papier()]); o = []
    for i, z in enumerate(zeilen): o.append(schrift(z, gr, font, .004, eltern=e, ort=(0, -.02, h * .5 - gr * 1.3 - i * gr * abstand), dreh=(math.pi / 2, 0, 0), mats=[farbe or tusche()]))
    kugel('Nagel', .05, eltern=e, ort=(0, -.04, h * .47), mats=[messing()]); return e, o


def plakat(ort, dreh_z=0., gr=1.0, handschrift=True):
    """LICHTERFEST mit Leuchtturm, unten von Hand ergänzt."""
    e = leer('Plakat', ort=ort); e.rotation_euler = (0, 0, dreh_z); e.scale = (gr,) * 3
    D = mat('PlakatBlau', (.015, .05, .12), rau=.7); G = mat('PlakatGelb', (1, .62, .10), rau=.6, leucht=.5, leuchtfarbe=(1, .6, .1)); W = mat('PlakatWeiss', (.92, .88, .76), rau=.7, leucht=.12); R = mat('PlakatRot', (.75, .09, .04), rau=.7)
    kasten('PlR', (4.2, .03, 5.8), 0, eltern=e, mats=[W]); kasten('PlG', (3.95, .03, 5.55), 0, eltern=e, ort=(0, -.01, 0), mats=[D])
    for i in range(14):
        a = math.pi * (i + .5) / 14; a1, a2 = a - .07, a + .07; r = 3.1
        flaeche('PlS', [(0, .55), (min(1.95, max(-1.95, math.cos(a1) * r)), min(1.72, .55 + math.sin(a1) * r)), (min(1.95, max(-1.95, math.cos(a2) * r)), min(1.72, .55 + math.sin(a2) * r))], 0, eltern=e, ort=(0, -.03, 0), mats=[G])
    flaeche('PlT', [(-.42, -1.35), (.42, -1.35), (.26, .30), (-.26, .30)], .01, eltern=e, ort=(0, -.05, 0), mats=[W])
    for z in (-1.0, -.45): flaeche('PlSt', [(-.38, z - .14), (.38, z - .14), (.35, z + .14), (-.35, z + .14)], .01, eltern=e, ort=(0, -.065, 0), mats=[R])
    flaeche('PlL', [(-.20, .32), (.20, .32), (.20, .72), (0, .95), (-.20, .72)], .01, eltern=e, ort=(0, -.06, 0), mats=[G]); flaeche('PlW', [(-1.95, -1.55), (1.95, -1.55), (1.95, -1.25), (1.2, -1.42), (.4, -1.24), (-.4, -1.42), (-1.2, -1.24), (-1.95, -1.42)], .01, eltern=e, ort=(0, -.055, 0), mats=[mat('PlakatSee', (.05, .25, .36), rau=.6)])
    schrift('LICHTERFEST', .78, F_PLAKAT, .01, eltern=e, ort=(0, -.05, 2.18), dreh=(math.pi / 2, 0, 0), mats=[W]); schrift('ALLE VOR DIE LAMPE!', .36, F_PLAKAT, .01, eltern=e, ort=(0, -.05, -1.92), dreh=(math.pi / 2, 0, 0), mats=[G]); h = None
    if handschrift: h = schrift('Vor allem die Kerzen.', .30, F_HAND, .006, eltern=e, ort=(.1, -.05, -2.45), dreh=(math.pi / 2, .05, 0), mats=[mat('Rotstift', (.95, .12, .06), rau=.6, leucht=.3)])
    return e, h


def zuckerwatte(eltern=None, ort=(0, 0, 0), gr=1.0, farbe=(1, .36, .55), saat=1):
    e = leer('Zuckerwatte', eltern, ort); e.scale = (gr,) * 3; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1)
    for v in bm.verts:
        n = noise.fractal(v.co * 1.6 + Vector((saat * 7, 0, 0)), 1, 2, 4); v.co *= 1 + .26 * n + .05 * noise.noise(v.co * 9); v.co.z *= .92
    o = objekt('Watte', _fertig(bm, 'Watte'), eltern=e, ort=(0, 0, 1.5), mats=[mat('Watte%.1f' % farbe[1], farbe, rau=1, haut=.5, samt=.8, korn=.6, korngroesse=14)]); o.scale = (.85,) * 3; kasten('Stiel', (.09, .09, 1.5), .02, eltern=e, ort=(0, 0, .2), mats=[mat('HolzHell', (.80, .58, .32), rau=.7)]); return e


def sonnenbrille(kopf, gr=1.0):
    e = leer('Brille', kopf, (0, -.635, .70)); S = mat('BrilleS', (.006, .006, .01), rau=.05, lack=1); 
    for x in (-.22, .22): kasten('BG', (.40, .06, .27), .07, eltern=e, ort=(x, 0, 0), mats=[S])
    kasten('BS', (.20, .04, .05), .01, eltern=e, ort=(0, 0, .08), mats=[S])
    for x in (-1, 1): kasten('BB', (.04, .62, .05), .01, eltern=e, ort=(x * .46, .30, .08), dreh=(0, 0, x * .30), mats=[S])
    return e


def zahnbuerste(eltern, ort=(0, 0, 0), dreh=(0, 0, 0)):
    e = leer('ZB', eltern, ort); e.rotation_euler = dreh; kasten('ZBs', (1.5, .09, .09), .03, eltern=e, mats=[mat('ZBrot', (.85, .12, .08), rau=.3, lack=.5)]); kasten('ZBb', (.34, .16, .14), .02, eltern=e, ort=(-.60, -.08, 0), mats=[mat('ZBweiss', (.9, .95, 1), rau=.7)]); return e


def klemmbrett(eltern, ort=(0, 0, 0), dreh=(0, 0, 0)):
    e = leer('KB', eltern, ort); e.rotation_euler = dreh; kasten('KBb', (1.1, .06, 1.5), .03, eltern=e, mats=[mat('HolzHell', (.80, .58, .32), rau=.7)]); kasten('KBp', (.95, .03, 1.25), 0, eltern=e, ort=(0, -.04, -.06), mats=[papier()]); kasten('KBk', (.40, .08, .14), .02, eltern=e, ort=(0, -.05, .66), mats=[eisen()])
    for i in range(6): kasten('KBz', (.7, .01, .025), 0, eltern=e, ort=(0, -.06, .35 - i * .15), mats=[tusche()])
    return e


def uhr(ort, r=1.6, stunde=7, minute=0, dreh_z=0.):
    e = leer('Uhr', ort=ort); e.rotation_euler = (0, 0, dreh_z); ring('UR', r, .13, n=56, eltern=e, mats=[messing()]); walze('UZ', r, .05, n=56, achse='Y', eltern=e, ort=(0, .06, 0), mats=[mat('Zifferblatt', (.86, .82, .70), rau=.5, leucht=.10)])
    for i in range(12):
        a = i * math.pi / 6; kasten('US', (.07 if i % 3 else .12, .03, .26), 0, eltern=e, ort=(math.sin(a) * r * .82, 0, math.cos(a) * r * .82), dreh=(0, a, 0), mats=[tusche()])
    zeiger = []
    for l, b, a in ((r * .52, .13, (stunde % 12 + minute / 60) * math.pi / 6), (r * .78, .08, minute * math.pi / 30)):
        z = leer('UZe', e, (0, -.05, 0)); z.rotation_euler = (0, a, 0); kasten('UZk', (b, .04, l), .02, eltern=z, ort=(0, 0, l * .42), mats=[tusche()]); zeiger.append(z)
    kugel('UM', .10, eltern=e, ort=(0, -.07, 0), mats=[messing()]); return e, zeiger


def bett(ort, farbe=(.10, .20, .34), dreh_z=0., gr=1.0, kopfteil=True):
    """Kopfende bei -Y? Nein: Kopfende liegt bei +Y. Breite 3.4, Länge 7.2, Liegehöhe 1.55."""
    e = leer('Bett', ort=ort); e.rotation_euler = (0, 0, dreh_z); e.scale = (gr,) * 3; H = mat('BettHolz', (.13, .055, .022), rau=.5, korn=.3, korngroesse=9, fleck=.3); D = mat('Decke%.2f%.2f' % farbe[:2], farbe, rau=.9, samt=.4, korn=.3, korngroesse=8); W = mat('Kissen', (.80, .80, .78), rau=.95, korn=.2, korngroesse=6)
    kasten('BR', (3.4, 7.2, .5), .08, eltern=e, ort=(0, 0, .75), mats=[H]); kasten('BM', (3.2, 7.0, .6), .2, eltern=e, ort=(0, 0, 1.15), mats=[W])
    if kopfteil: kasten('BK', (3.6, .3, 3.2), .12, eltern=e, ort=(0, 3.6, 1.6), mats=[H]); kasten('BF', (3.6, .3, 2.0), .12, eltern=e, ort=(0, -3.6, 1.0), mats=[H])
    k = kasten('BKi', (2.5, 1.5, .62), .28, seg=6, eltern=e, ort=(0, 2.5, 1.66), dreh=(.14, 0, 0), mats=[W]); d = kasten('BD', (3.45, 4.9, .62), .24, seg=5, eltern=e, ort=(0, -1.05, 1.42), mats=[D])
    return e, k, d


def tisch(ort, b=10, t=3, h=2.6, baenke=True, eltern=None):
    e = leer('Tisch', eltern, ort); H = mat('TischHolz', (.15, .065, .028), rau=.38, korn=.3, korngroesse=7, fleck=.3, lack=.2); kasten('TP', (b, t, .28), .06, eltern=e, ort=(0, 0, h), mats=[H])
    for x in (-b * .42, b * .42): kasten('TB', (.5, t * .7, h), .08, eltern=e, ort=(x, 0, h / 2), mats=[H])
    if baenke:
        for y in (-t * .5 - 1.0, t * .5 + 1.0): kasten('BP', (b, 1.0, .22), .05, eltern=e, ort=(0, y, h * .58), mats=[H]); [kasten('BB', (.35, .8, h * .55), .05, eltern=e, ort=(x, y, h * .28), mats=[H]) for x in (-b * .4, b * .4)]
    return e


def handrad(ort, r=1.6, dreh_z=0.):
    """Achse nach -Y, dreht um Y."""
    a = leer('RadA', ort=ort); a.rotation_euler = (0, 0, dreh_z); e = leer('Rad', a); B = messing(); ring('RR', r, .15, n=56, eltern=e, mats=[B]); ring('RR2', r * .32, .10, n=30, eltern=e, mats=[B]); walze('RN', .24, .5, achse='Y', eltern=e, mats=[B])
    for i in range(6):
        w = i * math.pi / 3; kasten('RS', (.14, .14, r), .04, eltern=e, ort=(math.sin(w) * r * .5, 0, math.cos(w) * r * .5), dreh=(0, w, 0), mats=[B]); kugel('RG', .2, eltern=e, ort=(math.sin(w) * r * 1.12, 0, math.cos(w) * r * 1.12), skal=(1, 1, 1), mats=[mat('RadGriff', (.35, .05, .03), rau=.3, lack=.6)])
    return e


def hebel(ort, dreh_z=0., h=3.2):
    a = leer('HebelA', ort=ort); a.rotation_euler = (0, 0, dreh_z); E = eisen(); kasten('HS', (1.8, 1.4, 1.5), .12, eltern=a, ort=(0, 0, .75), mats=[E]); kasten('HSl', (.3, 1.2, .1), .02, eltern=a, ort=(0, 0, 1.53), mats=[tusche()]); e = leer('Hebel', a, (0, 0, 1.3)); walze('HSt', .10, h, n=16, eltern=e, ort=(0, 0, h / 2), mats=[messing()]); kugel('HK', .30, eltern=e, ort=(0, 0, h), mats=[mat('RadGriff', (.35, .05, .03), rau=.3, lack=.6)])
    for x in (-.7, .7): kugel('HN', .08, eltern=a, ort=(x, -.72, .3), mats=[messing()])
    return e


def sessel_netz():
    """Ein roter Kinosessel, blickt nach -Y, als ein Netz zum Kopieren."""
    e = leer('SesselB'); S = mat('Samt', (.36, .012, .016), rau=.85, samt=1.0, korn=.2, korngroesse=20); H = mat('BettHolz', (.13, .055, .022), rau=.5, korn=.3, korngroesse=9, fleck=.3)
    kasten('SL', (2.6, .6, 3.6), .25, eltern=e, ort=(0, 1.15, 3.0), dreh=(-.12, 0, 0), mats=[S]); kasten('SS', (2.4, 2.3, .7), .25, eltern=e, ort=(0, -.1, 1.55), mats=[S])
    for x in (-1.45, 1.45): kasten('SA', (.35, 2.4, .35), .12, eltern=e, ort=(x, 0, 2.55), mats=[H]); kasten('SB', (.35, 1.9, 2.5), .08, eltern=e, ort=(x, .05, 1.25), mats=[eisen()])
    bpy.context.view_layer.update(); return verschmelzen('Sessel', e)


def foto(eltern, figuren, b=3.0, h=2.3):
    """Rahmen vor lebendigen kleinen Figuren: Foto mit Ida und Nilo."""
    G = mat('Goldrahmen', (.80, .44, .11), rau=.32, metall=1, korn=.5, korngroesse=12)
    for z in (-h / 2, h / 2): kasten('FR', (b + .3, .25, .2), .06, eltern=eltern, ort=(0, 0, z), mats=[G])
    for x in (-b / 2, b / 2): kasten('FR', (.2, .25, h + .1), .06, eltern=eltern, ort=(x, 0, 0), mats=[G])


def fass(ort, gr=1.0):
    e = leer('Fass', ort=ort); e.scale = (gr,) * 3; H = mat('BettHolz', (.13, .055, .022), rau=.5, korn=.3, korngroesse=9, fleck=.3); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=28, radius1=1, radius2=1, depth=2.6)
    for i in range(1, 8): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, -1.3 + 2.6 * i / 8), plane_no=(0, 0, 1))
    for v in bm.verts: f = 1 + .22 * (1 - (v.co.z / 1.3) ** 2); v.co.x *= f; v.co.y *= f
    objekt('FassK', _fertig(bm, 'F'), eltern=e, ort=(0, 0, 1.3), mats=[H]); [ring('FassR', r, .05, eltern=e, ort=(0, 0, z), dreh=(math.pi / 2, 0, 0), mats=[eisen()]) for r, z in ((1.07, .35), (1.20, .95), (1.20, 1.65), (1.07, 2.25))]; return e


def besen(ort, dreh=(0, 0, 0)):
    e = leer('Besen', ort=ort); e.rotation_euler = dreh; walze('BSt', .07, 5.2, n=12, eltern=e, ort=(0, 0, 3.2), mats=[mat('HolzHell', (.80, .58, .32), rau=.7)]); bm = bmesh.new(); rnd = random.Random(2)
    for i in range(70): x, y = rnd.uniform(-.55, .55), rnd.uniform(-.14, .14); bmesh.ops.create_cone(bm, cap_ends=False, segments=4, radius1=.035, radius2=.05, depth=1.1, matrix=Matrix.Translation((x * 1.15, y * 1.3, .5)) @ Matrix.Rotation(-x * .25, 4, 'Y'))
    objekt('BBo', _fertig(bm, 'BB'), eltern=e, mats=[mat('Borsten', (.50, .32, .12), rau=.9)]); kasten('BKo', (1.15, .34, .28), .06, eltern=e, ort=(0, 0, 1.05), mats=[mat('RadGriff', (.35, .05, .03), rau=.3, lack=.6)]); return e


def bus(ort, dreh_z=0.):
    e = leer('Bus', ort=ort); e.rotation_euler = (0, 0, dreh_z); K = mat('BusLack', (.75, .42, .05), rau=.25, lack=.8); F = leuchtmat('BusFenster', (1, .78, .45), 2.2); S = mat('Gummi', (.015, .015, .018), rau=.8)
    kasten('BuK', (6.5, 18, 6.2), .9, seg=6, eltern=e, ort=(0, 0, 4.6), mats=[K]); kasten('BuS', (6.6, 18.1, .5), .1, eltern=e, ort=(0, 0, 3.4), mats=[mat('BusStreif', (.85, .82, .74), rau=.3)])
    for i in range(5):
        for x in (-1, 1): kasten('BuF', (.12, 2.5, 2.0), .25, eltern=e, ort=(x * 3.22, -6.2 + i * 3.1, 5.6), mats=[F])
    kasten('BuV', (5.4, .12, 2.4), .3, eltern=e, ort=(0, -8.98, 5.4), mats=[F]); kasten('BuH', (5.0, .12, 2.0), .3, eltern=e, ort=(0, 8.98, 5.6), mats=[F])
    for x in (-1, 1):
        for y in (-5.6, 5.6): walze('BuR', 1.35, .9, rund=.12, achse='X', eltern=e, ort=(x * 2.9, y, 1.35), mats=[S]); walze('BuN', .6, .95, achse='X', eltern=e, ort=(x * 2.92, y, 1.35), mats=[eisen()])
        walze('BuL', .42, .2, achse='Y', eltern=e, ort=(x * 2.2, -9.0, 2.6), mats=[leuchtmat('Scheinwerfer', (1, .9, .7), 22)])
    return e
