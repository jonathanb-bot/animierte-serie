# Baugeschichten Folge 1 „Das Museum mit den Rohren außen“ – Hochkant-Short 1080×1920, 30 fps, 70 s.
# Plan: baugeschichten/folge01-museum/plan.md. Erst ohne Stimme (Jonathan 29.12.), Untertitel nach geplantem Text.
# Aufruf:  Blender -b -P film_museum.py -- [von] [bis]          (Bilder 1..2100 → AUS/frames/f_0001.png …)
#          Blender -b -P film_museum.py -- untertitel           (Untertitelbilder + ffmpeg-Liste)
# Umgebung: TEX (HDRI-Ordner), AUS, SKALA (Test 0.25), SAMPLES, NEU=1, NUR=1,30,60 (einzelne Bilder)
import sys, os, math, time, re, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_wz = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "block", "blender", "schiene")
if os.path.isdir(_wz):
    sys.path.insert(1, _wz)   # werkzeug.py (im Repo); auf dem iMac liegt es im selben Ordner
import bpy, bmesh
from mathutils import Vector, Matrix, Euler
import werkzeug as WZ
from werkzeug import F, N, L, AKTIV, sammlung, blick_rot, vmisch, glatt, ein, anteil, mischen, klemme, bild, text, emission, obj_aus_bm, bm_box, leer, DUNST
import werkzeug as _WZS; _WZS.STRUKTUR = float(os.environ.get("STRUKTUR", "0")); _WZS.FARBLOOK = float(os.environ.get("FARBLOOK", "0")); import figuren2d as _FG2; _FG2.STOFF = float(os.environ.get("STOFF", "0")); _WZS.TIEFE = float(os.environ.get("TIEFE", "0")); import takt as _TK; _TK.WOERTER = int(os.environ.get("UT_WOERTER", "3"))   # fertige Folge ohne Struktur/Farblook/Stoff/Tiefe, alte Untertitel (31.12.), damit nachgerenderte Bilder zu den alten passen
import welt_paris as W
import figuren2d as FG

FPS = 30
AUS = os.environ.get("AUS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ausgabe_museum"))
SKALA = float(os.environ.get("SKALA", "1.0"))
SAMPLES = int(os.environ.get("SAMPLES", "48"))
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []

# ======================= Einstellungen: (Start, Ende im Animationsplan, Text mit **Schlüsselwort**) =======================
# Fassung 3 (30.12.): neuer Text im Stil der viralen Vorbilder, am Stück gesprochen (Erzähler Stimme 2 „Kumpel“, Chef Gacrux, Rivale Rasalgethi).
# Die Zeiten sind die Plan-Zeiten der alten Fassung (darauf ist zustand() gebaut); ab 100 s stehen die neuen Einstellungen.
EINST = [
    (0.0, 3.3, "Wenn du mitten in Paris ein Museum baust und alle **Rohre** einfach nach **draußen** hängst,"),
    (100.0, 102.0, "erklärt dich erst mal die halbe Stadt für **verrückt**."),
    (3.3, 6.3, "Dabei läuft gerade ein **Wettrennen**: Zwei Firmen bauen um die Wette,"),
    (6.3, 9.6, "und der Gewinner kriegt die **größte** Kunstsammlung der Stadt."),
    (9.6, 12.4, "Und ausgerechnet du, der **jüngste** Ingenieur auf der ganzen Baustelle,"),
    (12.4, 16.8, "malst das Zeug auch noch **knallbunt** an: **Blau** für die Luft, **Gelb** für den Strom und **Grün** fürs Wasser."),
    (16.8, 19.0, "Blöd nur, dass genau jetzt dein **Chef** nach oben schaut,"),
    (19.0, 21.6, "und der läuft **lila** an wie eine **Aubergine**."),
    (21.6, 24.2, "Warum hängt mein **Klo** an der Fassade?!"),
    (24.2, 26.8, "Ganz ruhig, Chef, das ist nur das **Wasser**. Ist doch grün!"),
    (26.8, 30.6, "Gegenüber baut die Konkurrenz nämlich einen Palast aus **Marmor**,"),
    (110.0, 113.0, "und da sind alle Rohre schön brav in der Wand **versteckt**."),
    (30.6, 33.2, "Eine **Ölraffinerie**! Mitten in Paris!"),
    (33.2, 36.8, "Und natürlich wird der Palast auch noch **zuerst** fertig, mit Konfetti, mit Torte, mit allem."),
    (36.8, 39.6, "Und dein Museum? Das nennt die Zeitung nur noch: die **Rohrfabrik**."),
    (39.6, 42.6, "Aber dann kommt die Kunst. Und die Kunst ist ein zwölf Meter langer **Wal**."),
    (42.6, 45.4, "Blöd für den Palast, denn der Wal passt nicht zwischen die **Säulen**."),
    (45.4, 49.0, "Und es kommt noch besser: Im Winter platzt da drüben ein **Wasserrohr**, in der Wand, genau hinter dem **teuersten** Bild."),
    (49.0, 52.0, "Also müssen sie den ganzen schönen Marmor **aufstemmen** und den Laden **dichtmachen**."),
    (52.0, 54.4, "Bei dir platzt auch ein Rohr, also machst du auch dicht. Nee, **Spaß**!"),
    (54.4, 57.8, "Du stellst einfach eine **Leiter** an die Wand, schraubst kurz dran rum, und drinnen merkt es kein Mensch."),
    (57.8, 62.0, "Und weil innen kein einziges Rohr im Weg ist, hast du auf jeder Etage einen **riesigen Saal**, da passt sogar der **Wal** rein."),
    (62.0, 64.6, "Dein Chef hat plötzlich wieder eine ganz **normale** Farbe."),
    (64.6, 70.0, "Glückwunsch, du genialer Spinner: Du hast gerade das **Centre Pompidou** in Paris entworfen."),
    (120.0, 123.0, "Und jetzt folg mir, sonst wird dein Chef wieder **lila**."),
]
# Nummern, mit denen zustand() arbeitet: 0–21 wie in der alten Fassung, 22 = Stadt zeigt den Vogel, 23 = Rohre in der Wand, 24 = Chef wieder lila
PLAN = [(0.0, 3.3), (3.3, 6.3), (6.3, 9.6), (9.6, 12.4), (12.4, 16.8), (16.8, 19.0), (19.0, 21.6), (21.6, 24.2), (24.2, 26.8), (26.8, 30.6), (30.6, 33.2), (33.2, 36.8),
        (36.8, 39.6), (39.6, 42.6), (42.6, 45.4), (45.4, 49.0), (49.0, 52.0), (52.0, 54.4), (54.4, 57.8), (57.8, 62.0), (62.0, 64.6), (64.6, 70.0),
        (100.0, 102.0), (110.0, 113.0), (120.0, 123.0)]
PHASE = {22: 1, 23: 9, 24: 20}      # Bauzustand der neuen Einstellungen

# Takt nach der Stimme (baugeschichten/ausrichten.py → stimme3/stimme.json, am Stück gesprochen): jede Einstellung beginnt mit ihrem ersten Wort,
# die Animation wird je Einstellung gestreckt; wichtige Bildereignisse liegen genau auf ihrem Wort (TW).
import takt
_hier = os.path.dirname(os.path.abspath(__file__))
STIMME = None
if not os.environ.get("OHNE_STIMME"):
    import json as _json
    for _p in (os.path.join(_hier, "museum3_stimme.json"), os.path.join(_hier, "..", "folge01-museum", "stimme3", "stimme.json")):
        if os.path.exists(_p):
            STIMME = _json.load(open(_p))
            break
SCHNITTE = takt.schnitte(EINST, STIMME)
DAUER_NEU = SCHNITTE[-1][1]
DAUER = DAUER_NEU


def TW(i, wort, n=1, ende=False):
    """Plan-Zeit, in der in Einstellung i (Nummer aus PLAN) das Wort gesprochen wird."""
    k = next(k for k, e in enumerate(EINST) if e[0] == PLAN[i][0])
    return takt.t_wort(k + 1, wort, EINST, STIMME, SCHNITTE, n, ende)


def t_alt(t):
    return takt.t_alt(t, EINST, SCHNITTE)


def untertitel_liste():
    """Stücke zu 1–3 Wörtern mit Zeiten im fertigen Video (mit Stimme wortgenau, sonst geplant)."""
    return takt.untertitel(EINST, STIMME, SCHNITTE)


def untertitel_liste_geplant():
    """Text in Stücke zu 1–3 Wörtern (Satzzeichen trennen), Zeit nach Zeichen verteilt. Liefert (start, ende, [(wort, gelb)])."""
    out = []
    for (a, b, txt) in EINST:
        woerter = []
        gelb = False
        for tok in txt.split():
            g0 = tok.startswith("**") or tok.startswith("„**")
            w = tok.replace("**", "")
            woerter.append([w, gelb or g0])
            if "**" in tok:
                n = tok.count("**")
                if g0 and n == 1:
                    gelb = True
                elif not g0 and n == 1:
                    gelb = False
                    woerter[-1][1] = True
        stuecke, cur = [], []
        for w, g in woerter:
            cur.append((w, g))
            ende = w[-1] in ".,!?:“" or w.endswith("?!“")
            if len(cur) >= 3 or ende or (len(cur) == 2 and len(cur[0][0]) + len(w) > 16):
                stuecke.append(cur)
                cur = []
        if cur:
            stuecke.append(cur)
        a2, b2 = a + 0.12, b - 0.15
        gew = [max(5, sum(len(w) for w, _ in st)) for st in stuecke]
        s = sum(gew)
        t = a2
        for st, gg in zip(stuecke, gew):
            d = (b2 - a2) * gg / s
            out.append((round(t, 3), round(t + d, 3), st))
            t += d
    return out


