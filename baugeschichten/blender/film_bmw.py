# Baugeschichten – Modellvideo „So wurde der BMW-Turm gebaut“ (BMW-Vierzylinder, München).
# Stil nach Jonathans Link vom 30.12. („How the Tencent Helix was designed“): ein Modell, das sich Schritt für Schritt verwandelt, ruhige
# Kamera, 1–2 Wörter Untertitel in der Bildmitte, ohne Stimme. Eigenes Bauwerk, eigene Bilder, eigene Witze (#42).
# Fakten und Quellen: baugeschichten/folge05-bmw/plan.md
#   Blender -b -P film_bmw.py -- [von] [bis]      Umgebung: AUS, SKALA, SAMPLES, NUR=1,30, NEU=1
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modellwelt import *
import modellwelt as MW
import werkzeug as _WZS; _WZS.STRUKTUR = float(os.environ.get("STRUKTUR", "0")); _WZS.FARBLOOK = float(os.environ.get("FARBLOOK", "0")); import figuren2d as _FG2; _FG2.STOFF = float(os.environ.get("STOFF", "0")); _WZS.TIEFE = float(os.environ.get("TIEFE", "0")); import takt as _TK; _TK.WOERTER = int(os.environ.get("UT_WOERTER", "3"))   # fertige Folge ohne Struktur/Farblook/Stoff/Tiefe, alte Untertitel (31.12.), damit nachgerenderte Bilder zu den alten passen

HIER = os.path.dirname(os.path.abspath(__file__))
BILDER = HIER if os.path.exists(os.path.join(HIER, "bmw_logo.png")) else os.path.join(HIER, "..", "folge05-bmw", "bilder")

# ---------- Maße (Meter), Quelle plan.md: Ø 52,3 m, 99,5 m hoch ----------
D, R = 15.0, 11.1                 # Abstand der vier Zylinder zur Mitte, Radius
EH, N_ET, EINZUG = 3.9, 19, 7     # Etagenhöhe, Zahl der Etagen, Nummer (von oben) des schmalen Technikgeschosses
OBEN = 88.0                       # Oberkante der obersten Etage
ALPHA = math.radians(117.7)       # halber Bogen, den ein Zylinder im Kleeblatt zeigt
FELD = 2 * ALPHA / 20
LAPPEN = [(D * math.cos(a), D * math.sin(a), a) for a in (0, math.pi / 2, math.pi, 1.5 * math.pi)]


def etagen_z(j):
    """Unterkante der Etage j (0 = oberste) am fertigen Platz."""
    return OBEN - (j + 1) * EH


# ======================= Bauteile =======================
def fassadenfeld(nz, cx, cy, a0, a1, r, z=0.0, mu=0, glas=1, h=EH):
    """Ein Aluminium-Feld der Fassade: Brüstung mit schrägen Kanten, schräges Fenster, Rippe links."""
    def p(a, rad, zz):
        return (cx + rad * math.cos(a), cy + rad * math.sin(a), z + zz)

    def band(z0, r0, z1, r1, m):
        l = r * (a1 - a0)
        nz.flaeche([p(a0, r0, z0), p(a1, r0, z0), p(a1, r1, z1), p(a0, r1, z1)], m, [(0, z0), (l, z0), (l, z1), (0, z1)])
    band(-0.12, r - 0.2, 0.12, r + 0.3, mu)
    band(0.12, r + 0.3, 1.25, r + 0.3, mu)
    band(1.25, r + 0.3, 1.5, r - 0.06, mu)
    band(1.5, r - 0.06, h - 0.14, r - 0.34, glas)
    w = 0.17 / r
    for s0, s1, r0 in ((a0 - w, a0 + w, 0.24),):
        q = [(s0, r - 0.36), (s0, r + r0), (s1, r + r0), (s1, r - 0.36)]
        for (b0, q0), (b1, q1) in zip(q, q[1:]):
            nz.flaeche([p(b0, q0, 1.2), p(b1, q1, 1.2), p(b1, q1, h - 0.1), p(b0, q0, h - 0.1)][::-1] if False else
                       [p(b1, q1, 1.2), p(b0, q0, 1.2), p(b0, q0, h - 0.1), p(b1, q1, h - 0.1)], mu)


def lappen_flaeche(k, r=R, loch=9.6, n=28):
    """Umriss eines Kleeblatt-Lappens (gegen den Uhrzeiger): Bogen, dann Kante am Kern."""
    cx, cy, a = LAPPEN[k]
    bogen = [(cx + r * math.cos(a - ALPHA + 2 * ALPHA * i / n), cy + r * math.sin(a - ALPHA + 2 * ALPHA * i / n)) for i in range(n + 1)]
    q = lambda s: (loch * math.cos(a) - s * loch * math.sin(a), loch * math.sin(a) + s * loch * math.cos(a))
    return bogen + [q(0.98), q(-0.98)]


def etage_mesh(M, name, einzug=False, offen=None, feld=True):
    """Eine Kleeblatt-Etage: Bodenplatte + Fassade. offen = (Lappen, von, bis): dort fehlen die Felder (Blick hinein)."""
    nz = Netz()
    r = 8.4 if einzug else R
    for k in range(4):
        gr = lappen_flaeche(k, r - 0.1)
        nz.prisma(gr, 0.0, 0.32, 3, 2, 3)
        if feld:
            cx, cy, a = LAPPEN[k]
            for i in range(20):
                if offen and k == offen[0] and offen[1] <= i < offen[2]:
                    continue
                fassadenfeld(nz, cx, cy, a - ALPHA + i * FELD, a - ALPHA + (i + 1) * FELD, r, mu=4 if einzug else 0)
    return nz.mesh(name, [M["alu"], M["glas"], M["creme"], M["beton"], M["aludunkel"]])


def turm_rund_mesh(M, etagen=19):
    """Ein einzelner, ganz runder Zylinder-Turm (für den Motor und das Zusammenschieben), Mitte im Ursprung."""
    nz = Netz()
    n = 30
    for i in range(n):
        fassadenfeld(nz, 0, 0, 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n, R)
    nz.zylinder(0, 0, R - 0.1, 0.0, 0.3, 40, 3, 2, 3)
    ring = nz.mesh("Ring", [M["alu"], M["glas"], M["creme"], M["beton"]])
    ob = viele("TurmRund", ring, [(0, 0, j * EH, 0, 1) for j in range(etagen)])
    dz = Netz()
    dz.zylinder(0, 0, R + 0.3, etagen * EH, etagen * EH + 1.1, 48, 0, 1, 0)
    dz.zylinder(0, 0, R - 0.5, etagen * EH + 1.1, etagen * EH + 1.12, 48, 1, 1)
    return ob, dz.mesh("Deckel", [M["alu"], M["dachfarbe"]])


def buero_mesh(M, name="Buero", voll=False, hell=True):
    """Offene Etage von oben: Tische und Leute ringsum am Fenster, Pflanzen (Kleeblatt oder ein voller Kreis)."""
    nz = Netz()
    T, P, S = [], [], []
    plaetze = []
    if voll:
        for i in range(16):
            plaetze.append((0, 0, 2 * math.pi * i / 16))
    else:
        for k in range(4):
            cx, cy, a = LAPPEN[k]
            for i in range(9):
                plaetze.append((cx, cy, a - ALPHA * 0.86 + 1.72 * ALPHA * i / 8))
    rnd = random.Random(4)
    for n, (cx, cy, a) in enumerate(plaetze):
        x, y = cx + (R - 2.5) * math.cos(a), cy + (R - 2.5) * math.sin(a)
        w = a + math.pi / 2
        c, s = math.cos(w), math.sin(w)
        # Tisch quer zum Fenster, Bildschirm darauf
        nz.quader(x - 0.95, x + 0.95, y - 0.45, y + 0.45, 0.72, 0.8, 0, dreh=w)
        for q in (-0.8, 0.8):
            nz.quader(x + q * c - 0.05, x + q * c + 0.05, y + q * s - 0.05, y + q * s + 0.05, 0.0, 0.72, 1)
        bx, by = x + 0.2 * math.cos(a), y + 0.2 * math.sin(a)
        nz.quader(bx - 0.42, bx + 0.42, by - 0.04, by + 0.04, 0.85, 1.35, 2, dreh=w)
        P.append((cx + (R - 3.5) * math.cos(a), cy + (R - 3.5) * math.sin(a), 0, w, 1.0))      # sitzt mit Blick nach außen
        if n % 3 == 1:
            S.append((cx + (R - 1.3) * math.cos(a + 0.16), cy + (R - 1.3) * math.sin(a + 0.16), 0, 0, rnd.uniform(0.9, 1.25)))
    tische = nz.ob(name + "Tische", [M["holz"], M["aludunkel"], M["schirm"]])
    sitz = person_mesh(name + "Sitz", M["schwarz"], sitzt=True)
    leute = viele(name + "Leute", sitz, [(x, y, z, w + math.pi, s) for x, y, z, w, s in P])
    pf = bmesh.new()
    bmesh.ops.create_icosphere(pf, subdivisions=2, radius=0.55, matrix=Matrix.Translation((0, 0, 1.05)))
    pm = bm_mesh(name + "Pfl", pf, M["laub"], True)
    pflanzen = viele(name + "Pflanzen", pm, S)
    topf = Netz()
    for (x, y, z, _, s) in S:
        topf.zylinder(x, y, 0.28 * s, 0.0, 0.6 * s, 10, 0)
    toepfe = topf.ob(name + "Toepfe", [M["creme"]])
    return [tische, leute, pflanzen, toepfe]


def kern(M, root):
    """Kern aus vier Betonröhren; außen an jeder Röhre ein Schacht mit gelber Kabine."""
    nz = Netz()
    for sx in (-1, 1):
        for sy in (-1, 1):
            nz.zylinder(sx * 4.9, sy * 4.9, 4.4, 0, 96, 36, 0, 1)
            a = math.atan2(sy, sx)
            x, y = sx * 4.9 + 4.42 * math.cos(a), sy * 4.9 + 4.42 * math.sin(a)
            nz.quader(x - 0.3, x + 0.3, y - 1.9, y + 1.9, 0.5, 93, 2, dreh=a)
    nz.quader(-5, 5, -5, 5, 0, 95.6, 0, 1)
    ob = nz.ob("Kern", [M["kernbeton"], M["creme"], M["schacht"]], root)
    kab = []
    kz = Netz()
    kz.quader(-0.5, 0.6, -1.65, 1.65, 0, 4.6, 0)
    kz.quader(0.58, 0.68, -1.2, 1.2, 1.0, 3.8, 1)
    km = kz.mesh("Kabine", [M["gelb"], M["glas"]])
    for sx in (-1, 1):
        for sy in (-1, 1):
            a = math.atan2(sy, sx)
            o = objekt("Kabine", km, root, (sx * 4.9 + 4.62 * math.cos(a), sy * 4.9 + 4.62 * math.sin(a), 0), (0, 0, a))
            kab.append(o)
    return ob, kab


def kreuz(M, root):
    nz = Netz()
    for dreh in (0, math.pi / 2):
        c, s = math.cos(dreh), math.sin(dreh)
        prof = [(-21.5, 1.6), (-9.5, 0.0), (9.5, 0.0), (21.5, 1.6), (21.5, 4.6), (9.5, 6.4), (-9.5, 6.4), (-21.5, 4.6)]
        b = 1.9
        q = lambda x, y, z: (x * c - y * s, x * s + y * c, z)
        n = len(prof)
        for i in range(n):
            (x0, z0), (x1, z1) = prof[i], prof[(i + 1) % n]
            nz.flaeche([q(x0, b, z0), q(x1, b, z1), q(x1, -b, z1), q(x0, -b, z0)], 0)
        nz.flaeche([q(x, -b, z) for x, z in prof], 0)
        nz.flaeche([q(x, b, z) for x, z in reversed(prof)], 0)
        for xx in (-15, 15):        # Ankerplatten über jedem Zylinder
            u, v, _ = q(xx, 0, 0)
            nz.zylinder(u, v, 2.6, 4.9, 6.0, 20, 1)
    return nz.ob("Kreuz", [M["rot"], M["creme"]], root)


def attika_mesh(M):
    """Geschlossenes Aluband über der obersten Etage (dort hängen später die Logos)."""
    nz = Netz()
    for k in range(4):
        cx, cy, a = LAPPEN[k]
        n = 20
        pts = [(cx + (R + 0.32) * math.cos(a - ALPHA + 2 * ALPHA * i / n), cy + (R + 0.32) * math.sin(a - ALPHA + 2 * ALPHA * i / n)) for i in range(n + 1)]
        inn = [(cx + (R - 0.5) * math.cos(a - ALPHA + 2 * ALPHA * i / n), cy + (R - 0.5) * math.sin(a - ALPHA + 2 * ALPHA * i / n)) for i in range(n + 1)]
        nz.prisma(pts, 0, 9.6, 0, zu=False)
        nz.prisma(list(reversed(inn)), 4.5, 9.6, 1, zu=False)
        for i in range(n):
            nz.flaeche([(*pts[i], 9.6), (*pts[i + 1], 9.6), (*inn[i + 1], 9.6), (*inn[i], 9.6)], 1)
        nz.prisma(lappen_flaeche(k, R - 0.4), 0, 4.5, 1, 2)
    return nz.mesh("Attika", [M["alupaneel"], M["alu"], M["creme"]])


