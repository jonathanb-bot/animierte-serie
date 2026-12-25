// Bausteine für Folgen im neuen Look (22.12., Vorproduktion b22–b24): Helfer, unser Haus in der VORSTADT, Zimmer-Baukasten, Schlafzimmer, Bett-Posen.
// Aus quer-q06n herausgezogen, damit nicht jede Folge von vorn anfängt. Nur in neuen Folgen benutzen (nach B.neuerLook(); await B.laden()).
import * as B from "./folge.js";
import * as O from "./objekte.js";
const { V, licht, kamera, lerpV, Fg, Al, Rq, Wt, Z_, THREE } = B;
export const std = (o) => new THREE.MeshStandardMaterial({ roughness: 0.8, ...o });
export const phys = (c, r = 0.4, cc = 0.4) => new THREE.MeshPhysicalMaterial({ color: c, roughness: r, clearcoat: cc });
export const box = (w, h, d, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
export const kug = (r, m, s = 16) => new THREE.Mesh(new THREE.SphereGeometry(r, s, Math.max(8, s * 0.7 | 0)), m);
export const zyl = (r1, r2, h, m, s = 16) => new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, s), m);
export const zuf = (s) => () => (s = (s * 16807) % 2147483647) / 2147483647;
export const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const FONT = (px) => `900 ${px}px 'Inter Display', Inter, sans-serif`;
export const HUEFT = (f) => (f.userData.s.kind ? 262 : 338) * Fg.F2.U * f.scale.y - 0.1;
export const stell = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); if (pose.sitz > 1.5) f.position.y -= HUEFT(f); Fg.pose(f, pose); return f; };
export const richt = (von, nach) => Math.atan2(nach.x - von.x, nach.z - von.z);
export const geh = (f, p0, p1, t, t0, t1, pose = {}, renn = false) => { const a = kl((t - t0) / (t1 - t0)); return stell(f, lerpV(p0, p1, a), richt(p0, p1), { ...(a > 0 && a < 1 ? (renn ? { renn: 1 } : { lauf: 1 }) : {}), phase: t * (renn ? 9 : 6), ...pose }); };
export const kopf = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
// Gesicht nah: Kamera steht vor der Figur (abst), etwas seitlich
export const nahK = (q, f, abst, seite = 0, h = 0, fov = 42, dreh = 0.6) => { const k = kopf(f); const y = k.y - f.position.y; kamera.fahrt(q, f.localToWorld(V(seite / f.scale.x, (y + h) / f.scale.y, abst / f.scale.z)), f.localToWorld(V(seite * 0.85 / f.scale.x, (y + h) / f.scale.y, (abst - dreh) / f.scale.z)), k.clone().add(V(0, -0.35, 0)), k.clone().add(V(0, -0.3, 0)), fov); };
export const cut = (t, tc) => { Wt.grade.uniforms.uWisch.value = Math.max(Wt.grade.uniforms.uWisch.value, B.wisch(t, tc - 0.06)); };
export const teil = (t, grenzen) => { let k = 0; for (let j = 0; j < grenzen.length; j++) if (t >= grenzen[j]) k = j + 1; return k; };
export const anteil = (t, a, b) => kl((t - a) / Math.max(0.01, b - a));
export const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en: en || de }), einheit: "", farbe }; };
export const kz = (wer, text, farbe = "#4ef07a", groesse = 1) => { const sp = Al.kopfzahl(wer.isVector3 ? wer : Fg.kopfPos(wer).add(V(0, 1.4, 0)), text, { farbe, groesse }); sp.material.depthTest = false; return sp; };
export const weg = (o) => { o.visible = false; Wt.scene.add(o); return o; };   // anlegen, unsichtbar
// Wortzeit mit Übersetzung: const wz = wortzeit({ schlitz: "slot" }) – fehlt das Wort, ungefähre Stelle in der Zeile
export const wortzeit = (EN) => (w, i, frac = 0.4) => { try { return B.F.wz(B.SPRACHE === "en" ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { return B.F.Z[i] + frac * (B.F.E[i] - B.F.Z[i]); } };

// ---------- Licht ----------
export const L = { letzt: null, fill: 0 };
const FILL = new THREE.PointLight("#fff0e0", 0, 24, 1.2), RL = new THREE.PointLight("#ffe8c8", 0, 30, 1.3); Wt.scene.add(FILL, RL);
export const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Al.VORSTADT.nacht(false); Wt.hemi.intensity = 0.95; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); L.letzt = () => licht(1.3, "#fff4e0", 0.9, "#ffffff"); };
export const abend = () => { Wt.U.uTag.value = 0.6; Wt.U.uWolken.value = 0.6; Wt.U.uAbend.value = 1; Al.VORSTADT.nacht(true); Wt.hemi.intensity = 0.85; Wt.hemi.color.set("#ffd0b0"); Wt.hemi.groundColor.set("#6a5a50"); L.letzt = () => licht(1.15, "#ffc890", 0.9, "#b0b0ff"); };
export const nacht = () => { Wt.U.uTag.value = 0; Wt.U.uWolken.value = 0.3; Al.VORSTADT.nacht(true); Wt.hemi.intensity = 1.0; Wt.hemi.color.set("#a8bcff"); Wt.hemi.groundColor.set("#4a4a58"); L.letzt = () => licht(1.15, "#d8e2ff", 0.8, "#ffcf9a"); };
export const morgen = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 0.6; Wt.U.uAbend.value = 0.5; Al.VORSTADT.nacht(false); Wt.hemi.intensity = 0.85; Wt.hemi.color.set("#ffd8c0"); Wt.hemi.groundColor.set("#8a8078"); L.letzt = () => licht(1.1, "#ffe0c0", 0.7, "#c8b0ff"); };
export const innen = (R, st = 20, farbe = "#ffe8c8", fill = 9) => { Al.RAUMLICHT.intensity = 1e-4; Wt.U.uTag.value = 0; Wt.hemi.intensity = 0.55; Wt.hemi.color.set("#fff0e0"); RL.intensity = st; RL.color.set(farbe); RL.position.copy(R.pos(0, (R.H ?? 6.5) - 1.2, 0)); L.fill = fill; L.letzt = () => licht(0.85, "#fff0d8", 0.45, "#a8c0ff"); };
export const zimmerNacht = () => { Al.RAUMLICHT.intensity = 1e-4; Rq.ZIMMER.licht.intensity = 9; Rq.ZIMMER.licht.color.set("#ffc890"); Wt.hemi.intensity = 0.45; L.fill = 12; Wt.U.uTag.value = 0; L.letzt = () => licht(0.8, "#ffd8b0", 0.5, "#8aa0ff"); };
// pro Bild: in B.start({ grund }) zuerst B2.grund(t), in nach: B2.nach()
export const grund = (t) => { L.letzt = null; L.fill = 0; RL.intensity = 0; FILL.intensity = 0; Wt.autosSetzen(t, 1e9, new Set(), () => true); Al.raumlicht(null); Rq.ZIMMER.lichterkette.visible = false; };
export const nach = () => { if (L.letzt) L.letzt(); FILL.intensity = L.fill; if (L.fill) FILL.position.copy(Wt.cam.position).add(V(0, 1.2, 0)); };

