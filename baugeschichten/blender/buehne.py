# Bühne für die Baugeschichten ab Folge 2: Licht, Himmel, Kamera, Figuren-Hilfen, Untertitel und Hauptprogramm.
# Eine Folge braucht nur noch: EINST (Text mit **Schlüsselwort**), bauen() → (Szene, A) und zustand(A, t).
# Folge 1 (film_museum.py) hat diese Teile noch in der eigenen Datei und bleibt unverändert.
#
#   film = Film("zebraschiff", EINST, "folge02-zebraschiff", bauen, zustand)   → film.main()
#
# Aufruf der Folge:  Blender -b -P film_….py -- [von] [bis]    (Bilder → AUS/frames/f_0001.png …)
#                    Blender -b -P film_….py -- untertitel     (Untertitelbilder + ffmpeg-Liste)
#                    Blender -b -P film_….py -- titel          (Rohbild fürs Cover, Schrift mit baugeschichten/titelbild.py)
# Umgebung: TEX (HDRI-Ordner), AUS, SKALA (Test 0.25), SAMPLES, NEU=1, NUR=1,30,60 (einzelne Bilder)
import sys, os, math, time, json
HIER = os.path.dirname(os.path.abspath(__file__))
if HIER not in sys.path:
    sys.path.insert(0, HIER)
_wz = os.path.join(HIER, "..", "..", "block", "blender", "schiene")
if os.path.isdir(_wz) and _wz not in sys.path:
    sys.path.insert(1, _wz)   # werkzeug.py (im Repo); auf dem iMac liegt es im selben Ordner
import bpy
from mathutils import Vector, Matrix
import werkzeug as WZ
from werkzeug import F, N, L, AKTIV, blick_rot, bild, text, emission, DUNST
import figuren2d as FG
import takt

FPS = 30
SKALA = float(os.environ.get("SKALA", "1.0"))
SAMPLES = int(os.environ.get("SAMPLES", "48"))


# ======================= Rendern =======================
def render_einstellungen(sc, skala=None, samples=None):
    sc.render.engine = 'BLENDER_EEVEE'
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = int(100 * (skala or SKALA))
    sc.render.fps = FPS
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGB'
    e = sc.eevee
    for k, v in (("taa_render_samples", samples or SAMPLES), ("use_raytracing", True), ("use_shadows", True), ("shadow_ray_count", 2),
                 ("shadow_step_count", 8), ("use_fast_gi", True), ("fast_gi_method", 'GLOBAL_ILLUMINATION'), ("clamp_surface_indirect", 10.0)):
        try:
            setattr(e, k, v)
        except Exception as ex:
            print("eevee", k, ex)
    try:
        e.ray_tracing_options.resolution_scale = '2'
    except Exception:
        pass
    if os.environ.get("SCHNELL"):      # Vorschau nur für den Bildaufbau (Container ohne Grafikkarte)
        for k, v in (("use_raytracing", False), ("use_fast_gi", False), ("shadow_ray_count", 1), ("shadow_step_count", 1), ("shadow_resolution_scale", 0.25)):
            setattr(e, k, v)
    sc.view_settings.view_transform = 'Standard'
    try:
        sc.view_settings.look = 'None'
    except Exception:
        pass
    sc.view_settings.exposure = float(os.environ.get("BELICHTUNG", "0.0"))
    sc.render.filter_size = 1.2


