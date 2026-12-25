// Anime-Endkampf (Jonathan 24.12.: „nur mit 3D-Figuren, ohne Stimmen, Anime-Kampfszene, ultrarealistisch – damit ich schauen kann, ob du das gut kannst“).
// Kein 1:1-Nachbau einer fremden Serie: eigene Figuren (silberhaariger Schwertkämpfer, riesiger Lava-Dämon) und eigene Choreografie im Stil eines Anime-Endkampfs.
// Querformat, ~37,6 s, keine Untertitel, Ton = Musik + Geräusche (tonspur.py). Zeiten der Abschnitte: plan.py.
import * as B from "../folge.js";
await B.laden(); const { DAUER } = B.F;
const S = await import("../bausteine.js"); const K = await import("./kampf.js");
const { V, sh, kamera, Wt, THREE } = B; const CAM = Wt.cam, ease = B.ease, eio = B.easeIO, kl = (x) => Math.max(0, Math.min(1, x)), an = (t, a, b) => kl((t - a) / (b - a));

// =================== WELT, FIGUREN, EFFEKTE ===================
const AR = K.arena(24000, -24000), A = AR.A;
const HELD = K.kaempfer(), DAE = K.daemon(); Wt.scene.add(HELD.g, DAE.g);
Wt.scene.environment = K.umgebung(); const ATM = K.atmosphaere(); Wt.renderer.toneMappingExposure = 1.32;   // etwas heller, sonst säuft die Nacht ab
const STAUB = K.wolke(40, { farbe: "#4e454e" }), DAMPF = K.wolke(16, { farbe: "#b8a8a8" }), FEUER = K.wolke(36, { farbe: "#ff7a2a", add: true }), AURA = K.wolke(40, { farbe: "#5ae8ff", add: true }), BLITZ = K.wolke(3, { farbe: "#ffffff", add: true, tiefe: false });
const SCHWEIF = K.schweif(44), STREIF = K.schweif(30), RING = K.ring("#ffcf9a"), RING2 = K.ring("#8af4ff"), BODENRING = K.ring("#5ae8ff");
const steinMat = std_({ color: "#4a4650", roughness: 0.9 }); function std_(o) { return new THREE.MeshStandardMaterial({ roughness: 0.8, ...o }); }
const TRUEMMER = K.teilchen(70, new THREE.DodecahedronGeometry(0.5, 0), steinMat), FUNKEN = K.teilchen(90, new THREE.BoxGeometry(0.04, 0.04, 0.5), new THREE.MeshBasicMaterial({ color: "#ffe3a0", fog: false }));
FUNKEN.im.userData.ohneSchatten = true;
const RISSE = Array.from({ length: 12 }, () => { const m = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.02, 1), new THREE.MeshBasicMaterial({ color: "#7af2ff", transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); m.visible = false; Wt.scene.add(m); return m; });
const LICHTLINIE = (() => { const m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: "#eaffff", fog: false })); m.visible = false; Wt.scene.add(m); return m; })();
// Hornspitze (bricht ab) und äußeres Stück des Großschwerts (bricht ab) als lose Teile
const HORNSTUECK = (() => { const g = new THREE.Group(); const m = DAE.M.horn; for (let k = 0; k < 3; k++) { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.06 - k * 0.012, 0.07 - k * 0.012, 0.26, 10), m); c.position.y = k * 0.24; c.rotation.x = -0.2 * k; g.add(c); } const sp = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.24, 8), m); sp.position.y = 0.8; g.add(sp); g.scale.setScalar(DAE.S); g.visible = false; Wt.scene.add(g); return g; })();
const KLINGENSTUECK = (() => { const g = new THREE.Group(); const b = new THREE.Mesh(new THREE.BoxGeometry(0.09, 2.2, 0.5), DAE.M.klinge); b.position.y = 1.1; g.add(b); const r = new THREE.Mesh(new THREE.BoxGeometry(0.1, 2.0, 0.06), DAE.M.rune); r.position.y = 1.0; g.add(r); g.scale.setScalar(DAE.S); g.visible = false; Wt.scene.add(g); return g; })();
const KLINGE_REST = (() => { const b = new THREE.Mesh(new THREE.BoxGeometry(0.09, 2.2, 0.5), DAE.M.klinge); b.position.y = 1.5; b.visible = false; DAE.schwert.add(b); return b; })();
const HAELFTEN = [], ZERB = K.zerbersten(DAE);   // nach dem Klingenrest, damit der Klon ihn auch hat
const UE = K.ueberlagerung();
const swLicht = new THREE.PointLight("#5ae8ff", 0, 18, 1.6), lavaLicht = new THREE.PointLight("#ff5a20", 0, 90, 1.4), blitzLicht = new THREE.PointLight("#ffffff", 0, 120, 1.2); Wt.scene.add(swLicht, lavaLicht, blitzLicht);
Wt.schattenAn(); Object.assign(Wt.key.shadow.camera, { left: -80, right: 80, top: 80, bottom: -80, far: 320 }); Wt.key.shadow.camera.updateProjectionMatrix();
const MOND = V(-0.12, 0.25, -0.96).normalize();
const licht = (ziel, { key = 1.0, rim = 1.0, hemi = 0.5, nebel = 0.0055 } = {}) => { Wt.himmel.visible = false; Wt.boden.visible = false; Wt.hemi.intensity = hemi; Wt.hemi.color.set("#545a90"); Wt.hemi.groundColor.set("#2a1418"); Wt.mondLicht.intensity = 0;
  Wt.key.color.set("#ff8f6e"); Wt.key.intensity = 2.2 * key; Wt.key.target.position.copy(ziel); Wt.key.position.copy(ziel).add(MOND.clone().multiplyScalar(140));
  Wt.rim.color.set("#86acff"); Wt.rim.intensity = 2.1 * rim; Wt.rim.target.position.copy(ziel); Wt.rim.position.copy(ziel).add(V(55, 40, 85)); Wt.scene.fog.color.set("#1d1222"); Wt.scene.fog.density = nebel; };
const kam = (q, a, b, za, zb, fov) => { kamera.fahrt(q, a, b, za, zb, fov); };

