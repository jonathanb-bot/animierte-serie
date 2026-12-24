// Nachbau 1:1 der ersten Minute von YouTube BQgftxQ0l5U (Jonathan 24.12.), Querformat, Stil wie im Vorbild:
// 2D-Figuren mit schwarzer Kontur und harten Schatten (Comic-Look) in stilisierten 3D-Kulissen; Hauptfigur stark vereinfacht (weißer Kopf, Punktaugen,
// Glatze, schwarzer Bart, gelbes Top, graue Hose), die vier Freunde realistischer. Kühle Blau-/Türkis-Nacht mit Cyan-Leuchten, Rückblende warm (Lampions).
// Schnitte hart und schnell wie im Original (~40 Einstellungen, meist ~1 s), keine Untertitel. Ablauf und Zeiten: zeilen.py / zeitplan.py.
// Wichtig bei 2D-Figuren: Fg.handPos hängt an der Kamera (Pappfigur dreht sich zu ihr) → in jeder Einstellung ZUERST die Kamera stellen, dann Dinge an Hände hängen.
import * as B from "../folge.js";
B.neuerLook(); B.Fg.comic();
await B.laden(); const { Z, DAUER } = B.F;
const S = await import("../bausteine.js"); const { DSCHUNGEL: DS } = await import("../dschungel.js"); const R = await import("./rache.js");
const { V, sh, kamera, Fg, Al, Wt, THREE } = B; const { std, box, kug, zyl, kl, stell, anteil } = S; const ease = B.ease, eio = B.easeIO, LK = B.Lk.LOOK, CAM = Wt.cam;

// =================== FIGUREN ===================
const f_ = (o) => Fg.figur({ aufloesung: 1.35, ...o });
const HAUT = "#e6ebf0";   // aschgrau-hell wie im Vorbild
const held = f_({ hemd: "#f0c21c", hose: "#666b74", schuhe: "#24242a", frisur: "glatze", haare: HAUT, bart: "#18181c", haut: HAUT, punktAugen: true, koerper: "muskel", skala: 1.0 });
const heldJ = f_({ hemd: "#dfe7ef", hose: "#bfae88", schuhe: "#4a3424", frisur: "glatze", haare: HAUT, haut: HAUT, punktAugen: true, skala: 0.97 });   // vor zehn Jahren: ohne Bart, schmaler
const schatten = f_({ hemd: "#0b0f14", hose: "#0b0f14", schuhe: "#0b0f14", frisur: "glatze", haare: "#0b0f14", bart: "#0b0f14", haut: "#10151b", punktAugen: true, koerper: "muskel", skala: 1.0 });
const blond = f_({ hemd: "#ffffff", jacke: "#efece4", krawatte: "#c8a02a", hose: "#efece4", schuhe: "#cdbd9a", haare: "#ecc65a", frisur: "seitenscheitel", haut: "#f0cfae", koerper: "lang", skala: 1.04 });
const muskel = f_({ hemd: "#262a31", hose: "#3a4049", schuhe: "#18181c", haare: "#2a1a12", frisur: "kurz", haut: "#c69a70", koerper: "muskel", skala: 1.08 });
const rot = f_({ hemd: "#e8e3da", weste: "#3a6a4c", hose: "#2a3a58", schuhe: "#3a2a20", haare: "#b4501e", frisur: "strubbel", brille: true, haut: "#f2d5bb", skala: 0.98 });
const dunkel = f_({ hemd: "#56606c", kapuze: true, hose: "#26262c", schuhe: "#18181c", haare: "#141418", frisur: "kurz", bart: "#141418", haut: "#784c30", skala: 1.0 });

// =================== ORTE UND DINGE ===================
const SW = R.schwarm(70), GS = R.riesenSkorpion(); Wt.scene.add(GS.g); GS.g.visible = false; GS.g.scale.setScalar(1.35);
const KU = R.kueste(14000, -6000), SC = R.schiff(16000, 8000), IN = R.insel(-14000, -12000), RG = R.regen(1500);
const weg = (o) => S.weg(o); const legen = (m, p, ry = 0, rx = 0, rz = 0) => { m.visible = true; m.position.copy(p); m.rotation.set(rx, ry, rz, "YXZ"); return m; };
const GLAESER = [0, 1, 2, 3, 4].map(() => weg(R.weinglas()));
// Dschungel umbauen: Dorf und Termitenhügel weg → die Lichtung (x −34…28, z −62…−38) ist mein Platz, ein Trampelpfad führt hindurch
DS.g.children.forEach(c => { const p = c.position; if (p.z < -40 && p.z > -60 && p.x > -30 && p.x < 20) c.visible = false; }); DS.termite.visible = false;
const O = await import("../objekte.js"); const zf = ((sd) => () => ((sd = (sd * 16807) % 2147483647) / 2147483647))(77);
DS.g.children.forEach(c => { const p = c.position; if (p.x > 27 && p.x < 44 && p.z > -68 && p.z < -42) c.visible = false; });   // Schneise, durch die der Riese hereinbricht (nichts steckt in ihm)
for (let i = 0; i < 54; i++) { const sd = i % 3; let x, z; if (sd === 0) { x = -42 + zf() * 84; z = -64 - zf() * 10; } else if (sd === 1) { x = 30 + zf() * 9; z = -62 + zf() * 24; if (z > -68 && z < -42) z = zf() < 0.5 ? -41 + zf() * 3 : -70; } else { x = -36 - zf() * 9; z = -62 + zf() * 24; }
  const pa = O.palme({ hoehe: 8 + zf() * 8, saat: 900 + i }); pa.position.set(x, 0.04, z); pa.rotation.y = zf() * 6; DS.g.add(pa); }
for (let i = 0; i < 46; i++) { const sd = i % 3; let x, z; if (sd === 0) { x = -40 + zf() * 80; z = -63 - zf() * 4; } else if (sd === 1) { x = 28.5 + zf() * 3; z = -62 + zf() * 24; if (z > -66 && z < -44) z = zf() < 0.5 ? -43 + zf() * 4 : -64; } else { x = -34.5 - zf() * 3; z = -62 + zf() * 24; }
  const bu = O.baum({ art: i % 4 ? "busch" : "rund", groesse: 0.9 + zf() * 0.7, krone: ["#2e6a30", "#2a5e2c", "#3a7a36", "#24562a"][i % 4], saat: 1300 + i }); bu.position.set(x, 0.04, z); DS.g.add(bu); }
