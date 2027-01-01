"""Muster und Kleinteile für Kulissen: Stein, Fliesen, Holz, Lichtstrahlen, Staub."""
import math, os, random
import bpy, bmesh
from mathutils import Vector, Matrix
from .basis import *
from .basis import _fertig

SERIF = os.path.join(os.path.dirname(__file__), '..', 'texturen', 'Serif-Bold.ttf')


def _knoten(name, bauen, **kw):
    """Hilfe für Materialien mit eigenem Muster. bauen(N, L, P, koordinaten) verändert den Principled P."""
    m = mat(name, **kw)
    if m.get('fertig'): return m
    nt = m.node_tree; P = nt.nodes['P']; tc = nt.nodes.new('ShaderNodeTexCoord')
    bauen(nt.nodes.new, nt.links.new, P, tc); m['fertig'] = 1
    return m


def stein(name='Stein', a=(.022, .060, .098), b=(.034, .085, .130), fuge=(.008, .020, .036), gr=.42):
    def f(N, L, P, tc):
        mp = N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, 0)
        # Wandflächen stehen senkrecht: X+Y waagrecht, Z senkrecht
        s = N('ShaderNodeSeparateXYZ'); ad = N('ShaderNodeMath'); c = N('ShaderNodeCombineXYZ')
        L(tc.outputs['Object'], s.inputs[0]); L(s.outputs[0], ad.inputs[0]); L(s.outputs[1], ad.inputs[1]); L(ad.outputs[0], c.inputs[0]); L(s.outputs[2], c.inputs[1])
        br = N('ShaderNodeTexBrick'); L(c.outputs[0], br.inputs['Vector'])
        br.inputs['Color1'].default_value = (*a, 1); br.inputs['Color2'].default_value = (*b, 1); br.inputs['Mortar'].default_value = (*fuge, 1)
        br.inputs['Scale'].default_value = gr; br.inputs['Mortar Size'].default_value = .012; br.inputs['Mortar Smooth'].default_value = .6; br.inputs['Bias'].default_value = 0
        n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 6; L(tc.outputs['Object'], n.inputs['Vector'])
        mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'OVERLAY'; mx.inputs[0].default_value = .55; L(br.outputs[0], mx.inputs[6]); L(n.outputs[0], mx.inputs[7]); L(mx.outputs[2], P.inputs['Base Color'])
        su = N('ShaderNodeMath'); su.operation = 'MULTIPLY_ADD'; L(br.outputs[1], su.inputs[0]); su.inputs[1].default_value = -1; L(n.outputs[0], su.inputs[2])
        bu = N('ShaderNodeBump'); bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = .06; L(su.outputs[0], bu.inputs['Height']); L(bu.outputs[0], P.inputs['Normal'])
    return _knoten(name, f, rau=.72)


def fliesen(name='Fliesen', a=(.012, .030, .050), b=(.075, .125, .165), gr=1.9):
    def f(N, L, P, tc):
        mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / gr, 1 / gr, 0); mp.inputs['Location'].default_value = (.01, .01, .5); L(tc.outputs['Object'], mp.inputs[0])
        ch = N('ShaderNodeTexChecker'); ch.inputs['Scale'].default_value = 1; ch.inputs[1].default_value = (*a, 1); ch.inputs[2].default_value = (*b, 1); L(mp.outputs[0], ch.inputs[0])
        n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .8; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = 1.6; L(tc.outputs['Object'], n.inputs['Vector'])
        mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'OVERLAY'; mx.inputs[0].default_value = .8; L(ch.outputs[0], mx.inputs[6]); L(n.outputs[0], mx.inputs[7]); L(mx.outputs[2], P.inputs['Base Color'])
        r = N('ShaderNodeMapRange'); r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = .35, .7, .07, .34; L(n.outputs[0], r.inputs[0]); L(r.outputs[0], P.inputs['Roughness'])
    return _knoten(name, f, rau=.15, lack=.3)


