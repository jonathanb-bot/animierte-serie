# Welt für Baugeschichten Folge 2 „Das Zebra-Schiff“: Hafen, Meer mit Wellen, Schiffe mit beliebig vielen Mustern, Rauch, U-Boot
# außen und innen, Torpedo mit Boxhandschuh, Periskop, Atelier mit Drehtisch, Strand. Alles aus Code (Häuser, Kran, Laternen aus welt_paris).
import bpy, bmesh, math, random, os
import numpy as np
from mathutils import Vector, Matrix, noise
from werkzeug import (F, N, L, neues_mat, pbr, emission, leer, obj_aus_bm, obj_aus_daten, bm_box, bm_zyl, bm_rohr, bm_kugel, bm_ico, bm_torus,
                      bm_lathe, text, coll, AKTIV, sammlung, dunst, DUNST)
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
    farben = [_lin(c) for c in palette]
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
    bild_ = np.empty((h, w, 3), dtype=np.float32)
    xs, zs = np.linspace(-SCHIFF_L / 2, SCHIFF_L / 2, w, dtype=np.float32), np.linspace(-3.0, 24.0, h, dtype=np.float32)
    px = SCHIFF_L / w                  # Kantenglättung über genau einen Bildpunkt (sonst Treppen in den Nahaufnahmen)
    for z0 in range(0, h, 256):        # in Streifen rechnen, spart Speicher
        X, Z = np.meshgrid(xs, zs[z0:z0 + 256])
        teil = np.empty(X.shape + (3,), dtype=np.float32)
        teil[:] = farben[felder[0][5]]

        def drauf(deckung, farbe):
            k = np.clip(deckung, 0, 1)[..., None]
            teil[:] = teil * (1 - k) + farbe * k
        for (x0, schraeg, art, winkel, breite, a, b) in felder:
            mask = 0.5 + (X - x0 - schraeg * (Z - 6.0)) / math.sqrt(1 + schraeg * schraeg) / px
            drauf(mask, farben[a])
            if art == "voll":
                continue
            if art == "keil":          # Zacken: Streifen, die an einer waagrechten Linie umknicken
                tn = math.tan(math.radians(abs(winkel) * 0.7 + 18))
                t = X * 0.75 + np.abs(Z - 6.5) * tn
                steil = math.sqrt(0.75 ** 2 + tn ** 2)
            else:
                wi = math.radians(winkel)
                t = X * math.cos(wi) + Z * math.sin(wi)
                steil = 1.0
            q = np.mod(t / breite, 2.0)
            rand_ = np.minimum(np.abs(q - 1), np.minimum(q, 2 - q)) * breite / steil
            drauf(np.minimum(np.clip(mask, 0, 1), np.clip(0.5 + np.where(q >= 1, rand_, -rand_) / px, 0, 1)), farben[b])
        # falsche Bugwelle: geschwungener weißer Bogen vorn mit dunkler Kante (sah auf echten Schiffen so aus, als führe es schneller)
        r = np.clip(SCHIFF_L / 2 - 1.5 - X, 0, None)
        g = np.sqrt(1 + (0.044 * r) ** 2)
        dd = (Z - (0.6 + 0.022 * r ** 2)) / g
        vorn = np.clip(0.5 + (X - (SCHIFF_L / 2 - 17)) / px, 0, 1)
        band = lambda u_, o_: np.minimum(vorn, np.minimum(np.clip(0.5 + (dd - u_) / px, 0, 1), np.clip(0.5 + (o_ - dd) / px, 0, 1)))
        drauf(band(-1.5, 0.0), farben[0])
        drauf(band(0.0, 0.45), farben[1])
        bild_[z0:z0 + 256] = teil
    return _bild_aus(name, bild_)


# Hand gesetztes Hauptmuster für dein Schiff: groß, sofort lesbar, alle vier Farben (x0, Schräge, Art, Winkel, Breite, Farbe a, Farbe b)
HAUPTMUSTER = [(-44, 0.0, "streifen", 35, 2.2, 0, 1), (-24, 0.8, "keil", 40, 2.3, 3, 1), (-11, -0.9, "streifen", -50, 1.9, 0, 2),
               (1, 0.7, "voll", 0, 1, 3, 3), (6, 0.7, "streifen", 60, 2.0, 0, 1), (17, -0.8, "keil", 55, 2.1, 2, 0), (27, 0.6, "streifen", -35, 1.8, 1, 3)]


GRUND = "#a8492e"        # Mennige: rotbraune Rostschutzfarbe, so liegen beide Schiffe vor dem Test im Hafen


# Was der Rivale am Schluss heimlich nachmalt: deutlich Zebra (Schwarz-Weiß), dazu Rot statt Orange
RIVALENMUSTER = [(-44, 0.0, "streifen", -38, 2.3, 0, 1), (-16, 0.8, "keil", 42, 2.3, 2, 0), (-3, -0.7, "streifen", 42, 2.1, 0, 1), (19, 0.7, "keil", 50, 2.2, 0, 2), (29, -0.6, "streifen", 35, 2.0, 0, 1)]


def muster_knoten(nt, X, Z, felder, palette):
    """Dasselbe Muster wie muster_bild, aber als Rechenknoten: gestochen scharf aus jeder Nähe und ohne große Textur."""
    farben = [F(c) for c in palette]

    def rechne(op, a, b=None, c=None):
        n = N(nt, 'ShaderNodeMath', _operation=op)
        for k, w in enumerate((a, b, c)):
            if w is None:
                continue
            if isinstance(w, (int, float)):
                n.inputs[k].default_value = w
            else:
                L(nt, w, n.inputs[k])
        return n.outputs[0]

    def mische(faktor, a, b):
        n = N(nt, 'ShaderNodeMix', _data_type='RGBA')
        L(nt, faktor, n.inputs['Factor'])
        for k, w in ((6, a), (7, b)):
            if isinstance(w, tuple):
                n.inputs[k].default_value = w
            else:
                L(nt, w, n.inputs[k])
        return n.outputs[2]
    farbe = farben[felder[0][5]]
    for (x0, schraeg, art, winkel, breite, a, b) in felder:
        maske = rechne('GREATER_THAN', rechne('MULTIPLY_ADD', Z, -schraeg, X), x0 - 6.0 * schraeg)
        if art == "voll":
            feld = farben[a]
        else:
            if art == "keil":
                tn = math.tan(math.radians(abs(winkel) * 0.7 + 18))
                t = rechne('MULTIPLY_ADD', rechne('ABSOLUTE', rechne('SUBTRACT', Z, 6.5)), tn / (2 * breite), rechne('MULTIPLY', X, 0.75 / (2 * breite)))
            else:
                wi = math.radians(winkel)
                t = rechne('MULTIPLY_ADD', Z, math.sin(wi) / (2 * breite), rechne('MULTIPLY', X, math.cos(wi) / (2 * breite)))
            feld = mische(rechne('GREATER_THAN', rechne('FRACT', t), 0.5), farben[a], farben[b])
        farbe = mische(maske, farbe, feld)
    # falsche Bugwelle
    r = rechne('MAXIMUM', rechne('SUBTRACT', SCHIFF_L / 2 - 1.5, X), 0.0)
    r2 = rechne('MULTIPLY', r, r)
    d = rechne('DIVIDE', rechne('SUBTRACT', Z, rechne('MULTIPLY_ADD', r2, 0.022, 0.6)), rechne('SQRT', rechne('MULTIPLY_ADD', r2, 0.044 ** 2, 1.0)))
    vorn = rechne('GREATER_THAN', X, SCHIFF_L / 2 - 17)
    farbe = mische(rechne('MULTIPLY', vorn, rechne('COMPARE', d, -0.75, 0.75)), farbe, farben[0])
    return mische(rechne('MULTIPLY', vorn, rechne('COMPARE', d, 0.225, 0.225)), farbe, farben[1])


def mat_muster(name, im, grund=GRUND, zacken=0.013, farbe=None, felder=None, palette=BUNT):
    """Muster seitlich aufs Schiff projiziert (Objektkoordinaten x, z), farbe = einfarbiger Anstrich statt Muster.
    Wert-Node „Front“: bis dahin ist gemalt (−1 nichts … 2 alles), „Nebel“: 0 klar … 1 im Dunst verschwunden."""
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
    if farbe:
        tx = N(nt, 'ShaderNodeRGB')
        tx.outputs[0].default_value = F(farbe)
    elif felder:
        tx = None
    else:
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
    zs.inputs[1].default_value = zacken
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
    L(nt, tx.outputs[0] if tx else muster_knoten(nt, sep.outputs['X'], sep.outputs['Z'], felder, palette), mix.inputs[7])
    # Stahlplatten: feine dunklere Nähte (3 m × 1,1 m), damit der Rumpf auch von nah echt aussieht
    mt = N(nt, 'ShaderNodeCombineXYZ')
    L(nt, sep.outputs['X'], mt.inputs[0])
    L(nt, sep.outputs['Z'], mt.inputs[1])
    br = N(nt, 'ShaderNodeTexBrick', _offset=0.5, _squash=1.0)
    for k, w in (('Color1', (1, 1, 1, 1)), ('Color2', (0.96, 0.96, 0.96, 1)), ('Mortar', (0.68, 0.68, 0.70, 1)), ('Scale', 1.0), ('Mortar Size', 0.013),
                 ('Mortar Smooth', 0.3), ('Bias', 0.0), ('Brick Width', 3.0), ('Row Height', 1.1)):
        br.inputs[k].default_value = w
    L(nt, mt.outputs[0], br.inputs['Vector'])
    naht = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
    naht.inputs['Factor'].default_value = 1.0
    L(nt, mix.outputs[2], naht.inputs[6])
    L(nt, br.outputs['Color'], naht.inputs[7])
    L(nt, dunst(nt, naht.outputs[2], start=150, ende=1500, staerke=0.55, farbe="#a9d0ee"), p.inputs['Base Color'])
    neb = N(nt, 'ShaderNodeEmission', Color=F("#a9b6bd"), Strength=1.0)
    neb.name = "Nebelfarbe"
    nv = N(nt, 'ShaderNodeValue')
    nv.name = "Nebel"
    nv.outputs[0].default_value = 0.0
    ms = N(nt, 'ShaderNodeMixShader')
    L(nt, nv.outputs[0], ms.inputs['Fac'])
    L(nt, p.outputs[0], ms.inputs[1])
    L(nt, neb.outputs[0], ms.inputs[2])
    L(nt, ms.outputs[0], out.inputs[0])
    return m


def front(material, wert):
    material.node_tree.nodes["Front"].outputs[0].default_value = wert


def nebelfaehig(material):
    """Kopie eines Materials, die im Dunst verschwinden kann (gleiche Knoten „Nebel“/„Nebelfarbe“ wie mat_muster)."""
    if "Nebel" in material.node_tree.nodes:
        return material
    m = material.copy()
    m.name = material.name + "_N"
    nt = m.node_tree
    out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    alt = out.inputs[0].links[0].from_socket
    neb = N(nt, 'ShaderNodeEmission', Color=F("#a9b6bd"), Strength=1.0)
    neb.name = "Nebelfarbe"
    nv = N(nt, 'ShaderNodeValue')
    nv.name = "Nebel"
    nv.outputs[0].default_value = 0.0
    ms = N(nt, 'ShaderNodeMixShader')
    L(nt, nv.outputs[0], ms.inputs['Fac'])
    L(nt, alt, ms.inputs[1])
    L(nt, neb.outputs[0], ms.inputs[2])
    L(nt, ms.outputs[0], out.inputs[0])
    return m


def nebel(material, wert, farbe="#a9b6bd"):
    material.node_tree.nodes["Nebel"].outputs[0].default_value = wert
    material.node_tree.nodes["Nebelfarbe"].inputs['Color'].default_value = F(farbe)


