// Bausteine nur für den Nachbau „Rache“ (bsp-rache, 24.12.): Leucht-Skorpione (Schwarm), Riesen-Roboterskorpion, Küste mit Portal,
// Schiff „The Good Company“ im Sturm, Regen, Insel, Polaroids. Stil wie im Vorbild: kühle Blau-/Türkistöne, Cyan-Leuchten, Rückblende warm.
import { THREE, scene, mergeGeometries } from "../welt.js";
import { std, box, kug, zyl } from "../bausteine.js";
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const M4 = (x, y, z, rx = 0, ry = 0, rz = 0, s = [1, 1, 1]) => new THREE.Matrix4().compose(V(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), V(...s));
const leinwand = (w, h, f) => { const c = document.createElement("canvas"); c.width = w; c.height = h; f(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const zufall = (s) => () => ((s = (s * 16807) % 2147483647) / 2147483647);

export const METALL = std({ color: "#1d2a35", metalness: 0.62, roughness: 0.34 }), METALL2 = std({ color: "#33424f", metalness: 0.6, roughness: 0.4 });
export const LEUCHT = new THREE.MeshStandardMaterial({ color: "#9ff8ff", emissive: "#38dcff", emissiveIntensity: 1.5, roughness: 0.4 });

// =================== Kleine Leucht-Skorpione (ein InstancedMesh für Metall, eines fürs Leuchten) ===================
const skorpGeo = () => { const A = [], L = []; const g = (geo, m, arr = A) => { geo.applyMatrix4(m); arr.push(geo); };
  g(new THREE.SphereGeometry(0.2, 12, 8), M4(0, 0.11, 0, 0, 0, 0, [1, 0.5, 1.6]));                       // Körper
  g(new THREE.SphereGeometry(0.13, 10, 8), M4(0, 0.1, 0.34, 0, 0, 0, [1.1, 0.6, 0.9]));                   // Kopf
  for (let i = 0; i < 6; i++) { const a = -1.75 + i * 0.62, r = 0.3, y = 0.42 + Math.sin(a) * r, z = -0.3 + Math.cos(a) * r * 0.9 - 0.12; g(new THREE.SphereGeometry(0.085 - i * 0.007, 8, 6), M4(0, y, z));
    if (i % 2 === 0) g(new THREE.SphereGeometry(0.04, 6, 4), M4(0, y + 0.06, z), L); }                      // Schwanz, Glühpunkte
  g(new THREE.ConeGeometry(0.05, 0.18, 6), M4(0, 0.55, 0.02, 2.4, 0, 0)); g(new THREE.SphereGeometry(0.035, 6, 4), M4(0, 0.5, 0.08), L);   // Stachel
  for (const s of [-1, 1]) { g(new THREE.CylinderGeometry(0.03, 0.03, 0.3, 6), M4(s * 0.2, 0.09, 0.48, Math.PI / 2, 0, -s * 0.5)); g(new THREE.SphereGeometry(0.07, 8, 6), M4(s * 0.3, 0.09, 0.62, 0, 0, 0, [1, 0.6, 1.5]));
    for (let k = 0; k < 4; k++) g(new THREE.CylinderGeometry(0.018, 0.012, 0.32, 5), M4(s * 0.2, 0.06, 0.16 - k * 0.12, 0, 0, s * 1.15));
    g(new THREE.SphereGeometry(0.03, 6, 4), M4(s * 0.06, 0.16, 0.42), L); }                                 // Augen
  g(new THREE.BoxGeometry(0.05, 0.02, 0.42), M4(0, 0.21, -0.02), L);                                        // Leuchtstreifen auf dem Rücken
  return [mergeGeometries(A), mergeGeometries(L)]; };
export const schwarm = (n = 70) => { const [ga, gl] = skorpGeo(), a = new THREE.InstancedMesh(ga, METALL, n), l = new THREE.InstancedMesh(gl, LEUCHT, n); a.frustumCulled = l.frustumCulled = false; a.count = l.count = 0; scene.add(a, l);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler();
  return { a, l, setze: (liste) => { const k = Math.min(n, liste.length); for (let i = 0; i < k; i++) { const o = liste[i]; if (o.q) q.copy(o.q); else { e.set(o.rx ?? 0, o.ry ?? 0, o.rz ?? 0, "YXZ"); q.setFromEuler(e); } m.compose(o.p, q, V(o.s ?? 1, o.s ?? 1, o.s ?? 1)); a.setMatrixAt(i, m); l.setMatrixAt(i, m); }
    a.count = l.count = k; a.instanceMatrix.needsUpdate = l.instanceMatrix.needsUpdate = true; a.visible = l.visible = k > 0; } }; };

// =================== Riesen-Roboterskorpion (beweglich: Beine, Scheren, Schwanz) ===================
// Hoher Stand (Bauch über einem liegenden Menschen, Knie über Kopfhöhe), Beine reichen bis zum Boden, Leuchtstreifen auch am Bauch (Froschperspektive).
// Schwanz: positiver Winkel biegt nach oben; Ruhe = Bogen über dem Rücken, Stachel zeigt nach vorn; Schlag = über den Kopf nach vorn unten
export const SCHW_RUHE = [0.55, 0.5, 0.5, 0.48, 0.45, 0.42, 0.4], SCHW_VOR = [1.4, 0.7, 0.7, 0.2, 0.2, 0.3, 0.3];
export const riesenSkorpion = () => { const g = new THREE.Group(), K = new THREE.Group(); g.add(K); const R = { g, K }; const H = 1.6;
  const platte = (w, h, d, m = METALL) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  for (let i = 0; i < 5; i++) { const z = 2.4 - i * 1.25, w = 3.3 - i * 0.22; const p = platte(w, 1.15, 1.32); p.position.set(0, 2.25 + H, z); p.rotation.x = -0.05; K.add(p); const u = platte(w * 0.86, 0.55, 1.2, METALL2); u.position.set(0, 1.55 + H, z); K.add(u);
    const s = box(w * 0.8, 0.06, 0.1, LEUCHT); s.position.set(0, 2.86 + H, z - 0.66); K.add(s); const b = box(w * 0.42, 0.05, 0.5, LEUCHT); b.position.set(0, 1.26 + H, z); K.add(b);
    for (const sx of [-1, 1]) { const k = box(0.08, 0.5, 0.9, LEUCHT); k.position.set(sx * (w / 2 + 0.03), 2.2 + H, z); K.add(k); } }
  const kopf = platte(2.6, 1.0, 1.6); kopf.position.set(0, 2.05 + H, 3.65); kopf.rotation.x = 0.18; K.add(kopf); const kinn = platte(2.0, 0.5, 1.2, METALL2); kinn.position.set(0, 1.45 + H, 3.9); K.add(kinn);
  for (const [x, y] of [[-0.5, 2.35], [0.5, 2.35], [-0.95, 2.15], [0.95, 2.15]]) { const a = kug(0.18, LEUCHT, 12); a.position.set(x, y + H, 4.47); K.add(a); }
  const licht = new THREE.PointLight("#4fe0ff", 0, 26, 1.3); licht.position.set(0, 1.6 + H, 6.5); K.add(licht); R.licht = licht;
  const bauchLicht = new THREE.PointLight("#3fd8ff", 0, 12, 1.4); bauchLicht.position.set(0, 0.6 + H, 0.5); K.add(bauchLicht); R.bauchLicht = bauchLicht;
  // Beine: 4 je Seite, Hüfte → Oberschenkel nach oben-außen → Knie (leuchtet) → langer Unterschenkel bis zum Boden, Spitze
  R.beine = []; for (const s of [-1, 1]) for (let k = 0; k < 4; k++) { const h = new THREE.Group(); h.position.set(s * 1.45, 1.9 + H, 1.9 - k * 1.3); K.add(h);
    const o = new THREE.Group(); h.add(o); const ob = platte(0.38, 0.38, 2.6); ob.position.z = 1.3; o.add(ob); o.rotation.set(-0.6, s * (1.0 + k * 0.3), 0, "YXZ");
    const knie = new THREE.Group(); knie.position.z = 2.6; o.add(knie); const ub = platte(0.3, 0.3, 5.1, METALL2); ub.position.z = 2.55; knie.add(ub); knie.rotation.x = 1.65; const kg = kug(0.27, LEUCHT, 10); knie.add(kg);
    const sp = new THREE.Mesh(new THREE.ConeGeometry(0.17, 0.6, 8), METALL); sp.rotation.x = Math.PI / 2; sp.position.z = 5.4; knie.add(sp); const fuss = new THREE.Object3D(); fuss.position.z = 5.72; knie.add(fuss);
    R.beine.push({ s, k, o, knie, fuss, ry0: o.rotation.y }); }
  // Scheren: Schulter → Oberarm → Unterarm → feste + bewegliche Klaue (arm 0 = erhoben und eingeklappt, 1 = weit nach vorn geschlagen)
  R.scheren = []; for (const s of [-1, 1]) { const sh = new THREE.Group(); sh.position.set(s * 1.3, 2.0 + H, 4.1); K.add(sh); const oa = platte(0.6, 0.6, 2.2); oa.position.z = 1.1; sh.add(oa); sh.rotation.set(-0.45, s * 0.6, 0, "YXZ");
    const el = new THREE.Group(); el.position.z = 2.2; sh.add(el); el.rotation.y = -s * 1.15; const ua = platte(0.55, 0.55, 1.9, METALL2); ua.position.z = 0.95; el.add(ua); const eg = kug(0.2, LEUCHT, 10); el.add(eg);
    const hand = new THREE.Group(); hand.position.z = 1.9; el.add(hand); const ballen = platte(0.95, 0.75, 1.0); ballen.position.z = 0.4; hand.add(ballen);
    const fest = platte(0.32, 0.4, 1.5); fest.position.set(s * 0.25, 0, 1.5); hand.add(fest); const bew = new THREE.Group(); bew.position.set(-s * 0.25, 0, 0.9); hand.add(bew); const bk = platte(0.32, 0.4, 1.4); bk.position.z = 0.7; bew.add(bk);
    const gl = kug(0.14, LEUCHT, 10); gl.position.set(0, 0.42, 0.4); hand.add(gl); const spitze = new THREE.Object3D(); spitze.position.set(0, 0, 2.2); hand.add(spitze); R.scheren.push({ s, sh, el, bew, spitze }); }
  // Schwanz: 7 Glieder, jedes Kind des vorigen; Stachel am Ende
  R.schwanz = []; let el = new THREE.Group(); el.position.set(0, 2.3 + H, -3.3); K.add(el);
  for (let i = 0; i < 7; i++) { const gl = new THREE.Group(); el.add(gl); const sz = 1.0 - i * 0.07; const p = platte(1.25 * sz, 0.95 * sz, 1.65); p.position.z = -0.78; gl.add(p); const r = box(1.0 * sz, 0.07, 0.08, LEUCHT); r.position.set(0, 0.5 * sz, -1.5); gl.add(r);
    R.schwanz.push(gl); const n = new THREE.Group(); n.position.z = -1.6; gl.add(n); el = n; }
  const st = new THREE.Group(); el.add(st); const bulb = kug(0.55, METALL, 14); bulb.scale.set(1, 0.85, 1.2); bulb.position.z = -0.5; st.add(bulb); const spitze = new THREE.Mesh(new THREE.ConeGeometry(0.22, 1.3, 12), METALL2); spitze.rotation.x = -Math.PI / 2; spitze.position.z = -1.45; st.add(spitze);
  const sg = kug(0.08, LEUCHT, 10); sg.position.z = -2.0; st.add(sg); R.stachel = sg; R.stachelGruppe = st;
  // Pose: t, gang 0…1 (Laufen), schere 0…1 (offen), arm 0…1 (Scheren nach vorn schlagen), spreiz 0…1 (Scheren seitlich weit auf), hoch 0…1 (Scheren drohend nach oben), schlag 0 = hoch eingerollt … 1 = Stachel weit nach vorn, neig (Nicken)
  R.pose = ({ t = 0, gang = 0, schere = 0.2, arm = 0, spreiz = 0, hoch = 0, schlag = 0, neig = 0 } = {}) => { K.rotation.x = neig; K.position.y = 0.15 * gang * Math.abs(Math.sin(t * 9));
    for (const b of R.beine) { const ph = t * 9 + b.k * Math.PI / 2 + (b.s > 0 ? Math.PI : 0), sw = Math.sin(ph) * 0.3 * gang; b.o.rotation.y = b.ry0 + sw; b.o.rotation.x = -0.6 - Math.max(0, Math.cos(ph)) * 0.3 * gang; b.knie.rotation.x = 1.65; }
    for (const c of R.scheren) { c.bew.rotation.y = c.s * (0.08 + 0.55 * schere); c.sh.rotation.x = -0.45 - 0.75 * hoch + 1.0 * arm - 0.2 * gang * Math.sin(t * 6 + c.s); c.sh.rotation.y = c.s * (0.6 + 0.75 * spreiz); c.el.rotation.y = -c.s * (1.15 - 0.95 * arm - 0.5 * spreiz); }
    R.schwanz.forEach((gl, i) => { const ruhe = SCHW_RUHE[i], vor = SCHW_VOR[i]; gl.rotation.x = ruhe + (vor - ruhe) * schlag + 0.04 * (1 - schlag) * Math.sin(t * 2 + i); }); };   // gehaltener Stachel wackelt nicht
  R.welt = (o) => { g.updateMatrixWorld(true); return o.getWorldPosition(V(0, 0, 0)); };
  R.spitze = () => R.welt(R.stachel); R.pose(); return R; };

// =================== Wellen (gemeinsam für Küste, Meer, Insel) ===================
const wellen = (b, t2, seg, farbe, hoch) => { const ge = new THREE.PlaneGeometry(b, t2, seg, seg).rotateX(-Math.PI / 2), m = new THREE.Mesh(ge, std({ color: farbe, roughness: 0.32, metalness: 0.15, flatShading: true })); const P = ge.attributes.position, X = P.array.slice();
  m.userData.an = (t, a = hoch) => { for (let i = 0; i < P.count; i++) { const x = X[i * 3], z = X[i * 3 + 2]; P.setY(i, a * (0.55 * Math.sin(x * 0.09 + t * 1.25) + 0.45 * Math.sin(z * 0.13 - t * 1.05 + x * 0.04) + 0.22 * Math.sin((x + z) * 0.31 + t * 2.3))); } P.needsUpdate = true; ge.computeVertexNormals(); }; return m; };

// =================== Küste bei Nacht mit Portal-Wirbel am Himmel ===================
export const kueste = (x0, z0) => { const g = new THREE.Group(); g.position.set(x0, 0, z0); scene.add(g); g.visible = false; const pos = (x, y, z) => V(x0 + x, y, z0 + z);
  const sand = new THREE.Mesh(new THREE.PlaneGeometry(260, 140).rotateX(-Math.PI / 2), std({ color: "#5d6f7d", roughness: 0.95 })); sand.position.set(0, 0.02, 40); g.add(sand);
  const meer = wellen(600, 300, 110, "#0f3446", 0.55); meer.position.set(0, -0.35, -160); g.add(meer);
  const r = zufall(31), fels = std({ color: "#2a3640", roughness: 0.85, flatShading: true }); for (let i = 0; i < 16; i++) { const k = new THREE.Mesh(new THREE.DodecahedronGeometry(1 + r() * 2.6, 0), fels); k.position.set(-40 + r() * 80, 0.3, -6 - r() * 18); k.scale.y = 0.55 + r() * 0.5; k.rotation.y = r() * 6; g.add(k); }
  const PT = leinwand(1024, 1024, (x, w) => { const c = w / 2; const gr = x.createRadialGradient(c, c, 20, c, c, c); gr.addColorStop(0, "rgba(220,255,255,1)"); gr.addColorStop(0.18, "rgba(90,230,255,0.95)"); gr.addColorStop(0.5, "rgba(40,110,220,0.6)"); gr.addColorStop(1, "rgba(10,20,60,0)"); x.fillStyle = gr; x.fillRect(0, 0, w, w);
    x.lineCap = "round"; for (let a = 0; a < 6; a++) { x.beginPath(); for (let k = 0; k < 260; k++) { const u = k / 260, rr = 40 + u * 440, ph = a * Math.PI / 3 + u * 9.5; x.lineTo(c + Math.cos(ph) * rr, c + Math.sin(ph) * rr * 0.98); } x.strokeStyle = `rgba(${a % 2 ? "150,255,255" : "120,120,255"},0.55)`; x.lineWidth = 16; x.stroke(); } });
  const portal = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: PT, transparent: true, depthWrite: false, fog: false })); portal.position.set(10, 46, -150); portal.scale.setScalar(90); g.add(portal);
  return { g, pos, portal, an: (t) => { g.visible = true; meer.userData.an(t); portal.rotation.z = -t * 0.35; } }; };

