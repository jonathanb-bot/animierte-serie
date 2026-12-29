# Figuren für „Die Lücke in der Schiene“: eigene Comic-Rundköpfe (weißer eiförmiger Kopf ohne Hautfarbe, Punktaugen,
# Strichgesicht, dunkle Umrisslinie, kleiner Körper, lange dünne Strichbeine). Gleiche ART wie im Vorbild, eigene Gestaltung.
# Aufbau als 3D-Puppe mit Gelenken (Hüfte, Knie, Schulter, Ellbogen, Kopf), Comic-Material (toon) + Umriss (inverted hull).
import bpy, bmesh, math
from mathutils import Vector, Matrix
from werkzeug import *
from welt import MAT

STRICH = "#2a2124"
KOPF_R = (0.25, 0.22, 0.27)
KOPF_Z = 0.25      # Kopfmitte über dem Halspunkt
KOERPER = (0.2, 0.155, 0.31)   # Halbachsen des Rumpfs (Ellipsoid), Mitte 0.31 über der Hüfte

_mat = {}


def strich_mat():
    if "strich" not in _mat:
        _mat["strich"] = emission("Strich", F(STRICH), 1.0)
        _mat["weiss_em"] = toon("Zahnweiss", "#ffffff")
        _mat["zunge"] = emission("Zunge", F("#c8384a"), 1.0)
    return _mat["strich"]


def kopf_y(x, z):
    rx, ry, rz = KOPF_R
    q = 1 - (x / rx) ** 2 - (z / rz) ** 2
    return -ry * math.sqrt(max(q, 0.0))


def koerper_y(x, z, breite=1.0):
    a, b, c = KOERPER
    a *= breite
    q = 1 - (x / a) ** 2 - ((z - c) / c) ** 2
    return -b * breite ** 0.5 * math.sqrt(max(q, 0.0))


def bogen_pkte(cx, cz, r, a0, a1, n=12):
    return [Vector((cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), 0, cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1))))) for i in range(n)]


