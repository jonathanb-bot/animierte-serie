"""Statisten: fertige Körper werden zu einem Netz verschmolzen und beliebig oft verwendet (kostet fast nichts)."""
import math, random
import bpy, bmesh
from mathutils import Matrix, Vector
from .basis import *
from .basis import _fertig
from .figur import Figur, Mensch, brille

HAUT = [(1.0, .60, .40), (.95, .55, .36), (.42, .20, .11), (.24, .11, .06), (1.0, .66, .48), (.66, .34, .18)]
HAARE = [('wuschel', (.012, .010, .012)), ('bob', (.42, .22, .08)), ('stachel', (.30, .10, .03)), ('lang', (.05, .025, .015)), ('lang', (.60, .18, .26)), ('bob', (.08, .22, .30)),
         ('wuschel', (.50, .30, .11)), ('kurz', (.10, .05, .03)), ('zopf', (.28, .06, .02)), ('kurz', (.02, .016, .014)), ('wuschel', (.16, .05, .24)), ('lang', (.46, .30, .12))]
MAEDCHEN = {'bob', 'lang', 'zopf'}
KAMPF = [((.03, .06, .16), (.5, .6, .8)), ((.16, .02, .02), (.8, .5, .2)), ((.03, .09, .06), (.6, .7, .5)), ((.09, .05, .14), (.7, .5, .9)), ((.10, .07, .04), (.8, .6, .3)), ((.02, .02, .025), (.5, .5, .55))]
HALTUNG = {
    'steht': dict(), 'klatscht': dict(armR=(-1.0, .1, .75), armL=(-1.0, -.1, -.75), ellR=1.0, ellL=1.0, kopf=(-.05, 0, 0)),
    'jubelt': dict(armR=(-2.8, .25, .1), armL=(-2.7, -.25, -.1), ellR=.3, ellL=.3, kopf=(-.12, 0, 0), rumpf=(-.08, 0, 0)), 'faust': dict(armR=(-2.6, .1, .2), ellR=.9, armL=(.1, -.2, -.5), ellL=.8, rumpf=(-.05, 0, -.10)),
    'staunt': dict(armR=(-2.3, .2, .6), armL=(-2.2, -.2, -.6), ellR=1.0, ellL=1.1, kopf=(.10, 0, 0), rumpf=(-.06, 0, 0)), 'mund_zu': dict(armR=(-.98, .15, .42), armL=(-.94, -.15, -.42), ellR=1.42, ellL=1.42, kopf=(-.06, 0, 0)),
    'zeigt': dict(armR=(-1.5, .05, .15), ellR=.05, armL=(.1, -.2, -.5), ellL=.8, rumpf=(.06, 0, .1)), 'lacht': dict(armR=(-.7, .2, -.6), armL=(-.6, -.2, .6), ellR=1.5, ellL=1.5, rumpf=(.18, 0, 0), kopf=(-.25, 0, 0)),
    'tuschelt': dict(armR=(-1.9, .2, .5), ellR=1.6, armL=(.1, -.2, -.5), ellL=.6, rumpf=(.08, .08, .12)), 'arme': dict(armR=(-.95, 0, .95), armL=(-.95, 0, -.95), ellR=1.15, ellL=1.15),
    'sitzt': dict(beinR=-1.5, beinL=-1.5, knieR=1.5, knieL=1.5, armR=(-.6, .1, -.1), armL=(-.6, -.1, .1), ellR=.9, ellL=.9, huefte=(0, 0, -.95)),
    'sitzt_lacht': dict(beinR=-1.5, beinL=-1.5, knieR=1.5, knieL=1.5, armR=(-.8, .2, -.5), armL=(-.9, -.2, .3), ellR=1.4, ellL=1.2, huefte=(0, 0, -.95), rumpf=(.15, 0, .1), kopf=(-.25, 0, 0)),
    'sitzt_jubelt': dict(beinR=-1.5, beinL=-1.5, knieR=1.5, knieL=1.5, armR=(-2.8, .25, .1), armL=(-2.7, -.25, -.1), ellR=.3, ellL=.3, huefte=(0, 0, -.95), kopf=(-.1, 0, 0)),
    'liegt': dict(armR=(-.4, 1.1, .3), armL=(.2, -.7, -.3), ellR=.6, ellL=.5, beinR=-.25, beinL=.15, knieR=.5, knieL=.1, kopf=(.1, .2, .5)), 'liegt2': dict(armR=(-2.4, .5, .3), armL=(.3, -.5, -.3), ellR=.5, ellL=.9, beinR=.1, beinL=-.6, knieR=.2, knieL=.9, kopf=(.1, -.2, -.6)),
}
MIMIK = {'steht': ('offen', 'strich'), 'klatscht': ('froh', 'grins'), 'jubelt': ('froh', 'schrei'), 'faust': ('froh', 'grins'), 'staunt': ('schock', 'schrei'), 'mund_zu': ('schock', 'o'), 'zeigt': ('froh', 'grins'), 'lacht': ('froh', 'grins'),
         'tuschelt': ('froh', 'klein'), 'arme': ('genervt', 'strich'), 'sitzt': ('offen', 'strich'), 'sitzt_lacht': ('froh', 'grins'), 'sitzt_jubelt': ('froh', 'schrei'), 'liegt': ('zu', 'strich'), 'liegt2': ('zu', 'traurig')}