// =================== HALTUNGEN ===================
const H = {
  stehen: { armL: { seit: 0.14, ell: 0.2 }, armR: { seit: 0.14, ell: 0.2 } },
  gehen: (ph, w = 1) => ({ huefte: [0.04, 0.08 * Math.sin(ph) * w, 0], bauch: [0, -0.06 * Math.sin(ph) * w, 0], tief: 0.02 * Math.abs(Math.sin(ph)) * w,
    beinL: { vor: 0.42 * Math.sin(ph) * w, knie: 0.15 + 0.55 * Math.max(0, Math.sin(ph + 1.3)) * w }, beinR: { vor: -0.42 * Math.sin(ph) * w, knie: 0.15 + 0.55 * Math.max(0, Math.sin(ph + 1.3 + Math.PI)) * w },
    armL: { vor: -0.28 * Math.sin(ph) * w, seit: 0.12, ell: 0.25 }, armR: { vor: 0.28 * Math.sin(ph) * w, seit: 0.12, ell: 0.25 } }),
  rennen: (ph) => ({ huefte: [0.35, 0.1 * Math.sin(ph), 0], bauch: [0.15, 0, 0], kopf: [-0.25, 0, 0], tief: 0.08 + 0.04 * Math.abs(Math.sin(ph)),
    beinL: { vor: 0.95 * Math.sin(ph), knie: 0.3 + 1.2 * Math.max(0, Math.sin(ph + 1.4)) }, beinR: { vor: -0.95 * Math.sin(ph), knie: 0.3 + 1.2 * Math.max(0, Math.sin(ph + 1.4 + Math.PI)) },
    armL: { vor: -0.8 * Math.sin(ph), seit: 0.2, ell: 1.2 }, armR: { vor: -0.4, seit: 0.55, ell: 0.3, hand: [0.4, 0, 0] } }),
  bereit: { huefte: [0.12, 0.55, 0], bauch: [0.05, -0.15, 0], brust: [0, -0.2, 0], kopf: [0, -0.35, 0], tief: 0.13, beinL: { vor: 0.55, seit: 0.2, knie: 0.75, fuss: -0.2 }, beinR: { vor: -0.45, seit: 0.12, knie: 0.45 },
    armR: { vor: 0.55, seit: 0.55, ell: 0.35, hand: [0.9, 0, 0] }, armL: { vor: 0.5, seit: 0.25, ell: 1.1 } },
  ziehen: { huefte: [0.1, -0.35, 0], brust: [0.05, -0.3, 0], kopf: [0.1, 0.4, 0], tief: 0.08, armR: { vor: 0.85, seit: -0.55, ell: 1.35, dreh: 0.4 }, armL: { vor: 0.35, seit: 0.1, ell: 1.3 }, beinL: { vor: 0.3, knie: 0.35 }, beinR: { vor: -0.2, knie: 0.2 } },
  ansturm: { huefte: [0.65, 0, 0], bauch: [0.2, 0, 0], kopf: [-0.45, 0, 0], tief: 0.22, beinL: { vor: 1.15, knie: 0.9, fuss: -0.3 }, beinR: { vor: -0.75, knie: 0.6 }, armR: { vor: -0.75, seit: 0.45, ell: 0.15, hand: [0.6, 0, 0] }, armL: { vor: 0.6, seit: 0.3, ell: 0.9 } },
  sprung: { huefte: [0.3, 0, 0], kopf: [-0.2, 0, 0], beinL: { vor: 1.4, knie: 2.0 }, beinR: { vor: 0.9, knie: 1.7 }, armR: { vor: 2.2, seit: 0.35, ell: 0.25, hand: [1.0, 0, 0] }, armL: { vor: 0.3, seit: 1.0, ell: 0.6 } },
  hieb: { huefte: [0.45, 0, 0.15], bauch: [0.3, 0, 0], kopf: [-0.3, 0, 0], beinL: { vor: 0.9, knie: 1.4 }, beinR: { vor: -0.3, knie: 1.0 }, armR: { vor: 0.3, seit: 1.25, ell: 0.05, hand: [1.4, 0, 0] }, armL: { vor: -0.2, seit: 1.1, ell: 0.3 } },
  getroffen: { huefte: [-0.5, 0, 0.4], bauch: [-0.3, 0, 0], kopf: [-0.4, 0, 0.3], beinL: { vor: 0.9, knie: 1.0 }, beinR: { vor: 0.4, knie: 0.6 }, armR: { vor: 1.4, seit: 0.9, ell: 0.5, hand: [0.6, 0, 0] }, armL: { vor: 1.6, seit: 1.2, ell: 0.6 } },
  knien: { huefte: [0.25, 0.15, 0], bauch: [0.25, 0, 0], brust: [0.1, 0, 0], kopf: [0.35, 0, 0], tief: 0.47, beinL: { vor: 1.45, seit: 0.1, knie: 1.5, fuss: -0.05 }, beinR: { vor: 0.15, seit: 0.12, knie: 1.75, fuss: 0.6 },
    armR: { vor: 0.75, seit: 0.15, ell: 0.35, hand: [0.75, 0, 0] }, armL: { vor: 0.65, seit: 0.05, ell: 1.5 } },
  aura: { huefte: [0, 0.2, 0], brust: [-0.15, 0, 0], kopf: [-0.12, 0, 0], tief: 0.06, beinL: { vor: 0.3, seit: 0.25, knie: 0.3 }, beinR: { vor: -0.25, seit: 0.25, knie: 0.25 }, armR: { vor: 0.2, seit: 0.75, ell: 0.15, hand: [1.0, 0, 0] }, armL: { vor: 0.1, seit: 0.75, ell: 0.2 } },
  aufwaerts: { huefte: [-0.2, 0, 0], brust: [-0.35, 0, 0], kopf: [-0.5, 0, 0], beinL: { vor: 0.4, knie: 0.9 }, beinR: { vor: -0.3, knie: 0.6 }, armR: { vor: 3.0, seit: 0.15, ell: 0.0, hand: [1.5, 0, 0] }, armL: { vor: 2.7, seit: -0.1, ell: 0.2 } },
  landeknie: { huefte: [0.3, 0, 0], bauch: [0.2, 0, 0], kopf: [0.15, 0, 0], tief: 0.5, beinL: { vor: 1.5, knie: 1.75, fuss: -0.3 }, beinR: { vor: -0.25, seit: 0.1, knie: 2.1, fuss: 0.4 }, armR: { vor: 0.3, seit: 1.0, ell: 0.1, hand: [1.2, 0, 0] }, armL: { vor: 0.5, seit: 0.4, ell: 0.6 } },
  wegstecken: { huefte: [0, -0.25, 0], brust: [0, -0.25, 0], kopf: [0.15, 0.3, 0], armR: { vor: 0.75, seit: -0.5, ell: 1.4, dreh: 0.4 }, armL: { vor: 0.3, seit: 0.05, ell: 1.3 } },
};
const DH = {
  stehen: (t) => ({ brust: [0.05 + 0.02 * Math.sin(t * 1.4), 0, 0], kopf: [0.25, 0, 0], armL: { seit: 0.22, ell: 0.35 }, armR: { vor: 0.25, seit: 0.2, ell: 0.45, hand: [0.92, 0, 0] }, beinL: { vor: 0.1, seit: 0.12, knie: 0.12 }, beinR: { vor: -0.1, seit: 0.12, knie: 0.1 } }),
  kopfhoch: (t) => ({ brust: [-0.08, 0, 0], kopf: [-0.18, 0, 0], armL: { seit: 0.3, ell: 0.4 }, armR: { vor: 0.25, seit: 0.25, ell: 0.45, hand: [0.92, 0, 0] }, beinL: { vor: 0.1, seit: 0.12, knie: 0.12 }, beinR: { vor: -0.1, seit: 0.12, knie: 0.1 } }),
  ausholen: { huefte: [-0.1, -0.3, 0], brust: [-0.25, -0.3, 0], kopf: [0.1, 0.2, 0], armR: { vor: 2.85, seit: 0.35, ell: 0.9, hand: [0.9, 0, 0] }, armL: { vor: 0.5, seit: 0.5, ell: 0.6 }, beinL: { vor: 0.35, seit: 0.15, knie: 0.3 }, beinR: { vor: -0.3, seit: 0.15, knie: 0.2 } },
  schlag: { huefte: [0.35, 0.2, 0], bauch: [0.3, 0, 0], brust: [0.25, 0.15, 0], kopf: [-0.2, 0, 0], tief: 0.12, armR: { vor: 1.25, seit: 0.1, ell: 0.05, hand: [1.57, 0, 0] }, armL: { vor: 0.3, seit: 0.6, ell: 0.5 }, beinL: { vor: 0.7, seit: 0.15, knie: 0.9 }, beinR: { vor: -0.45, seit: 0.15, knie: 0.4 } },
  bruellen: { huefte: [-0.05, 0, 0], brust: [-0.25, 0, 0], hals: [-0.08, 0, 0], kopf: [-0.18, 0, 0], armL: { vor: 0.6, seit: 0.9, ell: 0.9 }, armR: { vor: 0.6, seit: 0.6, ell: 0.6, hand: [0.8, 0, 0] }, beinL: { vor: 0.2, seit: 0.15, knie: 0.2 }, beinR: { vor: -0.2, seit: 0.15, knie: 0.2 } },
  rueckhand: { huefte: [0.1, 0.6, 0], brust: [0.1, 0.4, 0], kopf: [0, 0.3, 0], armL: { vor: 1.4, seit: -0.6, ell: 0.2, dreh: 0.4 }, armR: { vor: 0.4, seit: 0.5, ell: 0.6, hand: [0.6, 0, 0] }, beinL: { vor: 0.2, seit: 0.15, knie: 0.2 }, beinR: { vor: -0.2, seit: 0.15, knie: 0.2 } },
};
// Riesen-Klinge so stellen, dass ihre Spitze (oder Mitte) einen Punkt trifft: Dämon verschieben
const dTreffe = (pose, ziel, punkt = DAE.spitze, ry = 0) => { DAE.g.position.set(0, 0, 0); DAE.g.rotation.y = ry; K.haltung(DAE, pose); const p = K.weltPos(punkt); DAE.g.position.set(ziel.x - p.x, 0, ziel.z - p.z); return ziel.y - p.y; };

