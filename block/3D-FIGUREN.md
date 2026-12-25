# 3D-Figuren, Bewegungen, Licht – was installiert ist und was Jonathan tun muss (25.12.)

Auftrag Jonathan 25.12.: „alles installieren und mir sagen, was ich machen muss“ (nach dem Anime-Kampf `bsp-anime` und der Werkzeug-Suche).
Ziel: statt Figuren aus Grundkörpern echte 3D-Figuren mit Skelett, echte Bewegungen und realistischeres Licht – in unserer Engine, ohne Grafikkarte.

## Schon installiert und getestet

| Werkzeug | Wofür | Wo |
|---|---|---|
| **three-vrm 3.7.0** (pixiv, MIT) | Anime-Figuren im VRM-Format (z. B. aus VRoid Studio) in unserer Engine: Skelett, Gesichtsausdrücke, Blinzeln, Blick, Haar- und Kleidphysik | `block/vrm.js` |
| **Mixamo-Übertragung** | Bewegungen von mixamo.com (FBX) auf jede VRM-Figur übertragen | `vrm.js` → `ladeMixamo`, `spiele` |
| **Poly Haven** (CC0) | Rundum-Licht (HDRI), Texturen (Stein, Holz, Metall …), Modelle – frei, auch kommerziell | `block/polyhaven.py` (Download), `block/polyhaven.js` (Engine), Ablage `block/assets/polyhaven/` mit `quellen.json` |
| **Blender 5.3.1** (als Python-Modul) | Modelle umbauen, Dateien umwandeln, Testfiguren/-bewegungen, fotorealistisch rendern (Cycles, langsam ohne Grafikkarte) | `block/blender/` |

**Test der ganzen Kette:** `block/vrm-test` lädt eine Testfigur aus Blender (`modelle/testfigur.vrm`) und einen Schwerthieb im Mixamo-Format (`bewegungen/test_hieb.fbx`), dazu einen Steinboden und Nachtlicht von Poly Haven.
Prüfen: `cd block && FORMAT=quer python3 bogen.py vrm-test 0.5`. Ergebnis: Figur lädt, Haltung, Hieb nach vorn, Schatten, Boden – alles richtig.
Die Testfigur ist absichtlich schlicht (kein Gesicht, keine Haare). Die echten Figuren kommen aus VRoid Studio.

## Der beste Weg: sauberer Anime-Look (25.12., Jonathan: „am effizientesten und am besten, so dass es sehr clean ausschaut“)

Nicht „fotorealistisch“ (dafür fehlen Grafikkarte, Modellierer und Wochen), sondern **sauberer 3D-Anime** wie Guilty Gear Xrd oder Genshin.
Das läuft in unserer Engine ohne Grafikkarte, ein Bild dauert Sekundenbruchteile, und die Kanten bleiben ruhig. Baustein `block/animelook.js`, Vergleich `block/vrm-test` (vorher) gegen `block/vrm-anime` (nachher).

| Baustein | Was es bringt | Wie |
|---|---|---|
| Anime-Schattierung | flache Farben mit harter Schattenkante statt weichem Plastik-Look | VRoid-Figuren bringen MToon mit; Kulissen: `AL.toon(objekt)` |
| Umrisslinien | klare dunkle Linien an Formkanten, keine Linien im Fotoboden | MToon-Umriss + Comic-Filter, `farbkanten: 0` |
| ruhige Farben | Haut bleibt Haut statt weiß überstrahlt | Neutral-Tonung statt ACES, Glühen nur bei echtem Leuchten |
| glatte Kanten | keine Treppen an schrägen Linien | SMAA am Ende der Kette |
| Anime-Takt | Figuren bewegen sich 12-mal pro Sekunde wie im Anime, Kamera und Effekte bleiben flüssig. Wirkt echter und verzeiht kleine Bewegungsfehler | `VR.spiele(…, { stufen: 12 })` |
| gemalte Hintergründe | Anime-Hintergründe sind gemalt, nicht fotografiert | Mal-Filter auf Poly-Haven-Panoramen oder Bilder aus ChatGPT als Hintergrundebenen (siehe unten) |

