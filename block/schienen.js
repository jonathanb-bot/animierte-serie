// Canyon-Eisenbahn (28.12., stummes 60-s-Video „Die Lücke in der Schiene“): rote Felswände im Low-Poly-Stil, Sandboden, Kakteen,
// Gleis A mit Dehnungslücken (Lücken schließen sich bei Hitze), Gleis B lückenlos (glüht und verbiegt sich bei Hitze),
// Dampfzug-Baukasten mit offenen Wagenfenstern (2D-Fahrgäste sichtbar), Rauch, Holzbrücke über einer Schlucht, Riesen-Thermometer.
//   const C = canyonBahn();  C.pos(x, y, z) Weltpunkt · C.A / C.B Gleise (z = 0 / −30) · C.hitze(u 0…1) · C.zugA / C.zugB · C.bruecke
//   Gleis A: C.A.luecke(k) x-Lage der k-ten Lücke, C.A.P Abstand · Gleis B: C.B.knick(u) Ausbeulung 0…1 bei x = C.B.XK
import * as B from "./folge.js";
import * as S from "./bausteine.js";
const { V, Wt, THREE } = B;
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const zuf = (s) => () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
const rausch = (s0) => { const h = (x, y) => { const s = Math.sin(x * 127.1 + y * 311.7 + s0 * 17.3) * 43758.5453; return s - Math.floor(s); };
  const n = (x, y) => { const a = Math.floor(x), b = Math.floor(y); let u = x - a, v = y - b; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); return (h(a, b) * (1 - u) + h(a + 1, b) * u) * (1 - v) + (h(a, b + 1) * (1 - u) + h(a + 1, b + 1) * u) * v; };
  return (x, y, o = 3) => { let s = 0, a = 0.5, f = 1, t = 0; for (let i = 0; i < o; i++) { s += a * n(x * f, y * f); t += a; a *= 0.5; f *= 2; } return s / t; }; };
const std = (o) => new THREE.MeshStandardMaterial({ roughness: 0.85, ...o });
const box = (w, h, d, m) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.castShadow = b.receiveShadow = true; return b; };
const zyl = (r1, r2, h, m, s = 20) => { const z = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, s), m); z.castShadow = true; return z; };

// ---------- Fels (Tafelberg, Wand): Box mit vielen Segmenten, Seiten verbeult, waagerechte Gesteinsbänder ----------
const BAENDER = ["#b4482a", "#c8603a", "#a03c24", "#d27a44", "#b8522e", "#8e3420", "#c46a3c"].map(c => new THREE.Color(c));
export const fels = (w, h, d, saat = 1, { oben = "#c9764a" } = {}) => {
  const g = new THREE.BoxGeometry(w, h, d, Math.max(2, Math.round(w / 7)), Math.max(3, Math.round(h / 5)), Math.max(2, Math.round(d / 7))).translate(0, h / 2, 0), p = g.attributes.position, ra = rausch(saat);
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); if (y < 0.01) continue; const top = y > h - 0.01, k = top ? 0.35 : 1;
    const nx = Math.abs(x) > w / 2 - 0.01 ? Math.sign(x) : 0, nz = Math.abs(z) > d / 2 - 0.01 ? Math.sign(z) : 0, a = (ra(x * 0.09 + y * 0.05, z * 0.09 + y * 0.07) - 0.5) * 9 * k, sp = (ra(y * 0.3, x * 0.02 + z * 0.02 + 7) - 0.5) * 3;
    p.setXYZ(i, x + (nx || (ra(x, z) - 0.5) * 0.6) * (a + sp) * (nx ? 1 : 0.3), top ? y + (ra(x * 0.05, z * 0.05) - 0.5) * 3 : y, z + (nz || (ra(z, x) - 0.5) * 0.6) * (a + sp) * (nz ? 1 : 0.3)); }
  const m = g.toNonIndexed(); m.computeVertexNormals(); const q = m.attributes.position, nm = m.attributes.normal, c = new Float32Array(q.count * 3), C = new THREE.Color(), OB = new THREE.Color(oben);
  for (let i = 0; i < q.count; i += 3) { const y = (q.getY(i) + q.getY(i + 1) + q.getY(i + 2)) / 3, ny = nm.getY(i); const band = BAENDER[Math.abs(Math.floor(y / 3.4 + saat * 3 + Math.sin(y * 0.13) * 1.2)) % BAENDER.length];
    C.copy(band); if (ny > 0.75) C.copy(OB); if (y < 3) C.lerp(new THREE.Color("#7a3a24"), 0.35); for (let j = 0; j < 3; j++) C.toArray(c, (i + j) * 3); }
  m.setAttribute("color", new THREE.BufferAttribute(c, 3)); const mesh = new THREE.Mesh(m, std({ vertexColors: true, flatShading: true, roughness: 0.95 })); mesh.castShadow = mesh.receiveShadow = true; return mesh; };

