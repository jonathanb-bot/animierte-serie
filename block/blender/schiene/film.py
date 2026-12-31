# „Die Lücke in der Schiene“ – Hochkant-Short 1080×1920, 30 fps, 60 s, ohne Ton, weiße Wort-Untertitel.
# Aufruf:  Blender -b -P film.py -- [von] [bis] [schritt]      (Bilder 1..1800, Ausgabe frames/f_0001.png …)
#          Blender -b -P film.py -- untertitel                (Untertitel-Bilder + Liste für ffmpeg)
# Umgebungsvariablen: TEX (Texturordner), AUS (Ausgabeordner), SKALA (0.25 = Testgröße), SAMPLES, NEU=1 (vorhandene neu rendern)
import sys, os, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix, Euler
from werkzeug import *
import werkzeug as _WZS; _WZS.STRUKTUR = float(os.environ.get("STRUKTUR", "0")); _WZS.FARBLOOK = float(os.environ.get("FARBLOOK", "0")); _WZS.TIEFE = float(os.environ.get("TIEFE", "0"))   # fertige Folge ohne Struktur/Farblook (31.12.), damit nachgerenderte Bilder zu den alten passen
import welt as W
from welt import OK, TEIL, LUECKE, GLEIS_A_Y, GLEIS_B_Y, SCHIENE_Y, BAHNHOF, SALON
import figuren as FG

FPS = 30
DAUER = 60.0
AUS = os.environ.get("AUS", os.path.join(HIER, "ausgabe"))
SKALA = float(os.environ.get("SKALA", "1.0"))
SAMPLES = int(os.environ.get("SAMPLES", "48"))
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []

# ======================= Untertitel (1–3 Wörter, Bildmitte) =======================
# (Start, Ende, Text) – pro Einstellung gleichmäßig verteilt
EINST = [
    (0.0, 5.0, ["1885.", "Du sägst", "absichtlich", "eine Lücke", "in die Schiene."]),
    (5.0, 9.5, ["Dein Chef", "rastet aus:", "„Bist du", "verrückt?!“"]),
    (9.5, 14.0, ["Die Konkurrenz", "baut daneben", "die perfekte", "Schiene:", "ohne Lücken!"]),
    (14.0, 19.0, ["Ihr Zug", "gleitet so ruhig,", "der Tee", "wackelt", "kein bisschen."]),
    (19.0, 23.5, ["Euer Zug", "rumpelt", "bei jeder Lücke:", "KLACK.", "KLACK."]),
    (23.5, 28.0, ["Die ganze Stadt", "lacht über", "die Klack-", "Klack-Linie."]),
    (28.0, 32.5, ["Aber du", "weißt etwas:", "Stahl wird", "bei Hitze", "länger."]),
    (32.5, 36.0, ["Dann kommt", "der Juli:", "48 Grad."]),
    (36.0, 42.0, ["Die perfekte", "Schiene", "kann nirgendwohin.", "Sie verbiegt sich", "wie eine Schlange!"]),
    (42.0, 46.0, ["Ihr Zug", "bremst", "in letzter", "Sekunde."]),
    (46.0, 50.5, ["Und deine", "Lücke?", "Die schließt sich", "einfach."]),
    (50.5, 55.5, ["Euer Zug", "fährt sicher", "weiter."]),
    (55.5, 60.0, ["Deshalb", "haben Schienen", "bis heute", "Lücken."]),
]


def untertitel_liste():
    out = []
    for (a, b, woerter) in EINST:
        n = len(woerter)
        a2, b2 = a + 0.15, b - 0.2
        # Länge nach Zeichen gewichtet
        g = [max(4, len(w)) for w in woerter]
        s = sum(g)
        t = a2
        for w, gg in zip(woerter, g):
            d = (b2 - a2) * gg / s
            out.append((round(t, 3), round(t + d, 3), w))
            t += d
    return out


# ======================= Szene aufbauen =======================
def szene_leeren():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def render_einstellungen(sc):
    sc.render.engine = 'BLENDER_EEVEE'
    sc.render.resolution_x = 1080
    sc.render.resolution_y = 1920
    sc.render.resolution_percentage = int(100 * SKALA)
    sc.render.fps = FPS
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGB'
    sc.render.film_transparent = False
    e = sc.eevee
    for k, v in (("taa_render_samples", SAMPLES), ("use_raytracing", True), ("use_shadows", True), ("shadow_ray_count", 2),
                 ("shadow_step_count", 8), ("use_fast_gi", True), ("fast_gi_method", 'GLOBAL_ILLUMINATION'), ("use_volumetric_shadows", False),
                 ("shadow_resolution_scale", 1.0), ("clamp_surface_indirect", 10.0)):
        try:
            setattr(e, k, v)
        except Exception as ex:
            print("eevee", k, ex)
    try:
        e.ray_tracing_options.resolution_scale = '2'
        e.ray_tracing_options.screen_trace_quality = 0.5
    except Exception as ex:
        print("rt", ex)
    vs = sc.view_settings
    vs.view_transform = 'AgX'
    for look in ("AgX - Punchy", "Punchy", "AgX - Medium High Contrast"):
        try:
            vs.look = look
            break
        except Exception:
            pass
    vs.exposure = 0.4
    try:
        sc.render.filter_size = 1.2
    except Exception:
        pass


