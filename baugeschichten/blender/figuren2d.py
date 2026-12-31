# 2D-Figuren für die Baugeschichten (Jonathan 29.12.: „genau diese 2D-Figuren wie in dem Video“, Issue #69).
# Flache, gezeichnete Ausschnittpuppen in der 3D-Welt: Füllflächen + fast schwarze Linie (Linienzug aus Kapseln, runde Enden),
# Maße nach baugeschichten/FORMAT.md Abschnitt 4 (alles in Kopfdurchmessern K, die Figur wird mit K skaliert).
# Gleiche Zeichenart wie im Vorbild, eigene Figuren (Haare, Kleidung, Merkmale).
import bpy, bmesh, math, os, sys
import numpy as np
from mathutils import Vector

HIER = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(HIER, "..", "..", "block", "blender", "schiene"), os.path.join(HIER, "schiene")):
    if os.path.isdir(p) and p not in sys.path:
        sys.path.insert(0, p)
from werkzeug import F, N, L, neues_mat, leer, obj_aus_bm, text

K = 0.6            # Kopfdurchmesser in Metern
TINTE = "#1a1416"  # Linienfarbe (gemessen am Vorbild)
LW = 0.036         # Linienbreite in K (3,6 %)
LW_FEIN = 0.024    # feine Linien (Kleidungsdetails, Ohr)
EBENE = 0.004      # Abstand der Zeichenebenen (in K)
ARM_HINTEN = 0.5   # Arm-Ebene hinter dem Rumpf (Rumpf = 4). Die Hand braucht darüber noch 2,6 Ebenen (Daumen, Knöchel), sonst scheint der Daumen durch die Hose.
HAUT_HAND = "#e9d2b1"
HAUT_OHR = "#f6d2b1"
KOPF = "#ecebe8"

# Stoffzeichnung (Angleichung ans Vorbild Runde 3, 31.12.): Im Vorbild hat die Kleidung gestrichelte Nähte und eine weiche
# Schattierung (oben links heller, unten rechts dunkler) zusätzlich zur harten Schattenkante; bei uns waren es flache Farbflächen.
# STOFF=0 schaltet es ab (fertige Folgen setzen das oben im Film, damit nachgerenderte Bilder zu den alten passen).
STOFF = float(os.environ.get("STOFF", "1.0"))

_MAT = {}
LICHT = []   # RGB-Nodes aller Figurenmaterialien (Nacht/innen einfärben)


def mat(farbe, schatten=None, schatten_x=None, verlauf=None, eigen=None, weich=False):
    """Flache Farbe (Emission, unabhängig vom Szenenlicht). schatten/schatten_x: harte Schattenkante rechts von x;
    verlauf: weicher Verlauf zur Schattenfarbe nach unten rechts (Kopf). weich: Stoff-Schattierung, oben links +2 %, unten rechts −9 %."""
    key = (farbe, schatten, schatten_x, verlauf, eigen) + ((True,) if weich else ())
    if key in _MAT:
        return _MAT[key]
    m, nt, out = neues_mat("Fig%s_%s_%s_%s_%s" % key[:5] + ("_w" if weich else ""))
    c = N(nt, 'ShaderNodeRGB')
    c.outputs[0].default_value = F(farbe)
    col = c.outputs[0]
    if schatten or verlauf:
        tc = N(nt, 'ShaderNodeTexCoord')
        sep = N(nt, 'ShaderNodeSeparateXYZ')
        L(nt, tc.outputs['Object'], sep.inputs[0])
        mr = N(nt, 'ShaderNodeMapRange')
        if schatten:
            L(nt, sep.outputs['X'], mr.inputs['Value'])
            mr.inputs['From Min'].default_value = schatten_x - 0.012
            mr.inputs['From Max'].default_value = schatten_x + 0.012
            dunkel = schatten
        else:
            d = N(nt, 'ShaderNodeMath', _operation='SUBTRACT')
            L(nt, sep.outputs['X'], d.inputs[0])
            L(nt, sep.outputs['Z'], d.inputs[1])
            L(nt, d.outputs[0], mr.inputs['Value'])
            mr.inputs['From Min'].default_value = 0.05
            mr.inputs['From Max'].default_value = 0.75
            dunkel = verlauf
        mx = N(nt, 'ShaderNodeMix', _data_type='RGBA')
        L(nt, mr.outputs['Result'], mx.inputs['Factor'])
        L(nt, col, mx.inputs[6])
        mx.inputs[7].default_value = F(dunkel)
        col = mx.outputs[2]
    if weich:
        tc2 = N(nt, 'ShaderNodeTexCoord')
        sp2 = N(nt, 'ShaderNodeSeparateXYZ')
        L(nt, tc2.outputs['Generated'], sp2.inputs[0])
        fz = N(nt, 'ShaderNodeMath', _operation='MULTIPLY_ADD')       # 0,93 + 0,09·Höhe
        L(nt, sp2.outputs['Z'], fz.inputs[0]); fz.inputs[1].default_value = 0.09; fz.inputs[2].default_value = 0.93
        fx = N(nt, 'ShaderNodeMath', _operation='MULTIPLY_ADD')       # − 0,04·nach rechts
        L(nt, sp2.outputs['X'], fx.inputs[0]); fx.inputs[1].default_value = -0.04
        L(nt, fz.outputs[0], fx.inputs[2])
        gw = N(nt, 'ShaderNodeCombineColor')
        for i in range(3):
            L(nt, fx.outputs[0], gw.inputs[i])
        mw = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
        mw.inputs['Factor'].default_value = 1.0
        L(nt, col, mw.inputs[6]); L(nt, gw.outputs[0], mw.inputs[7])
        col = mw.outputs[2]
    licht = N(nt, 'ShaderNodeRGB')
    licht.outputs[0].default_value = (1, 1, 1, 1)
    licht.label = "FigurLicht"
    mul = N(nt, 'ShaderNodeMix', _data_type='RGBA', _blend_type='MULTIPLY')
    mul.inputs['Factor'].default_value = 1.0
    L(nt, col, mul.inputs[6])
    L(nt, licht.outputs[0], mul.inputs[7])
    em = N(nt, 'ShaderNodeEmission', Strength=1.0)
    L(nt, mul.outputs[2], em.inputs[0])
    L(nt, em.outputs[0], out.inputs[0])
    LICHT.append(licht)
    _MAT[key] = m
    return m


def figurlicht(farbe=(1, 1, 1)):
    """Alle Figuren einfärben (Tag = weiß; Nacht z. B. (0.55, 0.62, 0.85); innen warm (1.0, 0.93, 0.82))."""
    for n in LICHT:
        n.outputs[0].default_value = (farbe[0], farbe[1], farbe[2], 1)


# ======================= 2D-Geometrie (Punkte (x, z) in K, gegen den Uhrzeigersinn) =======================
def kreis(cx, cz, rx, rz=None, n=56):
    rz = rx if rz is None else rz
    return [(cx + rx * math.cos(2 * math.pi * i / n), cz + rz * math.sin(2 * math.pi * i / n)) for i in range(n)]


def bogen(cx, cz, rx, rz, a0, a1, n=14):
    """offene Punktreihe auf einer Ellipse, Winkel in Grad"""
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), cz + rz * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1)))) for i in range(n)]


def rundrechteck(x0, z0, x1, z1, r_oben, r_unten=None, n=8):
    r_unten = r_oben if r_unten is None else r_unten
    pts = []
    for (cx, cz, r, a0) in ((x1 - r_unten, z0 + r_unten, r_unten, -90), (x1 - r_oben, z1 - r_oben, r_oben, 0),
                            (x0 + r_oben, z1 - r_oben, r_oben, 90), (x0 + r_unten, z0 + r_unten, r_unten, 180)):
        if r < 1e-5:
            pts.append((cx, cz))
            continue
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    return pts


def kapsel(p0, p1, r, n=6):
    dx, dz = p1[0] - p0[0], p1[1] - p0[1]
    th = math.atan2(dz, dx) if (abs(dx) + abs(dz)) > 1e-9 else 0.0
    pts = [(p1[0] + r * math.cos(th - math.pi / 2 + math.pi * i / n), p1[1] + r * math.sin(th - math.pi / 2 + math.pi * i / n)) for i in range(n + 1)]
    pts += [(p0[0] + r * math.cos(th + math.pi / 2 + math.pi * i / n), p0[1] + r * math.sin(th + math.pi / 2 + math.pi * i / n)) for i in range(n + 1)]
    return pts


