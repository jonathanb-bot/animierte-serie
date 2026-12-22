// Geisterarmee 1944/45 (22.12., Folge 21 „Die Geisterarmee“, Geschichte #51 – Täuschung statt Kampf, keine Gewalt im Bild).
// Maßstab wie die Figuren: erwachsene Figur ≈ 5,9 hoch (≈ 1,80 m) → 1 Einheit ≈ 0,31 m.
//   panzer({ gummi, farbe })  M4-Sherman-artiger Panzer (≈ 17 × 8 × 8,4 ≈ 5,3 × 2,5 × 2,6 m), vorne = +z, weißer Stern an Seiten und Turm.
//                             gummi: true → Attrappe: weichere Kanten, leicht glänzend, Nähte; userData.wackel(t, stärke) lässt sie wabbeln,
//                             userData.luft(q) bläst sie auf (0 = platt am Boden, 1 = voll). userData.L/B/H Maße.
//   lautsprecherLaster()      US-Lastwagen (olivgrün) mit 2 × 3 großen Trichter-Lautsprechern auf der Ladefläche, Schall nach +x.
//                             userData.trichter = Weltpunkte-Lieferant (Array lokaler Positionen der Trichter-Öffnungen).
//   pumpe(), zelt(), funkgeraet(), heuballen(), schlauchboot()
//   NORMANDIE  Außenset bei (−2700, 0, 700): Wiese 124 × 100 (x −62…62, z −50…50) mit Bocage-Hecken ringsum (Lücke/Tor im Westen bei z 26…38),
//              Feldweg außen bei x ≈ −72 entlang z, Bauernhof (Steinhaus, Scheune) bei x −102, Wald im Norden (z < −70) und Osten (x > 80),
//              Lager der Geisterarmee (Zelte, Lautsprecher-Laster, Funkgerät, Pumpe) im Südosten (x 20…55, z 26…46).
//              NORMANDIE.pos(x, y, z) → Welt. NORMANDIE.ATTRAPPEN: 50 Gummipanzer: 4 Reihen à 12 (x −53…55, z −46…21) + 2 bei (−30/−18, 30) – NORMANDIE.zeige(n) zeigt die ersten n.
//              NORMANDIE.EINZEL: der eine Gummipanzer an der Hecke (für die Hebe-Szene), NORMANDIE.LASTER, NORMANDIE.PUMPE.
//   RHEIN      Außenset bei (−2500, 0, −300): Fluss entlang x (Wasser z −30…30), Westufer = +z mit 36 Attrappen, Lastern und Pontonteilen
//              (x −60…60, z 40…80), Gegenufer (−z) mit Pappeln. RHEIN.BOOTE: 6 Sturmboote weiter flussab (x 300…340) für „ganz woanders“.
import { THREE, RoundedBoxGeometry, scene } from "./welt.js";
import * as O from "./objekte.js";
import { gras } from "./look.js";
import { mergeGeometries } from "three/addons/utils/BufferGeometryUtils.js";
const mat = (c, r = 0.8, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
const bx = (w, h, d, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
const rb = (w, h, d, r, m) => new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2, h / 2, d / 2)), m);
const zyl = (r0, r1, h, m, s = 20) => new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, s), m);
const an = (g, o, x = 0, y = 0, z = 0) => { o.position.set(x, y, z); g.add(o); return o; };
const zufall = (s = 1) => () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
const canvasTex = (w, h, fn, rep = null) => { const c = document.createElement("canvas"); c.width = w; c.height = h; fn(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t; };
const fleckTex = (grund, flecken, rep, saat, n = 110) => canvasTex(256, 256, (x, w, h) => { const r = zufall(saat); x.fillStyle = grund; x.fillRect(0, 0, w, h);
  for (let i = 0; i < n; i++) { x.fillStyle = flecken[i % flecken.length]; x.globalAlpha = 0.18 + r() * 0.25; x.beginPath(); x.ellipse(r() * w, r() * h, 5 + r() * 16, 3 + r() * 9, r() * 3, 0, 7); x.fill(); } x.globalAlpha = 1; }, rep);

// ---------- Stern (US-Kennzeichen) ----------
const sternGeo = (r) => { const s = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.4 : r; const x = Math.cos(a) * rr, y = Math.sin(a) * rr; i ? s.lineTo(x, y) : s.moveTo(x, y); } s.closePath(); return new THREE.ShapeGeometry(s); };
const WEISS = new THREE.MeshStandardMaterial({ color: "#f2f0e6", roughness: 0.6, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 });