class Licht:
    def __init__(self, sc):
        w = bpy.data.worlds.new("Welt")
        sc.world = w
        try:
            w.use_nodes = True
        except Exception:
            pass
        nt = w.node_tree
        nt.nodes.clear()
        out = nt.nodes.new('ShaderNodeOutputWorld')
        tc = N(nt, 'ShaderNodeTexCoord')
        mp = N(nt, 'ShaderNodeMapping')
        L(nt, tc.outputs['Generated'], mp.inputs['Vector'])
        self.mp = mp
        self.env = N(nt, 'ShaderNodeTexEnvironment')
        L(nt, mp.outputs[0], self.env.inputs['Vector'])
        self.bilder = {"tag": bild("kloofendal_48d_partly_cloudy_puresky_2k.hdr"), "abend": bild("the_sky_is_on_fire_2k.hdr")}
        self.env.image = self.bilder["tag"]
        hsv = N(nt, 'ShaderNodeHueSaturation', Saturation=1.55, Value=1.0)
        L(nt, self.env.outputs['Color'], hsv.inputs['Color'])
        self.hsv = hsv
        tint = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
        tint.inputs['Factor'].default_value = 1.0
        L(nt, hsv.outputs[0], tint.inputs[6])
        tint.inputs[7].default_value = (0.8, 0.92, 1.25, 1)
        self.tint = tint
        bg_cam = N(nt, 'ShaderNodeBackground', Strength=1.0)
        L(nt, tint.outputs[2], bg_cam.inputs['Color'])
        bg_licht = N(nt, 'ShaderNodeBackground', Strength=0.9)
        L(nt, self.env.outputs['Color'], bg_licht.inputs['Color'])
        self.bg_cam, self.bg_licht = bg_cam, bg_licht
        lp = N(nt, 'ShaderNodeLightPath')
        mx = N(nt, 'ShaderNodeMixShader')
        L(nt, lp.outputs['Is Camera Ray'], mx.inputs['Fac'])
        L(nt, bg_licht.outputs[0], mx.inputs[1])
        L(nt, bg_cam.outputs[0], mx.inputs[2])
        L(nt, mx.outputs[0], out.inputs['Surface'])
        sl = bpy.data.lights.new("Sonne", 'SUN')
        sl.energy = 4.5
        sl.angle = math.radians(1.2)
        self.sonne_l = sl
        self.sonne = bpy.data.objects.new("Sonne", sl)
        sc.collection.objects.link(self.sonne)
        self.modus = None

    def setze(self, modus, richtung=None):
        """tag / hitze / abend / innen"""
        if modus == self.modus and richtung is None:
            return
        self.modus = modus
        if modus in ("tag", "hitze", "innen"):
            self.env.image = self.bilder["tag"]
            self.bg_licht.inputs['Strength'].default_value = 0.85 if modus != "hitze" else 1.0
            self.bg_cam.inputs['Strength'].default_value = 1.0 if modus != "hitze" else 1.15
            self.tint.inputs[7].default_value = (0.8, 0.92, 1.25, 1) if modus != "hitze" else (1.05, 0.95, 0.9, 1)
            self.sonne_l.energy = 4.6 if modus != "hitze" else 6.5
            self.sonne_l.color = (1.0, 0.93, 0.82) if modus != "hitze" else (1.0, 0.88, 0.66)
            for d in DUNST:
                d.inputs[7].default_value = F("#a9b4e0") if modus != "hitze" else F("#e8c8a0")
        else:
            self.env.image = self.bilder["abend"]
            self.bg_licht.inputs['Strength'].default_value = 0.7
            self.bg_cam.inputs['Strength'].default_value = 1.0
            self.tint.inputs[7].default_value = (1.0, 0.95, 1.0, 1)
            self.sonne_l.energy = 3.2
            self.sonne_l.color = (1.0, 0.55, 0.28)
            for d in DUNST:
                d.inputs[7].default_value = F("#e89a80")
        if richtung is not None:
            self.richtung(richtung)

    def richtung(self, d):
        d = Vector(d).normalized()
        self.sonne.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        # HDRI so drehen, dass die helle Stelle grob zur Sonne passt
        az = math.atan2(-d.y, -d.x)
        self.mp.inputs['Rotation'].default_value = (0, 0, az)


class Kamera:
    def __init__(self, sc):
        cd = bpy.data.cameras.new("Kamera")
        cd.sensor_fit = 'VERTICAL'
        cd.sensor_height = 24.0
        cd.clip_start = 0.05
        cd.clip_end = 3000
        self.cd = cd
        self.ob = bpy.data.objects.new("Kamera", cd)
        sc.collection.objects.link(self.ob)
        sc.camera = self.ob

    def setze(self, pos, ziel, brennweite=24, blende=None, fokus=None, roll=0.0):
        self.ob.location = pos
        self.ob.rotation_euler = blick_rot(pos, ziel, roll)
        self.cd.lens = brennweite
        if blende:
            self.cd.dof.use_dof = True
            self.cd.dof.aperture_fstop = blende
            self.cd.dof.focus_distance = fokus if fokus else (Vector(ziel) - Vector(pos)).length
        else:
            self.cd.dof.use_dof = False


