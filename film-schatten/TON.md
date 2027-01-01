# Ton: Musik, Geräusche, Mischung

Ziel: ein Ton, der sich wie ein Kinofilm anfühlt, obwohl alles selbst erzeugt ist. Der Erzähler steht immer vorn, Musik und Geräusche tragen die Gefühle.

## Grundlagen
- Zeitplan ohne Blender: `zeitplan.py` (`zeitplan()` liefert pro Satz `nr, von, bis, sprich, saetze, text, worte`; `bei(e, 'Wort')` = Sekunde des Wortes im Satz). Er wird genau, sobald `ton/zeiten.json` (gemessene Stimme) da ist, bis dahin geschätzt. **Alles muss sich aus dem Zeitplan berechnen**, nie feste Filmsekunden eintragen, weil sich die Zeiten noch ändern.
- Stimme: `ton/stimme/NNN.flac` (24 kHz mono, kommt später dazu, Satznummer = Dateiname). Die Stimme wird **nicht bearbeitet** (kein EQ, kein Kompressor, kein Begrenzer, kein Hall, kein Tempo, keine Tonhöhe), nur an die richtige Stelle gelegt. Musik macht Platz (Ducking 6–8 dB unter der Stimme, weiche Rampen).
- Ausgabe: `ton/film.wav` (48 kHz, stereo, nicht committen). Gesamtlautheit um −16 LUFS, Spitzen unter −1 dBFS, erreicht nur über die Pegel von Musik und Geräuschen.
- Aufruf: `python ton/mischen.py` baut alles neu (unter ca. 3 Minuten, zwischengespeichert pro Kapitel), `python ton/mischen.py --von 64 --bis 83` mischt nur einen Ausschnitt zum Prüfen.

## Musik (`ton/musik.py`)
- Noten als Code, gespielt mit einem frei nutzbaren Klangsatz, z. B. `fluidsynth` + `fluid-soundfont-gm` (apt, MIT-Lizenz), dazu selbst gebaute Flächen, Herzschläge, Anstiege und Hall in numpy. Die Lizenz kurz in `ton/QUELLEN.md` festhalten.
- **Leitmotiv „Idas Zeichen“: drei kurze Töne, ein langer.** Erst Spieluhr/Celesta (24), dann versteckt im Bass (51), als Alarm (83), ganz allein im Weiß (115), groß im Orchester (121), am Schluss wieder Spieluhr (147–149).
- Bogen nach Kapiteln (Satznummern, Inhalt in `STORY.md`): 1–10 Geheimnis mit trockenem Humor (Pizzicato, Kontrabass, Ticken) · 11–27 Kindheit, warm, Spieluhr, dann Verlust · 28–42 Schule, frech und federnd · 43–50 Dachkammer, gemütlich bis seltsam · 51–63 Speisesaal nachts, unheimlich, Auftritt Sonntag freundlich und falsch · 64–72 Lichterfest, Jahrmarkt, dann immer größer · 73–74 Sog · **75 „Sitz.“: vollkommene Stille davor und danach** · 76–78 schwebend, riesig, ehrfürchtig · 80–83 Kippen, Motiv als Alarm · 84–95 Verfolgung, Regen, Abstieg, Kino mit verstimmter Spieluhr · 96–103 Rückblende, dann Anwachsen bis zum Biest · 104–109 der große Kampf, Schlagwerk, Chorflächen, Heldenthema · 110–118 Abbruch, nur ein heller Ton, dann fast nichts, **nach 118 eine Sekunde Stille** · 119–126 die Nacht kehrt zurück, das schönste Stück · 127–136 dünn, verloren, dann komisch (Konrad und die Sessel) · 137–139 Wärme, Sonnenaufgang · 140–146 ruhiger Ausklang mit kleinen Scherzen · 147–149 Spieluhr, Winken, letzter Ton offen.
- Pointen atmen lassen: nach trockenen Sätzen (z. B. 4, 37, 50, 66, 95, 109, 138) kurz aussetzen.

## Geräusche (`ton/geraeusche.py` + `ton/plan.py`)
- Selbst erzeugt (numpy: Rauschen, Filter, Resonanzen, Tonfahrten) und im Plan an Satz + Wort/Teilsatz gebunden: `(75, 'vor', -0.05, 'stille', …)`. Die genauen Bewegungen stehen in den Szenen (`szenen/kXX.py`: Zeitpunkte `a`, `b`, `z.bei(…)`).
- Mindestens: Flur mit Hall und Schritten, Laternenflamme, Meer, Möwen, Regen, Donner, Wind, Lampenbrummen, Hebel und Zahnräder, Publikum (Raunen, Jubel, Aufschrei, 4000 Stimmen), Wolf (Knurren, Hecheln, Sprung, Landen), Maus, Krähen, Eimer, Besen, Türen, Zettel, Streichhölzer, Zuckerwatte, Kamera-Wischer bei schnellen Schnitten, Tiefschlag bei Enthüllungen, Anstiege, Glasbruch, Feuer, Sternenglitzern, das Einsaugen der Stille.
- Stereo nutzen (Ort im Bild), Räume über einen einfachen Hall (Flur, Halle, Kino, außen).

## Prüfen
- Spektrum, Lautheit (`ffmpeg … ebur128`), Spitzen, Abstand Stimme zu Musik in jedem Satz (mindestens 10 dB), keine Klicks an Grenzen, Stille an 75 und 118 wirklich still.
- Kein Knistern, kein Rauschen, das stört. Lieber wenige gute Geräusche als viele schwache.
