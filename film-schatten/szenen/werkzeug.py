"""Werkzeugkasten für die Szenen: Besetzung, Greifen, Blicken, Publikum, Tränen, Sets nebeneinander."""
import math, random
import bpy
from mathutils import Vector, Matrix, Euler, noise
from engine.basis import *
from engine import basis as B
from engine.figur import Figur, RANG, abzeichen, SYMBOL
from engine.tier import *
from engine.requisiten import *
from engine import kulisse as K, orte as O, draussen as D, effekte as E
from engine.orte import GrosseLampe, tuer, sockelring
from engine.draussen import vielfach
from engine.menge import Besetzung, HALTUNG, MIMIK
from engine.regie import szene
pi = math.pi
S, C = math.sin, math.cos


# ------------------------------------------------------------ Besetzung
def nilo(laterne=True, schatten=False, **kw):
    f = Figur('Nilo', 'kerze', laterne=laterne, **kw)
    if not schatten: f.unsichtbar_fuer_schatten()
    return f


def klein(name='NiloKlein', laterne=False, gr=.74):
    f = Figur(name, 'pyjama', mantel=((.10, .24, .48), (.80, .90, 1), (.9, .42, .08)), laterne=laterne); f.wurzel.scale = (gr,) * 3; return f


def ida(stern=True):
    f = Figur('Ida', 'ida', mantel=((.92, .46, .035), (1, .93, .72), (.50, .16, .02)), haar=('zopf', (.26, .075, .018)), saat=2)
    for v in (-1, 1): kugel('Schleife', .185, eltern=f.haarhalter, ort=(v * .72, .01, .09), skal=(.75, 1, 1), n=14, mats=[mat('Schleife', (.75, .06, .05), rau=.5)])
    if stern:
        a = abzeichen('stern', f.rumpf, 1, mat('IdaGold', (1, .62, .12), rau=.25, metall=.9, leucht=.5), mat('AbzGrund', (.01, .012, .02), rau=.4)); a.location = (.62, -.60, 1.46); a.rotation_euler = (0, 0, 0); a.scale = (.72,) * 3
    return f


def konrad(): return Figur('Konrad', 'stern', haar=('stachel', (.86, .76, .50)), saat=3)
def pia(): return Figur('Pia', 'laterne', haar=('bob', (.010, .009, .012)), saat=5, haut=(.98, .58, .40))


def sonntag(schatten=False):
    f = Figur('Sonntag', 'sonntag', haar=('dutt', (.86, .86, .88)), saat=7, haut=(1.0, .66, .50)); W = mat('Strick', (.84, .80, .72), rau=1, samt=.8, korn=.9, korngroesse=26)
    for z, r in ((1.98, .70), (2.16, .66)): o = ring('Schal', r, .17, n=30, eltern=f.rumpf, ort=(0, 0, z), dreh=(pi / 2, 0, 0), mats=[W]); o.scale = (1, 1, .85)
    kasten('SchalE', (.36, .13, 1.15), .05, eltern=f.rumpf, ort=(-.30, -.72, 1.42), dreh=(.03, .06, 0), mats=[W])
    if not schatten: f.unsichtbar_fuer_schatten()
    return f


def lehrer(): return Figur('Lehrer', 'fackel', haar=('wuschel', (.30, .30, .32)), saat=8, haut=(.95, .58, .42))


def lebe(f, t, wind=0., haar=None, atem=1., schweben=0., unruhe=.55, **p):
    """Grundhaltung (f.grund) plus Änderungen, Atmen, Stoff und Haare."""
    f.pose(**{**getattr(f, 'grund', {}), **p}); ph = len(f.name) * 1.3; f.atmen(t + ph, atem); f.stoff(t + ph, wind, schweben, unruhe); f.haarwind(haar if haar is not None else min(1, wind * .6) * (1 + .15 * S(t * 11)))


def grund(f, **p): f.grund = p; f.pose(**p); return f