def bauen():
    szene_leeren()
    sc = bpy.context.scene
    render_einstellungen(sc)
    W.materialien()
    AKTIV["coll"] = sammlung("Welt")
    W.canyonwand("WandL", W.WAND_L, -1)
    W.canyonwand("WandR", W.WAND_R, +1)
    for i, (cx, cy, r, h) in enumerate([(820, 30, 60, 55), (980, -40, 80, 70), (760, 90, 40, 38), (-700, 20, 70, 60), (-900, -80, 90, 80)]):
        W.tafelberg("Tafelberg%d" % i, cx, cy, r, h)
    W.boden()
    W.felsbrocken()
    W.kakteen()
    A = {}
    A["schienenA"], A["schienenB"] = W.gleise()
    A["schwellenBBuckel"] = bpy.data.objects["SchwellenBBuckel"]
    W.bruecke()
    AKTIV["coll"] = sammlung("Dinge")
    A["schild"] = W.schild(["PERFEKTE SCHIENE", "OHNE LÜCKEN!"], (17.0, GLEIS_B_Y + 3.4, 0), 0.0)
    A["thermo"] = W.Thermometer((5.0, -2.7, 0), 0.0)
    A["saege"] = W.Saege()
    # Reststück, das beim Sägen herausfällt (linke Schiene, y=+0.70, an der Lücke x=0)
    import bmesh
    b = W.bm_profil_x(W.PROFIL, -LUECKE / 2 + 0.004, LUECKE / 2 - 0.004)
    A["rest"] = obj_aus_bm("Reststueck", b, W.MAT["stahl"])
    # Späne / Funken
    A["spaene"] = []
    for i in range(36):
        b = bm_box(0.012, 0.012, 0.012)
        o = obj_aus_bm("Span%d" % i, b, W.MAT["funke"])
        o.hide_render = True
        A["spaene"].append(o)
    A["zeitung"] = W.zeitung()
    AKTIV["coll"] = sammlung("Zuege")
    A["zugA"] = W.Zug("ZugA", kessel="#22303a", akzent="#b8282a", wagen="#2a6a4a", dach="#3a2a24", schrift="WÜSTEN-BAHN", wagen_n=2, y=GLEIS_A_Y)
    A["zugB"] = W.Zug("ZugB", kessel="#2a1a3a", akzent="#7a2aa8", wagen="#4a2266", dach="#2a1a2a", gold="#ffd23a", schrift="PERFEKT-EXPRESS", wagen_n=2, y=GLEIS_B_Y)
    AKTIV["coll"] = sammlung("Bahnhof")
    W.bahnhof()
    AKTIV["coll"] = sammlung("Salon")
    A["salon"] = W.salon()
    AKTIV["coll"] = sammlung("Figuren")
    A["fig"] = FG.figuren_bauen()
    # Teespritzer
    b = bm_ico(1.0, 3)
    for v in b.verts:
        a = math.atan2(v.co.z, v.co.x)
        rr = 1 + 0.18 * math.sin(a * 3 + 1) + 0.12 * math.sin(a * 7 + 2) + 0.08 * math.sin(a * 11)
        v.co.x *= 0.15 * rr
        v.co.z *= 0.12 * rr
        v.co.y *= 0.03
    A["spritzer"] = obj_aus_bm("Teespritzer", b, W.MAT["tee"], glatt=True)
    A["spritzer"].hide_render = True
    AKTIV["coll"] = None
    A["licht"] = Licht(sc)
    A["kam"] = Kamera(sc)
    return sc, A


# ======================= Hilfen =======================
def update():
    bpy.context.view_layer.update()


def greife(fig, r, ziel):
    """Einfache IK: Arm so drehen, dass die Hand 'ziel' (Welt) erreicht. Gibt (vor, seit, beuge) zurück und setzt es."""
    idx = 0 if r else 1
    sp, el, ha = fig.arme[idx]
    sgn = -1 if r else 1
    update()
    Mp = sp.parent.matrix_world @ Matrix.Translation(sp.location)
    lz = Mp.inverted() @ Vector(ziel)
    def fk(v, s, b):
        Rs = Euler((-v, -sgn * s, 0), 'XYZ').to_matrix()
        Re = Euler((-b, 0, 0), 'XYZ').to_matrix()
        return Rs @ (Vector((0, 0, -0.27)) + Re @ Vector((0, 0, -0.27)))
    best = [0.6, 0.15, 0.6]
    fb = (fk(*best) - lz).length
    step = 0.5
    for _ in range(200):
        bes = False
        for i in range(3):
            for d in (step, -step):
                c = list(best)
                c[i] += d
                c[2] = max(0.0, min(2.7, c[2]))
                c[1] = max(-0.4, min(2.8, c[1]))
                f = (fk(*c) - lz).length
                if f < fb - 1e-6:
                    best, fb = c, f
                    bes = True
        if not bes:
            step *= 0.5
            if step < 0.002:
                break
    sp.rotation_euler = (-best[0], -sgn * best[1], 0)
    el.rotation_euler = (-best[2], 0, 0)
    return best


def hand(fig, r=True):
    update()
    return fig.arme[0 if r else 1][2].matrix_world.translation.copy()


def alle_aus(A):
    for f in A["fig"].values():
        f.sichtbar(False)
    A["zugA"].setze(0, 0, sichtbar=False)
    A["zugB"].setze(0, 0, sichtbar=False)
    A["saege"].g.hide_render = True
    for o in A["saege"].g.children_recursive:
        o.hide_render = True
    A["rest"].hide_render = True
    for o in A["spaene"]:
        o.hide_render = True
    zg = A["zeitung"]
    zg.hide_render = True
    for o in zg.children_recursive:
        o.hide_render = True
    A["spritzer"].hide_render = True


def zeige(ob, an=True):
    ob.hide_render = not an
    for o in ob.children_recursive:
        o.hide_render = not an


def huepfer(xw, gaps):
    """Absenkung eines Rades an Stelle xw durch die nächste Lücke."""
    k = round(xw / TEIL)
    d = xw - k * TEIL
    return 0.045 * math.exp(-(d / 0.3) ** 2) * gaps


def hubs_A(x, gaps=1.0):
    h = {}
    h["lok"] = -max(huepfer(x - 2.0, gaps), huepfer(x - 3.75, gaps), huepfer(x - 5.5, gaps), huepfer(x - 0.6, gaps))
    h["lok_neig"] = 0.01 * (huepfer(x - 0.6, gaps) - huepfer(x - 5.5, gaps))
    h["tender"] = -max(huepfer(x - 8.9, gaps), huepfer(x - 10.9, gaps))
    for i in range(2):
        x0 = x - 12.6 - i * 13.0
        a = max(huepfer(x0 - 1.2, gaps), huepfer(x0 - 2.6, gaps))
        b = max(huepfer(x0 - 9.0, gaps), huepfer(x0 - 10.4, gaps))
        h["w%d" % i] = -max(a, b) * 1.2
        h["wn%d" % i] = 0.012 * (a - b)
    return h


def spaene_setzen(A, t, an, p, richtung=Vector((0, 1, 0)), farbe_fun=None, menge=36, speed=1.0):
    for i, o in enumerate(A["spaene"]):
        o.active_material = W.MAT["funke"]
        if not an or i >= menge:
            o.hide_render = True
            continue
        u = ((t * 2.7 * speed + i / menge * 1.0) % 1.0)
        r1 = math.sin(i * 12.9898) * 43758.5453
        r1 -= math.floor(r1)
        r2 = math.sin(i * 78.233) * 12345.678
        r2 -= math.floor(r2)
        v = Vector(((r1 - 0.5) * 1.2, richtung.y * (0.4 + r2) + (r2 - 0.5) * 0.3, 0.9 + r1 * 0.8)) * speed
        o.hide_render = False
        o.location = Vector(p) + v * u * 0.7 + Vector((0, 0, -2.2 * (u * 0.7) ** 2))
        o.scale = (1, 1, 1)


