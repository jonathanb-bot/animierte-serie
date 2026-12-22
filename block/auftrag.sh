#!/bin/bash
# Kurze Folge auf GitHub rendern lassen (statt ~3 h hier): ./auftrag.sh folge-22 de|en   (vorher: Standbilder geprüft)
# Macht ton.m4a, committet den Ordner, startet den Workflow block-quer-rendern.yml (format=hoch, 10-s-Stücke). Ergebnis: Release <folge>[-en].
set -e; cd "$(dirname "$0")/.."; F=$1; S=${2:-de}
[ "$S" = en ] && export SPRACHE=en; python3 block/lang.py block/$F --ton
git add block/$F && (git diff --cached --quiet || git commit -qm "Vorproduktion $F ($S): Szene, Ton [skip ci]

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01GwfrtptQvRjaZN5RTsun4S")
git pull -q --rebase --autostash origin taeglich
git push -q origin taeglich
gh api -X POST repos/jonathanb-bot/animierte-serie/actions/workflows/block-quer-rendern.yml/dispatches -f ref=main -f "inputs[folge]=$F" -f "inputs[sprache]=$S" -f "inputs[format]=hoch" -f "inputs[stueck]=10" && echo "Render gestartet: $F $S"
