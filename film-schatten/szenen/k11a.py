"""Kapitel 11a: Alles andere. Nilo löst sich auf, Brutus leckt ihn zurück, Konrad läuft gegen Sessel."""
from types import SimpleNamespace as Teil
from szenen.werkzeug import *
from szenen.k04 import becher
from szenen.k07 import oben_am_projektor
NACHTDUNST = (.014, .030, .090)


# ------------------------------------------------------------ Helfer
def blaues_kino(st=1.0, wackelsitze=()):
    """Kino ohne jede Lampe, nur tiefes Blau. wackelsitze = (Reihe, Platz), die als einzelne Sessel zurückkommen."""
    k = D.kino(0, 0, 0); k['projektor'].setze(0); k['leinwand'](0)
    for m in bpy.data.materials:
        if not m.node_tree: continue
        for n in m.node_tree.nodes:
            if n.type == 'EMISSION' and not n.inputs[0].is_linked and abs(n.inputs[0].default_value[0] - .05) < .002 and abs(n.inputs[0].default_value[1] - .022) < .002: n.inputs[0].default_value = (*NACHTDUNST, 1)
    DUNST.update(farbe=NACHTDUNST)
    for o in bpy.context.scene.objects:
        if o.name.startswith('KL') and not o.name.startswith('KLr'): o.hide_render = True
    lw = mat('LeinwandNacht', (.20, .24, .34), rau=.9); k['lw'].data.materials.clear(); k['lw'].data.materials.append(lw)
    licht('AREA', (-14, -4, 26), 5200 * st, (.34, .52, 1), 16, ziel=(0, -6, 0)); licht('AREA', (16, 22, 24), 3600 * st, (.30, .46, 1), 12, ziel=(0, -6, 2)); licht('AREA', (0, -31, 20), 1500 * st, (.40, .58, 1), 12, ziel=(0, -4, 2)); k['einzeln'] = {}
    if wackelsitze:
        for o in [o for o in bpy.context.scene.objects if o.name.startswith('Sessel') and o.type == 'MESH']: o.hide_render = True; alt = o
        me = sessel_netz(); vielfach('SesselRest', [me], [(*p, 0) for s, p in k['sitze'].items() if s not in wackelsitze])
        for s in wackelsitze: e = leer('WSitz', ort=k['sitze'][s]); objekt('WSitzK', me, eltern=e); k['einzeln'][s] = e
    return k


def nachtlicht3(ziel, st=1.0, dreh=0., abstand=7.):
    """Figur im Dunkeln: kühles Führungslicht, kräftige blaue Kante von beiden Seiten."""
    z = Vector(ziel); R = Matrix.Rotation(dreh, 3, 'Z'); q = (abstand / 7) ** 2
    for v, s, f, g in ((Vector((-.65, -.80, .50)), 210, (.66, .78, 1), 2.4), (Vector((.85, .62, .60)), 620, (.30, .52, 1), 2.2), (Vector((-.90, .55, .45)), 380, (.34, .48, 1), 2.2)): licht('AREA', z + R @ v * abstand, s * st * q, f, g, ziel=z)


def gesicht_weg(f):
    """Gibt (augen, mund) zurück: Regler 1 = sichtbar, 0 = glatte Haut."""
    nt = f.hautmat.node_tree; out = []
    for n in [n for n in nt.nodes if n.type == 'MIX' and n.inputs[0].is_linked]:
        q = n.inputs[0].links[0].from_socket; v = nt.nodes.new('ShaderNodeValue'); v.outputs[0].default_value = 1; m = nt.nodes.new('ShaderNodeMath'); m.operation = 'MULTIPLY'; nt.links.new(q, m.inputs[0]); nt.links.new(v.outputs[0], m.inputs[1]); nt.links.new(m.outputs[0], n.inputs[0]); out.append(lambda x, v=v: setattr(v.outputs[0], 'default_value', float(x)))
    return out[0], out[1]


def rauchfaden(name, n=9, farbe=(.42, .52, .70), st=.55):
    m = leuchtmat(name, farbe, st, .34); o = [kugel(name, .1, n=12, mats=[m]) for _ in range(n)]
    for q in o: q.visible_shadow = False

    def pose(t, t0, ort, hoehe=1.6, gr=1.0):
        for i, q in enumerate(o):
            u = (t - t0) * .9 - i * 1.0 / n; x = max(0, u); q.location = Vector(ort) + Vector((.13 * S(x * 6 + i * .3) * x, .05 * S(x * 4), hoehe * x)); q.scale = (max(.001, gr * (.25 + 1.3 * x) * min(1, x * 8) * max(0, 1 - x / 1.25)),) * 3
    return pose


