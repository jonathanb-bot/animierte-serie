# Welt für Baugeschichten Folge 2 „Das Zebra-Schiff“: Hafen, Meer mit Wellen, Schiffe mit beliebig vielen Mustern, Rauch, U-Boot
# außen und innen, Torpedo mit Boxhandschuh, Periskop, Atelier mit Drehtisch, Strand. Alles aus Code (Häuser, Kran, Laternen aus welt_paris).
import bpy, bmesh, math, random, os
import numpy as np
from mathutils import Vector, Matrix
from werkzeug import (F, N, L, neues_mat, pbr, emission, leer, obj_aus_bm, obj_aus_daten, bm_box, bm_zyl, bm_rohr, bm_kugel, bm_ico, bm_torus,
                      bm_lathe, text, coll, AKTIV, sammlung, dunst)
import welt_paris as WP
from welt_paris import _teil, _verschiebe, _dreh

M = WP.M
R = random.Random(7)

# ---------------- Maße ----------------
WASSER = -2.4            # Wasserspiegel, der Kai liegt auf 0
SCHIFF_L, SCHIFF_B = 72.0, 11.0
UNTER = Vector((0, -900, 0))       # Unterwasser-Kulisse
UBOOT_INNEN = Vector((0, -1300, 0))
ATELIER = Vector((0, -1600, 0))
STRAND = Vector((-420, 60, 0))

BUNT = ("#f5f3ec", "#15171c", "#1f6fd1", "#ff8a1e")          # Weiß, Schwarz, Blau, Orange (wie im Text)
PALETTEN = [BUNT, ("#f5f3ec", "#15171c", "#2aa79a", "#f2c200"), ("#f5f3ec", "#1a1f33", "#d8392b", "#7fc4e8"), ("#f5f3ec", "#15171c", "#8a4fc0", "#ff9ac0"),
            ("#f5f3ec", "#15171c", "#3fa34d", "#bfe06a"), ("#f5f3ec", "#15171c", "#1f4fa8", "#8fd0f0"), ("#f5f3ec", "#2a1c18", "#e0592a", "#ffd23a")]


def _lin(hexfarbe):
    return np.array(F(hexfarbe)[:3], dtype=np.float32)


# ======================= Muster =======================
def muster_bild(name, seed=0, palette=BUNT, w=2048, h=768, fest=None):
    """Tarnmuster nach Art der echten „Dazzle“-Schiffe: schräge Felder, jedes mit eigenen Streifen, Keilen oder Vollfläche.
    Koordinaten in Metern (Schiffslänge × Höhe), deshalb überall gleich dicke Streifen. Gibt ein Blender-Bild zurück."""
    rr = random.Random(seed)
    X, Z = np.meshgrid(np.linspace(-SCHIFF_L / 2, SCHIFF_L / 2, w, dtype=np.float32), np.linspace(-3.0, 24.0, h, dtype=np.float32))
    farben = [_lin(c) for c in palette]
    bild_ = np.empty((h, w, 3), dtype=np.float32)
    felder = fest or None
    if felder is None:
        felder = []
        x = -SCHIFF_L / 2 - 6
        while x < SCHIFF_L / 2 + 6:
            br = rr.uniform(7.0, 13.0)
            art = rr.choice(("streifen", "streifen", "keil", "voll"))
            a, b = rr.sample(range(4), 2)
            if art == "voll" and felder and felder[-1][2] == "voll":
                art = "streifen"
            felder.append((x, rr.uniform(-1.1, 1.1), art, rr.uniform(-75, 75), rr.uniform(1.3, 2.6), a, b))
            x += br
    bild_[:] = farben[felder[0][5]]
    for (x0, schraeg, art, winkel, breite, a, b) in felder:
        mask = X > x0 + schraeg * (Z - 6.0)
        if art == "voll":
            feld = np.zeros_like(X, dtype=bool)
        elif art == "keil":          # Zacken: Streifen, die an einer waagrechten Linie umknicken
            t = X * 0.75 + np.abs(Z - 6.5) * math.tan(math.radians(abs(winkel) * 0.7 + 18))
            feld = (np.floor(t / breite) % 2) == 1
        else:
            wi = math.radians(winkel)
            t = X * math.cos(wi) + Z * math.sin(wi)
            feld = (np.floor(t / breite) % 2) == 1
        bild_[mask] = np.where(feld[..., None], farben[b], farben[a])[mask]
    # falsche Bugwelle: geschwungener weißer Bogen vorn mit dunkler Kante (sah auf echten Schiffen so aus, als führe es schneller)
    d = Z - (0.6 + 0.022 * np.clip(SCHIFF_L / 2 - 1.5 - X, 0, None) ** 2)
    vorn = X > SCHIFF_L / 2 - 17
    bild_[vorn & (d < 0) & (d > -1.5)] = farben[0]
    bild_[vorn & (d >= 0) & (d < 0.45)] = farben[1]
    im = bpy.data.images.new(name, w, h, alpha=False, float_buffer=False)
    im.colorspace_settings.name = 'sRGB'
    srgb = np.where(bild_ <= 0.0031308, bild_ * 12.92, 1.055 * np.power(np.clip(bild_, 0, 1), 1 / 2.4) - 0.055)
    px = np.ones((h, w, 4), dtype=np.float32)
    px[..., :3] = srgb
    im.pixels.foreach_set(px.ravel())
    im.pack()
    return im


