#!/bin/bash
# Fertige Einzelbilder + Mischung → Video (Standard für alle Blockstadt-Folgen, seit 29.11.).
#   ./kodieren.sh <frames-ordner> <mix_fertig.wav> <ziel.mp4> [hochkant|quer]
# Jonathan 29.11.: „Flackern reduzieren“. Der Software-Renderer zeigt sehr dünne Kanten (Tafelrahmen, Bordstein, Fensterleisten)
# in einem Bild und im nächsten nicht. tmedian=radius=1 nimmt pro Bildpunkt den mittleren Wert aus 3 Bildern: gleichmäßige
# Bewegung bleibt exakt gleich (bei steigenden/fallenden Werten ist der mittlere Wert das Bild selbst), nur einzelne
# Ausreißer-Bilder werden auf den Nachbarwert gezogen. Test b05: 23 → 2 Flackerstellen, Schärfe unverändert.
# Vorher wie immer python3 entflackern.py <frames> (grobe Aussetzer ganzer Flächen).
# Seit 23.12. über filter.sh: der Median gilt nur, wo sich nichts schnell bewegt (sonst zerreißt er Gesichter und Hände).
set -e
# Seit 01.12. (Jonathan): nur noch HD mit 30 fps – FPS muss zum Rendern passen (Standard 30).
FPS=${FPS:-30}
F=$1; MIX=$2; ZIEL=$3; FORM=${4:-hochkant}
[ "$FORM" = quer ] && GR=1920:1080 || GR=1080:1920
N=$(ls "$F" | grep -c '\.jpg$'); D=$(python3 -c "print($N/$FPS)")
R=$(python3 -c "d=$N/$FPS; print('8M' if d<=90 else f'{760/d:.1f}M')"); B=$(python3 -c "r='$R'; print(f'{float(r[:-1])*2:g}M')")
ffmpeg -y -loglevel error -framerate $FPS -i "$F/%05d.jpg" -i "$MIX" \
  -filter_complex "[0:v]$("$(dirname "$0")/filter.sh"),scale=$GR:flags=lanczos[v]" -map "[v]" -map 1:a -c:v libx264 -preset slow -crf 18 -maxrate $R -bufsize $B -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$ZIEL"
echo "$ZIEL: $(du -m "$ZIEL" | cut -f1) MB, $D s, Bitrate höchstens $R"