# ======================= Aufbau =======================
def render_einstellungen(sc):
    sc.render.engine = 'BLENDER_EEVEE'
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = int(100 * SKALA)
    sc.render.fps = FPS
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGB'
    e = sc.eevee
    for k, v in (("taa_render_samples", SAMPLES), ("use_raytracing", True), ("use_shadows", True), ("shadow_ray_count", 2),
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
        for k, v in (("use_raytracing", False), ("use_fast_gi", False), ("shadow_ray_count", 1), ("shadow_step_count", 1), ("shadow_pool_size", '512'),
                     ("shadow_resolution_scale", 0.25), ("use_volumetric_shadows", False)):
            try:
                setattr(e, k, v)
            except Exception as ex:
                print("schnell", k, ex)
    sc.view_settings.view_transform = 'Standard'
    try:
        sc.view_settings.look = 'None'
    except Exception:
        pass
    sc.view_settings.exposure = float(os.environ.get("BELICHTUNG", "0.0"))
    sc.render.filter_size = 1.2


class Licht:
    def __init__(self, sc):
        w = bpy.data.worlds.new("Welt")
        sc.world = w
        nt = w.node_tree
        nt.nodes.clear()
        out = nt.nodes.new('ShaderNodeOutputWorld')
        tc = N(nt, 'ShaderNodeTexCoord')
        mp = N(nt, 'ShaderNodeMapping')
        L(nt, tc.outputs['Generated'], mp.inputs['Vector'])
        self.mp = mp
        env = N(nt, 'ShaderNodeTexEnvironment')
        env.image = bild("kloofendal_48d_partly_cloudy_puresky_2k.hdr")
        L(nt, mp.outputs[0], env.inputs['Vector'])
        hsv = N(nt, 'ShaderNodeHueSaturation', Saturation=float(os.environ.get("HIMMEL_SAETTIGUNG", "2.1")), Value=1.0)
        L(nt, env.outputs['Color'], hsv.inputs['Color'])
        tint = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
        tint.inputs['Factor'].default_value = 1.0
        L(nt, hsv.outputs[0], tint.inputs[6])
        tint.inputs[7].default_value = (0.66, 0.86, 1.25, 1)
        self.bg_cam = N(nt, 'ShaderNodeBackground', Strength=1.0)
        L(nt, tint.outputs[2], self.bg_cam.inputs['Color'])
        self.bg_licht = N(nt, 'ShaderNodeBackground', Strength=float(os.environ.get("WELTLICHT", "0.80")))
        kappe = N(nt, 'ShaderNodeVectorMath', _operation='MINIMUM')      # die Sonne im Himmelsbild gäbe sonst doppelte Schatten
        kappe.inputs[1].default_value = (8.0, 8.0, 8.0)
        L(nt, env.outputs['Color'], kappe.inputs[0])
        L(nt, kappe.outputs[0], self.bg_licht.inputs['Color'])
        lp = N(nt, 'ShaderNodeLightPath')
        mx = N(nt, 'ShaderNodeMixShader')
        L(nt, lp.outputs['Is Camera Ray'], mx.inputs['Fac'])
        L(nt, self.bg_licht.outputs[0], mx.inputs[1])
        L(nt, self.bg_cam.outputs[0], mx.inputs[2])
        L(nt, mx.outputs[0], out.inputs['Surface'])
        sl = bpy.data.lights.new("Sonne", 'SUN')
        sl.energy = float(os.environ.get("SONNE", "3.8"))
        sl.angle = math.radians(1.5)
        sl.color = (1.0, 0.95, 0.86)
        self.sonne = bpy.data.objects.new("Sonne", sl)
        sc.collection.objects.link(self.sonne)

    def richtung(self, d):
        d = Vector(d).normalized()
        self.sonne.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        self.mp.inputs['Rotation'].default_value = (0, 0, math.atan2(-d.y, -d.x))


class Kamera:
    def __init__(self, sc):
        cd = bpy.data.cameras.new("Kamera")
        cd.sensor_fit = 'VERTICAL'
        cd.sensor_height = 24.0
        cd.clip_start = 0.05
        cd.clip_end = 2000
        self.cd = cd
        self.ob = bpy.data.objects.new("Kamera", cd)
        sc.collection.objects.link(self.ob)
        sc.camera = self.ob

    def setze(self, pos, ziel, brennweite=24, blende=None, fokus=None):
        self.ob.location = pos
        self.ob.rotation_euler = blick_rot(pos, ziel)
        self.cd.lens = brennweite
        self.ob["ziel_abstand"] = float((Vector(fokus) - Vector(pos)).length if isinstance(fokus, (tuple, list, Vector)) else (fokus or (Vector(ziel) - Vector(pos)).length))   # für die automatische Tiefenunschärfe (werkzeug)
        self.ob["blende_film"] = float(blende or 0)
        if blende and not os.environ.get("SCHNELL"):
            self.cd.dof.use_dof = True
            self.cd.dof.aperture_fstop = blende
            self.cd.dof.focus_distance = fokus if fokus else (Vector(ziel) - Vector(pos)).length
        else:
            self.cd.dof.use_dof = False

    @property
    def pos(self):
        return self.ob.location


MENGE_ARTEN = [
    dict(oben="#e8402a", hose="#2a4674", haare="kurz", haarfarbe="#3a2a1a"),
    dict(oben="#f2c200", hose="#3a3a46", haare="bob", haarfarbe="#e3bb52"),
    dict(oben="#6a4ab8", hose="#2a2a36", hut="kappe", hutfarbe="#d8392b"),
    dict(oben="#2fa0d8", hose="#2a4674", haare="dutt", haarfarbe="#7a3b1a"),
    dict(oben="#f08aa8", hose="#4a3a5a", haare="bob", haarfarbe="#1e1a1a"),
    dict(oben="#3fa34d", hose="#5a4632", hut="muetze", hutfarbe="#2f5fa8"),
    dict(oben="#ff8a1e", hose="#6a4a2e", hut="helm"),
    dict(oben="#d8d2c8", hose="#3a3a46", haare="kranz", haarfarbe="#9a9792", brille=True),
]
MENGE_AUSDRUCK = ["lachen", "froh", "freude", "lachen", "froh", "freude", "lachen", "froh"]


def bauen():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    render_einstellungen(sc)
    W.materialien()
    A = {}
    AKTIV["coll"] = sammlung("Stadt")
    W.boden()
    A["fern"] = W.stadt_fern()
    A["haeuser"] = [W.hausreihe("ReiheL", -60, 80, (-72, 0, 0), math.radians(90), 1),
                    W.hausreihe("ReiheR", -80, 60, (72, 0, 0), math.radians(-90), 2),
                    W.hausreihe("ReiheN", -70, 70, (0, 64, 0), 0.0, 3),
                    W.hausreihe("ReiheS", -70, 70, (0, -76, 0), math.pi, 4)]
    A["baeume"] = [W.baum("Baum%d" % i, x, y, seed=i) for i, (x, y) in enumerate(
        [(-52, -14), (-52, -2), (-52, 10), (52, -14), (52, -2), (52, 10), (-44, -40), (44, -40), (-44, 40), (44, 40)])]
    for i, (x, y) in enumerate([(-38, 2), (38, 2), (-20, -12), (20, -12), (-8, 12), (30, 12)]):
        W.laterne("Laterne%d" % i, x, y)
    for i, (x, y, d) in enumerate([(-46, -8, math.pi / 2), (46, -8, -math.pi / 2), (-30, -16, 0), (26, -18, 0)]):
        W.bank("Bank%d" % i, x, y, d)
    AKTIV["coll"] = sammlung("Museum")
    A["mus"] = W.Rohrmuseum()
    A["kranM"] = W.Kran("KranM", 34, 30, 44, 36, math.radians(160))
    # Innenlicht: Flächenlampen unter der Decke (ohne Schatten), Erdgeschoss und doppelt hoher Saal; Decke leuchtet leicht selbst
    for (zl, en) in ((W.MUS_ETAGE - 1.2, float(os.environ.get("INNEN0", "160"))),
                     ((W.MUS_HALLE + 2) * W.MUS_ETAGE - 1.3, float(os.environ.get("INNEN1", "320")))):
        for x in (-18, -6, 6, 18):
            li = bpy.data.lights.new("MusInnen", 'AREA')
            li.energy = en
            li.size = 8.0
            li.use_shadow = False
            li.color = (1.0, 0.96, 0.9)
            lo = bpy.data.objects.new("MusInnen", li)
            bpy.context.scene.collection.children["Museum"].objects.link(lo)
            lo.location = (x, 32, zl)
    AKTIV["coll"] = sammlung("Palast")
    A["pal"] = W.Marmorpalast()
    A["kranP"] = W.Kran("KranP", -30, -48, 40, 32, math.radians(-20))
    AKTIV["coll"] = sammlung("Requisiten")
    A["lift"] = W.Hebebuehne("Hebebuehne")
    A["laster"] = W.Laster("Laster")
    A["wal"] = W.Wal("Wal")
    A["zeitung"] = W.Zeitung("Zeitung")
    A["torte"] = W.torte("Torte")
    A["konfetti"] = W.Konfetti("Konfetti")
    A["tauben"] = [W.Taube("Taube%d" % i) for i in range(10)]
    A["rampe"] = W.Rampe("Rampe")
    # Band + Schere + Leiter + Presslufthammer + Schraubenschlüssel + Farbroller
    A["band"] = leer("Band")
    for s in (-1, 1):
        obj_aus_bm("BandPfosten", WZ.bm_zyl(0.06, 0.06, 1.2, 10), W.M["gold"], parent=A["band"], loc=(s * 3.0, 0, 0.6))
    A["band_l"] = obj_aus_bm("BandL", bm_box(3.0, 0.03, 0.25, (1.5, 0, 0)), W.M["rot"], parent=A["band"], loc=(-3.0, 0, 1.05))
    A["band_r"] = obj_aus_bm("BandR", bm_box(3.0, 0.03, 0.25, (-1.5, 0, 0)), W.M["rot"], parent=A["band"], loc=(3.0, 0, 1.05))
    A["band_b"] = [obj_aus_bm("BandBoden", bm_box(1.9, 0.25, 0.02), W.M["rot"], parent=A["band"], loc=(s * 1.95, -0.12, 0.02)) for s in (-1, 1)]      # abgeschnittenes Stück liegt am Boden
    A["schere"] = leer("Schere")
    for s in (-1, 1):
        b = bm_box(0.7, 0.03, 0.08, (0.35, 0, 0))
        o = obj_aus_bm("Klinge", b, W.M["stahl_weiss"], parent=A["schere"], rot=(0, s * 0.25, 0))
        obj_aus_bm("Griff", WZ.bm_torus(0.1, 0.03, 16, 6, 'Y'), W.M["rot"], parent=A["schere"], loc=(-0.12, 0, s * 0.08))
    A["leiter"] = leer("Leiter")
    for s in (-1, 1):
        obj_aus_bm("Holm", bm_box(0.08, 0.08, 7.0, (s * 0.25, 0, 3.5)), W.M["stahl_weiss"], parent=A["leiter"])
    for k in range(20):
        obj_aus_bm("Sprosse", bm_box(0.5, 0.06, 0.05, (0, 0, 0.3 + k * 0.34)), W.M["stahl_weiss"], parent=A["leiter"])
    A["hammer"] = [hammer2d("Hammer%d" % i) for i in range(2)]
    A["brocken"] = [brocken2d("BrockenM%d" % i, i) for i in range(36)]
    A["loch"] = [loch2d("Loch%d" % i, i) for i in range(2)]
    A["roller"] = leer("Roller")
    A["roller_stiel"] = obj_aus_bm("RollerStiel", WZ.bm_zyl(0.025, 0.025, 1.0, 8), W.M["holz"], parent=A["roller"], loc=(0, 0, 0))
    A["roller_stiel"].data.transform(Matrix.Translation((0, 0, 0.5)))
    A["roller_kopf"] = leer("RollerKopf", A["roller"])
    A["roller_rolle"] = obj_aus_bm("RollerRolle", WZ.bm_zyl(0.1, 0.1, 0.5, 16, 'Z'), W.M["weiss"], parent=A["roller_kopf"])
    A["schluessel"] = leer("Schluessel")
    schluessel2d(A["schluessel"])
    A["seile"] = []
    for k in range(3):   # Stahlseile, an denen der Wal im Saal hängt (Länge über scale.z)
        A["seile"].append(obj_aus_bm("WalSeil", WZ.bm_zyl(0.025, 0.025, 1.0, 6), W.M["eisen"], parent=None))
        A["seile"][-1].data.transform(Matrix.Translation((0, 0, 0.5)))
    A["pokal"] = leer("Pokal")
    b = WZ.bm_lathe([(0.0, 0.0), (0.25, 0.0), (0.22, 0.08), (0.06, 0.15), (0.05, 0.45), (0.12, 0.55), (0.3, 0.9), (0.34, 1.15), (0.0, 1.15)], 32)
    obj_aus_bm("PokalK", b, W.M["gold"], glatt=True, parent=A["pokal"])
    # Tropfen (Leck) + Wasser für die Szene
    A["tropfen"] = [FG.tropfen2d("Tropfen%d" % i, 0.062) for i in range(90)]
    A["fluss"] = [FG.tropfen2d("Fluss%d" % i, 0.105) for i in range(248)]
    A["spritzer"] = [FG.tropfen2d("Spritzer%d" % i, 0.05) for i in range(24)]
    fm = [emission("Funke1", F("#ffd23a"), 1.0), emission("Funke2", F("#ff8a1e"), 1.0)]
    A["funken"] = [obj_aus_bm("Funke%d" % i, WZ.bm_kugel(0.028, 8, 6, 0.6, 0.6, 2.2), fm[i % 2]) for i in range(24)]
    for o in A["funken"]:
        o.visible_shadow = False
    neue_requisiten(A)
    AKTIV["coll"] = sammlung("Saal")
    A["saal"] = W.PalastSaal()
    A["kordel"] = [o for o in bpy.data.objects if o.name.startswith("Kordel")]
    # ---- Figuren ----
    AKTIV["coll"] = sammlung("Figuren")
    A["fig"] = FG.besetzung()
    A["fig"]["arbeiter2"] = FG.Figur2D("Arbeiter2", oben="#2f8fd8", hose="#5a4632", hut="helm", hutfarbe="#f2f2f2")
    A["fig"]["arbeiter3"] = FG.Figur2D("Arbeiter3", oben="#ff8a1e", hose="#3a3a46", hut="helm", bart="voll", bartfarbe="#6b3418")
    # Menge als Kollektions-Instanzen (8 Varianten)
    A["mengen_coll"] = []
    for i, art in enumerate(MENGE_ARTEN):
        c = bpy.data.collections.new("MengeV%d" % i)
        AKTIV["coll"] = c
        f = FG.Figur2D("MV%d" % i, **art)
        f.sichtbar(True)
        f.ausdruck(MENGE_AUSDRUCK[i])
        f.blick([0.2, -0.3, 0.0, 0.4, -0.2, 0.3, -0.4, 0.1][i])
        f.haende("offen", "offen") if i % 2 == 0 else f.haende("faust", "offen")
        f.pose(arm_l=(2.4 if i % 3 == 0 else 0.4, 0.5), arm_r=(2.2 if i % 2 == 0 else 0.3, 0.6))
        A["mengen_coll"].append(c)
    AKTIV["coll"] = sammlung("Menge")
    A["menge"] = []
    for i in range(70):
        e = bpy.data.objects.new("Menge%d" % i, None)
        e.instance_type = 'COLLECTION'
        e.instance_collection = A["mengen_coll"][i % 8]
        bpy.context.scene.collection.children["Menge"].objects.link(e)
        e.scale = (FG.K, FG.K, FG.K)
        e.hide_render = True
        A["menge"].append(e)
    AKTIV["coll"] = None
    A["licht"] = Licht(sc)
    A["kam"] = Kamera(sc)
    return sc, A


def schluessel2d(g):
    """Gezeichneter Schraubenschlüssel, Ursprung in der Faust (unteres Drittel)."""
    kopf = []
    for i in range(29):                       # offenes Maul oben
        w = math.radians(125 + 290 * i / 28)
        kopf.append((0.135 * math.cos(w), 0.50 + 0.135 * math.sin(w)))
    kopf += [(0.05, 0.60), (0.045, 0.50), (-0.045, 0.50), (-0.05, 0.60)]
    stiel = FG.rundrechteck(-0.04, -0.16, 0.04, 0.42, 0.0, 0.035)
    o = FG.mesh2d("Schluessel2D", [(FG.linie(stiel, 0.026, True) + FG.linie(kopf, 0.026, True), FG.mat(FG.TINTE), 0),
                                 ([stiel, kopf], FG.mat("#c9d1d8"), 1),
                                 ([[(0.005, -0.12), (0.03, -0.12), (0.03, 0.38), (0.005, 0.38)]], FG.mat("#a7b1ba"), 2)])
    o.parent = g
    return o


def hammer2d(name):
    """Gezeichneter Presslufthammer, Meißelspitze im Ursprung."""
    ti, ge = FG.mat(FG.TINTE), FG.mat("#f2b400")
    leib = FG._ccw([(-0.085, 0.42), (0.085, 0.42), (0.115, 0.52), (0.115, 0.84), (0.07, 0.92), (-0.07, 0.92), (-0.115, 0.84), (-0.115, 0.52)])
    griff = FG.rundrechteck(-0.31, 0.93, 0.31, 1.0, 0.035)
    meissel = FG._ccw([(0.0, 0.0), (0.035, 0.07), (0.035, 0.43), (-0.035, 0.43), (-0.035, 0.07)])
    LB = 0.026
    return FG.mesh2d(name, [(FG.linie(meissel, LB, True), ti, 0), ([meissel], FG.mat("#c9d1d8"), 1), (FG.linie(griff, LB, True), ti, 2), ([griff], FG.mat("#3a3a46"), 3),
                          (FG.linie(leib, LB, True), ti, 4), ([leib], ge, 5), ([[(0.03, 0.47), (0.10, 0.53), (0.10, 0.83), (0.03, 0.88)]], FG.mat("#cf9600"), 6),
                          ([FG.kapsel((-0.07, 0.62), (0.07, 0.62), 0.012), FG.kapsel((-0.07, 0.70), (0.07, 0.70), 0.012)], ti, 7)])


def brocken2d(name, i):
    """Gezeichneter Marmorbrocken (Vieleck)."""
    n = 5 + i % 3
    pts = [((0.05 + 0.05 * _z(i, k)) * math.cos(2 * math.pi * k / n), (0.05 + 0.05 * _z(i, k + 9)) * math.sin(2 * math.pi * k / n)) for k in range(n)]
    o = FG.mesh2d(name, [(FG.linie(pts, 0.02, True), FG.mat(FG.TINTE), 0), ([pts], FG.mat(("#f4ead8", "#e6d8bd", "#fbf6ea")[i % 3]), 1)])
    o.visible_shadow = False
    return o


def loch2d(name, i):
    """Aufgestemmtes Loch im Boden, liegt flach: dunkle Fläche, heller Bruchrand, Risse nach außen."""
    rand = [((0.52 + 0.16 * _z(i + 3, k)) * math.cos(2 * math.pi * k / 13), (0.40 + 0.12 * _z(i + 3, k + 20)) * math.sin(2 * math.pi * k / 13)) for k in range(13)]
    innen = [(x * 0.78, z * 0.74 - 0.02) for x, z in rand]
    risse = []
    for k in range(0, 13, 2):
        x, z = rand[k]
        w = math.atan2(z, x)
        p = [(x * 0.96, z * 0.96)]
        for q in range(1, 4):
            w2 = w + (_z(i * 7 + k, q) - 0.5) * 1.1
            p.append((p[-1][0] + 0.16 * math.cos(w2), p[-1][1] + 0.14 * math.sin(w2)))
        risse += FG.linie(p, 0.030 - 0.004)
    o = FG.mesh2d(name, [(risse, FG.mat(FG.TINTE), 0), (FG.linie(rand, 0.03, True), FG.mat(FG.TINTE), 1), ([rand], FG.mat("#d9c9a6"), 2), ([innen], FG.mat("#4a3a2c"), 3)])
    o.rotation_euler = (-math.pi / 2, 0, 0)          # Zeichenebene (x, z) auf den Boden legen, Vorderseite nach oben
    o.visible_shadow = False
    return o


def klo2d(g):
    """Gezeichnetes Klo (von vorn-seitlich) mit Spülkasten, Deckel und Rolle – für „Warum hängt mein Klo an der Fassade?!“"""
    w, gr, ti = FG.mat("#fbfaf7"), FG.mat("#d9dde2"), FG.mat(FG.TINTE)
    kasten = FG.rundrechteck(-0.34, 0.42, 0.34, 0.98, 0.06, 0.03)
    deckelk = FG.rundrechteck(-0.38, 0.95, 0.38, 1.05, 0.04)
    deckel = FG._ccw([(-0.29, 0.14), (0.29, 0.14)] + [(0.31 * math.cos(math.radians(a)), 0.36 + 0.42 * math.sin(math.radians(a))) for a in range(-20, 201, 12)])
    brille = FG.kreis(0, 0.10, 0.38, 0.135, n=40)
    loch = FG.kreis(0, 0.105, 0.25, 0.075, n=36)
    wasser = [(x, z) for x, z in FG.kreis(0, 0.085, 0.22, 0.05, n=30)]
    becken = FG._ccw([(-0.37, 0.09), (0.37, 0.09), (0.33, -0.14), (0.2, -0.36), (0.15, -0.62), (0.24, -0.72), (-0.24, -0.72), (-0.15, -0.62), (-0.2, -0.36), (-0.33, -0.14)])
    sch = FG._ccw([(0.12, 0.05), (0.37, 0.09), (0.33, -0.14), (0.2, -0.36), (0.15, -0.62), (0.24, -0.72), (0.05, -0.72), (0.06, -0.4)])
    LB = 0.034
    o = FG.mesh2d("Klo2D", [([kasten], w, 0), (FG.linie(kasten, LB, True), ti, 1), ([deckelk], w, 2), (FG.linie(deckelk, LB, True), ti, 3),
                          ([FG.rundrechteck(-0.06, 0.985, 0.06, 1.095, 0.03)], FG.mat("#f2c200"), 3.5), (FG.linie(FG.rundrechteck(-0.06, 0.985, 0.06, 1.095, 0.03), 0.02, True), ti, 3.8),
                          ([deckel], gr, 4), (FG.linie(deckel, LB, True), ti, 5),
                          (FG.linie(becken, LB, True), ti, 6), ([becken], w, 7), ([sch], gr, 7.4),
                          (FG.linie(brille, LB, True), ti, 8), ([brille], w, 9), (FG.linie(loch, 0.022, True), ti, 10), ([loch], FG.mat("#8f9aa6"), 11), ([wasser], FG.mat("#5cc0f5"), 12)])
    o.parent = g
    # Klopapierrolle links daneben, das Papier flattert im Wind
    A_ = leer("KloRolle", g, loc=(-0.60, 0, 0.30))
    _r = FG.mesh2d("Rolle2D", [([FG.kreis(0, 0, 0.13, n=28)], w, 0), (FG.linie(FG.kreis(0, 0, 0.13, n=28), LB, True), ti, 1), ([FG.kreis(0, 0, 0.045, n=16)], FG.mat("#a98a62"), 2), (FG.linie(FG.kreis(0, 0, 0.045, n=16), 0.02, True), ti, 3)])
    _r.parent = A_
    return A_


def papierbahn(name, n=14):
    """Flatterndes Klopapier: n Stücke, werden pro Bild neu gelegt (papier_setzen)."""
    b = bmesh.new()
    for i in range(n + 1):
        for s in (-1, 1):
            b.verts.new((s * 0.1, 0, -i * 0.09))
    b.verts.ensure_lookup_table()
    for i in range(n):
        b.faces.new([b.verts[2 * i], b.verts[2 * i + 1], b.verts[2 * i + 3], b.verts[2 * i + 2]])
    o = obj_aus_bm(name, b, FG.mat("#fbfaf7"))
    b2 = bmesh.new()
    for s in (-1, 1):
        for i in range(n + 1):
            for d in (-0.011, 0.011):
                b2.verts.new((s * 0.1 + d, -0.003, -i * 0.09))
    b2.verts.ensure_lookup_table()
    for k in range(2):
        for i in range(n):
            q = k * 2 * (n + 1) + 2 * i
            b2.faces.new([b2.verts[q], b2.verts[q + 1], b2.verts[q + 3], b2.verts[q + 2]])
    o2 = obj_aus_bm(name + "L", b2, FG.mat(FG.TINTE), parent=o)
    for x in (o, o2):
        x["ruhe"] = [c for v in x.data.vertices for c in v.co]
    return o, o2


def papier_setzen(o, o2, t):
    """Bahn weht zur Seite und schlägt Wellen."""
    for x in (o, o2):
        ru = x["ruhe"]
        for i, v in enumerate(x.data.vertices):
            rx, ry, rz = ru[3 * i:3 * i + 3]
            q = -rz
            w = 0.55 + 0.10 * math.sin(t * 5)
            welle = 0.10 * q * math.sin(q * 6 - t * 9)
            bx, bz = -math.sin(w) * q, -math.cos(w) * q
            # quer zur Bahn: Kante bleibt senkrecht zur Laufrichtung
            v.co = (bx + rx * math.cos(w) + welle * math.cos(w), ry, bz + rx * -math.sin(w) + welle * -math.sin(w))
        x.data.update()


def neue_requisiten(A):
    """Requisiten der Fassung 3: Aubergine, Röntgenblick in die Wand, Wendeschild GESCHLOSSEN/OFFEN, Klo an der Fassade, Fähnchen."""
    A["neu"] = []
    # Klo an der Fassade: hängt mit einem grünen Bogen am grünen Wasserrohr (x 25,4)
    kl = A["klo"] = leer("Klo", None, loc=(24.45, 17.9, 6.35))
    A["klo_rolle"] = klo2d(kl)
    A["papier"], A["papier2"] = papierbahn("KloPapier")
    A["papier"].parent = A["klo_rolle"]
    A["papier"].location = (-0.12, 0.0, 0.0)
    A["klo_bogen"] = obj_aus_bm("KloBogen", WZ.bm_rohr([Vector((0.95, 0.75, 0.62)), Vector((0.62, 0.55, 0.62)), Vector((0.25, 0.2, 0.62))], 0.12, 14), W.M["rohre"]["gruen"], glatt=True, parent=kl)
    # Museumssockel mit Schildchen: später steht das Klo als Kunstwerk darauf
    so = A["sockel"] = leer("Kunstsockel")
    obj_aus_bm("SockelK", bm_box(0.72, 0.6, 0.78, (0, 0, 0.39)), W.M["weiss"], parent=so)
    obj_aus_bm("SockelS", bm_box(0.42, 0.02, 0.2, (0, -0.31, 0.5)), W.M["gold"], parent=so)
    text("SockelT", "KUNST", 0.12, W.M["schwarz"], parent=so, loc=(0, -0.325, 0.5), rot=(math.pi / 2, 0, 0))
    A["folg1"], A["folg2"] = FG.knopf_folgen()
    A["pin1"] = FG.pin("PinDu", "DU", "#2f9e4f", 1.15)
    A["pin2"] = FG.pin("PinAndere", "DIE ANDEREN", "#d8302a", 3.35)
    e = A["aubergine"] = leer("Aubergine")
    prof = [(0.02, -0.46), (0.16, -0.44), (0.27, -0.34), (0.31, -0.18), (0.28, 0.0), (0.21, 0.18), (0.15, 0.32), (0.11, 0.42), (0.02, 0.45)]
    b = WZ.bm_lathe(prof, 36)
    for v in b.verts:
        v.co.x += 0.10 * max(0.0, v.co.z + 0.1) ** 1.5
    ob = obj_aus_bm("AubergineK", b, WZ.toon("AubergineF", "#7a3f96"), glatt=True, parent=e)
    WZ.subsurf(ob, 1)
    WZ.umriss(ob, 0.014)
    bk = bmesh.new()
    for k in range(6):
        w = 2 * math.pi * k / 6
        bmesh.ops.create_uvsphere(bk, u_segments=12, v_segments=8, radius=1.0, matrix=Matrix.Translation((0.05 + 0.075 * math.cos(w), 0.075 * math.sin(w), 0.375)) @ Matrix.Rotation(w, 4, 'Z') @ Matrix.Rotation(0.7, 4, 'Y') @ Matrix.Diagonal((0.10, 0.05, 0.025, 1)))
    bmesh.ops.create_cone(bk, cap_ends=True, segments=10, radius1=0.035, radius2=0.028, depth=0.2, matrix=Matrix.Translation((0.075, 0, 0.5)))
    ob = obj_aus_bm("AubergineG", bk, WZ.toon("AubergineGruen", "#5fa63c"), glatt=True, parent=e)
    WZ.umriss(ob, 0.01)
    # Die Aubergine trägt den Schnurrbart, die Brille und die wütenden Brauen des Chefs
    ge = leer("AubergineGesicht", e, loc=(0, -0.36, -0.1))
    ge.scale = (0.62, 0.62, 0.62)
    walross = [(-0.34, -0.2), (-0.3, -0.1), (-0.2, -0.05), (-0.08, -0.05), (0.0, -0.08), (0.08, -0.05), (0.2, -0.05), (0.3, -0.1), (0.34, -0.2)]
    walross += [(0.36 - 0.72 * i / 12, -0.3 + 0.1 * math.sin(math.pi * i / 12) + 0.03 * (1 if i % 2 else 0)) for i in range(13)]
    walross = FG._ccw(walross)
    ti = FG.mat(FG.TINTE)
    teile = [([walross], FG.mat("#8e8a86"), 0), (FG.linie(walross, FG.LW, True), ti, 1)]
    for s in (-1, 1):
        rund = FG.kreis(s * 0.15, 0.07, 0.085, n=28)
        teile += [([rund], FG.mat("#ffffff"), 0), (FG.linie(rund, FG.LW_FEIN * 1.2, True), ti, 1), ([FG.kreis(s * 0.14, 0.065, 0.034, 0.042, n=20)], ti, 2),
                  (FG.linie([(s * 0.05, 0.15), (s * 0.24, 0.245)], 0.05), ti, 3)]
    teile.append((FG.linie([(-0.065, 0.085), (0.0, 0.1), (0.065, 0.085)], FG.LW_FEIN * 1.2), ti, 1))
    gs = FG.mesh2d("AubergineGes", teile)
    gs.parent = ge
    # Röntgenblick: dunkle Tafel mit den versteckten Rohren, liegt vor der Rückwand des Palastsaals (hinter dem Bild)
    o = W.INNEN_PALAST
    x = A["roentgen"] = leer("Roentgen", None, loc=o + Vector((0, 14.79, 4.6)))
    rohre = ((([(-4.15, 2.55), (-2.95, 2.55), (-2.95, -3.75)]), 0.46, "#3f9be8", "#8cc8ff"), ([(4.15, 2.0), (3.1, 2.0), (3.1, -3.75)], 0.38, "#ffc928", "#ffe58a"),
             ([(-4.15, 0.5), (4.15, 0.5)], 0.52, "#4fc264", "#9be8a8"), ([(-1.6, 3.75), (-1.6, 2.65), (4.15, 2.65)], 0.30, "#ffc928", "#ffe58a"),
             ([(-4.15, -2.7), (0.6, -2.7), (0.6, 3.75)], 0.46, "#4fc264", "#9be8a8"), ([(-2.2, -3.75), (-2.2, -1.75), (4.15, -1.75)], 0.34, "#3f9be8", "#8cc8ff"))
    raster = [FG.kapsel((k * 1.1, -3.65), (k * 1.1, 3.65), 0.014) for k in range(-3, 4)] + [FG.kapsel((-4.1, k * 1.1), (4.1, k * 1.1), 0.014) for k in range(-3, 4)]
    teile = [([[(-4.2, -3.75), (4.2, -3.75), (4.2, 3.75), (-4.2, 3.75)]], FG.mat("#16365e"), 0), (raster, FG.mat("#2b5a8e"), 1)]
    for k, (pts, br, f1, f2) in enumerate(rohre):
        teile += [(FG.linie(pts, br + 0.12), FG.mat(FG.TINTE), 2 + 3 * k), (FG.linie(pts, br), FG.mat(f1), 3 + 3 * k),
                  (FG.linie([(px - br * 0.22, pz + br * 0.22) for px, pz in pts], br * 0.16), FG.mat(f2), 4 + 3 * k)]
        for (qx, qz), (sx, sz) in zip(pts[:-1], pts[1:]):      # Schellen
            for u_ in (0.3, 0.7):
                mx_, mz_ = qx + (sx - qx) * u_, qz + (sz - qz) * u_
                q_ = br / 2 + 0.07
                seg = ((mx_, mz_ - q_), (mx_, mz_ + q_)) if abs(sx - qx) > abs(sz - qz) else ((mx_ - q_, mz_), (mx_ + q_, mz_))
                teile += [([FG.kapsel(*seg, 0.075)], FG.mat(FG.TINTE), 3.4 + 3 * k), ([FG.kapsel(*seg, 0.042)], FG.mat("#e9edf0"), 3.7 + 3 * k)]
    FG.mesh2d("RoentgenBild", teile).parent = x
    rand = [(-4.2, -3.75), (4.2, -3.75), (4.2, 3.75), (-4.2, 3.75)]
    FG.mesh2d("RoentgenRand", [(FG.linie(rand, 0.24, True), FG.mat(FG.TINTE), 22), (FG.linie(rand, 0.13, True), FG.mat("#7fd0ff"), 23)]).parent = x
    # Wendeschild am Eingang des Museums
    g = A["wende"] = leer("Wendeschild")
    obj_aus_bm("WPfosten", WZ.bm_zyl(0.05, 0.05, 2.0, 12), W.M["stahl_weiss"], parent=g, loc=(0, 0.06, 1.0))
    obj_aus_bm("WFuss", WZ.bm_zyl(0.34, 0.3, 0.08, 24), W.M["schwarz"], parent=g, loc=(0, 0.06, 0.04))
    d = A["wende_t"] = leer("WendeTafel", g, loc=(0, 0.0, 1.62))
    obj_aus_bm("WTafelR", bm_box(1.75, 0.05, 0.74, (0, -0.03, 0)), W.M["rot"], parent=d)
    obj_aus_bm("WTafelG", bm_box(1.75, 0.05, 0.74, (0, 0.03, 0)), WZ.pbr("SchildGruen", F("#2f9e4f"), 0.5), parent=d)
    text("WText1", "GESCHLOSSEN", 0.235, W.M["weiss"], parent=d, loc=(0, -0.062, 0), rot=(math.pi / 2, 0, 0), tiefe=0.004)
    text("WText2", "OFFEN", 0.42, W.M["weiss"], parent=d, loc=(0, 0.062, 0), rot=(math.pi / 2, 0, math.pi), tiefe=0.004)
    # Loch in der Saalwand, da wo das Rohr geplatzt ist: Putzrand, dahinter die Rohre
    x = A["wandloch"] = leer("Wandloch", None, loc=W.INNEN_PALAST + Vector((3.05, 14.76, 3.45)))
    rnd = random.Random(21)
    um = [((0.80 + 0.22 * rnd.random()) * 1.08 * math.cos(2 * math.pi * k / 15), (0.72 + 0.26 * rnd.random()) * 0.98 * math.sin(2 * math.pi * k / 15)) for k in range(15)]
    teile = [([um], FG.mat("#33231f"), 0)]
    for k, (pts, br, f1, f2) in enumerate(((([(-0.42, 0.72), (-0.42, -0.70)]), 0.30, "#4fc264", "#9be8a8"), ([(0.86, 0.20), (0.18, 0.20), (0.18, -0.74)], 0.24, "#3f9be8", "#8cc8ff"))):
        teile += [(FG.linie(pts, br + 0.09), FG.mat(FG.TINTE), 2 + 3 * k), (FG.linie(pts, br), FG.mat(f1), 3 + 3 * k), (FG.linie([(a - br * 0.2, b + br * 0.2) for a, b in pts], br * 0.16), FG.mat(f2), 4 + 3 * k)]
    teile += [(FG.linie(um, 0.30, True), FG.mat(FG.TINTE), 12), (FG.linie(um, 0.22, True), FG.mat("#efe3cd"), 13)]
    for k in range(0, 15, 3):                       # kurze Risse nach außen
        a = 2 * math.pi * k / 15 + 0.12
        p = [(q * math.cos(a + 0.10 * math.sin(q * 9 + k)), q * 0.92 * math.sin(a + 0.10 * math.sin(q * 9 + k))) for q in (1.10, 1.24, 1.38, 1.50)]
        teile.append((FG.linie(p, 0.035), FG.mat(FG.TINTE), 1))
    FG.mesh2d("WandlochBild", teile).parent = x
    # Vasen auf Sockeln, damit der Saal nach Museum aussieht
    A["vasen"] = []
    for s in (-1, 1):
        v = leer("SaalVase", None, loc=W.INNEN_PALAST + Vector((s * 4.35, 13.2, 0)))
        obj_aus_bm("VaseSockel", bm_box(0.72, 0.72, 1.15, (0, 0, 0.575)), W.M["marmor_innen"], parent=v)
        obj_aus_bm("VaseSockelRand", bm_box(0.86, 0.86, 0.10, (0, 0, 1.15)), W.M["gold"], parent=v)
        obj_aus_bm("Vase", WZ.bm_lathe([(0.0, 0.0), (0.17, 0.0), (0.2, 0.05), (0.11, 0.16), (0.2, 0.34), (0.37, 0.62), (0.39, 0.80), (0.27, 0.97), (0.15, 1.05), (0.21, 1.16), (0.0, 1.16)], 40),
                   WZ.pbr("VaseBlau", F("#2f6fc0"), 0.25), glatt=True, parent=v, loc=(0, 0, 1.20))
        obj_aus_bm("VaseRing", WZ.bm_torus(0.385, 0.028, 40, 8), W.M["gold"], parent=v, loc=(0, 0, 1.94))
        A["vasen"].append(v)
    A["saalrohre"] = [o for o in bpy.data.objects if o.name.startswith(("SaalLuftrohr", "SaalRohrSchelle", "SaalLeitung"))]
    A["neu"] = [A["wandloch"], A["aubergine"], A["roentgen"], A["wende"], A["klo"], A["sockel"], A["pin1"], A["pin2"], A["folg1"], A["folg2"]]


WELTLICHT = float(os.environ.get("WELTLICHT", "0.80"))


# ======================= Hilfen =======================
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


SOLL = {}   # gewünschte Sichtbarkeit der Requisiten in diesem Bild (erst am Ende anwenden, damit nichts hin und her schaltet)


_KINDER = {}   # Unterobjekte je Gruppe (children_recursive sucht jedes Mal alle Objekte der Szene ab – das kostete fast 1 s pro Bild)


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
    f.pose(pos=pos, dreh_zu=kam.pos, **pose)
    return f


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


def treppe_z(y):
    """Höhe der Palasttreppe an der Stelle y (Platz 0, oben Podest)."""
    if y >= W.PAL_Y + 6.0:
        return 0.0
    if y <= W.PAL_Y:
        return W.PAL_PODEST
    i = math.ceil((W.PAL_Y + 6.0 - y) / 0.6 - 1e-9) - 1
    return (i + 1) * 0.25


def reihe(x0, x1, y0, y1, n, z=0.0, seed=0):
    import random
    r = random.Random(seed)
    return [(r.uniform(x0, x1), r.uniform(y0, y1), z) for _ in range(n)]


def funken(A, t, an, p, dir=Vector((0, -1, 0)), n=24, speed=1.0):
    for i, o in enumerate(A["funken"]):
        if not an or i >= n:
            SOLL[o] = True
            continue
        u = ((t * 2.5 * speed + i / n) % 1.0)
        r1 = (math.sin(i * 12.9898) * 43758.5453) % 1.0
        r2 = (math.sin(i * 78.233) * 12345.678) % 1.0
        v = Vector(((r1 - 0.5) * 1.4, dir.y * (0.5 + r2), 0.8 + r1)) * speed
        SOLL[o] = False
        o.location = Vector(p) + v * u * 0.8 + Vector((0, 0, -3.0 * (u * 0.8) ** 2))


def _z(i, k):
    """fester Zufallswert 0…1"""
    return (math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1.0


def wasser_platzt(objs, t, staerke, p, kam, n=None, weite=1.0, leben=0.95, gross=1.0, boden=-1e9):
    """Fontäne aus einem Riss: Tropfen fliegen auf Wurfbahnen nach vorn, zur Seite und nach unten. staerke 0 = aus."""
    n = n or len(objs)
    dreh = math.atan2(kam.pos[0] - p[0], -(kam.pos[1] - p[1]))
    for i, o in enumerate(objs):
        f = (t / leben + _z(i, 1)) % 1.0
        if i >= n or staerke <= 0.02 or _z(i, 2) > staerke:
            SOLL[o] = True
            continue
        SOLL[o] = False
        w = (_z(i, 3) - 0.5) * 2.0                          # seitlich
        vx, vy, vz = 1.7 * w * weite, -(0.5 + 0.9 * _z(i, 4)) * weite, (1.9 - 1.3 * abs(w)) * (0.6 + 0.6 * _z(i, 5)) * weite
        q = f * leben
        o.location = Vector(p) + Vector((vx * q, vy * q, vz * q - 4.2 * q * q))
        if o.location.z < boden:
            SOLL[o] = True
            continue
        k = min(1.0, f * 9.0) * (0.75 + 0.6 * _z(i, 6)) * gross
        o.scale = (k, k, k)
        o.rotation_euler = (0, math.atan2(-vx, -(vz - 8.4 * q)) if abs(vz - 8.4 * q) + abs(vx) > 0.05 else 0.0, dreh)


def halte_schluessel(A, fig, seite, winkel):
    """Schraubenschlüssel in die Faust: flach wie die Figur, dicht hinter der Hand."""
    zeige(A["schluessel"], True)
    d = fig.root.rotation_euler.z
    A["schluessel"].location = hand_welt(fig, seite) + Vector((-math.sin(d), math.cos(d), 0.0)) * 0.006 + Vector((0, 0, -0.02))
    A["schluessel"].rotation_euler = (0, winkel, d)


# ======================= Zustand pro Bild =======================
def einst_index(t):
    for i, (a, b) in enumerate(PLAN):
        if a <= t < b:
            return i
    return len(PLAN) - 1


def alles_aus(A):
    for f in A["fig"].values():
        f._soll = False
        f.root.scale = (FG.K * f.skala, FG.K * f.skala, FG.K * f.skala)
    for e in A["menge"]:
        setz(e, True)
    for k in ("lift", "laster", "wal", "zeitung", "rampe"):
        zeige(A[k].g, False)
    zeige(A["rampe"].wagen, False)
    for k in ("torte", "band", "schere", "leiter", "roller", "schluessel", "pokal"):
        zeige(A[k], False)
    for s in A["seile"]:
        zeige(s, False)
    for o in A["saalrohre"] + A["kordel"]:
        SOLL[o] = False
    for h in A["hammer"] + A["brocken"] + A["loch"]:
        zeige(h, False)
    for o in A["tropfen"] + A["spritzer"] + A["funken"] + A["fluss"]:
        SOLL[o] = True
    A["konfetti"].setze(0, (0, 0, 0), an=False)
    for tb in A["tauben"]:
        zeige(tb.g, False)
    FG.figurlicht((1, 1, 1))
    A["fig"]["chef"].kopf_farbe(FG.KOPF)          # Lila gilt nur dort, wo es gesetzt wird
    A["licht"].bg_licht.inputs['Strength'].default_value = WELTLICHT


def tauben(A, plaetze, t, kam, flug=0.0, t0=0.0):
    for i, tb in enumerate(A["tauben"]):
        if i < len(plaetze):
            zeige(tb.g, True)
            x, y = plaetze[i]
            if flug > 0:
                u = max(0.0, t - t0 - i * 0.05)
                pos = (x + 2.5 * u * math.cos(i), y + 3.0 * u, 0.0 + 4.0 * u * u + 1.5 * u)
                tb.setze(pos, i * 0.7, flug=1.0, t=t)
            else:
                pick = max(0.0, math.sin(t * 5 + i * 1.7)) ** 6
                tb.setze((x + 0.1 * math.sin(t * 0.7 + i), y, 0.0), i * 1.3 + 0.3 * math.sin(t + i), pick=pick)
        else:
            zeige(tb.g, False)


def zustand(A, t):
    alles_aus(A)
    fig = A["fig"]
    K, Li = A["kam"], A["licht"]
    mus, pal = A["mus"], A["pal"]
    i = einst_index(t)
    a, b = PLAN[i]
    u = (t - a) / (b - a)
    ph = PHASE.get(i, i)
    # Bauzustand
    bauzeit = ph <= 10
    zeige(A["kranP"].g, bauzeit)
    zeige(pal.geruest, ph <= 10)
    zeige(A["kranM"].g, ph <= 16)
    zeige(mus.bauzaun, ph <= 8 and i != 22)
    zeige(pal.teppich, i == 11)
    for o in A["neu"]:
        zeige(o, False)
    # Rohrfarbe: bis Einstellung 4 grau, in 5 wird gemalt, danach bunt
    alle_bunt = 1.1 if (i >= 5 or i == 0) else -0.1   # Haken (Einstellung 1) zeigt schon das bunte Ergebnis (22 bis 24 auch)
    for k in W.M["rohre"]:
        W.rohr_front(W.M["rohre"][k], alle_bunt)
    for farbe, (o, m) in mus.held.items():
        W.rohr_front(m, 1.1 if (i >= 5 or i == 0) else -0.1)
    drin = i in (15, 16, 23)                  # Palastsaal: liegt weit im Süden, dort stünden sonst die Häuser der fernen Stadt im Raum
    setz(bpy.data.collections["Saal"], not drin)
    zeige(A["fern"], not drin)
    Li.richtung((0.35, 0.65, -0.68))

    if i == 0:   # ---- Haken: du hängst Rohre nach außen ----
        h = 9.0
        lift = A["lift"]
        zeige(lift.g, True)
        lift.g.location = (13.0, 16.2, 0)
        lift.hoehe(h)
        for o in lift.vorn:
            zeige(o, False)
        du = figur(A, "du", (12.6, 16.2, h + 0.06), K, "verschmitzt" if t > 1.6 else "froh", 0.45, haende=("faust", "faust"))
        greife2d(du, 1, (13.4, 16.7, h + 1.7))
        halte_schluessel(A, du, 1, 0.45 + 0.35 * math.sin(t * 9))
        funken(A, t, True, (13.6, 16.9, h + 1.8), Vector((0, -1, 0)), 20)
        # erst Paris mit deinem ganzen bunten Museum, dann ein Sturzflug bis zu dir an die Rohre (auf „Rohre“ bist du groß im Bild)
        ro = TW(0, "Rohre")
        w_ = anteil(t, 0.10 * ro, ro + 0.12)
        v1, v2 = w_ * w_ * w_ * (w_ * (6 * w_ - 15) + 10), anteil(t, ro, b)
        pw, zw = Vector((-9.5, -43.0, 35.0)), Vector((2.5, 26.0, 18.5))
        pn, zn = Vector((11.0, 11.0, h - 0.5)), Vector((12.95, 16.4, h + 0.85))
        pe, ze = Vector((11.8, 12.6, h + 0.3)), Vector((12.9, 16.3, h + 1.1))
        # Abstand zum Ziel schrumpft gleichmäßig (jedes Bild um denselben Faktor), damit der Flug ruhig wirkt
        d0, d1 = (pw - zn).length, (pn - zn).length
        s_ = (d0 * (d1 / d0) ** v1 - d1) / (d0 - d1)
        pos, ziel = pn.lerp(pw, s_), zn.lerp(zw, min(1.0, s_ * 1.0))
        flug = 1.0 - s_
        K.setze(pos.lerp(pe, v2 * v2 * (3 - 2 * v2)), ziel.lerp(ze, v2 * v2 * (3 - 2 * v2)), 20 + 6 * v1, 4.0 / max(0.05, flug ** 3) if flug > 0.5 else None)
        if s_ > 0.02:
            menge(A, [p for p in reihe(-30, 30, -16, 10, 48, seed=9) if (p[0] - 13.0) ** 2 + (p[1] - 12.0) ** 2 > 30.0][:40], K, t)

    elif i == 1:   # ---- Drohne über den Platz ----
        Li.richtung((0.5, 0.35, -0.78))
        zeige(A["kranP"].g, False)      # stünde genau zwischen Kamera und deinem Museum
        K.setze(vmisch((-26.0, -80.0, 50.0), (-21.0, -71.0, 45.0), glatt(u)), (-1.0, 12.0, 19.0), 20, None)
        for pn_, wo, ts in ((A["pin1"], (-2.0, 30.0, 33.0), TW(1, "Zwei")), (A["pin2"], (-14.0, -42.0, 21.7), TW(1, "Firmen"))):
            q = anteil(t, ts - 0.05, ts + 0.22)
            q = 1 + 2.7 * (q - 1) ** 3 + 1.7 * (q - 1) ** 2
            zeige(pn_, q > 0.02)
            d_ = (K.pos - Vector(wo)).length
            pn_.location = wo
            pn_.scale = (max(0.02, q) * d_ * 0.082,) * 3        # gleich groß im Bild
            pn_.rotation_euler = (0, 0, math.atan2(K.pos[0] - wo[0], -(K.pos[1] - wo[1])))
        menge(A, reihe(-26, 26, -16, 12, 26, seed=2), K, t)

    elif i == 2:   # ---- Banner, Chef und Rivale ----
        zeige(A["pokal"], True)
        A["pokal"].location = (-12.0, 13.3, 0)
        A["pokal"].scale = (0.92, 0.92, 0.92)
        chef = figur(A, "chef", (-12.98, 12.9, 0), K, "boese", 0.6, arm_r=(0.25, 0.3), arm_l=(0.9, 1.0))
        riv = figur(A, "rivale", (-11.02, 12.8, 0), K, "stolz", -0.6, arm_l=(0.5, 1.9), arm_r=(0.9, 1.0), haende=("offen", "faust"))
        K.setze(vmisch((-12.45, 7.7, 1.5), (-11.75, 8.3, 1.55), glatt(u)), (-12.0, 13.4, 1.95), 20, 3.2)

    elif i == 3:   # ---- jüngster Ingenieur ----
        ang = mischen(-0.22, 0.16, glatt(u))
        mx, my = 2.0, 10.0
        du = figur(A, "du", (mx, my, 0), K, "verschmitzt", 0.0, arm_l=(1.2, 1.5), haende=("offen", "faust"))
        figur(A, "arbeiter", (mx - 1.02, my + 1.0, 0), K, "neutral", 0.55, hoch=-0.5)
        figur(A, "arbeiter3", (mx + 1.22, my + 1.0, 0), K, "neutral", -0.55, hoch=-0.5)
        for f in (fig["arbeiter"], fig["arbeiter3"]):
            f.root.scale = (FG.K * 1.36, FG.K * 1.36, FG.K * 1.36)
        dk = mischen(4.7, 4.1, glatt(u))
        pos = Vector((mx + dk * math.sin(ang), my - dk * math.cos(ang), 1.25))
        K.setze(pos, (mx, my + 0.6, 1.42), 21, 2.8)
        du.pose(dreh_zu=K.pos, arm_l=(1.2, 1.5))

    elif i == 4:   # ---- Malen: blau, gelb, grün (Teleskop-Farbroller) ----
        lift = A["lift"]
        zeige(lift.g, True)
        zeige(A["roller"], True)
        w = (TW(4, "Blau"), TW(4, "Gelb") - 0.12, TW(4, "Grün") - 0.12, b)
        teil = 0 if t < w[1] else (1 if t < w[2] else 2)
        v = anteil(t, a + 0.3 * (w[0] - a), w[1]) if teil == 0 else anteil(t, w[teil], w[teil + 1])
        farbe = ["blau", "gelb", "gruen"][teil]
        o, m = mus.held[farbe]
        x, yp, r = mus.rohr_pos[(farbe, {"blau": 13.6, "gelb": 15.9, "gruen": 16.9}[farbe])]
        for f2, (o2, m2) in mus.held.items():
            W.rohr_front(m2, 1.1 if ["blau", "gelb", "gruen"].index(f2) < teil else -0.1)
        h = mischen(4.0, 7.0, v)
        kontakt = Vector((x, yp - r - 0.1, h + 1.9 + 0.3 * math.sin(v * math.pi * 3)))
        W.rohr_front(m, (kontakt.z + 0.05) / o["laenge"])
        if farbe == "gruen":        # andere Seite: du rechts, das Rohr links
            lx, sei = 18.05, -1
            lift.g.location = (lx, 16.0, 0)
            lift.hoehe(h)
            K.setze((lx + 1.5, 11.2, h + 1.0 + 0.5 * v), (x + 0.42, yp, h + 1.6), 30, 3.2)
            du = figur(A, "du", (lx + 0.1, 16.0, h + 0.06), K, "lachen", -0.6)
            griff = Vector((lx - 0.4, 16.3, h + 1.15))
        else:
            lx, sei = (13.0, 1) if farbe == "blau" else (15.6, 1)
            lift.g.location = (lx, 16.0, 0)
            lift.hoehe(h)
            K.setze((lx - 2.6 if farbe == "blau" else lx - 1.9, 11.4, h + 1.0 + 0.5 * v), (x + (0.45 if farbe == "blau" else -0.25), yp, h + 1.6), 30, 3.2)
            du = figur(A, "du", (lx - (0.5 if farbe == "blau" else 0.75), 16.0, h + 0.06), K, "froh", 0.6)
            griff = Vector((lx - (0.15 if farbe == "blau" else 0.3), 16.3, h + 1.15))
        greife2d(du, sei, griff)
        hp = hand_welt(du, sei)
        d = kontakt - hp
        A["roller"].location = hp
        A["roller"].rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
        A["roller_stiel"].scale = (1, 1, d.length)
        A["roller_kopf"].location = (0, 0, d.length)
        A["roller_kopf"].rotation_euler = (0, math.pi / 2, 0)

    elif i == 5:   # ---- Chef schaut nach oben (Untersicht: Chef unten groß, darüber Rohre und du auf der Bühne) ----
        lauf = min(1.0, (t - a) / 0.9)
        chef = figur(A, "chef", vmisch((13.25, 8.1, 0), (12.5, 7.7, 0), glatt(lauf)), K, "neutral" if t < 18.1 else "schock", -0.2,
                     hoch=glatt(anteil(t, 17.8, 18.3)), **FG.gehen(t * 2.2, 1.0 if lauf < 1.0 else 0.0))
        lift = A["lift"]
        zeige(lift.g, True)
        lift.g.location = (16.2, 16.4, 0)
        lift.hoehe(9.0)
        figur(A, "du", (15.9, 16.4, 9.06), K, "froh", -0.3, arm_l=(2.5 + 0.3 * math.sin(t * 9), 0.4), haende=("offen", "faust"))
        K.setze(vmisch((11.0, 4.0, 0.6), (11.1, 4.3, 0.6), glatt(u)),
                vmisch((13.0, 10.0, 2.2), (13.8, 13.0, 6.0), glatt(anteil(t, 17.5, 18.7))), 22, None)

    elif i == 6:   # ---- Gesicht wird lila ----
        lila = glatt(anteil(t, TW(6, "lila") - 0.25, TW(6, "lila") + 0.45))
        chef = figur(A, "chef", (12.6, 8.2, 0), K, "schock" if lila < 0.5 else "wuetend", 0.1, kopf_neig=0.05 * math.sin(t * 40) * lila)
        c0, c1 = F(FG.KOPF), F("#a86ac0")
        chef.kopf_farbe(tuple(c0[k] + (c1[k] - c0[k]) * lila for k in range(3)) + (1,))
        q = anteil(t, TW(6, "Aubergine") - 0.16, TW(6, "Aubergine") + 0.16)
        q = 1 + 2.7 * (q - 1) ** 3 + 1.7 * (q - 1) ** 2
        zeige(A["aubergine"], q > 0.02)
        A["aubergine"].location = (13.36, 8.16, 1.30)
        A["aubergine"].scale = (max(0.02, q) * 0.78,) * 3
        A["aubergine"].rotation_euler = (0, 0.10 + 0.09 * math.sin(t * 9), math.atan2(K.pos[0] - 13.4, -(K.pos[1] - 8.16)))
        K.setze(vmisch((12.7, 4.9, 1.40), (12.95, 5.25, 1.36), glatt(u)), vmisch((12.7, 8.2, 1.22), (12.94, 8.2, 1.24), glatt(anteil(t, TW(6, "Aubergine") - 0.7, TW(6, "Aubergine") + 0.1))), 27, 2.8)

    elif i == 7:   # ---- „Warum hängt mein Klo an der Fassade?!“ ----
        chef = figur(A, "chef", (12.6, 8.2, 0), K, "schreien", 0.45, mund_offen=0.6 + 0.4 * abs(math.sin(t * 14)),
                     arm_l=(2.5, 0.2), arm_r=(0.3, 0.6), huepf=0.04 * abs(math.sin(t * 7)))
        chef.kopf_farbe("#a86ac0")
        kls = TW(7, "Klo") - 0.06
        if t < kls:
            K.setze(vmisch((10.6, 4.8, 0.95), (11.2, 5.5, 1.1), anteil(t, a, kls)), (12.75, 8.6, 1.55), 26, 2.8)
        else:
            chef._soll = False
            v = anteil(t, kls, b)
            K.setze(vmisch((23.55, 13.3, 5.75), (23.75, 14.1, 5.95), ein(v)), vmisch((24.22, 17.9, 6.45), (24.24, 17.9, 6.52), v), 30, 3.2)
        zeige(A["klo"], True)
        wack = 0.05 * math.sin((t - kls) * 11) * math.exp(-max(0.0, t - kls) * 1.3)
        A["klo"].location, A["klo"].scale = (24.45, 17.9, 6.35), (1, 1, 1)
        A["klo"].rotation_euler = (0, wack, math.atan2(K.pos[0] - 24.45, -(K.pos[1] - 17.9)) * 0.55)
        A["klo_rolle"].rotation_euler = (0, 0, 0)
        papier_setzen(A["papier"], A["papier2"], t)
        lift = A["lift"]
        zeige(lift.g, True)
        lift.g.location = (16.2, 16.4, 0)
        lift.hoehe(9.0)

    elif i == 8:   # ---- „Das ist nur das Wasser, Chef. Grün.“ ----
        lift = A["lift"]
        zeige(lift.g, True)
        lift.g.location = (16.2, 16.4, 0)
        lift.hoehe(9.0)
        gr_ = TW(8, "grün") - 0.35
        du = figur(A, "du", (15.25, 16.45, 9.06), K, "verschmitzt" if t < gr_ else "lachen", 0.55, haende=("zeigen", "offen"))
        K.setze(vmisch((13.9, 12.3, 11.9), (14.15, 12.75, 11.6), glatt(u)), vmisch((15.85, 16.9, 10.0), (15.95, 16.9, 10.05), glatt(u)), 29, 2.8)
        du.pose(dreh_zu=K.pos, arm_r=(0.5, 1.7))
        tipp = 0.05 * abs(math.sin((t - gr_) * 13)) if t > gr_ else 0.0          # tippt beim Wort „grün“ dagegen
        greife2d(du, 1, (16.35 - tipp, 16.95, 10.42))

    elif i == 9:   # ---- Marmorpalast ----
        Li.richtung((-0.3, -0.6, -0.74))
        Li.bg_licht.inputs['Strength'].default_value = 1.7
        figur(A, "arbeiter", (-2.6, -26.6, 4.12), K, "neutral", 0.3, arm_l=(1.6, 0.4), haende=("offen", "faust"))
        figur(A, "arbeiter2", (3.0, -26.6, 8.12), K, "froh", -0.3, arm_r=(1.4, 0.5))
        K.setze(vmisch((4.0, -2.0, 1.6), (2.0, -10.0, 6.0), glatt(u)), (0, -32, mischen(6, 12, glatt(u))), 22, None)

    elif i == 10:   # ---- Rivale: „Ölraffinerie!“ – steht vor seiner Treppe, hinter ihm drüben das bunte Rohrmuseum ----
        riv = figur(A, "rivale", (7.6, -20.3, 0.0), K, "lachen" if u > 0.2 else "stolz", 0.3,
                    arm_l=(2.15, 0.05), arm_r=(0.5, 1.6), haende=("zeigen", "offen"), mund_offen=0.5 + 0.5 * abs(math.sin(t * 12)))
        mi = TW(10, "Mitten") - 0.08
        if t < mi:
            K.setze(vmisch((7.5, -25.2, 1.7), (7.6, -24.6, 1.75), glatt(anteil(t, a, mi))), (13.0, 15.0, 8.0), 20, None)
        else:
            v = anteil(t, mi, b)
            riv = figur(A, "rivale", (8.05, -35.6, W.PAL_PODEST + 19.13), K, "schreien", 0.2, arm_l=(2.5, 0.1), arm_r=(2.45, 0.1), haende=("offen", "offen"),
                        mund_offen=0.6 + 0.4 * abs(math.sin(t * 13)), huepf=0.05 * abs(math.sin(t * 8)))
            zeige(A["kranM"].g, False)                    # stünde genau vor dem Eiffelturm
            zd_ = W.PAL_PODEST + 19.1
            for k, (tx, ty, dr_) in enumerate(((5.6, -36.9, 0.4), (6.7, -37.5, 2.6), (8.9, -37.3, 1.2), (5.9, -34.9, -0.6), (9.6, -36.2, 3.4))):      # Tauben auf dem Dach
                zeige(A["tauben"][k].g, True)
                A["tauben"][k].setze((tx + 0.06 * math.sin(t * 2 + k), ty, zd_), dr_ + 0.4 * math.sin(t * 1.7 + 2 * k), pick=max(0.0, math.sin(t * 5 + k * 1.9)) ** 6)
            K.setze(vmisch((9.5, -40.2, 23.45), (9.25, -39.6, 23.35), glatt(v)), vmisch((3.6, 20.0, 21.6), (3.2, 20.0, 21.9), glatt(v)), 20, None)

    elif i == 11:   # ---- Eröffnung ----
        Li.richtung((-0.3, -0.6, -0.74))
        Li.bg_licht.inputs['Strength'].default_value = 1.7
        zeige(A["band"], True)
        A["band"].location = (0, -28.35, W.PAL_PODEST)          # auf dem Podest vor den Säulen
        schnitt = anteil(t, 34.2, 34.8)
        fall = schnitt * schnitt * (3 - 2 * schnitt)
        for o, s_ in ((A["band_l"], 1), (A["band_r"], -1)):      # hängt am Pfosten herunter und pendelt aus
            o.scale = (1 - 0.655 * fall, 1, 1)
            o.rotation_euler = (0, s_ * (1.52 * fall + 0.10 * math.sin((t - 34.8) * 9) * math.exp(-max(0, t - 34.8) * 2.5) * (schnitt >= 1)), 0)
        for o in A["band_b"]:
            SOLL[o] = schnitt < 0.95
        riv = figur(A, "rivale", (0.4, -27.7, W.PAL_PODEST), K, "lachen", 0.0, arm_l=(1.3, 0.3), arm_r=(2.4, 0.2), haende=("offen", "faust"))
        zeige(A["schere"], True)
        A["schere"].location = hand_welt(riv, 1)
        zeige(A["torte"], True)
        A["torte"].location = (0.9, -21.0, 0.0)                  # Tortentisch unten auf dem Platz
        A["torte"].rotation_euler = (0, 0, math.pi)              # Schauseite (Säulen, Guss) zur Kamera
        A["torte"].scale = (0.6, 0.6, 0.6)
        figur(A, "reporterin", (-5.2, -25.3, treppe_z(-25.3)), K, "freude", 0.3, arm_l=(2.15, 0.4), arm_r=(2.1, 0.4), haende=("offen", "offen"))
        menge(A, [p for p in reihe(-4.6, 0.9, -22.0, -20.6, 18, seed=5) if p[0] < -0.45] + reihe(3.9, 5.6, -21.9, -21.2, 3, seed=6), K, t, huepf=1.0)
        A["konfetti"].setze(t, (0, -23, 2.5), True, 9.0, 12.0)
        to = TW(11, "Torte") - 0.10
        if t < to:
            K.setze(vmisch((-0.4, -12.6, 3.9), (0.1, -14.6, 3.8), glatt(anteil(t, a, to))), (0.6, -26.5, 3.2), 24, None)
        else:
            v = anteil(t, to, b)
            Li.bg_licht.inputs['Strength'].default_value = 1.1
            K.setze(vmisch((0.30, -17.0, 1.72), (0.70, -17.6, 1.6), glatt(v)), vmisch((0.75, -21.0, 1.30), (0.80, -21.0, 1.26), glatt(v)), 25, 2.6)

    elif i == 12:   # ---- Zeitung „DIE ROHRFABRIK“ ----
        rep = figur(A, "reporterin", (17.5, 4.0, 0), K, "freude", 0.0)
        zg = A["zeitung"]
        zeige(zg.g, True)
        p = Vector((17.5, 3.6, 0.72))
        zg.g.location = p
        zg.g.rotation_euler = blick_rot((0, 0, 0), (0, 1, 0))
        dvec = (K.pos - p)
        zg.g.rotation_euler = (0, 0, math.atan2(dvec.x, -dvec.y))
        zg.g.scale = (0.72, 0.72, 0.72)
        greife2d(rep, -1, p + Vector((-0.34, 0, 0.12)))
        greife2d(rep, 1, p + Vector((0.34, 0, 0.12)))
        rep.haende("offen", "offen")
        K.setze(vmisch((17.8, -0.6, 1.0), (17.6, 1.2, 0.95), ein(u)), (17.5, 3.6, 0.95), 30, 2.4)

    elif i == 13:   # ---- Laster mit Wal: rollt von links ins Bild und hält, Kopf schräg zur Kamera ----
        f = min(1.0, u / 0.72)
        x = mischen(-42.0, -17.4, 1.0 - (1.0 - f) ** 2)
        A["laster"].setze(x, -2.0, 0.0)
        zeige(A["laster"].g, True)
        zeige(A["wal"].g, True)
        A["wal"].g.location = (x - 2.6, -2.0, 2.62)
        A["wal"].g.rotation_euler = (0, 0, 0)
        figur(A, "kind", (-8.2, -8.4, 0), K, "schock" if t > 40.4 else "neutral", 0.6, arm_l=(2.05, 0.5), arm_r=(2.0, 0.5), haende=("offen", "offen"))
        K.setze(vmisch((-4.2, -14.4, 1.9), (-5.0, -13.4, 2.0), glatt(u)), (-16.2, -2.0, 3.2), 20, None)
        menge(A, reihe(-30, -12, -10.5, -8.5, 7, seed=7), K, t)

    elif i == 14:   # ---- Wal steckt zwischen den Säulen (auf Rollwagen über die Holzrampe) ----
        Li.richtung((-0.3, -0.6, -0.74))
        Li.bg_licht.inputs['Strength'].default_value = 1.7
        ra = A["rampe"]
        zeige(ra.g, True)
        zeige(ra.wagen, True)
        zeige(A["wal"].g, True)
        stoss = glatt(anteil(t, 42.8, 43.6))
        ruck = 0.1 * math.sin(max(0, t - 43.6) * 30) * math.exp(-max(0, t - 43.6) * 4)
        yc = mischen(-21.0, -24.05, stoss) + ruck
        zc = ra.hoehe(yc + 2.0)
        ra.wagen.location = (0, yc, zc)
        ra.wagen.rotation_euler = (-ra.steigung * (1.0 if yc + 4.5 > W.PAL_Y else 0.5), 0, 0)
        A["wal"].g.location = (0.0, yc, zc + 0.6 + 1.45)
        A["wal"].g.rotation_euler = (-ra.steigung, 0, math.radians(-90))
        figur(A, "arbeiter", (-1.7, yc + 7.0, ra.hoehe(yc + 7.0)), K, "verlegen", 0.3, arm_l=(2.75, 0.3), arm_r=(2.6, 0.35), neig=0.10, haende=("offen", "offen"), huepf=0.05 * abs(math.sin(t * 11)))
        figur(A, "arbeiter3", (1.8, yc + 7.1, ra.hoehe(yc + 7.1)), K, "verlegen", -0.3, arm_l=(2.6, 0.35), arm_r=(2.75, 0.3), neig=-0.10, haende=("offen", "offen"), huepf=0.05 * abs(math.sin(t * 11 + 1.2)))
        figur(A, "rivale", (3.4, -27.7, W.PAL_PODEST), K, "verlegen", -0.5, arm_r=(2.8, 1.8), haende=("faust", "offen"))
        kl_ = TW(14, "zwischen") - 0.1
        if t < kl_:
            v = glatt(anteil(t, a, kl_))
            K.setze(vmisch((3.7, -6.2, 8.7), (3.3, -7.2, 8.5), v), vmisch((-0.45, -25.0, 3.9), (-0.45, -25.6, 4.0), v), 24, None)
        else:
            v = anteil(t, kl_, b)
            K.setze(vmisch((8.6, -23.4, 4.3), (8.2, -23.8, 4.5), glatt(v)), (1.4, -28.6, 4.0), 22, None)

    elif i == 15:   # ---- Wasserrohr platzt im Palast ----
        o = W.INNEN_PALAST
        saal = A["saal"]
        w = glatt(anteil(t, TW(15, "platzt") - 0.05, TW(15, "platzt") + 0.4))
        saal.setze(wasser=0.0, risse=1.0 if t > TW(15, "platzt") - 0.1 else 0.0, pfuetze=glatt(anteil(t, TW(15, "platzt") + 0.4, 49.0)))
        for k, (sx, sz) in enumerate(((-2.5, 6.6), (2.5, 6.3), (-2.6, 3.4), (2.6, 3.7))):      # Fontänen aus den Rissen
            wasser_platzt(A["fluss"][k * 62:(k + 1) * 62], t + 0.37 * k, w, o + Vector((sx, 14.5, sz)), K, weite=1.7, leben=1.62 if sz > 5 else 1.28, gross=1.3, boden=0.1)
        for k, sp in enumerate(A["spritzer"]):
            if w < 0.7:
                SOLL[sp] = True
                continue
            e = o + Vector(((-2.7, 2.7, -2.4, 2.4)[k % 4] + 0.5 * math.sin(k * 1.7), 12.3 + 0.5 * math.cos(k * 2.9), 0.05))
            ph = (t * 2.2 + k * 0.37) % 1.0
            ang = k * 2.4
            SOLL[sp] = False
            sp.location = e + Vector((math.cos(ang) * 0.6 * ph, math.sin(ang) * 0.6 * ph, 1.0 * ph - 1.0 * ph * ph))
        FG.figurlicht((1.0, 0.92, 0.82))
        figur(A, "rivale", o + Vector((-0.1, 5.3, 0)), K, "schock" if t > TW(15, "platzt") else "stolz", 0.4, arm_l=(2.1, 0.4) if t > TW(15, "platzt") else (0.5, 1.9), arm_r=(2.05, 0.4) if t > TW(15, "platzt") else (0.5, 1.9), haende=("offen", "offen"))
        menge(A, [tuple(o + Vector(p)) for p in [(1.6, 9.0, 0), (2.6, 10.2, 0), (-1.9, 10.8, 0)]], K, t)
        K.setze(vmisch(o + Vector((0.5, -0.5, 2.8)), o + Vector((0.4, 1.2, 3.0)), ein(u)), o + Vector((0, 15.0, 4.4)), 20, 4.0)

    elif i == 16:   # ---- Marmor aufstemmen, Schild GESCHLOSSEN ----
        o = W.INNEN_PALAST
        saal = A["saal"]
        saal.setze(wasser=0.0, risse=1.0, pfuetze=0.0, schild=True)
        saal.risse[3].hide_render = True                # hier ist die Wand schon aufgeschlagen
        zeige(A["wandloch"], True)
        for x_ in A["kordel"]:                          # die Absperrkordel ging den Arbeitern quer durch die Brust
            SOLL[x_] = True
        FG.figurlicht((1.0, 0.92, 0.82))
        dreh = math.atan2(K.pos[0] - (o.x + 2.1), -(K.pos[1] - (o.y + 11.4)))
        for k, (nm, x) in enumerate((("arbeiter", 1.15), ("arbeiter3", 3.0))):
            y_ = 11.4 + 0.15 * k
            ruck = 0.035 * abs(math.sin(t * 50 + 2 * k))
            f = figur(A, nm, o + Vector((x, y_ + 0.12, 0.0)), K, "schreien" if k else "neutral", 0.15 - 0.3 * k, huepf=ruck * 0.8, mund_offen=0.5 + 0.4 * abs(math.sin(t * 17)),
                      kopf_neig=0.03 * math.sin(t * 47 + k))
            h = A["hammer"][k]
            zeige(h, True)
            h.location = o + Vector((x + (0.10 if k == 0 else -0.10), y_ - 0.10, 0.02 + ruck))
            h.rotation_euler = (0, 0, dreh)
            for s_ in (-1, 1):
                greife2d(f, s_, h.location + Vector((0.27 * s_, 0, 0.99)))
            zeige(A["loch"][k], True)
            A["loch"][k].location = o + Vector((x, y_ - 0.12, 0.028 + 0.002 * k))
            for m_ in range(18):                    # Brocken fliegen im Bogen weg
                br = A["brocken"][k * 18 + m_]
                q = (t * 1.35 + _z(m_ + 31 * k, 1)) % 1.0
                zeige(br, True)
                vx, vy, vz = (_z(m_ + 31 * k, 2) - 0.5) * 2.6, (_z(m_ + 31 * k, 3) - 0.75) * 1.4, 1.6 + 1.7 * _z(m_ + 31 * k, 4)
                q2 = q * 0.74
                br.location = o + Vector((x + vx * q2, y_ - 0.12 + vy * q2, max(0.05, 0.08 + vz * q2 - 4.4 * q2 * q2)))
                br.rotation_euler = (0, t * (4 + 6 * _z(m_, 5)) * (1 if m_ % 2 else -1), dreh)
        figur(A, "rivale", o + Vector((-2.2, 8.7, 0)), K, "traurig", -0.3)
        la = TW(16, "Laden") - 0.35                     # „… und den Laden dichtmachen“: Schnitt auf Schild und Rivale
        if t < la:
            v = anteil(t, a, la)
            K.setze(vmisch(o + Vector((1.7, 5.9, 1.75)), o + Vector((2.0, 6.7, 1.65)), glatt(v)), o + Vector((2.08, 11.8, 1.38)), 22, 3.0)
        else:
            v = anteil(t, la, b)
            K.setze(vmisch(o + Vector((-3.4, 2.9, 1.6)), o + Vector((-3.35, 3.4, 1.55)), glatt(v)), o + Vector((-3.35, 9.0, 1.45)), 23, 3.0)

    elif i == 17:   # ---- Bei dir platzt auch ein Rohr ----
        x, yp, r = mus.rohr_pos[("gruen", 22.3)]
        ws = TW(17, "also") - 0.06
        if t < ws:
            pl = TW(17, "platzt") - 0.04
            st = glatt(anteil(t, pl, pl + 0.12))
            wasser_platzt(A["tropfen"], t, st, (x, yp - r - 0.03, 5.35), K)
            K.setze(vmisch((x - 1.3, yp - 5.2, 4.6), (x - 0.7, yp - 4.0, 4.9), ein(anteil(t, a, ws))), (x, yp, 5.2), 28, 3.4)
        else:       # „also machst du auch dicht. Nee, Spaß!“
            nee = TW(17, "Nee") - 0.05
            zeige(A["wende"], True)
            A["wende"].location = (1.25, 9.4, 0)
            d = glatt(anteil(t, nee, nee + 0.32))
            A["wende_t"].rotation_euler = (0, 0, math.pi * d)
            du = figur(A, "du", (2.72, 9.55, 0), K, "traurig" if t < nee else "lachen", -0.4 if t < nee else 0.0, arm_l=(0.25, 0.3) if t < nee else (0.9, 2.0), arm_r=(1.1, 0.4), haende=("offen", "offen"),
                       huepf=0.10 * abs(math.sin((t - nee) * 12)) if t > nee else 0.0)
            K.setze(vmisch((1.70, 4.0, 1.42), (1.76, 4.6, 1.40), glatt(anteil(t, ws, b))), (1.80, 9.4, 1.22), 22, 2.8)

    elif i == 18:   # ---- Arbeiter auf der Leiter, Museum bleibt offen ----
        x, yp, r = mus.rohr_pos[("gruen", 22.3)]
        nw, lang, zl = math.radians(14.0), 5.35, 3.30                 # Neigung, Länge, Höhe der Füße
        fuss = yp - r - 0.06 - lang * math.sin(nw)
        zeige(A["leiter"], True)
        A["leiter"].location = (x, fuss, 0)
        A["leiter"].rotation_euler = (-nw, 0, 0)
        A["leiter"].scale = (1, 1, lang / 7.0)
        dr = TW(18, "drinnen") - 0.12
        zu = TW(18, "kurz") + 0.1                                   # ab hier ist das Rohr wieder dicht
        arb = figur(A, "arbeiter", (x, fuss + zl * math.tan(nw) - 0.10, zl), K, "froh", 0.35)
        greife2d(arb, 1, (x + 0.30, yp - r - 0.1, 4.95))
        halte_schluessel(A, arb, 1, -0.55 + 0.4 * math.sin(t * 9))
        wasser_platzt(A["tropfen"], t, 1.0 - glatt(anteil(t, zu - 0.5, zu)), (x, yp - r - 0.03, 5.62), K, weite=0.8)
        if t < dr:
            # Besucher hinter der Glasfassade (Erdgeschoss), sie gehen weiter
            menge(A, [(x - 8 + ((t * 1.1 + k * 3.1) % 14), 23.5 + (k % 3) * 1.2, 0.27) for k in range(7)], K, t)
            v = glatt(anteil(t, a, dr))
            K.setze(vmisch((x + 1.9, yp - 8.6, 2.6), (x + 1.2, yp - 7.2, 4.4), v), vmisch((x - 0.1, yp, 3.7), (x, yp, 4.5), v), 24, None)
        else:
            v = anteil(t, dr, b)
            z0 = W.MUS_HALLE * W.MUS_ETAGE + 0.29
            lang, zl = 9.0, 6.75                                   # von innen: Arbeiter höher, damit man ihn durch die Scheibe sieht
            fuss = yp - r - 0.06 - lang * math.sin(nw)
            A["leiter"].location = (x, fuss, 0)
            A["leiter"].scale = (1, 1, lang / 7.0)
            K.setze(vmisch((13.6, 29.9, z0 + 1.55), (13.95, 29.35, z0 + 1.55), glatt(v)), vmisch((17.7, 22.0, z0 + 1.95), (17.7, 22.0, z0 + 1.95), glatt(v)), 23, None)
            arb = figur(A, "arbeiter", (x, fuss + zl * math.tan(nw) - 0.10, zl), K, "froh", -0.3, arm_r=(0.4, 0.5))
            greife2d(arb, 1, (x - 0.5, yp - r, zl + 1.9))
            halte_schluessel(A, arb, 1, -0.4 + 0.4 * math.sin(t * 9))
            for o_ in A["tropfen"]:
                SOLL[o_] = True
            zeige(A["sockel"], True)
            A["sockel"].location = (15.45, 25.0, z0)
            zeige(A["klo"], True)
            for o_ in (A["klo_bogen"], A["papier"], A["papier2"], *_KINDER.setdefault(A["klo_rolle"], list(A["klo_rolle"].children_recursive))):
                SOLL[o_] = True
            A["klo"].location = (15.45, 25.0, z0 + 0.78 + 0.72 * 0.62)
            A["klo"].scale = (0.62, 0.62, 0.62)
            dk_ = math.atan2(K.pos[0] - 15.45, -(K.pos[1] - 25.0))
            A["klo"].rotation_euler = (0, 0, dk_)
            A["sockel"].rotation_euler = (0, 0, dk_)
            figur(A, "kind", (15.95, 25.75, z0), K, "freude", 0.55, arm_l=(1.55, 0.2), arm_r=(0.3, 0.5), haende=("zeigen", "faust"))
            figur(A, "reporterin", (17.6, 24.7, z0), K, "freude", 0.4, arm_l=(0.9, 1.9), arm_r=(0.9, 1.9), haende=("offen", "offen"))

    elif i == 19:   # ---- doppelt hoher Saal im Museum: der Wal hängt frei, Leute laufen darunter ----
        z0 = W.MUS_HALLE * W.MUS_ETAGE + 0.29
        decke = (W.MUS_HALLE + 2) * W.MUS_ETAGE - 0.25
        for x_ in A["saalrohre"]:                       # „innen kein einziges Rohr im Weg“: dann darf auch keins an der Decke hängen
            SOLL[x_] = True
        zeige(A["wal"].g, True)
        wp = Vector((-3.0, 32.0, z0 + 4.3))
        A["wal"].g.location = wp
        A["wal"].g.rotation_euler = (0, 0, math.radians(150 + 2 * math.sin(t * 0.8)))   # Kopf schräg zur Kamera
        for k, s in enumerate(A["seile"]):
            zeige(s, True)
            p = wp + Matrix.Rotation(A["wal"].g.rotation_euler.z, 3, 'Z') @ Vector(((-3.0, 0.5, 3.0)[k], 0.0, (0.92, 1.5, 1.68)[k]))
            s.location = p
            s.scale = (1, 1, decke - p.z)
        figur(A, "kind", (-15.5, 26.0, z0) if t >= TW(19, "da") - 0.1 else (-15.8, 26.5, z0), K, "freude", 0.3, arm_l=(2.2, 0.1), haende=("zeigen", "faust"), hoch=0.8)
        menge(A, [(-11.2 + k * 1.9, 28.2 + ((k * 2) % 3) * 1.7, z0) for k in range(8)], K, t)
        sa = TW(19, "da") - 0.1
        if t < sa:
            v = glatt(anteil(t, a, sa))
            K.setze(vmisch((-25.2, 24.4, z0 + 1.7), (-20.6, 23.4, z0 + 1.55), v), vmisch((-6.0, 31.5, z0 + 4.1), (-5.0, 30.5, z0 + 3.8), v), 17, None)
        else:
            v = glatt(anteil(t, sa, b))
            K.setze(vmisch((-18.0, 22.9, z0 + 1.15), (-17.3, 23.4, z0 + 1.25), v), vmisch((-9.6, 31.2, z0 + 3.7), (-9.4, 31.2, z0 + 3.9), v), 18, None)

    elif i == 20:   # ---- Chef nicht mehr lila ----
        chef = figur(A, "chef", (13.0, 9.0, 0), K, "lachen", 0.3, arm_l=(1.4, 1.6), haende=("daumen", "faust"))
        chef.kopf_farbe(FG.KOPF)
        du = figur(A, "du", (14.3, 9.3, 0), K, "lachen", -0.3, arm_r=(0.5, 1.0))
        ang = mischen(-0.35, 0.25, glatt(u))
        K.setze((13.65 + 4.9 * math.sin(ang), 9.1 - 4.9 * math.cos(ang), 1.3), (13.65, 9.1, 1.25), 26, 2.8)
        chef.pose(dreh_zu=K.pos, arm_l=(1.4, 1.6))
        du.pose(dreh_zu=K.pos, arm_r=(0.5, 1.0))

    elif i == 22:   # ---- die halbe Stadt zeigt dir den Vogel (Blick von deiner Hebebühne) ----
        Li.richtung((-0.62, 0.42, -0.66))                             # Sonne im Rücken der Kamera, damit die Häuser leuchten
        K.setze(vmisch((-9.0, 2.45, 1.55), (-9.6, 2.5, 1.5), glatt(u)), (-20.0, 2.75, 2.25), 22, None)
        lt = 0.028 * math.sin(t * 26)
        for k, (nm, x, y, aus, bl) in enumerate((("reporterin", -14.1, 1.72, "boese", 0.25), ("arbeiter3", -14.2, 3.30, "neutral", -0.25), ("kind", -13.0, 2.50, "lachen", 0.0))):
            f = figur(A, nm, (x, y, 0), K, aus, bl, hoch=0.35, haende=("zeigen", "faust"), kopf_neig=0.05 * math.sin(t * 5 + k))
            kp = welt(f.kopf_f).translation.copy()
            re_ = (welt(f.becken).to_3x3() @ Vector((1, 0, 0))).normalized()
            g_ = 0.8 if nm == "kind" else 1.0
            greife2d(f, 1, kp + re_ * (0.40 * g_ + lt) + Vector((0, 0, 0.10 * g_)))
            tb = A["tauben"][k]
            zeige(tb.g, True)
            tb.setze((kp.x, kp.y, kp.z + {"kind": 0.30, "reporterin": 0.31, "arbeiter3": 0.385}[nm]), math.atan2(K.pos[1] - kp.y, K.pos[0] - kp.x) + (1.15 if k != 1 else -1.15) + 0.35 * math.sin(t * 3 + k), pick=max(0.0, math.sin(t * 8 + k * 2)) ** 4)
        menge(A, [(-17.5, -0.9, 0), (-18.6, 0.6, 0), (-21.5, 2.1, 0), (-18.9, 4.9, 0), (-17.4, 6.0, 0), (-22.0, -1.8, 0), (-22.6, 0.4, 0), (-21.8, 5.6, 0), (-23.0, 3.4, 0), (-26.0, 7.0, 0), (-26.5, -2.5, 0)], K, t)

    elif i == 23:   # ---- Röntgenblick: im Palast stecken alle Rohre in der Wand, auch hinter dem teuersten Bild ----
        o = W.INNEN_PALAST
        A["saal"].setze()
        FG.figurlicht((1.0, 0.92, 0.82))
        ro = TW(23, "Rohre") - 0.1
        q = glatt(anteil(t, ro, ro + 0.3)) * (1 - glatt(anteil(t, b - 0.35, b - 0.02)))
        zeige(A["roentgen"], q > 0.02)
        A["roentgen"].scale = (max(0.02, q), 1, max(0.02, q))
        riv = figur(A, "rivale", o + Vector((-1.0, 6.4, 0)), K, "stolz", 0.4, arm_l=(0.5, 1.9), haende=("offen", "zeigen"))
        greife2d(riv, -1, welt(riv.kopf_f).translation + Vector((-0.05, 0, -0.18)))
        K.setze(vmisch(o + Vector((0.8, -0.8, 2.5)), o + Vector((0.4, 0.6, 2.8)), glatt(u)), o + Vector((0, 15.0, 4.5)), 20, None)

    elif i == 24:   # ---- „sonst wird dein Chef wieder lila“ ----
        li = TW(24, "lila")
        ge = TW(24, "lila", ende=True) + 0.12           # erst nach dem Satz wird gedrückt: Dann ist alles gut (Jury 30.12.: sonst ist „GEFOLGT“ und trotzdem wütend unlogisch)
        gut = t > ge + 0.06
        lila = glatt(anteil(t, li - 0.7, li + 0.2)) * (1 - glatt(anteil(t, ge + 0.04, ge + 0.34)))
        chef = figur(A, "chef", (12.5, 8.2, 0), K, "lachen" if gut else "neutral" if lila < 0.25 else "wuetend", 0.0, arm_l=(1.9, 0.6) if gut else (0.75, 1.5), haende=("offen" if gut else "zeigen", "faust"),
                     kopf_neig=0.05 * math.sin(t * 40) * lila * (not gut), huepf=0.05 * abs(math.sin((t - ge) * 11)) * gut)
        c0, c1 = F(FG.KOPF), F("#a86ac0")
        chef.kopf_farbe(tuple(c0[k] + (c1[k] - c0[k]) * lila for k in range(3)) + (1,))
        fo = TW(24, "folg")
        ruhig = lila < 0.4 or gut
        figur(A, "du", (13.78, 8.75, 0), K, "lachen" if gut else "froh" if ruhig else "schock", -0.5, arm_l=(1.9, 0.5) if ruhig else (0.8, 2.0), arm_r=(0.2, 0.25), haende=("zeigen" if ruhig else "offen", "offen"))
        K.setze(vmisch((13.0, 3.7, 1.42), (13.05, 4.35, 1.40), glatt(u)), (13.12, 8.4, 1.30), 25, 2.8)
        # Knopf „FOLGEN“ springt auf, wird am Satzende gedrückt und heißt dann „GEFOLGT“
        FG.knopf_setzen(zeige, (A["folg1"], A["folg2"]), t, fo - 0.05, ge, (13.12, 8.05, 2.28), K.pos)

    else:   # ---- Drohnenflug zurück ----
        chef = figur(A, "chef", (13.0, 9.0, 0), K, "lachen", 0.3)
        figur(A, "du", (14.3, 9.3, 0), K, "lachen", -0.3)
        tauben(A, [((9.2, 9.9, 10.6, 11.2, 16.3, 17.0, 17.6, 18.3)[k], 6.2 - (k % 2) * 0.5) for k in range(8)], t, K, flug=1.0, t0=64.8)
        menge(A, [p for p in reihe(-30, 30, -16, 10, 48, seed=9) if (p[0] - 14.0) ** 2 + (p[1] - 3.5) ** 2 > 36.0][:40], K, t)
        K.setze(vmisch((14.2, 3.4, 2.0), (-8.0, -40.0, 34.0), ein(u)), vmisch((13.7, 9.0, 1.4), (2.5, 26.0, 18.0), ein(u)), 20, None)


def PAL_PODEST_Z():
    return W.PAL_PODEST


def titelbild(A):
    """Titelbild (Cover): lila Chef gegen dich, dazwischen hängt das Klo am Rohr. Schrift kommt mit baugeschichten/titelbild.py („MEIN KLO?!“)."""
    zustand(A, PLAN[20][0] + 0.1)
    K = A["kam"]
    K.setze((13.60, 5.15, 1.02), (13.60, 9.1, 1.62), 21.5, 4.5, 4.0)
    chef = figur(A, "chef", (12.96, 9.0, 0), K, "schreien", 0.35, mund_offen=1.0, arm_l=(2.75, 0.05), arm_r=(0.25, 0.35), haende=("zeigen", "faust"))
    chef.kopf_farbe("#a86ac0")
    figur(A, "du", (14.26, 9.1, 0), K, "verschmitzt", -0.35, arm_r=(0.45, 1.5), arm_l=(0.25, 0.35), haende=("faust", "offen"))
    zeige(A["klo"], True)
    A["klo"].location, A["klo"].scale = (13.62, 10.4, 2.48), (0.68, 0.68, 0.68)
    A["klo"].rotation_euler = (0, 0.10, 0)
    SOLL[A["klo_bogen"]] = True
    papier_setzen(A["papier"], A["papier2"], 0.35)


# ======================= Untertitel-Bilder =======================
# Mitte der Zeile, Anteil von oben; 0,70 wie im Vorbild. Nie tiefer als 0,765: Das untere Fünftel verdecken TikTok und Reels mit
# Text und Knöpfen (taeglich/MASTER.md Abschnitt 5, gefunden 30.12. vor dem Posten von Folge 1).
UT_HOEHEN = [0.70, 0.765, 0.635, 0.57, 0.50, 0.44, 0.38, 0.32, 0.26, 0.20, 0.14]


def untertitel_hoehen():
    """Für jede Untertitelzeile eine Höhe wählen, auf der sie kein Gesicht und keine wichtige Schrift im Bild verdeckt.
    Baut die Szene, setzt jede Zeitstufe wie beim Rendern und prüft die projizierten Kopf-Rechtecke. → untertitel/hoehen.json"""
    import json
    from bpy_extras.object_utils import world_to_camera_view
    sc, A = bauen()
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

    hindernisse_obj = [A["zeitung"].g, A["saal"].schild, A["wende_t"], A["klo"], A["aubergine"], A["pin1"], A["pin2"], A["folg1"], A["folg2"]] + [o for o in A["mus"].bauzaun.children if o.name.startswith("BannerT")]
    hoehen = []
    for (a, b, stueck) in untertitel_liste():
        text_ = " ".join(w for w, g in stueck)
        breite = min(0.87, 0.025 * len(text_) + 0.02)
        x0, x1 = 0.5 - breite / 2, 0.5 + breite / 2
        boxen = []
        n = max(2, int((b - a) / 0.2) + 1)
        for k in range(n):
            t = t_alt(a + (b - a) * k / (n - 1) - (0.001 if k == n - 1 else 0.0))
            zustand(A, t)
            SOLL.clear()
            zustand(A, t)
            anwenden(A)
            update()
            for f in A["fig"].values():
                if getattr(f, "_soll", False):
                    bx = box([f.kopf_f] + [o for o in f.haare.children_recursive] + ([o for o in f.hut.children_recursive] if f.hut else []))
                    if bx:
                        boxen.append(bx)
            for ob in hindernisse_obj:
                objs = [ob] + list(ob.children_recursive)
                if any((not o.hide_render) and o.type in ('MESH', 'FONT') for o in objs):
                    bx = box([o for o in objs if o.type in ('MESH', 'FONT')])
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
    out = os.path.join(AUS, "untertitel")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "hoehen.json"), "w") as f:
        json.dump(hoehen, f)
    return hoehen