### Gemalte Hintergründe (25.12., gebaut und getestet)

Im Anime sind Hintergründe gemalt und die Figuren sauber davor. Zwei Wege, beide fertig (`block/hintergrund.js`, `block/malen.py`):

1. **Automatisch aus Poly Haven:** Rundum-Bild laden und mit dem Mal-Filter (verallgemeinerter Kuwahara) in ein Gemälde verwandeln.
   `python3 block/polyhaven.py panorama the_sky_is_on_fire` → `python3 block/malen.py block/assets/polyhaven/panorama/the_sky_is_on_fire.jpg block/assets/gemalt/himmel_feuer.jpg --breite 6144 --radius 8`
   In der Szene: `const himmel = await HG.panorama("../assets/gemalt/himmel_feuer.jpg", { drehung: 1.565 })`, pro Bild `himmel.an(Wt)`. Licht aus demselben HDRI (`polyhaven.py hdri …`), dann passt die Beleuchtung zum Himmel.
   Böden genauso malen (`malen.py … --radius 9 --durchgaenge 3 --kontrast 0.9`), Normalenkarte weglassen.
2. **Eigene Bilder aus ChatGPT** (am schönsten, weil das Motiv genau passt): als gebogene Wand hinter der Szene, `await HG.platte(Wt, "../hintergruende/ruinen.png", { mitte, radius: 150, richtung, breite: 1.4 })`.
   Mehrere Ebenen (Himmel weit, Stadt mittel, Trümmer nah, PNG mit Transparenz) ergeben Tiefe beim Kameraschwenk.

**Vorlage für ChatGPT** (Jonathan, einfach kopieren und das Motiv anpassen):

> Erstelle ein breites Hintergrundbild im Stil eines hochwertigen Anime-Kinofilms: gemalt, weiche Pinselstruktur, klare Formen, stimmungsvolles Licht. Motiv: zerstörter Stadtplatz bei Nacht, riesiger roter Mond, Ruinen von Hochhäusern, glühende Risse im Boden. Blick auf Augenhöhe, Horizont im unteren Drittel, Boden unten gut sichtbar. Querformat 16:9, so groß wie möglich. Keine Figuren, keine Menschen, keine Tiere, kein Text, keine Logos.

Für Tiefe zusätzlich: „Jetzt nur die Trümmer im Vordergrund aus demselben Bild als eigene Ebene mit transparentem Hintergrund (PNG).“
Bilder in den Chat hängen oder nach `block/hintergruende/` hochladen. Keinen Studio- oder Künstlernamen in den Text schreiben.

**Demo:** `block/vrm-anime` (gemalter Sonnenuntergang, gemalter Boden, Testfigur im Anime-Look, Hieb im Anime-Takt).
Gelernt: Toon-Stufen brauchen für abgewandte Flächen 0 direktes Licht (`verlauf()`), sonst zeichnet die Schattenkarte Streifen auf Kisten und Wände.

### Weitere geprüfte Möglichkeiten

| Möglichkeit | Bewertung |
|---|---|
| KI-Veredelung über vidIQ (MiniMax H3 macht aus unserem 3D-Video einen Anime-Clip) | Größter Qualitätssprung, aber 180 Credits pro 15 s (768p). Am 25.12. waren nur 4 Credits übrig, neue ab 1.1. Nur mit Jonathans OK. |
| Bewegungen aus eigenem Video (Rokoko Vision, DeepMotion) | Gut für Spezialbewegungen, die Mixamo nicht hat. Kostenlose Stufen mit kleinem Monatskontingent, Lizenz für kommerzielle Nutzung vorher prüfen. |
| Bewegungen aus Text (NVIDIA Kimodo, Tencent HY-Motion) | Offen verfügbar, braucht aber eine Grafikkarte, Lizenzen prüfen. Später. |
| Fotorealismus mit Blender Cycles | Zu langsam ohne Grafikkarte (geschätzt 1–3 min pro Bild) und nicht „clean“ im Anime-Sinn. Blender nur zum Umwandeln und Vorbereiten. |

