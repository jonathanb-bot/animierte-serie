"""Kapitel 11b und 12b: Licht und Zöpfe (136-139, 143-149)."""
from szenen.werkzeug import *
from engine.figur import hand as figurhand
from engine.basis import _fertig


# ------------------------------------------------------------ Helfer
def dunkelkino():
    """Das Kino nach dem Ende der Lampe: fast schwarz, nur etwas Blau von oben."""
    D.himmel('schwarz'); k = D.kino(.02, .012, .05); DUNST.update(farbe=(.006, .010, .030)); licht('AREA', (0, -8, 27), 5200, (.34, .50, 1), 18, ziel=(0, -14, 0)); K.staub((0, 4, 13), (44, 34, 16), 170, r=.05, farbe=(.66, .82, 1), st=3, saat=5, name='NachtRest'); return k


def alte_hand(seite, eltern=None):
    """Offene alte Hand mit gelbem Ärmel zum Schützen einer Flamme. Handfläche nach -Y, Finger nach oben, leicht nach vorn gebogen. seite = -1 links, 1 rechts."""
    e = leer('AlteHand', eltern); HA = mat('AlteHaut', (1.0, .60, .43), rau=.55, haut=.12, fleck=.35, korngroesse=5, korn=.2); FL = mat('Altersfleck', (.62, .30, .17), rau=.6); GE = mat('SonnGelb', (.95, .55, .04), rau=.42, korn=.18, korngroesse=45); ST = mat('SonnStulpe', (.9, .85, .7), rau=.5); fi = []
    kasten('AHf', (1.02, .30, .92), .14, eltern=e, ort=(0, 0, .0), mats=[HA]); kasten('AHb', (.62, .36, .5), .14, eltern=e, ort=(0, .02, -.52), mats=[HA])
    for i in range(4):
        w = leer('AHg', e, (-.375 + i * .25, .0, .44)); w.rotation_euler = (.30, (i - 1.5) * .07, 0); l = (.40, .48, .46, .36)[i if seite > 0 else 3 - i]
        kasten('AHf1', (.23, .25, l), .09, eltern=w, ort=(0, 0, l * .42), mats=[HA]); kugel('AHk', .125, eltern=w, ort=(0, .02, l * .86), skal=(1, 1.05, .8), n=14, mats=[HA]); v = leer('AHg2', w, (0, 0, l * .86)); v.rotation_euler = (.42, 0, 0); kasten('AHf2', (.205, .22, l * .92), .085, eltern=v, ort=(0, 0, l * .42), mats=[HA]); kasten('AHn', (.13, .03, .15), .012, eltern=v, ort=(0, .11, l * .68), mats=[mat('Nagel', (1, .74, .62), rau=.25, lack=.4)]); fi.append((w, v))
    d = leer('AHd', e, (-seite * .50, -.06, -.12)); d.rotation_euler = (.42, -seite * .55, 0); kasten('AHd1', (.25, .27, .50), .10, eltern=d, ort=(0, 0, .18), mats=[HA]); d2 = leer('AHd2', d, (0, 0, .40)); d2.rotation_euler = (.35, seite * .25, 0); kasten('AHd3', (.22, .23, .36), .09, eltern=d2, ort=(0, 0, .13), mats=[HA])
    for x, q in ((-.22, .18), (.10, -.10), (.26, .22), (-.05, .30)): kugel('AHs', .045, eltern=e, ort=(x, .142, q), skal=(1, .25, .8), n=10, mats=[FL])
    kasten('AHst', (1.12, .98, .30), .12, eltern=e, ort=(0, .02, -.98), mats=[ST]); kasten('AHae', (1.24, 1.10, 2.6), .28, eltern=e, ort=(0, .02, -2.34), mats=[GE]); return e, fi


