"""Roblox-artige Figuren mit Mantel, Paspel, Abzeichen, Strähnenhaar und wechselnder Mimik."""
import math, os, random
import bpy, bmesh
from mathutils import Vector
from . import gesichter as G
from .basis import *
from .basis import _fertig

TEX = os.path.join(os.path.dirname(__file__), '..', 'texturen')

RANG = {  # Mantel, Paspel, Futter
    'kerze': ((0.004, 0.008, 0.026), (0.72, 0.82, 1.0), (1.0, 0.36, 0.03)),
    'laterne': ((0.015, 0.26, 0.20), (0.75, 1.0, 0.92), (0.02, 0.12, 0.12)),
    'fackel': ((0.42, 0.06, 0.025), (1.0, 0.72, 0.5), (0.10, 0.02, 0.02)),
    'leuchtfeuer': ((0.16, 0.06, 0.36), (0.86, 0.72, 1.0), (0.05, 0.02, 0.12)),
    'stern': ((0.80, 0.80, 0.84), (1.0, 0.62, 0.12), (0.55, 0.30, 0.04)),
    'sonntag': ((0.95, 0.55, 0.04), (1.0, 0.93, 0.7), (0.9, 0.85, 0.7)),
}


# ------------------------------------------------------------ Kopf
def gesichtsmaterial(name, haut):
    m = bpy.data.materials.new('Haut_' + name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new
    N('ShaderNodeOutputMaterial')
    b = N('ShaderNodeBsdfPrincipled')
    b.inputs['Roughness'].default_value = 0.42
    b.inputs['Subsurface Weight'].default_value = 0.12
    b.inputs['Subsurface Radius'].default_value = (0.25, 0.09, 0.05)
    tc = N('ShaderNodeTexCoord'); sx = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], sx.inputs[0])

    def rechne(op, a, b_=None):
        n = N('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b_)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]
    u = rechne('ADD', rechne('DIVIDE', sx.outputs[0], 1.30), 0.5)
    v = rechne('ADD', rechne('DIVIDE', sx.outputs[2], 1.30), 0.5)
    vorn = rechne('LESS_THAN', sx.outputs[1], 0.0)
    regler = []
    farbe = None; alpha = []
    grund = N('ShaderNodeRGB'); grund.outputs[0].default_value = (*haut, 1); farbe = grund.outputs[0]
    gl = N('ShaderNodeValue'); gl.name = 'glut'; gl.outputs[0].default_value = 0; regler.append('glut')
    for teil, pfad in zip(('augen', 'mund'), G.tafeln(TEX)):
        sp = N('ShaderNodeValue'); sp.name = teil + '_s'; ze = N('ShaderNodeValue'); ze.name = teil + '_z'
        regler += [teil + '_s', teil + '_z']
        c = N('ShaderNodeCombineXYZ')
        L(rechne('DIVIDE', rechne('ADD', u, sp.outputs[0]), 4.0), c.inputs[0])
        L(rechne('DIVIDE', rechne('ADD', v, ze.outputs[0]), 2.0), c.inputs[1])
        im = N('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.abspath(pfad), check_existing=True)
        L(c.outputs[0], im.inputs[0])
        a = rechne('MULTIPLY', im.outputs['Alpha'], vorn); alpha.append(a)
        mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'
        L(a, mx.inputs[0]); L(farbe, mx.inputs[6]); L(im.outputs['Color'], mx.inputs[7]); farbe = mx.outputs[2]
        if teil == 'augen':
            L(im.outputs['Color'], b.inputs['Emission Color']); L(rechne('MULTIPLY', a, gl.outputs[0]), b.inputs['Emission Strength'])
    L(farbe, b.inputs['Base Color'])
    schluss(m, b.outputs[0]); m['regler'] = regler
    return m


# ------------------------------------------------------------ Haare
def straehne(bm, p0, p1, p2, p3, breite, dick, n=7, spitze=0.04):
    """Eine Strähne entlang einer Bézierlinie, Querschnitt flache Raute, läuft spitz zu."""
    reihen = []; vor = None
    for i in range(n + 1):
        t = i / n; s = 1 - t
        p = p0 * s**3 + 3 * p1 * s * s * t + 3 * p2 * s * t * t + p3 * t**3
        d = (3 * (p1 - p0) * s * s + 6 * (p2 - p1) * s * t + 3 * (p3 - p2) * t * t).normalized()
        nach = Vector((p.x, p.y, max(0.0, p.z) * .6))
        nach = nach.normalized() if nach.length > 1e-4 else Vector((0, 0, 1))
        seite = d.cross(nach)
        seite = seite.normalized() if seite.length > 1e-4 else (vor or Vector((1, 0, 0)))
        vor = seite; oben = seite.cross(d).normalized()
        f = (0.55 + 0.9 * t) if t < .4 else max(spitze, 0.91 * (1 - ((t - .4) / .6) ** 1.7))
        reihen.append([bm.verts.new(p + seite * breite * f * math.cos(a) + oben * dick * f * math.sin(a)) for a in [math.pi * k / 3 for k in range(6)]])
    for A, B in zip(reihen, reihen[1:]):
        for k in range(6): bm.faces.new((A[k], A[(k + 1) % 6], B[(k + 1) % 6], B[k]))
    bm.faces.new(reihen[0][::-1]); bm.faces.new(reihen[-1])


def haare(art, farbe, eltern, saat=1):
    rnd = random.Random(saat); bm = bmesh.new()
    # Grundkappe
    bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=16, radius=0.70)
    for v in list(bm.verts):
        if v.co.z < (-0.05 if v.co.y > 0.12 else 0.16): bm.verts.remove(v)
    for v in bm.verts: v.co.z = v.co.z * 0.80 + 0.17
    V = Vector

    def rund(w, r, z): return V((math.sin(w) * r, -math.cos(w) * r, z))   # w=0 ist vorn
    if art == 'wuschel':
        for k in range(78):
            w = -math.pi + 2 * math.pi * (k + rnd.random()) / 78; hoch = rnd.random(); vorn = math.cos(w)
            start = rund(w, .08 + .30 * hoch, .80 - .10 * hoch) + V((.06, .06, 0))
            ende_z = .33 if vorn > .6 else (.05 if vorn > -.1 else -.34)
            ende_z += rnd.uniform(-.13, .15); aus = .80 + rnd.uniform(0, .20)
            schwung = .42 + rnd.uniform(-.35, .25)          # alles fällt zur selben Seite
            straehne(bm, start, rund(w, .62, .95 + rnd.uniform(-.02, .14)), rund(w + schwung * .6, aus, .58),
                     rund(w + schwung, aus + rnd.uniform(-.04, .14), ende_z), rnd.uniform(.15, .25), .075, spitze=.02)
        for k in range(12):
            w = rnd.uniform(-math.pi, math.pi)
            straehne(bm, rund(w, .10, .80), rund(w, .30, 1.02), rund(w + .5, .58, 1.08), rund(w + .9, .84, .92 + rnd.uniform(-.1, .12)), rnd.uniform(.13, .20), .07, spitze=.02)
    elif art == 'stachel':
        for k in range(24):
            w = k * 2.399; q = math.sqrt((k + .5) / 24)
            s = rund(w, .56 * q, .46 + .26 * (1 - q * q)); h = rnd.uniform(.72, 1.05) * (1 - .38 * q)
            e = s + V((math.sin(w) * .42 * q + .14, -math.cos(w) * .34 * q + .20, h))
            straehne(bm, s, s + V((0, -.02, h * .45)), misch3(s, e, .72) + V((0, -.05, .06)), e, rnd.uniform(.23, .31), .19, spitze=.02)
        for k in range(26):
            w = (1 if k % 2 else -1) * (1.0 + 2.1 * k / 26)
            straehne(bm, rund(w, .5, .62), rund(w, .72, .58), rund(w, .76, .2), rund(w + .1, .71, -.12 + rnd.uniform(-.12, .1)), .18, .06)
        for k in range(6):
            x = -.48 + k * .19
            straehne(bm, V((x * .8, -.34, .66)), V((x, -.74, .84)), V((x * 1.05 + .05, -.84, .60)), V((x * 1.1 + .13, -.74, .36 + .07 * (k % 2))), .17, .08, spitze=.03)
    elif art in ('bob', 'lang', 'zopf'):
        unten = {'bob': -.50, 'lang': -1.25, 'zopf': -.25}[art]
        for k in range(110):
            w = rnd.uniform(-math.pi, math.pi)
            pony = abs(w) < .92
            z = (.24 + rnd.uniform(-.02, .03)) if pony else unten + rnd.uniform(-.06, .05)
            r = .70 if pony else .76
            straehne(bm, rund(w, .07, .79), rund(w, .52, .84), rund(w, r + .03, .40), rund(w + rnd.uniform(-.04, .04), r - (.0 if pony else .03), z), rnd.uniform(.075, .11), .032, n=8, spitze=.25)
        if art == 'zopf':      # geflochten: seitlich heraus, über den Kragen und vor der Schulter herunter
            W = [(.66, .02, .10), (.84, -.02, .04), (1.00, -.08, -.08), (1.08, -.17, -.25), (1.08, -.30, -.42), (1.03, -.46, -.58), (.97, -.61, -.74), (.92, -.70, -.92), (.89, -.74, -1.10)]
            for s in (-1, 1):
                for j, (x, y, z) in enumerate(W): bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=.165 - .007 * j, matrix=Matrix.Translation((s * x, y, z)))
                x, y, z = W[-1]; bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=6, radius=.085, matrix=Matrix.Translation((s * x, y, z - .13))); straehne(bm, V((s * x, y, z - .12)), V((s * x, y, z - .22)), V((s * (x - .01), y, z - .32)), V((s * (x - .02), y, z - .44)), .12, .09)
    elif art == 'dutt':
        for k in range(80):
            w = rnd.uniform(-math.pi, math.pi); z = .26 if abs(w) < 1 else -.22
            straehne(bm, rund(w, .67, z), rund(w, .74, .45), rund(w * .8, .5, .80), V((0, .14, .92)), .10, .030, spitze=.5)
        bmesh.ops.create_uvsphere(bm, u_segments=18, v_segments=12, radius=.30, matrix=Matrix.Translation((0, .14, 1.02)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    m = mat('Haar_%.2f_%.2f_%.2f' % farbe, farbe, rau=.38, lack=.25, fleck=.25, korngroesse=7)
    o = objekt('Haare', _fertig(bm, 'Haare'), eltern=eltern, mats=[m]); o['beweglich'] = 1
    o.shape_key_add(name='Basis'); k = o.shape_key_add(name='wind'); k.value = 0      # neue Formschlüssel stehen sonst auf 1: Haare wären nach hinten geweht
    for i, v in enumerate(o.data.vertices):
        c = v.co; a = max(0.0, math.hypot(c.x, c.y) - .60) + max(0.0, c.z - .62) * 1.1 + max(0.0, .1 - c.z) * .8
        k.data[i].co = c + Vector((.10 * math.sin(c.z * 9 + c.x * 5), 1.15, .34)) * min(.62, a * (1.5 if c.y < 0 else .9))
    sub = o.modifiers.new('s', 'SUBSURF'); sub.levels = 0; sub.render_levels = 1
    if art in ('dutt', 'bob', 'lang', 'zopf'): walze('HKappe', .652, 1.0, rund=.24, n=48, eltern=eltern, ort=(0, .036, .18), mats=[m])   # sonst sind hinten Lücken (Ursprung ist die Kopfmitte)
    return o


def misch3(a, b, x): return a + (b - a) * x


# ------------------------------------------------------------ Mantelteile
def _ecke(w, a, b, e=0.45):
    c, s = math.cos(w), math.sin(w)
    return Vector((math.copysign(abs(c) ** e, c) * a, math.copysign(abs(s) ** e, s) * b, 0))


def stoffbahn(name, form, nu, nv, mats, eltern, drehen=False):
    """Gebogene Stofffläche. Solidify gibt Futter innen und helle Paspel an jeder Kante."""
    bm = bmesh.new()
    g = [[bm.verts.new(form(i / nu, j / nv)) for j in range(nv + 1)] for i in range(nu + 1)]
    for i in range(nu):
        for j in range(nv): bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]))
    if drehen: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return objekt(name, _fertig(bm, name), eltern=eltern, mats=mats)


