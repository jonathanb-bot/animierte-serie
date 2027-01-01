"""Effekte: Funken, Splitter, Druckring, Tempostriche, Nachthimmel-Haut, Blinken."""
import math, random
import bpy, bmesh
from mathutils import Vector, Matrix
from .basis import *
from .basis import _fertig


class Teilchen:
    """Brocken oder Funken, die zu einem Zeitpunkt aus einem Punkt fliegen. Zeitlupe über tempo(t)."""

    def __init__(s, ort, n, zeit, kraft=9, art='funken', farbe=(1, .55, .15), st=18, groesse=.10, richtung=(0, 0, 1), streu=1.0, schwer=9.8, saat=1, mats=None, dauer=1.4):
        rnd = random.Random(saat); s.t0, s.schwer, s.dauer, s.art = zeit, schwer, dauer, art; s.teile = []
        m = mats or [leuchtmat('Funke%.1f%.1f%.1f' % farbe, farbe, st)]
        for i in range(n):
            d = (Vector(richtung) + Vector([rnd.gauss(0, streu) for _ in range(3)])).normalized(); v = d * kraft * rnd.uniform(.35, 1.25)
            g = groesse * rnd.uniform(.4, 1.5)
            if art == 'funken': o = walze('Fu', g * .16, g * 4, r2=0, n=5, mats=[m[0]])
            else:
                bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=g)
                for q in bm.verts: q.co = q.co * rnd.uniform(.55, 1.25); q.co.y *= .6
                o = objekt('Sp', _fertig(bm, 'Sp', False), mats=[rnd.choice(m)])
            o['beweglich'] = 1; s.teile.append((o, Vector(ort), v, Vector([rnd.uniform(-7, 7) for _ in range(3)]), rnd.uniform(.6, 1)))

    def pose(s, t):
        x = t - s.t0
        for o, p, v, w, l in s.teile:
            if x < 0 or x > s.dauer * l * 1.02: o.hide_render = True; o.scale = (0, 0, 0); continue
            o.hide_render = False; br = 1 - math.exp(-2.2 * x); pos = p + v * br / 2.2 * 1.6 - Vector((0, 0, s.schwer * x * x * .5))
            if pos.z < .05: pos.z = .05
            o.location = pos; k = max(0, 1 - x / (s.dauer * l)) ** .5; o.scale = (k, k, k)
            if s.art == 'funken':
                r = v * math.exp(-2.2 * x) * 1.6 - Vector((0, 0, s.schwer * x)); o.rotation_euler = r.to_track_quat('Z', 'Y').to_euler() if r.length > .01 else (0, 0, 0)
            else: o.rotation_euler = w * x


def druckring(ort, zeit, r1=7, dauer=.55, farbe=(.7, .85, 1), st=5, achse=None):
    o = ring('Druck', 1, .035, n=72, mats=[leuchtmat('Druck%.1f' % farbe[0], farbe, st)]); o['beweglich'] = 1; o.visible_shadow = False
    o.rotation_euler = achse or (math.pi / 2, 0, 0); o.location = ort

    def pose(t):
        x = (t - zeit) / dauer; o.hide_render = not 0 <= x <= 1; g = .2 + r1 * (1 - (1 - max(0, min(1, x))) ** 3); o.scale = (g, max(.02, 2.2 * (1 - x)), g)
    return pose


def tempostriche(n, laenge=5, radius=(2.5, 7), farbe=(.75, .88, 1), st=1.6, saat=3, eltern=None):
    """Feine Striche rund um die Blickachse, hängen an der Kamera."""
    rnd = random.Random(saat); L = []; m = leuchtmat('Tempo%.1f' % st, farbe, st, .55)
    for i in range(n):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(*radius); o = kasten('Tempo', (.012, .012, laenge * rnd.uniform(.4, 1)), 0, eltern=eltern, mats=[m]); o['beweglich'] = 1
        o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; L.append((o, a, r, rnd.random()))

    def pose(t, kraft=1.0, tempo=3.5):
        for o, a, r, p in L:
            x = (t * tempo + p) % 1; o.location = (math.cos(a) * r, math.sin(a) * r, -26 + 26 * x); o.hide_render = kraft <= .02 or x > .92; o.scale = (kraft, kraft, max(.01, kraft))
    return pose