// =================== Schiff „The Good Company“ im Sturm (Deck mit Lampions, Reling, Mast, Kajüte) + Meer ===================
export const schiff = (x0, z0) => { const g = new THREE.Group(); g.position.set(x0, 0, z0); scene.add(g); g.visible = false; const W = new THREE.Group(); g.add(W);
  const meer = wellen(900, 900, 150, "#0c2a3c", 1.4); g.add(meer);
  const S = new THREE.Group(); g.add(S); const holz = std({ color: "#5a3a24", roughness: 0.7 }), dunkel = std({ color: "#1d2630", roughness: 0.6 }), weiss = std({ color: "#d8d4c8", roughness: 0.7 });
  const sh = new THREE.Shape(); sh.moveTo(-15, 4); sh.lineTo(16, 4.6); sh.quadraticCurveTo(18.5, 2.5, 14, -1.2); sh.lineTo(-13, -1.2); sh.quadraticCurveTo(-15.5, 1, -15, 4);
  const rumpf = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: 7.2, bevelEnabled: true, bevelSize: 0.35, bevelThickness: 0.5, bevelSegments: 2 }), dunkel); rumpf.position.z = -3.6; S.add(rumpf);
  const streif = box(30, 0.35, 8.0, std({ color: "#b8902e", roughness: 0.5 })); streif.position.set(0.5, 3.2, 0); S.add(streif);
  const PL = leinwand(1024, 512, (x, w, h) => { x.fillStyle = "#6e4a2e"; x.fillRect(0, 0, w, h); for (let i = 0; i < 16; i++) { x.fillStyle = i % 2 ? "#664328" : "#74502f"; x.fillRect(0, i * 32, w, 30); x.fillStyle = "rgba(0,0,0,0.35)"; x.fillRect(0, i * 32 + 30, w, 2); for (let k = 0; k < 5; k++) x.fillRect(((i * 197 + k * 233) % w), i * 32, 2, 30); } });
  PL.wrapS = PL.wrapT = THREE.RepeatWrapping; PL.repeat.set(3, 1); const deck = new THREE.Mesh(new THREE.PlaneGeometry(30, 7.4).rotateX(-Math.PI / 2), std({ map: PL, roughness: 0.42, metalness: 0.05 })); deck.position.set(0.5, 4.45, 0); S.add(deck);
  for (const z of [-3.6, 3.6]) { const rl = box(30, 0.16, 0.16, holz); rl.position.set(0.5, 5.75, z); S.add(rl); for (let x = -14; x <= 15; x += 1.5) { const p = zyl(0.06, 0.06, 1.3, holz, 6); p.position.set(x, 5.1, z); S.add(p); } }
  const mast = zyl(0.28, 0.34, 18, holz, 12); mast.position.set(3, 13, 0); S.add(mast); const raa = zyl(0.14, 0.14, 9, holz, 8); raa.rotation.z = Math.PI / 2; raa.position.set(3, 17, 0); raa.rotation.y = Math.PI / 2; S.add(raa);
  const kaj = box(6, 3.2, 5.2, weiss); kaj.position.set(-9, 6.05, 0); S.add(kaj); const dach = box(6.5, 0.3, 5.8, holz); dach.position.set(-9, 7.8, 0); S.add(dach);
  const fen = box(1.4, 1.0, 0.05, new THREE.MeshStandardMaterial({ color: "#ffd890", emissive: "#ffb050", emissiveIntensity: 1.2 })); fen.position.set(-5.97, 6.3, 0); fen.rotation.y = Math.PI / 2; S.add(fen);
  const NAME = leinwand(1024, 160, (x, w, h) => { x.fillStyle = "#1d2630"; x.fillRect(0, 0, w, h); x.fillStyle = "#e8d6a0"; x.font = "900 96px Georgia, serif"; x.textAlign = "center"; x.fillText("THE GOOD COMPANY", w / 2, 116); });
  const schild = new THREE.Mesh(new THREE.PlaneGeometry(9, 1.4), std({ map: NAME, roughness: 0.6 })); schild.position.set(-2, 2.0, 3.98); S.add(schild);
  // Lampions: Leine vom Mast zur Kajüte, warme Papierlaternen
  R_L.length = 0; const farben = ["#ff9a3c", "#ff6a3a", "#ffc24a", "#ff7a4a", "#ffb03a", "#ff8a3a"];
  for (const z of [-2.2, 2.2]) for (let i = 0; i < 7; i++) { const u = i / 6, x = -6 + u * 9, y = 10.4 - Math.sin(u * Math.PI) * 0.7; const m = new THREE.MeshStandardMaterial({ color: farben[i % 6], emissive: farben[i % 6], emissiveIntensity: 1.3, roughness: 0.6 }); const l = kug(0.26, m, 14); l.scale.y = 1.25; l.position.set(x, y, z); S.add(l); R_L.push(l); }
  const LI = [new THREE.PointLight("#ffb060", 0, 22, 1.4), new THREE.PointLight("#ff9040", 0, 22, 1.4)]; LI[0].position.set(-3, 9.6, 0); LI[1].position.set(2.5, 9.6, 0); S.add(...LI);
  const deckPos = (x, z) => { S.updateMatrixWorld(true); return S.localToWorld(V(x, 4.47, z)); };
  return { g, S, meer, deckPos, lichter: LI, an: (t, { sturm = 1, schaukeln = 1, lampions = 1 } = {}) => { g.visible = true; meer.userData.an(t, 1.4 * sturm); S.position.y = (0.5 * Math.sin(t * 0.9)) * schaukeln * sturm; S.rotation.z = 0.045 * Math.sin(t * 0.8) * schaukeln * sturm; S.rotation.x = 0.03 * Math.sin(t * 0.63 + 1) * schaukeln * sturm; LI.forEach(l => { l.intensity = 9 * lampions; }); } }; };