def linie(pts, breite, zu=False):
    """Linienzug als Kapseln (runde Enden und Ecken)."""
    seq = list(pts) + ([pts[0]] if zu else [])
    if len(seq) == 1:
        return [kreis(seq[0][0], seq[0][1], breite / 2, n=12)]
    return [kapsel(a, b, breite / 2) for a, b in zip(seq[:-1], seq[1:])]


def _flaeche2(p):
    a = 0.0
    for i in range(len(p)):
        a += p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1]
    return a / 2


def _im_dreieck(p, a, b, c):
    def kr(o, u, v):
        return (u[0] - o[0]) * (v[1] - o[1]) - (u[1] - o[1]) * (v[0] - o[0])
    return kr(a, b, p) >= -1e-12 and kr(b, c, p) >= -1e-12 and kr(c, a, p) >= -1e-12


def dreiecke(pts):
    """Ohrenschneiden für einfache Polygone (gegen den Uhrzeigersinn). Gibt Indextripel zurück."""
    n = len(pts)
    if n < 3:
        return []
    idx = list(range(n))
    if _flaeche2(pts) < 0:
        idx.reverse()
    out = []
    schutz = 0
    while len(idx) > 3 and schutz < 10 * n:
        schutz += 1
        gefunden = False
        m = len(idx)
        for k in range(m):
            i0, i1, i2 = idx[k - 1], idx[k], idx[(k + 1) % m]
            a, b, c = pts[i0], pts[i1], pts[i2]
            if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) <= 1e-12:
                continue
            if any(_im_dreieck(pts[j], a, b, c) for j in idx if j not in (i0, i1, i2) and pts[j] not in (a, b, c)):
                continue
            out.append((i0, i1, i2))
            idx.pop(k)
            gefunden = True
            break
        if not gefunden:
            break
    if len(idx) == 3:
        out.append(tuple(idx))
    elif len(idx) > 3:   # Rest (nicht einfach): Fächer
        for k in range(1, len(idx) - 1):
            out.append((idx[0], idx[k], idx[k + 1]))
    return out


def mesh_aus(name, polys, material, parent, ebene, loc=(0, 0), sichtbar=True):
    bm = bmesh.new()
    y = -ebene * EBENE
    for pts in polys:
        if len(pts) < 3:
            continue
        vs = [bm.verts.new((x, y, z)) for (x, z) in pts]
        if len(pts) <= 4 and _flaeche2(pts) != 0:
            try:
                bm.faces.new(vs if _flaeche2(pts) > 0 else list(reversed(vs)))
            except ValueError:
                pass
            continue
        for (i, j, k) in dreiecke(pts):
            try:
                bm.faces.new((vs[i], vs[j], vs[k]))
            except ValueError:
                pass
    ob = obj_aus_bm(name, bm, material, parent=parent, loc=(loc[0], 0, loc[1]))
    ob.hide_render = not sichtbar
    return ob


def form(name, pts, farbe, parent, ebene, lw=LW, loc=(0, 0), **matkw):
    """Gefüllte Form mit Umrisslinie. Gibt (Füllung, Linie) zurück."""
    f = mesh_aus(name, [pts], mat(farbe, **matkw), parent, ebene, loc)
    o = mesh_aus(name + "_L", linie(pts, lw, True), mat(TINTE), parent, ebene + 0.5, loc) if lw else None
    return f, o


def strich(name, pts, breite, parent, ebene, farbe=TINTE, loc=(0, 0)):
    return mesh_aus(name, linie(pts, breite), mat(farbe), parent, ebene, loc)


def gruppe(name, parent, loc=(0, 0), ebene=0.0):
    return leer(name, parent, loc=(loc[0], -ebene * EBENE, loc[1]))


def einruecken(pts, d):
    """Polygon (gegen den Uhrzeigersinn) um d nach innen versetzen (für Nähte)."""
    n = len(pts)
    out = []
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        def nor(a, b):
            dx, dz = b[0] - a[0], b[1] - a[1]
            l = math.hypot(dx, dz) or 1.0
            return (-dz / l, dx / l)
        n1, n2 = nor(p0, p1), nor(p1, p2)
        mx, mz = n1[0] + n2[0], n1[1] + n2[1]
        lm = math.hypot(mx, mz)
        if lm < 1e-6:
            mx, mz, lm = n1[0], n1[1], 1.0
        cosh = max(0.35, (mx * n1[0] + mz * n1[1]) / lm)
        out.append((p1[0] + mx / lm * d / cosh, p1[1] + mz / lm * d / cosh))
    return out


def gestrichelt(pts, breite, zu=True, strich_l=0.042, luecke=0.03):
    """Nahtlinie: kurze Striche entlang eines Linienzugs, als Polygone für mesh_aus."""
    seq = list(pts) + ([pts[0]] if zu else [])
    polys, rest, an = [], 0.0, True
    for a, b in zip(seq[:-1], seq[1:]):
        l = math.hypot(b[0] - a[0], b[1] - a[1])
        t = 0.0
        while t < l - 1e-9:
            soll = (strich_l if an else luecke) - rest
            schritt = min(soll, l - t)
            if an:
                u0, u1 = t / l, (t + schritt) / l
                p0 = (a[0] + (b[0] - a[0]) * u0, a[1] + (b[1] - a[1]) * u0)
                p1 = (a[0] + (b[0] - a[0]) * u1, a[1] + (b[1] - a[1]) * u1)
                if schritt > 0.004:
                    polys.append(kapsel(p0, p1, breite / 2, n=4))
            t += schritt
            rest += schritt
            if rest >= (strich_l if an else luecke) - 1e-9:
                rest, an = 0.0, not an
    return polys


def naht(name, pts, stoff, parent, ebene, d=0.042, zu=True):
    """Gestrichelte Naht in dunklerer Stofffarbe, um d nach innen versetzt."""
    if STOFF <= 0:
        return None
    innen = einruecken(_ccw(pts), d) if zu else pts
    h = stoff.lstrip('#')
    hell = (0.2126 * int(h[0:2], 16) + 0.7152 * int(h[2:4], 16) + 0.0722 * int(h[4:6], 16)) / 255
    farbe = _dunkler(stoff, 0.66) if hell > 0.22 else _heller(stoff, 0.38)      # auf dunklem Stoff hellere Naht
    return mesh_aus(name, gestrichelt(innen, 0.011 * min(1.5, STOFF), zu), mat(farbe), parent, ebene)


def _heller(h, f):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % tuple(int(x + (255 - x) * f) for x in c)


# ======================= Figur =======================
AUSDRUCK = {
    # augen, brauen (Wut-Winkel: + = innen tief, - = besorgt), brauen_hoehe, mund, wangen, schweiss
    "neutral": ("punkt", 0.0, 0.0, "strich", False, False),
    "froh": ("punkt", -0.1, 0.01, "laecheln", False, False),
    "verschmitzt": ("halb", 0.25, -0.01, "grinsen", False, False),
    "stolz": ("halb", -0.35, 0.03, "grinsen", False, False),
    "lachen": ("lachen", -0.25, 0.02, "offen", True, False),
    "freude": ("punkt", -0.25, 0.03, "offen", True, False),
    "wuetend": ("punkt", 0.85, -0.035, "zaehne", False, False),
    "schock": ("kreis", -0.3, 0.06, "o", False, False),
    "verlegen": ("punkt", -0.6, 0.0, "wellig", True, True),
    "traurig": ("punkt", -0.7, 0.0, "traurig", False, False),
    "seekrank": ("zu", -0.5, 0.0, "wellig", False, True),
    "schlafen": ("zu", 0.0, -0.01, "o", False, False),
    "reden": ("punkt", 0.0, 0.01, "offen", False, False),
    "schreien": ("punkt", 0.85, -0.035, "offen", False, False),
    "boese": ("punkt", 0.65, -0.025, "traurig", False, False),
}