// =================== GEMEINSAMES ===================
const PH = A(1.5, 0, 38), PD = A(0, 0, -12);
const welt = (t, ziel, o = {}) => { AR.an(t, CAM); licht(ziel, o); ATM.setze(t, A(0, 0, 14), { weite: 80, ...(o.atm ?? {}) }); AR.an(t, CAM); };
const held = (p, ry, h, t, wind = 0.5, vor = 0) => { HELD.g.visible = true; HELD.g.position.copy(p); HELD.g.rotation.set(0, ry, 0); K.haltung(HELD, h); HELD.wehen(t, wind, vor); };
const daem = (p, ry, h, t) => { DAE.g.visible = true; DAE.g.position.copy(p); DAE.g.rotation.y = ry; K.haltung(DAE, h); DAE.wehen(t, 0.4); };
const glanzSw = (st) => { const p = K.weltPos(HELD.spitze).lerp(K.weltPos(HELD.heft), 0.5); swLicht.position.copy(p); swLicht.intensity = st; };
const ballistisch = (p0, v, tt, g = 26) => p0.clone().add(v.clone().multiplyScalar(tt)).add(V(0, -0.5 * g * tt * tt, 0));
const truemmer = (t, t0, p, kraft = 1, n = 50) => { const u = t - t0; if (u < 0 || u > 2.2) { TRUEMMER.setze([]); return; } const r = K_r(7), L = [];
  for (let i = 0; i < n; i++) { const a = r() * 6.28, v = V(Math.cos(a) * (4 + r() * 10), 7 + r() * 16, Math.sin(a) * (4 + r() * 10)).multiplyScalar(kraft); const q = ballistisch(p, v, u); q.y = Math.max(0.3, q.y); L.push({ p: q, s: (0.4 + r() * 1.3) * kraft, rx: u * 5 + i, ry: u * 3 + i }); } TRUEMMER.setze(L); };
const funken = (t, t0, p, kraft = 1, dauer = 0.7, n = 70) => { const u = t - t0; if (u < 0 || u > dauer) { FUNKEN.setze([]); return; } const r = K_r(13), L = [], e = 1 - u / dauer;
  for (let i = 0; i < n; i++) { const d = V(r() - 0.5, r() * 0.8 + 0.1, r() - 0.5).normalize(), sp = (10 + r() * 22) * kraft, q = ballistisch(p, d.clone().multiplyScalar(sp), u, 18), dir = d.clone().multiplyScalar(sp).add(V(0, -18 * u, 0)).normalize();
    L.push({ p: q, q: new THREE.Quaternion().setFromUnitVectors(V(0, 0, 1), dir), sv: V(1, 1, 0.6 + 2 * e) }); } FUNKEN.setze(L); };
const staub = (t, t0, p, gr = 1, dauer = 1.6) => { const u = (t - t0) / dauer; if (u < 0 || u > 1) return null; const r = K_r(3); return Array.from({ length: 26 }, (_, i) => { const a = i * 0.47 + r(), d = gr * (2 + 14 * ease(u) * (0.5 + r())); return { p: p.clone().add(V(Math.cos(a) * d, 1 + gr * (1 + r() * 5) * u, Math.sin(a) * d)), s: gr * (5 + 10 * u + r() * 4), o: 0.55 * (1 - u) }; }); };
function K_r(s) { return ((sd) => () => ((sd = (sd * 16807) % 2147483647) / 2147483647))(s); }
const strahlen = (t, st, p) => { if (st <= 0.01) return; const q = p.clone().project(CAM); UE.linien(t, st, (q.x * 0.5 + 0.5) * 1920, (0.5 - q.y * 0.5) * 1080); };

// =================== EINSTELLUNGEN ===================
// 1) Ruinenplatz, roter Mond: ich komme ins Bild (von hinten), der Dämon steht reglos, atmet
sh(3.4, (t) => { const p = PH.clone().add(V(0.4, 0, 6 - 1.9 * t)); welt(t, A(0, 12, 12), { key: 1.5, rim: 1.6, hemi: 0.95 }); held(p, Math.PI, H.gehen(t * 4.2, 0.9), t, 0.7); HELD.leuchten(0.2, 0.15);
  daem(PD, 0, DH.stehen(t), t); DAE.glut(0.15, 1.6 + 0.3 * Math.sin(t * 2)); kam(eio(t / 3.4), A(6, 1.6, 58), A(5.2, 2.2, 53.5), A(0, 15, -12), A(0, 16, -12), 48); });
// 2) Der Dämon hebt den Kopf, die Augen glühen auf, Dampf aus dem Maul
sh(5.2, (t) => { const u = ease(an(t, 3.5, 4.8)); welt(t, PD.clone().add(V(0, 30, 0)), { key: 1.2 }); daem(PD, 0, K.mische(DH.stehen(t), DH.kopfhoch(t), u), t); DAE.glut(0.2 + 3.8 * an(t, 4.2, 4.7), 1.8 + 0.8 * u); held(PH, Math.PI, H.stehen, t);
  const kp = K.weltPos(DAE.J.kopf); DAMPF.setze(Array.from({ length: 10 }, (_, i) => { const s = ((t * 0.7 + i * 0.13) % 1); return { p: kp.clone().add(V((i % 3 - 1) * 0.8, 1.2 - 1.5 * s, 3.2 + 3 * s)), s: 2 + 5 * s, o: 0.25 * (1 - s) * an(t, 3.8, 4.4) }; }));
  lavaLicht.position.copy(kp).add(V(0, -2, 7)); lavaLicht.intensity = 90 * an(t, 4.2, 4.7); kam(eio(an(t, 3.4, 5.2)) * 0.4, kp.clone().add(V(-10, -12, 26)), kp.clone().add(V(-9, -11, 23)), kp.clone().add(V(0, -1, 0)), kp.clone().add(V(0, -0.5, 0)), 44); });
// 3) Mein Gesicht ganz nah: die Augen leuchten auf, Haare und Mantel im Wind
sh(6.6, (t) => { welt(t, PH, { key: 0.55, rim: 1.4 }); held(PH, Math.PI, H.stehen, t, 0.8); HELD.leuchten(0.25 + 2.2 * an(t, 5.55, 5.9), 0.2); daem(PD, 0, DH.kopfhoch(t), t); DAE.glut(4, 2.6);
  const kp = K.weltPos(HELD.J.kopf).add(V(0, 0.3, 0)); kam(eio(an(t, 5.2, 6.6)), kp.clone().add(V(0.35, 0.02, -1.55)), kp.clone().add(V(0.3, 0.02, -1.25)), kp, kp, 30); });
