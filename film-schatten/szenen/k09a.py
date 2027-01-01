"""Kapitel 9a: Die Nacht steht auf (104-110)."""
from szenen.werkzeug import *
from szenen.k06 import nachtaugen, sternstaub
from szenen.k07 import kino_voll, oben_am_projektor, im_sessel
NP = Vector((0, .8, 3.45))         # Nilo im Mittelgang, Blick zur Leinwand
BP = Vector((0, -27, 0))           # das Biest vor der Leinwand, Blick zu Nilo
BLAU = (.34, .56, 1)
HELD = dict(armR=(-.20, 1.05, .25), armL=(-.20, -1.05, -.25), ellR=.35, ellL=.35, beinR=.10, beinL=-.22, knieR=.35, knieL=.45)


def arena(rot=1.0, lein=.9, proj=.6, echte=False, strahlen=True, ohne=((2, 8),), himmel=False):
    """Das volle Kino mit gemeinsamem Regler: ton(x) blendet von rotem Lampenlicht (0) auf tiefes Nachtblau (1)."""
    vor = {o.name for o in bpy.context.scene.objects}; k = kino_voll(leinwand=lein, projektor=proj, licht_=rot, strahlen=strahlen, tiere=False, echte=echte, ohne=ohne); L = [(o, o.data.energy) for o in bpy.context.scene.objects if o.type == 'LIGHT' and o.name not in vor]
    st = [n.inputs['Strength'] for n in bpy.data.materials['KinoLampe'].node_tree.nodes if n.type == 'EMISSION' and 'Strength' in n.inputs]; s0 = [q.default_value for q in st]; nb = [licht('AREA', (-20, 8, 26), 0, BLAU, 14, ziel=(0, -8, 3)), licht('AREA', (20, -22, 24), 0, (.42, .50, 1), 12, ziel=(0, 0, 4))]
    if himmel:
        E.sternenhimmel(farbe_oben=(.008, .018, .085), farbe_unten=(.05, .09, .30), st=1.0)
        for o in bpy.context.scene.objects:
            if o.name.startswith('KD'): o.hide_render = True

    def ton(x, st_=1.0):
        for o, e in L: o.data.energy = e * (1 - .93 * x)
        for q, e in zip(st, s0): q.default_value = e * (1 - .9 * x)
        for o, e in zip(nb, (9000, 6500)): o.data.energy = e * x * st_
        k['leinwand'](lein * (1 - .86 * x))
    SL = [o for o in bpy.context.scene.objects if o.name not in vor and o.type == 'MESH' and any(m and m.name.startswith('Strahl_') for m in o.data.materials)]

    def strahlen_(an):      # True/False oder Anteil der sichtbaren Strahlen
        for i, o in enumerate(SL): o.hide_render = (i * .618) % 1 >= an
    k['ton'] = ton; k['strahlen'] = strahlen_; return k


def stell(b, ort, rz=pi, g=2.4, rx=0., ry=0.): b.wurzel.scale = (g,) * 3; b.wurzel.location = ort; b.wurzel.rotation_euler = (rx, ry, rz)
def maulort(b, vor=3.4): return basis_matrix(b.kopf) @ Vector((0, -vor, -.9))


def sternaugen_licht(n, st=60): return licht('POINT', (0, -1.0, .8), st, (.62, .80, 1), .2, eltern=n.kopf)


def platzen(ort, zeit, n=130, saat=4, kraft=8, gr=.085, dauer=.9):
    """Nilo zerspringt in Sterne (oder taucht aus ihnen auf)."""
    return E.Teilchen(ort, n, zeit, kraft, 'brocken', groesse=gr, richtung=(0, 0, .25), streu=1.1, schwer=.4, saat=saat, mats=[leuchtmat('SternW', (.80, .91, 1), 11), leuchtmat('SternB', (.36, .58, 1), 6)], dauer=dauer)


def erscheint(f, t, a, d=.16):
    """Größe einer Figur, die aus dem Nichts ploppt."""
    f.wurzel.scale = (max(.001, raus(t, a, a + d) * (1 + feder(t, a + d * .6, .10, 4, 9))),) * 3