# ======================= Licht und Himmel =======================
class Licht:
    """Himmel-HDRI (Kamera kräftig, Licht natürlich) + Sonne. Neu gegenüber Folge 1:
    - Die Sonne im HDRI wird für das Licht auf höchstens 8 gekappt. Sonst holt sich EEVEE daraus eine zweite Sonne
      mit eigenen Schatten (doppelte Schatten, helle Flecken – Fund aus Folge 1).
    - farbhimmel(): gemalter Verlaufshimmel (Dunst, Abendgold) statt HDRI, stufenlos mischbar."""

    def __init__(self, sc, sonne=3.9, welt=0.8, saettigung=2.1, himmel=1.0, toenung=(0.66, 0.86, 1.25)):
        w = bpy.data.worlds.new("Welt")
        sc.world = w
        nt = w.node_tree
        nt.nodes.clear()
        out = nt.nodes.new('ShaderNodeOutputWorld')
        tc = N(nt, 'ShaderNodeTexCoord')
        self.mp = mp = N(nt, 'ShaderNodeMapping')
        L(nt, tc.outputs['Generated'], mp.inputs['Vector'])
        env = N(nt, 'ShaderNodeTexEnvironment')
        env.image = bild("kloofendal_48d_partly_cloudy_puresky_2k.hdr")
        L(nt, mp.outputs[0], env.inputs['Vector'])
        hsv = N(nt, 'ShaderNodeHueSaturation', Saturation=float(os.environ.get("HIMMEL_SAETTIGUNG", str(saettigung))), Value=1.0)
        L(nt, env.outputs['Color'], hsv.inputs['Color'])
        tint = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
        tint.inputs['Factor'].default_value = 1.0
        L(nt, hsv.outputs[0], tint.inputs[6])
        tint.inputs[7].default_value = tuple(toenung) + (1,)
        # gemalter Himmel: drei Farben nach der Höhe (Horizont, Mitte, oben)
        sep = N(nt, 'ShaderNodeSeparateXYZ')
        L(nt, tc.outputs['Generated'], sep.inputs[0])
        self.rampe = N(nt, 'ShaderNodeValToRGB')
        el = self.rampe.color_ramp.elements
        el[0].position, el[1].position = 0.0, 0.62
        el.new(0.2)
        L(nt, sep.outputs['Z'], self.rampe.inputs[0])
        self.misch_kam = N(nt, 'ShaderNodeMix', _data_type='RGBA')
        L(nt, tint.outputs[2], self.misch_kam.inputs[6])
        L(nt, self.rampe.outputs[0], self.misch_kam.inputs[7])
        self.bg_cam = N(nt, 'ShaderNodeBackground', Strength=1.0)
        self.himmel = float(os.environ.get("HIMMEL", str(himmel)))        # Helligkeit des sichtbaren Himmels (0,75 ≈ Zielblau #0567bd)
        L(nt, self.misch_kam.outputs[2], self.bg_cam.inputs['Color'])
        # Licht: HDRI gekappt
        kappe = N(nt, 'ShaderNodeVectorMath', _operation='MINIMUM')
        kappe.inputs[1].default_value = (8.0, 8.0, 8.0)
        L(nt, env.outputs['Color'], kappe.inputs[0])
        self.misch_licht = N(nt, 'ShaderNodeMix', _data_type='RGBA')
        L(nt, kappe.outputs[0], self.misch_licht.inputs[6])
        L(nt, self.rampe.outputs[0], self.misch_licht.inputs[7])
        self.welt = float(os.environ.get("WELTLICHT", str(welt)))
        self.bg_licht = N(nt, 'ShaderNodeBackground', Strength=self.welt)
        L(nt, self.misch_licht.outputs[2], self.bg_licht.inputs['Color'])
        lp = N(nt, 'ShaderNodeLightPath')
        mx = N(nt, 'ShaderNodeMixShader')
        L(nt, lp.outputs['Is Camera Ray'], mx.inputs['Fac'])
        L(nt, self.bg_licht.outputs[0], mx.inputs[1])
        L(nt, self.bg_cam.outputs[0], mx.inputs[2])
        L(nt, mx.outputs[0], out.inputs['Surface'])
        sl = bpy.data.lights.new("Sonne", 'SUN')
        self.sonnenkraft = float(os.environ.get("SONNE", str(sonne)))
        sl.angle = math.radians(1.5)
        self.sl = sl
        self.sonne = bpy.data.objects.new("Sonne", sl)
        sc.collection.objects.link(self.sonne)
        self.dunst_original = None
        self.normal()

    def richtung(self, d):
        """d = Richtung, in die das Licht läuft. Der HDRI-Himmel dreht mit (seine Sonne steht passend)."""
        d = Vector(d).normalized()
        self.sonne.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        self.mp.inputs['Rotation'].default_value = (0, 0, math.atan2(-d.y, -d.x))

    def _dunst(self, farbe, f):
        if self.dunst_original is None or len(self.dunst_original) != len(DUNST):
            self.dunst_original = [tuple(m.inputs[7].default_value) for m in DUNST]
        for m, o in zip(DUNST, self.dunst_original):
            z = o if farbe is None else tuple(o[k] + (farbe[k] - o[k]) * f for k in range(3)) + (1,)
            if tuple(m.inputs[7].default_value) != z:
                m.inputs[7].default_value = z

    def normal(self):
        self.misch_kam.inputs['Factor'].default_value = 0.0
        self.bg_cam.inputs['Strength'].default_value = self.himmel
        self.misch_licht.inputs['Factor'].default_value = 0.0
        self.bg_licht.inputs['Strength'].default_value = self.welt
        self.sl.energy = self.sonnenkraft
        self.sl.color = (1.0, 0.95, 0.86)
        self._dunst(None, 0.0)

    def farbhimmel(self, f, horizont, mitte, oben, sonne=1.0, sonnenfarbe=(1.0, 0.95, 0.86), welt=None, dunst=None):
        """Himmel zu f (0…1) auf den gemalten Verlauf umblenden; sonne/welt = Lichtstärken bei f = 1 (Anteil vom Normalwert)."""
        el = self.rampe.color_ramp.elements
        el[0].color, el[1].color, el[2].color = F(horizont), F(mitte), F(oben)
        self.misch_kam.inputs['Factor'].default_value = f
        self.bg_cam.inputs['Strength'].default_value = self.himmel + (1.0 - self.himmel) * f
        self.misch_licht.inputs['Factor'].default_value = f
        self.sl.energy = self.sonnenkraft * (1 + (sonne - 1) * f)
        self.sl.color = tuple(a + (b - a) * f for a, b in zip((1.0, 0.95, 0.86), sonnenfarbe))
        self.bg_licht.inputs['Strength'].default_value = self.welt * (1 + ((welt if welt is not None else 1.0) - 1) * f)
        self._dunst(F(dunst or horizont), f)