## Was Jonathan tun muss

### 1. Die Hauptfigur in VRoid Studio bauen (ca. 30–60 Minuten)

1. **VRoid Studio** kostenlos installieren: vroid.com/en/studio oder über Steam („VRoid Studio“). Läuft auf Windows und Mac.
2. **Neue Figur erstellen** und im Editor einstellen (Schieberegler wie in einem Spiel-Editor). Vorschlag für den Schwertkämpfer:
   - Haare: silberweiß, stachelig
   - Augen: hellblau bis türkis, Blick ernst
   - Kleidung: langer dunkler Mantel, dunkle Hose, Stiefel
3. **Exportieren:** Export-Menü öffnen (oben rechts, Symbol „Teilen/Exportieren“) → „Als VRM exportieren“, **VRM 1.0** wählen (0.0 geht auch). Bei den Angaben zur Figur:
   - Autor: dein Kanalname
   - Kommerzielle Nutzung: **erlaubt** (es ist deine eigene Figur)
   - Gewaltdarstellung: **erlaubt** (sonst passt die Lizenz nicht zu Kampfszenen)
4. **Datei schicken:** einfach hier in den Chat hängen oder auf GitHub hochladen: Repository → Branch `taeglich` → Ordner `block/modelle/` → „Add file → Upload files“. Name z. B. `held.vrm`.

Fremde Figuren aus VRoid Hub nur, wenn dort **kommerzielle Nutzung erlaubt** und **Gewaltdarstellung erlaubt** steht. Den Riesen-Dämon kann VRoid nicht bauen (nur menschenähnliche Figuren), der bleibt in unserer Engine gebaut.

### 2. Bewegungen von Mixamo holen (ca. 20 Minuten)

1. **mixamo.com** öffnen und mit einem (kostenlosen) Adobe-Konto anmelden.
2. Oben **„Animations“** wählen, Bewegung suchen, rechts auf **„Download“** klicken, mit genau diesen Einstellungen:
   - Format: **FBX Binary (.fbx)**
   - Skin: **Without Skin**
   - Frames per Second: **30**
   - Keyframe Reduction: **none**
   - Bei Lauf-Bewegungen „In Place“ anhaken, falls angeboten.
3. **Für einen Schwertkampf** (Suchbegriffe englisch; Mixamo hat dafür ganze Pakete, z. B. „Great Sword Pack“, „Sword And Shield Pack“):
   - Schwert ziehen: `great sword draw` oder `draw sword`
   - Angriffe: `great sword slash`, `great sword jump attack`, `sword spin attack`
   - Abwehr und Ausweichen: `sword block`, `dodge`
   - Getroffen werden: `hit reaction`, `knocked down`, `getting up`
   - Knien und Aufstehen: `kneeling`, `stand up`
   - Rennen: `sprint` oder `great sword run`
   - Schwert wegstecken: `sheath sword`
4. **Dateien schicken** wie oben, in den Ordner `block/bewegungen/`. Die Namen sind egal, einfache Namen helfen (`ziehen.fbx`, `hieb1.fbx` …).

Mehr ist nicht nötig. Sobald Figur und Bewegungen da sind, baue ich daraus den Test-Kampf.

### 3. Optional

