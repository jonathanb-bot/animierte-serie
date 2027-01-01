"""Monster, Skelettkönig Malzar, kleine Dungeon-Monster und die Götter auf den Thronen."""
import math, random
import bpy, bmesh
from mathutils import Vector, Matrix
from .basis import *
from .basis import _fertig, Knoten
from .figur import Figur, hand, stoffbahn, verdicken, kapuze_auf, _ecke
pi, S, C = math.pi, math.sin, math.cos


def lavafels(name='Lavafels', grund=(.014, .010, .016), hell=(.050, .034, .044), glut=(1, .05, .008), st=1.7, gr=.55):
    """Dunkler Fels, in dessen Rissen es glüht. Gibt (Material, setze(glut)) zurück."""
    q = Knoten(name); tc = q.neu('ShaderNodeTexCoord').outputs['Object']; no = q.neu('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = gr * 2.2; no.inputs['Detail'].default_value = 6; q.L(tc, no.inputs['Vector'])
    mi = q.neu('ShaderNodeMix'); mi.data_type = 'VECTOR'; mi.inputs[0].default_value = .22; q.L(tc, mi.inputs[4]); q.L(no.outputs['Color'], mi.inputs[5]); vo = q.neu('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = gr; q.L(mi.outputs[1], vo.inputs['Vector'])
    g, setze = q.regler('glut', 1.); b = q.neu('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value = .72; q.L(q.rampe(no.outputs[0], [(.3, grund), (.7, hell)]), b.inputs['Base Color']); b.inputs['Emission Color'].default_value = (*glut, 1)
    riss = q.M('POWER', q.M('SUBTRACT', 1, q.M('MULTIPLY', vo.outputs[0], 13.), klemme=True), 2.); riss = q.M('MULTIPLY', riss, q.M('MULTIPLY', q.M('SUBTRACT', no.outputs[0], .52), 7., klemme=True)); q.L(q.M('MULTIPLY', q.M('MULTIPLY', riss, st), g), b.inputs['Emission Strength'])
    bu = q.neu('ShaderNodeBump'); bu.inputs['Strength'].default_value = .8; bu.inputs['Distance'].default_value = .12; q.L(q.M('ADD', no.outputs[0], q.M('MULTIPLY', q.M('MINIMUM', vo.outputs[0], .12), 5.)), bu.inputs['Height']); q.L(bu.outputs[0], b.inputs['Normal']); schluss(q.m, b.outputs[0]); return q.m, setze


def brocken(name, groesse, rund=.35, saat=1, wild=.10, **kw):
    """Gerundeter Quader mit unregelmäßiger Felsoberfläche."""
    from mathutils import noise
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=groesse, verts=bm.verts); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(groesse) * rund, segments=3, profile=.5, affect='EDGES'); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=2, use_grid_fill=True); k = wild * min(groesse)
    for v in bm.verts: v.co += v.co.normalized() * k * (noise.noise(v.co * 1.1 + Vector((saat * 3.1, 0, 0))) * 1.6 + noise.noise(v.co * 2.7 + Vector((0, saat * 1.7, 0))) * .6)
    return objekt(name, _fertig(bm, name), **kw)


