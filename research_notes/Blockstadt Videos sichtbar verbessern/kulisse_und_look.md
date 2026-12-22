# Kulisse und Look: 3D-Umgebung, Licht, Farbe, Bildaufbau, 2D-Figuren in 3D

Kennzeichnung: **[Messung]** = am 22.12.2026 selbst im echten Projekt gemessen (folge-21, 1080×1920, SwiftShader, 4 Kerne, Szene per Skript im Browser verändert, keine Repo-Datei angefasst). **[Auszug]** = nur aus dem Suchergebnis, Seite nicht im Volltext gelesen. Alles unter „Inferences“ ist eigene Ableitung. Basis (Key/Fill/Rim, Tone Mapping, AO-Pässe, Tageszeit-Presets) steht schon in `research_notes/Bessere 3D Blockfiguren Animation/licht_rendering.md`; hier nur Neues und Korrekturen.

## Welche Schwächen hat das jetzige Bild, und was zuerst? (Priorität)

### Takeaway
Die Kulisse wirkt billig wegen fehlender Tiefe, nicht wegen der Figuren: kein Dunst, keine Schatten/AO, nackter Boden, Kugel-Laub. Ein Prototyp aus Dunst, AO, Schatten, Grasbüscheln und Blattkarten hat das in vier echten Einstellungen deutlich verbessert und kostet etwa 0,7–1,6 s pro Bild zusätzlich.

### Cited Findings
Sichtbefund aus Standbildern 60, 600, 1300, 1700, 2000, 2450 (`block/folge-21/frames`):
- **Nachthecke fast schwarz (600)**: Ursache ist ein Fehler. `heckenWall` in `block/geisterarmee.js` setzt die Farbe im Material *und* als Instanzfarbe; three multipliziert beide, das Grün wird quadriert (linear ca. 0,19 → 0,04). Materialfarbe auf Weiß gesetzt: Hecke sofort lesbar, 0 ms. [Messung]
- **Schwarze Arme verschwinden nachts vor dunklem Grund (600, 2450)**, die Figur zerfällt in Kopf + Rumpf + Hände. Mit `FIGURSTIL.comic = true` (heller Sticker-Rand, schon in `figuren2d.js`) waren die Arme sofort lesbar. In folge-21 ist der Comic-Look nicht an. [Messung]
- **Keine Luftperspektive (2000)**: Hügel, Bäume, Fluss und Panzer haben fast denselben Helligkeitswert. `scene.fog` ist FogExp2 `#0c1230` 0.0016, also auch am Tag ein fast schwarzes Blau, das Ferne *abdunkelt* statt aufhellt.
- **Keine echten Schatten** in folge-21 (`schattenAn()` läuft nur mit Comic-Look); 3D-Objekte schweben, nur Figuren haben einen Fleck.
- **Licht hängt an der Kamera** (`licht()` in `folge.js`: Key an Kamera + 8 hoch, 6 seitlich): Blitzlicht-Wirkung, kaum Formschatten, und Schatten würden mit der Kamera wandern.
- **Boden leer (60, 2000)**: Fleckentextur mit sichtbarer Wiederholung; untere Bildhälfte ohne Information.
- **Laub aus Kugeln**, Hügel sind glatte Halbkugeln mit scharfem Rand; Stämme rot-orange gesättigt und damit auffälliger als nötig.
- **Texttafel läuft an den Rand**: „600 ATTRAPPEN“ und „1.100 SOLDATEN“ füllen praktisch die ganze Breite; Untertitel liegt auf Rumpf/Armen (600, 1300, 1700).
- **Großformen verdecken statt rahmen**: Panzer mit schwarzem Laufwerk hinter dunkler Uniform (1300, 2450), Wert von Figur ≈ Wert von Grund.

Gemessene Kosten (ms pro `renderAt`, ohne Screenshot; Einstellungen t = 2 / 20 / 66,7 / 56,7 s; Schritte bauen aufeinander auf) [Messung]:

| Stufe | t=2 | t=20 | t=66,7 | t=56,7 | Zuwachs |
|---|---|---|---|---|---|
| Ausgang | 1636 | 680 | 759 | 783 | – |
| + Heckenfehler, Hemi ×1,9, Key ×1,5 und 55° seitlich | 1574 | 664 | 736 | 784 | 0 |
| + Schattenkarte 2048 | 2043 | 922 | 1014 | 1056 | ca. 260–470 |
| + eigener Pass: AO (8 Paare) + Dunst (inkl. 2 Tiefenbilder) | 2398 | 1170 | 1254 | 1328 | ca. 240–360 |
| + 112.000 Blattkarten + 16.000 Grasbüschel | 3095 | 1322 | 1407 | 1529 | ca. 150–700 |
| + Hintergrund-Unschärfe (12 Proben) | 3275 | 1439 | 1461 | 1574 | ca. 45–180 |

Summe: Bildzeit etwa ×2. Einzelmessungen, je 3 Bilder gemittelt, Streuung zwischen Läufen grob ±5 %.