const R_L = [];

// =================== Regen (dünne Striche, fallen schräg) ===================
export const regen = (n = 1400) => { const geo = new THREE.BoxGeometry(0.018, 0.75, 0.018), m = new THREE.MeshBasicMaterial({ color: "#a8c8e0", transparent: true, opacity: 0.42, depthWrite: false }), im = new THREE.InstancedMesh(geo, m, n); im.frustumCulled = false; im.visible = false; scene.add(im);
  const r = zufall(7), B = Array.from({ length: n }, () => [r(), r(), r(), 0.8 + r() * 0.5]), mat = new THREE.Matrix4(), q = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0, 0.28));
  return { im, setze: (t, mitte, { rx = 14, ry = 12, rz = 14, wind = 3.2 } = {}) => { im.visible = true; for (let i = 0; i < n; i++) { const [a, b, c, v] = B[i], h = ((b * ry - t * 22 * v) % ry + ry) % ry; mat.compose(V(mitte.x + (a - 0.5) * 2 * rx + (h - ry) * 0.28 * wind / 3.2, mitte.y - ry / 2 + h, mitte.z + (c - 0.5) * 2 * rz), q, V(1, v, 1)); im.setMatrixAt(i, mat); } im.instanceMatrix.needsUpdate = true; } }; };

