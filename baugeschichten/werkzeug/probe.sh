#!/bin/bash
# werkzeug/probe.sh <film_bmw|film_elphi|film_museum|…> <ordner> <skala> <samples> <bild,bild,…> [prozesse]: Testbilder im Container (ohne iMac)
#   Modellvideos: 0.4 8, 2–3 Prozesse (6–20 s je Bild). Figuren-Folgen: SCHNELL=1 davor, 0.3 2 (rund 13 s je Bild).
#   Blender-Umgebung: ~/blender-venv (pip install bpy==4.*; siehe block/3D-FIGUREN.md)
F=$1; mkdir -p "$2"; A="$(cd "$2" && pwd)"; export SKALA=$3 SAMPLES=$4 NEU=1 AUS=$A; mkdir -p "$A/frames"
IFS=, read -ra B <<< "$5"; P=${6:-2}
W="$(cd "$(dirname "$0")" && pwd)"; cd "$W/../blender"
for ((i=0;i<P;i++)); do L=""; for ((k=i;k<${#B[@]};k+=P)); do L+="${B[$k]},"; done; [ -n "$L" ] && (NUR=${L%,} timeout 900 "${BPY:-$HOME/blender-venv/bin/python}" "$F.py" > "$A/log_$i.txt" 2>&1) & done; wait
grep -h -E "Error|error|Traceback|line [0-9]+" "$A"/log_*.txt | grep -v EGL | head -12
grep -h BILD "$A"/log_*.txt | wc -l
python3 "$W/bogen.py" "$A/frames" "$A/bogen" 6 320 24
