// test-kg01 „Langeweile“ – 1-Minuten-Test im Aufbau von Kurzgesagt (Auftrag Jonathan 24.12.), 16:9. Plan + Zuordnung zum Vorbild: plan.md.
// Wie im Vorbild: keine Untertitel, wenige Schnitte (Bewegung in der Einstellung), Etiketten/Zahlen/Comic-Wörter, abstrakter dunkler Raum
// mit Lichtkegel für Begriffe, Begriff als Figur (Willi Wolke = Langeweile), Ironie im Bild (Konfetti), Bildreim Urzeit ↔ heute.
import * as B from "../folge.js";
B.neuerLook();
await B.laden(); const { Z, E, DAUER } = B.F;
const S = await import("../bausteine.js"), W = await import("../welten.js"), M = await import("../memes.js"), O = await import("../objekte.js");
const { ich } = await import("../bibliothek-2d/figuren.js"); const { STARS, LEUTE } = await import("../bibliothek-2d/stars.js");
const { V, sh, kamera, Fg, Wt, Al, Rq, THREE, T } = B; const { stell, kl, anteil, cut, std, phys, box, kug, zyl, weg, kz } = S;
const ease = B.ease, eio = B.easeIO, lerp = B.lerp, lerpV = B.lerpV, LK = B.Lk.LOOK;
const wz = S.wortzeit({}); const DUNST0 = LK.dunst;
const M_ = (i, a) => lerp(Z[i], E[i], a);

// =================== FIGUREN ===================
const f_ = (o) => Fg.figur({ aufloesung: 1.25, ...o });
const willi = f_({ ...STARS.willi.opt }), williM = f_({ ...STARS.willi.opt, haelt: "megafon" });
const prof = f_(LEUTE.professor), chef = f_({ ...LEUTE.chef, haelt: null }), biblio = f_({ ...LEUTE.bibliothekarin, haelt: null }), skater = f_(LEUTE.skater);
const stein = f_({ hemd: "#9a6a3a", kurzeHose: true, hose: "#7a4a22", haare: "#5a3418", frisur: "strubbel", haut: "#f0c8a0", schuhe: "#7a4a22", skala: 0.74 });   // ich als Steinzeitkind
const ALLE = [ich, willi, williM, prof, chef, biblio, skater, stein];

// =================== HILFEN ===================
const legen = (m, p, ry = 0, rx = 0, rz = 0) => { m.visible = true; m.position.copy(p); m.rotation.set(rx, ry, rz, "YXZ"); return m; };
const leinw = (w, h, px, zeichne) => { const l = Al.leinwand(w, h, { px }); l.material.transparent = true; l.material.alphaTest = 0.02; if (zeichne) l.userData.zeichne(zeichne); return l; };
const FONT = (px, g = 900) => `${g} ${px}px 'Inter Display', Inter, sans-serif`;
// Etikett als runde Pille (wie im Vorbild)
const pille = (text, farbe = "#ff4a8a", schrift = "#ffffff", breite = 4.2) => weg(leinw(breite, breite * 0.24, 840, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = farbe; x.beginPath(); x.roundRect(8, 8, w - 16, h - 16, (h - 16) / 2); x.fill();
  x.fillStyle = schrift; let px = Math.round(h * 0.5); x.font = FONT(px); const tw = x.measureText(text).width; if (tw > w - h) { px = Math.floor(px * (w - h) / tw); x.font = FONT(px); } x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(text, w / 2, h / 2 + 4); }));
// Comic-Wort, das sich Buchstabe für Buchstabe aufbaut
const ruf = (nr, wort, p, t0, dauer = 0.5, gr = 1, farbe = "#ffe45a") => { const k = kl((T_ - t0) / dauer); if (k <= 0) return; M.ruf(nr, wort.slice(0, Math.max(1, Math.ceil(wort.length * k))), p, kl((T_ - t0) / 5), gr, farbe); };
let T_ = 0;
// Quelle klein unten rechts (wie im Vorbild)
const QUELLE = Object.assign(document.createElement("div"), { textContent: "Wilson et al., Science 2014" }); Object.assign(QUELLE.style, { position: "fixed", right: "1.6vw", bottom: "1.6vh", font: "700 1.5vh Inter, sans-serif", color: "#fff", background: "rgba(90,40,160,.85)", padding: ".4vh .9vh", borderRadius: "1vh", display: "none", zIndex: 50 }); document.body.appendChild(QUELLE);