def nachthaut(name='Nachthaut', dichte=42, hell=14, grund=(.004, .008, .035), nebel=(.10, .16, .55), rand=1.6):
    """Oberfläche wie ein Fenster ins All: Sterne und Nebel bleiben am Bildschirm stehen, egal wie sich der Körper bewegt."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    aus = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(nacht_shader(nt, dichte, hell, grund, nebel, rand), aus.inputs[0]); return m


def nacht_shader(nt, dichte=42, hell=14, grund=(.004, .008, .035), nebel=(.10, .16, .55), saum=1.6):
    """Baut die Nacht-Knoten in einen Baum und gibt den Shader-Ausgang zurück."""
    N, L = nt.nodes.new, nt.links.new; tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.78, 1, 1); L(tc.outputs['Window'], mp.inputs[0])
    vo = N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = dichte; L(mp.outputs[0], vo.inputs['Vector'])

    def M(op, a, b=None, c=None):
        n = N('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]
    wn = N('ShaderNodeSeparateColor'); L(vo.outputs['Color'], wn.inputs[0])
    gross = M('MULTIPLY_ADD', M('POWER', wn.outputs[0], 5), .13, .035)
    stern = M('POWER', M('MAXIMUM', M('SUBTRACT', 1, M('DIVIDE', vo.outputs['Distance'], gross)), 0), 1.5)
    no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 2.6; no.inputs['Detail'].default_value = 7; no.inputs['Distortion'].default_value = 1.1; L(mp.outputs[0], no.inputs['Vector'])
    ne = M('POWER', no.outputs[0], 3.2)
    lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .25; rand = M('POWER', lw.outputs['Facing'], 3.0)
    e1 = N('ShaderNodeEmission'); e1.inputs[0].default_value = (.85, .93, 1, 1); L(M('MULTIPLY', stern, hell), e1.inputs[1])
    e2 = N('ShaderNodeEmission'); e2.inputs[0].default_value = (*nebel, 1); L(M('MULTIPLY', ne, 2.4), e2.inputs[1])
    e3 = N('ShaderNodeEmission'); e3.inputs[0].default_value = (.35, .58, 1, 1); L(M('MULTIPLY', rand, saum), e3.inputs[1])
    e0 = N('ShaderNodeEmission'); e0.inputs[0].default_value = (*grund, 1); e0.inputs[1].default_value = 1
    a1, a2, a3 = (N('ShaderNodeAddShader') for _ in range(3)); L(e0.outputs[0], a1.inputs[0]); L(e1.outputs[0], a1.inputs[1]); L(a1.outputs[0], a2.inputs[0]); L(e2.outputs[0], a2.inputs[1]); L(a2.outputs[0], a3.inputs[0]); L(e3.outputs[0], a3.inputs[1])
    return a3.outputs[0]


def sternenhimmel(mond=None, farbe_oben=(.010, .022, .085), farbe_unten=(.07, .12, .34), dichte=260, st=1.0):
    """Himmel der Welt: Verlauf, Sterne, Milchstraße."""
    w = bpy.context.scene.world; nt = w.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    aus = N('ShaderNodeOutputWorld'); tc = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'], s.inputs[0])

    def M(op, a, b=None, c=None):
        n = N('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]
    mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*farbe_unten, 1); mx.inputs[7].default_value = (*farbe_oben, 1); L(M('POWER', M('MAXIMUM', s.outputs[2], 0), .55), mx.inputs[0])
    vo = N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = dichte ** .5 * 5; L(tc.outputs['Generated'], vo.inputs['Vector']); c = N('ShaderNodeSeparateColor'); L(vo.outputs['Color'], c.inputs[0])
    stern = M('MULTIPLY', M('POWER', M('MAXIMUM', M('SUBTRACT', 1, M('DIVIDE', vo.outputs['Distance'], M('MULTIPLY_ADD', M('POWER', c.outputs[0], 4), .17, .03))), 0), 1.4), M('GREATER_THAN', s.outputs[2], .0))
    b1 = N('ShaderNodeBackground'); L(mx.outputs[2], b1.inputs[0]); b1.inputs[1].default_value = st
    b2 = N('ShaderNodeBackground'); b2.inputs[0].default_value = (.88, .94, 1, 1); L(M('MULTIPLY', stern, 7), b2.inputs[1]); a = N('ShaderNodeAddShader'); L(b1.outputs[0], a.inputs[0]); L(b2.outputs[0], a.inputs[1]); L(a.outputs[0], aus.inputs[0])


# Idas Zeichen: dreimal kurz, einmal lang
def idas_zeichen(t, t0=0.0, takt=.34):
    x = (t - t0) / takt
    return 1.0 if any(a <= x < b for a, b in ((0, .5), (1, 1.5), (2, 2.5), (3.4, 5.2))) else 0.0