def scheibe(name, mat, r, tiefe, rand, parent=None):
    """Runde Scheibe mit Bild (Logo), Mitte im Ursprung, Blick nach −y."""
    nz = Netz()
    seg = 64
    k = [(r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
    nz.flaeche([(x, 0, z) for x, z in k], 0, [(0.5 + x / r / 2, 0.5 + z / r / 2) for x, z in k])
    for i in range(seg):
        (x0, z0), (x1, z1) = k[i], k[(i + 1) % seg]
        nz.flaeche([(x0, 0, z0), (x0, tiefe, z0), (x1, tiefe, z1), (x1, 0, z1)], 1)
    nz.flaeche([(x, tiefe, z) for x, z in reversed(k)], 1)
    return nz.ob(name, [mat, rand], parent)


class Tuch:
    """Rechteckiges Stofftuch (Logo aus Leinwand), entrollt sich von oben und weht leicht. Oberkante bei z = 0, Blick nach −y."""

    def __init__(self, name, mat, b, h, parent):
        self.b, self.h, self.n = b, h, 28
        nz = Netz()
        nz.gitter(lambda u, v: ((u - 0.5) * b, 0, -h * (1 - v)), self.n, self.n, 0)
        self.ob = nz.ob(name, [mat], parent)
        ro = Netz()
        ro.stange((-b / 2 - 0.4, 0, 0), (b / 2 + 0.4, 0, 0), 0.22, 10, 0)
        self.stange = ro.ob(name + "Stange", [mat if False else MAT["holz"]], parent)

    def setze(self, auf, t, wind=1.0):
        n = self.n
        co = np.empty((len(self.ob.data.vertices), 3), np.float32)
        i = 0
        for j in range(n + 1):
            v = j / n
            for k in range(n + 1):
                u = k / n
                tief = (1 - v) * auf
                w = wind * tief * (0.75 * math.sin(2.1 * t * 2 + u * 5.0 + tief * 4.0) + 0.35 * math.sin(3.3 * t * 2 + u * 9 - tief * 6))
                co[i] = ((u - 0.5) * self.b * (1 - 0.02 * tief), -0.25 - 0.55 * w - 0.5 * wind * tief, -self.h * tief)
                i += 1
        self.ob.data.vertices.foreach_set('co', co.ravel())
        self.ob.data.update()


def frauenkirche(M, root):
    """Vereinfachte Frauenkirche: Backsteinschiff mit steilem Dach, zwei Türme mit runden Hauben (98,6 m)."""
    nz = Netz()
    nz.quader(-19, 19, 12, 105, 0, 33, 0, 1)
    dach = [(-20, 33), (0, 58), (20, 33)]
    nz.flaeche([(-20, 11, 33), (-20, 106, 33), (0, 106, 58), (0, 11, 58)][::-1], 1)
    nz.flaeche([(20, 11, 33), (20, 106, 33), (0, 106, 58), (0, 11, 58)], 1)
    for y in (11.5, 105.5):
        nz.flaeche([(x, y, z) for x, z in dach], 0)
        nz.flaeche([(x, y, z) for x, z in reversed(dach)], 0)
    for x in (-12.5, 12.5):
        nz.quader(x - 6.2, x + 6.2, 0, 12.4, 0, 72, 0, 3)
        nz.quader(x - 6.6, x + 6.6, -0.4, 12.8, 71.5, 73, 3, 3)
        nz.zylinder(x, 6.2, 5.4, 73, 82, 8, 0, 3)
    ob = nz.ob("Frauenkirche", [M["backstein"], M["ziegel"], M["creme"], M["creme"]], root)
    for x in (-12.5, 12.5):
        prof = [(5.7, 82), (6.4, 84.2), (6.3, 87.0), (5.2, 90.0), (3.2, 92.4), (1.4, 94.0), (0.55, 95.2), (0.4, 97.6), (0.02, 98.6)]
        bm = bm_lathe(prof, 32)
        o = objekt("Haube", bm_mesh("Haube", bm, M["kupfer"], True), root, (x, 6.2, 0))
    return ob


def olympia(M, root):
    """Olympiapark: Zeltdach über dem Stadion, Olympiaturm (291 m), Flammenschale. Mitte im Ursprung."""
    masten = [(-92, 34, 45), (-58, 58, 52), (-14, 70, 56), (34, 64, 52), (76, 44, 45), (104, 14, 36)]

    def hoehe(x, y):
        z = 9.0
        for mx, my, h in masten:
            d = math.hypot(x - mx, (y - my) * 1.15)
            z += (h - 9) * (0.55 * math.exp(-d / 26.0) + 0.45 * math.exp(-(d / 13.0) ** 1.4))
        return min(z, 60)
    nz = Netz()
    nu, nv = 120, 34

    def zelt(u, v):
        a = math.radians(158 - 172 * u)
        rx, ry = 112 - 46 * v, 78 - 40 * v
        rand = 9.5 * abs(math.sin(math.pi * 7 * u)) * (abs(v - 0.5) * 2) ** 3
        rx, ry = rx - rand * (1 if v < 0.5 else -1), ry - rand * (1 if v < 0.5 else -1)
        x, y = rx * math.cos(a), ry * math.sin(a)
        return (x, y, hoehe(x, y))
    nz.gitter(zelt, nu, nv, 0, (300, 48))
    nz.ob("Zelt", [M["zelt"]], root, verbinden=False)
    st = Netz()
    for mx, my, h in masten:
        fuss, kopf = Vector((mx * 1.30, my * 1.34 + 6, 0)), Vector((mx * 1.20, my * 1.24 + 4, h + 24))
        st.stange(fuss, kopf, 1.0, 10, 0)
        for dx in (-9, 0, 9):                  # Seile vom Mastkopf zur Dachspitze und zu beiden Seiten
            q = Vector((mx + dx, my, hoehe(mx + dx, my)))
            st.stange(kopf, q, 0.24, 5, 0)
        st.stange(kopf, (mx * 1.55, my * 1.75 + 12, 0), 0.24, 5, 0)
    # Stadion: Rasen, Laufbahn, Ränge
    ell = lambda a, b, z, n=64: [(a * math.cos(2 * math.pi * k / n), b * math.sin(2 * math.pi * k / n)) for k in range(n)]
    st.prisma(ell(58, 38, 0), 0.0, 0.5, 2, 2)
    st.prisma(ell(46, 27, 0), 0.5, 0.62, 1, 1)
    n = 64
    for k in range(8):
        a0, a1, z0, z1 = 60 + k * 4.4, 64.4 + k * 4.4, 0.8 + k * 2.0, 2.8 + k * 2.0
        g0, g1 = ell(a0, a0 - 20, 0), ell(a1, a1 - 20, 0)
        for i in range(n):
            j = (i + 1) % n
            st.flaeche([(*g0[i], z1), (*g1[i], z1), (*g1[j], z1), (*g0[j], z1)][::-1], 3)
            st.flaeche([(*g0[i], z0), (*g0[j], z0), (*g0[j], z1), (*g0[i], z1)][::-1], 3)
    st.ob("Stadion", [M["alu"], M["rasen2"], M["laufbahn"], M["creme"]], root)
    # Zuschauer als bunte Punkte
    pz = Netz()
    pz.quader(-0.42, 0.42, -0.35, 0.35, 0, 1.25, 0)
    pz.quader(-0.24, 0.24, -0.22, 0.22, 1.25, 1.75, 0)
    basis = pz.mesh("Zuschauer", [M["bunt"]])
    rnd = random.Random(8)
    orte, farben = [], []
    for k in range(8):
        a = 62.6 + k * 4.4
        m = int(190 + 12 * k)
        for i in range(m):
            if rnd.random() < 0.16:
                continue
            w = 2 * math.pi * (i + rnd.random() * 0.4) / m
            orte.append((a * math.cos(w), (a - 20) * math.sin(w), 2.8 + k * 2.0, w, 1.0))
            farben.append(rnd.choice(["#e8564a", "#f3b53a", "#3f8fd2", "#ffffff", "#53a867", "#f1d7bd", "#8a5fc0", "#f4f0e4"]))
    viele("Zuschauer", basis, orte, farben=farben, parent=root)
    # Olympiaturm
    tz = Netz()
    tx, ty = 40, 190
    prof = [(8.2, 0), (6.4, 30), (5.2, 90), (4.6, 180)]
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
        tz.zylinder(tx, ty, r0, z0, z1, 28, 0, r1=r1)
    for r0, r1, z0, z1, m in ((5, 11.5, 174, 180, 1), (11.5, 12.2, 180, 183, 2), (12.2, 11.8, 183, 184.2, 1), (9.4, 9.8, 186, 191, 2), (10.2, 10.2, 191, 192.2, 1),
                              (7.0, 6.6, 193, 199, 1), (2.6, 2.2, 199, 226, 3), (1.7, 1.4, 226, 250, 4), (1.1, 0.8, 250, 272, 3), (0.5, 0.3, 272, 291, 4)):
        tz.zylinder(tx, ty, r0, z0, z1, 32 if r0 > 3 else 14, m, 1 if r0 > 3 else m, r1=r1)
    tz.ob("Olympiaturm", [M["turmbeton"], M["creme"], M["glasdunkel"], M["rot"], M["weiss"]], root)
    # Flammenschale
    fz = Netz()
    fz.stange((-66, -52, 0), (-66, -52, 16), 0.7, 10, 0)
    fz.zylinder(-66, -52, 1.2, 16, 18.4, 20, 0, 0, 0, r1=4.2)
    fz.ob("Schale", [M["gold"]], root)
    fl = []
    for k, (s, f) in enumerate(((1.0, "#ff8a2a"), (0.72, "#ffc23a"), (0.42, "#fff0a8"))):
        bm = bm_kugel(1.0, 24, 16)
        for v in bm.verts:
            h = (v.co.z + 1) / 2
            q = (1 - h) ** 0.55 * (0.55 + 0.6 * math.sin(math.pi * min(1, h * 1.25)))
            v.co = Vector((v.co.x * q, v.co.y * q, h * 2.9))
        o = objekt("Flamme%d" % k, bm_mesh("Flamme%d" % k, bm, WZ.emission("FlammeM%d" % k, F(f), 1.0), True), root, (-66, -52 - k * 0.05, 18.0), skala=3.5 * s)
        fl.append((o, 3.5 * s))
    # Fahnen
    fah = Netz()
    farb = [5, 6, 7, 8, 5, 6, 7, 8, 5]
    for k in range(9):
        x = -48 + k * 12
        fah.stange((x, -62, 0), (x, -62, 17), 0.16, 6, 0)
        fah.gitter(lambda u, v, x=x: (x + 0.2 + u * 5.4, -62 + 0.5 * math.sin(u * 5 + x), 12.8 + v * 3.6 - u * 0.4), 10, 3, farb[k])
    fah.ob("Fahnen", [M["alu"], M["weiss"], M["weiss"], M["weiss"], M["weiss"], M["rot"], M["gelb"], M["blau"], M["gruen"]], root)
    return fl


def muesli(M, root):
    """Riesige Müslischüssel (oben 41 m breit) – daraus wird das Museum."""
    prof = [(0.02, 0.0), (9.6, 0.0), (10.4, 0.5), (11.6, 2.4), (14.6, 7.4), (18.2, 13.4), (20.4, 18.2), (20.6, 19.0), (20.2, 19.2), (19.6, 18.6), (17.4, 13.4)]
    schale = objekt("Schale", bm_mesh("SchaleM", bm_lathe(prof, 72), M["alupaneel2"], True), root)
    b = Netz()
    b.zylinder(0, 0, 19.0, 16.8, 17.0, 64, 0, 0)
    milch = b.ob("Milch", [M["milch"]], root)
    rnd = random.Random(3)
    rg = bm_mesh("Ringe", bm_torus(1.15, 0.52, 18, 10), M["muesli"], True)
    orte = []
    while len(orte) < 46:
        r, a = 17.0 * math.sqrt(rnd.random()), rnd.random() * 2 * math.pi
        x, y = r * math.cos(a), r * math.sin(a)
        if all(math.hypot(x - o[0], y - o[1]) > 2.7 for o in orte):
            orte.append((x, y, 17.15, rnd.random() * 6, rnd.uniform(0.85, 1.1)))
    ringe = viele("Muesliringe", rg, orte)
    ringe.parent = root
    ern = []
    for k in range(5):
        a, r = k * 2.4, 4.0 + 2.6 * k
        bm = bm_kugel(1.5, 20, 12, 1, 1, 0.9)
        ern.append(objekt("Beere", bm_mesh("Beere%d" % k, bm, M["erdbeer"] if k % 2 else M["blaubeer"], True), root, (r * math.cos(a), r * math.sin(a), 17.6)))
    lo = Netz()
    lo.balken((4, -3, 17.5), (30, -20, 34), 2.6, 0.7, 0)
    loeffel = lo.ob("Loeffel", [M["alu"]], root)
    lb = objekt("Laffe", bm_mesh("Laffe", bm_kugel(1.0, 28, 16, 5.0, 3.4, 1.1), M["alu"], True), root, (2.0, -1.6, 17.0), (0, 0, math.radians(-33)))
    dach = Netz()
    dach.zylinder(0, 0, 20.3, 18.3, 19.1, 72, 0, 0)
    dk = dach.ob("Museumsdach", [M["alupaneel2"]], root)
    lg = scheibe("DachLogo", M["logo"], 13.0, 0.4, M["alu"], root)
    lg.rotation_euler = (math.radians(-90), 0, 0)
    lg.location = (0, 0, 19.32)
    return dict(essen=[milch, ringe, loeffel, lb] + ern, museum=[dk, lg], schale=schale)


def kran(M, root, h=122, l=58):
    """Turmdrehkran (gelb), Ausleger dreht sich."""
    nz = Netz()
    b = 1.1
    for z in range(0, int(h), 4):
        for sx, sy, tx, ty in ((-b, -b, b, -b), (b, -b, b, b), (b, b, -b, b), (-b, b, -b, -b)):
            nz.stange((sx, sy, z), (tx, ty, z + 4), 0.11, 4, 0)
            nz.stange((sx, sy, z), (sx, sy, z + 4), 0.18, 4, 0)
    nz.quader(-4, 4, -4, 4, 0, 1.2, 1)
    nz.ob("Mast", [M["gelb"], M["beton"]], root)
    dreh = leer("KranDreh", root, (0, 0, h))
    az = Netz()
    az.quader(-1.4, 1.4, -1.4, 1.4, -0.5, 2.2, 0)
    az.quader(0.9, 2.9, -2.6, -0.6, -1.8, 0.9, 1)
    for x in range(-18, l, 4):
        for (y0, z0, y1, z1) in ((-0.9, 0, -0.9, 0), (0.9, 0, 0.9, 0), (0, 1.9, 0, 1.9)):
            az.stange((x, y0, z0 + 1.2), (x + 4, y1, z1 + 1.2), 0.14, 4, 0)
        az.stange((x, -0.9, 1.2), (x + 2, 0, 3.1), 0.08, 4, 0)
        az.stange((x + 2, 0, 3.1), (x + 4, -0.9, 1.2), 0.08, 4, 0)
        az.stange((x, 0.9, 1.2), (x + 2, 0, 3.1), 0.08, 4, 0)
        az.stange((x + 2, 0, 3.1), (x + 4, 0.9, 1.2), 0.08, 4, 0)
    az.quader(-19, -14, -1.3, 1.3, -1.6, 1.4, 2)
    az.stange((0, 0, 2), (0, 0, 9), 0.25, 6, 0)
    az.stange((0, 0, 9), (l * 0.62, 0, 3.1), 0.08, 4, 2)
    az.stange((0, 0, 9), (-16, 0, 2.6), 0.08, 4, 2)
    az.ob("Ausleger", [M["gelb"], M["glas"], M["beton"]], dreh)
    return dreh


def eiszapfen(M, root):
    """Riesiger Eiszapfen an einem Stück Dachrinne mit Schnee; wächst von oben nach unten (Skalierung z)."""
    prof = [(11.5, 0.0)]
    for k in range(1, 41):
        u = k / 40
        r = 11.5 * (1 - u) ** 0.8 * (1 + 0.075 * math.sin(u * 46) + 0.05 * math.sin(u * 19 + 1)) + 0.05
        prof.append((r, -74.0 * u))
    bm = bm_lathe(prof, 44)
    for v in bm.verts:
        a = math.atan2(v.co.y, v.co.x)
        f = 1 + 0.07 * math.sin(3 * a + v.co.z * 0.09) + 0.05 * math.sin(7 * a)
        v.co.x *= f
        v.co.y *= f
    zapfen = objekt("Eiszapfen", bm_mesh("EiszapfenM", bm, M["eis"], True), root, (0, 0, OBEN))
    rz = Netz()
    rz.quader(-19, 19, -12, 12, 0, 3.2, 0)
    rinne = rz.ob("Dachkante", [M["holzdunkel"]], root, (0, 0, OBEN + 0.2))
    rnd = random.Random(5)
    b2 = bmesh.new()
    for i in range(26):
        kg = bmesh.ops.create_icosphere(b2, subdivisions=3, radius=rnd.uniform(5.5, 8.5))
        x, y = rnd.uniform(-15, 15), rnd.uniform(-7, 7)
        for v in kg['verts']:
            v.co.z *= 0.55
            v.co += Vector((x, y, 4.4))
    schnee = objekt("Schnee", bm_mesh("SchneeM", b2, M["schnee"], True), root, (0, 0, OBEN + 0.2))
    return zapfen


def waescheleine(M, root):
    """Zwei Pfosten, Seil, Wäscheklammern, dazu Socke und T-Shirt – an der Leine hängen gleich vier Türme."""
    nz = Netz()
    for x in (-74, 74):          # Pfosten der Leine
        nz.zylinder(x, 0, 1.7, 0, 124, 16, 0, 0, r1=1.3)
        nz.balken((x - 9, 0, 118.5), (x + 9, 0, 118.5), 2.0, 2.0, 0)
        nz.stange((x, 0, 104), (x + 8, 0, 118), 0.7, 8, 0)
        nz.stange((x, 0, 104), (x - 8, 0, 118), 0.7, 8, 0)
    seil = lambda x: 116.5 - 9.5 * (1 - (x / 74.0) ** 2)
    pts = [(-74 + 148 * k / 40) for k in range(41)]
    for a, b in zip(pts, pts[1:]):
        nz.stange((a, 0, seil(a)), (b, 0, seil(b)), 0.34, 7, 1)
    nz.ob("Leine", [M["holz"], M["weiss"]], root)

    def klammer(x):
        kz = Netz()
        for s in (-1, 1):
            kz.balken((0, s * 0.95, -5.0), (0, s * 0.42, 1.2), 1.5, 0.75, 0)
            kz.balken((0, s * 0.42, 1.2), (0, s * 1.25, 5.2), 1.5, 0.75, 0)
        kz.stange((-0.95, 0, 1.0), (0.95, 0, 1.0), 0.75, 12, 1)
        return kz
    return seil, klammer


# ======================= Szene =======================
MAT = {}


def bauen():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    AKTIV["coll"] = None
    sc = bpy.context.scene
    render_einstellungen(sc)
    A = {"sc": sc, "K": Kamera(sc), "himmel": Himmel(sc)}
    M = MAT
    M.update(alu=matt("Alu", "#cfd6dd", 0.42, 0.5, 0.25), aludunkel=matt("AluDunkel", "#8b97a3", 0.5, 0.4, 0.2),
             glas=matt("Glas", "#4a6d94", 0.12, 0.8), glasdunkel=matt("GlasDunkel", "#38506b", 0.12, 0.8),
             creme=matt("Creme", "#f4eeda"), beton=matt("Beton", "#c9ccd0"), weiss=matt("Weiss", "#ffffff"), schwarz=matt("Schwarz", "#17181c", 0.6, 0.3),
             rot=matt("Rot", "#dd4b36", 0.55, 0.35), gelb=matt("Gelb", "#f5b820", 0.55, 0.35), blau=matt("Blau", "#2f7fc4", 0.55, 0.35), gruen=matt("Gruen", "#57a95b"),
             gold=matt("Gold", "#e8b64a", 0.35, 0.6, 0.5), holz=matt("Holz", "#d9b27c"), holzdunkel=matt("HolzDunkel", "#a8794a"),
             schirm=matt("Schirm", "#2b3440", 0.3, 0.6), schacht=matt("Schacht", "#5e6872"), milch=matt("Milch", "#ffffff", 0.35, 0.5),
             muesli=matt("Muesli", "#e7a94e", 0.75), erdbeer=matt("Erdbeer", "#e0483f", 0.4, 0.5), blaubeer=matt("Blaubeer", "#4a5fa8", 0.5, 0.4),
             eis=matt("Eis", "#b5dff2", 0.1, 0.9), schnee=matt("Schnee", "#fdfeff"), laufbahn=matt("Laufbahn", "#d8694a"),
             rasen2=matt("Rasen2", "#79bd5c"), kupfer=matt("Kupfer", "#7db8a3", 0.6, 0.3), ziegel=matt("Ziegel", "#c1583f"),
             turmbeton=matt("Turmbeton", "#dfe3e6"), asphalt=matt("Asphalt", "#868f98"), gehweg=matt("Gehweg", "#e6e6de"), wand=matt("Studiowand", "#4a5566"),
             boden=matt("Studioboden", "#b9a68c"), farbe=matt("Wandfarbe", "#ff8f5a"), putz=matt("Putz", "#f3f1ea"), bunt=eigenfarbe("Bunt"), lack=eigenfarbe("Lack", 0.35, 0.6),
             reifen=matt("Reifen", "#22252a"), licht=matt("Licht", "#fff6d8", leucht=0.6))
    M["laub"] = laub()
    M["dachfarbe"] = matt("Dachfarbe", "#f4eeda")
    M["kernbeton"] = glasfassade("KernBeton", 2.3, EH, 0.05, 0.12, ("#c3c8ce", "#ccd1d6", "#d6dade"), "#aeb5bc", 0.8, 0.2, 0.2)
    M["alupaneel"] = glasfassade("AluPaneel", 2.28, 4.8, 0.12, 0.14, ("#c6ced6", "#cfd7de", "#d9e0e6"), "#a5afb9", 0.42, 0.5, 0.3)
    M["alupaneel2"] = matt("Schuessel", "#d9dfe5", 0.35, 0.55, 0.25)
    M["zelt"] = glasfassade("Zeltdach", 3.0, 3.0, 0.16, 0.16, ("#b9cfdd", "#cddee8", "#e2eef4"), "#8fa5b5", 0.15, 0.7, 0.6)
    M["backstein"] = fenster("Backstein", "#b9583f", ("#4b3a3c", "#5a4648"), 5.2, 24.0, 1.7, 15.0, None, 0, -3.0, streu=0.06)
    M["logo"] = bildmat("Logo", os.path.join(BILDER, "bmw_logo.png"), 0.4, 0.4)
    M["logotuch"] = bildmat("LogoTuch", os.path.join(BILDER, "bmw_logo_stoff.png"), 0.9, 0.05)
    M["zettel"] = bildmat("Zettel", os.path.join(BILDER, "strafzettel.png"), 0.85, 0.05)
    M["klappe"] = bildmat("Klappe", os.path.join(BILDER, "filmklappe.png"), 0.7, 0.1)

    # ---------- Welt ----------
    welt = leer("Welt")
    bz = Netz()
    bz.flaeche([(-6000, -6000, 0), (6000, -6000, 0), (6000, 6000, 0), (-6000, 6000, 0)], 0)
    bz.ob("Rasen", [fleckig("Rasen", "#9fce7d", "#b4dc90", 0.008, detail=3.0)], welt)
    pz = Netz()
    n = 72
    kreis = lambda r, x=0, y=0: [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n)) for k in range(n)]
    pz.prisma(kreis(47), 0.0, 0.14, 1, 1)
    pz.prisma(kreis(44), 0.0, 0.2, 0, 0)
    for r in (38, 32):
        for k in range(n):
            a, b, c, d = kreis(r)[k], kreis(r)[(k + 1) % n], kreis(r + 0.35)[(k + 1) % n], kreis(r + 0.35)[k]
            pz.flaeche([(*a, 0.215), (*b, 0.215), (*c, 0.215), (*d, 0.215)][::-1], 1)
    pz.ob("Platz", [M["creme"], M["gehweg"]], welt)
    sz = Netz()
    strasse(sz, [(-1600, -112), (1600, -112)], 24)
    strasse(sz, [(-118, -100), (-118, 900)], 14, 0.05)
    strasse(sz, [(150, -100), (150, 900)], 14, 0.05)
    strasse(sz, [(-118, 150), (900, 150)], 12, 0.04)
    strasse(sz, [(60, -124), (60, -900)], 14, 0.05)
    sz.ob("Strassen", [M["asphalt"], M["weiss"], M["gehweg"]], welt)
    wege = Netz()
    for pts in ([(44, 6), (90, 18), (143, 20)], [(-44, -10), (-80, -24), (-111, -26)], [(-12, 44), (-20, 90), (-10, 143)], [(10, -44), (24, -76), (36, -98)]):
        strasse(wege, pts, 5.0, 0.03, 0, 0, 0, rand=0.3, mitte=False)
    wege.ob("Wege", [M["creme"]], welt)

    def frei(x, y, hx, hy):
        if -150 < x < 175 and -140 < y < 185:
            return True
        if -340 < x < 330 and -520 < y < -112:
            return True          # freie Sicht für die Kamera
        if -900 < x < -100 and -520 < y < 560:
            return True          # Olympiapark
        if abs(y + 112) < hy + 22:
            return True
        if (abs(x + 118) < hx + 14 or abs(x - 150) < hx + 14) and y > -112:
            return True
        if abs(x - 60) < hx + 14 and y < -112:
            return True
        if abs(y - 150) < hy + 12 and -118 < x < 900:
            return True
        return math.hypot(x, y) > 2300
    A["stadt"] = Stadt("Stadt", -2200, 2200, -2000, 2200, frei, seed=11, hoch=lambda x, y: 15 + 13 * (noise.noise(Vector((x * 0.004, y * 0.004, 3))) + 0.5), mats=stadt_mats())
    # Bäume im Park rund um den Platz und im Olympiapark
    rnd = random.Random(21)
    baeume = [baum_mesh(k, M["holzdunkel"], M["laub"], 2) for k in range(4)]
    orte = [[], [], [], []]
    BOWL = (64, -46)

    def platz_ok(x, y):
        if -32 < x < 12 and -108 < y < -46:
            return False                    # freier Blick auf den Schluss-Gag
        if any(math.hypot(x - 6 - 60 * u, y + 8 + 62 * u + 14 * math.sin(math.pi * u)) < 7 for u in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0)):
            return False                    # Stiel des Kleeblatts
        if math.hypot(x, y) < 53 or math.hypot(x - BOWL[0], y - BOWL[1]) < 29:
            return False
        if abs(y + 112) < 18 or abs(x + 118) < 12 or abs(x - 150) < 12 or (abs(y - 150) < 11 and x > -118) or (abs(x - 60) < 12 and y < -112):
            return False
        for (x0, y0, x1, y1) in ((44, 6, 90, 18), (90, 18, 143, 20), (-44, -10, -80, -24), (-80, -24, -111, -26), (-12, 44, -20, 90), (-20, 90, -10, 143), (10, -44, 24, -76), (24, -76, 36, -98)):
            d = Vector((x1 - x0, y1 - y0))
            u = klemme(((x - x0) * d.x + (y - y0) * d.y) / d.length_squared)
            if math.hypot(x - x0 - u * d.x, y - y0 - u * d.y) < 6.5:
                return False
        return True
    while sum(map(len, orte)) < 210:
        x, y = rnd.uniform(-108, 140), rnd.uniform(-95, 138)
        k = rnd.randrange(4)
        if platz_ok(x, y) and noise.noise(Vector((x * 0.03, y * 0.03, 1.5))) > -0.15:
            orte[k].append((x, y, 0, rnd.random() * 6.3, rnd.uniform(0.75, 1.25)))
    OX, OY = -420, -30
    while sum(map(len, orte)) < 1100:
        x, y = rnd.uniform(-880, -130), rnd.uniform(-480, 540)
        if abs(y + 112) < 18 or ((x - OX) / 150) ** 2 + ((y - OY) / 122) ** 2 < 1 or math.hypot(x - OX - 40, y - OY - 190) < 26:
            continue
        if noise.noise(Vector((x * 0.011, y * 0.011, 7))) > -0.02:
            orte[rnd.randrange(4)].append((x, y, 0, rnd.random() * 6.3, rnd.uniform(0.9, 1.6)))
    n0 = sum(map(len, orte))
    while sum(map(len, orte)) < n0 + 150:           # lockere Bäume südlich der Ringstraße
        x, y = rnd.uniform(-330, 320), rnd.uniform(-500, -140)
        if abs(x - 60) < 14 or (abs(x) < 95 and y > -330):
            continue
        orte[rnd.randrange(4)].append((x, y, 0, rnd.random() * 6.3, rnd.uniform(0.9, 1.4)))
    # Straßenbäume entlang der Stadtblöcke
    for (cx, cy, bx, by) in A["stadt"].bloecke:
        if math.hypot(cx, cy) > 900:
            continue
        for s in (-1, 1):
            for q in (-0.3, 0.1, 0.4):
                if rnd.random() < 0.8:
                    orte[rnd.randrange(4)].append((cx + q * bx, cy + s * (by / 2 + 1.6), 0, rnd.random() * 6.3, rnd.uniform(0.6, 0.95)))
    for k in range(4):
        viele("Baeume%d" % k, baeume[k], orte[k], parent=welt)
    # Alpen im Süden (schon mit Dunst eingefärbt)
    az = Netz()
    for lage, (rad, h0, h1, m) in enumerate(((6400, 330, 330, 0), (5600, 160, 210, 1))):
        def berg(u, v, rad=rad, h0=h0, h1=h1, lage=lage):
            a = math.radians(-128 + 76 * 2 * u * 1.0)
            h = h0 + h1 * (noise.fractal(Vector((u * 26, lage * 5.0, 0.3)), 1.0, 2.0, 4) + 0.25)
            return (rad * math.sin(a + math.radians(52)), -rad * math.cos(a + math.radians(52)), max(0, h) * v)
        az.gitter(berg, 150, 4, m, glatt=False)
    az.ob("Alpen", [matt("Alpen1", "#cfe0ef", 1, 0, nebel=False, leucht=0.35), matt("Alpen2", "#bcd3e6", 1, 0, nebel=False, leucht=0.3)], welt)
    wm = wolkenmat()
    A["wolken"] = []
    for k in range(17):
        w, rad = math.radians(k * 21.2 + rnd.uniform(-6, 6)), rnd.uniform(2700, 3300)
        x, y = rad * math.cos(w), rad * math.sin(w)
        o = objekt("Wolke%d" % k, wolke_mesh(k, wm), welt, (x, y, rnd.uniform(250, 560)), (0, 0, w + math.pi / 2), rnd.uniform(170, 330))
        A["wolken"].append((o, x, y))
    # Autos auf den Straßen
    am = [auto_mesh("Auto%d" % k, [M["lack"], M["glasdunkel"], M["reifen"], M["licht"]]) for k in range(1)][0]
    A["autos"] = []
    k = 0
    for quer, r, v, n in ((-103.3, -1, 14, 9), (-108.7, -1, 12, 9), (-115.3, 1, 13, 9), (-120.7, 1, 15, 9)):
        for i in range(n):
            o = viele("Fahrt%d" % k, am, [(0, 0, 0, 0, 1.0)], farben=[AUTOFARBEN[(k * 7) % len(AUTOFARBEN)]], parent=welt)
            A["autos"].append((o, "x", quer, r, i * 1400.0 / n + (k * 37) % 60, v))
            k += 1
    for quer, r, v, n in ((-121.3, -1, 11, 4), (-114.7, 1, 11, 4), (146.7, -1, 12, 4), (153.3, 1, 12, 4)):
        for i in range(n):
            o = viele("FahrtN%d" % k, am, [(0, 0, 0, 0, 1.0)], farben=[AUTOFARBEN[(k * 5 + 2) % len(AUTOFARBEN)]], parent=welt)
            A["autos"].append((o, "y", quer, r, i * 800.0 / n + (k * 41) % 70, v))
            k += 1
    # Spaziergänger
    A["draussen"] = [o for o in welt.children if o.name.startswith(("Baeume", "Fahrt"))]
    A["leute"] = Leute("Mensch", M["schwarz"], [([(44, 6, 0.1), (90, 18, 0.1), (143, 20, 0.1)], 1.3, k / 7, 1.0) for k in range(7)]
                       + [([(-44, -10, 0.1), (-80, -24, 0.1), (-111, -26, 0.1)], 1.2, k / 6, 1.0) for k in range(6)]
                       + [([(41 * math.cos(a + q), 41 * math.sin(a + q), 0.2) for q in (0, 0.5, 1.0, 1.5, 2.0)], 1.25, (k * 0.37) % 1, 1.0) for k, a in enumerate([i * 0.45 for i in range(14)])], welt)

    # ---------- Gruppen ----------
    G = A["g"] = {}

    def gruppe(name, loc=(0, 0, 0)):
        G[name] = leer("G_" + name, None, loc)
        return G[name]
    # 1) Vier runde Türme (Motor, Zusammenschieben, Wäscheleine)
    turm, deckel = turm_rund_mesh(M)
    tm = turm.data
    bpy.data.objects.remove(turm)
    A["tuerme"], A["deckel"], A["innen"] = [], [], []
    g = gruppe("tuerme")
    bu = buero_mesh(M, "BueroRund", voll=True)
    for k in range(4):
        e = leer("Turm%d" % k, g)
        objekt("TurmK%d" % k, tm, e)
        A["deckel"].append(objekt("Deckel%d" % k, deckel, e))
        inn = leer("Innen%d" % k, e, (0, 0, 18 * EH + 0.32))
        for o in bu:
            q = o.copy()
            WZ.coll().objects.link(q)
            q.parent = inn
        A["innen"].append(inn)
        A["tuerme"].append(e)
    for o in bu:
        bpy.data.objects.remove(o)
    g = gruppe("bohrung")          # Ringe im Boden, aus denen die Kolben kommen
    A["bohrung"] = []
    for k in range(4):
        rz = Netz()
        for i in range(48):
            a0, a1 = 2 * math.pi * i / 48, 2 * math.pi * (i + 1) / 48
            for r0, r1, z0, z1, m in ((R + 0.7, R + 2.6, 0.9, 0.9, 0), (R + 2.6, R + 2.6, 0.9, 0.0, 0), (R + 0.7, R + 0.7, 0.0, 0.9, 1)):
                p = lambda a, r, z: (r * math.cos(a), r * math.sin(a), z)
                rz.flaeche([p(a0, r0, z0), p(a0, r1, z1), p(a1, r1, z1), p(a1, r0, z0)], m)
        A["bohrung"].append(rz.ob("Bohrung%d" % k, [M["rot"], M["schacht"]], g))
    A["puff"] = []
    pm = wolkenmat("Puff", "#ffffff", "#dfe6ec")
    for k in range(8):
        A["puff"].append(objekt("Puff%d" % k, wolke_mesh(40 + k, pm), g))
    g = gruppe("klee")             # Stiel für das Kleeblatt
    kz = Netz()
    M["klee"] = matt("Klee", "#4fae4a")
    stiel = [(6 + 60 * u + 0 * u, -8 - 62 * u - 14 * math.sin(math.pi * u), 0) for u in [k / 24 for k in range(25)]]
    A["stiel"] = []
    for i in range(24):
        qz = Netz()
        qz.balken((stiel[i][0], stiel[i][1], 1.2), (stiel[i + 1][0] + 0.2, stiel[i + 1][1] - 0.2, 1.2), 3.6 - 0.03 * i, 1.8, 0)
        A["stiel"].append(qz.ob("Stiel%d" % i, [M["klee"]], g))
    # 2) Wäscheleine
    g = gruppe("leine")
    seil, klammer = waescheleine(M, g)
    A["seil"] = seil
    A["haenger"] = []
    for k, x in enumerate((-36.6, -12.2, 12.2, 36.6)):
        e = leer("Haenger%d" % k, g, (x, 0, seil(x)))
        objekt("TurmH%d" % k, tm, e, (0, 0, -5.5 - 19 * EH - 1.1))
        objekt("DeckelH%d" % k, deckel, e, (0, 0, -5.5 - 19 * EH - 1.1))
        klammer(0).ob("Klammer%d" % k, [M["holz"], M["alu"]], e, (0, 0, 0))
        A["haenger"].append(e)
    for k, x in enumerate((-58.5, 59.5)):        # Socke und T-Shirt
        e = leer("Waesche%d" % k, g, (x, 0, seil(x)))
        klammer(0).ob("KlammerW%d" % k, [M["holz"], M["alu"]], e)
        wz = Netz()
        if k == 0:
            um = [(-4, 0), (4, 0), (4, -20), (9.5, -26), (9.5, -31), (4, -33), (-2, -30), (-4, -24)]
        else:
            um = [(-3, 0), (-6.5, -1.5), (-10, -9), (-6.5, -11), (-5.8, -8), (-5.8, -28), (5.8, -28), (5.8, -8), (6.5, -11), (10, -9), (6.5, -1.5), (3, 0)]
        wz.flaeche([(a, -0.7, b - 4) for a, b in um], 0)
        wz.flaeche([(a, 0.7, b - 4) for a, b in reversed(um)], 0)
        for i in range(len(um)):
            (a0, b0), (a1, b1) = um[i], um[(i + 1) % len(um)]
            wz.flaeche([(a0, 0.7, b0 - 4), (a1, 0.7, b1 - 4), (a1, -0.7, b1 - 4), (a0, -0.7, b0 - 4)][::-1], 0)
        if k == 0:
            for z in (-6, -9.5):
                wz.quader(-4.05, 4.05, -0.78, 0.78, z - 1.4 - 1, z - 1, 1)
        wz.ob("Stueck%d" % k, [M["rot"] if k == 0 else M["blau"], M["weiss"]], e)
        A["haenger"].append(e)
    # 3) Filmstudio
    g = gruppe("studio", (0, 0, 0))
    A["studio"] = studio(M, g)
    # 4) Baustelle: Kern, Kreuz, Kran, Etagen
    g = gruppe("kern")
    A["kern"], A["kabinen"] = kern(M, g)
    g = gruppe("kreuz")
    A["kreuz"] = kreuz(M, g)
    A["seile"] = []
    zz = Netz()
    zz.zylinder(0, 0, 0.42, -1, 0, 12, 0)
    zm = zz.mesh("Zugstange", [M["aludunkel"]])
    g = gruppe("seile")
    for (x, y, a) in LAPPEN:
        A["seile"].append(objekt("Zug", zm, g, (x, y, OBEN + 3)))
    g = gruppe("kran", (44, 36, 0))
    A["krandreh"] = kran(M, g)
    g = gruppe("etagen")
    normal, schmal = etage_mesh(M, "Etage"), etage_mesh(M, "EtageSchmal", True)
    offen = etage_mesh(M, "EtageOffen", offen=(3, 5, 15))
    A["etagen"] = [objekt("Etage%02d" % j, schmal if j == EINZUG else normal, g) for j in range(N_ET)]
    A["etage_normal"], A["etage_offen"] = normal, offen
    uz = Netz()                    # Unterseite der untersten Etage (Decke über dem Platz)
    for k in range(4):
        uz.prisma(lappen_flaeche(k, R + 0.28), -0.5, -0.05, 0, 0, 0)
    A["unterseite"] = uz.ob("Unterseite", [M["creme"]], g)
    g = gruppe("attika", (0, 0, OBEN))
    am2 = attika_mesh(M)
    objekt("AttikaO", am2, g)
    g = gruppe("attika2", (0, 0, OBEN))
    objekt("AttikaU", am2, g)
    # erste Etage am Boden: Felder einzeln
    g = gruppe("boden_etage")
    A["platte"] = objekt("Platte", etage_mesh(M, "NurPlatte", feld=False), g)
    fz = Netz()
    fassadenfeld(fz, -R, 0, -FELD / 2, FELD / 2, R)
    fm = fz.mesh("Feld", [M["alu"], M["glas"], M["creme"], M["beton"], M["aludunkel"]])
    A["felder"] = []
    for k in range(4):
        cx, cy, a = LAPPEN[k]
        for i in range(20):
            w = a - ALPHA + (i + 0.5) * FELD
            A["felder"].append((objekt("Feld", fm, g, rot=(0, 0, w)), cx + R * math.cos(w), cy + R * math.sin(w), w, k, i))
    A["arbeiter"] = Leute("Arbeiter", M["schwarz"], [([(29 * math.cos(a + q), 29 * math.sin(a + q), 0.2) for q in (0, 0.3, 0.6, 0.9)], 1.5, (i * 0.31) % 1, 1.35) for i, a in enumerate([k * 0.52 for k in range(12)])],
                          gruppe("arbeiter"), helm=M["gelb"])
    # Liegestuhl mit Kaffee („ganz bequem unten auf dem Boden“)
    g = gruppe("liege", (10.0, -34.5, 0.2))
    g.rotation_euler = (0, 0, math.radians(24))
    g.scale = (2.3,) * 3
    lz = Netz()
    lz.balken((-0.0, -0.9, 0.45), (0, 0.35, 0.3), 0.75, 0.06, 0)
    lz.balken((0, 0.35, 0.3), (0, 1.15, 0.95), 0.75, 0.06, 0)
    for x in (-0.36, 0.36):
        lz.stange((x, -0.8, 0), (x, 0.6, 0.62), 0.03, 5, 1)
        lz.stange((x, 0.7, 0), (x, -0.5, 0.45), 0.03, 5, 1)
    lz.ob("Liegestuhl", [M["rot"], M["holz"]], g)
    pl = person_mesh("Liegt", M["schwarz"], None, sitzt=True, arme=(1.2, 2.4), helm=M["gelb"])
    objekt("LiegtO", pl, g, (0, 0.28, -0.12), (math.radians(-28), 0, 0))
    sz2 = Netz()
    sz2.stange((1.1, 0.5, 0), (1.1, 0.5, 2.5), 0.035, 6, 1)
    sz2.zylinder(1.1, 0.5, 1.35, 2.15, 2.65, 16, 0, 0, 0, r1=0.05)
    sz2.zylinder(0.75, -0.1, 0.3, 0.0, 0.5, 14, 1)
    sz2.zylinder(0.75, -0.1, 0.07, 0.5, 0.66, 10, 2)
    sz2.ob("Schirm", [M["gelb"], M["holz"], M["weiss"]], g)
    # Maler in der obersten Etage
    g = gruppe("maler", (0, 0, OBEN - EH + 0.32))
    mz = Netz()
    mz.quader(-7.6, 7.6, -10.6, -10.3, 0, 3.5, 0)
    mz.quader(-7.6, 7.6, -10.62, -10.6, 0, 0.25, 2)
    mz.prisma(lappen_flaeche(3, R - 0.7), 0.0, 0.03, 1, 1)
    A["malwand"] = mz.ob("Malwand", [M["putz"], M["holz"], M["creme"]], g)
    fz2 = Netz()
    fz2.quader(0, 1, -10.68, -10.62, 0.25, 3.45, 0)
    A["malfarbe"] = fz2.ob("Malfarbe", [M["farbe"]], g, (-7.5, 0, 0))
    dz = Netz()
    dz.quader(-0.32, 0.32, 0, 0.0, 0, 0, 0)
    ez = Netz()
    for x, y, m in ((-3.4, -13.2, 1), (3.8, -13.8, 2)):
        ez.zylinder(x, y, 0.33, 0, 0.6, 16, 0, m)
    for s in (-1, 1):
        ez.stange((4.6 + 0.32 * s, -12.5, 0), (4.6 + 0.24 * s, -11.5, 2.4), 0.05, 6, 3)
        ez.stange((4.6 + 0.32 * s, -10.8, 0), (4.6 + 0.24 * s, -11.5, 2.4), 0.05, 6, 3)
    for h in range(1, 6):
        ez.stange((4.3, -12.5 + 0.2 * h, 0.4 * h), (4.9, -12.5 + 0.2 * h, 0.4 * h), 0.04, 5, 3)
    ez.ob("Eimer", [M["alu"], M["farbe"], M["weiss"], M["holz"]], g)
    A["maler"] = objekt("Maler", person_mesh("MalerM", M["schwarz"], None, arme=(0.4, 2.35), helm=M["gelb"]), g)
    A["maler2"] = objekt("Maler2", person_mesh("MalerM2", M["schwarz"], None, arme=(2.2, 0.5), helm=M["gelb"]), g, (2.9, -12.9, 0), (0, 0, math.radians(205)))
    rz = Netz()
    rz.stange((-0.4, 0, 0), (0.4, 0, 0), 0.14, 14, 0)
    A["rolle"] = rz.ob("Farbrolle", [M["farbe"]], g)
    rz = Netz()
    rz.stange((0, 0, 0), (0, 0, 1), 0.03, 8, 0)
    A["rollstange"] = rz.ob("Rollstange", [M["holz"]], g)
    # 5) Eiszapfen
    g = gruppe("eis", (54, 6, 0))
    A["eis"] = eiszapfen(M, g)
    # 6) Autos statt Etagen
    g = gruppe("autoturm")
    # Parkdecks wie im Autoturm: Autos quer auf dünnen Platten, keins steckt im anderen
    A["autoringe"], A["decks"] = [], []
    rnd = random.Random(9)
    gr, lage, m = 1.12, 2.06, 7
    dz4 = Netz()
    for k in range(4):
        dz4.prisma(lappen_flaeche(k, R + 0.12), -0.2, -0.02, 0, 0, 0)
    deck = dz4.mesh("Deck", [M["alu"]])
    for z in range(int(N_ET * EH / lage)):
        orte, farben = [], []
        for (cx, cy, a) in LAPPEN:
            for i in range(m):
                w = a - ALPHA + 2 * ALPHA * (i + 0.5 + (0.45 if z % 2 else 0.0)) / m
                if w > a + ALPHA - 0.12:
                    continue
                orte.append((cx + (R - 1.1) * math.cos(w), cy + (R - 1.1) * math.sin(w), 0, w + (0 if rnd.random() < 0.5 else math.pi), gr))
                farben.append(rnd.choice(AUTOFARBEN))
        A["autoringe"].append(viele("AutoRing%d" % z, am, orte, farben=farben, parent=g))
        A["decks"].append(objekt("Deck%d" % z, deck, g))
    # 7) Frauenkirche und Höhenlinie
    g = gruppe("kirche", (-66, 26, 0))
    g.rotation_euler = (0, 0, math.radians(24))
    frauenkirche(M, g)
    g = gruppe("linie", (0, 0, 100.0))
    hz = Netz()
    for k in range(34):
        x0 = -112 + k * 4.6
        hz.quader(x0, x0 + 4.6, -28.4, -27.6, 0.35, 1.25, k % 2)
    # Schild „100 Meter“ auf der Linie, links über der Kirche
    hz.quader(-88.0, -87.2, -28.2, -27.8, 0.3, 4.0, 2)
    hz.quader(-52.8, -52.0, -28.2, -27.8, 0.3, 4.0, 2)
    hz.quader(-93.0, -47.0, -28.4, -27.6, 3.6, 17.6, 2)
    hz.flaeche([(-92.2, -28.45, 4.4), (-47.8, -28.45, 4.4), (-47.8, -28.45, 16.8), (-92.2, -28.45, 16.8)], 3, [(0, 0), (1, 0), (1, 1), (0, 1)])
    hz.ob("Hoehenlinie", [M["rot"], M["weiss"], M["schwarz"], bildmat("Schild100", os.path.join(BILDER, "schild100.png"), 0.8, 0.1)], g)
    # 8) Logos, Verbotsschild, Stofflogos, Strafzettel
    g = gruppe("logos", (0, 0, OBEN + 4.9))
    for (x, y, a) in LAPPEN:
        e = leer("LogoE", g, (x + (R + 0.55) * math.cos(a), y + (R + 0.55) * math.sin(a), 0), (0, 0, a + math.pi / 2))
        scheibe("Logo", M["logo"], 3.9, 0.35, M["alu"], e)
    g = gruppe("verbot", (0, -D - R - 2.4, OBEN + 4.9))
    vz = Netz()
    for i in range(56):
        a0, a1 = 2 * math.pi * i / 56, 2 * math.pi * (i + 1) / 56
        p = lambda a, r, y: (r * math.cos(a), y, r * math.sin(a))
        for r0, y0, r1, y1 in ((5.0, -0.5, 6.4, -0.5), (6.4, -0.5, 6.4, 0.5), (5.0, 0.5, 5.0, -0.5)):
            vz.flaeche([p(a0, r0, y0), p(a1, r0, y0), p(a1, r1, y1), p(a0, r1, y1)], 0)
    vz.balken((-3.9, 0, 3.9), (3.9, 0, -3.9), 1.0, 1.5, 0)
    A["verbot"] = vz.ob("Verbot", [M["rot"]], g)
    g = gruppe("olympia", (OX, OY, 0))
    A["flammen"] = olympia(M, g)
    g = gruppe("tuecher", (0, 0, OBEN + 9.2))
    A["tuecher"] = []
    for (x, y, a) in LAPPEN:
        e = leer("TuchE", g, (x + (R + 0.7) * math.cos(a), y + (R + 0.7) * math.sin(a), 0), (0, 0, a + math.pi / 2))
        A["tuecher"].append(Tuch("Tuch", M["logotuch"], 11.5, 11.5, e))
    g = gruppe("zettel", (3.5, -D - R - 1.2, 60))
    zz2 = Netz()
    zz2.gitter(lambda u, v: ((u - 0.5) * 15, -0.35 - 1.1 * (1 - v) ** 2 - 0.5 * math.sin(3 * u), (v - 1) * 21), 16, 16, 0)
    zz2.ob("Strafzettel", [M["zettel"]], g)
    kz2 = Netz()
    kz2.quader(-3.6, 3.6, -1.0, 0.8, -0.15, 1.9, 0)
    kz2.ob("KlebeKlammer", [M["rot"]], g)
    # Pfeil (Szene 6) und Auspuffwolken für den fertigen Vierzylinder (Szene 15)
    g = gruppe("pfeil")
    form = lambda f: [(-0.6 * f, 0.0), (9.0, -7.0 - f), (9.0, -2.9 - f), (27.0 + f, -2.9 - f), (27.0 + f, 2.9 + f), (9.0, 2.9 + f), (9.0, 7.0 + f)]
    fz = Netz()
    for k, (f, y0, y1) in enumerate(((0.0, -1.4, 0.0), (1.0, 0.0, 0.9))):
        pk = form(f)
        fz.flaeche([(x, y0, z) for x, z in pk], k)
        for (x0, z0), (x1, z1) in zip(pk, pk[1:] + pk[:1]):
            fz.flaeche([(x0, y0, z0), (x0, y1, z0), (x1, y1, z1), (x1, y0, z1)], k)
        fz.flaeche([(x, y1, z) for x, z in reversed(pk)], k)
    fz.ob("Pfeil", [M["gelb"], M["schwarz"]], g)
    g = gruppe("geist")             # Vorschau der obersten Etage (Szene 6)
    gm = matt("Geist", "#ffd23c", 0.6, 0.1, nebel=False, leucht=0.35)
    [n for n in gm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0].inputs['Alpha'].default_value = 0.42
    gm.surface_render_method = 'BLENDED'
    gz = Netz()
    for k in range(4):
        gz.prisma(lappen_flaeche(k, R + 0.3), 0.0, EH, 0, 0, 0)
    gz.ob("GeistEtage", [gm], g)
    # Hängewaage (Szene 10)
    g = gruppe("waage")
    WR = 15.0
    wz = Netz()
    seg = 72
    kr = [(math.cos(2 * math.pi * i / seg), math.sin(2 * math.pi * i / seg)) for i in range(seg)]
    wz.flaeche([(WR * x, -2.0, WR * z) for x, z in kr], 0, [(0.5 + x / 2, 0.5 + z / 2) for x, z in kr])
    for i in range(seg):
        (x0, z0), (x1, z1) = kr[i], kr[(i + 1) % seg]
        for (r0, y0), (r1, y1) in (((WR, -2.0), (WR, -3.0)), ((WR, -3.0), (WR + 1.7, -3.0)), ((WR + 1.7, -3.0), (WR + 1.7, 2.4))):
            wz.flaeche([(r0 * x0, y0, r0 * z0), (r0 * x1, y0, r0 * z1), (r1 * x1, y1, r1 * z1), (r1 * x0, y1, r1 * z0)], 1)
    wz.flaeche([((WR + 1.7) * x, 2.4, (WR + 1.7) * z) for x, z in reversed(kr)], 1)
    wz.quader(-2.2, 2.2, -1.6, 1.6, WR + 1.2, WR + 5.0, 2)
    wz.stange((0, 0, WR + 4.5), (0, 0, 420), 0.75, 12, 3)
    wz.quader(-1.7, 1.7, -1.4, 1.4, -WR - 4.4, -WR - 1.0, 2)
    haken = [(3.4 * math.sin(a), 0, -WR - 8.2 + 3.4 * math.cos(a)) for a in [math.radians(300) * k / 18 for k in range(19)]]
    for p, q in zip(haken, haken[1:]):
        wz.stange(p, q, 0.85, 10, 2)
    A["waage"] = wz.ob("Waage", [bildmat("WaageBild", os.path.join(BILDER, "waage.png"), 0.7, 0.1, leucht=0.12), M["rot"], M["schwarz"], M["aludunkel"]], g)
    oz = Netz()                      # Öse auf dem Kern, in die der Haken greift
    bogen = [(0, 2.7 * math.cos(a), OBEN + 7.6 + 2.7 * math.sin(a) + 0.6) for a in [math.radians(-20 + 220 * k / 16) for k in range(17)]]
    for p, q in zip(bogen, bogen[1:]):
        oz.stange(p, q, 0.6, 10, 0)
    oz.ob("Oese", [M["aludunkel"]], gruppe("oese"))
    zz3 = Netz()
    zz3.flaeche([(-0.75, -2.7, -3.2), (0.75, -2.7, -3.2), (0.16, -2.7, 11.2), (-0.16, -2.7, 11.2)], 0)
    zz3.stange((0, -3.0, 0), (0, -2.2, 0), 1.6, 24, 1)
    A["zeiger"] = zz3.ob("Zeiger", [M["rot"], M["schwarz"]], g)
    # Flugzeug mit Banner „OLYMPIA 1972“ (Szene 12)
    g = gruppe("flieger")
    fl = Netz()
    fl.stange((0, 0, 0), (15, 0, 0), 1.7, 16, 0)
    fl.stange((-2.2, 0, 0), (0.1, 0, 0), 1.35, 16, 1)
    fl.stange((14.8, 0, 0.1), (21.5, 0, 0.6), 0.95, 12, 0)
    fl.quader(2.6, 7.6, -14.5, 14.5, 1.75, 2.25, 1)
    fl.quader(18.6, 21.6, -4.6, 4.6, 0.7, 1.05, 1)
    fl.flaeche([(17.6, 0.2, 0.9), (21.8, 0.2, 0.9), (22.0, 0.2, 5.4), (19.8, 0.2, 5.4)], 1)
    fl.flaeche([(17.6, -0.2, 0.9), (19.8, -0.2, 5.4), (22.0, -0.2, 5.4), (21.8, -0.2, 0.9)], 1)
    fl.quader(3.4, 6.9, -1.25, 1.25, 1.2, 1.8, 2)
    for y in (-6.5, 6.5):
        fl.stange((5.0, y, 1.8), (4.8, y * 0.22, -0.9), 0.14, 6, 3)
    for y in (-2.0, 2.0):
        fl.stange((3.0, y, -3.3), (3.6, y * 0.4, -1.0), 0.18, 6, 3)
        fl.stange((3.0, y - 0.3, -3.3), (3.0, y + 0.3, -3.3), 0.85, 14, 3)
    fl.stange((21.0, 0, 0.6), (36.0, 0, 0.4), 0.12, 6, 3)
    fl.stange((36.0, 0, 0.4), (39.0, 0, 9.0), 0.16, 6, 3)
    fl.stange((36.0, 0, 0.4), (39.0, 0, -9.0), 0.16, 6, 3)
    A["flugzeug"] = fl.ob("Flugzeug", [M["creme"], M["rot"], M["glas"], M["schwarz"]], g)
    pz = Netz()
    for i in range(3):
        a = 2 * math.pi * i / 3
        c, s_ = math.cos(a), math.sin(a)
        pz.flaeche([(-2.4, -0.35 * s_, 0.35 * c), (-2.4, 4.2 * c - 0.35 * s_, 4.2 * s_ + 0.35 * c), (-2.4, 4.2 * c + 0.35 * s_, 4.2 * s_ - 0.35 * c), (-2.4, 0.35 * s_, -0.35 * c)], 0)
        pz.flaeche([(-2.38, 0.35 * s_, -0.35 * c), (-2.38, 4.2 * c + 0.35 * s_, 4.2 * s_ - 0.35 * c), (-2.38, 4.2 * c - 0.35 * s_, 4.2 * s_ + 0.35 * c), (-2.38, -0.35 * s_, 0.35 * c)], 0)
    A["propeller"] = pz.ob("Propeller", [M["schwarz"]], g)
    BL, BH = 118.0, 18.0
    bz = Netz()
    welle = lambda u: 1.5 * math.sin(u * 13) * u
    bz.gitter(lambda u, v: (39 + BL * u, welle(u), (v - 0.5) * BH + 0.8 * math.sin(u * 9) * u), 60, 2, 0)
    bn = bildmat("Banner72", os.path.join(BILDER, "banner72.png"), 0.85, 0.05, leucht=0.10)
    A["banner"] = bz.ob("Banner", [bn], g)
    g = gruppe("auspuff")
    rauch = wolkenmat("Rauch", "#eef2f5", "#a9b6c1")
    A["puff2"] = []
    for k in range(12):               # rundliche Auspuffwolken
        rnd2 = random.Random(60 + k)
        bm = bmesh.new()
        for i in range(8):
            a, h = i * 2.4 + rnd2.random(), (i % 3 - 1) * 0.30
            bmesh.ops.create_icosphere(bm, subdivisions=3, radius=rnd2.uniform(0.36, 0.56), matrix=Matrix.Translation((0.46 * math.cos(a), 0.46 * math.sin(a), h)))
        A["puff2"].append(objekt("PuffE%d" % k, bm_mesh("PuffEM%d" % k, bm, rauch, True), g))
    # 9) Müslischüssel → Museum
    g = gruppe("muesli", (BOWL[0], BOWL[1], 0))
    A["muesli"] = muesli(M, g)
    # 10) Schlussgag: ganz normales Haus, Stein auf Stein von unten
    g = gruppe("haeuschen", (-11, -62, 0.05))
    A["steine"] = []
    M["ziegelstein"] = matt("Ziegelstein", "#d0694c")
    st = Netz()
    st.quader(-1.0, 1.0, -0.5, 0.5, 0, 0.62, 0)
    sm = st.mesh("Stein", [M["ziegelstein"]])
    pos = []
    for z in range(4):
        for i in range(5):
            pos.append((-4.4 + 2.16 * i + (z % 2) * 0.55, -3.2, z * 0.68))
        for i in range(3):
            pos.append((5.2, -1.6 + 2.16 * i, z * 0.68))
    for (x, y, z) in pos:
        A["steine"].append(objekt("Stein", sm, g, (x, y, z), (0, 0, 0 if y < -3 else math.pi / 2)))
    pf = Netz()
    pf.quader(-6.5, 7, -4.5, 5.5, -0.02, 0.08, 0)
    pf.ob("Fundament", [M["beton"]], g)
    A["maurer"] = objekt("Maurer", person_mesh("MaurerM", M["schwarz"], None, arme=(0.9, 1.3), helm=M["gelb"]), g, (-2.4, -6.6, 0), (0, 0, math.pi), 1.7)
    A["maurerstein"] = objekt("SteinInHand", sm, A["maurer"], (0, 0.0, 0), skala=0.35)
    A["maurer2"] = objekt("MaurerJubel", person_mesh("MaurerJubelM", M["schwarz"], None, arme=(2.75, 2.75), helm=M["gelb"]), g, (-2.4, -6.6, 0), (0, 0, math.pi), 1.7)
    sz = Netz()                      # Seile von ganz oben: Am Ende hängt auch diese Mauer
    for (x, y) in ((-4.4, -3.2), (5.0, -3.2), (5.2, 2.7)):
        sz.stange((x, y, 2.6), (x, y, 60), 0.055, 7, 0)
    A["mauerseile"] = sz.ob("MauerSeile", [M["schwarz"]], g)

    A["T"] = FILM.T
    return sc, A