// ---------- Panzer ----------
// Geometrien einmal bauen (geteilt von allen 50 Attrappen)
const GEO = {};
const geo = (key, fn) => GEO[key] ?? (GEO[key] = fn());
export const panzer = ({ gummi = false, farbe = "#5c6440" } = {}) => {
  const g = new THREE.Group(), r = gummi ? 1.6 : 1; // Kantenradius-Faktor
  const lack = gummi ? new THREE.MeshPhysicalMaterial({ color: farbe, roughness: 0.55, clearcoat: 0.15, clearcoatRoughness: 0.6 }) : mat(farbe, 0.78, 0.1);
  const dunkel = gummi ? new THREE.MeshPhysicalMaterial({ color: "#2e302a", roughness: 0.5, clearcoat: 0.2 }) : mat("#2a2b27", 0.85, 0.2);
  const rad = gummi ? new THREE.MeshPhysicalMaterial({ color: "#3a3c36", roughness: 0.5, clearcoat: 0.2 }) : mat("#3e3f3a", 0.7, 0.35);
  const k = gummi ? "g" : "e";
  // Ketten (links/rechts), Laufrollen außen, Antriebsrad vorne
  for (const s of [-1, 1]) {
    an(g, new THREE.Mesh(geo("kette" + k, () => new RoundedBoxGeometry(1.9, 2.9, 17, 3, 0.9 * r)), dunkel), s * 3.1, 1.45, 0);
    for (let i = 0; i < 6; i++) { const w = an(g, new THREE.Mesh(geo("rolle", () => new THREE.CylinderGeometry(0.85, 0.85, 0.5, 18).rotateZ(Math.PI / 2)), rad), s * 4.1, 1.05, -5.6 + i * 2.1); }
    an(g, new THREE.Mesh(geo("antrieb", () => new THREE.CylinderGeometry(1.05, 1.05, 0.5, 14).rotateZ(Math.PI / 2)), rad), s * 4.1, 1.9, 7.4);
    an(g, new THREE.Mesh(geo("schuerze" + k, () => new RoundedBoxGeometry(0.35, 0.7, 15.6, 2, 0.17)), lack), s * 4.15, 2.75, 0);
  }
  // Wanne unten + Aufbau (breiter, über den Ketten) + schräge Bugplatte
  an(g, new THREE.Mesh(geo("wanne" + k, () => new RoundedBoxGeometry(4.6, 1.8, 15.8, 3, 0.3 * r)), lack), 0, 2.0, 0);
  an(g, new THREE.Mesh(geo("aufbau" + k, () => new RoundedBoxGeometry(8.1, 2.0, 11.2, 3, 0.45 * r)), lack), 0, 3.85, -1.6);
  const bug = an(g, new THREE.Mesh(geo("bug" + k, () => new RoundedBoxGeometry(8.1, 0.7, 5.0, 3, 0.3 * r)), lack), 0, 3.6, 5.6); bug.rotation.x = 0.62;
  an(g, new THREE.Mesh(geo("heck" + k, () => new RoundedBoxGeometry(7.6, 1.4, 1.2, 3, 0.4 * r)), lack), 0, 3.2, -7.4);
  // Turm (runde Wanne), Blende, Rohr, Luke
  const turm = an(g, new THREE.Mesh(geo("turm" + k, () => { const t = new THREE.CylinderGeometry(2.55, 3.0, 2.3, 28); return t; }), lack), 0, 6.0, -1.4);
  const deckel = an(g, new THREE.Mesh(geo("deckel" + k, () => new THREE.SphereGeometry(2.55, 28, 10, 0, Math.PI * 2, 0, 0.55)), lack), 0, 6.3, -1.4); deckel.scale.y = 0.75;
  an(g, new THREE.Mesh(geo("blende" + k, () => new RoundedBoxGeometry(3.0, 1.5, 1.1, 2, 0.3 * r)), lack), 0, 6.0, 1.75);
  const rohr = an(g, new THREE.Mesh(geo("rohr" + k, () => new THREE.CylinderGeometry(0.26, 0.3, 7.2, 14).rotateX(Math.PI / 2)), lack), 0, 6.05, 5.6);
  an(g, new THREE.Mesh(geo("muendung", () => new THREE.CylinderGeometry(0.36, 0.36, 0.5, 14).rotateX(Math.PI / 2)), dunkel), 0, 6.05, 9.2);
  an(g, new THREE.Mesh(geo("luke", () => new THREE.CylinderGeometry(0.75, 0.8, 0.35, 16)), dunkel), 0.9, 7.55, -2.1);
  // Sterne: Aufbauseiten, Turmseiten, Turmdach
  const st = geo("stern", () => sternGeo(1.0));
  for (const s of [-1, 1]) { const a = an(g, new THREE.Mesh(st, WEISS), s * 4.08, 3.9, -1.6); a.rotation.y = s * Math.PI / 2;
    const b = an(g, new THREE.Mesh(st, WEISS), s * 2.83, 6.0, -1.4); b.rotation.y = s * Math.PI / 2; b.scale.setScalar(0.85); }
  // Gummi: Nähte (dunkle Linien) und Ventil
  if (gummi) { const naht = mat("#3e4430", 0.6);
    for (const s of [-1, 1]) an(g, new THREE.Mesh(geo("naht", () => new THREE.BoxGeometry(0.06, 0.06, 11.0)), naht), s * 4.08, 4.86, -1.6);
    an(g, new THREE.Mesh(geo("nahtT", () => new THREE.TorusGeometry(2.62, 0.04, 6, 40).rotateX(Math.PI / 2)), naht), 0, 6.55, -1.4);
    an(g, zyl(0.12, 0.12, 0.5, mat("#1e1e1e", 0.5)), -2.6, 5.0, -6.8); }
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  g.userData = { L: 17, B: 8.4, H: 8.4, turm, rohr, gummi };
  g.userData.wackel = (t, s = 1) => { const w = Math.sin(t * 13) * 0.035 * s; g.scale.set(1 + w, 1 - w * 1.4, 1 + w * 0.5); };
  g.userData.luft = (q) => { const k = Math.max(0, Math.min(1, q)); const e = k * k * (3 - 2 * k); g.scale.set(1 + 0.25 * (1 - e), 0.06 + 0.94 * e, 1 + 0.08 * (1 - e)); };
  return g; };

