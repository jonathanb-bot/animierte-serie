# Baugeschichten – Modellvideo „So wurde die Elbphilharmonie gebaut“ (Hamburg).
# Stil nach Jonathans Link vom 30.12. (deutscher Kanal @stherline350): „Doch … Also …“-Kette, Vergleichs-Objekte (Tausendfüßler, Kürbis, Chips,
# Matratze, Fingerabdruck), große gelbe Zahlen, ein Wort in Großbuchstaben. Ohne Stimme. Eigenes Bauwerk, eigene Bilder, eigene Witze (#42).
# Fakten und Quellen: baugeschichten/folge04-elbphilharmonie/plan.md
#   Blender -b -P film_elphi.py -- [von] [bis]      Umgebung: AUS, SKALA, SAMPLES, NUR=1,30, NEU=1
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modellwelt import *
import modellwelt as MW
import werkzeug as _WZS; _WZS.STRUKTUR = float(os.environ.get("STRUKTUR", "0")); _WZS.FARBLOOK = float(os.environ.get("FARBLOOK", "0")); import figuren2d as _FG2; _FG2.STOFF = float(os.environ.get("STOFF", "0")); _WZS.TIEFE = float(os.environ.get("TIEFE", "0")); import takt as _TK; _TK.WOERTER = int(os.environ.get("UT_WOERTER", "3"))   # fertige Folge ohne Struktur/Farblook/Stoff/Tiefe, alte Untertitel (31.12.), damit nachgerenderte Bilder zu den alten passen
import figuren2d as FG
import buehne as BU

HIER = os.path.dirname(os.path.abspath(__file__))
BILDER = HIER if os.path.exists(os.path.join(HIER, "elphi_rechnung.png")) else os.path.join(HIER, "..", "folge04-elbphilharmonie", "bilder")
MAT = {}

# ---------- Maße (Meter): Westspitze 22 m, Ostseite 85 m breit, 110 m hoch, Backsteinteil 37 m ----------
WASSER_Z = -3.2
TRAPEZ = [(-63.0, -11.0), (63.0, -42.0), (63.0, 43.0), (-63.0, 11.0)]      # gegen den Uhrzeiger: Süd, Ost, Nord, West
Z_BACK, Z_GLAS = 37.0, 41.5


def rand_y(x):
    u = (x + 63.0) / 126.0
    return -11.0 - 31.0 * u, 11.0 + 32.0 * u


def dach_z(x, y):
    """Wellendach: spitze Kämme, runde Täler; höchster Punkt (110 m) an der Westspitze, im Osten rund 30 m tiefer."""
    u = klemme((x + 63.0) / 126.0)
    ys, yn = rand_y(x)
    v = klemme((y - ys) / (yn - ys)) - 0.5
    w = 1 - abs(math.sin(math.pi * (2.6 * u ** 0.92 + 0.42 * v * u + 0.12 * v)))
    return 79.0 + 17.0 * (1 - u) ** 1.7 + (14.0 - 5.5 * u) * w ** 1.25


def einruecken(gr, d):
    """Grundriss um d nach innen versetzen."""
    n = len(gr)
    out = []
    for i in range(n):
        a, b, c = Vector(gr[i - 1]), Vector(gr[i]), Vector(gr[(i + 1) % n])
        e1, e2 = (b - a).normalized(), (c - b).normalized()
        n1, n2 = Vector((-e1.y, e1.x)), Vector((-e2.y, e2.x))
        m = (n1 + n2)
        m = m / max(1e-6, m.length_squared) * 2
        q = b + m * d
        out.append((q.x, q.y))
    return out


# ======================= Bauteile =======================
def speicher(M, g):
    """Kaispeicher A: Backsteinhülle (hohl), Etagen mit Kakaosäcken, Dachdeckel."""
    S = {}
    nz = Netz()
    inn = einruecken(TRAPEZ, 1.3)
    nz.prisma(TRAPEZ, 0, Z_BACK, 0)
    nz.prisma(list(reversed(inn)), 0.2, Z_BACK, 1)
    for i in range(4):
        j = (i + 1) % 4
        nz.flaeche([(*TRAPEZ[i], Z_BACK), (*TRAPEZ[j], Z_BACK), (*inn[j], Z_BACK), (*inn[i], Z_BACK)], 2)
    nz.flaeche([(*p, 0.2) for p in inn], 3)
    # Ladeluken-Bahnen an der Längsseite
    a, b = Vector(TRAPEZ[0]), Vector(TRAPEZ[1])
    d = (b - a).normalized()
    nn = Vector((d.y, -d.x))
    for s in (24, 58, 92):
        p = a + d * s
        q = [(p + d * -2.3 + nn * 0.5), (p + d * 2.3 + nn * 0.5), (p + d * 2.3 - nn * 0.2), (p + d * -2.3 - nn * 0.2)]
        nz.prisma([(v.x, v.y) for v in q], 0, Z_BACK + 1.6, 4, 2)
        for k in range(7):
            q2 = [(p + d * -1.4 + nn * 0.62), (p + d * 1.4 + nn * 0.62), (p + d * 1.4 + nn * 0.4), (p + d * -1.4 + nn * 0.4)]
            nz.prisma([(v.x, v.y) for v in q2], 1.6 + k * 5.1, 4.8 + k * 5.1, 5, 5)
    S["huelle"] = nz.ob("Speicher", [M["back"], M["backinnen"], M["sims"], M["beton"], M["back2"], M["luke"]], g)
    dz = Netz()
    dz.prisma(einruecken(TRAPEZ, 0.2), Z_BACK - 0.1, Z_BACK + 0.9, 1, 0)
    for x, w in ((-20, 7), (18, 9), (40, 6)):
        dz.quader(x - w, x + w, -6, 6, Z_BACK + 0.9, Z_BACK + 4.2, 1, 0)
    S["dach"] = dz.ob("SpeicherDach", [M["dach"], M["sims"]], g)
    S["etagen"] = []
    bs = bm_kugel(1.0, 18, 12)
    for v in bs.verts:
        q = lambda c, e: math.copysign(abs(c) ** e, c)
        v.co = Vector((1.5 * q(v.co.x, 0.62), 0.95 * q(v.co.y, 0.62), 0.66 * q(v.co.z, 0.8)))
    for sx in (-1, 1):
        for sy in (-1, 1):
            bmesh.ops.create_icosphere(bs, subdivisions=1, radius=0.24, matrix=Matrix.Translation((1.42 * sx, 0.8 * sy, 0.12)))
    sack = bm_mesh("Sack", bs, M["sack"], True)
    rnd = random.Random(2)
    for k in range(6):
        e = leer("Lager%d" % k, g)
        ez = Netz()
        ez.prisma(einruecken(TRAPEZ, 1.6), 1.0 + 6 * k, 1.7 + 6 * k, 0, 0, 0)
        for x in range(-50, 60, 14):
            ys, yn = rand_y(x)
            for v in (0.28, 0.72):
                y = mischen(ys, yn, v)
                ez.quader(x - 0.7, x + 0.7, y - 0.7, y + 0.7, 1.7 + 6 * k, 7.0 + 6 * k, 0)
        ez.ob("LagerDecke%d" % k, [M["beton"]], e)
        orte = []
        for _ in range(230):
            x = rnd.uniform(-57, 59)
            ys, yn = rand_y(x)
            y = rnd.uniform(ys + 3.4, yn - 3.4)
            for h in range(rnd.randint(1, 3)):
                orte.append((x + rnd.uniform(-0.3, 0.3), y + rnd.uniform(-0.3, 0.3), 2.3 + 6 * k + h * 1.15, rnd.random() * 3.1, rnd.uniform(0.95, 1.25)))
        viele("Saecke%d" % k, sack, orte, parent=e)
        S["etagen"].append(e)
    # blaues Stahlkorsett, das die leere Fassade hält
    kz = Netz()
    for i in range(4):
        a, b = Vector(TRAPEZ[i]), Vector(TRAPEZ[(i + 1) % 4])
        d = (b - a)
        nn = Vector((d.y, -d.x)).normalized()
        n = max(2, int(d.length / 11))
        for k in range(n + 1):
            p = a.lerp(b, k / n)
            f0, f1, f2 = p + nn * 0.5, p + nn * 6.0, p + nn * 0.5
            kz.stange((f1.x, f1.y, 0.2), (f0.x, f0.y, 33), 0.42, 6, 0)
            kz.stange((f0.x, f0.y, 0.2), (f0.x, f0.y, 36), 0.36, 6, 0)
            for h in (10, 21):
                w = 1 - h / 33
                q = p + nn * (0.5 + 5.5 * w)
                kz.stange((q.x, q.y, h), (f0.x, f0.y, h), 0.26, 5, 0)
    S["korsett"] = kz.ob("Korsett", [M["stahlblau"]], g)
    return S


def krone(M, g):
    """Glaskrone mit Wellendach. Südwand getrennt, damit man später hineinschauen kann."""
    S = {"waende": []}
    for i, nm in enumerate(("Sued", "Ost", "Nord", "West")):
        a, b = Vector(TRAPEZ[i]), Vector(TRAPEZ[(i + 1) % 4])
        lg = (b - a).length
        n = max(8, int(lg / 1.45))
        nz = Netz()
        for k in range(n):
            p, q = a.lerp(b, k / n), a.lerp(b, (k + 1) / n)
            z0, z1 = dach_z(*p), dach_z(*q)
            u0, u1 = lg * k / n, lg * (k + 1) / n
            nz.flaeche([(p.x, p.y, Z_GLAS), (q.x, q.y, Z_GLAS), (q.x, q.y, z1), (p.x, p.y, z0)], 0,
                       [(u0, 0), (u1, 0), (u1, z1 - Z_GLAS), (u0, z0 - Z_GLAS)])
        w = nz.ob("Glas" + nm, [M["glaswand"]], g)
        w["bau"], w["bauhoehe"] = 1.0, 69.0
        S["waende"].append(w)
        kz = Netz()                     # weiße Dachkante
        for k in range(n):
            p, q = a.lerp(b, k / n), a.lerp(b, (k + 1) / n)
            kz.stange((p.x, p.y, dach_z(*p)), (q.x, q.y, dach_z(*q)), 0.55, 7, 0)
        S.setdefault("kanten", []).append(kz.ob("Kante" + nm, [M["weiss"]], g))
    dz = Netz()

    def dachp(u, v):
        x = -63 + 126 * u
        ys, yn = rand_y(x)
        y = mischen(ys, yn, v)
        return (x, y, dach_z(x, y) + 0.12)
    dz.gitter(dachp, 126, 34, 0, (126, 60))
    S["dach"] = dz.ob("Wellendach", [M["dachglanz"]], g)
    pz = Netz()                         # Unterseite und Plaza (die offene Fuge zwischen Backstein und Glas)
    pz.prisma(TRAPEZ, Z_GLAS - 0.9, Z_GLAS, 0, 0, 0)
    pz.prisma(einruecken(TRAPEZ, 4.2), Z_BACK + 0.9, Z_GLAS - 0.8, 1)
    S["plaza"] = pz.ob("Plaza", [M["weiss"], M["glasdunkel"]], g)
    # Linsen (gewölbte Scheiben) und „Stimmgabel“-Balkone
    lb = bmesh.new()
    bmesh.ops.create_uvsphere(lb, u_segments=16, v_segments=10, radius=1.0)
    for v in lb.verts:
        v.co = Vector((v.co.x * 0.95, v.co.y * 0.34, v.co.z * 1.3))
    lin = bm_mesh("Linse", lb, M["linse"], True)
    gz = Netz()
    um = lambda b, h, r, y: [(math.copysign(b - r, math.cos(w)) + r * math.cos(w), y, math.copysign(h - r, math.sin(w)) + r * math.sin(w)) for w in [2 * math.pi * (k + 0.5) / 20 for k in range(20)]]
    a, b, c = um(1.75, 1.4, 0.9, -0.45), um(1.4, 1.05, 0.65, -0.45), um(1.4, 1.05, 0.65, 0.25)
    a2 = um(1.75, 1.4, 0.9, 0.1)
    for k in range(20):
        j = (k + 1) % 20
        gz.flaeche([a[k], a[j], b[j], b[k]], 0)
        gz.flaeche([b[k], b[j], c[j], c[k]], 0)
        gz.flaeche([a2[k], a2[j], a[j], a[k]], 0)
    gz.flaeche(c, 1)
    gabel = gz.mesh("Gabel", [M["weiss"], M["glasdunkel"]])
    rnd = random.Random(17)
    S["linsen"], S["gabeln"] = [], []
    for i, nm in enumerate(("Sued", "Ost", "Nord", "West")):
        a, b = Vector(TRAPEZ[i]), Vector(TRAPEZ[(i + 1) % 4])
        d = (b - a)
        lg = d.length
        d = d / lg
        nn = Vector((d.y, -d.x))
        w = math.atan2(nn.y, nn.x) + math.pi / 2
        ol, og = [], []
        for iu in range(int(lg / 4.3)):
            for iv in range(20):
                u, z = (iu + 0.5) * 4.3, Z_GLAS + (iv + 0.5) * 3.35
                p = a + d * u
                if z + 2.6 > dach_z(p.x, p.y):
                    continue
                west = p.x < -12
                r = rnd.random()
                if west and i in (0, 2) and r < 0.3 or i == 3 and r < 0.3:
                    q = p + nn * 0.12
                    og.append((q.x, q.y, z, w, 1.0))
                elif r < 0.62:
                    q = p + nn * 0.02
                    ol.append((q.x, q.y, z, w, rnd.uniform(0.75, 1.1)))
        S["linsen"].append(viele("Linsen" + nm, lin, ol, parent=g))
        S["gabeln"].append(viele("Gabeln" + nm, gabel, og, parent=g))
    return S


