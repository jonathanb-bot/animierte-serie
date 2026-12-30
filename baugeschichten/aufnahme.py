"""Sprachaufnahme für Baugeschichten: Erzähler „Kumpel“ (Stimme 2) am Stück, jede andere Person mit eigener Stimme.

Entscheidung Jonathan 30.12.: „2 Stimme am besten, aber für andere Personen jeweils andere Stimmen“. Regeln: sprechweise.md. Die Stimme wird nie
bearbeitet (#41): Es wird nur ausgewählt und die Stille am Rand abgeschnitten.

    python3 baugeschichten/aufnahme.py folge01-museum                     # fehlende Blöcke aufnehmen (2 Versuche), beste wählen, zusammensetzen
    python3 baugeschichten/aufnahme.py folge01-museum --versuche 3 --nur 7 # nur Block 7, drei Versuche
    python3 baugeschichten/aufnahme.py folge01-museum --bauen              # nichts aufnehmen, nur aus den vorhandenen Aufnahmen zusammensetzen

Dazu gehört <folge>/sprecher.json:
    {"film": "blender/film_museum.py", "ordner": "stimme3",
     "figuren": {"chef": {"stimme": "Gacrux", "stil": "englische Regie für die ganze Zeile"}},
     "bloecke": [{"zeilen": [1, 8]}, {"zeilen": [9, 9], "wer": "chef"}, …], "abstand": {"8": 0.02}}
„bloecke“ darf fehlen: dann bilden die Erzählerzeilen zwischen zwei Figuren Blöcke zu höchstens 75 Wörtern, Figuren kommen aus "zeilen": {"9": "chef"}.

Ergebnis: <ordner>/aufnahmen/bNN_vN.flac, <ordner>/stimme_spur.flac und <ordner>/stimme.json (Wortzeiten für blender/takt.py).
Fehlen noch Blöcke (Tageslimit), werden ihre Zeiten geschätzt und die Einstellungen in "geschaetzt" gelistet; das Bild der anderen kann schon rendern.

Kontingent: rund 10 Aufnahmen je Schlüssel, Modell und Tag, neu ab 9:00 Uhr. Der Erzähler geht nur mit Schlüssel 7. Schlüssel 2–6 mit
gemini-3.8-flash-tts gehören dem Tageslauf Blockstadt (7:07): Figuren deshalb zuerst mit gemini-3.1-flash-tts-preview.
"""
from __future__ import annotations
import argparse
import ast
import base64
import io
import json
import os
import sys
import time
import urllib.error
import urllib.request
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import ausrichten as A  # noqa: E402

API = "https://generativelanguage.googleapis.com/v1beta/"
ERZAEHLER = "voice_z73fblbn2v43"          # „Kumpel“, eigene entworfene Stimme im Projekt von GEMINI_API_KEY_7
ERZ_STIL = ("speaking rapidly, cheeky and sarcastic, grinning, like a hyped friend telling an unbelievable story, "
            "big pitch jumps on key words, no pauses between sentences")
MODELLE_ERZ = ("gemini-3.8-flash-tts",)
MODELL_FIGUR = "gemini-3.1-flash-tts-preview"


class Tageslimit(RuntimeError):
    pass


def _schluessel(n):
    return os.environ.get("GEMINI_API_KEY_%d" % n) or os.environ.get("GEMINI_API_KEY")


def _post(pfad, daten, schluessel, frist):
    r = urllib.request.Request(API + pfad + ("&" if "?" in pfad else "?") + "key=" + schluessel, data=json.dumps(daten).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=frist))


def _fehler(e, k):
    s = e.read().decode(errors="replace").replace(k, "***").replace("\n", " ")
    return s, e.code == 429 and ("PerDay" in s or "per day" in s.lower() or "daily" in s.lower())


def erzaehler(text, stil=ERZ_STIL, versuche=8):
    """Ein Block am Stück mit der entworfenen Stimme; Regie im eigenen Feld (wird nicht mitgelesen). Liefert WAV-Bytes."""
    k, letzte = _schluessel(7), ""
    for modell in MODELLE_ERZ:
        b = {"model": modell, "input": [{"type": "user_input", "content": [{"type": "text", "text": text, "annotations": [{"type": "speech_metadata", "style": stil}]}]}],
             "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": ERZAEHLER}]}}
        for _ in range(versuche):
            try:
                d = _post("interactions", b, k, 170)
                au = [c for s in d.get("steps", []) if s.get("type") == "model_output" for c in s.get("content", []) if c.get("type") == "audio"]
                if au:
                    return base64.b64decode(au[-1]["data"])
                letzte = "kein Ton: " + json.dumps(d)[:160]
            except urllib.error.HTTPError as e:
                letzte, tag = _fehler(e, k)
                if tag:
                    break
                if e.code in (400, 403, 404):
                    raise RuntimeError(letzte[:300])
            except Exception as e:  # noqa: BLE001 – Netzfehler: noch einmal
                letzte = repr(e)
            time.sleep(6)
    raise Tageslimit("Erzähler „Kumpel“: " + letzte[:200])


