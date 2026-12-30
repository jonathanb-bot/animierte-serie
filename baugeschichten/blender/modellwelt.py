# Modellwelt: helle, saubere Architektur-Modelle, in denen ein Bauwerk Schritt für Schritt entsteht.
# Vorbilder (Links von Jonathan 30.12.): „How the Tencent Helix was designed“ (ein Modell, ruhige Kamera, 1–2 Wörter in der Mitte)
# und @stherline350 (deutsche Erzählung, Vergleichs-Objekte, große gelbe Zahlen). Eigene Bauwerke, eigene Bilder (#42).
#
# Bausteine: Materialien mit Luftperspektive und kantengeglätteten Rastern (kein Flimmern, #48), Netz (viele Körper in einem Mesh),
# viele() (Kopien eines Mesh), Bäume, Leute, Autos, Stadt, Himmel, Kamerafahrt, Hauptprogramm ModellFilm.
# Schrift (Untertitel, Zahlen) kommt nicht hier hinein, sondern über baugeschichten/schrift.py ins fertige Video.
import sys, os, math, time, json, random
HIER = os.path.dirname(os.path.abspath(__file__))
if HIER not in sys.path:
    sys.path.insert(0, HIER)
_wz = os.path.join(HIER, "..", "..", "block", "blender", "schiene")
if os.path.isdir(_wz) and _wz not in sys.path:
    sys.path.insert(1, _wz)
import bpy, bmesh
import numpy as np
from mathutils import Vector, Matrix, noise
import werkzeug as WZ
from werkzeug import (F, N, L, AKTIV, sammlung, neues_mat, obj_aus_bm, leer, bm_kugel, bm_ico, bm_zyl, bm_box, bm_torus, bm_rohr, bm_lathe, bevel,
                      blick_rot, mischen, vmisch, glatt, ein, klemme, anteil)

FPS = 30
SKALA = float(os.environ.get("SKALA", "1.0"))
SAMPLES = int(os.environ.get("SAMPLES", "16"))
PIX = 24.0 / 30.0 / 1920.0        # Meter je Bildpunkt und Meter Abstand (Brennweite 30, Hochformat) für die Kantenglättung der Raster


# ======================= Materialien =======================
NEBEL = {"farbe": "#d9e8f5", "start": 500.0, "ende": 3600.0, "staerke": 0.92}
_nebel = []


def _fertig(nt, out, shader, nebel=True):
    """Luftperspektive: Mit der Entfernung geht jede Fläche in die Himmelsfarbe über (auch ihre Schatten)."""
    if not nebel:
        L(nt, shader, out.inputs[0])
        return
    cam = N(nt, 'ShaderNodeCameraData')
    mr = N(nt, 'ShaderNodeMapRange')
    mr.interpolation_type = 'SMOOTHSTEP'
    mr.inputs['From Min'].default_value = NEBEL["start"]
    mr.inputs['From Max'].default_value = NEBEL["ende"]
    mr.inputs['To Max'].default_value = NEBEL["staerke"]
    L(nt, cam.outputs['View Distance'], mr.inputs['Value'])
    em = N(nt, 'ShaderNodeEmission', Color=F(NEBEL["farbe"]), Strength=1.0)
    mx = N(nt, 'ShaderNodeMixShader')
    L(nt, mr.outputs['Result'], mx.inputs['Fac'])
    L(nt, shader, mx.inputs[1])
    L(nt, em.outputs[0], mx.inputs[2])
    L(nt, mx.outputs[0], out.inputs[0])
    _nebel.append((mr, em))


def nebelfarbe(farbe, start=None, ende=None):
    for mr, em in _nebel:
        em.inputs['Color'].default_value = F(farbe) if isinstance(farbe, str) else farbe
        if start is not None:
            mr.inputs['From Min'].default_value = start
        if ende is not None:
            mr.inputs['From Max'].default_value = ende


def _bsdf(nt, rau=0.85, glanz=0.2, metall=0.0):
    p = N(nt, 'ShaderNodeBsdfPrincipled')
    p.inputs['Roughness'].default_value = rau
    p.inputs['Metallic'].default_value = metall
    p.inputs['Specular IOR Level'].default_value = glanz
    return p


def matt(name, farbe, rau=0.85, glanz=0.2, metall=0.0, nebel=True, leucht=0.0):
    m, nt, out = neues_mat(name)
    p = _bsdf(nt, rau, glanz, metall)
    f = F(farbe) if isinstance(farbe, str) else farbe
    p.inputs['Base Color'].default_value = f
    if leucht:
        p.inputs['Emission Color'].default_value = f
        p.inputs['Emission Strength'].default_value = leucht
    _fertig(nt, out, p.outputs[0], nebel)
    return m


def eigenfarbe(name, rau=0.6, glanz=0.35, nebel=True):
    """Farbe je Kopie aus dem Farb-Attribut „Farbe“ (viele Autos, Leute, Container in einem Mesh)."""
    m, nt, out = neues_mat(name)
    p = _bsdf(nt, rau, glanz)
    a = N(nt, 'ShaderNodeAttribute', _attribute_name="Farbe")
    L(nt, a.outputs['Color'], p.inputs['Base Color'])
    _fertig(nt, out, p.outputs[0], nebel)
    return m


def _mathe(nt, op, a, b=None, c=None):
    n = N(nt, 'ShaderNodeMath', _operation=op)
    for k, x in enumerate((a, b, c)):
        if x is None:
            continue
        if isinstance(x, (int, float)):
            n.inputs[k].default_value = x
        else:
            L(nt, x, n.inputs[k])
    return n.outputs[0]


def _pix(nt, faktor=0.8):
    """halbe Filterbreite in Metern (ein Bildpunkt in dieser Entfernung)."""
    cam = N(nt, 'ShaderNodeCameraData')
    return _mathe(nt, 'MULTIPLY', cam.outputs['View Distance'], PIX * faktor)


def _linien(nt, koord, abstand, breite, s, versatz=0.0):
    """Streifen der Breite „breite“ bei jedem Vielfachen von „abstand“, exakt über einen Bildpunkt gemittelt (flimmert nie)."""
    x = _mathe(nt, 'ADD', koord, versatz)
    q = _mathe(nt, 'DIVIDE', x, abstand)
    r = _mathe(nt, 'FRACT', q)
    d = _mathe(nt, 'MULTIPLY', _mathe(nt, 'MINIMUM', r, _mathe(nt, 'SUBTRACT', 1.0, r)), abstand)
    s = _mathe(nt, 'MAXIMUM', _mathe(nt, 'MINIMUM', s, abstand / 2), 0.002)
    a = _mathe(nt, 'MINIMUM', _mathe(nt, 'ADD', d, s), breite / 2)
    b = _mathe(nt, 'MAXIMUM', _mathe(nt, 'SUBTRACT', d, s), -breite / 2)
    return _mathe(nt, 'DIVIDE', _mathe(nt, 'MAXIMUM', _mathe(nt, 'SUBTRACT', a, b), 0.0), _mathe(nt, 'MULTIPLY', s, 2.0))


