"""Kapitel 10: Es wird Nacht, und der Anfang des Nachspiels."""
import bmesh
from szenen.werkzeug import *
from engine.basis import _fertig, _mats
from engine import figur as FI
from szenen.k07 import kino_voll, im_sessel, PLATZ_PIA, PLATZ_KON

HALTUNG.update({
    'hoch': dict(kopf=(-.62, 0, .10), rumpf=(-.05, 0, 0), armR=(.05, .14, .4), armL=(-.05, -.14, -.4)),
    'hoch_zeigt': dict(kopf=(-.58, 0, -.15), rumpf=(-.06, 0, 0), armR=(-2.55, .10, .10), ellR=.10, armL=(.05, -.14, -.4)),
    'hoch_staunt': dict(kopf=(-.66, 0, 0), rumpf=(-.08, 0, 0), armR=(-1.0, .15, .42), armL=(-.96, -.15, -.42), ellR=1.30, ellL=1.30),
    'hoch_sitzt': dict(kopf=(-.50, 0, 0), rumpf=(-.12, 0, 0), huefte=(0, 0, -1.05), beinR=-1.15, beinL=-1.0, knieR=.75, knieL=.6, armR=(.45, .2, .4), armL=(.45, -.2, -.4), ellR=.2, ellL=.2)})
MIMIK.update({'hoch': ('offen', 'o'), 'hoch_zeigt': ('offen', 'laecheln'), 'hoch_staunt': ('schock', 'o'), 'hoch_sitzt': ('offen', 'laecheln')})
SITZ = HALTUNG['hoch_sitzt']


# ------------------------------------------------------------ Himmel
def nachtwelt(hoehe=.86, kippen=-.50, mitte=.36, richtung=.40, st=1.0, band_st=1.0):
    """Himmel mit großer Milchstraße. Sie steigt in Richtung (sin, cos) von 'richtung' aus dem Meer. Gibt setze(hell, sterne) zurück:
    hell 1 = Kap Lumen ohne Nacht, 0 = dunkel; sterne 0..1 lässt einen Stern nach dem anderen aufgehen."""
    nt = bpy.context.scene.world.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new

    def M(op, a, b=None, c=None, klemm=False):
        n = N('ShaderNodeMath'); n.operation = op; n.use_clamp = klemm
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]

    def V(op, a, b):
        n = N('ShaderNodeVectorMath'); n.operation = op; L(a, n.inputs[0])
        if isinstance(b, (tuple, Vector)): n.inputs[1].default_value = tuple(b)
        else: L(b, n.inputs[1])
        return n.outputs['Value'] if op == 'DOT_PRODUCT' else n.outputs[0]

    def rausch(vek, gr, det, verz=0.):
        n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = gr; n.inputs['Detail'].default_value = det; n.inputs['Distortion'].default_value = verz; L(vek, n.inputs['Vector']); return n.outputs[0]

    def stufe(x, a, b): n = N('ShaderNodeMapRange'); n.interpolation_type = 'SMOOTHSTEP'; n.inputs[1].default_value, n.inputs[2].default_value = a, b; L(x, n.inputs[0]); return n.outputs[0]

    def farbmix(x, a, b):
        n = N('ShaderNodeMix'); n.data_type = 'RGBA'
        if isinstance(x, (int, float)): n.inputs[0].default_value = x
        else: L(x, n.inputs[0])
        for i, v in ((6, a), (7, b)):
            if isinstance(v, tuple): n.inputs[i].default_value = (*v, 1)
            else: L(v, n.inputs[i])
        return n.outputs[2]
    tc = N('ShaderNodeTexCoord').outputs['Generated']; se = N('ShaderNodeSeparateXYZ'); L(tc, se.inputs[0]); oben = M('MAXIMUM', se.outputs[2], 0); hoch = M('POWER', oben, .55)
    vh, vs = N('ShaderNodeValue'), N('ShaderNodeValue'); hell, ster = vh.outputs[0], vs.outputs[0]; hell.default_value = 0; ster.default_value = 1
    d0 = Vector((S(richtung), C(richtung), 0)); q = Vector((C(richtung), -S(richtung), 0)); auf = (Vector((0, 0, 1)) * hoehe + q * kippen).normalized(); nor = d0.cross(auf).normalized(); kern = (d0 * C(mitte) + auf * S(mitte)).normalized()
    d = M('ADD', V('DOT_PRODUCT', tc, nor), M('MULTIPLY', M('SUBTRACT', rausch(tc, 2.1, 5), .5), .26)); zk = V('DOT_PRODUCT', tc, kern); bauch = M('POWER', M('MAXIMUM', zk, 0), 7)
    gauss = lambda x, w: M('EXPONENT', M('MULTIPLY', M('POWER', M('DIVIDE', x, w), 2), -1))
    band = gauss(M('DIVIDE', d, M('MULTIPLY_ADD', bauch, .45, .72)), .185); wolken = M('MULTIPLY', stufe(rausch(tc, 4.2, 12, .7), .28, .78), M('MULTIPLY_ADD', stufe(rausch(tc, 11, 10, 1.2), .30, .66), .75, .45)); spalt = M('MULTIPLY', gauss(M('ADD', d, M('MULTIPLY', M('SUBTRACT', rausch(tc, 5.5, 8, .5), .5), .16)), .046), stufe(rausch(tc, 3.3, 6), .30, .52))
    milch = M('MULTIPLY', M('MULTIPLY', band, M('MULTIPLY_ADD', M('POWER', wolken, 1.5), 1.0, .07)), M('SUBTRACT', 1, M('MULTIPLY', spalt, .93))); milch = M('MULTIPLY', milch, M('MULTIPLY_ADD', bauch, .85, .62))
    horiz = stufe(se.outputs[2], .0, .17); w = N('ShaderNodeOutputWorld'); summe = None

    def dazu(farbe, staerke):
        nonlocal summe
        b = N('ShaderNodeBackground'); L(staerke, b.inputs[1])
        if isinstance(farbe, tuple): b.inputs[0].default_value = (*farbe, 1)
        else: L(farbe, b.inputs[0])
        if summe is None: summe = b.outputs[0]
        else: a = N('ShaderNodeAddShader'); L(summe, a.inputs[0]); L(b.outputs[0], a.inputs[1]); summe = a.outputs[0]
    dunkel = M('SUBTRACT', 1, hell)
    dazu(farbmix(hoch, (.026, .066, .185), (.004, .010, .046)), M('MULTIPLY', dunkel, M('MULTIPLY_ADD', ster, .60 * st, .40)))
    ra = N('ShaderNodeValToRGB'); el = ra.color_ramp.elements; el.new(.3); el.new(.62)
    for e, (p, c) in zip(el, [(0, (.95, .55, .28)), (.28, (.62, .36, .42)), (.62, (.24, .20, .42)), (1, (.10, .11, .30))]): e.position = p; e.color = (*c, 1)
    L(hoch, ra.inputs[0]); dazu(ra.outputs[0], M('MULTIPLY', hell, .55))
    an = M('MULTIPLY', M('MULTIPLY', ster, dunkel), horiz); dazu(farbmix(M('MULTIPLY', bauch, 1.0, klemm=True), (.20, .38, 1.0), (1.0, .50, .40)), M('MULTIPLY', M('MULTIPLY', milch, an), .58 * band_st)); dazu((.70, .16, .80), M('MULTIPLY', M('MULTIPLY', M('MULTIPLY', band, stufe(rausch(tc, 2.7, 4, .4), .52, .74)), an), .13 * band_st))
    for gr, r0, r1, pot, kraft, anteil, imband in ((230, .10, .24, 2.5, 3.2, .0, 1.0), (120, .06, .15, 4, 4.5, .0, .5), (62, .025, .125, 6, 9, .0, .0), (21, .012, .085, 4, 26, .45, .0)):
        vo = N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = gr; L(tc, vo.inputs['Vector']); c = N('ShaderNodeSeparateColor'); L(vo.outputs['Color'], c.inputs[0]); rad = M('MULTIPLY_ADD', M('POWER', c.outputs[0], pot), r1, r0)
        s_ = M('POWER', M('MAXIMUM', M('SUBTRACT', 1, M('DIVIDE', vo.outputs['Distance'], rad)), 0), 1.5); auf_ = M('MULTIPLY', M('SUBTRACT', M('MULTIPLY', ster, 1.3), c.outputs[1]), 4, klemm=True); s_ = M('MULTIPLY', M('MULTIPLY', s_, auf_), M('MULTIPLY', dunkel, horiz))
        if imband: s_ = M('MULTIPLY', s_, M('MULTIPLY_ADD', milch, 1.5 * imband, 1 - imband))
        if anteil: s_ = M('MULTIPLY', s_, M('GREATER_THAN', c.outputs[0], anteil))
        dazu(farbmix(c.outputs[2], (.62, .80, 1), (1, .88, .72)), M('MULTIPLY', s_, kraft))
    L(summe, w.inputs[0])

    def setze(hell_=0., sterne=1.): hell.default_value = float(hell_); ster.default_value = float(sterne)
    return setze