const PFAD2 = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 36).rotateX(-Math.PI / 2), std({ color: "#5a4430", roughness: 0.97 })); PFAD2.position.set(14, 0.066, -52); DS.g.add(PFAD2);
// Mond, Staub, Spritzer, Blasen, Blätter
const MOND = weg(new THREE.Mesh(new THREE.CircleGeometry(1, 48), new THREE.MeshBasicMaterial({ color: "#dff2ff", fog: false })));
const MONDHOF = weg(new THREE.Mesh(new THREE.CircleGeometry(1, 48), new THREE.MeshBasicMaterial({ color: "#7fb8d8", transparent: true, opacity: 0.18, fog: false, depthWrite: false })));
const TROPFEN = Array.from({ length: 26 }, () => weg(kug(0.04, new THREE.MeshStandardMaterial({ color: "#cfefff", emissive: "#5fb8d8", emissiveIntensity: 0.4, roughness: 0.1 }), 8)));
const STAUB = Array.from({ length: 16 }, () => weg(kug(0.5, std({ color: "#6f7468", roughness: 1, transparent: true, opacity: 0.35, depthWrite: false }), 10)));
const BLASEN = Array.from({ length: 40 }, () => weg(kug(0.035, new THREE.MeshStandardMaterial({ color: "#bff0ff", transparent: true, opacity: 0.55, roughness: 0.1, depthWrite: false }), 12)));
const GISCHT = Array.from({ length: 22 }, () => weg(kug(0.35, std({ color: "#e8f4fa", roughness: 0.6 }), 10)));
const BLAETTER = Array.from({ length: 30 }, (_, i) => weg(box(0.45, 0.02, 0.24, std({ color: i % 2 ? "#2e5a32" : "#3f7a3a", roughness: 0.8 }))));
// Fels an der Küste, auf dem ich stehe
const FELS_H = 1.7, FELS = weg(new THREE.Mesh(new THREE.CylinderGeometry(1.6, 2.1, FELS_H, 9), std({ color: "#3a4752", roughness: 0.9, flatShading: true })));
// Wasser von unten (Blick nach oben): wellige Decke, in der Mitte heller
const WD = weg((() => { const t = (() => { const c = document.createElement("canvas"); c.width = c.height = 512; const x = c.getContext("2d"); const g = x.createRadialGradient(256, 256, 20, 256, 256, 360); g.addColorStop(0, "#14495b"); g.addColorStop(0.35, "#082636"); g.addColorStop(1, "#01080f"); x.fillStyle = g; x.fillRect(0, 0, 512, 512);
  x.strokeStyle = "rgba(170,230,250,0.16)"; x.lineWidth = 3; for (let i = 0; i < 40; i++) { x.beginPath(); const y0 = (i * 53) % 512; for (let k = 0; k <= 32; k++) x.lineTo(k * 16, y0 + 9 * Math.sin(k * 0.8 + i)); x.stroke(); } const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; return tx; })();
  return new THREE.Mesh(new THREE.PlaneGeometry(90, 90).rotateX(Math.PI / 2), new THREE.MeshBasicMaterial({ map: t, transparent: true, opacity: 0.94, side: THREE.DoubleSide, depthWrite: false, fog: false })); })());
// Inselsilhouette am Horizont (nur im Blitz sichtbar)
const SILH = weg((() => { const g = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color: "#05080c", fog: false }); for (const [x, s, h] of [[-30, 26, 1.4], [-6, 34, 2.1], [18, 22, 1.2], [36, 16, 0.9]]) { const k = new THREE.Mesh(new THREE.SphereGeometry(1, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), m); k.scale.set(s, s * 0.32 * h, s * 0.5); k.position.set(x, 0, 0); g.add(k); } return g; })());
// Polaroid-Raum: dunkle Holzwand, Leine mit Klammern, warmes Licht
const PO = (() => { const g = new THREE.Group(); g.position.set(-16000, 0, 9000); Wt.scene.add(g); g.visible = false; const P = (x, y, z) => V(-16000 + x, y, 9000 + z);
  const holz = (() => { const c = document.createElement("canvas"); c.width = 1024; c.height = 512; const x = c.getContext("2d"); for (let i = 0; i < 8; i++) { x.fillStyle = i % 2 ? "#2a1c14" : "#33221a"; x.fillRect(0, i * 64, 1024, 62); x.fillStyle = "rgba(0,0,0,0.5)"; x.fillRect(0, i * 64 + 62, 1024, 2); } const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 2); return t; })();
  const wand = new THREE.Mesh(new THREE.PlaneGeometry(40, 14), std({ map: holz, roughness: 0.85 })); wand.position.set(0, 6, -1.2); g.add(wand);
  const leine = zyl(0.025, 0.025, 30, std({ color: "#c8b89a", roughness: 0.9 }), 6); leine.rotation.z = Math.PI / 2; leine.position.set(0, 7.2, -0.6); g.add(leine);
  const bilder = [["kopf", { haut: "#f0cfae", haare: "#ecc65a", frisur: "seite", hemd: "#efece4", himmel: "#f2c070", boden: "#c88a50" }], ["gruppe", { himmel: "#f6c47a", boden: "#5a8aa8", text: "für immer" }], ["kopf", { haut: "#c69a70", haare: "#2a1a12", frisur: "kurz", hemd: "#262a31", himmel: "#e8a860", boden: "#7a90a0" }],
    ["schiff", { himmel: "#f4d08a", boden: "#8ab8d0", text: "unser Schiff!" }], ["kopf", { haut: "#f2d5bb", haare: "#b4501e", frisur: "wild", hemd: "#3a6a4c", brille: true, himmel: "#f0b870", boden: "#90a878" }], ["anstossen", { himmel: "#2a3a5a", boden: "#c87a3a" }], ["kopf", { haut: "#784c30", haare: "#141418", frisur: "kurz", bart: true, hemd: "#56606c", himmel: "#e8b070", boden: "#6a8a9a" }]];
  const fotos = bilder.map(([art, o], i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1.65, 2.0), std({ map: R.polaroid(art, o), roughness: 0.7 })); const h = new THREE.Group(); h.add(m); m.position.y = -1.05; h.position.set(-9 + i * 3, 7.2, -0.55); h.rotation.z = 0.05 * Math.sin(i * 2.3); g.add(h);
    const k = box(0.12, 0.42, 0.1, std({ color: "#b89060", roughness: 0.8 })); k.position.set(0, 0, 0.03); h.add(k); return h; });
  const vier = [0, 2, 4, 6].map(i => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1.65, 2.0), fotos[i].children[0].material); const g2 = new THREE.Group(); g2.add(m); Wt.scene.add(g2); g2.visible = false; return g2; });
  const licht = new THREE.PointLight("#ffb060", 0, 30, 1.2); licht.position.set(0, 9, 5); g.add(licht);
  return { g, P, fotos, vier, licht, an: (t) => { g.visible = true; licht.intensity = 22; fotos.forEach((f, i) => { f.rotation.z = 0.05 * Math.sin(i * 2.3) + 0.03 * Math.sin(t * 1.3 + i); }); } }; })();

// =================== HILFEN ===================
const blitze = (t, zeiten) => { let f = 0; for (const z of zeiten) { const d = t - z; if (d >= 0 && d < 0.6) f = Math.max(f, d < 0.08 ? d / 0.08 : Math.exp(-(d - 0.08) * 11)); } Wt.grade.uniforms.uFlash.value = 0.1 * f; return f; };   // weich, kein hartes Flackern
const nachtWelt = ({ dunst = 1.6, farbe = "#0f2633", gewitter = 0 } = {}) => { S.nacht(); Wt.himmel.visible = true; Wt.boden.visible = true; LK.dunst = dunst; LK.dunstFarbe = farbe; Wt.U.uGewitter.value = gewitter; };
const zurKam = (p, d) => p.clone().add(CAM.position.clone().sub(p).normalize().multiplyScalar(d));   // ein Stück zur Kamera hin (vor die Pappfigur)
// Punkt p auf den Sehstrahl in die Ebene der Pappfigur f holen (Hand erscheint im Bild genau dort, wo p ist)
const aufStrahl = (p, f) => { const c = CAM.position, n = V(c.x - f.position.x, 0, c.z - f.position.z).normalize(), d = p.clone().sub(c), s = n.dot(f.position.clone().sub(c)) / n.dot(d); return c.clone().add(d.multiplyScalar(s)); };
const tragen = (m, f, re, dy, vor = 0.08) => legen(m, zurKam(Fg.handPos(f, re).clone().add(V(0, dy, 0)), vor));
// Kamera zuerst stellen, dann ein Ziel aus Figurenpunkten (Hand) holen und den Blick nachführen (Position bleibt gleich → Hand bleibt, wo sie ist)
const kamDann = (q, a, b, ziel, fov) => { kamera.fahrt(q, a, b, a.clone().add(V(0, 0, -1)), b.clone().add(V(0, 0, -1)), fov); const [z0, z1] = ziel(); kamera.fahrt(q, a, b, z0, z1 ?? z0, fov); };
const PH = DS.pos(14, 0.08, -54), ph = (x, y, z) => PH.clone().add(V(x, y, z));   // mein Platz auf der Lichtung
const dschungel = () => { DS.g.visible = true; nachtWelt({ dunst: 1.9, farbe: "#0d2532" }); };
// Leucht-Skorpione auf dem Boden: jedes läuft auf einer eigenen kleinen Bahn um einen Mittelpunkt (deterministisch)
const bodenSchwarm = (t, extra = [], n = 56, mitte = PH) => { const L = []; for (let i = 0; i < n; i++) { const a0 = i * 2.399, r = 1.3 + (i * 37 % 100) / 100 * 8.5, v = 0.25 + (i % 5) * 0.06, a = a0 + t * v * (i % 2 ? 1 : -1) / Math.max(1, r * 0.4);
  const p = mitte.clone().add(V(Math.cos(a) * r * 0.75, 0.05, Math.sin(a) * r)), dir = (i % 2 ? 1 : -1); L.push({ p, ry: -a + (dir > 0 ? 0 : Math.PI), s: 0.9 + (i % 3) * 0.15 }); } return [...extra, ...L]; };
