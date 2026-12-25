"""Poly Haven herunterladen (Jonathan 25.12.: „alles installieren“): HDRIs (Rundum-Licht), Texturen (Stein, Holz, Metall …) und Modelle.
Alles auf polyhaven.com ist CC0: frei, auch kommerziell, ohne Namensnennung. Jede Datei wird trotzdem in quellen.json vermerkt.

  python3 block/polyhaven.py suche hdris night          beliebteste Nacht-HDRIs (Kategorien englisch: night, sunrise-sunset, urban, indoor, studio …)
  python3 block/polyhaven.py suche textures rock        Texturen mit „rock“ im Namen oder in der Kategorie
  python3 block/polyhaven.py suche models crate         Modelle
  python3 block/polyhaven.py hdri moonless_golf 1k      → block/assets/polyhaven/hdri/moonless_golf_1k.hdr
  python3 block/polyhaven.py textur rock_ground 1k      → block/assets/polyhaven/texturen/rock_ground/… (Farbe, Normalen, Rauheit, AO)
  python3 block/polyhaven.py modell wooden_crate_01 1k  → block/assets/polyhaven/modelle/wooden_crate_01/… (glTF mit Texturen)
  python3 block/polyhaven.py panorama the_sky_is_on_fire  → Rundum-Bild als JPG (Vorlage für block/malen.py, nicht ins Repo)

In der Engine: block/polyhaven.js (ladeHDRI, ladeTextur, ladeModell). 1k reicht meist (Licht, Boden aus der Ferne), 2k für Nahaufnahmen.
Große Dateien (über 2k) nicht ins Repo legen."""
import hashlib, json, os, sys, time, urllib.request

API = "https://api.polyhaven.com"
HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, "assets", "polyhaven")
KOPF = {"User-Agent": "asset-fetcher/1.0 (three.js renderer)"}   # neutraler Name, keine persönlichen Angaben
KARTEN = {"Diffuse": "farbe", "nor_gl": "normal", "Rough": "rau", "AO": "ao", "Metal": "metall"}


def hole(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=KOPF), timeout=120) as r:
        return r.read()


def json_holen(pfad):
    return json.loads(hole(API + pfad))


def speichern(url, datei, md5=None):
    if os.path.exists(datei) and (md5 is None or hashlib.md5(open(datei, "rb").read()).hexdigest() == md5):
        return datei
    d = hole(url)
    if md5 and hashlib.md5(d).hexdigest() != md5:
        raise SystemExit(f"Prüfsumme falsch: {url}")
    os.makedirs(os.path.dirname(datei), exist_ok=True)
    open(datei, "wb").write(d)
    print(f"  {os.path.relpath(datei, HIER)}  ({len(d) / 1e6:.1f} MB)")
    return datei


def vermerken(aid, typ, dateien):
    q = os.path.join(ZIEL, "quellen.json")
    alle = json.load(open(q)) if os.path.exists(q) else {}
    info = json_holen(f"/info/{aid}"); alt = alle.get(aid, {})
    alle[aid] = {"name": info.get("name"), "typ": ", ".join(sorted(set(filter(None, [alt.get("typ"), typ])))), "autoren": list((info.get("authors") or {}).keys()),
                 "lizenz": "CC0 1.0 (Poly Haven)", "seite": f"https://polyhaven.com/a/{aid}",
                 "dateien": sorted(set(alt.get("dateien", [])) | {os.path.relpath(d, HIER) for d in dateien}), "geladen": time.strftime("%Y-%m-%d")}
    os.makedirs(ZIEL, exist_ok=True)
    json.dump(alle, open(q, "w"), ensure_ascii=False, indent=1)


def suche(typ, wort=""):
    d = json_holen(f"/assets?t={typ}")
    w = wort.lower()
    treffer = [(k, v) for k, v in d.items() if not w or w in k.lower() or w in (v.get("name") or "").lower() or any(w in c for c in v.get("categories", []))]
    for k, v in sorted(treffer, key=lambda kv: -kv[1].get("download_count", 0))[:25]:
        print(f"{k:32s} {v.get('name', '')[:30]:30s} {v.get('download_count', 0):>9,}  {', '.join(v.get('categories', [])[:5])}")
    print(f"{len(treffer)} Treffer")


def hdri(aid, res="1k"):
    f = json_holen(f"/files/{aid}")["hdri"][res]["hdr"]
    d = speichern(f["url"], os.path.join(ZIEL, "hdri", f"{aid}_{res}.hdr"), f.get("md5"))
    vermerken(aid, "hdri", [d])


def panorama(aid):
    """Das HDRI als fertig belichtetes JPG (Rundum-Bild) – Vorlage für gemalte Hintergründe (block/malen.py). Bleibt außerhalb des Repos."""
    f = json_holen(f"/files/{aid}")["tonemapped"]
    d = speichern(f["url"], os.path.join(ZIEL, "panorama", f"{aid}.jpg"), f.get("md5"))
    vermerken(aid, "panorama", [d])


def textur(aid, res="1k"):
    f = json_holen(f"/files/{aid}"); dateien = []
    for karte, name in KARTEN.items():
        if karte in f and res in f[karte]:
            x = f[karte][res]["jpg"]
            dateien.append(speichern(x["url"], os.path.join(ZIEL, "texturen", aid, f"{aid}_{name}_{res}.jpg"), x.get("md5")))
    vermerken(aid, "textur", dateien)


def modell(aid, res="1k"):
    g = json_holen(f"/files/{aid}")["gltf"][res]["gltf"]; ordner = os.path.join(ZIEL, "modelle", aid)
    dateien = [speichern(g["url"], os.path.join(ordner, os.path.basename(g["url"])), g.get("md5"))]
    for rel, x in (g.get("include") or {}).items():
        dateien.append(speichern(x["url"], os.path.join(ordner, rel), x.get("md5")))
    vermerken(aid, "modell", dateien)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(0)
    befehl = {"suche": suche, "hdri": hdri, "panorama": panorama, "textur": textur, "modell": modell}.get(a[0])
    if not befehl:
        raise SystemExit(__doc__)
    befehl(*a[1:])
