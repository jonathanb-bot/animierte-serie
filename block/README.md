# Blockstadt – Kurzvideos mit Blockfiguren (Test ab 23.11.2026)

Jonathans Auftrag (22./23.11.): Videos im Stil seines Vorbild-Videos, also eine Nachtstadt mit Blockfiguren und einer Ich-Erzählung („In meiner Stadt …“), dazu eine Kinderstimme.

Am Ende steht eine **offene Frage mit 3 Antworten (A/B/C)**. Die Zuschauer schreiben ihre Wahl in die Kommentare, und **das nächste Video setzt die meistgewählte Antwort um**.

**Test:** 3 Videos, eins pro Tag:

| Folge | Datum | Inhalt |
|---|---|---|
| 1 | 23.11. | erste Folge |
| 2 | 24.11. | nach den Kommentaren zu Folge 1 |
| 3 | 25.11. | nach den Kommentaren zu Folge 2 |

Ausgewertet wird in der nächsten großen Analyse.

**Plattformen und Posten:**
- TikTok und Instagram bekommen die volle Länge.
- YouTube erlaubt höchstens 90 s, dafür gibt es eine eigene gekürzte Fassung (`zusammen_yt.py`).
- Zusätzlich zum täglichen Nischen-Video, höchstens 2 pro Tag und Plattform.

**Dateien:**

| Datei | Inhalt |
|---|---|
| `welt.js` | Stadt (Instanzen + Fenster-Shader), Himmel, Boden, Laternen, Autos, Kraftwerk, Lichtkegel |
| `figuren.js` | Blockfiguren (Hauttöne, Helm, Weste, Mütze, Brille …), `pose()` |
| `wesen.js` | Schatten-Wesen, Himmelslaternen, Funken, Goldstaub |
| `requisiten.js` | Polizei, Notlampen, Gasse, Laden, Lager, Schlafzimmer, Menge, Konfetti |
| `folge-XX/szene.html` | Einstellungen der Folge (Zeiten aus `plan_final.json` bzw. `?plan=plan_yt.json`) |
| `render.cjs` / `mitten.cjs` | Bild für Bild rendern bzw. Standbilder (`FOLGE=folge-01`, `PLAN=plan_yt.json`, `VON`/`BIS` für parallele Teile) |

**Ablauf einer Folge:**

