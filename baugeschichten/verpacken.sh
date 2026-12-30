#!/bin/bash
# Video vom iMac (Figuren-Folge, Untertitel schon im Bild) mit der fertigen Tonspur verpacken.
#   baugeschichten/verpacken.sh <roh.mp4> <ton_fertig.flac> <ziel.mp4>
# Der iMac schreibt BT.601 ohne Kennung; hier wird genau umgerechnet und als BT.709 gekennzeichnet (sonst verschieben sich die Farben auf dem Handy).
# Der Ton wird nur verpackt (AAC 256k), nie bearbeitet (#41).
set -e
[ $# -eq 3 ] || { sed -n 2,5p "$0"; exit 2; }
ffmpeg -y -loglevel error -i "$1" -i "$2" -map 0:v -map 1:a \
  -vf "scale=1080:1920:in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int+full_chroma_inp,format=yuv420p" \
  -c:v libx264 -preset slow -crf 17 -maxrate 12M -bufsize 24M -profile:v high -r 30 \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$3"
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,color_space:format=duration,size -of compact "$3"