// ---------- Lastwagen mit Lautsprechern ----------
export const lautsprecherLaster = ({ farbe = "#5a6240" } = {}) => {
  const g = new THREE.Group(), lack = mat(farbe, 0.75, 0.1), dunkel = mat("#222320", 0.8), metall = mat("#8a8c86", 0.4, 0.6);
  // Fahrerhaus vorne (+z), Motorhaube, Kühler, Scheinwerfer
  an(g, rb(6.6, 4.2, 4.4, 0.4, lack), 0, 4.2, 6.2); an(g, rb(6.0, 2.8, 4.6, 0.5, lack), 0, 3.4, 10.4);
  an(g, bx(4.4, 2.2, 0.2, dunkel), 0, 3.4, 12.75); for (const s of [-1, 1]) an(g, zyl(0.45, 0.45, 0.3, new THREE.MeshBasicMaterial({ color: "#e8e4c8" }), 14), s * 2.4, 4.0, 12.8).rotation.x = Math.PI / 2;
  an(g, bx(5.6, 1.7, 0.15, new THREE.MeshPhysicalMaterial({ color: "#2a3438", roughness: 0.1, metalness: 0.2 })), 0, 5.2, 8.45);
  // Rahmen + Ladefläche mit Bordwänden
  an(g, bx(4.0, 0.7, 20, dunkel), 0, 1.9, 1.5); an(g, rb(7.2, 0.6, 11.5, 0.15, lack), 0, 2.6, -2.2);
  for (const s of [-1, 1]) an(g, bx(0.3, 1.4, 11.5, lack), s * 3.45, 3.6, -2.2); an(g, bx(7.2, 1.4, 0.3, lack), 0, 3.6, -7.8);
  // Räder (3 Achsen)
  for (const z of [10.2, -1.0, -5.0]) for (const s of [-1, 1]) an(g, zyl(1.45, 1.45, 1.0, dunkel, 20), s * 3.3, 1.45, z).rotation.z = Math.PI / 2;
  // Gestell mit 2 × 3 Trichtern, nach +x
  an(g, bx(0.4, 6.2, 0.4, metall), 0.6, 6.0, -0.6); an(g, bx(0.4, 6.2, 0.4, metall), 0.6, 6.0, -6.0); an(g, bx(0.4, 0.4, 6.2, metall), 0.6, 9.0, -3.3);
  const tri = new THREE.CylinderGeometry(1.25, 0.32, 2.6, 22, 1, true).rotateZ(-Math.PI / 2); const trm = new THREE.MeshStandardMaterial({ color: "#6a7050", roughness: 0.6, side: THREE.DoubleSide });
  const innen = new THREE.MeshStandardMaterial({ color: "#1a1a18", roughness: 0.9 }); g.userData.trichter = [];
  for (const y of [4.4, 7.4]) for (const z of [-1.2, -3.3, -5.4]) { an(g, new THREE.Mesh(tri, trm), 2.1, y, z); const d = an(g, zyl(1.18, 1.18, 0.05, innen, 22), 1.0, y, z); d.rotation.z = Math.PI / 2;
    an(g, rb(1.1, 1.1, 1.1, 0.2, dunkel), 0.3, y, z); g.userData.trichter.push(new THREE.Vector3(3.4, y, z)); }
  // Verstärkerkiste + Kabel
  an(g, rb(2.4, 1.6, 2.2, 0.2, mat("#4a4e3a", 0.7)), -2.0, 3.7, -4.0);
  const st = an(g, new THREE.Mesh(sternGeo(0.9), WEISS), 3.31, 4.3, 6.2); st.rotation.y = Math.PI / 2;
  const st2 = an(g, new THREE.Mesh(sternGeo(0.9), WEISS), -3.31, 4.3, 6.2); st2.rotation.y = -Math.PI / 2;
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return g; };

