"""Test-Bewegung im Mixamo-Format erzeugen (Skelett „mixamorig:…“, T-Pose, 30 fps): ein Schwerthieb mit dem rechten Arm.
Prüft, ob ladeMixamo() in block/vrm.js Bewegungen richtig auf VRM-Figuren überträgt, solange noch keine echten Mixamo-Dateien da sind.
Ergebnis: block/bewegungen/test_hieb.fbx   ·   Aufruf: python3 block/blender/mixamo_testbewegung.py"""
import bpy, os, math
from mathutils import Vector, Quaternion

ZIEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bewegungen", "test_hieb.fbx")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = 30; sc.frame_start, sc.frame_end = 1, 46

# Skelett wie bei Mixamo (Y vorne = −y in Blender, Figur schaut nach −y), T-Pose, Maße wie die Testfigur
K = {"Hips": ((0, 0, 0.95), (0, 0, 1.08), None), "Spine": ((0, 0, 1.08), (0, 0, 1.18), "Hips"), "Spine1": ((0, 0, 1.18), (0, 0, 1.3), "Spine"),
     "Spine2": ((0, 0, 1.3), (0, 0, 1.45), "Spine1"), "Neck": ((0, 0, 1.45), (0, 0, 1.55), "Spine2"), "Head": ((0, 0, 1.55), (0, 0, 1.8), "Neck"),
     "LeftShoulder": ((0.04, 0, 1.42), (0.17, 0, 1.42), "Spine2"), "LeftArm": ((0.17, 0, 1.42), (0.44, 0, 1.42), "LeftShoulder"),
     "LeftForeArm": ((0.44, 0, 1.42), (0.69, 0, 1.42), "LeftArm"), "LeftHand": ((0.69, 0, 1.42), (0.79, 0, 1.42), "LeftForeArm"),
     "LeftUpLeg": ((0.1, 0, 0.93), (0.1, 0, 0.5), "Hips"), "LeftLeg": ((0.1, 0, 0.5), (0.1, 0, 0.08), "LeftUpLeg"),
     "LeftFoot": ((0.1, 0, 0.08), (0.1, -0.12, 0.03), "LeftLeg"), "LeftToeBase": ((0.1, -0.12, 0.03), (0.1, -0.2, 0.03), "LeftFoot")}
for n, (a, b, e) in list(K.items()):
    if n.startswith("Left"):
        K["Right" + n[4:]] = ((-a[0], a[1], a[2]), (-b[0], b[1], b[2]), ("Right" + e[4:]) if e.startswith("Left") else e)
ad = bpy.data.armatures.new("Armature"); arm = bpy.data.objects.new("Armature", ad); sc.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode="EDIT")
for n, (a, b, e) in K.items():
    eb = ad.edit_bones.new("mixamorig:" + n); eb.head, eb.tail = Vector(a), Vector(b)
for n, (a, b, e) in K.items():
    if e: ad.edit_bones["mixamorig:" + n].parent = ad.edit_bones["mixamorig:" + e]
bpy.ops.object.mode_set(mode="POSE")

# Schlüsselbilder als Zielrichtungen im Weltraum (Blender-Achsen: x = links der Figur, −y = vorne, z = oben)
REST = {n: (Vector(b) - Vector(a)).normalized() for n, (a, b, e) in K.items()}
def richt(*v): return Vector(v).normalized()
WACHE = {"LeftArm": richt(0.35, -0.25, -0.9), "LeftForeArm": richt(0.1, -0.7, -0.7), "RightArm": richt(-0.35, -0.3, -0.9), "RightForeArm": richt(-0.05, -0.75, -0.65),
         "LeftUpLeg": richt(0.12, -0.25, -0.96), "LeftLeg": richt(0.05, 0.25, -0.97), "RightUpLeg": richt(-0.12, 0.15, -0.98), "RightLeg": richt(-0.05, 0.3, -0.95)}
