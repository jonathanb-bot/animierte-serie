#!/usr/bin/env python3
"""Arbeiter auf Jonathans iMac für die Baugeschichten (Jonathan 29.12.: „damit es nicht angehalten wird und das fortlaufend“).

Holt alle 60 s den neuesten Stand von Branch `taeglich`, liest `baugeschichten/imac/auftrag.json` und führt jeden neuen Auftrag
einmal aus. Es gibt nur feste Schrittarten (keine beliebigen Befehle):
  bilder      – Blender rendert Bilder (Liste oder Bereich), in Teilen
  untertitel  – Untertitelbilder rendern
  video       – Bilder + Untertitel (+ Tonspur „ton“) mit ffmpeg zum MP4 zusammensetzen
  bogen       – Kontaktbögen (je 12 Bilder nebeneinander) für die Prüfung
  hochladen   – Dateien als Release-Dateien nach GitHub (Release „baugeschichten-arbeit“)
Status und Log gehen ebenfalls ins Release, damit die Cloud-Sitzung ohne Rückfrage nachsehen kann.

Start (einmal):  nohup python3 ~/storys-blender/arbeiter.py > ~/storys-blender/arbeiter.log 2>&1 &
Stopp:           kill $(cat ~/storys-blender/arbeiter.pid)
"""
import glob
import json
import os
import subprocess
import sys
import time
import urllib.request

REPO = "jonathanb-bot/animierte-serie"
ZWEIG = "taeglich"
BASIS = os.path.expanduser("~/storys-blender")
BLENDER = "/Applications/Blender.app/Contents/MacOS/Blender"
TEX = os.path.join(BASIS, "tex")
RELEASE = "baugeschichten-arbeit"
ERLEDIGT = os.path.join(BASIS, "erledigt.txt")


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def neuester_commit():
    r = sh(["gh", "api", "repos/%s/commits/%s" % (REPO, ZWEIG), "--jq", ".sha"])
    return r.stdout.strip() if r.returncode == 0 and len(r.stdout.strip()) == 40 else None


def lade(sha, pfad, ziel):
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (REPO, sha, pfad)
    with urllib.request.urlopen(url, timeout=60) as f:
        daten = f.read()
    with open(ziel, "wb") as g:
        g.write(daten)


def release_sicher():
    if sh(["gh", "release", "view", RELEASE, "--repo", REPO]).returncode != 0:
        sh(["gh", "release", "create", RELEASE, "--repo", REPO, "--target", ZWEIG, "--title", "Baugeschichten – Arbeitsstand (iMac)",
            "--notes", "Prüfbilder, Status und Videos vom iMac-Arbeiter (automatisch)."])


def hochladen(dateien):
    release_sicher()
    for d in dateien:
        r = sh(["gh", "release", "upload", RELEASE, d, "--repo", REPO, "--clobber"])
        log("hochgeladen" if r.returncode == 0 else "FEHLER beim Hochladen", os.path.basename(d), r.stderr[-300:])