// ---------- Kleinteile ----------
export const pumpe = () => { const g = new THREE.Group(), m = mat("#5a6048", 0.6, 0.3), d = mat("#2a2a28", 0.8);
  an(g, rb(1.6, 0.25, 0.8, 0.08, m), 0, 0.12, 0); an(g, zyl(0.28, 0.28, 2.6, m, 14), 0, 1.4, 0); const st = an(g, zyl(0.07, 0.07, 1.4, mat("#9a9a96", 0.4, 0.6), 8), 0, 2.9, 0);
  const griff = an(g, rb(1.6, 0.22, 0.22, 0.1, d), 0, 3.6, 0); g.userData.griff = griff; g.userData.stange = st;
  const sch = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0.3, 0.3, 0), new THREE.Vector3(1.4, 0.15, 0.5), new THREE.Vector3(3, 0.12, 0.4), new THREE.Vector3(4.4, 0.4, 0)]), 30, 0.12, 8), d); g.add(sch);
  g.userData.hub = (q) => { const y = 3.6 - 0.9 * q; griff.position.y = y; st.position.y = y - 0.7; }; return g; };
export const zelt = ({ farbe = "#5e6444", laenge = 9, breite = 7, hoehe = 5 } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.92);
  const s = new THREE.Shape(); s.moveTo(-breite / 2, 0); s.lineTo(0, hoehe); s.lineTo(breite / 2, 0); s.closePath();
  const z = an(g, new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: laenge, bevelEnabled: false }), m), 0, 0, -laenge / 2);
  an(g, bx(breite * 0.36, hoehe * 0.62, 0.05, mat("#2a2c22", 0.95)), 0, hoehe * 0.31, laenge / 2 + 0.02);   // offener Eingang (dunkel)
  for (const x of [-1, 1]) { const st = an(g, zyl(0.05, 0.05, 3.4, mat("#3a3a30"), 6), x * (breite / 2 + 1.2), 0.8, laenge / 2 - 0.5); st.rotation.z = x * 0.9; }
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return g; };
export const funkgeraet = () => { const g = new THREE.Group(), m = mat("#4e5438", 0.6, 0.2);
  an(g, rb(2.2, 1.5, 1.2, 0.1, m), 0, 0.75, 0); an(g, bx(1.8, 0.9, 0.05, mat("#20221c", 0.5)), 0, 0.9, 0.61);
  for (let i = 0; i < 3; i++) an(g, zyl(0.14, 0.14, 0.12, mat("#d8d0b0", 0.4), 12), -0.55 + i * 0.55, 0.85, 0.66).rotation.x = Math.PI / 2;
  an(g, zyl(0.03, 0.02, 4.2, mat("#2a2a28", 0.5, 0.5), 6), 0.85, 3.6, -0.3);
  g.userData.lampe = an(g, new THREE.Mesh(new THREE.SphereGeometry(0.1, 10, 8), new THREE.MeshBasicMaterial({ color: new THREE.Color(3, 0.6, 0.3) })), 0.75, 1.25, 0.62); return g; };