class Figur2D:
    def __init__(self, name, oben="#3fa34d", hose="#2a4674", rumpf_b=0.56, rumpf_h=0.8, hose_h=0.3, bein=0.58,
                 haare=None, haarfarbe="#5a2e14", hut=None, hutfarbe=None, bart=None, bartfarbe="#8a8682", brille=False,
                 kragen=False, krawatte=None, fliege=None, knoepfe=None, revers=None, weste=None, guertel=True, tasche=False,
                 bleistift=False, halstuch=None, nelke=False, kette=False, kopf=KOPF, skala=1.0, schuhe=TINTE, aermel=None,
                 streifen=None, schulterklappen=False, umhang=False, kleckse=False):
        self.name = name
        self.root = leer(name)
        self.skala = skala
        self.root.scale = (K * skala, K * skala, K * skala)
        self.koerper = gruppe(name + "Koerper", self.root)
        huefte_z = bein + 0.05
        self.huefte_z = huefte_z
        self.becken = gruppe(name + "Becken", self.koerper, (0, huefte_z))
        self.rumpf_b, self.rumpf_h, self.hose_h = rumpf_b, rumpf_h, hose_h
        self.objekte = []
        self.varianten = {}   # Gruppe -> {variante: [objekte]}
        self.aktiv = {}
        w = rumpf_b / 2
        oben_z = hose_h + rumpf_h
        # ---- Beine (hinter dem Rumpf) ----
        self.beine = []
        for s in (-1, 1):
            hp = gruppe(name + "Huefte", self.becken, (s * 0.1 * rumpf_b / 0.56, 0.05), ebene=1)
            strich(name + "OS", [(0, 0), (0, -bein / 2)], 0.042, hp, 0)
            kn = gruppe(name + "Knie", hp, (0, -bein / 2))
            strich(name + "US", [(0, 0), (0, -bein / 2 + 0.02)], 0.04, kn, 0)
            fu = gruppe(name + "Fuss", kn, (0, -bein / 2 + 0.02), ebene=0.5)
            schuh = rundrechteck(-0.035, -0.035, 0.12, 0.03, 0.03)
            form(name + "Schuh", schuh, schuhe, fu, 0, lw=0.0)
            self.beine.append((hp, kn, fu))
        # ---- Arme (Schulter knapp innerhalb des Rumpfrands, Arme hinter dem Rumpf) ----
        self.arme = []
        for s in (-1, 1):
            sp = gruppe(name + "Schulter", self.becken, (s * (w - 0.07), oben_z - 0.12), ebene=ARM_HINTEN)
            strich(name + "OA", [(0, 0), (0, -0.42)], 0.04, sp, 0)
            el = gruppe(name + "Ellbogen", sp, (0, -0.42))
            if aermel:   # kurzer Ärmelstummel in Oberteilfarbe am Oberarm
                pass
            strich(name + "UA", [(0, 0), (0, -0.37)], 0.038, el, 0)
            ha = gruppe(name + "Hand", el, (0, -0.4), ebene=1)
            hv = {}
            hv["faust"] = self._hand_faust(ha, s)
            hv["offen"] = self._hand_offen(ha, s)
            hv["zeigen"] = self._hand_zeigen(ha, s)
            hv["daumen"] = self._hand_daumen(ha, s)
            self.varianten["hand%d" % s] = hv
            self.arme.append((sp, el, ha))
        # ---- Rumpf: Hose + Oberteil, eine gemeinsame Umrisslinie ----
        rk = gruppe(name + "Rumpf", self.becken, ebene=4)
        self.rumpf = rk
        gesamt = rundrechteck(-w, -0.02, w, oben_z, 0.2, 0.12)
        mesh_aus(name + "RumpfL", linie(gesamt, LW, True), mat(TINTE), rk, 0.6)
        unten = rundrechteck(-w, -0.02, w, hose_h + 0.02, 0.0, 0.12)
        wk = STOFF > 0
        mesh_aus(name + "Hose", [unten], mat(hose, schatten=_dunkler(hose, 0.82), schatten_x=w * 0.45, weich=wk), rk, 0)
        ob = rundrechteck(-w, hose_h, w, oben_z, 0.2, 0.0)
        mesh_aus(name + "Oberteil", [ob], mat(oben, schatten=_dunkler(oben, 0.84), schatten_x=w * 0.45, weich=wk), rk, 0.1)
        naht(name + "NahtOben", ob, oben, rk, 0.15)
        naht(name + "NahtHose", unten, hose, rk, 0.05, d=0.036)
        if guertel:
            strich(name + "Guertel", [(-w + 0.01, hose_h + 0.01), (w - 0.01, hose_h + 0.01)], LW_FEIN, rk, 0.7)
            strich(name + "Hosennaht", [(0.0, hose_h * 0.25), (0.0, hose_h)], LW_FEIN * 0.8, rk, 0.7)
        oz = oben_z
        if weste:
            for s in (-1, 1):
                pk = [(0, oz - 0.32), (s * (w - 0.005), oz - 0.12), (s * (w - 0.005), hose_h + 0.02), (s * 0.02, hose_h + 0.02), (s * 0.02, oz - 0.32)]
                if s < 0:
                    pk = list(reversed(pk))
                form(name + "Weste", pk, weste, rk, 0.8, lw=LW_FEIN, schatten=_dunkler(weste, 0.84), schatten_x=w * 0.45, weich=STOFF > 0)
                naht(name + "NahtWeste", pk, weste, rk, 0.85, d=0.034)
        if revers:
            for s in (-1, 1):
                pk = [(s * 0.03, oz - 0.02), (s * 0.2, oz - 0.02), (s * 0.06, oz - 0.38)]
                if s < 0:
                    pk = list(reversed(pk))
                form(name + "Revers", pk, revers, rk, 1.2, lw=LW_FEIN)
        if kragen:
            for s in (-1, 1):
                pk = [(0.0, oz - 0.06), (s * 0.13, oz + 0.01), (s * 0.11, oz - 0.12)]
                if s < 0:
                    pk = list(reversed(pk))
                form(name + "Kragen", pk, "#f7f6f2", rk, 1.6, lw=LW_FEIN)
        if krawatte:
            pk = [(0, oz - 0.08), (0.035, oz - 0.12), (0.03, oz - 0.36), (0, oz - 0.41), (-0.03, oz - 0.36), (-0.035, oz - 0.12)]
            form(name + "Krawatte", pk, krawatte, rk, 2.0, lw=LW_FEIN)
        if fliege:
            for s in (-1, 1):
                pk = [(0, oz - 0.08), (s * 0.075, oz - 0.03), (s * 0.075, oz - 0.13)]
                if s < 0:
                    pk = list(reversed(pk))
                form(name + "Fliege", pk, fliege, rk, 2.0, lw=LW_FEIN)
            form(name + "FliegeK", kreis(0, oz - 0.08, 0.025), fliege, rk, 2.2, lw=LW_FEIN)
        if halstuch:
            pk = [(-0.15, oz - 0.02), (0.15, oz - 0.02), (0.02, oz - 0.2)]
            form(name + "Halstuch", pk, halstuch, rk, 2.0, lw=LW_FEIN)
        if knoepfe:
            for z in (oz - 0.45, oz - 0.58, oz - 0.71) if not weste else (oz - 0.42, oz - 0.55):
                if z > hose_h + 0.04:
                    form(name + "Knopf", kreis(0.07 if weste else 0.0, z, 0.022, n=16), knoepfe, rk, 2.4, lw=0.012)
        if tasche:
            form(name + "Tasche", rundrechteck(w - 0.2, oz - 0.36, w - 0.07, oz - 0.24, 0.02), _dunkler(oben, 0.9), rk, 1.0, lw=LW_FEIN)
        if nelke:
            form(name + "Nelke", kreis(-0.14, oz - 0.2, 0.04, n=16), "#d8262c", rk, 2.4, lw=LW_FEIN)
        if streifen:   # Matrosenhemd: Querstreifen
            for z in np.arange(hose_h + 0.1, oz - 0.1, 0.13):
                strich(name + "Streifen", [(-w + 0.02, z), (w - 0.02, z)], 0.045, rk, 0.4, farbe=streifen)
        if schulterklappen:   # goldene Schulterstücke mit Fransen
            for s in (-1, 1):
                form(name + "Epaul", rundrechteck(min(s * (w - 0.2), s * (w + 0.05)), oz - 0.07, max(s * (w - 0.2), s * (w + 0.05)), oz + 0.02, 0.03), "#e8b030", rk, 2.6, lw=LW_FEIN)
                for k in range(4):
                    x = s * (w - 0.13 + 0.05 * k)
                    strich(name + "Franse", [(x, oz - 0.07), (x, oz - 0.13)], 0.022, rk, 2.5, farbe="#e8b030")
        if umhang:   # Königsumhang: weißer Kragen mit schwarzen Tupfen
            form(name + "Hermelin", _ccw([(-w - 0.03, oz - 0.16), (-w + 0.02, oz + 0.02), (w - 0.02, oz + 0.02), (w + 0.03, oz - 0.16), (0.0, oz - 0.27)]), "#fbfaf5", rk, 2.2)
            for (x, z) in ((-0.22, oz - 0.09), (-0.08, oz - 0.15), (0.08, oz - 0.08), (0.22, oz - 0.11), (0.0, oz - 0.2)):
                form(name + "Tupfen", kreis(x, z, 0.018, 0.028, n=10), TINTE, rk, 2.5, lw=0.0)
        if kleckse:   # Farbkleckse auf dem Hemd
            for (x, z, r, c) in ((-0.13, oz - 0.3, 0.055, "#ff8a1e"), (0.1, oz - 0.45, 0.045, "#f7f6f2"), (-0.05, oz - 0.6, 0.05, "#1f6fd1"), (0.16, oz - 0.22, 0.035, "#16181d")):
                form(name + "Klecks", kreis(x, z, r, r * 0.85, n=16), c, rk, 1.0, lw=0.0)
        if kette:
            strich(name + "Kette", bogen(-0.08, oz - 0.5, 0.09, 0.05, 180, 360, 9), 0.016, rk, 2.4, farbe="#e8b030")
        # ---- Kopf ----
        self.hals = gruppe(name + "Hals", self.becken, (0, oben_z - 0.04), ebene=6)
        self.kopf = gruppe(name + "Kopf", self.hals, (0, 0.43))
        kf = kreis(0, 0, 0.5, 0.475, n=72)
        self.kopffarbe = kopf
        self.kopfmat = mat(kopf, verlauf=_dunkler(kopf, 0.9), eigen=name)
        self.kopf_f = mesh_aus(name + "KopfF", [kf], self.kopfmat, self.kopf, 0)
        mesh_aus(name + "KopfL", linie(kf, LW, True), mat(TINTE), self.kopf, 0.5)
        # Ohren (nur in der Schrägansicht, auf der dem Blick abgewandten Seite, innen im Kopfkreis)
        self.varianten["ohr"] = {}
        for s in (-1, 1):
            g = gruppe(name + "Ohr", self.kopf, (s * 0.37, -0.03), ebene=1)
            o1 = mesh_aus(name + "OhrF", [kreis(0, 0, 0.075, 0.085, n=24)], mat(HAUT_OHR), g, 0)
            o2 = mesh_aus(name + "OhrL", linie(kreis(0, 0, 0.075, 0.085, n=24), LW_FEIN, True), mat(TINTE), g, 0.5)
            o3 = strich(name + "OhrI", bogen(s * 0.012, 0, 0.035, 0.045, 100 if s > 0 else -80, 260 if s > 0 else 80, 8), LW_FEIN * 0.8, g, 0.7)
            self.varianten["ohr"][s] = [o1, o2, o3]
        # Gesicht (wandert mit dem Blick)
        self.gesicht = gruppe(name + "Gesicht", self.kopf, ebene=1.2)
        self._gesicht_bauen()
        # Haare, Bart, Brille, Hut, Bleistift
        self.haare = gruppe(name + "Haare", self.kopf, ebene=4)
        if haare:
            self._haare(haare, haarfarbe)
        if bart:
            self._bart(bart, bartfarbe)
        if brille:
            for s in (-1, 1):
                strich(name + "Brille", [(x, z) for (x, z) in kreis(s * 0.15, 0.03, 0.085, n=28)] + [kreis(s * 0.15, 0.03, 0.085, n=28)[0]], LW_FEIN, self.gesicht, 3)
            strich(name + "BrilleSteg", bogen(0, 0.06, 0.07, 0.03, 200, 340, 6), LW_FEIN, self.gesicht, 3)
        self.hut = None
        if hut:
            self.hut = gruppe(name + "Hut", self.kopf, ebene=5)
            self._hut(hut, hutfarbe)
        if bleistift:
            g = gruppe(name + "Bleistift", self.kopf, (0.36, 0.2), ebene=3.6)
            g.rotation_euler = (0, math.radians(-35), 0)
            form(name + "BleiH", rundrechteck(-0.025, -0.12, 0.025, 0.12, 0.01), "#f2c200", g, 0, lw=LW_FEIN)
            form(name + "BleiS", [(-0.025, 0.12), (0.025, 0.12), (0, 0.18)], "#e8c8a0", g, 0.1, lw=LW_FEIN)
            form(name + "BleiR", rundrechteck(-0.025, -0.15, 0.025, -0.11, 0.012), "#e86a7a", g, 0.2, lw=LW_FEIN)
        self.alle = [o for o in self.root.children_recursive if o.type == 'MESH']
        self.ausdruck("neutral")
        self.blick(0.0)
        self.haende("faust", "faust")
        if "muetze" in self.varianten:
            self.muster_muetze(False)

    # ---------- Bauteile ----------
    def _hand_faust(self, ha, s):
        g = gruppe(self.name + "Faust", ha)
        f = form(self.name + "FaustF", kreis(0, -0.045, 0.075, 0.085, n=28), HAUT_HAND, g, 0)
        d = form(self.name + "Daumen", kreis(-s * 0.06, -0.005, 0.03, 0.04, n=16), HAUT_HAND, g, 1)
        k = strich(self.name + "Knoechel", [(s * 0.0, -0.09), (s * 0.045, -0.07)], LW_FEIN * 0.7, g, 1.6)
        return [x for x in (*f, *d, k) if x]

    def _hand_offen(self, ha, s):
        g = gruppe(self.name + "HandOffen", ha)
        teile = []
        teile += form(self.name + "Handfl", kreis(0, -0.05, 0.07, 0.065, n=24), HAUT_HAND, g, 1)
        for i, a in enumerate((-42, -14, 13, 40)):
            ar = math.radians(a - 90)
            p0 = (0.04 * math.cos(ar), -0.05 + 0.04 * math.sin(ar))
            p1 = (0.142 * math.cos(ar), -0.05 + 0.142 * math.sin(ar))
            pts = kapsel(p0, p1, 0.031, 8)          # breiter und feiner umrandet, sonst wirken die Finger klein wie dunkle Zacken (Jury 30.12.)
            teile += form(self.name + "Finger", pts, HAUT_HAND, g, 0, lw=LW_FEIN * 0.8)
        pts = kapsel((-s * 0.04, -0.03), (-s * 0.108, 0.004), 0.031, 8)
        teile += form(self.name + "DaumenO", pts, HAUT_HAND, g, 0.2, lw=LW_FEIN * 0.8)
        return [x for x in teile if x]

    def _hand_zeigen(self, ha, s):
        g = gruppe(self.name + "HandZeig", ha)
        teile = list(form(self.name + "ZeigF", kreis(0, -0.04, 0.07, 0.075, n=24), HAUT_HAND, g, 1))
        teile += form(self.name + "ZeigFi", kapsel((0.0, -0.08), (0.0, -0.2), 0.024, 6), HAUT_HAND, g, 0)
        return [x for x in teile if x]

    def _hand_daumen(self, ha, s):
        g = gruppe(self.name + "HandDaumen", ha)
        teile = list(form(self.name + "DauF", kreis(0, -0.05, 0.075, 0.07, n=24), HAUT_HAND, g, 1))
        teile += form(self.name + "DauD", kapsel((-s * 0.02, -0.02), (-s * 0.02, 0.09), 0.028, 6), HAUT_HAND, g, 0)
        return [x for x in teile if x]

    def _gesicht_bauen(self):
        n, g = self.name, self.gesicht
        self.augen_g = []
        self.varianten["augen"] = {k: [] for k in ("punkt", "halb", "lachen", "zu", "kreis")}
        for s in (-1, 1):
            a = gruppe(n + "Auge", g, (s * 0.15, 0.04))
            self.augen_g.append(a)
            V = self.varianten["augen"]
            V["punkt"].append(mesh_aus(n + "AugeP", [kreis(0, 0, 0.037, 0.048, n=24)], mat(TINTE), a, 0))
            # halb geschlossen: untere Hälfte + Lidstrich
            halb = [(x, z) for (x, z) in kreis(0, 0, 0.04, 0.05, n=32) if z <= 0.004] + [(0.04, 0.004)]
            halb = [(-0.04, 0.004)] + sorted([(x, z) for (x, z) in kreis(0, 0, 0.04, 0.05, n=32) if z < 0.004], key=lambda p: math.atan2(p[1], p[0]))
            V["halb"].append(mesh_aus(n + "AugeH", [halb] + linie([(-0.055, 0.008), (0.055, 0.008)], 0.026), mat(TINTE), a, 0))
            V["lachen"].append(strich(n + "AugeL", bogen(0, -0.02, 0.05, 0.05, 20, 160, 10), 0.03, a, 0))
            V["zu"].append(strich(n + "AugeZ", bogen(0, 0.03, 0.05, 0.035, 200, 340, 10), 0.028, a, 0))
            kw = [mesh_aus(n + "AugeKw", [kreis(0, 0.005, 0.068, 0.075, n=32)], mat("#ffffff"), a, 0),
                  mesh_aus(n + "AugeKl", linie(kreis(0, 0.005, 0.068, 0.075, n=32), LW_FEIN, True), mat(TINTE), a, 0.4),
                  mesh_aus(n + "AugeKp", [kreis(0, 0.0, 0.026, 0.03, n=16)], mat(TINTE), a, 0.6)]
            V["kreis"] += kw
        # Brauen
        self.brauen = []
        for s in (-1, 1):
            b = gruppe(n + "Braue", g, (s * 0.15, 0.165), ebene=0.5)
            strich(n + "BraueS", [(-0.06, 0), (0.06, 0)], 0.042, b, 0)
            self.brauen.append((b, s))
        # Wangen
        self.varianten["wangen"] = {True: [], False: []}
        for s in (-1, 1):
            self.varianten["wangen"][True].append(mesh_aus(n + "Wange", [kreis(s * 0.25, -0.09, 0.06, 0.032, n=20)], mat("#f4b9b4"), g, -0.3))
        # Schweißtropfen
        self.varianten["schweiss"] = {True: [mesh_aus(n + "Schweiss", [[(0.34, 0.2), (0.38, 0.1), (0.38, 0.08), (0.36, 0.06), (0.33, 0.06), (0.31, 0.08), (0.31, 0.11)]], mat("#8fd0f0"), g, 2)], False: []}
        # Münder
        mz = -0.17
        self.mund_g = gruppe(n + "Mund", g, (0, mz), ebene=0.4)
        m = self.mund_g
        M = {}
        M["strich"] = [strich(n + "MundS", [(-0.06, 0), (0.06, 0)], 0.026, m, 0)]
        M["laecheln"] = [strich(n + "MundL", bogen(0, 0.06, 0.095, 0.075, 218, 322, 12), 0.026, m, 0)]
        M["grinsen"] = [strich(n + "MundG", bogen(0.02, 0.07, 0.1, 0.085, 240, 335, 12) + [(0.12, 0.04)], 0.026, m, 0)]
        M["traurig"] = [strich(n + "MundT", bogen(0, -0.06, 0.07, 0.05, 35, 145, 12), 0.026, m, 0)]
        M["wellig"] = [strich(n + "MundW", [(-0.07 + 0.14 * i / 10, 0.012 * math.sin(i * 1.6)) for i in range(11)], 0.022, m, 0)]
        offen_pts = [(-0.085, 0.02), (0.085, 0.02)] + [(0.085 * math.cos(math.radians(a)), 0.02 + 0.1 * math.sin(math.radians(a))) for a in range(-10, -171, -16)]
        offen_pts = [(0.085, 0.02)] + [(0.085 * math.cos(math.radians(a)), 0.02 + 0.1 * math.sin(math.radians(a))) for a in range(-8, -173, -12)] + [(-0.085, 0.02)]
        offen_pts = list(reversed(offen_pts))
        og = gruppe(n + "MundOffen", m)
        self.mund_offen = og
        teile = list(form(n + "MundO", offen_pts, "#7a1e24", og, 0, lw=0.026))
        teile.append(mesh_aus(n + "Zunge", [[(x, z) for (x, z) in kreis(0.0, -0.055, 0.05, 0.03, n=20) if z <= -0.04 + 0.0]], mat("#e86c78"), og, 0.3))
        M["offen"] = [t for t in teile if t]
        M["o"] = list(x for x in form(n + "MundOo", kreis(0, 0, 0.035, 0.045, n=24), "#7a1e24", m, 0, lw=0.024) if x)
        zg = gruppe(n + "Zaehne", m)
        teile = list(form(n + "ZahnF", rundrechteck(-0.075, -0.04, 0.075, 0.035, 0.02), "#fbfaf6", zg, 0, lw=0.024))
        teile.append(strich(n + "ZahnH", [(-0.07, -0.002), (0.07, -0.002)], 0.012, zg, 0.7))
        for x in (-0.035, 0.0, 0.035):
            teile.append(strich(n + "ZahnV", [(x, -0.035), (x, 0.03)], 0.01, zg, 0.7))
        M["zaehne"] = [t for t in teile if t]
        self.varianten["mund"] = M

    def _haare(self, art, farbe):
        n, g = self.name, self.haare
        d = _dunkler(farbe, 0.85)
        if art == "stachel":
            # wilde Stachelhaare: Krone über dem Kopf, seitlich bis knapp über Ohrhöhe, Fransen über den Brauen
            spitzen = [(-8, 0.55), (6, 0.66), (18, 0.58), (31, 0.74), (45, 0.63), (60, 0.8), (75, 0.68), (90, 0.84), (105, 0.7), (120, 0.8),
                       (134, 0.64), (148, 0.74), (161, 0.58), (174, 0.64), (188, 0.53)]
            aussen = []
            for i, (a, r) in enumerate(spitzen):
                aussen.append((r * math.cos(math.radians(a)), r * 0.96 * math.sin(math.radians(a))))
                if i < len(spitzen) - 1:
                    am = (a + spitzen[i + 1][0]) / 2
                    aussen.append((0.5 * math.cos(math.radians(am)), 0.49 * math.sin(math.radians(am))))
            # Haaransatz von links nach rechts: Seiten innen am Kopf herunter, Stirn mit Fransen-Zacken bis 0,24 herunter
            innen = [(-0.47, -0.06), (-0.42, 0.1), (-0.36, 0.28), (-0.28, 0.23), (-0.2, 0.35), (-0.1, 0.26), (0.0, 0.37), (0.1, 0.27),
                     (0.2, 0.36), (0.29, 0.25), (0.36, 0.31), (0.42, 0.12), (0.48, -0.06)]
            pts = aussen + innen
            form(n + "HaarS", _ccw(pts), farbe, g, 0, schatten=d, schatten_x=0.28)
        elif art == "kranz":   # Glatze mit Haarkranz an den Seiten
            for s in (-1, 1):
                pts = [(s * x, z) for (x, z) in [(0.36, 0.18), (0.47, 0.12), (0.53, 0.02), (0.5, -0.1), (0.44, -0.16), (0.4, -0.06), (0.38, 0.06)]]
                if s < 0:
                    pts = list(reversed(pts))
                form(n + "Kranz", pts, farbe, g, 0)
            strich(n + "Glanz", bogen(-0.14, 0.2, 0.18, 0.16, 110, 160, 6), 0.03, g, 0.8, farbe="#ffffff")
        elif art == "tolle":   # glatt nach hinten, große Tolle vorn, Seitenscheitel
            pts = [(0.5, 0.0), (0.52, 0.2), (0.42, 0.42), (0.25, 0.58), (0.05, 0.66), (-0.18, 0.72), (-0.34, 0.66), (-0.4, 0.56), (-0.47, 0.38),
                   (-0.5, 0.15), (-0.49, 0.0), (-0.42, 0.18), (-0.25, 0.32), (0.0, 0.3), (0.2, 0.32), (0.38, 0.22)]
            form(n + "Tolle", pts, farbe, g, 0, schatten=d, schatten_x=0.2)
            strich(n + "Scheitel", [(-0.26, 0.35), (-0.18, 0.56)], LW_FEIN, g, 0.8)
            strich(n + "Welle", bogen(0.05, 0.42, 0.2, 0.12, 30, 150, 8), LW_FEIN * 0.8, g, 0.8)
        elif art == "bob":     # Bob mit Pony
            pts = [(0.55, -0.3), (0.56, 0.1), (0.45, 0.42), (0.2, 0.58), (-0.2, 0.58), (-0.45, 0.42), (-0.56, 0.1), (-0.55, -0.3),
                   (-0.42, -0.3), (-0.42, 0.18), (-0.2, 0.26), (0.0, 0.22), (0.2, 0.26), (0.42, 0.18), (0.42, -0.3)]
            form(n + "Bob", pts, farbe, g, 0, schatten=d, schatten_x=0.25)
        elif art == "dutt":
            pts = [(0.5, 0.0), (0.48, 0.25), (0.3, 0.45), (0.0, 0.52), (-0.3, 0.45), (-0.48, 0.25), (-0.5, 0.0), (-0.38, 0.2), (0.0, 0.28), (0.38, 0.2)]
            form(n + "DuttH", pts, farbe, g, 0)
            form(n + "Dutt", kreis(0.05, 0.62, 0.16, 0.14), farbe, g, -0.4)
        elif art == "kurz":
            pts = [(0.49, 0.05), (0.47, 0.25), (0.3, 0.45), (0.0, 0.53), (-0.3, 0.45), (-0.47, 0.25), (-0.49, 0.05), (-0.4, 0.2), (-0.2, 0.3), (0.1, 0.27), (0.4, 0.2)]
            form(n + "Kurz", pts, farbe, g, 0, schatten=d, schatten_x=0.25)

    def _bart(self, art, farbe):
        n, g = self.name, self.gesicht
        if art == "walross":   # großer buschiger Walross-Schnurrbart mit hängenden Enden
            oben = [(-0.34, -0.2), (-0.3, -0.1), (-0.2, -0.05), (-0.08, -0.05), (0.0, -0.08), (0.08, -0.05), (0.2, -0.05), (0.3, -0.1), (0.34, -0.2)]
            unten = []
            for i in range(13):
                t = i / 12
                x = 0.36 - 0.72 * t
                z = -0.3 + 0.1 * math.sin(math.pi * t) + 0.03 * (1 if i % 2 else 0)
                unten.append((x, z))
            pts = oben + unten
            form(n + "Walross", _ccw(pts), farbe, g, 2.6, schatten=_dunkler(farbe, 0.85), schatten_x=0.12)
            for x0 in (-0.18, -0.06, 0.06, 0.18):
                strich(n + "Bartstrich", [(x0, -0.11), (x0 * 1.1, -0.2)], LW_FEIN * 0.6, g, 3.2)
        elif art == "schnurr":
            for s in (-1, 1):
                pts = [(s * x, z) for (x, z) in [(0.01, -0.1), (0.12, -0.09), (0.18, -0.13), (0.1, -0.15), (0.01, -0.14)]]
                form(n + "Schnurr", _ccw(pts), farbe, g, 2.6, lw=LW_FEIN)
        elif art == "voll":
            # Bart folgt dem Kopfrand von Ohr zu Ohr, oben leicht gewellt (Schnurrbart); der Mund liegt darüber
            unten = [(0.475 * math.cos(math.radians(a)), 0.53 * math.sin(math.radians(a))) for a in range(-8, -173, -11)]
            oben = [(-0.36, -0.03), (-0.24, -0.09), (-0.12, -0.055), (0.0, -0.085), (0.12, -0.055), (0.24, -0.09), (0.36, -0.03)]
            form(n + "Vollbart", _ccw(unten + oben), farbe, g, 2.4, schatten=_dunkler(farbe, 0.85), schatten_x=0.2)
            self.mund_g.location.y = -3.4 * EBENE
            self.mund_g.location.z -= 0.035

    def _hut(self, art, farbe):
        n, g = self.name, self.hut
        if art == "helm":   # Bauhelm
            farbe = farbe or "#f2c200"
            kuppel = [(x, z) for (x, z) in kreis(0, 0.24, 0.47, 0.42, n=40) if z >= 0.24]
            kuppel = _ccw(kuppel + [(-0.47, 0.24), (0.47, 0.24)])
            form(n + "Helm", kuppel, farbe, g, 0, schatten=_dunkler(farbe, 0.85), schatten_x=0.22)
            form(n + "HelmK", rundrechteck(-0.58, 0.19, 0.58, 0.27, 0.04), farbe, g, 0.6, schatten=_dunkler(farbe, 0.85), schatten_x=0.22)
            strich(n + "HelmR", [(0, 0.3), (0, 0.62)], LW_FEIN, g, 0.9)
        elif art == "muetze":   # Strickmütze mit Umschlag und Bommel
            farbe = farbe or "#d8392b"
            form(n + "Bommel", kreis(0, 0.78, 0.1, 0.09), farbe, g, -0.2)
            kuppel = _ccw([(x, z) for (x, z) in kreis(0, 0.2, 0.49, 0.5, n=40) if z >= 0.2] + [(-0.49, 0.2), (0.49, 0.2)])
            form(n + "Muetze", kuppel, farbe, g, 0, schatten=_dunkler(farbe, 0.85), schatten_x=0.22)
            form(n + "Umschlag", rundrechteck(-0.52, 0.1, 0.52, 0.3, 0.06), _dunkler(farbe, 0.9), g, 0.6)
        elif art == "kappe":   # Schirmmütze
            farbe = farbe or "#2f5fa8"
            kuppel = _ccw([(x, z) for (x, z) in kreis(0, 0.22, 0.48, 0.36, n=40) if z >= 0.22] + [(-0.48, 0.22), (0.48, 0.22)])
            form(n + "Kappe", kuppel, farbe, g, 0, schatten=_dunkler(farbe, 0.85), schatten_x=0.22)
            self.schirm = gruppe(n + "Schirm", g, (0, 0.22), ebene=0.6)
            form(n + "KappeS", rundrechteck(0.0, -0.05, 0.6, 0.03, 0.03), _dunkler(farbe, 0.85), self.schirm, 0)
        elif art == "admiral":   # weiße Schirmmütze mit dunklem Band, Goldlaub und schwarzem Schirm (Folge 2)
            farbe = farbe or "#f4f2ec"
            teller = [(-0.62, 0.52), (-0.5, 0.66), (-0.2, 0.75), (0.2, 0.75), (0.5, 0.66), (0.62, 0.52), (0.46, 0.4), (-0.46, 0.4)]
            form(n + "MuetzeO", _ccw(teller), farbe, g, 0, schatten=_dunkler(farbe, 0.87), schatten_x=0.25)
            form(n + "MuetzeB", rundrechteck(-0.47, 0.24, 0.47, 0.42, 0.03), "#1f2b4a", g, 0.4)
            strich(n + "MuetzeG", [(-0.44, 0.28), (0.44, 0.28)], 0.03, g, 0.7, farbe="#e8b030")
            # Schlussgag Folge 2: die Mütze im Zebra-Muster (sonst unsichtbar, siehe muster_muetze)
            zeb = []
            for x0, c in ((-0.40, "#15171c"), (-0.22, "#ff8a1e"), (-0.04, "#15171c"), (0.14, "#1f6fd1"), (0.29, "#15171c")):
                zeb.append(mesh_aus(n + "MuetzeZ", [_ccw([(x0, 0.425), (x0 + 0.1, 0.425), (x0 + 0.17, 0.645 if x0 > 0.2 or x0 < -0.3 else 0.70), (x0 + 0.07, 0.645 if x0 > 0.2 or x0 < -0.3 else 0.70)])], mat(c), g, 0.25))
            self.varianten["muetze"] = {True: zeb, False: []}
            form(n + "Emblem", kreis(0, 0.41, 0.075, 0.08, n=20), "#e8b030", g, 1.0, lw=LW_FEIN)
            self.schirm = gruppe(n + "Schirm", g, (0, 0.24), ebene=0.8)
            form(n + "SchirmF", _ccw([(-0.36, 0.02), (0.36, 0.02), (0.3, -0.07), (0.0, -0.1), (-0.3, -0.07)]), "#16161c", self.schirm, 0)
        elif art == "kapitaen":   # dunkle U-Boot-Mütze, etwas verknautscht
            farbe = farbe or "#26314f"
            teller = [(-0.55, 0.5), (-0.42, 0.66), (-0.05, 0.7), (0.34, 0.62), (0.56, 0.48), (0.45, 0.38), (-0.45, 0.38)]
            form(n + "MuetzeO", _ccw(teller), farbe, g, 0, schatten=_dunkler(farbe, 0.8), schatten_x=0.2)
            form(n + "MuetzeB", rundrechteck(-0.46, 0.24, 0.46, 0.4, 0.03), _dunkler(farbe, 0.8), g, 0.4)
            form(n + "Emblem", kreis(0, 0.36, 0.05, 0.05, n=16), "#e8b030", g, 1.0, lw=LW_FEIN)
            self.schirm = gruppe(n + "Schirm", g, (0, 0.24), ebene=0.8)
            form(n + "SchirmF", _ccw([(-0.34, 0.02), (0.34, 0.02), (0.28, -0.07), (0.0, -0.09), (-0.28, -0.07)]), "#16161c", self.schirm, 0)
        elif art == "krone":
            farbe = farbe or "#f0b830"
            zacken = [(-0.38, 0.32), (-0.44, 0.78), (-0.24, 0.55), (-0.13, 0.86), (0.0, 0.58), (0.13, 0.86), (0.24, 0.55), (0.44, 0.78), (0.38, 0.32)]
            form(n + "Krone", _ccw(zacken), farbe, g, 0, schatten=_dunkler(farbe, 0.84), schatten_x=0.2)
            form(n + "KroneB", rundrechteck(-0.4, 0.27, 0.4, 0.39, 0.03), farbe, g, 0.4, schatten=_dunkler(farbe, 0.84), schatten_x=0.2)
            for x, c in ((-0.24, "#d8262c"), (0.0, "#2f7fe0"), (0.24, "#d8262c")):
                form(n + "Stein", kreis(x, 0.33, 0.035, n=14), c, g, 0.9, lw=LW_FEIN * 0.8)
            for x, z in ((-0.44, 0.8), (-0.13, 0.88), (0.13, 0.88), (0.44, 0.8)):
                form(n + "Perle", kreis(x, z, 0.04, n=14), "#fbf6e6", g, 0.9, lw=LW_FEIN * 0.8)
        elif art == "barett":   # schräge Malermütze
            farbe = farbe or "#6f7f8c"
            pk = [(-0.62, 0.5), (-0.58, 0.68), (-0.3, 0.78), (0.1, 0.72), (0.42, 0.52), (0.46, 0.32), (0.3, 0.4), (-0.2, 0.44), (-0.44, 0.38)]
            form(n + "Barett", _ccw(pk), farbe, g, 0, schatten=_dunkler(farbe, 0.85), schatten_x=0.15)
            strich(n + "BarettZ", [(-0.18, 0.76), (-0.2, 0.86)], 0.04, g, 0.5)
        elif art == "matrose":   # weiße Matrosenmütze mit blauem Band
            farbe = farbe or "#f7f6f2"
            form(n + "MatO", _ccw([(-0.52, 0.42), (-0.46, 0.58), (0.0, 0.64), (0.46, 0.58), (0.52, 0.42), (0.42, 0.34), (-0.42, 0.34)]), farbe, g, 0, schatten=_dunkler(farbe, 0.87), schatten_x=0.2)
            form(n + "MatB", rundrechteck(-0.44, 0.22, 0.44, 0.36, 0.03), "#22408a", g, 0.4)
        elif art == "zylinder":
            farbe = farbe or "#1e1c24"
            form(n + "Zyl", rundrechteck(-0.3, 0.32, 0.3, 0.92, 0.03), farbe, g, 0)
            form(n + "ZylK", rundrechteck(-0.46, 0.28, 0.46, 0.36, 0.04), farbe, g, 0.6)
            form(n + "ZylB", rundrechteck(-0.3, 0.38, 0.3, 0.46, 0.0), "#7a3aaa", g, 0.3, lw=LW_FEIN)

    # ---------- Steuerung ----------
    def _zeige(self, objs, an):
        for o in objs:
            if o.hide_render != (not an):
                o.hide_render = not an
            if o.get("an", None) != an:
                o["an"] = an

    def ausdruck(self, art, mund_offen=None):
        augen, w, h, mund, wangen, schweiss = AUSDRUCK[art]
        for k, objs in self.varianten["augen"].items():
            self._zeige(objs, k == augen)
        for k, objs in self.varianten["mund"].items():
            self._zeige(objs, k == mund)
        for k, objs in self.varianten["wangen"].items():
            self._zeige(objs, wangen and k)
        self._zeige(self.varianten["schweiss"][True], schweiss)
        for (b, s) in self.brauen:
            b.rotation_euler = (0, -s * w * 0.5, 0)
            b.location.z = 0.165 + h
        if art == "verschmitzt":   # eine Braue hoch
            b, s = self.brauen[1]
            b.rotation_euler = (0, -0.25, 0)
            b.location.z = 0.19
        if mund_offen is not None and mund == "offen":
            self.mund_offen.scale = (1.0, 1.0, max(0.15, mund_offen))
        else:
            self.mund_offen.scale = (1, 1, 1)
        self.aktiv["ausdruck"] = art

    def blick(self, b, hoch=0.0):
        """b = -1 (nach links) … 0 (vorn) … +1 (nach rechts): Gesicht rückt zur Seite, Ohr erscheint gegenüber.
        hoch = -1 … +1: Gesicht rückt nach unten/oben (nach oben schauen)."""
        b = max(-1.0, min(1.0, b))
        hoch = max(-1.0, min(1.0, hoch))
        self.gesicht.location.x = 0.17 * b
        self.gesicht.location.z = 0.11 * hoch
        for i, a in enumerate(self.augen_g):
            s = -1 if i == 0 else 1
            a.location.x = s * 0.15 * (1 - 0.18 * abs(b)) + 0.03 * b
        for s, objs in self.varianten["ohr"].items():
            self._zeige(objs, abs(b) > 0.25 and s == (-1 if b > 0 else 1))
        self.haare.location.x = 0.04 * b
        if self.hut is not None:
            self.hut.location.x = 0.03 * b
            if hasattr(self, "schirm"):
                self.schirm.scale.x = 1 if b >= 0 else -1
        for (hp, kn, fu) in self.beine:
            fu.scale.x = 1 if b >= -0.1 else -1
        self.aktiv["blick"] = b

    def haende(self, l="faust", r="faust"):
        for s, art in ((-1, r), (1, l)):
            for k, objs in self.varianten["hand%d" % s].items():
                self._zeige(objs, k == art)

    def pose(self, pos=None, dreh_zu=None, huepf=0.0, neig=0.0, kopf_neig=0.0, arm_l=(0.15, 0.1), arm_r=(0.15, 0.1),
             bein_l=(0.0, 0.0), bein_r=(0.0, 0.0), arm_vorn=(False, False), quetsch=1.0):
        """arm = (Schulter, Ellbogen) in Radiant, 0 = hängt, + = nach außen/oben; bein = (Hüfte, Knie), + = nach außen.
        l = Bildrechts (+x), r = Bildlinks (-x). dreh_zu = Kameraposition (Figur zeigt flach zur Kamera)."""
        if pos is not None:
            self.root.location = pos
        if dreh_zu is not None:
            p = self.root.location
            self.root.rotation_euler = (0, 0, math.atan2(dreh_zu[0] - p[0], -(dreh_zu[1] - p[1])))
        self.koerper.location.z = huepf
        self.koerper.scale = (1 / math.sqrt(quetsch), 1, quetsch)
        self.becken.rotation_euler = (0, -neig, 0)
        self.hals.rotation_euler = (0, -kopf_neig, 0)
        for (sp, el, ha), (a, e), vorn, s in zip(self.arme, (arm_r, arm_l), (arm_vorn[1], arm_vorn[0]), (-1, 1)):
            sp.rotation_euler = (0, -s * a, 0)
            el.rotation_euler = (0, -s * e, 0)
            sp.location.y = -(8 if vorn else ARM_HINTEN) * EBENE
        for (hp, kn, fu), (a, k), s in zip(self.beine, (bein_r, bein_l), (-1, 1)):
            hp.rotation_euler = (0, -s * a, 0)
            kn.rotation_euler = (0, s * k, 0)

    def sichtbar(self, an):
        for o in self.alle:
            h = (not an) or (not o.get("an", True))
            if o.hide_render != h:
                o.hide_render = h

    def muster_muetze(self, an):
        """Admiralsmütze im Zebra-Muster (nur Hut „admiral“)."""
        self._zeige(self.varianten["muetze"][True], an)

    def kopf_normal(self):
        self.kopf_farbe(self.kopffarbe)

    def kopf_farbe(self, farbe):
        """Kopf umfärben (z. B. lila vor Wut)."""
        for n in self.kopfmat.node_tree.nodes:
            if n.type == 'RGB' and n.label != "FigurLicht":
                n.outputs[0].default_value = F(farbe) if isinstance(farbe, str) else farbe
            if n.type == 'MIX' and n.data_type == 'RGBA' and n.blend_type == 'MIX':
                c = F(farbe) if isinstance(farbe, str) else farbe
                n.inputs[7].default_value = (c[0] * 0.82, c[1] * 0.82, c[2] * 0.82, 1)