# ------------------------------------------------------------ 127
@szene(127)
def s127(z):
    a, b, c = z.s[1], z.s[2], z.s[3]; k = blaues_kino(.35); s, so = oben_am_projektor(k, 2.05); D.himmel('nacht'); Y, H = 30.0, 9.95
    for o in bpy.context.scene.objects:
        if o.name.startswith(('Sessel', 'StegG', 'StegS', 'KD', 'LR', 'LK', 'LSt', 'LG')) and not o.name.startswith(('LRand', 'LRah')): o.hide_render = True
    walze('Himmelsloch', 5.9, .1, n=80, achse='Y', ort=(0, 35.9, 17), mats=[E.nachthaut('HimmelLoch', dichte=46, hell=20, grund=(.006, .012, .050), nebel=(.045, .080, .30), rand=0)])
    rnd = random.Random(4); G = glas('Scherbe', (.55, .72, 1), .35, .05)
    for i in range(18): w = i / 18 * 2 * pi + rnd.uniform(-.1, .1); r = 6.0; l_ = rnd.uniform(.5, 1.5); flaeche('ScherbeL', [(C(w - .09) * r, S(w - .09) * r), (C(w + .10) * r, S(w + .10) * r), (C(w + .03) * (r - l_), S(w + .03) * (r - l_))], .05, ort=(0, 35.4, 17), mats=[G])
    n = nilo(laterne=False); NP = Vector((-2.05, Y, H)); SP = Vector((2.05, Y, H)); grund(n, ort=NP, drehung=0, **P['boden']); grund(s, ort=SP, drehung=0, **P['boden'])
    setz = wandel(n, 'nacht'); arm = wandel(Teil(wurzel=n.unterarm['R'], hautmat=n.hautmat), 'nacht', 1.6); E.nachthaut('NachtWolke', hell=20, nebel=(.11, .19, .62), rand=.12); wo = Nachtwolke(70, 5)
    la = GrosseLaterne((NP.x - 2.35, Y - 1.9, H), .62, oel=0, licht_st=0); la.glut(0, 0); la.oel.hide_render = True; la.offen(.35); ra = rauchfaden('RauchL', 9)
    nachtlicht3((0, Y, H + 2.6), 1.15, 0, 9); licht('AREA', (0, 24, 20), 260, (.70, .80, 1), 4, ziel=(0, Y, H + 2.6)); licht('AREA', (NP.x - 4.5, Y - 3.5, H + 2.6), 75, (.50, .68, 1), 1.2, ziel=(NP.x - 2.1, Y - 1.9, H + .7)); licht('AREA', (NP.x - .8, Y + 1.2, H + 3.0), 60, (.55, .72, 1), 1, ziel=(NP.x - 2.1, Y - 1.9, H + .7))
    st = K.staub((0, 27, 15), (18, 8, 9), 110, r=.035, farbe=(.72, .86, 1), st=6, saat=3)

    def pose(t):
        st.location = (.2 * S(t * .5), 0, .12 * t); st.hide_render = a <= t < b; lebe(n, t); lebe(s, t); h = Vector((0, Y - 1.15, H + 1.30)); x = weich(t, c + .15, max(c + 1.0, z.d - .65))
        greif(n, 'L', h + Vector((-.24, 0, .05))); greif(s, 'R', h + Vector((.26, .02, -.05)))
        if t < a: schau(n, (1.5, 18, H + 9), .75); schau(s, (-1.5, 18, H + 9), .75); n.mimik(bl(n, t), 'laecheln'); s.mimik('froh', 'laecheln'); arm(0); setz(0)
        else:
            hx = weich(t, b - .05, b + .45) if t < c else 1 - .5 * weich(t, c, c + 1); ha = NP + Vector((-1.75, -1.15, 2.45)); greif(n, 'R', ha, x=hx); n.hand_offen('R', t >= b); arm(.05 + .72 * weich(t, b + .2, c - .1) if t < c else misch(.77, 1, weich(t, c, c + .8))); setz(x if t >= c else 0)
            if t < b: tk = max(0, S((t - a - .45) * 11)) * (a + .45 < t < a + 1.6); greif(n, 'R', (NP.x - 1.60 - .20 * tk, Y - 1.75, H + 1.28 - .03 * tk), x=weich(t, a - .1, a + .35))      # klopft zweimal ans Glas
            schau(n, ha + Vector((0, 0, .1)) if t >= b else NP + Vector((-2.2, -1.9, .6)), .9 if t < c else .9 - .7 * x); n.mimik('offen' if t < b + .7 else 'schock', 'strich' if t < b + .7 else 'o'); schau(s, kopfort(n), .9); s.mimik('schock' if t > b + .8 else 'offen', 'o' if t > b + .8 else 'strich')
        q = handort(n, 'R') + Vector((0, 0, .25))
        if t < c: wo.pose(t, q, .0 if t < b + .3 else .9 * weich(t, b + .3, c), 1.5, .13, (-.35, -.1, .9), .5, .5)
        else: wo.pose(t, NP + Vector((0, .2, 2.3)), x, 4.2, .40, (-.25, .1, .85), .75, .30)
        ra(t % 1.9 + .0, 0, (NP.x - 2.35, Y - 1.9, H + .62), 1.5, .45)
    z.cam(0, (0, 16.0, 12.0), (0, Y, 13.9), (0, 18.3, 12.2), (0, Y, 13.9), linse=27)
    z.cam(a, (NP.x - 2.95, Y - 5.9, H + 1.5), (NP.x - 2.1, Y - 1.9, H + .78), (NP.x - 2.75, Y - 5.2, H + 1.3), (NP.x - 2.15, Y - 1.9, H + .74), linse=40, blende=.7)
    z.cam(b, (NP.x - 2.1, Y - 5.6, H + 3.5), (NP.x - .75, Y - .6, H + 2.85), (NP.x - 1.8, Y - 5.0, H + 3.45), (NP.x - .75, Y - .6, H + 2.9), linse=40, blende=1.1)
    z.cam(c, (-.9, Y - 8.2, H + 3.5), (-1.0, Y, H + 2.9), (-1.0, Y - 9.6, H + 4.0), (-.9, Y, H + 3.6), linse=32, blende=2.5)
    return pose