- **Eigener Rechner mit guter Grafikkarte:** In der Claude-App „Remote Control“ einschalten (Einstellungen → Claude Code → Remote Control) und Blender installieren (blender.org). Dann rendere ich Blender-Szenen dort, oft 10- bis 50-mal schneller.
- **Blender MCP:** nur wenn ich Blender mit Oberfläche auf deinem Rechner steuern soll. In der Cloud nicht nötig.
- **Freie Kampf-Pakete von Rokoko oder MoCap Online:** erst die Lizenz prüfen. Sie haben andere Knochennamen als Mixamo und müssen erst umgewandelt werden (geht mit Blender).
- **KI-Video über vidIQ (Kling, Veo, Seedance):** nichts zu installieren. Ich frage vorher kostenlos den Preis ab, Credits gebe ich nur mit deinem OK aus.

### Nicht verwenden

- **Hunyuan3D** (Tencent): Die Lizenz gilt nicht in der EU.
- **Bandai-Namco-Bewegungen:** nur nicht-kommerziell erlaubt.
- **TRELLIS.2** (Bild → 3D-Modell): braucht eine große NVIDIA-Grafikkarte. Ein Teil steht unter einer NVIDIA-Lizenz, die vorher geprüft werden muss.

## Für Claude: so wird damit gebaut

```js
const VR = await import("../vrm.js"), PH = await import("../polyhaven.js"), AL = await import("../animelook.js");
AL.animeLook(Wt); AL.toon(kulisse);                                   // sauberer Anime-Look (einmal oben)
const held = await VR.ladeVRM("../modelle/held.vrm"); Wt.scene.add(held.scene);
held.scene.scale.setScalar(4.4 / VR.groesse(held));                  // auf Zielgröße bringen (VRoid: ~1,6 m)
const hieb = await VR.ladeMixamo("../bewegungen/hieb1.fbx", held);
const licht = await PH.ladeHDRI(Wt.renderer, "../assets/polyhaven/hdri/moonless_golf_1k.hdr");
sh(4.0, (t) => {
  Wt.scene.environment = licht.umgebung;
  VR.spiele(held, [[hieb, t - 2.6]], { stufen: 12 });                 // Bewegung zur Zeit t, im Anime-Takt (12 Bilder/s)
  VR.drehe(held, "head", [0, 0.2, 0]);                               // Feinschliff über der Bewegung
  VR.gesicht(held, { angry: 0.7, blink: VR.blinzeln(t) }); VR.blick(held, CAM.position);
  VR.bild(held, t);                                                  // immer zuletzt: Skelett, Gesicht, Haarphysik
  schwert.position.copy(VR.knochenPos(held, "rightHand"));          // Schwert an die Hand
});
```

- **Render-Workflow lädt nur bestimmte Ordner:** den Ordner der Folge, alle Dateien direkt in `block/` und `block/modelle`, `block/bewegungen`, `block/assets`, `block/hintergruende`, `block/bibliothek-2d`. Gemeinsame Szenen-Teile deshalb direkt nach `block/` legen (wie `vrm_probe.js`), nie aus einem fremden Folgen-Ordner importieren.
- Haare und Kleidung schwingen (Spring Bones). `V.bild` rechnet sie Bild für Bild nach. Springt die Zeit (Schnitt, neues Render-Stück), wird 1 s vorgerechnet, damit nichts in der Luft hängt.
- Mehrere Bewegungen mischen: `VR.spiele(held, [[lauf, t, 0.6, true], [hieb, t - 3, 0.4]])` (Gewichte, Schleife).
- Haltung ohne Mixamo: `VR.haltung(held, { rightUpperArm: [0, 0, 1.2], … })`. Winkel beziehen sich auf die T-Pose, Knochennamen nach VRM 1.0.
- Poly Haven: `python3 block/polyhaven.py suche hdris night` → `hdri <id> 1k`, `textur <id> 1k`, `modell <id> 1k`. 1k reicht meist, über 2k nicht ins Repo.
- Eigene Testbewegungen mit Blender: `block/blender/mixamo_testbewegung.py` als Vorlage. Beim FBX-Export nie vereinfachen (`bake_anim_simplify_factor=0`).
