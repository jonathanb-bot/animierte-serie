# Grundwerkzeuge für die Blender-Szene „Die Lücke in der Schiene“ (Hochkant-Short, Look nach TikTok-Vorbild, eigene Umsetzung).
# Materialien, Meshes aus Grundformen, Text, Kamera. Läuft im Blender auf Jonathans iMac (EEVEE) und zum Testen hier (bpy-Modul).
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix, Euler

HIER = os.path.dirname(os.path.abspath(__file__))
TEX = os.environ.get("TEX", os.path.join(HIER, "tex"))
FONT_PFADE = ["/System/Library/Fonts/Supplemental/Arial Black.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
FONT_SERIF = ["/System/Library/Fonts/Supplemental/Georgia Bold.ttf", "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"]


def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def F(h, a=1.0):
    """'#rrggbb' -> lineare RGBA"""
    h = h.lstrip('#')
    return (lin(int(h[0:2], 16) / 255), lin(int(h[2:4], 16) / 255), lin(int(h[4:6], 16) / 255), a)


def dunkler(c, f=0.6, blau=0.04):
    return (c[0] * f, c[1] * f, min(1, c[2] * f + blau), 1)


# ---------------- Sammlungen ----------------
def sammlung(name):
    c = bpy.data.collections.get(name)
    if not c:
        c = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(c)
    return c


AKTIV = {"coll": None}


def coll():
    return AKTIV["coll"] or bpy.context.scene.collection


# ---------------- Nodes ----------------
def neues_mat(name):
    m = bpy.data.materials.new(name)
    try:
        m.use_nodes = True
    except Exception:
        pass
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    return m, nt, out


def N(nt, typ, **kw):
    n = nt.nodes.new(typ)
    for k, v in kw.items():
        if k.startswith("_"):
            setattr(n, k[1:], v)
        else:
            n.inputs[k].default_value = v
    return n


def L(nt, a, b):
    nt.links.new(a, b)


_bilder = {}


def bild(name, farbe=True):
    pfad = os.path.join(TEX, name)
    if pfad in _bilder:
        return _bilder[pfad]
    if not os.path.exists(pfad):
        print("FEHLT Textur", pfad)
        return None
    im = bpy.data.images.load(pfad)
    if not farbe:
        im.colorspace_settings.name = 'Non-Color'
    _bilder[pfad] = im
    return im


def dunst(nt, farbe_out, start=60, ende=900, staerke=0.7, farbe="#a9b4e0"):
    """Luftperspektive: mischt mit Entfernung zur Kamera Himmelsfarbe hinein. Gibt neuen Farbausgang zurück."""
    cam = N(nt, 'ShaderNodeCameraData')
    mr = N(nt, 'ShaderNodeMapRange')
    mr.inputs['From Min'].default_value = start
    mr.inputs['From Max'].default_value = ende
    mr.inputs['To Max'].default_value = staerke
    L(nt, cam.outputs['View Distance'], mr.inputs['Value'])
    mix = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, mr.outputs['Result'], mix.inputs['Factor'])
    L(nt, farbe_out, mix.inputs[6])
    mix.inputs[7].default_value = F(farbe)
    DUNST.append(mix)
    return mix.outputs[2]


DUNST = []   # alle Dunst-Mischungen (Farbe wird je nach Tageszeit umgestellt)


# Struktur auf jeder Fläche (Angleichung ans Vorbild, 31.12.): Im Vorbild hat jede Fläche feine Farbunterschiede, Flecken und eine leichte
# Oberflächenrauheit (Fels, Holz, Metall, Putz), bei uns waren alle pbr-Flächen glatt und einfarbig („Plastik“).
# STRUKTUR=0 schaltet es ab (alte Folgen pixelgleich), Werte > 1 verstärken. Koordinaten am Objekt → nichts „schwimmt“ bei Bewegung.
STRUKTUR = float(os.environ.get("STRUKTUR", "1.0"))


