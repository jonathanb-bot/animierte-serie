# Baugeschichten Folge 1 „Das Museum mit den Rohren außen“ – Hochkant-Short 1080×1920, 30 fps, 70 s.
# Plan: baugeschichten/folge01-museum/plan.md. Erst ohne Stimme (Jonathan 29.12.), Untertitel nach geplantem Text.
# Aufruf:  Blender -b -P film_museum.py -- [von] [bis]          (Bilder 1..2100 → AUS/frames/f_0001.png …)
#          Blender -b -P film_museum.py -- untertitel           (Untertitelbilder + ffmpeg-Liste)
# Umgebung: TEX (HDRI-Ordner), AUS, SKALA (Test 0.25), SAMPLES, NEU=1, NUR=1,30,60 (einzelne Bilder)
import sys, os, math, time, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_wz = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "block", "blender", "schiene")
if os.path.isdir(_wz):
    sys.path.insert(1, _wz)   # werkzeug.py (im Repo); auf dem iMac liegt es im selben Ordner
import bpy, bmesh
from mathutils import Vector, Matrix, Euler
import werkzeug as WZ
from werkzeug import F, N, L, AKTIV, sammlung, blick_rot, vmisch, glatt, ein, anteil, mischen, klemme, bild, text, emission, obj_aus_bm, bm_box, leer, DUNST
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
        if blende:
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
    W.stadt_fern()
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
    A["hammer"] = []
    for i in range(2):
        h = leer("Hammer%d" % i)
        obj_aus_bm("HKoerper", bm_box(0.3, 0.3, 0.6, (0, 0, 0.5)), W.M["kran"], parent=h)
        obj_aus_bm("HGriff", bm_box(0.7, 0.08, 0.08, (0, 0, 0.85)), W.M["schwarz"], parent=h)
        obj_aus_bm("HMeissel", WZ.bm_zyl(0.03, 0.03, 0.4, 8), W.M["stahl_weiss"], parent=h, loc=(0, 0, 0.0))
        A["hammer"].append(h)
    A["roller"] = leer("Roller")
    A["roller_stiel"] = obj_aus_bm("RollerStiel", WZ.bm_zyl(0.025, 0.025, 1.0, 8), W.M["holz"], parent=A["roller"], loc=(0, 0, 0))
    A["roller_stiel"].data.transform(Matrix.Translation((0, 0, 0.5)))
    A["roller_kopf"] = leer("RollerKopf", A["roller"])
    A["roller_rolle"] = obj_aus_bm("RollerRolle", WZ.bm_zyl(0.1, 0.1, 0.5, 16, 'Z'), W.M["weiss"], parent=A["roller_kopf"])
    A["schluessel"] = leer("Schluessel")
    obj_aus_bm("SchlStiel", bm_box(0.06, 0.04, 0.6), W.M["stahl_weiss"], parent=A["schluessel"])
    obj_aus_bm("SchlKopf", WZ.bm_torus(0.08, 0.035, 16, 6, 'Y'), W.M["stahl_weiss"], parent=A["schluessel"], loc=(0, 0, 0.32))
    A["seile"] = []
    for k in range(3):   # Stahlseile, an denen der Wal im Saal hängt (Länge über scale.z)
        A["seile"].append(obj_aus_bm("WalSeil", WZ.bm_zyl(0.025, 0.025, 1.0, 6), W.M["eisen"], parent=None))
        A["seile"][-1].data.transform(Matrix.Translation((0, 0, 0.5)))
    A["pokal"] = leer("Pokal")
    b = WZ.bm_lathe([(0.0, 0.0), (0.25, 0.0), (0.22, 0.08), (0.06, 0.15), (0.05, 0.45), (0.12, 0.55), (0.3, 0.9), (0.34, 1.15), (0.0, 1.15)], 32)
    obj_aus_bm("PokalK", b, W.M["gold"], glatt=True, parent=A["pokal"])
    # Tropfen (Leck) + Wasser für die Szene
    A["tropfen"] = [obj_aus_bm("Tropfen%d" % i, WZ.bm_kugel(0.06, 10, 6, 1, 1, 1.4), W.M["wasser"], glatt=True) for i in range(10)]
    A["fluss"] = [obj_aus_bm("Fluss%d" % i, WZ.bm_kugel(0.105, 12, 8, 1, 1, 1.35), W.M["wasser"], glatt=True) for i in range(136)]
    A["spritzer"] = [obj_aus_bm("Spritzer%d" % i, WZ.bm_kugel(0.05, 8, 6), W.M["wasser"], glatt=True) for i in range(24)]
    fm = [emission("Funke1", F("#ffd23a"), 1.0), emission("Funke2", F("#ff8a1e"), 1.0)]
    A["funken"] = [obj_aus_bm("Funke%d" % i, WZ.bm_kugel(0.028, 8, 6, 0.6, 0.6, 2.2), fm[i % 2]) for i in range(24)]
    neue_requisiten(A)
    AKTIV["coll"] = sammlung("Saal")
    A["saal"] = W.PalastSaal()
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


