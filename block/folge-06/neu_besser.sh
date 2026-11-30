#!/bin/bash
# Ein Zeilenbereich neu; behalten nur, wenn alle neuen Abschnitte näher an 206 Hz liegen als der alte Wert ($3 Hz).
A=$1; B=$2; ALT=$3; O=${SPRACHE:+en/}
cp ${O}stimme.wav /tmp/claude-0/s_bak.wav; cp ${O}plan.json /tmp/claude-0/p_bak.json
VERSUCHE=${VERSUCHE:-5} GRUPPE=${GRUPPE:-1} python3 neu_abschnitt.py $A $B > neu_$A.log 2>&1 || { cp /tmp/claude-0/s_bak.wav ${O}stimme.wav; cp /tmp/claude-0/p_bak.json ${O}plan.json; echo "Zeile $A: Fehler/Kontingent"; tail -1 neu_$A.log; exit 1; }
F=$(grep "eingesetzt" neu_$A.log | tail -1); echo "Zeile $A: $F"
python3 - "$F" "$ALT" <<'PY' || { cp /tmp/claude-0/s_bak.wav ${O}stimme.wav; cp /tmp/claude-0/p_bak.json ${O}plan.json; echo "  → schlechter, alter Stand bleibt"; exit 0; }
import sys, re, math
fs=[float(x) for x in re.findall(r"\[(\d+), [\d.]+\]", sys.argv[1])]; alt=float(sys.argv[2])
d=lambda f: abs(12*math.log2(f/206)); sys.exit(0 if max(map(d,fs)) < d(alt) else 1)
PY
echo "  → besser, übernommen"
