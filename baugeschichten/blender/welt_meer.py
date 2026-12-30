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


# ======================= Hafen =======================
SCHIFF_DU = (0.0, 8.7)          # deins liegt am Kai (Bug nach +x)
SCHIFF_RIV = (-92.0, 8.7)       # das graue dahinter


def lagerhaus(name, x, y, br=20.0, ti=16.0, h=8.5, mat=None, tor="#2f6f9e", dreh=math.pi, parent=None):
    g = leer(name, parent, loc=(x, y, 0), rot=(0, 0, dreh))
    mat = mat or M["ziegel"]
    b = bmesh.new()
    _teil(b, bm_box(br, ti, h, (0, ti / 2, h / 2)))
    gi = bmesh.new()
    v = [gi.verts.new(p) for p in ((-br / 2, 0, h), (br / 2, 0, h), (0, 0, h + br * 0.24), (-br / 2, ti, h), (br / 2, ti, h), (0, ti, h + br * 0.24))]
    gi.faces.new((v[0], v[1], v[2]))
    gi.faces.new((v[4], v[3], v[5]))
    _teil(b, gi)
    obj_aus_bm(name + "K", b, mat, parent=g)
    d = bmesh.new()
    for s in (-1, 1):
        w = [d.verts.new(p) for p in ((s * (br / 2 + 0.6), -0.6, h - 0.25), (0, -0.6, h + br * 0.24 + 0.12), (0, ti + 0.6, h + br * 0.24 + 0.12), (s * (br / 2 + 0.6), ti + 0.6, h - 0.25))]
        d.faces.new(w)
    bmesh.ops.solidify(d, geom=d.faces[:], thickness=0.25)
    obj_aus_bm(name + "D", d, M["dach_h"], parent=g)
    tm = pbr(name + "Tor", F(tor), 0.6)
    for tx in (-br * 0.24, br * 0.24):
        obj_aus_bm(name + "Tor", bm_box(4.4, 0.2, 5.0, (tx, -0.08, 2.5)), tm, parent=g)
        for k in range(4):
            obj_aus_bm(name + "TorL", bm_box(0.08, 0.06, 5.0, (tx - 1.65 + k * 1.1, -0.2, 2.5)), M["rahmen"], parent=g)
        obj_aus_bm(name + "TorS", bm_box(4.8, 0.3, 0.35, (tx, -0.1, 5.2)), M["rahmen"], parent=g)
    for tx in (-br * 0.3, 0, br * 0.3):
        obj_aus_bm(name + "Fen", bm_box(1.6, 0.14, 1.3, (tx, -0.05, 6.8)), M["fenster"], parent=g)
        obj_aus_bm(name + "FenR", bm_box(1.8, 0.1, 0.14, (tx, -0.12, 6.1)), M["rahmen"], parent=g)
    obj_aus_bm(name + "Rund", _verschiebe(bm_zyl(0.9, 0.9, 0.2, 24, 'Y'), (0, -0.05, h + br * 0.1)), M["fenster"], parent=g)
    return g


def leuchtturm(x, y):
    g = leer("Leuchtturm", loc=(x, y, WASSER))
    b = bm_ico(7.0, 3)
    for v in b.verts:
        v.co.z = max(-1.0, v.co.z * 0.35)
        v.co *= 1 + 0.12 * math.sin(v.co.x * 1.7) * math.cos(v.co.y * 1.3)
    obj_aus_bm("LFels", b, M["beton"], parent=g)
    rot, weiss = pbr("LRot", F("#d8261c"), 0.5), M["weiss"]
    for k in range(6):
        r0, r1 = 2.5 - 0.2 * k, 2.5 - 0.2 * (k + 1)
        obj_aus_bm("LTurm", _verschiebe(bm_zyl(r0, r1, 3.2, 28), (0, 0, 3.4 + k * 3.2)), rot if k % 2 == 0 else weiss, glatt=True, parent=g)
    obj_aus_bm("LGal", _verschiebe(bm_zyl(1.9, 1.9, 0.3, 28), (0, 0, 21.2)), M["eisen"], parent=g)
    obj_aus_bm("LLicht", _verschiebe(bm_zyl(0.95, 0.95, 1.9, 20), (0, 0, 22.3)), M["lampe"], parent=g)
    obj_aus_bm("LDach", _verschiebe(bm_zyl(1.45, 0.1, 1.3, 20), (0, 0, 23.9)), rot, parent=g)
    return g


def eimer(name, farbe_mat, loc, parent=None, s=1.0):
    g = leer(name, parent, loc=loc)
    g.scale = (s, s, s)
    obj_aus_bm(name + "E", bm_lathe([(0.16, 0.0), (0.21, 0.42), (0.23, 0.42), (0.23, 0.45), (0.2, 0.45), (0.2, 0.36), (0.0, 0.36)], 20), M["stahl_weiss"], glatt=True, parent=g)
    obj_aus_bm(name + "F", _verschiebe(bm_zyl(0.195, 0.195, 0.03, 20), (0, 0, 0.39)), farbe_mat, parent=g)
    k = bm_kugel(0.07, 10, 6, 0.8, 0.35, 1.5)
    obj_aus_bm(name + "T", _verschiebe(k, (0.05, -0.215, 0.3)), farbe_mat, glatt=True, parent=g)
    return g


