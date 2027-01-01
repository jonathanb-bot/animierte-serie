#!/bin/bash
# Einmal pro Rechner: alles für den Filmton. Aufruf: bash ton/einrichten.sh
# Mac: fluidsynth kommt über Homebrew, der Klangsatz FluidR3 (MIT, 130 MB) nach ton/klangsatz/. Linux: beides über apt.
set -e
cd "$(dirname "$0")"
PY=${PYTHON:-${FILM_UMGEBUNG:-$HOME/.film-schatten}/bin/python}; [ -x "$PY" ] || PY=python3
"$PY" -c 'import numpy, scipy, soundfile, matplotlib, zstandard' 2>/dev/null || "$PY" -m pip -q install numpy scipy soundfile matplotlib zstandard
if [ "$(uname -s)" = Darwin ]; then
  command -v fluidsynth >/dev/null || { command -v brew >/dev/null || { echo 'Homebrew fehlt: https://brew.sh'; exit 1; }; brew install fluid-synth; }
elif ! command -v fluidsynth >/dev/null || [ ! -f /usr/share/sounds/sf2/FluidR3_GM.sf2 ]; then sudo apt-get install -y fluidsynth fluid-soundfont-gm; fi
S=klangsatz/FluidR3_GM.sf2; SOLL=74594e8f4250680adf590507a306655a299935343583256f3b722c48a1bc1cb0
if [ ! -f /usr/share/sounds/sf2/FluidR3_GM.sf2 ] && [ ! -f "$S" ]; then
  T=$(mktemp -d); curl -fL --retry 3 -o "$T/f.deb" http://archive.ubuntu.com/ubuntu/pool/universe/f/fluid-soundfont/fluid-soundfont-gm_3.1-5.3_all.deb
  mkdir -p klangsatz; "$PY" - "$T/f.deb" "$S" "$SOLL" <<'P'
import hashlib, io, sys, tarfile
b = open(sys.argv[1], 'rb').read(); p = 8
while p < len(b):                                   # .deb = ar-Archiv, darin data.tar.*
    name, n = b[p:p + 16].decode().strip().rstrip('/'), int(b[p + 48:p + 58]); d = b[p + 60:p + 60 + n]; p += 60 + n + n % 2
    if name.startswith('data.tar'):
        if name.endswith('.zst'): import zstandard; d = zstandard.ZstdDecompressor().decompressobj().decompress(d)
        t = tarfile.open(fileobj=io.BytesIO(d)); m = next(x for x in t if x.name.endswith('FluidR3_GM.sf2')); s = t.extractfile(m).read()
        assert hashlib.sha256(s).hexdigest() == sys.argv[3], 'Klangsatz hat eine falsche Prüfsumme'
        open(sys.argv[2], 'wb').write(s); print('Klangsatz liegt in', sys.argv[2])
P
  rm -rf "$T"
fi
"$PY" -c "import sys; sys.path.insert(0, '.'); import musik; print('bereit:', musik.FLUID(), '·', musik.klangsatz())"
