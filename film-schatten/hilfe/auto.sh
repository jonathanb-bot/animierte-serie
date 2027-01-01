#!/bin/bash
# Alles in einem auf dem eigenen Rechner: einrichten, messen, auf das Startzeichen warten, rendern, schneiden.
# Kann jederzeit mit Ctrl+C abgebrochen und mit demselben Befehl fortgesetzt werden, fertige Bilder bleiben.
cd "$(dirname "$0")/.." || exit 1
mkdir -p raus; PY=${FILM_UMGEBUNG:-$HOME/.film-schatten}/bin/python; leise='Fra:|Saved:|WARNING|CUEW|HIPEW'
wach=""; [ "$(uname -s)" = Darwin ] && wach="caffeinate -is"   # der Rechner schläft währenddessen nicht ein
wert() { "$PY" -c "import json; print(json.load(open('hilfe/start.json')).get('$1', ''))"; }
git pull -q --ff-only 2>/dev/null   # immer mit dem neuesten Stand anfangen
echo "1/4 Blender einrichten"; bash hilfe/einrichten.sh || exit 1
if [ ! -s raus/messung.txt ]; then
  echo "2/4 Geschwindigkeit messen (beim ersten Mal einige Minuten)"
  $wach "$PY" film.py messen --breite "${MESSBREITE:-1920}" 2>&1 | grep --line-buffered -vE "$leise" | tee raus/messung.neu; grep -q 'Ganzer Film' raus/messung.neu && mv raus/messung.neu raus/messung.txt || { echo "Messen hat nicht geklappt, bitte den Text oben an Claude schicken."; exit 1; }
else echo "2/4 Schon gemessen:"; tail -1 raus/messung.txt; fi
echo "3/4 Auf das Startzeichen warten (Fenster offen lassen)"
until [ "$(wert bereit)" = True ]; do sleep "${WARTEN:-120}"; git pull -q --ff-only || echo "Abgleich mit GitHub hat nicht geklappt, neuer Versuch gleich."; done
echo "4/4 Rendern"; $wach "$PY" film.py rendern "$(wert saetze)" --breite "$(wert breite)" --max-stunden "$(wert max_stunden)" --proben "$(wert proben)" --prozesse "$(wert prozesse)" 2>&1 | grep --line-buffered -E 'fertig|FEHLER|Fehlgeschlagen|Ohne Szene|Auflösung' | tee -a raus/render.log
"$PY" film.py stand && "$PY" film.py schnitt "$(wert saetze)" $TONLOS && { [ "$(uname -s)" = Darwin ] && open raus; echo "Der Film liegt in $PWD/raus/film.mp4"; }