NEBELNACHT = (.020, .038, .11)


def dunst_umfaerben():
    """Findet den Dunst in allen Materialien und gibt setze(farbe) zurück."""
    alt = DUNST['farbe']; L_ = [n.inputs[0] for m in bpy.data.materials if m.node_tree for n in m.node_tree.nodes if n.type == 'EMISSION' and not n.inputs[0].is_linked and all(abs(a - b) < 1e-4 for a, b in zip(n.inputs[0].default_value[:3], alt))]
    def setze(c):
        for s in L_: s.default_value = (*c, 1)
    return setze


def glut(*namen):
    """Regelt Leuchtmaterialien über ihren Namen: setze(x) relativ zum Aufbau."""
    L_ = [(n.inputs[1], n.inputs[1].default_value) for k in namen for m in bpy.data.materials if m.name == k and m.node_tree for n in m.node_tree.nodes if n.type == 'EMISSION' and not n.inputs[1].is_linked]
    def setze(x):
        for s, v in L_: s.default_value = v * x
    return setze


def laterne_aus(n): n.licht.data.energy = 0; n.flamme.scale = (.001,) * 3; glut('LaternenGlut')(0); return n
def sonnen(): return [(o, o.data.energy) for o in bpy.context.scene.objects if o.type == 'LIGHT' and o.data.type == 'SUN']


class Menschen:
    """Publikum, das auch in einem versetzten Ort an seinem Platz bleibt."""

    def __init__(s, plaetze, haltungen, anzahl, saat): s.p = Publikum(plaetze, haltungen, anzahl, saat, voll=1.0); s.o = None

    def pose(s, t):
        if s.o is None: s.o = [o.location.copy() for o in s.p.g]
        s.p.pose(t)
        for o, v in zip(s.p.g, s.o): o.location = o.location + v


# ------------------------------------------------------------ Gasse
def gasse(stufen=7):
    """Gasse zum Meer hinunter, entlang +Y. Absatz k liegt bei y = 20 k (k = -1...) und ist 1,9 tiefer als der davor. Gibt dict mit aus(x) und hoehe(y)."""
    DUNST.update(farbe=(.50, .34, .34), dichte=.0032, start=30); hoehe = lambda y: -1.9 * math.floor((y + 10) / 20); netze = D.hausnetze(); rnd = random.Random(8); PF = K.stein('GassenPflaster', (.085, .095, .110), (.150, .155, .165), (.020, .024, .030), .8); regler = []; EI = eisen()
    for k in range(-1, stufen):
        z = hoehe(20 * k); kasten('GaB', (70, 20, 8), 0, ort=(0, 20 * k, z - 4), mats=[PF]); m, st = leuchtregler('GaFenster%d' % k, (1, .66, .30), 4.2); ml, sl = leuchtregler('GaLampe%d' % k, (1, .72, .36), 15); ls = []
        for s in (-1, 1):
            h = (k * 2 + (s > 0) * 3 + 1) % 5; fe = netze[h][1].copy(); fe.materials.clear(); fe.materials.append(m); vielfach('GaH%d%d' % (k, s), [netze[h][0], fe], [(s * (16.6 + rnd.uniform(0, .8)), 20 * k, z, -s * pi / 2, 2.45)])
            x, y = s * 6.9, 20 * k - 7.5; walze('GaM', .13, 7.4, n=12, ort=(x, y, z + 3.7), mats=[EI]); walze('GaMf', .32, .6, n=14, ort=(x, y, z + .3), mats=[EI]); walze('GaG', .36, .85, r2=.46, n=10, ort=(x, y, z + 7.8), mats=[ml]); walze('GaD', .62, .5, r2=.08, n=10, ort=(x, y, z + 8.5), mats=[EI]); walze('GaU', .42, .12, n=10, ort=(x, y, z + 7.35), mats=[EI]); ls.append(licht('POINT', (x - s * .8, y, z + 7.6), 1150, (1, .66, .32), .35))
        for s in (-1, 1):
            for i in range(3): kugel('GaT', rnd.uniform(.35, .6), ort=(s * (8.0 + rnd.uniform(0, .5)), 20 * k + 1.5 + i * 1.2, z + .9), skal=(1, 1, .9), n=12, mats=[mat('Busch', (.035, .11, .05), rau=.9, korn=.8, korngroesse=7)])
            kasten('GaK', (1.3, 4.2, .8), .1, ort=(s * 8.1, 20 * k + 2.7, z + .4), mats=[K.holz()])
        regler.append((st, sl, ls))
    D.meer(-26, (.010, .030, .060), 3000, mitte=(0, 1640)); n = len(regler)

    def aus(x):
        """Lichter gehen von vorn nach hinten aus."""
        for k, (a, b, ls) in enumerate(regler):
            h = max(0., min(1., 1 - (x * (n + .3) - k) * 2.5)); a(4.2 * h); b(.02 + 15 * h)
            for l in ls: l.data.energy = 1150 * h
    return dict(aus=aus, hoehe=hoehe)


# ------------------------------------------------------------ Kaputte Lampe
GLASM = lambda: [mat('Scherbe%d' % i, c, rau=.06, lack=1, metall=.25, leucht=.10, leuchtfarbe=(.45, .66, 1)) for i, c in enumerate([(.42, .60, .78), (.20, .34, .50), (.66, .78, .88)])]


def lampe_dunkel(k):
    """Zweite Fassung der großen Lampe: dunkle, zersprungene Glasringe, ein Loch in der Mitte, Scherben im Rahmen. Gibt setze(an) zurück, an = heil und leuchtend."""
    L_ = k['projektor']; e = L_.kopf; r = L_.r; G = GLASM(); hell = [o for o in e.children if o.name.startswith(('LR.', 'LK', 'LG', 'LRk', 'LSt')) or o.name == 'LR']; hell = [o for o in hell if not o.name.startswith('LGeh')]; neu_ = []; rnd = random.Random(21); DG = mat('LampenTief', (.006, .010, .018), rau=.35, lack=.4)
    neu_.append(walze('XG', r * .97, .1, n=60, achse='Y', eltern=e, ort=(0, .30, 0), mats=[DG]))
    for i in range(5):
        rr = r * (.94 - i * .122); neu_.append(ring('XRk', rr - r * .061, r * .010, n=72, eltern=e, ort=(0, -.10 * i - .15, 0), mats=[messing()])); w = rnd.uniform(0, 1)
        while w < 2 * pi:
            b = rnd.uniform(.14, .42)
            if rnd.random() < .88 - i * .17:
                p = [(C(w) * (rr + r * .052), S(w) * (rr + r * .052)), (C(w + b * .92) * (rr + r * .052), S(w + b * .92) * (rr + r * .052)), (C(w + b * rnd.uniform(.5, .95)) * (rr - r * rnd.uniform(.0, .055)), S(w + b * .7) * (rr - r * rnd.uniform(.0, .055))), (C(w + b * .2) * (rr - r * rnd.uniform(.02, .055)), S(w + b * .2) * (rr - r * rnd.uniform(.02, .055)))]
                neu_.append(flaeche('XS', p, .10, eltern=e, ort=(0, -.10 * i - .05, 0), dreh=(rnd.uniform(-.03, .03), 0, rnd.uniform(-.03, .03)), mats=[G[rnd.randrange(3)]]))
            w += b
    for i in range(4): w = pi / 4 + i * pi / 2; neu_.append(kasten('XSt', (r * .05, .12, r * (.80 if i != 1 else .34)), .02, eltern=e, ort=(S(w) * r * (.58 if i != 1 else .78), -.75, C(w) * r * (.58 if i != 1 else .78)), dreh=(0, w, 0), mats=[messing()]))
    neu_.append(walze('XKolben', r * .11, r * .10, r2=r * .07, n=20, achse='Y', eltern=e, ort=(0, -.15, 0), mats=[messing()]))

    def setze(an):
        for o in hell: o.hide_render = not an
        for o in neu_: o.hide_render = an
    return setze


def scherben(mitte, weite, n, z0, saat=3, frei_=()):
    """Scherben am Boden."""
    G = GLASM(); rnd = random.Random(saat)
    for i in range(n):
        x, y = mitte[0] + rnd.gauss(0, weite[0]), mitte[1] + rnd.uniform(-weite[1], weite[1]); g = rnd.uniform(.10, .34)
        if any(math.hypot(x - a, y - b) < c for a, b, c in frei_): continue
        o = flaeche('SchB', [(C(w) * g * rnd.uniform(.5, 1.2), S(w) * g * rnd.uniform(.5, 1.2)) for w in (0, 1.7, 3.3, 4.9)], .05, ort=(x, y, z0 + .05), dreh=(pi / 2 + rnd.uniform(-.25, .25), 0, rnd.uniform(0, 6.3)), mats=[G[i % 3]])


