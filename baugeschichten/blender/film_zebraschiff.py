# Baugeschichten Folge 2 „Das Zebra-Schiff“ (Militärtechnik mit Konkurrenz, Jonathan 30.12.) – Hochkant-Short 1080×1920, 30 fps.
# Plan: baugeschichten/folge02-zebraschiff/plan.md. Gemeinsame Teile (Licht, Kamera, Untertitel, Hauptprogramm) in buehne.py,
# Welt in welt_meer.py, Figuren in figuren2d.py. Zeiten: eine Einstellung ist genau so lang wie ihre gesprochene Zeile.
# Aufruf:  Blender -b -P film_zebraschiff.py -- [von] [bis]  |  -- untertitel      Umgebung siehe buehne.py
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buehne as B
from buehne import SOLL, setz, zeige, anwenden, szenen, greife2d, hand_welt, figur, figuren_aus, menge, FG
import bpy
from mathutils import Vector, Matrix
from werkzeug import F, AKTIV, sammlung, leer, vmisch, glatt, ein, anteil, mischen, klemme
import werkzeug as _WZS; _WZS.STRUKTUR = float(os.environ.get("STRUKTUR", "0")); _WZS.FARBLOOK = float(os.environ.get("FARBLOOK", "0")); import figuren2d as _FG2; _FG2.STOFF = float(os.environ.get("STOFF", "0")); _WZS.TIEFE = float(os.environ.get("TIEFE", "0")); import takt as _TK; _TK.WOERTER = int(os.environ.get("UT_WOERTER", "3"))   # fertige Folge ohne Struktur/Farblook/Stoff/Tiefe, alte Untertitel (31.12.), damit nachgerenderte Bilder zu den alten passen
import welt_meer as W

# ======================= Einstellungen: (geplant von, bis, Text mit **Schlüsselwort**) =======================
# Fassung 4 (30.12.): Text im Stil der viralen Vorbilder, am Stück gesprochen, Erzähler Stimme 2 „Kumpel“ (Jonathan: „2 Stimme am besten“),
# Figurenstimmen wie in Fassung 3. Fassung 3 (freigegeben, eingeplant) steht in der Git-Geschichte und in stimme/.
EINST_PLAN = [
    (0.0, 3.6, "Wenn du ein **Kriegsschiff** anmalst wie ein **Zebra**, halten dich erst mal alle für komplett bescheuert."),
    (3.6, 7.6, "Aber es ist April 1917, und **U-Boote** versenken jeden Tag rund fünfzehn Schiffe,"),
    (7.6, 11.2, "also sucht dein Admiral die eine **Farbe**, die hilft: zwei Maler, ein **Test**."),
    (11.2, 14.8, "Ein U-Boot schießt mit **Übungstorpedos** auf euch beide, und wer getroffen wird, ist **raus**."),
    (14.8, 16.8, "Und du bist mit Abstand der **jüngste** Maler am ganzen Hafen."),
    (16.8, 19.4, "Dein Rivale macht es wie jeder normale Mensch und streicht sein Schiff **grau** wie das Meer."),
    (19.4, 21.4, "„Mein Schiff ist **unsichtbar**!“"),
    (21.4, 24.8, "Und du? Du nimmst Schwarz, Weiß, **Orange** und **Blau** und pinselst einfach kreuz und quer drüber."),
    (24.8, 27.6, "Dann kommt dein **Admiral** um die Ecke, und sein Gesicht wird so **lila** wie Rotkohl."),
    (27.6, 29.8, "„Warum parkt hier ein **Zirkuszelt**?!“"),
    (29.8, 32.0, "„Man **soll** es ja sehen, Herr Admiral!“"),
    (32.0, 35.4, "Und die Zeitung schreibt: halb **Kesselexplosion**, halb **Zugunglück**."),
    (35.4, 38.8, "Also fährt erst mal dein Rivale raus: graues Meer, graues Schiff, zack, **weg**."),
    (38.8, 42.0, "Doch dann kommt die **Sonne** raus, und sein Schiff qualmt wie ein alter **Grill**,"),
    (42.0, 44.0, "und **klonk**: Volltreffer, mitten in die Seite."),
    (44.0, 46.6, "Jetzt bist du dran, und dich sieht wirklich **jeder**. Sofort."),
    (46.6, 50.2, "„Es fährt nach **links**! Nein, nach **rechts**! Nein …“"),
    (50.2, 54.0, "Denn so ein Torpedo ist langsam, also muss man dahin zielen, wo das Schiff **gleich** ist."),
    (54.0, 56.8, "Und genau das kann hier kein **Mensch** mehr sagen. **Daneben!**"),
    (56.8, 60.0, "Sogar der **König** schaut durchs Rohr, und der war früher selbst Seemann."),
    (60.0, 62.0, "„Süd zu West. Ganz **klar**.“"),
    (62.0, 64.0, "**Falsch**, Majestät: Ostsüdost!"),
    (64.0, 68.6, "Glückwunsch, du Zebra-Maler: So fuhren im Ersten Weltkrieg über **viertausend** Schiffe, jedes mit **eigenem** Muster."),
    (68.6, 73.6, "Ob es half, weiß bis heute **keiner** genau, aber die Versicherung gab **Rabatt**. Und jetzt folg mir, sonst streicht der Admiral dein Handy **grau**."),
]
# Bildereignisse hängen an Wörtern: Einstellung → {Wortnummer in Fassung 3: Wort in Fassung 4 (und das wievielte)}
WORT = {0: {8: "halten"}, 1: {5: "versenken", 9: "fünfzehn"}, 2: {7: "zwei", 9: "Test"}, 3: {2: "schießt", 8: "raus"},
        7: {2: "Schwarz", 3: "Weiß", 4: "Orange", 6: "Blau", 7: "kreuz"}, 8: {3: "Admiral", 7: "lila"}, 12: {6: ("graues", 2), 8: "weg"}, 14: {0: "klonk"},
        15: {2: "dich", 5: "Sofort"}, 17: {4: "also", 7: "zielen", 8: "wo", 9: "das", 11: "gleich"}, 18: {6: "Daneben"}, 21: {1: "Ostsüdost"},
        23: {3: "weiß", 8: "aber", 10: "Versicherung", 12: "Rabatt"}}


def wortnummer(i, k):
    """Wortnummer aus Fassung 3 → Stelle desselben Bildereignisses im neuen Text"""
    ziel = WORT.get(i, {}).get(k)
    if ziel is None:
        return k
    return wort_stelle(i, *(ziel if isinstance(ziel, tuple) else (ziel, 1)))


def wort_stelle(i, ziel, n=1):
    for j, x in enumerate(EINST_PLAN[i][2].replace("**", "").split()):
        if x.strip("„“.,:!?").lower() == ziel.lower():
            n -= 1
            if n == 0:
                return j
    raise KeyError("%s fehlt in Einstellung %d" % (ziel, i))


ALLE = ["Meer", "Hafen", "SchiffDu", "SchiffRiv", "Zivil", "Requisiten", "Tiefe", "UBInnen", "Atelier", "Strand", "Geleit", "Zeichen", "Menge", "Figuren"]
M0 = Vector((900.0, 700.0, 0.0))          # offenes Meer, weit weg vom Hafen
MW = M0 + Vector((0, 0, W.WASSER))

HAFENLEUTE = [
    dict(oben="#f4f2ec", hose="#22408a", hut="matrose", streifen="#2f5fb8"),
    dict(oben="#c9742c", hose="#4a3a2a", hut="kappe", hutfarbe="#5a4a3a", bart="schnurr", bartfarbe="#3a2a1a"),
    dict(oben="#d8463a", hose="#3a3a46", haare="bob", haarfarbe="#6a3a1a"),
    dict(oben="#2f8f6a", hose="#5a4632", hut="kappe", hutfarbe="#2f5fa8"),
    dict(oben="#f4f2ec", hose="#22408a", hut="matrose", streifen="#d8392b"),
    dict(oben="#e7b23c", hose="#2a4674", haare="dutt", haarfarbe="#3a2418"),
    dict(oben="#5a7fb8", hose="#3a3a46", hut="muetze", hutfarbe="#c9402e", bart="voll", bartfarbe="#8a8682"),
    dict(oben="#8a5ab0", hose="#3a3a46", haare="kranz", haarfarbe="#9a9792", brille=True),
]
LEUTE_AUSDRUCK = ["froh", "neutral", "lachen", "froh", "freude", "neutral", "lachen", "froh"]


