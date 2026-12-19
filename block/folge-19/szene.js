// Folge 19 „Mauerfall“ – Art Geschichte (3-Tage-Wechsel 15.12., #51/#52): 9. November 1989, Berlin. Neutraler Erzähler (Orus) in der Du-Form.
// Hook: Du (10) auf dem Balkon im Osten, gegenüber hinter der Mauer Opas Balkon. Mauer 155 km, 28 Jahre. Opa blinkt jeden Abend mit der Taschenlampe.
// Pressekonferenz im Fernsehen (Zettel, „Ab wann?“, „Sofort, unverzüglich“), Papa (Charon): „Hat der gerade sofort gesagt?“ → Menge am Grenzübergang
// Bornholmer Straße, Soldaten ohne Befehl (ohne Waffen, #51), Uhr 22:00/23:00, „Tor auf!“, 23:30 Schranke hoch → du rennst zu Opas Tür (Gacrux).
// Tage danach: Mauerspechte mit Hämmern (Loch in der Mauer), 100 Mark Begrüßungsgeld. Twist: Die Regel sollte erst am nächsten Morgen gelten.
// Neue Elemente (Bibliothek): berlin.js MAUER (Mauer mit Graffiti, Todesstreifen, Wachturm, Grenzübergang, Balkone), O.trabi, O.hammer.
import * as B from "../folge.js";
import * as O from "../objekte.js";
import { MAUER } from "../berlin.js";
const { V, sh, licht, kamera, Fg, Al, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
const EN = { "1989": "1989", zehn: "ten", mauer: "wall", opa: "grandpa", hundertfünfundfünfzig: "ninety-six", achtundzwanzig: "twenty-eight", osten: "east", gegenüber: "across",
  blinkt: "flashes", taschenlampe: "flashlight", neunten: "ninth", sieben: "seven", fernsehen: "tv", pressekonferenz: "conference", zettel: "paper", erlaubt: "allowed",
  reporter: "reporter", wann: "when", blättert: "shuffles", sofort: "immediately", unverzüglich: "delay", gerade: "just", tausende: "thousands", bornholmer: "bornholmer",
  mittendrin: "middle", soldaten: "soldiers", befehl: "orders", elf: "eleven", tor: "open", halb: "half", schlagbaum: "barrier", rennen: "run", fenster: "window",
  achtundzwanzig13: "twenty-eight", langweilige: "boring", öffnet: "opens", rennst: "run", geblinkt: "flashed", hämmern: "hammers", stücke: "pieces", hundert: "hundred", du15: "you", verrückteste: "craziest", morgen: "morning",
  wort: "word", offen: "open" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { return B.F.Z[i] + 0.4 * (B.F.E[i] - B.F.Z[i]); } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: en === "" ? de : B.T({ de, en }), einheit: "", farbe }; };
const plus = (de, en, t0, farbe = "gruen") => { Z_.plus = { text: B.T({ de, en }), t0, farbe }; };
const GRUEN = "#4ef07a", ROT = "#ff4a4a", GOLD = "#ffd23a";
const FONT = (px) => `900 ${px}px 'Inter Display', Inter, sans-serif`;
const THREE = B.THREE;

// ---- Figuren (1989) ----
const S = { struktur: true };
const ich = Fg.figur({ haut: "#f0c8a0", hemd: "#c8463a", hose: "#3a4a6a", schuhe: "#e8e8e8", haare: "#6a4420", frisur: "strubbel", skala: 0.78, ...S });
const papa = Fg.figur({ haut: "#e8b890", hemd: "#8a7a5a", jacke: "#5a5a4a", hose: "#3a3a40", haare: "#4a3020", frisur: "kurz", bart: "#4a3020", skala: 1.1, ...S });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#7a5a3a", hose: "#4a4a50", haare: "#e8e8e8", frisur: "glatze", brille: true, skala: 1.0, ...S });
const GRENZER = { haut: "#e8c0a0", hemd: "#6e7564", hose: "#5e6456", schuhe: "#1e1e1e", haare: "#4a3420", frisur: "kurz", muetze: "#5c6352", skala: 1.05, ...S };
const SOLD = [0, 1, 2].map(i => Fg.figur({ ...GRENZER, haut: ["#e8c0a0", "#f0c8a8", "#d8a880"][i] }));
const OFFIZIER = Fg.figur({ ...GRENZER, haut: "#e0b898", hemd: "#646b5a", haare: "#8a8a86", skala: 1.08 });
const SPECHT = [["#2a6ac8", "#2a2a30", "#e8c070", "kurz"], ["#e8a020", "#3a3a40", "#3a2414", "zopf"], ["#5ab85a", "#2a3a5a", "#1a1410", "kurz"]].map(([h, ho, ha, fr], i) =>
  Fg.figur({ haut: ["#f0c8a8", "#e8b890", "#c89068"][i], hemd: h, hose: ho, haare: ha, frisur: fr, skala: 1.0, ...S }));
const ALLE_F = [ich, papa, opa, ...SOLD, OFFIZIER, ...SPECHT];