def status(auftrag, text):
    p = os.path.join(BASIS, "status-%s.txt" % auftrag["id"])
    with open(p, "w") as f:
        f.write("%s\n%s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), text))
    hochladen([p])


def blender(ordner, skript, argumente, umgebung, auftrag, gesamt=None):
    env = dict(os.environ)
    env.update(umgebung)
    env["TEX"] = TEX
    p = subprocess.Popen([BLENDER, "-b", "-P", skript, "--"] + argumente, cwd=ordner, env=env,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    n, letzte = 0, time.time()
    with open(os.path.join(BASIS, "blender-%s.log" % auftrag["id"]), "a") as lg:
        for zeile in p.stdout:
            if "BILD" in zeile or "rror" in zeile or "Traceback" in zeile or "FERTIG" in zeile or "Untertitel" in zeile:
                lg.write(zeile)
                lg.flush()
            if zeile.startswith("BILD"):
                n += 1
            if time.time() - letzte > 300:
                status(auftrag, "läuft: %s, %d%s Bilder" % (" ".join(argumente) or "Liste", n, (" von %d" % gesamt) if gesamt else ""))
                letzte = time.time()
    p.wait()
    return p.returncode, n


def schritt_bilder(auftrag, s, code, ordner):
    aus = os.path.join(ordner, s["aus"])
    umg = {"AUS": aus, "SAMPLES": str(s.get("samples", 48))}
    if s.get("neu"):
        umg["NEU"] = "1"
    if "nur" in s:
        umg["NUR"] = s["nur"]
        rc, n = blender(code, s["skript"], [], umg, auftrag, gesamt=len(s["nur"].split(",")))
        return "bilder %d (rc %d)" % (n, rc)
    von, bis, teil = s["von"], s["bis"], s.get("teil", 300)
    fertig = 0
    a = von
    while a <= bis:
        b = min(bis, a + teil - 1)
        rc, n = blender(code, s["skript"], [str(a), str(b)], umg, auftrag, gesamt=bis - von + 1)
        fertig += n
        status(auftrag, "bilder %d–%d fertig (rc %d), gesamt %d von %d" % (a, b, rc, fertig, bis - von + 1))
        a = b + 1
    return "bilder %d" % fertig


def schritt_untertitel(auftrag, s, code, ordner):
    rc, n = blender(code, s["skript"], ["untertitel"], {"AUS": os.path.join(ordner, s["aus"])}, auftrag)
    return "untertitel rc %d" % rc


def schritt_video(auftrag, s, code, ordner):
    aus = os.path.join(ordner, s["aus"])
    ziel = os.path.join(ordner, s["datei"])
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-framerate", "30", "-i", os.path.join(aus, "frames", "f_%04d.png")]
    filt = "[0:v]scale=1080:1920:flags=lanczos,format=yuv420p[v]"
    eingaenge = 1
    if s.get("untertitel", True) and os.path.exists(os.path.join(aus, "untertitel", "liste.txt")):
        cmd += ["-f", "concat", "-safe", "0", "-i", os.path.join(aus, "untertitel", "liste.txt")]
        filt = "[1:v]fps=30,format=rgba,scale=1080:1920[s];[0:v]scale=1080:1920:flags=lanczos[b];[b][s]overlay=0:0:shortest=1,format=yuv420p[v]"
        eingaenge = 2
    ton = s.get("ton")   # Tonspur aus dem Code-Ordner (z. B. stimme_spur.flac) – wird nur verpackt, nie bearbeitet (#41)
    if ton:
        cmd += ["-i", os.path.join(code, os.path.basename(ton))]
    cmd += ["-filter_complex", filt, "-map", "[v]"]
    if ton:
        cmd += ["-map", "%d:a" % eingaenge, "-c:a", "aac", "-b:a", "256k", "-ar", "48000"]
    cmd += ["-c:v", "libx264", "-preset", "slow", "-crf", "16", "-r", "30", "-movflags", "+faststart", ziel]
    r = sh(cmd)
    return "video %s rc %d %s" % (os.path.basename(ziel), r.returncode, r.stderr[-300:])


def schritt_bogen(auftrag, s, code, ordner):
    """Kontaktbögen: aus jeder Sekunde ein Bild (bei vollem Video) oder alle gerenderten Bilder, je 12 nebeneinander."""
    rahmen = os.path.join(ordner, s["aus"], "frames")
    bilder = sorted(glob.glob(os.path.join(rahmen, "f_*.png")))
    if s.get("jede_sekunde"):
        bilder = [b for b in bilder if (int(os.path.basename(b)[2:6]) - 1) % 30 == 0]
    liste = os.path.join(ordner, "bogen_liste.txt")
    with open(liste, "w") as f:
        for b in bilder:
            f.write("file '%s'\nduration 1\n" % b)
    praefix = os.path.join(ordner, "%s_bogen" % auftrag["id"])
    for alt in glob.glob(praefix + "_*.jpg"):
        os.remove(alt)
    r = sh(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", liste,
            "-vf", "scale=216:384,tile=12x1", "-fps_mode", "passthrough", "-q:v", "3", praefix + "_%02d.jpg"])
    return "bögen %d Bilder rc %d %s" % (len(bilder), r.returncode, r.stderr[-200:])


def schritt_hochladen(auftrag, s, code, ordner):
    dateien = []
    for muster in s["dateien"]:
        dateien += sorted(glob.glob(os.path.join(ordner, muster)))
    dateien.append(os.path.join(BASIS, "blender-%s.log" % auftrag["id"]))
    hochladen([d for d in dateien if os.path.exists(d)])
    return "hochgeladen %d" % len(dateien)


SCHRITTE = {"bilder": schritt_bilder, "untertitel": schritt_untertitel, "video": schritt_video, "bogen": schritt_bogen,
            "hochladen": schritt_hochladen}


def ausfuehren(auftrag, sha):
    ordner = os.path.join(BASIS, auftrag["ordner"])
    code = os.path.join(ordner, "code")
    os.makedirs(code, exist_ok=True)
    for pfad in auftrag["dateien"]:
        lade(auftrag.get("commit", sha), pfad, os.path.join(code, os.path.basename(pfad)))
    bericht = []
    for s in auftrag["schritte"]:
        f = SCHRITTE.get(s["art"])
        if not f:
            bericht.append("unbekannter Schritt %s" % s["art"])
            continue
        status(auftrag, "Schritt %s läuft" % s["art"])
        try:
            bericht.append(f(auftrag, s, code, ordner))
        except Exception as ex:
            bericht.append("FEHLER %s: %s" % (s["art"], ex))
        log(bericht[-1])
    status(auftrag, "FERTIG\n" + "\n".join(bericht))


def main():
    os.makedirs(BASIS, exist_ok=True)
    with open(os.path.join(BASIS, "arbeiter.pid"), "w") as f:
        f.write(str(os.getpid()))
    if not os.path.exists(ERLEDIGT):
        open(ERLEDIGT, "w").close()
    log("Arbeiter gestartet")
    while True:
        try:
            sha = neuester_commit()
            if sha:
                ziel = os.path.join(BASIS, "auftrag.json")
                lade(sha, "baugeschichten/imac/auftrag.json", ziel)
                auftrag = json.load(open(ziel))
                erledigt = open(ERLEDIGT).read().split()
                if auftrag.get("id") and auftrag["id"] not in erledigt:
                    log("neuer Auftrag", auftrag["id"], sha[:8])
                    with open(ERLEDIGT, "a") as f:
                        f.write(auftrag["id"] + "\n")
                    ausfuehren(auftrag, sha)
        except Exception as ex:
            log("Fehler:", ex)
        time.sleep(60)


if __name__ == "__main__":
    main()