def _dunkler(h, f):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b * f))


def _ccw(pts):
    a = 0.0
    for i in range(len(pts)):
        x0, z0 = pts[i - 1]
        x1, z1 = pts[i]
        a += (x0 * z1 - x1 * z0)
    return pts if a > 0 else list(reversed(pts))


def gehen(phase, staerke=1.0):
    """2D-Gehzyklus (Beine scheren in der Bildebene)."""
    a = math.sin(phase * math.pi)
    return dict(bein_l=(0.38 * a * staerke, max(0.0, 0.5 * math.sin(phase * math.pi + 1.2)) * staerke),
                bein_r=(-0.38 * a * staerke, max(0.0, 0.5 * math.sin(phase * math.pi + math.pi + 1.2)) * staerke),
                arm_l=(0.12 - 0.3 * a * staerke, 0.25), arm_r=(0.12 + 0.3 * a * staerke, 0.25),
                huepf=0.03 * abs(math.cos(phase * math.pi)) * staerke)


# ======================= Feste Besetzung (eigene Figuren) =======================
def besetzung():
    B = {}
    B["du"] = Figur2D("Du", oben="#3fa34d", hose="#2a4674", haare="stachel", haarfarbe="#6b3418", bleistift=True)
    B["chef"] = Figur2D("Chef", oben="#2d3f6b", hose="#232b44", rumpf_b=0.8, rumpf_h=0.86, bein=0.5, haare="kranz", haarfarbe="#9a9792",
                        bart="walross", bartfarbe="#8e8a86", brille=True, kragen=True, fliege="#d8262c", knoepfe="#e8b030",
                        revers="#22325a", kette=True)
    B["rivale"] = Figur2D("Rivale", oben="#f4f2ec", hose="#e2ded6", rumpf_b=0.5, rumpf_h=0.95, bein=0.8, haare="tolle", haarfarbe="#e3bb52",
                          kragen=True, krawatte="#7fc4e8", revers="#e2ded6", knoepfe="#c8c4bc", nelke=True)
    B["arbeiter"] = Figur2D("Arbeiter", oben="#ff8a1e", hose="#6a4a2e", hut="helm", weste=None, haare=None, tasche=True)
    B["reporterin"] = Figur2D("Reporterin", oben="#d8b27a", hose="#3a3a46", haare="bob", haarfarbe="#b8381e", kragen=True, knoepfe="#5a3a1a")
    B["kind"] = Figur2D("Kind", oben="#e8402a", hose="#2a4674", hut="kappe", hutfarbe="#2f5fa8", skala=0.78)
    return B


