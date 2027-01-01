"""Die acht Schauplätze von NULL. 1 Einheit ≈ 0,29 m, eine Figur ist 5,6 hoch. Jede Funktion gibt ein dict mit Orten und Reglern zurück."""
import math, random
import bpy, bmesh
from mathutils import Vector, Matrix, noise
from .basis import *
from .basis import _fertig, Knoten, blatt, zeitknoten
from . import effekte as E, kulisse as K
from .kulisse import _knoten, stein, holz, strahl, staub
from .system import Kristall, TECH, FETT, TITEL
from .wesen import brocken, schwertnetz, thron, lavafels
from .menge import vielfach
from .dinge import auto, sitzbank, rucksack, dose, wanduhr, Kette, gliednetz
pi, S, C = math.pi, math.sin, math.cos


# ------------------------------------------------------------ Himmel
HIMMEL = {   # Verlauf vom Horizont nach oben, Stärke, Wolkenstärke
    'rot': ([(0, (1.25, .22, .045)), (.16, (.72, .050, .022)), (.45, (.26, .012, .016)), (1, (.055, .004, .012))], .9, .85), 'tag': ([(0, (.66, .80, .95)), (.25, (.26, .52, .92)), (1, (.06, .22, .70))], .55, .55),
    'morgen': ([(0, (1.15, .70, .40)), (.18, (.92, .58, .50)), (.5, (.38, .50, .80)), (1, (.10, .20, .55))], .52, .6), 'abend': ([(0, (1.1, .36, .12)), (.2, (.62, .20, .26)), (.5, (.20, .12, .32)), (1, (.05, .05, .18))], .7, .6),
    'weiss': ([(0, (1.0, .90, .74)), (.12, (.70, .84, 1.0)), (.35, (.26, .52, 1.0)), (1, (.05, .17, .72))], .72, .45), 'hoehle': ([(0, (.010, .018, .040)), (1, (.004, .006, .014))], .7, .2), 'schwarz': ([(0, (0, 0, 0)), (1, (0, 0, 0))], .0, .0),
}


