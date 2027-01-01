"""Grundlagen: Szene, Materialien (mit Dunst nach hinten), Formen, Kamera, Backen der Bewegung."""
import math, random
import bpy, bmesh
from mathutils import Vector, Matrix, Euler, Quaternion

FPS = 24
DUNST = dict(farbe=(0.045, 0.10, 0.20), dichte=0.012, start=10.0)


def neu(breite=1280, hoehe=720, proben=24, geraet='AUTO', dunst=None, unschaerfe=False):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if dunst:
        DUNST.update(dunst)
    sc = bpy.context.scene
    r = sc.render
    r.engine = 'CYCLES'
    r.resolution_x, r.resolution_y, r.fps = breite, hoehe, FPS
    r.image_settings.file_format = 'PNG'
    r.use_persistent_data = True
    r.use_motion_blur = unschaerfe
    r.motion_blur_shutter = 0.45
    c = sc.cycles
    c.samples = proben
    c.use_adaptive_sampling = True
    c.adaptive_threshold = 0.03
    c.use_denoising = True
    c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 5, 2, 3
    c.transparent_max_bounces, c.transmission_bounces = 12, 3
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 4
    c.blur_glossy = 1.0
    grafikkarte(c, geraet)
    sc.view_settings.view_transform = 'AgX'
    try:
        sc.view_settings.look = 'AgX - High Contrast'
    except TypeError:
        pass
    w = bpy.data.worlds.new('Welt')
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value = (0.05, 0.09, 0.2, 1)
    bg.inputs[1].default_value = 0.16
    return sc


def grafikkarte(c, wunsch):
    """Nimmt auf dem PC automatisch die schnellste Grafikkarte, sonst den Prozessor."""
    c.device = 'CPU'
    if wunsch == 'CPU':
        return 'CPU'
    p = bpy.context.preferences.addons['cycles'].preferences
    for art in ('OPTIX', 'CUDA', 'METAL', 'HIP', 'ONEAPI'):
        try:
            p.compute_device_type = art
            p.get_devices()
        except Exception:
            continue
        karten = [d for d in p.devices if d.type == art]
        if karten:
            for d in p.devices:
                d.use = d.type == art
            c.device = 'GPU'
            return art
    return 'CPU'


# ---------------------------------------------------------------- Materialien
_mats = {}


def mat(name, farbe=(0.5, 0.5, 0.5), rau=0.55, metall=0.0, leucht=0.0, leuchtfarbe=None,
        korn=0.0, korngroesse=30.0, fleck=0.0, haut=0.0, lack=0.0, samt=0.0, glanz=0.5, dunst=True, eigen=False):
    if name in _mats and not eigen:
        try:
            _mats[name].name
            return _mats[name]
        except ReferenceError:
            pass
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    aus = nt.nodes.new('ShaderNodeOutputMaterial')
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    b.name = 'P'
    e = b.inputs
    e['Base Color'].default_value = (*farbe, 1)
    e['Roughness'].default_value = rau
    e['Metallic'].default_value = metall
    e['Specular IOR Level'].default_value = glanz
    if haut:
        e['Subsurface Weight'].default_value = haut
        e['Subsurface Radius'].default_value = (0.25, 0.1, 0.06)
    if lack:
        e['Coat Weight'].default_value = lack
        e['Coat Roughness'].default_value = 0.15
    if samt:
        e['Sheen Weight'].default_value = samt
    if leucht:
        e['Emission Color'].default_value = (*(leuchtfarbe or farbe), 1)
        e['Emission Strength'].default_value = leucht
    if korn or fleck:
        k = nt.nodes.new('ShaderNodeTexCoord')
        n = nt.nodes.new('ShaderNodeTexNoise')
        n.inputs['Scale'].default_value = korngroesse
        n.inputs['Detail'].default_value = 5
        nt.links.new(k.outputs['Object'], n.inputs['Vector'])
        if korn:
            bu = nt.nodes.new('ShaderNodeBump')
            bu.inputs['Strength'].default_value = korn
            bu.inputs['Distance'].default_value = 0.02
            nt.links.new(n.outputs[0], bu.inputs['Height'])
            nt.links.new(bu.outputs[0], e['Normal'])
        if fleck:
            ra = nt.nodes.new('ShaderNodeValToRGB')
            ra.color_ramp.elements[0].position, ra.color_ramp.elements[1].position = 0.3, 0.7
            ra.color_ramp.elements[0].color = (*[f * (1 - fleck) for f in farbe], 1)
            ra.color_ramp.elements[1].color = (*[min(1, f * (1 + fleck)) for f in farbe], 1)
            nt.links.new(n.outputs[0], ra.inputs[0])
            nt.links.new(ra.outputs[0], e['Base Color'])
    schluss(m, b.outputs[0], dunst)
    if not eigen:
        _mats[name] = m
    return m


