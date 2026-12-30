#!/bin/bash
# Fertiges Baugeschichten-Video zum Schicken und Posten kodieren:
#   baugeschichten/kodieren.sh <vom iMac.mp4> <ziel.mp4>
# Der iMac-Arbeiter schreibt die Farben als BT.601 ohne Kennung, Handys lesen HD-Videos als BT.709 (Orange und Grün kippen leicht).
# Hier wird genau umgerechnet (ohne die Zusatz-Flags wird das Bild rund 1 % dunkler) und gekennzeichnet. Der Ton wird nur kopiert (#41).
set -e
ffmpeg -y -hide_banner -loglevel error -i "$1" \
  -vf "scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int+full_chroma_inp,format=yuv420p" \
  -c:v libx264 -preset slow -crf 18 -maxrate 8M -bufsize 16M -profile:v high \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a copy -movflags +faststart "$2"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration,color_space,color_range -of compact "$2"
ls -la "$2"
