"""Kulissen von Kap Lumen: petrolblauer Stein, Messing, Bullaugen, Schiffslaternen."""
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


def staub(mitte, groesse, n, r=.022, farbe=(1, .85, .6), st=3, saat=1, name='Staub'):
    """Schwebende Teilchen als ein Netz. Rückgabe ist beweglich (langsam treiben lassen)."""
    rnd = random.Random(saat); bm = bmesh.new()
    for _ in range(n):
        p = [m + rnd.uniform(-g / 2, g / 2) for m, g in zip(mitte, groesse)]
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r * rnd.choice((.5, .7, 1, 1.5)), matrix=Matrix.Translation(p))
    o = objekt(name, _fertig(bm, name), mats=[leuchtmat('Staub_%.1f_%.1f' % (farbe[2], st), farbe, st)]); o['beweglich'] = 1; o.visible_shadow = False
    return o


def schiffslaterne(ort, skal=1.0, licht_an=True, st=260):
    B = mat('Messing', (.85, .48, .14), rau=.25, metall=1); G = leuchtmat('LampenGlut', (1, .60, .22), 9)
    e = leer('Schiffslaterne', ort=ort); e.scale = (skal,) * 3
    rohr('Kette', [(0, 0, 0), (0, 0, 1.6)], .03, eltern=e, mats=[B]); walze('D', .42, .30, r2=.10, n=10, eltern=e, ort=(0, 0, -.05), mats=[B]); walze('D2', .46, .07, n=20, eltern=e, ort=(0, 0, -.22), mats=[B])
    walze('Glas', .31, .72, n=20, eltern=e, ort=(0, 0, -.60), mats=[G]); walze('U', .44, .14, n=20, eltern=e, ort=(0, 0, -1.02), mats=[B])
    for i in range(6): walze('S', .025, .78, n=6, eltern=e, ort=(.37 * math.cos(i * math.pi / 3), .37 * math.sin(i * math.pi / 3), -.60), mats=[B])
    for z in (-.42, -.78): ring('R', .385, .022, n=24, eltern=e, ort=(0, 0, z), dreh=(math.pi / 2, 0, 0), mats=[B])
    if licht_an: licht('POINT', (0, 0, -1.5), st, (1, .60, .26), .4, eltern=e)
    return e


def bullauge(ort, r, dreh_z, hell=6, farbe=(.55, .78, 1)):
    B = mat('Messing', (.85, .48, .14), rau=.25, metall=1); e = leer('Bullauge', ort=ort); e.rotation_euler = (0, 0, dreh_z)
    ring('Rahmen', r, .17, n=48, eltern=e, mats=[B]); ring('Rahmen2', r * .86, .06, n=48, eltern=e, ort=(0, -.03, 0), mats=[B])
    walze('Himmel', r, .04, n=48, achse='Y', eltern=e, ort=(0, .12, 0), mats=[leuchtmat('Fensterlicht%.1f' % hell, farbe, hell)])
    for w in (0, math.pi / 2): kasten('Steg', (r * 2, .10, .10), .02, eltern=e, ort=(0, .02, 0), dreh=(0, w, 0), mats=[B])
    for i in range(12): kugel('Niete', .07, eltern=e, ort=(r * math.cos(i * math.pi / 6), -.15, r * math.sin(i * math.pi / 6)), n=10, mats=[B])
    return e


def rahmen(ort, b, h, dreh_z, tier='hirsch'):
    G = mat('Goldrahmen', (.80, .44, .11), rau=.32, metall=1, korn=.5, korngroesse=12); PA = mat('Papier', (.78, .70, .54), rau=.85, korn=.15, korngroesse=50); S = mat('Tusche', (.008, .009, .016), rau=.6)
    e = leer('Rahmen', ort=ort); e.rotation_euler = (0, 0, dreh_z)
    for z in (-h / 2, h / 2): kasten('RL', (b + .30, .20, .24), .07, eltern=e, ort=(0, 0, z), mats=[G])
    for x in (-b / 2, b / 2): kasten('RS', (.24, .20, h + .1), .07, eltern=e, ort=(x, 0, 0), mats=[G])
    kasten('Blatt', (b, .05, h), 0, eltern=e, ort=(0, .06, 0), mats=[PA])
    for p in SCHNITT[tier]:
        g = min(b, h) * .42; flaeche('Schnitt', [(x * g, z * g) for x, z in p], .02, eltern=e, ort=(0, .02, -.05), mats=[S])
    return e