// =================== Insel im Gewitter: Felsküste, Steinkugel ===================
export const insel = (x0, z0) => { const g = new THREE.Group(); g.position.set(x0, 0, z0); scene.add(g); g.visible = false; const pos = (x, y, z) => V(x0 + x, y, z0 + z);
  const boden = new THREE.Mesh(new THREE.PlaneGeometry(200, 120).rotateX(-Math.PI / 2), std({ color: "#1e262e", roughness: 0.9 })); boden.position.set(0, 0.02, 30); g.add(boden);
  const meer = wellen(600, 300, 100, "#0a2232", 1.1); meer.position.set(0, -0.5, -150); g.add(meer);
  const r = zufall(51), fels = std({ color: "#151c22", roughness: 0.8, flatShading: true }); for (let i = 0; i < 26; i++) { const k = new THREE.Mesh(new THREE.IcosahedronGeometry(1.2 + r() * 3.2, 0), fels); const s = i % 2 ? 1 : -1; k.position.set(s * (6 + r() * 40), 0.2, -3 - r() * 26); k.scale.set(1 + r() * 0.6, 0.45 + r() * 0.35, 0.8 + r() * 0.5); k.rotation.set(r() * 0.6, r() * 6, r() * 0.6); g.add(k); }
  const kugel = kug(1.05, std({ color: "#3a4048", roughness: 0.75, flatShading: true }), 14); g.add(kugel);
  return { g, pos, kugel, an: (t) => { g.visible = true; meer.userData.an(t, 1.1); } }; };