// 4) Schwert ziehen: Klinge gleitet aus der Scheide, die Schneide leuchtet
sh(7.8, (t) => { const u = an(t, 6.75, 7.5); welt(t, PH, { key: 0.9, rim: 1.5, hemi: 0.7 }); held(PH, Math.PI, K.mische(H.stehen, H.ziehen, ease(an(t, 6.6, 6.85))), t, 0.8); HELD.leuchten(2.2, 0.3 + 2.4 * u);
  HELD.schwertIn("scheide", ease(u) * 0.9); glanzSw(7 * u); const hu = K.weltPos(HELD.J.huefte), ko = K.weltPos(HELD.J.kopf), L4 = hu.distanceTo(ko), tg = hu.clone().lerp(ko, 0.42);
  kam(eio(an(t, 6.6, 7.8)), tg.clone().add(V(-0.38, -0.05, -1).multiplyScalar(L4 * 3.3)), tg.clone().add(V(-0.32, -0.08, -1).multiplyScalar(L4 * 2.8)), tg, tg.clone().add(V(0, L4 * 0.05, 0)), 36); });
// 5) Totale von der Seite: der Dämon holt aus und schlägt zu, ich stehe bereit
const T5 = 7.8, T6 = 9.6, SCHLAG = PH.clone();
sh(T6, (t) => { welt(t, A(0, 14, 14), { key: 1.1 }); HELD.schwertIn("hand"); held(PH, Math.PI, H.bereit, t, 0.7); HELD.leuchten(2.2, 2.4); glanzSw(25);
  const u1 = ease(an(t, T5, T5 + 1.0)), u2 = ease(an(t, T5 + 1.25, T6)); const pose = u2 > 0 ? K.mische(DH.ausholen, DH.schlag, u2) : K.mische(DH.stehen(t), DH.ausholen, u1);
  const dz = dTreffe(DH.schlag, SCHLAG.clone().add(V(0, 1, 0))); const pos = DAE.g.position.clone(); daem(pos, 0, pose, t); DAE.glut(4, 2.6);
  FEUER.setze(u2 > 0 ? Array.from({ length: 14 }, (_, i) => ({ p: K.weltPos(DAE.mitte).lerp(K.weltPos(DAE.spitze), i / 13), s: 3 + (i % 3), o: 0.5 * u2 })) : []);
  kam(eio(an(t, T5, T6)) * 0.3, PH.clone().add(V(4.5, 2.2, 9)), PH.clone().add(V(4.2, 2.0, 8)), A(0, 24, -8), A(0, 21, -6), 62); });
// 6) Einschlag: die Klinge kracht in den Boden, ich bin schon weg (blauer Streif, Speedlines)
const AUSW = PH.clone().add(V(12, 0, -5));
sh(10.8, (t) => { const d = t - T6; welt(t, SCHLAG, { key: 1.1, hemi: 0.7 }); HELD.schwertIn("hand"); const u = ease(kl(d / 0.22)); const p = PH.clone().lerp(AUSW, u);
  held(p, Math.PI - 1.2 * (1 - u), u < 1 ? H.ansturm : H.bereit, t, 1.4); HELD.leuchten(2.2, 2.4); glanzSw(25);
  dTreffe(DH.schlag, SCHLAG.clone().add(V(0, 1, 0))); daem(DAE.g.position.clone(), 0, DH.schlag, t); DAE.glut(4, 2.8);
  RING.setze(SCHLAG.clone().add(V(0, 0.3, 0)), 4 + 40 * ease(kl(d / 0.8)), 0.55 * (1 - kl(d / 0.8))); truemmer(t, T6, SCHLAG, 1.0); const st = staub(t, T6, SCHLAG, 1.2); STAUB.setze(st ?? []);
  const sv = an(t, T6, T6 + 0.22); if (sv > 0 && d < 0.6) { const a0 = PH.clone().add(V(0, 2.2, 0)), dirS = AUSW.clone().sub(PH).normalize(); STREIF.setze(a0.clone().lerp(AUSW.clone().add(V(0, 2.2, 0)), 0.5), dirS, V(0, 1, 0), -0.0, 0.0, 0, 0, 0); }
  Wt.grade.uniforms.uFlash.value = 0.035 * Math.max(0, 1 - d / 0.12);
  kam(0, PH.clone().add(V(5, 1.8, 14)), PH.clone().add(V(5, 1.8, 14)), PH.clone().add(V(6, 4, -6)), PH.clone().add(V(6, 4, -6)), 52); UE.leeren(); strahlen(t, d < 0.35 ? 1 - d / 0.35 : 0, p.clone().add(V(0, 2.3, 0))); });
// 7) Ich renne die Klinge und den Arm hinauf (Kamera fährt seitlich mit)
const T7 = 10.8, T8 = 12.6;
const armPfad = () => { dTreffe(DH.schlag, SCHLAG.clone().add(V(0, 1, 0))); K.haltung(DAE, DH.schlag); return [K.weltPos(DAE.spitze), K.weltPos(DAE.mitte), K.weltPos(DAE.J.handR), K.weltPos(DAE.J.uaR), K.weltPos(DAE.J.oaR).add(V(0, 3, 0))]; };
const aufPfad = (P, u) => { const L = []; let ges = 0; for (let i = 0; i < P.length - 1; i++) { const l = P[i].distanceTo(P[i + 1]); L.push(l); ges += l; } let s = u * ges; for (let i = 0; i < L.length; i++) { if (s <= L[i] || i === L.length - 1) { const f = kl(s / L[i]); return [P[i].clone().lerp(P[i + 1], f), P[i + 1].clone().sub(P[i]).normalize()]; } s -= L[i]; } };
sh(T8, (t) => { welt(t, SCHLAG.clone().add(V(0, 12, -14)), { key: 1.1, rim: 1.4, hemi: 0.75 }); HELD.schwertIn("hand"); const P = armPfad(); daem(DAE.g.position.clone(), 0, DH.schlag, t); DAE.glut(4, 2.8);
  const u = an(t, T7, T8), [p, dir] = aufPfad(P, 0.06 + 0.94 * u); const fuss = p.clone().add(V(0, 2.6, 0)); held(fuss, Math.atan2(dir.x, dir.z), H.rennen(t * 15), t, 1.6, 1); HELD.leuchten(2.2, 2.4); glanzSw(22);
  funken(t, T7 + Math.floor((t - T7) * 6) / 6, fuss.clone(), 0.25, 0.16, 18); const seite = V(-dir.z, 0, dir.x).normalize();
  if (t < 11.75) { const kp7 = fuss.clone().add(seite.clone().multiplyScalar(13)).add(V(0, 2.2, 0)), zl7 = fuss.clone().add(dir.clone().multiplyScalar(2)).add(V(0, 1.8, 0)); kam(0, kp7, kp7, zl7, zl7, 50); }   // erst von der Seite: ich renne die schräge Klinge hinauf
  else { const kp7 = fuss.clone().add(dir.clone().multiplyScalar(-7)).add(seite.clone().multiplyScalar(-1.8)).add(V(0, 3.4, 0)), zl7 = fuss.clone().add(dir.clone().multiplyScalar(9)).add(V(0, 2.4, 0)); kam(0, kp7, kp7, zl7, zl7, 58); }   // dann hinter mir her auf den Kopf zu
  UE.leeren(); strahlen(t, 0.55, fuss.clone().add(V(0, 2, 0))); });