def welt_bauen(M, A):
    w = leer("Welt")
    A["welt"] = w
    nz = Netz()
    nz.flaeche([(-7000, -7000, WASSER_Z), (7000, -7000, WASSER_Z), (7000, 7000, WASSER_Z), (-7000, 7000, WASSER_Z)], 0)
    nz.ob("Elbe", [M["wasser"]], w)
    kai = [(-82, -14), (-74, -22), (70, -58), (150, -66), (1500, -80), (1500, 78), (150, 66), (70, 58), (-74, 22), (-82, 14)]
    lz = Netz()
    lz.prisma(kai, -9, 0.0, 1, 0)
    lz.prisma(einruecken(kai, 0.8), 0.0, 0.05, 2, 2)
    nord = [(-2600, 128), (1500, 128), (1500, 2600), (-2600, 2600)]
    lz.prisma(nord, -9, 0.0, 1, 3)
    sued = [(-2600, -2600), (1500, -2600), (1500, -470), (-60, -470), (-300, -430), (-2600, -430)]
    lz.prisma(sued, -9, 0.0, 1, 3)
    lz.ob("Land", [M["kai"], M["kaimauer"], M["kai"], M["rasen"]], w)
    # Pfähle und Fender an der Kaikante
    fz = Netz()
    for i in range(len(kai)):
        a, b = Vector(kai[i]), Vector(kai[(i + 1) % len(kai)])
        l = (b - a).length
        if l > 400:
            l = 400
        d = (b - a).normalized()
        nn = Vector((d.y, -d.x))
        for k in range(1, int(l / 9)):
            p = (a if a.x < 200 else b) + d * k * 9 * (1 if a.x < 200 else -1) + nn * 0.35
            fz.zylinder(p.x, p.y, 0.4, -5, -0.6, 8, 0)
    fz.ob("Fender", [M["holzdunkel"]], w)

    def frei(x, y, hx, hy):
        if y - hy < 330 and y > -400 and x - hx < 150:
            return True
        if x - hx >= 150 and abs(y) < 90:
            return abs(y) + hy > 78 or x > 1450
        if 78 < y + hy and y - hy < 140 or -480 < y - hy and y - hy < -60 or -480 < y + hy < -60:
            return True
        return math.hypot(x, y) > 2400 or y < -470
    hoch = lambda x, y: 17 + 12 * (noise.noise(Vector((x * 0.004, y * 0.004, 3))) + 0.5)
    A["stadt"] = Stadt("Stadt", -2200, 1450, 338, 2300, lambda x, y, hx, hy: math.hypot(x, y) > 2500, seed=5, hoch=hoch, mats=stadt_mats())
    Stadt("Hafen", 158, 1450, -56, 60, lambda x, y, hx, hy: abs(y) + hy > 62, seed=9, block=(58, 46), strasse=14, hoch=lambda x, y: 24, mats=stadt_mats("H"))
    # Speicherstadt: Backsteinreihen mit grünen Dächern am Nordufer
    sz = Netz()
    rnd = random.Random(12)
    for reihe, y0 in enumerate((136, 196, 262)):
        x = -760
        while x < 1300:
            l = rnd.uniform(52, 84)
            h = rnd.choice([24, 27, 30])
            sz.prisma([(x, y0), (x + l, y0), (x + l, y0 + 30), (x, y0 + 30)], 0, h, 0)
            for k in range(3):         # Giebel
                gx = x + l * (k + 0.5) / 3
                b = l / 6.6
                sz.flaeche([(gx - b, y0 - 0.4, h), (gx + b, y0 - 0.4, h), (gx, y0 - 0.4, h + 9)], 2)
                sz.flaeche([(gx - b, y0 - 0.4, h), (gx, y0 - 0.4, h + 9), (gx, y0 + 15, h + 9), (gx - b, y0 + 15, h)], 1)
                sz.flaeche([(gx, y0 - 0.4, h + 9), (gx + b, y0 - 0.4, h), (gx + b, y0 + 15, h), (gx, y0 + 15, h + 9)], 1)
            sz.flaeche([(x, y0, h), (x + l, y0, h), (x + l, y0 + 15, h + 8), (x, y0 + 15, h + 8)], 1)
            sz.flaeche([(x + l, y0 + 30, h), (x, y0 + 30, h), (x, y0 + 15, h + 8), (x + l, y0 + 15, h + 8)], 1)
            for xx in (x, x + l):
                sz.flaeche([(xx, y0, h), (xx, y0 + 30, h), (xx, y0 + 15, h + 8)], 2)
            x += l + rnd.choice([0, 0, 0, 13])
    sz.ob("Speicherstadt", [M["backstadt"], M["kupfer"], M["backglatt"]], w)
    # Kirchtürme (Michel und Freunde)
    for (x, y, h, breit, art) in ((-560, 560, 132, 17, 1), (-120, 610, 147, 13, 0), (250, 640, 125, 14, 0), (420, 470, 115, 12, 0), (-20, 420, 116, 12, 0)):
        tz = Netz()
        tz.quader(x - breit / 2, x + breit / 2, y - breit / 2, y + breit / 2, 0, h * 0.52, 0, 1)
        if art:
            tz.zylinder(x, y, breit * 0.46, h * 0.52, h * 0.70, 10, 2, 1)
            tz.zylinder(x, y, breit * 0.52, h * 0.70, h * 0.80, 16, 1, 1, r1=breit * 0.2)
            tz.zylinder(x, y, breit * 0.17, h * 0.80, h * 0.89, 10, 2, 1)
            tz.zylinder(x, y, breit * 0.2, h * 0.89, h, 12, 1, 1, r1=0.15)
        else:
            tz.zylinder(x, y, breit * 0.62, h * 0.52, h, 8, 1, 1, r1=0.12)
        tz.ob("Kirche", [M["backglatt"], M["kupfer"], M["weiss"]], w)
    # Hafen im Süden: Containerbrücken und Container
    kz = Netz()
    for k in range(7):
        x, y = -1000 + k * 170, -455
        c = k % 2
        for dx in (-9, 9):
            for dy in (0, -24):
                kz.balken((x + dx, y + dy, 0), (x + dx, y + dy, 42), 1.6, 1.6, c)
            kz.balken((x + dx, y + 46, 43), (x + dx, y - 40, 43), 1.4, 2.0, c)
            kz.balken((x + dx, y, 43), (x + dx, y - 12, 64), 1.1, 1.1, c)
            kz.balken((x + dx, y + 44, 44), (x + dx, y - 12, 64), 0.4, 0.4, c)
        for z in (14, 41):
            kz.balken((x - 9, y, z), (x + 9, y, z), 1.4, 1.4, c)
            kz.balken((x - 9, y - 24, z), (x + 9, y - 24, z), 1.4, 1.4, c)
    kz.ob("Bruecken", [M["stahlblau"], M["rot"]], w)
    cz = Netz()
    cz.quader(-6.1, 6.1, -1.22, 1.22, 0, 2.5, 0)
    cont = cz.mesh("Container", [M["lack"]])
    A["container"] = cont
    orte, farben = [], []
    cf = ["#d95f43", "#3f7fb8", "#e8b23c", "#58a267", "#e9edf0", "#8c5fa8", "#e08a3c"]
    for k in range(420):
        x, y = -1150 + 13 * rnd.randrange(90), -505 - 3.1 * rnd.randrange(16)
        for h in range(rnd.randint(1, 4)):
            orte.append((x, y, h * 2.55, 0, 1.0))
            farben.append(rnd.choice(cf))
    viele("ContainerSued", cont, orte, farben=farben, parent=w)
    # Bäume
    baeume = [baum_mesh(k, M["holzdunkel"], M["laub"], 2) for k in range(3)]
    bo = [[], [], []]
    for k in range(26):
        for y in (-62, 62):
            bo[rnd.randrange(3)].append((160 + 48 * k, y + rnd.uniform(-1, 1), 0, rnd.random() * 6, rnd.uniform(0.8, 1.1)))
    for _ in range(620):
        x, y = rnd.uniform(-2300, 1400), rnd.uniform(-1500, -560)
        if noise.noise(Vector((x * 0.006, y * 0.006, 2))) > -0.1:
            bo[rnd.randrange(3)].append((x, y, 0, rnd.random() * 6, rnd.uniform(1.0, 1.9)))
    for (cx, cy, bx, by) in A["stadt"].bloecke:
        if cy < 900:
            for q in (-0.3, 0.1, 0.4):
                bo[rnd.randrange(3)].append((cx + q * bx, cy - by / 2 - 1.5, 0, rnd.random() * 6, rnd.uniform(0.6, 0.95)))
    for k in range(3):
        viele("Baeume%d" % k, baeume[k], bo[k], parent=w)
    # Wolken
    wm = wolkenmat()
    A["wolken"] = []
    for k in range(17):
        a, rad = math.radians(k * 21.2 + rnd.uniform(-6, 6)), rnd.uniform(2700, 3300)
        o = objekt("Wolke%d" % k, wolke_mesh(k, wm), w, (rad * math.cos(a), rad * math.sin(a), rnd.uniform(250, 560)), (0, 0, a + math.pi / 2), rnd.uniform(170, 330))
        A["wolken"].append((o, o.location.x, o.location.y))
    # kleine Boote
    A["boote"] = []
    for k in range(9):
        bz = Netz()
        l = (15, 11, 26, 12)[k % 4]
        hb = l * 0.15
        rumpf = [(-l / 2, -hb), (l * 0.28, -hb), (l / 2, 0), (l * 0.28, hb), (-l / 2, hb)]
        bz.prisma([(x * 0.92, y * 0.8) for x, y in rumpf], -0.6, 1.3, 0, 1, None, oben_gr=rumpf)
        if k % 4 == 1:       # Segelboot
            bz.stange((0.5, 0, 1.2), (0.5, 0, 14), 0.13, 6, 1)
            bz.flaeche([(0.3, 0, 2.2), (-5.2, 0.5, 2.2), (0.3, 0, 13.4)], 1)
            bz.flaeche([(0.3, 0.02, 13.4), (-5.2, 0.52, 2.2), (0.3, 0.02, 2.2)], 1)
            bz.flaeche([(0.9, 0, 1.9), (5.2, 0.3, 1.8), (0.7, 0, 11.6)], 2)
            bz.flaeche([(0.7, 0.02, 11.6), (5.2, 0.32, 1.8), (0.9, 0.02, 1.9)], 2)
        else:
            bz.quader(-l * 0.34, l * 0.16, -hb * 0.72, hb * 0.72, 1.3, 3.4, 1, 1)
            bz.quader(-l * 0.33, l * 0.165, -hb * 0.74, hb * 0.74, 1.9, 2.9, 3)
            bz.quader(-l * 0.1, l * 0.08, -hb * 0.45, hb * 0.45, 3.4, 5.0, 1, 1)
        o = bz.ob("Boot%d" % k, [M["rot"] if k % 3 == 0 else M["stahlblau"] if k % 3 == 1 else M["gruen"], M["weiss"], M["rot"], M["glasdunkel"]], w)
        r = 1 if k % 2 else -1
        A["boote"].append((o, (-210, -172, -330, -188, -260, -370, 98, -235, -300)[k], r, (k * 173) % 1300, 4.5 + (k * 1.7) % 4))
    # Spaziergänger am Kai und auf der Plaza
    weg = [(-72, -17, 0.05), (60, -50, 0.05), (140, -60, 0.05)]
    wn = [(-72, 17, 0.05), (60, 50, 0.05), (140, 60, 0.05)]
    A["leute"] = Leute("Mensch", M["schwarz"], [(weg, 1.3, k / 13, 1.0) for k in range(13)] + [(wn, 1.2, k / 7, 1.0) for k in range(7)], w)
    pl = einruecken(TRAPEZ, 2.0)
    pw = [(*p, Z_BACK + 0.95) for p in (pl[3], pl[0], pl[1])]
    A["plazaleute"] = Leute("Plazamensch", M["schwarz"], [(pw, 0.9, k / 22, 1.0) for k in range(22)], None)
    return w


def schiff(M, g, cont):
    """Riesiges Containerschiff, Bug nach −x."""
    nz = Netz()
    l, b = 230.0, 17.0
    um = lambda f, s: [(-l / 2 + s, 0), (-l / 2 + 26 + s * 0.4, -b * f), (l / 2 - 8, -b * f), (l / 2, -b * 0.75 * f), (l / 2, b * 0.75 * f), (l / 2 - 8, b * f), (-l / 2 + 26 + s * 0.4, b * f)]
    nz.prisma(um(0.86, 12), -3, 3.4, 1, None, None, oben_gr=um(0.94, 6))
    nz.prisma(um(0.94, 6), 3.4, 17, 0, 2, None, oben_gr=um(1.0, 0))
    nz.quader(l / 2 - 52, l / 2 - 36, -b, b, 17, 46, 3, 2)
    nz.quader(l / 2 - 54, l / 2 - 34, -b - 3, b + 3, 46, 49.5, 4, 2)
    nz.quader(l / 2 - 24, l / 2 - 13, -5, 5, 17, 52, 0, 5)
    nz.quader(l / 2 - 24.2, l / 2 - 12.8, -5.2, 5.2, 42, 47, 2, 2)
    ob = nz.ob("Schiff", [M["schiffblau"], M["rot"], M["weiss"], M["schifffenster"], M["glasdunkel"], M["schwarz"]], g)
    rnd = random.Random(4)
    cf = ["#d95f43", "#3f7fb8", "#e8b23c", "#58a267", "#e9edf0", "#8c5fa8", "#e08a3c"]
    orte, farben = [], []
    for i in range(12):
        x = -l / 2 + 42 + i * 12.8
        if x > l / 2 - 58:
            break
        for j in range(12):
            for h in range(rnd.randint(5, 8) if j in (0, 11) else 7):
                orte.append((x, -b + 2.2 + j * 2.75, 17.2 + 2.6 * h, 0, 1.0))
                farben.append(rnd.choice(cf))
    viele("Ladung", cont, orte, farben=farben, parent=g)
    ringe = []
    for k in range(6):
        ringe.append(objekt("Schall%d" % k, bm_mesh("SchallM", bm_torus(1.0, 0.014, 72, 8, 'Y'), M["schall"], True), g, (l / 2 - 18, 0, 54)))
    return ringe


def spirale(r=1.0, h=5.0, w=5, d=0.24):
    pts = [Vector((r * math.cos(2 * math.pi * w * k / 90), r * math.sin(2 * math.pi * w * k / 90), h * k / 90)) for k in range(91)]
    return bm_rohr(pts, d, 7)


def konzertsaal(M, g):
    """Der Saal als schlafendes Ei auf Federn: 12.500 Tonnen, 362 Federn. Mittelpunkt der Unterseite im Ursprung."""
    S = {}
    e = S["ei"] = leer("Ei", g, (0, 0, 5.0))
    bm = bm_kugel(1.0, 64, 40)
    for v in bm.verts:
        z = v.co.z
        f = 1.0 + 0.16 * (1 - z) * 0.5
        v.co = Vector((v.co.x * 27 * f, v.co.y * 17.5 * f, (max(z, -0.72) + 0.72) * 19.5))
    S["huelle"] = objekt("EiHuelle", bm_mesh("EiHuelleM", bm, M["ei"], True), e)
    # schlafendes Gesicht auf der Südseite
    fz = []
    for x in (-8.2, 8.2):
        pts = []
        for k in range(15):
            a = math.pi * (1.12 + 0.76 * k / 14)
            px, pz = x + 4.0 * math.cos(a), 19.6 + 3.2 * math.sin(a)
            pts.append(Vector((px, ei_y(px, pz) - 0.1, pz)))
        fz.append(objekt("Auge", bm_mesh("AugeM", bm_rohr(pts, 0.52, 8), M["schwarz"], True), e))
    pts = [Vector((x, ei_y(x, 11.6 + 0.045 * x * x) - 0.1, 11.6 + 0.045 * x * x)) for x in [-3.6 + 7.2 * k / 12 for k in range(13)]]
    fz.append(objekt("Mund", bm_mesh("MundM", bm_rohr(pts, 0.42, 8), M["schwarz"], True), e))
    for x in (-13.5, 13.5):
        w = objekt("Wange", bm_mesh("WangeM", bm_kugel(1.0, 20, 12, 2.7, 0.35, 1.7), M["rosa"], True), e, (x, ei_y(x, 14.2) + 0.05, 14.2), (0, 0, 0.35 * (1 if x > 0 else -1)))
        fz.append(w)
    S["gesicht"] = fz
    S["wach"], S["pupillen"] = [], []
    for x in (-8.2, 8.2):
        S["wach"].append((objekt("AugeWach", bm_mesh("AugeWachM", bm_kugel(1.0, 28, 18, 4.0, 1.5, 4.6), M["weiss"], True), e, (x, ei_y(x, 20.6) + 0.1, 20.6)), x))
        S["pupillen"].append((objekt("PupilleWach", bm_mesh("PupilleWachM", bm_kugel(1.0, 22, 14, 1.9, 0.8, 2.2), M["schwarz"], True), e, (x, 0, 20)), x))
    sz = Netz()                      # Schild am Bauch
    sz.flaeche([(-14.5, -20.6, 2.6), (14.5, -20.6, 2.6), (14.5, -20.6, 8.4), (-14.5, -20.6, 8.4)], 0, [(0, 0), (1, 0), (1, 1), (0, 1)])
    sz.quader(-14.5, 14.5, -20.5, -19.9, 2.6, 8.4, 1)
    for x in (-10, 10):
        sz.quader(x - 0.4, x + 0.4, -20.0, -17.0, 4.5, 6.0, 1)
    sz.ob("SaalSchild", [M["b_saal"], M["holzdunkel"]], e)
    # Schlafmütze
    m = S["muetze"] = leer("Muetze", e, (0, 0, 30.0))
    prof = [(0.05, 24)] + [(17.2 * (1 - (k / 12.0)) ** 0.8 + 0.1, 24 * k / 12.0) for k in range(12, -1, -1)]
    bm = bm_lathe([(17.2 * (1 - k / 14.0) ** 0.85 + 0.12, 25 * k / 14.0) for k in range(15)], 40)
    for v in bm.verts:
        h = v.co.z / 25
        v.co.x += 11 * h ** 2.2
        v.co.z -= 9 * h ** 3
        v.co.y *= 0.72
    objekt("MuetzeM", bm_mesh("MuetzeMM", bm, M["rot"], True), m)
    bm = bm_torus(16.6, 2.3, 44, 12)
    bmesh.ops.scale(bm, vec=(1, 0.74, 1), verts=bm.verts)
    objekt("Krempe", bm_mesh("KrempeM", bm, M["weiss"], True), m, (0, 0, 0.6))
    objekt("Bommel", bm_mesh("BommelM", bm_ico(3.3, 3), M["weiss"], True), m, (11.4, 0, 15.6))
    # Federn (sichtbar rund 90, stellvertretend für 362)
    fd = bm_mesh("Feder", spirale(), M["orange"], True)
    orte = []
    for i in range(-10, 11):
        for j in range(-6, 7):
            x, y = i * 2.75, j * 2.75
            if (x / 29) ** 2 + (y / 18.5) ** 2 <= 1.0:
                orte.append((x, y, 0, (i * 3 + j) % 6, 1.0))
    S["federn"] = viele("Federn", fd, orte, parent=g)
    tz = Netz()
    tz.prisma([(31 * math.cos(2 * math.pi * k / 48), 20 * math.sin(2 * math.pi * k / 48)) for k in range(48)], -1.2, 0, 0, 0, 0)
    S["teller"] = tz.ob("Teller", [M["beton"]], g)
    # Matratze (Vergleich)
    bm = bm_box(70, 44, 8.5, (0, 0, 3.4))
    me = bm_mesh("MatratzeM", bm, M["matratze"])
    S["matratze"] = objekt("Matratze", me, g)
    bevel(S["matratze"], 2.4, 5)
    S["zzz"] = []
    for k in range(3):
        o = WZ.text("Z%d" % k, "Z", 7.0, M["blauhell"], parent=g, tiefe=0.6)
        o.rotation_euler = (math.pi / 2, 0, 0)
        S["zzz"].append(o)
    return S


def ei_y(x, z):
    """Vorderseite (−y) der Saalhülle bei (x, z) – für Gesicht und Wangen."""
    q = z / 19.5 - 0.72
    f = 1.0 + 0.16 * (1 - q) * 0.5
    r2 = 1 - q * q - (x / (27 * f)) ** 2
    return -17.5 * f * math.sqrt(max(0.02, r2))


def kuerbis(M, g):
    S = {}
    bm = bm_kugel(1.0, 96, 48)
    for v in bm.verts:
        a = math.atan2(v.co.y, v.co.x)
        f = 1 - 0.13 * abs(math.sin(a * 6)) ** 6 * (1 - v.co.z ** 2) ** 0.4
        r = math.hypot(v.co.x, v.co.y)
        dell = 0.16 * math.exp(-(r / 0.28) ** 2) * (1 if v.co.z > 0 else -1)
        v.co = Vector((v.co.x * f * 50, v.co.y * f * 44, (v.co.z - dell) * 35 + 33))
    weg = [f for f in bm.faces if f.calc_center_median().z > 57.5]
    dk = bmesh.new()
    S["koerper"] = None
    # Deckel
    dm = bm.copy()
    bmesh.ops.delete(bm, geom=weg, context='FACES')
    dm.faces.ensure_lookup_table()
    bmesh.ops.delete(dm, geom=[f for f in dm.faces if f.calc_center_median().z <= 57.5], context='FACES')
    S["koerper"] = objekt("Kuerbis", bm_mesh("KuerbisM", bm, M["kuerbis"], True), g)
    S["koerper"].modifiers.new("Dicke", 'SOLIDIFY').thickness = 4.0
    S["deckel"] = leer("KuerbisDeckelE", g)
    objekt("KuerbisDeckel", bm_mesh("KuerbisDeckelM", dm, M["kuerbis"], True), S["deckel"])
    pts = [Vector((0, 0, 58)), Vector((1, 0, 66)), Vector((4, 1, 74)), Vector((10, 2, 79))]
    objekt("Stiel", bm_mesh("StielM", bm_rohr(pts, 3.4, 12), M["stielgruen"], True), S["deckel"])
    gz = Netz()              # Gesicht (Augen, Mund) auf der Südseite, warm leuchtend
    vorn = lambda x, z: -44 * math.sqrt(max(0.0, 1 - (x / 50) ** 2 - ((z - 33) / 35) ** 2)) - 0.9
    for tri in ([(-24, 38), (-9, 36), (-15, 51)], [(9, 36), (24, 38), (15, 51)], [(-3.5, 28), (3.5, 28), (0, 35)]):
        gz.flaeche([(x, vorn(x, z), z) for x, z in tri], 0)
    mund = [(-27, 25), (-19, 19), (-13, 21), (-9, 14.5), (-2, 13), (0, 17), (6, 13.2), (12, 16), (15, 21.5), (20, 19.5), (27, 25), (16, 23.5), (6, 21), (3, 23.5), (-3, 21), (-14, 24.5)]
    for q in ([0, 1, 2, 15], [2, 3, 14, 15], [3, 4, 5, 14], [5, 13, 14], [5, 6, 12, 13], [6, 7, 11, 12], [7, 8, 11], [8, 9, 10, 11]):
        gz.flaeche([(mund[i][0], vorn(*mund[i]) - 0.1, mund[i][1]) for i in q], 0)
    S["gesicht"] = gz.ob("KuerbisGesicht", [M["leuchtgelb"]], g)
    return S


