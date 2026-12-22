#!/usr/bin/env python3
"""Drehbuch-Prüfung vor dem Sprechen (22.12., Bericht „Blockstadt Videos sichtbar verbessern“).
    python3 block/drehbuch_pruefen.py block/folge-NN            prüft zeilen.py und, falls vorhanden, szene.js
FEHLT = vor der Stimme ändern, PRÜFEN = selbst entscheiden (das Programm erkennt nur Wörter, nicht den Sinn)."""
import importlib.util, re, sys
from pathlib import Path

ordner = Path(sys.argv[1]); spz = importlib.util.spec_from_file_location("zeilen", ordner / "zeilen.py"); m = importlib.util.module_from_spec(spz); spz.loader.exec_module(m)
zeilen = m.zeilen; rein = [re.sub(r"^\w+:\s*", "", z) for z in zeilen]; W = [len(z.split()) for z in rein]; fehler = 0


def melde(ok, text, hart=True):
    global fehler
    fehler += (not ok) and hart
    print(("ok     " if ok else "FEHLT  " if hart else "PRÜFEN ") + text)


held = re.compile(r"\b(du|dich|dir|dein\w*|ich|mich|mir|mein\w*|euch|eure\w*|wir|uns|opa|oma|mama|papa|bruder)\b", re.I)
n = sum(W); melde(150 <= n <= 190, f"{n} Wörter in {len(zeilen)} Zeilen, etwa {n / 2.3 + 3:.0f} s (Ziel 150–190 Wörter, 70–80 s)")
s1 = re.split(r"(?<=[.!?])\s", rein[0]); erster = next((s for s in s1 if len(s.split()) > 3), rein[0])
melde(len(erster.split()) <= 12, f"Satz 1 hat {len(erster.split())} Wörter (höchstens 12): {erster}")
melde(bool(held.search(rein[0])), "du/ich kommt schon in der ersten Zeile vor")
lang = [i for i, w in enumerate(W) if w > 17]; melde(not lang, f"keine Zeile über 17 Wörter {lang or ''}", False)
luecke = beste = start = 0
for i, z in enumerate(rein):
    luecke = 0 if held.search(z) or zeilen[i] != z else luecke + 1
    if luecke > beste: beste, start = luecke, i - luecke + 1
melde(beste <= 2, f"längster Abschnitt ohne dich oder deine Familie: {beste} Zeilen (ab Zeile {start}; höchstens 2, sonst Erklärblock)")
fam = [i for i, z in enumerate(zeilen) if re.match(r"^\w+:", z)]; melde(2 <= len(fam) <= 5, f"{len(fam)} Zeilen mit eigener Stimme {fam} (gut: 3–4)", False)
folge = [i for i, z in enumerate(rein) if re.search(r"\b(also|deshalb|darum|aber|doch|sonst|damit|weil|deswegen|trotzdem)\b", z, re.I)]
melde(len(folge) >= 4, f"{len(folge)} Zeilen mit deshalb/aber-Verbindung {folge} (mindestens 4)")
melde(not re.search(r"echter fakt|fortsetzung folgt|schreib\w* .*kommentar", " ".join(rein), re.I), "nichts Verbotenes (Echter Fakt, Fortsetzung folgt, Kommentar-Aufruf)")
if (ordner / "szene.js").exists():
    s = (ordner / "szene.js").read_text(); teil = s[s.find("sh(E["):]
    karten = set(re.findall(r"\bkarte\(\s*(?:B\.T\(\{ de: )?\"([^\"]+)\"", teil)) | set(re.findall(r"\bplus\(\s*(?:B\.T\(\{ de: )?\"([^\"]+)\"", teil)); zaehler = len(re.findall(r"Z_\.zaehler = \{ wert: (?:B\.T|Math)", teil))
    melde(len(karten) + zaehler <= 8, f"{len(karten) + zaehler} Texttafeln/Zähler im Bild (höchstens 8)")
    melde("neuerLook(" in s, "neuer Look eingeschaltet (B.neuerLook())"); melde("spricht:" in s or not fam, "sprechende Figuren haben spricht: true (Mund folgt der Stimme)")
print("\nSelbst beantworten:\n  1. Was geht verloren, wenn es schiefgeht, und steht das bis Sekunde 40 im Text?\n  2. Welche drei Szenen löst du selbst aus (nicht sehen oder hören)?\n  3. Wer lacht dich aus oder arbeitet gegen dich, und wie geht das aus?"
      "\n  4. Bringt Satz 2 eine neue Tatsache oder ein Geständnis statt Stimmung?\n  5. Wo ist die eine Pause von 0,6–1 s vor der größten Enthüllung?\n  6. Sieht man zu jedem Verb im Text die Handlung im Bild (Hand berührt den Gegenstand)?")
print(f"\n{fehler} Punkte fehlen"); sys.exit(1 if fehler else 0)