// 8) Sprung von der Schulter, Drehung in Zeitlupe, Hieb gegen das Horn – die Spitze bricht ab
const T9 = 14.8, TSCHNITT = 13.9;
const hornPos = () => K.weltPos(DAE.hornSpitze.kette[3]);
sh(T9, (t) => { welt(t, A(0, 34, -10), { key: 1.2, rim: 1.3 }); HELD.schwertIn("hand"); const P = armPfad(); daem(DAE.g.position.clone(), 0, K.mische(DH.schlag, DH.kopfhoch(t), 0.6), t); DAE.glut(4, 2.8);
  const zl = 0.25 + 0.75 * kl((t - T9 + 0.35) / 0.35), tl = T8 + (t - T8) * 0.42;   // Zeitlupe
  const start = P[4].clone().add(V(0, 2.6, 0)), hp = hornPos(), ziel = hp.clone().add(V(4, 1, 6)); const u = ease(an(t, T8, T9 - 0.2)); const p = start.clone().lerp(ziel, u); p.y += 9 * Math.sin(Math.PI * u);
  const dreh = an(t, 13.2, 14.3); held(p, Math.atan2(hp.x - p.x, hp.z - p.z) + dreh * Math.PI * 2, dreh > 0 ? K.mische(H.sprung, H.hieb, ease(an(t, 13.5, 13.95))) : H.sprung, tl, 1.4); HELD.leuchten(2.4, 2.8); glanzSw(28);
  const c = p.clone().add(V(0, 2.4, 0)), a1 = hp.clone().sub(c).normalize(), b1 = V(0, 1, 0).cross(a1).normalize(); const s = an(t, 13.62, 14.05);
  SCHWEIF.setze(c, a1, b1, -1.6, -1.6 + 3.6 * ease(s), 1.6, 4.2, s > 0 && t < 14.5 ? 0.62 * (1 - an(t, 14.1, 14.5)) : 0);
  const ab = t >= TSCHNITT; DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = !ab; }); DAE.hornSpitze.sp.visible = !ab;
  if (ab) { HORNSTUECK.visible = true; const tt = (t - TSCHNITT) * 0.5; HORNSTUECK.position.copy(ballistisch(hp, V(3, 4, 6), tt, 20)); HORNSTUECK.rotation.set(tt * 4, tt * 2, tt * 3); }
  funken(t, TSCHNITT, hp, 0.7, 0.9, 80); Wt.grade.uniforms.uFlash.value = 0.03 * Math.max(0, 1 - (t - TSCHNITT) / 0.12) * (t >= TSCHNITT ? 1 : 0);
  const w = (t - T8) * 0.55; kam(0, c.clone().add(V(Math.sin(w) * 11, 1.5, Math.cos(w) * 11)), c.clone().add(V(Math.sin(w) * 11, 1.5, Math.cos(w) * 11)), c.clone().lerp(hp, 0.35), c.clone().lerp(hp, 0.35), 48); });
// 9) Gebrüll: der Dämon reißt das Maul auf, Lava spritzt aus dem Schnitt, die Hornspitze fällt vorbei
sh(16.0, (t) => { const u = ease(an(t, T9, T9 + 0.5)); welt(t, PD.clone().add(V(0, 30, 0)), { key: 1.3, rim: 1.6, hemi: 0.7 }); daem(PD, 0, K.mische(DH.kopfhoch(t), DH.bruellen, u), t); DAE.kiefer.rotation.x = 0.55 * u; DAE.glut(4.5, 3.2);
  DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = false; }); DAE.hornSpitze.sp.visible = false; held(PH, Math.PI, H.stehen, t); HELD.g.visible = false;
  const kp = K.weltPos(DAE.J.kopf); HORNSTUECK.visible = true; HORNSTUECK.position.copy(kp.clone().add(V(-6, 6 - 22 * (t - T9), 9))); HORNSTUECK.rotation.set(t * 3, t, t * 2);
  const hs = hornPos(); FEUER.setze(Array.from({ length: 16 }, (_, i) => { const s = ((t * 1.4 + i * 0.0625) % 1); return { p: hs.clone().add(V(-s * 5 - (i % 3) * 0.4, 1 + s * 7 - s * s * 9, s * 3)), s: 0.9 + 1.8 * s, o: 0.6 * (1 - s) * u }; }));
  lavaLicht.position.copy(kp).add(V(0, 2, 10)); lavaLicht.intensity = 80 * u; const kz9 = K.weltPos(DAE.J.kopf).lerp(hs, 0.3);
  kam(eio(an(t, T9, 16.0)) * 0.5, kz9.clone().add(V(7, -5, 30)), kz9.clone().add(V(6, -4.5, 26)), kz9.clone().add(V(0, -1, 0)), kz9.clone().add(V(0, -1, 0)), 42); });
// 10) Rückhand: die Pranke fegt mich durch die Luft, ich krache gegen eine Säule
const T10 = 16.0, T11 = 17.6, SAEULE = (() => { let b = K.R_SAEULEN[0]; for (const s of K.R_SAEULEN) if (s.p.x < 0 && s.p.z > (b.p.z ?? -1e9) && s.p.z < 40) b = s; return A(b.p.x, 0, b.p.z); })();
sh(T11, (t) => { welt(t, A(-10, 12, 10), { key: 1.1, rim: 1.3, hemi: 0.7 }); HELD.schwertIn("hand"); const d = t - T10, u = ease(an(t, T10, T10 + 0.45)); daem(PD, 0, K.mische(DH.bruellen, DH.rueckhand, u), t); DAE.glut(4, 2.8);
  DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = false; }); DAE.hornSpitze.sp.visible = false;
  const hp = hornPos().add(V(5, -1, 7)), aufprall = SAEULE.clone().add(V(2.5, 5, 0)), f = ease(an(t, T10 + 0.35, T10 + 0.95)); const p = d < 0.35 ? hp : hp.clone().lerp(aufprall, f).add(V(0, 6 * Math.sin(Math.PI * f), 0));
  held(f >= 1 ? aufprall.clone().add(V(0, -5 + 4.4 * 0, 0)) : p, Math.atan2(-1, 0.3), H.getroffen, t, 1.8); if (f >= 1) HELD.g.position.y = Math.max(0, 5 - (t - T10 - 0.95) * 18);
  HELD.leuchten(1.4, 1.2); const st = staub(t, T10 + 0.95, SAEULE.clone().add(V(2, 0, 0)), 1.0); STAUB.setze(st ?? []); truemmer(t, T10 + 0.95, SAEULE.clone().add(V(2, 5, 0)), 0.6, 40);
  Wt.grade.uniforms.uFlash.value = 0.03 * Math.max(0, 1 - (t - T10 - 0.4) / 0.1) * (d > 0.4 ? 1 : 0);
  const fz = p.clone(), q = t < T10 + 0.42 ? 0 : 1;   /* harter Schnitt statt zu schneller Fahrt: erst nah (Treffer), dann weit (Aufprall an der Säule) */ kam(0, hp.clone().add(V(11, -2, 17)).lerp(A(34, 10, 76), q), hp.clone().add(V(11, -2, 17)).lerp(A(34, 10, 76), q), fz.clone().lerp(SAEULE.clone().add(V(0, 5, 0)), 0.25 * q), fz.clone().lerp(SAEULE.clone().add(V(0, 5, 0)), 0.25 * q), 44); });