def kino_nacht(sterne=True, **kw):
    """Das Kino, nachdem die Lampe geplatzt ist: dunkelblau, Sterne auf der Leinwand."""
    k = kino_voll(strahlen=False, tiere=False, leinwand=0., projektor=0., licht_=0., **kw); glut('KinoLampe')(0.04)
    if sterne: k['lw'].data.materials.clear(); k['lw'].data.materials.append(E.nachthaut('LeinwandNacht', dichte=46, hell=12, nebel=(.13, .22, .70), rand=0))
    dunst_umfaerben()((.014, .028, .080)); k['dunkel'] = lampe_dunkel(k); k['dunkel'](False); licht('AREA', (0, -32, 14), 5200, (.34, .54, 1), 18, ziel=(0, 6, 4)); licht('AREA', (-16, 10, 27), 1500, (.36, .55, 1), 12, ziel=(0, 4, 3)); licht('AREA', (18, 24, 27), 1300, (.40, .58, 1), 10, ziel=(0, 20, 6)); return k


def steg(links=False, gelaender=True):
    """Steg vor der Lampe (Boden z 9,95) wie in Kapitel 7, auf Wunsch bis zur Tür in der linken Wand."""
    H = K.holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75); H2 = K.holz('StegDielen', (.050, .026, .015), (.110, .058, .030), rau=.5, richtung=(1.2, 8, 2)); x0 = -27.6 if links else -11; kasten('Steg', (11 - x0, 7, .5), .05, ort=((11 + x0) / 2, 31.2, 9.7), mats=[H2])
    for q in ((-25, -18) if links else ()) + (-9, 0, 9): kasten('StegB', (.6, .6, 9.6), .05, ort=(q, 28.4, 4.8), mats=[eisen()])
    g = []
    if gelaender: g.append(rohr('StegG', [(x0, 28, 12.9), (11, 28, 12.9)], .12, mats=[messing()])); g += [walze('StegS', .07, 3, n=10, ort=(q, 28, 11.4), mats=[messing()]) for q in range(int(x0) + 1, 11, 2)]
    return g


def zittern(t, st): return Vector((S(t * 47) + .5 * S(t * 83 + 1), S(t * 53 + 2), .7 * S(t * 61 + 1))) * .022 * st


# ------------------------------------------------------------ Szenen
@szene(120)
def s120(z):
    a = z.s[1]; k1 = z.bei('geplatzt') + .10; g0 = z.bei('Straße') - .12; h0_ = z.bei('runter') - .28
    with Schalter() as sw: k = kino_voll(strahlen=False, tiere=False, leinwand=.5, projektor=1.25, licht_=.8)
    kl = glut('KinoLampe'); wechsel = lampe_dunkel(k); blau = [licht('AREA', (-10, 12, 27), 0, (.34, .54, 1), 12, ziel=(0, 32, 14)), licht('AREA', (9, 14, 20), 0, (.40, .60, 1), 7, ziel=(0, 36, 16))]; LO = Vector((0, 36, 17)); rnd = random.Random(7); dk = mat('Riss', (.01, .006, .004), rau=1, dunst=False); risse = []
    for i in range(15):
        w = i * 2 * pi / 15 + rnd.uniform(-.15, .15); r = .25; p = Vector((C(w) * r + 1.1, 0, S(w) * r + .8)); j = 0
        while r < 6.0:
            w += rnd.uniform(-.28, .28); r += rnd.uniform(.6, 1.25); q = Vector((C(w) * r + 1.1 * (1 - r / 7), 0, S(w) * r + .8 * (1 - r / 7)))
            if math.hypot(q.x, q.z) < 6.0: y = 36 - .95; risse.append((rohr('Ri', [(p.x, y, 17 + p.z), (q.x, y, 17 + q.z)], .045 * (1.25 - r / 8), mats=[dk]), .10 + .75 * (r / 6.2) ** 1.3 + rnd.uniform(0, .08)))
            p = q; j += 1
    G = GLASM(); sp = [E.Teilchen((rnd.uniform(-2.5, 2.5), 34.4, 17 + rnd.uniform(-2.5, 2.5)), 34, k1, 21, 'brocken', groesse=.34, richtung=(0, -1.0, .10), streu=.55, schwer=8, saat=s, mats=G, dauer=1.5) for s in range(4)]; fu = E.Teilchen((0, 34, 17), 70, k1, 20, 'funken', richtung=(0, -1, .1), streu=.8, schwer=7, saat=9, groesse=.10); dr = E.druckring((0, 33.6, 17), k1, 11, .5, (1, .86, .6), 2.2, achse=(0, 0, 0)); steg(gelaender=False)
    with Ort((0, 0, -900)):
        ku = D.kueste('hell'); T = ku['turm']
    st_ = {o.name: o for o in bpy.context.scene.objects}; so = sonnen(); mond = licht('SUN', (0, 0, 200), 0, (.5, .66, 1), .1, ziel=(40, 90, 0)); fenster = glut('SchulFenster', 'TurmFenster'); boote = glut('Bootslicht')
    with Ort((7000, 0, 0)): ga = gasse(); pl = [(-3.4, 9.0, 1.0, .2), (2.9, 12.5, -1.9, -.2), (-1.0, 19, -1.9, .1), (4.2, 24, -1.9, -.4), (-4.1, 31, -3.8, .4), (1.2, 36, -3.8, 0), (-2.2, 47, -3.8, .3), (3.1, 53, -5.7, -.2)]; pl = [(x, y, ga['hoehe'](y), d) for x, y, _, d in pl]; pu = Menschen(pl, ('steht', 'staunt', 'mund_zu', 'steht'), 8, 5); fl = licht('AREA', (-6, -16, 16), 1500, (.42, .60, 1), 8, ziel=(0, 8, 2))
    setze = nachtwelt(); farbe = dunst_umfaerben(); HELL = Vector((.50, .34, .34)); NACHT = Vector(NEBELNACHT) * .7

    def pose(t):
        boote(1 - rampe_(t, z.d - 1.1, z.d - .7)); k['pose'](t); heil = t < k1; x = 0 if heil else 1; f = 1 + .25 * weich(t, .1, k1) + .22 * S(t * 47) * weich(t, .4, k1); sw.setze(1 if heil else max(0, 1 - (t - k1) / .30) * .5); k['projektor'].setze(.50 * f if heil else 0); k['leinwand'](.5 if heil else 0); kl(1 if heil else max(.03, 1 - (t - k1) / .25)); wechsel(heil)
        for l, e in zip(blau, (2600, 1500)): l.data.energy = e * weich(t, k1 + .05, k1 + .4)
        for o, s in risse: o.hide_render = not (s * k1 / .95 <= t < k1)
        for s in sp: s.pose(t)
        fu.pose(t); dr(t)
        q = 0. if t < a else (.02 + .46 * weich(t, a + .05, g0) if t < g0 else .42 + .62 * misch(0, 1, rampe_(t, h0_ - .1, z.d - .28))); ku['aus'](q); T['setze'](0); fenster(max(.0, 1 - 5 * max(0, t - a - .1)) if t > a else 1)
        d = 0 if t < a else (.60 + .25 * weich(t, a, g0) if t < g0 else (.66 + .30 * weich(t, g0, h0_) if t < h0_ else .86 + .14 * weich(t, h0_, z.d - .6))); setze((1 - d) ** 1.6, 0)
        if t >= a: farbe(HELL.lerp(NACHT, d ** .7))
        else: farbe((.050, .022, .045))
        for o, e in so: o.data.energy = e * (1 - d)
        mond.data.energy = 1.5 * d; ga['aus'](rampe_(t, g0 + .05, h0_ - .12) * 1.02 if t < h0_ else 1); pu.pose(t)
    z.cam(0, (4.6, 22.5, 14.5), (.3, 36, 16.9), (3.8, 23.6, 14.9), (.3, 36, 17.0), linse=34)
    U = -900
    z.cam(a, (-78, -178, U + 138), (66, 16, U + 62), (-64, -164, U + 130), (74, 18, U + 56), linse=32)
    z.cam(g0, (7001.2, -9.5, 7.6), (7000, 30, .8), (7000.8, -7.4, 7.2), (7000, 30, .9), linse=27)
    z.cam(h0_, (262, -92, U + 30), (112, 24, U + 24), (252, -90, U + 24), (112, 22, U + 22), linse=33)
    z.nachher = lambda t: dict(blitz=.9 * math.exp(-9 * (t - k1)) if t >= k1 and t < a else 0.)
    return pose


def rampe_(t, a, b): return 0. if t <= a else 1. if t >= b else (t - a) / (b - a)


