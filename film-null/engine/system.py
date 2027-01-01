"""Das System: schwebende Fenster (Hologramme) mit Text, Rahmen, Zerbrechen, dazu Risse in der Wirklichkeit und der Kristall."""
import math, os, random
import bpy, bmesh
from mathutils import Vector, Matrix
from .basis import *
from .basis import _fertig, Knoten

TX = os.path.join(os.path.dirname(__file__), '..', 'texturen')
TECH, FETT, TITEL = (os.path.join(TX, n + '.ttf') for n in ('Tech', 'TechFett', 'Titel'))
STIL = {   # Grund, Deckung, Rahmen, Schrift, Stärke
    'blau': ((.010, .055, .16), .62, (.16, .62, 1.0), (.78, .93, 1.0), 1.7), 'gold': ((.10, .055, .008), .62, (1.0, .62, .14), (1.0, .93, .74), 1.6),
    'rot': ((.13, .004, .008), .72, (1.0, .07, .05), (1.0, .80, .76), 1.9), 'schwarz': ((.001, .001, .003), .94, (.86, .88, .95), (1, 1, 1), 1.7), 'lila': ((.05, .008, .11), .74, (.66, .20, 1.0), (.95, .86, 1.0), 1.8),
}


class Fenster:
    """Systemfenster. zeilen = Liste aus Text oder (Text, Größe, 'l'|'m'|'titel'|'paar'). Ein 'paar' ist 'NAME|KAEL' (links Name, rechts Wert).
    Steht in der XZ-Ebene, Schrift nach -Y, Mitte im Ursprung. f.wurzel bewegen/drehen/skalieren.
    f.pose(t, auf=.2, tippen=.5, zu=None, bruch=None): klappt bei 'auf' auf, tippt ab 'tippen', schließt bei 'zu', zerspringt bei 'bruch'."""

    def __init__(s, zeilen, stil='blau', b=4.6, h=None, gr=.30, abstand=1.45, saat=1, splitter=False, eltern=None, kopf=None, hell=1.0):
        g, d, r, sc, st = STIL[stil]; s.wurzel = leer('Fenster', eltern); s.innen = leer('FeInnen', s.wurzel); k = 'Fe_%s_%.1f' % (stil, hell); st *= hell
        Z = [(z, gr, 'l') if isinstance(z, str) else z for z in zeilen]; hoehe = sum(q[1] * abstand for q in Z); H = h or hoehe + .75 + (.45 if kopf else 0); s.b, s.h = b, H; s.saat = saat
        G = s._grund(k, g, d, r, b, H); R = leuchtmat(k + 'R', r, st * 1.5); R2 = leuchtmat(k + 'R2', r, st * .7, .55); T = leuchtmat(k + 'T', sc, st * .85); s.T = T; s.teile = []
        x, z = b / 2, H / 2; c = .22
        s.platte = flaeche('FePlatte', [(-x + c, -z), (x, -z), (x, z - c), (x - c, z), (-x, z), (-x, -z + c)], 0, eltern=s.innen, mats=[G]); s.platte.visible_shadow = False
        kante = [(-x + c, 0, -z), (x, 0, -z), (x, 0, z - c), (x - c, 0, z), (-x, 0, z), (-x, 0, -z + c)]; s.rahmen = []
        for a, e in zip(kante, kante[1:] + kante[:1]): s.rahmen.append(rohr('FeK', [a, e], .014, eltern=s.innen, mats=[R]))
        for (u, v, w) in ((-1, 1, 0), (1, -1, 0)): s.rahmen += [kasten('FeE', (.62, .03, .055), 0, eltern=s.innen, ort=(u * (x - .26), -.01, v * (z + .07)), mats=[R]), kasten('FeE', (.055, .03, .62), 0, eltern=s.innen, ort=(u * (x + .07), -.01, v * (z - .26)), mats=[R])]
        for i in range(3): s.rahmen.append(kasten('FeP', (.07, .02, .07), 0, eltern=s.innen, ort=(x - .22 - i * .15, -.01, -z + .16), mats=[R2]))
        s.zeilen = []; y = z - .34
        if kopf: s.rahmen.append(schrift(kopf, .19, FETT, 0, eltern=s.innen, ort=(0, -.03, z - .24), dreh=(math.pi / 2, 0, 0), mats=[R])); s.rahmen.append(kasten('FeL', (b - .5, .01, .012), 0, eltern=s.innen, ort=(0, -.01, z - .44), mats=[R])); y -= .42
        for txt, q, art in Z:
            y -= q * abstand * .5
            for t_, aus, px in ([(txt.split('|')[0], 'LEFT', -x + .34), (txt.split('|')[1], 'RIGHT', x - .34)] if art == 'paar' else [(txt, 'LEFT' if art == 'l' else 'CENTER', -x + .34 if art == 'l' else 0)]):
                o = schrift(t_, q, FETT if art == 'titel' or aus == 'RIGHT' else TECH, 0, eltern=s.innen, ort=(px, -.035, y), dreh=(math.pi / 2, 0, 0), mats=[T]); o.data.align_x = aus; o.data.align_y = 'CENTER'; o.visible_shadow = False; s.zeilen.append((o, t_))
            y -= q * abstand * .5
        for o in s.rahmen: o.visible_shadow = False
        s.spl = []; s.licht = licht('AREA', (0, -.35, 0), 26 * hell * b * H / 9, r, b * .8, ziel=(0, -3, 0), eltern=s.innen, name='FeLicht'); s.le = s.licht.data.energy
        if splitter: s._splitter(G, R)
        s.pose(0, auf=-9, tippen=-9)

    def _grund(s, k, g, d, r, b, H):
        m = bpy.data.materials.get(k + 'G%.1f' % H)
        if m: return m
        q = Knoten(k + 'G%.1f' % H); X = q.xyz(); t = zeitknoten(q.nt); z = X[2]
        linie = q.M('GREATER_THAN', q.M('FRACT', q.M('MULTIPLY', z, 9.)), .5); lauf = q.M('POWER', q.M('FRACT', q.M('ADD', q.M('DIVIDE', z, H), q.M('MULTIPLY', t, .35))), 14.)
        rand = q.M('MAXIMUM', q.M('DIVIDE', q.M('ABSOLUTE', X[0]), b / 2), q.M('DIVIDE', q.M('ABSOLUTE', z), H / 2)); hell = q.M('ADD', q.M('ADD', q.M('MULTIPLY', q.M('POWER', rand, 7.), .75), q.M('MULTIPLY', linie, .05)), q.M('MULTIPLY', lauf, .22))
        mx = q.neu('ShaderNodeMix'); mx.data_type = 'RGBA'; q.L(q.M('MINIMUM', hell, 1), mx.inputs[0]); mx.inputs[6].default_value = (*g, 1); mx.inputs[7].default_value = (*r, 1)
        return q.leuchten(mx.outputs[2], 1.0, q.M('ADD', q.M('MULTIPLY', q.M('MINIMUM', hell, 1), 1 - d), d))

    def _splitter(s, G, R):
        rnd = random.Random(s.saat); nx, nz = 9, max(5, round(9 * s.h / s.b)); P = {}
        for i in range(nx + 1):
            for j in range(nz + 1): P[i, j] = (-s.b / 2 + s.b * i / nx + (0 if i in (0, nx) else rnd.uniform(-.34, .34) * s.b / nx), -s.h / 2 + s.h * j / nz + (0 if j in (0, nz) else rnd.uniform(-.34, .34) * s.h / nz))
        for i in range(nx):
            for j in range(nz):
                a, b_, c, d = P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]
                for tri in (((a, b_, c), (a, c, d)) if rnd.random() < .5 else ((a, b_, d), (b_, c, d))):
                    m = (sum(p[0] for p in tri) / 3, sum(p[1] for p in tri) / 3); o = flaeche('FeS', [(p[0] - m[0], p[1] - m[1]) for p in tri], .02, eltern=s.innen, ort=(m[0], 0, m[1]), mats=[G]); rohr('FeSK', [(tri[0][0] - m[0], -.01, tri[0][1] - m[1]), (tri[1][0] - m[0], -.01, tri[1][1] - m[1])], .010, eltern=o, mats=[R])
                    v = Vector((m[0] * 1.1, rnd.uniform(-3.0, 1.2), m[1] * .9 + rnd.uniform(.2, 1.6))) * rnd.uniform(.7, 1.4); s.spl.append((o, Vector((m[0], 0, m[1])), v, Vector([rnd.uniform(-6, 6) for _ in range(3)])))

    def pose(s, t, auf=.15, tippen=None, zu=None, bruch=None, tempo=34, flackern=0., schwer=3.0):
        """tempo = Zeichen pro Sekunde, flackern 0..1 = gestörtes Bild, schwer = Fallgeschwindigkeit der Splitter (0 = schweben)."""
        x = raus(t, auf, auf + .28) if zu is None else raus(t, auf, auf + .28) * (1 - raus(t, zu, zu + .18)); fl = 1. if flackern <= 0 else (0. if math.sin(t * 61) * math.sin(t * 23.7 + 1) > 1 - flackern else 1.); kaputt = bruch is not None and t >= bruch; tippen = auf + .22 if tippen is None else tippen
        s.innen.scale = (misch(.02, 1, min(1, x * 1.6)), 1, max(.004, x ** 2)); s.innen.location = (flackern * .05 * math.sin(t * 47) * (fl < .5), 0, 0); aus = x <= .01 or fl < .5
        for o in (s.platte, *s.rahmen): o.hide_render = aus or kaputt
        n = max(0, int((t - tippen) * tempo))
        for o, tx in s.zeilen: o.data.body = tx[:n]; n = max(0, n - len(tx)); o.hide_render = aus or kaputt or not o.data.body
        s.licht.data.energy = s.le * x * fl * (1 if not kaputt else math.exp(-5 * (t - bruch)))
        for o, p, v, w in s.spl:
            o.hide_render = not kaputt or t > bruch + 2.6; [setattr(c, 'hide_render', o.hide_render) for c in o.children]
            if kaputt: u = t - bruch; br = (1 - math.exp(-2.4 * u)) / 2.4; o.location = p + v * br * 2.2 - Vector((0, 0, schwer * u * u * .5)); o.rotation_euler = w * br * 1.3; k = max(0., 1 - weich(u, 1.3, 2.6)); o.scale = (max(.001, k),) * 3

    def zahl(s, i, text): s.zeilen[i] = (s.zeilen[i][0], text)


