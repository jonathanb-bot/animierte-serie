"""Durchgehende Aufnahmen einer Baugeschichte auf ihre Einstellungen verteilen (Wortzeiten), ohne die Stimme zu verändern (#41).

Die viralsten Videos im Stil haben fast keine Pausen (0–4 %, siehe sprechweise.md). Deshalb wird der Text nicht mehr Zeile für Zeile,
sondern in wenigen langen Blöcken am Stück gesprochen; die Schnitte im Bild folgen den Wörtern.

    from ausrichten import zusammensetzen
    zusammensetzen([(wav, [zeile, zeile, …]), …], ziel_ordner)
        → <ziel>/stimme_spur.flac (Blöcke hintereinander, nur Stille am Rand gekürzt)
        → <ziel>/stimme.json {"durchgehend": true, "zeilen": [{start, dauer, text, woerter:[[a, b, wort], …]}, …]}
Ein Block kann mehrere Sprecher enthalten (Gemini nimmt bis zu zwei je Anfrage auf).
"""
from __future__ import annotations
import difflib
import json
import os
import re
import subprocess
from pathlib import Path

import numpy as np

SR = 48000
_W = None


def laden(pfad, sr=SR):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(pfad), "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.float32).copy()


def erkennen(y16):
    global _W
    if _W is None:
        from faster_whisper import WhisperModel
        _W = WhisperModel(os.environ.get("WHISPER_MODELL", "small"), device="cpu", compute_type="int8", cpu_threads=int(os.environ.get("KERNE", "4")))
    seg, _ = _W.transcribe(y16, language="de", word_timestamps=True, condition_on_previous_text=False)
    return [(w.start, w.end, w.word.strip()) for s in seg for w in s.words]


def norm(w):
    return re.sub(r"[^a-zäöüß0-9]", "", w.lower().replace("**", ""))


def wortzeiten(woerter, erkannt, ende):
    """Zeiten der bekannten Wörter aus der Spracherkennung; nicht erkannte Wörter werden zwischen ihren Nachbarn verteilt."""
    a, b = [norm(w) for w in woerter], [norm(e[2]) for e in erkannt]
    z = [None] * len(a)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
            for i, j in zip(range(i1, i2), range(j1, j2)):
                z[i] = [erkannt[j][0], erkannt[j][1]]
        elif op == "replace" and j2 > j1:            # z. B. „200.000“ als mehrere Wörter erkannt: Spanne nach Buchstaben teilen
            t0, t1 = erkannt[j1][0], erkannt[j2 - 1][1]
            g = np.cumsum([0] + [max(2, len(a[i])) for i in range(i1, i2)], dtype=float)
            g /= g[-1]
            for k, i in enumerate(range(i1, i2)):
                z[i] = [t0 + (t1 - t0) * g[k], t0 + (t1 - t0) * g[k + 1]]
    i = 0
    while i < len(z):
        if z[i] is None:
            j = i
            while j < len(z) and z[j] is None:
                j += 1
            t0 = z[i - 1][1] if i else 0.0
            t1 = z[j][0] if j < len(z) else ende
            for k in range(i, j):
                z[k] = [t0 + (t1 - t0) * (k - i) / (j - i), t0 + (t1 - t0) * (k + 1 - i) / (j - i)]
            i = j
        else:
            i += 1
    for k in range(1, len(z)):                       # Reihenfolge sichern
        z[k][0] = max(z[k][0], z[k - 1][0] + 0.02)
        z[k][1] = max(z[k][1], z[k][0] + 0.04)
    gleich = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
    return z, gleich


def grenzen(y, sr=SR, unter=34.0):
    """Erster und letzter hörbarer Moment (nur zum Abschneiden der Stille am Rand)."""
    h = int(0.01 * sr)
    e = np.sqrt(np.array([np.mean(y[i:i + h] ** 2) for i in range(0, len(y) - h, h)]) + 1e-12)
    db = 20 * np.log10(e)
    an = np.where(db > np.percentile(db, 95) - unter)[0]
    return max(0, an[0] * h - int(0.02 * sr)), min(len(y), (an[-1] + 1) * h + int(0.06 * sr))


def schaetzen(zs):
    """Wortzeiten eines Blocks, der noch nicht aufgenommen ist (rund 230 Wörter je Minute): [[a, b], …], Dauer"""
    t, wz = 0.0, []
    for z in zs:
        for x in z.replace("**", "").split():
            d = 0.055 * max(2, len(re.findall(r"[aeiouyäöü]+", x.lower())) * 2.6) + 0.02
            wz.append([t, t + d])
            t += d
        t += 0.25
    return wz, t - 0.25


def zusammensetzen(bloecke, ziel, luecke=0.10, vorlauf=0.04, extra=None):
    """bloecke: [(wav, [zeilen])]; luecke = Stille zwischen zwei Blöcken; extra = {Zeilennummer: s} zusätzliche Stille vor dieser Zeile
    (nur an Blockgrenzen möglich). wav = None: Block fehlt noch, Zeiten werden geschätzt (stumm)."""
    import soundfile as sf
    ziel = Path(ziel)
    ziel.mkdir(parents=True, exist_ok=True)
    spur, zeilen, t, nr, geschaetzt = [], [], vorlauf, 0, []
    spur.append(np.zeros(int(vorlauf * SR), np.float32))
    for k, (wav, zs) in enumerate(bloecke):
        if wav is None:
            wz, dauer = schaetzen(zs)
            y = np.zeros(int(dauer * SR), np.float32)
            geschaetzt += list(range(nr + 1, nr + 1 + len(zs)))
        else:
            y = laden(wav)
            a, b = grenzen(y)
            y = y[a:b]
        if k:
            p = luecke + (extra or {}).get(nr, 0.0)
            spur.append(np.zeros(int(p * SR), np.float32))
            t += int(p * SR) / SR
        woerter = [w for z in zs for w in z.replace("**", "").split()]
        if wav is None:
            print("Block %d: fehlt noch, geschätzt %.1f s" % (k + 1, len(y) / SR), flush=True)
        else:
            y16 = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ar", "16000", "-f", "f32le", "-"],
                                 input=y.tobytes(), capture_output=True).stdout
            wz, gleich = wortzeiten(woerter, erkennen(np.frombuffer(y16, np.float32).copy()), len(y) / SR)
            print("Block %d: %.1f s, %d Wörter, %d %% erkannt" % (k + 1, len(y) / SR, len(woerter), round(100 * gleich)), flush=True)
        i = 0
        for z in zs:
            n = len(z.replace("**", "").split())
            w = wz[i:i + n]
            s0 = w[0][0]
            zeilen.append({"einstellung": nr + 1, "text": " ".join(z.replace("**", "").split()), "start": round(t + s0, 3), "dauer": round(w[-1][1] - s0, 3),
                           "woerter": [[round(p[0] - s0, 3), round(p[1] - s0, 3), x] for p, x in zip(w, woerter[i:i + n])]})
            i += n
            nr += 1
        spur.append(y)
        t += len(y) / SR
    y = np.concatenate(spur)
    sf.write(str(ziel / "stimme_spur.flac"), y, SR, subtype="PCM_24")
    info = {"durchgehend": True, "datei": "stimme_spur.flac", "dauer": round(len(y) / SR, 3), "zeilen": zeilen}
    if geschaetzt:
        info["geschaetzt"] = geschaetzt          # diese Einstellungen erst nach der Aufnahme endgültig rendern
    json.dump(info, open(ziel / "stimme.json", "w"), ensure_ascii=False, indent=1)
    return info
