// Sauberer Anime-Look (Jonathan 25.12.: „am effizientesten und am besten, so dass es sehr clean ausschaut“).
// Wie 3D-Anime (Guilty Gear Xrd, Genshin): flache Schattierung mit harter Kante, klare dunkle Umrisse, ruhige Farben,
// glatte Kanten, Figuren im Anime-Takt (12 Bilder/s). Nur für Folgen, die es aufrufen – alte Folgen bleiben pixelgleich.
//   const AL = await import("../animelook.js");
//   AL.animeLook(Wt);                 // ganz oben in szene.js, nach dem Bau der Welt
//   AL.toon(kulisse);                 // Kulissen-Materialien auf Toon-Schattierung umstellen (VRoid-Figuren haben MToon schon)
//   VR.spiele(held, [[hieb, t - 2]], { stufen: 12 });
import * as THREE from "three";
import { SMAAPass } from "three/addons/postprocessing/SMAAPass.js";

let _smaa = null;
// linien: Umrisse über den vorhandenen Comic-Filter (Tiefe + Normalen), farbe: Sättigung (1 = unverändert),
// tonung: "neutral" (Khronos PBR Neutral: Farben bleiben, wie sie sind) oder "agx" (weicher bei sehr hellen Stellen)
// farbkanten: Linien an Farbwechseln (Fenster, Schilder). 0 = nur echte Formkanten → ruhig auf Foto-Texturen wie Kies oder Gras
export function animeLook(Wt, { linien = true, linienBreite = 1.6, farbkanten = 0, farbe = 1.12, kontrast = 1.04, tonung = "neutral", glanz = 0.22, glanzSchwelle = 0.95, kanten = true } = {}) {
  Wt.FIGURSTIL.comic = linien; Wt.comic.uniforms.uFarbkante.value = farbkanten;
  Wt.comic.uniforms.uSat.value = farbe; Wt.comic.uniforms.uKon.value = kontrast; Wt.comic.uniforms.uLinie.value = linienBreite;
  Wt.renderer.toneMapping = tonung === "agx" ? THREE.AgXToneMapping : THREE.NeutralToneMapping;
  Wt.bloom.strength = glanz; Wt.bloom.threshold = glanzSchwelle; Wt.bloom.radius = 0.35;   // nur echtes Leuchten glüht, kein Schleier
  // Toon-Stufen machen Schatten-Akne (Streifen auf Flächen) sichtbar: Schattenkarte weiter vom Objekt weg (nach Wt.schattenAn() aufrufen)
  Wt.key.shadow.bias = -0.0008; Wt.key.shadow.normalBias = 0.09;
  if (kanten && !_smaa) {   // glatte Kanten: SMAA ganz am Ende (nach dem Farbausgleich)
    const s = new THREE.Vector2(); Wt.renderer.getDrawingBufferSize(s); _smaa = new SMAAPass(s.x, s.y); Wt.composer.addPass(_smaa);
  }
}

// Harte Schattenstufen (Nearest-Filter, sonst verschwimmen die Kanten). MeshToonMaterial liest die Karte bei (N·L)/2 + 0,5.
// Vom Licht abgewandt (untere Hälfte) = 0: dort wirkt nur das Umgebungslicht, genau wie im geworfenen Schatten. Sonst schaltet die
// Schattenkarte auf solchen Flächen hin und her (Streifen). Zugewandt: Stufen von „hell0“ bis 1.
export function verlauf(stufen = 3, hell0 = 0.72) {
  const n = stufen * 2, d = new Uint8Array(n * 4);
  for (let i = 0; i < n; i++) { const v = Math.round(255 * (i < stufen ? 0 : hell0 + (1 - hell0) * (i - stufen) / Math.max(1, stufen - 1))); d.set([v, v, v, 255], i * 4); }
  const t = new THREE.DataTexture(d, n, 1); t.minFilter = t.magFilter = THREE.NearestFilter; t.generateMipmaps = false; t.needsUpdate = true; return t;
}
// Alle Standard-Materialien eines Objekts auf Toon-Schattierung umstellen (Farbe, Textur, Normalenkarte bleiben)
export function toon(obj, { stufen = 3, hell0 = 0.72 } = {}) {
  const g = verlauf(stufen, hell0);
  obj.traverse((o) => {
    if (!o.isMesh || !o.material) return;
    const um = (m) => (m && (m.isMeshStandardMaterial || m.isMeshPhongMaterial || m.isMeshLambertMaterial) && !m.isMToonMaterial)
      ? new THREE.MeshToonMaterial({ color: m.color, map: m.map, normalMap: m.normalMap, aoMap: m.aoMap, emissive: m.emissive, emissiveMap: m.emissiveMap,
          emissiveIntensity: m.emissiveIntensity, transparent: m.transparent, opacity: m.opacity, side: m.side, gradientMap: g }) : m;
    o.material = Array.isArray(o.material) ? o.material.map(um) : um(o.material);
  });
}