def studio(M, g):
    """Filmstudio: Halle ohne Dach, darin die Etage in echter Größe, Scheinwerfer, Kamera, Klappe, Chef."""
    S = {}
    nz = Netz()
    nz.quader(-62, 62, -70, 52, -0.4, 0.45, 1, 1)
    nz.quader(-62, 62, 50, 52, 0.4, 34, 0)
    nz.quader(-62, -60, -36, 52, 0.4, 34, 0)
    nz.quader(60, 62, -36, 52, 0.4, 34, 0)
    for k in range(13):          # Akustikfelder
        nz.quader(-58 + k * 9.0, -51 + k * 9.0, 49.4, 50.1, 3, 31, 2)
    for y in (-6, 18, 42):       # Traversen
        for z in (31, 33):
            nz.balken((-60, y, z), (60, y, z), 0.6, 0.6, 3)
        for k in range(30):
            nz.stange((-60 + 4 * k, y, 31 if k % 2 else 33), (-56 + 4 * k, y, 33 if k % 2 else 31), 0.18, 5, 3)
    nz.ob("Halle", [M["wand"], M["boden"], matt("Akustik", "#5c687a"), M["schacht"]], g)
    lz = Netz()
    for y in (-6, 18):
        for k in range(6):
            x = -45 + 18 * k
            if abs(x) < 30:           # nicht mitten vor der Kulisse, wenn die Kamera von oben kommt
                continue
            lz.zylinder(x, y, 1.6, 27.4, 30.4, 16, 0, 0, 1, r1=1.0)
    lz.ob("Scheinwerfer", [M["schwarz"], M["licht"]], g)
    e = S["etage"] = leer("StudioEtage", g, (0, 10, 0.45))
    S["platte"] = objekt("StudioPlatte", etage_mesh(M, "StudioPlatteM", feld=False), e)
    nz = Netz()                  # niedrige Fassade, damit man hineinsieht
    for k in range(4):
        cx, cy, a = LAPPEN[k]
        for i in range(20):
            fassadenfeld(nz, cx, cy, a - ALPHA + i * FELD, a - ALPHA + (i + 1) * FELD, R, h=EH)
    S["fassade"] = nz.ob("StudioFassade", [M["alu"], M["glas"], M["creme"], M["beton"]], e)
    S["buero"] = leer("StudioBuero", e, (0, 0, 0.32))
    for o in buero_mesh(M, "BueroKlee"):
        o.parent = S["buero"]
    kz = Netz()
    for sx in (-1, 1):
        for sy in (-1, 1):
            kz.zylinder(sx * 4.9, sy * 4.9, 4.3, 0.3, 4.1, 28, 0, 1)
    kz.ob("StudioKern", [M["putz"], M["creme"]], e)
    sz = Netz()                  # Holzstützen hinter der Kulisse
    for k in range(4):
        cx, cy, a = LAPPEN[k]
        for i in range(7):
            w = a - ALPHA * 0.9 + 1.8 * ALPHA * i / 6
            p0 = Vector((cx + (R + 0.4) * math.cos(w), cy + (R + 0.4) * math.sin(w), 3.4))
            p1 = Vector((cx + (R + 3.2) * math.cos(w), cy + (R + 3.2) * math.sin(w), 0.05))
            sz.stange(p0, p1, 0.12, 5, 0)
    sz.ob("Stuetzen", [M["holz"]], e)
    # Filmkamera auf Stativ
    k = S["kamera"] = leer("Filmkamera", g, (-17, -36, 0.45), (0, 0, math.radians(-22)))
    k.scale = (2.1,) * 3
    fz = Netz()
    for a in (0.5, 2.6, 4.7):
        fz.stange((0, 0, 2.6), (1.5 * math.cos(a), 1.5 * math.sin(a), 0), 0.09, 6, 0)
    fz.quader(-0.55, 0.55, -1.1, 1.0, 2.7, 3.9, 0)
    fz.stange((0, 1.0, 3.2), (0, 1.9, 3.2), 0.36, 16, 1)
    for y in (-0.55, 0.65):
        fz.stange((-0.25, y, 4.5), (0.25, y, 4.5), 0.75, 24, 0)
    fz.ob("FilmkameraM", [M["schwarz"], M["glas"]], k)
    op = objekt("Kameramann", person_mesh("KameramannM", M["schwarz"], None, arme=(1.5, 1.5)), k, (0.0, -1.7, 0), (0, 0, math.pi), 1.35)
    # Filmklappe
    c = S["klappe"] = leer("KlappeE", g, (14.5, -38, 0.45), (0, 0, math.radians(10)))
    kz2 = Netz()
    kz2.flaeche([(-3.6, 0, 0), (3.6, 0, 0), (3.6, 0, 5.0), (-3.6, 0, 5.0)], 0, [(0, 0), (1, 0), (1, 1), (0, 1)])
    kz2.quader(-3.6, 3.6, 0.02, 0.3, 0, 5.0, 1)
    kz2.ob("KlappeM", [M["klappe"], M["schwarz"]], c, (0, 0, 1.2))
    dz = Netz()
    for i in range(6):
        dz.quader(-3.6 + 1.2 * i, -2.4 + 1.2 * i, -0.05, 0.3, 0, 0.8, i % 2)
    S["klapp"] = dz.ob("KlappArm", [M["schwarz"], M["weiss"]], c, (0, 0, 6.2))
    for v in S["klapp"].data.vertices:
        v.co.x += 3.6
    S["klapp"].location.x = -3.6
    # Chef mit Hut und roter Krawatte
    b = S["chef"] = leer("Chef", g, (0, -44, 0.45), (0, 0, math.pi))
    b.scale = (4.6,) * 3
    S["chef_m"] = objekt("ChefM", person_mesh("ChefMesh", M["schwarz"], None), b)
    S["chef_netze"] = (S["chef_m"].data, person_mesh("ChefJubel", M["schwarz"], None, arme=(2.7, 2.7)))      # ruhig, Arme hoch
    hz = Netz()
    hz.zylinder(0, 0, 0.27, 1.76, 1.79, 20, 0, 0, 0)
    hz.zylinder(0, 0, 0.16, 1.79, 2.1, 20, 0, 0)
    hz.zylinder(0, 0, 0.165, 1.79, 1.85, 20, 1, 1)
    S["hut"] = hz.ob("Hut", [M["schwarz"], M["rot"]], b)
    tz = Netz()
    tz.flaeche([(-0.035, -0.135, 1.42), (0.035, -0.135, 1.42), (0.06, -0.142, 1.08), (0, -0.142, 1.0), (-0.06, -0.142, 1.08)], 0)
    tz.ob("Krawatte", [M["rot"]], b)
    # „komplett irre“: Er tippt sich an die Schläfe, daneben dreht sich eine Spirale
    S["chef_netze"] += (person_mesh("ChefIrre", M["schwarz"], None, arme=(0, "weg")),)
    v = S["vogel"] = leer("Vogel", b)
    az = Netz()
    az.stange((0.27, 0, 1.42), (0.60, -0.10, 1.34), 0.052, 8, 0)
    az.ob("Oberarm", [M["schwarz"]], v)
    S["unterarm"] = leer("Unterarm", v, (0.60, -0.10, 1.34))
    az = Netz()
    az.stange((0, 0, 0), (-0.36, -0.04, 0.33), 0.050, 8, 0)
    az.stange((-0.36, -0.04, 0.33), (-0.44, -0.03, 0.36), 0.030, 8, 0)
    az.ob("UnterarmM", [M["schwarz"]], S["unterarm"])
    sp = Netz()
    n = 64
    kurve = [((0.05 + 0.27 * k / n) * math.cos(2 * math.pi * 2.6 * k / n), 0, (0.05 + 0.27 * k / n) * math.sin(2 * math.pi * 2.6 * k / n)) for k in range(n + 1)]
    for p, q in zip(kurve, kurve[1:]):
        sp.stange(p, q, 0.030, 8, 0)
    S["spirale"] = sp.ob("Spirale", [matt("SpiraleRot", "#d8332b", 0.7, 0.2, nebel=False, leucht=0.25)], g)
    return S