def loeffel(M, g):
    bm = bm_kugel(1.0, 32, 18, 13.0, 17.0, 5.0)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.calc_center_median().z > 0.6], context='FACES')
    e = leer("LoeffelE", g)
    o = objekt("LoeffelL", bm_mesh("LoeffelLM", bm, M["silber"], True), e)
    o.modifiers.new("Dicke", 'SOLIDIFY').thickness = 0.8
    st = bm_rohr([Vector((0, 16, 0.2)), Vector((0, 26, 6)), Vector((0, 44, 26)), Vector((0, 62, 58)), Vector((0, 72, 90)), Vector((0, 78, 122))], 2.0, 12)
    objekt("LoeffelS", bm_mesh("LoeffelSM", st, M["silber"], True), e)
    return e


# ======================= Szene =======================
def bauen():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    AKTIV["coll"] = None
    sc = bpy.context.scene
    render_einstellungen(sc)
    A = {"sc": sc, "K": Kamera(sc), "himmel": Himmel(sc)}
    M = MAT
    M.update(weiss=matt("Weiss", "#fdfdfb"), creme=matt("Creme", "#f4eeda"), schwarz=matt("Schwarz", "#17181c", 0.6, 0.3), fuge=matt("Fuge", "#b9bec4"), rot=matt("Rot", "#dd4b36", 0.5, 0.4),
             gruen=matt("Gruen", "#4d9c62", 0.6, 0.3), stahlblau=matt("Stahlblau", "#3f86c2", 0.5, 0.4), beton=matt("Beton", "#c9ccd0"), kai=matt("Kai", "#e6dfcd"),
             kaimauer=matt("Kaimauer", "#a9a595"), holz=matt("Holz", "#d9b27c"), holzdunkel=matt("HolzDunkel", "#9c7146"), glasdunkel=matt("GlasDunkel", "#3c5872", 0.12, 0.8),
             sims=matt("Sims", "#d8cfc0"), dach=matt("DachK", "#cfcbbd"), luke=matt("Luke", "#5b3a34"), sack=matt("Sack", "#e0bb86"), kupfer=matt("Kupfer", "#83bda8", 0.6, 0.3),
             backglatt=matt("BackGlatt", "#b9583f"), gelb=matt("Gelb", "#f5b820", 0.5, 0.4), orange=matt("Orange", "#f08a2c", 0.45, 0.45), silber=matt("Silber", "#d7dde3", 0.25, 0.7, 0.5),
             ei=matt("Ei", "#fbf5e8", 0.6, 0.3), rosa=matt("Rosa", "#f4a99a"), blauhell=matt("BlauHell", "#4fa3e0", 0.5, 0.3), kuerbis=matt("KuerbisF", "#ef8a2a", 0.5, 0.4),
             stielgruen=matt("StielGruen", "#6d8f3c"), leuchtgelb=matt("LeuchtGelb", "#ffd93b", leucht=1.0), schiffblau=matt("SchiffBlau", "#2c5f95", 0.5, 0.4),
             schlamm=matt("Schlamm", "#8a6a4a", 0.5, 0.35), lack=eigenfarbe("Lack", 0.45, 0.4), reifen=matt("Reifen", "#22252a"), pfahl=matt("Pfahl", "#d9d3c4"),
             pfahlneu=matt("PfahlNeu", "#f5a623", 0.55, 0.35), schall=WZ.emission("Schall", F("#ffffff"), 1.0))
    M["laub"] = laub()
    M["glassplitter"] = matt("Glassplitter", "#dff1fb", 0.2, 0.7, leucht=0.25)
    M["wasser"] = wasser(tief="#69a9c5", hell="#8ac3d8", rau=0.42, wellen=0.0)
    M["rasen"] = fleckig("Rasen", "#a3cf83", "#b9dd98", 0.008, detail=3.0)
    M["back"] = fenster("Backstein", "#bf5f45", ("#4a3a3a", "#5d4a49"), 3.15, 5.1, 1.15, 1.2, "#e8ded0", 0, 0, streu=0.05)
    M["back2"] = matt("Backstein2", "#c96a4e")
    M["backinnen"] = fenster("BacksteinInnen", "#cf7a5e", ("#cfe3f2", "#e2eef6"), 3.15, 5.1, 1.15, 1.2, None, 0, 0, streu=0.05)
    M["backstadt"] = fenster("BackStadt", "#b9583f", ("#6b4a45", "#7c5a52"), 3.4, 4.2, 1.4, 2.2, None, streu=0.05)
    M["glaswand"] = glasfassade("Glaswand", 4.3, 3.35, 0.2, 0.26, ("#6a9cc4", "#9bc6e0", "#d3e9f4"), "#f4fafc", 0.14, 0.75, 0.45, aufbau=True)
    M["linse"] = matt("Linse", "#cfe6f3", 0.08, 0.9)
    M["linse2"] = scheibenglas()
    M["dachglanz"] = glasfassade("DachGlanz", 2.4, 2.4, 0.5, 0.5, ("#e9eef0", "#f3f4ef", "#fbf9f0"), "#dfe5e6", 0.5, 0.4, 0.3)
    M["schifffenster"] = fenster("SchiffFenster", "#f6f8f9", ("#41586e", "#5f7a92"), 2.6, 3.3, 1.5, 1.2)
    M["matratze"] = streifen("MatratzeS", "#ffffff", "#7fb2e0", 5.0, 2.2)
    for n, d in (("rechnung", "elphi_rechnung.png"), ("preis", "elphi_preis.png"), ("chips", "elphi_chips.png"), ("finger", "elphi_finger.png"), ("dich", "elphi_dich.png"), ("kakao", "elphi_kakao.png"), ("saal", "elphi_saal.png")):
        M["b_" + n] = bildmat("B_" + n, os.path.join(BILDER, d), 0.85, 0.08)
    welt_bauen(M, A)
    A["fig"] = FG.besetzung()
    G = A["g"] = {}

    def gruppe(name, loc=(0, 0, 0)):
        G[name] = leer("G_" + name, None, loc)
        return G[name]
    A["speicher"] = speicher(M, gruppe("speicher"))
    A["krone"] = krone(M, gruppe("krone"))
    # Seile, an denen die Krone hängt (Bild 1)
    g = gruppe("haken")
    hz = Netz()
    for x, y in ((-48, -10), (48, -30), (48, 30), (-48, 10)):
        hz.stange((x, y, dach_z(x, y)), (0, 0, 190), 0.45, 6, 0)
    hz.stange((0, 0, 190), (0, 0, 420), 1.1, 8, 0)
    hz.quader(-5, 5, -3.5, 3.5, 186, 198, 1)
    hz.ob("Haken", [M["schwarz"], M["gelb"]], g)
    # Schlamm und Spritzer
    g = gruppe("schlamm")
    n = 90
    def wulst(u, v):
        a = 2 * math.pi * u
        q = trapez_punkt(u)
        nn = Vector((q[0], q[1])).normalized()
        r = 2.0 + 9.0 * v
        h = 8.5 * math.sin(math.pi * v) * (0.8 + 0.3 * math.sin(a * 9) + 0.2 * math.sin(a * 17 + 1))
        return (q[0] + nn.x * (r - 3.0), q[1] + nn.y * (r - 3.0), h - 0.3)
    sz = Netz()
    sz.gitter(wulst, n, 8, 0, zu_u=True)
    A["wulst"] = sz.ob("Wulst", [M["schlamm"]], g)
    A["spritzer"] = []
    rnd = random.Random(6)
    for k in range(70):
        u = rnd.random()
        q = trapez_punkt(u)
        o = objekt("Spritzer", bm_mesh("SpritzerM", bm_ico(1.0, 2), M["schlamm"] if k % 3 else M["wasserhell"] if "wasserhell" in M else M["weiss"], True), g)
        A["spritzer"].append((o, q, rnd.uniform(9, 26), rnd.uniform(16, 34), rnd.uniform(0.6, 2.4), rnd.uniform(0, 0.35)))
    # ---- Schnitt durch den Boden (Bild 2 und 3) ----
    g = gruppe("schnitt", (0, -3000, 0))
    schnitt(M, g, A)
    # ---- Tausendfüßler ----
    g = gruppe("fuessler")
    fuessler(M, g, A)
    A["kuerbis"] = kuerbis(M, gruppe("kuerbis", (0, 0, 0.5)))
    A["loeffel"] = loeffel(M, gruppe("loeffel"))
    # ---- Fensterscheibe, Chips, Waage, Ball ----
    fenster_set(M, gruppe("scheibe", (-22, -78, 0)), A)
    # ---- Schiff ----
    A["schall"] = schiff(M, gruppe("schiff", (0, -118, WASSER_Z)), A["container"])
    # ---- Stecknadel ----
    nadel_set(M, gruppe("nadel", (0, 0, -900)), A)
    # ---- Saal ----
    A["saal"] = konzertsaal(M, gruppe("saal", (10, 4, 43.4)))
    G["saal"].scale = (0.88,) * 3
    # ---- Badezimmer / Wandplatten ----
    wand_set(M, gruppe("wand", (0, 0, 1500)), A)
    A["feuerwerk"] = feuerwerk_bauen(M, gruppe("feuerwerk"))
    # ---- Rolltreppe ----
    tube_set(M, gruppe("tube", (0, 0, 3000)), A)
    # ---- Rechnung ----
    rechnung_set(M, gruppe("rechnung"), A)
    steg_bauen(M, gruppe("steg"))
    A["T"] = FILM.T
    return sc, A


def streifen(name, a, b, abstand, breite):
    m, nt, out = neues_mat(name)
    tc = N(nt, 'ShaderNodeTexCoord')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, tc.outputs['Object'], sep.inputs[0])
    f = MW._farbmisch(nt, MW._linien(nt, sep.outputs['X'], abstand, breite, MW._pix(nt)), a, b)
    p = MW._bsdf(nt, 0.9, 0.1)
    L(nt, f, p.inputs['Base Color'])
    MW._fertig(nt, out, p.outputs[0])
    return m


def trapez_punkt(u):
    """Punkt auf dem Umriss des Hauses, u = 0…1."""
    ls = [(Vector(TRAPEZ[(i + 1) % 4]) - Vector(TRAPEZ[i])).length for i in range(4)]
    s = (u % 1.0) * sum(ls)
    for i in range(4):
        if s <= ls[i]:
            p = Vector(TRAPEZ[i]).lerp(Vector(TRAPEZ[(i + 1) % 4]), s / ls[i])
            return (p.x, p.y)
        s -= ls[i]
    return TRAPEZ[0]


def schnitt(M, g, A):
    """Boden aufgeschnitten: Wasser, Schlamm, Sand; davor die Pfähle; darüber das Lager."""
    nz = Netz()
    lagen = [("#7fb9d2", -3.2, -10.5), ("#8f6f4d", -10.5, -29.0), ("#dcc07f", -29.0, -43.0), ("#b98f5c", -43.0, -120.0)]
    ms = []
    vorn = (24, 24, -23, -23)
    for k, (f, z1, z0) in enumerate(lagen):
        ms.append(fleckig("Lage%d" % k, f, WZ_hell(f), 0.09, nebel=False))
        nz.quader(-330, 330, vorn[k], 160, z0, z1, k, k)
    ms.append(M["kai"])
    # Steine und Muscheln in den Lagen
    rnd = random.Random(3)
    for _ in range(150):
        x, z = rnd.uniform(-120, 120), rnd.uniform(-60, -12)
        if z > -28:
            nz.zylinder(x, 23.6, rnd.uniform(0.5, 1.5), z, z + rnd.uniform(0.6, 1.5), 7, 5, 5)
        else:
            nz.zylinder(x, -23.3, rnd.uniform(0.7, 2.2), z * 1.3 + 4, z * 1.3 + 4 + rnd.uniform(0.8, 2.2), 7, 5, 5)
    ms.append(matt("Steine", "#c7ad86", nebel=False))
    nz.ob("Lagen", ms, g)
    # alte Pfähle (Reihen bis in die Tiefe)
    pz = Netz()
    pz.zylinder(0, 0, 0.62, -31, -1.5, 12, 0)
    pm = pz.mesh("Pfahl", [M["pfahl"]])
    alt = [(-60 + 4.8 * i + (j % 2) * 0.6, -16 + 6.4 * j, 0, 0, 1.0) for i in range(26) for j in range(6)]
    A["pfaehle_alt"] = viele("PfaehleAlt", pm, alt, parent=g)
    pz = Netz()
    pz.zylinder(0, 0, 0.72, -35, -1.5, 12, 0)
    pn = pz.mesh("PfahlN", [M["pfahlneu"]])
    A["pfaehle_neu"] = []
    for i in range(25):
        A["pfaehle_neu"].append(viele("PfaehleNeu%d" % i, pn, [(-57.6 + 4.8 * i + (j % 2) * 0.6, -12.8 + 6.4 * j, 0, 0, 1.0) for j in ((0, 2, 4) if i % 2 else (0, 1, 3))], parent=g))
    # Lagerhaus im Schnitt: Rückwand, Decken, Säcke
    hz = Netz()
    hz.quader(-86, 86, -20, 23.5, -1.6, 0.0, 2, 2, 2)
    hz.quader(-63, 63, 20, 22, 0, Z_BACK, 1)
    for s in (-1, 1):
        hz.quader(s * 62 - 1, s * 62 + 1, -14, 22, 0, Z_BACK, 0)
    for k in range(5):
        hz.quader(-61, 61, -14, 20, 7.2 * k, 7.2 * k + 0.9, 2)
    hz.quader(-64, 64, -15, 22, Z_BACK - 1, Z_BACK + 0.6, 2)
    for x in range(-48, 60, 16):
        hz.quader(x - 0.8, x + 0.8, -13, -11.4, 0, Z_BACK, 2)
    A["lagerhaus"] = leer("Lagerhaus", g)
    hz.ob("LagerhausM", [M["back"], M["backinnen"], M["beton"]], A["lagerhaus"])
    sack = bpy.data.meshes["Sack"]
    orte = []
    for k in range(5):
        for i in range(27):              # ordentliche Stapel, vorn gut zu sehen
            x = -57.5 + 4.4 * i
            if abs(((x + 48) % 16) - 0) < 1.6 or rnd.random() < 0.1:
                continue
            for h in range(rnd.randint(1, 3)):
                for y in (-10.2, -6.5):
                    orte.append((x + rnd.uniform(-0.25, 0.25), y + rnd.uniform(-0.3, 0.3), 7.2 * k + 1.75 + h * 1.55, rnd.uniform(-0.12, 0.12), rnd.uniform(1.25, 1.4)))
    viele("LagerSaecke", sack, orte, parent=A["lagerhaus"])
    kz = Netz()                  # Schild
    kz.flaeche([(-17, -16.6, 37.6), (17, -16.6, 37.6), (17, -16.6, 46.1), (-17, -16.6, 46.1)], 0, [(0, 0), (1, 0), (1, 1), (0, 1)])
    kz.quader(-17, 17, -16.5, -15.8, 37.6, 46.1, 1)
    A["schild"] = kz.ob("KakaoSchild", [M["b_kakao"], M["holzdunkel"]], A["lagerhaus"])
    # Orchester auf dem Dach
    o = A["orchester"] = leer("Orchester", g, (0, 0, Z_BACK + 0.6))
    spieler = person_mesh("Spieler", M["schwarz"], None, arme=(1.1, 1.5))
    orte = []
    for r, m in ((8, 9), (14, 15), (20, 21), (26, 27)):
        for i in range(m):
            a = math.pi * (0.06 + 0.88 * i / (m - 1))
            orte.append((r * 1.9 * math.cos(a), -9 + r * 0.95 * math.sin(a), 0, a + math.pi / 2, 3.0))
    viele("SpielerO", spieler, orte, parent=o)
    dirigent = objekt("Dirigent", person_mesh("DirigentM", M["schwarz"], None, arme=(2.4, 2.0)), o, (0, -11, 1.2), (0, 0, math.pi), 3.4)
    fz = Netz()              # Flügel, Tuba, Pauken, Kontrabässe – übergroß
    fl = [(-7, -4), (5, -4), (6, 0), (3, 4), (-2, 7), (-7, 7)]
    fz.prisma([(x - 27, y - 3) for x, y in fl], 4.2, 6.6, 0, 0, 0)
    fz.flaeche([(x - 27, y - 3, 7.0 + 0.9 * (y + 4)) for x, y in fl], 0)
    fz.flaeche([(x - 27, y - 3, 7.0 + 0.9 * (y + 4)) for x, y in reversed(fl)], 0)
    fz.quader(-34.5, -21.5, -9.2, -7.0, 4.4, 5.1, 1)
    for x, y in ((-33, -6), (-23, -6), (-31, 3)):
        fz.zylinder(x, y, 0.45, 0, 4.2, 8, 0)
    for x in (22, 29, 36):
        fz.zylinder(x, 4, 3.4, 1.6, 5.4, 24, 2, 1, 2, r1=3.6)
    for x in (17, 41):
        for (z, sx) in ((4.6, 2.9), (9.0, 2.2)):
            fz.zylinder(x, 9, sx, z - 2.4, z + 2.4, 18, 3, 3, 3, r1=sx * 0.8)
        fz.balken((x, 9, 11), (x, 9, 18), 0.7, 0.7, 0)
    fz.ob("Instrumente", [M["schwarz"], M["weiss"], M["gelb"], M["holzdunkel"]], o)
    tb = objekt("Tuba", bm_mesh("TubaM", bm_lathe([(1.0, 0), (1.3, 4), (1.9, 8), (3.4, 11.5), (6.2, 14.0), (6.6, 14.4)], 32), M["gelb"], True), o, (31, 12, 1.0), (math.radians(14), 0, 0))
    tb.modifiers.new("Dicke", 'SOLIDIFY').thickness = 0.4
    objekt("TubaR", bm_mesh("TubaRM", bm_torus(3.3, 1.0, 36, 12, 'Y'), M["gelb"], True), o, (31, 10.6, 4.4))


def WZ_hell(f):
    f = f.lstrip('#')
    return "#" + "".join("%02x" % min(255, int(int(f[i:i + 2], 16) * 1.08 + 8)) for i in (0, 2, 4))