@szene(121)
def s121(z):
    a, b = 1.28, 2.42; rnd = random.Random(4); da = D.daecher('nacht'); da['fenster'](.0); da['turm']['setze'](0); glut('TurmFenster')(0); auf_ = []
    hin = [(x, y, zz + .30 - .62, pi + rnd.uniform(-.25, .25)) for x, y, zz in da['plaetze'] for _ in (0,) if 48 < y < 125]; hin += [(x + 2.3, y, zz + .30 - .62, pi + rnd.uniform(-.3, .3)) for x, y, zz in da['plaetze'][::2] if 48 < y < 125]; Menschen(hin, ('hoch_sitzt',), 6, 12)
    fam = []; leute = [('Vater', 'fackel', ('stachel', (.10, .05, .02)), (.66, .34, .18), -5.6, .0, 1.0), ('Tochter', 'laterne', ('zopf', (.05, .022, .012)), (.66, .34, .18), -3.05, .0, .70), ('Mutter', 'leuchtfeuer', ('bob', (.06, .025, .012)), (.42, .20, .11), -.55, .0, 1.0), ('Opa', 'fackel', ('wuschel', (.72, .72, .74)), (1., .62, .46), 3.9, 0, 1.0)]
    for name, rang_, haar, haut, x, y, gr in leute: f = Figur(name, rang_, haar=haar, haut=haut, saat=len(name)); f.wurzel.scale = (gr,) * 3; grund(f, ort=(x, y, .28 - .60 * gr), drehung=pi, **SITZ); f.mimik('offen', 'laecheln'); fam.append(f)
    [setattr(o.data, 'energy', 1.5) for o, _ in sonnen()]; licht('AREA', (-9, 9, 7), 1100, (.50, .68, 1), 5, ziel=(-1, 0, 2.5)); licht('AREA', (9, -12, 9), 420, (1, .70, .46), 5, ziel=(-1, 0, 2)); stm, sts = leuchtregler('Schnuppe', (.85, .93, 1), 0); sn = walze('Schn', .001, 46, r2=.30, n=8, mats=[stm]); sd = Vector((-.80, .10, -.42)).normalized(); sn.rotation_mode = 'QUATERNION'; sn.rotation_quaternion = sd.to_track_quat('Z', 'Y')
    with Ort((7000, 0, 0)):
        ga = gasse(); ga['aus'](1.1); vater = Figur('Mann', 'fackel', haar=('stachel', (.30, .10, .03)), haut=(1., .60, .42), saat=4); kind = Figur('Kind', 'laterne', haar=('wuschel', (.62, .36, .12)), haut=(1, .64, .46), saat=6); kind.wurzel.scale = (.56,) * 3; frau = Figur('Frau', 'leuchtfeuer', haar=('lang', (.05, .025, .015)), haut=(.42, .20, .11), saat=9); oma = Figur('Oma', 'kerze', haar=('dutt', (.74, .74, .78)), haut=(.95, .58, .42), saat=3)
        pl = [(x, y, ga['hoehe'](y), d) for x, y, d in ((-5.0, 11.5, .25), (4.9, 11, -.25), (1.5, 14.5, .05), (-2.0, 17, .15), (4.2, 20, -.2), (-4.9, 22, .3), (.9, 24, 0), (-1.9, 30, .1), (3.7, 32, -.2), (-4.6, 38, .2), (1.1, 42, 0), (-2.6, 51, .1), (3.4, 54, -.1))]; pu = Menschen(pl, ('hoch', 'hoch_zeigt', 'hoch_staunt', 'hoch'), 8, 5); w1 = licht('AREA', (-6, -9, 9), 1500, (1, .70, .44), 4, ziel=(0, 3, 4.5)); licht('AREA', (8, 14, 15), 1500, (.46, .66, 1), 5, ziel=(0, 3, 4)); licht('AREA', (0, 10, 26), 2200, (.42, .60, 1), 14, ziel=(0, 18, 0)); licht('AREA', (5, -8, 3), 420, (1, .78, .56), 3, ziel=(0, 3, 4.5))
    X = 7000; VO, FO, OO = Vector((X - .9, 3.2, 0)), Vector((X + 3.1, 3.9, 0)), Vector((X - 4.5, 4.6, 0)); grund(vater, ort=VO, drehung=.12); grund(frau, ort=FO, drehung=-.14); grund(oma, ort=OO, drehung=.20); br = sonnenbrille(vater.kopf); setze = nachtwelt(); dunst_umfaerben()(NEBELNACHT); HI = Vector((X + 1, -30, 26))
    bq = br.location.copy(); k = a + .42

    def pose(t):
        setze(0, misch(.10, .80, weich(t, .0, a)) if t < a else 1); pu.pose(t)
        lebe(vater, t); schau(vater, HI, .95); vater.kopf.rotation_euler.x += .10; kx = weich(t, k, k + .34); br.location = bq + Vector((0, .05 * kx, .50 * kx)); br.rotation_euler = (-.62 * kx, 0, 0); h = basis_matrix(vater.kopf) @ Vector((-.92, -.62, .62 + .50 * kx)); greif(vater, 'R', h, x=weich(t, a - .2, a + .25) * (1 - weich(t, k + .55, k + 1.0))); vater.mimik('offen' if kx > .6 else bl(vater, t), 'o' if kx > .3 else 'strich')
        lebe(kind, t * 1.2, **{**HALTUNG['sitzt'], 'kopf': (-.45, 0, 0)}); kind.wurzel.location = VO + Vector((1.44, .28, 3.72)); kind.wurzel.rotation_euler = (0, 0, .05); greif(kind, 'R', kind.wurzel.location + Vector((-.25 + .05 * S(t * 5), -1.0, 2.9)), x=weich(t, .1, .55)); schau(kind, HI, .9); kind.mimik('froh' if t > .7 else 'offen', 'grins' if t > .7 else 'o'); greif(vater, 'L', VO + Vector((1.75, -1.05, 2.75)))
        lebe(frau, t); schau(frau, HI, .95); frau.kopf.rotation_euler.x -= .15; u = weich(t, .15, .8); greif(frau, 'R', FO + Vector((-.42, -.95, 3.55)), x=u); frau.mimik(bl(frau, t), 'o'); lebe(oma, t); schau(oma, HI, .95); oma.kopf.rotation_euler.x -= .15; oma.mimik('offen' if t < .5 else 'froh', 'laecheln' if t > .5 else 'strich')
        for i, f in enumerate(fam): lebe(f, t + i, wind=.12, **{**SITZ, 'kopf': (-.52 - .04 * S(t + i), 0, (.35, -.1, .25, -.2)[i])})
        v, tc, mu, op = fam; greif(tc, 'L', rel((-3.05, 0, -.14), pi, 1.35, -.9, 4.6), x=weich(t, b + .25, b + .8)); greif(mu, 'L', (-3.0, -.75, 1.55), x=.9)
        s = (t - b - 1.1) / .75; on = 0 < s < 1; sn.hide_render = not on; sn.location = Vector((62, 330, 205)) + sd * 210 * s; sts(8 * S(pi * max(0, min(1, s))))
    z.cam(0, (X + .3, -6.6, 3.1), (X - .2, 6, 6.2), (X + .2, -6.0, 3.0), (X - .2, 6, 6.9), linse=23)
    z.cam(a, VO + Vector((1.5, -5.6, 4.5)), VO + Vector((.60, 0, 5.35)), VO + Vector((1.3, -5.0, 4.4)), VO + Vector((.55, 0, 5.4)), linse=33, blende=.9)
    z.cam(b, (.7, -11.6, 3.5), (2.2, 10, 5.6), (.9, -13.6, 3.3), (2.5, 10, 9.2), linse=21, kurve='lin', w=.5)
    return pose


def gang_z(y): return max(0., min(7 * 1.15, (y + 18.0) / 5.6 * 1.15))