// =================== Weinglas ===================
export const weinglas = () => { const g = new THREE.Group(), gl = new THREE.MeshStandardMaterial({ color: "#f2fbff", emissive: "#5a7080", emissiveIntensity: 0.35, transparent: true, opacity: 0.42, roughness: 0.05, metalness: 0.1, depthWrite: false });
  const fuss = zyl(0.16, 0.18, 0.03, gl, 16); g.add(fuss); const stiel = zyl(0.025, 0.025, 0.34, gl, 8); stiel.position.y = 0.18; g.add(stiel);
  const kelch = new THREE.Mesh(new THREE.LatheGeometry([V(0.0, 0, 0), V(0.1, 0.03, 0), V(0.17, 0.14, 0), V(0.16, 0.3, 0), V(0.13, 0.42, 0)].map(p => new THREE.Vector2(p.x, p.y)), 20), gl); kelch.position.y = 0.34; g.add(kelch);
  const wein = new THREE.Mesh(new THREE.LatheGeometry([new THREE.Vector2(0, 0), new THREE.Vector2(0.095, 0.035), new THREE.Vector2(0.15, 0.13), new THREE.Vector2(0.155, 0.2), new THREE.Vector2(0, 0.2)], 20), std({ color: "#b3182e", emissive: "#4a0612", emissiveIntensity: 0.5, roughness: 0.15 })); wein.position.y = 0.35; g.add(wein); g.userData.wein = wein; return g; };

