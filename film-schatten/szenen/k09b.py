"""Kapitel 9b: Keine Ecke. Reines Weiß ohne Boden und Schatten, dann Schwarz, dann Sterne."""
from szenen.werkzeug import *


# ------------------------------------------------------------ Weiß
def weisse_welt(z, umgebung=.50, nachher=None):
    """Weiß, das wirklich 255 ist: Standard-Farbraum statt AgX, Hintergrund nur für die Kamera hell, für Figuren weiches Rundumlicht.
    Gibt setze(weiss, umgebung) zurück."""
    sc = bpy.context.scene; sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = 0; DUNST.update(dichte=0)
    nt = sc.world.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; aus = N('ShaderNodeOutputWorld'); lp = N('ShaderNodeLightPath'); mx = N('ShaderNodeMixShader'); a, b = N('ShaderNodeBackground'), N('ShaderNodeBackground')
    for q, s in ((a, umgebung), (b, 1.06)): q.inputs[0].default_value = (1, 1, 1, 1); q.inputs[1].default_value = s
    L(lp.outputs['Is Camera Ray'], mx.inputs[0]); L(a.outputs[0], mx.inputs[1]); L(b.outputs[0], mx.inputs[2]); L(mx.outputs[0], aus.inputs[0])
    z.nachher = lambda t: dict(dict(korn=0, gluehen=.03, vignette=0, kuehl=0, kontrast=1.04, saettigung=1.03), **(nachher(t) if nachher else {}))
    def setze(x, u=None): b.inputs[1].default_value = 1.06 * x; a.inputs[1].default_value = umgebung * (x if u is None else u)
    return setze


def formlicht(ziel, dreh=0., st=1.0, r=6.):
    """Zwei sehr weiche Lichter, nur damit die Figur Form bekommt."""
    o = [licht('AREA', rel(ziel, dreh, *v), e * st * (r / 6) ** 2, f, r * .7, ziel=ziel) for v, e, f in (((-.7 * r, -.75 * r, .55 * r), 300, (1, .95, .88)), ((.95 * r, .1 * r, .3 * r), 130, (.84, .92, 1)))]
    for l in o: l.visible_glossy = False
    return o


def geist(teile, f=None, weiss=False):
    """Blendet Teile durchsichtig. Hinter der vordersten Haut verschwindet das Innere, sonst sieht man Schädel und Kragen wie im Röntgenbild. weiss=True mischt das Weiß des Hintergrunds direkt bei: sieht gleich aus, rauscht aber nicht. Gibt setze(x) zurück."""
    alt, reg, hof = {}, [], []
    for o in teile:
        if o.type not in ('MESH', 'CURVE', 'FONT'): continue
        for i, m in enumerate(o.data.materials):
            if m is None: continue
            if m.name not in alt:
                k = m.copy(); nt = k.node_tree; N, L = nt.nodes.new, nt.links.new; aus = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); von = aus.inputs[0].links[0].from_socket
                v = N('ShaderNodeValue'); lp = N('ShaderNodeLightPath'); mx = N('ShaderNodeMixShader'); v.outputs[0].default_value = 0; alt[m.name] = k; reg.append(v)
                if weiss:
                    em = N('ShaderNodeEmission'); em.inputs[0].default_value = (1, 1, 1, 1); hell = N('ShaderNodeMapRange'); hell.inputs[3].default_value = .50; hell.inputs[4].default_value = 1.06; L(lp.outputs['Is Camera Ray'], hell.inputs[0]); L(hell.outputs[0], em.inputs[1]); hof.append(hell); k.cycles.emission_sampling = 'NONE'
                    L(v.outputs[0], mx.inputs[0]); L(von, mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], aus.inputs[0]); o.data.materials[i] = k; continue
                tr = N('ShaderNodeBsdfTransparent')
                g1, g2, mu, ma = (N('ShaderNodeMath') for _ in range(4)); g1.operation = g2.operation = 'GREATER_THAN'; mu.operation = 'MULTIPLY'; ma.operation = 'MAXIMUM'; g1.inputs[1].default_value = .5; g2.inputs[1].default_value = .004
                L(lp.outputs['Transparent Depth'], g1.inputs[0]); L(v.outputs[0], g2.inputs[0]); L(g1.outputs[0], mu.inputs[0]); L(g2.outputs[0], mu.inputs[1]); L(mu.outputs[0], ma.inputs[0]); L(v.outputs[0], ma.inputs[1]); L(ma.outputs[0], mx.inputs[0]); L(von, mx.inputs[1]); L(tr.outputs[0], mx.inputs[2]); L(mx.outputs[0], aus.inputs[0])
            o.data.materials[i] = alt[m.name]
    if f: f.hautmat = alt.get(f.hautmat.name, f.hautmat)
    def setze(x, hell=1.):
        for v in reg: v.outputs[0].default_value = float(x)
        for h in hof: h.inputs[3].default_value = .50 * hell; h.inputs[4].default_value = 1.06 * hell
    return setze