// =================== KOPF-RAUM (dunkles Violett, Lichtkegel, schwebende Gefühle) ===================
const KX = -12000, KP = (x, y, z) => V(KX + x, y, z);
const KOPF = (() => { const g = new THREE.Group(); g.position.set(KX, 0, 0); Wt.scene.add(g); g.visible = false;
  const c = document.createElement("canvas"); c.width = 16; c.height = 512; const x = c.getContext("2d"); const v = x.createLinearGradient(0, 0, 0, 512); v.addColorStop(0, "#2a0e6a"); v.addColorStop(0.5, "#5a22b0"); v.addColorStop(1, "#8a3ad8"); x.fillStyle = v; x.fillRect(0, 0, 16, 512);
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; const hg = new THREE.Mesh(new THREE.SphereGeometry(260, 32, 16), new THREE.MeshBasicMaterial({ map: tx, side: THREE.BackSide, fog: false, depthWrite: false })); hg.renderOrder = -10; g.add(hg);
  const boden = new THREE.Mesh(new THREE.CircleGeometry(40, 48).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: "#6a2ac8", roughness: 0.9 })); g.add(boden);
  // Lichtkegel
  const kegel = new THREE.Mesh(new THREE.ConeGeometry(3.2, 14, 40, 1, true), new THREE.MeshBasicMaterial({ color: "#ffd8ff", transparent: true, opacity: 0.13, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); kegel.position.set(0, 7, 0); g.add(kegel);
  const fleck = new THREE.Mesh(new THREE.CircleGeometry(3.2, 40).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: "#ffd0ff", transparent: true, opacity: 0.35, depthWrite: false, blending: THREE.AdditiveBlending })); fleck.position.y = 0.02; g.add(fleck);
  // Sterne/Funken im Raum
  const r = S.zuf(3), pos = new Float32Array(600 * 3); for (let i = 0; i < 600; i++) { pos[i * 3] = r() * 80 - 40; pos[i * 3 + 1] = r() * 30; pos[i * 3 + 2] = -10 - r() * 60; }
  const pg = new THREE.BufferGeometry(); pg.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.add(new THREE.Points(pg, new THREE.PointsMaterial({ color: "#c8a8ff", size: 0.18, transparent: true, opacity: 0.8, fog: false })));
  return { g, kegel, fleck }; })();
// Gefühls-Wölkchen mit Gesichtern (Freude, Wut, Angst, Ekel …)
const gefuehl = (farbe, gesicht = "froh") => { const g = new THREE.Group(), m = std({ color: farbe, roughness: 0.55, emissive: farbe, emissiveIntensity: 0.15 }); for (const [x, y, s] of [[0, 0, 1], [-0.75, -0.15, 0.7], [0.75, -0.1, 0.75], [0.2, 0.45, 0.7]]) { const k = kug(s, m, 20); k.position.set(x, y, 0); g.add(k); }
  const w = std({ color: "#ffffff" }), sw = std({ color: "#141020" }); for (const s of [-1, 1]) { const a = kug(0.22, w); a.position.set(s * 0.32, 0.1, 0.85); g.add(a); const p = kug(0.12, sw); p.position.set(s * 0.32 + (gesicht === "boese" ? -s * 0.04 : 0), 0.07, 1.02); g.add(p); }
  const mund = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.05, 8, 16, Math.PI), sw); mund.position.set(0, -0.22, 0.92); mund.rotation.z = gesicht === "froh" ? Math.PI : 0; g.add(mund); return weg(g); };
const GEF = [["#ffd23a", "froh"], ["#ff4a4a", "boese"], ["#8a5aff", "angst"], ["#4ad88a", "froh"], ["#ff8ac8", "froh"], ["#4ac8ff", "angst"]].map(([c, g]) => gefuehl(c, g));
const GEF_P = [[-5.5, 3.6, -3], [5.8, 4.2, -4], [-8, 5.6, -8], [8.6, 2.2, -6], [-3.2, 6.4, -9], [3.6, 6.8, -10]];
const gefuehle = (t, an = 1) => GEF.forEach((g, i) => { const [x, y, z] = GEF_P[i]; legen(g, KP(x, y + 0.35 * Math.sin(t * 1.1 + i), z), 0.3 * Math.sin(t * 0.6 + i)); g.scale.setScalar(an * (0.9 + 0.1 * Math.sin(t * 2 + i))); });
const kopf = (t, { kegel = 1, dunkel = 0 } = {}) => { KOPF.g.visible = true; Wt.himmel.visible = false; Wt.boden.visible = false; LK.dunst = 0; Wt.U.uTag.value = 1;
  Wt.hemi.intensity = 1.25 * (1 - 0.7 * dunkel); Wt.hemi.color.set("#f4ecff"); Wt.hemi.groundColor.set("#3a1a6a"); KOPF.kegel.material.opacity = 0.13 * kegel; KOPF.fleck.material.opacity = 0.35 * kegel; S.L.letzt = () => B.licht(0.85 * (1 - 0.6 * dunkel), "#fff4ff", 0.7 * (1 - 0.6 * dunkel), "#c8aaff"); };
