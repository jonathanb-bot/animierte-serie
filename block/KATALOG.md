# Bibliothek Blockstadt – was es schon gibt (vor jeder neuen Folge lesen)

**Vorschaubilder aller Elemente:** Server starten (`python3 -m http.server 8767 --directory block`), dann `node block/katalog_bilder.cjs alle` → `block/katalog/<name>.jpg` und `block/katalog/uebersicht.jpg`. Das Fotostudio (`katalog.html` und `katalog.js`) zeigt jedes Element im echten Serien-Look. Vorbild-Videos vergleicht der Skill `bibliothek` (`.claude/skills/bibliothek/`); die Berichte liegen in `block/vergleiche/`.

Ziel (Jonathan 23.11.): Jede Folge setzt sich aus fertigen, geprüften Teilen zusammen. Das spart Arbeit, und die Qualität bleibt mindestens gleich.

- **Neue Teile gehören in die Bibliothek**, nicht in die Folge, und kommen in diese Liste.
- **Koordinaten:** Platz-Mitte (0, 0). Die Straßen liegen bei x bzw. z = 24 + 48·k. Ein Block ist 36 m groß, eine Straße 12 m breit. Der Platz reicht über |x|, |z| < 66.

## Welt (`welt.js`)

| Name | Was | Steuerung |
|---|---|---|
| Stadt | 15×15 Blöcke, Hochhäuser mit Fenster-Shader. Fenster leuchten nachts, in der Ferne geglättet | `U.uAus` (Stromausfall-Welle vom Kraftwerk), `U.uAn` (Strom zurück), `U.uTag` (Tag 0/1), `U.uGold` (goldenes Laternenlicht) |
| `LOTS` | Liste aller Häuser {x, z, w, d, h} | hohes Haus finden: `LOTS.filter(...).sort(...)` |
| Himmel, Mond, Sterne | Nacht mit Stadtschein, Tag, Gold | über dieselben Uniforms |
| Boden | Straßen, Zebrastreifen, Gehwege, Platz-Pflaster, Lichtpfützen der Laternen | automatisch |
| Straßenlaternen | Instanzen an allen Kreuzungen | `lampenAktualisieren(t)` (folgt dem Strom) |
| Autos | 420 Instanzen, 1,7× groß, fahren | `autosSetzen(t, stopp, aus, weg)`: weg(v) blendet Autos in einem Bereich aus |
| Kraftwerk `KW` | Kühltürme, Halle, Schlot, Trafo-Hof, Flutlichter, Strommasten | `KW.fensterMat`, `KW.flut`, `KW.licht` |
| Licht | `hemi`, `mondLicht`, `key`, `rim` | `licht()` aus `folge.js` setzt Key/Rim passend zur Kamera |
| `kegel(farbe, stärke, länge, radius)` | sichtbarer Lichtkegel | `.userData.richte(von, nach)` |
| `suchkegel[0..3]` | Suchscheinwerfer in den Himmel | sichtbar setzen und richten |
| `grade` | Farbe, Vignette, Blitz | `uFlash`, `uWarm`, `uVig` |
| **Bilderbuch-Tag** (24.11.) | kräftig blauer Himmel mit weichen Wolken, pastellbunte Hochhäuser, hellblauer Dunst | zusätzlich zu `U.uTag.value = 1` auch `U.uWolken.value = 1` (wird pro Bild auf 0 zurückgesetzt; ohne bleibt der alte Taglook) |

## Figuren (`figuren.js`)

`figur({haut, hemd, hose, haare, frisur, helm, weste, muetze, abzeichen, brille, kapuze, schal, skala, schuhe})`
- Frisuren: kurz, zopf, dutt, strubbel, glatze.
- Neu (23.11.): `jacke` (offene Jacke über dem Hemd, z. B. Lehrer), `brust` (Zeichen oder Emoji auf der Brust, `brustFarbe`).
- Neu (23.11.): **Gesicht auf der runden Kopfform**: Augen, Mund, Brauen und Wangen liegen direkt auf dem gerundeten Kopf, ohne eckige Gesichtsfläche (Standard; alte Darstellung mit `flachesGesicht: true`). Prüfbilder: `gesicht-seite`, `gesicht-schraeg`.
- Neu (24.11.): **`baby: true`** (großer Kopf; mit `skala: 0.45`).
- Neu (24.11.): **`zylinder`** (Zylinderhut, `zylinderBand`), **`goldkette`** (für reiche Figuren).
- Neu (24.11.): **`kragen`** (breiter Halskragen mit Goldpunkten; `true` oder Farbe), **`krone`** (goldene Krone mit Steinen).
- Neu (24.11.): **`propeller`** (Propellermütze; `true` oder 4 Farben; drehen mit `f.userData.propeller.rotation.y = t * 12`), **`sonnenbrille`**, **`muster: {hemd, hose}`** mit `streifen`, `karo` oder `punkte` (z. B. Schlafanzug).
- Neu (23.11.): **`struktur: true`** gibt Kleidung ein Strickmuster und Haaren Strähnen. Für alle neuen Folgen benutzen; ohne die Option bleibt das alte glatte Aussehen (Folge 1).

`pose(f, {lauf, renn, phase, sitz, liegen, armL, armR, armLz, armRz, kopfNeig, kopfDreh, ges, huepf, atmen, neig})`
- Gesichter: froh, lachen, reden, schreien, angst, idee, ernst, schlaf, **staunen** (O-Mund, hohe Brauen), **traurig**, **weinen** (Tränen), **schwitzen** (Schweißtropfen, Zickzack-Mund), **kneifen** (>_<), **muede** (halb geschlossene Augen, Augenringe).
- `mund(t)` gibt abwechselnd reden und froh zurück.
- `handPos(f, rechts, y, z)` und `kopfPos(f)`.

Feste Personen aus Folge 1 (gleich lassen, Werte in `folge-01/szene.html`):

| Person | Aussehen |
|---|---|
| ich | gelb-orangener Kapuzenpulli, strubbelig, skala 0.78 |
| Papa | Warnweste, gelber Helm, skala 1.1 |
| Oma | Dutt, Brille, Schal |
| Polizist | dunkelblau, Mütze, Abzeichen |
| 3 Leute | rot (Zopf), grün, lila |

## Wesen und Effekte (`wesen.js`)

| Name | Was | Steuerung |
|---|---|---|
| Schatten (60 Stück) | schwarze Würfel-Wolke, Ranken, weiße Augen, lila Rand | `schatten(i, x, z, ry, {g, kriech, aufl, augen, y})` und `ring(n, r0, r1, t, {...})` aus `folge.js`. `aufl` 0…1 heißt: zerfällt golden |
| Himmelslaternen (4200) | leuchtende Papierlaternen | `laternenAnlegen([...{x, y, z, t0, v, wx, wz, ph, s, sichtbarAb, hand}])` |
| Funken | Explosion oder Trafo | `funkenAnlegen(ursprung, t0, n, kraft)` |
| Goldstaub | beim Zerfallen | `staubAnlegen(x, y, z, t0, n, r)` |

## Requisiten und Kulissen (`requisiten.js`)

| Name | Was / Ort | Steuerung |
|---|---|---|
| Polizei | 10 Autos mit Blaulicht und Scheinwerferkegeln | `polizeiSetzen(t, an, sichtbar, radius, kameraPos)`. Kreis um den Platz, Blaulicht-Punktlicht am nächsten Auto |
| Notlampen | 8 Stative mit Akku-Anzeige | `notlampenSetzen(stärke \| (i) => 0/1, sichtbar, radius)`, `akkuZeichnen("9:58", anteil)` |
| Platz | Obelisk-Denkmal mit Sockel (Papa kann oben stehen: y 2.8), 16 Bäume im Ring r = 52 | – |
| Gasse | Ziegelwände, Feuertreppen, Container, Müllsäcke, Türlampe; Eingang an der Straße x = −72, z ≈ 96 | `GASSE.lampe`/`lampeAn`/`lampeAus`, `GASSE.licht` |
| `muell` | Mülleimer, kann verschwinden | – |
| Laden „LATERNEN“ | Omas Laden; Front bei x ≈ 79, z ≈ −30, schaut zum Platz | `LADEN.schild` |
| Lager (Innenraum) | Regale, Kartons, hängende Laternen; liegt bei (1400, 0, −600) | – |
| Schlafzimmer | liegt bei (700, 24, 700), gedreht π/4. Bett, Nachttisch, Lampe, Wecker, Fenster zur Stadt, Poster, Regal | `ZIMMER.schirm`/`schirmAn`/`schirmAus`, `ZIMMER.licht`, `weckerZeichnen("02:00", an)`. Lokale Koordinaten mit `V(...).applyMatrix4(zimmer.matrixWorld)` umrechnen |
| Menge (150 Personen) | billige Instanzen auf dem Platz, Arme oben/unten | `Z_.menge = {armeHoch, huepf, licht, dz}` in `folge.js`. Wer im Weg steht, bleibt automatisch die ganze Einstellung weg. Hand: `mengeHand(p, hoch)` |
| Konfetti | – | `konfettiSetzen(t, an)` |
| Taschenlampe + Kegel, Megafon, Kisten | Handrequisiten | an `handPos` setzen |
| `freiraeumen(x0, x1, z0, z1)` | Häuser entfernen (Platz für eigene Kulissen) | – |

## Objekte (`objekte.js`, neu 23.11.)

Jede Funktion baut ein Objekt (`THREE.Group`, noch nicht in der Szene): `const b = O.baum({art: "rund"}); b.position.set(x, 0, z); scene.add(b);`. Alles mit festem Zufall, also flackerfrei. Neue Objekte in `ALLE` eintragen, dann erscheinen sie automatisch im Fotostudio.