def holz(name='Holz', a=(.065, .026, .012), b=(.16, .070, .030), rau=.45, richtung=(14, 1.2, 14)):
    def f(N, L, P, tc):
        mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = richtung; L(tc.outputs['Object'], mp.inputs[0])
        n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.1; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = .6; L(mp.outputs[0], n.inputs['Vector'])
        r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*a, 1); r.color_ramp.elements[1].color = (*b, 1); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .72; L(n.outputs[0], r.inputs[0]); L(r.outputs[0], P.inputs['Base Color'])
        bu = N('ShaderNodeBump'); bu.inputs['Strength'].default_value = .25; bu.inputs['Distance'].default_value = .02; L(n.outputs[0], bu.inputs['Height']); L(bu.outputs[0], P.inputs['Normal'])
    return _knoten(name, f, rau=rau)


def strahl(name, von, nach, b0, b1, farbe=(1, .78, .48), staerke=.5, flaechen=3):
    """Lichtstrahl als gekreuzte, weich auslaufende Flächen. Sieht aus wie Staub im Licht, kostet fast nichts."""
    m = bpy.data.materials.get('Strahl_' + name)
    if not m:
        m = bpy.data.materials.new('Strahl_' + name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
        aus = N('ShaderNodeOutputMaterial'); uv = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ'); L(uv.outputs['UV'], s.inputs[0])

        def M(op, a, b=None, c=None):
            n = N('ShaderNodeMath'); n.operation = op
            for i, v in enumerate((a, b, c)):
                if v is None: continue
                if isinstance(v, (int, float)): n.inputs[i].default_value = v
                else: L(v, n.inputs[i])
            return n.outputs[0]
        quer = M('POWER', M('SINE', M('MULTIPLY', s.outputs[0], math.pi)), 1.6); laengs = M('POWER', M('SUBTRACT', 1, s.outputs[1]), 1.3)
        an = M('MINIMUM', M('MULTIPLY', s.outputs[1], 12), 1)
        no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 3.5; mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (3, .25, 1); L(uv.outputs['UV'], mp.inputs[0]); L(mp.outputs[0], no.inputs['Vector'])
        f = M('MULTIPLY', M('MULTIPLY', M('MULTIPLY', quer, laengs), an), M('MULTIPLY_ADD', no.outputs[0], 1.1, .25))
        e = N('ShaderNodeEmission'); e.inputs[0].default_value = (*farbe, 1); L(M('MULTIPLY', f, staerke), e.inputs[1]); t = N('ShaderNodeBsdfTransparent'); ad = N('ShaderNodeAddShader')
        L(e.outputs[0], ad.inputs[0]); L(t.outputs[0], ad.inputs[1]); L(ad.outputs[0], aus.inputs[0])
    von, nach = Vector(von), Vector(nach); d = (nach - von).normalized(); q = d.to_track_quat('Z', 'Y')
    for i in range(flaechen):
        s = q @ Vector((math.cos(math.pi * i / flaechen), math.sin(math.pi * i / flaechen), 0))
        bm = bmesh.new(); uvl = bm.loops.layers.uv.new('UVMap')
        v = [bm.verts.new(p) for p in (von - s * b0, von + s * b0, nach + s * b1, nach - s * b1)]; fc = bm.faces.new(v)
        for lo, c in zip(fc.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): lo[uvl].uv = c
        o = objekt('Strahl', _fertig(bm, 'Strahl', False), mats=[m])
        o.visible_shadow = o.visible_diffuse = o.visible_glossy = False


def staub(mitte, groesse, n, r=.012, farbe=(1, .82, .55), st=1.6, saat=1, name='Staub'):
    """Schwebende Teilchen als ein Netz. Rückgabe ist beweglich (langsam treiben lassen)."""
    rnd = random.Random(saat); bm = bmesh.new()
    for _ in range(n):
        p = [m + rnd.uniform(-g / 2, g / 2) for m, g in zip(mitte, groesse)]
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r * rnd.choice((.5, .7, 1, 1.5)), matrix=Matrix.Translation(p))
    o = objekt(name, _fertig(bm, name), mats=[leuchtmat('Staub_%.1f_%.1f' % (farbe[2], st), farbe, st)]); o['beweglich'] = 1; o.visible_shadow = False
    return o