def struktur(nt, p, staerke=None, skala=1.0):
    """Hängt Farbflecken (grob + fein), Rauheits-Unterschiede und leichte Unebenheit an den Principled-Knoten p.
    Ist Base Color schon verbunden (Bild, Attribut, Mischung), wird die Struktur dahinter eingefügt."""
    k = STRUKTUR if staerke is None else staerke
    if k <= 0:
        return
    tc = N(nt, 'ShaderNodeTexCoord')
    fein = N(nt, 'ShaderNodeTexNoise', Scale=6.0 * skala, Detail=8.0, Roughness=0.62)
    grob = N(nt, 'ShaderNodeTexNoise', Scale=0.9 * skala, Detail=3.0, Roughness=0.5)
    huegel = N(nt, 'ShaderNodeTexNoise', Scale=38.0 * skala, Detail=4.0, Roughness=0.7)
    for n in (fein, grob, huegel):
        L(nt, tc.outputs['Object'], n.inputs['Vector'])
    # Helligkeit: grob ±16 %, fein ±11 % (Faktor um 1)
    mg = N(nt, 'ShaderNodeMapRange')
    mg.inputs['To Min'].default_value, mg.inputs['To Max'].default_value = 1 - 0.16 * k, 1 + 0.16 * k
    L(nt, grob.outputs['Fac'], mg.inputs['Value'])
    mf = N(nt, 'ShaderNodeMapRange')
    mf.inputs['To Min'].default_value, mf.inputs['To Max'].default_value = 1 - 0.11 * k, 1 + 0.11 * k
    L(nt, fein.outputs['Fac'], mf.inputs['Value'])
    f2 = N(nt, 'ShaderNodeMath', _operation='MULTIPLY')
    L(nt, mg.outputs['Result'], f2.inputs[0]); L(nt, mf.outputs['Result'], f2.inputs[1])
    mul = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
    mul.inputs['Factor'].default_value = 1.0
    bc = p.inputs['Base Color']
    if bc.is_linked:
        quelle = bc.links[0].from_socket
        nt.links.remove(bc.links[0])
        L(nt, quelle, mul.inputs[6])
    else:
        mul.inputs[6].default_value = bc.default_value
    gr = N(nt, 'ShaderNodeCombineColor')
    for i in range(3):
        L(nt, f2.outputs[0], gr.inputs[i])
    L(nt, gr.outputs[0], mul.inputs[7])
    L(nt, mul.outputs[2], bc)
    # Rauheit ±15 %
    ri = p.inputs['Roughness']
    if not ri.is_linked:
        rau = ri.default_value
        mr = N(nt, 'ShaderNodeMapRange')
        mr.inputs['To Min'].default_value, mr.inputs['To Max'].default_value = max(0.0, rau * (1 - 0.15 * k)), min(1.0, rau * (1 + 0.15 * k))
        L(nt, fein.outputs['Fac'], mr.inputs['Value'])
        L(nt, mr.outputs['Result'], ri)
    # leichte Unebenheit
    if not p.inputs['Normal'].is_linked:
        bu = N(nt, 'ShaderNodeBump', Strength=0.22 * k, Distance=0.03)
        L(nt, huegel.outputs['Fac'], bu.inputs['Height'])
        L(nt, bu.outputs['Normal'], p.inputs['Normal'])


AUSNAHMEN = ("Fig", "Umriss", "Text", "UT", "Untertitel", "Schrift", "Himmel", "Glas", "Wasser", "Fenster", "Licht", "Lampe")


