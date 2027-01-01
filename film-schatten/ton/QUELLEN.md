# Ton: Herkunft und Aufruf

## Rechte
- **Komposition** (Noten in `noten.py`): eigens für diesen Film geschrieben, keine Vorlage, keine Samples aus anderen Stücken.
- **Instrumente:** Klangsatz *FluidR3 GM*, © 2000–2002, 2008 Frank Wen, © 2008 Toby Smithe, **MIT-Lizenz** (Musik damit darf frei und auch gewerblich genutzt werden). Paket `fluid-soundfont-gm` 3.1, liegt nicht im Projekt. Gespielt von *FluidSynth* (LGPL 2.1, nur als Programm benutzt).
- **Geräusche, Flächen, Hall:** vollständig errechnet (`geraeusche.py`, `klang.py`), keine Aufnahmen.
- **Stimme:** `ton/stimme/`, siehe `stimme.py`. Die Mischung legt sie nur an ihre Stelle.

## Aufruf
```
bash ton/einrichten.sh                      einmal pro Rechner
python ton/mischen.py                       ganzer Film -> ton/film.wav (das erste Mal unter einer Minute auf 4 Kernen)
python ton/mischen.py --von 64 --bis 83     Ausschnitt -> ton/ausschnitt.wav
python ton/pruefen.py                       mischt, misst alles nach, malt ton/pruefung/pegel.png und spektrum.png
python ton/musik.py [stern]                 Liste aller Stücke, oder eines allein nach ton/pruefung/
python ton/geraeusche.py [glasbruch]        alle Geräusche testen, oder eines allein nach ton/pruefung/
```
Python-Pakete: numpy, scipy, soundfile (matplotlib nur für `pruefen.py`). Mac zusätzlich: `brew install fluid-synth`.

## Dateien
- `noten.py` Partitur, Stück für Stück · `musik.py` Spieltechnik, Thema, Akkorde · `plan.py` welches Geräusch wann wo · `geraeusche.py` die Klänge · `mischen.py` Ausweichen unter der Stimme, Abstand pro Satz, Stille, Spitzenschutz · `klang.py` Werkzeuge und Anker.
- Nichts hängt an festen Filmsekunden: neue `ton/zeiten.json` oder geänderter Text -> einfach `mischen.py` neu starten. Fehlt ein Wort, an dem etwas hängt, nennt die Fehlermeldung Satz und Wort.
- Die Stimme bekommt nur einen festen Gesamtwert, den `mischen.py` selbst bestimmt (so laut wie ohne Übersteuern möglich). Jonathan hat entschieden: kein Begrenzer, auch wenn der Film damit leiser als −16 LUFS bleibt.