# ------------------------------------------------------------ 104 Das Türchen
@szene(104)
def s104(z):
    a, b = z.bei('aufgerissen') - .12, z.s[1] - .06; k = arena(rot=.9); n = nilo(laterne=False); na = nachtaugen(n); grund(n, ort=NP, drehung=0); LO = NP + Vector((.05, -1.55, 1.72)); h = GrosseLaterne(LO, .62, oel=.10, licht_st=60); wo = Nachtwolke(110, 5); M = LO + Vector((0, -.35, .78))
    licht3(NP + Vector((0, 0, 4)), .36, 0, abstand=7); nl = licht('POINT', M + Vector((0, -.5, .1)), 0, (.42, .64, 1), .35); dr = [E.druckring(M, b + .04 + .10 * i, 5 + 4 * i, .45, (.55, .76, 1), 5, achse=(0, 0, 0)) for i in range(2)]; fu = platzen(M, b + .02, 110, 6, 13, .06, 1.1); ss = sternstaub(260, NP + Vector((0, -2, 4)), (16, 8, 10), 9, .03); rf = E.Teilchen(LO + Vector((.25, -.42, .75)), 16, .42, 3.4, 'funken', (1, .62, .2), 16, .035, (.4, -1, .5), .6, saat=8, dauer=.5)

    def pose(t):
        k['pose'](t); x = .06 * raus(t, .40, .50) + .16 * weich(t, .55, a); g = weich(t, b - .02, b + .13); of = x + (1.0 - x) * g; h.offen(of); h.glut(1 - .5 * weich(t, .5, a) - .45 * g, t); w = raus(t, b, b + .28)
        lebe(n, t, wind=.05 + 1.1 * w, haar=.05 + 1.05 * w, rumpf=(-.10 * w, 0, 0), **P['locker']); greif(n, 'L', LO + Vector((.55, .28, .10))); hx = Vector(misch(LO + Vector((.42, -.52, .72)), LO + Vector((-.30, -.95, .80)), weich(t, .55, a))); hx = Vector(misch(hx, NP + Vector((-2.15, -.55, 3.5)), g)); greif(n, 'R', hx); schau(n, LO + Vector((0, -.6, .9)) if t < b else NP + Vector((0, -20, 9)), .8)
        an = t > b + .16; n.mimik('zu' if an else ('offen' if t < a else 'wuetend'), 'strich'); na(an)
        wo.pose(t - b + 2, M, weich(t, b, b + .5) * 1.0, 1.2 + 7.5 * weich(t, b, b + .7), .35 + .75 * w, (-1.5, -.10, 1.15), .40, 1.1); nl.data.energy = 26 * weich(t, .45, a) + 240 * g; [d(t) for d in dr]; fu.pose(t); rf.pose(t); ss.location = (0, 0, .5 * (t - b)); ss.hide_render = t < b
    z.cam(0, LO + Vector((1.15, -2.5, 1.35)), LO + Vector((.02, -.1, .78)), LO + Vector((.75, -2.1, 1.1)), LO + Vector((.02, -.1, .78)), linse=40, blende=.9)
    z.cam(a, NP + Vector((.9, -4.3, 4.0)), NP + Vector((0, 0, 4.45)), NP + Vector((.6, -3.7, 3.95)), NP + Vector((0, 0, 4.5)), linse=42, blende=.7)
    z.cam(b, 0, 0, linse=25, bahn=erschuettert(NP + Vector((1.1, -6.2, 2.5)), NP + Vector((-.3, 0, 3.9)), NP + Vector((1.2, -7.6, 1.9)), NP + Vector((-.5, 0, 4.9)), b + .05, .30))
    z.nachher = lambda t: dict(blitz=.45 * max(0, 1 - abs(t - b - .06) / .07)); return pose


# ------------------------------------------------------------ 105 Die Nacht steht auf
@szene(105)
def s105(z):
    b = .72; k = arena(rot=1.0, lein=.75, proj=.9, echte=False); n = nilo(); na = nachtaugen(n, 4); r = nachtfigur(Figur('Riese', 'kerze', laterne=False), True, 9); r.unsichtbar_fuer_schatten(); RO = Vector((-.5, 12.5, 3.3)); wo = Nachtwolke(90, 8); w2 = Nachtwolke(60, 12); ss = sternstaub(620, (0, 9, 14), (50, 20, 26), 10, .05, 9); dr = [E.druckring(NP + Vector((0, 3.5, 2)), b + .12 * i, 14 + 7 * i, .8, (.50, .72, 1), 4.5, achse=(0, 0, 0)) for i in range(2)]
    licht3(NP + Vector((0, 0, 7)), .55, 0, warm=(1, .74, .50), kalt=(.40, .64, 1), abstand=8, kante=1.9); ul = licht('POINT', NP + Vector((0, 3.2, 5)), 900, (.40, .62, 1), 1.0); gl = licht('AREA', (0, 11, 22), 5200, (.34, .54, 1), 12, ziel=(0, -12, 1)); gl.visible_camera = False

    def pose(t):
        k['pose'](t); h = 2.3 * weich(t, .05, 1.5) + .12 * S(t * 2.1); u = raus(t, .15, 1.2); p = {s_: (misch(P['locker'][s_], HELD[s_], u) if s_ in P['locker'] else (HELD[s_] * u)) for s_ in HELD}
        grund(n, ort=NP + Vector((0, 0, h)), drehung=0); lebe(n, t, wind=.55, haar=.55, schweben=.95 * u, rumpf=(-.10 * u, 0, 0), **p); schau(n, NP + Vector((0, -16, 2.5 + h)), .6); n.hand_offen('R', True); n.hand_offen('L', True); an = t > .26; n.mimik('zu', 'strich'); na(an, 1 - weich(t, .26, .42))
        g = weich(t, b - .05, b + .95); gr = 1.0 + 3.6 * g; r.wurzel.location = RO + Vector((0, 0, -14 * (1 - g))); r.wurzel.rotation_euler = (0, 0, 0); tv = t - .12; lebe(r, tv, wind=.35, haar=.35, schweben=.8, rumpf=(.06, 0, 0), **p); r.wurzel.scale = (gr,) * 3; r.kopf.rotation_euler = (.24, 0, .05 * S(t * 1.1)); r.hand_offen('R', True); r.hand_offen('L', True); nacht_blinzel(r, 1 - weich(t, b + .62, b + .85))
        wo.pose(t + 3, (0, 15.5, 4), 1.0 * weich(t, .2, b + .5), 8.5, 2.6, (-.9, -.1, .35), 1.0, .30); w2.pose(t + 5, (0, 15.5, 4), 1.0 * weich(t, .2, b + .5), 8.5, 2.6, (.9, -.1, .35), 1.0, .30); ss.location = (0, 0, .9 * t); ss.hide_render = t < b - .1; [d(t) for d in dr]; ul.location.z = NP.z + 4 + h; gl.data.energy = 15000 * g; k['ton'](.8 * g, .45)
    z.cam(0, NP + Vector((.95, -4.9, 4.4)), NP + Vector((0, 0, 4.7)), NP + Vector((.55, -4.2, 4.9)), NP + Vector((0, 0, 5.75)), linse=38, blende=.8)
    z.cam(b, 0, 0, linse=19.5, bahn=lambda x, t: (Vector(misch((1.3, -6.6, 6.0), (1.0, -8.0, 5.5), x)) + wackel(t, b + .25, .22, 7, 3), misch((0, 6, 11.6), (-.2, 6, 13.1), weich(x, 0, .8)), .05 * (1 - x)))
    return pose