def _uv(nt):
    uv = N(nt, 'ShaderNodeUVMap', _uv_map="Meter")
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, uv.outputs[0], sep.inputs[0])
    return sep.outputs['X'], sep.outputs['Y']


def _zufall(nt, u, v, du, dv, vu=0.0, vv=0.0):
    cu = _mathe(nt, 'FLOOR', _mathe(nt, 'DIVIDE', _mathe(nt, 'ADD', u, vu), du))
    cv = _mathe(nt, 'FLOOR', _mathe(nt, 'DIVIDE', _mathe(nt, 'ADD', v, vv), dv))
    k = N(nt, 'ShaderNodeCombineXYZ')
    L(nt, cu, k.inputs[0])
    L(nt, cv, k.inputs[1])
    w = N(nt, 'ShaderNodeTexWhiteNoise', _noise_dimensions='2D')
    L(nt, k.outputs[0], w.inputs['Vector'])
    return w.outputs['Value'], cu, cv


def _farbmisch(nt, fak, a, b):
    m = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    if isinstance(fak, (int, float)):
        m.inputs['Factor'].default_value = fak
    else:
        L(nt, fak, m.inputs['Factor'])
    for k, x in ((6, a), (7, b)):
        if isinstance(x, str):
            m.inputs[k].default_value = F(x)
        elif isinstance(x, tuple):
            m.inputs[k].default_value = x
        else:
            L(nt, x, m.inputs[k])
    return m.outputs[2]


def _rampe(nt, wert, stopps):
    r = N(nt, 'ShaderNodeValToRGB')
    el = r.color_ramp.elements
    el[0].position, el[0].color = stopps[0][0], F(stopps[0][1])
    el[1].position, el[1].color = stopps[-1][0], F(stopps[-1][1])
    for p, c in stopps[1:-1]:
        e = el.new(p)
        e.color = F(c)
    L(nt, wert, r.inputs[0])
    return r.outputs[0]


def glasfassade(name, du=3.0, dv=3.6, bu=0.22, bv=0.3, farben=("#5f7fa6", "#86a8ca", "#b5d2e8"), linie="#eef4f8", rau=0.22, glanz=0.6, streifen=0.35, nebel=True,
                aufbau=False):
    """Glasfeld-Raster in Metern (UV „Meter“): jedes Feld etwas anders getönt, helle Fugen. aufbau=True: Felder erscheinen einzeln
    (Eigenschaft „bau“ am Objekt, 0 = nichts, 1 = alles; von unten nach oben mit Zufall)."""
    m, nt, out = neues_mat(name)
    u, v = _uv(nt)
    s = _pix(nt)
    z, cu, cv = _zufall(nt, u, v, du, dv)
    # breite, weiche Bahnen (Spiegelung) zusätzlich zum Zufall je Feld
    ns = N(nt, 'ShaderNodeTexNoise', Scale=0.035, Detail=1.0)
    uvk = N(nt, 'ShaderNodeCombineXYZ')
    L(nt, u, uvk.inputs[0])
    L(nt, _mathe(nt, 'MULTIPLY', v, 0.35), uvk.inputs[1])
    L(nt, uvk.outputs[0], ns.inputs['Vector'])
    w = _mathe(nt, 'ADD', _mathe(nt, 'MULTIPLY', z, 1 - streifen), _mathe(nt, 'MULTIPLY', ns.outputs[0], streifen * 1.3))
    f = _rampe(nt, w, [(0.12, farben[0]), (0.5, farben[1]), (0.92, farben[2])])
    li = _mathe(nt, 'MAXIMUM', _linien(nt, u, du, bu, s), _linien(nt, v, dv, bv, s))
    f = _farbmisch(nt, li, f, linie)
    p = _bsdf(nt, rau, glanz)
    L(nt, f, p.inputs['Base Color'])
    sh = p.outputs[0]
    if aufbau:
        at = N(nt, 'ShaderNodeAttribute', _attribute_name="bau", _attribute_type='OBJECT')
        ob = N(nt, 'ShaderNodeAttribute', _attribute_name="bauhoehe", _attribute_type='OBJECT')
        # Feld erscheint bei  bau > 0,8 * (Höhe/bauhoehe) + 0,2 * Zufall
        h = _mathe(nt, 'DIVIDE', _mathe(nt, 'MULTIPLY', cv, dv), _mathe(nt, 'MAXIMUM', ob.outputs['Fac'], 1.0))
        sw = _mathe(nt, 'ADD', _mathe(nt, 'MULTIPLY', h, 0.8), _mathe(nt, 'MULTIPLY', z, 0.2))
        da = _mathe(nt, 'LESS_THAN', sw, at.outputs['Fac'])
        tr = N(nt, 'ShaderNodeBsdfTransparent')
        mx = N(nt, 'ShaderNodeMixShader')
        L(nt, da, mx.inputs['Fac'])
        L(nt, tr.outputs[0], mx.inputs[1])
        L(nt, sh, mx.inputs[2])
        sh = mx.outputs[0]
        try:
            m.use_transparent_shadow = True
        except Exception:
            pass
    _fertig(nt, out, sh, nebel)
    return m


def fenster(name, wand, glas=("#5d7690", "#7f9ab4"), du=3.4, dv=3.4, breite=1.5, hoehe=1.7, rahmen=None, vu=0.0, vv=0.0, rau=0.7, streu=0.05, nebel=True, licht=0.0):
    """Wand mit Fenstern als Raster (Meter), kantengeglättet; licht = Anteil warm leuchtender Fenster."""
    m, nt, out = neues_mat(name)
    u, v = _uv(nt)
    s = _pix(nt)
    z, cu, cv = _zufall(nt, u, v, du, dv, vu, vv)
    fe = _mathe(nt, 'MULTIPLY', _linien(nt, u, du, breite, s, vu + du / 2), _linien(nt, v, dv, hoehe, s, vv + dv / 2))
    g = _farbmisch(nt, z, glas[0], glas[1])
    w = wand
    if streu:
        ns = N(nt, 'ShaderNodeTexNoise', Scale=0.09, Detail=2.0)
        w = _farbmisch(nt, _mathe(nt, 'MULTIPLY', ns.outputs[0], streu * 4), wand, "#ffffff")
    if rahmen:
        ra = _mathe(nt, 'MULTIPLY', _linien(nt, u, du, breite + 0.36, s, vu + du / 2), _linien(nt, v, dv, hoehe + 0.36, s, vv + dv / 2))
        w = _farbmisch(nt, ra, w, rahmen)
    f = _farbmisch(nt, fe, w, g)
    p = _bsdf(nt, rau, 0.3)
    L(nt, f, p.inputs['Base Color'])
    if licht:
        an = _mathe(nt, 'MULTIPLY', _mathe(nt, 'GREATER_THAN', z, 1 - licht), fe)
        p.inputs['Emission Color'].default_value = F("#ffd98a")
        L(nt, an, p.inputs['Emission Strength'])
    _fertig(nt, out, p.outputs[0], nebel)
    return m


