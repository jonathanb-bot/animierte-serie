#!/bin/bash
# Rendert den Film auf diesem Rechner im Hintergrund. Abbrechen und wieder starten geht jederzeit, fertige Bilder bleiben.
# bash hilfe/pc.sh messen | start [Optionen für film.py rendern] | stand | stopp | film
H=$(cd "$(dirname "$0")/.." && pwd); PY=${FILM_UMGEBUNG:-$HOME/.film-schatten}/bin/python; mkdir -p "$H/raus"; L=$H/raus/render.log; I=$H/raus/render.pid; cd "$H" || exit 1
laeuft() { [ -f "$I" ] && kill -0 "$(cat "$I")" 2>/dev/null; }
wach=""; [ "$(uname -s)" = Darwin ] && wach="caffeinate -is"   # der Mac schläft währenddessen nicht ein
case "$1" in
  start) shift; if laeuft; then echo "Läuft schon (Nummer $(cat "$I"))."; exit 0; fi; nohup $wach "$PY" film.py rendern "$@" >>"$L" 2>&1 & echo $! >"$I"; sleep 2; laeuft && echo "Gestartet. Fortschritt: bash hilfe/pc.sh stand" || { echo "Start fehlgeschlagen:"; tail -5 "$L"; exit 1; };;
  stand) "$PY" film.py stand; laeuft && echo "Rendert gerade." || echo "Rendert gerade nicht."; grep -E 'fertig|FEHLER|Fehlgeschlagen' "$L" 2>/dev/null | tail -3;;
  stopp) laeuft && { pkill -P "$(cat "$I")" 2>/dev/null; kill "$(cat "$I")" 2>/dev/null; echo "Angehalten."; } || echo "Es lief nichts."; rm -f "$I";;
  messen) shift; "$PY" film.py messen "$@" 2>&1 | grep -vE '^Fra:|^Saved|WARNING';;
  film) shift; "$PY" film.py schnitt "$@";;
  *) sed -n 2,3p "$0";;
esac
