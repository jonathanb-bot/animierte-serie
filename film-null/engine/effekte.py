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


# ------------------------------------------------------------ Feuer, Rauch, Strahl, Portal (fließen von selbst mit der Zeit)
from .basis import Knoten, zeitknoten, blatt


def flammenmat(name='Feuer', stufen=((.0, (.9, .03, .002)), (.40, (1, .16, .008)), (.75, (1, .45, .04)), (1, (1, .72, .18))), st=1.35, tempo=1.0):
    m = bpy.data.materials.get(name)
    if m: return m
    q = Knoten(name); u = q.xyz('UV'); t = zeitknoten(q.nt); oi = q.neu('ShaderNodeObjectInfo'); ph = q.M('MULTIPLY', oi.outputs['Random'], 37.)
    x = q.M('MULTIPLY', q.M('SUBTRACT', u[0], .5), 2); v = u[1]; no = q.rausch(q.vek(q.M('MULTIPLY', u[0], 2.2), q.M('SUBTRACT', q.M('MULTIPLY', v, 1.5), q.M('MULTIPLY', t, 1.7 * tempo)), q.M('ADD', ph, q.M('MULTIPLY', t, .35))), 1.9, 5, .5)
    br = q.M('MULTIPLY', q.M('POWER', q.M('SUBTRACT', 1, v), .75), q.M('ADD', .42, q.M('MULTIPLY', q.M('SQRT', q.M('MINIMUM', q.M('MULTIPLY', v, 6), 1)), .5)))
    f = q.M('SUBTRACT', 1, q.M('DIVIDE', q.M('ABSOLUTE', q.M('ADD', x, q.M('MULTIPLY', q.M('SUBTRACT', no, .5), q.M('MULTIPLY', v, 2.2)))), q.M('MAXIMUM', br, .01)))
    f = q.M('SUBTRACT', q.M('ADD', f, q.M('MULTIPLY', q.M('SUBTRACT', no, .5), 1.9)), q.M('MULTIPLY', v, .30)); a = q.M('MULTIPLY', f, 2.6, klemme=True); a = q.M('MULTIPLY', a, q.M('MINIMUM', q.M('MULTIPLY', v, 14), 1), klemme=True)
    return q.leuchten(q.rampe(q.M('MULTIPLY', f, 1.15, klemme=True), stufen), st, a)


SCHWARZFEUER = ((.0, (.30, .02, .55)), (.30, (.05, .0, .10)), (1, (.0, .0, .004)))       # schwarze Flammen mit violettem Saum


def feuer(orte, mat_=None, licht_st=0, farbe=(1, .42, .10)):
    """Flammen an vielen Plätzen: orte = [(x, y, z, Höhe), …]. Gibt flackern(t) für die Lichter zurück."""
    m = mat_ or flammenmat(); L = []
    for i, (x, y, z, h) in enumerate(orte):
        o = blatt('Flamme', h * .72, h, [m], 3, ort=(x, y, z)); o.rotation_euler = (0, 0, i * 1.7)
        if licht_st: l = licht('POINT', (x, y, z + h * .45), licht_st * h, farbe, h * .25); L.append((l, l.data.energy, i * 1.9))

    def flackern(t, x=1.0):
        for l, e, p in L: l.data.energy = e * x * (1 + .18 * math.sin(t * 13 + p) + .12 * math.sin(t * 23.3 + p * 2))
    return flackern


def rauchmat(name='Rauch', farbe=(.05, .035, .035), glut=(.9, .16, .03), deckung=.8, tempo=.22):
    m = bpy.data.materials.get(name)
    if m: return m, m['_s'] if False else None
    q = Knoten(name); u = q.xyz('UV'); t = zeitknoten(q.nt); oi = q.neu('ShaderNodeObjectInfo'); ph = q.M('MULTIPLY', oi.outputs['Random'], 50.); x = q.M('SUBTRACT', u[0], .5); y = q.M('SUBTRACT', u[1], .5)
    no = q.rausch(q.vek(q.M('MULTIPLY', u[0], 1.6), q.M('SUBTRACT', q.M('MULTIPLY', u[1], 1.6), q.M('MULTIPLY', t, tempo)), ph), 2.2, 7, .4); r = q.M('SQRT', q.M('ADD', q.M('MULTIPLY', x, x), q.M('MULTIPLY', y, y)))
    a = q.M('MULTIPLY', q.M('SUBTRACT', q.M('ADD', q.M('SUBTRACT', 1, q.M('MULTIPLY', r, 2.3)), q.M('MULTIPLY', q.M('SUBTRACT', no, .5), 1.7)), .12), 1.4, klemme=True); oc = oi.outputs['Color']; s = q.neu('ShaderNodeSeparateColor'); q.L(oc, s.inputs[0])
    mx = q.rampe(q.M('ADD', q.M('MULTIPLY', q.M('SUBTRACT', .62, u[1]), .9), q.M('MULTIPLY', q.M('SUBTRACT', no, .5), 1.3), klemme=True), [(0, farbe), (.45, tuple(f * 1.9 for f in farbe)), (1, glut)])
    return q.leuchten(mx, 1.0, q.M('MULTIPLY', q.M('MULTIPLY', a, deckung), s.outputs[0])), None


