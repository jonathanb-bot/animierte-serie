// Tunnel-Kulissen (15.12., Folge 16 „Tunnel“; Issue #51 Geschichte: Tunnel von Cu Chi im Vietnamkrieg – nur Bauweise und Tricks, keine Gewalt).
//   ERDTUNNEL   Innenset bei (2600, 0, 2600): Küchenkammer aus Lehm (x −5…5, z 0…10, Höhe 5,6) mit Lehmofen (Rauchrohr in die Wand),
//               Regal mit Schalen, Mamas Ruheecke (Sofa, Stehlampe, Tischchen mit Tee), Leiter durch ein Loch in der Decke (Schacht nach oben, hell).
//               Von der Kammer (Wand z = 0, Bogenöffnung) läuft ein Gang 160 m nach −z: Bogenquerschnitt 3,6 m breit, 3,7 m hoch, Öllampen in
//               Wandnischen, dunkle Seitengänge. ERDTUNNEL.pos(x, y, z), ERDTUNNEL.lichter[0..2] (warme Punktlichter, pro Einstellung setzen
//               mit ERDTUNNEL.licht(i, pos, stärke)), ERDTUNNEL.ofen (userData.glut, userData.topf), ERDTUNNEL.flammen(t).
//   SCHNITT_HAUS / SCHNITT_WALD   Querschnitt durch die Erde (wie eine Ameisenfarm): vorne offene Schnittfläche bei lokal z = 0, darüber
//               die Oberfläche (Haus mit Garten bzw. Dschungel mit Palmen), darunter drei Etagen Gänge mit Küche (Lehmofen, Rauchkanal, der weit
//               rechts bei x 39,5 aus dem Boden kommt), Schlafraum, Krankenzimmer, Brunnen, Vorratsraum, Leitern in den Schächten.
//               Kamera vor der Schnittfläche (z > 0) und unter y ≈ 2 halten (sonst sieht man den Weltboden vor dem Schnitt).
//               .pos(x, y, z), .ETAGE = [Bodenhöhe L1, L2, L3], .luke (Falltür oben), .nebel(t, stärke) (Rauch als Bodennebel am Ausgang).
import { THREE, RoundedBoxGeometry, scene } from "./welt.js";
import * as O from "./objekte.js";
import { mergeGeometries } from "three/addons/utils/BufferGeometryUtils.js";
const mat = (c, r = 0.8, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
const bx = (w, h, d, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
const rb = (w, h, d, r, m) => new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 2, Math.min(r, w / 2, h / 2, d / 2)), m);
const an = (g, o, x = 0, y = 0, z = 0) => { o.position.set(x, y, z); g.add(o); return o; };
const zufall = (s = 1) => () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
const canvasTex = (w, h, fn, rep = null) => { const c = document.createElement("canvas"); c.width = w; c.height = h; fn(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t; };
// Lehm/Erde: Grundfarbe mit weichen Flecken, kleinen Steinen und feinen Wurzeln (fester Zufall → flackerfrei)
const erdeTex = (grund = "#8a5a36", rep = [1, 1], saat = 3) => canvasTex(256, 256, (x, w, h) => { const r = zufall(saat); x.fillStyle = grund; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 70; i++) { x.fillStyle = r() < 0.5 ? "rgba(40,20,8,0.10)" : "rgba(255,220,170,0.07)"; x.beginPath(); x.ellipse(r() * w, r() * h, 8 + r() * 22, 5 + r() * 12, r() * 3, 0, 7); x.fill(); }
  for (let i = 0; i < 26; i++) { x.fillStyle = ["#6a4a32", "#a8845e", "#5a3a26", "#c09a70"][i % 4]; x.beginPath(); x.ellipse(r() * w, r() * h, 2 + r() * 4, 1.5 + r() * 3, r() * 3, 0, 7); x.fill(); }
  x.strokeStyle = "rgba(60,36,18,0.35)"; x.lineWidth = 1.5; for (let i = 0; i < 4; i++) { x.beginPath(); let px = r() * w, py = r() * h; x.moveTo(px, py); for (let k = 0; k < 5; k++) { px += (r() - 0.5) * 30; py += 8 + r() * 10; x.lineTo(px, py); } x.stroke(); } }, rep);