def himmel(art='tag', st=1.0):
    """rot (zerstörte Stadt), tag, morgen, abend, nacht (Sterne), weiss (Götterraum), hoehle, schwarz. welt(x) im Werkzeug dimmt ihn."""
    if art == 'nacht': E.sternenhimmel(farbe_oben=(.006, .014, .060), farbe_unten=(.060, .070, .20), st=st); return
    F, hell, wo = HIMMEL[art]; nt = bpy.context.scene.world.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; aus = N('ShaderNodeOutputWorld'); bg = N('ShaderNodeBackground'); tc = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'], s.inputs[0])
    mx = N('ShaderNodeMath'); mx.operation = 'MAXIMUM'; mx.inputs[1].default_value = 0; L(s.outputs[2], mx.inputs[0]); m = N('ShaderNodeMath'); m.operation = 'POWER'; m.inputs[1].default_value = .6; L(mx.outputs[0], m.inputs[0]); ra = N('ShaderNodeValToRGB'); el = ra.color_ramp.elements
    while len(el) < len(F): el.new(.5)
    for e, (p, c) in zip(el, F): e.position = p; e.color = (*c, 1)
    L(m.outputs[0], ra.inputs[0]); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.2, 1.2, 4.6); L(tc.outputs['Generated'], mp.inputs[0]); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 2.3; no.inputs['Detail'].default_value = 8; no.inputs['Distortion'].default_value = .35; L(mp.outputs[0], no.inputs['Vector'])
    k = N('ShaderNodeMapRange'); k.interpolation_type = 'SMOOTHSTEP'; k.inputs[1].default_value = .44; k.inputs[2].default_value = .68; L(no.outputs[0], k.inputs[0]); ws = N('ShaderNodeMath'); ws.operation = 'MULTIPLY'; ws.inputs[1].default_value = wo; L(k.outputs[0], ws.inputs[0]); ov = N('ShaderNodeMix'); ov.data_type = 'RGBA'; L(ws.outputs[0], ov.inputs[0]); L(ra.outputs[0], ov.inputs[6])
    wc = {'rot': (.050, .008, .012), 'abend': (.50, .16, .20), 'morgen': (1.0, .72, .58), 'hoehle': (.01, .02, .04), 'schwarz': (0, 0, 0)}.get(art, (1, 1, 1)); ov.inputs[7].default_value = (*wc, 1); L(ov.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = hell * st; L(bg.outputs[0], aus.inputs[0])


def sockelring(name, r0, r1, h, z, mats, a0=0., a1=2 * pi, n=64, **kw):
    """Ringstufe (Innenradius r0, außen r1, Höhe h ab z). Winkel 0 = +X."""
    bm = bmesh.new(); voll = abs(a1 - a0 - 2 * pi) < 1e-3; K_ = []
    for i in range(n if voll else n + 1): a = a0 + (a1 - a0) * i / n; K_.append([bm.verts.new((C(a) * r, S(a) * r, q)) for r, q in ((r0, z), (r0, z + h), (r1, z + h), (r1, z))])
    for i in range(n):
        A, B = K_[i], K_[(i + 1) % len(K_)]
        for j in range(4): bm.faces.new((A[j], A[(j + 1) % 4], B[(j + 1) % 4], B[j]))
    if not voll: bm.faces.new(K_[0]); bm.faces.new(K_[-1][::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = objekt(name, _fertig(bm, name, False), mats=mats, **kw); b = o.modifiers.new('b', 'BEVEL'); b.width = min(.08, h * .2); b.segments = 2; return o


def boden(name, farbe=(.05, .05, .055), hell=(.10, .10, .11), gr=.18, rau=.8, nass=0., risse=0.):
    """Untergrund mit Flecken; nass = glänzende Stellen, risse = dunkle Sprünge."""
    def f(N, L, P, tc):
        n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = gr; n.inputs['Detail'].default_value = 9; L(tc.outputs['Object'], n.inputs['Vector']); r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .32, .68; r.color_ramp.elements[0].color = (*farbe, 1); r.color_ramp.elements[1].color = (*hell, 1); L(n.outputs[0], r.inputs[0]); aus = r.outputs[0]; h = n.outputs[0]
        if risse:
            v = N('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = gr * .8; mi = N('ShaderNodeMix'); mi.data_type = 'VECTOR'; mi.inputs[0].default_value = .12; L(tc.outputs['Object'], mi.inputs[4]); L(n.outputs['Color'], mi.inputs[5]); L(mi.outputs[1], v.inputs['Vector']); g = N('ShaderNodeMapRange'); g.inputs[1].default_value = 0; g.inputs[2].default_value = .035 * risse; L(v.outputs[0], g.inputs[0]); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(g.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (.004, .004, .005, 1); L(aus, mx.inputs[7]); aus = mx.outputs[2]; h = g.outputs[0]
        L(aus, P.inputs['Base Color']); bu = N('ShaderNodeBump'); bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = .15; L(h, bu.inputs['Height']); L(bu.outputs[0], P.inputs['Normal'])
        if nass: q = N('ShaderNodeMapRange'); q.inputs[1].default_value = .40; q.inputs[2].default_value = .56; q.inputs[3].default_value = max(.05, rau - nass); q.inputs[4].default_value = rau; L(n.outputs[0], q.inputs[0]); L(q.outputs[0], P.inputs['Roughness'])
    return _knoten(name, f, rau=rau)


# ------------------------------------------------------------ 1 Zerstörte Stadt
def fassade(name, beton=(.085, .060, .058), feuer=.035, st=.85, gr=(3.2, 4.0)):
    """Hochhauswand: Fensterraster, einzelne Fenster glühen vom Feuer."""
    def f(N, L, P, tc):
        def M(op, *w):
            n = N('ShaderNodeMath'); n.operation = op
            for i, v in enumerate(w):
                if isinstance(v, (int, float)): n.inputs[i].default_value = v
                else: L(v, n.inputs[i])
            return n.outputs[0]
        s = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], s.inputs[0]); u, v = M('DIVIDE', M('ADD', s.outputs[0], s.outputs[1]), gr[0]), M('DIVIDE', s.outputs[2], gr[1]); fu, fv = M('FRACT', u), M('FRACT', v); fe = M('MULTIPLY', M('MULTIPLY', M('GREATER_THAN', fu, .16), M('LESS_THAN', fu, .84)), M('MULTIPLY', M('GREATER_THAN', fv, .24), M('LESS_THAN', fv, .84)))
        c = N('ShaderNodeCombineXYZ'); L(M('FLOOR', u), c.inputs[0]); L(M('FLOOR', v), c.inputs[1]); oi = N('ShaderNodeObjectInfo'); L(M('MULTIPLY', oi.outputs['Random'], 90.), c.inputs[2]); wn = N('ShaderNodeTexWhiteNoise'); L(c.outputs[0], wn.inputs[0]); w = wn.outputs[0]
        no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .10; no.inputs['Detail'].default_value = 7; L(tc.outputs['Object'], no.inputs['Vector']); ra = N('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position, ra.color_ramp.elements[1].position = .35, .65; ra.color_ramp.elements[0].color = (*[x * .25 for x in beton], 1); ra.color_ramp.elements[1].color = (*beton, 1); L(no.outputs[0], ra.inputs[0])
        mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(fe, mx.inputs[0]); L(ra.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.008, .007, .010, 1); L(mx.outputs[2], P.inputs['Base Color']); L(M('SUBTRACT', .85, M('MULTIPLY', fe, .62)), P.inputs['Roughness'])
        an = M('MULTIPLY', fe, M('GREATER_THAN', w, M('SUBTRACT', 1.0 - feuer * .2, M('MULTIPLY', M('GREATER_THAN', no.outputs[0], .56), feuer * 2.4)))); P.inputs['Emission Color'].default_value = (1, .26, .05, 1); L(M('MULTIPLY', an, M('MULTIPLY', st, M('ADD', .3, w))), P.inputs['Emission Strength'])
    return _knoten(name, f, rau=.85)


def hochhaus(ort, b, t, h, saat=1, bruch=True, mat_=None):
    """Hochhaus mit abgerissener Spitze. Gibt das Leerobjekt zurück (kippen: rotation_euler), .children sind die Teile."""
    rnd = random.Random(saat); e = leer('Hochhaus', ort=ort); M = mat_ or fassade('FassadeRuine'); D = mat('Betonbruch', (.050, .038, .038), rau=.95, korn=.6, korngroesse=1.2, fleck=.3); bm = bmesh.new(); n = 7; h0 = h * (.80 if bruch else 1); U, O = [], []
    R = [(-b / 2 + b * i / n, -t / 2) for i in range(n)] + [(b / 2, -t / 2 + t * i / n) for i in range(n)] + [(b / 2 - b * i / n, t / 2) for i in range(n)] + [(-b / 2, t / 2 - t * i / n) for i in range(n)]
    for i, (x, y) in enumerate(R): z = h0 + (noise.noise(Vector((x * .11 + saat * 7, y * .11, 0))) * h * .34 + rnd.uniform(-.05, .05) * h if bruch else 0); U.append(bm.verts.new((x, y, 0))); O.append(bm.verts.new((x, y, max(h * .3, z))))
    for i in range(len(R)): j = (i + 1) % len(R); bm.faces.new((U[i], U[j], O[j], O[i]))
    o = objekt('HhWand', _fertig(bm, 'HhWand', False), eltern=e, mats=[M, D]); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .9; so.offset = -1; so.material_offset = 1; so.material_offset_rim = 1; zz = min(v.co.z for v in o.data.vertices if v.co.z > .1)
    for i in range(max(2, int((h0 * 1.15 - zz) / 4) + 2)): z = zz - 2 + i * 4.0; w = 1 if i < 1 else rnd.uniform(.45, .95); kasten('HhDecke', (b * .96 * w, t * .96 * (1 if i < 1 else rnd.uniform(.5, .95)), .5), 0, eltern=e, ort=((1 - w) * b * .45 * rnd.choice((-1, 1)), 0, z), dreh=(rnd.uniform(-.04, .04), rnd.uniform(-.05, .05), 0), mats=[D])
    if bruch:
        for i in range(7): x, y = rnd.choice((-1, 1)) * b * .46, rnd.choice((-1, 1)) * t * .46; rohr('HhEisen', [(x, y, zz - 2), (x + rnd.uniform(-1, 1), y, h0 + rnd.uniform(0, .12) * h), (x + rnd.uniform(-4, 4), y + rnd.uniform(-3, 3), h0 + rnd.uniform(.08, .2) * h)], .16, eltern=e, mats=[D])
    return e


def truemmer(bereich, n, gr=(.4, 2.2), saat=1, mats=None, frei=()):
    """Schuttbrocken: bereich = (x0, x1, y0, y1), frei = [(x, y, Radius)] bleibt leer."""
    rnd = random.Random(saat); m = mats or [mat('Betonbruch', (.050, .038, .038), rau=.95, korn=.6, korngroesse=1.2, fleck=.3)]; N = []
    for i in range(6): o = brocken('Tr', (1, rnd.uniform(.5, 1), rnd.uniform(.3, .8)), .12, i, .22, mats=[m[i % len(m)]]); N.append(o.data); bpy.data.objects.remove(o)
    P = [[] for _ in N]
    for _ in range(n):
        x, y = rnd.uniform(*bereich[:2]), rnd.uniform(*bereich[2:]); g = gr[0] + (gr[1] - gr[0]) * rnd.random() ** 3
        if any(math.hypot(x - a, y - b) < r + g for a, b, r in frei): continue
        P[rnd.randrange(6)].append(Matrix.Translation((x, y, g * .2)) @ Matrix.Rotation(rnd.uniform(0, 6.28), 4, 'Z') @ Matrix.Rotation(rnd.uniform(-.5, .5), 4, 'X') @ Matrix.Scale(g, 4))
    return [vielfach('Schutt', [(me, None)], p) for me, p in zip(N, P) if p]


def stadt(feuer=True, rauch=True, haeuser=True, monster_y=0.):
    """Zerstörte Straße entlang Y (x −14…14 frei), Hochhäuser links und rechts. Das Monster steht bei (0, 0, 0) (Größe 4.5, 50 hoch), Kaels umgekipptes Auto bei auto_ort (Blick auf den Rücken des Monsters, das nach −Y schaut).
    dict: auto_ort, sitz (Sitzplatz auf der Autoseite), flackern(t), rauch (r.pose(kamera, dichte)), haeuser (Liste zum Kippen), glut (Funken, .pose(t))"""
    DUNST.update(farbe=(.30, .035, .018), dichte=.0052, start=16.); himmel('rot'); A = boden('Asphalt', (.016, .013, .014), (.055, .042, .042), .11, .85, .5, 1.); kasten('Strasse', (34, 420, .6), 0, ort=(0, 30, -.3), mats=[A]); kasten('Gelaende', (420, 420, .5), 0, ort=(0, 30, -.55), mats=[A]); G = boden('Gehweg', (.045, .035, .035), (.09, .07, .07), .2, .9, 0, .8)
    for x in (-1, 1): kasten('Geh', (9, 420, .5), .1, ort=(x * 21.5, 30, .1), mats=[G])
    for i in range(34): y = -160 + i * 11.5; (kasten('Linie', (.5, 5.0, .03), 0, ort=(0, y, .015), dreh=(0, 0, .0), mats=[mat('Linie', (.45, .38, .34), rau=.9, fleck=.4, korngroesse=1.5)]) if i % 5 != 3 else None)
    rnd = random.Random(11); H = []
    if haeuser:
        for s in (-1, 1):
            y = -165
            while y < 210: b, t, h = rnd.uniform(22, 34), rnd.uniform(24, 36), rnd.choice((62, 78, 96, 118, 140)); H.append(hochhaus((s * (28 + b / 2 + rnd.uniform(0, 4)), y + t / 2, 0), b, t, h, rnd.randrange(999))); H[-1].rotation_euler = (rnd.uniform(-.03, .03), rnd.uniform(-.05, .05), 0); y += t + rnd.uniform(3, 9)
        for i in range(26): a = rnd.uniform(0, 2 * pi); r = rnd.uniform(170, 300); h = rnd.uniform(50, 190); hochhaus((C(a) * r, 30 + S(a) * r, 0), 30, 30, h, 50 + i % 7) if abs(C(a) * r) > 70 else None
    ao = Vector((5.0, 62, 0)); w = auto((ao.x, ao.y, 2.0), (0, pi / 2, .35), (.10, .15, .24)); auto((-11, 30, .0), (0, 0, .7), (.30, .03, .02)); auto((9, -34, 3.2), (0, pi, 1.2), (.22, .22, .24)); auto((-9, 104, 0), (0, 0, -2.2), (.05, .05, .055))
    truemmer((-15, 15, -120, 170), 420, (.3, 2.6), 3, frei=[(ao.x, ao.y, 6), (0, 0, 10)]); truemmer((-27, 27, -120, 170), 150, (1.5, 6), 4, frei=[(ao.x, ao.y, 11), (0, 0, 13), (0, 60, 10)])
    for i, (x, y) in enumerate(((-15, 52), (16, 88), (15, 20), (-16, -22), (17, -60))): e = leer('Ampel', ort=(x, y, 0)); e.rotation_euler = (rnd.uniform(-.5, .5), rnd.uniform(-.4, .4), 0); D = mat('Mast', (.03, .03, .035), rau=.5, metall=.7); walze('Mast', .22, 15, r2=.14, n=10, eltern=e, ort=(0, 0, 7.5), mats=[D]); kasten('MastA', (5, .2, .2), .03, eltern=e, ort=(-math.copysign(2.5, x), 0, 14.6), mats=[D]); kasten('AmpelK', (.9, .8, 2.4), .15, eltern=e, ort=(-math.copysign(4.6, x), 0, 13.6), mats=[D])
    O = [(-18, 44, 0, 9), (19, 74, 0, 11), (-20, 92, 0, 13), (17, 34, 0, 8), (-17, 8, 0, 12), (21, -20, 0, 15), (-22, -48, 0, 16), (20, 120, 0, 13), (-12, 128, 0, 7), (11, -36, 1, 6), (-24, 66, 3, 12), (24, 52, 2, 9), (-30, 20, 38, 18), (31, 0, 52, 20), (30, 86, 44, 18), (-31, 76, 60, 22), (33, -60, 46, 20), (-32, -30, 66, 22)]
    fl = E.feuer(O if feuer else [], licht_st=0); L = [licht('POINT', (x, y, z + 6), 9000, (1, .36, .08), 3) for x, y, z in ((-19, 44, 0), (19, 76, 0), (-18, 6, 0), (20, -22, 0), (-20, 110, 0))] if feuer else []; eg = [l.data.energy for l in L]
    sun = licht('SUN', (0, 0, 80), 2.3, (1, .30, .16), .12, ziel=(-40, 62, 0)); licht('SUN', (0, 0, 80), .8, (.55, .30, 1), .3, ziel=(50, -30, 20)); R = E.Rauch([(-44, -60, 70, 90), (50, 20, 95, 110), (-56, 90, 90, 100), (40, 140, 70, 90), (0, -150, 50, 130), (-30, 40, 22, 30), (34, -40, 30, 44), (26, 110, 16, 30)] if rauch else [], 'StadtRauch', farbe=(.022, .012, .014), glut=(.50, .070, .018), deckung=.75); gl = Glut((0, 45, 14), (52, 150, 34), 420)
    def flackern(t, x=1.): [setattr(l.data, 'energy', e * x * (1 + .2 * S(t * 11 + i * 2) + .12 * S(t * 19.7 + i))) for i, (l, e) in enumerate(zip(L, eg))]
    return dict(auto_ort=ao, auto=w, sitz=Vector((ao.x, ao.y, 4.0)), flackern=flackern, rauch=R, haeuser=H, glut=gl, sonne=sun)


class Glut:
    """Glühende Flocken, die aufsteigen und treiben (ein Netz in drei Lagen). g.pose(t)."""
    def __init__(s, mitte, groesse, n=300, farbe=(1, .22, .02), st=2.2, r=.03, saat=2, steigen=1.6):
        s.g, s.v, s.l = groesse, steigen, []
        for k in range(3): s.l.append([staub(mitte, groesse, n // 3, r * (1 + .5 * k), farbe, st, saat + k, 'Glut') for _ in range(2)]); s.l[-1][1].location.z = -groesse[2]
    def pose(s, t):
        for k, p in enumerate(s.l):
            z = (t * s.v * (1 + .5 * k)) % s.g[2]
            for i, o in enumerate(p): o.location = (.9 * S(t * .5 + k * 2), .7 * C(t * .4 + k), z - i * s.g[2])


# ------------------------------------------------------------ 2 Arena
def arena(publikum=True, zeit='tag', kristall=True, reihen=9, voll=.95, haltungen=('sitzt', 'sitzt', 'sitzt_lacht', 'sitzt_jubelt'), anzahl=10):
    """Runde Erweckungsarena unter freiem Himmel. Mitte (0,0), Bühne Radius 8, Höhe 1.5, der Kristall schwebt bei (0, 1.5, 7.6), davor Platz für die Figur bei buehne = (0, -2.6, 1.5) mit Blick +Y (drehung=pi).
    Eingang im Süden (−Y), Zuschauer ringsum. platz(reihe 0..8, winkel) gibt (Ort, Drehung) für einen Sitzplatz (P['sitzt']), winkel 0 = Norden hinter dem Kristall, pi = Süden."""
    from .menge import Publikum
    DUNST.update(farbe=(.40, .52, .72), dichte=.0018, start=30.); himmel(zeit); M = boden('Marmor', (.34, .30, .25), (.50, .46, .39), .22, .34, .2); MD = boden('MarmorD', (.050, .060, .11), (.085, .10, .17), .25, .30, .15); G = mat('ArenaGold', (1, .60, .17), rau=.25, metall=1); ST = mat('ArenaStufe', (.50, .46, .40), rau=.7, korn=.3, korngroesse=4, fleck=.12); BL = mat('ArenaBlau', (.018, .045, .16), rau=.85, samt=.4)
    walze('ArBoden', 30, .4, n=96, ort=(0, 0, -.2), mats=[M]); [sockelring('ArRing', r, r + d, .03, .0, [m], n=96) for r, d, m in ((11, .35, G), (13, 2.2, MD), (17, .25, G), (24, 1.6, MD), (28, .3, G))]
    for i in range(12): a = i * pi / 6; kasten('ArStrahl', (.5, 9.5, .03), 0, ort=(S(a) * 19.5, C(a) * 19.5, .012), dreh=(0, 0, -a), mats=[G if i % 3 == 0 else MD])
    for i, (r, h) in enumerate(((10.4, .5), (9.2, 1.0), (8.0, 1.5))): walze('ArBuehne', r, h, n=72, ort=(0, 0, h / 2), mats=[M if i != 1 else MD]); ring('ArBk', r, .06, n=90, ort=(0, 0, h), dreh=(pi / 2, 0, 0), mats=[G])
    sockelring('ArKreis', 3.6, 3.9, .03, 1.5, [G], n=72); sockelring('ArKreis2', 6.4, 6.5, .03, 1.5, [G], n=72); a0, a1 = -pi / 2 + .20, 1.5 * pi - .20; P = []; R0, TI, HO = 31., 2.9, 1.55
    sockelring('ArMauer', R0 - .6, R0, 3.2, 0, [M], a0, a1, 96); sockelring('ArBruest', R0 - .8, R0 + .1, .35, 3.0, [G], a0, a1, 96)
    for i in range(reihen):
        r = R0 + i * TI; z = 2.2 + i * HO; sockelring('ArStufe', r, r + TI + .05, z, 0, [ST], a0, a1, 96); sockelring('ArBank', r + 1.55, r + 2.65, .58, z, [BL], a0 + .01, a1 - .01, 96)
        k = int((a1 - a0) * (r + 1.9) / 2.35)
        for j in range(k): a = a0 + .05 + (a1 - a0 - .1) * (j + .5) / k; P.append((C(a) * (r + 1.95), S(a) * (r + 1.95), z, a - pi / 2, i))
    rr = R0 + reihen * TI; zo = 2.2 + reihen * HO; sockelring('ArUmgang', rr, rr + 7, zo, 0, [ST], a0, a1, 96); n = 30
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n; x, y = C(a) * (rr + 4.5), S(a) * (rr + 4.5); walze('ArSaeule', .95, 15, r2=.80, n=18, ort=(x, y, zo + 7.5), mats=[M]); kasten('ArKap', (2.5, 2.5, .8), .15, ort=(x, y, zo + 15.2), dreh=(0, 0, a), mats=[G]); kasten('ArFuss', (2.5, 2.5, .8), .15, ort=(x, y, zo + .4), dreh=(0, 0, a), mats=[M])
        if i % 2 and i < n: b = leer('Banner', ort=(C(a) * (rr + 3.1), S(a) * (rr + 3.1), zo + 14)); b.rotation_euler = (0, 0, a - pi / 2); stoff = flaeche('BaT', [(-1.7, 0), (1.7, 0), (1.7, -8.6), (0, -10), (-1.7, -8.6)], .05, eltern=b, mats=[BL]); ring('BaR', .85, .09, n=32, eltern=b, ort=(0, -.08, -4.2), mats=[G]); flaeche('BaS', [(0, 1.1), (.28, 0), (0, -1.1), (-.28, 0)], .04, eltern=b, ort=(0, -.08, -4.2), mats=[G]); kasten('BaL', (3.8, .2, .2), .05, eltern=b, mats=[G])
    sockelring('ArGebaelk', rr + 3.3, rr + 5.8, 2.2, zo + 15.6, [M], a0 - .03, a1 + .03, 96); sockelring('ArGeb2', rr + 3.1, rr + 6., .4, zo + 17.8, [G], a0 - .03, a1 + .03, 96)
    for s in (-1, 1): kasten('ArTor', (3.4, 34, zo), .2, ort=(s * 8.3, -R0 - 15.5, zo / 2), mats=[M]); walze('ArTurm', 4.2, zo + 24, n=32, ort=(s * 11, -rr - 4, zo / 2 + 12), mats=[M]); walze('ArTurmD', 5.0, 7, r2=.1, n=32, ort=(s * 11, -rr - 4, zo + 27.5), mats=[mat('ArDach', (.03, .07, .20), rau=.5, metall=.3)])
    kasten('ArWeg', (12, 40, .05), 0, ort=(0, -32, .03), mats=[mat('ArTeppich', (.20, .012, .020), rau=.95, samt=.4)]); so = licht('SUN', (0, 0, 60), 2.7, (1, .86, .66), .03, ziel=(-26, 34, 0)); licht('SUN', (0, 0, 60), .9, (.55, .72, 1), .4, ziel=(30, -18, 10))
    pub = Publikum([p[:4] for p in P], haltungen, anzahl, 1, voll) if publikum else None
    def platz(reihe, winkel): a = pi / 2 - winkel; r = R0 + reihe * TI + 1.95; return Vector((C(a) * r, S(a) * r, 2.2 + reihe * HO)), a - pi / 2
    return dict(kristall=Kristall((0, 1.5, 7.6), 2.2) if kristall else None, buehne=Vector((0, -2.6, 1.5)), publikum=pub, platz=platz, sonne=so, lehrer=Vector((5.2, .6, 1.5)), oben=zo)


def lichtsaeule(ort, r=3.2, h=140, farbe=(1, .50, .06), st=3.2):
    """Säule aus Licht, die nach oben schießt. Gibt pose(t, hoehe 0..1, dicke 0..1) zurück."""
    s = E.Energiestrahl(ort, (ort[0], ort[1], ort[2] + h), r, (1, .95, .75), farbe, st, 'Saeule'); ri = [E.druckring((ort[0], ort[1], ort[2] + .2 + i), 0, r * 5, .9, farbe, 6) for i in range(3)]
    def pose(t, hoehe=1., dicke=1., licht_st=16000): s.pose(t, hoehe, dicke, licht_st); [p((t + i * .3) % .9 if hoehe > .02 and dicke > .05 else -1) for i, p in enumerate(ri)]
    return pose


# ------------------------------------------------------------ 3 Schulhof
def laubbaum(ort, gr=1.0, saat=1, farbe=(.10, .30, .05)):
    """Stilisierter Baum aus Laubballen, Krone ab ca. 7 Höhe (gr 1), damit Köpfe frei bleiben."""
    rnd = random.Random(saat); e = leer('Baum', ort=ort); e.scale = (gr,) * 3; R = mat('Rinde', (.085, .045, .028), rau=.95, korn=.8, korngroesse=5); L = mat('Laub_%.2f_%.2f' % farbe[:2], farbe, rau=.75, korn=1., korngroesse=3.2, fleck=.45, samt=.3); rohr('Stamm', [(0, 0, -.5), (.2, .1, 4), (-.2, 0, 7.5), (.1, .1, 11)], .62, eltern=e, mats=[R]); [rohr('Ast', [(0, 0, 6 + i), (C(i * 2.1) * 1.8, S(i * 2.1) * 1.8, 8 + i), (C(i * 2.1) * 3.4, S(i * 2.1) * 3.4, 9.6 + i)], .26, eltern=e, mats=[R]) for i in range(4)]
    for i in range(11): a = i * 2.4; r = 3.3 * math.sqrt(i / 11); g = rnd.uniform(3.2, 4.6) * (1 - .3 * i / 11); o = brocken('Laub', (g, g, g * .8), .45, saat * 11 + i, .30, eltern=e, ort=(C(a) * r, S(a) * r, 12.2 - r * .5 + rnd.uniform(-.5, 1.2)), mats=[L])
    return e


def schulhof(publikum=True, gruppen=14, saat=4):
    """Großer Hof der Akademie am Vormittag. Das Hauptgebäude steht bei y = 46, der gepflasterte Weg läuft entlang Y (x −6…6 frei) auf die MENSA-Tür (0, 45) zu, Brunnen bei (−21, 16), Bänke, Bäume, Schülergruppen an den Seiten.
    dict: mensa (Ort der Tür), gruppen (Publikum, .pose(t)), blueten (schwebende Blätter .pose(t))"""
    from .menge import Publikum
    DUNST.update(farbe=(.40, .56, .82), dichte=.0018, start=34.); himmel('tag'); PF = K.fliesen('HofPflaster', (.30, .27, .24), (.40, .37, .33), 1.6); PF.node_tree.nodes['P'].inputs['Coat Weight'].default_value = 0; GR = boden('Rasen', (.045, .14, .018), (.10, .25, .035), .5, .95); kasten('HofRasen', (260, 260, .4), 0, ort=(0, 10, -.25), mats=[GR]); kasten('HofWeg', (15, 150, .3), .05, ort=(0, -20, -.10), mats=[PF]); walze('HofPlatz', 30, .3, n=80, ort=(0, 16, -.11), mats=[PF]); W = mat('Putz', (.66, .60, .50), rau=.85, korn=.15, korngroesse=6, fleck=.08); ZI = mat('Ziegel', (.30, .075, .045), rau=.8, korn=.3, korngroesse=5, fleck=.25); G = mat('ArenaGold', (1, .60, .17), rau=.25, metall=1); SO = stein('HofSockel', (.20, .18, .16), (.28, .25, .22), (.09, .08, .07), .5); GL = mat('HofGlas', (.10, .22, .36), rau=.06, lack=1, metall=.3); RA = mat('HofRahmen', (.80, .78, .74), rau=.5)
    kasten('Haus', (110, 18, 30), .2, ort=(0, 56, 15), mats=[W]); kasten('HausS', (110.6, 18.6, 3), .1, ort=(0, 56, 1.5), mats=[SO]); kasten('HausG', (112, 20, 1.2), .2, ort=(0, 56, 30.4), mats=[RA]); kasten('HausD', (106, 15, 5), 2.2, ort=(0, 56, 33), mats=[ZI]); kasten('Mittel', (26, 6, 36), .2, ort=(0, 46.5 + 2.6, 18), mats=[W]); flaeche('Giebel', [(-14, 0), (14, 0), (0, 8)], 6.5, ort=(0, 45.9, 36), mats=[ZI]); kasten('GiebelG', (28.5, 7.4, .9), .15, ort=(0, 49, 36), mats=[RA]); ue, stelle = wanduhr((0, 45.75, 29.5), 2.5); stelle(12.95)
    for x in range(-50, 51, 7):
        if abs(x) < 15: continue
        for z in (7.5, 16, 24.5): kasten('FeR', (4.2, .5, 6.0), .1, ort=(x, 46.95, z), mats=[RA]); kasten('FeG', (3.5, .3, 5.3), .03, ort=(x, 46.72, z), mats=[GL]); kasten('FeK', (.14, .2, 5.3), 0, ort=(x, 46.55, z), mats=[RA]); kasten('FeK', (3.5, .2, .14), 0, ort=(x, 46.55, z + .8), mats=[RA])
    for x in (-8, 8): [kasten('FeR', (4.2, .5, 7.0), .1, ort=(x, 46.0, z), mats=[RA]) and kasten('FeG', (3.5, .3, 6.3), .03, ort=(x, 45.78, z), mats=[GL]) for z in (8.5, 19)]
    for x in (-1, 1): kasten('Tuer', (2.7, .3, 8), .06, ort=(x * 1.42, 45.85, 4.3), mats=[mat('HofTuer', (.06, .15, .13), rau=.45, lack=.3)]); kasten('TuerG', (1.7, .1, 3.0), .05, ort=(x * 1.42, 45.66, 5.9), mats=[GL]); walze('HofSaeule', .7, 11, n=20, ort=(x * 5, 43, 5.5), mats=[RA]); kugel('TuerK', .16, ort=(x * .35, 45.6, 4.0), mats=[G])
    kasten('Vordach', (13, 5.4, .9), .15, ort=(0, 43.6, 11.3), mats=[RA]); kasten('Schild', (7.4, .3, 1.9), .1, ort=(0, 40.75, 11.5), mats=[mat('SchildB', (.02, .05, .16), rau=.5)]); schrift('MENSA', 1.5, TITEL, .05, ort=(0, 40.55, 11.45), dreh=(pi / 2, 0, 0), mats=[G]); [kasten('TStufe', (12 + 1.4 * i, 1.2, .32), .04, ort=(0, 41.2 - 1.1 * i, .16 + .0), mats=[SO]) for i in range(1)]
    b = leer('Brunnen', ort=(-21, 16, 0)); [sockelring('BrR', r, r + .8, h, 0, [SO], n=48, eltern=b) for r, h in ((5, 1.5),)]; walze('BrWa', 5, .1, n=48, eltern=b, ort=(0, 0, 1.1), mats=[mat('Wasser', (.05, .22, .32), rau=.04, lack=1, korn=.4, korngroesse=2)]); walze('BrS', .6, 4, r2=.35, n=18, eltern=b, ort=(0, 0, 2), mats=[SO]); walze('BrT', .4, .7, r2=2.2, n=36, eltern=b, ort=(0, 0, 4.1), mats=[SO]); kugel('BrK', .6, eltern=b, ort=(0, 0, 5.1), mats=[G])
    rnd = random.Random(saat)
    for i, (x, y, f) in enumerate(((-15, -2, 1), (15, -4, 0), (-36, 30, 0), (34, 28, 1), (-16, -34, 0), (17, -36, 1), (40, 2, 0), (-42, 0, 1), (-40, -32, 1), (42, -30, 0), (22, 30, 1))): laubbaum((x, y, 0), rnd.uniform(.9, 1.2), i, (.72, .20, .32) if f else (.10, .30, .05))
    for x, y, d in ((11, 8, -pi / 2), (-10.5, -14, pi / 2), (11, -22, -pi / 2), (-15, 27, .6)): sitzbank((x, y, 0), d)
    for x, y in ((-9, 4), (9, -14), (-9, -28), (9, 22)): D = mat('Mast', (.03, .03, .035), rau=.5, metall=.7); walze('Lat', .15, 9, n=10, ort=(x, y, 4.5), mats=[D]); kugel('LatK', .55, ort=(x, y, 9.3), mats=[mat('LatGl', (.9, .88, .8), rau=.2)])
    P = []
    if publikum:
        for i in range(gruppen):
            s = 1 if i % 2 else -1; y = -32 + 64 * i / gruppen; x = s * rnd.uniform(9.5, 15); k = rnd.choice((2, 3, 3))
            if x < 0 and abs(y - 16) < 8 or any(math.hypot(x - a, y - q) < 3.4 for a, q in ((-15, -2), (15, -4), (-16, -34), (17, -36), (11, 8), (-10.5, -14), (11, -22), (-9, 4), (9, -14), (-9, -28), (9, 22), (-15, 27))): x += s * 6.5
            for j in range(k): a = 2 * pi * j / k + i; px, py = x + C(a) * 1.9, y + S(a) * 1.9; P.append((px, py, 0, math.atan2(-px, py - (-8 + 10 * (i % 3))) + rnd.uniform(-.3, .3)))
    pub = Publikum(P, ('tuschelt', 'zeigt', 'lacht', 'steht', 'arme', 'lacht'), 9, saat, 1.) if P else None; licht('SUN', (0, 0, 60), 2.9, (1, .88, .70), .03, ziel=(-30, 40, 0)); licht('SUN', (0, 0, 60), .9, (.5, .7, 1), .4, ziel=(25, -25, 12)); bl = Glut((0, 5, 7), (50, 70, 14), 130, (.95, .42, .52), 1.0, .07, 5, -.7)
    return dict(mensa=Vector((0, 45, 0)), gruppen=pub, blueten=bl, uhr=stelle)


# ------------------------------------------------------------ 4 Kaels Zimmer
def zimmer(zeit='abend'):
    """Kaels Zimmer: 17 breit (x), 15 tief (y −7.5…7.5), 9.5 hoch, offen nach −Y (Kamera). Schreibtisch mit PC an der Rückwand links (Stuhl bei stuhl, Blick +Y zum Bildschirm), Bett rechts an der Wand (bett = Liegefläche, Kopf bei +Y), Fenster hinten rechts, Tür links vorn.
    dict: stuhl, stuhl_ort, bett, unterbett (Mitte unter dem Bett), lose (Dinge, die schweben können), schweben(t, x), uhr(stunde, sek), fenster, lampen(x) dimmt alles Licht, ecke (für den Rucksack)"""
    DUNST.update(farbe=(.05, .06, .12), dichte=.004, start=14.); himmel('abend' if zeit == 'abend' else 'nacht'); WA = mat('ZiWand', (.085, .105, .17), rau=.9, korn=.15, korngroesse=8); HO = holz('ZiDielen', (.13, .065, .032), (.24, .125, .06), rau=.45, richtung=(2.2, .25, 2)); W = mat('ZiWeiss', (.55, .56, .58), rau=.5); D = mat('ZiDunkel', (.014, .015, .020), rau=.45); HB = holz('ZiHolz', (.22, .11, .05), (.36, .19, .09), rau=.5, richtung=(1, 8, 8)); los = []; L = []
    kasten('ZiB', (17, 15, .3), 0, ort=(0, 0, -.15), mats=[HO]); kasten('ZiRL', (17.4, .3, 9.5), 0, ort=(0, 7.65, 4.75), mats=[WA]) if False else None
    for g, o in (((9.9, .3, 9.5), (-3.75, 7.65, 4.75)), ((1.9, .3, 9.5), (7.75, 7.65, 4.75)), ((5.6, .3, 3.4), (4.0, 7.65, 1.7)), ((5.6, .3, 1.6), (4.0, 7.65, 8.7)), ((.3, 15, 9.5), (-8.65, 0, 4.75)), ((.3, 15, 9.5), (8.65, 0, 4.75))): kasten('ZiW', g, 0, ort=o, mats=[WA])
    kasten('ZiDe', (17.4, 15.4, .3), 0, ort=(0, 0, 9.65), mats=[mat('ZiDecke', (.35, .36, .40), rau=.95)]); [kasten('ZiLe', g, .03, ort=o, mats=[W]) for g, o in (((17, .14, .5), (0, 7.45, .25)), ((.14, 15, .5), (-8.45, 0, .25)), ((.14, 15, .5), (8.45, 0, .25)))]
    for g, o in (((5.9, .4, .25), (4.0, 7.5, 3.4)), ((5.9, .4, .25), (4.0, 7.5, 7.9)), ((.25, .4, 4.7), (1.2, 7.5, 5.65)), ((.25, .4, 4.7), (6.8, 7.5, 5.65)), ((.14, .3, 4.5), (4.0, 7.55, 5.65))): kasten('ZiFe', g, .04, ort=o, mats=[W])
    rnd = random.Random(7)
    for i in range(34): h = rnd.uniform(6, 26); kasten('Skyline', (rnd.uniform(4, 8), 4, h), 0, ort=(-50 + 4.2 * i, 78 + rnd.uniform(-14, 14), h / 2 - 11), mats=[stadtlichter()])
    # Schreibtisch und Rechner
    T = (-4.0, 5.9); kasten('Tisch', (6.6, 2.7, .22), .05, ort=(T[0], T[1], 2.75), mats=[HB]); [kasten('TiB', (.25, 2.4, 2.7), .03, ort=(T[0] + x, T[1], 1.35), mats=[D]) for x in (-3.1, 3.1)]
    sm, bild = leuchtregler('ZiSchirm', (.10, .30, 1.), .9)
    for x, a in ((-1.25, .16), (1.45, -.16)): e = leer('Moni', ort=(T[0] + x, T[1] + .55, 2.86)); e.rotation_euler = (0, 0, a); kasten('MoG', (2.55, .14, 1.6), .05, eltern=e, ort=(0, 0, 1.45), mats=[D]); kasten('MoS', (2.38, .02, 1.42), 0, eltern=e, ort=(0, -.08, 1.45), mats=[sm]); kasten('MoF', (.2, .2, .7), .03, eltern=e, ort=(0, .1, .35), mats=[D]); kasten('MoF2', (.9, .6, .06), .02, eltern=e, ort=(0, .05, .03), mats=[D])
    kasten('Tast', (1.9, .62, .09), .03, ort=(T[0] - .2, T[1] - .75, 2.92), mats=[D]); [kasten('Tas', (1.8 / 14 * .8, .09, .03), .0, ort=(T[0] - .2 - .84 + i * .129, T[1] - .95 + j * .13, 2.975), mats=[leuchtmat('TasL%d' % (i * 6 // 14), [(1, .1, .3), (1, .5, .1), (.7, 1, .1), (.1, 1, .5), (.1, .6, 1), (.6, .2, 1)][i * 6 // 14], 1.1)]) for i in range(14) for j in range(4)]; ma = kugel('Maus', .16, ort=(T[0] + 1.25, T[1] - .75, 2.95), skal=(.7, 1.15, .6), mats=[D])
    pc = leer('PC', ort=(-7.55, 5.9, .05)); kasten('PcK', (1.2, 2.3, 2.5), .07, eltern=pc, ort=(0, 0, 1.25), mats=[D]); [ring('PcR', .42, .035, n=32, eltern=pc, ort=(.0, -1.17, .65 + i * 1.15), mats=[leuchtmat('PcR%d' % i, [(1, .1, .5), (.2, .5, 1)][i], 2)]) for i in range(2)]; L.append(licht('POINT', (-7.0, 4.2, 1.4), 26, (.8, .2, 1), .4)); hs = leer('Kopfhoerer', ort=(T[0] + 2.7, T[1] - .2, 3.25)); ring('KhB', .34, .05, n=30, eltern=hs, mats=[D]); [kugel('KhM', .17, eltern=hs, ort=(x * .34, 0, -.12), skal=(.55, 1, 1), mats=[D]) for x in (-1, 1)]; los += [hs, ma]
    for i, (x, y, dr, f) in enumerate(((-1.55, 5.0, (0, 0, .4), (.05, .40, .85)), (-6.6, 4.95, (0, 0, 2), (.75, .05, .04)), (-5.95, 5.1, (0, 0, 1), (.10, .55, .15)), (-1.1, 5.5, (pi / 2, 0, .6), (.75, .05, .04)))): los.append(dose((x, y, 2.87 + (.17 if i == 3 else 0)), dr, f))
    for i, (x, y, r, f) in enumerate(((-1.4, 1.7, .5, (.05, .40, .85)), (-6.5, 1.5, 2.1, (.75, .05, .04)), (1.2, 3.9, 1.2, (.10, .55, .15)))): los.append(dose((x, y, .18), (pi / 2, 0, r), f))
    for i in range(5): b = kasten('Buch', (.9, 1.25, .17), .02, ort=(T[0] - 2.5 + .05 * i, T[1] - .15, 2.96 + .18 * i), dreh=(0, 0, .12 * ((-1) ** i)), mats=[mat('Buch%d' % i, [(.45, .05, .04), (.05, .15, .35), (.5, .35, .08), (.08, .28, .14), (.3, .1, .35)][i], rau=.7)]); los.append(b)
    st = leer('Stuhl', ort=(-4.0, 3.3, 0)); R_ = mat('StuhlR', (.45, .02, .035), rau=.55); walze('StF', .12, 1.0, n=14, eltern=st, ort=(0, 0, .5), mats=[D]); [kasten('StS', (.18, 1.5, .13), .05, eltern=st, ort=(S(a) * .7, C(a) * .7, .17), dreh=(0, 0, -a), mats=[D]) for a in [i * 2 * pi / 5 for i in range(5)]]; kasten('StSitz', (2.3, 2.1, .34), .14, eltern=st, ort=(0, 0, .80), mats=[D]); kasten('StL', (2.2, .42, 3.1), .2, eltern=st, ort=(0, -1.15, 2.6), dreh=(.10, 0, 0), mats=[D]); [kasten('StLS', (.35, .46, 2.9), .12, eltern=st, ort=(x * .80, -1.13, 2.6), dreh=(.10, 0, 0), mats=[R_]) for x in (-1, 1)]; [kasten('StArm', (.3, 1.2, .14), .06, eltern=st, ort=(x * 1.28, -.2, 1.75), mats=[D]) and kasten('StArmS', (.14, .2, .9), .03, eltern=st, ort=(x * 1.28, -.3, 1.3), mats=[D]) for x in (-1, 1)]
    # Bett: Liegefläche z = 1.75, darunter 1.15 frei
    b = leer('Bett', ort=(5.5, 1.2, 0)); BZ = mat('Bettzeug', (.13, .20, .36), rau=.95, samt=.4, korn=.3, korngroesse=14); LA = mat('Laken', (.52, .54, .58), rau=.95, korn=.2, korngroesse=10); [kasten('BeS', (.3, 9.6, .5), .06, eltern=b, ort=(x * 2.45, 0, 1.25), mats=[HB]) for x in (-1, 1)]; [kasten('BeQ', (5.2, .3, h), .08, eltern=b, ort=(0, y, h / 2), mats=[HB]) for y, h in ((4.85, 3.4), (-4.85, 2.0))]; kasten('BeM', (4.7, 9.3, .55), .18, eltern=b, ort=(0, 0, 1.47), mats=[LA]); ki = kasten('Kissen', (3.1, 1.9, .55), .25, seg=5, bauch=.06, ort=(5.5, 1.2 + 3.55, 1.98), dreh=(.12, .0, .10), mats=[mat('KissenS', (.62, .64, .68), rau=.95, korn=.2, korngroesse=9)])
    bm = bmesh.new(); g = [[bm.verts.new((-2.6 + 5.2 * i / 26, -4.6 + 6.6 * j / 32, .26 + .42 * abs(noise.noise(Vector((i * .17, j * .15, 3)))) + .24 * abs(noise.noise(Vector((i * .41, j * .36, 9)))) - (1.0 * max(0, abs(i / 13 - 1) - .84) * 6 if i else 1.0))) for j in range(33)] for i in range(27)]; [bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1])) for i in range(26) for j in range(32)]; de = objekt('Decke', _fertig(bm, 'Decke'), ort=(5.5, 1.2, 1.55), mats=[BZ]); so = de.modifiers.new('s', 'SOLIDIFY'); so.thickness = .12; su = de.modifiers.new('u', 'SUBSURF'); su.render_levels = 1; los += [ki]
    # Wand
    for x, z, t1, t2, f in ((-7.0, 6.9, 'GALAXY', 'RAID', (.10, .02, .22)), (.1, 7.0, 'KEINE', 'LUST', (.45, .08, .03))): e = leer('Poster', ort=(x, 7.44, z)); kasten('PoB', (2.0, .03, 2.7), 0, eltern=e, mats=[mat('Poster_%.2f' % f[0], f, rau=.6)]); schrift(t1, .42, TITEL, 0, eltern=e, ort=(0, -.03, .9), dreh=(pi / 2, 0, 0), mats=[W]); schrift(t2, .42, TITEL, 0, eltern=e, ort=(0, -.03, -.95), dreh=(pi / 2, 0, 0), mats=[W]); ring('PoK', .48, .06, n=36, eltern=e, ort=(0, -.03, 0), mats=[mat('PoG', (1, .6, .1), rau=.5)])
    ue, stelle = wanduhr((-3.6, 7.42, 7.6), .85); kasten('Regal', (.9, 3.6, .14), .03, ort=(-8.1, 2.0, 6.0), mats=[HB]); [kasten('ReB', (.7, .24, 1.0 + .12 * (i % 3)), .02, ort=(-8.1, .6 + .27 * i, 6.6), mats=[mat('Buch%d' % (i % 5), (.3, .1, .1), rau=.7)]) for i in range(8)]; kasten('Teppich', (6, 5, .06), .02, ort=(-.6, .2, .03), mats=[mat('ZiTepp', (.16, .05, .07), rau=1., samt=.5, korn=.6, korngroesse=12)]); tu = kasten('ZiTuer', (.12, 3.4, 7.4), .04, ort=(-8.46, -3.6, 3.7), mats=[HB]); kugel('ZiKl', .14, ort=(-8.32, -2.3, 3.6), mats=[mat('BaM', (.6, .6, .62), rau=.25, metall=1)]); ho = brocken('Socke', (.9, .5, .25), .4, 3, .3, ort=(1.6, -1.0, .15), mats=[mat('Socke', (.5, .5, .5), rau=1)]); los.append(ho)
    L += [licht('AREA', (-4.0, 4.9, 4.7), 190, (.34, .58, 1), 2.6, ziel=(-4, 1.5, 3.4)), licht('AREA', (4.0, 7.2, 5.8), 330, (1, .46, .26) if zeit == 'abend' else (.36, .50, 1), 4, ziel=(2.0, -1, 1)), licht('AREA', (-1, -6.5, 9.0), 420, (1, .74, .48) if zeit == 'abend' else (.40, .50, .95), 5, ziel=(0, 2, 1.5)), licht('POINT', (7.3, 6.5, 3.2), 34 if zeit == 'abend' else 6, (1, .62, .28), .4)]; kugel('NaLa', .36, ort=(7.5, 6.5, 3.0), mats=[leuchtmat('NaLa', (1, .66, .34), 2.4 if zeit == 'abend' else .3)]); kasten('NaTi', (1.4, 1.3, 2.6), .08, ort=(7.6, 6.5, 1.3), mats=[HB]); en = [l.data.energy for l in L]; ruh = [(o, o.location.copy(), o.rotation_euler.copy(), random.Random(i).uniform(1.2, 4.2), random.Random(i * 3).uniform(-.5, .5)) for i, o in enumerate(los)]
    def lampen(x): [setattr(l.data, 'energy', e * x) for l, e in zip(L, en)]; bild(.9 * x); [setattr(n.inputs['Strength'], 'default_value', x * n.get('s0', n.inputs['Strength'].default_value)) for n in ()]
    def schweben(t, x, tempo=1.0):
        """x = 0 liegt, 1 schwebt. Alles treibt langsam und dreht sich."""
        for i, (o, p, r, h, d) in enumerate(ruh): o.location = p + Vector((.25 * S(t * .7 * tempo + i), d - .35 * (p.y > 4) + .2 * C(t * .6 * tempo + i * 2), h * .75 + .18 * S(t * 1.1 * tempo + i * 1.3))) * x; o.rotation_euler = (r.x + x * (.9 * S(i * 2.3) + .25 * t * tempo), r.y + x * .5 * S(t * .5 * tempo + i), r.z + x * .4 * t * tempo * (1 if i % 2 else -1))
    return dict(stuhl=st, stuhl_ort=Vector((-4.0, 3.3, .42)), bett=Vector((5.5, 1.2, 1.75)), unterbett=Vector((5.5, 1.4, .55)), lose=los, schweben=schweben, uhr=stelle, decke=de, kissen=ki, lampen=lampen, ecke=Vector((-7.2, .6, .95)), tuer=tu, schirm=bild, uhr_ort=Vector((-3.6, 7.42, 7.6)))


def stadtlichter(name='Stadtlichter', st=2.2): return fassade(name, (.020, .024, .045), 1.2, st, (1.1, 1.5))


# ------------------------------------------------------------ 5a Portalplatz
def portalplatz(zeit='morgen', zelt=True, farbe='blau', portal=True):
    """Gesicherter Platz im Wald: das Portal (Radius 6.2, Mitte (0, 10, 6.6)) in einem Steinring auf einer Plattform, Klasse davor bei y ≈ −6…−20, der Lehrer bei (6, 2.5, 0). Vorderseite −Y.
    dict: portal (.pose(t, x)), vor (Punkt direkt vor dem Portal), lehrer"""
    DUNST.update(farbe=(.46, .36, .38) if zeit == 'morgen' else (.36, .48, .66), dichte=.0042, start=26.); himmel(zeit); GR = boden('WaldBoden', (.055, .075, .022), (.13, .13, .05), .4, .95); kasten('PlBoden', (320, 320, .4), 0, ort=(0, 0, -.25), mats=[GR]); PF = boden('PlStein', (.20, .18, .17), (.34, .31, .28), .25, .8, .0, .9); walze('PlPlatz', 27, .3, n=72, ort=(0, -4, -.11), mats=[PF]); SO = stein('PlRuine', (.15, .14, .16), (.23, .21, .22), (.06, .06, .07), .38); [walze('PlStufe', r, h, n=60, ort=(0, 10, h / 2), mats=[SO]) for r, h in ((11, .35), (9.6, .70))]
    M = mat('PlRing', (.13, .125, .15), rau=.7, korn=.5, korngroesse=2.5, fleck=.25); R = leuchtmat('PlRune', (.10, .50, 1) if farbe == 'blau' else (1, .15, .04), 1.8)
    for i in range(20):
        a = 2 * pi * (i + .5) / 20; e = leer('RiS', ort=(S(a) * 7.05, 10, 6.9 - C(a) * 7.05)); e.rotation_euler = (0, a, 0)
        kasten('RiB', (2.30, 1.7, 1.45), .14, eltern=e, mats=[M]); flaeche('RiR', [[(-.3, -.35), (.3, 0), (-.3, .35), (-.1, 0)], [(-.3, -.3), (.3, -.3), (0, .4)], [(-.35, 0), (0, .4), (.35, 0), (0, -.4)], [(-.1, -.4), (.1, -.4), (.1, .4), (-.1, .4)]][i % 4], .03, eltern=e, ort=(0, -.88, 0), mats=[R])
    for s in (-1, 1): walze('PlPf', 1.1, 11 - 3 * (s > 0), n=20, ort=(s * 13.5, 13, 5.5 - 1.5 * (s > 0)), mats=[SO]); brocken('PlTr', (3, 2.4, 1.6), .15, 4 + s, .2, ort=(s * 15.5, 9.5, .6), mats=[M]); kasten('PlKo', (3, 3, .8), .1, ort=(s * 13.5, 13, .4), mats=[SO])
    rnd = random.Random(5)
    for i in range(46): a = rnd.uniform(-.25, pi + .25) if i < 34 else rnd.uniform(pi, 2 * pi); r = rnd.uniform(38, 74); tanne((C(a) * r, S(a) * r, 0), rnd.uniform(1.1, 2.0), i % 5)
    for i in range(7): x = -150 + 50 * i; brocken('Berg', (90, 50, 60 + 30 * S(i * 1.9)), .3, i, .5, ort=(x, 210, 8), mats=[mat('Berg', (.12, .16, .24), rau=1, fleck=.3, korngroesse=.05)])
    G = mat('AbsperrO', (.95, .28, .02), rau=.5); W = mat('AbsperrW', (.85, .85, .82), rau=.5); D = mat('Mast', (.03, .03, .035), rau=.5, metall=.7)
    for x, y, d in ((-17, 2, .5), (17, 2, -.5), (-21, -4, 1.0), (21, -4, -1.0)):
        e = leer('Absp', ort=(x, y, 0)); e.rotation_euler = (0, 0, d); [kasten('AbB', (.9, .12, .5), 0, eltern=e, ort=(-2.25 + .9 * i, 0, 2.2), mats=[G if i % 2 else W]) for i in range(6)]; [kasten('AbF', (.14, .9, .14), .03, eltern=e, ort=(s * 2.2, 0, .1), mats=[D]) and kasten('AbF', (.14, .14, 2.3), .03, eltern=e, ort=(s * 2.2, .1, 1.2), mats=[D]) for s in (-1, 1)]
    e = leer('Tafel', ort=(-10.2, 3.6, 0)); e.rotation_euler = (0, 0, .30); [kasten('TaP', (.2, .2, 5), .03, eltern=e, ort=(s * 1.8, .1, 2.5), mats=[D]) for s in (-1, 1)]; kasten('TaB', (5.0, .2, 2.7), .08, eltern=e, ort=(0, 0, 4.3), mats=[mat('TafelB', (.02, .05, .12), rau=.4)]); [schrift(t, g, FETT, 0, eltern=e, ort=(0, -.12, z), dreh=(pi / 2, 0, 0), mats=[m]) for t, g, z, m in (('DUNGEON 07', .58, 5.05, W), ('RANG E', .66, 4.25, leuchtmat('TafelG', (.3, 1, .4), 1.6)), ('MEHRFACH GEPRÜFT', .30, 3.45, W))]
    if zelt:
        for x, y, d in ((25, -12, -1.1), (-27, -14, 1.1)): e = leer('Zelt', ort=(x, y, 0)); e.rotation_euler = (0, 0, d); ZW = mat('ZeltW', (.75, .76, .74), rau=.9); flaeche('ZeD', [(-5, 5.4), (0, 8.2), (5, 5.4), (4.8, 5.1), (0, 7.9), (-4.8, 5.1)], 9, eltern=e, ort=(0, -4.5, 0), mats=[ZW]); [kasten('ZeW', (.1, 9, 5.3), 0, eltern=e, ort=(s * 4.9, 0, 2.65), mats=[ZW]) for s in (-1, 1)]; kasten('ZeH', (9.8, .1, 5.3), 0, eltern=e, ort=(0, 4.4, 2.65), mats=[ZW]); kasten('ZeK1', (1.5, .1, .45), 0, eltern=e, ort=(0, -4.6, 6.5), mats=[mat('HelmR', (.8, .03, .02), rau=.4)]); kasten('ZeK2', (.45, .1, 1.5), 0, eltern=e, ort=(0, -4.62, 6.5), mats=[mat('HelmR', (.8, .03, .02), rau=.4)]); kasten('ZeT', (3.5, 1.6, .2), .04, eltern=e, ort=(1.5, 1, 2.2), mats=[D])
    licht('SUN', (0, 0, 60), 3.0, (1, .80, .58) if zeit == 'morgen' else (1, .92, .8), .05, ziel=(34, 34, 18) if zeit == 'morgen' else (30, 34, 0)); licht('SUN', (0, 0, 60), .8, (.50, .66, 1), .5, ziel=(-20, 20, 15)); p = E.Portal((0, 10, 6.9), 6.35, farbe) if portal else None
    return dict(portal=p, vor=Vector((0, 7.5, .70)), lehrer=Vector((6, 2.5, 0)))


def tanne(ort, gr=1., art=0):
    me = bpy.data.meshes.get('TanneN%d' % art)
    if not me:
        rnd = random.Random(art); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=.5, radius2=.3, depth=4, matrix=Matrix.Translation((0, 0, 2))); n0 = len(bm.faces)
        for i in range(6): r = 4.0 * (1 - i / 6.6); bmesh.ops.create_cone(bm, cap_ends=True, segments=14, radius1=r, radius2=r * .18, depth=3.6, matrix=Matrix.Translation((0, 0, 4.2 + i * 2.1)) @ Matrix.Rotation(rnd.uniform(0, 3), 4, 'Z'))
        for v in bm.verts:
            if v.co.z > 2.2: a = math.atan2(v.co.y, v.co.x); f = 1 + .20 * S(a * 7 + v.co.z); v.co.x *= f; v.co.y *= f; v.co.z += rnd.uniform(-.25, .25)
        for f in bm.faces: f.material_index = 0 if f.calc_center_median().z < 2.3 and f.index < n0 else 1
        me = _fertig(bm, 'TanneN%d' % art, False); me.materials.append(mat('Rinde', (.085, .045, .028), rau=.95, korn=.8, korngroesse=5)); me.materials.append(mat('Nadel%d' % art, [(.022, .075, .035), (.03, .09, .03), (.018, .06, .04), (.04, .10, .035), (.025, .07, .03)][art], rau=.9, korn=.8, korngroesse=4, fleck=.4))
    o = objekt('Tanne', me, ort=ort); o.scale = (gr,) * 3; o.rotation_euler = (0, 0, ort[0]); return o


# ------------------------------------------------------------ 5b Kristallhöhle
def kristallmat(name='HoehleKristall', a=(.02, .24, 1.0), b=(1.0, .015, .012)):
    """Leuchtende Höhlenkristalle. Gibt (Material, setze(x)): x = 0 blau, 1 rot."""
    q = Knoten(name); x, setze = q.regler('rot', 0.); h, hell = q.regler('hell', 1.); lw = q.neu('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .4; tc = q.neu('ShaderNodeTexCoord').outputs['Object']; no = q.rausch(tc, 1.5, 4); mx = q.neu('ShaderNodeMix'); mx.data_type = 'RGBA'; q.L(x, mx.inputs[0]); mx.inputs[6].default_value = (*a, 1); mx.inputs[7].default_value = (*b, 1); p = q.neu('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value = .1; p.inputs['Coat Weight'].default_value = .8; q.L(mx.outputs[2], p.inputs['Base Color']); q.L(mx.outputs[2], p.inputs['Emission Color']); q.L(q.M('MULTIPLY', h, q.M('ADD', q.M('MULTIPLY', q.M('POWER', no, 2.2), 2.2), q.M('MULTIPLY', lw.outputs['Facing'], .5))), p.inputs['Emission Strength']); schluss(q.m, p.outputs[0]); return q.m, lambda v, he=1.: (setze(v), hell(he))


def hoehle(portal=True, tuer=True, dicht=1.0):
    """Kristallhöhle als Gang entlang Y (y −30…78), Boden z = 0, ca. 26 breit und 22 hoch. Blaues Portal hinten bei (0, −26, 5.6) Blick +Y, die gigantische Steintür vorn bei (0, 74).
    dict: rot(x) färbt alle Kristalle samt Licht von blau (0) nach rot (1), rot(x, hell) auch heller/dunkler; portal, tuer(x) öffnet die Flügel, tor_ort, staub"""
    DUNST.update(farbe=(.010, .045, .12), dichte=.012, start=14.); himmel('hoehle'); F = boden('HoehlenFels', (.022, .026, .040), (.070, .075, .100), .16, .8, .25, .4); bm = bmesh.new(); nu, nv = 40, 80; g = []
    for j in range(nv + 1):
        y = -40 + 125 * j / nv; rr = 13.5 + 3.2 * noise.noise(Vector((0, y * .07, 4))) + (6 if 20 < y < 50 else 0) * S(pi * max(0, min(1, (y - 20) / 30))); z_ = []
        for i in range(nu): a = 2 * pi * i / nu; v = Vector((C(a) * rr, y, 7.5 + S(a) * (rr * 1.02))); n_ = noise.fractal(Vector((C(a) * 2.2, y * .15, S(a) * 2.2)), 1, 2, 4) * 2.6; v.x += C(a) * n_; v.z += S(a) * n_; v.z = max(v.z, -.5 + .5 * noise.noise(v * .3)) if abs(v.x) < rr else v.z; z_.append(bm.verts.new(v))
        g.append(z_)
    for j in range(nv):
        for i in range(nu): k = (i + 1) % nu; bm.faces.new((g[j][i], g[j + 1][i], g[j + 1][k], g[j][k]))
    o = objekt('HoRohr', _fertig(bm, 'HoRohr'), mats=[F]); su = o.modifiers.new('u', 'SUBSURF'); su.render_levels = 1; kasten('HoBoden', (46, 125, 1), 0, ort=(0, 22, -.5), mats=[F]); kasten('HoEnde', (60, 1, 50), 0, ort=(0, -36, 10), mats=[F])
    KM, far = kristallmat(); rnd = random.Random(3); N = []
    for i in range(5): bm = bmesh.new(); r, h = rnd.uniform(.16, .30), 1.; n = 6; A = [bm.verts.new((C(2 * pi * k / n) * r, S(2 * pi * k / n) * r, 0)) for k in range(n)]; B = [bm.verts.new((C(2 * pi * k / n) * r * .9, S(2 * pi * k / n) * r * .9, .72)) for k in range(n)]; sp = bm.verts.new((r * .2, 0, h)); [bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k])) for k in range(n)]; [bm.faces.new((B[k], B[(k + 1) % n], sp)) for k in range(n)]; me = _fertig(bm, 'KriN%d' % i, False); me.materials.append(KM); N.append(me)
    P = [[] for _ in N]; L = []
    for c in range(int(54 * dicht)):
        y = -28 + 104 * c / (54 * dicht); s = 1 if c % 2 else -1; oben = rnd.random() < .28; x = s * (rnd.uniform(9.2, 12.5) if not oben else rnd.uniform(0, 8)); z = 19 + rnd.uniform(-1, 1) if oben else 0; gr = rnd.uniform(1.6, 5.0)
        for k in range(rnd.randint(5, 9)): a = rnd.uniform(0, 6.28); ne = rnd.uniform(.1, .7); g_ = gr * rnd.uniform(.35, 1); M = Matrix.Translation((x + C(a) * .5, y + S(a) * .5, z - .3)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Rotation(ne - s * .0, 4, 'Y') @ (Matrix.Rotation(pi, 4, 'X') if oben else Matrix.Identity(4)) @ Matrix.Scale(g_, 4); P[rnd.randrange(5)].append(M)
        if c % 5 == 0: L.append(licht('POINT', (x * .82, y, 3.2 if not oben else 15), 1500, (.16, .50, 1), 1.5))
    [vielfach('Kristalle', [(me, None)], p) for me, p in zip(N, P) if p]; truemmer((-12, 12, -28, 70), 150, (.2, 1.4), 9, [F], [(0, y, 5.5) for y in range(-28, 72, 7)]); en = [l.data.energy for l in L]; fu = licht('AREA', (0, 10, 17), 900, (.35, .60, 1), 14, ziel=(0, 12, 0)); fu2 = licht('AREA', (0, 48, 17), 800, (.35, .60, 1), 14, ziel=(0, 50, 0))
    def rot(x, hell=1.):
        far(x, hell); f = misch((.16, .50, 1), (1, .05, .04), x)
        for l, e in zip(L, en): l.data.color = f; l.data.energy = e * hell
        fu.data.color = fu2.data.color = misch((.35, .60, 1), (1, .20, .16), x); fu.data.energy = 900 * (.25 + .75 * hell) * (1 - .35 * x); fu2.data.energy = 800 * (.25 + .75 * hell) * (1 - .35 * x)
    p = E.Portal((0, -26, 6.2), 5.6, 'blau', dreh_z=pi, licht_st=4200) if portal else None; tu = steintor((0, 74, 0)) if tuer else None; st = staub((0, 20, 8), (22, 90, 14), 260, .022, (.30, .60, 1), 1.4); rot(0)
    return dict(rot=rot, portal=p, tuer=tu, tor_ort=Vector((0, 74, 0)), staub=st)


def steintor(ort, b=11., h=30., dreh_z=0., licht_st=5000):
    """Gigantische zweiflügelige Steintür (jeder Flügel b breit, h hoch), Vorderseite −Y. Gibt oeffne(x) zurück (x = 0..1, schwingt nach hinten auf)."""
    e = leer('Steintor', ort=ort); e.rotation_euler = (0, 0, dreh_z); M = mat('TorStein', (.060, .058, .075), rau=.75, korn=.6, korngroesse=1.4, fleck=.3); G = mat('TorGold', (.52, .32, .10), rau=.4, metall=1, korn=.3, korngroesse=5); R, ru = leuchtregler('TorRune', (.48, .07, 1), .4); FL = []
    for s in (-1, 1): kasten('ToPf', (5, 5, h + 7), .3, eltern=e, ort=(s * (b + 2.4), .5, h / 2 + 2), mats=[M]); [kasten('ToPfR', (5.6, 5.6, .8), .12, eltern=e, ort=(s * (b + 2.4), .5, z), mats=[G]) for z in (1.2, h * .5, h + 3)]
    kasten('ToSt', (b * 2 + 11, 5.5, 6.5), .3, eltern=e, ort=(0, .5, h + 3.4), mats=[M]); kasten('ToWand', (70, 2, 60), 0, eltern=e, ort=(-35 - b - 2, 2.5, 25), mats=[M]); kasten('ToWand', (70, 2, 60), 0, eltern=e, ort=(35 + b + 2, 2.5, 25), mats=[M]); kasten('ToWandO', (60, 2, 30), 0, eltern=e, ort=(0, 2.5, h + 20), mats=[M]); schaed = kugel('ToKopf', 2.0, eltern=e, ort=(0, -2.6, h + 3.6), skal=(1, .7, 1.1), mats=[G]); [kugel('ToAug', .42, eltern=e, ort=(x * .75, -3.9, h + 3.9), mats=[R]) for x in (-1, 1)]; flaeche('ToNase', [(-.3, 0), (0, .7), (.3, 0)], .4, eltern=e, ort=(0, -4.2, h + 2.9), mats=[mat('MDunkel', (.0015, .001, .002), rau=.9)])
    for s in (-1, 1):
        f = leer('ToFl', e, (s * b, 0, 0)); kasten('ToPl', (b, 1.6, h), .18, eltern=f, ort=(-s * b / 2, 0, h / 2), mats=[M]); FL.append((f, s))
        for z in (4, 15, 26): kasten('ToBa', (b * .94, 1.9, .8), .1, eltern=f, ort=(-s * b / 2, 0, z * h / 30), mats=[G]); [kugel('ToNi', .36, eltern=f, ort=(-s * (1.2 + 2.1 * i), -.95, z * h / 30), mats=[G]) for i in range(5)]
        ring('ToRi', 2.1, .32, n=40, eltern=f, ort=(-s * (b - 2.6), -1.3, h * .40), mats=[G]); ring('ToRu', 3.4, .10, n=60, eltern=f, ort=(-s * b / 2, -.86, h * .70), mats=[R]); [flaeche('ToRS', [(-.28, -1.0), (.28, -1.0), (.0, 1.0)], .05, eltern=f, ort=(-s * b / 2 + S(a) * 2.2, -.87, h * .70 + C(a) * 2.2), dreh=(0, a, 0), mats=[R]) for a in [i * pi / 4 for i in range(8)]]
    l = licht('AREA', (0, 9, h * .45), licht_st, (.62, .25, 1), b * 1.6, ziel=(0, -20, 2), eltern=e); st = strahl('tor', (ort[0], ort[1] + 6, h * .5), (ort[0], ort[1] - 34, 1), b * .7, b * 1.9, (.60, .28, 1), .30); stm = bpy.data.materials['Strahl_tor']; em = next(n for n in stm.node_tree.nodes if n.type == 'MATH' and n.operation == 'MULTIPLY' and not n.inputs[1].is_linked and abs(n.inputs[1].default_value - .30) < 1e-4)
    def oeffne(x):
        for f, s in FL: f.rotation_euler = (0, 0, -s * 1.42 * x)
        l.data.energy = licht_st * min(1, x * 1.6); em.inputs[1].default_value = .30 * min(1, x * 1.8); ru(.4 + 2.4 * min(1, x * 5))
    oeffne(0); return oeffne


# ------------------------------------------------------------ 6 Thronsaal
class Schwertmeer:
    """Alle Schwerter im Thronsaal als einzelne, bewegliche Objekte (ein gemeinsames Netz). Drei Zustände, stufenlos gemischt:
    s.pose(t, heben=0..1, flug=0..1, ziel=Vector, halt=Abstand): heben = aus dem Boden in die Luft, Spitzen richten sich auf ziel; flug = Anteil des Weges zum Ziel (1 = alle stecken rund ums Ziel im Abstand 'halt' in der Luft fest).
    s.fallen(u) = u Sekunden nach dem Loslassen. s.nah = Liste der nächsten Schwerter."""
    def __init__(s, n=900, bereich=(-27, 27, -62, -4), frei=(), saat=5, gr=(.8, 1.35)):
        rnd = random.Random(saat); N = [schwertnetz('Schw%d' % i, l, b) for i, (l, b) in enumerate(((4.2, .34), (3.6, .42), (4.8, .30), (3.9, .52)))]; s.o = []; s.letzte = None
        while len(s.o) < n:
            x, y = rnd.uniform(*bereich[:2]), rnd.uniform(*bereich[2:])
            if any(abs(x - a) < w and abs(y - b) < t for a, b, w, t in frei): continue
            g = rnd.uniform(*gr); d = Matrix.Rotation(rnd.uniform(0, 6.28), 3, 'Z') @ Matrix.Rotation(rnd.gauss(0, .16), 3, 'X'); o = objekt('Schwert', N[len(s.o) % 4], ort=(x, y, -rnd.uniform(.7, 1.5) * g)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_quaternion(); o.scale = (g,) * 3
            w = rnd.uniform(0, 2 * pi); hoch = rnd.uniform(8, 30); s.o.append((o, o.location.copy(), o.rotation_quaternion.copy(), Vector((x * .9 + rnd.uniform(-4, 4), y + rnd.uniform(-6, 6), hoch)), rnd.random(), rnd.uniform(0, 1) ** .6, rnd.uniform(0, 6.28)))

    def pose(s, t, heben=0., flug=0., ziel=(0, -30, 4.5), halt=2.2, tief=9.):
        Z = Vector(ziel); s.letzte = (t, heben, flug, Z, halt, tief)
        for o, p, q, h, r, f, w in s.o:
            x = weich(heben * 1.5 - .5 * r); pos = p.lerp(h + Vector((.15 * S(t * 1.3 + w), .15 * C(t * 1.1 + w), .25 * S(t * .9 + w))), x); d = Z - h; d = d.normalized() if d.length > .01 else Vector((0, 0, -1)); qz = d.to_track_quat('-Z', 'Y'); y = weich(heben * 1.5 - .5 * r, .25, 1.); o.rotation_quaternion = q.slerp(qz, y)
            if flug > 0: end = Z - d * (halt + f * tief); u = max(0., min(1., flug * 1.15 - .15 * r)); pos = pos.lerp(end, u)
            o.location = pos

    def fallen(s, u):
        """Nach pose(): Schwerter verlieren den Halt und fallen klirrend zu Boden."""
        for i, (o, p, q, h, r, f, w) in enumerate(s.o):
            v = max(0, u - r * .25); z = o.location.z - 11 * v * v; o.location.z = max(.25, z); k = min(1, v * 1.3); o.rotation_quaternion = o.rotation_quaternion @ Euler((k * (1.2 + S(w)), k * C(w), 0)).to_quaternion()


def thronsaal(schwerter=900, tor=True, flammen=True, frei_=()):
    """Gewaltiger Thronsaal: 64 breit, y −80…14, 46 hoch. Thron (Größe 2.5) auf dem Podest bei thron = (0, 0, 4.2), Blick −Y; Malzar sitzt dort mit P['sitzt'] (Drehung 0, ort=thron_sitz). Gasse in der Mitte (x −5.5…5.5) ist frei, die Kinder kommen durch das Tor bei y = −78 und stehen bei kinder = (0, −42, 0) mit Blick +Y.
    dict: thron, thron_sitz, kinder, schwerter (Schwertmeer), flackern(t, x), wand_rechts = Aufprallstelle für Leon (612), tor(x)"""
    DUNST.update(farbe=(.055, .020, .105), dichte=.0062, start=20.); himmel('schwarz'); BO = boden('SaalBoden', (.012, .011, .018), (.040, .036, .055), .13, .42, .28, .55); W = stein('SaalWand', (.050, .046, .066), (.078, .070, .098), (.014, .012, .020), .17); G = mat('SaalGold', (.50, .30, .10), rau=.38, metall=1, korn=.3, korngroesse=4); SA = mat('SaalSaeule', (.050, .046, .064), rau=.55, korn=.45, korngroesse=1.5, fleck=.2)
    kasten('SaB', (68, 100, 1), 0, ort=(0, -32, -.5), mats=[BO]); [kasten('SaW', (2, 100, 50), 0, ort=(x * 33, -32, 25), mats=[W]) for x in (-1, 1)]; kasten('SaH', (68, 2, 50), 0, ort=(0, 15, 25), mats=[W]); kasten('SaD', (68, 100, 1), 0, ort=(0, -32, 47), mats=[W]); kasten('SaTe', (9.5, 72, .06), 0, ort=(0, -42, .03), mats=[mat('SaTepp', (.085, .004, .016), rau=.95, samt=.5, korn=.5, korngroesse=7, fleck=.35)])
    for s in (-1, 1): kasten('SaTeR', (.35, 72, .07), 0, ort=(s * 4.75, -42, .035), mats=[G])
    for i in range(7): kasten('SaSt', (26 - 1.9 * i, 17 - 1.9 * i, .6), .06, ort=(0, 1.5 + .25 * i, .3 + .6 * i), mats=[SA]); kasten('SaStG', (26.1 - 1.9 * i, 17.1 - 1.9 * i, .07), 0, ort=(0, 1.5 + .25 * i, .58 + .6 * i), mats=[G])
    T = Vector((0, 2.2, 4.2 + .62 * 2.5)); thron(T, 0, 2.5, (.040, .036, .052), (.62, .36, .10), dunkel=True); O = []; L = []
    for i in range(6):
        y = -70 + i * 14
        for s in (-1, 1):
            x = s * 23; walze('SaSau', 2.2, 40, n=10, ort=(x, y, 22), mats=[SA]); kasten('SaSoc', (6, 6, 2.4), .25, ort=(x, y, 1.2), mats=[SA]); ring('SaRi', 2.35, .22, n=40, ort=(x, y, 8), dreh=(pi / 2, 0, 0), mats=[G]); ring('SaRi', 2.35, .22, n=40, ort=(x, y, 34), dreh=(pi / 2, 0, 0), mats=[G]); walze('SaKap', 2.3, 5, r2=5, n=10, ort=(x, y, 43.5), mats=[SA]); rohr('SaBog', [(x, y, 40), (x * .72, y, 45), (0, y, 47)], .9, mats=[SA])
            kx = s * 30.5; walze('SaScha', .6, 1.3, r2=1.7, n=16, ort=(kx, y + 7, 9), mats=[G]); rohr('SaArm', [(s * 32, y + 7, 7), (s * 31.4, y + 7, 7.6), (kx, y + 7, 8.5)], .3, mats=[G]); O.append((kx, y + 7, 9.2, 9.5))
            if i % 2 == 0: L.append(licht('POINT', (s * 27.5, y + 7, 13), 5200, (.60, .20, 1), 2.2))
    for s in (-1, 1): walze('SaScha', .9, 1.8, r2=2.4, n=18, ort=(s * 11.5, -3.5, 4.4), mats=[G]); walze('SaSchF', .5, 4, n=12, ort=(s * 11.5, -3.5, 2), mats=[G]); O.append((s * 11.5, -3.5, 5, 9)); L.append(licht('POINT', (s * 10.5, -6.5, 9), 2800, (.60, .18, 1), 1.6))
    if flammen: E.feuer(O, E.flammenmat('SchwarzFeuer', E.SCHWARZFEUER, 1.9, .75))
    for i in range(3): strahl('saal', (-14 + 14 * i, 12, 46), (-8 + 8 * i, -24 + 4 * i, 0), 1.3, 5.5, (.48, .34, 1), .085)
    L += [licht('AREA', (0, 10, 40), 15000, (.52, .36, 1), 16, ziel=(0, -14, 0)), licht('AREA', (0, -62, 30), 8500, (.40, .46, 1), 18, ziel=(0, -32, 0))]; fe = [l.data.energy for l in L]
    sm = Schwertmeer(schwerter, frei=[(0, -42, 5.9, 45), (0, 0, 15, 8.5), *frei_] + [(s * 23, -70 + i * 14, 3.4, 3.4) for i in range(6) for s in (-1, 1)]) if schwerter else None; st = staub((0, -30, 9), (50, 70, 18), 260, .022, (.55, .30, 1), 1.3)
    def flackern(t, x=1.): [setattr(l.data, 'energy', e * x * (1 + (.16 * S(t * 7 + i * 2.1) + .08 * S(t * 15 + i) if i < len(L) - 2 else 0))) for i, (l, e) in enumerate(zip(L, fe))]
    return dict(thron=T, thron_sitz=T + Vector((0, 0, .03)), kinder=Vector((0, -42, 0)), schwerter=sm, flackern=flackern, wand_rechts=Vector((31.6, -42, 9)), tor=steintor((0, -79, 0), dreh_z=pi) if tor else None, staub=st)


# ------------------------------------------------------------ 9 Raum der Götter
def himmelsraum(goetter=True, radius=50., gr=4.2):
    """Endloser weißer Raum über den Wolken. Zwölf Throne im Kreis (Radius 50, Größe 4.2, Blick zur Mitte), elf Gestalten, der zwölfte Thron (winkel 0 = Norden, bei (0, 50)) ist dunkel, leer und mit schwarzen Ketten gefesselt.
    dict: goetter = [(Gott, Ort, Drehung)] in der Reihenfolge ab Thron 1 (im Uhrzeigersinn neben dem leeren), thron12 (Ort), ketten (Liste Kette), kettenbahn (Liste Punkte), inschrift (Objekte), riss (Risse auf der mittleren Kette: .pose(x))"""
    from .wesen import Gott
    from .menge import HALTUNG
    from .system import Risse
    DUNST.update(farbe=(.42, .62, .98), dichte=.0019, start=45.); himmel('weiss'); M = boden('GoetterMarmor', (.40, .46, .58), (.58, .64, .74), .07, .18, .1); G = mat('GoetterGold', (1, .64, .20), rau=.2, metall=1); walze('GoBoden', radius + 17, 1.2, n=120, ort=(0, 0, -.6), mats=[M]); [sockelring('GoRing', r, r + d, .05, .0, [G], n=120) for r, d in ((9, .3), (10, .12), (24, .25), (radius + 12, .5))]
    for i in range(12): a = i * pi / 6; kasten('GoStr', (.35, 13.5, .05), 0, ort=(S(a) * 17.2, C(a) * 17.2, .02), dreh=(0, 0, -a), mats=[G if i else mat('GoSchwarz', (.01, .01, .012), rau=.3)])
    wolkenmeer(-26, 700); A = []; n12 = Vector((0, radius, 0)); z0 = .62 * gr
    for i in range(12):
        a = i * pi / 6; o = Vector((S(a) * radius, C(a) * radius, z0)); d = -a; thron(o, d, gr, (.48, .53, .64) if i else (.022, .022, .028), (1, .64, .20) if i else (.16, .15, .17), dunkel=not i)
        if i and goetter: g = Gott(i - 1); g.wurzel.scale = (gr,) * 3; h = dict(HALTUNG['sitzt']); h.update(armR=(-.75, .15, .22), armL=(-.75, -.15, -.22), ellR=.75, ellL=.75, huefte=(0, 0, -.58)); g.grund = dict(ort=o, drehung=d, **h); g.pose(**g.grund); g.stoff(i, 0, 0, .2); A.append((g, o, d))
    me_m = mat('Kette', (.014, .013, .018), rau=.35, metall=.9, korn=.25, korngroesse=6); q = gr; B = [[(x0 * q, radius - 1.05 * q, z0 + za * q), (.0, radius - 1.35 * q, z0 + (za + zb) / 2 * q - .0), (x1 * q, radius - 1.05 * q, z0 + zb * q)] for x0, x1, za, zb in ((-2.0, 2.0, 1.2, 5.2), (2.0, -2.0, 1.2, 5.2), (-2.0, 2.0, 3.1, 3.1), (-2.0, 2.0, 5.9, 2.3))]; B += [[(s * 2.0 * q, radius - .9 * q, z0 + 5.0 * q), (s * 3.3 * q, radius - 1.6 * q, z0 + 1.6 * q), (s * 4.0 * q, radius - 2.0 * q, z0 - .6 * q)] for s in (-1, 1)]; KE = [Kette(b, r=.92, d=.27, m=me_m) for b in B]
    T_ = mat('Inschrift', (.03, .03, .036), rau=.3, metall=.8); IL, ihell = leuchtregler('InschriftL', (.92, .95, 1), .0); I = [kasten('InPl', (6.4, .3, 4.0), .12, ort=(0, radius + 1.28 * q, z0 + 3.55 * q), mats=[T_])] + [schrift(t, g, TITEL, .03, ort=(0, radius + 1.28 * q - .18, z0 + 3.55 * q + z), dreh=(pi / 2, 0, 0), mats=[IL]) for t, g, z in (('KAEL', 1.45, 1.0), ('DER GOTT DER REALITÄT', .44, -.25), ('ADMINISTRATOR NULL', .50, -1.1))]; I[1].location.x = .62; no = (-2.15, radius + 1.28 * q - .2, z0 + 3.55 * q + 1.0); ri = ring('InNull', .46, .075, n=48, ort=no, mats=[IL]); ri.scale = (.82, 1, 1.15); I += [ri, kasten('InNullS', (.11, .05, 1.5), .0, ort=no, dreh=(0, .62, 0), mats=[IL])]
    licht('SUN', (0, 0, 90), 3.1, (1, .82, .56), .08, ziel=(-40, 46, 0)); licht('SUN', (0, 0, 90), .9, (.62, .78, 1), .5, ziel=(40, -20, 20)); st = staub((0, 0, 14), (80, 80, 26), 260, .035, (1, .70, .25), 1.5)
    return dict(goetter=A, thron12=Vector((0, radius, z0)), ketten=KE, kettenbahn=B, inschrift=I, inschrift_hell=ihell, riss=Risse((0, radius - 1.52 * q, z0 + 3.1 * q), 3.2, 7, 5, (.70, .86, 1), 3, .05), staub=st)


def wolkenmeer(z=-20, gr=600, saat=2):
    """Weiße Wolkendecke aus Kugelhaufen, von oben gesehen endlos."""
    rnd = random.Random(saat); m = mat('Wolke', (.92, .94, .98), rau=1, leucht=.08, leuchtfarbe=(.8, .88, 1)); kasten('WoB', (gr * 2, gr * 2, 1), 0, ort=(0, 0, z - 8), mats=[m]); N = []
    for i in range(4): o = brocken('WoN', (1, 1, .62), .48, i, .32, mats=[m]); su = o.modifiers.new('s', 'SUBSURF'); su.levels = 1; N.append(bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))); bpy.data.objects.remove(o)
    P = [[] for _ in N]
    for _ in range(620): a, r = rnd.uniform(0, 6.28), gr * rnd.random() ** .8 * .8 + 30; g = rnd.uniform(22, 60) * (.6 + r / gr); P[rnd.randrange(4)].append(Matrix.Translation((C(a) * r, S(a) * r, z - 6 + rnd.uniform(-4, 5))) @ Matrix.Rotation(rnd.uniform(0, 6.28), 4, 'Z') @ Matrix.Scale(g, 4))
    return [vielfach('Wolken', [(me, None)], p) for me, p in zip(N, P)]