// ---- Orte und Licht ----
const M = MAUER, MP = M.pos, UX = M.UEBERGANG_X;
const daemmerung = (st = 1) => { Wt.U.uTag.value = 0.3; Wt.U.uAbend.value = 1; Wt.U.uWolken.value = 0; Wt.hemi.intensity = 0.85 * st; Wt.hemi.color.set("#b0b8e8"); Wt.hemi.groundColor.set("#2a2830"); };
const nacht = () => { Wt.U.uTag.value = 0; Wt.U.uAbend.value = 0; Wt.U.uWolken.value = 0; Wt.hemi.intensity = 0.75; Wt.hemi.color.set("#7a88c8"); Wt.hemi.groundColor.set("#2a2420"); };
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uAbend.value = 0; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const abendLicht = () => licht(1.2, "#ffc89a", 1.0, "#8aa0ff");
const nachtLicht = () => licht(1.25, "#ffe6c0", 1.1, "#8aa8ff");
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const innen = (st = 0.6, farbe = "#ffe8d0") => licht(st, farbe, 0.4, "#f0d0ff");
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = Math.max(Wt.grade.uniforms.uWisch.value, B.wisch(t, Z[i] - 0.06 + d)); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;
const kopfZiel = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
const redet = (t, ges = "froh") => (Fg.mund(t) === "reden" ? "reden" : ges);
const laufen = (t, ges = "froh", extra = {}) => ({ lauf: 1, phase: t * 8, ges, armL: 0.4, armR: 0.4, ...extra });
const welt = (lx, lz) => { const p = MP(lx, 0, lz); return [p.x, p.z]; };
const lokal = (x, z) => [x - M.g.position.x, z - M.g.position.z];

// ---- Taschenlampen (Opa und ich): Lampe in der Hand, Glas leuchtet, Lichtkegel beim Blinken ----
const lampeBau = () => { const g = new THREE.Group(); const k = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.1, 0.6, 12), new THREE.MeshStandardMaterial({ color: "#c83a2a", roughness: 0.4 }));
  k.rotation.x = Math.PI / 2; g.add(k); const gl = new THREE.Mesh(new THREE.CircleGeometry(0.12, 14), new THREE.MeshBasicMaterial({ color: new THREE.Color(3, 2.8, 2.2) })); gl.position.z = 0.31; g.add(gl); g.userData.glas = gl; Wt.scene.add(g); return g; };
const L_OPA = lampeBau(), L_ICH = lampeBau(); const K_OPA = Wt.kegel("#fff0c8", 0.3, 26, 2.4), K_ICH = Wt.kegel("#fff0c8", 0.3, 26, 2.4);
const lampe = (L, K, f, ziel, an) => { f.updateMatrixWorld(true); const h = Fg.handPos(f, true); L.visible = true; L.position.copy(h); L.lookAt(ziel);
  L.userData.glas.material.color.setScalar(an ? 3 : 0.25); K.visible = an; if (an) K.userData.richte(h, ziel); };
const blink = (t, f = 2.2) => Math.sin(t * Math.PI * 2 * f) > -0.1;

// ---- Requisiten ----
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.95, px: 1024 }); Wt.scene.add(tvBild);
const R_S = Al.STUBE; const loc = (R, x, y, z) => V(R.g.position.x + x, y, R.g.position.z + z);
const stube = (st = 6.5) => { Al.raumlicht(R_S, st, "#ffe2b8"); };
// Pressekonferenz als Fernsehbild: Vorhang, langer Tisch, vier Männer im Anzug, Mikrofone; art: "lesen" | "frage" | "blaettern" | "zettel"
const presse = (art, q = 0) => (x, w, h) => {
  const hg = x.createLinearGradient(0, 0, 0, h); hg.addColorStop(0, "#2a4a7a"); hg.addColorStop(1, "#1a2e52"); x.fillStyle = hg; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 14; i++) { x.fillStyle = i % 2 ? "rgba(255,255,255,0.04)" : "rgba(0,0,0,0.08)"; x.fillRect(i * w / 14, 0, w / 28, h * 0.62); }   // Vorhangfalten
  const mann = (cx, kopfY, s, anzug, brille, haar) => { x.fillStyle = anzug; x.beginPath(); x.ellipse(cx, kopfY + s * 2.0, s * 1.55, s * 1.3, 0, Math.PI, 0); x.fill(); x.fillRect(cx - s * 1.55, kopfY + s * 2.0, s * 3.1, s * 1.4);
    x.fillStyle = "#f4f4f0"; x.beginPath(); x.moveTo(cx - s * 0.35, kopfY + s * 0.9); x.lineTo(cx + s * 0.35, kopfY + s * 0.9); x.lineTo(cx, kopfY + s * 1.9); x.fill();
    x.fillStyle = "#6a1a2a"; x.fillRect(cx - s * 0.1, kopfY + s * 1.0, s * 0.2, s * 0.8);
    x.fillStyle = "#f0c8a8"; x.beginPath(); x.ellipse(cx, kopfY, s * 0.78, s * 0.92, 0, 0, 7); x.fill();
    x.fillStyle = haar; x.beginPath(); x.ellipse(cx, kopfY - s * 0.55, s * 0.78, s * 0.42, 0, Math.PI, 0); x.fill();
    if (brille) { x.strokeStyle = "#1a1a1a"; x.lineWidth = s * 0.08; for (const d of [-0.32, 0.32]) { x.beginPath(); x.rect(cx + d * s - s * 0.22, kopfY - s * 0.12, s * 0.44, s * 0.3); x.stroke(); } }
    x.fillStyle = "#1a1a1a"; for (const d of [-0.28, 0.28]) { x.beginPath(); x.arc(cx + d * s, kopfY, s * 0.07, 0, 7); x.fill(); } };
  const s = h * 0.085, ty = h * 0.62;
  mann(w * 0.17, h * 0.36, s, "#4a4a52", false, "#5a4a3a"); mann(w * 0.36, h * 0.35, s, "#3a3e48", true, "#d8d8d4");
  mann(w * 0.64, h * 0.36, s, "#505058", false, "#3a2a1a"); mann(w * 0.83, h * 0.35, s, "#44444c", true, "#8a8a86");
  x.fillStyle = "#e8e4da"; x.fillRect(0, ty, w, h * 0.12); x.fillStyle = "#c8c2b4"; x.fillRect(0, ty + h * 0.12, w, h * 0.3);   // Tisch
  for (const mx of [0.12, 0.31, 0.5, 0.69, 0.88]) { x.fillStyle = "#1a1a1a"; x.fillRect(w * mx - 2, ty - h * 0.1, 4, h * 0.1); x.beginPath(); x.ellipse(w * mx, ty - h * 0.11, 7, 12, 0, 0, 7); x.fill(); }
  // Hauptredner Mitte (grauhaarig, Brille): liest einen Zettel / blättert
  const cx = w * 0.5; mann(cx, h * 0.33, s * 1.12, "#3a3a42", true, "#c8c8c4");
  if (art === "lesen" || art === "zettel") { x.save(); x.translate(cx, ty - h * 0.08); x.rotate(-0.08); x.fillStyle = "#fbfaf4"; x.fillRect(-w * 0.07, -h * 0.13, w * 0.14, h * 0.17);
    x.fillStyle = "#6a6a6a"; for (let i = 0; i < 6; i++) x.fillRect(-w * 0.06, -h * 0.11 + i * h * 0.024, w * (0.09 + (i % 3) * 0.012), 3); x.restore(); }
  if (art === "blaettern") { for (let k = 0; k < 4; k++) { x.save(); x.translate(cx + (k - 1.5) * w * 0.05 + Math.sin(q * 20 + k) * 6, ty - h * 0.03 - k * 4); x.rotate(-0.3 + k * 0.2 + 0.1 * Math.sin(q * 14 + k)); x.fillStyle = "#fbfaf4"; x.fillRect(-w * 0.06, -h * 0.08, w * 0.12, h * 0.14); x.restore(); } }
  if (art === "frage") { // Hinterköpfe der Reporter vorn, einer hebt die Hand
    for (const [rx, rs] of [[0.12, 1.5], [0.3, 1.7], [0.72, 1.6], [0.9, 1.5]]) { x.fillStyle = "#2a2a2e"; x.beginPath(); x.ellipse(w * rx, h * 0.98, s * rs, s * rs * 1.1, 0, 0, 7); x.fill(); x.fillStyle = "#3a2a1a"; x.beginPath(); x.ellipse(w * rx, h * 0.86, s * rs * 0.7, s * rs * 0.8, 0, 0, 7); x.fill(); }
    x.fillStyle = "#4a3a2a"; x.beginPath(); x.ellipse(w * 0.52, h * 0.9, s * 0.8, s * 0.9, 0, 0, 7); x.fill(); x.strokeStyle = "#5a5a62"; x.lineWidth = s * 0.5; x.lineCap = "round";
    x.beginPath(); x.moveTo(w * 0.56, h * 1.0); x.lineTo(w * 0.6, h * 0.66); x.stroke(); x.fillStyle = "#f0c8a8"; x.beginPath(); x.ellipse(w * 0.605, h * 0.62, s * 0.28, s * 0.36, 0, 0, 7); x.fill(); }
  // Bauchbinde + Uhr
  x.fillStyle = "rgba(10,20,40,0.85)"; x.fillRect(0, h * 0.86, w, h * 0.14); x.fillStyle = "#ffffff"; let px = Math.round(h * 0.075); x.font = FONT(px); x.textAlign = "left"; x.textBaseline = "middle";
  x.fillText(B.T({ de: "PRESSEKONFERENZ · LIVE", en: "PRESS CONFERENCE · LIVE" }), w * 0.03, h * 0.93); x.textAlign = "right"; x.fillText("18:57", w * 0.97, h * 0.93); };