def bauen():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    B.render_einstellungen(sc)
    W.materialien()
    A = {}
    AKTIV["coll"] = sammlung("Meer")
    A["meer"] = W.Meer()
    AKTIV["coll"] = sammlung("Hafen")
    A["hafen"] = W.Hafen()
    A["wimpel"] = [(o, sum((v.co for v in o.data.vertices), Vector()) / len(o.data.vertices)) for o in A["hafen"].g.children if o.name.startswith("Wimpel")]
    AKTIV["coll"] = sammlung("SchiffDu")
    A["du_s"] = W.Schiff("SchiffDu", W.M["muster"])
    A["bug_du"] = W.Bugwelle("BugDu", A["du_s"].g)
    A["rauch_h"] = W.Rauch("RauchH", 80, False, 4)
    AKTIV["coll"] = sammlung("SchiffRiv")
    A["riv_s"] = W.Schiff("SchiffRiv", W.M["grau_schiff"])
    A["riv_s"].nebel_an()
    A["bug_riv"] = W.Bugwelle("BugRiv", A["riv_s"].g)
    A["rauch_d"] = [W.Rauch("RauchD%d" % i, 70, True, 7 + i) for i in range(3)]
    AKTIV["coll"] = sammlung("Zivil")
    A["zivil"] = W.Schiff("Zivil", W.M["zivil"])
    W.kielwasser("ZivilKiel", A["zivil"].g, 5)
    W.rauchfahne("ZivilRauch", A["zivil"].schlote, A["zivil"].g, 3)
    AKTIV["coll"] = sammlung("Requisiten")
    A["folg"] = FG.knopf_folgen()
    A["brett"] = W.Malerbrett("Brett")
    A["brett2"] = W.Malerbrett("Brett2", (1, 0, 1, 0))
    A["roller"] = W.Roller("Roller")
    A["roller2"] = W.Roller("Roller2", [W.M["farbe_grau"], W.M["farbe"][1]])
    A["pinsel"] = [W.Pinsel("Pinsel%d" % i, l, W.M["farbe"][k] if k < 4 else W.M["farbe_grau"], b) for i, (l, k, b) in enumerate(
        ((2.25, 3, 0.5), (2.35, 2, 0.52), (2.0, 1, 0.42), (2.0, 0, 0.42), (0.16, 3, 0.07)))]
    A["test_eimer"] = [W.eimer("TEimer%d" % i, (W.M["farbe"] + [W.M["farbe_grau"]])[i], (0, 0, 0)) for i in range(5)]
    A["du_eimer"] = [W.eimer("DEimer%d" % i, W.M["farbe"][i], (0, 0, 0), None, 0.9) for i in range(4)]
    A["riv_eimer"] = W.eimer("REimer", W.M["farbe_grau"], (0, 0, 0), None, 1.1)
    A["zeitung"] = W.Zeitung2("Zeitung", "HAFENPOST", [("HALB KESSEL-", 0.115), ("EXPLOSION,", 0.115), ("HALB ZUG-", 0.115), ("UNGLÜCK!", 0.115)])
    A["zirkus"] = W.Zirkusdach()
    A["klecks"] = W.Klecks()
    A["spritzer"] = [W.Tropfen("Spritz%d" % i, 26, [W.M["farbe"][i]], (0.02, 0.066), 11 + i) for i in range(4)]
    A["wasser_t"] = W.Tropfen("WasserT", 220, [W.M["gischt"], W.M["spritz"], W.M["spritz"]], (0.03, 0.17), 5)
    A["sand_t"] = W.Tropfen("SandT", 160, [W.M["sand"], W.M["sand"], W.M["sand"]], (0.03, 0.14), 11)          # Sandfontäne, wenn der Torpedo am Strand landet
    A["dampf"] = [W.Tropfen("Dampf%d" % i, 22, [W.M["gischt"]], (0.018, 0.05), 21 + i) for i in range(2)]
    A["rabatt"] = W.Rabattschild()
    A["torpedo"] = W.Torpedo()
    A["spur"] = W.Schaumspur()
    A["peri"] = [W.Periskop("Peri%d" % i) for i in range(3)]
    A["moewen"] = [W.Moewe("Moewe%d" % i) for i in range(7)]
    AKTIV["coll"] = sammlung("Tiefe")
    A["uw"] = W.Unterwasser()
    A["uboot"] = W.UBoot()
    A["blasen"] = W.Blasen()
    AKTIV["coll"] = sammlung("UBInnen")
    A["innen"] = W.UBootInnen()
    # Schiffe als Kopiervorlagen: Atelier-Modelle (ohne Fahrt) und Geleitzug (mit Kielwasser und Rauch)
    modelle = [W.modell("ModellDu", W.M["muster"])] + [W.modell("Modell%d" % i, W.M["muster_n"][i]) for i in range(5)]
    fahrt = [W.modell("Fahrt%d" % i, m, True, i + 1) for i, m in enumerate([W.M["muster"]] + W.M["muster_n"])]
    AKTIV["coll"] = sammlung("Atelier")
    A["atelier"] = W.Atelier(modelle[0], modelle[1:])
    AKTIV["coll"] = sammlung("Strand")
    A["strand"] = W.Strand()
    AKTIV["coll"] = sammlung("Geleit")
    A["geleit"] = []
    rr = random.Random(6)
    for r in range(9):
        for k in range(7):
            e = bpy.data.objects.new("Geleit%d_%d" % (r, k), None)
            e.instance_type, e.instance_collection = 'COLLECTION', fahrt[(r * 3 + k * 2 + (r // 3)) % len(fahrt)]
            bpy.data.collections["Geleit"].objects.link(e)
            A["geleit"].append((e, (k - 3) * 118.0 + (r % 2) * 59.0 + rr.uniform(-9, 9), r * 78.0 + rr.uniform(-7, 7), rr.uniform(0, 6)))
    AKTIV["coll"] = sammlung("Zeichen")
    A["ziel"] = W.Zielgrafik()
    A["knall"] = W.Knall("Knall", "KLONK!")
    A["maske"] = W.PeriskopMaske()
    A["scheibe"] = W.Sonnenscheibe()
    # ---- Figuren ----
    AKTIV["coll"] = sammlung("Figuren")
    A["fig"] = FG.besetzung_marine()
    A["fig"]["admiral"].hut_z = 0.075          # Mütze etwas höher: Augen und Brauen bleiben unter dem Schirm sichtbar
    A["mengen_coll"] = []
    for i, art in enumerate(HAFENLEUTE):
        c = bpy.data.collections.new("LeuteV%d" % i)
        AKTIV["coll"] = c
        f = FG.Figur2D("LV%d" % i, **art)
        f.sichtbar(True)
        f.ausdruck(LEUTE_AUSDRUCK[i])
        f.blick([0.3, -0.4, 0.5, -0.2, 0.2, -0.5, 0.4, -0.3][i])
        f.haende("offen", "offen") if i % 2 == 0 else f.haende("faust", "zeigen")
        f.pose(arm_l=(0.4, 0.5), arm_r=(2.0 if i % 2 else 0.35, 0.3))
        A["mengen_coll"].append(c)
    AKTIV["coll"] = sammlung("Menge")
    A["menge"] = []
    for i in range(24):
        e = bpy.data.objects.new("Menge%d" % i, None)
        e.instance_type, e.instance_collection = 'COLLECTION', A["mengen_coll"][i % 8]
        bpy.data.collections["Menge"].objects.link(e)
        e.scale = (FG.K,) * 3
        e.hide_render = True
        A["menge"].append(e)
    AKTIV["coll"] = None
    A["licht"] = B.Licht(sc, sonne=3.5, welt=0.72, himmel=0.76, toenung=(0.74, 0.88, 0.98))
    A["kam"] = B.Kamera(sc)
    return sc, A


# ======================= Hilfen =======================
def flug(K, p0, z0, p1, z1, e, b0=24, b1=None, blende=None, fokus=None):
    """Kamerafahrt mit gleichmäßig wirkendem Größenwechsel: Der Abstand wächst exponentiell, das Ziel wandert im gleichen Verhältnis."""
    p0, z0, p1, z1 = (Vector(q) for q in (p0, z0, p1, z1))
    a0, a1 = p0 - z0, p1 - z1
    r0, r1 = a0.length, a1.length
    r = r0 * (r1 / r0) ** e
    k = (r - r0) / (r1 - r0) if abs(r1 - r0) > 0.02 * r0 else e
    z = z0.lerp(z1, k)
    d = a0.normalized().slerp(a1.normalized(), e)
    K.setze(z + d * r, z, mischen(b0, b1 or b0, e), blende, fokus)


def federn(s, s0, dauer=0.35, ueber=0.18):
    """0 → 1 mit kleinem Überschwinger (Schilder, Sterne, Zeltdach ploppen auf)."""
    x = klemme((s - s0) / dauer)
    if x <= 0:
        return 0.0
    return 1 - (1 - x) ** 3 + ueber * math.sin(math.pi * x) * (1 - x) * 2.2


def farbe_misch(a, b, f):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join("%02x" % int(round(int(a[i:i + 2], 16) + (int(b[i:i + 2], 16) - int(a[i:i + 2], 16)) * f)) for i in (0, 2, 4))


GRAU = ("#b4c0c6", "#a3b4be", "#8fa6b4")          # Dunst: Horizont, Mitte, oben
GOLD = ("#ffd873", "#ffab4e", "#4f9fe0")          # Sonne bricht durch


def himmel(Li, a, b=None, f=0.0, **kw):
    c = a if b is None else tuple(farbe_misch(x, y, f) for x, y in zip(a, b))
    Li.farbhimmel(1.0, *c, **kw)


def requisiten_aus(A):
    for k in ("brett", "brett2", "roller", "roller2", "riv_eimer", "zeitung", "zirkus", "klecks", "rabatt", "torpedo", "spur"):
        zeige(getattr(A[k], "g", A[k]), False)
    for liste in ("pinsel", "test_eimer", "du_eimer", "spritzer", "dampf", "peri", "moewen"):
        for o in A[liste]:
            zeige(getattr(o, "g", o), False)
    zeige(A["wasser_t"].g, False)
    zeige(A["sand_t"].g, False)
    for g_ in A["folg"]:
        zeige(g_, False)
    for k in ("ziel", "knall", "maske", "scheibe"):
        zeige(A[k].g, False)
    zeige(A["rauch_h"].g, False)
    for r in A["rauch_d"]:
        zeige(r.g, False)
    zeige(A["bug_du"].g, False)
    zeige(A["bug_riv"].g, False)
    zeige(A["uw"].g, True)
    zeige(A["blasen"].g, True)
    for o, _ in A["wimpel"]:
        SOLL[o] = False


def an(x):
    zeige(getattr(x, "g", x), True)


def haelt_roller(A, fig, seite, kontakt, griff, farbe, roller="roller"):
    """Figur hält den Farbroller: Hand zum Griffpunkt, Stiel von der Hand bis zur Bordwand."""
    an(A[roller])
    greife2d(fig, seite, griff)
    h = hand_welt(fig, seite)
    for o, da in A[roller].setze(h, kontakt, farbe):
        SOLL[o] = not da
    return h


def sprecher(f, i, s):
    """Mund bewegt sich mit der Stimme (nur bei offenem Mund)."""
    f.mund_offen.scale = (1.0, 1.0, FILM.mund(i, s))


def moewenschwarm(A, t, mitte, r, z, n=5, tempo=0.5, flucht=None):
    """Möwen kreisen; flucht = (Sekunde, Richtung): ab dann fliegen sie weg."""
    for i in range(n):
        m = A["moewen"][i]
        an(m)
        a = t * tempo + i * 2 * math.pi / n
        q = Vector((mitte[0] + math.cos(a) * r * (0.8 + 0.1 * i), mitte[1] + math.sin(a) * r * 0.6, z + 1.2 * math.sin(i * 2.1 + t)))
        w = a + math.pi / 2
        if flucht:
            dt = max(0.0, flucht[0])
            q += Vector(flucht[1]) * (dt * dt * 5.0) + Vector((0, 0, 2.5 * dt * dt))
            if dt > 0.05:
                w = math.atan2(flucht[1][1], flucht[1][0]) + 0.2 * math.sin(i)
        m.setze(q, w, t * (1.6 if flucht and flucht[0] > 0 else 1.0) + i * 0.37)


def hafen_ruhe(A, t, farbe_du=2.0, farbe_riv=2.0):
    """Beide Schiffe liegen am Kai, ruhiges Hafenwasser."""
    A["du_s"].setze(W.SCHIFF_DU, 0.0, t, 0.25)
    A["riv_s"].setze(W.SCHIFF_RIV, 0.0, t + 1.7, 0.25)
    W.front(W.M["muster"], farbe_du)
    W.front(W.M["grau_schiff"], farbe_riv)


def brett_an(A, k, schiff, xl, z_welt, seite, t):
    """Malerbrett am Schiff aufhängen (xl = Stelle am Rumpf, seite +1 = See, −1 = Kai). Gibt die Standmitte zurück."""
    zl = schiff.dh((xl + W.SCHIFF_L / 2) / W.SCHIFF_L)
    breit = max(schiff.halb((xl + dx + W.SCHIFF_L / 2) / W.SCHIFF_L)[0] for dx in (-1.6, 0, 1.6))
    reling = schiff.punkt((xl, seite * breit, zl))
    p = Vector((reling.x, reling.y + seite * 0.42, z_welt))
    an(A[k])
    A[k].setze(p, reling.z + 0.03, 0.0, 0.0, -seite)
    return p


def bordwand(schiff, xl, zl, seite, ab=0.0):
    """Weltpunkt auf der Bordwand (Schiffskoordinaten xl, zl), ab = Abstand nach außen."""
    return schiff.punkt((xl, schiff.wand(xl, zl, seite) + seite * ab, zl))


# ======================= Zustand pro Bild =======================
def zustand(A, t):
    i = FILM.index(t)
    a, b, _ = FILM.einst[i]
    s, d = t - a, b - a
    u = s / d

    def w(k):
        return FILM.wort(i, wortnummer(i, k))

    def wo(wort, n=1):
        return FILM.wort(i, wort_stelle(i, wort, n))
    fig, K, Li = A["fig"], A["kam"], A["licht"]
    meer, S_du, S_riv = A["meer"], A["du_s"], A["riv_s"]
    figuren_aus(A)
    requisiten_aus(A)
    for e in A["menge"]:
        setz(e, True)
    Li.normal()
    fig["admiral"].kopf_normal()
    fig["admiral"].muster_muetze(False)
    S_riv.anstrich(W.M["grau_schiff"])
    S_riv.nebel_setzen(0.0)
    W.front(W.M["muster"], 2.0)          # Vorgabe: fertig bemalt (Modelle im Atelier und Geleitzug nutzen dasselbe Muster)
    KAI, SEE = (0.45, 0.6, -0.66), (0.35, -0.6, -0.72)          # Licht für Blicke vom Kai aufs Meer / vom Meer auf den Kai

    if i == 0:   # ---- Haken: du malst das Kriegsschiff als Zebra an (Seeseite), Kamera reißt auf ----
        szenen(ALLE, ("Meer", "Hafen", "SchiffDu", "SchiffRiv", "Requisiten", "Figuren"))
        Li.richtung(SEE)
        hafen_ruhe(A, t)
        meer.setze(t, (10, 40), 0.16)
        x = 9.5
        p = brett_an(A, "brett", S_du, x, 1.15, 1, t)
        schwung = math.sin(s * 5.2)
        kon = bordwand(S_du, x - 0.95, 4.75 + 0.5 * schwung, 1, 0.1)
        flug(K, p + Vector((-1.1, 3.7, 1.45)), p + Vector((-0.2, 0, 1.2)), (66, 54, 11), (12.5, 7.3, 5.2), glatt(anteil(s, 0.55, 3.0)) * 0.955 + 0.045 * anteil(s, 0.2, d), 26, 20)
        du = figur(A, "du", p + Vector((0.25, 0, 0)), K, "verschmitzt" if s < w(8) else "froh", 0.55)
        haelt_roller(A, du, 1, kon, p + Vector((-0.38, 0, 1.05 + 0.24 * schwung)), 1)

    elif i == 1:   # ---- Offenes Meer: drei Periskope entdecken einen Dampfer ----
        szenen(ALLE, ("Meer", "Zivil", "Requisiten", "Figuren"))
        Li.richtung((0.45, 0.6, -0.66))
        meer.setze(t, (M0.x, M0.y + 60), 0.3)
        A["zivil"].setze((M0.x - 5 + 3.2 * s, M0.y + 185, 0), 0.0, t, 0.15)
        um = glatt(anteil(s, w(9) - 0.1, w(9) + 0.2))                       # „fünfzehn“: alle drehen sich zum Dampfer
        for k, (x, y, s0, spaeh) in enumerate(((0.15, 0.0, 0.25, 0.5), (-1.55, 3.4, w(5), 0.25), (1.75, 5.6, w(5) + 0.45, -0.3))):
            pe = A["peri"][k]
            an(pe)
            hoch = mischen(-0.5, 1.12, federn(s, s0, 0.5, 0.12))
            dreh = spaeh * math.sin(2.4 * (s - s0)) * (1 - um) + (math.pi + 0.05 * (k - 1)) * um
            wx, wy = M0.x + x, M0.y + y
            pe.setze((wx, wy, W.WASSER), dreh, hoch, t, meer.hoehe(wx, wy, t, 0.3))
        flug(K, MW + Vector((-0.75, -3.7, 1.15)), MW + Vector((0.12, 0.4, 0.95)), MW + Vector((-0.35, -4.6, 1.75)), MW + Vector((0.15, 3.0, 1.2)), glatt(u), 24)
        moewenschwarm(A, t, (M0.x + 3, M0.y + 34), 7, 7.0, 3)

    elif i == 2:   # ---- Kai: der Admiral sucht die Farbe, zwei Maler treten an ----
        szenen(ALLE, ("Meer", "Hafen", "SchiffDu", "SchiffRiv", "Requisiten", "Menge", "Figuren"))
        Li.richtung(KAI)
        hafen_ruhe(A, t, -1, -1)
        meer.setze(t, (20, 40), 0.16)
        X = 20.0
        lauf = glatt(anteil(s, w(7) - 0.45, w(7) + 0.3))
        flug(K, (X + 0.75, -11.6, 1.75), (X, -5.6, 1.95), (X - 0.35, -11.9, 1.7), (X, -5.6, 1.9), glatt(u), 24)
        blick = 0.75 * math.sin(s * 3.6) if s < w(7) - 0.3 else -0.5 * math.cos((s - w(7)) * 3.0)
        such = 1 - glatt(anteil(s, w(7) - 0.75, w(7) - 0.35))          # geht an den Eimern entlang und schaut in jeden hinein
        figur(A, "admiral", (X + 0.95 * math.cos(s * 2.5 + 0.4) * such, -6.15, 0), K, "neutral" if s < w(7) else "boese", (-0.65 * math.sin(s * 2.5 + 0.4) if such > 0.5 else blick), hoch=-0.55 * such,
              arm_r=(0.55, 2.15 + 0.12 * math.sin(s * 11)), arm_l=(0.3, 0.4) if s < w(9) else (1.3, 1.5), haende=("zeigen", "faust"),
              **({k_: v_ for k_, v_ in FG.gehen(s * 2.4, 0.9 * such).items() if not k_.startswith("arm")}))
        for k, o in enumerate(A["test_eimer"]):
            an(o)
            o.location, o.scale = (X - 0.9 + 0.45 * k, -7.05, 0), (0.88, 0.88, 0.88)
        gang = FG.gehen(s * 2.6, 1.0 - anteil(s, w(7) + 0.1, w(7) + 0.3))
        figur(A, "du", (mischen(X - 3.1, X - 1.12, lauf), -5.95, 0), K, "verschmitzt", 0.45, **gang)
        figur(A, "rivale", (mischen(X + 3.2, X + 1.14, lauf), -5.95, 0), K, "stolz", -0.45, **gang)

    elif i == 3:   # ---- Unter Wasser: U-Boot schießt den Übungstorpedo mit Boxhandschuh ----
        szenen(ALLE, ("Tiefe", "Requisiten", "Figuren"))
        o = W.UNTER
        Li.richtung((0.3, 0.45, -0.84))
        A["uw"].setze(t)
        A["uboot"].setze(o + Vector((-26.5, 5.2, 2.4)), 0.0, t)
        an(A["torpedo"])
        s0 = w(2)
        x = -7.0 + 2.0 * glatt(anteil(s, 0, s0)) + 6.4 * max(0.0, s - s0) + 0.6 * max(0.0, s - s0) ** 2 * 0.5
        yt, zt = mischen(3.2, 0.2, glatt(anteil(s, s0, s0 + 1.1))), mischen(1.5, 0.4, glatt(anteil(s, s0, s0 + 1.1)))
        boxt = max(0.0, math.sin(math.pi * anteil(s, w(8) - 0.02, w(8) + 0.42))) * 0.95 + 0.5 * max(0.0, math.sin(math.pi * anteil(s, w(8) + 0.45, w(8) + 0.8)))
        q = o + Vector((x, yt, zt))
        A["torpedo"].setze(q, 0.0, t, 0.03 * math.sin(t * 2), stoss=boxt)
        A["blasen"].setze(t, q + Vector((-2.8, 0, 0)), (1, 0, 0))
        e = glatt(anteil(s, 0.1, 1.5))
        K.setze(q + vmisch((8.0, -4.9, 1.7), (7.0, -6.0, 1.3), e), q + vmisch((0.5, 1.6, 0.6), (1.15, 0.1, 0.15), e), 22)

    elif i == 4:   # ---- Du, der jüngste Maler, zwischen Riesen mit Riesenpinseln ----
        szenen(ALLE, ("Meer", "Hafen", "SchiffDu", "SchiffRiv", "Requisiten", "Menge", "Figuren"))
        Li.richtung(KAI)
        hafen_ruhe(A, t, -1, -1)
        meer.setze(t, (0, 40), 0.16)
        m = Vector((-6.0, -6.2, 0))
        ang = mischen(-0.2, 0.2, glatt(u))
        K.setze(m + Vector((5.7 * math.sin(ang), -5.7 * math.cos(ang), 0.9)), m + Vector((0, 0.5, 1.6)), 20, None)
        for k, (nm, x) in enumerate((("maler1", -1.02), ("maler2", 1.02))):
            seite = -1 if x < 0 else 1
            arme = dict(arm_r=(0.45, 1.6), arm_l=(0.2, 0.3)) if seite < 0 else dict(arm_l=(0.45, 1.6), arm_r=(-0.12, 0.0))          # maler2: Hand hinter dem Rücken, sonst liegt sie genau auf deiner Pinselhand
            f = figur(A, nm, m + Vector((x, 0.5, 0)), K, ("neutral", "stolz")[k], -0.6 * seite, hoch=-0.6, gross=1.28, neig=-0.09 * seite * glatt(anteil(s, 0.25, 0.8)), **arme)
            h = hand_welt(f, seite)
            an(A["pinsel"][k])
            A["pinsel"][k].setze(h + (K.pos - h).normalized() * 0.03 + Vector((0, 0, -1.05)), (0.03 * seite, 0, 1), ang)
        menge(A, [(-12.5, -3.2, 0), (0.6, -2.6, 0)], K, t)
        du = figur(A, "du", m + Vector((0.02, -0.6, 0)), K, "froh", 0.0, hoch=0.45 * glatt(anteil(s, 0.3, 0.8)), arm_l=(0.55, 1.9), arm_r=(0.3, 0.3))
        h = hand_welt(du, 1)
        an(A["pinsel"][4])
        A["pinsel"][4].setze(h + (K.pos - h).normalized() * 0.03, (0.1, 0, 1), ang)

    elif i == 5:   # ---- Rivale streicht sein Schiff elegant grau ----
        szenen(ALLE, ("Meer", "Hafen", "SchiffDu", "SchiffRiv", "Requisiten", "Figuren"))
        Li.richtung(KAI)
        xr = mischen(-88.5, -83.6, glatt(u) * 0.6 + 0.4 * u)
        kz = 2.55 + 1.15 * math.sin(s * 3.4 - 0.6)
        kx = xr + 0.95 - W.SCHIFF_RIV[0]
        hafen_ruhe(A, t, -1, (kx + 0.24 + W.SCHIFF_L / 2) / W.SCHIFF_L)
        meer.setze(t, (-85, 40), 0.16)
        K.setze((xr - 1.55 + 0.7 * u, -5.9, 1.15), (xr + 0.42, 0.0, 1.95), 24, None)
        riv = figur(A, "rivale", (xr, -0.95, 0), K, "stolz", 0.35, neig=0.05 * math.sin(s * 3.4), **{k: v for k, v in FG.gehen(s * 1.5, 0.55).items() if k.startswith("bein") or k == "huepf"},
                    arm_r=(1.2, 1.9), haende=("faust", "offen"))
        kon = bordwand(S_riv, kx, kz + 2.75, -1, 0.1)
        haelt_roller(A, riv, 1, kon, Vector((xr + 0.42, -0.95, mischen(1.0, 1.75, (kz - 1.4) / 2.3))), 0, "roller2")
        an(A["riv_eimer"])
        A["riv_eimer"].location = (-84.9, -0.62, 0)          # an der Bordwand, nicht vor seinen Beinen (Jury 30.12.)

    elif i == 6:   # ---- „Mein Schiff ist unsichtbar!“ – riesig und grau direkt hinter ihm ----
        szenen(ALLE, ("Meer", "Hafen", "SchiffDu", "SchiffRiv", "Requisiten", "Figuren"))
        Li.richtung(KAI)
        hafen_ruhe(A, t, -1, 2)
        meer.setze(t, (-85, 40), 0.16)
        weit = glatt(anteil(s, w(3) - 0.15, w(3) + 0.35))
        flug(K, (-40.6, -10.4, 1.5), (-51.2, -3.0, 3.1), (-43.5, -8.35, 0.85), (-52.4, -3.3, 2.75), glatt(u), 20)
        riv = figur(A, "rivale", (-46.6, -6.0, 0), K, "freude" if s > w(3) - 0.1 else "lachen", 0.25 - 0.6 * weit, neig=-0.05 * weit,
                    arm_l=(mischen(0.5, 1.2, weit), mischen(1.6, 0.9, weit)), arm_r=(mischen(0.5, 1.75, weit), mischen(1.6, 0.25, weit)), haende=("offen", "offen"))
        sprecher(riv, i, s)
        # Ein Zuschauer sieht das unsichtbare Schiff sehr gut
        zeigt = glatt(anteil(s, w(3) + 0.35, w(3) + 0.65))
        gang = anteil(s, 0.0, 1.55)
        figur(A, "matrose", (mischen(-55.5, -50.9, gang), mischen(-7.4, -6.3, gang), 0), K, "froh" if gang < 1 else ("neutral" if zeigt < 0.5 else "schock"), 0.45, haende=("zeigen", "faust"),
              **(FG.gehen(s * 2.6, 1.0) if gang < 1 else dict(arm_r=(0.3, 0.3), arm_l=(mischen(0.3, 2.15, zeigt), 0.1))))
        moewenschwarm(A, t, (-66, 6), 6, 16, 3)

    elif i == 7:   # ---- Du: Schwarz, Weiß, Orange, Blau – kreuz und quer ----
        szenen(ALLE, ("Meer", "Hafen", "SchiffDu", "SchiffRiv", "Requisiten", "Menge", "Figuren"))
        Li.richtung(KAI)
        kreuz = w(7)
        meer.setze(t, (10, 40), 0.16)
        zug = anteil(s, kreuz - 0.08, d - 0.12)          # das Brett saust am Rumpf entlang, das Muster hinterher bis zum Bug
        x0 = mischen(-0.6, 5.2, anteil(s, 0.0, kreuz))
        x = mischen(x0, 31.0, zug ** 1.25)
        hafen_ruhe(A, t, (x + 1.05 + W.SCHIFF_L / 2) / W.SCHIFF_L + 0.1 * zug ** 4, 2)
        p = brett_an(A, "brett", S_du, x, 1.05, -1, t)
        farben = [1, 0, 3, 2]
        zeiten = [w(2), w(3), w(4), w(6)]
        ff = 0
        for k, tz in enumerate(zeiten):
            if s >= tz - 0.05:
                ff = k
        schnell = 5.0 if s < kreuz else 13.0
        kz = 2.42 + 0.62 * math.sin(s * schnell)
        kon = bordwand(S_du, x + 0.95, kz + 2.75, -1, 0.1)
        flug(K, p + Vector((-1.9, -4.3, 0.55)), p + Vector((0.2, 0, 1.3)), (49.5, -25.5, 5.6), (17.5, 5.0, 6.6), glatt(anteil(s, kreuz - 0.3, kreuz + 0.55)) * 0.985 + 0.015 * u, 24, 19)
        du = figur(A, "du", p + Vector((-0.1, 0, 0)), K, "freude" if s > kreuz else "lachen", 0.5, huepf=0.05 * abs(math.sin(s * 9)), arm_r=(1.4 + 0.5 * math.sin(s * 8), 0.6), haende=("faust", "offen"))
        haelt_roller(A, du, 1, kon, p + Vector((0.36, 0, 1.12 + 0.22 * math.sin(s * schnell))), farben[ff])
        eimer_x = {1: -1.34, 0: -0.88, 3: 0.92, 2: 1.38}
        for k, tz in enumerate(zeiten):          # zu jedem Farbwort spritzt genau diese Farbe aus ihrem Eimer
            sp = A["spritzer"][farben[k]]
            an(sp)
            if s < kreuz - 0.25:
                sp.setze(s, p + Vector((eimer_x[farben[k]], -0.05, 0.38)), 0.75, 4.6, 1.0, t0=tz, gross=0.95, zug=(0.12 * (1 if k > 1 else -1), -0.2, 0))
            else:
                weit_ = (K.pos - p).length
                sp.setze(s, kon + Vector((0.4 * (k - 1.5), -0.3, 0)), 2.0 + 0.06 * weit_, 4.5 + 0.05 * weit_, 0.8, gross=0.8 + 0.07 * max(0.0, weit_ - 4.5), zug=(-4.0, 0, 0))
        for o, m_ in A["wimpel"]:          # Kamera fliegt durch die Wimpelkette: nahe Wimpel aus, sonst blitzt ein Dreieck auf
            if (m_ - K.pos).length < 9.0:
                SOLL[o] = True
        menge(A, [(30.5, -5.0, 0), (28.0, -6.2, 0), (14.0, -5.0, 0), (16.0, -6.4, 0), (33.5, -7.5, 0), (40.0, -4.6, 0), (42.0, -6.0, 0)], K, t, 0.6)

    elif i == 8:   # ---- Der Admiral kommt, sein Gesicht wird lila ----
        szenen(ALLE, ("Meer", "Hafen", "Requisiten", "Menge", "Figuren"))
        Li.richtung((0.35, -0.6, -0.72))
        meer.setze(t, (6, 40), 0.16)
        halt = w(3) + 0.35
        lauf = anteil(s, 0.0, halt)
        px = mischen(9.6, 6.2, ein(lauf) * 0.4 + 0.6 * lauf)
        lila = glatt(anteil(s, w(7) - 0.35, w(7) + 0.35))
        zit = lila * (1 - 0.3 * anteil(s, d - 0.3, d))
        blick_hoch = glatt(anteil(s, halt - 0.05, halt + 0.25))
        f = figur(A, "admiral", (px, -4.6, 0), K, "neutral" if s < halt else ("schock" if lila < 0.45 else "wuetend"), 0.4 * (1 - blick_hoch), hoch=0.25 * blick_hoch,
                  kopf_neig=0.045 * math.sin(s * 42) * zit, **(FG.gehen(s * 2.6, 1.0) if lauf < 1 else dict(arm_l=(0.35, 0.5), arm_r=(0.35, 0.5))))
        c0, c1 = F(FG.KOPF), F("#a45cc4")
        f.kopf_farbe(tuple(c0[k] + (c1[k] - c0[k]) * lila for k in range(3)) + (1,))
        sprung = max(0.0, math.sin(math.pi * anteil(s, w(7), w(7) + 0.3))) + 0.5 * max(0.0, math.sin(math.pi * anteil(s, w(7) + 0.32, w(7) + 0.55)))
        f.hut.location.z = f.hut_z + 0.42 * sprung + 0.04 * zit
        f.hut.rotation_euler = (0, 0.28 * sprung, 0)
        flug(K, (7.4, -0.6, 1.5), (px * 0.6 + 6.2 * 0.4, -4.6, 1.25), (6.35, -2.35, 1.32), (6.2, -4.6, 1.33), glatt(anteil(s, 0.15, w(7) + 0.3)), 30, 32, 2.0)
        if lila > 0.3:
            B.update()
            k_ = B.welt(f.kopf).translation
            for q, sd in zip(A["dampf"], (-1, 1)):
                an(q)
                q.setze(s, k_ + Vector((-sd * 0.29, 0.03, 0.03)), 0.16, 0.35, 0.6, t0=None, zug=(-sd * 1.05, 0, 0.5), gross=lila, schwer=-0.8, streck=0.3)
        menge(A, [(1.2, -10.5, 0), (2.6, -12.0, 0), (11.5, -11.0, 0)], K, t)

    elif i == 9:   # ---- „Warum parkt hier ein Zirkuszelt?!“ ----
        szenen(ALLE, ("Meer", "Hafen", "SchiffDu", "SchiffRiv", "Requisiten", "Figuren"))
        Li.richtung(KAI)
        hafen_ruhe(A, t)
        meer.setze(t, (6, 40), 0.16)
        f = figur(A, "admiral", (6.2, -4.6, 0), K, "schreien", 0.45, hoch=0.35, huepf=0.05 * abs(math.sin(s * 8)) * (s > w(3)), arm_l=(2.15 + 0.12 * math.sin(s * 14), 0.1), arm_r=(0.4, 0.9),
                  haende=("zeigen", "faust"), kopf_neig=0.02 * math.sin(s * 30))
        f.kopf_farbe("#a45cc4")
        sprecher(f, i, s)
        flug(K, (4.9, -8.9, 0.9), (7.1, -2.6, 2.7), (3.9, -14.5, 1.1), (7.6, -0.6, 6.0), glatt(anteil(s, 0.3, w(4) + 0.15)), 24, 22)
        z = federn(s, w(4) - 0.05, 0.4, 0.3)
        if z > 0:
            an(A["zirkus"])
            A["zirkus"].g.location = S_du.punkt((7.6, 0, 13.6))
            A["zirkus"].g.scale = (z, z, z * (1 + 0.15 * math.sin(max(0, s - w(4)) * 22) * math.exp(-max(0, s - w(4)) * 5)))
            A["zirkus"].fahne.rotation_euler = (0, 0, 0.35 * math.sin(t * 7))

    elif i == 10:   # ---- „Man soll es ja sehen, Herr Admiral.“ (von oben, der Admiral steht unten) ----
        szenen(ALLE, ("Meer", "Hafen", "SchiffDu", "Requisiten", "Menge", "Figuren"))
        Li.richtung((0.15, 0.62, -0.72))
        hafen_ruhe(A, t)
        meer.setze(t, (6, 40), 0.16)
        p = brett_an(A, "brett", S_du, 8.6, 2.35, -1, t)
        ad = Vector((1.8, -1.95, 0))
        flug(K, p + Vector((5.3, -2.5, 2.5)), p + Vector((-4.4, -0.72, 0.0)), p + Vector((4.8, -2.35, 2.4)), p + Vector((-4.4, -0.66, 0.05)), glatt(u), 21)
        du = figur(A, "du", p + Vector((-0.2, -0.12, 0)), K, "lachen" if s < w(6) else "verschmitzt", -0.35, hoch=-0.25, arm_r=(2.1, 0.35 + 0.15 * math.sin(s * 10)), arm_l=(0.3, 0.5), haende=("faust", "offen"))
        sprecher(du, i, s)
        f = figur(A, "admiral", ad, K, "boese", 0.2, hoch=0.8, arm_l=(0.5, 0.9), arm_r=(0.5, 0.9))
        f.kopf_farbe("#a45cc4")
        fall = anteil(s, 0.95, 1.55)
        if 0 < fall < 1:
            B.update()
            ziel = B.welt(f.kopf).translation + Vector((0, 0, 0.42))
            von = p + Vector((-0.9, -0.35, 0.15))
            zeige(A["klecks"].g, True)
            q = von.lerp(ziel, fall)
            q.z = von.z + (ziel.z - von.z) * fall * fall
            A["klecks"].g.location = q
        if fall >= 1:
            f.hut.location.z = f.hut_z - 0.06 * math.exp(-(s - 1.55) * 6)

    elif i == 11:   # ---- Zeitung, der Rivale lacht darüber ----
        szenen(ALLE, ("Meer", "Hafen", "SchiffDu", "SchiffRiv", "Requisiten", "Menge", "Figuren"))
        Li.richtung(KAI)
        hafen_ruhe(A, t)
        meer.setze(t, (12, 40), 0.16)
        X = 3.0
        flug(K, (X + 0.9, -9.8, 1.45), (X, -5.4, 1.35), (X + 0.18, -7.72, 1.05), (X + 0.0, -5.5, 0.98), glatt(anteil(s, 0.1, 1.5)) * 0.84 + 0.16 * anteil(s, 1.1, d), 28, 28, 2.4)
        lacht = 0.5 + 0.5 * abs(math.sin(s * 11))
        riv = figur(A, "rivale", (X, -5.2, 0), K, "lachen", 0.0, hoch=-0.35, mund_offen=lacht, huepf=0.02 * abs(math.sin(s * 11)), kopf_neig=0.05 * math.sin(s * 5.5))
        zt = A["zeitung"].g
        zeige(zt, True)
        q = Vector((X, -5.2, 0.66))
        n = Vector((K.pos.x - q.x, K.pos.y - q.y, 0)).normalized()
        zt.location = q + n * 0.13
        zt.rotation_euler = (0.0, 0.012 * math.sin(s * 11), math.atan2(n.x, -n.y))
        zt.scale = (0.8, 0.8, 0.8)
        quer = Vector((n.y, -n.x, 0)) * -1
        greife2d(riv, -1, zt.location - quer * 0.41 + Vector((0, 0, 0.2)))
        greife2d(riv, 1, zt.location + quer * 0.41 + Vector((0, 0, 0.2)))
        riv.haende("faust", "faust")
        for (sp, el, ha) in riv.arme:
            sp.location.y = -40 * FG.EBENE
        menge(A, [(X - 3.4, -2.9, 0), (X + 3.2, -2.6, 0), (X + 4.8, -3.0, 0)], K, t, 0.8)

    elif i == 12:   # ---- Periskop: graues Schiff im grauen Dunst – weg ----
        szenen(ALLE, ("Meer", "SchiffRiv", "Zeichen", "Requisiten", "Figuren"))
        Li.richtung((0.45, 0.6, -0.66))
        himmel(Li, GRAU, sonne=0.25, welt=1.15, sonnenfarbe=(0.95, 0.97, 1.0), dunst="#aebbc2")
        meer.setze(t, (M0.x, M0.y - 60), 0.3, 0.9)
        W.front(W.M["grau_schiff"], 2)
        weg = glatt(anteil(s, w(6), w(8) + 0.1))
        S_riv.nebel_setzen(mischen(0.28, 1.0, weg), "#abb8bf")
        xs = M0.x - 26 + 9.0 * s
        S_riv.setze((xs, M0.y + 60, 0), 0.0, t, 0.6)
        such = (22 * math.sin((s - w(8)) * 5.0) if s > w(8) else 0.0) * (1 if s < d else 0)
        zx = mischen(M0.x - 60, xs, glatt(anteil(s, 0.0, 0.8))) + such
        C = Vector((M0.x - 6, M0.y - 215, W.WASSER + 1.9))
        K.setze(C, (zx, M0.y + 60, 5.0), 48)
        an(A["maske"])
        A["maske"].setze(K)

    elif i == 13:   # ---- Sonne bricht durch, das Schiff steht schwarz vor Gold und qualmt ----
        szenen(ALLE, ("Meer", "SchiffRiv", "Zeichen", "Requisiten", "Figuren"))
        auf = glatt(anteil(s, 0.15, 1.05))
        zur_sonne = Vector((-0.16, 1.0, mischen(-0.06, 0.2, auf)))
        Li.richtung(-Vector((-0.16, 1.0, 0.42)))
        himmel(Li, GRAU, GOLD, auf, sonne=mischen(0.25, 0.95, auf), welt=mischen(1.1, 0.62, auf), sonnenfarbe=(1.0, 0.8, 0.45), dunst=farbe_misch("#aebbc2", "#ffd98a", auf))
        meer.setze(t, (M0.x, M0.y + 10), 0.35, 0.9 * (1 - auf))
        S_riv.nebel_setzen(0.55 * (1 - auf), "#abb8bf")
        S_riv.setze((M0.x - 8 + 4.5 * s, M0.y + 45, 0), -0.32, t, 1.0)
        an(A["bug_riv"])
        A["bug_riv"].setze(t, 1.0, 0.35)
        for k, r in enumerate(A["rauch_d"]):
            an(r)
            r.setze(t, S_riv.punkt(S_riv.schlote[k]), (-5.5, 3.0, 0.0), steig=26.0, dauer=4.8, r0=1.7, r1=10.5, ab=a - 1.0 + 0.3 * k)
        flug(K, MW + Vector((10, -62, 2.4)), MW + Vector((-4, 45, 14)), MW + Vector((7, -74, 3.6)), MW + Vector((-5, 45, 21)), glatt(u), 22)
        an(A["scheibe"])
        A["scheibe"].setze(K, zur_sonne, 210)
        moewenschwarm(A, t, (M0.x + 12, M0.y - 20), 6, 9, 3)

    elif i == 14:   # ---- KLONK: Boxhandschuh trifft ----
        szenen(ALLE, ("Meer", "SchiffRiv", "Zeichen", "Requisiten", "Figuren"))
        Li.richtung((0.45, 0.6, -0.66))
        meer.setze(t, (M0.x, M0.y - 10), 0.3)
        t0 = w(0) + 0.02
        nach = max(0.0, s - t0)
        roll = 0.075 * math.sin(nach * 9.5) * math.exp(-nach * 2.6)
        S_riv.setze((M0.x + 0.6 * nach, M0.y, 0), 0.0, t, 0.5)
        S_riv.g.rotation_euler = (S_riv.g.rotation_euler[0] + roll, S_riv.g.rotation_euler[1], 0)
        xl = 15.0
        treff = Vector((M0.x + xl, M0.y + S_riv.wand(xl, 2.1, -1), W.WASSER + 1.0))
        an(A["torpedo"])
        vor = 9.0 * max(0.0, t0 - s)
        rueck = 1.6 * (1 - math.exp(-nach * 4.0))
        quetsch = 1.0 - 0.45 * math.exp(-nach * 9.0) if nach > 0 else 1.0
        tp = treff - Vector((0, 3.42 + vor + rueck * (nach > 0.06), 0.0))
        A["torpedo"].setze(tp, math.pi / 2, t, 0.05, quetsch=quetsch, stoss=0.0)
        an(A["spur"])
        A["spur"].setze(t, (tp.x, tp.y, W.WASSER + 0.3), math.pi / 2, 9.0)
        flug(K, treff + Vector((-6.6, -10.4, 2.5)), treff + Vector((0.35, 0.2, 2.75)), treff + Vector((-5.8, -9.9, 2.8)), treff + Vector((0.3, 0.3, 3.05)), glatt(u), 23)
        if nach > 0:
            an(A["wasser_t"])
            A["wasser_t"].setze(s, treff + Vector((0.2, -0.5, -0.9)), 3.4, 13.5, 1.75, t0=t0, gross=0.85, zug=(0.4, -0.6, 0), streck=1.4)
            gr = federn(s, t0, 0.22, 0.5) * (1 - glatt(anteil(s, 1.35, 1.6)))
            if gr > 0:
                an(A["knall"])
                stern = treff + Vector((-1.15, -2.0, 2.9))
                A["knall"].setze(K.pos.lerp(stern, 0.42), K, 1.55 * 0.42 * gr)          # nah an der Kamera, damit kein Tropfen davor fliegt
        xr = xl + 0.9
        deck = S_riv.punkt((xr, S_riv.wand(xr, 5.6, -1) + 0.8, S_riv.dh((xr + 36) / 72) - 0.55))
        nass = s > 0.75
        riv = figur(A, "rivale", deck, K, "schock" if not nass else "verlegen", -0.2, hoch=-0.45, gross=1.55, huepf=0.45 * max(0.0, math.sin(math.pi * anteil(s, t0, t0 + 0.45))),
                    arm_l=(2.5, 0.2) if not nass else (0.25, 0.2), arm_r=(2.5, 0.2) if not nass else (0.25, 0.2), haende=("offen", "offen"))
        riv.hut.location.z = 0.5 * max(0.0, math.sin(math.pi * anteil(s, t0 + 0.05, t0 + 0.6)))

    elif i == 15:   # ---- Jetzt du: das Zebra-Schiff rauscht heran, alle Periskope schnellen herum ----
        szenen(ALLE, ("Meer", "SchiffDu", "Requisiten", "Figuren"))
        Li.richtung((0.5, 0.55, -0.67))
        meer.setze(t, (M0.x, M0.y + 45), 0.3)
        W.front(W.M["muster"], 2)
        weg_ = 8.5 * s
        ri = -0.62
        S_du.setze((M0.x - 27 + weg_ * math.cos(ri), M0.y + 74 + weg_ * math.sin(ri), 0), ri, t, 1.0)
        an(A["bug_du"])
        A["bug_du"].setze(t, 1.3)
        an(A["rauch_h"])
        A["rauch_h"].setze(t, S_du.punkt(S_du.schlote[1]), (-9.0, 5.0, 0), steig=4.0, dauer=4.5, r0=1.0, r1=4.2)
        rum = glatt(anteil(s, w(5) - 0.12, w(5) + 0.1))
        for k, (x, y, s0, falsch) in enumerate(((0.75, 0.6, 0.15, 0.5), (-1.35, 2.6, 0.4, -0.9), (1.9, 6.4, 0.6, 0.2))):
            pe = A["peri"][k]
            an(pe)
            wx, wy = M0.x + x, M0.y + y
            zum = S_du.g.location - Vector((wx, wy, 0))
            soll = math.atan2(zum.x, -zum.y)
            soll = soll if soll > 0 else soll + 2 * math.pi
            pe.setze((wx, wy, W.WASSER), mischen(falsch + 0.5 * math.sin((s - s0) * 4), soll, rum), mischen(-0.5, 1.12, federn(s, s0, 0.4, 0.12)), t, meer.hoehe(wx, wy, t, 0.3))
        flug(K, MW + Vector((0.2, -4.6, 1.75)), MW + Vector((-0.2, 20, 5.5)), MW + Vector((0.4, -4.2, 1.6)), MW + Vector((0.6, 20, 4.8)), glatt(u), 22)
        bug = S_du.punkt((33.7, 0, S_du.dh((33.7 + 36) / 72) - 0.55))          # ganz vorn, vor dem Deckgeschütz
        figur(A, "du", bug, K, "lachen", 0.2, gross=1.5, arm_l=(2.3 + 0.35 * math.sin(s * 9), 0.3), arm_r=(2.3 - 0.35 * math.sin(s * 9), 0.3), haende=("offen", "offen"))
        moewenschwarm(A, t, (M0.x + 2, M0.y + 30), 6, 8.5, 5, flucht=(s - w(2), (0.9, -0.1, 0)))

    elif i == 16:   # ---- Im U-Boot: links! rechts! – dann der Blick durchs Rohr ----
        teil = w(4) + 0.12          # Schnitt vor „Nein, nach rechts“
        if s < teil:
            szenen(ALLE, ("UBInnen", "Figuren"))
            o = W.UBOOT_INNEN
            FG.figurlicht((1.0, 0.93, 0.82))
            Li.richtung((0.3, 0.5, -0.8))
            zeigt = glatt(anteil(s, w(3) - 0.25, w(3)))
            f = figur(A, "kapitaen", o + Vector((-0.12, 1.75, 0)), K, "schreien", mischen(0.6, -0.35, zeigt), gross=1.1, arm_r=(mischen(0.5, 2.35, zeigt), mischen(1.2, 0.0, zeigt)),
                      arm_l=(1.35, 0.4), haende=("faust", "zeigen"), neig=-0.06 * zeigt, huepf=0.04 * abs(math.sin(s * 10)))
            greife2d(f, 1, o + Vector((0.5, 1.75, 1.18)))
            sprecher(f, i, s)
            mr = B.welt(A["innen"].raeder[0]).translation
            m2 = figur(A, "matrose", o + Vector((-1.3, 6.8, 0)), K, "schock", 0.3, arm_l=(1.2, 0.9), arm_r=(1.5 + 0.5 * math.sin(s * 14), 0.8 + 0.4 * math.cos(s * 14)), huepf=0.04 * abs(math.sin(s * 14)))
            for k, r in enumerate(A["innen"].raeder):
                r.rotation_euler = (s * (6 if k % 2 else -7), 0, r.rotation_euler[2])
            flug(K, o + Vector((-0.55, -2.35, 1.62)), o + Vector((0.12, 2.1, 1.42)), o + Vector((-0.35, -1.75, 1.55)), o + Vector((0.08, 2.1, 1.38)), glatt(s / teil), 22)
        else:
            szenen(ALLE, ("Meer", "SchiffDu", "Zeichen", "Requisiten", "Figuren"))
            Li.richtung((0.45, 0.6, -0.66))
            r = s - teil
            meer.setze(t, (M0.x, M0.y - 40), 0.3)
            W.front(W.M["muster"], 2)
            S_du.setze((M0.x - 14 + 8.0 * r, M0.y + 30, 0), 0.10 * math.sin(r * 3.0), t, 0.8)
            an(A["bug_du"])
            A["bug_du"].setze(t, 1.2)
            hin = 19.0 * math.sin(max(0.0, r - 0.1) * 4.3)          # das Rohr schwenkt hin und her: rechts? links?
            K.setze((M0.x - 4, M0.y - 128, W.WASSER + 1.7), (M0.x - 9 + 8.0 * r + hin, M0.y + 30, 5.2), 42, roll=0.07 * math.sin(r * 4.3))
            an(A["maske"])
            A["maske"].setze(K)

    elif i == 17:   # ---- Von oben: wohin muss man zielen? ----
        szenen(ALLE, ("Meer", "SchiffDu", "Tiefe", "Zeichen", "Requisiten", "Figuren"))
        Li.richtung((0.5, 0.35, -0.8))
        meer.setze(t, (M0.x, M0.y), 0.22)
        W.front(W.M["muster"], 2)
        zz = W.WASSER + 1.0
        sx, sy = 7.0, -52.0 + 4.6 * s
        S_du.setze((M0.x + sx, M0.y + sy, 0), math.pi / 2, t, 0.4)
        an(A["bug_du"])
        A["bug_du"].setze(t, 1.0, 0.22)
        start, treff = Vector((M0.x - 46, M0.y - 44, zz)), Vector((M0.x + sx, M0.y + 43, zz))
        ri = (treff - start).normalized()
        ub = start - ri * 24
        A["uboot"].setze((ub.x, ub.y, W.WASSER - 1.1), math.atan2(ri.y, ri.x), t)
        zeige(A["uw"].g, False)
        zeige(A["blasen"].g, False)
        tp = start + ri * (8 + 5.6 * s)
        an(A["torpedo"])
        A["torpedo"].setze((tp.x, tp.y, W.WASSER + 0.7), math.atan2(ri.y, ri.x), t, gross=2.6)
        an(A["spur"])
        A["spur"].setze(t, (tp.x, tp.y, W.WASSER + 0.55), math.atan2(ri.y, ri.x), 30.0, 2.6, 0.22)
        Z = A["ziel"]
        zeige(Z.g, True)
        vor = tp + ri * 11.0
        Z.strecke(Z.bahn, (vor.x, vor.y, zz), tuple(treff - ri * 9.0), glatt(anteil(s, 0.25, 1.5)), versatz=s * 5.2, abstand=5.6)
        ge = federn(s, w(9) - 0.05, 0.45, 0.2)          # „das Schiff gleich“: dort, wo es gleich sein wird
        Z.geist.location, Z.geist.rotation_euler, Z.geist.scale = (treff.x, treff.y, zz - 0.2), (0, 0, math.pi / 2), (max(1e-4, ge),) * 3
        bugsp = Vector((M0.x + sx, M0.y + sy + 38, zz))
        Z.strecke(Z.kurs, tuple(bugsp), tuple(treff - Vector((0, 36, 0))), glatt(anteil(s, w(8), w(9) + 0.1)), versatz=0)
        kr = federn(s, w(7) - 0.05, 0.4, 0.35)
        Z.kreuz.location, Z.kreuz.scale = treff + Vector((0, 0, 0.4)), (max(1e-4, kr * 0.62),) * 3
        Z.kreuz.rotation_euler = (0, 0, 0.12 * math.sin(s * 3))
        je, gl = federn(s, w(4) - 0.1, 0.35, 0.3), federn(s, w(11) - 0.05, 0.35, 0.35)
        Z.jetzt.location, Z.jetzt.scale = (M0.x + sx + 28, M0.y + sy, zz + 0.5), (max(1e-4, je),) * 3
        Z.gleich.location, Z.gleich.scale = (treff.x + 30, treff.y, zz + 0.5), (max(1e-4, gl),) * 3
        h = mischen(176, 160, glatt(u))
        K.setze(M0 + Vector((5, -2 - 0.08 * h, h)), M0 + Vector((5, 2, 0)), 20, None)

    elif i == 18:   # ---- Daneben: Torpedo saust hinter dem Heck vorbei und landet am Strand ----
        teil = w(6) - 0.42
        if s < teil:
            szenen(ALLE, ("Meer", "SchiffDu", "Requisiten", "Figuren"))
            Li.richtung((0.45, 0.6, -0.66))
            meer.setze(t, (M0.x, M0.y), 0.3)
            W.front(W.M["muster"], 2)
            v = s / teil
            S_du.setze((M0.x + 21 + 16 * s, M0.y + 26, 0), 0.0, t, 0.9)
            an(A["bug_du"])
            A["bug_du"].setze(t, 1.3)
            q = Vector((M0.x - 2.0, M0.y - 4 + 23 * s, W.WASSER + 0.5))
            an(A["torpedo"])
            A["torpedo"].setze(q, math.pi / 2, t, 0.04)
            an(A["spur"])
            A["spur"].setze(t, (q.x, q.y, W.WASSER + 0.3), math.pi / 2, 11.0)
            K.setze(q + Vector((-3.4, -8.6, 2.9)), q + Vector((2.6, 7.0, 2.1)), 21)
            du = figur(A, "du", S_du.punkt((-28.4, -2.6, S_du.dh(7.6 / 72) - 0.7)), K, "lachen", -0.4, gross=1.35, arm_l=(2.2, 0.3), arm_r=(2.2 + 0.4 * math.sin(s * 12), 0.3), haende=("offen", "offen"))
        else:
            szenen(ALLE, ("Meer", "Strand", "SchiffDu", "Requisiten", "Figuren"))
            r = s - teil
            o, st = W.STRAND, A["strand"]
            Li.richtung((-0.5, -0.5, -0.72))
            meer.setze(t, (o.x, o.y - 60), 0.22)
            W.front(W.M["muster"], 2)
            S_du.setze((o.x + 34 - 9 * r, o.y - 165, 0), math.pi, t, 0.9)          # dein Schiff fährt hinten unversehrt weiter
            an(A["bug_du"])
            A["bug_du"].setze(t, 1.2, 0.22)
            y = mischen(-15.0, 0.2, 1 - (1 - klemme(r / 0.7)) ** 3)
            stoss = max(0.0, math.sin(math.pi * anteil(r, 0.68, 0.98)))
            an(A["torpedo"])
            A["torpedo"].setze(o + Vector((2.7, y, st.h(2.7, y) + 0.44)), math.pi / 2 - 0.06, t * (1 if r < 0.7 else 0), 0.105, stoss=0.55 * stoss)
            an(A["wasser_t"])
            A["wasser_t"].setze(r, o + Vector((2.7, -5.6, W.WASSER)), 3.4, 7.5, 1.1, t0=0.05, gross=0.7, zug=(0, 2.0, 0), streck=1.4)
            an(A["sand_t"])                                                   # im trockenen Sand spritzt Sand, kein Wasser
            A["sand_t"].setze(r, o + Vector((2.7, -1.2, st.h(2.7, -1.2) + 0.05)), 2.4, 4.6, 0.8, t0=0.30, gross=0.8, zug=(0, 1.6, 0), streck=1.0)
            st.stuhl.location = (2.7, 5.0 + 0.35 * glatt(anteil(r, 0.74, 0.95)), st.h(2.7, 5.2))
            flug(K, o + Vector((0.2, 11.6, st.h(0, 11) + 2.0)), o + Vector((2.35, 0.0, st.h(2, 2) + 1.15)), o + Vector((0.5, 10.9, st.h(0, 11) + 1.9)), o + Vector((2.3, 0.0, st.h(2, 2) + 1.2)), glatt(r / (d - teil)), 22)
            schreck = r > 0.3
            figur(A, "malerin2", o + Vector((1.05, 5.3, st.h(1.05, 5.3) + 0.02)), K, "schock" if schreck else "froh", -0.2, huepf=0.28 * max(0.0, math.sin(math.pi * anteil(r, 0.35, 0.75))),
                  arm_l=(2.3, 0.4) if schreck else (0.4, 1.4), arm_r=(2.3, 0.4) if schreck else (0.4, 1.4), haende=("offen", "offen"))

    elif i in (19, 20, 21):   # ---- Atelier: der König am Periskop ----
        o, at = W.ATELIER, A["atelier"]
        szenen(ALLE, ("Atelier", "Figuren"))
        Li.richtung((0.3, 0.5, -0.8))
        FG.figurlicht((1.0, 0.97, 0.92))
        kurs, tipp = math.radians(112.5), math.radians(191.25)          # Ostsüdost / Süd zu West, im Uhrzeigersinn von Nord
        at.dreh.rotation_euler = (0, 0, math.pi / 2 - kurs)
        at.pfeile["echt"].rotation_euler = (0, 0, -kurs)
        at.pfeile["tipp"].rotation_euler = (0, 0, -tipp)
        zeige(at.pfeile["echt"], False)
        zeige(at.pfeile["tipp"], False)
        zeige(at.lampe, not (i == 21 and s >= w(1) - 0.06))          # beim Blick von oben hinge sie im Bild
        zeige(at.peri, not (i == 21 and s >= w(1) - 0.06))           # … und das Fernrohr ragte als dunkler Fleck von unten herein
        steh = o + Vector((-0.2, -1.62, 0))
        if i == 19:
            flug(K, o + Vector((4.3, -4.7, 2.2)), o + Vector((0.4, -0.7, 1.4)), o + Vector((2.45, -4.45, 1.7)), o + Vector((0.12, -1.1, 1.4)), glatt(u), 18.5, 21)
            seh = glatt(anteil(s, w(3) - 0.2, w(3) + 0.1))
            f = figur(A, "koenig", steh, K, "froh" if s < w(3) else "neutral", mischen(-0.1, 0.8, seh), gross=1.1, neig=0.07 * seh, arm_l=(1.1, 0.75), arm_r=(0.4, 1.7), haende=("faust", "faust"))
            greife2d(f, 1, o + Vector((0.02, -1.1, 1.18)))
            figur(A, "malerin1", o + Vector((-2.75, 3.3, 0)), K, "froh", -0.5, arm_r=(1.1, 0.9 + 0.35 * math.sin(s * 6)), haende=("faust", "faust"))
            figur(A, "malerin2", o + Vector((2.6, 3.4, 0)), K, "neutral", -0.4, arm_r=(1.1, 1.4 + 0.3 * math.sin(s * 7)))
        elif i == 20:
            flug(K, o + Vector((2.2, -4.2, 1.65)), o + Vector((-0.2, -1.1, 1.42)), o + Vector((1.5, -4.2, 1.55)), o + Vector((-0.3, -1.4, 1.42)), glatt(u), 26, 26, 2.4)
            stolz = glatt(anteil(s, w(3) - 0.35, w(3) - 0.05))
            f = figur(A, "koenig", steh, K, "reden" if stolz < 0.5 else "lachen", mischen(0.75, 0.05, stolz), gross=1.1, neig=0.07 * (1 - stolz), arm_r=(mischen(0.4, 2.35, stolz), mischen(1.5, 0.25, stolz)),
                      haende=("faust", "zeigen"), huepf=0.03 * abs(math.sin(s * 8)) * stolz)
            greife2d(f, 1, o + Vector((0.02, -1.1, 1.18)))
            sprecher(f, i, s)
            figur(A, "malerin2", o + Vector((2.6, 3.4, 0)), K, "neutral", -0.4)
        else:
            teil = w(1) - 0.06
            if s < teil:
                f = figur(A, "koenig", steh, K, "schock", 0.1, gross=1.1, arm_l=(0.5, 0.6), arm_r=(0.5, 0.6))
                rutsch = glatt(anteil(s, 0.12, 0.4))
                f.hut.location.z = -0.16 * rutsch
                f.hut.rotation_euler = (0, 0.3 * rutsch, 0)
                K.setze(o + Vector((0.95, -3.55, 1.5)), o + Vector((-0.15, -1.5, 1.42)), 32, 2.2)
            else:
                m = o + at.mitte
                r = (s - teil) / (d - teil)
                zeige(at.pfeile["tipp"], True)
                zeige(at.pfeile["echt"], True)
                at.pfeile["echt"].scale = (max(1e-3, federn(s, teil + 0.12, 0.35, 0.3)),) * 3
                flug(K, m + Vector((0.3, -3.0, 2.6)), m + Vector((0, 0.0, 0)), m + Vector((0.0, -1.5, 4.2)), m + Vector((0, 0.05, 0)), glatt(r), 20)

    elif i == 22:   # ---- Geleitzug: über viertausend Schiffe, jedes anders ----
        szenen(ALLE, ("Meer", "Geleit", "Requisiten", "Figuren"))
        Li.richtung((0.5, 0.55, -0.67))
        meer.setze(t, (M0.x + 10, M0.y + 60), 0.35)
        for (e, x, y, ph) in A["geleit"]:
            e.location = (M0.x + x + 6.0 * s, M0.y + y, W.WASSER - 0.35 + 0.15 * math.sin(t * 0.9 + ph))
            e.rotation_euler = (0.008 * math.sin(t * 0.8 + ph), 0.0012 * math.sin(t * 0.6 + ph), 0.0)
        flug(K, M0 + Vector((38, -52, 9)), M0 + Vector((6, 6, 4)), M0 + Vector((-44, -168, 96)), M0 + Vector((22, 120, 0)), glatt(anteil(s, 0.0, 3.0)) * 0.93 + 0.07 * u, 24, 21)
        moewenschwarm(A, t, (M0.x + 20, M0.y - 26), 7, 11, 5)

    else:   # ---- Schluss: Schulterzucken, Rabatt – und der Rivale malt heimlich nach ----
        szenen(ALLE, ("Meer", "Hafen", "SchiffRiv", "SchiffDu", "Requisiten", "Figuren"))
        Li.richtung(KAI)
        hafen_ruhe(A, t)
        S_riv.anstrich(W.M["muster_riv"])
        W.front(W.M["muster_riv"], 0.0)
        meer.setze(t, (-85, 40), 0.16)
        X = -80.6
        xl = X + 2.1 - W.SCHIFF_RIV[0] + 0.2 * s
        p = brett_an(A, "brett2", S_riv, xl, 2.55, -1, t)
        W.front(W.M["muster_riv"], (xl + 1.05 + W.SCHIFF_L / 2) / W.SCHIFF_L)
        erwischt = s > w(12) + 0.8
        fo = wo("folg")                                  # „Und jetzt folg mir“: da ist die Kamera schon beim Rivalen
        ge = FILM.wort(i, wort_stelle(i, "grau"), ende=True) + 0.12          # gedrückt wird erst nach dem Satz
        e = glatt(anteil(s, w(12) + 0.35, fo + 0.2))
        nach = anteil(s, fo - 0.2, d)                    # danach leise weiterfahren, nie stehen bleiben
        lang = glatt(anteil(s, 0.0, 3.3))
        flug(K, (mischen(X + 1.7, X + 0.45, lang), mischen(-12.6, -11.5, lang), mischen(1.35, 1.8, lang)), (X + 0.12, -4.0, 2.0), p + Vector((-1.2 + 0.5 * nach, -4.35 + 0.55 * nach, 0.8)), p + Vector((-0.05, 0, 1.15 + 0.1 * nach)), e, 23, 26)
        rabatt = federn(s, w(10) - 0.05, 0.4, 0.3)
        froh = s > w(10)
        zuck = glatt(anteil(s, w(3) - 0.1, w(3) + 0.25)) * (1 - glatt(anteil(s, w(8) - 0.1, w(8) + 0.2)))
        f = figur(A, "admiral", (X - 0.75, -5.6, 0), K, "lachen" if froh else "neutral", 0.35, arm_l=(mischen(0.3, 0.95, zuck), mischen(0.4, 1.35, zuck)), arm_r=(mischen(0.3, 0.95, zuck), mischen(0.4, 1.35, zuck)) if not froh else (0.9, 1.7),
                  haende=("offen", "daumen" if froh else "offen"), huepf=0.05 * zuck + (0.04 * abs(math.sin(s * 7)) if froh else 0), kopf_neig=0.09 * zuck)
        f.muster_muetze(True)
        figur(A, "du", (X + 0.66, -5.6, 0), K, "lachen" if froh else "verschmitzt", -0.35, arm_l=(mischen(0.3, 0.95, zuck), mischen(0.4, 1.35, zuck)) if not froh else (0.9, 1.7), arm_r=(mischen(0.3, 0.95, zuck), mischen(0.4, 1.35, zuck)),
              haende=("daumen" if froh else "offen", "offen"), huepf=0.05 * zuck + (0.04 * abs(math.cos(s * 7)) if froh else 0), kopf_neig=-0.09 * zuck)
        if rabatt > 0:
            an(A["rabatt"])
            A["rabatt"].g.location = (X - 0.74, -4.7, 0.34 * rabatt)          # ploppt aus dem Stand auf (nicht durch das Pflaster)
            A["rabatt"].g.scale = (max(1e-3, 0.9 * rabatt),) * 3
            A["rabatt"].g.rotation_euler = (0, 0, 0.12)
        schw = 0.0 if erwischt else math.sin(s * 5.2)
        kon = bordwand(S_riv, xl + 0.95, 2.55 + 2.75 + 1.05 + 0.4 * schw, -1, 0.1)
        riv = figur(A, "rivale", p + Vector((-0.25, 0, 0)), K, "froh" if s > ge + 0.06 else "verlegen" if erwischt else "neutral", -0.3 if erwischt else 0.55, arm_r=(0.35, 0.5) if not erwischt else (2.2, 1.9), haende=("faust", "faust" if not erwischt else "offen"))
        haelt_roller(A, riv, 1, kon, p + Vector((0.3, 0, 1.15 + 0.2 * schw)), 1, "roller2")
        FG.knopf_setzen(zeige, A["folg"], s, fo - 0.05, ge, p + Vector((-0.12, -0.5, 2.38)), K.pos, 0.6)


def titelbild(A):
    """Titelbild (Cover) wie bei Folge 1: lila Admiral gegen dich, dahinter das Zebra-Schiff. Schrift kommt mit baugeschichten/titelbild.py."""
    K, t = A["kam"], 33.0
    zustand(A, FILM.einst[9][0] + 0.1)          # Kai, Schiff bemalt
    figuren_aus(A)
    requisiten_aus(A)
    A["licht"].richtung((0.3, 0.62, -0.62))
    X, Y = 5.7, -15.0          # hier liegen hinter euch die schwarz-weißen Streifen, darüber die orange Brücke
    K.setze((X + 0.12, Y - 3.6, 0.8), (X + 0.04, Y + 0.6, 1.8), 21.5, 4.0, 3.5)
    f = figur(A, "admiral", (X - 0.47, Y - 0.02, 0), K, "schreien", 0.3, mund_offen=1.0, arm_l=(2.75, 0.1), arm_r=(0.12, 0.2), haende=("faust", "faust"))
    f.kopf_farbe("#a45cc4")
    f.hut.location.z = f.hut_z + 0.13
    f.hut.rotation_euler = (0, -0.16, 0)
    du = figur(A, "du", (X + 0.5, Y + 0.08, 0), K, "verschmitzt", -0.5, arm_l=(0.5, 1.75), arm_r=(0.6, 1.6), haende=("faust", "faust"))
    h = hand_welt(du, 1)
    an(A["roller"])
    for o, da in A["roller"].setze(h + (K.pos - h).normalized() * 0.04, h + Vector((0.0, 0.0, 0.8)), 3):          # Rolle über den Haaren, damit der Bügel zu sehen ist
        SOLL[o] = not da
    for o in A["hafen"].g.children:          # Wimpel würden als bunte Ecken hinter den Köpfen hervorschauen
        if o.name.startswith("Wimpel"):
            SOLL[o] = True


def hindernisse(A):
    """Schrift und Zeichen im Bild, die kein Untertitel verdecken darf."""
    h = [o for o in A["zeitung"].g.children if o.type == 'FONT']          # nur die Schlagzeile, nicht das Bild darunter
    h += [o for o in A["rabatt"].g.children if "Rand" in o.name]          # nur die Tafel, nicht der Pfahl
    h += [A["knall"].g, A["ziel"].jetzt, A["ziel"].gleich]
    if not bpy.data.collections["Hafen"].hide_render:
        h += [o for o in A["hafen"].schild.children if "Tafel" in o.name]
    at = A["atelier"]
    if not bpy.data.collections["Atelier"].hide_render and any(not o.hide_render for o in at.pfeile["echt"].children):
        h += [o for o in at.g.children if o.name.startswith("AMeerP")]          # Blick von oben: der ganze Drehteller bleibt frei
    return h


FILM = B.Film("zebraschiff", EINST_PLAN, "folge02-zebraschiff", bauen, zustand, hindernisse, titelbild, stimme_ordner="stimme4", stimme_datei="zebra4_stimme.json")

# Für rahmen_pruefen.py (gleiche Namen wie in film_museum.py)
EINST, DAUER, DAUER_NEU = FILM.einst, FILM.dauer, FILM.dauer
einst_index = FILM.index

if __name__ == "__main__":
    FILM.main()