// Skorpion auf dem Körper: Kopf zeigt nach oben, Rücken zur Kamera (+z); kipp dreht die Laufrichtung in der Körperebene
const QK = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(V(-1, 0, 0), V(0, 0, 1), V(0, 1, 0)));
const aufKoerper = (p, kipp = 0, s = 0.5) => ({ p, q: QK.clone().multiply(new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), kipp)), s });
const kopfVon = (f) => S.kopf(f);
const cyanLicht = new THREE.PointLight("#3fd8ff", 0, 16, 1.5); Wt.scene.add(cyanLicht);
const gsPose = (o) => { GS.g.visible = true; GS.pose(o); GS.licht.intensity = 30; GS.bauchLicht.intensity = 12; };
const GSR = -Math.PI / 2;   // Riesen-Skorpion schaut nach −x
const staub = (t, t0, p, gr = 1) => { const u = (t - t0) / 0.9; if (u < 0 || u > 1) return; STAUB.forEach((s, i) => { const a = i * 0.4, r = gr * (0.6 + 2.2 * ease(u)); legen(s, p.clone().add(V(Math.cos(a) * r, 0.3 + 1.2 * u * ((i % 3) / 2), Math.sin(a) * r * 0.6))); s.scale.setScalar(gr * (0.6 + 1.2 * u)); s.material.opacity = 0.35 * (1 - u); }); };
const tropfen = (t, t0, p, gr = 1, gross = 1) => { const u = (t - t0) / 0.8; if (u < 0 || u > 1) return; TROPFEN.forEach((d, i) => { const a = i * 0.83, b = 0.4 + (i % 5) * 0.25, r = gr * 1.6 * ease(u); legen(d, p.clone().add(V(Math.cos(a) * r, Math.sin(b) * r - 2.5 * u * u * gr, Math.sin(a) * r * 0.5))); d.scale.setScalar((1 - 0.6 * u) * gross); }); };
const gischt = (t, t0, p) => { const u = (t - t0) / 1.0; if (u < 0 || u > 1) return; GISCHT.forEach((s, i) => { const a = i * 0.8, r = 0.6 + 2.6 * ease(u); legen(s, p.clone().add(V(Math.cos(a) * r, 3.5 * Math.sin(Math.PI * u) * (0.5 + (i % 4) / 6), Math.sin(a) * r))); s.scale.setScalar(1.2 * (1 - u) + 0.3); }); };

// =================== A: Dschungel-Lichtung, nachts. „Nicht bewegen.“ Ich stehe reglos, Leucht-Skorpione überall ===================
const T = { A2: Z[1] - 0.3, A3a: Z[1] + 2.2, A3b: 5.6, A3c: 7.3, A4a: Z[3] - 0.3, A4b: 10.0, B1: 11.2, B2: 12.35, B3a: 13.7, B3b: 14.8, B3c: 16.2, B4a: 17.5, B4b: 18.4, B5: 19.3, C1: 20.5, C1b: 21.5, C2: 22.5, C2b: 23.6, C3: 24.7 };
const still = { ges: "ernst", lid: 1, armL: 0.35, armR: 0.35, blinzeln: false };
const schwarmLicht = (p = ph(0, 1.2, 3), st = 9) => { cyanLicht.position.copy(p); cyanLicht.intensity = st; };
sh(T.A2, (t) => { dschungel(); kamera.fahrt(eio(anteil(t, 0, T.A2)), ph(0.2, 1.7, 14), ph(0.2, 1.75, 12.6), ph(0, 2.6, 0), ph(0, 2.65, 0), 40); stell(held, PH, 0, still); SW.setze(bodenSchwarm(t)); schwarmLicht(); });
sh(T.A3a, (t) => { dschungel(); kamera.fahrt(0, ph(0.15, 2.7, 7.6), ph(0.15, 2.7, 7.6), ph(0, 2.85, 0), ph(0, 2.85, 0), 42); stell(held, PH, 0, still); SW.setze(bodenSchwarm(t)); schwarmLicht(); });
// Ein Skorpion klettert Bauch → Brust → Bart → Wange → Stirn (drei Einstellungen, Kamera folgt)
const KW = [V(0.1, -2.1, 0.3), V(0.06, -1.35, 0.3), V(0.03, -0.62, 0.3), V(-0.26, -0.3, 0.28), V(-0.14, 0.0, 0.28), V(0.06, 0.12, 0.28)];   // Kopf: Mitte ≈ k − 0,18, Radius ≈ 0,45
const kletter = (t, k) => { const u = kl((t - T.A3a) / (T.A4a - T.A3a)), n = KW.length - 1, x = u * n, i = Math.min(n - 1, Math.floor(x)), f = eio(Math.min(1, x - i)); const d = KW[i + 1].clone().sub(KW[i]);
  return aufKoerper(k.clone().add(KW[i].clone().lerp(KW[i + 1], f)), Math.atan2(-d.x, d.y) + 0.08 * Math.sin(t * 14), 0.38); };
const kletterShot = (ende, kam) => sh(ende, (t) => { dschungel(); stell(held, PH, 0, still); const k = kopfVon(held); kam(t, k); SW.setze([kletter(t, k), ...bodenSchwarm(t, [], 24)]); schwarmLicht(k.clone().add(V(0, -1.0, 2.2)), 6); });
kletterShot(T.A3b, (t, k) => kamera.fahrt(0, k.clone().add(V(0.1, -1.55, 4.2)), k.clone().add(V(0.1, -1.55, 4.2)), k.clone().add(V(0, -1.7, 0)), k.clone().add(V(0, -1.7, 0)), 34));
kletterShot(T.A3c, (t, k) => kamera.fahrt(eio(anteil(t, T.A3b, T.A3c)), k.clone().add(V(0.1, -0.9, 3.4)), k.clone().add(V(0.1, -0.15, 3.2)), k.clone().add(V(0, -1.0, 0)), k.clone().add(V(0, -0.1, 0)), 34));
kletterShot(T.A4a, (t, k) => kamera.fahrt(eio(anteil(t, T.A3c, T.A4a)), k.clone().add(V(0.05, 0.1, 2.5)), k.clone().add(V(0.05, 0.1, 2.1)), k.clone().add(V(0, 0.08, 0)), k.clone().add(V(0, 0.08, 0)), 32));
// Mehrere Skorpione auf Kopf und Bart, dann der ganze Kopf besetzt; ich atme ruhig weiter
const KOPFSK = [[-0.25, -0.25, -0.3], [0.19, 0.07, 0.6], [-0.06, -0.58, 0.1], [0.27, -0.41, -0.8], [-0.22, 0.12, 0.9], [0.04, -0.74, -0.2], [0.07, 0.2, 2.6], [-0.37, -0.07, 1.8], [0.38, -0.15, -1.5], [-0.15, -0.48, -2.4], [0.2, -0.64, 2.2], [-0.01, -0.06, 0.4]];
const aufKopf = (t, k, n) => KOPFSK.slice(0, n).map(([x, y, w], i) => aufKoerper(k.clone().add(V(x + 0.03 * Math.sin(t * 3 + i), y + 0.035 * Math.sin(t * 2.4 + i * 2), 0.28)), w + 0.1 * Math.sin(t * 1.7 + i), 0.3));
sh(T.A4b, (t) => { dschungel(); const atmen = { ...still, atmen: t * 1.2 }; stell(held, PH, 0, atmen); const k = kopfVon(held); kamera.fahrt(eio(anteil(t, T.A4a, T.A4b)), k.clone().add(V(0.05, -0.15, 3.1)), k.clone().add(V(0.05, -0.12, 2.8)), k, k, 34);
  SW.setze(aufKopf(t, k, 6 + Math.round(2 * kl((t - T.A4a) / 0.8)))); schwarmLicht(k.clone().add(V(0, -0.6, 2.2)), 6); });