// Bildschirme, die herabregnen (Z3)
const SCHIRME = Array.from({ length: 34 }, (_, i) => { const g = new THREE.Group(); g.add(box(0.95, 1.7, 0.12, phys("#16161c", 0.3, 0.5))); const s = new THREE.Mesh(new THREE.PlaneGeometry(0.82, 1.52), new THREE.MeshBasicMaterial({ color: ["#4af0ff", "#ff5ac8", "#ffd23a", "#7a8aff"][i % 4] })); s.position.z = 0.065; g.add(s); return weg(g); });
const regnen = (t, t0, dauer = 2.2) => { const r = S.zuf(11); SCHIRME.forEach((s, i) => { const x = (r() - 0.5) * 7, z = (r() - 0.5) * 3, ts = t0 + r() * dauer, y0 = 18 + r() * 6, liege = 0.15 + (i % 12) * 0.13 * (1 - Math.abs(x) / 5), rx = r() * 6, rz = r() * 6;
  const fall = t - ts; if (fall < 0) { s.visible = false; return; } const y = Math.max(liege, y0 - 9.81 * fall * fall); legen(s, KP(x, y, z), rx * 0.3, y > liege ? rx + fall * 3 : -Math.PI / 2 + 0.2 * Math.sin(i), y > liege ? rz : 0.3 * Math.sin(i * 2)); }); };
// Versuchsbühne (Z4/Z5): zwei Podeste
const POD = [-5, 5].map(x => { const g = new THREE.Group(); const p = zyl(3.0, 3.2, 0.5, std({ color: "#f4f0ff", roughness: 0.6 }), 40); p.position.y = 0.25; g.add(p); g.position.set(KX + x, 0, 0); Wt.scene.add(g); g.visible = false; return g; });
const STUHL = weg((() => { const g = new THREE.Group(), m = std({ color: "#ff8a3a" }); const s = box(1.6, 0.2, 1.5, m); s.position.y = 1.4; g.add(s); const l = box(1.6, 1.8, 0.2, m); l.position.set(0, 2.3, -0.65); g.add(l); for (const x of [-0.65, 0.65]) for (const z of [-0.6, 0.6]) { const b = zyl(0.07, 0.07, 1.4, std({ color: "#3a3a44" })); b.position.set(x, 0.7, z); g.add(b); } return g; })());
const KNOPF = [0, 1].map(() => weg((() => { const g = new THREE.Group(); const p = box(1.4, 2.4, 1.0, std({ color: "#3a3a4a" })); p.position.y = 1.2; g.add(p); const b = zyl(0.42, 0.42, 0.22, std({ color: "#ff2a3a", emissive: "#ff2a3a", emissiveIntensity: 0.35 }), 24); b.position.y = 2.5; g.add(b); g.userData.b = b; return g; })()));
const PILLE_DENK = pille("15 MIN NUR DENKEN", "#4ac8ff", "#12062e"), PILLE_STROM = pille("STROMSCHLAG", "#ff4a6a"), PILLE_M = pille("MÄNNER: 67 %", "#ffd23a", "#12062e"), PILLE_F = pille("FRAUEN: 25 %", "#ffd23a", "#12062e");
const BLITZ = [0, 1].map(() => weg((() => { const s = new THREE.Shape(); s.moveTo(0, 0.9); s.lineTo(0.35, 0.1); s.lineTo(0.1, 0.1); s.lineTo(0.3, -0.9); s.lineTo(-0.3, 0.05); s.lineTo(-0.05, 0.05); s.lineTo(-0.25, 0.9); return new THREE.Mesh(new THREE.ShapeGeometry(s), new THREE.MeshBasicMaterial({ color: "#ffe45a", side: THREE.DoubleSide })); })()));
// Dreier-Bild (Z6)
const RAHMEN = ["#3a2a8a", "#2a5a8a", "#8a2a6a"].map((c, i) => weg((() => { const g = new THREE.Group(); const r = box(4.6, 5.6, 0.2, std({ color: "#f4f0ff" })); g.add(r); const f = new THREE.Mesh(new THREE.PlaneGeometry(4.2, 5.2), new THREE.MeshStandardMaterial({ color: c, roughness: 0.9 })); f.position.z = 0.11; g.add(f); return g; })()));
const P3 = [pille("ABLENKUNG", "#4af0ff", "#12062e", 3.6), pille("GEWOHNHEIT", "#ffd23a", "#12062e", 3.6), pille("NEUGIER", "#ff5ac8", "#ffffff", 3.6)];
const HANDY = weg((() => { const g = new THREE.Group(); g.add(box(0.95, 1.7, 0.1, phys("#16161c", 0.3, 0.6))); const s = new THREE.Mesh(new THREE.PlaneGeometry(0.84, 1.52), new THREE.MeshBasicMaterial({ color: "#5af0ff" })); s.position.z = 0.056; g.add(s); return g; })());
const HANDY2 = weg((() => { const g = new THREE.Group(); g.add(box(0.95, 1.7, 0.1, phys("#16161c", 0.3, 0.6))); const s_ = new THREE.Mesh(new THREE.PlaneGeometry(0.84, 1.52), new THREE.MeshBasicMaterial({ color: "#5af0ff" })); s_.position.z = 0.056; g.add(s_); return g; })());
const MINISOFA = weg(O.sofa({ farbe: "#c85a3a", kissen: "#ffd23a", breite: 3 }));
const machUhr = () => { const g = new THREE.Group(); const r = new THREE.Mesh(new THREE.TorusGeometry(0.7, 0.1, 10, 30), std({ color: "#ffffff" })); g.add(r); const z = new THREE.Mesh(new THREE.CircleGeometry(0.66, 30), std({ color: "#fffaf0" })); g.add(z); const zg = box(0.05, 0.5, 0.04, std({ color: "#1a1a1a" })); zg.geometry.translate(0, 0.25, 0); zg.position.z = 0.05; g.add(zg); g.userData.zg = zg; return g; }; const UHR = weg(machUhr());
const GEHIRN = weg((() => { const g = new THREE.Group(), m = std({ color: "#ff7ab8", roughness: 0.5 }); for (const [x, y, s] of [[-0.45, 0, 0.8], [0.45, 0, 0.8], [0, 0.35, 0.75], [0, -0.3, 0.6]]) { const k = kug(s, m, 20); k.position.set(x, y, 0); g.add(k); }
  const st = (x) => { const sh_ = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 + Math.PI / 2, r = i % 2 ? 0.1 : 0.24; sh_[i ? "lineTo" : "moveTo"](Math.cos(a) * r, Math.sin(a) * r); } const s = new THREE.Mesh(new THREE.ShapeGeometry(sh_), new THREE.MeshBasicMaterial({ color: "#ffe45a" })); s.position.set(x, 0.1, 0.86); return s; };
  g.add(st(-0.32), st(0.32)); return g; })());