def fleckig(name, a, b, groesse=0.02, rau=0.95, detail=2.0, nebel=True, objekt=False):
    """Rasen, Wege, Putz: zwei Töne in großen weichen Flecken (Weltkoordinaten)."""
    m, nt, out = neues_mat(name)
    ns = N(nt, 'ShaderNodeTexNoise', Scale=groesse, Detail=detail)
    if objekt:
        tc = N(nt, 'ShaderNodeTexCoord')
        L(nt, tc.outputs['Object'], ns.inputs['Vector'])
    else:
        geo = N(nt, 'ShaderNodeNewGeometry')
        L(nt, geo.outputs['Position'], ns.inputs['Vector'])
    f = _rampe(nt, ns.outputs[0], [(0.35, a), (0.65, b)])
    p = _bsdf(nt, rau, 0.1)
    L(nt, f, p.inputs['Base Color'])
    _fertig(nt, out, p.outputs[0], nebel)
    return m


def wasser(name="Wasser", tief="#5b9dbb", hell="#8fc3d6", groesse=0.03, rau=0.18, wellen=0.12):
    """Ruhiges, helles Wasser: weiche Farbflecken, dazu Kräusel, die in der Ferne verschwinden (kein Flimmern)."""
    m, nt, out = neues_mat(name)
    geo = N(nt, 'ShaderNodeNewGeometry')
    mp = N(nt, 'ShaderNodeMapping')
    L(nt, geo.outputs['Position'], mp.inputs['Vector'])
    mp.inputs['Scale'].default_value = (1.0, 2.2, 1.0)
    ns = N(nt, 'ShaderNodeTexNoise', Scale=groesse, Detail=3.0)
    L(nt, mp.outputs[0], ns.inputs['Vector'])
    f = _rampe(nt, ns.outputs[0], [(0.36, tief), (0.62, hell)])
    p = _bsdf(nt, rau, 0.5)
    L(nt, f, p.inputs['Base Color'])
    w2 = N(nt, 'ShaderNodeTexNoise', Scale=0.16, Detail=1.0)
    L(nt, mp.outputs[0], w2.inputs['Vector'])
    cam = N(nt, 'ShaderNodeCameraData')
    fern = N(nt, 'ShaderNodeMapRange')
    fern.inputs['From Min'].default_value, fern.inputs['From Max'].default_value = 60, 420
    fern.inputs['To Min'].default_value, fern.inputs['To Max'].default_value = wellen, 0.0
    L(nt, cam.outputs['View Distance'], fern.inputs['Value'])
    bu = N(nt, 'ShaderNodeBump', Distance=1.0)
    L(nt, fern.outputs['Result'], bu.inputs['Strength'])
    L(nt, w2.outputs[0], bu.inputs['Height'])
    L(nt, bu.outputs[0], p.inputs['Normal'])
    _fertig(nt, out, p.outputs[0])
    m["bewegt"] = 1
    WASSER.append((mp, w2))
    return m


WASSER = []


def wasser_zeit(t):
    for mp, _ in WASSER:
        mp.inputs['Location'].default_value = (0.9 * t, 0.35 * t, 0.12 * t)


def laub(name="Laub", unten="#4f9a50", oben="#9dd06a", mitte="#74b85a"):
    """Blätterdach: oben hell, unten dunkler, dazu leichte Flecken."""
    m, nt, out = neues_mat(name)
    geo = N(nt, 'ShaderNodeNewGeometry')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, geo.outputs['Normal'], sep.inputs[0])
    ns = N(nt, 'ShaderNodeTexNoise', Scale=0.35, Detail=1.0)
    L(nt, geo.outputs['Position'], ns.inputs['Vector'])
    w = _mathe(nt, 'ADD', _mathe(nt, 'MULTIPLY_ADD', sep.outputs['Z'], 0.34, 0.42), _mathe(nt, 'MULTIPLY_ADD', ns.outputs[0], 0.5, -0.25))
    f = _rampe(nt, w, [(0.12, unten), (0.45, mitte), (0.8, oben)])
    p = _bsdf(nt, 0.9, 0.1)
    L(nt, f, p.inputs['Base Color'])
    _fertig(nt, out, p.outputs[0])
    return m


def bildmat(name, bild, rau=0.8, glanz=0.1, alpha=False, nebel=False, leucht=0.0):
    """Bilddatei (z. B. mit Pillow gemalte Schilder, Rechnung, Logo) auf die UV „Meter“ (0…1)."""
    m, nt, out = neues_mat(name)
    im = bpy.data.images.load(bild) if isinstance(bild, str) else bild
    tx = N(nt, 'ShaderNodeTexImage', _image=im, _extension='EXTEND', _interpolation='Cubic')
    uv = N(nt, 'ShaderNodeUVMap', _uv_map="Meter")
    L(nt, uv.outputs[0], tx.inputs['Vector'])
    p = _bsdf(nt, rau, glanz)
    L(nt, tx.outputs['Color'], p.inputs['Base Color'])
    if leucht:
        L(nt, tx.outputs['Color'], p.inputs['Emission Color'])
        p.inputs['Emission Strength'].default_value = leucht
    if alpha:
        L(nt, tx.outputs['Alpha'], p.inputs['Alpha'])
    _fertig(nt, out, p.outputs[0], nebel)
    return m


