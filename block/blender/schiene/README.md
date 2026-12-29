# „Die Lücke in der Schiene“ – Blender-Short (Weg B, iMac)

Hochkant-Short 1080×1920, 30 fps, 60 s, ohne Ton, weiße Wort-Untertitel. Look nach dem TikTok-Vorbild „Why Perfect Railroads Don't Work“
(warmes, detailliertes 3D-Canyon, Comic-Rundköpfe), aber **eigene Figuren, eigene Einstellungen, eigene Geschichte** (kein Nachbau, Regel #42).
Fakt: Dehnungslücken – Stahl wird bei Hitze länger, eine lückenlose Schiene verbiegt sich („Gleisverwerfung“).

| Datei | Inhalt |
|---|---|
| `werkzeug.py` | Materialien (Comic-Material „toon“ + Umriss), Meshes aus Grundformen, Text, Kamera |
| `welt.py` | Canyon (gemalte Gesteinsbänder), Boden, Schlucht mit Holzbrücke, Gleise A (mit Lücken) und B (lückenlos, Formschlüssel „Schlange“, Glut), echte Schottersteine, Dampfzüge mit Rauch, Schild, Thermometer, Säge, Tasse, Zeitung, Bahnhofshalle, Salonwagen |
| `figuren.py` | Rundkopf-Figuren als Gelenkpuppen (du, Chef, Reicher, Leute), Gesichter, Hüte, Gehen |
| `film.py` | 13 Einstellungen, Licht (Tag/Hitze/Abend/innen), Untertitel, Render-Schleife |
| `zusammen.sh` | Bilder + Untertitel → MP4 (ffmpeg) |

Texturen/HDRIs: Poly Haven (CC0) – `gravel_stones`, `gravelly_sand`, `weathered_planks`, `red_sand`, `kloofendal_48d_partly_cloudy_puresky`, `the_sky_is_on_fire` (2k).

```zsh
B=/Applications/Blender.app/Contents/MacOS/Blender
TEX=~/storys-blender/tex AUS=~/storys-blender $B -b -P film.py -- probe          # Figuren + Züge
TEX=~/storys-blender/tex AUS=~/storys-blender $B -b -P film.py -- 1 1800         # alle Bilder (überspringt fertige)
TEX=~/storys-blender/tex AUS=~/storys-blender $B -b -P film.py -- untertitel
zsh zusammen.sh
```
Testen in der Cloud: `~/blender-venv` mit bpy 5.3.1 + `apt-get install libegl1 libgl1-mesa-dri` → EEVEE läuft per Software (SKALA=0.25 SAMPLES=4, ~8 s pro Bild).

**Stand 29.12.:** fertig gerendert auf dem iMac (EEVEE, ~5 s pro Bild, 48 Samples, gesamt ~2,5 h). Video: `~/storys-blender/ausgabe/die_luecke_in_der_schiene.mp4` (1080×1920, 30 fps, 60 s, 41 MB, ohne Ton). Endkontrolle alle 1,5 s bestanden.
Skripte kommen auf den iMac per `curl` von raw.githubusercontent.com (Repo öffentlich, immer mit Commit-ID in der URL).