### Inferences
**Prioritätenliste** (Kosten: 0 = gratis, S < 100 ms, M 100–400 ms, L > 400 ms pro Bild)

| Nr | Maßnahme | Startwerte | Gewinn | Kosten |
|---|---|---|---|---|
| 1 | Doppelt multiplizierte Instanzfarben beheben, alle `InstancedMesh` mit `setColorAt` prüfen | Material `#ffffff` | hoch nachts | 0 |
| 2 | Tiefendunst in Himmelsfarbe, erst hinter der Figur | Start = max(16, 1,1 × Abstand Kamera–Ziel); `1−exp(−(d−Start)·0.0042)`, Deckel 0,62; linear Tag (.42,.60,.82), Abend (.55,.36,.40), Nacht (.045,.065,.17) | sehr hoch in Totalen | mit 4: M |
| 3 | Sonne pro **Schauplatz/Szene** fest, nicht an der Kamera | 45–60° seitlich, 40–50° hoch; Hemi ×1,5–2, Schatten kühl | hoch | 0 |
| 4 | AO im selben Pass, blau getönt | 8 gegenüberliegende Probenpaare, Radius ≈1,7 Einheiten, Multiplikator (.22,.26,.42) | hoch (Bodenkontakt) | M |
| 5 | Echte Schatten auch ohne Comic-Look | 2048, ±40 um das Ziel, auf Texel gerastert | hoch | M |
| 6 | Figur-Trennung: heller Rand oder heller Hintergrundwert hinter dunklen Armen | Rand 3–5 px bei 1080p, nachts kühl hellgrau | sehr hoch nachts | 0–S |
| 7 | Grasbüschel (5 Dreiecke, Normale nach oben) | 16.000 auf 122×100; Höhe 0,35–1,1; Fuß ×0,72, Spitze ×1,35 | hoch bei Bodenblick | S–M |
| 8 | Blattkarten auf Kugelkern mit Kugelnormalen | siehe Codeblock | mittel bis hoch | S–M |
| 9 | Untere Fläche und Vordergrund füllen: Ast, Gras, Zaun, Kiste am Rand | 1–2 dunklere, unscharfe Formen, je < 20 % Bildfläche | hoch | S |
| 10 | Bodenmischung: großflächiges Weltkoordinaten-Rauschen, Wegkanten ausgefranst | Wellenlänge 20–40, ±12 % Helligkeit | mittel | S |
| 11 | Hügel als Silhouettenbänder mit Rauschen + Baumkante, 3 Staffelungen | Wert je Ebene +15–20 % heller | mittel | 0 |
| 12 | Leichte Hintergrund-Unschärfe nur in Nah/Halbnah | max. 6–9 px, Himmel ausnehmen (sonst verschwinden Sterne) | klein bis mittel | S |
| 13 | Texttafeln max. 888 px breit, Untertitel nicht auf Gesicht/Händen | siehe letzter Abschnitt | hoch | 0 |

- Nr. 1, 2, 3, 6, 13 zuerst: fast gratis, treffen die größten Fehler.
- Schatten/AO haben im Prototyp an Zelten und Panzern sofort Bodenkontakt gebracht; der AO-Rand war an Zeltkanten etwas zu kräftig → Stärke 1,6 auf ca. 1,0 senken.

### Gaps
- Kein Zuschauertest: „Gewinn“ ist visuelles Urteil an vier Standbildern, keine Retentionszahl.
- Flackern in Bewegung nicht geprüft. Alles ist deterministisch (keine Zeitakkumulation), aber dünne Gras-/Blattkanten können in Kamerafahrten kriechen; vor Einsatz 3–5 s Fahrt rendern.
- Comic-Pass: Beim nachträglichen Einschalten zur Laufzeit meldete WebGL „Framebuffer is incomplete: Attachments are not all the same size“ (vermutlich `normalRT` samt DepthTexture beim Größenwechsel). Nicht geprüft, ob das auch beim normalen Start mit Comic-Look passiert; bitte Konsole kontrollieren.

## Welche Licht- und Farbpraktiken geben stilisierten 3D-Szenen Tiefe?

### Takeaway
Ein warmer Schlüssel, ein blauer Himmels-Fill und ein warmer Boden-Rückstrahler, Schatten kühl statt schwarz, Ferne in Himmelsfarbe, Details dort weglassen, wo niemand hinsehen soll.