P = {   # Haltungen
    'locker': dict(armR=(.05, .16, .45), armL=(-.05, -.16, -.45), ellR=.35, ellL=.3),
    'verschraenkt': dict(armR=(-.95, .0, .95), armL=(-.95, 0, -.95), ellR=1.15, ellL=1.15),
    'stolz': dict(armR=(.35, .55, .9), armL=(.35, -.55, -.9), ellR=1.5, ellL=1.5, rumpf=(-.08, 0, 0)),
    'zeigt': dict(armR=(-1.55, .02, .10), ellR=.05, armL=(.25, -.25, -.5), ellL=.7, rumpf=(.08, 0, .12)),
    'jubel': dict(armR=(-2.9, .25, .1), armL=(-2.8, -.25, -.1), ellR=.3, ellL=.3, rumpf=(-.08, 0, 0), kopf=(-.15, 0, 0)),
    'zuckt': dict(armR=(-.5, .7, -.3), armL=(-.5, -.7, .3), ellR=1.5, ellL=1.5, kopf=(0, .16, 0)),
    'laden': dict(armR=(-.7, .2, .5), armL=(-.7, -.2, -.5), ellR=1.1, ellL=1.1),
    'sitzt': HALTUNG['sitzt'], 'kniet': dict(huefte=(0, 0, -.98), beinR=-1.45, beinL=.10, knieR=1.5, knieL=1.50),
    'boden': dict(huefte=(0, 0, -1.55), beinR=-1.30, beinL=-1.05, knieR=.9, knieL=.5, armR=(-.5, .15, .3), armL=(-.5, -.15, -.3), ellR=.7, ellL=.7),
}


# ------------------------------------------------------------ Gelenke
def basis_matrix(o):
    M = o.matrix_basis.copy()
    while o.parent: o = o.parent; M = o.matrix_basis @ M
    return M


def greif(f, seite, punkt, raum='welt', pol=None, x=1.0):
    """Arm so anwinkeln, dass die Hand den Punkt erreicht. x mischt aus der aktuellen Haltung dorthin."""
    s = -1 if seite == 'R' else 1; p = Vector(punkt)
    if raum == 'welt': p = basis_matrix(f.rumpf).inverted() @ p
    v = p - Vector((s * 1.30, 0, 1.72)); a, b = .92, 1.04; d = max(.35, min(a + b - .01, v.length)); e = math.acos(max(-1, min(1, (d * d - a * a - b * b) / (2 * a * b))))
    hl = Vector((0, -b * S(e), -a - b * C(e))); u1 = hl.normalized(); el = Vector((0, 0, -a)); w1 = el - u1 * el.dot(u1); w1 = w1.normalized() if w1.length > 1e-4 else Vector((0, 1, 0))
    u2 = v.normalized(); po = Vector(pol or (s * .7, .5, -1)); w2 = po - u2 * po.dot(u2); w2 = w2.normalized() if w2.length > 1e-4 else Vector((1, 0, 0))
    M1, M2 = (Matrix((u, w, u.cross(w))).transposed() for u, w in ((u1, w1), (u2, w2))); q = (M2 @ M1.transposed()).to_quaternion(); A, U = f.arm[seite], f.unterarm[seite]
    if x < 1: q = A.rotation_euler.to_quaternion().slerp(q, x); e = misch(-U.rotation_euler.x, e, x)
    A.rotation_euler = q.to_euler('XYZ'); U.rotation_euler = (-e, 0, 0)


def schau(f, ziel, x=1.0, neigen=0., raum='welt', grenze=1.15):
    """Kopf zum Ziel drehen."""
    p = Vector(ziel)
    if raum == 'welt': p = basis_matrix(f.rumpf).inverted() @ p
    v = p - Vector((0, 0, 2.66)); g = max(-grenze, min(grenze, math.atan2(v.x, -v.y))); h = max(-.75, min(.75, math.atan2(v.z, math.hypot(v.x, v.y)))); k = f.kopf.rotation_euler
    f.kopf.rotation_euler = (misch(k[0], -h, x), misch(k[1], neigen, x), misch(k[2], g, x))


def zu(von, nach):
    """Drehung, damit eine Figur (Blick nach -Y) von einem Ort zum anderen schaut."""
    return math.atan2(nach[0] - von[0], -(nach[1] - von[1]))


def kopfort(f): return basis_matrix(f.kopf) @ Vector((0, 0, .66))
def handort(f, seite): return basis_matrix(f.unterarm[seite]) @ Vector((0, 0, -1.04))


