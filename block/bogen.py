"""Kontaktbogen einer Folge: Standbilder parallel rendern und zusammensetzen.
   python3 bogen.py folge-22 1.2          alle 1,2 s        |   python3 bogen.py folge-22 3.1,7.4,9.0     bestimmte Zeiten
   SPALTEN=6 BREITE=240 (Standard). Ausgabe: <folge>/bilder/bogen_1.jpg … (je 18 Bilder), Zeit steht im Bild."""
import sys, os, json, subprocess, glob, shutil
from PIL import Image, ImageDraw, ImageFont
f, a = sys.argv[1], sys.argv[2]; plan = os.environ.get("PLAN", "plan_final.json"); D = json.load(open(f"{f}/{plan}"))["zeilen"][-1]; D = D["start"] + D["dauer"] + 1.5
if "," in a or os.environ.get("EINZELN"): T = [float(x) for x in a.split(",")]
else: s = float(a); T = [round(0.05 + i * s, 2) for i in range(int(D / s) + 1)]
N = min(4, len(T)); ps = []
for k in range(N): ps.append(subprocess.Popen(["node", "mitten.cjs", ",".join(map(str, T[k::N]))], env={**os.environ, "FOLGE": f, "BILDER": f"bilder_{k}"}, stdout=subprocess.PIPE, text=True))
for p in ps:
    o = p.communicate()[0]
    [print(z[:400]) for z in dict.fromkeys(o.splitlines()) if "fehler" in z or "Fehler" in z]
os.makedirs(f"{f}/bilder", exist_ok=True); [os.remove(x) for x in glob.glob(f"{f}/bilder/*.jpg")]
B = []
for k in range(N):
    for x in glob.glob(f"{f}/bilder_{k}/*.jpg"): t = float(os.path.basename(x)[3:-4]); z = f"{f}/bilder/{t:06.2f}.jpg"; shutil.move(x, z); B.append((t, z))
    shutil.rmtree(f"{f}/bilder_{k}", ignore_errors=True)
B.sort(); W = int(os.environ.get("BREITE", 240)); SP = int(os.environ.get("SPALTEN", 6)); je = SP * int(os.environ.get("REIHEN", 3)); ft = ImageFont.load_default(18)
for s in range(0, len(B), je):
    T_ = B[s:s + je]; ims = [Image.open(z) for _, z in T_]; h = round(W * ims[0].height / ims[0].width); bo = Image.new("RGB", (W * min(SP, len(T_)), h * -(-len(T_) // SP)))
    for i, ((t, _), im) in enumerate(zip(T_, ims)): im = im.resize((W, h)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 58, 22), fill="black"); d.text((3, 1), f"{t:.1f}", fill="yellow", font=ft); bo.paste(im, (W * (i % SP), h * (i // SP)))
    bo.save(f"{f}/bilder/bogen_{s // je + 1}.jpg", quality=88)
print(len(B), "Bilder", -(-len(B) // je), "Bögen")