### Cited Findings
- Aufbau für Außenlicht mit drei gerichteten Termen: Sonne ca. (1.64, 1.27, 0.99); Himmel `0.5+0.5*n.y` ca. (0.16, 0.20, 0.28); Rückstrahler aus horizontal umgekehrter Sonnenrichtung ca. (0.40, 0.28, 0.20). Occlusion nur auf Himmel und Rückstrahler, nicht auf die Sonne. — [Inigo Quilez, Outdoors Lighting](https://iquilezles.org/articles/outdoorslighting/)
- Halbschatten farbig tönen: Schattenterm pro Kanal mit Exponenten (1.0, 1.2, 1.5) → warmer Rand. Materialalbedo um 0,2 halten und über Lichtstärke aufhellen. — [Inigo Quilez, Outdoors Lighting](https://iquilezles.org/articles/outdoorslighting/)
- Dunstfarbe abhängig von der Sonnenrichtung: Mischung (0.5,0.6,0.7) → (1.0,0.9,0.7) mit `pow(max(dot(rd,sun),0),8)`; Höhennebel mit exponentieller Dichte ist analytisch integrierbar und damit billig. — [Inigo Quilez, Fog](https://iquilezles.org/articles/fog/)
- Valve-Regeln für Team Fortress 2: warm-zu-kühl-Schattierung („Shadows go to cool, not black“), mehr Sättigung an der Licht-Schatten-Grenze, hochfrequente Details wo möglich weglassen, Silhouetten mit hellen Kanten statt dunkler Konturen betonen. — [Mitchell/Francke/Eng, SIGGRAPH 2007 (PDF)](https://www.advances.realtimerendering.com/s2007/Mitchell-IllustrativeRenderingInTF2(Siggraph07%20Course%20Notes).pdf)
- Farbverteilung dort: gedämpfte Farben dominieren, kleine gesättigte Flächen setzen Akzente, Komplementärfarben in kleinen Requisiten. Rückstrahllicht sei „critical to truly grounding characters“. — [ebd.](https://www.advances.realtimerendering.com/s2007/Mitchell-IllustrativeRenderingInTF2(Siggraph07%20Course%20Notes).pdf)
- Abstraktion mit Entfernung: Tiefennebel, und die Fernkulisse wird absichtlich malerischer und einfacher modelliert, damit sie keine ablenkende Unruhe erzeugt. — [ebd.](https://www.advances.realtimerendering.com/s2007/Mitchell-IllustrativeRenderingInTF2(Siggraph07%20Course%20Notes).pdf)
- Texturen mit lockeren Pinselstrichen *in der 3D-Welt* (nicht als Bildfilter) bleiben von Bild zu Bild stabil. — [ebd.](https://www.advances.realtimerendering.com/s2007/Mitchell-IllustrativeRenderingInTF2(Siggraph07%20Course%20Notes).pdf)

### Inferences
- Der letzte Punkt passt direkt zur Vorgabe „kein Flackern“: Malstruktur in Canvas-Texturen, nicht als Post-Effekt.
- `HemisphereLight` deckt Himmel und Rückstrahler grob ab: Himmel kühl, `groundColor` als Bodenfarbe (Wiese ca. `#6f8a4a`, Weg `#8a7454`) statt Grau. Hemi ist derzeit schwach, weil three seit r155 physikalisch rechnet (diffus durch π geteilt).
- **Werteplan** (Startregel, unbelegt): Ferne hell und entsättigt, Mittelgrund mittel, Vordergrundrahmen dunkel; hinter dem Kopf ruhige Fläche. Weiße Köpfe brauchen Grund ≤ 60 % Helligkeit, schwarze Arme Grund ≥ 25 %, also Mittelwerte hinter der Hauptfigur. Test: Bild auf 108×192 verkleinern und entsättigen; Figur und Handlung müssen lesbar bleiben.
- **Nacht = blau, nicht schwarz**: kein Weltpixel unter ca. 8 % sRGB außer Konturen; ein warmer Akzent (Laterne/Fenster) neben der Figur.
- **Farbskript pro Folge**: 4–6 Kapitel mit je Himmel-, Dunst-, Licht- und Akzentfarbe; Höhepunkt mit größtem Farbkontrast. Als ein Preset-Objekt, das Himmel, Dunst, Hemi, Sonne und Grade gemeinsam setzt.
- Dunst exakt auf die Horizontfarbe des Himmelsshaders abstimmen, sonst zeichnen sich Hügel als ausgeschnittene Scheiben ab.

### Gaps
- Keine Quelle mit festen Wert-/Kontrastprozenten für Cartoonfiguren vor 3D; Zahlen oben sind Startwerte.

## Wie integrieren Produktionen 2D-Figuren in 3D-Hintergründe?

### Takeaway
Gemeinsame Licht- und Farbreferenz für Figur und Grund, echte Schatten/AO am Kontakt, Details um die Handlung konzentrieren und sonst weglassen. Unschärfe ist nur eine von mehreren Lösungen; Spider-Verse nutzt bewusst andere Mittel.

### Cited Findings
- *Klaus*: bis zu acht Lichtebenen auf den 2D-Figuren, u. a. Ambient Occlusion, Subsurface, Kantenlicht, Augenglanz, Rückstrahler; Hintergrundmaler und Figurenlicht arbeiten nach derselben Farb-/Lichtreferenz. — [befores & afters](https://beforesandafters.com/2019/11/14/heres-what-made-the-2d-animation-in-klaus-look-3d/)
- *Arcane*: erst ein 3D-Set, dann gemalte Texturen per Projektion; Bereiche, mit denen Figuren interagieren, bekommen mehr Detail, der Rest wird weicher gehalten. — [80.lv](https://80.lv/articles/arcane-artists-show-how-they-combine-traditional-art-3d-for-backgrounds)
- *Spider-Verse*: statt Tiefenunschärfe versetzte Farben wie bei Fehldruck; Halbton und Schraffur; Animation meist auf Zweiern (ca. 12 Bilder/s), Posen auch länger gehalten. — [fxguide](https://www.fxguide.com/?p=244678)
- *Across the Spider-Verse*: „depth of detail“: je weiter weg, desto weniger Detail statt Unschärfe. [Auszug] — [Suchtreffer zu Foundry/VFX-Berichten](https://foundry.com/insights/film-tv/across-the-spider-verse-nuke-mari-katana) (Zuordnung des Zitats zu genau dieser Seite nicht geprüft)
- *HD-2D (Octopath)*: Pixel-Figuren in 3D-Umgebungen mit dynamischem Licht und Tiefenunschärfe. [Auszug] — [Wikipedia HD-2D](https://en.wikipedia.org/wiki/HD-2D). Die Macher beschreiben, dass sie von einem stark vereinfachten Bild ausgehen und danach realistische Effekte aufbauen. — [Nintendo Life](https://www.nintendolife.com/news/2022/05/triangle-strategy-producers-talk-hd-2d-and-why-other-devs-havent-used-it)
- TF2 nutzt breite Kantenlichter mit Fresnel-Maske `(1−n·v)^4`, gewichtet mit `n·up`, also nur an nach oben gerichteten Kanten, weil Menschen Licht von oben erwarten. — [Mitchell et al. (PDF)](https://www.advances.realtimerendering.com/s2007/Mitchell-IllustrativeRenderingInTF2(Siggraph07%20Course%20Notes).pdf)

### Inferences
Für Papp-Figuren (`MeshBasicMaterial`, reagieren nicht auf Licht):
- **Lichttönung pro Szene**: `material.color` = Mischung aus Weiß und Umgebungslicht, z. B. Tag `#ffffff`, Abend `#ffe6d2`, Nacht `#c4cdf0` (Gesicht bleibt lesbar). Kostet 0.
- **Verlauf auf der Karte**: untere 25 % mit Bodenfarbe bei 10–15 % tönen (Rückstrahler), oben 5–8 % Himmelsfarbe. Nur auf Pixel mit Alpha, in der Canvas mit `globalCompositeOperation = "source-atop"`. Fast gratis.
- **Kantenlicht in 2D**: Silhouette um 4–6 px in Lichtrichtung versetzt, Differenzform mit Lichtfarbe innen füllen (`source-atop`), bevorzugt oben/seitlich. S-Kosten; nur bei Haupt-, nicht Mengenfiguren.
- **Echter Schlagschatten der Figur**: unsichtbare Schattenkarte derselben Ebene mit `customDepthMaterial` (`MeshDepthMaterial`, `alphaTest`), zur Sonne statt zur Kamera gedreht, sonst wird der Schatten zur Linie. Kontaktfleck zusätzlich behalten, aber kleiner und dunkler: Radius ca. 1,2× Fußbreite, 60–70 % Mitte.
- **Füße im Gras**: 2–4 Büschel vor die Füße stellen, die Figur steht dann *in* der Welt. Im Prototyp entstand das automatisch und war einer der stärksten Integrationseffekte. Figurenzahl und Lesbarkeit der Schuhe prüfen.
- **Linien nach Rang**: Figur mit dicker schwarzer Kontur, handlungswichtige Requisite mit dünnerer dunkelfarbiger Linie, Hintergrund ohne. Erklärt dem Auge, was wichtig ist; globale Weltlinien überall würden das verwischen.
- **Zweier**: Mimik und Pose auf 15 Bilder/s halten, Kamera und Ortsbewegung weiter auf 30 Bilder/s, sonst rutschen Füße bzw. ruckelt die Fahrt. Sparsam testen; frühere Vorgabe „kein Ruckeln“ beachten.
- **AO/Dunst nicht über Figuren legen**: getrennte Tiefe Ebene 0/1, wie im Code unten.
- Fehldruck-Farbversatz eher nicht: auf kleinem Handybild mit starker Kompression wirkt er leicht wie ein Fehler.

### Gaps
- Offizielles Unreal-Interview zu Octopath II lieferte 403; keine Primärwerte zu Blende/Unschärfe. Zu Paperman und Paper Mario nicht recherchiert (Budget), keine Aussagen dazu.

## Welche three.js-Techniken machen Laub, Boden, Häuser und Himmel weniger nach Kugeln und Quadern?

### Takeaway
Kern plus Karten: einfache Form behalten, Silhouette mit Karten aufbrechen, Normalen von der einfachen Form übernehmen. Instanzen sind im Software-Renderer erstaunlich billig, solange die Bildfläche pro Element klein bleibt.

### Cited Findings
- Airborn-Bäume: innere „Blase“ plus lose Blattflächen; die Normalen der Blase werden auf die Blätter übertragen, das ergibt einen weichen Schattenverlauf statt Fleckenmuster. Der Kern verdeckt die hinteren Blätter. Bei Tiny Glades drehen sich die Flächen im Shader zur Kamera. — [Simon Schreibt](https://simonschreibt.de/gat/airborn-trees/)
- Verwandt: Normalen einer gestreckten Halbkugel übertragen, damit die Unterseite der Krone im Schatten liegt. [Auszug] — [Polycount](https://polycount.com/discussion/209623/smooth-foliage-like-in-breath-of-the-wild-europa-by-helder-pinto-mini-tutorial)
- Animestil-Baum in three.js: Krone in Büschel teilen und das Material je Büschel anwenden. — [three.js-Forum](https://discourse.threejs.org/t/fluffy-tree-anime-style/86626)
- Gras: gekreuzte Karten mit Alpha, Farbverlauf Fuß → Spitze entlang `uv.y` (dunkler Fuß ersetzt AO), Rauschtextur mischt zwei Spitzenfarben, Nebel in Bodenfarbe versteckt das Ende des Grases, 16×16 Kacheln für Frustum-Culling, drei Detailstufen. — [Codrops, Fluffy Grass](https://tympanus.net/codrops/2025/02/04/how-to-make-the-fluffiest-grass-with-three-js/)
- [Messung] 16.000 Büschel (80.000 Dreiecke) und 112.000 Blattkarten kosteten zusammen ca. 150–200 ms pro Bild in drei von vier Einstellungen, rund 700 ms wenn sie nah vor der Kamera viel Fläche füllen (t=2).

### Inferences
Baurezepte:
- **Blattkarten**: Kugelkern auf 55 % abdunkeln; 80–110 Karten je Kugel von Radius ≈ 2, Kartengröße 0,55–1,15; `alphaTest 0.5` (kein Blending, keine Sortierfehler); Normale = Kugelrichtung + 0,35 nach oben; Farbe nach Höhe 0,55 → 1,3. **Karten näher als 7 Einheiten an der Kamera verwerfen**, sonst verdeckt ein Blatt das ganze Bild (im Prototyp passiert). Im Prototyp noch etwas fleckig: Kern und Karten farblich näher bringen.
- **Achtung Overrides**: `scene.overrideMaterial` (Normalen-/Tiefenbild des Comic-Passes) ignoriert `alphaTest`; Blattkarten würden dort als Quadrate Linien ziehen. Für diesen Durchgang ausblenden.
- **Dichte und Maßstab** (Startregeln): drei Größenklassen groß/mittel/klein etwa 1 : 3 : 10; Kleinteile in Gruppen zu 3–5 an Kanten häufen (Hauswand, Zaun, Wegrand), Mitte frei lassen; je Schauplatz 3–5 erzählende Requisiten mit Gebrauchsspuren.
- **Baumstamm**: aus Orange in Graubraun (`#6b5238`), Wurzelanlauf, 2 Äste, 3–5° Neigung, Größe ±25 %.
- **Häuser**: Kanten abgefast (0,05–0,12), Dachüberstand 0,6–1,0, dunkler Sockel, Fensterlaibung 0,3 tief statt aufgesetzter Platte, First minimal durchgebogen, vertikaler Vertexfarbverlauf ×0,75 unten → ×1,05 oben, einzelne abweichende Steine/Ziegel als Instanzen. Alles einmalig beim Aufbau, praktisch 0 pro Bild.
- **Boden**: niederfrequentes Rauschen in Weltkoordinaten per `onBeforeCompile` bricht die Kachelung; Wegrand mit Rauschen versetzen und mit Grasbüscheln überdecken; Boden leicht wellen (Amplitude 0,1–0,3, nur außerhalb der Laufwege, sonst schweben Füße).
- **Triplanar** erst bei Felsen/Hügeln: drei Texturzugriffe pro Pixel, im Software-Renderer auf großen Flächen spürbar.
- **Wasser**: 3 Farbstufen nach Uferabstand, heller Uferschaum, 6–10 horizontale Glanzstreifen statt einer Physical-Fläche.
- **Himmel**: große Cumulus-Formen mit klarer Unterseite statt feinem fbm; Horizont heller. Als Canvas-Textur einmal je Tageszeit malen: schöner *und* billiger als 5-Oktaven-fbm pro Pixel.
- **Wind**: `sin(t*1.6 + x*0.35 + z*0.22) * 0.12 * höhe²`, `t` aus der Bildzeit; Amplitude klein halten.
- **Mengen begrenzen**: Gras nur im Bereich 60–80 Einheiten um das Kameraziel, Rest über Bodentextur; Schattenwurf von Gras aus.

Erprobter Post-Pass (vor `grade` einfügen; `A` = Tiefe Ebene 0, `F` = Tiefe Ebene 1, beide mit `scene.overrideMaterial` bzw. normalen Figurenmaterialien gerendert, Schatten-Update dabei aus). Wichtig: `cam.near` ändert sich pro Einstellung und muss jedes Bild übergeben werden. Tonwerte sind linear (vor dem OutputPass). Das AO nutzt gegenüberliegende Probenpaare in 1/Tiefe; ebene Flächen ergeben dadurch exakt null, also kein Schmutz auf schrägem Boden.

```js
(async()=>{const w=await import("/welt.js"),T=w.THREE;const {ShaderPass}=await import("three/addons/postprocessing/ShaderPass.js");
const mk=()=>new T.WebGLRenderTarget(1080,1920,{depthTexture:new T.DepthTexture(1080,1920,T.UnsignedIntType),minFilter:T.NearestFilter,magFilter:T.NearestFilter});const A=mk(),F=mk();const om=new T.MeshBasicMaterial();
const P=new ShaderPass({uniforms:{tDiffuse:{value:null},tW:{value:null},tF:{value:null},uFog:{value:new T.Color()},uPx:{value:new T.Vector2(1/1080,1/1920)},uBl:{value:0},uN:{value:.1},uS:{value:16},uH:{value:new T.Vector4()}},
vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
fragmentShader:`uniform sampler2D tDiffuse,tW,tF;uniform vec3 uFog;uniform vec2 uPx;uniform float uBl,uN,uS;varying vec2 vUv;
float lin(float z){float n=uN,f=3000.;return n*f/(f-z*(f-n));}float wl(vec2 o){return lin(texture2D(tW,vUv+o).x);}
void main(){vec4 c=texture2D(tDiffuse,vUv);float zw=texture2D(tW,vUv).x,zf=texture2D(tF,vUv).x;float d0=lin(zw);float fig=step(zf,zw)*step(zf,.99999);float sky=step(.99999,zw);
if(fig<.5){
 float bl=uBl*(sky>.5?1.:smoothstep(uS*1.3,uS*5.,d0));
 if(bl>.05){vec3 s=c.rgb;float n=1.;for(int i=0;i<12;i++){float a=float(i)*2.39996,r=sqrt((float(i)+.5)/12.)*bl*9.;vec2 q=vUv+vec2(cos(a),sin(a))*r*uPx;float g=step(texture2D(tF,q).x,.99999);float ww=(1.-g)*step(d0*.6,lin(texture2D(tW,q).x));s+=texture2D(tDiffuse,q).rgb*ww;n+=ww;}c.rgb=s/n;}
 if(sky<.5){float iz=1./d0,ao=0.;float pr=clamp(1.7/d0,.004,.10);vec2 asp=vec2(1.,uPx.y/uPx.x);
 for(int i=0;i<8;i++){float a=float(i)*.3927+.2,r=pr*(.3+.7*fract(float(i)*.618+.2));vec2 q=vec2(cos(a),sin(a))*asp*r;float e=((1./wl(q)+1./wl(-q))*.5-iz)/iz*d0;ao+=smoothstep(.04,.8,e)*(1.-smoothstep(2.,5.,e));}
 c.rgb*=mix(vec3(1.),vec3(.22,.26,.42),clamp(ao/8.*1.6,0.,1.));
 float nf=(1.-exp(-max(d0-uS,0.)*.0042))*.62;c.rgb=mix(c.rgb,uFog,nf);}}
gl_FragColor=c;}`});
P.uniforms.tW.value=A.depthTexture;P.uniforms.tF.value=F.depthTexture;w.composer.insertPass(P,w.composer.passes.indexOf(w.grade));w.__P=P;window.__P=P;
const o=P.render.bind(P);P.render=(r,...a)=>{const s=w.scene,m=w.cam.layers.mask;const sh=w.renderer.shadowMap.autoUpdate;w.renderer.shadowMap.autoUpdate=false;
 s.overrideMaterial=om;w.cam.layers.set(0);r.setRenderTarget(A);r.clear();r.render(s,w.cam);s.overrideMaterial=null;w.cam.layers.set(1);r.setRenderTarget(F);r.clear();r.render(s,w.cam);w.cam.layers.mask=m;w.renderer.shadowMap.autoUpdate=sh;
 P.uniforms.uN.value=w.cam.near;P.uniforms.uS.value=Math.max(16,w.cam.position.distanceTo(w.key.target.position)*1.1);const t=w.U.uTag.value,ab=w.U.uAbend.value;P.uniforms.uFog.value.setRGB(.045,.065,.17).lerp(new T.Color().setRGB(.42,.60,.82),t).lerp(new T.Color().setRGB(.55,.36,.40),ab*.55);o(r,...a);};})()
```

Erprobte Blattkarten und Grasbüschel (an `heckenWall`-Instanzen von NORMANDIE):

```js
(async()=>{const w=await import("/welt.js"),G=await import("/geisterarmee.js"),T=w.THREE;let s=5;const r=()=>(s=s*16807%2147483647)/2147483647;
const cv=document.createElement("canvas");cv.width=cv.height=128;const x=cv.getContext("2d");x.fillStyle="#fff";for(let i=0;i<15;i++){const a=r()*7,d=r()*40;x.beginPath();x.ellipse(64+Math.cos(a)*d,64+Math.sin(a)*d,20,10,r()*7,0,7);x.fill();}
const tex=new T.CanvasTexture(cv);tex.generateMipmaps=true;
let H=null;G.NORMANDIE.g.traverse(o=>{if(o.isInstancedMesh&&!H)H=o;});
const src=[];const M=new T.Matrix4(),p=new T.Vector3(),q=new T.Quaternion(),sc=new T.Vector3(),col=new T.Color();
for(let i=0;i<H.count;i++){H.getMatrixAt(i,M);M.decompose(p,q,sc);H.getColorAt(i,col);src.push([p.clone(),sc.x,col.clone()]);}
const per=110,n=src.length*per;const mat=new T.MeshStandardMaterial({alphaMap:tex,alphaTest:0.5,side:T.DoubleSide,roughness:1});
mat.onBeforeCompile=S=>{S.vertexShader=S.vertexShader.replace("#include <common>","#include <common>\nattribute vec3 aN;").replace("#include <beginnormal_vertex>","vec3 objectNormal=aN;")
 .replace("#include <defaultnormal_vertex>","vec3 transformedNormal=normalize(normalMatrix*objectNormal);");
 S.fragmentShader=S.fragmentShader.replace("#include <normal_fragment_begin>","vec3 normal=normalize(vNormal); vec3 nonPerturbedNormal=normal;").replace("#include <alphamap_fragment>","diffuseColor.a*=texture2D(alphaMap,vAlphaMapUv).r; if(length(vViewPosition)<7.) discard;");};
const geo=new T.PlaneGeometry(1,1),aN=new Float32Array(n*3);geo.setAttribute("aN",new T.InstancedBufferAttribute(aN,3));const im=new T.InstancedMesh(geo,mat,n);let k=0;const nn=new T.Vector3(),e=new T.Euler(),qq=new T.Quaternion(),pp=new T.Vector3(),ss=new T.Vector3();
for(const [c,R,co] of src)for(let j=0;j<per;j++){const y=r()*2-1,a=r()*6.283,h=Math.sqrt(1-y*y);nn.set(h*Math.cos(a),y,h*Math.sin(a));pp.copy(c).addScaledVector(nn,R*0.97);qq.setFromUnitVectors(new T.Vector3(0,0,1),nn);qq.multiply(new T.Quaternion().setFromEuler(new T.Euler((r()-.5)*1.1,(r()-.5)*1.1,r()*6)));
 const z=0.55+r()*0.6;M.compose(pp,qq,ss.set(z,z,z));im.setMatrixAt(k,M);nn.y+=0.35;nn.normalize();aN[k*3]=nn.x;aN[k*3+1]=nn.y;aN[k*3+2]=nn.z;const hh=Math.min(1,Math.max(0,pp.y/6));im.setColorAt(k,col.copy(co).multiplyScalar((0.55+0.75*hh)*(0.85+r()*0.3)).lerp(new T.Color("#c8d84a").multiplyScalar(0.8),hh*0.08));k++;}
H.material.color.setScalar(0.55);im.layers.set(0);im.receiveShadow=true;im.frustumCulled=false;H.parent.add(im);
// grass tufts: single merged 5-blade tuft, up normals
const bl=[];const idx=[];const vc=[];const nr=[];for(let b=0;b<5;b++){const a=b*1.26,ox=Math.cos(a)*.16,oz=Math.sin(a)*.16,lx=Math.cos(a)*.3,lz=Math.sin(a)*.3,wd=.07,h=.55+.3*((b*7)%5)/5;const i0=bl.length/3;bl.push(ox-wd*Math.sin(a),0,oz+wd*Math.cos(a),ox+wd*Math.sin(a),0,oz-wd*Math.cos(a),ox+lx,h,oz+lz);idx.push(i0,i0+1,i0+2);vc.push(.72,.72,.72,.72,.72,.72,1.35,1.35,1.05);for(let z=0;z<3;z++)nr.push(0,1,0);}
const gg=new T.BufferGeometry();gg.setAttribute("position",new T.Float32BufferAttribute(bl,3));gg.setAttribute("color",new T.Float32BufferAttribute(vc,3));gg.setAttribute("normal",new T.Float32BufferAttribute(nr,3));gg.setIndex(idx);
const N=16000,gm=new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:1});gm.onBeforeCompile=S=>{S.fragmentShader=S.fragmentShader.replace("#include <normal_fragment_begin>","vec3 normal=normalize(vNormal); vec3 nonPerturbedNormal=normal;");};
const gr=new T.InstancedMesh(gg,gm,N);for(let i=0;i<N;i++){const cl=Math.pow(r(),1);const X=-61+r()*122,Z=-50+r()*100;const pat=Math.sin(X*.21+Math.sin(Z*.17)*2)*Math.sin(Z*.19+X*.05);const z=(0.6+r()*.7)*(pat>0?1.25:.7);M.compose(p.set(X,.07,Z),q.setFromEuler(e.set(0,r()*6.28,0)),sc.set(z,z,z));gr.setMatrixAt(i,M);gr.setColorAt(i,col.set(pat>0?"#5e9438":"#7cae4c").multiplyScalar(.9+r()*.25));}
gr.receiveShadow=true;H.parent.add(gr);window.__o=[im,gr];const rr=w.renderer.render.bind(w.renderer);w.renderer.render=(s,c)=>{const o=!!s.overrideMaterial;im.visible=!o;gr.visible=!o;rr(s,c);im.visible=gr.visible=true;};console.log("cards",n,"tufts",N);})()
```

### Gaps
- Polycount-Anleitung (BotW-Laub) lieferte 403. Zu Set-Dressing-Dichten gab es keine zitierfähige Zahlenquelle; Regeln oben sind Erfahrungs-/Startwerte.
- Triplanar, Hauskanten, gemalter Himmel, Figurenschlagschatten und 2D-Kantenlicht sind nicht prototypisiert.

## Bildaufbau für 9:16-Handybildschirme

### Takeaway
Nur etwa die Bildmitte ist sicher. Handlung und Gesicht gehören in y ≈ 290–1250 von 1920, Text höchstens 888 px breit; Tiefe entsteht durch vertikal gestapelte Ebenen, nicht durch Breite.

### Cited Findings
Randabstände bei 1080×1920, aus Werbevorgaben abgeleitet (geprüft 23.09.2026 durch die genannte Seite):

| Plattform | oben | unten | links | rechts |
|---|---|---|---|---|
| TikTok (In-Feed-Vorlage, ausgemessen) | 240 | 660 | 120 | 120; ab y 840 nach unten 300 |
| Instagram Reels (Meta Ads Guide, 14 %/35 %/6 %) | 269 | 672 | 65 | 65 |
| YouTube Shorts (Google Ads) | 288 | 672 | 48 | 192 |
| Gemeinsamer Bereich | 288 | 672 | 120 | 192; ab y 840 300 |

— [Upload-Post Safe Zone Checker](https://www.upload-post.com/tools/safe-zone-checker/)
- Für organische Posts gibt es laut derselben Seite keine offiziellen Zahlen; längere Bildtexte verdecken auf TikTok mehr vom unteren Rand. — [ebd.](https://www.upload-post.com/tools/safe-zone-checker/)
- Google weist darauf hin, dass Knöpfe je nach Format und Bildschirm an anderer Stelle liegen können. — [Google Ads Help](https://support.google.com/google-ads/answer/13547298)

### Inferences
- **Text**: gemeinsamer Bereich x 120–888, also 768 px; mittig gesetzt ohne Kollision mit der Leiste oberhalb y 840 maximal x 192–888. Heute reicht `#cap` von x 15 bis 1065 bei y ≈ 1185; lange Wörter wie „gummifahrzeuge“ (ca. 990 px) laufen unter die rechte Knopfleiste. Schriftgröße automatisch verkleinern, bis ≤ 780 px; Tafel oben zweizeilig ab ca. 10 Zeichen. Tafel sitzt mit y ≈ 250–350 knapp im TikTok-, teils über dem YouTube-Bereich: Oberkante auf ≥ 290.
- **Untertitel vs. Figur**: Untertitelband y ≈ 1130–1250 freihalten; Gesicht im Band y 400–850. Bei Halbnah Kamera so setzen, dass Brust/Bauch hinter dem Untertitel liegt, nie Hände oder Mund.
- **Ebenen**: Vordergrundrahmen an einer Ecke unten oder seitlich (Gras, Zaunlatte, Ast), Figur bei 25–60 % Bildhöhe, ruhiger Mittelgrund, Landmarke im oberen Drittel, Himmel max. 35 % außer als Textfläche. Unter y 1250 keine Handlung, aber gefüllter Boden: Gras, Weg als Führungslinie, Schatten.
- **Kamera**: vertikaler FOV 55° bei 9:16 ergibt nur ca. 33° horizontal. Totale 50–60° und erhöht (Weg/Fluss führt nach oben), Dialog 30–38° aus größerem Abstand (Hintergrund wirkt größer, weniger leere Seiten), Bedrohung tief mit 60–70°. Augenhöhe der Hauptfigur als Standard; leicht darunter (10–15 % der Körpergröße) macht Figuren wichtiger.
- **Zwei Figuren**: in die Tiefe staffeln (eine 1,5–1,8× größer vorn) statt nebeneinander; verhindert abgeschnittene Hände wie in Bild 600.
- **Ein Blickpunkt**: höchster Kontrast und höchste Sättigung nur dort. Prüfschritt: Standbild auf 108×192 + Overlay der Randbereiche.

### Gaps
- Meta- und TikTok-Originalseiten nicht selbst geöffnet; Werte sind über die Checker-Seite belegt. Die Google-Hilfeseite nennt im Text keine Pixelwerte (nur Grafik).
- Keine belastbare Quelle zu optimaler Brennweite für 9:16-Cartoons; Werte sind Ableitung.