1. `npm ci --ignore-scripts`, dann den Server starten: `python3 -m http.server 8767 --directory block`.
2. Stimme erzeugen mit `stimme.py` (gemeinsam für alle Folgen, seit 23.11. abends):
   - `erzeugen(zeilen, ordner)`: Gemini „Puck“, fröhliche Storytime-Anweisung, kurze Abschnitte, Auswahl nach Sprachmelodie, keine Rundfunk-Kette, keine Tonhöhen-Angleichung (Issue #41).
   - **Tonlage fest (29.11., Jonathan):** genau wie die Akku-Folge `folge-05` – 206 Hz, jeder Abschnitt 197–215 Hz. `erzeugen` fragt neu an, bis ein Abschnitt im Fenster liegt, und meldet sonst „ACHTUNG“. Figurenstimmen: `"opa: …"` (Gacrux), `"mama: …"` (Kore), `"papa: …"` (Orus).
   - Lange Fassungen über 2 h Renderzeit: `teil_rendern.sh <folge> <plan> <ordner> <von> <bis>` in zwei Hintergrundaufgaben.
   - `zusammen(ordner, extra)` (volle Fassung) und `zusammen(ordner, extra, yt=True, ohne=[…])` (YouTube, höchstens 89 s).
   - Folge 1 nutzt noch ihre eigenen Skripte (`folge-01/stimme4.py`, `zusammen*.py`).
3. Standbilder prüfen: `node mitten.cjs alle`.
4. Rendern: in 3 parallelen Teilen, **seit 01.12. nur HD 1080×1920 mit 30 fps** (`SKALA=1.5 FPS=30`, Issue #50; früher 60 fps). Für eine 95-s-Folge dauert das etwa 55 min.
5. Ton erzeugen: `python3 tonspur.py` mit `Ton.mischen()`. Die Stimme liegt automatisch 12 LU über dem Hintergrund (wie im Vorbild), für YouTube mit `PLAN=plan_yt.json STIMME=stimme_yt.wav MIX=mix_yt.wav`.
6. Kodieren: unter 100 MB, weil GitHub keine größeren Dateien annimmt. Zum Beispiel `-c:v libx264 -preset slow -crf 22 -maxrate 7M -bufsize 14M`, Ton auf −14 LUFS.
7. Veröffentlichen:
   - `ausgabe/taeglich-block-bNN.mp4` mit `taeglich/veroeffentlichen.py block-bNN --max-dauer 120 --plattformen tiktok,instagram`.
   - `ausgabe/taeglich-block-bNNk.mp4` mit `--plattformen youtube`.

**Feste Regeln für diese Videos:**
- Kein Kamera-Wackeln.
- Nichts darf flackern: Menge pro Einstellung fest, Fenster in der Ferne geglättet, keine Körnung.
- Ein-Wort-Untertitel in Gelb.
- Große Autos.
- Mitmach-Frage am Ende als 3 Karten A/B/C.


## Flackern und Ruckeln (Jonathan 24.11. abends)

- **Flackern:** Der Software-Renderer lässt in einzelnen Bildern reproduzierbar eine Textur weg (Gras blass, Klassenboden dunkelgrün). Vor dem Kodieren immer `python3 block/entflackern.py <folge>/frames` laufen lassen: ersetzt einzelne (oder 2) Ausreißer-Bilder durch die Mitte der Nachbarn, Originale landen in `<folge>/frames_flacker/`.
- **Ruckeln:** Der Wisch-Übergang dauert seit 24.11. abends nur noch 0,1 s pro Seite (vorher 0,22 s) und ist weicher (`folge.js` → `wisch`, Shader in `welt.js`). Alte Bilder neu rendern: `entflackern.py <frames> --wisch-liste liste.txt`, dann `LISTE=liste.txt node render.cjs` (mit `FOLGE`, `PLAN`).

## Stimme unverändert (Jonathan 24.11. abends, feste Regel)

„Die Stimme soll auf normaler Höhe bleiben, nicht verändern, nicht runtertrimmen. Hintergrundmusik und Soundeffekte kannst du verändern, aber nicht die Stimmen.“
- `stimme.py`: keine Tonhöhen-Anpassung, kein Kompressor, kein EQ, kein Hochpass, kein Tempo (YouTube-Fassung kürzt nur durch Weglassen von Zeilen). Einzige Ausnahme: eine gleichmäßige Verstärkung der ganzen Spur (Spitze −1 dBFS). Auswahl des besten Versuchs je Abschnitt bleibt erlaubt (verändert nichts).
- Zu tiefe Zeilen werden **nicht** mehr angehoben – lieber den Abschnitt neu anfragen.
- `tonbib.mischen`: Musik/Geräusche werden unter die Stimme geduckt und gepegelt; kein Begrenzer auf der Mischung.
- Kodieren: **kein** `loudnorm` (regelt dynamisch und drückt die Stimme), sondern `python3 block/lautheit.py mix.wav mix_fertig.wav` (fester Faktor, ohne Begrenzer; lieber etwas leiser als −14 LUFS).

## Marken, Spiele, Logos (Jonathan 24.11., Issue #42)

Marken und Spiele dürfen genannt und gezeigt werden, Logos möglichst detailgetreu (als Textur auf Leinwand/Schild/Box nachzeichnen). Ältere Hinweise „ohne Marke“, „kein echtes Logo“, „keine Roblox-Namen“ gelten nicht mehr.

## Querformat für lange Videos (27.11., quer/FORMAT-3D.md)

- `FORMAT=quer` (Adresse `?format=quer`) schaltet Engine, Untertitel und Zähler auf 1280×720 um, mit `SKALA=2` 2560×1440. Ohne die
  Angabe bleibt alles Hochformat (pixelgleich geprüft). In Szenen: `B.QUER` (true im Querformat), `Z_.fovQuer` (Standard 1).
- Handy und Videowand zeigen im Querformat die Bildmitte (nicht gestaucht); `kamera.insHandy` füllt die Höhe, nicht die ganze Breite.
- `render.cjs` und `mitten.cjs` starten den Webserver selbst (`server.cjs`); läuft schon einer auf 8767, wird der benutzt.
- Lange Folgen: `block/quer-qNN/`, Stimme/Ton mit `lang.py`, Rendern mit dem Workflow „Querformat 3D rendern“, Ablauf `taeglich/laeufe/quer.md`.

## 2D-Figuren in der 3D-Welt (Jonathan 20.12., Issue #59)

Ab jetzt für alle neuen Folgen: `B.Fg.zweiD()` oben in `szene.js`, Bibliothek in `block/figuren2d.js` (Zeichnung, Gesichter, Posen, 2D-Menge), Familie `block/bibliothek-2d/figuren.js`, Rollen `block/bibliothek-2d/rollen.js`, Übersichtsblätter `node block/bibliothek-2d/blatt.cjs`. Details: `quer/FORMAT-3D.md` → „Figuren: 2D in der 3D-Welt“.