STATUS_FALSCH = ['NAME|KAEL', 'ALTER|16', 'RANG|F', 'STÄRKE|4', 'GESCHWINDIGKEIT|3', 'VERTEIDIGUNG|2', 'MAGISCHE ENERGIE|0']
STATUS_WAHR = ['NAME|KAEL', 'RANG|NULL', 'STÄRKE|UNENDLICH', 'GESCHWINDIGKEIT|UNENDLICH', 'VERTEIDIGUNG|UNENDLICH', 'MAGISCHE ENERGIE|NICHT MESSBAR', 'BERECHTIGUNGSSTUFE|UNBEKANNT']
STATUS_MALZAR = ['LEVEL|9.999', 'RANG|SS']
def paare(z, gr=.30): return [(x, gr, 'paar') for x in z]


class Risse:
    """Risse in der Wirklichkeit: leuchtende Zweige wachsen aus einem Punkt. r.pose(x) mit x = 0..1. Liegt in der XZ-Ebene."""
    def __init__(s, ort=(0, 0, 0), gr=10., n=9, saat=3, farbe=(1, 1, 1), st=3, dick=.035, dreh=(0, 0, 0), eltern=None):
        rnd = random.Random(saat); s.wurzel = leer('Risse', eltern, ort); s.wurzel.rotation_euler = dreh; m = leuchtmat('Riss%.1f%.1f%.1f' % (farbe[0], farbe[2], st), farbe, st); s.l = []

        def zweig(p, w, lang, d, ab, tiefe):
            pk = [p]; n_ = max(3, int(lang / gr * 9))
            for _ in range(n_): w += rnd.uniform(-.55, .55); q = lang / n_ * rnd.uniform(.6, 1.4); p = (p[0] + math.cos(w) * q, rnd.uniform(-.1, .1), p[2] + math.sin(w) * q); pk.append(p)
            cu = bpy.data.curves.new('Riss', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = d; cu.bevel_resolution = 1; sp = cu.splines.new('POLY'); sp.points.add(len(pk) - 1)
            for i, v in enumerate(pk): sp.points[i].co = (*v, 1); sp.points[i].radius = 1 - .85 * i / (len(pk) - 1)
            o = objekt('Riss', cu, eltern=s.wurzel, mats=[m]); o.visible_shadow = False; s.l.append((o, ab, ab + .5 * lang / gr + .15))
            if tiefe:
                for i in rnd.sample(range(1, len(pk) - 1), min(len(pk) - 2, 3)): zweig(pk[i], w + rnd.choice((-1, 1)) * rnd.uniform(.5, 1.2), lang * rnd.uniform(.25, .5), d * .6, ab + .5 * lang / gr * i / len(pk), tiefe - 1)
        for i in range(n): zweig((0, 0, 0), 2 * math.pi * (i + rnd.uniform(-.3, .3)) / n, gr * rnd.uniform(.6, 1.1), dick * gr / 10, 0., 2)

    def pose(s, x):
        for o, a, b in s.l: q = rampe(x, a * .8, min(1, b * .8)); o.data.bevel_factor_end = max(.0001, q); o.hide_render = q <= 0


class Kristall:
    """Der goldene Erweckungskristall. k.pose(t, glut=1, schwarz=0). Höhe ca. 2*gr*1.7."""
    def __init__(s, ort=(0, 0, 9), gr=2.4, eltern=None):
        s.ort = Vector(ort); s.wurzel = leer('Kristall', eltern, ort); q = Knoten('KristallGold'); ge = q.neu('ShaderNodeLayerWeight'); ge.inputs[0].default_value = .35; X = q.xyz(); t = zeitknoten(q.nt); no = q.rausch(q.vek(q.M('MULTIPLY', X[0], .5), q.M('MULTIPLY', X[1], .5), q.M('SUBTRACT', X[2], q.M('MULTIPLY', t, .35))), 1.6, 5, 1.2)
        gl, s._glut = q.regler('glut', 1.); sw, s._schwarz = q.regler('schwarz', 0.)
        b = q.neu('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value = .08; b.inputs['Metallic'].default_value = .25; b.inputs['Coat Weight'].default_value = .8
        mx = q.neu('ShaderNodeMix'); mx.data_type = 'RGBA'; q.L(sw, mx.inputs[0]); mx.inputs[6].default_value = (1, .56, .10, 1); mx.inputs[7].default_value = (.002, .001, .004, 1); q.L(mx.outputs[2], b.inputs['Base Color'])
        fa = q.neu('ShaderNodeMix'); fa.data_type = 'RGBA'; q.L(sw, fa.inputs[0]); q.L(q.rampe(no, [(.3, (.9, .28, .01)), (.55, (1, .52, .06)), (.75, (1, .85, .40))]), fa.inputs[6]); fa.inputs[7].default_value = (.5, .0, .9, 1); q.L(fa.outputs[2], b.inputs['Emission Color'])
        q.L(q.M('MULTIPLY', q.M('MULTIPLY', q.M('ADD', q.M('POWER', no, 2.5), q.M('MULTIPLY', ge.outputs['Facing'], .20)), 2.0), q.M('MULTIPLY', gl, q.M('SUBTRACT', 1, q.M('MULTIPLY', sw, .93)))), b.inputs['Emission Strength']); q.L(b.outputs[0], q.aus.inputs[0])

        def koerper(name, r, h1, h2, n, e, o_):
            bm = bmesh.new(); o = bm.verts.new((0, 0, h1)); u = bm.verts.new((0, 0, -h2)); K = [[bm.verts.new((math.cos(2 * math.pi * i / n) * r * f, math.sin(2 * math.pi * i / n) * r * f, z)) for i in range(n)] for f, z in ((1, h1 * .28), (.92, -h2 * .18))]
            for i in range(n): j = (i + 1) % n; bm.faces.new((K[0][i], K[0][j], o)); bm.faces.new((K[1][i], K[1][j], K[0][j], K[0][i])); bm.faces.new((u, K[1][j], K[1][i]))
            bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.035 * r, segments=1, affect='EDGES'); return objekt(name, _fertig(bm, name, False), eltern=e, ort=o_, mats=[q.m])
        koerper('KrH', gr * .62, gr * 1.65, gr * 1.75, 6, s.wurzel, (0, 0, 0)); s.klein = []
        for i in range(6): e = leer('KrU', s.wurzel); e.rotation_euler = (0, 0, i * math.pi / 3); koerper('KrK', gr * .13, gr * .38, gr * .38, 5, e, (gr * 1.25, 0, gr * .35 * math.sin(i * 2.1))); s.klein.append(e)
        G = mat('RingGold', (1, .58, .16), rau=.2, metall=1, leucht=.25); s.ringe = [ring('KrR', gr * f, gr * .028, n=90, eltern=s.wurzel, mats=[G]) for f in (1.05, 1.5)]; s.li = licht('POINT', (0, 0, 0), 1500 * (gr / 2.4) ** 2, (1, .70, .28), gr * .7, eltern=s.wurzel); s.le = s.li.data.energy

    def pose(s, t, glut=1., schwarz=0., schweb=.18):
        s._glut(glut); s._schwarz(schwarz); s.li.data.energy = s.le * glut * (1 - schwarz * .98); s.wurzel.location = s.ort + Vector((0, 0, schweb * math.sin(t * 1.3))); s.wurzel.rotation_euler = (0, 0, t * .25)
        for i, r in enumerate(s.ringe): r.rotation_euler = (math.pi / 2 + .35 * math.sin(t * .6 + i), .3 + i * .5 + t * (.3 - .5 * i), 0)
        for i, e in enumerate(s.klein): e.rotation_euler = (0, 0, i * math.pi / 3 - t * .6)


def karte(text, gr=1.0, farbe=(1, 1, 1), st=1.6, ort=(0, 0, 0), font=TITEL, abstand=1.0):
    """Große Schrift im Raum (z. B. DREI TAGE ZUVOR), Blick nach -Y."""
    o = schrift(text, gr, font, 0, ort=ort, dreh=(math.pi / 2, 0, 0), mats=[leuchtmat('Karte%.1f%.1f' % (farbe[1], st), farbe, st)]); o.data.space_character = abstand; return o