| Gruppe | Objekte (wichtigste Optionen) |
|---|---|
| Natur | `baum({art: rund/nadel/kegel/busch, groesse, krone, saat})`, `blumenkuebel`, `hecke({laenge})` |
| Straße | `bank`, `laterne({hoehe, an})`, `ampel({phase: rot/gelb/gruen})`, `hydrant`, `muelltonne`, `briefkasten`, `schild({text, farbe, form})`, `zaun({laenge})`, `brunnen` (`userData.strahl`), `laden({name, wand, markise, breite})`, `haltestelle` |
| Fahrzeuge | `fahrrad`, `bus({farbe, text})` |
| Tiere | `hund`, `katze`, `vogel` (`userData.schwanz` bzw. `fluegelL/R` zum Bewegen) |
| Riesen-Wesen | `riesenTier({fell, bauch, groesse, dichte})`: flauschiger Riese mit hängendem Fell, etwa 18 m hoch; `userData.augen` zum Blinzeln. Eigenes Wesen, kein Mammut |
| Möbel und Kram | `tisch`, `stuhl`, `sofa`, `stehlampe`, `regal`, `geschenk`, `fernseher` (`userData.schirm`), `lichterkette({laenge, n, durchhang})` |
| Wüste und Tempel (24.11.) | `lehmhaus({farbe, band})`, `wimpelkette({laenge, durchhang})`, `fackel({hoehe})` (`userData.flamme` sanft wiegen, nie flackern), `krug`, `palme({hoehe})`, `pyramide({groesse})`, `glocke`, `thron`, `krone`, `sockel`, `steinwaechter({ohren})` |
| Riesen-Wächter (24.11.) | `riesenWaechter({stein, gold, augen, groesse})`: schlankes Steinwesen, etwa 22 m groß, mit Goldbändern, Kopfkamm, leuchtenden Augen und Stab (`userData.kopf`). Eigenes Wesen, keine Gottheit |
| Reich, arm, Himmel (24.11.) | `wolke({groesse})` (3D-Wolke aus Kugeln), `himmelshaus({hoehe})` (Glasturm mit Villa, Pool und Palmen oben, `userData.oben`), `bretterbude`, `muellberg`, `leiter` (eine Sprosse fehlt), `pool`, `glasaufzug` (`userData.kabine`), `absperrung` (rote Kordel), `goldvilla` (Diamantfenster, Kuppel), `goldschluessel`, `tellerhaus` (Turmspitze im All) |
| Schule, Sport, Krankenhaus (24.11.) | `spind({farbe, n})` (Reihe), `tribuene({breite, reihen})`, `krankenwagen`, `krankenbett`, `herzmonitor` (`userData.zeichne(t)` lässt die Herzlinie laufen), `babybett` |
| Freizeit und Feiern (24.11.) | `achterbahn({laenge, hoehe})` (Wagen fahren: `userData.setze(u)` mit u 0…1), `torte({text, stufen})` (`userData.schrift(text)`), `kinderwagen` |
| Frühstück (24.11., Folge 2) | `broetchen({teller, farbe})` (Brötchen auf Teller; `userData.broetchen` einzeln ausblenden) |
| Glück und Pech (24.11.) | `gluehbirnenladen({name, wand})` (Lotto, Kino, Spielhalle mit Glühbirnen-Rahmen), `limousine`, `liegestuhl` |
| Kleinstadt (23.11. abends) | `reihenhaus({wand, stock, breite, tiefe, laden, markise, tuer, dach: flach/giebel})` (Fassade als Textur, sehr wenige Meshes), `glasturm({breite, hoehe, farbe})` |
| Gebäude und Autos (24.11.) | `haus({wand, dach, tuer, breite, tiefe, stock, licht})` (Einfamilienhaus mit Satteldach), `schule({name, banner})` (Backstein, Säulen-Eingang, Schild), `sportwagen({farbe})`; `laterne({punktlicht: false})` ohne eigene Lichtquelle für viele Laternen |

Fertige Kulissen (`alltag.js`, 24.11.):
- **`BUNTDORF`** bei (0, 0, 2800), neu 23.11. abends (Jonathan: „ein Dorf mit bunten Häusern wie in den Vorbild-Videos“): Hauptstraße entlang z mit gelber Mittellinie, beidseitig pastellbunte Reihenhäuser (`O.reihenhaus`, 2–4 Stockwerke, Läden mit Markisen, Balkone), Querstraße bei z = 0, Dorfplatz mit Brunnen, Bäumen und Bänken (`BUNTDORF.platz`, Menge dort mit `Z_.menge = {…, dx: platz.x, dz: platz.z}`), geparkte Autos, Laternen, Bushaltestelle, Skyline aus Pastell-Glastürmen (`O.glasturm`). `BUNTDORF.pos(x, y, z)`. Tag: `uTag = 1` + `uWolken = 1`, Abend zusätzlich `uAbend = 1`. Probe: `probe-dorf/szene.js`. Der Himmel folgt seit 23.11. der Kamera (`folge.js`), deshalb ist er auch in weit entfernten Kulissen nicht mehr schwarz.
- **`VORSTADT`** bei (−1400, 0, 1800): Straße mit Einfamilienhäusern, Vorgärten, Zäunen, Bäumen, Briefkästen, Laternen und Bushaltestelle. `VORSTADT.nacht(true)` macht Licht in den Fenstern; `VORSTADT.pos(x, y, z)` gibt lokale Koordinaten (Straße entlang z, Häuser bei x ±23).
- **`AULA`** bei (1400, 0, 1800): Halle mit Bühne, Pult, Banner (`schreibe(AULA.banner, [...])`), Uhr (`AULA.uhr`), 600 Sitzen und sitzenden Kindern. `AULA.kinder(anteil, huepf, t)`: 1 = voll, 0 = leer; `raumlicht(AULA, 30)`.
- **Geld:** `geldSetzen(t, an, {x, y, z, t0, kraft, n})` lässt Geldscheine hochfliegen und herabflattern. Zähler im Bild über das Gerüst: `Z_.zaehler = {wert, farbe: "gruen"|"rot"}`, `Z_.plus = {text: "+5 €", t0}`, Helfer `B.zaehlen(t, t0, t1, von, bis)` und `B.euro(n)`. Der Zähler steht oben mittig, nie oben links.
- **Kinderzimmer:** `ZIMMER.lichterkette.visible = true` (Lichterketten unter der Decke).
- **`WUESTE`** bei (−1800, 0, −1000): Gasse mit Lehmhäusern, Wimpelketten, Fackeln, Krügen, Palmen, Glockenturm (`WUESTE.glocke`) und Pyramiden. Pro Bild `WUESTE.flammen(t)`.
- **`THRONSAAL`** bei (1800, 0, −1400): Säulenhalle mit goldenem Licht (`raumlicht(THRONSAAL, 70)`), leuchtenden Wandzeichen (`wandLicht(0…1)`), Reihen knieender Steinwächter (`THRONSAAL.waechter`), Thron, Krone auf Sockel (`THRONSAAL.krone`), Banner und Fackeln (`flammen(t)`).
- **`HIMMELSSTADT`** bei (0, 0, −2000): Armenviertel am Boden (Bretterbuden, Müllberge, Leiter zum hohen Gehweg), ringsum Glastürme mit Villen bis über die Wolken, 3D-Wolkendecke (y ≈ 100–170). Am besten mit Bilderbuch-Tag (`uTag` und `uWolken`).
- **`WELTALL`** bei (2000, 0, 600): Sternenkugel, Erde unten, Mond, drei Turmspitzen mit Teller-Häusern. `WELTALL.an(true)` schaltet das Sonnenlicht dort an.
- **`SCHULFLUR`** bei (−600, 0, 1800): langer Gang mit grünen Spinden links und rechts, Tür am Ende.
- **`TURNHALLE`** bei (600, 0, −1800): Hallenboden mit Linien und Mittelkreis, Tribüne, Basketballkörbe.
- **`KRANKENHAUS`** bei (−600, 0, −1800): Zimmer mit Bett (`KRANKENHAUS.bett`), Herzmonitor (`KRANKENHAUS.monitor`), Fenster mit Vorhang, Wartestühle.
- **Zahl/Text über dem Kopf:** `kopfzahl(figurOderPosition, "12.000", {farbe, groesse})` pro Bild aufrufen. Sie schaut immer zur Kamera und wird pro Bild zurückgesetzt. Für die ganze Menge: `B.mengeZahlen((i) => "1")`.
- **Wisch-Übergang:** `Wt.grade.uniforms.uWisch.value = B.wisch(t, schnittZeit)` verwischt das Bild kurz waagerecht am Schnitt, ohne Wackeln.
- **Gewitterhimmel:** mit Bilderbuch-Tag zusätzlich `U.uGewitter.value = 0…1`. Dunkle Wolken ziehen auf, der Himmel wird grau.
- **Wetter-Effekte:** `regenwolke(t, an, {x, y, z, breite})` (eigene Regenwolke über einer Figur, mit Tropfen und Pfütze), `blitz(an, von, nach)` (Zickzack-Blitz, ohne Bildschirmblitz), `rauch(t, an, {x, y, z, t0, staerke})` (aufsteigender Rauch, z. B. aus einem Motor).
- **Abendrot:** mit Bilderbuch-Tag zusätzlich `U.uAbend.value = 1` (orange-violetter Himmel, rosa Wolken).
- `schreibe()` verkleinert lange Texte automatisch, damit sie in die Fläche passen.

Fertige Straßenzüge (`alltag.js`): **`einkaufsstrasse({x: 24, z0: 70, z1: 330})`** setzt an alle Häuser einer Nord-Süd-Straße Ladenfronten mit Markisen (Bäckerei, Eis, Blumen …) und Gehweg-Deko (Bäume, Bänke, Hydranten, Briefkästen). Die Straße ist zuerst unsichtbar, `.visible = true` pro Einstellung setzen.

## Alltag, Bildschirme, Text in der Welt (`alltag.js`, neu 23.11.)

Aus dem Vorbild-Video übernommen (nur die Mittel, nie Inhalte). Beispiel für alles: `probe-alltag/szene.js`.

| Name | Was | Steuerung |
|---|---|---|
| `handy` + `HANDY` | Handy mit **echtem Bildschirm**. Er zeigt eine zweite Kamera (`HANDY.cam`) irgendwo in der Welt, im selben Look wie das Hauptbild | `handyHalten(f, Fg.handPos, Fg.kopfPos, {rechts, zu})`, `handyBlick(pos, ziel, fov)` |
| Seite statt Welt | Shop, Nachricht, Fehlermeldung, Preis … auf dem Handy | `handySeite((x, w, h) => {…}, "schlüssel")`, zurück: `handyWelt()` |
| **Flug ins Handy** | Kamera fliegt in den Bildschirm. Danach `kamera.imHandy()`, damit der Schnitt unsichtbar ist. Hand, Arm und Kopf davor verschwinden von selbst | `kamera.insHandy(q, startPos, fov)`; Handy dafür **zur Kamera drehen** (`zu: startPos`) |
| `videowand` | Großbildschirm 9×16 m (Platz, Hauswand), zeigt dasselbe wie das Handy | `.visible`, `.position`, `.rotation.y`, `.scale` |
| Fernseher | in Omas Stube, zeigt das Handy-Bild | `fernseherAn()` / `fernseherAus()` |
| `leinwand(w, h, {leuchtet})` | Text oder Zeichnung in der Welt (Schild, Plakat, Zettel, Bildschirm) | `schreibe(m, ["ZEILE"], {bg, fg, font, anteil, kreide})`: mit `anteil` 0…1 wird der Text Buchstabe für Buchstabe geschrieben |
| `KLASSE` | Klassenzimmer bei (−1400, 0, 600): Tafel (`KLASSE.tafel`), Lehrerpult mit Apfel, 3×3 Tische (`KLASSE.plaetze`), Uhr, Fenster | Kamera innen, Rückwand bei lokal z = −7 |
| `KUECHE` | Küche bei (−1400, 0, −600): Tisch mit Müslischale (`KUECHE.schale`), Saft, Stühle, Kühlschrank, Theke | Tisch bei lokal (0, 0, 0.5) |
| `STUBE` | Omas Wohnzimmer bei (1400, 0, 600): Sofa (Oma sitzt: `sitz: 1`, y −0.05), Sessel, Couchtisch mit Tee und Kuchen, Stehlampe, Bücherregal, Bilder, Fernseher | – |
| `raumlicht(R)` | ein Licht für den Raum, in dem gerade gefilmt wird | pro Einstellung aufrufen, Lichtstärke dazu `licht(0.6, …)` |
| `regenbogen`, `ballonsSetzen(t, an, {x, z, t0})` | Feier-Effekte | – |