// Urzeit: Höhle, Felsen, Beerenbusch (in der Wildnis)
const WI = W.wildnis(); WI.g.visible = false; const UP = (x, y, z) => WI.pos(x, y, z);
const HOEHLE = weg((() => { const g = new THREE.Group(), fm = new THREE.MeshStandardMaterial({ color: "#8a8178", roughness: 0.95, flatShading: true }); const r = S.zuf(17);
  for (const [x, y, z, s] of [[-4, 2.5, -2, 3.4], [4, 2.6, -2, 3.2], [0, 5.6, -2.4, 3.6], [-6.5, 1.4, -1, 2.0], [6.4, 1.6, -1, 2.2], [8.6, 3.0, -2.5, 3.0]]) { const k = new THREE.Mesh(new THREE.DodecahedronGeometry(s, 0), fm); k.position.set(x, y, z); k.rotation.set(r() * 3, r() * 3, 0); g.add(k); }
  const loch = new THREE.Mesh(new THREE.CircleGeometry(2.2, 24, 0, Math.PI), new THREE.MeshBasicMaterial({ color: "#14100e" })); loch.position.set(0, 0.05, 0.9); g.add(loch);
  const sitz = new THREE.Mesh(new THREE.DodecahedronGeometry(0.8, 0), fm); sitz.position.set(-2.4, 0.4, 2.6); g.add(sitz);
  const fels = new THREE.Mesh(new THREE.DodecahedronGeometry(1.8, 0), fm); fels.position.set(3.6, 1.2, 3.0); g.add(fels); return g; })());
const BUSCH = weg((() => { const g = new THREE.Group(), m = std({ color: "#3a8a3a", roughness: 0.8 }), b = std({ color: "#e8243a", roughness: 0.3 }), r = S.zuf(5); for (let i = 0; i < 7; i++) { const k = kug(0.9 + r() * 0.4, m, 14); k.position.set((r() - 0.5) * 2.4, 0.8 + r() * 0.5, (r() - 0.5) * 1.2); g.add(k); }
  for (let i = 0; i < 18; i++) { const k = kug(0.14, b, 8); k.position.set((r() - 0.5) * 2.6, 0.6 + r() * 1.2, 0.7 + r() * 0.4); g.add(k); } return g; })());
