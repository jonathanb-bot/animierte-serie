"""Schauplätze draußen und unter der Erde."""
import math, random
import bpy, bmesh
from mathutils import Vector, Matrix, noise
from .basis import *
from .basis import _fertig, _mats, DUNST
from . import kulisse as K
from .kulisse import stein, fliesen, holz, strahl, staub, schiffslaterne, bullauge, rahmen, _knoten
from .requisiten import *
from .orte import GrosseLampe, sockelring, rang, tuer
from .effekte import sternenhimmel


def vielfach(name, netz_teile, plaetze, gr=1.0):
    """Kopiert Netze an viele Plätze (x, y, z, Drehung[, Größe]) über Flächen-Instanzen. Das kostet auch bei tausenden nichts."""
    bm = bmesh.new()
    for p in plaetze:
        x, y, z, a = p[:4]; g = (p[4] if len(p) > 4 else 1.0) * gr; M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, 'Z')
        bm.faces.new([bm.verts.new(M @ Vector(v)) for v in ((-.5 * g, -.5 * g, 0), (.5 * g, -.5 * g, 0), (.5 * g, .5 * g, 0), (-.5 * g, .5 * g, 0))])
    w = objekt(name, _fertig(bm, name, False)); w.instance_type = 'FACES'; w.use_instance_faces_scale = True; w.instance_faces_scale = 1.0; w.show_instancer_for_render = False
    for n in netz_teile: me, M = n if isinstance(n, tuple) else (n, None); o = objekt(name + 'I', me, eltern=w); o.matrix_local = M if M is not None else Matrix.Identity(4)
    return w