def besetzung_marine():
    """Besetzung Folge 2 „Das Zebra-Schiff“ (30.12.): gleiche Zeichenart, neue Figuren."""
    B = {}
    B["du"] = Figur2D("Du", oben="#3fa34d", hose="#2a4674", haare="stachel", haarfarbe="#6b3418", bleistift=True, kleckse=True)
    B["admiral"] = Figur2D("Admiral", oben="#22335e", hose="#e9e5da", rumpf_b=0.86, rumpf_h=0.86, bein=0.46, haare="kranz", haarfarbe="#c9c5bd", hut="admiral",
                           bart="walross", bartfarbe="#d8d4cc", knoepfe="#e8b030", schulterklappen=True, guertel=False)
    B["rivale"] = Figur2D("Rivale", oben="#8fa0ac", hose="#5d6b76", rumpf_b=0.5, rumpf_h=0.95, bein=0.8, haare="tolle", haarfarbe="#3a3030", hut="barett",
                          hutfarbe="#56646f", bart="schnurr", bartfarbe="#2a2224", halstuch="#d9dfe3")
    B["kapitaen"] = Figur2D("Kapitaen", oben="#e8e2d2", hose="#26314f", haare="kurz", haarfarbe="#8a4a22", hut="kapitaen", bart="voll", bartfarbe="#a4552a")
    B["koenig"] = Figur2D("Koenig", oben="#b3222c", hose="#22335e", rumpf_b=0.66, hut="krone", bart="voll", bartfarbe="#8a6a48", umhang=True, knoepfe="#e8b030", guertel=False)
    B["maler1"] = Figur2D("Maler1", oben="#f1efe6", hose="#4a5a78", hut="barett", hutfarbe="#b8382e", bart="schnurr", bartfarbe="#5a3a22", skala=1.18)
    B["maler2"] = Figur2D("Maler2", oben="#f1efe6", hose="#5a4632", hut="barett", hutfarbe="#2f6f9e", bart="voll", bartfarbe="#7a7672", skala=1.22)
    B["malerin1"] = Figur2D("Malerin1", oben="#e7b23c", hose="#3a3a46", haare="dutt", haarfarbe="#7a3b1a")
    B["malerin2"] = Figur2D("Malerin2", oben="#4aa39a", hose="#4a3a5a", haare="bob", haarfarbe="#241c1c")
    B["matrose"] = Figur2D("Matrose", oben="#f4f2ec", hose="#22408a", hut="matrose", streifen="#2f5fb8")
    B["reporterin"] = Figur2D("Reporterin", oben="#d8b27a", hose="#3a3a46", haare="bob", haarfarbe="#b8381e", kragen=True, knoepfe="#5a3a1a")
    return B