# Hand gesetztes Hauptmuster für dein Schiff: groß, sofort lesbar, alle vier Farben (x0, Schräge, Art, Winkel, Breite, Farbe a, Farbe b)
HAUPTMUSTER = [(-44, 0.0, "streifen", 35, 2.2, 0, 1), (-24, 0.8, "keil", 40, 2.3, 3, 1), (-11, -0.9, "streifen", -50, 1.9, 0, 2),
               (1, 0.7, "voll", 0, 1, 3, 3), (6, 0.7, "streifen", 60, 2.0, 0, 1), (17, -0.8, "keil", 55, 2.1, 2, 0), (27, 0.6, "streifen", -35, 1.8, 1, 3)]


def mat_muster(name, im, grund="#98a4ac"):
    """Muster seitlich aufs Schiff projiziert (Objektkoordinaten x, z). Wert-Node „Front“: bis dahin ist gemalt (−1 nichts … 2 alles)."""
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.42)
    tc = N(nt, 'ShaderNodeTexCoord')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, tc.outputs['Object'], sep.inputs[0])
    u = N(nt, 'ShaderNodeMapRange')
    u.inputs['From Min'].default_value, u.inputs['From Max'].default_value = -SCHIFF_L / 2, SCHIFF_L / 2
    L(nt, sep.outputs['X'], u.inputs['Value'])
    v = N(nt, 'ShaderNodeMapRange')
    v.inputs['From Min'].default_value, v.inputs['From Max'].default_value = -3.0, 24.0
    L(nt, sep.outputs['Z'], v.inputs['Value'])
    uv = N(nt, 'ShaderNodeCombineXYZ')
    L(nt, u.outputs['Result'], uv.inputs[0])
    L(nt, v.outputs['Result'], uv.inputs[1])
    tx = N(nt, 'ShaderNodeTexImage')
    tx.image = im
    tx.extension = 'EXTEND'
    tx.interpolation = 'Linear'
    L(nt, uv.outputs[0], tx.inputs['Vector'])
    # Malfront mit Zacken
    zz = N(nt, 'ShaderNodeMath', _operation='PINGPONG')
    L(nt, sep.outputs['Z'], zz.inputs[0])
    zz.inputs[1].default_value = 1.6
    zs = N(nt, 'ShaderNodeMath', _operation='MULTIPLY_ADD')
    L(nt, zz.outputs[0], zs.inputs[0])
    zs.inputs[1].default_value = 0.035
    L(nt, u.outputs['Result'], zs.inputs[2])
    front = N(nt, 'ShaderNodeValue')
    front.name = "Front"
    front.outputs[0].default_value = 2.0
    lt = N(nt, 'ShaderNodeMath', _operation='LESS_THAN')
    L(nt, zs.outputs[0], lt.inputs[0])
    L(nt, front.outputs[0], lt.inputs[1])
    mix = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, lt.outputs[0], mix.inputs['Factor'])
    mix.inputs[6].default_value = F(grund)
    L(nt, tx.outputs['Color'], mix.inputs[7])
    L(nt, dunst(nt, mix.outputs[2], start=150, ende=1500, staerke=0.55, farbe="#a9d0ee"), p.inputs['Base Color'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def front(material, wert):
    material.node_tree.nodes["Front"].outputs[0].default_value = wert


# ======================= Materialien =======================
def mat_meer():
    """Wasser: türkis bis tiefblau, bewegte Wellen als Relief, kleine weiße Schaumkämme. Wert-Node „Zeit“."""
    m, nt, out = neues_mat("Meer")
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.12)
    p.inputs['Specular IOR Level'].default_value = 0.55
    geo = N(nt, 'ShaderNodeNewGeometry')
    zeit = N(nt, 'ShaderNodeValue')
    zeit.name = "Zeit"

    def wellen(skala, tempo, detail=2.0, dehn=(1.0, 1.0, 1.0)):
        mp = N(nt, 'ShaderNodeMapping')
        mp.inputs['Scale'].default_value = dehn
        L(nt, geo.outputs['Position'], mp.inputs['Vector'])
        n = N(nt, 'ShaderNodeTexNoise', _noise_dimensions='4D', Scale=skala, Detail=detail)
        L(nt, mp.outputs[0], n.inputs['Vector'])
        mul = N(nt, 'ShaderNodeMath', _operation='MULTIPLY')
        L(nt, zeit.outputs[0], mul.inputs[0])
        mul.inputs[1].default_value = tempo
        L(nt, mul.outputs[0], n.inputs['W'])
        return n.outputs['Fac']
    w1, w2 = wellen(0.09, 0.22, 2.0, (1.0, 1.8, 1.0)), wellen(0.55, 0.5, 3.0, (1.0, 1.6, 1.0))
    su = N(nt, 'ShaderNodeMath', _operation='MULTIPLY_ADD')
    L(nt, w2, su.inputs[0])
    su.inputs[1].default_value = 0.35
    L(nt, w1, su.inputs[2])
    bp = N(nt, 'ShaderNodeBump', Strength=0.55, Distance=1.1)
    L(nt, su.outputs[0], bp.inputs['Height'])
    L(nt, bp.outputs[0], p.inputs['Normal'])
    # Farbe: Wellental tief, Kamm heller
    mr = N(nt, 'ShaderNodeMapRange')
    mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value = 0.52, 0.86
    L(nt, su.outputs[0], mr.inputs['Value'])
    c = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, mr.outputs['Result'], c.inputs['Factor'])
    c.inputs[6].default_value, c.inputs[7].default_value = F("#1667ac"), F("#3fb2cc")
    # Schaumkämme
    fo = N(nt, 'ShaderNodeMapRange')
    fo.inputs['From Min'].default_value, fo.inputs['From Max'].default_value = 0.865, 0.885
    L(nt, su.outputs[0], fo.inputs['Value'])
    cs = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, fo.outputs['Result'], cs.inputs['Factor'])
    L(nt, c.outputs[2], cs.inputs[6])
    cs.inputs[7].default_value = F("#eaf7fb")
    ton = N(nt, 'ShaderNodeMix', _data_type='RGBA')          # „graues Meer“ für den Rivalen
    ton.name = "Grauton"
    ton.inputs['Factor'].default_value = 0.0
    L(nt, cs.outputs[2], ton.inputs[6])
    ton.inputs[7].default_value = F("#8b9ca8")
    L(nt, dunst(nt, ton.outputs[2], start=180, ende=1700, staerke=0.75, farbe="#a9d0ee"), p.inputs['Base Color'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_gischt():
    return pbr("Gischt", F("#f4fbfd"), 0.7, emission=F("#dff1f8"), estaerke=0.25)


def materialien():
    WP.materialien()
    M["meer"] = mat_meer()
    M["gischt"] = mat_gischt()
    M["muster"] = mat_muster("MusterDu", muster_bild("MusterDu", 1, BUNT, fest=HAUPTMUSTER))
    M["muster_n"] = [mat_muster("Muster%d" % i, muster_bild("Muster%d" % i, 20 + i * 7, PALETTEN[(i + 1) % len(PALETTEN)], 1024, 384)) for i in range(6)]
    M["grau_schiff"] = pbr("GrauSchiff", F("#8597a3"), 0.6)
    M["deck"] = pbr("Deck", F("#c08a54"), 0.7)
    M["rostrot"] = pbr("Rostrot", F("#8e3322"), 0.7)
    M["scheibe"] = pbr("Scheibe", F("#22384a"), 0.08, 0.5)
    M["boot"] = pbr("BootWeiss", F("#f3efe4"), 0.5)
    M["ziegel"] = mat_ziegel("Ziegel", "#b5502f", "#a14526", "#d8b89a")
    M["ziegel2"] = mat_ziegel("Ziegel2", "#c98a4a", "#b97a3e", "#e6d2b0")
    M["dach_h"] = pbr("DachHafen", F("#6a3a2e"), 0.8)
    M["kai"] = mat_kai()
    M["kaimauer"] = mat_ziegel("Kaimauer", "#9a917f", "#8a8272", "#6f685a", br=1.4, ho=0.6)
    M["uboot"] = pbr("UBoot", F("#5d7280"), 0.45, 0.25)
    M["uboot_d"] = pbr("UBootD", F("#33434f"), 0.5, 0.25)
    M["handschuh"] = pbr("Handschuh", F("#e0261c"), 0.35)
    M["torpedo"] = pbr("Torpedo", F("#f2c200"), 0.3, 0.3)
    M["rauch_d"] = [pbr("RauchD%d" % i, F(c), 1.0, emission=F(c), estaerke=0.12) for i, c in enumerate(("#2c2a2e", "#3a373b", "#4a464a"))]
    M["rauch_h"] = [pbr("RauchH%d" % i, F(c), 1.0, emission=F(c), estaerke=0.2) for i, c in enumerate(("#d9dde0", "#c8ced3", "#e8ebed"))]
    M["sand"] = pbr("Sand", F("#ecd29a"), 0.95)
    M["farbe"] = [pbr("Farbe%d" % i, F(c), 0.2) for i, c in enumerate(BUNT)]
    M["maske"] = emission("Maske", (0.004, 0.005, 0.007, 1), 1.0)
    M["blase"] = pbr("Blase", F("#dff6ff"), 0.05, emission=F("#bfeaff"), estaerke=0.35)
    M["tang"] = pbr("Tang", F("#2f8f5a"), 0.7)
    return M


def mat_ziegel(name, f1, f2, fuge, br=0.5, ho=0.22):
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.85)
    tc = N(nt, 'ShaderNodeTexCoord')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, tc.outputs['Object'], sep.inputs[0])
    ad = N(nt, 'ShaderNodeMath', _operation='ADD')
    L(nt, sep.outputs['X'], ad.inputs[0])
    L(nt, sep.outputs['Y'], ad.inputs[1])
    uv = N(nt, 'ShaderNodeCombineXYZ')
    L(nt, ad.outputs[0], uv.inputs[0])
    L(nt, sep.outputs['Z'], uv.inputs[1])
    b = N(nt, 'ShaderNodeTexBrick', _offset=0.5, _squash=1.0)
    for k, v in (('Color1', F(f1)), ('Color2', F(f2)), ('Mortar', F(fuge)), ('Scale', 1.0), ('Mortar Size', 0.018), ('Mortar Smooth', 0.2), ('Bias', 0.0),
                 ('Brick Width', br), ('Row Height', ho)):
        b.inputs[k].default_value = v
    L(nt, uv.outputs[0], b.inputs['Vector'])
    L(nt, b.outputs['Color'], p.inputs['Base Color'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_kai():
    m = WP.mat_pflaster()
    m.name = "KaiPflaster"
    for n in m.node_tree.nodes:
        if n.type == 'TEX_BRICK':
            n.inputs['Color1'].default_value, n.inputs['Color2'].default_value, n.inputs['Mortar'].default_value = F("#cbb38c"), F("#bfa47a"), F("#e2d2b2")
            n.inputs['Brick Width'].default_value, n.inputs['Row Height'].default_value = 0.7, 0.35
    return m


# ======================= Meer =======================
class Meer:
    """Große glatte Fläche bis zum Horizont + bewegtes Netz in Kameranähe."""
    def __init__(self, groesse=360.0, n=180):
        obj_aus_bm("MeerWeit", bm_box(9000, 9000, 0.1, (0, 0, WASSER - 0.42)), M["meer"])
        self.n, self.g = n, groesse
        xs = np.linspace(-groesse / 2, groesse / 2, n + 1)
        X, Y = np.meshgrid(xs, xs)
        self.X, self.Y = X.ravel(), Y.ravel()
        v = np.zeros((len(self.X), 3), np.float32)
        v[:, 0], v[:, 1] = self.X, self.Y
        f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]
        self.ob = obj_aus_daten("MeerNah", [tuple(a) for a in v], f, M["meer"], glatt=True, loc=(0, 0, WASSER))
        self.v = v
        rand = np.minimum(1.0, (groesse / 2 - np.maximum(np.abs(self.X), np.abs(self.Y))) / 40.0)
        self.rand = np.clip(rand, 0, 1)

    def hoehe(self, x, y, t, amp=0.3):
        return amp * (0.5 * math.sin(0.28 * x + 0.9 * t) + 0.32 * math.sin(0.37 * y - 0.6 * t + 0.21 * x) + 0.18 * math.sin(0.7 * x + 0.5 * y + 1.6 * t))

    def setze(self, t, mitte, amp=0.3, grau=0.0):
        s = self.g / self.n
        mx, my = round(mitte[0] / s) * s, round(mitte[1] / s) * s
        self.ob.location = (mx, my, WASSER)
        x, y = self.X + mx, self.Y + my
        z = amp * (0.5 * np.sin(0.28 * x + 0.9 * t) + 0.32 * np.sin(0.37 * y - 0.6 * t + 0.21 * x) + 0.18 * np.sin(0.7 * x + 0.5 * y + 1.6 * t))
        self.v[:, 2] = z * self.rand - 0.41 * (1 - self.rand)
        me = self.ob.data
        me.vertices.foreach_set("co", self.v.ravel())
        me.update()
        M["meer"].node_tree.nodes["Zeit"].outputs[0].default_value = t
        M["meer"].node_tree.nodes["Grauton"].inputs['Factor'].default_value = grau


# ======================= Schiff =======================
def _rumpf(L_=SCHIFF_L, B_=SCHIFF_B, n=48):
    """Schiffsrumpf aus Spanten: senkrechter Bug (+x), rundes Heck, Sprung im Deck. Gibt (Rumpf, Unterwasserteil, Deck) zurück."""
    def halb(s):          # halbe Breite in Deckshöhe / Wasserlinie
        if s > 0.52:
            q = (s - 0.52) / 0.48
            return B_ / 2 * (1 - q ** 2.4), B_ / 2 * 0.95 * max(0.0, 1 - q ** 1.9)
        q = (0.52 - s) / 0.52
        return B_ / 2 * math.sqrt(max(0.0, 1 - (q ** 4.5))) , B_ / 2 * 0.95 * max(0.0, 1 - q ** 3.2)

    def deckhoehe(s):
        return 6.4 + (2.6 * ((s - 0.45) / 0.55) ** 2 if s > 0.45 else 1.0 * ((0.45 - s) / 0.45) ** 2)
    hb, ub, dk = bmesh.new(), bmesh.new(), bmesh.new()
    reihen, runter, deck = [], [], []
    for i in range(n + 1):
        s = i / n
        x = -L_ / 2 + L_ * s
        wd, ww = halb(s)
        wd, ww = max(wd, 0.05), max(ww, 0.04)
        zd = deckhoehe(s)
        profil = [(wd, zd), (wd * 0.6 + ww * 0.4, zd * 0.62), (ww * 0.8 + wd * 0.2, zd * 0.28), (ww, 0.35)]
        reihen.append([hb.verts.new((x, y, z)) for (y, z) in profil] + [hb.verts.new((x, -y, z)) for (y, z) in reversed(profil)])
        p2 = [(ww, 0.35), (ww * 0.92, -1.2), (ww * 0.5, -3.0)]
        runter.append([ub.verts.new((x, y, z)) for (y, z) in p2] + [ub.verts.new((x, -y, z)) for (y, z) in reversed(p2)])
        deck.append((dk.verts.new((x, wd * 0.97, zd - 0.75)), dk.verts.new((x, -wd * 0.97, zd - 0.75))))
    for i in range(n):
        for (reihe, bm) in ((reihen, hb), (runter, ub)):
            for j in range(len(reihe[0]) - 1):
                if reihe is reihen and j == 3:
                    continue
                bm.faces.new((reihe[i][j], reihe[i + 1][j], reihe[i + 1][j + 1], reihe[i][j + 1]))
        dk.faces.new((deck[i][0], deck[i][1], deck[i + 1][1], deck[i + 1][0]))
    for bm in (hb, ub, dk):
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return hb, ub, dk, halb, deckhoehe


class Schiff:
    """Dampfer um 1917, 72 m: Rumpf, Aufbau mit Brücke, drei Schornsteine, Masten, Rettungsboote, Lüfter, Bullaugen, zwei kleine Deckgeschütze."""
    def __init__(self, name, material, einfach=False, holz=True):
        g = self.g = leer(name)
        self.mat = material
        hb, ub, dk, halb, dh = _rumpf(n=28 if einfach else 48)
        self.halb, self.dh = halb, dh
        obj_aus_bm(name + "Rumpf", hb, material, glatt=True, parent=g)
        obj_aus_bm(name + "Unten", ub, M["rostrot"], glatt=True, parent=g)
        obj_aus_bm(name + "Deck", dk, M["deck"], parent=g)
        zd = 6.4 - 0.75
        b = bmesh.new()
        _teil(b, bm_box(24, 7.6, 3.4, (-3.0, 0, zd + 1.7)))           # Hauptaufbau
        _teil(b, bm_box(16, 6.6, 2.8, (0.0, 0, zd + 4.8)))
        _teil(b, bm_box(5.4, 9.6, 2.9, (8.2, 0, zd + 4.85)))          # Brücke, breiter als der Aufbau
        _teil(b, bm_box(3.6, 4.2, 1.8, (7.6, 0, zd + 7.2)))
        for x in (-10.5, -3.6, 3.3):                                    # Schornsteine
            _teil(b, _verschiebe(_dreh(bm_zyl(1.35, 1.25, 10.5, 24), math.radians(-6), 'Y'), (x, 0, zd + 9.4)))
        _teil(b, bm_box(7.0, 5.4, 1.9, (-27.0, 0, zd + 1.0)))          # Achterhaus
        _teil(b, bm_box(4.4, 4.4, 1.4, (18.5, 0, zd + 0.7)))           # Ladeluke vorn
        self.aufbau = obj_aus_bm(name + "Aufbau", b, material, parent=g)
        s = bmesh.new()
        for x in (-10.5, -3.6, 3.3):                                    # schwarze Schornsteinkappen
            _teil(s, _verschiebe(_dreh(bm_zyl(1.34, 1.34, 1.1, 24), math.radians(-6), 'Y'), (x - 0.52, 0, zd + 14.3)))
        for sy in (-1, 1):                                              # Fensterbänder
            for k in range(9):
                _teil(s, bm_box(1.0, 0.1, 0.8, (-13.0 + k * 2.3, sy * 3.82, zd + 2.2)))
            for k in range(4):
                _teil(s, bm_box(0.95, 0.1, 1.0, (6.45 + k * 1.2, sy * 4.82, zd + 5.4)))
        for k in range(7):
            _teil(s, bm_box(0.1, 1.05, 1.0, (10.92, -3.9 + k * 1.3, zd + 5.4)))
        if not einfach:
            for sy in (-1, 1):                                          # Bullaugen am Rumpf
                for k in range(22):
                    sx = 0.1 + 0.8 * k / 21
                    x = -SCHIFF_L / 2 + SCHIFF_L * sx
                    wd, ww = halb(sx)
                    z = dh(sx) * 0.62
                    _teil(s, _verschiebe(bm_zyl(0.27, 0.27, 0.12, 14, 'Y'), (x, sy * (wd * 0.6 + ww * 0.4 + 0.02), z)))
        obj_aus_bm(name + "Fenster", s, M["scheibe"], parent=g)
        h = bmesh.new()                                                 # Masten, Rahen, Reling, Davits
        for x in (22.0, -21.5):
            _teil(h, _verschiebe(bm_zyl(0.26, 0.15, 17.0, 10), (x, 0, zd + 8.5)))
            _teil(h, bm_box(0.14, 7.0, 0.14, (x, 0, zd + 12.4)))
            for (ax, sy) in ((x + 7, 1), (x + 7, -1), (x - 7, 1), (x - 7, -1)):
                _teil(h, bm_rohr([Vector((x, 0, zd + 16.5)), Vector((ax, sy * 4.2, zd + 0.6))], 0.035, 4))
        _teil(h, bm_rohr([Vector((22, 0, zd + 16.6)), Vector((-21.5, 0, zd + 16.6))], 0.035, 4))
        if not einfach:
            for sy in (-1, 1):
                for hh in (0.55, 1.05):
                    pts = [Vector((-SCHIFF_L / 2 + SCHIFF_L * q, sy * halb(q)[0] * 0.97, dh(q) + hh - 0.55)) for q in np.linspace(0.03, 0.97, 40)]
                    _teil(h, bm_rohr(pts, 0.03, 4))
        obj_aus_bm(name + "Mast", h, M["holz"] if holz else material, parent=g)
        r = bmesh.new()                                                 # Rettungsboote
        for sy in (-1, 1):
            for x in (-13.0, -6.5):
                k = bm_kugel(1.0, 16, 8, 2.6, 0.85, 0.75)
                for v in k.verts:
                    v.co.z = min(v.co.z, 0.12)
                _teil(r, _verschiebe(k, (x, sy * 4.5, zd + 4.5)))
        obj_aus_bm(name + "Boote", r, M["boot"], glatt=False, parent=g)
        k = bmesh.new()                                                 # Lüfter + Deckgeschütze
        for (x, y) in ((13.4, 2.6), (13.4, -2.6), (-17.5, 2.2), (-17.5, -2.2)):
            _teil(k, bm_rohr([Vector((x, y, zd)), Vector((x, y, zd + 2.2)), Vector((x + 0.35, y, zd + 2.7)), Vector((x + 0.9, y, zd + 2.75))], 0.38, 12))
        for (x, d) in ((28.0, 1), (-32.0, -1)):
            zz = dh((x + SCHIFF_L / 2) / SCHIFF_L) - 0.75
            _teil(k, _verschiebe(bm_zyl(0.9, 0.7, 0.9, 16), (x, 0, zz + 0.45)))
            _teil(k, bm_box(1.3, 2.2, 1.4, (x, 0, zz + 1.5)))
            _teil(k, _verschiebe(bm_zyl(0.16, 0.12, 4.2, 10, 'X'), (x + d * 2.2, 0, zz + 1.7)))
        obj_aus_bm(name + "Lueftung", k, material, parent=g)
        self.schlote = [Vector((x - 1.05, 0, zd + 14.9)) for x in (-10.5, -3.6, 3.3)]

    def setze(self, pos, dreh=0.0, t=0.0, wiegen=1.0):
        """pos = Mitte auf der Wasserlinie; dreh = Kurs (0 = Bug nach +x). Leichtes Stampfen und Rollen."""
        self.g.location = (pos[0], pos[1], WASSER - 0.35 + (pos[2] if len(pos) > 2 else 0) + 0.12 * wiegen * math.sin(t * 0.9))
        self.g.rotation_euler = (0.012 * wiegen * math.sin(t * 0.8 + 1), 0.006 * wiegen * math.sin(t * 0.6), dreh)

    def punkt(self, p):
        return Matrix.Translation(self.g.location) @ self.g.rotation_euler.to_matrix().to_4x4() @ Vector(p)


class Bugwelle:
    """Schaum: zwei Bugwellen-Keile und Kielwasser, flach auf dem Wasser (weiß, bewegt)."""
    def __init__(self, name, parent):
        self.g = leer(name, parent)
        self.teile = []
        rr = random.Random(3)
        for i in range(46):
            b = bm_ico(1.0, 2)
            for v in b.verts:
                v.co.z *= 0.35
            o = obj_aus_bm(name + "S", b, M["gischt"], glatt=True, parent=self.g)
            self.teile.append((o, rr.random(), rr.choice((-1, 1)), rr.random(), i % 3 != 0))

    def setze(self, t, tempo=1.0):
        for (o, ph, seite, zuf, bug) in self.teile:
            a = (t * 0.55 * tempo + ph) % 1.0
            if bug:      # vom Bug schräg nach hinten
                x = SCHIFF_L / 2 - 0.5 - 30 * a
                y = seite * (0.5 + 9.5 * a ** 0.8 + 0.6 * zuf)
                r = 0.35 + 0.9 * math.sin(math.pi * min(1, a * 1.15 + 0.08)) * (0.6 + 0.7 * zuf)
            else:        # Kielwasser
                x = -SCHIFF_L / 2 - 1 - 40 * a
                y = seite * (0.8 + 3.0 * zuf + 2.5 * a)
                r = (1.5 - 1.3 * a) * (0.6 + 0.6 * zuf)
            o.location = (x, y, 0.35)
            o.scale = (r * 1.7, r, r * 0.8)


class Rauch:
    """Rauchfahne aus weichen Kugeln: steigt, wächst, zieht mit dem Wind weg."""
    def __init__(self, name, n=70, dunkel=True, seed=1):
        self.g = leer(name)
        self.p = []
        rr = random.Random(seed)
        mats = M["rauch_d"] if dunkel else M["rauch_h"]
        for i in range(n):
            b = bm_ico(1.0, 2)
            for v in b.verts:
                v.co *= 1 + 0.09 * math.sin(v.co.x * 5 + i) * math.cos(v.co.y * 4 - i)
            o = obj_aus_bm(name + "P", b, mats[i % 3], glatt=True, parent=self.g)
            self.p.append((o, i / n, rr.uniform(-1, 1), rr.uniform(-1, 1)))

    def setze(self, t, quelle, wind=(-5.5, 1.2, 0.0), steig=5.0, dauer=6.0, r0=1.25, r1=4.8, ab=None):
        """ab: Zeitpunkt, ab dem es raucht (vorher nichts)."""
        for (o, ph, a, b) in self.p:
            u = (t / dauer + ph) % 1.0
            alt = u * dauer
            if ab is not None and t - alt < ab:
                o.scale = (0, 0, 0)
                continue
            r = (r0 + (r1 - r0) * u ** 0.8) * (0.85 + 0.2 * a)
            if u > 0.86:
                r *= max(0.0, (1 - u) / 0.14)
            if u < 0.04:
                r *= u / 0.04
            o.location = (quelle[0] + wind[0] * alt + a * (0.3 + 1.8 * u), quelle[1] + wind[1] * alt + b * (0.3 + 1.8 * u), quelle[2] + wind[2] * alt + steig * (u ** 0.75) * dauer * 0.28)
            o.scale = (r, r, r * 0.92)
            o.rotation_euler = (a * 3 + u, b * 3, u * 2)