// ---------- Kaktus, Stein ----------
const KAKTUS_M = std({ color: "#4a8a3a", flatShading: true }), STEIN_M = std({ color: "#9a5a3a", flatShading: true });
export const kaktus = (h = 6, saat = 1) => { const g = new THREE.Group(), r = zuf(saat * 99 + 3); const st = zyl(0.75, 0.85, h, KAKTUS_M, 8); st.position.y = h / 2; g.add(st); const kp = new THREE.Mesh(new THREE.SphereGeometry(0.75, 8, 6), KAKTUS_M); kp.position.y = h; g.add(kp);
  for (const s of [-1, 1]) { if (r() < 0.25) continue; const y = h * (0.35 + r() * 0.3), l = 1.2 + r(), hh = 1.6 + r() * 1.6; const a = zyl(0.5, 0.5, l, KAKTUS_M, 8); a.rotation.z = Math.PI / 2; a.position.set(s * (0.7 + l / 2), y, 0); g.add(a); const b = zyl(0.5, 0.5, hh, KAKTUS_M, 8); b.position.set(s * (0.7 + l), y + hh / 2, 0); g.add(b); const k = new THREE.Mesh(new THREE.SphereGeometry(0.5, 8, 6), KAKTUS_M); k.position.set(s * (0.7 + l), y + hh, 0); g.add(k); }
  return g; };
const stein = (s) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), STEIN_M); m.scale.set(s * 1.3, s * 0.7, s); m.castShadow = m.receiveShadow = true; return m; };