# ======================= Gezeichnete Requisiten (gleicher Stil wie die Figuren: Fläche + fast schwarze Linie) =======================
def mesh2d(name, teile):
    """Ein Netz aus flachen Vielecken (x, z), teile = [(Vielecke, Material, Ebene)] – im Zeichenstil der Figuren."""
    b = bmesh.new()
    mats = []
    for polys, m, eb in teile:
        if m not in mats:
            mats.append(m)
        for p in polys:
            f = b.faces.new([b.verts.new((x, -0.002 * eb, z)) for x, z in p])
            f.material_index = mats.index(m)
    return obj_aus_bm(name, b, mats)


def tropfen2d(name, r):
    """Gezeichneter Wassertropfen, Spitze oben, Ursprung im Bauch."""
    pts = []
    for i in range(25):
        w = math.radians(-215 + 250 * i / 24)
        pts.append((r * math.cos(w), r * math.sin(w)))
    pts.append((0.0, r * 2.1))
    o = mesh2d(name, [([pts], mat("#5cc0f5"), 0), (linie(pts, r * 0.26, True), mat(TINTE), 1),
                       ([kreis(-r * 0.38, -r * 0.1, r * 0.17, r * 0.34, n=12)], mat("#ffffff"), 2)])
    o.visible_shadow = False
    return o