SCHNITT = {
    'hirsch': [[(-.55, .10), (.25, .14), (.40, .42), (.62, .40), (.74, .28), (.52, .20), (.46, -.02), (.34, -.18), (.34, -.85), (.24, -.85), (.20, -.26), (-.34, -.28), (-.40, -.85), (-.50, -.85), (-.55, -.30)],
               [(.42, .42), (.36, .70), (.18, .78), (.20, .72), (.32, .64), (.30, .90), (.36, .90), (.42, .66), (.50, .88), (.55, .86), (.50, .60), (.66, .76), (.70, .70), (.52, .42)]],
    'wal': [[(-.85, .25), (-.70, .02), (-.35, .22), (.15, .34), (.62, .22), (.82, -.05), (.70, -.30), (.30, -.42), (-.20, -.30), (-.60, -.08), (-.90, -.12), (-.78, .05)]],
    'drache': [[(-.9, -.35), (-.35, -.20), (.10, -.05), (.34, .30), (.62, .42), (.90, .30), (.66, .20), (.50, .02), (.36, -.36), (.50, -.72), (.34, -.72), (.14, -.42), (-.16, -.46), (-.30, -.74), (-.44, -.74), (-.36, -.42)],
               [(-.05, -.08), (-.55, .85), (-.35, .62), (-.12, .74), (.02, .50), (.22, .56), (.20, .10)]],
    'fuchs': [[(-.95, .05), (-.60, .26), (-.35, .06), (.20, .10), (.36, .44), (.44, .26), (.56, .44), (.62, .20), (.90, .04), (.56, -.06), (.36, -.24), (.36, -.72), (.26, -.72), (.16, -.28), (-.30, -.30), (-.34, -.72), (-.46, -.72), (-.46, -.22), (-.70, -.10)]],
}


def spinde(x, y0, anzahl, nr0=117, dreh_z=-math.pi / 2):
    K = mat('Spind', (.018, .036, .060), rau=.38, metall=.35, korn=.08); D = mat('SpindDunkel', (.006, .012, .022), rau=.6); B = mat('Messing', (.85, .48, .14), rau=.25, metall=1)
    T = mat('Tusche', (.008, .009, .016), rau=.6)
    e0 = leer('Spinde', ort=(x, y0, 0)); e0.rotation_euler = (0, 0, dreh_z)
    for i in range(anzahl):
        e = leer('Spind', e0, (i * 1.55, 0, 0)); kasten('Korpus', (1.52, 1.1, 5.2), .03, eltern=e, ort=(0, .5, 2.75), mats=[K]); kasten('Tuer', (1.34, .10, 4.85), .05, eltern=e, ort=(0, -.07, 2.78), mats=[K])
        for j in range(5): kasten('Lamelle', (.86, .05, .09), .02, eltern=e, ort=(0, -.13, 4.15 + j * .19), dreh=(.5, 0, 0), mats=[D])
        kasten('Griff', (.07, .12, .70), .03, eltern=e, ort=(.52, -.18, 2.7), mats=[B]); kasten('Schild', (.46, .03, .24), .02, eltern=e, ort=(0, -.13, 3.55), mats=[B])
        schrift(str(nr0 + i), .19, SERIF if os.path.exists(SERIF) else None, eltern=e, ort=(0, -.155, 3.55), dreh=(math.pi / 2, 0, 0), mats=[T])
    kasten('Sockel', (anzahl * 1.55 + .1, 1.3, .22), .04, eltern=e0, ort=((anzahl - 1) * .775, .45, .10), mats=[D]); kasten('Kranz', (anzahl * 1.55 + .2, 1.35, .22), .05, eltern=e0, ort=((anzahl - 1) * .775, .42, 5.46), mats=[holz()])


def teppich(y0, y1, b=3.0):
    def f(N, L, P, tc):
        s = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], s.inputs[0])

        def M(op, a, b=None):
            n = N('ShaderNodeMath'); n.operation = op
            for i, v in enumerate((a, b)):
                if v is None: continue
                if isinstance(v, (int, float)): n.inputs[i].default_value = v
                else: L(v, n.inputs[i])
            return n.outputs[0]
        ax = M('ABSOLUTE', s.outputs[0]); py = M('PINGPONG', s.outputs[1], 1.5)
        rand = M('MULTIPLY', M('GREATER_THAN', ax, 1.18), M('LESS_THAN', ax, 1.26)); rand2 = M('MULTIPLY', M('GREATER_THAN', ax, .86), M('LESS_THAN', ax, .90))
        rau_ = M('ADD', ax, M('MULTIPLY', py, .55)); raute = M('MULTIPLY', M('GREATER_THAN', rau_, .74), M('LESS_THAN', rau_, .80)); raute2 = M('MULTIPLY', M('LESS_THAN', rau_, .36), M('GREATER_THAN', rau_, .30))
        g = M('MAXIMUM', M('MAXIMUM', rand, rand2), M('MAXIMUM', raute, raute2))
        mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (.10, .016, .018, 1); mx.inputs[7].default_value = (.62, .36, .10, 1); L(g, mx.inputs[0]); L(mx.outputs[2], P.inputs['Base Color'])
    m = _knoten('Teppich', f, rau=.95, samt=.3)
    kasten('Teppich', (b, y1 - y0, .05), .02, ort=(0, (y0 + y1) / 2, .02), mats=[m])


