# Ton „Mauerfall“: Geschichts-Folge → dramatischere Musik geschichte.wav automatisch (THEMA, tonbib.bett_thema), Stimme unbearbeitet (Issue #41).
# Geräusche: Abendstille + tiefer Ton beim Hook, Taschenlampen-Klicks beim Blinken, Fernseh-Piep, tiefer Ton bei „Sofort“, Menge (Jubel leise →
# Sprechchor „Tor auf“), Uhr-Ticken bei 22/23 Uhr, Schranke (Sweep + Klick), Jubel beim Öffnen, Schritte beim Rennen, Hammer-Klicks,
# Glitzer beim Geld, tiefer Ton beim Zettel, Fanfare-Glocken am Schluss.
# Englisch: SPRACHE=en PLAN=en/plan_final.json STIMME=en/stimme_final.wav MIX=en/mix.wav python3 tonspur.py
import sys, os; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from tonbib import Ton
from zeilen import stimmungen
EN = os.environ.get("SPRACHE") == "en"
W = {"mauer": "wall", "opa": "grandpa", "taschenlampe": "flashlight", "blinkt": "flashes", "fernsehen": "tv", "sofort": "immediately", "tausende": "thousands",
     "befehl": "orders", "zehn": "ten", "elf": "eleven", "tor": "open", "öffnet": "opens", "schlagbaum": "barrier", "rennst": "run", "geblinkt": "flashed",
     "hämmern": "hammers", "hundert": "hundred", "morgen": "morning", "wort": "word", "offen": "open"}
T = Ton()
def w(wort, zeile, ende=False):
    try: return T.wz(W.get(wort, wort) if EN else wort, zeile, ende)
    except StopIteration: return T.Z[zeile] + 0.3
T.musik(stimmungen[:len(T.Z)])
def sieg(t, g=0.05):
    for k, m in enumerate([84, 88, 91, 96]): T.fx(t + k * 0.12, T.glocke(m, 1.2), g)
# 0 Hook: tiefer Ton bei „Mauer“
T.fx(w("mauer", 0), T.boom(1.8), 0.04)
# 1 Luftbild: Zahlen-Glocke
T.fx(T.Z[1] + 0.4, T.glocke(76, 1.6), 0.03); T.fx(w("achtundzwanzig", 1) if not EN else T.Z[1] + 2.6, T.boom(1.4), 0.035)
# 2 Taschenlampen-Klicks
for k in range(4): T.fx(w("blinkt", 2) - 0.2 + k * 0.31, T.klick(0.8), 0.05)
# 3 Fernseher an
T.fx(w("fernsehen", 3), T.piep(1800, 0.08), 0.02)
# 6 „Sofort“: tiefer Ton
T.fx(w("sofort", 6), T.boom(2.0), 0.05)
# 7 Papa: kleiner Sweep
T.fx(T.Z[7] + 0.2, T.sweep(300, 900, 0.35), 0.025)
# 8 Menge am Übergang (leiser Jubel/Gemurmel)
T.jubel(T.Z[8] + 0.3, T.E[9] - T.Z[8]); T.fx(w("tausende", 8), T.boom(1.4), 0.03)
# 9 kein Befehl: tiefer Ton
T.fx(w("befehl", 9), T.boom(1.6), 0.04)
# 10 Uhr + Sprechchor
T.uhr(w("zehn", 10) - 0.2, 1.6, 0.05); T.jubel(T.Z[10], T.E[10] - T.Z[10] + 0.3); T.jubel(w("tor", 10) - 0.1, T.E[10] - w("tor", 10) + 0.4)
# 11 Schranke hoch: Klick + Sweep, dann großer Jubel
to = w("öffnet", 11) - 0.2; T.fx(to, T.klick(1.0), 0.08); T.fx(to + 0.1, T.sweep(120, 700, 1.2), 0.04)
T.jubel(to + 0.6, T.E[12] - to); T.jubel(to + 0.9, T.E[12] - to - 0.3); sieg(to + 1.0, 0.04)
# 12 Rennen: Schritte
T.schritte(w("rennst", 12) - 0.2, T.E[12] - w("rennst", 12) + 0.2, abst=0.22, g=0.07)
# 13 Opa: leiser Glitzer am Ende
T.glitzer(T.E[13] - 1.2, 1.2, dichte=5, g=0.018)
# 14 Hämmer: Klicks im Takt
for k in range(int((T.E[14] - T.Z[14]) / 0.52)): T.fx(T.Z[14] + 0.2 + k * 0.52, T.klick(0.9), 0.05)
# 15 Geld: Glitzer + Sieg
T.glitzer(w("hundert", 15) - 0.3, 1.2, dichte=7, g=0.022); sieg(w("hundert", 15), 0.04)
# 16 Zettel: tiefer Ton bei „Morgen“
T.fx(w("morgen", 16), T.boom(2.0), 0.05)
# 17 Schluss: Jubel + Glocken
T.jubel(T.Z[17], T.E[17] - T.Z[17] + 1.4); sieg(w("offen", 17), 0.045); T.fx(w("wort", 17), T.boom(1.6), 0.035)
T.mischen()
