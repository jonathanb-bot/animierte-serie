"""Schattentiere: fast schwarze Körper mit kaltem Randlicht, weiß glühenden Augen und ausfransendem Rand."""
import math, random
import bpy, bmesh
from mathutils import Vector, Matrix
from .basis import *
from .basis import _fertig


def schattenmat(name='Schatten', rand=(0.16, 0.34, 1.0), staerke=.75):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    N('ShaderNodeOutputMaterial')
    b = N('ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value = (.004, .005, .012, 1); b.inputs['Roughness'].default_value = .6; b.inputs['Specular IOR Level'].default_value = .12
    lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .22
    p = N('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = 3.0
    mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = staerke
    L(lw.outputs['Facing'], p.inputs[0]); L(p.outputs[0], mu.inputs[0])
    b.inputs['Emission Color'].default_value = (*rand, 1); L(mu.outputs[0], b.inputs['Emission Strength'])
    schluss(m, b.outputs[0], dunst=False)
    return m


def fell(bm, mitte, groesse, n, laenge, richtung, rnd, dick=.10):
    """Zacken auf einem Quader, alle in eine Richtung gekämmt."""
    hx, hy, hz = [g / 2 for g in groesse]
    for _ in range(n):
        ach = rnd.choice((0, 0, 1, 2, 2, 2)); sg = rnd.choice((-1, 1)) if ach != 2 else (1 if rnd.random() < .7 else -1)
        p = Vector((rnd.uniform(-hx, hx), rnd.uniform(-hy, hy), rnd.uniform(-hz, hz))) * .94
        no = Vector((0, 0, 0)); no[ach] = sg; p[ach] = sg * (hx, hy, hz)[ach] * .93
        d = (no * .55 + Vector(richtung) + Vector([rnd.uniform(-.2, .2) for _ in range(3)])).normalized()
        l = laenge * rnd.uniform(.6, 1.35); r = dick * rnd.uniform(.7, 1.4)
        q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
        bmesh.ops.create_cone(bm, cap_ends=False, segments=5, radius1=r, radius2=0, depth=l, matrix=Matrix.Translation(Vector(mitte) + p + d * l * .36) @ q)


class Wolf:
    """Brutus. Blickt nach -Y, Schulterhöhe ca. 5, Länge ca. 11."""

    def __init__(s, name='Brutus', saat=4):
        rnd = random.Random(saat); S = schattenmat(); s.S = S
        A = leuchtmat('WolfAuge', (.80, .93, 1), 9); Z = mat('Zahn', (.85, .9, 1), rau=.3, leucht=.35)
        R = mat('Rachen', (.10, .02, .06), rau=.35, leucht=.25, leuchtfarbe=(.25, .06, .30)); ZU = mat('Zunge', (.55, .10, .22), rau=.25, lack=.5)
        s.wurzel = leer(name); s.leib = leer('Leib', s.wurzel, (0, 0, 4.3))

        def teil(nm, eltern, gr, ort, n, l, ri, rund=.35, dick=.13):
            o = kasten(nm, gr, rund, eltern=eltern, ort=ort, mats=[S])
            if n:
                bm = bmesh.new(); fell(bm, (0, 0, 0), gr, n, l, ri, rnd, dick)
                objekt(nm + 'Fell', _fertig(bm, nm), eltern=eltern, ort=ort, mats=[S])
            return o
        hinten = (0, 1, -.1)
        teil('Bauch', s.leib, (2.3, 5.2, 2.3), (0, 2.0, 0), 300, 1.0, hinten)
        teil('Brust', s.leib, (2.9, 2.6, 3.0), (0, -.9, .15), 300, 1.25, (0, .75, -.45), dick=.17)
        teil('Huefte', s.leib, (2.4, 1.9, 2.5), (0, 4.3, -.05), 190, 1.0, hinten)
        s.hals = leer('Hals', s.leib, (0, -1.9, .95)); teil('HalsK', s.hals, (2.3, 2.1, 2.3), (0, -.5, .30), 190, 1.35, (0, .9, .15), dick=.18)
        s.kopf = leer('WKopf', s.hals, (0, -1.35, .75))
        teil('Schaedel', s.kopf, (2.1, 1.7, 1.55), (0, -.45, .12), 130, .62, (0, 1, .15), .3)
        teil('Backe', s.kopf, (2.45, .9, 1.1), (0, -.05, -.18), 60, .8, (0, .8, -.5), .25)
        teil('Schnauze', s.kopf, (1.15, 1.75, .72), (0, -1.95, -.10), 0, 0, hinten, .22)
        kasten('Nase', (.52, .32, .34), .12, eltern=s.kopf, ort=(0, -2.85, .14), mats=[mat('Nase', (.01, .01, .015), rau=.15, lack=.8)])
        s.kiefer = leer('Kiefer', s.kopf, (0, -.85, -.48)); teil('Unterkiefer', s.kiefer, (.98, 1.95, .34), (0, -.98, -.10), 0, 0, hinten, .13)
        kasten('RachenO', (.88, 1.6, .06), .02, eltern=s.kopf, ort=(0, -1.95, -.48), mats=[R]); kasten('RachenU', (.74, 1.7, .06), .02, eltern=s.kiefer, ort=(0, -.95, .09), mats=[R])
        s.zunge = leer('ZungeG', s.kiefer, (0, -.5, .15)); kasten('Zunge', (.50, 1.55, .10), .05, eltern=s.zunge, ort=(0, -.78, 0), mats=[ZU])
        for x in (-1, 1):
            for i in range(6):
                g = .40 if i == 0 else .22
                walze('ZahnO', .085 if i == 0 else .06, g, r2=0, n=8, eltern=s.kopf, ort=(x * (.34 if i == 0 else .47), -2.66 + i * .29, -.46 - g / 2 + .05), dreh=(math.pi, 0, 0), mats=[Z])
                walze('ZahnU', .07 if i == 0 else .05, g * .8, r2=0, n=8, eltern=s.kiefer, ort=(x * (.28 if i == 0 else .38), -1.78 + i * .27, .08 + g * .3), mats=[Z])
            e = flaeche('Auge', [(-.30, .05), (-.08, .17), (.20, .10), (.30, -.04), (.02, -.13)] if x > 0 else [(.30, .05), (.02 + .06, .17), (-.20, .10), (-.30, -.04), (-.02, -.13)][::-1], .04,
                        eltern=s.kopf, ort=(x * .58, -1.34, .34), dreh=(-.12, 0, x * .16), mats=[A]); e['beweglich'] = 1
            s.__dict__.setdefault('augen', []).append(e)
            o = leer('Ohr', s.kopf, (x * .72, .15, .80)); s.__dict__.setdefault('ohren', []).append(o)
            walze('OhrK', .40, 1.25, r2=.02, n=4, eltern=o, ort=(0, 0, .48), mats=[S]).scale = (1, .5, 1)
        s.beine = []
        for nm, x, y in (('VR', -1, -1.25), ('VL', 1, -1.25), ('HR', -1, 4.4), ('HL', 1, 4.4)):
            b = leer('B' + nm, s.leib, (x * .95, y, -.45)); teil('Ober' + nm, b, (1.05, 1.25, 2.1), (0, 0, -.75), 34, .7, (0, .7, -.5), .3)
            k = leer('K' + nm, b, (0, 0, -1.75)); teil('Unter' + nm, k, (.66, .74, 1.75), (0, 0, -.75), 12, .5, (0, .8, -.3), .2)
            f = leer('F' + nm, k, (0, 0, -1.65)); kasten('Pfote', (1.0, 1.35, .48), .2, eltern=f, ort=(0, -.24, -.20), mats=[S])
            for i in range(3): walze('Kralle', .07, .32, r2=0, n=7, eltern=f, ort=(-.3 + i * .3, -.98, -.32), dreh=(math.pi / 2, 0, 0), mats=[Z])
            s.beine.append((b, k, f))
        s.schwanz = []; e = s.leib; o = (0, 5.1, .7)
        for i in range(4):
            e = leer('Schw%d' % i, e, o); s.schwanz.append(e); d = .95 - .12 * i
            teil('SchwT%d' % i, e, (d, 1.2, d), (0, .5, 0), 46, .9, (0, 1, .1), .25); o = (0, .95, 0)
        s.steh()

    def _bein(s, i, o, k=0., f=0.):
        b, kn, fu = s.beine[i]; b.rotation_euler = (o, 0, 0); kn.rotation_euler = (k, 0, 0); fu.rotation_euler = (f, 0, 0)

    def steh(s, t=0, maul=0.05, kopf=(0, 0, 0), wedeln=0., hals=(0, 0, 0)):
        s.leib.location = (0, 0, 4.3 + .05 * math.sin(t * 2.2)); s.leib.rotation_euler = (0, 0, 0)
        for i in range(4): s._bein(i, .08 if i < 2 else -.12, -.10 if i < 2 else .22, .02 if i < 2 else -.10)
        s.hals.rotation_euler = hals; s.kopf.rotation_euler = kopf; s.kiefer.rotation_euler = (maul, 0, 0)
        for i, q in enumerate(s.schwanz): q.rotation_euler = ((-.25, .1, .1, .05)[i], 0, wedeln * math.sin(t * 13 - i * .7) * .5)

    def galopp(s, t, tempo=2.3, maul=.55):
        p = t * tempo * 2 * math.pi
        s.leib.location = (0, 0, 4.35 + .55 * math.sin(p)); s.leib.rotation_euler = (.15 * math.cos(p), 0, 0)
        for i, v in enumerate((0, .55, 2.7, 3.2)):
            a = math.sin(p + v); s._bein(i, a * .95, (max(0, math.cos(p + v)) * (-1.2 if i < 2 else 1.1)), .3 * a)
        s.hals.rotation_euler = (.16 - .14 * math.cos(p), 0, 0); s.kopf.rotation_euler = (-.10 + .10 * math.cos(p), 0, 0)
        s.kiefer.rotation_euler = (maul + .10 * math.sin(p * 2), 0, 0)
        for i, q in enumerate(s.schwanz): q.rotation_euler = (-.05 + .22 * math.sin(p - i * .8), 0, .1 * math.sin(p * .5 - i))

    def sitz(s, x, t=0, maul=0.05, kopf=(0, 0, 0), wedeln=0.):
        """x = 0 steht, x = 1 sitzt."""
        s.steh(t, maul, kopf, wedeln)
        s.leib.rotation_euler = (.62 * x, 0, 0); s.leib.location = (0, .9 * x, 4.3 - .95 * x + .04 * math.sin(t * 2.4))
        for i in (0, 1): s._bein(i, -.62 * x + .08 * (1 - x), -.10 * (1 - x), .0)
        for i in (2, 3): s._bein(i, -1.75 * x, 1.95 * x, -.85 * x)
        s.hals.rotation_euler = (-.38 * x, 0, 0)
        s.schwanz[0].rotation_euler.x -= .5 * x