def horn(eltern, punkte, dicke, m, n=10):
    """Gebogenes, spitz zulaufendes Horn durch drei Punkte."""
    a, b, c = (Vector(p) for p in punkte); cu = bpy.data.curves.new('Horn', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = dicke; cu.bevel_resolution = 4; s = cu.splines.new('POLY'); s.points.add(n)
    for i in range(n + 1): t = i / n; p = a * (1 - t) ** 2 + b * 2 * t * (1 - t) + c * t * t; s.points[i].co = (*p, 1); s.points[i].radius = max(.02, 1 - t ** 1.3)
    return objekt('Horn', cu, eltern=eltern, mats=[m])


class Monster:
    """Das sechsäugige Ungeheuer. Blick nach -Y, Höhe ca. 11 (für die Stadt m.wurzel.scale = (4.5,)*3 → 50 Einheiten, Figuren sind 5,6).
    m.pose(t, kopf=(rx, ry, rz), maul=0..1, augen=1, blinzel=0, rumpf=(..), armR=(..), armL=(..), ellR=, ellL=, huefte=(..), atem=1)
    armR/armL wie bei Figur: negatives x = nach vorn/oben. Maul-Ort: m.maulort()."""
    def __init__(s, gr=1.0, glut=1.7):
        s.wurzel = leer('Monster'); s.wurzel.scale = (gr,) * 3; M, s.glut = lavafels('MonsterFels', st=glut); H = mat('MonsterHorn', (.022, .018, .022), rau=.35, korn=.5, korngroesse=5); Z = mat('MonsterZahn', (.62, .54, .42), rau=.35); MA = leuchtmat('MonsterMaul', (1, .12, .015), 1.6); s.fels = M
        s.huefte = leer('MH', s.wurzel, (0, 0, 4.1)); s.rumpf = leer('MR', s.huefte); brocken('MBecken', (3.3, 2.5, 1.9), eltern=s.huefte, ort=(0, .1, .0), saat=1, mats=[M]); brocken('MBauch', (3.5, 2.6, 2.3), eltern=s.rumpf, ort=(0, .1, 1.3), saat=2, mats=[M]); brocken('MBrust', (5.5, 3.5, 2.9), .30, eltern=s.rumpf, ort=(0, .15, 3.1), saat=3, mats=[M])
        for x in (-1, 1): brocken('MBrustP', (2.3, .9, 1.7), .35, eltern=s.rumpf, ort=(x * 1.2, -1.55, 3.3), dreh=(.15, 0, x * .12), saat=4, mats=[M])
        for i in range(5): horn(s.rumpf, [(0, 1.4, 1.2 + i * .75), (0, 2.3, 1.7 + i * .75), (0, 2.9 + .3 * S(i * .8), 2.6 + i * .78)], .34, H)
        s.kopf = leer('MK', s.rumpf, (0, -1.35, 4.35)); brocken('MSchaedel', (2.9, 2.9, 1.65), .32, 5, .07, eltern=s.kopf, ort=(0, -.55, .55), mats=[M]); brocken('MSchnauze', (2.1, 1.5, .95), .3, 6, .06, eltern=s.kopf, ort=(0, -2.0, .30), mats=[M]); brocken('MBraue', (3.0, .8, .55), .35, 7, .1, eltern=s.kopf, ort=(0, -1.55, 1.30), dreh=(.2, 0, 0), mats=[M])
        s.kiefer = leer('MKi', s.kopf, (0, -.15, -.10)); brocken('MKiefer', (2.25, 2.7, .75), .32, 8, .07, eltern=s.kiefer, ort=(0, -1.25, -.40), mats=[M]); s.schlund = kugel('MSchlund', .80, eltern=s.kopf, ort=(0, -1.25, -.12), skal=(1.05, 1.4, .36), mats=[MA])
        rnd = random.Random(2)
        for i in range(9):
            w = -1.25 + 2.5 * i / 8; x, y = S(w) * .95, -1.35 - C(w) * 1.25; l = rnd.uniform(.38, .72); walze('MZo', .13, l, r2=.01, n=8, eltern=s.kopf, ort=(x, y, .00 - l / 2 + .06), dreh=(pi, 0, 0), mats=[Z]); walze('MZu', .12, l * .8, r2=.01, n=8, eltern=s.kiefer, ort=(x * .98, y + .22, -.02 + l * .3), mats=[Z])
        s.am, s.augenhell = leuchtregler('MonsterAuge', (1, .26, .01), 2.6); s.augen = []
        for i, (x, y, z, r) in enumerate(((.62, -2.00, .86, .25), (1.02, -1.72, 1.02, .20), (1.33, -1.20, 1.00, .16))):
            for v in (-1, 1): a = kugel('MAuge', r, eltern=s.kopf, ort=(v * x, y, z), skal=(1, .8, .62), n=18, mats=[s.am]); a.rotation_euler = (0, v * .32, 0); kugel('MPup', r * .36, eltern=a, ort=(0, -r * .68, 0), skal=(.38, .5, 1.5), n=10, mats=[mat('MPup', (.0, .0, .0))]); s.augen.append(a)
        for v in (-1, 1): horn(s.kopf, [(v * 1.15, -.35, 1.15), (v * 2.5, .1, 1.6), (v * 2.35, -1.3, 3.0)], .38, H); horn(s.kopf, [(v * .55, .0, 1.25), (v * .95, .9, 2.1), (v * 1.0, 1.0, 3.1)], .26, H); horn(s.kiefer, [(v * .95, -1.6, -.5), (v * 1.35, -2.1, -.9), (v * 1.15, -2.9, -.8)], .15, H)
        s.licht = licht('POINT', (0, -2.9, .9), 60 * gr ** 2, (1, .18, .05), .5 * gr, eltern=s.kopf); s.le = s.licht.data.energy; s.arm, s.unterarm, s.bein, s.knie = {}, {}, {}, {}
        for n, x in (('R', -1), ('L', 1)):
            a = leer('MA' + n, s.rumpf, (x * 2.9, 0, 3.7)); s.arm[n] = a; brocken('MSchulter', (2.3, 2.3, 2.0), .38, 9 + x, .12, eltern=a, ort=(x * .35, 0, .1), mats=[M]); brocken('MOberarm', (1.5, 1.5, 2.6), .35, 11 + x, eltern=a, ort=(x * .45, 0, -1.55), mats=[M])
            for i in range(3): horn(a, [(x * (.3 + .35 * i), .1, .8), (x * (.7 + .5 * i), .2, 1.6 - .2 * i), (x * (.9 + .75 * i), -.1, 2.3 - .5 * i)], .26, H)
            u = leer('MU' + n, a, (x * .45, 0, -2.75)); s.unterarm[n] = u; brocken('MUnterarm', (1.9, 1.9, 2.6), .35, 13 + x, eltern=u, ort=(0, -.05, -1.1), mats=[M]); brocken('MPranke', (1.8, 1.5, 1.0), .35, 15 + x, eltern=u, ort=(0, -.15, -2.65), mats=[M]); horn(u, [(x * .5, .8, -.3), (x * .7, 1.5, -.2), (x * .8, 1.9, .7)], .22, H)
            for i in range(4): xx = -.66 + i * .44; brocken('MFinger', (.42, .46, .9), .35, 20 + i, eltern=u, ort=(xx, -.30, -3.35), dreh=(-.25, 0, 0), mats=[M]); horn(u, [(xx, -.38, -3.7), (xx, -.65, -4.2), (xx, -1.15, -4.45)], .17, H)
            b = leer('MB' + n, s.huefte, (x * 1.15, .1, -.3)); s.bein[n] = b; brocken('MSchenkel', (1.7, 1.9, 2.1), .35, 17 + x, eltern=b, ort=(x * .2, 0, -.9), mats=[M]); k = leer('MKn' + n, b, (x * .25, 0, -1.9)); s.knie[n] = k; brocken('MWade', (1.5, 1.6, 1.9), .35, 19 + x, eltern=k, ort=(0, .1, -.9), mats=[M]); brocken('MFuss', (1.9, 2.5, .8), .35, 21 + x, eltern=k, ort=(0, -.45, -1.5), mats=[M])
            for i in range(3): horn(k, [(-.55 + .55 * i, -1.5, -1.5), (-.55 + .55 * i, -2.0, -1.35), (-.55 + .55 * i, -2.35, -1.75)], .2, H)
        s.pose(0)

    def pose(s, t, kopf=(0, 0, 0), maul=.08, augen=1., blinzel=0., rumpf=(.10, 0, 0), armR=(-.25, .22, .15), armL=(-.25, -.22, -.15), ellR=.55, ellL=.55, huefte=(0, 0, 0), atem=1., ort=None, drehung=None):
        q = atem * S(t * 1.5); s.huefte.location = (huefte[0], huefte[1], 4.1 + huefte[2] + .04 * q); s.rumpf.rotation_euler = (rumpf[0] + .018 * q, rumpf[1], rumpf[2]); s.rumpf.scale = (1 + .010 * q, 1 + .022 * q, 1); s.kopf.rotation_euler = (kopf[0] - .02 * q, kopf[1], kopf[2]); s.kiefer.rotation_euler = (maul * .85, 0, 0); s.schlund.scale = (1, 1, .5 + 1.6 * maul)
        for n, a, e in (('R', armR, ellR), ('L', armL, ellL)): s.arm[n].rotation_euler = (a[0] + .03 * q, a[1], a[2]); s.unterarm[n].rotation_euler = (-e, 0, 0)
        s.augenhell(2.6 * augen); s.licht.data.energy = s.le * augen * (1 + 2.5 * maul)
        for a in s.augen: a.scale = (1, 1, max(.05, 1 - blinzel))
        if ort is not None: s.wurzel.location = ort
        if drehung is not None: s.wurzel.rotation_euler = (0, 0, drehung)

    def maulort(s):
        M = s.kopf.matrix_basis.copy(); o = s.kopf
        while o.parent: o = o.parent; M = o.matrix_basis @ M
        return M @ Vector((0, -2.6, -.15))


# ------------------------------------------------------------ Malzar
def schwertnetz(name='Schwert', lang=4.2, breit=.34, stahl=None, griff=None, gold=None):
    """Ein Schwert als einzelnes Netz: Spitze nach -Z bei z = 0, Griff oben (z = lang … lang+1.1)."""
    stahl = stahl or mat('SchwertStahl', (.020, .018, .026), rau=.28, metall=.95); griff = griff or mat('SchwertGriff', (.05, .03, .025), rau=.8); gold = gold or mat('SchwertGold', (.50, .34, .14), rau=.35, metall=1); bm = bmesh.new(); b, d = breit / 2, breit * .16; Q = []
    for z, f in ((lang, 1), (lang * .22, .92)): Q.append([bm.verts.new((x * f, y * f, z)) for x, y in ((-b, 0), (0, -d), (b, 0), (0, d))])
    sp = bm.verts.new((0, 0, 0)); bm.faces.new(Q[0])
    for i in range(4): bm.faces.new((Q[0][i], Q[1][i], Q[1][(i + 1) % 4], Q[0][(i + 1) % 4])); bm.faces.new((Q[1][i], sp, Q[1][(i + 1) % 4]))
    def teil(M, g, mi): n0 = len(bm.faces); bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation(M) @ Matrix.Diagonal((*g, 1))); bm.faces.ensure_lookup_table(); [setattr(f, 'material_index', mi) for f in bm.faces[n0:]]
    teil((0, 0, lang + .07), (breit * 3.4, breit * .55, .15), 1); teil((0, 0, lang + .55), (breit * .36, breit * .36, .85), 2); teil((0, 0, lang + 1.05), (breit * .62, breit * .5, .20), 1); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = _fertig(bm, name, False); [me.materials.append(m) for m in (stahl, gold, griff)]; return me