sh(T.B1, (t) => { dschungel(); stell(held, PH, 0, { ...still, atmen: t * 1.2 }); const k = kopfVon(held); kamera.fahrt(0, k.clone().add(V(0.08, -0.55, 4.8)), k.clone().add(V(0.08, -0.55, 4.8)), k.clone().add(V(0, -0.35, 0)), k.clone().add(V(0, -0.35, 0)), 36);
  SW.setze(aufKopf(t, k, 12)); schwarmLicht(k.clone().add(V(0, -0.6, 2.2)), 6); });

// =================== B: „Das hier ist es.“ Riesen-Skorpion bricht aus dem Dickicht, Jagd über die Lichtung ===================
sh(T.B2, (t) => { dschungel(); LK.dunst = 2.3; kamera.fahrt(0, ph(1.5, 0.9, 12), ph(1.5, 0.9, 12), ph(-1.5, 9, -60), ph(-1.5, 9, -60), 46); stell(held, PH, 0, still); SW.setze(bodenSchwarm(t)); schwarmLicht();
  legen(MOND, ph(-14, 50, -96)); MOND.scale.setScalar(9); legen(MONDHOF, ph(-14, 50, -96.5)); MONDHOF.scale.setScalar(20); });
// Er bricht rechts aus dem Dickicht (Schwenk nach rechts), ich drehe den Kopf
sh(T.B3a, (t) => { dschungel(); const a = T.B2, u = ease(kl((t - a) / 0.9)), sch = kl((t - a - 0.2) / 0.4);
  kamera.fahrt(eio(anteil(t, a, T.B3a)), ph(-6, 2.6, 13), ph(-5.6, 2.7, 12.6), ph(-1, 3.2, 0), ph(7, 5.2, -1), 52);
  stell(held, PH, 0.45 * sch, { ges: sch > 0.3 ? "geschockt" : "ernst", lid: sch > 0.3 ? 0 : 1, armL: 0.4 + 0.5 * sch, armR: 0.4 + 0.5 * sch, handL: "offen", handR: "offen", blickX: 0.8 * sch });
  SW.setze(bodenSchwarm(t, [], 30)); schwarmLicht(); gsPose({ t, gang: 1 - 0.7 * kl((t - a - 0.9) / 0.3), schere: 0.6 + 0.3 * Math.sin(t * 7), spreiz: 0.3 }); GS.g.position.copy(ph(24 - 8 * u, 0, -1)); GS.g.rotation.y = GSR;
  BLAETTER.forEach((b, i) => { const s = kl((t - a - 0.1) / 1.2); legen(b, ph(13.5 - s * (1 + (i % 5)) * 1.6, 2 + (i % 7) * 0.9 + 3.5 * s - 4.5 * s * s, -1 + ((i * 7) % 11 - 5) * 0.9), i + t * 6, t * 4 + i, i * 0.7); }); staub(t, a + 0.35, ph(12.5, 0, -1), 2.4); });
// Er greift an: eine Schere kracht neben mir in den Boden, ich ducke mich und renne nach links los
const lauf = (t) => -2.2 - 7.2 * (t - T.B3b);   // mein x (relativ) beim Rennen
sh(T.B3b, (t) => { dschungel(); const a = T.B3a, d = t - a, duck = Math.sin(Math.PI * kl(d / 0.5)), los = kl((d - 0.4) / 0.25), x = -los * 2.2 * kl((d - 0.4) / 0.7);
  kamera.fahrt(eio(anteil(t, a, T.B3b)), ph(-1, 2.3, 11), ph(-2.5, 2.3, 10.5), ph(2, 3.0, 0), ph(-3, 2.8, 0), 50);
  stell(held, ph(x, 0.08, 0), -Math.PI / 2 * los, { ges: "panik", lid: 0, renn: los, phase: t * 13, neig: 0.6 * duck, armL: 0.7 + 0.5 * duck, armR: 0.7 + 0.5 * duck, handL: "offen", handR: "offen" });
  SW.setze(bodenSchwarm(t, [], 24)); schwarmLicht(); const sl = ease(kl((d - 0.1) / 0.22)); gsPose({ t, gang: 0.3, schere: 0.8, arm: sl, spreiz: 0.2 }); GS.g.position.copy(ph(14, 0, -0.5)); GS.g.rotation.y = GSR - 0.25; staub(t, a + 0.3, ph(1.2, 0, 1.8), 1.3); });
// Jagd frontal: ich renne auf die Kamera zu, er dicht hinter mir, Scheren schnappen
const rennen = { ges: "panik", lid: 0, renn: 1, armL: 0.55, armR: 0.55, handL: "faust", handR: "faust" };
sh(T.B3c, (t) => { dschungel(); const x = lauf(t), p = ph(x, 0.08, 0.5 * Math.sin(t * 2.3)); kamera.fahrt(0, p.clone().add(V(-7.5, 1.8, 0.8)), p.clone().add(V(-7.5, 1.8, 0.8)), p.clone().add(V(1, 3.4, 0)), p.clone().add(V(1, 3.4, 0)), 50);
  stell(held, p, -Math.PI / 2, { ...rennen, phase: t * 13 }); SW.setze(bodenSchwarm(t, [], 18, p)); schwarmLicht(p.clone().add(V(-2, 1.4, 0)), 6);
  gsPose({ t, gang: 1, schere: 0.5 + 0.5 * Math.abs(Math.sin(t * 6)), arm: 0.25 * Math.abs(Math.sin(t * 4)), spreiz: 0.35 }); GS.g.position.copy(ph(x + 11, 0, 0.3 * Math.sin(t * 3))); GS.g.rotation.y = GSR; });
// Seitlich mitfahrend: ich renne vor seinen Beinen her
sh(T.B4a, (t) => { dschungel(); const x = lauf(t), p = ph(x, 0.08, 0.5 * Math.sin(t * 2.3)); kamera.fahrt(0, p.clone().add(V(-3.2, 2.5, 6.2)), p.clone().add(V(-3.2, 2.5, 6.2)), p.clone().add(V(1.6, 3.0, 0)), p.clone().add(V(1.6, 3.0, 0)), 52);
  stell(held, p, -Math.PI / 2, { ...rennen, phase: t * 13, blickX: 0.9 }); SW.setze(bodenSchwarm(t, [], 18, p));
  gsPose({ t, gang: 1, schere: 0.5 + 0.5 * Math.abs(Math.sin(t * 6)), arm: 0.2, spreiz: 0.35 }); GS.g.position.copy(ph(x + 8.6, 0, 0)); GS.g.rotation.y = GSR; });
