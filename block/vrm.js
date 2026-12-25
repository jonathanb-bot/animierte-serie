// VRM-Figuren in der Blockstadt-Engine (Jonathan 25.12.: „alles installieren“) – z. B. Anime-Figuren aus VRoid Studio.
// Laden · Haltung über das normierte Skelett (T-Pose = alle Winkel 0) · Gesicht (Ausdrücke, Blinzeln, Mund) · Blick
// · Haar-/Kleidphysik Bild für Bild reproduzierbar · Mixamo-Bewegungen (FBX) auf das VRM-Skelett übertragen.
// Anleitung: block/3D-FIGUREN.md. Test: block/vrm-test (Testfigur aus block/blender/vrm_testfigur.py).
//
//   const V = await import("../vrm.js");
//   const held = await V.ladeVRM("../modelle/held.vrm");  Wt.scene.add(held.scene);      (Pfade relativ zum Ordner der Folge)
//   const hieb = await V.ladeMixamo("../bewegungen/hieb.fbx", held);
//   sh(4, (t) => { V.spiele(held, [[hieb, t - 1.0]]); V.gesicht(held, { angry: 0.6, blink: V.blinzeln(t) }); V.bild(held, t); … });
import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { FBXLoader } from "three/addons/loaders/FBXLoader.js";
import { VRMLoaderPlugin, VRMUtils } from "@pixiv/three-vrm";

// VRM (0.x oder 1.0) laden. Beide Versionen schauen danach nach +z. Pfad relativ zum Ordner der Folge (z. B. "../modelle/held.vrm").
export async function ladeVRM(url, { schatten = true } = {}) {
  const lader = new GLTFLoader(); lader.register((p) => new VRMLoaderPlugin(p));
  const gltf = await lader.loadAsync(url), vrm = gltf.userData.vrm;
  if (!vrm) throw new Error(`${url}: keine VRM-Datei (Erweiterung VRMC_vrm/VRM fehlt)`);
  VRMUtils.removeUnnecessaryVertices(gltf.scene);
  if (VRMUtils.combineSkeletons) VRMUtils.combineSkeletons(gltf.scene);
  VRMUtils.rotateVRM0(vrm);
  vrm.scene.traverse((o) => { if (o.isMesh) { o.castShadow = schatten; o.receiveShadow = schatten; o.frustumCulled = false; } });
  vrm.__z = { letzt: null, mixer: null };
  return vrm;
}

// Größe der Figur in Ruhehaltung (Meter), z. B. um sie auf eine Zielgröße zu skalieren: vrm.scene.scale.setScalar(4.4 / V.groesse(vrm))
export function groesse(vrm) {
  vrm.humanoid.resetNormalizedPose(); vrm.update(0); vrm.scene.updateMatrixWorld(true);
  const b = new THREE.Box3().setFromObject(vrm.scene); return (b.max.y - b.min.y) / (vrm.scene.scale.y || 1);
}

// Haltung setzen: { knochenname: [x, y, z] } in Radiant, bezogen auf die T-Pose. Knochennamen nach VRM 1.0:
// hips spine chest upperChest neck head · leftShoulder leftUpperArm leftLowerArm leftHand (rechts genauso) ·
// leftUpperLeg leftLowerLeg leftFoot leftToes (rechts genauso) · Finger z. B. leftIndexProximal.
// Faustregeln (Figur schaut nach +z): Arm senken = leftUpperArm z −1,2 / rightUpperArm z +1,2; Ellbogen beugen = leftLowerArm y +…;
// Knie beugen = leftLowerLeg x +…; Kopf nicken = head x +….
export function haltung(vrm, h = {}, { zuruecksetzen = true } = {}) {
  const H = vrm.humanoid; if (zuruecksetzen) H.resetNormalizedPose();
  for (const [n, r] of Object.entries(h)) { const k = H.getNormalizedBoneNode(n); if (!k) continue; k.rotation.set(r[0] || 0, r[1] || 0, r[2] || 0); }
}