@szene(122)
def s122(z):
    a1 = 1.22; b, c = z.s[1], z.s[2]; c2 = c + 1.12; k = kino_nacht(ohne=((2, 8), (1, 6), (3, 6), (5, 7), (4, 9), (1, 10))); f = k['fig']; pi_, ko = f['pia'], f['konrad']; PP, KP = Vector(im_sessel(k['sitze'][PLATZ_PIA])), Vector(im_sessel(k['sitze'][PLATZ_KON]))
    zug = [(Tier('hirsch', .80, 3), 0, .0), (Tier('pferd', .78, 5), 9, .5), (Tier('fuchs', 1.25, 6), 4.6, -1.1), (Tier('baer', .72, 7), 19, 0), (Tier('fuchs', 1.1, 8), 14.5, 1.0)]; kat = Tier('katze', .62, 9, fellmenge=.35); spr_ = [(Tier('katze', 1.5, 11), 9.5, 2.5), (Tier('fuchs', 1.4, 12), -10.5, 0.)]; hs = Tier('hirsch', .85, 13); maus = Maus(.62); wolf = Wolf(); wolf.wurzel.scale = (.74,) * 3; fl = [Flachtier(x, 1.5, .1) for x in ('eule', 'drache', 'wal', 'krake')]
    KI = Vector(im_sessel(k['sitze'][2, 8])); m_ = Figur('Lina', 'leuchtfeuer', haar=('lang', (.60, .30, .10)), haut=(1, .64, .46), saat=5); grund(m_, ort=KI, drehung=0, **P['sitzt']); SP = [(KI, .55), (PP, .55), (KP, .55)]; L3 = [licht3((p.x, p.y, p.z + 3.4), s, .15, abstand=6, warm=(1, .80, .62)) for p, s in SP]; licht('AREA', (0, -20, 20), 2200, (.40, .60, 1), 8, ziel=(0, 4, 4))
    weg_ = lambda o: setattr(o, 'location', (0, 0, -90)); V = 15.; wp = KP + Vector((3.9, 3.0, -.1))

    def pose(t):
        k['pose'](t)
        for i, (T, v, x) in enumerate(zug):
            y = -27 + V * t - v
            if t >= b or y < -32: weg_(T.wurzel); continue
            T.galopp(t + i * .13, 2.1); T.wurzel.location = (x, y, gang_z(y) + .1); T.wurzel.rotation_euler = (.0, 0, pi)
        for i, (T, x, v) in enumerate(spr_):
            y = -24 + 14 * t - v; p = ((y + 30) / 11.2) % 1; T.sprung(1, .3); T.leib.rotation_euler.x = .45 - .9 * p; T.wurzel.location = (x, y, gang_z(y) + 1.6 + 7.2 * p * (1 - p) * 2) if t < b else (0, 0, -90); T.wurzel.rotation_euler = (0, 0, pi)
        for i, T in enumerate(fl): y = -33 + 11 * t - 2.5 * i; T.wurzel.location = ((-13, 12, 15, -7)[i], y, 12 + i * 1.3 + S(t * 4 + i)) if t < b else (0, 0, -90); T.wurzel.rotation_euler = (0, 0, pi / 2 + .5 * (1 if i % 2 else -1)); T.pose(t)
        u = (t - a1) / (b - a1)
        if 0 <= u < 1: hs.sprung(1, .35); hs.leib.rotation_euler.x = .50 - .95 * u; hs.wurzel.location = (9.4 - .6 * u, -27 + 27 * u, misch(.5, 7.6, u) + 9.0 * u * (1 - u)); hs.wurzel.rotation_euler = (0, 0, pi)
        else: weg_(hs.wurzel)
        q = rampe_(t, b + .12, b + .62); la = weich(t, b + .60, b + .85)
        if t < b or t >= c: weg_(kat.wurzel)
        else:
            z0 = KI + Vector((0, -1.15, 1.16)); s0 = KI + Vector((-3.6, -6.2, 1.5)); p_ = s0.lerp(z0, q) + Vector((0, 0, 3.0 * q * (1 - q) * 2))
            if q < 1: kat.sprung(1, .2); kat.leib.rotation_euler.x = .4 - .8 * q
            else: kat.sitz(la, t, kopf=(-.25, 0, 0), wedeln=.5)
            kat.wurzel.location = p_; kat.wurzel.rotation_euler = (0, 0, misch(zu(s0[:2], z0[:2]), -.40, weich(t, b + .45, b + .75)))
        lebe(m_, t, **P['sitzt']); auf_ = t > b + .95; schau(m_, KI + Vector((-.2, -1.6, 2.9)), .8 * weich(t, b + .9, b + 1.15)); m_.mimik('zu' if b + .78 < t < b + .95 else ('froh' if auf_ else 'offen'), 'laecheln' if auf_ else 'strich'); 
        for s, x in (('R', -.75), ('L', .75)): greif(m_, s, KI + Vector((x * .8, -1.35, 1.85)), x=weich(t, b + .85, b + 1.15))
        # Pia und die Maus
        j = rampe_(t, c - .05, c + .32); sch = basis_matrix(pi_.rumpf) @ Vector((1.38, -.08, 2.0)); s0 = PP + Vector((3.3, -2.2, 2.2)); maus.wurzel.location = (s0.lerp(sch, j) + Vector((0, 0, 1.3 * 4 * j * (1 - j)))) if c <= t else (0, 0, -90); maus.wurzel.rotation_euler = (0, 0, -.2 - .5 * weich(t, c + .5, c + .7)); maus.pose(t, 1. if t > c + .55 else 0, 0, kopf=(0, 0, -.3 * weich(t, c + .5, c + .7)))
        d1, d2 = c + .34, c + .58; zug_ = d1 < t < d1 + .11 or d1 + .19 < t < d2; w = t >= d2; schau(pi_, sch + Vector((.1, -1.0, .6)), .75 * weich(t, d2 + .02, d2 + .25)); pi_.mimik('zu' if zug_ else ('froh' if t > d2 + .24 else ('schock' if w and t < d2 + .12 else 'offen')), 'laecheln' if t > d2 + .15 else ('o' if w else 'strich'))
        # Konrad und der Wolf
        if t < c2 - .02: weg_(wolf.wurzel)
        else: n_ = weich(t, c2 + .15, c2 + .5); wolf.steh(t, .12 + .1 * S(t * 9), (.08 * n_, 0, .25 * n_), 1.0, (.16 * n_, 0, 0)); wolf.wurzel.location = (KP.x + 3.0, KP.y + 4.6 - .8 * n_, KP.z + .15); wolf.wurzel.rotation_euler = (0, 0, -.42)
        e1 = c2 + .42; zk = e1 < t < e1 + .10 or e1 + .18 < t < e1 + .32; w = t >= e1 + .32; schau(ko, KP + Vector((2.2, -1.6, 4.2)), .55 * weich(t, e1 + .34, e1 + .52)); ko.mimik('zu' if zk else ('froh' if t > e1 + .6 else ('schock' if w else 'offen')), 'laecheln' if t > e1 + .5 else 'strich')
    z.cam(0, (.7, 4.5, 8.4), (0, -20, 4.3), (.5, 6.6, 8.2), (0, -14, 4.4), linse=25)
    z.cam(a1, (7.9, 3.5, 8.7), (9.2, -16, 7.4), (7.9, 3.7, 8.4), (8.9, -10, 11.0), linse=23)
    z.cam(b, KI + Vector((1.9, -6.0, 4.1)), KI + Vector((-.1, 0, 2.75)), KI + Vector((1.5, -5.2, 3.9)), KI + Vector((0, 0, 2.85)), linse=33, blende=1.2)
    z.cam(c, PP + Vector((-.9, -4.5, 3.9)), PP + Vector((.45, 0, 3.65)), PP + Vector((-.6, -3.9, 3.85)), PP + Vector((.5, 0, 3.7)), linse=38, blende=.8)
    z.cam(c2, KP + Vector((-1.6, -5.4, 3.6)), KP + Vector((1.0, .6, 4.1)), KP + Vector((-1.3, -4.8, 3.6)), KP + Vector((1.0, .6, 4.15)), linse=32, blende=1.4)
    return pose


SO, NO = Vector((2.15, 31.0, 9.95)), Vector((-2.15, 31.0, 9.95))      # Frau Sonntag und Nilo am Boden


def steg_nacht(links=False, echte=False):
    """Kino bei Nacht mit kaputter Lampe, Steg voller Scherben, Lichtsäule aus Sternenlicht über Frau Sonntag."""
    k = kino_nacht(echte=echte); g = steg(links); scherben((0, 30.5), (4.2, 2.2), 95, 9.95, 3, ((SO.x, SO.y - .6, 2.0), (NO.x, NO.y - .6, 2.0))); K.strahl('sternlicht', (.8, 29.5, 28.5), (.2, 31, 9.9), 2.2, 4.6, (.46, .66, 1), .24); sl = licht('SPOT', (.8, 29.0, 28), 3600, (.58, .76, 1), 1.2, ziel=(.2, 31, 10), kegel=.50); sl.data.spot_blend = .7; st = K.staub((.3, 32.6, 17.5), (7, 2.0, 13), 90, r=.020, farbe=(.70, .85, 1), st=5, saat=12, name='SternStaub')
    licht('AREA', (-7, 21, 17), 300, (.44, .62, 1), 5, ziel=(0, 31, 13)); licht('AREA', (8, 34.0, 17), 380, (.40, .60, 1), 3, ziel=(0, 30.5, 12.5)); return k, g, st


def angst(s, t, st=1.0, x=1.0):
    """Frau Sonntag kauert, Hände an den Ohren, zittert."""
    lebe(s, t * 1.6, **{**P['boden'], 'rumpf': (.24, 0, 0), 'beinR': -1.75, 'beinL': -1.62, 'knieR': 1.55, 'knieL': 1.40}); w = zittern(t, st); s.wurzel.location = Vector(s.grund['ort']) + w * .8; s.kopf.rotation_euler = (.18 + w.z, 0, w.x * 1.5)
    for q, v in (('R', -1), ('L', 1)): greif(s, q, basis_matrix(s.kopf) @ Vector((v * .84, -.34, .50)), x=x, pol=(v * 1.0, -.6, -1)); s.hand_offen(q, True)