// Er schneidet mir den Weg ab: ich rutsche mit den Füßen voran unter ihm durch (Froschperspektive), seine Scheren schlagen neben mir ein
const SL = ph(-34, 0, 1), rutsch = (t) => SL.clone().add(V(11 - 15 * ease(kl((t - T.B4a) / 1.8)), 0.12, 0));
const rutschPose = { liegen: 1, ges: "panik", lid: 0, armL: 2.3, armR: 2.3, handL: "offen", handR: "offen" };
sh(T.B4b, (t) => { dschungel(); const a = T.B4a; kamera.fahrt(eio(anteil(t, a, T.B4b)), SL.clone().add(V(14, 0.7, 7.5)), SL.clone().add(V(12.5, 0.7, 7.5)), SL.clone().add(V(7, 3.0, 0)), SL.clone().add(V(3.5, 3.4, 0)), 58);
  const p = rutsch(t); stell(held, p, -Math.PI / 2, rutschPose); gsPose({ t, gang: 0.2, schere: 0.9, arm: ease(kl((t - a - 0.15) / 0.25)), spreiz: 0.15 }); GS.g.position.copy(SL); GS.g.rotation.y = Math.PI / 2;
  staub(t, a + 0.38, SL.clone().add(V(12, 0, 0)), 1.4); staub(t, a, p.clone().add(V(1.5, 0, 0)), 0.8); });
sh(T.B5, (t) => { dschungel(); kamera.fahrt(0, SL.clone().add(V(0.6, 0.55, 11)), SL.clone().add(V(0.6, 0.55, 11)), SL.clone().add(V(0, 3.3, 0)), SL.clone().add(V(0, 3.3, 0)), 62);
  const p = rutsch(t); stell(held, p, -Math.PI / 2, rutschPose); gsPose({ t, gang: 0.15, schere: 0.6, spreiz: 0.2 }); GS.g.position.copy(SL); GS.g.rotation.y = Math.PI / 2; staub(t, T.B4b - 0.4, p.clone().add(V(1.6, 0, 0)), 0.7); });
// Auf dem Rücken: ein Bein rammt knapp neben meinen Kopf (Untersicht)
const LIEG = SL.clone().add(V(-6, 0.12, 9.5)), BEIN = 1;   // Bein 1 = linke Körperseite (zu mir hin), zweites von vorn
const kopfLieg = () => LIEG.clone().add(V(4.1, 0.4, 0));   // Kopf liegt Richtung +x (Füße −x)
sh(T.C1, (t) => { dschungel(); const a = T.B5, sl = ease(kl((t - a - 0.42) / 0.16)), H0 = kopfLieg();
  kamera.fahrt(0, H0.clone().add(V(-2.6, 0.55, 3.6)), H0.clone().add(V(-2.6, 0.55, 3.6)), H0.clone().add(V(0.9, 2.6, -1.4)), H0.clone().add(V(0.9, 2.6, -1.4)), 64);
  stell(held, LIEG, -Math.PI / 2, { liegen: 1, ges: "angst", lid: 0, armL: 0.9, armR: 0.9, handL: "offen", handR: "offen" });
  gsPose({ t, gang: 0, schere: 0.7, spreiz: 0.2 }); GS.g.rotation.y = Math.PI / 2; GS.g.position.copy(SL); const b = GS.beine[BEIN]; const fuss = GS.welt(b.fuss), ziel = H0.clone().add(V(0.5, -0.5, -0.95)); GS.g.position.add(V(ziel.x - fuss.x, 0, ziel.z - fuss.z));
  b.o.rotation.x -= 0.75 * (1 - sl); staub(t, a + 0.58, ziel, 0.7); });

// =================== C: Küste mit Portal. Der Stachel – ich fange ihn mit einer Hand ===================
const PK = KU.pos(3, 0.05 + FELS_H, 6), DIRG = V(-1, 0, -0.25).normalize(), GRY = Math.atan2(-DIRG.x, -DIRG.z);   // Skorpion links von mir, schaut zu mir
const GSK = (() => { GS.g.position.set(0, 0, 0); GS.g.rotation.y = GRY; GS.pose({ schlag: 1, spreiz: 0.8 }); const tip = GS.spitze(); const ziel = PK.clone().add(DIRG.clone().multiplyScalar(0.7)); return V(ziel.x - tip.x, KU.pos(0, 0.02, 0).y, ziel.z - tip.z); })();
const FANG = (() => { GS.g.position.copy(GSK); GS.g.rotation.y = GRY; GS.pose({ schlag: 1, spreiz: 0.8 }); return GS.spitze(); })();   // hier fängt meine Hand den Stachel
const RK = S.richt(PK, GSK), RKa = RK + (RK < 0 ? 2 * Math.PI : 0), perp = V(-DIRG.z, 0, DIRG.x).multiplyScalar(-1);   // perp zeigt von der Linie Ich–Skorpion zur Kamera-Seite (+z)
const kuesteAn = (t) => { KU.an(t); nachtWelt({ dunst: 1.2, farbe: "#123344" }); legen(FELS, KU.pos(3, FELS_H / 2 + 0.02, 6)); };
const gsKueste = (t, schlag) => { gsPose({ t, gang: 0, schere: 0.6, spreiz: 0.45, hoch: 0.85, schlag }); GS.g.position.copy(GSK); GS.g.rotation.y = GRY; };
// Totale: Portal am Himmel, Skorpion links, ich rechts mit dem Rücken zur Kamera
sh(T.C1b, (t) => { kuesteAn(t); kamera.fahrt(eio(anteil(t, T.C1, T.C1b)), PK.clone().add(V(2.5, 1.6, 13.5)), PK.clone().add(V(2.3, 1.7, 12.8)), PK.clone().add(V(-4.5, 4.0, -8)), PK.clone().add(V(-4.5, 4.1, -8)), 52);
  stell(held, PK, Math.PI, { ges: "ernst", armL: 0.35, armR: 0.35 }); gsKueste(t, 0); });
// Er sticht blitzschnell zu, ich drehe mich um und hebe die Hand
sh(T.C2, (t) => { kuesteAn(t); const a = T.C1b, sch = ease(kl((t - a - 0.25) / 0.33)), dreh = ease(kl((t - a - 0.1) / 0.3));
  kamera.fahrt(eio(anteil(t, a, T.C2)), PK.clone().add(perp.clone().multiplyScalar(9)).add(V(1.5, 3.2, 0)), PK.clone().add(perp.clone().multiplyScalar(8.5)).add(V(1.0, 3.4, 0)), GSK.clone().add(V(0, 9, 0)), FANG.clone().add(V(0, -1.2, 0)), 50);
  stell(held, PK, Math.PI + (RKa - Math.PI) * dreh, { ges: "ernst", armL: 0.4, zielR: dreh > 0.6 ? aufStrahl(FANG, held) : undefined, armR: 0.4 + 2.0 * dreh, handR: sch > 0.95 ? "faust" : "offen" }); gsKueste(t, sch); });
// Halbnah: ich fange den Stachel mühelos, Staub wirbelt auf, ich schaue gelassen
sh(T.C2b, (t) => { kuesteAn(t); const a = T.C2; kamera.fahrt(0, PK.clone().add(DIRG.clone().multiplyScalar(3.2)).add(perp.clone().multiplyScalar(4.6)).add(V(0, 3.6, 0)), PK.clone().add(DIRG.clone().multiplyScalar(3.2)).add(perp.clone().multiplyScalar(4.6)).add(V(0, 3.6, 0)), PK.clone().add(V(0, 4.0, 0)), PK.clone().add(V(0, 4.0, 0)), 46);
  stell(held, PK, RK, { ges: "ernst", zielR: aufStrahl(FANG, held), handR: "faust", armL: 0.4 }); gsKueste(t, 1); staub(t, a - 0.05, PK.clone().add(V(0, -FELS_H, 0)), 1.6); tropfen(t, a - 0.1, FANG, 0.9); });
// Nah, leicht untersichtig: überlegener, skeptischer Blick zur Seite
sh(T.C3, (t) => { kuesteAn(t); const Ck = PK.clone().add(DIRG.clone().multiplyScalar(1.8)).add(perp.clone().multiplyScalar(3.4)).add(V(0, 3.5, 0)); kamera.fahrt(0, Ck, Ck, PK.clone().add(V(0, 4.55, 0)), PK.clone().add(V(0, 4.55, 0)), 46);
  stell(held, PK, RK, { ges: "skeptisch", zielR: aufStrahl(FANG, held), handR: "faust", armL: 0.4, blickX: -0.6 }); gsKueste(t, 1); tropfen(t, T.C2b - 0.3, FANG, 0.6); });
