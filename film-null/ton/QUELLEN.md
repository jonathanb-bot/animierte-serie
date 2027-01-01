# Ton: Herkunft und Aufruf

## Rechte
- **Komposition** (`noten.py`): eigens für diesen Film geschrieben, keine Vorlage, keine Samples aus anderen Stücken.
- **Instrumente:** Klangsatz *FluidR3 GM*, © 2000–2002, 2008 Frank Wen, © 2008 Toby Smithe, **MIT-Lizenz**. Gespielt von *FluidSynth* (LGPL 2.1, nur als Programm benutzt). Schnipsen, Flächen und Hall sind errechnet.
- **Geräusche** (`geraeusche.py`, `klang.py`): vollständig errechnet, keine Aufnahmen.
- **Stimmen** (`stimme/`): Qwen3-TTS 1.7B (Apache 2.0), lokal. Jede Figur ist aus einer Beschreibung entworfen (`besetzung.py`), niemand wird nachgeahmt. Die Aufnahmen sind unbearbeitet, nur Stille am Rand fehlt. Die Mischung gibt allen Zeilen denselben festen Gesamtwert.

## Aufruf
```
bash ton/einrichten.sh                      einmal pro Rechner
python ton/mischen.py                       ganzer Film -> ton/film.wav
python ton/mischen.py --von 601 --bis 618   Ausschnitt -> ton/ausschnitt.wav
python ton/pruefen.py                       mischt, misst alles nach, malt ton/pruefung/pegel.png und spektrum.png
python ton/musik.py [glocke]                Liste aller Stücke, oder eines allein nach ton/pruefung/
python ton/geraeusche.py [fingerschlag]     alle Geräusche testen, oder eines allein nach ton/pruefung/
```

## Regeln des Films
- Wenn Kael ablehnt, hört alles auf: `STILLE` in `plan.py`. Ausnahme mit Absicht: 809, da spielt alles weiter.
- Leitmotiv „Null“: D–A–F, der Grundton fehlt. Er erklingt nur einmal, auf „Schöpfer“ (725).
- Kael hat einen Groove aus Bass und Schnipsen (immer 104 Schläge), Malzar Orgel und D–Es, Leon Trompeten in B.
- Zeitpunkte, die das Bild vorgibt, stehen gesammelt oben in `plan.py`. Ändert sich eine Szene, nur dort ändern.
- `zeiten.json`: je Zeile `dauer, saetze, worte, huelle` (24 Werte pro Sekunde, 0–1, für den Mund) und `aufnahme`.