# ======================= Netz: viele Körper in einem Mesh =======================
class Netz:
    """Sammelt Körper in einem Mesh; jede Fläche mit Materialnummer und UV in Metern."""

    def __init__(self):
        self.v, self.f, self.m, self.uv, self.gl = [], [], [], [], []

    def flaeche(self, punkte, m=0, uv=None, glatt=False):
        n = len(self.v)
        self.v += [tuple(p) for p in punkte]
        self.f.append(tuple(range(n, n + len(punkte))))
        self.m.append(m)
        self.uv += uv if uv else [(0.0, 0.0)] * len(punkte)
        self.gl.append(glatt)

    def prisma(self, gr, z0, z1, m=0, oben=None, unten=None, u0=0.0, oben_gr=None, zu=True, glatt=False, v0=0.0):
        """Wände über dem Grundriss gr (Liste (x, y), gegen den Uhrzeiger), oben_gr = anderer Umriss oben (gleiche Punktzahl)."""
        og = oben_gr or gr
        n = len(gr)
        u = u0
        for i in range(n if zu else n - 1):
            j = (i + 1) % n
            a, b, c, d = gr[i], gr[j], og[j], og[i]
            l = math.hypot(b[0] - a[0], b[1] - a[1])
            self.flaeche([(a[0], a[1], z0), (b[0], b[1], z0), (c[0], c[1], z1), (d[0], d[1], z1)], m,
                         [(u, v0), (u + l, v0), (u + l, v0 + z1 - z0), (u, v0 + z1 - z0)], glatt)
            u += l
        if oben is not None:
            self.flaeche([(p[0], p[1], z1) for p in og], oben, [(p[0], p[1]) for p in og])
        if unten is not None:
            self.flaeche([(p[0], p[1], z0) for p in reversed(gr)], unten, [(p[0], p[1]) for p in reversed(gr)])
        return u

    def quader(self, x0, x1, y0, y1, z0, z1, m=0, oben=None, unten=None, dreh=0.0, um=None):
        gr = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        if dreh:
            cx, cy = um or ((x0 + x1) / 2, (y0 + y1) / 2)
            c, s = math.cos(dreh), math.sin(dreh)
            gr = [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in gr]
        self.prisma(gr, z0, z1, m, m if oben is None else oben, unten)

    def zylinder(self, x, y, r, z0, z1, seg=16, m=0, oben=None, unten=None, r1=None):
        gr = [(x + r * math.cos(2 * math.pi * k / seg), y + r * math.sin(2 * math.pi * k / seg)) for k in range(seg)]
        og = None if r1 is None else [(x + r1 * math.cos(2 * math.pi * k / seg), y + r1 * math.sin(2 * math.pi * k / seg)) for k in range(seg)]
        self.prisma(gr, z0, z1, m, m if oben is None else oben, unten, oben_gr=og, glatt=True)

    def stange(self, a, b, r, seg=6, m=0):
        """Stab von a nach b (Zylinder)."""
        a, b = Vector(a), Vector(b)
        d = (b - a).normalized()
        h = Vector((0, 0, 1)) if abs(d.z) < 0.95 else Vector((1, 0, 0))
        p, q = d.cross(h).normalized(), None
        q = d.cross(p).normalized()
        ra = [a + (p * math.cos(2 * math.pi * k / seg) + q * math.sin(2 * math.pi * k / seg)) * r for k in range(seg)]
        rb = [x + (b - a) for x in ra]
        for k in range(seg):
            j = (k + 1) % seg
            self.flaeche([ra[k], rb[k], rb[j], ra[j]], m, glatt=True)
        self.flaeche(ra, m)
        self.flaeche(list(reversed(rb)), m)

    def balken(self, a, b, breite, hoehe, m=0):
        """Rechteckiger Balken von a nach b (Mitte der Achse), hoehe in z-Richtung."""
        a, b = Vector(a), Vector(b)
        d = (b - a).normalized()
        q = Vector((-d.y, d.x, 0))
        q = q.normalized() if q.length > 1e-6 else Vector((1, 0, 0))
        h = q.cross(d).normalized() * -1 if abs(d.z) < 0.99 else Vector((0, 1, 0))
        h = d.cross(q).normalized()
        e = [q * breite / 2 * s + h * hoehe / 2 * w for s, w in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        A, B = [a + x for x in e], [b + x for x in e]
        for k in range(4):
            j = (k + 1) % 4
            self.flaeche([A[k], B[k], B[j], A[j]], m)
        self.flaeche(A, m)
        self.flaeche(list(reversed(B)), m)

    def gitter(self, fn, nu, nv, m=0, uvskala=(1.0, 1.0), glatt=True, zu_u=False):
        """Fläche aus fn(i/nu, j/nv) → (x, y, z), geteilte Punkte (für glatte Flächen)."""
        n = len(self.v)
        for j in range(nv + 1):
            for i in range(nu + 1):
                self.v.append(tuple(fn(i / nu, j / nv)))
        w = nu + 1
        for j in range(nv):
            for i in range(nu):
                self.f.append((n + j * w + i, n + j * w + i + 1, n + (j + 1) * w + i + 1, n + (j + 1) * w + i))
                self.m.append(m)
                self.gl.append(glatt)
                self.uv += [(i / nu * uvskala[0], j / nv * uvskala[1]), ((i + 1) / nu * uvskala[0], j / nv * uvskala[1]),
                            ((i + 1) / nu * uvskala[0], (j + 1) / nv * uvskala[1]), (i / nu * uvskala[0], (j + 1) / nv * uvskala[1])]

    def mesh(self, name, mats, verbinden=False):
        me = bpy.data.meshes.new(name)
        me.from_pydata(self.v, [], self.f)
        me.polygons.foreach_set('material_index', self.m)
        me.polygons.foreach_set('use_smooth', self.gl)
        uv = me.uv_layers.new(name="Meter")
        uv.data.foreach_set('uv', np.array(self.uv, np.float32).ravel())
        for mt in (mats if isinstance(mats, (list, tuple)) else [mats]):
            me.materials.append(mt)
        if verbinden:
            bm = bmesh.new()
            bm.from_mesh(me)
            bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005)
            bm.to_mesh(me)
            bm.free()
        me.update()
        return me

    def ob(self, name, mats, parent=None, loc=(0, 0, 0), verbinden=False, c=None):
        return objekt(name, self.mesh(name, mats, verbinden), parent, loc, c=c)


def objekt(name, me, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), skala=None, c=None):
    ob = bpy.data.objects.new(name, me)
    (c or WZ.coll()).objects.link(ob)
    ob.location, ob.rotation_euler = loc, rot
    if skala is not None:
        ob.scale = skala if isinstance(skala, (tuple, list, Vector)) else (skala,) * 3
    if parent is not None:
        ob.parent = parent
    return ob


def viele(name, basis, orte, mats=None, farben=None, parent=None, c=None):
    """Kopien eines Mesh in einem einzigen Mesh. orte: Liste (x, y, z, drehung um z, größe[, (sx, sy, sz)]);
    farben: je Kopie eine Farbe → Attribut „Farbe“ (Material eigenfarbe)."""
    nv, npoly, nl = len(basis.vertices), len(basis.polygons), len(basis.loops)
    co = np.empty(nv * 3, np.float32)
    basis.vertices.foreach_get('co', co)
    co = co.reshape(-1, 3)
    lv = np.empty(nl, np.int32)
    basis.loops.foreach_get('vertex_index', lv)
    ls = np.empty(npoly, np.int32)
    basis.polygons.foreach_get('loop_start', ls)
    mi = np.empty(npoly, np.int32)
    basis.polygons.foreach_get('material_index', mi)
    sm = np.empty(npoly, bool)
    basis.polygons.foreach_get('use_smooth', sm)
    uvs = None
    if basis.uv_layers:
        uvs = np.empty(nl * 2, np.float32)
        basis.uv_layers[0].data.foreach_get('uv', uvs)
    k = len(orte)
    alle = np.empty((k, nv, 3), np.float32)
    for i, o in enumerate(orte):
        s = np.array(o[5] if len(o) > 5 else (1, 1, 1), np.float32) * o[4]
        p = co * s
        cs, sn = math.cos(o[3]), math.sin(o[3])
        alle[i, :, 0] = p[:, 0] * cs - p[:, 1] * sn + o[0]
        alle[i, :, 1] = p[:, 0] * sn + p[:, 1] * cs + o[1]
        alle[i, :, 2] = p[:, 2] + o[2]
    me = bpy.data.meshes.new(name)
    me.vertices.add(k * nv)
    me.vertices.foreach_set('co', alle.ravel())
    me.loops.add(k * nl)
    me.loops.foreach_set('vertex_index', (lv[None, :] + np.arange(k, dtype=np.int32)[:, None] * nv).ravel())
    me.polygons.add(k * npoly)
    me.polygons.foreach_set('loop_start', (ls[None, :] + np.arange(k, dtype=np.int32)[:, None] * nl).ravel())
    me.polygons.foreach_set('material_index', np.tile(mi, k))
    me.polygons.foreach_set('use_smooth', np.tile(sm, k))
    if uvs is not None:
        me.uv_layers.new(name="Meter").data.foreach_set('uv', np.tile(uvs, k))
    for mt in (mats if mats is not None else [m for m in basis.materials]):
        me.materials.append(mt)
    if farben is not None:
        at = me.attributes.new("Farbe", 'FLOAT_COLOR', 'POINT')
        fc = np.array([F(f) if isinstance(f, str) else f for f in farben], np.float32)
        at.data.foreach_set('color', np.repeat(fc, nv, axis=0).ravel())
    me.update(calc_edges=True)
    me.validate()
    return objekt(name, me, parent, c=c)