def himmel(art='hell'):
    """hell: die Stadt ohne Nacht (fahlviolett mit goldenem Schein), nacht: Sterne, sonne: Sonnenaufgang, tag, sturm."""
    if art == 'nacht': sternenhimmel(farbe_oben=(.006, .014, .060), farbe_unten=(.045, .085, .26), st=1.0); return
    w = bpy.context.scene.world; nt = w.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    aus = N('ShaderNodeOutputWorld'); bg = N('ShaderNodeBackground'); tc = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ'); ra = N('ShaderNodeValToRGB'); L(tc.outputs['Generated'], s.inputs[0]); m = N('ShaderNodeMath'); m.operation = 'POWER'; mx = N('ShaderNodeMath'); mx.operation = 'MAXIMUM'; mx.inputs[1].default_value = 0; L(s.outputs[2], mx.inputs[0]); L(mx.outputs[0], m.inputs[0]); m.inputs[1].default_value = .6
    F = {'hell': [(0, (.95, .55, .28)), (.28, (.62, .36, .42)), (.62, (.24, .20, .42)), (1, (.10, .11, .30))], 'sonne': [(0, (1.3, .52, .14)), (.20, (1.0, .42, .30)), (.5, (.38, .32, .58)), (1, (.10, .16, .42))],
         'tag': [(0, (.62, .78, .95)), (.4, (.26, .50, .86)), (1, (.10, .28, .70))], 'sturm': [(0, (.13, .18, .25)), (.5, (.07, .10, .16)), (1, (.03, .05, .09))], 'schwarz': [(0, (.012, .016, .035)), (1, (.004, .006, .016))]}[art]
    el = ra.color_ramp.elements
    while len(el) < len(F): el.new(.5)
    for e, (p, c) in zip(el, F): e.position = p; e.color = (*c, 1)
    L(m.outputs[0], ra.inputs[0]); no = N('ShaderNodeTexNoise'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.2, 1.2, 5); L(tc.outputs['Generated'], mp.inputs[0]); L(mp.outputs[0], no.inputs['Vector']); no.inputs['Scale'].default_value = 2.2; no.inputs['Detail'].default_value = 7
    ov = N('ShaderNodeMix'); ov.data_type = 'RGBA'; ov.blend_type = 'SOFT_LIGHT'; ov.inputs[0].default_value = .55 if art != 'schwarz' else .2; L(ra.outputs[0], ov.inputs[6]); L(no.outputs[0], ov.inputs[7]); L(ov.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = {'hell': .55, 'sonne': .75, 'tag': .9, 'sturm': .8, 'schwarz': .6}[art]; L(bg.outputs[0], aus.inputs[0])


def meer(z=0., farbe=(.008, .045, .075), gr=1500, welle=.5, mitte=(0, 0)):
    def f(N, L, P, tc):
        mp = N('ShaderNodeMapping'); L(tc.outputs['Object'], mp.inputs[0]); mp.inputs['Scale'].default_value = (.05, .11, 1); a = N('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 1.6; a.inputs['Detail'].default_value = 8; a.inputs['Distortion'].default_value = .4; L(mp.outputs[0], a.inputs['Vector']); b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = welle; b.inputs['Distance'].default_value = 2.5; L(a.outputs[0], b.inputs['Height']); L(b.outputs[0], P.inputs['Normal'])
    m = _knoten('Meer%.3f' % farbe[1], f, farbe=farbe, rau=.12); return kasten('Meer', (gr, gr, .2), 0, ort=(mitte[0], mitte[1], z - .1), mats=[m])


def fels_mat():
    def f(N, L, P, tc):
        n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .16; n.inputs['Detail'].default_value = 9; L(tc.outputs['Object'], n.inputs['Vector']); r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .7; r.color_ramp.elements[0].color = (.030, .048, .070, 1); r.color_ramp.elements[1].color = (.150, .170, .190, 1); L(n.outputs[0], r.inputs[0])
        g = N('ShaderNodeNewGeometry'); s = N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'], s.inputs[0]); mr = N('ShaderNodeMapRange'); mr.inputs[1].default_value, mr.inputs[2].default_value = .72, .88; L(s.outputs[2], mr.inputs[0]); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(mr.outputs[0], mx.inputs[0]); L(r.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.045, .100, .050, 1); L(mx.outputs[2], P.inputs['Base Color'])
        b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = .7; b.inputs['Distance'].default_value = 1.2; L(n.outputs[0], b.inputs['Height']); L(b.outputs[0], P.inputs['Normal'])
    return _knoten('Fels', f, rau=.92)


def leuchtturm(ort, h=60, r=6.5, hell=1.0, dreh=0., strahlen=True):
    """Leuchtturm mit Galerie und Lampenhaus. Gibt dict mit setze(hell), strahl (drehbar) und Lampenhöhe zurück."""
    e = leer('Leuchtturm', ort=ort); B = messing(); W = mat('TurmWeiss', (.72, .70, .64), rau=.75, korn=.3, korngroesse=1.6, fleck=.10); P = mat('TurmPetrol', (.018, .085, .125), rau=.6, korn=.2, korngroesse=2)
    n = 7
    for i in range(n): z = h * i / n; walze('TS', misch(r, r * .66, i / n), h / n, r2=misch(r, r * .66, (i + 1) / n), n=48, eltern=e, ort=(0, 0, z + h / n / 2), mats=[(W, P)[i % 2]])
    for i in range(6): a = i * 2.1; z = 8 + i * (h - 12) / 6; q = misch(r, r * .66, z / h); kugel('TF', .55, eltern=e, ort=(math.cos(a) * q, math.sin(a) * q, z), skal=(1, 1, 1.4), n=14, mats=[leuchtmat('TurmFenster', (1, .72, .36), 5)])
    sockelring('TG', 0.1, r * 1.02, .8, h, [P], eltern=e); sockelring('TGr', r * 1.0, r * 1.06, .25, h + 2.2, [B], eltern=e)
    for i in range(20): a = i * math.pi / 10; kasten('TGs', (.12, .12, 2.2), 0, eltern=e, ort=(math.cos(a) * r * 1.03, math.sin(a) * r * 1.03, h + 1.6), mats=[B])
    m, st = leuchtregler('TurmLicht', (1, .84, .55), 14 * hell); k = walze('TL', r * .48, r * .95, n=32, eltern=e, ort=(0, 0, h + .8 + r * .48), mats=[m]); walze('TDa', r * .62, r * .5, r2=.1, n=32, eltern=e, ort=(0, 0, h + .8 + r * 1.2), mats=[P]); kugel('TDk', r * .07, eltern=e, ort=(0, 0, h + .8 + r * 1.5), mats=[B])
    for i in range(8): a = i * math.pi / 4; kasten('TLs', (.16, .16, r * .95), 0, eltern=e, ort=(math.cos(a) * r * .5, math.sin(a) * r * .5, h + .8 + r * .48), mats=[B])
    zl = h + .8 + r * .5; l = licht('POINT', (0, 0, zl), 260000 * hell, (1, .80, .50), r * .5, eltern=e); dr = leer('Strahldreh', e, (0, 0, zl)); dr.rotation_euler = (0, 0, dreh)
    return dict(e=e, setze=lambda x: (st(14 * x), setattr(l.data, 'energy', 260000 * x)), dreh=dr, z=zl, licht=l)


def hausnetze(saat=3):
    """Fünf kleine Häuser als fertige Netze, Fenster getrennt, damit sie schaltbar bleiben."""
    rnd = random.Random(saat); out = []
    for i in range(5):
        e = leer('HausB'); b, t, h = rnd.uniform(6, 9), rnd.uniform(6, 8), rnd.uniform(6, 11); W = mat('HausW%d' % i, [(.40, .36, .32), (.16, .24, .30), (.34, .22, .18), (.24, .30, .30), (.44, .40, .30)][i], rau=.85, korn=.2, korngroesse=2); D = mat('HausD%d' % (i % 3), [(.11, .030, .024), (.035, .050, .075), (.085, .045, .030)][i % 3], rau=.75, korn=.5, korngroesse=3)
        kasten('HK', (b, t, h), .12, seg=2, eltern=e, ort=(0, 0, h / 2), mats=[W]); q = b * .40
        bm = bmesh.new(); v = [bm.verts.new(p) for p in ((-b / 2 - .5, -t / 2 - .5, h), (b / 2 + .5, -t / 2 - .5, h), (b / 2 + .5, t / 2 + .5, h), (-b / 2 - .5, t / 2 + .5, h), (0, -t / 2 - .5, h + q + 1), (0, t / 2 + .5, h + q + 1))]
        for f in ((0, 1, 4), (1, 2, 5, 4), (2, 3, 5), (3, 0, 4, 5), (3, 2, 1, 0)): bm.faces.new([v[k] for k in f])
        objekt('HD', _fertig(bm, 'HD', False), eltern=e, mats=[D]); kasten('HS', (.9, .9, 3), .05, seg=1, eltern=e, ort=(b * .25, 0, h + q * .7), mats=[W])
        kasten('HT', (1.3, .15, 2.5), .05, seg=1, eltern=e, ort=(b * .2, -t / 2, 1.25), mats=[D]); bpy.context.view_layer.update(); koerper = verschmelzen('Haus%d' % i, e)
        bm = bmesh.new()
        for z in range(int(h // 3.2)):
            for x in (-b * .28, b * .28) if z == 0 else (-b * .28, 0, b * .28):
                if z == 0 and x > 0: continue
                for y, s in ((-t / 2 - .03, 1), (t / 2 + .03, -1)): bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=.55, matrix=Matrix.Translation((x, y, 2.0 + z * 3.2)) @ Matrix.Rotation(math.pi / 2, 4, 'X') @ Matrix.Diagonal((.9, 1.25, 1, 1)))
            for y in (-t * .22, t * .22):
                for x in (-b / 2 - .03, b / 2 + .03): bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=.55, matrix=Matrix.Translation((x, y, 2.0 + z * 3.2)) @ Matrix.Rotation(math.pi / 2, 4, 'Y') @ Matrix.Diagonal((1.25, .9, 1, 1)))
        out.append((koerper, _fertig(bm, 'Fenster%d' % i, False)))
    return out


def gelaende(x, y):
    """Höhe der Küste: Hochfläche 42 mit Steilkante zum Meer (Süden), Hafenbucht im Osten (+X)."""
    n = noise.fractal(Vector((x * .012, y * .012, 3)), 1, 2, 5); kante = -38 + 16 * noise.noise(Vector((x * .02, 1, 7))) + 9 * noise.noise(Vector((x * .07, 4, 1)))
    k = weich(y, kante - 7, kante + 8); hang = 42 - 38 * weich(x, 25, 175); return -6 + k * (hang + 6) + n * 5.5 * (.3 + k) * (1 - .6 * weich(x, 20, 60)) + (noise.noise(Vector((x * .11, y * .11, 9))) * 2.6 * (1 - abs(2 * k - 1)))


def kueste(zeit='hell', stadt=True, hell=1.0, ringe=12, dicht=1.0):
    """Ganz Kap Lumen: Klippe, Turm bei (0, -18), Schule, Stadt den Hang hinunter zum Hafen. 1 Einheit wie überall, Totale aus 200-500 Entfernung.
    Gibt dict mit turm, aus(x) (Lichter gehen von oben nach unten aus, x 0..1) zurück."""
    himmel(zeit if zeit != 'dunkel' else 'schwarz'); DUNST.update({'hell': dict(farbe=(.50, .34, .34), dichte=.0011, start=60), 'nacht': dict(farbe=(.020, .038, .11), dichte=.0014, start=60), 'sonne': dict(farbe=(.95, .46, .28), dichte=.0013, start=60), 'tag': dict(farbe=(.45, .62, .85), dichte=.0008, start=60), 'sturm': dict(farbe=(.07, .10, .15), dichte=.003, start=40), 'dunkel': dict(farbe=(.006, .009, .022), dichte=.0016, start=60)}[zeit])
    nx, ny = 150, 110; bm = bmesh.new(); G = [[bm.verts.new((x, y, gelaende(x, y))) for y in [-110 + 300 * j / ny for j in range(ny + 1)]] for x in [-210 + 450 * i / nx for i in range(nx + 1)]]
    for i in range(nx):
        for j in range(ny): bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]))
    objekt('Kueste', _fertig(bm, 'Kueste'), mats=[fels_mat()]); meer(0, {'hell': (.05, .075, .10), 'nacht': (.004, .018, .045), 'sonne': (.05, .06, .09), 'tag': (.01, .10, .16), 'sturm': (.02, .035, .045), 'dunkel': (.002, .005, .012)}[zeit], 4000)
    T = leuchtturm((0, -16, gelaende(0, -16) - 1), 62, 7, hell)
    # Schule: gestaffelte Blöcke am Turm
    W = stein('SchulStein', (.10, .14, .17), (.15, .19, .22), (.05, .07, .09), .25); D = mat('SchulDach', (.016, .060, .085), rau=.5, korn=.3, korngroesse=1.5); F = leuchtmat('SchulFenster', (1, .72, .38), 4.5 if zeit not in ('tag', 'dunkel') else .4)
    for x, y, b, t, h in ((-26, 4, 30, 22, 24), (-52, 10, 26, 18, 17), (24, 6, 22, 20, 20), (-8, 26, 44, 16, 15), (-38, -8, 14, 14, 32), (18, -12, 11, 11, 27)):
        z = gelaende(x, y) - 2; kasten('SB', (b, t, h), .4, seg=2, ort=(x, y, z + h / 2), mats=[W]); walze('SD', max(b, t) * .74, 9, r2=max(b, t) * .18 if b > 16 else .2, n=4, ort=(x, y, z + h + 4.4), dreh=(0, 0, math.pi / 4), mats=[D]).scale = (b / max(b, t), t / max(b, t), 1)
        for i in range(int(b // 5)):
            for k in range(int(h // 7)):
                for s in (-1, 1): walze('SF', 1.0, .3, n=18, achse='Y', ort=(x - b / 2 + 2.8 + i * 5, y + s * t / 2, z + 5 + k * 7), mats=[F])
    for i in range(3): kasten('Steg', (3, 26 + i * 6, 1), .1, ort=(150 + i * 16, -52 - i * 3, 1.6), mats=[holz('StegHolz', (.06, .035, .02), (.14, .08, .045))])
    aus = lambda x: None
    if stadt:
        rnd = random.Random(12); netze = hausnetze(); ring_pl = [[[] for _ in range(5)] for _ in range(ringe)]; lampen = [[] for _ in range(ringe)]
        for i in range(int(520 * dicht)):
            x, y = rnd.uniform(36, 205), rnd.uniform(-26, 120)
            if noise.noise(Vector((x * .05, y * .05, 5))) < -.25: continue
            x = round(x / 11) * 11 + rnd.uniform(-1.5, 1.5); y = round(y / 10) * 10 + rnd.uniform(-1, 1); z = gelaende(x, y)
            if z < 2.2 or any(abs(p[0] - x) < 7 and abs(p[1] - y) < 7 for r_ in ring_pl for q in r_ for p in q): continue
            k = min(ringe - 1, int((math.hypot(x, y) - 30) / 190 * ringe)); ring_pl[k][rnd.randrange(5)].append((x, y, z - .6, rnd.choice((0, math.pi / 2, math.pi, -math.pi / 2)) + rnd.uniform(-.15, .15))); lampen[k].append((x + 5.2, y - 4.6, z + 4.2))
        st_f = []
        for k in range(ringe):
            m, st = leuchtregler('Fenster%d' % k, (1, .66, .30), 5); ml, sl = leuchtregler('Strasse%d' % k, (1, .74, .40), 16); st_f.append((st, sl))
            for h in range(5):
                if ring_pl[k][h]:
                    fe = netze[h][1].copy(); fe.materials.clear(); fe.materials.append(m); vielfach('Haeuser%d%d' % (k, h), [netze[h][0], fe], ring_pl[k][h])
            bm = bmesh.new()
            for p in lampen[k]: bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.55, matrix=Matrix.Translation(p))
            if lampen[k]: objekt('Strassenlampen', _fertig(bm, 'SL'), mats=[ml])

        def aus(x):
            for k, (a, b) in enumerate(st_f): h = max(0., min(1., 1 - (x * (ringe + 1) - k))); a(5 * h); b(16 * h)
        aus(0 if zeit not in ('dunkel', 'nacht', 'tag') else (1 if zeit == 'dunkel' else .0))
        for i in range(7): b = boot((140 + i * 11 + rnd.uniform(-3, 3), -66 - rnd.uniform(0, 20), .2), rnd.uniform(0, 6))
    if zeit == 'hell': licht('SUN', (0, 0, 200), .6, (1, .72, .55), .2, ziel=(-60, 80, 0)); 
    if zeit == 'sonne': licht('SUN', (0, 0, 200), 3.2, (1, .55, .28), .02, ziel=(-120, 160, 175))
    if zeit == 'tag': licht('SUN', (0, 0, 200), 3.5, (1, .94, .84), .02, ziel=(60, 110, 0))
    if zeit in ('nacht', 'dunkel', 'sturm'): licht('SUN', (0, 0, 200), .30 if zeit == 'nacht' else .05, (.5, .66, 1), .1, ziel=(40, 90, 0))
    return dict(turm=T, aus=aus)


def boot(ort, dreh=0., gr=1.0):
    e = leer('Boot', ort=ort); e.rotation_euler = (0, 0, dreh); e.scale = (gr,) * 3; bm = bmesh.new(); R = []
    for i in range(9):
        x = -4 + i; b = 1.5 * (1 - ((i - 3.2) / 5.2) ** 2 * .9); R.append([bm.verts.new(p) for p in ((x, -b, 1.1 + .05 * (i - 4) ** 2 * .6), (x, -b * .5, -.2), (x, b * .5, -.2), (x, b, 1.1 + .05 * (i - 4) ** 2 * .6))])
    for A, B in zip(R, R[1:]):
        for j in range(4): bm.faces.new((A[j], B[j], B[(j + 1) % 4], A[(j + 1) % 4]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); objekt('BootR', _fertig(bm, 'B', False), eltern=e, mats=[mat('BootRot', (.34, .05, .035), rau=.5)]); kasten('BootK', (2.2, 1.6, 1.5), .15, eltern=e, ort=(-.8, 0, 1.9), mats=[mat('BusStreif', (.85, .82, .74), rau=.3)]); walze('Mast', .09, 6, n=8, eltern=e, ort=(1.2, 0, 4), mats=[mat('HolzHell', (.80, .58, .32), rau=.7)]); kugel('BL', .28, eltern=e, ort=(1.2, 0, 7), n=12, mats=[leuchtmat('Bootslicht', (1, .74, .40), 14)]); return e


class Regen:
    """Regen als Netzbahnen, die nach unten laufen. tempo 0 hält die Tropfen in der Luft an."""

    def __init__(s, mitte=(0, 0, 0), groesse=(40, 40, 24), n=900, saat=1, laenge=1.3, dick=.016, st=.9):
        rnd = random.Random(saat); s.h = groesse[2]; bm = bmesh.new()
        for _ in range(n):
            x, y, z = [rnd.uniform(-g / 2, g / 2) for g in groesse]
            for dz in (0, s.h): bmesh.ops.create_cone(bm, cap_ends=False, segments=3, radius1=dick, radius2=dick * .4, depth=laenge * rnd.uniform(.5, 1), matrix=Matrix.Translation((x, y, z + dz)))
        s.o = objekt('Regen', _fertig(bm, 'Regen'), mats=[leuchtmat('RegenM', (.62, .76, 1), st, .5)]); s.o.location = s.m = Vector(mitte) + Vector((0, 0, s.h / 2)); s.o.visible_shadow = False; s.o.visible_diffuse = False

    def pose(s, t, tempo=34): s.o.location = s.m + Vector((0, 0, -((t * tempo) % s.h)))


def hof(regen=True, zeit='sturm'):
    """Schulhof 44 x 44 mit Arkaden, Pfützen, Laternen."""
    himmel(zeit); DUNST.update(farbe=(.085, .115, .165) if zeit == 'sturm' else (.45, .36, .40), dichte=.010, start=14); W = stein('HofStein', (.050, .078, .105), (.075, .108, .140), (.02, .03, .045), .4)

    def pf(N, L, P, tc):
        v = N('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = .75; L(tc.outputs['Object'], v.inputs['Vector']); c = N('ShaderNodeTexVoronoi'); c.inputs['Scale'].default_value = .75; L(tc.outputs['Object'], c.inputs['Vector']); mr = N('ShaderNodeMapRange'); mr.inputs[2].default_value = .10; L(v.outputs[0], mr.inputs[0])
        sc = N('ShaderNodeSeparateColor'); L(c.outputs['Color'], sc.inputs[0]); r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.045, .060, .078, 1); r.color_ramp.elements[1].color = (.120, .140, .160, 1); L(sc.outputs[0], r.inputs[0]); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(mr.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (.012, .018, .026, 1); L(r.outputs[0], mx.inputs[7]); L(mx.outputs[2], P.inputs['Base Color'])
        n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .18; n.inputs['Detail'].default_value = 3; L(tc.outputs['Object'], n.inputs['Vector']); m2 = N('ShaderNodeMapRange'); m2.inputs[1].default_value, m2.inputs[2].default_value, m2.inputs[3].default_value, m2.inputs[4].default_value = .47, .55, .04, .5; L(n.outputs[0], m2.inputs[0]); L(m2.outputs[0], P.inputs['Roughness']); b = N('ShaderNodeBump'); b.inputs['Distance'].default_value = .10; L(m2.outputs[0], b.inputs['Strength']); L(mr.outputs[0], b.inputs['Height']); L(b.outputs[0], P.inputs['Normal'])
    kasten('Pflaster', (60, 60, .4), 0, ort=(0, 0, -.2), mats=[_knoten('PflasterM', pf, rau=.4)])
    for s in range(4):
        e = leer('HofS'); e.rotation_euler = (0, 0, s * math.pi / 2); kasten('HW', (46, 1, 9), 0, eltern=e, ort=(0, 22.5, 14.5), mats=[W]); kasten('HWh', (46, .8, 11), 0, eltern=e, ort=(0, 27, 5), mats=[stein()])
        for i in range(8):
            x = -21 + i * 6; kasten('HP', (1.3, 1.5, 7.2), .12, eltern=e, ort=(x, 22.5, 3.6), mats=[W]); kasten('HPk', (1.8, 1.9, .5), .1, eltern=e, ort=(x, 22.5, 7.2), mats=[messing()])
            if i < 7: rohr('HB', [(x + .6, 22.1, 7.2), (x + .9, 22.1, 9.2), (x + 3, 22.1, 10.3), (x + 5.1, 22.1, 9.2), (x + 5.4, 22.1, 7.2)], .42, eltern=e, mats=[W]); walze('HF', 1.15, .3, n=24, achse='Y', eltern=e, ort=(x + 3, 22.0, 14.6), mats=[leuchtmat('HofFenster', (1, .70, .36), 2.6)]); ring('HFr', 1.2, .14, n=30, eltern=e, ort=(x + 3, 21.9, 14.6), mats=[messing()])
        kasten('HG', (47, 1.6, .6), .1, eltern=e, ort=(0, 22.3, 19.2), mats=[W])
    for x, y in ((-15, 15), (15, 15), (-15, -15), (15, -15)): walze('LM', .16, 7, n=12, ort=(x, y, 3.5), mats=[eisen()]); schiffslaterne((x, y, 8.2), 1.1, st=700)
    licht('AREA', (-10, -10, 26), 2600, (.55, .70, 1), 18, ziel=(0, 4, 0)); licht('AREA', (12, 14, 24), 1800, (.50, .66, 1), 14, ziel=(0, 0, 0))
    return Regen((0, 0, 0), (40, 40, 24), 1500) if regen else None


def theater(menge=None, zeit='hell', wasser=True):
    """Hafentheater: Zuschauer im Halbkreis bei +Y, Bühne in der Mitte, Meer und Turm bei -Y. Wer auftritt, schaut nach +Y.
    Gibt (Sitzplätze, Turm, Scheinwerfer) zurück."""
    himmel(zeit); DUNST.update(farbe=(.46, .33, .38) if zeit == 'hell' else (.025, .045, .12), dichte=.0017, start=45); St = mat('TheaterStein', (.24, .22, .22), rau=.8, korn=.35, korngroesse=1.2, fleck=.16); B = messing()
    walze('Buehne', 15, 1.2, n=80, ort=(0, 0, .6), mats=[fliesen('BuehneF', (.03, .05, .07), (.20, .22, .24), 2.4)]); ring('BuR', 15, .22, n=90, ort=(0, 0, 1.2), dreh=(math.pi / 2, 0, 0), mats=[B]); walze('Grund', 21.5, .6, n=80, ort=(0, 0, .0), mats=[St])
    pl = rang('TR', 20, 2.5, 1.25, 20, .8, -.12, math.pi + .12, St)
    meer(-3, (.05, .07, .10) if zeit == 'hell' else (.006, .02, .05), 2600); kasten('Kai', (90, 5, 4), .2, ort=(0, -20, -1.4), mats=[St]); [kasten('Poller', (.9, .9, 1.6), .2, ort=(x, -18.5, 1.2), mats=[eisen()]) for x in range(-36, 37, 9)]
    for i in range(9): a = -.1 + (math.pi + .2) * i / 8; x, y = math.cos(a) * 72, math.sin(a) * 72; walze('FM', .35, 22, n=12, ort=(x, y, 34), mats=[holz()]); flaeche('FF', [(0, 0), (5, -1.2), (0, -2.6)], .05, ort=(x, y, 45), dreh=(0, 0, a), mats=[mat('Fahne%d' % (i % 3), [(.55, .06, .04), (.95, .55, .06), (.03, .22, .28)][i % 3], rau=.8)])
    g = leuchtmat('Girlande', (1, .74, .38), 12); bm = bmesh.new()
    for i in range(8):
        a, b = [-.1 + (math.pi + .2) * (i + k) / 8 for k in (0, 1)]; p, q = Vector((math.cos(a) * 72, math.sin(a) * 72, 44)), Vector((math.cos(b) * 72, math.sin(b) * 72, 44))
        for k in range(14): x = k / 13; v = p.lerp(q, x) - Vector((0, 0, 20 * x * (1 - x))); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=.34, matrix=Matrix.Translation(v))
    objekt('Girlanden', _fertig(bm, 'G'), mats=[g]); T = leuchtturm((-38, -60, -2), 74, 8, 1.0); [boot((x, y, -2.6), d, 1.6) for x, y, d in ((28, -52, .4), (52, -70, 2.6), (74, -48, .2), (10, -90, 1.4), (96, -95, 3))]
    l = licht('SPOT', (-38, -60, T['z'] - 3), 900000, (1, .84, .58), 3, ziel=(0, 0, 2), kegel=.42); licht('AREA', (30, 10, 50), 16000, (.80, .66, .95), 30, ziel=(0, 20, 5)); licht('AREA', (-40, 20, 40), 14000, (1, .74, .54), 26, ziel=(0, 24, 5))
    return pl, T, l


def galerie(zeit='hell', hell=1.0):
    """Oben auf dem Turm: Umgang mit Geländer um das Lampenhaus. Mitte im Ursprung, Kamera meist bei -Y."""
    himmel(zeit); DUNST.update(farbe=(.5, .36, .36), dichte=.002, start=60); B = messing(); P = mat('TurmPetrol', (.018, .085, .125), rau=.35, korn=.2, korngroesse=2, lack=.3); walze('GB', 17, .8, n=80, ort=(0, 0, -.4), mats=[fliesen('GalerieF', (.04, .05, .06), (.14, .15, .16), 2)])
    for z, r in ((3.9, .16), (2.4, .08), (1.1, .08)): ring('GG', 16.4, r, n=100, ort=(0, 0, z), dreh=(math.pi / 2, 0, 0), mats=[B])
    for i in range(40): a = i * math.pi / 20; walze('GGs', .09, 3.9, n=10, ort=(math.cos(a) * 16.4, math.sin(a) * 16.4, 1.95), mats=[B])
    m, st = leuchtregler('GalLicht', (1, .74, .38), 1.5 * hell); walze('GL', 6.2, 15, n=60, ort=(0, 0, 8.6), mats=[m]); walze('GLs', 6.9, 1.6, n=60, ort=(0, 0, .8), mats=[P]); walze('GLd', 7.6, 1.2, n=60, ort=(0, 0, 16.6), mats=[P])
    for i in range(12): a = i * math.pi / 6; walze('GLst', .20, 15, n=12, ort=(math.cos(a) * 6.5, math.sin(a) * 6.5, 8.6), mats=[B])
    for z in (5, 9.4, 13.6): ring('GLr', 6.5, .15, n=70, ort=(0, 0, z), dreh=(math.pi / 2, 0, 0), mats=[B])
    l = licht('POINT', (0, 0, 8), 9000 * hell, (1, .80, .48), 5); meer(-70, (.05, .07, .10), 3000); return lambda x: (st(1.5 * x), setattr(l.data, 'energy', 9000 * x))


def treppe(stufen=150, r=11):
    """Wendeltreppe in die Tiefe um einen offenen Schacht, Mitte im Ursprung, geht nach -Z. Gibt ort(i) für Stufe i zurück."""
    W = stein('SchachtStein', (.040, .070, .095), (.060, .098, .130), (.015, .025, .04), .5); je = 22; h = .72; bm = bmesh.new(); n = 64; H = stufen * h + 30
    for i in range(n): a, b = [2 * math.pi * (i + k) / n for k in (0, 1)]; bm.faces.new([bm.verts.new(p) for p in ((math.cos(a) * r, math.sin(a) * r, 20), (math.cos(b) * r, math.sin(b) * r, 20), (math.cos(b) * r, math.sin(b) * r, -H), (math.cos(a) * r, math.sin(a) * r, -H))])
    objekt('Schacht', _fertig(bm, 'Schacht', False), mats=[W]); T = mat('StufeM', (.11, .14, .16), rau=.45, korn=.3, korngroesse=2, fleck=.2); st = kasten('Stufe', (4.6, 2.9, .8), .06, seg=2, mats=[T]); me = st.data; bpy.data.objects.remove(st)
    for i in range(stufen): a = -i * 2 * math.pi / je; o = objekt('Stufe', me, ort=(math.cos(a) * (r - 2.2), math.sin(a) * (r - 2.2), -i * h - .4), dreh=(0, 0, a)); 
    rohr('Gel', [(math.cos(-i * 2 * math.pi / je) * (r - 4.5), math.sin(-i * 2 * math.pi / je) * (r - 4.5), -i * h + 3.0) for i in range(0, stufen, 2)], .12, mats=[messing()])
    for i in range(0, stufen, 2): a = -i * 2 * math.pi / je; walze('GelS', .05, 3, n=8, ort=(math.cos(a) * (r - 4.5), math.sin(a) * (r - 4.5), -i * h + 1.5), mats=[messing()])
    for i in range(5, stufen, 11): a = -i * 2 * math.pi / je; kugel('TLa', .30, ort=(math.cos(a) * (r - .5), math.sin(a) * (r - .5), -i * h + 5.2), n=14, mats=[leuchtmat('TrLampe', (1, .66, .30), 9)]); (i < 90) and licht('POINT', (math.cos(a) * (r - 1.4), math.sin(a) * (r - 1.4), -i * h + 5), 900, (1, .66, .34), .4)
    return lambda i: (math.cos(-i * 2 * math.pi / je) * (r - 2.3), math.sin(-i * 2 * math.pi / je) * (r - 2.3), -i * h, -i * 2 * math.pi / je)


def eisberg(tiefe=230):
    """Querschnitt: kleiner Turm oben auf der Klippe, darunter riesig viel Turm. Blick nach +Y auf die Schnittfläche."""
    himmel('sturm'); DUNST.update(farbe=(.04, .07, .12), dichte=.0008, start=150); meer(-16, (.02, .04, .055), 2500, mitte=(0, 1300)); rnd = random.Random(3); B = messing(); W = stein('SchachtStein', (.050, .090, .120), (.080, .128, .165), (.015, .025, .04), .22); T = leuchtturm((0, 20, 0), 34, 4.6, .5)

    def schicht(N, L, P, tc):
        n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .035; n.inputs['Detail'].default_value = 7; L(tc.outputs['Object'], n.inputs['Vector']); w = N('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'Z'; w.inputs['Scale'].default_value = .035; w.inputs['Distortion'].default_value = 9; w.inputs['Detail'].default_value = 5; w.inputs['Detail Scale'].default_value = .5; L(tc.outputs['Object'], w.inputs['Vector'])
        r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.016, .024, .036, 1); r.color_ramp.elements[1].color = (.085, .100, .118, 1); L(w.outputs[0], r.inputs[0]); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'OVERLAY'; mx.inputs[0].default_value = .8; L(r.outputs[0], mx.inputs[6]); L(n.outputs[0], mx.inputs[7]); L(mx.outputs[2], P.inputs['Base Color'])
        b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = .9; b.inputs['Distance'].default_value = 2.5; L(w.outputs[0], b.inputs['Height']); L(b.outputs[0], P.inputs['Normal'])
    F = _knoten('FelsSchnitt', schicht, rau=.95); RB = 21; nx, nz = 80, 150
    innen = lambda q: RB + 3 * noise.noise(Vector((q * 9, 1, 2))) * 0 + 30 * weich(q, .80, .84) * (1 - weich(q, .965, .985)) - (RB + 1) * weich(q, .965, .985) * 0
    for seite in (-1, 1):
        bm = bmesh.new(); G = []
        for j in range(nz + 1):
            q = j / nz; z = -tiefe * 1.2 * q; G.append([bm.verts.new((seite * (innen(q) + 190 * (i / nx) ** 1.4), 6 + 5 * noise.noise(Vector((seite * i * .10, j * .10, 2))) * min(1, i / 2), z + ((4 * noise.noise(Vector((i * .16, 3, seite * 4))) - 26 * (i / nx) ** .9) if j == 0 else 0))) for i in range(nx + 1)])
        for A, C in zip(G, G[1:]):
            for i in range(nx): bm.faces.new((A[i], A[i + 1], C[i + 1], C[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); objekt('Felsschnitt', _fertig(bm, 'FS'), mats=[F])
    kasten('Grundfels', (460, 20, 60), 0, ort=(0, 16, -tiefe * .975 - 30), mats=[F]); kasten('Gras', (RB * 2 + 8, 26, 2), .4, ort=(0, 18, -.6), mats=[fels_mat()])
    zk = -tiefe * .80; kasten('Rueck', (RB * 2 + 4, 1, -zk + 4), 0, ort=(0, 32, zk / 2), mats=[W]); kasten('RueckK', (120, 1, 60), 0, ort=(0, 34, zk - 22), mats=[mat('KinoWand', (.085, .018, .024), rau=.9, korn=.3, korngroesse=3, fleck=.2)]); je = 20.0; n = int(-zk / je); Hz = holz('HolzHellT', (.10, .05, .024), (.22, .11, .05))
    for s in (-1, 1): kasten('Seite', (1.6, 26, -zk), .2, ort=(s * RB, 19, zk / 2), mats=[W])
    for k in range(n):
        z = -2 - k * je; kasten('Decke', (RB * 2, 26, 1.6), .2, ort=(0, 19, z), mats=[W]); kasten('DeckeM', (RB * 2, .5, .5), .1, ort=(0, 6, z), mats=[B]); s = 1 if k % 2 else -1
        for x in (-13, 0, 13): kugel('EL', 1.0, ort=(x, 16, z - 4), n=16, mats=[leuchtmat('EisLampe', (1, .62, .28), 11)]); rohr('ELk', [(x, 16, z), (x, 16, z - 3.4)], .12, mats=[B])
        licht('AREA', (0, 9, z - 4), 5200, (1, .66, .34), 16, ziel=(0, 30, z - 12))
        for i in range(17): kasten('St', (1.9, 7, .9), .1, seg=2, ort=(s * (-15 + i * 1.9), 24, z - 1.3 - i * 1.16), mats=[Hz])
        rohr('Gel', [(s * (-15 + i * 1.9), 20.6, z + 1.8 - i * 1.16) for i in range(0, 17, 4)], .22, mats=[B]); u = z - je + .8
        if k % 3 == 0: [fass((s * (-14 + j * 3.6), 13 + (j % 2) * 3, u), 1.5) for j in range(4)]
        elif k % 3 == 1: [kasten('Regal', (7, 3, .5), .1, ort=(s * -12, 27, u + 3 + j * 3.4), mats=[Hz]) for j in range(4)]; [kasten('Kiste', (rnd.uniform(1.4, 2.4), 2.2, rnd.uniform(1.4, 2.6)), .15, ort=(s * (-15 + j * 1.9 % 7), 26.4, u + 4.4 + (j % 4) * 3.4), mats=[mat('Kiste%d' % (j % 3), [(.30, .10, .05), (.05, .20, .24), (.40, .28, .10)][j % 3], rau=.7)]) for j in range(14)]
        else: ring('Zahn', 4.6, .7, ort=(s * -11, 27, u + 7), mats=[B]); [kasten('ZahnS', (.8, .6, 9), .1, ort=(s * -11, 27, u + 7), dreh=(0, a * math.pi / 3, 0), mats=[B]) for a in range(3)]
    # Kino ganz unten
    zb = zk - 41; kasten('KBo', (104, 26, 2), .2, ort=(0, 19, zb), mats=[mat('KinoBoden', (.050, .014, .020), rau=.6, samt=.3)]); m, st = leuchtregler('EisLeinwand', (1, .90, .70), 3.4); kasten('KLe', (2, 20, 24), .2, ort=(-46, 20, zb + 15), mats=[m]); kugel('KPr', 5, ort=(43, 18, zb + 22), mats=[leuchtmat('EisProj', (1, .84, .55), 12)])
    [kasten('KSe', (2.6, 3, 4.6), .5, ort=(-26 + i * 5.2, 12 + (j * 6), zb + 3.2 + i * .9), mats=[mat('Samt', (.36, .012, .016), rau=.85, samt=1.0, korn=.2, korngroesse=20)]) for i in range(11) for j in range(3)]; strahl('eis', (40, 14, zb + 22), (-44, 14, zb + 15), 3, 11, (1, .84, .6), .5); licht('AREA', (-40, 10, zb + 16), 26000, (1, .80, .55), 18, ziel=(20, 18, zb + 4)); licht('AREA', (30, 9, zb + 30), 9000, (1, .30, .20), 20, ziel=(0, 26, zb + 6))
    licht('SUN', (0, 0, 100), 1.6, (.55, .7, 1), .1, ziel=(40, 120, -20)); return dict(turm=T, boden=zb, kino=zk, leinwand=st)


def kino(leinwand=1.0, projektor=1.0, licht_=1.0, kinder=True):
    """Kino ganz unten. Leinwand bei -Y (y = -34), Projektor hoch bei +Y (y = 34). Reihen 1..8 von vorn. Kinder schauen nach -Y.
    Gibt dict: sitz(reihe, platz), leinwand-Regler, Projektor, plaetze."""
    DUNST.update(farbe=(.050, .022, .045), dichte=.008, start=16); W = mat('KinoWand', (.085, .018, .024), rau=.9, korn=.3, korngroesse=3, fleck=.2); HD = holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75); B = messing(); sitze = {}
    me = sessel_netz(); pl = []
    for r in range(8):
        y = -16 + r * 5.6; z = r * 1.15; kasten('KSt', (52, 5.7, .8 + z), 0, ort=(0, y, z / 2 - .4), mats=[mat('KinoBoden', (.050, .014, .020), rau=.6, samt=.3)])
        for p in range(14): x = -23.4 + p * 3.3 + (3.9 if p > 6 else 0); pl.append((x, y, z, 0)); sitze[r + 1, p + 1] = (x, y, z)
        kasten('KNr', (.9, .1, .4), .04, ort=(-1.2, y - 2.7, z + .3), mats=[B])
    vielfach('Sessel', [me], pl); kasten('Boden', (60, 90, .4), 0, ort=(0, -10, -.25), mats=[mat('KinoBoden', (.050, .014, .020), rau=.6, samt=.3)])
    for s in (-1, 1):
        kasten('KW', (.6, 90, 30), 0, ort=(s * 28, 0, 14), mats=[W])
        for k in range(8): y = -30 + k * 9; kasten('KP', (.9, 1.3, 26), .15, ort=(s * 27.5, y, 13), mats=[HD]); kugel('KL', .6, ort=(s * 26.6, y, 12), skal=(1, 1, 1.5), mats=[leuchtmat('KinoLampe', (1, .36, .16), 5)]); ring('KLr', .7, .1, n=24, ort=(s * 26.6, y, 11.2), dreh=(math.pi / 2, 0, 0), mats=[B]); (k % 2 == 0) and licht('POINT', (s * 25.4, y, 12), 900 * licht_, (1, .30, .14), .8)
    kasten('KH', (57, .6, 30), 0, ort=(0, 42, 14), mats=[W]); kasten('KV', (57, .6, 30), 0, ort=(0, -36, 14), mats=[W]); kasten('KD', (57, 90, .6), 0, ort=(0, 0, 29), mats=[HD])
    m, st = leuchtregler('LeinwandL', (.95, .88, .74), 1.4 * leinwand); lw = kasten('Leinwand', (30, .2, 17), 0, ort=(0, -34.5, 13), mats=[m]); [kasten('LR', g, .2, ort=o, mats=[B]) for g, o in (((32, .8, 1), (0, -34.4, 4)), ((32, .8, 1), (0, -34.4, 22)), ((1, .8, 19), (-15.8, -34.4, 13)), ((1, .8, 19), (15.8, -34.4, 13)))]
    V = mat('KinoVorhang', (.34, .010, .016), rau=.8, samt=1)
    for s in (-1, 1):
        bm = bmesh.new(); G = [[bm.verts.new((s * (16.5 + 9.5 * i / 40), .55 * math.sin(i * 1.15), 2 + 23 * j / 6)) for j in range(7)] for i in range(41)]
        for i in range(40):
            for j in range(6): bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]))
        objekt('KVo', _fertig(bm, 'KVo'), ort=(0, -33.4, 0), mats=[V])
    l = licht('AREA', (0, -32, 13), 5200 * leinwand * licht_, (1, .92, .78), 20, ziel=(0, 0, 4)); pr = GrosseLampe((0, 36, 17), 6.2, 0, hell=projektor, licht_st=3500 * licht_); kasten('PrB', (18, 7, 11), .3, ort=(0, 38, 5), mats=[HD]); return dict(sitze=sitze, leinwand=lambda x: (st(1.4 * x), setattr(l.data, 'energy', 5200 * x * licht_)), lw=lw, lwm=m, projektor=pr)


def wiese(zeit='daemmer', n=9000, r=34):
    """Hügelwiese mit Gras und Blumen."""
    himmel('nacht'); DUNST.update(farbe=(.05, .09, .20), dichte=.008, start=18); rnd = random.Random(4); H = lambda x, y: 1.6 * noise.noise(Vector((x * .05, y * .05, 1))) + .0025 * (x * x + y * y) * .8
    bm = bmesh.new(); k = 70; G = [[bm.verts.new((x, y, H(x, y))) for y in [-60 + 160 * j / k for j in range(k + 1)]] for x in [-80 + 160 * i / k for i in range(k + 1)]]
    for i in range(k):
        for j in range(k): bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]))
    Gm = mat('Wiese', (.018, .060, .030), rau=.95); objekt('Wiese', _fertig(bm, 'Wiese'), mats=[Gm]); bm = bmesh.new()
    for i in range(n):
        x, y = rnd.uniform(-r, r), rnd.uniform(-12, r * 1.3); z = H(x, y); h = rnd.uniform(.7, 1.7); a = rnd.uniform(0, 6.28); dx, dy = rnd.uniform(-.35, .35) + .2, rnd.uniform(-.3, .3); c, s = math.cos(a) * .055, math.sin(a) * .055
        v = [bm.verts.new(p) for p in ((x - c, y - s, z), (x + c, y + s, z), (x + c * .7 + dx * .4, y + s * .7 + dy * .4, z + h * .6), (x - c * .7 + dx * .4, y - s * .7 + dy * .4, z + h * .6), (x + dx, y + dy, z + h))]; bm.faces.new(v[:4]); bm.faces.new((v[3], v[2], v[4]))
    objekt('Gras', _fertig(bm, 'Gras'), mats=[mat('Gras', (.040, .135, .060), rau=.8)]); bm = bmesh.new()
    for i in range(260): x, y = rnd.uniform(-r, r), rnd.uniform(-8, r); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rnd.uniform(.10, .18), matrix=Matrix.Translation((x, y, H(x, y) + rnd.uniform(.9, 1.5))))
    objekt('Blumen', _fertig(bm, 'Bl'), mats=[mat('Blume', (.80, .74, .92), rau=.7)]); return H