def strukturieren_alle():
    """Gibt jedem Principled-Material der Szene Struktur (einmal je Material). Figuren (Emission), Umrisse, Schrift, Glas,
    durchsichtige und leuchtende Flächen bleiben unberührt."""
    n = 0
    for m in bpy.data.materials:
        if m.get("struktur") or not getattr(m, "node_tree", None) or m.name.startswith(AUSNAHMEN):
            continue
        m["struktur"] = 1
        for p in [x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED']:
            if p.inputs['Alpha'].is_linked or p.inputs['Alpha'].default_value < 0.999 or p.inputs['Transmission Weight'].default_value > 0.1:
                continue
            if p.inputs['Emission Strength'].default_value > 2 and max(p.inputs['Emission Color'].default_value[:3]) > 0.05:
                continue
            struktur(m.node_tree, p)
            n += 1
    if n:
        print("Struktur auf %d Flächen" % n)


# Farblook wie im Vorbild (Angleichung Runde 2, 31.12.): gemessen ist das Vorbild wärmer (R−B +0,09 statt ±0,0), satter (0,49 statt 0,39)
# und hat tiefere Schatten (10 % dunkle Bildpunkte statt 4 %). Goldene Sonne (nur die 3D-Welt, Figuren bleiben bei ihren Farben),
# nach dem Rendern tiefere, leicht kühle Schatten und ein Hauch mehr Sättigung. Für jede Folge gleich. FARBLOOK=0 schaltet ab.
FARBLOOK = float(os.environ.get("FARBLOOK", "1.0"))


def farblook(sc, k=None):
    """Nur Mittel, die allein die 3D-Welt treffen (die Figuren leuchten selbst und behalten ihre gemessenen Farben):
    goldene Sonne (+12 %) und weniger flaches Umgebungslicht (−22 %) → wärmer, satter, tiefere Schatten.
    (Ein Farbschritt nach dem Rendern wurde getestet und verworfen: er färbte auch die Figuren, Bart dunkelrot.)"""
    k = FARBLOOK if k is None else k
    if k <= 0:
        return
    warme_sonne(k)
    weniger_fuelllicht(k)


def weniger_fuelllicht(k=1.0):
    """Senkt nur das Licht aus dem Himmel (Zweig „nicht Kamera“ hinter Light Path → Is Camera Ray), der sichtbare Himmel bleibt gleich."""
    for w in bpy.data.worlds:
        nt = getattr(w, "node_tree", None)
        if not nt:
            continue
        for mx in nt.nodes:
            if mx.type != 'MIX_SHADER' or not mx.inputs['Fac'].is_linked:
                continue
            q = mx.inputs['Fac'].links[0]
            if q.from_node.type != 'LIGHT_PATH' or q.from_socket.name != 'Is Camera Ray' or not mx.inputs[1].is_linked:
                continue
            bg = mx.inputs[1].links[0].from_node
            if bg.type != 'BACKGROUND':
                continue
            st = bg.inputs['Strength']
            if bg.get('wl_gesetzt') is not None and abs(bg['wl_gesetzt'] - st.default_value) < 1e-6:
                continue
            st.default_value = st.default_value * (1 - 0.22 * k)
            bg['wl_gesetzt'] = st.default_value


WARM = (1.0, 0.86, 0.66)   # Faktor auf die Sonnenfarbe: goldenes Licht (trifft nur die 3D-Welt, die Figuren leuchten selbst)


def warme_sonne(k=1.0):
    """Macht jede Sonne golden und etwas kräftiger. Setzt die Folge ihre Sonne selbst neu (Tageszeit), wird von dort aus neu gerechnet,
    sonst bleibt der einmal gesetzte Wert (nichts schaukelt sich auf)."""
    for l in bpy.data.lights:
        if l.type != 'SUN':
            continue
        jetzt = tuple(round(x, 5) for x in l.color) + (round(l.energy, 4),)
        if l.get('wl_gesetzt') and tuple(l['wl_gesetzt']) == jetzt:
            continue
        c = [l.color[i] * (1 - k + k * WARM[i]) for i in range(3)]
        hell = max(1e-6, 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / max(1e-6, 0.2126 * l.color[0] + 0.7152 * l.color[1] + 0.0722 * l.color[2])
        l.color = c
        l.energy = l.energy * (1 + 0.12 * k) / hell          # gleiche Helligkeit wie vorher, nur wärmer, plus 12 %
        l['wl_gesetzt'] = tuple(round(x, 5) for x in l.color) + (round(l.energy, 4),)


# Tiefenunschärfe wie im Vorbild (Angleichung Runde 4, 31.12.): dort ist bei Nahaufnahmen der Hintergrund deutlich weich, Totalen bleiben scharf;
# bei uns kaum sichtbar (Blende 2,8–3,2 bei 20–30 mm Weitwinkel). Setzt die Folge eine Blende, wird sie ×0,55 geöffnet; sonst scharf auf den
# Zielpunkt der Kamera: nah (≤ 4 m) Blende 2,0, bis 16 m sanft schließend, darüber aus. TIEFE=0 schaltet ab.
TIEFE = float(os.environ.get("TIEFE", "1.0"))


def tiefenschaerfe(sc, k=None):
    k = TIEFE if k is None else k
    cam = sc.camera if sc else None
    if k <= 0 or not cam or cam.type != 'CAMERA' or os.environ.get("SCHNELL"):
        return
    d = cam.get("ziel_abstand")
    bf = cam.get("blende_film")
    dof = cam.data.dof
    if os.environ.get("TIEFE_MELDEN"):
        print("Tiefe: Abstand", d, "Blende Folge", bf, "Brennweite", cam.data.lens)
    if bf:                                   # Folge setzt selbst eine Blende: offener (Vorbild ist deutlich weicher im Hintergrund)
        dof.use_dof = True
        dof.aperture_fstop = bf * (1 - 0.45 * k)
        return
    if not d:
        return
    if d > 16.0:
        dof.use_dof = False
        return
    dof.use_dof = True
    dof.focus_distance = d
    dof.aperture_fstop = (2.0 + 4.0 * max(0.0, (d - 4.0) / 12.0)) / k


@bpy.app.handlers.persistent      # überlebt read_factory_settings/neue Datei am Anfang der Filme
def _vor_dem_rendern(sc=None, *_):
    if STRUKTUR > 0:
        strukturieren_alle()
    szene = sc if isinstance(sc, bpy.types.Scene) else bpy.context.scene
    if FARBLOOK > 0:
        farblook(szene)
    if TIEFE > 0:
        tiefenschaerfe(szene)


if (STRUKTUR > 0 or FARBLOOK > 0 or TIEFE > 0) and _vor_dem_rendern.__name__ not in [h.__name__ for h in bpy.app.handlers.render_pre]:
    bpy.app.handlers.render_pre.append(_vor_dem_rendern)


def pbr(name, farbe, rau=0.6, metall=0.0, emission=None, estaerke=0.0, alpha=1.0, dunst_an=False, glatt_lassen=False, struktur_skala=1.0):
    m, nt, out = neues_mat(name)
    p = N(nt, 'ShaderNodeBsdfPrincipled')
    p.inputs['Base Color'].default_value = farbe
    p.inputs['Roughness'].default_value = rau
    if glatt_lassen:
        m["struktur"] = 1        # bewusst glatt (strukturieren_alle lässt es aus)
    p.inputs['Metallic'].default_value = metall
    if emission:
        p.inputs['Emission Color'].default_value = emission
        p.inputs['Emission Strength'].default_value = estaerke
    if alpha < 1:
        p.inputs['Alpha'].default_value = alpha
        try:
            m.surface_render_method = 'BLENDED'
        except Exception:
            pass
        try:
            m.use_transparent_shadow = True
        except Exception:
            pass
    L(nt, p.outputs[0], out.inputs[0])
    return m


def emission(name, farbe, staerke=1.0):
    m, nt, out = neues_mat(name)
    e = N(nt, 'ShaderNodeEmission', Color=farbe, Strength=staerke)
    L(nt, e.outputs[0], out.inputs[0])
    return m


TOON_HELL = float(os.environ.get("TOON_HELL", "1.0"))
TOON = {}   # name -> (material, basisfarbe-node, emission)
TOON_SCHWELLE = [0.10, 0.30]
SCHATTEN = (0.60, 0.60, 0.68, 1)


def toon(name, farbe, schatten=None, hell=None):
    """Comic-Material für Figuren: weiche Zweistufen-Schattierung (Licht + Schlagschatten), sonst flach wie gezeichnet.
    Ergebnis = Grundfarbe * (Schattenton .. Weiß je nach Licht)."""
    if isinstance(farbe, str):
        farbe = F(farbe)
    m, nt, out = neues_mat(name)
    d = N(nt, 'ShaderNodeBsdfDiffuse', Color=(1, 1, 1, 1))
    s2r = N(nt, 'ShaderNodeShaderToRGB')
    L(nt, d.outputs[0], s2r.inputs[0])
    bw = N(nt, 'ShaderNodeRGBToBW')
    L(nt, s2r.outputs['Color'], bw.inputs[0])
    ramp = N(nt, 'ShaderNodeValToRGB')
    cr = ramp.color_ramp
    cr.interpolation = 'EASE'
    cr.elements[0].position = TOON_SCHWELLE[0]
    cr.elements[0].color = schatten if schatten else SCHATTEN
    cr.elements[1].position = TOON_SCHWELLE[1]
    cr.elements[1].color = (1, 1, 1, 1)
    L(nt, bw.outputs[0], ramp.inputs[0])
    basis = N(nt, 'ShaderNodeRGB')
    basis.outputs[0].default_value = farbe
    mul = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
    mul.inputs['Factor'].default_value = 1.0
    L(nt, basis.outputs[0], mul.inputs[6])
    L(nt, ramp.outputs[0], mul.inputs[7])
    em = N(nt, 'ShaderNodeEmission', Strength=hell if hell else TOON_HELL)
    L(nt, mul.outputs[2], em.inputs[0])
    L(nt, em.outputs[0], out.inputs[0])
    TOON[name] = (m, basis, em, mul)
    return m


def toon_farbe(name, farbe):
    TOON[name][1].outputs[0].default_value = F(farbe) if isinstance(farbe, str) else farbe


def toon_streifen(name, a, b, skala=18.0, achse='X'):
    """Toon-Material mit Streifen (Lokführermütze): Streifen aus Objektkoordinate."""
    m = toon(name, a)
    nt = m.node_tree
    _, basis, em, mul = TOON[name]
    tc = N(nt, 'ShaderNodeTexCoord')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, tc.outputs['Object'], sep.inputs[0])
    mm = N(nt, 'ShaderNodeMath', _operation='MULTIPLY')
    L(nt, sep.outputs[achse], mm.inputs[0])
    mm.inputs[1].default_value = skala
    sn = N(nt, 'ShaderNodeMath', _operation='SINE')
    L(nt, mm.outputs[0], sn.inputs[0])
    gt = N(nt, 'ShaderNodeMath', _operation='GREATER_THAN')
    L(nt, sn.outputs[0], gt.inputs[0])
    gt.inputs[1].default_value = 0.0
    mix = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, gt.outputs[0], mix.inputs['Factor'])
    mix.inputs[6].default_value = F(a) if isinstance(a, str) else a
    mix.inputs[7].default_value = F(b) if isinstance(b, str) else b
    L(nt, mix.outputs[2], mul.inputs[6])
    return m