def scheibe(pkte, tiefe=0.006):
    """Flache Form aus Umrisspunkten (in XZ), Normale nach -Y."""
    bm = bmesh.new()
    vorn = [bm.verts.new((p.x, -tiefe / 2, p.z)) for p in pkte]
    hinten = [bm.verts.new((p.x, tiefe / 2, p.z)) for p in pkte]
    bm.faces.new(vorn)
    bm.faces.new(list(reversed(hinten)))
    n = len(pkte)
    for i in range(n):
        bm.faces.new((vorn[i], vorn[(i + 1) % n], hinten[(i + 1) % n], hinten[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


class Figur:
    def __init__(self, name, jacke="#2aa59a", hose="#4a3424", breite=1.0, hut=None, hutfarbe=None, haare=None, frisur=None,
                 bart=None, bartfarbe="#3a2a20", tuch=None, weste=None, hosentraeger=None, kragen=True, fliege=None, krawatte=None,
                 monokel=False, knoepfe=None, kette=False, skala=1.0, kopffarbe="#fbfaf7", stock=False, schuerze=None):
        self.name = name
        sm = strich_mat()
        self.root = leer(name)
        self.root.scale = (skala, skala, skala)
        self.huefte = leer(name + "Huefte", self.root, loc=(0, 0, 0.74))
        self.rumpf = leer(name + "Rumpf", self.huefte)
        a, b, c = KOERPER
        # ---- Rumpf ----
        bk = bm_kugel(1.0, 32, 20, a * breite, b * breite ** 0.5, c)
        bmesh.ops.translate(bk, vec=(0, 0, c), verts=bk.verts)
        mk = toon_koerper(name + "Koerper", jacke, hose, 0.13)
        self.koerper = obj_aus_bm(name + "Koerper", bk, mk, glatt=True, parent=self.rumpf)
        umriss(self.koerper, 0.011, STRICH)
        deko = []
        def auf(x, z, dy=0.003):
            return Vector((x, koerper_y(x, z, breite) - dy, z))
        if weste:
            # Weste: zwei Flächen links/rechts der Mitte, unten spitz – als dünne Schicht auf dem Rumpf
            mw = toon(name + "Weste", weste)
            for s in (-1, 1):
                pk = []
                for (x, z) in [(0.02, 0.48), (0.17, 0.42), (0.19, 0.18), (0.12, 0.08), (0.02, 0.12)]:
                    pk.append((s * x, z))
                bm = bmesh.new()
                vs = [bm.verts.new(auf(x * breite, z, 0.004)) for (x, z) in pk]
                bm.faces.new(vs if s > 0 else list(reversed(vs)))
                bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=3, use_grid_fill=True)
                for v in bm.verts:
                    v.co.y = koerper_y(v.co.x, v.co.z, breite) - 0.004
                o = obj_aus_bm(name + "Weste", bm, mw, glatt=True, parent=self.rumpf)
                o.modifiers.new("dick", 'SOLIDIFY').thickness = 0.004
            if knoepfe:
                for z in (0.36, 0.27, 0.18):
                    b2 = bm_kugel(0.012, 12, 8, 1, 0.6, 1)
                    obj_aus_bm(name + "Knopf", b2, MAT["gold"], parent=self.rumpf, loc=auf(0.035 * breite, z, 0.007))
        if kragen:
            mh = toon(name + "Hemd", "#f8f6f0")
            for s in (-1, 1):
                pk = [(0.0, 0.5), (s * 0.1, 0.55), (s * 0.08, 0.43)]
                bm = bmesh.new()
                vs = [bm.verts.new(auf(x, z, 0.008)) for (x, z) in pk]
                bm.faces.new(vs if s > 0 else list(reversed(vs)))
                o = obj_aus_bm(name + "Kragen", bm, mh, parent=self.rumpf)
                o.modifiers.new("dick", 'SOLIDIFY').thickness = 0.006
        if tuch:
            mt = toon(name + "Tuch", tuch)
            pk = [(-0.11, 0.55), (0.11, 0.55), (0.0, 0.40)]
            bm = bmesh.new()
            vs = [bm.verts.new(auf(x, z, 0.012)) for (x, z) in pk]
            bm.faces.new(vs)
            o = obj_aus_bm(name + "Halstuch", bm, mt, parent=self.rumpf)
            o.modifiers.new("dick", 'SOLIDIFY').thickness = 0.01
            umriss(o, 0.004, STRICH)
            b2 = bm_kugel(0.03, 12, 8)
            o = obj_aus_bm(name + "Knoten", b2, mt, parent=self.rumpf, loc=auf(0.0, 0.53, 0.02))
        if hosentraeger:
            for s in (-1, 1):
                pts = [auf(s * x * breite, z, 0.006) for (x, z) in [(0.07, 0.56), (0.08, 0.4), (0.09, 0.22), (0.09, 0.12)]]
                obj_aus_bm(name + "Traeger", bm_rohr(pts, 0.008, 6), toon(name + "Tr", hosentraeger), parent=self.rumpf)
        if fliege:
            mf = toon(name + "Fliege", fliege)
            for s in (-1, 1):
                pk = [(0, 0.52), (s * 0.06, 0.55), (s * 0.06, 0.49)]
                bm = bmesh.new()
                vs = [bm.verts.new(auf(x, z, 0.014)) for (x, z) in pk]
                bm.faces.new(vs if s > 0 else list(reversed(vs)))
                o = obj_aus_bm(name + "Fliege", bm, mf, parent=self.rumpf)
                o.modifiers.new("dick", 'SOLIDIFY').thickness = 0.01
        if krawatte:
            mf = toon(name + "Krawatte", krawatte)
            pk = [(0, 0.52), (0.03, 0.48), (0.02, 0.28), (0, 0.24), (-0.02, 0.28), (-0.03, 0.48)]
            bm = bmesh.new()
            vs = [bm.verts.new(auf(x, z, 0.012)) for (x, z) in pk]
            bm.faces.new(list(reversed(vs)))
            o = obj_aus_bm(name + "Krawatte", bm, mf, parent=self.rumpf)
            o.modifiers.new("dick", 'SOLIDIFY').thickness = 0.008
        if kette:
            pts = [auf(x, z, 0.012) for (x, z) in [(0.04, 0.24), (0.08, 0.2), (0.12, 0.22), (0.15, 0.26)]]
            obj_aus_bm(name + "Uhrkette", bm_rohr(pts, 0.006, 6), MAT["gold"], parent=self.rumpf)
        if schuerze:
            ms = toon(name + "Schuerze", schuerze)
            bm = bmesh.new()
            pk = [(-0.12, 0.3), (0.12, 0.3), (0.15, 0.02), (-0.15, 0.02)]
            vs = [bm.verts.new(auf(x, z, 0.006)) for (x, z) in pk]
            bm.faces.new(list(reversed(vs)))
            bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=3, use_grid_fill=True)
            for v in bm.verts:
                v.co.y = koerper_y(v.co.x, v.co.z, breite) - 0.006
            o = obj_aus_bm(name + "Schuerze", bm, ms, glatt=True, parent=self.rumpf)
            o.modifiers.new("dick", 'SOLIDIFY').thickness = 0.004
        # ---- Beine ----
        self.beine = []
        for s in (-1, 1):
            hp = leer(name + "Bein", self.huefte, loc=(s * 0.075, 0, 0.02))
            obj_aus_bm(name + "OS", bm_rohr([Vector((0, 0, 0.05)), Vector((0, 0, -0.37))], 0.024, 8), sm, parent=hp)
            kn = leer(name + "Knie", hp, loc=(0, 0, -0.37))
            obj_aus_bm(name + "US", bm_rohr([Vector((0, 0, 0.0)), Vector((0, 0, -0.37))], 0.022, 8), sm, parent=kn)
            sh = bm_kugel(1.0, 16, 10, 0.05, 0.085, 0.035)
            obj_aus_bm(name + "Schuh", sh, sm, glatt=True, parent=kn, loc=(0, -0.04, -0.375))
            self.beine.append((hp, kn))
        # ---- Arme ----
        self.arme = []
        for s in (-1, 1):
            sx = s * 0.165 * breite
            sp = leer(name + "Schulter", self.rumpf, loc=(sx, 0, 0.47))
            obj_aus_bm(name + "OA", bm_rohr([Vector((0, 0, 0.02)), Vector((0, 0, -0.27))], 0.019, 8), sm, parent=sp)
            el = leer(name + "Ellbogen", sp, loc=(0, 0, -0.27))
            obj_aus_bm(name + "UA", bm_rohr([Vector((0, 0, 0.0)), Vector((0, 0, -0.25))], 0.018, 8), sm, parent=el)
            ha = leer(name + "Hand", el, loc=(0, 0, -0.27))
            hk = bm_kugel(1.0, 16, 10, 0.034, 0.03, 0.04)
            obj_aus_bm(name + "Handk", hk, sm, glatt=True, parent=ha)
            # Daumen
            obj_aus_bm(name + "Daumen", bm_kugel(1.0, 10, 6, 0.012, 0.012, 0.022), sm, glatt=True, parent=ha, loc=(0, -0.03, 0.01))
            self.arme.append((sp, el, ha))
        # ---- Kopf ----
        self.hals = leer(name + "Hals", self.rumpf, loc=(0, 0, 0.56))
        self.kopf = leer(name + "Kopf", self.hals, loc=(0, 0, KOPF_Z))
        rx, ry, rz = KOPF_R
        bk = bm_kugel(1.0, 40, 24, rx, ry, rz)
        # leicht eiförmig: unten etwas schmaler
        for v in bk.verts:
            if v.co.z < 0:
                f = 1 - 0.08 * (-v.co.z / rz)
                v.co.x *= f
                v.co.y *= f
        self.kopfmat = toon(name + "Kopf", kopffarbe)
        self.kopf_ob = obj_aus_bm(name + "KopfK", bk, self.kopfmat, glatt=True, parent=self.kopf)
        umriss(self.kopf_ob, 0.013, STRICH)
        # Augen
        self.augen = []
        for s in (-1, 1):
            x, z = s * 0.075, 0.035
            e = bm_kugel(1.0, 16, 10, 0.024, 0.012, 0.03)
            ob = obj_aus_bm(name + "Auge", e, sm, glatt=True, parent=self.kopf, loc=(x, kopf_y(x, z) + 0.004, z))
            self.augen.append(ob)
        # Augenbrauen
        self.brauen = []
        for s in (-1, 1):
            x, z = s * 0.08, 0.11
            b = bm_box(0.075, 0.012, 0.015)
            ob = obj_aus_bm(name + "Braue", b, sm, parent=self.kopf, loc=(x, kopf_y(x, z) - 0.002, z))
            bevel(ob, 0.005, 2)
            self.brauen.append(ob)
        # Münder
        mz = -0.09
        my = kopf_y(0, mz) - 0.002
        self.muender = {}
        def mund(nm, bm, mat=None):
            o = obj_aus_bm(name + "Mund_" + nm, bm, mat or sm, glatt=False, parent=self.kopf, loc=(0, my, mz))
            o.hide_render = True
            self.muender[nm] = o
            return o
        mund("laecheln", bm_rohr(bogen_pkte(0, 0.045, 0.06, 228, 312, 12), 0.009, 6))
        mund("grinsen", bm_rohr(bogen_pkte(0.015, 0.04, 0.06, 245, 335, 12), 0.009, 6))
        mund("neutral", bm_rohr([Vector((-0.03, 0, 0)), Vector((0.03, 0, 0))], 0.009, 6))
        mund("boese", bm_rohr(bogen_pkte(0, -0.06, 0.06, 55, 125, 12), 0.009, 6))
        # offenes Lachen: D-Form (oben gerade, unten rund), mit Zähnen oben
        pk = [Vector((-0.06, 0, 0.012))] + bogen_pkte(0, 0.012, 0.06, 180, 360, 16)[1:-1] + [Vector((0.06, 0, 0.012))]
        o = mund("lachen", scheibe(pk, 0.008))
        z = obj_aus_bm(name + "Zaehne", scheibe([Vector((-0.05, 0, 0.012)), Vector((0.05, 0, 0.012)), Vector((0.046, 0, -0.008)), Vector((-0.046, 0, -0.008))], 0.004), _mat["weiss_em"], parent=o, loc=(0, -0.004, 0))
        zu = obj_aus_bm(name + "Zunge", scheibe(bogen_pkte(0, -0.045, 0.028, 0, 180, 10), 0.004), _mat["zunge"], parent=o, loc=(0, -0.004, 0))
        # Schreck: O
        mund("schock", scheibe(bogen_pkte(0, 0, 1.0, 0, 360, 20)[:-1], 0.008))
        self.muender["schock"].scale = (0.026, 1, 0.04)
        # Zähne zusammengebissen (Wut)
        pk = [Vector((-0.055, 0, 0.022)), Vector((0.055, 0, 0.022)), Vector((0.055, 0, -0.022)), Vector((-0.055, 0, -0.022))]
        o = mund("zaehne", scheibe(pk, 0.006), _mat["weiss_em"])
        bevel(o, 0.01, 3)
        umriss(o, 0.006, STRICH)
        for xx in (-0.028, 0.0, 0.028):
            obj_aus_bm(name + "Zahnstrich", bm_box(0.004, 0.004, 0.044), sm, parent=o, loc=(xx, -0.004, 0))
        obj_aus_bm(name + "Zahnstrich", bm_box(0.11, 0.004, 0.004), sm, parent=o, loc=(0, -0.004, 0))
        self.mund_aktiv = None
        # Haare
        if haare and frisur:
            mh = toon(name + "Haare", haare)
            if frisur == "seite":
                # Haarsträhne seitlich unter der Mütze (eine Seite), dazu Haar hinten
                b = bm_kugel(1.0, 16, 10, 0.05, 0.09, 0.075)
                o = obj_aus_bm(name + "Haar", b, mh, glatt=True, parent=self.kopf, loc=(0.215, 0.07, 0.1), rot=(0.4, 0, 0))
                umriss(o, 0.007, STRICH)
                b = bm_kugel(1.0, 16, 10, 0.19, 0.09, 0.09)
                o = obj_aus_bm(name + "HaarHinten", b, mh, glatt=True, parent=self.kopf, loc=(0, 0.15, 0.1))
                umriss(o, 0.007, STRICH)
            elif frisur == "kurz":
                b = bm_kugel(1.0, 24, 12, rx * 1.03, ry * 1.03, rz * 0.6)
                for v in b.verts:
                    if v.co.y < -0.02 and v.co.z < 0.08:
                        v.co.y = -0.02 + (v.co.y + 0.02) * 0.2
                o = obj_aus_bm(name + "Haar", b, mh, glatt=True, parent=self.kopf, loc=(0, 0.02, 0.14))
                umriss(o, 0.008, STRICH)
            elif frisur == "dutt":
                b = bm_kugel(1.0, 24, 12, rx * 1.04, ry * 1.04, rz * 0.62)
                for v in b.verts:
                    if v.co.y < -0.05 and v.co.z < 0.1:
                        v.co.y = -0.05 + (v.co.y + 0.05) * 0.2
                o = obj_aus_bm(name + "Haar", b, mh, glatt=True, parent=self.kopf, loc=(0, 0.02, 0.13))
                umriss(o, 0.008, STRICH)
                o = obj_aus_bm(name + "Dutt", bm_kugel(0.09, 16, 10), mh, glatt=True, parent=self.kopf, loc=(0, 0.12, 0.27))
                umriss(o, 0.008, STRICH)
        # Bart
        if bart in ("schnurr", "voll"):
            mb = toon(name + "Bart", bartfarbe)
            for s in (-1, 1):
                b = bm_kugel(1.0, 16, 10, 0.05, 0.02, 0.022)
                x, z = s * 0.045, -0.045
                o = obj_aus_bm(name + "Schnurrbart", b, mb, glatt=True, parent=self.kopf, loc=(x, kopf_y(x, z) - 0.004, z), rot=(0, s * -0.25, 0))
                umriss(o, 0.005, STRICH)
            if bart == "voll":
                b = bm_kugel(1.0, 24, 12, 0.19, 0.12, 0.13)
                o = obj_aus_bm(name + "Vollbart", b, mb, glatt=True, parent=self.kopf, loc=(0, -0.11, -0.17))
                umriss(o, 0.008, STRICH)
        if monokel:
            x, z = -0.075, 0.035
            o = obj_aus_bm(name + "Monokel", bm_torus(0.042, 0.006, 24, 6, 'Y'), MAT["gold"], parent=self.kopf, loc=(x, kopf_y(x, z) - 0.008, z))
        # Hut
        self.hut = None
        if hut:
            self.hut = self._hut(hut, hutfarbe)
        # Gehstock
        self.stock = None
        if stock:
            g = leer(name + "Stock", self.arme[1][2])
            obj_aus_bm(name + "StockS", bm_rohr([Vector((0, 0, 0.0)), Vector((0, 0, -0.78))], 0.012, 8), MAT["schwarz"], parent=g)
            obj_aus_bm(name + "StockG", bm_rohr(bogen_pkte(0.04, 0.0, 0.04, 180, 0, 8), 0.013, 8), MAT["gold"], parent=g)
            self.stock = g
        self.gesicht("neutral")

    def _hut(self, art, farbe):
        rx, ry, rz = KOPF_R
        g = leer(self.name + "Hut", self.kopf)
        if art == "muetze":
            m = toon_streifen(self.name + "Muetze", "#f4f6fa", farbe or "#2f4f9a", 58.0, 'X')
            b = bm_kugel(1.0, 32, 16, 0.27, 0.25, 0.13)
            for v in b.verts:
                v.co.z = max(v.co.z, 0.0)
            o = obj_aus_bm(self.name + "MuetzeK", b, m, glatt=True, parent=g, loc=(0, 0.01, 0.17))
            umriss(o, 0.011, STRICH)
            b = bm_zyl(0.245, 0.25, 0.07, 32)
            o = obj_aus_bm(self.name + "MuetzeBand", b, m, glatt=True, parent=g, loc=(0, 0.01, 0.16))
            umriss(o, 0.009, STRICH)
            b = bm_zyl(0.15, 0.15, 0.015, 24)
            for v in b.verts:
                v.co.x *= 1.25
                if v.co.y > 0:
                    v.co.y *= 0.2
            o = obj_aus_bm(self.name + "MuetzeSchirm", b, toon(self.name + "Schirm", "#2a3048"), glatt=True, parent=g, loc=(0, -0.22, 0.135), rot=(0.25, 0, 0))
            umriss(o, 0.006, STRICH)
        elif art == "melone":
            m = toon(self.name + "Melone", farbe or "#3e3e46")
            b = bm_kugel(1.0, 32, 16, 0.215, 0.205, 0.2)
            for v in b.verts:
                v.co.z = max(v.co.z, 0.0)
            o = obj_aus_bm(self.name + "MeloneK", b, m, glatt=True, parent=g, loc=(0, 0.01, 0.17))
            umriss(o, 0.011, STRICH)
            b = bm_zyl(0.31, 0.31, 0.02, 40)
            for v in b.verts:
                d = math.hypot(v.co.x, v.co.y)
                v.co.z += 0.02 * (d / 0.31) ** 2 * (1 + 0.6 * (abs(v.co.x) / 0.31))
            o = obj_aus_bm(self.name + "MeloneKrempe", b, m, glatt=True, parent=g, loc=(0, 0.01, 0.175))
            umriss(o, 0.008, STRICH)
            b = bm_zyl(0.218, 0.218, 0.045, 32)
            obj_aus_bm(self.name + "MeloneBand", b, toon(self.name + "MBand", "#1e1e24"), glatt=True, parent=g, loc=(0, 0.01, 0.2))
        elif art == "zylinder":
            m = toon(self.name + "Zylinder", farbe or "#1e1c24")
            b = bm_zyl(0.19, 0.2, 0.42, 32)
            o = obj_aus_bm(self.name + "ZylK", b, m, glatt=True, parent=g, loc=(0, 0.02, 0.4))
            umriss(o, 0.011, STRICH)
            b = bm_zyl(0.3, 0.3, 0.02, 40)
            o = obj_aus_bm(self.name + "ZylKrempe", b, m, glatt=True, parent=g, loc=(0, 0.02, 0.19))
            umriss(o, 0.008, STRICH)
            b = bm_zyl(0.203, 0.203, 0.07, 32)
            obj_aus_bm(self.name + "ZylBand", b, toon(self.name + "ZBand", "#7a3aaa"), glatt=True, parent=g, loc=(0, 0.02, 0.24))
        elif art == "cowboy":
            m = toon(self.name + "Cowboy", farbe or "#9a6a3a")
            b = bm_kugel(1.0, 32, 16, 0.2, 0.18, 0.2)
            for v in b.verts:
                v.co.z = max(v.co.z, 0.0)
                if v.co.z > 0.15:
                    v.co.z -= 0.04 * (1 - abs(v.co.x) / 0.2)
            o = obj_aus_bm(self.name + "CowK", b, m, glatt=True, parent=g, loc=(0, 0.01, 0.18))
            umriss(o, 0.011, STRICH)
            b = bm_zyl(0.42, 0.42, 0.02, 40)
            for v in b.verts:
                d = abs(v.co.x) / 0.42
                v.co.z += 0.09 * d ** 3
                v.co.y *= 0.85
            o = obj_aus_bm(self.name + "CowKrempe", b, m, glatt=True, parent=g, loc=(0, 0.01, 0.18))
            umriss(o, 0.008, STRICH)
        elif art == "kappe":
            m = toon(self.name + "Kappe", farbe or "#3a5a8a")
            b = bm_kugel(1.0, 32, 16, 0.26, 0.25, 0.12)
            for v in b.verts:
                v.co.z = max(v.co.z, 0.0)
            o = obj_aus_bm(self.name + "KappeK", b, m, glatt=True, parent=g, loc=(0, 0.01, 0.17))
            umriss(o, 0.011, STRICH)
            b = bm_zyl(0.13, 0.13, 0.015, 24)
            for v in b.verts:
                v.co.x *= 1.4
            o = obj_aus_bm(self.name + "KappeSchirm", b, m, glatt=True, parent=g, loc=(0, -0.23, 0.17), rot=(0.15, 0, 0))
            umriss(o, 0.006, STRICH)
        elif art == "blume":
            m = toon(self.name + "Blumenhut", farbe or "#e8c890")
            b = bm_zyl(0.38, 0.38, 0.02, 40)
            o = obj_aus_bm(self.name + "BhKrempe", b, m, glatt=True, parent=g, loc=(0, 0.02, 0.2), rot=(-0.12, 0, 0))
            umriss(o, 0.008, STRICH)
            b = bm_kugel(1.0, 24, 12, 0.2, 0.19, 0.12)
            for v in b.verts:
                v.co.z = max(v.co.z, 0.0)
            o = obj_aus_bm(self.name + "BhK", b, m, glatt=True, parent=g, loc=(0, 0.02, 0.2))
            umriss(o, 0.01, STRICH)
            for k, c in enumerate(("#e0405a", "#f0f0f0", "#e0405a")):
                o = obj_aus_bm(self.name + "Blume", bm_kugel(0.05, 12, 8), toon(self.name + "Bl%d" % k, c), glatt=True, parent=g, loc=(0.12 + k * 0.05, -0.12, 0.27 - k * 0.02))
        return g

    # ---------------- Steuerung ----------------
    def gesicht(self, art):
        """neutral, froh, verschmitzt, boese, wuetend, lachen, schock, stolz, sorge"""
        mund = {"neutral": "neutral", "froh": "laecheln", "verschmitzt": "grinsen", "boese": "boese", "wuetend": "zaehne",
                "lachen": "lachen", "schock": "schock", "stolz": "grinsen", "sorge": "boese", "freude": "lachen"}[art]
        for k, o in self.muender.items():
            o.hide_render = (k != mund)
            for c in o.children_recursive:
                c.hide_render = (k != mund)
        self.mund_aktiv = mund
        # Brauen: (Drehung, Höhe) für links(+x) / rechts(-x)
        br = {"neutral": (0.0, 0.0), "froh": (0.1, 0.01), "verschmitzt": (-0.15, -0.005), "boese": (-0.45, -0.015), "wuetend": (-0.6, -0.02),
              "lachen": (0.2, 0.02), "schock": (0.25, 0.04), "stolz": (0.15, 0.02), "sorge": (0.45, 0.015), "freude": (0.15, 0.02)}[art]
        for s, ob in zip((-1, 1), self.brauen):
            # s=-1: Braue bei -x (rechts im Bild bei Frontansicht ist +x?) – innen tiefer bei Wut
            ob.rotation_euler = (0, s * br[0], 0)
            ob.location.z = 0.11 + br[1]
            if art == "verschmitzt" and s > 0:
                ob.rotation_euler = (0, 0.25, 0)
                ob.location.z = 0.13
        for ob in self.augen:
            ob.scale = (1, 1, 1)
        if art == "verschmitzt":
            for ob in self.augen:
                ob.scale = (1.1, 1, 0.55)
        if art == "lachen":
            for ob in self.augen:
                ob.scale = (1.1, 1, 0.45)
        if art == "schock":
            for ob in self.augen:
                ob.scale = (1.25, 1, 1.25)

    def pose(self, pos=None, dreh=None, huepf=0.0, lehne=0.0, lehne_seit=0.0, kopf_nick=0.0, kopf_dreh=0.0, kopf_neig=0.0,
             arm_l=(0, 0.08, 0.1), arm_r=(0, 0.08, 0.1), bein_l=(0, 0), bein_r=(0, 0), hocke=0.0):
        """arm_x = (vor, seit, beuge) in Radiant; bein = (vor, knie). l = Figur-links (+x lokal), r = -x."""
        if pos is not None:
            self.root.location = pos
        if dreh is not None:
            self.root.rotation_euler = (0, 0, dreh)
        s = self.root.scale.z
        self.huefte.location.z = 0.74 + huepf - hocke
        self.rumpf.rotation_euler = (-lehne, lehne_seit, 0)
        self.hals.rotation_euler = (-kopf_nick, kopf_neig, kopf_dreh)
        for (sp, el, ha), (vor, seit, beuge), sgn in zip(self.arme, (arm_r, arm_l), (-1, 1)):
            sp.rotation_euler = (-vor, -sgn * seit, 0)
            el.rotation_euler = (-beuge, 0, 0)
        for (hp, kn), (vor, knie) in zip(self.beine, (bein_r, bein_l)):
            hp.rotation_euler = (-vor, 0, 0)
            kn.rotation_euler = (knie, 0, 0)

    def blick_zu(self, ziel):
        p = self.root.location
        dx, dy = ziel[0] - p.x, ziel[1] - p.y
        return math.atan2(dx, -dy)

    def sichtbar(self, an):
        self.root.hide_render = not an
        for o in self.root.children_recursive:
            if o.name.startswith(self.name + "Mund_") or (o.parent and o.parent.name.startswith(self.name + "Mund_")):
                continue
            o.hide_render = not an
        if an:
            self.gesicht_neu()
        else:
            for o in self.muender.values():
                o.hide_render = True
                for c in o.children_recursive:
                    c.hide_render = True

    def gesicht_neu(self):
        for k, o in self.muender.items():
            o.hide_render = (k != self.mund_aktiv)
            for c in o.children_recursive:
                c.hide_render = (k != self.mund_aktiv)

    def hand_welt(self, r=True):
        return self.arme[0 if r else 1][2].matrix_world.translation


def toon_koerper(name, oben, unten, grenze):
    """Rumpf: oben Jacke/Hemd, unten Hose (nach Objekt-z)."""
    m = toon(name, oben)
    nt = m.node_tree
    _, basis, em, mul = TOON[name]
    tc = N(nt, 'ShaderNodeTexCoord')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, tc.outputs['Object'], sep.inputs[0])
    gt = N(nt, 'ShaderNodeMath', _operation='LESS_THAN')
    L(nt, sep.outputs['Z'], gt.inputs[0])
    gt.inputs[1].default_value = grenze
    mix = N(nt, 'ShaderNodeMix', _data_type='RGBA')
    L(nt, gt.outputs[0], mix.inputs['Factor'])
    mix.inputs[6].default_value = F(oben)
    mix.inputs[7].default_value = F(unten)
    L(nt, mix.outputs[2], mul.inputs[6])
    return m


