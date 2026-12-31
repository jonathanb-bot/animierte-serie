"""Takt einer Baugeschichten-Folge nach der fertigen Stimme (ohne Blender nutzbar: Film, Untertitel, Tonspur).

Die Animation ist in EINST (geplante Zeiten) gebaut. Sobald die Stimme da ist (stimme.json aus baugeschichten/stimme.py),
bekommt jede Einstellung die Länge ihrer gesprochenen Zeile (+ Vorlauf + Lücke, mindestens MIN_EINST) und ihre Animation
wird linear auf die neue Länge gestreckt (t_alt). Die Stimme selbst bleibt unverändert (#41) – nur das Bild passt sich an.
"""
import json
import os

VORLAUF = 0.06      # s vom Schnitt bis zum ersten Laut
LUECKE = 0.20       # s nach dem letzten Laut bis zum nächsten Schnitt
MIN_EINST = 2.0     # kürzeste Einstellung (Format: Kamera alle 2–4 s)
ENDE_HALTEN = 1.2   # letzte Einstellung steht nach dem letzten Wort noch so lange
# Untertitel (Angleichung Runde 6, 31.12.): im Vorbild meist 1–2 Wörter je Einblendung („He sawed“, „so deep“, „bottom.“),
# bei uns bis 3 („Museum baust und“; Jury: „Textblöcke zu lang“). Neue Folgen: höchstens 2 Wörter und zusammen höchstens 13 Zeichen.
# Fertige Folgen setzen UT_WOERTER=3 (alte Regel: 3 Wörter, 2 Wörter bis 16 Zeichen).
WOERTER = int(os.environ.get("UT_WOERTER", "2"))


def stimme_laden(hier, folge_ordner, unter="stimme", datei="stimme.json"):
    """stimme.json neben dem Skript (iMac) oder im Repo unter baugeschichten/<folge_ordner>/stimme/."""
    if os.environ.get("OHNE_STIMME"):
        return None
    for p in (os.path.join(hier, datei), os.path.join(hier, "..", folge_ordner, unter, "stimme.json")):
        if os.path.exists(p):
            with open(p) as f:
                return json.load(f)
    return None


def schnitte(einst, stimme):
    """[(start, ende, zeilenstart)] je Einstellung im fertigen Video."""
    if not stimme:
        return [(a, b, a + 0.12) for (a, b, _) in einst]
    zeilen = stimme["zeilen"]
    assert len(zeilen) == len(einst), "stimme.json passt nicht zu EINST"
    if stimme.get("durchgehend"):       # am Stück gesprochen (ausrichten.py): Schnitt genau vor dem ersten Wort jeder Zeile
        ende = stimme["dauer"] + stimme.get("nachlauf", ENDE_HALTEN)
        an = [0.0] + [round(z["start"] - VORLAUF, 4) for z in zeilen[1:]] + [round(ende, 4)]
        return [(an[k], an[k + 1], z["start"]) for k, z in enumerate(zeilen)]
    out, t = [], 0.0
    for k, z in enumerate(zeilen):
        d = VORLAUF + z["dauer"] + (ENDE_HALTEN if k == len(zeilen) - 1 else LUECKE)
        d = max(MIN_EINST, d)
        out.append((round(t, 4), round(t + d, 4), round(t + VORLAUF, 4)))
        t += d
    return out


def t_wort(k, wort, einst, stimme, sch, n=1, ende=False):
    """Zeit im Animationsplan, in der in Zeile k (ab 1) das Wort beginnt – damit ein Bildereignis genau auf dem Wort liegt.
    Ohne Stimme: gleichmäßig nach der Stelle im Satz geschätzt."""
    a0, b0, txt = einst[k - 1]
    if not stimme:
        ws = txt.replace("**", "").split()
        i = next(i for i, w in enumerate(ws) if w.lower().strip("„“").startswith(wort.lower()))
        return a0 + (b0 - a0) * (i + (1 if ende else 0)) / len(ws)
    a, b, zs = sch[k - 1]
    for (w0, w1, w) in stimme["zeilen"][k - 1]["woerter"]:
        if w.lower().strip("„“").startswith(wort.lower()):
            n -= 1
            if n == 0:
                return a0 + klemme01((zs + (w1 if ende else w0) - a) / (b - a)) * (b0 - a0)
    raise KeyError("%s nicht in Zeile %d" % (wort, k))


def klemme01(u):
    return max(0.0, min(0.9999, u))


def t_alt(t, einst, sch):
    """Zeit im fertigen Video → Zeit im Animationsplan EINST (jede Einstellung linear gestreckt)."""
    for k, (a, b, _) in enumerate(sch):
        if t < b or k == len(sch) - 1:
            a0, b0, _ = einst[k]
            u = (t - a) / (b - a)
            return a0 + min(max(u, 0.0), 0.9999) * (b0 - a0)
    return einst[-1][1] - 0.001


def untertitel(einst, stimme, sch):
    """Untertitel-Stücke (1–3 Wörter) mit Zeiten im fertigen Video: [(start, ende, [(wort, gelb)])].
    Mit Stimme wortgenau aus den Wortzeiten, sonst nach Zeichen verteilt (geplant)."""
    out = []
    for k, (a, b, txt) in enumerate(einst):
        woerter = []
        gelb = False
        for tok in txt.split():
            g0 = tok.startswith("**") or tok.startswith("„**")
            w = tok.replace("**", "")
            woerter.append([w, gelb or g0])
            if "**" in tok:
                n = tok.count("**")
                if g0 and n == 1:
                    gelb = True
                elif not g0 and n == 1:
                    gelb = False
                    woerter[-1][1] = True
        stuecke, cur, idx, cur_i = [], [], [], []
        for j, (w, g) in enumerate(woerter):
            cur.append((w, g))
            cur_i.append(j)
            ende = w[-1] in ".,!?:“" or w.endswith("?!“")
            grenze = 16 if WOERTER >= 3 else 13
            if len(cur) >= WOERTER or ende or (len(cur) == 2 and len(cur[0][0]) + len(w) > grenze):
                stuecke.append(cur)
                idx.append(cur_i)
                cur, cur_i = [], []
        if cur:
            stuecke.append(cur)
            idx.append(cur_i)
        sa, sb, zs = sch[k]
        if stimme:
            wz = stimme["zeilen"][k]["woerter"]
            if len(wz) != len(woerter):
                raise RuntimeError("Einstellung %d: %d Wörter im Text, %d mit Zeiten" % (k + 1, len(woerter), len(wz)))
            starts = [max(sa, zs + wz[ii[0]][0] - 0.04) for ii in idx]
            for m, (st, ii) in enumerate(zip(stuecke, idx)):
                ende = starts[m + 1] if m + 1 < len(starts) else min(sb - 0.02, zs + wz[ii[-1]][1] + 0.35)
                out.append((round(starts[m], 3), round(ende, 3), st))
        else:
            a2, b2 = sa + 0.12, sb - 0.15
            gew = [max(5, sum(len(w) for w, _ in st)) for st in stuecke]
            s = sum(gew)
            t = a2
            for st, gg in zip(stuecke, gew):
                d = (b2 - a2) * gg / s
                out.append((round(t, 3), round(t + d, 3), st))
                t += d
    return out
