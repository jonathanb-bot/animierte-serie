"""Der feste Song hinter allen Videos.

Jonathan 30.12.2026: „Das als Hintergrundmusik, aber leise, und das auch generell für alles, was gepostet wird.“
Song: „In this town – Spedup“ von Xoetsy (MP3 von Jonathan), 63 s, 92 BPM, ohne Gesang.

Das Repo ist öffentlich. Deshalb liegt der Song hier nur verschlüsselt (in_this_town.enc, AES-256). Der Schlüssel dazu steht in
song.json, einzeln verschlossen mit jedem Gemini-Schlüssel aus Jonathans Umgebung (GEMINI_API_KEY_2 … _7): Einer davon genügt.
Die offene Datei liegt nur in block/musik/privat/ (steht in .gitignore) – nie committen, nie hochladen.

    python3 block/musik/song.py               # entschlüsseln, Pfad der WAV ausgeben (macht tonbib automatisch)
    python3 block/musik/song.py --neu X.mp3   # anderen Song einrichten
"""
from __future__ import annotations
import hashlib
import json
import os
import secrets
import subprocess
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
ENC, INFO = os.path.join(HIER, "in_this_town.enc"), os.path.join(HIER, "song.json")
PRIVAT = os.path.join(HIER, "privat")
WAV = os.path.join(PRIVAT, "in_this_town.wav")
AES = ["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", "200000"]


def _lauf(cmd, eingabe=None, **umgebung):
    r = subprocess.run(cmd, input=eingabe, capture_output=True, env={**os.environ, **umgebung})
    if r.returncode:
        raise RuntimeError(r.stderr.decode(errors="replace")[-300:])
    return r.stdout


def _schluesselnamen():
    return sorted(k for k in os.environ if k.startswith("GEMINI_API_KEY_") and os.environ[k])


def einrichten(mp3, titel, kuenstler):
    """Song verschlüsselt ablegen (in_this_town.enc + song.json)."""
    namen = _schluesselnamen()
    if not namen:
        raise RuntimeError("Kein GEMINI_API_KEY_2 … _7 in der Umgebung, damit kann der Song nicht verschlossen werden.")
    k = secrets.token_hex(32)
    daten = open(mp3, "rb").read()
    open(ENC, "wb").write(_lauf(AES + ["-salt", "-pass", "env:SONG_K"], daten, SONG_K=k))
    zu = {n: _lauf(AES + ["-salt", "-a", "-A", "-pass", "env:" + n], k.encode()).decode().strip() for n in namen}
    json.dump({"titel": titel, "kuenstler": kuenstler, "von": "MP3 von Jonathan, 30.12.2026", "sha256": hashlib.sha256(daten).hexdigest(),
               "schluessel": zu}, open(INFO, "w"), ensure_ascii=False, indent=1)
    if os.path.exists(WAV):
        os.remove(WAV)
    return song_datei()


def song_datei():
    """Pfad der entschlüsselten WAV (48 kHz, stereo). Beim ersten Aufruf im frischen Container wird sie erzeugt."""
    if os.path.exists(WAV):
        return WAV
    info = json.load(open(INFO))
    fehler = "kein passender GEMINI_API_KEY_2 … _7 in der Umgebung"
    for n, zu in info["schluessel"].items():
        if not os.environ.get(n):
            continue
        try:
            k = _lauf(AES + ["-d", "-a", "-A", "-pass", "env:" + n], (zu + "\n").encode()).decode()
            daten = _lauf(AES + ["-d", "-in", ENC, "-pass", "env:SONG_K"], SONG_K=k)
        except Exception as ex:
            fehler = "%s passt nicht (%s)" % (n, str(ex).strip()[:80])
            continue
        if hashlib.sha256(daten).hexdigest() != info["sha256"]:
            fehler = "Prüfsumme falsch mit " + n
            continue
        os.makedirs(PRIVAT, exist_ok=True)
        neu = WAV + ".neu.wav"
        _lauf(["ffmpeg", "-y", "-v", "error", "-i", "pipe:0", "-map", "0:a", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", neu], daten)
        os.replace(neu, WAV)
        return WAV
    raise RuntimeError("Der feste Song lässt sich nicht öffnen: %s. Notlösung für heute: MUSIK=lustig (altes, lizenzfreies Stück) "
                       "und Jonathan Bescheid geben." % fehler)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--neu":
        print(einrichten(sys.argv[2], *(sys.argv[3:5] if len(sys.argv) > 4 else ("In this town - Spedup", "Xoetsy"))))
    else:
        print(song_datei())