# ------------------------------------------------------------ 128
@szene(128)
def s128(z):
    a, b = z.s[1], z.s[2]; bk = O.besenkammer(); gv = bk['gustav'].location.copy(); bk['gustav'].rotation_euler = (0, 0, -.05); auge = [wandel(Teil(wurzel=o, hautmat=mat('Tusche')), 'klar') for o in list(bk['augen']) + [bk['mund']]]; f0 = licht('AREA', (gv.x - 2.2, gv.y - 3.6, 3.2), 300, (1, .80, .56), 1.6, ziel=(gv.x, gv.y, .9)); licht('AREA', (gv.x + 2.6, gv.y + .6, 3.6), 130, (.36, .56, 1), 1.4, ziel=(gv.x, gv.y, 1)); st0, l0 = bk['nachtlicht']; e0 = l0.data.energy
    with Ort((400, 0, 0)): O.speisesaal(True)
    PP = Vector((398.6, 22, 0)); p = pia(); grund(p, ort=PP, drehung=.12); m = Maus(.62); m.wurzel.parent = p.rumpf; m.wurzel.location = (1.40, -.10, 2.0); au, mu = gesicht_weg(p); fp = licht('AREA', (PP.x - 4, PP.y - 5.5, 7.4), 330, (1, .80, .56), 2.4, ziel=(PP.x, PP.y, 4)); licht('AREA', (PP.x + 4.5, PP.y + 4, 8), 600, (.34, .56, 1), 2.2, ziel=(PP.x, PP.y, 4)); licht('AREA', (PP.x - .5, PP.y - 7, 4.4), 36, (.60, .76, 1), 2.5, ziel=(PP.x, PP.y, 4.4)); eng = [(q, q.data.energy) for q in (f0, fp)]
    with Ort((800, 0, 0)):
        W = K.stein(); kasten('BadW', (16, .5, 12), 0, ort=(0, 2.6, 6), mats=[W]); kasten('BadH', (16, .5, 12), 0, ort=(0, -9, 6), mats=[W]); kasten('BadB', (16, 14, .3), 0, ort=(0, -3, -.15), mats=[K.fliesen('FliesenSaal', (.016, .030, .044), (.060, .095, .125), 2.2)]); walze('Spiegel', 1.72, .04, n=72, achse='Y', ort=(0, 2.24, 4.75), mats=[mat('SpiegelG', (.90, .94, 1), rau=0, metall=1, dunst=False)]); ring('SpiegelR', 1.80, .17, n=72, ort=(0, 2.18, 4.75), mats=[messing()])
        for i in range(8): kugel('SpN', .07, ort=(1.80 * C(i * pi / 4), 1.99, 4.75 + 1.80 * S(i * pi / 4)), n=10, mats=[messing()])
        kasten('Becken', (2.6, 1.3, .5), .18, ort=(0, 1.65, 2.3), mats=[mat('Keramik', (.78, .80, .82), rau=.2, lack=.6)]); rohr('Hahn', [(0, 2.2, 2.5), (0, 2.1, 2.95), (0, 1.75, 2.95), (0, 1.7, 2.8)], .07, mats=[messing()]); walze('ZB', .20, .5, n=20, ort=(.95, 1.8, 2.8), mats=[mat('BecherW', (.85, .82, .74), rau=.3, lack=.6)]); licht('AREA', (-5.5, -.8, 8), 210, (1, .78, .52), 1.6, ziel=(0, -1, 4.3)); licht('AREA', (4.5, -5.5, 7.5), 420, (.34, .56, 1), 2.2, ziel=(0, -.9, 4.3)); licht('AREA', (1.2, 1.9, 7.4), 190, (.80, .88, 1), 1.0, ziel=(0, -.9, 4.4))
    n = nilo(laterne=False); NP = Vector((800, .05, 0)); grund(n, ort=NP, drehung=pi); na, nm = gesicht_weg(n); setz = wandel(n, 'nacht')
    # wandel kopiert das Gesicht, die Regler müssen in der Kopie sitzen
    na, nm = [(lambda x, v=v: setattr(v.outputs[0], 'default_value', float(x))) for v in [q.inputs[1].links[0].from_node for q in n.hautmat.node_tree.nodes if q.type == 'MATH' and q.operation == 'MULTIPLY' and q.outputs[0].is_linked and q.outputs[0].links[0].to_node.type == 'MIX' and q.inputs[1].is_linked and q.inputs[1].links[0].from_node.type == 'VALUE']]

    def pose(t):
        for i, s_ in enumerate(auge): s_(weich(t, a * (.28 + i * .155), a * (.43 + i * .155)))
        h = 1 - .45 * weich(t, a * .33, a * .85); st0(9 * h); l0.data.energy = e0 * h; eng[0][0].data.energy = eng[0][1] * (1 - .35 * weich(t, a * .33, a * .85))
        u = (t - a) * 1.7 / (b - a); x = weich(u, .45, .95); lebe(p, t, **P['locker']); lebe(p, t, armR=(-2.75, -.12 + .20 * S(u * 11) * (1 - x), .1), ellR=.35, armL=(-.05, -.16, -.45), ellL=.3); p.hand_offen('R', True); p.mimik('froh', 'laecheln'); mu(1 - weich(u, .40, .70)); au(1 - weich(u, .70, 1.05)); p.kopf.rotation_euler = (0, .10 * (1 - x), 0); m.pose(t, 1 - x, 0, kopf=(0, 0, .6 * x)); eng[1][0].data.energy = eng[1][1] * (1 - .35 * x)
        v = (t - b) * 1.82 / (z.d - b); lebe(n, t, **P['locker']); schau(n, (800, 8, 4.75), .6); n.mimik('offen' if v < .5 else 'schock', 'strich'); nm(1 - weich(v, .22, .45)); na(1 - weich(v, .62, .88)); q = max(0, min(1, (v - .84) / .72)); setz(0 if q <= 0 else 1 if q >= 1 else .28 + .44 * q)
    z.cam(0, (gv.x - .5, gv.y - 4.5, 2.1), (gv.x, gv.y, .98), (gv.x - .25, gv.y - 3.5, 1.75), (gv.x, gv.y, .95), linse=36, blende=.7)
    z.cam(a, (PP.x + 1.2, PP.y - 7.6, 4.7), (PP.x - .5, PP.y, 4.65), (PP.x + .7, PP.y - 5.4, 4.7), (PP.x - .3, PP.y, 4.7), linse=36, blende=.7)
    z.cam(b, (803.0, -4.2, 5.5), (800.55, 2.2, 4.72), (802.7, -3.7, 5.4), (800.6, 2.2, 4.74), linse=40)
    return pose


# ------------------------------------------------------------ 129
def ranzen(f):
    M = mat('Ranzen', (.50, .13, .03), rau=.55, korn=.2); kasten('Ra', (1.35, .62, 1.35), .14, eltern=f.rumpf, ort=(0, .98, 1.05), mats=[M]); kasten('RaK', (1.38, .66, .62), .12, eltern=f.rumpf, ort=(0, 1.0, 1.45), mats=[mat('RanzenK', (.34, .08, .02), rau=.5)]); [kasten('RaS', (.14, .05, .3), .02, eltern=f.rumpf, ort=(x, 1.35, 1.15), mats=[messing()]) for x in (-.35, .35)]
    for x in (-.62, .62): kasten('RaG', (.17, .10, 1.7), .04, eltern=f.rumpf, ort=(x, -.60, 1.1), mats=[M])


