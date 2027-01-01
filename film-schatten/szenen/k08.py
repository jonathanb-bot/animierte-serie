"""Kapitel 8: Das Licht. Dazu Satz 126 (dieselbe Mine noch einmal)."""
import bmesh
from engine.basis import _fertig
from szenen.werkzeug import *
from szenen.k07 import kino_voll, oben_am_projektor, im_sessel

MINE = (1500, 0, 0)


# ------------------------------------------------------------ Bausteine
def scheinmat(name, farbe, st, r=1.0, hart=2.0, deckung=False):
    """Leuchtscheibe, hell in der Mitte und weich auslaufend (Abstand vom Ursprung des Objekts). Gibt (Material, setze) zurück."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; nt.nodes.clear()
    aus = N('ShaderNodeOutputMaterial'); tc = N('ShaderNodeTexCoord'); ln = N('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L(tc.outputs['Object'], ln.inputs[0]); mr = N('ShaderNodeMapRange'); mr.inputs[1].default_value = r; mr.inputs[2].default_value = 0; L(ln.outputs['Value'], mr.inputs[0]); p = N('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = hart; L(mr.outputs[0], p.inputs[0]); v = N('ShaderNodeValue'); v.outputs[0].default_value = st; mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L(p.outputs[0], mu.inputs[0]); L(v.outputs[0], mu.inputs[1]); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (*farbe, 1); L(mu.outputs[0], em.inputs[1])
    if deckung: L(em.outputs[0], aus.inputs[0])
    else: tr = N('ShaderNodeBsdfTransparent'); ad = N('ShaderNodeAddShader'); L(em.outputs[0], ad.inputs[0]); L(tr.outputs[0], ad.inputs[1]); L(ad.outputs[0], aus.inputs[0])
    return m, lambda x: setattr(v.outputs[0], 'default_value', st * float(x))


def ellipse(x, z, rx, rz, n=28, w=0.): return [(x + C(2 * pi * i / n) * rx * C(w) - S(2 * pi * i / n) * rz * S(w), z + C(2 * pi * i / n) * rx * S(w) + S(2 * pi * i / n) * rz * C(w)) for i in range(n)]


def zopfmaedchen(eltern, m):
    """Schattenriss eines Mädchens mit zwei Zöpfen, ca. 4 hoch, in der XZ-Ebene. Gibt die beiden Zöpfe zum Schwingen zurück."""
    def f(p, e=eltern, y=0.): o = flaeche('ZM', p, .01, eltern=e, ort=(0, y, 0), mats=[m]); o.visible_shadow = False; return o
    f(ellipse(0, 1.0, .74, .80)); f([(-.20, .5), (.20, .5), (.22, -.1), (.85, -.35), (1.05, -.8), (.92, -1.7), (1.9, -4.2), (-1.9, -4.2), (-.92, -1.7), (-1.05, -.8), (-.85, -.35), (-.22, -.1)]); z = []
    for s in (-1, 1):
        e = leer('Zopf', eltern, (s * .62, 0, .95)); z.append(e)
        for i, (x, q, r) in enumerate(((.20, .02, .24), (.42, -.22, .25), (.56, -.52, .24), (.62, -.83, .21), (.62, -1.10, .16))): f(ellipse(s * x, q, r, r * 1.15, 18, s * .4), e)
        f([(s * .46, -1.18), (s * .78, -1.18), (s * .86, -1.72), (s * .62, -1.58), (s * .40, -1.74)], e); f([(s * .02, .10), (s * .30, .34), (s * .26, -.22)], e)
    return z


class Lampenherz:
    """Das Innere der großen Lampe: Messingringe, Glasringe, der Glaskolben und darin das Glühwürmchen. Kamera kommt von -Y, der Kolben steht bei (x0, 0, 0)."""

    def __init__(s, x0=600., riss=False, licht_st=70):
        s.o = Vector((x0, 0, 0)); B = messing(); DK = mat('HerzDunkel', (.030, .020, .016), rau=.35, metall=.8)
        with Ort((x0, 0, 0)):
            s.gl = []
            for i in range(7):
                y = -19 + i * 2.55; r = 4.9 - i * .33; ring('HR', r, .30, n=72, ort=(0, y, 0), mats=[B]); ring('HRd', r - .36, .07, n=72, ort=(0, y - .22, 0), mats=[DK]); m, st = leuchtregler('HGl%d' % i, (1, misch(.50, .72, i / 6), misch(.16, .42, i / 6)), .35 + .13 * i); ring('HG', r + .62, .24, n=72, ort=(0, y + 1.25, 0), mats=[m]); s.gl.append((st, .35 + .13 * i))
                for k in range(12): w = k * pi / 6 + i * .26; kugel('HN', .10, ort=(C(w) * r, y - .28, S(w) * r), n=10, mats=[B])
            walze('HMantel', 6.2, 26, n=72, achse='Y', ort=(0, -8, 0), mats=[DK]).visible_shadow = False
            # Hohlspiegel hinter dem Kolben
            rohr_ = bmesh.new(); G = []
            for j in range(15):
                q = j / 14; r = .02 + 6.0 * q; G.append([rohr_.verts.new((C(2 * pi * i / 72) * r, 4.4 - 2.6 * q * q, S(2 * pi * i / 72) * r)) for i in range(72)])
            for j in range(14):
                for i in range(72): rohr_.faces.new((G[j][i], G[j][(i + 1) % 72], G[j + 1][(i + 1) % 72], G[j + 1][i]))
            objekt('HSpiegel', _fertig(rohr_, 'HSpiegel'), mats=[mat('SpiegelMessing', (.80, .44, .13), rau=.42, metall=.85)])
            m, s.schein = scheinmat('SpiegelSchein', (1, .42, .09), .30, 6.4, 1.0); walze('HSchein', 5.0, .01, n=64, achse='Y', ort=(0, 2.05, 0), mats=[m]).visible_shadow = False
            s.riss = None
            if riss: s.riss = leer('Riss', ort=(0, 1.85, 0)); s.zoepfe = zopfmaedchen(s.riss, leuchtmat('RissDunkel', (.030, .009, .003), 1, .93))
            # Glaskolben mit Sockel
            k = s.kolben = kugel('Kolben', 1.75, n=56, skal=(1, 1, 1.12), mats=[glas('KolbenGlas', (1, .97, .92), .22, .02)]); k.visible_shadow = False
            walze('KSock', .95, .75, r2=.75, rund=.06, n=40, ort=(0, 0, -2.15), mats=[B]); walze('KSock2', .62, 1.4, n=32, ort=(0, 0, -3.1), mats=[DK]); [ring('KGew', .66, .07, n=32, ort=(0, 0, -2.75 - i * .24), dreh=(pi / 2, 0, 0), mats=[B]) for i in range(4)]; walze('KKap', .26, .5, r2=.12, n=24, ort=(0, 0, 2.12), mats=[B])
            for x in (-1, 1): rohr('KArm', [(x * .45, 0, -2.0), (x * 2.35, .25, -1.7), (x * 2.55, .3, 0), (x * 1.9, .25, 1.9), (0, 0, 2.25)], .07, mats=[B])
        for o in bpy.context.scene.objects:
            if o.name.startswith('HMantel'):   # nur die Röhre, ohne Deckel
                bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if len(f.verts) > 8], context='FACES'); bm.to_mesh(o.data); bm.free()
        s.w = Gluehwurm(2.7, licht_st); licht('AREA', (x0 - 4, -17, 4), 240, (.42, .62, 1), 3, ziel=(x0, -6, 0)); s.w.wurzel.rotation_euler = (0, 0, 0)

    def pose(s, t, hell=1.0, stoss=.85, kruemm=0.):
        """Das Würmchen fliegt hin und her und stößt alle stoss Sekunden ans Glas."""
        q = t / stoss; i = math.floor(q); u = q - i; A = [Vector((1.18, -.45, .30)), Vector((-1.12, -.55, -.35)), Vector((.55, -.70, .95)), Vector((-.75, -.6, .85)), Vector((.95, -.6, -.75))]; a, b = A[i % 5], A[(i + 1) % 5]; e = u * u * (3 - 2 * u); p = a.lerp(b, e) + Vector((0, 0, .18 * S(pi * u))); p = p * (1 - .75 * kruemm); d = b - a; sch = math.exp(-9 * u)
        fl = hell * (1 + .5 * sch + .06 * S(t * 23)); v = s.w.pose(t, fl, .05); s.w.setze(1.7 * fl); s.w.wurzel.location = s.o + p + v * (1 - kruemm); s.w.wurzel.rotation_euler = (.35 * S(t * 3) + 1.1 * kruemm, .25 * S(t * 31) * kruemm, (1 if d.x > 0 else -1) * 1.15); g = 2.7 * (1 - .25 * kruemm); s.w.wurzel.scale = (g, g * (1 - .30 * kruemm), g); s.schein(hell * (.9 + .1 * S(t * 17)))
        for st, x in s.gl: st(x * (.55 + .45 * hell))
        if s.riss: s.riss.location = (s.o.x + 3.75 - p.x * .22, 1.9, -p.z * .18 + .35); s.riss.scale = (1.25 + .04 * S(t * 5),) * 3; [setattr(z, 'rotation_euler', (0, x * (.10 + .10 * S(t * 2.6 + x)), 0)) for z, x in zip(s.zoepfe, (1, -1))]
        return s.o + p


def felsbrocken(g, rnd, M, ort=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=g); w = Vector((rnd.uniform(0, 99), rnd.uniform(0, 99), 0))
    for v in bm.verts: v.co = v.co * (1 + .42 * noise.noise(v.co / g * 1.1 + w)) ; v.co.z *= .8
    return objekt('FB', _fertig(bm, 'FB', False), ort=ort, mats=[M])


class Mine:
    """Eingestürztes Bergwerk. Stollen entlang Y, Mitte bei MINE, Blickseite -Y. Kratzwand rechts bei x = +4,2."""

    def __init__(s, x0=MINE[0], verschuettet=False):
        s.x = x0; s.o = Vector((x0, 0, 0)); F = s.fels = mat('MineFels', (.105, .078, .062), rau=.95, korn=.9, korngroesse=1.3, fleck=.5); H = K.holz('MineHolz', (.050, .026, .012), (.135, .072, .032), rau=.8); E_ = eisen(); rnd = random.Random(12); nu, nv = 54, 30; s.sw = Schalter(False); s.sw.__enter__()
        with Ort((x0, 0, 0)):
            bm = bmesh.new(); G = []
            for i in range(nu + 1):
                y = -19 + 38 * i / nu; z_ = []
                for j in range(nv + 1):
                    w = pi * j / nv; x, q = -C(w) * 5.2, S(w) ** .62 * 8.1; n = noise.noise(Vector((x * .33, y * .33, q * .33))) * 1.5 + noise.noise(Vector((x * .9, y * .9, q * .9))) * .55; f = 1 + n * .15; z_.append(bm.verts.new((x * f, y, -.1 if j in (0, nv) else q * f)))
                G.append(z_)
            for i in range(nu):
                for j in range(nv): bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]))
            objekt('MStollen', _fertig(bm, 'MStollen', False), mats=[F]); bm = bmesh.new(); g = [[bm.verts.new((x * .42 - 6.3, y * .6 - 19, .16 * noise.noise(Vector((x * .3, y * .4, 3))))) for y in range(64)] for x in range(31)]
            for i in range(30):
                for j in range(63): bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]))
            objekt('MBoden', _fertig(bm, 'MBoden', False), mats=[F]); s.rahmen = []
            for y in (-8.5, -1.6, 5.2, 12):
                e = leer('MRahmen', ort=(0, y, 0)); s.rahmen.append(e); [kasten('MPf', (.62, .62, 7.3), .08, eltern=e, ort=(x, 0, 3.6), dreh=(0, x * .012, rnd.uniform(-.1, .1)), mats=[H]) for x in (-3.95, 3.95)]; kasten('MBalk', (9.6, .74, .74), .08, eltern=e, ort=(0, 0, 7.35), dreh=(0, rnd.uniform(-.03, .03), 0), mats=[H]); [kasten('MStr', (.4, .42, 2.3), .05, eltern=e, ort=(x * .80, 0, 6.35), dreh=(0, -.78 * (1 if x > 0 else -1), 0), mats=[H]) for x in (-3.95, 3.95)]
            for x in (-1.05, 1.05): kasten('MSch', (.14, 38, .20), .02, ort=(x - 1.2, 0, .22), mats=[E_])
            for i in range(22): kasten('MSw', (3.2, .5, .16), .04, ort=(-1.2, -18 + i * 1.7, .10), dreh=(0, 0, rnd.uniform(-.06, .06)), mats=[H])
            for i in range(34): a = rnd.choice((-1, 1)); felsbrocken(rnd.uniform(.16, .55), rnd, F, (a * rnd.uniform(2.9, 4.6), rnd.uniform(-10, 12), .12))
            s.schutt = []
            for i in range(46): w = rnd.random(); q = felsbrocken(rnd.uniform(.5, 1.5), rnd, F, (rnd.uniform(-4.4, 4.4), 5.6 + rnd.uniform(0, 3.4) + w * 1.2, w * 7.2 * rnd.uniform(.5, 1))); s.schutt.append(q)
        with Ort((x0, 0, 0)): kasten('MEnde', (30, .4, 30), 0, ort=(0, 19.3, 6), mats=[mat('MSchwarz', (.002, .002, .004), rau=1, dunst=False)])
        if not verschuettet:
            for q in s.schutt: q.hide_render = True

    def fertig(s): s.sw.__exit__()

    def zu(s, an):
        for q in s.schutt: q.hide_render = not an


def maedchen():
    """Frau Sonntag mit sieben: gelbes Kleid, brauner Dutt."""
    f = Figur('SonntagKlein', 'sonntag', haar=('dutt', (.17, .070, .026)), saat=7, haut=(1.0, .66, .50)); f.wurzel.scale = (.70,) * 3; return f


def nachtkind():
    """Die Nacht, so klein wie sie selbst, damit sie sich nicht fürchtet."""
    f = Figur('NachtKind', 'pyjama', mantel=((.1, .2, .4), (.8, .9, 1), (.9, .4, .1))); f.wurzel.scale = (.76,) * 3; f.unsichtbar_fuer_schatten(); f.faerben(E.nachthaut('NachtKindHaut', hell=17, nebel=(.022, .040, .17), rand=1.0)); f.nachtaugen = []; m = leuchtmat('NachtAuge', (.82, .93, 1), 11)
    for x in (-.235, .235): f.nachtaugen.append(kugel('NA', .095, eltern=f.kopf, ort=(x, -.60, .70), skal=(.85, .5, 1.4), n=16, mats=[m]))
    return f


def staubwolken(orte, farbe, saat=2):
    """Weiche Staubballen, zur Kamera in -Y gedreht. pose(t, a) lässt sie ab Sekunde a aufquellen."""
    rnd = random.Random(saat); L_ = []
    for i, (p, g) in enumerate(orte):
        m, st = schleier('MStaub%d' % i, farbe, rand=.42); o = flaeche('MSt', [(-1.3, -1.3), (1.3, -1.3), (1.3, 1.3), (-1.3, 1.3)], 0, ort=p, mats=[m]); o.visible_shadow = False; L_.append((o, st, Vector(p), g, rnd.uniform(0, .35), rnd.uniform(-.5, .5)))

    def pose(t, a, k=.75):
        for o, st, p, g, v, w in L_: u = max(0, t - a - v); x = raus(u, 0, 1.6); o.hide_render = u <= 0; st(k * min(1, u * 5) * (1 - .35 * weich(u, .8, 2.2))); q = g * (.35 + .9 * x); o.scale = (q, q, q); o.location = p + Vector((w * u, 0, .5 * u)); o.rotation_euler = (0, w * u, 0)
    return pose


def kratzer(ort, eltern=None, gr=1.0):
    """Neun Striche, einer für jeden Tag: vier und einer quer, dann noch vier. Liegt in der XZ-Ebene, Blick von -Y."""
    M = mat('Kratzer', (.78, .70, .58), rau=1, korn=.5, korngroesse=30, leucht=.10); rnd = random.Random(4); e = leer('Kratz', eltern, ort); e.scale = (gr,) * 3; L_ = []
    P_ = [((i * .36, rnd.uniform(-.06, .06)), (i * .36 + rnd.uniform(-.07, .07), 1.25 + rnd.uniform(-.1, .1))) for i in range(4)] + [((-.22, .28), (1.36, 1.02))] + [((1.85 + i * .36, rnd.uniform(-.06, .06)), (1.85 + i * .36 + rnd.uniform(-.07, .07), 1.25 + rnd.uniform(-.1, .1))) for i in range(4)]
    for (x0, z0), (x1, z1) in P_:
        o = leer('KrE', e, (x1, 0, z1)); rohr('Kr', [(0, 0, 0), ((x0 - x1) * .5 + rnd.uniform(-.03, .03), 0, (z0 - z1) * .5), (x0 - x1, 0, z0 - z1)], .024, eltern=o, mats=[M]); L_.append((o, Vector((x1, 0, z1)), Vector((x0 - x1, 0, z0 - z1))))
    return e, L_


def auf_dem_steg(x=0.0, projektor=1.0, kind=False, **kw):
    """Kino, Steg und Frau Sonntag vor der großen Lampe, dazu weiches Licht von vorn auf ihr Gesicht."""
    k = D.kino(.9, projektor, .9) if not kind else kino_voll(leinwand=.9, projektor=projektor, licht_=.9, tiere=False, **kw); s, so = oben_am_projektor(k, x)
    k['vorn'] = licht('AREA', (x - 3.2, 22.5, 16.5), 420, (1, .84, .66), 3, ziel=(x, 30.4, 14)); return k, s, so


# ------------------------------------------------------------ Szenen
@szene(96)
def s96(z):
    a = z.s[1]; k, s, so = auf_dem_steg(3.2, .55, kind=True, ohne=((8, 7),)); n = nilo(); NP = (-2.0, 22.8, 8.05); grund(n, ort=NP, drehung=pi); h = Lampenherz(); licht('AREA', (-7, 17, 13), 260, (.46, .64, 1), 3, ziel=(NP[0], NP[1], 12)); st = K.staub((0, 27, 15), (20, 12, 14), 200, r=.035, st=2.2)

    def pose(t):
        k['pose'](t); lebe(n, t, wind=.18, **P['locker']); schau(n, (0, 34, 18), .9); lebe(s, t, **P['locker']); schau(s, (NP[0], NP[1], 12.4), .8); s.mimik('froh', 'laecheln'); h.pose(t, 1.0, .62); st.location = (.2 * S(t * .5), 0, .15 * t)
    z.cam(0, (.1, 14.6, 9.6), (.9, 33, 14.6), (.3, 17.4, 10.3), (.9, 33, 15.4), linse=24)
    b = z.bei('flog') - .12
    z.cam(a, 0, 0, linse=27, bahn=lambda x, t: ((600 + .9 * (1 - x) * S(x * 3 + 1), -24.5 + 16.5 * (.55 * x + .45 * weich(x)), .7 * (1 - x)), (600, 0, 0), .5 * (1 - weich(x))), kurve='lin')
    z.cam(b, (600 - 2.6, -6.6, .9), (600, 0, .05), (600 - 1.9, -5.9, .6), (600, 0, .05), linse=33)
    return pose


@szene(97)
def s97(z):
    a = z.bei('war meine') - .12; b = z.sprich + .02; k = D.kueste('hell'); T = k['turm']; h1 = T['e'].location.z + T['z']; dr = T['dreh']; [K.strahl('Schlaf%d' % i, (0, -16, h1), (300 * C(w), -16 + 300 * S(w), h1 - 52), 2.2, 30, (1, .84, .55), .26) for i, w in enumerate((.42, -.30, 2.5))]; h = Lampenherz(3000, riss=True); so = [o for o in bpy.context.scene.objects if o.type == 'LIGHT' and o.data.type == 'SUN']; e0 = [o.data.energy for o in so]
    with Ort((4000, 0, 0)):
        kasten('Hint', (60, .5, 40), 0, ort=(0, 16, 6), mats=[mat('KinoWand', (.085, .018, .024), rau=.9, korn=.3, korngroesse=3, fleck=.2)]); [kugel('Hl', .55, ort=(x, 14.5, q), n=16, mats=[leuchtmat('BokehL', (1, .30, .10), 1.5)]) for x, q in ((-7.5, 6.3), (-3.4, 7.6), (3.9, 6.6), (8.2, 7.4))]; n = nilo(); m = Maus(.62)
        licht('AREA', (2.6, -7, 6.2), 105, (1, .78, .46), 1.6, ziel=(0, 0, 4.5)); licht('AREA', (-5, 1, 6), 260, (.44, .62, 1), 2.4, ziel=(0, 0, 4.4)); licht('AREA', (5, 4, 7), 300, (1, .52, .26), 2, ziel=(0, 0, 4.6))
    q0 = z.bei('seit') - .05; BX = Vector((5000, 0, 0))
    with Ort(BX):
        kasten('SB', (18, 18, .3), 0, ort=(0, 0, -.15), mats=[K.holz('Dielen', (.045, .022, .012), (.10, .050, .024), rau=.35, richtung=(2.2, .25, 2))]); W_ = K.stein('SteinGang', (.030, .064, .092), (.044, .088, .122)); kasten('SW', (18, .5, 10), 0, ort=(0, 5, 5), mats=[W_]); kasten('SW', (.5, 18, 10), 0, ort=(-6.5, 0, 5), mats=[W_]); be = bett((0, 1, 0), (.42, .12, .07)); be[2].location.z = 2.35; be[2].scale.z = 2.2; K.bullauge((3.9, 4.7, 5.4), 1.4, 0, hell=1.6, farbe=(1, .72, .44)); licht('AREA', (-4, -3, 7), 520, (.50, .62, 1), 3, ziel=(0, 2, 2)); schl = licht('SPOT', (4.5, 1.0, 8.5), 0, (1, .80, .50), .4, ziel=(0, 3, 2), kegel=.5); schl.data.spot_blend = .8
    sf = Figur('Schlaef', 'pyjama', mantel=((.10, .24, .48), (.80, .90, 1), (.9, .42, .08)), haar=('bob', (.45, .20, .06)), haut=(1, .66, .48), saat=77); sf.wurzel.scale = (.80,) * 3
    N0 = (4000, 0, 0); grund(n, ort=N0, drehung=0); m.wurzel.parent = n.rumpf; m.wurzel.location = (1.40, -.10, 2.0); gl = [kugel('GlanzA', .036, eltern=n.kopf, n=12, mats=[leuchtmat('AugPunkt', (1, .50, .12), 4)]) for _ in range(2)]; T_ = Traenen(n, 1)

    def pose(t):
        dr.rotation_euler = (0, 0, t * .42); sf.pose(ort=(5000, -.55, 2.15), drehung=0, armR=(0, .04, .2), armL=(0, -.04, -.2), ellR=.1, ellL=.1); sf.wurzel.rotation_euler = (-pi / 2 + .16, 0, 0); sf.mimik('zu', 'laecheln'); sf.kopf.rotation_euler = (0, 0, -.22); sf.atmen(t, 2.5); u = t - q0; schl.data.energy = 2600; schl.rotation_euler = (Vector((5000 + misch(-5.5, 5.5, u / max(.5, a - q0)), 3.0, 2)) - schl.location).to_track_quat('-Z', 'Y').to_euler(); w = 1 if t < q0 else .35 if t < a else .12; welt(w); [setattr(o.data, 'energy', e * (1 if t < q0 else 0)) for o, e in zip(so, e0)]
        h.pose(t, 1.0, .8); lebe(n, t, **P['locker']); n.kopf.rotation_euler = (-.10, .03, .06); n.mimik('offen', 'strich' if t < b + .25 else 'traurig'); m.pose(t, 0, .7, kopf=(-.2, 0, .5))
        for o, x in zip(gl, (-.235, .235)): o.location = (x + .035 + .02 * S(t * 2.3), -.645, .775 + .015 * S(t * 3.1))
        T_.pose(t, weich(t, b + .2, b + .6))
    z.cam(0, (212, -100, 24), (52, 0, 60), (182, -86, 32), (46, 0, 66), linse=27)
    z.cam(q0, (5001.9, -1.9, 5.9), (5000, 2.7, 2.5), (5001.3, -1.0, 5.5), (5000, 2.8, 2.6), linse=34, blende=1.2)
    z.cam(a, (3000 - 1.9, -10.2, .3), (3000 + 1.3, 0, .05), (3000 - 2.1, -9.0, .2), (3000 + 1.5, 0, .1), linse=30, kurve='weich')
    z.cam(b, (4000.35, -4.0, 4.85), (4000, 0, 4.70), (4000.2, -3.0, 4.8), (4000, 0, 4.72), linse=42, blende=.5)
    return pose


@szene(98)
def s98(z):
    a, b, c = z.s[1] - .05, z.s[2] - .05, z.s[3] - .05; k, s, so = auf_dem_steg(1.0, .34); M = Mine(); g = maedchen(); O_ = M.o; la = GrosseLaterne((0, 0, 0), .42, licht_st=110); W = M.x; rnd = random.Random(8); k0 = a + .25
    licht('AREA', (W - 1.5, -13, 5.5), 800, (1, .66, .36), 3, ziel=(W, 0, 3)); licht('POINT', (W + 2.4, 1.0, 5.5), 420, (1, .60, .30), .6); licht('AREA', (W, 15, 5), 1500, (.40, .58, 1), 4, ziel=(W, 0, 3)); br = [(felsbrocken(rnd.uniform(.55, 1.5), rnd, M.fels), Vector((W + rnd.uniform(-4, 4), rnd.uniform(-.6, 5.5), 8.6)), rnd.uniform(0, .42), rnd.uniform(-4, 4)) for _ in range(34)]; kl = E.Teilchen((W, 3.0, 8.0), 60, k0, 5, 'brocken', groesse=.16, richtung=(0, -.5, -.6), streu=.9, saat=5, mats=[M.fels], dauer=3); wo = staubwolken([((W + x, y, q), r) for x, y, q, r in ((-2.5, 2.6, 2, 2.6), (2.6, 2.3, 1.8, 2.6), (0, 3.6, 4.5, 3.4), (-3, 3.4, 6.5, 2.6), (3, 3.2, 6.4, 2.6), (0, 2.0, 1.0, 2.4))], (.20, .145, .105))
    KX = Vector((W + 60, 0, 0))                                               # Kratzwand als eigenes Stück Fels
    with Ort(KX):
        bm = bmesh.new(); G = [[bm.verts.new((x * .16 - 4, .22 * noise.noise(Vector((x * .11, q * .11, 1))) + .10 * noise.noise(Vector((x * .35, q * .35, 7))), q * .16 - .5)) for q in range(50)] for x in range(54)]
        for i in range(53):
            for j in range(49): bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]))
        objekt('KWand', _fertig(bm, 'KWand', False), mats=[M.fels]); e, L_ = kratzer((-1.5, -.27, 2.05), gr=.95); e.scale.y = .3
    g2 = maedchen(); G2 = KX + Vector((2.35, -1.25, 0)); kw = licht('POINT', tuple(KX + Vector((-1.2, -2.0, .9))), 120, (1, .60, .26), .2); licht('AREA', tuple(KX + Vector((3.2, -5.5, 4.2))), 130, (1, .72, .44), 1.5, ziel=tuple(KX + Vector((1.8, -1, 2.6)))); kw2 = licht('AREA', tuple(KX + Vector((-4, -3, 5))), 60, (.42, .60, 1), 2, ziel=tuple(KX + Vector((0, 0, 2)))); M.fertig(); aug = []
    with Ort((W + 200, 0, 0)):
        for x in (-.33, .33): e_ = leer('DA', ort=(x, 0, 2.0)); kugel('DAw', .20, eltern=e_, skal=(.85, .5, 1.25), n=24, mats=[leuchtmat('DunkelAuge', (.86, .92, 1), 1.5)]); p = kugel('DAp', .105, eltern=e_, ort=(0, -.07, 0), skal=(1, .5, 1.25), n=20, mats=[mat('DunkelPup', (.002, .002, .004), rau=1, dunst=False)]); kugel('DAg', .03, eltern=e_, ort=(.045, -.125, .07), n=8, mats=[leuchtmat('DunkelGl', (1, 1, 1), 5)]); aug.append((e_, p))
        kasten('DunkelW', (40, .2, 30), 0, ort=(0, 6, 0), mats=[leuchtmat('DunkelWand', (.0006, .0009, .002), 1)])

    def pose(t):
        lebe(s, t, **P['locker']); greif(s, 'R', rel(so, 0, -.35, -1.25, 2.85)); greif(s, 'L', rel(so, 0, .35, -1.25, 2.80)); schau(s, (-.5, 23, 12.6), .7); s.mimik(bl(s, t, 'offen'), spr(s, t, .03, z.bei('sagte') - .12, 'laecheln', 'o')); welt(1 if t < a else .5 if t < c else 0)
        u = t - k0; x = weich(t, k0 - .1, k0 + .15); grund(g, ort=(W - .3, -2.6 - 1.2 * weich(u, 0, .6), 0), drehung=pi * (1 - x) + .25 * x); lebe(g, t, wind=1.1 * x * math.exp(-max(0, u) * .8), **(P['locker'] if x < .5 else P['laden'])); hp = rel(g.grund['ort'], g.grund['drehung'], 1.1, -.9, 2.5); greif(g, 'L', hp); q = handort(g, 'L'); la.wurzel.location = (q.x, q.y, q.z - 1.28); la.glut(.9 + .2 * S(t * 19), t); g.mimik('schock' if x > .5 else 'offen', 'schrei' if x > .5 else 'strich')
        if x > .5: greif(g, 'R', rel(g.grund['ort'], g.grund['drehung'], -.55, -.35, 4.0)); schau(g, (W, -12, 5), .6)
        for o, p, d, w in br: v = max(0, u - d); q = p.z - 15 * v * v; o.hide_render = v <= 0 or t >= b; o.location = (p.x, p.y - .8 * v, max(.35, q)); o.rotation_euler = (w * min(v, .75), w * .6 * min(v, .75), 0)
        kl.pose(t); wo(t, k0 + .12); r = M.rahmen[2]; r.rotation_euler = (.35 * raus(u, 0, .5), .16 * raus(u, .05, .5), 0); r.location.z = -1.1 * raus(u, .1, .55)
        y = weich(t, b + .45, b + 1.15); grund(g2, ort=G2, drehung=-pi * .40); lebe(g2, t, **P['locker']); o, ob, rv = L_[8]; [setattr(l_[0], 'scale', (1, 1, 1)) for l_ in L_[:8]]; o.scale = (max(.001, y),) * 3; sp = KX + Vector((-1.5, -.27, 2.05)) + (ob + rv * y) * .95; greif(g2, 'R', sp + Vector((.10, -.28, -.05))); schau(g2, sp, .9); g2.mimik(bl(g2, t, 'offen'), 'traurig'); f = .75 + .2 * S(t * 13) + .1 * S(t * 31); kw.data.energy = 120 * f * (1 - .5 * weich(t, b + 1.2, c))
        zu_ = 1 if (t - c) % .9 > .55 and (t - c) % .9 < .66 else 0
        for e_, p in aug: e_.scale = (1, 1, .06 if zu_ else 1); p.location.x = .05 * (S((t - c) * 5))
    z.cam(0, rel(so, 0, 1.3, -6.2, 4.0), rel(so, 0, 0, 0, 4.35), rel(so, 0, .9, -5.2, 4.05), rel(so, 0, 0, 0, 4.45), linse=35, blende=.8)
    z.cam(a, 0, 0, linse=24, bahn=erschuettert((W + 1.3, -12.6, 2.1), (W - .1, 0, 3.4), (W + 1.0, -11.2, 2.0), (W - .1, 0, 3.3), k0, .45))
    z.cam(b, tuple(KX + Vector((-1.9, -6.0, 2.7))), tuple(KX + Vector((.45, 0, 2.55))), tuple(KX + Vector((-1.4, -5.0, 2.7))), tuple(KX + Vector((.55, 0, 2.6))), linse=31, blende=1.6)
    z.cam(c, (W + 200, -6.5, 2.0), (W + 200, 0, 1.95), (W + 200, -5.6, 2.0), (W + 200, 0, 1.95), linse=42)
    return pose


def haendchen(M, licht_st=1.0):
    """Das Mädchen sitzt am Boden der Mine, neben ihr die Nacht. Gibt (Mädchen, Nacht, pose(t, x)) zurück, x = wie weit die Nacht ihre Hand schon hält."""
    g, n = maedchen(), nachtkind(); W = M.x; A = (W - 1.12, .3, 0); B_ = (W + 1.30, .35, 0); grund(g, ort=A, drehung=.10, **P['boden']); grund(n, ort=B_, drehung=-.10, **P['boden']); HP = Vector((W - .02, -.72, .86)); st = felsbrocken(.62, random.Random(3), M.fels, (W + .03, -.78, .22)); st.scale = (1.15, .95, 1.0)

    def pose(t, x=1.0, schlaf=False):
        lebe(g, t); lebe(n, t, atem=.6); greif(g, 'L', HP, pol=(.9, .4, .6)); greif(n, 'R', HP + Vector((-.04, -.20, .30 + 1.1 * (1 - x))) + Vector((.9, .1, 0)) * (1 - x), pol=(-.9, .4, .6)); n.hand_offen('R', True)
    return g, n, pose, HP


@szene(99)
def s99(z):
    a, b = z.s[1] - .05, z.s[2] - .05; c = z.bei('gehalten') - .28; k, s, so = auf_dem_steg(1.0, .30); M = Mine(verschuettet=True); W = M.x; g, n, hp, HP = haendchen(M); M.fertig(); l1 = licht('AREA', (W - 2.6, -4.2, 3.4), 0, (.50, .66, 1), 1.0, ziel=tuple(HP)); l2 = licht('AREA', (W + 2.5, 3.6, 5.5), 0, (.36, .54, 1), 2.0, ziel=(W, 0, 2)); l3 = licht('AREA', (W - 4, -7, 5), 0, (.44, .60, 1), 3, ziel=(W, 0, 1.6)); l5 = licht('AREA', (W - 2.5, -6, 3), 0, (1, .80, .62), 1.5, ziel=(W - 1, 0, 2.2)); l4 = licht('POINT', (W + 1.0, -1.2, 2.2), 0, (.45, .62, 1), .5); ss = K.staub((W + .6, -.3, 2.2), (5, 3, 3.6), 90, r=.018, farbe=(.72, .86, 1), st=6, saat=6, name='SternS')
    mu = [kugel('GlM', .032, eltern=g.kopf, ort=(x + .045, -.655, .80), n=10, mats=[leuchtmat('AugGlanzK', (.75, .88, 1), 6)]) for x in (-.235, .235)]

    def pose(t):
        lebe(s, t, **P['locker']); s.kopf.rotation_euler = (.04, .05, -.06); s.mimik('offen', spr(s, t, .03, a - .2, 'strich', 'o')); welt(1 if t < a else .0); x = weich(t, b + .08, b + .50); hp(t, x); w = weich(t, c, c + .4)
        l1.data.energy = 0 if t < b else 70; l2.data.energy = 0 if t < a else (34 if t < b else 40 + 90 * (t >= c)); l3.data.energy = 0 if t < c else 110; l5.data.energy = 0 if t < b else 45; l4.data.energy = 0 if t < b else 9 * x; n.wurzel.location.z = n.grund['ort'][2] - (90 if t < b else 0)
        if t < b: lebe(g, t, rumpf=(.35, 0, 0), kopf=(.45, 0, 0))
        else: schau(g, tuple(HP) if t < c + .55 else kopfort(n), .75 if t < c + .55 else .8); schau(n, kopfort(g), .8)
        g.mimik('offen' if t < c + .2 else bl(g, t), 'traurig' if t < c + .45 else 'laecheln'); ss.location = (0, 0, .15 * t); ss.hide_render = t < b
    z.cam(0, rel(so, 0, .35, -3.5, 4.85), rel(so, 0, 0, 0, 4.68), rel(so, 0, .2, -2.5, 4.8), rel(so, 0, 0, 0, 4.72), linse=44, blende=.45)
    z.cam(a, (W, -13, 2.4), (W, 0, 2.3), (W, -12.6, 2.4), (W, 0, 2.3), linse=30)
    z.cam(b, (W - .9, -4.6, 2.6), (W + .05, -.7, .85), (W - .6, -3.8, 2.2), (W + .05, -.7, .88), linse=42, blende=.7)
    z.cam(c, (W + .5, -8.0, 2.5), (W + .05, 0, 1.95), (W + .3, -7.1, 2.4), (W + .05, 0, 1.95), linse=33, blende=1.6)
    return pose


@szene(100)
def s100(z):
    a, b, c = z.s[1] - .08, z.s[2] - .08, z.s[3] - .12; k, s, so = auf_dem_steg(0.0, .4, kind=True); n = nilo(); NP = (-.6, 22.6, 8.05); grund(n, ort=NP, drehung=pi); T_ = Traenen(s, 2, (.70, .88, 1)); gg = licht('AREA', (NP[0] - 3, 28, 13.5), 300, (1, .82, .58), 2.2, ziel=(NP[0], NP[1], 12)); pr = k['projektor']
    nn = nilo(laterne=False); N0 = (800, 0, 0); grund(nn, ort=N0, drehung=0); la = GrosseLaterne((800.0, -1.62, 1.35), .62, oel=.035, licht_st=34)
    with Ort(N0): kasten('Hint', (60, .5, 40), 0, ort=(0, 15, 8), mats=[mat('KinoWand', (.085, .018, .024), rau=.9, korn=.3, korngroesse=3, fleck=.2)]); [kugel('Hl', .5, ort=(x, 13.5, q), n=16, mats=[leuchtmat('BokehL', (1, .30, .10), 1.5)]) for x, q in ((-6.5, 1.3), (-3.0, 3.6), (4.1, 2.2), (7.4, 4.1))]; licht('AREA', (-4, -6, 6), 330, (1, .80, .54), 2.4, ziel=(0, 0, 2.5)); licht('AREA', (4.5, -2, 5), 150, (.44, .62, 1), 2, ziel=(0, 0, 2.5))

    def pose(t):
        k['pose'](t); x = weich(t, a - .05, a + .55); pr.setze(.34 + .35 * x if t < b else .4, .6)
        if a <= t < b: lebe(s, t, wind=.35, armR=(-.25, 1.35 * x, .1), armL=(-.25, -1.35 * x, -.1), ellR=.12, ellL=.12, rumpf=(-.10 * x, 0, 0), kopf=(-.12 * x, 0, 0)); s.mimik('sterne', spr(s, t, a, b - .2, 'laecheln', 'o'))
        elif t < a: lebe(s, t, **P['locker']); greif(s, 'R', rel(so, 0, -.30, -1.2, 2.9)); greif(s, 'L', rel(so, 0, .30, -1.2, 2.85)); s.kopf.rotation_euler = (.06, .09, .05); s.mimik('froh' if t > .9 else bl(s, t, 'offen'), spr(s, t, .03, a - .25, 'laecheln', 'o'))
        else: lebe(s, t, **P['locker']); greif(s, 'R', rel(so, 0, -1.0, -1.7, 3.15), x=weich(t, b, b + .5)); s.hand_offen('R', True); schau(s, (NP[0], NP[1], 12.4), .9)
        T_.pose(t, 1); lebe(n, t, wind=.15, **P['locker']); schau(n, kopfort(s), .9); n.mimik(bl(n, t, 'offen'), 'strich' if t < b + .8 else 'welle')
        lebe(nn, t, **P['locker']); u = t - c; f = .42 + .16 * S(t * 15) + .10 * S(t * 29); la.glut(f, t); greif(nn, 'R', (799.52, -1.60, 2.86)); la.wurzel.rotation_euler = (0, 0, .22 + .03 * S(t * 2)); la.setze_oel(.035)
    z.cam(0, rel(so, 0, .9, -4.4, 4.7), rel(so, 0, 0, 0, 4.55), rel(so, 0, .55, -3.4, 4.7), rel(so, 0, 0, 0, 4.62), linse=38, blende=.55)
    z.cam(a, (1.5, 24.7, 12.5), (0, 31, 14.5), (.9, 23.7, 12.5), (0, 31, 15.0), linse=23)
    z.cam(b, rel(so, 0, 2.7, 2.7, 5.9), (NP[0] + .9, NP[1], 11.3), rel(so, 0, 2.3, 2.1, 5.8), (NP[0] + .7, NP[1], 11.7), linse=30, blende=1.6)
    z.cam(c, (800.6, -5.9, 2.7), (799.95, -1.6, 2.25), (800.4, -4.8, 2.4), (799.95, -1.6, 2.1), linse=38, blende=.6)
    return pose


@szene(101)
def s101(z):
    a = min(z.bei('umgelegt') + .12, z.d - .80); k, s, so = auf_dem_steg(0.6, .3); HO = Vector((-1.75, 29.85, 9.95)); e = hebel(tuple(HO), 0, 2.3); pr = k['projektor']; h = Lampenherz(600); k0 = a - .42; fu = E.Teilchen(tuple(HO + Vector((0, -.5, 1.6))), 60, k0 + .10, 7, 'funken', (1, .62, .20), 20, .12, (0, -.3, 1), .7, saat=3, dauer=1.0); fl = licht('POINT', tuple(HO + Vector((0, -1.0, 2))), 0, (1, .66, .3), .3); li = licht('AREA', (-5, 23, 14), 260, (1, .82, .60), 2.4, ziel=tuple(HO + Vector((0, 0, 2)))); bo = E.Teilchen((600, -.4, 0), 40, a + .16, 5, 'funken', (1, .80, .45), 22, .10, (0, -.4, .3), 1.0, schwer=2, saat=6, dauer=1.0)

    def pose(t):
        w = misch(-.50 + .14 * weich(t, .1, .5) - .20 * weich(t, k0 - .35, k0 - .05), .50, raus(t, k0, k0 + .13)) + .05 * S((t - k0) * 60) * math.exp(-9 * max(0, t - k0)) * (t > k0); e.rotation_euler = (-w, 0, 0); b = HO + Vector((0, S(w) * 2.3, 1.3 + C(w) * 2.3)); lebe(s, t, wind=.5 * (t > k0), **P['locker'], rumpf=(.10 - .12 * weich(t, k0, k0 + .15), 0, -.28)); greif(s, 'R', b + Vector((.0, .06, .12))); schau(s, tuple(b) if t < k0 else (0, 20, 12), .8); s.mimik('offen' if t < k0 else 'froh', 'strich'); T = max(0, t - k0 - .05); fl.data.energy = 110 * math.exp(-7 * T) * (t > k0 + .05) * (.6 + .4 * S(t * 70)); fu.pose(t); pr.setze(.3 + .3 * weich(t, k0 + .1, a), .7)
        q = weich(t, a + .05, a + .38); h.pose(t, .7 + 1.3 * q, .6, kruemm=q); bo.pose(t)
    z.cam(0, tuple(HO + Vector((-1.9, -5.9, 5.0))), tuple(HO + Vector((.85, .2, 3.75))), tuple(HO + Vector((-1.5, -5.0, 4.8))), tuple(HO + Vector((.8, .2, 3.8))), linse=32, blende=1.3)
    z.cam(a, 0, 0, linse=34, bahn=lambda x, t: (Vector((600.7 - .4 * x, -7.4 + 1.6 * x, .5)) + wackel(t, a + .10, .16), (600, 0, .05), 0))
    return pose


def tuch():
    """Leinwand als weicher Stoff (Gitternetz) mit drei Formen, die von hinten drücken. Gibt setze(name, x) zurück."""
    bm = bmesh.new(); nx, nz = 210, 120; V = [[bm.verts.new((15 - 30 * i / nx, 0, 17 * j / nz - 8.5)) for j in range(nz + 1)] for i in range(nx + 1)]
    for i in range(nx):
        for j in range(nz): bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1]))
    me = _fertig(bm, 'Tuch'); o = objekt('Tuch', me, ort=(0, -34.35, 13)); o.shape_key_add(name='Basis')

    def berg(x, z, mx, mz, h, rx, rz, weit=2.4, w=0.):
        dx, dz = x - mx, z - mz; u, v = dx * C(w) + dz * S(w), -dx * S(w) + dz * C(w); d = math.hypot(u / rx, v / rz); return h * (1 - .18 * d * d if d < 1 else .82 / (1 + (d - 1) * weit) ** 1.25)

    def pfote(x, z, mx, mz, h, k=1., w=0.):
        b = berg(x, z, mx, mz, h * .84, 1.35 * k, 1.15 * k, 3.4)
        for i in range(4): a = w + (i - 1.5) * .42; b = max(b, berg(x, z, mx + S(a) * 1.75 * k, mz + C(a) * 1.75 * k, h * 1.0, .30 * k, .70 * k, 3.6, -a))
        return b

    def kopf(x, z): b = max(berg(x, z, 0, -.6, 4.4, 1.05, .85, 1.1), berg(x, z, 0, 1.5, 2.9, 2.0, 1.3, 1.5), berg(x, z, -2.0, 3.5, 2.5, .35, .9, 2.0, .3), berg(x, z, 2.0, 3.5, 2.5, .35, .9, 2.0, -.3)); b -= .8 * math.exp(-((abs(x) - 1.05) / .42) ** 2 - ((z - 1.35) / .30) ** 2); return b
    F = {'pfoteR': lambda x, z: pfote(x, z, -6.6, .6, 3.6, 1.15, -.25), 'pfoteL': lambda x, z: pfote(x, z, 6.7, 2.0, 3.9, 1.2, .22), 'kopf': kopf, 'atem': lambda x, z: 1.3 * C(x / 30 * pi) * C(z / 17 * pi)}
    for nm, f in F.items():
        kb = o.shape_key_add(name=nm)
        for v, d in zip(me.vertices, kb.data): x, _, q = v.co; r = min(1, (15 - abs(x)) / 2.5, (8.5 - abs(q)) / 2.0); d.co = (x, f(x, q) * weich(r), q)
    at = me.attributes.new('dunkel', 'FLOAT', 'POINT')
    for v, d in zip(me.vertices, at.data): x, _, q = v.co; n = noise.noise(Vector((x * .35, q * .35, 2))) * 2.2 + noise.noise(Vector((x * .9, q * .9, 5))) * .9; d.value = weich(9.6 + n * 1.6 - math.hypot(x * .80, (q - .2) * 1.25), -.5, 3.2)
    m = bpy.data.materials.new('TuchM'); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; nt.nodes.clear(); a = N('ShaderNodeAttribute'); a.attribute_name = 'dunkel'; mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(a.outputs['Fac'], mx.inputs[0]); mx.inputs[6].default_value = (.86, .78, .62, 1); mx.inputs[7].default_value = (.36, .29, .38, 1); p = N('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value = .75; L(mx.outputs[2], p.inputs['Base Color']); p.inputs['Emission Color'].default_value = (1, .90, .72, 1); i_ = N('ShaderNodeMapRange'); i_.inputs[3].default_value = .16; i_.inputs[4].default_value = .008; L(a.outputs['Fac'], i_.inputs[0]); L(i_.outputs[0], p.inputs['Emission Strength']); aus = N('ShaderNodeOutputMaterial'); L(p.outputs[0], aus.inputs[0]); me.materials.append(m)
    return o, lambda nm, x: setattr(me.shape_keys.key_blocks[nm], 'value', float(x))


@szene(102)
def s102(z):
    a = z.s[1] - .15; m = z.bei('alle inein') - .1; k = kino_voll(leinwand=.85, projektor=.5, tiere=False, strahlen=True, licht_=.8); rnd = random.Random(21); AR = ['hirsch', 'drache', 'fuchs', 'eule', 'wal', 'krake', 'hase']; L_ = []; SM = mat('LwSchatten', (.004, .003, .008), rau=1, dunst=False)
    for i in range(31): f = Flachtier(AR[i % 7], 1.0, .05, mat_=SM, augenfarbe=(1, .86, .55)); r = math.sqrt((i + .6) / 31); w = i * 2.4; L_.append((f, r, w, rnd.uniform(1.9, 2.8), rnd.uniform(0, 6), rnd.choice((-1, 1))))
    o, st = tuch(); strahl_ = [x for x in bpy.context.scene.objects if x.name.startswith('Strahl')]; sl = licht('AREA', (17, -28, 24), 2600, (1, .74, .48), 3, ziel=(0, -33, 11)); sl2 = licht('AREA', (-18, -29, 5), 900, (.42, .55, 1), 3, ziel=(0, -33, 12)); rot = licht('AREA', (0, -20, 3), 200, (1, .5, .3), 5, ziel=(0, -33, 10)); l0 = next(x for x in bpy.context.scene.objects if x.type == 'LIGHT' and x.data.type == 'AREA' and abs(x.location.y + 32) < .01 and abs(x.location.z - 13) < .01)

    def pose(t):
        k['pose'](t); v = t >= a; o.hide_render = not v; [setattr(x, 'hide_render', v) for x in strahl_]; k['lw'].hide_render = v; k['leinwand'](.85); sl.data.energy, sl2.data.energy, rot.data.energy = (2600, 900, 200) if v else (0, 0, 0); l0.data.energy *= .05 if v else 1
        q = weich(t, m - 1.2, a + .1)
        for i, (f, r, w, g, p, s_) in enumerate(L_): w_ = w + t * (.55 + 2.0 * q * (1 - r * .5)) ; R_ = r * misch(1, .42, q); f.wurzel.location = (C(w_) * R_ * 13.2, -34.28 + .012 * i, 13 + S(w_) * R_ * 6.9); f.wurzel.scale = (s_ * g * misch(1, 1.25, q), g, g * misch(1, 1.25, q)); f.wurzel.rotation_euler = (0, .25 * S(t * 3 + p) + q * 2.2 * S(p * 7 + t * 1.2), 0); f.pose(t + p); f.wurzel.location.z -= 90 if v else 0
        u = t - a; st('atem', .6 * weich(u, 0, .5) + .15 * S(u * 6)); st('pfoteR', raus(u, .25, .75) + .05 * S(u * 9) + .22 * raus(u, 1.75, 1.95)); st('pfoteL', raus(u, .62, 1.10) + .05 * S(u * 8 + 1)); st('kopf', raus(u, .95, 1.6) * .92 + .05 * S(u * 11) + .30 * raus(u, 1.75, 1.95))
    z.cam(0, (3.0, -2.5, 8.3), (0, -34, 12.2), (1.5, -7.5, 8.4), (0, -34, 12.8), linse=27)
    if a - m > 1.3: z.cam(m - .05, (-8.5, -14.5, 7.4), (-.5, -34, 12.6), (-6.0, -17.5, 8.0), (-.3, -34, 12.9), linse=29)
    z.cam(a, (9.5, -12.5, 8.6), (-.3, -34, 12.6), (6.5, -14.5, 9.2), (0, -34, 13.2), linse=28, kurve='weich')
    return pose


class Weinen:
    """Tränen aus vielen Augen des Biests: laufen am Fell hinunter und fallen dann."""

    def __init__(s, b, je=2, seite=None):
        m = leuchtmat('BiestTraene', (.16, .46, 1), 1.0); s.t = []; rnd = random.Random(5)
        for i, (k, p, v) in enumerate(b.viele):
            for j in range(je): o = kugel('BT', .10, eltern=k.parent, skal=(.8, .8, 1.7), n=10, mats=[m]); o.visible_shadow = False; s.t.append((o, k.location.copy(), (j + rnd.random() * .6) / je, rnd.uniform(.7, 1.1)))

    def pose(s, t, an=1.0):
        for o, p, q, v in s.t: u = (t * .75 * v + q) % 1; x = 1 if p.x > 0 else -1; o.location = p + Vector((x * (.06 + .05 * u), -.05, -.18 - 1.9 * u ** 1.5)); g = an * min(1, u * 8) * (1 - max(0, u - .85) / .15); o.scale = (max(.001, g),) * 3


@szene(103)
def s103(z):
    a, b = z.bei('Flügel') - .30, z.bei('Maul') - .32; c, d = z.s[1] - .05, z.s[2] - .05; e = d + .88; k = kino_voll(leinwand=1.0, projektor=.5, tiere=False, strahlen=False, licht_=.9, ohne=((8, 7), (6, 8), (5, 7))); B = Biest(2.4); B0 = Vector((0, -27, 0)); w_ = Weinen(B); [setattr(x.inputs['Strength'], 'default_value', .85) for x in B.augenm.node_tree.nodes if 'Strength' in x.inputs and not x.inputs['Strength'].is_linked]; [setattr(q[0], 'location', q[0].location + Vector((.42 * (1 if q[0].location.x > 0 else -1) * (abs(q[0].location.y + 2.25) > .01), -.35 * (abs(q[0].location.y + 2.25) < .01), 0))) for q in B.viele]; n = nilo(); NP = Vector((-.4, -5.0, 2.3)); grund(n, ort=NP, drehung=0); rk = licht('AREA', (-20, -18, 24), 5200, (.42, .46, 1), 7, ziel=(0, -26, 9)); rw = licht('AREA', (19, -14, 7), 2600, (1, .46, .26), 6, ziel=(0, -24, 9)); vo = licht('AREA', (4, -6, 17), 0, (.80, .84, 1), 4, ziel=(0, -20, 12)); ge = licht('AREA', (NP.x, NP.y + 5, 9), 120, (.5, .66, 1), 3, ziel=tuple(NP + Vector((0, 0, 3)))); W = B.wurzel

    for o in bpy.context.scene.objects:
        if o.name.startswith('BAu'): m_ = o.modifiers.new('rund', 'SUBSURF'); m_.levels = 0; m_.render_levels = 1

    def pose(t):
        k['pose'](t); x = weich(t, -.3, a + .1); W.location = B0 + Vector((0, -5.5 * (1 - x), -5.5 * (1 - x))); W.rotation_euler = (.30 * (1 - x), 0, pi + .06 * S(t * .9)); fl = weich(t, a, a + .5); m_ = weich(t, b + .15, b + .55) if t < c else .12
        br = .5 + .5 * S(t * 1.9); B.steh(t, maul=.10 + .75 * m_, kopf=(.10 - .22 * m_ + .04 * S(t * 2), .05 * S(t * 1.3), .10 * S(t * .8)), wedeln=.1, hals=(-.15 - .05 * br, 0, 0))
        if t >= d: B.steh(t, maul=.10 + .10 * br, kopf=(.32, .05 * S(t), 0), hals=(.28, 0, 0))
        B.leben(t, .6 + .4 * fl); [setattr(q[0], 'scale', q[0].scale * 1.15) for q in B.viele]
        for f_, g_, x_ in B.fluegel: sp = misch(.12, 1.0, fl) if not c <= t < e else .002; f_.scale = (sp,) * 3; f_.rotation_euler.y += -x_ * .30 * fl + x_ * .5 * (1 - fl)
        w_.pose(t, weich(t, d - .6, d - .1)); vo.data.energy = 900 if b <= t < c else 260; lebe(n, t, wind=.35 + .3 * S(t * 2), **P['laden']); n.wurzel.location.z = NP.z - 90 * (t < a); schau(n, (0, -26, 15), .9)
    z.cam(0, (.9, -1.5, 5.4), (0, -28, 14.0), (.7, -3.0, 5.0), (0, -27, 18.5), linse=23)
    z.cam(a, (-1.8, 5.0, 9.0), (0, -28, 13.0), (-1.2, 8.5, 9.6), (0, -28, 13.4), linse=22)
    z.cam(b, 0, 0, linse=30, bahn=lambda x, t: (Vector((3.4 - 1.2 * x, -4.6 - 1.2 * x, 13.6)) + wackel(t, b + .25, .25), tuple(basis_matrix(B.kopf).translation + Vector((0, 1.5, .1))), 0))
    def augen(y0, y1, r0, r1, h):
        def f(x, t): M = basis_matrix(B.leib); p = M @ Vector((1.45, misch(y0, y1, x), h)); q = M.to_3x3().normalized() @ Vector((1, -.30, -.05)); return p + q * misch(r0, r1, x), p, .05
        return f
    z.cam(c, 0, 0, linse=34, blende=1.0, bahn=augen(1.2, -.6, 11.0, 8.5, .25))
    z.cam(d, 0, 0, linse=40, blende=.9, bahn=augen(1.0, .7, 7.4, 5.6, .0))
    z.cam(e, tuple(NP + Vector((1.7, 21, 8.6))), (0, -26, 9.0), tuple(NP + Vector((1.4, 17, 7.4))), (0, -26, 10.2), linse=26, kurve='weich')
    return pose


@szene(126)
def s126(z):
    a, b = z.s[1] - .08, z.s[2] + .75; D.himmel('nacht'); DUNST.update(farbe=(.014, .026, .080), dichte=.006, start=14); M = Mine(verschuettet=True); W = M.x; g, nk, hp, HP = haendchen(M); M.fertig(); licht('AREA', (W - 2.5, -6, 3.0), 70, (1, .80, .62), 1.5, ziel=(W - 1, 0, 2.2)); licht('AREA', (W - 4.5, -7, 5), 150, (.50, .64, 1), 3, ziel=(W, 0, 1.6)); licht('AREA', (W + 2.5, 3.6, 5.5), 110, (.36, .54, 1), 2, ziel=(W, 0, 2)); licht('POINT', (W + 1.1, -1.6, 2.6), 10, (.45, .62, 1), .5); ss = K.staub((W + .4, -.2, 2.9), (6, 3.5, 4.6), 150, r=.020, farbe=(.72, .86, 1), st=7, saat=6, name='SternS')
    H = K.holz('HolzDunkel', (.022, .012, .008), (.055, .028, .014), rau=.75); kasten('Steg', (40, 9, .5), .08, ort=(0, 1.5, -.25), mats=[H]); pr = GrosseLampe((0, 7.5, 7), 6.2, 0, hell=.02, licht_st=0); [rohr('SprL', [(C(w) * .6, 6.4, 7 + S(w) * .6), (C(w + .12) * 2.6, 6.4, 7 + S(w + .12) * 2.6), (C(w - .05) * 5.4, 6.4, 7 + S(w - .05) * 5.4)], .035, mats=[leuchtmat('SprungL', (.40, .60, 1), .35)]) for w in (.3, 1.2, 2.3, 3.1, 4.0, 5.1)]
    kasten('Rueck', (80, .5, 50), 0, ort=(0, 14, 10), mats=[mat('KinoWandN', (.030, .026, .060), rau=.9, korn=.3, korngroesse=3, fleck=.2)]); n, s = nilo(), sonntag(); A, B_ = (-1.45, 0, 0), (1.50, .05, 0); grund(n, ort=A, drehung=.16, **P['boden']); grund(s, ort=B_, drehung=-.16, **P['boden']); H0 = Vector((.02, -.95, .62)); T_ = Traenen(s, 2, (.66, .84, 1)); licht('AREA', (-4.5, -7, 7), 300, (.56, .72, 1), 3, ziel=(0, 0, 2.6)); licht('AREA', (5, 3.5, 7), 380, (.42, .60, 1), 3, ziel=(0, 0, 3)); licht('AREA', (3.4, -6, 3.0), 90, (1, .80, .62), 2, ziel=(1, 0, 3)); oben = licht('AREA', (1.5, -4.5, 9), 130, (.70, .84, 1), 2, ziel=(1.5, 0, 3.2))

    def pose(t):
        welt(.5 if a <= t < b else 1); lebe(n, t); lebe(s, t); greif(s, 'R', H0, pol=(-.9, .4, .6)); greif(n, 'L', H0 + Vector((-.06, .0, .34)), pol=(.9, .4, .6)); n.hand_offen('L', True); schau(n, kopfort(s), .85); n.mimik(bl(n, t, 'offen'), spr(n, t, .04, z.bei('habe') - .15, 'laecheln', 'o')); u = weich(t, b + .45, b + 1.35)
        if t < a: schau(s, kopfort(n), .8); s.mimik(bl(s, t), 'traurig')
        else: s.kopf.rotation_euler = (misch(.10, -.62, u), 0, misch(-.10, .12, u)); s.mimik('offen', 'traurig' if t < b + .9 else 'laecheln')
        T_.pose(t, 1); hp(t, 1); greif(nk, 'R', kopfort(g) + Vector((-.55, .35, -1.05)), pol=(-.6, .9, .2)); g.rumpf.rotation_euler = (.02, .12, .05); g.kopf.rotation_euler = (.12, .30, .10); g.mimik('zu', 'laecheln'); nk.kopf.rotation_euler = (.14, -.22, .30); ss.location = (0, 0, .12 * t)
    z.cam(0, (-.9, -8.6, 3.7), (-.15, 0, 2.35), (-.7, -7.5, 3.6), (-.15, 0, 2.4), linse=33, blende=1.2)
    z.cam(a, (W - .8, -8.0, 2.9), (W + .05, 0, 2.05), (W - .5, -6.6, 2.7), (W + .05, 0, 2.05), linse=33, blende=1.6)
    z.cam(b, (2.7, -4.9, 3.0), (1.5, 0, 3.10), (2.2, -4.2, 2.5), (1.5, 0, 3.25), linse=38, blende=.6)
    return pose