def fuessler(M, g, A):
    """Das Lagerhaus als Tausendfüßler: viele Beine mit Schuhen, Augen, Fühler. Läuft nach −x."""
    e = A["fuessler"] = leer("FuesslerE", g)
    A["f_huelle"] = objekt("FuesslerHaus", A["speicher"]["huelle"].data, e, (0, 0, 13))
    objekt("FuesslerDach", A["speicher"]["dach"].data, e, (0, 0, 13))
    bz = Netz()
    bz.stange((0, 0, 0.4), (0, 0, -12.2), 0.85, 10, 0)
    bz.quader(-2.9, 1.1, -1.15, 1.15, -13.4, -11.6, 1, 1)
    bz.quader(-2.95, 1.15, -1.2, 1.2, -13.6, -13.1, 2, 2)
    bm = bz.mesh("Bein", [M["pfahlneu"], M["rot"], M["weiss"]])
    A["beine"] = []
    n = 30
    for i in range(n):
        x = -59 + 118 * i / (n - 1)
        ys, yn = rand_y(x)
        for s, y in ((0, ys + 2.0), (1, yn - 2.0)):
            A["beine"].append((objekt("Bein", bm, e, (x, y, 13)), i, s))
    for y in (-5.6, 5.6):     # Augen an der Westspitze
        k = objekt("Auge", bm_mesh("AugeW", bm_kugel(4.6, 28, 18), M["weiss"], True), e, (-63.5, y, 40))
        p = objekt("Pupille", bm_mesh("AugeP", bm_kugel(2.3, 20, 14), M["schwarz"], True), e, (-67.0, y - 0.6, 40.4))
        A.setdefault("pupillen", []).append((p, y))
        pts = [Vector((-61, y * 0.7, 50)), Vector((-64, y * 1.0, 60)), Vector((-70, y * 1.7, 66)), Vector((-77, y * 2.4, 67))]
        objekt("Fuehler", bm_mesh("FuehlerM", bm_rohr(pts, 0.7, 8), M["schwarz"], True), e)
        objekt("FuehlerK", bm_mesh("FuehlerKM", bm_kugel(1.9, 16, 10), M["pfahlneu"], True), e, pts[-1])
    mund = [Vector((-63.7 - 0.3, -5.5 + 11 * k / 12, 31.5 - 2.4 * math.sin(math.pi * k / 12))) for k in range(13)]
    objekt("Grinsen", bm_mesh("GrinsenM", bm_rohr(mund, 0.6, 8), M["schwarz"], True), e)


def fenster_set(M, g, A):
    """Ponton im Wasser vor dem Haus: eine Scheibe in Originalgröße, Chipsdose, Waage mit Sportwagen, Fußball."""
    pz = Netz()
    pz.zylinder(0, 0, 15, WASSER_Z - 0.6, 0.6, 64, 1, 0)
    pz.zylinder(0, 0, 15.3, -0.6, 0.1, 64, 2, 2)
    pz.ob("Ponton", [M["creme"], M["holzdunkel"], M["rot"]], g)
    B = A["ps"] = {}
    # biegsame Scheibe: 28 × 28 Gitter, Breite 3,6, Höhe 4,3
    e = B["scheibe"] = leer("ScheibeE", g, (0, 0, 4.2))
    for nm, mt in (("Glasscheibe", M["linse2"] if "linse2" in M else M["linse"]), ("Chip", None)):
        nz = Netz()
        nz.gitter(lambda u, v: ((u - 0.5) * 3.6, 0, (v - 0.5) * 4.3), 28, 28, 0, (3.6, 4.3))
        if mt is None:
            mt = M["chip"] = fleckig("ChipF", "#f2b63e", "#f8cf6a", 1.6, 0.7, 3.0, nebel=False, objekt=True)
        B[nm] = nz.ob(nm, [mt], e)
        if nm == "Chip":
            B[nm].modifiers.new("Dicke", 'SOLIDIFY').thickness = 0.09
    rz = Netz()
    B["rahmenpunkte"] = 40
    B["rahmen"] = objekt("Rahmen", bm_mesh("RahmenM", bm_rohr([Vector((0, 0, k * 0.1)) for k in range(41)], 0.075, 8), M["weiss"], True), e)
    # Chipsdose
    d = B["dose"] = leer("Dose", g, (3.7, 1.6, 0.6))
    bm = bm_zyl(1.25, 1.25, 5.4, 48, deckel=False)
    me = bpy.data.meshes.new("DoseM")
    dz = Netz()
    seg = 48
    for k in range(seg):
        a0, a1 = 2 * math.pi * k / seg, 2 * math.pi * (k + 1) / seg
        f = lambda a: ((a / (2 * math.pi) + 0.25) * 2.0) % 2.0
        u0 = k / seg * 2.0 - 0.5
        u1 = (k + 1) / seg * 2.0 - 0.5
        p = lambda a, z: (1.25 * math.sin(a - math.pi), 1.25 * math.cos(a - math.pi), z)
        a0, a1 = -math.pi + 2 * math.pi * k / seg, -math.pi + 2 * math.pi * (k + 1) / seg
        p = lambda a, z: (1.25 * math.sin(a), -1.25 * math.cos(a), z)
        uu = lambda a: 0.5 + a / math.pi * 1.0
        dz.flaeche([p(a0, 0), p(a1, 0), p(a1, 5.4), p(a0, 5.4)], 0, [(uu(a0), 0), (uu(a1), 0), (uu(a1), 1), (uu(a0), 1)], True)
    dz.zylinder(0, 0, 1.32, 5.35, 5.6, 48, 1, 1)
    dz.zylinder(0, 0, 1.3, -0.02, 0.14, 48, 1, 1)
    dz.ob("DoseO", [M["b_chips"], M["weiss"]], d)
    bm.free()
    # Waage
    w = B["waage"] = leer("Waage", g, (0, 1.0, 0.6))
    wz = Netz()
    wz.zylinder(0, 0, 1.6, 0, 0.35, 40, 0, 0)
    wz.zylinder(0, 0, 0.24, 0.35, 5.45, 16, 0)
    wz.ob("WaageFuss", [M["silber"]], w)
    objekt("WaageKugel", bm_mesh("WaageKugelM", bm_kugel(0.42, 20, 14), M["gelb"], True), w, (0, 0, 5.55))
    b = B["balken"] = leer("WaageBalken", w, (0, 0, 5.45))
    bz = Netz()
    bz.balken((-3.55, 0, 0), (3.55, 0, 0), 0.24, 0.3, 0)
    bz.ob("BalkenM", [M["silber"]], b)
    B["schalen"] = []
    for s in (-1, 1):
        q = leer("Schale%d" % s, w)
        sz = Netz()
        for (x, y) in ((-2.2, 0), (2.2, 0), (0, -1.3), (0, 1.3)):
            sz.stange((0, 0, 0), (x * 0.98, y * 0.98, -3.6), 0.03, 5, 0)
        sz.zylinder(0, 0, 1.0, -3.78, -3.6, 48, 0, 0)
        so = sz.ob("SchaleM", [M["silber"]], q)
        for v in so.data.vertices:
            if v.co.z < -3.5 and math.hypot(v.co.x, v.co.y) <= 1.01 and abs(v.co.z + 3.69) < 0.12:
                v.co.x *= 2.3
                v.co.y *= 1.4
        B["schalen"].append((q, s))
    # kleine Scheibe in der linken Schale
    ls = leer("ScheibeKlein", B["schalen"][0][0], (0, 0, -3.6))
    nz = Netz()
    nz.gitter(lambda u, v: ((u - 0.5) * 2.5, -0.55 * math.sin(math.pi * u) * math.sin(math.pi * v), v * 2.95 + 0.1), 20, 20, 0, (3.6, 4.3))
    so = nz.ob("ScheibeKleinM", [M["linse2"]], ls)
    um = []
    for k in range(40):
        f = k / 40 * 4
        i, r = int(f), f - int(f)
        u, v = [(r, 0), (1, r), (1 - r, 1), (0, 1 - r)][i]
        um.append(Vector(((u - 0.5) * 2.5, -0.55 * math.sin(math.pi * u) * math.sin(math.pi * v), v * 2.95 + 0.1)))
    objekt("RahmenKlein", bm_mesh("RahmenKleinM", bm_rohr(um + [um[0]], 0.07, 8), M["weiss"], True), ls)
    # Sportwagen rechts
    sp = leer("Sportwagen", B["schalen"][1][0], (0, 0, -3.6), (0, 0, math.radians(-62)))
    objekt("SportwagenM", sportwagen(M), sp, skala=0.84)
    B["preise"] = []
    for k, (q, s) in enumerate(B["schalen"]):       # Preisschilder
        pz2 = Netz()
        pz2.flaeche([(-0.95, 0, -0.42), (0.95, 0, -0.42), (0.95, 0, 0.42), (-0.95, 0, 0.42)], 0, [(0, 0), (1, 0), (1, 1), (0, 1)])
        pz2.flaeche([(-0.95, 0.04, -0.42), (-0.95, 0.04, 0.42), (0.95, 0.04, 0.42), (0.95, 0.04, -0.42)], 1)
        o = pz2.ob("Preis%d" % k, [M["b_preis"], M["weiss"]], q, (0.0, -1.62, -4.05))
        o.rotation_euler = (math.radians(-8), math.radians(-3 + 6 * k), 0)
        B["preise"].append(o)
    B["ball"] = objekt("Ball", fussball_mesh(M, 0.36), g)
    # große Scheibe im Holzgestell (Fußball-Bild)
    gs = B["gestell"] = leer("Gestell", g, (0.6, 0, 0.6))
    nz = Netz()
    f = lambda u, v: ((u - 0.5) * 3.6, -0.6 * math.sin(math.pi * u) * math.sin(math.pi * v), 0.45 + v * 4.3)
    nz.gitter(f, 24, 24, 0, (3.6, 4.3))
    so = nz.ob("GestellScheibe", [M["linse2"]], gs)
    um = []
    for k in range(48):
        q = k / 48 * 4
        i, r = int(q), q - int(q)
        um.append(Vector(f(*[(r, 0), (1, r), (1 - r, 1), (0, 1 - r)][i])))
    objekt("GestellRahmen", bm_mesh("GestellRahmenM", bm_rohr(um + [um[0]], 0.1, 8), M["weiss"], True), gs)
    hz = Netz()
    for x in (-1.5, 1.5):
        hz.balken((x, -1.0, 0.12), (x, 1.3, 0.12), 0.22, 0.22, 0)
        hz.balken((x, 1.2, 0.15), (x, 0.2, 3.6), 0.16, 0.16, 0)
        hz.balken((x, -0.75, 0.2), (x, -0.75, 0.5), 0.22, 0.22, 0)
    hz.balken((-1.7, 0, 0.3), (1.7, 0, 0.3), 0.3, 0.25, 0)
    hz.ob("GestellHolz", [M["holz"]], gs)
    pz2 = Netz()
    pz2.flaeche([(-0.95, 0, -0.42), (0.95, 0, -0.42), (0.95, 0, 0.42), (-0.95, 0, 0.42)], 0, [(0, 0), (1, 0), (1, 1), (0, 1)])
    o = B["preisg"] = pz2.ob("PreisG", [M["b_preis"]], gs, (1.35, -0.95, 0.95))
    # Sprung im Glas, sobald der Ball trifft (sternförmig, folgt der Wölbung)
    rnd = random.Random(12)
    tu, tv = 0.5, 0.60
    tr = Vector(f(tu, tv))
    sz = Netz()
    strahlen = []
    for k in range(13):
        a = 2 * math.pi * (k + rnd.uniform(-0.25, 0.25)) / 13
        l = rnd.uniform(0.75, 1.75)
        pts = []
        for j in range(7):
            q = j / 6 * l
            aa = a + (rnd.uniform(-0.10, 0.10) if j else 0)
            u, v = klemme(tu + q * math.cos(aa) / 3.6, 0.02, 0.98), klemme(tv + q * math.sin(aa) / 4.3, 0.02, 0.98)
            pts.append(Vector(f(u, v)) - tr + Vector((0, -0.03, 0)))
        strahlen.append(pts)
        for a0, b0 in zip(pts, pts[1:]):
            if (b0 - a0).length > 1e-4:
                sz.stange(a0, b0, 0.03, 5, 0)
    for j in (2, 3, 4):
        for k in range(13):
            if rnd.random() < 0.72:
                sz.stange(strahlen[k][j], strahlen[(k + 1) % 13][j], 0.022, 5, 0)
    B["sprung"] = sz.ob("Sprung", [M["weiss"]], gs, tuple(tr))
    B["splitter"] = []
    for k in range(16):              # kleine Glassplitter fliegen nach vorn
        pz3 = Netz()
        a, g_ = rnd.uniform(0, 6.28), rnd.uniform(0.10, 0.24)
        p3 = [(g_ * math.cos(a + q + rnd.uniform(-0.4, 0.4)), g_ * math.sin(a + q + rnd.uniform(-0.4, 0.4))) for q in (0, 2.1, 4.2)]
        pz3.flaeche([(x, -0.015, z) for x, z in p3], 0)
        pz3.flaeche([(x, 0.015, z) for x, z in reversed(p3)], 0)
        o3 = pz3.ob("Splitter", [M["glassplitter"]], gs, tuple(tr))
        B["splitter"].append((o3, rnd.uniform(-2.6, 2.6), rnd.uniform(-4.6, -1.6), rnd.uniform(0.2, 3.6), rnd.uniform(-9, 9)))
    B["trefferpunkt"] = tr
    o.rotation_euler = (math.radians(-6), math.radians(8), 0)


def scheibenglas(name="Scheibenglas"):
    """Fensterglas im Zeichen-Stil: halb durchsichtig, helle Schrägstreifen, feine Punktreihe wie beim echten Haus."""
    m, nt, out = neues_mat(name)
    u, v = MW._uv(nt)
    s = MW._pix(nt)
    d = MW._mathe(nt, 'ADD', u, MW._mathe(nt, 'MULTIPLY', v, 0.62))
    st = MW._mathe(nt, 'MAXIMUM', MW._linien(nt, d, 20.0, 0.62, s, -2.15), MW._linien(nt, d, 20.0, 0.22, s, -2.95))
    f = MW._farbmisch(nt, st, "#a9d4ee", "#ffffff")
    p = MW._bsdf(nt, 0.08, 0.9)
    L(nt, f, p.inputs['Base Color'])
    tr = N(nt, 'ShaderNodeBsdfTransparent', Color=(0.86, 0.95, 1.0, 1))
    mx = N(nt, 'ShaderNodeMixShader')
    L(nt, MW._mathe(nt, 'MULTIPLY_ADD', st, 0.38, 0.5), mx.inputs['Fac'])
    L(nt, tr.outputs[0], mx.inputs[1])
    L(nt, p.outputs[0], mx.inputs[2])
    L(nt, mx.outputs[0], out.inputs[0])
    try:
        m.surface_render_method = 'BLENDED'
        m.use_transparent_shadow = True
        m.show_transparent_back = False
    except Exception:
        pass
    return m


def fussball_mesh(M, r):
    """Klassischer Lederball: 12 schwarze Fünfecke und 20 weiße Sechsecke als leicht gewölbte Stücke, dazwischen die Naht."""
    ib = bm_ico(1.0, 1)
    ib.verts.ensure_lookup_table()
    V = [v.co.normalized() for v in ib.verts]
    nachbar = {v.index: [e.other_vert(v).index for e in v.link_edges] for v in ib.verts}
    dreieck = [[v.index for v in f.verts] for f in ib.faces]
    ib.free()
    teile = []
    for i, nb in nachbar.items():
        n = V[i]
        a = n.orthogonal().normalized()
        b = n.cross(a)
        nb = sorted(nb, key=lambda j: math.atan2((V[j] - n).dot(b), (V[j] - n).dot(a)))
        teile.append(([V[i].lerp(V[j], 1 / 3) for j in nb], 1))
    for (i, j, k) in dreieck:
        teile.append(([V[i].lerp(V[j], 1 / 3), V[i].lerp(V[j], 2 / 3), V[j].lerp(V[k], 1 / 3), V[j].lerp(V[k], 2 / 3), V[k].lerp(V[i], 1 / 3), V[k].lerp(V[i], 2 / 3)], 0))
    nz = Netz()
    ringe, seg = 5, 5
    for ecken, m in teile:
        c = sum(ecken, Vector()) / len(ecken)
        if (ecken[1] - ecken[0]).cross(ecken[2] - ecken[1]).dot(c) < 0:
            ecken = list(reversed(ecken))
        rand = [ecken[k].lerp(ecken[(k + 1) % len(ecken)], q / seg) for k in range(len(ecken)) for q in range(seg)]

        def p(k, u):
            x = c.lerp(rand[k % len(rand)], 0.955 * u)
            return x.normalized() * r * (1.0 - 0.055 * u ** 7)
        for q in range(ringe):
            u0, u1 = (q / ringe) ** 0.7, ((q + 1) / ringe) ** 0.7
            for k in range(len(rand)):
                nz.flaeche([p(k, u1), p(k + 1, u1), p(k + 1, u0), p(k, u0)] if q else [p(k, u1), p(k + 1, u1), p(0, 0)], m, glatt=True)
    bk = bm_ico(r * 0.955, 4)
    kern = [[v.co.copy() for v in f.verts] for f in bk.faces]
    bk.free()
    for f in kern:
        nz.flaeche(f, 2, glatt=True)
    return nz.mesh("BallM", [M["weiss"], M["schwarz"], M["fuge"]], verbinden=True)


