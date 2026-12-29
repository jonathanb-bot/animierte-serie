# Figurenblatt der Baugeschichten: alle Figuren + Gesichter, zum Vergleich mit dem Vorbild.
# Aufruf: Blender -b -P figurenblatt.py   (Umgebung: AUS = Ausgabeordner, SKALA = 0.5 für Test)
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_wz = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "block", "blender", "schiene")
if os.path.isdir(_wz):
    sys.path.insert(1, _wz)   # werkzeug.py (im Repo); auf dem iMac liegt es im selben Ordner
import bpy
import figuren2d as FG
from werkzeug import F, N, L, pbr, obj_aus_bm, bm_box, blick_rot, emission

AUS = os.environ.get("AUS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ausgabe"))
SKALA = float(os.environ.get("SKALA", "1.0"))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
sc.render.resolution_percentage = int(100 * SKALA)
sc.view_settings.view_transform = 'Standard'
try:
    sc.eevee.taa_render_samples = 16
except Exception:
    pass
w = bpy.data.worlds.new("W")
sc.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = F("#bfe0f2")
w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
boden = obj_aus_bm("Boden", bm_box(60, 30, 0.1, (0, 10, -0.05)), pbr("Boden", F("#d9d2c2"), 0.8))
sl = bpy.data.lights.new("Sonne", 'SUN')
sl.energy = 3.0
so = bpy.data.objects.new("Sonne", sl)
sc.collection.objects.link(so)
so.rotation_euler = (math.radians(50), 0, math.radians(30))

cd = bpy.data.cameras.new("K")
cd.type = 'ORTHO'
co = bpy.data.objects.new("K", cd)
sc.collection.objects.link(co)
sc.camera = co
os.makedirs(AUS, exist_ok=True)

# ---- Blatt 1: Besetzung ----
B = FG.besetzung()
reihe = [("du", "froh", 0.35, dict(arm_l=(2.3, 0.5)), ("offen", "faust")),
         ("chef", "wuetend", -0.3, dict(arm_r=(2.6, 0.3)), ("faust", "faust")),
         ("rivale", "stolz", -0.45, dict(arm_l=(0.5, 1.6)), ("offen", "faust")),
         ("arbeiter", "lachen", 0.2, {}, ("daumen", "faust")),
         ("reporterin", "neutral", 0.5, dict(arm_l=(0.6, 1.2)), ("zeigen", "faust")),
         ("kind", "schock", 0.0, {}, ("offen", "offen"))]
x = -5.6
for nm, aus, bl, kw, (hl, hr) in reihe:
    f = B[nm]
    f.sichtbar(True)
    f.ausdruck(aus)
    f.blick(bl)
    f.haende(hl, hr)
    f.pose(pos=(x, 0, 0), **kw)
    if nm == "chef":
        f.kopf_farbe("#c9a3d6")
    x += 2.25 if nm != "chef" else 2.4
cd.ortho_scale = 13.2
co.location = (0.0, -12, 1.45)
co.rotation_euler = blick_rot(co.location, (0.0, 0, 1.45))
sc.render.filepath = os.path.join(AUS, "figurenblatt_besetzung.png")
bpy.ops.render.render(write_still=True)

# ---- Blatt 2: Gesichter (nur Köpfe, Raster) ----
for f in B.values():
    f.sichtbar(False)

def nur_kopf(f):
    for o in f.alle:
        p, im_kopf = o, False
        while p is not None:
            if p == f.kopf:
                im_kopf = True
                break
            p = p.parent
        if not im_kopf:
            o.hide_render = True

ausdruecke = ["neutral", "froh", "verschmitzt", "stolz", "lachen", "wuetend", "schock", "verlegen", "traurig", "seekrank", "schlafen", "reden"]
blicke = [0.0, 0.3, 0.5, -0.4, 0.0, 0.2, 0.0, -0.3, 0.0, 0.4, 0.0, 0.6]
for i, aus in enumerate(ausdruecke):
    f = FG.Figur2D("Kopf%d" % i, oben="#3fa34d", hose="#2a4674", haare="stachel", haarfarbe="#6b3418", bleistift=True)
    f.sichtbar(True)
    f.ausdruck(aus)
    f.blick(blicke[i])
    col, row = i % 6, i // 6
    f.pose(pos=(-2.7 + col * 0.9, 0, -row * 0.95))
    nur_kopf(f)
extra = [("ChefLila", dict(oben="#2d3f6b", hose="#232b44", rumpf_b=0.8, rumpf_h=0.86, bein=0.5, haare="kranz", haarfarbe="#9a9792",
                          bart="walross", bartfarbe="#8e8a86", brille=True, kragen=True, fliege="#d8262c", knoepfe="#e8b030", revers="#22325a"), "wuetend", -0.2, "#a86ac0"),
         ("RivaleLacht", dict(oben="#f4f2ec", hose="#e2ded6", rumpf_b=0.5, rumpf_h=0.95, bein=0.8, haare="tolle", haarfarbe="#e3bb52",
                             kragen=True, krawatte="#7fc4e8", revers="#e2ded6"), "lachen", 0.3, None)]
for j, (nm, kw, aus, bl, kf) in enumerate(extra):
    f = FG.Figur2D(nm, **kw)
    f.sichtbar(True)
    f.ausdruck(aus)
    f.blick(bl)
    if kf:
        f.kopf_farbe(kf)
    # Kopfhöhe angleichen (andere Beinlänge)
    dz = (0.58 + 0.05 + 0.3 + 0.8) - (kw["bein"] + 0.05 + 0.3 + kw["rumpf_h"])
    f.pose(pos=(2.7, 0, (-j * 0.95 + dz * FG.K)))
    nur_kopf(f)
cd.ortho_scale = 6.6
co.location = (0.0, -12, 0.82)
co.rotation_euler = blick_rot(co.location, (0.0, 0, 0.82))
boden.hide_render = True
sc.render.filepath = os.path.join(AUS, "figurenblatt_gesichter.png")
bpy.ops.render.render(write_still=True)
print("FIGURENBLATT FERTIG")