def untertitel_rendern():
    out = os.path.join(AUS, "untertitel")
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
    import json
    hoehen_datei = os.path.join(out, "hoehen.json")
    hoehen = json.load(open(hoehen_datei)) if os.path.exists(hoehen_datei) else None
    zeilen = []
    for k, (a, b, stueck) in enumerate(untertitel_liste()):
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
        if t < DAUER_NEU:
            f.write("file 'leer.png'\nduration %.3f\n" % (DAUER_NEU - t))
        f.write("file 'leer.png'\n")
    print("Untertitel fertig:", len(zeilen))


# ======================= Bewegungsunschärfe für den Sturzflug am Anfang =======================
def _kamera_bei(A, fr):
    """Kamera (Drehung, Ort, Brennweite) im Bild fr – auch zwischen zwei Bildern."""
    zustand(A, t_alt((fr - 1) / FPS))
    SOLL.clear()
    K = A["kam"]
    return K.ob.rotation_euler.to_matrix(), Vector(K.ob.location), K.cd.lens


def _auf_bild(k, p):
    """Weltpunkt → Bildpunkt (Anteil der Bildhöhe, Mitte = 0,0; z nach oben)"""
    q = k[0].transposed() @ (Vector(p) - k[1])
    return q.x / -q.z * k[2] / 24.0, q.y / -q.z * k[2] / 24.0