const BEERE = weg(kug(0.16, std({ color: "#e8243a" }), 10));
// Stube (Z1, Z8, Z9)
const ST = S.raumBau(-9000, 9000, 16, 13, 6.5, "#f2d8a8", "#b8784a"); ST.g.visible = false; const SP = ST.pos;
const STUBE = (() => { const g = ST.g; const so = O.sofa({ farbe: "#3a8ad8", kissen: "#ffd23a" }); so.position.set(0, 0, -4.2); g.add(so); const u = machUhr(); u.position.set(3.6, 4.6, -6.3); g.add(u); const fe = S.fenster(ST, -3.8, 3.8, -6.3, 0, 3.2, 2.6, [0.7, 0.9, 1.2]);
  const pfl = new THREE.Group(); const topf = zyl(0.5, 0.4, 0.9, std({ color: "#c85a3a" })); topf.position.y = 0.45; pfl.add(topf); for (let i = 0; i < 6; i++) { const b = new THREE.Mesh(new THREE.ConeGeometry(0.25, 2.2, 6), std({ color: "#3aa85a" })); b.position.set(Math.sin(i) * 0.3, 1.8, Math.cos(i) * 0.3); b.rotation.set(Math.cos(i) * 0.4, 0, Math.sin(i) * 0.4); pfl.add(b); } pfl.position.set(5.6, 0, -5.4); g.add(pfl);
  const handyLicht = new THREE.PointLight("#5af0ff", 0, 6, 1.6); g.add(handyLicht); return { uhr: u, handyLicht }; })();
const stube = (t, abend = 0) => { ST.g.visible = true; S.innen(ST, 18 - 8 * abend, abend ? "#ffc88a" : "#fff0d8", 9 - 3 * abend); STUBE.uhr.userData.zg.rotation.z = -t * 1.2; };
const SITZ = SP(0.3, 1.5, -3.9);
const sofaIch = (t, pose = {}) => stell(ich, SITZ, 0, { sitz: 2, neig: -0.2, ...pose });
// Regen aus Willi (Z9)
const REGEN = weg((() => { const g = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color: "#7ac8ff" }); for (let i = 0; i < 24; i++) { const s = box(0.04, 0.35, 0.04, m); s.userData.ph = i * 0.37; g.add(s); } g.userData.setze = (t) => g.children.forEach((s, i) => { const u = (t * 1.6 + s.userData.ph) % 1; s.position.set(((i * 37) % 13) / 13 * 1.6 - 0.8, -u * 2.4, ((i * 11) % 7) / 7 * 0.6 - 0.3); }); return g; })());
// Kapiteltitel, der sich aufbaut (Z10)
const TITEL = weg(leinw(12, 2.2, 1400)); TITEL.material = new THREE.MeshBasicMaterial({ map: TITEL.material.map, transparent: true, alphaTest: 0.02, fog: false });
let TITEL_K = -1; const titel = (k) => { const n = Math.round(k * 20); if (n === TITEL_K) return; TITEL_K = n; const s = "Was ist Langeweile?".slice(0, Math.ceil(n / 20 * 19)); TITEL.userData.zeichne((x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = "#ffffff"; x.font = FONT(Math.round(h * 0.5)); x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(s, w / 2, h / 2); }); };

// =================== EINSTELLUNGEN ===================
// 0 „Langeweile ist das nützlichste Gefühl … Ja, Langeweile.“ – im Kopf: Gefühle schweben, Willi döst im Lichtkegel, wacht bei „Ja“ auf und grinst
sh(E[0] + 0.12, (t, q) => { kopf(t); gefuehle(t); const tj = wz("Ja,", 0) - 0.05; stell(willi, KP(0, 0, 0), 0, { ges: t < tj ? "schlaf" : "frech", atmen: 1, phase: t, armL: t < tj ? 0.3 : 1.6, armR: 0.3, huepf: t > tj ? 0.25 * Math.max(0, Math.sin((t - tj) * 9)) : 0 });
  if (t < tj) kz(KP(0.8, 3.6, 0), "Zzz", "#ffffff", 0.6); willi.scale.setScalar(willi.userData.s0 * 1.7); kamera.fahrt(anteil(t, 0, E[0]), KP(0.5, 4.6, 14), KP(0, 3.2, 7.2), KP(0, 3.4, -2), KP(0, 2.6, 0), 50); });
// 1 Vorurteil: ich hänge gelangweilt auf dem Sofa, Uhr tickt, „GÄÄÄHN“ baut sich auf; Kamera fährt zurück
sh(E[1] + 0.12, (t, q) => { cut(t, Z[1]); stube(t); const tg = M_(1, 0.55); sofaIch(t, { ges: t > tg && t < tg + 1.4 ? "muede" : "genervt", kopfNeig: 0.35, armL: 0.15, armR: t > tg && t < tg + 1.4 ? 1.6 : 0.15, zielR: t > tg && t < tg + 1.4 ? "mund" : undefined });
  ruf(0, "GÄÄÄHN", SP(3.4, 4.4, -2.8), tg, 0.6, 1.4); kamera.fahrt(eio(anteil(t, Z[1], E[1])), SP(0.4, 3.2, 1.0), SP(0.6, 4.2, 6.0), SP(0.3, 2.6, -4), SP(0.3, 2.8, -4), 46); });
