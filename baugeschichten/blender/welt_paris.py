# Welt für Baugeschichten Folge 1 „Das Museum mit den Rohren außen“: Pariser Platz, Stadthäuser, Rohrmuseum (Stahlskelett,
# bunte Rohre, rote Rolltreppenröhre), Marmorpalast der Konkurrenz, Saal im Palast, Requisiten. Alles aus Code.
# Farben nach baugeschichten/FORMAT.md Abschnitt 3 (Ansicht „Standard“, Farben = sRGB-Werte).
import bpy, bmesh, math, random, os
import numpy as np
from mathutils import Vector, Matrix, noise
import werkzeug as WZ
from werkzeug import (F, N, L, neues_mat, pbr, emission, leer, obj_aus_bm, obj_aus_daten, bm_box, bm_zyl, bm_rohr, bm_kugel,
                      bm_ico, bm_torus, bm_lathe, bevel, text, coll, AKTIV, sammlung, dunst)

R = random.Random(11)
M = {}

# ---------------- Maße ----------------
MUS_X = (-27.0, 27.0)     # Rohrmuseum (Länge in x)
MUS_Y = (22.0, 42.0)      # Glasfassade vorn bei y=22, hinten 42
MUS_ETAGE = 4.4
MUS_ETAGEN = 6
MUS_SAEULEN_Y = 19.6      # Stahlskelett vor der Glasfassade
MUS_SAEULEN_X = [-27, -18, -9, 0, 9, 18, 27]
MUS_HALLE = 1             # dieses Geschoss ist doppelt hoch (Saal für den Wal): Decke darüber fehlt
PFLASTER = ("#d2a979", "#c39869", "#ddcaab")   # Platten zwei Töne + helle Fuge (warmer Sandstein, Ziel: Sättigung wie Vorbild)
PAL_Y = -28.0             # Palast: Vorderkante der Treppe oben (Fassade zeigt nach +y)
PAL_SAEULEN_X = [-14, -10, -6, -2, 2, 6, 10, 14]
PAL_PODEST = 2.5
INNEN_PALAST = Vector((0, -400, 0))


def _teil(bm_all, b, mi=0):
    for f in b.faces:
        f.material_index = mi
    me = bpy.data.meshes.new("tmp")
    b.to_mesh(me)
    b.free()
    bm_all.from_mesh(me)
    bpy.data.meshes.remove(me)


def _verschiebe(b, v):
    bmesh.ops.translate(b, vec=v, verts=b.verts)
    return b


def _scheibe(a, b, hoehe):
    """Senkrechte Glasfläche von a nach b (eine Lage)."""
    bm = bmesh.new()
    v = [bm.verts.new(p) for p in (a, b, (b[0], b[1], b[2] + hoehe), (a[0], a[1], a[2] + hoehe))]
    bm.faces.new(v)
    return bm


def _dreh(b, winkel, achse='Z', zentrum=(0, 0, 0)):
    bmesh.ops.rotate(b, verts=b.verts, cent=zentrum, matrix=Matrix.Rotation(winkel, 3, achse))
    return b