// =================== Polaroids (Gesichter der vier, Freundschaft, Schiffskauf) ===================
const kopfMalen = (x, cx, cy, r, o) => { x.lineWidth = 9; x.strokeStyle = "#1b1418"; x.lineJoin = x.lineCap = "round";
  x.fillStyle = o.hemd; x.beginPath(); x.ellipse(cx, cy + r * 2.05, r * 1.35, r * 0.9, 0, Math.PI, 0); x.fill(); x.stroke();
  x.fillStyle = o.haut; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); x.stroke();
  x.fillStyle = o.haare; if (o.frisur === "seite") { x.beginPath(); x.moveTo(cx - r, cy - 0.1 * r); x.quadraticCurveTo(cx - r * 0.95, cy - r * 1.25, cx + r * 0.2, cy - r * 1.05); x.quadraticCurveTo(cx + r * 1.05, cy - r * 0.9, cx + r, cy - 0.15 * r); x.quadraticCurveTo(cx + r * 0.3, cy - r * 0.55, cx - r * 0.2, cy - r * 0.7); x.closePath(); x.fill(); x.stroke(); }
  else if (o.frisur === "kurz") { x.beginPath(); x.arc(cx, cy, r, Math.PI * 1.05, Math.PI * 1.95); x.quadraticCurveTo(cx, cy - r * 0.55, cx - r * 0.98, cy - r * 0.3); x.fill(); x.stroke(); }
  else if (o.frisur === "wild") { x.beginPath(); for (let i = 0; i <= 10; i++) { const a = Math.PI + i * Math.PI / 10, rr = r * (i % 2 ? 1.2 : 0.98); x.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr - r * 0.1); } x.quadraticCurveTo(cx, cy - r * 0.4, cx - r, cy - r * 0.05); x.fill(); x.stroke(); }
  if (o.bart) { x.fillStyle = "#2a1a12"; x.beginPath(); x.moveTo(cx - r * 0.8, cy + r * 0.35); x.quadraticCurveTo(cx - r * 0.62, cy + r * 1.08, cx, cy + r * 1.1); x.quadraticCurveTo(cx + r * 0.62, cy + r * 1.08, cx + r * 0.8, cy + r * 0.35); x.quadraticCurveTo(cx + r * 0.5, cy + r * 0.78, cx, cy + r * 0.8); x.quadraticCurveTo(cx - r * 0.5, cy + r * 0.78, cx - r * 0.8, cy + r * 0.35); x.fill(); x.stroke(); }   // Kinnbart unter dem Mund (Gesicht bleibt frei)
  x.fillStyle = "#1b1418"; for (const s of [-1, 1]) { x.beginPath(); x.ellipse(cx + s * r * 0.36, cy - r * 0.05, r * 0.09, r * 0.12, 0, 0, 7); x.fill(); }
  if (o.brille) { x.lineWidth = 6; for (const s of [-1, 1]) { x.beginPath(); x.arc(cx + s * r * 0.36, cy - r * 0.05, r * 0.24, 0, 7); x.stroke(); } x.beginPath(); x.moveTo(cx - r * 0.12, cy - r * 0.05); x.lineTo(cx + r * 0.12, cy - r * 0.05); x.stroke(); x.lineWidth = 9; }
  x.beginPath(); x.arc(cx, cy + r * 0.28, r * 0.32, 0.15 * Math.PI, 0.85 * Math.PI); x.stroke(); };