@szene(129)
def s129(z):
    a = z.s[1]; D.himmel('nacht'); DUNST.update(farbe=(.020, .038, .11), dichte=.0035, start=30); D.meer(-3.2, (.004, .018, .045), 3000, mitte=(0, -1490)); ST = K.stein('KaiStein', (.050, .078, .105), (.075, .108, .140), (.02, .03, .045), .4); kasten('Kai', (90, 40, 4), .1, ort=(0, 19, -2), mats=[ST]); kasten('KaiK', (90, 1.2, .5), .12, ort=(0, -.4, .1), mats=[mat('KaiKante', (.16, .20, .24), rau=.7, korn=.3)]); [walze('Poller', .45, 1.3, r2=.60, rund=.1, n=24, ort=(x, .7, .65), mats=[eisen()]) for x in (-13, -6.6, 6.4, 13)]
    e, zg = uhr((0, 8.2, 9.3), 1.75, 7, 0); walze('UhrG', 2.0, .8, rund=.1, n=56, achse='Y', ort=(0, 8.75, 9.3), mats=[eisen()]); walze('UhrM', .22, 7.6, r2=.16, n=20, ort=(0, 8.75, 3.8), mats=[eisen()]); walze('UhrF', .55, .6, r2=.35, rund=.05, n=24, ort=(0, 8.75, .3), mats=[eisen()]); kugel('UhrK', .25, ort=(0, 8.75, 11.5), mats=[messing()])
    HW = mat('HausNacht', (.16, .19, .25), rau=.85, korn=.3, korngroesse=1.5); DA = mat('DachNacht', (.07, .035, .04), rau=.7, korn=.5, korngroesse=2); FD = mat('FensterTot', (.012, .020, .045), rau=.1, lack=.7); FR = mat('FensterR', (.45, .48, .52), rau=.6); wf, _ = leuchtregler('FensterWarm', (1, .60, .26), 1.6); rnd = random.Random(2)
    for i in range(8):
        x = -33 + i * 9.4; h = rnd.uniform(9, 14); y = 24 + rnd.uniform(0, 2); kasten('Haus', (8.8, 8, h), .1, ort=(x, y, h / 2), mats=[HW]); walze('HausD', 6.4, 4.6, r2=.1, n=4, ort=(x, y, h + 2.3), dreh=(0, 0, pi / 4), mats=[DA])
        for q in range(2):
            for r in range(3):
                if 3.5 + r * 3.6 < h - 1: kasten('HausFR', (1.9, .2, 2.5), .05, ort=(x - 2 + q * 4, y - 4.05, 3.3 + r * 3.6), mats=[FR]); kasten('HausF', (1.5, .2, 2.1), .03, ort=(x - 2 + q * 4, y - 4.12, 3.3 + r * 3.6), mats=[wf if (i, q, r) in ((2, 1, 1), (5, 0, 0), (6, 1, 2)) else FD])
    [D.boot((x, y, -3.0), w) for x, y, w in ((-15, -13, .5), (11, -17, 2.4), (21, -11, 1.2))]
    F = []
    for i, (x, y, rg, hr, ha, gr) in enumerate(((-7.0, 3.3, 'laterne', ('dutt', (.16, .07, .03)), (1, .66, .48), 1), (-3.5, 3.6, 'fackel', ('wuschel', (.03, .02, .02)), (.42, .20, .11), 1.06), (-.3, 2.6, 'leuchtfeuer', ('zopf', (.50, .12, .04)), (1, .62, .44), .74), (3.0, 3.5, 'kerze', ('stachel', (.60, .62, .66)), (.95, .55, .38), 1.04), (5.9, 2.9, 'fackel', ('bob', (.70, .46, .18)), (1, .64, .46), .72), (8.9, 3.8, 'laterne', ('lang', (.05, .025, .015)), (.62, .34, .20), 1))):
        f = Figur('Kai%d' % i, rg, haar=hr, haut=ha, saat=160 + i, glanz_paspel=.12); f.wurzel.scale = (gr,) * 3; grund(f, ort=(x, y, 0), drehung=-.02 * x); F.append(f)
    ranzen(F[2]); ranzen(F[4]); tas = {i: becher() for i in (1, 3)}; kf = walze('KaffeeS', .055, 1, n=12, mats=[mat('KaffeeB', (.20, .07, .02), rau=.15, lack=.6)])
    licht('AREA', (-13, -9, 9), 1500, (.56, .72, 1), 6, ziel=(0, 3, 3)); licht('AREA', (11, 15, 13), 1700, (.34, .54, 1), 6, ziel=(0, 4, 3)); licht('AREA', (12, -6, 5), 260, (1, .66, .36), 3, ziel=(2, 3, 3.5)); licht('AREA', (0, 2, 7.5), 90, (.80, .88, 1), 1.5, ziel=(0, 8.2, 9.3)); licht('SUN', (0, 0, 100), .25, (.5, .66, 1), .1, ziel=(30, 60, 0))

    uh = [(o, o.location.z) for o in bpy.context.scene.objects if o.parent is None and o.name.startswith('Uhr')]

    def pose(t):
        for i, f in enumerate(F):
            lebe(f, t, wind=.12, **P['locker']); schau(f, (0, -60, 7) if not (i == 2 and t < a - .5) else (0, 8, 9), .8, neigen=(.10 if i == 5 else 0)); f.mimik(bl(f, t, 'offen' if i != 3 else 'genervt'), ('strich', 'o', 'o', 'strich', 'schief', 'welle')[i])
        ki = weich(t, a * .49, a * .83)
        for i, o in tas.items():
            p = F[i].wurzel.location; greif(F[i], 'R', (p.x - .9, p.y - 1.35, 3.55)); q = handort(F[i], 'R'); o.scale = (1.5,) * 3; o.location = q + Vector((-.05, -.55, -.25)); o.rotation_euler = (1.45 * ki if i == 1 else .05, 0, 0)
        q = tas[1].location; lg = max(.001, 3.0 * weich(t, a * .66, a * .86)); kf.scale = (1, 1, lg); kf.location = (q.x, q.y - .82, q.z + .25 - lg / 2); kf.hide_render = t < a * .68
        for o, h in uh: o.location.z = h - (60 if t >= a else 0)
    z.cam(0, (.7, 2.4, 8.9), (0, 8.2, 9.3), (-.4, -11.5, 5.0), (-.2, 4, 5.1), linse=28, kurve='weich')
    z.cam(a, (2.6, 16.5, 5.2), (.6, -20, 4.9), (1.8, 13.4, 5.4), (.6, -20, 6.0), linse=25)
    return pose


# ------------------------------------------------------------ 130
def riese(ort=(0, -27, 0), gr=5.7):
    f = Figur('Riese', 'kerze', laterne=False); nachtfigur(f, glanz=9); f.wurzel.scale = (gr,) * 3; grund(f, ort=ort, drehung=pi, **P['boden']); f.unsichtbar_fuer_schatten(); m = E.nachthaut('NachtWolke', hell=14, nebel=(.055, .085, .32), rand=.35); rnd = random.Random(8); W = []
    for i in range(46):
        s = -1 if i % 2 else 1; x = s * rnd.uniform(3, 25); y = rnd.uniform(-32, -25); h = rnd.uniform(0, 1) ** 1.6 * max(3, 19 - abs(x) * .55); o = kugel('RW', 1, n=26, mats=[m]); o.visible_shadow = False; W.append((o, Vector((x, y, h)), rnd.uniform(2.2, 5.0), rnd.uniform(0, 6)))

    def pose(t, zu_=.6, blick=0., tief=0.):
        lebe(f, t * .5, atem=2.5); f.rumpf.rotation_euler = (.14 + .04 * tief, 0, .04 * S(t * .7)); f.kopf.rotation_euler = (.12 + .10 * tief, .10, blick * .5)
        for o, x in zip(f.nachtaugen, (-.235, .235)): o.scale = (1, 1, max(.05, 1 - zu_)); o.location.x = x + .075 * blick
        for o, p, r, w in W: o.location = p + Vector((.5 * S(t * .6 + w), 0, .5 * S(t * .8 + w * 2))); o.scale = (r * (1 + .05 * S(t + w)),) * 3
    return f, pose