// ---------- Gleis: Schotterbett + Schwellen (instanced) + Schienen ----------
const SCHWELLE_M = std({ color: "#6a4a30", roughness: 0.95 }), BETT_M = std({ color: "#9a8a78", roughness: 1, flatShading: true }), STAHL = () => std({ color: "#8a8c94", metalness: 0.55, roughness: 0.38 });
export const SPUR = 2.3, SCHIENE_Y = 1.32;   // halbe Spurweite, Oberkante Schiene
const bett = (laenge, x0) => { const s = new THREE.Shape(); s.moveTo(-6.2, 0); s.lineTo(-4.4, 0.62); s.lineTo(4.4, 0.62); s.lineTo(6.2, 0); s.closePath(); const g = new THREE.ExtrudeGeometry(s, { depth: laenge, bevelEnabled: false, steps: 1 }); g.rotateY(Math.PI / 2); g.translate(x0, 0, 0); const m = new THREE.Mesh(g, BETT_M); m.receiveShadow = true; return m; };
// Gleis entlang x von x0 bis x1, quer bei z (lokal in g). Schwellen und Schienen über ein Versatz-Feld off(x) (Gleis B verbiegt sich)
const gleis = (g, z, x0, x1, { luecken = true, P = 12.7, L0 = 12.0 } = {}) => {
  const lang = x1 - x0, bt = bett(lang, x0); bt.position.z = z; g.add(bt);
  const ns = Math.floor(lang / 2.2), sw = new THREE.InstancedMesh(new THREE.BoxGeometry(1.0, 0.36, 7.6), SCHWELLE_M, ns); sw.castShadow = sw.receiveShadow = true; g.add(sw);
  const stahl = STAHL(), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), Sv = new THREE.Vector3(), Pv = new THREE.Vector3();
  const G = { z, x0, x1, P, L0, stahl, off: () => 0, luecken };
  const schwellen = () => { for (let i = 0; i < ns; i++) { const x = x0 + 1.1 + i * 2.2, o = G.off(x), d = (G.off(x + 0.5) - G.off(x - 0.5)); M.compose(Pv.set(x, 0.8, z + o), Q.setFromEuler(E.set(0, -Math.atan(d), 0)), Sv.set(1, 1, 1)); sw.setMatrixAt(i, M); } sw.instanceMatrix.needsUpdate = true; };
  if (luecken) {   // Gleis A: einzelne Schienenstücke, Abstand P, Länge L0 … P − 0,06 (Lücke schließt sich bei Hitze)
    const k0 = Math.floor(x0 / P), k1 = Math.ceil(x1 / P), n = (k1 - k0 + 1) * 2, rs = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 0.42, 0.34), stahl, n); rs.castShadow = true; g.add(rs);
    G.laenge = L0; G.luecke = (k) => (k + 0.5) * P; G.breite = () => P - G.laenge;
    G.setzen = (hitze = 0) => { G.laenge = L0 + (P - L0 - 0.05) * kl(hitze); let i = 0; for (let k = k0; k <= k1; k++) for (const s of [-1, 1]) { M.compose(Pv.set(k * P, SCHIENE_Y - 0.21, z + s * SPUR), Q.identity(), Sv.set(G.laenge, 1, 1)); rs.setMatrixAt(i++, M); } rs.instanceMatrix.needsUpdate = true; schwellen(); };
  } else {         // Gleis B: durchgehende Schiene aus kurzen Stücken, folgt off(x)
    const st = 0.8, n = Math.ceil(lang / st), rs = new THREE.InstancedMesh(new THREE.BoxGeometry(st + 0.04, 0.42, 0.34), stahl, n * 2); rs.castShadow = true; g.add(rs);
    G.setzen = () => { let i = 0; for (let j = 0; j < n; j++) { const x = x0 + (j + 0.5) * st, o = G.off(x), d = (G.off(x + 0.4) - G.off(x - 0.4)) / 0.8, a = -Math.atan(d); for (const s of [-1, 1]) { M.compose(Pv.set(x - Math.sin(a) * s * SPUR * 0, SCHIENE_Y - 0.21, z + o + s * SPUR * Math.cos(a)), Q.setFromEuler(E.set(0, a, 0)), Sv.set(Math.sqrt(1 + d * d), 1, 1)); rs.setMatrixAt(i++, M); } } rs.instanceMatrix.needsUpdate = true; schwellen(); };
  }
  G.setzen(0); return G; };