// 2 Begriff als Figur: Willi mit Megafon schlägt Alarm („Such dir was Neues“)
sh(E[2] + 0.12, (t, q) => { cut(t, Z[2]); kopf(t); gefuehle(t); const al = Math.sin(t * 9) > 0; stell(williM, KP(0, 0, 0), 0.25, { ges: "schreien", spricht: true, armR: 2.0, armL: 1.4, handL: "zeigen", huepf: 0.15 * Math.abs(Math.sin(t * 7)) });
  if (al) kz(KP(-1.6, 4.2, 0), "!", "#ff4a4a", 1.2); if (t > wz("Such", 2)) ruf(1, "NEU!", KP(2.6, 4.0, 0.4), wz("Such", 2), 0.4, 1.0, "#4af0ff"); williM.scale.setScalar(williM.userData.s0 * 1.7); kamera.fahrt(anteil(t, Z[2], E[2]), KP(3.0, 3.6, 8.4), KP(2.0, 3.3, 7.0), KP(0, 3.0, 0), KP(0, 3.0, 0), 46); });
// 3 „zu viel“: Bildschirme regnen herab und begraben Willi (Kamera neigt sich mit)
sh(E[3] + 0.12, (t, q) => { kopf(t, { kegel: 0.6 }); gefuehle(t, 0.8); const a = anteil(t, Z[3], E[3] + 0.4); stell(willi, KP(0, 0, 0), 0, { ges: a < 0.35 ? "geschockt" : "ko", armL: 2.4, armR: 2.4, handL: "offen", handR: "offen" }); willi.scale.setScalar(willi.userData.s0 * 1.7); willi.visible = a < 0.75; regnen(t, Z[3] - 0.2, 1.4);
  kamera.fahrt(eio(a), KP(0, 6, 10), KP(0, 3.2, 8.6), KP(0, 6, 0), KP(0, 1.4, 0), 50); });
// 4 Der Versuch: links 15 Minuten nur denken (Stuhl), rechts der Stromschlag-Knopf; der Professor schreibt mit
sh(E[4] + 0.12, (t, q) => { cut(t, Z[4]); kopf(t, { kegel: 0 }); POD.forEach(p => p.visible = true); legen(STUHL, KP(-5, 0.5, 0), 0.3); stell(chef, KP(-5, 1.9, 0.2), 0.3, { sitz: 2, ges: "muede", kopfNeig: 0.3, armL: 0.3, armR: 0.3 }); legen(KNOPF[0], KP(5.6, 0.5, -0.4), -0.3);
  stell(skater, KP(4.2, 0.5, 0.6), -0.2, { ges: "skeptisch", armR: t > wz("Oder", 4) ? 1.5 : 0.4, zielR: t > wz("Oder", 4) ? KP(5.4, 3.0, -0.2) : undefined }); stell(prof, KP(0, 0, -3.5), 0, { ges: "nachdenklich", haelt: "klemmbrett", armR: 1.4 });
  legen(PILLE_DENK, KP(-5, 6.6, 0), 0); PILLE_DENK.scale.setScalar(1.3); if (t > wz("Oder", 4)) { legen(PILLE_STROM, KP(5, 6.6, 0), 0); PILLE_STROM.scale.setScalar(1.3); } kamera.fahrt(anteil(t, Z[4], E[4]), KP(0, 4.6, 13.5), KP(0, 4.4, 12.0), KP(0, 3.0, 0), KP(0, 3.2, 0), 50); });
// 5 Zwei Drittel der Männer, ein Viertel der Frauen drückten lieber den Knopf – Blitz, dann Konfetti + „HURRA!“ zu „Ein voller Erfolg.“
sh(E[5] + 0.12, (t, q) => { kopf(t, { kegel: 0 }); POD.forEach(p => p.visible = true); const tf = wz("Frauen", 5), te = wz("Ein", 5) - 0.1; [KNOPF[0], KNOPF[1]].forEach((k, i) => legen(k, KP(i ? 5.6 : -4.4, 0.5, -0.4), i ? -0.3 : 0.3));
  const dr1 = t > M_(5, 0.12) && t < M_(5, 0.12) + 0.5, dr2 = t > tf + 0.4 && t < tf + 0.9; KNOPF[0].userData.b.position.y = dr1 ? 2.4 : 2.5; KNOPF[1].userData.b.position.y = dr2 ? 2.4 : 2.5;
  stell(chef, KP(-6.0, 0.5, 0.6), 0.3, { ges: dr1 ? "geschockt" : "frech", armR: 1.5, zielR: KP(-4.5, 2.9, -0.3), huepf: dr1 ? 0.4 : 0 }); stell(biblio, KP(4.2, 0.5, 0.6), -0.2, { ges: dr2 ? "geschockt" : "nervoes", armR: 1.5, zielR: KP(5.5, 2.9, -0.3), huepf: dr2 ? 0.4 : 0 });
  if (dr1) legen(BLITZ[0], KP(-5.4, 4.2, 0.8), 0); if (dr2) legen(BLITZ[1], KP(5.2, 4.2, 0.8), 0); legen(PILLE_M, KP(-5, 6.6, 0), 0); PILLE_M.scale.setScalar(1.3); if (t > tf) { legen(PILLE_F, KP(5, 6.6, 0), 0); PILLE_F.scale.setScalar(1.3); } QUELLE.style.display = "block";
  if (t > te) { Rq.konfettiSetzen(t, true); Rq.konfettiW.position.copy(KP(0, 0, 0)); ruf(2, "HURRA!", KP(-2.0, 6.6, 1), te, 0.4, 1.3); ruf(3, "WUHUU!", KP(2.6, 6.2, 1), te + 0.25, 0.4, 1.1, "#ff7ac8"); }
  kamera.fahrt(anteil(t, Z[5], E[5]), KP(0, 4.4, 12.0), KP(0, 4.4, 11.0), KP(0, 3.4, 0), KP(0, 3.6, 0), 52); });