class SchattenMaedchen:
    """Idas Schatten an einer Wand: gezeichnet von einem Shader aus weichen Formen, Rand verschwimmt wie bei Laternenlicht.
    Liegt in der XZ-Ebene, Füße bei z = 0, Höhe ca. 5,7 * gr. pose(zopf 0..1 dreht den Kopf nach vorn, winken 0..1, schwung -1..1, deckung)."""

    def __init__(s, ort, gr=1.0, rand=.085, spiegeln=1):
        o = s.o = kasten('SchattenFl', (7.4, .004, 7.4), 0, ort=ort); o.scale = (gr * spiegeln, 1, gr); o.visible_shadow = False
        for v in o.data.vertices: v.co.z += 3.0
        m = bpy.data.materials.new('IdaSchatten'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; o.data.materials.append(m)
        def vm(op, *a):
            n = N('ShaderNodeVectorMath'); n.operation = op
            for i, v in enumerate(a):
                q = n.inputs['Scale'] if op == 'SCALE' and i == 1 else n.inputs[i]
                if isinstance(v, (tuple, float, int)): q.default_value = v
                else: L(v, q)
            return n.outputs['Value' if op in ('LENGTH', 'DOT_PRODUCT') else 'Vector']
        def M(op, *a):
            n = N('ShaderNodeMath'); n.operation = op
            for i, v in enumerate(a):
                if isinstance(v, (int, float)): n.inputs[i].default_value = v
                else: L(v, n.inputs[i])
            return n.outputs[0]
        tc = N('ShaderNodeTexCoord'); P0 = vm('MULTIPLY', tc.outputs['Object'], (1, 0, 1)); sx = N('ShaderNodeSeparateXYZ'); L(P0, sx.inputs[0]); s.p = {}
        def punkt(name, x=0, q=0):
            if name in s.p: return s.p[name].outputs[0]
            n = N('ShaderNodeCombineXYZ'); n.inputs[0].default_value = x; n.inputs[2].default_value = q; s.p[name] = n; return n.outputs[0]
        def kap(na, a, nb, b, ra, rb):
            A, B_ = punkt(na, *(a or ())), punkt(nb, *(b or ())); pa, ba = vm('SUBTRACT', P0, A), vm('SUBTRACT', B_, A); h = N('ShaderNodeClamp'); L(M('DIVIDE', vm('DOT_PRODUCT', pa, ba), M('MAXIMUM', vm('DOT_PRODUCT', ba, ba), 1e-5)), h.inputs[0]); h = h.outputs[0]
            return M('SUBTRACT', vm('LENGTH', vm('SUBTRACT', pa, vm('SCALE', ba, h))), M('MULTIPLY_ADD', h, rb - ra, ra))
        rock = M('MAXIMUM', kap('r0', (0, 3.35), 'r1', (0, 1.75), .62, 1.06), M('SUBTRACT', 1.32, sx.outputs[2])); T_ = [rock, kap('s0', (-.68, 3.50), 's1', (.68, 3.50), .36, .36), kap('h0', (0, 4.1), 'h1', (0, 3.7), .30, .34)]
        for i, x in enumerate((-.42, .42)): T_ += [kap('b%d' % i, (x, 1.5), 'c%d' % i, (x, .42), .33, .33), kap('d%d' % i, (x, .28), 'e%d' % i, (x * 1.45, .26), .27, .25)]
        T_ += [kap('k0', (-.22, 4.72), 'k1', (.22, 4.72), .52, .52), kap('k2', (-.20, 5.02), 'k3', (.20, 5.02), .60, .60)]      # Kopf mit Haar
        T_ += [kap('al0', (-.92, 3.42), 'al1', (-1.30, 2.60), .34, .32), kap('al1', 0, 'al2', (-1.32, 1.85), .32, .27)]           # ruhiger Arm
        T_ += [kap('ar0', (.92, 3.42), 'ar1', (1.3, 2.6), .34, .32), kap('ar1', 0, 'ar2', (1.3, 1.9), .32, .25), kap('ar2', 0, 'ar3', (1.3, 1.7), .27, .29)]
        F_ = [kap('ar3', 0, 'f%d' % i, (1.3, 1.3), .12, .085) for i in range(5)]
        for i, v in enumerate((-1, 1)): F_ += [kap('z%da' % i, (v * .6, 5.0), 'z%db' % i, (v * 1.0, 5.02), .12, .15), kap('z%db' % i, 0, 'z%dc' % i, (v * 1.38, 4.72), .20, .24), kap('z%dc' % i, 0, 'z%dd' % i, (v * 1.50, 4.20), .25, .19), kap('z%dd' % i, 0, 'z%de' % i, (v * 1.44, 3.86), .17, .04)]
        d = T_[0]
        for q in T_[1:]: d = M('SMOOTH_MIN', d, q, .10)
        for q in F_: d = M('SMOOTH_MIN', d, q, .035)
        v = N('ShaderNodeMapRange'); v.interpolation_type = 'SMOOTHSTEP'; v.inputs[1].default_value = rand; v.inputs[2].default_value = -rand; L(d, v.inputs[0]); s.dk = N('ShaderNodeValue'); s.dk.outputs[0].default_value = .93
        mx = N('ShaderNodeMixShader'); L(M('MULTIPLY', v.outputs[0], s.dk.outputs[0]), mx.inputs[0]); L(N('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (.006, .004, .007, 1); L(em.outputs[0], mx.inputs[2]); aus = N('ShaderNodeOutputMaterial'); L(mx.outputs[0], aus.inputs[0]); s.pose()

    def _p(s, name, x, q): n = s.p[name]; n.inputs[0].default_value = x; n.inputs[2].default_value = q

    def pose(s, t=0., zopf=1., winken=0., schwung=0., deckung=.93, neigen=0.):
        s.dk.outputs[0].default_value = deckung; a = neigen; drh = lambda x, q: (x * C(a) + (q - 4.1) * S(a), 4.1 + (q - 4.1) * C(a) - x * S(a)); w = S(t * 2.1) * .03 + schwung * .07
        for n, x, q in (('k0', -.22, 4.72), ('k1', .22, 4.72), ('k2', -.20, 5.02), ('k3', .20, 5.02)): s._p(n, *drh(x, q))
        for i, v in enumerate((-1, 1)):
            for n, x, q, f in (('a', .6, 5.00, 0), ('b', .98, 5.04, .1), ('c', 1.36, 4.74, .6), ('d', 1.50, 4.22, 1.2), ('e', 1.44, 3.86, 1.9)): s._p('z%d%s' % (i, n), *drh(v * x * zopf + w * f, misch(4.75, q, zopf ** .5)))
        el = Vector((misch(1.28, 1.86, winken), 0, misch(2.60, 3.55, winken))); ha = Vector((misch(1.32, 2.28 + .30 * schwung * winken, winken), 0, misch(1.92, 4.72 - .04 * abs(schwung), winken))); ri = (ha - el).normalized(); qu = Vector((ri.z, 0, -ri.x)); s._p('ar1', el.x, el.z); s._p('ar2', ha.x, ha.z); h2 = ha + ri * .24; s._p('ar3', h2.x, h2.z)
        for i in range(5): u = (-1.35, -.48, -.14, .20, .54)[i]; l = (.42, .58, .64, .62, .52)[i]; p = h2 + (ri * C(u) + qu * S(u)) * l * misch(.55, 1, winken); s._p('f%d' % i, p.x, p.z)


WAND_Y, FENSTER, LATERNE = -7.5, (-2.9, 5.4, 6.5), Vector((-.05, -2.3, 1.45))


def nachtkammer(wolf=True, r=1.25, licht_=1.0, gross=.80):
    """Besenkammer bei Nacht, vorn mit Wand geschlossen und mit echtem Loch als Fenster, dazu Sternenhimmel. Laterne auf einer Kiste neben dem Bett."""
    D.himmel('nacht'); DUNST.update(dichte=0); k = O.besenkammer(False); weg_ = [o for o in bpy.context.scene.objects if (o.name.startswith('W') and o.type == 'MESH' and len(o.name) < 6 and o.location.y > 5) or o.name.startswith(('Bullauge', 'Rahmen', 'Himmel', 'Niete', 'Steg')) or (o.name.startswith('Fuge') and abs(o.location.x - FENSTER[0]) < 1.4)]
    for o in weg_: bpy.data.objects.remove(o, do_unlink=True)
    Hz = K.holz('Bretter', (.070, .034, .018), (.16, .080, .040), rau=.7, richtung=(4, 4, .45)); HD = K.holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75); fx, fy, fz = FENSTER
    def lochwand(name, x0, x1, z0, z1, y, mats, dick=0):
        bm = bmesh.new(); n = 64; A, I = [], []
        for i in range(n):
            a = 2 * pi * i / n; c, s_ = C(a), S(a); q = min((x1 - fx) / c if c > 1e-6 else 1e9, (x0 - fx) / c if c < -1e-6 else 1e9, (z1 - fz) / s_ if s_ > 1e-6 else 1e9, (z0 - fz) / s_ if s_ < -1e-6 else 1e9); A.append(bm.verts.new((fx + c * q, 0, fz + s_ * q))); I.append(bm.verts.new((fx + c * r, 0, fz + s_ * r)))
        for i in range(n): bm.faces.new((A[i], A[(i + 1) % n], I[(i + 1) % n], I[i]))
        o = objekt(name, _fertig(bm, name, False), ort=(0, y, 0), mats=mats)
        if dick: so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = dick; so.offset = 0
        return o
    lochwand('Rueckwand', -5, 5, 0, 9, 5.5, [Hz], .3); ring('FRa', r + .04, .15, n=60, ort=(fx, 5.32, fz), mats=[messing()]); ring('FRb', r + .10, .20, n=60, ort=(fx, 5.72, fz), mats=[messing()])
    for i in range(12): kugel('FN', .07, ort=(fx + (r + .05) * C(i * pi / 6), 5.16, fz + (r + .05) * S(i * pi / 6)), n=10, mats=[messing()])
    for x in (-5, 5): kasten('WV', (.3, 2.6, 9), 0, ort=(x, -6.8, 4.5), mats=[Hz])
    kasten('WVorn', (10, .3, 9), 0, ort=(0, WAND_Y - .16, 4.5), mats=[Hz]); [kasten('FugeV', (.03, .03, 9), 0, ort=(x, WAND_Y, 4.5), mats=[tusche()]) for x in range(-4, 5)]; kasten('BodenV', (10, 3, .3), 0, ort=(0, -6.7, -.15), mats=[K.holz('Dielen', (.045, .022, .012), (.10, .050, .024), rau=.45, richtung=(2.2, .25, 2))]); kasten('DeV', (10, 3, .3), 0, ort=(0, -6.7, 9), mats=[HD]); kasten('LeiV', (10, .14, .4), .04, ort=(0, WAND_Y + .06, .2), mats=[HD])
    kasten('Kiste', (1.9, 1.7, 1.42), .06, ort=(LATERNE.x, LATERNE.y, .71), dreh=(0, 0, .12), mats=[K.holz()]); la = GrosseLaterne(tuple(LATERNE), .72, oel=0, licht_st=230 * licht_); la.oel.hide_render = True; la.wurzel.rotation_euler = (0, 0, 2.4)
    wl = licht('AREA', (-.2, -3.2, 2.6), 300 * licht_, (1, .62, .28), 1.6, ziel=(1.2, WAND_Y, 4.6)); ml = licht('AREA', (fx, 7.4, 8.2), 420, (.42, .60, 1), 2.2, ziel=(-1.5, -2, 1)); fu = licht('AREA', (3.6, 3.4, 7.8), 60, (.40, .56, 1), 3, ziel=(-2, 0, 2)); w = None
    if wolf: w = Wolf(); w.wurzel.scale = (gross,) * 3; w.wurzel.location = (-2.85, -1.95, 1.25); w.wurzel.rotation_euler = (-.17, 0, pi)
    d = k['decke']; d.location = (0, -.90, 2.0); d.scale = (1, 1.06, 1.85)
    k.update(la=la, wl=wl, wolf=w, lochwand=lochwand, ml=ml)

    def leuchte(x, t): la.glut(x, t); wl.data.energy = 300 * licht_ * x * (1 + .05 * S(t * 13) + .04 * S(t * 21))
    def schlaf(t, kopf=0., maul=.04, auge=1):
        if w is None: return
        w.lieg(1, t, maul, kopf=(0, 0, kopf)); w.blinzel(auge)
        for i, q in enumerate(w.schwanz): q.rotation_euler = (q.rotation_euler.x + (.25 if i == 0 else 0), 0, .55 + .03 * S(t * 1.5))
    k.update(leuchte=leuchte, schlaf=schlaf); return k


def liegt(n, y=-.35, z_=1.62, hoch=.16, t=0):
    """Figur liegt kerzengerade auf dem Rücken im Bett, Kopf auf dem Kissen."""
    n.pose(ort=(-2.9, y, z_), drehung=0, armR=(.05, .05, .1), armL=(.05, -.05, -.1), ellR=.1, ellL=.1); n.wurzel.rotation_euler = (-pi / 2 + .05, 0, 0); n.atmen(t, 2); n.stoff(0, 0, 0, 0)


SITZ = (-2.9, 3.75, 1.50)


def sitzt_im_bett(n, t, x=1.):
    """x = 0 liegt, x = 1 sitzt aufrecht an der Rückwand."""
    grund(n, ort=SITZ, drehung=0, **{**P['boden'], 'beinR': -1.50, 'beinL': -1.48, 'knieR': .02, 'knieL': .02, 'rumpf': (-1.25 * (1 - x), 0, 0)}); lebe(n, t, atem=1.5)


# ------------------------------------------------------------ 136 bis 139: Licht
@szene(136)
def s136(z):
    dunkelkino(); ja, ha, zi, ab = z.bei('Und als'), z.bei('zwei Hände') - .25, z.s[2], z.s[4]; M = (400, 0, 0); HA = mat('Hand_K', (1, .60, .40), rau=.45, haut=.12); WE = mat('KonWeiss', (.80, .80, .84), rau=.42, korn=.18, korngroesse=45); GO = mat('KonGold', (1, .62, .12), rau=.25, metall=.9)
    with Ort(M):
        f = leer('KFaust', ort=(0, .05, -1.02)); g = leer('KF2', f); g.rotation_euler = (0, pi, 0); h = figurhand(g, -1, HA); kasten('KSt', (.90, .92, .16), .06, eltern=f, ort=(0, .02, -.32), mats=[GO]); kasten('KAe', (.96, .98, 2.4), .22, eltern=f, ort=(0, .02, -1.55), mats=[WE]); ho, st = streichholz(gr=1.25, licht_st=30); ho.location = (.02, -.30, -.72); H_ = [(alte_hand(s), s) for s in (-1, 1)]
        kl = licht('AREA', (3.5, 4.0, 3.2), 90, (.35, .52, 1), 2, ziel=(0, 0, 0)); licht('AREA', (-3.6, 3.0, -2.0), 30, (.35, .52, 1), 2, ziel=(0, 0, 0))
    with Ort((800, 0, 0)):
        hs = leer('KHand', ort=(-.1, .1, -.62)); hs.rotation_euler = (0, 0, 0); q = leer('KH2', hs); q.rotation_euler = (pi / 2, 0, pi); hx = figurhand(q, 1, HA); [setattr(o, 'hide_render', False) for o in hx['offen']]; [setattr(o, 'hide_render', True) for o in hx['faust']]; kasten('KSt', (.90, .18, .92), .06, eltern=hs, ort=(0, -.62, 0), mats=[GO]); kasten('KAe', (.96, 2.2, .98), .22, eltern=hs, ort=(0, -1.75, 0), mats=[WE]); sch, lade = schachtel(None, (0, .55, -.16), 1.5, .85, 1); sch.rotation_euler = (.0, 0, -.42); licht('AREA', (-2.2, 1.0, 3.2), 120, (1, .78, .55), 1.4, ziel=(0, .5, 0)); licht('AREA', (2.5, 3, 2), 60, (.40, .56, 1), 1.5, ziel=(0, .5, 0))
    kon, so = konrad(), sonntag(); KP, SP = (2.05, -25.0, 0), (-2.05, -24.8, 0); fl = Vector((.05, -26.0, 4.15)); grund(kon, ort=KP, drehung=zu(KP, (-.6, -27.2))); grund(so, ort=SP, drehung=zu(SP, (.6, -27.2))); h2, st2 = streichholz(gr=.8, licht_st=26); SH = [(alte_hand(v), v) for v in (-1, 1)]; [setattr(e, 'scale', (.60,) * 3) for (e, _), _ in SH]; [setattr(o, 'hide_render', True) for (e, _), _ in SH for o in e.children if o.name.startswith(('AHae', 'AHst'))]; [setattr(o, 'hide_render', True) for v in 'RL' for w_ in ('offen', 'faust') for o in so.haende[v][w_]]; wf = [licht('AREA', (v * 1.0, -28.6, 3.3), 62, (1, .58, .24), .9, ziel=(-v * 1.9, -25, 4.7)) for v in (-1, 1)]; ka = licht('AREA', (0, -19.5, 8.5), 420, (.34, .52, 1), 4, ziel=(0, -25, 4))

    def pose(t):
        an = raus(t, ja + .05, ja + .30); zug = S(t * 2.6) * .5 + S(t * 4.1) * .5; kl_ = 1 - .30 * max(0, zug) * (1 if t < ab else .4); st(an * kl_ * (1 + .8 * math.exp(-max(0, t - ja) * 3)), t); x = raus(t, ha, ha + .75); zi_ = .030 if t > ha + .4 else 0
        for (e, fi), s in H_:
            j = Vector((S(t * 39 + s) * zi_, S(t * 31 + 2 * s) * zi_, S(t * 47 + s * 3) * zi_)); e.location = Vector(M) + Vector((s * misch(6.4, .80, x), .22, misch(-.9, .16, x))) + j; e.rotation_euler = (.10, s * (-.42 + .20 * x) * -1 * -1, -s * .72)
            for i, (a, b) in enumerate(fi): a.rotation_euler.x = .28 + .14 * x + .03 * S(t * 33 + i * 2); b.rotation_euler.x = .40 + .25 * x + .04 * S(t * 37 + i)
        lebe(kon, t, **P['locker']); lebe(so, t, **P['locker']); greif(kon, 'R', fl - Vector((-.12, -.05, .62))); zt = lambda q: Vector((S(t * 39 + q), S(t * 31 + q * 2), S(t * 47 + q))) * .016; greif(so, 'L', fl + Vector((-.62, -.62, -.78)) + zt(1)); greif(so, 'R', fl + Vector((-.62, .55, -.62)) + zt(2))
        for (e, fi), v in SH:      # Schalen vor und hinter der Flamme, offen zur Kamera
            e.location = fl + Vector((-.44 if v < 0 else .40, .20, -.02)) + zt(v + 3); e.rotation_euler = (.10, v * .22, -v * .72)
            for i, (a_, b_) in enumerate(fi): a_.rotation_euler.x = .42 + .03 * S(t * 33 + i * 2); b_.rotation_euler.x = .62 + .03 * S(t * 37 + i)
        schau(kon, (fl.x - .2, fl.y, fl.z + .35), .9); schau(so, (fl.x, fl.y, fl.z + .35) if t < ab + 1.5 else kopfort(kon), .9); kon.mimik(bl(kon, t), 'strich'); so.mimik(bl(so, t + 1), 'strich' if t < ab + 1.5 else 'laecheln'); [setattr(l.data, 'energy', 62 * (1 + .08 * S(t * 17) + .05 * S(t * 29))) for l in wf]; h2.location = fl - Vector((0, 0, .72)); st2(1 if t >= zi else .0, t)
    z.cam(0, (800.5, -1.9, 3.3), (800.25, .35, -.2), (800.55, -1.3, 2.7), (800.4, .4, -.15), linse=36, blende=.7)
    z.cam(ja, (400.3, -5.6, 1.05), (400, 0, .25), (400.15, -4.9, .95), (400, 0, .25), linse=36, blende=.8)
    z.cam(zi, (398.6, -4.1, 1.9), (400.05, .05, .36), (398.85, -3.6, 1.6), (400.05, .05, .40), linse=42, blende=.7)
    z.cam(ab, (-.3, -32.6, 4.7), (0, -25, 4.25), (.1, -31.1, 4.6), (0, -25, 4.3), linse=36, blende=.8)
    return pose


@szene(137)
def s137(z):
    dunkelkino(); a, b = z.s[1], z.s[2]; n = nilo(); NP = (0, -25.5, 0); grund(n, ort=NP, drehung=.0); nach = wandel(n, 'nacht'); L0 = Vector((400, 0, 0)); au = []
    for x in (-.235, .235): o = kugel('NA', .105, eltern=n.kopf, ort=(x, -.62, .70), skal=(.85, .5, 1.5), n=16, mats=[leuchtmat('NachtAuge', (.82, .93, 1), 14)]); o.visible_shadow = False; au.append(o)
    with Ort(tuple(L0)):
        g = GrosseLaterne((0, 0, 0), 1.35, oel=0, licht_st=150); g.oel.hide_render = True; g.offen(1); kasten('Bod', (30, 30, .4), 0, ort=(0, 0, -.2), mats=[K.holz()]); m, gl = leuchtregler('Dochtglut', (1, .22, .03), 0); kugel('DG', .065, ort=(0, 0, 1.31), skal=(1, 1, 1.5), n=12, mats=[m]); ho, st = streichholz(gr=1.1, licht_st=40); licht('AREA', (3, 3, 4), 120, (.36, .54, 1), 2, ziel=(0, 0, 1)); licht('AREA', (-3, -2, 4), 26, (.5, .62, 1), 2, ziel=(0, 0, 1))
    w = licht('AREA', (.6, -29.3, 1.9), 0, (1, .60, .26), 1.6, ziel=(0, -25.5, 4.2)); w2 = licht('POINT', (.2, -27.9, 2.2), 0, (1, .55, .20), .3); licht('AREA', (-4, -20, 8), 900, (.34, .52, 1), 4, ziel=(0, -25.5, 4)); licht('AREA', (5, -21, 6), 420, (.34, .52, 1), 3, ziel=(0, -25.5, 4)); HR, HL = (-1.45, -26.5, 4.2), (1.45, -26.5, 4.2)

    def pose(t):
        d = .45; zug = weich(t, .0, .3) * (1 - weich(t, .95, 1.3)); ri = Vector((-.62, .74, .22)).normalized(); sp_ = Vector((.10, -.10, 1.30)) - ri * 1.5 * (1 - zug); ho.location = L0 + sp_ - ri * 1.1; ho.rotation_euler = ri.to_track_quat('Z', 'Y').to_euler(); st(1 if t < 1.1 else .6, t); gl(14 * weich(t, .30, .6)); g.glut(raus(t, .70, 1.05), t)
        w_ = rampe(t, a + .12, b - .30); x = 1. if w_ <= 0 else (0. if w_ >= 1 else misch(.72, .22, w_)); nach(x); [setattr(o, 'hide_render', x < .55) for o in au]; f = (1 + .05 * S(t * 17) + .04 * S(t * 29)) * (.10 + .90 * (1 - x)); w.data.energy = 220 * f; w2.data.energy = 26 * f
        u = .03 * S(t * 5); lebe(n, t, schweben=.5 * x, unruhe=.5, armR=(-.62 + u, -.10, -.06), armL=(-.62 - u, .10, .06), ellR=2.22, ellL=2.22); [n.hand_offen(v, True) for v in 'RL']
        if t < b: schau(n, (misch(HR[0], HL[0], weich(t, a + .9, b - .3)), HR[1], HR[2] + .3), .5); n.mimik('offen', 'o' if x < .4 else 'strich')
        else:
            q = (t - b) / (z.sprich - b); zk = min(9, int(max(0, q) * 10.5)); p = HR if zk < 5 else HL; schau(n, (p[0] + (zk % 5 - 2) * .16, p[1], p[2] + .35), .50); n.kopf.rotation_euler.x += .05 * abs(S(q * 10.5 * pi)); fertig = t > z.sprich + .02; n.mimik('froh' if fertig else 'offen', 'laecheln' if fertig else ('o' if zk % 2 else 'strich'))
    z.cam(0, (399.2, -5.2, 2.5), (400.15, 0, 1.45), (399.5, -4.1, 2.2), (400.1, 0, 1.5), linse=38, blende=.7)
    z.cam(a, (-.7, -31.6, 4.9), (0, -26, 4.05), (-.4, -31.0, 4.8), (0, -26, 4.1), linse=38, blende=.9)
    z.cam(b, (.25, -32.6, 4.75), (0, -26, 4.25), (.15, -31.9, 4.7), (0, -26, 4.3), linse=42, blende=1.2)
    return pose


@szene(138)
def s138(z):
    dunkelkino(); a, b, c = z.s[1], z.s[2], z.s[3]; n, k, w = nilo(), konrad(), Wolf(); NP, KP, WP = Vector((-2.3, -27.2, 0)), Vector((2.3, -27.2, 0)), Vector((0, -19.9, 0)); grund(n, ort=NP, drehung=zu(NP, (1.9, -30.6))); grund(k, ort=KP, drehung=zu(KP, (.2, -32.5))); w.wurzel.location = WP; la = GrosseLaterne((0, -28.4, 0), .8, oel=0, licht_st=170); la.oel.hide_render = True
    licht('AREA', (.0, -32.4, 2.8), 300, (1, .64, .32), 2.4, ziel=(0, -26.5, 4)); licht('AREA', (-6, -21, 8), 700, (.34, .52, 1), 4, ziel=(0, -27, 4)); licht('AREA', (6, -21, 8), 700, (.34, .52, 1), 4, ziel=(0, -27, 4)); licht('AREA', (0, -27, 11), 500, (.42, .58, 1), 4, ziel=(0, -25, 7)); licht('AREA', (0, -33, 9), 260, (.7, .78, 1), 3, ziel=(0, -25, 7))

    def pose(t):
        la.glut(1, t); lebe(n, t, **P['locker']); lebe(k, t, **P['locker']); ni, ko = kopfort(n), kopfort(k); schau(n, ko, .55); schau(k, ni, .42, neigen=.22 * weich(t, a + .1, a + .4))
        n.mimik('offen', spr(n, t, 0, .62) if t < a else spr(n, t, b, z.sprich)); k.mimik('schock' if a - .1 < t < a + .45 else bl(k, t + 1, 'offen' if t < c + .7 else 'genervt'), spr(k, t, a, a + .42, 'strich', 'o'))
        x = weich(t, a + .05, a + .5) - weich(t, b + .05, b + .5) + weich(t, c + .55, c + 1.0); w.steh(t, .03, kopf=(.34, .16 * (2 * x - 1), .22 * (2 * x - 1))); w.hals.rotation_euler.z = .22 * (2 * x - 1); w.ohren[0].rotation_euler.y = -.2 * S(pi * weich(t, a, a + .6)); w.blinzel(1 if (t * .6) % 1 < .05 else 0)
    o, d = NP, n.grund['drehung']; z.cam(0, rel(o, d, .55, -4.5, 4.85), rel(o, d, -.05, 0, 4.55), rel(o, d, .45, -3.9, 4.8), rel(o, d, -.05, 0, 4.6), linse=42, blende=.6)
    o, d = KP, k.grund['drehung']; z.cam(a, (2.3, -33.9, 4.0), (1.35, -26.8, 5.45), (2.2, -33.5, 4.0), (1.35, -26.8, 5.5), linse=40, blende=1.6)
    z.cam(b, (-.2, -33.9, 4.2), (0, -26, 5.0), (.0, -33.4, 4.2), (0, -26, 5.05), linse=24)
    return pose


@szene(139)
def s139(z):
    gl = D.galerie('sonne', .10); DUNST.update(farbe=(.95, .46, .28)); cu = 1.75; SO = Vector((-150, -900, 0)); m, sm = leuchtregler('SonneM', (1, .56, .20), 9); so_ = kugel('Sonne', 62, n=48, mats=[m]); so_.visible_shadow = False; hm, hs = [], []
    for i, (r, st_) in enumerate([(72 + 16 * q + 2.2 * q * q, .070 * (1 - q / 11.) ** 1.3 + .004) for q in range(11)]): h = walze('Hof', r, .1, n=64, achse='Y', mats=[leuchtmat('SHof%d' % i, (1, .50, .20), 1.3, st_)]); h.visible_shadow = False; h.visible_glossy = False; hm.append(h)
    su = licht('SUN', (-150, -900, 120), 0, (1, .56, .26), .03, ziel=(0, 0, 0)); ke = licht('AREA', (-5, -27, 7.5), 0, (1, .62, .32), 5, ziel=(0, -13, 4)); st = [K.strahl('sonnen%d' % i, (-150 + i * 60, -880, 30), (-9 + i * 6, -8, 1), 20, 2.5, (1, .66, .34), .10, flaechen=2) for i in (0, 1, 2)]
    n, k, s, w = nilo(), konrad(), sonntag(), Wolf(); N0, K0, S0 = (0, -13.5, 0), (3.0, -13.0, 0), (-3.0, -13.0, 0); grund(n, ort=N0, drehung=-.12); grund(k, ort=K0, drehung=-.25); grund(s, ort=S0, drehung=.02); w.wurzel.location = (10.4, -8.8, 0); w.wurzel.rotation_euler = (0, 0, -.72)

    def pose(t):
        q = weich(t, .1, z.d); hz = misch(-38, 52, q); so_.location = SO + Vector((0, 0, hz)); [setattr(h, 'location', SO + Vector((0, 62 + 2 * i, hz))) for i, h in enumerate(hm)]; su.data.energy = .5 + 1.5 * q; ke.data.energy = 200 + 650 * weich(t, .4, cu + .6)
        lebe(n, t, wind=.42, **P['locker']); lebe(k, t, wind=.40, **P['locker']); lebe(s, t, wind=.34, **P['locker']); [schau(f, (-150, -900, 60), .8) for f in (n, k, s)]
        zu_ = cu + .55 < t < cu + 1.35; n.mimik('zu' if zu_ else 'offen', 'laecheln'); k.mimik('kneif' if t < cu + .6 else bl(k, t), 'laecheln' if t > cu + .7 else 'strich'); s.mimik('froh' if t > cu + .2 else 'offen', 'laecheln'); w.steh(t, .04, wedeln=.35, kopf=(.10, 0, -.25)); w.blinzel(1 if t > cu + .8 else 0)
    z.cam(0, (.1, -7.6, 6.2), (-.3, -14.5, 5.35), (-.4, -7.7, 6.6), (-.5, -14.5, 5.8), linse=19)
    z.cam(cu, (-1.7, -22.4, 6.5), (.9, -13, 4.5), (-.9, -21.6, 6.4), (.9, -13, 4.55), linse=32)
    return pose


# ------------------------------------------------------------ 143 bis 145: danach
@szene(143)
def s143(z):
    a = z.s[1]; b = z.bei('drei') + .25
    k = konrad(); KP = (600, 8, 0); grund(k, ort=KP, drehung=.10); licht3((600, 8, 4), .9, .1); ka = nachtkammer(); ka['leuchte'](0, 0)
    with Ort((600, 0, 0)): K.flur(licht_staerke=1.1)
    w = ka['wolf']; n = nilo(laterne=False); licht('AREA', (1.2, -3.5, 7.6), 520, (.60, .70, 1), 3, ziel=(-2.5, 1.5, 2.6)); nl = licht('POINT', (-.6, 3.6, 4.0), 150, (1, .62, .30), .4); ka['nachtlicht'][0](6)

    def pose(t):
        ka['leuchte'](0, t); lebe(k, t, wind=.06, **P['verschraenkt']); k.kopf.rotation_euler = (-.06 + .10 * max(0, S((t - .9) * 5)) * (1 if .9 < t < 2.2 else 0), 0, .18 * weich(t, 1.9, 2.3)); k.mimik('zu' if .9 < t < 1.7 else bl(k, t), 'schief'); u = t - a; sn = .5 + .5 * S(u * 2.5); ka['schlaf'](t, .0, .03 + .12 * sn); w.leib.scale = (1, 1, 1 + .035 * sn)
        liegt(n, t=t); n.mimik('zu' if (t > b and abs(t - b - .5) < .07) else 'genervt', 'strich'); n.kopf.rotation_euler = (.34, 0, -.10 * weich(t, b + .2, b + .6)); n.haarwind(.5 * sn)
    z.cam(0, (599.0, 1.2, 4.7), (600.1, 8, 4.3), (599.3, 2.0, 4.65), (600.1, 8, 4.35), linse=34, blende=1.0)
    z.cam(a, (3.9, -4.9, 6.6), (-2.6, .6, 2.6), (3.4, -4.3, 6.3), (-2.6, .8, 2.7), linse=24)
    z.cam(b, (-1.5, .9, 6.3), (-2.8, 3.5, 3.0), (-1.7, 1.15, 6.0), (-2.85, 3.6, 3.0), linse=34, blende=1.0)
    return pose


def altes_foto(ort):
    """Das Foto vom ersten Kapitel: Ida und der kleine Nilo im Goldrahmen."""
    with Ort(ort):
        kasten('Kommode', (16, 6, .5), .1, ort=(0, 0, -.25), mats=[K.holz()]); [kasten('WandH', (18, .4, 24), 0, ort=(x, .6, 8), mats=[K.stein()]) for x in (-11.7, 11.7)]; kasten('WandH', (6, .4, 20), 0, ort=(0, .6, 14.4), mats=[K.stein()]); bl_ = leer('Bild', ort=(0, 0, 2.5)); bl_.rotation_euler = (-.10, 0, .0); foto(bl_, None, 5.2, 3.9); kasten('Rueck', (9, .1, 7), 0, eltern=bl_, ort=(0, 3.6, 0), mats=[leuchtmat('FotoHimmel', (1, .62, .28), .55)])
        i, n = ida(), klein(); m = leer('FotoM', bl_, (0, .75, -3.15))
        for f, x, d in ((i, -.75, .12), (n, 1.30, -.22)): f.wurzel.parent = m; grund(f, ort=(x, .9 if f is i else .5, 0 if f is i else .75), drehung=d); f.wurzel.scale = (.92,) * 3 if f is i else (.74,) * 3
        i.pose(armL=(-.35, -1.15, -.3), ellL=.3, **i.grund); n.pose(armL=(-2.7, -.3, 0), **n.grund); i.mimik('froh', 'grins'); n.mimik('froh', 'grins'); i.haarwind(0); n.haarwind(0); HM = i.haar.data.materials[0]
        for v in (-1, 1):      # Zöpfe deutlich neben dem Kragen, damit der Schatten in 148 sofort erkannt wird
            kugel('FZb', .13, eltern=i.haarhalter, ort=(v * .80, -.06, .10), skal=(1, 1, 1), n=14, mats=[mat('Schleife', (.75, .06, .05), rau=.5)]); [kugel('FZ', .215 - .022 * j, eltern=i.haarhalter, ort=(v * (.95 + .085 * j - .012 * j * j), -.10 - .03 * j, .02 - .20 * j), skal=(1, .9, .85), n=16, mats=[HM]) for j in range(6)]
        licht3((0, 0, 2.4), 1.0, 0, abstand=8)


@szene(144)
def s144(z):
    a, b = z.s[1], z.s[2]; D.himmel('tag'); DUNST.update(farbe=(.45, .62, .85), dichte=.0012, start=50); D.meer(-3, (.012, .10, .16), 2600); ST_ = mat('KaiStein', (.34, .31, .28), rau=.8, korn=.35, korngroesse=1.2, fleck=.16); kasten('Kai', (120, 26, 4), .2, ort=(0, -4, -2), mats=[ST_]); [kasten('KaiF', (.06, 26, .02), 0, ort=(x, -4, .005), mats=[mat('KaiFuge', (.16, .15, .14), rau=.9)]) for x in range(-30, 31, 4)]; [kasten('Poller', (.9, .9, 1.6), .2, ort=(x, 7.6, .8), mats=[eisen()]) for x in range(-27, 28, 9)]; [D.boot((x, y, -2.6), d, 1.5) for x, y, d in ((-15, 15, .2), (4, 19, 2.9), (21, 16, .5), (40, 32, 1.2), (-38, 40, 2.4))]; D.leuchtturm((-34, 120, -6), 46, 6, .15); licht('SUN', (-60, -80, 90), 2.0, (1, .90, .74), .03, ziel=(0, 0, 0))
    for i, x in enumerate((-10, -2, 6, 14)): w_ = .0; rohr('WimL', [(x - 4, 7.6, 11), (x, 7.6, 10.2), (x + 4, 7.6, 11)], .04, mats=[eisen()]); [flaeche('Wim', [(-.45, 0), (.45, 0), (0, -1.0)], .03, ort=(x - 3 + j * 1.5, 7.6, 10.75 - .5 * (1 - ((j - 2) / 2) ** 2)), mats=[mat('Wim%d' % ((i + j) % 3), [(.60, .07, .04), (.95, .55, .06), (.03, .26, .34)][(i + j) % 3], rau=.8)]) for j in range(5)]
    for x in (-14, 2, 18): walze('WMast', .14, 11.2, n=12, ort=(x, 7.6, 5.6), mats=[K.holz()])
    def eltern(name, x, y, dreh, rang_, haar, haut, saat): f = Figur(name, rang_, haar=haar, haut=haut, saat=saat, mantel={'m': ((.30, .05, .06), (1, .85, .7), (.9, .6, .3)), 'v': ((.05, .16, .26), (.8, .9, 1), (.5, .3, .1)), 'o': ((.28, .22, .10), (1, .92, .7), (.5, .3, .1))}[rang_[0]] if rang_ in ('m', 'v', 'o') else None); f.wurzel.scale = (1.12,) * 3; grund(f, ort=(x, y, 0), drehung=dreh); return f
    mu = eltern('Mutter', 1.5, -4.2, -pi / 2 + .50, 'm', ('lang', (.50, .28, .12)), (1, .66, .48), 61); ki = Figur('KindA', 'laterne', haar=('bob', (.50, .28, .12)), haut=(1, .66, .48), saat=62); ki.wurzel.scale = (.74,) * 3
    va = eltern('Vater', -6.2, 2.0, pi / 2 - .5, 'v', ('stachel', (.02, .015, .015)), (.42, .20, .11), 63); kv = Figur('KindB', 'fackel', haar=('wuschel', (.02, .015, .015)), haut=(.42, .20, .11), saat=64); kv.wurzel.scale = (.70,) * 3; om = eltern('Oma', 8.0, 2.8, -pi / 2 + .5, 'o', ('dutt', (.80, .80, .82)), (1, .66, .5), 65); ko = Figur('KindC', 'kerze', haar=('zopf', (.72, .48, .20)), haut=(1, .62, .44), saat=66); ko.wurzel.scale = (.72,) * 3; licht('AREA', (-4, -14, 9), 480, (1, .86, .68), 6, ziel=(0, -3, 3))
    altes_foto((500, 0, 0)); la = GrosseLaterne((495.9, .6, 0), 1.15, licht_st=110)
    with Ort((900, 0, 0)):
        B_ = messing(); walze('Sockel', 1.25, .7, rund=.1, n=60, ort=(0, 0, .35), mats=[B_]); walze('Sockel2', .95, .5, rund=.08, n=60, ort=(0, 0, .9), mats=[B_]); [ring('Gew', .97, .05, n=60, ort=(0, 0, .78 + i * .13), dreh=(pi / 2, 0, 0), mats=[B_]) for i in range(3)]; R0 = 1.62; G0 = Vector((0, 0, 2.75)); fo = lambda u, v, r=R0: G0 + Vector((C(u) * C(v) * r, S(u) * C(v) * r, S(v) * r * 1.15))
        kugel('Kolben', R0, ort=tuple(G0), skal=(1, 1, 1.15), n=56, mats=[glas('KolbenGlas', (.93, .97, 1), .16, .02)]); SP = leuchtmat('Sprung', (.90, .96, 1), .95); rnd = random.Random(12); mi = (-pi / 2 + .22, .18); el = eisen()
        for i in range(9):
            w_ = i * 2 * pi / 9 + rnd.uniform(-.2, .2); p = [fo(*mi)]; u, v = mi
            for j in range(rnd.choice((4, 5, 6))): w_ += rnd.uniform(-.55, .55); u += C(w_) * .17; v += S(w_) * .17; p.append(fo(u, v, R0 * 1.004))
            [rohr('Spr', [p[j], p[j + 1]], .0075 - .0009 * j, mats=[SP]) for j in range(len(p) - 1)]
            if i % 2: q = p[2]; w2 = w_ + 1.0; rohr('Spr', [q, fo(mi[0] + (q - G0).x * .28 + C(w2) * .2, mi[1] + (q - G0).z * .30 + S(w2) * .2, R0 * 1.004)], .004, mats=[SP])
        flaeche('Loch', [(-.11, .01), (-.03, .10), (.06, .05), (.12, -.04), (.02, -.11), (-.07, -.07)], 0, ort=tuple(fo(*mi, R0 * 1.006)), dreh=(-.18, 0, .22), mats=[mat('LochS', (.02, .025, .035), rau=.9)]); rohr('Halter', [(-.35, 0, 1.1), (-.35, 0, 2.1), (-.16, 0, 2.5), (.16, 0, 2.5), (.35, 0, 2.1), (.35, 0, 1.1)], .035, mats=[B_]); walze('Teller', .30, .05, n=30, ort=(0, 0, 2.52), mats=[B_])
        for i in range(7): w_ = rnd.uniform(0, 6.28); q = rnd.uniform(1.5, 2.9); flaeche('Scherbe', [(0, 0), (.22, .05), (.10, .24)], .02, ort=(C(w_) * q, S(w_) * q - .4, .04), dreh=(-pi / 2 + .05, 0, rnd.uniform(0, 6)), mats=[glas('ScherbenGlas', (.9, .96, 1), .40, .03)])
        kasten('Tisch', (18, 14, .4), .1, ort=(0, 2, -.2), mats=[mat('TurmPetrol', (.018, .085, .125), rau=.35, korn=.2, korngroesse=2, lack=.3)])
        for x in (-7.2, -2.6, 2.6, 7.2): kasten('LSt', (.3, .3, 14), .05, ort=(x, 8.4, 6), mats=[B_])
        kasten('LQ', (18, .25, .25), .05, ort=(0, 8.4, 6.2), mats=[B_]); licht('AREA', (-5, -4, 7), 420, (1, .88, .70), 3, ziel=(0, 0, 2.5)); licht('AREA', (4, 5, 6), 380, (.60, .78, 1), 3, ziel=(0, 0, 2.5))

    def pose(t):
        la.glut(.8, t); x = rampe(t, 0, .95); um = weich(t, .80, 1.25); kx = misch(-7.0, .02, x); MO = mu.grund['ort']; lebe(mu, t, **P['kniet']); mu.rumpf.rotation_euler = (.14 * um, 0, .05 * S(t * 2.5) * um); grund(ki, ort=(kx, -4.75, .10 * um), drehung=pi / 2 - .30)
        if t < .95: lebe(ki, t, wind=.5, **{**ki.gehen(t, 2.6, .9), 'armR': (-1.3, .25, .3), 'armL': (-1.3, -.25, -.3), 'ellR': .3, 'ellL': .3})
        else: lebe(ki, t, wind=.15, armR=(-1.45, .0, .25), armL=(-1.45, 0, -.25), ellR=.55, ellL=.55, rumpf=(.10, 0, 0))
        greif(mu, 'R', (misch(-.1, -.55, um), -3.55 + .0 * um, 2.75)); greif(mu, 'L', (misch(-.1, -.60, um), -4.95, 2.45)); mu.kopf.rotation_euler = (.10 * um, .16 * um, .10 * um); ki.kopf.rotation_euler = (-.1, -.15 * um, -.30 * um); mu.mimik('froh' if t > .7 else 'offen', 'grins' if t < 1.1 else 'laecheln'); ki.mimik('froh', 'grins')
        for f, c, s_, h in ((va, kv, 1, 1.55), (om, ko, -1, 0)):
            p = f.grund['ort']; dr = f.grund['drehung']; lebe(f, t, **(P['locker'] if h else P['kniet'])); sw = .10 * S(t * 3 + s_); q = rel(p, dr, .12, -1.55, h + (0 if h else .05)); grund(c, ort=tuple(q), drehung=dr + pi + sw); lebe(c, t, armR=(-1.6, 0, .25), armL=(-1.6, 0, -.25), ellR=.5, ellL=.5, **(dict(beinR=.35 + sw, beinL=.2 - sw, knieR=.6, knieL=.4) if h else {})); greif(f, 'R', rel(p, dr, -.50, -1.95, h + 2.2)); greif(f, 'L', rel(p, dr, .70, -1.95, h + 1.8)); f.mimik('froh', 'grins'); c.mimik('froh', 'grins'); f.kopf.rotation_euler = (0, .2 * s_, .28 * s_)
    z.cam(0, (-2.4, -14.5, 4.1), (.1, -3, 3.7), (-1.5, -13.0, 3.9), (.35, -3, 3.6), linse=32)
    z.cam(a, (501.9, -9.0, 3.5), (500, 0, 2.5), (501.2, -7.6, 3.3), (499.95, 0, 2.55), linse=42, blende=.7)
    z.cam(b, (897.8, -7.6, 3.7), (900.05, 0, 2.15), (898.6, -6.0, 3.4), (900.05, 0, 2.35), linse=38, blende=.8)
    return pose


@szene(145)
def s145(z):
    a = z.s[1]; K.flur(licht_staerke=.36); sp = licht('SPOT', (-.4, 27.5, 9.9), 52000, (1, .82, .56), .10, ziel=(0, 10, 0), kegel=1.35); n = nilo(); rnd = random.Random(4); F = []
    for i, (x, y, v, rg, h, hr) in enumerate(((-3.9, 17.6, 0, 'fackel', (.36, .17, .09), ('stachel', (.05, .03, .02))), (3.3, 11.6, 1, 'laterne', (1, .62, .44), ('bob', (.72, .48, .20))), (3.9, 20.0, 0, 'leuchtfeuer', (1, .66, .48), ('zopf', (.5, .12, .04))), (-3.9, 10.6, 1, 'kerze', (.62, .34, .20), ('lang', (.03, .02, .02))))): f = Figur('Flur%d' % i, rg, haar=hr, haut=h, saat=170 + i); F.append((f, x, y, v))
    bu = Figur('Junge', 'kerze', haar=('wuschel', (.72, .50, .20)), haut=(1, .62, .44), saat=181); bu.wurzel.scale = (.70,) * 3; f3 = licht3((-.6, 13, 4), .55, 0, abstand=9); licht('AREA', (0, 9, 10.2), 1500, (1, .82, .60), 5, ziel=(0, 9, 0)); BS = [SchattenMaedchen((0, 0, .05), 1.0, rand=.14) for _ in range(5)]; [setattr(b.o, 'rotation_euler', (pi / 2, 0, 0)) for b in BS]

    def pose(t):
        if t < a:
            y = 17.0 - 3.3 * t; grund(n, ort=(-.3, y, 0), drehung=0); lebe(n, t, wind=.22, **n.gehen(t, .85, .5)); q = weich(t, .7, 1.1) * (1 - weich(t, 1.7, 2.05)); schau(n, (2.6, y - 4, 4.6), .8 * q); n.mimik(bl(n, t), 'laecheln' if t > .9 else 'strich')
            for i, (f, x, y0, v) in enumerate(F):
                yy = y0 + (2.6 * t if v else -2.5 * t); grund(f, ort=(x, yy, 0), drehung=pi if v else 0); lebe(f, t + i, wind=.18, **f.gehen(t + i * .37, .72, .27)); f.mimik(bl(f, t + i), 'laecheln')
                if i == 1: w = weich(t, .35, .75) * (1 - weich(t, 1.75, 2.1)); greif(f, 'L', (x - 1.5 + .15 * S(t * 12), yy + .9, 5.2), x=w); f.hand_offen('L', True); schau(f, kopfort(n), .9 * w)
            bu.wurzel.location = (0, 0, -90)
        else:
            u = t - a; NP = (-1.3, 14.0, 0); grund(n, ort=NP, drehung=.25); lebe(n, t, **P['locker']); x = weich(u, .05, .65); by = misch(17.5, 13.4, 0); BP = (misch(4.6, .55, x), 11.0, 0); grund(bu, ort=BP, drehung=misch(-pi / 2, -.15, weich(u, .55, .85))); g = bu.gehen(u, 2.1, .7) if u < .65 else P['locker']; lebe(bu, t, **g); nick = S(max(0, u - 1.15) * 11) if 1.15 < u < 1.72 else 0
            if u > .6: bu.kopf.rotation_euler = (misch(.55, .05, weich(u, 1.0, 1.15)) + .20 * max(0, nick), 0, misch(0, -.45, weich(u, 1.0, 1.2)))
            bu.mimik('offen' if u < 1.1 else 'froh', 'o' if u < 1.1 else 'laecheln'); schau(n, kopfort(bu) if u < 1.5 else (-.4, 2, 4.6), .8); n.mimik('genervt' if u > 1.1 else bl(n, t), 'schief' if u > 1.35 else 'strich')
            for i, (f, x_, y0, v) in enumerate(F): yy = (21.5 + i * 2.2); grund(f, ort=(x_, yy + (1.2 if v else -1.2) * u, 0), drehung=pi if v else 0); lebe(f, t + i, **f.gehen(t + i * .37, .72, .27)); f.mimik('offen', 'laecheln')
        for b_, (f, g_) in zip(BS, [(f, 1.0) for f, *_ in F] + [(bu, .72)]):
            o = f.wurzel.location; b_.o.location = (o.x, o.y + .2, .05 if o.z > -1 else -90); b_.o.scale = (g_, 1, g_ * 1.05); b_.pose(t, zopf=0, deckung=.80)
    z.cam(0, (-.5, 1.2, 8.0), (0, 14.0, 2.3), (-.3, .6, 7.6), (0, 11.5, 2.2), linse=27)
    z.cam(a, (.9, 1.0, 7.2), (-.1, 12.2, 2.0), (.8, 1.6, 7.0), (-.1, 12.2, 2.1), linse=29)
    return pose


# ------------------------------------------------------------ 146 bis 149: Zöpfe
@szene(146)
def s146(z):
    a, b = z.s[1], z.s[2]; ka = nachtkammer(); n = nilo(laterne=False); wa = z.bei('meine Laterne') - .15; f = licht('AREA', (-.1, .2, 4.6), 0, (1, .62, .30), 1.0, ziel=(-2.9, 3.9, 3.0)); gv = ka['gustav']; gv.location = (1.75, -3.3, 0); gv.rotation_euler = (0, 0, .62); licht('AREA', (3.3, -7.1, 2.2), 210, (1, .74, .48), 1.2, ziel=(1.75, -3.3, .9)); licht('POINT', tuple(LATERNE + Vector((0, 0, .34))), 3.5, (1, .66, .34), .05); L_ = LATERNE

    def pose(t):
        x = .55 + .45 * weich(t, 0, wa); ka['leuchte'](x, t); ka['schlaf'](t); f.data.energy = 190 * x * (1 + .07 * S(t * 11) + .05 * S(t * 19)); liegt(n, t=t); auf = t > wa - 1.0; n.kopf.rotation_euler = (.36, 0, .20 * weich(t, wa - .75, wa - .2)); n.mimik('zu' if not auf or abs(t - wa + .55) < .07 else 'offen', 'strich' if t < wa else 'o')
    z.cam(0, (-1.0, .9, 6.0), (-2.8, 3.5, 3.0), (-1.2, 1.15, 5.7), (-2.85, 3.6, 3.0), linse=36, blende=.9)
    z.cam(wa, (2.9, 2.2, 5.4), (-.3, -2.8, 2.3), (2.5, 1.5, 4.9), (-.25, -2.8, 2.3), linse=29, blende=1.6)
    z.cam(a, (L_.x + 1.5, L_.y + 2.9, 2.35), (L_.x, L_.y, 1.95), (L_.x + 1.1, L_.y + 2.3, 2.1), (L_.x, L_.y, 1.88), linse=48, blende=.6)
    z.cam(b, (3.1, -7.25, 2.0), (1.05, -2.6, 1.35), (2.95, -6.95, 1.95), (1.05, -2.6, 1.38), linse=29, blende=1.0)
    return pose


def schluss(z, r=1.25):
    """Gemeinsames Bild für 147 bis 149: Nilo sitzt im Bett, die Laterne brennt, an der Wand steht ein Schatten."""
    ka = nachtkammer(r=r); n = nilo(laterne=False); sch = SchattenMaedchen((1.55, WAND_Y + .05, .30), 1.30); ge = licht('AREA', (-.6, -.6, 4.4), 95, (1, .62, .30), 1.1, ziel=(SITZ[0], SITZ[1], 4.5)); licht('AREA', (2.5, -2.5, 8.0), 60, (.45, .60, 1), 2.5, ziel=(1.5, WAND_Y, 5)); ka['gustav'].location = (3.9, 2.0, 0); ka['ml'].data.energy = 300
    def hell(x, t): ka['leuchte'](x, t); ge.data.energy = 95 * x * (1 + .06 * S(t * 11))
    return ka, n, sch, hell


@szene(147)
def s147(z):
    ka, n, sch, hell = schluss(z); a = z.bei('mein') - .1

    def pose(t):
        hell(1, t); ka['schlaf'](t); x = misch(.32, 1, weich(t, .0, a * .62)) + .03 * feder(t, a * .55, 1.); sitzt_im_bett(n, t, x); [greif(n, v, (q, 2.6, 2.55), x=weich(x, .6, 1)) for v, q in (('R', -3.95), ('L', -1.85))]; schau(n, (1.55, WAND_Y, 5.6), weich(t, a * .5, a * .8)); n.mimik('schock' if t > a * .76 else bl(n, t), 'o' if t > a * .76 else 'strich'); sch.pose(t, zopf=0, schwung=0, deckung=.92 + .03 * S(t * 13))
    z.cam(0, (.9, -1.1, 5.0), (-2.85, 3.9, 4.35), (.5, -.6, 4.95), (-2.85, 3.9, 4.45), linse=32, blende=1.0)
    z.cam(a, (-2.35, 5.2, 6.0), (.45, -7.5, 4.3), (-1.75, 2.6, 5.8), (1.0, -7.5, 4.6), linse=27)
    return pose


@szene(148)
def s148(z):
    ka, n, sch, hell = schluss(z); a = z.sprich + .05; tr = Traenen(n, 1)

    def pose(t):
        hell(1, t); ka['schlaf'](t); sitzt_im_bett(n, t); greif(n, 'R', (-3.95, 2.6, 2.55)); greif(n, 'L', (-1.85, 2.6, 2.55)); schau(n, (1.55, WAND_Y, 5.6), 1); n.mimik('offen', 'o' if t < a + .3 else 'laecheln'); tr.pose(t + .2, 1 if t > a else 0, .5); [setattr(o, 'scale', o.scale * .62) for o, _, _ in tr.t]; x = weich(t, .06, .50); sch.pose(t, zopf=x, schwung=.9 * S((t - .05) * 9) * math.exp(-max(0, t - .3) * 2.5) * x, neigen=.10 * weich(t, .5, 1.0))
    z.cam(0, (.1, 1.8, 5.6), (1.45, -7.5, 5.25), (.35, .7, 5.7), (1.5, -7.5, 5.6), linse=34)
    z.cam(a, (-1.15, .45, 4.9), (-2.85, 3.7, 4.6), (-1.35, .85, 4.85), (-2.85, 3.7, 4.62), linse=42, blende=.6)
    return pose


@szene(149)
def s149(z):
    ka, n, sch, hell = schluss(z); fx, fy, fz = FENSTER; st = E.nachthaut('NachtDraussen', dichte=34, hell=13, nebel=(.034, .060, .25), rand=0); ka['lochwand']('Sternwand', -60, 60, -34, 46, 5.98, [st]); licht('POINT', (fx - 1.4, 8.6, fz + 2.2), 40, (.55, .72, 1), .6)

    def pose(t):
        tk = .10 * z.d; h = E.idas_zeichen(t, .20 * z.d, tk); ende = weich(t, .20 * z.d + 5.2 * tk, .20 * z.d + 5.8 * tk); hell(max(.50, h, ende) if t > .16 * z.d else 1, t); ka['schlaf'](t); sitzt_im_bett(n, t); greif(n, 'R', (-3.95, 2.6, 2.55)); greif(n, 'L', (-1.85, 2.6, 2.55)); schau(n, (1.55, WAND_Y, 5.6), 1); n.mimik('froh', 'laecheln'); w = raus(t, .05, .45); sch.pose(t, zopf=1, winken=w, schwung=S(t * 13) * w, neigen=.10 + .03 * S(t * 2))
    def bahn(x, t): e = weich(x, .16, 1); return (misch(-1.6, -4.95, e), misch(2.4, 9.6, e), misch(5.8, 6.65, e)), (misch(1.9, -1.60, weich(x, .34, 1)), misch(-7.5, 3.0, weich(x, .34, 1)), misch(5.0, 6.45, e)), 0.
    z.cam(0, 0, 0, linse=30, bahn=bahn)
    return pose