// ---------- Dampfzug ----------
// zug({ kessel, akzent, wagen, name }) → Gruppe, Front = +x, Schienenoberkante = y 0. userData.plaetze: Stehplätze der Fahrgäste (lokal),
// userData.wagen[i] (Gruppen, für Holpern), userData.rauch(t, staerke), userData.raeder(weg)
const SCHILD = (text, bg, fg, w = 1024, h = 160) => { const c = document.createElement("canvas"); c.width = w; c.height = h; const x = c.getContext("2d"); x.fillStyle = bg; x.fillRect(0, 0, w, h); x.strokeStyle = fg; x.lineWidth = 10; x.strokeRect(12, 12, w - 24, h - 24); x.fillStyle = fg; x.textAlign = "center"; x.textBaseline = "middle"; x.font = S.FONT(h * 0.56); x.fillText(text, w / 2, h * 0.54, w * 0.9); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
export const zug = ({ kessel = "#2a2a32", akzent = "#c8283a", wagen = "#2a7a5a", dach = "#3a2a22", gold = "#e8b830", name = "WÜSTEN-BAHN", anzahl = 2 } = {}) => {
  const g = new THREE.Group(), K = std({ color: kessel, metalness: 0.35, roughness: 0.45 }), A = std({ color: akzent, roughness: 0.55 }), Wm = std({ color: wagen, roughness: 0.6 }), D = std({ color: dach, roughness: 0.8 }), Gd = std({ color: gold, metalness: 0.6, roughness: 0.35 }), Sch = std({ color: "#1a1a20", roughness: 0.6 }), RAD = std({ color: akzent, roughness: 0.5, metalness: 0.2 });
  const raeder = [];
  const rad = (p, x, r, z) => { const w = new THREE.Group(); const sch = zyl(r, r, 0.5, RAD, 24); sch.rotation.x = Math.PI / 2; w.add(sch); const nabe = zyl(r * 0.28, r * 0.28, 0.62, Gd, 12); nabe.rotation.x = Math.PI / 2; w.add(nabe); for (let k = 0; k < 4; k++) { const sp = box(r * 1.8, 0.16, 0.56, Sch); sp.rotation.z = k * Math.PI / 4; w.add(sp); } w.position.set(x, r, z); p.add(w); raeder.push([w, r]); };
  // Lok (x −9 … 16)
  const lok = new THREE.Group(); g.add(lok);
  const rahmen = box(24, 1.0, 5.4, Sch); rahmen.position.set(3, 3.6, 0); lok.add(rahmen);
  for (const s of [-1, 1]) { for (const [x, r] of [[-5.5, 1.9], [0.5, 2.2], [5.6, 2.2], [11.4, 1.5]]) rad(lok, x, r, s * 2.55); const st = box(11, 0.32, 0.22, Gd); st.position.set(3, 2.2, s * 2.9); lok.add(st); }
  const ks = zyl(2.9, 2.9, 14, K, 28); ks.rotation.z = Math.PI / 2; ks.position.set(5, 7.0, 0); lok.add(ks);
  for (const x of [0, 4.5, 9]) { const r = zyl(2.97, 2.97, 0.36, Gd, 28); r.rotation.z = Math.PI / 2; r.position.set(x, 7.0, 0); lok.add(r); }
  const rk = zyl(3.05, 3.05, 1.6, Sch, 28); rk.rotation.z = Math.PI / 2; rk.position.set(12.6, 7.0, 0); lok.add(rk);
  const tuer = zyl(2.2, 2.2, 0.3, K, 24); tuer.rotation.z = Math.PI / 2; tuer.position.set(13.5, 7.0, 0); lok.add(tuer);
  const kam = new THREE.Mesh(new THREE.CylinderGeometry(1.7, 0.85, 3.6, 18, 1, true), Sch); kam.material.side = THREE.DoubleSide; kam.position.set(11.6, 11.4, 0); lok.add(kam); const kr = zyl(1.85, 1.85, 0.5, A, 18); kr.position.set(11.6, 13.2, 0); lok.add(kr);
  const dom = new THREE.Mesh(new THREE.SphereGeometry(1.3, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), Gd); dom.position.set(5.5, 9.7, 0); lok.add(dom); const ds = zyl(1.3, 1.3, 0.8, Gd); ds.position.set(5.5, 9.4, 0); lok.add(ds);
  const lampe = box(1.2, 1.3, 1.3, Gd); lampe.position.set(13.4, 10.6, 0); lok.add(lampe); const glas = new THREE.Mesh(new THREE.CircleGeometry(0.45, 16), new THREE.MeshBasicMaterial({ color: "#fff2b8" })); glas.rotation.y = Math.PI / 2; glas.position.set(14.02, 10.6, 0); lok.add(glas);
  { const s = new THREE.Shape(); s.moveTo(0, 0); s.lineTo(3.4, 0); s.lineTo(0, 3.2); s.closePath(); const r = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: 5.2, bevelEnabled: false }).translate(0, 0, -2.6), A); r.position.set(13.6, 0.3, 0); r.castShadow = true; lok.add(r); }
  const fh = new THREE.Group(); fh.position.set(-5.2, 4.1, 0); lok.add(fh);   // Führerhaus
  const fb = box(7.4, 3.4, 7.2, A); fb.position.y = 1.7; fh.add(fb); for (const s of [-1, 1]) { const w = box(7.4, 5.6, 0.4, A); w.position.set(0, 6.2, s * 3.4); fh.add(w); const f = box(3.0, 2.6, 0.5, new THREE.MeshStandardMaterial({ color: "#1c2430", roughness: 0.25 })); f.position.set(0.6, 6.6, s * 3.42); fh.add(f); } const rw = box(0.4, 5.6, 7.2, A); rw.position.set(-3.5, 6.2, 0); fh.add(rw); const vw = box(0.4, 5.6, 7.2, A); vw.position.set(3.5, 6.2, 0); fh.add(vw);
  const fd = box(9, 0.6, 8.6, D); fd.position.set(-0.2, 9.3, 0); fh.add(fd);
  const lokSchild = new THREE.Mesh(new THREE.PlaneGeometry(6.8, 1.06), new THREE.MeshStandardMaterial({ map: SCHILD(name, akzent, gold), roughness: 0.6 })); for (const s of [-1, 1]) { const p = lokSchild.clone(); p.position.set(0, 2.0, s * 3.62); p.rotation.y = s > 0 ? 0 : Math.PI; fh.add(p); }
  // Wagen
  const wagenL = [], plaetze = []; const WS = new THREE.MeshStandardMaterial({ map: SCHILD(name, wagen, gold), roughness: 0.6 });
  for (let i = 0; i < anzahl; i++) { const w = new THREE.Group(), cx = -21.5 - i * 24; w.position.x = cx; g.add(w); wagenL.push(w);
    const bo = box(22, 0.8, 7.6, Sch); bo.position.y = 3.6; w.add(bo);
    for (const s of [-1, 1]) { const u = box(22, 2.8, 0.36, Wm); u.position.set(0, 5.4, s * 3.62); w.add(u); const sl = new THREE.Mesh(new THREE.PlaneGeometry(12, 1.6), WS); sl.position.set(0, 5.4, s * 3.82); sl.rotation.y = s > 0 ? 0 : Math.PI; w.add(sl);
      const ob = box(22, 0.7, 0.36, Wm); ob.position.set(0, 10.75, s * 3.62); w.add(ob); for (let k = 0; k <= 6; k++) { const p = box(0.55, 4.0, 0.42, Wm); p.position.set(-10.7 + k * 3.567, 8.8, s * 3.62); w.add(p); }
      const zr = box(22.1, 0.24, 0.5, Gd); zr.position.set(0, 6.9, s * 3.66); w.add(zr);
      for (const x of [-7.4, 7.4]) for (const dx of [-1.5, 1.5]) rad(w, x + dx, 1.2, s * 2.55); }
    for (const s of [-1, 1]) { const st = box(0.36, 7.2, 7.6, Wm); st.position.set(s * 10.9, 7.4, 0); w.add(st); }
    const da = box(23.2, 0.7, 8.6, D); da.position.y = 11.4; w.add(da); const da2 = box(18, 0.5, 5.4, D); da2.position.y = 11.95; w.add(da2);
    const bank = box(20, 0.9, 6.4, std({ color: "#7a4a2a" })); bank.position.y = 4.4; w.add(bank);
    for (const dx of [-7.4, -2.6, 2.4, 7.2]) plaetze.push({ wagen: i, p: V(cx + dx, 5.0, (plaetze.length % 2 ? -0.6 : 0.6)) }); }
  // Rauch: Puffs ziehen nach hinten oben
  const nR = 22, rauch = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshStandardMaterial({ color: "#f4f2ee", roughness: 1, transparent: true, opacity: 0.88, depthWrite: false }), nR); rauch.frustumCulled = false; g.add(rauch);
  const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), Sv = new THREE.Vector3(), Pv = new THREE.Vector3(), NUL = new THREE.Matrix4().makeScale(0, 0, 0);
  g.userData = { lok, wagen: wagenL, plaetze, laenge: 16 + 9 + anzahl * 24,
    raeder: (weg) => raeder.forEach(([w, r]) => { w.rotation.z = -weg / r; }),
    rauch: (t, st = 1, zieh = 1) => { for (let i = 0; i < nR; i++) { const a = ((t * 0.9 + i / nR) % 1 + 1) % 1, s = (0.9 + a * 3.2) * st; if (st <= 0) { rauch.setMatrixAt(i, NUL); continue; } M.compose(Pv.set(11.6 - a * 16 * zieh + Math.sin(i * 3.1) * 0.8 * a, 13.4 + a * 9 + Math.sin(i * 1.7) * 0.6, Math.cos(i * 2.3) * 1.4 * a), Q.setFromEuler(E.set(i, i * 2 + t, 0)), Sv.set(s, s * 0.85, s)); rauch.setMatrixAt(i, M); } rauch.instanceMatrix.needsUpdate = true; } };
  g.traverse(o => { if (o.isMesh && o !== rauch) o.castShadow = true; });
  return g; };

