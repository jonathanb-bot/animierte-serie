#!/bin/zsh
# Fertige Bilder + Untertitel zum Video zusammensetzen (ohne Ton). Auf dem iMac:  zsh zusammen.sh
AUS=${AUS:-$HOME/storys-blender}
mkdir -p "$AUS/ausgabe"
ffmpeg -y -hide_banner -loglevel error -framerate 30 -i "$AUS/frames/f_%04d.png" \
  -f concat -safe 0 -i "$AUS/untertitel/liste.txt" \
  -filter_complex "[1:v]fps=30,format=rgba,scale=1080:1920[s];[0:v]scale=1080:1920:flags=lanczos[b];[b][s]overlay=0:0:shortest=1,format=yuv420p" \
  -c:v libx264 -preset slow -crf 15 -r 30 -t 60 -movflags +faststart "$AUS/ausgabe/die_luecke_in_der_schiene.mp4" && \
  echo "fertig: $AUS/ausgabe/die_luecke_in_der_schiene.mp4"
