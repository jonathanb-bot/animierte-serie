#!/bin/bash
# Prüfbilder parallel rendern und zu einem Bogen zusammensetzen.
# hilfe/bogen.sh <zielordner> <breite> <proben> <spalten> gruppe1 gruppe2 ...    Gruppe = 96 oder 97,98 oder 100-102
# ZEIT = Sekunden pro Gruppe (170), ANTEILE = Stellen in jeder Einstellung (.45 oder z. B. .1,.5,.9), P = gleichzeitige Gruppen (3)
H=$(cd "$(dirname "$0")/.." && pwd); PY=${FILM_UMGEBUNG:-$HOME/.film-schatten}/bin/python; Z=$1; B=$2; N=$3; SP=$4; shift 4; rm -rf "$Z"; mkdir -p "$Z"; cd "$H"
printf '%s\n' "$@" | xargs -P ${P:-3} -I{} sh -c "timeout ${ZEIT:-170} $PY pruefen.py '$Z' {} $B $N 2>&1 | grep -E 'FEHLER|VERDECKT|Error|Einst|^ |fehlt' | tail -40"
"$PY" -c "
import sys; sys.path.insert(0, '.')
from engine.regie import kontaktbogen; kontaktbogen('$Z', '$Z.jpg', None, $SP, 480)"; echo "Bogen: $Z.jpg"