def schluss(m, shader, dunst=True):
    """Verbindet den Shader mit der Ausgabe und legt Dunst je nach Entfernung darüber.
    Das ersetzt teures Volumenlicht und rauscht nicht."""
    nt = m.node_tree
    aus = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    if not dunst:
        nt.links.new(shader, aus.inputs[0])
        return
    cam = nt.nodes.new('ShaderNodeCameraData')
    s = nt.nodes.new('ShaderNodeMath'); s.operation = 'SUBTRACT'; s.inputs[1].default_value = DUNST['start']
    x = nt.nodes.new('ShaderNodeMath'); x.operation = 'MAXIMUM'; x.inputs[1].default_value = 0
    k = nt.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = -DUNST['dichte']
    ex = nt.nodes.new('ShaderNodeMath'); ex.operation = 'EXPONENT'
    i = nt.nodes.new('ShaderNodeMath'); i.operation = 'SUBTRACT'; i.inputs[0].default_value = 1
    lp = nt.nodes.new('ShaderNodeLightPath')
    mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (*DUNST['farbe'], 1)
    mi = nt.nodes.new('ShaderNodeMixShader')
    L = nt.links.new
    L(cam.outputs['View Distance'], s.inputs[0]); L(s.outputs[0], x.inputs[0]); L(x.outputs[0], k.inputs[0])
    L(k.outputs[0], ex.inputs[0]); L(ex.outputs[0], i.inputs[1]); L(i.outputs[0], mu.inputs[0])
    L(lp.outputs['Is Camera Ray'], mu.inputs[1]); L(mu.outputs[0], mi.inputs[0])
    L(shader, mi.inputs[1]); L(em.outputs[0], mi.inputs[2]); L(mi.outputs[0], aus.inputs[0])


