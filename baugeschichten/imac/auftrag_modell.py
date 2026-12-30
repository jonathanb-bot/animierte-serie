"""Auftrag für den iMac schreiben: Probebilder oder ganze Modellvideos (BMW, Elbphilharmonie), beide im selben Ordner.
    python3 baugeschichten/imac/auftrag_modell.py <id> probe bmw=1,30,60 elphi=5,9
    python3 baugeschichten/imac/auftrag_modell.py <id> film bmw elphi"""
import json, os, shutil, sys
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(H)
F = {"bmw": "folge05-bmw", "elphi": "folge04-elbphilharmonie"}
DATEIEN = ["block/blender/schiene/werkzeug.py"] + ["baugeschichten/blender/%s.py" % n for n in ("modellwelt", "buehne", "takt", "figuren2d", "film_bmw", "film_elphi")]
for n, o in F.items():
    shutil.copy(os.path.join(B, o, "stimme", "stimme.json"), os.path.join(H, n + "_stimme.json"))
    DATEIEN += ["baugeschichten/imac/%s_stimme.json" % n] + ["baugeschichten/%s/bilder/%s" % (o, x) for x in sorted(os.listdir(os.path.join(B, o, "bilder")))]
kennung, art = sys.argv[1:3]
sch = []
for a in sys.argv[3:]:
    n, _, liste = a.partition("=")
    d = json.load(open(os.path.join(H, n + "_stimme.json")))
    ende = int(round((d["dauer"] + d.get("nachlauf", 0.9)) * 30))
    if art == "probe":
        sch += [{"art": "bilder", "skript": "film_%s.py" % n, "aus": "probe_%s_%s" % (n, kennung), "samples": 16, "neu": True, "nur": liste},
                {"art": "hochladen", "dateien": ["probe_%s_%s/klein/*.jpg" % (n, kennung)]}]
    elif liste:      # einzelne Bilder der fertigen Fassung neu
        sch += [{"art": "bilder", "skript": "film_%s.py" % n, "aus": n, "samples": 16, "neu": True, "nur": liste}]
    else:
        sch += [{"art": "bilder", "skript": "film_%s.py" % n, "aus": n, "samples": 16, "neu": True, "von": 1, "bis": ende, "teil": 400}]
    if art == "film":
        sch += [{"art": "video", "aus": n, "datei": "modell_%s_%s.mp4" % (n, kennung), "untertitel": False}, {"art": "hochladen", "dateien": ["modell_%s_%s.mp4" % (n, kennung)]}]
json.dump({"id": kennung, "ordner": "modelle", "beschreibung": "Modellvideos %s: %s" % (art, " ".join(x.split("=")[0] for x in sys.argv[3:])), "dateien": DATEIEN, "schritte": sch},
          open(os.path.join(H, "auftrag.json"), "w"), ensure_ascii=False, indent=1)
print("Auftrag", kennung, len(sch), "Schritte")