def flur(laenge=72, breite=13.0, hoehe=11.0, licht_staerke=1.0):
    """Der große Schulflur. Läuft entlang Y, Fenster links (-X), Spinde rechts (+X)."""
    W = stein(); H = holz(); HD = holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014)); B = mat('Messing', (.85, .48, .14), rau=.25, metall=1)
    y0, y1 = -14, laenge - 14; m = (y0 + y1) / 2; hb = breite / 2
    kasten('Boden', (breite + 1, laenge, .4), 0, ort=(0, m, -.2), mats=[fliesen()]); teppich(y0, y1)
    for s in (-1, 1):
        kasten('Wand', (.6, laenge, hoehe), 0, ort=(s * (hb + .3), m, hoehe / 2), mats=[W])
        kasten('Taefel', (.16, laenge, 1.5), .03, ort=(s * (hb - .06), m, .75), mats=[HD]); kasten('Leiste', (.26, laenge, .16), .05, ort=(s * (hb - .10), m, 1.55), mats=[H])
        rohr('Tau', [(s * (hb - .12), y0 + i * 2.0, 8.05 - .28 * abs(math.sin(i * math.pi / 3))) for i in range(int(laenge / 2) + 1)], .085, mats=[mat('Tau', (.55, .40, .22), rau=.9, korn=.8, korngroesse=18)])
    # Decke wie ein umgedrehter Schiffsrumpf
    def bogen(a): return (-math.cos(a) * hb * 1.02, hoehe - .6 + math.sin(a) * 3.1)
    n = 11
    for i in range(n):
        a = math.pi * (i + .5) / n; x, z = bogen(a); kasten('Planke', (math.pi * hb / n * .92, laenge, .14), .03, ort=(x, m, z), dreh=(0, -(a - math.pi / 2) * .78, 0), mats=[HD])
    for k in range(int(laenge / 6) + 1):
        y = y0 + 1 + k * 6
        rohr('Spant', [(bogen(math.pi * i / 14)[0] * .985, y, bogen(math.pi * i / 14)[1] - .22) for i in range(15)], .24, mats=[H])
        for s in (-1, 1):
            kasten('Pfeiler', (.62, .78, hoehe - .8), .12, ort=(s * (hb - .22), y, (hoehe - .8) / 2), mats=[W]); kasten('Kapitell', (.84, 1.0, .30), .08, ort=(s * (hb - .26), y, hoehe - .75), mats=[B]); kasten('Fuss', (.80, .96, .5), .08, ort=(s * (hb - .24), y, .25), mats=[HD])
        if k % 2 == 0:
            for s in (-1, 1): schiffslaterne((s * 2.9, y, 9.2), 1.15, licht_an=y < 46, st=150 * licht_staerke)
        ym = y + 3
        if ym < y1 - 1:
            bullauge((-hb + .05, ym, 5.4), 1.55, math.pi / 2, hell=2.2)
            if k % 2 == 0 and ym > -8:
                strahl('fenster', (-hb + .3, ym, 5.6), (3.2, ym - 2.0, -.2), 1.35, 2.7, (.62, .80, 1), .085)
            if k % 2 == 1 or ym > 26: rahmen((hb - .14, ym, 6.3), 2.0, 2.5, -math.pi / 2, ('hirsch', 'wal', 'drache', 'fuchs')[k % 4])
    for y in (-3.5, 20.0, 43.0): spinde(hb - .65, y + 9.0, 7, 117 + int(y + 4) % 60, -math.pi / 2)
    # Ende: großes Rundfenster mit dem Leuchtturm
    kasten('Stirn', (breite + 1, .6, hoehe + 6), 0, ort=(0, y1, hoehe / 2), mats=[W]); bullauge((0, y1 - .5, 7.0), 3.3, 0, hell=4, farbe=(1, .80, .50)); strahl('ende', (0, y1 - 1, 7), (0, y1 - 34, 1.5), 3, 6.5, (1, .74, .42), .05)
    # Grundlicht: kühl von den Fenstern, warm vom Ende
    licht('AREA', (-hb + .6, 6, 8), 520 * licht_staerke, (.40, .64, 1), 7, ziel=(2, 8, 1)); licht('AREA', (-hb + .6, 30, 8), 520 * licht_staerke, (.40, .64, 1), 7, ziel=(2, 30, 1)); licht('AREA', (0, y1 - 3, 8), 700 * licht_staerke, (1, .70, .38), 5, ziel=(0, 20, 1))