_umriss = {}


def umriss_mat(farbe="#231a1e"):
    if farbe in _umriss:
        return _umriss[farbe]
    m = emission("Umriss" + farbe, F(farbe), 1.0)
    m.use_backface_culling = True
    try:
        m.use_backface_culling_shadow = True
    except Exception:
        pass
    _umriss[farbe] = m
    return m


def umriss(ob, dicke=0.012, farbe="#231a1e"):
    mats = ob.data.materials
    om = umriss_mat(farbe)
    n0 = len(mats)
    mats.append(om)
    sm = ob.modifiers.new("Umriss", 'SOLIDIFY')
    sm.thickness = dicke
    sm.offset = 1.0
    sm.use_flip_normals = True
    sm.use_rim = False
    sm.material_offset = n0
    return sm


# ---------------- Meshes ----------------
def obj_aus_bm(name, bm, mat=None, glatt=False, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), skala=None, c=None):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if glatt:
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    ob = bpy.data.objects.new(name, me)
    (c or coll()).objects.link(ob)
    if mat is not None:
        if isinstance(mat, (list, tuple)):
            for mm in mat:
                me.materials.append(mm)
        else:
            me.materials.append(mat)
    ob.location = loc
    ob.rotation_euler = rot
    if skala is not None:
        ob.scale = skala if isinstance(skala, (tuple, list, Vector)) else (skala, skala, skala)
    if parent is not None:
        ob.parent = parent
    return ob