// ---------- Holzbrücke (Bock-Brücke) über die Schlucht: von x −l/2 bis l/2, Oberkante y = h ----------
export const bruecke = (l = 64, h = 40) => { const g = new THREE.Group(), H = std({ color: "#7a5434", roughness: 0.9 }), H2 = std({ color: "#5e3e24", roughness: 0.9 });
  for (let x = -l / 2; x <= l / 2 + 0.01; x += 8) { for (const s of [-1, 1]) { const p = box(0.9, h, 0.9, H); p.position.set(x, h / 2, s * (3.4 + 0.0)); p.rotation.x = s * 0.06; g.add(p); }
    for (let y = 6; y < h; y += 8) { const q = box(0.5, 0.5, 9, H2); q.position.set(x, y, 0); g.add(q); } }
  for (let x = -l / 2; x < l / 2 - 0.01; x += 8) for (let y = 0; y < h - 1; y += 8) for (const s of [-1, 1]) { const d = box(0.4, Math.hypot(8, 8), 0.4, H2); d.position.set(x + 4, y + 4, s * 3.6); d.rotation.z = Math.PI / 4 * (((x + y) / 8) % 2 ? 1 : -1); g.add(d); }
  const deck = box(l + 2, 1.0, 9, H2); deck.position.y = h - 0.5; g.add(deck); return g; };