def zivil_bild(name, rumpf="#1f2a44", aufbau="#f5f1e6", schlot="#d8392b", band="#f5f1e6", w=1024, h=384):
    """Normaler Dampfer ohne Tarnung: dunkler Rumpf mit hellem Streifen, heller Aufbau, rote Schornsteine mit Band."""
    X, Z = np.meshgrid(np.linspace(-SCHIFF_L / 2, SCHIFF_L / 2, w, dtype=np.float32), np.linspace(-3.0, 24.0, h, dtype=np.float32))
    s = (X + SCHIFF_L / 2) / SCHIFF_L
    dh = 6.4 + np.where(s > 0.45, 2.6 * ((s - 0.45) / 0.55) ** 2, 1.0 * ((0.45 - s) / 0.45) ** 2)
    b = np.empty((h, w, 3), dtype=np.float32)
    b[:] = _lin(aufbau)
    b[Z < dh - 0.1] = _lin(rumpf)
    b[(Z < dh - 0.7) & (Z > dh - 1.05)] = _lin(band)
    b[Z > 11.9] = _lin(schlot)
    b[(Z > 15.4) & (Z < 16.9)] = _lin(band)
    b[(Z > 11.9) & (X > 4.8)] = _lin(aufbau)
    return _bild_aus(name, b)


def _bild_aus(name, linear):
    h, w = linear.shape[:2]
    im = bpy.data.images.new(name, w, h, alpha=False, float_buffer=False)
    im.colorspace_settings.name = 'sRGB'
    srgb = np.where(linear <= 0.0031308, linear * 12.92, 1.055 * np.power(np.clip(linear, 0, 1), 1 / 2.4) - 0.055)
    px = np.ones((h, w, 4), dtype=np.float32)
    px[..., :3] = srgb
    im.pixels.foreach_set(px.ravel())
    im.pack()
    return im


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
    c.inputs[6].default_value, c.inputs[7].default_value = F("#10548e"), F("#349db8")
    # Schaumkämme
    fo = N(nt, 'ShaderNodeMapRange')
    fo.inputs['From Min'].default_value, fo.inputs['From Max'].default_value = 0.83, 0.87
    L(nt, su.outputs[0], fo.inputs['Value'])
    fein = N(nt, 'ShaderNodeMapRange')          # feine Struktur: Schaum reißt in Streifen auf
    fein.inputs['From Min'].default_value, fein.inputs['From Max'].default_value = 0.5, 0.62
    L(nt, wellen(2.6, 0.9, 3.0, (1.0, 2.2, 1.0)), fein.inputs['Value'])
    fm = N(nt, 'ShaderNodeMath', _operation='MULTIPLY')
    L(nt, fo.outputs['Result'], fm.inputs[0])
    L(nt, fein.outputs['Result'], fm.inputs[1])
    cs = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, fm.outputs[0], cs.inputs['Factor'])
    L(nt, c.outputs[2], cs.inputs[6])
    cs.inputs[7].default_value = F("#eaf7fb")
    ton = N(nt, 'ShaderNodeMix', _data_type='RGBA')          # „graues Meer“ für den Rivalen
    ton.name = "Grauton"
    ton.inputs['Factor'].default_value = 0.0
    L(nt, cs.outputs[2], ton.inputs[6])
    ton.inputs[7].default_value = F("#8b9ca8")
    L(nt, dunst(nt, ton.outputs[2], start=180, ende=1700, staerke=0.75, farbe="#7fa8d6"), p.inputs['Base Color'])
    # Ferne: Wasser geht weich in eine feste Horizontfarbe über. Sonst spiegelt es dort fast weiß und der Horizont wirkt wie eine helle Kante.
    cam = N(nt, 'ShaderNodeCameraData')
    fern = N(nt, 'ShaderNodeMapRange', _interpolation_type='SMOOTHSTEP')
    for k, v in (('From Min', 260.0), ('From Max', 2400.0), ('To Min', 0.0), ('To Max', 0.9)):
        fern.inputs[k].default_value = v
    L(nt, cam.outputs['View Distance'], fern.inputs['Value'])
    hf = N(nt, 'ShaderNodeMix', _data_type='RGBA')          # Farbe in Eingang 7: wird mit dem Himmel umgestellt (DUNST)
    hf.inputs['Factor'].default_value = 1.0
    hf.inputs[7].default_value = F("#6f9bd2")
    DUNST.append(hf)
    he = N(nt, 'ShaderNodeEmission', Strength=1.0)
    L(nt, hf.outputs[2], he.inputs[0])
    hm = N(nt, 'ShaderNodeMixShader')
    L(nt, fern.outputs['Result'], hm.inputs['Fac'])
    L(nt, p.outputs[0], hm.inputs[1])
    L(nt, he.outputs[0], hm.inputs[2])
    L(nt, hm.outputs[0], out.inputs[0])
    return m


def mat_schaum(name="Schaum", fahrt=1.0):
    """Schaumstreifen: weiße Fetzen mit Löchern, zum Rand und zum Ende hin dünner. UV: u = längs (0 Anfang … 1 Ende), v = quer.
    Wert-Node „Lauf“ verschiebt das Muster nach hinten (Meter)."""
    m, nt, out = neues_mat(name)
    tc = N(nt, 'ShaderNodeTexCoord')
    lauf = N(nt, 'ShaderNodeValue')
    lauf.name = "Lauf"
    lauf.outputs[0].default_value = 0.0
    vs = N(nt, 'ShaderNodeCombineXYZ')
    L(nt, lauf.outputs[0], vs.inputs[0])
    ad = N(nt, 'ShaderNodeVectorMath', _operation='ADD')
    L(nt, tc.outputs['Object'], ad.inputs[0])
    L(nt, vs.outputs[0], ad.inputs[1])
    mp = N(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (0.55, 1.0, 0.0)
    L(nt, ad.outputs[0], mp.inputs['Vector'])
    n1 = N(nt, 'ShaderNodeTexNoise', Scale=0.9, Detail=3.0, Roughness=0.62)
    L(nt, mp.outputs[0], n1.inputs['Vector'])
    vo = N(nt, 'ShaderNodeTexVoronoi', _feature='DISTANCE_TO_EDGE', Scale=1.5)
    L(nt, mp.outputs[0], vo.inputs['Vector'])
    zelle = N(nt, 'ShaderNodeMapRange')
    for k, v in (('From Min', 0.02), ('From Max', 0.2), ('To Min', 0.28), ('To Max', 0.0)):
        zelle.inputs[k].default_value = v
    L(nt, vo.outputs['Distance'], zelle.inputs['Value'])
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, tc.outputs['UV'], sep.inputs[0])
    # Rand quer: 0 außen, 1 in der Mitte; Ende längs ausdünnen
    q = N(nt, 'ShaderNodeMath', _operation='PINGPONG')
    L(nt, sep.outputs['Y'], q.inputs[0])
    q.inputs[1].default_value = 0.5
    qr = N(nt, 'ShaderNodeMapRange', _interpolation_type='SMOOTHSTEP')
    for k, v in (('From Min', 0.0), ('From Max', 0.32), ('To Min', -0.42), ('To Max', 0.12)):
        qr.inputs[k].default_value = v
    L(nt, q.outputs[0], qr.inputs['Value'])
    lr = N(nt, 'ShaderNodeMapRange')
    for k, v in (('From Min', 0.0), ('From Max', 1.0), ('To Min', 0.14), ('To Max', -0.36)):
        lr.inputs[k].default_value = v
    L(nt, sep.outputs['X'], lr.inputs['Value'])
    s1 = N(nt, 'ShaderNodeMath', _operation='ADD')
    L(nt, n1.outputs['Fac'], s1.inputs[0])
    L(nt, zelle.outputs['Result'], s1.inputs[1])
    s2 = N(nt, 'ShaderNodeMath', _operation='ADD')
    L(nt, s1.outputs[0], s2.inputs[0])
    L(nt, qr.outputs['Result'], s2.inputs[1])
    s3 = N(nt, 'ShaderNodeMath', _operation='ADD')
    L(nt, s2.outputs[0], s3.inputs[0])
    L(nt, lr.outputs['Result'], s3.inputs[1])
    al = N(nt, 'ShaderNodeMapRange', _interpolation_type='SMOOTHSTEP')
    al.inputs['From Min'].default_value, al.inputs['From Max'].default_value = 0.53, 0.63
    L(nt, s3.outputs[0], al.inputs['Value'])
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.7)
    # Zwei Töne: weiße Kämme, dazwischen bläuliche Mulden – sonst liegt breiter Schaum wie Papier auf dem Wasser
    n2 = N(nt, 'ShaderNodeTexNoise', Scale=2.6, Detail=3.0, Roughness=0.6)
    L(nt, mp.outputs[0], n2.inputs['Vector'])
    kamm = N(nt, 'ShaderNodeMapRange', _interpolation_type='SMOOTHSTEP')
    kamm.inputs['From Min'].default_value, kamm.inputs['From Max'].default_value = 0.42, 0.56
    L(nt, n2.outputs['Fac'], kamm.inputs['Value'])
    ton = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    ton.inputs[6].default_value, ton.inputs[7].default_value = F("#a9d3e6"), F("#f4fbfd")
    L(nt, kamm.outputs['Result'], ton.inputs['Factor'])
    L(nt, ton.outputs[2], p.inputs['Base Color'])
    L(nt, ton.outputs[2], p.inputs['Emission Color'])
    p.inputs['Emission Strength'].default_value = 0.2
    tr = N(nt, 'ShaderNodeBsdfTransparent')
    mx = N(nt, 'ShaderNodeMixShader')
    L(nt, al.outputs['Result'], mx.inputs['Fac'])
    L(nt, tr.outputs[0], mx.inputs[1])
    L(nt, p.outputs[0], mx.inputs[2])
    L(nt, mx.outputs[0], out.inputs[0])
    m.surface_render_method = 'BLENDED'
    return m


def streifen(name, punkte, mat, parent=None, quer=5):
    """Band entlang der Punkte [(x, y, halbe Breite)], z = 0, mit UV (u längs, v quer)."""
    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new("UV")
    n = len(punkte)
    gitter = []
    for i, (x, y, b) in enumerate(punkte):
        x0, y0, _ = punkte[max(0, i - 1)]
        x1, y1, _ = punkte[min(n - 1, i + 1)]
        d = Vector((x1 - x0, y1 - y0, 0)).normalized()
        nq = Vector((-d.y, d.x, 0))
        gitter.append([(bm.verts.new((x + nq.x * b * q, y + nq.y * b * q, 0)), i / (n - 1), 0.5 + 0.5 * q) for q in np.linspace(-1, 1, quer)])
    for i in range(n - 1):
        for j in range(quer - 1):
            ecken = (gitter[i][j], gitter[i + 1][j], gitter[i + 1][j + 1], gitter[i][j + 1])
            f = bm.faces.new([e[0] for e in ecken])
            for l_, e in zip(f.loops, ecken):
                l_[uvl].uv = (e[1], e[2])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bm.faces and sum(f.normal.z for f in bm.faces) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    ob = obj_aus_bm(name, bm, mat, glatt=True, parent=parent)
    ob.visible_shadow = False
    return ob


def schiffsschaum(name, parent, mat):
    """Bugwellen (V) und Kielwasser als Schaumbänder in Schiffskoordinaten."""
    teile = []
    for sy in (-1, 1):
        pts = []
        for i in range(22):
            a = i / 21
            pts.append((SCHIFF_L / 2 + 0.4 - 46 * a, sy * (0.35 + 12.5 * a ** 0.72), 0.45 + 1.9 * a ** 0.8))
        teile.append(streifen(name + "V", pts, mat, parent))
        seite = [(SCHIFF_L / 2 - 1.5 - 66 * i / 30, sy * (0.6 + 5.1 * min(1.0, (i / 30) * 2.6) ** 0.7 * (1 if i < 26 else 0.9)), 0.75) for i in range(31)]
        teile.append(streifen(name + "R", seite, mat, parent))
    kiel = [(-SCHIFF_L / 2 + 1.5 - 78 * i / 30, 0.0, 2.6 + 3.8 * (i / 30) ** 0.8) for i in range(31)]
    teile.append(streifen(name + "K", kiel, mat, parent, 7))
    return teile


def mat_gischt():
    return pbr("Gischt", F("#f4fbfd"), 0.7, emission=F("#dff1f8"), estaerke=0.25)


