#!/usr/bin/env python3
"""Welche Memes sind gerade frisch? (Jonathan 23.12.)
    python3 block/memes.py [JJJJ-MM-TT]        Liste für den Tag, an dem die Folge ERSCHEINT (Standard: heute)
    python3 block/memes.py --benutzt NAME bNN  trägt eine Folge beim Meme ein
frisch = benutzen · kühlt ab = nur noch kleiner Hintergrund-Gag · vorbei = nicht mehr benutzen, außer als Witz über alte Memes."""
import datetime as dt, json, sys
from pathlib import Path

D = Path(__file__).with_name("memes.json"); d = json.loads(D.read_text(encoding="utf-8")); arg = sys.argv[1:]
if arg[:1] == ["--benutzt"]:
    if len(arg) != 3: sys.exit("So: python3 block/memes.py --benutzt NAME bNN")
    t = [m for m in d["memes"] if arg[1].lower() in m["name"].lower()]
    if len(t) != 1: sys.exit(f"Name nicht eindeutig: {[m['name'] for m in t]}")
    if arg[2] not in t[0]["benutzt"]: t[0]["benutzt"].append(arg[2])
    D.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print(t[0]["name"], t[0]["benutzt"]); sys.exit()
heute = dt.date.today(); tag = dt.date.fromisoformat(arg[0]) if arg else heute
alter = (heute - dt.date.fromisoformat(d["stand"])).days
print(f"Liste vom {d['stand']} ({alter} Tage alt)" + (" → VERALTET: zuerst neu suchen (block/MEMES.md)" if alter > 7 else ""))
for m in sorted(d["memes"], key=lambda m: m["zuletzt_gesehen"], reverse=True):
    rest = (dt.date.fromisoformat(m["zuletzt_gesehen"]) + dt.timedelta(days=m["halt"]) - tag).days
    lage = "frisch    " if rest >= 7 else "kühlt ab  " if rest >= 0 else "vorbei    "
    print(f"{lage} {m['name']} (seit {'' if m.get('seit_genau', True) else 'ungefähr '}{m['seit']}, benutzt: {', '.join(m['benutzt']) or 'noch nie'})\n           {m['bei_uns']}")