## Horrorfiguren (`horror.js`, 24.11., Issue #43)

52 fertige Skins bekannter Horrorfiguren (The Nun, Siren Head, Slender Man, Michael Myers, Pennywise, Huggy Wuggy, FNAF …): `horror("id")`. Liste mit ids und Merkmalen: `vorlagen/horrorfiguren.md`. Menschliche Figuren sind Fg-Figuren (Fg.pose wirkt), dazu `userData.waffe`, Slender Man `userData.tentakel`, Siren Head `userData.sirenen`.

## Horror-Kulissen (`horrorwelt.js`, 24.11., Issue #43)

- **`SCHATTENTAL`** bei (−2400, 0, −2400): Dorfstraße bei Nacht mit dunklen Häusern (`haeuser`), Laternen (`laternen`), Kapelle mit zugemauertem Glockenturm (`kapelle`, `glocke` schwingen über `.rotation.z`), Friedhof, toter Wald, roter Mond, Nebel, viel stilisiertes Blut (Lachen, Spuren, Handabdrücke, „HILFE“, „13“). `SCHATTENTAL.pos(x, y, z)`, `SCHATTENTAL.licht` (rötliches Punktlicht).
- **`KAPELLE`** bei (−2400, 0, −3000): Innenraum mit Bänken, Altar, Kerzen, Kreuz mit Blutspritzer, Glockenseil (`seil`), „LÄUTE“ in Blut. `KAPELLE.licht`.
- **`WALDWEG`** bei (−2900, 0, −2400): Pfad durch toten Wald mit Blutspur, roter Mond, Nebel.
- **`blut(art, groesse, saat)`**: Decal `spritzer`, `lache`, `hand`, `tropfen`, `spur`, `schrift:TEXT` (Wand: XY-Ebene, Boden: `rotation.x = −π/2`). **`nacht()`**: Horror-Licht pro Bild.
- Vorschau: `node katalog_bilder.cjs kulisse-schattental-strasse,kulisse-schattental-kapelle,kulisse-schattental-friedhof,kulisse-kapelle-innen,kulisse-waldweg`.

## Marken-Logos (`logos.js`, 24.11., Issue #42)

`LOGO.nasa(x, w, h)`, `LOGO.lieferando(x, w, h, {hintergrund, schrift})` zeichnen das Logo in einen Canvas (z. B. `leinwand.userData.zeichne`, `handySeite`). `logoTextur(name)` und `logoAufkleber(name, breite, hoehe)` für Raketen, Boxen, Schilder. Neue Marken hier ergänzen, möglichst detailgetreu.

Neue Objekte (25.11., Folge 3): `werkstattwagen({farbe, text, groesse})` (Papas oranger Kraftwerks-Wagen mit Rundumleuchte `userData.leuchte` und Schriftzug an den Seiten), `schranke({laenge, text})` (Schranke mit Pförtnerhäuschen; öffnen über `userData.arm.rotation.z` 0 … 1.4, Lampe `userData.lampe`).

Neue Objekte (24.11. abends): `rakete({hoehe, farbe, akzent})` (`userData.flamme`), `startrampe`, `grill` (`userData.feuer`, `deckel`), `trampolin` (`userData.matte`), `roller({farbe, box})`, `flugzeug`, `koffer`, `sternglas({n, brett, etikett, sprung})` (`userData.setze(n)`, `oben()`), `stern`, `besen`; Figuren-Option `schuhLoch`.

## Gerüst (`folge.js`) – nie neu schreiben

| Name | Was |
|---|---|
| `laden()` | Zeitplan `F.Z`, `F.E`, `F.wz(wort, zeile)`, `F.leer(i)`, `F.DAUER` |
| `sh(bis, (t, q) => {...})` | Einstellung bis Zeit `bis`; q läuft von 0 bis 1 |
| `blick(pos, ziel)` | Kamera ohne Wackeln |
| `licht(stärke, farbe, rimStärke, rimFarbe)` | Licht passend zur Kamera |
| Kamerafahrten | `kamera.luft(...)`, `kamera.fahrt(...)`, `kamera.vorFigur(q, f, ...)`, `kamera.bodennah(...)`, `kamera.insHandy(q, von)`, `kamera.imHandy()` |
| `Z_.mengeZahl = {text: (i) => "3", farbe}` | Zahl über jedem sichtbaren Kopf der Menge (ausgeblendete Leute ohne Zahl) |
| `start({grund, frage: {zeile, text, karten: [[B, Emoji, Text, Stichwort]]}, haltePos, nach})` | Grundzustand, Untertitel, Mitmach-Karten, Nahebene gegen Flackern, Menge ohne Aufploppen |

**Rendern:** `./rendern.sh <ordner> [plan] [frames]` (3 Teile parallel), `WEITER=1` setzt nach Abbruch fort.

**Liegen:** `pose(f, {liegen: 1})` legt die Figur von den Füßen aus nach hinten (lokal −z), Gesicht nach oben. Die Position sind also die Füße. Beispiele: Sofa und Liegestuhl in `vorrat-02/szene.js`.

## Ton (`tonbib.py`)

`Ton(plan).musik([Stimmung je Zeile])`
- Stimmungen: staunen, geheimnis, spannung, grusel, action, aufbau, triumph, froh, traurig, stille.

Geräusche:
- `boom`, `zisch`, `klick`, `piep`, `sirene`, `knurren`, `brumm`, `sweep`, `rausch`;
- `glitzer(t0, d)`, `jubel(t0, d)`, `voegel(t0, d)`, `schritte(t0, d)`, `uhr(t0, d)`;
- `kartenToene(zeile_frage, stichwörter)`.