def schueler(name, i=0, weiss=False):
    """Ein Mitschüler als bewegliche Figur. i wählt Haut, Haare und Geschlecht."""
    h = HAARE[i % len(HAARE)]; w = h[0] in MAEDCHEN
    return Mensch(name, 'uniform', farbe=(.78, .78, .82) if weiss else (.012, .024, .080), haut=HAUT[(i * 5 + 1) % len(HAUT)], haar=h, saat=100 + i, faltenrock=w, iris=('braun', 'schwarz', 'grau')[i % 3])


def kaempfer(name, i=0):
    """Gefallener Kämpfer: Mantel in kräftiger Farbe mit Schulterplatten."""
    f, p = KAMPF[i % len(KAMPF)]; k = Figur(name, 'kampf%d' % (i % len(KAMPF)), mantel=(f, p, tuple(x * .6 for x in f)), haut=HAUT[i % len(HAUT)], haar=HAARE[(i * 7 + 2) % len(HAARE)], saat=60 + i, glanz_paspel=.05); S = mat('Platte', (.28, .30, .34), rau=.35, metall=.9, korn=.3, korngroesse=8)
    for n, x in (('R', -1), ('L', 1)): kugel('SPlatte', .74, eltern=k.arm[n], ort=(x * .16, 0, .02), skal=(1, 1, .62), n=20, mats=[S])
    return k


class Besetzung:
    """Vorlagen für vielfach(). art = 'schueler' oder 'kaempfer'."""
    def __init__(s, haltungen=('steht',), anzahl=8, saat=1, art='schueler'):
        s.vorlagen = []
        for i in range(anzahl):
            h = haltungen[i % len(haltungen)]; f = (schueler if art == 'schueler' else kaempfer)('Statist%d_%d' % (saat, i), i * 5 + saat); f.pose(**HALTUNG[h]); f.mimik(*MIMIK[h]); f.stoff(i * .7); bpy.context.view_layer.update()
            kopf = next(o for o in f.kopf.children if o.name.startswith('Schaedel')); km, kmat = kopf.matrix_world.copy(), bpy.data.meshes.new_from_object(kopf.evaluated_get(bpy.context.evaluated_depsgraph_get())); kmat.transform(km); kopf.hide_render = True
            s.vorlagen.append((h, verschmelzen('Koerper%d_%d' % (saat, i), f.wurzel), kmat, km))


def vielfach(name, netz_teile, plaetze, gr=1.0):
    """Kopiert Netze an viele Plätze (x, y, z, Drehung[, Größe]) oder Matrizen über Flächen-Instanzen. Das kostet auch bei tausenden nichts."""
    bm = bmesh.new()
    for p in plaetze:
        if isinstance(p, Matrix): M, g = p, gr * p.to_scale()[0]; M = M.normalized()
        else: x, y, z, a = p[:4]; g = (p[4] if len(p) > 4 else 1.0) * gr; M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, 'Z')
        bm.faces.new([bm.verts.new(M @ Vector(v)) for v in ((-.5 * g, -.5 * g, 0), (.5 * g, -.5 * g, 0), (.5 * g, .5 * g, 0), (-.5 * g, .5 * g, 0))])
    w = objekt(name, _fertig(bm, name, False)); w.instance_type = 'FACES'; w.use_instance_faces_scale = True; w.instance_faces_scale = 1.0; w.show_instancer_for_render = False
    for n in netz_teile: me, M = n if isinstance(n, tuple) else (n, None); o = objekt(name + 'I', me, eltern=w); o.matrix_local = M if M is not None else Matrix.Identity(4)
    return w


class Publikum:
    """Viele Zuschauer. plaetze = (x, y, z, Blickrichtung). Jede Vorlage ist eine Gruppe und wippt für sich."""
    def __init__(s, plaetze, haltungen=('steht',), anzahl=8, saat=1, voll=.97, art='schueler', liegen=False):
        b = Besetzung(haltungen, anzahl, saat, art); rnd = random.Random(saat); G = [[] for _ in range(anzahl)]; s.g = []
        for x, y, z, a in plaetze:
            if rnd.random() > voll: continue
            g = rnd.uniform(.94, 1.06); p = (x + rnd.uniform(-.15, .15), y + rnd.uniform(-.12, .12), z, a + rnd.uniform(-.12, .12), g)
            if liegen: p = Matrix.Translation((x, y, z + .62 * g)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Rotation(rnd.choice((-1, 1)) * (math.pi / 2 - .03), 4, 'X') @ Matrix.Rotation(rnd.uniform(-.15, .15), 4, 'Y') @ Matrix.Scale(g, 4)
            G[rnd.randrange(anzahl)].append(p)
        for i, (h, k, kopf, km) in enumerate(b.vorlagen):
            if G[i]: s.g.append(vielfach('Pub%d_%d' % (saat, i), [(k, None), (kopf, None)], G[i]))

    def pose(s, t, huepf=.0, tempo=2.2):
        """huepf = Sprunghöhe beim Jubeln (.3 kräftig), sonst nur leichtes Atmen."""
        for i, o in enumerate(s.g): o.location = (0, 0, huepf * abs(math.sin(t * tempo * math.pi + i * 1.1)) + .02 * math.sin(t * 1.5 + i))

    def zeige(s, an=True):
        for o in s.g:
            for k in o.children: k.hide_render = not an