// Detail: fester Griff um die Spitze des Stachels, Tropfen spritzen ab (Zoom)
sh(Z[5], (t) => { kuesteAn(t); const a = T.C3, q = eio(anteil(t, a, Z[5])); stell(held, PK, RK, { ges: "skeptisch", zielR: FANG, handR: "faust", armL: 0.4 });
  kamDann(q, FANG.clone().add(perp.clone().multiplyScalar(2.0)).add(V(0.25, -0.3, 0)), FANG.clone().add(perp.clone().multiplyScalar(1.4)).add(V(0.15, -0.2, 0)), () => { stell(held, PK, RK, { ges: "skeptisch", zielR: aufStrahl(FANG, held), handR: "faust", armL: 0.4 }); return [FANG, FANG]; }, 36); gsKueste(t, 1); tropfen(t, a, FANG, 0.3, 0.4); tropfen(t, a + 0.7, FANG, 0.25, 0.35); });

// =================== D: Rückblende auf dem Schiff „The Good Company“, Nacht, Regen, Lampions ===================
const schiffAn = (t, o = {}) => { SC.an(t, { schaukeln: 0.35, ...o }); nachtWelt({ dunst: 1.0, farbe: "#1a2430", gewitter: 1 }); };
const DP = (x, y, z) => SC.deckPos(x, z).add(V(0, y, 0)); const P_HJ = () => DP(2.4, 0, 0.9), P_BL = () => DP(0.9, 0, 0.5), P_MU = () => DP(4.0, 0, -0.7), P_RO = () => DP(-0.4, 0, -0.9), P_DU = () => DP(4.8, 0, 1.4);
const SWp = (x, y, z) => V(16000 + x, y, 8000 + z);   // ruhender Bezugspunkt fürs Schiff (Kamera schaukelt nicht mit)
const zittern = (t) => V(0.02 * Math.sin(t * 41), 0.015 * Math.sin(t * 37 + 1), 0);
const RYJ = 0.1, FW = V(Math.sin(RYJ), 0, Math.cos(RYJ));
const glasPose = (ges, extra = {}) => ({ ges, zielR: "brust", handR: "faust", armL: 0.4, ...extra });
const glasAn = (f, t, zit = 1) => { const g = tragen(GLAESER[0], f, true, -0.24, 0.08); g.position.add(zittern(t).multiplyScalar(zit)); return g; };
const kippZuMund = (gl, hB, hM, a) => { const v = new THREE.Vector3(); CAM.getWorldDirection(v); const sx = hM.clone().project(CAM).x - hB.clone().project(CAM).x; gl.quaternion.setFromAxisAngle(v, (sx >= 0 ? 1 : -1) * a); };
const regenUm = (t, p) => RG.setze(t, p, { rx: 6, ry: 8, rz: 5 });
// Detail: meine zitternde Hand mit dem Weinglas im Regen (Match-Cut zur Hand mit dem Stachel)
const D1e = Z[5] + 1.5;
sh(D1e, (t) => { schiffAn(t); const h = P_HJ(); stell(heldJ, h, RYJ, glasPose("nervoes"));
  kamDann(eio(anteil(t, Z[5], D1e)), h.clone().add(FW.clone().multiplyScalar(2.3)).add(V(0.2, 2.5, 0)), h.clone().add(FW.clone().multiplyScalar(1.95)).add(V(0.18, 2.48, 0)), () => { const g = glasAn(heldJ, t, 1.6).position.clone().add(V(0, 0.36, 0)); return [g, g]; }, 30);
  regenUm(t, GLAESER[0].position.clone().add(V(0, 1, 0))); blitze(t, [Z[5] + 0.8]); });
// Eine zweite Hand legt sich beruhigend über das Glas
sh(Z[6], (t) => { schiffAn(t); const h = P_HJ(); stell(heldJ, h, RYJ, glasPose("nervoes"));
  kamDann(eio(anteil(t, D1e, Z[6])) * 0.6, h.clone().add(FW.clone().multiplyScalar(2.7)).add(V(-0.1, 2.6, 0)), h.clone().add(FW.clone().multiplyScalar(2.7)).add(V(-0.35, 2.6, 0)), () => { const g = glasAn(heldJ, t, 0.8).position.clone(); return [g.clone().add(V(0, 0.45, 0)), g.clone().add(V(-0.15, 0.5, 0))]; }, 34);
  const g = GLAESER[0].position.clone(), u = ease(anteil(t, D1e + 0.15, D1e + 0.8)); stell(blond, h.clone().add(V(-1.0, 0, 0.5)), 0.35, { ges: "liebevoll", zielL: g.clone().add(V(-0.55 * (1 - u), 0.9 + 0.5 * (1 - u), 0.05)), handL: "offen", armR: 0.4 });
  regenUm(t, g.clone().add(V(0, 1, 0))); });
// Halbtotale: der Blonde im Anzug legt mir die Hand auf die Schulter, beide lächeln
sh(Z[6] + 1.4, (t) => { schiffAn(t); const h = P_HJ(); kamera.fahrt(0, h.clone().add(V(-0.6, 3.4, 8.2)), h.clone().add(V(-0.6, 3.4, 8.2)), h.clone().add(V(-0.9, 3.0, 0)), h.clone().add(V(-0.9, 3.0, 0)), 42);
  stell(heldJ, h, 0.15, glasPose("froh")); glasAn(heldJ, t, 0.3); stell(blond, h.clone().add(V(-1.7, 0, -0.1)), 0.25, { ges: "grinsen", zielL: kopfVon(heldJ).add(V(-0.55, -1.05, 0.1)), handL: "offen", armR: 0.4 }); regenUm(t, h.clone().add(V(0, 3, 2))); });
// Halbnah: ich halte das Glas dankbar und lächle mit geschlossenen Augen
sh(Z[7], (t) => { schiffAn(t); const h = P_HJ(); kamera.fahrt(0, h.clone().add(V(0.1, 3.4, 5.6)), h.clone().add(V(0.1, 3.4, 5.6)), h.clone().add(V(0, 3.1, 0)), h.clone().add(V(0, 3.1, 0)), 40);
  stell(heldJ, h, RYJ, glasPose("stolz")); glasAn(heldJ, t, 0.2); regenUm(t, h.clone().add(V(0, 3, 2))); });
// Nah, fast im Profil: ich setze das Glas an und trinke
sh(Z[7] + 1.4, (t) => { schiffAn(t); const h = P_HJ(), k = kopfVon(heldJ); kamera.fahrt(0, k.clone().add(V(2.0, -0.35, 2.1)), k.clone().add(V(2.0, -0.35, 2.1)), k.clone().add(V(0, -0.5, 0)), k.clone().add(V(0, -0.5, 0)), 38);
  const sc = ease(kl((t - Z[7] - 0.1) / 0.45)), basis = { ges: "stolz", seite: 0.7, handR: "faust", armL: 0.4 };
  stell(heldJ, h, RYJ, { ...basis, zielR: "brust" }); const hB = Fg.handPos(heldJ, true).clone(); stell(heldJ, h, RYJ, { ...basis, zielR: "mund" }); const hM = Fg.handPos(heldJ, true).clone();
  stell(heldJ, h, RYJ, { ...basis, zielR: sc <= 0.001 ? "brust" : sc >= 0.999 ? "mund" : hB.clone().lerp(hM, sc) }); const gl = tragen(GLAESER[0], heldJ, true, -0.24 + 0.1 * sc, 0.08); kippZuMund(gl, hB, hM, 1.0 * sc); regenUm(t, h.clone().add(V(0, 4, 2))); });