def bm_mesh(name, bm, mats, glatt_=False):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if glatt_:
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    for m in (mats if isinstance(mats, (list, tuple)) else [mats]):
        me.materials.append(m)
    return me


# ======================= Bäume, Leute, Autos, Wolken =======================
def baum_mesh(seed, mat_stamm, mat_laub, stufe=2, hoehe=9.0, rund=1.0):
    """Runder Laubbaum aus 3–5 Blätterkugeln, Höhe in Metern."""
    rnd = random.Random(seed)
    bm = bmesh.new()
    st = bmesh.ops.create_cone(bm, cap_ends=False, segments=7, radius1=0.035 * hoehe, radius2=0.02 * hoehe, depth=0.5 * hoehe)
    bmesh.ops.translate(bm, verts=st['verts'], vec=(0, 0, 0.25 * hoehe))
    n0 = len(bm.faces)
    k = rnd.randint(3, 5)
    for i in range(k):
        r = hoehe * rnd.uniform(0.2, 0.28) * rund
        a = 2 * math.pi * (i + rnd.random() * 0.5) / k
        d = hoehe * rnd.uniform(0.08, 0.17) * (1 if i else 0)
        z = hoehe * (0.78 if i == 0 else rnd.uniform(0.5, 0.68))
        if i == 0:
            r *= 1.12
        kg = bmesh.ops.create_icosphere(bm, subdivisions=stufe, radius=r)
        for vv in kg['verts']:
            q = vv.co.normalized()
            vv.co *= 1 + 0.13 * noise.noise(q * 2.3 + Vector((seed * 3.1, i * 7.7, 0)))
            vv.co.z *= 0.9
            vv.co += Vector((math.cos(a) * d, math.sin(a) * d, z))
    bm.faces.ensure_lookup_table()
    for j in range(n0, len(bm.faces)):
        bm.faces[j].material_index = 1
        bm.faces[j].smooth = True
    me = bm_mesh("Baum%d" % seed, bm, [mat_stamm, mat_laub])
    return me


def buschreihe(name, punkte, mat, r=1.0, seed=1, stufe=2):
    bm = bmesh.new()
    rnd = random.Random(seed)
    for (x, y, z) in punkte:
        kg = bmesh.ops.create_icosphere(bm, subdivisions=stufe, radius=r * rnd.uniform(0.8, 1.2))
        for vv in kg['verts']:
            vv.co *= 1 + 0.12 * noise.noise(vv.co * 1.7 / r + Vector((x, y, z)))
            vv.co.z *= 0.85
            vv.co += Vector((x, y, z))
    return objekt(name, bm_mesh(name, bm, mat, True))


def person_mesh(name, mat, phase=None, sitzt=False, arme=(0.0, 0.0), helm=None):
    """Kleine schwarze Modell-Figur (1,75 m) wie in Architekturmodellen; phase 0…1 = Schritt; arme = Winkel (0 hängt, π hoch)."""
    nz = Netz()
    s = math.sin(2 * math.pi * phase) * 0.55 if phase is not None else 0.0
    zh = 0.48 if sitzt else 0.86           # Hüfthöhe

    def glied(p, w, l, r, m=0):
        q = (p[0], p[1] + math.sin(w) * l, p[2] - math.cos(w) * l)
        nz.stange(p, q, r, 7, m)
        return q
    for x, w in ((-0.1, s), (0.1, -s)):
        if sitzt:
            k = (x, -0.42, zh)
            nz.stange((x, 0, zh), k, 0.075, 7)
            nz.stange(k, (x, -0.44, 0.02), 0.065, 7)
        else:
            glied((x, 0, zh), w, 0.86, 0.075)
    # Rumpf: kantig gerundet
    gr = [(0.2 * math.cos(a) * (1.0), 0.11 * math.sin(a)) for a in [2 * math.pi * k / 10 for k in range(10)]]
    og = [(x * 1.18, y * 1.05) for x, y in gr]
    nz.prisma(gr, zh - 0.04, zh + 0.6, 0, 0, 0, oben_gr=og, glatt=True)
    for x, w, da in ((-0.27, arme[0], arme[0] != "weg"), (0.27, arme[1], arme[1] != "weg")):      # arme: nach vorn (−y) gehoben; "weg" = eigener Arm
        if da:
            glied((x, 0, zh + 0.56), -w if w else (s if x > 0 else -s) * 0.8, 0.56, 0.052)
    me = nz.mesh(name, [mat] + ([helm] if helm else []))
    bm = bmesh.new()
    bm.from_mesh(me)
    nf = len(bm.faces)
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=0.135, matrix=Matrix.Translation((0, 0, zh + 0.8)))
    if helm:
        h0 = len(bm.faces)
        bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=0.16, matrix=Matrix.Translation((0, 0, zh + 0.83)) @ Matrix.Diagonal((1, 1, 0.8, 1)))
        bm.faces.ensure_lookup_table()
        weg = [f for f in bm.faces[h0:] if f.calc_center_median().z < zh + 0.82]
        bmesh.ops.delete(bm, geom=weg, context='FACES')
        bm.faces.ensure_lookup_table()
        for f in bm.faces[h0:]:
            f.material_index = 1
    bm.faces.ensure_lookup_table()
    for f in bm.faces[nf:]:
        f.smooth = True
    bm.to_mesh(me)
    bm.free()
    return me


class Leute:
    """Gehende und stehende Modell-Figuren. plan: Liste (Weg [(x, y, z), …] geschlossen oder nicht, Tempo m/s, Versatz 0…1, Größe)."""

    def __init__(self, name, mat, plan, parent=None, helm=None, phasen=8):
        self.meshes = [person_mesh("%s_p%d" % (name, k), mat, k / phasen, helm=helm) for k in range(phasen)]
        self.steht = person_mesh(name + "_s", mat, None, helm=helm)
        self.plan = []
        for i, (weg, tempo, versatz, gr) in enumerate(plan):
            pts = [Vector(p) for p in weg]
            lg = [0.0]
            for a, b in zip(pts, pts[1:]):
                lg.append(lg[-1] + (b - a).length)
            ob = objekt("%s%03d" % (name, i), self.steht, parent)
            ob.scale = (gr,) * 3
            self.plan.append((ob, pts, lg, tempo, versatz, gr))

    def setze(self, t):
        for ob, pts, lg, tempo, versatz, gr in self.plan:
            if len(pts) == 1 or tempo == 0:
                ob.location = pts[0]
                ob.data = self.steht
                ob.rotation_euler = (0, 0, versatz * 2 * math.pi)
                continue
            s = (versatz * lg[-1] + t * tempo) % (2 * lg[-1])
            r = 1
            if s > lg[-1]:
                s, r = 2 * lg[-1] - s, -1
            k = max(0, min(len(pts) - 2, next((i for i in range(len(lg) - 1) if lg[i + 1] >= s), len(pts) - 2)))
            a, b = pts[k], pts[k + 1]
            u = (s - lg[k]) / max(1e-6, lg[k + 1] - lg[k])
            ob.location = a.lerp(b, u)
            d = (b - a) * r
            ob.rotation_euler = (0, 0, math.atan2(d.x, -d.y))
            schritt = t * tempo / (1.45 * gr) + versatz * 7
            ob.data = self.meshes[int(schritt * len(self.meshes)) % len(self.meshes)]