class Koenigsschwert:
    """Malzars gewaltiges schwarzes Schwert mit glühenden Runen. Ursprung = Griffmitte, Klinge zeigt nach -Y (so liegt es in der Faust).
    k.bruch(u): u Sekunden nach dem Zerbrechen (None = ganz). In Malzars Hand: halte(m, 'R', k.wurzel)."""
    def __init__(s, lang=5.0, breit=.85, eltern=None, n=150):
        s.wurzel = leer('KSchwert', eltern); s.e = leer('KSi', s.wurzel); s.e.rotation_euler = (pi / 2, 0, 0); s.lang = lang; St = mat('KKlinge', (.006, .005, .010), rau=.22, metall=.9, lack=.4); Sc = mat('KSchneide', (.34, .32, .42), rau=.18, metall=1); G = mat('KGold', (.85, .50, .13), rau=.28, metall=1); R, s.runen = leuchtregler('KRunen', (.50, .06, 1.0), 2.2); z0 = .95; s.klinge = []; b = breit / 2
        # Klinge läuft in lokal +Z (nach dem Drehen -Y)
        P = [(-b * .8, z0), (b * .8, z0), (b, z0 + .9), (b * .74, z0 + lang * .70), (0, z0 + lang), (-b * .74, z0 + lang * .70), (-b, z0 + .9)]; k = flaeche('KK', P, .16, eltern=s.e, ort=(0, -.08, 0), mats=[St]); be = k.modifiers.new('b', 'BEVEL'); be.width = .05; be.segments = 2; s.klinge.append(k); s.klinge.append(flaeche('KR', [(x * 1.07, z0 + (z - z0) * 1.012) for x, z in P], .05, eltern=s.e, ort=(0, -.025, 0), mats=[Sc]))
        for i in range(7):
            z = z0 + .8 + i * .50
            for v in (-1, 1): s.klinge.append(flaeche('KRune', [(-.10, 0), (.0, .16), (.10, 0), (.03, .02), (.03, -.18), (-.03, -.18), (-.03, .02)] if i % 2 else [(-.10, -.12), (.10, .0), (-.10, .14), (-.02, 0)], .01, eltern=s.e, ort=(0, v * .088, z), mats=[R]))
        s.griff = [kasten('KPar', (1.9, .26, .24), .08, eltern=s.e, ort=(0, 0, z0 - .08), mats=[G]), walze('KGr', .095, 1.5, n=14, eltern=s.e, ort=(0, 0, .12), mats=[mat('KLeder', (.03, .012, .014), rau=.8, korn=.6, korngroesse=12)]), kugel('KKn', .17, eltern=s.e, ort=(0, 0, -.68), n=16, mats=[G]), kugel('KStein', .15, eltern=s.e, ort=(0, -.13, z0 - .08), n=14, mats=[R])]
        for v in (-1, 1): s.griff.append(horn(s.e, [(v * .8, 0, z0 - .08), (v * 1.25, 0, z0 - .02), (v * 1.25, 0, z0 + .42)], .10, G))
        rnd = random.Random(8); s.st = []
        for i in range(n): z = z0 + lang * rnd.random() ** 1.1; w = b * (1 - .8 * max(0, (z - z0) / lang - .5)); g = rnd.uniform(.07, .26); o = flaeche('KSp', [(rnd.uniform(-.5, 0) * g, -g * .7), (g * .5, -g * .2), (rnd.uniform(-.1, .3) * g, g)], .035, eltern=s.e, mats=[rnd.choice((St, Sc, St, R))]); s.st.append((o, Vector((rnd.uniform(-w, w), 0, z)), Vector((rnd.gauss(0, 2.4), rnd.gauss(0, 2.4), rnd.gauss(.6, 2.0))), Vector([rnd.uniform(-8, 8) for _ in range(3)])))
        s.bruch(None)

    def bruch(s, u=None, schwer=(0, 0, 0)):
        ganz = u is None or u < 0
        for o in s.klinge: o.hide_render = not ganz
        for o, p, v, w in s.st:
            o.hide_render = ganz or u > 3.2
            if not ganz: br = (1 - math.exp(-1.8 * u)) / 1.8; o.location = p + v * br * 1.6 + Vector(schwer) * u * u * .5; o.rotation_euler = w * br; o.scale = (max(.001, 1 - weich(u, 2.0, 3.2)),) * 3