// ---------- Unser Haus in der VORSTADT (Größenverhältnis 1,55, schwenkbare Haustür, Vorgarten frei) ----------
export const unserHaus = ({ tuerFarbe = "#c83a3a" } = {}) => { const VS = Al.VORSTADT, VG = VS.g, VP = VS.pos; VS.gross(1.55); const GK = VS.k; Wt.boden.position.y = -1.2;
  const k = VG.children.filter(c => c.isGroup && c.position.x < 0 && c.userData?.fenster).sort((a, b) => Math.abs(a.position.z) - Math.abs(b.position.z))[0];
  const bb = new THREE.Box3().setFromObject(k.children[0]); const HZ = k.position.z, breite = bb.max.z - bb.min.z, tiefe = bb.max.x - bb.min.x, H = bb.max.y, front = k.position.x + tiefe / 2; const VOR = (x, y, z) => VP(front + x, y, HZ + z);
  k.children.forEach(c => { const p = c.isMesh && c.geometry.parameters; if (p && (p.width === 1.6 && p.height === 3.4 || p.radius === 0.12)) c.visible = false; });
  VG.children.forEach(c => { if (!c.isGroup || c === k) return; const x = c.position.x, dz = Math.abs(c.position.z - HZ); if (x < -8 && x > -17 && dz < 11 && !c.userData?.fenster) c.visible = false; });   // Zaun, Briefkasten, Baum, Kübel vor unserem Haus weg
  const g = new THREE.Group(); const b = box(1.6, 3.4, 0.2, std({ color: tuerFarbe, roughness: 0.6 })); b.position.set(0.8, 1.7, 0); g.add(b); const kn = kug(0.12, std({ color: "#e8c040", metalness: 0.7, roughness: 0.3 })); kn.position.set(1.35, 1.7, 0.15); g.add(kn);
  const flur = box(1.55, 3.36, 0.06, new THREE.MeshBasicMaterial({ color: "#6a4630" })); flur.scale.setScalar(GK); flur.position.copy(VOR(0, 1.7 * GK, 0)); flur.rotation.y = Math.PI / 2; Wt.scene.add(flur);
  g.scale.setScalar(GK); g.position.copy(VOR(0.06, 0.04, 0.8 * GK)); g.rotation.y = Math.PI / 2; Wt.scene.add(g);
  const nachbarn = VG.children.filter(c => c.isGroup && c.userData?.fenster && c !== k).map(h => { const q = new THREE.Box3().setFromObject(h.children[0]); return { h, seite: Math.sign(h.position.x), z: h.position.z, front: h.position.x < 0 ? q.max.x - VG.position.x : q.min.x - VG.position.x }; });
  return { g: k, HZ, breite, tiefe, H, front, VOR, VP, VS, VG, GK, nachbarn, tuerAuf: (a) => { g.rotation.y = Math.PI / 2 - a * 2.7; } }; };