// ---------- Riesen-Thermometer auf Pfosten (Säule 0…1) ----------
export const thermometer = () => { const g = new THREE.Group(); const brett = box(3.6, 12, 0.5, std({ color: "#f4efe4" })); brett.position.y = 9; g.add(brett); const rand = box(3.9, 12.3, 0.4, std({ color: "#c8283a" })); rand.position.set(0, 9, -0.1); g.add(rand);
  const pf = box(0.6, 4, 0.6, std({ color: "#6a4a30" })); pf.position.y = 2; g.add(pf);
  const glas = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 9.4, 20), new THREE.MeshStandardMaterial({ color: "#dff2ff", roughness: 0.15, transparent: true, opacity: 0.45 })); glas.position.set(0, 9.9, 0.55); g.add(glas);
  const kugel = new THREE.Mesh(new THREE.SphereGeometry(1.05, 20, 14), std({ color: "#e8282a", roughness: 0.4 })); kugel.position.set(0, 4.4, 0.55); g.add(kugel);
  const saeule = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 1, 16).translate(0, 0.5, 0), std({ color: "#e8282a", roughness: 0.4 })); saeule.position.set(0, 5.2, 0.55); g.add(saeule);
  const sk = document.createElement("canvas"); sk.width = 256; sk.height = 768; const x = sk.getContext("2d"); x.fillStyle = "#2a2028"; x.font = S.FONT(38); x.textAlign = "right"; x.textBaseline = "middle"; for (let k = 0; k <= 5; k++) { const y = 700 - k * 125; x.fillRect(150, y - 3, 50, 6); x.fillText(`${k * 10}°`, 140, y); }
  const st = new THREE.CanvasTexture(sk); st.colorSpace = THREE.SRGBColorSpace; const skala = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 9.0), new THREE.MeshBasicMaterial({ map: st, transparent: true })); skala.position.set(-0.95, 9.4, 0.27); g.add(skala);
  g.userData.setze = (u) => { saeule.scale.y = 0.2 + 8.6 * kl(u); }; g.userData.setze(0.4); g.traverse(o => { if (o.isMesh) o.castShadow = true; }); return g; };