@szene(123)
def s123(z):
    a = z.s[1] - .1; k, g, st = steg_nacht(); s = sonntag(); O_ = Vector((.2, 31.0, 9.95)); grund(s, ort=O_, drehung=.0, **P['boden']); tr = Traenen(s, 1); w = licht('AREA', (-4, 26.5, 14.5), 60, (1, .80, .62), 1.6, ziel=O_ + Vector((0, 0, 2.8)))

    def pose(t):
        angst(s, t); st.location = (0, 0, -.25 * t)
        for o in g: o.hide_render = t >= a
        sp_ = spr(s, t, a + .08, z.bei('hat') - .15, 'welle', 'o'); s.mimik('kneif' if t < a + 1.35 else ('offen' if t < a + 1.9 else 'kneif'), sp_); tr.pose(t, 1 if t > a else 0)
    z.cam(0, (6.4, 17.0, 19.0), (.5, 33, 14.9), (5.2, 18.4, 18.0), (.4, 33, 14.4), linse=27)
    z.cam(a, O_ + Vector((1.5, -5.6, 2.7)), O_ + Vector((.05, 0, 2.62)), O_ + Vector((1.1, -4.5, 2.7)), O_ + Vector((.05, 0, 2.72)), linse=38, blende=.8)
    return pose


def nachthand(n, seite='L', dichte=42):
    m = E.nachthaut('NachtHand%d' % dichte, dichte=dichte, hell=90, nebel=(.065, .10, .40), rand=1.1)
    for t in n.haende[seite].values():
        for o in t: o.data.materials.clear(); o.data.materials.append(m)


HM = Vector((0, 29.80, 11.05))      # hier treffen sich die Hände


def haende_zusammen(n, s, t, x=1.0, st=0.0, druck=0.0):
    """Nilos linke Hand liegt auf Frau Sonntags rechter."""
    w = zittern(t, st); greif(s, 'R', HM + Vector((.20, .05, -.12)) + w * 1.3, pol=(.9, .5, -.5)); s.hand_offen('R', True); greif(n, 'L', HM + Vector((-.12, -.04, .15 - .03 * druck)) + w * .8 * x, x=x, pol=(-.9, .5, -.3)); n.hand_offen('L', True)


@szene(124)
def s124(z):
    a = z.s[1]; b = z.bei('neben') + .55; c = z.bei('Hand') - .55; k, g, st = steg_nacht(True); s = sonntag(); n = laterne_aus(nilo()); grund(s, ort=SO, drehung=-.10, **P['boden']); TY = 30.6; TX = -27.45
    wand = bpy.context.scene.objects; e, fl = tuer((TX, TY, 9.95), pi / 2, 4.2, 8.0, offen=-1.75); kasten('TorS', (.06, 4.2, 8.0), 0, ort=(TX - .1, TY, 13.95), mats=[E.nachthaut('TorNacht', dichte=60, hell=18, nebel=(.20, .34, 1.0), rand=0)]); tl = licht('AREA', (TX + .5, TY, 14.5), 1500, (.55, .74, 1), 3.6, ziel=(-14, TY, 10.5)); K.strahl('tor124', (TX, TY, 15.5), (-13, TY - .6, 9.6), 2.0, 3.2, (.50, .70, 1), .34)
    for o in list(wand):
        if o.name.startswith(('KP', 'KL')) and abs(o.location.y - 33) < 1 and o.location.x < 0: o.hide_render = True
    NT = Vector((-21.6, 30.6, 9.95)); w1 = licht('AREA', (-5, 25.5, 15), 120, (1, .80, .62), 1.8, ziel=(0, 31, 12.6)); w2 = licht('AREA', (-15, 24, 15), 420, (.50, .68, 1), 3, ziel=NT + Vector((0, 0, 4)))

    def pose(t):
        st.location = (0, 0, -.25 * t)
        for o in g: o.hide_render = t >= a
        u = weich(t, c + .0, c + .55); ruh = weich(t, c + .3, c + 1.1); angst(s, t, 1 - .35 * ruh, 1); s.mimik('kneif' if t < c + .75 else 'offen', 'welle')
        if t < a:
            v = weich(t, .45, 1.15); grund(n, ort=NT, drehung=-pi / 2 + .0); lebe(n, t, wind=.35, **P['locker']); schau(n, NT + Vector((-6, 0, 5)).lerp(Vector((12, -3.5, 3)), v), 1, grenze=1.35); n.mimik(bl(n, t), 'strich')
        else:
            x = weich(t, a, b); PB = P['boden']; L_ = P['locker']; grund(n, ort=NO + Vector((-.9 * (1 - x), -.25 * (1 - x), 0)), drehung=.10); lebe(n, t, huefte=(0, .15 * S(pi * x), -1.55 * x), beinR=-1.30 * x - .35 * S(pi * x), beinL=-1.05 * x - .2 * S(pi * x), knieR=.9 * x + .9 * S(pi * x), knieL=.5 * x + 1.0 * S(pi * x), rumpf=(.25 * S(pi * x), 0, 0), armR=(-.5 * x, .15, .3), armL=(-.5 * x, -.15, -.3), ellR=.7 * x + .2, ellL=.7 * x + .2); schau(n, kopfort(s), .8); n.mimik(bl(n, t), 'strich' if t < c + .6 else 'laecheln')
            if t >= c:
                w = zittern(t, 1 - .5 * ruh); H = HM; ohr = basis_matrix(s.kopf) @ Vector((-.84, -.34, .50)); ab = weich(t, c + .05, c + .50); greif(s, 'R', ohr.lerp(H + Vector((.20, .05, -.12)), ab) + w, pol=(.9, .5, -.5)); zi = H + Vector((-.12, -.04, .15)) + w * .6; greif(n, 'L', zi, x=weich(t, c + .25, c + .70), pol=(-.9, .5, -.3)); n.hand_offen('L', True)
    z.cam(0, (10.2, 25.6, 15.6), (-9.5, 31, 12.6), (9.2, 25.7, 15.3), (-10.5, 31, 12.7), linse=25)
    z.cam(a, (.9, 21.2, 12.9), (.1, 31, 13.0), (.7, 22.0, 12.6), (.1, 31, 12.6), linse=31)
    z.cam(c, (.2, 23.2, 13.5), (.0, 31, 12.35), (.15, 24.2, 13.3), (.0, 31, 12.2), linse=35, blende=1.6)
    return pose


@szene(125)
def s125(z):
    a = z.s[1] - .05; k, g, st = steg_nacht(); s = sonntag(); n = laterne_aus(nilo()); nachthand(n, 'L', 92); grund(s, ort=SO, drehung=-.10, **P['boden']); grund(n, ort=NO, drehung=.10, **P['boden']); tr = Traenen(s, 1)
    for o in g: o.hide_render = True
    gl = licht('AREA', (.1, 28.6, 12.6), 9, (.56, .76, 1), .8, ziel=HM); w1 = licht('AREA', (-3.5, 26.5, 13.5), 30, (1, .78, .58), 1.4, ziel=SO + Vector((0, 0, 2.9))); w2 = licht('AREA', (2.6, 27.8, 11.3), 9, (1, .76, .54), .7, ziel=HM); ge = licht('POINT', HM + Vector((-.1, -.35, .75)), 0, (.50, .72, 1), .25); stb = K.staub(HM + Vector((0, 0, .5)), (2.2, 1.6, 1.6), 46, r=.007, farbe=(.72, .86, 1), st=9, saat=5, name='HandStaub')

    def pose(t):
        ruh = weich(t, .35, 1.55); st.location = (0, 0, -.25 * t); stb.location = Vector(stb.get('o', (0, 0, 0))) + Vector((0, 0, .12 * t)); ge.data.energy = 4 * weich(t, .1, 1.3)
        q = weich(t, a + .05, a + .55); ho = weich(t, a + .75, a + 1.25); lebe(s, t, **{**P['boden'], 'rumpf': (.08 * (1 - q), 0, 0)}); s.wurzel.location = Vector(SO) + zittern(t, 1 - ruh) * .6; schau(s, (HM + Vector((0, 0, 1.0 + .5 * ho))).lerp(kopfort(n), ho), .55); lebe(n, t, **P['boden']); schau(n, kopfort(s), .85); haende_zusammen(n, s, t, 1, 1 - ruh, ruh)
        s.mimik('zu' if t < a + .22 else ('schock' if t < a + 1.05 else ('offen' if t < a + 1.7 else 'froh')), 'welle' if t < a + .3 else ('o' if t < a + 1.15 else 'laecheln')); tr.pose(t * .8, weich(t, a + .5, a + .9)); n.mimik(bl(n, t), 'laecheln')
    z.cam(0, HM + Vector((-.2, -2.9, 2.7)), HM + Vector((0, .05, .02)), HM + Vector((-.1, -2.3, 2.2)), HM + Vector((0, .05, .04)), linse=40, blende=1.2)
    z.cam(a, rel(SO, -.1, -1.9, -4.5, 3.0), rel(SO, -.1, 0, 0, 3.02), rel(SO, -.1, -1.5, -3.7, 3.0), rel(SO, -.1, 0, 0, 3.12), linse=40, blende=.7)
    return pose


def strahlen_am_turm(T, n=2, l=330, fall=-30, st=.17, b1=30, name='Nachtfinger'):
    """Lichtfinger, die sich mit dem Turm drehen."""
    vor = {o.name for o in bpy.context.scene.objects}
    for i in range(n): w = i * 2 * pi / n; K.strahl(name, (4 * C(w), 4 * S(w), 0), (l * C(w), l * S(w), fall), 1.8, b1, (1, .84, .55), st, flaechen=4)
    for o in bpy.context.scene.objects:
        if o.name not in vor: o.parent = T['dreh']


