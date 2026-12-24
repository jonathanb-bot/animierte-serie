#!/usr/bin/env python3
"""Lange Querformat-Videos (Jonathan 17.11., Issue #37) auf YouTube einplanen.

Aufruf:  TAEGLICH_TRAILER=<Attributionszeilen> python quer/veroeffentlichen.py q01 [--en] [--probe]

- Video: GitHub-Release `quer-q01` bzw. `quer-q01-en` (ab q03 im 3D-Stil: Workflow „Querformat 3D rendern“
  `block-quer-rendern.yml`, vorher „Querformat rendern (lange Videos)“), wird vorher
  heruntergeladen und geprüft (Ton = Bild, Lautheit, 1920×1080 oder 2560×1440, 7–14 min, erstes Bild nicht schwarz).
- Termin: nächster freier Donnerstag 17:00 oder Sonntag 9:00 (2 lange Videos pro Woche, Zahlen vom 23.12.; andere Tage nur mit --tag, Uhrzeit änderbar mit --uhr), Englisch 23:30 (US-Nachmittag), jeweils ±30 min gestreut (Issue #26).
- Serie `quer` / `quer-en`: getrennt von der Analyse der Kurzvideos (Jonathan 17.11.: „extern von Analyse“).
- Metadaten aus `quer/folgen.json` (titel, beschreibung, tags; englisch unter `en`).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "taeglich"))
import veroeffentlichen as V  # noqa: E402
sys.path.insert(0, str(ROOT / "quer"))
from kapitel import kapitel  # noqa: E402

REPO = "jonathanb-bot/animierte-serie"
TAGE = (3, 6)  # Donnerstag + Sonntag (23.12., quer/FORMAT-3D.md → „Takt“)
STAERKSTE = "https://youtu.be/Qm7N0_U6aAE"  # q03, bisher stärkste lange Folge – bei neuem Spitzenreiter ändern
UHR = {"de": (17, 0), "en": (23, 30)}
# Jonathan 21.12. (YT-Studio-Echtzeit 48 h): Zuschauer aktiv ca. 7–20 Uhr, Werktag vormittags schwach (Schule), Wochenende den ganzen Tag stark,
# nach 21 Uhr fast nichts. vidIQ 23.12. (deutsche lange Videos): So 9 Uhr und Do 17 Uhr am besten, Mi/Di am schwächsten.
def uhr(sprache: str, tag: dt.date) -> tuple:
    if sprache != "de": return UHR[sprache]
    return {3: (17, 0), 6: (9, 0), 5: (11, 0)}.get(tag.weekday(), (16, 0))


def release_url(rid: str) -> str:
    return f"https://github.com/{REPO}/releases/download/{rid}/{rid}.mp4"


def laden(url: str, ziel: Path) -> None:
    with urllib.request.urlopen(url) as r, open(ziel, "wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            f.write(b)


def pruefen(datei: Path) -> dict:
    erg = V.pruefe(datei, max_dauer=14 * 60, min_dauer=7 * 60)
    info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                           "-of", "csv=p=0", str(datei)], capture_output=True, text=True).stdout.strip()
    w, h = (int(x) for x in info.split(",")[:2])
    if erg.get("ok") and w <= h:
        erg = {**erg, "ok": False, "grund": f"kein Querformat ({w}×{h})"}
    erg["format"] = f"{w}x{h}"
    return erg


def naechster_termin(posts: list, sprache: str, serie: str) -> dt.datetime:
    jetzt = dt.datetime.now(V.BERLIN).replace(tzinfo=None)
    belegt = {p["zeit"][:10] for p in posts if p.get("serie") == serie}
    tag = jetzt.date()
    while True:
        h, m = uhr(sprache, tag); z = dt.datetime.combine(tag, dt.time(h, m))
        if tag.weekday() in TAGE and z > jetzt + dt.timedelta(hours=2) and tag.isoformat() not in belegt:
            return z
        tag += dt.timedelta(days=1)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folge", help="z. B. q01")
    ap.add_argument("--en", action="store_true", help="englische Fassung (YouTube englisch, 3. Zernio-Konto)")
    ap.add_argument("--probe", action="store_true", help="alles prüfen, nichts pushen")
    ap.add_argument("--tag", help="fester Tag JJJJ-MM-TT statt nächster freier Donnerstag/Sonntag")
    ap.add_argument("--uhr", help="feste Uhrzeit HH:MM, nur mit --tag (z. B. Silvester 11:00); wird weiter ±30 min gestreut")
    ap.add_argument("--release", help="Video aus einem anderen Release nehmen, z. B. quer-w01f nach block/bilder_ersetzen.py (Workflow „Einzelne Bilder ersetzen“); sonst quer-<folge>")
    a = ap.parse_args(argv)

    meta_all = json.loads((ROOT / "quer" / "folgen.json").read_text(encoding="utf-8"))
    meta = next((f for f in meta_all["folgen"] if f["id"] == a.folge), None)
    if not meta:
        print(f"{a.folge} fehlt in quer/folgen.json"); return 1
    sprache = "en" if a.en else "de"
    m = meta["en"] if a.en else meta
    for feld in ("titel", "beschreibung", "tags"):
        if not m.get(feld):
            print(f"Feld „{feld}“ fehlt ({sprache})"); return 1
    rid = f"quer-{a.folge}" + ("-en" if a.en else "")
    url = release_url(a.release or rid)   # 24.12.: --release für geflickte Fassungen (wie q06 → quer-q06g)

    with tempfile.TemporaryDirectory() as tmp:
        datei = Path(tmp) / f"{rid}.mp4"
        try:
            laden(url, datei)
        except Exception as e:  # noqa: BLE001
            print(f"NICHT eingeplant: Release {rid} nicht abrufbar ({e})"); return 1
        erg = pruefen(datei)
    print(f"{rid}: {json.dumps(erg, ensure_ascii=False)}")
    if not erg.get("ok"):
        print(f"NICHT eingeplant: {erg.get('grund')}"); return 1

    # Thumbnail (Jonathan 16.12.: „immer bei den langen Videos ein Thumbnail, interessant, spannend, passend“) – Pflicht.
    # Gebaut mit block/thumbnail.cjs + block/thumbnail.py → block/quer-qNN/thumbnail.jpg (englisch thumbnail_en.jpg).
    thumb = ROOT / "block" / f"quer-{a.folge}" / ("thumbnail_en.jpg" if a.en else "thumbnail.jpg")
    vorlage = ROOT / "quer" / "thumbnails" / f"{a.folge}.jpg"   # Jonathans fertiges Bild (ChatGPT) hat Vorrang
    if not a.en and vorlage.exists() and thumb.parent.exists():
        thumb.write_bytes(vorlage.read_bytes())
    if not thumb.exists():
        print(f"NICHT eingeplant: Thumbnail fehlt ({thumb.relative_to(ROOT)}) – erst mit block/thumbnail.cjs + thumbnail.py bauen"); return 1
    from PIL import Image
    with Image.open(thumb) as im:
        if im.size != (1280, 720) or thumb.stat().st_size >= 2_000_000:
            print(f"NICHT eingeplant: Thumbnail muss 1280×720 und unter 2 MB sein ({im.size}, {thumb.stat().st_size // 1024} KB)"); return 1
    thumb_url = f"https://raw.githubusercontent.com/jonathanb-bot/animierte-serie/youtube-upload/quer-thumbs/{rid}.jpg"
    yu = V.klonen("youtube-upload", ["/quer-thumbs/"], "youtube-upload-thumbs")
    (yu / "quer-thumbs").mkdir(exist_ok=True); import shutil; shutil.copy(thumb, yu / "quer-thumbs" / f"{rid}.jpg")
    V.lauf("git", "add", "-A", cwd=yu)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=yu).returncode:
        V.lauf("git", "commit", "-q", "-m", V.commit_text(f"Thumbnail {rid}"), cwd=yu)
        if not a.probe:
            V.pushen(yu, "youtube-upload"); V.warten_auf_raw(thumb_url, thumb.stat().st_size)

    repo_main = V.klonen("main", ["/posten/"], "main")
    plan_datei = repo_main / "posten" / "plan.json"
    plan = json.loads(plan_datei.read_text(encoding="utf-8"))
    pid = f"quer-yt-{a.folge}" + ("-en" if a.en else "")
    if any(p["id"] == pid for p in plan["posts"]):
        print(f"{pid} steht schon im Plan."); return 0
    serie = "quer-en" if a.en else "quer"
    if a.tag:
        h, mi = map(int, a.uhr.split(":")) if a.uhr else uhr(sprache, dt.date.fromisoformat(a.tag))
        basis = dt.datetime.combine(dt.date.fromisoformat(a.tag), dt.time(h, mi))
        if basis < dt.datetime.now(V.BERLIN).replace(tzinfo=None) + dt.timedelta(hours=2):
            print(f"NICHT eingeplant: Tag {a.tag} liegt zu nah oder in der Vergangenheit"); return 1
    else:
        basis = naechster_termin(plan["posts"], sprache, serie)
    zeit = V.streuen(basis)
    if a.en:  # nie vor dem deutschen Gegenstück
        de = next((p for p in plan["posts"] if p["id"] == f"quer-yt-{a.folge}"), None)
        if de and zeit.isoformat() < de["zeit"]:
            zeit = dt.datetime.fromisoformat(de["zeit"]) + dt.timedelta(hours=6)
    post = {"id": pid, "platform": "youtube", "zeit": zeit.strftime("%Y-%m-%dT%H:%M:00"), "serie": serie, "video": url,
            "titel": m["titel"][:100], "tags": m["tags"], "thumbnail": thumb_url,
            "text": m["beschreibung"] + ("\n\nChapters:\n" if a.en else "\n\nKapitel:\n") + "\n".join(kapitel(rid)) + ("\n\nSubscribe for the next story." if a.en else f"\n\nWeiterschauen: {STAERKSTE}\n\nAbonnier den Kanal für die nächste Geschichte.")}
    if a.en:
        post["konto"] = "zernio:3"
    plan["posts"].append(post)
    plan_datei.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    V.lauf("git", "add", "posten/plan.json", cwd=repo_main)
    V.lauf("git", "commit", "-q", "-m", V.commit_text(f"Querformat {rid} einplanen: {m['titel'][:60]}"), cwd=repo_main)
    print(f"  {pid}: {post['zeit']}  {url}")
    if a.probe:
        print("(Probe) nicht gepusht"); return 0
    V.pushen(repo_main, "main")
    print("Plan gepusht – der Workflow „Posts einplanen“ plant bei Zernio ein. Im Log auf ✓ prüfen.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