// ---------- Zimmer-Baukasten ----------
// ACHTUNG Kamera nah an der vorderen Bodenkante: Liegt eine Bodenecke genau auf Höhe der Kameraebene, zeichnet der Software-Renderer 1–8 Bilder lang ein falsches Boden-Dreieck
// (Füße abgeschnitten, b30 25.12.). Kamera so weit hinten lassen, dass y·sin(Neigung) deutlich größer ist als (Bodenkante z − Kamera z), Prüfung: block/blitzer.py + Bilder ansehen.
export const raumBau = (x, z, Bb, T, Hh, wand, boden) => { const g = new THREE.Group(); g.position.set(x, 0, z); Wt.scene.add(g); const bo = box(Bb, 0.2, T, std({ color: boden, roughness: 0.7 })); bo.position.y = -0.1; g.add(bo);
  const de = box(Bb, 0.2, T, std({ color: "#f4f2ee", roughness: 0.9 })); de.position.y = Hh + 0.1; g.add(de); const wm = std({ color: wand, roughness: 0.9 }), lm = std({ color: "#ffffff", roughness: 0.6 });
  for (const [w, xx, zz, ry] of [[Bb, 0, -T / 2, 0], [T, -Bb / 2, 0, Math.PI / 2], [T, Bb / 2, 0, Math.PI / 2], [Bb, 0, T / 2, 0]]) { const m = box(w, Hh, 0.3, wm); m.position.set(xx, Hh / 2, zz); m.rotation.y = ry; g.add(m); const l = box(w, 0.3, 0.4, lm); l.position.set(xx, 0.15, zz); l.rotation.y = ry; g.add(l); }
  return { g, pos: (a, b, c) => V(x + a, b, z + c), H: Hh }; };
export const tuer = (R, xx, zz, ry, farbe = "#f4f0e8") => { const t = new THREE.Group(); const b = box(2.7, 5.6, 0.2, std({ color: farbe, roughness: 0.6 })); b.position.y = 2.8; t.add(b); const k = kug(0.12, std({ color: "#c8a040", metalness: 0.7, roughness: 0.3 })); k.position.set(1.0, 2.7, 0.16); t.add(k);
  const r = box(3.0, 5.8, 0.12, std({ color: "#d8d0c0" })); r.position.set(0, 2.9, -0.05); t.add(r); t.position.set(xx, 0, zz); t.rotation.y = ry; R.g.add(t); return t; };
export const fenster = (R, xx, y, zz, ry, w = 3, h = 2.6, farbe = [0.16, 0.22, 0.42]) => { const f = new THREE.Group(); const gl = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(...farbe) })); f.add(gl);
  const rm = std({ color: "#f4f4f4", roughness: 0.5 }); for (const [ww, hh, x2, y2] of [[w + 0.3, 0.2, 0, h / 2], [w + 0.3, 0.2, 0, -h / 2], [0.2, h, -w / 2, 0], [0.2, h, w / 2, 0], [0.12, h, 0, 0]]) { const r = box(ww, hh, 0.2, rm); r.position.set(x2, y2, 0.05); f.add(r); }
  const sb = box(w + 0.4, 0.15, 0.5, rm); sb.position.set(0, -h / 2 + 0.05, 0.25); f.add(sb); f.position.set(xx, y, zz); f.rotation.y = ry; f.userData.glas = gl; R.g.add(f); return f; };