def daecher(zeit='nacht'):
    """Dächer von Kap Lumen, eines vorn zum Draufsitzen (First bei y=0, Höhe 0). Turm hinten rechts."""
    himmel(zeit); DUNST.update(farbe=(.020, .038, .11) if zeit == 'nacht' else (.5, .34, .34), dichte=.0016, start=40); D = mat('Dach', (.085, .030, .026), rau=.7, korn=.6, korngroesse=2.2, fleck=.2); D2 = mat('Dach2', (.030, .050, .080), rau=.7, korn=.6, korngroesse=2.2, fleck=.2); rnd = random.Random(9); m, st = leuchtregler('DachFenster', (1, .68, .32), 3.2)

    def dach(x, y, z, b, t, h, M, a=0.):
        e = leer('DachE', ort=(x, y, z)); e.rotation_euler = (0, 0, a); bm = bmesh.new(); v = [bm.verts.new(p) for p in ((-b / 2, -t / 2, -h), (b / 2, -t / 2, -h), (b / 2, t / 2, -h), (-b / 2, t / 2, -h), (-b / 2, 0, 0), (b / 2, 0, 0))]
        for f in ((0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)): bm.faces.new([v[i] for i in f])
        objekt('DachK', _fertig(bm, 'D', False), eltern=e, mats=[M]); kasten('First', (b + .4, .7, .5), .15, eltern=e, mats=[M]); kasten('HausU', (b * .94, t * .9, 14), .2, eltern=e, ort=(0, 0, -h - 7), mats=[mat('HausWand', (.20, .22, .25), rau=.85, korn=.3, korngroesse=1.5)]); kasten('Kam', (1.8, 1.8, 4.5), .15, eltern=e, ort=(b * .3, t * .12, .4), mats=[mat('Ziegel', (.17, .070, .050), rau=.9, korn=.5, korngroesse=4)])
        for i in range(3): kasten('DF', (1.5, .2, 2.0), .1, eltern=e, ort=(-b * .3 + i * b * .3, -t * .45 - .1, -h - 3.2), mats=[m])
        for r in range(1, int(t / 2 / 1.25)):   # Ziegelreihen
            for s in (-1, 1): y_ = s * r * 1.25; kasten('ZR', (b, .16, .10), .02, seg=1, eltern=e, ort=(0, y_, -h * abs(y_) / (t / 2) + .06), mats=[M])
        return e
    dach(0, 0, 0, 24, 16, 6.5, D); pl = []
    for i in range(34):
        x, y = rnd.uniform(-95, 95), rnd.uniform(20, 150); z = -4 - y * .10 + rnd.uniform(-3, 2)
        if all(math.hypot(x - p[0], y - p[1]) > 19 for p in pl) and math.hypot(x - 46, y - 110) > 20: pl.append((x, y, z)); dach(x, y, z, rnd.uniform(14, 20), rnd.uniform(12, 15), rnd.uniform(4.5, 6.5), (D, D2)[i % 2], rnd.choice((0, math.pi / 2, .2)))
    T = leuchtturm((46, 110, -26), 52, 6.5, .35); meer(-32, (.006, .02, .05), 2500); licht('SUN', (0, 0, 100), .5, (.5, .66, 1), .1, ziel=(50, 70, 0)); return dict(turm=T, plaetze=pl, fenster=lambda x: st(3.2 * x))