// Die Hand verliert den Halt, das Glas kippt, die Beine geben nach
sh(Z[8], (t) => { schiffAn(t); const h = P_HJ(), a = Z[7] + 1.4, u = ease(kl((t - a) / 1.1)); kamera.fahrt(0, h.clone().add(V(-0.8, 3.1, 8.6)), h.clone().add(V(-0.8, 3.1, 8.6)), h.clone().add(V(-0.8, 2.6, 0)), h.clone().add(V(-0.8, 2.6, 0)), 44);
  stell(heldJ, h, RYJ, { ges: "schwindelig", kipp: -0.35 * u, neig: 0.25 * u, zielR: "brust", handR: u > 0.2 ? "offen" : "faust", armL: 0.4 + 0.5 * u, handL: "offen" }); heldJ.position.y -= 0.6 * u;
  const g0 = zurKam(Fg.handPos(heldJ, true).clone().add(V(0, -0.24, 0)), 0.08), f = kl((t - a - 0.25) / 0.6); legen(GLAESER[0], g0.clone().add(V(0.25 * f, -1.8 * f * f, 0.1 * f)), 0, 0, 1.6 * f);
  stell(blond, h.clone().add(V(-1.8, 0, -0.3)), 0.3, { ges: "cool", armR: 0.5, armL: 0.4 }); tragen(GLAESER[1], blond, false, -0.24); regenUm(t, h.clone().add(V(0, 3, 2))); });
// Ich breche auf dem Deck zusammen; der Blonde fängt das Glas und schaut auf mich herab
sh(Z[9] - 0.2, (t) => { schiffAn(t); const h = P_HJ(), a = Z[8], u = ease(kl((t - a) / 0.5)); kamera.fahrt(eio(anteil(t, a, Z[9] - 0.2)) * 0.3, h.clone().add(V(-0.3, 2.9, 8.4)), h.clone().add(V(-0.3, 2.8, 7.9)), h.clone().add(V(-0.5, 2.45, 0)), h.clone().add(V(-0.5, 2.45, 0)), 48);
  stell(heldJ, h.clone().add(V(2.0, 0, 1.1)), Math.PI / 2, { liegen: u, ges: "ko", armL: 1.0, armR: 0.8 });
  const fange = h.clone().add(V(-0.7, 2.5, 0.2)), f = ease(kl((t - a) / 0.35)); const pb = h.clone().add(V(-1.4, 0, -0.5)); stell(blond, pb, S.richt(pb, h.clone().add(V(1, 0, 1.1))) * 0.4, { ges: t > a + 0.9 ? "grinsen" : "cool", zielL: fange, handL: "faust", armR: 0.4, blickY: 0.9 });
  legen(GLAESER[0], zurKam(Fg.handPos(blond, false).clone().add(V(0, -0.24 + 0.5 * (1 - f), 0)), 0.08)); regenUm(t, h.clone().add(V(0, 3, 2))); blitze(t, [a + 1.2]); });
// Froschperspektive: alle vier stehen über mir und lachen
sh(Z[10] - 0.15, (t) => { schiffAn(t); const m = P_HJ().add(V(0.4, 0, 0.6)), C = m.clone().add(V(0, 0.45, 0.9)); kamera.fahrt(0, C, C, m.clone().add(V(0, 6.2, -2.4)), m.clone().add(V(0, 6.2, -2.4)), 74);
  [[blond, -0.8, -2.2], [muskel, 1.15, -2.5], [rot, -2.3, -1.15], [dunkel, 2.45, -1.0]].forEach(([f, dx, dz], i) => { const p = m.clone().add(V(dx, 0, dz)); stell(f, p, S.richt(p, C), { ges: "lachen", armR: 1.4, handR: "faust", armL: 0.5, blickY: 1, neig: 0.2, huepf: 0.06 * Math.abs(Math.sin(t * 8 + i)) }); tragen(GLAESER[i + 1], f, true, -0.24); });
  RG.setze(t, m.clone().add(V(0, 5, -1)), { rx: 6, ry: 10, rz: 6 }); blitze(t, [Z[9] + 2.4]); });
// „Auf den Plan, meine Herren.“ – der Blonde stößt an
sh(Z[11], (t) => { schiffAn(t); const b = P_BL(), k = kopfVon(blond); kamera.fahrt(eio(anteil(t, Z[10] - 0.15, Z[11])) * 0.4, k.clone().add(V(0.4, -0.3, 4.4)), k.clone().add(V(0.4, -0.3, 3.8)), k.clone().add(V(0.2, -0.5, 0)), k.clone().add(V(0.2, -0.5, 0)), 40);
  stell(blond, b, 0.2, { spricht: true, ges: "schadenfroh", armR: 2.0, handR: "faust", armL: 0.4 }); const g = tragen(GLAESER[1], blond, true, -0.24).position, an_ = ease(kl((t - Z[10] - 0.9) / 0.25));
  // die anderen drei stehen knapp außerhalb des Bildes, nur Arme mit Gläsern kommen herein und stoßen an
  [[rot, -2.3, 0.8, false, -1], [muskel, 2.5, 0.7, true, 1], [dunkel, 2.2, 1.6, true, 0.6]].forEach(([f, dx, dz, re, s], i) => { stell(f, b.clone().add(V(dx, 0, dz)), 0, { ges: "grinsen", [re ? "zielR" : "zielL"]: g.clone().add(V(s * (0.25 + 0.7 * (1 - an_)), 0.28 - 0.08 * i, 0.15)), [re ? "handR" : "handL"]: "faust", [re ? "armL" : "armR"]: 0.4 });
    tragen(GLAESER[i + 2], f, re, -0.24).rotation.z = -s * 0.15; }); regenUm(t, b.clone().add(V(0, 4, 2))); });

// =================== E: Über Bord, Sturm, Bermuda-Dreieck ===================
const sturmAn = (t, s = 1.4) => { SC.an(t, { schaukeln: s }); nachtWelt({ dunst: 1.4, farbe: "#101c26", gewitter: 1 }); };
const UEBER = SWp(4, 0, 12);   // hier lande ich im Wasser (neben dem Schiff)
// Totale: das Schiff schwankt im Sturm, der Muskelprotz wirft mich über die Reling
sh(Z[11] + 1.9, (t) => { sturmAn(t); const a = Z[11], u = kl((t - a - 0.4) / 1.2); kamera.fahrt(0, SWp(4.6, 7.0, 15.5), SWp(4.6, 7.0, 15.5), SWp(2.8, 6.5, 2.5), SWp(2.8, 6.5, 2.5), 46);
  const r0 = DP(3.0, 0, 2.4), w = ease(kl((t - a - 0.15) / 0.3)); stell(muskel, DP(2.3, 0, 1.6), 0.4, { ges: "grinsen", armL: 1.0 + 1.4 * w - 1.0 * u, armR: 1.0 + 1.4 * w - 1.0 * u, handL: "offen", handR: "offen" });
  const flug = u <= 0 ? r0.clone().add(V(0, 1.1 * w, 0)) : r0.clone().add(V(0.6 * u, 1.1 + 2.6 * Math.sin(Math.PI * Math.min(1, u * 0.9)) - 6.5 * u * u, 6.5 * u));
  stell(heldJ, flug, 0.4, { ges: "ko", lid: 1, armL: 2.2, armR: 2.0, handL: "offen", handR: "offen", kipp: 1.6 * u }); [[blond, -0.6], [rot, 0.7], [dunkel, 4.4]].forEach(([f, x]) => stell(f, DP(x, 0, 1.4), 0.2, { ges: "lachen", armR: 1.4 }));
  RG.setze(t, SWp(3, 6, 12), { rx: 18, ry: 14, rz: 14 }); blitze(t, [a + 0.35, a + 1.5]); Al.blitz(t - a > 0.3 && t - a < 0.55, SWp(-30, 70, -70), SWp(-24, 8, -70)); });