// ======================= ERDTUNNEL (Innenset) =======================
export const ERDTUNNEL = (() => {
  const g = new THREE.Group(); g.position.set(2600, 0.12, 2600); scene.add(g); const R = { g, lampen: [] };   // 0,12 über dem Weltboden (sonst Z-Kampf mit dem Boden-Shader bei y 0)
  const HK = 5.6, GB = 3.6, GW = 1.9, GL = 160;     // Kammerhöhe, Gangbreite, Wandhöhe, Ganglänge
  const wandM = new THREE.MeshStandardMaterial({ map: erdeTex("#9a6a40", [3, 1.4], 5), roughness: 0.95, side: THREE.DoubleSide });
  const bodenM = new THREE.MeshStandardMaterial({ map: erdeTex("#6e4a2e", [3, 3], 9), roughness: 0.95 });
  const deckeM = new THREE.MeshStandardMaterial({ map: erdeTex("#7a5232", [3, 3], 13), roughness: 0.95, side: THREE.DoubleSide });
  // --- Kammer (x −5…5, z 0…10) ---
  const bo = bx(10.6, 0.2, 10.6, bodenM); bo.position.set(0, -0.1, 5); g.add(bo);
  { const s = new THREE.Shape(); s.moveTo(-5.3, -0.3); s.lineTo(5.3, -0.3); s.lineTo(5.3, 10.3); s.lineTo(-5.3, 10.3); s.lineTo(-5.3, -0.3);   // Decke mit Loch für den Schacht
    const lo = new THREE.Path(); lo.moveTo(-4.4, 1.2); lo.lineTo(-2.2, 1.2); lo.lineTo(-2.2, 3.4); lo.lineTo(-4.4, 3.4); lo.lineTo(-4.4, 1.2); s.holes.push(lo);
    const de = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: 0.3, bevelEnabled: false }), deckeM); de.rotation.x = Math.PI / 2; de.position.y = HK + 0.3; g.add(de); }
  for (const [w, x, z, ry] of [[10.6, 0, 10.15, 0], [10.6, -5.15, 5, Math.PI / 2], [10.6, 5.15, 5, Math.PI / 2]]) { const m = bx(w, HK + 0.4, 0.3, wandM); m.position.set(x, HK / 2, z); m.rotation.y = ry; g.add(m); }
  { const s = new THREE.Shape(); s.moveTo(-5.3, -0.2); s.lineTo(-GB / 2, -0.2); s.lineTo(-GB / 2, GW); s.absarc(0, GW, GB / 2, Math.PI, 0, true); s.lineTo(GB / 2, -0.2); s.lineTo(5.3, -0.2); s.lineTo(5.3, HK + 0.2); s.lineTo(-5.3, HK + 0.2); s.lineTo(-5.3, -0.2);
    const wz = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: 0.3, bevelEnabled: false, curveSegments: 20 }), wandM); wz.position.z = -0.3; g.add(wz);
    wz.geometry.computeBoundingBox(); const uv = wz.geometry.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) / 6, uv.getY(i) / 6); }
  // Schacht nach oben mit Leiter (oben hell = mein Zimmer)
  for (const [w, x, z, ry] of [[2.2, -3.3, 1.05, 0], [2.2, -3.3, 3.55, 0], [2.5, -4.55, 2.3, Math.PI / 2], [2.5, -2.05, 2.3, Math.PI / 2]]) { const m = bx(w, 6, 0.25, wandM); m.position.set(x, HK + 3.3, z); m.rotation.y = ry; g.add(m); }
  const hell = bx(2.4, 0.1, 2.6, new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 2.1, 1.6) })); hell.position.set(-3.3, HK + 5.6, 2.3); g.add(hell); R.schachtLicht = hell;
  const lei = O.leiter({ hoehe: 11, schief: 0 }); lei.position.set(-3.3, 0, 1.4); g.add(lei); R.leiter = lei;
  // Lehmofen an der Rückwand, Rohr in die Wand
  const ofen = O.lehmofen({ rohr: 3 }); ofen.position.set(2.4, 0, 8.4); ofen.rotation.y = Math.PI; g.add(ofen); R.ofen = ofen;
  const brennholz = new THREE.Group(); brennholz.position.set(4.3, 0, 6.6); g.add(brennholz); { const r = zufall(4); for (let i = 0; i < 7; i++) { const s = an(brennholz, new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.14, 1.6, 8), mat(["#8a5a32", "#7a4a2a", "#9a6a3a"][i % 3], 0.9)), (i % 3) * 0.3 - 0.3, 0.15 + Math.floor(i / 3) * 0.26, 0); s.rotation.x = Math.PI / 2; s.rotation.z = (r() - 0.5) * 0.2; } }
  // Regal mit Schalen und Krügen (rechte Wand)
  const reg = O.regal({ farbe: "#7a5232", boeden: 3, saat: 7 }); reg.position.set(4.6, 0, 3.0); reg.rotation.y = -Math.PI / 2; g.add(reg);
  // Mamas Ruheecke links: Teppich, Sofa, Stehlampe, Tischchen mit Tee, Bild an der Wand
  const tep = rb(4.6, 0.06, 4.2, 0.03, mat("#c8504a", 0.95)); tep.position.set(-2.4, 0.03, 6.8); g.add(tep);
  for (let i = 0; i < 6; i++) { const st = bx(4.4, 0.065, 0.12, mat("#f0d070", 0.9)); st.position.set(-2.4, 0.035, 5.0 + i * 0.7); g.add(st); }
  const sofa = O.sofa({ farbe: "#5a8ad8", kissen: "#f0c050", breite: 4.4 }); sofa.position.set(-3.85, 0, 6.8); sofa.rotation.y = Math.PI / 2; g.add(sofa); R.sofa = sofa;
  const sl = O.stehlampe({ an: true }); sl.position.set(-4.4, 0, 9.3); g.add(sl);
  const ti = O.tisch({ breite: 2.0, tiefe: 1.4, farbe: "#b8864a" }); ti.scale.setScalar(0.62); ti.position.set(-1.4, 0, 6.8); g.add(ti);
  const tasse = new THREE.Group(); an(tasse, new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.13, 0.3, 14), mat("#f4f0e8", 0.4)), 0, 0.15, 0); an(tasse, new THREE.Mesh(new THREE.TorusGeometry(0.08, 0.025, 6, 12), mat("#f4f0e8", 0.4)), 0.18, 0.16, 0); tasse.position.set(-1.3, 1.5, 6.6); g.add(tasse);
  const buch = rb(0.5, 0.1, 0.7, 0.02, mat("#2a8a5a", 0.7)); buch.position.set(-1.55, 1.5, 7.1); buch.rotation.y = 0.3; g.add(buch);
  const bild = new THREE.Group(); an(bild, rb(1.6, 1.2, 0.1, 0.03, mat("#c8964a", 0.6)), 0, 0, 0); an(bild, new THREE.Mesh(new THREE.PlaneGeometry(1.3, 0.9), new THREE.MeshStandardMaterial({ map: canvasTex(256, 180, (x, w, h) => {
    const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#8ac8f0"); gr.addColorStop(1, "#d8f0ff"); x.fillStyle = gr; x.fillRect(0, 0, w, h); x.fillStyle = "#4aa84a"; x.fillRect(0, h * 0.72, w, h); x.fillStyle = "#ffd23a"; x.beginPath(); x.arc(w * 0.8, h * 0.25, 18, 0, 7); x.fill();
    x.fillStyle = "#3a8ac8"; x.beginPath(); x.moveTo(w * 0.15, h * 0.72); x.lineTo(w * 0.45, h * 0.2); x.lineTo(w * 0.75, h * 0.72); x.fill(); }), roughness: 0.8 })), 0, 0, 0.06);
  bild.position.set(-4.96, 3.2, 6.8); bild.rotation.y = Math.PI / 2; g.add(bild);
  // Hängelampe über der Kammer (Öllampe an Kette) + Raumlicht-Punkt
  const hl = O.oellampe(); hl.position.set(0.5, HK - 1.6, 5.4); hl.scale.setScalar(1.6); g.add(hl); R.lampen.push(hl.userData.flamme);
  const kette = bx(0.05, 1.2, 0.05, mat("#3a3a3a", 0.5, 0.6)); kette.position.set(0.5, HK - 0.55, 5.4); g.add(kette);
  R.lampe = new THREE.Vector3(g.position.x + 0.5, g.position.y + HK - 1.8, g.position.z + 5.4); R.haengelampe = [hl, kette];
  // --- Gang (x −1,8…1,8, z 0…−160) ---
  const gbo = new THREE.Mesh(new THREE.PlaneGeometry(GB, GL).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: erdeTex("#6e4a2e", [1, 40], 9), roughness: 0.95 })); gbo.position.set(0, 0.01, -GL / 2); g.add(gbo);
  const gwM = new THREE.MeshStandardMaterial({ map: erdeTex("#9a6a40", [40, 0.6], 5), roughness: 0.95, side: THREE.DoubleSide });
  for (const sx of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(GL, GW + 0.1), gwM); w.rotation.y = sx * Math.PI / 2; w.position.set(sx * GB / 2, GW / 2 - 0.05, -GL / 2); g.add(w); }
  const bogen = new THREE.Mesh(new THREE.CylinderGeometry(GB / 2, GB / 2, GL, 28, 1, true, Math.PI / 2, Math.PI), new THREE.MeshStandardMaterial({ map: erdeTex("#8e6038", [2, 40], 7), roughness: 0.95, side: THREE.DoubleSide }));
  bogen.rotation.x = Math.PI / 2; bogen.position.set(0, GW, -GL / 2); g.add(bogen);
  // Nischen mit Öllampen (abwechselnd links/rechts) und dunkle Seitengänge
  const nischeM = mat("#5a3a22", 0.95), dunkelM = new THREE.MeshBasicMaterial({ color: "#0a0503" });
  for (let i = 0; i < 16; i++) { const z = -6 - i * 9.5, sx = i % 2 ? 1 : -1; const n = rb(0.7, 0.12, 0.9, 0.04, nischeM); n.position.set(sx * (GB / 2 - 0.3), 1.35, z); g.add(n);
    const l = O.oellampe(); l.position.set(sx * (GB / 2 - 0.32), 1.41, z); g.add(l); R.lampen.push(l.userData.flamme); }
  for (const [z, sx] of [[-22, 1], [-41, -1], [-67, 1], [-88, -1], [-120, 1]]) { const s = new THREE.Shape(); s.moveTo(-1.1, 0); s.lineTo(1.1, 0); s.lineTo(1.1, 1.5); s.absarc(0, 1.5, 1.1, 0, Math.PI, false); s.lineTo(-1.1, 0);
    const d = new THREE.Mesh(new THREE.ShapeGeometry(s, 16), dunkelM); d.position.set(sx * (GB / 2 - 0.02), 0.02, z); d.rotation.y = -sx * Math.PI / 2; g.add(d); }
  // Licht
  R.lichter = [0, 1, 2].map(() => { const l = new THREE.PointLight("#ffb060", 0, 22, 1.6); g.add(l); return l; });
  R.licht = (i, p, st = 18, farbe = "#ffb060") => { const l = R.lichter[i]; l.position.copy(p).sub(g.position); l.intensity = st; l.color.set(farbe); };
  R.aus = () => R.lichter.forEach(l => l.intensity = 0);
  R.flammen = (t) => { R.lampen.forEach((f, i) => { const w = 1 + 0.07 * Math.sin(t * 2.1 + i * 1.3); f.scale.set(1, w, 1); f.rotation.z = 0.06 * Math.sin(t * 1.6 + i); }); R.ofen.userData.glut.emissiveIntensity = 1.5 + 0.25 * Math.sin(t * 1.3); };
  R.pos = (x, y, z) => new THREE.Vector3(g.position.x + x, g.position.y + y, g.position.z + z); R.aus(); return R; })();