class Malzar(Figur):
    """Skelettkönig. Gleiche Gelenke und Maße wie Figur (greif, schau, rel, Haltungen funktionieren), gr = 2.5 macht ihn 4 m groß (14 Einheiten).
    m.mimik(augen=1.0, maul=0..1) – augen ist die Glut der Augen (0 aus, 1 normal, 2 zornig). m.krone_bruch(u) lässt die Krone zerspringen. m.umhang(t, wind)."""
    def __init__(s, gr=2.5, krone=True):
        s.name = 'Malzar'; r = leer('Malzar'); s.wurzel = r; r.scale = (gr,) * 3; s.gr = gr; s.licht = None; s.rock = None; K = mat('Knochen', (.62, .54, .40), rau=.55, korn=.35, korngroesse=9, fleck=.35); KD = mat('KnochenDunkel', (.20, .155, .11), rau=.7, korn=.4, korngroesse=8); SW = mat('MRuestung', (.016, .014, .022), rau=.32, metall=.85, korn=.15, korngroesse=14); G = mat('MGold', (.90, .52, .13), rau=.26, metall=1, korn=.1, korngroesse=18); DU = mat('MDunkel', (.0015, .001, .002), rau=.9); T = mat('MTuch', (.055, .004, .022), rau=.9, samt=.5, korn=.2); TI = mat('MTuchI', (.012, .004, .016), rau=.95); s.stoffmat = T; s.hautmat = K; s.mat_gold = G
        s.huefte = leer('Huefte', r, (0, 0, 2.0)); s.rumpf = leer('Rumpf', s.huefte); s.kopf = leer('Kopf', s.rumpf, (0, 0, 2.0))
        # Kopf
        kasten('Schaedel', (1.20, 1.14, .92), .30, seg=6, eltern=s.kopf, ort=(0, .03, .86), mats=[K]); kasten('Wangen', (.94, .74, .46), .14, eltern=s.kopf, ort=(0, -.14, .40), mats=[K]); 
        for v in (-1, 1):
            kugel('Hoehle', .205, eltern=s.kopf, ort=(v * .275, -.475, .74), skal=(1.05, .62, .95), n=22, mats=[DU]); b = kasten('Brauenbein', (.50, .20, .15), .06, eltern=s.kopf, ort=(v * .27, -.53, .965), dreh=(0, -v * .26, 0), mats=[K]); kasten('Jochbein', (.26, .30, .14), .06, eltern=s.kopf, ort=(v * .46, -.40, .50), dreh=(0, -v * .35, 0), mats=[K]); kugel('Schlaefe', .17, eltern=s.kopf, ort=(v * .60, -.05, .72), skal=(.30, 1.2, 1), n=16, mats=[KD])
        flaeche('Nase', [(-.10, .0), (.0, .20), (.10, .0), (.03, .04), (0, -.01), (-.03, .04)], .05, eltern=s.kopf, ort=(0, -.535, .47), mats=[DU]); kasten('MundDunkel', (.74, .5, .24), .05, eltern=s.kopf, ort=(0, -.14, .17), mats=[DU])
        for i in range(7): x = -.33 + .11 * i; kasten('ZahnO', (.092, .09, .15), .025, eltern=s.kopf, ort=(x, -.47 + .10 * abs(i - 3) ** 1.6 / 6, .165), mats=[K])
        s.kiefer = leer('Kiefer', s.kopf, (0, .15, .30)); kasten('KieferK', (.84, .80, .22), .09, eltern=s.kiefer, ort=(0, -.30, -.34), mats=[K]); kasten('Kinn', (.44, .22, .24), .08, eltern=s.kiefer, ort=(0, -.62, -.38), mats=[K]); [kasten('KAst', (.13, .30, .46), .05, eltern=s.kiefer, ort=(v * .42, -.05, -.14), mats=[K]) for v in (-1, 1)]
        for i in range(6): x = -.26 + .104 * i; kasten('ZahnU', (.086, .08, .13), .022, eltern=s.kiefer, ort=(x, -.60 + .08 * abs(i - 2.5) ** 1.6 / 5, -.20), mats=[K])
        am, s._auge = leuchtregler('MalzarAuge', (1, .03, .01), 2.6); s.augen = [kugel('MaAuge', .078, eltern=s.kopf, ort=(v * .275, -.575, .73), n=16, mats=[am]) for v in (-1, 1)]; s.al = licht('POINT', (0, -.95, .72), 1.6 * gr ** 2, (1, .10, .04), .15 * gr, eltern=s.kopf); s.ale = s.al.data.energy
        # Krone aus sieben Teilen
        s.krone = leer('Krone', s.kopf, (0, .03, 1.22)); s.kt = []; ST = leuchtmat('KronStein', (1, .03, .02), 1.3)
        if krone:
            for i in range(7):
                w = 2 * pi * i / 7; e = leer('KrT', s.krone); e.rotation_euler = (0, 0, w); n = 6; R0 = .66
                for z, d in ((0, .052), (.20, .036)): rohr('KrB', [(S(a) * R0, -C(a) * R0, z) for a in [(-.5 + j / n) * 2 * pi / 7 * 1.02 for j in range(n + 1)]], d, eltern=e, mats=[G])
                o = stoffbahn('KrP', lambda u, v: Vector((S((u - .5) * 2 * pi / 7 * 1.02) * R0, -C((u - .5) * 2 * pi / 7 * 1.02) * R0, v * .20)), 5, 1, [G, G, G], e); verdicken(o, .05)
                h = .62 if i % 2 == 0 else .42; p = flaeche('KrZ', [(-.17, .0), (.17, .0), (.09, h * .45), (.0, h), (-.09, h * .45)], .05, eltern=e, ort=(0, -R0 - .02, .20), dreh=(.12, 0, 0), mats=[G]); kugel('KrK', .050, eltern=e, ort=(0, -R0 - .06, .22 + h), n=12, mats=[G]); kugel('KrS', .070, eltern=e, ort=(0, -R0 - .045, .12), skal=(1, .6, 1.2), n=12, mats=[ST]); s.kt.append((e, w))
        # Brustkorb, Wirbelsäule, Becken
        walze('BrustDunkel', .48, 1.2, n=20, eltern=s.rumpf, ort=(0, .06, 1.28), mats=[DU]); [kasten('Wirbel', (.34, .36, .15), .05, eltern=s.rumpf, ort=(0, .12, .08 + i * .215), mats=[K]) for i in range(9)]
        for i, (z, b, t_) in enumerate(((1.72, .78, .46), (1.48, .86, .52), (1.24, .86, .54), (1.00, .78, .50), (.78, .64, .44))):
            for v in (-1, 1): rohr('Rippe', [(v * b * S(a), .10 - t_ * C(a) * 1.05, z - .16 * (1 - abs(a - pi / 2) / (pi / 2)) - .04 * C(a)) for a in [.16 + (pi - .32) * j / 9 for j in range(10)]], .062, eltern=s.rumpf, mats=[K])
        kasten('Brustbein', (.20, .12, .95), .05, eltern=s.rumpf, ort=(0, -.43, 1.36), mats=[K]); kasten('Becken', (1.30, .74, .40), .15, eltern=s.rumpf, ort=(0, .02, -.02), mats=[KD]); kasten('MGuertel', (1.62, .96, .22), .07, eltern=s.rumpf, ort=(0, .02, .16), mats=[G]); kugel('MSchnalle', .19, eltern=s.rumpf, ort=(0, -.50, .16), skal=(1, .5, 1), mats=[ST])
        s.schurz = [stoffbahn('Schurz', lambda u, v, y=y, v_=v_: Vector(((u - .5) * (.78 + .25 * v), y + v_ * (.10 + .30 * v) + .05 * S(u * 9), -v * (1.9 - .30 * abs(S(u * 11))))), 16, 6, [T, TI, G], s.rumpf, drehen=v_ < 0) for y, v_ in ((-.48, -1), (.52, 1))]; [(verdicken(o, .03), setattr(o, 'location', (0, 0, .10))) for o in s.schurz]
        # Kragen und Umhang
        for v in (-1, 1): horn(s.rumpf, [(v * .55, .30, 1.85), (v * 1.1, .55, 2.3), (v * .98, .70, 3.25)], .13, SW)
        s.um = stoffbahn('Umhang', lambda u, v: Vector(((u - .5) * (2.3 + 2.1 * v), .50 + .34 * (1 - (2 * u - 1) ** 2) + .75 * v + .13 * S(u * 21) * v, 1.92 - v * (3.75 - .55 * abs(S(u * 17.3)) * (v > .8)))), 40, 12, [T, TI, G], s.rumpf, drehen=True); s.um.shape_key_add(name='Basis'); co = [q.co.copy() for q in s.um.data.vertices]
        for nm, fn in {'welle1': lambda u, v: Vector((.10 * S(u * 9), .42 * S(u * 13 + 1), 0)) * v * v, 'welle2': lambda u, v: Vector((.10 * C(u * 8), .42 * C(u * 11), 0)) * v * v, 'wind': lambda u, v: Vector((0, 2.9 * v ** 1.5, 1.5 * v ** 2)), 'weit': lambda u, v: Vector(((u - .5) * 3.4 * v, .3 * v, .25 * v))}.items():
            k = s.um.shape_key_add(name=nm); k.value = 0
            for i in range(41):
                for j in range(13): idx = i * 13 + j; k.data[idx].co = co[idx] + fn(i / 40, j / 12)
        verdicken(s.um, .05)
        s.arm, s.unterarm, s.haende, s.bein, s.knie = {}, {}, {}, {}, {}
        for n, x in (('R', -1), ('L', 1)):
            a = leer('Arm' + n, s.rumpf, (x * 1.30, 0, 1.72)); s.arm[n] = a; kugel('Gelenk', .24, eltern=a, ort=(x * .08, 0, 0), mats=[K]); walze('Oberarm', .14, .86, r2=.11, n=14, eltern=a, ort=(x * .10, 0, -.46), mats=[K])
            for i in range(3): kasten('SP', (1.15 - .15 * i, 1.14 - .1 * i, .34), .14, eltern=a, ort=(x * (.06 + .10 * i), 0, .36 - .24 * i), dreh=(0, x * (.25 + .22 * i), 0), mats=[SW]); rohr('SPG', [(x * (.06 + .10 * i) + _ecke(w, .575 - .075 * i, .57 - .05 * i, .5).x * C(.25 + .22 * i), _ecke(w, 1, .57 - .05 * i, .5).y, .22 - .24 * i - x * _ecke(w, .575 - .075 * i, 1, .5).x * S(.25 + .22 * i)) for w in [2 * pi * j / 20 for j in range(21)]], .032, eltern=a, mats=[G])
            for i in range(2): horn(a, [(x * (.15 + .3 * i), .05, .45), (x * (.45 + .4 * i), .1, .95 - .15 * i), (x * (.55 + .6 * i), -.05, 1.45 - .4 * i)], .12, SW)
            u = leer('Unterarm' + n, a, (x * .10, 0, -.92)); s.unterarm[n] = u; kugel('Ell', .17, eltern=u, mats=[K]); walze('Elle', .085, .9, n=12, eltern=u, ort=(-.09, 0, -.42), mats=[K]); walze('Speiche', .085, .9, n=12, eltern=u, ort=(.09, 0, -.42), mats=[K]); walze('Armschiene', .33, .50, r2=.27, n=8, eltern=u, ort=(0, 0, -.44), dreh=(pi, 0, 0), mats=[SW])
            for z in (-.20, -.68): ring('ASG', .33 if z > -.5 else .28, .03, n=24, eltern=u, ort=(0, 0, z), dreh=(pi / 2, 0, 0), mats=[G])
            h = leer('Handgelenk', u, (0, 0, -.68)); h.scale = (.86, .86, 1.02); s.haende[n] = hand(h, x, K)
            b = leer('Bein' + n, s.huefte, (x * .50, 0, 0)); s.bein[n] = b; walze('Oberschenkel', .17, .95, n=14, eltern=b, ort=(0, 0, -.48), mats=[K]); k = leer('Knie' + n, b, (0, 0, -.98)); s.knie[n] = k; kugel('KnieK', .24, eltern=k, mats=[K]); kasten('KniePl', (.52, .32, .46), .12, eltern=k, ort=(0, -.20, .0), mats=[SW]); walze('Schienbein', .14, .8, n=14, eltern=k, ort=(0, 0, -.45), mats=[K]); kasten('Beinschiene', (.56, .60, .62), .14, eltern=k, ort=(0, -.03, -.50), mats=[SW]); kasten('KStiefel', (.72, 1.18, .36), .14, eltern=k, ort=(0, -.18, -.84), mats=[SW]); kasten('StG', (.60, .64, .07), .03, eltern=k, ort=(0, -.03, -.22), mats=[G])
        s.pose(); s.mimik(); s.umhang(0)

    def mimik(s, augen=1.0, maul=0., *_):
        s._auge(2.6 * augen); s.al.data.energy = s.ale * augen; s.kiefer.rotation_euler = (.42 * maul, 0, 0)
        for o in s.augen: o.scale = (min(1.35, .55 + .45 * max(0, augen)),) * 3; o.hide_render = augen <= .02

    def umhang(s, t, wind=0., weit=0.):
        k = s.um.data.shape_keys.key_blocks; k['welle1'].value = .5 + .5 * S(t * 1.7); k['welle2'].value = .5 + .5 * S(t * 1.3 + 2); k['wind'].value = max(0, wind * (1 + .15 * S(t * 8))); k['weit'].value = weit

    def stoff(s, t, wind=0., schweben=0., unruhe=.55): s.umhang(t, wind, schweben)
    def haarwind(s, x): pass
    def blinzeln(s, t): return 'offen'

    def krone_bruch(s, u=None):
        """u = Sekunden seit dem Zerspringen, None oder < 0 = heil."""
        for i, (e, w) in enumerate(s.kt):
            if u is None or u < 0: e.location = (0, 0, 0); e.rotation_euler = (0, 0, w); e.scale = (1, 1, 1)
            else: d = Vector((S(w), -C(w), 0)); br = (1 - math.exp(-2 * u)) / 2; e.location = d * br * 2.4 + Vector((0, 0, 1.5 * br - 2.1 * u * u)); e.rotation_euler = (2.6 * u * (1 if i % 2 else -1), 1.9 * u * C(i), w + 1.5 * u); e.scale = (1, 1, 1) if u < 2.2 else (.001,) * 3


