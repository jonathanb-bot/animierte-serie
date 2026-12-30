"""Automatische Jury (Jonathan 30.12.: „Am Ende der Videos bitte noch eine automatische Jury, die nach dem Fertigstellen alles genau kritisch hinterfragt“).

    python3 baugeschichten/jury.py <video.mp4> [--folge museum] [--fakten plan.md] [--vorbild vorbild.mp4] [--ohne-stimme] [--aus ordner] [--kurz]

Ablauf (rund 2–3 Minuten):
  1. Technik misst selbst: Format, Länge, erstes Bild, Blitzbilder, Standbild, Farben, Lautheit, Spitzen, Stille.
  2. Sechs strenge Prüfer (Gemini sieht und hört das ganze Video, 4 Bilder pro Sekunde): Zuschauer (15), Regie, Fakten, Ton/Lesbarkeit,
     Vorbild-Vergleich, Nörgler. Jeder nennt Fehler mit Zeitpunkt, Schwere 1–3, Vorschlag, Note 0–100 und „hochladen ja/nein“.
  3. Gegenprobe: Jeder mittlere und schwere Vorwurf wird mit den echten Bildern dieser Stelle in voller Größe noch einmal geprüft
     (die Prüfer erfinden sonst Fehler). Nur bestätigte Punkte zählen.
  4. Urteil: HOCHLADEN nur, wenn die Technik stimmt, kein bestätigter schwerer Fehler bleibt und die Noten mindestens so gut sind wie die der
     viralen Vorbilder. Jedes Modell urteilt anders streng, deshalb die Eichung SOLL (30.12.: gemini-4-helium gab drei Vorbildern mit Millionen
     Aufrufen nur 28 bis 58 Punkte). Neu eichen: dieselben Prüfer über neue Vorbilder laufen lassen und SOLL anpassen.
Ergebnis: <aus>/jury.json, jury.md und stellen.jpg (Bilder aller bestätigten Stellen). Danach schaut Claude die Stellen selbst an, bessert nach
und lässt die Jury noch einmal laufen (höchstens drei Runden). Pflicht vor jedem Schicken oder Einplanen (FORMAT.md).
"""
from __future__ import annotations
import argparse
import base64
import concurrent.futures as cf
import itertools
import json
import os
import queue
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
MODELLE = os.environ.get("JURY_MODELLE", "gemini-4-helium,gemini-3.6-flash,gemini-3.8-flash,gemini-3.5-flash,gemini-3.7-flash,gemini-3-flash-preview").split(",")      # je Schlüssel und Modell 20 Anfragen am Tag
SCHL = [os.environ["GEMINI_API_KEY_%d" % n] for n in (7, 6, 5, 4, 3, 2) if os.environ.get("GEMINI_API_KEY_%d" % n)]
SOLL = {("gemini-4-helium", "zuschauer"): 51, ("gemini-4-helium", "regie"): 56, ("gemini-4-helium", "noergler"): 33, ("gemini-4-helium", "ton"): 55, ("gemini-4-helium", "vergleich"): 55}
SOLL_SONST = 72          # die milderen Flash-Modelle
_z = itertools.count()
_leer = set()            # (Schlüssel, Modell) mit leerem Tageskontingent: nicht noch einmal fragen