def blass(f): return geist(f.wurzel.children_recursive, f, weiss=True)


def nilo_w():
    """Nilo für das Weiß: Mantel sichtbar blau statt schwarz, und die Haarkappe endet unter den Strähnen (sonst steht im flachen Licht ein Strich auf der Stirn)."""
    n = nilo()
    for m, c in (('Mantel_kerze', (.010, .026, .088)), ('Weste_kerze', (.016, .030, .075))): bpy.data.materials[m].node_tree.nodes['P'].inputs['Base Color'].default_value = (*c, 1)
    k = n.haar.data.shape_keys.key_blocks; b = k['Basis'].data
    for i, v in enumerate(b):
        x, y, q = v.co; h = (q - .17) / .8
        if y < -.05 and q < .52 and abs(math.sqrt(x * x + y * y + h * h) - .70) < .002: f = .545 / math.hypot(x, y); neu_ = Vector((x * f, y * f, .52)); k['wind'].data[i].co = neu_; v.co = neu_; n.haar.data.vertices[i].co = neu_
    return n


def lampe(n, x, t):
    """Nilos fast leere Laterne am Gürtel."""
    fl = x * (.8 + .2 * S(t * 19) * S(t * 7)); n.licht.data.energy = 6 * fl; n.flamme.scale = (max(.001, fl),) * 3


def lider(f):
    """Echte Lider: die aufgemalten Augen werden von oben und unten von Haut zugedeckt. setze(x) 0 offen, 1 zu (vor geist/wandel aufrufen)."""
    nt = f.hautmat.node_tree; N, L = nt.nodes.new, nt.links.new; im = next(n for n in nt.nodes if n.type == 'TEX_IMAGE' and 'augen' in n.image.name); al = im.outputs['Alpha'].links[0].to_node; sx = next(n for n in nt.nodes if n.type == 'SEPXYZ'); pr = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')

    def M(op, a, b=0., name=None):
        n = N('ShaderNodeMath'); n.operation = op
        for i, w in enumerate((a, b)):
            if isinstance(w, (int, float)): n.inputs[i].default_value = w
            else: L(w, n.inputs[i])
        if name: n.name = name
        return n.outputs[0]
    o = N('ShaderNodeValue'); o.name = 'lid_o'; u = N('ShaderNodeValue'); u.name = 'lid_u'; o.outputs[0].default_value = 1; u.outputs[0].default_value = -1
    ab = M('SUBTRACT', M('ABSOLUTE', sx.outputs[0]), .2145); hoch = M('ADD', sx.outputs[2], M('MULTIPLY', M('MULTIPLY', ab, ab), 9.))      # gewölbte Lidkante, sonst sieht er genervt aus
    ziele = [l.to_socket for l in al.outputs[0].links]; mk = M('MULTIPLY', al.outputs[0], M('MULTIPLY', M('LESS_THAN', hoch, o.outputs[0]), M('GREATER_THAN', sx.outputs[2], u.outputs[0])))
    for s in ziele: L(mk, s)
    quer = M('LESS_THAN', M('ABSOLUTE', ab), .078); vorn = M('LESS_THAN', sx.outputs[1], 0.); st = M('MULTIPLY', M('MULTIPLY', quer, vorn), M('LESS_THAN', M('ABSOLUTE', M('SUBTRACT', hoch, o.outputs[0])), .010)); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(st, mx.inputs[0]); L(pr.inputs['Base Color'].links[0].from_socket, mx.inputs[6]); mx.inputs[7].default_value = (.05, .02, .015, 1); L(mx.outputs[2], pr.inputs['Base Color'])

    def setze(x):
        n = f.hautmat.node_tree.nodes; da = .01 < x < .97; n['lid_o'].outputs[0].default_value = misch(.175, .004, x) if da else 1; n['lid_u'].outputs[0].default_value = misch(-.10, -.02, x) if da else -1; return 'zu' if x >= .97 else 'offen'
    return setze


