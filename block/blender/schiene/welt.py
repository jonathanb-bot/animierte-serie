# Welt für „Die Lücke in der Schiene“: Canyon, Gleise (mit Lücken / lückenlos), Schotter, Schlucht mit Holzbrücke,
# Dampfzüge, Schild, Thermometer, Bahnhofshalle, Salonwagen innen. Alles aus Code (keine fremden Modelle), Texturen Poly Haven (CC0).
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector, Matrix, noise
from werkzeug import *

R = random.Random(7)

# ---------------- Maße ----------------
GLEIS_A_Y = 0.0          # unser Gleis (mit Dehnungslücken)
GLEIS_B_Y = 14.0         # Gleis der Konkurrenz (lückenlos)
SPUR = 1.435
SCHIENE_Y = 0.70         # halbe Spurweite + halbe Kopfbreite ~ Mitte der Schiene
BETT_H = 0.35            # Schotterbett-Höhe
SCHW_H = 0.16            # Schwellenhöhe
SCHW_Z = BETT_H          # Schwellen-Unterkante
OK_SCHIENE = BETT_H + SCHW_H   # Schienenfuß
SCHIENE_H = 0.18
OK = OK_SCHIENE + SCHIENE_H    # Schienenoberkante (Rad)
SEG = 12.0               # Schienenstück
LUECKE = 0.13            # Lücke (übertrieben sichtbar)
TEIL = SEG + LUECKE      # Abstand der Stöße
X0, X1 = -190.0, 290.0
SCHLUCHT = (150.0, 200.0)
WAND_L, WAND_R = -34.0, 56.0
BUCKEL = (40.0, 66.0)    # Stelle, an der sich die lückenlose Schiene verbiegt

# Profil einer Schiene (y,z), Mitte y=0, Fuß z=0, etwas kräftiger als echt (Comic)
PROFIL = [(-0.075, 0), (0.075, 0), (0.075, 0.014), (0.016, 0.03), (0.013, 0.12), (0.040, 0.128), (0.040, SCHIENE_H),
          (-0.040, SCHIENE_H), (-0.040, 0.128), (-0.013, 0.12), (-0.016, 0.03), (-0.075, 0.014)]


def stoss_x(k, luecke=LUECKE):
    """Mitte der k-ten Lücke auf Gleis A (Stöße liegen fest, die Schienen wachsen bei Hitze in die Lücke)."""
    return k * TEIL