def leuchtmat(name, farbe, staerke, deckung=1.0):
    """Reines Leuchten, wahlweise halb durchsichtig (Lichtstrahlen, Geister)."""
    if name in _mats:
        return _mats[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    aus = nt.nodes.new('ShaderNodeOutputMaterial')
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = (*farbe, 1); em.inputs[1].default_value = staerke
    if deckung >= 1:
        nt.links.new(em.outputs[0], aus.inputs[0])
    else:
        t = nt.nodes.new('ShaderNodeBsdfTransparent'); mi = nt.nodes.new('ShaderNodeMixShader')
        mi.inputs[0].default_value = deckung
        nt.links.new(t.outputs[0], mi.inputs[1]); nt.links.new(em.outputs[0], mi.inputs[2])
        nt.links.new(mi.outputs[0], aus.inputs[0])
    _mats[name] = m
    return m


# ---------------------------------------------------------------- Formen
def objekt(name, mesh, eltern=None, ort=(0, 0, 0), dreh=(0, 0, 0), mats=()):
    o = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(o)
    o.location = ort
    o.rotation_euler = dreh
    if eltern:
        o.parent = eltern
    for m in mats:
        o.data.materials.append(m)
    return o


def leer(name, eltern=None, ort=(0, 0, 0)):
    o = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(o)
    o.location = ort
    o.parent = eltern
    return o


def _fertig(bm, name, glatt=True):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if glatt:
        for p in me.polygons:
            p.use_smooth = True
    return me


def kasten(name, groesse, rund=0.1, seg=4, mitte=(0, 0, 0), bauch=0.0, **kw):
    """Weich gerundeter Quader. bauch > 0 wölbt ihn nach außen (Ärmel)."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=groesse, verts=bm.verts)
    if rund:
        kanten = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > 0.5]
        bmesh.ops.bevel(bm, geom=kanten, offset=rund, segments=seg, profile=0.5, affect='EDGES')
    if bauch:
        hx, hy, hz = [g / 2 for g in groesse]
        for i in range(1, 6):   # Querringe, damit sich die Form wölben kann
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, -hz + rund + (groesse[2] - 2 * rund) * i / 6), plane_no=(0, 0, 1))
        for v in bm.verts:
            f = 1 + bauch * (1 - (v.co.z / hz) ** 2)
            v.co.x *= f; v.co.y *= f
    bmesh.ops.translate(bm, vec=mitte, verts=bm.verts)
    o = objekt(name, _fertig(bm, name), **kw)
    w = o.modifiers.new('n', 'WEIGHTED_NORMAL'); w.keep_sharp = False
    return o


def walze(name, r, h, rund=0.0, n=40, r2=None, mitte=(0, 0, 0), achse='Z', **kw):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r if r2 is None else r2, depth=h)
    if rund:
        k = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > 0.9]
        bmesh.ops.bevel(bm, geom=k, offset=rund, segments=6, profile=0.5, affect='EDGES')
    if achse == 'X':
        bmesh.ops.rotate(bm, matrix=Matrix.Rotation(math.pi / 2, 3, 'Y'), verts=bm.verts)
    if achse == 'Y':
        bmesh.ops.rotate(bm, matrix=Matrix.Rotation(math.pi / 2, 3, 'X'), verts=bm.verts)
    bmesh.ops.translate(bm, vec=mitte, verts=bm.verts)
    o = objekt(name, _fertig(bm, name), **kw)
    w = o.modifiers.new('n', 'WEIGHTED_NORMAL'); w.keep_sharp = False
    return o


def kugel(name, r, mitte=(0, 0, 0), skal=(1, 1, 1), n=24, **kw):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=max(6, n // 2), radius=r)
    bmesh.ops.scale(bm, vec=skal, verts=bm.verts)
    bmesh.ops.translate(bm, vec=mitte, verts=bm.verts)
    return objekt(name, _fertig(bm, name), **kw)


def ring(name, r, dicke, n=40, **kw):
    """Liegender Ring in der XZ-Ebene (Achse Y)."""
    bm = bmesh.new()
    kreise = []
    for i in range(n):
        a = 2 * math.pi * i / n
        c = Vector((math.cos(a) * r, 0, math.sin(a) * r))
        kreise.append([bm.verts.new(c + Vector((math.cos(a) * math.cos(b), math.sin(b), math.sin(a) * math.cos(b))) * dicke)
                       for b in [2 * math.pi * j / 8 for j in range(8)]])
    for i in range(n):
        for j in range(8):
            A, B = kreise[i], kreise[(i + 1) % n]
            bm.faces.new((A[j], B[j], B[(j + 1) % 8], A[(j + 1) % 8]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return objekt(name, _fertig(bm, name), **kw)


def flaeche(name, punkte, tiefe=0.0, **kw):
    """Vieleck in der XZ-Ebene, Vorderseite nach -Y, wahlweise mit Dicke."""
    bm = bmesh.new()
    v = [bm.verts.new((x, 0, z)) for x, z in punkte]
    f = bm.faces.new(v)
    if tiefe:
        g = bmesh.ops.extrude_face_region(bm, geom=[f])
        bmesh.ops.translate(bm, vec=(0, tiefe, 0), verts=[e for e in g['geom'] if isinstance(e, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return objekt(name, _fertig(bm, name, False), **kw)


def rohr(name, punkte, dicke, geschlossen=False, spitz=False, aufl=3, **kw):
    """Runde Linie durch Punkte (Taue, Paspel, Leuchtfäden)."""
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'; cu.bevel_depth = dicke; cu.bevel_resolution = aufl; cu.resolution_u = 6
    s = cu.splines.new('NURBS' if len(punkte) > 2 else 'POLY')
    s.points.add(len(punkte) - 1)
    for i, p in enumerate(punkte):
        s.points[i].co = (*p, 1)
        if spitz:
            s.points[i].radius = max(0.02, math.sin(math.pi * (i + 0.5) / len(punkte)))
    s.use_endpoint_u = True; s.order_u = min(4, len(punkte)); s.use_cyclic_u = geschlossen
    return objekt(name, cu, **kw)


def schrift(text, groesse, font=None, tiefe=0.01, **kw):
    cu = bpy.data.curves.new('Text', 'FONT')
    cu.body = text; cu.size = groesse; cu.extrude = tiefe
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    if font:
        cu.font = bpy.data.fonts.load(font, check_existing=True)
    return objekt('Text', cu, **kw)


def verschmelzen(name, wurzel, loeschen=True):
    """Macht aus einer ganzen Figur ein einziges Netz, damit es hundertfach kopiert werden kann."""
    dg = bpy.context.evaluated_depsgraph_get()
    teile = [o for o in [wurzel, *wurzel.children_recursive] if o.type in ('MESH', 'CURVE', 'FONT') and not o.hide_render]
    bm = bmesh.new(); mats = []
    basis = wurzel.matrix_world.inverted()
    for o in teile:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        zu = []
        for m in (me.materials[:] or [None]):
            if m not in mats: mats.append(m)
            zu.append(mats.index(m))
        for p in me.polygons: p.material_index = zu[min(p.material_index, len(zu) - 1)]
        me.transform(basis @ o.matrix_world)
        bm.from_mesh(me); bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mats:
        if m: me.materials.append(m)
    if loeschen:
        for o in [*wurzel.children_recursive, wurzel]: bpy.data.objects.remove(o)
    return me


# ---------------------------------------------------------------- Licht und Kamera
def licht(art, ort, staerke, farbe=(1, 1, 1), groesse=1.0, ziel=None, kegel=None, eltern=None, name='Licht'):
    d = bpy.data.lights.new(name, art)
    d.energy = staerke; d.color = farbe
    if art == 'AREA': d.size = groesse
    elif art == 'SUN': d.angle = groesse
    else: d.shadow_soft_size = groesse
    if kegel and art == 'SPOT': d.spot_size = kegel; d.spot_blend = 0.6
    o = objekt(name, d, eltern=eltern, ort=ort)
    if ziel is not None:
        o.rotation_euler = (Vector(ziel) - Vector(ort)).to_track_quat('-Z', 'Y').to_euler()
    return o


def kamera(brennweite=32, blende=None):
    d = bpy.data.cameras.new('Kamera'); d.lens = brennweite; d.clip_end = 2000; d.clip_start = 0.03
    if blende: d.dof.use_dof = True; d.dof.aperture_fstop = blende
    o = objekt('Kamera', d)
    bpy.context.scene.camera = o
    return o


def blick(cam, ort, ziel, rolle=0.0, t=0.0, wackeln=0.0):
    """Setzt die Kamera mit leichtem Handwackeln."""
    w = wackeln
    ort = Vector(ort) + Vector((math.sin(t * 2.1) + .5 * math.sin(t * 5.3 + 1), math.sin(t * 1.7 + 2), math.sin(t * 2.6 + 4) + .4 * math.sin(t * 6.1))) * 0.03 * w
    q = (Vector(ziel) - ort).to_track_quat('-Z', 'Y')
    q = q @ Quaternion((0, 0, 1), rolle + w * 0.006 * math.sin(t * 1.9 + 1))
    cam.location = ort
    cam.rotation_mode = 'QUATERNION'
    if cam.rotation_quaternion.dot(q) < 0: q.negate()
    cam.rotation_quaternion = q
    if cam.data.dof.use_dof:
        cam.data.dof.focus_distance = (Vector(ziel) - ort).length


# ---------------------------------------------------------------- Zeitkurven
def rampe(t, a, b):
    return 0.0 if t <= a else 1.0 if t >= b else (t - a) / (b - a)


def weich(t, a=0.0, b=1.0):
    x = rampe(t, a, b); return x * x * x * (x * (6 * x - 15) + 10)


def raus(t, a=0.0, b=1.0):
    return 1 - (1 - rampe(t, a, b)) ** 3


def feder(t, a, staerke=1.0, hz=3.0, daempf=5.0):
    """Nachschwingen ab Zeitpunkt a."""
    return 0.0 if t < a else staerke * math.exp(-daempf * (t - a)) * math.sin(2 * math.pi * hz * (t - a))


def misch(a, b, x):
    if isinstance(a, (int, float)): return a + (b - a) * x
    return tuple(p + (q - p) * x for p, q in zip(a, b))


def weg(punkte, t):
    """punkte = [(zeit, (x,y,z)), ...] mit weichem Übergang."""
    if t <= punkte[0][0]: return punkte[0][1]
    for (a, p), (b, q) in zip(punkte, punkte[1:]):
        if t <= b: return misch(p, q, weich(t, a, b))
    return punkte[-1][1]


def backen(pose, bilder, sammlung=None):
    """Ruft pose(t) für jedes Bild auf und schreibt Schlüsselbilder für alles, was sich bewegt.
    Dadurch stimmt die Bewegungsunschärfe, und jedes Bild lässt sich einzeln rendern."""
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = bilder[0], bilder[-1]
    alle = [o for o in sc.objects if o.type in ('EMPTY', 'CAMERA', 'LIGHT') or o.get('beweglich')]
    vorher = {}
    for f in bilder:
        pose(f / FPS)
        for o in alle:
            z = (tuple(o.location), tuple(o.rotation_quaternion if o.rotation_mode == 'QUATERNION' else o.rotation_euler), tuple(o.scale), o.hide_render)
            if vorher.get(o.name) != z or f == bilder[0]:
                if f != bilder[0] and o.name in vorher and not o.get('_an'):
                    o['_an'] = 1
                o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
                o.keyframe_insert('rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler', frame=f)
                o.keyframe_insert('hide_render', frame=f)
            vorher[o.name] = z
            if o.type == 'LIGHT': o.data.keyframe_insert('energy', frame=f)
            if o.type == 'CAMERA':
                o.data.keyframe_insert('lens', frame=f)
                if o.data.dof.use_dof: o.data.dof.keyframe_insert('focus_distance', frame=f)
        for o in sc.objects:
            if o.type == 'MESH' and o.data.shape_keys:
                for k in o.data.shape_keys.key_blocks[1:]: k.keyframe_insert('value', frame=f)
        for m in bpy.data.materials:
            for n in m.get('regler', []):
                m.node_tree.nodes[n].outputs[0].keyframe_insert('default_value', frame=f)