def hellglas():
    """Glas, das vor Weiß nur als zarter graublauer Rand zu sehen ist."""
    m = bpy.data.materials.new('HellGlas'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; aus = N('ShaderNodeOutputMaterial'); mx = N('ShaderNodeMixShader'); tr = N('ShaderNodeBsdfTransparent'); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (.36, .46, .60, 1); lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; po = N('ShaderNodeMath'); po.operation = 'POWER'; po.inputs[1].default_value = 5; L(lw.outputs['Facing'], po.inputs[0]); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = .8; L(po.outputs[0], mu.inputs[0]); L(mu.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], aus.inputs[0]); return m


def schein(name, ort, r, farbe=(1, .50, .10)):
    """Weicher warmer Hof, der auch vor Weiß zu sehen ist (färbt statt zu leuchten). Blick von -Y. Gibt (Objekt, setze) zurück."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; aus = N('ShaderNodeOutputMaterial'); mx = N('ShaderNodeMixShader'); tr = N('ShaderNodeBsdfTransparent'); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (*farbe, 1); tc = N('ShaderNodeTexCoord'); ln = N('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L(tc.outputs['Object'], ln.inputs[0]); mr = N('ShaderNodeMapRange'); mr.inputs[1].default_value = 1; mr.inputs[2].default_value = 0; L(ln.outputs['Value'], mr.inputs[0]); po = N('ShaderNodeMath'); po.operation = 'POWER'; po.inputs[1].default_value = 2.4; L(mr.outputs[0], po.inputs[0]); v = N('ShaderNodeValue'); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L(po.outputs[0], mu.inputs[0]); L(v.outputs[0], mu.inputs[1]); L(mu.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], aus.inputs[0])
    o = flaeche(name, [(C(2 * pi * i / 40), S(2 * pi * i / 40)) for i in range(40)], 0, ort=ort, mats=[m]); o.scale = (r,) * 3; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    return o, lambda x: setattr(v.outputs[0], 'default_value', float(x))


# ------------------------------------------------------------ Sätze
@szene(111)
def s111(z):
    a, c = z.s[1], z.s[3]; weisse_welt(z, nachher=lambda t: dict(blitz=1 - weich(t, .05, .9))); n = nilo_w(); grund(n, ort=(0, 0, 0), drehung=.25); formlicht((0, 0, 3.5), 0); g = blass(n)

    def pose(t):
        g(.05 * weich(t, 1, z.d)); lampe(n, .7, t)
        if t < a:
            x = 1 - weich(t, .7, 1.5); n.grund['drehung'] = .25; lebe(n, t, **P['locker']); greif(n, 'R', rel((0, 0, 0), .25, -.35, -1.15, 5.15), x=x); schau(n, (0, -9, 4.4 - 1.2 * x), .7); n.mimik('kneif' if x > .4 else 'offen', 'strich')
        elif t < c:
            u = (t - a) / (c - a); w = 1.1 + 5.3 * weich(u, .02, .98); n.grund['drehung'] = w; q = .75 * S(u * pi); lebe(n, t, wind=.22 * S(u * pi), **{**n.gehen(t, 1.15, .28), 'armR': (-.15, .42, .4), 'armL': (-.15, -.42, -.4), 'ellR': .6, 'ellL': .6}); n.kopf.rotation_euler = (.05 + .10 * S(t * 3), 0, q); n.mimik('offen', 'o')
        else:
            n.grund['drehung'] = .0; x = weich(t, c, c + .45); lebe(n, t, armR=(-.10, .34, .4), armL=(-.10, -.34, -.4), ellR=.5, ellL=.5, rumpf=(.16 * x, 0, 0)); n.kopf.rotation_euler = (.50 * x, 0, .12 * S(t * 1.5)); n.mimik('offen', 'traurig')
    z.cam(0, (.8, -15, 3.6), (0, 0, 3.0), (5, -74, 7.5), (0, 0, 4.5), linse=34, kurve='weich')
    z.cam(a, (-1.5, -7.0, 4.7), (.0, 0, 4.0), (1.3, -6.2, 4.6), (.0, 0, 4.15), linse=34, blende=1.2)
    z.cam(c, (1.6, -6.4, 9.2), (0, -.1, 2.7), (1.2, -5.6, 10.4), (0, -.1, 2.3), linse=30, rolle=-.06, rolle2=.30)
    return pose


@szene(112)
def s112(z):
    b = z.bei('und ich') - .05; weisse_welt(z); n = nilo_w(); grund(n, ort=(0, 0, 0), drehung=0); formlicht((0, -.6, 3.6), 0, .9); ko = blass(n); ha = geist([o for o in n.unterarm['R'].children_recursive])

    def pose(t):
        x = weich(t, .5, b + .9); ha(.05 + .64 * x); ko(0); lampe(n, .5, t); lebe(n, t, unruhe=.3, **P['locker'])
        if t < b: n.bein['R'].rotation_euler.x = -.95 + .05 * S(t * 1.6); n.bein['L'].rotation_euler.x = -.72 - .05 * S(t * 1.3); n.knie['R'].rotation_euler.x = .55; n.knie['L'].rotation_euler.x = .40; x = raus(t, 0, .6); greif(n, 'R', misch((-1.0, -1.0, 2.1), (-.50, -1.50, 3.08), x), pol=(-1, .2, -.4)); n.unterarm['R'].rotation_euler.z = .5 * (1 - x) + .22 * S(t * 2.3) * x
        else: greif(n, 'R', (-.30, -1.62, 4.15), pol=(-1, .1, -.8)); schau(n, (-.15, -3, 4.5), .9)
        n.hand_offen('R', True); u = weich(t, b + .2, b + .8); n.mimik('offen', 'strich' if u < .5 else 'o')
        for o in n.kopf.children_recursive: o.hide_render = (t < b)
    z.cam(0, (-.15, -.85, 5.3), (-.15, -1.95, 1.5), (-.25, -.95, 5.05), (-.25, -1.95, 1.5), linse=25)
    z.cam(b, (-.95, -5.4, 4.75), (-.05, -.5, 4.50), (-.70, -4.6, 4.70), (-.08, -.5, 4.55), linse=42, blende=1.6, fokus=(-.1, -1.0, 4.5))
    return pose


@szene(113)
def s113(z):
    a, c, e = z.s[1], z.s[2], z.bei('sagte') - .08; weisse_welt(z); n = nilo_w(); s = sonntag(); s.wurzel.scale = (2.3,) * 3; SO = (0, -12, -1.5); grund(s, ort=SO, drehung=pi); grund(n, ort=(-1.3, 0, 0), drehung=0); formlicht((0, -12, 7), pi, 1.0, 13); g, gn = blass(s), blass(n)

    def pose(t):
        g(.56 if t < a else .44); gn(.24); lampe(n, .5, t); lebe(n, t, **P['locker']); schau(n, kopfort(s), .9); n.mimik('offen', 'strich')
        x = weich(t, c + .05, c + .40) * (1 - .55 * weich(t, c + .85, c + 1.3)); k = P['locker']; q = P['zuckt']; lebe(s, t, wind=.05, schweben=.12, armR=misch((-.25, .22, .5), q['armR'], x), armL=misch((-.25, -.22, -.5), q['armL'], x), ellR=misch(.6, 1.4, x), ellL=misch(.6, 1.4, x)); schau(s, kopfort(n) if t < a else (1.2, -2, 9.4), .85, neigen=.07 + .13 * x)
        for w in ('R', 'L'): s.hand_offen(w, True); s.arm[w].location.z = 1.72 + .13 * x
        s.mimik('froh' if x > .6 else 'offen', spr(s, t, 0, e, 'laecheln', 'o') if t < a else spr(s, t, a, z.sprich, 'laecheln', 'o'))
    z.cam(0, (2.2, 8.2, 3.6), (-.1, -12, 6.3), (1.7, 7.2, 3.5), (-.1, -12, 6.6), linse=29)
    K_ = Vector((0, -12, -1.5 + 4.55 * 2.3))
    z.cam(a, K_ + Vector((1.6, 9.6, .3)), K_ + Vector((0, 0, -.55)), K_ + Vector((1.2, 8.4, .2)), K_ + Vector((0, 0, -.45)), linse=38)
    z.cam(c, K_ + Vector((-1.2, 15.5, -.8)), K_ + Vector((0, 0, -1.3)), K_ + Vector((-.9, 14.4, -.8)), K_ + Vector((0, 0, -1.2)), linse=36)
    return pose


class Rauch:
    """Ein dünner, zittriger Rauchfaden, der oben breiter und blasser wird."""

    def __init__(s, n=110):
        m = bpy.data.materials.new('Rauch'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; aus = N('ShaderNodeOutputMaterial'); mx = N('ShaderNodeMixShader'); tr = N('ShaderNodeBsdfTransparent'); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (.20, .21, .25, 1); lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; oi = N('ShaderNodeObjectInfo')
        iv, po, mu = (N('ShaderNodeMath') for _ in range(3)); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; L(lw.outputs['Facing'], iv.inputs[1]); po.operation = 'POWER'; po.inputs[1].default_value = 1.6; L(iv.outputs[0], po.inputs[0]); mu.operation = 'MULTIPLY'; L(po.outputs[0], mu.inputs[0]); L(oi.outputs['Alpha'], mu.inputs[1]); L(mu.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], aus.inputs[0]); s.k = []
        for i in range(n): o = kugel('Rauch', 1, n=12, mats=[m]); o.visible_shadow = False; s.k.append(o)

    def pose(s, t, t0, ort, v=1.25, h=3.0):
        """Faden ab Sekunde t0 aus ort, steigt mit v, höchstens h hoch."""
        n = len(s.k); hoch = min(h, v * max(0, t - t0))
        for i, o in enumerate(s.k):
            q = h * i / n; da = q < hoch; o.hide_render = not da
            if not da: continue
            w = .02 + .15 * q ** 1.3; p = q * 2.6 - t * 2.1; o.location = Vector(ort) + Vector((w * S(p) + .4 * w * S(p * 2.3 + 1), .5 * w * C(p * 1.2), q)); r = .020 + .026 * q; o.scale = (r, r, r * 1.5); k = min(1, (hoch - q) * 3); o.color = (1, 1, 1, .42 * k * (1 - .62 * q / h))


@szene(114)
def s114(z):
    a, c = z.s[1], z.bei('Öl') + .05; zu_ = z.bei('gezuckt') - .35; weisse_welt(z, .62); B._mats['Glas'] = B._mats['OelGlas'] = hellglas(); g = GrosseLaterne((0, 0, 0), 1.0, oel=.16, licht_st=0); [setattr(o.location, 'y', o.location.y - .014) for o in g.tuer.children if o.name.startswith('TuerR')]; FM = [bpy.data.materials[k].node_tree.nodes['staerke'].outputs[0] for k in ('FlammeM', 'FlammeK')]; kern = [o for o in g.flamme.children if o.type == 'MESH'][1]; RI = [Vector((.13, -.98, 0)), Vector((-.28, -.96, 0))]; g.flamme.scale = (1.5,) * 3; formlicht((0, 0, 1.3), 0, .55, 5); ho, sh = schein('FlHof', (0, .28, 1.25), 1.7); rc = Rauch()
    aus_ = c - .12

    def pose(t):
        h = .30 + .05 * S(t * 17)
        h += .55 * math.exp(-((t - zu_ - .10) / .10) ** 2) + .38 * math.exp(-((t - zu_ - .42) / .08) ** 2) - .20 * weich(t, zu_, zu_ + .2)
        h *= 1 - .55 * weich(t, zu_ + .5, a); h = max(0, h * (1 - weich(t, a + .1, aus_))) if t < aus_ else 0
        g.glut(max(0, h), t); kern.location = (RI[0 if t < a else 1] * .15 + Vector((0, 0, .04))) * min(1, max(h, .001) ** .4); FM[0].default_value, FM[1].default_value = 1.15, 1.0; g.flamme.location.x = .05 * S(t * 9) * h; sh(min(.95, 1.5 * h)); g.setze_oel(.30 * (1 - weich(t, a - .5, aus_ - .1)) if t < aus_ else 0); g.oel.hide_render = t >= aus_; rc.pose(t, aus_, (0, 0, .97), 1.9, 3.1)
    z.cam(0, (.55, -3.5, 1.65), (0, 0, 1.24), (.35, -2.9, 1.5), (0, 0, 1.24), linse=44, blende=1.6)
    z.cam(a, (-.9, -3.1, .95), (0, 0, .62), (-.7, -2.7, .9), (0, 0, .66), linse=46, blende=1.6)
    z.cam(c, (.9, -5.9, 1.9), (0, 0, 1.45), (.7, -7.4, 2.5), (0, 0, 2.1), linse=36)
    return pose


@szene(115)
def s115(z):
    a, t0 = z.s[1], z.bei('Dreimal'); takt = max(.24, min(.34, (z.s[3] + .15 - t0) / 3.4)); e = t0 + 3.4 * takt + .30; weisse_welt(z); n = nilo_w(); grund(n, ort=(0, 0, 0), drehung=.15); formlicht((0, 0, 4.3), .15, .85); g = blass(n); W = Vector((500, 0, 0))
    w = Gluehwurm(1.55, 0); D_ = mat('WurmDunkel', (.055, .032, .018), rau=.5); wm, ws = leuchtregler('WurmBauch', (1, .46, .05), 0)
    for o in w.wurzel.children_recursive:
        if o.type == 'MESH': o.data.materials.clear(); o.data.materials.append(wm if o.name.startswith('GWb') else (D_ if o.name.startswith('GWko') else leuchtmat('WurmFl', (.62, .52, .40), 1, .45)))
    ho, sh = schein('WurmHof', W + Vector((0, .8, 0)), 2.5); ke, sk = schein('WurmKern', W + Vector((0, -.5, 0)), .75, (1, .80, .36)); G = hellglas()
    k = kugel('Kolben', 1.55, ort=W, skal=(1, 1, 1.12), n=48, mats=[G]); ME = mat('MessingHell', (.80, .50, .18), rau=.35, metall=.7); walze('Sockel', .72, .55, r2=.60, rund=.06, ort=W + Vector((0, 0, -1.98)), mats=[ME]); [ring('SoR', .74 - .03 * i, .055, ort=W + Vector((0, 0, -1.80 - .17 * i)), dreh=(pi / 2, 0, 0), mats=[ME]) for i in range(3)]; ri = [ring('Linse', 3.1 + 1.15 * i, .07, n=80, ort=W + Vector((0, 2.2 + i, 0)), mats=[leuchtmat('RingBlass%d' % i, (.80 + .06 * i, .74 + .08 * i, .62 + .12 * i), 1)]) for i in range(3)]; formlicht(W, 0, .5)
    vl = licht('AREA', (1.3, -4.2, 5.4), 0, (1, .55, .16), 1.2, ziel=(0, 0, 4.5)); vl.visible_glossy = False; gl = [kugel('GlanzA', .024, eltern=n.kopf, ort=(x + .014, -.64, .655), skal=(1, .5, 1.25), n=10, mats=[leuchtmat('AugWarm', (1, .62, .18), 1.3)]) for x in (-.2145, .2145)]

    def pose(t):
        h = E.idas_zeichen(t, t0, takt); h = max(h, 1. if t0 + 3.4 * takt <= t < e + .55 else 0); g(.28); lampe(n, 0, t)
        v = w.pose(t, 1, .05); w.wurzel.location = W + v + Vector((0, 0, .02)); w.wurzel.rotation_euler = (.10, 0, .75 + .12 * S(t)); ws(.16 + 1.15 * h); ho.location = W + v + Vector((0, .8, 0)); ke.location = W + v + Vector((.0, -.5, 0)); sh(.10 + .85 * h); sk(.80 * h); w.l.data.energy = 0
        lebe(n, t, **P['locker'])
        if t < a: x = weich(t, .35, 1.25); schau(n, (misch(-.8, 6, x), -8, misch(3.0, 8.0, x)), .95); n.mimik(bl(n, t), 'strich')
        else: x = weich(t, e + .1, e + .4); schau(n, (1.5, -8, 5.6), .9); n.mimik('offen', 'o' if x > .5 else 'strich')
        vl.data.energy = 95 * h if t >= e else 0
        for o in gl: o.scale = ((1.0 if t >= e else .001) * max(.001, h),) * 3
    z.cam(0, (-.9, -5.3, 4.5), (.1, 0, 4.3), (-.6, -4.7, 4.5), (.12, 0, 4.4), linse=38, blende=1.0)
    z.cam(a, W + Vector((-.7, -9.6, .5)), W + Vector((0, 0, -.25)), W + Vector((-.3, -6.6, .25)), W + Vector((0, 0, -.1)), linse=42)
    z.cam(e, (.55, -3.5, 4.75), (.02, 0, 4.58), (.42, -3.05, 4.72), (.02, 0, 4.62), linse=40, blende=.9)
    return pose


@szene(116)
def s116(z):
    DUNST.update(dichte=0); D.himmel('nacht'); O.kinderzimmer(); b, ki, de = bett((0, 0, 0), (.42, .15, .07)); de.location.z = 2.25; de.scale.z = 1.9; n = klein(); i = ida(False); tisch((-3.6, 3.4, 0), 2.4, 2, 2.2, False); m, st = leuchtregler('NLi', (1, .66, .26), 8); kugel('NLk', .36, ort=(-3.6, 3.4, 2.95), n=20, mats=[m]); walze('NLf', .26, .24, ort=(-3.6, 3.4, 2.5), mats=[messing()])
    licht('POINT', (-3.3, 2.7, 3.7), 260, (1, .66, .34), .5); licht('AREA', (-3, -4.5, 7), 260, (1, .72, .42), 3, ziel=(.6, 2.4, 3.4)); licht('AREA', (1, 7.2, 7), 200, (.45, .60, 1), 4, ziel=(.5, 2, 3)); HA = i.haende['L']['faust'][0].data.materials[0]; kasten('Zeige', (.165, .20, .58), .08, eltern=i.unterarm['L'], ort=(-.075, -.26, -1.38), mats=[HA]); tp = .55; IO, ID = (2.55, 3.35, 0), -1.2

    def pose(t):
        x = weich(t, .0, tp) * (1 - weich(t, tp + .22, tp + .65)); st(8 + .5 * S(t * 6)); n.pose(ort=(.15, -.75, 2.15), drehung=0, armR=(0, .1, .3), armL=(0, -.1, -.3)); n.wurzel.rotation_euler = (-pi / 2 + .22, 0, 0); n.atmen(t, 2); w = weich(t, tp, tp + .1); n.kopf.rotation_euler = (.34 - .05 * w, 0, .25); n.mimik('froh' if t > tp + .05 else 'offen', 'laecheln')
        lebe(i, t, ort=IO, drehung=ID, rumpf=(.34 + .07 * x, 0, 0), armR=(-.3, .2, .3), armL=(-.55, -.25, -.3), ellR=.6, ellL=.7); schau(i, kopfort(n), .72); greif(i, 'L', misch((1.35, 1.55, 3.15), (.70, 1.98, 3.26), x), pol=(.5, .4, -1)); i.mimik('froh' if t > tp + .3 else 'offen', 'laecheln')
    z.cam(0, (-1.9, -2.9, 5.2), (.95, 2.6, 3.75), (-1.6, -2.2, 5.05), (.95, 2.6, 3.8), linse=37, blende=.9)
    return pose


@szene(117)
def s117(z):
    a = z.s[1]; weisse_welt(z); n = nilo_w(); grund(n, ort=(0, 0, 0), drehung=0); formlicht((0, 0, 4.4), 0, .85); g = blass(n); k = z.bei('kommt')

    def pose(t):
        g(.34 + .20 * weich(t, 0, z.d)); lampe(n, 0, t); lebe(n, t, unruhe=.3, **P['locker']); x = weich(t, a - .1, a + .8); schau(n, (misch(3.2 * S(t * 1.5 + .4), .1, x), -8, misch(4.9 + 1.0 * S(t * 1.1), 4.5, x)), .9); n.mimik('zu' if .95 < t < 1.07 or a + .25 < t < a + .38 else 'offen', 'laecheln' if t > k else 'strich')
    z.cam(0, (.7, -8.6, 4.5), (0, 0, 4.0), (.08, -3.1, 4.66), (0, 0, 4.60), linse=40, blende=1.4, kurve='weich')
    return pose


@szene(118)
def s118(z):
    ende = z.d - 1.06; v = max(.2, z.bei('zugemacht') - .45); zu_ = min(v + .80, ende - .45); w = weisse_welt(z, nachher=lambda t: dict(schwarz=1. if t >= ende else weich(t, zu_ + .12, ende))); n = nilo_w(); li = lider(n); grund(n, ort=(0, 0, 0), drehung=0); L_ = formlicht((0, 0, 4.4), 0, .85); E0 = [l.data.energy for l in L_]; g = blass(n)

    def pose(t):
        x = weich(t, zu_ - .05, ende - .1); hw = 1 - weich(t, zu_ - .05, ende - .25); g(.54 * (1 - x), hw); w(hw, 1 - .7 * x); lampe(n, 0, t); lebe(n, t, unruhe=.3, **P['locker']); schau(n, (.05, -8, 4.5 - .5 * x), .9); n.mimik(li(weich(t, v, zu_)), 'laecheln')
        for l, e in zip(L_, E0): l.data.energy = e * (1 - .7 * x)
    z.cam(0, (.08, -2.75, 4.68), (0, 0, 4.63), (.04, -2.35, 4.68), (0, 0, 4.65), linse=42, blende=1.8)
    return pose


def sternwolke(name, n, saat, nah, fern, r=.0011, breit=1.5, farbe=(.80, .90, 1)):
    """Sterne ringsum vor der Kamera (Blick +Y), Größe wächst mit der Entfernung, damit jeder gleich fein wirkt. Gibt (Objekt, setze) zurück."""
    rnd = random.Random(saat); m, st = leuchtregler(name, farbe, 0); orte = []
    for _ in range(n): d = rnd.uniform(nah, fern); orte.append((rnd.uniform(-1, 1) * breit * d * .62, d, rnd.uniform(-1, 1) * breit * d * .36, rnd.choice((.7, .8, 1, 1, 1.4, 2.1)) * r * d))
    V, F = [], []; ECK = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)); FL = ((0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5))
    for x, y, q, g in orte: k = len(V); V += [(x + a * g, y + b * g, q + c * g) for a, b, c in ECK]; F += [(k + a, k + b, k + c) for a, b, c in FL]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.update(); o = objekt(name, me, mats=[m]); o.visible_shadow = o.visible_diffuse = False; return o, st


def nebelwelt():
    """Schwarz, in dem ganz leise blauer Nebel aufgeht. Gibt setze(x) zurück."""
    nt = bpy.context.scene.world.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; aus = N('ShaderNodeOutputWorld'); bg = N('ShaderNodeBackground'); tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, .5, 0); mp.inputs['Scale'].default_value = (1.1, 1, 2.6); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 2.3; no.inputs['Detail'].default_value = 8; no.inputs['Distortion'].default_value = .8; L(tc.outputs['Generated'], mp.inputs[0]); L(mp.outputs[0], no.inputs['Vector']); ra = N('ShaderNodeValToRGB'); el = ra.color_ramp.elements; el[0].position = .36; el[0].color = (.0015, .003, .012, 1); el[1].position = .80; el[1].color = (.16, .17, .52, 1); e = el.new(.56); e.color = (.018, .036, .15, 1); L(no.outputs[0], ra.inputs[0]); L(ra.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 0; L(bg.outputs[0], aus.inputs[0])
    return lambda x: setattr(bg.inputs[1], 'default_value', float(x))


def dimmer(m):
    """Macht ein Leuchtmaterial von Schwarz aus aufdrehbar."""
    nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; aus = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); von = aus.inputs[0].links[0].from_socket; mx = N('ShaderNodeMixShader'); em = N('ShaderNodeEmission'); em.inputs[1].default_value = 0; L(em.outputs[0], mx.inputs[1]); L(von, mx.inputs[2]); L(mx.outputs[0], aus.inputs[0]); return lambda x: setattr(mx.inputs[0], 'default_value', float(x))


@szene(119)
def s119(z):
    a = z.bei('immer') + .10; DUNST.update(dichte=0); wn = nebelwelt(); n = nilo(); n.licht.data.energy = 0; nachtfigur(n, True, 9); hd = dimmer(bpy.data.materials['Nachthaut']); O_ = Vector((0, 20, 0)); grund(n, ort=O_, drehung=0)
    e1, s1 = leuchtregler('ErsterSt', (.86, .94, 1), 0); erst = kugel('Erster', .075, ort=(-4.4, 24, 4.1), n=14, mats=[e1]); G = [sternwolke('St%d' % i, k, 40 + i, na, fe, r) for i, (k, na, fe, r) in enumerate(((6, 26, 60, .0017), (40, 30, 90, .0015), (300, 40, 130, .0010), (2600, 50, 170, .00058)))]; ZT = [(.0, .25), (.35, .6), (.50, .8), (.62, 1.0), (.75, 1.45)]; f = min(1., a / 1.75)
    z.nachher = lambda t: dict(vignette=.20)

    def pose(t):
        s1(26 * weich(t, .02 * f, .30 * f)); erst.scale = (1 + .25 * S(t * 7),) * 3
        for (o, st), (p, q) in zip(G, ZT[1:]): st(15 * weich(t, p * f, q * f)); o.location = (0, -1.1 * t, 0)
        wn((.75 if t < a else .5) * weich(t, .75 * f, 1.8 * f)); hd( weich(t, .55 * f, 1.5 * f)); x = weich(t, a + .22, a + .60); s = .16 * S(t * 1.3); n.grund['ort'] = O_ + Vector((0, 0, s - 2.6)); lebe(n, t, schweben=.75, wind=.05, haar=.30 + .1 * S(t * 1.7), armR=(-.18, .95, .3), armL=(-.18, -.95, -.3), ellR=.35, ellL=.35, beinR=.10, beinL=-.16, knieR=.35, knieL=.5); n.wurzel.rotation_euler = (-.16, 0, 0 if t >= a else .25); n.kopf.rotation_euler = (misch(.16, .10, x), .05 * (1 - x), 0)
        for o in n.nachtaugen: o.scale = (1.15, 1, max(.10, 1.1 * x)); o.hide_render = t < .9 * f
    z.cam(0, (0, .5, .2), (0, 20, .5), (0, 4.6, .3), (0, 20, .6), linse=30, kurve='lin')
    z.cam(a, (.35, 15.6, 2.25), (0, 20, 2.1), (.1, 16.5, 2.2), (0, 20, 2.12), linse=38)
    return pose
