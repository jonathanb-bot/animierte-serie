"""Ton einer Baugeschichten-Folge: jede Zeile (unbearbeitet, #41) an ihren Platz im Takt, darunter leise der feste Song.

    python3 baugeschichten/tonspur.py museum
    python3 baugeschichten/tonspur.py musik 78.6 ziel.flac      nur der Song (Videos ohne Stimme)
        → baugeschichten/folge01-museum/stimme/stimme_spur.flac   nur Stimme
        → baugeschichten/folge01-museum/stimme/ton_fertig.flac    Stimme + Musik (das kommt ins Video)
Musik: der feste Song für alle Videos (Jonathan 30.12.), automatisch über block/tonbib.py, 18 LU unter der Stimme.
Hintergrundgeräusche liefert Jonathan noch als MP3. Die Stimme wird nie verändert, nur überlagert.
"""
import ast
import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL / "baugeschichten" / "blender"))
sys.path.insert(0, str(WURZEL / "block"))
import takt  # noqa: E402

ABSTAND = 18.0   # LU, Stimme lauter als die Musik (Jonathan 30.12.: „aber leise“)
SPITZE_MAX = 10 ** (-0.5 / 20)   # höchste echte Spitze −0,5 dBTP, damit beim Packen (AAC) nichts übersteuert

FOLGEN = {"museum": ("baugeschichten/blender/film_museum.py", "baugeschichten/folge01-museum"),
          "zebraschiff": ("baugeschichten/blender/film_zebraschiff.py", "baugeschichten/folge02-zebraschiff")}


def einst_laden(pfad):
    baum = ast.parse(open(WURZEL / pfad).read())
    for k in baum.body:
        if isinstance(k, ast.Assign) and getattr(k.targets[0], "id", "") in ("EINST", "EINST_PLAN"):
            return ast.literal_eval(k.value)
    raise RuntimeError("EINST nicht gefunden")


def bauen(folge):
    film, ordner = FOLGEN[folge]
    einst = einst_laden(film)
    unter = "stimme"
    if (WURZEL / ordner / "sprecher.json").exists():         # am Stück gesprochen (aufnahme.py): fertige Spur nur bis zum Filmende mit Stille auffüllen
        unter = json.load(open(WURZEL / ordner / "sprecher.json")).get("ordner", "stimme")
    stimme = json.load(open(WURZEL / ordner / unter / "stimme.json"))
    sch = takt.schnitte(einst, stimme)
    if stimme.get("durchgehend"):
        if stimme.get("geschaetzt"):
            print("ACHTUNG: Einstellungen %s sind noch nicht aufgenommen (stumm)" % stimme["geschaetzt"])
        y, sr = sf.read(str(WURZEL / ordner / unter / stimme["datei"]), dtype="float32")
        spur = np.zeros(int(round(sch[-1][1] * sr)), dtype=np.float32)
        spur[:min(len(spur), len(y))] = y[:len(spur)]
        ziel = WURZEL / ordner / unter / "stimme_voll.flac"
        sf.write(str(ziel), spur, sr, subtype="PCM_24")
        print("Sprechspur %.2f s, Spitze %.2f → %s" % (len(spur) / sr, float(np.abs(spur).max()), ziel.relative_to(WURZEL)))
        return ziel
    sr = None
    spur = None
    for k, z in enumerate(stimme["zeilen"]):
        y, r = sf.read(str(WURZEL / ordner / "stimme" / z["datei"]), dtype="float32")
        if y.ndim > 1:
            y = y.mean(axis=1)
        if spur is None:
            sr = r
            spur = np.zeros(int(round(sch[-1][1] * sr)) + 1, dtype=np.float32)
        a = int(round(sch[k][2] * sr))
        b = min(len(spur), a + len(y))
        spur[a:b] += y[:b - a]
    ziel = WURZEL / ordner / "stimme" / "stimme_spur.flac"
    sf.write(str(ziel), spur, sr, subtype="PCM_24")
    print("Sprechspur %.2f s, Spitze %.2f → %s" % (len(spur) / sr, float(np.abs(spur).max()), ziel.relative_to(WURZEL)))
    return ziel