class Kamera:
    def __init__(self, sc):
        cd = bpy.data.cameras.new("Kamera")
        cd.sensor_fit = 'VERTICAL'
        cd.sensor_height = 24.0
        cd.clip_start = 0.05
        cd.clip_end = 6000
        self.cd = cd
        self.ob = bpy.data.objects.new("Kamera", cd)
        sc.collection.objects.link(self.ob)
        sc.camera = self.ob

    def setze(self, pos, ziel, brennweite=24, blende=None, fokus=None, roll=0.0):
        self.ob.location = pos
        r = blick_rot(pos, ziel)
        if roll:
            r = (r.to_matrix() @ Matrix.Rotation(roll, 3, 'Z')).to_euler()
        self.ob.rotation_euler = r
        self.cd.lens = brennweite
        self.ob["ziel_abstand"] = float((Vector(fokus) - Vector(pos)).length if isinstance(fokus, (tuple, list, Vector)) else (fokus or (Vector(ziel) - Vector(pos)).length))   # für die automatische Tiefenunschärfe (werkzeug)
        self.ob["blende_film"] = float(blende or 0)
        if blende:
            self.cd.dof.use_dof = True
            self.cd.dof.aperture_fstop = blende
            self.cd.dof.focus_distance = fokus if fokus else (Vector(ziel) - Vector(pos)).length
        else:
            self.cd.dof.use_dof = False

    @property
    def pos(self):
        return self.ob.location

    def matrix(self):
        return Matrix.Translation(self.ob.location) @ self.ob.rotation_euler.to_matrix().to_4x4()


# ======================= Hilfen für die Szenen =======================
SOLL = {}   # gewünschte Sichtbarkeit der Requisiten in diesem Bild (erst am Ende anwenden, damit nichts hin und her schaltet)


def update():
    bpy.context.view_layer.update()


