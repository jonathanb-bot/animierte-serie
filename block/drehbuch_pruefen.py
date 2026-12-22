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
# 0,413 s pro Wort: gemessen an folge-06 bis folge-21 (Pausen inklusive)
n = sum(W); melde(150 <= n <= 190, f"{n} Wörter in {len(zeilen)} Zeilen, etwa {n * 0.413:.0f} s (Ziel 160–180, höchstens 190 Wörter)")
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

# ---------- Handlung (22.12., Bericht „Blockstadt Handlung richtig aufbauen“, Bauplan block/bauplan.md) ----------
# In zeilen.py steht HANDLUNG = {...}: Texte zu wunsch/gegner/satz, sonst die Zeilennummer (ab 0). Lage = Anteil der Wörter bis zur Mitte der Zeile.
H = getattr(m, "HANDLUNG", None)
FELDER = {"einsatz": (0, .40, "Was verloren geht, ist genannt"), "saat": (.08, .55, "Hinweis für die Schlusswendung, getarnt"), "versuch": (.15, .75, "ein Versuch oder Vorteil geht schief"),
          "kippt": (.36, .62, "Die Regel wendet sich gegen dich, durch deine eigene Tat"), "entscheidung": (.58, .88, "Du entscheidest sichtbar, beides kostet etwas"),
          "preis": (.60, 1, "Was am Ende fehlt oder abgegeben wird"), "ernte": (.84, 1, "Die Saat kommt zurück und gibt dem Anfang neuen Sinn")}
if not H:
    melde(False, "HANDLUNG fehlt in zeilen.py (Vorlage und Bedeutung: block/bauplan.md)")
else:
    for k, was in (("satz", "Weil ich X will, tue ich Y, dadurch passiert Z, also muss ich A oder B wählen"), ("wunsch", "was du bis wann willst"), ("gegner", "wer mit Gesicht dagegen ist und warum")):
        melde(len(str(H.get(k, "")).split()) >= 3, f"{k}: {H.get(k) or 'leer – ' + was}")
    summe = [sum(W[:i]) for i in range(len(W) + 1)]
    for k, (von, bis, was) in FELDER.items():
        i = H.get(k)
        if not isinstance(i, int) or not 0 <= i < len(zeilen): melde(False, f"{k}: keine gültige Zeilennummer – {was}"); continue
        q = (summe[i] + W[i] / 2) / n; melde(von <= q <= bis, f"{k}: Zeile {i} bei etwa {q * 75:.0f} s (Soll {von * 75:.0f}–{bis * 75:.0f} s) „{rein[i][:52]}“")
    ok = all(isinstance(H.get(k), int) for k in FELDER)
    if ok:
        melde(H["saat"] < H["kippt"] < H["entscheidung"] <= H["preis"] and H["entscheidung"] < H["ernte"], "Reihenfolge Saat → Kippen → Entscheidung → Preis/Ernte")
        melde(bool(re.search(r"\b(du|ich|ihr|wir)\b", rein[H["entscheidung"]], re.I)), "in der Entscheidungszeile handelst du selbst")
        melde(len(zeilen) - 1 - H["ernte"] <= 1, "nach der Wendung kommt höchstens noch eine Zeile (nichts erklären)")
melde(not re.search(r"(ganz|kreide)?blass|vor (fünfzig|sechzig) jahren|seit (fünfzig|sechzig) jahren", " ".join(rein), re.I), "nicht wieder „Opa wird blass / hatte das schon vor 50 Jahren“ (b14, b15, b16, b18)", False)
melde(not re.search(r"ganze[nr]? welt|weltweit|im fernsehen|nachrichten", " ".join(rein), re.I), "Schritt „ganze Welt/Fernsehen“ nur, wenn er danach etwas für dich ändert (in 11 von 13 Folgen tat er das nicht)", False)
if (ordner / "szene.js").exists():
    s = (ordner / "szene.js").read_text(); teil = s[s.find("sh(E["):]
    karten = set(re.findall(r"\bkarte\(\s*(?:B\.T\(\{ de: )?\"([^\"]+)\"", teil)) | set(re.findall(r"\bplus\(\s*(?:B\.T\(\{ de: )?\"([^\"]+)\"", teil)); zaehler = len(re.findall(r"Z_\.zaehler = \{ wert: (?:B\.T|Math)", teil))
    melde(len(karten) + zaehler <= 8, f"{len(karten) + zaehler} Texttafeln/Zähler im Bild (höchstens 8)")
    melde("neuerLook(" in s, "neuer Look eingeschaltet (B.neuerLook())"); melde("spricht:" in s or not fam, "sprechende Figuren haben spricht: true (Mund folgt der Stimme)")
print("\nSelbst beantworten:\n  1. Vertausche zwei mittlere Zeilen: Geht die Geschichte dann kaputt? Wenn nicht, ist es nur eine Aufzählung.\n  2. Streiche alle Zeilen mit dir: Läuft die Handlung trotzdem weiter? Dann bist du nur Zuschauer."
      "\n  3. Würde jedes Kind sofort dieselbe Wahl treffen? Dann ist die Entscheidung keine.\n  4. Ändert jeder Schritt die ART des Problems oder nur die Zahl?\n  5. Lies nur die ersten zwei und die letzten zwei Zeilen: Reden sie über dasselbe?"
      "\n  6. Reden zwei aus der Familie einmal direkt miteinander oder streiten?\n  7. Bringt Satz 2 ein Geständnis oder eine Tatsache statt Stimmung?\n  8. Sieht man zu jedem Verb die Handlung im Bild, und wo ist die eine Pause von 0,6–1 s?")
print(f"\n{fehler} Punkte fehlen"); sys.exit(1 if fehler else 0)
