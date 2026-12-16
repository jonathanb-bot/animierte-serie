// Dschungel bei Cu Chi (16.12., Folge 17 „Der Tunnel“, Geschichte #51 – Vietnamkrieg 1966, nur Verstecke und Tricks, keine Gewalt).
//   DSCHUNGEL  Außenset bei (−2000, 0, 2600): Waldboden 300 × 300, Trampelpfad längs z (x −2…2, z −80…30), dichter Dschungel aus Palmen und
//              Büschen, Versteck-Busch mit getarnter Holzklappe (Laub) bei (7, 0, −4) (`luke`, userData.setze(0…1)), Termitenhügel mit Luftloch
//              bei (−9, 0, −16) (`termite`), Dorf mit Stelzenhütten hinten (z ≈ −50), Fluss vorn (Ufer z 34, Wasser y 0,1 bis z 100, Schilf),
//              Gegenufer mit Palmen ab z 100. DSCHUNGEL.pos(x, y, z), DSCHUNGEL.FLUSS_Z = 34. Freie Flächen: Pfad, Ufer (z 26…34), Lichtung am Versteck.
import { THREE, scene } from "./welt.js";
import * as O from "./objekte.js";
const mat = (c, r = 0.8, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
const zufall = (s = 1) => () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
const canvasTex = (w, h, fn, rep) => { const c = document.createElement("canvas"); c.width = w; c.height = h; fn(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); return t; };
const bodenTex = (grund, flecken, rep, saat) => canvasTex(256, 256, (x, w, h) => { const r = zufall(saat); x.fillStyle = grund; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 90; i++) { x.fillStyle = flecken[i % flecken.length]; x.globalAlpha = 0.25 + r() * 0.3; x.beginPath(); x.ellipse(r() * w, r() * h, 6 + r() * 18, 4 + r() * 10, r() * 3, 0, 7); x.fill(); } x.globalAlpha = 1; }, rep);

export const DSCHUNGEL = (() => {
  const g = new THREE.Group(); g.position.set(-2000, 0, 2600); scene.add(g); const R = { g, FLUSS_Z: 34 }; const r = zufall(17);
  const boden = new THREE.Mesh(new THREE.PlaneGeometry(300, 300).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: bodenTex("#3e6a2a", ["#2e5a22", "#5a7a2e", "#6a5a32", "#4a7a34"], [40, 40], 5), roughness: 0.97 }));
  boden.position.y = 0.04; g.add(boden);
  const pfad = new THREE.Mesh(new THREE.PlaneGeometry(4.2, 110).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: bodenTex("#7a5a36", ["#6a4a2a", "#8a6a42", "#5a4a2e"], [1, 26], 8), roughness: 0.97 }));
  pfad.position.set(0, 0.06, -25); g.add(pfad);
  const ufer = new THREE.Mesh(new THREE.PlaneGeometry(300, 8).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: bodenTex("#6a5232", ["#5a4428", "#7a6040", "#4a3a22"], [40, 1], 9), roughness: 0.97 }));
  ufer.position.set(0, 0.07, 31); g.add(ufer);
  const wasser = new THREE.Mesh(new THREE.PlaneGeometry(300, 66).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: "#1e4a70", roughness: 0.12, metalness: 0.15, emissive: "#06182a", emissiveIntensity: 0.5 }));
  wasser.position.set(0, 0.12, 67); g.add(wasser); R.wasser = wasser;
  // Versteck: Holzklappe mit Laub, Büsche im Ring drumherum (Lichtung r ≈ 3 frei)
  const LUKE = new THREE.Vector3(7, 0, -4); R.LUKE = LUKE;
  const luke = O.falltuer({ breite: 2.6, tiefe: 2.6, offen: 0, laub: true }); luke.position.set(LUKE.x, 0.05, LUKE.z); luke.rotation.y = Math.PI / 2; g.add(luke); R.luke = luke;
  // Lücke im Ring zum Pfad hin (−x), damit ich zwischen den Büschen hindurch hineinspringe, ohne in einem Busch zu stecken (#46)
  R.ring = []; [0, 0.75, 1.5, -0.75, -1.5, 2.25, -2.25].forEach((a, i) => { const b = O.baum({ art: "busch", groesse: 1.0 + r() * 0.35, krone: ["#3a8a3a", "#2a7a3a", "#4a9a3a"][i % 3], saat: 40 + i }); b.position.set(LUKE.x + Math.cos(a) * 5.0, 0.04, LUKE.z + Math.sin(a) * 5.0); g.add(b); R.ring.push(b); });   // R.ring: für „heute“ ausblenden (Museum, Platz gerodet)
  const termite = O.termitenhuegel(); termite.position.set(-9, 0.04, -16); termite.rotation.y = 0.5; g.add(termite); R.termite = termite;
  // Dschungel: Palmen und Büsche, frei bleiben Pfad, Versteck, Termitenhügel, Ufer, Dorfplatz
  const frei = (x, z) => Math.abs(x) < 4.5 || Math.hypot(x - LUKE.x, z - LUKE.z) < 6.6 || Math.hypot(x + 9, z + 16) < 4 || z > 25 || (z < -38 && z > -62 && x > -34 && x < 28);
  for (let i = 0; i < 90; i++) { const x = -80 + r() * 160, z = -90 + r() * 114; if (frei(x, z)) continue;
    const p = O.palme({ hoehe: 8 + r() * 7, saat: 60 + i }); p.position.set(x, 0.04, z); p.rotation.y = r() * 6; g.add(p); }
  for (let i = 0; i < 130; i++) { const x = -80 + r() * 160, z = -90 + r() * 114; if (frei(x, z)) continue;
    const b = O.baum({ art: i % 5 ? "busch" : "rund", groesse: 0.8 + r() * 0.7, krone: ["#3a8a3a", "#2a7a3a", "#4a9a3a", "#2e6a30"][i % 4], saat: 200 + i }); b.position.set(x, 0.04, z); g.add(b); }
  // Dorf hinten
  for (const [x, z, ry, s] of [[-24, -48, 0.2, 3], [-8, -56, -0.1, 5], [14, -50, -0.3, 7]]) { const h = O.stelzenhuette({ saat: s }); h.position.set(x, 0.04, z); h.rotation.y = ry; g.add(h); }
  // Schilf am Ufer, Gegenufer mit Palmen
  for (let i = 0; i < 90; i++) { const x = -60 + r() * 120, z = 32.5 + r() * 2.5, h = 1.4 + r() * 1.6; if (Math.abs(x) < 3) continue;
    const s = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.07, h, 5), mat(i % 2 ? "#6a8a3a" : "#8a9a4a", 0.9)); s.position.set(x, h / 2, z); s.rotation.z = (r() - 0.5) * 0.3; g.add(s); }
  const gegen = new THREE.Mesh(new THREE.PlaneGeometry(300, 60).rotateX(-Math.PI / 2), mat("#2e5022", 0.97)); gegen.position.set(0, 0.16, 130); g.add(gegen);
  for (let i = 0; i < 40; i++) { const x = -100 + r() * 200, z = 101 + r() * 30; const p = i % 3 ? O.palme({ hoehe: 9 + r() * 6, saat: 500 + i }) : O.baum({ art: "busch", groesse: 1.2 + r() * 0.6, krone: "#2a6a30", saat: 600 + i }); p.position.set(x, 0.16, z); g.add(p); }
  R.pos = (x, y, z) => new THREE.Vector3(g.position.x + x, g.position.y + y, g.position.z + z);
  return R; })();