class Hafen:
    def __init__(self):
        g = self.g = leer("Hafen")
        obj_aus_bm("Kai", bm_box(420, 90, 0.3, (10, -45.0, -0.15)), M["kai"], parent=g)
        obj_aus_bm("KaiMauer", bm_box(420, 0.8, 8.0, (10, -0.4, -4.05)), M["kaimauer"], parent=g)
        obj_aus_bm("KaiKante", bm_box(420, 0.9, 0.25, (10, -0.45, 0.06)), M["beton"], parent=g)
        rr = random.Random(5)
        for i in range(24):
            x = -150 + i * 13.0
            obj_aus_bm("Poller", bm_lathe([(0.0, 0.0), (0.32, 0.0), (0.2, 0.2), (0.18, 0.55), (0.34, 0.68), (0.34, 0.82), (0.0, 0.9)], 16), M["eisen"], glatt=True, parent=g, loc=(x, -1.4, 0.1))
        farben = ["#2f6f9e", "#3f8f5a", "#c9402e", "#e0a030"]
        for i, x in enumerate((-128, -104, -80, -56, -32, -8, 16, 40, 64, 88, 112, 136)):
            if i % 3 == 2:
                h = WP.haus("HHaus%d" % i, 21.0, etagen=3 + i % 2, farbe=i, laden=True)
                h.parent = g
                h.location, h.rotation_euler = (x, -46, 0), (0, 0, math.pi)
            else:
                lagerhaus("Lager%d" % i, x, -46, 21.0, 16.0, 8.0 + (i % 2) * 1.5, M["ziegel"] if i % 2 else M["ziegel2"], farben[i % 4], parent=g)
        for i, x in enumerate((-66, -20, 26, 72)):
            l = WP.laterne("HLat%d" % i, x, -8.5)
            l.parent = g
        self.kraene = []
        for (x, d) in ((-44.0, 1.9), (52.0, 1.25)):
            k = WP.Kran("HKran%d" % len(self.kraene), x, -17, 30, 30, d)
            k.g.scale = (0.72, 0.72, 0.72)
            k.g.parent = g
            self.kraene.append(k)
        # Kisten, Fässer, Tauwerk
        for (x, y, n) in ((-30, -12, 5), (34, -13, 6), (-62, -10, 4), (62, -11, 5), (12, -21, 6)):
            for k in range(n):
                s = rr.uniform(0.9, 1.4)
                px, py, pz = x + rr.uniform(-2.2, 2.2), y + rr.uniform(-1.6, 1.6), 0.0
                if k >= n - 2:
                    px, py, pz = x + (k - n + 1.5) * 1.1, y, 1.15
                o = obj_aus_bm("Kiste", bm_box(s, s, s, (0, 0, s / 2)), M["holz"], parent=g, loc=(px, py, pz), rot=(0, 0, rr.uniform(-0.4, 0.4)))
                for zz in (0.12, 0.88):
                    obj_aus_bm("KisteL", bm_box(s + 0.04, s + 0.04, 0.1, (0, 0, zz * s)), M["rinde"], parent=o)
        for (x, y) in ((-26, -9), (-25.1, -9.6), (30, -9.5), (31, -9.1), (66, -8.8)):
            obj_aus_bm("Fass", bm_lathe([(0.0, 0.0), (0.36, 0.0), (0.45, 0.3), (0.45, 0.8), (0.36, 1.1), (0.0, 1.1)], 20), M["terracotta"], glatt=True, parent=g, loc=(x, y, 0))
        for (x, y) in ((-14, -3.2), (18, -3.0), (-70, -3.2)):
            for k in range(4):
                obj_aus_bm("Tau", bm_torus(0.62 - 0.04 * k, 0.09, 28, 8), M["torte"], glatt=True, parent=g, loc=(x, y, 0.1 + k * 0.15))
        # Wimpelkette über den Kai (Farbe im Bild)
        for (xa, xb) in ((-66, -20), (-20, 26), (26, 72)):
            pts = [Vector((xa + (xb - xa) * u, -8.5, 4.3 - 1.5 * math.sin(math.pi * u))) for u in np.linspace(0, 1, 24)]
            obj_aus_bm("Wimpelseil", bm_rohr(pts, 0.02, 4), M["eisen"], parent=g)
            for k in range(1, 23):
                p = pts[k]
                b = bmesh.new()
                b.faces.new([b.verts.new(q) for q in ((p.x - 0.28, p.y, p.z), (p.x + 0.28, p.y, p.z), (p.x, p.y, p.z - 0.6))])
                obj_aus_bm("Wimpel", b, M["konfetti"][k % 5], parent=g)
        leuchtturm(120, 62).parent = g
        # Schild „TARNFARBEN-TEST“
        self.schild = leer("TestSchild", g, loc=(20, -4.2, 0))
        for s in (-1, 1):
            obj_aus_bm("SPfosten", bm_box(0.14, 0.14, 3.6, (s * 2.7, 0, 1.8)), M["holz"], parent=self.schild)
        obj_aus_bm("STafel", bm_box(5.6, 0.1, 1.25, (0, -0.1, 3.05)), M["blau"], parent=self.schild)
        text("SText1", "TARNFARBEN", 0.56, M["weiss"], parent=self.schild, loc=(0, -0.17, 3.26), rot=(math.pi / 2, 0, 0), tiefe=0.01)
        text("SText2", "GROSSER TEST", 0.36, M["gelb_schrift"], parent=self.schild, loc=(0, -0.17, 2.74), rot=(math.pi / 2, 0, 0), tiefe=0.01)


class Malerbrett:
    """Brett an zwei Tauen vor der Bordwand, darauf Farbeimer."""
    def __init__(self, name="Malerbrett"):
        self.g = leer(name)
        obj_aus_bm(name + "B", bm_box(3.6, 0.55, 0.09, (0, 0, -0.045)), M["holz"], parent=self.g)
        for s in (-1, 1):
            obj_aus_bm(name + "S", bm_zyl(0.035, 0.035, 9.0, 6), M["torte"], parent=self.g, loc=(s * 1.55, 0.18, 4.5))
            obj_aus_bm(name + "K", bm_torus(0.12, 0.04, 14, 6, 'Y'), M["torte"], parent=self.g, loc=(s * 1.55, 0.05, 0.02))
        for k, x in enumerate((-1.25, -0.8, 0.95, 1.3)):
            eimer(name + "E%d" % k, M["farbe"][(1, 0, 3, 2)[k]], (x, 0.02, 0.0), self.g, 0.8)


