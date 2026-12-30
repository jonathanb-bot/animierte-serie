#!/bin/bash
# werkzeug/fertig.sh <bmw|elphi|…> <auftrags-id> [ordner]: Modellvideo vom iMac holen, Schrift und leisen Song darauf, Prüfbögen (ein Bild alle 0,67 s)
#   Ergebnis: <ordner>/<folge>-<id>.mp4 und bogen_1.jpg … (Voreinstellung: ausgabe/<folge>)
set -e
B="$(cd "$(dirname "$0")/.." && pwd)"; F=$1; ID=$2; Z=${3:-$B/../ausgabe/$F}; mkdir -p "$Z"; cd "$Z"
U=https://github.com/jonathanb-bot/animierte-serie/releases/download/baugeschichten-arbeit
[ -s "roh_$ID.mp4" ] || curl -sfL "$U/modell_${F}_${ID}.mp4?x=$RANDOM" -o "roh_$ID.mp4" || { echo "Video $ID ist noch nicht da"; rm -f "roh_$ID.mp4"; exit 1; }
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "roh_$ID.mp4")
[ -s "musik_$ID.flac" ] || python3 "$B/tonspur.py" musik "$D" "musik_$ID.flac"
python3 "$B/schrift.py" "$F" "roh_$ID.mp4" "$F-$ID.mp4" "musik_$ID.flac"
ffprobe -v error -show_entries stream=codec_name,nb_frames:format=duration,size -of compact "$F-$ID.mp4"
python3 "$B/werkzeug/bogen.py" "$F-$ID.mp4" "bogen" 7 400 21
