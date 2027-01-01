#!/bin/bash
# Einmal pro Rechner: Blender als Python-Modul (bpy) in eine eigene Umgebung. Aufruf: bash hilfe/einrichten.sh
set -e
Z=${FILM_UMGEBUNG:-$HOME/.film-schatten}; [ -x "$Z/bin/python" ] || python3 -m venv "$Z"
"$Z/bin/python" -c 'import bpy, PIL, numpy' 2>/dev/null || "$Z/bin/pip" -q install bpy==5.3.1 pillow numpy
"$Z/bin/python" -c 'import bpy; print("bereit: Blender", bpy.app.version_string)' | tail -1