// Zusätzlich drehen (nach einer Bewegung aus Mixamo), z. B. den Kopf zur Kamera: V.drehe(vrm, "head", [0, 0.3, 0])
const _q = new THREE.Quaternion(), _e = new THREE.Euler();
export function drehe(vrm, name, r) { const k = vrm.humanoid.getNormalizedBoneNode(name); if (k) k.quaternion.multiply(_q.setFromEuler(_e.set(r[0] || 0, r[1] || 0, r[2] || 0))); }

// Weltposition eines Knochens (z. B. Hand → Schwert daran ausrichten). Nach V.bild aufrufen.
export function knochenPos(vrm, name, ziel = new THREE.Vector3()) { const k = vrm.humanoid.getRawBoneNode(name) ?? vrm.humanoid.getNormalizedBoneNode(name); return k ? k.getWorldPosition(ziel) : ziel; }
export function knochen(vrm, name) { return vrm.humanoid.getRawBoneNode(name) ?? vrm.humanoid.getNormalizedBoneNode(name); }

// Gesicht: { happy, angry, sad, relaxed, surprised, aa, ih, ou, ee, oh, blink, blinkLeft, blinkRight } je 0…1. Alles andere geht auf 0.
export function gesicht(vrm, werte = {}) {
  const E = vrm.expressionManager; if (!E) return;
  for (const n of Object.keys(E.expressionMap ?? {})) E.setValue(n, 0);
  for (const [n, v] of Object.entries(werte)) if (E.getExpression(n)) E.setValue(n, Math.max(0, Math.min(1, v)));
}
export const ausdruecke = (vrm) => Object.keys(vrm.expressionManager?.expressionMap ?? {});

// Blinzeln nur aus der Zeit berechnet (gleiches Bild bei jedem Rendern): alle 3,2–4,8 s ein Lidschlag von 0,15 s
export const blinzeln = (t, saat = 1) => { const p = 3.2 + ((saat * 7.31) % 1.6), x = (((t + saat * 1.7) % p) + p) % p / 0.15; return x < 1 ? Math.sin(Math.PI * x) : 0; };

// Blick auf einen Punkt (THREE.Vector3) oder null = geradeaus
const _blickZiel = new THREE.Object3D();
export function blick(vrm, punkt) {
  if (!vrm.lookAt) return;
  if (!punkt) { vrm.lookAt.target = null; vrm.lookAt.yaw = 0; vrm.lookAt.pitch = 0; return; }
  _blickZiel.position.copy(punkt); _blickZiel.updateMatrixWorld(); vrm.lookAt.target = _blickZiel; vrm.lookAt.autoUpdate = true;
}