AUTOFARBEN = ["#f4f6f8", "#e9edf1", "#3a4a5c", "#c9402f", "#2f73b8", "#f0b429", "#8f9aa6", "#5aa06a", "#f4f6f8", "#23303d", "#e0853a", "#6fb3d9"]


def auto_mesh(name, mats, grob=False):
    """Auto (4,5 × 1,8 × 1,45 m), Front nach −y. mats: [Lack (eigenfarbe), Glas, Reifen, Licht]"""
    nz = Netz()

    def ring(prof, x0, x1, m, md):
        a = [(x0, y, z) for y, z in prof]
        b = [(x1, y, z) for y, z in prof]
        n = len(prof)
        for i in range(n):
            j = (i + 1) % n
            nz.flaeche([a[i], a[j], b[j], b[i]], m)
        nz.flaeche(list(reversed(a)), md)
        nz.flaeche(b, md)
    unten = [(-2.2, 0.3), (2.2, 0.3), (2.24, 0.62), (2.12, 0.9), (0.95, 0.98), (-1.0, 0.94), (-2.1, 0.78), (-2.25, 0.55)]
    ring(unten, -0.88, 0.88, 0, 0)
    kab = [(-1.0, 0.93), (1.35, 0.97), (0.85, 1.42), (-0.35, 1.44)]
    a = [(-0.8 if z < 1.2 else -0.66, y, z) for y, z in kab]
    b = [(-x, y, z) for x, y, z in a]
    nz.flaeche([a[0], a[3], b[3], b[0]], 1)
    nz.flaeche([a[1], b[1], b[2], a[2]], 1)
    nz.flaeche([a[3], a[2], b[2], b[3]], 0)
    nz.flaeche([a[0], a[1], a[2], a[3]], 1)
    nz.flaeche([b[0], b[3], b[2], b[1]], 1)
    if not grob:
        for x in (-0.86, 0.86):
            for y in (-1.38, 1.38):
                seg = 12
                r0 = [(x - 0.08 * (1 if x > 0 else -1), y + 0.33 * math.cos(2 * math.pi * k / seg), 0.33 + 0.33 * math.sin(2 * math.pi * k / seg)) for k in range(seg)]
                r1 = [(x + 0.06 * (1 if x > 0 else -1), p[1], p[2]) for p in r0]
                for k in range(seg):
                    j = (k + 1) % seg
                    nz.flaeche([r0[k], r0[j], r1[j], r1[k]] if x < 0 else [r0[k], r1[k], r1[j], r0[j]], 2)
                nz.flaeche(r1 if x > 0 else list(reversed(r1)), 2)
        for x in (-0.6, 0.6):
            nz.flaeche([(x - 0.18, -2.262, 0.58), (x + 0.18, -2.262, 0.58), (x + 0.18, -2.2, 0.72), (x - 0.18, -2.2, 0.72)], 3)
    else:
        for y in (-1.38, 1.38):
            nz.quader(-0.9, 0.9, y - 0.32, y + 0.32, 0.0, 0.55, 2)
    return nz.mesh(name, mats)


def wolke_mesh(seed, mat, stufe=3):
    rnd = random.Random(seed)
    bm = bmesh.new()
    n = rnd.randint(6, 9)
    for i in range(n):
        x = (i / (n - 1) - 0.5) * 2.0
        r = 0.34 * (1 - 0.55 * abs(x)) * rnd.uniform(0.85, 1.25)
        kg = bmesh.ops.create_icosphere(bm, subdivisions=stufe, radius=r)
        for vv in kg['verts']:
            vv.co.z = max(vv.co.z, -0.32 * r)
            vv.co += Vector((x * 0.9, rnd.uniform(-0.05, 0.05), r * 0.35 + rnd.uniform(0, 0.05)))
    return bm_mesh("Wolke%d" % seed, bm, mat, True)


def wolkenmat(name="Wolke", farbe="#ffffff", schatten="#d3e2f0"):
    m, nt, out = neues_mat(name)
    geo = N(nt, 'ShaderNodeNewGeometry')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, geo.outputs['Normal'], sep.inputs[0])
    f = _rampe(nt, _mathe(nt, 'MULTIPLY_ADD', sep.outputs['Z'], 0.5, 0.5), [(0.15, schatten), (0.62, farbe)])
    em = N(nt, 'ShaderNodeEmission', Strength=1.0)
    L(nt, f, em.inputs[0])
    L(nt, em.outputs[0], out.inputs[0])
    return m


# ======================= Himmel und Licht =======================
class Himmel:
    """Weicher Verlaufshimmel (Kamera) + gleichmäßiges Umgebungslicht + Sonne mit weichen Schatten."""

    def __init__(self, sc, horizont="#e6f1fa", mitte="#bcdaf2", oben="#8fbfe8", sonne=2.7, welt=0.56, weltfarbe=(0.90, 0.97, 1.08), sonnenfarbe=(1.0, 0.965, 0.90)):
        w = bpy.data.worlds.new("Himmel")
        sc.world = w
        nt = w.node_tree
        nt.nodes.clear()
        out = nt.nodes.new('ShaderNodeOutputWorld')
        tc = N(nt, 'ShaderNodeTexCoord')
        sep = N(nt, 'ShaderNodeSeparateXYZ')
        L(nt, tc.outputs['Generated'], sep.inputs[0])
        r = N(nt, 'ShaderNodeValToRGB')
        el = r.color_ramp.elements
        el[0].position, el[1].position = 0.0, 0.62
        el.new(0.18)
        L(nt, sep.outputs['Z'], r.inputs[0])
        self.rampe = r
        self.kam = N(nt, 'ShaderNodeBackground', Strength=1.0)
        L(nt, r.outputs[0], self.kam.inputs['Color'])
        self.licht = N(nt, 'ShaderNodeBackground', Color=tuple(weltfarbe) + (1,), Strength=welt)
        lp = N(nt, 'ShaderNodeLightPath')
        mx = N(nt, 'ShaderNodeMixShader')
        L(nt, lp.outputs['Is Camera Ray'], mx.inputs['Fac'])
        L(nt, self.licht.outputs[0], mx.inputs[1])
        L(nt, self.kam.outputs[0], mx.inputs[2])
        L(nt, mx.outputs[0], out.inputs['Surface'])
        sl = bpy.data.lights.new("Sonne", 'SUN')
        sl.energy, sl.angle, sl.color = sonne, math.radians(2.2), sonnenfarbe
        self.sl = sl
        self.ob = bpy.data.objects.new("Sonne", sl)
        sc.collection.objects.link(self.ob)
        self.grund = dict(farben=(horizont, mitte, oben), sonne=sonne, welt=welt, weltfarbe=weltfarbe, sonnenfarbe=sonnenfarbe)
        self.setze()
        self.richtung((0.55, 0.62, -0.85))

    def richtung(self, d):
        self.ob.rotation_euler = Vector(d).normalized().to_track_quat('-Z', 'Y').to_euler()

    def setze(self, f=0.0, farben=None, sonne=None, welt=None, weltfarbe=None, sonnenfarbe=None, nebel=None):
        """f = 0 Tag … 1 = andere Stimmung (z. B. Abendgold)."""
        g = self.grund
        mi = lambda a, b: tuple(x + (y - x) * f for x, y in zip(a, b))
        z = [mi(F(a), F(b)) for a, b in zip(g["farben"], farben or g["farben"])]
        el = self.rampe.color_ramp.elements
        el[0].color, el[1].color, el[2].color = z
        self.sl.energy = g["sonne"] + ((sonne if sonne is not None else g["sonne"]) - g["sonne"]) * f
        self.sl.color = mi(g["sonnenfarbe"], sonnenfarbe or g["sonnenfarbe"])
        self.licht.inputs['Strength'].default_value = g["welt"] + ((welt if welt is not None else g["welt"]) - g["welt"]) * f
        self.licht.inputs['Color'].default_value = mi(g["weltfarbe"], weltfarbe or g["weltfarbe"]) + (1,)
        nf = mi(F(NEBEL["farbe"]), F(nebel or NEBEL["farbe"]))
        for _, em in _nebel:
            em.inputs['Color'].default_value = nf