class Zeitung2:
    """Zeitungsblatt mit freiem Text und Schiffsbild im Zebra-Muster."""
    def __init__(self, name, kopf, titel):
        g = self.g = leer(name)
        mt = M["tinte"]
        obj_aus_bm(name + "Blatt", bm_box(1.0, 0.01, 1.35), M["papier"], parent=g)
        text(name + "Kopf", kopf, 0.12, mt, parent=g, loc=(0, -0.008, 0.57), rot=(math.pi / 2, 0, 0), serif=True)
        obj_aus_bm(name + "Linie", bm_box(0.9, 0.004, 0.01), mt, parent=g, loc=(0, -0.007, 0.49))
        for k, (t_, gr) in enumerate(titel):
            text(name + "T%d" % k, t_, gr, mt, parent=g, loc=(0, -0.009, 0.39 - k * 0.135), rot=(math.pi / 2, 0, 0))
        zb = 0.39 - len(titel) * 0.135 - 0.17
        obj_aus_bm(name + "Bild", bm_box(0.84, 0.004, 0.42), pbr(name + "BildG", F("#bfe0ee"), 0.9), parent=g, loc=(0, -0.007, zb))
        # kleines Schiff als Zeichnung mit schrägen Streifen
        b1, b2 = bmesh.new(), bmesh.new()
        rumpf = [(-0.34, -0.06), (0.36, -0.06), (0.4, 0.05), (-0.37, 0.03)]
        for (bm_, y) in ((b1, -0.011),):
            bm_.faces.new([bm_.verts.new((x, y, z)) for (x, z) in rumpf])
            bm_.faces.new([bm_.verts.new((x, y, z)) for (x, z) in ((-0.16, 0.03), (0.16, 0.04), (0.16, 0.1), (-0.16, 0.1))])
            for x in (-0.08, 0.0, 0.08):
                bm_.faces.new([bm_.verts.new((x + dx, y, z)) for (dx, z) in ((-0.02, 0.1), (0.02, 0.1), (0.012, 0.19), (-0.028, 0.19))])
        for k in range(9):
            x = -0.33 + k * 0.08
            b2.faces.new([b2.verts.new((x + dx, -0.012, z)) for (dx, z) in ((0.0, -0.058), (0.035, -0.058), (0.075, 0.03), (0.04, 0.03))])
        obj_aus_bm(name + "Schiff", b1, M["weiss"], parent=g, loc=(0, 0, zb - 0.02))
        obj_aus_bm(name + "Streif", b2, M["schwarz"], parent=g, loc=(0, 0, zb - 0.02))
        obj_aus_bm(name + "Welle", bm_rohr([Vector((-0.4 + 0.8 * i / 30, 0, 0.012 * math.sin(i * 1.3))) for i in range(31)], 0.008, 5), M["blau"], parent=g, loc=(0, -0.012, zb - 0.1))
        gr = pbr(name + "Grau", F("#7a7262"), 0.9)
        z = zb - 0.27
        while z > -0.63:
            for s in (-1, 1):
                obj_aus_bm(name + "Spalte", bm_box(0.4, 0.004, 0.018), gr, parent=g, loc=(s * 0.22, -0.007, z))
            z -= 0.04


# ======================= U-Boot, Torpedo, Periskop =======================
class UBoot:
    def __init__(self, name="UBoot"):
        g = self.g = leer(name)
        prof = []
        L_ = 46.0
        for i in range(33):
            s = i / 32
            r = 2.5 * math.sqrt(max(0.0, 1 - abs(2 * s - 1) ** 3.2))
            prof.append((max(r, 0.03), -L_ / 2 + L_ * s))
        b = bm_lathe(prof, 28)
        for v in b.verts:
            v.co.x, v.co.y, v.co.z = v.co.z, v.co.y, v.co.x
        obj_aus_bm(name + "Rumpf", b, M["uboot"], glatt=True, parent=g)
        d = bmesh.new()
        _teil(d, bm_box(34, 1.7, 0.5, (0, 0, 2.55)))
        t = bm_zyl(1.0, 1.0, 3.2, 28)
        for v in t.verts:
            v.co.x *= 2.9
            v.co.y *= 1.15
        _teil(d, _verschiebe(t, (1.5, 0, 4.2)))
        _teil(d, bm_box(0.35, 3.6, 1.4, (-21.0, 0, 0)))
        _teil(d, bm_box(1.8, 0.3, 3.4, (-21.6, 0, 0)))
        obj_aus_bm(name + "Turm", d, M["uboot_d"], glatt=False, parent=g)
        p = bmesh.new()
        _teil(p, _verschiebe(bm_zyl(0.13, 0.13, 4.4, 12), (2.4, 0, 7.6)))
        _teil(p, _verschiebe(bm_zyl(0.17, 0.17, 0.7, 14), (2.4, 0, 9.7)))
        obj_aus_bm(name + "Peri", p, M["eisen"], parent=g)
        for s in (-1, 1):
            text(name + "Nr", "TEST 1", 1.0, M["weiss"], parent=g, loc=(1.5, s * 1.19, 4.4), rot=(math.pi / 2, 0, 0 if s < 0 else math.pi), tiefe=0.01)
        for s in (-1, 1):       # lustiges Bullauge vorn
            obj_aus_bm(name + "Bull", _verschiebe(bm_zyl(0.55, 0.55, 0.2, 24, 'Y'), (14.0, s * 2.12, 0.55)), M["gold"], parent=g)
            obj_aus_bm(name + "BullG", _verschiebe(bm_zyl(0.42, 0.42, 0.24, 24, 'Y'), (14.0, s * 2.12, 0.55)), M["scheibe"], parent=g)
        self.schraube = leer(name + "Schraube", g, loc=(-23.2, 0, 0))
        for k in range(3):
            o = obj_aus_bm(name + "Bl", bm_box(0.12, 0.5, 1.5, (0, 0, 0.75)), M["gold"], parent=self.schraube, rot=(k * 2 * math.pi / 3, 0, 0))

    def setze(self, pos, dreh=0.0, t=0.0):
        self.g.location, self.g.rotation_euler = pos, (0, 0, dreh)
        self.schraube.rotation_euler = (t * 14, 0, 0)