// 11) Am Boden: ich knie im Staub, atme schwer, das Licht in den Augen wird schwach
const KN = SAEULE.clone().add(V(3.5, 0, 2.5));
sh(19.2, (t) => { welt(t, KN, { key: 0.6, rim: 1.2 }); HELD.schwertIn("hand"); held(KN, 2.4, H.knien, t, 0.3); HELD.J.brust.rotation.x += 0.03 * Math.sin(t * 6); HELD.leuchten(0.6 + 0.2 * Math.sin(t * 6), 0.4); daem(PD, 0, DH.stehen(t), t); DAE.glut(4, 2.6);
  DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = false; }); DAE.hornSpitze.sp.visible = false;
  STAUB.setze(Array.from({ length: 18 }, (_, i) => ({ p: KN.clone().add(V(Math.sin(i * 1.7) * 5, 1 + (i % 5) * 0.8 + 0.4 * (t - T11), Math.cos(i * 2.3) * 5)), s: 3 + (i % 4) * 1.5, o: 0.14 * (1 - an(t, T11, 19.2) * 0.6) })));
  const kp = K.weltPos(HELD.J.kopf); kam(eio(an(t, T11, 19.2)), kp.clone().add(V(3.2, -0.6, 3.6)), kp.clone().add(V(2.4, -0.5, 2.8)), kp.clone().add(V(0, -0.2, 0)), kp.clone().add(V(0, -0.2, 0)), 40); });
// 12) Aura: ich stehe auf, blaues Licht schießt nach oben, Risse im Boden glühen, Steine schweben
const T12 = 19.2, T13 = 21.6;
sh(T13, (t) => { const u = ease(an(t, T12, T12 + 0.9)), w = an(t, T12 + 0.5, T13); welt(t, KN, { key: 0.6, rim: 1.4, hemi: 0.45 }); HELD.schwertIn("hand"); held(KN, 2.4, K.mische(H.knien, H.aura, u), t, 0.8 + 1.2 * w);
  HELD.leuchten(0.6 + 3 * w, 0.4 + 4.5 * w); glanzSw(10 + 50 * w); daem(PD, 0, DH.stehen(t), t); DAE.glut(4, 2.6); DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = false; }); DAE.hornSpitze.sp.visible = false;
  AURA.setze(Array.from({ length: 40 }, (_, i) => { const s = ((t * (0.6 + (i % 5) * 0.15) + i * 0.17) % 1), a = i * 2.39; return { p: KN.clone().add(V(Math.cos(a) * (0.6 + 1.4 * s), 0.2 + 6.5 * s, Math.sin(a) * (0.6 + 1.4 * s))), s: 0.7 + 1.6 * (1 - s), o: 0.75 * (1 - s) * w }; }));
  BODENRING.setze(KN.clone().add(V(0, 0.05, 0)), 2 + 3 * w + 0.3 * Math.sin(t * 8), 0.8 * w); RISSE.forEach((m, i) => { const a = i * 0.52 + 0.3, l = 3 + (i % 3) * 2.2; m.visible = w > 0.05; m.position.copy(KN).add(V(Math.cos(a) * (1.2 + l / 2 * w), 0.04, Math.sin(a) * (1.2 + l / 2 * w))); m.rotation.set(0, -a + Math.PI / 2, 0); m.scale.set(1, 1, l * w); m.material.opacity = 0.9 * w; });
  TRUEMMER.setze(Array.from({ length: 16 }, (_, i) => ({ p: KN.clone().add(V(Math.cos(i * 1.9) * (3 + i % 4), 0.3 + 2.2 * w * (0.5 + (i % 3) / 3) + 0.15 * Math.sin(t * 3 + i), Math.sin(i * 1.9) * (3 + i % 4))), s: 0.4 + (i % 3) * 0.3, rx: t + i, ry: t * 0.7 + i })));
  const w2 = 2.4 + 0.25 * (t - T12); kam(0, KN.clone().add(V(Math.sin(w2) * 9, 0.9, Math.cos(w2) * 9)), KN.clone().add(V(Math.sin(w2) * 9, 0.9, Math.cos(w2) * 9)), KN.clone().add(V(0, 3.0, 0)), KN.clone().add(V(0, 3.0, 0)), 46); });
// 13) Der Dämon holt erneut aus, Flammen laufen über die Klinge
const T14 = 23.0;
sh(T14, (t) => { const u = ease(an(t, T13, T13 + 1.0)); welt(t, A(0, 18, 0), { key: 1.2, rim: 1.7, hemi: 0.75 }); TRUEMMER.setze([]); daem(PD, 0, K.mische(DH.stehen(t), DH.ausholen, u), t); DAE.glut(5, 3.2); DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = false; }); DAE.hornSpitze.sp.visible = false;
  FEUER.setze(Array.from({ length: 36 }, (_, i) => { const s = ((i % 18) / 17), fl = ((t * 2 + i * 0.13) % 1); return { p: K.weltPos(DAE.mitte).lerp(K.weltPos(DAE.spitze), s * 1.15 - 0.1).add(V(0, 2.2 * fl, 0)), s: 3.5 + 3.5 * fl, o: 0.85 * u * (1 - fl * 0.6) }; }));
  held(KN, 2.4, H.aura, t, 1.5); HELD.leuchten(3.5, 4.5); lavaLicht.position.copy(K.weltPos(DAE.mitte)); lavaLicht.intensity = 260 * u;
  kam(eio(an(t, T13, T14)) * 0.4, A(46, 7, 14), A(41, 8, 11), A(0, 31, -24), A(0, 35, -28), 60); });   // von der Seite: die Klinge im Profil, Flammen laufen darüber
// 14) Ansturm: ich renne auf die Kamera zu (Speedlines) – Schnitt – die Riesenklinge fährt von oben herab
const T15 = 24.6, ZUSAMMEN = A(0, 16, 14);
// Laufweg um die Säule herum (sie steht genau zwischen mir und dem Dämon), Kamera fest am Ende des Wegs
const P14 = (() => { const z = A(0, 0, 22), vor = z.clone().sub(KN).normalize(), quer = V(-vor.z, 0, vor.x); if (quer.z < 0) quer.negate(); const naechst = KN.clone().add(vor.clone().multiplyScalar(SAEULE.clone().sub(KN).dot(vor))), w = naechst.add(quer.multiplyScalar(5.5));
  const mitte = SAEULE.clone().add(KN.clone().sub(SAEULE).normalize().add(w.clone().sub(SAEULE).normalize()).normalize().multiplyScalar(5.0)); return [KN.clone(), mitte, w, z]; })();   // Sockel der Säule 4,2 m breit: Abstand überall > 3,6 m
const KAM14 = (() => { const [, , w, z] = P14, vor = z.clone().sub(w).normalize(), quer = V(-vor.z, 0, vor.x); return z.clone().add(vor.multiplyScalar(9)).add(quer.multiplyScalar(2.5)).add(V(0, 1.7, 0)); })();
sh(23.8, (t) => { const d = t - T14, [p, dir] = aufPfad(P14, ease(kl(d / 0.8))); welt(t, p, { key: 0.8, rim: 1.4, hemi: 0.6 }); HELD.schwertIn("hand"); held(p, Math.atan2(dir.x, dir.z), H.ansturm, t, 2, 1); HELD.leuchten(3.5, 4.5); glanzSw(40); TRUEMMER.setze([]);
  daem(PD, 0, DH.ausholen, t); DAE.glut(5, 3.2); DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = false; }); DAE.hornSpitze.sp.visible = false;
  AURA.setze(Array.from({ length: 24 }, (_, i) => { const s = ((t * 3 + i * 0.11) % 1); return { p: p.clone().add(V(Math.sin(i * 2) * 0.8, 1 + (i % 5) * 0.8, 0)).add(dir.clone().multiplyScalar(-s * 6)), s: 1.2 * (1 - s), o: 0.7 * (1 - s) }; }));
  kam(0, KAM14, KAM14, p.clone().add(V(0, 2.3, 0)), p.clone().add(V(0, 2.3, 0)), 46);
  UE.leeren(); strahlen(t, 1, p.clone().add(V(0, 2.3, 0))); });
