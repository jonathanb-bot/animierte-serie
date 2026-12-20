# Licht und Rendering für den Spielzeug-/Roblox-Look in three.js

Ausgangslage im Repo (selbst geprüft, keine Webquelle): `block/welt.js` nutzt three **0.170.0** (`block/package.json`), `ACESFilmicToneMapping` mit Belichtung 1.0, EffectComposer mit RenderPass → UnrealBloomPass (Stärke 0.55, Radius 0.5, Schwelle 0.92) → eigener Grade-ShaderPass (Vignette 0.35, Wärme, Flash, Wisch) → OutputPass. Licht: HemisphereLight `#5a6ab0`/`#141018` 0.6, Mond-Directional 0.5, Key `#ffd8b0` 1.6, Rim `#9ab8ff` 1.0. Materialien: ~180× MeshStandardMaterial, ~57× MeshPhysicalMaterial, ~79× MeshBasicMaterial. `figuren.js` setzt `castShadow = true`, aber nirgends in `block/*.js` wird `renderer.shadowMap.enabled` gesetzt, also werden wahrscheinlich gar keine Schatten gezeichnet. Kein scene.environment (keine IBL), kein AO, kein DOF, kein SMAA (nur `antialias: true` am Renderer, was im Composer-Rendertarget nicht greift).

## 1. Drei-Punkt-Licht (Key, Fill, Rim) und Figuren vom Hintergrund lösen

### Takeaway
Die wirksamste Trennung von Figur und Hintergrund kommt von einem kräftigen Gegen- bzw. Kantenlicht hinter der Figur, das etwas zur Seite versetzt ist, plus Werte- und Farbtemperatur-Kontrast: warme, hellere Figur vor kühlerem, ruhigerem und etwas dunklerem Hintergrund. Pixar hat für einen stilisierten Teil von Toy Story 5 das Figurenlicht sogar auf „Umgebungslicht plus gerichtetes Kantenlicht“ reduziert.

