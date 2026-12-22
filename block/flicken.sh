#!/bin/bash
# Eine Stelle im fertigen Video ersetzen: ./flicken.sh folge-22 de 43.2 46.0 <fertiges.mp4> <ziel.mp4>
# Rendert nur diese Bilder neu (plus 1 Bild Rand für tmedian) und setzt sie bildgenau ein. Das ganze Bild wird einmal neu kodiert
# (Teile per „copy“ zusammenzukleben geht schief: manche Geräte zeigen dann die ersten Sekunden nicht), Ton bleibt unverändert.
set -e; cd "$(dirname "$0")"; F=$1; S=$2; A=$(python3 -c "print(round($3*30))"); B=$(python3 -c "print(round($4*30))"); V=$(realpath "$5"); Z=$(realpath -m "$6"); P=plan_final.json; [ "$S" = en ] && P=en/plan_final.json && export SPRACHE=en
O=frames_flick_$S; rm -rf "$F/$O"; mkdir -p "$F/$O"; SKALA=1.5 FPS=30 ./teil_rendern.sh $F $P $O $((A-1)) $((B+1)) | tail -1
ffmpeg -y -v error -framerate 30 -start_number $((A-1)) -i "$F/$O/%05d.jpg" -i "$V" -filter_complex "[0:v]tmedian=radius=1,trim=start_frame=0:end_frame=$((B-A)),setpts=PTS-STARTPTS,format=yuv420p[n];[1:v]split[x][y];[x]trim=end_frame=$A,setpts=PTS-STARTPTS[a];[y]trim=start_frame=$B,setpts=PTS-STARTPTS[c];[a][n][c]concat=n=3:v=1[v]" -map "[v]" -map 1:a -c:v libx264 -preset medium -crf 17 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -r 30 -c:a copy -movflags +faststart "$Z"
echo "$Z: $(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$Z") Bilder (vorher $(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$V"))"; rm -rf "$F/$O"