class Torpedo:
    """Übungstorpedo: gelb, Aufschrift ÜBUNG, vorn ein roter Boxhandschuh. Fährt nach +x (lokal)."""
    def __init__(self, name="Torpedo"):
        g = self.g = leer(name)
        self.innen = leer(name + "I", g)
        b = bm_lathe([(0.03, -2.6), (0.2, -2.45), (0.36, -1.9), (0.42, -1.2), (0.42, 1.7), (0.34, 1.95), (0.0, 1.95)], 24)
        for v in b.verts:
            v.co.x, v.co.y, v.co.z = v.co.z, v.co.y, v.co.x
        obj_aus_bm(name + "K", b, M["torpedo"], glatt=True, parent=self.innen)
        for x in (-1.25, 1.55):
            obj_aus_bm(name + "Ring", _verschiebe(bm_torus(0.425, 0.035, 24, 8, 'X'), (x, 0, 0)), M["schwarz"], parent=self.innen)
        for s in (-1, 1):
            text(name + "T", "ÜBUNG", 0.5, M["schwarz"], parent=self.innen, loc=(0.1, s * 0.425, 0.0), rot=(math.pi / 2, 0, 0 if s < 0 else math.pi), tiefe=0.005)
        obj_aus_bm(name + "Bund", _verschiebe(bm_zyl(0.36, 0.4, 0.5, 20, 'X'), (2.15, 0, 0)), M["weiss"], glatt=True, parent=self.innen)
        h = bm_kugel(0.62, 24, 16, 1.1, 0.95, 0.95)
        for v in h.verts:
            if v.co.x > 0.35:
                v.co.x = 0.35 + (v.co.x - 0.35) * 0.55
        obj_aus_bm(name + "Hand", _verschiebe(h, (2.85, 0, 0)), M["handschuh"], glatt=True, parent=self.innen)
        obj_aus_bm(name + "Daumen", _verschiebe(bm_kugel(0.27, 16, 10, 1.5, 0.85, 0.85), (2.85, 0.0, 0.62)), M["handschuh"], glatt=True, parent=self.innen)
        for w in range(4):
            o = obj_aus_bm(name + "Fl", bm_box(0.5, 0.05, 0.55, (0, 0, 0.45)), M["schwarz"], parent=self.innen, loc=(-2.25, 0, 0), rot=(w * math.pi / 2 + math.pi / 4, 0, 0))
        self.schraube = leer(name + "S", self.innen, loc=(-2.7, 0, 0))
        for k in range(3):
            obj_aus_bm(name + "Bl", bm_box(0.06, 0.16, 0.42, (0, 0, 0.22)), M["gold"], parent=self.schraube, rot=(k * 2 * math.pi / 3, 0, 0))

    def setze(self, pos, dreh=0.0, t=0.0, neig=0.0):
        self.g.location, self.g.rotation_euler = pos, (0, -neig, dreh)
        self.innen.rotation_euler = (0.12 * math.sin(t * 3), 0, 0)
        self.schraube.rotation_euler = (t * 25, 0, 0)


class Blasen:
    def __init__(self, name="Blasen", n=44):
        rr = random.Random(9)
        self.p = []
        self.g = leer(name)
        for i in range(n):
            o = obj_aus_bm(name + "B", bm_kugel(1.0, 14, 10), M["blase"], glatt=True, parent=self.g)
            self.p.append((o, i / n, rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(0.05, 0.17)))

    def setze(self, t, quelle, richtung, tempo=7.0, dauer=2.0, steig=1.0):
        d = Vector(richtung).normalized()
        for (o, ph, a, b, r) in self.p:
            u = (t / dauer + ph) % 1.0
            alt = u * dauer
            q = Vector(quelle) - d * (tempo * alt) + Vector((a * 0.35 * (0.3 + u), b * 0.35 * (0.3 + u), steig * alt * alt * 0.5 + b * 0.2))
            o.location = q
            k = r * (0.4 + 1.1 * u) * (1 if u < 0.85 else (1 - u) / 0.15)
            o.scale = (k, k, k)


class Periskop:
    """Rohr aus dem Wasser mit Glasauge und Schaumring."""
    def __init__(self, name="Periskop"):
        g = self.g = leer(name)
        self.rohr = leer(name + "R", g)
        obj_aus_bm(name + "Z", _verschiebe(bm_zyl(0.2, 0.2, 4.0, 24), (0, 0, -1.6)), M["uboot_d"], glatt=True, parent=self.rohr)
        obj_aus_bm(name + "Ring", _verschiebe(bm_torus(0.21, 0.04, 24, 8), (0, 0, 0.3)), M["gold"], glatt=True, parent=self.rohr)
        k = bm_box(0.52, 0.62, 0.5, (0, -0.04, 0.66))
        o = obj_aus_bm(name + "Kopf", k, M["uboot_d"], parent=self.rohr)
        WZbevel(o, 0.08)
        obj_aus_bm(name + "Linse", _verschiebe(bm_zyl(0.2, 0.2, 0.1, 28, 'Y'), (0, -0.36, 0.67)), M["gold"], glatt=True, parent=self.rohr)
        obj_aus_bm(name + "Glas", _verschiebe(bm_zyl(0.165, 0.165, 0.13, 28, 'Y'), (0, -0.36, 0.67)), M["scheibe"], parent=self.rohr)
        obj_aus_bm(name + "Glanz", _verschiebe(bm_kugel(0.04, 10, 8, 1, 0.3, 1), (-0.06, -0.43, 0.73)), M["weiss"], glatt=True, parent=self.rohr)
        self.schaum = []
        for i in range(12):
            a = i * 2 * math.pi / 12
            b = bm_ico(1.0, 2)
            self.schaum.append((obj_aus_bm(name + "Sch", b, M["gischt"], glatt=True, parent=g), a))

    def setze(self, pos, dreh, hoch, t):
        """hoch: Höhe des Kopfes über dem Wasser (0 = untergetaucht)."""
        self.g.location = pos
        self.rohr.location = (0, 0, hoch - 0.9)
        self.rohr.rotation_euler = (0, 0, dreh)
        for i, (o, a) in enumerate(self.schaum):
            r = 0.42 + 0.1 * math.sin(t * 3 + i * 2)
            o.location = (math.cos(a) * r, math.sin(a) * r, 0.02)
            s = 0.13 + 0.05 * math.sin(t * 4 + i * 1.7)
            o.scale = (s * 1.3, s * 1.3, s * 0.5) if hoch > 0.05 else (0, 0, 0)


def WZbevel(ob, breite):
    from werkzeug import bevel
    bevel(ob, breite, 3)


