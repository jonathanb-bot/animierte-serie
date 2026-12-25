"""Testfigur als VRM 1.0 erzeugen (Jonathan 25.12.: „alles installieren“) – prüft die Kette Blender → glTF → VRM → three-vrm.
Eine glatte Figur in T-Pose mit benanntem Skelett (VRM-Knochennamen), Haut-/Kleidungsmaterial, zwei Augen. Ergebnis: block/modelle/testfigur.vrm
Aufruf (aus dem Projektordner):  python3 block/blender/vrm_testfigur.py      (vorher: pip install -r block/blender/anforderungen.txt)"""
import bpy, bmesh, json, struct, os, math
from mathutils import Vector

ZIEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "modelle", "testfigur.vrm")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# --- Skelett in T-Pose (Blender: z oben, Figur schaut nach −y, linke Seite = +x → im glTF: schaut nach +z, links = +x wie VRM 1.0)
K = {  # name: (kopf, ende, eltern)
  "hips": ((0, 0, 0.95), (0, 0, 1.08), None), "spine": ((0, 0, 1.08), (0, 0, 1.25), "hips"), "chest": ((0, 0, 1.25), (0, 0, 1.45), "spine"),
  "neck": ((0, 0, 1.45), (0, 0, 1.55), "chest"), "head": ((0, 0, 1.55), (0, 0, 1.80), "neck"),
  "leftUpperLeg": ((0.1, 0, 0.93), (0.1, 0, 0.5), "hips"), "leftLowerLeg": ((0.1, 0, 0.5), (0.1, 0, 0.08), "leftUpperLeg"),
  "leftFoot": ((0.1, 0, 0.08), (0.1, -0.12, 0.03), "leftLowerLeg"), "leftToes": ((0.1, -0.12, 0.03), (0.1, -0.2, 0.03), "leftFoot"),
  "leftShoulder": ((0.04, 0, 1.42), (0.17, 0, 1.42), "chest"), "leftUpperArm": ((0.17, 0, 1.42), (0.44, 0, 1.42), "leftShoulder"),
  "leftLowerArm": ((0.44, 0, 1.42), (0.69, 0, 1.42), "leftUpperArm"), "leftHand": ((0.69, 0, 1.42), (0.79, 0, 1.42), "leftLowerArm"),
}
for n, (a, b, e) in list(K.items()):
    if n.startswith("left"):
        K["right" + n[4:]] = ((-a[0], a[1], a[2]), (-b[0], b[1], b[2]), None if e is None else ("right" + e[4:] if e.startswith("left") else e))
arm_d = bpy.data.armatures.new("Skelett"); arm = bpy.data.objects.new("Skelett", arm_d); sc.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode="EDIT")
for n, (a, b, e) in K.items():
    eb = arm_d.edit_bones.new(n); eb.head, eb.tail = Vector(a), Vector(b)
for n, (a, b, e) in K.items():
    if e: eb = arm_d.edit_bones[n]; eb.parent = arm_d.edit_bones[e]; eb.use_connect = False
bpy.ops.object.mode_set(mode="OBJECT")

# --- Körper: Punktgerüst + Skin-Modifier (eine durchgehende, glatte Oberfläche), dann Modifier anwenden
R = {"hips": 0.13, "spine": 0.12, "chest": 0.15, "neck": 0.055, "head": 0.105, "kopfoben": 0.1, "leftUpperArm": 0.065, "leftLowerArm": 0.05, "leftHand": 0.045,
     "handspitze": 0.035, "leftUpperLeg": 0.085, "leftLowerLeg": 0.06, "leftFoot": 0.05, "zehen": 0.04, "leftShoulder": 0.07}
P = {"becken": (0, 0, 0.95), "bauch": (0, 0, 1.12), "brust": (0, 0, 1.3), "hals": (0, 0, 1.48), "kopf": (0, 0, 1.64), "kopfoben": (0, 0, 1.76),
     "schulterL": (0.17, 0, 1.42), "ellL": (0.44, 0, 1.42), "handL": (0.69, 0, 1.42), "spitzeL": (0.79, 0, 1.42),
     "hufteL": (0.1, 0, 0.9), "knieL": (0.1, 0, 0.5), "knoechelL": (0.1, 0, 0.08), "zehenL": (0.1, -0.17, 0.04)}
for n, p in list(P.items()):
    if n.endswith("L"): P[n[:-1] + "R"] = (-p[0], p[1], p[2])
RAD = {"becken": 0.13, "bauch": 0.115, "brust": 0.15, "hals": 0.055, "kopf": 0.11, "kopfoben": 0.095, "schulter": 0.065, "ell": 0.048, "hand": 0.045, "spitze": 0.03,
       "hufte": 0.085, "knie": 0.06, "knoechel": 0.048, "zehen": 0.04}
KANTEN = [("becken", "bauch"), ("bauch", "brust"), ("brust", "hals"), ("hals", "kopf"), ("kopf", "kopfoben")]
for s in "LR":
    KANTEN += [("brust", "schulter" + s), ("schulter" + s, "ell" + s), ("ell" + s, "hand" + s), ("hand" + s, "spitze" + s),
               ("becken", "hufte" + s), ("hufte" + s, "knie" + s), ("knie" + s, "knoechel" + s), ("knoechel" + s, "zehen" + s)]
namen = list(P); me = bpy.data.meshes.new("Koerper"); me.from_pydata([P[n] for n in namen], [(namen.index(a), namen.index(b)) for a, b in KANTEN], [])
koerper = bpy.data.objects.new("Koerper", me); sc.collection.objects.link(koerper)
sk = koerper.modifiers.new("haut", "SKIN"); sk.use_smooth_shade = True
for i, n in enumerate(namen):
    r = RAD[n.rstrip("LR")] if n.rstrip("LR") in RAD else RAD[n]; me.skin_vertices[0].data[i].radius = (r, r)
