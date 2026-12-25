// Probe-Szene der VRM-Kette, gemeinsam für vrm-test (Standard-Look) und vrm-anime (window.ANIME: sauberer Anime-Look, gemalter Himmel).
// Liegt direkt in block/, weil der Render-Workflow nur den Ordner der Folge lädt. Dateipfade (../modelle …) gelten ab dem Ordner der Folge.
// Test der VRM-Kette (Jonathan 25.12.: „alles installieren“): Testfigur aus Blender (modelle/testfigur.vrm) und Test-Hieb im
// Mixamo-Format (bewegungen/test_hieb.fbx) in der Blockstadt-Engine. Echte Figuren aus VRoid Studio und echte Mixamo-Bewegungen
// werden genauso geladen (siehe block/3D-FIGUREN.md). Prüfen: FORMAT=quer python3 bogen.py vrm-test 0.5
import * as B from "./folge.js";
await B.laden(); const { DAUER } = B.F;
const { V, sh, kamera, Wt, THREE } = B; const VR = await import("./vrm.js");
const A = (x, y, z) => V(24000 + x, y, -24000 + z);   // weit weg von der Blockstadt
const ANIME = window.ANIME === true, TAKT = ANIME ? 12 : 0;   // vrm-anime/ setzt den sauberen Anime-Look (Vergleich vorher/nachher)

// Bühne: Boden, ein paar Bezugsklötze, Licht
const buehne = new THREE.Group(); Wt.scene.add(buehne);
const boden = new THREE.Mesh(new THREE.PlaneGeometry(60, 60).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: "#3a3f4a", roughness: 0.85 })); boden.position.copy(A(0, 0, 0)); boden.receiveShadow = true; buehne.add(boden);
for (const [x, z, h, f] of [[-3, -4, 1.2, "#8a5a44"], [3.5, -5, 2.2, "#46607a"], [-5, 2, 0.8, "#6a6a4a"]]) { const k = new THREE.Mesh(new THREE.BoxGeometry(1, h, 1), new THREE.MeshStandardMaterial({ color: f, roughness: 0.7 })); k.position.copy(A(x, h / 2, z)); k.castShadow = k.receiveShadow = true; buehne.add(k); }

// Poly Haven (CC0): Nacht-HDRI als Rundum-Licht, Steinboden-Textur
const PH = await import("./polyhaven.js");
const hdri = await PH.ladeHDRI(Wt.renderer, "../assets/polyhaven/hdri/moonless_golf_1k.hdr");
boden.material = await PH.ladeTextur("../assets/polyhaven/texturen", "rock_ground", "1k", { wiederholen: [14, 14] });
const fig = await VR.ladeVRM("../modelle/testfigur.vrm"); Wt.scene.add(fig.scene); fig.scene.position.copy(A(0, 0, 0));
const hieb = await VR.ladeMixamo("../bewegungen/test_hieb.fbx", fig);
const H = VR.groesse(fig);
Wt.schattenAn();
// Anime-Variante (vrm-anime): sauberer Look, gemalter Sonnenuntergang als Himmel, gemalter Boden, Licht aus demselben HDRI
let HIMMEL = null, sonne = null; const DREH = window.DREH ?? -1.565;
if (ANIME) {
  const AL = await import("./animelook.js"), HG = await import("./hintergrund.js");
  AL.animeLook(Wt, { linien: window.LINIEN !== false });
  HIMMEL = await HG.panorama("../assets/gemalt/himmel_feuer.jpg", { drehung: DREH, hell: 0.95 });
  sonne = await PH.ladeHDRI(Wt.renderer, "../assets/polyhaven/hdri/the_sky_is_on_fire_1k.hdr");
  const tb = await new THREE.TextureLoader().loadAsync("../assets/gemalt/boden_fels.jpg"); tb.colorSpace = THREE.SRGBColorSpace; tb.wrapS = tb.wrapT = THREE.RepeatWrapping; tb.repeat.set(28, 28); tb.anisotropy = 8;
  boden.geometry = new THREE.PlaneGeometry(400, 400).rotateX(-Math.PI / 2); boden.material = new THREE.MeshStandardMaterial({ map: tb, color: "#a8968e", roughness: 0.95 });
  AL.toon(buehne);
}