def verdicken(o, dicke):
    s = o.modifiers.new('dick', 'SOLIDIFY'); s.thickness = dicke; s.offset = -1
    s.material_offset = 1; s.material_offset_rim = 2
    b = o.modifiers.new('weich', 'SUBSURF'); b.levels = 0; b.render_levels = 1


def rock(eltern, mats):
    offen = 0.16

    def form(u, v):
        w = -math.pi / 2 + offen / 2 + u * (2 * math.pi - offen)
        weit = 1 + .30 * v ** 1.3
        p = _ecke(w, 1.07 * weit, .60 * (1 + .62 * v))
        return p + Vector((0, 0, -v * 1.72))
    o = stoffbahn('Rock', form, 44, 10, mats, eltern, drehen=True)
    o.shape_key_add(name='Basis')
    nu, nv = 44, 10
    for name, fn in {
        'welle1': lambda u, v, p: p + Vector((math.cos(u * 14), math.sin(u * 14 + 1), 0)) * .16 * v * v + Vector((0, .10 * v, 0)),
        'welle2': lambda u, v, p: p + Vector((math.sin(u * 14 + .6), math.cos(u * 14), 0)) * .16 * v * v,
        'wind': lambda u, v, p: p + Vector((0, 1.35 * v ** 1.5, .50 * v ** 2)),
        'schweben': lambda u, v, p: Vector((p.x * (1 + .9 * v ** 1.2), p.y * (1 + 1.3 * v ** 1.2), p.z * (1 - .55 * v) + .18 * v * math.sin(u * 19))),
    }.items():
        k = o.shape_key_add(name=name); k.value = 0
        for i in range(nu + 1):
            for j in range(nv + 1):
                idx = i * (nv + 1) + j
                k.data[idx].co = fn(i / nu, j / nv, o.data.vertices[idx].co.copy())
    verdicken(o, .05)
    return o