me.skin_vertices[0].data[0].use_root = True
koerper.modifiers.new("glatt", "SUBSURF").levels = 2
bpy.context.view_layer.objects.active = koerper; koerper.select_set(True)
for m in list(koerper.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)

# --- Materialien: Haut (Kopf, Hals, Hände) und Kleidung (Rest), je Fläche nach dem nächsten Knochen
def mat(name, farbe, rau):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*farbe, 1); b.inputs["Roughness"].default_value = rau; return m
koerper.data.materials.append(mat("Kleidung", (0.07, 0.09, 0.2), 0.6)); koerper.data.materials.append(mat("Haut", (0.85, 0.62, 0.5), 0.5))
def abstand(p, a, b):
    a, b = Vector(a), Vector(b); ab = b - a; t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared)); return (p - (a + ab * t)).length
HAUT = {"head", "neck", "leftHand", "rightHand"}
def naechste(p, k=2):
    d = sorted((abstand(p, a, b), n) for n, (a, b, e) in K.items()); return d[:k]
for poly in koerper.data.polygons:
    poly.material_index = 1 if naechste(Vector(poly.center), 1)[0][1] in HAUT else 0

# --- Gewichte: jeder Punkt hängt an den zwei nächsten Knochen (weich gemischt), Armature-Modifier
grp = {n: koerper.vertex_groups.new(name=n) for n in K}
for v in koerper.data.vertices:
    (d1, n1), (d2, n2) = naechste(v.co, 2); w1 = 1 / max(d1, 1e-4) ** 4; w2 = 1 / max(d2, 1e-4) ** 4
    grp[n1].add([v.index], w1 / (w1 + w2), "REPLACE"); grp[n2].add([v.index], w2 / (w1 + w2), "REPLACE")
koerper.parent = arm; am = koerper.modifiers.new("skelett", "ARMATURE"); am.object = arm

# --- Augen (schwarz glänzend) am Kopfknochen
auge_m = mat("Auge", (0.01, 0.01, 0.015), 0.15)
for s in (1, -1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.018, location=(0.04 * s, -0.1, 1.66), segments=16, ring_count=8); a = bpy.context.object; a.name = "Auge" + ("L" if s > 0 else "R")
    a.data.materials.append(auge_m); w = a.matrix_world.copy(); a.parent = arm; a.parent_type = "BONE"; a.parent_bone = "head"; a.matrix_world = w

# --- glTF (GLB) exportieren, dann die VRM-1.0-Erweiterung (Knochenzuordnung + Lizenzangaben) hineinschreiben
glb = ZIEL[:-4] + ".glb"
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=glb, export_format="GLB", export_yup=True, export_skins=True, export_animations=False, export_apply=False)
d = open(glb, "rb").read(); off = 12; ch = []
while off < len(d):
    n, typ = struct.unpack("<I4s", d[off:off + 8]); ch.append([typ, d[off + 8:off + 8 + n]]); off += 8 + n
g = json.loads(ch[0][1]); idx = {nd.get("name"): i for i, nd in enumerate(g["nodes"])}
fehlt = [n for n in K if n not in idx]; assert not fehlt, f"Knochen fehlen im Export: {fehlt}"
g.setdefault("extensionsUsed", []).append("VRMC_vrm")
# Anime-Schattierung wie bei VRoid-Figuren: MToon mit harter Schattenkante und dünnem dunklem Umriss
g["extensionsUsed"].append("VRMC_materials_mtoon")
for m in g.get("materials", []):
    farbe = m.get("pbrMetallicRoughness", {}).get("baseColorFactor", [1, 1, 1, 1])
    m.setdefault("extensions", {})["VRMC_materials_mtoon"] = {
        "specVersion": "1.0", "transparentWithZWrite": False, "renderQueueOffsetNumber": 0,
        "shadeColorFactor": [c * 0.5 for c in farbe[:3]], "shadingShiftFactor": -0.05, "shadingToonyFactor": 0.92, "giEqualizationFactor": 0.9,
        "parametricRimColorFactor": [0, 0, 0], "rimLightingMixFactor": 1.0, "parametricRimFresnelPowerFactor": 5.0, "parametricRimLiftFactor": 0.0,
        "outlineWidthMode": "worldCoordinates", "outlineWidthFactor": 0.0045, "outlineColorFactor": [0.04, 0.035, 0.05], "outlineLightingMixFactor": 0.0}
g.setdefault("extensions", {})["VRMC_vrm"] = {
  "specVersion": "1.0",
  "meta": {"name": "Testfigur", "version": "1", "authors": ["Claude (für Jonathan)"], "licenseUrl": "https://vrm.dev/licenses/1.0/",
           "avatarPermission": "everyone", "allowExcessivelyViolentUsage": True, "allowExcessivelySexualUsage": False, "commercialUsage": "corporation",
           "allowPoliticalOrReligiousUsage": False, "allowAntisocialOrHateUsage": False, "creditNotation": "unnecessary", "allowRedistribution": True,
           "modification": "allowModificationRedistribution"},
  "humanoid": {"humanBones": {n: {"node": idx[n]} for n in K}},
}
j = json.dumps(g, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
ch[0][1] = j; aus = b"".join(struct.pack("<I4s", len(c), t) + c for t, c in ch)
open(ZIEL, "wb").write(struct.pack("<4sII", b"glTF", 2, 12 + len(aus)) + aus); os.remove(glb)
print("VRM geschrieben:", os.path.normpath(ZIEL), round(os.path.getsize(ZIEL) / 1024), "KB,", len(K), "Knochen,", len(koerper.data.vertices), "Punkte")
