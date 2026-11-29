#!/bin/bash
# Einen Teil einer Fassung rendern (Bilder VON_GES … BIS_GES), 3 parallele Prozesse. Für lange Fassungen, die nicht in eine
# 2-h-Hintergrundaufgabe passen (29.11.): ./teil_rendern.sh <folge> <plan> <ordner> <von> <bis>
cd "$(dirname "$0")"; F=$1; PLAN=$2; ORD=$3; A=$4; Z=$5; S=$(( (Z - A + 2) / 3 )); mkdir -p "$F/$ORD"
for i in 0 1 2; do V=$((A + i*S)); B=$((A + (i+1)*S)); [ $B -gt $Z ] && B=$Z
  FOLGE=$F VON=$V BIS=$B ORDNER=$ORD PLAN=$PLAN node render.cjs > "$F/r_${ORD}_${A}_$i.log" 2>&1 & done; wait
echo "TEIL FERTIG $F $ORD $A-$Z: $(ls $F/$ORD | wc -l) Bilder im Ordner"