# ------------------------------------------------------------ 106 Nicht mehr da
@szene(106)
def s106(z):
    p0 = z.bei('und ich war') - .05; a, b, c = z.s[1] - .05, z.s[2] - .05, z.s[3] - .05; k = arena(rot=.95, echte=False); bi = Biest(2.4); n = nilo(); na = nachtaugen(n); licht('AREA', (-15, 4, 22), 5200, (.50, .60, 1), 8, ziel=(0, -12, 9)); licht('AREA', (22, -6, 20), 2600, (1, .46, .24), 7, ziel=(0, -10, 10)); kl = licht3(NP + Vector((0, 0, 4)), .36, pi, warm=(.66, .80, 1), abstand=7)
    BJ = Vector((0, -9.5, -.2)); tz = p0 + .42; HR = Vector((-1.7, -29.3, 0)); UB = Vector((1.2, -2.2, 28.7)); st1 = platzen(NP + Vector((0, 0, 3)), tz, 170, 4, 10, .11, 1.3); st2 = platzen(HR + Vector((0, 0, 3)), a + .08, 70, 5, 6, .07); st3 = platzen(UB + Vector((0, 0, -3)), b + .08, 70, 6, 6, .07); wo = Nachtwolke(50, 6)
    l2 = licht('AREA', HR + Vector((5, -4, 6)), 300, (.66, .80, 1), 3, ziel=HR + Vector((0, 0, 3.8))); l3 = licht('AREA', UB + Vector((-4, 8, -7)), 900, (.66, .80, 1), 3, ziel=UB + Vector((0, 0, -4))); ul = licht('AREA', (0, -21, .5), 260, BLAU, 8, ziel=(0, -15, .8)); l4 = [licht('AREA', (11, -27, 19), 0, (.55, .48, 1), 5, ziel=(1, -6, 11)), licht('AREA', (-9, -25, 21), 0, (.40, .62, 1), 5, ziel=(1, -6, 13))]; rnd = random.Random(7); AU = leuchtmat('NachtAuge', (.82, .93, 1), 14); augen = []; ck = lambda t: t - c
    for (r, p), (x, y, q) in k['sitze'].items():
        if r > 3: continue
        e = leer('UA', ort=(x + rnd.uniform(-.25, .25), y - .25 + rnd.uniform(0, .4), q + .62 + rnd.uniform(-.06, .08))); e.rotation_euler = (0, rnd.uniform(-.25, .25), 0); [kugel('UAk', .125, eltern=e, ort=(s * .23, 0, 0), skal=(.85, .5, 1.45), n=14, mats=[AU]) for s in (-1, 1)]; augen.append((e, x, r, rnd.uniform(0, .12)))

    def pose(t):
        k['pose'](t); st1.pose(t); st2.pose(t); st3.pose(t); weg_ = Vector((0, 0, -90)); u = min(1, max(0, (t - .30) / max(.2, tz + .05 - .30))); [setattr(o.data, 'energy', e_) for o, e_ in zip(kl, (220, 420, 90) if t < a else (0, 0, 0))]; l2.data.energy = 90 if a <= t < b else 0; [setattr(o.data, 'energy', 4200 if a <= t < b else 0) for o in l4]; l3.data.energy = 420 if b <= t < c else 0; ul.data.energy = 150 if t >= c else 0
        k['strahlen'](not p0 <= t < a); k['leinwand'](.95 if t < a else (.22 if t < b else .5))
        if t < a:
            y = misch(BP.y, BJ.y, u ** .9); stell(bi, (0, y, misch(0, BJ.z, u) + 5.0 * S(pi * u)), rx=.10 * C(pi * u) * (1 if 0 < u < 1 else 0)); bi.leben(t, 1.2)
            if u <= 0: bi.verbeug(.45 * weich(t, 0, .25), t); bi.kiefer.rotation_euler = (.5, 0, 0)
            elif u < 1: bi.sprung(min(1, u * 4), .95)
            else: v = weich(t, tz + .05, tz + .16); v2 = weich(t, tz + .42, tz + .80); bi.steh(t, .95 * (1 - v) + .03, kopf=(.45 * v - .1 - .25 * v2, .12 * feder(t, tz + .1, 1, 2, 3), .55 * v2 * S((t - tz) * 5)), hals=(.62 * v - .50 * v2, 0, .2 * v2 * S((t - tz) * 5)))
            weg1 = t >= tz; grund(n, ort=NP + (weg_ if weg1 else Vector((0, 0, 0))), drehung=0); lebe(n, t, wind=.35 + .4 * u, **P['locker']); schau(n, (0, -20, 14), .7); n.mimik('offen', 'strich'); na(True); n.wurzel.scale = (1, 1, 1); wo.pose(t + 1, NP + Vector((0, 0, 2.5)), 1.0 * weich(t, tz - .05, tz + .2) * (1 - weich(t, tz + .5, tz + 1.1)), 3.2, .9, (0, .2, .5), 1.3, .9)
        elif t < b:
            stell(bi, (0, -4.0, 1.9)); q = t - a; bi.steh(t, .05, kopf=(.18, .10 * S(q * 5), .45 * S(q * 5.5)), hals=(.46, 0, .25 * S(q * 5.5))); bi.leben(t, .25); grund(n, ort=HR, drehung=.30); lebe(n, t, wind=.15, **P['verschraenkt']); schau(n, (.9, -40, 3.6), .8); n.mimik('genervt', 'strich'); na(False); erscheint(n, t, a + .05); wo.pose(0, weg_, 0)
        elif t < c:
            q = t - b; stell(bi, BJ); bi.steh(t, .10, kopf=(-.55 * weich(q, .25, .6), 0, .18 * S(q * 3)), hals=(-.42 * weich(q, .2, .6), 0, 0)); bi.leben(t, .25); grund(n, ort=UB, drehung=0); lebe(n, t, wind=.0, haar=.35, schweben=.25, **P['verschraenkt']); n.wurzel.rotation_euler = (pi, 0, .18 + .05 * S(q * 2)); schau(n, (.6, 9, 22.5), .8); n.mimik('offen', 'strich'); na(False); erscheint(n, t, b + .05); wo.pose(0, weg_, 0)
        else: stell(bi, (0, 0, -120)); grund(n, ort=weg_, drehung=0); lebe(n, t); wo.pose(0, weg_, 0)
        zu_ = 1 - abs(C(pi * min(1, max(0, (t - z.d + .62) / .2))))
        for e, x, r, v in augen: o = raus(t, c + .12 + (x + 14) * .034 + r * .07 + v, c + .22 + (x + 14) * .034 + r * .07 + v); e.scale = (1, 1, max(.02, o * (1 - .95 * zu_))); e.hide_render = t < c or o < .03
    z.cam(0, 0, 0, linse=24, schnell=True, bahn=lambda x, t: (Vector(misch((1.3, 7.6, 9.9), (1.2, 6.2, 9.3), x)) + wackel(t, .32, .16), (misch(-.5, -.2, x), -14, misch(8.8, 12.2, x)), .04))
    z.cam(p0, 0, 0, linse=25, bahn=lambda x, t: (Vector(misch((9.8, 7.8, 12.0), (11.0, 9.0, 12.4), x)) + wackel(t, tz + .06, .5), misch((0, -3.0, 8.0), (0, -2.6, 8.8), x), 0.))
    z.cam(a, (1.5, -34.0, 4.5), (.1, -20, 8.3), (1.0, -33.9, 4.5), (.1, -20, 8.5), linse=19)
    z.cam(b, (4.8, 11.5, 21.8), (.3, -3, 22.6), (4.1, 9.8, 22.2), (.4, -3, 22.8), linse=28)
    z.cam(c, (-15, -22.2, .95), (-11.5, -14, 1.25), (4.5, -23.4, 1.05), (4.0, -14, 1.75), linse=25)
    return pose