# ======================= Einstellungen =======================
def einst_index(t):
    for i, (a, b, _) in enumerate(EINST):
        if a <= t < b:
            return i
    return len(EINST) - 1


def richt(von, ziel):
    """Drehung, damit eine Figur bei 'von' nach 'ziel' schaut (Vorderseite = lokal -Y)."""
    return math.atan2(ziel[0] - von[0], -(ziel[1] - von[1]))


def standard_pose(f, **kw):
    f.sichtbar(True)
    f.pose(**kw)


def zustand(A, t):
    fig = A["fig"]
    du, chef, reich = fig["du"], fig["chef"], fig["reich"]
    K, Li = A["kam"], A["licht"]
    alle_aus(A)
    W.luecke_setzen(A["schienenA"], LUECKE)
    A["schienenB"].data.shape_keys.key_blocks["Schlange"].value = 0.0
    A["schwellenBBuckel"].data.shape_keys.key_blocks["Schlange"].value = 0.0
    W.MAT["stahlB"].node_tree.nodes["Glut"].outputs[0].default_value = 0.0
    chef_farbe = "#fbfaf7"
    FG.TOON  # noqa
    toon_farbe("ChefKopf", chef_farbe)
    sal = A["salon"]
    i = einst_index(t)
    zeige(A["schild"], i >= 2)
    salon_an = i == 3 or (i == 4 and t >= 22.0) or (i == 9 and t >= 45.0)
    bpy.data.collections["Salon"].hide_render = not salon_an
    bpy.data.collections["Bahnhof"].hide_render = i != 5
    bpy.data.collections["Welt"].hide_render = salon_an or i == 5
    for k in range(5):
        bpy.data.objects["Tafelberg%d" % k].hide_render = i >= 11
    a, b, _ = EINST[i]
    u = (t - a) / (b - a)
    yl = GLEIS_A_Y + SCHIENE_Y   # linke Schiene (die gesägt wird)

    if i == 0:   # ---------------- Sägen ----------------
        Li.setze("tag", (-0.55, 0.45, -0.62))
        K.setze(vmisch((-2.5, 0.45, 1.15), (-2.05, 0.6, 1.1), glatt(u)), (0.15, 1.25, 0.8), 26, 2.8)
        sagen = t < 3.4
        s_pos = Vector((0.0, yl + 0.2 + 0.11 * math.sin(t * 2 * math.pi * 2.1), OK + 0.06 - 0.17 * anteil(t, 0.2, 3.3)))
        if not sagen:
            s_pos = Vector((0.12, yl + 0.45, OK + 0.25 + 0.5 * glatt(anteil(t, 3.4, 4.2))))
        # Du kniet neben der Schiene (außen, y=+1.5) und blickt zur Schiene
        hocke = 0.38
        du.sichtbar(True)
        du.gesicht("neutral" if t < 3.5 else "verschmitzt")
        du.pose(pos=(0.25, 1.48, 0), dreh=math.radians(-38), hocke=hocke, lehne=0.4 if sagen else 0.12,
                bein_l=(1.45, 1.5), bein_r=(-0.15, 1.85), kopf_nick=0.4 if sagen else -0.05, kopf_dreh=0.15 if sagen else -0.45)
        zeige(A["saege"].g, True)
        A["saege"].g.location = s_pos
        A["saege"].g.rotation_euler = (0, 0, math.radians(90))   # Blatt quer zur Schiene, Griff außen
        # Griff liegt bei lokal x≈-0.07 → Welt y = s_pos.y - 0.07 (nach Drehung um 90° zeigt +x lokal nach +y)
        griff = s_pos + Vector((0, 0.11, 0.02))
        A["saege"].g.rotation_euler = (0, 0, math.radians(-90))
        greife(du, True, griff)
        greife(du, False, s_pos + Vector((0.0, -0.12, 0.26)))
        # Reststück: liegt in der Lücke, fällt nach dem Durchsägen heraus
        A["rest"].hide_render = False
        if t < 3.4:
            A["rest"].location = (0, yl, W.OK_SCHIENE)
            A["rest"].rotation_euler = (0, 0, 0)
        else:
            v = anteil(t, 3.4, 4.0)
            A["rest"].location = (0.02 + 0.15 * v, yl - 0.35 * v, W.OK_SCHIENE - 0.4 * v * v + 0.08 * math.sin(math.pi * v))
            A["rest"].rotation_euler = (1.6 * v, 0.4 * v, 0.3 * v)
            if v >= 1:
                A["rest"].location = (0.17, yl - 0.38, W.BETT_H + 0.03)
                A["rest"].rotation_euler = (1.57, 0.4, 0.3)
        spaene_setzen(A, t, sagen and t > 0.3, (0.0, yl, OK - 0.02), Vector((0, -1, 0)), menge=28)
        # unser Zug wartet weit hinten mit Licht
        A["zugA"].setze(150, t, rauch=0.6, richtung=-1, xfun=lambda te: 150)
        A["zugA"].lampe_licht.energy = 0

    elif i == 1:   # ---------------- Chef rastet aus ----------------
        Li.setze("tag", (-0.55, 0.45, -0.62))
        K.setze(vmisch((0.9, -2.1, 1.3), (0.95, -1.8, 1.32), glatt(u)), (0.95, 1.9, 1.3), 26, 3.2, 3.9)
        # Du steht auf
        st = glatt(anteil(t, 5.1, 5.9))
        du.sichtbar(True)
        du.gesicht("verschmitzt" if t < 7.8 else "neutral")
        du.pose(pos=(0.1, 1.62, 0), dreh=richt((0.1, 1.62), (1.6, -0.6)) * st + math.radians(-55) * (1 - st), hocke=0.38 * (1 - st),
                bein_l=(1.45 * (1 - st), 1.5 * (1 - st)), bein_r=(-0.15 * (1 - st), 1.85 * (1 - st)),
                arm_l=(0.1, 0.12, 0.2), arm_r=(0.1, 0.12, 0.2), kopf_nick=-0.08)
        # Chef stapft heran
        ankunft = 6.7
        g = anteil(t, 5.0, ankunft)
        p = vmisch((6.5, 2.6, 0), (1.55, 2.05, 0), g)
        chef.sichtbar(True)
        wut = anteil(t, 7.2, 9.0)
        chef.gesicht("boese" if t < 7.0 else "wuetend")
        toon_farbe("ChefKopf", tuple(mischen(a_, b_, glatt(wut)) for a_, b_ in zip(F("#fbfaf7"), F("#b06ad8"))))
        if t < ankunft:
            gp = FG.gehen(chef, (t - 5.0) * 2.4, 1.0)
            chef.pose(pos=p, dreh=richt(p, (0.1, 1.62)), lehne=0.12, **gp)
        else:
            sch = math.sin((t - ankunft) * 2 * math.pi * 3.0)
            chef.pose(pos=p, dreh=richt(p, (-0.6, -0.4)), lehne=0.2 + 0.04 * sch, kopf_nick=0.1 + 0.04 * sch,
                      arm_r=(0.3, 0.6, 1.9), arm_l=(2.6 + 0.25 * sch, 0.25, 0.3 + 0.2 * sch), huepf=0.02 * abs(sch) * (t > 7.2))
        # Säge liegt am Boden
        zeige(A["saege"].g, True)
        A["saege"].g.location = (0.45, 1.3, W.BETT_H + 0.08)
        A["saege"].g.rotation_euler = (math.radians(90), 0, math.radians(-60))
        A["rest"].hide_render = False
        A["rest"].location = (0.17, yl - 0.38, W.BETT_H + 0.03)
        A["rest"].rotation_euler = (1.57, 0.4, 0.3)

    elif i == 2:   # ---------------- Konkurrenz: perfekte Schiene ----------------
        Li.setze("tag", (-0.55, 0.45, -0.62))
        K.setze(vmisch((-1.9, -0.9, 2.0), (-1.2, -0.2, 2.0), glatt(u)), (14.5, 15.5, 2.6), 24, 5.6, 21.0)
        reich.sichtbar(True)
        reich.gesicht("stolz")
        reich.pose(pos=(13.2, 16.3, 0), dreh=richt((13.2, 16.3), (0, 0)) + 0.2, lehne=-0.08, kopf_nick=-0.15,
                   arm_r=(-0.3, 0.75, 2.2), arm_l=(0.25, 0.25, 0.4))
        du.sichtbar(True)
        du.gesicht("neutral")
        du.pose(pos=(0.25, 1.62, 0), dreh=richt((0.25, 1.62), (13, 16)), arm_l=(0.05, 0.1, 0.15), arm_r=(0.05, 0.1, 0.15))
        chef.sichtbar(True)
        chef.gesicht("boese")
        toon_farbe("ChefKopf", "#e8d0f0")
        chef.pose(pos=(1.75, 2.35, 0), dreh=richt((1.75, 2.35), (13, 16)), arm_r=(0.3, 0.6, 1.9), arm_l=(0.1, 0.25, 0.2))
        # Arbeiter der Konkurrenz legen eine lange Schiene – angedeutet durch den Express, der im Hintergrund steht
        A["zugB"].setze(95, t, rauch=0.7, richtung=-1, xfun=lambda te: 95)

    elif i == 3 or (i == 9 and t >= 45.0):   # ---------------- Salon der Konkurrenz ----------------
        Li.setze("innen", (-0.3, 0.6, -0.5))
        o = SALON
        tg = sal["tisch"]
        sal["samt"].node_tree.nodes  # noqa
        set_samt(sal, "#5a1a6a")
        v = 11.0
        sal["kulisse"].location.x = -((t * v) % 18.0)
        sitz = o + Vector((1.5 + 0.85, -1.5 + 0.55 + 0.35, 0))
        reich.sichtbar(True)
        tisch_z = 0.79
        tasse = sal["tasse"]
        tasse_ruhe = o + Vector((1.5 + 0.25, -1.5 + 0.55 - 0.05, tisch_z))
        reich.pose(pos=sitz, dreh=math.radians(-90) + 0.25, hocke=0.27, bein_l=(1.45, 1.45), bein_r=(1.45, 1.45), lehne=-0.05,
                   arm_l=(0.3, 0.15, 0.5))
        if i == 3:
            K.setze(vmisch(o + Vector((-0.55, -0.45, 1.3)), o + Vector((-0.3, -0.5, 1.28)), glatt(u)), o + Vector((2.3, -0.85, 1.1)), 28, 2.8, 2.75)
            # Tasse heben und trinken (16.0–18.2)
            heb = glatt(anteil(t, 15.6, 16.4)) * (1 - glatt(anteil(t, 17.8, 18.6)))
            reich.gesicht("stolz")
            mund = reich.kopf.matrix_world.translation if False else None
            update()
            kopfp = reich.kopf_ob.matrix_world.translation.copy()
            ziel = tasse_ruhe.lerp(kopfp + Vector((-0.3, -0.04, -0.14)), heb)
            tasse.parent = None
            tasse.location = ziel
            tasse.rotation_euler = (0, 0.5 * heb, 0)
            greife(reich, True, ziel + Vector((0.07, 0, 0.04)))
            reich.pose  # noqa
        else:
            # Notbremsung: Tee schwappt ins Gesicht
            K.setze(o + Vector((0.2, -0.55, 1.3)), o + Vector((2.35, -0.75, 1.25)), 30, 2.8, 2.1)
            sal["kulisse"].location.x = -((45.0 * v) % 18.0)
            reich.gesicht("schock")
            k = anteil(t, 45.0, 45.3)
            tasse.parent = None
            tasse.location = tasse_ruhe + Vector((0.12 * k, 0.0, 0.05 * math.sin(math.pi * k)))
            tasse.rotation_euler = (0, 1.4 * k, 0)
            reich.pose(pos=sitz, dreh=math.radians(-90) + 0.25, hocke=0.27, bein_l=(1.45, 1.45), bein_r=(1.45, 1.45),
                       lehne=-0.25 * k, arm_l=(1.2, 0.7, 0.6), arm_r=(1.2, 0.7, 0.6), kopf_nick=-0.15 * k)
            sp = A["spritzer"]
            sp.hide_render = t < 45.12
            update()
            kp = reich.rumpf.matrix_world
            sp.location = kp @ Vector((0.02, -0.19, 0.36))
            sp.rotation_euler = kp.to_euler()
            s = glatt(anteil(t, 45.12, 45.35))
            sp.scale = (1.1 * s, 1, 1.2 * s)
            spaene_setzen(A, t - 45.05, 45.05 < t < 45.6, kp @ Vector((0.05, -0.3, 0.4)), Vector((0, 1, 0)), menge=14, speed=0.6)
            for o in A["spaene"]:
                o.active_material = W.MAT["tee"]
                o.scale = (2.2, 2.2, 2.2)

    elif i == 4:   # ---------------- KLACK-KLACK ----------------
        Li.setze("tag", (-0.55, 0.45, -0.62))
        if t < 22.0:
            gx = 2 * TEIL
            v = 9.0
            xf = lambda tt: gx - v * (20.3 - tt)
            x = xf(t)
            K.setze((gx + 2.6, -2.6, 0.6), (gx - 5.0, 0.3, 1.5), 22, 4.0, 3.9)
            A["zugA"].setze(x, t, hubs=hubs_A(x), xfun=xf)
            A["zugA"].lampe_licht.energy = 0
        else:
            # unser Salon: Tasse des Chefs hüpft bei jedem Klack
            set_samt(sal, "#2a5a3a")
            Li.setze("innen", (-0.3, 0.6, -0.5))
            o = SALON
            v = 9.0
            sal["kulisse"].location.x = -((t * v) % 18.0)
            sitz = o + Vector((1.5 + 0.85, -1.5 + 0.55 + 0.35, 0))
            chef.sichtbar(True)
            chef.gesicht("boese")
            tasse = sal["tasse"]
            tasse.parent = None
            ruhe = o + Vector((1.5 + 0.25, -1.5 + 0.55 - 0.05, 0.79))
            st = 0.0
            for tk in (22.3, 22.75, 23.2):
                st = max(st, math.sin(math.pi * klemme((t - tk) / 0.22)) if t >= tk else 0)
            tasse.location = ruhe + Vector((0, 0, 0.05 * st))
            tasse.rotation_euler = (0.25 * st, 0.15 * st, 0.3 * st)
            sal["unter"].location = ruhe if False else sal["unter"].location
            K.setze(o + Vector((-0.45, -0.45, 1.3)), o + Vector((2.3, -0.85, 1.1)), 28, 2.8, 2.7)
            chef.pose(pos=sitz + Vector((0, 0, 0.015 * st)), dreh=math.radians(-90) + 0.25, hocke=0.27, bein_l=(1.45, 1.45), bein_r=(1.45, 1.45),
                      arm_l=(0.3, 0.15, 0.5), arm_r=(0.7, 0.2, 1.2), huepf=0.02 * st)

    elif i == 5:   # ---------------- Bahnhof: Stadt lacht ----------------
        Li.setze("tag", (-0.4, 0.5, -0.65))
        o = BAHNHOF
        K.setze(vmisch(o + Vector((2.75, 1.4, 2.0)), o + Vector((2.75, 0.9, 2.0)), glatt(u)), o + Vector((2.75, -3.4, 2.35)), 24, 3.5, 4.4)
        bz = 1.1
        lach = math.sin(t * 2 * math.pi * 2.6)
        for nm, p, d0 in (("cowboy", (-0.75, -3.75), -0.35), ("dame", (0.8, -3.95), 0.35), ("post", (-0.5, -4.75), -0.2),
                          ("opa", (0.75, -4.9), 0.25), ("junge", (-0.62, -2.75), -0.5)):
            f = fig[nm]
            f.sichtbar(True)
            f.gesicht("lachen")
            ph = lach if nm in ("cowboy", "opa") else math.sin(t * 2 * math.pi * 2.6 + 1.3)
            pos = o + Vector((p[0] + 2.75, p[1], bz))
            f.pose(pos=pos, dreh=math.pi + d0, lehne=-0.08 + 0.12 * ph, huepf=0.02 * abs(ph),
                   arm_r=(0.6, 0.35, 1.8), arm_l=(0.2 + 0.1 * ph, 0.3, 0.6), kopf_nick=-0.15 + 0.1 * ph)
        chef.sichtbar(True)
        chef.gesicht("boese")
        toon_farbe("ChefKopf", "#fbfaf7")
        cp = o + Vector((2.75, -3.25, bz))
        chef.pose(pos=cp, dreh=math.pi, kopf_nick=0.05)
        zg = A["zeitung"]
        zeige(zg, True)
        zg.location = cp + Vector((0.0, 0.42, 0.98))
        zg.rotation_euler = (-0.08, 0, math.pi)
        update()
        greife(chef, True, zg.matrix_world @ Vector((-0.3, 0.02, 0.05)))
        greife(chef, False, zg.matrix_world @ Vector((0.3, 0.02, 0.05)))

    elif i == 6:   # ---------------- Du weißt etwas ----------------
        Li.setze("tag", (-0.55, 0.45, -0.62))
        K.setze(vmisch((-0.95, 0.05, 0.86), (-0.8, 0.12, 0.82), glatt(u)), (0.1, 1.05, 0.78), 30, 2.2, 1.15)
        du.sichtbar(True)
        du.gesicht("verschmitzt" if t < 30.0 else "froh")
        nick = 0.12 * math.sin(max(0, t - 30.2) * 2 * math.pi * 1.6) * (t < 31.4)
        du.pose(pos=(0.3, 1.55, 0), dreh=math.radians(-40), hocke=0.38, lehne=0.25, bein_l=(1.45, 1.5), bein_r=(-0.15, 1.85),
                kopf_nick=-0.1 + nick, kopf_dreh=-0.25)
        zeig = glatt(anteil(t, 28.3, 28.9))
        greife(du, True, Vector((0.04, yl + 0.12, OK + 0.12)).lerp(Vector((0.1, 1.2, 0.6)), 1 - zeig))
        du.arme[1][0].rotation_euler = (-0.2, -0.15, 0)

    elif i == 7:   # ---------------- Juli, 48 Grad ----------------
        Li.setze("hitze", (0.45, 0.35, -0.82))
        K.setze(vmisch((4.2, -5.0, 0.55), (4.45, -4.5, 0.6), glatt(u)), (5.0, -2.7, 2.9), 24, 4.0)
        A["thermo"].setze(mischen(24, 48, glatt(anteil(t, 32.9, 35.4))))

    elif i == 8:   # ---------------- Schiene verbiegt sich ----------------
        Li.setze("hitze", (-0.35, 0.6, -0.72))
        K.setze(vmisch((28.5, GLEIS_B_Y - 2.6, 1.7), (30.5, GLEIS_B_Y - 2.3, 1.6), glatt(u)), (50.0, GLEIS_B_Y + 0.3, 0.5), 24, 5.6, 20.0)
        glut = glatt(anteil(t, 36.2, 38.4))
        W.MAT["stahlB"].node_tree.nodes["Glut"].outputs[0].default_value = glut
        sv = glatt(anteil(t, 38.3, 41.0))
        sv = sv + 0.06 * math.sin(anteil(t, 38.3, 41.6) * math.pi * 5) * (1 - anteil(t, 38.3, 41.6))
        A["schienenB"].data.shape_keys.key_blocks["Schlange"].value = sv
        A["schwellenBBuckel"].data.shape_keys.key_blocks["Schlange"].value = sv

    elif i == 9:   # ---------------- Zug der Konkurrenz bremst ----------------
        Li.setze("hitze", (-0.35, 0.6, -0.72))
        W.MAT["stahlB"].node_tree.nodes["Glut"].outputs[0].default_value = 1.0
        A["schienenB"].data.shape_keys.key_blocks["Schlange"].value = 1.0
        A["schwellenBBuckel"].data.shape_keys.key_blocks["Schlange"].value = 1.0
        stopp_x, v0, t0, tb = 69.0, 12.0, 42.0, 42.25
        T = 2 * (110 - stopp_x - v0 * (tb - t0)) / v0 if False else None
        # bis tb mit v0, dann gleichmäßig bremsen bis Stillstand bei stopp_x
        s_b = 88 - v0 * (tb - t0) - stopp_x
        dauer_b = 2 * s_b / v0
        def xf(tt):
            if tt < tb:
                return 88 - v0 * (tt - t0)
            tau = min(tt - tb, dauer_b)
            return 88 - v0 * (tb - t0) - (v0 * tau - 0.5 * (v0 / dauer_b) * tau * tau)
        x = xf(t)
        K.setze((59.0, -1.0, 2.2), (72.5, GLEIS_B_Y, 1.9), 20, None)
        brems = tb <= t < tb + dauer_b
        A["zugB"].setze(x, t, xfun=xf, richtung=-1, hubs={"lok_neig": -0.015 * brems, "lok": -0.02 * brems})
        if brems:
            update()
            spaene_setzen(A, t, True, (x + 2.0, GLEIS_B_Y - 0.75, OK + 0.02), Vector((0, -1, 0)), menge=36, speed=1.6)

    elif i == 10:   # ---------------- Lücke schließt sich ----------------
        Li.setze("hitze", (-0.55, 0.45, -0.62))
        K.setze(vmisch((-0.3, 0.42, 1.3), (-0.24, 0.46, 1.22), glatt(u)), (0.0, yl, OK), 38, 4.0)
        lu = mischen(LUECKE, 0.008, glatt(anteil(t, 46.6, 49.4)))
        W.luecke_setzen(A["schienenA"], lu)
        du.sichtbar(True)
        du.gesicht("froh" if t < 49.4 else "freude")
        du.pose(pos=(0.55, 2.2, 0), dreh=math.radians(-30), lehne=0.15, kopf_nick=0.3, arm_l=(0.05, 0.1, 0.1),
                arm_r=(1.3 * glatt(anteil(t, 49.0, 49.6)), 0.3, 1.6 * glatt(anteil(t, 49.0, 49.6))))

    elif i == 11:   # ---------------- Sonnenuntergang, Brücke ----------------
        Li.setze("abend", (-0.98, 0.15, -0.12))
        v = 16.0
        xf = lambda tt: 140 + v * (tt - 50.5)
        x = xf(t)
        K.setze(vmisch((207.0, -13.5, 2.6), (206.0, -12.0, 2.8), glatt(u)), (176.0, 2.0, 4.0), 24, None)
        A["zugA"].setze(x, t, hubs=hubs_A(x, 0.5), xfun=xf)
        A["zugA"].lampe_licht.energy = 400

    else:   # ---------------- Schluss: du und Chef ----------------
        Li.setze("abend", (-0.98, 0.15, -0.12))
        K.setze(vmisch((210.4, -4.7, 1.2), (210.9, -4.4, 1.25), glatt(u)), (214.5, -2.7, 1.5), 28, 2.8)
        v = 16.0
        xf = lambda tt: 140 + v * (tt - 50.5)
        A["zugA"].setze(xf(t), t, hubs=hubs_A(xf(t), 0.5), xfun=xf)
        du.sichtbar(True)
        du.gesicht("stolz" if t < 57.3 else "lachen")
        du.pose(pos=(214.0, -2.6, 0), dreh=richt((214.0, -2.6), (210.5, -4.6)) + 0.25, arm_l=(0.05, 0.1, 0.15), arm_r=(0.05, 0.1, 0.15), kopf_nick=-0.05)
        chef.sichtbar(True)
        chef.gesicht("froh" if t < 57.0 else "lachen")
        toon_farbe("ChefKopf", "#fbfaf7")
        chef.pose(pos=(214.75, -3.0, 0), dreh=richt((214.75, -3.0), (210.5, -4.6)) - 0.35, arm_l=(0.1, 0.25, 0.3))
        auf = glatt(anteil(t, 56.0, 56.8))
        update()
        schulter = du.arme[1][0].matrix_world.translation + Vector((0.02, 0.0, 0.03))
        ruhe = chef.arme[0][0].matrix_world.translation + Vector((0.08, 0.0, -0.5))
        greife(chef, True, ruhe.lerp(schulter, auf) + Vector((0, 0, 0.02 * math.sin(t * 6) * auf)))


