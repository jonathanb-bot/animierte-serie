# Baugeschichten – Auswertung der Vorbilder (29.12.)

Nur Aufbau, Look und Machart werden übernommen – nie Figuren, Szenen oder Handlung (Regel #42).
Gemessen mit ffmpeg (Standbilder alle 2,5 s), faster-whisper (Erzähltext) und `farbcheck.py`.

## Vorbild 1: „Why Perfect Railroads Don't Work“ (TikTok, hochkant, 65 s)

- Vollbild hochkant, Untertitel in der Bildmitte (ca. 70 % Höhe), 212 Wörter = **195 Wörter/min**.
- Ablauf: verrückte Tat (Lücken sägen) → Wettrennen zweier Firmen → jüngster Ingenieur → Chef läuft lila an,
  „Du ruinierst meine Eisenbahn!“ → Rivale baut lückenlos, wird zuerst fertig → Spitzname der Zeitung, Kunden laufen über →
  Sommer: Lücken schrumpfen in Stufen (Mai: eine Münze passt hinein, Juli: kaum ein Blatt Papier) → Ironie des Chefs →
  die perfekte Schiene „stöhnt“ in der Sonne → heißester Tag: Lücken schließen sich → die perfekte Schiene schlägt aus wie
  eine Schlange, **genau als ein Zug darauf rollt** (Ende auf dem Höhepunkt).
- Look: roter Canyon, Schotter mit echter Struktur, glänzende Schienen, Bahnhofshalle, Salonwagen, Abendlicht am Ende.
- Messung: Helligkeit 0,65, Sättigung 0,49.

## Vorbild 2: „Why the Ugly Bridge Survived the Storm“ (TikTok-Teil „Part1“, 4:12 min)

- Ursprünglich 16:9, auf TikTok in ein Hochkantbild mit unscharfem Hintergrund gesetzt (Titelkasten oben, „Part1“ unten).
  936 Wörter = **223 Wörter/min**, Untertitel unten mittig, einzelne Wörter gelb hervorgehoben.
- Ablauf (Zeit in s): 0 Haken (1.000 Löcher, „mit Absicht“, man sieht das Meer durch die Straße) · 5 Wettrennen, Maut für
  50 Jahre · 15 jüngster Ingenieur mit Notizbuch, Drachen und einer Frisur „vom Wind gemacht“, Arbeiter spotten ·
  30 Tat, Chef läuft lila an, Dialog-Gags („Warum sehe ich einen Fisch?“), höfliche Weigerung, Stift fällt durch die Löcher
  ins Meer · 64 Rivale: schlank, glatt, Chefingenieur mit weißem Schal lacht durchs Fernrohr · 83 Eröffnung zuerst mit
  Kapelle, Band, Torte – Torte fällt im Wind um („Niemand dachte sich was dabei. Vielleicht hätten sie das sollen.“) ·
  100 eigene Eröffnung mit Rabatt-Torte (falsche Aufschrift), Brücke pfeift im Wind, Spitzname, Mautkassierer strickt
  (Running Gag) · 135 Ultimatum bis Neujahr, Chef sabotiert heimlich nachts mit Brettern, Gag (Ärmel festgenagelt),
  Vorausdeutung („Merk dir diese Bretter.“) · 176 Kommentarfrage + Abo-Satz mit Witz · 187 Eskalation beim Rivalen
  nach Monaten (Oktober: Kaffeebecher rutscht, November: Autos hüpfen handhoch und alle lieben es, Dezember: 1 m Wellen,
  rotes Auto verschwindet hinter einem „Hügel“) · 235 Held erklärt die Physik in einem Satz, fliegt raus („Sein Hut folgt
  ihm hinaus.“).
- Look: Alpen mit Schnee, türkiser Kanal, Tannenwälder, Dorf mit Kirche und Steinviadukt, rote Brücke mit Lochblech,
  weiße glatte Brücke, Mauthäuschen, Büro, Nachtszene mit Taschenlampe.
- Messung (Bildteil ohne TikTok-Rahmen): Helligkeit 0,58, Sättigung 0,37 (inkl. Nacht- und Innenbilder).

## Erzählerstimme (gemessen 29.12., Tonspur mit Musik, Autokorrelation wie `block/stimme.py`)

| | Grundton (Median) | Melodie (10–90 %) | Tempo |
|---|---|---|---|
| Vorbild 1 (Schiene) | ca. 205 Hz (Musik verfälscht evtl. nach oben) | 13,6 HT | 195 Wörter/min |
| Vorbild 2 (Brücke) | ca. 151 Hz | 16,1 HT | 223 Wörter/min |

Männlicher Erzähler, warm, schnell, lebhafte Melodie, trockener Witz. Für die deutsche Fassung vor der Stimme Hörproben
(je ein Satz) mit Zubenelgenubi (Standard „lustig“, ca. 130 Hz) und lebhafteren Gemini-Stimmen messen und die nächste
an ca. 150 Hz / 14–16 HT / schnell wählen. Stimme nie bearbeiten (#41), nur auswählen.

## Figuren (beide Vorbilder gleich gezeichnet)

- Flache 2D-Zeichnungen in einer 3D-Welt, werfen Schatten.
- Kopf: Kreis, gebrochenes Weiß (`#ecebe8`, `#efeeec`, `#e8e8e1` gemessen), Umriss fast schwarz, ca. 3,5–4 % des
  Kopfdurchmessers.
- Ganzkörper (Held, Vorbild 2): Kopf 170 px, Rumpf 135 px + Hose 50 px, Rumpfbreite 95 px, Beine ca. 80 px,
  Arme als Striche mit beigen Händen (`#e9d2b1`), Ohr beige (`#f6d2b1`) im Kopfkreis.
  Vorbild 1 hat längere, dünnere Beine (ca. 1,3 × Kopf).
- Kleidung kräftig: Gelb `#efa601`, Hose `#2a4674`, Braun `#752d18`, Lila `#58357f`, Grün `#226f5e`, Haare Orange `#d45e00`.
- Gesichter: Punktaugen, dicke Brauen, kleiner Mund, keine Nase, rosa Wangen nur bei Gefühl, Gesicht rückt bei
  ¾-Ansicht zur Seite.
- In beiden Vorbildern läuft der Chef vor Wut **lila** an – fester Lacher des Formats.

## Welt (Vorbild 2, gemessen)

Himmel `#0567bd`, Wasser `#43b4ca`, Wiese `#8ba849`, Tannen nah `#28511b` / fern `#6b9569`, Fels `#b9b4b2`,
Dächer `#a5531f`, Beton `#bcc0c2`, Kirche `#eeede2`, Viadukt `#ddd1b5`.

## Kamera

- Fast jedes Standbild im Abstand von 2,5 s zeigt eine andere Einstellung → ca. alle 2–4 s neu.
- Die Kamera fährt ständig (Drohnenflüge, Kreisfahrten, Fahrten am Boden), viele Übergänge als schnelle Fahrt mit
  Bewegungsunschärfe, Großaufnahmen bei jeder Pointe, Details (Kuchen, Fisch unter der Straße, Lochblech).

## Unser erster Versuch („Die Lücke in der Schiene“, 29.12.) im Vergleich

| Punkt | Vorbilder | unser Short | was ändern |
|---|---|---|---|
| Ton | Erzähler + Musik | stumm | Erzähler Zubenelgenubi, Geräusche |
| Schnitt | alle 2–4 s, Kamera bewegt | 13 Einstellungen à 4,5 s, kaum Bewegung | doppelt so viele Einstellungen, immer Bewegung |
| Figuren | 2D gezeichnet, Kopf ⅓ der Figur, schmaler Rumpf | 3D-Puppen, dicker Eier-Rumpf, steif | 2D-Ausschnittpuppen nach `FORMAT.md` Abschnitt 4 |
| Helligkeit | 0,58–0,65 | 0,47 | heller belichten, Sonne stärker |
| Welt | voll belebt, viele Requisiten | viel leerer Sand | Hintergrundfiguren, Fahrzeuge, Vögel, Gag-Requisiten |
| Licht | Leuchten, Dunst, Unschärfe | flacher | Glare, Dunst, mehr Tiefenunschärfe |
| Objekte | fein modelliert | sichtbare Kästen | mehr Fasen, Details |

## Angleichung ans Vorbild (Schleife ab 31.12., Jonathan: „weiter perfektionieren, bis es wirklich ans Original rankommt“)

Jede Runde genau eine Lücke: Vorbild-Standbilder neben unsere neueste Folge legen, die größte sichtbare Lücke beheben (zentral in der
Bibliothek), Probebilder auf dem iMac, nur behalten, wenn es näher am Original ist. Bilder in `baugeschichten/angleichung/`.

| Runde | Lücke | Änderung | Ergebnis |
|---|---|---|---|
| 1 (31.12.) | Flächen glatt und einfarbig wie Plastik; im Vorbild hat jede Fläche Struktur (Fels, Holz, Schotter, Rost) | `werkzeug.strukturieren_alle()`: jedes Principled-Material bekommt beim Rendern grobe (±16 %) und feine (±11 %) Farbflecken, Rauheits-Unterschiede (±15 %) und leichte Unebenheit, Koordinaten am Objekt (nichts schwimmt). Ausgenommen: Figuren, Umrisse, Schrift, Glas, Leuchtflächen. Neue Folgen automatisch; fertige Folgen (museum, zebra, bmw, elphi, schiene) bleiben ohne (`STRUKTUR=0` oben im Film), Probe mit `probe_struktur.py`. | behalten – Rohr lackiert/gehämmert, Putzwand, Fliesen ungleich (`angleichung/runde1_struktur.jpg`: alt · neu · alt · neu · Vorbild). iMac 4–28 s je Bild. |
| 2 (31.12.) | Licht neutral/kühl; Vorbild golden, satter, tiefere Schatten (gemessen R−B +0,09, Sättigung 0,49, 10 % dunkle Bildpunkte; Museum 0,01 / 0,39 / 4 %) | `werkzeug.farblook()` beim Rendern: jede Sonne golden (Farbe × (1, 0,86, 0,66), gleiche Helligkeit + 12 %), Himmels-Fülllicht −22 % (nur der Licht-Zweig, der sichtbare Himmel bleibt). Trifft nur die 3D-Welt, die Figuren (selbstleuchtend) behalten ihre gemessenen Farben. Verworfen: Farbschritt im Compositor (färbte die Figuren, Bart dunkelrot). Fertige Folgen ohne (`FARBLOOK=0`). | behalten – Bild 390: Wärme 0,10 → 0,16, Kontrast 0,23 → 0,25, Sättigung 0,29 → 0,33; Innenräume ohne Sonne unverändert (`angleichung/runde2_licht.jpg`: alt · Runde 1 · Runde 2 · alt · Runde 2 · Vorbild). |
| 3 (31.12.) | Kleidung der Figuren als flache Farbflächen; Vorbild mit gestrichelten Nähten und weicher Schattierung | `figuren2d`: Oberteil, Hose und Weste bekommen eine gestrichelte Naht (nach innen versetzt, auf hellem Stoff dunkler, auf dunklem heller) und eine weiche Schattierung (oben +2 %, unten rechts −9 %) zusätzlich zur harten Schattenkante. Fertige Folgen ohne (`STOFF=0`). | behalten – Naht und Schattierung sichtbar, Figur bleibt flach gezeichnet (`angleichung/runde3_stoff.jpg`: alt · neu · Vorbild). |
| 4 (31.12.) | Hintergrund bei Nahaufnahmen kaum unscharf (Blende 2,8–3,2 bei 20–30 mm); Vorbild deutlich weich | `werkzeug.tiefenschaerfe()`: setzt die Folge eine Blende, wird sie ×0,55 geöffnet; ohne eigene Blende scharf auf den Zielpunkt der Kamera (≤ 4 m Blende 2,0, bis 16 m schließend, darüber aus). Kamera (`buehne`, Museum) merkt sich dafür Zielabstand und Blende. Fertige Folgen ohne (`TIEFE=0`). | behalten, aber klein – Hintergrund 13–18 % weicher (Laplace-Schärfe 12,8 → 10,5), mit dem Auge kaum zu sehen (`angleichung/runde4_tiefe.jpg`: Runde 3 · 4 · 3 · 4 · Vorbild). Mehr geht nur über nähere Einstellungen und längere Brennweiten (Kamera-Regel). |

**Nächste Lücken (nach Größe):** ~~1. Licht~~ (Runde 2).
~~2. Figuren-Kleidung~~ (Runde 3; offen: Taschen mit Klappe, Stoffkörnung).
3. Kamera: Vorbild fast immer nah, Figuren groß (Köpfe 30–50 % der Bildhöhe), bei uns oft klein in der Totalen. Nicht zentral lösbar (jede Folge setzt ihre Einstellungen) → Regel in `FORMAT.md` und Prüfung in `rahmen_pruefen.py` (Anteil naher Einstellungen).
4. Jury-Messung: ein Testabschnitt mit allem Neuen (Runden 1–4) rendern und `jury.py --vorbild` laufen lassen.

## Runde 2 (01.01.2027): neue Vorbilder (gefunden mit TikTok-Suche über Apify, geladen mit yt-dlp)

Nur Machart, nie Figuren/Handlung (#42). Suche: Schlagwörter „ugly bridge“, „built wrong on purpose“, „perfect railroads“, ab 500.000 Aufrufe, letzte 3 Monate.

| Video | Aufrufe | Länge | Machart |
|---|---|---|---|
| „They Break Brand-New Jets On Purpose“ (@thewhysideofficial, 30.11.) | 1,5 Mio. | 43 s | **Live-Messanzeige im Bild** (Wing-Load 22 % → 144 % → 154 %), Schnitt alle 3,6 s, Schlüsselwörter im Untertitel farbig (tore, apart, decades), Quellenzeile in der Beschreibung |
| „How a Cardboard Box Turns Into a Luxury Mansion“ (@izaiah.doyle, 26.12.) | 0,88 Mio. (in 5 Tagen) | 61 s | **eine einzige Kamerafahrt ohne Schnitt**, Haus wächst Stufe für Stufe, Untertitel 1 Wort, Querschnitt-Blick ins Haus |
| „How Ancient China Built The Great Wall In The Middle Of Sea“ (@net.files6, 29.11.) | 4,9 Mio. | 140 s | 3D-Modellwelt, lange ruhige Schwenks (Schnitt alle 14 s), „Wie wurde das gebaut?“ als Frage im Titel |
| „Why the Ugly Bridge Survived the Storm“ (@bellaa08383, 24.12.) | 9,3 Mio. (+ 2 Mio. Zweitkopie) | 4:12 | schon in Runde 1 ausgewertet, bleibt das stärkste Vorbild |
| „Why Perfect Railroads Don't Work“ (@milstories8, 01.11.) | 4,5 Mio. | 65 s | Runde 1, ausgewertet |

Lehre: Die Videos mit den meisten Aufrufen haben eine **Zahl, die sich vor den Augen verändert** oder ein Bild, das sich ohne Schnitt verwandelt. Bei uns fehlt bisher beides als feste Regel.