const licht = (ziel) => { if (ANIME) return lichtAnime(ziel); Wt.scene.environment = hdri.umgebung; Wt.scene.environmentIntensity = 1.2; Wt.himmel.visible = false; Wt.boden.visible = false; Wt.scene.background = new THREE.Color("#1b2030"); Wt.scene.fog.color.set("#1b2030"); Wt.scene.fog.density = 0.01;
  Wt.hemi.intensity = 0.9; Wt.hemi.color.set("#c8d4ff"); Wt.hemi.groundColor.set("#3a3030"); Wt.mondLicht.intensity = 0;
  Wt.key.color.set("#fff1e0"); Wt.key.intensity = 2.6; Wt.key.target.position.copy(ziel); Wt.key.position.copy(ziel).add(V(6, 10, 8));
  Wt.rim.color.set("#8fb4ff"); Wt.rim.intensity = 1.6; Wt.rim.target.position.copy(ziel); Wt.rim.position.copy(ziel).add(V(-8, 6, -8)); };
// Sonnenuntergang: Sonne hinter der Figur (Gegenlicht, warmer Rand), weiches Himmelslicht von vorn, Dunst in der Horizontfarbe
const lichtAnime = (ziel) => { HIMMEL.an(Wt); Wt.boden.visible = false; Wt.scene.environment = sonne.umgebung; Wt.scene.environmentIntensity = 0.55;
  Wt.scene.fog.color.set("#a88a8c"); Wt.scene.fog.density = 0.012;
  Wt.hemi.intensity = 1.0; Wt.hemi.color.set("#f0c8c0"); Wt.hemi.groundColor.set("#3a2a30"); Wt.mondLicht.intensity = 0;
  Wt.key.color.set("#ffc890"); Wt.key.intensity = 2.4; Wt.key.target.position.copy(ziel); Wt.key.position.copy(ziel).add(V(-3, 5, -14));
  Wt.rim.color.set("#c8d8ff"); Wt.rim.intensity = 0.9; Wt.rim.target.position.copy(ziel); Wt.rim.position.copy(ziel).add(V(7, 6, 9)); };
const mitte = A(0, H * 0.55, 0);

// 1) eigene Haltung: Arme gesenkt, leicht in den Knien, Kopf zur Kamera, Blinzeln
sh(2.0, (t) => { licht(mitte);
  VR.haltung(fig, { leftUpperArm: [0, 0, -1.15], rightUpperArm: [0, 0, 1.15], leftLowerArm: [0, 0.35, 0], rightLowerArm: [0, -0.35, 0], spine: [0.05, 0, 0],
    leftUpperLeg: [-0.18, 0, 0.04], rightUpperLeg: [-0.1, 0, -0.04], leftLowerLeg: [0.3, 0, 0], rightLowerLeg: [0.2, 0, 0], head: [0, 0.25 * Math.sin(VR.stufe(t, TAKT) * 1.5), 0] });
  VR.gesicht(fig, { blink: VR.blinzeln(t) }); VR.bild(fig, t);
  kamera.fahrt(t / 2.0, A(1.6, 1.3, 3.6), A(1.2, 1.25, 3.2), mitte, mitte, 40); });
// 2) Test-Hieb (Mixamo-Format) von der Seite: der rechte Arm holt nach hinten aus und schlägt nach vorn (+z)
sh(3.6, (t) => { licht(mitte); VR.spiele(fig, [[hieb, (t - 2.0) * 0.95]], { stufen: TAKT }); VR.bild(fig, t);
  kamera.fahrt(0, A(4.2, 1.2, 0.4), A(4.2, 1.2, 0.4), mitte, mitte, 40); });
// 3) derselbe Hieb von vorn
sh(DAUER + 5, (t) => { licht(mitte); VR.spiele(fig, [[hieb, (t - 3.6) * 1.4]], { stufen: TAKT }); VR.bild(fig, t);
  kamera.fahrt(0, A(0.6, 1.3, 3.8), A(0.6, 1.3, 3.8), mitte, mitte, 40); });

B.start({ untertitel: false });