export const polaroid = (art, o = {}) => leinwand(512, 620, (x, w, h) => { x.fillStyle = "#f4efe2"; x.fillRect(0, 0, w, h); const X = 28, Y = 28, S = 456;
  x.save(); x.beginPath(); x.rect(X, Y, S, S); x.clip(); const gr = x.createLinearGradient(0, Y, 0, Y + S); gr.addColorStop(0, o.himmel ?? "#f0b86a"); gr.addColorStop(1, o.boden ?? "#7aa0b8"); x.fillStyle = gr; x.fillRect(X, Y, S, S);
  if (art === "kopf") kopfMalen(x, X + S / 2, Y + S * 0.42, S * 0.2, o);
  if (art === "gruppe") { [["#f0d0b0", "#e8c860", "seite", "#f1efe8"], ["#c89a70", "#2a1a12", "kurz", "#262a30"], ["#e8edf1", "#e8edf1", "keins", "#dfe8f2"], ["#f2d6bc", "#b8501e", "wild", "#3a6a4a"], ["#7a4e32", "#16161a", "kurz", "#5a6470"]].forEach(([haut, haare, frisur, hemd], i) => kopfMalen(x, X + 58 + i * 85, Y + S * 0.55 - (i === 2 ? 14 : 0), 34, { haut, haare, frisur, hemd, bart: i === 4, brille: i === 3 }));
    x.fillStyle = "#3a5a72"; x.fillRect(X, Y + S * 0.84, S, S * 0.16); }
  if (art === "schiff") { x.fillStyle = "#4a7892"; x.fillRect(X, Y + S * 0.62, S, S * 0.38); x.fillStyle = "#1d2630"; x.beginPath(); x.moveTo(X + 40, Y + S * 0.5); x.lineTo(X + S - 30, Y + S * 0.47); x.lineTo(X + S - 70, Y + S * 0.7); x.lineTo(X + 70, Y + S * 0.7); x.closePath(); x.fill(); x.fillStyle = "#d8d4c8"; x.fillRect(X + 90, Y + S * 0.36, 110, 52); x.fillStyle = "#5a3a24"; x.fillRect(X + 260, Y + S * 0.1, 10, S * 0.38);
    x.fillStyle = "#e8d6a0"; x.font = "900 30px Georgia, serif"; x.textAlign = "center"; x.fillText("THE GOOD COMPANY", X + S / 2, Y + S * 0.61); x.fillStyle = "#fff8e0"; x.save(); x.translate(X + S - 110, Y + 90); x.rotate(-0.12); x.fillRect(-80, -38, 160, 76); x.strokeStyle = "#1b1418"; x.lineWidth = 6; x.strokeRect(-80, -38, 160, 76); x.fillStyle = "#c0302a"; x.font = "900 44px Arial, sans-serif"; x.fillText("$48.000", 0, 15); x.restore(); }
  if (art === "anstossen") { for (let i = 0; i < 5; i++) { const a = -0.9 + i * 0.45, cx = X + S / 2 + Math.sin(a) * 150, cy = Y + S * 0.62 - Math.cos(a) * 120; x.save(); x.translate(cx, cy); x.rotate(a * 0.6); x.fillStyle = "rgba(230,240,255,0.7)"; x.strokeStyle = "#1b1418"; x.lineWidth = 6; x.beginPath(); x.moveTo(-26, -40); x.lineTo(26, -40); x.lineTo(16, 10); x.lineTo(-16, 10); x.closePath(); x.fill(); x.stroke(); x.fillStyle = "#7a1424"; x.fillRect(-20, -18, 40, 22); x.fillRect(-3, 10, 6, 46); x.restore(); } }
  x.restore(); x.strokeStyle = "rgba(0,0,0,0.25)"; x.lineWidth = 3; x.strokeRect(X, Y, S, S);
  if (o.text) { x.fillStyle = "#2a2a3a"; x.font = "italic 700 40px 'Comic Sans MS', 'Segoe Print', cursive"; x.textAlign = "center"; x.fillText(o.text, w / 2, h - 46); } });