def hauswand(ort=(0, 0, 0), zeit='hell'):
    """Hauswand mit offenem Fenster (4.6 x 4.6, Unterkante z=1.6) nach -Y, dahinter ein Bad."""
    himmel(zeit); DUNST.update(farbe=(.5, .36, .34), dichte=.004, start=30); P = mat('Putz', (.50, .44, .36), rau=.9, korn=.5, korngroesse=3, fleck=.08); W = mat('Fensterweiss', (.80, .78, .72), rau=.5); K_ = mat('Kachel', (.26, .46, .48), rau=.2, lack=.5)
    for g, o in (((20, .8, 30), (-12.3, 0, 1)), ((20, .8, 30), (12.3, 0, 1)), ((4.7, .78, 10), (0, 0, 11.2)), ((4.7, .78, 15), (0, 0, -5.9))): kasten('HWa', g, 0, ort=o, mats=[P])
    for g, o in (((5, .5, .3), (0, -.3, 6.2)), ((5.4, 1.1, .35), (0, -.5, 1.6)), ((.3, .5, 4.8), (-2.4, -.3, 3.9)), ((.3, .5, 4.8), (2.4, -.3, 3.9))): kasten('HFr', g, .06, ort=o, mats=[W])
    for s in (-1, 1):
        e = leer('Laden', ort=(s * 2.55, -.52, 3.9)); e.rotation_euler = (0, 0, -s * .22); kasten('La', (2.3, .2, 4.6), .05, eltern=e, ort=(s * 1.2, 0, 0), mats=[mat('Laden', (.03, .16, .18), rau=.5)]); [kasten('LaL', (1.7, .16, .22), .05, eltern=e, ort=(s * 1.2, -.10, -1.8 + i * .45), dreh=(.22, 0, 0), mats=[mat('Laden', (.03, .16, .18), rau=.5)]) for i in range(9)]
    kasten('Bad', (10, .3, 10), 0, ort=(0, 6, 4), mats=[K_]); kasten('Bad', (.3, 6, 10), 0, ort=(-4, 3, 4), mats=[K_]); kasten('Bad', (.3, 6, 10), 0, ort=(4, 3, 4), mats=[K_]); kasten('BadB', (10, 6, .3), 0, ort=(0, 3, -.1), mats=[K_]); licht('POINT', (0, 3.4, 7.6), 240, (1, .84, .62), .5); ring('Spiegel', 1.1, .12, ort=(2.1, 5.7, 5), mats=[messing()])
    kasten('Blumenk', (3.8, .9, .8), .1, ort=(0, -.9, 1.35), mats=[holz()]); rnd = random.Random(3)
    for i in range(26): kugel('Blu', rnd.uniform(.12, .2), ort=(rnd.uniform(-1.7, 1.7), -.95 + rnd.uniform(-.25, .25), 1.9 + rnd.uniform(0, .5)), n=10, mats=[mat('Bluete%d' % (i % 3), [(.85, .12, .08), (.95, .60, .10), (.10, .35, .12)][i % 3], rau=.7)])