def figur(text, stimme, stil, versuche=8):
    """Eine Figurenzeile mit fester Gemini-Stimme. Der Stil steht hier als Satz vor dem Text („Say this in German, …: “)."""
    b = {"contents": [{"parts": [{"text": stil.rstrip(": ") + ": " + text}]}],
         "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": stimme}}}}}
    leer, letzte = set(), ""
    for v in range(versuche):
        frei = [n for n in (7, 6, 5, 4, 3) if n not in leer and _schluessel(n)]
        if not frei:
            raise Tageslimit("Figuren: alle Schlüssel leer")
        n = frei[v % len(frei)]
        k = _schluessel(n)
        try:
            d = _post("models/%s:generateContent" % MODELL_FIGUR, b, k, 90)
            pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            f = io.BytesIO()
            with wave.open(f, "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
            return f.getvalue()
        except urllib.error.HTTPError as e:
            letzte, tag = _fehler(e, k)
            if tag:
                leer.add(n)
        except Exception as e:  # noqa: BLE001
            letzte = repr(e)
        time.sleep(3)
    raise RuntimeError("Figur %s: %s" % (stimme, letzte[:200]))


def einst_zeilen(film):
    for k in ast.parse(open(HIER / film, encoding="utf-8").read()).body:
        if isinstance(k, ast.Assign) and getattr(k.targets[0], "id", "") in ("EINST", "EINST_PLAN") and isinstance(k.value, ast.List):
            return [" ".join(t.replace("**", "").replace("„", "").replace("“", "").split()) for _, _, t in ast.literal_eval(k.value)]
    raise SystemExit("EINST nicht gefunden in " + film)


def bloecke_bilden(z, wer, hoechstens=75):
    """[(erste, letzte, Figur oder None)] – Figuren einzeln, Erzählerzeilen dazwischen in gleich langen Blöcken."""
    out, i = [], 1
    while i <= len(z):
        if str(i) in wer:
            out.append((i, i, wer[str(i)])); i += 1; continue
        j = i
        while j < len(z) and str(j + 1) not in wer:
            j += 1
        n = [len(z[k - 1].split()) for k in range(i, j + 1)]
        teile = max(1, int(np.ceil(sum(n) / hoechstens)))
        a, s, ziel = i, 0, sum(n) / teile
        for k in range(i, j + 1):
            s += n[k - i]
            if k == j or (s >= ziel - 5 and len(out) < 99 and k < j and sum(n[k - i + 1:]) > 12):
                out.append((a, k, None)); a, s = k + 1, 0
        i = j + 1
    return out


def bewerten(datei, text):
    """Wortlaut-Treffer (0–1), Wörter je Minute, Pausen-Anteil – nur Messung."""
    import difflib
    y = A.laden(datei, 16000)
    w = A.erkennen(y)
    if not w:
        return 0.0, 0, 1.0
    gleich = difflib.SequenceMatcher(None, [A.norm(x) for x in text.split()], [A.norm(x[2]) for x in w], autojunk=False).ratio()
    a, b = A.grenzen(y, 16000)
    y = y[a:b]
    h = 320
    db = 20 * np.log10(np.sqrt(np.array([np.mean(y[i:i + h] ** 2) for i in range(0, len(y) - h, h)]) + 1e-12))
    still, p, i = db < np.percentile(db, 90) - 27, 0, 0
    while i < len(still):
        j = i
        while j < len(still) and still[j]:
            j += 1
        p += (j - i) if (j - i) * 0.02 >= 0.12 else 0
        i = max(j, i + 1)
    return gleich, round(len(text.split()) / (len(y) / 16000) * 60), p / max(1, len(still))


def lautheit(datei):
    """Lautheit einer Aufnahme in LUFS (nur Messung)."""
    import soundfile as sf
    sys.path.insert(0, str(HIER.parent / "block"))
    import tonbib
    y, sr = sf.read(str(datei), dtype="float64")
    y = y if y.ndim == 1 else y.mean(1)
    if sr != 48000:
        from scipy.signal import resample_poly
        y = resample_poly(y, 48000, sr)
    return float(tonbib.Ton._lufs(np.stack([y, y], 1)))


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("folge")
    p.add_argument("--versuche", type=int, default=2)
    p.add_argument("--nur", type=int, nargs="*", help="nur diese Blöcke aufnehmen (ab 1)")
    p.add_argument("--bauen", action="store_true", help="nichts aufnehmen")
    a = p.parse_args()
    import soundfile as sf
    basis = HIER / a.folge
    cfg = json.load(open(basis / "sprecher.json", encoding="utf-8"))
    z = einst_zeilen(cfg["film"])
    aus = basis / cfg.get("ordner", "stimme")
    (aus / "aufnahmen").mkdir(parents=True, exist_ok=True)
    if cfg.get("bloecke"):
        bl = [(b["zeilen"][0], b["zeilen"][1], b.get("wer")) for b in cfg["bloecke"]]
    else:
        bl = bloecke_bilden(z, cfg.get("zeilen", {}))
    stimmen = [cfg["figuren"][w]["stimme"] for w in {b[2] for b in bl if b[2]}]
    assert len(stimmen) == len(set(stimmen)), "zwei Personen mit derselben Stimme"

    def datei(k, v):
        return aus / "aufnahmen" / ("b%02d_v%d.flac" % (k, v))

    def aufnehmen(auftrag):
        k, v = auftrag
        von, bis, wer = bl[k - 1]
        text = " ".join(z[von - 1:bis])
        try:
            f = cfg["figuren"].get(wer) if wer else None
            wav = figur(f.get("text", text), f["stimme"], f["stil"]) if f else erzaehler(text, cfg.get("stil", ERZ_STIL))
            y, sr = sf.read(io.BytesIO(wav), dtype="int16")
            sf.write(str(datei(k, v)), y, sr, subtype="PCM_16")
            return "Block %d Versuch %d: %.1f s" % (k, v, len(y) / sr)
        except Exception as e:  # noqa: BLE001
            return "Block %d Versuch %d FEHLER %s" % (k, v, str(e)[:220])

    if not a.bauen:
        offen = [(k, v) for k in range(1, len(bl) + 1) for v in range(a.versuche) if not datei(k, v).exists() and (not a.nur or k in a.nur)
                 and (a.nur or not any(datei(k, u).exists() for u in range(9)))]
        with ThreadPoolExecutor(3) as ex:
            for r in ex.map(aufnehmen, offen):
                print(r, flush=True)
    # beste Aufnahme je Block: Wortlaut zuerst, dann wenig Pausen und Tempo nahe 230 Wörter/min
    wahl_datei = aus / "aufnahmen" / "wahl.json"
    wahl = json.load(open(wahl_datei)) if wahl_datei.exists() else {}
    teile, fehlt = [], []
    # Erzähler-Pegel als Maß: Eine Figur darf höchstens rund 3 LU lauter oder leiser sein (Jury 30.12.: Chef war 6 LU lauter). Nur Auswahl, nichts wird geregelt.
    erz = [lautheit(d) for k, b in enumerate(bl, 1) if not b[2] for d in sorted((aus / "aufnahmen").glob("b%02d_v*.flac" % k))[:1]]
    erz = float(np.median(erz)) if erz else None
    for k, (von, bis, wer) in enumerate(bl, 1):
        ds = sorted((aus / "aufnahmen").glob("b%02d_v*.flac" % k))
        if not ds:
            fehlt.append(k)
            teile.append((None, z[von - 1:bis]))
            continue
        text = " ".join(z[von - 1:bis])
        if str(k) not in wahl or not (aus / "aufnahmen" / wahl[str(k)]).exists() or len(ds) > wahl.get("_%d" % k, 0):
            m = []
            for d in ds:
                g, wpm, pa = bewerten(d, text)
                ab = lautheit(d) - erz if wer and erz is not None else 0.0
                note = 100 * g - 60 * pa - (0 if wer else 0.12 * abs(wpm - 230)) - 5 * max(0.0, abs(ab) - 3.0)
                m.append((note, d.name))
                print("  %s  Wortlaut %.0f %%  %d W/min  Pausen %.1f %%  %s→ %.1f" % (d.name, 100 * g, wpm, 100 * pa, "%+.1f LU zum Erzähler  " % ab if wer else "", note), flush=True)
            wahl[str(k)], wahl["_%d" % k] = max(m)[1], len(ds)
        teile.append((str(aus / "aufnahmen" / wahl[str(k)]), z[von - 1:bis]))
    json.dump(wahl, open(wahl_datei, "w"), indent=1)
    abst = {int(k): float(v) for k, v in cfg.get("abstand", {}).items()}
    info = A.zusammensetzen(teile, aus, luecke=cfg.get("luecke", 0.10), extra=abst)
    if fehlt:
        print("NOCH OFFEN: Block %s, Einstellungen %s sind geschätzt – später noch einmal aufrufen" % (fehlt, info["geschaetzt"]))
    for x in info["zeilen"]:
        print("%2d %6.2f–%6.2f  %s" % (x["einstellung"], x["start"], x["start"] + x["dauer"], x["text"][:95]))
    w = sum(len(x["woerter"]) for x in info["zeilen"])
    print("gesamt %.1f s, %d Wörter, %d W/min" % (info["dauer"], w, w / info["dauer"] * 60))


if __name__ == "__main__":
    main()