@szene(130)
def s130(z):
    a = z.s[1]; blaues_kino(1.0); f, rp = riese(); TY = -14.5; HL = leuchtmat('TuerSpalt', (1, .62, .30), 1.9); kasten('TuerS', (.1, 4.6, 8.4), 0, ort=(-27.4, TY, 4.2), mats=[HL]); [kasten('TuerR', g, .05, ort=o, mats=[messing()]) for g, o in (((.5, .4, 8.8), (-27.3, TY - 2.5, 4.4)), ((.5, .4, 8.8), (-27.3, TY + 2.5, 4.4)), ((.5, 5.4, .4), (-27.3, TY, 8.7)))]
    l = licht('SPOT', (-27, TY, 7.5), 9000, (1, .68, .38), .3, ziel=(-12, TY - 3.5, 0), kegel=.62); l.data.spot_blend = .4; K.strahl('tuer', (-27, TY, 4.5), (-13, TY - 3.5, .5), 2.2, 3.4, (1, .68, .38), .22)
    k = konrad(); grund(k, ort=(-24.6, TY - .8, 0), drehung=pi / 2 + .25); w = Wolf(); w.wurzel.location = (-23.8, TY - 5.5, 0); w.wurzel.rotation_euler = (0, 0, pi / 2 + .2); w.wurzel.scale = (.8,) * 3; kop = Vector((0, -27, 14.6))

    def pose(t):
        g = (z.d - a) / 2.6; bz = weich(t, a + .75 * g, a + 1.0 * g) * (1 - weich(t, a + 1.15 * g, a + 1.45 * g)); rp(t, .58 + .40 * bz, misch(.15, .8, weich(t, .5, 1.3)) if t < a else misch(.8, -.9, weich(t, a + .95 * g, a + 1.5 * g)), weich(t, 0, z.d)); lebe(k, t, wind=.2); greif(k, 'R', (-23.6, TY - 1.6, 5.3)); greif(k, 'L', (-23.4, TY + .3, 5.3)); schau(k, (0, -27, 14), .9); k.mimik('schock', spr(k, t, .05, .8, 'o', 'schrei')); w.steh(t, .1, kopf=(-.3, 0, 0), wedeln=.3)
    z.cam(0, (3.5, 12.0, 19.0), (-7.6, -24, 11.2), (2.0, 9.5, 18.2), (-7.9, -24, 11.2), linse=23)
    z.cam(a, (5.0, -4.6, 15.6), (0, -27, 17.4), (3.6, -8.0, 16.2), (0, -27, 17.5), linse=36)
    return pose


# ------------------------------------------------------------ 131
XE, ST_ = .235, .80      # Auge unter dem Streifen, Steigung des Streifens


def leckspur(f, breite=.20):
    """Sternenhaut mit sauber gelecktem Streifen. Gibt setze(x) zurück: bis zu dieser Stelle (x im Gesicht) ist die Haut wieder da."""
    m = f.hautmat; nachtfigur(f, glanz=5); nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; aus = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); von = aus.inputs[0].links[0].from_socket

    def M(op, a, b=0., c=None):
        n = N('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]
    tc = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], s.inputs[0]); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 5; no.inputs['Detail'].default_value = 3; L(tc.outputs['Object'], no.inputs['Vector']); x, y, h = s.outputs; v = N('ShaderNodeValue'); v.outputs[0].default_value = -2
    d = M('DIVIDE', M('SUBTRACT', M('SUBTRACT', h, .03), M('MULTIPLY', M('SUBTRACT', x, XE), ST_)), math.hypot(1, ST_)); d = M('ADD', M('ABSOLUTE', d), M('MULTIPLY', M('SUBTRACT', no.outputs[0], .5), .11))
    band = M('MULTIPLY', M('LESS_THAN', d, breite), M('LESS_THAN', y, .1)); an = M('MULTIPLY', band, M('LESS_THAN', x, v.outputs[0])); saum = M('MULTIPLY', M('MULTIPLY', M('LESS_THAN', M('ABSOLUTE', M('SUBTRACT', d, breite)), .014), M('LESS_THAN', x, v.outputs[0])), M('LESS_THAN', y, .1))
    mx = N('ShaderNodeMixShader'); L(an, mx.inputs[0]); L(E.nacht_shader(nt), mx.inputs[1]); L(von, mx.inputs[2]); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (.5, .74, 1, 1); L(M('MULTIPLY', saum, .6), em.inputs[1]); ad = N('ShaderNodeAddShader'); L(mx.outputs[0], ad.inputs[0]); L(em.outputs[0], ad.inputs[1]); L(ad.outputs[0], aus.inputs[0])
    for n in nt.nodes:
        if n.type == 'BSDF_PRINCIPLED': n.inputs['Roughness'].default_value = .22; n.inputs['Coat Weight'].default_value = .5
    o = next(o for o in f.kopf.children if o.name.startswith('Schaedel')); o.data.materials.clear(); o.data.materials.append(m); return lambda q: setattr(v.outputs[0], 'default_value', float(q))


class Riesenzunge:
    """Große nasse Zunge, jede Haltung wird neu aus einer Mittellinie gebaut."""

    def __init__(s, ringe=40, n=28):
        import bmesh
        s.r, s.n = ringe, n; bm = bmesh.new(); R = [[bm.verts.new((j, i, 0)) for i in range(n)] for j in range(ringe)]
        for A, B_ in zip(R, R[1:]):
            for i in range(n): bm.faces.new((A[i], A[(i + 1) % n], B_[(i + 1) % n], B_[i]))
        bm.faces.new(R[0][::-1]); bm.faces.new(R[-1]); me = bpy.data.meshes.new('ZungeR'); bm.to_mesh(me); bm.free(); [setattr(p, 'use_smooth', True) for p in me.polygons]; s.o = objekt('ZungeR', me, mats=[mat('ZungeGross', (.86, .15, .25), rau=.22, lack=.9, korn=.25, korngroesse=14, haut=.1)]); u = s.o.modifiers.new('s', 'SUBSURF'); u.levels = 1; u.render_levels = 1

    def pose(s, linie, aussen, breite=.47, dick=.05):
        """linie(v) = Punkt, aussen(v) = Richtung weg vom Gesicht, v von 0 (Maul) bis 1 (Spitze)."""
        co = []
        for j in range(s.r):
            v = j / (s.r - 1); p = linie(v); t = (linie(min(1, v + .02)) - linie(max(0, v - .02))).normalized(); a = aussen(v); q = t.cross(a).normalized(); a = q.cross(t).normalized(); g = math.sqrt(max(.0009, 1 - max(0, (v - .80) / .20) ** 2)); b = breite * g * (.92 + .10 * weich(v, .2, .8)); d = dick * (.45 + .55 * g)
            for i in range(s.n):
                w = 2 * pi * i / s.n; c_, s_ = C(w), S(w); rille = 1.1 * math.exp(-(c_ * 8) ** 2) * weich(1 - v, .10, .30) * (1 if s_ > 0 else 0); co.extend(p + q * (c_ * b) + a * (d * (math.copysign(abs(s_) ** .7, s_) - rille)))
        s.o.data.vertices.foreach_set('co', co); s.o.data.update()