class Rauch:
    """Rauch- oder Staubwolken als weiche Blätter, die immer zur Kamera schauen. orte = [(x, y, z, Größe), …].
    r.pose(kamera_ort, dichte=1) in pose aufrufen (Kameraort grob genügt)."""
    def __init__(s, orte, name='Rauch', **kw):
        m = rauchmat(name, **kw)[0]; s.l = [(blatt('Rauch', g, g, [m], 1, unten=-g / 2, ort=(x, y, z)), g) for x, y, z, g in orte]

    def pose(s, kam, dichte=1., wachsen=1., heben=0.):
        for i, (o, g) in enumerate(s.l):
            d = Vector(kam) - o.location; o.rotation_euler = (-math.atan2(d.z, math.hypot(d.x, d.y)) * .9, 0, math.atan2(d.y, d.x) + math.pi / 2); o.color = (max(0., min(1., dichte)), 1, 1, 1); o.scale = (max(.001, wachsen),) * 3; o.hide_render = dichte <= .01
            o.delta_location = (0, 0, heben * (1 + .3 * math.sin(i * 2.4)))


class Energiestrahl:
    """Gewaltiger Strahl von a nach b. e.pose(t, laenge 0..1, dicke 0..1). kern/saum = Farben."""
    def __init__(s, a, b, r=2.2, kern=(1, .80, .62), saum=(1, .05, .012), st=5, name='Strahl'):
        s.a, s.b = Vector(a), Vector(b); d = s.b - s.a; s.l = d.length; s.wurzel = leer('Estrahl', ort=a); s.wurzel.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); s.r = r; s.h = []
        for i, (f, farbe, sta, de) in enumerate(((.42, kern, st, 1.), (.72, tuple((k + q) / 2 for k, q in zip(kern, saum)), st * .40, .75), (1.0, saum, st * .30, .55))):
            q = Knoten('%s%d' % (name, i)); X = q.xyz(); t = zeitknoten(q.nt); w = q.M('ARCTAN2', X[1], X[0]); no = q.rausch(q.vek(q.M('MULTIPLY', w, 1.1), q.M('SUBTRACT', q.M('MULTIPLY', X[2], 2.0), q.M('MULTIPLY', t, 26.)), i * 7.), 1.5, 4, .8); lw = q.neu('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; innen = q.M('SUBTRACT', 1, lw.outputs['Facing'])
            m = q.leuchten(farbe, q.M('MULTIPLY', q.M('ADD', .35, q.M('MULTIPLY', no, 1.3)), sta)) if not i else q.leuchten(farbe, sta, q.M('MULTIPLY', q.M('MULTIPLY', q.M('POWER', innen, 1.4), q.M('MULTIPLY', q.M('SUBTRACT', no, .22), 2.4, klemme=True)), de, klemme=True))
            o = walze('EsW', 1, 1, n=36, mitte=(0, 0, .5), eltern=s.wurzel, mats=[m]); o.visible_shadow = False; s.h.append((o, f))
        s.li = [licht('POINT', (0, 0, 0), 0, saum, r, eltern=s.wurzel) for _ in range(5)]

    def pose(s, t, laenge=1., dicke=1., licht_st=9000):
        for i, (o, f) in enumerate(s.h): d = max(.0005, s.r * f * dicke * (1 + .07 * math.sin(t * 41 + i * 2))); o.scale = (d, d, max(.001, s.l * laenge)); o.hide_render = laenge <= .002 or dicke <= .01
        for i, l in enumerate(s.li): l.location = (0, 0, s.l * laenge * (i + .5) / 5); l.data.energy = licht_st * min(1, dicke) * (laenge > .002)


def energiekugel(name='Ekugel', kern=(1, .9, .6), saum=(1, .20, .01), st=2.6, r=1., licht_st=0, dunkel=False, eltern=None, ort=(0, 0, 0)):
    """Brodelnde Kugel (Feuerball, kleine Sonne, schwarze Energiekugel). Gibt (Leerobjekt, setze(x)) zurück, x = Größe 0..1."""
    e = leer(name, eltern, ort); q = Knoten(name + 'M'); X = q.xyz('Object'); t = zeitknoten(q.nt); no = q.rausch(q.vek(X[0], X[1], q.M('SUBTRACT', X[2], q.M('MULTIPLY', t, 1.2))), 1.9, 6, 1.6); lw = q.neu('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .4
    if dunkel: m = q.leuchten(q.rampe(q.M('ADD', q.M('MULTIPLY', lw.outputs['Facing'], .75), q.M('MULTIPLY', q.M('SUBTRACT', no, .5), .9), klemme=True), [(0, (.0, .0, .0)), (.45, (.01, .0, .02)), (.75, saum), (1, kern)]), st)
    else: m = q.leuchten(q.rampe(q.M('ADD', q.M('MULTIPLY', q.M('SUBTRACT', no, .5), 2.2), .5, klemme=True), [(0, saum), (.5, tuple((a + b) / 2 for a, b in zip(kern, saum))), (1, kern)]), st)
    k = kugel(name + 'K', r, n=40, eltern=e, mats=[m]); k.visible_shadow = False; q = Knoten(name + 'H'); lw = q.neu('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; h = kugel(name + 'Hof', r * 1.55, n=40, eltern=e, mats=[q.leuchten(saum, st * .35, q.M('MULTIPLY', q.M('POWER', q.M('SUBTRACT', 1, lw.outputs['Facing']), 2.6), .55))]); h.visible_shadow = False
    l = licht('POINT', (0, 0, 0), licht_st, saum if not dunkel else kern, r, eltern=e) if licht_st else None

    def setze(x, hell=1.):
        e.scale = (max(.0005, x),) * 3
        for o in (k, h): o.hide_render = x <= .004
        if l: l.data.energy = licht_st * min(1, x) ** 1.5 * hell
    setze(1); return e, setze


def portalmat(name='PortalM', a=(.01, .06, .35), b=(.10, .55, 1.0), c=(.80, .96, 1.0), st=.95):
    q = Knoten(name); X = q.xyz(); t = zeitknoten(q.nt); r = q.M('SQRT', q.M('ADD', q.M('MULTIPLY', X[0], X[0]), q.M('MULTIPLY', X[2], X[2]))); w = q.M('ARCTAN2', X[2], X[0]); dr = q.M('ADD', w, q.M('SUBTRACT', q.M('MULTIPLY', q.M('LOGARITHM', q.M('ADD', r, .08), 2.718), 1.8), q.M('MULTIPLY', t, .9)))
    no = q.rausch(q.vek(q.M('MULTIPLY', q.M('COSINE', dr), 1.1), q.M('MULTIPLY', q.M('SINE', dr), 1.1), q.M('ADD', q.M('MULTIPLY', r, 1.1), q.M('MULTIPLY', t, .5))), 2.4, 6, .7); x = q.M('ADD', no, q.M('SUBTRACT', q.M('MULTIPLY', q.M('POWER', r, 3.), .45), q.M('MULTIPLY', q.M('SUBTRACT', 1, r, klemme=True), .06)))
    return q.leuchten(q.rampe(x, [(.30, a), (.52, b), (.74, c)]), st)


class Portal:
    """Stehendes Portal (XZ-Ebene, Vorderseite -Y), Mitte im Ursprung, Radius r. p.pose(t, x) mit x = 0..1 offen."""
    def __init__(s, ort, r=5.5, farbe='blau', eltern=None, licht_st=5200, dreh_z=0.):
        F = {'blau': ((.01, .06, .35), (.04, .34, 1.0), (.55, .86, 1.0)), 'rot': ((.16, .0, .0), (1., .10, .04), (1, .75, .5)), 'gold': ((.3, .12, .0), (1, .55, .1), (1, .95, .7))}[farbe]; s.wurzel = leer('Portal', eltern, ort); s.wurzel.rotation_euler = (0, 0, dreh_z); s.r = r; n = 72
        s.o = flaeche('PoS', [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)) for i in range(n)], 0, eltern=s.wurzel, mats=[portalmat('Portal_' + farbe, *F)]); s.o.visible_shadow = False; s.ri = [ring('PoR', 1.0 + .02 * i, .022 - .006 * i, n=90, eltern=s.wurzel, mats=[leuchtmat('PoR_' + farbe, tuple((a + b) / 2 for a, b in zip(F[1], F[2])), 2.4)]) for i in range(2)]
        rnd = random.Random(4); m = leuchtmat('PoF_' + farbe, F[1], 3); s.f = [(kugel('PoF', .07 * rnd.uniform(.5, 1.5), n=8, eltern=s.wurzel, mats=[m]), rnd.random(), rnd.uniform(0, 6.28), rnd.uniform(.5, 1.4)) for _ in range(46)]; s.li = licht('AREA', (0, -.4, 0), licht_st, F[1], r * 1.5, ziel=(0, -9, -1), eltern=s.wurzel); s.l2 = licht('AREA', (0, .4, 0), licht_st * .6, F[1], r * 1.5, ziel=(0, 9, 0), eltern=s.wurzel); s.le = licht_st

    def pose(s, t, x=1.):
        g = max(.0005, s.r * x); s.o.scale = (g, 1, g); s.o.hide_render = x <= .003; s.li.data.energy = s.le * x ** 2; s.l2.data.energy = s.le * .6 * x ** 2
        for i, o in enumerate(s.ri): k = g * (1 + .012 * math.sin(t * 5 + i * 2)); o.scale = (k, k, k); o.rotation_euler = (0, t * (.5 - i), 0); o.hide_render = x <= .003
        for o, p, w, v in s.f: q = (p + t * .35 * v) % 1; rr = g * (1.35 - .5 * q); a = w + t * .8 * v + q * 2; o.location = (math.cos(a) * rr, -.3 - 1.5 * math.sin(q * math.pi) * v, math.sin(a) * rr); o.scale = (math.sin(q * math.pi) * min(1, x * 2) + .001,) * 3
