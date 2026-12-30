"""Stimme für Baugeschichten-Folgen (Gemini, nie bearbeitet – Issue #41).

Jonathan 29.12.: „die Stimmen sollen auch ähnlich klingen wie das davor“ (Vorbild-Erzähler, gemessen in vorbilder.md:
ca. 151 Hz, 14–16 HT, schnell). Hörprobe 29.12. (nur Text gemessen, Stilanweisung abgeschnitten):
  Sadaltager 147 Hz / 15,6 HT / 163 W/min · Fenrir 138 / 12,3 / 183 · Iapetus 130 / 14,9 / 154 · Sadachbia 124 / 16,7 / 176
  · Zubenelgenubi 120 / 16,8 / 162  →  Erzähler **Sadaltager** (Tonhöhe und Melodie am nächsten), Anweisung „sehr zügig“.
Du selbst sprichst mit der Erzählerstimme (wie in allen Serien), Chef und Rivale haben eigene Figurenstimmen.

Aufruf (aus dem Repo-Wurzelordner):
    python3 baugeschichten/stimme.py museum            # → baugeschichten/folge01-museum/stimme/zeile_NN.flac + stimme.json
Die Zeilen kommen aus EINST in baugeschichten/blender/film_<name>.py; Sprecher stehen unten in SPRECHER.
Danach: Einstellungen an die Stimme anpassen (stimme.json → zeiten), Untertitel wortgenau (Wortzeiten in stimme.json).
"""
from __future__ import annotations
import ast, json, os, re, sys
from pathlib import Path
import numpy as np

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL))

ERZAEHLER = os.environ.get("BAU_ERZAEHLER", "Sadaltager")
ERZ_STIL = ("Lies den folgenden deutschen Text als witziger, lässiger Erzähler eines animierten Erklärvideos auf TikTok: "
            "warme, natürliche Männerstimme um die dreißig, sehr zügig und locker, Sätze ohne lange Pausen aneinander, "
            "trockener Humor, lebendige Sprachmelodie, Schlüsselwörter deutlich betont, nur vor Pointen ganz kurz innehalten, "
            "natürlich und nicht vorgelesen")
FIGUREN = {
    "chef": ("Gacrux", "ein empörter Bauunternehmer um die sechzig: tiefe, etwas raue Stimme, laut und fassungslos, "
                       "komisch empört, aber natürlich, nicht vorgelesen"),
    "rivale": ("Rasalgethi", "ein eingebildeter, eleganter Architekt um die vierzig: spöttisch, laut lachend über die Konkurrenz, "
                             "sehr von sich überzeugt, leicht näselnd, natürlich, nicht vorgelesen, nicht übertrieben böse"),
}
# Folge 2 (Jonathan 30.12.: „aber auch anderen Stimmen“): jede Folge bekommt einen neuen Erzähler und neue Figurenstimmen.
# Hörprobe 30.12. mit dem Text der Folge: Algieba 103 Hz / 15,1 HT / 159 W/min (tief, lebendig, klar anders als Sadaltager) · Fenrir 138 / 13,0 / 154
# · Puck 169 / 12,4 / 169 (zu nah an der alten Kinderstimme).
MIL_STIL = ("Lies den folgenden deutschen Text als Erzähler einer schnellen, witzigen Geschichte auf TikTok: tiefe, wache Männerstimme, "
            "sehr zügig, trocken-frech, mit viel Melodie, Sätze ohne lange Pausen aneinander, Schlüsselwörter deutlich betont, "
            "nur vor Pointen ganz kurz innehalten, natürlich und nicht vorgelesen")