class PeriskopMaske:
    """Schwarze Blende mit rundem Ausschnitt, Fadenkreuz und Skala – klebt vor der Kamera."""
    def __init__(self, name="Maske"):
        g = self.g = leer(name)
        n = 96
        b = bmesh.new()
        innen = [b.verts.new((math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n), 0)) for i in range(n)]
        aussen = [b.verts.new((9 * math.cos(2 * math.pi * i / n), 9 * math.sin(2 * math.pi * i / n), 0)) for i in range(n)]
        for i in range(n):
            b.faces.new((innen[i], innen[(i + 1) % n], aussen[(i + 1) % n], aussen[i]))
        obj_aus_bm(name + "B", b, M["maske"], parent=g)
        rand = emission(name + "Rand", F("#27313a"), 1.0)
        obj_aus_bm(name + "R", bm_torus(1.0, 0.022, 96, 6), rand, parent=g)
        li = bmesh.new()
        for (sx, sy, px, py) in ((0.78, 0.008, 0.57, 0), (0.78, 0.008, -0.57, 0), (0.008, 0.78, 0, 0.57), (0.008, 0.78, 0, -0.57)):
            _teil(li, bm_box(sx, sy, 0.002, (px, py, 0.001)))
        for k in range(-8, 9):
            if k:
                _teil(li, bm_box(0.007, 0.05 if k % 2 else 0.09, 0.002, (k * 0.11, 0, 0.001)))
        for k in (-3, -2, -1, 1, 2, 3):
            _teil(li, bm_box(0.05, 0.007, 0.002, (0, k * 0.2, 0.001)))
        obj_aus_bm(name + "L", li, emission(name + "Linie", F("#10161c"), 1.0), parent=g)
        for o in g.children_recursive:
            o.visible_shadow = False
            o.visible_diffuse = o.visible_glossy = False

    def setze(self, kam, anteil=0.97):
        d = 0.16
        s = anteil * d * (24.0 * 1080 / 1920 / 2) / kam.cd.lens
        m = kam.ob.matrix_world if False else (Matrix.Translation(kam.ob.location) @ kam.ob.rotation_euler.to_matrix().to_4x4())
        self.g.matrix_world = m @ Matrix.Translation((0, 0, -d)) @ Matrix.Diagonal((s, s, s, 1))


# ======================= Unterwasser =======================
class Unterwasser:
    def __init__(self):
        o = UNTER
        g = self.g = leer("Unterwasser", loc=o)
        m, nt, out = neues_mat("UWDom")
        geo = N(nt, 'ShaderNodeNewGeometry')
        sep = N(nt, 'ShaderNodeSeparateXYZ')
        L(nt, geo.outputs['Position'], sep.inputs[0])
        mr = N(nt, 'ShaderNodeMapRange')
        mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value = -12.0, 45.0
        L(nt, sep.outputs['Z'], mr.inputs['Value'])
        r = N(nt, 'ShaderNodeValToRGB')
        r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = F("#0f5f9c"), F("#7fe0ee")
        e = r.color_ramp.elements.new(0.4)
        e.color = F("#2f9fc8")
        L(nt, mr.outputs['Result'], r.inputs[0])
        em = N(nt, 'ShaderNodeEmission', Strength=1.0)
        L(nt, r.outputs[0], em.inputs[0])
        L(nt, em.outputs[0], out.inputs[0])
        d = obj_aus_bm("UWDomK", bm_kugel(110, 48, 24), m, glatt=True, parent=g)
        d.visible_shadow = False
        sm = WP.neues_mat("UWSand")
        mm, nt2, out2 = sm
        p = N(nt2, 'ShaderNodeBsdfPrincipled', Roughness=0.95)
        rgb = N(nt2, 'ShaderNodeRGB')
        rgb.outputs[0].default_value = F("#cfd2a6")
        L(nt2, dunst(nt2, rgb.outputs[0], start=8, ende=70, staerke=0.95, farbe="#2f9fc8"), p.inputs['Base Color'])
        L(nt2, p.outputs[0], out2.inputs[0])
        b = bmesh.new()
        n = 60
        vs = [[b.verts.new(((i / n - 0.5) * 200, (j / n - 0.5) * 200, -9.5 + 0.9 * math.sin(i * 0.9) * math.cos(j * 0.7) + 0.4 * math.sin(i * 2.1 + j))) for j in range(n + 1)] for i in range(n + 1)]
        for i in range(n):
            for j in range(n):
                b.faces.new((vs[i][j], vs[i + 1][j], vs[i + 1][j + 1], vs[i][j + 1]))
        obj_aus_bm("UWBoden", b, mm, glatt=True, parent=g)
        licht = pbr("UWStrahl", F("#ffffff"), 1.0, emission=F("#d8fbff"), estaerke=0.9, alpha=0.09)
        self.strahlen = []
        for i, x in enumerate((-24, -13, -3, 8, 19, 30)):
            s = obj_aus_bm("UWLicht", bm_zyl(3.2, 1.3, 60, 20, deckel=False), licht, glatt=True, parent=g, loc=(x, 16 + (i % 3) * 6, 14), rot=(0.12, -0.38, 0))
            s.visible_shadow = False
            self.strahlen.append(s)
        rr = random.Random(2)
        self.tang = []
        for i in range(22):
            b = bmesh.new()
            h = rr.uniform(3, 7.5)
            pts = [(0.32 * math.sin(k * 0.9 + i), k * h / 9) for k in range(10)]
            v = [(b.verts.new((x - 0.22 * (1 - k / 11), 0, z)), b.verts.new((x + 0.22 * (1 - k / 11), 0, z))) for k, (x, z) in enumerate(pts)]
            for k in range(9):
                b.faces.new((v[k][0], v[k][1], v[k + 1][1], v[k + 1][0]))
            self.tang.append(obj_aus_bm("Tang", b, M["tang"], glatt=True, parent=g, loc=(rr.uniform(-26, 26), rr.uniform(3, 26), -9.6)))
        self.fische = []
        fm = [pbr("Fisch%d" % i, F(c), 0.4) for i, c in enumerate(("#ff8a1e", "#ffd23a", "#ff5a4a"))]
        for i in range(11):
            f = leer("Fisch", g)
            obj_aus_bm("FischK", bm_kugel(0.34, 16, 10, 1.5, 0.45, 0.9), fm[i % 3], glatt=True, parent=f)
            b = bmesh.new()
            b.faces.new([b.verts.new(q) for q in ((-0.42, 0, 0), (-0.85, 0, 0.32), (-0.72, 0, 0), (-0.85, 0, -0.32))])
            obj_aus_bm("FischS", b, fm[i % 3], parent=f)
            for s in (-1, 1):
                obj_aus_bm("FischA", _verschiebe(bm_kugel(0.075, 10, 8), (0.3, s * 0.13, 0.08)), M["weiss"], glatt=True, parent=f)
                obj_aus_bm("FischP", _verschiebe(bm_kugel(0.04, 8, 6), (0.33, s * 0.185, 0.08)), M["schwarz"], glatt=True, parent=f)
            self.fische.append((f, rr.uniform(-9, 9), rr.uniform(-1.5, 7), rr.uniform(-4.5, 4.5), rr.uniform(0.8, 1.6)))

    def setze(self, t):
        for i, o in enumerate(self.tang):
            o.rotation_euler = (0, 0.12 * math.sin(t * 1.2 + i), i)
        for i, (f, x, y, z, v) in enumerate(self.fische):
            f.location = (((x + v * t + 11) % 22) - 11, y, z + 0.25 * math.sin(t * 2 + i))
            f.rotation_euler = (0, 0, 0.18 * math.sin(t * 7 + i))