# ======================= Materialien =======================
def mat_pflaster():
    """Platz: rechteckige Steinplatten im Verband (warmer Sandstein), helle Fugen, leichte Farbstreuung je Platte."""
    m, nt, out = neues_mat("Pflaster")
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.8)
    tc = N(nt, 'ShaderNodeTexCoord')
    br = N(nt, 'ShaderNodeTexBrick', _offset=0.5, _squash=1.0)
    br.inputs['Color1'].default_value = F(PFLASTER[0])
    br.inputs['Color2'].default_value = F(PFLASTER[1])
    br.inputs['Mortar'].default_value = F(PFLASTER[2])
    br.inputs['Scale'].default_value = 1.0
    br.inputs['Mortar Size'].default_value = 0.025
    br.inputs['Mortar Smooth'].default_value = 0.3
    br.inputs['Bias'].default_value = 0.0
    br.inputs['Brick Width'].default_value = 0.9
    br.inputs['Row Height'].default_value = 0.45
    L(nt, tc.outputs['Object'], br.inputs['Vector'])
    L(nt, dunst(nt, br.outputs['Color'], start=60, ende=500, staerke=0.35, farbe="#b9d4ec"), p.inputs['Base Color'])
    bp = N(nt, 'ShaderNodeBump', Strength=0.35, Distance=0.04)
    inv = N(nt, 'ShaderNodeMath', _operation='SUBTRACT')
    inv.inputs[0].default_value = 1.0
    L(nt, br.outputs['Fac'], inv.inputs[1])
    L(nt, inv.outputs[0], bp.inputs['Height'])
    L(nt, bp.outputs[0], p.inputs['Normal'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_pflaster_alt():
    m, nt, out = neues_mat("PflasterAlt")
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.8)
    tc = N(nt, 'ShaderNodeTexCoord')
    mp = N(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (3.2, 4.4, 1)
    L(nt, tc.outputs['Object'], mp.inputs['Vector'])
    vo = N(nt, 'ShaderNodeTexVoronoi', Scale=1.0, Randomness=0.85)
    vo.feature = 'DISTANCE_TO_EDGE'
    L(nt, mp.outputs[0], vo.inputs['Vector'])
    vf = N(nt, 'ShaderNodeTexVoronoi', Scale=1.0, Randomness=0.85)
    L(nt, mp.outputs[0], vf.inputs['Vector'])
    rmp = N(nt, 'ShaderNodeValToRGB')
    rmp.color_ramp.elements[0].color = F(PFLASTER[0])
    rmp.color_ramp.elements[1].color = F(PFLASTER[1])
    L(nt, vf.outputs['Color'], rmp.inputs[0])
    fuge = N(nt, 'ShaderNodeMapRange')
    L(nt, vo.outputs['Distance'], fuge.inputs['Value'])
    fuge.inputs['From Min'].default_value = 0.02
    fuge.inputs['From Max'].default_value = 0.07
    mix = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, fuge.outputs['Result'], mix.inputs['Factor'])
    mix.inputs[6].default_value = F(PFLASTER[2])
    L(nt, rmp.outputs[0], mix.inputs[7])
    L(nt, dunst(nt, mix.outputs[2], start=60, ende=500, staerke=0.35, farbe="#b9d4ec"), p.inputs['Base Color'])
    bp = N(nt, 'ShaderNodeBump', Strength=0.5, Distance=0.05)
    L(nt, fuge.outputs['Result'], bp.inputs['Height'])
    L(nt, bp.outputs[0], p.inputs['Normal'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_stein(name, farbe, rau=0.85):
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=rau)
    nz = N(nt, 'ShaderNodeTexNoise', Scale=3.0, Detail=4.0)
    mr = N(nt, 'ShaderNodeMapRange')
    mr.inputs['To Min'].default_value = 0.92
    mr.inputs['To Max'].default_value = 1.04
    L(nt, nz.outputs['Fac'], mr.inputs['Value'])
    mul = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
    mul.inputs['Factor'].default_value = 1.0
    mul.inputs[6].default_value = F(farbe)
    cm = N(nt, 'ShaderNodeCombineColor')
    for i in range(3):
        L(nt, mr.outputs['Result'], cm.inputs[i])
    L(nt, cm.outputs[0], mul.inputs[7])
    L(nt, dunst(nt, mul.outputs[2], start=60, ende=500, staerke=0.35, farbe="#b9d4ec"), p.inputs['Base Color'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_marmor(name="Marmor", farbe="#f4ead8", ader="#c4b294", platten=True, wolke="#e9dcc4", tief=0.55):
    """Heller Marmor: weiche Wolken, dünne unregelmäßige Adern; außen als große Platten mit feinen Fugen.
    Fugen nur auf senkrechten Flächen (u = x + y, v = z), Oberseiten bleiben glatt."""
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.32)
    tc = N(nt, 'ShaderNodeTexCoord')
    # Wolken
    n1 = N(nt, 'ShaderNodeTexNoise', Scale=0.35, Detail=3.0)
    L(nt, tc.outputs['Object'], n1.inputs['Vector'])
    m1 = N(nt, 'ShaderNodeMapRange')
    m1.inputs['From Min'].default_value, m1.inputs['From Max'].default_value = 0.38, 0.68
    L(nt, n1.outputs['Fac'], m1.inputs['Value'])
    c1 = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    c1.inputs[6].default_value, c1.inputs[7].default_value = F(farbe), F(wolke)
    L(nt, m1.outputs['Result'], c1.inputs['Factor'])
    # Adern: Mittellinie eines verzerrten Rauschens, sehr schmal
    n2 = N(nt, 'ShaderNodeTexNoise', Scale=0.55, Detail=6.0, Roughness=0.55, Distortion=0.9)
    L(nt, tc.outputs['Object'], n2.inputs['Vector'])
    ab = N(nt, 'ShaderNodeMath', _operation='SUBTRACT')
    ab.inputs[1].default_value = 0.5
    L(nt, n2.outputs['Fac'], ab.inputs[0])
    be = N(nt, 'ShaderNodeMath', _operation='ABSOLUTE')
    L(nt, ab.outputs[0], be.inputs[0])
    m2 = N(nt, 'ShaderNodeMapRange')
    m2.inputs['From Min'].default_value, m2.inputs['From Max'].default_value = 0.0, 0.016
    m2.inputs['To Min'].default_value, m2.inputs['To Max'].default_value = tief, 0.0
    L(nt, be.outputs[0], m2.inputs['Value'])
    c2 = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, m2.outputs['Result'], c2.inputs['Factor'])
    L(nt, c1.outputs[2], c2.inputs[6])
    c2.inputs[7].default_value = F(ader)
    col = c2.outputs[2]
    if platten:
        sep = N(nt, 'ShaderNodeSeparateXYZ')
        L(nt, tc.outputs['Object'], sep.inputs[0])
        xy = N(nt, 'ShaderNodeMath', _operation='ADD')
        L(nt, sep.outputs['X'], xy.inputs[0])
        L(nt, sep.outputs['Y'], xy.inputs[1])
        uv = N(nt, 'ShaderNodeCombineXYZ')
        L(nt, xy.outputs[0], uv.inputs[0])
        L(nt, sep.outputs['Z'], uv.inputs[1])
        br = N(nt, 'ShaderNodeTexBrick', _offset=0.5, _squash=1.0)
        br.inputs['Color1'].default_value = (1, 1, 1, 1)
        br.inputs['Color2'].default_value = (0.93, 0.92, 0.90, 1)
        br.inputs['Mortar'].default_value = (0.70, 0.66, 0.60, 1)
        br.inputs['Scale'].default_value = 1.0
        br.inputs['Mortar Size'].default_value = 0.022
        br.inputs['Mortar Smooth'].default_value = 0.2
        br.inputs['Bias'].default_value = 0.0
        br.inputs['Brick Width'].default_value = 2.4
        br.inputs['Row Height'].default_value = 1.2
        L(nt, uv.outputs[0], br.inputs['Vector'])
        geo = N(nt, 'ShaderNodeNewGeometry')
        gs = N(nt, 'ShaderNodeSeparateXYZ')
        L(nt, geo.outputs['Normal'], gs.inputs[0])
        nz = N(nt, 'ShaderNodeMath', _operation='ABSOLUTE')
        L(nt, gs.outputs['Z'], nz.inputs[0])
        wand = N(nt, 'ShaderNodeMath', _operation='LESS_THAN')
        L(nt, nz.outputs[0], wand.inputs[0])
        wand.inputs[1].default_value = 0.5
        mu = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
        L(nt, wand.outputs[0], mu.inputs['Factor'])
        L(nt, col, mu.inputs[6])
        L(nt, br.outputs['Color'], mu.inputs[7])
        col = mu.outputs[2]
    L(nt, dunst(nt, col, start=60, ende=500, staerke=0.3, farbe="#b9d4ec"), p.inputs['Base Color'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_fern(name, farbe, farbe2=None):
    """Ferne Stadt: Farbe mit starker Luftperspektive (Dunst Richtung Himmelsblau)."""
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.9)
    r = N(nt, 'ShaderNodeRGB')
    r.outputs[0].default_value = F(farbe)
    L(nt, dunst(nt, r.outputs[0], start=90, ende=620, staerke=0.82, farbe="#a9d0ee"), p.inputs['Base Color'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_wal():
    """Walhaut: blauer Rücken, heller Bauch mit Kehlfurchen – die Grenze ist eine saubere Linie (aus der Höhe im Objekt)."""
    m, nt, out = neues_mat("WalHaut")
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.3)
    tc = N(nt, 'ShaderNodeTexCoord')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, tc.outputs['Object'], sep.inputs[0])
    # Grenze leicht geschwungen: vorn höher (Kiefer), hinten tiefer
    sn = N(nt, 'ShaderNodeMath', _operation='MULTIPLY_ADD')
    L(nt, sep.outputs['X'], sn.inputs[0])
    sn.inputs[1].default_value = 0.045
    sn.inputs[2].default_value = -0.62
    d = N(nt, 'ShaderNodeMath', _operation='SUBTRACT')
    L(nt, sep.outputs['Z'], d.inputs[0])
    L(nt, sn.outputs[0], d.inputs[1])
    mr = N(nt, 'ShaderNodeMapRange')
    mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value = -0.02, 0.02
    L(nt, d.outputs[0], mr.inputs['Value'])
    # Kehlfurchen: feine dunklere Längslinien am Bauch, nur vordere Hälfte
    fw = N(nt, 'ShaderNodeMath', _operation='MULTIPLY')
    L(nt, sep.outputs['Y'], fw.inputs[0])
    fw.inputs[1].default_value = 21.0
    fs = N(nt, 'ShaderNodeMath', _operation='SINE')
    L(nt, fw.outputs[0], fs.inputs[0])
    fr = N(nt, 'ShaderNodeMapRange')
    fr.inputs['From Min'].default_value, fr.inputs['From Max'].default_value = 0.80, 0.97
    fr.inputs['To Max'].default_value = 0.42
    L(nt, fs.outputs[0], fr.inputs['Value'])
    fx = N(nt, 'ShaderNodeMapRange')
    fx.inputs['From Min'].default_value, fx.inputs['From Max'].default_value = -1.2, 0.6
    L(nt, sep.outputs['X'], fx.inputs['Value'])
    fm = N(nt, 'ShaderNodeMath', _operation='MULTIPLY')
    L(nt, fr.outputs['Result'], fm.inputs[0])
    L(nt, fx.outputs['Result'], fm.inputs[1])
    bauch = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    bauch.inputs[6].default_value, bauch.inputs[7].default_value = F("#dcf0fa"), F("#8fb8d4")
    L(nt, fm.outputs[0], bauch.inputs['Factor'])
    mix = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, mr.outputs['Result'], mix.inputs['Factor'])
    L(nt, bauch.outputs[2], mix.inputs[6])
    mix.inputs[7].default_value = F("#2a78d6")
    L(nt, mix.outputs[2], p.inputs['Base Color'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


ROHRFARBEN = {"blau": "#1f6fd1", "gruen": "#2fa84a", "gelb": "#f2c200", "rot": "#d8261c", "grau": "#b3b6b8"}


def mat_rohr(name, farbe):
    """Rohrfarbe mit Anstrich-Front: Wert-Node 'Front' (0..1 entlang der Rohrachse, generierte z-Koordinate).
    Unter der Front frisch gestrichen, darüber graue Grundierung."""
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.35, Metallic=0.15)
    try:
        p.inputs['Coat Weight'].default_value = 0.3
    except Exception:
        pass
    tc = N(nt, 'ShaderNodeTexCoord')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, tc.outputs['Generated'], sep.inputs[0])
    front = N(nt, 'ShaderNodeValue')
    front.name = "Front"
    front.outputs[0].default_value = 1.1
    d = N(nt, 'ShaderNodeMath', _operation='SUBTRACT')
    L(nt, front.outputs[0], d.inputs[0])
    L(nt, sep.outputs['Z'], d.inputs[1])
    mr = N(nt, 'ShaderNodeMapRange')
    L(nt, d.outputs[0], mr.inputs['Value'])
    mr.inputs['From Min'].default_value = -0.004
    mr.inputs['From Max'].default_value = 0.004
    mix = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, mr.outputs['Result'], mix.inputs['Factor'])
    mix.inputs[6].default_value = F(ROHRFARBEN["grau"])
    mix.inputs[7].default_value = F(farbe)
    L(nt, dunst(nt, mix.outputs[2], start=60, ende=500, staerke=0.3, farbe="#b9d4ec"), p.inputs['Base Color'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def rohr_front(material, wert):
    material.node_tree.nodes["Front"].outputs[0].default_value = wert


def mat_wasser(name="Wasserstrahl"):
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.05)
    p.inputs['Base Color'].default_value = F("#4aa8ec")
    p.inputs['Alpha'].default_value = 0.92
    p.inputs['Emission Color'].default_value = F("#bfe6ff")
    p.inputs['Emission Strength'].default_value = 0.25
    try:
        m.surface_render_method = 'BLENDED'
    except Exception:
        pass
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_gemaelde():
    """Erfundenes Landschaftsbild: Himmelsverlauf, Sonne, zwei Hügelketten, Weg."""
    m, nt, out = neues_mat("Gemaelde")
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.6)
    tc = N(nt, 'ShaderNodeTexCoord')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, tc.outputs['Generated'], sep.inputs[0])
    X, Z = sep.outputs['X'], sep.outputs['Z']

    def huegel(f, amp, basis, phase):
        mx = N(nt, 'ShaderNodeMath', _operation='MULTIPLY_ADD')
        L(nt, X, mx.inputs[0])
        mx.inputs[1].default_value = f
        mx.inputs[2].default_value = phase
        sn = N(nt, 'ShaderNodeMath', _operation='SINE')
        L(nt, mx.outputs[0], sn.inputs[0])
        k = N(nt, 'ShaderNodeMath', _operation='MULTIPLY_ADD')
        L(nt, sn.outputs[0], k.inputs[0])
        k.inputs[1].default_value = amp
        k.inputs[2].default_value = basis
        lt = N(nt, 'ShaderNodeMath', _operation='LESS_THAN')
        L(nt, Z, lt.inputs[0])
        L(nt, k.outputs[0], lt.inputs[1])
        return lt.outputs[0]
    himmel = N(nt, 'ShaderNodeValToRGB')
    himmel.color_ramp.elements[0].color = F("#f8d9a0")
    himmel.color_ramp.elements[1].color = F("#3f7fd0")
    himmel.color_ramp.elements[0].position = 0.35
    L(nt, Z, himmel.inputs[0])
    col = himmel.outputs[0]
    # Sonne
    v = N(nt, 'ShaderNodeCombineXYZ')
    L(nt, X, v.inputs[0])
    L(nt, Z, v.inputs[1])
    d = N(nt, 'ShaderNodeVectorMath', _operation='DISTANCE')
    L(nt, v.outputs[0], d.inputs[0])
    d.inputs[1].default_value = (0.74, 0.74, 0)
    sl = N(nt, 'ShaderNodeMath', _operation='LESS_THAN')
    L(nt, d.outputs['Value'], sl.inputs[0])
    sl.inputs[1].default_value = 0.09
    ms = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, sl.outputs[0], ms.inputs['Factor'])
    L(nt, col, ms.inputs[6])
    ms.inputs[7].default_value = F("#ffe066")
    col = ms.outputs[2]
    for (f, amp, basis, ph, farbe) in ((7.0, 0.07, 0.5, 0.3, "#6fa84a"), (11.0, 0.05, 0.33, 1.7, "#3f7f34")):
        h = huegel(f, amp, basis, ph)
        mh = N(nt, 'ShaderNodeMix', _data_type='RGBA')
        L(nt, h, mh.inputs['Factor'])
        L(nt, col, mh.inputs[6])
        mh.inputs[7].default_value = F(farbe)
        col = mh.outputs[2]
    L(nt, col, p.inputs['Base Color'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def materialien():
    M["pflaster"] = mat_pflaster()
    M["fassade"] = [mat_stein("Fassade%d" % i, c) for i, c in enumerate(("#f3e5c9", "#eddcbb", "#f7ecd8", "#ead7b6"))]
    M["zink"] = pbr("Zink", F("#7f8e9c"), 0.45, 0.6)
    M["fenster"] = pbr("Fenster", F("#33485c"), 0.06, 0.5)
    M["rahmen"] = pbr("Rahmen", F("#f6f3ec"), 0.55)
    M["eisen"] = pbr("Eisen", F("#1d1d22"), 0.4, 0.6)
    M["stahl_weiss"] = pbr("StahlWeiss", F("#f3f3ef"), 0.32, 0.15)
    M["glas"] = pbr("GlasFassade", F("#7cbde8"), 0.03, 0.3, alpha=0.32)
    # Echt durchsichtig (BLENDED) statt Punktmuster (DITHERED): kein Körnen und kein Flimmern im Glas, dafür reichen 16 Samples
    # (gemessen 29.12.: Punktmuster flimmert selbst bei 40 Samples, das Muster wechselt von Bild zu Bild).
    # Fassadenscheiben sind einfache Flächen: eine Lage mit 1-(1-0,32)² = 0,54 Deckkraft statt Vorder- + Rückseite (halber Aufwand).
    M["glas_scheibe"] = pbr("GlasScheibe", F("#7cbde8"), 0.03, 0.3, alpha=0.54)
    for name_ in ("glas", "glas_scheibe"):
        for eig, wert in (("surface_render_method", 'BLENDED'), ("use_transparency_overlap", True)):
            try:
                setattr(M[name_], eig, wert)
            except Exception as ex:
                print("Glas", eig, ex)
    M["beton"] = pbr("Beton", F("#d2cfc8"), 0.85)
    M["decke"] = pbr("Decke", F("#dedcd6"), 0.8, emission=F("#f1efe8"), estaerke=0.65)
    M["boden_innen"] = pbr("BodenInnen", F("#c08a54"), 0.45)
    M["rohre"] = {k: mat_rohr("Rohr_" + k, v) for k, v in ROHRFARBEN.items() if k != "grau"}
    M["rohr_innen"] = pbr("RotInnen", F("#d8261c"), 0.4)
    M["marmor"] = mat_marmor("Marmor")
    M["marmor_glatt"] = mat_marmor("MarmorGlatt", platten=False, tief=0.35)      # Säulen, Stufen, Gauben
    M["marmor_innen"] = mat_marmor("MarmorInnen", "#efe3cc", "#cdb994", platten=False, wolke="#e6d8bc", tief=0.4)
    M["fern_wand"] = [mat_fern("FernWand%d" % i, c) for i, c in enumerate(("#ecdcb8", "#e2cfa6", "#f0e2c4"))]
    M["fern_dach"] = mat_fern("FernDach", "#8896a4")
    M["fern_boden"] = mat_fern("FernBoden", "#b9ab8e")
    M["fern_gruen"] = mat_fern("FernGruen", "#79b050")
    M["turm"] = mat_fern("TurmEisen", "#7d5f45")
    M["dachkies"] = pbr("DachKies", F("#aeb8bf"), 0.9)
    M["technik"] = pbr("Technik", F("#dfe5e8"), 0.5, 0.2)
    M["saalwand"] = pbr("SaalwandRot", F("#b23c36"), 0.85)
    M["gold"] = pbr("Gold", F("#f0b830"), 0.22, 1.0)
    M["rasen"] = pbr("Rasen", F("#7cbd3f"), 0.9)
    M["laub"] = [pbr("Laub%d" % i, F(c), 0.8) for i, c in enumerate(("#5aa832", "#4a9a2a", "#6db83e"))]
    M["rinde"] = pbr("Rinde", F("#8a7d6c"), 0.9)
    M["kran"] = pbr("KranGelb", F("#f5c400"), 0.45, 0.2)
    M["holz"] = pbr("Holz", F("#a8743e"), 0.7)
    M["wal"] = pbr("Wal", F("#2a78d6"), 0.28)
    M["wal_haut"] = mat_wal()
    M["wal_bauch"] = pbr("WalBauch", F("#d6ecf8"), 0.3)
    M["schwarz"] = pbr("Schwarz", F("#1a1a1e"), 0.4, 0.3)
    M["weiss"] = pbr("Weiss", F("#f7f5f0"), 0.5)
    M["gelb_schrift"] = pbr("GelbSchrift", F("#ffd23a"), 0.5)
    M["rot"] = pbr("Rot", F("#d8261c"), 0.4)
    M["blau"] = pbr("Blau", F("#1f4f9a"), 0.4)
    M["gruen"] = pbr("GruenMarkise", F("#2e7d4a"), 0.6)
    M["markise_rot"] = pbr("MarkiseRot", F("#b8282e"), 0.6)
    M["terracotta"] = pbr("Terracotta", F("#c0623a"), 0.8)
    M["wasser"] = mat_wasser()
    M["strahl"] = pbr("StrahlHell", F("#6cc8f2"), 0.2, emission=F("#d8f3ff"), estaerke=0.55, alpha=0.86)
    M["gemaelde"] = mat_gemaelde()
    M["lampe"] = emission("LampeWarm", F("#ffe2a8"), 6.0)
    M["samt"] = pbr("SamtRot", F("#9a1a26"), 0.9)
    M["teppich"] = pbr("Teppich", F("#a3202c"), 0.9)
    M["torte"] = pbr("Torte", F("#fbf3ea"), 0.45)
    M["torte_rosa"] = pbr("TorteRosa", F("#f4a6c0"), 0.45)
    M["papier"] = pbr("Papier", F("#f2ecdc"), 0.85)
    M["tinte"] = pbr("Tinte", F("#1b1a1e"), 0.8)
    M["taube"] = pbr("Taube", F("#8f93a0"), 0.7)
    M["taube_hals"] = pbr("TaubeHals", F("#4f8a7c"), 0.4, 0.3)
    M["orange"] = pbr("Orange", F("#f08a1a"), 0.6)
    M["konfetti"] = [emission("Konf%d" % i, F(c), 1.0) for i, c in enumerate(("#ff4d6d", "#ffd23a", "#3ad1ff", "#6dff7a", "#b06dff", "#ffffff"))]
    return M


# ======================= Platz und Stadthäuser =======================
def boden():
    b = bm_box(260, 260, 0.2, (0, 5, -0.1))
    obj_aus_bm("Platz", b, M["pflaster"])
    # Bordstein-Streifen vor den Häusern
    for x in (-66.0, 66.0):
        obj_aus_bm("Gehweg", bm_box(8, 170, 0.16, (x, 5, 0.05)), M["beton"])


def stadt_fern(seed=4):
    """Dächer von Paris bis zum Horizont (nur aus der Höhe sichtbar) und der Eiffelturm im Dunst.
    Alles in wenigen Netzen, damit es fast nichts kostet."""
    rr = random.Random(seed)
    g = leer("StadtFern")
    obj_aus_bm("FernBoden", bm_box(2600, 2600, 0.2, (0, 0, -0.45)), M["fern_boden"], parent=g)
    wand = [([], []) for _ in M["fern_wand"]]
    dach = ([], [])
    laub = ([], [])

    def quader(ziel, x, y, bx, by, z0, z1, dreh, schraeg=0.0):
        v, f = ziel
        q = len(v)
        ca, sa = math.cos(dreh), math.sin(dreh)
        for (z, k) in ((z0, 0.0), (z1, schraeg)):
            for (sx, sy) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                px, py = sx * (bx / 2 - k), sy * (by / 2 - k)
                v.append((x + px * ca - py * sa, y + px * sa + py * ca, z))
        f.append((q + 4, q + 5, q + 6, q + 7))
        for i in range(4):
            f.append((q + i, q + (i + 1) % 4, q + 4 + (i + 1) % 4, q + 4 + i))

    schritt = 27.0
    n = int(620 / schritt)
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = i * schritt + rr.uniform(-2, 2), j * schritt + rr.uniform(-2, 2)
            r = math.hypot(x, y)
            if r > 620 or (abs(x) < 104 and -110 < y < 100):
                continue
            if rr.random() < 0.07:           # kleiner Park
                for _ in range(5):
                    a, d = rr.uniform(0, 6.28), rr.uniform(0, 9)
                    quader(laub, x + math.cos(a) * d, y + math.sin(a) * d, 6, 6, 0, rr.uniform(7, 10), a, 1.6)
                continue
            dr = 0.35 * math.sin(x * 0.006) + 0.3 * math.cos(y * 0.008)
            h = rr.uniform(15, 21)
            for (ox, oy) in ((-5.6, 0), (5.6, 0)):     # Häuserblock aus zwei Zeilen
                hh = h + rr.uniform(-1.5, 1.5)
                cx, cy = x + ox * math.cos(dr), y + ox * math.sin(dr)
                quader(wand[rr.randrange(len(wand))], cx, cy, 10.4, rr.uniform(20, 23), 0, hh, dr)
                quader(dach, cx, cy, 10.6, 22.0, hh, hh + 3.2, dr, 2.4)
    for k, (v, f) in enumerate(wand):
        obj_aus_daten("FernWand%d" % k, v, f, M["fern_wand"][k], parent=g)
    obj_aus_daten("FernDach", dach[0], dach[1], M["fern_dach"], parent=g)
    obj_aus_daten("FernLaub", laub[0], laub[1], M["fern_gruen"], parent=g)
    eiffelturm(g, (-14.0, 345.0), 140.0)
    return g


def eiffelturm(parent, ort, H):
    """Eiffelturm als Gittersilhouette: vier geschwungene Beine, drei Plattformen, Spitze."""
    profil = [(0.0, 0.190), (0.06, 0.158), (0.12, 0.128), (0.175, 0.106), (0.25, 0.080), (0.35, 0.056), (0.46, 0.039),
              (0.58, 0.027), (0.70, 0.019), (0.82, 0.0125), (0.90, 0.010)]

    def breite(z):
        for (a, wa), (b, wb) in zip(profil[:-1], profil[1:]):
            if a <= z <= b:
                return wa + (wb - wa) * (z - a) / (b - a)
        return profil[-1][1]
    bm = bmesh.new()

    def stab(a, b, r):
        _teil(bm, bm_rohr([Vector(a) * H, Vector(b) * H], r * H, 4))
    ebenen = [0.0, 0.035, 0.07, 0.105, 0.14, 0.175, 0.21, 0.245, 0.28, 0.315, 0.35, 0.39, 0.43, 0.47, 0.51, 0.55, 0.59, 0.63, 0.67, 0.71, 0.75, 0.79, 0.83, 0.87, 0.90]
    for sx in (-1, 1):
        for sy in (-1, 1):
            for za, zb in zip(ebenen[:-1], ebenen[1:]):
                wa, wb = breite(za), breite(zb)
                da, db = wa * (0.36 if za < 0.35 else 1.0), wb * (0.36 if zb < 0.36 else 1.0)    # Beinbreite; oben ein Schaft
                ea = [(wa, wa), (wa - da, wa), (wa, wa - da), (wa - da, wa - da)]
                eb = [(wb, wb), (wb - db, wb), (wb, wb - db), (wb - db, wb - db)]
                if za >= 0.35:
                    ea, eb = ea[:3], eb[:3]
                rs = 0.0042 if za < 0.35 else 0.0028
                for (pa, pb) in zip(ea, eb):
                    stab((sx * pa[0], sy * pa[1], za), (sx * pb[0], sy * pb[1], zb), rs)
                for (k1, k2) in ((0, 1), (0, 2)):   # Kreuzstreben auf den Außenseiten
                    stab((sx * ea[k1][0], sy * ea[k1][1], za), (sx * eb[k2][0], sy * eb[k2][1], zb), rs * 0.55)
                    stab((sx * ea[k2][0], sy * ea[k2][1], za), (sx * eb[k1][0], sy * eb[k1][1], zb), rs * 0.55)
                    stab((sx * eb[k1][0], sy * eb[k1][1], zb), (sx * eb[k2][0], sy * eb[k2][1], zb), rs * 0.6)
    for (z, ueber, d) in ((0.175, 1.10, 0.016), (0.35, 1.16, 0.013), (0.885, 1.7, 0.010)):   # Plattformen
        w = breite(z) * ueber * H
        _teil(bm, bm_box(2 * w, 2 * w, d * H, (0, 0, z * H)))
    n = 14   # Bögen zwischen den Beinen
    for (ax, sy) in (('x', -1), ('x', 1), ('y', -1), ('y', 1)):
        pts = []
        for k in range(n + 1):
            a = math.pi * k / n
            q = math.cos(a) * 0.122
            z = 0.035 + math.sin(a) * 0.105
            w = breite(z) * 0.98 * sy
            pts.append(Vector((q, w, z) if ax == 'x' else (w, q, z)) * H)
        _teil(bm, bm_rohr(pts, 0.0045 * H, 6))
    _teil(bm, _verschiebe(bm_zyl(0.010 * H, 0.007 * H, 0.04 * H, 8), (0, 0, 0.91 * H)))
    _teil(bm, _verschiebe(bm_zyl(0.0028 * H, 0.0012 * H, 0.08 * H, 6), (0, 0, 0.965 * H)))
    return obj_aus_bm("Eiffelturm", bm, M["turm"], parent=parent, loc=(ort[0], ort[1], 0.0))


def haus(name, laenge, etagen=6, farbe=0, eh=3.3, tiefe=14.0, laden=True):
    """Pariser Stadthaus, Fassade zeigt nach -y, Ursprung = Mitte unten an der Fassade."""
    g = leer(name)
    H = etagen * eh
    mf = M["fassade"][farbe % len(M["fassade"])]
    k = obj_aus_bm(name + "K", bm_box(laenge, tiefe, H, (0, tiefe / 2, H / 2)), mf, parent=g)
    # Gesimse
    for z in (eh + 0.05, 2 * eh, 5 * eh, H):
        if z <= H + 0.01:
            o = obj_aus_bm(name + "Gesims", bm_box(laenge + 0.3, 0.5, 0.28, (0, -0.2, z)), mf, parent=g)
    # Fenstermodul: Rahmen + Glas, als Array
    bay = 3.0
    nx = max(1, int(laenge / bay))
    x0 = -(nx - 1) * bay / 2
    bm = bmesh.new()
    _teil(bm, bm_box(1.25, 0.06, 2.1, (0, -0.03, 0)), 1)                 # Glas
    for (sx, sz, px, pz) in ((1.45, 0.12, 0, 1.11), (1.45, 0.12, 0, -1.11), (0.12, 2.3, -0.67, 0), (0.12, 2.3, 0.67, 0), (0.06, 2.1, 0, 0)):
        _teil(bm, bm_box(sx, 0.1, sz, (px, -0.07, pz)), 0)
    _teil(bm, bm_box(1.6, 0.25, 0.14, (0, -0.12, 1.32)), 2)               # Sturz in Fassadenfarbe
    # kleines Eisengeländer vor dem Fenster
    _teil(bm, bm_box(1.4, 0.05, 0.05, (0, -0.25, -0.35)), 3)
    for i in range(8):
        _teil(bm, bm_box(0.03, 0.03, 0.75, (-0.63 + i * 0.18, -0.25, -0.72)), 3)
    fo = obj_aus_bm(name + "Fenster", bm, [M["rahmen"], M["fenster"], mf, M["eisen"]], parent=g, loc=(x0, 0, eh + eh * 0.52))
    ar = fo.modifiers.new("x", 'ARRAY')
    ar.use_relative_offset, ar.use_constant_offset = False, True
    ar.constant_offset_displace = (bay, 0, 0)
    ar.count = nx
    az = fo.modifiers.new("z", 'ARRAY')
    az.use_relative_offset, az.use_constant_offset = False, True
    az.constant_offset_displace = (0, 0, eh)
    az.count = etagen - 1
    # durchgehende Balkone im 2. und 5. Stock
    for et in (2, 5):
        if et < etagen:
            z = et * eh + 0.05
            obj_aus_bm(name + "Balkon", bm_box(laenge - 0.6, 0.9, 0.16, (0, -0.45, z)), mf, parent=g)
            obj_aus_bm(name + "BalkonG", bm_box(laenge - 0.6, 0.04, 0.05, (0, -0.88, z + 0.95)), M["eisen"], parent=g)
            st = obj_aus_bm(name + "BalkonS", bm_box(0.03, 0.03, 0.9, (-(laenge - 0.7) / 2, -0.88, z + 0.5)), M["eisen"], parent=g)
            a = st.modifiers.new("x", 'ARRAY')
            a.use_relative_offset, a.use_constant_offset = False, True
            a.constant_offset_displace = (0.16, 0, 0)
            a.count = int((laenge - 0.7) / 0.16)
    # Erdgeschoss: Läden mit Markisen
    if laden:
        for i in range(nx):
            if i % 2 == 0:
                x = x0 + i * bay
                obj_aus_bm(name + "Laden", bm_box(2.4, 0.08, 2.4, (x, -0.04, 1.35)), M["fenster"], parent=g)
                obj_aus_bm(name + "LadenR", bm_box(2.6, 0.12, 0.14, (x, -0.06, 2.6)), M["eisen"], parent=g)
                mk = R.choice((M["gruen"], M["markise_rot"], M["blau"]))
                b = bm_box(2.6, 1.3, 0.1, (x, -0.65, 2.75))
                for v in b.verts:
                    if v.co.y < -0.6:
                        v.co.z -= 0.45
                obj_aus_bm(name + "Markise", b, mk, parent=g)
    # Mansarddach mit Gauben und Schornsteinen
    b = bmesh.new()
    pts = [(-laenge / 2, 0.0, H), (laenge / 2, 0.0, H), (laenge / 2 - 0.4, 2.2, H + 3.4), (-laenge / 2 + 0.4, 2.2, H + 3.4)]
    v = [b.verts.new(p) for p in pts]
    v2 = [b.verts.new((p[0], tiefe, p[2])) for p in pts[:2]] + [b.verts.new((pts[2][0], tiefe - 2.2, pts[2][2])), b.verts.new((pts[3][0], tiefe - 2.2, pts[3][2]))]
    b.faces.new((v[0], v[1], v[2], v[3]))
    b.faces.new((v[3], v[2], v2[2], v2[3]))
    b.faces.new((v2[1], v2[0], v2[3], v2[2]))
    b.faces.new((v[1], v2[1], v2[2], v[2]))
    b.faces.new((v2[0], v[0], v[3], v2[3]))
    bmesh.ops.recalc_face_normals(b, faces=b.faces)
    obj_aus_bm(name + "Dach", b, M["zink"], parent=g)
    bm = bmesh.new()
    _teil(bm, bm_box(1.1, 1.0, 1.3, (0, 0.6, 0.65)), 0)
    _teil(bm, bm_box(0.7, 0.1, 0.8, (0, 0.06, 0.55)), 1)
    tb = bm_zyl(0.62, 0.62, 1.1, 16, 'X')
    for vv in tb.verts:
        vv.co.z = max(vv.co.z, 0) * 0.6
    _teil(bm, _verschiebe(tb, (0, 0.55, 1.3)), 2)
    ga = obj_aus_bm(name + "Gaube", bm, [M["rahmen"], M["fenster"], M["zink"]], parent=g, loc=(x0, 0.9, H + 1.0))
    a = ga.modifiers.new("x", 'ARRAY')
    a.use_relative_offset, a.use_constant_offset = False, True
    a.constant_offset_displace = (bay, 0, 0)
    a.count = nx
    for i in range(max(1, int(laenge / 7))):
        x = -laenge / 2 + 2.5 + i * 7 + R.uniform(-1, 1)
        obj_aus_bm(name + "Schornstein", bm_box(1.4, 0.8, 2.2, (x, 2.6, H + 3.4 + 0.6)), mf, parent=g)
        for k2 in range(3):
            obj_aus_bm(name + "Topf", bm_zyl(0.13, 0.11, 0.5, 10), M["terracotta"], parent=g, loc=(x - 0.4 + k2 * 0.4, 2.6, H + 3.4 + 1.95))
    return g


def hausreihe(name, x0, x1, loc, dreh, seed=0):
    """Reihe von Stadthäusern entlang der lokalen x-Achse (Fassaden nach lokal -y), danach gedreht und verschoben."""
    rr = random.Random(seed)
    g = leer(name, loc=loc, rot=(0, 0, dreh))
    x = x0
    i = 0
    while x < x1 - 8:
        l = rr.choice((15.0, 18.0, 21.0))
        l = min(l, x1 - x)
        h = haus(name + "H%d" % i, l, etagen=rr.choice((5, 6, 6)), farbe=rr.randint(0, 3), laden=True)
        h.parent = g
        h.location = (x + l / 2, 0, 0)
        x += l + 0.02
        i += 1
    return g


def baum(name, x, y, h=9.0, seed=0):
    rr = random.Random(seed)
    g = leer(name, loc=(x, y, 0))
    st = bm_zyl(0.32, 0.22, h * 0.55, 12)
    _verschiebe(st, (0, 0, h * 0.275))
    obj_aus_bm(name + "Stamm", st, M["rinde"], glatt=False, parent=g)
    for k in range(3):
        a = rr.uniform(0, 2 * math.pi)
        pts = [Vector((0, 0, h * 0.45)), Vector((math.cos(a) * 1.4, math.sin(a) * 1.4, h * 0.62)), Vector((math.cos(a) * 2.2, math.sin(a) * 2.2, h * 0.72))]
        obj_aus_bm(name + "Ast", bm_rohr(pts, 0.12, 8), M["rinde"], parent=g)
    for k in range(9):
        r = rr.uniform(1.5, 2.4)
        b = bm_ico(r, 2)
        for v in b.verts:
            v.co *= 1 + 0.18 * noise.noise(v.co * 0.9 + Vector((seed, k, 0)))
        a = rr.uniform(0, 2 * math.pi)
        d = rr.uniform(0.3, 2.2)
        obj_aus_bm(name + "Krone", b, M["laub"][k % 3], glatt=True, parent=g,
                   loc=(math.cos(a) * d, math.sin(a) * d, h * 0.72 + rr.uniform(-0.6, 1.6)))
    # Baumscheibe mit Gitter
    obj_aus_bm(name + "Gitter", bm_zyl(1.3, 1.3, 0.05, 24), M["eisen"], parent=g, loc=(0, 0, 0.03))
    return g


def laterne(name, x, y):
    g = leer(name, loc=(x, y, 0))
    b = bm_lathe([(0.0, 0.0), (0.25, 0.0), (0.22, 0.35), (0.09, 0.5), (0.07, 3.6), (0.1, 3.7), (0.0, 3.72)], 16)
    obj_aus_bm(name + "Mast", b, M["eisen"], glatt=True, parent=g)
    b = bm_lathe([(0.0, 3.7), (0.22, 3.8), (0.3, 4.3), (0.18, 4.45), (0.0, 4.55)], 8)
    obj_aus_bm(name + "Kopf", b, M["eisen"], parent=g)
    obj_aus_bm(name + "Licht", bm_zyl(0.2, 0.26, 0.4, 8), M["lampe"], parent=g, loc=(0, 0, 4.05))
    return g


def bank(name, x, y, dreh):
    g = leer(name, loc=(x, y, 0), rot=(0, 0, dreh))
    for k in range(3):
        obj_aus_bm(name + "Latte", bm_box(1.9, 0.12, 0.05, (0, -0.15 + k * 0.15, 0.46)), M["holz"], parent=g)
        obj_aus_bm(name + "Lehne", bm_box(1.9, 0.05, 0.11, (0, 0.17, 0.6 + k * 0.15)), M["holz"], parent=g)
    for s in (-0.8, 0.8):
        obj_aus_bm(name + "Fuss", bm_box(0.06, 0.45, 0.45, (s, 0, 0.22)), M["eisen"], parent=g)
    return g


class Taube:
    def __init__(self, name):
        self.g = leer(name)
        self.koerper = leer(name + "K", self.g)
        obj_aus_bm(name + "Leib", bm_kugel(1.0, 16, 10, 0.17, 0.1, 0.1), M["taube"], glatt=True, parent=self.koerper, loc=(0, 0, 0.16))
        obj_aus_bm(name + "Hals", bm_kugel(0.075, 12, 8), M["taube_hals"], glatt=True, parent=self.koerper, loc=(0.12, 0, 0.25))
        obj_aus_bm(name + "Kopf", bm_kugel(0.06, 12, 8), M["taube"], glatt=True, parent=self.koerper, loc=(0.17, 0, 0.32))
        obj_aus_bm(name + "Schnabel", bm_zyl(0.015, 0.0, 0.05, 8, 'X'), M["orange"], parent=self.koerper, loc=(0.24, 0, 0.31))
        obj_aus_bm(name + "Auge", bm_kugel(0.012, 8, 6), M["schwarz"], parent=self.koerper, loc=(0.2, -0.04, 0.34))
        obj_aus_bm(name + "Schwanz", bm_box(0.16, 0.08, 0.02, (-0.22, 0, 0.17)), M["taube"], parent=self.koerper)
        self.fluegel = []
        for s in (-1, 1):
            fl = leer(name + "Fluegel", self.koerper, loc=(0.0, s * 0.06, 0.2))
            b = bm_box(0.2, 0.3, 0.02, (0, s * 0.15, 0))
            obj_aus_bm(name + "FlF", b, M["taube"], parent=fl)
            self.fluegel.append((fl, s))
        for s in (-1, 1):
            obj_aus_bm(name + "Bein", bm_zyl(0.008, 0.008, 0.1, 6), M["orange"], parent=self.koerper, loc=(0.02, s * 0.04, 0.05))
        # angelegte Flügel (sitzende Taube): flache Tropfenform an der Seite, zwei dunkle Binden
        self.ruhe = []
        for s in (-1, 1):
            r_ = leer(name + "Ruhe", self.koerper, loc=(-0.045, s * 0.088, 0.175))
            r_.rotation_euler = (s * 0.18, 0.16, 0)
            obj_aus_bm(name + "RuheF", bm_kugel(1.0, 16, 10, 0.165, 0.022, 0.072), M["taube"], glatt=True, parent=r_)
            for k in range(2):
                obj_aus_bm(name + "Binde", bm_kugel(1.0, 10, 8, 0.012, 0.0235, 0.055), M["taube_hals"], glatt=True, parent=r_, loc=(-0.055 - 0.045 * k, s * 0.001, -0.004))
            self.ruhe.append(r_)

    def setze(self, pos, dreh, flug=0.0, t=0.0, pick=0.0):
        self.g.location = pos
        self.g.rotation_euler = (0, 0, dreh)
        a = flug * (0.9 * math.sin(t * 2 * math.pi * 7))
        for fl, s in self.fluegel:
            fl.rotation_euler = (s * a, 0, 0)
            fl.scale = (1, 1, 1) if flug > 0 else (0.001, 0.001, 0.001)
        for r_ in self.ruhe:
            r_.scale = (0.001, 0.001, 0.001) if flug > 0 else (1, 1, 1)
        self.koerper.rotation_euler = (0, 0.5 * pick, 0)


# ======================= Rohrmuseum =======================
class Rohrmuseum:
    def __init__(self):
        g = self.g = leer("Rohrmuseum")
        x0, x1 = MUS_X
        y0, y1 = MUS_Y
        L_ = x1 - x0
        H = MUS_ETAGE * MUS_ETAGEN
        self.H = H
        # Geschossdecken (Beton) + Böden innen; über MUS_HALLE keine Decke (doppelt hoher Saal)
        for e in range(MUS_ETAGEN + 1):
            if e == MUS_HALLE + 1:
                continue
            z = e * MUS_ETAGE
            obj_aus_bm("MusDecke%d" % e, bm_box(L_, y1 - y0, 0.5, ((x0 + x1) / 2, (y0 + y1) / 2, z + 0.0)), M["decke"], parent=g)
            if e < MUS_ETAGEN:
                obj_aus_bm("MusBoden%d" % e, bm_box(L_ - 0.4, y1 - y0 - 0.4, 0.04, ((x0 + x1) / 2, (y0 + y1) / 2, z + 0.27)), M["boden_innen"], parent=g)
        # Fachwerkträger unter jeder Decke, quer über die ganze Tiefe (keine Stützen innen – darum geht es)
        bm = bmesh.new()
        for e in range(1, MUS_ETAGEN + 1):
            if e == MUS_HALLE + 1:
                continue
            zo, zu = e * MUS_ETAGE - 0.3, e * MUS_ETAGE - 1.05
            for xs in MUS_SAEULEN_X[1:-1]:
                ya, yb = y0 + 0.3, y1 - 0.3
                _teil(bm, bm_rohr([Vector((xs, ya, zo)), Vector((xs, yb, zo))], 0.09, 8))
                _teil(bm, bm_rohr([Vector((xs, ya, zu)), Vector((xs, yb, zu))], 0.09, 8))
                n = 10
                for k in range(n):
                    ya_k = ya + (yb - ya) * k / n
                    yb_k = ya + (yb - ya) * (k + 1) / n
                    a, b = (Vector((xs, ya_k, zu)), Vector((xs, yb_k, zo))) if k % 2 == 0 else (Vector((xs, ya_k, zo)), Vector((xs, yb_k, zu)))
                    _teil(bm, bm_rohr([a, b], 0.05, 6))
        self.traeger = obj_aus_bm("MusTraeger", bm, M["stahl_weiss"], parent=g)
        # Blaue Luftrohre unter der Saaldecke, längs durch den ganzen Saal
        zl = (MUS_HALLE + 2) * MUS_ETAGE - 1.6
        for yl in (37.6, 40.6):
            obj_aus_bm("SaalLuftrohr", bm_rohr([Vector((x0 + 0.3, yl, zl)), Vector((x1 - 0.3, yl, zl))], 0.42, 20), M["rohre"]["blau"], glatt=True, parent=g)
            for xs in MUS_SAEULEN_X[1:-1]:
                obj_aus_bm("SaalRohrSchelle", bm_torus(0.47, 0.05, 20, 6, 'X'), M["stahl_weiss"], parent=g, loc=(xs + 1.5, yl, zl))
        # Deckengitter über dem Saal: weiße Längsträger, dazu Wasser (grün), Strom (gelb) und Strahler – auch innen ist alles sichtbar
        zd = (MUS_HALLE + 2) * MUS_ETAGE - 0.25
        bmd = bmesh.new()
        for k in range(10):
            _teil(bmd, bm_box(L_ - 0.8, 0.14, 0.34, ((x0 + x1) / 2, y0 + 1.0 + k * 2.0, zd - 0.17)))
        for k in range(18):
            _teil(bmd, bm_box(0.12, y1 - y0 - 0.8, 0.2, (x0 + 1.5 + k * 3.0, (y0 + y1) / 2, zd - 0.1)))
        obj_aus_bm("SaalDeckengitter", bmd, M["stahl_weiss"], parent=g)
        for (yl, r_, f_, dz_) in ((35.4, 0.17, "gruen", 0.62), (34.7, 0.12, "gelb", 0.62), (28.6, 0.17, "gruen", 0.62), (27.9, 0.12, "gelb", 0.62)):
            obj_aus_bm("SaalLeitung", bm_rohr([Vector((x0 + 0.3, yl, zd - dz_)), Vector((x1 - 0.3, yl, zd - dz_))], r_, 14), M["rohre"][f_], glatt=True, parent=g)
        for (yl) in (31.6, 25.6):
            obj_aus_bm("SaalSchiene", bm_box(L_ - 2.0, 0.07, 0.07, ((x0 + x1) / 2, yl, zd - 0.75)), M["schwarz"], parent=g)
            for k in range(13):
                xk = x0 + 3.0 + k * 4.0
                obj_aus_bm("SaalStrahler", bm_zyl(0.13, 0.10, 0.34, 12), M["schwarz"], parent=g, loc=(xk, yl, zd - 0.98))
                obj_aus_bm("SaalStrahlerL", bm_zyl(0.105, 0.105, 0.03, 12), M["lampe"], parent=g, loc=(xk, yl, zd - 1.17))
        # Kunst im doppelt hohen Saal (bunt, damit man sieht: hier ist ein Museum)
        z0 = MUS_HALLE * MUS_ETAGE + 0.29
        kr, kg, kb = pbr("KunstRot", F("#e0302a"), 0.5), pbr("KunstGelb", F("#f6c81e"), 0.5), pbr("KunstBlau", F("#2a5fc8"), 0.5)
        # Stellwand 1 mit Bild aus Farbfeldern und schwarzen Linien
        obj_aus_bm("KunstWand", bm_box(5.4, 0.3, 4.2, (2.0, 38.0, z0 + 2.1)), M["weiss"], parent=g)
        yb = 38.0 - 0.16
        for (x0_, z0_, x1_, z1_, m_) in ((-0.8, 1.6, 1.2, 3.4, kr), (1.4, 2.6, 3.6, 3.4, kb), (1.4, 0.8, 2.4, 2.4, kg), (2.6, 0.8, 3.6, 2.4, M["weiss"])):
            obj_aus_bm("KunstFeld", bm_box(x1_ - x0_, 0.02, z1_ - z0_, ((x0_ + x1_) / 2 + 0.2, yb, z0 + (z0_ + z1_) / 2)), m_, parent=g)
        for (x0_, z0_, x1_, z1_) in ((-0.8, 1.55, 3.6, 1.65), (1.3, 0.8, 1.4, 3.4), (2.45, 0.8, 2.55, 2.6), (1.3, 2.5, 3.6, 2.6), (-0.8, 0.8, 3.6, 0.9), (-0.8, 3.35, 3.6, 3.45)):
            obj_aus_bm("KunstLinie", bm_box(x1_ - x0_, 0.025, z1_ - z0_, ((x0_ + x1_) / 2 + 0.2, yb - 0.01, z0 + (z0_ + z1_) / 2)), M["schwarz"], parent=g)
        # Stellwand 2: großes Bild Sonnenuntergang (Farbstreifen)
        obj_aus_bm("KunstWand", bm_box(6.0, 0.3, 4.6, (-14.0, 38.6, z0 + 2.3)), M["weiss"], parent=g)
        for k, c in enumerate(("#ffcf4a", "#ff9a3c", "#f2585a", "#b04a9e", "#4a3d9a")):
            obj_aus_bm("KunstStreifen", bm_box(5.0, 0.02, 0.7, (-14.0, 38.6 - 0.16, z0 + 4.0 - k * 0.72)), pbr("Streifen%d" % k, F(c), 0.5), parent=g)
        # Skulptur: drei gekippte bunte Würfel
        for k, (m_, h_, d_) in enumerate(((kr, 0.0, 0.3), (kg, 1.7, -0.4), (kb, 3.2, 0.5))):
            w = obj_aus_bm("KunstWuerfel", bm_box(1.8, 1.8, 1.8, (0, 0, 0.9)), m_, parent=g, loc=(6.5, 33.5, z0 + h_))
            w.rotation_euler = (0, 0, d_)
        # Glasfassaden vorn/hinten/seitlich mit weißen Sprossen
        for (yy, nm) in ((y0, "Vorn"), (y1, "Hinten")):
            obj_aus_bm("MusGlas" + nm, _scheibe((x0, yy, 0), (x1, yy, 0), H), M["glas_scheibe"], parent=g)
            sp = obj_aus_bm("MusSprosse" + nm, bm_box(0.1, 0.16, H, (x0 + 0.75, yy - 0.06 if yy == y0 else yy + 0.06, H / 2)), M["stahl_weiss"], parent=g)
            a = sp.modifiers.new("x", 'ARRAY')
            a.use_relative_offset, a.use_constant_offset = False, True
            a.constant_offset_displace = (1.5, 0, 0)
            a.count = int(L_ / 1.5)
        for xx in (x0, x1):
            obj_aus_bm("MusGlasSeite", _scheibe((xx, y0, 0), (xx, y1, 0), H), M["glas_scheibe"], parent=g)
        # Stahlskelett: Säulen vorn und hinten, Träger je Geschoss, Kreuzstreben, Konsolen (Gerberetten)
        bm = bmesh.new()
        for ys in (MUS_SAEULEN_Y, y1 + (y0 - MUS_SAEULEN_Y)):
            for xs in MUS_SAEULEN_X:
                _teil(bm, _verschiebe(bm_zyl(0.45, 0.45, H + 1.6, 20), (xs, ys, (H + 1.6) / 2)))
            for e in range(1, MUS_ETAGEN + 1):
                z = e * MUS_ETAGE
                _teil(bm, _verschiebe(bm_zyl(0.2, 0.2, L_, 12, 'X'), ((x0 + x1) / 2, ys, z)))
                for xs in MUS_SAEULEN_X:
                    yg = y0 if ys < y0 else y1
                    k = bm_box(0.35, abs(yg - ys) + 0.2, 0.55, (xs, (ys + yg) / 2, z - 0.1))
                    _teil(bm, k)
            for i in range(len(MUS_SAEULEN_X) - 1):
                xa, xb = MUS_SAEULEN_X[i], MUS_SAEULEN_X[i + 1]
                for e in range(MUS_ETAGEN):
                    za, zb = e * MUS_ETAGE + 0.3, (e + 1) * MUS_ETAGE - 0.3
                    _teil(bm, bm_rohr([Vector((xa + 0.4, ys, za)), Vector((xb - 0.4, ys, zb))], 0.05, 6))
                    _teil(bm, bm_rohr([Vector((xb - 0.4, ys, za)), Vector((xa + 0.4, ys, zb))], 0.05, 6))
        self.skelett = obj_aus_bm("MusSkelett", bm, M["stahl_weiss"], glatt=True, parent=g)
        # Rote Rolltreppenröhre im Zickzack vor der Fassade (Glasröhre + rote Unterschale + rote Ringe)
        self.roehre_teile = []
        ytu = MUS_SAEULEN_Y - 2.4
        xs, zs = -25.0, 0.8
        punkte = [Vector((xs, ytu, zs))]
        for e in range(4):
            xs += 6.5
            zs += MUS_ETAGE
            punkte.append(Vector((xs, ytu, zs)))
            xs += 1.5
            punkte.append(Vector((xs, ytu, zs)))
        self.roehre_pfad = punkte
        bm_g, bm_r = bmesh.new(), bmesh.new()
        for a, b in zip(punkte[:-1], punkte[1:]):
            d = (b - a)
            n = max(2, int(d.length / 0.6))
            seg = [a + d * (i / n) for i in range(n + 1)]
            _teil(bm_g, bm_rohr(seg, 1.45, 24))
            # rote Unterschale: Halbrohr unten
            sch = bm_rohr(seg, 1.55, 24)
            for v in sch.verts:
                pass
            _teil(bm_r, sch)
            for i in range(0, n + 1, 3):
                ring = bm_torus(1.55, 0.09, 24, 6, 'X')
                rot = math.atan2(d.z, d.x)
                _dreh(ring, -rot, 'Y')
                _teil(bm_r, _verschiebe(ring, tuple(seg[i])))
        glasr = obj_aus_bm("MusRoehreGlas", bm_g, M["glas"], glatt=True, parent=g)
        rotr = obj_aus_bm("MusRoehreRot", bm_r, M["rot"], glatt=True, parent=g)
        _ohne_deckel(glasr)
        # rote Schale nur unten sichtbar: obere Hälfte über Boolesch weglassen -> stattdessen Maske per Kappen
        self._halbschale(rotr)
        # Rolltreppenstufen (dunkel) in der Röhre
        bm = bmesh.new()
        for a, b in zip(punkte[:-1], punkte[1:]):
            d = b - a
            n = max(2, int(d.length / 0.6))
            for i in range(n):
                p = a + d * ((i + 0.5) / n)
                _teil(bm, bm_box(0.4, 1.6, 0.05, (p.x, p.y, p.z - 0.85)))
        obj_aus_bm("MusStufen", bm, M["schwarz"], parent=g)
        # Bunte Rohre rechts vor dem Stahlskelett (x 10..26, vor der Säulenlinie y=19,6), oben im Bogen über das Skelett aufs Dach
        self.rohre = {"blau": [], "gruen": [], "gelb": []}
        anlagen = [("blau", 11.2, 0.95), ("blau", 13.6, 0.95), ("gelb", 15.9, 0.25), ("gruen", 16.9, 0.35),
                   ("blau", 20.4, 1.0), ("gruen", 22.3, 0.35), ("gelb", 23.4, 0.25), ("gruen", 25.4, 0.3)]
        self.held = {}
        self.rohr_pos = {}
        for farbe, x, r in anlagen:
            yp = MUS_SAEULEN_Y - 0.45 - 0.3 - r
            hoehe = H + 2.0
            b = bm_zyl(r, r, hoehe, 28)
            _verschiebe(b, (0, 0, hoehe / 2))
            heldenrohr = (farbe == "blau" and x == 13.6) or (farbe == "gelb" and x == 15.9) or (farbe == "gruen" and x == 16.9)
            mat_r = mat_rohr("RohrHeld_" + farbe, ROHRFARBEN[farbe]) if heldenrohr else M["rohre"][farbe]
            o = obj_aus_bm("Rohr_%s_%.0f" % (farbe, x), b, mat_r, glatt=True, parent=g, loc=(x, yp, 0.0))
            o["laenge"] = hoehe
            if heldenrohr:
                self.held[farbe] = (o, mat_r)
            self.rohr_pos[(farbe, x)] = (x, yp, r)
            bogen = bm_rohr([Vector((0, 0, hoehe - 0.05)), Vector((0, 0.05, hoehe + r * 1.1)), Vector((0, r * 1.3, hoehe + r * 1.9)),
                             Vector((0, r * 2.6 + 6.0, hoehe + r * 2.0))], r, 24)
            o2 = obj_aus_bm("RohrBogen_%s_%.0f" % (farbe, x), bogen, M["rohre"][farbe], glatt=True, parent=g, loc=(x, yp, 0.0))
            _ohne_deckel(o2)
            for z in range(2, int(hoehe), 4):
                obj_aus_bm("Schelle", bm_torus(r + 0.04, 0.05, 24, 6), M["stahl_weiss"], parent=o, loc=(0, 0, z))
            # Halter zur Säulenlinie (kurz, waagrecht)
            for z in range(3, int(hoehe), 6):
                obj_aus_bm("Halter", bm_box(0.12, MUS_SAEULEN_Y - yp - r, 0.12, (0, r + (MUS_SAEULEN_Y - yp - r) / 2, z)), M["stahl_weiss"], parent=o)
            self.rohre[farbe].append((o, o2))
        # Dach: grauer Kies über der (innen leuchtenden) Decke, Rand und Lüftungskästen
        obj_aus_bm("MusDach", bm_box(L_ - 0.8, y1 - y0 - 0.8, 0.12, ((x0 + x1) / 2, (y0 + y1) / 2, H + 0.33)), M["dachkies"], parent=g)
        for (sx, sy, px, py) in ((L_ + 0.1, 0.35, 0, y0 + 0.1), (L_ + 0.1, 0.35, 0, y1 - 0.1), (0.35, y1 - y0, x0 + 0.1, (y0 + y1) / 2), (0.35, y1 - y0, x1 - 0.1, (y0 + y1) / 2)):
            obj_aus_bm("MusDachRand", bm_box(sx, sy, 0.75, (px, py, H + 0.55)), M["stahl_weiss"], parent=g)
        for (px, py, bx, by, bz) in ((-23, 26.5, 4.0, 3.0, 1.5), (-13.5, 36.0, 6.0, 4.0, 1.9), (-2.0, 36.5, 5.0, 3.4, 1.5), (9.5, 35.5, 5.0, 4.4, 2.1), (20.5, 37.0, 4.4, 3.4, 1.6), (-3.5, 25.8, 3.2, 2.6, 1.2)):
            obj_aus_bm("DachKasten", bm_box(bx, by, bz, (px, py, H + 0.39 + bz / 2)), M["technik"], parent=g)
            for k in range(2):
                obj_aus_bm("DachLuefter", bm_zyl(0.55, 0.55, 0.12, 20), M["fenster"], parent=g, loc=(px - bx / 4 + k * bx / 2, py, H + 0.39 + bz + 0.05))
        # Dachaufbauten: große blaue Luftrohre, weiße Lüftungsköpfe
        for i, x in enumerate((-20, -8, 4)):
            b = bm_rohr([Vector((x, 30, H + 0.3)), Vector((x, 30, H + 3.2)), Vector((x + 0.6, 30, H + 4.2)), Vector((x + 6, 30, H + 4.4))], 1.0, 24)
            obj_aus_bm("DachRohr", b, M["rohre"]["blau"], glatt=True, parent=g)
        # Lüftungsschlote auf dem Platz (weiß, große Trichter)
        self.schlote = []
        for i, (x, y) in enumerate(((-34.0, 10.0), (-28.0, 6.0))):
            b = bm_lathe([(0.0, 0.0), (0.7, 0.0), (0.7, 4.2), (0.9, 4.8), (1.6, 5.6), (1.75, 5.7)], 32)
            o = obj_aus_bm("Schlot%d" % i, b, M["stahl_weiss"], glatt=True, parent=g, loc=(x, y, 0))
            o.rotation_euler = (math.radians(-18), 0, math.radians(30 + 60 * i))
            self.schlote.append(o)
        # Bauzaun mit Banner (nur am Anfang)
        self.bauzaun = leer("Bauzaun", g)
        for i in range(12):
            x = -30 + i * 3.1
            obj_aus_bm("Zaun", bm_box(3.0, 0.06, 2.0, (x, 15.0, 1.1)), M["weiss"], parent=self.bauzaun)
            obj_aus_bm("ZaunFuss", bm_box(0.3, 0.6, 0.15, (x - 1.5, 15.0, 0.08)), M["beton"], parent=self.bauzaun)
        # Bannertafel auf zwei Pfosten über dem Zaun, damit die Schrift frei über den Köpfen steht
        obj_aus_bm("Banner", bm_box(5.3, 0.08, 1.75, (-12, 14.80, 3.32)), M["blau"], parent=self.bauzaun)
        for (bx, bz, px, pz) in ((5.5, 0.1, 0, 0.9), (5.5, 0.1, 0, -0.9), (0.1, 1.9, 2.7, 0), (0.1, 1.9, -2.7, 0)):
            obj_aus_bm("BannerRand", bm_box(bx, 0.12, bz, (-12 + px, 14.80, 3.32 + pz)), M["stahl_weiss"], parent=self.bauzaun)
        for s in (-1, 1):
            obj_aus_bm("BannerPfosten", _verschiebe(bm_zyl(0.07, 0.07, 4.3, 12), (-12 + s * 2.3, 14.90, 2.15)), M["stahl_weiss"], parent=self.bauzaun)
        text("BannerT1", "WETTBEWERB", 0.62, M["weiss"], parent=self.bauzaun, loc=(-12, 14.74, 3.66), rot=(math.pi / 2, 0, 0), tiefe=0.01)
        text("BannerT2", "NEUES MUSEUM", 0.42, M["gelb_schrift"], parent=self.bauzaun, loc=(-12, 14.74, 2.92), rot=(math.pi / 2, 0, 0), tiefe=0.01)

    def _halbschale(self, ob):
        """Obere Hälfte der roten Schale wegnehmen (Ringe bleiben)."""
        me = ob.data
        bm = bmesh.new()
        bm.from_mesh(me)
        pfad = self.roehre_pfad
        weg = []
        for f in bm.faces:
            c = f.calc_center_median()
            # nächster Pfadpunkt-Höhe interpolieren
            best = None
            for a, b in zip(pfad[:-1], pfad[1:]):
                if min(a.x, b.x) - 0.1 <= c.x <= max(a.x, b.x) + 0.1:
                    u = 0 if abs(b.x - a.x) < 1e-6 else (c.x - a.x) / (b.x - a.x)
                    best = a.z + (b.z - a.z) * max(0, min(1, u))
                    break
            if len(f.verts) > 4:
                weg.append(f)
                continue
            if best is not None and c.z > best + 0.15 and abs(c.y - pfad[0].y) < 1.62 and len(f.verts) == 4:
                # nur Schalenflächen (nicht Ringe): Ringe haben kleinen Querschnitt
                if f.calc_area() > 0.05:
                    weg.append(f)
        bmesh.ops.delete(bm, geom=weg, context='FACES')
        bm.to_mesh(me)
        bm.free()

    def rohre_faerben(self, front=1.1):
        for farbe, liste in self.rohre.items():
            for (o, o2) in liste:
                pass
        for k, m in M["rohre"].items():
            rohr_front(m, front)


def _ohne_deckel(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if len(f.verts) > 4], context='FACES')
    bm.to_mesh(ob.data)
    bm.free()


def _strahl(punkte, r0, r1, rseg=12):
    """Wasserstrahl: Rohr entlang der Punkte, Radius von r0 (Austritt) auf r1 (Ende) verjüngt, offene Enden."""
    bm = bmesh.new()
    ringe = []
    n = len(punkte)
    for i, p in enumerate(punkte):
        t = (punkte[min(i + 1, n - 1)] - punkte[max(i - 1, 0)]).normalized()
        a = Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((1, 0, 0))
        u = t.cross(a).normalized()
        v = t.cross(u).normalized()
        r = r0 + (r1 - r0) * (i / max(1, n - 1)) ** 0.7
        ringe.append([bm.verts.new(p + (u * math.cos(2 * math.pi * j / rseg) + v * math.sin(2 * math.pi * j / rseg)) * r) for j in range(rseg)])
    for i in range(n - 1):
        for j in range(rseg):
            bm.faces.new((ringe[i][j], ringe[i + 1][j], ringe[i + 1][(j + 1) % rseg], ringe[i][(j + 1) % rseg]))
    return bm


# ======================= Marmorpalast =======================
class Marmorpalast:
    def __init__(self):
        g = self.g = leer("Palast")
        mm = M["marmor"]
        mg = M["marmor_glatt"]
        # Treppe (10 Stufen) von y=PAL_Y+6 bis PAL_Y
        for i in range(10):
            obj_aus_bm("PalStufe", bm_box(40, 6.0 - i * 0.6, 0.25, (0, PAL_Y + 3.0 - i * 0.3, 0.125 + i * 0.25)), mg, parent=g)
        obj_aus_bm("PalPodest", bm_box(46, 26, PAL_PODEST, (0, PAL_Y - 13, PAL_PODEST / 2)), mm, parent=g)
        # Roter Teppich zur Eröffnung (nur in der Eröffnungsszene sichtbar)
        self.teppich = leer("PalTeppich", g)
        bt = bmesh.new()
        for i in range(10):
            yv = PAL_Y + 6.0 - 0.6 * i
            _teil(bt, bm_box(4.0, 0.6, 0.02, (0, yv - 0.3, (i + 1) * 0.25 + 0.01)))
            _teil(bt, bm_box(4.0, 0.02, 0.25, (0, yv + 0.011, i * 0.25 + 0.125)))
        _teil(bt, bm_box(4.0, 3.4, 0.02, (0, PAL_Y - 1.7, PAL_PODEST + 0.01)))
        _teil(bt, bm_box(4.0, 2.0, 0.02, (0, PAL_Y + 7.0, 0.01)))
        obj_aus_bm("PalTeppichM", bt, M["teppich"], parent=self.teppich)
        self.teppich.hide_render = True
        for c in self.teppich.children:
            c.hide_render = True
        # Hauptbau
        HB = 16.0
        obj_aus_bm("PalBau", bm_box(44, 22, HB, (0, PAL_Y - 15, PAL_PODEST + HB / 2)), mm, parent=g)
        obj_aus_bm("PalGesims", bm_box(44.6, 22.6, 0.5, (0, PAL_Y - 15, PAL_PODEST + HB + 0.25)), mm, parent=g)
        zd = PAL_PODEST + HB + 0.5
        bd = bmesh.new()
        unten = [bd.verts.new((x, PAL_Y - 15 + y, zd)) for (x, y) in ((-22, -11), (22, -11), (22, 11), (-22, 11))]
        oben = [bd.verts.new((x, PAL_Y - 15 + y, zd + 2.6)) for (x, y) in ((-19.5, -8.5), (19.5, -8.5), (19.5, 8.5), (-19.5, 8.5))]
        for k in range(4):
            bd.faces.new((unten[k], unten[(k + 1) % 4], oben[(k + 1) % 4], oben[k]))
        bd.faces.new(oben)
        obj_aus_bm("PalDach", bd, M["zink"], parent=g)
        for k in range(8):   # Gauben im Zinkdach (vorn und hinten)
            for sy in (-1, 1):
                gx = -17.5 + k * 5.0
                obj_aus_bm("PalGaube", bm_box(1.6, 1.2, 1.6, (gx, PAL_Y - 15 + sy * 10.0, zd + 1.0)), mg, parent=g)
                obj_aus_bm("PalGaubeF", bm_box(1.0, 1.25, 1.0, (gx, PAL_Y - 15 + sy * 10.05, zd + 0.95)), M["fenster"], parent=g)
        # Säulenhalle: 8 kannelierte Säulen mit Basis und Kapitell
        self.saeulen = []
        for x in PAL_SAEULEN_X:
            sg = leer("PalSaeule", g, loc=(x, PAL_Y - 1.4, PAL_PODEST))
            b = bm_zyl(0.75, 0.68, 10.0, 24)
            for v in b.verts:
                a = math.atan2(v.co.y, v.co.x)
                f = 1 - 0.04 * (0.5 + 0.5 * math.cos(a * 12))
                v.co.x *= f
                v.co.y *= f
            _verschiebe(b, (0, 0, 5.4))
            obj_aus_bm("PalSchaft", b, mg, glatt=True, parent=sg)
            obj_aus_bm("PalBasis", bm_box(1.8, 1.8, 0.4, (0, 0, 0.2)), mg, parent=sg)
            obj_aus_bm("PalKapitell", bm_box(1.9, 1.9, 0.5, (0, 0, 10.6)), mg, parent=sg)
            obj_aus_bm("PalKapGold", bm_box(1.95, 1.95, 0.12, (0, 0, 10.4)), M["gold"], parent=sg)
            self.saeulen.append(sg)
        # Gebälk + Giebel
        obj_aus_bm("PalGebaelk", bm_box(32, 3.0, 1.6, (0, PAL_Y - 1.6, PAL_PODEST + 11.6)), mm, parent=g)
        obj_aus_bm("PalGoldband", bm_box(32.1, 3.05, 0.25, (0, PAL_Y - 1.6, PAL_PODEST + 11.0)), M["gold"], parent=g)
        b = bmesh.new()
        zb = PAL_PODEST + 12.4
        pts = [(-16.5, zb), (16.5, zb), (0.0, zb + 5.2)]
        for yy in (PAL_Y - 0.2, PAL_Y - 3.0):
            pass
        vf = [b.verts.new((x, PAL_Y - 0.2, z)) for (x, z) in pts]
        vh = [b.verts.new((x, PAL_Y - 3.0, z)) for (x, z) in pts]
        b.faces.new(vf)
        b.faces.new(list(reversed(vh)))
        for i in range(3):
            b.faces.new((vf[i], vh[i], vh[(i + 1) % 3], vf[(i + 1) % 3]))
        bmesh.ops.recalc_face_normals(b, faces=b.faces)
        obj_aus_bm("PalGiebel", b, mm, parent=g)
        obj_aus_bm("PalGiebelGold", bm_torus(1.4, 0.18, 32, 8, 'Y'), M["gold"], parent=g, loc=(0, PAL_Y - 0.15, zb + 1.9))
        obj_aus_bm("PalGiebelGoldK", bm_zyl(0.9, 0.9, 0.2, 32, 'Y'), M["gold"], parent=g, loc=(0, PAL_Y - 0.12, zb + 1.9))
        # Tür + Fenster (hohe Bogenfenster)
        obj_aus_bm("PalTuer", bm_box(4.0, 0.2, 7.0, (0, PAL_Y - 3.95, PAL_PODEST + 3.5)), pbr("Bronze", F("#6a4a2a"), 0.35, 0.8), parent=g)
        self.tuer_z = PAL_PODEST
        for x in (-18, -12, 12, 18):
            obj_aus_bm("PalFenster", bm_box(2.2, 0.2, 6.0, (x, PAL_Y - 3.95, PAL_PODEST + 6.0)), M["fenster"], parent=g)
            obj_aus_bm("PalFensterG", bm_box(2.6, 0.25, 0.3, (x, PAL_Y - 3.9, PAL_PODEST + 9.1)), M["gold"], parent=g)
        # Kuppel auf Tambour mit goldener Laterne
        obj_aus_bm("PalTambour", bm_zyl(8.5, 8.5, 4.0, 48), mm, parent=g, loc=(0, PAL_Y - 15, PAL_PODEST + HB + 2.0 + 1.0))
        k = bm_kugel(8.6, 48, 24)
        for v in k.verts:
            v.co.z = max(v.co.z, 0.0)
        obj_aus_bm("PalKuppel", k, pbr("KuppelBlau", F("#7fa8c8"), 0.35, 0.4), glatt=True, parent=g, loc=(0, PAL_Y - 15, PAL_PODEST + HB + 5.0))
        obj_aus_bm("PalLaterne", bm_zyl(1.0, 0.8, 3.0, 16), M["gold"], parent=g, loc=(0, PAL_Y - 15, PAL_PODEST + HB + 5.0 + 8.6 + 1.2))
        obj_aus_bm("PalSpitze", bm_kugel(0.6, 16, 10), M["gold"], glatt=True, parent=g, loc=(0, PAL_Y - 15, PAL_PODEST + HB + 5.0 + 8.6 + 3.1))
        # Gerüst (nur zur Bauzeit)
        self.geruest = leer("PalGeruest", g)
        bm = bmesh.new()
        for i in range(12):
            x = -22 + i * 4
            _teil(bm, _verschiebe(bm_zyl(0.06, 0.06, 18, 6), (x, PAL_Y + 0.8, 9)))
            _teil(bm, _verschiebe(bm_zyl(0.06, 0.06, 18, 6), (x, PAL_Y + 2.0, 9)))
        for z in range(2, 18, 2):
            _teil(bm, _verschiebe(bm_zyl(0.05, 0.05, 44, 6, 'X'), (0, PAL_Y + 0.8, z)))
            _teil(bm, _verschiebe(bm_zyl(0.05, 0.05, 44, 6, 'X'), (0, PAL_Y + 2.0, z)))
        obj_aus_bm("Geruest", bm, M["eisen"], parent=self.geruest)
        bm = bmesh.new()
        for z in range(4, 18, 4):
            _teil(bm, bm_box(44, 1.2, 0.06, (0, PAL_Y + 1.4, z + 0.05)))
        obj_aus_bm("GeruestBretter", bm, M["holz"], parent=self.geruest)


# ======================= Requisiten =======================
class Kran:
    def __init__(self, name, x, y, h=42.0, ausleger=38.0, dreh=0.0):
        g = self.g = leer(name, loc=(x, y, 0), rot=(0, 0, dreh))
        bm = bmesh.new()
        s = 1.0
        for cx in (-s, s):
            for cy in (-s, s):
                _teil(bm, _verschiebe(bm_zyl(0.1, 0.1, h, 6), (cx, cy, h / 2)))
        for z in np.arange(0.0, h - 1, 2.0):
            for (a, b) in (((-s, -s), (s, -s)), ((s, -s), (s, s)), ((s, s), (-s, s)), ((-s, s), (-s, -s))):
                _teil(bm, bm_rohr([Vector((a[0], a[1], z)), Vector((b[0], b[1], z + 2.0))], 0.05, 4))
                _teil(bm, bm_rohr([Vector((a[0], a[1], z)), Vector((b[0], b[1], z))], 0.05, 4))
        # Ausleger (Dreiecksgitter) und Gegenausleger
        for cy in (-0.8, 0.8):
            _teil(bm, _verschiebe(bm_zyl(0.09, 0.09, ausleger, 6, 'X'), (ausleger / 2, cy, h)))
        _teil(bm, _verschiebe(bm_zyl(0.09, 0.09, ausleger, 6, 'X'), (ausleger / 2, 0, h + 1.6)))
        for xx in np.arange(0.0, ausleger, 2.0):
            for cy in (-0.8, 0.8):
                _teil(bm, bm_rohr([Vector((xx, cy, h)), Vector((xx + 1.0, 0, h + 1.6))], 0.04, 4))
                _teil(bm, bm_rohr([Vector((xx + 1.0, 0, h + 1.6)), Vector((xx + 2.0, cy, h))], 0.04, 4))
        _teil(bm, _verschiebe(bm_zyl(0.09, 0.09, 12, 6, 'X'), (-6, 0, h)))
        _teil(bm, _verschiebe(bm_zyl(0.08, 0.08, 7.0, 6), (0, 0, h + 3.5)))
        _teil(bm, bm_rohr([Vector((0, 0, h + 7.0)), Vector((ausleger * 0.85, 0, h + 1.6))], 0.03, 4))
        _teil(bm, bm_rohr([Vector((0, 0, h + 7.0)), Vector((-12, 0, h))], 0.03, 4))
        obj_aus_bm(name + "Gitter", bm, M["kran"], parent=g)
        obj_aus_bm(name + "Gewicht", bm_box(3.0, 2.0, 2.2, (-10.5, 0, h - 1.0)), M["beton"], parent=g)
        obj_aus_bm(name + "Kabine", bm_box(2.0, 2.0, 2.0, (1.6, -1.6, h - 1.2)), M["kran"], parent=g)
        obj_aus_bm(name + "KabFenster", bm_box(2.02, 1.6, 1.0, (1.6, -1.6, h - 0.9)), M["fenster"], parent=g)
        self.haken = leer(name + "Haken", g, loc=(ausleger * 0.7, 0, h))
        obj_aus_bm(name + "Seil", bm_zyl(0.03, 0.03, 18, 6), M["schwarz"], parent=self.haken, loc=(0, 0, -9))
        obj_aus_bm(name + "Hakenblock", bm_box(0.6, 0.4, 0.8, (0, 0, -18.4)), M["rot"], parent=self.haken)


class Hebebuehne:
    def __init__(self, name):
        g = self.g = leer(name)
        obj_aus_bm(name + "Basis", bm_box(2.4, 1.3, 0.7, (0, 0, 0.55)), M["kran"], parent=g)
        for x in (-0.9, 0.9):
            for y in (-0.6, 0.6):
                obj_aus_bm(name + "Rad", bm_zyl(0.25, 0.25, 0.2, 16, 'Y'), M["schwarz"], parent=g, loc=(x, y * 1.05, 0.25))
        self.schere = leer(name + "Schere", g, loc=(0, 0, 0.9))
        self.plattform = leer(name + "Plattform", g, loc=(0, 0, 3.0))
        obj_aus_bm(name + "Boden", bm_box(2.6, 1.3, 0.12, (0, 0, 0)), M["kran"], parent=self.plattform)
        self.vorn = []          # vorderes Geländer (für Nahaufnahmen ausblendbar, sonst läuft es durchs Gesicht)
        for (sx, sy, px, py) in ((2.6, 0.05, 0, -0.63), (2.6, 0.05, 0, 0.63), (0.05, 1.3, -1.28, 0), (0.05, 1.3, 1.28, 0)):
            o = obj_aus_bm(name + "Gel", bm_box(sx, sy, 0.05, (px, py, 1.05)), M["kran"], parent=self.plattform)
            if py < -0.1:
                self.vorn.append(o)
        for x in (-1.25, 0, 1.25):
            for y in (-0.62, 0.62):
                o = obj_aus_bm(name + "GelP", bm_box(0.05, 0.05, 1.05, (x, y, 0.52)), M["kran"], parent=self.plattform)
                if y < 0:
                    self.vorn.append(o)
        self.arme = []
        for k in range(6):
            for seite in (-0.5, 0.5):
                for s in (-1, 1):
                    a = obj_aus_bm(name + "Arm", bm_box(2.42, 0.07, 0.12), M["schwarz"], parent=self.schere)
                    self.arme.append((a, k, s, seite + 0.04 * s))
                obj_aus_bm(name + "Bolzen", bm_zyl(0.07, 0.07, 0.2, 10, 'Y'), M["kran"], parent=self.schere)
                self.arme.append((self.schere.children[-1], k, 0, seite))

    def hoehe(self, h):
        h = max(1.0, h)
        self.plattform.location.z = h
        n = 6
        seg = (h - 0.9) / n
        ang = math.asin(max(-0.99, min(0.99, seg / 2.4)))
        for a, k, s, y in self.arme:
            a.location = (0, y, seg * (k + 0.5))
            a.rotation_euler = (0, s * ang, 0)


class Laster:
    def __init__(self, name):
        g = self.g = leer(name)
        obj_aus_bm(name + "Kabine", bm_box(2.6, 2.5, 2.6, (5.2, 0, 2.0)), M["rot"], parent=g)
        obj_aus_bm(name + "Dach", bm_box(2.7, 2.55, 0.2, (5.2, 0, 3.35)), M["weiss"], parent=g)
        obj_aus_bm(name + "Frontscheibe", bm_box(0.1, 2.2, 1.0, (6.52, 0, 2.6)), M["fenster"], parent=g)
        for s in (-1, 1):
            obj_aus_bm(name + "Seitenscheibe", bm_box(1.4, 0.1, 0.9, (5.4, s * 1.26, 2.6)), M["fenster"], parent=g)
        obj_aus_bm(name + "Grill", bm_box(0.12, 2.0, 0.6, (6.55, 0, 1.3)), M["schwarz"], parent=g)
        for s in (-1, 1):
            obj_aus_bm(name + "Scheinwerfer", bm_zyl(0.18, 0.18, 0.1, 16, 'X'), M["lampe"], parent=g, loc=(6.6, s * 0.85, 1.3))
        obj_aus_bm(name + "Ladeflaeche", bm_box(11.0, 2.6, 0.3, (-1.6, 0, 1.0)), M["holz"], parent=g)
        obj_aus_bm(name + "Rahmen", bm_box(14.0, 1.4, 0.3, (-0.5, 0, 0.75)), M["schwarz"], parent=g)
        self.raeder = []
        for x in (5.2, -2.5, -4.0, -6.0):
            for s in (-1, 1):
                r = obj_aus_bm(name + "Rad", bm_zyl(0.55, 0.55, 0.4, 20, 'Y'), M["schwarz"], parent=g, loc=(x, s * 1.15, 0.55))
                obj_aus_bm(name + "Felge", bm_zyl(0.28, 0.28, 0.42, 12, 'Y'), M["weiss"], parent=r)
                self.raeder.append(r)

    def setze(self, x, y, dreh=0.0):
        self.g.location = (x, y, 0)
        self.g.rotation_euler = (0, 0, dreh)
        for r in self.raeder:
            r.rotation_euler = (0, x / 0.55, 0)


class Wal:
    """Spielzeughafter blauer Wal (12 m): runder Kopf vorn (+x), Rücken blau, Bauch hell."""
    def __init__(self, name, laenge=12.0):
        g = self.g = leer(name)
        prof = []
        n = 40
        for i in range(n + 1):
            s = i / n                       # 0 = Nase (+x), 1 = Schwanz (-x)
            x = laenge / 2 - laenge * s
            if s < 0.18:
                r = 1.75 * math.sqrt(max(0.0, 1 - ((0.18 - s) / 0.18) ** 2))
            else:
                r = 1.75 * (1 - 0.85 * ((s - 0.18) / 0.82) ** 1.8)
            prof.append((max(r, 0.02), x))
        b = bm_lathe(prof, 40)
        for v in b.verts:   # Lathe um z -> Achse auf x legen
            x, y, z = v.co.x, v.co.y, v.co.z
            v.co.x, v.co.y, v.co.z = z, y, x
        for v in b.verts:
            if v.co.z < 0:
                v.co.z *= 0.82
        oben = obj_aus_bm(name + "Leib", b, [M["wal"], M["wal_bauch"]], glatt=True, parent=g)
        for p in oben.data.polygons:
            if p.center.z < -0.6:
                p.material_index = 1
        b = bmesh.new()
        pts = [(0, 0), (-1.2, 1.9), (-2.2, 2.2), (-1.6, 0.9), (-1.9, 0.0), (-1.6, -0.9), (-2.2, -2.2), (-1.2, -1.9)]
        vs = [b.verts.new((x - laenge / 2 + 0.5, y, 0.15)) for (x, y) in pts]
        b.faces.new(vs)
        bmesh.ops.solidify(b, geom=b.faces[:], thickness=0.22)
        obj_aus_bm(name + "Fluke", b, M["wal"], parent=g)
        for s in (-1, 1):
            fl = bm_kugel(1.0, 16, 8, 1.2, 0.35, 0.12)
            obj_aus_bm(name + "Brustflosse", fl, M["wal"], glatt=True, parent=g, loc=(2.0, s * 1.72, -0.55), rot=(s * 0.4, 0.2, s * 0.5))
            obj_aus_bm(name + "Auge", bm_kugel(0.19, 16, 10), M["schwarz"], glatt=True, parent=g, loc=(3.9, s * 1.6, 0.32))
            obj_aus_bm(name + "Glanz", bm_kugel(0.06, 8, 6), M["weiss"], glatt=True, parent=g, loc=(3.98, s * 1.76, 0.4))
        obj_aus_bm(name + "Maul", bm_rohr([Vector((4.6, -1.42, -0.42)), Vector((5.5, -0.9, -0.55)), Vector((5.86, 0.0, -0.5)),
                                           Vector((5.5, 0.9, -0.55)), Vector((4.6, 1.42, -0.42))], 0.05, 6), M["schwarz"], parent=g)


class Rampe:
    """Holzrampe über die Palasttreppe + Rollwagen für den Wal."""
    def __init__(self, name):
        g = self.g = leer(name)
        y0, y1, z1 = -8.0, PAL_Y - 0.3, PAL_PODEST + 0.12
        b = bmesh.new()
        pts = [(-2.6, y0, 0.0), (2.6, y0, 0.0), (2.6, y1, z1), (-2.6, y1, z1)]
        v = [b.verts.new(p) for p in pts]
        v2 = [b.verts.new((p[0], p[1], p[2] - 0.25 if p[2] > 0.3 else 0.0)) for p in pts]
        b.faces.new(v)
        b.faces.new((v[1], v2[1], v2[2], v[2]))
        b.faces.new((v[3], v2[3], v2[0], v[0]))
        b.faces.new((v[2], v2[2], v2[3], v[3]))
        bmesh.ops.recalc_face_normals(b, faces=b.faces)
        obj_aus_bm(name + "Flaeche", b, M["holz"], parent=g)
        self.steigung = math.atan2(z1, y0 - y1)
        self.wagen = leer(name + "Wagen")
        obj_aus_bm(name + "WagenB", bm_box(2.2, 9.0, 0.3, (0, 0, 0.45)), M["kran"], parent=self.wagen)
        for yy in (-3.6, -1.2, 1.2, 3.6):
            for s in (-1, 1):
                obj_aus_bm(name + "WRad", bm_zyl(0.25, 0.25, 0.2, 16, 'X'), M["schwarz"], parent=self.wagen, loc=(s * 0.9, yy, 0.25))

    def hoehe(self, y):
        y0, y1, z1 = -8.0, PAL_Y - 0.3, PAL_PODEST + 0.12
        u = max(0.0, min(1.0, (y0 - y) / (y0 - y1)))
        return z1 * u if y > y1 else z1


class Zeitung:
    def __init__(self, name):
        g = self.g = leer(name)
        obj_aus_bm(name + "Blatt", bm_box(1.0, 0.01, 1.35), M["papier"], parent=g)
        mt = M["tinte"]
        text(name + "Kopf", "PARISER MORGEN", 0.11, mt, parent=g, loc=(0, -0.008, 0.56), rot=(math.pi / 2, 0, 0), serif=True)
        obj_aus_bm(name + "Linie", bm_box(0.9, 0.004, 0.01), mt, parent=g, loc=(0, -0.007, 0.48))
        text(name + "Titel", "DIE", 0.13, mt, parent=g, loc=(0, -0.009, 0.38), rot=(math.pi / 2, 0, 0))
        text(name + "Titel2", "ROHRFABRIK", 0.17, mt, parent=g, loc=(0, -0.009, 0.2), rot=(math.pi / 2, 0, 0))
        obj_aus_bm(name + "Bild", bm_box(0.8, 0.004, 0.42), pbr("ZBild", F("#dcd2bc"), 0.9), parent=g, loc=(0, -0.007, -0.16))
        bm = bmesh.new()
        for i, x in enumerate((-0.3, -0.1, 0.1, 0.3)):
            _teil(bm, _verschiebe(bm_zyl(0.035, 0.035, 0.34, 8), (x, 0, -0.16)))
        _teil(bm, _verschiebe(bm_zyl(0.025, 0.025, 0.7, 8, 'X'), (0, 0, -0.05)))
        _teil(bm, _verschiebe(bm_zyl(0.025, 0.025, 0.7, 8, 'X'), (0, 0, -0.27)))
        obj_aus_bm(name + "Zeichnung", bm, mt, parent=g, loc=(0, -0.012, 0))
        for k in range(5):
            obj_aus_bm(name + "Spalte", bm_box(0.4, 0.004, 0.018), pbr("ZGrau", F("#7a7262"), 0.9), parent=g, loc=(-0.22, -0.007, -0.45 - k * 0.04))
            obj_aus_bm(name + "Spalte2", bm_box(0.4, 0.004, 0.018), pbr("ZGrau2", F("#7a7262"), 0.9), parent=g, loc=(0.22, -0.007, -0.45 - k * 0.04))


def torte(name):
    """Hochzeitstorte in Form des Palasts (Säulen, Dach, rosa Kuppel), im Zeichenstil: Toon-Farben mit Umriss, rosa Guss, Erdbeeren."""
    g = leer(name)
    creme, rosa, tuch = WZ.toon(name + "Creme", "#fff0d2"), WZ.toon(name + "Rosa", "#f58fb4"), WZ.toon(name + "Tuch", "#5fb4e6")
    rot, gruen, gold = WZ.toon(name + "Erdbeer", "#e2322e"), WZ.toon(name + "Blatt", "#4ea63c"), WZ.toon(name + "Gold", "#f2c12e")

    def teil(nm, b, m, loc=(0, 0, 0), u=0.022, glatt=False):
        o = obj_aus_bm(name + nm, b, m, parent=g, loc=loc, glatt=glatt)
        WZ.umriss(o, u)
        return o

    def guss(nm, bx, by, z, tropfen):
        """rosa Zuckerguss: dünne Platte mit Nasen, die vorn herunterlaufen"""
        b = bm_box(bx + 0.06, by + 0.06, 0.07, (0, 0, z))
        for k in range(tropfen):
            x = -bx / 2 + bx * (k + 0.5) / tropfen
            l_ = 0.10 + 0.09 * abs(math.sin(k * 2.3 + bx))
            _teil(b, _verschiebe(bm_zyl(0.045, 0.045, l_, 10), (x, -by / 2 - 0.005, z - l_ / 2)))
            _teil(b, _verschiebe(bm_kugel(0.047, 10, 8), (x, -by / 2 - 0.005, z - l_)))
        teil(nm, b, rosa)

    def erdbeere(x, y, z, k):
        teil("Erd%d" % k, bm_lathe([(0.0, -0.09), (0.05, -0.05), (0.085, 0.02), (0.07, 0.07), (0.0, 0.08)], 14), rot, loc=(x, y, z + 0.08), u=0.014, glatt=True)
        teil("ErdB%d" % k, bm_kugel(1.0, 10, 6, 0.06, 0.06, 0.02), gruen, loc=(x, y, z + 0.165), u=0.01, glatt=True)

    teil("Tisch", bm_box(3.0, 1.4, 0.08, (0, 0, 0.9)), tuch)
    for x in (-1.3, 1.3):
        for y in (-0.55, 0.55):
            teil("TBein", bm_zyl(0.05, 0.05, 0.6, 8), gold, loc=(x, y, 0.3), u=0.012)
    teil("Tuch", bm_box(3.05, 1.45, 0.4, (0, 0, 0.75)), tuch)
    teil("Stufe1", bm_box(2.0, 0.9, 0.38, (0, 0, 1.13)), creme)
    guss("Guss1", 2.0, 0.9, 1.34, 11)
    teil("Stufe2", bm_box(1.5, 0.7, 0.32, (0, 0, 1.53)), creme)
    guss("Guss2", 1.5, 0.7, 1.70, 8)
    for i in range(6):
        teil("Saeule", bm_zyl(0.05, 0.05, 0.42, 12), creme, loc=(-0.6 + i * 0.24, -0.22, 1.94), u=0.013, glatt=True)
    teil("Kern", bm_box(1.3, 0.36, 0.42, (0, 0.1, 1.94)), creme)
    teil("Dach", bm_box(1.62, 0.78, 0.1, (0, 0, 2.2)), creme)
    k = bm_kugel(0.42, 28, 14)
    for v in k.verts:
        v.co.z = max(v.co.z, 0)
    teil("Kuppel", k, rosa, loc=(0, 0.02, 2.25), glatt=True)
    teil("Kirsche", bm_kugel(0.085, 16, 10), rot, loc=(0, 0.02, 2.74), u=0.014, glatt=True)
    n = 0
    for (bx, by, z) in ((2.0, 0.9, 1.375), (1.5, 0.7, 1.735)):
        for sx in (-1, 1):
            erdbeere(sx * (bx / 2 - 0.12), -by / 2 + 0.10, z, n)
            n += 1
    return g


class Konfetti:
    def __init__(self, name, n=260):
        self.n = n
        rng = np.random.default_rng(5)
        self.basis = rng.uniform(-1, 1, (n, 3))
        self.farbe = rng.integers(0, 6, n)
        self.phase = rng.uniform(0, 2 * math.pi, n)
        self.objs = []
        for k in range(6):
            me = bpy.data.meshes.new(name + str(k))
            ob = bpy.data.objects.new(name + str(k), me)
            coll().objects.link(ob)
            me.materials.append(M["konfetti"][k])
            self.objs.append(ob)

    def setze(self, t, zentrum, an=True, hoehe=8.0, breite=10.0):
        for k, ob in enumerate(self.objs):
            ob.hide_render = not an
        if not an:
            return
        for k, ob in enumerate(self.objs):
            idx = np.where(self.farbe == k)[0]
            verts, faces = [], []
            for j, i in enumerate(idx):
                b = self.basis[i]
                fall = (t * (1.2 + 0.4 * b[2]) + b[0] * 3) % 1.0
                x = zentrum[0] + b[0] * breite + 0.4 * math.sin(t * 3 + self.phase[i])
                y = zentrum[1] + b[1] * 3.0
                z = zentrum[2] + hoehe * (1 - fall)
                a = t * 6 + self.phase[i]
                s = 0.09
                ca, sa = math.cos(a) * s, math.sin(a) * s
                q = len(verts)
                verts += [(x - ca, y, z - sa), (x + sa, y, z - ca), (x + ca, y, z + sa), (x - sa, y, z + ca)]
                faces.append((q, q + 1, q + 2, q + 3))
            me = ob.data
            me.clear_geometry()
            me.from_pydata(verts, [], faces)
            me.update()


# ======================= Innenräume =======================
class PalastSaal:
    def __init__(self):
        o = INNEN_PALAST
        g = self.g = leer("PalastSaal", loc=o)
        mm = M["marmor_innen"]
        B, T, H = 16.0, 30.0, 10.0
        obj_aus_bm("SaalBoden", bm_box(B, T, 0.2, (0, 0, -0.1)), pbr("Schachbrett", F("#eadcc2"), 0.2), parent=g)
        dunkel = pbr("FlieseDunkel", F("#2f2b2b"), 0.2)
        for i in range(-7, 8):
            for j in range(-3, 4):
                if (i + j) % 2 == 0:
                    obj_aus_bm("Fliese", bm_box(2.0, 2.0, 0.02, (j * 2.0, i * 2.0, 0.01)), dunkel, parent=g)
        # Rückwand (Kamera schaut auf y=+T/2) mit dem Bild
        obj_aus_bm("SaalRueck", bm_box(B, 0.4, H, (0, T / 2, H / 2)), M["saalwand"], parent=g)
        for s in (-1, 1):
            obj_aus_bm("SaalSeite", bm_box(0.4, T, H, (s * B / 2, 0, H / 2)), M["saalwand"], parent=g)
        for s in (-1, 1):   # Sockel und Gesims aus hellem Marmor an der Rückwand
            pass
        obj_aus_bm("SaalSockel", bm_box(B, 0.5, 0.8, (0, T / 2 - 0.05, 0.4)), mm, parent=g)
        obj_aus_bm("SaalGesims", bm_box(B, 0.6, 0.5, (0, T / 2 - 0.1, H - 0.65)), mm, parent=g)
        obj_aus_bm("SaalDecke", bm_box(B, T, 0.4, (0, 0, H)), pbr("Stuck", F("#f4ecdc"), 0.6), parent=g)
        for x in (-5.5, 5.5):
            for y in (-9, -3, 3, 9):
                sg = leer("SaalSaeule", g, loc=(x, y, 0))
                b = bm_zyl(0.5, 0.45, H, 20)
                _verschiebe(b, (0, 0, H / 2))
                obj_aus_bm("SaalSchaft", b, mm, glatt=True, parent=sg)
                obj_aus_bm("SaalKap", bm_box(1.3, 1.3, 0.4, (0, 0, H - 0.4)), M["gold"], parent=sg)
        for y in (-7, 0, 7):
            k = leer("Leuchter", g, loc=(0, y, H - 2.5))
            obj_aus_bm("LeuchterRing", bm_torus(1.2, 0.08, 32, 8), M["gold"], parent=k)
            for a in range(8):
                aa = 2 * math.pi * a / 8
                obj_aus_bm("Kerze", bm_kugel(0.13, 10, 6), M["lampe"], glatt=True, parent=k, loc=(math.cos(aa) * 1.2, math.sin(aa) * 1.2, 0.2))
            obj_aus_bm("LeuchterKette", bm_zyl(0.03, 0.03, 2.4, 6), M["gold"], parent=k, loc=(0, 0, 1.3))
            li = bpy.data.lights.new("SaalLicht", 'POINT')
            li.energy = float(os.environ.get("SAALLICHT", "2000"))
            li.color = (1.0, 0.88, 0.7)
            li.use_shadow = False
            lo = bpy.data.objects.new("SaalLicht", li)
            coll().objects.link(lo)
            lo.parent = k
        # Das teuerste Bild
        self.bild = leer("Bild", g, loc=(0, T / 2 - 0.25, 4.6))
        self.bild.scale = (0.82, 1, 0.82)
        obj_aus_bm("BildRahmen", bm_box(5.2, 0.35, 3.8), M["gold"], parent=self.bild)
        obj_aus_bm("BildLeinwand", bm_box(4.4, 0.05, 3.0, (0, -0.18, 0)), M["gemaelde"], parent=self.bild)
        for s in (-1, 1):
            obj_aus_bm("Kordelpfosten", bm_zyl(0.07, 0.07, 1.0, 10), M["gold"], parent=g, loc=(s * 3.0, T / 2 - 2.5, 0.5))
        obj_aus_bm("Kordel", bm_rohr([Vector((-3.0, T / 2 - 2.5, 0.95)), Vector((0, T / 2 - 2.5, 0.7)), Vector((3.0, T / 2 - 2.5, 0.95))], 0.04, 6), M["samt"], parent=g)
        # Risse (schwarze Linien) und Wasserstrahlen (erscheinen beim Rohrbruch)
        self.risse = []
        for (a, b) in (((-2.25, 1.8), (-2.9, 2.8)), ((2.25, 1.5), (3.0, 2.4)), ((-2.3, -1.2), (-3.1, -1.9)), ((2.3, -0.9), (3.1, -1.6))):
            pts = [Vector((a[0] + (b[0] - a[0]) * u + 0.15 * math.sin(u * 13), T / 2 - 0.45, 4.6 + a[1] + (b[1] - a[1]) * u)) for u in np.linspace(0, 1, 8)]
            r = obj_aus_bm("Riss", bm_rohr(pts, 0.03, 5), M["schwarz"], parent=g)
            self.risse.append(r)
        self.strahlen = []
        self.strahl_enden = []
        self.strahl_wege = []      # Flugbahnen für bewegte Tropfen (die festen Strahlen sahen aus wie Stangen)
        for (x, z, dx, dz) in ((-2.5, 6.6, 0.3, 0.6), (2.5, 6.3, -0.3, 0.5), (-2.6, 3.4, 0.2, 0.0), (2.6, 3.7, -0.2, 0.1)):
            sg = leer("Strahl", g, loc=(x, T / 2 - 0.5, z))
            vx, vy, vz = dx * 1.2, -1.4, dz * 1.2 + 0.6
            pts = []
            for k in range(60):
                u = k * 0.06
                p = Vector((vx * u, vy * u, vz * u - u * u))
                pts.append(p)
                if z + p.z <= 0.03:
                    break
            obj_aus_bm("StrahlR", _strahl(pts[:9], 0.13, 0.10, 14), M["strahl"], glatt=True, parent=sg)
            self.strahl_wege.append([Vector((x, T / 2 - 0.5, z)) + p for p in pts])
            self.strahlen.append(sg)
            self.strahl_enden.append(Vector((x, T / 2 - 0.5, 0)) + Vector((pts[-1].x, pts[-1].y, 0.02)))
        bp = bm_zyl(1.0, 1.0, 0.02, 96)
        for v in bp.verts:                     # unregelmäßiger, runder Rand
            w = math.atan2(v.co.y, v.co.x)
            k = 1 + 0.10 * math.sin(3 * w + 1) + 0.07 * math.sin(5 * w) + 0.04 * math.sin(9 * w + 2)
            v.co.x *= k
            v.co.y *= k
        self.pfuetze = obj_aus_bm("Pfuetze", bp, M["wasser"], parent=g, loc=(0, T / 2 - 3.0, 0.02))
        # Schild GESCHLOSSEN
        self.schild = leer("Geschlossen", g, loc=(-4.0, T / 2 - 6.0, 0))
        obj_aus_bm("GPfosten", bm_zyl(0.06, 0.06, 1.6, 10), M["gold"], parent=self.schild, loc=(0, 0.11, 0.8))
        obj_aus_bm("GTafel", bm_box(1.9, 0.06, 0.8, (0, 0, 1.75)), M["rot"], parent=self.schild)
        text("GText", "GESCHLOSSEN", 0.24, M["weiss"], parent=self.schild, loc=(0, -0.04, 1.75), rot=(math.pi / 2, 0, 0), tiefe=0.01)
        # Marmorbrocken
        self.brocken = []
        for i in range(24):
            b = bm_ico(R.uniform(0.08, 0.22), 1)
            o = obj_aus_bm("Brocken", b, mm, parent=g)
            o.hide_render = True
            self.brocken.append(o)

    def setze(self, wasser=0.0, risse=0.0, pfuetze=0.0, schild=False):
        for r in self.risse:
            r.hide_render = risse < 0.5
        for i, s in enumerate(self.strahlen):
            a = max(0.0, min(1.0, wasser * 1.3 - i * 0.1))
            s.hide_render = a <= 0.01
            for c in s.children:
                c.hide_render = a <= 0.01
            s.scale = (max(a, 0.01), max(a, 0.01), max(a, 0.01))
        self.pfuetze.scale = (0.4 + 3.2 * pfuetze, 0.4 + 2.0 * pfuetze, 1)
        self.pfuetze.hide_render = pfuetze <= 0.01
        self.schild.hide_render = not schild
        for c in self.schild.children_recursive:
            c.hide_render = not schild