def mit_musik(spur_pfad):
    """Festen Song leise unter die Sprechspur legen: Schleife ohne hörbare Naht, am Ende 1,2 s ausblenden."""
    import tonbib
    st, sr = sf.read(str(spur_pfad), dtype="float64")
    x, r = sf.read(tonbib.song_datei(), dtype="float64")
    assert r == sr, "Song und Stimme müssen dieselbe Abtastrate haben"
    x, _, ueb = tonbib.bett_vorbereiten(x, sr)
    n = len(st)
    bett, pos, ein = np.zeros((n, 2)), 0, np.linspace(0, 1, ueb)[:, None]
    while pos < n:
        y = x.copy()
        if pos:
            y[:ueb] *= ein
        y[-ueb:] *= 1 - ein
        e = min(n, pos + len(y))
        bett[pos:e] += y[:e - pos]
        pos += len(y) - ueb
    lufs = tonbib.Ton._lufs
    g = 10 ** ((lufs(np.stack([st, st], 1)) - ABSTAND - lufs(bett)) / 20)
    rest = int(1.2 * sr)
    bett[-rest:] *= np.linspace(1, 0, rest)[:, None]
    mix = st[:, None] + bett * g
    from scipy.signal import resample_poly
    spitze = float(np.abs(resample_poly(mix, 4, 1, axis=0)).max())          # echte Spitze zwischen den Abtastwerten (True Peak)
    if spitze > SPITZE_MAX:      # nur gleichmäßig leiser (ein Faktor für das ganze Video), kein Begrenzer (#41)
        print("Spitze %.2f → ganze Mischung gleichmäßig %.1f dB leiser" % (spitze, 20 * np.log10(SPITZE_MAX / spitze)))
        mix *= SPITZE_MAX / spitze
        spitze = SPITZE_MAX
    ziel = Path(spur_pfad).with_name("ton_fertig.flac")
    sf.write(str(ziel), mix, sr, subtype="PCM_24")
    print("Mit Musik: Song %.1f LU unter der Stimme, Spitze %.2f → %s" % (lufs(np.stack([st, st], 1)) - lufs(bett * g), spitze, ziel.relative_to(WURZEL)))
    return ziel


def musik_allein(dauer, ziel, lautheit=-23.0):
    """Für Videos ohne Stimme (nur Untertitel, Jonathan 30.12.): der feste Song leise, aber hörbar (−23 LUFS, rund 8 LU leiser als ein
    normales Video), Anfang 0,15 s ein-, Ende 1,2 s ausgeblendet."""
    import tonbib
    x, sr = sf.read(tonbib.song_datei(), dtype="float64")
    x, _, ueb = tonbib.bett_vorbereiten(x, sr)
    n = int(round(dauer * sr))
    bett, pos, ein = np.zeros((n, 2)), 0, np.linspace(0, 1, ueb)[:, None]
    while pos < n:
        y = x.copy()
        if pos:
            y[:ueb] *= ein
        y[-ueb:] *= 1 - ein
        e = min(n, pos + len(y))
        bett[pos:e] += y[:e - pos]
        pos += len(y) - ueb
    bett *= 10 ** ((lautheit - tonbib.Ton._lufs(bett)) / 20)
    a, r = int(0.15 * sr), int(1.2 * sr)
    bett[:a] *= np.linspace(0, 1, a)[:, None]
    bett[-r:] *= np.linspace(1, 0, r)[:, None]
    sf.write(str(ziel), bett, sr, subtype="PCM_24")
    print("Nur Musik: %.2f s, %.1f LUFS, Spitze %.2f → %s" % (n / sr, tonbib.Ton._lufs(bett), float(np.abs(bett).max()), ziel))
    return ziel


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "musik":      # tonspur.py musik <sekunden> <ziel.flac>
    musik_allein(float(sys.argv[2]), sys.argv[3])
elif __name__ == "__main__":
    mit_musik(bauen(sys.argv[1] if len(sys.argv) > 1 else "museum"))