const TV = (art, q = 0) => { R_S.tv.updateMatrixWorld(true); tvBild.position.copy(R_S.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R_S.tv.getWorldQuaternion(new THREE.Quaternion())); tvBild.visible = true;
  tvBild.userData.zeichne(presse(art, q), art === "blaettern" ? "tv19b" + Math.floor(q * 30) + B.SPRACHE : "tv19" + art + B.SPRACHE); };
const TVM = () => { R_S.tv.updateMatrixWorld(true); return R_S.tv.localToWorld(V(0, 0, 0.15)); };
const TVN = () => { R_S.tv.updateMatrixWorld(true); return R_S.tv.localToWorld(V(0, 0, 1)).sub(TVM()).normalize(); };
// Hämmer, Splitter, Geldschein, Zettel
const HAMMER = [0, 1, 2, 3].map(() => { const h = O.hammer(); h.scale.setScalar(1.25); Wt.scene.add(h); return h; });
const hammerHalten = (h, f, schlag) => { f.updateMatrixWorld(true); const p = Fg.handPos(f, true); h.visible = true; h.position.copy(p); h.rotation.set(0, f.rotation.y, 0); h.rotateX(0.9 - 1.2 * schlag); h.translateY(-0.25); };
const SN = 30; const SPL = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(0.12, 0), new THREE.MeshStandardMaterial({ color: "#d8d4ca", roughness: 0.9 }), SN); SPL.frustumCulled = false; Wt.scene.add(SPL);
const splitter = (t, mitte, an) => { const m = new THREE.Matrix4(); for (let i = 0; i < SN; i++) { if (!an) { m.makeScale(0, 0, 0); } else { const f = (t * 1.6 + i / SN) % 1, a = i * 2.39;
  const p = mitte.clone().add(V(Math.cos(a) * 1.6 * f + (i % 5 - 2) * 0.6, 1.2 * Math.sin(f * Math.PI) - 2.2 * f * f, 0.4 + 1.8 * f)); m.makeScale(1, 1, 1); m.setPosition(p); } SPL.setMatrixAt(i, m); } SPL.instanceMatrix.needsUpdate = true; SPL.visible = an; };