def festmeile(zeit='hell'):
    """Buden am Hafen, Gasse entlang Y, Girlanden darüber."""
    himmel(zeit); DUNST.update(farbe=(.52, .36, .36), dichte=.005, start=24); kasten('Platz', (90, 110, .4), 0, ort=(0, 20, -.2), mats=[mat('FestBoden', (.20, .17, .16), rau=.55, korn=.4, korngroesse=1.5, fleck=.2)]); rnd = random.Random(2); F = [(.62, .07, .05), (.03, .24, .28), (.90, .50, .06), (.36, .10, .34)]
    for s in (-1, 1):
        for k in range(6):
            e = leer('Bude', ort=(s * 11, -2 + k * 10, 0)); e.rotation_euler = (0, 0, -s * math.pi / 2 * -1 if False else (math.pi / 2 if s > 0 else -math.pi / 2) * -1); kasten('BuT', (8, 3, 3.2), .1, eltern=e, ort=(0, 0, 1.6), mats=[holz()]); kasten('BuW', (8, .3, 8), .05, eltern=e, ort=(0, 3.2, 4), mats=[holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75)]); [kasten('BuP', (.3, .3, 8.4), .05, eltern=e, ort=(x, -1.4, 4.2), mats=[holz()]) for x in (-3.8, 3.8)]
            for i in range(8): kasten('BuM', (1.06, 5.6, .16), .03, eltern=e, ort=(-3.7 + i * 1.06, .3, 8.6), dreh=(-.28 * -1, 0, 0), mats=[mat('Markise%d' % ((k + (s > 0)) % 4), F[(k + (s > 0)) % 4], rau=.8) if i % 2 else mat('MarkiseW', (.84, .80, .72), rau=.8)])
            for i in range(5): kugel('BuWa', rnd.uniform(.3, .5), eltern=e, ort=(-3 + i * 1.5, -.3, 3.6), n=14, mats=[mat('Ware%d' % rnd.randrange(4), F[rnd.randrange(4)], rau=.5)])
            kugel('BuL', .32, eltern=e, ort=(0, -.6, 7.4), n=14, mats=[leuchtmat('Budenlampe', (1, .72, .36), 12)]); (k < 4) and licht('POINT', (s * 9.6, -2 + k * 10, 7), 900, (1, .70, .38), .5)
    bm = bmesh.new()
    for k in range(12):
        for i in range(13): x = -9 + i * 1.5; bmesh.ops.create_icosphere(bm, subdivisions=1, radius=.16, matrix=Matrix.Translation((x, -6 + k * 5, 11.5 - 2.2 * (1 - (x / 9) ** 2))))
    objekt('Lichterkette', _fertig(bm, 'LK'), mats=[leuchtmat('Girlande', (1, .74, .38), 12)]); leuchtturm((22, 105, -4), 66, 7.5, .6); licht('AREA', (-10, -20, 26), 4200, (.95, .74, .80), 18, ziel=(0, 6, 2)); licht('AREA', (14, 40, 30), 5000, (1, .72, .46), 16, ziel=(0, 8, 2))