AUSHOLEN = dict(WACHE, RightArm=richt(-0.25, 0.25, 0.93), RightForeArm=richt(-0.1, 0.55, 0.83), Spine1=richt(0, 0.12, 0.99))
HIEB = dict(WACHE, RightArm=richt(-0.15, -0.85, -0.5), RightForeArm=richt(-0.05, -0.8, -0.6), Spine1=richt(0, -0.35, 0.94), Spine2=richt(0, -0.2, 0.98),
            LeftUpLeg=richt(0.12, -0.45, -0.89), LeftLeg=richt(0.05, 0.3, -0.95))
SCHLUESSEL = [(1, WACHE, 0.0, 0.0), (14, AUSHOLEN, 0.35, 0.0), (22, HIEB, -0.25, -0.09), (30, HIEB, -0.2, -0.09), (46, WACHE, 0.0, 0.0)]

def welt_dreh(pose, n):
    return REST[n].rotation_difference(pose[n]) if n in pose else Quaternion()
def pose_bei(f):
    """Haltung für ein einzelnes Bild: Weltdrehungen zwischen den Schlüsselbildern weich überblenden (slerp)."""
    for (f0, p0, d0, t0), (f1, p1, d1, t1) in zip(SCHLUESSEL, SCHLUESSEL[1:]):
        if f0 <= f <= f1: break
    u = (f - f0) / (f1 - f0); u = u * u * (3 - 2 * u); welt = {}
    for n in K:
        q = welt_dreh(p0, n).slerp(welt_dreh(p1, n), u)
        if n == "Spine2": q = Quaternion((0, 0, 1), d0 + (d1 - d0) * u) @ q   # Oberkörper verdrehen (um die Hochachse)
        welt[n] = q
    return welt, t0 + (t1 - t0) * u
# Jedes Bild einzeln setzen: so stimmt die Ausgleichsdrehung der Kinder in jedem Bild (Blender würde sonst zwischen Schlüsseln falsch mischen)
LETZT = {}
for bild in range(SCHLUESSEL[0][0], SCHLUESSEL[-1][0] + 1):
    sc.frame_set(bild); welt, tief = pose_bei(bild)
    for n, (a, b, e) in K.items():
        pb = arm.pose.bones["mixamorig:" + n]; m = pb.bone.matrix_local.to_quaternion(); el = welt[e] if e else Quaternion()
        q = m.inverted() @ el.inverted() @ welt[n] @ m
        if n in LETZT and LETZT[n].dot(q) < 0: q.negate()
        LETZT[n] = q.copy(); pb.rotation_mode = "QUATERNION"; pb.rotation_quaternion = q; pb.keyframe_insert("rotation_quaternion", frame=bild)
    hb = arm.pose.bones["mixamorig:Hips"]; hb.location = (0, tief, 0); hb.keyframe_insert("location", frame=bild)

# Bild 0 = Ruhehaltung (T-Pose). Beim Export steht die Szene auf Bild 0: so landet wie bei Mixamo die T-Pose als Grundstellung in der Datei,
# die Bewegung selbst wird von Bild 1 bis 46 gebacken.
sc.frame_set(0)
for pb in arm.pose.bones:
    pb.rotation_quaternion = Quaternion(); pb.location = (0, 0, 0); pb.keyframe_insert("rotation_quaternion", frame=0); pb.keyframe_insert("location", frame=0)
sc.frame_set(0)
bpy.ops.object.mode_set(mode="OBJECT"); arm.select_set(True)
# bake_space_transform: Achsen (y oben) direkt in die Knochen rechnen statt eine gedrehte Wurzel zu schreiben – wie in Mixamo-Dateien
bpy.ops.export_scene.fbx(filepath=ZIEL, use_selection=True, object_types={"ARMATURE"}, add_leaf_bones=False, bake_anim=True, bake_anim_use_all_actions=False,
                         bake_anim_use_nla_strips=False, bake_anim_force_startend_keying=True, axis_forward="-Z", axis_up="Y", apply_unit_scale=True,
                         bake_space_transform=True, bake_anim_simplify_factor=0.0, bake_anim_step=1.0, armature_nodetype="NULL")   # nicht vereinfachen: sonst falsche Zwischenbilder
print("FBX geschrieben:", os.path.normpath(ZIEL), round(os.path.getsize(ZIEL) / 1024), "KB,", len(K), "Knochen, 46 Bilder")