const SCHEIN = Al.leinwand(1.6, 0.85, { px: 512 }); SCHEIN.material.side = THREE.DoubleSide; Wt.scene.add(SCHEIN);
SCHEIN.userData.zeichne((x, w, h) => { const g = x.createLinearGradient(0, 0, w, h); g.addColorStop(0, "#5a7ab8"); g.addColorStop(1, "#3a5a98"); x.fillStyle = g; x.fillRect(0, 0, w, h);
  x.strokeStyle = "rgba(255,255,255,0.5)"; x.lineWidth = 6; x.strokeRect(10, 10, w - 20, h - 20); x.fillStyle = "#e8eef8"; x.beginPath(); x.ellipse(w * 0.72, h * 0.5, h * 0.3, h * 0.36, 0, 0, 7); x.fill();
  x.fillStyle = "#ffffff"; x.font = FONT(Math.round(h * 0.42)); x.textAlign = "left"; x.textBaseline = "middle"; x.fillText("100", w * 0.07, h * 0.4);
  x.font = FONT(Math.round(h * 0.12)); x.fillText("DEUTSCHE MARK", w * 0.07, h * 0.78); });
const ZETTEL = Al.leinwand(3.0, 4.0, { px: 768 }); ZETTEL.material.side = THREE.DoubleSide; Wt.scene.add(ZETTEL);
ZETTEL.userData.zeichne((x, w, h) => { x.fillStyle = "#fbf8ee"; x.fillRect(0, 0, w, h); x.fillStyle = "#2a2a2a"; x.textAlign = "left"; x.textBaseline = "top";
  x.font = `700 ${Math.round(w * 0.055)}px 'Courier New', monospace`; const z = B.T({ de: ["REISEREGELUNG", "", "Privatreisen nach dem", "Ausland können ohne", "Vorliegen von Voraus-", "setzungen beantragt", "werden. …", "", "", ""], en: ["TRAVEL RULES", "", "Private trips abroad", "may be applied for", "without the usual", "preconditions. …", "", "", "", ""] });
  z.forEach((s, i) => x.fillText(s, w * 0.08, h * 0.07 + i * w * 0.075));
  x.fillStyle = "#c82a2a"; x.font = FONT(Math.round(w * 0.075)); x.fillText(B.T({ de: "GILT AB: 10.11.1989,", en: "VALID FROM: NOV 10,", }), w * 0.08, h * 0.72); x.fillText(B.T({ de: "4:00 UHR", en: "1989, 4:00 AM" }), w * 0.08, h * 0.8);
  x.strokeStyle = "#c82a2a"; x.lineWidth = 9; x.beginPath(); x.ellipse(w * 0.5, h * 0.785, w * 0.47, h * 0.1, -0.03, 0, 7); x.stroke(); }, "zettel" + B.SPRACHE);
// Schild am Grenzübergang
const SCHILD = Al.leinwand(9, 2.4, { px: 1024 }); Wt.scene.add(SCHILD); { const p = MP(UX - 15.6, 0, -29.2); SCHILD.position.set(p.x, 7.2, p.z); SCHILD.rotation.y = 0; }
const PF = [0, 1].map(k => { const m = new THREE.Mesh(new THREE.BoxGeometry(0.22, 7.2, 0.22), new THREE.MeshStandardMaterial({ color: "#3a3e48", roughness: 0.6 })); const p = MP(UX - 15.6 + (k ? 3.8 : -3.8), 0, -29.32); m.position.set(p.x, 3.6, p.z); Wt.scene.add(m); return m; });
Al.schreibe(SCHILD, [B.T({ de: "GRENZÜBERGANG", en: "BORDER CROSSING" }), B.T({ de: "BORNHOLMER STRASSE", en: "BORNHOLMER STRASSE" })], { bg: "#f4f4ee", fg: "#1a1a1a", font: FONT(120) });

// ---- Menge am Grenzübergang: nur auf der Straße (x UX ± 12), vor der Schranke (z < −15); nach dem Öffnen auch dahinter ----
const MZ = -44; const MC = MP(UX, 0, MZ);
const nahBei = (p, r) => (x, z) => Math.hypot(x - p.x, z - p.z) < r;
const sicht = (a, b, r = 2.6) => (x, z) => { const dx = b.x - a.x, dz = b.z - a.z, L2 = dx * dx + dz * dz; const u = Math.max(0, Math.min(1, ((x - a.x) * dx + (z - a.z) * dz) / L2)); return Math.hypot(x - a.x - u * dx, z - a.z - u * dz) < r; };
const oder = (...f) => (x, z) => f.some(g => g && g(x, z));
const strasse = (offen) => (x, z) => { const [lx, lz] = lokal(x, z); return Math.abs(lx - UX) > 12.4 || (!offen && lz > -15.5) || (offen && lz > -15.5 && lz < -9.5 && lx < UX + 13 && lx > UX - 2) || lz > -1.5 + (offen ? 40 : 0); };
const menge = (t, o = {}) => { Z_.menge = { dx: MC.x + (o.dx ?? 0), dz: MC.z + (o.dz ?? 0), armeHoch: o.arme ?? ((i) => (i % 4 === 0 ? 1 : 0)), huepf: o.huepf ?? ((i) => 0), licht: 0.55,
  ohne: oder(strasse(o.offen), o.ohne) }; };
const grenzer = (t, offen = 0) => { // drei Soldaten hinter der Schranke (Westseite, z −8), schauen zur Menge; Offizier am Häuschen
  [[UX - 6, -7.2], [UX + 1, -6.6], [UX + 7, -7.4]].forEach(([x, z], i) => stellen(SOLD[i], MP(x, 0.05, z), Math.PI + (i - 1) * 0.15, { ges: offen > 0.5 ? "staunen" : (i === 1 ? "angst" : "ernst"), armL: 0.35, armR: 0.35, kopfDreh: 0.25 * Math.sin(t * 0.9 + i) }));
  stellen(OFFIZIER, MP(UX + 12.2, 0.05, -8.6), Math.PI - 0.5, { ges: offen > 0.5 ? "froh" : "ernst", armR: 0.35 + 1.0 * offen, armL: 0.35 }); };