// Vogelperspektive: ich falle strampelnd in die Wellen
sh(Z[11] + 3.3, (t) => { sturmAn(t); const a = Z[11] + 1.9, u = kl((t - a) / 1.1), oben = UEBER.clone().add(V(0, 6.5, 0)), unten = UEBER.clone().add(V(0, -0.3, 0));
  kamera.fahrt(0, UEBER.clone().add(V(0.3, 13.5, 1.0)), UEBER.clone().add(V(0.3, 13.5, 1.0)), UEBER.clone().add(V(0, 1.5, 0)), UEBER.clone().add(V(0, 1.5, 0)), 54);
  stell(heldJ, oben.clone().lerp(unten, u * u), 0.3, { ges: "panik", lid: 0, renn: 1, phase: t * 14, armL: 2.4, armR: 2.4, handL: "offen", handR: "offen", kipp: 0.3 * Math.sin(t * 9) }); gischt(t, a + 1.0, unten.clone().add(V(0, 0.4, 0)));
  RG.setze(t, UEBER.clone().add(V(0, 5, 0)), { rx: 10, ry: 14, rz: 10 }); });
// Unter Wasser, Blick nach oben: das Schiff, die vier winken spöttisch
sh(Z[12] - 1.4, (t) => { SC.an(t, { schaukeln: 0.9 }); nachtWelt({ dunst: 3.0, farbe: "#031620", gewitter: 1 }); Wt.boden.visible = false; const a = Z[11] + 3.3, C = UEBER.clone().add(V(0, -3.6 - 0.5 * (t - a), -2.5));
  kamera.fahrt(0, C, C, SWp(3.2, 6.8, 3), SWp(3.2, 6.8, 3), 50); legen(WD, UEBER.clone().add(V(0, 0.15, -4)));
  [[blond, 1.0], [muskel, 2.4], [rot, 3.8], [dunkel, 5.2]].forEach(([f, x], i) => stell(f, DP(x, 0, 3.0), 0, { ges: "lachen", armR: 2.2 + 0.3 * Math.sin(t * 7 + i), handR: "offen", armL: 0.5, blickY: 1 }));
  BLASEN.forEach((b, i) => { const s = ((t - a) * (0.8 + (i % 5) * 0.2) + i * 0.13) % 2.2; legen(b, C.clone().add(V(Math.sin(i * 1.7) * 1.6, 1.2 + s * 2.4, Math.cos(i * 2.1) * 1.0 - 2.2))); }); });
// Schwarzblende
sh(Z[12] - 0.1, (t) => { Wt.himmel.visible = false; Wt.boden.visible = false; kamera.fahrt(0, V(0, -500, 0), V(0, -500, 0), V(0, -600, 0), V(0, -600, 0), 40); });

// =================== F: Offenes Meer, Insel, zehn Jahre Training, die vier Gesichter ===================
sh(Z[13] - 0.6, (t) => { SC.an(t, { schaukeln: 0, sturm: 1.8 }); SC.S.visible = false; nachtWelt({ dunst: 1.3, farbe: "#0c1a24", gewitter: 1 }); const a = Z[12] - 0.1, u = eio(anteil(t, a, Z[13] - 0.6)), m = SWp(0, 0, 40);
  kamera.fahrt(u, m.clone().add(V(0, 5.5, 0)), m.clone().add(V(0, 3.4, 0)), m.clone().add(V(0, 18, -60)), m.clone().add(V(0, -5, -60)), 52);
  legen(SILH, m.clone().add(V(0, -0.5, -170))); const f = blitze(t, [a + 1.6, a + 2.0]); SILH.visible = f > 0.05; RG.setze(t, m.clone().add(V(0, 6, -6)), { rx: 26, ry: 14, rz: 26 });
  if (f > 0.05) Al.blitz(true, m.clone().add(V(-18, 70, -160)), m.clone().add(V(-12, 2, -160))); });
// Eine dunkle Silhouette stemmt im Gewitter eine Steinkugel an einer einsamen Küste
sh(Z[14] - 0.1, (t) => { IN.an(t); nachtWelt({ dunst: 1.4, farbe: "#0c1820", gewitter: 1 }); const a = Z[13] - 0.6, p = IN.pos(0, 0.05, 0), h = 0.5 + 0.5 * Math.sin((t - a) * 2.2 - 1.2);
  kamera.fahrt(eio(anteil(t, a, Z[14] - 0.1)) * 0.5, IN.pos(1.3, 2.5, 8.4), IN.pos(1.1, 2.6, 7.6), IN.pos(0, 4.2, 0), IN.pos(0, 4.4, 0), 46);
  stell(schatten, p, Math.PI, { ges: "ernst", blinzeln: false, zielL: IN.pos(-0.75, 3.4 + 1.8 * h, 0.2), zielR: IN.pos(0.75, 3.4 + 1.8 * h, 0.2), handL: "offen", handR: "offen" }); const hL = Fg.handPos(schatten, false), hR = Fg.handPos(schatten, true);
  legen(IN.kugel, hL.clone().add(hR).multiplyScalar(0.5).add(V(0, 1.0, -0.1)));
  const f = blitze(t, [a + 0.5, a + 2.3, a + 2.6]); Al.blitz(f > 0.2, IN.pos(14, 60, -60), IN.pos(9, 0, -60)); RG.setze(t, IN.pos(0, 5, 4), { rx: 14, ry: 12, rz: 10 }); });
// Die vier Gesichter auf Polaroids schweben ins Bild
sh(Z[14] + 2.2, (t) => { PO.an(t); S.innen({ pos: PO.P, H: 12 }, 8, "#ffc888", 4); const a = Z[14] - 0.1, C = PO.P(0, 5.2, 6); kamera.fahrt(0, C, C, C.clone().add(V(0, 0, -5)), C.clone().add(V(0, 0, -5)), 52);
  PO.vier.forEach((g, i) => { const u = ease(kl((t - a - i * 0.22) / 0.7)), x = (i % 2 ? 1 : -1) * 1.0, y = (i < 2 ? 1 : -1) * 1.15; legen(g, C.clone().add(V(x * (0.6 + 0.4 * u), y + (1 - u) * -6, -3.4)), 0, 0, (i % 2 ? -1 : 1) * (0.12 + 0.3 * (1 - u))); }); });
// Die Wäscheleine mit den Polaroids: Freundschaft, das Schiff für 48.000 Dollar, Anstoßen
sh(DAUER + 5, (t) => { PO.an(t); S.innen({ pos: PO.P, H: 12 }, 8, "#ffc888", 4); const a = Z[14] + 2.2, u = eio(anteil(t, a, DAUER)), x = -9.5 + 18.5 * u;
  kamera.fahrt(0, PO.P(x, 6.4, 4.2), PO.P(x, 6.4, 4.2), PO.P(x + 0.9, 6.15, -0.5), PO.P(x + 0.9, 6.15, -0.5), 40); });

Wt.scene.attach(IN.kugel); IN.kugel.visible = false;   // Kugel in Weltkoordinaten stellen
const TEILE = [MOND, MONDHOF, WD, SILH, FELS, IN.kugel, ...GLAESER, ...TROPFEN, ...STAUB, ...BLASEN, ...GISCHT, ...BLAETTER];
B.start({ untertitel: false, nach: () => { S.nach(); }, grund: (t) => { S.grund(t); DS.g.visible = false; KU.g.visible = false; SC.g.visible = false; SC.S.visible = true; IN.g.visible = false; PO.g.visible = false; PO.vier.forEach(g => { g.visible = false; }); PO.licht.intensity = 0;
  GS.g.visible = false; GS.pose({}); GS.licht.intensity = 0; GS.bauchLicht.intensity = 0; SW.setze([]); RG.im.visible = false; cyanLicht.intensity = 0; SC.lichter.forEach(l => { l.intensity = 0; }); TEILE.forEach(o => { o.visible = false; o.quaternion.identity(); }); Al.blitz(false); Wt.grade.uniforms.uFlash.value = 0; Wt.U.uGewitter.value = 0; LK.dunst = 1; LK.dunstFarbe = null; Wt.himmel.visible = true; Wt.boden.visible = true; } });