# ======================= Kamera =======================
class Kamera:
    def __init__(self, sc):
        cd = bpy.data.cameras.new("Kamera")
        cd.sensor_fit, cd.sensor_height = 'VERTICAL', 24.0
        cd.clip_start, cd.clip_end = 0.3, 9000
        self.cd, self.ob = cd, bpy.data.objects.new("Kamera", cd)
        sc.collection.objects.link(self.ob)
        sc.camera = self.ob
        self.ziel = Vector((0, 0, 0))

    def setze(self, pos, ziel, brennweite=30, roll=0.0):
        self.ob.location = pos
        self.ziel = Vector(ziel)
        r = blick_rot(pos, ziel)
        if roll:
            r = (r.to_matrix() @ Matrix.Rotation(roll, 3, 'Z')).to_euler()
        self.ob.rotation_euler = r
        self.cd.lens = brennweite

    @property
    def pos(self):
        return self.ob.location


class Fahrt:
    """Weiche Kamerafahrt: Stützpunkte (t, Azimut°, Höhenwinkel°, Abstand, (Ziel), Brennweite); Azimut 0 = Kamera im Süden (−y), 90 = Osten."""

    def __init__(self, *punkte):
        self.t = [p[0] for p in punkte]
        self.w = [np.array([p[1], p[2], math.log(p[3]), *p[4], p[5]], float) for p in punkte]
        n = len(punkte)
        self.d = []
        for i in range(n):
            if n == 1:
                self.d.append(self.w[0] * 0)
            elif i == 0:
                self.d.append((self.w[1] - self.w[0]) / (self.t[1] - self.t[0]))
            elif i == n - 1:
                self.d.append((self.w[-1] - self.w[-2]) / (self.t[-1] - self.t[-2]))
            else:
                self.d.append((self.w[i + 1] - self.w[i - 1]) / (self.t[i + 1] - self.t[i - 1]))

    def werte(self, t):
        T = self.t
        if len(T) == 1:
            return self.w[0]
        i = max(0, min(len(T) - 2, next((k for k in range(len(T) - 1) if T[k + 1] >= t), len(T) - 2)))
        h = T[i + 1] - T[i]
        u = klemme((t - T[i]) / h)
        a, b = self.w[i], self.w[i + 1]
        return ((2 * u ** 3 - 3 * u ** 2 + 1) * a + (u ** 3 - 2 * u ** 2 + u) * h * self.d[i]
                + (-2 * u ** 3 + 3 * u ** 2) * b + (u ** 3 - u ** 2) * h * self.d[i + 1])

    def setze(self, K, t, dazu=(0, 0, 0)):
        w = self.werte(t)
        az, el, r = math.radians(w[0]), math.radians(w[1]), math.exp(w[2])
        z = Vector(w[3:6]) + Vector(dazu)
        K.setze(z + Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))) * r, z, float(w[6]))


# ======================= Bewegungen =======================
def feder(u, ueber=1.7):
    """0 → 1 mit kleinem Überschwinger (Teil springt an seinen Platz)."""
    u = klemme(u)
    return 1 + (ueber + 1) * (u - 1) ** 3 + ueber * (u - 1) ** 2


def plumps(u):
    """0 → 1 wie fallen gelassen: schnell runter, zweimal kurz nachfedern."""
    u = klemme(u)
    if u < 0.55:
        return (u / 0.55) ** 2
    v = (u - 0.55) / 0.45
    return 1 - 0.10 * abs(math.sin(math.pi * 2 * v)) * (1 - v) ** 1.5


def zeig(ob, an=True):
    if ob.hide_render == an:
        ob.hide_render = not an
    for o in ob.children:
        zeig(o, an)


# ======================= Stadt =======================
class Stadt:
    """Schlichte helle Stadt aus Blöcken: Straßenraster, Häuser mit Fenstern, alles in wenigen Mesh-Objekten."""

    def __init__(self, name, x0, x1, y0, y1, frei, seed=3, block=(86, 66), strasse=17, hoch=lambda x, y: 18, mats=None, drehung=0.0, dichte=0.92):
        rnd = random.Random(seed)
        W = Netz()          # Häuser: 0 weiß, 1 blaugrau, 2 creme, 3 Dach hell, 4 Dach grau
        B = Netz()          # Blockflächen
        self.bloecke = []
        x = x0
        while x < x1:
            bx = block[0] * rnd.uniform(0.85, 1.15)
            y = y0
            while y < y1:
                by = block[1] * rnd.uniform(0.85, 1.15)
                cx, cy = x + bx / 2, y + by / 2
                if not frei(cx, cy, bx / 2, by / 2):
                    self.bloecke.append((cx, cy, bx, by))
                    B.quader(x, x + bx, y, y + by, 0.02, 0.35, 0, 0)
                    # 2–6 Häuser je Block
                    nx, ny = rnd.choice([(2, 1), (2, 2), (3, 2), (1, 2), (2, 2), (3, 1)])
                    for i in range(nx):
                        for j in range(ny):
                            if rnd.random() > dichte:
                                continue
                            fx, fy = bx / nx, by / ny
                            rx, ry = rnd.uniform(2, 4.5), rnd.uniform(2, 4.5)
                            a0, a1 = x + i * fx + rx, x + (i + 1) * fx - rx
                            b0, b1 = y + j * fy + ry, y + (j + 1) * fy - ry
                            h = max(9.0, hoch(cx, cy) * rnd.uniform(0.55, 1.5))
                            h = round(h / 3.4) * 3.4 + 1.0
                            m = rnd.choice([0, 0, 1, 1, 2])
                            W.quader(a0, a1, b0, b1, 0.35, h, m, 3)
                            if rnd.random() < 0.6:      # Aufbau auf dem Dach
                                w = min(a1 - a0, b1 - b0) * 0.3
                                qx, qy = rnd.uniform(a0 + w, a1 - w), rnd.uniform(b0 + w, b1 - w)
                                W.quader(qx - w * 0.6, qx + w * 0.6, qy - w * 0.5, qy + w * 0.5, h, h + 2.6, 4, 4)
                            if h > 30 and rnd.random() < 0.5:   # zurückgesetzte Etagen
                                e = 3.0
                                W.quader(a0 + e, a1 - e, b0 + e, b1 - e, h, h + rnd.choice([6.8, 10.2]), m, 3)
                y += by + strasse
            x += bx + strasse
        self.haeuser = W.ob(name + "Haeuser", mats["haeuser"])
        self.flaechen = B.ob(name + "Bloecke", [mats["block"]])
        for o in (self.haeuser, self.flaechen):
            o.rotation_euler = (0, 0, drehung)