const schranke = (hoch) => { M.schranke.userData.arm.rotation.z = -1.35 * hoch; };

// ---- Balkone ----
const ICH_B = MP(M.STAND_OST.x - 0.6, M.STAND_OST.y, M.STAND_OST.z + 0.6), OPA_B = MP(M.STAND_WEST.x + 0.5, M.STAND_WEST.y, M.STAND_WEST.z);
const balkonWelt = (offen = false) => { M.lampen(true); M.loch(false); schranke(offen ? 1 : 0); };

// =================== Einstellungen ===================
// 0 Hook: Dämmerung, du (10) auf dem Balkon im Osten, Blick über Todesstreifen und Mauer zu Opas Balkon – Karte „1989 · BERLIN“
sh(E[0] + 0.1, (t, q) => { daemmerung(); balkonWelt();
  stellen(ich, ICH_B, (t < wz("mauer", 0) - 0.15) ? 0.35 : 0.1, { ges: t > wz("opa", 0) - 0.3 ? "traurig" : "ernst", armL: 0.5, armR: 0.5, armLz: 0.1, armRz: -0.1 });
  stellen(opa, OPA_B, Math.PI, { ges: "froh", armL: 0.35, armR: 0.35 });
  if (t > wz("1989", 0) - 0.2) karte("1989 · BERLIN", "1989 · BERLIN", "gelb");
  const tm = wz("mauer", 0) - 0.15; if (t < tm) { const k = kopfZiel(ich, -0.4); kamera.fahrt(kl(t / tm), MP(11.8, 16.6, -38.6), MP(11.4, 16.5, -39.6), k, k, 48); }
  else kamera.fahrt(kl((t - tm) / (E[0] + 0.1 - tm)), MP(11.4, 17.0, -38.4), MP(11.2, 17.4, -36.4), MP(10, 13.0, 0), MP(10, 14.6, 16), 50); wisch(t, 0, tm - Z[0] + 0.06); abendLicht(); Z_.vignette = 0.45; });
// 1 Luftbild: die Mauer läuft durch die ganze Stadt, Wachturm, Todesstreifen – 155 KM, 28 JAHRE
sh(E[1] + 0.06, (t, q) => { daemmerung(); balkonWelt(); const tk = wz("hundertfünfundfünfzig", 1), tj = wz("achtundzwanzig", 1);
  if (t > tk - 0.2) karte("155 KM", "96 MILES", "gelb"); if (t > tj - 0.2) karte(B.T({ de: "28 JAHRE", en: "28 YEARS" }), B.T({ de: "28 JAHRE", en: "28 YEARS" }), "rot");
  kamera.fahrt(q, MP(-40, 46, -70), MP(-10, 40, -80), MP(40, 8, 0), MP(70, 10, 0), 56); abendLicht(); wisch(t, 1); });
// 2 Opa auf seinem Balkon blinkt mit der Taschenlampe (Tele über die Mauer), bei „Taschenlampe“ du blinkst zurück
sh(E[2] + 0.06, (t, q) => { daemmerung(0.95); balkonWelt(); const tt = wz("taschenlampe", 2) - 0.2;
  stellen(opa, OPA_B, Math.PI, { ges: "froh", armR: 1.45, armRz: 0, armL: 0.35 }); stellen(ich, ICH_B, 0.05, { ges: t > tt ? "froh" : "ernst", armR: t > tt ? 1.45 : 0.35, armL: 0.35 });
  const ob = kopfZiel(opa, -0.4), ib = kopfZiel(ich, -0.3);
  lampe(L_OPA, K_OPA, opa, ib, blink(t, 1.6)); if (t > tt) lampe(L_ICH, K_ICH, ich, ob, blink(t + 0.3, 1.6));
  if (t < tt) kamera.fahrt(kl((t - Z[2]) / (tt - Z[2])), MP(13.6, 15.8, 9.5), MP(13.2, 15.6, 10.5), ob.clone().add(V(0, -0.6, 0)), ob.clone().add(V(0, -0.6, 0)), 46);
  else kamera.fahrt(kl((t - tt) / (E[2] + 0.06 - tt)), MP(13.6, 16.6, -36.5), MP(13.0, 16.4, -37.5), ib.clone().add(V(0, -0.6, 0)), ib.clone().add(V(0, -0.6, 0)), 46);
  abendLicht(); Z_.vignette = 0.5; wisch(t, 2); wisch(t, 2, tt - Z[2] + 0.06); });
// 3 Wohnzimmer: du und Papa vor dem Fernseher (Pressekonferenz) – Papa gähnt
const STEH_P = loc(R_S, 1.0, 0, 4.6), STEH_I = loc(R_S, 2.4, 0, 4.2);
const vorTV = (t, gesP = "muede", gesI = "ernst") => { stellen(papa, STEH_P, zu(STEH_P, TVM()), { ges: gesP, armL: 0.35, armR: 0.35 }); stellen(ich, STEH_I, zu(STEH_I, TVM()), { ges: gesI, armL: 0.35, armR: 0.35 }); };
sh(E[3] + 0.06, (t, q) => { stube(); TV("lesen"); vorTV(t, t > wz("langweilige", 3) - 0.3 ? "muede" : "ernst");
  if (t > wz("neunten", 3) - 0.2) karte(B.T({ de: "9. NOV · 18:57", en: "NOV 9 · 6:57 PM" }), "", "gelb");
  if (t > wz("neunten", 3) - 0.2) Z_.zaehler = { wert: B.T({ de: "9. NOV · 18:57", en: "NOV 9 · 6:57 PM" }), einheit: "", farbe: "gelb" };
  kamera.fahrt(q, loc(R_S, -4.6, 6.0, 1.4), loc(R_S, -3.6, 5.8, 1.5), TVM().add(V(-2.2, -0.6, 1.4)), TVM().add(V(-1.0, -0.3, 0.6)), 56); innen(0.6); wisch(t, 3); });