**Seit 29.11. (#48):** Das Bett wird mit `bett_vorbereiten` aufbereitet (Stereo, Pegel über 0,8 s geglättet, Schleifenpunkt mit größter Ähnlichkeit zum Anfang), `mischen()` schreibt dann eine Stereo-Mischung (Stimme mittig, unverändert) und duckt die Musik nur noch um −3 dB. Kodieren mit `kodieren.sh` (Filter gegen Flackern, seit 23.12. `filter.sh`: lässt schnelle Bewegung und vorbeifliegende Dinge in Ruhe, Test immer an Rohbildern).

**Seit 30.12. (#70):** ein Song hinter allen Videos („In this town – Spedup“, `musik/song.py`), leise. Danach `mischen()`: Die Musik liegt automatisch **rund 18 LU unter der Stimme** (vorher 12), die Geräusche behalten ihren Pegel. In Sprechpausen kommt die Musik bis zu 6 dB hoch, Geräusch-Spitzen bleiben unter der Stimme. Die Ausgabe nennt den Abstand. `musik_laut=` nur noch für Folge 1.

## Stimme

`stimme.py` (seit 23.11. abends, für alle neuen Folgen): `erzeugen(zeilen, ordner, gruppe=4)` mit Gemini „Puck“ und fröhlicher Storytime-Anweisung, bis zu 3 Versuche je Abschnitt, Auswahl nach Tonhöhe (200 Hz) und Sprachmelodie (Ziel > 17 Halbtöne, Vorbild ~20), kurze Pausen. Dann `zusammen(ordner, extra)` und `zusammen(ordner, extra, yt=True, ohne=[…])`. Liegt die volle Fassung unter 89 s, reicht sie auch für YouTube. Kommt ein Abschnitt zu tief, wird er **nicht** angehoben (Issue #41: Stimme nie bearbeiten), sondern höchstens neu angefragt. Das Kontingent liegt bei etwa 10 Anfragen pro Schlüssel und Tag; es gibt 5 Schlüssel.

Neu (26.11., Folge 4):
- **Schatten leuchten golden:** `schatten(i, x, z, ry, {…, gold: 0…1})` – glückliche Schatten glühen gold (Farbe > 1 → Leuchten im Shader), dazu am besten ein goldenes Punktlicht.
- **`O.kuehlschrank({farbe, voll})`**: Kühlschrank mit Tür, `userData.setze(0 zu … 1 offen)`, Innenlicht, Fächer (`userData.faecher`). In der `KUECHE` vorher `KUECHE.kuehl.forEach(m => m.visible = false)` und an lokal (4.6, 0, −4.3) stellen.
- **`O.helm({farbe})`**: Bauhelm zum In-der-Hand-Halten (umgedreht: `rotation.x = Math.PI`).
- **`werkstattwagen({kasten, schrift})`**: Kasten- und Schriftfarbe, z. B. schwarzer „SCHATTENFÄNGER“ mit neongrüner Schrift.
- **`Al.leuchtfassade(lot, {farbe, ab})`**: goldene Fenster auf allen Seiten eines Hauses aus `LOTS`, `userData.setze(0…1)` lässt sie nacheinander aufleuchten (ganzes Haus „wie eine Laterne“).
- Einzeln ausblendbar: `STUBE.kuchen`, `STUBE.teller`, `ZIMMER.weckerG` + `ZIMMER.anzeige`.
- Konfetti im Innenraum: `Rq.konfettiW.position.copy(Raum-Mitte); Rq.konfettiW.scale.set(0.42, 0.3, 0.42)` (im `grund` zurücksetzen).

Neu (28.11., Folge 5 „Akku“):
- **`Al.kopfakku(figurOderPosition, prozent, {laden, groesse, hoehe})`**: Akku-Symbol über dem Kopf (grün > 50 %, gelb > 20 %, rot, Prozentzahl innen, `laden: true` → gelber Blitz). Teilt den Sprite-Vorrat mit `kopfzahl`, wird pro Bild zurückgesetzt. Für die Menge: `Z_.mengeZahl = { akku: (i) => prozent, groesse }`.
- **`Al.akkuStrahl(t, an, von, nach, {staerke, tempo})`**: leuchtender Faden mit wandernden Lichtpunkten zwischen zwei Punkten (z. B. von Akku zu Akku), im `zuruecksetzen` automatisch aus.
- **`O.suppenteller({suppe, teller})`**: Teller mit Tomatensuppe und Löffel (Unterkante y = 0, in der `KUECHE` vorher `KUECHE.schale.visible = false`).
- **`LOGO.minecraft(x, w, h, {landschaft})`**: Titelbild mit Gras-/Erdblöcken und kantigem Stein-Schriftzug „MINECRAFT“ (z. B. als `leinwand({leuchtet: true})` vor `STUBE.tv`).
- Realismus (Issue #46): Erwachsene im Kinderzimmer nie auf die Bettkante setzen (zu groß, verdeckt alles) – `O.stuhl` neben das Kopfende (Zimmer-lokal x ≈ 1,7, Blick −x), Figur mit `sitz: 1` auf y −0,03.
- **Stimme Englisch (Fehler behoben 28.11.):** `stimme.py` gab Gemini auch bei `SPRACHE=en` die deutsche Hülle („Sprich den folgenden deutschen Text …“) → einzelne Abschnitte kamen auf Deutsch. Jetzt englische Hülle. Englische Spur immer per Spracherkennung prüfen (`language`-Erkennung). Liegen Zeilengrenzen daneben (Wörter abgeschnitten): `folge-05/grenzen_pausen.py <ordner>` legt sie an echte Sprechpausen; einzelne Abschnitte neu: `folge-05/neu_en_abschnitt.py A B`.

Neu (30.11., Folge 6 „Nein“):
- **`O.marktstand({name, markise, ware: "brot"|"eis"|null, breite})`**: Verkaufsstand mit Holztheke (Oberkante 2,3 m), Kasse mit grünem Display (`userData.kasse`), vier Pfosten, gestreiftem Dach (Unterkante 6,3 m, Erwachsene passen darunter) und Schild (`userData.schild`). `ware: "brot"` = Körbe mit Brötchen + Baguettes, `"eis"` = Glas-Vitrine mit 8 Eiswannen. Front nach +z, Verkäufer steht dahinter bei lokal z ≈ −1,6. Besser als Läden-Markisen im `BUNTDORF` (die hängen auf 2,8 m, dort darf niemand darunter stehen).
- **`O.eiswaffel({kugeln: [Farben], waffel})`**: Waffel mit 1–3 Kugeln, Spitze bei y = 0, etwa 0,9 m hoch. In die Hand: Position = `Fg.handPos(f, true)` + (0, −0,2, 0), Arm mit `armR: 1.3` heben; Kamera-Ziel zwischen Kopf und Hand legen (sonst ist die Waffel außerhalb des Hochformats).
- **`Z_.menge.ohne = (x, z, p) => true`** (Gerüst `folge.js`): blendet Leute der Menge an Weltpunkten aus, wo sie in Brunnen, Bäumen, Bänken oder Ständen stünden (Issue #49), und Leute direkt vor der Kamera. Beispiel mit allen Hindernissen des Dorfplatzes: `frei()` in `folge-06/szene.js`. Achtung: Der Brunnen auf dem Dorfplatz hat 8,2 m Radius, die Menge (r 3–20 m) braucht dort immer `ohne`.
- **Fernseher mit Live-Bild aus einer anderen Kulisse:** `Al.handyBlick(pos, ziel, 96)` + `Al.fernseherAn()` (der Fernseher schneidet aus dem Hochformat einen schmalen Streifen, deshalb fov ≈ 96). Dabei `Al.raumlicht` auf die gefilmte Kulisse setzen, sonst ist das Fernsehbild dunkel.
- `katalog_bilder.cjs` startet jetzt den eingebauten Server selbst (wie `mitten.cjs`). Objekte heißen dort `objekt-<name>`.

Neu (01.12., Folge 7 „Handy-Zentimeter“):
- **`Z_.menge.groesse`** (Gerüst `folge.js`, Standard 1): skaliert die ganze Menge, auch live pro Bild (z. B. `groesse: 1 - 0.5 * q` lässt alle schrumpfen). Zahlen/Akkus über den Köpfen wandern mit. Ältere Folgen bleiben pixelgleich.
- **`O.smartphone({farbe, schirmBild, schirm})`**: Handy 0,94 × 1,66 m (für Blockfiguren-Hände passend), leuchtender Bildschirm mit Canvas-Textur (`schirmBild(ctx, w, h)`, z. B. `LOGO.minecraft`), `userData.schirm` zum Wechseln der Seite. Platzierung in der Hand wie die Eiswaffel (`Fg.handPos`).
- **Figuren live schrumpfen/wachsen:** Muster `gr(f, k)` in `folge-07/szene.js` (`f.scale.setScalar(0.9 * skala * k)`), im `grund` alle wieder auf 1. Größen-Schild darüber mit `kopfzahl(f, "1,30 m", {hoehe})` – `hoehe` mit der Größe mitskalieren.
- Kleine Figuren auf den Schultern einer großen: Position pro Bild `f.localToWorld(V(±1.35, 3.95, 0))` (lokal, damit sie beim Gehen mitlaufen).

Neu (02.12., Folge 8 „Mitternacht“):
- **Geld liegt im Zimmer** (Muster `geldBoden` in `folge-08/szene.js`): InstancedMesh mit `Al.geldW.material`, flach (`rotateX(−π/2)`), als Kind von `Rq.zimmer`, jeder Schein 3,5 mm höher als der vorige (kein Z-Kampf → kein Flackern), Bett und Nachttisch ausgespart. `Al.geldSetzen` dazu nur kurz (fällt sonst durch den Zimmerboden, der auf Welt-y 24 liegt).
- **Große Uhr auf dem Platz:** `Al.videowand` + `Al.leinwand(9, 6, {leuchtet: true})` davor auf y 14 (die Videowand zeigt sonst nur das Handy-Weltbild, keine `handySeite`).
- **Auf dem Mond stehen:** `aufMond(x, z)` in `folge-08/szene.js` setzt Figuren/Rakete auf die Oberfläche der Mondkugel im `WELTALL` (Mitte lokal (−120, 110, −160), Radius 40).
- **Riesen-Objekte auf dem Nacht-Platz:** `O.hund` ×14 (längs zur x-Achse bei (0, 0, −34)) und `O.torte` ×5 bei (−30, 0, −34) stehen frei auf dem Pflaster. Achtung: bei (0, −96) steht ein Hochhaus (32×32) – Riesen nie dorthin. `Wt.LOTS` vorher prüfen.
- **Vorgarten freiräumen:** `Al.VORSTADT.g.children.filter(...)` nach Position, Kübel/Bäume pro Einstellung ausblenden (Pool im Vorgarten, Haus bei Vorstadt-z ≈ −20; vor dem Haus bei z ≈ 4 steht die Bushaltestelle).

Neu (03.12., Folge 9 „Gehalt“):
- **Rathaus:** `O.schule({name: "RATHAUS", banner})` im `BUNTDORF` bei (−72, 0.05, −28), Front zur Querstraße (+z). Schild über dem Eingang per `Al.leinwand(12, 3.2)` bei (−72, 9.6, −20.7) („VERKAUFT FÜR 1 €“, „GESETZ NR. 1“).
- **Baby mit Krone im Kinderwagen:** Figur mit `baby: true, krone: true, skala: 0.45`; `O.kinderwagen` ×1,35, Baby sitzt bei lokal (0, 2.25, −0.25) (Muster `babyImWagen` in `folge-09/szene.js`). Im Babybett (`O.babybett`, Kinderzimmer lokal (2.6, 0, −3.4)) sitzt es auf y 1,95, Blick zimmer-lokal +z. Zahl über dem Baby-Kopf mit `hoehe: 2.6` (großer Kopf verdeckt sonst die Zahl).
- **Kinder-Menge:** `Z_.menge = {…, groesse: 0.72}` – die normale Menge als Kinder.
- **Warteschlange aus der Menge:** `ohne: (x, z) => Math.abs(x - X) > 2.4 || z > Ende` auf der Buntdorf-Hauptstraße. Achtung: Leute auf der Linie Kamera → Ziel werden ausgeblendet – das Ziel nah vor die Kamera und seitlich neben die Schlange legen (Beispiel Zeile 8).
- **Nasenschilder:** `Al.leinwand(3.9, 1.5)` quer zur Fassade über dem Gehweg (Buntdorf x ±8,1, y 6,4), so liest man sie die Straße entlang (an der Fassade selbst sieht man sie nur streifend).
- **Achterbahn im Garten:** `O.achterbahn({laenge: 40, hoehe: 11})`, `rotation.y = π/2`, hinter dem Haus der rechten Vorstadt-Seite bei `VORSTADT.pos(50, 0.04, −24)` (dort ist nur Rasen).
- **Küche ist klein:** Kameras innen nur bis lokal |x|, |z| ≈ 4,5; für Gruppen mit Zahlen über den Köpfen besser draußen (Dorfplatz).

Neu (04.12., Folge 10 „Rückwärts“):
- **`O.einkaufswagen({griff, voll, saat})`**: Drahtkorb aus dünnen Metallstäben (eine zusammengefügte Geometrie, flackerfrei), roter Griff, Lenkrollen, bunte Waren (`voll`). Griff ca. 3,0 m hoch, vorne = +z, Griff bei lokal z −1,98. Mehrere Wagen als Zug: Abstand 3,3 m (× Skala), dann liegt der Griff des hinteren an der Spitze des vorderen (Muster `mamaZug` in `folge-10/szene.js`). Vorschau `objekt-einkaufswagen`.
- **`O.spruchband({text, breite, hoehe, farbe, schrift})`**: Banner zwischen zwei Masten über der Straße (Start/Ziel, Fest). Text beidseitig lesbar; über der Buntdorf-Hauptstraße `breite: 13.4` (Masten am Bordstein).
- **Läden an der Platz-Rückseite** (Buntdorf, Hausfronten bei z −24,2): `O.laden`/`O.gluehbirnenladen` mit `breite: 11.6` bei (20 | 32 | 44, 0.05, −23.3) → Tür bei x + 3,7. Davor ist freies Platz-Pflaster (Bänke bei z −14 beachten).
- **Rückwärts gehen** (Muster `rueck` in `folge-10/szene.js`): Figur schaut zur Startseite, bewegt sich zum Ziel, `phase` nimmt ab (Beine laufen rückwärts). Läufer-Feld aus 30 Fg-Figuren (`laeufer`, 3 Spalten × 10 Reihen, `beiseite` 0…1 = an die Fahrbahnränder, `um` = umdrehen).
- **Bus fährt rückwärts:** `O.bus` mit `rotation.y = π`, Bewegung +z (Heck voran). Flugzeuge mit dem Heck voran: entlang lokal −z verschieben.
- Achtung Buntdorf-Hauptstraße: geparkte Autos bei x ±4,4 (z −128, −96, −70, 52, 78, 104, 130) – stehen sie im Bild einer Menge auf der Fahrbahn, für die Folge ausblenden (Beispiel oben in `folge-10/szene.js`). Rechte Straßenseite ohne Bäume/Deko nur bei |z| < 30 (Platz-Öffnung).

## Zocken (06.12., Folge 11 „Zocken“)
- **`O.konsole({farbe, streifen, led})`**: Spielkonsole (weiß, schwarzer Mittelstreifen, blaues Leuchtband, USB-Buchsen vorne), 1,5 × 0,36 × 1,1 m, passt auf `O.lowboard`. `userData.port` = Buchse (für `O.kabel`), `userData.led`.
- **`O.controller({farbe, tasten, licht})`**: Gamepad mit Griffen, Steuerkreuz, 4 bunten Tasten, 2 Sticks, Leuchtleiste; Tasten oben (+y), Buchse vorne (`userData.port`). In beide Hände: Muster `controllerHalten` in `folge-11/szene.js` (Mitte der Hände, Skala `f.scale.x · 2,1`, Pose `armL/armR 1,15, armLz/armRz ±0,32`).
- **`O.kabel(punkte, {farbe, dicke, stecker})`** + **`O.kabelSetzen(k, punkte)`**: weiches Kabel (CatmullRom-Schlauch) durch Weltpunkte, `stecker: true` = loses Ende mit Stecker. `kabelSetzen` baut nur neu, wenn sich die Punkte ändern (kein Speicherleck, kein Flackern). Kabel immer über `y ≈ 0,07` auf den Boden legen.
- **`O.lowboard({farbe, breite})`**: TV-Möbel, Oberkante y 1,0; unter `STUBE.tv` bei Stube-lokal (6,15 | 1), `rotation.y = −π/2`.
- **`O.hoergeraet()`**: Hörgerät hinter dem Ohr mit Lade-LED; an `f.userData.kopfG` hängen, lokal (−0,66 | 0,66 | −0,12), Skala 2,2.
- **`LOGO.fortnite(x, w, h)`** (Schriftzug auf lila Sturmhimmel) und **`LOGO.fortniteSpiel(x, w, h, {banner, bannerFarbe, zahl, spieler})`** (Spielbild: Insel, Sturm, Figur, Anzeige; Banner „VERLOREN“/„#1 VICTORY ROYALE“, Countdown-Zahl) – für Fernseher (`leinwand` vor `STUBE.tv`), Tafel (`KLASSE.tafel.userData.zeichne`) und Riesenbildschirm.
- **Riesenbildschirm mit eigenem Bild:** `Al.HANDY.wandSchirm.material = leinwand(9, 16, {leuchtet: true}).material` (Hochformat wie die Videowand; eine Leinwand davor verschwindet im Rahmen).
- **Stube umstellen:** `STUBE.sofa` drehen (`rotation.y = π/2` → schaut zum Fernseher), Couchtisch als Gruppe bei Stube-lokal (0 | 0,3) finden und versetzen. Sitzen auf dem Sofa: Kind (skala 0,78) y 0,62, Papa (1,1) y 0,2.

## Gemüse (07.12., Folge 12 „Gemüse“)
- **`O.gemuese({art, saat})`**: `karotte` (≈ 1,0 m, liegt entlang x, Spitze +x, Rillen), `brokkoli` (≈ 0,8 m hoch), `gurke` (≈ 1,1 m, entlang x, Noppen), `tomate` (Ø 0,55 m, Kelchblätter), `rosenkohl` (Ø 0,34 m, Blattschichten). Unterkante y = 0 → auf Tischplatte (Küche: y 2,85) legen. Vorschau `objekt-gemuese-<art>`.
- **`O.schuessel({art, n, radius})`**: weiße Schüssel mit Gemüse-Haufen; `userData.stuecke` einzeln ausblenden = „aufessen“ (Muster `aufessen` in `folge-12/szene.js`). In der Küche mit Skala 0,55–0,62 benutzen, sonst zu groß für Kinderfiguren.
- **`O.tuete({text, farbe, offen})`**: Gummibärchen-Tüte mit Schweißnaht-Zacken und Bärchen-Druck, `offen: true` = Bärchen schauen oben raus. **`O.gummibaer({farbe})`** (≈ 0,2 m, glänzend), **`O.bonbon({farbe})`** (Glanzpapier, gedrehte Enden).
- **`O.marktstand({ware: "gemuese", sorten})`**: Holzkisten mit Karotten, Brokkoli, Tomaten, Gurken, Rosenkohl; `userData.kisten[art]` einzeln ausblenden → „ausverkauft“. Vorschau `objekt-marktstand-gemuese`.
- **Figuren-Option `bart`** (`true` = grau oder Farbe): Vollbart unter dem Mund mit Koteletten; Vorschau `figur-alt` (ich mit 51: grau, Brille, Bart, Kinderpulli, skala 1.0).
- **Achtung `kopfzahl`-Höhe:** `hoehe` unter ≈ 2 steckt die Zahl im Kopf/Haar (unsichtbar) – für sitzende Figuren `hoehe: 2.1`.
- **Aushang mit Kleingedrucktem:** `Al.leinwand(3.6, 4.6)` an der Rathaus-Front bei `BUNTDORF.pos(−64,5, 5,4, −20,55)` (über den Büschen), unterste Zeile mit 19-px-Schrift, davor eine leuchtende „Lupen“-Tafel.

## Festhalten (12.12., Folge 13 „Festhalten“)
- **`O.autoschluessel({farbe, logo})`**: schwarzer Funkschlüssel mit 3 Tasten, rotem Logo-Punkt, Metallbart und Schlüsselring, ≈ 0,4 m – passt in die Hand der Kinderfigur (`inHand`, Muster in `folge-13/szene.js`).
- **Händchenhalten ohne Ineinanderstecken:** `handInHand(a, rechtsA, b, rechtsB, abstand)` in `folge-13/szene.js` verschiebt Figur b waagerecht, bis ihre Hand an der Hand von a liegt. Achtung Seiten: Bei einer Figur mit Blick nach +x (`ry = π/2`) liegt die **linke** Hand auf der +z-Seite. Stehen zwei Figuren nebeneinander (beide Blick +x), gilt: linke Hand der Figur bei kleinerem z ↔ rechte Hand der Figur bei größerem z. Arme dazu nur leicht heben (`armL/armR` 0,8–1,0).
- **Stube: freie Fläche** für stehende Figuren ist z 1,5…5 (Couchtisch bei z 0,3, Sofa bei z −3,6). Kamera dann von der Fernseher-Seite (`loc(STUBE, 6.3, 4.6, 3.0)`, Blick nach −x) – von vorn ist der Raum zu kurz.
- **Mama bewacht den Kühlschrank:** vor der Kühlschranktür (`loc(KUECHE, 4.6, 0, −2.55)`), Arme seitlich ausgestreckt (`armLz 1.05`, `armRz −1.05`), die Hände liegen an den Kanten.

## Kinder-Bürgermeister (13.12., Folge 14)
- **`O.papierstapel({n, titel, saat})`**: Stapel aus n Blättern (je 0,012 m, in Paketen leicht verdreht), oberstes Blatt mit roter Überschrift und Schreiblinien. Unterkante y = 0 → auf Boden/Tisch stellen. n = 100 ≈ 1,2 m („hundert Gesetze“ neben dem Bett).
- **`O.tresor({farbe, offen, titel})`**: Stahltresor 2,2 × 3,0 × 1,8 m, Tür nach links aufgeschwenkt (`offen` 0…1, `userData.tuer`), innen zwei leere Fächer mit Licht, Drehrad, Schild oben („STADTKASSE“). Steht auf der Aula-Bühne bei `A.pos(7.6, 2.2, −28.4)` neben dem Pult (nicht ins Pult stellen: Pult bei x −1,2…1,2, z −25,7…−24,3).
- **Ich als Bürgermeister:** `Fg.figur({...ICH, krone: true, goldkette: true})` (Krone + Amtskette).
- **„Wird blass“:** zweite Figur mit hellerer Haut (`haut: "#ece4de"`) und im Satz umschalten.
- **Gesetz-Blatt mit beiden Händen:** `Al.leinwand(1.1, 1.5)` in der Mitte zwischen beiden `handPos`, `lookAt(Kamera)`. Bei Armen > 1,4 rad steht das Blatt vor dem Gesicht – für „vor dem Bauch“ Arme ≈ 0,9.
- **Kinder-Menge mit freiem Gang:** in `kinder({ohne})` zusätzlich einen Streifen `|x − ich.x| < 1,8` freihalten → Kamera sieht mich durch die Menge, Kinder stehen links/rechts.
- **Kinderzimmer, freie Fläche:** x 0,5…5,5, z −5…3 (Bett bei x −4,3…−0,1). Kamera `ZI(3.2, 3.4, −4.2)` sieht mich, Stapel und Nachttisch mit Wecker.

## Goldener Stift (14.12., Folge 15 „Goldener Stift“)
- **`O.goldstift({glow, gold})`**: goldener Füller ≈ 1,0 m (passt in die Kinderhand), Spitze unten bei y = 0, Kappe mit Clip oben, sanftes Eigenleuchten (`userData.leucht.emissiveIntensity`, langsam pulsieren lassen, nie flackern). In der Faust: Position = `Fg.handPos(f, true)` + (0, −0,32, 0), `rotation.y = f.rotation.y`, leicht kippen (`rotateX(0.2)`). Liegend auf einer Tischplatte: `rotation.z = π/2`, y = Platte + 0,07 (Muster `inHand`/`liegt` in `folge-15/szene.js`).
- **`O.klassenarbeit({fach, note, farbe})`**: Blatt 1,1 × 1,5 m mit Fach oben, Schreiblinien und großer roter Note im Kreis, beidseitig sichtbar; `userData.setze(fach, note)` zeichnet neu. Vor dem Bauch halten wie das Gesetz-Blatt (Arme ≈ 0,95–1,0, Mitte der Hände + 0,1–0,3, `lookAt(Kamera)`).
- **Menge auf der Vorstadt-Straße:** `Z_.menge = {dx, dz: Straßenmitte, ohne: (x, z) => |x − Mitte| > 5,4 || nah bei mir}` – Leute nur auf der Fahrbahn, nie in Gärten, Zäunen oder Bäumen. Ich stehe auf dem Gehweg vor unserem Haus (`VORSTADT.pos(8, 0.3, −20)`).
- **Küche:** Papa (skala 1,1) nicht an den Tisch setzen – seine Beine ragen in die Tischplatte. Papa steht (`loc(KUECHE, −1, 0, 2.8)`), das Kind sitzt.
- **Kinderzimmer-Tisch:** `O.tisch({breite: 2.6, tiefe: 1.6})` bei Zimmer-lokal (4,6 | 1,6); Kind steht dahinter bei (4,7 | 3,1) mit Blick zur Kamera `ZI(4.0, 3.8, −3.6)`.

## Tunnel (15.12., Folge 16 „Tunnel“, Geschichte #51: Cu Chi)
- **`tunnel.js`** (eigene Datei, `import * as TU from "../tunnel.js"`):
  - **`ERDTUNNEL`** bei (2600, 0.12, 2600): Lehmküche (x −5…5, z 0…10, Höhe 5,6) mit `ofen` (Lehmofen, Rohr in die Wand), Regal, Mamas Ruheecke (Sofa bei x −3,85, z 6,8, Blick +x; Mama sitzt auf y 0,3), Leiter durch ein Deckenloch nach oben (hell). Gang ab z 0 nach −z, 160 m, Bogen 3,6 × 3,7 m, Öllampen, dunkle Seitengänge. `pos(x, y, z)` (y relativ zum Boden), `licht(i, pos, stärke, farbe)` (3 warme Punktlichter), `aus()`, `flammen(t)`, `haengelampe` (blendet bei Kameras unter der Decke → ausblenden), `Al.raumlicht(ERDTUNNEL, st, farbe)` für die Kammer.
  - **`SCHNITT_HAUS`** (2600, 0, 3400) / **`SCHNITT_WALD`** (−2600, 0, 3400): Querschnitt durch die Erde (Schnittfläche bei lokal z = 0, Erdschichten, Steinchen), drei Etagen `ETAGE = [−12, −21.5, −31]` mit Küche (x 12…21), Schlafraum, Krankenzimmer, Brunnen (x 13…15,5), Vorratsraum, Schächte mit Leitern (x −6,25 / 4 / −5), Rauchkanal von der Küche bis x 39,5 an die Oberfläche (`AUS`), `nebel(t, stärke)`. Oben Haus mit Garten bzw. Dschungel (Palmen, Büsche, Luke mit Laub). **Kamera vor der Schnittfläche (z > 0) und unter y ≈ 1,5**, sonst sieht man den Weltboden vor dem Schnitt. Freier Gang für Figuren in Etage 1: x < −21 und −5 … 3 (sonst Schächte).
  - **`SCHNITT_CUCHI`** (−2600, 0, 4400, 16.12., Folge 17): wie `SCHNITT_WALD`, dazu Luftloch-Schacht (x −30) unter einem Termitenhügel (`.termite`), Fluss im Schnitt links (x −60…−40, Grund y −5, Wasser halbdurchsichtig, damit man Figuren darin sieht), Wasserschacht (x −53…−50,5, `.WSCHACHT`) von Etage 3 hoch ins Flussbett, Etage 3 links von x −44 geflutet (bis y −28,4), Schilf am Ufer. Freier Gang Etage 3 für Figuren: x −44…−23 (Wasser) und −12…−6.
- **`dschungel.js`** (16.12., `import { DSCHUNGEL } from "../dschungel.js"`): **`DSCHUNGEL`** bei (−2000, 0, 2600): Waldboden 300 × 300, Trampelpfad längs z (x −2…2), Palmen und Büsche, Versteck-Lichtung (r ≈ 3) mit getarnter Holzklappe 2,6 m bei (7, 0, −4) (`.luke`, `.LUKE`), Busch-Ring mit Lücke zum Pfad (`.ring`, für „heute“ ausblenden), Termitenhügel (−9, 0, −16), Stelzenhütten hinten (z ≈ −50), Fluss vorn (Ufer z 26…34, Wasser y 0,12 bis z 100, opak → Figur bis zum Hals eintauchen: y ≈ −2,45 bei skala 0,78), Gegenufer mit Palmen. Kamera in der Lichtung nie tiefer als die Büsche (sonst steckt sie im Busch) – von schräg oben (y ≈ 7,5) auf die Klappe schauen.
- **Objekte (16.12.)**: `O.termitenhuegel({farbe, hoehe})` (Lehmkegel ≈ 3 m mit dunklem Luftloch, `userData.loch`), `O.hubschrauber({farbe})` (olivgrün, ohne Abzeichen, `userData.rotor`/`heck` langsam drehen), `O.stelzenhuette({breite, tiefe, saat})` (Bambus-Plattform auf Pfählen, Strohdach, Leiter).
- **`O.falltuer({breite, tiefe, offen, laub})`**: Luke mit dunklem Loch, Holzrahmen, Leiterholmen, Klappe (`userData.setze(0…1)`), `userData.glut(0…1)` = warmes Licht von unten. Auf Teppichen höher setzen (Kinderzimmer y 0,07, sonst liegt das Loch unter dem Teppich). **Figur steckt im Loch:** Figur mit y ≈ −2 (Kind −1,5, Papa −2,35) in die Lochmitte – der undurchsichtige Boden und die Lochfläche verdecken den Körper darunter.
- **`O.lehmofen({rohr})`** (Glut `userData.glut`, Topf `userData.topf`, Dampf mit `Al.rauch(..., staerke 0.14)`), **`O.oellampe()`**, **`O.geldkassette()`** (≈ 1,2 m, passt auf `O.tisch` ×0,7, Oberkante +1,58), **`O.strohhut()`** (an `f.userData.kopfG` bei y 1,28), **`O.schaufel()`**.
- **Kriechen:** `Fg.pose(f, {liegen: −1, lauf: 1, phase, armL/armR ≈ 2,6 ± 0,35})` – bäuchlings, Kopf nach lokal +z; am besten von der Seite (Querschnitt), von vorn ist es unlesbar.
- **Kühlschrank als Geheimeingang:** `O.kuehlschrank` ohne Fächer, gemalter Tunnel (Plane 1,94 × 4,6) bei lokal z −0,62 (nicht −0,84: Z-Kampf mit der Innenwand), Licht warm und schwach.
- **Z-Kampf mit dem Weltboden:** Alle Böden weit entfernter Kulissen müssen über y 0 liegen (Boden-Shader bei y 0 überall bis ±3000) – sonst schimmert er grün durch.

## Crash for Parts (15.12., Probe-Video Roblox, `block/werbung-cfp/`)
- **`O.crashauto({typ, farbe, groesse, saat})`**: zerlegbare Autos im Roblox-Look, `typ` = `smart` (Zweifarben, hohe Kabine), `impala` (lang, Chrom),
  `charger` (Muscle-Car, Streifen, Hutze), `jesko` (weiß, flach, Motorabdeckung, zwei Heckflossen), `klein` (verbeult, rostig). Vorne +z.
  `userData.teile` (Haube, Türen, Räder) + **`O.crashSetzen(auto, t, t0, {kraft, saat})`**: Teile fliegen fest-zufällig weg, landen flach und
  rutschen aus, die Karosserie sackt ein (Auto muss beim Crash waagerecht auf dem Boden stehen). Vorschau `objekt-crashauto-<typ>`.
- **`O.muenzregen({n})`**: Goldmünzen-Instanzen, `userData.setze(t, t0, {x, y, z, kraft})` spritzen und bleiben flach liegen.
- **`O.schanze({laenge, hoehe, breite})`**: riesige Startrampe (wird steiler, Absprung ≈ 38°), `userData.bahn(u)` → Punkt + Steigung auf der Fahrbahn.
- **`O.garage({breite, tiefe, hoehe, wand, dach, tor})`**: Werkstatt mit Rolltor (`userData.tor(0…1)`), Werkbank, Werkzeugwand, Reifenstapel,
  `userData.licht`. Kamera darf hinein (Achtung: Auto und Reifenstapel freihalten). Nebel + Gegenlicht im Tor: Muster in `werbung-cfp/szene.js`.
- **`O.turbo()`** (glänzender Turbolader, `userData.glanz`), **`O.schluessel()`** (Schraubenschlüssel für die Hand), **`O.berg({hoehe})`** (Low-Poly mit
  Schneekappe), **`O.raumschiff()`** (Untertasse mit Lichterring).
- Figuren-Option **`kappe`** (Basecap in Farbe, z. B. `kappe: "#e8282a"`).
- Gerüst: **`B.start({untertitel: false})`** blendet die Ein-Wort-Untertitel aus (Videos ohne Text im Bild).
- **Sonnige Außenkulisse weit weg** (z. B. Welt (9000, 0, 9000)) + `Wt.scene.fog` auf hellen Dunst stellen (`#b8d4f0`, Dichte 0,0007) – sonst
  dunkler Nachtnebel und fremde Kulissen am Horizont.
- `stimme.py`: (fast) stumme Gemini-Versuche werden nie mehr ausgewählt (vorher galt Stille als „206 Hz“-Treffer).

## Zeit anhalten (17.12., Folge 18 „Zeit anhalten“, Art „Was wäre, wenn du …“)
- **`O.ballonfeld({n, breite, tiefe, y0, y1, saat, groesse})`**: n Luftballons (Instanzen: Ballon + Knoten + Schnur, 8 Farben) fest verteilt in einem Quader (Mitte lokal 0). Aus der Luft wirkt n = 2.600 auf 170 × 240 m wie „zehntausend Ballons über der Stadt“. `userData.setze(dt)`: 0 = erstarrt, > 0 = steigen weiter und wiegen sich. Vorschau `objekt-ballonfeld`.
- **`O.eistropfen({n, radius, hoehe, boden, saat})`**: Wassertropfen (Glas-Kügelchen) in Bögen um einen Brunnenstrahl, `userData.setze(dt)` (0 = stehen in der Luft). Am Dorfplatz-Brunnen als Kind von `BUNTDORF.brunnen` mit `{radius: 1.85, hoehe: 6.6, boden: 4.35}`.
- **`STUBE.tee` / `STUBE.tasse`**: Tee in Opas Tasse auf dem Couchtisch einzeln ausblendbar (leere Tasse).
- **Eingefrorene Welt** (Muster `wt(t)` in `folge-18/szene.js`): eine Weltzeit, die zwischen zwei Schnipsern steht – Menge mit `huepf` aus `wt(t)` bleibt mitten im Sprung stehen, Vögel (`O.vogel`, Flügel offen), Auto auf der Buntdorf-Hauptstraße, Tropfen, Ballons. Nur „ich“ benutze die echte Zeit.
- **Sichtlinie freihalten:** `sicht(kamera, ziel, r)` + `oder(...)` in `folge-18/szene.js` als `Z_.menge.ohne` – blendet Leute aus, die waagerecht näher als r an der Strecke Kamera → Ziel stehen (die eingebaute Prüfung übersieht Leute knapp neben der Linie).
- **Achtung Dorfplatz:** Die Häuser am Platzrand reichen bis z ±24,2 (Fassade) – Kameras auf dem Platz nie über |z| ≈ 23 (sonst steckt die Kamera im Haus).

Neu (19.12., Folge 19 „Mauerfall“, Geschichte):
- **`berlin.js` → `MAUER`** bei (2600, 0, −2600): Berliner Mauer 1989 entlang x (Westen = +z): Vorderlandmauer mit Rohr, Westseite bunt besprüht, Todesstreifen (Sand, Kolonnenweg, Lampenmasten `MAUER.lampen(an)`), Wachturm (`MAUER.turm`), Hinterlandmauer, Grenzübergang „Bornholmer Straße“ in der Lücke x −76…−44 (`MAUER.schranke` – Arm `userData.arm.rotation.z`, Baracke, Flutlichter), Ost-Altbauten (Fassade z −46) und West-Altbauten (z 22) mit Balkonen direkt gegenüber (`STAND_OST`, `STAND_WEST`), Opas Haustür `TUER_WEST`, Trabis. `MAUER.loch(true)`: Loch bei x 10 (Mauerspechte). Menge nur auf der Straße x −72…−48 (Muster `strasse()` in `folge-19/szene.js`).
- **`O.trabi({ farbe, dach, groesse })`**: Trabant, zweifarbig, ca. 8,5 lang. **`O.hammer()`**: Stiel entlang +y (Halten: `hammerHalten` in `folge-19/szene.js`).
- Fernsehbild „Pressekonferenz“ (Canvas, Varianten lesen/frage/blaettern) in `folge-19/szene.js` → `presse()`; Kamera vor einer Figur: `kamera.vorFigur` statt fester Punkte im kleinen Wohnzimmer.

## Eltern-Tausch (20.12., Folge 20)
- **Figuren-Option `krawatte`** (Farbe oder `true` = rot): Knoten unter dem Kinn, Blatt mit Spitze und zwei hellen Streifen vorn auf der Brust; sitzt mit und ohne `jacke`/`weste` richtig. Anzug für Kinder: `hemd: "#f4f4f4", jacke: "#2a3346", hose: "#2a3346", krawatte: "#d8322a"`.
- **Figuren-Option `ranzen`** (Farbe oder `true` = blau): Schulranzen auf dem Rücken (Klappe, Leuchtstreifen, gelbes Schloss) mit zwei Trägern vorn. Realismus (#46): Figuren mit Ranzen **nicht aufs Sofa / an die Lehne setzen** (Ranzen steckt sonst in der Lehne) – dafür eine zweite Figur ohne Ranzen nehmen.
- **`O.vertrag({titel, text, unterschrift, klein, lupe})`**: Blatt 1,1 × 1,5 m mit Goldrahmen, Überschrift, roter Zeile, Schreiblinien, Unterschrift (blaue Krakel + Name) und Kleingedrucktem. `userData.setze({...})` zeichnet neu; `lupe: true` zeigt das Kleingedruckte groß im roten Kasten (`klein` mit „ | “ in Zeilen teilen). Halten wie die Klassenarbeit (Mitte der Hände, `lookAt` Kamera, Pose `armL/armR 0,98, armLz/armRz ±0,16`).
- **`O.pizzakarton({text})`** (1,3 × 0,2 × 1,3 m, Deckel mit Pizza-Logo) und **`O.pizzastapel({n, text, saat})`** (Turm aus n Kartons, leicht verdreht, Unterkante y = 0; `children` einzeln ausblendbar zum Aufbauen). Dazu passt `O.roller({farbe: "#ff8000", box: "#ff8000"})` als Lieferando-Roller.
- **Besen schräg in der Hand** (Muster `besenHalten` in `folge-20/szene.js`): Borsten 1,7 m vor der Figur auf dem Boden, Stiel per `quaternion.setFromUnitVectors` zur Hand gedreht und so skaliert, dass er in der Hand endet (nichts ragt durchs Gesicht).
- **Wohnzimmer-Totale mit Sofa im Hintergrund:** Kamera `loc(STUBE, 6.0, 4.6, 4.8)`, Ziel `loc(STUBE, 0.2, 3.0, 1.0)`, Kind vorn bei `(3.4, 0, 3.7)` – Eltern auf dem Sofa bleiben über dem Kinderkopf sichtbar.

## Geisterarmee (22.12., Folge 21, Geschichte: Täuschung 1944/45, keine Gewalt)
- **`geisterarmee.js`** (`import { NORMANDIE, RHEIN, panzer, lautsprecherLaster, pumpe, zelt, funkgeraet, heuballen, schlauchboot } from "../geisterarmee.js"`):
  - **`panzer({ gummi, farbe })`**: Sherman-artiger Panzer, 17 × 8,4 × 8,4 (≈ 5,3 × 2,6 × 2,6 m), vorne = +z, Ketten mit Laufrollen, Turm mit Rohr, weiße Sterne. `gummi: true` = Attrappe (weichere Kanten, matter Glanz, Nähte, Ventil); `userData.wackel(t, s)` wabbelt, `userData.luft(q)` bläst auf (0 = platt, 1 = voll). Geometrien werden geteilt (50 Stück sind billig).
  - **`lautsprecherLaster()`**: olivgrüner Lastwagen mit 2 × 3 Trichter-Lautsprechern nach +x (`userData.trichter` = lokale Öffnungen, Schallringe: `schall()` in `folge-21/szene.js`).
  - **`pumpe()`** (`userData.hub(q)` bewegt den Griff), **`zelt()`**, **`funkgeraet()`** (`userData.lampe` blinkt), **`heuballen()`**, **`schlauchboot()`** (Figuren stehen auf y 1,42).
  - **`NORMANDIE`** bei (−2700, 0, 700): Wiese x −62…62, z −52…52 mit Bocage-Hecken (Tor im Westen z 26…38), Feldweg x −72, Bauernhof (Steinhaus mit Tür bei x −96,5, z 30; Scheune), Fahrrad am Tor, Wald im Norden/Osten, Hügel ringsum. `ATTRAPPEN` (50 Gummipanzer, `zeige(n)`, Reihen z −38/−21/−4/13 + 2 bei z 30 – **zwischen den Reihen 1,4 frei, Kamera nicht zwischen die Panzer stellen**), `EINZEL` (der Panzer für die Hebe-Szene, Kind der Gruppe → **lokale** Koordinaten), Lager im Südosten (`LASTER` bei (52, 34), `FUNK`, `PUMPE`, `ZELTE`). Hecken sind dicke Kugelwälle: Kamera mindestens 4 Einheiten von einer Heckenlinie weg.
  - **`RHEIN`** bei (−2500, 0, −300): Fluss entlang x (Wasser z −31…31), Westufer mit 36 Attrappen, Lastern, Pontons, Zelten; Gegenufer mit Pappeln und hohen Hügeln (verdecken die Pyramiden der WUESTE). `BOOTE` (6 Sturmboote bei x ≈ 300…340).
- **2D-Rollen** (`bibliothek-2d/rollen.js`): `soldat44` (olivgrün, **neue Figuren-Option `stahlhelm`** = US-Helm 1944 mit Netz), `bauer44`, `junge44` (du in einer Geschichts-Folge 1944, ohne Kopfhörer).
- **Vollbild-Tafeln vor der Kamera** (`vorKamera()` in `folge-21/szene.js`): Fernglas-Maske (zwei Kreise, Fadenkreuz), Landkarte mit wachsenden Pfeilen (Rhein, „GUMMI“, „ECHTE ARMEE“), Akte mit Stempel „STRENG GEHEIM“ – Abstand ≥ 3,5, weil die Nahebene bis 3 wandern kann.
- **Panzer über den Köpfen tragen** (`tragen()` in `folge-21/szene.js`): vier Träger unter den Ketten (lokal ±3,3 / ±5,4), Panzer auf y 5,6, Arme hoch – liest sich sofort als „heben vier Soldaten einen Panzer hoch“.

## Stars, Leute und Wesen (23.12., Bericht `reports/Einprägsame Figuren und Kulissen.md`) – vor jeder neuen Folge ansehen
Übersicht: `bibliothek-2d/blatt_stars.png`, `blatt_leute.png`, `blatt_umrisse.png` (neu erzeugen: `node bibliothek-2d/blatt.cjs stars|leute|umrisse`), in der 3D-Welt: `stars-test/szene.js`. Alte Figuren sind pixelgleich geblieben.
- **`STARS`** (`bibliothek-2d/stars.js`, 15 wiederkehrende Figuren mit Wunsch, Schwäche, Spruch, Hauptfarbe): `Fg.figur(STARS.toni.opt)`. Wesen: `toni` (Toaster), `gerda` (Gans, Polizeichefin), `karl` (Kaktus, will Umarmung), `willi` (Wolke, Wetter = Gefühl), `bob` (Roboter), `zopp` (Außerirdischer), `miez`, `bello`, `turbo` (Raketenschnecke). Menschen: `stempel` (Amt für alles), `bling` (Reicher), `ruby` (Erfinderin, Freundin), `kalle` (Kiosk), `blitz` (schnellste Oma), `finster` (kleiner Bösewicht).
- **`LEUTE`** (32 Stadtbewohner und Gäste mit verschiedenen Umrissen): `Fg.figur(LEUTE.piratin)`.
- **Neue Figuren-Optionen** (`zubehoer2d.js`): `koerper` (rund, breit, muskel, lang, klein), `kopfform`, `hut` + `hutFarbe` (18 Hüte), `extras` (Augenklappe, Monokel, Herzbrille, Schutzbrille, Headset, Langbart, Antennen …), `haelt` / `haeltL` (Gegenstand in der rechten / linken Hand, 18 Stück), `umhang`, `schuerze`, `guertel`, `schleifeHals`; Frisuren: irokese, afro, bob, tolle, hochzopf, dreads, seitenscheitel, wild, kopftuch.
- **Besetzung:** vorn höchstens 3 handelnde Figuren (du, Helfer, Gegner), dahinter 1–3 Leute mit eigener Tätigkeit, hinten die Menge. Hauptmerkmal und Hauptfarbe nie ändern, Running Gag jedes Mal anders. Neue Figur zuerst als schwarzer Umriss prüfen.

## Memes (23.12.) – `memes.js`, Regeln und Ablauf: `MEMES.md`, Liste: `memes.json`, Prüfung: `memes.py`
Neu: Hase `STARS.hugo` (hört nie), Pommestüte `STARS.fritz` (singt), `haelt: "kohlblatt"`, Basketball, Ausruf-Wörter `M.ruf(…)`, fertige Gags `M.trainiert`, `M.hoertNicht`, `M.singen`.

## Kulissen (23.12.) – `kulissen.js`, Vorlage mit allen Orten: `orte-test/szene.js` (Bild: `orte-test/uebersicht.jpg`)
`const K = await import("../kulissen.js"); const FP = K.freizeitpark();` In der Einstellung: `FP.an(t); K.licht(FP);`, Figuren auf `FP.pos(x, y, z)` (Spielfläche x −6…6, z −2…6, Kamera bei +z). In `B.start({ grund: t => { S.grund(t); K.aus(); … }, nach: S.nach })`. Höchstens 2–3 Orte pro Folge, jeder wird erst beim Aufruf gebaut. Quer- und Hochformat geprüft (Standbilder), noch nicht in einem fertigen Video.
- **`freizeitpark()`**: Riesenrad, Achterbahn mit Zug, Karussell mit Pferden, Buden, Wimpel. · **`supermarkt()`**: Regalschlucht, Obstinsel, Kasse 7, `einkaufswagen()`. · **`flughafen()`**: Fensterfront, `flugzeug(farbe)`, Anzeigetafel, Kofferband, startendes Flugzeug. · **`unterwasser()`**: Glaskuppel-Stadt, Korallen, Fischschwarm, Wal, Luftblasen.
- **`raumstation()`**: Rundfenster mit drehender Erde, Schaltpulte. · **`burg()`**: Tor (`.tor(0…1)` öffnet das Gitter), Türme, Banner, Markt, Brunnen (Mittelalter 1350). · **`klassenzimmer()`**: `.tafel(["Text"])`, `.uhr(h, m)`, `pult()`, Globus. · **`kiosk()`**: Kiosk-Kalle, Platz mit Fluss, Brücke, Tauben; Kalle steht auf `pos(-6, 0.9, -13.2)`.

## Neuer Look (22.12., Bericht `reports/Blockstadt Videos sichtbar verbessern.md`)
Schalter `B.neuerLook()` ganz oben in `szene.js` (vor `B.laden()`); ohne ihn bleiben alle alten Folgen pixelgleich (geprüft an 19, 20, q06 und bibliothek-2d). Muster: `look-demo/szene.js`, Standard-Kulissen: `look-test/szene.js`.
- **`look.js`**: Dunst in Himmelsfarbe ab der Hauptfigur (`B.Lk.LOOK.dunst` 0–1, `dunstFarbe`), blaue Berührungsschatten, `B.sonne(azimut, hoehe)` (Bogenmaß, Standard 0.9 / 0.82), Laub auf jedem `O.baum` und jeder Hecke mit `userData.laub`, `B.gras(gruppe, { x0, x1, z0, z1, n, frei })` (lokale Koordinaten, `frei` hält Wege offen). Innenräume erkennt er am Raumlicht (`Al.raumlicht`): keine Sonne, kein Dunst.
- **`bewegung.js`**: `feder`, `glatt`, `puls`, `lid`, `blickSprung`, `ik`, `mundSpur`/`mundBei` (7 Mundformen aus den Wortzeiten, Mund 2 Bilder vor dem Ton), `glaetten`. Jede Einstellung wird kurz vor und nach t mit abgefragt, daraus entsteht die Federung. **Deshalb müssen Einstellungen reine Funktionen von t sein** (nichts hochzählen).
- **Posen-Optionen neu**: `zielR`/`zielL` (`"mund" | "kinn" | "stirn" | "wange" | "huefte" | "brust"` oder `THREE.Vector3` in Weltkoordinaten), `spricht: true`. Beispiele: Finger auf den Mund `{ zielR: "mund", handR: "zeigen" }`, Schreck `{ ges: "geschockt", zielL: "wange", zielR: "wange", handL: "offen", handR: "offen" }`, drücken `{ zielR: punkt, zielL: punkt2, neig: 0.5 }`. Weltpunkte nah an die Figur legen (Kind reicht etwa 1,1 Einheiten weit).
- **`B.tafel(px, durchsichtig)` + `B.vorKamera(tafel)`**: Landkarte oder Fernglas-Maske über dem ganzen Bild, ohne Dunst.
- **Achtung InstancedMesh**: Farbe entweder im Material oder per `setColorAt`, nie beides (wird multipliziert → fast schwarz, Fehler der Normandie-Hecke).
- **`drehbuch_pruefen.py <ordner>`**: prüft Text und Texttafeln gegen die Handlungsregeln.

## Welten (22.12., Auftrag Jonathan „alles erweitern auf Häuser, Großstädte, Wildnis, andere Planeten“) – `welten.js`
Vorlage mit allen Welten: `folge-25/szene.js`. Nur für Folgen mit `B.neuerLook()`. Jede Welt pro Einstellung einzeln einblenden (Muster `zeige(…)` am Dateiende der Vorlage), sonst wird es langsam. Bei Weltraum/Planeten `Wt.himmel.visible = false`.
- **`grossstadt()`**: Allee mit Wolkenkratzern (5 Fassaden, Rücksprünge, Antennen), Läden, Zebrastreifen, Bäume, Autos, Bus, Skyline ringsum. `.nacht(true)` macht Licht in den Fenstern, `.pos(x, y, z)`; Gehweg bei x ±11,8.
- **`wildnis()`**: Tal mit Felsbergen, See, 1.500 Tannen, Blumen, Gras. `.winter(0…1)`, `.flocken(t, mitte, stärke)`, `.hoehe(x, z)` für die Bodenhöhe.
- **`planet("mars" | "venus" | "eis")`**: eigene Landschaft und eigener Himmel; Venus mit Lava, Eis mit Ringplanet am Himmel (noch nicht in einer Folge geprüft). In der Einstellung `.an()`. Dazu `rover()`, `kuppel()`, `helm()` (Glashelm, `.userData.folge(figur)`).
- **`weltraum()`**: Erde mit erkennbaren Kontinenten, Wolken, Lufthülle; `.dreh(länge, neigung)`, `.russ(0…1)`, `.raketen(0…1)`, `.licht(stärke)`; Mars, Venus, Ringplanet, Mond, Sonne, Sterne.
- **`HAEUSER`**: `villa`, `blockhuette`, `bauernhaus` (mit Scheune und Silo), `plattenbau`, `iglu` – Türen passend zu den Figuren (plattenbau und iglu noch nicht in einer Folge geprüft).
- **`wolkenpilz(höhe)`**: stilisierte Riesenwolke am Horizont, `.userData.wachsen(0…1, t)`.
- **`bausteine.js`**: Helfer, unser Haus, Zimmer-Baukasten. **`bogen.py`**: Kontaktbogen einer Folge in unter einer Minute, meldet fehlende Gesichtsausdrücke. **`auftrag.sh`**: Folge auf GitHub rendern lassen (ersetzt Stunden lokales Rendern).
- **Neue Gesichter**: `genervt`, `skeptisch`, `frech`, `geheimnis`, `nachdenklich`, `nervoes`, `anstrengung`, `liebevoll`.
- **Achtung**: Eigene Gelände-Netze brauchen einen eigenen `geometry.type`, sonst zerteilt `look.js` sie noch einmal und der Speicher läuft voll.
- **`ebene()`** (Wüste) und **`explosion(welt, x, z)`**: `.feuerball(t, radius, hitze, höhe)`, `.welle(t, front)` (Druckwelle als Staubwalze, biegt die Tannen), `.aufstieg(t, 0…1,4)` (Feuerball steigt, Staubsäule, Pilz). Nur sachlich, ohne Menschen im Bild.
- **`flicken.sh`**: ersetzt eine fehlerhafte Stelle im fertigen Video, ohne alles neu zu rendern.
- **Kamera**: keine schnellen Flüge mit Figur nah im Bild (der Filter gegen Flackern verschmiert dann das Gesicht) – lieber schneiden.

## 3D-Figuren, Bewegungen, Licht (25.12., Anleitung `3D-FIGUREN.md`)

| Datei | Was | Steuerung |
|---|---|---|
| `vrm.js` | VRM-Figuren (z. B. VRoid Studio) mit Skelett, Gesicht, Haar-/Kleidphysik | `ladeVRM`, `groesse`, `haltung`, `drehe`, `gesicht`, `blinzeln`, `blick`, `knochenPos`, `bild(vrm, t)` (immer zuletzt) |
| `vrm.js` | Mixamo-Bewegungen (FBX „Without Skin“, 30 fps) auf VRM übertragen | `ladeMixamo(url, vrm)`, `spiele(vrm, [[clip, zeit, gewicht, schleife]])` |
| `polyhaven.py` / `polyhaven.js` | Poly Haven (CC0): HDRI-Licht, Texturen, Modelle; Ablage `assets/polyhaven/`, Herkunft in `quellen.json` | `suche`, `hdri`, `textur`, `modell` · `ladeHDRI`, `ladeTextur`, `ladeModell` |
| `blender/` | Blender 5.3.1 als Python-Modul: Testfigur (VRM), Testbewegung (FBX), Cycles-Test | `blender/README.md` |
| `vrm-test/` | Probe der ganzen Kette (Testfigur, Hieb, Steinboden, Nachtlicht), Szene in `vrm_probe.js` | `FORMAT=quer python3 bogen.py vrm-test 0.5` |
| `animelook.js` | Sauberer Anime-Look: Umrisse, Toon-Schattierung, Neutral-Tonung, SMAA, Glühen nur bei echtem Leuchten | `animeLook(Wt, {…})`, `toon(obj)`, `verlauf(stufen)`; Vergleich `vrm-anime/` gegen `vrm-test/` |
| `vrm.js` | Anime-Takt für Figuren | `spiele(vrm, liste, { stufen: 12 })`, `stufe(t, 12)` |
| `malen.py` | Mal-Filter (verallgemeinerter Kuwahara): Panoramen und Texturen wie gemalte Anime-Hintergründe; Ergebnisse in `assets/gemalt/` | `python3 malen.py ein.jpg aus.jpg --radius 8` |
| `hintergrund.js` | Gemalter Rundum-Himmel und Hintergrundplatten (z. B. ChatGPT-Bilder) mit Parallaxe | `panorama(url, {drehung})` → pro Bild `.an(Wt)`, `platte(Wt, url, {mitte, radius, richtung, breite})` |
| `vrm-anime/` | Demo: gemalter Sonnenuntergang, gemalter Boden, Anime-Look, Anime-Takt | `FORMAT=quer python3 bogen.py vrm-anime 0.5` |