# ------------------------------------------------------------ kleine Dungeon-Monster
class Kleinmonster:
    """Runde, freche E-Rang-Monster (ca. 2,2 hoch). art 0..3 wählt Farbe und Hörner. k.pose(t, huepf=1, wut=0..1), k.eis(x) friert ein, Sterben: k.wurzel.scale kleiner + E.Teilchen."""
    FARBE = [(.030, .26, .16), (.22, .045, .28), (.30, .11, .02), (.03, .13, .32)]
    def __init__(s, art=0, gr=1.0, saat=1):
        f = s.FARBE[art % 4]; s.wurzel = leer('Klein'); s.g = gr; s.k = leer('KlK', s.wurzel); M = mat('Klein%d' % (art % 4), f, rau=.45, korn=.35, korngroesse=8, fleck=.35, lack=.25, haut=.1); H = mat('KleinHorn', (.60, .50, .36), rau=.4); D = mat('KleinMaul', (.015, .003, .008), rau=.5); A = leuchtmat('KleinAuge%d' % (art % 4), [(1, .85, .2), (.6, 1, .5), (.4, .9, 1), (1, .5, .25)][art % 4], 1.6); s.ph = saat * 1.7
        kasten('KlKoerper', (1.75, 1.45, 1.55), .52, seg=6, eltern=s.k, ort=(0, 0, 1.05), mats=[M]); flaeche('KlMund', [(-.52, .12), (.52, .12), (.40, -.16), (0, -.26), (-.40, -.16)], .04, eltern=s.k, ort=(0, -.745, .82), mats=[D]); s.augen = []
        for i in range(5): walze('KlZ', .07, .17, r2=.005, n=6, eltern=s.k, ort=(-.38 + .19 * i, -.765, .87), dreh=(pi, 0, 0), mats=[H])
        for v in (-1, 1):
            a = kugel('KlAuge', .20, eltern=s.k, ort=(v * .36, -.66, 1.34), skal=(1, .6, 1), n=18, mats=[A]); kugel('KlPup', .085, eltern=a, ort=(-v * .03, -.10, 0), skal=(.7, .6, 1.2), n=10, mats=[D]); s.augen.append(a); kasten('KlBraue', (.44, .12, .11), .04, eltern=s.k, ort=(v * .36, -.72, 1.58), dreh=(0, -v * .38, 0), mats=[M])
            horn(s.k, [(v * .50, 0, 1.70), (v * (.9 if art % 2 else .6), 0, 2.0), (v * (.95 if art % 2 else .8), -.1 if art % 2 else .2, 2.50)], .15, H); kasten('KlFuss', (.50, .68, .34), .14, eltern=s.wurzel, ort=(v * .42, -.10, .17), mats=[M]); kasten('KlArm', (.30, .34, .72), .13, eltern=s.k, ort=(v * .98, -.18, .95), dreh=(-.7, v * .25, 0), mats=[M])
        s.ei = kasten('KlEis', (2.5, 2.2, 2.9), .2, eltern=s.wurzel, ort=(0, 0, 1.4), mats=[eismat()]); s.ei.hide_render = True; s.wurzel.scale = (gr,) * 3

    def pose(s, t, huepf=1., wut=.5, ort=None, drehung=None, tempo=2.1):
        q = (t * tempo + s.ph) % 1; h = 4 * q * (1 - q); s.k.location = (0, 0, huepf * .22 * h); st = 1 + .14 * huepf * (h - .45); s.k.scale = (1 / st ** .5, 1 / st ** .5, st); s.k.rotation_euler = (-.12 * huepf * (q - .5), .05 * S(t * 7 + s.ph), 0)
        if ort is not None: s.wurzel.location = Vector(ort) + Vector((0, 0, huepf * 1.0 * h * s.g))
        if drehung is not None: s.wurzel.rotation_euler = (0, 0, drehung)

    def eis(s, an): s.ei.hide_render = not an