def neue_requisiten(A):
    """Requisiten der Fassung 3: Aubergine, Röntgenblick in die Wand, Wendeschild GESCHLOSSEN/OFFEN."""
    A["neu"] = []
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
    # Röntgenblick: dunkle Tafel mit den versteckten Rohren, liegt vor der Rückwand des Palastsaals (hinter dem Bild)
    o = W.INNEN_PALAST
    x = A["roentgen"] = leer("Roentgen", None, loc=o + Vector((0, 14.72, 4.6)))
    obj_aus_bm("RTafel", bm_box(8.4, 0.02, 7.4), emission("RTafelM", F("#16365e"), 1.0), parent=x)
    rahmen = emission("RRahmen", F("#7fd0ff"), 1.0)
    for (bx, bz, px, pz) in ((8.6, 0.12, 0, 3.7), (8.6, 0.12, 0, -3.7), (0.12, 7.5, 4.25, 0), (0.12, 7.5, -4.25, 0)):
        obj_aus_bm("RRand", bm_box(bx, 0.05, bz, (px, 0, pz)), rahmen, parent=x)
    linie = emission("RLinie", F("#2b5a8e"), 1.0)
    for k in range(-3, 4):
        obj_aus_bm("RL", bm_box(0.03, 0.03, 7.3, (k * 1.15, -0.005, 0)), linie, parent=x)
        obj_aus_bm("RL", bm_box(8.3, 0.03, 0.03, (0, -0.005, k * 1.1)), linie, parent=x)
    for (pts, rad, f) in (([(-4.1, 2.7), (-2.9, 2.7), (-2.9, -3.6)], 0.24, "blau"), ([(4.1, 1.9), (3.1, 1.9), (3.1, -3.6)], 0.2, "gelb"),
                          ([(-4.1, 0.4), (4.1, 0.4)], 0.27, "gruen"), ([(-4.1, -2.6), (0.4, -2.6), (0.4, 3.6)], 0.24, "gruen"), ([(-1.7, 3.6), (-1.7, 2.6), (4.1, 2.6)], 0.16, "gelb")):
        obj_aus_bm("RRohr", WZ.bm_rohr([Vector((px, -0.06, pz)) for px, pz in pts], rad, 16), emission("RRohr" + f, F({"blau": "#3f9be8", "gelb": "#ffc928", "gruen": "#4fc264"}[f]), 1.0), glatt=True, parent=x)
    # Wendeschild am Eingang des Museums
    g = A["wende"] = leer("Wendeschild")
    obj_aus_bm("WPfosten", WZ.bm_zyl(0.05, 0.05, 2.0, 12), W.M["stahl_weiss"], parent=g, loc=(0, 0.06, 1.0))
    obj_aus_bm("WFuss", WZ.bm_zyl(0.34, 0.3, 0.08, 24), W.M["schwarz"], parent=g, loc=(0, 0.06, 0.04))
    d = A["wende_t"] = leer("WendeTafel", g, loc=(0, 0.0, 1.62))
    obj_aus_bm("WTafelR", bm_box(1.75, 0.05, 0.74, (0, -0.03, 0)), W.M["rot"], parent=d)
    obj_aus_bm("WTafelG", bm_box(1.75, 0.05, 0.74, (0, 0.03, 0)), WZ.pbr("SchildGruen", F("#2f9e4f"), 0.5), parent=d)
    text("WText1", "GESCHLOSSEN", 0.235, W.M["weiss"], parent=d, loc=(0, -0.062, 0), rot=(math.pi / 2, 0, 0), tiefe=0.004)
    text("WText2", "OFFEN", 0.42, W.M["weiss"], parent=d, loc=(0, 0.062, 0), rot=(math.pi / 2, 0, math.pi), tiefe=0.004)
    A["neu"] = [A["aubergine"], A["roentgen"], A["wende"]]


# ======================= Hilfen =======================
def update():
    bpy.context.view_layer.update()