# ------------------------------------------------------------ 107 Feuer aus
def feuermat():
    m = bpy.data.materials.new('FeuerW'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; aus = N('ShaderNodeOutputMaterial'); ge = N('ShaderNodeNewGeometry'); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .62; no.inputs['Detail'].default_value = 5; no.inputs['Distortion'].default_value = 1.6; L(ge.outputs['Position'], no.inputs['Vector'])
    lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; rr = N('ShaderNodeValToRGB'); L(no.outputs[0], rr.inputs[0]); cr = rr.color_ramp; cr.elements[0].position = .36; cr.elements[0].color = (.42, .012, .002, 1); cr.elements[1].position = .72; cr.elements[1].color = (1, .60, .12, 1); q = cr.elements.new(.52); q.color = (1, .15, .006, 1)
    em = N('ShaderNodeEmission'); L(rr.outputs[0], em.inputs[0]); em.inputs[1].default_value = 1.15; tr = N('ShaderNodeBsdfTransparent'); mx = N('ShaderNodeMixShader'); mr = N('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs[1].default_value = .85; mr.inputs[2].default_value = .25; L(lw.outputs['Facing'], mr.inputs[0]); L(mr.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], aus.inputs[0]); return m


class Feuer:
    """Feuerstoß aus Kugeln mit weichem Rand. Ab halt bleiben sie stehen und sind Sterne."""

    def __init__(s, n=230, saat=5):
        rnd = random.Random(saat); m = feuermat(); W = [leuchtmat('SternW', (.80, .91, 1), 11), leuchtmat('SternB', (.36, .58, 1), 6)]; s.k = []
        for i in range(n):
            o = kugel('Fe', 1, n=18, mats=[m]); o.visible_shadow = False; w = kugel('FeS', rnd.choice((.07, .09, .12, .17, .25)), n=10, mats=[W[i % 3 == 0]]); w.visible_shadow = False; a = rnd.uniform(0, 2 * pi); s.k.append((o, w, rnd.random(), a, rnd.uniform(.15, 1) ** .6, rnd.uniform(.7, 1.35), rnd.uniform(0, 6)))

    def pose(s, t, von, nach, halt, t0=.25, tempo=1.25, weite=9.0):
        u = min(t, halt); von, nach = Vector(von), Vector(nach); an = t < halt; f = max(0, (u - t0) * tempo * 1.3)
        for o, w, p, a, r, g, ph in s.k:
            q = (p + (u - t0) * tempo) % 1; da = q <= f; br = weite * q ** 1.15 * r; c = von.lerp(nach, q); pos = c + Vector((C(a + q) * br, 0, S(a + q) * br * .72 + 1.2 * q * q)); pos.z = max(pos.z, c.z - 3.0 * q); o.location = pos; gr = (.35 + 3.1 * q) * g; o.scale = (gr * (1 + .1 * S(u * 13 + ph)), gr, gr * (1 + .12 * S(u * 11 + ph))); o.hide_render = not (an and da)
            w.location = pos + Vector((C(a + q) * (1.2 + 3.5 * p), 0, S(a + q) * 2.2 * p + .15 * S((t - halt) * 1.3 + ph))); k = 1 + .3 * S(t * 6 + ph); w.scale = (k, k, k) ; w.hide_render = an or not da


def schnipphand(m, ort, dreh=(0, 0, 0), gr=1.0):
    """Große rechte Hand mit Gelenken für das Fingerschnippen, Finger nach +Z, Handfläche nach -Y. setze(x): 0 gespannt, 1 geschnippt."""
    e = leer('SHand', ort=ort); e.rotation_euler = dreh; e.scale = (gr,) * 3; AE, FU, PA = (bpy.data.materials[q] for q in ('Mantel_kerze', 'Futter_kerze', 'Paspel_kerze')); kasten('SHb', (.66, .40, .66), .16, eltern=e, ort=(0, .02, 0), mats=[m]); kasten('SHae', (1.0, 1.0, 1.5), .22, eltern=e, ort=(0, .04, -1.24), mats=[AE]); kasten('SHst', (.94, .94, .16), .06, eltern=e, ort=(0, .04, -.46), mats=[FU]); rohr('SHp', [(.49 * C(w) * (1.12 if abs(S(2 * w)) > .6 else 1), .04 + .49 * S(w) * (1.12 if abs(S(2 * w)) > .6 else 1), -.38) for w in [2 * pi * i / 24 for i in range(25)]], .026, eltern=e, mats=[PA])

    def finger(x, y, q, l1, l2, d):
        g1 = leer('G1', e, (x, y, q)); kasten('F1', (d, d, l1 + d * .5), d * .46, eltern=g1, ort=(0, 0, l1 / 2), mats=[m]); g2 = leer('G2', g1, (0, 0, l1)); kasten('F2', (d * .96, d * .96, l2 + d * .5), d * .46, eltern=g2, ort=(0, 0, l2 / 2), mats=[m]); return g1, g2
    fi = [finger(-.24 + .16 * i, -.02, .30, (.34, .38, .36, .28)[i], (.28, .30, .28, .22)[i], .165) for i in range(4)]; da = finger(-.20, -.20, -.02, .32, .24, .18)

    def setze(x):
        for i, (v, w) in enumerate((((.28, .35), (.20, .30)), ((.72, 1.25), (1.75, 1.45)), ((1.55, 1.5), (1.75, 1.5)), ((1.65, 1.5), (1.75, 1.5)))): fi[i][0].rotation_euler = (misch(v[0], w[0], x), 0, 0); fi[i][1].rotation_euler = (misch(v[1], w[1], x), 0, 0)
        da[0].rotation_euler = (misch(.74, .30, x), misch(.22, -.30, x), 0); da[1].rotation_euler = (misch(-.05, -.15, x), 0, 0)
    setze(0); return e, setze


@szene(107)
def s107(z):
    w = min(z.bei('ausgeknipst') + .08, z.d - 1.15); a, b = w - .46, w + .26; k = arena(rot=.9, himmel=True); bi = Biest(2.4); stell(bi, BP); n = nilo(); grund(n, ort=NP, drehung=0); fe = Feuer(); MO = Vector((700, 0, 10)); hm = n.haende['R']['faust'][0].data.materials[0]; sh, setz = schnipphand(hm, MO, (0, 0, .95)); hf = Feuer(130, 9); nw = kasten('NachtWand', (60, .1, 60), 0, ort=MO + Vector((14, 18, 0)), dreh=(0, 0, -.65), mats=[E.nachthaut('NachtTief', hell=12, grund=(.002, .005, .03), nebel=(.05, .10, .42), rand=0)])
    fl = licht('AREA', (0, -9, 9), 0, (1, .36, .06), 8, ziel=NP + Vector((0, 0, 3))); f2 = licht('AREA', (0, -20, 20), 0, (1, .36, .06), 14, ziel=(0, 4, 2)); fl.visible_camera = f2.visible_camera = False; hl = [licht('AREA', MO + Vector(v), 0, c_, 2, ziel=MO + Vector((0, 0, .2))) for v, c_ in (((-4, -2, 2), (1, .42, .10)), ((3, 3, 3), (1, .42, .10)), ((-3, -4, 1), (.80, .88, 1)), ((3, 3, 2.5), (.36, .60, 1)))]; [setattr(l, 'visible_camera', False) for l in hl]; fk = E.Teilchen(MO + Vector((-.3, -.45, .5)), 46, w, 4.5, 'funken', (.70, .86, 1), 20, .05, (0, -.3, .6), 1.0, 3, 6, dauer=.55); dr = E.druckring(MO + Vector((-.3, -.45, .5)), w, 2.6, .35, (.62, .80, 1), 6, achse=(0, 0, -.7)); kl = licht3(NP + Vector((0, 0, 4)), .6, pi, warm=(.62, .78, 1), abstand=7); rl = licht('AREA', (-4, -12, 18), 0, (.42, .60, 1), 6, ziel=(0, -22, 12))

    def pose(t):
        an = t < w; ff = (.9 + .1 * S(t * 31)) * weich(t, .18, .42) if an else 0; k['pose'](t); k['ton'](0 if an else 1, .5); f2.data.energy = 22000 * ff; fl.data.energy = 3600 * ff; [setattr(l, 'hide_render', False) for l in kl]; [setattr(l.data, 'energy', (0 if an else e_)) for l, e_ in zip(kl, (250, 520, 70))]; rl.data.energy = 0 if an else 3800
        mx = weich(t, 0, .2) if an else 1 - weich(t, b + .15, b + .55); bi.steh(t, .05 + .85 * mx, kopf=(.10, 0, (.05 * S(t * 7) if an else .22 * weich(t, b + .5, b + .9))), hals=(.42, 0, 0)); bi.leben(t, .5); mo = maulort(bi, 3.0); fe.pose(t, mo, NP + Vector((0, -7, 3.5)), w, .12, 1.25, 13)
        lebe(n, t, wind=.9 if an else .12, **P['locker']); x = weich(t, a - .2, a + .1); greif(n, 'R', NP + Vector((-2.1, -.5, 5.6)), x=x); schau(n, (0, -20, 12), .8); n.mimik('genervt', 'strich')
        nw.hide_render = an; k['strahlen'](t < b); setz(raus(t, w - .03, w + .05)); sh.location = MO + Vector((0, 0, .06 * feder(t, w, 1, 5, 9))); hf.pose(t, MO + Vector((9.5, 6, -7)), MO + Vector((8.8, 5.8, .5)), w, -2, .9, 12.0); [setattr(l.data, 'energy', e_) for l, e_ in zip(hl, (75, 110, 15, 0) if an else (0, 0, 75, 170))]; fk.pose(t); dr(t)
    z.cam(0, 0, 0, linse=23, bahn=lambda x, t: (Vector(misch((.9, 9.6, 9.3), (.8, 8.6, 9.0), x)) + .05 * Vector((S(t * 41), 0, S(t * 53))), (0, -9, 8.9), .03))
    z.cam(a, MO + Vector((-2.35, -3.0, .65)), MO + Vector((0, -.1, .12)), MO + Vector((-2.0, -2.6, .55)), MO + Vector((0, -.1, .14)), linse=38, blende=1.0, fokus=MO + Vector((-.2, -.4, .4)))
    z.cam(b, (.8, 8.6, 9.0), (0, -9, 9.0), (1.0, 11.0, 10.6), (0, -9, 9.8), linse=23, kurve='raus')
    def nach_(t):
        an = t < w; x = weich(t, .18, .42)
        return dict(toenung=((.95, .42, .10), .28 * x), gluehen=.7) if an else dict(toenung=((.24, .40, .90), .48), blitz=.35 * max(0, 1 - (t - w) / .09))
    z.nachher = nach_; return pose


# ------------------------------------------------------------ 108 Oben und unten
def popcorn(n, mitte, weite, saat=3):
    rnd = random.Random(saat); m = mat('Popcorn', (1, .86, .55), rau=.8, leucht=.10, leuchtfarbe=(1, .8, .5)); out = []
    for i in range(n):
        o = kugel('Pop', rnd.uniform(.10, .17), skal=(1, .8, .9), n=8, mats=[m]); q = kugel('Pop2', .11, eltern=o, ort=(.10, .03, .05), n=8, mats=[m]); out.append((o, Vector([c_ + rnd.uniform(-g, g) for c_, g in zip(mitte, weite)]), rnd.uniform(.5, 1.3), rnd.uniform(0, 6)))
    return out


@szene(108)
def s108(z):
    from engine.requisiten import sessel_netz
    a = z.bei('und ich') - .05; b = a + .62; k = arena(rot=.55, lein=.55, himmel=True); bi = Biest(2.4); n = nilo(); na = nachtaugen(n); licht3(NP + Vector((0, 0, 4)), .4, pi, warm=(.70, .82, 1), abstand=7); vl = licht('AREA', NP + Vector((-3, -7, 6)), 200, (.72, .84, 1), 2.5, ziel=NP + Vector((0, 0, 4.3))); ll = licht('AREA', (10, 4, 16), 5200, (.48, .64, 1), 8, ziel=(0, -20, 15)); up = licht('AREA', (-8, -8, 30), 6000, (.42, .62, 1), 9, ziel=(0, -14, 24)); rnd = random.Random(8); me = bpy.data.objects['SesselI'].data; se = []
    for i, s in enumerate(((1, 2), (1, 5), (1, 9), (1, 11), (2, 4), (2, 10), (3, 3), (3, 7), (3, 8), (3, 10), (4, 2), (4, 7), (4, 12), (2, 7), (2, 12), (1, 14))): x, y, q = k['sitze'][s]; se.append((objekt('FlugS', me), Vector((x, y, q)), rnd.uniform(.0, .35), rnd.uniform(5, 10), Vector([rnd.uniform(-1.6, 1.6) for _ in range(3)])))
    po = popcorn(150, (0, -6, 4), (20, 13, 3)); ss = sternstaub(300, (0, -8, 18), (44, 30, 26), 10, .045, 8)

    def roll(t): return pi * weich(t, a + .12, a + 1.25)

    def pose(t):
        k['pose'](t); k['strahlen'](.4 if t < b else .25); k['ton'](.55 + .4 * weich(t, a, a + .8), .9); f = max(0, t - a - .12); u = weich(t, .15, a + .1); fall = 5.5 * f * f + 2 * f; stell(bi, (misch(0, -2, min(1, f)), -25, 5.5 * u + .5 * S(t * 7) * u + fall), rx=-.16 * u + .55 * min(1.6, f), ry=.9 * weich(f, .1, 1.6), rz=pi); bi.sprung(.55 + .2 * S(t * 6), .35 + .45 * weich(f, 0, .3)); bi.leben(t * (1.5 if f == 0 else 2.6), 1.9)
        if f > 0:
            for i in range(4): bi._bein(i, (-.9 if i < 2 else .7) + .6 * S(t * 15 + i * 1.7), -.4 if i < 2 else .6, 0)
        lebe(n, t, wind=.10, **P['locker']); grund(n, ort=NP, drehung=0); x = weich(t, a - .25, a + .08); greif(n, 'R', NP + Vector((-1.5, -1.35, 4.15)), x=x); H_ = n.unterarm['R'].children[-1]; H_.rotation_euler = (0, 0, 1.5 - 2.9 * weich(t, a + .10, a + .55)); n.hand_offen('R', x > .3); schau(n, (0, -25, 15 + min(12, fall)), .7); n.mimik('genervt', 'strich'); na(False); up.location.z = 30
        for o, p, v, g, w in se: q = max(0, f - v); o.location = p + Vector((w.x * .6 * q, w.y * .6 * q, .5 * g * q * q + .6 * q if q else 0)); o.rotation_euler = tuple(w * q); o.hide_render = q <= 0
        for o, p, v, w in po: q = max(0, f - v * .15); o.location = p + Vector((S(w) * q, C(w) * q, 4.2 * v * q * q)); o.rotation_euler = (w + q * 3, q * 2, 0); o.hide_render = q <= 0
        ss.location = (0, 0, 2 * f); vl.data.energy = 190 if t < b else 80
    z.cam(0, (1.1, 8.8, 9.8), (0, -25, 12.0), (.9, 10.2, 9.9), (0, -25, 15.0), linse=23)
    z.cam(a, 0, 0, linse=34, blende=1.1, bahn=lambda x, t: (misch(NP + Vector((.9, -5.3, 4.2)), NP + Vector((.6, -4.7, 4.1)), x), misch(NP + Vector((-.45, 0, 4.1)), NP + Vector((-.4, 0, 4.15)), x), roll(t)))
    z.cam(b, 0, 0, linse=18, bahn=lambda x, t: (misch((.9, 8.8, 9.6), (1.0, 10.4, 9.4), x), misch((0, -18, 11.0), (0, -18, 16.5), weich(x, 0, .9)), roll(t)))
    z.nachher = lambda t: dict(toenung=((.32, .44, .78), .25)); return pose


# ------------------------------------------------------------ 109 Elf Sekunden
def band(name, b, h, t_, dicke, mm, neig=0., saat=0):
    """Ein Ring aus Nacht um einen Körper (Breite b, Höhe h) mit leichtem Schwung."""
    return rohr(name, [((b * C(w)), neig * S(w) + .25 * S(3 * w + saat), h * S(w)) for w in [2 * pi * i / 36 for i in range(37)]], dicke, mats=[mm])


@szene(109)
def s109(z):
    a = z.s[1] - .06; e_ = z.bei('elf') + .02; k = arena(rot=.55, lein=.5, himmel=True, ohne=((2, 8),)); k['ton'](.72, 1.0); bi = Biest(2.4); n = nilo(); SO = Vector((-3.4, -2.5, 7.6)); se = objekt('Thron', bpy.data.objects['SesselI'].data); nm, rm = E.nachthaut(), leuchtmat('BandR', (.45, .68, 1), 4.5); R_ = leer('Baender'); BO = Vector((7.5, -17.5, 4.6))
    for i, (y, br, ho, q) in enumerate(((-1.9, 1.85, 2.15, .4), (-.4, 1.95, 2.2, .1), (1.2, 1.75, 1.95, 0), (2.8, 1.6, 1.8, -.1))):
        o = band('Band%d' % i, br, ho, 0, .34, nm, .9 * (-1) ** i, i); o.parent = bi.leib; o.location = (0, y, q); o.visible_shadow = False
        for s in (-1, 1): p = band('BandK%d' % i, br * 1.0, ho * 1.0, 0, .045, rm, .9 * (-1) ** i, i); p.parent = bi.leib; p.location = (0, y + .36 * s, q); p.visible_shadow = False
    sb = band('BandS', .66, .66, 0, .13, nm, .2, 2); sb.parent = bi.kopf; sb.location = (0, -2.35, -.35); ss = sternstaub(420, (0, -10, 13), (44, 26, 24), 10, .05, 9); licht('AREA', (-12, 2, 22), 5200, (.50, .68, 1), 8, ziel=BO + Vector((0, 4, 9))); licht('AREA', (16, -10, 10), 2400, (.66, .44, 1), 6, ziel=BO + Vector((0, 4, 9))); l3 = licht3(SO + Vector((0, 0, 3.4)), .36, pi, warm=(1, .78, .54), abstand=8, kante=2.0)
    FO = SO + Vector((0, 0, 1.28 + 3.7)); sl = licht('SPOT', FO + Vector((1.5, 11, 3.5)), 0, (1, .93, .80), .03, ziel=FO, kegel=.55); sl.data.spot_blend = .05; go = leer('Blende', ort=sl.location); go.rotation_euler = sl.rotation_euler
    for s in (-1, 1): q = kasten('Bl', (4, 4, .02), 0, eltern=go, ort=(s * 2.02, 0, -2.0), mats=[mat('Schwarz', (0, 0, 0))]); q.visible_camera = q.visible_diffuse = q.visible_glossy = False
    r0 = sl.rotation_euler.copy(); e3 = [o.data.energy for o in l3]

    def pose(t):
        k['pose'](t); hu = .35 * S(t * 1.5); so = SO + Vector((0, 0, hu)); se.location = so; se.rotation_euler = (.05, .04 * S(t * 1.1), pi); stell(bi, BO + Vector((0, 0, .5 * S(t * .9))), rz=pi + .15, rx=.10 * S(t * 1.3), ry=.14 * S(t * 1.1)); bi.steh(t, .03, kopf=(.10, .10 * S(t * 9), .12 * S(t * 7)), hals=(.25, 0, 0)); k['strahlen'](.35); bi.leben(t * .8, .15)
        for i in range(4): bi._bein(i, (-.75 if i < 2 else .55) + .10 * S(t * 11 + i * 2), .9 if i >= 2 else -1.0, 0)
        for i, (f1, f2, x) in enumerate(bi.fluegel): f1.rotation_euler = (0, -x * -.75, -x * 1.15); f2.rotation_euler = (0, x * .8, 0)
        grund(n, ort=so + Vector((0, .15, 1.28)), drehung=pi, **P['sitzt']); lebe(n, t, atem=1.2); n.bein['R'].rotation_euler = (-1.62, 0, 0); n.bein['L'].rotation_euler = (-1.98, 0, -.42); n.knie['L'].rotation_euler = (1.15 + .10 * S(t * 4), 0, 0); n.rumpf.rotation_euler = (-.10, 0, 0)
        greif(n, 'R', so + Vector((1.45, .55, 3.0))); greif(n, 'L', so + Vector((-1.45, .55, 3.0))); schau(n, so + Vector((.5, 12, 5.0)), .8, neigen=.10); fr = t > e_ + .42; au = 'offen' if not fr else ('schock' if t > e_ + .75 else 'offen'); n.mimik(bl(n, t, 'froh' if t < a else au) if not fr else au, 'grins' if t < e_ + .75 else 'strich')
        v = misch(-.085, .012, weich(t, e_, e_ + .7)); sl.data.energy = 0 if t < e_ - .05 else 22000; k['projektor'].setze(.6, .6 if t < a else .08); [setattr(o.data, 'energy', q * (1 if t < a else .42)) for o, q in zip(l3, e3)]; M_ = Euler(r0).to_matrix() @ Matrix.Rotation(v, 3, 'Y'); sl.rotation_euler = M_.to_euler(); go.rotation_euler = M_.to_euler()
    z.cam(0, (-.6, 11.0, 12.0), (1.9, -8, 13.2), (-1.0, 9.0, 12.1), (1.7, -8, 13.4), linse=23)
    z.cam(a, FO + Vector((1.0, 5.0, .25)), FO + Vector((0, 0, .02)), FO + Vector((.55, 3.9, .15)), FO + Vector((0, 0, .1)), linse=40, blende=.8)
    z.nachher = lambda t: dict(toenung=((.34, .46, .78), .15)); return pose


# ------------------------------------------------------------ 110 Die Lampe
@szene(110)
def s110(z):
    a, b = z.bei('die Lampe') - .05, z.bei('auf mich') + .02; k = arena(rot=.55, lein=.5, proj=1.0, ohne=((2, 8), (8, 7))); k['ton'](.5, .8); pr = k['projektor']; s, so = oben_am_projektor(k, -5.9); so = Vector((-6.9, 31.3, 9.95)); n = nilo(); na = nachtaugen(n); NO = Vector((0, -2.5, 7.4)); wo = Nachtwolke(110, 7); ss = sternstaub(420, (0, -4, 11), (26, 12, 16), 10, .06, 9); PK = Vector((0, 36, 17))
    vor = {o.name for o in bpy.context.scene.objects}; K.strahl('Sucher', (0, 0, 0), (0, -62, 0), 5.0, 9.0, (1, .90, .68), 1.0)
    for o in [o for o in bpy.context.scene.objects if o.name not in vor]: o.parent = pr.kopf
    sl = licht('AREA', Vector((-10, 22, 19)), 620, (1, .84, .62), 3, ziel=(-4, 29.5, 13.5)); rl = licht('AREA', Vector((-9, 26, 12)), 200, (.50, .68, 1), 3, ziel=(-4.5, 30, 13.5)); licht3(NO + Vector((0, 0, 4)), .5, pi, warm=(.66, .80, 1), abstand=8); vl = licht('AREA', NO + Vector((0, 16, 7)), 0, (1, .95, .84), 9, ziel=NO + Vector((0, 0, 3.5))); vl.visible_camera = False; lf = E.Teilchen(PK + Vector((-6.4, -1, -3.5)), 26, .55, 5, 'funken', (1, .62, .2), 18, .06, (0, -1, .6), .8, saat=3, dauer=.7)

    def dreh(t): return misch(1.05, .74, weich(t, .30, a)) if t < a else misch(.74, .0, weich(t, a, b + .05))

    def pose(t):
        k['pose'](t); w = dreh(t); pr.wurzel.rotation_euler = (0, 0, w); pr.kopf.rotation_euler = (.10 - .0 * w, 0, 0); ru = .05 * feder(t, .32, 1, 4, 3); he = .55 + .45 * weich(t, a, b); pr.setze(1.0 + 2.0 * weich(t, a, b)); lf.pose(t)
        rm = basis_matrix(pr.wurzel) @ Vector((-6.35, -.35, -3.1)); SB = rm + Vector((.15, -1.30, 0)); SB.z = 9.95; st_ = .06 * S(t * 23) * (t > .3); grund(s, ort=SB, drehung=-.22); lebe(s, t, wind=.1, rumpf=(-.30 - ru, .03 * S(t * 19), 0), beinR=-.62 + st_, beinL=-.38 - st_, knieR=.25, knieL=.55, huefte=(0, 0, -.22), armR=(.55, .55, .2), armL=(.55, -.55, -.2), ellR=.15, ellL=.15); schau(s, (-9, 18, 13.5), .6); s.mimik('kneif', 'schrei' if t > .3 else 'strich')
        v = weich(t, b - .12, b + .35); u = weich(t, b + .05, z.d); grund(n, ort=NO + Vector((0, -1.6 * u, .3 * S(t * 1.6))), drehung=pi); lebe(n, t, wind=.2 + .9 * v, haar=.1 + 1.0 * v, schweben=.6, rumpf=(-.14 * v, 0, 0), beinR=.15, beinL=-.25, knieR=.3, knieL=.5, armR=(.05, .4, .45), armL=(-.05, -.4, -.45), ellR=.4, ellL=.4); greif(n, 'L', NO + Vector((-.95, 1.9, 4.5 + .3 * S(t * 1.6))), x=weich(t, b + .12, b + .4)); n.hand_offen('L', True); schau(n, PK, .7); n.mimik('schock' if t < b + .25 else 'kneif', 'o' if t < b + .25 else 'welle'); na(False)
        wo.pose(t + 2, NO + Vector((0, -3.6, 2.8)), .9 * (1 - weich(t, b + .15, z.d - .25)), 4.5 + 6 * v, 1.5 * (1 - .6 * u), (0, -1.5, .25), .75, .5 + .2 * v); ss.location = (0, -14 * u, 1.5 * u); ss.hide_render = t > z.d - .2; vl.data.energy = 2200 * v + 5000 * u
    z.cam(0, (-7.0, 20.4, 15.6), (-3.3, 30.5, 14.3), (-6.2, 21.6, 15.4), (-3.4, 30.7, 14.4), linse=30)
    z.cam(a, (1.2, 13.0, 14.6), (0, 34, 16.0), (.2, 15.5, 15.4), (0, 34, 16.8), linse=24)
    z.cam(b, NO + Vector((1.5, 8.4, 3.2)), NO + Vector((0, 0, 3.5)), NO + Vector((.8, 7.0, 3.5)), NO + Vector((0, 0, 3.8)), linse=30)
    def nach_(t):
        x = weich(t, a + .2, b); y = weich(t, b + .35, z.d - .12)
        if t < b: return dict(gluehen=.55 + .5 * x, blitz=.72 * weich(t, b - .22, b))
        return dict(gluehen=.8, blitz=max(.72 * (1 - weich(t, b, b + .22)), .96 * y))
    z.nachher = nach_; return pose