def abz(f, seite):
    """Ort und Richtung des Rangabzeichens am Ärmel."""
    a = next(o for o in f.arm[seite].children if o.name.startswith('Abzeichen')); M = basis_matrix(a); return M.translation, (M.to_3x3() @ Vector((0, -1, 0))).normalized()


def auf_abz(z, ab, f, seite, r=3.0, r2=None, linse=50, **kw):
    """Nahe Einstellung genau auf das Abzeichen."""
    def b(x, t):
        o, n = abz(f, seite); q = (n + Vector((0, 0, .08)) + n.cross(Vector((0, 0, 1))) * .18).normalized(); return o + q * misch(r, r2 or r * .8, x), o, 0.
    z.cam(ab, 0, 0, linse=linse, bahn=b, blende=kw.pop('blende', .5), **kw)


def halte(f, seite, o, ort=(0, -.26, -1.04), dreh=(pi / 2, 0, 0)):
    o.parent = f.unterarm[seite]; o.location = ort; o.rotation_euler = dreh; return o


def kopfkind(f, o, ort, dreh=(0, 0, 0)): o.parent = f.kopf; o.location = ort; o.rotation_euler = dreh; return o


def rel(ort, dreh, x=0., y=0., z=0.):
    """Punkt im Raum einer Figur: y negativ = vor ihr, x positiv = ihre linke Seite."""
    return Vector((ort[0] + x * C(dreh) - y * S(dreh), ort[1] + x * S(dreh) + y * C(dreh), (ort[2] if len(ort) > 2 else 0) + z))


class Schalter:
    """Merkt sich alle Lichter, die innerhalb von 'with' entstehen, und dreht sie gemeinsam auf und ab."""

    def __init__(s, glut=True): s.glut = glut
    def __enter__(s): s.vor = {o.name for o in bpy.context.scene.objects}; return s

    def __exit__(s, *a):
        s.l = [(o, o.data.energy) for o in bpy.context.scene.objects if o.type == 'LIGHT' and o.name not in s.vor]; m = bpy.data.materials.get('LampenGlut'); s.k = [(n.inputs['Strength'], n.inputs['Strength'].default_value) for n in m.node_tree.nodes if 'Strength' in n.inputs] if m and s.glut else []

    def setze(s, x, wahl=None):
        for o, e in s.l:
            if wahl is None or wahl(o): o.data.energy = e * x
        for k, e in s.k: k.default_value = e * max(.02, x)


def spr(f, t, von, bis, zu_='strich', auf='o'): return f.sprechen(t, von, bis, zu_, auf)


def bl(f, t, augen='offen'): return 'zu' if f.blinzeln(t) == 'zu' else augen