def eismat(name='EisKlar', farbe=(.45, .80, 1.0), deckung=.45):
    """Klares Eis ohne teure Lichtbrechung."""
    m = bpy.data.materials.get(name)
    if m: return m
    q = Knoten(name); lw = q.neu('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .45; tc = q.neu('ShaderNodeTexCoord').outputs['Object']; no = q.rausch(tc, 1.3, 6, 1.); b = q.neu('ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value = (*farbe, 1); b.inputs['Roughness'].default_value = .08; b.inputs['Coat Weight'].default_value = 1; b.inputs['Emission Color'].default_value = (.25, .62, 1, 1); q.L(q.M('MULTIPLY', q.M('ADD', lw.outputs['Facing'], q.M('POWER', no, 4.)), .55), b.inputs['Emission Strength'])
    bu = q.neu('ShaderNodeBump'); bu.inputs['Strength'].default_value = .35; q.L(no, bu.inputs['Height']); q.L(bu.outputs[0], b.inputs['Normal']); t = q.neu('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (.82, .94, 1, 1); mx = q.neu('ShaderNodeMixShader'); q.L(q.M('ADD', q.M('MULTIPLY', lw.outputs['Facing'], 1 - deckung), deckung, klemme=True), mx.inputs[0]); q.L(t.outputs[0], mx.inputs[1]); q.L(b.outputs[0], mx.inputs[2]); q.L(mx.outputs[0], q.aus.inputs[0]); return q.m


def eiszapfen(name, lang, r, eltern=None, ort=(0, 0, 0), saat=1, **kw):
    """Kantiger Eisspeer, Spitze nach +Z, Ursprung unten."""
    rnd = random.Random(saat); bm = bmesh.new(); n = 6; R = []
    for z, f in ((0, .55), (lang * .18, 1), (lang * .55, .66)): R.append([bm.verts.new((C(2 * pi * i / n + z) * r * f * rnd.uniform(.85, 1.15), S(2 * pi * i / n + z) * r * f * rnd.uniform(.85, 1.15), z)) for i in range(n)])
    sp = bm.verts.new((0, 0, lang)); bm.faces.new(R[0][::-1])
    for A, B in zip(R, R[1:]):
        for i in range(n): bm.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]))
    for i in range(n): bm.faces.new((R[-1][i], R[-1][(i + 1) % n], sp))
    return objekt(name, _fertig(bm, name, False), eltern=eltern, ort=ort, mats=[eismat()], **kw)