def sportwagen(M):
    """Flacher roter Sportwagen, Front nach −y, 4,5 m lang."""
    nz = Netz()
    seit = [(-2.25, 0.28), (2.2, 0.3), (2.28, 0.62), (2.12, 0.86), (1.2, 0.92), (0.2, 0.86), (-0.9, 0.72), (-1.9, 0.6), (-2.3, 0.44)]
    n = len(seit)

    def bx(z, y):
        return 0.98 - 0.16 * max(0, z - 0.55) - 0.12 * max(0.0, abs(y) - 1.6)
    a = [(-bx(z, y), y, z) for y, z in seit]
    b = [(bx(z, y), y, z) for y, z in seit]
    for i in range(n):
        j = (i + 1) % n
        nz.flaeche([a[i], a[j], b[j], b[i]], 0)
    nz.flaeche(list(reversed(a)), 0)
    nz.flaeche(b, 0)
    k = [(-0.85, 0.74), (1.35, 0.9), (0.95, 1.2), (0.0, 1.24)]
    a = [(-0.8 if z < 1 else -0.58, y, z) for y, z in k]
    b = [(-x, y, z) for x, y, z in a]
    nz.flaeche([a[0], a[3], b[3], b[0]], 1)
    nz.flaeche([a[1], b[1], b[2], a[2]], 1)
    nz.flaeche([a[3], a[2], b[2], b[3]], 0)
    nz.flaeche([a[0], a[1], a[2], a[3]], 1)
    nz.flaeche([b[0], b[3], b[2], b[1]], 1)
    nz.quader(-0.95, 0.95, 1.95, 2.25, 1.02, 1.08, 0)
    for x in (-0.7, 0.7):
        nz.quader(x - 0.05, x + 0.05, 2.0, 2.15, 0.85, 1.03, 0)
        nz.flaeche([(x - 0.2, -2.12, 0.55), (x + 0.2, -2.12, 0.55), (x + 0.16, -1.86, 0.64), (x - 0.16, -1.86, 0.64)], 3)
    for x in (-0.92, 0.92):
        for y in (-1.4, 1.42):
            s = 1 if x > 0 else -1
            seg = 20
            for r, m, d in ((0.36, 2, 0.1), (0.23, 4, 0.12)):
                r0 = [(x - 0.14 * s, y + r * math.cos(2 * math.pi * i / seg), 0.36 + r * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
                r1 = [(x + d * s, p[1], p[2]) for p in r0]
                for i in range(seg):
                    j = (i + 1) % seg
                    nz.flaeche([r0[i], r1[i], r1[j], r0[j]] if s > 0 else [r0[i], r0[j], r1[j], r1[i]], m)
                nz.flaeche(r1 if s > 0 else list(reversed(r1)), m)
    return nz.mesh("SportwagenMM", [M["rot"], M["glasdunkel"], M["reifen"], M["weiss"], M["silber"]])


def nadel_set(M, g, A):
    """Dunkler Saal: Holzbühne im Lichtkegel, eine Stecknadel fällt, dahinter lauscht das Publikum."""
    S = A["nadel"] = {}
    nz = Netz()
    for k in range(26):
        nz.quader(-6.5 + 0.5 * k, -6.02 + 0.5 * k, -4, 7, -0.2, 0.0, k % 2)
    nz.quader(-16, 16, 24, 25, -4, 16, 2)
    nz.quader(-16, 16, 7, 24, -2.4, -2.3, 2)
    S["buehne"] = nz.ob("Buehne", [matt("Diele1", "#c48a52", 0.45, 0.4, nebel=False), matt("Diele2", "#b97e48", 0.45, 0.4, nebel=False), matt("SaalDunkel", "#2c2430", nebel=False)], g)
    p = person_mesh("Zuhoerer", matt("Zuhoerer", "#4a3f52", nebel=False), sitzt=True)
    orte = []
    for r in range(5):
        for i in range(13):
            orte.append((-9 + 1.5 * i + (r % 2) * 0.7, 9.5 + 2.4 * r, -2.2 + 1.25 * r, 0, 1.7))
    S["leute"] = viele("ZuhoererO", p, orte, parent=g)
    e = S["nadel"] = leer("NadelE", g)
    z2 = Netz()
    z2.stange((0, 0, 0), (0, 0, 1.55), 0.022, 10, 0)
    z2.ob("NadelStab", [M["silber"]], e)
    objekt("NadelKopf", bm_mesh("NadelKopfM", bm_kugel(0.15, 24, 16), M["rot"], True), e, (0, 0, 1.6))
    S["ringe"] = [objekt("NadelRing", bm_mesh("NadelRingM", bm_torus(1.0, 0.02, 48, 6), M["schall"], True), g) for _ in range(2)]
    sl = bpy.data.lights.new("Spot", 'SPOT')
    sl.energy, sl.spot_size, sl.spot_blend, sl.color = 5200, math.radians(26), 0.35, (1.0, 0.9, 0.72)
    sl.shadow_soft_size = 0.4
    S["spot"] = objekt("SpotO", sl, g, (2.2, -4.5, 13), (0, 0, 0))
    S["spot"].rotation_euler = Vector((-2.2, 4.5, -13)).to_track_quat('-Z', 'Y').to_euler()


def wand_set(M, g, A):
    """Badezimmer-Saal: Kachelwand, Wanne mit „du“; die Kacheln drehen sich zu gefrästen Platten, jede anders."""
    S = A["wand"] = {}
    kachel = glasfassade("Kachel", 0.62, 0.62, 0.05, 0.05, ("#cfe6ee", "#dcf0f5", "#eaf7fa"), "#ffffff", 0.12, 0.8, 0.2, nebel=False)
    nz = Netz()
    nz.quader(-14, 14, -12, 6.2, -0.4, 0.0, 0)
    nz.quader(-14, 14, 6.6, 7.2, -0.4, 30, 1)
    S["boden"] = nz.ob("Badboden", [fleckig("Dielen", "#c99763", "#d6a875", 0.5, 0.6, nebel=False), matt("Hinterwand", "#8d6f50", nebel=False)], g)
    S["platten"] = []
    platte = matt("Platte", "#f1e6cf", 0.8, 0.15, nebel=False)
    rnd = random.Random(33)
    b, h = 2.0, 1.7
    for iz in range(13):
        for ix in range(11):
            nz = Netz()
            nz.quader(-b / 2 + 0.03, b / 2 - 0.03, -0.1, 0.06, -h / 2 + 0.03, h / 2 - 0.03, 0)
            # Kachelseite (Rückseite der Platte): zeigt anfangs nach vorn
            nz.flaeche([(b / 2 - 0.03, 0.08, -h / 2 + 0.03), (-b / 2 + 0.03, 0.08, -h / 2 + 0.03), (-b / 2 + 0.03, 0.08, h / 2 - 0.03), (b / 2 - 0.03, 0.08, h / 2 - 0.03)], 1,
                       [(0, 0), (1.86, 0), (1.86, 1.86), (0, 1.86)])
            a1, a2, p1, p2, q, dr = rnd.uniform(3.2, 6.5), rnd.uniform(3.2, 6.5), rnd.random() * 6, rnd.random() * 6, rnd.uniform(0.4, 1.3), rnd.uniform(-0.7, 0.7)

            def fl(u, v, a1=a1, a2=a2, p1=p1, p2=p2, q=q, dr=dr):
                x, z = (u - 0.5) * (b - 0.06), (v - 0.5) * (h - 0.06)
                xx, zz = x * math.cos(dr) - z * math.sin(dr), x * math.sin(dr) + z * math.cos(dr)
                w = abs(math.sin(a1 * xx + p1 + q * math.sin(a2 * 0.6 * zz))) * abs(math.sin(a2 * zz + p2 + q * math.sin(a1 * 0.5 * xx)))
                rand = min(1.0, 9 * min(u, 1 - u), 9 * min(v, 1 - v))
                return (x, -0.12 - 0.2 * (1 - w) * rand, z)
            nz.gitter(fl, 26, 22, 0)
            o = nz.ob("Platte%d_%d" % (iz, ix), [platte, kachel], g, ((ix - 5) * b, 6.35, 0.95 + iz * h))
            S["platten"].append((o, ix, iz))
    # Badewanne mit Schaum, Ente
    w = S["wanne"] = leer("Wanne", g, (0.4, 0.4, 0))
    prof = []
    bm = bmesh.new()
    n = 40
    um = lambda s, z: [(1.75 * s * math.copysign(abs(math.cos(a)) ** 0.7, math.cos(a)), 0.85 * s * math.copysign(abs(math.sin(a)) ** 0.7, math.sin(a)), z) for a in [2 * math.pi * k / n for k in range(n)]]
    ringe = [[bm.verts.new(p) for p in um(s, z)] for s, z in ((0.72, 0.28), (0.86, 0.5), (0.97, 0.95), (1.06, 1.18), (1.0, 1.24), (0.92, 1.12), (0.88, 0.9))]
    for r0, r1 in zip(ringe, ringe[1:]):
        for k in range(n):
            bm.faces.new((r0[k], r0[(k + 1) % n], r1[(k + 1) % n], r1[k]))
    bm.faces.new(list(reversed(ringe[0])))
    bm.faces.new(ringe[-1])
    objekt("WanneM", bm_mesh("WanneMM", bm, M["weiss"], True), w)
    fz = Netz()
    for x in (-1.1, 1.1):
        for y in (-0.45, 0.45):
            fz.zylinder(x, y, 0.1, 0, 0.34, 10, 0, r1=0.16)
    fz.stange((1.95, 0, 0.0), (1.95, 0, 2.0), 0.05, 8, 0)
    fz.stange((1.95, 0, 2.0), (1.4, 0, 2.0), 0.05, 8, 0)
    fz.stange((1.4, 0, 2.0), (1.4, 0, 1.86), 0.05, 8, 0)
    fz.zylinder(1.4, 0, 0.24, 1.74, 1.80, 20, 0, 0, 0, r1=0.20)
    fz.zylinder(1.4, 0, 0.20, 1.80, 1.88, 20, 0, 0, 0, r1=0.06)
    fz.ob("WanneF", [M["gelb"]], w)
    sb = bmesh.new()
    for _ in range(80):
        a, r = rnd.random() * 6.28, math.sqrt(rnd.random())
        bmesh.ops.create_icosphere(sb, subdivisions=2, radius=rnd.uniform(0.12, 0.27), matrix=Matrix.Translation((1.45 * r * math.cos(a), 0.62 * r * math.sin(a), 1.16 + rnd.uniform(0, 0.16))))
    objekt("Schaum", bm_mesh("SchaumM", sb, M["weiss"], True), w)
    en = S["ente"] = leer("Ente", w, (1.0, -0.42, 1.36))
    objekt("EnteK", bm_mesh("EnteKM", bm_kugel(0.24, 18, 12, 1.25, 0.9, 0.8), M["gelb"], True), en)
    objekt("EnteKopf", bm_mesh("EnteKopfM", bm_kugel(0.16, 18, 12), M["gelb"], True), en, (-0.2, 0, 0.27))
    objekt("EnteS", bm_mesh("EnteSM", bm_kugel(0.075, 12, 8, 1.5, 1.0, 0.45), M["orange"], True), en, (-0.38, 0, 0.25))
    for y in (-0.09, 0.09):
        objekt("EnteA", bm_mesh("EnteAM", bm_kugel(0.03, 8, 6), M["schwarz"], True), en, (-0.32, y, 0.33))
    # Noten
    S["noten"] = []
    for k in range(5):
        q = leer("Note%d" % k, g)
        nz = Netz()
        nz.stange((0.14, 0, 0), (0.14, 0, 0.85), 0.03, 6, 0)
        nz.balken((0.14, 0, 0.85), (0.42, 0, 0.6), 0.05, 0.12, 0)
        nz.ob("NoteS", [M["schwarz"]], q)
        objekt("NoteK", bm_mesh("NoteKM", bm_kugel(0.17, 14, 10, 1.15, 0.6, 0.85), M["schwarz"], True), q)
        S["noten"].append(q)
    # riesige Lupe: Im Glas sieht man das Muster als Fingerabdruck
    f = S["lupe"] = leer("Lupe", g)
    objekt("LupeRing", bm_mesh("LupeRingM", bm_torus(2.18, 0.25, 80, 14, 'Y'), M["gelb"], True), f)
    objekt("LupeRand", bm_mesh("LupeRandM", bm_torus(1.95, 0.10, 80, 10, 'Y'), M["schwarz"], True), f, (0, -0.1, 0))
    lz = Netz()
    ring = [(2.0 * math.cos(2 * math.pi * k / 60), 0.04, 2.0 * math.sin(2 * math.pi * k / 60)) for k in range(60)]
    lz.flaeche(ring, 0)
    ri = Vector((math.cos(math.radians(-52)), 0, math.sin(math.radians(-52))))
    lz.stange(ri * 2.3, ri * 3.3, 0.21, 16, 1)
    lz.stange(ri * 3.2, ri * 8.5, 0.36, 20, 2)
    bogen = [Vector((1.62 * math.cos(math.radians(w)), -0.08, 1.62 * math.sin(math.radians(w)))) for w in range(112, 161, 8)]
    for p0, p1 in zip(bogen, bogen[1:]):
        lz.stange(p0, p1, 0.075, 8, 3)
    lz.ob("LupeTeile", [matt("LupeGlas", "#eef6fa", 0.25, 0.4, nebel=False, leucht=0.42), M["gelb"], M["schwarz"], M["weiss"]], f)
    ab = Netz()
    ab.flaeche([(-1.75, 0, -2.2), (1.75, 0, -2.2), (1.75, 0, 2.2), (-1.75, 0, 2.2)], 0, [(0, 0), (1, 0), (1, 1), (0, 1)])
    M["b_finger2"] = bildmat("B_finger2", os.path.join(BILDER, "elphi_finger.png"), 0.8, 0.1, alpha=True)
    S["abdruck"] = ab.ob("Abdruck", [M["b_finger2"]], f, (0, -0.03, 0))


def tube_weg(s):
    """Rolltreppe: 82 m lang, unten 23° steil, oben 11° – nach oben gewölbt, deshalb sieht man das Ende nicht."""
    n = 60
    y = z = 0.0
    ds = s / n
    for k in range(n):
        q = (k + 0.5) * ds
        w = math.radians(24.5 - 15.5 * klemme(q / 82.0))
        y += math.cos(w) * ds
        z += math.sin(w) * ds
    return y, z, math.radians(24.5 - 15.5 * klemme(s / 82.0))


def tube_set(M, g, A):
    S = A["tube"] = {}
    tab = S["tab"] = [tube_weg(k * 0.5) for k in range(-8, 190)]

    def weg(s):
        f = klemme(s / 0.5 + 8, 0, len(tab) - 1.001)
        i = int(f)
        a, b = tab[i], tab[i + 1]
        r = f - i
        return tuple(a[k] + (b[k] - a[k]) * r for k in range(3))
    S["weg"] = weg
    putz = matt("Putz", "#fbf6ec", 0.7, 0.25, nebel=False, leucht=0.34)
    nz = Netz()
    quer = [(-3.0, -0.35)] + [(-3.0, 0.0), (-3.0, 1.6)] + [(3.0 * math.cos(a), 1.6 + 2.5 * math.sin(a)) for a in [math.pi - math.pi * k / 14 for k in range(1, 14)]] + [(3.0, 1.6), (3.0, 0.0), (3.0, -0.35)]

    def rohr(u, v):
        s = -3.5 + 88.0 * v
        y, z, w = weg(s)
        f = u * (len(quer) - 1)
        i = min(len(quer) - 2, int(f))
        r = f - i
        x = quer[i][0] + (quer[i + 1][0] - quer[i][0]) * r
        h = quer[i][1] + (quer[i + 1][1] - quer[i][1]) * r
        return (x, y - math.sin(w) * h, z + math.cos(w) * h)
    nz.gitter(rohr, len(quer) - 1, 90, 0)
    S["rohr"] = nz.ob("Rohr", [putz], g)
    # Glitzerscheiben an den Wänden
    rnd = random.Random(7)
    pzz = (Netz(), Netz())
    m_hell, m_gold = WZ.emission("Paillette1", F("#ffffff"), 1.0), WZ.emission("Paillette2", F("#ffe2a0"), 1.0)
    for k in range(1500):
        s, a = rnd.uniform(-3, 84), rnd.uniform(0.02, 0.98)
        y, z, w = weg(s)
        f = a * (len(quer) - 1)
        i = min(len(quer) - 2, int(f))
        r = f - i
        q0, q1 = Vector(quer[i]), Vector(quer[i + 1])
        c = q0.lerp(q1, r)
        if c.y < 0.5:
            continue
        t = (q1 - q0).normalized()
        nn = Vector((t.y, -t.x))
        pz = pzz[0 if c.x < 0 else 1]
        ra = rnd.uniform(0.05, 0.13)
        pts = []
        for j in range(9):
            b = 2 * math.pi * j / 9
            cc = c + t * (ra * math.cos(b)) + nn * 0.03
            ss = ra * math.sin(b)
            pts.append((cc.x, y + math.cos(w) * ss - math.sin(w) * cc.y, z + math.sin(w) * ss + math.cos(w) * cc.y))
        pz.flaeche(pts, k % 3 == 0)
        pz.flaeche(list(reversed(pts)), k % 3 == 0)
    links = S["links"] = [pzz[0].ob("PaillettenL", [m_hell, m_gold], g), S["rohr"]]      # im Längsschnitt ausgeblendet
    pzz[1].ob("PaillettenR", [m_hell, m_gold], g)
    # Seitenwangen, Handläufe (matt: im blanken Metall spiegelten sich die Stufen als Wellenmuster)
    m_wange = matt("RolltreppeWange", "#cfd6dc", 0.75, 0.12, nebel=False)
    for x0, x1, hh, mm in ((-2.95, -2.62, 0.95, "silber"), (-0.2, 0.2, 0.95, "silber"), (2.62, 2.95, 0.95, "silber")):
        wz = Netz()

        def wange(u, v, x0=x0, x1=x1, hh=hh):
            prof = [(x0, -0.3), (x0, hh), (x1, hh), (x1, -0.3)]
            s = -3.5 + 88 * v
            y, z, w = weg(s)
            i = min(2, int(u * 3))
            r = u * 3 - i
            x = prof[i][0] + (prof[i + 1][0] - prof[i][0]) * r
            h = prof[i][1] + (prof[i + 1][1] - prof[i][1]) * r
            return (x, y - math.sin(w) * h, z + math.cos(w) * h)
        wz.gitter(wange, 3, 90, 0, glatt=False)
        o = wz.ob("Wange", [m_wange if mm == "silber" else M[mm]], g)
        if x0 < -2:
            links.append(o)
    for x in (-2.7, -0.12, 0.12, 2.7):
        pts = []
        for k in range(89):
            y, z, w = weg(-3.0 + k)
            pts.append(Vector((x, y - math.sin(w) * 1.02, z + math.cos(w) * 1.02)))
        o = objekt("Handlauf", bm_mesh("HandlaufM", bm_rohr(pts, 0.075, 8), M["schwarz"], True), g)
        if x < -2:
            links.append(o)
    # Stufen (links hoch, rechts runter)
    st = Netz()
    st.quader(-1.16, 1.16, -0.22, 0.22, -0.42, 0.0, 1, 0)
    st.quader(-1.16, 1.16, -0.235, -0.215, -0.05, 0.0, 2, 2)
    sm = st.mesh("Stufe", [matt("StufeO", "#8b939c", 0.4, 0.4, nebel=False), matt("StufeS", "#5d656e", 0.5, 0.3, nebel=False), M["gelb"]])
    S["stufen"] = [(objekt("Stufe", sm, g, (-1.41, 0, 0)), k, 1) for k in range(190)] + [(objekt("Stufe", sm, g, (1.41, 0, 0)), k, -1) for k in range(190)]
    pm = person_mesh("Fahrgast", M["schwarz"], None)
    S["gaeste"] = [(objekt("Fahrgast%d" % k, pm, g), r, s0) for k, (r, s0) in enumerate(((-1, 9), (-1, 15.5), (-1, 27), (-1, 38), (-1, 52), (-1, 61)))]
    S["mitfahrer"] = [(objekt("Mitfahrer%d" % k, pm, g), s0) for k, s0 in enumerate((14.5, 19.0, 21.2, 28.5, 33.0, 40.5, 42.6, 51.0, 57.5, 63.0, 70.0))]      # vor dir auf der Treppe
    schacht_set(M, S, putz, A)


# Längsschnitt: Das Rohr sitzt dafür hinter einer vorgesetzten Backsteinwand an der Südseite, Einstieg im Osten
SCHACHT_XF, SCHACHT_D, SCHACHT_S0, SCHACHT_Z = -3.7, 7.6, 116.0, 0.85


def schacht_lage():
    a, b = Vector(TRAPEZ[0]), Vector(TRAPEZ[1])
    d = (b - a).normalized()
    nn = Vector((d.y, -d.x))
    o = a + d * SCHACHT_S0 + nn * (SCHACHT_D + SCHACHT_XF)
    return Vector((o.x, o.y, SCHACHT_Z)), math.atan2(-nn.y, -nn.x)


def schacht_set(M, S, putz, A):
    """Backsteinwand mit krummem Ausschnitt über die ganzen 82 m; dahinter liegt die Rolltreppe (Gruppe tube wird dorthin gesetzt)."""
    g = A["g"]["schacht"] = leer("Schacht", None)
    g.location, g.rotation_euler = schacht_lage()[0], (0, 0, schacht_lage()[1])
    weg = S["weg"]
    XF, zb, zt = SCHACHT_XF, 0.2 - SCHACHT_Z, Z_BACK - SCHACHT_Z
    lang = (Vector(TRAPEZ[1]) - Vector(TRAPEZ[0])).length
    y0, y1 = SCHACHT_S0 - lang, SCHACHT_S0

    def rand(s, h):
        y, z, w = weg(s)
        return y - math.sin(w) * h, z + math.cos(w) * h
    n = 82
    ye, ze, _ = weg(82.0)
    unt, ob_ = [rand(82.0 * k / n, -0.55) for k in range(n + 1)], [rand(82.0 * k / n, 4.15) for k in range(n + 1)]
    oben = [(-11.0, ob_[0][1])] + ob_ + [(ye + 10.0, ob_[-1][1])]            # unten Eingangshalle, oben Plattform
    unten = [(-11.0, unt[0][1])] + unt + [(ye + 10.0, unt[-1][1])]
    wz = Netz()
    uv = lambda q: (SCHACHT_S0 - q[0], q[1] + SCHACHT_Z)

    def tafel(pts, m=0):
        wz.flaeche([(XF, q[0], q[1]) for q in pts], m, [uv(q) for q in pts])
    for k in range(len(oben) - 1):
        tafel([oben[k + 1], oben[k], (oben[k][0], zt), (oben[k + 1][0], zt)])
        tafel([(unten[k + 1][0], zb), (unten[k][0], zb), unten[k], unten[k + 1]])
    tafel([(oben[0][0], zt), oben[0], unten[0], (unten[0][0], zb), (y0, zb), (y0, zt)])
    tafel([(unten[-1][0], zb), unten[-1], oben[-1], (oben[-1][0], zt), (y1, zt), (y1, zb)])
    for y in (y0, y1):               # Seiten und Oberkante
        q = [(XF, y, zb), (XF + SCHACHT_D, y, zb), (XF + SCHACHT_D, y, zt), (XF, y, zt)]
        wz.flaeche(q if y == y1 else list(reversed(q)), 0, [(0.0, 0.2), (SCHACHT_D, 0.2), (SCHACHT_D, Z_BACK), (0.0, Z_BACK)])
    wz.quader(XF - 0.3, XF + SCHACHT_D, y0 - 0.3, y1 + 0.3, zt, zt + 0.9, 1, 1)

    def bei(y, L):
        return next((a[1] + (b[1] - a[1]) * (y - a[0]) / (b[0] - a[0]) for a, b in zip(L, L[1:]) if a[0] <= y <= b[0]), None)
    for s in (24, 58, 92):           # Ladeluken-Bahnen wie an der echten Wand, am Ausschnitt unterbrochen
        y = SCHACHT_S0 - s
        lo, hi = bei(y, unten), bei(y, oben)
        for a, b in ([(zb, lo - 1.4), (hi + 2.0, zt + 1.6)] if lo is not None else [(zb, zt + 1.6)]):
            wz.quader(XF - 0.5, XF + 0.1, y - 2.3, y + 2.3, a, b, 2, 2, 2)
            for k in range(7):
                z = 1.6 + k * 5.1 - SCHACHT_Z
                if z > a and z + 3.2 < b:
                    wz.quader(XF - 0.62, XF - 0.4, y - 1.4, y + 1.4, z, z + 3.2, 3, 3)
    kontur = oben + list(reversed(unten))
    for a, b in zip(kontur, kontur[1:] + kontur[:1]):
        wz.stange((XF - 0.03, *a), (XF - 0.03, *b), 0.20, 8, 4)
        wz.flaeche([(XF, *a), (XF, *b), (XF + 1.05, *b), (XF + 1.05, *a)], 5)                # Mauerstärke: So sieht man, dass die Wand aufgeschnitten ist
        wz.flaeche([(XF, *b), (XF, *a), (XF + 1.05, *a), (XF + 1.05, *b)], 5)
    wz.ob("SchachtWand", [M["back"], M["sims"], M["back2"], M["luke"], M["weiss"], M["backglatt"]], g)
    # Innenseite: Decke, runde Rückwand, Boden, Stirnseiten
    xi = XF + 1.0
    prof = [(xi, 4.12), (0.0, 4.12)] + [(3.0 * math.cos(a), 1.6 + 2.5 * math.sin(a)) for a in [math.pi / 2 - math.pi / 2 * k / 8 for k in range(1, 9)]] + [(3.0, 0.4), (3.0, -0.52), (xi, -0.52)]
    iz = Netz()

    def innen(u, v):
        f = u * (len(prof) - 1)
        i = min(len(prof) - 2, int(f))
        q = f - i
        x, h = prof[i][0] + (prof[i + 1][0] - prof[i][0]) * q, prof[i][1] + (prof[i + 1][1] - prof[i][1]) * q
        y, z, w = rahmen[min(len(rahmen) - 1, int(round(v * (len(rahmen) - 1))))]
        return (x, y - math.sin(w) * h, z + math.cos(w) * h)
    rahmen = [(-11.0, 0.0, 0.0), (-2.4, 0.0, 0.0)] + [weg(82.0 * k / n) for k in range(n + 1)] + [(ye + 1.2, ze, 0.0), (ye + 10.0, ze, 0.0)]
    iz.gitter(innen, len(prof) - 1, len(rahmen) - 1, 0)
    for y, z, w in (rahmen[0], rahmen[-1]):
        iz.flaeche([(x, y, z + h) for x, h in prof], 0)
        iz.flaeche([(x, y, z + h) for x, h in reversed(prof)], 0)
    iz.ob("SchachtInnen", [putz], g)
    pm = S["gaeste"][0][0].data
    for x, y, z, a in ((-1.6, -4.6, -0.5, 2.6), (0.7, -6.4, -0.5, 0.4), (-1.0, -8.8, -0.5, 3.6), (1.6, -9.6, -0.5, 1.2), (-1.3, ye + 4.0, ze - 0.5, 0.3), (0.6, ye + 5.6, ze - 0.5, 2.0), (-0.8, ye + 8.2, ze - 0.5, 4.4)):
        objekt("Wartende", pm, g, (x, y, z), (0, 0, a))


def rechnung_set(M, g, A):
    """Kassenbon rollt vom Dach der Westspitze bis ins Wasser."""
    S = A["bon"] = {}
    S["laenge"] = 106.0
    nz = Netz()
    n = 118
    nz.gitter(lambda u, v: ((u - 0.5) * 17.0, 0, -106.0 * (1 - v)), 6, n, 0, (1, 1))
    S["band"] = nz.ob("Bon", [M["b_rechnung"]], g)
    S["band"].modifiers.new("Dicke", 'SOLIDIFY').thickness = 0.12
    S["rolle"] = objekt("BonRolle", bm_mesh("BonRolleM", bm_zyl(1.0, 1.0, 17.2, 40, 'X'), matt("BonPapier", "#f7f3e6"), True), g)
    g.location = (-63.0 - 3.2, 0, 108.0)
    g.rotation_euler = (0, 0, math.radians(-90))
    # Zettel „An: DICH“ für den Schluss
    k = S["dich"] = leer("DichE", None)
    A["g"]["dich"] = k
    dz = Netz()
    dz.gitter(lambda u, v: ((u - 0.5) * 1.3, -0.05 * math.sin(3 * v), (v - 0.5) * 1.75), 8, 12, 0)
    dz.ob("DichZettel", [M["b_dich"]], k)
    st = Netz()
    st.flaeche([(-0.60, 0, -0.27), (0.60, 0, -0.27), (0.60, 0, 0.27), (-0.60, 0, 0.27)], 0, [(0, 0), (1, 0), (1, 1), (0, 1)])
    S["stempel"] = st.ob("Stempel", [bildmat("B_stempel", os.path.join(BILDER, "elphi_stempel.png"), 0.8, 0.1, alpha=True)], k, (0.02, -0.10, -0.33))


# ======================= Zeit =======================
ALLE = ["speicher", "krone", "haken", "schlamm", "schnitt", "fuessler", "kuerbis", "loeffel", "scheibe", "schiff", "nadel", "saal", "wand", "tube", "schacht", "rechnung", "dich", "feuerwerk", "steg"]


def an(A, *namen):
    for n in ALLE:
        zeig(A["g"][n], n in namen)


def krone_stellen(A, bau=1.0, dach=0.0, sued=True, details=1.0, dach_da=True):
    k = A["krone"]
    for i, w in enumerate(k["waende"]):
        w["bau"] = bau * 1.02
        w.update_tag()
        zeig(w, sued or i != 0)
        zeig(k["kanten"][i], dach_da and (sued or i != 0))
        k["kanten"][i].location.z = dach
        for liste in (k["linsen"], k["gabeln"]):
            zeig(liste[i], details > 0.02 and (sued or i != 0))
    k["dach"].location.z = dach
    zeig(k["dach"], dach_da)


def biegen(ob, tiefe, sattel, bissen=0.0, rand=0.0, hoch=1.0):
    """Scheibe wölben: tiefe = Bauch nach vorn, sattel = Chips-Form (Sattelfläche), rand = 0…1: Ober- und Unterkante biegen sich mit."""
    n = 28
    co = np.empty((29 * 29, 3), np.float32)
    i = 0
    for j in range(n + 1):
        for k in range(n + 1):
            u, v = k / n - 0.5, j / n - 0.5
            y = -tiefe * math.cos(math.pi * u) * (rand + (1 - rand) * math.cos(math.pi * v)) + sattel * hoch * (2.6 * u * u - 2.6 * v * v)
            f = 1.0
            if sattel > 0:           # Ecken rund ziehen
                r = math.hypot(u, v) / 0.5
                f = 1 - min(1.0, sattel) * max(0, r - 1) * 0.72
            co[i] = (u * 3.6 * f, y, v * 4.3 * f)
            i += 1
    ob.data.vertices.foreach_set('co', co.ravel())
    ob.data.update()
    return co.reshape(29, 29, 3)


def rahmen_setzen(ob, gitter):
    """weißer Fensterrahmen folgt dem Rand der gebogenen Scheibe (41 Ringe à 8 Punkte)."""
    rand = [gitter[0][k] for k in range(0, 28, 2)][:10]
    um = [gitter[0, k] for k in range(28)] + [gitter[k, 28] for k in range(28)] + [gitter[28, 28 - k] for k in range(28)] + [gitter[28 - k, 0] for k in range(28)]
    pts = [Vector(um[int(round(k * len(um) / 40)) % len(um)]) for k in range(41)]
    co = []
    for i, p in enumerate(pts):
        t = (pts[(i + 1) % 40] - pts[(i - 1) % 40]).normalized()
        a = Vector((0, 1, 0))
        u = t.cross(a).normalized()
        v = t.cross(u).normalized()
        for j in range(8):
            q = p + (u * math.cos(2 * math.pi * j / 8) + v * math.sin(2 * math.pi * j / 8)) * 0.1
            co += [q.x, q.y, q.z]
    ob.data.vertices.foreach_set('co', np.array(co, np.float32))
    ob.data.update()


def zustand(A, t):
    T, K, M = A["T"], A["K"], MAT
    S = lambda k: T.start(k)
    W = lambda k, w, **kw: T.wort(k, w, **kw)
    for o, x, y in A["wolken"]:
        o.location.x = x + 5.0 * t
    wasser_zeit(t)
    for o, y, r, s0, v in A["boote"]:
        x = (s0 + r * v * t) % 1500 - 800
        o.location = (x, y, WASSER_Z + 0.12 * math.sin(t * 1.4 + y))
        o.rotation_euler = (0.03 * math.sin(t * 1.1 + y), 0.02 * math.sin(t * 1.3 + s0), 0 if r > 0 else math.pi)
    A["leute"].setze(t)
    A["plazaleute"].setze(t)
    BU.figuren_aus(A)
    himmel = A["himmel"]
    himmel.setze(0.0)
    himmel.richtung((0.62, 0.5, -0.82))
    innen = False
    G = A["g"]
    G["krone"].location, G["krone"].rotation_euler = (0, 0, 0), (0, 0, 0)
    G["speicher"].location, G["speicher"].rotation_euler = (0, 0, 0), (0, 0, 0)
    sp = A["speicher"]
    plaza = False
    fig = []

    if t < S(2):      # ---------- 1: 200.000 Tonnen auf ein altes Kakaolager ----------
        an(A, "speicher", "krone", "haken", "schlamm")
        ab, un, sa = W(1, "stellst"), W(1, "stellst", ende=True) + 0.12, W(1, "sackt")
        f = anteil(t, ab - 0.55, un)
        h = 34 * (1 - f * f) + 1.2 * math.sin(t * 1.9) * (1 - f)
        s = ein(anteil(t, un + 0.02, S(2) - 0.2))
        tief = -41 * s
        kipp = 0.10 * math.sin(math.pi * min(1, s * 0.8)) + 0.075 * s
        G["krone"].location = (0, 0, h + tief)
        G["speicher"].location = (0, 0, tief)
        for g in ("krone", "speicher"):
            G[g].rotation_euler = (0, -kipp, 0)
        G["haken"].location = (0, 0, h if t < un else 6 + 60 * ein(anteil(t, un, un + 1.0)))
        zeig(sp["korsett"], False)
        krone_stellen(A)
        da = s > 0.01
        zeig(A["wulst"], da)
        q = feder(anteil(s, 0.0, 0.5), 1.0)
        A["wulst"].scale = (1 + 0.03 * s, 1 + 0.03 * s, max(0.03, q * (1.15 - 0.3 * s)))
        for (o, p, v, hoch, gr, vz) in A["spritzer"]:
            u = t - un - vz
            zeig(o, 0 < u < 1.7)
            if 0 < u < 1.7:
                nn = Vector((p[0], p[1])).normalized()
                z = hoch * u - 14 * u * u
                o.location = (p[0] + nn.x * v * u, p[1] + nn.y * v * u, max(-1.0, z))
                o.scale = (gr * (1 - 0.35 * u),) * 3
        FAHRT[1].setze(K, t)
        if un < t < un + 0.5:
            K.ob.location.z += 1.1 * math.sin((t - un) * 55) * math.exp(-(t - un) * 8)

    elif t < S(4) and t < W(3, "bis") - 0.05:   # ---------- 2/3: Pfähle im Schlamm ----------
        an(A, "schnitt")
        kakao, orch, neu = W(2, "Kakaosäcke"), W(2, "Orchester") - 0.2, W(3, "rammst") - 0.15
        for o in A["pfaehle_neu"]:
            zeig(o, False)
        q = anteil(t, orch, orch + 0.42)
        zeig(A["orchester"], t > orch)
        A["orchester"].location = (0, 0, Z_BACK + 0.6 + 46 * (1 - plumps(q)))
        kip = 1.5 * ein(anteil(t, orch + 0.04, orch + 0.34))          # kippt nach vorn vom Dach, wenn das Orchester kommt
        fall = max(0.0, t - orch - 0.24)
        A["schild"].rotation_euler = (kip, 0, 0)
        A["schild"].location = (0, -16.2 + 16.2 * math.cos(kip) + 37.6 * math.sin(kip) - 14 * fall, 37.6 + 16.2 * math.sin(kip) - 37.6 * math.cos(kip) - 150 * fall * fall)
        zeig(A["schild"], fall < 0.75)
        last = glatt(anteil(t, orch + 0.2, orch + 0.45)) * (1 - glatt(anteil(t, neu, neu + 0.4)))
        zit = 0.35 * math.sin(t * 48) * last
        A["lagerhaus"].location = (zit, 0, -2.4 * last)
        A["pfaehle_alt"].location = (0, 0, -1.6 * last)
        A["pfaehle_alt"].rotation_euler = (0, 0.012 * math.sin(t * 40) * last, 0)
        if t > neu:
            hz = 30 * glatt(anteil(t, neu - 0.1, neu + 0.35)) * (1 - glatt(anteil(t, W(3, "dazu") + 0.05, W(3, "dazu") + 0.45)))
            A["lagerhaus"].location = (0, 0, hz)
            A["orchester"].location.z = Z_BACK + 0.6 + hz
            ende = W(3, "dazu") + 0.1
            for i, o in enumerate(A["pfaehle_neu"]):
                k = (i * 7) % 25
                t0 = neu + 0.25 + (ende - neu - 0.45) * k / 25.0
                u = anteil(t, t0, t0 + 0.22)
                zeig(o, u > 0)
                o.location = (0, 0, 44 * (1 - u) ** 1.0 if u < 1 else 0)
        FAHRT[2].setze(K, t)
        innen = True

    elif t < S(4):    # ---------- 3b: mehr Beine als ein Tausendfüßler ----------
        an(A, "fuessler")
        t0 = W(3, "bis") - 0.05
        s = t - t0
        e = A["fuessler"]
        e.location = (26 - 13.0 * s, 0, 0.6 + 0.8 * abs(math.sin(s * 9)))
        e.rotation_euler = (0.02 * math.sin(s * 9), 0, 0)
        for o, i, sd in A["beine"]:
            ph = s * 15 - i * 0.62 + sd * math.pi
            o.rotation_euler = (0, 0.55 * math.sin(ph), 0)
            o.location.z = 13.2 + 1.3 * max(0, math.cos(ph))
        for p, y in A["pupillen"]:
            p.location = (-66.7, y - 0.8, 40.4 + 0.8 * math.sin(s * 5))
        FAHRT[3].setze(K, t)

    elif t < S(5):    # ---------- 4: aushöhlen wie ein Kürbis ----------
        auf, ho, ku, nu = W(4, "Lager"), W(4, "also") + 0.05, W(4, "wie") - 0.02, W(4, "nur") - 0.1
        ist_k = ku <= t < nu
        an(A, *(["kuerbis", "loeffel"] if ist_k else ["speicher"] + (["loeffel"] if ho - 0.5 < t < nu else [])))
        zeig(sp["korsett"], t >= nu and not ist_k)
        d = ein(anteil(t, auf - 0.35, auf + 0.55))
        sp["dach"].location = (0, 0, 90 * d)
        zeig(sp["dach"], d < 0.97 and not ist_k)
        lz = t - (ho - 0.35)
        for k, e in enumerate(sp["etagen"]):
            weg = ho - 0.05 + (5 - k) * 0.125
            u = anteil(t, weg, weg + 0.42)
            zeig(e, u < 1 and t < nu and not ist_k)
            frei = ((37.5 - 6 * k) / 66.0) ** (1 / 1.2)          # so weit muss die Etage hoch, bis sie über der Mauer ist
            v = glatt(anteil(u, frei, 1.0))
            e.location = (0, 26 * v, 66 * u ** 1.2)
            e.rotation_euler = (0.5 * v, 0, 0)
            e.scale = (1 - 0.05 * anteil(u, 0, 0.15),) * 2 + (1,)
        L_ = A["loeffel"]
        ph = (t - ho + 0.35) * 2 * math.pi / 0.62
        tief = 0.5 + 0.5 * math.cos(ph)
        L_.location = (8 * math.sin(ph * 0.5) + 6, -1 + 5 * math.sin(ph), 26 + 34 * tief + (8 if ist_k else 0))
        L_.scale = (0.86,) * 3
        L_.rotation_euler = (0.5 * math.sin(ph + 0.6), 0, 0.1 * math.sin(ph))
        if ist_k:
            kk = A["kuerbis"]
            q = 0.72 + 0.28 * feder(anteil(t, ku, ku + 0.28), 2.6)
            G["kuerbis"].scale = (q, q, q)
            kk["deckel"].location = (34, 6, 26 + 3 * math.sin(t * 5))
            kk["deckel"].rotation_euler = (0, 0.5, 0)
        FAHRT[4].setze(K, t)

    elif t < S(6):    # ---------- 5: Glaspalast, krumme Fenster ----------
        kr = W(5, "viele") - 0.12
        if t < kr:
            an(A, "speicher", "krone")
            zeig(sp["korsett"], False)
            for e in sp["etagen"]:
                zeig(e, False)
            zeig(sp["dach"], True)
            sp["dach"].location = (0, 0, 0)
            b0, b1 = S(5) + 0.2, W(5, "Fenstern") + 0.1
            u = anteil(t, b0, b1)
            dz = anteil(t, b1 - 0.55, b1 + 0.15)
            krone_stellen(A, bau=u, dach=52 * (1 - plumps(dz)), details=0.0 if t < b1 - 0.25 else 1.0, dach_da=dz > 0)
            plaza = True
            FAHRT[5].setze(K, t)
        else:
            an(A, "speicher", "krone", "scheibe")
            fertig_haus(A)
            plaza = True
            B = A["ps"]
            for n in ("waage", "gestell", "ball", "dose"):
                zeig(B[n], n == "dose" and t > W(5, "wie") - 0.05)
            ch = W(5, "Kartoffelchips")
            bieg = glatt(anteil(t, W(5, "krumm") - 0.15, W(5, "gebogen") + 0.3))
            s2 = feder(anteil(t, ch - 0.3, ch + 0.05))
            chip = t > ch - 0.2
            wob = 0.05 * math.sin(t * 9) * (1 - bieg)
            gi = biegen(B["Chip"] if chip else B["Glasscheibe"], (0.75 if chip else 1.35) * bieg * (1 - 0.75 * s2 * chip) + wob, 1.0 * s2 if chip else 0.0, rand=0.0 if chip else 0.72, hoch=1.5 if chip else 1.0)
            zeig(B["Chip"], chip)
            zeig(B["Glasscheibe"], not chip)
            zeig(B["rahmen"], not chip)
            if not chip:
                rahmen_setzen(B["rahmen"], gi)
            B["scheibe"].location = (-0.9 * glatt(anteil(t, W(5, "wie") - 0.2, W(5, "wie") + 0.25)), 0, 4.4 + 0.12 * math.sin(t * 2.2))
            B["scheibe"].rotation_euler = (0.05 * math.sin(t * 1.7), 0, 0.35 * math.sin((t - kr) * 1.5 + 0.4) + 0.42 * bieg)
            if chip:                       # dreht sich in die Dreiviertel-Ansicht, damit man die Chips-Form sieht
                z = glatt(anteil(t, ch - 0.2, ch + 0.34))
                B["scheibe"].rotation_euler = (mischen(0.0, 1.13, z), mischen(0.0, 0.20, z), mischen(0.60, 0.14, z) + 0.14 * math.sin((t - ch) * 2.2))
            q = feder(anteil(t, W(5, "wie") - 0.05, W(5, "wie") + 0.3))
            B["dose"].scale = (max(0.02, q),) * 3
            FAHRT["scheibe"].setze(K, t)

    elif t < S(7):    # ---------- 6: so teuer wie ein Sportwagen, kein Fußball ----------
        an(A, "speicher", "krone", "scheibe")
        fertig_haus(A)
        plaza = True
        B = A["ps"]
        bi = W(6, "also") - 0.1
        for n in ("scheibe", "dose"):
            zeig(B[n], False)
        if t < bi:
            zeig(B["gestell"], False)
            zeig(B["ball"], False)
            au = W(6, "Sportwagen") - 0.1
            q = anteil(t, au - 0.35, au + 0.1)
            kipp = 0.24 * (1 - q * q) + 0.10 * math.sin((t - au) * 6.5) * math.exp(-max(0, t - au) * 1.9) * (q >= 1)
            B["balken"].rotation_euler = (0, -kipp, 0)
            for sch, s in B["schalen"]:
                sch.location = (3.5 * s * math.cos(kipp), 0, 5.45 + 3.5 * s * math.sin(kipp))
            wagen = [o for o in B["schalen"][1][0].children if o.name.startswith("Sportwagen")][0]
            wagen.location.z = -3.6 + 7.0 * (1 - q * q)
            zeig(wagen, q > 0)
            for k, o in enumerate(B["preise"]):         # rechts erst, wenn der Wagen liegt
                f = feder(anteil(t, S(6), S(6) + 0.3) if k == 0 else anteil(t, au + 0.16, au + 0.46))
                o.scale = (1.45 * max(0.02, f),) * 3
                zeig(o, f > 0.02)
            FAHRT[6].setze(K, t)
        else:
            zeig(B["waage"], False)
            fu, tr = W(6, "kein"), W(6, "Haus") - 0.02         # der Ball trifft genau bei „Haus!“
            u = anteil(t, fu - 0.1, tr)
            nach = max(0.0, t - tr)
            o = B["ball"]
            b = B["gestell"].location + B["sprung"].location + Vector((0, -0.52, 0))
            a = Vector((-6.8, -8.5, 0.9))
            p = a.lerp(b, u)
            p.z += 2.3 * math.sin(math.pi * u)
            if nach > 0:                       # prallt ab und fällt
                p = b + Vector((-1.7 * nach, -4.6 * nach, 2.2 * nach - 6.5 * nach * nach))
            o.location = p
            q = plumps(anteil(t, tr, tr + 0.10)) if nach > 0 else 0.0
            zeig(B["sprung"], nach > 0)
            B["sprung"].scale = (max(0.05, q),) * 3
            for o3, vx, vy, vz, dr in B["splitter"]:
                zeig(o3, nach > 0)
                z3 = B["trefferpunkt"].z + vz * nach - 6.5 * nach * nach
                o3.location = B["trefferpunkt"] + Vector((vx * nach, -0.1 + vy * nach, max(0.05, z3) - B["trefferpunkt"].z))
                o3.rotation_euler = (dr * nach, dr * 0.7 * nach, 0)
            zitt = math.exp(-nach * 6.0) * (nach > 0)
            B["gestell"].rotation_euler = (0.07 * math.sin(nach * 34) * zitt, 0, 0)
            B["preisg"].rotation_euler = (math.radians(-6), math.radians(8) + (0.55 * feder(anteil(t, tr + 0.03, tr + 0.33)) if nach > 0 else 0.0), 0)
            o.scale = (1.35,) * 3
            o.rotation_euler = (-t * 9, t * 4, 0)
            FAHRT["ball"].setze(K, t)
            g = G["scheibe"].location
            laeuf = anteil(t, bi, tr)
            f = BU.figur(A, "du", (g.x - 2.6 + 1.5 * laeuf, g.y - 1.7, 0.6), K, "schock", 0.3, mund_offen=1.0, arm_l=(2.5, 0.2), arm_r=(2.3 + 0.3 * math.sin(t * 16) * (t < tr), 0.3), haende=("offen", "offen"),
                         neig=-0.12, huepf=0.12 * abs(math.sin(t * 13)) if t < tr else 0.0, gross=1.35)

    elif t < S(8) and t < W(7, "und") - 0.08:    # ---------- 7: Schiffe tuten ----------
        an(A, "speicher", "krone", "schiff")
        fertig_haus(A)
        plaza = True
        x0 = -8 + 21.0 * (t - S(7))
        G["schiff"].location = (x0, -100, WASSER_Z)
        G["schiff"].rotation_euler = (0, 0, math.pi)
        schallwellen(A, t, W(7, "tuten") - 0.1)
        FAHRT[7].setze(K, t)

    elif t < S(8):    # ---------- 7b: Stecknadel ----------
        an(A, "nadel")
        innen = True
        himmel.setze(1.0, farben=("#17131d", "#17131d", "#17131d"), sonne=0.0, welt=0.26, weltfarbe=(0.8, 0.75, 1.0))
        Q = A["nadel"]
        t0 = W(7, "Stecknadel") - 0.1
        fall = anteil(t, t0, W(7, "fallen") + 0.05)
        z = 2.7 * (1 - fall * fall)
        o = Q["nadel"]
        auf = W(7, "fallen") + 0.05
        if t < auf:
            o.location = (0, 0, z)
            o.rotation_euler = (0.12 * math.sin(t * 5), 0.1 * math.cos(t * 6), 0)
        else:
            s = t - auf
            hp = max(0, 0.5 * abs(math.sin(s * 9)) * math.exp(-s * 5))
            kip = ein(anteil(s, 0.05, 0.5))
            o.location = (-0.5 * kip, 0, 0.03 + hp + 0.12 * kip)
            o.rotation_euler = (0.1, math.radians(86) * kip, 0.4 * kip)
        for k, r in enumerate(Q["ringe"]):
            u = anteil(t, auf + 0.13 * k, auf + 0.6 + 0.13 * k)
            zeig(r, 0 < u < 1)
            r.location = (0, 0, 0.05)
            r.scale = (0.2 + 2.2 * u, 0.2 + 2.2 * u, 1 - u)
        FAHRT["nadel"].setze(K, t)

    elif t < S(10):   # ---------- 8/9: Saal auf Federn, das Schiff tutet, der Saal pennt ----------
        an(A, "speicher", "krone", "saal", *(["schiff"] if t > S(9) else []))
        zu = W(8, "schwer") - 0.1
        dz = 95 * (ein(anteil(t, S(8) - 0.05, S(8) + 0.5)) - plumps(anteil(t, zu - 0.5, zu + 0.3))) if t < zu + 0.3 else 0.0
        fertig_haus(A, sued=False, dach=dz)
        plaza = False
        himmel.richtung((0.30, 0.80, -0.50))
        Q = A["saal"]
        ei_da, fe, ma = W(8, "eigenes") - 0.2, W(8, "362") - 0.1, W(8, "Matratze") - 0.35
        q = anteil(t, S(8) + 0.35, W(8, "Haus") + 0.25)
        zz = 70 * (1 - plumps(q))
        fd = feder(anteil(t, fe - 0.1, fe + 0.3), 2.0)
        ru = 0.0
        if t > fe:
            s = t - fe
            ru = 0.22 * math.sin(s * 8.5) * math.exp(-s * 1.4)
        if t > ma:
            ru += 0.3 * math.sin((t - ma) * 8) * math.exp(-(t - ma) * 1.6)
        hf = 5.0 * max(0.0, fd) * (1 - ru)
        zeig(Q["federn"], fd > 0.03 and t < ma + 0.1)
        zeig(Q["teller"], True)
        Q["federn"].scale = (1, 1, max(0.03, hf / 5.0))
        Q["ei"].location = (0, 0, zz + hf)
        zeig(Q["ei"], q > 0)
        mt = feder(anteil(t, ma, ma + 0.3))
        zeig(Q["matratze"], t > ma)               # bleibt auch liegen, wenn das Schiff tutet
        Q["matratze"].scale = (1, 1, max(0.03, mt * (1 - ru * 0.7)))
        Q["matratze"].location = (0, 0, 0.0)
        if t > ma:
            Q["ei"].location.z = max(5.0, 6.3 * mt * (1 - ru * 0.7))
        schlaf = t > S(9) - 0.25
        da = q > 0                                  # erst wenn der Saal da ist, sonst schwebt sein Gesicht allein am Himmel
        for o in Q["gesicht"]:
            zeig(o, da and (schlaf or o.name.startswith(("Mund", "Wange"))))
        for (o, x) in Q["wach"]:
            zeig(o, da and not schlaf)
        for (o, x) in Q["pupillen"]:
            zeig(o, da and not schlaf)
            unten = 1 - q if q < 1 else 0.0
            o.location = (x + 0.9 * math.sin(t * 2.6), ei_y(x, 20.6) - 2.0, 20.6 - 1.5 * unten + 0.5 * math.sin(t * 1.7))
        mu = feder(anteil(t, S(9) - 0.25, S(9) + 0.15))
        zeig(Q["muetze"], mu > 0.02)
        Q["muetze"].scale = (max(0.02, mu), max(0.02, mu), max(0.02, mu) * 0.5)
        atem = 1 + 0.018 * math.sin(t * 3.4) * schlaf
        flach = 0.88 if t > S(9) else 1.0            # im Schlaf etwas flacher, sonst stößt die Mütze ans Dach
        Q["ei"].scale = (atem, atem, (2 - atem) * flach)
        for k, o in enumerate(Q["zzz"]):
            u = ((t - W(9, "Saal") + 0.2) * 0.55 - k * 0.28)
            da = t > W(9, "Saal") - 0.2 and u > 0
            u = u % 1.0
            zeig(o, da)
            o.location = (20 + 12 * u + 2 * math.sin(u * 9), -46, 27 + 24 * u)          # vor dem Dachrand, nicht hindurch
            o.scale = ((0.35 + 1.0 * u) * min(1, (1 - u) * 6),) * 3
            o.rotation_euler = (math.pi / 2, 0.3 * math.sin(u * 8 + k), 0)
        if t > S(9):
            G["schiff"].location = (96 + 24 * (t - S(9)), -106, WASSER_Z)
            G["schiff"].rotation_euler = (0, 0, math.pi)
            schallwellen(A, t, W(9, "tutet") - 0.15, 24)
            wa = W(9, "Haus") - 0.1
            if t > wa:
                s = t - wa
                a = math.exp(-max(0, s - 0.9) * 1.6)
                x = 1.5 * math.sin(s * 31) * a
                for g in ("krone", "speicher"):
                    G[g].location = (x, 0.6 * math.sin(s * 37) * a, 0)
                    G[g].rotation_euler = (0, 0.012 * math.sin(s * 29) * a, 0)
        FAHRT[8 if t < S(9) else 9].setze(K, t)

    elif t < S(11):   # ---------- 10: Badezimmer → 10.000 Platten, jede anders ----------
        an(A, "wand")
        innen = True
        Q = A["wand"]
        fr, je, fi = W(10, "fräst") - 0.15, W(10, "und"), W(10, "wie", n=2) - 0.3
        for (o, ix, iz) in Q["platten"]:
            t0 = fr + 0.055 * (math.hypot(ix - 5, (iz - 3) * 0.9)) * 1.25
            u = glatt(anteil(t, t0, t0 + 0.5))
            o.rotation_euler = (0, 0, math.pi * (1 - u))
            o.location.y = 6.35 - 0.9 * math.sin(math.pi * u)
        wb = t < je - 0.1
        zeig(Q["wanne"], wb)
        Q["ente"].location = (1.0 + 0.1 * math.sin(t * 2), -0.42, 1.36 + 0.03 * math.sin(t * 5))
        g = G["wand"].location
        if wb:
            f = BU.figur(A, "du", (g.x + 0.1, g.y + 0.35, g.z + 0.42), K, "froh", 0.2, mund_offen=0.4 + 0.6 * abs(math.sin(t * 7)), arm_l=(2.3 + 0.2 * math.sin(t * 5), 0.4), arm_r=(1.2, 1.5),
                         haende=("offen", "faust"), kopf_neig=0.1 * math.sin(t * 4), gross=1.0)
        for k, o in enumerate(Q["noten"]):
            u = (t * 0.55 + k * 0.21) % 1.0
            zeig(o, wb and t < fr + 0.6)
            o.location = (-0.7 - 1.6 * u + (k % 2) * 2.6 * u, -0.2, 2.3 + 2.6 * u)
            o.scale = ((0.5 + 0.7 * u) * min(1, 6 * (1 - u)),) * 3
            o.rotation_euler = (0, 0.4 * math.sin(u * 7 + k), 0)
        an_f = anteil(t, fi - 0.30, fi + 0.12)      # Lupe schwingt von rechts herein
        q = feder(an_f, 1.2)
        zeig(Q["lupe"], an_f > 0)
        Q["lupe"].location = (1.0 + 9.0 * (1 - q) + 0.10 * math.sin(t * 2.3), 5.45, 9.55 - 3.5 * (1 - q) + 0.08 * math.sin(t * 1.7))
        Q["lupe"].rotation_euler = (0, 0.35 * (1 - q) + 0.03 * math.sin(t * 2.0), 0)
        p = feder(anteil(t, fi - 0.16, fi + 0.16), 1.3)
        zeig(Q["abdruck"], p > 0.05)
        Q["abdruck"].scale = (0.80 * max(0.05, p),) * 3
        FAHRT[10].setze(K, t)

    elif t < S(12):   # ---------- 11: Rolltreppe, 82 Meter, krumm ----------
        Q = A["tube"]
        t1, t2 = W(11, "82") - 0.08, W(11, "dass") - 0.06
        quer = t1 <= t < t2                    # Längsschnitt von außen: die ganze krumme Röhre
        if quer:
            an(A, "speicher", "krone", "tube", "schacht")
            fertig_haus(A)
            plaza = True
            G["tube"].location, w0 = schacht_lage()
        else:
            an(A, "tube")
            innen = True
            himmel.setze(1.0, farben=("#fff3d8", "#fff3d8", "#fff3d8"), sonne=0.0, welt=0.62, weltfarbe=(1.0, 0.96, 0.9))
            G["tube"].location, w0 = (0, 0, 3000), 0.0
        G["tube"].rotation_euler = (0, 0, w0)
        for o in Q["links"]:
            zeig(o, not quer)
        v = 1.9
        s_t = t - S(11)
        for o, k, r in Q["stufen"]:
            s = ((k * 0.445 + v * t) % 84.5) - 1.5
            y, z, w = Q["weg"](s)
            o.location.y, o.location.z = y, z + 0.06
        for o, r, s0 in Q["gaeste"]:
            s = (s0 + 1.55 * v * t) % 80                     # rechts gehen sie auf der fahrenden Treppe auch noch hoch
            y, z, w = Q["weg"](s)
            o.location = (1.41, y, z + 0.06 + 0.05 * abs(math.sin(t * 7 + s0)))
            o.rotation_euler = (0, 0, math.pi)
        s = 7.5 + v * s_t
        for o, ds in Q["mitfahrer"]:           # stehen vor dir auf der Treppe und fahren mit
            y, z, w = Q["weg"](s + ds - 7.5)
            zeig(o, s + ds - 7.5 < 81)
            o.location = (-1.41, y, z + 0.06)
            o.rotation_euler = (0, 0, math.pi)
        y, z, w = Q["weg"](s)
        g = Vector(G["tube"].location)
        ort = g + Vector((-1.41 * math.cos(w0) - y * math.sin(w0), -1.41 * math.sin(w0) + y * math.cos(w0), z + 0.06))
        staunt = t >= t2
        f = BU.figur(A, "du", tuple(ort), K, "schock" if staunt else "froh", 0.4,
                     arm_l=(0.25, 0.2), arm_r=(2.35, 1.5) if staunt else (0.3, 1.2), haende=("offen", "offen"), gross=1.35 if quer else 1.0)
        if quer:
            FAHRT["schacht"].setze(K, t)
        else:
            if staunt:
                k0 = s - 4.9 - 0.9 * glatt(anteil(t, t2, S(12)))
            else:
                k0 = s - 5.0 - 1.9 * glatt(anteil(t, S(11), t1))
            ky, kz, kw = Q["weg"](max(-3.0, k0))
            zy, zz, _ = Q["weg"](s + (14 if staunt else 9))
            K.setze((g.x - (0.85 if staunt else 0.35), g.y + ky, g.z + kz + (2.2 if staunt else 2.5)), (g.x - (0.95 if staunt else 0.75), g.y + zy, g.z + zz + (2.0 if staunt else 1.6)), 22)

    elif t < S(13):   # ---------- 12: die Rechnung ----------
        an(A, "speicher", "krone", "rechnung")
        fertig_haus(A)
        plaza = True
        Q = A["bon"]
        u1, u2 = W(12, "Rechnung") - 0.35, W(12, "866") - 0.12
        l = 47 * ein(anteil(t, u1, u1 + 1.05)) + 60.5 * glatt(anteil(t, u2 - 0.35, u2 + 0.4))
        l = max(0.4, l)
        bon_stellen(Q, l, t)
        zeig(G["rechnung"], t > u1)
        FAHRT[12].setze(K, t)

    elif t < S(14):   # ---------- 13: Glückwunsch, Abendgold ----------
        an(A, "speicher", "krone")
        fertig_haus(A)
        plaza = True
        himmel.setze(0.9, farben=("#ffc994", "#c795c4", "#43549b"), sonne=2.7, welt=0.46, weltfarbe=(0.96, 0.88, 1.05), sonnenfarbe=(1.0, 0.74, 0.50), nebel="#e9b9b0")          # Dämmerung, damit das Feuerwerk leuchtet
        himmel.richtung((0.75, 0.42, -0.5))
        zeig(G["feuerwerk"], True)
        feuerwerk_setzen(A["feuerwerk"], t - S(13))
        FAHRT[13].setze(K, t)

    else:             # ---------- 14: sonst musst du das alles bezahlen ----------
        an(A, "speicher", "krone", "dich", "steg", "feuerwerk")
        fertig_haus(A)
        plaza = True
        himmel.setze(0.9, farben=("#ffc994", "#c795c4", "#43549b"), sonne=2.7, welt=0.46, weltfarbe=(0.96, 0.88, 1.05), sonnenfarbe=(1.0, 0.74, 0.50), nebel="#e9b9b0")          # Dämmerung, damit das Feuerwerk leuchtet
        himmel.richtung((0.75, 0.42, -0.5))
        FAHRT[14].setze(K, t)
        s = t - S(14)
        feuerwerk_setzen(A["feuerwerk"], s + 0.25)
        p = STEG + Vector((0, 0, 0.0))
        td = W(14, "bezahlen", ende=True) + 0.10          # hier wird FOLGEN gedrückt (schrift.json): Stempel BEZAHLT, der Chef freut sich
        gut = t > td + 0.10
        f = BU.figur(A, "chef", p, K, "lachen" if t < W(14, "sonst") or gut else "schreien", 0.0, mund_offen=0.4 + 0.5 * abs(math.sin(t * 9)),
                     arm_l=(1.35, 0.35), arm_r=(0.8, 1.9) if gut else (0.4, 1.5), haende=("offen", "daumen" if gut else "faust"), gross=1.0)
        u = feder(anteil(t, W(14, "sonst") - 0.25, W(14, "sonst") + 0.2), 1.4)
        e = G["dich"]
        rich = (K.pos - p).normalized()
        hand = BU.hand_welt(f, 1)
        q = hand + rich * (0.12 + 0.35 * u) + Vector((-rich.y, rich.x, 0)) * 0.30 * u + Vector((0, 0, 0.10))
        e.location = q
        e.rotation_euler = (0, 0, math.atan2(rich.x, -rich.y))
        e.scale = (max(0.05, 0.25 + 0.42 * u),) * 3
        zeig(e, u > 0.05)
        q = anteil(t, td + 0.02, td + 0.12)
        o = A["bon"]["stempel"]
        zeig(o, q > 0)
        o.scale = (2.6 - 1.6 * q,) * 3
        o.rotation_euler = (0, math.radians(14), 0)

    zeig(A["welt"], not innen)
    for p in A["plazaleute"].plan:
        zeig(p[0], plaza)
    for f in A["fig"].values():
        if not getattr(f, "_soll", False):
            f.sichtbar(False)


def bon_stellen(Q, l, t):
    """Kassenbon bis zur Länge l abgerollt; unten hängt die Papierrolle."""
    ob, n = Q["band"], 118
    co = np.empty(((n + 1) * 7, 3), np.float32)
    i = 0
    for j in range(n + 1):
        z = -106.0 * (1 - j / n)
        zz = max(z, -l)
        w = 0.35 * math.sin(zz * 0.11 + t * 2.0) * min(1, -zz / 30)
        for k in range(7):
            co[i] = ((k / 6 - 0.5) * 17.0, w - 0.4, zz)
            i += 1
    ob.data.vertices.foreach_set('co', co.ravel())
    ob.data.update()
    r = 0.9 + 3.4 * math.sqrt(max(0.0, 1 - l / 107.0))
    Q["rolle"].scale = (1, r, r)
    Q["rolle"].location = (0, 0.35 * math.sin(-l * 0.11 + t * 2.0) * min(1, l / 30) - 0.2 - r * 0.6, -l - r * 0.55)
    Q["rolle"].rotation_euler = (l / max(r, 0.5), 0, 0)
    zeig(Q["rolle"], l < 105.0)


def schallwellen(A, t, ab, gross=60):
    for k, o in enumerate(A["schall"]):
        s = t - ab - 0.17 * k
        u = (s / 1.05)
        da = 0 < u < 1 and t > ab
        zeig(o, da)
        if da:
            r = 5 + gross * ein(u)
            o.scale = (r, r * (1 - u) * 1.6 + 0.2, r)


def fertig_haus(A, sued=True, dach=0.0):
    sp = A["speicher"]
    zeig(sp["korsett"], False)
    for e in sp["etagen"]:
        zeig(e, False)
    zeig(sp["dach"], True)
    sp["dach"].location = (0, 0, 0)
    krone_stellen(A, sued=sued, dach=dach)


STEG = Vector((-330.0, -140.0, 0.0))      # Holzsteg gegenüber der Westspitze: Schlussbild mit Haus und Feuerwerk dahinter
STEG_AZ = math.atan2(STEG.x, -STEG.y)


def steg_bauen(M, g):
    """Kleiner Holzsteg im Wasser, auf dem am Schluss der Chef mit der Rechnung steht."""
    nz = Netz()
    for k in range(34):
        y0 = -9.0 + 0.36 * k
        nz.quader(-4.6, 4.6, y0, y0 + 0.33, -0.14, 0.0, k % 2, k % 2)
    for x in (-4.3, 4.3):
        nz.quader(x - 0.16, x + 0.16, -9.0, 3.3, -0.42, -0.14, 2)
        for y in (-8.4, -2.8, 2.7):
            nz.zylinder(x, y, 0.21, -8, 0.95, 12, 2, 2)
    m2 = matt("StegB", "#b98a5c", 0.85, 0.1)
    nz.ob("Steg", [M["holz"], m2, M["holzdunkel"]], g)
    g.location = STEG
    g.rotation_euler = (0, 0, STEG_AZ)


def feuerwerk_bauen(M, g):
    """Sieben Raketen: bunte Funken aus der Mitte, dahinter ein kurzer Schweif. (Ort, Zeit nach „Glückwunsch“, Größe, Farbe)"""
    farben = ("#ffd23c", "#ff5a5a", "#4fb7ff", "#7be36b", "#ffffff", "#ff8ad8")
    mats = [WZ.emission("Funke%d" % k, F(c), 1.0) for k, c in enumerate(farben)]
    bm = bm_kugel(1.0, 8, 6)
    for v in bm.verts:
        v.co.z *= 3.2
    netze = [bm_mesh("FunkeM%d" % k, bm.copy(), m, True) for k, m in enumerate(mats)]
    rnd = random.Random(31)
    out = []
    for (x, y, z, ab, gr, f) in ((96, 34, 150, 0.10, 40, 0), (70, -64, 134, 0.50, 34, 2), (118, 76, 126, 0.85, 34, 1), (92, -20, 168, 1.20, 42, 3), (74, -86, 160, 1.60, 34, 5), (110, 62, 164, 1.90, 38, 0), (90, 10, 140, 2.30, 40, 4)):
        funken = []
        n = 46
        for i in range(n):
            h = 1 - 2 * (i + 0.5) / n
            w = i * 2.39996 + rnd.uniform(-0.1, 0.1)
            d = Vector((math.sqrt(1 - h * h) * math.cos(w), math.sqrt(1 - h * h) * math.sin(w), h))
            o = objekt("Funke", netze[(f + (i % 5 == 0)) % len(netze)], g)
            o.rotation_mode = 'QUATERNION'
            o.rotation_quaternion = d.to_track_quat('Z', 'Y')
            funken.append((o, d * rnd.uniform(0.86, 1.06)))
        out.append((Vector((x, y, z)), ab, gr, funken, objekt("Rakete", netze[f], g)))
    return out


def feuerwerk_setzen(liste, s):
    for ort, ab, gr, funken, rak in liste:
        u = (s - ab) / 1.35
        steig = (s - ab + 0.55) / 0.55                       # vorher steigt die Rakete auf
        zeig(rak, 0 < steig < 1)
        if 0 < steig < 1:
            rak.location = ort + Vector((0, 0, -90 * (1 - ein(steig))))
            rak.scale = (0.7, 0.7, 1.6)
        for o, d in funken:
            da = 0 < u < 1
            zeig(o, da)
            if da:
                o.location = ort + d * gr * ein(min(1, u * 1.25)) + Vector((0, 0, -16 * u * u))
                g = 1.75 * (1 - u) ** 0.5
                o.scale = (g, g, g * (1.7 - 1.1 * u))


FAHRT = {}


def fahrten(T):
    S, W = T.start, T.wort
    FAHRT[1] = Fahrt((0.0, -58, 13, 278, (0, 0, 66), 27), (W(1, "stellst"), -52, 11, 275, (0, 0, 50), 27), (S(2), -46, 14, 282, (-4, 0, 34), 27))
    FAHRT[2] = Fahrt((S(2), -20, 5, 150, (0, -3000, -4), 27), (W(2, "Kakaosäcke"), -8, 7, 138, (0, -3000, 4), 27), (W(2, "Orchester"), 2, 9, 150, (0, -3000, 14), 27),
                     (W(3, "rammst"), 10, 7, 150, (0, -3000, 6), 27), (W(3, "bis"), 20, 3, 132, (0, -3000, -8), 27))
    FAHRT[3] = Fahrt((W(3, "bis") - 0.05, -50, 7, 205, (4, 0, 24), 27), (S(4), -74, 6, 180, (-14, 0, 24), 27))
    FAHRT[4] = Fahrt((S(4), -52, 26, 262, (0, 0, 26), 27), (W(4, "höhlst"), -46, 34, 262, (0, 0, 32), 27), (W(4, "Kürbis"), -30, 20, 272, (0, 0, 40), 27), (W(4, "nur"), -40, 40, 285, (2, 0, 14), 27), (S(5), -30, 46, 270, (2, 0, 12), 27))
    FAHRT[5] = Fahrt((S(5), -70, 14, 235, (0, 0, 40), 27), (W(5, "viele"), -44, 9, 250, (0, 0, 54), 27))
    FAHRT["scheibe"] = Fahrt((W(5, "viele") - 0.12, -20, -9, 15.5, (-21.9, -78, 4.2), 26), (W(5, "wie"), -4, -8, 15.5, (-21.2, -78, 4.0), 26), (S(6), 4, -7, 15.0, (-20.6, -78, 3.8), 26))
    FAHRT[6] = Fahrt((S(6), 11, -5, 24.5, (-22, -77, 4.3), 26), (W(6, "also"), -5, -4, 23.0, (-22, -77, 4.2), 26))
    FAHRT["ball"] = Fahrt((W(6, "also") - 0.1, -30, -7, 13.0, (-22.3, -78.6, 3.1), 25), (S(7), -20, -6, 11.4, (-22.1, -78.6, 3.0), 25))
    FAHRT[7] = Fahrt((S(7), -56, 12, 300, (-18, -40, 40), 25), (W(7, "und"), -44, 9, 285, (-14, -46, 42), 25))
    FAHRT["nadel"] = Fahrt((W(7, "und") - 0.08, -14, 5, 9.4, (0, 0.6, -897.4), 27), (W(7, "Stecknadel"), -6, 6, 8.6, (0, 0.6, -897.5), 27), (W(7, "fallen") + 0.1, 0, 12, 7.0, (0, 0.4, -899.0), 27), (S(8), 5, 14, 6.4, (0, 0.4, -899.3), 27))
    FAHRT[8] = Fahrt((S(8), -14, 9, 245, (6, 0, 66), 27), (W(8, "12.500"), -2, 7, 178, (8, 0, 62), 27), (W(8, "362"), 7, 3, 126, (10, 0, 56), 27), (S(9), 12, 4, 148, (10, 0, 57), 27))
    FAHRT[9] = Fahrt((S(9), 8, 11, 268, (6, 0, 50), 27), (W(9, "dein"), 0, 8, 146, (10, 0, 62), 27), (S(10), -4, 7, 112, (10, 0, 63), 27))
    FAHRT[10] = Fahrt((S(10), -18, 7, 8.2, (0.2, 0.6, 1501.9), 25), (W(10, "fräst"), -10, 8, 10.5, (0.2, 1.4, 1502.9), 25), (W(10, "und"), -4, 5, 17, (0.4, 5, 1507.2), 25), (W(10, "Muster"), -20, 3, 9.8, (0.7, 6, 1509.2), 26), (S(11), -12, 2, 11.8, (1.0, 6, 1509.4), 26))
    o, w0 = schacht_lage()
    du = lambda s, h: (o.x - math.sin(w0) * tube_weg(s)[0], o.y + math.cos(w0) * tube_weg(s)[0], o.z + tube_weg(s)[1] + h)
    t1, t2 = W(11, "82") - 0.08, W(11, "dass") - 0.06
    FAHRT["schacht"] = Fahrt((t1, 6, 4, 19, du(14, -1.5), 27), (t1 + 0.5, 16, 5, 34, du(19, -3.0), 27), (t1 + 1.35, 44, 8, 100, du(31, -10.0), 27), (t2, 47, 8, 106, du(32, -11.0), 27))
    FAHRT[12] = Fahrt((S(12), -104, 8, 96, (-66, 0, 98), 27), (W(12, "Geplant") + 0.1, -96, 5, 62, (-66, 0, 73), 27), (W(12, "Euro"), -90, 4, 60, (-66, 0, 68), 27), (W(12, "866") + 0.35, -87, 5, 62, (-66, 0, 15), 27), (S(13), -84, 6, 64, (-66, 0, 12), 27))
    FAHRT[13] = Fahrt((S(13), -76, 6, 250, (0, 0, 50), 27), (S(14), -58, 9, 268, (0, 0, 52), 27))
    az = math.degrees(STEG_AZ)
    zi = lambda q, h: (STEG.x + q * math.cos(STEG_AZ), STEG.y + q * math.sin(STEG_AZ), h)
    FAHRT[14] = Fahrt((S(14), az - 5, 1.0, 5.2, zi(0.42, 1.42), 25), (T.dauer, az + 3, 0.5, 4.5, zi(0.50, 1.40), 25))


def titelbild(A):
    """Cover: das Lagerhaus als Tausendfüßler, ganz nah am Gesicht (Schrift „1.732 BEINE?!“ kommt mit baugeschichten/titelbild.py)."""
    zustand(A, float(os.environ.get("TITEL_T", "17.0")))
    K = A["K"]
    az, el, r = math.radians(float(os.environ.get("TITEL_AZ", "-58"))), math.radians(3.0), float(os.environ.get("TITEL_R", "118"))
    ziel = Vector((-44.0, 0.0, 40.0))
    K.setze(ziel + Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))) * r, ziel, 26)


FILM = ModellFilm("elphi", "folge04-elbphilharmonie", bauen, zustand, titelbild)
fahrten(FILM.T)

if __name__ == "__main__":
    FILM.main()
