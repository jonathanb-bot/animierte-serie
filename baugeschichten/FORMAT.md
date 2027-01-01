# Baugeschichten – Format und feste Regeln (Jonathan 29.12., Issue #69)

> Jonathan, 29.12.: „Eine Geschichte in dieser Art … das könnte auch zum Beispiel sein, wie ein bestimmtes auffälliges Museum
> oder irgendwie sowas gebaut wird … dass du einmal alles überdenkst an Regeln für Farbe, für die Zeichnung, für die Figuren,
> dass es alles genau so aussieht.“

**Gilt nur für dieses Format** (eigene Folgen, eigener Ordner). Blockstadt, Querformat 3D und alle anderen Serien bleiben,
wie sie sind (dort gelten weiter #67 „3D-Figuren“ usw.).

**Vorbilder (nur Aufbau und Look, nie Figuren, Szenen oder Handlung 1:1, Regel #42):**
1. „Why Perfect Railroads Don't Work“ (TikTok, hochkant, 65 s): Schienen mit Dehnungslücken gegen die „perfekte“ Schiene.
2. „Why the Ugly Bridge Survived the Storm“ (TikTok-Teil eines 16:9-Videos, 4:12 min): Brücke mit 1.000 Löchern gegen die
   glatte Brücke, die im Wind schwingt.

Messwerte, Ablauf der Vorbilder und Vergleich mit unserem ersten Versuch: `baugeschichten/vorbilder.md`.
Erster Versuch: „Die Lücke in der Schiene“ (`block/blender/schiene/`, Release `schiene-short-60s`).

---

## 1. Was eine Baugeschichte ist

Ein **echter Fakt aus Technik oder Architektur**, erzählt als witzige, spannende Geschichte:
**Die hässliche, seltsame Lösung gewinnt – die schöne, „perfekte“ scheitert.** Oder: Warum ein auffälliges Bauwerk
(Museum, Brücke, Turm, Damm, Bahnhof …) genau so gebaut wurde, obwohl alle darüber gelacht haben.

- Der Fakt muss stimmen (Quelle notieren in `folgen.json`). Übertreiben darf man nur die Bilder (Brücke wellt 1 m, Schiene
  biegt sich wie eine Schlange), nie die Ursache.
- **Du bist die Hauptfigur** (#31): „Du bist der jüngste Ingenieur auf der Baustelle.“ Alle anderen gehören zu dir
  („dein Chef“, „deine Arbeiter“).
- Die Figuren sind **erfunden**. Bei echten Bauwerken: keine echten Personen als Comicfigur, keine erfundenen Zitate
  echter Architekten. Die Geschichte ist „angelehnt an“, der letzte Satz nennt den echten Fakt („So steht es heute in Paris.“).
- Zielgruppe Teens ab 13 und junge Erwachsene (#68), kein Horror (#54), keine Gewalt im Bild.

## 2. Bauplan der Handlung (beide Vorbilder folgen exakt diesem Muster)

| # | Takt | Kurz (60–70 s) | Lang (16:9) | Beispiel aus den Vorbildern (nur Muster) |
|---|---|---|---|---|
| 1 | **Haken: die verrückte Tat** – erstes Bild und erster Satz zeigen das Seltsame, „mit Absicht“ | 0–3 s | 0–5 s | Löcher in die neue Brücke schneiden |
| 2 | **Wettrennen + Einsatz**: zwei Firmen bauen um die Wette, wer zuerst fertig ist, gewinnt alles (Kunden, Maut für 50 Jahre) | 3–10 s | 5–15 s | |
| 3 | **Du + Spleen**: jüngster Ingenieur, 1–2 komische Merkmale (Notizbuch, Drachen …), andere lachen | 10–14 s | 15–30 s | |
| 4 | **Chef läuft lila an** + kurzer Dialog-Gag, du weigerst dich (höflich) | 14–22 s | 30–65 s | „Warum sehe ich einen Fisch?“ |
| 5 | **Rivale**: glatt, elegant, schön, fertig zuerst, wird gefeiert, lacht dich aus | 22–30 s | 65–100 s | Eröffnung mit Kapelle und Torte |
| 6 | **Spott**: Zeitung gibt dir einen Spitznamen, Kunden weg, ein Running Gag | 30–36 s | 100–135 s | „Klack-Klack-Linie“ |
| 7 | **Uhr tickt / Vorzeichen**: kleine Warnung, die keiner ernst nimmt („Niemand dachte sich was dabei. Vielleicht hätten sie das sollen.“) | 36–40 s | 135–175 s | |
| 8 | **Natur eskaliert in Stufen mit Zeitangabe** (Mai → Juli, Oktober → Dezember), jedes Mal ein Alltagsbild | 40–55 s | 185–235 s | Münze passt in die Lücke → nur noch ein Blatt Papier |
| 9 | **Wende**: deine Lösung hält, die perfekte versagt spektakulär | 55–65 s | 235–250 s | Schiene schlägt aus wie eine Schlange |
| 10 | **Schluss**: auf dem Höhepunkt enden oder trockene Pointe; letzter Satz = echter Fakt | letzte 3 s | letzte 5 s | |

- Alle 8–12 s eine Steigerung (#47), mindestens 3 Lacher pro Minute (trockener Humor: wörtlich genommene Übertreibungen,
  kleine Absurditäten wie „Sein Hut folgt ihm hinaus.“).
- Running Gags über die ganze Folge (z. B. Mautkassierer strickt erst eine Mütze, dann eine Mütze für das Häuschen).
- Langform: ein Satz „Liken und Abonnieren unterstützt mich sehr …“ bei ca. 25–45 s (#58), Kommentarfrage vor der Wende
  („Würdest du über die Käsereibe fahren oder über die glatte?“). Am Ende kein Aufruf.
- Nie „Fortsetzung folgt“ (#11), nie „Folge mir für Teil 2“ (#68). Drehbuch vorher mit `block/drehbuch_pruefen.py` testen.

## 3. Farbe

Ziel: **hell, satt, sonnig, sauber** – wie ein Spielzeugland bei bestem Wetter. Gemessen an den Vorbildern:

| Wert (Mittel über das ganze Video) | Vorbild 1 | Vorbild 2 | unser Schienen-Short | **Ziel** |
|---|---|---|---|---|
| Helligkeit (HSV-V) | 0,65 | 0,58 | 0,47 – zu dunkel | **0,58–0,68** |
| Sättigung (HSV-S) | 0,49 | 0,37 | 0,50 | **0,37–0,52** |

Prüfen mit `python3 baugeschichten/farbcheck.py <video oder Bildordner>` (vor dem Veröffentlichen Pflicht).

**Feste Farben (gemessen, ±10 %):**

| Was | Farbe | Regel |
|---|---|---|
| Himmel oben | `#0567bd` → zum Horizont heller `#8ec8f0` | kräftiges Blau, weiche weiße Haufenwolken, nie grau |
| Wasser | `#43b4ca` türkis, tief `#1a6ab8` | glänzend, leichte Wellen, Spiegelungen |
| Wiese | `#8ba849`, sonnig `#9cc84a` | gelbgrün, sattes Gras |
| Wald (Tannen) | nah `#28511b`, fern `#6b9569` (Dunst) | dichte Nadelwälder als Rahmen |
| Fels | Alpen `#b9b4b2` mit Schnee, Canyon rot-orange-lila gebändert | Hintergrund in mehreren Schichten mit Dunst/Wolkenbändern |
| Dächer, Holz | `#a5531f`, `#c08a54` | warme Akzente |
| Beton, Kirche, Mauern | `#bcc0c2`, `#eeede2`, `#ddd1b5` | hell und sauber |
| Signalfarben am Bauwerk | Rot `#d8261c`, Gelb `#f2c200`, Weiß | **unser Bauwerk kräftig (rot/gelb)**, **Rivale weiß/silber** – sofort unterscheidbar |
| Schatten | bläulich-neutral, weich | nie schwarz, kein „Absaufen“ (höchstens 3 % fast schwarze Bildpunkte außer Umrissen) |

- Jede Kulisse hat **eine Grundstimmung** (Tag sonnig ist Standard). Nacht = tiefes Blau `#1c2c5a` mit warmen Lampen,
  Innenräume = warmes Licht, Abend = Orange/Rosa. Kein Grau-in-Grau, kein Nebelbild.
- Licht in Blender: Sonne kräftig, Himmel-HDRI mit erhöhter Sättigung, Ansicht „Standard“ (Abschnitt 9), Luftdunst in der
  Ferne. Lieber eine Stufe heller als dunkler – aber große Flächen nie fast weiß: Weiß (Marmor, Stahl, Glas) braucht
  satte Nachbarn (Himmel, Pflaster, Rohre, Teppich), sonst fällt die Sättigung unter 0,37 (Folge 1, Prüfrunde 2: 0,24).
- Innenräume: Flächenlampen ohne Schatten unter der Decke plus leicht selbstleuchtende Decke; keine Punktlampen nahe an
  Figuren oder Requisiten (überstrahlt zu Weiß).

## 4. Zeichnung der Figuren

Die Figuren sind **flach gezeichnet (2D)** und stehen in der 3D-Welt – genau wie in beiden Vorbildern. Keine 3D-Puppen
(die Rundkopf-Puppen aus `block/blender/schiene/figuren.py` sind dafür zu plump und zu steif).
Ausnahme von #67 nur für dieses Format, weil der Look „genau so“ sein soll.

**Maße in Kopfdurchmessern K** (gemessen am Vorbild, ±10 %):

| Teil | Form | Maß |
|---|---|---|
| Kopf | fast exakter Kreis (Breite : Höhe = 1 : 0,95), **gebrochenes Weiß `#ecebe8`**, keine Hautfarbe | 1 K |
| Rumpf | abgerundetes Rechteck („Bohne“), unten leicht schmaler, mit Kleidung | Höhe 0,8 K + Hose 0,3 K, Breite 0,55–0,65 K (dicke Figuren 0,8–0,9 K) |
| Hals | keiner – der Kopf sitzt direkt auf dem Rumpf und überlappt ihn ein wenig | |
| Arme | dunkle Striche (Farbe wie Umriss), mit Ellbogen | Länge 0,85 K, Dicke 0,035 K |
| Hände | **hell-beige `#e9d2b1`**, Umriss, Faust oder 4 Finger + Daumen | 0,2 K |
| Beine | dunkle Striche, kleine dunkle Schuhe | Standard 0,5–0,7 K; lange dürre Beine (1,2 K) nur als Merkmal einzelner Figuren |
| Ohr | kleiner beiger Kreis `#f6d2b1` mit Innenstrich, **innen im Kopfkreis** auf der Seite, die vom Blick weg zeigt | 0,12 K |
| Gesamthöhe ohne Haare/Hut | | ca. 2,6–2,8 K (Kopf = gut ein Drittel der Figur) |

**Linie:** ein **fast schwarzer Umriss `#1a1416`**, überall gleich dick **3,5–4 % von K** (bei 1080p und Kopf 170 px
also ca. 6 px), um Kopf, Rumpf, Hose, Hände, Haare, Hüte, Kragen, Taschen. Leicht handgezeichnet, runde Enden, keine
Schraffur.

**Füllung:** flache Farben + **eine** weiche Schattenstufe auf der lichtabgewandten Seite (Kleidung ca. 15 % dunkler,
Kopf ca. 8 % grau). Kein Glanz, keine Verläufe, kein Szenenlicht auf den Figuren außer einer leichten Farbtönung
bei Nacht/Innen (15–25 %). Die Figuren **werfen einen weichen Schatten** auf den Boden.

**Gesicht:**
- Augen: schwarze stehende Ovale (Breite 0,07 K, Höhe 0,09 K), Abstand 0,28–0,32 K, Höhe etwas über der Kopfmitte.
  Lachen = umgedrehte Bögen ^ ^, Schreck = weiße Kreisaugen mit Punkt, Halbaugen = halb geschlossen (arrogant/verschmitzt).
- Brauen: dicke schwarze Striche (0,04 × 0,15 K), sie tragen die Gefühle.
- Mund: einfacher Strich (0,15–0,2 K); offen dunkelrot mit Zunge; Wut = Zähne. **Keine Nase.**
- Wangen: zarte rosa Ovale nur bei Freude, Verlegenheit, Verliebtheit.
- **Blickrichtung:** Der Kopf bleibt ein Kreis. Für die ¾-Ansicht wandern Augen, Brauen und Mund zur Blickseite
  (bis 0,25 K), auf der anderen Seite erscheint das Ohr. Der Rumpf bleibt gleich, Kleidungsdetails rücken mit.

**Merkmale statt Gesichter:** Jede Figur erkennt man an **einem großen Merkmal** (Frisur, Schnurrbart, Hut, Schal) und
**einer Kleidungsfarbe**. Die Merkmale sind groß und übertrieben (Schnurrbart halb so breit wie der Kopf).

**Feste Besetzung (eigene Figuren, gleiche Zeichenart wie im Vorbild – gebaut in `baugeschichten/blender/figuren2d.py`, Figurenblatt `figurenblatt.py`):**

| Figur | Merkmal | Farben |
|---|---|---|
| **Du** – jüngster Ingenieur | wilde braune Stachelhaare, Bleistift hinter dem Ohr | T-Shirt grün `#3fa34d`, Jeans `#2a4674` |
| **Dein Chef** | Glatze mit grauem Haarkranz, großer grauer Walross-Schnurrbart, runde Brille, Uhrkette; **läuft vor Wut lila an** (`#a86ac0`) | Anzug dunkelblau `#2d3f6b`, Revers `#22325a`, rote Fliege, goldene Knöpfe |
| **Der Rivale** | sehr groß und schmal (lange Beine), blonde Tolle mit Seitenscheitel, rote Nelke, lacht mit der Hand vor dem Mund | weißer Anzug `#f4f2ec`, Krawatte hellblau `#7fc4e8` |
| **Nebenfiguren** | Arbeiter mit Bauhelm, Reporterin (rote Bob-Frisur), Kind mit Kappe, Menge in 8 Varianten | je eine kräftige Grundfarbe |

Höchstens 3 handelnde Figuren gleichzeitig, Menschenmengen sichtbar im Bild (#49).

**Ausdrücke (Pflichtsatz):** neutral, verschmitzt (Halbaugen + schiefes Grinsen), breit lachen, stolz/arrogant (Kinn hoch),
wütend (Zähne, Brauen tief), **lila vor Wut**, Schreck (Kreisaugen, O-Mund), verlegen (Wangen, Schweißtropfen), traurig,
seekrank (grünlich), schlafend.

**Bewegung:** leicht federnd, Arme drehen frei (Gesten zu jedem Satz), Squash & Stretch bei Sprüngen, Blinzeln alle 3–5 s,
Mund nach Stimme, Hände greifen wirklich (#22.12.). Nichts steckt ineinander (#46).

## 5. Welt und Kulissen

- **Echte 3D-Welt, stilisiert**: saubere Formen mit weichen Kanten, leicht übersättigte Texturen (Poly Haven, CC0),
  viel Vegetation, Fernkulisse in Schichten (Berge/Canyon/Stadt) mit Dunst- und Wolkenbändern.
- **Jeder Ort lebt**: Hintergrundfiguren mit eigenen Tätigkeiten, Autos, Züge auf Viadukten, Vögel, Fahnen, Rauch.
- **Das Bauwerk der Folge ist der Star** und kommt in zwei Versionen vor (unseres: kräftig, auffällig, „hässlich“;
  das des Rivalen: weiß, glatt, elegant). Beide sind detailreich gebaut (Geländer, Nieten, Laternen, Schilder).
- **Gag-Requisiten** erzählen mit: Torte mit Schrift, Zeitung mit Schlagzeile, Schilder, Notizbuch, Popcornwagen.
  Schrift in der Welt immer auf Deutsch (Marken und Logos erlaubt, #42).
- Pro Folge mindestens **3 Orte** (Baustelle/Bauwerk, Büro oder Innenraum, Ort der Leute wie Bahnhof/Mautstelle/Platz).
- Physik-Momente groß zeigen: Nahaufnahme (Münze in der Lücke, Fisch unter der Fahrbahn), dann Totale.

## 6. Kamera und Schnitt

- **Neue Einstellung alle 2–4 s** (Kurzform 18–25 Einstellungen pro Minute). Unser erster Versuch hatte nur 13 in 60 s.
- **Die Kamera ist immer in Bewegung**: Fahrten, Schwenks, Drohnenflüge über das Bauwerk, Kreisfahrten um Figuren.
  Übergänge oft als schnelle Fahrt mit Bewegungsunschärfe. Kein Wackeln.
- Mischung pro Takt: Totale (Bauwerk, Landschaft) → Halbnah (zwei Figuren, Gegenspieler links/rechts) → **Großaufnahme**
  bei jeder Pointe (Kopf 30–50 % der Bildhöhe) → Detail/Insert (Gag-Requisite) → Fahrer-Sicht (POV).
- Kamera meist **tief** (Kniehöhe der Figuren oder knapp über dem Boden), Figuren groß im Bild, nie verloren in der Fläche.
- Tiefenunschärfe bei Nah- und Detailbildern (f/2–4), Bewegungsunschärfe bei schnellen Fahrten.

## 7. Untertitel

- 1–3 Wörter, wortgenau zur Stimme, **weiß, sehr fett** (Arial Black / Arial Rounded Bold), **dicker schwarzer Rand**
  (ca. 12 % der Schrifthöhe) + weicher Schatten; **Schlüsselwörter gelb `#ffe14a`** (1–2 pro Satz).
- Hochkant: Bildmitte, Grundlinie bei ca. 68–72 % der Bildhöhe, Versalhöhe ca. 2,4 % der Bildhöhe (≈ 46 px).
  **Nie über ein Gesicht oder Schrift im Bild:** `film_museum.py -- untertitel` rechnet für jede Zeile die Köpfe aller
  Figuren (und Zeitung, Schilder, Banner) aus und nimmt die erste freie Höhe aus 70 / 76,5 / 63,5 / 57 / 50 … 14 %.
  **Nie tiefer als 76,5 %:** Das untere Fünftel verdecken TikTok und Reels mit Text und Knöpfen (30.12.).
- 16:9: unten mittig, Grundlinie bei ca. 90 % der Höhe, Versalhöhe ca. 5 % der Bildhöhe.
- Höchstens 8 Texttafeln im Bild zusätzlich (#22.12.), Schrift in der Welt zählt nicht.

## 8. Ton

- **Verbindlich seit 30.12.: `sprechweise.md`** (Messwerte der viralsten Videos, Regeln für Text, Regie und Aufnahme).
  Erzähler ist immer **Stimme 2 „Kumpel“** (von Jonathan gewählt), jede andere Person bekommt eine eigene Stimme.
  210–245 Wörter pro Minute, höchstens 6 % Pausen, am Stück in Blöcken aufgenommen, Sätze verkettet („Blöd nur … Also …“).
  Stimme nie bearbeiten (#41). Folge 2 behält ihren Erzähler Algieba.
- **Takt nach der Stimme:** `ausrichten.py` verteilt die Blöcke auf die Einstellungen (`stimme.json`, `"durchgehend": true`), `blender/takt.py`
  schneidet genau vor dem ersten Wort jeder Zeile und legt mit `t_wort` Bildereignisse auf ein Wort. Untertitel wortgenau.
  (Alte Folgen: Zeile für Zeile mit 0,2 s Lücke, daher die hörbaren Pausen.)
- **Musik:** der feste Song für alle Videos („In this town – Spedup“, Jonathan 30.12., #70), 18 LU unter der Stimme. `baugeschichten/tonspur.py`
  legt ihn darunter und schreibt `stimme/ton_fertig.flac`; diese Datei im iMac-Auftrag als `"ton"` eintragen (nicht mehr `stimme_spur.flac`).
- Hintergrundgeräusche liefert Jonathan noch als MP3; sie kommen ebenfalls unter die unveränderte Stimme.
- Figurenzeilen kurz und mit eigenen Figurenstimmen (Chef, Rivale), sparsam (2–5 Zeilen pro Kurzfolge).
- Geräusche tragen die Physik: Klack, Pfeifen im Wind, Knarren, Hammer, Wellenrauschen. Vor der Wende darf die Musik kurz weg.

## 9. Längen und Technik

- **Kurzform (Standard):** 1080×1920, 30 fps, 60–75 s (#50). **Langform** (16:9, 1920×1080) später möglich, dann gelten
  zusätzlich die Querformat-Regeln (`quer/FORMAT-3D.md`, Thumbnail #66).
- Welt in **Blender per Python** (Vorlage `block/blender/schiene/werkzeug.py`, `welt.py`), Rendern mit **EEVEE auf
  Jonathans iMac** (ca. 5 s pro Bild, Ablauf `block/blender/schiene/README.md`).
- **Figuren (gebaut, 29.12.):** `baugeschichten/blender/figuren2d.py` – 2D-Ausschnittpuppen aus flachen Formen: Füllung +
  Linienzug aus Kapseln (runde Enden, gleiche Linienbreite 3,6 % K), eigene Dreieckszerlegung, Gelenke für Hüfte, Knie,
  Schulter, Ellbogen, Kopf; Gesichtsteile als austauschbare Formen (13 Ausdrücke), ¾-Ansicht durch Verschieben der
  Gesichtsgruppe + Ohr. Die Figur dreht sich jedes Bild flach zur Kamera und wirft Schatten. Arme mit 2D-IK (`greife2d`).
  Menschenmengen als Kollektions-Instanzen (8 Varianten).
- **Neue Folgen auf der gemeinsamen Bühne bauen (30.12.):** `baugeschichten/blender/buehne.py` liefert Licht, Himmel, Kamera, Figuren-Hilfen, Untertitel
  und Hauptprogramm. Eine Folge braucht nur `EINST` (Text), `bauen()` und `zustand(A, t)`, Vorlage `film_zebraschiff.py`. Zeiten sind echte Sekunden im fertigen
  Video, `FILM.wort(i, k)` legt jede Aktion auf das passende Wort. Titelbild: `film_….py -- titel` + `baugeschichten/titelbild.py`.
- **Fallen, die Folge 2 gezeigt hat (30.12.):** (1) Muster auf großen Flächen als Rechenknoten im Material bauen (`welt_meer.muster_knoten`), nicht als Bild: selbst 8192 px auf 72 m zeigen ganz nah Treppen.
  (2) Schaum nie aus flachen Kugeln (von nah wie Papier), sondern als Band mit Löchern, das den Wellen folgt. (3) Dünne Lagen vor der Kamera mindestens 0,03 Einheiten
  auseinander, sonst zerreißen sie. (4) Im Nebel müssen auch Fenster, Masten und Kappen verschwinden. (5) Eimer, Geschütze, Pfähle: nach dem Bauen prüfen, ob sich
  etwas berührt. (6) Schwarze Rahmen (Fernrohr, Maske) in Petrol statt Schwarz, sonst reißt die Schwarz-Grenze.
  (7) Schwingt eine Hand hinter den Körper, darf nichts davon durchscheinen: Arme liegen auf Ebene `ARM_HINTEN` (0,5), die Hand braucht darüber 2,6 Ebenen, der Rumpf liegt auf 4.
  (8) Seile laufen über Kanten bis zu ihrem Ring; ein gerades Stück nach oben sieht wie ein Stock aus. (9) Breiter Schaum braucht zwei Töne (weiße Kämme, bläuliche Mulden).
  (10) Bei jedem Blickwechsel innerhalb einer Einstellung prüfen, ob Requisiten aus dem ersten Teil (Lampe, Fernrohr) noch am Bildrand hängen.
- **Ansicht „Standard“** (nicht AgX), damit die Figurenfarben genau den Hex-Werten entsprechen.
- **iMac-Arbeiter** (`baugeschichten/imac/`): rendert Aufträge aus dem Repo ohne weitere Freigaben, Ergebnisse im Release
  `baugeschichten-arbeit`. Einzelne Bilder nachbessern: Schritt `bilder` mit `"nur": "296,297,…"` und `"neu": true` in denselben Ausgabeordner, dann nur `video`.
- **Zum Schicken und Posten immer kodieren:** `baugeschichten/kodieren.sh <vom iMac.mp4> <ziel.mp4>` (Farben genau auf BT.709 mit Kennung, Ton nur kopiert).
- **Rahmenprüfung ohne Rendern** (`baugeschichten/blender/rahmen_pruefen.py`, bpy-Modul im Container, ca. 1 min für die
  ganze Folge): meldet für jede Sekunde und jeden Einstellungswechsel angeschnittene Köpfe, seitlich abgeschnittene Figuren,
  halbe Köpfe aus der Menge am Bildrand, zu kleine Figuren und halb sichtbare Requisiten. Vor jedem Prüf-Render laufen
  lassen; erlaubt sind nur Figuren, die gerade sichtbar ins Bild laufen oder bei einem Schwenk hinausgleiten.
- **Leistung und Qualität (gemessen 29.12. auf dem iMac, Jonathan: „wie viel fps und Qualität am besten“):**
  Die Renderzeit hängt fast nur von den Samples ab: je Bild 0,4 s fest + 0,10–0,21 s je Sample. 72 s Video, 30 fps:

  | Samples | Zeit | Abweichung zu 96 Samples (PSNR) |
  |---|---|---|
  | 48 | 4,7 h | – |
  | 40 | 3,9 h | 48,7 dB |
  | 24 | 2,5 h | 45,4 dB |
  | 16 | 1,7 h | 43,2 dB |
  | 12 | 1,3 h | 41,7 dB |

  Zum Vergleich: allein die Kompression auf Vorbild-Bitrate (2,5 / 1,05 Mbit/s) liegt bei 43,2 / 40,1 dB. Körnung entsteht
  nur im Glas (Punktmuster-Transparenz `DITHERED`), sie wechselt von Bild zu Bild (Flimmern) und übersteht die Kompression,
  selbst bei 40 Samples. Alle anderen Flächen weichen bei 16 Samples unter 1 von 255 Stufen ab. **Darum: Glas immer
  `BLENDED` als einfache Fläche (eine Lage), dann 16 Samples = sauberer als vorher mit 40** (Zeiten oben noch mit altem
  Glas; im Container kostet das neue Glas je Bild nur 8 % mehr, Zeit auf dem iMac mit `museum-voll3` nachmessen).
  **30 fps bleiben** (#50): beide Vorbilder laufen mit echten 30 fps ohne doppelte Bilder, Instagram verlangt für Reels
  mindestens 30 fps; 24 fps sparen nur 20 %, 60 fps kosten das Doppelte. Nicht lohnend: 75 % Auflösung (39,9 statt
  43,2 dB, nur rund 20 % schneller), Raytracing aus (35,8 dB), weniger Schattenstrahlen (nur 3–7 % schneller), jedes zweite Bild
  berechnen lassen (ffmpeg-Zwischenbilder: Doppelbilder an Funken, Haaren, Helmen).
- Bewegungsunschärfe braucht in Blender echte Zwischenbilder: Zustand pro Bild über `frame_change_pre` setzen statt nur
  vor jedem Render.

## 10. Abnahme vor dem Veröffentlichen

- [ ] **Automatische Jury** (Jonathan 30.12., Pflicht): `python3 baugeschichten/jury.py <video> --folge <name> --vorbild <vorbild.mp4> [--ohne-stimme]` sagt
      „HOCHLADEN“. Sechs strenge Prüfer (Zuschauer, Regie, Fakten, Ton, Vorbild-Vergleich, Nörgler) sehen das ganze Video, jeder ernste Vorwurf wird an den
      echten Bildern gegengeprüft. Bestätigte Stellen selbst groß ansehen, ausbessern, neu prüfen (höchstens drei Runden). Note und Befund kurz an Jonathan.

- [ ] Fakt geprüft und Quelle in `folgen.json`
- [ ] Bauplan-Takte 1–10 erfüllt, erster Satz = verrückte Tat, letzter Satz = echter Fakt
- [ ] `farbcheck.py`: Helligkeit 0,58–0,68, Sättigung 0,37–0,52
- [ ] Figuren 2D nach Abschnitt 4 (Kopfkreis weiß, Umriss 3,5–4 % K, Hände beige, Ohr bei ¾-Ansicht)
- [ ] Einstellungen alle 2–4 s, Kamera bewegt sich in jeder Einstellung
- [ ] Untertitel wortgenau, Schlüsselwörter gelb
- [ ] Stimme unbearbeitet, Lautheit geprüft
- [ ] Fertiges Video komplett angesehen: Standbild alle ~1,5 s (#47, #49), nichts steckt ineinander, erstes Bild nicht schwarz
- [ ] `taeglich/MASTER.md` Abschnitt 9 abgehakt, Kinderprüfung und KI-Label nach #68

## 11. Modellvideos (Jonathan 30.12., Links 2 und 3: „genauso ein Video wie das“)

Zweite Machart des Formats: **ein helles Architekturmodell, das sich Satz für Satz verwandelt.** Muster: `blender/film_bmw.py` (Stil „Tencent Helix“)
und `blender/film_elphi.py` (Stil @stherline350), Bausteine `blender/modellwelt.py`, Pläne in `folge04-elbphilharmonie/` und `folge05-bmw/`.

- **Ein Bauwerk, viele Verwandlungen:** Jeder Satz verändert das Modell sichtbar (schieben, aufhängen, aushöhlen, versinken lassen). Dazu je Video vier bis sechs
  **Vergleichs-Objekte in Bauwerksgröße** (Kürbis, Matratze, Müslischüssel, Eiszapfen, Wäscheleine): daran erinnern sich die Leute.
- **Aussehen:** weiche helle Farben, Verlaufshimmel, Dunst in der Ferne, keine Fototexturen. Raster (Fenster, Glas) als kantengeglättetes Rechenmuster
  (`fenster`, `glasfassade`), nie als Bild, sonst flimmert es. Leute als kleine schwarze Modellfiguren, unsere 2D-Figuren nur in Nahaufnahmen.
- **Kamera:** ruhige Kreisfahrt (`Fahrt`, Stützpunkte auf Wörtern), nie stehen bleiben; harte Schnitte nur, wenn der Ort wechselt.
- **Schrift** kommt erst in `schrift.py` dazu: Stil „mitte“ (1–3 Wörter weiß in der Bildmitte) oder „gross“ (Großbuchstaben unten, `schrift.json`). Zahlen stehen groß und gelb
  **in der Untertitel-Zeile selbst** („worte“), nie dieselben Wörter zweimal im Bild. Ohne Stimme steht jedes Stück so lange, dass man es lesen kann (`lesezeit`).
- **Ohne Stimme:** Untertitel laufen im Sprechtempo, der Song leise allein (−23 LUFS, `tonspur.py musik <sekunden> <ziel>`). Die Wortzeiten kommen aus einer Probeaufnahme,
  damit eine Stimme später ohne neuen Schnitt dazukann.
- **Farbwerte wie im Vorbild:** Helligkeit 0,69–0,87, Sättigung 0,20–0,35 (heller und zarter als die Figuren-Geschichten; `farbcheck.py` meldet dort „NICHT OK“, das gilt hier nicht).
- **Arbeitsweise:** `TROCKEN=1` rechnet alle Szenen ohne Rendern durch (findet Programmfehler), danach Probebilder im Container (`werkzeug/probe.sh film_bmw <ordner> 0.4 8 1,30,60`)
  oder auf dem iMac (rund 1,7 s je Bild), dann ganz. Fertigstellen in einem Schritt: `werkzeug/fertig.sh bmw <auftrags-id>` (holen, Schrift, leiser Song, Prüfbögen). Einzelne Stellen
  ansehen: `werkzeug/bogen.py <video> <ziel> 6 330 24 12.9,13.4,…`.
- **Gelernt aus der Jury (30.12.):** Eine Zahl bekommt ein Messgerät im Bild (Hängewaage schlägt auf 16.800 Tonnen aus und bleibt beim Vergleich stehen). Dreht sich etwas um, dreht sich das
  Ding, nie die Kamera (Kopfstand macht schwindelig). Menschen ohne Gesicht zeigen Gefühle mit großen Gesten (Finger an der Schläfe + Spirale). Mengen ordentlich aufreihen (Parkdecks), sonst
  sieht es nach Pixelsalat aus. Schlussbild nie vor leerer Wand: Das fertige Bauwerk steht dahinter. „Hoch“ heißt: von der Kamera weg nach oben fahren. Jahr oder Ort als Banner im Bild, wenn
  man es nicht sofort erkennt („OLYMPIA 1972“).

## 12. Was Figuren-Folgen lebendiger macht (gelernt beim Museum, Fassung 3, 30.12.)

- **Einstieg:** erstes Bild = das ganze Bauwerk mit seinem Ort (Paris mit Eiffelturm), dann ein Sturzflug bis zu dir; auf dem ersten Schlüsselwort bist du groß im Bild.
  Bewegungsunschärfe nur bei solchen schnellen Flügen (`film_museum.bewegungsunschaerfe`).
- **Ein Satz, zwei Bilder:** Wird ein Satz länger als etwa 3,5 s, wird auf einem Wort geschnitten („Klo“, „Torte“, „Mitten in Paris“, „drinnen“). Schnitt 0,06–0,1 s vor dem Wort.
- **Bildwitz wörtlich nehmen:** Was der Text vergleicht oder schimpft, steht als Gegenstand im Bild und bekommt eine Eigenheit: die Aubergine trägt den Schnurrbart vom Chef,
  das „Klo an der Fassade“ hängt wirklich da und steht später als „KUNST“ auf dem Sockel (Rückkehr eines Witzes).
- **Orientierung in Totalen:** Fähnchen „DU“ und „DIE ANDEREN“ (`figuren2d.pin`), immer gleich groß im Bild.
- **Gezeichnet statt 3D:** kleine Dinge nah an Figuren (Werkzeug, Tropfen, Brocken, Schilder) als flache Zeichnung mit dunkler Linie (`figuren2d.mesh2d`, `tropfen2d`); 3D-Kugeln und
  Kästen daneben sehen fremd aus.
- **Schluss:** Knopf FOLGEN springt auf „folg“ hoch und wird **erst nach dem letzten Wort** gedrückt (GEFOLGT ✓), dann folgt sofort die Belohnung im Bild: Der Chef freut sich, auf der
  Rechnung landet der Stempel BEZAHLT. „Gefolgt und trotzdem Ärger“ fand die Jury unlogisch. Dafür 1,2–1,3 s Nachlauf (`figuren2d.knopf_folgen` / `knopf_setzen`; in Modellvideos
  `schrift.json` → „knopf“, „druck“ = letztes Wort).
- **Jeder Bildwitz braucht seinen Treffer:** Fliegt ein Ball auf die Scheibe, muss er im selben Bild treffen (Riss, Preisschild kippt). Ein Gegenstand, der im Bild liegt, verschwindet nicht
  im nächsten Schnitt (Matratze). Eine Zahl im Text („82 Meter und krumm“) bekommt ein Bild, das sie zeigt: Längsschnitt durch das Haus statt nur Innenansicht.
- **Vorschau ohne iMac:** `SCHNELL=1 SKALA=0.25 SAMPLES=2` rendert im Container rund 13 s je Bild (sonst fast 3 min), reicht für Bildaufbau und Anschnitte.
- **Wasserrohr, Explosion, Lärm:** immer mit Wurfbahnen (viele Teile, Zufall je Teil), nie eine Reihe gleicher Tropfen.

## 12. Live-Messanzeige (ab Folge 6, Runde 2, 01.01.2027)

Jede Folge bekommt **eine große Anzeige im Bild**, die sich mit der Geschichte verändert (Neigung in Grad, Last in %, Risse in mm, Temperatur). Sie ist in der Einleitung schon zu sehen (erster Wert harmlos), springt bei jedem Wendepunkt und reißt den Grenzwert genau an der Pointe. Schrift orange auf dunkler Tafel (wie im Vorbild „Jets“), Wert wird als Untertitel-Schlüsselwort mitgesprochen. Untertitel: höchstens 2 Wörter, Schlüsselwort je Satz in Gelb. Gemessen am Vorbild: Schnitt alle 3–4 s, Anzeige in mindestens 6 Einstellungen sichtbar.