def setz(ob, h):
    if ob.hide_render != h:
        ob.hide_render = h


SOLL = {}   # gewünschte Sichtbarkeit der Requisiten in diesem Bild (erst am Ende anwenden, damit nichts hin und her schaltet)


def zeige(ob, an=True):
    SOLL[ob] = not an
    for o in ob.children_recursive:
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
    update()
    sp, el, ha = fig.arme[0 if seite < 0 else 1]
    lokal = fig.becken.matrix_world.inverted() @ Vector(ziel)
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
    update()
    return fig.arme[0 if seite < 0 else 1][2].matrix_world.translation.copy()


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


def wasser_tropfen(objs, t, an, p, n=None, fall=2.5):
    n = n or len(objs)
    for i, o in enumerate(objs):
        if not an or i >= n:
            SOLL[o] = True
            continue
        u = ((t * 1.6 + i / n) % 1.0)
        SOLL[o] = False
        o.location = Vector(p) + Vector((0.03 * math.sin(i * 7), -0.05, -fall * u * u))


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
    for h in A["hammer"]:
        zeige(h, False)
    for o in A["tropfen"] + A["spritzer"] + A["funken"] + A["fluss"]:
        SOLL[o] = True
    A["konfetti"].setze(0, (0, 0, 0), an=False)
    for tb in A["tauben"]:
        zeige(tb.g, False)
    FG.figurlicht((1, 1, 1))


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
    setz(bpy.data.collections["Saal"], i not in (15, 16, 23))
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
        zeige(A["schluessel"], True)
        hp = hand_welt(du, 1)
        A["schluessel"].location = hp
        A["schluessel"].rotation_euler = (0, 0.6 * math.sin(t * 9), 0)
        funken(A, t, True, (13.6, 16.9, h + 1.8), Vector((0, -1, 0)), 20)
        K.setze(vmisch((11.2, 11.6, h - 1.2), (11.8, 12.7, h + 0.2), ein(u)), vmisch((13.0, 16.4, h + 0.6), (12.9, 16.3, h + 1.1), ein(u)), 26, 4.0)

    elif i == 1:   # ---- Drohne über den Platz ----
        Li.richtung((0.5, 0.35, -0.78))
        K.setze(vmisch((-26.0, -80.0, 50.0), (-21.0, -71.0, 45.0), glatt(u)), (2.0, 12.0, 8.0), 20, None)
        menge(A, reihe(-26, 26, -16, 12, 26, seed=2), K, t)

    elif i == 2:   # ---- Banner, Chef und Rivale ----
        zeige(A["pokal"], True)
        A["pokal"].location = (-12.0, 13.9, 0)
        A["pokal"].scale = (0.9, 0.9, 0.9)
        chef = figur(A, "chef", (-13.25, 12.7, 0), K, "boese", 0.6, arm_r=(0.25, 0.3), arm_l=(0.2, 0.3))
        riv = figur(A, "rivale", (-10.75, 12.5, 0), K, "stolz", -0.6, arm_l=(0.5, 1.9), haende=("offen", "faust"))
        K.setze(vmisch((-12.5, 6.3, 1.5), (-11.6, 6.7, 1.5), glatt(u)), (-12.0, 13.4, 1.5), 20, 3.0)

    elif i == 3:   # ---- jüngster Ingenieur ----
        ang = mischen(-0.3, 0.3, glatt(u))
        mx, my = 2.0, 10.0
        du = figur(A, "du", (mx, my, 0), K, "verschmitzt", 0.0, arm_l=(1.2, 1.5), haende=("offen", "faust"))
        figur(A, "arbeiter", (mx - 1.25, my + 0.9, 0), K, "neutral", 0.5)
        figur(A, "arbeiter3", (mx + 1.3, my + 1.0, 0), K, "neutral", -0.5)
        figur(A, "arbeiter2", (mx + 0.2, my + 2.2, 0), K, "froh", -0.2)
        for f in (fig["arbeiter"], fig["arbeiter2"], fig["arbeiter3"]):
            f.root.scale = (FG.K * 1.18, FG.K * 1.18, FG.K * 1.18)
        zeige(A["zeitung"].g, False)
        pos = Vector((mx + 5.2 * math.sin(ang), my - 5.2 * math.cos(ang), 1.3))
        K.setze(pos, (mx, my + 0.6, 1.15), 22, 2.8)
        du.pose(dreh_zu=K.pos)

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
        lx = 13.0 if farbe == "blau" else 16.4
        lift.g.location = (lx, 16.0, 0)
        lift.hoehe(h)
        K.setze((lx - 2.6, 11.4, h + 1.0 + 0.5 * v), (x + 0.45, yp, h + 1.6), 30, 3.2)
        du = figur(A, "du", (lx - 0.5, 16.0, h + 0.06), K, "froh", 0.6)
        griff = Vector((lx - 0.15, 16.3, h + 1.15))
        greife2d(du, 1, griff)
        hp = hand_welt(du, 1)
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
        A["aubergine"].location = (13.36, 8.12, 1.42)
        A["aubergine"].scale = (max(0.02, q) * 0.92,) * 3
        A["aubergine"].rotation_euler = (0, 0.16 + 0.10 * math.sin(t * 9), 0.0)
        K.setze(vmisch((12.7, 5.0, 1.46), (12.9, 5.9, 1.42), glatt(u)), vmisch((12.7, 8.2, 1.3), (12.98, 8.2, 1.33), glatt(anteil(u, 0.35, 0.8))), 27, 2.8)

    elif i == 7:   # ---- „Warum hängt mein Klo an der Fassade?!“ ----
        chef = figur(A, "chef", (12.6, 8.2, 0), K, "schreien", 0.45, mund_offen=0.6 + 0.4 * abs(math.sin(t * 14)),
                     arm_l=(2.5, 0.2), arm_r=(0.3, 0.6), huepf=0.04 * abs(math.sin(t * 7)))
        chef.kopf_farbe("#a86ac0")
        K.setze(vmisch((10.4, 4.6, 0.9), (10.8, 5.0, 1.0), glatt(u)), (12.8, 8.6, 1.6), 26, 2.8)
        lift = A["lift"]
        zeige(lift.g, True)
        lift.g.location = (16.2, 16.4, 0)
        lift.hoehe(9.0)

    elif i == 8:   # ---- „Das ist nur das Wasser, Chef. Grün.“ ----
        lift = A["lift"]
        zeige(lift.g, True)
        lift.g.location = (16.2, 16.4, 0)
        lift.hoehe(9.0)
        du = figur(A, "du", (15.9, 16.4, 9.06), K, "verschmitzt" if u < 0.5 else "froh", 0.5, haende=("zeigen", "faust"))
        greife2d(du, 1, (16.9, 16.9, 10.6))
        K.setze(vmisch((14.2, 12.6, 12.4), (14.0, 12.9, 12.0), glatt(u)), (15.9, 16.4, 9.9), 30, 2.8)
        du.pose(dreh_zu=K.pos)
        greife2d(du, 1, (16.9, 16.9, 10.6))

    elif i == 9:   # ---- Marmorpalast ----
        Li.richtung((-0.3, -0.6, -0.74))
        figur(A, "arbeiter", (-2.6, -26.6, 4.12), K, "neutral", 0.3, arm_l=(1.6, 0.4), haende=("offen", "faust"))
        figur(A, "arbeiter2", (3.0, -26.6, 8.12), K, "froh", -0.3, arm_r=(1.4, 0.5))
        K.setze(vmisch((4.0, -2.0, 1.6), (2.0, -10.0, 6.0), glatt(u)), (0, -32, mischen(6, 12, glatt(u))), 22, None)

    elif i == 10:   # ---- Rivale: „Ölraffinerie!“ – steht vor seiner Treppe, hinter ihm drüben das bunte Rohrmuseum ----
        riv = figur(A, "rivale", (7.6, -20.3, 0.0), K, "lachen" if u > 0.2 else "stolz", 0.3,
                    arm_l=(2.15, 0.05), arm_r=(0.5, 1.6), haende=("zeigen", "offen"), mund_offen=0.5 + 0.5 * abs(math.sin(t * 12)))
        K.setze(vmisch((7.5, -25.2, 1.7), (7.6, -24.8, 1.75), glatt(u)), (13.0, 15.0, 8.0), 20, None)

    elif i == 11:   # ---- Eröffnung ----
        Li.richtung((-0.3, -0.6, -0.74))
        zeige(A["band"], True)
        A["band"].location = (0, -28.35, W.PAL_PODEST)          # auf dem Podest vor den Säulen
        schnitt = anteil(t, 34.2, 34.8)
        A["band_l"].rotation_euler = (0, 1.35 * schnitt, 0)
        A["band_r"].rotation_euler = (0, -1.35 * schnitt, 0)
        riv = figur(A, "rivale", (0.4, -27.7, W.PAL_PODEST), K, "lachen", 0.0, arm_l=(1.3, 0.3), arm_r=(2.4, 0.2), haende=("offen", "faust"))
        zeige(A["schere"], True)
        A["schere"].location = hand_welt(riv, 1)
        zeige(A["torte"], True)
        A["torte"].location = (0.9, -21.0, 0.0)                  # Tortentisch unten auf dem Platz
        A["torte"].rotation_euler = (0, 0, 0)
        A["torte"].scale = (0.6, 0.6, 0.6)
        figur(A, "reporterin", (-5.2, -25.3, treppe_z(-25.3)), K, "freude", 0.3, arm_l=(2.15, 0.4), arm_r=(2.1, 0.4), haende=("offen", "offen"))
        menge(A, reihe(-4.6, 0.9, -22.0, -20.6, 14, seed=5) + reihe(3.9, 5.6, -21.9, -21.2, 3, seed=6), K, t, huepf=1.0)
        A["konfetti"].setze(t, (0, -23, 2.5), True, 9.0, 12.0)
        K.setze(vmisch((-0.4, -12.6, 3.9), (0.1, -14.2, 3.8), glatt(u)), (0.6, -26.5, 3.2), 24, None)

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
        x = mischen(-40.0, -14.0, 1.0 - (1.0 - f) ** 2)
        A["laster"].setze(x, -2.0, 0.0)
        zeige(A["laster"].g, True)
        zeige(A["wal"].g, True)
        A["wal"].g.location = (x - 2.6, -2.0, 2.62)
        A["wal"].g.rotation_euler = (0, 0, 0)
        figur(A, "kind", (-8.2, -8.4, 0), K, "schock" if t > 40.4 else "neutral", 0.6, arm_l=(2.05, 0.5), arm_r=(2.0, 0.5), haende=("offen", "offen"))
        K.setze(vmisch((-3.8, -13.2, 1.9), (-4.4, -12.4, 2.0), glatt(u)), (-15.0, -2.0, 3.2), 20, None)
        menge(A, reihe(-30, -12, -10.5, -8.5, 7, seed=7), K, t)

    elif i == 14:   # ---- Wal steckt zwischen den Säulen (auf Rollwagen über die Holzrampe) ----
        Li.richtung((-0.3, -0.6, -0.74))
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
        figur(A, "arbeiter", (-1.7, yc + 5.6, ra.hoehe(yc + 5.6)), K, "verlegen", 0.0, arm_l=(1.5, 0.2), arm_r=(1.5, 0.2), neig=0.15)
        figur(A, "arbeiter3", (1.8, yc + 5.7, ra.hoehe(yc + 5.7)), K, "verlegen", 0.0, arm_l=(1.5, 0.2), arm_r=(1.5, 0.2), neig=-0.15)
        figur(A, "rivale", (3.4, -27.7, W.PAL_PODEST), K, "verlegen", -0.5, arm_r=(2.8, 1.8), haende=("faust", "offen"))
        K.setze(vmisch((8.6, -23.4, 4.3), (8.0, -24.0, 4.6), glatt(u)), (1.4, -28.6, 4.0), 22, None)

    elif i == 15:   # ---- Wasserrohr platzt im Palast ----
        o = W.INNEN_PALAST
        saal = A["saal"]
        w = glatt(anteil(t, TW(15, "platzt") - 0.05, TW(15, "platzt") + 0.4))
        saal.setze(wasser=w, risse=1.0 if t > TW(15, "platzt") - 0.1 else 0.0, pfuetze=glatt(anteil(t, TW(15, "platzt") + 0.4, 49.0)))
        for k, tr in enumerate(A["fluss"]):          # Tropfen fliegen auf Wurfbahnen aus der Wand
            weg = saal.strahl_wege[k % 4]
            f = ((k // 4) / 34.0 + t * 1.55 + 0.17 * (k % 4)) % 1.0
            an_ = w > 0.05 and f < w * 1.02
            SOLL[tr] = not an_
            if an_:
                g_ = f * (len(weg) - 1.001)
                p = weg[int(g_)].lerp(weg[int(g_) + 1], g_ - int(g_))
                tr.location = o + p + Vector((0.05 * math.sin(k * 7.3), 0.03 * math.sin(k * 3.1), 0.05 * math.cos(k * 5.7)))
                tr.scale = (1.0 + 0.5 * math.sin(k * 2.3),) * 3
        for k, sp in enumerate(A["spritzer"]):
            if w < 0.7:
                SOLL[sp] = True
                continue
            e = o + saal.strahl_enden[k % 4]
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
        saal.setze(wasser=0.0, risse=1.0, pfuetze=1.0, schild=True)
        FG.figurlicht((1.0, 0.92, 0.82))
        for k, (nm, x) in enumerate((("arbeiter", 0.9), ("arbeiter3", 3.4))):
            f = figur(A, nm, o + Vector((x, 12.8, 0.0)), K, "neutral", 0.0, arm_l=(0.6, 0.6), arm_r=(0.6, 0.6),
                      huepf=0.03 * abs(math.sin(t * 50 + k)))
            h = A["hammer"][k]
            zeige(h, True)
            h.location = o + Vector((x, 12.55, 0.16 + 0.03 * math.sin(t * 60 + k)))
            for s_ in (-1, 1):
                greife2d(f, s_, h.location + Vector((0.31 * s_, 0, 0.85)))
        figur(A, "rivale", o + Vector((-2.2, 8.7, 0)), K, "traurig", -0.3)
        schwenk = glatt(anteil(t, 49.7, 50.6))
        K.setze(vmisch(o + Vector((2.0, 6.6, 1.6)), o + Vector((-3.4, 3.3, 1.6)), schwenk),
                vmisch(o + Vector((2.1, 13.0, 1.5)), o + Vector((-3.4, 9.0, 1.5)), schwenk), 22, 3.0)

    elif i == 17:   # ---- Bei dir platzt auch ein Rohr ----
        x, yp, r = mus.rohr_pos[("gruen", 22.3)]
        ws = TW(17, "also") - 0.06
        if t < ws:
            wasser_tropfen(A["tropfen"], t, True, (x, yp - r - 0.02, 5.2), 8, 4.5)
            K.setze(vmisch((x - 1.5, yp - 5.0, 4.0), (x - 0.7, yp - 3.0, 4.8), ein(anteil(t, a, ws))), (x, yp, 5.0), 30, 2.8)
        else:       # „also machst du auch dicht. Nee, Spaß!“
            nee = TW(17, "Nee") - 0.05
            zeige(A["wende"], True)
            A["wende"].location = (1.1, 9.4, 0)
            d = glatt(anteil(t, nee, nee + 0.32))
            A["wende_t"].rotation_euler = (0, 0, math.pi * d)
            du = figur(A, "du", (2.75, 9.55, 0), K, "traurig" if t < nee else "lachen", -0.4 if t < nee else 0.0, arm_l=(0.25, 0.3) if t < nee else (1.5, 1.7), arm_r=(1.35, 0.35), haende=("offen", "offen"),
                       huepf=0.10 * abs(math.sin((t - nee) * 12)) if t > nee else 0.0)
            K.setze(vmisch((1.5, 4.7, 1.45), (1.9, 5.3, 1.4), glatt(anteil(t, ws, b))), (1.95, 9.4, 1.18), 24, 2.8)

    elif i == 18:   # ---- Arbeiter auf der Leiter, Museum bleibt offen ----
        x, yp, r = mus.rohr_pos[("gruen", 22.3)]
        zeige(A["leiter"], True)
        A["leiter"].location = (x - 1.0, yp - r - 1.45, 0)
        A["leiter"].rotation_euler = (math.radians(-12), 0, 0)
        arb = figur(A, "arbeiter", (x - 1.0, yp - r - 1.0, 3.1), K, "froh", 0.4)
        greife2d(arb, 1, (x - 0.1, yp - r - 0.05, 5.1))
        zeige(A["schluessel"], True)
        A["schluessel"].location = hand_welt(arb, 1)
        A["schluessel"].rotation_euler = (0, 0.5 * math.sin(t * 6), 0)
        wasser_tropfen(A["tropfen"], t, t < 55.8, (x, yp - r - 0.02, 5.2), 6, 4.5)
        # Besucher hinter der Glasfassade (Erdgeschoss), sie gehen weiter
        menge(A, [(x - 8 + ((t * 1.1 + k * 3.1) % 14), 23.5 + (k % 3) * 1.2, 0.27) for k in range(7)], K, t)
        K.setze(vmisch((x + 1.6, yp - 9.0, 2.0), (x + 0.6, yp - 7.6, 5.0), glatt(u)), (x - 0.8, yp + 2.0, 4.2), 24, None)

    elif i == 19:   # ---- doppelt hoher Saal im Museum: der Wal hängt frei, Leute laufen darunter ----
        z0 = W.MUS_HALLE * W.MUS_ETAGE + 0.29
        decke = (W.MUS_HALLE + 2) * W.MUS_ETAGE - 0.25
        zeige(A["wal"].g, True)
        wp = Vector((-3.0, 32.0, z0 + 4.3))
        A["wal"].g.location = wp
        A["wal"].g.rotation_euler = (0, 0, math.radians(150 + 2 * math.sin(t * 0.8)))   # Kopf schräg zur Kamera
        for k, s in enumerate(A["seile"]):
            zeige(s, True)
            p = wp + Matrix.Rotation(A["wal"].g.rotation_euler.z, 3, 'Z') @ Vector(((-3.0, 0.5, 3.0)[k], 0.0, (0.92, 1.5, 1.68)[k]))
            s.location = p
            s.scale = (1, 1, decke - p.z)
        figur(A, "kind", (-15.5, 26.0, z0), K, "freude", 0.3, arm_l=(2.2, 0.1), haende=("zeigen", "faust"), hoch=0.8)
        menge(A, [(-12.5 + k * 1.9, 27.8 + (k % 3) * 2.0, z0) for k in range(8)], K, t)
        K.setze(vmisch((-19.4, 22.8, z0 + 1.3), (-18.8, 23.2, z0 + 1.5), glatt(u)), (-5.0, 30.5, z0 + 3.2), 17, None)

    elif i == 20:   # ---- Chef nicht mehr lila ----
        chef = figur(A, "chef", (13.0, 9.0, 0), K, "lachen", 0.3, arm_l=(1.4, 1.6), haende=("daumen", "faust"))
        chef.kopf_farbe(FG.KOPF)
        du = figur(A, "du", (14.3, 9.3, 0), K, "lachen", -0.3, arm_r=(0.5, 1.0))
        ang = mischen(-0.35, 0.25, glatt(u))
        K.setze((13.65 + 4.9 * math.sin(ang), 9.1 - 4.9 * math.cos(ang), 1.3), (13.65, 9.1, 1.25), 26, 2.8)
        chef.pose(dreh_zu=K.pos, arm_l=(1.4, 1.6))
        du.pose(dreh_zu=K.pos, arm_r=(0.5, 1.0))

    elif i == 22:   # ---- die halbe Stadt zeigt dir den Vogel (Blick von deiner Hebebühne) ----
        K.setze(vmisch((8.0, 9.6, 3.5), (8.7, 8.7, 3.1), glatt(u)), (8.3, 3.0, 1.15), 22, None)
        lt = 0.028 * math.sin(t * 26)
        for k, (nm, x, y, aus, bl) in enumerate((("reporterin", 7.0, 4.1, "boese", 0.25), ("arbeiter3", 9.7, 4.3, "neutral", -0.25), ("kind", 8.35, 5.0, "lachen", 0.0))):
            f = figur(A, nm, (x, y, 0), K, aus, bl, hoch=0.35, haende=("zeigen", "faust"), kopf_neig=0.05 * math.sin(t * 5 + k))
            update()
            kp = f.kopf_f.matrix_world.translation.copy()
            re_ = (f.becken.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized()
            g_ = 0.8 if nm == "kind" else 1.0
            greife2d(f, 1, kp + re_ * (0.40 * g_ + lt) + Vector((0, 0, 0.10 * g_)))
            tb = A["tauben"][k]
            zeige(tb.g, True)
            tb.setze((kp.x, kp.y, kp.z + (0.33 if nm != "kind" else 0.36) * 1.0), math.atan2(K.pos[0] - kp.x, -(K.pos[1] - kp.y)) - math.pi / 2 + 0.5 * math.sin(t * 3 + k), pick=max(0.0, math.sin(t * 8 + k * 2)) ** 4)
        menge(A, [(5.0, 1.6, 0), (6.4, 0.9, 0), (7.7, 1.9, 0), (9.0, 1.1, 0), (10.6, 1.8, 0), (11.8, 0.7, 0), (4.0, -0.6, 0), (8.2, -0.9, 0), (10.0, -1.0, 0), (12.6, -1.4, 0), (6.0, -1.9, 0)], K, t)

    elif i == 23:   # ---- Röntgenblick: im Palast stecken alle Rohre in der Wand, auch hinter dem teuersten Bild ----
        o = W.INNEN_PALAST
        A["saal"].setze()
        FG.figurlicht((1.0, 0.92, 0.82))
        ro = TW(23, "Rohre") - 0.1
        q = glatt(anteil(t, ro, ro + 0.3)) * (1 - glatt(anteil(t, b - 0.35, b - 0.02)))
        zeige(A["roentgen"], q > 0.02)
        A["roentgen"].scale = (max(0.02, q), 1, max(0.02, q))
        riv = figur(A, "rivale", o + Vector((-2.0, 6.2, 0)), K, "stolz", 0.4, arm_l=(0.5, 1.9), haende=("offen", "zeigen"))
        update()
        greife2d(riv, -1, riv.kopf_f.matrix_world.translation + Vector((-0.05, 0, -0.18)))
        K.setze(vmisch(o + Vector((0.8, -0.8, 2.5)), o + Vector((0.4, 0.6, 2.8)), glatt(u)), o + Vector((0, 15.0, 4.5)), 20, None)

    elif i == 24:   # ---- „sonst wird dein Chef wieder lila“ ----
        li = TW(24, "lila")
        lila = glatt(anteil(t, li - 0.7, li + 0.2))
        chef = figur(A, "chef", (12.6, 8.2, 0), K, "neutral" if lila < 0.25 else "wuetend", 0.0, arm_l=(1.25, 0.5), haende=("zeigen", "faust"), kopf_neig=0.05 * math.sin(t * 40) * lila)
        c0, c1 = F(FG.KOPF), F("#a86ac0")
        chef.kopf_farbe(tuple(c0[k] + (c1[k] - c0[k]) * lila for k in range(3)) + (1,))
        figur(A, "du", (14.05, 9.3, 0), K, "froh" if lila < 0.4 else "schock", -0.5, arm_l=(1.4, 1.7), arm_r=(1.3, 1.6), haende=("offen", "offen"))
        K.setze(vmisch((12.7, 4.2, 1.42), (12.75, 5.2, 1.40), glatt(u)), (13.0, 8.4, 1.24), 25, 2.8)

    else:   # ---- Drohnenflug zurück ----
        chef = figur(A, "chef", (13.0, 9.0, 0), K, "lachen", 0.3)
        figur(A, "du", (14.3, 9.3, 0), K, "lachen", -0.3)
        tauben(A, [((9.2, 9.9, 10.6, 11.2, 16.3, 17.0, 17.6, 18.3)[k], 6.2 - (k % 2) * 0.5) for k in range(8)], t, K, flug=1.0, t0=64.8)
        menge(A, [p for p in reihe(-30, 30, -16, 10, 48, seed=9) if (p[0] - 14.0) ** 2 + (p[1] - 3.5) ** 2 > 36.0][:40], K, t)
        K.setze(vmisch((14.2, 3.4, 2.0), (-8.0, -40.0, 34.0), ein(u)), vmisch((13.7, 9.0, 1.4), (0.0, 26.0, 12.0), ein(u)), 20, None)


def PAL_PODEST_Z():
    return W.PAL_PODEST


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

    hindernisse_obj = [A["zeitung"].g, A["saal"].schild] + [o for o in A["mus"].bauzaun.children if o.name.startswith("BannerT")]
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


# ======================= Hauptprogramm =======================
def main():
    if args and args[0] == "untertitel":
        if not os.environ.get("UT_FEST"):
            untertitel_hoehen()
        untertitel_rendern()
        return
    von = int(args[0]) if len(args) > 0 else 1
    bis = int(args[1]) if len(args) > 1 else int(round(DAUER_NEU * FPS))
    t0 = time.time()
    sc, A = bauen()
    print("Aufbau %.1f s" % (time.time() - t0), flush=True)
    ordner = os.path.join(AUS, "frames")
    os.makedirs(ordner, exist_ok=True)
    nur = os.environ.get("NUR")
    bilder = [int(x) for x in nur.split(",")] if nur else list(range(von, bis + 1))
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
        print("BILD %d t=%.2f (Plan %.2f) %.1f s" % (fr, t, ta, time.time() - tz), flush=True)
        if nur and len(bilder) <= 150:          # Probebilder: kleine JPG-Kopie für die Durchsicht
            kl = os.path.join(AUS, "klein")
            os.makedirs(kl, exist_ok=True)
            im = bpy.data.images.load(ziel)
            im.scale(540, 960)
            im.filepath_raw, im.file_format = os.path.join(kl, "museum_%04d.jpg" % fr), 'JPEG'
            im.save()
            bpy.data.images.remove(im)
    print("FERTIG %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