@szene(131)
def s131(z):
    v0 = max(0, min(z.bei('quer') - .93, z.d - 3.10)); b = 1.95 + v0; blaues_kino(.55); O_ = Vector((0, -24, 0)); n = nilo(laterne=False); haut = leckspur(n); grund(n, ort=O_, drehung=0); w = Wolf(); w.zungeo.hide_render = True; zu_ = Riesenzunge(); Z0 = O_ + Vector((0, 0, 4.66)); licht('AREA', Z0 + Vector((-3.6, -5.2, 3.2)), 300, (.90, .92, 1), 2.4, ziel=Z0); licht('AREA', Z0 + Vector((4.5, 2.8, 2.6)), 420, (.34, .56, 1), 2, ziel=Z0); licht('AREA', Z0 + Vector((-5, 3.4, 3.4)), 420, (.34, .54, 1), 2, ziel=Z0 + Vector((-2, 0, 0)))
    tr = E.Teilchen(Z0 + Vector((.95, -.5, .75)), 22, 1.42 + v0, 3.0, 'splitter', richtung=(.8, -.3, .6), saat=4, mats=[mat('SabberK', (.30, .55, .95), rau=.05, lack=1, leucht=.06)], groesse=.028, streu=.6); tf = [kugel('SabT', .05, eltern=n.kopf, skal=(.9, .7, 1.5), n=12, mats=[mat('SabberK', (.30, .55, .95), rau=.05, lack=1, leucht=.06)]) for _ in range(2)]

    def auf(x, ab=.10):
        """Punkt auf dem Streifen, ab = Abstand von der Haut."""
        y = -math.sqrt(max(.02, .63 ** 2 - min(.62, abs(x)) ** 2)); return Z0 + Vector((x, min(-.30, y) - ab, .03 + ST_ * (x - XE)))

    def pose(echt):
        t = echt - v0; vor = weich(t, .62, 1.38); zur = weich(t, 1.45, 1.72); lebe(n, t, haar=.8 * weich(t, .75, 1.0) * (1 - weich(t, 1.75, 2.4)), **P['locker']); k = weich(t, .75, 1.05) * (1 - weich(t, 1.5, 1.9)); n.kopf.rotation_euler = (-.05 * k, .16 * k, .10 * k); xs = misch(-1.15, 1.10, weich(t, .78, 1.38)); haut(xs - .05 if t < 1.40 else 2)
        n.mimik('zu' if t < 1.95 or 2.45 < t < 2.56 else 'genervt', 'strich')
        for i, o in enumerate(n.nachtaugen): o.hide_render = i == 1 and xs > XE - .1; o.scale = (1, 1, 1 if not (t > 1.0 and t < 1.6) else .12)
        w.wurzel.location = (-6.5 - 4.4 * (1 - weich(t, .15, .75)) - 5.0 * weich(t, 1.55, 1.95), -24.7, -.55); w.wurzel.rotation_euler = (0, 0, pi / 2 + .12); w.steh(t, .50, kopf=(.20 - .28 * weich(t, .75, 1.35), 0, 0)); bpy.context.view_layer.update(); M = basis_matrix(w.zunge) @ Vector((0, -.2, .05)); sp = vor * (1 - zur)
        def linie(v):
            A = auf(-.80, .42)
            if v < .5: u = v / .5; p = M.lerp(A, u) + Vector((0, -.25, -.30)) * S(pi * u) * .6
            else: p = auf(misch(-.80, max(-.70, xs), (v - .5) / .5), .12 + .30 * (1 - weich(v, .5, .72)))
            kurz = M + (A - M) * (.35 * v) + Vector((0, 0, -.5 * v * v)); return kurz.lerp(p, weich(sp, .05, .75)) + Vector((0, -.75 * S(pi * sp) * v, 0))
        zu_.pose(linie, lambda v: Vector((0, -1, .45 * (1 - weich(v, .25, .75))))); tr.pose(echt)
        for i, o in enumerate(tf): u = max(0, t - 1.8 - i * .35); q = min(1, u * .55); x = (.40, -.05)[i]; o.location = (x, -math.sqrt(.66 ** 2 - x * x), .66 + (.02, -.32)[i] - .38 * q); o.scale = (min(1, u * 5) + .001,) * 3
    z.cam(0, (-.35, -29.0, 4.75), (-.52, -24, 4.66), (-.30, -28.8, 4.75), (-.48, -24, 4.66), linse=42, w=.6)
    z.cam(b, (.75, -26.9, 4.85), (.05, -24, 4.72), (.55, -26.55, 4.82), (.06, -24, 4.72), linse=42, blende=.7, w=.6)
    return pose


# ------------------------------------------------------------ 132
@szene(132)
def s132(z):
    k = blaues_kino(.55, ((1, 6), (1, 7), (1, 8), (1, 9))); w = Wolf(); WP = Vector((1.0, -24.4, 0)); R0 = -.42; w.wurzel.location = WP; licht('AREA', (11, -18, 13), 2200, (.30, .54, 1), 4, ziel=(2, -25, 4)); licht('AREA', (-13, -20, 11), 1100, (.34, .56, 1), 3.5, ziel=(-1, -26, 5)); licht('AREA', (-9, -33, 7), 190, (.60, .76, 1), 4, ziel=(-1, -26, 4.5)); rnd = random.Random(7); PM_ = mat('Popcorn', (.92, .80, .52), rau=.8, leucht=.10); pc = []
    for i in range(46):
        o = kugel('Pop', .13, n=8, skal=(1, .8, 1.1), mats=[PM_]); pc.append((o, rnd.randrange(4), rnd.uniform(-5, 5), rnd.uniform(-5.5, 1.5), rnd.uniform(5, 11), rnd.uniform(-1, 1)))

    def pose(t):
        v = 9.5; s = S(t * v); w.steh(t, .32 + .08 * S(t * 19), kopf=(.05, .16 * S(t * v + 2.2), -.16 * S(t * v + 2.6) - .42), wedeln=0, hals=(0, 0, -.25)); w.wurzel.rotation_euler = (0, 0, R0 + .11 * S(t * v + .5)); w.wurzel.location = WP + Vector((.25 * S(t * v + .5), .15 * S(t * v), 0)); w.leib.rotation_euler = (.03 * S(t * v * 2), .13 * S(t * v + .7), 0); w.leib.location.z += .22 * abs(s); w.zunge_raus(.9, -.35)
        for i, q in enumerate(w.schwanz): q.rotation_euler = ((.30, .10, .05, .0)[i], 0, .46 * S(t * v - i * .55))
        for i in range(4): w._bein(i, (.08 if i < 2 else -.12) + .07 * S(t * v + i * 1.6), -.10 if i < 2 else .22, 0)
        for j, o in enumerate(w.ohren): o.rotation_euler = (0, .25 * S(t * v * 1.5 + j), 0)
        for j, e in enumerate(k['einzeln'].values()): e.rotation_euler = (.07 * S(t * v * 2 + j), .10 * S(t * v + j), 0)
        for o, n_, x, y, h, d in pc: u = (t * v / (2 * pi) + n_ / 4) % 1.5 / (v / (2 * pi)); o.location = ((-2.7 if n_ % 2 else 2.7) + x * u + d, -16.4 + y * u, max(.12, 3.6 + h * u - 15 * u * u)); o.rotation_euler = (u * 9, u * 7, 0)
    z.cam(0, (-12.6, -32.2, 5.4), (.2, -23.0, 4.3), (-11.4, -31.6, 5.0), (.2, -23.2, 4.4), linse=27, w=.8)
    return pose


