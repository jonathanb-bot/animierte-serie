"""Schattentiere: fast schwarze Körper mit kaltem Randlicht, weiß glühenden Augen und ausfransendem Rand.
Ein Bauplan für alle Vierbeiner, dazu Krähe, Maus, Glühwürmchen, flache Schattentiere, das Biest und der Nachtriese."""
import math, random
import bpy, bmesh
from mathutils import Vector, Matrix
from .basis import *
from .basis import _fertig, _mats


def schattenmat(name='Schatten', rand=(0.15, 0.33, 1.0), staerke=1.5):
    if name in _mats: return _mats[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    N('ShaderNodeOutputMaterial')
    b = N('ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value = (.008, .012, .032, 1); b.inputs['Roughness'].default_value = .5; b.inputs['Specular IOR Level'].default_value = .35
    lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .22
    p = N('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = 2.3
    mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = staerke
    L(lw.outputs['Facing'], p.inputs[0]); L(p.outputs[0], mu.inputs[0])
    b.inputs['Emission Color'].default_value = (*rand, 1); L(mu.outputs[0], b.inputs['Emission Strength'])
    schluss(m, b.outputs[0], dunst=False); _mats[name] = m
    return m


def fell(bm, groesse, n, laenge, richtung, rnd, dick=.10):
    """Zacken auf einem Quader, alle in eine Richtung gekämmt."""
    hx, hy, hz = [g / 2 for g in groesse]
    for _ in range(n):
        ach = rnd.choice((0, 0, 1, 2, 2, 2)); sg = rnd.choice((-1, 1)) if ach != 2 else (1 if rnd.random() < .7 else -1)
        p = Vector((rnd.uniform(-hx, hx), rnd.uniform(-hy, hy), rnd.uniform(-hz, hz))) * .94
        no = Vector((0, 0, 0)); no[ach] = sg; p[ach] = sg * (hx, hy, hz)[ach] * .93
        d = (no * .55 + Vector(richtung) + Vector([rnd.uniform(-.2, .2) for _ in range(3)])).normalized()
        l = laenge * rnd.uniform(.6, 1.35); r = dick * rnd.uniform(.7, 1.4)
        q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
        bmesh.ops.create_cone(bm, cap_ends=False, segments=5, radius1=r, radius2=0, depth=l, matrix=Matrix.Translation(p + d * l * .36) @ q)


# Bauplan: Bauch, Brust, Hüfte (b, l, h), Hals (b, l, h, Winkel), Kopf, Schnauze, Bein (oben, unten, dick), Fell (Menge, Länge), Ohr, Schwanz
BAU = {
    'wolf': dict(bauch=(2.3, 5.2, 2.3), brust=(2.9, 2.6, 3.0), huefte=(2.4, 1.9, 2.5), hals=(2.3, 2.1, 2.3, 0), kopf=(2.1, 1.7, 1.55), schnauze=(1.15, 1.75, .72), bein=(2.1, 1.75, 1.05), fell=(1.0, 1.0), ohr='spitz', schwanz=.95, zaehne=1),
    'baer': dict(bauch=(3.4, 4.6, 3.3), brust=(3.5, 2.6, 3.5), huefte=(3.3, 2.0, 3.2), hals=(2.5, 1.5, 2.3, 0), kopf=(2.5, 1.9, 2.1), schnauze=(1.25, .95, .85), bein=(1.7, 1.2, 1.45), fell=(1.1, .6), ohr='rund', schwanz=.5, zaehne=.6),
    'katze': dict(bauch=(.95, 2.3, 1.0), brust=(1.05, 1.0, 1.15), huefte=(1.05, .9, 1.1), hals=(.8, .7, .8, .5), kopf=(1.15, .95, .95), schnauze=(.5, .30, .32), bein=(.85, .75, .34), fell=(.3, .32), ohr='spitz', schwanz=.28, zaehne=0),
    'fuchs': dict(bauch=(1.05, 2.5, 1.1), brust=(1.2, 1.1, 1.3), huefte=(1.15, 1.0, 1.15), hals=(.9, .8, .9, .35), kopf=(1.15, .95, .9), schnauze=(.45, .85, .36), bein=(.95, .85, .36), fell=(.4, .42), ohr='spitz', schwanz=.62, zaehne=0),
    'pferd': dict(bauch=(2.0, 4.6, 2.3), brust=(2.2, 1.9, 2.6), huefte=(2.2, 2.0, 2.5), hals=(1.2, 2.9, 1.5, .95), kopf=(1.1, 1.3, 1.25), schnauze=(.85, 1.4, .85), bein=(2.5, 2.4, .72), fell=(.16, .6), ohr='spitz', schwanz=.5, zaehne=0, maehne=1),
    'hirsch': dict(bauch=(1.8, 4.1, 2.0), brust=(2.0, 1.8, 2.4), huefte=(2.0, 1.7, 2.2), hals=(1.1, 2.7, 1.3, 1.05), kopf=(1.1, 1.1, 1.05), schnauze=(.66, 1.15, .62), bein=(2.4, 2.5, .58), fell=(.35, .55), ohr='spitz', schwanz=.3, zaehne=0, geweih=1),
}


def geweih(eltern, mat_, gr=1.0, saat=2):
    """Verzweigtes Geweih, beide Seiten."""
    rnd = random.Random(saat)
    for s in (-1, 1):
        st = [Vector((s * .25, 0, 0)), Vector((s * .75, .35, .9)), Vector((s * 1.35, .55, 1.9)), Vector((s * 1.45, .15, 3.0)), Vector((s * 1.15, -.25, 3.9))]
        rohr('Stange', [p * gr for p in st], .13 * gr, eltern=eltern, mats=[mat_])
        for a, d in ((.9, (.25, -.9, .65)), (1.7, (.55, -.75, .8)), (2.5, (.75, -.1, .9)), (3.1, (.55, .45, .85)), (3.5, (.3, -.75, .55))):
            i = min(3, int(a)); p = st[i].lerp(st[i + 1], a - i); e = p + Vector((d[0] * s, d[1], d[2])) * rnd.uniform(.85, 1.15)
            rohr('Sprosse', [p * gr, (p + (e - p) * .5 + Vector((0, 0, -.10))) * gr, e * gr], .085 * gr, eltern=eltern, mats=[mat_])


class Tier:
    """Vierbeiner. Blickt nach -Y. gr skaliert alles. 'wolf' hat Schulterhöhe ca. 5 und Länge ca. 11."""

    def __init__(s, art='wolf', gr=1.0, saat=4, auge=(.80, .93, 1), mat_=None, fellmenge=1.0):
        rnd = random.Random(saat); s.art = art; B = s.B = BAU[art]; S = s.S = mat_ or schattenmat()
        A = leuchtmat('TierAuge%.1f%.1f' % auge[:2], auge, 9); Z = mat('Zahn', (.85, .9, 1), rau=.3, leucht=.35)
        R = mat('Rachen', (.10, .02, .06), rau=.35, leucht=.25, leuchtfarbe=(.25, .06, .30)); ZU = mat('Zunge', (.62, .12, .22), rau=.25, lack=.5)
        s.wurzel = leer(art.capitalize()); s.wurzel.scale = (gr,) * 3; fm, fl = B['fell'][0] * fellmenge, B['fell'][1]
        bb, bl, bh = B['bauch']; br, brl, brh = B['brust']; hu = B['huefte']; oben, unten, dick = B['bein']
        s.hoehe = oben * .36 + unten + .48 + bh / 2 * .9 + (oben * .5 if art in ('pferd', 'hirsch') else 0)
        s.leib = leer('Leib', s.wurzel, (0, 0, s.hoehe)); G = math.sqrt(bb * bl) / 3.45   # Größe im Vergleich zum Wolf

        def teil(nm, eltern, gr_, ort, n=0, l=1.0, ri=(0, 1, -.1), rund=None, d=.13):
            o = kasten(nm, gr_, rund if rund is not None else min(gr_) * (.15 if art in ('wolf',) else .30), eltern=eltern, ort=ort, mats=[S])
            n = int(n * fm)
            if n > 2:
                bm = bmesh.new(); fell(bm, gr_, n, l * fl, ri, rnd, d * (.55 + .45 * min(1.2, G)) * (1 if art == 'wolf' else .8))
                objekt(nm + 'Fell', _fertig(bm, nm), eltern=eltern, ort=ort, mats=[S])
            return o
        vorn = -bl / 2 + .2
        teil('Bauch', s.leib, B['bauch'], (0, bl * .385, 0), 300, 1.0)
        teil('Brust', s.leib, B['brust'], (0, vorn + bl * .385 - brl * .14, .15 * G), 300, 1.25, (0, .75, -.45), d=.17)
        teil('Huefte', s.leib, hu, (0, bl * .385 + bl * .44, -.05), 190, 1.0)
        hb, hl, hh, hw = B['hals']
        s.hals = leer('Hals', s.leib, (0, vorn + bl * .385 - brl * .45, brh * .32)); s.hals0 = hw
        teil('HalsK', s.hals, (hb, hl, hh), (0, -hl * .32, .13 * hh), 190, 1.35, (0, .9, .15), d=.18)
        kb, kl, kh = B['kopf']; sb, sl, sh = B['schnauze']
        s.kopf = leer('TKopf', s.hals, (0, -hl * .66, hh * .32)); K = kb / 2.1
        teil('Schaedel', s.kopf, B['kopf'], (0, -kl * .27, .12 * K), 130, .62, (0, 1, .15))
        if art in ('wolf', 'baer', 'fuchs', 'katze'): teil('Backe', s.kopf, (kb * 1.16, kl * .53, kh * .7), (0, -.05 * K, -.18 * K), 60, .8, (0, .8, -.5))
        teil('Schnauze', s.kopf, B['schnauze'], (0, -kl * .77 - sl * .36, -.10 * K), 46 if art == 'wolf' else 0, .34, (0, 1.3, .1), d=.07)
        kasten('Nase', (sb * .46, .30 * K, .34 * K), .11 * K, eltern=s.kopf, ort=(0, -kl * .77 - sl * .87, sh * .18), mats=[mat('Nase', (.01, .01, .015), rau=.15, lack=.8)])
        s.kiefer = leer('Kiefer', s.kopf, (0, -kl * .5, -sh * .66)); ul = kl * .27 + sl * .84
        teil('Unterkiefer', s.kiefer, (sb * .85, ul * 1.04, sh * .46), (0, -ul * .52, -sh * .14))
        s.schn = (kl, sl, sh, sb, ul, K)
        if B['zaehne']:
            kasten('RachenO', (sb * .77, sl * .9, .06), .02, eltern=s.kopf, ort=(0, -kl * .77 - sl * .36, -sh * .5 - .10 * K), mats=[R]); kasten('RachenU', (sb * .64, ul * .9, .06), .02, eltern=s.kiefer, ort=(0, -ul * .5, sh * .12), mats=[R])
            s.zunge = leer('ZungeG', s.kiefer, (0, -ul * .26, sh * .2)); s.zungeo = kasten('Zunge', (sb * .44, ul * .82, .10), .05, eltern=s.zunge, ort=(0, -ul * .40, 0), mats=[ZU])
            for x in (-1, 1):
                for i in range(6):
                    g = (.40 if i == 0 else .22) * B['zaehne']
                    walze('ZahnO', .085 if i == 0 else .06, g, r2=0, n=8, eltern=s.kopf, ort=(x * (.30 if i == 0 else .41) * sb, -kl * .77 - sl * (.77 - i * .165), -sh * .5 - .10 * K - g / 2 + .05), dreh=(math.pi, 0, 0), mats=[Z])
                    walze('ZahnU', .07 if i == 0 else .05, g * .8, r2=0, n=8, eltern=s.kiefer, ort=(x * (.24 if i == 0 else .33) * sb, -ul * (.92 - i * .14), sh * .11 + g * .3), mats=[Z])
        s.augen, s.ohren = [], []
        for x in (-1, 1):
            pk = [(-.30, .05), (-.08, .17), (.20, .10), (.30, -.04), (.02, -.13)]
            e = flaeche('Auge', [(a * K, b * K) for a, b in pk] if x > 0 else [(-a * K, b * K) for a, b in pk][::-1], .05, eltern=s.kopf, ort=(x * kb * .276, -kl * .785, kh * .22), dreh=(-.12, 0, x * .16), mats=[A]); s.augen.append(e)
            o = leer('Ohr', s.kopf, (x * kb * .34, .15 * K, kh * .5)); s.ohren.append(o)
            if B['ohr'] == 'spitz': walze('OhrK', .62 * K, 1.45 * K, r2=.02, n=4, eltern=o, ort=(0, 0, .50 * K), dreh=(-.12, x * .18, 0), mats=[S]).scale = (1, .42, 1)
            else: kugel('OhrK', .48 * K, eltern=o, ort=(x * .1, 0, .22 * K), skal=(1, .5, 1), mats=[S])
        if B.get('geweih'): geweih(leer('GeweihG', s.kopf, (0, -.2, kh * .5)), S, .82)
        if B.get('maehne'):
            bm = bmesh.new()
            for i in range(60):
                y = -hl * .8 + hl * 1.0 * i / 60; bmesh.ops.create_cone(bm, cap_ends=False, segments=5, radius1=.16, radius2=0, depth=1.1, matrix=Matrix.Translation((rnd.uniform(-.12, .12), y, hh * .62)) @ Matrix.Rotation(-.9 + rnd.uniform(-.3, .3), 4, 'X') @ Matrix.Rotation(rnd.uniform(-.4, .4), 4, 'Y'))
            objekt('Maehne', _fertig(bm, 'M'), eltern=s.hals, mats=[S])
        s.beine = []; vy, hy = vorn + bl * .385 - brl * .02, bl * .385 + bl * .46
        for nm, x, y in (('VR', -1, vy), ('VL', 1, vy), ('HR', -1, hy), ('HL', 1, hy)):
            b = leer('B' + nm, s.leib, (x * bb * .41, y, -bh * .2)); teil('Ober' + nm, b, (dick, dick * 1.19, oben), (0, 0, -oben * .36), 34, .7, (0, .7, -.5))
            k = leer('K' + nm, b, (0, 0, -oben * .83)); teil('Unter' + nm, k, (dick * .63, dick * .70, unten), (0, 0, -unten * .43), 12, .5, (0, .8, -.3))
            f = leer('F' + nm, k, (0, 0, -unten * .94)); kasten('Pfote', (dick * .95, dick * 1.28, .48 * min(1, dick)), .2 * min(1, dick), eltern=f, ort=(0, -.24 * dick, -.20 * min(1, dick)), mats=[S])
            if B['zaehne']:
                for i in range(3): walze('Kralle', .07, .32, r2=0, n=7, eltern=f, ort=((-.3 + i * .3) * dick, -.94 * dick, -.32), dreh=(math.pi / 2, 0, 0), mats=[Z])
            s.beine.append((b, k, f))
        s.schwanz = []; e = s.leib; o = (0, bl * .385 + bl * .60, hu[2] * .28); sd = B['schwanz']; L_ = 1.2 * G ** .7
        for i in range(4):
            e = leer('Schw%d' % i, e, o); s.schwanz.append(e); d = sd * (1 - .13 * i) if art != 'fuchs' else sd * (.7, 1, 1.05, .6)[i]
            teil('SchwT%d' % i, e, (d, L_, d), (0, L_ * .42, 0), 46, .9, (0, 1, .1)); o = (0, L_ * .79, 0)
        s.steh()

    # ---- Haltungen
    def _bein(s, i, o, k=0., f=0.):
        b, kn, fu = s.beine[i]; b.rotation_euler = (o, 0, 0); kn.rotation_euler = (k, 0, 0); fu.rotation_euler = (f, 0, 0)

    def steh(s, t=0, maul=0.05, kopf=(0, 0, 0), wedeln=0., hals=(0, 0, 0)):
        s.leib.location = (0, 0, s.hoehe + .05 * math.sin(t * 2.2)); s.leib.rotation_euler = (0, 0, 0)
        for i in range(4): s._bein(i, .08 if i < 2 else -.12, -.10 if i < 2 else .22, .02 if i < 2 else -.10)
        s.hals.rotation_euler = (hals[0] - s.hals0, hals[1], hals[2]); s.kopf.rotation_euler = (kopf[0] + s.hals0 * .85, kopf[1], kopf[2]); s.kiefer.rotation_euler = (maul, 0, 0)
        for i, q in enumerate(s.schwanz): q.rotation_euler = ((-.25, .1, .1, .05)[i] if s.art != 'katze' else (.9, .35, .2, -.3)[i], 0, wedeln * math.sin(t * 13 - i * .7) * .5)

    def geh(s, t, tempo=1.1, weite=.42, maul=.05):
        s.steh(t, maul); p = t * tempo * 2 * math.pi
        for i, v in enumerate((0, math.pi, math.pi * 1.25, math.pi * .25)):
            a = math.sin(p + v); s._bein(i, a * weite, max(0, math.cos(p + v)) * (-.6 if i < 2 else .7), 0)
        s.leib.location.z += .07 * math.sin(p * 2); s.kopf.rotation_euler.x += .06 * math.sin(p * 2)

    def galopp(s, t, tempo=2.3, maul=.55):
        p = t * tempo * 2 * math.pi; h = s.hoehe
        s.leib.location = (0, 0, h * 1.01 + h * .128 * math.sin(p)); s.leib.rotation_euler = (.15 * math.cos(p), 0, 0)
        for i, v in enumerate((0, .55, 2.7, 3.2)):
            a = math.sin(p + v); s._bein(i, a * .95, (max(0, math.cos(p + v)) * (-1.2 if i < 2 else 1.1)), .3 * a)
        s.hals.rotation_euler = (.16 - .14 * math.cos(p) - s.hals0 * .7, 0, 0); s.kopf.rotation_euler = (-.10 + .10 * math.cos(p) + s.hals0 * .6, 0, 0)
        s.kiefer.rotation_euler = (maul + .10 * math.sin(p * 2), 0, 0)
        for i, q in enumerate(s.schwanz): q.rotation_euler = (-.05 + .22 * math.sin(p - i * .8), 0, .1 * math.sin(p * .5 - i))

    def sprung(s, x=1.0, maul=.8):
        """Gestreckt in der Luft."""
        s.leib.rotation_euler = (.12 * x, 0, 0)
        s._bein(0, -1.25 * x, -.15, -.5); s._bein(1, -1.05 * x, -.25, -.5); s._bein(2, 1.0 * x, .35, .6); s._bein(3, .8 * x, .5, .6)
        s.hals.rotation_euler = (.05 - s.hals0 * .6, 0, 0); s.kopf.rotation_euler = (-.10 + s.hals0 * .5, 0, 0); s.kiefer.rotation_euler = (maul, 0, 0)
        for i, q in enumerate(s.schwanz): q.rotation_euler = (.12, 0, 0)

    def sitz(s, x, t=0, maul=0.05, kopf=(0, 0, 0), wedeln=0.):
        """x = 0 steht, x = 1 sitzt."""
        s.steh(t, maul, kopf, wedeln); h = s.hoehe / 4.3
        s.leib.rotation_euler = (.62 * x, 0, 0); s.leib.location = (0, .9 * x * h, s.hoehe - .95 * x * h + .04 * math.sin(t * 2.4))
        for i in (0, 1): s._bein(i, -.62 * x + .08 * (1 - x), -.10 * (1 - x), .0)
        for i in (2, 3): s._bein(i, -1.75 * x, 1.95 * x, -.85 * x)
        s.hals.rotation_euler.x += -.38 * x; s.schwanz[0].rotation_euler.x -= .5 * x

    def lieg(s, x, t=0, maul=.03, kopf=(0, 0, 0), wedeln=0.):
        """x = 1 liegt flach, Kopf auf den Pfoten."""
        s.steh(t, maul, kopf, wedeln); z = s.B['bauch'][2] * .52
        s.leib.location = (0, 0, s.hoehe + (z - s.hoehe) * x + .07 * x * math.sin(t * 1.7)); s.leib.rotation_euler = (-.05 * x, 0, 0)
        for i in (0, 1): s._bein(i, -1.42 * x + .08 * (1 - x), -.10, -.05)
        for i in (2, 3): s._bein(i, -1.30 * x - .12 * (1 - x), 2.35 * x + .2 * (1 - x), -1.0 * x)
        s.hals.rotation_euler.x += .42 * x; s.kopf.rotation_euler.x += -.28 * x; s.schwanz[0].rotation_euler.x += .55 * x

    def ruecken(s, x, t=0, strampeln=1.0):
        """Rollt auf den Rücken und strampelt."""
        s.steh(t, .35 * x); z = s.B['bauch'][2] * .55
        s.leib.rotation_euler = (0, math.pi * .96 * x, 0); s.leib.location = (0, 0, s.hoehe + (z - s.hoehe) * x + .5 * math.sin(math.pi * x))
        for i in range(4): s._bein(i, (-.35 if i < 2 else .25) * x + .28 * x * strampeln * math.sin(t * 9 + i * 1.7), (-1.1 if i < 2 else 1.0) * x, 0)
        s.kopf.rotation_euler = (.25 * x, .16 * math.sin(t * 5) * x, .2 * x * math.sin(t * 3)); s.kiefer.rotation_euler = (.35 * x, 0, 0)

    def verbeug(s, x, t=0):
        """Vorderbeine gestreckt am Boden, Kopf tief."""
        s.steh(t); h = s.hoehe / 4.3
        s.leib.rotation_euler = (-.40 * x, 0, 0); s.leib.location = (0, -.2 * x * h, s.hoehe - 1.15 * x * h)
        for i in (0, 1): s._bein(i, -.98 * x + .08 * (1 - x), -.05, 0)
        for i in (2, 3): s._bein(i, .28 * x - .12 * (1 - x), .22, -.1)
        s.hals.rotation_euler.x += .55 * x; s.kopf.rotation_euler.x += -.05 * x

    def blinzel(s, zu):
        for e in s.augen: e.scale = (1, 1, max(.04, 1 - zu))

    def augenmat(s, m):
        for e in s.augen: e.data.materials.clear(); e.data.materials.append(m)

    def zunge_raus(s, x, hoch=0.):
        s.zunge.scale = (1 + .25 * min(1, x), 1 + .55 * x, 1); s.zunge.rotation_euler = (-hoch, 0, 0)


Wolf = lambda name='Brutus', saat=4, **kw: Tier('wolf', saat=saat, **kw)


class Kraehe:
    """Länge ca. 1,6. Flügel schlagen um die Längsachse."""

    def __init__(s, gr=1.0):
        S = schattenmat(); A = leuchtmat('TierAuge0.80.9', (.80, .93, 1), 9); s.wurzel = leer('Kraehe'); s.wurzel.scale = (gr,) * 3
        kasten('KR', (.42, 1.0, .40), .18, eltern=s.wurzel, mats=[S]); s.kopf = leer('KrK', s.wurzel, (0, -.58, .16)); kugel('KK', .24, eltern=s.kopf, mats=[S]); walze('Schnabel', .09, .42, r2=.01, n=6, eltern=s.kopf, ort=(0, -.36, -.02), dreh=(math.pi / 2, 0, 0), mats=[S])
        for x in (-1, 1): kugel('KA', .05, eltern=s.kopf, ort=(x * .17, -.14, .06), n=10, mats=[A])
        flaeche('KS', [(-.08, 0), (.08, 0), (.24, .75), (-.24, .75)], .03, eltern=s.wurzel, ort=(0, .42, .02), dreh=(-math.pi / 2, 0, 0), mats=[S])
        s.fl = []
        for x in (-1, 1):
            a = leer('KF', s.wurzel, (x * .16, -.05, .10)); b = leer('KF2', a, (x * .72, 0, 0)); s.fl.append((a, b, x))
            q = [(0, -.28), (.74, -.34), (.74, .30), (0, .34)]; p = [(0, -.34), (.55, -.30), (1.0, .02), (.78, .12), (.70, .34), (.48, .22), (.36, .44), (.16, .28), (0, .30)]
            for e, v in ((a, q), (b, p)): flaeche('KFl', [(x * u, w) for u, w in v], .03, eltern=e, dreh=(-math.pi / 2, 0, 0), mats=[S])

    def flieg(s, t, tempo=3.2, ph=0.):
        w = math.sin((t * tempo + ph) * 2 * math.pi)
        for a, b, x in s.fl: a.rotation_euler = (0, -x * (.15 + .75 * w), 0); b.rotation_euler = (0, -x * (-.1 + .55 * math.sin((t * tempo + ph) * 2 * math.pi - .9)), 0)

    def gelandet(s, x=1.0, t=0):
        for a, b, x_ in s.fl: a.rotation_euler = (0, x_ * 1.25 * x, x_ * .5 * x); b.rotation_euler = (0, x_ * .25 * x, -x_ * 1.1 * x)
        s.kopf.rotation_euler = (.5 * x, 0, .3 * math.sin(t * 3))


class Maus:
    """Pias Maus. Körperhöhe ca. 1, blickt nach -Y."""

    def __init__(s, gr=.62):
        S = schattenmat('MausSchatten', staerke=1.1); A = leuchtmat('TierAuge0.80.9', (.80, .93, 1), 9); s.wurzel = leer('Maus'); s.wurzel.scale = (gr,) * 3; s.leib = leer('MLeib', s.wurzel)
        kugel('MK', .42, eltern=s.leib, ort=(0, .1, .42), skal=(.92, 1.05, 1.0), mats=[S]); s.kopf = leer('MKopf', s.leib, (0, -.16, .86)); kugel('MKo', .36, eltern=s.kopf, skal=(1, 1.05, .92), mats=[S]); walze('MSch', .17, .30, r2=.05, n=14, eltern=s.kopf, ort=(0, -.42, -.06), dreh=(math.pi / 2, 0, 0), mats=[S])
        kugel('MN', .06, eltern=s.kopf, ort=(0, -.58, -.05), n=10, mats=[mat('MausNase', (.9, .35, .45), rau=.3, leucht=.3)])
        s.ohren, s.augen, s.arme = [], [], []
        for x in (-1, 1):
            o = leer('MO', s.kopf, (x * .27, .06, .26)); walze('MOh', .30, .06, rund=.02, n=26, achse='Y', eltern=o, ort=(x * .10, 0, .14), mats=[S]); walze('MOi', .20, .03, n=22, achse='Y', eltern=o, ort=(x * .10, -.035, .14), mats=[mat('MausOhr', (.16, .07, .14), rau=.6, leucht=.12)]); s.ohren.append(o)
            s.augen.append(kugel('MA', .075, eltern=s.kopf, ort=(x * .16, -.30, .07), skal=(.8, .7, 1.2), n=12, mats=[A]))
            a = leer('MArm', s.leib, (x * .28, -.20, .52)); rohr('MAr', [(0, 0, 0), (x * .05, -.14, -.10), (x * .02, -.26, -.10)], .055, eltern=a, mats=[S]); kugel('MHa', .075, eltern=a, ort=(x * .02, -.28, -.10), n=10, mats=[S]); s.arme.append(a)
            kugel('MFu', .13, eltern=s.leib, ort=(x * .22, -.28, .07), skal=(.8, 1.5, .6), n=12, mats=[S])
        s.schw = leer('MSw', s.leib, (0, .48, .18)); rohr('MSchw', [(0, 0, 0), (.1, .35, -.05), (-.1, .7, .05), (.15, 1.05, .30), (.05, 1.25, .55)], .04, eltern=s.schw, spitz=False, mats=[S])

    def pose(s, t, winken=0., zittern=0., kopf=(0, 0, 0), huepf=0.):
        s.leib.location = (zittern * .03 * math.sin(t * 61), 0, abs(math.sin(t * 9)) * huepf + zittern * .012 * math.sin(t * 47)); s.leib.scale = (1, 1, 1 + .02 * math.sin(t * 5))
        s.kopf.rotation_euler = kopf; s.arme[0].rotation_euler = (0, 0, 0); s.arme[1].rotation_euler = (-1.5 * winken, winken * .7 * math.sin(t * 13), 0); s.schw.rotation_euler = (0, 0, .3 * math.sin(t * 3))
        for i, o in enumerate(s.ohren): o.rotation_euler = (0, (.10 * math.sin(t * 4 + i) + zittern * .1 * math.sin(t * 40)), 0)

    def lauf(s, t, tempo=5):
        s.pose(t); s.leib.rotation_euler = (.55, 0, .06 * math.sin(t * tempo * 6)); s.leib.location = (0, 0, abs(math.sin(t * tempo * 3.14)) * .16)


class Gluehwurm:
    """Ein warmer Lichtpunkt mit Flügeln. hell(x) regelt Körper und Licht."""

    def __init__(s, gr=1.0, licht_st=220, farbe=(1, .66, .18)):
        s.wurzel = leer('Gluehwurm'); s.wurzel.scale = (gr,) * 3; s.m, s.setze = leuchtregler('GW', farbe, 22); D = mat('GWk', (.05, .03, .02), rau=.4)
        kugel('GWb', .16, eltern=s.wurzel, ort=(0, .10, 0), skal=(1, 1.45, 1), mats=[s.m]); kugel('GWko', .10, eltern=s.wurzel, ort=(0, -.16, .03), mats=[D]); s.fl = []
        for x in (-1, 1):
            f = leer('GWf', s.wurzel, (x * .05, -.02, .10)); flaeche('GWfl', [(0, 0), (x * .30, .22), (x * .42, .08), (x * .25, -.06)], 0, eltern=f, dreh=(-math.pi / 2, 0, 0), mats=[leuchtmat('GWFl', (1, .8, .45), 2.2, .45)]); s.fl.append((f, x))
        s.l = licht('POINT', (0, 0, .1), licht_st, farbe, .18, eltern=s.wurzel); s.st = licht_st

    def pose(s, t, hell=1.0, schweb=.12):
        s.setze(22 * hell); s.l.data.energy = s.st * hell
        for f, x in s.fl: f.rotation_euler = (0, x * .9 * math.sin(t * 90), 0)
        return Vector((schweb * math.sin(t * 2.3), schweb * math.sin(t * 1.7 + 1), schweb * math.sin(t * 3.1)))


# ---------------------------------------------------------------- flache Schattentiere (Wal, Drache ...)
UMRISS = {
    'hirsch': [[(-.55, .10), (.25, .14), (.40, .42), (.62, .40), (.74, .28), (.52, .20), (.46, -.02), (.34, -.18), (.34, -.85), (.24, -.85), (.20, -.26), (-.34, -.28), (-.40, -.85), (-.50, -.85), (-.55, -.30)],
               [(.42, .42), (.36, .70), (.18, .78), (.20, .72), (.32, .64), (.30, .90), (.36, .90), (.42, .66), (.50, .88), (.55, .86), (.50, .60), (.66, .76), (.70, .70), (.52, .42)]],
    'wal': [[(-.95, .30), (-.80, .06), (-.52, .12), (-.20, .30), (.20, .38), (.58, .32), (.86, .10), (.90, -.12), (.72, -.30), (.30, -.38), (-.10, -.32), (-.45, -.12), (-.72, -.04), (-.98, -.16), (-.90, .06)], [(.10, -.30), (-.05, -.66), (.12, -.62), (.34, -.34)]],
    'drache': [[(-.95, -.42), (-.55, -.30), (-.10, -.16), (.14, .02), (.34, .34), (.52, .50), (.66, .48), (.92, .34), (.70, .28), (.54, .24), (.46, .02), (.36, -.24), (.46, -.44), (.62, -.60), (.44, -.62), (.28, -.42), (.06, -.44), (-.10, -.58), (.02, -.74), (-.18, -.72), (-.26, -.46), (-.55, -.44)],
               [(.02, .00), (-.18, .52), (-.62, .90), (-.56, .60), (-.74, .48), (-.50, .36), (-.58, .16), (-.34, .12), (-.28, -.10)], [(.54, .50), (.44, .72), (.60, .53)]],
    'fuchs': [[(-.95, .05), (-.60, .26), (-.35, .06), (.20, .10), (.36, .44), (.44, .26), (.56, .44), (.62, .20), (.90, .04), (.56, -.06), (.36, -.24), (.36, -.72), (.26, -.72), (.16, -.28), (-.30, -.30), (-.34, -.72), (-.46, -.72), (-.46, -.22), (-.70, -.10)]],
    'eule': [[(-.34, .60), (-.24, .44), (.24, .44), (.34, .60), (.42, .20), (.52, -.10), (.38, -.46), (.12, -.62), (-.12, -.62), (-.38, -.46), (-.52, -.10), (-.42, .20)]],
    'hase': [[(-.55, -.55), (.48, -.55), (.56, -.44), (.34, -.34), (.42, -.06), (.60, .04), (.62, .22), (.44, .36), (.40, .80), (.30, .84), (.26, .40), (.18, .38), (.10, .78), (.00, .78), (.06, .32), (.04, .12), (-.30, .14), (-.58, -.10), (-.66, -.34)]],
    'krake': [[(-.30, .10), (-.34, .44), (-.16, .70), (.16, .70), (.34, .44), (.30, .10), (.62, -.10), (.84, .06), (.80, -.20), (.44, -.30), (.62, -.62), (.34, -.50), (.20, -.20), (.14, -.72), (.0, -.30), (-.14, -.72), (-.20, -.20), (-.34, -.50), (-.62, -.62), (-.44, -.30), (-.80, -.20), (-.84, .06), (-.62, -.10)]],
}
AUGE = {'hirsch': (.53, .33), 'wal': (.62, .06), 'drache': (.64, .40), 'fuchs': (.55, .16), 'eule': (.14, .22), 'hase': (.44, .20), 'krake': (.12, .36)}


class Flachtier:
    """Schattentier als dicker Scherenschnitt in der XZ-Ebene, Kopf nach +X."""

    def __init__(s, art, gr=2.0, dicke=.10, eltern=None, mat_=None, augenfarbe=(.80, .93, 1)):
        s.wurzel = leer('Flach_' + art, eltern); s.wurzel.scale = (gr,) * 3; S = mat_ or schattenmat(); s.teile = []
        for i, p in enumerate(UMRISS[art]):
            dreh = Vector((.02, 0, .0)) if art == 'drache' and i == 1 else Vector((0, 0, 0)); e = leer('FT', s.wurzel, dreh)
            o = flaeche('FTf', [(x - dreh.x, z - dreh.z) for x, z in p], dicke / gr, eltern=e, ort=(0, -dicke / gr / 2, 0), mats=[S]); b = o.modifiers.new('b', 'BEVEL'); b.width = .012; b.segments = 2; s.teile.append(e)
        x, z = AUGE[art]; A = leuchtmat('FlachAuge%.1f' % augenfarbe[0], augenfarbe, 8); s.auge = leer('FTa', s.wurzel, (x, 0, z))
        kugel('FTau', .045, eltern=s.auge, skal=(1, 1.6, 1), n=12, mats=[A])
        if art == 'eule': kugel('FTau2', .045, eltern=s.auge, ort=(-.28, 0, 0), skal=(1, 1.6, 1), n=12, mats=[A])
        s.art = art

    def pose(s, t, tempo=1.6):
        if s.art == 'drache': s.teile[1].rotation_euler = (0, .35 * math.sin(t * tempo * 6), 0); s.teile[1].scale = (1, 1, .75 + .35 * math.cos(t * tempo * 6))

    def blinzel(s, zu): s.auge.scale = (1, 1, max(.05, 1 - zu))


def alles_faerben(wurzel, m):
    for o in wurzel.children_recursive:
        if o.type in ('MESH', 'CURVE', 'FONT'): o.data.materials.clear(); o.data.materials.append(m)


class Biest(Tier):
    """Wolfsmaul, Hirschgeweih, Drachenflügel, einunddreißig Paar Augen, und alle weinen."""

    def __init__(s, gr=2.4, saat=9):
        super().__init__('wolf', gr=gr, saat=saat, mat_=schattenmat('BiestS', (.42, .16, .95), 1.0), fellmenge=.9); rnd = random.Random(saat)
        geweih(leer('GW', s.kopf, (0, -.15, .7)), s.S, 1.15, 5)
        s.fluegel = []
        for x in (-1, 1):
            a = leer('BF', s.leib, (x * .9, .3, 1.3)); b = leer('BF2', a, (x * 3.6, 0, 1.5)); s.fluegel.append((a, b, x))
            rohr('BFa', [(0, 0, 0), (x * 1.9, .1, 1.1), (x * 3.6, 0, 1.5)], .20, eltern=a, mats=[s.S]); flaeche('BFh', [(0, 0), (x * 3.6, 1.5), (x * 3.3, -1.9), (x * 1.9, -1.2), (x * .6, -1.9)], .05, eltern=a, mats=[s.S])
            for dx, dz in ((4.6, .2), (3.9, -2.2), (1.9, -3.5)): rohr('BFs', [(0, 0, 0), (x * dx * .55, 0, dz * .5 + .35), (x * dx, 0, dz)], .11, eltern=b, mats=[s.S])
            flaeche('BFh2', [(0, 0), (x * 4.6, .2), (x * 3.5, -.9), (x * 3.9, -2.2), (x * 2.4, -2.0), (x * 1.9, -3.5), (x * .7, -2.6), (x * -.3, -3.4)], .05, eltern=b, mats=[s.S])
        A = s.augenm = leuchtmat('BiestAuge', (.85, .92, 1), 7); D = mat('BiestPup', (.005, .005, .01), rau=.2); s.viele = []; s.orte = []
        for i in range(29):
            for x in (-1, 1):
                tl = rnd.choice(('b', 'b', 'h', 'h', 'r', 'v')); g = rnd.uniform(.10, .24)
                if tl == 'b': e, o = s.leib, (x * 1.42, rnd.uniform(-1.9, .9), rnd.uniform(-1.1, 1.5))
                elif tl == 'v': e, o = s.leib, (x * rnd.uniform(.2, 1.2), -2.25, rnd.uniform(-1.3, .6))
                elif tl == 'h': e, o = s.hals, (x * 1.16, rnd.uniform(-1.3, .4), rnd.uniform(-.6, 1.2))
                else: e, o = s.leib, (x * 1.16, rnd.uniform(1.0, 4.2), rnd.uniform(-.8, 1.0))
                k = leer('BA', e, o); kugel('BAu', g, eltern=k, skal=(.8, .8, 1.1), n=14, mats=[A]); n = Vector((x, -.35, .1)) if tl != 'v' else Vector((x * .25, -1, .1)); kugel('BAp', g * .42, eltern=k, ort=n.normalized() * g * .72, n=10, mats=[D]); s.viele.append((k, rnd.random(), rnd.uniform(.6, 1.3)))

    def leben(s, t, fl=1.0):
        for k, p, v in s.viele: z = (t * .31 * v + p) % 1; k.scale = (1, 1, .08 if z < .05 else 1)
        for a, b, x in s.fluegel: w = math.sin(t * 3.4); a.rotation_euler = (0, -x * (.10 + .34 * w) * fl, -x * .35); b.rotation_euler = (0, -x * (.05 + .30 * math.sin(t * 3.4 - .8)) * fl, 0)