def kragen(eltern, mats, hoch=.62):
    def form(u, v):
        w = -math.pi / 2 + .36 + u * (2 * math.pi - .72)
        vorn = abs(u - .5) * 2
        h = hoch * (1 - .10 * vorn)
        hinten = (1 - vorn) ** .6; q = min(1, v / .6); q = q * q * (3 - 2 * q)      # hinten weiter, sonst drückt sich der Kopf durch den Stoff
        p = _ecke(w, .66 + .24 * v + .07 * v * vorn, (.47 + .22 * v) * (1 - hinten) + (.53 + .26 * q) * hinten, .7)
        return p + Vector((0, 0, v * h))
    o = stoffbahn('Kragen', form, 30, 4, mats, eltern); verdicken(o, .05)
    return o


SYMBOL = {
    'kerze': [[(-.09, -.24), (.09, -.24), (.09, .03), (-.09, .03)], [(-.0, .06), (.075, .13), (.05, .22), (0, .32), (-.05, .22), (-.075, .13)]],
    'laterne': [[(-.14, -.22), (.14, -.22), (.17, .10), (-.17, .10)], [(-.10, .13), (.10, .13), (.04, .24), (-.04, .24)]],
    'fackel': [[(-.05, -.30), (.05, -.30), (.11, -.02), (-.11, -.02)], [(0, .02), (.13, .08), (.10, .2), (.03, .17), (0, .34), (-.07, .18), (-.13, .08)]],
    'leuchtfeuer': [[(-.10, -.28), (.10, -.28), (.05, .10), (-.05, .10)], [(-.09, .13), (.09, .13), (0, .25)], [(.12, .15), (.30, .09), (.30, .25)], [(-.12, .15), (-.30, .25), (-.30, .09)]],
    'stern': [[(math.sin(i * math.pi / 5) * (.28 if i % 2 == 0 else .12), math.cos(i * math.pi / 5) * (.28 if i % 2 == 0 else .12)) for i in range(10)]],
}


