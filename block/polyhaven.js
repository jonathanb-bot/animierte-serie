// Poly-Haven-Dateien (CC0) in der Engine benutzen: HDRI als Rundum-Licht/Spiegelung, PBR-Texturen, glTF-Modelle.
// Herunterladen mit block/polyhaven.py (legt alles unter block/assets/polyhaven/ ab). Pfade relativ zum Ordner der Folge:
//   const PH = await import("../polyhaven.js");
//   const licht = await PH.ladeHDRI(Wt.renderer, "../assets/polyhaven/hdri/moonless_golf_1k.hdr");
//   Wt.scene.environment = licht.umgebung; Wt.scene.environmentIntensity = 0.8;      // nur Licht/Spiegelung
//   Wt.scene.background = licht.bild;                                               // optional: das HDRI auch als Himmel zeigen
//   boden.material = await PH.ladeTextur("../assets/polyhaven/texturen", "rock_ground", "1k", { wiederholen: [8, 8] });
//   const kiste = await PH.ladeModell("../assets/polyhaven/modelle/wooden_crate_01/wooden_crate_01_1k.gltf");
import * as THREE from "three";
import { RGBELoader } from "three/addons/loaders/RGBELoader.js";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";

export async function ladeHDRI(renderer, url) {
  const bild = await new RGBELoader().loadAsync(url); bild.mapping = THREE.EquirectangularReflectionMapping;
  const pm = new THREE.PMREMGenerator(renderer), umgebung = pm.fromEquirectangular(bild).texture; pm.dispose();
  return { umgebung, bild };
}

const _tex = new THREE.TextureLoader();
async function karte(url, farbe, wdh) {
  try { const t = await _tex.loadAsync(url); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...wdh); t.anisotropy = 8; if (farbe) t.colorSpace = THREE.SRGBColorSpace; return t; }
  catch { return null; }   // Karte gibt es bei dieser Textur nicht
}
export async function ladeTextur(ordner, id, res = "1k", { wiederholen = [1, 1], ...rest } = {}) {
  const p = (n) => `${ordner}/${id}/${id}_${n}_${res}.jpg`;
  const [map, normalMap, roughnessMap, aoMap] = await Promise.all([karte(p("farbe"), true, wiederholen), karte(p("normal"), false, wiederholen), karte(p("rau"), false, wiederholen), karte(p("ao"), false, wiederholen)]);
  return new THREE.MeshStandardMaterial({ map, normalMap, roughnessMap, aoMap, roughness: roughnessMap ? 1 : 0.8, ...rest });
}

export async function ladeModell(url, { schatten = true } = {}) {
  const g = await new GLTFLoader().loadAsync(url);
  g.scene.traverse((o) => { if (o.isMesh) { o.castShadow = schatten; o.receiveShadow = schatten; } });
  return g.scene;
}