// Mixamo-Bewegung (FBX, „Without Skin“ reicht) auf das VRM-Skelett übertragen. Gibt einen THREE.AnimationClip zurück.
// Nach dem offiziellen three-vrm-Beispiel „loadMixamoAnimation“ (MIT): Drehungen werden über die Ruhehaltungen umgerechnet,
// die Hüftbewegung auf die Beinlänge der Figur skaliert.
const MIXAMO = {
  mixamorigHips: "hips", mixamorigSpine: "spine", mixamorigSpine1: "chest", mixamorigSpine2: "upperChest", mixamorigNeck: "neck", mixamorigHead: "head",
  mixamorigLeftShoulder: "leftShoulder", mixamorigLeftArm: "leftUpperArm", mixamorigLeftForeArm: "leftLowerArm", mixamorigLeftHand: "leftHand",
  mixamorigLeftHandThumb1: "leftThumbMetacarpal", mixamorigLeftHandThumb2: "leftThumbProximal", mixamorigLeftHandThumb3: "leftThumbDistal",
  mixamorigLeftHandIndex1: "leftIndexProximal", mixamorigLeftHandIndex2: "leftIndexIntermediate", mixamorigLeftHandIndex3: "leftIndexDistal",
  mixamorigLeftHandMiddle1: "leftMiddleProximal", mixamorigLeftHandMiddle2: "leftMiddleIntermediate", mixamorigLeftHandMiddle3: "leftMiddleDistal",
  mixamorigLeftHandRing1: "leftRingProximal", mixamorigLeftHandRing2: "leftRingIntermediate", mixamorigLeftHandRing3: "leftRingDistal",
  mixamorigLeftHandPinky1: "leftLittleProximal", mixamorigLeftHandPinky2: "leftLittleIntermediate", mixamorigLeftHandPinky3: "leftLittleDistal",
  mixamorigRightShoulder: "rightShoulder", mixamorigRightArm: "rightUpperArm", mixamorigRightForeArm: "rightLowerArm", mixamorigRightHand: "rightHand",
  mixamorigRightHandThumb1: "rightThumbMetacarpal", mixamorigRightHandThumb2: "rightThumbProximal", mixamorigRightHandThumb3: "rightThumbDistal",
  mixamorigRightHandIndex1: "rightIndexProximal", mixamorigRightHandIndex2: "rightIndexIntermediate", mixamorigRightHandIndex3: "rightIndexDistal",
  mixamorigRightHandMiddle1: "rightMiddleProximal", mixamorigRightHandMiddle2: "rightMiddleIntermediate", mixamorigRightHandMiddle3: "rightMiddleDistal",
  mixamorigRightHandRing1: "rightRingProximal", mixamorigRightHandRing2: "rightRingIntermediate", mixamorigRightHandRing3: "rightRingDistal",
  mixamorigRightHandPinky1: "rightLittleProximal", mixamorigRightHandPinky2: "rightLittleIntermediate", mixamorigRightHandPinky3: "rightLittleDistal",
  mixamorigLeftUpLeg: "leftUpperLeg", mixamorigLeftLeg: "leftLowerLeg", mixamorigLeftFoot: "leftFoot", mixamorigLeftToeBase: "leftToes",
  mixamorigRightUpLeg: "rightUpperLeg", mixamorigRightLeg: "rightLowerLeg", mixamorigRightFoot: "rightFoot", mixamorigRightToeBase: "rightToes",
};
export async function ladeMixamo(url, vrm, { name } = {}) {
  const asset = await new FBXLoader().loadAsync(url);
  const clip = THREE.AnimationClip.findByName(asset.animations, "mixamo.com") ?? asset.animations[0];
  if (!clip) throw new Error(`${url}: keine Bewegung in der FBX-Datei`);
  const hueftKnoten = asset.getObjectByName("mixamorigHips"); if (!hueftKnoten) throw new Error(`${url}: kein Mixamo-Skelett (mixamorig:Hips fehlt)`);
  asset.updateMatrixWorld(true);
  const v = new THREE.Vector3(), restInv = new THREE.Quaternion(), elternRest = new THREE.Quaternion(), q = new THREE.Quaternion();
  // Hüfthöhe im Maßstab der Datei (Mixamo: cm). Die Drehung der Wurzel wird herausgerechnet (Mixamo: keine; Blender-Export: z oben → y oben).
  const elternQ = hueftKnoten.parent.getWorldQuaternion(new THREE.Quaternion()), bewegtHoehe = hueftKnoten.position.clone().applyQuaternion(elternQ).y;
  vrm.humanoid.resetNormalizedPose(); vrm.scene.updateMatrixWorld(true);
  const vrmHoehe = Math.abs(vrm.humanoid.getNormalizedBoneNode("hips").getWorldPosition(v).y - vrm.scene.getWorldPosition(new THREE.Vector3()).y) / (vrm.scene.scale.y || 1);
  const skala = vrmHoehe / (bewegtHoehe || 1), vrm0 = vrm.meta?.metaVersion === "0", spuren = [];
  for (const spur of clip.tracks) {
    const [rig, eigenschaft] = spur.name.split("."), vrmName = MIXAMO[rig], ziel = vrmName && vrm.humanoid.getNormalizedBoneNode(vrmName), quelle = asset.getObjectByName(rig);
    if (!ziel || !quelle) continue;
    quelle.getWorldQuaternion(restInv).invert(); quelle.parent.getWorldQuaternion(elternRest);
    if (spur instanceof THREE.QuaternionKeyframeTrack) {
      const w = spur.values.slice();
      for (let i = 0; i < w.length; i += 4) { q.fromArray(w, i).premultiply(elternRest).multiply(restInv); q.toArray(w, i); }
      spuren.push(new THREE.QuaternionKeyframeTrack(`${ziel.name}.${eigenschaft}`, spur.times, w.map((x, i) => (vrm0 && i % 2 === 0 ? -x : x))));
    } else if (spur instanceof THREE.VectorKeyframeTrack && eigenschaft === "position" && vrmName === "hips") {
      // Hüfte: Position in y-oben-Richtung drehen und auf die Beinlänge der Figur skalieren
      const w = new Float32Array(spur.values.length), p = new THREE.Vector3();
      for (let i = 0; i < w.length; i += 3) { p.fromArray(spur.values, i).applyQuaternion(elternQ).multiplyScalar(skala); if (vrm0) { p.x = -p.x; p.z = -p.z; } p.toArray(w, i); }
      spuren.push(new THREE.VectorKeyframeTrack(`${ziel.name}.${eigenschaft}`, spur.times, w));
    }
  }
  return new THREE.AnimationClip(name ?? url.split("/").pop().replace(/\.fbx$/i, ""), clip.duration, spuren);
}