FIGUREN.update({
    "admiral": ("Alnilam", "ein strenger, kugelrunder Admiral um die sechzig: kräftige Kommandostimme, völlig fassungslos und empört, "
                           "komisch laut, aber natürlich, nicht vorgelesen"),
    "graumaler": ("Umbriel", "ein eitler, vornehmer Maler um die vierzig: stolz, langsam genießend, sehr von sich überzeugt, "
                             "ein bisschen geheimnisvoll, natürlich, nicht vorgelesen"),
    "kapitaen": ("Fenrir", "ein hektischer U-Boot-Kapitän um die vierzig am Periskop: erst sicher, dann immer verwirrter und schneller, "
                           "völlig durcheinander, komisch verzweifelt, natürlich, nicht vorgelesen"),
    "koenig": ("Iapetus", "ein würdevoller, freundlicher König um die fünfzig: ruhig, sehr sicher, leicht belehrend, natürlich, nicht vorgelesen"),
})
# Folge → Datei mit EINST, Ausgabeordner, Sprecher je Einstellung (Index → Figur; sonst Erzähler), Erzähler, Stil
FOLGEN = {
    "museum": ("baugeschichten/blender/film_museum.py", "baugeschichten/folge01-museum/stimme", {7: "chef", 10: "rivale"}, ERZAEHLER, ERZ_STIL),
    "zebraschiff": ("baugeschichten/blender/film_zebraschiff.py", "baugeschichten/folge02-zebraschiff/stimme",
                    {6: "graumaler", 9: "admiral", 16: "kapitaen", 20: "koenig"}, os.environ.get("BAU_ERZAEHLER", "Algieba"), MIL_STIL),
}


def einst_laden(pfad):
    """EINST aus der Film-Datei lesen, ohne Blender zu laden."""
    baum = ast.parse(open(WURZEL / pfad).read())
    for k in baum.body:
        if isinstance(k, ast.Assign) and getattr(k.targets[0], "id", "") == "EINST":
            return ast.literal_eval(k.value)
    raise RuntimeError("EINST nicht gefunden")


def sprechtext(txt):
    t = txt.replace("**", "")
    return " ".join(t.split())


def erzeugen(folge):
    from ton import gemini as G, audio as A
    import soundfile as sf
    G.stimm_kette = lambda y: y                          # #41: keine Rundfunk-Kette
    G._rauschtor = lambda y, **k: y.astype(np.float32)   # #41: kein Rauschtor
    G.TONHOEHE_PRUEFEN = False                           # nur Auswahl, nie angleichen
    G.MAX_PAUSE = 0.35
    film, ordner, sprecher, erzaehler, erz_stil = FOLGEN[folge]
    if os.environ.get("GEMINI_NUR"):   # z. B. GEMINI_NUR=7,6,5: nur diese freien Schlüssel, damit der Tageslauf sein Kontingent behält
        G.SCHLUESSEL = [os.environ["GEMINI_API_KEY_" + n] for n in os.environ["GEMINI_NUR"].split(",")]
        G._aktiv = 0
    einst = einst_laden(film)
    aus = WURZEL / ordner
    aus.mkdir(parents=True, exist_ok=True)
    zeilen = [sprechtext(t) for (_, _, t) in einst]
    ergebnis = [None] * len(zeilen)
    # Erzählerzeilen in Blöcken zu höchstens 7 Zeilen (eine Anfrage je Block)
    erz = [i for i in range(len(zeilen)) if i not in sprecher]
    bloecke = [erz[k:k + 7] for k in range(0, len(erz), 7)]
    for blk in bloecke:
        G.STIL = ("Lies den folgenden deutschen Text als " + erz_stil[len("Lies den folgenden deutschen Text als "):]
                  + G.NORMAL + ", nach jeder Zeile eine kurze Pause. Nur den Text sprechen:\n\n")
        gs = G.sprechen([zeilen[i] for i in blk], [0] * len(blk), stimme=erzaehler, anfragen=1)
        for i, g in zip(blk, gs):
            ergebnis[i] = (erzaehler, g)
    for i, wer in sprecher.items():
        name, beschr = FIGUREN[wer]
        G.figur_setzen(beschr)
        g = G.sprechen([zeilen[i]], [0], stimme=name, anfragen=1)[0]
        ergebnis[i] = (name, g)
    info = []
    for i, (name, g) in enumerate(ergebnis):
        datei = aus / ("zeile_%02d.flac" % (i + 1))
        sf.write(str(datei), g.audio, A.SR, subtype="PCM_24")
        dauer = len(g.audio) / A.SR
        info.append({"einstellung": i + 1, "stimme": name, "text": zeilen[i], "datei": datei.name, "dauer": round(dauer, 3),
                     "woerter": [[round(a, 3), round(b, 3), w] for (a, b, w, *_r) in g.woerter]})
        print("%2d %-12s %5.2f s  %s" % (i + 1, name, dauer, zeilen[i]), flush=True)
    json.dump({"folge": folge, "erzaehler": erzaehler, "zeilen": info}, open(aus / "stimme.json", "w"), ensure_ascii=False, indent=1)
    return info


if __name__ == "__main__":
    erzeugen(sys.argv[1] if len(sys.argv) > 1 else "museum")