// 4–6 Fernsehbild groß: liest vom Zettel / Reporter „Ab wann?“ / blättert – „SOFORT. UNVERZÜGLICH.“
const tvNah = (t, q, ab0 = 4.4, ab1 = 3.4) => { const m = TVM(), n = TVN(); kamera.fahrt(q, m.clone().add(n.clone().multiplyScalar(ab0)).add(V(0, 0.15, 0)), m.clone().add(n.clone().multiplyScalar(ab1)).add(V(0, 0.1, 0)), m, m, 44); innen(0.5); Z_.vignette = 0.55; };
sh(E[4] + 0.06, (t, q) => { stube(); TV("lesen"); vorTV(t); tvNah(t, q); if (t > wz("erlaubt", 4) - 0.3) karte(B.T({ de: "REISEN ERLAUBT", en: "TRAVEL ALLOWED" }), "", "gruen");
  if (t > wz("erlaubt", 4) - 0.3) Z_.zaehler = { wert: B.T({ de: "REISEN ERLAUBT", en: "TRAVEL ALLOWED" }), einheit: "", farbe: "gruen" }; wisch(t, 4); });
sh(E[5] + 0.06, (t, q) => { stube(); TV("frage"); vorTV(t); tvNah(t, q, 3.8, 3.2); if (t > wz("wann", 5) - 0.3) Z_.zaehler = { wert: B.T({ de: "AB WANN?", en: "STARTING WHEN?" }), einheit: "", farbe: "gelb" }; wisch(t, 5); });
sh(E[6] + 0.06, (t, q) => { stube(); const ts = wz("sofort", 6) - 0.2; TV(t < ts ? "blaettern" : "lesen", q); vorTV(t, t > ts ? "staunen" : "muede", t > ts ? "staunen" : "ernst"); tvNah(t, q, 4.2, 2.9);
  if (t > ts) Z_.zaehler = { wert: B.T({ de: "„SOFORT, UNVERZÜGLICH.“", en: "“IMMEDIATELY, WITHOUT DELAY.”" }), einheit: "", farbe: "rot" }; wisch(t, 6); });
// 7 Papa (Charon) dreht sich zu dir: „Hat der gerade sofort gesagt?“
sh(E[7] + 0.06, (t, q) => { stube(); TV("lesen"); stellen(papa, STEH_P, zu(STEH_P, loc(R_S, 2.8, 0, 2.2)) + 1.0, { ges: redet(t, "staunen"), armL: 0.8, armR: 0.8, armLz: 0.7, armRz: -0.7 });
  const I7 = loc(R_S, 2.8, 0, 2.2); stellen(ich, I7, zu(I7, STEH_P), { ges: "staunen", armL: 0.35, armR: 0.35 });
  const k = kopfZiel(papa, -0.6).lerp(kopfZiel(ich, -0.3), 0.3); kamera.vorFigur(q, papa, 6.4, 5.4, -1.8, 0.1, 48); innen(0.6);
  plus("SOFORT?!", "IMMEDIATELY?!", Z[7] + 0.4, "gelb"); wisch(t, 7); });
// 8 Grenzübergang Bornholmer Straße bei Nacht: tausende Menschen, du mittendrin (Kamera hebt sich aus der Menge)
const ICH_M = MP(UX + 1.6, 0.05, -22.5), PAPA_M = MP(UX - 0.6, 0.05, -22.0);
const SICHT_M = (kam, ziel) => sicht(kam, ziel, 2.6);
sh(E[8] + 0.06, (t, q) => { nacht(); balkonWelt(); const kam0 = MP(UX + 6, 4.2, -14.2); menge(t, { ohne: oder(nahBei(ICH_M, 2.2), nahBei(PAPA_M, 2.2), SICHT_M(kam0, ICH_M)) }); grenzer(t);
  stellen(ich, ICH_M, zu(ICH_M, MP(UX, 0, -12)), { ges: "staunen", armL: 0.35, armR: 0.35 }); stellen(papa, PAPA_M, zu(PAPA_M, MP(UX, 0, -12)), { ges: "ernst", armL: 0.35, armR: 0.35 });
  if (t > wz("tausende", 8) - 0.2) karte(B.T({ de: "TAUSENDE", en: "THOUSANDS" }), "", "gelb");
  const u = B.easeIO(q); kamera.fahrt(q, kam0, MP(UX + 22, 30, -10), kopfZiel(ich, -0.4), MP(UX, 0, -48), 56 + 6 * u); nachtLicht(); wisch(t, 8); });
// 9 Die Soldaten hinter der Schranke wissen von nichts – „KEIN BEFEHL“
sh(E[9] + 0.06, (t, q) => { nacht(); balkonWelt(); menge(t, {}); grenzer(t);
  if (t > wz("befehl", 9) - 0.3) karte(B.T({ de: "KEIN BEFEHL", en: "NO ORDERS" }), "", "rot");
  const z = kopfZiel(SOLD[1], -0.4); kamera.fahrt(q, MP(UX - 4.5, 4.6, -17.6), MP(UX - 3.6, 4.4, -16.6), z, z.clone().add(V(0.6, 0, 0)), 50); nachtLicht(); Z_.vignette = 0.5; wisch(t, 9); });