def materialien():
    WP.materialien()
    M["meer"] = mat_meer()
    M["gischt"] = mat_gischt()
    M["muster"] = mat_muster("MusterDu", None, felder=HAUPTMUSTER)
    M["muster_n"] = [mat_muster("Muster%d" % i, muster_bild("Muster%d" % i, 20 + i * 7, PALETTEN[(i + 1) % len(PALETTEN)], 1024, 384)) for i in range(6)]
    M["grau_schiff"] = mat_muster("GrauSchiff", None, zacken=0.004, farbe="#8597a3")
    M["muster_riv"] = mat_muster("MusterRiv", None, grund="#8597a3", felder=RIVALENMUSTER, palette=PALETTEN[2])      # am Ende malt der Rivale nach
    M["zivil"] = mat_muster("Zivil", zivil_bild("Zivil"))
    M["deck"] = pbr("Deck", F("#c08a54"), 0.7)
    M["rostrot"] = pbr("Rostrot", F("#8e3322"), 0.7)
    M["scheibe"] = pbr("Scheibe", F("#22384a"), 0.08, 0.5)
    M["boot"] = pbr("BootWeiss", F("#f3efe4"), 0.5)
    M["ziegel"] = mat_ziegel("Ziegel", "#b5502f", "#a14526", "#d8b89a")
    M["ziegel2"] = mat_ziegel("Ziegel2", "#c98a4a", "#b97a3e", "#e6d2b0")
    M["dach_h"] = pbr("DachHafen", F("#6a3a2e"), 0.8)
    M["kai"] = mat_kai()
    M["kaimauer"] = mat_ziegel("Kaimauer", "#9a917f", "#8a8272", "#6f685a", br=1.4, ho=0.6)
    M["messing"] = pbr("Messing", F("#c8952e"), 0.35, 0.6)
    M["plane"] = pbr("Bootsplane", F("#8fa36a"), 0.9)
    M["tau"] = pbr("Tau", F("#c8a566"), 0.9)
    M["uboot"] = pbr("UBoot", F("#5d7280"), 0.45, 0.25)
    M["uboot_d"] = pbr("UBootD", F("#33434f"), 0.5, 0.25)
    M["handschuh"] = pbr("Handschuh", F("#e0261c"), 0.35)
    M["torpedo"] = pbr("Torpedo", F("#f2c200"), 0.3, 0.3)
    M["rauch_d"] = [pbr("RauchD%d" % i, F(c), 1.0, emission=F(c), estaerke=0.12) for i, c in enumerate(("#2c2a2e", "#3a373b", "#4a464a"))]
    M["rauch_h"] = [pbr("RauchH%d" % i, F(c), 1.0, emission=F(c), estaerke=0.2) for i, c in enumerate(("#d9dde0", "#c8ced3", "#e8ebed"))]
    M["rauch_fern"] = pbr("RauchFern", F("#c6d1da"), 1.0, emission=F("#c6d1da"), estaerke=0.12)
    M["sand"] = pbr("Sand", F("#d3b071"), 0.95)
    M["farbe"] = [pbr("Farbe%d" % i, F(c), 0.2) for i, c in enumerate(BUNT)]
    M["farbe_grau"] = pbr("FarbeGrau", F("#8597a3"), 0.25)
    M["pfeil_gruen"] = pbr("PfeilGruen", F("#38b54a"), 0.4)
    M["zeichen_w"] = emission("ZeichenW", F("#ffffff"), 1.0)
    M["zeichen_r"] = emission("ZeichenR", F("#ff3b2f"), 1.0)
    M["zeichen_g"] = emission("ZeichenG", F("#ffd62e"), 1.0)
    M["zeichen_s"] = emission("ZeichenS", F("#1a1416"), 1.0)
    M["maske"] = emission("Maske", F("#1d3a47"), 1.0)
    M["blase"] = pbr("Blase", F("#dff6ff"), 0.05, emission=F("#bfeaff"), estaerke=0.35)
    M["spritz"] = pbr("Spritzwasser", F("#a9dcf0"), 0.05, emission=F("#bfe9f7"), estaerke=0.25)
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
            n.inputs['Color1'].default_value, n.inputs['Color2'].default_value, n.inputs['Mortar'].default_value = F("#bd9d6c"), F("#ae8d5c"), F("#d6c093")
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