# ------------------------------------------------------------ 133
@szene(133)
def s133(z):
    reihen = [(r, 8 if r % 2 == 0 else 7) for r in range(8, 0, -1)]; k = blaues_kino(.9, [(r, p) for r, p in reihen]); ko = konrad(); T0 = .42; TK = (z.d - T0) / 7.75; pu = []; A, B_ = T0 + TK * 3 + .22, T0 + TK * 5 + .25
    for r, p in reihen: x, y, h = k['sitze'][r, p]; s = 1 if x > 0 else -1; pu.append((Vector((s * 1.0, y + 2.15, h)), s, k['einzeln'][r, p]))
    licht('AREA', (0, 30, 24), 2600, (.34, .56, 1), 6, ziel=(0, 4, 5)); fo = licht('AREA', (0, 0, 0), 300, (.72, .82, 1), 2.6); kn = licht('AREA', (0, 0, 0), 420, (.32, .55, 1), 2.0); fo.rotation_mode = kn.rotation_mode = 'XYZ'

    def ort(t):
        q = (t - T0) / TK; i = max(0, min(7, math.floor(q)))
        if q < 0: p = pu[0][0]; u = min(1, -q * 1.0); return p + Vector((-.9 * weich(u, 0, 1), 4.2 * u, 0)), pu[0][1] * .25, 9, 0
        u = q - i; p, s, _ = pu[i]; n_ = pu[i + 1][0] if i < 7 else p + Vector((-2 * p.x, -5.6, -1.15 if i < 6 else 0)); x = misch(p.x, 0, weich(u, .04, .24)) + misch(0, n_.x, weich(u, .68, 1)); y = p.y + .55 * S(pi * min(1, u / .24)) * (1 if u < .24 else 0) + misch(0, n_.y - p.y, max(0, (u - .18) / .82) ** .9); stufe = weich(y, p.y - 2.15 - 2.5, p.y - 2.15 - 3.3) if False else 1 - weich(y, p.y - 5.35, p.y - 4.75); return Vector((x, y, misch(p.z, n_.z, stufe))), misch(s, -s, weich(u, .25, .9)) * .25, u * TK, i

    def pose(t):
        o, d, u, i = ort(t); grund(ko, ort=o, drehung=-d * .2 + d); j = math.exp(-u * 9) if u < 2 else 0; g = ko.gehen(t, 1 / TK, .5); g.update(rumpf=(.06 + .38 * j, 0, .05 * S(t * 9)), armR=(-1.98 - .25 * j, -.05, .05), armL=(-1.94 - .25 * j, .05, -.05), ellR=.05, ellL=.08); lebe(ko, t, wind=.12, haar=-.0 + .25 * j, **g); ko.kopf.rotation_euler = (.34 * j - .02, .12 * d * 4 * j, -.5 * d); ko.hand_offen('R', True); ko.hand_offen('L', True); ko.mimik('kneif' if u < .17 else 'genervt', 'welle' if u < .22 else 'strich')
        for q, (p, s, e) in enumerate(pu): v = t - T0 - TK * q; e.rotation_euler = (.34 * math.exp(-v * 5) * S(v * 24 + .6) if v > 0 else 0, 0, .10 * math.exp(-v * 5) * S(v * 20) if v > 0 else 0)
        f = o + Vector((0, 0, 4.2)); fo.location = o + Vector((-3.4, -7.0, 8.4)); kn.location = o + Vector((4.6, 4.6, 8.0))
        for l in (fo, kn): l.rotation_euler = (f - l.location).to_track_quat('-Z', 'Y').to_euler()
    z.cam(0, 0, 0, linse=29, bahn=lambda x, t: (misch((-1.0, 3.5, 10.6), (-.6, -2.0, 9.2), x), (0, ort(t)[0].y * .6 + 5, ort(t)[0].z + 2.9 - .2 * x), 0.))
    def mit(t): q = max(0, min(7.6, (t - T0) / TK)); return Vector((0, 25.3 - 5.6 * q, max(0, 8.05 - 1.15 * q)))
    z.cam(A, 0, 0, linse=30, bahn=lambda x, t: (mit(t) + Vector((-6.6 + .8 * x, -8.6, 7.4)), mit(t) + Vector((.1, -.5, 3.0)), 0.))
    z.cam(B_, 0, 0, linse=36, blende=.9, bahn=lambda x, t: (mit(t) + Vector((.3, -8.2 + .9 * x, 4.9)), mit(t) + Vector((0, 0, 4.15)), 0.))
    return pose


# ------------------------------------------------------------ 134 / 135
def zeigefinger(f, seite='R', haut=(1.0, .60, .40)):
    s = 1 if seite == 'R' else -1; return kasten('ZeigeF', (.18, .19, .62), .08, eltern=f.unterarm[seite], ort=(s * .22, -.16, -1.50), mats=[mat('Hand_%.2f_%.2f' % haut[:2], haut, rau=.45, haut=.12)])