sh(T15, (t) => { const u = ease(an(t, 23.8, T15 + 0.1)); welt(t, ZUSAMMEN, { key: 1.2, rim: 1.8, hemi: 0.8 }); daem(PD, 0, K.mische(DH.ausholen, DH.schlag, u * 0.55), t); DAE.glut(5, 3.2); DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = false; }); DAE.hornSpitze.sp.visible = false;
  FEUER.setze(Array.from({ length: 30 }, (_, i) => { const s = i / 29, fl = ((t * 2 + i * 0.13) % 1); return { p: K.weltPos(DAE.mitte).lerp(K.weltPos(DAE.spitze), s).add(V(0, 1.5 * fl, 0)), s: 2.5 + 2.5 * fl, o: 0.7 }; }));
  const [m14, s14] = klingenStand(); K.haltung(DAE, K.mische(DH.ausholen, DH.schlag, u * 0.55)); const ziel14 = m14.clone().lerp(s14, 0.45).add(V(0, -2.4, 7)), f14 = ease(an(t, 23.85, T15 + 0.25));
  const ph14 = A(0, 0, 22).lerp(ziel14, f14); held(ph14, Math.PI, K.mische(H.ansturm, H.aufwaerts, ease(an(t, 23.8, 24.2))), t, 2); HELD.schwertIn("hand"); HELD.leuchten(3.5, 4.5); glanzSw(40);
  AURA.setze(Array.from({ length: 20 }, (_, i) => { const s = ((t * 3 + i * 0.13) % 1); return { p: ph14.clone().add(V(Math.sin(i * 2) * 0.8, 1 + (i % 5) * 0.7 - s * 9, s * 2)), s: 2.6 * (1 - s) + 0.6, o: 0.8 * (1 - s) }; }));
  lavaLicht.position.copy(K.weltPos(DAE.mitte)); lavaLicht.intensity = 300;
  kam(eio(an(t, 23.8, T15)), A(31, 5, 78), A(29, 6, 73), A(-5, 28, 10), A(-6, 31, 10), 60); });   // weit: winziger leuchtender Held steigt der riesigen Klinge entgegen
// 15) Zusammenprall in der Luft: Klinge gegen Klinge, Blitz, Ring, Funken, Zeitlupe
const T16 = 25.8, TKLANG = 24.85;
const klingenStand = () => { K.haltung(DAE, K.mische(DH.ausholen, DH.schlag, 0.55)); return [K.weltPos(DAE.mitte), K.weltPos(DAE.spitze)]; };
sh(T16, (t) => { welt(t, ZUSAMMEN, { key: 1.5, rim: 2.0, hemi: 0.75 }); daem(PD, 0, K.mische(DH.ausholen, DH.schlag, 0.55), t); DAE.glut(5, 3.4); DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = false; }); DAE.hornSpitze.sp.visible = false;
  const [m, sp] = klingenStand(); const kontakt = m.clone().lerp(sp, 0.45), tl = TKLANG + (t - TKLANG) * (t > TKLANG ? 0.18 : 1);
  const hp = kontakt.clone().add(V(0, -2.4, 3.0)).add(V(0, 0, 4 * (1 - ease(an(t, T15, TKLANG))))); HELD.schwertIn("hand"); held(hp, Math.PI, H.aufwaerts, tl, 1.6); HELD.leuchten(4, 5); glanzSw(60);
  const k = t - TKLANG; RING2.setze(kontakt, k > 0 ? 2 + 13 * ease(kl(k / 0.8)) : 0, k > 0 ? 0.3 * (1 - kl(k / 0.8)) : 0, CAM.position.clone().sub(kontakt).normalize()); funken(t, TKLANG, kontakt, 1.1, 1.2, 90);
  BLITZ.setze(k > 0 && k < 0.45 ? [{ p: kontakt, s: 5 * (1 - k / 0.45) + 1.5, o: 0.6 * (1 - k / 0.45) }] : []); blitzLicht.position.copy(kontakt); blitzLicht.intensity = k > 0 ? 650 * Math.max(0, 1 - k / 0.3) : 0; Wt.grade.uniforms.uFlash.value = k > 0 ? 0.045 * Math.max(0, 1 - k / 0.1) : 0;
  const w = 0.6 + 0.5 * an(t, TKLANG, T16); kam(0, kontakt.clone().add(V(Math.sin(w) * 15, -2, Math.cos(w) * 15)), kontakt.clone().add(V(Math.sin(w) * 15, -2, Math.cos(w) * 15)), kontakt, kontakt, 50); });
// 16) Ich schneide durch die Riesenklinge (sie bricht) und weiter den Dämon hinauf – eine Lichtlinie bleibt zurück
const T17 = 27.6, LINIE = [A(-8, 8, -10), A(10, 34, -10)];
sh(T17, (t) => { welt(t, A(0, 22, -8), { key: 1.2, rim: 1.4 }); const [m, sp] = klingenStand(); daem(PD, 0, K.mische(DH.ausholen, DH.schlag, 0.55), t); DAE.glut(5, 3.4); DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = false; }); DAE.hornSpitze.sp.visible = false;
  DAE.klinge.visible = false; KLINGE_REST.visible = true; const kontakt = m.clone().lerp(sp, 0.45); KLINGENSTUECK.visible = true; const tt = t - T16; KLINGENSTUECK.position.copy(ballistisch(kontakt, V(12, 10, 8), tt, 22)); KLINGENSTUECK.rotation.set(1.2 + tt * 3, tt * 2, -0.6 + tt * 4);
  const u = ease(an(t, T16 + 0.15, T16 + 1.1)), p = LINIE[0].clone().lerp(LINIE[1], u).add(V(0, 0, 4)); HELD.schwertIn("hand"); held(p, Math.PI, H.aufwaerts, t, 2); HELD.leuchten(4, 5); glanzSw(60);
  const a = LINIE[0], l = a.distanceTo(LINIE[1]) * u; LICHTLINIE.visible = u > 0.01; LICHTLINIE.position.copy(a.clone().lerp(LINIE[1], u * 0.5)).add(V(0, 0, 3.2)); LICHTLINIE.quaternion.setFromUnitVectors(V(0, 1, 0), LINIE[1].clone().sub(a).normalize()); LICHTLINIE.scale.set(0.35, l, 0.35);
  SCHWEIF.setze(p.clone().add(V(0, 2, 0)), V(1, 0, 0), V(0, 1, 0), 2.2, 2.2 + 1.2 * u, 0.5, 3.8, u < 1 ? 0.9 : 0);
  kam(0, A(-26, 10 + 18 * u, 40), A(-26, 10 + 18 * u, 40), p.clone().add(V(0, 0, 0)), p.clone().add(V(0, 0, 0)), 52); UE.leeren(); strahlen(t, u < 1 ? 0.7 : 0, p); });
// 17) Landung hinter dem Dämon auf einem Knie – Aufstehen – das Schwert gleitet in die Scheide (Klick)
const LAND = A(2, 0, -40);
sh(28.6, (t) => { welt(t, LAND, { key: 0.9, rim: 1.4 }); const u = ease(an(t, T17, T17 + 0.25)); HELD.schwertIn("hand"); held(LAND.clone().add(V(0, 6 * (1 - u), 0)), Math.PI, H.landeknie, t, 1.6 * (1 - u) + 0.3); HELD.leuchten(3, 3.5); glanzSw(30);
  daem(PD, 0, K.mische(DH.ausholen, DH.schlag, 0.55), t); DAE.klinge.visible = false; KLINGE_REST.visible = true; DAE.glut(5, 3.4); DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = false; }); DAE.hornSpitze.sp.visible = false;
  LICHTLINIE.visible = true; LICHTLINIE.position.copy(LINIE[0].clone().lerp(LINIE[1], 0.5)).add(V(0, 0, 3.2)); LICHTLINIE.quaternion.setFromUnitVectors(V(0, 1, 0), LINIE[1].clone().sub(LINIE[0]).normalize()); LICHTLINIE.scale.set(0.3, LINIE[0].distanceTo(LINIE[1]), 0.3);
  const st = staub(t, T17 + 0.2, LAND, 0.35, 1.0); STAUB.setze((st ?? []).map(o => ({ ...o, o: o.o * 0.5 }))); kam(0, LAND.clone().add(V(-3.5, 1.1, -7.5)), LAND.clone().add(V(-3.5, 1.1, -7.5)), LAND.clone().add(V(0, 1.6, 0)), LAND.clone().add(V(0, 1.6, 0)), 48); });