# ------------------------------------------------------------ Götter
class Gott(Figur):
    """Gestalt in Kapuzenrobe, das Gesicht ist Dunkelheit mit leuchtenden Augen, hinter dem Kopf ein eigenes Zeichen. nr 0..10. g.augen(x) öffnet die Augen.
    Maße wie Figur, P['sitzt'] zum Setzen, g.wurzel.scale = (4.5,)*3 für die Throne."""
    ROBE = [((.70, .66, .58), (1, .62, .16)), ((.05, .11, .30), (.62, .82, 1)), ((.22, .03, .035), (1, .45, .2)), ((.03, .16, .11), (.6, 1, .6)), ((.10, .035, .20), (.85, .6, 1)), ((.30, .17, .04), (1, .8, .4)), ((.02, .022, .03), (.8, .85, .95)), ((.05, .20, .24), (.5, 1, 1)), ((.34, .09, .14), (1, .65, .75)), ((.13, .13, .15), (.9, .9, .95)), ((.16, .20, .05), (.9, 1, .5))]
    AUGE = [(1, .66, .12), (.5, .8, 1), (1, .30, .08), (.4, 1, .5), (.8, .4, 1), (1, .85, .4), (.9, .95, 1), (.3, 1, 1), (1, .5, .7), (1, 1, 1), (.8, 1, .3)]
    def __init__(s, nr=0, zeichen=True):
        f, z = s.ROBE[nr % 11]; Figur.__init__(s, 'Gott%d' % nr, 'gott%d' % nr, mantel=(f, z, tuple(x * .5 for x in f)), haut=(.004, .004, .006), haar=('dutt', (.004, .004, .005)), glanz_paspel=.7); s.haar.hide_render = True; [setattr(o, 'hide_render', True) for o in [*s.haarhalter.children, *(c for c in s.kopf.children if c.name.startswith('Schaedel'))]]
        M = bpy.data.materials['Mantel_gott%d' % nr]; PA = s.paspel; kap, t = kapuze_auf(s.kopf, M, mat('GottInnen', (.003, .003, .004), rau=1)); rohr('KapS', [(math.copysign(abs(S(w)) ** .75, S(w)) * .81, -.64 + .1 * C(w), .66 + math.copysign(abs(C(w)) ** .75, C(w)) * (.91 if C(w) > 0 else .79) + .06) for w in [2 * pi * i / 40 for i in range(41)]], .035, eltern=s.kopf, mats=[PA])
        DU = mat('GottMaske', (.0, .0, .0), rau=1, glanz=0); kugel('GottDunkel', .72, eltern=s.kopf, ort=(0, .0, .66), skal=(.98, .84, 1.02), mats=[DU]); am, s._au = leuchtregler('GottAuge%d' % nr, s.AUGE[nr % 11], 3); s.ao = []
        for v in (-1, 1): o = kugel('GAuge', .105, eltern=s.kopf, ort=(v * .235, -.600, .70), skal=(1.35, .55, .62), n=18, mats=[am]); o.rotation_euler = (0, v * .22, 0); s.ao.append(o)
        if zeichen:
            e = leer('Zeichen', s.kopf, (0, .95, .95)); Z = leuchtmat('GottZ%d' % nr, z, 1.2); k = 3 + nr % 6; ring('GZ', 1.45, .035, n=72, eltern=e, mats=[Z]); s.zeichen = e
            for i in range(k * 2): a = 2 * pi * i / (k * 2); r0, r1 = 1.52, 1.95 if i % 2 == 0 else 1.72; flaeche('GZs', [(S(a - .05) * r0, C(a - .05) * r0), (S(a) * r1, C(a) * r1), (S(a + .05) * r0, C(a + .05) * r0)], .03, eltern=e, mats=[Z])
            if nr % 3 == 0: ring('GZ2', 1.18, .018, n=60, eltern=e, mats=[Z])
        for g_, o_ in (((2.16, 1.75, .42), (0, -.78, .42)), ((2.16, .34, 1.75), (0, -1.50, -.40))): kasten('Schossdecke', g_, .15, eltern=s.huefte, ort=o_, mats=[M])      # Robe über Knien und Beinen (nur sitzend richtig)
        rohr('SchossS', [(-1.09, -1.5, -1.24), (-1.06, -1.70, -1.24), (1.06, -1.70, -1.24), (1.09, -1.5, -1.24)], .035, eltern=s.huefte, mats=[PA])
        s.augen(1)

    def augen(s, x, hell=1.):
        s._au(3 * hell * (x > .02))
        for o in s.ao: o.scale = (1, 1, max(.04, x)); o.hide_render = x <= .02

    def mimik(s, *a, **k): pass


