"""Machbarkeitstest (25.12.): glatte Figur mit automatisch erzeugtem Skelett, echtes Licht, Cycles auf der CPU, Renderzeit messen.
Aufruf: python3 block/blender/test_render.py [Samples]   → block/blender/test_cycles.png (in der Cloud: ~29 s pro 1080p-Bild bei 48 Samples)
EEVEE (der schnelle Renderer) braucht eine Grafikkarte und läuft hier nicht."""
import bpy, time, math, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
# Figur aus einem Punkt-Skelett + Skin-Modifier (wird glatt und bekommt automatisch ein Armature-Skelett)
P = {"becken": (0, 0, 1.0), "bauch": (0, 0, 1.2), "brust": (0, 0, 1.42), "hals": (0, 0, 1.6), "kopf": (0, 0, 1.78), "scheitel": (0, 0, 1.92),
     "schulterL": (0.2, 0, 1.52), "ellL": (0.42, 0.05, 1.3), "handL": (0.55, 0.15, 1.12), "schulterR": (-0.2, 0, 1.52), "ellR": (-0.38, -0.1, 1.32), "handR": (-0.48, -0.32, 1.38),
     "hufteL": (0.1, 0, 0.95), "knieL": (0.14, -0.08, 0.52), "fussL": (0.15, 0.02, 0.08), "hufteR": (-0.1, 0, 0.95), "knieR": (-0.16, 0.12, 0.5), "fussR": (-0.2, 0.25, 0.08)}
R = {"becken": 0.13, "bauch": 0.12, "brust": 0.15, "hals": 0.055, "kopf": 0.12, "scheitel": 0.1, "schulterL": 0.07, "ellL": 0.05, "handL": 0.045, "schulterR": 0.07, "ellR": 0.05, "handR": 0.045,
     "hufteL": 0.085, "knieL": 0.06, "fussL": 0.05, "hufteR": 0.085, "knieR": 0.06, "fussR": 0.05}
K = [("becken", "bauch"), ("bauch", "brust"), ("brust", "hals"), ("hals", "kopf"), ("kopf", "scheitel"), ("brust", "schulterL"), ("schulterL", "ellL"), ("ellL", "handL"), ("brust", "schulterR"), ("schulterR", "ellR"), ("ellR", "handR"),
     ("becken", "hufteL"), ("hufteL", "knieL"), ("knieL", "fussL"), ("becken", "hufteR"), ("hufteR", "knieR"), ("knieR", "fussR")]
namen = list(P); me = bpy.data.meshes.new("figur"); me.from_pydata([P[n] for n in namen], [(namen.index(a), namen.index(b)) for a, b in K], []); ob = bpy.data.objects.new("Figur", me); sc.collection.objects.link(ob)
sk = ob.modifiers.new("haut", "SKIN"); sk.use_smooth_shade = True
for i, n in enumerate(namen): me.skin_vertices[0].data[i].radius = (R[n], R[n])
me.skin_vertices[0].data[0].use_root = True
ob.modifiers.new("glatt", "SUBSURF").levels = 2; ob.modifiers["glatt"].render_levels = 3
bpy.context.view_layer.objects.active = ob; ob.select_set(True); bpy.ops.object.skin_armature_create(modifier="haut")
arm = [o for o in sc.objects if o.type == "ARMATURE"]; print("Skelett:", arm[0].name if arm else "-", len(arm[0].data.bones) if arm else 0, "Knochen")
m = bpy.data.materials.new("haut"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (0.18, 0.22, 0.42, 1); b.inputs["Roughness"].default_value = 0.45
b.inputs["Coat Weight"].default_value = 0.3; ob.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=30); bo = bpy.context.object; mb = bpy.data.materials.new("boden"); mb.use_nodes = True; nb = mb.node_tree.nodes["Principled BSDF"]
nb.inputs["Base Color"].default_value = (0.08, 0.07, 0.09, 1); nb.inputs["Roughness"].default_value = 0.6; bo.data.materials.append(mb)
w = bpy.data.worlds.new("welt"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.02, 0.025, 0.06, 1); w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1
s = bpy.data.lights.new("mond", "SUN"); s.energy = 2.5; s.color = (1.0, 0.55, 0.45); so = bpy.data.objects.new("mond", s); so.rotation_euler = (math.radians(55), 0, math.radians(150)); sc.collection.objects.link(so)
a = bpy.data.lights.new("rand", "AREA"); a.energy = 400; a.size = 2; a.color = (0.45, 0.65, 1.0); ao = bpy.data.objects.new("rand", a); ao.location = (-2.5, 2.5, 2.6); sc.collection.objects.link(ao)
ao.rotation_euler = (Vector((0, 0, 1.3)) - ao.location).to_track_quat("-Z", "Y").to_euler()
c = bpy.data.cameras.new("kam"); c.lens = 50; co = bpy.data.objects.new("kam", c); co.location = (1.6, -4.2, 1.45); sc.collection.objects.link(co); sc.camera = co
co.rotation_euler = (Vector((0, 0, 1.1)) - co.location).to_track_quat("-Z", "Y").to_euler()
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1920, 1080, 100
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 48; sc.cycles.use_denoising = True
import os; sc.render.filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_cycles.png")
t0 = time.time(); bpy.ops.render.render(write_still=True); print("Cycles 1080p:", round(time.time() - t0, 1), "s pro Bild,", sc.cycles.samples, "Samples")