def abzeichen(rang, eltern, seite, mpaspel, mdunkel):
    e = leer('Abzeichen', eltern, (seite * .605, 0, -.34)); e.rotation_euler = (0, 0, seite * math.pi / 2)
    walze('AbzGrund', .31, .03, achse='Y', eltern=e, mats=[mdunkel])
    ring('AbzRing', .31, .026, eltern=e, ort=(0, -.02, 0), mats=[mpaspel])
    for p in SYMBOL[rang]: flaeche('AbzZeichen', [(x * .78, z * .78) for x, z in p], .02, eltern=e, ort=(0, -.045, 0), mats=[mpaspel])
    return e


def hand(eltern, seite, m):
    """Faust und offene Hand. Umschalten über hide_render."""
    f = leer('Faust', eltern, (0, 0, -.36)); o = leer('Offen', eltern, (0, 0, -.30)); t = {'faust': [], 'offen': []}
    t['faust'].append(kasten('Ballen', (.62, .50, .52), .17, eltern=f, ort=(0, .05, 0), mats=[m]))
    for i in range(4):
        t['faust'].append(kasten('Finger', (.165, .30, .50), .075, eltern=f, ort=(-.235 + i * .157, -.24, -.03), mats=[m]))
    t['faust'].append(kasten('Daumen', (.17, .22, .42), .08, eltern=f, ort=(-seite * .34, -.12, .03), dreh=(.3, 0, 0), mats=[m]))
    t['offen'].append(kasten('Flaeche', (.60, .26, .50), .12, eltern=o, ort=(0, 0, -.08), mats=[m]))
    for i in range(4):
        t['offen'].append(kasten('FingerO', (.145, .17, .46 + (.07 if i in (1, 2) else 0)), .07, eltern=o, ort=(-.225 + i * .15, -.02, -.50), dreh=(-.10, (i - 1.5) * -.07, 0), mats=[m]))
    t['offen'].append(kasten('DaumenO', (.16, .18, .38), .075, eltern=o, ort=(-seite * .38, -.03, -.16), dreh=(0, seite * .75, 0), mats=[m]))
    for x in t['offen']: x.hide_render = True
    return t