def stadt_mats(prefix="S"):
    return {"haeuser": [fenster(prefix + "Weiss", "#eef2f5", ("#8fa6bb", "#b4c7d6"), 3.6, 3.4, 2.0, 1.7),
                        fenster(prefix + "Blaugrau", "#cfdbe5", ("#7d97ae", "#a3bacb"), 3.2, 3.4, 1.9, 1.8),
                        fenster(prefix + "Creme", "#f0e9dc", ("#93a4b2", "#b9c6cf"), 3.8, 3.4, 1.7, 1.7),
                        matt(prefix + "Dach", "#f7f5ec"), matt(prefix + "DachGrau", "#c9d2d9")],
            "block": fleckig(prefix + "Block", "#cfe0c0", "#dfe9d3", 0.03)}


def strasse(nz, punkte, breite, z=0.06, m_belag=0, m_linie=1, m_rand=2, strich=6.0, rand=2.2, mitte=True):
    """Straße entlang einer Punktliste: Gehweg, Belag, gestrichelte Mittellinie."""
    pts = [Vector((p[0], p[1], 0)) for p in punkte]
    n = len(pts)
    qs = []
    for i in range(n):
        d = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
        qs.append(Vector((-d.y, d.x, 0)))
    for b, zz, m in ((breite / 2 + rand, z, m_rand), (breite / 2, z + 0.05, m_belag)):
        for i in range(n - 1):
            a, c = pts[i], pts[i + 1]
            p = [a - qs[i] * b, c - qs[i + 1] * b, c + qs[i + 1] * b, a + qs[i] * b]
            nz.flaeche([(v.x, v.y, zz) for v in p], m)
    if mitte:
        rest, an = 0.0, True
        for i in range(n - 1):
            a, c = pts[i], pts[i + 1]
            l = (c - a).length
            s = 0.0
            while s < l:
                e = min(l, s + strich - rest)
                if an:
                    p0, p1 = a.lerp(c, s / l), a.lerp(c, e / l)
                    q = qs[i] * 0.22
                    nz.flaeche([(v.x, v.y, z + 0.09) for v in (p0 - q, p1 - q, p1 + q, p0 + q)], m_linie)
                rest += e - s
                if rest >= strich - 1e-6:
                    rest, an = 0.0, not an
                s = e


# ======================= Rendern und Hauptprogramm =======================
def render_einstellungen(sc, samples=None, spiegel=True):
    sc.render.engine = 'BLENDER_EEVEE'
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = int(100 * SKALA)
    sc.render.fps = FPS
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGB'
    e = sc.eevee
    for k, v in (("taa_render_samples", samples or SAMPLES), ("use_raytracing", spiegel), ("use_shadows", True), ("shadow_ray_count", 2),
                 ("shadow_step_count", 6), ("use_fast_gi", True), ("fast_gi_method", 'GLOBAL_ILLUMINATION'), ("clamp_surface_indirect", 6.0),
                 ("fast_gi_distance", 0.0)):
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


class Takt:
    """Zeiten aus stimme.json (durchgehende Aufnahme, baugeschichten/ausrichten.py). Zeilen zählen ab 1."""

    def __init__(self, ordner, name=""):
        for p in (os.path.join(HIER, name + "_stimme.json"), os.path.join(HIER, "..", ordner, "stimme", "stimme.json")):
            if os.path.exists(p):
                self.d = json.load(open(p))
                break
        self.z = self.d["zeilen"]
        self.dauer = self.d["dauer"] + self.d.get("nachlauf", 0.9)

    def start(self, k, vor=0.06):
        """Schnitt vor Zeile k (erste Zeile beginnt bei 0)."""
        return 0.0 if k <= 1 else (self.dauer if k > len(self.z) else self.z[k - 1]["start"] - vor)

    def wort(self, k, w, ende=False, n=1):
        """Zeit, in der in Zeile k das Wort w beginnt (w = Anfang des Wortes, n = wievieltes Vorkommen)."""
        z = self.z[k - 1]
        for a, b, x in z["woerter"]:
            if x.lower().strip("„“\"(").startswith(w.lower()):
                n -= 1
                if n == 0:
                    return z["start"] + (b if ende else a)
        raise KeyError("%s nicht in Zeile %d: %s" % (w, k, z["text"]))


class ModellFilm:
    def __init__(self, name, ordner, bauen, zustand, titelbild=None):
        self.name, self.bauen, self.zustand, self.titelbild = name, bauen, zustand, titelbild
        self.T = Takt(ordner, name)
        self.aus = os.environ.get("AUS", os.path.join(HIER, "ausgabe_" + name))

    def main(self):
        args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
        t0 = time.time()
        sc, A = self.bauen()
        print("Aufbau %.1f s" % (time.time() - t0), flush=True)
        ordner = os.path.join(self.aus, "frames")
        os.makedirs(ordner, exist_ok=True)
        if args and args[0] == "titel":
            self.titelbild(A)
            sc.render.filepath = os.path.join(self.aus, "titel_roh.png")
            bpy.ops.render.render(write_still=True)
            print("BILD titel", flush=True)
            return
        von = int(args[0]) if len(args) > 0 else 1
        bis = int(args[1]) if len(args) > 1 else int(round(self.T.dauer * FPS))
        nur = os.environ.get("NUR")
        bilder = [int(x) for x in nur.split(",")] if nur else list(range(von, bis + 1))
        for fr in bilder:
            ziel = os.path.join(ordner, "f_%04d.png" % fr)
            if os.path.exists(ziel) and not os.environ.get("NEU"):
                continue
            t, tz = (fr - 1) / FPS, time.time()
            self.zustand(A, t)
            if os.environ.get("TROCKEN"):      # nur rechnen, nicht rendern: findet Programmfehler in Sekunden
                bpy.context.view_layer.update()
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