# ---------------- Bewegungen ----------------
def gehen(fig, phase, staerke=1.0):
    """Gehzyklus (phase in Schritten). Liefert Pose-Teile."""
    a = math.sin(phase * math.pi)
    b = math.sin(phase * math.pi + math.pi)
    return dict(bein_l=(0.45 * a * staerke, max(0, 0.7 * math.sin(phase * math.pi + 0.9)) * staerke),
                bein_r=(0.45 * b * staerke, max(0, 0.7 * math.sin(phase * math.pi + math.pi + 0.9)) * staerke),
                arm_l=(-0.35 * a * staerke, 0.1, 0.2), arm_r=(-0.35 * b * staerke, 0.1, 0.2),
                huepf=0.025 * abs(math.cos(phase * math.pi)) * staerke)


def figuren_bauen():
    F_ = {}
    F_["du"] = Figur("Du", jacke="#25a596", hose="#4a3424", hut="muetze", hutfarbe="#2f4f9a", haare="#7a4420", frisur="seite",
                     tuch="#d8302a", hosentraeger="#5a3a24", knoepfe="#e8b030")
    F_["chef"] = Figur("Chef", jacke="#f6f2e8", hose="#4a3a2a", breite=1.18, hut="melone", weste="#e2ac2a", knoepfe=True, kette=True,
                       bart="schnurr", bartfarbe="#3a2a22", stock=True)
    F_["reich"] = Figur("Reich", jacke="#6a3a9e", hose="#2a1a3a", breite=1.12, hut="zylinder", weste="#f8f6f0", fliege="#c8283a",
                        monokel=True, bart="schnurr", bartfarbe="#e8e0d0", stock=True)
    # Leute am Bahnhof
    F_["cowboy"] = Figur("Cowboy", jacke="#d0682a", hose="#3a4a6a", hut="cowboy", tuch="#3a6ad0", skala=1.0)
    F_["dame"] = Figur("Dame", jacke="#3a8a5a", hose="#3a8a5a", breite=1.05, hut="blume", haare="#c8782a", frisur="dutt", schuerze=None, kragen=True, skala=0.95)
    F_["post"] = Figur("Post", jacke="#2a4a8a", hose="#2a2a3a", hut="kappe", hutfarbe="#2a4a8a", knoepfe="#e8b030", weste="#2a4a8a", skala=0.98)
    F_["opa"] = Figur("Opa", jacke="#8a7a6a", hose="#4a4038", breite=1.05, bart="voll", bartfarbe="#e8e4dc", haare="#e8e4dc", frisur="kurz", skala=0.95)
    F_["junge"] = Figur("Junge", jacke="#d8b02a", hose="#3a5a8a", hut="kappe", hutfarbe="#c8283a", skala=0.72)
    return F_