def bewegungsunschaerfe(A, fr, datei, verschluss=0.55, n=17, ab=0.0035):
    """Verwischt das fertige Bild entlang der Kamerafahrt (Verschluss 0,55 Bild), wenn sie schnell ist. Gilt für die Hausfront vor der Kamera."""
    import numpy as np
    k0, k1 = _kamera_bei(A, max(1.0, fr - verschluss / 2)), _kamera_bei(A, fr + verschluss / 2)
    pp = [Vector((x, 19.0, z)) for x, z in ((6.0, 4.0), (20.0, 4.0), (6.0, 18.0), (20.0, 18.0))]
    a = np.array([_auf_bild(k0, p) for p in pp])
    b = np.array([_auf_bild(k1, p) for p in pp])
    ma, mb = a.mean(0), b.mean(0)
    f = float(np.sqrt(((b - mb) ** 2).sum() / max(1e-9, ((a - ma) ** 2).sum())))
    if abs(f - 1.0) < ab and float(np.abs(mb - ma).max()) < ab:
        return False
    im = bpy.data.images.load(datei)
    im.colorspace_settings.name = 'Non-Color'
    w, h = im.size
    px = np.empty(w * h * 4, dtype=np.float32)
    im.pixels.foreach_get(px)
    bpy.data.images.remove(im)
    bild_ = px.reshape(h, w, 4)[:, :, :3] ** 2.2            # Licht mischen, nicht Farbwerte
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    X, Y = (xx + 0.5 - w / 2) / h, (yy + 0.5 - h / 2) / h
    summe = np.zeros_like(bild_)
    m = (ma + mb) / 2
    for i in range(n):
        u = i / (n - 1) - 0.5
        fu = f ** u
        t_ = m + (mb - ma) * u
        sx, sy = ((X - t_[0]) / fu + m[0]) * h + w / 2 - 0.5, ((Y - t_[1]) / fu + m[1]) * h + h / 2 - 0.5
        sx, sy = np.clip(sx, 0, w - 1.001), np.clip(sy, 0, h - 1.001)
        ix, iy = sx.astype(np.int32), sy.astype(np.int32)
        gx, gy = (sx - ix)[..., None], (sy - iy)[..., None]
        summe += (bild_[iy, ix] * (1 - gx) + bild_[iy, ix + 1] * gx) * (1 - gy) + (bild_[iy + 1, ix] * (1 - gx) + bild_[iy + 1, ix + 1] * gx) * gy
    aus = np.ones((h, w, 4), dtype=np.float32)
    aus[:, :, :3] = np.clip(summe / n, 0, 1) ** (1 / 2.2)
    ne = bpy.data.images.new("Bewegung", w, h, alpha=False)
    ne.colorspace_settings.name = 'Non-Color'
    ne.pixels.foreach_set(aus.ravel())
    ne.filepath_raw, ne.file_format = datei, 'PNG'
    ne.save()
    bpy.data.images.remove(ne)
    return True