@szene(140)
def s140(z):
    a, b = z.s[1], z.bei('alle') - .25; ku = D.kueste('nacht'); T = ku['turm']; T['setze'](.55); ku['aus'](.0); strahlen_am_turm(T); 
    st_ = [o for o in bpy.context.scene.objects if o.type == 'LIGHT' and o.data.type == 'SUN']
    with Ort((7000, 0, 0)):
        da = D.daecher('nacht'); T2 = da['turm']; T2['setze'](.20); da['fenster'](.55); strahlen_am_turm(T2, 2, 260, 6, .17, 24, 'Nachtfinger2'); rnd = random.Random(6); hin = [(x + dx, y, q + .30 - .62, pi + rnd.uniform(-.4, .4)) for x, y, q in da['plaetze'] for dx in (-1.6, 1.6) if y < 120]; Menschen(hin, ('hoch_sitzt',), 6, 12)
        licht('AREA', (-9, -9, 8), 900, (1, .74, .50), 5, ziel=(0, 0, 3)); licht('AREA', (7, 9, 6), 420, (.5, .68, 1), 4, ziel=(0, 0, 2))
    leute = [('Mann', 'fackel', ('stachel', (.30, .10, .03)), (1., .60, .42), -5.2, 1.0), ('Kind', 'laterne', ('wuschel', (.62, .36, .12)), (1, .64, .46), -2.6, .68), ('Frau', 'leuchtfeuer', ('lang', (.05, .025, .015)), (.42, .20, .11), 0, 1.0), ('Oma', 'kerze', ('dutt', (.74, .74, .78)), (.95, .58, .42), 3.6, 1.0)]; fam = []; X = 7000
    for name, r, haar, haut, x, gr in leute: f = Figur(name, r, haar=haar, haut=haut, saat=len(name) + 2); f.wurzel.scale = (gr,) * 3; grund(f, ort=(X + x, 0, .28 - .60 * gr), drehung=0, **SITZ); fam.append(f)
    setze = nachtwelt(richtung=.25); dunst_umfaerben()(NEBELNACHT); h = T['e'].location.z + T['z']

    def pose(t):
        T['dreh'].rotation_euler = (0, 0, -1.9 + .62 * t); T2['dreh'].rotation_euler = (0, 0, 2.2 + .62 * t); setze(0, 1)
        for i, f in enumerate(fam): lebe(f, t + i, wind=.1, **{**SITZ, 'kopf': (-.46, 0, 0)}); schau(f, (X + 4 * S(.4 * t + i), -24, 20), .9); f.mimik(bl(f, t + i, ('offen', 'froh', 'offen', 'froh')[i]), ('laecheln', 'grins', 'o', 'laecheln')[i])
        greif(fam[1], 'R', (X - 3.0 + .15 * S(t * 2.5), -1.3, 4.4), x=weich(t, b + .2, b + .8))
    z.cam(0, (-205, -235, 62), (30, 30, 78), (-185, -232, 58), (34, 30, 80), linse=25)
    z.cam(a, (-44, -74, h + 9), (2, -14, h - 1), (-36, -76, h + 11), (2, -14, h + 1), linse=31)
    z.cam(b, (X - 2.4, -8.2, .9), (X - .9, 2, 4.2), (X - 1.6, -8.6, .6), (X - .9, 2, 5.0), linse=24)
    return pose


def kissen(ort):
    """Samtkissen auf Messingsäule, darauf die fünf Abzeichen. Gibt die Orte der Abzeichen zurück."""
    o = Vector(ort); walze('KiS', .34, 2.0, n=30, ort=o + Vector((0, 0, 1.0)), mats=[K.holz()]); walze('KiF', .95, .25, rund=.08, n=40, ort=o + Vector((0, 0, .125)), mats=[messing()]); walze('KiT', 1.25, .16, rund=.06, n=50, ort=o + Vector((0, 0, 2.05)), mats=[messing()]); kasten('KiK', (3.7, 1.7, .52), .24, seg=6, ort=o + Vector((0, 0, 2.38)), mats=[mat('KissenSamt', (.20, .012, .035), rau=.8, samt=1)])
    for x in (-1.75, 1.75):
        for y in (-.75, .75): kugel('KiQ', .13, ort=o + Vector((x, y, 2.36)), n=14, mats=[mat('SchGold', (1, .55, .12), rau=.3, metall=.8)])
    out = []
    for i, r in enumerate(('kerze', 'laterne', 'fackel', 'leuchtfeuer', 'stern')):
        p = o + Vector((-1.24 + i * .62, -.08, 2.68)); m, st = leuchtregler('KiAbz%d' % i, [(.62, .78, 1), (.45, 1, .82), (1, .50, .22), (.78, .50, 1), (1, .74, .26)][i], 1.5); e = FI.abzeichen(r, None, 1, m, mat('AbzGrund', (.01, .012, .02), rau=.4)); e.location = p; e.rotation_euler = (-pi / 2 + .42, 0, 0); e.scale = (.88,) * 3; out.append((p, st))
    return out


@szene(141)
def s141(z):
    b = z.bei('aussuchen') - .30; a = z.s[1]; L_, pl = O.halle(.10, None, .62); Publikum(pl, ('steht', 'sitzt'), 8, 3, voll=.55); p = pia(); m = Maus(.62); le = lehrer(); PO = Vector((0, 2.0, 0)); grund(p, ort=PO, drehung=0); LO = Vector((-4.5, 3.4, 0)); grund(le, ort=LO, drehung=.45); ab = kissen((0, -.05, 0)); licht3((0, 2, 4), .62, .0, abstand=8); licht('AREA', (1.5, -4, 7), 110, (1, .84, .62), 1.5, ziel=(0, 0, 2.6)); licht('AREA', (-9, 12, 14), 900, (1, .80, .56), 4, ziel=(0, 2, 4)); S_ = ab[4][0]; LA = ab[1][0]
    from szenen.k05 import auf_schulter
    auf_schulter(p, m); kb = klemmbrett(None); halte(le, 'L', kb, (0, -.45, -1.15), (pi / 2 - .5, 0, 0))

    def pose(t):
        lebe(le, t, armL=(-.75, -.1, -.5), ellL=1.0, armR=(.05, .16, .45)); schau(le, kopfort(p) if t < a else (0, -.05, 2.7), .7); le.mimik(bl(le, t), 'strich' if t < a + .6 else 'o')
        zk = weich(t, a + .30, a + .62) * (1 - .0 * t); ruhe = {k_: misch(0, 1, 1) for k_ in ()}; lo, zu__ = P['locker'], P['zuckt']
        mx = lambda u, v: tuple(misch(i, j, zk) for i, j in zip(u, v)) if isinstance(u, tuple) else misch(u, v, zk)
        lebe(p, t, armR=mx(lo['armR'], zu__['armR']), armL=mx(lo['armL'], zu__['armL']), ellR=mx(lo['ellR'], zu__['ellR']), ellL=mx(lo['ellL'], zu__['ellL'])); p.hand_offen('R', True); p.hand_offen('L', True)
        u = weich(t, b - .45, b + .15) * (1 - weich(t, a + .05, a + .32)); w = weich(t, b + .45, b + .95); greif(p, 'R', (S_ + Vector((0, .35, .62))).lerp(LA + Vector((0, .35, .55)), w) + Vector((0, 0, -.12 * weich(t, b + 1.0, b + 1.2))), x=u, pol=(-1, .6, .2)); schau(p, (S_.lerp(LA, w)) if t < a + .1 else (0, -8, 4.8), .85); p.mimik(bl(p, t, 'offen'), 'strich' if t < a + .35 else 'schief')
        for i, (_, st) in enumerate(ab): st(1.5 if i != 1 else 1.5 + 2.6 * weich(t, b + 1.0, b + 1.2))
        m.pose(t, 0, 0, kopf=(.25 if t < a else 0, 0, 0)); sa = weich(t, a + .62, a + .80)
        if sa: m.arme[1].rotation_euler = (-2.25 * sa, .55 * sa, 0); m.kopf.rotation_euler = (-.10 * sa, 0, 0)
    z.cam(0, (3.0, -8.4, 4.5), (-.7, 2, 3.75), (2.6, -7.5, 4.4), (-.7, 2, 3.7), linse=31)
    z.cam(b, (.5, -2.9, 4.45), (-.10, .0, 2.70), (-.1, -2.6, 4.25), (-.25, .0, 2.72), linse=33, blende=1.0)
    z.cam(a, (.9, -5.2, 4.8), (.25, 2, 4.0), (.75, -4.5, 4.75), (.30, 2, 4.1), linse=35, blende=1.1)
    return pose


