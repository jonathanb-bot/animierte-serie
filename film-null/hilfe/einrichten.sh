#!/bin/bash
# Einmal pro Rechner (Linux oder Mac): Blender als Python-Modul in eine eigene Umgebung, ohne Administratorrechte.
# Aufruf: bash hilfe/einrichten.sh        Ort der Umgebung: FILM_UMGEBUNG (sonst ~/.film-schatten), Löschen des Ordners entfernt alles wieder.
set -e
Z=${FILM_UMGEBUNG:-$HOME/.film-schatten}; PV=3.13; BPY=bpy==5.3.1
if [ "$(uname -s)" = Darwin ] && [ "$(uname -m)" = x86_64 ]; then PV=3.11; BPY='bpy>=4.5,<4.6'; fi   # neuere Blender-Fassungen gibt es für Intel-Macs nicht
fertig() { "$Z/bin/python" -c 'import bpy, PIL, numpy, imageio_ffmpeg' 2>/dev/null; }
if ! fertig; then
  P=""; for k in python$PV /opt/homebrew/bin/python$PV /usr/local/bin/python$PV "/Library/Frameworks/Python.framework/Versions/$PV/bin/python$PV"; do command -v "$k" >/dev/null 2>&1 && P=$k && break; done
  if [ -x "$Z/bin/python" ]; then :
  elif [ -n "$P" ]; then "$P" -m venv "$Z"
  else   # passendes Python fehlt: uv holt es in den eigenen Ordner
    U=$(command -v uv || true); [ -n "$U" ] || { python3 -m venv "$Z-uv"; "$Z-uv/bin/pip" -q install uv; U="$Z-uv/bin/uv"; }
    "$U" venv -q --seed --python $PV "$Z"
  fi
  "$Z/bin/python" -m pip -q install "$BPY" pillow numpy scipy soundfile imageio-ffmpeg
fi
fertig && "$Z/bin/python" - <<'P' 2>/dev/null | tail -2
import bpy
print('bereit: Blender', bpy.app.version_string)
p = bpy.context.preferences.addons['cycles'].preferences
for art in ('OPTIX', 'CUDA', 'METAL', 'HIP', 'ONEAPI'):
    try: p.compute_device_type = art; p.get_devices()
    except Exception: continue
    k = [d.name for d in p.devices if d.type == art]
    if k: print('Grafikkarte (%s): %s' % (art, ', '.join(k))); break
else: print('Keine Grafikkarte gefunden, es rechnet der Prozessor.')
P