### Cited Findings
- Pixars RenderMan-Lehrmaterial: Eine der häufigsten Techniken sind sehr helle Lichter hinter der Figur, die sie über ihre Silhouette vom Hintergrund lösen. Umgesetzt wird das mit einem großen Rect-Light dahinter, dazu „Kicker“ von der Seite. Light Linking verhindert, dass ein Kicker für die Haare ungewollte Glanzlichter in Augen oder Gesicht setzt. — [Pixar RenderMan „Only a Dream“](https://renderman.pixar.com/only-a-dream)
- Dieselbe Quelle setzt den Key tief und seitlich und ein Bounce-/Fülllicht von der Gegenseite. Das Glanzlicht des Bounce wird auf 80 % gesenkt, damit die Augen keine störenden Reflexe bekommen. Komplementärfarben: warmer Key im Gesicht gegen eine insgesamt kühle Palette, damit die Hauptfigur „nicht leblos“ wirkt. Konkrete Key/Fill-Verhältnisse nennt die Seite nicht. — [Pixar RenderMan „Only a Dream“](https://renderman.pixar.com/only-a-dream)
- Für die „Playtime“-Sequenzen in Toy Story 5 wurde das Figurenlicht „auf Umgebungslicht und ein gerichtetes Kantenlicht vereinfacht“. Das sei für das Lesen feiner Mimik und Gesten am wirksamsten gewesen. Dazu kam stilisierte Normalenmanipulation für saubere, minimalistische Farbflächen und eine kontrollierbare Licht-Schatten-Grenze. — [Skeen et al., SIGGRAPH Talks 2026, Pixar (PDF)](https://research.pixar.com/docs/2026.SiggraphTalks.SDW.pdf)
- Blender Studio („Wing It!“): Die Wertestruktur lenkt den Blick und trennt die Figuren vom Hintergrund. Hintergrundelemente bekamen zusätzliche Kanten-Glanzlichter für einen stilisierten Look. — [Blender Studio, über Suchergebnis-Auszug](https://studio.blender.org/blog/wing-it-from-concept-to-render/) (die Seite gab beim Abruf 403 zurück, Inhalt nur aus dem Suchauszug)
- Roblox-GFX-Praxis (Blender, DevForum): einfache Flächenlichter. Für das Kantenlicht ein großes Flächenlicht hinter dem Avatar, dessen Stärke deutlich hochgedreht wird. Licht vor dem Posen setzen. Danach leichte Kontrast-/Tonwertkorrektur und dezente orange und blaue Verläufe im Modus „Weiches Licht“. Den Hintergrund leicht weichzeichnen, um Tiefenschärfe anzudeuten. — [Roblox DevForum: Professional GFX in Blender](https://devforum.roblox.com/t/intermediate-to-advanced-how-to-make-a-professional-looking-gfx-advertisement-in-blender/1249194)
- Kantenlicht = Lichtquelle hinter dem Motiv, leicht seitlich versetzt (Roblox-Studio-Thread, Prinzip übertragbar). — [Roblox DevForum: Solid colored lighting on edge](https://devforum.roblox.com/t/solid-colored-lighting-on-edge/4510596) (Inhalt laut Suchauszug)
- Warmer Key und kühles blaues Kantenlicht für Kontrast. Das empfehlen Roblox-GFX-Einsteigerseiten, die aber nach generischem SEO-Inhalt aussehen, also nur geringe Verlässlichkeit. — [roblox-gfx-lighting-tutorial.pages.dev](https://roblox-gfx-lighting-tutorial.pages.dev)
- Farbskripte: Bei Pixar (z. B. Finding Nemo) werden die Farben in dunklen Story-Momenten gedämpft und in fröhlichen heller. — Suchauszug zu [No Film School: How do you light an animated film](https://nofilmschool.com/how-do-you-light-animated-film)

### Inferences
- Für three.js ergibt sich dieses Rezept pro Einstellung (eigene Ableitung, Werte zum Austesten):
  - **Key**: DirectionalLight, warm (`#ffe2c0`), etwa 45° seitlich und 30–45° über der Figur.
  - **Fill**: Hemisphere- oder schwaches Directional-Licht von der Gegenseite, kühl, etwa ⅓–½ der Key-Stärke.
  - **Rim**: DirectionalLight oder SpotLight genau hinter der Figur, leicht seitlich und erhöht, 1.5–3× Key-Stärke, kühl oder farbig. Weil three.js kein Light Linking hat, ein Rim nur für Figuren über **Layers** bauen: Figuren und Rim auf Layer 1 legen (`light.layers` steuert, welche Objekte das Licht trifft). Alternativ ein Fresnel-Rim im Material (siehe Abschnitt 5).
- Das jetzige Setup in `welt.js` (Key 1.6, Rim 1.0) hat den Rim *schwächer* als den Key. Für klare Silhouetten sollte der Rim mindestens gleich stark oder stärker sein und hinter der Figur *relativ zur Kamera* liegen. Er muss also pro Einstellung mit der Kamera mitgeführt werden, statt fest in Weltkoordinaten zu stehen (`rim.position = figur − kameraRichtung·d + oben`).
- Hintergrund-Trennung ohne Leuchten (passt zu Issue #56 „Wirkung statt Licht“): Hintergrund etwas entsättigen und abdunkeln, Nebel bzw. Luftperspektive nutzen (FogExp2 ist schon da, könnte im Querformat stärker sein) und leichtes Bokeh in Nahaufnahmen. Das trennt Figuren, ohne dass etwas „leuchten“ muss.

### Gaps
- Keine Quelle mit konkreten Verhältnissen für Key, Fill und Rim (etwa 2:1 oder 4:1) speziell für stilisierte CG-Figuren gefunden. Werte oben sind eigene Startwerte.
- Die Wing-It-Seite von Blender Studio war nicht abrufbar (403). Nur der Suchauszug ist verwertet.

## 2. Umgebungslicht/IBL, Hemisphere, Tone Mapping, Belichtung, Farbmanagement

### Takeaway
three r170 arbeitet standardmäßig mit Farbmanagement (Linear-sRGB-Arbeitsraum, sRGB-Ausgabe über OutputPass) und physikalischen Lichteinheiten (seit r155). ACES gibt einen kontrastreichen, „dramatischen“ Look mit Farbtonverschiebungen. AgX ist bewusst flach und eine neutrale Basis fürs Grading. Neutral (Khronos PBR) gibt Farben am treuesten wieder. Für einen bunten Spielzeug-Look mit genauen Pastellfarben ist **NeutralToneMapping** (oder AgX plus eigener Kontrast im Grade-Pass) einen Test wert. Ein `RoomEnvironment` über PMREM als `scene.environment` gibt Standard- und Physical-Materialien weiche Reflexe und Füllung.

### Cited Findings
- ACES „verändert die Farben, nicht nur die Intensitäten“: Gelb, Cyan und Pink dominieren, Orange kippt Richtung Gelb, der Kontrast steigt und das Bild wird tendenziell dunkler. Stark aufgedrehte Lichter brechen in Farbtonbänder. — [three.js Forum: Tone Mapping Overview](https://discourse.threejs.org/t/tone-mapping-overview/75204)
- AgX ist mit Absicht kontrastarm („wirkt im Vergleich etwas flach“, laut Don McCurdy „very intentionally“). Es eignet sich als Basis für Color Grading. — [three.js Forum: Tone Mapping Overview](https://discourse.threejs.org/t/tone-mapping-overview/75204)
- `NeutralToneMapping` (Khronos PBR Neutral) „gibt Farben treu wieder“ und ist für Produktvisualisierung gedacht. Ein Nutzer fand es in seiner Szene „etwas übersättigt“. — [three.js Forum: Tone Mapping Overview](https://discourse.threejs.org/t/tone-mapping-overview/75204)
- Tone Mapping kostet praktisch nichts. Beim Wechsel des Operators muss die Belichtung neu abgestimmt werden. — [three.js Forum: Tone Mapping Overview](https://discourse.threejs.org/t/tone-mapping-overview/75204)
- AgX Base ist weniger gesättigt als ACES. Eine Szene, die für ACES abgestimmt ist, wird durch bloßes Umschalten nicht sofort besser. — [three.js Forum: Is AgX implemented correctly?](https://discourse.threejs.org/t/is-agx-tonemapping-implemented-correctly/60609) (über Suchauszug)
- Farbmanagement: `ColorManagement.enabled` ist standardmäßig true, Hex- und CSS-Farben gelten als sRGB und werden nach Linear-sRGB umgerechnet. Farbtexturen (`map`, `emissiveMap`) brauchen `SRGBColorSpace`, Daten-Texturen (`normalMap`, `roughnessMap`) bleiben `NoColorSpace`. Werden `r`, `g`, `b` direkt gesetzt, gelten sie als linear (keine Umrechnung). Mit Postprocessing braucht die Ausgabe einen `OutputPass`. Eigene `ShaderMaterial`s müssen selbst umrechnen (`colorspace_fragment`). Typische Fehler: fehlende sRGB-Ausgabe macht die Szene zu dunkel, doppelte Umrechnung macht sie zu hell. — [three.js Manual: Color Management](https://threejs.org/manual/pages/color-management.html)
- Seit r155 sind physikalisch korrekte Lichter Standard, deshalb ändern sich Lichtintensitäten gegenüber älteren Versionen. — [three.js Forum: Updates to lighting in r155](https://discourse.threejs.org/t/updates-to-lighting-in-three-js-r155/53733?page=2); [Updates to Color Management r152](https://discourse.threejs.org/t/updates-to-color-management-in-three-js-r152/50791)
- RoomEnvironment: `pmrem.fromScene(new RoomEnvironment()).texture` → `scene.environment`. Import aus `three/addons/environments/RoomEnvironment.js`, basiert auf model-viewer. Danach `dispose()` aufrufen. — [three.js Docs: RoomEnvironment](https://threejs.org/docs/pages/RoomEnvironment.html)
- Für die Szene als Ganzes gibt es `scene.environmentIntensity`. `material.envMapIntensity` wirkt nicht auf `scene.environment`. — [three.js Forum: Global environment map intensity](https://discourse.threejs.org/t/global-environment-map-intensity/49014) (über Suchauszug)

### Inferences
- Konkret für `welt.js` (Startwerte zum A/B-Test, eigene Ableitung):
  ```js
  renderer.toneMapping = THREE.NeutralToneMapping;   // oder AgXToneMapping + Kontrast im Grade-Pass
  renderer.toneMappingExposure = 1.0;                 // pro Operator neu abstimmen
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.3;                   // Tag 0.4–0.8, Nacht 0.05–0.15
  ```
  Achtung: Der Grade-Pass in `welt.js` sitzt *vor* dem OutputPass, rechnet also im linearen HDR-Raum. Vignette und Wärme wirken dort, aber für Kontrast- oder S-Kurven-Grading ist dieser Raum ungünstig. Eine Kurve sollte besser nach dem Tone Mapping laufen (siehe Abschnitt 3, LUT).
- ACES erklärt vermutlich einen Teil des „dunklen, grellen Flecken“-Looks: Es dunkelt ab und verschiebt Orange und Pink. Für die Pastell-Fassaden (`pastell`-Werte im Gebäude-Shader) würde Neutral oder AgX die gewollten Farben eher halten.
- Die Gebäude nutzen ein eigenes `ShaderMaterial` ohne Szenenlicht, also wirken IBL und Hemisphere-Licht dort nicht. Licht-Presets (Abschnitt 4) müssen deshalb immer auch die Uniforms (`uTag`, `uGold` …) setzen.

### Gaps
- Keine Messung gefunden, welcher Operator für bunte Spielzeugszenen objektiv „besser“ ist. Das bleibt Geschmack und braucht einen A/B-Test mit Standbildern.
- Nicht geprüft: ob `scene.environmentIntensity` schon in r170 existiert. Die Forumsquelle sagt nur „neu“, und `scene.backgroundIntensity`/`environmentIntensity` wurden meines Wissens um r162–r163 eingeführt, das ist aber unbelegt. Vor Gebrauch im Code `node_modules/three/src/scenes/Scene.js` prüfen.

## 3. AO, weiche Schatten, Bloom, DOF, Vignette, LUT, Outlines, Kantenglättung

### Takeaway
Den größten Qualitätssprung für den „gerenderten Spielzeug“-Look bringen wahrscheinlich **Schatten überhaupt einschalten** (im Repo derzeit offenbar aus), **Ambient Occlusion** (N8AO oder GTAOPass) und **SMAA statt Hardware-MSAA**, denn im Composer-Rendertarget greift `antialias: true` nicht, und AO verträgt sich nicht mit MSAA. In Nahaufnahmen kommt dezentes Bokeh dazu. Reihenfolge der Pässe: Render/AO → Bokeh → Bloom → Grade → SMAA → OutputPass. SMAA muss vor OutputPass laufen.

### Cited Findings
- **N8AO**: `N8AOPass(scene, camera, w, h)` *ersetzt* den RenderPass. `aoRadius` in Welteinheiten, etwa 1–2 Größenordnungen unter der Szenengröße. Ist er zu klein, wird AO zum Kantendetektor. `distanceFalloff` Standard 1.0, `intensity` ≈ 2 dezent, 5 (Standard) kräftig. `color` als dunkler Farbton (z. B. blau bei Himmelslicht) ahmt Streulicht nach. Mit `aoTones > 0` wird AO in Stufen quantisiert (Toon-Look). Qualitätsstufen reichen von Performance (8 Samples) bis Ultra (64 AO / 16 Denoise). `halfRes` ist etwa 2–4× schneller. `gammaCorrection = false`, wenn später ein OutputPass kommt. Hardware-Antialiasing funktioniert nicht mit AO, deshalb **SMAAPass** verwenden. — [N8AO GitHub](https://github.com/N8python/n8ao)
- **GTAOPass** (three-Addon): bessere Qualität als SSAOPass, aber teurer. `gtaoPass.output = GTAOPass.OUTPUT.Denoise`, Einstellungen über `updateGtaoMaterial()`/`updatePdMaterial()` (Poisson-Denoise: `pdSamples` 16, `pdRings` 2), `blendIntensity` 1, `setSceneClipBox()` begrenzt den AO-Bereich. — [three.js Docs: GTAOPass](https://threejs.org/docs/pages/GTAOPass.html.md)
- **Schatten**: `shadow.radius` hat mit `PCFSoftShadowMap` laut offizieller Doku keine Wirkung, weichere Kanten bekommt man dort über eine kleinere `mapSize`. `blurSamples` (Standard 8) gilt nur für VSM. VSM kann an dünner Geometrie Licht durchbluten lassen. Typische Community-Werte: `bias ≈ -0.0001`, `normalBias 0.02–0.1`. Zu viel Bias lässt Schatten „schweben“ (Peter-Panning). — [three.js Docs: LightShadow](https://threejs.org/docs/pages/LightShadow.html); [Zusammenfassung threejs-impl-shadows](https://skills.sh/openaec-foundation/three.js-claude-skill-package/threejs-impl-shadows) (Sekundärquelle)
- **Kontaktschatten** (Beispiel `webgl_shadow_contact`): Szene von unten mit Tiefenmaterial in ein Rendertarget zeichnen, horizontal und vertikal weichzeichnen (Blur-Shader aus three/examples) und auf eine Bodenebene legen. Aus großer Entfernung kann es flimmern (Präzision). — [three.js Forum: Contact shadows blinking](https://discourse.threejs.org/t/example-contact-shadows-is-blinking-artifacts/21318); [Forum: horizontal/vertical blur](https://discourse.threejs.org/t/cant-make-horizontal-and-vertical-blur-render-together/46008)
- **BokehPass**: `new BokehPass(scene, camera, {focus, aperture, maxblur})`. `focus` ist der Abstand in Welteinheiten entlang der Blickrichtung (Standard 1), `aperture` Standard 0.025, `maxblur` Standard 1 (Doku-Beispiel nutzt 0.01). Zur Laufzeit über `pass.uniforms.focus.value` usw. änderbar. Der Pass rendert die Szene selbst noch einmal für die Tiefe. — [three.js Docs: BokehPass](https://threejs.org/docs/pages/BokehPass.html.md)
- **SMAAPass** arbeitet in Linear-sRGB und muss *vor* OutputPass laufen (anders als FXAA). — [three.js Docs: SMAAPass](https://threejs.org/docs/pages/SMAAPass.html) (über Suchauszug); Passes laufen in der Reihenfolge, in der sie hinzugefügt werden, OutputPass gehört ans Ende. — [three.js Manual: How to use post-processing](https://threejs.org/manual/en/how-to-use-post-processing)
- Ältere Forenberichte: Mit BokehPass und SMAAPass zusammen wirkte jeweils nur der zuletzt hinzugefügte. Möglicherweise versionsabhängig, nicht bestätigt. — [three.js Forum: Post-Processing jagged edges](https://discourse.threejs.org/t/using-post-processing-causes-jagged-edge-on-mesh/26995) (über Suchauszug)
- **LUTPass** wendet nach dem Rendern eine Farbkorrektur an. Seine Position relativ zum OutputPass ist in den gefundenen Quellen nicht dokumentiert. — Suchauszug [Packt: Learn three.js, postprocessing passes](https://packtpub.com/en-ua/product/learn-threejs-9781803233871/chapter/chapter-11-render-postprocessing-15/section/postprocessing-passes-ch15lvl1sec61)
- **Outlines**: Inverted Hull (Rückseiten mit invertierten Normalen) gibt saubere Linien pro Objekt, kann aber Lücken haben. Three's `ToonOutlinePassNode` wirkt nur auf `MeshToonMaterial`. `OutlinePass` ist eher ein Glow für ausgewählte Objekte (MAX_RADIUS fest 4). Eigene Kantenerkennung aus Tiefe *und* Normalen bietet die meiste Kontrolle. Sobel nur auf Farbe ist fragil. — [three.js Forum: Outline Post Process](https://discourse.threejs.org/t/outline-post-process/61911.md); [Forum: full outlines as post process](https://discourse.threejs.org/t/how-to-render-full-outlines-as-a-post-process-tutorial/22674); [three.js Docs: ToonOutlinePassNode](https://threejs.org/docs/pages/ToonOutlinePassNode.html.md) (über Suchauszüge)
- Hintergrund leicht weichzeichnen deutet Tiefenschärfe an, sollte aber nicht übertrieben werden (Roblox-GFX-Praxis). — [Roblox DevForum](https://devforum.roblox.com/t/intermediate-to-advanced-how-to-make-a-professional-looking-gfx-advertisement-in-blender/1249194)

### Inferences
- Empfohlene Pass-Kette für `welt.js` (eigene Ableitung aus den Quellen oben):
  `N8AOPass (statt RenderPass; gammaCorrection=false, aoRadius ≈ 1–2 m bei Figurenhöhe ~2 m, intensity 2–3, color dunkelblau, Qualität "High"/"Ultra" weil offline)` → `BokehPass (nur Nahaufnahmen; focus = Abstand Kamera–Figur je Bild)` → `UnrealBloomPass (Schwelle hoch lassen, nur echte Lichtquellen)` → `Grade` → `SMAAPass` → `OutputPass`.
- Schatten einschalten: `renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; key.castShadow = true; key.shadow.mapSize.set(2048, 2048);` und die Schattenkamera eng um den sichtbaren Ausschnitt legen (Ortho-Bounds ±20–40 m statt ganze Stadt), dazu `normalBias 0.02–0.05`. Weil die Gebäude ein eigenes ShaderMaterial ohne Schattenempfang haben, fallen Schatten nur auf Standard- und Physical-Materialien wie Boden, Requisiten und Figuren. Ein Kontaktschatten bzw. weicher dunkler Fleck unter jeder Figur ist die billigste Variante und sorgt allein schon dafür, dass Figuren „stehen“ statt zu schweben.
- In Software-GL (SwiftShader) kosten alle Vollbild-Pässe CPU-Zeit proportional zu Pixelzahl × Samples. AO mit 64 Samples und Bokeh (rendert die Szene noch einmal) sind die teuersten Kandidaten. Tone Mapping, Vignette und LUT sind praktisch gratis. Weil offline gerendert wird, ist das vertretbar. N8AO `halfRes` ist ein Hebel, falls die Renderzeit explodiert. *(Ableitung, keine gemessenen Zahlen)*
- Outlines eher sparsam oder gar nicht: Der Roblox-/Pixar-lite-Look lebt eher von AO, weichen Schatten und Rim als von Linien. Wenn doch, dann eine eigene Tiefen-plus-Normalen-Kantenerkennung mit dunkler, farbiger statt schwarzer Linie.

### Gaps
- Keine verlässliche Quelle zur genauen Position von LUTPass vor oder nach OutputPass in r170. Er erwartet vermutlich sRGB-Eingabe (wie FXAA), ist aber unbelegt. Vor dem Einsatz im Quelltext (`examples/jsm/postprocessing/LUTPass.js`) prüfen.
- Keine Zeitmessungen für N8AO, GTAO oder Bokeh unter SwiftShader gefunden. SwiftShader ist laut Chromium ein reiner CPU-Renderer ([Chromium Docs: SwiftShader](https://chromium.googlesource.com/chromium/src/+/da170c2267b2201954efe1c8fa5d2d89ab09f7bf/docs/gpu/swiftshader.md)). Kosten müssen lokal gemessen werden.
- Nicht verifiziert, ob die N8AO-Version mit three 0.170 kompatibel ist (npm-Peer-Dependency prüfen).

## 4. Tageszeit-Presets (Tag, goldene Stunde, Nacht mit praktischen Lichtern)

### Takeaway
Goldene Stunde heißt: tiefe Sonne, wärmeres und rötliches Sonnenlicht, lange Schatten, weniger Kontrast und viel Himmelslicht. Die „blaue Stunde“ nach Sonnenuntergang taucht alles in tiefes Blau. Für Nacht und konkrete CG-Presets wurden keine belastbaren Quellen gefunden. Die Werte unten sind abgeleitet.

### Cited Findings
- Goldene Stunde: Licht durchquert mehr Atmosphäre, mehr Beleuchtung kommt vom Himmel, direktes Sonnenlicht wirkt rötlicher, der tiefe Sonnenstand verlängert die Schatten. Der Kontrast sinkt, Schatten sind weniger dunkel und Lichter brennen seltener aus. — [Wikipedia: Golden hour (photography)](https://Www.Wikipedia.org/wiki/Golden_hour_(photography))
- Die Farbtemperatur ändert sich zur goldenen Stunde schnell, deshalb den Weißabgleich über mehrere Einstellungen konstant halten. Die blaue Stunde folgt direkt auf den Sonnenuntergang (tiefes Blau). — [No Film School: Golden hour tips](https://nofilmschool.com/golden-hour-tips) (über Suchauszug)
- Pixar lässt Farben gemäß Farbskript mit der Emotion mitlaufen (gedämpft = dunkle Momente). — Suchauszug [No Film School](https://nofilmschool.com/how-do-you-light-animated-film)
- Warmes Licht tritt optisch hervor, kühles tritt zurück. Das nutzt man, um den Hintergrund zurück- und die Figur nach vorn zu holen. — Suchauszug zu Pixar-Lichtvortrag ([Scribd, Pixar Lighting Lecture](https://www.scribd.com/document/53541658/PixarLightingLecture)), Originaltext nicht geprüft

### Inferences
Vorgeschlagene Presets (eigene Startwerte, physikalische Einheiten ab r155, mit Standbildern abstimmen):

| Preset | Sonne/Key (DirectionalLight) | Hemisphere (Himmel/Boden, Stärke) | Rim | Env-Intensität | Nebel/Hintergrund | Bemerkung |
|---|---|---|---|---|---|---|
| Tag | `#fff4e0`, 2.5–3.5, Höhe 50–60° | `#bfe0ff`/`#8a7a5a`, 0.8–1.2 | `#ffffff` 1.5–2.5 | 0.5–0.8 | hellblau, schwach | Schatten deutlich, AO intensity 2 |
| Goldene Stunde | `#ffb070`, 2.0–3.0, Höhe 8–15° (lange Schatten) | `#ffc9a0`/`#4a3a5a`, 0.6–0.9 | Sonne von hinten als Rim nutzen (Gegenlicht), `#ffcf80` 2–4 | 0.3–0.5 | warm-orange Nebel, Himmelsverlauf | Kontrast eher niedriger, Schatten violett-blau getönt |
| Blaue Stunde | kein Sonnenlicht, Key `#9fb6ff` 0.6–1.0 | `#3a4a8a`/`#1a1420`, 0.5 | `#ffc080` von Fenstern/Laternen | 0.1–0.2 | tiefblau | erste Fenster an |
| Nacht | Mond `#8aa0ff` 0.3–0.6 als Key/Rim | `#2a3460`/`#0c0a14`, 0.3–0.5 | warmes Praxislicht (Laterne/Fenster, PointLight/SpotLight mit `decay=2`) 5–30 je nach Abstand | 0.05–0.1 | dunkelblau | Figuren *immer* noch von einer motivierten warmen Quelle angeleuchtet, damit Gesichter lesbar bleiben |

- Für Nacht entspricht das jetzige `welt.js` (Hemi 0.6, Mond 0.5, Key 1.6 warm, Rim 1.0 blau) schon dem Prinzip „warm vorn, kühl hinten“. Verbesserungen: Der Key sollte motiviert sein, also aus Richtung einer sichtbaren Laterne bzw. eines Fensters kommen, und der Rim stärker. Dazu weniger Ausleuchtung im Hintergrund, damit die Figur die hellste Stelle im Bild ist (Issue #56: Wirkung statt Leuchten).
- Presets als ein Objekt `LICHT = { tag:{…}, gold:{…}, blau:{…}, nacht:{…} }` mit einer Funktion `lichtPreset(name, t)`, die zwischen zwei Presets interpoliert. Sie setzt Lichtfarben und -stärken, `scene.environmentIntensity`, Nebel, Belichtung *und* die Shader-Uniforms `U.uTag`/`U.uGold`, damit Gebäude und Figuren zusammenpassen.

### Gaps
- Keine CG-spezifische Quelle (three.js oder Blender) mit konkreten Licht-Presets für Tag, Gold und Nacht gefunden. Die Werte oben sind nicht belegt und als Startpunkte zu verstehen.
- Keine Quelle zu Mondlicht- und Praxislicht-Rezepten für CG-Nachtszenen gefunden.

## 5. Material-Tipps (Rauheit, Verläufe, Fake-SSS, Detailgrad)

### Takeaway
Ein Kantenlicht lässt sich im Material als Fresnel-Term ins vorhandene MeshStandardMaterial einschleusen (`onBeforeCompile`), statt einen ganzen Fresnel-Shader zu ersetzen. Pixar nutzt stilisierte Normalen, damit die Flächen sauber und „flächig“ bleiben. Für glänzendes Spielzeugplastik helfen eine mittlere Rauheit und eine Umgebungskarte. Ohne IBL wirken Standard-Materialien matt und flach.

### Cited Findings
- Mit `onBeforeCompile` an MeshStandardMaterial lassen sich eigene Uniforms und Code an Chunk-Stellen einfügen. Ein kompletter Fresnel-Shader passt dort nicht hinein, nur die Rim-Logik portieren. Fügt man den Term in die Diffusfarbe ein, reagiert er auf Licht. Schreibt man ihn in die Endfarbe, ist er lichtunabhängig. Die übliche Formel lautet `pow(1 − clamp(dot(viewDir, normal)), p)`. — [three.js Forum: Fresnel Shader or similar effect](https://discourse.threejs.org/t/fresnel-shader-or-similar-effect/9997?page=2) (über Suchauszug)
- Stilisierte Normalenmanipulation hält Figuren unter wechselndem Licht in „sauberen, minimalistischen, handgemalten Farbflächen“ und macht die Licht-Schatten-Grenze steuerbar. Im Compositing ergänzt ein „Fake Albedo“ (Render geteilt durch Szenenluminanz) die Kontrolle über die Flächigkeit. — [Skeen et al., SIGGRAPH Talks 2026 (PDF)](https://research.pixar.com/docs/2026.SiggraphTalks.SDW.pdf)
- Bei AO lässt sich über `aoTones` eine stufige AO erzeugen (Toon- und Bevel-Look). — [N8AO GitHub](https://github.com/N8python/n8ao)
- Farbtexturen müssen als `SRGBColorSpace` markiert sein, sonst stimmen die Farben nicht. — [three.js Manual: Color Management](https://threejs.org/manual/pages/color-management.html)

### Inferences
- Für Blockfiguren (RoundedBoxGeometry ist schon in Gebrauch, das ist gut, denn abgerundete Kanten fangen Glanzlichter ein und wirken wie Spielzeug):
  - **Plastik/Haut**: `MeshPhysicalMaterial` mit `roughness 0.35–0.5`, `metalness 0`, `clearcoat 0.2–0.4`, `clearcoatRoughness 0.3`, `sheen 0.2–0.4` mit warmer `sheenColor` als billiger Fake-SSS-Saum auf Haut. Ohne `scene.environment` sieht Clearcoat kaum aus. Wenn das zu teuer wird: MeshStandardMaterial plus ein `onBeforeCompile`-Fresnel-Term (warm, Stärke 0.1–0.25) in die Diffusfarbe.
  - **Kleidung/Stoff**: `roughness 0.7–0.9`, leichter `sheen`.
  - **Umgebung (Asphalt, Wände)**: `roughness 0.8–1.0`, leichte Farbvariation pro Instanz und vertikale Verläufe (unten dunkler/AO-artig, oben heller). Das gibt Tiefe ohne Texturen.
  - **Detailgrad**: Figuren dürfen mehr Detail und Sättigung haben als der Hintergrund. Hintergrund reduzieren und leicht entsättigen, damit die Figur gelesen wird (folgt aus Abschnitt 1).
- Augen bzw. Gesichter (falls MeshBasicMaterial-Decals): bewusst nicht vom Tone Mapping abdunkeln lassen (`toneMapped: false` am Material) und ein kleines Glanzlicht in die Augen setzen, das ist der klassische „Leben im Blick“-Trick. *(Ableitung, keine Quelle)*

### Gaps
- Keine konkrete Quelle mit Rauheits- und Clearcoat-Werten speziell für den Roblox-/Spielzeug-Look gefunden. Die Werte sind Erfahrungswerte bzw. Ableitung.
- Keine three.js-spezifische Quelle zu Fake-SSS (Wrap-Lighting oder Sheen als Haut-Ersatz) gefunden.
- Pixars genaues Verfahren der stilisierten Normalen ist im 3-seitigen Talk nicht im Detail beschrieben.