sh(29.8, (t) => { welt(t, LAND, { key: 0.8, rim: 1.4 }); const u = ease(an(t, 28.6, 29.1)), w = ease(an(t, 29.0, 29.5)); held(LAND, Math.PI, K.mische(K.mische(H.landeknie, H.stehen, u), H.wegstecken, w), t, 0.6); HELD.leuchten(3 - 2 * w, 3.5 * (1 - w));
  if (w < 1) { HELD.schwertIn("scheide", 0.9 * (1 - w)); } else HELD.schwertIn("scheide", 0);
  daem(PD, 0, K.mische(DH.ausholen, DH.schlag, 0.55), t); DAE.klinge.visible = false; KLINGE_REST.visible = true; DAE.glut(5, 3.4);
  const hp = K.weltPos(HELD.J.huefte); kam(eio(an(t, 28.6, 29.8)) * 0.4, hp.clone().add(V(3.6, 1.2, -3.4)), hp.clone().add(V(3.0, 1.0, -2.8)), hp.clone().add(V(0.2, 0.6, 0.6)), hp.clone().add(V(0.2, 0.3, 0.6)), 42); });
// 18) Totale: Stille – die Lichtlinie flammt auf, Risse glühen, dann zerbirst der Dämon in glühende Trümmer und Glut
const T18 = 29.8, T19 = 33.4, MITTE = LINIE[0].clone().lerp(LINIE[1], 0.5);
const daeEnde = (t) => { daem(PD, 0, K.mische(DH.ausholen, DH.schlag, 0.55), t); DAE.klinge.visible = false; KLINGE_REST.visible = true; DAE.hornSpitze.kette.slice(4).forEach(k => { k.visible = false; }); DAE.hornSpitze.sp.visible = false; };
sh(T19, (t) => { const d = t - T18, fl = an(t, 30.4, 31.1), u = ease(an(t, 31.1, T19 + 3.0)); welt(t, A(0, 20, -12), { key: 1.0, rim: 1.2 }); held(LAND, Math.PI, H.stehen, t, 0.5); HELD.leuchten(1, 0.2); HELD.schwertIn("scheide", 0);
  daeEnde(t); DAE.glut(5 + 6 * fl, 2.4 + 5 * fl); if (t >= 31.1) { DAE.g.visible = false; ZERB.setze(u, MITTE, 34); }
  LICHTLINIE.visible = t < 31.3; LICHTLINIE.position.copy(MITTE).add(V(0, 0, 3.2)); LICHTLINIE.quaternion.setFromUnitVectors(V(0, 1, 0), LINIE[1].clone().sub(LINIE[0]).normalize()); LICHTLINIE.scale.set(0.3 + 1.4 * fl, LINIE[0].distanceTo(LINIE[1]), 0.3 + 1.4 * fl);
  BLITZ.setze(t > 30.9 && t < 31.9 ? [{ p: MITTE.clone().add(V(0, 0, -2)), s: 70 * (1 - (t - 30.9)), o: 0.75 * (1 - (t - 30.9)) }] : []); Wt.grade.uniforms.uFlash.value = t > 31.05 && t < 31.25 ? 0.035 * (1 - (t - 31.05) / 0.2) : 0;
  FEUER.setze(Array.from({ length: 36 }, (_, i) => { const s = ((t * 0.5 + i * 0.07) % 1), q = LINIE[0].clone().lerp(LINIE[1], (i % 12) / 11); return { p: q.add(V((i % 3 - 1) * 3 + (i % 5 - 2) * 4 * u, 6 * s + 12 * u * (i % 4) / 3, -2)), s: 3 + 5 * s, o: 0.55 * (1 - s) * Math.max(fl, u) }; }));
  ATM.setze(t, A(0, 0, -10), { weite: 60, glutN: 260, hoch: 40 }); lavaLicht.position.copy(MITTE).add(V(0, 0, -8)); lavaLicht.intensity = 120 + 500 * fl * (1 - u) + 160 * u;
  kam(eio(an(t, T18, T19)) * 0.5, A(5, 2.2, -54), A(4.5, 2.6, -50), A(0, 19, -14), A(0, 19, -14), 58); });
// 19) Ich gehe auf die Kamera zu, hinter mir glühen die Reste – Abblende
sh(DAUER + 5, (t) => { const d = t - T19, p = LAND.clone().add(V(0, 0, -1.6 * d)); welt(t, p, { key: 0.7, rim: 1.3 }); held(p, Math.PI, H.gehen(t * 3.6, 0.8), t, 0.8); HELD.leuchten(0.8, 0.15); HELD.schwertIn("scheide", 0);
  daeEnde(t); DAE.glut(6, 4); DAE.g.visible = false; ZERB.setze(ease(an(t, 31.1, T19 + 3.0)), MITTE, 34);
  FEUER.setze(Array.from({ length: 24 }, (_, i) => { const s = ((t * 0.4 + i * 0.09) % 1); return { p: A((i % 6 - 2.5) * 7, 1 + 8 * s, -14 + (i % 4 - 1.5) * 6), s: 3 + 4 * s, o: 0.4 * (1 - s) }; }));
  ATM.setze(t, p, { weite: 50, glutN: 260, hoch: 30 }); lavaLicht.position.copy(A(0, 8, -18)); lavaLicht.intensity = 200;
  kam(eio(an(t, T19, DAUER)) * 0.6, p.clone().add(V(0.5, 3.0, -6.5)), p.clone().add(V(0.5, 3.6, -9.0)), p.clone().add(V(0, 2.5, 0)), p.clone().add(V(0, 2.6, 0)), 40); UE.leeren(); UE.schwarz(an(t, 36.2, DAUER - 0.1)); });

const TEILE = [HORNSTUECK, KLINGENSTUECK, LICHTLINIE, ...RISSE];
B.start({ untertitel: false, nach: () => { S.nach(); }, grund: (t) => { S.grund(t); AR.g.visible = false; HELD.g.visible = false; DAE.g.visible = false; HELD.schwertIn("scheide"); ZERB.aus();
  DAE.klinge.visible = true; KLINGE_REST.visible = false; DAE.kiefer.rotation.set(0, 0, 0); DAE.hornSpitze.kette.forEach(k => { k.visible = true; }); DAE.hornSpitze.sp.visible = true; TEILE.forEach(o => { o.visible = false; });
  ATM.aus(); STAUB.aus(); DAMPF.aus(); FEUER.aus(); AURA.aus(); BLITZ.aus(); SCHWEIF.aus(); STREIF.aus(); RING.setze(V(0, 0, 0), 0, 0); RING2.setze(V(0, 0, 0), 0, 0); BODENRING.setze(V(0, 0, 0), 0, 0); TRUEMMER.setze([]); FUNKEN.setze([]);
  swLicht.intensity = 0; lavaLicht.intensity = 0; blitzLicht.intensity = 0; Wt.grade.uniforms.uFlash.value = 0; Wt.scene.fog.density = 0.0016; Wt.himmel.visible = true; Wt.boden.visible = true; UE.leeren(); } });