# ================= Materialien =================
def mat_textur(name, basis, skala=1.0, tint=None, rau_f=1.0, box=True, dunst_an=True, normal_st=1.0):
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled')
    tc = N(nt, 'ShaderNodeTexCoord')
    mp = N(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (skala, skala, skala)
    L(nt, tc.outputs['Object'], mp.inputs['Vector'])
    def tex(datei, farbe=True):
        im = bild(datei, farbe)
        t = N(nt, 'ShaderNodeTexImage')
        t.image = im
        if box:
            t.projection = 'BOX'
            t.projection_blend = 0.3
        L(nt, mp.outputs[0], t.inputs['Vector'])
        return t
    d = tex(basis + "_diff_2k.jpg")
    col = d.outputs['Color']
    if tint:
        mt = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
        mt.inputs['Factor'].default_value = 1.0
        L(nt, col, mt.inputs[6])
        mt.inputs[7].default_value = tint
        col = mt.outputs[2]
    if dunst_an:
        col = dunst(nt, col)
    L(nt, col, p.inputs['Base Color'])
    r = tex(basis + "_rough_2k.jpg", False)
    if rau_f != 1.0:
        mr = N(nt, 'ShaderNodeMath', _operation='MULTIPLY')
        L(nt, r.outputs['Color'], mr.inputs[0])
        mr.inputs[1].default_value = rau_f
        L(nt, mr.outputs[0], p.inputs['Roughness'])
    else:
        L(nt, r.outputs['Color'], p.inputs['Roughness'])
    n = tex(basis + "_nor_gl_2k.jpg", False)
    nm = N(nt, 'ShaderNodeNormalMap', Strength=normal_st)
    L(nt, n.outputs['Color'], nm.inputs['Color'])
    L(nt, nm.outputs[0], p.inputs['Normal'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_canyon(name="Canyon", hell=1.0):
    """Gemalt wirkende rot-orange Felswand mit Gesteinsbändern (nach Höhe) und langen waagrechten Schlieren."""
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.85)
    geo = N(nt, 'ShaderNodeNewGeometry')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, geo.outputs['Position'], sep.inputs[0])
    # Verzerrung der Bänder: langgezogenes Rauschen (in x gestreckt)
    mp = N(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (0.012, 0.03, 0.12)
    L(nt, geo.outputs['Position'], mp.inputs['Vector'])
    nz = N(nt, 'ShaderNodeTexNoise', Scale=1.0, Detail=6.0, Roughness=0.6)
    L(nt, mp.outputs[0], nz.inputs['Vector'])
    # z' = z + (noise-0.5)*9
    a = N(nt, 'ShaderNodeMath', _operation='SUBTRACT')
    L(nt, nz.outputs['Fac'], a.inputs[0])
    a.inputs[1].default_value = 0.5
    b = N(nt, 'ShaderNodeMath', _operation='MULTIPLY_ADD')
    L(nt, a.outputs[0], b.inputs[0])
    b.inputs[1].default_value = 12.0
    L(nt, sep.outputs['Z'], b.inputs[2])
    c = N(nt, 'ShaderNodeMath', _operation='DIVIDE')
    L(nt, b.outputs[0], c.inputs[0])
    c.inputs[1].default_value = 26.0
    fr = N(nt, 'ShaderNodeMath', _operation='FRACT')
    L(nt, c.outputs[0], fr.inputs[0])
    ramp = N(nt, 'ShaderNodeValToRGB')
    cr = ramp.color_ramp
    cr.interpolation = 'LINEAR'
    bands = [(0.00, "#9a1e1a"), (0.08, "#d23a1a"), (0.16, "#f0642a"), (0.22, "#ff9a48"), (0.26, "#f04a28"), (0.36, "#b02218"),
             (0.44, "#e85a2a"), (0.52, "#ffb060"), (0.56, "#ffd890"), (0.60, "#f0702e"), (0.70, "#c0301e"), (0.78, "#8a2448"),
             (0.84, "#c83a3a"), (0.92, "#e8582a"), (1.0, "#9a1e1a")]
    cr.elements[0].position, cr.elements[0].color = bands[0][0], F(bands[0][1])
    cr.elements[1].position, cr.elements[1].color = bands[-1][0], F(bands[-1][1])
    for pos, h in bands[1:-1]:
        e = cr.elements.new(pos)
        e.color = F(h)
    L(nt, fr.outputs[0], ramp.inputs[0])
    # feine Schlieren: Wellen entlang z mit Verzerrung, als Helligkeit
    wv = N(nt, 'ShaderNodeTexWave', Scale=1.0, Distortion=6.0, Detail=4.0)
    wv.wave_type = 'BANDS'
    wv.bands_direction = 'Z'
    mp2 = N(nt, 'ShaderNodeMapping')
    mp2.inputs['Scale'].default_value = (0.015, 0.015, 0.6)
    L(nt, geo.outputs['Position'], mp2.inputs['Vector'])
    L(nt, mp2.outputs[0], wv.inputs['Vector'])
    mr = N(nt, 'ShaderNodeMapRange')
    mr.inputs['To Min'].default_value = 0.72
    mr.inputs['To Max'].default_value = 1.18 * hell
    L(nt, wv.outputs['Fac'], mr.inputs['Value'])
    mul = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
    mul.inputs['Factor'].default_value = 1.0
    L(nt, ramp.outputs[0], mul.inputs[6])
    cm = N(nt, 'ShaderNodeCombineColor')
    for i in range(3):
        L(nt, mr.outputs['Result'], cm.inputs[i])
    L(nt, cm.outputs[0], mul.inputs[7])
    col = dunst(nt, mul.outputs[2], start=90, ende=900, staerke=0.55)
    L(nt, col, p.inputs['Base Color'])
    # Relief
    bp = N(nt, 'ShaderNodeBump', Strength=0.35, Distance=0.5)
    L(nt, nz.outputs['Fac'], bp.inputs['Height'])
    L(nt, bp.outputs[0], p.inputs['Normal'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_stahl(name="Stahl", glut=False):
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled', Metallic=0.9, Roughness=0.28)
    p.inputs['Base Color'].default_value = F("#c8ccd4")
    # Rost/Dunkel an den Flanken: nach Normale
    geo = N(nt, 'ShaderNodeNewGeometry')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, geo.outputs['Normal'], sep.inputs[0])
    mr = N(nt, 'ShaderNodeMapRange')
    L(nt, sep.outputs['Z'], mr.inputs['Value'])
    mr.inputs['From Min'].default_value = 0.6
    mr.inputs['From Max'].default_value = 0.95
    mix = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, mr.outputs['Result'], mix.inputs['Factor'])
    mix.inputs[6].default_value = F("#5a3a30")
    mix.inputs[7].default_value = F("#e4e8ee")
    L(nt, mix.outputs[2], p.inputs['Base Color'])
    rr = N(nt, 'ShaderNodeMapRange')
    L(nt, sep.outputs['Z'], rr.inputs['Value'])
    rr.inputs['From Min'].default_value = 0.6
    rr.inputs['From Max'].default_value = 0.95
    rr.inputs['To Min'].default_value = 0.7
    rr.inputs['To Max'].default_value = 0.18
    L(nt, rr.outputs['Result'], p.inputs['Roughness'])
    if glut:
        # Glut: Stärke über Wert-Node (pro Bild gesetzt), nur im Bereich BUCKEL (weich ausgeblendet)
        pos = N(nt, 'ShaderNodeNewGeometry')
        sx = N(nt, 'ShaderNodeSeparateXYZ')
        L(nt, pos.outputs['Position'], sx.inputs[0])
        a = N(nt, 'ShaderNodeMapRange', _clamp=True)
        L(nt, sx.outputs['X'], a.inputs['Value'])
        a.inputs['From Min'].default_value = BUCKEL[0] - 14
        a.inputs['From Max'].default_value = BUCKEL[0] + 2
        b = N(nt, 'ShaderNodeMapRange', _clamp=True)
        L(nt, sx.outputs['X'], b.inputs['Value'])
        b.inputs['From Min'].default_value = BUCKEL[1] + 14
        b.inputs['From Max'].default_value = BUCKEL[1] - 2
        mn = N(nt, 'ShaderNodeMath', _operation='MINIMUM')
        L(nt, a.outputs['Result'], mn.inputs[0])
        L(nt, b.outputs['Result'], mn.inputs[1])
        wert = N(nt, 'ShaderNodeValue')
        wert.name = "Glut"
        wert.outputs[0].default_value = 0.0
        g = N(nt, 'ShaderNodeMath', _operation='MULTIPLY')
        L(nt, mn.outputs[0], g.inputs[0])
        L(nt, wert.outputs[0], g.inputs[1])
        rmp = N(nt, 'ShaderNodeValToRGB')
        rmp.color_ramp.elements[0].color = F("#e01800")
        rmp.color_ramp.elements[1].color = F("#ff8a10")
        rmp.color_ramp.elements[0].position = 0.2
        L(nt, g.outputs[0], rmp.inputs[0])
        L(nt, rmp.outputs[0], p.inputs['Emission Color'])
        st = N(nt, 'ShaderNodeMath', _operation='MULTIPLY')
        L(nt, g.outputs[0], st.inputs[0])
        st.inputs[1].default_value = 2.6
        L(nt, st.outputs[0], p.inputs['Emission Strength'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_stein():
    """Schottersteine: Farbe pro Stein (Attribut), leichte Unebenheit."""
    m, nt, out = neues_mat("Schotterstein")
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.75)
    at = N(nt, 'ShaderNodeAttribute')
    at.attribute_name = "farbe"
    nz = N(nt, 'ShaderNodeTexNoise', Scale=60.0, Detail=4.0)
    mr = N(nt, 'ShaderNodeMapRange')
    mr.inputs['To Min'].default_value = 0.8
    mr.inputs['To Max'].default_value = 1.1
    L(nt, nz.outputs['Fac'], mr.inputs['Value'])
    mul = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
    mul.inputs['Factor'].default_value = 1.0
    L(nt, at.outputs['Color'], mul.inputs[6])
    cm = N(nt, 'ShaderNodeCombineColor')
    for i in range(3):
        L(nt, mr.outputs['Result'], cm.inputs[i])
    L(nt, cm.outputs[0], mul.inputs[7])
    L(nt, dunst(nt, mul.outputs[2]), p.inputs['Base Color'])
    bp = N(nt, 'ShaderNodeBump', Strength=0.3, Distance=0.02)
    L(nt, nz.outputs['Fac'], bp.inputs['Height'])
    L(nt, bp.outputs[0], p.inputs['Normal'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_wasser():
    m, nt, out = neues_mat("Wasser")
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.08)
    p.inputs['Base Color'].default_value = F("#1a48b8")
    nz = N(nt, 'ShaderNodeTexNoise', Scale=0.6, Detail=3.0)
    bp = N(nt, 'ShaderNodeBump', Strength=0.25, Distance=0.3)
    L(nt, nz.outputs['Fac'], bp.inputs['Height'])
    L(nt, bp.outputs[0], p.inputs['Normal'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_holz(name, farbe="#8a5a34", skala=1.0, streifen=True):
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.65)
    tc = N(nt, 'ShaderNodeTexCoord')
    mp = N(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (0.6 * skala, 6 * skala, 6 * skala)
    L(nt, tc.outputs['Object'], mp.inputs['Vector'])
    wv = N(nt, 'ShaderNodeTexWave', Scale=2.0, Distortion=4.0, Detail=3.0)
    wv.bands_direction = 'X'
    wv.wave_type = 'RINGS'
    L(nt, mp.outputs[0], wv.inputs['Vector'])
    mr = N(nt, 'ShaderNodeMapRange')
    mr.inputs['To Min'].default_value = 0.72
    mr.inputs['To Max'].default_value = 1.08
    L(nt, wv.outputs['Fac'], mr.inputs['Value'])
    mul = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
    mul.inputs['Factor'].default_value = 1.0
    mul.inputs[6].default_value = F(farbe)
    cm = N(nt, 'ShaderNodeCombineColor')
    for i in range(3):
        L(nt, mr.outputs['Result'], cm.inputs[i])
    L(nt, cm.outputs[0], mul.inputs[7])
    L(nt, dunst(nt, mul.outputs[2]), p.inputs['Base Color'])
    bp = N(nt, 'ShaderNodeBump', Strength=0.2, Distance=0.01)
    L(nt, wv.outputs['Fac'], bp.inputs['Height'])
    L(nt, bp.outputs[0], p.inputs['Normal'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_ziegel():
    m, nt, out = neues_mat("Ziegel")
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.85)
    tc = N(nt, 'ShaderNodeTexCoord')
    br = N(nt, 'ShaderNodeTexBrick', Scale=1.0, **{"Mortar Size": 0.012, "Brick Width": 0.25, "Row Height": 0.075})
    br.offset = 0.5
    mp = N(nt, 'ShaderNodeMapping')
    mp.inputs['Rotation'].default_value = (math.pi / 2, 0, 0)
    L(nt, tc.outputs['Object'], mp.inputs['Vector'])
    L(nt, mp.outputs[0], br.inputs['Vector'])
    br.inputs['Color1'].default_value = F("#a8442c")
    br.inputs['Color2'].default_value = F("#8a3424")
    br.inputs['Mortar'].default_value = F("#d8c8a8")
    L(nt, br.outputs['Color'], p.inputs['Base Color'])
    bp = N(nt, 'ShaderNodeBump', Strength=0.4, Distance=0.01, _invert=True)
    L(nt, br.outputs['Fac'], bp.inputs['Height'])
    L(nt, bp.outputs[0], p.inputs['Normal'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def mat_samt(farbe="#8a1424"):
    m, nt, out = neues_mat("Samt" + farbe)
    p = N(nt, 'ShaderNodeBsdfPrincipled', Roughness=0.9)
    p.inputs['Base Color'].default_value = F(farbe)
    try:
        p.inputs['Sheen Weight'].default_value = 0.8
        p.inputs['Sheen Tint'].default_value = F("#ff8090")
    except Exception:
        pass
    # Damast-Muster
    tc = N(nt, 'ShaderNodeTexCoord')
    mp = N(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (4, 4, 4)
    L(nt, tc.outputs['Object'], mp.inputs['Vector'])
    vo = N(nt, 'ShaderNodeTexVoronoi', Scale=2.0)
    L(nt, mp.outputs[0], vo.inputs['Vector'])
    mr = N(nt, 'ShaderNodeMapRange')
    mr.inputs['To Min'].default_value = 0.75
    mr.inputs['To Max'].default_value = 1.05
    L(nt, vo.outputs['Distance'], mr.inputs['Value'])
    mul = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
    mul.inputs['Factor'].default_value = 1.0
    mul.inputs[6].default_value = F(farbe)
    cm = N(nt, 'ShaderNodeCombineColor')
    for i in range(3):
        L(nt, mr.outputs['Result'], cm.inputs[i])
    L(nt, cm.outputs[0], mul.inputs[7])
    L(nt, mul.outputs[2], p.inputs['Base Color'])
    L(nt, p.outputs[0], out.inputs[0])
    return m


MAT = {}


def materialien():
    MAT["canyon"] = mat_canyon()
    MAT["sand"] = mat_textur("Sand", "red_sand", 0.18, tint=F("#ff9a60"), normal_st=0.6)
    MAT["schotter"] = mat_textur("Schotterbett", "gravel_stones", 0.9, tint=F("#e0a890"))
    MAT["schwelle"] = mat_textur("Schwelle", "weathered_planks", 0.7, tint=F("#b08a6a"), dunst_an=True)
    MAT["planken"] = mat_textur("Planken", "weathered_planks", 0.45, tint=F("#d0a070"), dunst_an=False)
    MAT["stahl"] = mat_stahl()
    MAT["stahlB"] = mat_stahl("StahlB", glut=True)
    MAT["stein"] = mat_stein()
    MAT["wasser"] = mat_wasser()
    MAT["balken"] = mat_holz("Balken", "#7a4a2a", 0.5)
    MAT["holz"] = mat_holz("Holz", "#8a5430", 1.0)
    MAT["holz_hell"] = mat_holz("HolzHell", "#c08a54", 1.0)
    MAT["ziegel"] = mat_ziegel()
    MAT["eisen"] = pbr("Eisen", F("#2a4a3e"), 0.45, 0.6)
    MAT["schwarz"] = pbr("Schwarzlack", F("#16161a"), 0.35, 0.3)
    MAT["gold"] = pbr("Gold", F("#e8b030"), 0.25, 1.0)
    MAT["messing"] = pbr("Messing", F("#d89a40"), 0.3, 1.0)
    MAT["glas"] = pbr("Glas", F("#bcd8f0"), 0.05, 0.0, alpha=0.25)
    MAT["fenster_warm"] = pbr("FensterWarm", F("#3a2a20"), 0.2, 0.0, emission=F("#ffb860"), estaerke=1.6)
    MAT["lampe"] = emission("Lampe", F("#ffd890"), 8.0)
    MAT["weiss"] = pbr("Weiss", F("#f0ece4"), 0.5)
    MAT["tuch"] = pbr("Tischtuch", F("#f4f0e8"), 0.8)
    MAT["papier"] = pbr("Papier", F("#efe6cc"), 0.85)
    MAT["tinte"] = pbr("Tinte", F("#1c1820"), 0.8)
    MAT["tee"] = pbr("Tee", F("#6a2e10"), 0.1)
    MAT["porzellan"] = pbr("Porzellan", F("#fbfaf6"), 0.15)
    MAT["teppich"] = mat_samt("#6a1420")
    MAT["samt"] = mat_samt("#8a1424")
    MAT["rauch"] = toon("Rauch", "#8a7a70")
    MAT["funke"] = emission("Funke", F("#ffb040"), 30.0)
    MAT["rot_lack"] = pbr("RotLack", F("#b82a20"), 0.35, 0.2)
    return MAT


# ================= Welt =================
def fbm(x, y, z=0.0, okt=4):
    return noise.fractal(Vector((x, y, z)), 1.0, 2.0, okt, noise_basis='PERLIN_ORIGINAL')


def canyonwand(name, y0, richtung, x0=-420, x1=620, z0=-32, z1=75, dx=2.5, dz=1.6, tiefe=7.0):
    """Senkrechte Felswand; richtung=+1: Wand steht bei y0 und weicht nach +y zurück."""
    nx = int((x1 - x0) / dx) + 1
    nz = int((z1 - z0) / dz) + 1
    verts = []
    for j in range(nz):
        z = z0 + j * dz
        for i in range(nx):
            x = x0 + i * dx
            # Felsrelief: grob + fein, Terrassen nach oben etwas zurückweichend
            d = tiefe * fbm(x * 0.012, z * 0.025, y0 * 0.1) + 1.8 * fbm(x * 0.06, z * 0.09, 3.3) + 0.6 * fbm(x * 0.25, z * 0.3, 7.1)
            d += max(0, z - 30) * 0.08 + max(0, -z) * 0.05
            # Fußzone etwas schräg (Schutt)
            if z < 3 and z > -1:
                d -= (3 - z) * 0.5
            verts.append((x, y0 + richtung * d, z))
    faces = []
    for j in range(nz - 1):
        for i in range(nx - 1):
            a = j * nx + i
            f = (a, a + 1, a + nx + 1, a + nx) if richtung > 0 else (a, a + nx, a + nx + 1, a + 1)
            faces.append(f)
    ob = obj_aus_daten(name, verts, faces, MAT["canyon"], glatt=True)
    return ob


def tafelberg(name, cx, cy, r, h, seg=40):
    """Ferner Tafelberg (Mesa) mit gestuften Flanken."""
    bm = bmesh.new()
    ringe = []
    stufen = [(1.0, 0), (0.92, h * 0.35), (0.78, h * 0.45), (0.74, h * 0.9), (0.68, h)]
    for (f, z) in stufen:
        ring = []
        for i in range(seg):
            a = 2 * math.pi * i / seg
            rr = r * f * (1 + 0.18 * fbm(math.cos(a) * 2 + cx * 0.01, math.sin(a) * 2, z * 0.01)) * (1.4 if abs(math.sin(a)) < 0.5 else 1.0)
            ring.append(bm.verts.new((cx + rr * math.cos(a) * 1.6, cy + rr * math.sin(a), z)))
        ringe.append(ring)
    for k in range(len(ringe) - 1):
        for i in range(seg):
            bm.faces.new((ringe[k][i], ringe[k][(i + 1) % seg], ringe[k + 1][(i + 1) % seg], ringe[k + 1][i]))
    bm.faces.new(ringe[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return obj_aus_bm(name, bm, MAT["canyon"])


def boden():
    """Canyonboden (Sand) mit Loch für die Schlucht, dazu Schluchtwände und Wasser."""
    s0, s1 = SCHLUCHT
    teile = [(X0 - 250, s0), (s1, X1 + 350)]
    for i, (a, b) in enumerate(teile):
        nx, ny = 60, 30
        verts, faces = [], []
        for j in range(ny + 1):
            y = WAND_L - 15 + (WAND_R - WAND_L + 30) * j / ny
            for k in range(nx + 1):
                x = a + (b - a) * k / nx
                z = 0.25 * fbm(x * 0.05, y * 0.05, 1.0) - 0.08
                # zum Fels hin leicht ansteigend (Schutt)
                dw = min(abs(y - WAND_L), abs(y - WAND_R))
                z += max(0, 6 - dw) * 0.18
                if abs(y - GLEIS_A_Y) < 3 or abs(y - GLEIS_B_Y) < 3:
                    z = min(z, -0.02)
                verts.append((x, y, z))
        for j in range(ny):
            for k in range(nx):
                q = j * (nx + 1) + k
                faces.append((q, q + 1, q + nx + 2, q + nx + 1))
        obj_aus_daten("Boden%d" % i, verts, faces, MAT["sand"], glatt=True)
    # Schluchtwände
    for xw, rich in ((s0, 1), (s1, -1)):
        verts, faces = [], []
        ny, nz = 50, 20
        for j in range(nz + 1):
            z = -30 * j / nz
            for k in range(ny + 1):
                y = WAND_L - 15 + (WAND_R - WAND_L + 30) * k / ny
                x = xw + rich * (1.5 * fbm(y * 0.1, z * 0.1, xw) + max(0, -z - 3) * 0.12)
                verts.append((x, y, z))
        for j in range(nz):
            for k in range(ny):
                q = j * (ny + 1) + k
                f = (q, q + 1, q + ny + 2, q + ny + 1)
                faces.append(f if rich < 0 else tuple(reversed(f)))
        obj_aus_daten("Schluchtwand%d" % (0 if rich > 0 else 1), verts, faces, MAT["canyon"], glatt=True)
    bm = bm_box(s1 - s0 + 20, WAND_R - WAND_L + 40, 0.1, ((s0 + s1) / 2, (WAND_L + WAND_R) / 2, -26))
    obj_aus_bm("Wasser", bm, MAT["wasser"])


def felsbrocken(anzahl=70):
    """Große Brocken am Wandfuß."""
    bm_all = bmesh.new()
    for i in range(anzahl):
        x = R.uniform(X0, X1 + 200)
        if SCHLUCHT[0] - 5 < x < SCHLUCHT[1] + 5:
            continue
        seite = R.choice((-1, 1))
        y = (WAND_L + R.uniform(1.5, 6)) if seite < 0 else (WAND_R - R.uniform(1.5, 6))
        r = R.uniform(0.6, 2.4)
        b = bm_ico(r, 2)
        for v in b.verts:
            v.co.x *= R.uniform(0.9, 1.4)
            v.co.z *= 0.7
            v.co += v.co.normalized() * 0.25 * r * fbm(v.co.x * 2 + i, v.co.y * 2, v.co.z * 2)
            v.co += Vector((x, y, r * 0.3))
        me = bpy.data.meshes.new("tmp")
        b.to_mesh(me)
        b.free()
        bm_all.from_mesh(me)
        bpy.data.meshes.remove(me)
    obj_aus_bm("Felsbrocken", bm_all, MAT["canyon"], glatt=True)


def kakteen(anzahl=26):
    m = pbr("Kaktus", F("#3a7a4a"), 0.6)
    bm_all = bmesh.new()
    for i in range(anzahl):
        x = R.uniform(X0, X1)
        if SCHLUCHT[0] - 4 < x < SCHLUCHT[1] + 4:
            continue
        y = R.choice((WAND_L + R.uniform(3, 8), WAND_R - R.uniform(3, 9), R.uniform(4, 9), R.uniform(19, 30)))
        h = R.uniform(1.2, 3.0)
        teile = [bm_zyl(0.16, 0.14, h, 12)]
        for v in teile[0].verts:
            v.co.z += h / 2
        for s in (-1, 1):
            if R.random() < 0.8:
                hz = R.uniform(0.4, 0.7) * h
                arm = bm_rohr([Vector((0, 0, hz)), Vector((s * 0.35, 0, hz)), Vector((s * 0.4, 0, hz + 0.6))], 0.1, 10)
                teile.append(arm)
        for b in teile:
            for v in b.verts:
                v.co += Vector((x, y, 0))
            me = bpy.data.meshes.new("tmp")
            b.to_mesh(me)
            b.free()
            bm_all.from_mesh(me)
            bpy.data.meshes.remove(me)
    obj_aus_bm("Kakteen", bm_all, m, glatt=True)


# ================= Gleise =================
def schotterbett(name, y, x0, x1):
    bm = bmesh.new()
    prof = [(-2.3, -0.02), (-1.6, BETT_H), (1.6, BETT_H), (2.3, -0.02)]
    bm = bm_profil_x(prof, x0, x1)
    bmesh.ops.translate(bm, vec=(0, y, 0), verts=bm.verts)
    return obj_aus_bm(name, bm, MAT["schotter"])


def steine(name, y, x0, x1, dichte=110, seed=1):
    """Echte Schottersteine als ein Mesh (Ikosaeder, verzerrt, gedreht), Farbe pro Stein."""
    rng = np.random.default_rng(seed)
    t = (1 + 5 ** 0.5) / 2
    iv = np.array([(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t),
                   (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)], float)
    iv /= np.linalg.norm(iv[0])
    jf = np.array([(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
                   (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)])
    n = int((x1 - x0) * 4.6 * dichte)
    xs = rng.uniform(x0, x1, n)
    ys = rng.uniform(-2.25, 2.25, n)
    ay = np.abs(ys)
    zs = np.where(ay < 1.6, BETT_H, BETT_H * (2.3 - ay) / 0.7) + rng.uniform(-0.03, 0.05, n)
    # in den Schwellenfächern etwas höher (Schotter bis knapp unter Schwellenoberkante)
    zs += np.where(ay < 1.35, rng.uniform(0.0, 0.07, n), 0)
    r = rng.uniform(0.035, 0.075, n)
    sc = np.stack([r * rng.uniform(0.8, 1.35, n), r * rng.uniform(0.7, 1.1, n), r * rng.uniform(0.45, 0.8, n)], 1)
    # zufällige Drehung
    q = rng.normal(size=(n, 4))
    q /= np.linalg.norm(q, axis=1, keepdims=True)
    w, x, yq, z = q.T
    Rm = np.stack([np.stack([1 - 2 * (yq * yq + z * z), 2 * (x * yq - z * w), 2 * (x * z + yq * w)], 1),
                   np.stack([2 * (x * yq + z * w), 1 - 2 * (x * x + z * z), 2 * (yq * z - x * w)], 1),
                   np.stack([2 * (x * z - yq * w), 2 * (yq * z + x * w), 1 - 2 * (x * x + yq * yq)], 1)], 1)
    jitter = 1 + rng.uniform(-0.18, 0.18, (n, 12, 1))
    v = iv[None, :, :] * jitter * sc[:, None, :]
    v = np.einsum('nij,nkj->nki', Rm, v)
    v += np.stack([xs, ys + y, zs], 1)[:, None, :]
    verts = v.reshape(-1, 3)
    faces = (jf[None, :, :] + (np.arange(n) * 12)[:, None, None]).reshape(-1, 3)
    pal = np.array([F(h)[:3] for h in ("#8a4a3a", "#a86a50", "#6a5a58", "#9a8a80", "#c89a78", "#5a3a34", "#b07858", "#7a6a68", "#d8b090", "#4a3a3a")])
    cols = pal[rng.integers(0, len(pal), n)] * rng.uniform(0.75, 1.15, (n, 1))
    cols = np.repeat(cols, 12, axis=0)
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(verts))
    me.vertices.foreach_set('co', verts.astype(np.float32).ravel())
    nl = len(faces) * 3
    me.loops.add(nl)
    me.loops.foreach_set('vertex_index', faces.astype(np.int32).ravel())
    me.polygons.add(len(faces))
    me.polygons.foreach_set('loop_start', np.arange(0, nl, 3, dtype=np.int32))
    me.update(calc_edges=True)
    me.polygons.foreach_set('use_smooth', np.ones(len(faces), bool))
    ca = me.color_attributes.new("farbe", 'FLOAT_COLOR', 'POINT')
    c4 = np.concatenate([cols, np.ones((len(cols), 1))], 1).astype(np.float32)
    ca.data.foreach_set('color', c4.ravel())
    ob = bpy.data.objects.new(name, me)
    coll().objects.link(ob)
    me.materials.append(MAT["stein"])
    return ob


def schwellen(name, y, x0, x1, abstand=0.66, einzeln=False):
    if einzeln:
        bm_all = bmesh.new()
        x = x0
        i = 0
        while x < x1:
            b = bm_box(0.26, 2.6, SCHW_H, (x, y + R.uniform(-0.03, 0.03), SCHW_Z + SCHW_H / 2))
            bmesh.ops.rotate(b, verts=b.verts, cent=(x, y, 0), matrix=Matrix.Rotation(R.uniform(-0.02, 0.02), 3, 'Z'))
            me = bpy.data.meshes.new("tmp")
            b.to_mesh(me)
            b.free()
            bm_all.from_mesh(me)
            bpy.data.meshes.remove(me)
            x += abstand
            i += 1
        ob = obj_aus_bm(name, bm_all, MAT["schwelle"])
        bevel(ob, 0.015, 2)
        return ob
    bm = bm_box(0.26, 2.6, SCHW_H, (0, 0, SCHW_Z + SCHW_H / 2))
    ob = obj_aus_bm(name, bm, MAT["schwelle"], loc=(x0, y, 0))
    bevel(ob, 0.015, 2)
    ar = ob.modifiers.new("Reihe", 'ARRAY')
    ar.use_relative_offset = False
    ar.use_constant_offset = True
    ar.constant_offset_displace = (abstand, 0, 0)
    ar.count = int((x1 - x0) / abstand)
    # Bevel vor Array
    return ob


def schienen_a():
    """Gleis A: Schienenstücke mit Lücken. Ein Stück als Mesh (beide Schienen + Laschen), per Array wiederholt.
    Die Länge der Stücke wird pro Bild angepasst (Hitze schließt die Lücke)."""
    kmin, kmax = int(X0 / TEIL), int(X1 / TEIL)
    bm = bmesh.new()
    for s in (-1, 1):
        b = bm_profil_x(PROFIL, -SEG / 2, SEG / 2, [(-SEG / 2) + SEG * i / 24 for i in range(25)])
        bmesh.ops.translate(b, vec=(0, s * SCHIENE_Y, 0), verts=b.verts)
        me = bpy.data.meshes.new("tmp")
        b.to_mesh(me)
        b.free()
        bm.from_mesh(me)
        bpy.data.meshes.remove(me)
    ob = obj_aus_bm("SchienenA", bm, MAT["stahl"], loc=((kmin + 0.5) * TEIL, GLEIS_A_Y, OK_SCHIENE))
    ar = ob.modifiers.new("Reihe", 'ARRAY')
    ar.use_relative_offset = False
    ar.use_constant_offset = True
    ar.constant_offset_displace = (TEIL, 0, 0)
    ar.count = kmax - kmin
    ob["x_orig"] = [v.co.x for v in ob.data.vertices]
    # Laschen (Verbindungsplatten) mit Bolzen an jedem Stoß – sitzen am Steg, überbrücken die Lücke nicht sichtbar oben
    bm = bmesh.new()
    for s in (-1, 1):
        for seite in (-1, 1):
            b = bm_box(0.5, 0.018, 0.07, (0, s * SCHIENE_Y + seite * 0.022, 0.075))
            me = bpy.data.meshes.new("tmp"); b.to_mesh(me); b.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
            for bx in (-0.17, -0.06, 0.06, 0.17):
                b = bm_zyl(0.014, 0.014, 0.05, 8, 'Y')
                bmesh.ops.translate(b, vec=(bx, s * SCHIENE_Y + seite * 0.04, 0.075), verts=b.verts)
                me = bpy.data.meshes.new("tmp"); b.to_mesh(me); b.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    lob = obj_aus_bm("LaschenA", bm, MAT["stahl"], loc=(kmin * TEIL + TEIL, GLEIS_A_Y, OK_SCHIENE))
    ar = lob.modifiers.new("Reihe", 'ARRAY')
    ar.use_relative_offset = False
    ar.use_constant_offset = True
    ar.constant_offset_displace = (TEIL, 0, 0)
    ar.count = kmax - kmin - 1
    return ob


def luecke_setzen(ob, luecke):
    """Schienenstück so lang machen, dass zwischen den Stücken 'luecke' frei bleibt."""
    L0 = TEIL - luecke
    xs = ob["x_orig"]
    co = []
    f = L0 / SEG
    for v, x in zip(ob.data.vertices, xs):
        v.co.x = x * f
    ob.data.update()


def schienen_b():
    """Gleis B: durchgehende Schiene ohne Lücke (fein unterteilt am Buckel, Formschlüssel 'Schlange')."""
    xs = []
    x = X0
    while x < X1:
        xs.append(x)
        x += 0.25 if BUCKEL[0] - 16 < x < BUCKEL[1] + 16 else 6.0
    xs.append(X1)
    bm = bmesh.new()
    for s in (-1, 1):
        b = bm_profil_x(PROFIL, X0, X1, xs)
        bmesh.ops.translate(b, vec=(0, s * SCHIENE_Y, 0), verts=b.verts)
        me = bpy.data.meshes.new("tmp"); b.to_mesh(me); b.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    ob = obj_aus_bm("SchienenB", bm, MAT["stahlB"], loc=(0, GLEIS_B_Y, OK_SCHIENE))
    schlange_formschluessel(ob, 0.0)
    return ob


def schlange(x):
    """Seitliche Auslenkung (y) und Hub (z) der verbogenen Schiene an Stelle x (Amplitude 1)."""
    a, b = BUCKEL
    if x <= a or x >= b:
        return 0.0, 0.0
    u = (x - a) / (b - a)
    fenster = math.sin(math.pi * u) ** 1.5
    return 1.15 * fenster * math.sin(2 * math.pi * 1.5 * u + 0.4), 0.12 * fenster * abs(math.sin(2 * math.pi * 1.5 * u + 0.4))


def schlange_formschluessel(ob, y_off):
    ob.shape_key_add(name="Basis")
    sk = ob.shape_key_add(name="Schlange")
    for i, v in enumerate(ob.data.vertices):
        x = v.co.x + ob.location.x
        dy, dz = schlange(x)
        sk.data[i].co = v.co + Vector((0, dy, dz))
    ob.data.shape_keys.key_blocks["Schlange"].slider_max = 1.0


def gleise():
    s0, s1 = SCHLUCHT
    for nm, y in (("A", GLEIS_A_Y), ("B", GLEIS_B_Y)):
        schotterbett("Bett%s_1" % nm, y, X0, s0 + 0.5)
        schotterbett("Bett%s_2" % nm, y, s1 - 0.5, X1)
    # Schwellen A (Array), B: Array außerhalb Buckel, im Buckel einzeln mit Formschlüssel
    schwellen("SchwellenA", GLEIS_A_Y, X0, X1)
    schwellen("SchwellenB1", GLEIS_B_Y, X0, BUCKEL[0] - 6)
    sb = schwellen("SchwellenBBuckel", GLEIS_B_Y, BUCKEL[0] - 6 + 0.33, BUCKEL[1] + 6, einzeln=True)
    sb.modifiers.clear()
    schlange_formschluessel(sb, 0)
    bevel(sb, 0.015, 2)
    schwellen("SchwellenB2", GLEIS_B_Y, BUCKEL[1] + 6 + 0.33, X1)
    a = schienen_a()
    b = schienen_b()
    # echte Steine nur dort, wo die Kamera nah am Gleis ist
    steine("SteineA1", GLEIS_A_Y, -14, 44, 105, seed=3)
    steine("SteineA2", GLEIS_A_Y, 196, 222, 80, seed=4)
    steine("SteineB", GLEIS_B_Y, 22, 84, 90, seed=5)
    return a, b


def bruecke():
    """Holzbock-Brücke über die Schlucht für beide Gleise."""
    s0, s1 = SCHLUCHT
    bm_all = bmesh.new()
    def add(b):
        me = bpy.data.meshes.new("tmp"); b.to_mesh(me); b.free(); bm_all.from_mesh(me); bpy.data.meshes.remove(me)
    for yc in (GLEIS_A_Y, GLEIS_B_Y):
        # Längsträger unter den Schwellen
        for s in (-1.1, 1.1):
            add(bm_box(s1 - s0 + 2, 0.35, 0.4, ((s0 + s1) / 2, yc + s, SCHW_Z - 0.2)))
        x = s0 + 2.5
        while x < s1 - 1:
            for s in (-1, 1):
                pts = [Vector((x, yc + s * 1.0, SCHW_Z - 0.4)), Vector((x, yc + s * 3.2, -27))]
                add(bm_rohr(pts, 0.16, 8))
            for zz in range(-24, 0, 6):
                w = 1.0 + (2.2 * (-zz) / 27)
                add(bm_box(0.25, 2 * w + 0.5, 0.25, (x, yc, zz)))
            # Andreaskreuze zwischen den Pfosten (quer)
            for zz in range(-24, -2, 6):
                w0 = 1.0 + 2.2 * (-zz) / 27
                w1 = 1.0 + 2.2 * (-(zz + 6)) / 27
                add(bm_rohr([Vector((x, yc - w0, zz)), Vector((x, yc + w1, zz + 6))], 0.09, 6))
                add(bm_rohr([Vector((x, yc + w0, zz)), Vector((x, yc - w1, zz + 6))], 0.09, 6))
            x += 5.0
        # Längs-Verstrebungen
        for zz in range(-24, 0, 6):
            w = 1.0 + 2.2 * (-zz) / 27
            for s in (-1, 1):
                add(bm_box(s1 - s0 - 3, 0.2, 0.22, ((s0 + s1) / 2, yc + s * w, zz + 1.5)))
        # Geländer
        for s in (-1, 1):
            add(bm_box(s1 - s0, 0.08, 0.08, ((s0 + s1) / 2, yc + s * 1.75, SCHW_Z + 1.0)))
            xx = s0
            while xx <= s1:
                add(bm_box(0.08, 0.08, 1.0, (xx, yc + s * 1.75, SCHW_Z + 0.5)))
                xx += 2.5
    ob = obj_aus_bm("Bruecke", bm_all, MAT["balken"])
    return ob


# ================= Züge =================
def _teil(bm_all, b, mat_i):
    for f in b.faces:
        f.material_index = mat_i
    me = bpy.data.meshes.new("tmp")
    b.to_mesh(me)
    b.free()
    bm_all.from_mesh(me)
    bpy.data.meshes.remove(me)


class Zug:
    """Dampflok + Tender + Wagen. Nullpunkt = Vorderkante der Lok auf Schienenoberkante, fährt in +x."""

    def __init__(self, name, kessel="#24323c", akzent="#c8283a", wagen="#2a6a4a", dach="#3a2a24", gold="#e8b030", schrift="WÜSTEN-BAHN", wagen_n=2, y=0.0):
        self.name = name
        self.root = leer(name)
        self.y = y
        mk = pbr(name + "Kessel", F(kessel), 0.35, 0.35)
        ma = pbr(name + "Akzent", F(akzent), 0.4, 0.2)
        mw = pbr(name + "Wagen", F(wagen), 0.45, 0.1)
        md = pbr(name + "Dach", F(dach), 0.6, 0.1)
        mg = MAT["gold"] if gold == "#e8b030" else pbr(name + "Gold", F(gold), 0.25, 1.0)
        ms = MAT["schwarz"]
        mf = MAT["fenster_warm"]
        self.mats = [mk, ma, mw, md, mg, ms, mf]
        # ---- Lok ----
        self.lok = leer(name + "Lok", self.root)
        bm = bmesh.new()
        kz = 2.05
        b = bm_zyl(0.92, 0.92, 4.6, 32, 'X'); bmesh.ops.translate(b, vec=(-3.0, 0, kz), verts=b.verts); _teil(bm, b, 0)
        b = bm_zyl(0.98, 0.98, 1.1, 32, 'X'); bmesh.ops.translate(b, vec=(-0.85, 0, kz), verts=b.verts); _teil(bm, b, 5)
        b = bm_zyl(0.7, 0.7, 0.08, 32, 'X'); bmesh.ops.translate(b, vec=(-0.27, 0, kz), verts=b.verts); _teil(bm, b, 5)
        for xr in (-1.45, -3.0, -4.5):   # Kesselringe gold
            b = bm_zyl(0.95, 0.95, 0.08, 32, 'X'); bmesh.ops.translate(b, vec=(xr, 0, kz), verts=b.verts); _teil(bm, b, 4)
        # Schornstein (Trichter)
        b = bm_lathe([(0.26, 0), (0.24, 0.55), (0.32, 0.85), (0.5, 1.25), (0.5, 1.38), (0.0, 1.38)], 28)
        bmesh.ops.translate(b, vec=(-0.9, 0, kz + 0.7), verts=b.verts); _teil(bm, b, 5)
        # Dome
        b = bm_kugel(0.42, 24, 12, 1, 1, 1.1)
        for v in b.verts:
            v.co.z = max(v.co.z, 0)
        bmesh.ops.translate(b, vec=(-2.6, 0, kz + 0.75), verts=b.verts); _teil(bm, b, 4)
        b = bm_kugel(0.3, 24, 12, 1, 1, 1.0)
        for v in b.verts:
            v.co.z = max(v.co.z, 0)
        bmesh.ops.translate(b, vec=(-4.0, 0, kz + 0.8), verts=b.verts); _teil(bm, b, 4)
        # Rahmen + Pufferbohle
        b = bm_box(7.4, 1.9, 0.35, (-3.7, 0, 1.05)); _teil(bm, b, 1)
        b = bm_box(0.25, 2.5, 0.5, (-0.05, 0, 1.0)); _teil(bm, b, 1)
        # Schienenräumer (Kuhfänger)
        b = bmesh.new()
        p = [b.verts.new(v) for v in [(0.05, -1.1, 0.75), (0.05, 1.1, 0.75), (0.05, 1.1, 0.28), (0.05, -1.1, 0.28), (1.0, 0, 0.12), (0.2, 0, 0.75)]]
        b.faces.new((p[0], p[3], p[4])); b.faces.new((p[2], p[1], p[4])); b.faces.new((p[3], p[2], p[4])); b.faces.new((p[0], p[4], p[1]))
        _teil(bm, b, 1)
        for yy in (-0.7, -0.35, 0, 0.35, 0.7):
            b = bm_rohr([Vector((0.06, yy * 1.4, 0.74)), Vector((0.9, yy * 0.2, 0.16))], 0.035, 6); _teil(bm, b, 5)
        # Laterne
        b = bm_box(0.5, 0.5, 0.55, (-0.25, 0, kz + 1.25)); _teil(bm, b, 5)
        b = bm_zyl(0.2, 0.2, 0.1, 24, 'X'); bmesh.ops.translate(b, vec=(0.03, 0, kz + 1.25), verts=b.verts); _teil(bm, b, 6)
        # Führerhaus
        b = bm_box(2.3, 2.5, 2.3, (-6.45, 0, 2.45)); _teil(bm, b, 1)
        b = bm_box(2.8, 2.9, 0.18, (-6.45, 0, 3.7)); _teil(bm, b, 3)
        for s in (-1, 1):
            b = bm_box(0.9, 0.03, 0.8, (-6.2, s * 1.26, 2.95)); _teil(bm, b, 5)
        # Räder werden einzeln gedreht (eigene Objekte)
        lok = obj_aus_bm(name + "LokKoerper", bm, self.mats, parent=self.lok)
        bevel(lok, 0.025, 2, 50)
        lob = self.lok
        self.raeder = []
        mrad = ma
        for xr, rr in ((-2.0, 0.78), (-3.75, 0.78), (-5.5, 0.78), (-0.6, 0.45)):
            for s in (-1, 1):
                rb = bmesh.new()
                b = bm_zyl(rr, rr, 0.14, 32, 'Y'); _teil(rb, b, 0)
                b = bm_torus(rr, 0.05, 32, 8, 'Y'); _teil(rb, b, 1)
                for k in range(8 if rr > 0.6 else 6):
                    a = 2 * math.pi * k / (8 if rr > 0.6 else 6)
                    b = bm_box(0.06, 0.03, rr * 1.8, (0, s * 0.08, 0))
                    bmesh.ops.rotate(b, verts=b.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(a, 3, 'Y'))
                    _teil(rb, b, 1)
                b = bm_zyl(0.12, 0.12, 0.2, 16, 'Y'); _teil(rb, b, 2)
                ro = obj_aus_bm(name + "Rad", rb, [mrad, ms, mg], parent=lob, loc=(xr, s * 0.82, rr))
                self.raeder.append((ro, rr))
        # Kuppelstange (seitlich), bewegt sich mit Kurbel
        self.stangen = []
        for s in (-1, 1):
            b = bm_box(3.9, 0.06, 0.14)
            so = obj_aus_bm(name + "Stange", b, mg, parent=lob, loc=(-3.75, s * 0.95, 0.78))
            self.stangen.append(so)
        # ---- Tender ----
        self.tender = leer(name + "Tender", self.root, loc=(-8.0, 0, 0))
        bm = bmesh.new()
        b = bm_box(3.6, 2.5, 1.7, (-1.9, 0, 1.95)); _teil(bm, b, 1)
        b = bm_box(3.3, 2.2, 0.4, (-1.9, 0, 2.95)); _teil(bm, b, 5)
        b = bm_box(3.8, 2.0, 0.3, (-1.9, 0, 1.0)); _teil(bm, b, 5)
        b = bm_box(3.62, 2.52, 0.12, (-1.9, 0, 2.4)); _teil(bm, b, 4)
        to = obj_aus_bm(name + "TenderK", bm, self.mats, parent=self.tender)
        bevel(to, 0.03, 2, 50)
        for xr in (-0.9, -2.9):
            for s in (-1, 1):
                b = bm_zyl(0.45, 0.45, 0.12, 24, 'Y')
                ro = obj_aus_bm(name + "TRad", b, ms, parent=self.tender, loc=(xr, s * 0.82, 0.45))
                self.raeder.append((ro, 0.45))
        # ---- Wagen ----
        self.wagen = []
        for w in range(wagen_n):
            wg = leer(name + "Wagen%d" % w, self.root, loc=(-12.6 - w * 13.0, 0, 0))
            bm = bmesh.new()
            b = bm_box(11.6, 2.7, 2.3, (-5.8, 0, 2.35)); _teil(bm, b, 2)
            # Dach gewölbt
            b = bm_zyl(1.5, 1.5, 11.9, 24, 'X')
            for v in b.verts:
                v.co.z = max(v.co.z * 0.32, 0.0)
                v.co.y *= 0.98
            bmesh.ops.translate(b, vec=(-5.8, 0, 3.48), verts=b.verts); _teil(bm, b, 3)
            b = bm_box(11.7, 2.75, 0.14, (-5.8, 0, 2.05)); _teil(bm, b, 4)    # Zierleiste
            b = bm_box(11.0, 2.2, 0.32, (-5.8, 0, 1.08)); _teil(bm, b, 5)     # Rahmen
            for k in range(6):
                for s in (-1, 1):
                    b = bm_box(0.95, 0.04, 0.85, (-1.3 - k * 1.8, s * 1.36, 2.75)); _teil(bm, b, 6)
            # Plattformen mit Geländer
            for xe in (0.3, -11.9):
                b = bm_box(0.8, 2.4, 0.12, (xe, 0, 1.25)); _teil(bm, b, 5)
            wo = obj_aus_bm(name + "WagenK%d" % w, bm, self.mats, parent=wg)
            bevel(wo, 0.03, 2, 50)
            if schrift:
                for s in (-1, 1):
                    t = text(name + "Schrift%d" % w, schrift, 0.32, mg, parent=wg, loc=(-5.8, s * 1.38, 3.32), rot=(math.pi / 2, 0, 0 if s < 0 else math.pi), serif=True)
            for xr in (-1.2, -2.6, -9.0, -10.4):
                for s in (-1, 1):
                    b = bm_zyl(0.42, 0.42, 0.12, 24, 'Y')
                    ro = obj_aus_bm(name + "WRad", b, ms, parent=wg, loc=(xr, s * 0.82, 0.42))
                    self.raeder.append((ro, 0.42))
            self.wagen.append(wg)
        # Schornstein-Position (lokal zur Lok)
        self.schlot = Vector((-0.9, 0, kz + 2.1))
        self.lampe_licht = bpy.data.lights.new(name + "Lampe", 'SPOT')
        self.lampe_licht.energy = 0
        self.lampe_licht.color = (1.0, 0.85, 0.6)
        lo = bpy.data.objects.new(name + "LampeL", self.lampe_licht)
        coll().objects.link(lo)
        lo.parent = self.lok
        lo.location = (0.2, 0, kz + 1.25)
        lo.rotation_euler = (0, math.radians(90), 0)
        self.rauch = Rauch(name, 22)

    def setze(self, x, t, y=None, hubs=None, sichtbar=True, rauch=1.0, gleis_z=OK, richtung=1, xfun=None):
        """x = Lage der Lokspitze entlang des Gleises; richtung -1 = fährt nach -x. xfun(t) für den Rauchverlauf."""
        self.root.hide_render = not sichtbar
        for o in self.root.children_recursive:
            o.hide_render = not sichtbar
        if not sichtbar:
            self.rauch.setze(t, None, 0)
            return
        yy = self.y if y is None else y
        self.root.location = (x, yy, gleis_z)
        self.root.rotation_euler = (0, 0, 0 if richtung > 0 else math.pi)
        for ro, rr in self.raeder:
            ro.rotation_euler = (0, richtung * x / rr, 0)
        a = richtung * x / 0.78
        for i, so in enumerate(self.stangen):
            so.location.x = -3.75 + 0.28 * math.cos(a)
            so.location.z = 0.78 + 0.28 * math.sin(a)
        hubs = hubs or {}
        self.lok.location.z = hubs.get("lok", 0)
        self.lok.rotation_euler.y = hubs.get("lok_neig", 0)
        self.tender.location.z = hubs.get("tender", 0)
        for i, w in enumerate(self.wagen):
            w.location.z = hubs.get("w%d" % i, 0)
            w.rotation_euler.y = hubs.get("wn%d" % i, 0)
        sx, sz = self.schlot.x, self.schlot.z
        if xfun:
            self.rauch.verlauf = lambda te: Vector((xfun(te) + richtung * sx, yy, gleis_z + sz))
        else:
            self.rauch.verlauf = None
        self.rauch.setze(t, Vector((x + richtung * sx, yy, gleis_z + sz + self.lok.location.z)), rauch)


class Rauch:
    """Comic-Rauchwolken aus dem Schornstein (Kugeln, wachsen und steigen), deterministisch aus der Zeit."""

    def __init__(self, name, n=22):
        self.puffs = []
        basis = bm_ico(1.0, 3)
        for v in basis.verts:
            v.co *= 1 + 0.16 * fbm(v.co.x * 1.7, v.co.y * 1.7, v.co.z * 1.7)
        me = bpy.data.meshes.new(name + "Rauch")
        basis.to_mesh(me)
        basis.free()
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
        me.materials.append(MAT["rauch"])
        for i in range(n):
            o = bpy.data.objects.new(name + "Puff%d" % i, me)
            coll().objects.link(o)
            o.hide_render = True
            umriss(o, 0.03)
            self.puffs.append(o)
        self.hist = []   # (t, pos) Verlauf des Schornsteins
        self.dt = 0.22

    def setze(self, t, pos, staerke=1.0):
        if pos is None or staerke <= 0:
            for o in self.puffs:
                o.hide_render = True
            return
        n = len(self.puffs)
        k0 = math.floor(t / self.dt)
        for i, o in enumerate(self.puffs):
            k = k0 - i
            te = k * self.dt
            alter = t - te
            leben = n * self.dt
            if alter < 0 or alter > leben:
                o.hide_render = True
                continue
            o.hide_render = False
            # Rauch bleibt in der Luft zurück (Weltposition beim Ausstoß), steigt und treibt
            p0 = self.pos_bei(te, pos, t)
            rnd = math.sin(k * 12.9898) * 43758.5453
            rnd = rnd - math.floor(rnd)
            o.location = p0 + Vector((-0.6 * alter + (rnd - 0.5) * 0.8 * alter, (rnd - 0.5) * 0.6 * alter, 1.9 * alter ** 0.8))
            s = (0.35 + 0.75 * alter ** 0.6) * staerke * (0.8 + 0.4 * rnd)
            if alter > leben * 0.75:
                s *= max(0.0, 1 - (alter - leben * 0.75) / (leben * 0.25))
            o.scale = (s, s, s * 0.9)

    def pos_bei(self, te, pos_jetzt, t_jetzt):
        # Position des Schornsteins zur Zeit te: aus aufgezeichnetem Verlauf (vom Film gesetzt), sonst jetzt
        if self.verlauf:
            return self.verlauf(te)
        return pos_jetzt.copy()

    verlauf = None


# ================= Dinge =================
def schild(texte, pos, rot_z=0.0, breite=6.4, hoehe=2.6, farbe="#4a1a6a", schrift="#ffd23a"):
    g = leer("Schild", loc=pos, rot=(0, 0, rot_z))
    mf = pbr("SchildFarbe", F(farbe), 0.5)
    mrahmen = MAT["gold"]
    b = bm_box(breite, 0.12, hoehe)
    tafel = obj_aus_bm("SchildTafel", b, mf, parent=g, loc=(0, 0, 2.2 + hoehe / 2))
    bevel(tafel, 0.03)
    b = bm_box(breite + 0.3, 0.1, hoehe + 0.3)
    obj_aus_bm("SchildRahmen", b, mrahmen, parent=g, loc=(0, 0.03, 2.2 + hoehe / 2))
    for s in (-1, 1):
        b = bm_box(0.22, 0.22, 2.4 + hoehe)
        p = obj_aus_bm("SchildPfosten", b, MAT["balken"], parent=g, loc=(s * (breite / 2 - 0.5), 0.15, (2.4 + hoehe) / 2))
    ms = pbr("SchildSchrift", F(schrift), 0.3, 0.6)
    n = len(texte)
    for i, tx in enumerate(texte):
        gr = 0.62 if i == 0 else 0.5
        text("SchildText%d" % i, tx, gr, ms, parent=g, loc=(0, -0.08, 2.2 + hoehe * (0.68 - i * 0.38)), rot=(math.pi / 2, 0, 0), tiefe=0.02)
    return g


class Thermometer:
    def __init__(self, pos, rot_z=0.0):
        self.g = leer("Thermometer", loc=pos, rot=(0, 0, rot_z))
        b = bm_box(0.9, 0.1, 2.6)
        brett = obj_aus_bm("ThermoBrett", b, MAT["holz_hell"], parent=self.g, loc=(0, 0, 2.3))
        bevel(brett, 0.03)
        b = bm_box(0.16, 0.16, 2.2)
        obj_aus_bm("ThermoPfosten", b, MAT["balken"], parent=self.g, loc=(0, 0.12, 1.1))
        # Glasrohr + Kugel
        b = bm_zyl(0.07, 0.07, 1.9, 20)
        obj_aus_bm("ThermoRohr", b, MAT["glas"], parent=self.g, loc=(-0.12, -0.1, 2.4))
        mr = pbr("ThermoRot", F("#e01818"), 0.2, 0.0, emission=F("#ff2010"), estaerke=0.4)
        b = bm_kugel(0.14, 20, 12)
        obj_aus_bm("ThermoKugel", b, mr, parent=self.g, loc=(-0.12, -0.1, 1.38))
        b = bm_zyl(0.045, 0.045, 1.0, 16)
        for v in b.verts:
            v.co.z += 0.5
        self.saeule = obj_aus_bm("ThermoSaeule", b, mr, parent=self.g, loc=(-0.12, -0.1, 1.42))
        for k in range(10):
            b = bm_box(0.12 if k % 2 == 0 else 0.07, 0.01, 0.015)
            obj_aus_bm("ThermoStrich", b, MAT["tinte"], parent=self.g, loc=(0.02, -0.06, 1.6 + k * 0.17))
        self.zahl = text("ThermoZahl", "24°", 0.26, MAT["tinte"], parent=self.g, loc=(0.24, -0.07, 3.35), rot=(math.pi / 2, 0, 0))
        text("ThermoC", "°C", 0.16, MAT["tinte"], parent=self.g, loc=(0.25, -0.07, 1.55), rot=(math.pi / 2, 0, 0))

    def setze(self, grad):
        u = (grad - 10) / 45
        self.saeule.scale = (1, 1, max(0.02, 1.7 * u))
        self.zahl.data.body = "%d°" % round(grad)


class Saege:
    def __init__(self):
        self.g = leer("Saege")
        mb = pbr("Saegeblatt", F("#e8ecf2"), 0.25, 0.9)
        b = bmesh.new()
        # Bügelsäge: Blatt + Bügel
        bl = bm_box(0.5, 0.004, 0.05, (0.25, 0, 0))
        _teil(b, bl, 0)
        bg = bm_rohr([Vector((0, 0, 0)), Vector((0, 0, 0.17)), Vector((0.5, 0, 0.17)), Vector((0.5, 0, 0))], 0.01, 6)
        _teil(b, bg, 1)
        gr = bm_box(0.13, 0.045, 0.06, (-0.07, 0, 0.0))
        _teil(b, gr, 2)
        self.ob = obj_aus_bm("SaegeK", b, [mb, MAT["schwarz"], MAT["rot_lack"]], parent=self.g)
        self.ob.scale = (1.5, 1.5, 1.5)


def tasse(name, parent=None, loc=(0, 0, 0)):
    g = leer(name, parent, loc)
    b = bm_lathe([(0.0, 0.0), (0.033, 0.0), (0.04, 0.01), (0.048, 0.07), (0.05, 0.075), (0.046, 0.075), (0.044, 0.07), (0.036, 0.012), (0.0, 0.012)], 32)
    obj_aus_bm(name + "K", b, MAT["porzellan"], glatt=True, parent=g)
    b = bm_torus(0.022, 0.006, 16, 8, 'Y')
    obj_aus_bm(name + "Henkel", b, MAT["porzellan"], glatt=True, parent=g, loc=(0.055, 0, 0.042))
    b = bm_zyl(0.043, 0.043, 0.004, 32)
    tee = obj_aus_bm(name + "Tee", b, MAT["tee"], parent=g, loc=(0, 0, 0.06))
    b = bm_lathe([(0.0, -0.012), (0.08, -0.008), (0.085, -0.002), (0.0, -0.004)], 32)
    unt = obj_aus_bm(name + "Unter", b, MAT["porzellan"], glatt=True, parent=parent, loc=Vector(loc))
    for k in range(2):
        b = bm_torus(0.042 if k == 0 else 0.08, 0.0025, 32, 6)
        obj_aus_bm(name + "Goldrand", b, MAT["gold"], parent=g if k == 0 else unt, loc=(0, 0, 0.075) if k == 0 else (0, 0, -0.003))
    return g, tee, unt


def zeitung():
    """Zeitung (Papier + Schrift + Zeichnung) – eigene Gestaltung."""
    g = leer("Zeitung")
    b = bm_box(0.62, 0.006, 0.82)
    obj_aus_bm("ZeitungBlatt", b, MAT["papier"], parent=g)
    mt = MAT["tinte"]
    text("ZKopf", "Wüsten-Kurier", 0.075, mt, parent=g, loc=(0, -0.006, 0.34), rot=(math.pi / 2, 0, 0), serif=True)
    b = bm_box(0.56, 0.002, 0.006)
    obj_aus_bm("ZLinie", b, mt, parent=g, loc=(0, -0.005, 0.3))
    text("ZTitel1", "DIE KLACK-", 0.085, mt, parent=g, loc=(0, -0.006, 0.23), rot=(math.pi / 2, 0, 0))
    text("ZTitel2", "KLACK-LINIE!", 0.085, mt, parent=g, loc=(0, -0.006, 0.13), rot=(math.pi / 2, 0, 0))
    # Bild: Zug mit Lücken
    b = bm_box(0.5, 0.002, 0.26)
    obj_aus_bm("ZBildGrund", b, pbr("ZBild", F("#d8ccb0"), 0.9), parent=g, loc=(0, -0.005, -0.1))
    bm = bmesh.new()
    for k in range(4):
        _teil(bm, bm_box(0.105, 0.002, 0.008, (-0.18 + k * 0.12, 0, -0.19)), 0)
    _teil(bm, bm_box(0.2, 0.002, 0.07, (0.02, 0, -0.14)), 0)
    _teil(bm, bm_box(0.08, 0.002, 0.09, (-0.12, 0, -0.13)), 0)
    _teil(bm, bm_box(0.03, 0.002, 0.05, (0.09, 0, -0.08)), 0)
    for xr in (-0.1, 0.0, 0.08):
        _teil(bm, bm_zyl(0.025, 0.025, 0.003, 12, 'Y'), 0)
        for v in bm.verts[-26:]:
            v.co += Vector((xr, 0, -0.175))
    obj_aus_bm("ZZeichnung", bm, mt, parent=g, loc=(0, -0.007, 0))
    text("ZKlack1", "KLACK!", 0.04, mt, parent=g, loc=(-0.15, -0.007, -0.03), rot=(math.pi / 2, 0, 0))
    text("ZKlack2", "KLACK!", 0.04, mt, parent=g, loc=(0.16, -0.007, -0.06), rot=(math.pi / 2, 0, 0))
    for k in range(5):
        b = bm_box(0.24, 0.002, 0.008)
        obj_aus_bm("ZSpalte", b, pbr("ZGrau", F("#7a7060"), 0.9), parent=g, loc=(-0.13, -0.005, -0.27 - k * 0.025))
        b = bm_box(0.24, 0.002, 0.008)
        obj_aus_bm("ZSpalte", b, MAT["papier"].copy() if False else pbr("ZGrau2", F("#7a7060"), 0.9), parent=g, loc=(0.14, -0.005, -0.27 - k * 0.025))
    return g


# ================= Bahnhof =================
BAHNHOF = Vector((0, -600, 0))


def bahnhof():
    """Bahnhofshalle: Bahnsteig aus Holz, gusseiserne Säulen, Glasdach, Ziegel-Rückwand mit Bogenfenstern, Uhr, Bänke, Lampen."""
    o = BAHNHOF
    g = leer("Bahnhof", loc=o)
    # Boden und Gleis vor dem Bahnsteig
    b = bm_box(120, 60, 0.2, (0, 0, -0.1))
    obj_aus_bm("BhfBoden", b, MAT["schotter"], parent=g)
    b = bm_box(60, 7, 1.1, (0, -3.5, 0.55))
    st = obj_aus_bm("Bahnsteig", b, MAT["planken"], parent=g)
    b = bm_box(60, 0.3, 0.15, (0, -0.1, 1.12))
    obj_aus_bm("Bahnsteigkante", b, pbr("Kante", F("#e8e0c8"), 0.6), parent=g)
    # Schwellen und Schienen vor dem Bahnsteig (y=+2.5)
    yb = 2.6
    x = -30
    bm = bmesh.new()
    while x < 30:
        _teil(bm, bm_box(0.26, 2.6, SCHW_H, (x, yb, SCHW_Z + SCHW_H / 2)), 0)
        x += 0.66
    obj_aus_bm("BhfSchwellen", bm, MAT["schwelle"], parent=g)
    bm = bmesh.new()
    for s in (-1, 1):
        b = bm_profil_x(PROFIL, -30, 30)
        bmesh.ops.translate(b, vec=(0, yb + s * SCHIENE_Y, OK_SCHIENE), verts=b.verts)
        _teil(bm, b, 0)
    obj_aus_bm("BhfSchienen", bm, MAT["stahl"], parent=g)
    b = bm_box(60, 4.4, BETT_H, (0, yb, BETT_H / 2))
    obj_aus_bm("BhfBett", b, MAT["schotter"], parent=g)
    # Rückwand Ziegel mit Bogenfenstern (Rahmen + warmes Glas)
    b = bm_box(60, 0.6, 12, (0, -7.3, 6))
    obj_aus_bm("BhfWand", b, MAT["ziegel"], parent=g)
    for i in range(-5, 6):
        xf = i * 5.0
        bm = bmesh.new()
        _teil(bm, bm_box(2.2, 0.1, 3.0, (0, 0, 0)), 0)
        hb = bm_zyl(1.1, 1.1, 0.1, 24, 'Y')
        for v in hb.verts:
            v.co.z = max(v.co.z, 0)
        bmesh.ops.translate(hb, vec=(0, 0, 1.5), verts=hb.verts)
        _teil(bm, hb, 0)
        obj_aus_bm("BhfFenster", bm, MAT["fenster_warm"], parent=g, loc=(xf, -6.98, 4.6))
        bm = bmesh.new()
        _teil(bm, bm_box(2.5, 0.16, 0.18, (0, 0, -1.55)), 0)
        _teil(bm, bm_box(0.12, 0.14, 3.0, (0, 0, 0)), 0)
        _teil(bm, bm_box(2.2, 0.14, 0.1, (0, 0, 0.4)), 0)
        _teil(bm, bm_box(0.12, 0.14, 1.0, (0, 0, 2.0)), 0)
        for ang in (-0.8, 0.8):
            b2 = bm_box(0.1, 0.14, 1.1, (0, 0, 0.55))
            bmesh.ops.rotate(b2, verts=b2.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(ang, 3, 'Y'))
            bmesh.ops.translate(b2, vec=(0, 0, 1.5), verts=b2.verts)
            _teil(bm, b2, 0)
        ob = obj_aus_bm("BhfFensterRahmen", bm, MAT["weiss"], parent=g, loc=(xf, -6.93, 4.6))
    # Säulen + Bögen + Glasdach
    for i in range(-5, 6):
        xs = i * 5.0
        for ys in (-5.6, -0.9):
            b = bm_zyl(0.13, 0.13, 6.5, 16)
            obj_aus_bm("BhfSaeule", b, MAT["eisen"], parent=g, loc=(xs, ys, 1.1 + 3.25))
            b = bm_zyl(0.25, 0.2, 0.35, 16)
            obj_aus_bm("BhfSaeuleFuss", b, MAT["eisen"], parent=g, loc=(xs, ys, 1.28))
            b = bm_zyl(0.15, 0.3, 0.3, 16)
            obj_aus_bm("BhfKapitell", b, MAT["eisen"], parent=g, loc=(xs, ys, 7.5))
        # Bogen über die Halle (quer)
        pts = [Vector((xs, -7.0 + 12.0 * k / 16, 7.6 + 3.4 * math.sin(math.pi * k / 16))) for k in range(17)]
        obj_aus_bm("BhfBogen", bm_rohr(pts, 0.1, 8), MAT["eisen"], parent=g)
    # Glasdach als gewölbte Fläche mit Sprossen
    verts, faces = [], []
    for k in range(17):
        yy = -7.0 + 12.0 * k / 16
        zz = 7.65 + 3.4 * math.sin(math.pi * k / 16)
        verts += [(-27.5, yy, zz), (27.5, yy, zz)]
    for k in range(16):
        faces.append((2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2))
    obj_aus_daten("BhfGlasdach", verts, faces, MAT["glas"], parent=g)
    for k in range(0, 17, 2):
        yy = -7.0 + 12.0 * k / 16
        zz = 7.62 + 3.4 * math.sin(math.pi * k / 16)
        b = bm_box(55, 0.05, 0.05, (0, yy, zz))
        obj_aus_bm("BhfSprosse", b, MAT["eisen"], parent=g)
    # Uhr
    b = bm_zyl(0.75, 0.75, 0.12, 40, 'Y')
    obj_aus_bm("BhfUhr", b, MAT["weiss"], parent=g, loc=(2.5, -6.85, 8.6))
    b = bm_torus(0.75, 0.06, 40, 8, 'Y')
    obj_aus_bm("BhfUhrRand", b, MAT["messing"], parent=g, loc=(2.5, -6.8, 8.6))
    for k in range(12):
        a = 2 * math.pi * k / 12
        b = bm_box(0.04, 0.02, 0.12)
        obj_aus_bm("BhfUhrStrich", b, MAT["tinte"], parent=g, loc=(2.5 + 0.62 * math.sin(a), -6.77, 8.6 + 0.62 * math.cos(a)), rot=(0, a, 0))
    b = bm_box(0.04, 0.02, 0.45, (0, 0, 0.2))
    obj_aus_bm("BhfZeiger", b, MAT["tinte"], parent=g, loc=(2.5, -6.75, 8.6), rot=(0, 0.3, 0))
    b = bm_box(0.05, 0.02, 0.32, (0, 0, 0.15))
    obj_aus_bm("BhfZeiger2", b, MAT["tinte"], parent=g, loc=(2.5, -6.74, 8.6), rot=(0, 2.1, 0))
    # Schild „WÜSTENSTADT“
    b = bm_box(5.0, 0.1, 0.8)
    obj_aus_bm("BhfNamensschild", b, pbr("Schildblau", F("#1a3a6a"), 0.5), parent=g, loc=(-6, -6.9, 7.4))
    text("BhfName", "WÜSTENSTADT", 0.5, MAT["weiss"], parent=g, loc=(-6, -6.84, 7.4), rot=(math.pi / 2, 0, 0), serif=True)
    # Bänke, Lampen, Koffer
    for xb in (-11, 7, 14):
        bm = bmesh.new()
        for k in range(3):
            _teil(bm, bm_box(1.8, 0.1, 0.04, (0, -0.15 * k, 0.48)), 0)
            _teil(bm, bm_box(1.8, 0.04, 0.1, (0, 0.05, 0.62 + 0.14 * k)), 0)
        for s in (-0.8, 0.8):
            _teil(bm, bm_box(0.06, 0.4, 0.5, (s, -0.15, 0.25)), 1)
        obj_aus_bm("BhfBank", bm, [MAT["holz_hell"], MAT["eisen"]], parent=g, loc=(xb, -6.4, 1.1), rot=(0, 0, math.pi))
    for xl in (-15, -5, 5, 15):
        b = bm_zyl(0.06, 0.06, 3.2, 12)
        obj_aus_bm("BhfLaternePfahl", b, MAT["eisen"], parent=g, loc=(xl, -1.5, 1.1 + 1.6))
        b = bm_kugel(0.22, 16, 10)
        obj_aus_bm("BhfLaterne", b, MAT["lampe"], parent=g, loc=(xl, -1.5, 4.45))
    for k, (xk, yk) in enumerate([(-3.5, -5.3), (-3.0, -5.6), (10.5, -2.0)]):
        b = bm_box(0.7, 0.45, 0.5)
        ko = obj_aus_bm("BhfKoffer", b, pbr("Koffer%d" % k, F(["#7a3a20", "#3a5a7a", "#8a6a30"][k]), 0.6), parent=g, loc=(xk, yk, 1.35))
        bevel(ko, 0.04)
    # Licht
    for xl in (-10, 0, 10):
        li = bpy.data.lights.new("BhfLicht", 'AREA')
        li.energy = 900
        li.size = 6
        li.color = (1.0, 0.88, 0.7)
        lo = bpy.data.objects.new("BhfLicht", li)
        coll().objects.link(lo)
        lo.parent = g
        lo.location = (xl, -3.5, 7.0)
    return g


# ================= Salonwagen innen =================
SALON = Vector((0, 600, 0))


def salon(wand="#8a1424"):
    """Salonwagen innen: Holztäfelung unten, roter Samt oben, Messinglampen, Fenster mit vorbeiziehender Landschaft, Tisch mit Tuch."""
    o = SALON
    g = leer("Salon", loc=o)
    B, T, H = 3.0, 14.0, 3.0   # Breite (y), Länge (x), Höhe
    # Boden Teppich
    obj_aus_bm("SalonBoden", bm_box(T, B, 0.1, (0, 0, -0.05)), MAT["teppich"], parent=g)
    obj_aus_bm("SalonDecke", bm_box(T, B, 0.1, (0, 0, H + 0.05)), pbr("Decke", F("#efe2c4"), 0.7), parent=g)
    # Rückwand (y=-B/2, Kamera schaut dorthin): mit zwei Fenstern
    samt = mat_samt(wand)
    holz = MAT["holz"]
    for s in (-1, 1):
        y = s * B / 2
        # Täfelung unten
        obj_aus_bm("SalonTaefel", bm_box(T, 0.08, 0.95, (0, y, 0.475)), holz, parent=g)
        obj_aus_bm("SalonLeiste", bm_box(T, 0.12, 0.06, (0, y - s * 0.02, 0.98)), MAT["messing"], parent=g)
        # oben Samt mit Fensteröffnungen: Pfeiler zwischen den Fenstern
        fx = [-4.5, -1.5, 1.5, 4.5]
        kanten = [-T / 2] + sum([[f - 0.8, f + 0.8] for f in fx], []) + [T / 2]
        for k in range(0, len(kanten), 2):
            a, b2 = kanten[k], kanten[k + 1]
            obj_aus_bm("SalonPfeiler", bm_box(b2 - a, 0.08, H - 0.95, ((a + b2) / 2, y, 0.95 + (H - 0.95) / 2)), samt, parent=g)
        for f in fx:
            obj_aus_bm("SalonBruest", bm_box(1.6, 0.08, 0.25, (f, y, 1.07)), samt, parent=g)
            obj_aus_bm("SalonSturz", bm_box(1.6, 0.08, 0.5, (f, y, H - 0.25)), samt, parent=g)
            # Fensterrahmen
            bm = bmesh.new()
            for dz in (1.2, H - 0.5):
                _teil(bm, bm_box(1.7, 0.14, 0.07, (0, 0, dz)), 0)
            for dx in (-0.82, 0.82):
                _teil(bm, bm_box(0.07, 0.14, H - 1.7 + 0.07, (dx, 0, (1.2 + H - 0.5) / 2)), 0)
            obj_aus_bm("SalonRahmen", bm, MAT["messing"], parent=g, loc=(f, y, 0))
            # Vorhänge
            for dx in (-0.95, 0.95):
                b = bm_box(0.3, 0.1, H - 0.8, (0, 0, 0))
                for v in b.verts:
                    v.co.x += 0.05 * math.sin(v.co.z * 9)
                obj_aus_bm("SalonVorhang", b, mat_samt("#b8203a"), parent=g, loc=(f + dx, y - s * 0.12, 0.8 + (H - 0.8) / 2))
    # Stirnwände
    for s in (-1, 1):
        obj_aus_bm("SalonStirn", bm_box(0.1, B, H, (s * T / 2, 0, H / 2)), holz, parent=g)
    # Lampen
    for xl in (-4.5, -1.5, 1.5, 4.5):
        b = bm_lathe([(0.0, 0.0), (0.18, 0.0), (0.22, 0.12), (0.08, 0.25), (0.0, 0.26)], 24)
        obj_aus_bm("SalonLampe", b, MAT["lampe"], glatt=True, parent=g, loc=(xl, 0, H - 0.45))
        b = bm_zyl(0.02, 0.02, 0.2, 8)
        obj_aus_bm("SalonLampenstab", b, MAT["messing"], parent=g, loc=(xl, 0, H - 0.1))
        li = bpy.data.lights.new("SalonLicht", 'POINT')
        li.energy = 60
        li.color = (1.0, 0.8, 0.55)
        li.shadow_soft_size = 0.2
        lo = bpy.data.objects.new("SalonLicht", li)
        coll().objects.link(lo)
        lo.parent = g
        lo.location = (xl, 0, H - 0.55)
    # Tisch am Fenster (Rückwand y=-B/2+0.5), x=1.5
    tg = leer("SalonTisch", g, loc=(1.5, -B / 2 + 0.55, 0))
    b = bm_zyl(0.55, 0.55, 0.05, 40)
    for v in b.verts:
        v.co.x *= 1.3
    obj_aus_bm("TischPlatte", b, MAT["tuch"], parent=tg, loc=(0, 0, 0.76))
    b = bm_lathe([(0.56, 0.0), (0.58, -0.2), (0.6, -0.22)], 40)
    for v in b.verts:
        v.co.x *= 1.27
        v.co.z += 0.02 * math.sin(math.atan2(v.co.y, v.co.x) * 12)
    obj_aus_bm("TischTuch", b, MAT["tuch"], glatt=True, parent=tg, loc=(0, 0, 0.78))
    b = bm_zyl(0.05, 0.05, 0.75, 12)
    obj_aus_bm("TischBein", b, MAT["messing"], parent=tg, loc=(0, 0, 0.37))
    # Sessel
    for dx in (-0.9, 0.9):
        b = bm_box(0.6, 0.6, 0.45, (0, 0, 0.225))
        so = obj_aus_bm("Sessel", b, samt, parent=tg, loc=(dx, 0.35, 0))
        bevel(so, 0.08, 3)
        b = bm_box(0.15, 0.6, 0.9, (dx * 0.4, 0, 0.6))
        so2 = obj_aus_bm("SesselLehne", b, samt, parent=tg, loc=(dx + (0.3 if dx > 0 else -0.3) - dx * 0.4, 0.35, 0))
        bevel(so2, 0.06, 3)
    # Landschaft draußen: Canyon-Kulisse, die vorbeizieht (wird pro Bild verschoben)
    kul = leer("SalonKulisse", g)
    for i in range(-6, 7):
        b = bm_box(18, 1, 30, (i * 18, 0, 0))
        for v in b.verts:
            if v.co.z > 0:
                v.co.z += 10 * fbm(v.co.x * 0.05, 0.3, 0.2)
        obj_aus_bm("Kulisse", b, MAT["canyon"], parent=kul, loc=(0, -60, 4))
    for i in range(-10, 11):
        b = bm_box(12, 8, 0.1)
        obj_aus_bm("KulisseBoden", b, MAT["sand"], parent=kul, loc=(i * 12, -8, -1.2))
    for i in range(-12, 13, 2):
        b = bm_zyl(0.08, 0.08, 5, 8)
        obj_aus_bm("Telegrafenmast", b, MAT["balken"], parent=kul, loc=(i * 9, -6, 1.3))
        b = bm_box(0.08, 1.2, 0.08)
        obj_aus_bm("Telegrafenquer", b, MAT["balken"], parent=kul, loc=(i * 9, -6, 3.5))
    teeg, tee, unt = tasse("Tasse", tg, (0.25, -0.05, 0.79))
    teeg.scale = (1.8, 1.8, 1.8)
    unt.scale = (1.8, 1.8, 1.8)
    return {"g": g, "kulisse": kul, "tasse": teeg, "tee": tee, "unter": unt, "tisch": tg, "samt": samt}