def welt(ob):
    """Weltmatrix aus der Elternkette selbst rechnen: spart je Bild mehrere Aktualisierungen der ganzen Szene (je 0,1–0,3 s)."""
    m = ob.matrix_basis.copy()
    p = ob.parent
    while p is not None:
        m = p.matrix_basis @ ob.matrix_parent_inverse @ m
        ob, p = p, p.parent
    return m


def setz(ob, h):
    if ob.hide_render != h:
        ob.hide_render = h


_KINDER = {}   # Unterobjekte je Gruppe (children_recursive sucht jedes Mal alle Objekte der Szene ab)


def zeige(ob, an=True):
    SOLL[ob] = not an
    k = _KINDER.get(ob)
    if k is None:
        k = _KINDER[ob] = list(ob.children_recursive)
    for o in k:
        SOLL[o] = not an


def anwenden(A):
    for ob, h in SOLL.items():
        setz(ob, h)
    SOLL.clear()
    for f in A["fig"].values():
        if not getattr(f, "_soll", False):
            f.sichtbar(False)


def szenen(alle, an):
    """Ganze Kulissen (Sammlungen) an- oder ausschalten: alle = alle Namen, an = sichtbare Namen."""
    for n in alle:
        setz(bpy.data.collections[n], n not in an)


def greife2d(fig, seite, ziel, beuge_aussen=True):
    """2D-IK in der Figurenebene: Hand der Seite (+1 = Bildrechts/l, -1 = Bildlinks/r) zum Weltpunkt ziel."""
    sp, el, ha = fig.arme[0 if seite < 0 else 1]
    lokal = welt(fig.becken).inverted() @ Vector(ziel)
    dx, dz = lokal.x - sp.location.x, lokal.z - sp.location.z
    l1, l2 = 0.42, 0.45
    d = max(1e-4, min(l1 + l2 - 1e-4, math.hypot(dx, dz)))
    phi = math.atan2(seite * dx, -dz)
    c = (d * d - l1 * l1 - l2 * l2) / (2 * l1 * l2)
    e = math.acos(max(-1.0, min(1.0, c)))
    if not beuge_aussen:
        e = -e
    a = phi - math.atan2(l2 * math.sin(e), l1 + l2 * math.cos(e))
    sp.rotation_euler = (0, -seite * a, 0)
    el.rotation_euler = (0, -seite * e, 0)
    return a, e


def hand_welt(fig, seite):
    return welt(fig.arme[0 if seite < 0 else 1][2]).translation.copy()


def figur(A, nm, pos, kam, ausdruck="neutral", blick=0.0, **pose):
    f = A["fig"][nm]
    f._soll = True
    f.sichtbar(True)
    f.ausdruck(ausdruck, pose.pop("mund_offen", None))
    f.blick(blick, pose.pop("hoch", 0.0))
    f.haende(*pose.pop("haende", ("faust", "faust")))
    sk = pose.pop("gross", 1.0)
    f.root.scale = (FG.K * f.skala * sk,) * 3
    if f.hut is not None:
        f.hut.location.z = getattr(f, "hut_z", 0.0)
        f.hut.rotation_euler = (0, 0, 0)
    f.pose(pos=pos, dreh_zu=kam.pos, **pose)
    return f


def figuren_aus(A):
    for f in A["fig"].values():
        f._soll = False
        f.root.scale = (FG.K * f.skala,) * 3
    FG.figurlicht((1, 1, 1))


def menge(A, plaetze, kam, t, huepf=0.0):
    """plaetze: Liste (x, y, z). Rest der Menge aus."""
    for i, e in enumerate(A["menge"]):
        if i < len(plaetze):
            p = plaetze[i]
            setz(e, False)
            ph = math.sin(t * 2 * math.pi * (1.6 + 0.3 * (i % 4)) + i)
            e.location = (p[0], p[1], p[2] + huepf * 0.06 * max(0, ph))
            e.rotation_euler = (0, 0, math.atan2(kam.pos[0] - p[0], -(kam.pos[1] - p[1])))
        else:
            setz(e, True)


