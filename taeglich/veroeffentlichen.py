"""Ein fertig gerendertes Kurzvideo veröffentlichen: Lautheit angleichen, prüfen, auf `youtube-upload` ablegen,
TikTok + Instagram + YouTube in `posten/plan.json` auf `main` eintragen (GitHub plant dann über Zernio ein).

    python taeglich/veroeffentlichen.py video-001 --zeit 2026-11-01T18:00            # YouTube automatisch 30 min später
    python taeglich/veroeffentlichen.py video-001 --zeit 2026-11-01T18:00 --probe    # alles prüfen, nichts pushen
    python taeglich/veroeffentlichen.py nische-n001 --zeit 2026-11-22T19:00 --insta-zeit 2026-11-22T12:00 --yt-zeit 2026-11-22T17:30
    python taeglich/veroeffentlichen.py nische-n001 --englisch --zeit 2026-11-23T01:00 --insta-zeit 2026-11-22T22:00 --yt-zeit 2026-11-22T23:30

Voraussetzungen:
- `ausgabe/taeglich-video-001.mp4` ist gerendert (`node render.mjs taeglich/episoden/video-001.txt`).
- `taeglich/verlauf.json` hat einen Eintrag mit "id": "video-001" (titel, beschreibung, hashtags, tags, emoji …).

Prüfung wie überall im Projekt (Jonathans feste Vorgabe): Tonspur da, so lang wie das Bild (±0,5 s), Stimme hörbar
(> −24 LUFS). Dazu hier: höchstens 89 s (darunter ein Post auf jeder Plattform). Lautheit wird auf −15 LUFS gebracht.
Optional hängt die Umgebungsvariable TAEGLICH_TRAILER (z. B. Co-Authored-By-Zeilen) an jede Commit-Nachricht.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/jonathanb-bot/animierte-serie"
TITEL_RAW = "https://raw.githubusercontent.com/jonathanb-bot/animierte-serie/youtube-upload/taeglich/titel/{id}.jpg"
RAW = "https://raw.githubusercontent.com/jonathanb-bot/animierte-serie/youtube-upload/taeglich/{id}.mp4"
ZIEL_LUFS = -15.0
MAX_DAUER = 89.0
BERLIN = ZoneInfo("Europe/Berlin")
VERLAUF = ROOT / "taeglich" / "verlauf.json"
KURZ = {"tiktok": "tiktok", "instagram": "insta", "youtube": "yt"}
ARBEIT = Path(os.environ.get("TAEGLICH_ARBEIT") or tempfile.gettempdir()) / "taeglich-veroeffentlichen"


def lauf(*cmd, cwd=None, check=True) -> str:
    r = subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=True)
    if check and r.returncode:
        raise RuntimeError(f"{' '.join(map(str, cmd))} → {r.returncode}\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
    return r.stdout.strip()


def commit_text(titel: str) -> str:
    t = os.environ.get("TAEGLICH_TRAILER", "").strip()
    return titel + ("\n\n" + t if t else "")


def dauer(f: Path, s: str) -> float:
    out = lauf("ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", f, check=False)
    # nur die erste Zahl: neuere ffmpeg-Versionen (GitHub-Render) hängen ein leeres Feld an („75.78,“)
    zahl = out.strip().splitlines()[0].split(",")[0].strip() if out and out.strip() else ""
    return float(zahl) if zahl else 0.0


def lufs(f: Path) -> float | None:
    err = subprocess.run(["ffmpeg", "-nostats", "-i", str(f), "-map", "0:a:0", "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.search(r"I:\s+(-?[\d.]+) LUFS\s*\n\s*Threshold", err)
    return float(m.group(1)) if m else None


def spitzenpegel(f: Path) -> float | None:
    """Höchster Abtastwert der Tonspur in dBFS (für die feste Verstärkung ohne Begrenzer, Issue #41)."""
    err = subprocess.run(["ffmpeg", "-nostats", "-i", str(f), "-map", "0:a:0", "-af", "volumedetect", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.search(r"max_volume:\s+(-?[\d.]+) dB", err)
    return float(m.group(1)) if m else None


def helligkeit_start(f: Path) -> float | None:
    """Mittlere Helligkeit (0–255) des ersten Bildes (Jonathan 6./7.11.: das erste Bild darf nie schwarz sein)."""
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-frames:v", "1", "-vf", "scale=90:160,format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    return sum(out) / len(out) if out else None


MIN_HELL_START = 12  # wie taeglich/kontrolle.py („erstes Bild schwarz“)


def pruefe(f: Path, max_dauer: float = MAX_DAUER, min_dauer: float = 0.0) -> dict:
    """Gleiche Regel wie pruefen.py auf youtube-upload, dazu die Höchstdauer."""
    v, a = dauer(f, "v:0"), dauer(f, "a:0")
    l = lufs(f) if a else None
    grund = None
    if not v: grund = "keine Bildspur"
    elif not a: grund = "keine Tonspur"
    elif abs(v - a) > 0.5: grund = "Ton und Bild unterschiedlich lang"
    elif l is None: grund = "Lautheit nicht messbar"
    elif l < -24: grund = "zu leise, Stimme fehlt vermutlich"
    elif v > max_dauer: grund = f"zu lang ({v:.1f} s, höchstens {max_dauer:.0f} s)"
    elif (h := helligkeit_start(f)) is not None and h < MIN_HELL_START:
        grund = f"erstes Bild schwarz (Helligkeit {h:.0f}, mindestens {MIN_HELL_START}) – `@einblenden aus` im Drehbuchkopf"
    elif v < min_dauer: grund = f"zu kurz ({v:.1f} s, mindestens {min_dauer:.0f} s – Videos müssen über 1 Minute sein)"
    return {"ok": grund is None, "bild_s": round(v, 2), "ton_s": round(a, 2), "lufs": l, **({"grund": grund} if grund else {})}


def angleichen(roh: Path, ziel: Path) -> None:
    """Ton auf −15 LUFS bringen (Bild unverändert kopiert)."""
    l = lufs(roh)
    if l is None:
        raise RuntimeError("Lautheit des gerenderten Videos nicht messbar – fehlt die Tonspur?")
    gain = max(-6.0, min(8.0, ZIEL_LUFS - l))
    # Issue #41 (Jonathan 24.11.): kein Begrenzer – nur ein fester Faktor; würde die Spitze über −1 dBFS gehen, bleibt es lieber leiser.
    spitze = spitzenpegel(roh)
    if spitze is not None and spitze + gain > -1.0:
        gain = -1.0 - spitze
    lauf("ffmpeg", "-y", "-v", "error", "-i", roh, "-c:v", "copy", "-af", f"volume={gain:.2f}dB",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", ziel)
    print(f"Lautheit: {l:.1f} → {lufs(ziel):.1f} LUFS")


def pushen(repo: Path, branch: str) -> None:
    for i, warte in enumerate([0, 2, 4, 8, 16]):
        if warte:
            time.sleep(warte)
        lauf("git", "pull", "-q", "--rebase", "origin", branch, cwd=repo, check=False)
        r = subprocess.run(["git", "push", "-q", "origin", f"HEAD:{branch}"], cwd=repo, capture_output=True, text=True)
        if not r.returncode:
            return
        print(f"  Push nach {branch} fehlgeschlagen (Versuch {i + 1}): {r.stderr.strip()[-300:]}")
    raise RuntimeError(f"Push nach {branch} nicht möglich")


def klonen(branch: str, pfade: list[str], name: str) -> Path:
    """Nur die nötigen Dateien eines Branches holen (Teil-Klon, die Videos bleiben auf dem Server)."""
    ziel = ARBEIT / name
    shutil.rmtree(ziel, ignore_errors=True)
    ziel.parent.mkdir(parents=True, exist_ok=True)
    lauf("git", "clone", "-q", "--filter=blob:none", "--no-checkout", "--depth", "1", "--single-branch", "--branch", branch, REPO, ziel)
    lauf("git", "sparse-checkout", "set", "--no-cone", *pfade, cwd=ziel)
    lauf("git", "checkout", "-q", branch, cwd=ziel)
    for k, v in (("user.name", "Claude"), ("user.email", "noreply@anthropic.com")):
        if not lauf("git", "config", k, cwd=ziel, check=False):
            lauf("git", "config", k, v, cwd=ziel)
    return ziel


def titelbild(vid: str) -> Path | None:
    """Titelbild einer Blockstadt-Kurzfolge (Jonathan 23.12.): block/folge-NN/titelbild.jpg (1080×1920), englisch titelbild_en.jpg."""
    if m := re.fullmatch(r"baugeschichte-(bau\d+)(-en)?", vid):   # Baugeschichten (Issue #69): Titelbild liegt beim Plan der Folge
        folge = next((f for f in json.loads((ROOT / "baugeschichten" / "folgen.json").read_text(encoding="utf-8")) if f["id"] == m[1]), {})
        f = (ROOT / folge["plan"]).with_name(f"titelbild{'_en' if m[2] else ''}.jpg") if folge.get("plan") else None
        return f if f and f.exists() else None
    m = re.fullmatch(r"block-b(\d+)(-en)?", vid)
    f = ROOT / "block" / f"folge-{m[1]}" / f"titelbild{'_en' if m[2] else ''}.jpg" if m else None
    return f if f and f.exists() else None


def ablegen(vid: str, datei: Path, ergebnis: dict, eintrag: dict, probe: bool) -> None:
    yu = klonen("youtube-upload", ["/geprueft.json", "/pruefen.py", "/README.md"], "youtube-upload")   # ohne /taeglich/: sonst lädt git alle alten Videos (22.12.)
    (yu / "taeglich").mkdir(exist_ok=True)
    shutil.copy(datei, yu / "taeglich" / f"{vid}.mp4")
    g = json.loads((yu / "geprueft.json").read_text(encoding="utf-8"))
    g.setdefault("dateien", {})[f"taeglich/{vid}.mp4"] = ergebnis
    g.setdefault("taeglich", {})[vid] = {"titel": eintrag["titel"], "datei": f"taeglich/{vid}.mp4"}
    (yu / "geprueft.json").write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    # pruefen.py soll die Kurzvideos bei einem kompletten Lauf mitprüfen (einmalig ergänzen)
    pp = (yu / "pruefen.py").read_text(encoding="utf-8")
    if '"taeglich"' not in pp:
        pp = pp.replace('+ sorted((ROOT / "24-stock-kurz").glob("*.mp4")):',
                        '+ sorted((ROOT / "24-stock-kurz").glob("*.mp4")) + sorted((ROOT / "taeglich").glob("*.mp4")):')
        (yu / "pruefen.py").write_text(pp, encoding="utf-8")
    if tb := titelbild(vid):
        (yu / "taeglich" / "titel").mkdir(exist_ok=True); shutil.copy(tb, yu / "taeglich" / "titel" / f"{vid}.jpg")
        lauf("git", "add", "--sparse", f"taeglich/titel/{vid}.jpg", cwd=yu)
    lauf("git", "add", "--sparse", f"taeglich/{vid}.mp4", "geprueft.json", "pruefen.py", cwd=yu)
    # liegt das Video schon unverändert dort (z. B. TikTok und Instagram/YouTube getrennt eingeplant, 8.11.), nichts committen
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=yu).returncode == 0:
        print(f"youtube-upload/taeglich/{vid}.mp4 liegt schon unverändert da")
        return
    lauf("git", "commit", "-q", "-m", commit_text(f"Kurzvideo {vid}: {eintrag['titel']} (geprüft: {ergebnis['lufs']} LUFS, {ergebnis['bild_s']} s)"), cwd=yu)
    if probe:
        print("(Probe) youtube-upload: Commit vorbereitet, nicht gepusht")
        return
    pushen(yu, "youtube-upload")
    print(f"Abgelegt: youtube-upload/taeglich/{vid}.mp4")


def warten_auf_raw(url: str, groesse: int, max_s=600) -> None:
    t0 = time.time()
    while time.time() - t0 < max_s:
        try:
            req = urllib.request.Request(url, method="HEAD")
            with urllib.request.urlopen(req, timeout=30) as r:
                if int(r.headers.get("Content-Length", 0)) == groesse:
                    print(f"Video abrufbar: {url}")
                    return
        except Exception:
            pass
        time.sleep(15)
    raise RuntimeError(f"Video nach {max_s} s noch nicht unter {url} abrufbar")


def freie_zeit(posts: list, loeschen: set, platform: str, zeit: dt.datetime, konto: str | None = None) -> dt.datetime:
    """Keine zwei Posts desselben Kontos innerhalb von 30 Minuten: sonst in 30-Minuten-Schritten nach hinten."""
    belegt = [dt.datetime.fromisoformat(p["zeit"]) for p in posts
              if p["platform"] == platform and p["id"] not in loeschen and p.get("konto") == konto]
    while any(abs((zeit - b).total_seconds()) < 1800 for b in belegt):
        zeit += dt.timedelta(minutes=30)
    return zeit


# Zufällige Uhrzeiten (Jonathans Vorgabe 5.11.): jeder Post weicht 0–30 Minuten vom Takt ab,
# mal früher, mal später, damit nicht jeden Tag exakt dieselben Uhrzeiten laufen.
STREUUNG_MIN = 30
_zufall = random.SystemRandom()


# Issue #38 Punkt 6 (Jonathan 20.11., gilt seit der Auswertung 21.11.): höchstens 2 Hashtags pro Post,
# beide passend zum Inhalt, kein #fyp/#viral/#reels/#shorts. Bereits eingeplante Posts bleiben, wie sie sind.
ALLGEMEINE_TAGS = {"#fyp", "#foryou", "#fy", "#viral", "#trending", "#reels", "#shorts", "#deutsch", "#english",
                   "#story", "#storytime", "#serie", "#series", "#fortsetzung"}


def zwei_hashtags(tags) -> str:
    """Höchstens 2 inhaltlich passende Hashtags (Reihenfolge aus der Liste, allgemeine werden übersprungen)."""
    gut = []
    for t in tags or []:
        t = t if t.startswith("#") else f"#{t}"
        if t.lower() not in ALLGEMEINE_TAGS and t.lower() not in (g.lower() for g in gut):
            gut.append(t)
    if len(gut) < 2 and "#animation" not in gut:
        gut.append("#animation")
    return " ".join(gut[:2])


def streuen(z: dt.datetime, frueh: dt.datetime | None = None) -> dt.datetime:
    """Takt-Zeit `z` um zufällig −30 … +30 Minuten verschieben (nie vor `frueh`)."""
    # nie 0: kein Post genau zur Takt-Zeit (Issue #26; 6.11. lag yt-s01-f10-v2 so exakt auf 20:30)
    versatz = _zufall.choice([m for m in range(-STREUUNG_MIN, STREUUNG_MIN + 1) if m])
    neu = z + dt.timedelta(minutes=versatz)
    if frueh and neu < frueh:
        neu = frueh if frueh != z else frueh + dt.timedelta(minutes=_zufall.randint(1, STREUUNG_MIN))
    return neu


# Englische Konten (wie staffel_englisch.py): TikTok @storys4you_eng (2. Zernio-Konto), Instagram/YouTube im 3. Konto
YT_KONTO = None   # deutsches YouTube-Konto für neue Folgen (None = Standard: 2. Zernio-Konto)
KONTEN_EN = {"tiktok": "storys4you_eng", "instagram": "zernio:3", "youtube": "zernio:3"}


def ki_satz(text: str, englisch: bool = False) -> str:
    """YouTube: KI-Label bleibt aus, dafür steht dieser Satz in jeder Beschreibung (taeglich/wachstum.md Punkt 8, #68)."""
    satz = "Made with AI assistance." if englisch else "Mit KI-Unterstützung erstellt."
    return "" if satz in text else satz + "\n"


def einplanen(vid: str, eintrag: dict, zeit: dt.datetime, yt_zeit: dt.datetime, url: str, probe: bool,
              endung: str = "", plattformen: tuple = ("tiktok", "instagram", "youtube"),
              insta_zeit: dt.datetime | None = None, englisch: bool = False) -> dict:
    nr = vid.removesuffix("-en").split("-")[-1]
    repo_main = klonen("main", ["/posten/"], "main")
    plan_datei = repo_main / "posten" / "plan.json"
    plan = json.loads(plan_datei.read_text(encoding="utf-8"))
    loeschen = set(plan.get("loeschen") or [])
    ids = {p["id"] for p in plan["posts"]}
    titel, em = eintrag["titel"], eintrag.get("emoji", "")
    tags_txt = zwei_hashtags(eintrag.get("hashtags"))
    kopf = f"{titel} {em}".strip()
    neu = []
    for platform, z in (("tiktok", zeit), ("instagram", insta_zeit or zeit), ("youtube", yt_zeit)):
        if platform not in plattformen:
            continue
        pid = f"taeglich-{KURZ[platform]}-{'en-' if englisch else ''}{nr}{endung}"
        if pid in ids:
            print(f"{pid} steht schon im Plan – übersprungen")
            continue
        konto = KONTEN_EN[platform] if englisch else (YT_KONTO if platform == "youtube" and YT_KONTO else None)
        z = streuen(freie_zeit(plan["posts"], loeschen, platform, z, konto))
        post = {"id": pid, "platform": platform, "zeit": z.strftime("%Y-%m-%dT%H:%M:00"),
                "serie": "taeglich-en" if englisch else "taeglich", "video": url}
        if titelbild(vid):
            post["thumbnail"] = TITEL_RAW.format(id=vid)
        if konto and not englisch:
            post["konto"] = konto   # eigener YouTube-Kanal (--yt-konto, Jonathan 24.11.)
        if englisch:
            post["konto"] = konto
            if platform == "youtube":
                post["titel"] = kopf[:100]
                post["tags"] = (eintrag.get("tags") or ["animation", "story"]) + ["shorts"]
                post["text"] = f"{eintrag['beschreibung']}\n{ki_satz(eintrag['beschreibung'], True)}Subscribe for the next story!\n\n{tags_txt}"
            else:
                post["text"] = f"{kopf}\n{eintrag['beschreibung']}\n{'Follow for the next story!' if platform == 'tiktok' else ''}\n\n{tags_txt}".replace("\n\n\n", "\n\n")
        elif platform == "tiktok":
            post["text"] = f"{kopf}\n{eintrag['beschreibung']}\n{'Folg mir, dann verpasst du keine Geschichte!' if endung else 'Folg mir für die nächste Geschichte!'}\n\n{tags_txt}"
        elif platform == "instagram":
            post["text"] = f"{kopf}\n{eintrag['beschreibung']}\n\n{tags_txt}"
        else:
            post["titel"] = kopf[:100]
            post["tags"] = (eintrag.get("tags") or ["animation", "story"]) + ["shorts"]
            post["text"] = f"{eintrag['beschreibung']}\n{ki_satz(eintrag['beschreibung'])}Abonnieren für die nächste Geschichte!\n\n{tags_txt}"
        plan["posts"].append(post)
        neu.append(post)
    if not neu:
        return {}
    plan_datei.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    lauf("git", "add", "posten/plan.json", cwd=repo_main)
    lauf("git", "commit", "-q", "-m", commit_text(f"Kurzvideo {vid} einplanen: {titel}"), cwd=repo_main)
    for p in neu:
        print(f"  {p['id']}: {p['zeit']}")
    if probe:
        print("(Probe) main: Commit vorbereitet, nicht gepusht")
    else:
        pushen(repo_main, "main")
        print("Plan gepusht – der Workflow „Posts einplanen“ prüft das Video und plant bei Zernio ein.")
    return {p["platform"]: p["zeit"] for p in neu}


def austauschen(url: str, probe: bool) -> int:
    """Neue Fassung für alle noch offenen Posts mit diesem Video: „fassung“ erhöhen, zernio.mjs löscht den alten Termin und plant neu ein."""
    repo_main = klonen("main", ["/posten/"], "main")
    datei = repo_main / "posten" / "plan.json"
    plan = json.loads(datei.read_text(encoding="utf-8"))
    bald = (dt.datetime.now(BERLIN).replace(tzinfo=None) + dt.timedelta(minutes=30)).isoformat()[:16]
    neu = [p for p in plan["posts"] if p.get("video") == url and p["zeit"][:16] > bald and p["id"] not in (plan.get("loeschen") or [])]
    if not neu:
        print("Kein offener Post mit diesem Video"); return 1
    for p in neu:
        p["fassung"] = p.get("fassung", 1) + 1
        print(f"  {p['id']}: {p['zeit']} → Fassung {p['fassung']}")
    datei.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    lauf("git", "add", "posten/plan.json", cwd=repo_main)
    lauf("git", "commit", "-q", "-m", commit_text(f"Neue Fassung: {url.rsplit('/', 1)[-1]}"), cwd=repo_main)
    if not probe:
        pushen(repo_main, "main")
        print("Plan gepusht – „Posts einplanen“ tauscht die Termine bei Zernio aus.")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("id", help="z. B. video-001")
    ap.add_argument("--austauschen", action="store_true", help="schon eingeplante, noch nicht gepostete Folge: neu gerendertes Video einsetzen, Zeiten bleiben (23.12.)")
    ap.add_argument("--zeit", help="TikTok + Instagram, Europe/Berlin, z. B. 2026-11-01T18:00")
    ap.add_argument("--yt-zeit", help="YouTube (Standard: 30 Minuten nach --zeit)")
    ap.add_argument("--probe", action="store_true", help="alles prüfen und vorbereiten, aber nichts pushen")
    ap.add_argument("--ersetzen", metavar="SUFFIX", help="neu vertonte Fassung: neue Post-IDs mit -SUFFIX, Text leicht anders (5.11.)")
    ap.add_argument("--plattformen", default="tiktok,instagram,youtube", help="nur diese Plattformen, z. B. tiktok")
    ap.add_argument("--insta-zeit", help="Instagram zu einer eigenen Zeit (Standard: wie --zeit)")
    ap.add_argument("--max-dauer", type=float, default=MAX_DAUER,
                    help="Höchstdauer in s (Standard 89; Blockstadt-Test 23.11.: TikTok/Instagram dürfen länger sein, YouTube nicht)")
    ap.add_argument("--yt-konto", help="YouTube auf diesen Kanal (Zernio-Benutzername aus posten/konten.txt oder zernio:N), z. B. der neue Kanal ab 25.11.")
    ap.add_argument("--englisch", action="store_true",
                    help="englische Fassung: Video ausgabe/taeglich-<id>-en.mp4, Texte aus dem Eintrag → en, englische Konten")
    a = ap.parse_args(argv)
    if a.austauschen: a.zeit = "2099-01-01T00:00"   # Zeiten kommen aus dem Plan
    if not a.zeit: ap.error("--zeit fehlt")
    global YT_KONTO
    YT_KONTO = a.yt_konto or os.environ.get("YT_KONTO") or None

    verlauf = json.loads(VERLAUF.read_text(encoding="utf-8"))
    eintrag = next((e for e in verlauf["videos"] if e["id"] == a.id), None)
    if not eintrag:
        print(f"Kein Eintrag „{a.id}“ in {VERLAUF.relative_to(ROOT)}"); return 1
    if a.englisch:  # Texte der englischen Fassung stehen im Eintrag unter "en" (titel, beschreibung, hashtags, tags)
        if not eintrag.get("en"):
            print("Feld „en“ fehlt im Verlauf-Eintrag"); return 1
        eintrag_text = {**eintrag, **eintrag["en"]}
    else:
        eintrag_text = eintrag
    # Jonathan 1.1.2027: Beschreibungen kurz und knapp, Musik nie vermerken
    if eintrag_text.get("beschreibung"):
        kurz = re.sub(r"\s*\b(Musik|Music|Song):[^\n]*", "", eintrag_text["beschreibung"]).strip()
        eintrag_text = {**eintrag_text, "beschreibung": kurz}
        if len(kurz) > 200:
            print(f"Hinweis: Beschreibung hat {len(kurz)} Zeichen, höchstens 2 kurze Sätze (Regel vom 1.1.2027)")
    for feld in ("titel", "beschreibung", "hashtags"):
        if not eintrag_text.get(feld):
            print(f"Feld „{feld}“ fehlt im Verlauf-Eintrag"); return 1
    vid = f"{a.id}-en" if a.englisch else a.id
    insta_zeit = dt.datetime.fromisoformat(a.insta_zeit) if a.insta_zeit else None
    zeit = dt.datetime.fromisoformat(a.zeit)
    yt_zeit = dt.datetime.fromisoformat(a.yt_zeit) if a.yt_zeit else zeit + dt.timedelta(minutes=30)
    jetzt = dt.datetime.now(BERLIN).replace(tzinfo=None)
    if zeit < jetzt + dt.timedelta(minutes=20):
        print(f"--zeit {zeit} liegt zu nah oder in der Vergangenheit (jetzt {jetzt:%Y-%m-%d %H:%M})"); return 1

    roh = ROOT / "ausgabe" / f"taeglich-{vid}.mp4"
    if not roh.exists():
        print(f"{roh.relative_to(ROOT)} fehlt – erst rendern"); return 1
    fertig = ROOT / "ausgabe" / f"taeglich-{vid}-fertig.mp4"
    angleichen(roh, fertig)
    ergebnis = pruefe(fertig, max_dauer=a.max_dauer)
    if "youtube" in a.plattformen and ergebnis["bild_s"] > 89.5:
        print("YouTube erlaubt höchstens 90 s – für YouTube eine gekürzte Fassung einplanen"); return 1
    print("Prüfung:", json.dumps(ergebnis, ensure_ascii=False))
    if not ergebnis["ok"]:
        print("NICHT veröffentlicht – Prüfung fehlgeschlagen."); return 1

    ablegen(vid, fertig, ergebnis, eintrag_text, a.probe)
    url = RAW.format(id=vid)
    if not a.probe:
        warten_auf_raw(url, fertig.stat().st_size)
        if tb := titelbild(vid):
            warten_auf_raw(TITEL_RAW.format(id=vid), tb.stat().st_size)
    if a.austauschen:
        return austauschen(url, a.probe)
    geplant = einplanen(vid, eintrag_text, zeit, yt_zeit, url, a.probe, f"-{a.ersetzen}" if a.ersetzen else "",
                        tuple(a.plattformen.split(",")), insta_zeit, a.englisch)

    if not a.probe:
        ziel = eintrag["en"] if a.englisch else eintrag
        ziel["veroeffentlicht"] = {"video": url, "geplant": geplant, "lufs": ergebnis["lufs"], "dauer_s": ergebnis["bild_s"]}
        VERLAUF.write_text(json.dumps(verlauf, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("verlauf.json aktualisiert – jetzt den Branch „taeglich“ committen und pushen.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