// 10 Zehn Uhr. Elf Uhr. „Tor auf! Tor auf!“ – Menge mit erhobenen Armen, Uhr-Karte
sh(E[10] + 0.06, (t, q) => { nacht(); balkonWelt(); const tt = wz("tor", 10) - 0.15, te = wz("elf", 10) - 0.15;
  const kam = MP(UX + 4.5, 5.2, -10.0); menge(t, { arme: (i) => (t > tt ? ((i + Math.floor(t * 2.4)) % 2) : (i % 4 === 0 ? 1 : 0)), huepf: (i) => (t > tt ? 0.3 * Math.max(0, Math.sin(t * 7 + i)) : 0), ohne: oder(nahBei(ICH_M, 2.2), sicht(kam, ICH_M, 2.4)) });
  grenzer(t); stellen(ich, ICH_M, zu(ICH_M, kam), { ges: t > tt ? "lachen" : "ernst", armL: t > tt ? 2.6 : 0.35, armR: t > tt ? 2.6 : 0.35 }); 
  karte(t < te ? "22:00" : "23:00", t < te ? "10:00 PM" : "11:00 PM", "gelb"); if (t > tt) plus("TOR AUF!", "OPEN THE GATE!", tt, "gelb");
  kamera.fahrt(q, kam, kam.clone().add(V(0.4, 0.6, 1.2)), MP(UX + 0.5, 3.4, -26), MP(UX + 0.5, 3.8, -30), 58); nachtLicht(); wisch(t, 10); wisch(t, 10, te - Z[10]); });
// 11 Halb zwölf: Der Offizier gibt nach – die Schranke geht hoch
sh(E[11] + 0.06, (t, q) => { nacht(); M.lampen(true); M.loch(false); const to = wz("öffnet", 11) - 0.2, hoch = kl((t - to) / 1.2);
  schranke(B.easeIO(hoch)); menge(t, { arme: (i) => (hoch > 0.5 ? 1 : i % 3 === 0 ? 1 : 0), huepf: (i) => (hoch > 0.5 ? 0.45 * Math.max(0, Math.sin(t * 7 + i)) : 0) }); grenzer(t, hoch);
  karte("23:30", "11:30 PM", "gelb"); if (hoch > 0.6) plus(B.T({ de: "OFFEN!", en: "OPEN!" }), B.T({ de: "OFFEN!", en: "OPEN!" }), to + 0.8, "gruen");
  kamera.fahrt(q, MP(UX + 3, 8.4, 7.0), MP(UX + 5, 8.8, 4.5), MP(UX + 2, 2.2, -14), MP(UX + 2, 2.6, -16), 56); nachtLicht(); wisch(t, 11); });
// 12 Tausende rennen los (durch die offene Mauer nach Westen) – du rennst über die Weststraße zu Opas Tür
const ICH_W0 = MP(UX + 4, 0.05, 1.5), ICH_W1 = MP(UX + 8, 0.05, 8), TUER = MP(M.TUER_WEST.x, 0.05, M.TUER_WEST.z - 1.6), ICH_T0 = MP(M.TUER_WEST.x - 3, 0.05, 9.5);
sh(E[12] + 0.06, (t, q) => { nacht(); M.lampen(true); M.loch(false); schranke(1); const tf = wz("rennst", 12) - 0.15;
  if (t < tf) { const u = kl((t - Z[12]) / (tf - Z[12])); menge(t, { offen: true, dz: 26 * u, huepf: (i) => 0.4 * Math.max(0, Math.sin(t * 8 + i)), arme: (i) => (i % 2), ohne: (x, z) => { const [lx, lz] = lokal(x, z); return lz > 0.5 && Math.abs(lx - UX) > 12; } });
    grenzer(t, 1); kamera.fahrt(u, MP(UX + 16, 5, 10), MP(UX + 15, 6, 12), MP(UX, 3, -6), MP(UX, 3, -2), 58); karte(B.T({ de: "OFFEN", en: "OPEN" }), "", "gruen"); }
  else { const u = kl((t - tf) / (E[12] + 0.06 - tf)); stellen(ich, ICH_T0.clone().lerp(TUER.clone().add(V(-0.4, 0, -2.6)), u), zu(ICH_T0, TUER), laufen(t, "lachen"));
    stellen(opa, TUER, Math.PI, { ges: "staunen", armR: 1.3, armL: 0.35 }); lampe(L_OPA, K_OPA, opa, kopfZiel(ich, -1), true);
    kamera.fahrt(u, MP(M.TUER_WEST.x - 5, 4.4, 7), MP(M.TUER_WEST.x - 4, 4.2, 8.5), kopfZiel(opa, -1.2), kopfZiel(opa, -1.0), 54); }
  nachtLicht(); wisch(t, 12); wisch(t, 12, tf - Z[12]); });
// 13 Opa (Gacrux): „28 Jahre habe ich jeden Abend geblinkt.“ – Nahaufnahme an der Tür, Lampe in der Hand
const ICH_T = TUER.clone().add(V(-0.3, 0, -2.6));
sh(E[13] + 0.06, (t, q) => { nacht(); M.lampen(true); schranke(1);
  stellen(opa, TUER, zu(TUER, ICH_T), { ges: redet(t, "weinen"), armR: 1.0, armL: 0.9, armLz: 0.3 }); lampe(L_OPA, K_OPA, opa, kopfZiel(ich, -1), false);
  stellen(ich, ICH_T, zu(ICH_T, TUER), { ges: "lachen", armL: 0.6, armR: 0.6 });
  if (t > wz("achtundzwanzig", 13) - 0.2) karte(B.T({ de: "28 JAHRE", en: "28 YEARS" }), "", "gelb");
  const k = kopfZiel(opa, -0.5).lerp(kopfZiel(ich, -0.2), 0.3); kamera.fahrt(q, MP(M.TUER_WEST.x + 4.5, 4.6, 14.2), MP(M.TUER_WEST.x + 4.0, 4.5, 14.8), kopfZiel(opa, -0.5), kopfZiel(opa, -0.5), 46); nachtLicht(); Z_.vignette = 0.5; wisch(t, 13); });