# ======================= Im U-Boot =======================
class UBootInnen:
    def __init__(self):
        g = self.g = leer("UBootInnen", loc=UBOOT_INNEN)
        wand = pbr("UBWand", F("#7f98a3"), 0.6, 0.2)
        r = bm_zyl(2.5, 2.5, 16, 40, 'Y', deckel=False)
        obj_aus_bm("UBRohr", r, wand, glatt=True, parent=g, loc=(0, 4, 1.5))
        obj_aus_bm("UBEnde", _verschiebe(bm_zyl(2.5, 2.5, 0.2, 40, 'Y'), (0, 11.6, 1.5)), wand, parent=g)
        obj_aus_bm("UBLuke", _verschiebe(bm_torus(0.75, 0.12, 32, 10, 'Y'), (0, 11.4, 1.35)), M["gold"], glatt=True, parent=g)
        obj_aus_bm("UBLukeD", _verschiebe(bm_zyl(0.74, 0.74, 0.1, 32, 'Y'), (0, 11.42, 1.35)), M["uboot_d"], parent=g)
        obj_aus_bm("UBBoden", bm_box(3.6, 16, 0.1, (0, 4, -0.05)), M["deck"], parent=g)
        for k in range(12):
            obj_aus_bm("UBSpant", _verschiebe(bm_torus(2.45, 0.09, 40, 8, 'Y'), (0, -3 + k * 1.3, 1.5)), M["uboot_d"], glatt=True, parent=g)
        for (x, z, r_, m_) in ((-1.7, 3.0, 0.13, "rot"), (-1.35, 3.3, 0.09, "torpedo"), (1.65, 3.05, 0.12, "blau"), (1.3, 3.32, 0.09, "gruen"), (-2.2, 2.0, 0.08, "gold"), (2.2, 2.0, 0.08, "gold")):
            obj_aus_bm("UBLeitung", bm_rohr([Vector((x, -3.5, z)), Vector((x, 11.4, z))], r_, 14), M[m_], glatt=True, parent=g)
        self.raeder = []
        rr = random.Random(4)
        for k, (s, y, z) in enumerate(((-1, 2.6, 1.9), (1, 3.4, 2.1), (-1, 4.6, 1.5), (1, 5.4, 1.6), (-1, 6.8, 2.0), (1, 7.4, 1.8))):
            h = leer("UBRad", g, loc=(s * 2.02, y, z), rot=(0, 0, s * 0.5))
            obj_aus_bm("UBRadR", bm_torus(0.27, 0.045, 24, 8, 'X'), M["rot"], glatt=True, parent=h)
            for q in range(3):
                obj_aus_bm("UBRadS", bm_box(0.04, 0.05, 0.52), M["rot"], parent=h, rot=(q * math.pi / 3, 0, 0))
            self.raeder.append(h)
        for (s, y, z) in ((-1, 3.6, 2.35), (1, 2.5, 2.55), (-1, 5.7, 2.4), (1, 6.4, 2.45), (1, 4.4, 2.6)):
            u = leer("UBUhr", g, loc=(s * 1.95, y, z), rot=(0, 0, s * 0.75))
            obj_aus_bm("UBUhrR", bm_zyl(0.24, 0.24, 0.1, 24, 'Y'), M["gold"], parent=u)
            obj_aus_bm("UBUhrW", _verschiebe(bm_zyl(0.2, 0.2, 0.12, 24, 'Y'), (0, -0.01, 0)), M["weiss"], parent=u)
            obj_aus_bm("UBUhrZ", bm_box(0.02, 0.02, 0.17, (0, -0.09, 0.07)), M["rot"], parent=u, rot=(0, rr.uniform(-1, 1), 0))
        for y in (0.5, 4.2, 8.0):
            obj_aus_bm("UBLampe", _verschiebe(bm_kugel(0.17, 16, 10), (0, y, 3.55)), M["lampe"], glatt=True, parent=g)
            li = bpy.data.lights.new("UBLicht", 'POINT')
            li.energy, li.color, li.use_shadow = 150, (1.0, 0.82, 0.58), False
            lo = bpy.data.objects.new("UBLicht", li)
            coll().objects.link(lo)
            lo.parent = g
            lo.location = (0, y - 0.6, 3.0)
        # Periskop mit Griffen
        self.peri = leer("UBPeri", g, loc=(0.62, 2.0, 0))
        obj_aus_bm("UBPeriR", _verschiebe(bm_zyl(0.13, 0.13, 4.4, 20), (0, 0, 2.2)), M["gold"], glatt=True, parent=self.peri)
        obj_aus_bm("UBPeriK", _verschiebe(bm_zyl(0.2, 0.2, 0.55, 20), (0, 0, 1.42)), M["uboot_d"], glatt=True, parent=self.peri)
        obj_aus_bm("UBPeriO", _verschiebe(bm_zyl(0.085, 0.11, 0.26, 18, 'X'), (-0.27, 0, 1.45)), M["schwarz"], glatt=True, parent=self.peri)
        for s in (-1, 1):
            obj_aus_bm("UBPeriG", _verschiebe(bm_zyl(0.035, 0.035, 0.44, 12, 'Y'), (0, s * 0.36, 1.28)), M["gold"], glatt=True, parent=self.peri)