def obj_aus_daten(name, verts, faces, mat=None, glatt=False, parent=None, loc=(0, 0, 0), c=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    if glatt:
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    ob = bpy.data.objects.new(name, me)
    (c or coll()).objects.link(ob)
    if mat is not None:
        if isinstance(mat, (list, tuple)):
            for mm in mat:
                me.materials.append(mm)
        else:
            me.materials.append(mat)
    ob.location = loc
    if parent is not None:
        ob.parent = parent
    return ob


def leer(name, parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    ob = bpy.data.objects.new(name, None)
    coll().objects.link(ob)
    ob.empty_display_size = 0.2
    ob.location = loc
    ob.rotation_euler = rot
    if parent is not None:
        ob.parent = parent
    return ob


def bm_kugel(r=1.0, seg=32, ringe=16, sx=1, sy=1, sz=1):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ringe, radius=r)
    if (sx, sy, sz) != (1, 1, 1):
        bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    return bm


def bm_ico(r=1.0, stufe=2):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=stufe, radius=r)
    return bm


def bm_zyl(r1, r2, h, seg=24, achse='Z', deckel=True):
    """Zylinder/Kegel, Mitte im Ursprung."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=deckel, cap_tris=False, segments=seg, radius1=r1, radius2=r2, depth=h)
    if achse == 'X':
        bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, 'Y'))
    elif achse == 'Y':
        bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, 'X'))
    return bm


def bm_box(sx, sy, sz, mitte=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    bmesh.ops.translate(bm, vec=mitte, verts=bm.verts)
    return bm


def bm_torus(R, r, seg=32, rseg=12, achse='Z'):
    bm = bmesh.new()
    vs = []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        ring = []
        for j in range(rseg):
            b = 2 * math.pi * j / rseg
            x = (R + r * math.cos(b)) * math.cos(a)
            y = (R + r * math.cos(b)) * math.sin(a)
            z = r * math.sin(b)
            ring.append(bm.verts.new((x, y, z)))
        vs.append(ring)
    for i in range(seg):
        for j in range(rseg):
            bm.faces.new((vs[i][j], vs[(i + 1) % seg][j], vs[(i + 1) % seg][(j + 1) % rseg], vs[i][(j + 1) % rseg]))
    if achse == 'Y':
        bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, 'X'))
    elif achse == 'X':
        bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, 'Y'))
    return bm


def bm_rohr(punkte, r, rseg=10):
    """Rohr entlang einer Punktliste (Liste von Vector)."""
    bm = bmesh.new()
    ringe = []
    n = len(punkte)
    for i, p in enumerate(punkte):
        t = (punkte[min(i + 1, n - 1)] - punkte[max(i - 1, 0)]).normalized()
        a = Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((1, 0, 0))
        u = t.cross(a).normalized()
        v = t.cross(u).normalized()
        ring = [bm.verts.new(p + (u * math.cos(2 * math.pi * j / rseg) + v * math.sin(2 * math.pi * j / rseg)) * r) for j in range(rseg)]
        ringe.append(ring)
    for i in range(n - 1):
        for j in range(rseg):
            bm.faces.new((ringe[i][j], ringe[i + 1][j], ringe[i + 1][(j + 1) % rseg], ringe[i][(j + 1) % rseg]))
    bm.faces.new(list(reversed(ringe[0])))
    bm.faces.new(ringe[-1])
    return bm


def bm_profil_x(profil, x0, x1, schritte=None):
    """Profil (Liste (y,z)) entlang X extrudieren; schritte = Liste von x-Positionen (für Verformung)."""
    xs = schritte if schritte is not None else [x0, x1]
    bm = bmesh.new()
    ringe = [[bm.verts.new((x, y, z)) for (y, z) in profil] for x in xs]
    n = len(profil)
    for i in range(len(xs) - 1):
        for j in range(n):
            bm.faces.new((ringe[i][j], ringe[i][(j + 1) % n], ringe[i + 1][(j + 1) % n], ringe[i + 1][j]))
    bm.faces.new(list(reversed(ringe[0])))
    bm.faces.new(ringe[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def bm_lathe(profil, seg=32):
    """Drehkörper um Z aus Profil (Liste (r,z)), offen."""
    bm = bmesh.new()
    ringe = [[bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)] for (r, z) in profil]
    for k in range(len(profil) - 1):
        for i in range(seg):
            bm.faces.new((ringe[k][i], ringe[k][(i + 1) % seg], ringe[k + 1][(i + 1) % seg], ringe[k + 1][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def bevel(ob, breite=0.02, seg=2, winkel=40):
    m = ob.modifiers.new("Fase", 'BEVEL')
    m.width = breite
    m.segments = seg
    m.limit_method = 'ANGLE'
    m.angle_limit = math.radians(winkel)
    return m


def subsurf(ob, stufe=1):
    m = ob.modifiers.new("Glatt", 'SUBSURF')
    m.levels = stufe
    m.render_levels = stufe
    return m


# ---------------- Text ----------------
_fonts = {}


def font(serif=False):
    key = "s" if serif else "n"
    if key in _fonts:
        return _fonts[key]
    f = None
    for p in (FONT_SERIF if serif else FONT_PFADE):
        if os.path.exists(p):
            f = bpy.data.fonts.load(p)
            break
    _fonts[key] = f
    return f


def text(name, inhalt, groesse=1.0, mat=None, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), serif=False, tiefe=0.0, mitte=True, abstand=1.0):
    cu = bpy.data.curves.new(name, 'FONT')
    cu.body = inhalt
    cu.size = groesse
    f = font(serif)
    if f:
        cu.font = f
    if mitte:
        cu.align_x = 'CENTER'
        cu.align_y = 'CENTER'
    cu.extrude = tiefe
    cu.space_character = abstand
    ob = bpy.data.objects.new(name, cu)
    coll().objects.link(ob)
    if mat:
        cu.materials.append(mat)
    ob.location = loc
    ob.rotation_euler = rot
    if parent:
        ob.parent = parent
    return ob


# ---------------- Kamera ----------------
def blick_rot(pos, ziel, roll=0.0):
    d = Vector(ziel) - Vector(pos)
    q = d.to_track_quat('-Z', 'Y')
    e = q.to_euler()
    if roll:
        e = (q @ Matrix.Rotation(roll, 4, 'Z').to_quaternion()).to_euler()
    return e


def mischen(a, b, u):
    return a + (b - a) * u


def vmisch(a, b, u):
    return Vector(a).lerp(Vector(b), u)


def glatt(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def ein(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def klemme(u, a=0.0, b=1.0):
    return max(a, min(b, u))


def anteil(t, a, b):
    return klemme((t - a) / (b - a))