export const heuballen = () => { const g = new THREE.Group(); const b = an(g, zyl(1.6, 1.6, 2.2, new THREE.MeshStandardMaterial({ map: fleckTex("#d8b860", ["#c8a448", "#e8cc78", "#b8943a"], [2, 1], 5), roughness: 0.95 }), 24), 0, 1.6, 0); b.rotation.z = Math.PI / 2; b.castShadow = true; return g; };
export const schlauchboot = ({ farbe = "#4a5236" } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.75);
  an(g, rb(4.4, 1.3, 9, 0.6, m), 0, 0.65, 0); an(g, rb(3.4, 0.4, 7.6, 0.2, mat("#3a3e2c", 0.9)), 0, 1.2, 0);   // Boden innen (Figuren stehen auf y 1.4)
  g.traverse(o => { if (o.isMesh) o.castShadow = true; }); return g; };

// ---------- Hecken (Bocage): dichte Buschwälle aus Kugeln, als InstancedMesh ----------
const heckenWall = (g, punkte, saat, farbe = "#3e7a34") => { const r = zufall(saat), geoK = new THREE.IcosahedronGeometry(1, 2);
  const n = punkte.length * 3, m1 = new THREE.InstancedMesh(geoK, mat("#ffffff", 0.9), n);   // Weiß: Farbe steckt schon in setColorAt (sonst doppelt multipliziert = fast schwarz)
  const c = new THREE.Color(), M = new THREE.Matrix4(); let i = 0;
  for (const [x, z] of punkte) for (let k = 0; k < 3; k++) { const s = 1.6 + r() * 1.3; M.compose(new THREE.Vector3(x + (r() - 0.5) * 1.6, 1.0 + k * 1.5 + r() * 0.6, z + (r() - 0.5) * 1.6), new THREE.Quaternion(), new THREE.Vector3(s, s * 0.9, s));
    m1.setMatrixAt(i, M); c.set(farbe).multiplyScalar(0.75 + r() * 0.45); m1.setColorAt(i, c); i++; }
  m1.userData.laub = true; m1.castShadow = true; m1.receiveShadow = true; g.add(m1); return m1; };
const linie = (x0, z0, x1, z1, schritt = 2.2) => { const L = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(L / schritt)); return Array.from({ length: n + 1 }, (_, i) => [x0 + (x1 - x0) * i / n, z0 + (z1 - z0) * i / n]); };
const giebelhaus = ({ breite = 16, tiefe = 10, hoehe = 7, wand = "#d8ccb0", dach = "#4a4a52", saat = 3 } = {}) => { const g = new THREE.Group();
  const wt = canvasTex(256, 256, (x, w, h) => { const r = zufall(saat); x.fillStyle = wand; x.fillRect(0, 0, w, h);
    for (let yy = 0; yy < 12; yy++) for (let xx = 0; xx < 8; xx++) { x.fillStyle = `rgba(${r() < 0.5 ? "0,0,0" : "255,255,255"},${0.05 + r() * 0.08})`; x.fillRect(xx * 32 + (yy % 2) * 16 + 1, yy * 21 + 1, 30, 19); }
    x.strokeStyle = "rgba(60,50,40,0.25)"; x.lineWidth = 2; for (let yy = 0; yy < 12; yy++) { x.beginPath(); x.moveTo(0, yy * 21); x.lineTo(w, yy * 21); x.stroke(); } }, [breite / 8, hoehe / 6]);
  const wm = new THREE.MeshStandardMaterial({ map: wt, roughness: 0.95 }); an(g, bx(breite, hoehe, tiefe, wm), 0, hoehe / 2, 0);
  const s = new THREE.Shape(); s.moveTo(-tiefe / 2 - 0.8, 0); s.lineTo(0, hoehe * 0.6); s.lineTo(tiefe / 2 + 0.8, 0); s.closePath();
  const d = an(g, new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: breite + 1.2, bevelEnabled: false }), mat(dach, 0.85)), -breite / 2 - 0.6, hoehe, 0); d.rotation.y = Math.PI / 2;
  const sg = new THREE.Shape(); sg.moveTo(-tiefe / 2, 0); sg.lineTo(0, hoehe * 0.6 - 0.4); sg.lineTo(tiefe / 2, 0); sg.closePath();
  for (const sx of [-1, 1]) { const gb = an(g, new THREE.Mesh(new THREE.ShapeGeometry(sg), wm), sx * (breite / 2), hoehe, 0); gb.rotation.y = sx * Math.PI / 2; }
  const fm = mat("#3a2e26", 0.8), lm = new THREE.MeshBasicMaterial({ color: "#2a2a30" }); g.userData.fenster = [];
  for (const x of [-breite * 0.3, breite * 0.3]) { an(g, bx(2.2, 2.6, 0.2, fm), x, hoehe * 0.62, tiefe / 2 + 0.05); const f = an(g, bx(1.8, 2.2, 0.22, lm.clone()), x, hoehe * 0.62, tiefe / 2 + 0.07); g.userData.fenster.push(f);
    for (const sx of [-1, 1]) an(g, bx(1.0, 2.6, 0.15, mat("#5a7a5a", 0.8)), x + sx * 1.65, hoehe * 0.62, tiefe / 2 + 0.1); }
  an(g, bx(2.6, 4.6, 0.25, mat("#5a3e2a", 0.8)), 0, 2.3, tiefe / 2 + 0.06);
  an(g, bx(1.6, 3.0, 1.6, mat("#8a7a6a", 0.9)), breite * 0.3, hoehe + hoehe * 0.45, -tiefe * 0.15);   // Schornstein
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return g; };

