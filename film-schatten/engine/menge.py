"""Statisten: fertige Körper werden zu einem Netz verschmolzen und beliebig oft verwendet."""
import math, random
import bpy
from mathutils import Matrix
from .basis import *
from .figur import Figur

HAUT = [(1.0, .60, .40), (.95, .55, .36), (.42, .20, .11), (.24, .11, .06), (1.0, .66, .48), (.66, .34, .18)]
HAARE = [('wuschel', (.012, .010, .012)), ('bob', (.55, .30, .10)), ('stachel', (.30, .10, .03)), ('lang', (.05, .025, .015)), ('lang', (.75, .30, .38)), ('bob', (.10, .30, .32)),
         ('wuschel', (.62, .40, .16)), ('stachel', (.72, .74, .80)), ('dutt', (.16, .07, .03)), ('zopf', (.35, .07, .03)), ('wuschel', (.20, .06, .30)), ('lang', (.60, .42, .20))]
RAENGE = ['laterne', 'fackel', 'kerze', 'laterne', 'leuchtfeuer', 'fackel', 'laterne', 'kerze', 'fackel', 'leuchtfeuer', 'laterne', 'stern']

HALTUNG = {
    'steht': dict(),
    'staunt': dict(armR=(-2.3, .2, .6), armL=(-2.2, -.2, -.6), ellR=1.0, ellL=1.1, kopf=(.10, 0, 0), rumpf=(-.06, 0, 0)),
    'mund_zu': dict(armR=(-.98, .15, .42), armL=(-.94, -.15, -.42), ellR=1.42, ellL=1.42, kopf=(-.06, 0, 0)),
    'weicht': dict(armR=(-1.5, .5, .5), armL=(-1.4, -.7, -.6), ellR=.5, ellL=.5, rumpf=(-.28, .10, 0), beinR=-.35, beinL=.3, knieR=.3),
    'zeigt': dict(armR=(-1.5, .05, .15), ellR=.05, armL=(.1, -.2, -.5), ellL=.8, rumpf=(.06, 0, .1)),
    'lacht': dict(armR=(-.7, .2, -.6), armL=(-.6, -.2, .6), ellR=1.5, ellL=1.5, rumpf=(.18, 0, 0), kopf=(-.25, 0, 0)),
    'verbeugt': dict(rumpf=(.7, 0, 0), kopf=(.3, 0, 0), armR=(-.5, .1, .4), armL=(-.5, -.1, -.4)),
    'sitzt': dict(beinR=-1.5, beinL=-1.5, knieR=1.5, knieL=1.5, armR=(-.6, .1, -.1), armL=(-.6, -.1, .1), ellR=.9, ellL=.9, huefte=(0, 0, -.95)),
}
MIMIK = {'steht': ('offen', 'strich'), 'staunt': ('schock', 'schrei'), 'mund_zu': ('schock', 'o'), 'weicht': ('schock', 'schrei'), 'zeigt': ('froh', 'grins'),
         'lacht': ('froh', 'grins'), 'verbeugt': ('zu', 'strich'), 'sitzt': ('offen', 'strich')}


class Besetzung:
    def __init__(s, haltungen=('steht',), anzahl=8, saat=1):
        s.vorlagen = []
        for i in range(anzahl):
            h = haltungen[i % len(haltungen)]; k = (i * 5 + saat) % len(HAARE)
            f = Figur('Statist%d_%d' % (saat, i), RAENGE[(i + saat) % len(RAENGE)], haut=HAUT[(i * 3 + saat) % len(HAUT)], haar=HAARE[k], saat=100 + i, glanz_paspel=.12)
            f.pose(**HALTUNG[h]); f.mimik(*MIMIK[h]); f.stoff(i * .7)
            if h == 'verbeugt': f.stoff(0, unruhe=.1)
            bpy.context.view_layer.update()
            kopf = next(o for o in f.kopf.children if o.name.startswith('Schaedel'))
            km, kmat = kopf.matrix_world.copy(), kopf.data.copy(); kopf.hide_render = True
            s.vorlagen.append((h, verschmelzen('Koerper%d_%d' % (saat, i), f.wurzel), kmat, km))

    def stelle(s, i, ort, dreh=0., gr=1.0):
        h, koerper, kopf, km = s.vorlagen[i % len(s.vorlagen)]
        e = leer('St', ort=ort); e.rotation_euler = (0, 0, dreh); e.scale = (gr,) * 3
        objekt('StK', koerper, eltern=e); k = objekt('StKopf', kopf, eltern=e); k.matrix_local = km
        return e