// 6 Dreiteilung: Ablenkung / Gewohnheit / Neugier – die Rahmen erscheinen im Takt der Wörter
sh(E[6] + 0.12, (t, q) => { cut(t, Z[6]); kopf(t, { kegel: 0 }); const ts = [wz("Ablenkung.", 6), wz("Gewohnheit.", 6), wz("Gehirn,", 6)]; RAHMEN.forEach((r, i) => { const a0 = ease(kl((t - Z[6] - i * 0.15) / 0.5)), a = ease(kl((t - ts[i] + 0.25) / 0.4)); if (a0 <= 0) return; legen(r, KP((i - 1) * 5.4, 3.4 - 0.6 * (1 - a0), -1), 0); r.scale.setScalar(0.4 + 0.6 * a0); if (a <= 0) return; legen(P3[i], KP((i - 1) * 5.4, 0.3, -0.7), 0); P3[i].scale.setScalar(a);
    if (i === 0) { legen(HANDY2, KP(-5.4, 3.4, -0.6), 0.2 * Math.sin(t * 2)); HANDY2.scale.setScalar(1.6 * a); } if (i === 1) { legen(MINISOFA, KP(0, 1.6, -0.6), 0); MINISOFA.scale.setScalar(0.5 * a); legen(UHR, KP(0, 4.6, -0.6), 0); UHR.scale.setScalar(a); UHR.userData.zg.rotation.z = -t * 2; } if (i === 2) { legen(GEHIRN, KP(5.4, 3.4, -0.5), 0.3 * Math.sin(t * 1.5)); GEHIRN.scale.setScalar(1.4 * a); } });
  kamera.fahrt(anteil(t, Z[6], E[6]), KP(0, 3.2, 13), KP(0, 3.1, 11.8), KP(0, 2.6, -1), KP(0, 2.6, -1), 52); });
// 7 Urzeit, eine Kamerafahrt: Steinzeitkind gähnt vor der Höhle, klettert auf den Felsen, rutscht ab, „PLUMPS“, landet im Beerenbusch, findet Beeren
sh(E[7] + 0.12, (t, q) => { cut(t, Z[7]); WI.g.visible = true; S.tag(); Wt.boden.visible = false; legen(HOEHLE, UP(0, 0, -30), 0); legen(BUSCH, UP(6.4, 0, -25.4), 0); const a = anteil(t, Z[7], E[7]);
  const tk = M_(7, 0.42), tr = M_(7, 0.62), tl = M_(7, 0.74); let p, pose;
  if (t < tk) { p = UP(-2.4, 0.8, -27.4); pose = { sitz: 2, ges: t < M_(7, 0.25) ? "muede" : "nachdenklich", armR: t < M_(7, 0.25) ? 1.6 : 0.4, zielR: t < M_(7, 0.25) ? "mund" : undefined }; }
  else if (t < tr) { const k = anteil(t, tk, tr); p = lerpV(UP(-0.5, 0, -27), UP(3.6, 3.0, -27), ease(k)); pose = { ges: "anstrengung", armL: 2.5, armR: 2.0 - 0.5 * Math.sin(t * 8), lauf: 1, phase: t * 6 }; }
  else if (t < tl) { const k = anteil(t, tr, tl); p = V(UP(3.6 + 2.6 * k, 0, 0).x, 3.0 + 0.8 * Math.sin(Math.PI * k) - 3.0 * k * k, UP(0, 0, -26.6).z); pose = { ges: "panik", armL: 2.8, armR: 2.8, handL: "offen", handR: "offen", kipp: -1.2 * k }; }
  else { p = UP(6.2, 0.6, -24.6); pose = { ges: t > M_(7, 0.86) ? "begeistert" : "schwindelig", sitz: 2, armR: t > M_(7, 0.86) ? 2.2 : 0.6 }; }
  stell(stein, p, t < tk ? 0.4 : t < tl ? 1.2 : 0.2, pose); if (t > M_(7, 0.86)) { stein.updateMatrixWorld(true); legen(BEERE, Fg.handPos(stein, true).add(V(0, 0.25, 0)), 0); }
  ruf(4, "PLUMPS", UP(6.4, 4.2, -24.6), tl - 0.1, 0.5, 1.2);
  const ziel = lerpV(UP(-1.5, 2.2, -28), UP(5.6, 2.0, -25), eio(kl((a - 0.35) / 0.5))); kamera.fahrt(0, ziel.clone().add(V(0.4, 1.3, 8.2)), ziel.clone().add(V(0.4, 1.3, 8.2)), ziel, ziel, 48); });