// Elternschlafzimmer: SZ.pos(…), Kopfpunkt je Seite: SZ.bett(-1 | 1)
export const schlafzimmer = () => { const SZ = raumBau(3000, 3000, 14, 12, 6.5, "#a8c8e8", "#b8865a"); const g = new THREE.Group(), h = std({ color: "#7a5232", roughness: 0.6 }); const ge = box(5.6, 1.0, 6.4, h); ge.position.y = 0.8; g.add(ge); const kt = box(5.8, 3.2, 0.4, h); kt.position.set(0, 1.9, -3.2); g.add(kt);
  const ma = box(5.3, 0.5, 6.0, std({ color: "#f4f4fa", roughness: 0.9 })); ma.position.y = 1.55; g.add(ma); const de = box(5.4, 0.45, 4.0, std({ color: "#6a8ad8", roughness: 0.9 })); de.position.set(0, 1.95, 0.9); g.add(de);
  for (const sx of [-1.3, 1.3]) { const k = box(2.0, 0.5, 1.1, std({ color: "#ffffff", roughness: 0.9 })); k.position.set(sx, 2.0, -2.3); g.add(k); } for (const sx of [-3.8, 3.8]) { const n = box(1.4, 1.8, 1.2, h); n.position.set(sx, 0.9, -2.6); g.add(n); }
  g.position.copy(SZ.pos(0, 0, -2.4)); Wt.scene.add(g); fenster(SZ, -6.84, 3.6, 0, Math.PI / 2); tuer(SZ, 3.5, 5.84, Math.PI); const bild = box(2.4, 1.6, 0.1, std({ color: "#f2c21a" })); bild.position.set(0, 4.8, -5.82); SZ.g.add(bild); const sch = box(2.6, 5.2, 1.6, std({ color: "#f4f0e8", roughness: 0.7 })); sch.position.set(5.6, 2.6, -4.4); SZ.g.add(sch);
  SZ.bett = (s) => [SZ.pos(s * 1.3, 2.75, -4.5), V(0, 0, -1)]; return SZ; };
// Liegen: Kopfpunkt + Richtung zum Kopfende (Welt, waagerecht)
const KH = new Map(); const kopfH = (f) => { if (!KH.has(f)) { const p = f.position.clone(), r = f.rotation.clone(); f.position.set(0, 0, 0); f.rotation.set(0, 0, 0); Fg.pose(f, {}); KH.set(f, Fg.kopfPos(f).y); f.position.copy(p); f.rotation.copy(r); } return KH.get(f); };
export const liegt = (f, kp, dir, t, pose = {}) => { const d = dir.clone().setY(0).normalize(); const fuss = kp.clone().addScaledVector(d, -kopfH(f)); fuss.y = kp.y; return stell(f, fuss, Math.atan2(-d.x, -d.z), { liegen: 1, ges: "schlaf", atmen: 1, phase: t, ...pose }); };
export const ZI = (x, y, z) => { Rq.zimmer.updateMatrixWorld(true); return V(x, y, z).applyMatrix4(Rq.zimmer.matrixWorld); };   // Kinderzimmer lokal → Welt (Drehung π/4)
export const BETT_KZ = () => [ZI(-2.2, 2.6, 4.3), ZI(-2.2, 0, 5).sub(ZI(-2.2, 0, 0))];

// ---------- Papier/Paket ----------
export const blatt = (w, h, zeichne, px = 512) => { const l = Al.leinwand(w, h, { px }); l.material.side = THREE.DoubleSide; l.userData.zeichne(zeichne); return weg(l); };
export const paketTex = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"); x.fillStyle = "#f2e2c8"; x.fillRect(0, 0, 256, 256); const r = zuf(7); for (let i = 0; i < 900; i++) { x.fillStyle = `rgba(120,80,40,${0.03 + r() * 0.05})`; x.fillRect(r() * 256, r() * 256, 10 + r() * 30, 1.5); }
  x.fillStyle = "#c8a878"; x.fillRect(108, 0, 40, 256); x.strokeStyle = "rgba(90,60,30,0.55)"; x.lineWidth = 5; x.strokeRect(2, 2, 252, 252); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; })();
export const paket = (w = 1.4, h = 1.0, d = 1.2, farbe = "#c8935a") => weg(box(w, h, d, new THREE.MeshStandardMaterial({ map: paketTex, color: farbe, roughness: 0.85 })));
export { O };
