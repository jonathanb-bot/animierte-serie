# Rahmenprüfung ohne Rendern (Baugeschichten): setzt für jede Prüfzeit Kamera und Figuren wie beim Rendern
# und meldet, was im fertigen Bild schief wäre:
#   - KOPF RAND   : Kopf einer sichtbaren Figur nur teilweise im Bild (abgeschnitten)
#   - SEITE       : Figur links/rechts/oben angeschnitten (unten angeschnitten ist bei Nahaufnahmen erlaubt)
#   - KLEIN       : Kopf kleiner als 2,5 % der Bildhöhe (Figur kaum lesbar)
#   - MENGE RAND  : Kopf einer Figur aus der Menge klebt am unteren/seitlichen Bildrand (halbe Köpfe)
#   - REQUISIT    : wichtiges Requisit (Wal, Pokal, Torte, Zeitung …) nur teilweise im Bild (nur Hinweis)
# Aufruf:  python rahmen_pruefen.py [-- film_museum t1 t2 …]   (bpy-Modul)  oder  Blender -b -P rahmen_pruefen.py -- …
# Ohne Zeiten: jede volle Sekunde (wie der Prüfbogen) plus Anfang und Ende jeder Einstellung.
import sys, os, importlib, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
modul = args[0] if args and not args[0].replace(".", "").isdigit() else "film_museum"
zeiten = [float(a) for a in args if a.replace(".", "").isdigit()]
FM = importlib.import_module(modul)
FG = FM.FG


def proj_box(sc, cam, objs):
    xs, ys, zs = [], [], []
    for o in objs:
        mw = o.matrix_world
        for c in o.bound_box:
            p = world_to_camera_view(sc, cam, mw @ Vector(c))
            xs.append(p.x)
            ys.append(p.y)
            zs.append(p.z)
    if not xs:
        return None
    if max(zs) <= 0:
        return min(xs), max(xs), min(ys), max(ys), -1.0      # ganz hinter der Kamera
    if min(zs) <= 0:
        # teils hinter der Kamera: nur die Ecken davor auswerten, als angeschnitten markieren
        v = [(x, y) for x, y, z in zip(xs, ys, zs) if z > 0]
        return min(x for x, y in v), max(x for x, y in v), min(y for x, y in v), max(y for x, y in v), 0.0
    return min(xs), max(xs), min(ys), max(ys), min(zs)


def drin(b):
    """Anteil der Box im Bild (0..1) und angeschnittene Seiten (Teile hinter der Kamera zählen als abgeschnitten)."""
    x0, x1, y0, y1, z = b
    if z < 0:
        return 0.0, set()
    if z == 0:
        ix = max(0.0, min(1.0, x1) - max(0.0, x0))
        iy = max(0.0, min(1.0, y1) - max(0.0, y0))
        return (0.5 if ix * iy > 0 else 0.0), {"hinter der Kamera"}
    w, h = max(1e-6, x1 - x0), max(1e-6, y1 - y0)
    ix = max(0.0, min(1.0, x1) - max(0.0, x0))
    iy = max(0.0, min(1.0, y1) - max(0.0, y0))
    seiten = set()
    if x0 < 0 < x1:
        seiten.add("links")
    if x0 < 1 < x1:
        seiten.add("rechts")
    if y0 < 0 < y1:
        seiten.add("unten")
    if y0 < 1 < y1:
        seiten.add("oben")
    return (ix * iy) / (w * h), seiten


def sichtbare(objs):
    return [o for o in objs if o.type == 'MESH' and not o.hide_render]


def pruefe(sc, A, t):
    cam = sc.camera
    probleme = []
    for nm, f in A["fig"].items():
        if not getattr(f, "_soll", False):
            continue
        kopf = sichtbare([f.kopf_f])
        koerper = sichtbare(f.alle)
        bk = proj_box(sc, cam, kopf) if kopf else None
        bf = proj_box(sc, cam, koerper) if koerper else None
        if bf is None:
            continue
        anteil_f, seiten_f = drin(bf)
        if anteil_f <= 0:
            continue   # ganz außerhalb: unsichtbar, kein Fehler
        if bk:
            anteil_k, seiten_k = drin(bk)
            kh = bk[3] - bk[2]
            if 0 < anteil_k < 0.98:
                probleme.append("KOPF RAND %s (%s, %.0f %% sichtbar)" % (nm, "/".join(sorted(seiten_k)), 100 * anteil_k))
            elif anteil_k == 0 and anteil_f > 0:
                probleme.append("KOPF RAND %s (Kopf außerhalb, Körper im Bild)" % nm)
            elif kh < 0.025:
                probleme.append("KLEIN %s (Kopf %.1f %% der Bildhöhe)" % (nm, 100 * kh))
        s = seiten_f - {"unten"}
        if s and anteil_f < 0.98:
            probleme.append("SEITE %s (%s, %.0f %% sichtbar)" % (nm, "/".join(sorted(s)), 100 * anteil_f))
    # Menge: Kopfmitte etwa 2,2 K über dem Fuß, Radius 0,5 K
    for e in A["menge"]:
        if e.hide_render:
            continue
        s = e.scale[2]
        kopf = e.matrix_world.translation + Vector((0, 0, 2.2 * s))
        p = world_to_camera_view(sc, cam, kopf)
        pr = world_to_camera_view(sc, cam, kopf + Vector((0, 0, 0.5 * s)))
        r = abs(pr.y - p.y)
        if p.z <= 0:
            continue
        if -r < p.x < 1 + r and -r < p.y < 1 + r:
            ganz = (r <= p.x <= 1 - r) and (r <= p.y <= 1 - r)
            if not ganz:
                probleme.append("MENGE RAND %s (x %.2f, y %.2f)" % (e.name, p.x, p.y))
    for k in ("wal", "pokal", "torte", "zeitung"):
        ob = A.get(k)
        if ob is None:
            continue
        g = getattr(ob, "g", ob)
        objs = sichtbare([g] + list(g.children_recursive))
        if not objs:
            continue
        b = proj_box(sc, cam, objs)
        a, seiten = drin(b)
        if 0 < a < 0.9:
            probleme.append("REQUISIT %s (%s, %.0f %% im Bild)" % (k, "/".join(sorted(seiten)), 100 * a))
    return probleme


def main():
    sc, A = FM.bauen()
    if zeiten:
        ts = zeiten
    else:
        ts = sorted(set([float(s) for s in range(int(FM.DAUER))] +
                        [round(a + 0.05, 2) for a, b, _ in FM.EINST] + [round(b - 0.07, 2) for a, b, _ in FM.EINST]))
    gesamt = 0
    for t in ts:
        FM.zustand(A, t)
        FM.SOLL.clear()
        FM.zustand(A, t)
        FM.anwenden(A)
        bpy.context.view_layer.update()
        pr = pruefe(sc, A, t)
        i = FM.einst_index(t)
        if pr:
            gesamt += len(pr)
            print("t=%5.2f  E%02d  " % (t, i + 1) + " | ".join(pr), flush=True)
    print("RAHMEN FERTIG: %d Hinweise in %d Prüfzeiten" % (gesamt, len(ts)))


if __name__ == "__main__":
    main()