def strassenband(zeit='sonne'):
    """Klippenstraße für den Bus: Straße entlang Y, Meer links, Fels rechts, ferner Turm."""
    himmel(zeit); DUNST.update(farbe=(.85, .46, .32) if zeit == 'sonne' else (.07, .10, .15), dichte=.0022, start=50); kasten('Str', (12, 500, 1), 0, ort=(0, 120, -.5), mats=[mat('Asphalt', (.055, .058, .065), rau=.7, korn=.4, korngroesse=5)]); [kasten('StrL', (.3, 5, .04), 0, ort=(0, -40 + k * 11, .03), mats=[mat('StrLinie', (.75, .70, .58), rau=.8)]) for k in range(30)]
    for k in range(40): kasten('Lpf', (.5, .5, 1.8), .08, ort=(-7, -60 + k * 8, .9), mats=[mat('BusStreif', (.85, .82, .74), rau=.3)])
    kasten('Lpl', (.25, 320, .5), .05, ort=(-7, 100, 1.5), mats=[eisen()]); bm = bmesh.new(); G = []
    for i in range(70):
        y = -70 + i * 6; G.append([bm.verts.new((7 + j * 5 + 2.5 * noise.noise(Vector((j * .4, i * .3, 1))), y, -1 + j * 6.5 + 4 * noise.noise(Vector((j * .5, i * .35, 5))) * min(1, j))) for j in range(8)])
    for A, C in zip(G, G[1:]):
        for j in range(7): bm.faces.new((A[j], A[j + 1], C[j + 1], C[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); objekt('Hang', _fertig(bm, 'H'), mats=[fels_mat()]); bm = bmesh.new(); G = []
    for i in range(90):
        y = -80 + i * 6; G.append([bm.verts.new((-7.4 - j * 2.2 - 3.0 * noise.noise(Vector((j * .45, i * .3, 8))) * min(1, j * .5), y, -.3 - j * 6.2 + 1.5 * noise.noise(Vector((j * .5, i * .35, 2))) * min(1, j))) for j in range(8)])
    for A, C in zip(G, G[1:]):
        for j in range(7): bm.faces.new((A[j], C[j], C[j + 1], A[j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); objekt('Klippe', _fertig(bm, 'Kl'), mats=[fels_mat()]); meer(-38, (.05, .065, .09) if zeit == 'sonne' else (.02, .035, .05), 3000, mitte=(-1480, 200)); T = leuchtturm((-60, 300, -30), 60, 7, .8); licht('SUN', (0, 0, 100), 2.6 if zeit == 'sonne' else .6, (1, .62, .36) if zeit == 'sonne' else (.6, .7, 1), .03, ziel=(90, 60, 30)); return T


def strand_fels(): pass