// ---------- NORMANDIE ----------
export const NORMANDIE = (() => {
  const g = new THREE.Group(); g.position.set(-2700, 0, 700); scene.add(g); const R = { g }; const r = zufall(41);
  R.pos = (x, y, z) => new THREE.Vector3(g.position.x + x, g.position.y + y, g.position.z + z);
  // Boden: Gras außen, Wiese innen (heller), Feldweg
  an(g, new THREE.Mesh(new THREE.PlaneGeometry(700, 700).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: fleckTex("#5a8a3e", ["#4a7a34", "#6a9a48", "#527e38", "#7aa250"], [90, 90], 7), roughness: 0.97 })), 0, 0.04, 0).receiveShadow = true;
  an(g, new THREE.Mesh(new THREE.PlaneGeometry(128, 104).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: fleckTex("#76a64c", ["#6a9a44", "#86b25a", "#8ab860", "#5e8e3e"], [14, 12], 9, 160), roughness: 0.97 })), 0, 0.07, 0).receiveShadow = true;
  const wegM = new THREE.MeshStandardMaterial({ map: fleckTex("#9a8462", ["#8a7454", "#aa9472", "#7a6448"], [3, 40], 12), roughness: 0.98 });
  an(g, new THREE.Mesh(new THREE.PlaneGeometry(7, 400).rotateX(-Math.PI / 2), wegM), -72, 0.09, 0).receiveShadow = true;
  an(g, new THREE.Mesh(new THREE.PlaneGeometry(12, 8).rotateX(-Math.PI / 2), wegM), -64, 0.1, 32).receiveShadow = true;   // Einfahrt durchs Tor
  // Hecken: Nord, Süd, Ost, West mit Lücke z 26…38; Hecken auch außen entlang des Wegs (Lücke zum Hof)
  const H = [...linie(-62, -52, 62, -52), ...linie(-62, 52, 62, 52), ...linie(62, -52, 62, 52), ...linie(-62, -52, -62, 26), ...linie(-62, 38, -62, 52),
    ...linie(-80, -160, -80, 10), ...linie(-80, 40, -80, 160)];
  R.hecke = heckenWall(g, H, 5);
  // Bäume in den Hecken
  for (let i = 0; i < 18; i++) { const seite = i % 4, u = r(); const [x, z] = seite === 0 ? [-60 + u * 120, -52] : seite === 1 ? [-60 + u * 120, 52] : seite === 2 ? [62, -50 + u * 100] : [-62, u < 0.5 ? -50 + u * 140 : 40 + (u - 0.5) * 20];
    const b = O.baum({ art: "rund", groesse: 1.5 + r() * 0.8, krone: ["#4a8a3a", "#3e7a30", "#5a9a44"][i % 3], saat: 3 + i }); b.position.set(x, 0, z); g.add(b); }
  // Wald im Norden und Osten (dicht, mehrere Reihen)
  const WALD = []; for (let i = 0; i < 70; i++) { const nord = i < 46; const x = nord ? -140 + (i / 46) * 280 + (r() - 0.5) * 6 : 82 + r() * 30, z = nord ? -72 - r() * 40 : -60 + ((i - 46) / 24) * 140;
    const b = O.baum({ art: r() < 0.25 ? "kegel" : "rund", groesse: 1.8 + r() * 1.2, krone: ["#3a6e2e", "#2e6028", "#4a7e38"][i % 3], saat: 50 + i }); b.position.set(x, 0, z); g.add(b); WALD.push(b); }
  R.WALD = WALD;
  // Hügel am Horizont (weich, dunkelgrün)
  for (let i = 0; i < 14; i++) { const h = an(g, new THREE.Mesh(new THREE.SphereGeometry(1, 24, 12), mat(["#4e7a3e", "#5a8646", "#46703a"][i % 3], 0.95)), -320 + i * 50, -8, -260 - r() * 60); h.scale.set(60 + r() * 40, 30 + r() * 20, 40); }
  for (let i = 0; i < 10; i++) { const h = an(g, new THREE.Mesh(new THREE.SphereGeometry(1, 24, 12), mat(["#4e7a3e", "#5a8646"][i % 2], 0.95)), -320 + i * 70, -10, 300 + r() * 40); h.scale.set(70, 26 + r() * 14, 40); }
  for (let i = 0; i < 12; i++) for (const sx of [-1, 1]) { const h = an(g, new THREE.Mesh(new THREE.SphereGeometry(1, 24, 12), mat(["#4e7a3e", "#46703a"][i % 2], 0.95)), sx * (300 + r() * 40), -10, -300 + i * 55); h.scale.set(40, 30 + r() * 20, 70); }
  // Bauernhof westlich des Wegs: Steinhaus (Front nach +x zum Weg), Scheune, Zaun, Heuballen, Brunnen-Trog
  const haus = giebelhaus({ breite: 18, tiefe: 11, hoehe: 7.5, wand: "#d8ccb0", dach: "#4a4c56", saat: 4 }); haus.position.set(-102, 0, 30); haus.rotation.y = Math.PI / 2; g.add(haus); R.HAUS = haus;
  const scheune = giebelhaus({ breite: 20, tiefe: 13, hoehe: 8.5, wand: "#9a6a4a", dach: "#6a3a2a", saat: 9 }); scheune.position.set(-106, 0, 0); scheune.rotation.y = Math.PI / 2; g.add(scheune);
  for (let i = 0; i < 5; i++) { const z = O.zaun({ laenge: 8, farbe: "#b8a68a" }); z.position.set(-86, 0, -32 + i * 9); z.rotation.y = Math.PI / 2; g.add(z); }
  for (const [x, z] of [[-92, -18], [-96, -14], [-91, -10]]) { const h = heuballen(); h.position.set(x, 0, z); h.rotation.y = r(); g.add(h); }
  // Fahrrad am Hoftor (für „du“)
  R.RAD = O.fahrrad({ farbe: "#2a5ab8" }); R.RAD.position.set(-76, 0, 30); R.RAD.rotation.y = 0.3; g.add(R.RAD);
  // Lager der Geisterarmee (Südosten in der Wiese): Zelte, Funkzelt, Laster, Pumpe
  R.ZELTE = [[24, 44, 0.1], [36, 44, -0.05]].map(([x, z, ry]) => { const t = zelt(); t.position.set(x, 0, z); t.rotation.y = ry + Math.PI; g.add(t); return t; });
  R.FUNK = funkgeraet(); R.FUNK.position.set(30, 0, 38.5); g.add(R.FUNK);
  R.LASTER = lautsprecherLaster(); R.LASTER.position.set(52, 0, 34); R.LASTER.rotation.y = Math.PI; g.add(R.LASTER);   // Trichter zeigen nach −x (in die Wiese)
  R.PUMPE = pumpe(); R.PUMPE.position.set(12, 0, 34); g.add(R.PUMPE);
  // Der eine Gummipanzer an der Westhecke (Hebe-Szene, Tag) – frei über ihm nur Himmel/Hecke
  R.EINZEL = panzer({ gummi: true }); R.EINZEL.position.set(-46, 0, 16); R.EINZEL.rotation.y = Math.PI / 2; g.add(R.EINZEL);
  // 50 Attrappen in 5 Reihen (Nacht), Rohre nach Norden (−z, zum Feind)
  R.ATTRAPPEN = []; const vor = panzer({ gummi: true });
  // 4 Reihen à 12 (Abstand quer 9,6 > Breite 7,7; längs 17 > Länge 15,6 – nichts steckt ineinander) + 2 in einer 5. Reihe im Westen
  const SLOTS = []; for (let row = 0; row < 4; row++) for (let i = 0; i < 12; i++) SLOTS.push([-53 + i * 9.6 + (row % 2) * 2, -38 + row * 17]); SLOTS.push([-30, 30], [-18, 30]);
  for (const [x, z] of SLOTS) { const p = vor.clone(); p.userData = { ...vor.userData };
    p.position.set(x, 0, z); p.rotation.y = Math.PI + (r() - 0.5) * 0.08; p.scale.setScalar(0.92); p.visible = false; g.add(p); R.ATTRAPPEN.push(p); }
  R.zeige = (n) => R.ATTRAPPEN.forEach((p, i) => p.visible = i < n);
  R.zeige(0);
  // Gras (nur neuer Look): Wiese ohne Hecke und Einfahrt, dazu der Hof bis zum Weg
  gras(g, { x0: -59, x1: 59, z0: -49, z1: 49, n: 15000, frei: (x, z) => !(x < -56 && z > 26 && z < 38) });
  gras(g, { x0: -98, x1: -66, z0: 14, z1: 50, n: 3800, saat: 33, frei: (x, z) => (x < -83 || x > -68) && !(x < -95.5) && !(x < -90 && Math.abs(z - 30) < 2.4) });
  return R; })();