# ======================= Atelier =======================
class Atelier:
    """Heller Raum: Drehtisch mit Schiffsmodell vor gemaltem Meer, Periskop auf Stativ, Regale mit bunten Modellen."""
    def __init__(self, modell_coll, varianten):
        g = self.g = leer("Atelier", loc=ATELIER)
        wand, boden = pbr("AWand", F("#e9cf9f"), 0.9), pbr("ABoden", F("#b9824c"), 0.5)
        obj_aus_bm("ABodenK", bm_box(14, 14, 0.2, (0, 0, -0.1)), boden, parent=g)
        for k in range(14):
            obj_aus_bm("ADiele", bm_box(0.03, 14, 0.01, (-6.5 + k, 0, 0.005)), M["rinde"], parent=g)
        obj_aus_bm("AWandH", bm_box(14, 0.3, 6.0, (0, 5.5, 3.0)), wand, parent=g)
        for s in (-1, 1):
            obj_aus_bm("AWandS", bm_box(0.3, 14, 6.0, (s * 6.5, 0, 3.0)), wand, parent=g)
        obj_aus_bm("ADecke", bm_box(14, 14, 0.2, (0, 0, 6.1)), pbr("ADeckeM", F("#f3ead8"), 0.9, emission=F("#f3ead8"), estaerke=0.4), parent=g)
        fen = emission("AFenster", F("#cfeaf8"), 1.15)
        for x in (-4.4, 4.4):
            obj_aus_bm("AFen", bm_box(2.6, 0.1, 3.2, (x, 5.33, 3.4)), fen, parent=g)
            for (sx, sz, px, pz) in ((2.8, 0.14, 0, 1.65), (2.8, 0.14, 0, -1.65), (0.14, 3.4, -1.35, 0), (0.14, 3.4, 1.35, 0), (0.08, 3.2, 0, 0), (2.6, 0.08, 0, 0.4)):
                obj_aus_bm("AFenR", bm_box(sx, 0.16, sz, (x + px, 5.28, 3.4 + pz)), M["rahmen"], parent=g)
        li = bpy.data.lights.new("ALicht", 'AREA')
        li.energy, li.size, li.color, li.use_shadow = 420, 9.0, (1.0, 0.95, 0.86), False
        lo = bpy.data.objects.new("ALicht", li)
        coll().objects.link(lo)
        lo.parent = g
        lo.location = (0, -1.0, 5.8)
        li2 = bpy.data.lights.new("ALicht2", 'AREA')
        li2.energy, li2.size, li2.color = 160, 3.0, (1.0, 0.93, 0.82)
        lo2 = bpy.data.objects.new("ALicht2", li2)
        coll().objects.link(lo2)
        lo2.parent = g
        lo2.location, lo2.rotation_euler = (-4.0, -4.5, 5.0), (math.radians(42), 0, math.radians(-40))
        # gemaltes Meer hinter dem Drehtisch
        obj_aus_bm("ALeinH", bm_box(4.6, 0.08, 1.7, (0, 3.6, 2.35)), pbr("ALeinHM", F("#9fd6ee"), 0.9), parent=g)
        obj_aus_bm("ALeinM", bm_box(4.6, 0.09, 0.62, (0, 3.59, 1.5)), pbr("ALeinMM", F("#2f86bd"), 0.9), parent=g)
        for (x, z, r_) in ((-1.5, 2.8, 0.26), (-1.15, 2.9, 0.33), (-0.8, 2.78, 0.24), (1.3, 2.62, 0.22), (1.6, 2.72, 0.3)):
            obj_aus_bm("AWolke", _verschiebe(bm_zyl(r_, r_, 0.1, 24, 'Y'), (x, 3.57, z)), M["weiss"], parent=g)
        for s in (-1, 1):
            obj_aus_bm("ALeinP", bm_box(0.12, 0.12, 3.3, (s * 2.35, 3.62, 1.65)), M["holz"], parent=g)
        # Drehtisch
        obj_aus_bm("ATisch", bm_box(3.4, 1.7, 0.12, (0, 2.4, 1.0)), M["holz"], parent=g)
        for (x, y) in ((-1.5, 1.7), (1.5, 1.7), (-1.5, 3.1), (1.5, 3.1)):
            obj_aus_bm("ATischB", bm_box(0.12, 0.12, 0.95, (x, y, 0.48)), M["holz"], parent=g)
        obj_aus_bm("AMeerP", _verschiebe(bm_zyl(1.05, 1.05, 0.05, 48), (0, 2.4, 1.09)), pbr("AMeerM", F("#2f86bd"), 0.25), parent=g)
        self.dreh = leer("ADreh", g, loc=(0, 2.4, 1.115))
        e = bpy.data.objects.new("AModell", None)
        e.instance_type, e.instance_collection = 'COLLECTION', modell_coll
        coll().objects.link(e)
        e.parent = self.dreh
        e.scale = (0.026, 0.026, 0.026)
        self.modelle = [e]
        # Periskop auf Stativ
        self.peri = leer("APeri", g, loc=(0.0, -0.95, 0))
        obj_aus_bm("APeriR", _verschiebe(bm_zyl(0.07, 0.07, 0.95, 16, 'Y'), (0, 0, 1.4)), M["gold"], glatt=True, parent=self.peri)
        obj_aus_bm("APeriE", _verschiebe(bm_zyl(0.11, 0.09, 0.22, 16, 'Y'), (0, -0.52, 1.4)), M["schwarz"], glatt=True, parent=self.peri)
        obj_aus_bm("APeriV", _verschiebe(bm_zyl(0.1, 0.12, 0.2, 16, 'Y'), (0, 0.52, 1.4)), M["schwarz"], glatt=True, parent=self.peri)
        for k in range(3):
            a = k * 2 * math.pi / 3 + 0.5
            obj_aus_bm("APeriB", bm_rohr([Vector((0, 0, 1.35)), Vector((math.cos(a) * 0.45, math.sin(a) * 0.45, 0.0))], 0.03, 8), M["holz"], parent=self.peri)
        # Regale mit bunten Modellen, Staffelei, Farbtöpfe
        for (x, d) in ((-5.6, 0.0), (5.6, 0.0)):
            for z in (1.0, 1.9, 2.8):
                obj_aus_bm("ARegal", bm_box(1.2, 3.6, 0.07, (x, 0.8, z)), M["holz"], parent=g)
        for i in range(12):
            e = bpy.data.objects.new("AReg%d" % i, None)
            e.instance_type, e.instance_collection = 'COLLECTION', varianten[i % len(varianten)]
            coll().objects.link(e)
            e.parent = g
            e.scale = (0.0155,) * 3
            e.location = (-5.6 if i < 6 else 5.6, 0.0 + (i % 2) * 1.6, 1.04 + 0.9 * ((i % 6) // 2))
            e.rotation_euler = (0, 0, math.pi / 2 + (0.12 if i % 2 else -0.1))
            self.modelle.append(e)
        for k, (x, y) in enumerate(((-2.7, 1.2), (-2.35, 1.35), (2.6, 1.1), (2.95, 1.3))):
            eimer("AEimer%d" % k, M["farbe"][k], (x, y, 0.0), g, 1.0)


# ======================= Strand =======================
class Strand:
    def __init__(self):
        g = self.g = leer("Strand", loc=STRAND)
        b = bmesh.new()
        n = 40
        def h(x, y):
            return WASSER - 0.9 + 0.105 * (y + 14) + 0.12 * math.sin(x * 0.4) * math.cos(y * 0.5) + (0.02 * max(0, y - 14) ** 1.5)
        self.h = h
        vs = [[b.verts.new((x, y, h(x, y))) for y in np.linspace(-14, 46, n + 1)] for x in np.linspace(-60, 60, n + 1)]
        for i in range(n):
            for j in range(n):
                b.faces.new((vs[i][j], vs[i + 1][j], vs[i + 1][j + 1], vs[i][j + 1]))
        obj_aus_bm("Sand", b, M["sand"], glatt=True, parent=g)
        dg = bmesh.new()
        rr = random.Random(8)
        for i in range(420):
            x, y = rr.uniform(-40, 40), rr.uniform(20, 40)
            z = h(x, y)
            a, l_ = rr.uniform(-0.35, 0.35), rr.uniform(0.5, 1.1)
            dg.faces.new([dg.verts.new(q) for q in ((x - 0.05, y, z), (x + 0.05, y, z), (x + a, y + rr.uniform(-0.2, 0.2), z + l_))])
        obj_aus_bm("Duenengras", dg, M["laub"][0], parent=g)
        # Liegestuhl mit gestreiftem Stoff, Sonnenschirm
        self.stuhl = leer("Liegestuhl", g, loc=(3.0, 5.0, h(3.0, 5.0)))
        for s in (-1, 1):
            obj_aus_bm("LSt", bm_rohr([Vector((s * 0.42, -0.75, 0.05)), Vector((s * 0.42, 0.75, 1.15))], 0.035, 8), M["holz"], parent=self.stuhl)
            obj_aus_bm("LSt", bm_rohr([Vector((s * 0.42, 0.7, 0.05)), Vector((s * 0.42, -0.45, 0.6))], 0.035, 8), M["holz"], parent=self.stuhl)
        for k in range(6):
            st = bmesh.new()
            x0, x1 = -0.4 + k * 0.8 / 6, -0.4 + (k + 1) * 0.8 / 6
            pts = [(-0.7, 0.12), (-0.35, 0.28), (0.0, 0.42), (0.35, 0.78), (0.7, 1.1)]
            v = [(st.verts.new((x0, y, z)), st.verts.new((x1, y, z))) for (y, z) in pts]
            for q in range(4):
                st.faces.new((v[q][0], v[q][1], v[q + 1][1], v[q + 1][0]))
            obj_aus_bm("LStoff", st, M["rot"] if k % 2 else M["weiss"], parent=self.stuhl)
        self.schirm = leer("Sonnenschirm", g, loc=(4.6, 6.2, h(4.6, 6.2)))
        obj_aus_bm("SchSt", _verschiebe(bm_zyl(0.05, 0.05, 3.2, 10), (0, 0, 1.6)), M["weiss"], parent=self.schirm)
        for k in range(10):
            a0, a1 = 2 * math.pi * k / 10, 2 * math.pi * (k + 1) / 10
            st = bmesh.new()
            st.faces.new([st.verts.new(q) for q in ((0, 0, 3.4), (math.cos(a0) * 1.9, math.sin(a0) * 1.9, 2.65), (math.cos(a1) * 1.9, math.sin(a1) * 1.9, 2.65))])
            obj_aus_bm("SchF", st, M["rot"] if k % 2 else M["weiss"], parent=self.schirm)
        self.schirm.rotation_euler = (0.12, -0.1, 0)


class Moewe:
    def __init__(self, name):
        self.g = leer(name)
        obj_aus_bm(name + "K", bm_kugel(1.0, 16, 10, 0.36, 0.13, 0.13), M["weiss"], glatt=True, parent=self.g)
        obj_aus_bm(name + "Kopf", _verschiebe(bm_kugel(0.11, 12, 8), (0.36, 0, 0.08)), M["weiss"], glatt=True, parent=self.g)
        obj_aus_bm(name + "S", _verschiebe(bm_zyl(0.03, 0.0, 0.14, 8, 'X'), (0.52, 0, 0.06)), M["orange"], parent=self.g)
        self.fl = []
        grau = pbr(name + "Grau", F("#b9c2c9"), 0.8)
        for s in (-1, 1):
            f = leer(name + "F", self.g, loc=(0.02, s * 0.08, 0.05))
            b = bmesh.new()
            v = [b.verts.new(p) for p in ((0.16, 0, 0), (-0.14, 0, 0), (-0.2, s * 0.5, 0.05), (-0.34, s * 1.05, 0.0), (-0.05, s * 0.6, 0.06))]
            b.faces.new(v if s < 0 else list(reversed(v)))
            obj_aus_bm(name + "FF", b, grau, parent=f)
            self.fl.append((f, s))

    def setze(self, pos, dreh, t):
        self.g.location, self.g.rotation_euler = pos, (0, 0, dreh)
        for f, s in self.fl:
            f.rotation_euler = (s * (0.25 + 0.5 * math.sin(t * 9)), 0, 0)