def kombination(v):
    """Nächster Schlüssel + Modell mit freiem Tageskontingent (v = Versuch: jeder Versuch beginnt bei einem anderen Modell)."""
    for i in range(len(MODELLE) * len(SCHL)):
        n, m = next(_z) % len(SCHL), MODELLE[(v + i // len(SCHL)) % len(MODELLE)]
        if (n, m) not in _leer:
            return n, m
    raise RuntimeError("Tageskontingent bei allen Schlüsseln und Modellen leer")


def frage(teile, schema, temp=0.4, versuche=8, zeit=170, nachschub=70, schluss=420):
    """Eine Anfrage an Gemini (nur Text-/Video-Verstehen, kein Sprach-Kontingent). Kommt nach „nachschub“ Sekunden keine Antwort, geht dieselbe
    Frage zusätzlich an einen anderen Schlüssel und ein anderes Modell; die erste Antwort zählt (30.12.: Google ließ einzelne Anfragen minutenlang hängen)."""
    inhalt = json.dumps({"contents": [{"parts": [t if isinstance(t, dict) else {"text": t} for t in teile]}],
                         "generationConfig": {"temperature": temp, "responseMimeType": "application/json", "responseSchema": schema}}).encode()
    post = queue.Queue()

    def eine(v):
        n, m = kombination(v)
        k = SCHL[n]
        try:
            r = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent?key=%s" % (m, k), data=inhalt, headers={"Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(r, timeout=zeit))
            x = json.loads("".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"]))
            x["modell"] = m
            post.put((True, x))
        except urllib.error.HTTPError as e:
            b = e.read().decode(errors="replace")
            if e.code == 429 and "PerDay" in b:
                _leer.add((n, m))
                post.put((None, m + " Tageskontingent leer"))
            else:
                post.put((False, "%s %d %s" % (m, e.code, b[:140].replace(k, "***").replace("\n", " "))))
        except Exception as e:  # noqa: BLE001
            post.put((False, m + " " + repr(e)[:140]))

    t0, offen, v, letzte = time.time(), 0, 0, "keine Antwort"
    while time.time() - t0 < schluss:
        if v < versuche and (offen == 0 or time.time() - start > nachschub):
            threading.Thread(target=eine, args=(v,), daemon=True).start()
            start, offen, v = time.time(), offen + 1, v + 1
        try:
            gut, x = post.get(timeout=2)
        except queue.Empty:
            if offen == 0 and v >= versuche:
                break
            continue
        offen -= 1
        if gut:
            return x
        letzte = x
        if gut is None:          # Kontingent leer: sofort die nächste Kombination, zählt nicht als Versuch
            versuche = min(versuche + 1, 40)
            continue
        time.sleep(2)
        if offen == 0 and v >= versuche:
            break
    raise RuntimeError(letzte)


def lauf(*a, **kw):
    return subprocess.run(list(a), capture_output=True, **kw)


def klein(video, ziel, breite=540, rate="900k", dauer=None):
    """Kleine Fassung zum Verschicken an die Prüfer."""
    lauf("ffmpeg", "-y", "-loglevel", "error", "-i", str(video), *(["-t", str(dauer)] if dauer else []), "-vf", "scale=%d:-2,tpad=stop_mode=clone:stop_duration=0.5" % breite, "-c:v", "libx264", "-preset", "veryfast",      # letztes Bild kurz halten: sonst sehen die Prüfer dort ein zerrissenes Bild (Übertragung, nicht im Video)
         "-b:v", rate, "-maxrate", rate, "-bufsize", "1800k", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(ziel))
    return ziel


def video_teil(pfad, fps=4):
    return {"inlineData": {"mimeType": "video/mp4", "data": base64.b64encode(open(pfad, "rb").read()).decode()}, "videoMetadata": {"fps": fps}}


def bild_teil(video, t, breite=720):
    r = lauf("ffmpeg", "-loglevel", "error", "-ss", "%.3f" % max(0, t), "-i", str(video), "-frames:v", "1", "-vf", "scale=%d:-2" % breite, "-q:v", "3", "-f", "mjpeg", "-").stdout
    return {"inlineData": {"mimeType": "image/jpeg", "data": base64.b64encode(r).decode()}}


# ======================= 1. Technik =======================
def technik(video, ohne_stimme=False):
    p = json.loads(lauf("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)).stdout)
    v = next(s for s in p["streams"] if s["codec_type"] == "video")
    a = next((s for s in p["streams"] if s["codec_type"] == "audio"), None)
    dauer = float(p["format"]["duration"])
    f = []            # (ok, text, schwere)
    f.append((v["width"] == 1080 and v["height"] == 1920, "Bildgröße %d × %d" % (v["width"], v["height"]), 3))
    f.append((v["r_frame_rate"] in ("30/1", "30000/1001"), "Bildrate %s" % v["r_frame_rate"], 2))
    f.append((20 <= dauer <= 120, "Länge %.1f s%s" % (dauer, " (über 89 s: für YouTube kürzen)" if dauer > 89 else ""), 3))
    f.append((v.get("color_space") == "bt709", "Farbkennung %s" % v.get("color_space"), 1))
    b, h, n = 90, 160, 0
    roh = lauf("ffmpeg", "-loglevel", "error", "-i", str(video), "-vf", "scale=%d:%d" % (b, h), "-pix_fmt", "rgb24", "-f", "rawvideo", "-").stdout
    x = np.frombuffer(roh, np.uint8)
    n = len(x) // (b * h * 3)
    x = x[:n * b * h * 3].reshape(n, h, b, 3).astype(np.float32) / 255
    hell = x.mean(axis=(1, 2, 3))
    f.append((hell[0] > 12 / 255, "erstes Bild Helligkeit %.0f/255" % (hell[0] * 255), 3))
    f.append((float((hell < 0.03).mean()) < 0.002, "schwarze Bilder: %d" % int((hell < 0.03).sum()), 3))
    # Blitzbild: ein einzelnes Bild weicht stark von beiden Nachbarn ab, die Nachbarn ähneln sich
    d1 = np.abs(x[1:] - x[:-1]).mean(axis=(1, 2, 3))
    d2 = np.abs(x[2:] - x[:-2]).mean(axis=(1, 2, 3))
    blitz = [i + 1 for i in range(n - 2) if d1[i] > 0.05 and d1[i + 1] > 0.05 and d2[i] < 0.4 * min(d1[i], d1[i + 1])]
    f.append((not blitz, "Blitzbilder: %s" % (", ".join("%.2f s" % (i / 30) for i in blitz[:6]) or "keine"), 3))
    still, lauf_ = 0, 0
    for w in d1 < 0.0004:
        lauf_ = lauf_ + 1 if w else 0
        still = max(still, lauf_)
    f.append((still < 25, "längstes Standbild %.2f s" % (still / 30), 2))
    schnitte = [i + 1 for i in range(n - 1) if d1[i] > 0.09]
    gr = [0] + schnitte + [n]
    lang = max((gr[i + 1] - gr[i]) / 30 for i in range(len(gr) - 1))
    f.append((True, "harte Schnitte: %d, längste Einstellung %.1f s" % (len(schnitte), lang), 0))
    mx, mn = x.max(axis=3), x.min(axis=3)
    satt = float(np.where(mx > 0.02, (mx - mn) / np.maximum(mx, 1e-4), 0).mean())
    f.append((0.40 <= float(mx.mean()) <= 0.93, "Farben: Helligkeit %.2f, Sättigung %.2f" % (float(mx.mean()), satt), 1))
    if a:
        o = lauf("ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-af", "ebur128=peak=true", "-f", "null", "-", text=True).stderr
        li = float(re.findall(r"I:\s+(-?[\d.]+|-inf) LUFS", o)[-1].replace("-inf", "-99"))
        tp = float(re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", o)[-1].replace("-inf", "-99"))
        f.append(((-30 <= li <= -12) if ohne_stimme else (-19 <= li <= -12), "Lautheit %.1f LUFS" % li, 2))
        f.append((tp <= 0.3, "Spitze %.1f dBTP" % tp, 2))
    else:
        f.append((False, "keine Tonspur", 2))
    return dict(dauer=dauer, punkte=[dict(ok=bool(o), text=t, schwere=s) for o, t, s in f], ok=all(o or s < 2 for o, t, s in f), schnitte=[round(i / 30, 2) for i in schnitte])


# ======================= 2. Prüfer =======================
PUNKT = {"type": "OBJECT", "properties": {"zeit": {"type": "NUMBER"}, "schwere": {"type": "INTEGER"}, "was": {"type": "STRING"}, "vorschlag": {"type": "STRING"}}, "required": ["zeit", "schwere", "was", "vorschlag"]}
URTEIL = {"type": "OBJECT", "properties": {"note": {"type": "INTEGER"}, "hochladen": {"type": "BOOLEAN"}, "satz": {"type": "STRING"}, "gut": {"type": "ARRAY", "items": {"type": "STRING"}},
                                         "punkte": {"type": "ARRAY", "items": PUNKT}}, "required": ["note", "hochladen", "satz", "gut", "punkte"]}
REGELN = """Du bist Mitglied einer strengen Jury für kurze Hochkant-Videos (TikTok, Reels, Shorts, Zielgruppe 13 bis 35, deutsch). Das Video ist eine witzige Baugeschichte in der Du-Form im 3D-Look.
Sei ehrlich und genau, keine Höflichkeit. Nenne nur Dinge, die du im Video wirklich siehst oder hörst, jeweils mit einem konkreten Vorschlag. zeit = Sekunden ab Videobeginn als Zahl (1 Minute 13 = 73, nie 113 oder 1.13). Lieber drei echte Fehler als zehn vermutete.
schwere: 1 = Kleinigkeit, 2 = stört, 3 = so darf es nicht raus. note: 0 bis 100 (60 = mittelmäßig, 75 = gut, 90 = richtig stark, viraltauglich); nutze die ganze Skala. satz: dein Urteil in einem Satz.
Gewollter Stil, KEIN Fehler: absurde Vergleiche und Übertreibungen, einfache schwarze Modell-Figuren oder gezeichnete Rundkopf-Figuren in 3D-Kulissen, leise Musik, sehr schnelle Untertitel mit 1 bis 3 Wörtern, kein Logo am Ende."""
OHNE = """ WICHTIG: Dieses Video ist absichtlich ein stummes Untertitel-Video: keine Sprecherstimme, keine Geräusche, nur leise Musik. Das hat der Auftraggeber so bestellt.
Nenne das nicht als Fehler und ziehe dafür keine Punkte ab; bewerte Bilder, Witz, Tempo, Verständlichkeit und Untertitel."""
ROLLEN = {
    "zuschauer": "Deine Rolle: ZUSCHAUER, 15 Jahre, scrollt schnell. In welcher Sekunde würdest du wegwischen und warum? Packen dich die ersten 2 Sekunden? Verstehst du ohne Vorwissen, worum es geht? Wo lachst du? Wo ist es langweilig, zu schnell oder verwirrend? Würdest du es jemandem schicken?",
    "regie": "Deine Rolle: REGISSEUR UND CUTTER. Prüfe jede Einstellung: Steckt etwas ineinander, schwebt etwas, das nicht schweben soll, ist etwas Wichtiges abgeschnitten, verdeckt oder zu klein, ruckt oder springt die Kamera, passt das Bild genau zum gesagten oder geschriebenen Satz, sitzt das Timing, stehen Bäume, Menschen oder Gegenstände an unmöglichen Stellen, flackert etwas?",
    "fakten": "Deine Rolle: FAKTENPRÜFER UND LEKTOR. Vergleiche jede Zahl und jede Behauptung (Untertitel, Stimme, Schrift im Bild) mit der Faktenliste. Stimmt etwas nicht oder ist es irreführend (Witze und Vergleiche ausgenommen)? Gibt es Rechtschreibfehler, falsche Trennungen oder fehlende Wörter in Untertiteln oder Schildern?",
    "ton": "Deine Rolle: TON UND LESBARKEIT. %s Sind die Untertitel jederzeit gut lesbar (Größe, Kontrast, lange genug), verdecken sie Gesichter oder Pointen?",
    "vergleich": "Deine Rolle: VERGLEICH MIT DEM VORBILD. Zuerst siehst du den Anfang eines Vorbild-Videos mit Millionen Aufrufen, danach unser Video. Was macht das Vorbild besser (Einstieg, Tempo, Bildideen, Klarheit, Humor, Kamera, Schönheit)? Was machen wir besser? Nenne die drei Änderungen an unserem Video, die am meisten bringen würden. Zeiten beziehen sich auf UNSER Video.",
    "noergler": "Deine Rolle: NÖRGLER. Deine Aufgabe ist, Gründe zu finden, dieses Video NICHT hochzuladen: peinliche, unlogische oder unfertige Stellen, Bilder, die billig oder leer wirken, Witze, die nicht zünden, Wiederholungen, ein schwacher Schluss, etwas Ungeeignetes für 13-Jährige, etwas Respektloses gegenüber echten Menschen. Hinterfrage alles, aber erfinde nichts.",
}


def pruefer(rolle, kl, arg, texte, fakten, vorbild):
    ton = ("Das Video hat absichtlich KEINE Stimme, nur leise Musik und Untertitel; das ist kein Fehler. Trägt die Musik? Versteht man die Geschichte allein mit den Untertiteln?" if arg.ohne_stimme else
           "Klingt der Erzähler wie ein echter Mensch, frei erzählt, abwechslungsreich, zügig, ohne Löcher? Haben andere Personen eigene Stimmen? Sind Wörter verschluckt, falsch betont oder abgeschnitten? Ist die Musik leise genug? Passen Mund und Stimme?")
    r = ROLLEN[rolle].replace("%s", ton)
    t = [REGELN + (OHNE if arg.ohne_stimme else "") + (" HINWEIS: " + arg.hinweis if arg.hinweis else ""), r]
    if texte:
        t.append("Text des Videos mit Zeiten (so sollte es sein):\n" + texte)
    if rolle == "fakten" and fakten:
        t.append("Faktenliste mit Quellen:\n" + fakten[:9000])
    if rolle == "vergleich":
        if not vorbild:
            return None
        t += ["VORBILD:", video_teil(vorbild, 3), "UNSER VIDEO:"]
    t.append(video_teil(kl, 4 if rolle in ("regie", "noergler") else 3))
    return frage(t, URTEIL)


# ======================= 3. Gegenprobe =======================
PROBE = {"type": "OBJECT", "properties": {"stimmt": {"type": "BOOLEAN"}, "sicherheit": {"type": "INTEGER"}, "schwere": {"type": "INTEGER"}, "begruendung": {"type": "STRING"}}, "required": ["stimmt", "sicherheit", "schwere", "begruendung"]}


def gegenprobe(video, kl, p, texte, dauer, zusatz=""):
    """Sieht die Stelle noch einmal in voller Größe an und hört sie (±2 s): Stimmt der Vorwurf wirklich?"""
    z = min(max(0.0, float(p["zeit"])), dauer - 0.1)
    aus = str(kl) + ".st%d.mp4" % abs(hash((z, p["was"])))
    lauf("ffmpeg", "-y", "-loglevel", "error", "-ss", "%.2f" % max(0, z - 2.0), "-i", str(video), "-t", "4.2", "-vf", "scale=720:-2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-c:a", "aac", aus)
    t = ["Ein Prüfer behauptet über ein kurzes Video bei Sekunde %.1f: „%s“ (Vorschlag: %s). Prüfe das unabhängig und skeptisch an den echten Bildern dieser Stelle und am Ausschnitt mit Ton (von %.1f bis %.1f s). "
         "stimmt = true nur, wenn der Fehler dort wirklich zu sehen oder zu hören ist und normale Zuschauer stört. Absurde Vergleiche, einfache Modell-Figuren und sehr kurze Untertitel sind gewollter Stil. "
         "schwere: 1 Kleinigkeit, 2 stört, 3 so darf es nicht raus. sicherheit 0 bis 100. begruendung: ein Satz, was du wirklich siehst." % (z, p["was"], p["vorschlag"], max(0, z - 2), z + 2.2) + zusatz]
    if texte:
        t.append("Text des Videos mit Zeiten:\n" + texte)
    t += [bild_teil(video, z - 0.4), bild_teil(video, z), bild_teil(video, z + 0.4), video_teil(aus, 6)]
    try:
        return dict(p, **{"probe": frage(t, PROBE, 0.2, versuche=5, zeit=100, nachschub=35, schluss=200)})
    except Exception as e:
        return dict(p, probe=dict(stimmt=None, sicherheit=0, schwere=p["schwere"], begruendung="Gegenprobe ausgefallen: " + str(e)[:80]))
    finally:
        try:
            os.remove(aus)
        except OSError:
            pass


def sekunde(z, dauer):
    """Manche Antworten schreiben 1:13 als 113 oder 1.13 → in Sekunden umrechnen."""
    z = float(z)
    if z > dauer and z % 100 < 60:
        z = (z // 100) * 60 + z % 100
    return min(max(0.0, z), dauer - 0.05)


def zusammenlegen(P):
    """Gleiche Vorwürfe (±1,5 s und ähnliche Wörter) nur einmal prüfen."""
    out = []
    w = lambda s: set(re.findall(r"[a-zäöüß]{5,}", s.lower()))
    for p in sorted(P, key=lambda p: -p["schwere"]):
        g = next((q for q in out if abs(q["zeit"] - p["zeit"]) < 1.5 and len(w(q["was"]) & w(p["was"])) >= 2), None)
        if g:
            g["von"].append(p["von"][0])
        else:
            out.append(p)
    return out


def stellen_bogen(video, P, ziel):
    from PIL import Image, ImageDraw, ImageFont
    import io
    import textwrap
    f = ImageFont.truetype(str(HIER / "schriften" / "Montserrat-ExtraBold.ttf"), 17)
    P = P[:15]
    if not P:
        return
    b, h = 300, 533
    im = Image.new("RGB", ((b + 8) * min(5, len(P)), (h + 118) * ((len(P) + 4) // 5)), "#20232a")
    for i, p in enumerate(P):
        j = base64.b64decode(bild_teil(video, p["zeit"], 360)["inlineData"]["data"])
        q = Image.open(io.BytesIO(j)).resize((b, h))
        x, y = (i % 5) * (b + 8), (i // 5) * (h + 118)
        im.paste(q, (x, y))
        d = ImageDraw.Draw(im)
        d.text((x + 4, y + h + 4), "%.1f s · Schwere %d" % (p["zeit"], p["probe"]["schwere"]), font=f, fill="#ffd33a")
        for k, z in enumerate(textwrap.wrap(p["was"], 31)[:4]):
            d.text((x + 4, y + h + 26 + 21 * k), z, font=f, fill="#ffffff")
    im.save(ziel, quality=88)


def text_mit_zeiten(folge):
    folge = {"elphi": "elbphilharmonie", "zebra": "zebraschiff"}.get(folge, folge)
    d = [p for p in HIER.glob("folge*-*") if p.name.endswith(folge)] if folge else []
    if not d:
        return "", "", None
    s = d[0] / "stimme" / "stimme.json"
    fak = d[0] / "plan.md"
    t = ""
    if s.exists():
        j = json.load(open(s))
        if j.get("durchgehend"):
            t = "\n".join("%.1f s: %s" % (z["start"], z["text"]) for z in j["zeilen"])
        else:
            t = "\n".join(z["text"] for z in j["zeilen"])
    return t, (open(fak).read() if fak.exists() else ""), d[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--folge", default="")
    ap.add_argument("--fakten", default="")
    ap.add_argument("--vorbild", default=os.environ.get("JURY_VORBILD", ""))
    ap.add_argument("--ohne-stimme", action="store_true")
    ap.add_argument("--aus", default="")
    ap.add_argument("--kurz", action="store_true", help="nur Technik, Regie und Nörgler")
    ap.add_argument("--hinweis", default="", help="Zusatz für alle Prüfer, z. B. „Vorab-Film aus Standbildern, Ruckeln ist kein Fehler“")
    ap.add_argument("--rollen", default="", help="nur diese Prüfer, z. B. zuschauer,noergler (ausgefallene nachholen)")
    arg = ap.parse_args()
    aus = Path(arg.aus or (str(arg.video)[:-4] + "_jury"))
    aus.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    texte, fakten, _ = text_mit_zeiten(arg.folge)
    if arg.fakten:
        fakten = open(arg.fakten).read()
    with cf.ThreadPoolExecutor(8) as ex:
        fk = ex.submit(klein, arg.video, aus / "klein.mp4")
        fv = ex.submit(klein, arg.vorbild, aus / "vorbild.mp4", 480, "700k", 40) if arg.vorbild else None
        ft = ex.submit(technik, arg.video, arg.ohne_stimme)
        kl, vb = fk.result(), fv.result() if fv else None
        rollen = arg.rollen.split(",") if arg.rollen else ["regie", "noergler"] if arg.kurz else list(ROLLEN)
        fu = {r: ex.submit(pruefer, r, kl, arg, texte, fakten, vb) for r in rollen}
        T = ft.result()
        U = {}
        for r, f in fu.items():
            try:
                U[r] = f.result()
                print("  Prüfer %-10s %s Punkte  (%.0f s, %s)" % (r, U[r] and U[r]["note"], time.time() - t0, U[r] and U[r]["modell"]), file=sys.stderr, flush=True)
            except Exception as e:
                print("Prüfer %s ausgefallen: %s" % (r, str(e)[:100]), flush=True)
        U = {r: u for r, u in U.items() if u}
        P = []
        for r, u in U.items():
            for p in u["punkte"]:
                p["von"] = [r]
                p["zeit"] = sekunde(p["zeit"], T["dauer"])
                P.append(p)
        P = zusammenlegen(P)
        ernst = [p for p in P if p["schwere"] >= 2][:18]
        klein_ = [p for p in P if p not in ernst]
        ernst = list(ex.map(lambda p: gegenprobe(arg.video, kl, p, texte, T["dauer"], (OHNE if arg.ohne_stimme else "") + (" HINWEIS: " + arg.hinweis if arg.hinweis else "")), ernst))
    ja = [p for p in ernst if p["probe"]["stimmt"] and p["probe"]["sicherheit"] >= 60]
    ja.sort(key=lambda p: (-p["probe"]["schwere"], p["zeit"]))
    nein = [p for p in ernst if p not in ja]
    note = sum(u["note"] for u in U.values()) / max(1, len(U))
    for r, u in U.items():
        u["soll"] = SOLL.get((u.get("modell"), r), SOLL_SONST)
    vorsprung = sum(u["note"] - u["soll"] for u in U.values()) / max(1, len(U))
    schwer = [p for p in ja if p["probe"]["schwere"] >= 3]
    gut = T["ok"] and not schwer and vorsprung >= -2 and len(U) >= (1 if arg.rollen else 2 if arg.kurz else 5)
    json.dump(dict(video=str(arg.video), urteil="HOCHLADEN" if gut else "NACHBESSERN", note=round(note, 1), vorsprung=round(vorsprung, 1), technik=T, pruefer=U, bestaetigt=ja, verworfen=nein, kleinigkeiten=klein_),
              open(aus / "jury.json", "w"), ensure_ascii=False, indent=1)
    z = ["# Jury: %s" % Path(arg.video).name, "", "**%s** · Note %.0f von 100 (%+.0f gegenüber dem Soll der viralen Vorbilder) · %d Prüfer · %.0f s" % ("HOCHLADEN" if gut else "NACHBESSERN", note, vorsprung, len(U), time.time() - t0), "", "## Technik", ""]
    z += ["- %s %s" % ("ok" if p["ok"] else "**FEHLER**", p["text"]) for p in T["punkte"]]
    z += ["", "## Prüfer", "", "| Prüfer | Note | Soll | hochladen | Urteil |", "|---|---|---|---|---|"] + ["| %s | %d | %d | %s | %s |" % (r, u["note"], u["soll"], "ja" if u["hochladen"] else "nein", u["satz"].replace("|", "/")) for r, u in U.items()]
    z += ["", "## Bestätigte Fehler", ""] + (["- **%.1f s** (Schwere %d, %s): %s → %s _(Gegenprobe: %s)_" % (p["zeit"], p["probe"]["schwere"], "+".join(p["von"]), p["was"], p["vorschlag"], p["probe"]["begruendung"]) for p in ja] or ["keine"])
    z += ["", "## Kleinigkeiten", ""] + (["- %.1f s (%s): %s → %s" % (p["zeit"], "+".join(p["von"]), p["was"], p["vorschlag"]) for p in sorted(klein_, key=lambda p: p["zeit"])] or ["keine"])
    z += ["", "## Verworfen (Gegenprobe sagt nein)", ""] + (["- %.1f s (%s): %s – %s" % (p["zeit"], "+".join(p["von"]), p["was"], p["probe"]["begruendung"]) for p in nein] or ["keine"])
    z += ["", "## Gut", ""] + ["- %s (%s)" % (g, r) for r, u in U.items() for g in u["gut"][:3]]
    open(aus / "jury.md", "w").write("\n".join(z) + "\n")
    stellen_bogen(arg.video, ja, aus / "stellen.jpg")
    print("\n".join(z))
    for f in ("klein.mp4", "vorbild.mp4"):
        if (aus / f).exists():
            os.remove(aus / f)
    return 0 if gut else 2


if __name__ == "__main__":
    sys.exit(main())