// 8 Bildreim heute: dieselbe Pose auf dem Sofa, das Handy leuchtet in der Hand
sh(E[8] + 0.12, (t, q) => { cut(t, Z[8]); stube(t, 1); const th = wz("Die", 8) - 0.1; sofaIch(t, { ges: t < th ? "nachdenklich" : "staunen", armR: t < th ? 0.4 : 1.6 }); if (t > th) { ich.updateMatrixWorld(true); legen(HANDY, Fg.handPos(ich, true).add(V(0, 0.3, 0.2)), 0, -0.4); HANDY.scale.setScalar(0.45); STUBE.handyLicht.intensity = 10; STUBE.handyLicht.position.copy(HANDY.position).add(V(0, 0.4, 0.6)); }
  kamera.fahrt(anteil(t, Z[8], E[8]), SP(0.6, 3.2, 5.4), SP(0.5, 3.1, 4.6), SP(0.3, 2.6, -4), SP(0.3, 2.7, -4), 46); });
// 9 „Und dein Gehirn findet das großartig.“ – Riesengesicht mit Sternenaugen im Handylicht, in der Ecke regnet es aus Willi
sh(E[9] + 0.12, (t, q) => { stube(t, 1); sofaIch(t, { ges: "begeistert", armR: 1.6 }); ich.updateMatrixWorld(true); legen(HANDY, Fg.handPos(ich, true).add(V(0, 0.3, 0.2)), 0, -0.4); HANDY.scale.setScalar(0.45); STUBE.handyLicht.intensity = 12; STUBE.handyLicht.position.copy(HANDY.position).add(V(0, 0.4, 0.6));
  stell(willi, SP(5.4, 0, -5.2), -0.5, { ges: "traurig" }); willi.scale.setScalar(willi.userData.s0 * 0.6); willi.updateMatrixWorld(true); legen(REGEN, Fg.kopfPos(willi).add(V(0, 0.2, 0)), 0); REGEN.userData.setze(t);
  S.nahK(anteil(t, Z[9], E[9] + 0.5), ich, 3.0, 0.4, 0, 40); });
// 10 Offene Frage → Kapiteltitel: alles wird dunkel, Willi im Lichtkegel, „Was ist Langeweile?“ baut sich hinter ihm auf
sh(DAUER + 1, (t, q) => { cut(t, Z[10]); const dk = ease(anteil(t, Z[10], Z[10] + 1.2)); kopf(t, { kegel: 1, dunkel: 0.6 * dk }); gefuehle(t, 1 - dk); stell(willi, KP(0, 0, 0), 0, { ges: t < M_(10, 0.5) ? "nachdenklich" : "staunen", zielR: "kinn", armR: 1.3 });
  willi.scale.setScalar(willi.userData.s0 * 1.7); legen(TITEL, KP(0, 7.0, -3), 0); titel(anteil(t, wz("Und", 10), E[10] - 0.3)); TITEL.visible = t > wz("Und", 10);
  kamera.fahrt(anteil(t, Z[10], E[10]), KP(0, 4.0, 12.5), KP(0, 4.6, 11), KP(0, 4.2, -1), KP(0, 4.8, -2), 52); });

ALLE.forEach(f => { f.userData.s.an = f.userData.s.an || {}; f.userData.s0 = f.scale.x; });
const WEG = [...GEF, ...SCHIRME, STUHL, ...KNOPF, PILLE_DENK, PILLE_STROM, PILLE_M, PILLE_F, ...BLITZ, ...RAHMEN, ...P3, HANDY, HANDY2, MINISOFA, UHR, GEHIRN, HOEHLE, BUSCH, BEERE, REGEN, TITEL];
B.start({ untertitel: false, grund: (t) => { T_ = t; S.grund(t); M.aus(); Rq.konfettiSetzen(t, false); KOPF.g.visible = false; WI.g.visible = false; ST.g.visible = false; POD.forEach(p => p.visible = false); QUELLE.style.display = "none"; STUBE.handyLicht.intensity = 0;
    WEG.forEach(o => { o.visible = false; o.scale.setScalar(1); }); ALLE.forEach(f => { f.visible = false; f.scale.setScalar(f.userData.s0); }); Wt.himmel.visible = true; Wt.boden.visible = true; LK.dunst = DUNST0; },
  nach: S.nach });