def pin(name, wort, farbe, breite):
    """Fähnchen im Zeichenstil, das über einem Haus steht (Spitze im Ursprung)."""
    g = leer(name)
    form_ = rundrechteck(-breite / 2, 0.42, breite / 2, 1.12, 0.12)
    sp = [(-0.2, 0.44), (0.0, 0.0), (0.2, 0.44)]
    o = mesh2d(name + "F", [(linie(form_, 0.09, True) + linie(sp, 0.09, True), mat(TINTE), 0), ([form_, _ccw(sp)], mat(farbe), 10)])
    o.parent = g
    text(name + "T", wort, 0.46, mat("#ffffff"), parent=g, loc=(0, -0.05, 0.765), rot=(math.pi / 2, 0, 0))
    return g


def knopf(name, wort, farbe, schrift, breite=1.9, haken=False):
    """Knopf im Zeichenstil (Ursprung in der Mitte)."""
    g = leer(name)
    f_ = rundrechteck(-breite / 2, -0.32, breite / 2, 0.32, 0.16)
    teile = [(linie(f_, 0.085, True), mat(TINTE), 0), ([f_], mat(farbe), 10)]
    if haken:
        teile.append((linie([(breite / 2 - 0.46, 0.0), (breite / 2 - 0.36, -0.11), (breite / 2 - 0.17, 0.13)], 0.075), mat(schrift), 12))
    mesh2d(name + "F", teile).parent = g
    text(name + "T", wort, 0.36, mat(schrift), parent=g, loc=(-0.17 if haken else 0.0, -0.05, 0.0), rot=(math.pi / 2, 0, 0))
    return g


def knopf_folgen():
    """Der Knopf für den Schluss-Satz „folg mir“: (FOLGEN, GEFOLGT ✓)"""
    return knopf("KnopfFolgen", "FOLGEN", "#ef2f4f", "#ffffff", 2.0), knopf("KnopfGefolgt", "GEFOLGT", "#eceef0", "#2a2a30", 2.5, haken=True)


def knopf_setzen(zeige, paar, t, auf, druck, ort, kam_pos, gross=0.62):
    """Springt bei auf hoch, wird bei druck gedrückt und zeigt dann GEFOLGT. zeige = Sichtbarkeits-Funktion des Films."""
    q = max(0.0, min(1.0, (t - auf) / 0.25))
    q = 1 + 2.7 * (q - 1) ** 3 + 1.7 * (q - 1) ** 2
    tief = 1.0 - 0.16 * max(0.0, 1.0 - abs(t - druck) / 0.13)
    for g, an in zip(paar, (t < druck, t >= druck)):
        zeige(g, q > 0.02 and an)
        g.location = ort
        g.scale = (max(0.02, q) * tief * gross,) * 3
        g.rotation_euler = (0, 0, math.atan2(kam_pos[0] - ort[0], -(kam_pos[1] - ort[1])))
