// Gemalte Hintergründe für den sauberen Anime-Look (Jonathan 25.12.: „alles machen“).
// Im Anime sind Hintergründe gemalt und die Figuren sauber davor. Zwei Wege:
//  1) panorama(): Rundum-Himmel aus einem gemalten Panorama (Poly Haven + block/malen.py), passt in jede Richtung.
//  2) platte():   ein Hintergrundbild (z. B. aus ChatGPT, Vorlage in 3D-FIGUREN.md) als gebogene Wand weit hinter der Szene.
//                 Mehrere Platten hintereinander (Himmel weit, Stadt mittel, Ruinen nah, PNG mit Transparenz) ergeben echte Tiefe beim Kameraschwenk.
//   const HG = await import("../hintergrund.js");
//   const himmel = await HG.panorama("../assets/gemalt/himmel_feuer.jpg", { drehung: 1.2 });
//   sh(…, (t) => { himmel.an(Wt); … });          // pro Bild (die Engine setzt den Himmel sonst zurück)
//   await HG.platte(Wt, "../hintergruende/stadt.png", { mitte: A(0, 0, 0), radius: 150, richtung: Math.PI, breite: 1.4 });
import * as THREE from "three";

const lade = (url) => new THREE.TextureLoader().loadAsync(url).then((t) => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; });

// drehung: Panorama um die Hochachse drehen (Radiant), hell: Helligkeit des Himmels (1 = wie gemalt)
export async function panorama(url, { drehung = 0, hell = 1 } = {}) {
  const t = await lade(url); t.mapping = THREE.EquirectangularReflectionMapping;
  return { textur: t, an: (Wt) => { Wt.himmel.visible = false; Wt.scene.background = t; Wt.scene.backgroundRotation.set(0, drehung, 0); Wt.scene.backgroundIntensity = hell; } };
}

// Hintergrundplatte: Ausschnitt einer Zylinderwand um „mitte“, Bildmitte in Richtung „richtung“ (Radiant, 0 = +z, π/2 = +x),
// „breite“ = Öffnungswinkel. Höhe folgt dem Bildformat, „unten“ = Höhe der Unterkante (etwas unter dem Boden, damit kein Spalt bleibt).
// Farben werden nicht von Licht, Nebel oder Tonung verändert – die Platte sieht aus wie gemalt.
export async function platte(Wt, url, { mitte = new THREE.Vector3(), radius = 150, richtung = 0, breite = 1.4, unten = -3, hell = 1, transparent = true } = {}) {
  const t = await lade(url); t.wrapS = THREE.RepeatWrapping; t.repeat.x = -1;   // von innen gesehen sonst spiegelverkehrt
  const hoehe = radius * breite * t.image.height / t.image.width;
  const g = new THREE.CylinderGeometry(radius, radius, hoehe, 64, 1, true, richtung - breite / 2, breite);
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: t, side: THREE.BackSide, fog: false, toneMapped: false, transparent, alphaTest: transparent ? 0.02 : 0, color: new THREE.Color(hell, hell, hell) }));
  m.position.set(mitte.x, mitte.y + unten + hoehe / 2, mitte.z); m.userData.ohneSchatten = true; m.renderOrder = -1;
  Wt.scene.add(m); return m;
}