def set_samt(sal, farbe):
    m = sal["samt"]
    for n in m.node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs['Base Color'].default_value = F(farbe)
        if n.type == 'MIX' and n.blend_type == 'MULTIPLY':
            n.inputs[6].default_value = F(farbe)


# ======================= Untertitel-Bilder =======================
def untertitel_rendern():
    out = os.path.join(AUS, "untertitel")
    os.makedirs(out, exist_ok=True)
    szene_leeren()
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE'
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = int(100 * SKALA)
    sc.render.film_transparent = True
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGBA'
    sc.view_settings.view_transform = 'Standard'
    try:
        sc.eevee.taa_render_samples = 16
    except Exception:
        pass
    cd = bpy.data.cameras.new("UK")
    cd.type = 'ORTHO'
    cd.ortho_scale = 19.2
    co = bpy.data.objects.new("UK", cd)
    sc.collection.objects.link(co)
    sc.camera = co
    co.location = (0, 0, 10)
    weiss = emission("UTweiss", (1, 1, 1, 1), 1.0)
    schwarz = emission("UTschwarz", (0, 0, 0, 1), 1.0)
    liste = untertitel_liste()
    y = -(0.70 - 0.5) * 19.2
    zeilen = []
    for k, (a, b, w) in enumerate(liste):
        for o in list(sc.collection.objects):
            if o.type == 'FONT':
                bpy.data.objects.remove(o)
        gr = 0.74
        t1 = text("UT", w, gr, weiss, loc=(0, y, 0.02))
        t2 = text("UTr", w, gr, schwarz, loc=(0, y, 0.0))
        t2.data.offset = 0.038
        # Breite begrenzen
        update()
        breite = t1.dimensions.x
        if breite > 9.4:
            f = 9.4 / breite
            t1.data.size *= f
            t2.data.size *= f
            t2.data.offset *= f
        # weicher Schatten unter der Schrift
        t3 = text("UTs", w, t1.data.size, emission("UTsch", (0, 0, 0, 1), 1.0), loc=(0.05, y - 0.07, -0.01))
        t3.data.offset = t2.data.offset
        sc.render.filepath = os.path.join(out, "u_%03d.png" % k)
        bpy.ops.render.render(write_still=True)
        zeilen.append((a, b, "u_%03d.png" % k))
    # leeres Bild
    for o in list(sc.collection.objects):
        if o.type == 'FONT':
            bpy.data.objects.remove(o)
    sc.render.filepath = os.path.join(out, "leer.png")
    bpy.ops.render.render(write_still=True)
    # concat-Liste für ffmpeg
    with open(os.path.join(out, "liste.txt"), "w") as f:
        t = 0.0
        for (a, b, datei) in zeilen:
            if a > t + 0.001:
                f.write("file 'leer.png'\nduration %.3f\n" % (a - t))
            f.write("file '%s'\nduration %.3f\n" % (datei, b - a))
            t = b
        if t < DAUER:
            f.write("file 'leer.png'\nduration %.3f\n" % (DAUER - t))
        f.write("file 'leer.png'\n")
    print("Untertitel fertig:", len(zeilen))