// Bewegungen zu einer bestimmten Zeit zeigen (keine Uhr, jedes Bild einzeln berechenbar):
// V.spiele(vrm, [[clip, zeitInDerBewegung, gewicht = 1, schleife = false], …]). Mehrere Einträge werden gemischt (Gewichte).
// { stufen: 12 } = Anime-Takt: die Figur bewegt sich nur 12-mal pro Sekunde („on twos“), Kamera und Effekte bleiben flüssig.
export const stufe = (zeit, stufen) => (stufen ? Math.floor(zeit * stufen + 1e-6) / stufen : zeit);
export function spiele(vrm, liste, { stufen = 0 } = {}) {
  const z = vrm.__z; if (!z.mixer) z.mixer = new THREE.AnimationMixer(vrm.scene);
  vrm.humanoid.resetNormalizedPose(); z.mixer.stopAllAction();
  for (let [clip, zeit, gewicht = 1, schleife = false] of liste) {
    const a = z.mixer.clipAction(clip); a.reset(); a.setLoop(schleife ? THREE.LoopRepeat : THREE.LoopOnce, Infinity); a.clampWhenFinished = true;
    zeit = stufe(zeit, stufen); a.setEffectiveWeight(gewicht); a.play(); a.time = schleife ? ((zeit % clip.duration) + clip.duration) % clip.duration : Math.max(0, Math.min(clip.duration - 1e-4, zeit));
  }
  z.mixer.update(0);
}

// Pro Bild NACH Haltung/Bewegung/Gesicht/Blick aufrufen: überträgt alles auf das Modell. Haar- und Kleidphysik (Spring Bones)
// läuft in festen 1/60-s-Schritten mit; springt die Zeit (Standbild, neues Render-Stück, Schnitt), wird sie zurückgesetzt und
// 1 s mit der aktuellen Haltung vorgerechnet, damit Haare nicht in der Luft stehen.
export function bild(vrm, t, { physik = true } = {}) {
  const z = vrm.__z ?? (vrm.__z = { letzt: null, mixer: null }), schritt = 1 / 60;
  const fortlaufend = z.letzt !== null && t > z.letzt && t - z.letzt < 0.1;
  if (!physik || !vrm.springBoneManager) { vrm.update(fortlaufend ? t - z.letzt : 0); z.letzt = t; return; }
  if (!fortlaufend) { vrm.springBoneManager.reset(); for (let i = 0; i < 60; i++) vrm.update(schritt); }
  else { const n = Math.max(1, Math.round((t - z.letzt) / schritt)); for (let i = 0; i < n; i++) vrm.update((t - z.letzt) / n); }
  z.letzt = t;
}