def schleier(name='Schleier', farbe=(.003, .006, .022), sterne=True, rand=.35):
    """Weicher dunkler Fleck für eine Fläche mit lokalen Koordinaten -1..1. Gibt (Material, setze(x)) zurück."""
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; N, L = T.nodes, T.links; N.clear(); neu_ = N.new
    o = neu_('ShaderNodeOutputMaterial'); mx = neu_('ShaderNodeMixShader'); tr = neu_('ShaderNodeBsdfTransparent'); em = neu_('ShaderNodeEmission'); em.inputs[0].default_value = (*farbe, 1); tc = neu_('ShaderNodeTexCoord'); ln = neu_('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; no = neu_('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.7; no.inputs['Detail'].default_value = 3
    L.new(tc.outputs['Object'], ln.inputs[0]); L.new(tc.outputs['Object'], no.inputs['Vector']); ad = neu_('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; L.new(no.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = .7; L.new(ln.outputs['Value'], ad.inputs[2]); mr = neu_('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs[1].default_value = 1.25; mr.inputs[2].default_value = 1.25 - rand * 2; L.new(ad.outputs[0], mr.inputs[0])
    va = neu_('ShaderNodeValue'); mu = neu_('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(mr.outputs[0], mu.inputs[0]); L.new(va.outputs[0], mu.inputs[1]); L.new(mu.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0])
    return m, lambda x: setattr(va.outputs[0], 'default_value', float(x))


def unter_lampe(ort, hoehe=9.4, st=2600, gr=1.25):
    """Schiffslaterne genau über einem Punkt mit scharfem Lichtkreis am Boden."""
    K.schiffslaterne((ort[0], ort[1], ort[2] + hoehe), gr, st=60); l = licht('SPOT', (ort[0], ort[1], ort[2] + hoehe - 2.3), st, (1, .84, .58), .12, ziel=(ort[0], ort[1], ort[2]), kegel=1.0); l.data.spot_blend = .18; return l


# ------------------------------------------------------------ Gesichtsteile
class Traenen:
    """Tränen laufen die Wangen hinunter."""

    def __init__(s, f, n=2, farbe=(.55, .80, 1)):
        m = leuchtmat('Traene', farbe, 1.1); s.t = []
        for i in range(n * 2): o = kugel('Tr', .062, eltern=f.kopf, skal=(.9, .7, 1.45), n=12, mats=[m]); o.visible_shadow = False; s.t.append((o, -1 if i % 2 else 1, (i // 2) / n))

    def pose(s, t, an=1.0, tempo=.55):
        for o, x, p in s.t:
            q = (t * tempo + p + (.23 if x > 0 else 0)) % 1; r = .625; w = .36; k = an * min(1, q * 9) * (1 - max(0, q - .86) / .14); o.scale = (max(.001, k),) * 3; o.location = (x * r * S(w), -r * C(w) - .02, .64 - .46 * q)


class Tropfen:
    """Schweißtropfen an der Schläfe."""

    def __init__(s, f): s.o = kugel('Schw', .060, eltern=f.kopf, skal=(.9, .7, 1.6), n=14, mats=[leuchtmat('Schweiss', (.20, .52, 1), .85)])
    def pose(s, x): s.o.scale = (max(.001, min(1, x * 6)) * (1 if x < .95 else 0.001),) * 3; s.o.location = (.47, -.47, .98 - .62 * x)


def stirnader(f): pass


# ------------------------------------------------------------ Mengen
def welt(x):
    """Helligkeit des Himmels relativ zum Aufbau."""
    for n in bpy.context.scene.world.node_tree.nodes:
        if n.type == 'BACKGROUND':
            if 'st0' not in n: n['st0'] = n.inputs[1].default_value
            if not n.inputs[1].is_linked: n.inputs[1].default_value = n['st0'] * x


class Publikum:
    """Viele Zuschauer auf Sitzplätzen. Jede Vorlage ist eine Gruppe und wippt für sich."""

    def __init__(s, plaetze, haltungen=('steht',), anzahl=8, saat=1, voll=.97, dz=0., zurueck=0.):
        b = Besetzung(haltungen, anzahl, saat); rnd = random.Random(saat); G = [[] for _ in range(anzahl)]; s.g = []
        for x, y, z, a in plaetze:
            if rnd.random() < voll: G[rnd.randrange(anzahl)].append((x - S(a) * zurueck + rnd.uniform(-.15, .15), y + C(a) * zurueck, z + dz, a + rnd.uniform(-.12, .12), rnd.uniform(.94, 1.06)))
        for i, (h, k, kopf, km) in enumerate(b.vorlagen):
            if G[i]: s.g.append(vielfach('Pub%d_%d' % (saat, i), [(k, None), (kopf, km)], G[i]))

    def pose(s, t, huepf=.0, tempo=2.2):
        for i, o in enumerate(s.g): o.location = (0, 0, huepf * abs(S(t * tempo * pi + i * 1.1)) + .02 * S(t * 1.5 + i))


class Ort:
    """with Ort((200, 0, 0)): ... baut ein Set versetzt, damit mehrere Schauplätze in eine Szene passen."""

    def __init__(s, v): s.v = Vector(v)
    def __enter__(s): s.vor = {o.name for o in bpy.context.scene.objects}; return s

    def __exit__(s, *a):
        for o in bpy.context.scene.objects:
            if o.name not in s.vor and o.parent is None: o.location = o.location + s.v


def spot(ort, ziel, st, farbe=(1, .86, .62), kegel=.5, gr=.6): return licht('SPOT', ort, st, farbe, gr, ziel=ziel, kegel=kegel)


def symbol(rang_, ort, gr, m, eltern=None):
    """Rangzeichen als leuchtende Form."""
    e = leer('Symbol', eltern, ort); e.scale = (gr,) * 3; ring('SyR', .5, .022, n=64, eltern=e, mats=[m])
    for p in SYMBOL[rang_]: flaeche('SyF', p, .02, eltern=e, mats=[m])
    return e


def auge_am_himmel(ort, gr, m):
    """Ein riesiges Auge aus Licht (schmale Mandel), skaliert sich zum Blinzeln."""
    e = leer('HAuge', ort=ort); e.scale = (gr,) * 3; n = 22; flaeche('HA', [(C(2 * pi * i / n), .46 * math.copysign(abs(S(2 * pi * i / n)) ** 1.15, S(2 * pi * i / n))) for i in range(n)], 0, eltern=e, mats=[m]); return e


def schattenhand(eltern=None, gr=1.0, m=None):
    """Lange Schattenhand auf schlankem Arm, Finger zeigen nach -Y."""
    e = leer('SchHand', eltern); e.scale = (gr,) * 3; m = m or schattenmat(); rohr('SHa', [(0, 3.4, .2), (.3, 2.2, .5), (0, 1.0, .2), (0, .2, 0)], .16, eltern=e, mats=[m]); kugel('SHb', .34, eltern=e, skal=(1, 1.1, .6), mats=[m])
    for i in range(4): x = -.26 + i * .175; rohr('SHf', [(x, -.2, 0), (x * 1.5, -.65, .12), (x * 1.7, -1.15 + abs(i - 1.5) * .1, -.10)], .07, eltern=e, mats=[m])
    rohr('SHd', [(.28, 0, 0), (.58, -.3, .05), (.62, -.68, -.08)], .075, eltern=e, mats=[m]); return e


def nachtfigur(f, augen=True, glanz=16):
    """Macht eine Figur zur Nacht: Haut voller Sterne, leuchtende Augen."""
    f.faerben(E.nachthaut()); f.nachtaugen = []
    if augen:
        m = leuchtmat('NachtAuge', (.82, .93, 1), glanz)
        for x in (-.235, .235): o = kugel('NA', .105, eltern=f.kopf, ort=(x, -.60, .70), skal=(.85, .5, 1.5), n=16, mats=[m]); f.nachtaugen.append(o)
    return f


def wandel(f, art='nacht', koernung=1.1):
    """Blendet eine Figur stufenlos um und gibt setze(x) zurück: x = 0 normal, x = 1 ganz verwandelt.
    'nacht': die Haut löst sich fleckig in Sternenhimmel auf (mit hellem Saum), 'klar': die Figur wird durchsichtig, 'weiss': sie verblasst im Licht."""
    alt, regler = {}, []
    for o in f.wurzel.children_recursive:
        if o.type not in ('MESH', 'CURVE', 'FONT'): continue
        for i, m in enumerate(o.data.materials):
            if m is None: continue
            if m.name not in alt:
                k = m.copy(); nt = k.node_tree; N, L = nt.nodes.new, nt.links.new; aus = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); von = aus.inputs[0].links[0].from_socket
                v = N('ShaderNodeValue'); v.outputs[0].default_value = 0; mx = N('ShaderNodeMixShader')
                if art == 'nacht':
                    ge = N('ShaderNodeNewGeometry'); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = koernung; no.inputs['Detail'].default_value = 5; L(ge.outputs['Position'], no.inputs['Vector'])
                    def M(op, a, b):
                        n = N('ShaderNodeMath'); n.operation = op
                        for j, w in enumerate((a, b)):
                            if isinstance(w, (int, float)): n.inputs[j].default_value = w
                            else: L(w, n.inputs[j])
                        return n.outputs[0]
                    d = M('SUBTRACT', M('ADD', M('MULTIPLY', v.outputs[0], 1.1), .0), M('ADD', no.outputs[0], .05)); mr = N('ShaderNodeMapRange'); mr.inputs[1].default_value = -.01; mr.inputs[2].default_value = .01; L(M('ADD', d, M('MULTIPLY', M('GREATER_THAN', v.outputs[0], .985), 1)), mr.inputs[0]); L(mr.outputs[0], mx.inputs[0])
                    L(von, mx.inputs[1]); L(E.nacht_shader(nt), mx.inputs[2]); sa = N('ShaderNodeMapRange'); sa.inputs[1].default_value = .022; sa.inputs[2].default_value = .0; L(M('ABSOLUTE', d, 0), sa.inputs[0]); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (.50, .74, 1, 1); L(M('MULTIPLY', M('MULTIPLY', sa.outputs[0], 2.2), M('MULTIPLY', M('GREATER_THAN', v.outputs[0], .01), M('LESS_THAN', v.outputs[0], .985))), em.inputs[1]); ad = N('ShaderNodeAddShader'); L(mx.outputs[0], ad.inputs[0]); L(em.outputs[0], ad.inputs[1]); L(ad.outputs[0], aus.inputs[0])
                else:
                    L(v.outputs[0], mx.inputs[0]); L(von, mx.inputs[1])
                    if art == 'klar': z_ = N('ShaderNodeBsdfTransparent')
                    else: z_ = N('ShaderNodeEmission'); z_.inputs[1].default_value = 1.6
                    L(z_.outputs[0], mx.inputs[2]); L(mx.outputs[0], aus.inputs[0])
                alt[m.name] = k; regler.append(v)
            o.data.materials[i] = alt[m.name]
    f.hautmat = alt.get(f.hautmat.name, f.hautmat)

    def setze(x):
        for v in regler: v.outputs[0].default_value = float(x)
    return setze


class Nachtwolke:
    """Nacht, die aus einem Punkt quillt. Viele Kugeln mit derselben Sternenhaut verschmelzen zu einer Wolke, weil die Haut am Bildschirm steht."""

    def __init__(s, n=70, saat=3, netz=3):
        rnd = random.Random(saat); m = E.nachthaut('NachtWolke', hell=18, nebel=(.055, .085, .32), rand=0); s.k = []
        for i in range(n):
            o = kugel('NW', 1, n=18, mats=[m]); o.visible_shadow = False; s.k.append((o, rnd.random(), Vector([rnd.gauss(0, 1) for _ in range(3)]), rnd.uniform(.55, 1.25), rnd.uniform(0, 6.28)))

    def pose(s, t, ort, menge=1.0, weite=2.0, gr=.45, richtung=(0, -.3, .8), streu=.55, tempo=.35):
        """menge 0..1 lässt sie wachsen, weite = Länge der Fahne, gr = Kugelgröße am Ende."""
        r = Vector(richtung)
        for o, p, d, g, w in s.k:
            q = (p + t * tempo) % 1; x = q * menge; v = Vector((S(w + t * 1.7 + q * 5), C(w * 1.3 + t * 1.3 + q * 4), S(w * 2 + t * 1.1))) * .35; o.location = Vector(ort) + (r + d * streu * .5 + v) * weite * x; o.scale = (max(.0001, gr * g * min(1, x * 2.2) ** .7 * (1 - max(0, q - .8) * 5)),) * 3; o.hide_render = menge <= .01


def nacht_blinzel(f, zu_):
    for o in f.nachtaugen: o.scale = (1, 1, max(.06, 1 - zu_))


def wackel(t, a, st=.35, hz=9, d=6):
    """Erschütterung ab Sekunde a, für Kamerabahnen: gibt einen kleinen Versatz zurück."""
    if t < a: return Vector((0, 0, 0))
    k = st * math.exp(-d * (t - a)); return Vector((S(t * hz * 5.1) * k, S(t * hz * 3.7 + 1) * k, S(t * hz * 6.3 + 2) * k))


def erschuettert(o1, z1, o2, z2, a, st=.35):
    """Bahn mit gerader Fahrt und Erschütterung ab a (Sekunde im Satz)."""
    def b(x, t): w = wackel(t, a, st); e = .5 * x + .5 * weich(x); return tuple(Vector(misch(o1, o2, e)) + w), tuple(Vector(misch(z1, z2, e)) + w * .6), 0.
    return b


def bogen(mitte, r, w0, w1, h0, h1=None, ziel=None, ziel2=None, rolle=0.):
    """Kamerafahrt im Kreis um mitte, Winkel 0 = von vorn (-Y)."""
    h1 = h0 if h1 is None else h1; ziel = ziel or mitte; ziel2 = ziel2 or ziel
    def b(x, t): e = .6 * x + .4 * weich(x); w = misch(w0, w1, e); return (mitte[0] + S(w) * r, mitte[1] - C(w) * r, misch(h0, h1, e)), misch(ziel, ziel2, e), rolle
    return b