// 14 Tage danach, Tag: Mauerspechte hämmern Stücke aus der bunten Westseite (Loch), du mittendrin
const LX = M.LOCH.x;
const spechte = (t) => { [[LX - 9, 3.2, 0], [LX - 6.4, 3.0, 1], [LX + 6.8, 3.1, 2]].forEach(([x, z, i]) => { const p = MP(x, 0.05, z); const s = Math.max(0, Math.sin(t * 6 + i * 2));
  stellen(SPECHT[i], p, Math.PI + (i === 2 ? 0.25 : -0.15), { ges: "froh", armR: 1.6 + 0.9 * s, armL: 0.6 }); hammerHalten(HAMMER[i], SPECHT[i], s); }); };
sh(E[14] + 0.06, (t, q) => { tag(); M.lampen(false); M.loch(true); schranke(1); spechte(t);
  const p = MP(LX + 3.6, 0.05, 2.9), s = Math.max(0, Math.sin(t * 6 + 1.3)); stellen(ich, p, Math.PI - 0.2, { ges: "lachen", armR: 1.6 + 0.9 * s, armL: 0.5 }); hammerHalten(HAMMER[3], ich, s);
  splitter(t, MP(LX - 6, 3.2, 0.6), true); if (t > wz("hämmern", 14) - 0.2) plus("KLOCK!", "CLINK!", wz("hämmern", 14) - 0.2, "gelb");
  karte(B.T({ de: "TAGE DANACH", en: "DAYS LATER" }), "", "gelb");
  kamera.fahrt(q, MP(LX + 7, 6.4, 18.5), MP(LX + 5, 6.0, 17.0), MP(LX - 1.5, 3.8, 0), MP(LX - 2, 3.6, 0), 56); tagLicht(); wisch(t, 14); });
// 15 Hundert Mark Begrüßungsgeld – auch du (Schein in der Hand, Zähler 0 → 100 DM), Opa daneben
sh(E[15] + 0.06, (t, q) => { tag(); M.lampen(false); M.loch(true); schranke(1); spechte(t);
  const p = MP(LX + 2.0, 0.05, 6.0), po = MP(LX + 4.6, 0.05, 6.8); stellen(ich, p, zu(p, MP(LX + 2, 0, 14)), { ges: "lachen", armR: 2.2, armL: 0.35 }); stellen(opa, po, zu(po, p), { ges: "lachen", armL: 0.35, armR: 0.35 });
  ich.updateMatrixWorld(true); const h = Fg.handPos(ich, true); SCHEIN.visible = true; SCHEIN.position.set(h.x, h.y + 0.55, h.z + 0.1); SCHEIN.rotation.set(0, ich.rotation.y, 0.05);
  const th = wz("hundert", 15) - 0.3; Z_.zaehler = { wert: Math.round(B.zaehlen(t, th, th + 0.8, 0, 100)), einheit: " DM", farbe: "gruen", vorzeichen: false };
  const k = kopfZiel(ich, -0.2); kamera.fahrt(q, MP(LX + 2.6, 4.0, 12.6), MP(LX + 2.4, 3.9, 11.4), k, k, 48); tagLicht(); wisch(t, 15); });
// 16 Der Zettel: „GILT AB 10.11.1989, 4:00 UHR“ – eigentlich erst am nächsten Morgen (Nacht, Zettel liegt auf der Straße an der offenen Schranke)
sh(E[16] + 0.06, (t, q) => { nacht(); M.lampen(true); M.loch(false); schranke(1); menge(t, { offen: true, dz: 18, huepf: (i) => 0.4 * Math.max(0, Math.sin(t * 8 + i)), arme: (i) => (i % 2) });
  const zp = MP(UX + 3, 0.16, -4); ZETTEL.visible = true; ZETTEL.position.copy(zp); ZETTEL.rotation.set(-Math.PI / 2, 0, 0.15);
  if (t > wz("morgen", 16) - 0.3) karte(B.T({ de: "ERST MORGEN!", en: "TOMORROW!" }), "", "rot");
  kamera.fahrt(q, zp.clone().add(V(0.4, 7.6, 4.8)), zp.clone().add(V(0.2, 6.4, 3.8)), zp.clone().add(V(0, 0, 0.9)), zp.clone().add(V(0, 0, 1.2)), 46); nachtLicht(); Z_.vignette = 0.55; wisch(t, 16); });
// 17 Schluss: offene Grenze bei Nacht, Menge strömt hindurch, du und Opa vorn – Kamera steigt über die Mauer
sh(DAUER + 1, (t, q) => { nacht(); M.lampen(true); M.loch(false); schranke(1); grenzer(t, 1);
  const pi = MP(UX + 17.5, 0.05, 11.5), po = MP(UX + 19.5, 0.05, 12.0);
  menge(t, { offen: true, dz: 20, huepf: (i) => 0.4 * Math.max(0, Math.sin(t * 8 + i)), arme: (i) => ((i + Math.floor(t * 2)) % 2), });
  
  if (t > wz("wort", 17) - 0.3) karte(B.T({ de: "1 WORT ZU FRÜH", en: "1 WORD TOO EARLY" }), "", "gelb");
  const u = kl((t - Z[17]) / (DAUER - Z[17])); kamera.fahrt(u, MP(UX + 24, 4.6, 15), MP(UX + 27, 16, 19), MP(UX + 12, 3.2, 2), MP(UX - 2, 1, -24), 54); nachtLicht(); wisch(t, 17); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [tvBild, L_OPA, L_ICH, K_OPA, K_ICH, SCHEIN, ZETTEL, SPL, ...HAMMER].forEach(o => o.visible = false); schranke(0); } });