# ======================= Zeit =======================
ALLE = ["tuerme", "bohrung", "klee", "leine", "studio", "kern", "kreuz", "seile", "kran", "etagen", "attika", "attika2", "boden_etage", "arbeiter", "liege", "maler", "eis", "autoturm",
        "kirche", "linie", "logos", "verbot", "olympia", "tuecher", "zettel", "muesli", "haeuschen", "pfeil", "auspuff", "geist", "waage", "oese", "flieger"]


def an(A, *namen):
    for n in ALLE:
        zeig(A["g"][n], n in namen)


def verkehr(A, t):
    for o, achse, quer, r, s0, v in A["autos"]:
        if achse == "x":
            x = (s0 + r * v * t + 700) % 1400 - 700
            o.location, o.rotation_euler = (x, quer, 0.13), (0, 0, r * math.pi / 2)
        else:
            y = (s0 + r * v * t) % 800 - 98
            o.location, o.rotation_euler = (quer, y, 0.12), (0, 0, math.pi if r > 0 else 0)
    for o, x, y in A["wolken"]:
        o.location.x = x + 5.0 * t


def etagen_setzen(A, hoehen):
    """hoehen: Liste je Etage: z (Unterkante) oder None (noch nicht da)."""
    tief = OBEN
    for j, o in enumerate(A["etagen"]):
        z = hoehen[j] if j < len(hoehen) else None
        zeig(o, z is not None)
        if z is not None:
            o.location.z = z
            tief = min(tief, z)
    n = [z for z in hoehen if z is not None]
    zeig(A["unterseite"], bool(n))
    if n:
        A["unterseite"].location.z = min(n)
    for s in A["seile"]:
        s.scale.z = max(0.5, OBEN + 3 - tief - 0.3)