// ---------- Die ganze Kulisse ----------
export const canyonBahn = (px = -9000, pz = 9000) => {
  const g = new THREE.Group(); g.position.set(px, 0, pz); Wt.scene.add(g); const pos = (x, y, z) => V(px + x, y, pz + z), r = zuf(17), ra = rausch(5);
  // Boden: Sand mit Flecken, nahe den Gleisen flach
  const hoehe = (x, z) => { const fern = kl((Math.abs(z + 15) - 55) / 60); return (ra(x * 0.02, z * 0.02) - 0.5) * 5 * fern + fern * 2; };
  const bg = new THREE.PlaneGeometry(1600, 1600, 160, 160).rotateX(-Math.PI / 2), bp = bg.attributes.position, bc = new Float32Array(bp.count * 3), C = new THREE.Color(), S1 = new THREE.Color("#d9a46a"), S2 = new THREE.Color("#c4844e"), S3 = new THREE.Color("#e6bc84");
  for (let i = 0; i < bp.count; i++) { const x = bp.getX(i), z = bp.getZ(i); bp.setY(i, hoehe(x, z)); C.copy(S1).lerp(S2, kl(ra(x * 0.03 + 3, z * 0.03) * 2 - 0.6)).lerp(S3, 0.6 * kl(ra(x * 0.08, z * 0.08 + 9) * 3 - 1.8)); C.toArray(bc, i * 3); }
  bg.setAttribute("color", new THREE.BufferAttribute(bc, 3)); bg.computeVertexNormals(); const boden = new THREE.Mesh(bg, std({ vertexColors: true, roughness: 1 })); boden.receiveShadow = true; g.add(boden);
  // Felswände: hinten (z −120 …) und vorn (z +95 …), weit hinten hohe Tafelberge
  const felsen = [];
  const setzeFels = (x, z, w, h, d, ry, s) => { const f = fels(w, h, d, s); f.position.set(x, -1, z); f.rotation.y = ry; g.add(f); felsen.push(f); return f; };
  for (let x = -420; x < 420; x += 46 + r() * 30) setzeFels(x, -128 - r() * 40, 44 + r() * 40, 30 + r() * 40, 30 + r() * 20, (r() - 0.5) * 0.5, x * 0.1);
  for (let x = -420; x < 420; x += 50 + r() * 30) setzeFels(x, 104 + r() * 40, 44 + r() * 40, 24 + r() * 30, 30 + r() * 20, (r() - 0.5) * 0.5, x * 0.13 + 50);
  for (let x = -700; x < 700; x += 110 + r() * 80) setzeFels(x, -330 - r() * 120, 90 + r() * 60, 70 + r() * 70, 60, (r() - 0.5) * 0.4, x * 0.07 + 9);
  for (let x = -700; x < 700; x += 120 + r() * 80) setzeFels(x, 330 + r() * 120, 90 + r() * 60, 60 + r() * 60, 60, (r() - 0.5) * 0.4, x * 0.05 + 21);
  // Kakteen und Steine (nicht auf den Gleisen: |z| > 9 und |z + 30| > 9)
  const frei = (x, z) => Math.abs(z) > 10 && Math.abs(z + 30) > 10 && !(Math.abs(z + 15) < 6);
  for (let i = 0; i < 70; i++) { const x = (r() - 0.5) * 520, z = -95 + r() * 185; if (!frei(x, z)) continue; const k = kaktus(4 + r() * 4, i); k.position.set(x, hoehe(x, z), z); k.rotation.y = r() * 6; g.add(k); }
  for (let i = 0; i < 90; i++) { const x = (r() - 0.5) * 560, z = -100 + r() * 195; if (!frei(x, z)) continue; const s = stein(0.6 + r() * 1.8); s.position.set(x, hoehe(x, z) + 0.2, z); s.rotation.y = r() * 6; g.add(s); }
  // Gleise
  const A = gleis(g, 0, -260, 260, { luecken: true }), Bg = gleis(g, -30, -260, 260, { luecken: false }); Bg.XK = 46;
  Bg.knick = (u) => { const a = 5.2 * kl(u); Bg.off = (x) => { const s = (x - Bg.XK) / 7.5; return a * Math.exp(-s * s) - 0.45 * a * (Math.exp(-(((x - Bg.XK - 13) / 5.5) ** 2)) + Math.exp(-(((x - Bg.XK + 13) / 5.5) ** 2))); }; Bg.setzen(); };
  const STAHL_K = new THREE.Color("#8a8c94"), GLUT = new THREE.Color("#ff5a1a"), GLUT2 = new THREE.Color("#ffb03a");
  const hitze = (u, uB = u) => { A.setzen(u); for (const [G, q] of [[A, 0], [Bg, uB]]) { G.stahl.color.copy(STAHL_K).lerp(GLUT, kl(q * 1.2)); G.stahl.emissive.copy(GLUT2).multiplyScalar(0.55 * kl(q * 1.3 - 0.3)); } };
  // Holzschild der Konkurrenz (Pfosten, Brett mit Schrift)
  const schild = (zeilen, bg = "#3a1a5a", fg = "#ffd23a", w = 9, h = 4.6) => { const s = new THREE.Group(); const c = document.createElement("canvas"); c.width = 1024; c.height = Math.round(1024 * h / w); const x = c.getContext("2d"); x.fillStyle = bg; x.fillRect(0, 0, c.width, c.height); x.strokeStyle = fg; x.lineWidth = 16; x.strokeRect(20, 20, c.width - 40, c.height - 40); x.fillStyle = fg; x.textAlign = "center"; x.textBaseline = "middle"; zeilen.forEach((z, i) => { const fs = c.height * (zeilen.length > 2 ? 0.2 : 0.28); x.font = S.FONT(fs); x.fillText(z, c.width / 2, c.height * (zeilen.length > 2 ? 0.27 + i * 0.25 : 0.33 + i * 0.36), c.width * 0.88); });
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.3), [std({ color: "#5a3a22" }), std({ color: "#5a3a22" }), std({ color: "#5a3a22" }), std({ color: "#5a3a22" }), std({ map: t, roughness: 0.7 }), std({ color: "#5a3a22" })]); b.position.y = 4.6 + h / 2; b.castShadow = true; s.add(b);
    for (const xx of [-w * 0.36, w * 0.36]) { const p = box(0.5, 5.2 + h / 2, 0.5, std({ color: "#5a3a22" })); p.position.set(xx, (5.2 + h / 2) / 2, -0.3); s.add(p); } return s; };
  // Schlucht mit Brücke (eigener Ort, x + 3000): zwei Felsklötze, Boden mit Fluss, Gleis auf 40 m
  const SX = 3000, SH = 40, sch = new THREE.Group(); sch.position.set(SX, 0, 0); g.add(sch); const spos = (x, y, z) => V(px + SX + x, y, pz + z);
  for (const s of [-1, 1]) { const f = fels(170, SH - 2.5, 220, s > 0 ? 4 : 8, { oben: "#c9764a" }); f.position.set(s * (32 + 85), -1, 0); sch.add(f); }
  for (let x = -600; x < 600; x += 120 + r() * 60) { const f = fels(100 + r() * 60, 80 + r() * 70, 60, x * 0.03); f.position.set(x, -1, -260 - r() * 80); sch.add(f); }
  for (let x = -600; x < 600; x += 140 + r() * 60) { const f = fels(100 + r() * 60, 60 + r() * 50, 60, x * 0.04 + 3); f.position.set(x, -1, 240 + r() * 80); sch.add(f); }
  const sb = new THREE.PlaneGeometry(1400, 1400, 70, 70).rotateX(-Math.PI / 2), sc = new Float32Array(sb.attributes.position.count * 3); for (let i = 0; i < sb.attributes.position.count; i++) { const x = sb.attributes.position.getX(i), z = sb.attributes.position.getZ(i); C.copy(S2).lerp(S1, kl(ra(x * 0.03, z * 0.03 + 4) * 2 - 0.5)).toArray(sc, i * 3); } sb.setAttribute("color", new THREE.BufferAttribute(sc, 3)); const sboden = new THREE.Mesh(sb, std({ vertexColors: true, roughness: 1 })); sboden.receiveShadow = true; sch.add(sboden);
  for (const s of [-1, 1]) { const d = box(170, 5, 16, std({ color: "#b88a5a", roughness: 1, flatShading: true })); d.position.set(s * (31 + 85), SH - 2.5, 0); sch.add(d); }
  const fluss = new THREE.Mesh(new THREE.PlaneGeometry(26, 600), std({ color: "#3a8aa8", roughness: 0.25, metalness: 0.1 })); fluss.rotation.x = -Math.PI / 2; fluss.position.y = 0.15; sch.add(fluss);
  const brk = bruecke(64, SH); sch.add(brk);
  const oberGleis = new THREE.Group(); oberGleis.position.y = SH; sch.add(oberGleis); const AS = gleis(oberGleis, 0, -200, 200, { luecken: true });
  return { g, pos, hoehe, A, B: Bg, hitze, felsen, schild, schlucht: { g: sch, pos: spos, H: SH, gleis: AS }, thermometer };
};