def thron(ort=(0, 0, 0), dreh=0., gr=1.0, farbe=(.60, .58, .56), zier=(1, .62, .18), eltern=None, dunkel=False):
    """Thron passend zu einer sitzenden Figur (P['sitzt'], Sitzhöhe z = .95 bei gr 1). Blick nach -Y."""
    e = leer('Thron', eltern, ort); e.rotation_euler = (0, 0, dreh); e.scale = (gr,) * 3; M = mat('ThronS_%.2f' % farbe[0], farbe, rau=.45, korn=.25, korngroesse=3, fleck=.12, metall=.0 if not dunkel else .3); G = mat('ThronZ_%.2f' % zier[2], zier, rau=.28, metall=1, leucht=.0 if dunkel else .06)
    kasten('ThStufe', (4.3, 5.2, .30), .05, eltern=e, ort=(0, -.2, -.45), mats=[M]); kasten('ThStufe2', (3.9, 4.4, .36), .05, eltern=e, ort=(0, .1, -.14), mats=[M]); kasten('ThSitz', (3.1, 2.7, .95), .08, eltern=e, ort=(0, .55, .47), mats=[M]); kasten('ThPolster', (2.5, 2.3, .12), .05, eltern=e, ort=(0, .45, .96), mats=[mat('ThPol', (.10, .01, .03) if dunkel else (.55, .42, .18), rau=.9, samt=.5)])
    kasten('ThLehne', (3.0, .50, 6.0), .10, eltern=e, ort=(0, 1.75, 3.4), mats=[M]); flaeche('ThSpitze', [(-1.5, 0), (1.5, 0), (1.05, .9), (.42, 1.2), (0, 2.5), (-.42, 1.2), (-1.05, .9)], .46, eltern=e, ort=(0, 1.52, 6.35), mats=[M]); flaeche('ThInnen', [(-1.05, 0), (1.05, 0), (1.05, 4.3), (0, 5.6), (-1.05, 4.3)], .05, eltern=e, ort=(0, 1.47, 1.3), mats=[mat('ThPol', (.10, .01, .03))])
    for v in (-1, 1): kasten('ThArm', (.46, 2.5, .34), .10, eltern=e, ort=(v * 1.72, .35, 2.05), mats=[M]); kasten('ThArmS', (.42, .42, 1.3), .08, eltern=e, ort=(v * 1.72, -.65, 1.3), mats=[M]); kugel('ThKn', .30, eltern=e, ort=(v * 1.72, -.92, 2.16), mats=[G]); walze('ThSaeule', .24, 7.4, n=12, eltern=e, ort=(v * 1.72, 1.75, 3.6), mats=[G]); walze('ThSp', .28, 1.1, r2=.02, n=8, eltern=e, ort=(v * 1.72, 1.75, 7.8), mats=[G])
    return e