# ======================= Untertitel =======================
# Mitte der Zeile, Anteil von oben; 0,70 wie im Vorbild. Nie tiefer als 0,765: Das untere Fünftel verdecken TikTok und Reels mit
# Text und Knöpfen (taeglich/MASTER.md Abschnitt 5, gefunden 30.12. vor dem Posten von Folge 1).
UT_HOEHEN = [0.70, 0.765, 0.635, 0.57, 0.50, 0.44, 0.38, 0.32, 0.26, 0.20, 0.14]


class Film:
    """Eine Folge: Takt nach der Stimme, Bilder, Untertitel."""

    def __init__(self, name, einst, folge_ordner, bauen, zustand, hindernisse=None, titelbild=None, stimme_ordner="stimme", stimme_datei="stimme.json"):
        self.name, self.bauen, self.zustand, self.titelbild = name, bauen, zustand, titelbild
        self.hindernisse = hindernisse        # Funktion A → Liste von Objekten, die kein Untertitel verdecken darf
        self.aus = os.environ.get("AUS", os.path.join(HIER, "ausgabe_" + name))
        self.stimme = takt.stimme_laden(HIER, folge_ordner, stimme_ordner, stimme_datei)
        self.schnitte = takt.schnitte(einst, self.stimme)
        # Ab hier zählt nur noch die Zeit im fertigen Video: eine Einstellung ist genau so lang wie ihre Zeile (+ Lücke)
        self.einst = [(a, b, txt) for (a, b, _), (_, _, txt) in zip(self.schnitte, einst)]
        self.dauer = self.schnitte[-1][1]

    def index(self, t):
        for i, (a, b, _) in enumerate(self.einst):
            if a <= t < b:
                return i
        return len(self.einst) - 1

    def wort(self, i, k, ende=False):
        """Sekunde im Bild i (ab Schnitt), in der das Wort Nr. k anfängt (oder endet)."""
        a, b, zs = self.schnitte[i]
        if self.stimme:
            w = self.stimme["zeilen"][i]["woerter"][k]
            return zs + w[1 if ende else 0] - a
        n = len(self.einst[i][2].split())
        k = k % n
        return (b - a) * (0.05 + 0.85 * (k + (1 if ende else 0)) / n)

    def mund(self, i, s):
        """Mundöffnung (0,15 … 1) zur Stimme: auf und zu, solange ein Wort klingt, sonst fast geschlossen."""
        n = len(self.einst[i][2].split())
        for k in range(n):
            w0, w1 = self.wort(i, k), self.wort(i, k, True)
            if w0 - 0.02 <= s <= w1:
                return 0.3 + 0.7 * abs(math.sin(math.pi * (s - w0) / 0.16 + 0.35))
        return 0.15

    def untertitel_liste(self):
        return takt.untertitel(self.einst, self.stimme, self.schnitte)

    def stelle(self, A, t):
        """Szene auf Sekunde t stellen (zweimal, damit Figuren und Arme die Kamera dieses Bildes kennen)."""
        self.zustand(A, t)
        SOLL.clear()
        self.zustand(A, t)
        anwenden(A)

    # ---------- Untertitel ----------
    def untertitel_hoehen(self):
        """Für jede Untertitelzeile eine Höhe wählen, auf der sie kein Gesicht und keine wichtige Schrift im Bild verdeckt."""
        from bpy_extras.object_utils import world_to_camera_view
        sc, A = self.bauen()
        cam = sc.camera

        def box(objs):
            xs, ys = [], []
            for o in objs:
                if o.type not in ('MESH', 'FONT') or o.hide_render:
                    continue
                for c in o.bound_box:
                    q = world_to_camera_view(sc, cam, o.matrix_world @ Vector(c))
                    if q.z <= 0:
                        return None
                    xs.append(q.x)
                    ys.append(1.0 - q.y)          # Anteil von oben
            if not xs:
                return None
            return min(xs), max(xs), min(ys), max(ys)

        hoehen = []
        for (a, b, stueck) in self.untertitel_liste():
            text_ = " ".join(w for w, g in stueck)
            breite = min(0.87, 0.025 * len(text_) + 0.02)
            x0, x1 = 0.5 - breite / 2, 0.5 + breite / 2
            boxen = []
            n = max(2, int((b - a) / 0.2) + 1)
            for k in range(n):
                self.stelle(A, a + (b - a) * k / (n - 1) - (min(0.05, (b - a) / 3) if k == n - 1 else 0.0))          # letzte 0,05 s nicht: dort ist oft schon der nächste Schnitt
                update()
                for f in A["fig"].values():
                    if getattr(f, "_soll", False):
                        bx = box([f.kopf_f] + [o for o in f.haare.children_recursive] + ([o for o in f.hut.children_recursive] if f.hut else []))
                        if bx:
                            boxen.append(bx)
                for ob in (self.hindernisse(A) if self.hindernisse else []):
                    objs = [o for o in [ob] + list(ob.children_recursive) if o.type in ('MESH', 'FONT') and not o.hide_render]
                    if objs and not any(c.hide_render for o in objs[:1] for c in o.users_collection):
                        bx = box(objs)
                        if bx:
                            boxen.append(bx)
            beste, beste_ueberlapp = UT_HOEHEN[0], None
            for h in UT_HOEHEN:
                y0, y1 = h - 0.032, h + 0.032
                ueber = 0.0
                for (bx0, bx1, by0, by1) in boxen:
                    ix = max(0.0, min(x1, bx1 + 0.01) - max(x0, bx0 - 0.01))
                    iy = max(0.0, min(y1, by1 + 0.01) - max(y0, by0 - 0.01))
                    ueber += ix * iy
                if ueber == 0.0:
                    beste, beste_ueberlapp = h, 0.0
                    break
                if beste_ueberlapp is None or ueber < beste_ueberlapp:
                    beste, beste_ueberlapp = h, ueber
            hoehen.append(beste)
            print("UT %5.2f–%5.2f  %-28s Höhe %.3f%s" % (a, b, text_[:28], beste, "" if beste_ueberlapp == 0.0 else "  (Rest-Überlappung %.4f)" % beste_ueberlapp), flush=True)
        out = os.path.join(self.aus, "untertitel")
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "hoehen.json"), "w") as f:
            json.dump(hoehen, f)
        return hoehen

    def untertitel_rendern(self):
        out = os.path.join(self.aus, "untertitel")
        os.makedirs(out, exist_ok=True)
        bpy.ops.wm.read_factory_settings(use_empty=True)
        WZ._fonts.clear()          # Schrift-Zwischenspeicher zeigt nach dem Zurücksetzen auf gelöschte Daten
        AKTIV["coll"] = None
        sc = bpy.context.scene
        sc.render.engine = 'BLENDER_EEVEE'
        sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
        sc.render.resolution_percentage = int(100 * SKALA)
        sc.render.film_transparent = True
        sc.render.image_settings.file_format = 'PNG'
        sc.render.image_settings.color_mode = 'RGBA'
        sc.view_settings.view_transform = 'Standard'
        sc.eevee.taa_render_samples = 16
        cd = bpy.data.cameras.new("UK")
        cd.type = 'ORTHO'
        cd.ortho_scale = 19.2
        co = bpy.data.objects.new("UK", cd)
        sc.collection.objects.link(co)
        sc.camera = co
        co.location = (0, 0, 10)
        weiss = emission("UTweiss", (1, 1, 1, 1), 1.0)
        gelb = emission("UTgelb", F("#ffe14a"), 1.0)
        schwarz = emission("UTschwarz", (0, 0, 0, 1), 1.0)
        schatten = emission("UTschatten", (0, 0, 0, 1), 1.0)
        hoehen_datei = os.path.join(out, "hoehen.json")
        hoehen = json.load(open(hoehen_datei)) if os.path.exists(hoehen_datei) else None
        zeilen = []
        for k, (a, b, stueck) in enumerate(self.untertitel_liste()):
            y = -((hoehen[k] if hoehen and k < len(hoehen) else 0.70) - 0.5) * 19.2
            for o in list(sc.collection.objects):
                if o.type == 'FONT':
                    bpy.data.objects.remove(o)
            s = " ".join(w for w, g in stueck)
            gr = 0.78
            t1 = text("UT", s, gr, weiss, loc=(0, y, 0.02))
            t1.data.materials.append(gelb)
            pos = 0
            for w, g in stueck:
                for ci in range(len(w)):
                    t1.data.body_format[pos + ci].material_index = 1 if g else 0
                pos += len(w) + 1
            t2 = text("UTr", s, gr, schwarz, loc=(0, y, 0.0))
            t2.data.offset = 0.06
            t3 = text("UTs", s, gr, schatten, loc=(0.06, y - 0.08, -0.01))
            t3.data.offset = 0.06
            bpy.context.view_layer.update()
            if t1.dimensions.x > 9.4:
                f = 9.4 / t1.dimensions.x
                for tt in (t1, t2, t3):
                    tt.data.size *= f
                t2.data.offset *= f
                t3.data.offset *= f
            sc.render.filepath = os.path.join(out, "u_%03d.png" % k)
            bpy.ops.render.render(write_still=True)
            zeilen.append((a, b, "u_%03d.png" % k))
        for o in list(sc.collection.objects):
            if o.type == 'FONT':
                bpy.data.objects.remove(o)
        sc.render.filepath = os.path.join(out, "leer.png")
        bpy.ops.render.render(write_still=True)
        with open(os.path.join(out, "liste.txt"), "w") as f:
            t = 0.0
            for (a, b, datei) in zeilen:
                if a > t + 0.001:
                    f.write("file 'leer.png'\nduration %.3f\n" % (a - t))
                f.write("file '%s'\nduration %.3f\n" % (datei, b - a))
                t = b
            if t < self.dauer:
                f.write("file 'leer.png'\nduration %.3f\n" % (self.dauer - t))
            f.write("file 'leer.png'\n")
        print("Untertitel fertig:", len(zeilen))

    # ---------- Hauptprogramm ----------
    def main(self):
        args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
        if args and args[0] == "untertitel":
            if not os.environ.get("UT_FEST"):
                self.untertitel_hoehen()
            self.untertitel_rendern()
            return
        if args and args[0] == "titel":          # Rohbild für das Cover → AUS/titel_roh.png
            sc, A = self.bauen()
            self.titelbild(A)
            SOLL.clear()
            self.titelbild(A)
            anwenden(A)
            os.makedirs(self.aus, exist_ok=True)
            sc.render.filepath = os.path.join(self.aus, "titel_roh.png")
            bpy.ops.render.render(write_still=True)
            print("BILD titel", flush=True)
            return
        von = int(args[0]) if len(args) > 0 else 1
        bis = int(args[1]) if len(args) > 1 else int(round(self.dauer * FPS))
        t0 = time.time()
        sc, A = self.bauen()
        print("Aufbau %.1f s" % (time.time() - t0), flush=True)
        ordner = os.path.join(self.aus, "frames")
        os.makedirs(ordner, exist_ok=True)
        nur = os.environ.get("NUR")
        bilder = [int(x) for x in nur.split(",")] if nur else list(range(von, bis + 1))
        for fr in bilder:
            ziel = os.path.join(ordner, "f_%04d.png" % fr)
            if os.path.exists(ziel) and not os.environ.get("NEU"):
                continue
            t = (fr - 1) / FPS
            tz = time.time()
            self.stelle(A, t)
            if os.environ.get("TROCKEN"):      # nur rechnen, nicht rendern: findet Programmfehler in Sekunden
                update()
                continue
            sc.frame_current = fr
            sc.render.filepath = ziel
            bpy.ops.render.render(write_still=True)
            print("BILD %d t=%.2f %.1f s" % (fr, t, time.time() - tz), flush=True)
            if nur and len(bilder) <= 150:          # Probebilder: kleine JPG-Kopie für die Durchsicht
                kl = os.path.join(self.aus, "klein")
                os.makedirs(kl, exist_ok=True)
                im = bpy.data.images.load(ziel)
                im.scale(540, 960)
                im.filepath_raw, im.file_format = os.path.join(kl, "%s_%04d.jpg" % (self.name, fr)), 'JPEG'
                im.save()
                bpy.data.images.remove(im)
        print("FERTIG %.1f s" % (time.time() - t0))