def fensterzimmer():
    """Frau Sonntags neues Zimmer: großes rundes Fenster bei y = 8 (Mitte z 7, Radius 5,4), Vorhänge offen."""
    Hz = K.holz('HeimHolz', (.15, .070, .030), (.30, .150, .066), rau=.6, richtung=(1.2, 1.2, .35)); HD = K.holz('HeimDunkel', (.070, .030, .014), (.13, .060, .028), rau=.6); PU = mat('ZimmerPutz', (.055, .115, .135), rau=.9, korn=.3, korngroesse=4, fleck=.12); kasten('Bo', (24, 24, .3), 0, ort=(0, -2, -.15), mats=[K.holz('Dielen', (.045, .022, .012), (.10, .050, .024), rau=.35, richtung=(2.2, .25, 2))])
    bm = bmesh.new(); n = 64; r, cz, hb, ho = 5.4, 7.0, 12., 14.; au, inn = [], []
    for i in range(n):
        w = 2 * pi * (i + .5) / n; c, s = C(w), S(w); q = max(abs(c) / hb, s / (ho - cz) if s > 0 else -s / cz); au.append(bm.verts.new((c / q, 0, cz + s / q))); inn.append(bm.verts.new((c * r, 0, cz + s * r)))
    for i in range(n): bm.faces.new((au[i], au[(i + 1) % n], inn[(i + 1) % n], inn[i]))
    o = objekt('ZW', _fertig(bm, 'ZW', False), ort=(0, 8, 0), mats=[PU]); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .7; so.offset = 0
    ring('ZR', r + .08, .26, n=90, ort=(0, 7.62, cz), mats=[messing()]); ring('ZR2', r * .52, .09, n=70, ort=(0, 7.9, cz), mats=[HD])
    for i in range(4): w = i * pi / 4; [kasten('ZSp', (r * .48, .16, .16), .03, ort=(C(w) * v * r * .76, 7.9, cz + S(w) * v * r * .76), dreh=(0, -w, 0), mats=[HD]) for v in (-1, 1)]
    kasten('ZB', (11, 1.9, .28), .08, ort=(0, 7.0, 1.55), mats=[HD]); [kasten('ZBk', (.4, 1.4, 1.4), .08, ort=(x, 7.1, .75), mats=[HD]) for x in (-4.6, 0, 4.6)]
    for x in (-12, 12): kasten('ZWs', (.4, 24, 14), 0, ort=(x, -2, 7), mats=[PU])
    kasten('ZD', (24, 24, .3), 0, ort=(0, -2, 14), mats=[HD]); [kasten('ZDb', (.5, 24, .7), .08, ort=(x, -2, 13.6), mats=[HD]) for x in (-8, -4, 0, 4, 8)]; rohr('ZSt', [(-10.5, 6.9, 13.0), (10.5, 6.9, 13.0)], .12, mats=[messing()]); V = mat('ZVorhang', (.50, .30, .09), rau=.9, samt=.9); vo = []
    for s in (-1, 1):
        bm = bmesh.new(); G = [[bm.verts.new((s * (-.1 + 3.4 * i / 48) * (1 - .30 * S(pi * min(1, j / 9 * 1.35)) * 1.0), .30 * S(i * .92) + .10 * S(i * .31 + j), -12.6 * j / 12)) for j in range(13)] for i in range(49)]
        for i in range(48):
            for j in range(12): bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]))
        vo.append(objekt('ZVo', _fertig(bm, 'ZVo'), ort=(s * 6.2, 6.5, 12.95), mats=[V])); [ring('ZVr', .2, .035, n=16, ort=(s * (6.3 + i * .55), 6.9, 12.98), dreh=(0, 0, pi / 2), mats=[messing()]) for i in range(6)]
    walze('ZTe', 5.4, .06, n=60, ort=(-.6, 1.8, .03), mats=[mat('TeppichS', (.09, .14, .24), rau=.95, samt=.5)]); walze('ZTe2', 4.7, .07, n=60, ort=(-.6, 1.8, .03), mats=[mat('TeppichS2', (.28, .12, .05), rau=.95, samt=.5)])
    return dict(vorhang=vo, r=r, cz=cz)


def lehnsessel(ort, dreh):
    e = leer('Lehnsessel', ort=ort); e.rotation_euler = (0, 0, dreh); M_ = mat('SesselGruen', (.035, .16, .14), rau=.85, samt=.8, korn=.2, korngroesse=12); H = K.holz()
    for g, o, r in (((3.3, 2.7, .80), (0, 0, .62), .2), ((3.3, .75, 4.4), (0, 1.35, 2.5), .3), ((.72, 2.9, 1.55), (-1.72, .05, 1.0), .28), ((.72, 2.9, 1.55), (1.72, .05, 1.0), .28)): kasten('LeS', g, r, seg=6, eltern=e, ort=o, mats=[M_])
    for x in (-1.5, 1.5):
        for y in (-1.1, 1.3): walze('LeB', .13, .3, n=12, eltern=e, ort=(x, y, .13), mats=[H])
    return e


@szene(142)
def s142(z):
    a = z.s[1]; m0 = z.bei('großem') + .75; m0 = min(m0, a - .9); R_ = fensterzimmer(); s = sonntag(); SP = Vector((-3.5, 2.6, 0)); dr = pi - .95; lehnsessel(SP, dr); grund(s, ort=SP + Vector((0, 0, .38)), drehung=dr, **P['sitzt']); D.meer(-30, (.006, .022, .05), 3000, mitte=(0, 1550)); DE = mat('Wolldecke', (.50, .10, .05), rau=1, samt=.7, korn=.9, korngroesse=12); de = kasten('Dec', (2.55, 1.75, .30), .14, seg=5, ort=rel(SP, dr, 0, -.95, 2.03), dreh=(0, 0, dr), mats=[DE]); d2 = kasten('Dec2', (2.5, .28, 1.5), .12, seg=5, ort=rel(SP, dr, 0, -1.80, 1.35), dreh=(0, 0, dr), mats=[DE])
    GL = Vector((1.3, 6.75, 1.69)); sockelring('KzG', .435, .462, .92, 0, [glas('KerzenGlas', (.75, .88, 1), .06)]).location = GL + Vector((0, 0, .01)); ring('KzGr', .47, .022, n=40, ort=GL + Vector((0, 0, .93)), dreh=(pi / 2, 0, 0), mats=[glas('KerzenGlasR', (.8, .9, 1), .55)]); walze('KzW', .26, .46, rund=.04, n=30, ort=GL + Vector((0, 0, .27)), mats=[mat('Wachs', (.88, .80, .62), rau=.45, lack=.3)]); rohr('KzD', [GL + Vector((0, 0, .49)), GL + Vector((.01, 0, .58)), GL + Vector((.05, 0, .64))], .022, mats=[mat('Docht', (.012, .010, .010), rau=1)])
    bu = [kasten('ZBu', (1.5, 1.05, .20), .03, ort=(3.3 + .08 * i, 6.9, 1.80 + .21 * i), dreh=(0, 0, .2 * i), mats=[mat('Buch%d' % i, [(.45, .08, .05), (.05, .20, .24), (.50, .32, .08)][i], rau=.6)]) for i in range(3)]
    licht('AREA', (1.0, 11.5, 11), 1300, (.50, .68, 1), 7, ziel=(-2.5, 1, 2)); licht('AREA', (7, -6, 9), 420, (1, .66, .36), 4, ziel=(-3, 4, 4)); licht('AREA', (-8, -4, 9), 200, (1, .66, .38), 4, ziel=(0, 6, 4)); gs = licht('AREA', (1.5, 6.4, 6.0), 34, (.66, .80, 1), 1.8, ziel=SP + Vector((0, 0, 3.9))); setze = nachtwelt(richtung=.05, kippen=-.62); dunst_umfaerben()((.02, .03, .07)); DUNST.update(dichte=.001)
    G0 = SP + Vector((0, 0, .38))

    def pose(t):
        setze(0, 1); lebe(s, t * .8, **P['sitzt']); x = weich(t, a + .1, a + .8); schau(s, (2.0, 12, 9.0), .8); s.mimik('zu' if a + 1.45 < t < a + 1.60 else ('offen' if t < a + .8 else 'froh'), 'laecheln')
        for q, v in (('R', -.45), ('L', .45)): greif(s, q, rel(SP, dr, v, -1.15, 2.42 + (.02 if q == 'L' else 0)))
        for o, v in zip(R_['vorhang'], (1, -1)): o.rotation_euler = (.035 * S(t * 1.3 + v), .012 * S(t * 1.1 + v), 0)
    z.cam(0, (6.0, -9.2, 4.6), (-.5, 7, 6.2), (4.9, -7.9, 4.7), (-.5, 7, 6.3), linse=24)
    z.cam(m0, GL + Vector((1.1, -3.3, 1.35)), GL + Vector((.15, 0, .75)), GL + Vector((.8, -2.8, 1.15)), GL + Vector((.15, 0, .80)), linse=38, blende=1.2)
    z.cam(a, rel(G0, dr, 1.4, -5.2, 3.5), rel(G0, dr, 0, 0, 3.55), rel(G0, dr, 1.0, -4.1, 3.6), rel(G0, dr, 0, 0, 3.65), linse=40, blende=.8)
    return pose