// ======================= SCHNITT (Querschnitt durch die Erde) =======================
const SCHICHT = [[0, "#4a3220"], [-1.5, "#7a5030"], [-6, "#8e5e38"], [-14, "#a06c42"], [-22, "#946038"], [-30, "#7a4c2c"], [-40, "#6a4026"], [-64, "#5a3620"]];
const schichtFarbe = (y) => { for (let i = 0; i < SCHICHT.length - 1; i++) { const [y0, c0] = SCHICHT[i], [y1, c1] = SCHICHT[i + 1]; if (y <= y0 && y >= y1) return new THREE.Color(c0).lerp(new THREE.Color(c1), (y0 - y) / (y0 - y1)); } return new THREE.Color(SCHICHT[SCHICHT.length - 1][1]); };
const HOHL = [
  [-7.5, -5, -7.5, 0.5],      // Schacht von oben (Luke)
  [-60, 20, -12, -7.5],       // Etage 1: Gang
  [12, 21, -13, -5.5],        // Küche
  [-20.5, -11, -12.5, -6.5],  // Schlafraum
  [21, 40, -7, -6],           // Rauchkanal waagerecht …
  [39, 40, -6, 0.5],          // … und hoch zur Oberfläche (weit weg von der Küche)
  [3, 5, -21.5, -7.5],        // Schacht 1 → 2
  [-60, 60, -21.5, -17],      // Etage 2: Gang
  [-21, -11, -22, -15.5],     // Krankenzimmer
  [13, 15.5, -34, -17],       // Brunnen
  [-6, -4, -31, -17],         // Schacht 2 → 3
  [-60, 9, -31, -26.5],       // Etage 3: Gang
  [-22, -13, -31.5, -25],     // Vorratsraum
];
// Zusatz für SCHNITT_CUCHI (16.12., Folge 17): Luftloch-Schacht unter einem Termitenhügel, Fluss links (Querschnitt mit Wasser),
// Wasserschacht von Etage 3 hoch ins Flussbett (Ausgang unter Wasser), Etage 3 links geflutet.
const LUFT_X = -30, FLUSS = [-60, -40, -5], WSCHACHT = [-53, -50.5];
const HOHL_CUCHI = [[LUFT_X - 0.4, LUFT_X + 0.4, -7.5, 0.5], [FLUSS[0], FLUSS[1], FLUSS[2], 0.5], [WSCHACHT[0], WSCHACHT[1], -26.5, FLUSS[2] + 0.1]];
const schnitt = (x0, z0, { oben = "haus", saat = 3, cuchi = false } = {}) => {
  const g = new THREE.Group(); g.position.set(x0, 0, z0); scene.add(g); const S = { g, ETAGE: [-12, -21.5, -31] }; const r = zufall(saat);
  const D = 7, XA = -60, XB = 60, YU = -64, ST = 0.5; const HH = cuchi ? HOHL.concat(HOHL_CUCHI) : HOHL;
  const hohl = (x, y) => HH.some(([a, b, c, d]) => x > a && x < b && y > c && y < d);
  // Schnittfläche: Reihen à 0,5 m, Erdstücke zwischen den Hohlräumen zusammengefasst, Farbe nach Erdschicht (Vertex-Farben)
  const teile = [];
  for (let y = YU; y < 0; y += ST) { const yc = y + ST / 2; let start = null;
    for (let x = XA; x <= XB; x += ST) { const xc = x + ST / 2; const erde = x < XB && !hohl(xc, yc);
      if (erde && start === null) start = x; if ((!erde || x >= XB) && start !== null) { const w = x - start; const geo = new THREE.BoxGeometry(w, ST, D); geo.translate(start + w / 2, yc, -D / 2);
        const c = schichtFarbe(yc); const v = 0.97 + 0.06 * Math.sin(yc * 3.1) ; c.multiplyScalar(v); if (yc > -0.5) c.set("#4a9a3a");
        const n = geo.attributes.position.count, cols = new Float32Array(n * 3); for (let i = 0; i < n; i++) { cols[i * 3] = c.r; cols[i * 3 + 1] = c.g; cols[i * 3 + 2] = c.b; } geo.setAttribute("color", new THREE.BufferAttribute(cols, 3)); teile.push(geo); start = null; } } }
  const front = new THREE.Mesh(mergeGeometries(teile), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 })); g.add(front); S.front = front;
  // Steinchen auf der Schnittfläche
  { const st = []; for (let i = 0; i < 420; i++) { const x = XA + 4 + r() * (XB - XA - 8), y = -1 - r() * 60; if (hohl(x, y) || hohl(x + 0.6, y) || hohl(x - 0.6, y) || hohl(x, y + 0.6) || hohl(x, y - 0.6)) continue;
      const geo = new THREE.SphereGeometry(0.18 + r() * 0.3, 8, 6); geo.scale(1.3, 0.8, 0.3); geo.translate(x, y, 0.02); const c = new THREE.Color(["#5a4a3e", "#b8a48a", "#6a5a4a", "#c8b498"][i % 4]);
      const n = geo.attributes.position.count, cols = new Float32Array(n * 3); for (let k = 0; k < n; k++) { cols[k * 3] = c.r; cols[k * 3 + 1] = c.g; cols[k * 3 + 2] = c.b; } geo.setAttribute("color", new THREE.BufferAttribute(cols, 3)); st.push(geo); }
    g.add(new THREE.Mesh(mergeGeometries(st), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.7 }))); }
  // Rückwand der Hohlräume + Erde dahinter
  const hinten = bx(XB - XA, -YU, 34, new THREE.MeshStandardMaterial({ map: erdeTex("#6a4428", [24, 8], 21), roughness: 0.95 })); hinten.position.set(0, YU / 2, -D - 17); g.add(hinten);
  // Oberfläche hinter der Schnittkante
  const gras = new THREE.Mesh(new THREE.PlaneGeometry(XB - XA, 60).rotateX(-Math.PI / 2), mat(oben === "wald" ? "#3a8a3a" : "#5ab84a", 0.95)); gras.position.set(0, 0.1, -30); g.add(gras);
  // Möbel in den Hohlräumen (Rückwand bei z = −D, Möbel bei z ≈ −3,5)
  const ZM = -3.6, lampen = [];
  const lampe = (x, y, z = -D + 0.5) => { const n = rb(0.8, 0.12, 0.8, 0.04, mat("#5a3a22", 0.95)); n.position.set(x, y, z); g.add(n); const l = O.oellampe(); l.position.set(x, y + 0.06, z); g.add(l); lampen.push(l.userData.flamme); };
  const ofen = O.lehmofen({ rohr: 2.5 }); ofen.position.set(16.5, -13, ZM); g.add(ofen); S.ofen = ofen;   // Rauchrohr nach hinten
  const rohr = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.34, 4.5, 12), mat("#b8744a", 0.95)); rohr.position.set(18.8, -9.4, ZM - 1.5); rohr.rotation.z = -0.9; g.add(rohr);   // zum Kanal
  for (let i = 0; i < 3; i++) { const k = O.krug({ farbe: ["#c8603a", "#b8502a", "#d87848"][i], groesse: 0.7 }); k.position.set(13.2 + i * 1.1, -13, ZM - 1.6); g.add(k); }
  for (let i = 0; i < 3; i++) { const m = rb(1.7, 0.3, 3.4, 0.12, mat(["#c8a060", "#b89050", "#d0aa6a"][i], 0.9)); m.position.set(-18.6 + i * 2.6, -12.35, ZM); g.add(m); const k = rb(1.1, 0.35, 0.7, 0.15, mat("#f0e8d8", 0.9)); k.position.set(-18.6 + i * 2.6, -12.05, ZM - 1.2); g.add(k); }
  const bett = O.krankenbett(); bett.scale.setScalar(0.6); bett.position.set(-17.5, -22, ZM); bett.rotation.y = Math.PI / 2; g.add(bett);
  const ks = rb(1.2, 1.6, 1.2, 0.08, mat("#f4f0e8", 0.6)); ks.position.set(-13.2, -21.2, ZM - 1); g.add(ks); const kr = bx(0.7, 0.2, 0.06, new THREE.MeshBasicMaterial({ color: "#e02a2a" })); kr.position.set(-13.2, -20.9, ZM - 0.38); g.add(kr); const kr2 = bx(0.2, 0.7, 0.06, kr.material); kr2.position.copy(kr.position); g.add(kr2);
  const wasser = bx(2.4, 2.6, D - 0.2, new THREE.MeshStandardMaterial({ color: "#2a7ab8", roughness: 0.15, metalness: 0.1, emissive: "#0a3050", emissiveIntensity: 0.4 })); wasser.position.set(14.25, -32.7, -D / 2); g.add(wasser);
  for (const sx of [12.6, 15.9]) { const p = rb(0.25, 3.2, 0.25, 0.05, mat("#7a5232", 0.85)); p.position.set(sx, -21.5 + 1.6, ZM); g.add(p); }
  const qb = rb(3.6, 0.22, 0.22, 0.05, mat("#7a5232", 0.85)); qb.position.set(14.25, -18.4, ZM); g.add(qb); const seil = bx(0.05, 9.5, 0.05, mat("#c8b080", 0.9)); seil.position.set(14.25, -23.2, ZM); g.add(seil);
  const eimer = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.32, 0.7, 14), mat("#8a8a90", 0.4, 0.6)); eimer.position.set(14.25, -28.2, ZM); g.add(eimer);
  for (let i = 0; i < 4; i++) { const s = rb(1.4, 1.3, 1.2, 0.4, mat("#d8c8a0", 0.95)); s.position.set(-20.4 + i * 1.6, -30.85, ZM - 1.2); g.add(s); }
  for (let i = 0; i < 2; i++) { const k = rb(1.6, 1.4, 1.4, 0.05, mat("#a87a4a", 0.85)); k.position.set(-19.6 + i * 2.2, -30.3, ZM + 1.0); g.add(k); }
  for (const [x, yu, h] of [[-6.25, -12, 12.6], [4, -21.5, 9.6], [-5, -31, 9.6]]) { const l = O.leiter({ hoehe: h, schief: 0 }); l.position.set(x, yu, -D + 1.6); l.scale.set(0.8, 1, 0.8); g.add(l); }
  for (const [x, y] of [[-34, -9.6], [-2, -9.6], [9, -9.6], [-30, -19.1], [-1, -19.1], [24, -19.1], [42, -19.1], [-30, -28.6], [2, -28.6], [-16, -10], [16.5, -8], [-16, -19.5], [-17.5, -28.6]]) lampe(x, y);
  S.lampen = lampen; S.flammen = (t) => lampen.forEach((f, i) => { const w = 1 + 0.07 * Math.sin(t * 2.1 + i * 1.3); f.scale.set(1, w, 1); f.rotation.z = 0.06 * Math.sin(t * 1.6 + i); });
  // Oberfläche
  if (oben === "haus") { const h = O.haus({ wand: "#f4d0d8", dach: "#5a3a3a", tuer: "#2a5ad8", breite: 13, tiefe: 10, stock: 2, saat: 9 }); h.position.set(-6, 0.04, -14); g.add(h); S.haus = h;
    for (const [x, z, s] of [[8, -9, 0.8], [16, -16, 0.7], [-22, -10, 0.75], [30, -12, 0.85]]) { const b = O.baum({ art: "rund", groesse: s, saat: Math.round(x * 3 + 50) }); b.position.set(x, 0.04, z); g.add(b); }
    const zn = O.zaun({ laenge: 40 }); zn.position.set(0, 0.04, -2.2); zn.scale.setScalar(0.75); g.add(zn); }
  else { for (let i = 0; i < 16; i++) { const p = O.palme({ hoehe: 8 + r() * 6, saat: i + 21 }); p.position.set(-44 + i * 6 + r() * 2, 0.04, -6 - r() * 22); if (cuchi && p.position.x < -36) continue; g.add(p); }
    for (let i = 0; i < 26; i++) { const b = O.baum({ art: "busch", groesse: 0.9 + r() * 0.6, krone: ["#3a8a3a", "#2a7a3a", "#4a9a3a"][i % 3], saat: i + 5 }); b.position.set(-50 + i * 4 + r() * 2, 0.04, -2.5 - r() * 6); if (Math.abs(b.position.x + 6.25) < 3.5) b.position.z -= 5;
      if (cuchi && (b.position.x < -38 || Math.abs(b.position.x - LUFT_X) < 3.2)) continue; g.add(b); } }
  if (cuchi) { // Termitenhügel über dem Luftloch, Fluss (Wasser im Schnitt halbdurchsichtig, damit man mich darin sieht), Schilf am Ufer
    const th = O.termitenhuegel(); th.position.set(LUFT_X, 0.0, -3.5); th.rotation.y = 0; g.add(th); S.termite = th;
    const wm = new THREE.MeshStandardMaterial({ color: "#2a6aa8", roughness: 0.2, metalness: 0.05, transparent: true, opacity: 0.55, depthWrite: false, emissive: "#0a2a48", emissiveIntensity: 0.35 });
    const wasser = (x0w, x1w, y0w, y1w) => { const m = bx(x1w - x0w, y1w - y0w, D - 0.1, wm); m.position.set((x0w + x1w) / 2, (y0w + y1w) / 2, -D / 2); m.renderOrder = 2; g.add(m); return m; };
    S.wasser = [wasser(FLUSS[0], FLUSS[1], FLUSS[2], -0.4), wasser(WSCHACHT[0], WSCHACHT[1], -26.5, FLUSS[2]), wasser(-60, -44, -31, -28.4)];
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(FLUSS[1] - FLUSS[0] + 40, 60).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: "#1e4a78", roughness: 0.15, metalness: 0.1, emissive: "#081c30", emissiveIntensity: 0.4 }));
    fl.position.set((FLUSS[0] + FLUSS[1]) / 2 - 20, -0.38, -D - 30 + 0.05); g.add(fl);
    const ufer = bx(2.2, 0.6, 60, mat("#5a4a2a", 0.95)); ufer.position.set(FLUSS[1] + 0.6, -0.15, -D - 30); g.add(ufer);
    for (let i = 0; i < 14; i++) { const h = 1.6 + r() * 1.4; const s = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.06, h, 5), mat(i % 2 ? "#6a8a3a" : "#8a9a4a", 0.9)); s.position.set(FLUSS[1] - 0.4 + r() * 2.2, h / 2 - 0.3, -1.2 - r() * 5); s.rotation.z = (r() - 0.5) * 0.3; g.add(s); }
    S.LUFT_X = LUFT_X; S.FLUSS = FLUSS; S.WSCHACHT = WSCHACHT; }
  const luke = O.falltuer({ breite: 2.5, tiefe: 2.8, offen: oben === "haus" ? 1 : 0, laub: oben !== "haus" }); luke.position.set(-6.25, 0.04, -3.5); g.add(luke); S.luke = luke;
  // Nebel am Rauchausgang (x 39,5): weiche Sprites, die über den Boden ziehen
  const nTex = canvasTex(128, 128, (x, w, h) => { const gr = x.createRadialGradient(w / 2, h / 2, 2, w / 2, h / 2, w / 2); gr.addColorStop(0, "rgba(235,238,242,0.9)"); gr.addColorStop(0.5, "rgba(225,228,235,0.45)"); gr.addColorStop(1, "rgba(220,225,232,0)"); x.fillStyle = gr; x.fillRect(0, 0, w, h); });
  const NB = []; for (let i = 0; i < 26; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: nTex, transparent: true, depthWrite: false, opacity: 0 })); g.add(s); NB.push([s, r(), r(), r()]); }
  S.AUS = new THREE.Vector3(39.5, 0, -3.5);
  S.nebel = (t, st = 1) => NB.forEach(([s, a, b, c], i) => { const f = ((t * 0.12 + a) % 1); s.visible = st > 0.01; if (!s.visible) return;
    const ang = b * Math.PI * 2; s.position.set(39.5 + Math.cos(ang) * (1 + f * 16), 0.6 + f * 2.2 + c * 1.2, -3.5 + Math.sin(ang) * (1 + f * 9) - 3); const sc = 3 + f * 7; s.scale.set(sc, sc * 0.55, 1);
    s.material.opacity = st * 0.55 * Math.sin(Math.PI * Math.min(1, f * 1.2)); });
  S.nebel(0, 0);
  S.pos = (x, y, z) => new THREE.Vector3(g.position.x + x, y, g.position.z + z); return S; };
export const SCHNITT_HAUS = schnitt(2600, 3400, { oben: "haus", saat: 3 });
export const SCHNITT_WALD = schnitt(-2600, 3400, { oben: "wald", saat: 7 });
// Cu Chi 1966 (Folge 17): wie SCHNITT_WALD, dazu Luftloch mit Termitenhügel (x −30), Fluss links (x −60…−40, Grund y −5), Wasserschacht
// (x −53…−50,5) von Etage 3 hoch ins Flussbett, Etage 3 links von x −44 geflutet (bis y −28,4). .termite, .wasser[], .LUFT_X, .FLUSS, .WSCHACHT.
export const SCHNITT_CUCHI = schnitt(-2600, 4400, { oben: "wald", saat: 7, cuchi: true });