# ======================= Hauptprogramm =======================
def main():
    if args and args[0] == "untertitel":
        untertitel_rendern()
        return
    if args and args[0] == "probe":
        sc, A = bauen()
        alle_aus(A)
        zeige(A["schild"], False)
        A["licht"].setze("tag", (-0.4, 0.5, -0.65))
        ordner = os.path.join(AUS, "probe")
        os.makedirs(ordner, exist_ok=True)
        namen = ["du", "chef", "reich", "cowboy", "dame", "post", "opa", "junge"]
        for k, nm in enumerate(namen):
            f = A["fig"][nm]
            f.sichtbar(True)
            f.gesicht(["verschmitzt", "wuetend", "stolz", "lachen", "froh", "neutral", "schock", "lachen"][k])
            f.pose(pos=(-60 + ((k % 4) - 1.5) * 0.8, -6.0 + (k // 4) * 1.6, 0), dreh=0.0)
        A["kam"].setze((-60, -11.5, 1.6), (-60, -5.6, 1.1), 22)
        sc.render.filepath = os.path.join(ordner, "figuren.png")
        bpy.ops.render.render(write_still=True)
        for f in A["fig"].values():
            f.sichtbar(False)
        A["zugA"].setze(-40, 0)
        A["zugB"].setze(-30, 0, richtung=-1)
        A["kam"].setze((-52, -8, 3.5), (-36, 7, 1.5), 22)
        sc.render.filepath = os.path.join(ordner, "zuege.png")
        bpy.ops.render.render(write_still=True)
        return
    von = int(args[0]) if len(args) > 0 else 1
    bis = int(args[1]) if len(args) > 1 else int(DAUER * FPS)
    schritt = int(args[2]) if len(args) > 2 else 1
    t0 = time.time()
    sc, A = bauen()
    print("Aufbau %.1f s" % (time.time() - t0))
    ordner = os.path.join(AUS, "frames")
    os.makedirs(ordner, exist_ok=True)
    nur = os.environ.get("NUR")   # Liste von Bildnummern, z. B. "1,150,300"
    bilder = [int(x) for x in nur.split(",")] if nur else list(range(von, bis + 1, schritt))
    for fr in bilder:
        ziel = os.path.join(ordner, "f_%04d.png" % fr)
        if os.path.exists(ziel) and not os.environ.get("NEU"):
            continue
        t = (fr - 1) / FPS
        tz = time.time()
        zustand(A, t)
        sc.frame_current = fr
        sc.render.filepath = ziel
        bpy.ops.render.render(write_still=True)
        print("BILD %d t=%.2f %.1f s" % (fr, t, time.time() - tz), flush=True)
    print("FERTIG %.1f s" % (time.time() - t0))


main()