// ---------- RHEIN ----------
export const RHEIN = (() => {
  const g = new THREE.Group(); g.position.set(-2500, 0, -300); scene.add(g); const R = { g }; const r = zufall(77);
  R.pos = (x, y, z) => new THREE.Vector3(g.position.x + x, g.position.y + y, g.position.z + z);
  an(g, new THREE.Mesh(new THREE.PlaneGeometry(1200, 600).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: fleckTex("#5e8240", ["#4e7234", "#6e9248", "#587a3a"], [120, 60], 17), roughness: 0.97 })), 0, 0.04, 0).receiveShadow = true;
  // Fluss: Wasser etwas tiefer, Ufer als Sandstreifen
  const wasser = new THREE.MeshPhysicalMaterial({ color: "#3a5a6a", roughness: 0.15, metalness: 0.1, clearcoat: 0.6 }); R.WASSER = an(g, new THREE.Mesh(new THREE.PlaneGeometry(1200, 62).rotateX(-Math.PI / 2), wasser), 0, 0.12, 0);
  for (const s of [-1, 1]) an(g, new THREE.Mesh(new THREE.PlaneGeometry(1200, 6).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: fleckTex("#a8946a", ["#98845a", "#b8a47a"], [100, 1], 19), roughness: 0.98 })), 0, 0.1, s * 33);
  // Gegenufer: Pappelreihe + Hügel
  for (let i = 0; i < 60; i++) { const b = O.baum({ art: i % 3 ? "kegel" : "rund", groesse: 1.8 + r() * 1.0, krone: ["#3a6a2e", "#2e5e28", "#46763a"][i % 3], saat: 120 + i }); b.position.set(-300 + i * 11 + (r() - 0.5) * 4, 0, -42 - r() * 14); g.add(b); }
  for (let i = 0; i < 14; i++) { const h = an(g, new THREE.Mesh(new THREE.SphereGeometry(1, 24, 12), mat(["#4a6e3a", "#557a42"][i % 2], 0.95)), -560 + i * 90, -10, -150 - (i % 3) * 30); h.scale.set(80, 60 + r() * 30, 50); }
  // Westufer (+z): 36 Attrappen in Reihen, Rohre zum Fluss (−z), Laster, gestapelte Pontons
  const vor = panzer({ gummi: true }); R.ATTRAPPEN = [];
  for (let row = 0; row < 3; row++) for (let i = 0; i < 12; i++) { const p = vor.clone(); const x = -66 + i * 11.5 + (row % 2) * 4, z = 46 + row * 13;
    p.position.set(x, 0, z); p.rotation.y = Math.PI + (r() - 0.5) * 0.2; p.scale.setScalar(0.9); g.add(p); R.ATTRAPPEN.push(p); }
  R.LASTER = [[-80, 92, 0.2], [78, 90, -0.3], [10, 96, 0]].map(([x, z, ry]) => { const l = lautsprecherLaster(); l.position.set(x, 0, z); l.rotation.y = ry; g.add(l); return l; });
  const ponton = mat("#5a6248", 0.8); for (let i = 0; i < 6; i++) an(g, rb(10, 1.6, 4, 0.3, ponton), 70 + (i % 2) * 2, 0.8 + Math.floor(i / 2) * 1.65, 58 + (i % 2) * 1).castShadow = true;
  for (const [x, z] of [[-30, 104], [-10, 108], [30, 104]]) { const t = zelt(); t.position.set(x, 0, z); t.rotation.y = r(); g.add(t); }
  // Weiter flussab („ganz woanders“): Sturmboote auf dem Wasser
  R.BOOTE = []; for (let i = 0; i < 6; i++) { const b = schlauchboot(); b.position.set(300 + (i % 3) * 16, 0.05, 20 - Math.floor(i / 3) * 18 - i * 2); b.rotation.y = Math.PI; g.add(b); R.BOOTE.push(b); }
  gras(g, { x0: -90, x1: 90, z0: 38, z1: 118, n: 11000, saat: 51 });
  return R; })();