def rechenzeit(sc, A, fr):
    """Was kostet in diesem Bild die Zeit? Rendert es mehrmals und lässt je eine Sache weg."""
    e = sc.eevee
    ta = t_alt((fr - 1) / FPS)

    def bild_(name, an=None, aus=None):
        for _ in range(2):
            zustand(A, ta)
        anwenden(A)
        if an:
            an()
        sc.render.filepath = os.path.join(AUS, "messung.png")
        tz = time.time()
        bpy.ops.render.render(write_still=True)
        print("MESSUNG Bild %d %-22s %.1f s" % (fr, name, time.time() - tz), flush=True)
        if aus:
            aus()

    def weg(objs):
        def f():
            for o in objs:
                for x in [o] + list(o.children_recursive):
                    x.hide_render = True
        return f

    bild_("aufwaermen")
    bild_("normal")
    bild_("ohne Tiefenunschärfe", lambda: setattr(A["kam"].cd.dof, "use_dof", False))
    bild_("ohne Raytracing", lambda: setattr(e, "use_raytracing", False), lambda: setattr(e, "use_raytracing", True))
    bild_("ohne ferne Stadt", weg([A["fern"]]))
    bild_("ohne Menge/Figuren", lambda: [setattr(o, "hide_render", True) for o in A["menge"]])
    bild_("ohne Glasröhre", weg([o for o in bpy.data.objects if o.name.startswith("MusRoehreGlas")]))
    bild_("ohne Glasfassade", weg([o for o in bpy.data.objects if o.name.startswith("MusGlas")]))
    bild_("ohne Funken/Tropfen", weg(A["funken"] + A["tropfen"] + A["fluss"] + A["spritzer"]))
    bild_("ohne Innenlampen", weg([o for o in bpy.data.objects if o.name.startswith("MusInnen")]))
    bild_("1 Schattenstrahl", lambda: setattr(e, "shadow_ray_count", 1), lambda: setattr(e, "shadow_ray_count", 2))