class Figur:
    """Blickt nach -Y. Höhe ca. 5,6. Alle Gelenke sind Leerobjekte."""

    def __init__(s, name, rang='kerze', haut=(1.0, 0.60, 0.40), haar=('wuschel', (0.26, 0.075, 0.018)), saat=1,
                 laterne=False, mantel=None, hose=(0.006, 0.007, 0.012), einfach=False, glanz_paspel=0.35):
        s.name = name; r = leer(name); s.wurzel = r
        fm, fp, ff = mantel or RANG[rang]
        gold = rang == 'stern'
        M = mat('Mantel_' + rang, fm, rau=.42, korn=.18, korngroesse=45, glanz=.35)
        P = mat('Paspel_' + rang, fp, rau=.25, metall=.9 if gold else .1, leucht=glanz_paspel)
        FU = mat('Futter_' + rang, ff, rau=.5, leucht=.18, leuchtfarbe=ff)
        H = mat('Hose_%.2f' % hose[0], hose, rau=.6, korn=.2)
        W = mat('Weste_' + rang, tuple(f * .6 + .008 for f in fm) if not gold else (.10, .075, .07), rau=.6, korn=.2, korngroesse=60)
        HA = mat('Hand_%.2f_%.2f' % haut[:2], haut, rau=.45, haut=.12)
        D = mat('AbzGrund', (.01, .012, .02), rau=.4)
        KN = mat('Knopf_' + ('gold' if gold else 'silber'), (1, .55, .12) if gold else (.75, .8, .9), rau=.2, metall=1)
        s.paspel = P
        s.huefte = leer('Huefte', r, (0, 0, 2.0)); s.rumpf = leer('Rumpf', s.huefte)
        kasten('Torso', (2.0, 1.06, 2.0), .16, eltern=s.rumpf, ort=(0, 0, 1.0), mats=[M])
        kasten('Weste', (.86, .12, 1.95), .05, eltern=s.rumpf, ort=(0, -.53, .99), mats=[W])
        for x in (-.45, .45): rohr('PaspelV', [(x, -.60, .0), (x, -.605, 1.0), (x * .98, -.57, 1.90)], .024, eltern=s.rumpf, mats=[P])
        for i in range(4):
            for x in (-.68, .68): kugel('Knopf', .062, eltern=s.rumpf, ort=(x, -.545, .48 + i * .40), skal=(1, .6, 1), n=12, mats=[KN])
            kugel('KnopfK', .032, eltern=s.rumpf, ort=(0, -.60, .42 + i * .40), n=8, mats=[KN])
        kasten('Guertel', (2.04, 1.12, .17), .05, eltern=s.rumpf, ort=(0, 0, .07), mats=[H])
        ring('Schnalle', .11, .025, n=4, eltern=s.rumpf, ort=(0, -.60, .07), dreh=(0, math.pi / 4, 0), mats=[KN])
        s.rock = rock(s.rumpf, [M, FU, P]); s.rock.location = (0, 0, .06)
        kragen(s.rumpf, [M, FU, P]).location = (0, 0, 1.86)
        # Kopf
        s.kopf = leer('Kopf', s.rumpf, (0, 0, 2.0)); s.hautmat = gesichtsmaterial(name, haut)
        k = walze('Schaedel', .63, 1.26, rund=.24, n=48, eltern=s.kopf, ort=(0, 0, .66), mats=[s.hautmat])
        s.haarhalter = leer('Haarhalter', s.kopf, (0, 0, .66)); s.haar = haare(haar[0], haar[1], s.haarhalter, saat)
        # Arme
        s.arm, s.unterarm, s.haende = {}, {}, {}
        for n, x in (('R', -1), ('L', 1)):   # von der Figur aus gesehen
            a = leer('Arm' + n, s.rumpf, (x * 1.30, 0, 1.72)); s.arm[n] = a
            kasten('Aermel', (1.14, 1.16, 1.28), .30, seg=5, bauch=.07, eltern=a, ort=(x * .14, 0, -.42), mats=[M])
            if rang in SYMBOL: abzeichen(rang, a, x, P, D).location = (x * .775, 0, -.36)
            u = leer('Unterarm' + n, a, (x * .14, 0, -.92)); s.unterarm[n] = u
            kasten('AermelU', (.96, .98, .92), .22, bauch=.03, eltern=u, ort=(0, 0, -.30), mats=[M])
            kasten('Stulpe', (.90, .92, .14), .06, eltern=u, ort=(0, 0, -.74), mats=[FU])
            rohr('StulpeP', [_ecke(w, .49, .50, .5) + Vector((0, 0, -.77)) for w in [2 * math.pi * i / 20 for i in range(21)]], .026, eltern=u, mats=[P])
            s.haende[n] = hand(leer('Handgelenk', u, (0, 0, -.68)), x, HA)
        # Beine
        s.bein, s.knie = {}, {}
        ST = mat('Stiefel', (.012, .012, .016), rau=.3, lack=.3)
        for n, x in (('R', -1), ('L', 1)):
            b = leer('Bein' + n, s.huefte, (x * .50, 0, 0)); s.bein[n] = b
            kasten('Oberschenkel', (.94, .92, 1.15), .16, eltern=b, ort=(0, 0, -.48), mats=[H])
            k = leer('Knie' + n, b, (0, 0, -.98)); s.knie[n] = k
            kasten('Wade', (.90, .90, .74), .14, eltern=k, ort=(0, 0, -.28), mats=[H])
            kasten('Stiefel', (.96, 1.10, .52), .15, eltern=k, ort=(0, -.07, -.76), mats=[ST])
            kasten('Sohle', (.99, 1.15, .10), .04, eltern=k, ort=(0, -.07, -.98), mats=[H])
        s.licht = None
        if laterne: s.baue_laterne()
        s.pose(); s.mimik()

    def baue_laterne(s):
        B = mat('Messing', (.85, .48, .14), rau=.25, metall=1); G_ = leuchtmat('LaternenGlut', (1, .52, .14), 14)
        l = leer('Laterne', s.rumpf, (.86, -.74, -.02)); s.laterne = l; l.scale = (1.25,) * 3
        rohr('Buegel', [(-.10, 0, -.14), (-.11, 0, .02), (0, 0, .08), (.11, 0, .02), (.10, 0, -.14)], .016, eltern=l, mats=[B])
        walze('Dach', .15, .11, r2=.05, n=8, eltern=l, ort=(0, 0, -.16), mats=[B]); walze('Boden', .15, .07, n=8, eltern=l, ort=(0, 0, -.52), mats=[B])
        for i in range(4):
            a = math.pi / 4 + i * math.pi / 2; walze('Stab', .014, .32, n=6, eltern=l, ort=(.13 * math.cos(a), .13 * math.sin(a), -.35), mats=[B])
        s.flamme = kugel('Flamme', .075, skal=(1, 1, 1.5), eltern=l, ort=(0, 0, -.35), mats=[G_]); s.flamme['beweglich'] = 1
        s.licht = licht('POINT', (0, -.25, -.35), 45, (1, .55, .2), .12, eltern=l, name='Laternenlicht')

    # ---- Bewegung
    def pose(s, kopf=(0, 0, 0), rumpf=(0, 0, 0), armR=(0, .14, .5), armL=(0, -.14, -.5), ellR=.25, ellL=.25,
             beinR=0., beinL=0., knieR=0., knieL=0., huefte=(0, 0, 0), drehung=None, ort=None):
        s.kopf.rotation_euler = kopf; s.rumpf.rotation_euler = rumpf
        s.arm['R'].rotation_euler = armR; s.arm['L'].rotation_euler = armL
        s.unterarm['R'].rotation_euler = (-ellR, 0, 0); s.unterarm['L'].rotation_euler = (-ellL, 0, 0)
        s.bein['R'].rotation_euler = (beinR, 0, 0); s.bein['L'].rotation_euler = (beinL, 0, 0)
        s.knie['R'].rotation_euler = (knieR, 0, 0); s.knie['L'].rotation_euler = (knieL, 0, 0)
        s.huefte.location = (huefte[0], huefte[1], 2.0 + huefte[2])
        if drehung is not None: s.wurzel.rotation_euler = (0, 0, drehung)
        if ort is not None: s.wurzel.location = ort

    def mimik(s, augen='offen', mund='strich', glut=0.0):
        n = s.hautmat.node_tree.nodes
        for teil, liste, w in (('augen', G.AUGEN, augen), ('mund', G.MUND, mund)):
            i = liste.index(w); n[teil + '_s'].outputs[0].default_value = i % 4; n[teil + '_z'].outputs[0].default_value = 1 - i // 4
        n['glut'].outputs[0].default_value = glut

    def hand_offen(s, seite, offen=True):
        for o in s.haende[seite]['offen']: o.hide_render = not offen; o['beweglich'] = 1
        for o in s.haende[seite]['faust']: o.hide_render = offen; o['beweglich'] = 1

    def stoff(s, t, wind=0.0, schweben=0.0, unruhe=.55):
        k = s.rock.data.shape_keys.key_blocks
        k['welle1'].value = unruhe * (.5 + .5 * math.sin(t * 3.1)); k['welle2'].value = unruhe * (.5 + .5 * math.sin(t * 2.6 + 2))
        k['wind'].value = max(0, wind * (1 + .18 * math.sin(t * 9))); k['schweben'].value = schweben * (1 + .08 * math.sin(t * 2))

    def haarwind(s, x): s.haar.data.shape_keys.key_blocks['wind'].value = x

    def sprechen(s, t, von=0.0, bis=99.0, zu='strich', offen='o'):
        """Mund springt im Silbentakt zwischen zu und offen."""
        if not von <= t < bis: return zu
        x = (t - von) * 8.2; n = int(x); return zu if (n * 7919 % 10) < 3 or (n % 2 and (n * 31 % 10) < 7) else offen

    def unsichtbar_fuer_schatten(s, an=True):
        for o in s.wurzel.children_recursive:
            if o.type in ('MESH', 'CURVE', 'FONT'): o.visible_shadow = not an

    def faerben(s, m):
        """Ersetzt alle Materialien (Umriss, Geist, Nachthimmel)."""
        for o in s.wurzel.children_recursive:
            if o.type in ('MESH', 'CURVE', 'FONT'):
                o.data.materials.clear(); o.data.materials.append(m)

    def atmen(s, t, st=1.0):
        s.rumpf.scale = (1 + .004 * st * math.sin(t * 2.4), 1 + .012 * st * math.sin(t * 2.4), 1 + .006 * st * math.sin(t * 2.4))

    def gehen(s, t, tempo=1.7, weite=.62):
        p = t * tempo * 2 * math.pi; a, b = math.sin(p), math.sin(p + math.pi)
        return dict(beinR=a * weite, beinL=b * weite, knieR=max(0, -math.cos(p)) * .8, knieL=max(0, math.cos(p)) * .8,
                    armR=(b * weite * .8, .14, .4), armL=(a * weite * .8, -.14, -.4), ellR=.35, ellL=.35,
                    huefte=(0, 0, abs(math.cos(p)) * .10 - .05), rumpf=(.05, 0, a * .06))

    def blinzeln(s, t):
        return 'zu' if (t * .37 + sum(map(ord, s.name)) % 7 * .13) % 1 < .045 else 'offen'