def fertig_turm():
    return [etagen_z(j) for j in range(N_ET)]


def zustand(A, t):
    T, K, M = A["T"], A["K"], MAT
    S = lambda k: T.start(k)
    W = lambda k, w, **kw: T.wort(k, w, **kw)
    verkehr(A, t)
    A["leute"].setze(t)
    innen = S(4) <= t < S(5)
    for o in A["draussen"]:
        zeig(o, not innen)
    for p in A["leute"].plan:
        zeig(p[0], not innen)
    wasser_zeit(t)
    A["himmel"].setze(0.0)
    A["himmel"].richtung((0.55, 0.62, -0.85))
    dach = F("#fbf7e6")
    A["dachton"] = 0.0
    A["krandreh"].rotation_euler = (0, 0, 2.2 + 0.35 * math.sin(t * 0.35))
    A["etagen"][0].data = A["etage_normal"]
    hz = A["kreuz"].location
    A["kreuz"].location, A["kreuz"].rotation_euler = (0, 0, OBEN + 1.6), (0, 0, 0)
    for n in ("kern", "kreuz", "seile"):
        A["g"][n].location, A["g"][n].rotation_euler = (0, 0, 0), (0, 0, 0)
    A["g"]["attika"].location = (0, 0, OBEN)
    A["g"]["etagen"].location = (0, 0, 0)
    A["g"]["logos"].location = (0, 0, OBEN + 4.9)
    A["g"]["logos"].scale = (1, 1, 1)
    for k, o in enumerate(A["kabinen"]):
        ph = (t * 0.33 + k * 0.27) % 2.0
        o.location.z = 1.5 + 86 * glatt(ph if ph < 1 else 2 - ph) if not S(7) <= t < S(10) else -90.0      # beim Hochziehen der Etagen keine Kabinen im Weg
    for k, (o, s) in enumerate(A["flammen"]):
        o.scale = (s * (1 + 0.07 * math.sin(t * 13 + k)), s * (1 + 0.07 * math.sin(t * 11 + 2 * k)), s * (1 + 0.16 * math.sin(t * 17 + k * 1.7) + 0.06 * math.sin(t * 29)))
    farbe_dach(0.0)

    if t < S(2):      # ---------- 1: vier Zylinder pumpen wie ein Motor ----------
        an(A, "tuerme", "bohrung")
        v = W(1, "vier")
        halt = glatt(anteil(t, v - 0.5, v + 0.1))
        for k, e in enumerate(A["tuerme"]):
            x, y = ((-17, -17), (17, -17), (17, 17), (-17, 17))[k]
            ph = t * 2 * math.pi * 1.05 + (0, math.pi, 0.5 * math.pi, 1.5 * math.pi)[k] + 0.9
            hub = -26 + 24 * math.sin(ph)
            e.location = (x, y, mischen(hub, 0.0, halt) + (2.6 * math.sin(anteil(t, v, v + 0.35) * math.pi) if t > v else 0))
            A["bohrung"][k].location = (x, y, 0.2)
            zeig(A["innen"][k], False)
            A["deckel"][k].location.z = 0
            # Auspuffwölkchen am oberen Umkehrpunkt
            for q in range(2):
                o = A["puff"][k * 2 + q]
                s = ((ph - math.pi / 2) / (2 * math.pi) + 0.06 - 0.16 * q) % 1.0
                da = s < 0.6 and t < v - 0.25
                zeig(o, da)
                if da:
                    u = s / 0.6
                    o.location = (x + (3.5 if q else -2.5), y + (2 if q else -2), 19 * EH + 1.5 + (15 + 5 * q) * ein(u))
                    o.rotation_euler = (0, 0, k * 1.3 + q * 2.0 + 0.4 * u)
                    o.scale = ((8.5 + 2 * q) * math.sin(math.pi * min(1.0, 0.12 + u * 0.88)) ** 0.8 + 0.01,) * 3
        FAHRT[1].setze(K, t)

    elif t < S(3):    # ---------- 2: zusammenschieben, Kleeblatt, Fensterplätze ----------
        w, kl, pl = W(2, "zusammen"), W(2, "wie") + 0.05, W(2, "Platz") + 0.1
        an(A, "tuerme", *(["klee"] if kl - 0.2 < t < pl + 0.1 else []))
        z = glatt(anteil(t, S(2) + 0.1, w + 0.15))
        for k, e in enumerate(A["tuerme"]):
            x, y = ((-17, -17), (17, -17), (17, 17), (-17, 17))[k]
            a = (1.25 * math.pi, 1.75 * math.pi, 0.25 * math.pi, 0.75 * math.pi)[k]
            zx, zy = D * math.cos(a) * 1.02, D * math.sin(a) * 1.02
            e.location = (mischen(x * 1.0, zx, z), mischen(y * 1.0, zy, z), 0)
            auf = ein(anteil(t, pl - 0.42 + 0.05 * k, pl + 0.05 + 0.05 * k))
            zeig(A["innen"][k], auf > 0.001)
            A["deckel"][k].location.z = 46 * auf
            zeig(A["deckel"][k], auf < 0.98)
        farbe_dach(glatt(anteil(t, kl - 0.2, kl + 0.05)) * (1 - glatt(anteil(t, pl - 0.5, pl - 0.32))))
        for i, o in enumerate(A["stiel"]):
            da = feder(anteil(t, kl - 0.15 + i * 0.012, kl + 0.1 + i * 0.012)) * (1 - glatt(anteil(t, pl - 0.5, pl - 0.3)))
            zeig(o, da > 0.02)
            o.scale = (1, 1, max(0.02, da))
        FAHRT[2].setze(K, t)

    elif t < S(4):    # ---------- 3: abheben, dann hängen sie an der Wäscheleine ----------
        h = W(3, "hängst") - 0.32
        if t < h:
            an(A, "tuerme")
            u = glatt(anteil(t, W(3, "Du") - 0.1, W(3, "hin", ende=True)))
            for k, e in enumerate(A["tuerme"]):
                a = (1.25 * math.pi, 1.75 * math.pi, 0.25 * math.pi, 0.75 * math.pi)[k]
                w = 0.10 * math.sin(t * 34 + k * 2) * anteil(t, W(3, "völlig") - 0.1, W(3, "Du"))
                e.location = (D * math.cos(a) * 1.02 + w, D * math.sin(a) * 1.02 - w, 15 * u)
                zeig(A["innen"][k], False)
                A["deckel"][k].location.z = 0
            FAHRT[3].setze(K, t)
        else:
            an(A, "leine")
            s = t - h
            for k, e in enumerate(A["haenger"]):
                am = 0.10 * math.exp(-s * 0.35) + 0.02
                e.rotation_euler = (am * 0.75 * math.sin(2.3 * s + k * 0.9 + 0.6), am * math.sin(1.9 * s + k * 0.55), 0)
                e.scale = (1, 1, 1)
            FAHRT["leine"].setze(K, t)

    elif t < S(5):    # ---------- 4: Filmstudio ----------
        an(A, "studio")
        Q = A["studio"]
        b0, b1, sch, ja = W(4, "Filmstudio"), W(4, "Etage"), W(4, "Schreibtischen"), W(4, "Ja")
        f = feder(anteil(t, W(4, "baust") - 0.1, b0 + 0.15), 1.2)
        Q["fassade"].scale = (1, 1, max(0.02, f))
        Q["platte"].scale = (1, 1, 1)
        zeig(Q["fassade"], f > 0.03)
        for k, o in enumerate(Q["buero"].children):
            q = feder(anteil(t, sch - 0.3 + 0.12 * k, sch + 0.12 + 0.12 * k))
            zeig(o, q > 0.02)
            o.scale = (1, 1, max(0.02, q))
        c = Q["chef"]
        irre = anteil(t, S(4), W(4, "irre", ende=True))
        nein = math.sin((t - S(4)) * 11) * (0.5 if irre < 1 else 0.0)
        jubelt = t > ja - 0.05
        huepf = abs(math.sin((t - ja) * 10)) * 0.8 if jubelt else 0          # „Ja“: Arme hoch und hüpfen
        zeigt = t < W(4, "also") + 0.05                                       # zeigt dir den Vogel
        Q["chef_m"].data = Q["chef_netze"][1 if jubelt else 2 if zeigt else 0]
        zeig(Q["vogel"], zeigt)
        Q["unterarm"].rotation_euler = (0, math.radians(7) * (0.5 + 0.5 * math.sin((t - S(4)) * 21)), 0)     # tippt an die Schläfe
        sg = feder(anteil(t, S(4) + 0.10, S(4) + 0.38)) * (1 - glatt(anteil(t, W(4, "also") - 0.12, W(4, "also") + 0.05)))
        zeig(Q["spirale"], sg > 0.02)
        Q["spirale"].scale = (4.6 * max(0.02, sg),) * 3
        Q["spirale"].location = (0.5 + 4.6 * 0.66, -44.2, 0.45 + 4.6 * 1.98)
        Q["spirale"].rotation_euler = (0, -7.5 * (t - S(4)), 0)
        Q["hut"].location.z = 0.10 * abs(math.sin((t - ja) * 10 - 0.5)) if jubelt else 0.0
        c.location = (0.5, -43.5, 0.45 + huepf)
        dreh = mischen(math.radians(6), math.radians(184), glatt(anteil(t, b0 - 0.9, b0 - 0.3)) * (1 - glatt(anteil(t, ja - 0.55, ja - 0.1))))
        c.rotation_euler = (0, 0, dreh + (nein * 0.6 if irre < 1 else 0))
        Q["klapp"].rotation_euler = (0, -math.radians(28) * (1 - plumps(anteil(t, b0 - 0.1, b0 + 0.25))), 0)
        FAHRT[4].setze(K, t)

    elif t < S(6):    # ---------- 5: Kern, Aufzüge, Kreuz ----------
        an(A, "kern", "kreuz", "kran", "arbeiter")
        A["arbeiter"].setze(t)
        be, kr = W(5, "Beton"), W(5, "Kreuz")
        A["g"]["kern"].location.z = -97 * (1 - ein(anteil(t, S(5) + 0.05, be + 0.25)))
        f = anteil(t, kr - 0.75, kr + 0.28)
        zeig(A["kreuz"], f > 0)
        A["kreuz"].location.z = OBEN + 1.6 + 60 * (1 - plumps(f))
        A["kreuz"].rotation_euler = (0, 0, 0.5 * (1 - glatt(f)))
        FAHRT[5].setze(K, t)

    elif t < S(7):    # ---------- 6: „falsch rum“ – Bild steht Kopf ----------
        an(A, "kern", "kreuz", "kran", "seile", "arbeiter")
        A["arbeiter"].setze(t)
        s = glatt(anteil(t, S(6), W(6, "Kreuz", ende=True)))
        for o in A["seile"]:
            o.scale.z = 1 + 84 * s
        FAHRT[6].setze(K, t)
        # „falsch rum“: Der Kern springt hoch, dreht sich um und landet auf dem Kreuz, dann wieder zurück (Kamera bleibt ruhig)
        fr = W(6, "falsch")
        u1, u2 = anteil(t, fr - 0.26, fr + 0.22), anteil(t, fr + 0.76, fr + 1.20)
        if u1 > 0 and u2 < 1:
            w = math.pi * (glatt(u1) + glatt(u2))
            az = math.atan2(K.pos.x, -K.pos.y)
            Rm = Matrix.Rotation(w, 3, Vector((math.sin(az), -math.cos(az), 0)))
            C = Vector((0, 0, 48.0))
            hub = 26 * math.sin(math.pi * glatt(u1)) + 26 * math.sin(math.pi * glatt(u2))
            s1 = t - (fr + 0.22)
            if s1 > 0 and u2 <= 0:            # kleiner Nachfederer nach der Landung
                hub += 3.0 * abs(math.sin(s1 * 13)) * math.exp(-s1 * 7)
            for n in ("kern", "kreuz", "seile"):
                A["g"][n].location = C + Vector((0, 0, hub)) - Rm @ C
                A["g"][n].rotation_euler = Rm.to_euler()
        # Pfeil zeigt auf den leeren Platz ganz oben: Da kommt die erste Etage hin
        ob = fr + 1.10                 # erst wenn der Kern wieder richtig herum steht
        if t > ob:
            zeig(A["g"]["pfeil"], True)
            q = feder(anteil(t, ob, ob + 0.32), 1.6)
            re = (K.ziel - K.pos).cross(Vector((0, 0, 1))).normalized()
            hin = 2.6 * abs(math.sin((t - ob) * 6.5))
            A["g"]["pfeil"].scale = (0.78,) * 3
            A["g"]["pfeil"].location = re * (D + R - 4.5 + hin + 60 * (1 - q)) + Vector((0, 0, etagen_z(0) + 1.8))
            A["g"]["pfeil"].rotation_euler = (0, 0, math.atan2(K.pos.x, -K.pos.y))
            zeig(A["g"]["geist"], True)            # durchsichtige Vorschau der obersten Etage
            A["g"]["geist"].scale = (q, q, max(0.05, q))
            A["g"]["geist"].location = (0, 0, etagen_z(0))

    elif t < S(8):    # ---------- 7: erste Etage am Boden, dann am Kern hoch ----------
        an(A, "kern", "kreuz", "seile", "kran", "boden_etage", "arbeiter", "liege")
        A["arbeiter"].setze(t)
        wa, zi = W(7, "Wänden"), W(7, "ziehst")
        oben = W(7, "oben", ende=True)
        h = 0.45 + (etagen_z(0) - 0.45) * glatt(anteil(t, zi - 0.1, oben + 0.1))
        A["platte"].location.z = h
        for (o, x, y, w, k, i) in A["felder"]:
            t0 = S(7) + 0.35 + (zi - 0.75 - S(7) - 0.35) * ((i + 20 * ((k + 1) % 4) / 4 * 0.6) / 32.0)
            u = anteil(t, t0, t0 + 0.42)
            zeig(o, u > 0)
            q = feder(u, 1.2)
            o.location = (x + math.cos(w) * 16 * (1 - q), y + math.sin(w) * 16 * (1 - q), h + 9 * (1 - q))
        for o in A["seile"]:
            o.scale.z = OBEN + 3 - h - 0.3
        FAHRT[7].setze(K, t, (0, 0, 0))

    elif t < S(9):    # ---------- 8: nächste, nächste … oben wird gestrichen ----------
        n1, n2, ge = W(8, "nächste"), W(8, "nächste", n=2), W(8, "wird") - 0.12
        hs = [etagen_z(0)]
        for j, t0 in ((1, n1 - 0.35), (2, n2 - 0.35), (3, n2 + 0.75), (4, n2 + 1.7)):
            u = glatt(anteil(t, t0, t0 + 0.95))
            hs.append(0.45 + (etagen_z(j) - 0.45) * u if t > t0 - 0.05 else (0.45 if j == 1 or t > t0 - 0.6 else None))
        if t < ge:
            an(A, "kern", "kreuz", "seile", "kran", "etagen", "arbeiter")
            etagen_setzen(A, hs)
            FAHRT[8].setze(K, t)
        else:
            an(A, "kern", "kran", "etagen", "arbeiter", "maler")
            A["etagen"][0].data = A["etage_offen"]
            etagen_setzen(A, hs)
            zeig(A["unterseite"], False)
            s = anteil(t, ge, S(9))
            x = -5.6 + 7.6 * s
            A["malfarbe"].scale = (x + 7.5 + 0.3, 1, 1)
            hub = 0.5 + 0.5 * math.sin((t - ge) * 11)
            A["maler"].location = (x - 0.55, -12.35, 0)
            A["maler"].rotation_euler = (0, 0, math.pi)
            A["maler"].scale = (1.12,) * 3
            hand = Vector((x - 0.55 - 0.27 * 1.12, -12.35 + 0.40 * 1.12, 1.81 * 1.12))
            kont = Vector((x, -10.82, 0.65 + 2.45 * hub))
            A["rolle"].location = kont
            d = kont - hand
            A["rollstange"].location, A["rollstange"].scale = hand, (1, 1, d.length)
            A["rollstange"].rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
            FAHRT["maler"].setze(K, t)
        A["arbeiter"].setze(t)

    elif t < S(10):   # ---------- 9: wächst von oben nach unten wie ein Eiszapfen ----------
        an(A, "kern", "kreuz", "seile", "etagen", "eis")
        e0, e1 = S(9) + 0.1, W(9, "Eiszapfen") + 0.35
        hs = []
        for j in range(N_ET):
            t0 = e0 + (e1 - e0) * max(0, j - 4) / 15.0
            u = 1.0 if j < 5 else anteil(t, t0, t0 + 0.38)
            hs.append(etagen_z(j) - (0 if u >= 1 else (1 - ein(u)) * 34) if u > 0 else None)
        etagen_setzen(A, hs)
        fort = ein(anteil(t, e0, e1 + 0.2))
        A["eis"].scale = (0.45 + 0.55 * fort, 0.45 + 0.55 * fort, max(0.05, 0.22 + 0.78 * fort))
        zeig(A["g"]["eis"], t > S(9) + 0.02)
        FAHRT[9].setze(K, t)

    elif t < S(11):   # ---------- 10: hängt in der Luft, 12.000 Autos ----------
        au = W(10, "so") - 0.05
        an(A, "kern", "kreuz", "seile", "etagen", "autoturm", "waage", "oese")
        nr = len(A["autoringe"])
        hs = fertig_turm()
        ende = W(10, "Autos") - 0.05
        for j in range(N_ET):
            if t > au + (ende - au) * (j + 0.4) / N_ET:
                hs[j] = None
        etagen_setzen(A, hs)
        for o in A["seile"]:
            o.scale.z = N_ET * EH + 3
        zeig(A["unterseite"], hs[-1] is not None)
        for z, o in enumerate(A["autoringe"]):
            ziel_z = OBEN - 2.0 - z * (N_ET * EH - 0.4) / nr
            t0 = au + (ende - au) * (z + 0.2) / nr - 0.1
            u = anteil(t, t0, t0 + 0.3)
            zeig(o, u > 0)
            o.location.z = ziel_z
            q = feder(u, 2.2)
            o.scale = (0.8 + 0.2 * q, 0.8 + 0.2 * q, 1)
            o.rotation_euler = (0, 0, 0)
            zeig(A["decks"][z], u > 0)
            A["decks"][z].location.z, A["decks"][z].scale = ziel_z, o.scale
        FAHRT[10].setze(K, t)
        # Hängewaage: kommt von oben, der Zeiger schlägt auf 16.800 Tonnen aus; bei den Autos bleibt er stehen (gleich schwer)
        w0, w1 = S(10) + 0.12, W(10, "16.800")
        q = plumps(anteil(t, w0 - 0.1, w0 + 0.45))
        A["g"]["waage"].location = (0, 0, OBEN + 1.6 + 6.4 + 12.6 + 15.0 + 90 * (1 - q))
        A["g"]["waage"].rotation_euler = (0, 0, math.atan2(K.pos.x, -K.pos.y))
        A["g"]["oese"].rotation_euler = (0, 0, math.atan2(K.pos.x, -K.pos.y))
        s = t - w1
        ziel_w = math.radians(-135 + 270 * 16.8 / 20)
        a_ = math.radians(-135)
        if s > 0:
            a_ += (ziel_w - a_) * (1 - math.exp(-s * 4.2) * math.cos(s * 9.5))
        A["zeiger"].rotation_euler = (0, a_, 0)
        sack = 1.5 * math.exp(-max(0, s) * 3.0) * math.sin(max(0, s) * 9.5)          # die Etagen federn, während sich der Zeiger einpendelt
        for n in ("etagen", "seile"):
            A["g"][n].location = (0, 0, -abs(sack) if s > 0 else 0)

    elif t < S(12):   # ---------- 11: nicht höher als die Frauenkirche ----------
        ho, fk, hoe = W(11, "Höher"), W(11, "Frauenkirche"), W(11, "hörst")
        an(A, "kern", "seile", "etagen", "attika", "attika2", *(["kirche"] if t > fk - 0.5 else []), *(["linie"] if t > W(11, "100") - 0.15 else []))
        etagen_setzen(A, fertig_turm())
        # Der Turm wächst übermütig, stößt an die Linie, federt zurück
        hu = W(11, "100")
        u = anteil(t, S(11), hu - 0.12)
        hoch = 7.5 * glatt(u) * (1 - glatt(anteil(t, hu - 0.10, hu + 0.06)))              # die Linie saust herein und drückt ihn wieder herunter
        if t > hu + 0.06:
            hoch = -1.6 * abs(math.sin((t - hu - 0.06) * 13)) * math.exp(-(t - hu - 0.06) * 4.5)
        A["g"]["attika"].location.z = OBEN + hoch
        q = feder(anteil(t, hu - 0.15, hu + 0.2), 1.2)
        A["g"]["linie"].location = (-160 * (1 - q), 0, 100.0)
        q = feder(anteil(t, fk - 0.5, fk + 0.05), 1.3)
        A["g"]["kirche"].location = (-66, 26, -100 * (1 - q))
        FAHRT[11].setze(K, t)

    elif t < S(13):   # ---------- 12: Logo verboten, nebenan Olympia ----------
        lo, ve, ol = W(12, "Logo"), W(12, "verbietet"), W(12, "dabei") - 0.1
        if t < ol:
            an(A, "kern", "seile", "etagen", "attika", *(["logos"] if t > lo - 0.25 else []), *(["verbot"] if t > ve - 0.15 else []))
            etagen_setzen(A, fertig_turm())
            q = feder(anteil(t, lo - 0.25, lo + 0.1))
            A["g"]["logos"].scale = (1, 1, 1)
            for e in A["g"]["logos"].children:
                e.scale = (max(0.02, q),) * 3
            f = anteil(t, ve - 0.15, ve + 0.12)
            A["g"]["verbot"].scale = (mischen(3.2, 1.0, ein(f)),) * 3
            A["g"]["verbot"].location = (0, -D - R - 2.4 - 26 * (1 - ein(f)), OBEN + 4.9)
            zit = 0.14 * math.sin((t - ve) * 60) * math.exp(-max(0, t - ve - 0.1) * 9) if t > ve + 0.1 else 0
            A["verbot"].location = (zit, 0, zit)
            FAHRT[12].setze(K, t)
        else:
            an(A, "kern", "seile", "etagen", "attika", "olympia", "flieger")
            etagen_setzen(A, fertig_turm())
            FAHRT["olympia"].setze(K, t)
            s = t - ol
            A["g"]["flieger"].location = (-452 - 26 * s, 72, 213 + 1.2 * math.sin(s * 2.4))
            A["propeller"].rotation_euler = (s * 31, 0, 0)

    elif t < S(14):   # ---------- 13: Stofflogos, Strafzettel ----------
        auf, st = W(13, "auf"), W(13, "kassierst") + 0.12
        an(A, "kern", "seile", "etagen", "attika", "olympia", "tuecher", *(["zettel"] if t > st else []))
        etagen_setzen(A, fertig_turm())
        for k, tu in enumerate(A["tuecher"]):
            tu.setze(max(0.03, ein(anteil(t, auf - 0.45 + 0.08 * k, auf + 0.35 + 0.08 * k))), t + k)
        q = anteil(t, st, st + 0.25)
        A["g"]["zettel"].scale = (mischen(2.6, 1.0, ein(q)),) * 3
        A["g"]["zettel"].location = (3.5, -D - R - 1.2 - 20 * (1 - ein(q)), 61)
        A["g"]["zettel"].rotation_euler = (0, math.radians(mischen(-24, -6, ein(q))), 0)
        FAHRT[13].setze(K, t)

    elif t < S(15):   # ---------- 14: Müslischüssel → Museum ----------
        ri, mu = W(14, "riesige"), W(14, "nennst") + 0.1
        an(A, "kern", "seile", "etagen", "attika", "tuecher", "olympia", *(["muesli"] if t > ri - 0.35 else []))
        etagen_setzen(A, fertig_turm())
        for k, tu in enumerate(A["tuecher"]):
            tu.setze(1.0, t + k, 0.7)
        f = anteil(t, ri - 0.35, ri + 0.45)
        A["g"]["muesli"].location = (64, -46, 90 * (1 - plumps(f)))
        w = glatt(anteil(t, mu, mu + 0.35))
        Q = A["muesli"]
        da = t > ri - 0.35              # sonst schwebt das Müsli ohne Schüssel am Himmel
        for o in Q["essen"]:
            zeig(o, da and w < 0.5)
        for o in Q["museum"]:
            zeig(o, da and w >= 0.5)
        d = feder(anteil(t, mu + 0.17, mu + 0.5))
        Q["museum"][1].location.z = 19.32 + 14 * (1 - d)
        Q["museum"][1].scale = (max(0.05, d),) * 3
        FAHRT[14].setze(K, t)

    elif t < S(16):   # ---------- 15: fertig ----------
        an(A, "kern", "seile", "etagen", "attika", "logos", "muesli", "olympia", "auspuff")
        etagen_setzen(A, fertig_turm())
        for e in A["g"]["logos"].children:
            e.scale = (1, 1, 1)
        museum_fertig(A)
        # „BMW-Vierzylinder“: Der Turm springt an wie der Motor vom Anfang, wackelt und pufft in Zündfolge 1-3-4-2
        an_ = W(15, "BMW") - 0.05
        s = t - an_
        lauf = anteil(t, an_, an_ + 0.1) * (1 - 0.45 * glatt(anteil(s, 0.7, 1.6)))
        ruck = Vector((1.1 * math.sin(s * 41), 0.8 * math.sin(s * 47 + 1), 0)) * lauf
        for n in ("etagen", "attika", "logos"):
            A["g"][n].location += ruck
        A["g"]["attika"].location.z += 1.3 * abs(math.sin(s * 20)) * lauf
        for e in A["g"]["logos"].children:                 # die Logos drehen sich einmal wie Räder
            for o in e.children:
                o.rotation_euler.y = 2 * math.pi * glatt(anteil(s, 0.0, 0.9))
        for k, o in enumerate(A["puff2"]):
            x, y, _ = LAPPEN[(0, 2, 3, 1)[k % 4]]
            u = (s * 0.80 - (k % 4) * 0.25 - (k // 4) / 3.0 * 1.0) % 1.0
            alt = s - u / 0.80                     # Zeitpunkt, an dem diese Wolke entstand
            da = s > 0 and alt > -0.02
            zeig(o, da)
            if da:
                o.location = (x + 5.0 * u * math.sin(k * 2.1), y + 5.0 * u * math.cos(k * 1.7), OBEN + 9.0 + 34 * u ** 0.8)
                g = (3.0 + 7.0 * ein(min(1, u * 1.8))) * min(1.0, (1 - u) * 2.6)
                o.scale = (g,) * 3
                o.rotation_euler = (0, 0, k * 1.3 + u)
        FAHRT[15].setze(K, t)

    else:             # ---------- 16: „wieder ganz normal von unten“ ----------
        an(A, "kern", "seile", "etagen", "attika", "logos", "muesli", "olympia", "haeuschen")
        etagen_setzen(A, fertig_turm())
        museum_fertig(A)
        td = W(16, "bauen", ende=True) + 0.10            # hier wird FOLGEN gedrückt (schrift.json): Zur Belohnung hebt die Mauer ab und hängt
        t0, t1 = S(16) + 0.2, td - 0.12
        zeig(A["mauerseile"], t > td)
        A["mauerseile"].location.z = 26 * (1 - glatt(anteil(t, td, td + 0.16)))
        n = len(A["steine"])
        for i, o in enumerate(A["steine"]):
            u = anteil(t, t0 + (t1 - t0) * i / n * 0.92, t0 + (t1 - t0) * i / n * 0.92 + 0.16)
            zeig(o, u > 0)
            o.scale = (1, 1, 1)
            if u > 0 and "z0" not in o:
                o["z0"] = o.location.z
            if u > 0:
                o.location.z = o["z0"] + 3.0 * (1 - ein(u))
            if t > td:
                o.location.z = o["z0"] + 2.9 * feder(anteil(t, td + 0.12, td + 0.62), 1.4) + 0.05 * math.sin((t - td) * 7 + o["z0"]) * anteil(t, td + 0.4, td + 0.7)
        zeig(A["maurer"], t <= td + 0.15)
        zeig(A["maurer2"], t > td + 0.15)
        A["maurer2"].location.z = 0.55 * abs(math.sin((t - td) * 9.5))
        A["maurer"].location.z = 0.12 * abs(math.sin(t * 12))
        A["maurerstein"].location = (0.0, -0.62, 1.25 + 0.15 * math.sin(t * 12))
        FAHRT[16].setze(K, t)


def farbe_dach(f):
    p = [n for n in MAT["dachfarbe"].node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0]
    a, b = F("#f4eeda"), F("#59b84f")
    p.inputs['Base Color'].default_value = tuple(x + (y - x) * f for x, y in zip(a, b))


def museum_fertig(A):
    A["g"]["muesli"].location = (64, -46, 0)
    for o in A["muesli"]["essen"]:
        zeig(o, False)
    for o in A["muesli"]["museum"]:
        zeig(o, True)
    A["muesli"]["museum"][1].location.z = 19.32
    A["muesli"]["museum"][1].scale = (1, 1, 1)


FAHRT = {}


def fahrten(T):
    S, W = T.start, T.wort
    # (t, Azimut°, Höhe°, Abstand, Ziel, Brennweite)
    FAHRT[1] = Fahrt((S(1), -44, 11, 132, (0, 0, 46), 27), (W(1, "Motor"), -20, 19, 208, (0, 0, 43), 27), (S(2), -4, 24, 225, (0, 0, 40), 27))
    FAHRT[2] = Fahrt((S(2), -4, 24, 225, (0, 0, 40), 27), (W(2, "Kleeblatt") - 0.1, 26, 78, 215, (3, -6, 60), 27), (W(2, "damit"), 34, 76, 200, (2, -4, 66), 27),
                     (W(2, "Platz"), 52, 52, 128, (0, 0, 72), 27), (S(3), 66, 44, 92, (0, 0, 73), 27))
    FAHRT[3] = Fahrt((S(3), -52, 7, 190, (0, 0, 45), 25), (W(3, "hängst"), -34, 3.5, 170, (0, 0, 46), 25))
    FAHRT["leine"] = Fahrt((W(3, "hängst") - 0.32, -17, 4, 335, (0, 0, 64), 26), (S(4), 6, 8, 310, (0, 0, 64), 26))
    FAHRT[4] = Fahrt((S(4), 6, 13, 24, (0.5, -43, 5.2), 26), (W(4, "irre", ende=True), 3, 14, 27, (0.5, -42, 5.4), 26), (W(4, "Filmstudio"), -8, 30, 88, (0, -8, 5), 27),
                     (W(4, "Schreibtischen"), -20, 42, 78, (0, 2, 3), 28), (W(4, "allem"), -26, 40, 70, (0, 2, 3), 28), (W(4, "Ja") - 0.15, -8, 13, 27, (0.5, -43, 5.6), 26), (S(5), -4, 12, 25, (0.5, -43, 5.8), 26))
    FAHRT[5] = Fahrt((S(5), 32, 20, 205, (0, 0, 36), 27), (W(5, "Aufzüge"), 42, 17, 185, (0, 0, 56), 27), (S(6), 58, 26, 165, (0, 0, 78), 27))
    FAHRT[6] = Fahrt((S(6), 58, 26, 165, (0, 0, 78), 27), (S(7), 74, 16, 200, (0, 0, 56), 27))
    FAHRT[7] = Fahrt((S(7), -14, 24, 138, (0, -5, 9), 26), (W(7, "ziehst") - 0.05, 6, 23, 130, (0, -3, 12), 26), (W(7, "oben", ende=True), 26, 10, 142, (0, 0, 76), 26), (S(8), 28, 9, 146, (0, 0, 77), 26))
    FAHRT[8] = Fahrt((S(8), -30, 14, 215, (0, 0, 50), 27), (W(8, "wird"), -8, 10, 200, (0, 0, 54), 27))
    FAHRT["maler"] = Fahrt((W(8, "wird") - 0.12, -20, 4, 9.6, (-1.9, -11.2, 86.35), 25), (S(9), -4, 3, 8.6, (0.6, -11.2, 86.3), 25))
    FAHRT[9] = Fahrt((S(9), 6, 5, 262, (26, 0, 54), 27), (S(10), 16, 9, 250, (26, 0, 54), 27))
    FAHRT[10] = Fahrt((S(10), -40, 3.0, 150, (0, 0, 60), 25), (W(10, "16.800") + 0.2, -32, 4.5, 172, (0, 0, 72), 25), (W(10, "Luft"), -20, 5, 172, (0, 0, 70), 25), (W(10, "12.000"), 2, 11, 186, (0, 0, 66), 26), (S(11), 14, 9, 78, (2, -10, 50), 27))
    FAHRT[11] = Fahrt((S(11), 2, 8, 170, (0, 0, 72), 27), (W(11, "Frauenkirche"), -10, 4, 285, (-36, 0, 60), 27), (S(12), -4, 3, 272, (-37, 0, 62), 27))
    FAHRT[12] = Fahrt((S(12), -8, 4, 84, (0, 0, 88), 28), (W(12, "dabei"), 3, 3, 76, (0, 0, 90), 28))
    FAHRT["olympia"] = Fahrt((W(12, "dabei") - 0.1, -20, 13, 372, (-408, 10, 82), 25), (S(13), -9, 9, 335, (-408, 10, 86), 25))
    FAHRT[13] = Fahrt((S(13), 26, 12, 120, (0, 0, 84), 27), (W(13, "nennst"), 14, 8, 92, (0, 0, 86), 27), (W(13, "kassierst"), 6, 4, 118, (0, 0, 72), 27), (S(14), 0, 3, 108, (1, 0, 66), 27))
    FAHRT[14] = Fahrt((S(14), 8, 15, 235, (30, -20, 40), 27), (W(14, "riesige"), 14, 20, 170, (50, -36, 20), 27), (W(14, "nennst"), 24, 34, 120, (60, -42, 14), 27), (S(15), 34, 40, 118, (60, -42, 14), 27))
    FAHRT[15] = Fahrt((S(15), 40, 24, 262, (20, -14, 38), 27), (W(15, "München"), 14, 11, 268, (24, -12, 46), 27), (S(16), 2, 6, 256, (25, -10, 48), 27))
    FAHRT[16] = Fahrt((S(16), 14, 9, 33, (-11, -60, 6.2), 24), (T.dauer, 4, 11, 29, (-11, -61, 5.2), 24))


FILM = ModellFilm("bmw", "folge05-bmw", bauen, zustand)
fahrten(FILM.T)

if __name__ == "__main__":
    FILM.main()