# ======================= Hauptprogramm =======================
def main():
    if args and args[0] == "untertitel":
        if not os.environ.get("UT_FEST"):
            untertitel_hoehen()
        untertitel_rendern()
        return
    if args and args[0] == "titel":          # Rohbild für das Cover → AUS/titel_roh.png
        sc, A = bauen()
        titelbild(A)
        SOLL.clear()
        titelbild(A)
        anwenden(A)
        os.makedirs(AUS, exist_ok=True)
        sc.render.filepath = os.path.join(AUS, "titel_roh.png")
        bpy.ops.render.render(write_still=True)
        print("BILD titel", flush=True)
        return
    von = int(args[0]) if len(args) > 0 else 1
    bis = int(args[1]) if len(args) > 1 else int(round(DAUER_NEU * FPS))
    t0 = time.time()
    sc, A = bauen()
    print("Aufbau %.1f s" % (time.time() - t0), flush=True)
    ordner = os.path.join(AUS, "frames")
    os.makedirs(ordner, exist_ok=True)
    nur = os.environ.get("NUR")
    messen = [int(x[1:]) for x in nur.split(",") if x.startswith("m")] if nur else []      # NUR=…,m100: Zeitmessung an Bild 100
    bilder = [int(x) for x in nur.split(",") if not x.startswith("m")] if nur else list(range(von, bis + 1))
    for fr in bilder:
        ziel = os.path.join(ordner, "f_%04d.png" % fr)
        if os.path.exists(ziel) and not os.environ.get("NEU"):
            continue
        t = (fr - 1) / FPS
        tz = time.time()
        ta = t_alt(t)
        zustand(A, ta)
        SOLL.clear()
        zustand(A, ta)   # zweiter Durchlauf: Figuren und IK mit der Kamera dieses Bildes
        anwenden(A)
        if os.environ.get("TROCKEN"):      # nur rechnen, nicht rendern: findet Programmfehler in Sekunden
            update()
            continue
        sc.frame_current = fr
        sc.render.filepath = ziel
        bpy.ops.render.render(write_still=True)
        if ta < PLAN[0][1] and bewegungsunschaerfe(A, fr, ziel):
            print("Bild %d: Bewegungsunschärfe" % fr)
        print("BILD %d t=%.2f (Plan %.2f) %.1f s" % (fr, t, ta, time.time() - tz), flush=True)
        if nur and len(bilder) <= 150:          # Probebilder: kleine JPG-Kopie für die Durchsicht
            kl = os.path.join(AUS, "klein")
            os.makedirs(kl, exist_ok=True)
            im = bpy.data.images.load(ziel)
            im.scale(540, 960)
            im.filepath_raw, im.file_format = os.path.join(kl, "museum_%04d.jpg" % fr), 'JPEG'
            im.save()
            bpy.data.images.remove(im)
    for fr in messen:
        rechenzeit(sc, A, fr)
    print("FERTIG %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