@szene(134)
def s134(z):
    a = z.bei('seine') - .1; e0 = z.bei('hat er') - .05; blaues_kino(.75); k = konrad(); KP = Vector((0, -22.5, 0)); grund(k, ort=KP, drehung=0); nachtlicht3((0, -22.5, 4.2), 1.25, 0, 7); zf = zeigefinger(k); sch, la = schachtel(gr=.95, offen=0, anzahl=3); la.rotation_euler = (0, 0, pi); [setattr(o, 'location', o.location + Vector((-.03, 0, -.045))) for o in la.children if o.name.startswith('SHK')]; licht('AREA', (2.0, -28.5, 5.2), 70, (1, .88, .70), 1.4, ziel=(0, -23.5, 3.4)); w = Wolf(); w.wurzel.location = (7.5, -15.5, 0) if False else (6.6, -20.2, 0); w.wurzel.rotation_euler = (0, 0, -pi / 2 + .5); w.wurzel.scale = (.92,) * 3

    def pose(t):
        lebe(k, t, wind=.1, **P['locker']); w.sitz(1, t, .05, kopf=(.05, .14, .35), wedeln=.5); w.wurzel.location.z = 0
        if t < a: u = S(t * 13) * (.27 if t < e0 else .03); k.rumpf.rotation_euler = (.16, 0, .05); greif(k, 'R', KP + Vector((-1.20, -1.55, 3.85 + u))); k.hand_offen('R', False); zf.hide_render = False; k.mimik(bl(k, t, 'wuetend'), spr(k, t, .05, e0, 'strich', 'o')); schau(k, KP + Vector((.1, -9, 3.4)), .7); sch.location = (0, 0, -90)
        else:
            u = t - a; h = Vector(misch(Vector((.95, -.9, 2.3)), Vector((.42, -1.72, 3.10)), raus(u, 0, .40))); p = KP + h; greif(k, 'L', p + Vector((.20, .30, -.18))); k.hand_offen('L', False); zf.hide_render = True; q = weich(u, .50, .85); sch.location = p + Vector((-.05, -.28, .36)); sch.rotation_euler = (pi / 2 - .45, .10, 0); la.location = (-.62 * q, 0, 0); greif(k, 'R', misch(KP + Vector((-1.4, -1.2, 2.6)), p + Vector((-1.05 - .45 * q, -.12, .34)), weich(u, .15, .5))); schau(k, sch.location, .9); k.mimik('genervt', 'strich')
    z.cam(0, (.35, -28.9, 3.75), (-.05, -22.5, 4.2), (.25, -28.0, 3.8), (-.05, -22.5, 4.25), linse=36, blende=.9)
    z.cam(a, (.55, -28.0, 4.25), (.05, -23.6, 3.92), (.40, -27.3, 4.25), (.03, -23.6, 3.90), linse=38, blende=1.0, fokus=(.3, -24.3, 3.5))
    return pose


@szene(135)
def s135(z):
    a = z.s[1] - .05; blaues_kino(.6); k = konrad(); KP = Vector((0, -22.5, 0)); grund(k, ort=KP, drehung=0); nachtlicht3((0, -22.5, 4.2), .95, 0, 7); licht('AREA', (1.6, -28, 5.4), 80, (.86, .90, 1), 1.4, ziel=(0, -24.1, 3.5)); sch, la = schachtel(gr=1.05, anzahl=0); H_ = mat('HolzHell', (.80, .58, .32), rau=.7); R_ = mat('Zuendkopf', (.55, .04, .02), rau=.6); L_ = 1.15
    u_ = leer('MaU'); kasten('MaUh', (.08, .08, L_ * .48), .008, eltern=u_, ort=(0, 0, L_ * .24), mats=[H_]); [walze('MaSp', .022, .16, r2=0, n=5, eltern=u_, ort=(x, 0, L_ * .48 + .05), mats=[H_]) for x in (-.02, .025)]; o_ = leer('MaO'); kasten('MaOh', (.08, .08, L_ * .52), .008, eltern=o_, mats=[H_]); kugel('MaK', .085, eltern=o_, ort=(0, 0, L_ * .26), skal=(1, 1, 1.4), n=14, mats=[R_])
    ho, st = streichholz(gr=1.0, licht_st=34); ra = rauchfaden('RauchH', 26, (.55, .63, .78), 1.1); KN = max(.45, min(z.bei('abgebrochen') + .12, a - .75)); AUS = max(a + .80, min(z.bei('ausgegangen') + .05, z.d - .60)); fk = E.Teilchen(KP + Vector((.25, -1.75, 3.72)), 14, KN - .20, 2.6, 'funken', richtung=(.8, -.1, .5), saat=3, groesse=.05, streu=.5, dauer=.5, st=10)
    B0 = KP + Vector((.35, -1.70, 3.30))

    def pose(t):
        lebe(k, t, **P['locker'])
        if t < a:
            x = misch(-.45, .30, weich(t, KN - .40, KN - .12)) if t < KN else .30; kopf = B0 + Vector((x, 0, .345)); r = Vector((.80, .0, -.60)).normalized(); hand = kopf - r * L_; greif(k, 'L', B0 + Vector((.42, .42, -.22))); greif(k, 'R', hand + Vector((-.22, .10, .05)) + Vector((.05, 0, -.10)) * weich(t, KN, KN + .1)); sch.location = B0; sch.rotation_euler = (pi / 2, pi, 0); rot = r.to_track_quat('Z', 'Y').to_euler(); u_.location = hand; u_.rotation_euler = rot; v = t - KN
            if v < 0: o_.location = hand + r * L_ * .74; o_.rotation_euler = rot
            else: o_.location = hand + r * L_ * .74 + Vector((1.1 * v, -2.0 * v, 3.1 * v - 6.5 * v * v)); o_.rotation_euler = (rot.x + v * 9, rot.y + v * 13, rot.z)
            schau(k, kopf if v < .25 else (0, -30, 4.6), .9 if v < .25 else .6); k.mimik('offen' if v < .12 else 'genervt', 'strich'); ho.location = (0, 0, -90); st(0); fk.pose(t); ra(0, 99, (0, 0, -90))
        else:
            u = t - a; zi = .05 * S(u * 31) * weich(u, .35, .6); p = KP + Vector((-.30 + zi, -1.72, 3.05 + .03 * S(u * 23))); greif(k, 'R', p); greif(k, 'L', KP + Vector((1.15, -1.1, 2.3))); sch.location = (0, 0, -90); u_.location = o_.location = (0, 0, -90); ho.location = p + Vector((.06, -.22, .20)); ho.rotation_euler = (.10, .10 + zi, 0); an = raus(u, .08, .24) * (1 - weich(t, AUS - .28, AUS) * .0) * (1 if t < AUS else 0); fl = 1 if t < AUS - .55 else .45 + .25 * S(t * 41); st(an * max(.25, fl), t); sp = ho.location + Vector((.10, -.10, 1.05)); schau(k, sp, .8 if t < AUS + .35 else .3); k.mimik('offen' if t < AUS else ('zu' if t < AUS + .12 else 'genervt'), 'o' if t < AUS - .5 else ('strich' if t > AUS else 'welle')); fk.pose(99); ra(t, AUS, sp, 1.9, 2.0)
    z.cam(0, (.55, -27.9, 3.55), (.0, -24.0, 3.80), (.45, -27.4, 3.55), (.0, -24.0, 3.82), linse=40, blende=.9, fokus=(0, -24.2, 3.6))
    z.cam(a, (.85, -27.7, 3.85), (-.05, -23.6, 4.22), (.70, -27.2, 3.9), (-.05, -23.6, 4.28), linse=40, blende=.9, fokus=(-.2, -24.3, 4))
    return pose