def _rohr_xz(punkte, r, seg):
    """Rohr entlang eines Bogens in der x-z-Ebene ohne Verdrehung (bm_rohr knickt, wenn der Bogen von senkrecht nach waagrecht geht)."""
    bm, ringe, n = bmesh.new(), [], len(punkte)
    u = Vector((0, 1, 0))
    for i, p in enumerate(punkte):
        v = (punkte[min(i + 1, n - 1)] - punkte[max(i - 1, 0)]).normalized().cross(u)
        ringe.append([bm.verts.new(p + (u * math.cos(2 * math.pi * j / seg) + v * math.sin(2 * math.pi * j / seg)) * r) for j in range(seg)])
    for i in range(n - 1):
        for j in range(seg):
            bm.faces.new((ringe[i][j], ringe[i + 1][j], ringe[i + 1][(j + 1) % seg], ringe[i][(j + 1) % seg]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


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
        sch = bmesh.new()
        for x in (-10.5, -3.6, 3.3):                                    # Schornsteine (rund schattiert)
            _teil(sch, _verschiebe(_dreh(bm_zyl(1.35, 1.25, 10.5, 24 if einfach else 56, deckel=False), math.radians(-6), 'Y'), (x, 0, zd + 9.4)))
        obj_aus_bm(name + "Schlote", sch, material, glatt=True, parent=g)
        _teil(b, bm_box(7.0, 5.4, 1.9, (-27.0, 0, zd + 1.0)))          # Achterhaus
        _teil(b, bm_box(4.4, 4.4, 1.4, (18.5, 0, zd + 0.7)))           # Ladeluke vorn
        self.aufbau = obj_aus_bm(name + "Aufbau", b, material, parent=g)
        s, kap, ringe = bmesh.new(), bmesh.new(), bmesh.new()
        for x in (-10.5, -3.6, 3.3):                                    # schwarze Schornsteinkappen
            _teil(kap, _verschiebe(_dreh(bm_zyl(1.34, 1.34, 1.1, 24 if einfach else 56, deckel=False), math.radians(-6), 'Y'), (x - 0.52, 0, zd + 14.3)))
            _teil(s, _verschiebe(_dreh(bm_zyl(1.33, 1.33, 0.06, 24 if einfach else 56), math.radians(-6), 'Y'), (x - 0.57, 0, zd + 14.78)))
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
                    yb = sy * (wd * 0.6 + ww * 0.4)
                    _teil(s, _verschiebe(bm_zyl(0.25, 0.25, 0.1, 32, 'Y'), (x, yb + sy * 0.01, z)))
                    _teil(ringe, _verschiebe(bm_torus(0.275, 0.045, 32, 8, 'Y'), (x, yb + sy * 0.03, z)))
        obj_aus_bm(name + "Fenster", s, M["scheibe"], parent=g)
        obj_aus_bm(name + "Kappen", kap, M["scheibe"], glatt=True, parent=g)
        if einfach:
            ringe.free()
        else:
            obj_aus_bm(name + "Bullringe", ringe, M["messing"], glatt=True, parent=g)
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
        kante, plane = bmesh.new(), bmesh.new()
        for sy in (-1, 1):
            for x in (-13.0, -6.5):
                nb = 12
                reihen_, oben_ = [], []
                for q in range(nb + 1):
                    e_ = -1 + 2 * q / nb
                    br = 0.82 * (1 - abs(e_) ** 2.6) + 0.02
                    ti_, sp = 0.95 * (1 - abs(e_) ** 4.0) + 0.05, 0.22 * e_ * e_
                    bx, by, bz = x + 2.45 * e_, sy * 4.55, zd + 4.55
                    reihen_.append([r.verts.new((bx, by + br * c_, bz + sp - ti_ * t_)) for (c_, t_) in ((-1, 0), (-0.92, 0.45), (-0.5, 0.85), (0, 1.0), (0.5, 0.85), (0.92, 0.45), (1, 0))])
                    oben_.append((plane.verts.new((bx, by - br, bz + sp + 0.02)), plane.verts.new((bx, by, bz + sp + 0.02 + 0.28 * (1 - abs(e_) ** 3))), plane.verts.new((bx, by + br, bz + sp + 0.02))))
                for q in range(nb):
                    for j in range(6):
                        r.faces.new((reihen_[q][j], reihen_[q + 1][j], reihen_[q + 1][j + 1], reihen_[q][j + 1]))
                    for j in range(2):
                        plane.faces.new((oben_[q][j], oben_[q][j + 1], oben_[q + 1][j + 1], oben_[q + 1][j]))
                for c_ in (0, 6):
                    _teil(kante, bm_rohr([reihen_[q][c_].co.copy() for q in range(nb + 1)], 0.06, 6))
                for dx in (-1.7, 1.7):                                  # Davits
                    _teil(kante, bm_rohr([Vector((x + dx, sy * 3.55, zd + 3.3)), Vector((x + dx, sy * 3.55, zd + 5.7)), Vector((x + dx, sy * 3.9, zd + 6.2)), Vector((x + dx, sy * 4.55, zd + 6.3))], 0.07, 8))
                    _teil(kante, bm_rohr([Vector((x + dx, sy * 4.55, zd + 6.3)), Vector((x + dx, sy * 4.55, zd + 4.7))], 0.025, 5))
        bmesh.ops.recalc_face_normals(r, faces=r.faces)
        obj_aus_bm(name + "Boote", r, M["boot"], glatt=True, parent=g)
        obj_aus_bm(name + "BootPlane", plane, M["plane"], glatt=True, parent=g)
        obj_aus_bm(name + "Davits", kante, M["holz"], glatt=True, parent=g)
        k = bmesh.new()                                                 # Lüfter + Deckgeschütze
        lu, li = bmesh.new(), bmesh.new()          # Lüfter: glattes Rohr mit Trichter, innen rot
        for (x, y) in ((13.4, 2.6), (13.4, -2.6), (-17.5, 2.2), (-17.5, -2.2)):
            bogen_ = [Vector((x, y, zd)), Vector((x, y, zd + 1.7))] + [Vector((x + 0.62 - 0.62 * math.cos(q), y, zd + 1.7 + 0.72 * math.sin(q))) for q in np.linspace(0.15, math.pi / 2, 10)]
            _teil(lu, _rohr_xz(bogen_, 0.3, 12 if einfach else 24))
            tr = bm_zyl(0.3, 0.62, 0.55, 14 if einfach else 32, 'X', deckel=False)
            _teil(lu, _verschiebe(tr, (x + 0.88, y, zd + 2.42)))
            _teil(li, _verschiebe(bm_zyl(0.29, 0.585, 0.5, 14 if einfach else 32, 'X', deckel=False), (x + 0.9, y, zd + 2.42)))
            _teil(li, _verschiebe(bm_zyl(0.29, 0.29, 0.02, 14 if einfach else 32, 'X'), (x + 0.66, y, zd + 2.42)))
        obj_aus_bm(name + "Luefter", lu, material, glatt=True, parent=g)
        obj_aus_bm(name + "LuefterI", li, M["rot"], glatt=True, parent=g)
        for (x, d) in ((28.0, 1), (-32.0, -1)):
            zz = dh((x + SCHIFF_L / 2) / SCHIFF_L) - 0.75
            _teil(k, _verschiebe(bm_zyl(0.9, 0.7, 0.9, 16), (x, 0, zz + 0.45)))
            _teil(k, bm_box(1.3, 2.2, 1.4, (x, 0, zz + 1.5)))
            _teil(k, _verschiebe(bm_zyl(0.16, 0.12, 4.2, 10, 'X'), (x + d * 2.2, 0, zz + 1.7)))
        obj_aus_bm(name + "Lueftung", k, material, parent=g)
        self.schlote = [Vector((x - 1.05, 0, zd + 14.9)) for x in (-10.5, -3.6, 3.3)]
        self.gestrichen = [o for o in g.children if o.type == 'MESH' and o.data.materials and o.data.materials[0] == material]

    def nebel_an(self):
        """Alle Teile (auch Fenster, Masten, Boote) im Dunst verschwinden lassen können. Danach: nebel_setzen()."""
        kopien = {}
        for o in self.g.children:
            if o.type == 'MESH':
                for i, m in enumerate(o.data.materials):
                    if m and m != self.mat:
                        if m.name not in kopien:
                            kopien[m.name] = nebelfaehig(m)
                        o.data.materials[i] = kopien[m.name]
        self.nebelteile = list(kopien.values())

    def nebel_setzen(self, wert, farbe="#a9b6bd"):
        for m in [self.mat] + self.nebelteile:
            nebel(m, wert, farbe)

    def anstrich(self, material):
        if self.mat != material:
            for o in self.gestrichen:
                o.data.materials[0] = material
            self.mat = material

    def setze(self, pos, dreh=0.0, t=0.0, wiegen=1.0):
        """pos = Mitte auf der Wasserlinie; dreh = Kurs (0 = Bug nach +x). Leichtes Stampfen und Rollen."""
        self.g.location = (pos[0], pos[1], WASSER - 0.35 + (pos[2] if len(pos) > 2 else 0) + 0.12 * wiegen * math.sin(t * 0.9))
        self.g.rotation_euler = (0.012 * wiegen * math.sin(t * 0.8 + 1), 0.006 * wiegen * math.sin(t * 0.6), dreh)

    def punkt(self, p):
        return Matrix.Translation(self.g.location) @ self.g.rotation_euler.to_matrix().to_4x4() @ Vector(p)

    def wand(self, x, z, seite=1):
        """Bordwand in Schiffskoordinaten: y an der Stelle x (−36 … 36), z (0,35 … Reling)."""
        s = min(1.0, max(0.0, (x + SCHIFF_L / 2) / SCHIFF_L))
        wd, ww = self.halb(s)
        wd, ww, zd = max(wd, 0.05), max(ww, 0.04), self.dh(s)
        prof = [(0.35, ww), (zd * 0.28, ww * 0.8 + wd * 0.2), (zd * 0.62, wd * 0.6 + ww * 0.4), (zd, wd)]
        if z <= prof[0][0]:
            return seite * prof[0][1]
        for (z0, y0), (z1, y1) in zip(prof[:-1], prof[1:]):
            if z <= z1:
                return seite * (y0 + (y1 - y0) * (z - z0) / (z1 - z0))
        return seite * prof[-1][1]


class Bugwelle:
    """Schaum am fahrenden Schiff: Bänder auf der Wasseroberfläche (folgen den Wellen) und Gischt am Bug."""
    def __init__(self, name, parent):
        self.g = leer(name)          # nicht am Schiff befestigt: Das Schiff rollt und stampft, der Schaum bleibt auf dem Wasser
        self.mat = mat_schaum(name + "Mat")
        self.baender = schiffsschaum(name, self.g, self.mat)
        self.grund = []
        for o in self.baender:
            v = np.empty(len(o.data.vertices) * 3, np.float32)
            o.data.vertices.foreach_get("co", v)
            self.grund.append(v.reshape(-1, 3))
        self.schiff = parent
        self.teile = []
        rr = random.Random(3)
        for i in range(44):
            o = obj_aus_bm(name + "S", bm_ico(1.0, 2), M["gischt"], glatt=True, parent=self.g)
            self.teile.append((o, rr.random(), rr.choice((-1, 1)), rr.random(), rr.random()))

    def setze(self, t, tempo=1.0, amp=0.3):
        """Nach Schiff.setze aufrufen (braucht die Lage des Schiffs)."""
        self.mat.node_tree.nodes["Lauf"].outputs[0].default_value = t * 11.0 * tempo
        ort, w = self.schiff.location, self.schiff.rotation_euler[2]
        self.g.location, self.g.rotation_euler = ort, (0, 0, w)
        ca, sa = math.cos(w), math.sin(w)
        for o, v in zip(self.baender, self.grund):
            x, y = ort[0] + ca * v[:, 0] - sa * v[:, 1], ort[1] + sa * v[:, 0] + ca * v[:, 1]
            z = amp * (0.5 * np.sin(0.28 * x + 0.9 * t) + 0.32 * np.sin(0.37 * y - 0.6 * t + 0.21 * x) + 0.18 * np.sin(0.7 * x + 0.5 * y + 1.6 * t))
            q = v.copy()
            q[:, 2] = z + WASSER + 0.07 - ort[2]
            o.data.vertices.foreach_set("co", q.ravel())
            o.data.update()
        for (o, ph, seite, z1, z2) in self.teile:          # Gischt, die am Bug hochspritzt und zurückfällt
            a = (t * 1.5 * tempo + ph) % 1.0
            alt = a * 0.9
            o.location = (SCHIFF_L / 2 - 0.3 - 7.5 * a * tempo, seite * (0.25 + (1.2 + 2.6 * z1) * a), 0.25 + (2.2 + 2.6 * z2) * alt - 4.2 * alt * alt)
            r = (0.12 + 0.24 * z1) * min(1.0, a * 5) * (1 - max(0.0, a - 0.65) / 0.35)
            o.scale = (r * 1.5, r, r)


class Rauch:
    """Rauchfahne aus vielen verschieden großen Ballen: quillt, wächst, zieht mit dem Wind weg."""
    def __init__(self, name, n=90, dunkel=True, seed=1):
        self.g = leer(name)
        self.p = []
        rr = random.Random(seed)
        mats = M["rauch_d"] if dunkel else M["rauch_h"]
        formen = []
        for k in range(5):          # fünf verschiedene Wolkenballen, danach nur noch Kopien
            b = bm_ico(1.0, 3)
            for v in b.verts:
                q = v.co * 1.7 + Vector((k * 7.1, 0, 0))
                v.co *= 0.94 + 0.16 * noise.noise(q * 0.75) + 0.05 * noise.noise(q * 1.6)
            o = obj_aus_bm(name + "F%d" % k, b, mats[k % 3], glatt=True, parent=self.g)
            o.hide_render = True
            formen.append(o)
        for i in range(n):
            o = bpy.data.objects.new(name + "P", formen[i % 5].data)
            coll().objects.link(o)
            o.parent = self.g
            o.material_slots[0].link = 'OBJECT'
            o.material_slots[0].material = mats[rr.randrange(3)]
            self.p.append((o, (i + rr.random()) / n, rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(-1, 1), rr.choice((0.62, 0.8, 1.0, 1.0, 1.25)), rr.uniform(0, 6.28)))
        for o in formen:
            bpy.data.objects.remove(o)

    def setze(self, t, quelle, wind=(-5.5, 1.2, 0.0), steig=5.0, dauer=6.0, r0=1.1, r1=4.8, ab=None):
        """ab: Zeitpunkt, ab dem es raucht (vorher nichts)."""
        for (o, ph, a, b, c, gr, dr) in self.p:
            u = (t / dauer + ph) % 1.0
            alt = u * dauer
            if ab is not None and t - alt < ab:
                o.scale = (0, 0, 0)
                continue
            r = (r0 * 0.8 + (r1 - r0) * u ** 0.8) * gr
            if u > 0.82:
                r *= max(0.0, (1 - u) / 0.18)
            if u < 0.03:
                r *= u / 0.03
            streu = 0.25 + (0.85 * r1) * u
            o.location = (quelle[0] + wind[0] * alt + a * streu, quelle[1] + wind[1] * alt + b * streu, quelle[2] + wind[2] * alt + steig * (u ** 0.75) * dauer * 0.28 + 0.6 * c * streu)
            o.scale = (r, r, r * 0.94)
            o.rotation_euler = (dr + 0.5 * u * a, 0.6 * u * b, dr * 0.7 + 0.8 * u)


# ======================= Hafen =======================
SCHIFF_DU = (0.0, 6.7)          # deins liegt am Kai (Bug nach +x), Bordwand 1,3 m vor der Kaikante
SCHIFF_RIV = (-92.0, 6.7)       # das des Rivalen dahinter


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
        for x in (-150, -137, -124, -111, -98, -72.5, -59.5, -37, -26, -15, 13.4, 27, 40, 53, 66, 79, 92, 105, 118):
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
            l = WP.laterne("HLat%d" % i, x, -13.5)
            l.parent = g
        self.kraene = []
        for (x, y, d) in ((-74.0, -27, 3.6), (84.0, -24, 1.25)):
            k = WP.Kran("HKran%d" % len(self.kraene), x, y, 30, 30, d)
            k.g.scale = (0.72, 0.72, 0.72)
            k.g.parent = g
            self.kraene.append(k)
        # Kisten, Fässer, Tauwerk
        for (x, y, n) in ((-30, -17, 5), (34, -17, 6), (-62, -18, 4), (62, -16, 5), (12, -22, 6)):
            for k in range(n):
                s = rr.uniform(0.9, 1.4)
                px, py, pz = x + rr.uniform(-2.2, 2.2), y + rr.uniform(-1.6, 1.6), 0.0
                if k >= n - 2:
                    px, py, pz = x + (k - n + 1.5) * 1.1, y, 1.15
                o = obj_aus_bm("Kiste", bm_box(s, s, s, (0, 0, s / 2)), M["holz"], parent=g, loc=(px, py, pz), rot=(0, 0, rr.uniform(-0.4, 0.4)))
                for zz in (0.12, 0.88):
                    obj_aus_bm("KisteL", bm_box(s + 0.04, s + 0.04, 0.1, (0, 0, zz * s)), M["rinde"], parent=o)
        for (x, y) in ((-26, -15), (-25.1, -15.6), (30, -15.5), (31, -15.1), (66, -14.8)):
            obj_aus_bm("Fass", bm_lathe([(0.0, 0.0), (0.36, 0.0), (0.45, 0.3), (0.45, 0.8), (0.36, 1.1), (0.0, 1.1)], 20), M["terracotta"], glatt=True, parent=g, loc=(x, y, 0))
        for (x, y) in ((-17, -2.6), (12, -2.6), (-70, -2.6), (31, -2.6)):
            for k in range(4):
                obj_aus_bm("Tau", bm_torus(0.62 - 0.04 * k, 0.09, 28, 8), M["tau"], glatt=True, parent=g, loc=(x, y, 0.1 + k * 0.15))
        # Wimpelkette über den Kai (Farbe im Bild)
        for (xa, xb) in ((-66, -20), (-20, 26), (26, 72)):
            pts = [Vector((xa + (xb - xa) * u, -13.5, 4.3 - 1.3 * math.sin(math.pi * u))) for u in np.linspace(0, 1, 24)]
            obj_aus_bm("Wimpelseil", bm_rohr(pts, 0.02, 4), M["eisen"], parent=g)
            for k in range(1, 23):
                p = pts[k]
                b = bmesh.new()
                b.faces.new([b.verts.new(q) for q in ((p.x - 0.28, p.y, p.z), (p.x + 0.28, p.y, p.z), (p.x, p.y, p.z - 0.6))])
                obj_aus_bm("Wimpel", b, M["konfetti"][k % 5], parent=g)
        leuchtturm(120, 62).parent = g
        # Land hinter der Stadt: Wiese, bewaldete Hügel in zwei Schichten, Kirchturm – damit hinter den Lagerhäusern kein Meer liegt
        wiese = WP.mat_fern("HWiese", "#86b04a", "#6f9c3c")
        wald = [WP.mat_fern("HWald0", "#5d8f3a", "#4a7d30"), WP.mat_fern("HWald1", "#7fa86a", "#6b9569")]
        obj_aus_bm("Land", bm_box(3200, 1500, 1.0, (0, -90 - 750.0, -0.62)), wiese, parent=g)
        for k in range(26):
            reihe_ = k % 2
            x = -900 + k * 72 + rr.uniform(-20, 20)
            b = bm_ico(1.0, 3)
            for v in b.verts:
                v.co *= 1 + 0.22 * noise.noise(v.co * 2.0 + Vector((k * 3.3, 0, 0)))
            o = obj_aus_bm("Huegel", b, wald[reihe_], glatt=True, parent=g, loc=(x, -240 - 170 * reihe_ + rr.uniform(-25, 25), -8))
            o.scale = (rr.uniform(75, 120), rr.uniform(60, 90), rr.uniform(30, 48) + 26 * reihe_)
        for i, x in enumerate((-116, -92, -44, -20, 28, 52, 76, 124)):       # zweite Häuserreihe schaut über die Lagerhäuser
            h = WP.haus("HHint%d" % i, 18.0, etagen=4 + i % 2, farbe=i, laden=False)
            h.parent = g
            h.location, h.rotation_euler = (x, -80, 0), (0, 0, math.pi)
        kt = leer("Kirche", g, loc=(-68, -92, 0))
        obj_aus_bm("KTurm", bm_box(8, 8, 30, (0, 0, 15)), M["fassade"][1], parent=kt)
        obj_aus_bm("KSpitze", _verschiebe(_dreh(bm_zyl(6.4, 0.05, 15, 4), math.pi / 4), (0, 0, 37.5)), M["zink"], parent=kt)
        for s_ in (-1, 1):
            obj_aus_bm("KUhr", _verschiebe(bm_zyl(2.1, 2.1, 0.3, 28, 'Y'), (0, s_ * 4.05, 24)), M["weiss"], parent=kt)
            obj_aus_bm("KUhrZ", bm_box(0.3, 0.1, 1.6, (0, s_ * 4.25, 24.7)), M["schwarz"], parent=kt)
            obj_aus_bm("KUhrZ", bm_box(1.2, 0.1, 0.3, (0.5, s_ * 4.25, 24)), M["schwarz"], parent=kt)
        # Fender aus Tau zwischen Schiff und Kai
        for x in list(range(-32, 34, 11)) + [-124 + 11 * k for k in range(7)]:
            obj_aus_bm("Fender", bm_kugel(0.42, 14, 10, 1, 1, 1.5), M["tau"], glatt=True, parent=g, loc=(x, 0.42, -0.9))
            # Seil über die Kaikante bis zu einem Eisenring (gerade nach oben sah es wie ein Stock aus)
            obj_aus_bm("FenderT", bm_rohr([Vector((0, 0.42, -0.34)), Vector((0, 0.36, -0.12)), Vector((0, 0.16, 0.13)), Vector((0, 0.0, 0.205)), Vector((0, -0.2, 0.215)), Vector((0, -0.5, 0.215))], 0.03, 6), M["tau"], glatt=True, parent=g, loc=(x, 0, 0))
            obj_aus_bm("FenderR", bm_torus(0.085, 0.022, 16, 6), M["eisen"], glatt=True, parent=g, loc=(x, -0.57, 0.205))
        # Schild „TARNFARBEN-TEST“
        self.schild = leer("TestSchild", g, loc=(20, -4.2, 0))
        for s in (-1, 1):
            obj_aus_bm("SPfosten", bm_box(0.14, 0.14, 3.6, (s * 2.7, 0, 1.8)), M["holz"], parent=self.schild)
        obj_aus_bm("STafel", bm_box(5.6, 0.1, 1.25, (0, -0.1, 3.05)), M["blau"], parent=self.schild)
        text("SText1", "TARNFARBEN", 0.56, M["weiss"], parent=self.schild, loc=(0, -0.17, 3.26), rot=(math.pi / 2, 0, 0), tiefe=0.01)
        text("SText2", "GROSSER TEST", 0.36, M["gelb_schrift"], parent=self.schild, loc=(0, -0.17, 2.74), rot=(math.pi / 2, 0, 0), tiefe=0.01)


class Malerbrett:
    """Brett an zwei Tauen vor der Bordwand, darauf Farbeimer. setze(…, oben): die Taue enden genau an der Reling (Welthöhe)."""
    def __init__(self, name="Malerbrett", farben=(1, 0, 3, 2)):
        self.g = leer(name)
        for k in (-1, 1):
            obj_aus_bm(name + "B", bm_box(3.7, 0.29, 0.07, (0, k * 0.155, -0.035)), M["holz"], parent=self.g)
        self.taue = []
        for s in (-1, 1):
            obj_aus_bm(name + "Q", bm_box(0.12, 0.72, 0.09, (s * 1.6, 0, -0.11)), M["rinde"], parent=self.g)
            o = obj_aus_bm(name + "S", bm_zyl(0.026, 0.026, 1.0, 8), M["tau"], glatt=True, parent=self.g, loc=(s * 1.6, 0.0, 0.0))
            o.data.transform(Matrix.Translation((0, 0, 0.5)))
            self.taue.append(o)
            obj_aus_bm(name + "K", bm_torus(0.085, 0.035, 14, 6, 'Y'), M["tau"], glatt=True, parent=self.g, loc=(s * 1.6, 0.0, 0.05))
        self.haken = []
        for s in (-1, 1):
            h = obj_aus_bm(name + "H", bm_box(0.1, 0.5, 0.06, (0, 0, 0)), M["eisen"], parent=self.g)
            self.haken.append((h, s))
        self.eimer = [eimer(name + "E%d" % k, M["farbe"][farben[k]], (x, 0.0, 0.0), self.g, 0.8) for k, x in enumerate((-1.34, -0.88, 0.92, 1.38))]

    def setze(self, pos, oben, dreh=0.0, schwung=0.0, schiff_seite=1):
        """schiff_seite: +1 = Bordwand liegt in +y (Kai-Seite des Schiffs), −1 = in −y (See-Seite)."""
        self.g.location, self.g.rotation_euler = pos, (0, schwung, dreh)
        h = max(0.2, oben - pos[2])
        for o in self.taue:
            o.scale = (1, 1, h)
        for (o, s) in self.haken:
            o.location = (s * 1.6, 0.2 * schiff_seite, h)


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
        dn = 20
        kanten = []
        for i in range(dn + 1):
            x = -19.5 + 39.0 * i / dn
            q = abs(x) / 19.5
            br = 0.92 * (1 - q ** 3.0) + 0.06
            zo = 2.85 - 0.75 * q ** 3.2
            kanten.append([d.verts.new(pt) for pt in ((x, -br, 1.6), (x, -br, zo), (x, br, zo), (x, br, 1.6))])
        for i in range(dn):
            for j in range(3):
                d.faces.new((kanten[i][j], kanten[i + 1][j], kanten[i + 1][j + 1], kanten[i][j + 1]))
        t = bm_zyl(1.0, 1.0, 3.2, 28)
        for v in t.verts:
            v.co.x *= 2.9
            v.co.y *= 1.15
        _teil(d, _verschiebe(t, (1.5, 0, 4.2)))
        _teil(d, bm_box(0.35, 3.6, 1.4, (-21.0, 0, 0)))
        _teil(d, bm_box(1.8, 0.3, 3.4, (-21.6, 0, 0)))
        bmesh.ops.recalc_face_normals(d, faces=d.faces)
        obj_aus_bm(name + "Turm", d, M["uboot_d"], glatt=False, parent=g)
        obj_aus_bm(name + "Streif", _verschiebe(bm_torus(2.38, 0.09, 56, 8, 'X'), (17.0, 0, 0)), M["torpedo"], glatt=True, parent=g).scale = (1, 0.985, 0.985)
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
        self.faust = leer(name + "Faust", self.innen)          # Handschuh, fährt auf einer Feder vor
        obj_aus_bm(name + "Bund", _verschiebe(bm_zyl(0.36, 0.4, 0.5, 20, 'X'), (2.15, 0, 0)), M["weiss"], glatt=True, parent=self.faust)
        for x in (2.02, 2.28):
            obj_aus_bm(name + "BundS", _verschiebe(bm_zyl(0.402, 0.402, 0.05, 20, 'X'), (x, 0, 0)), M["handschuh"], glatt=True, parent=self.faust)
        h = bm_kugel(0.62, 28, 18, 1.1, 0.95, 0.95)
        for v in h.verts:
            if v.co.x > 0.35:
                v.co.x = 0.35 + (v.co.x - 0.35) * 0.55
        obj_aus_bm(name + "Hand", _verschiebe(h, (2.85, 0, 0)), M["handschuh"], glatt=True, parent=self.faust)
        obj_aus_bm(name + "Daumen", _verschiebe(bm_kugel(0.27, 16, 10, 1.5, 0.85, 0.85), (2.85, 0.0, 0.62)), M["handschuh"], glatt=True, parent=self.faust)
        for z_ in (-0.16, 0.04, 0.24):                       # Fingerfalten
            obj_aus_bm(name + "Falte", bm_rohr([Vector((3.2 - 0.02 * abs(k - 4), -0.42 + 0.105 * k, z_)) for k in range(9)], 0.014, 6), M["samt"], parent=self.faust)
        pts = [Vector((0.02 + 0.98 * k / 90, 0.2 * math.cos(k * 2 * math.pi / 15), 0.2 * math.sin(k * 2 * math.pi / 15))) for k in range(91)]
        self.feder = obj_aus_bm(name + "Feder", bm_rohr(pts, 0.035, 8), M["stahl_weiss"], glatt=True, parent=self.innen, loc=(1.92, 0, 0))
        for w in range(4):
            o = obj_aus_bm(name + "Fl", bm_box(0.5, 0.05, 0.55, (0, 0, 0.45)), M["schwarz"], parent=self.innen, loc=(-2.25, 0, 0), rot=(w * math.pi / 2 + math.pi / 4, 0, 0))
        self.schraube = leer(name + "S", self.innen, loc=(-2.7, 0, 0))
        for k in range(3):
            obj_aus_bm(name + "Bl", bm_box(0.06, 0.16, 0.42, (0, 0, 0.22)), M["gold"], parent=self.schraube, rot=(k * 2 * math.pi / 3, 0, 0))

    def setze(self, pos, dreh=0.0, t=0.0, neig=0.0, stoss=0.0, quetsch=1.0, gross=1.0):
        """stoss: Handschuh so viele Meter vorgeschnellt; quetsch < 1: beim Aufprall gestaucht."""
        self.g.location, self.g.rotation_euler = pos, (0, -neig, dreh)
        self.g.scale = (gross,) * 3
        self.innen.rotation_euler = (0.12 * math.sin(t * 3), 0, 0)
        self.faust.location = (stoss + 1.9 * (1 - quetsch), 0, 0)
        self.faust.scale = (quetsch, 1 + 0.5 * (1 - quetsch), 1 + 0.5 * (1 - quetsch))
        self.feder.scale = (max(0.02, stoss), 1, 1)
        self.schraube.rotation_euler = (t * 25, 0, 0)


class Schaumspur:
    """Schaumband hinter einem Torpedo an der Wasseroberfläche."""
    def __init__(self, name="Schaumspur"):
        self.mat = mat_schaum(name + "Mat")
        self.g = leer(name)
        self.band = streifen(name + "B", [(-1.8 - 14.0 * i / 30, 0.0, 0.32 + 0.62 * (i / 30) ** 0.7) for i in range(31)], self.mat, self.g)
        self.v = np.empty(len(self.band.data.vertices) * 3, np.float32)
        self.band.data.vertices.foreach_get("co", self.v)
        self.v = self.v.reshape(-1, 3)
        rr = random.Random(12)
        self.p = [(obj_aus_bm(name + "S", bm_ico(1.0, 2), M["gischt"], glatt=True, parent=self.g), i / 16, rr.uniform(-1, 1), rr.random()) for i in range(16)]

    def setze(self, t, pos, dreh, laenge=14.0, gross=1.0, amp=0.3, tempo=10.0):
        """pos: Torpedomitte (x, y, egal); laenge/gross strecken das Band."""
        self.mat.node_tree.nodes["Lauf"].outputs[0].default_value = t * tempo
        self.g.location, self.g.rotation_euler = (pos[0], pos[1], WASSER), (0, 0, dreh)
        ca, sa = math.cos(dreh), math.sin(dreh)
        vx, vy = self.v[:, 0] * laenge / 14.0 * 1.0, self.v[:, 1] * gross
        x, y = pos[0] + ca * vx - sa * vy, pos[1] + sa * vx + ca * vy
        q = np.stack([vx, vy, amp * (0.5 * np.sin(0.28 * x + 0.9 * t) + 0.32 * np.sin(0.37 * y - 0.6 * t + 0.21 * x) + 0.18 * np.sin(0.7 * x + 0.5 * y + 1.6 * t)) + 0.08], axis=1)
        self.band.data.vertices.foreach_set("co", q.astype(np.float32).ravel())
        self.band.data.update()
        for (o, ph, a, k) in self.p:          # kleine Spritzer an der Schraube
            u = (t * 2.2 + ph) % 1.0
            o.location = (-2.6 * gross - 1.6 * u * gross, a * 0.45 * u * gross, 0.15 + gross * (1.5 * u - 1.7 * u * u) * (0.4 + 0.6 * k))
            r = gross * (0.05 + 0.09 * k) * min(1.0, u * 6) * (1 - max(0.0, u - 0.6) / 0.4)
            o.scale = (r * 1.4, r, r)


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

    def setze(self, pos, dreh, hoch, t, welle=0.0):
        """hoch: Höhe des Kopfes über dem Wasser (0 = untergetaucht); welle: Wasserhöhe an dieser Stelle (Meer.hoehe)."""
        self.g.location = pos
        self.rohr.location = (0, 0, hoch - 0.9)
        self.rohr.rotation_euler = (0, 0, dreh)
        for i, (o, a) in enumerate(self.schaum):
            r = 0.42 + 0.1 * math.sin(t * 3 + i * 2)
            o.location = (math.cos(a) * r, math.sin(a) * r, welle + 0.03)
            s = 0.13 + 0.05 * math.sin(t * 4 + i * 1.7)
            o.scale = (s * 1.3, s * 1.3, s * 0.5) if hoch > 0.05 else (0, 0, 0)


def WZbevel(ob, breite):
    from werkzeug import bevel
    bevel(ob, breite, 3)


class PeriskopMaske:
    """Blick durchs Rohr: runder Ausschnitt, Messingring mit Nieten, Fadenkreuz und Skala – klebt vor der Kamera.
    Petrolfarben statt schwarz (Farbregel: höchstens 3 % fast schwarze Bildpunkte)."""
    def __init__(self, name="Maske"):
        g = self.g = leer(name)
        n = 96

        def ring(nm, r0, r1, m, z=0.0):
            b = bmesh.new()
            a_, b_ = ([b.verts.new((r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z)) for i in range(n)] for r in (r0, r1))
            for i in range(n):
                b.faces.new((a_[i], a_[(i + 1) % n], b_[(i + 1) % n], b_[i]))
            return obj_aus_bm(name + nm, b, m, parent=g)
        ring("Wand", 1.0, 9.0, M["maske"])
        ring("W2", 1.17, 1.62, emission(name + "W2", F("#234b5b"), 1.0), 0.05)
        ring("W3", 1.62, 1.66, emission(name + "W3", F("#142b36"), 1.0), 0.09)
        ring("Messing", 1.0, 1.1, emission(name + "Mes", F("#d9a63a"), 1.0), 0.13)
        ring("MessingD", 1.1, 1.15, emission(name + "MesD", F("#8f6420"), 1.0), 0.13)
        ring("MessingI", 0.975, 1.0, emission(name + "MesI", F("#5d4115"), 1.0), 0.16)
        nieten = bmesh.new()
        for i in range(20):
            a = 2 * math.pi * i / 20
            _teil(nieten, _verschiebe(bm_zyl(0.035, 0.035, 0.02, 14), (1.39 * math.cos(a), 1.39 * math.sin(a), 0.12)))
        obj_aus_bm(name + "Nieten", nieten, emission(name + "Niet", F("#d9a63a"), 1.0), parent=g)
        li = bmesh.new()
        for (sx, sy, px, py) in ((0.78, 0.008, 0.57, 0), (0.78, 0.008, -0.57, 0), (0.008, 0.78, 0, 0.57), (0.008, 0.78, 0, -0.57)):
            _teil(li, bm_box(sx, sy, 0.002, (px, py, 0.001)))
        for k in range(-8, 9):
            if k:
                _teil(li, bm_box(0.007, 0.05 if k % 2 else 0.09, 0.002, (k * 0.11, 0, 0.001)))
        for k in (-3, -2, -1, 1, 2, 3):
            _teil(li, bm_box(0.05, 0.007, 0.002, (0, k * 0.2, 0.001)))
        obj_aus_bm(name + "L", li, emission(name + "Linie", F("#14202a"), 1.0), parent=g)
        for o in g.children_recursive:
            o.visible_shadow = False
            o.visible_diffuse = o.visible_glossy = False

    def setze(self, kam, anteil=0.93, versatz=(0.0, 0.10)):
        """anteil: Durchmesser des Ausschnitts als Anteil der Bildbreite; versatz: Verschiebung in Ausschnitt-Radien (Platz für Untertitel)."""
        d = 0.16
        s = anteil * d * (24.0 * 1080 / 1920 / 2) / kam.cd.lens
        self.g.matrix_world = kam.matrix() @ Matrix.Translation((versatz[0] * s, versatz[1] * s, -d)) @ Matrix.Diagonal((s, s, s, 1))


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
        em = N(nt, 'ShaderNodeEmission', Strength=0.82)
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
        wand, boden = pbr("AWand", F("#e9cf9f"), 0.9), pbr("ABoden", F("#a06f40"), 0.55)
        obj_aus_bm("ABodenK", bm_box(14, 14, 0.2, (0, 0, -0.1)), boden, parent=g)
        for k in range(14):
            obj_aus_bm("ADiele", bm_box(0.03, 14, 0.01, (-6.5 + k, 0, 0.005)), M["rinde"], parent=g)
        obj_aus_bm("AWandH", bm_box(14, 0.3, 6.0, (0, 5.5, 3.0)), wand, parent=g)
        obj_aus_bm("AWandV", bm_box(14, 0.3, 6.0, (0, -6.9, 3.0)), wand, parent=g)
        for s in (-1, 1):
            obj_aus_bm("AWandS", bm_box(0.3, 14, 6.0, (s * 6.5, 0, 3.0)), wand, parent=g)
        obj_aus_bm("ADecke", bm_box(14, 14, 0.2, (0, 0, 6.1)), pbr("ADeckeM", F("#f3ead8"), 0.9, emission=F("#f3ead8"), estaerke=0.4), parent=g)
        fen = emission("AFenster", F("#cfeaf8"), 1.15)
        for x in (-4.4, 4.4):
            obj_aus_bm("AFen", bm_box(2.6, 0.1, 3.2, (x, 5.33, 3.4)), fen, parent=g)
            for (sx, sz, px, pz) in ((2.8, 0.14, 0, 1.65), (2.8, 0.14, 0, -1.65), (0.14, 3.4, -1.35, 0), (0.14, 3.4, 1.35, 0), (0.08, 3.2, 0, 0), (2.6, 0.08, 0, 0.4)):
                obj_aus_bm("AFenR", bm_box(sx, 0.16, sz, (x + px, 5.28, 3.4 + pz)), M["rahmen"], parent=g)
        li = bpy.data.lights.new("ALicht", 'AREA')
        li.energy, li.size, li.color, li.use_shadow = 430, 9.0, (1.0, 0.96, 0.88), False
        lo = bpy.data.objects.new("ALicht", li)
        coll().objects.link(lo)
        lo.parent = g
        lo.location = (0, -1.0, 5.8)
        li2 = bpy.data.lights.new("ALicht2", 'AREA')
        li2.energy, li2.size, li2.color = 260, 2.2, (1.0, 0.94, 0.84)
        lo2 = bpy.data.objects.new("ALicht2", li2)
        coll().objects.link(lo2)
        lo2.parent = g
        lo2.location, lo2.rotation_euler = (-4.0, -4.5, 5.0), (math.radians(42), 0, math.radians(-40))
        li3 = bpy.data.lights.new("ALicht3", 'AREA')          # hellt die Rückwand auf
        li3.energy, li3.size, li3.color, li3.use_shadow = 520, 5.0, (1.0, 0.96, 0.9), False
        lo3 = bpy.data.objects.new("ALicht3", li3)
        coll().objects.link(lo3)
        lo3.parent = g
        lo3.location, lo3.rotation_euler = (0.0, -6.3, 3.6), (math.radians(80), 0, 0)
        # Beistelltisch mit fertigen Modellen
        obj_aus_bm("ABeiT", bm_box(2.6, 0.9, 0.08, (-4.35, 4.3, 0.86)), M["holz"], parent=g)
        for (x, y) in ((-5.5, 3.95), (-3.2, 3.95), (-5.5, 4.65), (-3.2, 4.65)):
            obj_aus_bm("ABeiB", bm_box(0.09, 0.09, 0.82, (x, y, 0.41)), M["holz"], parent=g)
        # gemaltes Meer hinter dem Drehtisch
        obj_aus_bm("ALeinH", bm_box(4.9, 0.08, 2.3, (0, 4.1, 2.75)), pbr("ALeinHM", F("#8fd2f2"), 0.9), parent=g)
        obj_aus_bm("ALeinM", bm_box(4.9, 0.09, 0.8, (0, 4.09, 1.45)), pbr("ALeinMM", F("#2f86bd"), 0.9), parent=g)
        for (x, z, r_) in ((-1.5, 3.2, 0.3), (-1.1, 3.32, 0.38), (-0.68, 3.18, 0.27), (1.2, 2.72, 0.24), (1.55, 2.84, 0.34), (1.95, 2.72, 0.24)):
            obj_aus_bm("AWolke", _verschiebe(bm_zyl(r_, r_, 0.1, 24, 'Y'), (x, 4.07, z)), M["weiss"], parent=g)
        for s in (-1, 1):
            obj_aus_bm("ALeinP", bm_box(0.12, 0.12, 4.0, (s * 2.5, 4.12, 2.0)), M["holz"], parent=g)
        # Drehtisch
        obj_aus_bm("ATisch", bm_box(3.2, 3.0, 0.12, (0, 2.1, 1.0)), M["holz"], parent=g)
        for (x, y) in ((-1.45, 0.75), (1.45, 0.75), (-1.45, 3.45), (1.45, 3.45)):
            obj_aus_bm("ATischB", bm_box(0.12, 0.12, 0.95, (x, y, 0.48)), M["holz"], parent=g)
        self.mitte = Vector((0, 2.1, 1.115))
        obj_aus_bm("AMeerR", _verschiebe(bm_zyl(1.42, 1.42, 0.05, 64), (0, 2.1, 1.075)), pbr("AMessing", F("#b07f2c"), 0.6), glatt=False, parent=g)
        obj_aus_bm("AMeerP", _verschiebe(bm_zyl(1.36, 1.36, 0.06, 64), (0, 2.1, 1.08)), pbr("AMeerM", F("#2f86bd"), 0.3), parent=g)
        for (b_, x, y) in (("N", 0.0, 1.17), ("O", 1.17, 0.0), ("S", 0.0, -1.17), ("W", -1.17, 0.0)):       # N liegt vom Periskop weg
            text("AKomp" + b_, b_, 0.26, M["weiss"], parent=g, loc=(x, 2.1 + y, 1.114), tiefe=0.004)
        st = bmesh.new()
        for k in range(16):
            a = k * math.pi / 8
            if k % 4:
                b = _dreh(bm_box(0.02, 0.13 if k % 2 == 0 else 0.07, 0.004, (0, 1.24, 0)), a)
                _teil(st, _verschiebe(b, (0, 2.1, 1.114)))
        obj_aus_bm("AStriche", st, M["weiss"], parent=g)
        # Pfeile auf dem Teller: roter = Tipp des Königs, grüner = wohin das Modell wirklich fährt (Winkel im Uhrzeigersinn von Nord)
        self.pfeile = {}
        for (nm, m_) in (("tipp", "rot"), ("echt", "pfeil_gruen")):
            pg = leer("APfeil" + nm, g, loc=(0, 2.1, 1.122))
            (r0, r1, r2) = (0.2, 0.72, 1.0) if nm == "tipp" else (0.55, 0.98, 1.3)
            b = bm_box(0.1, r1 - r0 + 0.02, 0.014, (0, (r0 + r1) / 2, 0))
            sp = bmesh.new()
            v = [sp.verts.new(q) for q in ((-0.2, r1, 0.0), (0.2, r1, 0.0), (0, r2, 0.0))]
            sp.faces.new(v)
            bmesh.ops.solidify(sp, geom=sp.faces[:], thickness=0.014)
            _teil(b, sp)
            obj_aus_bm("APf" + nm, b, M[m_], parent=pg)
            if nm == "tipp":
                schrift("APfWort", "TIPP", 0.2, M["zeichen_w"], pg, loc=(0.33, 0.62, 0.02), rot=(0, 0, math.radians(191.25)), rand=0.07)
            self.pfeile[nm] = pg
        self.dreh = leer("ADreh", g, loc=tuple(self.mitte))
        e = bpy.data.objects.new("AModell", None)
        e.instance_type, e.instance_collection = 'COLLECTION', modell_coll
        coll().objects.link(e)
        e.parent = self.dreh
        e.scale = (0.025, 0.025, 0.025)
        self.modelle = [e]
        # Periskop auf Stativ
        self.peri = leer("APeri", g, loc=(0.0, -0.75, 0))
        obj_aus_bm("APeriR", _verschiebe(bm_zyl(0.07, 0.07, 0.95, 16, 'Y'), (0, 0, 1.4)), M["gold"], glatt=True, parent=self.peri)
        obj_aus_bm("APeriE", _verschiebe(bm_zyl(0.11, 0.09, 0.22, 16, 'Y'), (0, -0.52, 1.4)), M["schwarz"], glatt=True, parent=self.peri)
        obj_aus_bm("APeriV", _verschiebe(bm_zyl(0.1, 0.12, 0.2, 16, 'Y'), (0, 0.52, 1.4)), M["schwarz"], glatt=True, parent=self.peri)
        for k in range(3):
            a = k * 2 * math.pi / 3 + 0.5
            obj_aus_bm("APeriB", bm_rohr([Vector((0, 0, 1.35)), Vector((math.cos(a) * 0.45, math.sin(a) * 0.45, 0.0))], 0.03, 8), M["holz"], parent=self.peri)
        # Teppich für den König: Rot mit Goldrand und Rauten
        rot_t, gold_t = pbr("ATeppichR", F("#8e1f2a"), 0.95), pbr("ATeppichG", F("#c99a3a"), 0.9)
        obj_aus_bm("ATeppich", bm_box(3.3, 5.2, 0.02, (0, 0, 0.012)), rot_t, parent=g, loc=(-0.55, -3.0, 0))
        rahmen_ = bmesh.new()
        for (sx, sy, px, py) in ((3.0, 0.07, 0, 2.38), (3.0, 0.07, 0, -2.38), (0.07, 4.83, 1.47, 0), (0.07, 4.83, -1.47, 0), (2.7, 0.025, 0, 2.22), (2.7, 0.025, 0, -2.22), (0.025, 4.47, 1.34, 0), (0.025, 4.47, -1.34, 0)):
            _teil(rahmen_, bm_box(sx, sy, 0.006, (px, py, 0.026)))
        for iy in range(-3, 4):
            for ix in range(-1, 2):
                r_ = _dreh(bm_box(0.2, 0.2, 0.006, (0, 0, 0)), math.pi / 4)
                _teil(rahmen_, _verschiebe(r_, (ix * 0.8 + (0.4 if iy % 2 else 0) - (0.2 if iy % 2 else 0), iy * 0.62, 0.026)))
        obj_aus_bm("ATeppichM", rahmen_, gold_t, parent=g, loc=(-0.55, -3.0, 0))
        fr = bmesh.new()
        for k in range(26):
            for sy in (-1, 1):
                _teil(fr, bm_box(0.05, 0.12, 0.01, (-1.6 + k * 0.128, sy * 2.66, 0.008)))
        obj_aus_bm("ATeppichF", fr, gold_t, parent=g, loc=(-0.55, -3.0, 0))
        # gerahmte Musterentwürfe an der linken Wand (das Muster liegt in Schiffsmetern, deshalb große Fläche und kleiner Maßstab)
        for k, (y, z, br_, ho_) in enumerate(((2.9, 4.45, 46.0, 24.0), (0.9, 4.6, 40.0, 26.0), (-1.1, 4.4, 46.0, 24.0))):
            bi = leer("ABild%d" % k, g, loc=(-6.32, y, z), rot=(0, 0, math.pi / 2))
            sk = 0.034
            t_ = obj_aus_bm("ABildF", bm_box(br_, 0.6, ho_, (0, 0, 9.0)), M["muster_n"][k * 2 % 6], parent=bi, loc=(0, 0, -9.0 * sk))
            t_.scale = (sk, sk, sk)
            for (sx, sz, px, pz) in ((br_ * sk + 0.14, 0.08, 0, ho_ * sk / 2 + 0.03), (br_ * sk + 0.14, 0.08, 0, -ho_ * sk / 2 - 0.03), (0.08, ho_ * sk + 0.14, br_ * sk / 2 + 0.03, 0), (0.08, ho_ * sk + 0.14, -br_ * sk / 2 - 0.03, 0)):
                obj_aus_bm("ABildR", bm_box(sx, 0.07, sz, (px, -0.01, pz)), gold_t, parent=bi)
        # Hängelampe über dem Drehteller
        self.lampe = leer("ALampe", g)
        obj_aus_bm("ALampeK", bm_zyl(0.015, 0.015, 2.1, 6), M["eisen"], parent=self.lampe, loc=(0.0, 2.1, 5.0))
        obj_aus_bm("ALampeS", bm_lathe([(0.06, 0.34), (0.12, 0.3), (0.42, 0.02), (0.44, 0.0), (0.4, 0.0), (0.1, 0.26), (0.0, 0.28)], 40), M["gruen"], glatt=True, parent=self.lampe, loc=(0.0, 2.1, 3.62))
        obj_aus_bm("ALampeL", bm_kugel(0.12, 18, 12), M["lampe"], glatt=True, parent=self.lampe, loc=(0.0, 2.1, 3.68))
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
        for i, (x, dr) in enumerate(((-4.95, 0.25), (-3.75, -0.2))):
            e = bpy.data.objects.new("ABei%d" % i, None)
            e.instance_type, e.instance_collection = 'COLLECTION', varianten[(i * 2 + 1) % len(varianten)]
            coll().objects.link(e)
            e.parent = g
            e.scale, e.location, e.rotation_euler = (0.0155,) * 3, (x, 4.3, 0.92), (0, 0, dr)
            self.modelle.append(e)
        for k, (x, y) in enumerate(((-2.85, 1.0), (-2.3, 1.4), (2.45, 0.7), (2.95, 1.2))):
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
        self.schirm = leer("Sonnenschirm", g, loc=(9.5, 7.0, h(9.5, 7.0)))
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


# ======================= Requisiten =======================
def schrift(name, inhalt, gr, fuell, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), rand=0.07, rand_mat=None, serif=False):
    """Comic-Schrift: helle Füllung mit dunklem Rand (lesbar vor jedem Hintergrund). Gibt den Halter zurück."""
    g = leer(name, parent, loc=loc, rot=rot)
    text(name + "F", inhalt, gr, fuell, parent=g, loc=(0, 0, 0.02 * gr), serif=serif)
    r = text(name + "R", inhalt, gr, rand_mat or M["zeichen_s"], parent=g, loc=(0, 0, 0), serif=serif)
    r.data.offset = rand * gr
    return g


class Pinsel:
    """Malerpinsel am Stiel: Griff im Ursprung, Borsten nach +z, vorn frische Farbe."""
    def __init__(self, name, laenge, farbe_mat, breite=0.34):
        g = self.g = leer(name)
        self.laenge = laenge
        obj_aus_bm(name + "St", _verschiebe(bm_zyl(0.03, 0.022, laenge, 10), (0, 0, laenge / 2)), M["holz"], glatt=True, parent=g)
        k = breite / 0.34
        obj_aus_bm(name + "Z", bm_box(breite, 0.09 * k, 0.16 * k, (0, 0, laenge + 0.06 * k)), M["gold"], parent=g)
        obj_aus_bm(name + "B", bm_box(breite * 0.96, 0.08 * k, 0.28 * k, (0, 0, laenge + 0.28 * k)), M["torte"], parent=g)
        b = bm_box(breite * 1.0, 0.1 * k, 0.2 * k, (0, 0, laenge + 0.44 * k))
        for v in b.verts:
            if v.co.z > laenge + 0.44 * k:
                v.co.x *= 0.82
                v.co.y *= 0.4
        obj_aus_bm(name + "F", b, farbe_mat, parent=g)

    def setze(self, hand, richtung=(0, 0, 1), dreh=0.0):
        """richtung: wohin die Borsten zeigen (Weltvektor), dreh: Drehung um den Stiel."""
        q = Vector(richtung).normalized().to_track_quat('Z', 'Y')
        self.g.location = hand
        self.g.rotation_euler = (q @ Matrix.Rotation(dreh, 4, 'Z').to_quaternion()).to_euler()


class Roller:
    """Farbroller: Stiel von der Hand bis zur Bordwand, Rolle liegt an. Vier Farben zur Wahl."""
    def __init__(self, name="Roller", mats=None):
        g = self.g = leer(name)
        self.stiel = obj_aus_bm(name + "St", _verschiebe(bm_zyl(0.024, 0.024, 1.0, 10), (0, 0, 0.5)), M["holz"], glatt=True, parent=g)
        self.kopf = leer(name + "K", g)
        obj_aus_bm(name + "Bue", bm_rohr([Vector((0, 0, -0.16)), Vector((0.29, 0, -0.16)), Vector((0.29, 0, 0.0)), Vector((0.2, 0, 0.0))], 0.014, 8), M["stahl_weiss"], glatt=True, parent=self.kopf)
        self.rollen = [obj_aus_bm(name + "R%d" % i, bm_zyl(0.1, 0.1, 0.46, 22, 'X'), m, glatt=True, parent=self.kopf) for i, m in enumerate(mats or M["farbe"])]

    def setze(self, hand, kontakt, farbe=0):
        d = Vector(kontakt) - Vector(hand)
        self.g.location = hand
        self.g.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
        self.stiel.scale = (1, 1, max(0.05, d.length - 0.14))
        self.kopf.location = (0, 0, d.length)
        return [(o, i == farbe % len(self.rollen)) for i, o in enumerate(self.rollen)]


class Tropfen:
    """Spritzer (Farbe oder Wasser): fliegen im Bogen, laufend oder als einzelner Stoß ab t0."""
    def __init__(self, name, n, mats, r=(0.03, 0.09), seed=3):
        self.g = leer(name)
        rr = random.Random(seed)
        self.p = []
        for i in range(n):
            b = bm_ico(1.0, 2)
            for v in b.verts:
                v.co.z *= 1.25
            o = obj_aus_bm(name + "T", b, mats[i % len(mats)], glatt=True, parent=self.g)
            self.p.append((o, rr.random(), rr.uniform(0, 2 * math.pi), rr.uniform(0.25, 1.0), rr.uniform(0.45, 1.0), rr.uniform(*r)))

    def aus(self):
        for q in self.p:
            q[0].scale = (0, 0, 0)

    def setze(self, t, quelle, weite=1.6, hoch=2.4, dauer=0.8, t0=None, zug=(0, 0, 0), gross=1.0, schwer=9.0, streck=1.0):
        for (o, ph, w, v, vz, r) in self.p:
            if t0 is None:
                alt = ((t / dauer + ph) % 1.0) * dauer
            else:
                alt = t - t0 - 0.12 * ph
                if alt <= 0 or alt > dauer:
                    o.scale = (0, 0, 0)
                    continue
            u = alt / dauer
            v0 = Vector((math.cos(w) * v * weite + zug[0], math.sin(w) * v * weite + zug[1], vz * hoch + zug[2]))
            o.location = Vector(quelle) + v0 * alt - Vector((0, 0, 0.5 * schwer * alt * alt))
            k = r * gross * min(1.0, 0.4 + 6 * u) * (1.0 if u < 0.7 else (1 - u) / 0.3)
            fl = v0 - Vector((0, 0, schwer * alt))
            zieh = 1.0 + min(1.6, 0.16 * fl.length) * streck
            if fl.length > 1e-3:
                o.rotation_euler = fl.to_track_quat('Z', 'Y').to_euler()
            o.scale = (k / math.sqrt(zieh), k / math.sqrt(zieh), k * zieh)


class Sonnenscheibe:
    """Große gemalte Sonne am Himmel mit weichem Hof, schaut immer zur Kamera."""
    def __init__(self, name="SonneBild"):
        self.g = leer(name)
        def scheibe(r):
            return bm_zyl(r, r, 0.001, 72)
        o = obj_aus_bm(name + "K", scheibe(1.0), emission(name + "K", F("#fff6cf"), 1.0), parent=self.g)
        m, nt, out = neues_mat(name + "Hof")
        tc = N(nt, 'ShaderNodeTexCoord')
        le = N(nt, 'ShaderNodeVectorMath', _operation='LENGTH')
        L(nt, tc.outputs['Object'], le.inputs[0])
        mr = N(nt, 'ShaderNodeMapRange', _interpolation_type='SMOOTHSTEP')
        for k, v in (('From Min', 0.95), ('From Max', 3.4), ('To Min', 0.85), ('To Max', 0.0)):
            mr.inputs[k].default_value = v
        L(nt, le.outputs['Value'], mr.inputs['Value'])
        em = N(nt, 'ShaderNodeEmission', Color=F("#ffe08a"), Strength=1.0)
        tr = N(nt, 'ShaderNodeBsdfTransparent')
        mx = N(nt, 'ShaderNodeMixShader')
        L(nt, mr.outputs['Result'], mx.inputs['Fac'])
        L(nt, tr.outputs[0], mx.inputs[1])
        L(nt, em.outputs[0], mx.inputs[2])
        L(nt, mx.outputs[0], out.inputs[0])
        try:
            m.surface_render_method = 'BLENDED'
        except Exception:
            pass
        h = obj_aus_bm(name + "H", scheibe(3.4), m, parent=self.g, loc=(0, 0, -0.01))
        for q in (o, h):
            q.visible_shadow = q.visible_diffuse = q.visible_glossy = False

    def setze(self, kam, zur_sonne, r=150.0, abstand=2600.0):
        d = Vector(zur_sonne).normalized()
        self.g.location = Vector(kam.pos) + d * abstand
        self.g.rotation_euler = (-d).to_track_quat('Z', 'Y').to_euler()
        self.g.scale = (r, r, r)


class Zielgrafik:
    """Erklärbild von oben: gestrichelter Kurs des Schiffs, Torpedobahn, Treffpunkt mit Kreuz und die Wörter JETZT / GLEICH."""
    def __init__(self, name="Ziel", n=30):
        self.g = leer(name)
        self.kurs = [obj_aus_bm(name + "K", bm_box(1.5, 4.2, 0.2), M["zeichen_w"], parent=self.g) for _ in range(n)]
        self.bahn = [obj_aus_bm(name + "B", bm_box(1.5, 3.6, 0.2), M["zeichen_g"], parent=self.g) for _ in range(n)]
        self.kreuz = leer(name + "X", self.g)
        for s in (-1, 1):
            obj_aus_bm(name + "XS", bm_box(3.4, 20, 0.3, (0, 0, -0.1)), M["zeichen_s"], parent=self.kreuz, rot=(0, 0, s * math.pi / 4))
            obj_aus_bm(name + "XR", bm_box(2.2, 18.6, 0.3, (0, 0, 0.25)), M["zeichen_r"], parent=self.kreuz, rot=(0, 0, s * math.pi / 4))
        for (r0, r1, m, z) in ((12.4, 1.5, "zeichen_s", -0.15), (12.4, 0.85, "zeichen_r", 0.35)):
            obj_aus_bm(name + "XK", _flach(bm_torus(r0, r1, 72, 8), 0.12), M[m], parent=self.kreuz, loc=(0, 0, z))
        self.geist = leer(name + "Geist", self.g)
        hb, ub, dk, halb, dh = _rumpf(n=24)
        for q in (hb, ub, dk):
            q.free()
        b = bmesh.new()
        rand_ = []
        for i in range(41):
            q = i / 40
            rand_.append(Vector((-SCHIFF_L / 2 + SCHIFF_L * q, max(halb(q)[0], 0.05), 0)))
        ring = rand_ + [Vector((v.x, -v.y, 0)) for v in reversed(rand_)]
        b.faces.new([b.verts.new(v) for v in ring])
        geist_m, nt, out = neues_mat(name + "GeistM")          # durchscheinend weiß, ohne Licht der Szene
        mx = N(nt, 'ShaderNodeMixShader')
        mx.inputs['Fac'].default_value = 0.38
        L(nt, N(nt, 'ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1])
        L(nt, N(nt, 'ShaderNodeEmission', Color=(1, 1, 1, 1), Strength=1.0).outputs[0], mx.inputs[2])
        L(nt, mx.outputs[0], out.inputs[0])
        geist_m.surface_render_method = 'BLENDED'
        obj_aus_bm(name + "GF", b, geist_m, parent=self.geist)
        obj_aus_bm(name + "GR", _flach(bm_rohr(ring + [ring[0]], 0.55, 6), 0.3), M["zeichen_w"], parent=self.geist, loc=(0, 0, 0.1))
        self.jetzt = schrift(name + "Jetzt", "JETZT", 9.0, M["zeichen_w"], self.g, rand=0.075)
        self.gleich = schrift(name + "Gleich", "GLEICH", 9.0, M["zeichen_g"], self.g, rand=0.075)
        for o in self.g.children_recursive:
            o.visible_shadow = False
            o.visible_diffuse = o.visible_glossy = False

    @staticmethod
    def strecke(teile, a, b, f, abstand=6.2, versatz=0.0, z=0.0):
        """Striche von a nach b bis zum Anteil f; versatz lässt sie wandern."""
        a, b = Vector(a), Vector(b)
        d = b - a
        w = math.atan2(-d.x, d.y)
        d.normalize()
        l_ = (b - a).length
        for i, o in enumerate(teile):
            q = i * abstand + (versatz % abstand) + 2.0
            if q > l_ * f:
                o.scale = (0, 0, 0)
                continue
            p_ = a + d * q
            o.location, o.rotation_euler, o.scale = (p_.x, p_.y, a.z + z), (0, 0, w), (1, 1, 1)


def _flach(b, k):
    for v in b.verts:
        v.co.z *= k
    return b


class Knall:
    """Comic-Stern mit Wort, schaut zur Kamera (für den Treffer mit dem Boxhandschuh)."""
    def __init__(self, name, wort):
        self.g = leer(name)
        def stern(r0, r1, n=13, z=0.0, seed=1):
            rr = random.Random(seed)
            b = bmesh.new()
            m_ = b.verts.new((0, 0, z))
            v = []
            for i in range(2 * n):
                r = (r1 * rr.uniform(0.88, 1.12)) if i % 2 == 0 else r0
                v.append(b.verts.new((r * 1.15 * math.cos(math.pi * i / n), r * math.sin(math.pi * i / n), z)))
            for i in range(2 * n):
                b.faces.new((m_, v[i], v[(i + 1) % (2 * n)]))
            return b
        obj_aus_bm(name + "S0", stern(0.78, 1.14, z=-0.03), M["zeichen_s"], parent=self.g)
        obj_aus_bm(name + "S1", stern(0.72, 1.06, z=-0.02), M["zeichen_r"], parent=self.g)
        obj_aus_bm(name + "S2", stern(0.56, 0.84, z=-0.01), M["zeichen_g"], parent=self.g)
        schrift(name + "W", wort, 0.46, M["zeichen_w"], self.g, loc=(0, 0, 0.0), rand=0.08)
        for o in self.g.children_recursive:
            o.visible_shadow = False
            o.visible_diffuse = o.visible_glossy = False

    def setze(self, pos, kam, gross, neig=0.12):
        d = Vector(kam.pos) - Vector(pos)
        q = d.to_track_quat('Z', 'Y') @ Matrix.Rotation(neig, 4, 'Z').to_quaternion()
        self.g.location, self.g.rotation_euler, self.g.scale = pos, q.to_euler(), (max(gross, 1e-4),) * 3


class Rabattschild:
    """Holzschild am Pfahl: VERSICHERUNG / RABATT! (ohne Zahl – die Höhe des Nachlasses ist nicht belegt)."""
    def __init__(self, name="Rabatt"):
        g = self.g = leer(name)
        obj_aus_bm(name + "Pf", bm_box(0.12, 0.12, 2.9, (0, 0.09, 1.05)), M["holz"], parent=g)
        obj_aus_bm(name + "Rand", bm_box(2.2, 0.07, 1.06, (0, 0.0, 2.35)), M["rot"], parent=g)
        obj_aus_bm(name + "Tafel", bm_box(2.06, 0.08, 0.92, (0, -0.01, 2.35)), M["weiss"], parent=g)
        text(name + "T1", "VERSICHERUNG", 0.2, M["tinte"], parent=g, loc=(0, -0.06, 2.63), rot=(math.pi / 2, 0, 0), tiefe=0.004)
        text(name + "T2", "RABATT!", 0.44, M["rot"], parent=g, loc=(0, -0.06, 2.24), rot=(math.pi / 2, 0, 0), tiefe=0.006)


def kielwasser(name, parent=None, seed=1):
    """Schaumbänder für ferne Schiffe (feste Fläche knapp über dem Wasser)."""
    if "schaum_fern" not in M:
        M["schaum_fern"] = mat_schaum("SchaumFern")
    teile = schiffsschaum(name, parent, M["schaum_fern"])
    for o in teile:
        o.location.z = 0.52
    return teile


def rauchfahne(name, schlote, parent=None, seed=1, laenge=34.0):
    """Feste helle Rauchfahne für ferne Schiffe (ein Netz): aus dem mittleren Schornstein, unregelmäßige Ballen."""
    rr = random.Random(seed)
    b = bmesh.new()
    s_ = schlote[1]
    n = 34
    for i in range(n):
        u = (i + rr.random()) / n
        k = bm_ico(1.0, 2)
        r = (0.75 + 2.3 * u ** 0.8) * rr.uniform(0.55, 1.15) * (1 if u < 0.75 else 1 - 0.7 * (u - 0.75) / 0.25)
        for v in k.verts:
            v.co *= r * (0.82 + 0.42 * abs(noise.noise(v.co * 1.7 + Vector((i, seed, 0)))))
        st = 0.3 + 2.6 * u
        _teil(b, _verschiebe(k, (s_.x - laenge * u + rr.uniform(-1, 1) * st * 0.6, s_.y + rr.uniform(-1, 1) * st, s_.z + 0.4 + 5.5 * u ** 0.7 + rr.uniform(-1, 1) * st * 0.6)))
    return obj_aus_bm(name, b, M["rauch_fern"], glatt=True, parent=parent)


def modell(name, material, fahrt=False, seed=1):
    """Schiff als eigene Sammlung für Kopien (Modelle im Atelier, Geleitzug). Gibt die Sammlung zurück."""
    c = bpy.data.collections.new(name)
    alt = AKTIV["coll"]
    AKTIV["coll"] = c
    s_ = Schiff(name, material, einfach=True)
    if fahrt:
        kielwasser(name + "Kiel", s_.g, seed)
        rauchfahne(name + "Fahne", s_.schlote, s_.g, seed)
    AKTIV["coll"] = alt
    return c


class Zirkusdach:
    """Was der Admiral sieht: rot-weißes Zeltdach mit Wimpel, ploppt auf den Aufbau des Schiffs."""
    def __init__(self, name="Zirkus", r=6.2, h=5.2, n=16):
        g = self.g = leer(name)
        for k in range(n):
            a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
            b = bmesh.new()
            prof = [(0.25, h), (r * 0.42, h * 0.5), (r * 0.78, h * 0.2), (r, 0.0)]       # durchhängende Zeltbahn
            v = [(b.verts.new((q * math.cos(a0), q * math.sin(a0), z)), b.verts.new((q * math.cos(a1), q * math.sin(a1), z))) for (q, z) in prof]
            for i in range(3):
                b.faces.new((v[i][0], v[i + 1][0], v[i + 1][1], v[i][1]))
            am = (a0 + a1) / 2                                                           # Zacken am Rand
            u = [b.verts.new((r * math.cos(a0), r * math.sin(a0), 0)), b.verts.new((r * math.cos(a1), r * math.sin(a1), 0)), b.verts.new((r * 0.985 * math.cos(am), r * 0.985 * math.sin(am), -1.0))]
            b.faces.new(u)
            obj_aus_bm(name + "B", b, M["rot"] if k % 2 else M["weiss"], parent=g)
        obj_aus_bm(name + "M", _verschiebe(bm_zyl(0.12, 0.09, 2.6, 12), (0, 0, h + 1.2)), M["gold"], glatt=True, parent=g)
        obj_aus_bm(name + "K", _verschiebe(bm_kugel(0.24, 16, 10), (0, 0, h + 2.6)), M["gold"], glatt=True, parent=g)
        f = bmesh.new()
        f.faces.new([f.verts.new(p) for p in ((0, 0, h + 2.4), (0, 0, h + 1.3), (2.1, 0, h + 1.85))])
        self.fahne = obj_aus_bm(name + "F", f, M["gelb_schrift"], parent=g)


class Klecks:
    """Einzelner dicker Farbtropfen, der dem Admiral auf die Mütze fällt."""
    def __init__(self, name="Klecks", mat_=None):
        b = bm_kugel(0.075, 18, 12)
        for v in b.verts:
            if v.co.z > 0:
                v.co.z *= 1.9
                f = 1 - (v.co.z / 0.1425) * 0.85
                v.co.x *= f
                v.co.y *= f
        self.g = obj_aus_bm(name, b, mat_ or M["farbe"][3], glatt=True)
