"""Auftrag für den iMac schreiben: Probebilder oder ganze Videos, alle Folgen im selben Ordner „modelle“.
    python3 baugeschichten/imac/auftrag_modell.py <id> probe bmw=1,30,60 elphi=5,9        einzelne Bilder klein hochladen
    python3 baugeschichten/imac/auftrag_modell.py <id> film bmw elphi                     alles rendern, Video hochladen
    python3 baugeschichten/imac/auftrag_modell.py <id> film museum=1-2111                 nur dieser Bereich neu, dann das Video neu zusammensetzen
    python3 baugeschichten/imac/auftrag_modell.py <id> film bmw=600,601,602               nur diese Bilder neu, dann das Video neu zusammensetzen
    python3 baugeschichten/imac/auftrag_modell.py <id> bilder museum=1-2111               nur rendern, noch kein Video
Mehrere Arten in einem Auftrag: mit „+“ trennen, z. B.  <id> film bmw=600-640 + probe museum=1,30
Figuren-Folgen (museum, zebra) bekommen ihre Untertitel auf dem iMac, Modellvideos (bmw, elphi) erst durch schrift.py."""
import json, os, shutil, sys
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(H)
# Kürzel: (Folgen-Ordner, Skript, Stimmen-Ordner, Stimmen-Datei auf dem iMac, Figuren-Folge?)
F = {"bmw": ("folge05-bmw", "film_bmw.py", "stimme", "bmw_stimme.json", False),
     "elphi": ("folge04-elbphilharmonie", "film_elphi.py", "stimme", "elphi_stimme.json", False),
     "museum": ("folge01-museum", "film_museum.py", "stimme3", "museum3_stimme.json", True),
     "zebra": ("folge02-zebraschiff", "film_zebraschiff.py", "stimme4", "zebra4_stimme.json", True)}
DATEIEN = ["block/blender/schiene/werkzeug.py"] + ["baugeschichten/blender/%s.py" % n for n in ("modellwelt", "buehne", "takt", "figuren2d", "welt_paris", "welt_meer")]
for n, (o, skript, st, z, _) in F.items():
    DATEIEN.append("baugeschichten/blender/" + skript)
    shutil.copy(os.path.join(B, o, st, "stimme.json"), os.path.join(H, z))
    DATEIEN += ["baugeschichten/imac/" + z]
    if os.path.isdir(os.path.join(B, o, "bilder")):
        DATEIEN += ["baugeschichten/%s/bilder/%s" % (o, x) for x in sorted(os.listdir(os.path.join(B, o, "bilder")))]


def ende(n):
    d = json.load(open(os.path.join(H, F[n][3])))
    return int(round((d["dauer"] + d.get("nachlauf", 1.2 if F[n][4] else 0.9)) * 30))


kennung, art = sys.argv[1:3]
sch, text = [], []
for a in sys.argv[3:]:
    if a == "+":
        art = None
        continue
    if art is None:
        art = a
        continue
    n, _, liste = a.partition("=")
    skript, figuren = F[n][1], F[n][4]
    text.append("%s %s" % (art, a[:40]))
    if art == "probe":
        sch += [{"art": "bilder", "skript": skript, "aus": "probe_%s_%s" % (n, kennung), "samples": 16, "neu": True, "nur": liste},
                {"art": "hochladen", "dateien": ["probe_%s_%s/klein/*.jpg" % (n, kennung)]}]
        continue
    if liste and "," not in liste and "-" in liste:      # Bereich
        v, b = map(int, liste.split("-"))
        sch += [{"art": "bilder", "skript": skript, "aus": n, "samples": 16, "neu": True, "von": v, "bis": min(b, ende(n)), "teil": 400}]
    elif liste:                                              # einzelne Bilder der fertigen Fassung neu
        sch += [{"art": "bilder", "skript": skript, "aus": n, "samples": 16, "neu": True, "nur": liste}]
    else:
        sch += [{"art": "bilder", "skript": skript, "aus": n, "samples": 16, "neu": True, "von": 1, "bis": ende(n), "teil": 400}]
    if art == "film":
        if figuren:
            sch += [{"art": "untertitel", "skript": skript, "aus": n}]
        sch += [{"art": "video", "aus": n, "datei": "modell_%s_%s.mp4" % (n, kennung), "untertitel": figuren}, {"art": "hochladen", "dateien": ["modell_%s_%s.mp4" % (n, kennung)]}]
json.dump({"id": kennung, "ordner": "modelle", "beschreibung": "Baugeschichten: " + " + ".join(text), "dateien": DATEIEN, "schritte": sch},
          open(os.path.join(H, "auftrag.json"), "w"), ensure_ascii=False, indent=1)
print("Auftrag", kennung, len(sch), "Schritte:", " → ".join(s["art"] + ("(%s)" % s.get("aus", "") if s.get("aus") else "") for s in sch))
