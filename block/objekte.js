// Objekt-Sammlung der Blockstadt-Bibliothek (Jonathan 23.11.). Jede Funktion baut EIN Objekt und gibt eine THREE.Group zurück,
// noch nicht in der Szene: const b = O.baum({ art: "rund" }); b.position.set(x, 0, z); scene.add(b);
// Maßstab: eine Figur (skala 1) ist ca. 4,1 m groß, Türen ca. 5,5 m, Autos 1,7-fach. Boden = y 0, vorne = +z.
// Vorschau jedes Objekts: node block/katalog_bilder.cjs <name> → block/katalog/<name>.jpg (siehe KATALOG.md).
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
import { mergeGeometries } from "three/addons/utils/BufferGeometryUtils.js";
// Markisen (Jonathan 21.12.: „unten diese Rollläden/Sonnenschutz wegmachen“) – gesammelt, in neuen Folgen (2D-Figuren) automatisch ausgeblendet
export const MARKISEN = [];

const mat = (c, r = 0.7, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
const plastik = c => new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.4, clearcoat: 0.5, clearcoatRoughness: 0.3 });
const metall = (c = "#9aa0a8") => new THREE.MeshStandardMaterial({ color: c, roughness: 0.35, metalness: 0.7 });
const leucht = (r, g, b) => new THREE.MeshBasicMaterial({ color: new THREE.Color(r, g, b) });
const rb = (w, h, d, r, m) => new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 2, Math.min(r, w / 2, h / 2, d / 2)), m);
const bx = (w, h, d, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
const zyl = (r0, r1, h, m, s = 20) => new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, s), m);
const kugel = (r, m, s = 18) => new THREE.Mesh(new THREE.SphereGeometry(r, s, Math.round(s * 0.7)), m);
const an = (g, o, x = 0, y = 0, z = 0) => { o.position.set(x, y, z); g.add(o); return o; };
const tex = (w, h, fn, rep = null) => { const c = document.createElement("canvas"); c.width = w; c.height = h; fn(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); } return t; };
const streifenTex = (a, b, n = 8, quer = false) => tex(256, 256, (x, w, h) => { for (let i = 0; i < n; i++) { x.fillStyle = i % 2 ? b : a; quer ? x.fillRect(0, i * h / n, w, h / n) : x.fillRect(i * w / n, 0, w / n, h); } });
// deterministischer Zufall, damit jedes Objekt in jedem Bild gleich aussieht (kein Flackern)
const zufall = (s = 1) => () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };

// ---------- Natur ----------
// art: "rund" (Wolken-Krone aus Kugeln), "nadel" (Tanne), "kegel" (Pyramiden-Pappel), "busch"
export const baum = ({ art = "rund", groesse = 1, krone = "#5ab84a", stamm = "#7a5232", saat = 3 } = {}) => {
  const g = new THREE.Group(), r = zufall(saat), km = mat(krone, 0.8), dunkel = mat(new THREE.Color(krone).multiplyScalar(0.78), 0.8);
  if (art === "busch") { for (let i = 0; i < 6; i++) an(g, kugel(0.9 + r() * 0.5, i % 2 ? km : dunkel), (r() - 0.5) * 2, 0.8 + r() * 0.5, (r() - 0.5) * 2); }
  else if (art === "nadel") { an(g, zyl(0.35, 0.45, 2, mat(stamm)), 0, 1, 0); for (let i = 0; i < 4; i++) an(g, new THREE.Mesh(new THREE.ConeGeometry(3 - i * 0.6, 2.6, 10), i % 2 ? km : dunkel), 0, 2.6 + i * 1.6, 0); }
  else if (art === "kegel") { an(g, zyl(0.3, 0.4, 2.4, mat(stamm)), 0, 1.2, 0); const k = an(g, kugel(1.8, km), 0, 5.8, 0); k.scale.set(1, 2.2, 1); }
  else { an(g, zyl(0.38, 0.55, 4.2, mat(stamm)), 0, 2.1, 0);
    for (const [x, y, z, s] of [[0, 6.4, 0, 2.6], [-1.6, 5.4, 0.6, 1.9], [1.7, 5.6, -0.4, 2.0], [0.3, 5.2, 1.6, 1.8], [-0.4, 5.6, -1.6, 1.8], [0.6, 7.6, 0.3, 1.7]]) an(g, kugel(s * (0.9 + r() * 0.2), r() > 0.4 ? km : dunkel, 20), x, y, z); }
  g.userData.baum = true;   // neuer Look: look.js setzt Blätter auf die Kugeln
  g.scale.setScalar(groesse); return g; };
export const blumenkuebel = ({ farbe = "#d8704a", blueten = ["#ff5a7a", "#ffd23a", "#ffffff"] } = {}) => {
  const g = new THREE.Group(); an(g, rb(2.4, 1.2, 1.2, 0.12, mat(farbe, 0.7)), 0, 0.6, 0); an(g, bx(2.2, 0.1, 1.0, mat("#5a3a22")), 0, 1.18, 0);
  const r = zufall(7); for (let i = 0; i < 9; i++) { const x = -0.9 + (i % 5) * 0.45, z = i < 5 ? -0.2 : 0.25; an(g, zyl(0.04, 0.04, 0.6, mat("#3a8a3a"), 6), x, 1.5, z); an(g, kugel(0.2, mat(blueten[i % blueten.length], 0.6), 10), x, 1.85 + r() * 0.1, z); }
  return g; };
export const hecke = ({ laenge = 6, farbe = "#4aa848" } = {}) => { const g = new THREE.Group(); an(g, rb(laenge, 2, 1.4, 0.4, mat(farbe, 0.85)), 0, 1, 0); return g; };

// ---------- Straße ----------
export const bank = ({ holz = "#c8864a", eisen = "#2a2e36" } = {}) => {
  const g = new THREE.Group(), hm = mat(holz, 0.6), em = metall(eisen);
  for (let i = 0; i < 3; i++) an(g, rb(5, 0.18, 0.5, 0.05, hm), 0, 1.6, -0.6 + i * 0.6);
  for (let i = 0; i < 2; i++) { const l = an(g, rb(5, 0.18, 0.45, 0.05, hm), 0, 2.4 + i * 0.6, -1.0); l.rotation.x = -0.15; }
  for (const x of [-2.1, 2.1]) { an(g, bx(0.18, 1.6, 0.18, em), x, 0.8, 0.6); an(g, bx(0.18, 3.2, 0.18, em), x, 1.6, -1.05); an(g, bx(0.18, 0.18, 1.8, em), x, 1.5, -0.2); }
  return g; };
export const laterne = ({ hoehe = 9, an: leuchtet = true, punktlicht = true } = {}) => {
  const g = new THREE.Group(), em = metall("#262a32"); an(g, zyl(0.4, 0.5, 0.8, em, 12), 0, 0.4, 0); an(g, zyl(0.16, 0.2, hoehe, em, 12), 0, hoehe / 2, 0);
  an(g, zyl(0.7, 0.4, 0.5, em, 12), 0, hoehe + 0.2, 0); an(g, zyl(0.45, 0.45, 0.9, leuchtet ? leucht(3, 2.4, 1.4) : mat("#e8e0c8"), 16), 0, hoehe - 0.4, 0);
  if (leuchtet && punktlicht) { const l = new THREE.PointLight("#ffcf8a", 20, 18, 1.8); l.position.y = hoehe - 1; g.add(l); } return g; };
export const ampel = ({ phase = "rot" } = {}) => {
  const g = new THREE.Group(), em = metall("#30343c"); an(g, zyl(0.16, 0.2, 7, em, 12), 0, 3.5, 0); an(g, rb(0.9, 2.4, 0.7, 0.15, plastik("#1c1e24")), 0, 7.6, 0);
  [["rot", "#ff2a2a", 8.35], ["gelb", "#ffc02a", 7.6], ["gruen", "#2aff6a", 6.85]].forEach(([n, c, y]) => { const col = new THREE.Color(c); an(g, kugel(0.25, n === phase ? leucht(col.r * 3, col.g * 3, col.b * 3) : mat(col.clone().multiplyScalar(0.25)), 14), 0, y, 0.33); });
  return g; };
export const hydrant = ({ farbe = "#e83a2a" } = {}) => { const g = new THREE.Group(), m = plastik(farbe); an(g, zyl(0.45, 0.5, 1.6, m), 0, 0.8, 0); an(g, kugel(0.45, m), 0, 1.6, 0); an(g, zyl(0.15, 0.15, 0.3, m, 10), 0, 2.05, 0);
  for (const s of [-1, 1]) { const a = an(g, zyl(0.16, 0.16, 0.45, m, 10), s * 0.55, 1.15, 0); a.rotation.z = Math.PI / 2; } an(g, zyl(0.6, 0.6, 0.15, m), 0, 0.08, 0); return g; };
export const muelltonne = ({ farbe = "#3a6a4a", deckel = "#2a4a34" } = {}) => { const g = new THREE.Group(); an(g, rb(1.5, 2.2, 1.5, 0.12, plastik(farbe)), 0, 1.1, 0); an(g, rb(1.6, 0.2, 1.6, 0.06, plastik(deckel)), 0, 2.25, 0);
  for (const x of [-0.5, 0.5]) { const r = an(g, zyl(0.2, 0.2, 0.12, mat("#111"), 12), x, 0.2, 0.78); r.rotation.x = Math.PI / 2; } return g; };
export const briefkasten = ({ farbe = "#f2c21a" } = {}) => { const g = new THREE.Group(); an(g, zyl(0.12, 0.12, 2.6, metall("#555"), 10), 0, 1.3, 0); const k = an(g, rb(1.2, 1.4, 0.9, 0.3, plastik(farbe)), 0, 3.1, 0);
  an(g, bx(0.7, 0.08, 0.05, mat("#111")), 0, 3.4, 0.46); return g; };
export const schild = ({ text = "STOPP", farbe = "#e83a2a", form = "rund" } = {}) => { const g = new THREE.Group(); an(g, zyl(0.1, 0.1, 5, metall(), 10), 0, 2.5, 0);
  const t = tex(256, 256, (x, w, h) => { x.fillStyle = farbe; if (form === "rund") { x.beginPath(); x.arc(w / 2, h / 2, w / 2 - 4, 0, 7); x.fill(); } else x.fillRect(0, 0, w, h); x.fillStyle = "#fff"; x.font = `900 ${Math.min(90, 520 / text.length)}px 'Inter Display', Inter, sans-serif`; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(text, w / 2, h / 2 + 4); });
  an(g, new THREE.Mesh(new THREE.PlaneGeometry(1.8, 1.8), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 0.5 })), 0, 5.2, 0.12); return g; };
export const zaun = ({ laenge = 8, farbe = "#f4f0e8" } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.6); const n = Math.round(laenge / 0.8);
  for (let i = 0; i <= n; i++) { const p = an(g, bx(0.3, 2.2, 0.14, m), -laenge / 2 + i * laenge / n, 1.1, 0); const s = an(g, new THREE.Mesh(new THREE.ConeGeometry(0.21, 0.35, 4), m), p.position.x, 2.37, 0); s.rotation.y = Math.PI / 4; }
  for (const y of [0.6, 1.6]) an(g, bx(laenge + 0.3, 0.18, 0.1, m), 0, y, -0.12); return g; };
export const brunnen = ({ stein = "#d8d0c0", wasser = "#5ab8e8" } = {}) => { const g = new THREE.Group(), sm = mat(stein, 0.8);
  an(g, zyl(6, 6.3, 1.2, sm, 40), 0, 0.6, 0); an(g, zyl(5.4, 5.4, 0.1, new THREE.MeshPhysicalMaterial({ color: wasser, roughness: 0.08, clearcoat: 1, transmission: 0.1 }), 40), 0, 1.0, 0);
  an(g, zyl(0.8, 1.1, 3, sm, 20), 0, 2.4, 0); an(g, zyl(2.2, 1.0, 0.5, sm, 30), 0, 4.0, 0); an(g, zyl(1.9, 1.9, 0.08, mat(wasser, 0.1), 30), 0, 4.26, 0);
  const strahl = an(g, zyl(0.12, 0.3, 2.4, new THREE.MeshPhysicalMaterial({ color: "#bfe8ff", roughness: 0.05, transparent: true, opacity: 0.75 }), 12), 0, 5.4, 0); g.userData.strahl = strahl; return g; };
// Ladenfront mit gestreifter Markise und Schild; breite in m, Front schaut nach +z
export const laden = ({ name = "BÄCKEREI", wand = "#f4b8c8", markise = ["#ffffff", "#e84a6a"], breite = 12 } = {}) => {
  const g = new THREE.Group(); an(g, bx(breite, 9, 1, mat(wand, 0.85)), 0, 4.5, -0.5);
  const fm = new THREE.MeshPhysicalMaterial({ color: "#9ad0f0", roughness: 0.05, metalness: 0.1, clearcoat: 1, emissive: "#3a5a7a", emissiveIntensity: 0.25 });
  an(g, bx(breite * 0.55, 4.2, 0.1, fm), -breite * 0.15, 2.6, 0.02); an(g, bx(2.4, 4.8, 0.1, mat("#6a4a32", 0.6)), breite * 0.32, 2.4, 0.02);
  an(g, bx(breite * 0.55 + 0.3, 0.25, 0.3, mat("#ffffff", 0.5)), -breite * 0.15, 0.55, 0.1);
  const mk = an(g, new THREE.Mesh(new THREE.PlaneGeometry(breite, 2.4), new THREE.MeshStandardMaterial({ map: streifenTex(markise[0], markise[1], 12), side: THREE.DoubleSide, roughness: 0.8 })), 0, 5.9, 1.1); mk.rotation.x = -0.6; MARKISEN.push(mk);
  for (let i = 0; i < 12; i++) { const z = an(g, new THREE.Mesh(new THREE.CircleGeometry(breite / 24, 12, 0, Math.PI), mat(i % 2 ? markise[1] : markise[0], 0.8)), -breite / 2 + (i + 0.5) * breite / 12, 4.95, 2.08); z.rotation.z = Math.PI; z.material.side = THREE.DoubleSide;  MARKISEN.push(z); }
  const st = tex(1024, 192, (x, w, h) => { x.fillStyle = "#2a2a3a"; x.fillRect(0, 0, w, h); x.fillStyle = "#fff6d0"; x.font = "900 120px 'Inter Display', Inter, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(name, w / 2, h / 2 + 6); });
  an(g, new THREE.Mesh(new THREE.PlaneGeometry(breite * 0.7, breite * 0.13), new THREE.MeshBasicMaterial({ map: st, color: new THREE.Color(1.3, 1.3, 1.3) })), 0, 7.6, 0.05); return g; };
// Bushaltestelle mit Dach und Sitz
export const haltestelle = ({ farbe = "#2a8ae8" } = {}) => { const g = new THREE.Group(), em = metall("#3a3e48");
  for (const x of [-3, 3]) an(g, bx(0.2, 6, 0.2, em), x, 3, -1); an(g, rb(7, 0.3, 3, 0.1, plastik(farbe)), 0, 6.1, 0);
  an(g, bx(6.2, 4.6, 0.08, new THREE.MeshPhysicalMaterial({ color: "#cfe8ff", roughness: 0.05, transparent: true, opacity: 0.35 })), 0, 3.3, -1.1); an(g, rb(5, 0.25, 0.9, 0.05, mat("#c8864a", 0.6)), 0, 1.6, -0.6);
  an(g, bx(0.15, 7, 0.15, em), 3.6, 3.5, 1.2); an(g, zyl(0.7, 0.7, 0.12, plastik("#2ab04a"), 20), 3.6, 7.2, 1.25).rotation.x = Math.PI / 2; return g; };

// ---------- Fahrzeuge ----------
export const fahrrad = ({ farbe = "#e83a3a" } = {}) => { const g = new THREE.Group(), rm = mat("#18181c", 0.6), fm = plastik(farbe);
  for (const z of [-1.2, 1.2]) { const r = an(g, new THREE.Mesh(new THREE.TorusGeometry(0.75, 0.1, 8, 24), rm), 0, 0.85, z); r.rotation.y = Math.PI / 2; }
  const rohr = (a, b) => { const v = new THREE.Vector3().subVectors(b, a); const m = an(g, zyl(0.07, 0.07, v.length(), fm, 8)); m.position.copy(a).addScaledVector(v, 0.5); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), v.normalize()); };
  const V = (y, z) => new THREE.Vector3(0, y, z); rohr(V(0.85, -1.2), V(1.0, 0)); rohr(V(1.0, 0), V(0.85, 1.2)); rohr(V(1.0, 0), V(1.9, -0.3)); rohr(V(1.9, -0.3), V(2.0, 0.9)); rohr(V(2.0, 0.9), V(0.85, 1.2)); rohr(V(0.85, -1.2), V(1.9, -0.3));
  an(g, rb(0.35, 0.12, 0.7, 0.05, mat("#222")), 0, 2.0, -0.35); const l = an(g, zyl(0.05, 0.05, 1.1, metall(), 8), 0, 2.15, 0.9); l.rotation.z = Math.PI / 2; return g; };
export const bus = ({ farbe = "#f2c21a", text = "LINIE 7" } = {}) => { const g = new THREE.Group(); an(g, rb(4.4, 5, 16, 0.5, plastik(farbe)), 0, 3.2, 0);
  const gm = new THREE.MeshPhysicalMaterial({ color: "#2a3a4a", roughness: 0.05, clearcoat: 1, emissive: "#1a2a3a", emissiveIntensity: 0.3 });
  for (const s of [-1, 1]) an(g, bx(0.05, 1.8, 13, gm), s * 2.21, 4.0, -0.6); an(g, bx(3.8, 2.2, 0.05, gm), 0, 4.0, 8.01);
  for (const [x, z] of [[-2, 5.5], [2, 5.5], [-2, -5.5], [2, -5.5]]) { const r = an(g, zyl(1, 1, 0.8, mat("#16161a", 0.7), 20), x, 1, z); r.rotation.z = Math.PI / 2; }
  for (const x of [-1.5, 1.5]) an(g, kugel(0.3, leucht(3, 2.8, 2.2), 12), x, 1.9, 8.02);
  const st = tex(512, 96, (x, w, h) => { x.fillStyle = "#111"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffb02a"; x.font = "900 70px 'DejaVu Sans Mono', monospace"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(text, w / 2, h / 2 + 4); });
  an(g, new THREE.Mesh(new THREE.PlaneGeometry(3.4, 0.64), new THREE.MeshBasicMaterial({ map: st, color: new THREE.Color(1.5, 1.5, 1.5) })), 0, 5.4, 8.03); return g; };

// ---------- Tiere (Blockstil, passend zu den Figuren) ----------
const tierKopf = (g, fell, y, z, ohren = "spitz") => { const k = an(g, rb(1.1, 1.0, 1.0, 0.25, plastik(fell)), 0, y, z);
  for (const s of [-1, 1]) { const a = an(g, kugel(0.12, mat("#111", 0.3), 10), s * 0.24, y + 0.12, z + 0.5); const gl = an(g, kugel(0.04, leucht(2, 2, 2), 6), s * 0.24 + 0.04, y + 0.17, z + 0.6); }
  an(g, kugel(0.11, mat("#2a1a1a", 0.4), 10), 0, y - 0.12, z + 0.56);
  for (const s of [-1, 1]) { const o = ohren === "spitz" ? an(g, new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.45, 4), plastik(fell)), s * 0.35, y + 0.65, z) : an(g, rb(0.3, 0.6, 0.15, 0.07, plastik(new THREE.Color(fell).multiplyScalar(0.7))), s * 0.62, y - 0.05, z); if (ohren !== "spitz") o.rotation.z = s * 0.3; }
  return k; };
export const hund = ({ fell = "#c8864a", groesse = 1 } = {}) => { const g = new THREE.Group(); an(g, rb(1.1, 1.0, 2.2, 0.25, plastik(fell)), 0, 1.2, 0);
  for (const [x, z] of [[-0.35, 0.75], [0.35, 0.75], [-0.35, -0.75], [0.35, -0.75]]) an(g, rb(0.32, 0.8, 0.32, 0.08, plastik(fell)), x, 0.4, z);
  tierKopf(g, fell, 1.95, 1.2, "haengend"); const s = an(g, rb(0.18, 0.18, 0.8, 0.06, plastik(fell)), 0, 1.6, -1.35); s.rotation.x = 0.7; g.userData.schwanz = s; g.scale.setScalar(groesse); return g; };
export const katze = ({ fell = "#4a4a52", groesse = 0.8 } = {}) => { const g = new THREE.Group(); an(g, rb(0.9, 0.8, 1.8, 0.25, plastik(fell)), 0, 1.0, 0);
  for (const [x, z] of [[-0.28, 0.6], [0.28, 0.6], [-0.28, -0.6], [0.28, -0.6]]) an(g, rb(0.25, 0.7, 0.25, 0.08, plastik(fell)), x, 0.35, z);
  tierKopf(g, fell, 1.65, 1.0, "spitz"); const s = an(g, zyl(0.08, 0.08, 1.4, plastik(fell), 8), 0, 1.8, -1.05); s.rotation.x = -0.4; g.userData.schwanz = s; g.scale.setScalar(groesse); return g; };
export const vogel = ({ farbe = "#4ab8ff", groesse = 0.5 } = {}) => { const g = new THREE.Group(); an(g, kugel(0.6, plastik(farbe)), 0, 0.7, 0);
  an(g, kugel(0.4, plastik(farbe)), 0, 1.25, 0.35); const sn = an(g, new THREE.Mesh(new THREE.ConeGeometry(0.12, 0.35, 8), plastik("#ffb02a")), 0, 1.2, 0.85); sn.rotation.x = Math.PI / 2;
  for (const s of [-1, 1]) { an(g, kugel(0.07, mat("#111"), 8), s * 0.17, 1.35, 0.68); const f = an(g, rb(0.15, 0.6, 0.9, 0.07, plastik(new THREE.Color(farbe).multiplyScalar(0.75))), s * 0.6, 0.8, -0.05); f.rotation.z = s * 0.2; g.userData["fluegel" + (s > 0 ? "R" : "L")] = f; }
  g.scale.setScalar(groesse); return g; };

// ---------- Möbel und Kleinkram (für eigene Räume) ----------
export const tisch = ({ breite = 4, tiefe = 2.4, farbe = "#c89a62" } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.6); an(g, rb(breite, 0.22, tiefe, 0.06, m), 0, 2.2, 0);
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) an(g, zyl(0.1, 0.1, 2.1, m, 8), x * (breite / 2 - 0.3), 1.05, z * (tiefe / 2 - 0.3)); return g; };
export const stuhl = ({ farbe = "#4a8ae8" } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.5); an(g, rb(1.4, 0.18, 1.4, 0.05, m), 0, 1.3, 0); an(g, rb(1.4, 1.5, 0.16, 0.05, m), 0, 2.1, -0.65);
  for (const [x, z] of [[-0.55, -0.55], [0.55, -0.55], [-0.55, 0.55], [0.55, 0.55]]) an(g, zyl(0.06, 0.06, 1.3, metall("#d8d8dc"), 8), x, 0.65, z); return g; };
export const sofa = ({ farbe = "#4ac8b0", kissen = "#f0d060", breite = 5.2 } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.8); an(g, rb(breite, 1.0, 2.2, 0.25, m), 0, 1.0, 0); an(g, rb(breite, 2.0, 0.6, 0.25, m), 0, 2.0, -0.85);
  for (const s of [-1, 1]) an(g, rb(0.6, 1.6, 2.2, 0.25, m), s * (breite / 2 + 0.1), 1.3, 0); for (const s of [-1, 1]) { const k = an(g, rb(1.2, 1.0, 0.4, 0.2, mat(kissen, 0.85)), s * breite / 4, 2.0, -0.45); k.rotation.x = -0.2; } return g; };
export const stehlampe = ({ an: leuchtet = true } = {}) => { const g = new THREE.Group(), em = metall("#3a3a40"); an(g, zyl(0.5, 0.6, 0.12, em), 0, 0.06, 0); an(g, zyl(0.06, 0.06, 4.2, em, 8), 0, 2.1, 0);
  an(g, new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.85, 0.9, 20, 1, true), leuchtet ? new THREE.MeshBasicMaterial({ color: new THREE.Color(2.6, 2.1, 1.5), side: THREE.DoubleSide }) : new THREE.MeshStandardMaterial({ color: "#e8dcc0", side: THREE.DoubleSide })), 0, 4.4, 0); return g; };
export const regal = ({ farbe = "#8a5a3a", boeden = 4, saat = 5 } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.6), r = zufall(saat); an(g, rb(3, 1.15 * boeden + 0.4, 1, 0.06, m), 0, (1.15 * boeden + 0.4) / 2, -0.1);
  const farben = ["#c83a3a", "#3a7ac8", "#e8c040", "#4ab84a", "#8a4ac8", "#e8803a"];
  for (let b = 0; b < boeden; b++) { an(g, bx(2.8, 0.1, 0.9, mat("#6a4a2a", 0.6)), 0, 0.4 + b * 1.15, 0.0); let x = -1.25; while (x < 1.2) { const w = 0.18 + r() * 0.12, h = 0.6 + r() * 0.35; const bk = an(g, bx(w, h, 0.7, mat(farben[Math.floor(r() * 6)], 0.6)), x + w / 2, 0.45 + b * 1.15 + h / 2, 0.05); if (r() > 0.85) bk.rotation.z = 0.2; x += w + 0.03; } }
  return g; };
export const geschenk = ({ farbe = "#e84a6a", band = "#ffd23a", groesse = 1 } = {}) => { const g = new THREE.Group(); an(g, rb(1.2, 1.0, 1.2, 0.06, plastik(farbe)), 0, 0.5, 0);
  an(g, bx(1.24, 1.02, 0.2, plastik(band)), 0, 0.5, 0); an(g, bx(0.2, 1.02, 1.24, plastik(band)), 0, 0.5, 0);
  for (const s of [-1, 1]) { const s1 = an(g, new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.06, 8, 16), plastik(band)), s * 0.18, 1.12, 0); s1.rotation.y = Math.PI / 2; s1.rotation.x = s * 0.5; }
  g.scale.setScalar(groesse); return g; };
export const fernseher = ({ breite = 4.4 } = {}) => { const g = new THREE.Group(); an(g, rb(breite, breite * 0.6, 0.25, 0.08, mat("#18181e", 0.4)), 0, 0, 0);
  const s = an(g, new THREE.Mesh(new THREE.PlaneGeometry(breite * 0.93, breite * 0.52), new THREE.MeshBasicMaterial({ color: "#050508" })), 0, 0, 0.13); g.userData.schirm = s; return g; };

// ---------- Riesen-Tier mit Fell (Vergleich 23.11.: Vorbild hat riesige Fell-Tiere in der Straße; eigenes Wesen, kein Mammut) ----------
// „Flauschriese“: runder Fellkörper, große Augen, kleine Ohren, Stummelbeine. Fell = viele Büschel als InstancedMesh (fester Zufall).
// groesse 1 ≈ 18 m hoch (4–5 Figuren). userData: augen (für Blinzeln: scale.y), koerper.
export const riesenTier = ({ fell = "#8a5a3a", bauch = "#c89a6a", augenFarbe = "#3a2a1a", groesse = 1, dichte = 5200, saat = 9 } = {}) => {
  const g = new THREE.Group(), r = zufall(saat), fm = mat(fell, 0.95), koerper = new THREE.Group(); g.add(koerper);
  const rx = 6.4, ry = 8.4, rz = 6, cy = 13; const k = an(koerper, kugel(1, fm, 32), 0, cy, 0); k.scale.set(rx * 0.92, ry * 0.92, rz * 0.92);
  const bm = an(koerper, kugel(1, mat(bauch, 0.95), 24), 0, cy - 1.2, rz * 0.55); bm.scale.set(rx * 0.55, ry * 0.6, 2.2);
  // Fell-Büschel auf der Oberfläche
  const geo = new THREE.ConeGeometry(0.42, 3.4, 5); geo.translate(0, 1.4, 0); const im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ roughness: 0.95 }), dichte);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), n = new THREE.Vector3(), p = new THREE.Vector3(), c = new THREE.Color(), up = new THREE.Vector3(0, 1, 0), fc = new THREE.Color(fell), bc = new THREE.Color(bauch);
  for (let i = 0; i < dichte; i++) { const u = r() * 2 - 1, a = r() * Math.PI * 2, sq = Math.sqrt(1 - u * u); n.set(sq * Math.cos(a), u, sq * Math.sin(a));
    if (n.z > 0.55 && Math.abs(n.x) < 0.45 && n.y > -0.5 && n.y < 0.75) continue;   // Gesicht/Bauch frei lassen
    p.set(n.x * rx, cy + n.y * ry, n.z * rz); const nn = new THREE.Vector3(n.x / rx, n.y / ry, n.z / rz).normalize().lerp(new THREE.Vector3(0, -1, 0), 0.55 + 0.25 * r()).normalize();   // Fell hängt nach unten
    q.setFromUnitVectors(up, nn); const sk = 0.75 + r() * 0.5; m4.compose(p, q, new THREE.Vector3(sk, sk * (0.9 + r() * 0.7), sk)); im.setMatrixAt(i, m4);
    im.setColorAt(i, c.copy(fc).multiplyScalar(0.85 + r() * 0.3).lerp(bc, n.y < -0.6 ? 0.3 : 0)); }
  im.instanceMatrix.needsUpdate = true; koerper.add(im);
  // Gesicht: große Augen mit Glanz, Nase, Mund mit Zahn, Ohren
  const augen = []; for (const sx of [-1, 1]) { const ag = new THREE.Group(); ag.position.set(sx * 2.3, cy + 3.0, rz * 0.86); koerper.add(ag); augen.push(ag);
    an(ag, kugel(1.7, plastik("#ffffff"), 24)); an(ag, kugel(0.95, plastik(augenFarbe), 20), 0, -0.1, 1.05); an(ag, kugel(0.32, leucht(2, 2, 2), 10), 0.35, 0.35, 1.85); }
  an(koerper, kugel(0.75, plastik("#2a1a1a"), 16), 0, cy + 0.9, rz * 0.98);
  const mund = an(koerper, new THREE.Mesh(new THREE.TorusGeometry(1.4, 0.28, 8, 20, Math.PI), mat("#3a1a1a", 0.6)), 0, cy - 0.3, rz * 0.94); mund.rotation.z = Math.PI;
  an(koerper, rb(0.55, 0.7, 0.3, 0.1, plastik("#fffaf0")), 0.5, cy - 1.95, rz * 0.97);
  for (const sx of [-1, 1]) { const o = an(koerper, kugel(1.3, fm, 16), sx * 4.8, cy + 7.2, 0); o.scale.set(1, 1.2, 0.6); an(koerper, kugel(0.75, mat(bauch, 0.9), 12), sx * 4.8, cy + 7.2, 0.5).scale.set(1, 1.2, 0.5); }
  for (const sx of [-1, 1]) { const bein = an(g, zyl(1.9, 2.2, 6, fm, 16), sx * 3.0, 3, 0.6); for (let j = 0; j < 40; j++) { const a = j / 40 * Math.PI * 2, y = 0.8 + (j % 5) * 1.1; const z1 = an(g, new THREE.Mesh(geo, fm), sx * 3.0 + Math.cos(a) * 2.0, y, 0.6 + Math.sin(a) * 2.0); z1.rotation.set(Math.PI - 0.3 * Math.sin(a), 0, 0.3 * Math.cos(a)); z1.scale.setScalar(0.6); }
    for (let z = 0; z < 3; z++) an(g, kugel(0.5, plastik("#e8dcc8"), 10), sx * 3.0 + (z - 1) * 0.9, 0.4, 2.8); }
  for (const sx of [-1, 1]) { const arm = an(koerper, kugel(1, fm, 16), sx * 7.2, cy - 1, 1.5); arm.scale.set(1.5, 3.2, 1.6); arm.rotation.z = sx * 0.35; }
  g.userData = { augen, koerper }; g.scale.setScalar(groesse); return g; };

// ---------- Vorstadt, Schule, Sportwagen, Lichterkette (Vergleich 24.11.: „Geld fürs Verspäten“) ----------
const ziegelTex = (farbe = "#b8503a", fuge = "#e8d8c8") => tex(256, 256, (x, w, h) => { x.fillStyle = fuge; x.fillRect(0, 0, w, h); const c = new THREE.Color(farbe); let s = 3; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  for (let y = 0; y < 16; y++) for (let i = -1; i < 9; i++) { const k = 0.85 + r() * 0.25; x.fillStyle = `rgb(${c.r * 255 * k | 0},${c.g * 255 * k | 0},${c.b * 255 * k | 0})`; x.fillRect(i * 32 + (y % 2) * 16 + 1, y * 16 + 1, 30, 14); } }, [3, 3]);
const fensterTeil = (g, x, y, z, w = 1.8, h = 2.2, ry = 0, rahmen = "#ffffff") => { const f = new THREE.Group(); f.position.set(x, y, z); f.rotation.y = ry; g.add(f);
  an(f, bx(w, h, 0.1, new THREE.MeshPhysicalMaterial({ color: "#8ac4e8", roughness: 0.08, clearcoat: 1, emissive: "#ffd890", emissiveIntensity: 0 })), 0, 0, 0.02).name = "glas";
  for (const [ww, hh, px, py] of [[w + 0.3, 0.2, 0, h / 2], [w + 0.3, 0.2, 0, -h / 2], [0.2, h, -w / 2, 0], [0.2, h, w / 2, 0], [w, 0.12, 0, 0], [0.12, h, 0, 0]]) an(f, bx(ww, hh, 0.2, mat(rahmen, 0.5)), px, py, 0.08);
  return f; };
// Einfamilienhaus mit Satteldach, Tür, Fenstern (nachts mit `licht: true` leuchtende Fenster). Front nach +z.
export const haus = ({ wand = "#f4e8b8", dach = "#3a4a6a", tuer = "#c83a3a", breite = 12, tiefe = 10, stock = 2, licht = false, saat = 2 } = {}) => {
  const g = new THREE.Group(), H = stock * 4.2, r = zufall(saat); an(g, bx(breite, H, tiefe, mat(wand, 0.85)), 0, H / 2, 0);
  const d = new THREE.Shape(); d.moveTo(-breite / 2 - 0.6, 0); d.lineTo(0, breite * 0.36); d.lineTo(breite / 2 + 0.6, 0); d.lineTo(-breite / 2 - 0.6, 0);
  const dg = new THREE.ExtrudeGeometry(d, { depth: tiefe + 1.2, bevelEnabled: false }); dg.translate(0, 0, -(tiefe + 1.2) / 2); const dm = an(g, new THREE.Mesh(dg, mat(dach, 0.7)), 0, H, 0);
  an(g, bx(1.6, 3.4, 0.2, mat(tuer, 0.6)), 0, 1.7, tiefe / 2 + 0.05); an(g, kugel(0.12, metall("#e8c040"), 8), 0.55, 1.7, tiefe / 2 + 0.2); an(g, bx(2.6, 0.25, 1.2, mat("#d8d0c0")), 0, 0.12, tiefe / 2 + 0.6);
  an(g, bx(2.4, 0.15, 1.0, mat(dach, 0.7)), 0, 3.8, tiefe / 2 + 0.5);
  const fenster = []; for (let st = 0; st < stock; st++) for (const fx of [-breite / 3, breite / 3, ...(st > 0 ? [0] : [])]) fenster.push(fensterTeil(g, fx, 2.4 + st * 4.2, tiefe / 2 + 0.02));
  for (const sx of [-1, 1]) for (let st = 0; st < stock; st++) fenster.push(fensterTeil(g, sx * (breite / 2 + 0.02), 2.4 + st * 4.2, 0, 1.8, 2.2, sx * Math.PI / 2));
  if (licht) fenster.forEach((f, i) => { if (r() < 0.7) { const gl = f.getObjectByName("glas"); gl.material = gl.material.clone(); gl.material.emissiveIntensity = 1.6; gl.material.color.set("#ffe0a0"); } });
  if (r() < 0.6) { an(g, bx(1.2, 2.6, 1.2, mat("#a8443a", 0.8)), breite * 0.25, H + breite * 0.25, -tiefe * 0.15); }
  g.userData = { fenster }; return g; };
// Schule: Backstein, Säulen-Eingang, Schild mit Namen, Banner (Text frei), Uhr über dem Eingang (userData.uhr = leinwand-Zeichenfunktion)
export const schule = ({ name = "GRUNDSCHULE AM PARK", banner = "HEUTE: SPORTFEST", breite = 34 } = {}) => {
  const g = new THREE.Group(), H = 12, zm = new THREE.MeshStandardMaterial({ map: ziegelTex(), roughness: 0.9 }); an(g, bx(breite, H, 14, zm), 0, H / 2, 0);
  an(g, bx(breite + 0.6, 0.8, 14.6, mat("#f4f0e8", 0.6)), 0, H + 0.4, 0); an(g, bx(breite + 0.4, 0.4, 14.4, mat("#f4f0e8", 0.6)), 0, H / 2, 0);
  for (let st = 0; st < 2; st++) for (let i = 0; i < 6; i++) { const fx = -breite / 2 + 3 + i * (breite - 6) / 5; if (Math.abs(fx) < 5) continue; fensterTeil(g, fx, 3 + st * 6, 7.02, 2.6, 3, 0); }
  const ein = new THREE.Group(); ein.position.z = 7; g.add(ein); an(ein, bx(10, 0.8, 4, mat("#f4f0e8", 0.6)), 0, 7.6, 2); for (const sx of [-4.4, 4.4]) an(ein, zyl(0.5, 0.55, 7.2, mat("#f4f0e8", 0.5)), sx, 3.6, 3.6);
  an(ein, bx(4.4, 5.6, 0.2, mat("#2a5ad8", 0.4)), 0, 2.8, 0.1); an(ein, bx(0.12, 5.6, 0.3, mat("#ffffff")), 0, 2.8, 0.2); for (let i = 0; i < 3; i++) an(ein, bx(10, 0.3, 1.2, mat("#cfcac0")), 0, 0.15 + i * 0.3, 4.6 - i * 0.6);
  const schildT = tex(1024, 128, (x, w, h) => { x.fillStyle = "#f6f2ea"; x.fillRect(0, 0, w, h); x.fillStyle = "#3a3a46"; let fs = 78; x.font = `700 ${fs}px 'DejaVu Serif', serif`; while (x.measureText(name).width > w * 0.92 && fs > 20) { fs -= 2; x.font = `700 ${fs}px 'DejaVu Serif', serif`; } x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(name, w / 2, h / 2 + 4); });
  an(g, new THREE.Mesh(new THREE.PlaneGeometry(breite * 0.6, breite * 0.075), new THREE.MeshStandardMaterial({ map: schildT, roughness: 0.6 })), 0, H - 1.4, 7.05);
  const banT = tex(1024, 128, (x, w, h) => { x.fillStyle = "#d82a2a"; x.fillRect(0, 0, w, h); x.fillStyle = "#fff"; x.font = "900 80px 'Inter Display', Inter, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(banner, w / 2, h / 2 + 4); });
  const ban = an(ein, new THREE.Mesh(new THREE.PlaneGeometry(9, 1.1), new THREE.MeshStandardMaterial({ map: banT, roughness: 0.7 })), 0, 6.6, 0.25); g.userData.banner = ban;
  for (const sx of [-1, 1]) for (let i = 0; i < 3; i++) an(g, kugel(1.0, mat("#3a8a3a", 0.85), 12), sx * (6 + i * 1.8), 0.8, 8.2);
  return g; };
// Sportwagen (flach, breite Räder, Spoiler); 1,7-fach wie die Stadtautos
export const sportwagen = ({ farbe = "#e82a2a", groesse = 1.7 } = {}) => { const g = new THREE.Group(), lack = new THREE.MeshPhysicalMaterial({ color: farbe, roughness: 0.2, metalness: 0.3, clearcoat: 1, clearcoatRoughness: 0.05 });
  const glas = new THREE.MeshPhysicalMaterial({ color: "#1a2a3a", roughness: 0.05, clearcoat: 1, metalness: 0.2 });
  // flacher Keil: Unterteil, nach vorn abfallende Haube, niedrige Kabine mit schrägen Scheiben
  an(g, rb(2.1, 0.5, 4.8, 0.2, lack), 0, 0.55, 0);
  const haube = an(g, rb(2.0, 0.22, 2.0, 0.1, lack), 0, 0.82, 1.35); haube.rotation.x = 0.09;
  const kab = an(g, rb(1.7, 0.45, 2.0, 0.22, lack), 0, 1.0, -0.45);
  const front = an(g, bx(1.55, 0.05, 0.9, glas), 0, 1.03, 0.62); front.rotation.x = 0.62; const heck = an(g, bx(1.5, 0.05, 0.7, glas), 0, 1.05, -1.55); heck.rotation.x = -0.5;
  for (const sx of [-1, 1]) { const sf = an(g, bx(0.05, 0.32, 1.5, glas), sx * 0.86, 1.08, -0.4); }
  an(g, bx(1.9, 0.07, 0.45, mat("#111")), 0, 1.2, -2.2); for (const sx of [-0.7, 0.7]) an(g, bx(0.08, 0.35, 0.18, mat("#111")), sx, 0.98, -2.15);
  for (const [x, z] of [[-0.92, 1.5], [0.92, 1.5], [-0.92, -1.5], [0.92, -1.5]]) { const rd = an(g, zyl(0.4, 0.4, 0.36, mat("#141418", 0.6), 20), x, 0.4, z); rd.rotation.z = Math.PI / 2; const fg = an(g, zyl(0.24, 0.24, 0.38, metall("#c8ccd4"), 12), x, 0.4, z); fg.rotation.z = Math.PI / 2; }
  for (const sx of [-0.68, 0.68]) { an(g, bx(0.46, 0.1, 0.05, leucht(2, 1.95, 1.7)), sx, 0.68, 2.41); an(g, bx(0.5, 0.09, 0.05, leucht(2.4, 0.25, 0.15)), sx, 0.7, -2.41); }
  an(g, bx(1.2, 0.12, 0.06, mat("#111")), 0, 0.45, 2.41);
  g.scale.setScalar(groesse); return g; };
// Lichterkette: kleine leuchtende Kugeln an einem Draht, durchhängend zwischen zwei Punkten (lokal von x -laenge/2 bis +laenge/2)
export const lichterkette = ({ laenge = 10, n = 24, farbe = [3, 2.6, 1.6], durchhang = 0.5 } = {}) => { const g = new THREE.Group(), lm = leucht(...farbe);
  const im = new THREE.InstancedMesh(new THREE.SphereGeometry(0.11, 10, 8), lm, n); const m = new THREE.Matrix4();
  for (let i = 0; i < n; i++) { const t = (i + 0.5) / n, x = -laenge / 2 + t * laenge, bog = Math.sin(((t * laenge) % (laenge / 4)) / (laenge / 4) * Math.PI) * durchhang; m.makeTranslation(x, -bog - 0.12, 0); im.setMatrixAt(i, m); }
  g.add(im); const pts = []; for (let i = 0; i <= 64; i++) { const t = i / 64; pts.push(new THREE.Vector3(-laenge / 2 + t * laenge, -Math.sin(((t * laenge) % (laenge / 4)) / (laenge / 4) * Math.PI) * durchhang, 0)); }
  g.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: "#2a2a2a" }))); return g; };

// ---------- Wüste, Tempel, Wächter (Vergleich 24.11.: Wüstendorf mit Pyramiden; nur Mittel, keine echten Gottheiten) ----------
const lehmTex = (farbe = "#e8c48a") => tex(256, 256, (x, w, h) => { x.fillStyle = farbe; x.fillRect(0, 0, w, h); let s = 6; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  for (let i = 0; i < 6000; i++) { const k = 0.95 + r() * 0.08; const c = new THREE.Color(farbe); x.fillStyle = `rgb(${c.r * 255 * k | 0},${c.g * 255 * k | 0},${c.b * 255 * k | 0})`; x.fillRect(r() * w, r() * h, 1.5, 1.5); } }, [1, 1]);
// Lehmhaus mit flachem Dach, Zierband, Fensterläden, Tür; Front nach +z
export const lehmhaus = ({ farbe = "#e8c48a", band = "#2ab0a8", breite = 9, tiefe = 8, hoehe = 6.5, saat = 4 } = {}) => {
  const g = new THREE.Group(), r = zufall(saat), wm = new THREE.MeshStandardMaterial({ map: lehmTex(farbe), roughness: 0.95 }); an(g, bx(breite, hoehe, tiefe, wm), 0, hoehe / 2, 0);
  an(g, bx(breite + 0.4, 0.5, tiefe + 0.4, wm), 0, hoehe + 0.25, 0); an(g, bx(breite + 0.05, 0.35, tiefe + 0.05, mat(band, 0.6)), 0, hoehe - 0.6, 0);
  an(g, bx(breite + 0.06, 0.15, tiefe + 0.06, mat("#d84a3a", 0.6)), 0, hoehe - 0.95, 0);
  an(g, bx(1.8, 3.4, 0.2, mat("#7a4a2a", 0.7)), -breite * 0.2, 1.7, tiefe / 2 + 0.05);
  for (const fx of [breite * 0.22]) { an(g, bx(1.4, 1.4, 0.15, mat("#3a2a1a")), fx, 3.6, tiefe / 2 + 0.03); for (const sx of [-1, 1]) an(g, bx(0.7, 1.5, 0.12, mat(band, 0.6)), fx + sx * 1.1, 3.6, tiefe / 2 + 0.1); }
  if (r() < 0.6) { const st = an(g, bx(breite * 0.45, 2.2, tiefe * 0.5, wm), breite * 0.2, hoehe + 1.6, -tiefe * 0.15); }
  if (r() < 0.5) { const m = an(g, new THREE.Mesh(new THREE.PlaneGeometry(3, 1.4), new THREE.MeshStandardMaterial({ color: ["#e85a5a", "#5a8ae8", "#f0c040"][saat % 3], side: THREE.DoubleSide, roughness: 0.8 })), breite * 0.2, 4.4, tiefe / 2 + 0.8); m.rotation.x = -0.5; }
  return g; };
// Wimpelkette: bunte Dreiecke an einer Leine (lokal x von -laenge/2 bis +laenge/2)
export const wimpelkette = ({ laenge = 12, n = 14, farben = ["#e83a5a", "#2a8ae8", "#f2c21a", "#2ab0a8", "#8a5ae8"], durchhang = 0.8 } = {}) => { const g = new THREE.Group();
  const geo = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-0.3, 0, 0), new THREE.Vector3(0.3, 0, 0), new THREE.Vector3(0, -0.75, 0)]); geo.computeVertexNormals();
  const y = t => -Math.sin(t * Math.PI) * durchhang;
  for (let i = 0; i < n; i++) { const t = (i + 0.5) / n; const w = an(g, new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: farben[i % farben.length], side: THREE.DoubleSide, roughness: 0.8 })), -laenge / 2 + t * laenge, y(t), 0); }
  const pts = []; for (let i = 0; i <= 32; i++) { const t = i / 32; pts.push(new THREE.Vector3(-laenge / 2 + t * laenge, y(t), 0)); } g.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: "#3a2a1a" }))); return g; };
// Fackel mit weicher Flamme (leuchtet, wiegt sich langsam: userData.flamme.scale pro Bild sanft ändern, nie flackern)
export const fackel = ({ hoehe = 4.5, stand = true } = {}) => { const g = new THREE.Group(), em = metall("#6a4a2a");
  if (stand) { an(g, zyl(0.12, 0.18, hoehe, em, 10), 0, hoehe / 2, 0); an(g, zyl(0.6, 0.6, 0.12, em, 16), 0, 0.06, 0); }
  an(g, zyl(0.55, 0.25, 0.5, metall("#b8862a"), 16), 0, hoehe + 0.2, 0);
  const fl = new THREE.Group(); fl.position.y = hoehe + 0.45; g.add(fl);
  const f1 = an(fl, new THREE.Mesh(new THREE.SphereGeometry(0.45, 16, 12), leucht(3.2, 2.2, 0.6)), 0, 0.35, 0); f1.scale.set(1, 1.9, 1);
  const f2 = an(fl, new THREE.Mesh(new THREE.SphereGeometry(0.28, 12, 10), leucht(3.6, 3.2, 1.8)), 0, 0.3, 0); f2.scale.set(1, 1.6, 1);
  g.userData.flamme = fl; return g; };
export const krug = ({ farbe = "#d8603a", groesse = 1 } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.75); const k = an(g, kugel(0.7, m, 18), 0, 0.75, 0); k.scale.set(1, 1.1, 1);
  an(g, zyl(0.32, 0.42, 0.45, m, 16), 0, 1.6, 0); an(g, zyl(0.42, 0.42, 0.1, m, 16), 0, 1.85, 0); an(g, zyl(0.4, 0.4, 0.1, mat(new THREE.Color(farbe).multiplyScalar(0.55), 0.7), 18), 0, 1.05, 0).scale.set(1.62, 1, 1.62); g.scale.setScalar(groesse); return g; };
export const palme = ({ hoehe = 9, saat = 2 } = {}) => { const g = new THREE.Group(), r = zufall(saat), sm = mat("#9a7a4a", 0.85), bm = mat("#3aa84a", 0.8);
  let p = new THREE.Vector3(0, 0, 0); const neig = 0.06 + r() * 0.08; for (let i = 0; i < 8; i++) { const s = an(g, zyl(0.32 - i * 0.02, 0.36 - i * 0.02, hoehe / 8, sm, 8), p.x, p.y + hoehe / 16, 0); s.rotation.z = -neig; p = new THREE.Vector3(p.x + Math.sin(neig) * hoehe / 8, p.y + Math.cos(neig) * hoehe / 8, 0); }
  for (let i = 0; i < 11; i++) { const a = i / 11 * Math.PI * 2 + r() * 0.2; const b = new THREE.Group(); b.position.copy(p); b.rotation.y = a; g.add(b); for (let k = 0; k < 3; k++) { const bl = an(b, rb(1.1 - k * 0.2, 0.08, 1.8, 0.04, k % 2 ? bm : mat("#2e9a3e", 0.8)), 0, -0.1 - k * 0.55, 0.9 + k * 1.5); bl.rotation.x = 0.2 + k * 0.32; } } an(g, kugel(0.5, mat("#7a5a2a", 0.8), 10), p.x, p.y - 0.3, 0); return g; };
export const pyramide = ({ groesse = 60, farbe = "#e0b878" } = {}) => { const g = new THREE.Group(); const p = an(g, new THREE.Mesh(new THREE.ConeGeometry(groesse * 0.75, groesse, 4, 1), new THREE.MeshStandardMaterial({ color: farbe, roughness: 0.95, flatShading: true })), 0, groesse / 2, 0); p.rotation.y = Math.PI / 4; return g; };
export const glocke = ({ farbe = "#d08a3a" } = {}) => { const g = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: farbe, metalness: 0.35, roughness: 0.35, side: THREE.DoubleSide });
  const pts = [[0.01, 2.35], [0.45, 2.32], [0.68, 2.15], [0.74, 1.8], [0.78, 1.3], [0.9, 0.8], [1.1, 0.38], [1.36, 0.1], [1.42, 0.0], [1.3, 0.04]].map(([x, y]) => new THREE.Vector2(x, y));
  an(g, new THREE.Mesh(new THREE.LatheGeometry(pts, 40), m)); an(g, kugel(0.24, m, 12), 0, 0.15, 0); an(g, zyl(0.04, 0.04, 2, m, 6), 0, 1.1, 0); an(g, new THREE.Mesh(new THREE.TorusGeometry(0.25, 0.08, 8, 16), m), 0, 2.5, 0);
  g.userData.schwingen = g; return g; };
// Thron mit hoher Lehne, Gold und Türkis
export const thron = ({ gold = "#e8b830", stein = "#2ab0a8" } = {}) => { const g = new THREE.Group(), gm = new THREE.MeshStandardMaterial({ color: gold, metalness: 0.8, roughness: 0.3 }), sm = mat(stein, 0.4);
  for (let i = 0; i < 4; i++) an(g, bx(9 - i * 1.4, 0.6, 6 - i * 0.8, mat("#d8b878", 0.8)), 0, 0.3 + i * 0.6, 0);
  an(g, rb(3, 1.2, 2.6, 0.1, gm), 0, 3.3, 0); an(g, rb(3.2, 6, 0.6, 0.15, gm), 0, 6.5, -1.1); an(g, rb(2.2, 4.6, 0.2, 0.1, sm), 0, 6.5, -0.75);
  for (const sx of [-1, 1]) { an(g, rb(0.5, 1.6, 2.6, 0.1, gm), sx * 1.6, 4.2, 0); an(g, kugel(0.35, sm, 12), sx * 1.6, 5.1, 1.0); }
  an(g, kugel(0.7, gm, 16), 0, 9.6, -1.1).scale.set(1.4, 0.8, 0.5); return g; };
// Krone auf Sockel (Leuchten optional); als Kopfschmuck: figur({ krone: true })
export const krone = ({ gold = "#f0c030", leuchtet = true } = {}) => { const g = new THREE.Group(), gm = new THREE.MeshStandardMaterial({ color: gold, metalness: 0.85, roughness: 0.25, emissive: leuchtet ? gold : "#000", emissiveIntensity: leuchtet ? 0.25 : 0 });
  an(g, zyl(0.8, 0.8, 0.45, gm, 24), 0, 0.22, 0); for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; const z = an(g, new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.6, 4), gm), Math.cos(a) * 0.72, 0.7, Math.sin(a) * 0.72); an(g, kugel(0.1, leucht(0.4, 2.2, 2.4), 8), Math.cos(a) * 0.82, 0.3, Math.sin(a) * 0.82); } return g; };
export const sockel = ({ farbe = "#2a3a6a" } = {}) => { const g = new THREE.Group(); an(g, rb(2.4, 3, 2.4, 0.08, mat(farbe, 0.5)), 0, 1.5, 0); an(g, rb(2.8, 0.3, 2.8, 0.05, new THREE.MeshStandardMaterial({ color: "#e8b830", metalness: 0.8, roughness: 0.3 })), 0, 3.1, 0); return g; };
// Steinwächter (kniend, leuchtende Augen) – viele davon über steinwaechterReihen() in alltag.js
export const steinwaechter = ({ stein = "#5a4a42", band = "#2ac8a8", ohren = false } = {}) => { const g = new THREE.Group(), sm = mat(stein, 0.85), bm = mat(band, 0.5);
  an(g, rb(2.2, 2.4, 1.4, 0.15, sm), 0, 2.6, 0); an(g, bx(2.25, 0.6, 1.45, bm), 0, 3.4, 0.01); const k = an(g, rb(1.5, 1.5, 1.4, 0.15, sm), 0, 4.6, 0.1);
  for (const sx of [-0.35, 0.35]) an(g, bx(0.32, 0.14, 0.05, leucht(1.2, 3, 3.2)), sx, 4.75, 0.82);
  if (ohren) for (const sx of [-0.45, 0.45]) an(g, bx(0.3, 1.0, 0.25, sm), sx, 5.8, 0);
  for (const sx of [-1, 1]) { an(g, rb(0.7, 2.2, 0.8, 0.1, sm), sx * 1.45, 2.6, 0.3); an(g, rb(0.8, 0.9, 2.2, 0.1, sm), sx * 0.55, 0.45, 0.6); }
  an(g, rb(2.6, 0.5, 3, 0.05, new THREE.MeshStandardMaterial({ color: "#c8962a", metalness: 0.6, roughness: 0.4 })), 0, -0.05, 0.3); return g; };
// Riesen-Wächter: großes, schlankes Steinwesen mit Goldbändern, leuchtenden Augen und Stab (eigenes Wesen). groesse 1 ≈ 22 m
export const riesenWaechter = ({ stein = "#1a1e30", gold = "#e8b830", augen = [3.2, 2.6, 0.6], groesse = 1 } = {}) => { const g = new THREE.Group(), sm = mat(stein, 0.5), gm = new THREE.MeshStandardMaterial({ color: gold, metalness: 0.8, roughness: 0.3 });
  for (const sx of [-1, 1]) { an(g, rb(1.6, 8, 1.8, 0.2, sm), sx * 1.3, 4, 0); for (let i = 0; i < 3; i++) an(g, bx(1.7, 0.3, 1.9, gm), sx * 1.3, 2 + i * 2.4, 0); }
  an(g, rb(4.6, 3, 2.6, 0.2, gm), 0, 9.2, 0); an(g, rb(5.2, 6, 2.6, 0.3, sm), 0, 12.5, 0); for (let i = 0; i < 4; i++) an(g, bx(5.3, 0.3, 2.7, gm), 0, 10.5 + i * 1.5, 0);
  an(g, rb(7.4, 1.2, 3.0, 0.3, gm), 0, 15.2, 0);
  for (const sx of [-1, 1]) { const arm = an(g, rb(1.3, 7, 1.4, 0.2, sm), sx * 3.5, 12.2, 0.3); for (let i = 0; i < 2; i++) an(g, bx(1.4, 0.3, 1.5, gm), sx * 3.5, 10 + i * 2.2, 0.3); }
  const kopf = new THREE.Group(); kopf.position.set(0, 16.6, 0); g.add(kopf); an(kopf, rb(2.6, 2.4, 2.6, 0.3, sm), 0, 1.2, 0); 
  for (const sx of [-0.65, 0.65]) an(kopf, bx(0.7, 0.3, 0.1, leucht(...augen)), sx, 1.4, 1.32);
  for (let i = -2; i <= 2; i++) { const k = an(kopf, rb(0.5, 1.6 - Math.abs(i) * 0.3, 0.3, 0.12, gm), i * 0.5, 3.0 - Math.abs(i) * 0.15, -0.2); k.rotation.z = -i * 0.25; }   // Kamm aus Goldplatten (eigenes Wesen)
  an(kopf, bx(2.7, 0.35, 2.7, gm), 0, 2.2, 0);
  const stab = an(g, zyl(0.25, 0.25, 22, gm, 12), 4.6, 11, 1.4); an(g, kugel(0.8, leucht(...augen), 16), 4.6, 22.3, 1.4);
  g.userData = { kopf }; g.scale.setScalar(groesse); return g; };

// ---------- Reich und arm, Himmel und All (Vergleich 24.11.: „je reicher, desto höher das Haus“) ----------
// 3D-Wolke aus weichen Kugeln (fester Zufall); groesse 1 ≈ 30 m breit
export const wolke = ({ groesse = 1, saat = 3, farbe = "#ffffff" } = {}) => { const g = new THREE.Group(), r = zufall(saat), m = new THREE.MeshStandardMaterial({ color: farbe, roughness: 1, emissive: "#c8d8f0", emissiveIntensity: 0.25 });
  for (let i = 0; i < 14; i++) { const a = r() * Math.PI * 2, d = r() * 10; an(g, kugel(5 + r() * 5, m, 18), Math.cos(a) * d * 1.4, 2 + r() * 4 - d * 0.2, Math.sin(a) * d * 0.7); }
  g.scale.setScalar(groesse); return g; };
const glasTurmTex = (() => { let t = null; return () => t || (t = tex(128, 128, (x, w, h) => { x.fillStyle = "#e8f2fa"; x.fillRect(0, 0, w, h); x.fillStyle = "#4a9ae8"; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) x.fillRect(i * 32 + 4, j * 32 + 5, 24, 22); x.fillStyle = "rgba(255,255,255,0.35)"; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) x.fillRect(i * 32 + 6, j * 32 + 7, 8, 18); }, [2, 10])); })();
// Himmelshaus: dünne Stelze bis in große Höhe, oben eine Plattform mit Villa, Palmen und Pool-Becken
export const himmelshaus = ({ hoehe = 220, farbe = "#f4f6fa", glas = "#6ab0f0", saat = 2 } = {}) => { const g = new THREE.Group(), r = zufall(saat), wm = mat(farbe, 0.5), gm = new THREE.MeshPhysicalMaterial({ color: glas, roughness: 0.1, clearcoat: 1, emissive: "#2a5a9a", emissiveIntensity: 0.2 });
  const ft = glasTurmTex(); const st = new THREE.MeshStandardMaterial({ map: ft.clone(), roughness: 0.25, metalness: 0.1, emissive: "#4a7ab8", emissiveIntensity: 0.15 }); st.map.repeat.set(2, Math.round(hoehe / 6)); st.map.needsUpdate = true;
  const breite = 7 + r() * 4; an(g, bx(breite, hoehe, breite, st), 0, hoehe / 2, 0); for (const sx of [-1, 1]) for (const sz of [-1, 1]) an(g, bx(0.4, hoehe, 0.4, mat("#e8b830", 0.4, 0.5)), sx * breite / 2, hoehe / 2, sz * breite / 2);
  const top = new THREE.Group(); top.position.y = hoehe; g.add(top); an(top, rb(26, 2, 26, 0.5, wm), 0, 0, 0); an(top, bx(23, 0.1, 23, mat("#e8eef4", 0.3)), 0, 1.05, 0);
  const villa = an(top, rb(14, 7, 10, 0.3, wm), -3, 4.6, -5); for (let i = 0; i < 3; i++) an(top, bx(3.6, 4, 0.15, gm), -8 + i * 5, 4.8, 0.05);
  const pool = an(top, bx(10, 0.3, 6, new THREE.MeshPhysicalMaterial({ color: "#3ac0f0", roughness: 0.05, clearcoat: 1, emissive: "#1a6a9a", emissiveIntensity: 0.3 })), 5, 1.15, 7);
  for (let i = 0; i < 4; i++) { const p = palme({ hoehe: 6 + r() * 3, saat: saat * 7 + i }); p.position.set(-10 + r() * 20, 1, 8 + r() * 3); p.scale.setScalar(0.7); top.add(p); }
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; an(top, kugel(0.5, leucht(2.4, 2.4, 2.2), 8), Math.cos(a) * 11, -1.2, Math.sin(a) * 11); }
  g.userData.oben = top; return g; };
// Bretterbude (arm): schiefe Bretter, Wellblechdach, Nummernschild
export const bretterbude = ({ holz = "#7a5232", dach = "#8a929a", saat = 5 } = {}) => { const g = new THREE.Group(), r = zufall(saat);
  for (let i = 0; i < 7; i++) { const b = an(g, bx(0.85, 4.4 + r() * 0.6, 0.18, mat(new THREE.Color(holz).multiplyScalar(0.8 + r() * 0.35), 0.9)), -2.6 + i * 0.86, 2.2, 2); b.rotation.z = (r() - 0.5) * 0.06; }
  an(g, bx(6, 4.6, 0.2, mat(holz, 0.9)), 0, 2.3, -2); for (const sx of [-1, 1]) an(g, bx(0.2, 4.6, 4, mat(holz, 0.9)), sx * 3, 2.3, 0);
  const d = an(g, new THREE.Mesh(new THREE.BoxGeometry(6.8, 0.12, 5, 12, 1, 1), new THREE.MeshStandardMaterial({ color: dach, metalness: 0.5, roughness: 0.5 })), 0, 4.8, 0.2); d.rotation.x = -0.12;
  an(g, bx(1.6, 3, 0.1, mat("#4a3020", 0.9)), 0.8, 1.5, 2.12); an(g, bx(1, 0.5, 0.05, mat("#f0f0f0")), -1.6, 3.6, 2.15); return g; };
// Müllberg: Haufen aus Säcken, Kisten, Reifen (fester Zufall)
export const muellberg = ({ groesse = 1, saat = 8 } = {}) => { const g = new THREE.Group(), r = zufall(saat);
  an(g, kugel(1, mat("#6a5a48", 1), 16), 0, 0, 0).scale.set(6.5, 1.8, 5);
  for (let i = 0; i < 40; i++) { const a = r() * Math.PI * 2, d = Math.sqrt(r()) * 5.5, y = 1.8 * Math.sqrt(Math.max(0, 1 - (d / 6.3) ** 2)) + 0.35; const t = r();
    const o = t < 0.4 ? kugel(0.8 + r() * 0.4, mat(["#2a2a30", "#3a4a3a", "#4a3a2a"][i % 3], 0.6), 10) : t < 0.7 ? bx(1 + r(), 0.8 + r() * 0.6, 1 + r(), mat(["#b8864a", "#8a8a8a", "#c83a3a", "#3a6ac8"][i % 4], 0.8)) : new THREE.Mesh(new THREE.TorusGeometry(0.6, 0.25, 8, 16), mat("#18181c", 0.7));
    an(g, o, Math.cos(a) * d * 1.0, y, Math.sin(a) * d * 0.78); o.rotation.set(r() * 3, r() * 3, r() * 3); }
  g.scale.setScalar(groesse); return g; };
export const leiter = ({ hoehe = 6, schief = 0.06 } = {}) => { const g = new THREE.Group(), m = mat("#a87a4a", 0.85); for (const sx of [-0.5, 0.5]) an(g, bx(0.15, hoehe, 0.15, m), sx, hoehe / 2, 0);
  for (let y = 0.5; y < hoehe; y += 0.6) { const s = an(g, bx(1.0, 0.1, 0.12, m), 0, y, 0); if (y > hoehe * 0.6 && y < hoehe * 0.72) s.visible = false; } g.rotation.z = schief; return g; };   // eine Sprosse fehlt (kaputt)
// Pool mit Wasser, Rand, Schwimmring und Ball
export const pool = ({ breite = 10, laenge = 16 } = {}) => { const g = new THREE.Group(); an(g, rb(breite + 1.6, 0.8, laenge + 1.6, 0.2, mat("#f4f4f4", 0.4)), 0, 0.4, 0);
  an(g, bx(breite, 0.2, laenge, new THREE.MeshPhysicalMaterial({ color: "#3ac8f0", roughness: 0.05, clearcoat: 1, emissive: "#1a7aaa", emissiveIntensity: 0.35 })), 0, 0.72, 0);
  an(g, new THREE.Mesh(new THREE.TorusGeometry(0.9, 0.35, 12, 24), plastik("#f2c21a")), 1.5, 0.9, 2).rotation.x = Math.PI / 2; an(g, kugel(0.5, plastik("#e84a6a"), 14), -2, 1.1, -3); return g; };
// Glasaufzug: Röhre mit Goldrahmen und Kabine (userData.kabine.position.y bewegen)
export const glasaufzug = ({ hoehe = 30 } = {}) => { const g = new THREE.Group(), gold = new THREE.MeshStandardMaterial({ color: "#e8b830", metalness: 0.8, roughness: 0.3 });
  an(g, new THREE.Mesh(new THREE.CylinderGeometry(2.2, 2.2, hoehe, 24, 1, true), new THREE.MeshPhysicalMaterial({ color: "#cfe8ff", roughness: 0.05, transparent: true, opacity: 0.25, side: THREE.DoubleSide })), 0, hoehe / 2, 0);
  for (let y = 0; y <= hoehe; y += hoehe / 6) an(g, new THREE.Mesh(new THREE.TorusGeometry(2.25, 0.12, 8, 28), gold), 0, y, 0).rotation.x = Math.PI / 2;
  const k = new THREE.Group(); g.add(k); an(k, zyl(2, 2, 0.3, gold, 24), 0, 0.15, 0); an(k, zyl(2, 2, 0.2, gold, 24), 0, 5.2, 0); g.userData.kabine = k; return g; };
// Absperrung: zwei Pfosten mit roter Kordel
export const absperrung = ({ breite = 5 } = {}) => { const g = new THREE.Group(), gold = new THREE.MeshStandardMaterial({ color: "#e8b830", metalness: 0.8, roughness: 0.3 });
  for (const sx of [-1, 1]) { an(g, zyl(0.12, 0.12, 2.4, gold, 10), sx * breite / 2, 1.2, 0); an(g, zyl(0.45, 0.5, 0.2, gold, 16), sx * breite / 2, 0.1, 0); an(g, kugel(0.2, gold, 10), sx * breite / 2, 2.45, 0); }
  const kurve = new THREE.QuadraticBezierCurve3(new THREE.Vector3(-breite / 2, 2.2, 0), new THREE.Vector3(0, 1.4, 0), new THREE.Vector3(breite / 2, 2.2, 0)); an(g, new THREE.Mesh(new THREE.TubeGeometry(kurve, 20, 0.08, 8), mat("#c81a2a", 0.6))); return g; };
// Goldvilla mit Diamantfenstern, Säulen, Kuppel
export const goldvilla = ({ breite = 40 } = {}) => { const g = new THREE.Group(), gold = new THREE.MeshStandardMaterial({ color: "#f0c030", metalness: 0.7, roughness: 0.3 }), weiss = mat("#fbfaf6", 0.4);
  const dia = new THREE.MeshPhysicalMaterial({ color: "#e8f8ff", roughness: 0.02, clearcoat: 1, emissive: "#a8d8ff", emissiveIntensity: 0.5 });
  an(g, bx(breite, 16, 24, gold), 0, 8, 0); an(g, bx(breite + 1, 1, 25, weiss), 0, 16.5, 0);
  for (let st = 0; st < 2; st++) for (let i = 0; i < 8; i++) { const d = an(g, new THREE.Mesh(new THREE.OctahedronGeometry(1.4, 0), dia), -breite / 2 + 3 + i * (breite - 6) / 7, 5 + st * 7, 12.1); d.scale.set(1, 1.3, 0.3); }
  for (let i = 0; i < 6; i++) an(g, zyl(0.8, 0.9, 16, weiss, 16), -12.5 + i * 5, 8, 14);
  an(g, new THREE.Mesh(new THREE.SphereGeometry(7, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), gold), 0, 17, 0); for (const sx of [-1, 1]) { an(g, zyl(1.6, 1.6, 10, gold, 16), sx * (breite / 2 - 2), 21, 0); an(g, new THREE.Mesh(new THREE.ConeGeometry(2, 4, 16), gold), sx * (breite / 2 - 2), 28, 0); }
  an(g, bx(6, 9, 0.3, mat("#c8962a", 0.4, 0.6)), 0, 4.5, 12.2); return g; };
export const goldschluessel = ({ groesse = 1 } = {}) => { const g = new THREE.Group(), gold = new THREE.MeshStandardMaterial({ color: "#f0c030", metalness: 0.85, roughness: 0.2, emissive: "#f0c030", emissiveIntensity: 0.2 });
  an(g, new THREE.Mesh(new THREE.TorusGeometry(0.45, 0.14, 10, 24), gold), -0.9, 0, 0); an(g, zyl(0.1, 0.1, 1.6, gold, 10), 0.3, 0, 0).rotation.z = Math.PI / 2; for (const x of [0.8, 1.05]) an(g, bx(0.12, 0.35, 0.12, gold), x, -0.2, 0); g.scale.setScalar(groesse); return g; };
// Weltraum-Turmspitze: Turm mit Ringen, darüber Teller-Plattform mit Glaskuppel (für die Weltall-Kulisse)
export const tellerhaus = ({ farbe = "#2a4ab8" } = {}) => { const g = new THREE.Group(), fm = mat(farbe, 0.4, 0.3), weiss = mat("#f4f4f8", 0.4), gold = new THREE.MeshStandardMaterial({ color: "#e8b830", metalness: 0.8, roughness: 0.3 });
  an(g, zyl(4, 5, 60, weiss, 24), 0, 30, 0); for (let y = 6; y < 60; y += 10) an(g, zyl(5.2, 5.2, 1, gold, 24), 0, y, 0);
  an(g, zyl(16, 6, 4, fm, 32), 0, 62, 0); an(g, zyl(16.5, 16.5, 0.8, gold, 32), 0, 64, 0);
  an(g, new THREE.Mesh(new THREE.SphereGeometry(9, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshPhysicalMaterial({ color: "#cfe8ff", roughness: 0.05, transparent: true, opacity: 0.35 })), 0, 64.4, 0);
  for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; an(g, kugel(0.9, leucht(0.6, 2.6, 2.4), 10), Math.cos(a) * 12, 60.2, Math.sin(a) * 12); } return g; };

// ---------- Schule, Turnhalle, Krankenhaus (Vergleich 24.11.: „erstes Wort = Superkraft“) ----------
export const spind = ({ farbe = "#2ab08a", n = 1 } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.45, 0.3), d = mat(new THREE.Color(farbe).multiplyScalar(0.8), 0.45, 0.3);
  for (let i = 0; i < n; i++) { const x = i * 1.62; an(g, bx(1.6, 6, 1.6, m), x, 3, 0); an(g, bx(1.45, 5.7, 0.06, d), x, 3, 0.81); for (let k = 0; k < 4; k++) an(g, bx(0.9, 0.08, 0.04, mat("#1a3a30", 0.6)), x, 5.3 - k * 0.18, 0.85); an(g, bx(0.12, 0.5, 0.08, metall("#c8ccd4")), x + 0.5, 3, 0.86); }
  return g; };
export const tribuene = ({ breite = 24, reihen = 5, farben = ["#2a3a6a", "#c8c8d0"] } = {}) => { const g = new THREE.Group(); for (let i = 0; i < reihen; i++) { an(g, bx(breite, 0.5, 1.6, mat(farben[i % 2], 0.6)), 0, 0.8 + i * 0.9, -i * 1.6); an(g, bx(breite, 0.8 + i * 0.9, 0.2, mat("#3a3a44", 0.7)), 0, (0.8 + i * 0.9) / 2, -i * 1.6 + 0.7); } return g; };
export const krankenwagen = ({ groesse = 1.7 } = {}) => { const g = new THREE.Group(), w = plastik("#fbfbfb"), r = plastik("#e02a2a");
  an(g, rb(2.4, 2.6, 4.4, 0.2, w), 0, 1.75, -0.8); an(g, rb(2.3, 1.8, 1.8, 0.2, w), 0, 1.35, 2.2); an(g, bx(2.42, 0.3, 4.42, r), 0, 1.6, -0.8);
  for (const sx of [-1, 1]) { an(g, bx(0.05, 0.9, 0.3, r), sx * 1.22, 2.3, -0.8); an(g, bx(0.05, 0.3, 0.9, r), sx * 1.22, 2.3, -0.8); }
  an(g, bx(2.0, 0.9, 0.05, new THREE.MeshPhysicalMaterial({ color: "#2a3a4a", roughness: 0.05, clearcoat: 1 })), 0, 1.8, 3.11); for (const [x, z] of [[-1, 2.2], [1, 2.2], [-1, -1.8], [1, -1.8]]) { const rd = an(g, zyl(0.45, 0.45, 0.35, mat("#141418"), 18), x, 0.45, z); rd.rotation.z = Math.PI / 2; }
  for (const sx of [-0.5, 0.5]) an(g, bx(0.4, 0.2, 0.3, sx < 0 ? leucht(2.6, 0.3, 0.2) : leucht(0.3, 0.6, 2.8)), sx, 3.15, -0.8); g.scale.setScalar(groesse); return g; };
export const krankenbett = ({ decke = "#9ad0e8" } = {}) => { const g = new THREE.Group(), em = metall("#c8ccd4"); an(g, rb(3.4, 0.4, 6.6, 0.1, em), 0, 1.6, 0);
  an(g, rb(3.2, 0.6, 6.4, 0.25, mat("#f4f6f8", 0.8)), 0, 2.1, 0); an(g, rb(3.0, 0.5, 4.2, 0.25, mat(decke, 0.85)), 0, 2.4, -0.9); an(g, rb(2.2, 0.5, 1.3, 0.25, mat("#ffffff", 0.9)), 0, 2.55, 2.4);
  for (const z of [-3.2, 3.2]) an(g, bx(3.4, 1.8, 0.15, em), 0, 2.2, z); for (const [x, z] of [[-1.5, -3], [1.5, -3], [-1.5, 3], [1.5, 3]]) an(g, zyl(0.08, 0.08, 1.4, em, 8), x, 0.7, z); return g; };
// Herzmonitor: Bildschirm mit Herzlinie (userData.zeichne(t) für die laufende Linie)
export const herzmonitor = () => { const g = new THREE.Group(); an(g, zyl(0.08, 0.08, 4.4, metall(), 8), 0, 2.2, 0); an(g, rb(1.8, 1.3, 0.4, 0.08, plastik("#e8e8ec")), 0, 4.6, 0.2);
  const c = document.createElement("canvas"); c.width = 256; c.height = 160; const x = c.getContext("2d"); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const sch = an(g, new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.0), new THREE.MeshBasicMaterial({ map: t, color: new THREE.Color(1.6, 1.6, 1.6) })), 0, 4.6, 0.41);
  g.userData.zeichne = (zeit = 0) => { x.fillStyle = "#06120c"; x.fillRect(0, 0, 256, 160); x.strokeStyle = "#3aff7a"; x.lineWidth = 4; x.beginPath(); for (let i = 0; i <= 256; i += 4) { const p = ((i / 256) * 2 + zeit * 1.2) % 1; const y = p > 0.45 && p < 0.5 ? 30 : p > 0.5 && p < 0.55 ? 130 : 80; i ? x.lineTo(i, y) : x.moveTo(i, y); } x.stroke(); t.needsUpdate = true; };
  g.userData.zeichne(0); return g; };
export const babybett = () => { const g = new THREE.Group(), m = mat("#f8f6f0", 0.6); an(g, bx(4, 0.3, 2.4, m), 0, 1.4, 0); an(g, rb(3.8, 0.4, 2.2, 0.15, mat("#e8f0f8", 0.9)), 0, 1.75, 0);
  for (const z of [-1.15, 1.15]) for (let i = 0; i <= 12; i++) an(g, zyl(0.05, 0.05, 1.8, m, 6), -1.9 + i * 0.317, 2.2, z); for (const x of [-2, 2]) for (let i = 0; i <= 7; i++) an(g, zyl(0.05, 0.05, 1.8, m, 6), x, 2.2, -1.1 + i * 0.31);
  for (const z of [-1.15, 1.15]) an(g, bx(4.1, 0.12, 0.12, m), 0, 3.1, z); for (const [x, z] of [[-2, -1.15], [2, -1.15], [-2, 1.15], [2, 1.15]]) an(g, bx(0.15, 3.2, 0.15, m), x, 1.6, z); return g; };

// ---------- Achterbahn, Torte, Kinderwagen (Vergleich 24.11.: „Nur noch 1 Tag“) ----------
// Achterbahn: Schienenstück mit Hügel und Stützen + Wagen (userData.wagen, userData.kurve für Fahrt: kurve.getPointAt(u))
export const achterbahn = ({ laenge = 60, hoehe = 18, farbe = "#e83a3a" } = {}) => { const g = new THREE.Group(), sm = mat(farbe, 0.4, 0.4), st = metall("#f0f0f4");
  const pts = []; for (let i = 0; i <= 40; i++) { const u = i / 40, x = -laenge / 2 + u * laenge; pts.push(new THREE.Vector3(x, 2 + Math.max(0, Math.sin(u * Math.PI * 1.6)) * hoehe + Math.max(0, Math.sin(u * Math.PI * 3.2 - 1)) * hoehe * 0.3, Math.sin(u * Math.PI * 2) * 4)); }
  const kurve = new THREE.CatmullRomCurve3(pts); for (const off of [-0.7, 0.7]) { const ks = new THREE.CatmullRomCurve3(pts.map(p => p.clone().add(new THREE.Vector3(0, 0, off)))); an(g, new THREE.Mesh(new THREE.TubeGeometry(ks, 160, 0.16, 8), sm)); }
  for (let i = 0; i <= 80; i++) { const p = kurve.getPointAt(i / 80); an(g, bx(0.25, 0.12, 1.7, mat("#5a5a62", 0.6)), p.x, p.y - 0.1, p.z); }
  for (let i = 1; i < 14; i++) { const p = kurve.getPointAt(i / 14); if (p.y > 3) an(g, zyl(0.25, 0.3, p.y, st, 8), p.x, p.y / 2, p.z); }
  const wagen = new THREE.Group(); g.add(wagen); an(wagen, rb(2.6, 1.1, 1.8, 0.3, plastik("#2a6ae8")), 0, 0.7, 0); an(wagen, rb(0.4, 1.2, 1.8, 0.15, plastik("#2a6ae8")), -1.1, 1.3, 0);
  for (const [x, z] of [[-0.9, -0.7], [0.9, -0.7], [-0.9, 0.7], [0.9, 0.7]]) an(wagen, kugel(0.25, plastik("#f2c21a"), 10), x, 0.2, z);
  const setze = (u) => { const p = kurve.getPointAt(u), tg = kurve.getTangentAt(u); wagen.position.copy(p).add(new THREE.Vector3(0, 0.3, 0)); wagen.lookAt(p.clone().add(new THREE.Vector3(tg.z, 0, -tg.x))); wagen.rotateY(Math.PI / 2); };
  setze(0.3); g.userData = { wagen, kurve, setze }; return g; };
// Geburtstagstorte mit Kerzen (sanfte Flammen) und Schrift oben (userData.schrift(text))
export const torte = ({ text = "ALLES GUTE", farbe = "#f8c8d8", stufen = 2 } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.6), creme = mat("#ffffff", 0.5);
  for (let i = 0; i < stufen; i++) { const r = 1.6 - i * 0.45; an(g, zyl(r, r, 0.9, m, 32), 0, 0.45 + i * 0.9, 0); for (let k = 0; k < 16; k++) { const a = k / 16 * Math.PI * 2; an(g, kugel(0.13, creme, 8), Math.cos(a) * r, 0.9 + i * 0.9, Math.sin(a) * r); } }
  const top = stufen * 0.9; const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const schrift = (txt) => { x.fillStyle = farbe; x.fillRect(0, 0, 256, 256); x.fillStyle = "#c83a6a"; let fs = 70; x.font = `900 ${fs}px 'Inter Display', sans-serif`; while (x.measureText(txt).width > 210 && fs > 20) { fs -= 4; x.font = `900 ${fs}px 'Inter Display', sans-serif`; } x.textAlign = "center"; x.textBaseline = "middle"; txt.split("|").forEach((z, i, a) => x.fillText(z, 128, 128 + (i - (a.length - 1) / 2) * fs)); t.needsUpdate = true; };
  schrift(text); const rt = 1.6 - (stufen - 1) * 0.45; const d = an(g, new THREE.Mesh(new THREE.CircleGeometry(rt * 0.98, 32), new THREE.MeshStandardMaterial({ map: t, roughness: 0.6 })), 0, top + 0.01, 0); d.rotation.x = -Math.PI / 2;
  for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; const k = an(g, zyl(0.06, 0.06, 0.6, mat(["#5ab8f0", "#f2c21a", "#e85a8a"][i % 3], 0.5), 8), Math.cos(a) * rt * 0.75, top + 0.3, Math.sin(a) * rt * 0.75); an(g, kugel(0.09, leucht(3, 2.2, 0.8), 8), k.position.x, top + 0.68, k.position.z).scale.set(1, 1.6, 1); }
  g.userData.schrift = schrift; return g; };
export const kinderwagen = ({ farbe = "#c87ab8" } = {}) => { const g = new THREE.Group(), m = plastik(farbe), em = metall("#c8ccd4");
  an(g, rb(1.4, 1.0, 2.2, 0.35, m), 0, 1.5, 0); const verdeck = an(g, new THREE.Mesh(new THREE.SphereGeometry(0.75, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshPhysicalMaterial({ color: farbe, roughness: 0.4, clearcoat: 0.5, side: THREE.DoubleSide })), 0, 1.95, -0.55); verdeck.rotation.x = -1.2; verdeck.scale.set(0.95, 1.1, 1);
  for (const [x, z] of [[-0.7, -0.8], [0.7, -0.8], [-0.7, 0.8], [0.7, 0.8]]) { const r = an(g, new THREE.Mesh(new THREE.TorusGeometry(0.35, 0.08, 8, 18), mat("#1a1a1e", 0.6)), x, 0.4, z); r.rotation.y = Math.PI / 2; }
  an(g, bx(1.4, 0.08, 0.08, em), 0, 2.6, 1.4); for (const sx of [-0.65, 0.65]) an(g, bx(0.06, 1.4, 0.06, em), sx, 2.0, 1.2).rotation.x = -0.4; return g; };

// ---------- Pech und Glück (Vergleich 24.11.: „bezahlt fürs Pech“) ----------
// Laden mit Glühbirnen-Rahmen (Lotto, Kino, Spielhalle): leuchtende Punkte um Schild und Fenster
export const gluehbirnenladen = ({ name = "LOTTO", wand = "#7a3ae8", breite = 14 } = {}) => { const g = laden({ name, wand, markise: ["#ffffff", "#2a6ae8"], breite }); const lm = leucht(3, 2.6, 1.4);
  const im = new THREE.InstancedMesh(new THREE.SphereGeometry(0.16, 8, 6), lm, 120); const m = new THREE.Matrix4(); let n = 0;
  const kante = (x0, y0, x1, y1, k) => { for (let i = 0; i <= k; i++) { m.makeTranslation(x0 + (x1 - x0) * i / k, y0 + (y1 - y0) * i / k, 0.25); im.setMatrixAt(n++, m); } };
  const bw = breite * 0.72, by = 7.6, bh = breite * 0.16; kante(-bw / 2, by - bh / 2, bw / 2, by - bh / 2, 22); kante(-bw / 2, by + bh / 2, bw / 2, by + bh / 2, 22); kante(-bw / 2, by - bh / 2, -bw / 2, by + bh / 2, 4); kante(bw / 2, by - bh / 2, bw / 2, by + bh / 2, 4);
  kante(-breite / 2 + 0.3, 0.6, -breite / 2 + 0.3, 5, 10); kante(breite / 2 - 0.3, 0.6, breite / 2 - 0.3, 5, 10); im.count = n; g.add(im); return g; };
export const limousine = ({ farbe = "#111116", groesse = 1.7 } = {}) => { const g = new THREE.Group(), lack = new THREE.MeshPhysicalMaterial({ color: farbe, roughness: 0.15, metalness: 0.4, clearcoat: 1 }), glas = new THREE.MeshPhysicalMaterial({ color: "#1a2430", roughness: 0.05, clearcoat: 1 });
  an(g, rb(2.1, 0.75, 8, 0.25, lack), 0, 0.7, 0); an(g, rb(1.8, 0.6, 5.4, 0.25, lack), 0, 1.3, -0.4); for (const sx of [-1, 1]) an(g, bx(0.05, 0.4, 5.0, glas), sx * 0.91, 1.35, -0.4);
  for (const [x, z] of [[-0.95, 2.8], [0.95, 2.8], [-0.95, -2.9], [0.95, -2.9]]) { const rd = an(g, zyl(0.42, 0.42, 0.36, mat("#141418"), 18), x, 0.42, z); rd.rotation.z = Math.PI / 2; an(g, zyl(0.24, 0.24, 0.38, metall("#d8dce4"), 12), x, 0.42, z).rotation.z = Math.PI / 2; }
  for (const sx of [-0.7, 0.7]) { an(g, bx(0.45, 0.12, 0.05, leucht(2, 1.95, 1.7)), sx, 0.75, 4.01); an(g, bx(0.45, 0.1, 0.05, leucht(2.4, 0.25, 0.15)), sx, 0.78, -4.01); } an(g, bx(1.2, 0.4, 0.05, metall("#c8ccd4")), 0, 0.55, 4.02); g.scale.setScalar(groesse); return g; };
// breite/laenge (29.11.): größere Liege, damit eine liegende Figur ganz darauf passt (nichts ragt über den Rand, Issue #46). Kopfende bleibt bei z = −1.7.
export const liegestuhl = ({ farbe = "#3ab0e8", breite = 1.6, laenge = 4 } = {}) => { const g = new THREE.Group(), st = new THREE.MeshStandardMaterial({ map: streifenTex("#ffffff", farbe, 8, true), roughness: 0.8 }), fm = mat("#f4f4f4", 0.4);
  const liege = an(g, bx(breite, 0.12, laenge, st), 0, 1.0, 0.3 + (laenge - 4) / 2); const lehne = an(g, bx(breite, 0.12, 2, st), 0, 1.75, -2.2); lehne.rotation.x = 0.85; const fx = breite / 2 - 0.05, fz = 2.1 + (laenge - 4);
  for (const [x, z] of [[-fx, -1.4], [fx, -1.4], [-fx, fz], [fx, fz]]) an(g, bx(0.12, 1.0, 0.12, fm), x, 0.5, z); return g; };

// Liste für Katalog und Vorschau (Name → Bau-Funktion mit Standardwerten)
// ---------- Buntes Reihenhaus (Vergleich 24.11.: Kleinstadt der Vorbild-Videos) ----------
// Pastellfarbene Stadthäuser mit 2–4 Stockwerken. Fassade als gezeichnete Textur (Fenster mit weißem Rahmen, Glanz, Fensterbank),
// dazu echtes Gesims, Sockel, Tür mit Vordach und auf Wunsch ein Laden mit gestreifter Markise. Front nach +z. Wenig Meshes → schnell.
const FASSADE = new Map();
const fassadeTex = (wand, stock, breite, laden, saat) => { const k = [wand, stock, breite, laden, saat].join(); if (FASSADE.has(k)) return FASSADE.get(k);
  const H = stock * 4.4, px = 40, w = Math.round(breite * px), h = Math.round(H * px), r = zufall(saat + 7);
  const t = tex(w, h, (x) => { x.fillStyle = wand; x.fillRect(0, 0, w, h);
    const hell = (a) => { x.globalAlpha = a; x.fillStyle = "#ffffff"; }; hell(0.10); for (let st = 1; st < stock; st++) x.fillRect(0, h - st * 4.4 * px - 6, w, 10); x.globalAlpha = 1;
    const n = Math.max(2, Math.round(breite / 4)), fw = 1.7 * px, fh = 2.3 * px, laeden = !!laden, art = r() < 0.5;
    for (let st = laeden ? 1 : 0; st < stock; st++) for (let i = 0; i < n; i++) { if (!laeden && st === 0 && i === Math.floor(n / 2)) continue;
      const cx = (i + 0.5) * w / n, cy = h - (st * 4.4 + 2.5) * px;
      x.fillStyle = "rgba(0,0,0,0.12)"; x.fillRect(cx - fw / 2 - 6, cy - fh / 2 - 2, fw + 12, fh + 14);
      const gr = x.createLinearGradient(cx - fw / 2, cy - fh / 2, cx + fw / 2, cy + fh / 2); gr.addColorStop(0, "#cfeaff"); gr.addColorStop(0.5, "#7fb8e8"); gr.addColorStop(1, "#5a90c8");
      x.fillStyle = "#ffffff"; x.fillRect(cx - fw / 2 - 8, cy - fh / 2 - 8, fw + 16, fh + 16); x.fillStyle = gr; x.fillRect(cx - fw / 2, cy - fh / 2, fw, fh);
      x.globalAlpha = 0.45; x.fillStyle = "#ffffff"; x.beginPath(); x.moveTo(cx - fw / 2, cy - fh * 0.1); x.lineTo(cx - fw * 0.1, cy - fh / 2); x.lineTo(cx + fw * 0.12, cy - fh / 2); x.lineTo(cx - fw / 2, cy + fh * 0.18); x.fill(); x.globalAlpha = 1;
      x.fillStyle = "#ffffff"; x.fillRect(cx - 4, cy - fh / 2, 8, fh); x.fillRect(cx - fw / 2, cy - 4, fw, 8);
      x.fillStyle = "#f4f2ec"; x.fillRect(cx - fw / 2 - 14, cy + fh / 2 + 6, fw + 28, 12);
      if (art && st > 0) { x.fillStyle = "rgba(0,0,0,0.18)"; x.fillRect(cx - fw / 2 - 30, cy - fh / 2 - 8, 18, fh + 16); x.fillRect(cx + fw / 2 + 12, cy - fh / 2 - 8, 18, fh + 16); } }
    if (laeden) { const sw = w * 0.62, sh = 2.9 * px, sx = w * 0.06, sy = h - 0.5 * px - sh; x.fillStyle = "#ffffff"; x.fillRect(sx - 8, sy - 8, sw + 16, sh + 16);
      const gr = x.createLinearGradient(sx, sy, sx + sw, sy + sh); gr.addColorStop(0, "#d8f0ff"); gr.addColorStop(1, "#6aa0d0"); x.fillStyle = gr; x.fillRect(sx, sy, sw, sh);
      x.fillStyle = "rgba(255,255,255,0.35)"; for (let i = 1; i < 3; i++) x.fillRect(sx + i * sw / 3 - 3, sy, 6, sh);
      x.fillStyle = "#ffffff"; x.font = `900 ${Math.round(px * 0.9)}px 'Inter Display', Inter, sans-serif`; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(laden, w / 2, h - 3.95 * px); }
    x.fillStyle = "rgba(0,0,0,0.10)"; x.fillRect(0, h - 0.45 * px, w, 0.45 * px); });
  FASSADE.set(k, t); return t; };
const WANDMAT = new Map(); const wandMat = (c) => { if (!WANDMAT.has(c)) WANDMAT.set(c, mat(c, 0.85)); return WANDMAT.get(c); };
export const reihenhaus = ({ wand = "#9ad8c8", stock = 3, breite = 12, tiefe = 12, laden = null, markise = ["#ffffff", "#2ab08a"], tuer = "#2a7a4a", dach = "flach", saat = 3 } = {}) => {
  const g = new THREE.Group(), H = stock * 4.4, wm = wandMat(wand), front = new THREE.MeshStandardMaterial({ map: fassadeTex(wand, stock, breite, laden, saat), roughness: 0.8 });
  an(g, new THREE.Mesh(new THREE.BoxGeometry(breite, H, tiefe), [wm, wm, wm, wm, front, wm]), 0, H / 2, 0);
  const weiss = mat("#f6f4ee", 0.6); an(g, bx(breite + 0.5, 0.7, tiefe + 0.5, weiss), 0, H + 0.1, 0); an(g, bx(breite + 0.2, 0.5, 0.5, weiss), 0, 4.4, tiefe / 2 + 0.2);
  if (dach === "giebel") { const d = new THREE.Shape(); d.moveTo(-breite / 2 - 0.4, 0); d.lineTo(0, breite * 0.32); d.lineTo(breite / 2 + 0.4, 0); d.lineTo(-breite / 2 - 0.4, 0);
    const dg = new THREE.ExtrudeGeometry(d, { depth: tiefe + 0.8, bevelEnabled: false }); dg.translate(0, 0, -(tiefe + 0.8) / 2); an(g, new THREE.Mesh(dg, mat(["#c8503a", "#3a4a6a", "#6a3a3a"][saat % 3], 0.7)), 0, H + 0.4, 0); }
  else if (zufall(saat)() < 0.5) an(g, bx(breite * 0.3, 1.6, 0.4, weiss), 0, H + 1.1, tiefe / 2 - 0.2);   // Giebel-Aufsatz
  an(g, bx(breite, 0.6, 0.3, mat("#d8d2c4", 0.8)), 0, 0.3, tiefe / 2 + 0.1);
  if (laden) { const tx = breite * 0.37; an(g, bx(2.2, 3.8, 0.3, mat(tuer, 0.6)), tx, 1.9, tiefe / 2 + 0.05);
    const ms = new THREE.Mesh(new THREE.PlaneGeometry(breite * 0.96, 2.4), new THREE.MeshStandardMaterial({ map: streifenTex(markise[0], markise[1], 10), roughness: 0.8, side: THREE.DoubleSide }));
    ms.position.set(0, 4.0, tiefe / 2 + 1.0); ms.rotation.x = -Math.PI / 2 + 0.55; g.add(ms); MARKISEN.push(ms);
    const sb = new THREE.Mesh(new THREE.PlaneGeometry(breite * 0.96, 0.45), new THREE.MeshStandardMaterial({ map: streifenTex(markise[0], markise[1], 10), roughness: 0.8, side: THREE.DoubleSide })); sb.position.set(0, 2.78, tiefe / 2 + 2.05); g.add(sb); MARKISEN.push(sb); }
  else { an(g, bx(2.2, 3.8, 0.3, mat(tuer, 0.6)), 0, 1.9, tiefe / 2 + 0.05); an(g, kugel(0.14, metall("#e8c040"), 8), 0.7, 1.9, tiefe / 2 + 0.25);
    an(g, bx(3.2, 0.2, 1.4, weiss), 0, 4.0, tiefe / 2 + 0.7); an(g, bx(3.0, 0.3, 1.6, mat("#d8d2c4")), 0, 0.15, tiefe / 2 + 0.8); }
  if (stock >= 3 && zufall(saat + 3)() < 0.5) { const bk = an(g, bx(breite * 0.45, 0.25, 1.4, weiss), 0, 2 * 4.4 + 0.3, tiefe / 2 + 0.7); for (let i = 0; i < 7; i++) an(g, bx(0.12, 1.1, 0.12, weiss), -breite * 0.21 + i * breite * 0.07, 2 * 4.4 + 0.95, tiefe / 2 + 1.35); an(g, bx(breite * 0.45, 0.15, 0.15, weiss), 0, 2 * 4.4 + 1.5, tiefe / 2 + 1.35); }
  return g; };
// Pastell-Hochhaus für die Skyline hinter der Kleinstadt (Glasbänder)
const GLAS = tex(64, 256, (x, w, h) => { x.fillStyle = "#bfe2f4"; x.fillRect(0, 0, w, h); for (let i = 0; i < 32; i++) { x.fillStyle = i % 2 ? "#9ccce8" : "#e2f4fc"; x.fillRect(0, i * 8, w, 5); } }, [1, 1]);
export const glasturm = ({ breite = 16, hoehe = 70, farbe = "#a8d8f0" } = {}) => { const g = new THREE.Group(); const m = new THREE.MeshStandardMaterial({ map: GLAS, color: farbe, roughness: 0.25, metalness: 0.2 });
  const b = an(g, bx(breite, hoehe, breite, m), 0, hoehe / 2, 0); an(g, bx(breite + 0.6, 1.2, breite + 0.6, mat("#f4f8fa", 0.5)), 0, hoehe + 0.6, 0); return g; };

// Brötchen auf Teller (Folge 2, 24.11.): Frühstück, kann angeknabbert verschwinden (.visible); userData.broetchen = nur das Brötchen
export const broetchen = ({ teller = "#ffffff", farbe = "#d8944a" } = {}) => { const g = new THREE.Group();
  an(g, zyl(0.62, 0.55, 0.07, plastik(teller), 28), 0, 0.035, 0);
  const b = new THREE.Group(); const k = an(b, kugel(0.42, mat(farbe, 0.75), 24), 0, 0.26, 0); k.scale.set(1.25, 0.62, 0.85);
  const schnitt = an(b, rb(0.07, 0.06, 0.62, 0.03, mat("#f0d8a8", 0.8)), 0, 0.5, 0); schnitt.rotation.z = 0.1;
  for (const [x, z] of [[-0.18, 0.08], [0.12, -0.1], [0.25, 0.12], [-0.05, -0.2]]) an(b, kugel(0.035, mat("#f4ecd8", 0.6), 8), x, 0.49, z);
  g.add(b); g.userData.broetchen = b; return g; };

// ---------- Sterne für gute Taten (24.11., Vorrat 03 „Das leere Glas“) ----------
const sternGeo = (r = 0.5, tiefe = 0.18) => { const f = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r; i ? f.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : f.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); }
  const g = new THREE.ExtrudeGeometry(f, { depth: tiefe, bevelEnabled: true, bevelThickness: 0.05, bevelSize: 0.05, bevelSegments: 2 }); g.center(); return g; };
const STERN_MAT = new THREE.MeshBasicMaterial({ color: new THREE.Color(1.0, 0.72, 0.06), toneMapped: false });
const STERN_GLAS_MAT = new THREE.MeshStandardMaterial({ color: "#ffc21a", emissive: "#ffa000", emissiveIntensity: 0.55, roughness: 0.35, metalness: 0.2 });
// einzelner leuchtender Stern (fliegt z. B. ins Glas); userData.halo = weicher Schein
export const stern = ({ groesse = 1 } = {}) => { const g = new THREE.Group(); an(g, new THREE.Mesh(sternGeo(0.5), STERN_MAT));
  const halo = an(g, new THREE.Mesh(new THREE.CircleGeometry(1.0, 32), new THREE.MeshBasicMaterial({ color: "#ffc83a", transparent: true, opacity: 0.18, depthWrite: false }))); halo.position.z = -0.12; g.userData.halo = halo; g.scale.setScalar(groesse); return g; };
// Glas mit Sternen; userData.setze(n) zeigt n Sterne (0 … max), feste Lage je Stern (flackerfrei). brett: kleine Fensterbank darunter
export const sternglas = ({ max = 60, brett = false, etikett = "", n = 24, sprung = false } = {}) => {
  const g = new THREE.Group(), H = 1.5, R = 0.62, y0 = brett ? 0.16 : 0;
  if (brett) an(g, rb(1.9, 0.16, 1.1, 0.04, mat("#f4f0e8", 0.6)), 0, 0.08, 0);
  const glas = new THREE.MeshStandardMaterial({ color: "#cfe8ff", roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.4, depthWrite: false }), rand = mat("#eef8ff", 0.2);
  const k = an(g, zyl(R, R * 0.92, H, glas, 28), 0, y0 + H / 2, 0); k.renderOrder = 2;
  an(g, zyl(R * 0.98, R * 0.98, 0.04, glas, 28), 0, y0 + 0.02, 0);
  an(g, zyl(R * 0.82, R * 0.82, 0.12, glas, 28), 0, y0 + H + 0.03, 0);
  for (const yy of [y0 + 0.03, y0 + H - 0.02]) an(g, new THREE.Mesh(new THREE.TorusGeometry(R + 0.005, 0.03, 8, 40).rotateX(Math.PI / 2), rand), 0, yy, 0);   // helle Ränder, damit das Glas vor hellem Grund sichtbar bleibt
  for (const a of [-0.9, -0.55]) { const gl = an(g, bx(0.06, H * 0.8, 0.02, new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.5, depthWrite: false })), Math.sin(a) * (R + 0.01), y0 + H * 0.5, Math.cos(a) * (R + 0.01)); gl.rotation.y = a; }   // Glanzstreifen
  an(g, zyl(R * 0.86, R * 0.86, 0.22, mat("#c8784a", 0.5), 28), 0, y0 + H + 0.17, 0);                    // Korkdeckel
  if (etikett) { const t = tex(256, 128, (x, w, h) => { x.fillStyle = "#fff8e8"; x.fillRect(0, 0, w, h); x.fillStyle = "#3a2a1a"; x.font = "900 64px 'Inter Display', sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(etikett, w / 2, h / 2 + 4); });
    const e = an(g, new THREE.Mesh(new THREE.CylinderGeometry(R + 0.01, R + 0.01, 0.42, 28, 1, true, -0.8, 1.6), new THREE.MeshStandardMaterial({ map: t, roughness: 0.8 })), 0, y0 + H * 0.62, 0); e.rotation.y = Math.PI / 2 - 0.0; }
  if (sprung) { const sm = new THREE.MeshBasicMaterial({ color: "#ffffff" }), pts = [[0.05, 0.25], [0.18, 0.5], [0.02, 0.72], [0.2, 0.95], [0.08, 1.15]];
    for (let i = 0; i < pts.length - 1; i++) { const [a0, h0] = pts[i], [a1, h1] = pts[i + 1], l = Math.hypot((a1 - a0) * R, h1 - h0); const st = an(g, bx(0.035, l, 0.02, sm), Math.sin((a0 + a1) / 2) * (R + 0.012), y0 + (h0 + h1) / 2, Math.cos((a0 + a1) / 2) * (R + 0.012)); st.rotation.set(0, (a0 + a1) / 2, Math.atan2((a1 - a0) * R, h1 - h0) * -1); }
    g.userData.klebeband = an(g, new THREE.Mesh(new THREE.CylinderGeometry(R + 0.02, R + 0.02, 0.18, 28, 1, true, -0.5, 1.0), new THREE.MeshStandardMaterial({ color: "#f4ecc8", roughness: 0.6, transparent: true, opacity: 0.85 })), 0, y0 + 0.7, 0); g.userData.klebeband.visible = false; }
  const r = zufall(17), geo = sternGeo(0.12, 0.05), sterne = [];
  for (let i = 0; i < max; i++) { const lage = Math.floor(i / 9), a = r() * Math.PI * 2, d = Math.sqrt(r()) * (R - 0.16);
    const m = an(g, new THREE.Mesh(geo, STERN_GLAS_MAT), Math.cos(a) * d, y0 + 0.12 + lage * 0.1 + r() * 0.05, Math.sin(a) * d); m.rotation.set(r() * 3, r() * 3, r() * 3); m.visible = false; sterne.push(m); }
  const schein = an(g, new THREE.Mesh(new THREE.SphereGeometry(R * 1.25, 20, 14), new THREE.MeshBasicMaterial({ color: "#ffd84a", transparent: true, opacity: 0, depthWrite: false })), 0, y0 + H * 0.4, 0);
  g.userData.setze = (n) => { n = Math.max(0, Math.min(max, Math.round(n))); sterne.forEach((m, i) => m.visible = i < n); schein.material.opacity = Math.min(0.05, n * 0.002); };
  g.userData.oben = () => g.localToWorld(new THREE.Vector3(0, y0 + H + 0.4, 0));
  g.userData.setze(n); return g; };

// Besen des Hausmeisters (Stiel entlang +y, Borsten unten); in der Hand: an handPos setzen
export const besen = ({ stiel = "#c8864a", borsten = "#e8c860" } = {}) => { const g = new THREE.Group(); an(g, zyl(0.07, 0.07, 4.2, mat(stiel, 0.6), 10), 0, 2.4, 0);
  an(g, rb(1.3, 0.3, 0.4, 0.08, mat("#8a5a32", 0.6)), 0, 0.42, 0); an(g, rb(1.4, 0.38, 0.36, 0.06, mat(borsten, 0.9)), 0, 0.12, 0); return g; };
// Koffer mit Griff und Rollen (Vorrat 04, 24.11.); Griff oben, zum Ziehen an handPos setzen
export const koffer = ({ farbe = "#c83a3a", groesse = 1 } = {}) => { const g = new THREE.Group(), km = plastik(farbe);
  an(g, rb(1.5, 2.0, 0.8, 0.14, km), 0, 1.25, 0); for (const x of [-0.4, 0, 0.4]) an(g, bx(0.08, 1.8, 0.84, mat(new THREE.Color(farbe).multiplyScalar(0.8), 0.5)), x, 1.25, 0);
  for (const x of [-0.25, 0.25]) an(g, zyl(0.05, 0.05, 0.7, metall(), 8), x, 2.6, 0); an(g, rb(0.62, 0.1, 0.12, 0.04, metall("#2a2a2e")), 0, 2.95, 0);
  for (const x of [-0.55, 0.55]) { const r = an(g, zyl(0.13, 0.13, 0.12, mat("#1a1a1e", 0.6), 14), x, 0.13, 0.28); r.rotation.z = Math.PI / 2; }
  an(g, rb(0.5, 0.35, 0.03, 0.04, mat("#f4ecd8", 0.7)), 0.35, 1.7, 0.41); g.scale.setScalar(groesse); return g; };
// ---------- Random-Folge (Vorrat 05, 24.11.): Rakete, Startrampe, Grill, Trampolin, Lieferroller, Flugzeug ----------
// Rakete (eigene Form, kein echtes Vorbild): weißer Rumpf, rote Spitze und Flossen, Fenster, Düse. userData.flamme (Gruppe, .visible/.scale), Spitze bei y = hoehe
export const rakete = ({ hoehe = 16, farbe = "#f4f4f4", akzent = "#e83a3a" } = {}) => { const g = new THREE.Group(), R = hoehe * 0.09, km = plastik(farbe), am = plastik(akzent);
  an(g, zyl(R, R * 1.05, hoehe * 0.62, km, 28), 0, hoehe * 0.12 + hoehe * 0.31, 0);
  an(g, new THREE.Mesh(new THREE.ConeGeometry(R, hoehe * 0.26, 28), am), 0, hoehe * 0.74 + hoehe * 0.13, 0);
  an(g, zyl(R * 1.01, R * 1.01, hoehe * 0.05, am, 28), 0, hoehe * 0.6, 0);
  an(g, zyl(R * 0.75, R * 0.95, hoehe * 0.12, metall("#5a5a62"), 20), 0, hoehe * 0.06, 0);
  for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2, fl = an(g, rb(0.18, hoehe * 0.22, R * 1.4, 0.05, am), Math.sin(a) * R * 1.45, hoehe * 0.17, Math.cos(a) * R * 1.45); fl.rotation.y = a; }
  const fe = an(g, zyl(R * 0.36, R * 0.36, 0.12, mat("#3a4a5e", 0.2), 20), 0, hoehe * 0.5, R * 0.98); fe.rotation.x = Math.PI / 2; an(g, new THREE.Mesh(new THREE.TorusGeometry(R * 0.38, 0.07, 8, 24), metall()), 0, hoehe * 0.5, R * 1.02);
  const fl = new THREE.Group(); g.add(fl); const f1 = an(fl, new THREE.Mesh(new THREE.ConeGeometry(R * 0.8, hoehe * 0.35, 18), leucht(3.4, 1.8, 0.4)), 0, -hoehe * 0.17, 0); f1.rotation.x = Math.PI;
  const f2 = an(fl, new THREE.Mesh(new THREE.ConeGeometry(R * 0.45, hoehe * 0.22, 14), leucht(3.8, 3.4, 2.0)), 0, -hoehe * 0.1, 0); f2.rotation.x = Math.PI; fl.visible = false; g.userData.flamme = fl; return g; };
// Startrampe: Betonplatte mit gelben Streifen, Gitterturm, Arm
export const startrampe = ({ groesse = 1 } = {}) => { const g = new THREE.Group(), st = metall("#c8c8cc"), rot = plastik("#e85a3a");
  an(g, bx(26, 1.2, 26, mat("#9a9aa0", 0.9)), 0, 0.6, 0); for (const s of [-1, 1]) an(g, bx(26, 0.05, 0.8, mat("#f2c21a", 0.6)), 0, 1.23, s * 12);
  for (let y = 0; y < 26; y += 3) { an(g, bx(4, 0.25, 0.25, st), -9, 1.2 + y, -2); an(g, bx(4, 0.25, 0.25, st), -9, 1.2 + y, 2); an(g, bx(0.25, 0.25, 4, st), -11, 1.2 + y, 0); an(g, bx(0.25, 0.25, 4, st), -7, 1.2 + y, 0); }
  for (const [x, z] of [[-11, -2], [-11, 2], [-7, -2], [-7, 2]]) an(g, bx(0.4, 27, 0.4, rot), x, 14.7, z);
  an(g, bx(6, 0.5, 0.8, rot), -4, 20, 0); g.scale.setScalar(groesse); return g; };
// Kugelgrill auf drei Beinen; userData.feuer (Glut + Flammen, .visible), userData.deckel
export const grill = ({ farbe = "#1e1e22" } = {}) => { const g = new THREE.Group(), km = new THREE.MeshPhysicalMaterial({ color: farbe, roughness: 0.35, clearcoat: 0.6 });
  const sch = an(g, new THREE.Mesh(new THREE.SphereGeometry(1.0, 24, 12, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), km), 0, 2.4, 0); sch.material.side = THREE.DoubleSide;
  for (let i = 0; i < 3; i++) { const a = i * Math.PI * 2 / 3, b = an(g, zyl(0.06, 0.06, 2.3, metall("#8a8a90"), 8), Math.sin(a) * 0.55, 1.1, Math.cos(a) * 0.55); b.rotation.set(Math.cos(a) * 0.22, 0, -Math.sin(a) * 0.22); }
  an(g, new THREE.Mesh(new THREE.TorusGeometry(0.98, 0.04, 6, 32).rotateX(Math.PI / 2), metall()), 0, 2.38, 0);
  for (let i = -3; i <= 3; i++) an(g, bx(1.9 * Math.cos(Math.asin(i / 3.6)), 0.03, 0.03, metall()), 0, 2.36, i * 0.27);
  const fe = new THREE.Group(); fe.position.y = 2.0; g.add(fe); for (let i = 0; i < 7; i++) an(fe, kugel(0.18, leucht(2.6, 0.9, 0.2), 10), Math.cos(i * 2.4) * 0.45, 0.02, Math.sin(i * 2.4) * 0.45);
  for (let i = 0; i < 4; i++) { const f = an(fe, new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.9, 10), leucht(3.4, 2.0, 0.5)), Math.cos(i * 1.6) * 0.3, 0.7, Math.sin(i * 1.6) * 0.3); f.scale.set(1, 1 + i * 0.15, 1); }
  fe.visible = false; g.userData.feuer = fe;
  const de = an(g, new THREE.Mesh(new THREE.SphereGeometry(1.0, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), km), 0, 2.4, 0); de.visible = false; g.userData.deckel = de;
  for (const x of [-0.35, 0, 0.35]) { const w = an(g, zyl(0.11, 0.11, 0.9, mat("#c8603a", 0.5), 10), x, 2.48, 0); w.rotation.x = Math.PI / 2; }      // Würstchen
  return g; };
// Trampolin; userData.matte (Delle: scale.y bzw. position.y), Durchmesser ~5 m
export const trampolin = ({ farbe = "#2a8ae8", d = 5 } = {}) => { const g = new THREE.Group(), r = d / 2;
  an(g, new THREE.Mesh(new THREE.TorusGeometry(r, 0.22, 10, 40).rotateX(Math.PI / 2), plastik(farbe)), 0, 1.4, 0);
  const m = an(g, zyl(r - 0.15, r - 0.15, 0.06, mat("#1a1a1e", 0.8), 40), 0, 1.38, 0); g.userData.matte = m;
  for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; an(g, zyl(0.08, 0.08, 1.4, metall("#8a8a90"), 8), Math.cos(a) * r, 0.7, Math.sin(a) * r); }
  return g; };
// Lieferroller mit Thermobox (ohne Marke); Fahrer setzt man mit sitz: 1 auf y ≈ 1.3
export const roller = ({ farbe = "#f2a21a", box = "#f26a1a" } = {}) => { const g = new THREE.Group(), km = plastik(farbe);
  for (const z of [-1.0, 1.0]) { const r = an(g, new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.16, 10, 24), mat("#1a1a1e", 0.7)), 0, 0.55, z); r.rotation.y = Math.PI / 2; }
  an(g, rb(0.7, 0.35, 2.0, 0.12, km), 0, 0.85, 0); an(g, rb(0.7, 0.7, 0.9, 0.2, km), 0, 1.15, -0.6); an(g, rb(0.6, 0.18, 1.0, 0.08, mat("#2a2a2e", 0.6)), 0, 1.55, -0.4);
  const st = an(g, zyl(0.07, 0.07, 1.6, metall(), 8), 0, 1.5, 0.95); st.rotation.x = -0.25; an(g, bx(1.1, 0.08, 0.08, metall("#2a2a2e")), 0, 2.25, 1.15);
  an(g, rb(1.1, 1.0, 1.0, 0.1, plastik(box)), 0, 2.1, -1.0); an(g, bx(0.6, 0.06, 0.02, mat("#ffffff")), 0, 2.15, -0.49);
  return g; };
// Passagierflugzeug (eigene schlichte Form), Nase in +z
export const flugzeug = ({ farbe = "#f4f4f4", akzent = "#2a6ae8" } = {}) => { const g = new THREE.Group(), km = plastik(farbe), am = plastik(akzent);
  const r = an(g, zyl(1.6, 1.6, 22, km, 24), 0, 0, 0); r.rotation.x = Math.PI / 2; const n = an(g, kugel(1.6, km, 24), 0, 0, 11); n.scale.set(1, 1, 1.6);
  const h = an(g, new THREE.Mesh(new THREE.ConeGeometry(1.6, 5, 24), km), 0, 0.3, -13.5); h.rotation.x = -Math.PI / 2;
  an(g, rb(26, 0.35, 4.5, 0.15, km), 0, -0.5, 0); an(g, rb(9, 0.3, 2.4, 0.12, km), 0, 0.6, -14); const lw = an(g, rb(0.35, 5, 3.2, 0.12, am), 0, 3.0, -14.2); lw.rotation.x = 0.3;
  for (const x of [-6, 6]) { const tw = an(g, zyl(0.8, 0.7, 3, metall("#c8c8cc"), 16), x, -1.4, 1); tw.rotation.x = Math.PI / 2; }
  an(g, bx(0.05, 0.5, 18, am), 1.61, 0.3, 0); an(g, bx(0.05, 0.5, 18, am), -1.61, 0.3, 0);
  for (let i = 0; i < 14; i++) for (const s of [-1, 1]) an(g, bx(0.06, 0.35, 0.5, mat("#2a3a4e", 0.2)), s * 1.6, 0.9, -8 + i * 1.3);
  return g; };
// Werkstattwagen (25.11., Folge 3): Papas Arbeitsauto vom Kraftwerk – orange, Rundumleuchte (userData.leuchte), Schriftzug an beiden Seiten
// kasten/schrift (26.11., Folge 4): Farbe des Kastens und der Schrift, z. B. schwarzer Schattenfänger { farbe: "#1a1a22", kasten: "#141418", schrift: "#7aff5a", text: "SCHATTENFÄNGER" }
export const werkstattwagen = ({ farbe = "#f07a1a", text = "KRAFTWERK", groesse = 1.7, kasten = "#f4f2ee", schrift = null } = {}) => { const g = new THREE.Group(), k = plastik(farbe), w = plastik(kasten);
  an(g, rb(2.5, 2.7, 4.6, 0.2, w), 0, 1.85, -1.0); an(g, rb(2.4, 1.9, 1.9, 0.25, k), 0, 1.4, 2.3); an(g, bx(2.52, 0.45, 4.62, k), 0, 1.15, -1.0);
  const st = tex(512, 128, (x, cw, ch) => { x.clearRect(0, 0, cw, ch); x.fillStyle = schrift ?? farbe; x.font = "900 86px 'Inter Display', Inter, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(text, cw / 2, ch / 2 + 4, cw - 40); });
  for (const sx of [-1, 1]) { const p = an(g, new THREE.Mesh(new THREE.PlaneGeometry(3.8, 0.95), new THREE.MeshStandardMaterial({ map: st, transparent: true, roughness: 0.5 })), sx * 1.262, 2.25, -1.0); p.rotation.y = sx * Math.PI / 2; }
  for (const sx of [-1, 1]) for (let i = 0; i < 5; i++) an(g, bx(0.04, 0.22, 0.42, plastik(i % 2 ? "#f4f2ee" : "#e83a2a")), sx * 1.27, 0.75, -3.0 + i * 0.42);
  an(g, bx(2.1, 0.95, 0.05, new THREE.MeshPhysicalMaterial({ color: "#2a3a4a", roughness: 0.05, clearcoat: 1 })), 0, 1.95, 3.26);
  for (const sx of [-1, 1]) an(g, bx(0.05, 0.8, 1.2, new THREE.MeshPhysicalMaterial({ color: "#2a3a4a", roughness: 0.05, clearcoat: 1 })), sx * 1.21, 1.9, 2.3);
  for (const [x, z] of [[-1.05, 2.3], [1.05, 2.3], [-1.05, -2.2], [1.05, -2.2]]) { const rd = an(g, zyl(0.5, 0.5, 0.38, mat("#141418"), 18), x, 0.5, z); rd.rotation.z = Math.PI / 2; const fe = an(g, zyl(0.24, 0.24, 0.4, metall("#c8ccd4"), 12), x * 1.01, 0.5, z); fe.rotation.z = Math.PI / 2; }
  for (const sx of [-0.8, 0.8]) an(g, bx(0.5, 0.26, 0.08, leucht(3.2, 3.0, 2.4)), sx, 1.25, 3.27);
  for (const sx of [-0.9, 0.9]) an(g, bx(0.4, 0.3, 0.08, leucht(2.4, 0.2, 0.15)), sx, 1.5, -3.32);
  an(g, bx(1.6, 0.12, 0.8, metall("#5a5e68")), 0, 3.25, 2.0);
  g.userData.leuchte = an(g, kugel(0.26, leucht(3.4, 1.4, 0.1), 14), 0, 3.5, 2.0); g.scale.setScalar(groesse); return g; };
// Kühlschrank mit Tür (26.11., Folge 4): userData.setze(0 zu … 1 offen), Tür schwenkt nach vorn auf (Scharnier rechts), Innenlicht userData.licht (an, wenn offen),
// Fächer userData.faecher (Platz für Essen/Schatten), Innenraum ab lokal y 0.4 … 4.8, Tiefe z −0.8 … 0.8.
export const kuehlschrank = ({ farbe = "#f2f4f8", breite = 2.2, hoehe = 5.2, tiefe = 2.0, voll = false } = {}) => { const g = new THREE.Group(), k = plastik(farbe);
  const innen = new THREE.MeshStandardMaterial({ color: "#eef6ff", roughness: 0.5, emissive: "#cfe6ff", emissiveIntensity: 0.35 });
  an(g, bx(breite, hoehe, 0.12, k), 0, hoehe / 2, -tiefe / 2 + 0.06); for (const sx of [-1, 1]) an(g, bx(0.12, hoehe, tiefe, k), sx * (breite / 2 - 0.06), hoehe / 2, 0);
  an(g, bx(breite, 0.14, tiefe, k), 0, hoehe - 0.07, 0); an(g, bx(breite, 0.35, tiefe, k), 0, 0.18, 0);
  an(g, bx(breite - 0.26, hoehe - 0.55, 0.04, innen), 0, hoehe / 2 + 0.1, -tiefe / 2 + 0.14);
  g.userData.faecher = [];
  for (const y of [1.5, 2.7, 3.9]) { const f = an(g, bx(breite - 0.3, 0.06, tiefe - 0.3, new THREE.MeshPhysicalMaterial({ color: "#dff0ff", roughness: 0.1, transmission: 0.3, clearcoat: 1 })), 0, y, 0); g.userData.faecher.push(f); }
  if (voll) { const z = zufall(7); for (const y of [1.5, 2.7, 3.9]) for (let i = 0; i < 4; i++) an(g, rb(0.3, 0.45 + z() * 0.3, 0.3, 0.06, plastik(["#e84a4a", "#4aa0e8", "#f0c040", "#5ac85a"][i])), -0.65 + i * 0.43, y + 0.3, -0.2 + z() * 0.3); }
  const lampe = an(g, bx(0.5, 0.06, 0.25, leucht(3, 3, 2.8)), 0, hoehe - 0.24, -0.3);
  g.userData.licht = new THREE.PointLight("#e8f4ff", 6, 6, 1.6); g.userData.licht.position.set(0, hoehe - 0.8, 0.6); g.add(g.userData.licht);
  const tuer = new THREE.Group(); tuer.position.set(breite / 2, 0, tiefe / 2); g.add(tuer); g.userData.tuer = tuer;
  an(tuer, rb(breite, hoehe - 0.05, 0.22, 0.1, k), -breite / 2, hoehe / 2, 0.11);
  an(tuer, rb(0.12, 1.6, 0.15, 0.05, metall()), -breite + 0.25, hoehe * 0.62, 0.3);
  for (const y of [1.4, 2.6]) an(tuer, bx(breite - 0.4, 0.3, 0.3, plastik("#dfe8f2")), -breite / 2, y, -0.12);
  g.userData.setze = (offen) => { tuer.rotation.y = 1.6 * offen; g.userData.licht.visible = offen > 0.05; lampe.visible = offen > 0.05; };
  g.userData.setze(0); return g; };
// Bauhelm zum In-der-Hand-Halten (26.11., Folge 4), Öffnung nach unten; umgedreht halten: rotation.x = Math.PI. Größe passt zu einer Figur skala 1.1.
export const helm = ({ farbe = "#f0c020", groesse = 1 } = {}) => { const g = new THREE.Group(), k = plastik(farbe);
  const s = an(g, new THREE.Mesh(new THREE.SphereGeometry(0.8, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshPhysicalMaterial({ color: farbe, roughness: 0.4, clearcoat: 0.5, side: THREE.DoubleSide })), 0, 0, 0); s.scale.set(1, 0.85, 1.05);
  an(g, zyl(0.95, 0.95, 0.08, k, 28), 0, 0, 0.08); an(g, rb(0.18, 0.12, 1.5, 0.05, k), 0, 0.66, 0);
  const innen = an(g, new THREE.Mesh(new THREE.CircleGeometry(0.76, 24).rotateX(Math.PI / 2), mat("#2a2a2e")), 0, 0.02, 0); g.userData.innen = innen;
  g.scale.setScalar(groesse * 1.1); return g; };
// Schranke mit Pförtnerhäuschen (25.11., Folge 3): Tor zum Kraftwerk; userData.arm.rotation.z = 0 (zu) … 1.4 (offen), userData.lampe
export const schranke = ({ laenge = 9, text = "KRAFTWERK" } = {}) => { const g = new THREE.Group(), w = plastik("#f4f2ee"), r = plastik("#e02a2a");
  an(g, rb(0.9, 1.6, 0.9, 0.15, plastik("#f0c020")), 0, 0.8, 0);
  const arm = new THREE.Group(); arm.position.set(0, 1.25, 0); g.add(arm); g.userData.arm = arm;
  for (let i = 0; i < Math.round(laenge / 0.75); i++) an(arm, bx(0.75, 0.22, 0.14, i % 2 ? w : r), 0.6 + i * 0.75, 0, 0);
  g.userData.lampe = an(g, kugel(0.18, leucht(3.2, 0.3, 0.2), 12), 0, 1.75, 0);
  const h = new THREE.Group(); h.position.set(-3.2, 0, 0); g.add(h); an(h, rb(3, 3, 3, 0.15, mat("#d8d4cc", 0.8)), 0, 1.5, 0); an(h, rb(3.4, 0.3, 3.4, 0.1, mat("#3a3e48", 0.6)), 0, 3.15, 0);
  const gl = new THREE.MeshPhysicalMaterial({ color: "#2a3a4a", roughness: 0.05, clearcoat: 1, emissive: "#ffd890", emissiveIntensity: 0.25 });
  for (const [x, z, ry] of [[0, 1.52, 0], [1.52, 0, Math.PI / 2], [0, -1.52, 0]]) { const f = an(h, bx(2.2, 1.2, 0.04, gl), x, 1.9, z); f.rotation.y = ry; }
  const st = tex(512, 128, (x, cw, ch) => { x.fillStyle = "#1a3a6a"; x.fillRect(0, 0, cw, ch); x.fillStyle = "#fff"; x.font = "900 76px 'Inter Display', Inter, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(text, cw / 2, ch / 2 + 4, cw - 30); });
  const sc = an(h, new THREE.Mesh(new THREE.PlaneGeometry(3.2, 0.8), new THREE.MeshStandardMaterial({ map: st, roughness: 0.5, emissive: "#ffffff", emissiveMap: st, emissiveIntensity: 0.4 })), 0, 3.75, 1.2);
  return g; };

// ---------- Dorf-Verteidigung: Waffen-Baukasten (Jonathan 24./25.11., Serie „Die 13. Glocke“) ----------
// Jede Waffe hat userData.duese (Empty an der Mündung, Weltposition = Startpunkt für Strahl/Geschoss).
const raeder = (g, w, z0, z1, r = 0.55, f = "#2a2a30") => { for (const x of [-w / 2, w / 2]) for (const z of [z0, z1]) { const rd = an(g, zyl(r, r, 0.35, mat(f, 0.8), 20), x, r, z); rd.rotation.z = Math.PI / 2; an(g, zyl(r * 0.45, r * 0.45, 0.37, metall("#c8ccd4"), 14), x, r, z).rotation.z = Math.PI / 2; } };
export const wasserwerfer = ({ farbe = "#e83a2a" } = {}) => { const g = new THREE.Group();
  an(g, rb(2.6, 0.5, 3.6, 0.15, mat("#3a3e48", 0.6)), 0, 0.85, 0); raeder(g, 2.7, -1.2, 1.2);
  const tank = an(g, zyl(0.95, 0.95, 2.8, plastik(farbe), 28), 0, 1.95, -0.2); tank.rotation.x = Math.PI / 2;
  for (const z of [-1.3, 0.9]) { const b = an(g, zyl(1.0, 1.0, 0.18, metall("#c8ccd4"), 28), 0, 1.95, z); b.rotation.x = Math.PI / 2; }
  an(g, rb(1.2, 0.3, 0.5, 0.1, mat("#f4f4f4", 0.5)), 0, 1.95, 1.02);   // Schild
  const kopf = new THREE.Group(); kopf.position.set(0, 3.0, 0.6); g.add(kopf); an(kopf, zyl(0.35, 0.45, 0.5, metall("#5a6068"), 16), 0, 0, 0);
  const rohr = an(kopf, zyl(0.16, 0.2, 2.0, metall("#9aa0a8"), 16), 0, 0.15, 1.0); rohr.rotation.x = Math.PI / 2 - 0.15; an(kopf, zyl(0.24, 0.2, 0.3, metall("#e8b830"), 16), 0, 0.3, 2.0).rotation.x = Math.PI / 2 - 0.15;
  const duese = new THREE.Object3D(); duese.position.set(0, 0.32, 2.2); kopf.add(duese);
  const schlauch = an(g, new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.09, 8, 24, Math.PI * 1.3), mat("#2a2a30", 0.7)), 0.9, 2.2, -0.2); schlauch.rotation.y = Math.PI / 2;
  g.userData = { duese, kopf, staerke: 25, art: "Wasser" }; return g; };
export const weihwasserkanone = () => { const g = new THREE.Group(), silber = metall("#d8dce4"), gold = new THREE.MeshStandardMaterial({ color: "#e8b830", metalness: 0.85, roughness: 0.25 });
  an(g, rb(2.4, 0.6, 2.8, 0.15, mat("#5a3a22", 0.7)), 0, 0.8, 0); raeder(g, 2.5, -0.9, 0.9, 0.7, "#4a2e18");
  const kopf = new THREE.Group(); kopf.position.set(0, 1.6, 0); g.add(kopf); const rohr = an(kopf, zyl(0.42, 0.55, 3.2, silber, 24), 0, 0.5, 0.8); rohr.rotation.x = Math.PI / 2 - 0.25;
  for (const z of [-0.4, 0.8, 2.0]) an(kopf, zyl(0.6, 0.6, 0.16, gold, 24), 0, 0.5 + (z - 0.8) * 0.25, z).rotation.x = Math.PI / 2 - 0.25;
  an(kopf, bx(0.14, 0.9, 0.08, gold), 0, 1.1, 0.4); an(kopf, bx(0.55, 0.14, 0.08, gold), 0, 1.25, 0.4);   // Kreuz
  const glimm = an(kopf, new THREE.Mesh(new THREE.CircleGeometry(0.38, 24), leucht(0.6, 0.9, 1.6)), 0, 0.88, 2.42); glimm.rotation.x = -0.25;
  const duese = new THREE.Object3D(); duese.position.set(0, 0.9, 2.5); kopf.add(duese); g.userData = { duese, kopf, glimm, staerke: 30, art: "Heilig" }; return g; };
export const flutlicht = ({ hoehe = 7 } = {}) => { const g = new THREE.Group(), em = metall("#3a3e48");
  an(g, rb(1.6, 0.3, 1.6, 0.1, em), 0, 0.15, 0); an(g, zyl(0.14, 0.18, hoehe, em, 12), 0, hoehe / 2, 0);
  const kopf = new THREE.Group(); kopf.position.set(0, hoehe, 0.3); g.add(kopf); an(kopf, rb(2.4, 1.6, 0.5, 0.1, em), 0, 0, 0);
  const flaeche = an(kopf, bx(2.1, 1.3, 0.05, leucht(3, 2.9, 2.6)), 0, 0, 0.27); for (let i = 1; i < 4; i++) an(kopf, bx(0.04, 1.3, 0.06, em), -1.05 + i * 0.525, 0, 0.3);
  const spot = new THREE.SpotLight("#fff4e0", 0, 60, 0.55, 0.5, 1.2); spot.position.set(0, 0, 0.5); const ziel = new THREE.Object3D(); ziel.position.set(0, -4, 12); kopf.add(spot, ziel); spot.target = ziel;
  g.userData = { kopf, flaeche, spot, duese: flaeche, staerke: 20, art: "Licht" }; return g; };
export const netzwerfer = () => { const g = new THREE.Group(); an(g, rb(1.8, 0.4, 1.8, 0.1, mat("#4a5a3a", 0.7)), 0, 0.2, 0);
  const kopf = new THREE.Group(); kopf.position.set(0, 1.4, 0); g.add(kopf); an(kopf, zyl(0.2, 0.25, 1.4, metall("#5a6068"), 12), 0, -0.6, 0);
  const lauf = an(kopf, zyl(0.5, 0.42, 1.8, mat("#6a7a4a", 0.6), 20), 0, 0.3, 0.5); lauf.rotation.x = Math.PI / 2 - 0.3;
  const netz = new THREE.Mesh(new THREE.SphereGeometry(0.38, 10, 8), new THREE.MeshStandardMaterial({ color: "#e8e0c8", wireframe: true })); netz.position.set(0, 0.55, 1.35); kopf.add(netz);
  const duese = new THREE.Object3D(); duese.position.set(0, 0.6, 1.45); kopf.add(duese); g.userData = { kopf, netz, duese, staerke: 15, art: "Fangen" }; return g; };
export const steinhaufen = ({ n = 9, saat = 4 } = {}) => { const g = new THREE.Group(), r = zufall(saat);
  for (let i = 0; i < n; i++) { const st = an(g, new THREE.Mesh(new THREE.DodecahedronGeometry(0.28 + r() * 0.2, 0), mat(["#8a8a8a", "#7a746c", "#9a948a"][i % 3], 0.95)), (r() - 0.5) * 1.4, 0.25 + (i > 5 ? 0.35 : 0), (r() - 0.5) * 1.4); st.rotation.set(r() * 3, r() * 3, 0); }
  return g; };
// leuchtender Bauplatz für die nächste Waffe (gestrichelter Rahmen + Plus), userData.setze(a) = Leuchtstärke 0..1
export const bauplatz = ({ groesse = 4, farbe = [0.4, 1.4, 2.2] } = {}) => { const g = new THREE.Group(), m = leucht(...farbe); m.transparent = true;
  const n = 6, l = groesse / n; for (let s = 0; s < 4; s++) for (let i = 0; i < n; i += 2) { const st = an(g, bx(l * 0.9, 0.12, 0.28, m), 0, 0.05, 0); const a = -groesse / 2 + (i + 0.5) * l + l * 0.05;
    if (s < 2) st.position.set(a, 0.05, (s ? 1 : -1) * groesse / 2); else { st.rotation.y = Math.PI / 2; st.position.set((s === 2 ? 1 : -1) * groesse / 2, 0.05, a); } }
  an(g, bx(groesse * 0.28, 0.06, 0.22, m), 0, 0.05, 0); an(g, bx(0.22, 0.06, groesse * 0.28, m), 0, 0.05, 0);
  const fm = new THREE.MeshBasicMaterial({ color: new THREE.Color(...farbe).multiplyScalar(0.35), transparent: true, opacity: 0.35, depthWrite: false }); const fl = an(g, new THREE.Mesh(new THREE.PlaneGeometry(groesse, groesse), fm), 0, 0.03, 0); fl.rotation.x = -Math.PI / 2;
  g.userData.setze = (a) => { m.opacity = a; fm.opacity = 0.35 * a; g.visible = a > 0.01; }; return g; };

export const ALLE = { kuehlschrank, helm, wasserwerfer, weihwasserkanone, flutlicht, netzwerfer, steinhaufen, bauplatz, werkstattwagen, schranke,  rakete, startrampe, grill, trampolin, roller, flugzeug, koffer, stern, sternglas, besen, reihenhaus, glasturm, baum, blumenkuebel, hecke, bank, laterne, ampel, hydrant, muelltonne, briefkasten, schild, zaun, brunnen, laden, haltestelle, fahrrad, bus, hund, katze, vogel, tisch, stuhl, sofa, stehlampe, regal, geschenk, fernseher, riesenTier, haus, schule, sportwagen, lichterkette, lehmhaus, wimpelkette, fackel, krug, palme, pyramide, glocke, thron, krone, sockel, steinwaechter, riesenWaechter, wolke, himmelshaus, bretterbude, muellberg, leiter, pool, glasaufzug, absperrung, goldvilla, goldschluessel, tellerhaus, spind, tribuene, krankenwagen, krankenbett, herzmonitor, babybett, achterbahn, torte, kinderwagen, gluehbirnenladen, limousine, liegestuhl, broetchen };
// Suppenteller mit Tomatensuppe und Löffel (28.11., Folge 5: Oma schnarcht über der Suppe). Unterkante bei y = 0 → auf den Tisch stellen.
export const suppenteller = ({ suppe = "#e0603a", teller = "#f8f8fa" } = {}) => { const g = new THREE.Group(), tm = new THREE.MeshPhysicalMaterial({ color: teller, roughness: 0.3, clearcoat: 0.6 });
  an(g, zyl(0.75, 0.55, 0.08, tm, 32), 0, 0.04, 0); an(g, zyl(0.62, 0.38, 0.28, tm, 32), 0, 0.2, 0); an(g, new THREE.Mesh(new THREE.CircleGeometry(0.56, 32).rotateX(-Math.PI / 2), mat(suppe, 0.35)), 0, 0.3, 0);
  for (let i = 0; i < 5; i++) { const a = i * 1.3; an(g, kugel(0.05, mat("#3aa84a", 0.6), 8), Math.cos(a) * 0.3, 0.31, Math.sin(a) * 0.3).scale.set(1, 0.3, 1); }
  const l = an(g, rb(0.11, 0.04, 0.9, 0.02, metall("#cfd2d8")), 0.5, 0.36, 0.25); l.rotation.set(-0.25, 0.7, 0); return g; };

// Marktstand (30.11., Folge 6 „Nein“): Theke mit Kasse, vier Pfosten, gestreiftes Dach (Unterkante 6,3 m → Erwachsene passen darunter), Schild vorn.
// ware: "brot" (Brötchen, Brote, Brezeln in Körben) | "eis" (Glas-Vitrine mit 8 Eiswannen) | null. Front schaut nach +z, Verkäufer steht hinten (lokal z ≈ −1,6).
// Theke 5,6 × 1,6 m, Oberkante 2,3 m. userData.kasse = Kassen-Display (leinwand-artige Fläche, Material tauschbar), userData.schild = Schild-Fläche.
export const marktstand = ({ name = "BÄCKER", markise = ["#ffffff", "#e84a6a"], ware = "brot", holz = "#c8925a", breite = 5.6, sorten = null } = {}) => {
  const g = new THREE.Group(), hm = mat(holz, 0.65), hd = mat("#8a5a32", 0.6);
  an(g, rb(breite, 2.1, 1.6, 0.08, hm), 0, 1.05, 0); an(g, rb(breite + 0.2, 0.16, 1.8, 0.04, mat("#f4f0e8", 0.45)), 0, 2.2, 0);
  for (let i = 0; i < 6; i++) an(g, bx(0.06, 1.7, 0.02, hd), -breite / 2 + 0.47 + i * (breite - 0.94) / 5, 1.05, 0.81);   // Bretterfugen vorn
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) an(g, zyl(0.09, 0.09, 6.4, metall("#e8e8ec"), 10), sx * (breite / 2 - 0.1), 3.2, sz * 0.9 - 0.4);
  const dachM = new THREE.MeshStandardMaterial({ map: streifenTex(markise[0], markise[1], 12), roughness: 0.8, side: THREE.DoubleSide });
  const d = an(g, new THREE.Mesh(new THREE.PlaneGeometry(breite + 0.6, 3.2), dachM), 0, 6.75, -0.2); d.rotation.x = -Math.PI / 2 + 0.28;
  for (let i = 0; i < 12; i++) { const z = an(g, new THREE.Mesh(new THREE.CircleGeometry((breite + 0.6) / 24, 12, 0, Math.PI), mat(i % 2 ? markise[1] : markise[0], 0.8)), -(breite + 0.6) / 2 + (i + 0.5) * (breite + 0.6) / 12, 6.3, 1.35); z.rotation.z = Math.PI; z.material.side = THREE.DoubleSide; }
  const st = tex(1024, 200, (x, w, h) => { x.fillStyle = markise[1]; x.fillRect(0, 0, w, h); x.fillStyle = "#ffffff"; x.font = "900 128px 'Inter Display', Inter, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(name, w / 2, h / 2 + 6); });
  g.userData.schild = an(g, new THREE.Mesh(new THREE.PlaneGeometry(breite * 0.8, breite * 0.8 * 0.195), new THREE.MeshStandardMaterial({ map: st, roughness: 0.6 })), 0, 7.65, 1.0);
  g.userData.schild.rotation.x = -0.08;
  // Kasse rechts auf der Theke (Display schaut zum Kunden)
  const k = new THREE.Group(); an(k, rb(0.9, 0.5, 0.7, 0.06, plastik("#3a3e48")), 0, 0.25, 0); const ds = an(k, rb(0.7, 0.45, 0.08, 0.03, plastik("#2a2e38")), 0, 0.75, 0.15); ds.rotation.x = -0.35;
  g.userData.kasse = an(k, new THREE.Mesh(new THREE.PlaneGeometry(0.6, 0.34), leucht(0.4, 1.6, 0.6)), 0, 0.76, 0.2); g.userData.kasse.rotation.x = -0.35;
  an(g, k, breite / 2 - 0.75, 2.28, -0.2);
  if (ware === "brot") { const bm = mat("#d8944a", 0.75), dm = mat("#b8743a", 0.75);
    for (let j = 0; j < 2; j++) { const kx = -breite / 2 + 0.8 + j * 1.2; an(g, zyl(0.55, 0.45, 0.32, mat("#a8783a", 0.8), 16), kx, 2.44, 0.15);
      for (let i = 0; i < 5; i++) { const b = an(g, kugel(0.2, j === 1 ? dm : bm, 12), kx + Math.cos(i * 1.3) * 0.25, 2.66 + (i === 4 ? 0.1 : 0), 0.15 + Math.sin(i * 1.3) * 0.25); b.scale.set(1.3, 0.7, 0.9); } }
    for (let i = 0; i < 4; i++) { const b = an(g, zyl(0.12, 0.1, 1.25, bm, 10), -0.05 + i * 0.3, 2.42, 0.05); b.rotation.set(Math.PI / 2, 0, 0); } }   // Baguettes quer auf der Theke, mit Abstand zur Kasse
  if (ware === "eis") { const vg = new THREE.MeshPhysicalMaterial({ color: "#dff4ff", roughness: 0.05, transparent: true, opacity: 0.32, clearcoat: 1, depthWrite: false });
    an(g, rb(breite - 1.6, 0.12, 1.2, 0.03, mat("#e8eef2", 0.4)), -0.7, 2.34, 0); const sch = an(g, new THREE.Mesh(new THREE.PlaneGeometry(breite - 1.6, 0.9), vg), -0.7, 2.75, 0.62); sch.rotation.x = -0.35;
    const EIS = ["#f8c8d8", "#8a5a3a", "#fff2c8", "#9ae0a0", "#f0e060", "#c8a0f0", "#f89a7a", "#a8e0f8"];
    EIS.forEach((c, i) => { const x = -0.7 - (breite - 1.6) / 2 + 0.36 + (i % 4) * ((breite - 2.3) / 3), z = i < 4 ? 0.28 : -0.28; an(g, rb(0.62, 0.2, 0.48, 0.03, metall("#cfd2d8")), x, 2.45, z);
      const e = an(g, kugel(0.26, mat(c, 0.55), 14), x, 2.55, z); e.scale.set(1.1, 0.5, 0.85); }); }
  if (ware === "gemuese") {   // 07.12., Folge 12: Holzkisten mit Gemüse; userData.kisten[art] = Inhalt (einzeln ausblenden → „ausverkauft“)
    g.userData.kisten = {}; const SORTEN = sorten ?? ["karotte", "brokkoli", "tomate", "gurke", "rosenkohl"], kb = (breite - 1.7) / SORTEN.length;
    SORTEN.forEach((art, i) => { const kx = -breite / 2 + 0.35 + kb * (i + 0.5); const k = new THREE.Group(); an(g, k, kx, 2.3, 0.1);
      an(k, bx(kb - 0.08, 0.06, 1.1, mat("#b8824a", 0.7)), 0, 0.03, 0); for (const s of [-1, 1]) { an(k, bx(kb - 0.08, 0.3, 0.06, mat("#c8925a", 0.7)), 0, 0.18, s * 0.52); an(k, bx(0.06, 0.3, 1.1, mat("#c8925a", 0.7)), s * (kb / 2 - 0.07), 0.18, 0); }
      const inh = new THREE.Group(); k.add(inh); g.userData.kisten[art] = inh; const r = zufall(i + 5), n = art === "rosenkohl" ? 14 : art === "tomate" ? 6 : 5;
      for (let j = 0; j < n; j++) { const s = gemuese({ art, saat: j + i * 7 }); const sk = art === "karotte" || art === "gurke" ? Math.min(1, (kb - 0.2) / 1.1) : 1; s.scale.setScalar(sk);
        s.position.set((r() - 0.5) * (kb - 0.45), 0.06 + (j % 2) * 0.08, (r() - 0.5) * 0.65); s.rotation.y = art === "karotte" || art === "gurke" ? (r() - 0.5) * 0.5 : r() * 6; inh.add(s); } }); }
  return g; };
// Eiswaffel mit Kugeln (30.11., Folge 6): Unterkante = Waffelspitze bei y = 0, etwa 0,9 m hoch. In die Hand: position = handPos, rotation passend.
export const eiswaffel = ({ kugeln = ["#f8c8d8", "#8a5a3a"], waffel = "#d8a050" } = {}) => { const g = new THREE.Group();
  const w = an(g, new THREE.Mesh(new THREE.ConeGeometry(0.2, 0.6, 16).rotateX(Math.PI), new THREE.MeshStandardMaterial({ map: tex(64, 64, (x, ww, h) => { x.fillStyle = waffel; x.fillRect(0, 0, ww, h); x.strokeStyle = "rgba(120,70,20,0.55)"; x.lineWidth = 3; for (let i = -64; i < 128; i += 12) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i + 64, 64); x.moveTo(i + 64, 0); x.lineTo(i, 64); x.stroke(); } }), roughness: 0.8 })), 0, 0.3, 0);
  kugeln.forEach((c, i) => an(g, kugel(0.22, mat(c, 0.5), 16), (i % 2 ? 0.04 : -0.04), 0.66 + i * 0.3, 0)); return g; };
Object.assign(ALLE, { marktstand, eiswaffel });
// Smartphone zum In-der-Hand-Halten (1.12., Folge 7): mehrere Handys gleichzeitig (Al.handy gibt es nur einmal). Bildschirm leuchtet,
// eigenes Bild über schirmBild (Zeichenfunktion (ctx, w, h)), z. B. LOGO.minecraft. Vorne = +z (Bildschirm), etwa 0,55 m hoch (Maßstab Figur 4,1 m).
// In die Hand: position = Fg.handPos(f, true) + kleiner Versatz, scale = f.scale.x * 1.15 (wie Al.handyHalten), lookAt(Kopf).
export const smartphone = ({ farbe = "#16161c", schirmBild = null, schirm = "#4aa8f0" } = {}) => { const g = new THREE.Group();
  an(g, rb(0.94, 1.66, 0.11, 0.1, plastik(farbe)), 0, 0, 0); an(g, rb(0.97, 1.69, 0.08, 0.1, metall("#8a8c96")), 0, 0, -0.02);
  const bild = tex(360, 640, (x, w, h) => { if (schirmBild) schirmBild(x, w, h); else { const v = x.createLinearGradient(0, 0, 0, h); v.addColorStop(0, schirm); v.addColorStop(1, "#1a2a6a"); x.fillStyle = v; x.fillRect(0, 0, w, h);
    x.fillStyle = "rgba(255,255,255,0.85)"; for (let i = 0; i < 4; i++) x.fillRect(w * 0.12, h * (0.2 + i * 0.17), w * 0.76, h * 0.12); } });
  const s = an(g, new THREE.Mesh(new THREE.PlaneGeometry(0.81, 1.44), new THREE.MeshBasicMaterial({ map: bild, color: new THREE.Color(1.15, 1.15, 1.15) })), 0, 0, 0.058);
  an(g, new THREE.Mesh(new THREE.CircleGeometry(0.03, 12), new THREE.MeshBasicMaterial({ color: "#000" })), 0, 0.77, 0.059);
  g.userData.schirm = s; return g; };
Object.assign(ALLE, { smartphone });

// Einkaufswagen (04.12., Folge 10 „Rückwärts“): Drahtkorb aus dünnen Metallstäben (eine zusammengefügte Geometrie → wenige Meshes,
// flackerfrei), roter Griff, vier Lenkrollen. Maßstab für Blockfiguren: Griff ca. 3,0 m hoch (Hand einer Erwachsenen-Figur), Korb 3,2 × 2,0 m.
// Vorne = +z (Korbspitze), Griff hinten bei z ≈ −1,9. voll: true legt bunte Waren in den Korb (fester Zufall). Mehrere Wagen in einer
// Reihe: Abstand 3,6 m (stehen ineinander verschachtelt nicht, sondern frei hintereinander, Issue #46).
export const einkaufswagen = ({ griff = "#e83a3a", voll = true, saat = 7 } = {}) => {
  const g = new THREE.Group(), em = metall("#c8ccd4"), geo = []; const stab = (x0, y0, z0, x1, y1, z1, d = 0.05) => {
    const a = new THREE.Vector3(x0, y0, z0), b = new THREE.Vector3(x1, y1, z1), l = a.distanceTo(b); const gm = new THREE.BoxGeometry(d, d, l);
    const m = new THREE.Matrix4().lookAt(a, b, new THREE.Vector3(0, 1, 0)); m.setPosition(a.clone().add(b).multiplyScalar(0.5)); gm.applyMatrix4(m); geo.push(gm); };
  // Korb: oben 2,0 × 3,2 m (y 2,9), unten schmaler (1,7 × 2,7 m, y 1,6)
  const W0 = 1.0, W1 = 0.85, Y0 = 2.9, Y1 = 1.6, ZA = -1.6, ZB = 1.6, ZB1 = 1.25, ZA1 = -1.45;
  const lerp = (a, b, u) => a + (b - a) * u;
  for (let i = 0; i <= 10; i++) { const u = i / 10, z0 = lerp(ZA, ZB, u), z1 = lerp(ZA1, ZB1, u); for (const s of [-1, 1]) stab(s * W0, Y0, z0, s * W1, Y1, z1, 0.04); }   // Seitenwände senkrecht
  for (let j = 0; j <= 4; j++) { const u = j / 4, y = lerp(Y1, Y0, u), w = lerp(W1, W0, u), za = lerp(ZA1, ZA, u), zb = lerp(ZB1, ZB, u); for (const s of [-1, 1]) stab(s * w, y, za, s * w, y, zb, 0.04);
    stab(-w, y, zb, w, y, zb, 0.04); stab(-w, y, za, w, y, za, 0.04); }                                                                                           // waagerechte Drähte
  for (let i = 0; i <= 6; i++) { const u = i / 6; stab(lerp(-W0, W0, u), Y0, ZB, lerp(-W1, W1, u), Y1, ZB1, 0.04); stab(lerp(-W0, W0, u), Y0, ZA, lerp(-W1, W1, u), Y1, ZA1, 0.04); }   // Vorder-/Rückwand
  for (let i = 0; i <= 6; i++) { const u = i / 6; stab(lerp(-W1, W1, u), Y1, ZA1, lerp(-W1, W1, u), Y1, ZB1, 0.04); }                                               // Boden
  for (const s of [-1, 1]) { stab(s * W0, Y0 + 0.02, ZA, s * W0, Y0 + 0.02, ZB, 0.09); stab(s * 0.8, 0.45, -1.7, s * 0.8, 0.45, 1.5, 0.09);                        // oberer Rand, Fahrgestell
    stab(s * 0.8, 0.45, -1.7, s * W1, Y1, ZA1, 0.09); stab(s * 0.8, 0.45, 1.5, s * W1 * 0.9, Y1, ZB1 * 0.9, 0.08); stab(s * W0, Y0, ZA, s * 0.95, 3.0, -1.95, 0.08); }   // Streben, Griffarme
  stab(-W0, Y0 + 0.02, ZB, W0, Y0 + 0.02, ZB, 0.09); stab(-W0, Y0 + 0.02, ZA, W0, Y0 + 0.02, ZA, 0.09);
  for (let i = 0; i <= 5; i++) { const u = i / 5; stab(lerp(-0.8, 0.8, u), 0.5, -1.4, lerp(-0.8, 0.8, u), 0.5, 1.3, 0.035); }                                     // Ablage unten
  const draht = new THREE.Mesh(mergeGeometries(geo), em); g.add(draht);
  const gr = an(g, rb(2.1, 0.22, 0.22, 0.1, plastik(griff)), 0, 3.0, -1.98);
  for (const [x, z] of [[-0.8, -1.55], [0.8, -1.55], [-0.8, 1.35], [0.8, 1.35]]) { an(g, bx(0.12, 0.3, 0.12, em), x, 0.32, z); const r = an(g, zyl(0.2, 0.2, 0.14, mat("#1a1a1e", 0.6), 16), x, 0.2, z); r.rotation.z = Math.PI / 2; }
  if (voll) { let s = saat; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; const F = ["#e84a4a", "#f2c21a", "#3a8ae8", "#4ab84a", "#f4f4f4", "#e8803a", "#c85ae8"];
    for (let i = 0; i < 14; i++) { const art = r(), f = F[Math.floor(r() * F.length)], x = (r() - 0.5) * 1.3, z = (r() - 0.5) * 2.4, y = 1.75 + Math.floor(i / 7) * 0.55;
      if (art < 0.55) { const w = 0.45 + r() * 0.3, h = 0.5 + r() * 0.5, d = 0.35 + r() * 0.25; const k = an(g, rb(w, h, d, 0.05, plastik(f)), x, y + h / 2, z); k.rotation.y = r() * 3; }   // Packungen
      else if (art < 0.8) { const fl = an(g, zyl(0.16, 0.16, 0.9, plastik(f), 12), x, y + 0.45, z); an(fl, zyl(0.07, 0.12, 0.25, plastik(f), 10), 0, 0.55, 0); }                              // Flaschen
      else an(g, kugel(0.28, plastik(r() < 0.5 ? "#e8402a" : "#f2c21a"), 14), x, y + 0.28, z); } }                                                                                     // Obst
  return g; };
Object.assign(ALLE, { einkaufswagen });

// Spruchband über der Straße (04.12., Folge 10): zwei Metallmasten, dazwischen ein Banner mit Text (Start/Ziel eines Laufs, Fest, Demo).
// Lokal: Banner entlang x (−breite/2 … +breite/2), Unterkante auf hoehe, Text auf beiden Seiten lesbar. text: String (vorher B.T(...) auflösen).
export const spruchband = ({ text = "START", breite = 13, hoehe = 7.5, farbe = "#e83a3a", schrift = "#ffffff" } = {}) => {
  const g = new THREE.Group(), em = metall("#b8bcc4"), H = 2.0;
  for (const s of [-1, 1]) { an(g, zyl(0.16, 0.2, hoehe + H + 0.4, em, 12), s * breite / 2, (hoehe + H + 0.4) / 2, 0); an(g, zyl(0.5, 0.55, 0.3, metall("#5a5e68"), 16), s * breite / 2, 0.15, 0); }
  const t = tex(1536, 240, (x, w, h) => { x.fillStyle = farbe; x.fillRect(0, 0, w, h); x.fillStyle = schrift; let px = 170; x.font = `900 ${px}px 'Inter Display', Inter, sans-serif`;
    while (x.measureText(text).width > w * 0.92 && px > 40) { px -= 6; x.font = `900 ${px}px 'Inter Display', Inter, sans-serif`; } x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(text, w / 2, h / 2 + 8); });
  const bm = new THREE.MeshStandardMaterial({ map: t, roughness: 0.8, side: THREE.DoubleSide }); const b = an(g, new THREE.Mesh(new THREE.PlaneGeometry(breite - 0.4, H), bm), 0, hoehe + H / 2, 0);
  b.material.side = THREE.FrontSide; const b2 = an(g, new THREE.Mesh(new THREE.PlaneGeometry(breite - 0.4, H), new THREE.MeshStandardMaterial({ map: t, roughness: 0.8 })), 0, hoehe + H / 2, -0.02); b2.rotation.y = Math.PI;
  return g; };
Object.assign(ALLE, { spruchband });

// ---------- Zocken (06.12., Folge 11 „Zocken“) ----------
// Spielkonsole: flacher weißer Block mit schwarzem Mittelstreifen, blaues Leuchtband, zwei USB-Buchsen vorne. Etwa 1,5 × 0,36 × 1,1 m
// (passt auf O.lowboard). Vorne = +z. userData.port = lokale Position der linken Buchse (für O.kabel), userData.led = Leuchtband-Material.
export const konsole = ({ farbe = "#f2f2f4", streifen = "#16161c", led = [0.4, 0.9, 2.4] } = {}) => { const g = new THREE.Group();
  an(g, rb(1.5, 0.15, 1.1, 0.04, plastik(farbe)), 0, 0.075, 0); an(g, rb(1.42, 0.08, 1.04, 0.02, plastik(streifen)), 0, 0.19, 0); an(g, rb(1.5, 0.13, 1.1, 0.04, plastik(farbe)), 0, 0.29, 0);
  const lm = leucht(...led); an(g, bx(1.2, 0.025, 0.02, lm), 0, 0.19, 0.53); g.userData.led = lm;
  for (const x of [-0.42, -0.28]) an(g, bx(0.09, 0.04, 0.02, mat("#0a0a0e", 0.5)), x, 0.075, 0.555);
  g.userData.port = new THREE.Vector3(-0.42, 0.075, 0.56); return g; };
// Controller (Gamepad): Körper mit zwei Griffen, Steuerkreuz, vier bunte Tasten, zwei Sticks, Leuchtleiste. Etwa 0,7 m breit
// (Maßstab Figur 4,1 m). Tasten oben = +y, vorne = +z (zum Fernseher), Buchse vorne mittig: userData.port. In die Hände:
// Mitte zwischen Fg.handPos(f, true) und Fg.handPos(f, false), Blick vom Kopf weg (Muster `controllerHalten` in folge-11/szene.js).
export const controller = ({ farbe = "#1c1c24", tasten = ["#4ad86a", "#e84a4a", "#4a8ae8", "#e8c040"], licht = [0.5, 0.8, 2.2] } = {}) => { const g = new THREE.Group(), m = plastik(farbe);
  an(g, rb(0.56, 0.13, 0.3, 0.06, m), 0, 0, 0);
  for (const s of [-1, 1]) { const gr = an(g, rb(0.17, 0.14, 0.34, 0.07, m), s * 0.25, -0.02, -0.12); gr.rotation.y = s * 0.35; gr.rotation.x = -0.25; }
  const dm = mat("#3a3a44", 0.5); an(g, bx(0.11, 0.03, 0.035, dm), -0.17, 0.075, 0.03); an(g, bx(0.035, 0.03, 0.11, dm), -0.17, 0.075, 0.03);
  tasten.forEach((c, i) => an(g, zyl(0.022, 0.022, 0.03, mat(c, 0.35), 12), 0.17 + [0, 0.045, 0, -0.045][i], 0.075, 0.03 + [-0.045, 0, 0.045, 0][i]));
  for (const x of [-0.08, 0.08]) { an(g, zyl(0.038, 0.042, 0.04, mat("#2a2a32", 0.6), 14), x, 0.08, -0.07); an(g, zyl(0.042, 0.042, 0.015, mat("#3a3a44", 0.8), 14), x, 0.105, -0.07); }
  an(g, bx(0.2, 0.012, 0.03, leucht(...licht)), 0, 0.066, 0.12);
  g.userData.port = new THREE.Vector3(0, 0, 0.16); return g; };
// Kabel: weicher Schlauch durch Punkte (Welt- oder Gruppenkoordinaten), CatmullRom, z. B. vom Controller-Port über den Boden zur Konsole.
// kabelSetzen(k, punkte) baut die Form neu (alte Geometrie wird freigegeben) – nur aufrufen, wenn sich die Punkte ändern.
// stecker: true setzt am Ende einen kleinen Stecker (Kabel endet lose).
const kabelGeo = (punkte, dicke) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(punkte.map(p => p.clone()), false, "centripetal"), Math.max(24, punkte.length * 12), dicke, 8, false);
export const kabel = (punkte, { farbe = "#16161a", dicke = 0.025, stecker = false } = {}) => { const k = new THREE.Mesh(kabelGeo(punkte, dicke), mat(farbe, 0.55)); k.userData.dicke = dicke; k.frustumCulled = false;
  if (stecker) { const s = new THREE.Group(); an(s, rb(0.07, 0.07, 0.16, 0.02, plastik("#1c1c22")), 0, 0, 0); an(s, bx(0.05, 0.02, 0.07, metall("#d8dce4")), 0, 0, 0.11); k.add(s); k.userData.stecker = s; }
  kabelSetzen(k, punkte); return k; };
export const kabelSetzen = (k, punkte) => { const sig = punkte.map(p => p.toArray().map(v => v.toFixed(3)).join(",")).join(";"); if (k.userData.sig === sig) return; k.userData.sig = sig;
  k.geometry.dispose(); k.geometry = kabelGeo(punkte, k.userData.dicke);
  const s = k.userData.stecker; if (s) { const a = punkte[punkte.length - 2], b = punkte[punkte.length - 1]; s.position.copy(b); s.lookAt(b.clone().add(b.clone().sub(a))); } };
// TV-Möbel (Lowboard) aus Holz mit zwei Fächern, 4,6 × 1,0 × 1,1 m, Oberkante y 1,0. Vorne = +z.
export const lowboard = ({ farbe = "#8a5a3a", breite = 4.6 } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.6);
  an(g, rb(breite, 0.92, 1.1, 0.05, m), 0, 0.54, 0); for (const s of [-1, 1]) an(g, bx(breite / 2 - 0.3, 0.6, 0.02, mat(new THREE.Color(farbe).multiplyScalar(0.7), 0.6)), s * breite / 4, 0.54, 0.56);
  for (const s of [-1, 1]) for (const t of [-1, 1]) an(g, zyl(0.06, 0.05, 0.08, metall("#3a3a40"), 8), s * (breite / 2 - 0.2), 0.04, t * 0.4);
  return g; };
// Hörgerät hinter dem Ohr (beige Bogen + grüne Lade-LED), etwa 0,25 m. Als Kind an den Kopf einer Figur hängen: f.userData.kopfG.add(h),
// Position lokal am Ohr (Muster in folge-11/szene.js). userData.led = LED-Material (rot ↔ grün).
export const hoergeraet = ({ farbe = "#e8c8a8" } = {}) => { const g = new THREE.Group(), m = plastik(farbe);
  const b = an(g, new THREE.Mesh(new THREE.TorusGeometry(0.09, 0.035, 10, 20, Math.PI * 1.1), m), 0, 0, 0); b.rotation.y = Math.PI / 2; b.rotation.x = -0.3;
  const led = leucht(0.3, 2.2, 0.5); an(g, kugel(0.022, led, 10), 0, 0.1, -0.03); g.userData.led = led; return g; };
Object.assign(ALLE, { konsole, controller, lowboard, hoergeraet });

// ---------- Gemüse und Süßes (07.12., Folge 12 „Gemüse“) ----------
// Gemüse einzeln, Maßstab Blockfigur (Hand ≈ 0,96 m): art "karotte" (≈ 1,0 m lang, liegt entlang x, Spitze bei +x), "brokkoli" (≈ 0,8 m hoch),
// "gurke" (≈ 1,1 m, entlang x), "tomate" (Ø 0,55 m), "rosenkohl" (Ø 0,34 m, Blätter in Schichten). Unterkante bei y = 0 (liegend).
export const gemuese = ({ art = "karotte", saat = 3 } = {}) => { const g = new THREE.Group(), r = zufall(saat);
  if (art === "karotte") { const k = an(g, new THREE.Mesh(new THREE.ConeGeometry(0.17, 0.95, 14).rotateZ(-Math.PI / 2), mat("#f07a1a", 0.55)), 0, 0.17, 0);
    for (let i = 0; i < 4; i++) { const x = -0.3 + i * 0.18, rr = 0.17 * (0.475 - x) / 0.95; const ri = an(g, new THREE.Mesh(new THREE.TorusGeometry(rr, 0.008, 6, 20), mat("#d8641a", 0.6)), x, 0.17, 0); ri.rotation.y = Math.PI / 2; }
    for (let i = 0; i < 4; i++) { const b = an(g, rb(0.06, 0.42, 0.14, 0.03, mat(i % 2 ? "#3aa84a" : "#4ac85a", 0.7)), -0.52 - 0.12, 0.2 + 0.05, (i - 1.5) * 0.06); b.rotation.z = 1.2 + (i - 1.5) * 0.18; b.rotation.x = (i - 1.5) * 0.3; } }
  else if (art === "brokkoli") { an(g, zyl(0.1, 0.14, 0.45, mat("#8ac86a", 0.7), 12), 0, 0.22, 0); const km = mat("#2e8a3a", 0.85), kh = mat("#3aa84a", 0.85);
    for (let i = 0; i < 9; i++) { const a = i * 2.4, rr = i ? 0.17 + r() * 0.05 : 0; an(g, kugel(0.16 + r() * 0.05, i % 2 ? km : kh, 12), Math.cos(a) * rr, 0.6 + (i ? 0 : 0.08) + r() * 0.05, Math.sin(a) * rr); } }
  else if (art === "gurke") { const k = an(g, new THREE.Mesh(new THREE.CapsuleGeometry(0.15, 0.8, 6, 14).rotateZ(Math.PI / 2), mat("#2e6a2a", 0.5)), 0, 0.15, 0);
    for (let i = 0; i < 10; i++) an(g, kugel(0.025, mat("#4a8a3a", 0.6), 6), -0.4 + i * 0.09, 0.15 + Math.sin(i * 2.1) * 0.1, 0.13 * Math.cos(i * 2.1)); }
  else if (art === "tomate") { const k = an(g, kugel(0.27, new THREE.MeshPhysicalMaterial({ color: "#e83a2a", roughness: 0.3, clearcoat: 0.8 }), 18), 0, 0.26, 0); k.scale.set(1, 0.85, 1);
    for (let i = 0; i < 5; i++) { const b = an(g, rb(0.05, 0.02, 0.16, 0.01, mat("#3a8a3a", 0.7)), Math.cos(i * 1.256) * 0.06, 0.49, Math.sin(i * 1.256) * 0.06); b.rotation.y = -i * 1.256; } an(g, zyl(0.02, 0.02, 0.08, mat("#3a8a3a", 0.7), 6), 0, 0.53, 0); }
  else if (art === "rosenkohl") { const k1 = mat("#7ab84a", 0.8), k2 = mat("#5a9a3a", 0.8); an(g, kugel(0.15, k1, 14), 0, 0.17, 0);
    for (let i = 0; i < 5; i++) { const a = i * 1.257 + r() * 0.3; const b = an(g, kugel(0.1, i % 2 ? k2 : k1, 10), Math.cos(a) * 0.08, 0.13 + (i % 2) * 0.05, Math.sin(a) * 0.08); b.scale.set(1, 1.15, 0.55); b.rotation.y = -a + Math.PI / 2; }
    an(g, zyl(0.05, 0.06, 0.05, mat("#c8d8a0", 0.8), 10), 0, 0.03, 0); }
  return g; };
// Schüssel voll Gemüse (Rosenkohl-Berg usw.): art wie gemuese, n Stück als Haufen. Ø ≈ 1,6 m, Unterkante y = 0. userData.stuecke = einzelne Teile (ausblendbar zum „Aufessen“).
export const schuessel = ({ art = "rosenkohl", n = 26, farbe = "#f4f0e8", radius = 0.8 } = {}) => { const g = new THREE.Group(), m = new THREE.MeshPhysicalMaterial({ color: farbe, roughness: 0.3, clearcoat: 0.6, side: THREE.DoubleSide });
  an(g, new THREE.Mesh(new THREE.SphereGeometry(radius, 28, 12, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2.4), m), 0, radius * 0.92, 0);
  an(g, zyl(radius * 0.4, radius * 0.45, 0.08, m, 24), 0, 0.04, 0); const r = zufall(11); g.userData.stuecke = [];
  for (let i = 0; i < n; i++) { const lage = Math.floor(i / 9), rr = (radius * 0.7 - lage * 0.18) * Math.sqrt(r()), a = r() * 6.283; const s = gemuese({ art, saat: i + 2 });
    s.scale.setScalar(art === "rosenkohl" ? 1 : 0.5); s.position.set(Math.cos(a) * rr, radius * 0.55 + lage * 0.2 + r() * 0.05, Math.sin(a) * rr); s.rotation.y = r() * 6; g.add(s); g.userData.stuecke.push(s); }
  return g; };
// Tüte Gummibärchen: Kissen-Form mit gezackten Schweißnähten oben/unten, bunter Druck (Bärchen + Schriftzug), ≈ 0,9 × 1,2 m. Vorne = +z, Unterkante y = 0.
// text: Schriftzug (vorher B.T(...) auflösen). offen: oben aufgerissen (Bärchen schauen raus).
export const tuete = ({ text = "GUMMIBÄRCHEN", farbe = "#e83a3a", offen = false } = {}) => { const g = new THREE.Group();
  const t = tex(512, 640, (x, w, h) => { const v = x.createLinearGradient(0, 0, 0, h); v.addColorStop(0, farbe); v.addColorStop(1, new THREE.Color(farbe).multiplyScalar(0.7).getStyle()); x.fillStyle = v; x.fillRect(0, 0, w, h);
    x.fillStyle = "#ffd23a"; x.beginPath(); x.ellipse(w / 2, h * 0.3, w * 0.44, h * 0.12, -0.08, 0, 7); x.fill(); x.fillStyle = farbe; let px = 78; x.font = `900 ${px}px 'Inter Display', Inter, sans-serif`;
    while (x.measureText(text).width > w * 0.8 && px > 30) { px -= 4; x.font = `900 ${px}px 'Inter Display', Inter, sans-serif`; } x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(text, w / 2, h * 0.3 + 4);
    const bf = ["#ffd23a", "#4ad86a", "#ffffff", "#ff8a3a", "#e8e8ff"]; [[0.3, 0.62], [0.55, 0.58], [0.75, 0.68], [0.42, 0.8], [0.66, 0.86]].forEach(([bxp, byp], i) => { const cx = w * bxp, cy = h * byp; x.fillStyle = bf[i];
      x.beginPath(); x.ellipse(cx, cy, 34, 42, 0, 0, 7); x.fill(); x.beginPath(); x.arc(cx, cy - 52, 26, 0, 7); x.fill(); for (const s of [-1, 1]) { x.beginPath(); x.arc(cx + s * 20, cy - 72, 10, 0, 7); x.fill(); x.beginPath(); x.arc(cx + s * 34, cy - 12, 11, 0, 7); x.fill(); x.beginPath(); x.arc(cx + s * 18, cy + 40, 12, 0, 7); x.fill(); }
      x.fillStyle = "rgba(0,0,0,0.6)"; x.beginPath(); x.arc(cx - 9, cy - 56, 3.5, 0, 7); x.arc(cx + 9, cy - 56, 3.5, 0, 7); x.fill(); }); });
  const m = new THREE.MeshPhysicalMaterial({ map: t, roughness: 0.25, clearcoat: 0.9 }); const k = an(g, rb(0.9, 1.05, 0.22, 0.1, m), 0, 0.6, 0); k.scale.z = 1;
  const nm = new THREE.MeshPhysicalMaterial({ color: new THREE.Color(farbe).multiplyScalar(0.85), roughness: 0.3, clearcoat: 0.8 });
  for (const y of [0.06, 1.13]) for (let i = 0; i < 9; i++) { const z = an(g, new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.08, 4), nm), -0.4 + i * 0.1, y + (y > 1 ? 0.03 : -0.03), 0); if (y < 1) z.rotation.z = Math.PI; z.scale.z = 0.4; }
  if (offen) { const bf = ["#ffd23a", "#4ad86a", "#ff5a3a", "#ff8a3a"]; for (let i = 0; i < 4; i++) { const b = gummibaer({ farbe: bf[i] }); b.scale.setScalar(0.9); b.position.set(-0.24 + i * 0.16, 1.05 + (i % 2) * 0.06, 0); b.rotation.z = (i - 1.5) * 0.25; g.add(b); } }
  return g; };
// einzelnes Gummibärchen (≈ 0,2 m hoch, durchscheinend glänzend). Unterkante y = 0.
export const gummibaer = ({ farbe = "#ff5a3a" } = {}) => { const g = new THREE.Group(), m = new THREE.MeshPhysicalMaterial({ color: farbe, roughness: 0.15, clearcoat: 1, transmission: 0.15, thickness: 0.1 });
  const k = an(g, kugel(0.055, m, 12), 0, 0.07, 0); k.scale.set(1, 1.2, 0.8); an(g, kugel(0.045, m, 12), 0, 0.165, 0); for (const s of [-1, 1]) { an(g, kugel(0.018, m, 8), s * 0.03, 0.205, 0); an(g, kugel(0.022, m, 8), s * 0.05, 0.1, 0.01); an(g, kugel(0.024, m, 8), s * 0.03, 0.02, 0.01); }
  return g; };
// Praline/Bonbon in Glanzpapier mit gedrehten Enden (≈ 0,35 m breit). Unterkante y = 0.
export const bonbon = ({ farbe = "#e84ac8" } = {}) => { const g = new THREE.Group(), m = new THREE.MeshPhysicalMaterial({ color: farbe, roughness: 0.15, clearcoat: 1, metalness: 0.2 });
  const k = an(g, kugel(0.09, m, 14), 0, 0.09, 0); k.scale.set(1.2, 1, 1); for (const s of [-1, 1]) { const e = an(g, new THREE.Mesh(new THREE.ConeGeometry(0.06, 0.1, 8), m), s * 0.15, 0.09, 0); e.rotation.z = s * Math.PI / 2; } return g; };
Object.assign(ALLE, { gemuese, schuessel, tuete, gummibaer, bonbon });

// Autoschlüssel (Folge 13 „Festhalten“): schwarzer Funkschlüssel mit 3 Tasten und rotem Logo-Punkt, Metallbart, Schlüsselring.
// Etwa 0,4 m lang (passt in die Hand der Kinderfigur), Mitte des Griffs bei (0, 0, 0), Bart zeigt nach +x.
export const autoschluessel = ({ farbe = "#1a1a20", logo = "#e82a2a" } = {}) => { const g = new THREE.Group(), griff = mat(farbe, 0.35, 0.1), metall = mat("#c8ccd4", 0.25, 0.9);
  an(g, rb(0.2, 0.07, 0.13, 0.03, griff), 0, 0, 0); an(g, rb(0.16, 0.03, 0.1, 0.012, mat("#2a2a32", 0.5)), 0, 0.035, 0);
  for (const [x, c] of [[-0.05, "#3a3a44"], [0, "#3a3a44"], [0.05, "#3a3a44"]]) an(g, zyl(0.018, 0.018, 0.02, mat(c, 0.4), 12), x, 0.052, 0.015);
  an(g, zyl(0.016, 0.016, 0.01, mat(logo, 0.3, 0.2), 12), 0, 0.052, -0.035);
  an(g, bx(0.18, 0.025, 0.035, metall), 0.18, 0, 0); for (const x of [0.13, 0.19, 0.24]) an(g, bx(0.02, 0.025, 0.02, metall), x, 0, 0.022);
  const ring = an(g, new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.008, 8, 20), metall), -0.13, 0, 0); ring.rotation.x = Math.PI / 2;
  return g; };
Object.assign(ALLE, { autoschluessel });
// Papierstapel (13.12., Folge 14 „Kinder-Bürgermeister“: „hundert Gesetze“). Blätter A4-artig (0,6 × 0,85 m im Figurenmaßstab), leicht
// verdreht gestapelt, oberstes Blatt mit Überschrift (titel) und Schreiblinien. Unterkante y = 0 → auf Tisch/Boden/Bett stellen.
// n = Zahl der Blätter (sichtbar als Höhe, je 0,012 m). Fester Zufall → flackerfrei. userData.oben = oberstes Blatt (Mesh).
export const papierstapel = ({ n = 60, titel = "GESETZ", saat = 3 } = {}) => { const g = new THREE.Group(), r = zufall(saat), pm = mat("#f6f4ee", 0.85), pm2 = mat("#ebe8de", 0.85);
  const k = Math.max(1, Math.round(n / 6));   // Pakete statt einzelner Blätter (weniger Meshes)
  for (let i = 0; i < k; i++) { const b = an(g, bx(0.6, 0.012 * n / k - 0.004, 0.85, i % 2 ? pm : pm2), (r() - 0.5) * 0.06, (i + 0.5) * 0.012 * n / k, (r() - 0.5) * 0.06); b.rotation.y = (r() - 0.5) * 0.14; }
  const ob = tex(256, 360, (x, w, h) => { x.fillStyle = "#fbfaf6"; x.fillRect(0, 0, w, h); x.fillStyle = "#c82a2a"; x.font = "900 44px 'Inter Display', Inter, sans-serif"; x.textAlign = "center"; x.fillText(titel, w / 2, 62);
    x.strokeStyle = "#5a6a8a"; x.lineWidth = 5; x.lineCap = "round"; for (let j = 0; j < 7; j++) { x.beginPath(); x.moveTo(28, 110 + j * 34); x.lineTo(w - 28 - ((j * 37) % 70), 110 + j * 34); x.stroke(); } });
  const o = an(g, new THREE.Mesh(new THREE.PlaneGeometry(0.6, 0.85).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: ob, roughness: 0.85 })), 0, 0.012 * n + 0.004, 0); o.rotation.y = 0.04; g.userData.oben = o;
  return g; };
// Tresor (13.12., Folge 14: „Stadtkasse – leer“). Stahlschrank 2,2 × 3,0 × 1,8 m, Front nach +z, Tür nach links aufgeschwenkt (offen 0…1),
// innen zwei leere Fächer mit Licht, Drehrad + Griff an der Tür. Unterkante y = 0. userData.tuer = Türgruppe (rotation.y), userData.schild = Fläche oben (Material tauschbar).
export const tresor = ({ farbe = "#5a6068", offen = 1, titel = "STADTKASSE" } = {}) => { const g = new THREE.Group(), st = metall(farbe), dunkel = mat("#2a2e34", 0.6), innen = mat("#8a8f96", 0.5, 0.3);
  const W = 2.2, H = 3.0, D = 1.8, w = 0.16;
  an(g, rb(W, w, D, 0.04, st), 0, w / 2, 0); an(g, rb(W, w, D, 0.04, st), 0, H - w / 2, 0);
  for (const s of [-1, 1]) an(g, rb(w, H, D, 0.04, st), s * (W - w) / 2, H / 2, 0);
  an(g, bx(W - 2 * w, H - 2 * w, w, dunkel), 0, H / 2, -D / 2 + w / 2);
  an(g, bx(W - 2 * w, 0.06, D - w, innen), 0, H * 0.5, 0.02); an(g, bx(W - 2 * w, 0.06, D - w, innen), 0, w + 0.03, 0.02);
  const l = an(g, new THREE.Mesh(new THREE.PlaneGeometry(W - 0.5, 0.06), new THREE.MeshBasicMaterial({ color: "#fff2c8" })), 0, H - w - 0.05, -0.2); l.rotation.x = Math.PI / 2;
  const tuer = new THREE.Group(); an(g, tuer, -W / 2, 0, D / 2); g.userData.tuer = tuer;
  an(tuer, rb(W, H, 0.32, 0.05, st), W / 2, H / 2, 0.16);
  const rad = new THREE.Group(); an(tuer, rad, W / 2, H * 0.55, 0.36); an(rad, zyl(0.36, 0.36, 0.1, metall("#c8ccd2"), 28), 0, 0, 0).rotation.x = Math.PI / 2;
  for (let i = 0; i < 3; i++) { const sp = an(rad, bx(0.9, 0.07, 0.07, metall("#c8ccd2")), 0, 0, 0.08); sp.rotation.z = i * Math.PI / 3; }
  an(tuer, rb(0.18, 0.7, 0.14, 0.04, metall("#d8dce2")), W * 0.85, H * 0.55, 0.38);
  const sch = tex(512, 128, (x, ww, h) => { x.fillStyle = "#c8a040"; x.fillRect(0, 0, ww, h); x.fillStyle = "#2a2010"; x.font = "900 70px 'Inter Display', Inter, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(titel, ww / 2, h / 2 + 4); });
  g.userData.schild = an(tuer, new THREE.Mesh(new THREE.PlaneGeometry(1.6, 0.4), new THREE.MeshStandardMaterial({ map: sch, roughness: 0.4, metalness: 0.3 })), W / 2, H * 0.84, 0.33);
  tuer.rotation.y = -offen * 1.9; return g; };
Object.assign(ALLE, { papierstapel, tresor });
// Goldener Stift (14.12., Folge 15 „Goldener Stift“: „Er schreibt nur Einsen“). Füller ≈ 1,0 m (im Figurenmaßstab, passt in die Kinderhand
// wie der Autoschlüssel), Längsachse +y, Spitze unten bei y = 0, Kappe oben. Gold mit sanftem Eigenleuchten (glow 0…1, flackerfrei),
// Clip, schwarze Griffzone, silberne Feder mit roter Tinte. userData.leucht = Material (emissiveIntensity live setzen).
export const goldstift = ({ glow = 0.6, gold = "#ffc83a" } = {}) => { const g = new THREE.Group();
  const au = new THREE.MeshStandardMaterial({ color: gold, roughness: 0.22, metalness: 0.85, emissive: new THREE.Color("#ffb020"), emissiveIntensity: glow });
  const schwarz = mat("#1a1a22", 0.35), silber = mat("#e4e8ee", 0.2, 0.9), tinte = mat("#d82a2a", 0.4);
  an(g, new THREE.Mesh(new THREE.ConeGeometry(0.035, 0.12, 14), silber), 0, 0.06, 0).rotation.x = Math.PI;   // Feder
  an(g, zyl(0.012, 0.012, 0.03, tinte, 8), 0, 0.012, 0);
  an(g, zyl(0.055, 0.04, 0.16, schwarz, 20), 0, 0.2, 0);                                                       // Griffzone
  an(g, zyl(0.062, 0.058, 0.5, au, 24), 0, 0.53, 0);                                                            // Schaft
  an(g, zyl(0.068, 0.068, 0.04, mat("#fff0b0", 0.2, 0.9), 24), 0, 0.79, 0);                                   // Ring
  an(g, zyl(0.066, 0.062, 0.2, au, 24), 0, 0.91, 0); an(g, kugel(0.066, au, 20), 0, 1.01, 0);                   // Kappe
  an(g, rb(0.03, 0.26, 0.03, 0.012, mat("#fff0b0", 0.2, 0.9)), 0, 0.88, 0.075);                                // Clip
  g.userData.leucht = au; return g; };
// Klassenarbeit (14.12., Folge 15): Blatt 1,1 × 1,5 m (wie das Gesetz-Blatt in der Hand), Fach oben, Schreiblinien, große rote Note im Kreis.
// Senkrechte Fläche, Vorderseite +z (beidseitig sichtbar). userData.setze(fach, note, farbe) zeichnet neu.
export const klassenarbeit = ({ fach = "MATHE", note = "1", farbe = "#d82a2a" } = {}) => { const c = document.createElement("canvas"); c.width = 512; c.height = 700;
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 1.5), new THREE.MeshStandardMaterial({ map: t, roughness: 0.85, side: THREE.DoubleSide }));
  const g = new THREE.Group(); g.add(m);
  g.userData.setze = (f, n, fa = farbe) => { const x = c.getContext("2d"), w = c.width, h = c.height; x.fillStyle = "#fbfaf4"; x.fillRect(0, 0, w, h);
    x.fillStyle = "#1e2a5a"; x.font = "900 68px 'Inter Display', Inter, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(f, w / 2, 70);
    x.strokeStyle = "#8a9ab8"; x.lineWidth = 6; x.lineCap = "round"; for (let j = 0; j < 8; j++) { x.beginPath(); x.moveTo(40, 150 + j * 38); x.lineTo(w - 40 - ((j * 53) % 120), 150 + j * 38); x.stroke(); }
    if (n) { x.strokeStyle = fa; x.lineWidth = 16; x.beginPath(); x.arc(w * 0.62, h * 0.76, 120, 0, 7); x.stroke(); x.fillStyle = fa; x.font = "900 230px 'Inter Display', Inter, sans-serif"; x.fillText(n, w * 0.62, h * 0.77 + 8); }
    t.needsUpdate = true; };
  g.userData.setze(fach, note, farbe); return g; };
Object.assign(ALLE, { goldstift, klassenarbeit });

// ---------- Tunnel und Geschichte (15.12., Folge 16 „Tunnel“, Issue #51: Tunnel von Cu Chi) ----------
// Falltür im Boden: Loch (dunkler Verlauf, wirkt tief) mit Holzrahmen, Leiterholme, Klappe an der Hinterkante (−z). Mitte = Loch, Boden y = 0.
// offen 0…1 (1 = Klappe senkrecht nach hinten), laub: Laub auf der Klappe (getarnter Eingang wie in Cu Chi), userData.setze(offen), userData.glut(0…1) = warmes Licht von unten.
// Figur „steckt im Loch“: Figur mit y ≈ −2 in die Lochmitte stellen – die Lochfläche verdeckt den Körper darunter (Boden ist undurchsichtig).
export const falltuer = ({ breite = 2.4, tiefe = 2.4, offen = 1, laub = false, holz = "#7a5232", leiter = true } = {}) => { const g = new THREE.Group(), hm = mat(holz, 0.8);
  const lochTex = tex(256, 256, (x, w, h) => { const r = x.createRadialGradient(w / 2, h / 2, 6, w / 2, h / 2, w * 0.72); r.addColorStop(0, "#020101"); r.addColorStop(0.55, "#120a05"); r.addColorStop(1, "#4a2e18"); x.fillStyle = r; x.fillRect(0, 0, w, h); });
  const lochM = new THREE.MeshBasicMaterial({ map: lochTex, color: new THREE.Color(1, 1, 1) });
  const loch = an(g, new THREE.Mesh(new THREE.PlaneGeometry(breite, tiefe).rotateX(-Math.PI / 2), lochM), 0, 0.03, 0);
  for (const [w, d, x, z] of [[breite + 0.5, 0.25, 0, -tiefe / 2 - 0.125], [breite + 0.5, 0.25, 0, tiefe / 2 + 0.125], [0.25, tiefe, -breite / 2 - 0.125, 0], [0.25, tiefe, breite / 2 + 0.125, 0]]) an(g, rb(w, 0.14, d, 0.04, hm), x, 0.07, z);
  if (leiter) { const lm = mat("#a87a4a", 0.85); for (const sx of [-1, 1]) an(g, rb(0.12, 0.9, 0.12, 0.03, lm), sx * 0.5, 0.2, -tiefe / 2 + 0.35); an(g, rb(1.1, 0.09, 0.09, 0.03, lm), 0, 0.42, -tiefe / 2 + 0.35); }
  const klappe = new THREE.Group(); klappe.position.set(0, 0.14, -tiefe / 2); g.add(klappe);
  const brett = new THREE.Group(); brett.position.z = tiefe / 2; klappe.add(brett); const n = 5;
  for (let i = 0; i < n; i++) an(brett, rb(breite / n - 0.04, 0.12, tiefe, 0.03, mat(i % 2 ? holz : new THREE.Color(holz).multiplyScalar(0.88), 0.8)), -breite / 2 + (i + 0.5) * breite / n, 0.06, 0);
  for (const z of [-tiefe * 0.3, tiefe * 0.3]) an(brett, rb(breite - 0.1, 0.1, 0.2, 0.03, hm), 0, -0.05, z);
  const ring = an(brett, new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.035, 8, 20), metall("#4a4a50")), 0, 0.14, tiefe / 2 - 0.35); ring.rotation.x = Math.PI / 2;
  if (laub) { const r = zufall(11); const farben = ["#5a8a3a", "#7a6a2a", "#8a5a2a", "#4a7a32", "#a07a3a"]; for (let i = 0; i < 70; i++) { const b = an(brett, kugel(0.22 + r() * 0.18, mat(farben[i % 5], 0.9), 8), (r() - 0.5) * (breite + 0.4), 0.16, (r() - 0.5) * (tiefe + 0.4)); b.scale.set(1, 0.18, 0.6); b.rotation.y = r() * 3; } }
  g.userData.setze = (o) => { klappe.rotation.x = -1.75 * o; };
  g.userData.glut = (q) => { lochM.color.setRGB(1 + 2.2 * q, 1 + 1.3 * q, 1 + 0.4 * q); };
  g.userData.loch = loch; g.userData.klappe = klappe; g.userData.setze(offen); return g; };
// Lehmofen (Küche im Tunnel): Lehmblock mit Feuerloch (glühende Glut, sanftes Pulsieren über userData.glut.emissiveIntensity – nie flackern),
// Kochtopf mit Deckel oben (userData.topf), Rauchrohr aus Lehm nach hinten in die Wand (Länge rohr). Vorne = +z, ca. 2,2 m hoch.
export const lehmofen = ({ lehm = "#b8744a", rohr = 3 } = {}) => { const g = new THREE.Group(), lm = mat(lehm, 0.95), dunkel = mat(new THREE.Color(lehm).multiplyScalar(0.7), 0.95);
  an(g, rb(2.8, 1.7, 2.2, 0.35, lm), 0, 0.85, 0); an(g, rb(2.4, 0.2, 1.9, 0.08, dunkel), 0, 1.75, 0);
  an(g, rb(1.2, 0.85, 0.3, 0.2, mat("#1a0c06", 0.9)), 0, 0.62, 1.0);
  const glut = new THREE.MeshStandardMaterial({ color: "#ff7a2a", emissive: new THREE.Color("#ff5a10"), emissiveIntensity: 1.6, roughness: 0.8 });
  const r = zufall(5); for (let i = 0; i < 9; i++) { const k = an(g, kugel(0.12 + r() * 0.08, glut, 8), -0.4 + r() * 0.8, 0.32 + r() * 0.12, 0.85 + r() * 0.2); k.scale.y = 0.6; }
  g.userData.glut = glut;
  const topf = new THREE.Group(); topf.position.set(0, 1.85, 0); g.add(topf); g.userData.topf = topf; const tm = mat("#2a2a30", 0.4, 0.6);
  an(topf, zyl(0.62, 0.55, 0.85, tm, 24), 0, 0.43, 0); an(topf, zyl(0.66, 0.66, 0.06, tm, 24), 0, 0.88, 0); an(topf, kugel(0.1, tm, 10), 0, 0.98, 0);
  for (const sx of [-1, 1]) an(topf, rb(0.2, 0.1, 0.1, 0.03, tm), sx * 0.72, 0.7, 0);
  const ro = an(g, zyl(0.32, 0.36, rohr, lm, 14), 0, 1.25, -1.1 - rohr / 2 + 0.3); ro.rotation.x = Math.PI / 2;
  return g; };
// Öllampe für Wandnischen: Tonschale mit Flamme (leuchtet, ohne eigenes Licht). userData.flamme sanft wiegen (nie flackern).
export const oellampe = ({ ton = "#c8804a" } = {}) => { const g = new THREE.Group();
  const s = an(g, new THREE.Mesh(new THREE.SphereGeometry(0.28, 16, 8, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), mat(ton, 0.8)), 0, 0.28, 0); s.scale.y = 0.7;
  const fl = an(g, new THREE.Mesh(new THREE.ConeGeometry(0.1, 0.36, 10), leucht(3.2, 1.9, 0.6)), 0, 0.44, 0); g.userData.flamme = fl;
  an(g, kugel(0.13, leucht(2.6, 1.3, 0.35), 10), 0, 0.34, 0); return g; };
// Geldkassette (Kasse am Tunneleingang): Metallkasten mit offenem Deckel, Geldscheine und Münzen innen. ≈ 1,2 × 0,5 × 0,8 m.
export const geldkassette = ({ farbe = "#2a5ad8" } = {}) => { const g = new THREE.Group(), m = metall(farbe);
  an(g, rb(1.2, 0.45, 0.8, 0.05, m), 0, 0.23, 0); an(g, bx(1.06, 0.04, 0.66, mat("#1a1a20", 0.8)), 0, 0.44, 0);
  const d = an(g, rb(1.2, 0.08, 0.8, 0.04, m), 0, 0.5, -0.4); d.geometry.translate(0, 0, 0.4); d.position.z = -0.4; d.rotation.x = -1.9;
  const schein = mat("#7ac87a", 0.8); for (let i = 0; i < 4; i++) { const s = an(g, bx(0.24, 0.05, 0.5, schein), -0.39 + i * 0.26, 0.47, 0); s.rotation.y = (i % 2 ? 0.08 : -0.06); }
  const gold = mat("#f0c030", 0.3, 0.8); for (let i = 0; i < 5; i++) an(g, zyl(0.07, 0.07, 0.03, gold, 12), -0.4 + i * 0.2, 0.51, 0.25);
  return g; };
// Spitzhut aus Stroh (Nón lá, Vietnam): flacher Kegel Ø 1,6 m für den Blockfiguren-Kopf, an f.userData.kopfG hängen (lokal y ≈ 1,45).
export const strohhut = ({ farbe = "#e8cf8a" } = {}) => { const g = new THREE.Group(); const k = an(g, new THREE.Mesh(new THREE.ConeGeometry(0.95, 0.62, 24, 1, true), new THREE.MeshStandardMaterial({ color: farbe, roughness: 0.9, side: THREE.DoubleSide })), 0, 0.31, 0);
  for (let i = 1; i < 4; i++) { const ri = an(g, new THREE.Mesh(new THREE.TorusGeometry(0.95 * (1 - i * 0.24), 0.012, 6, 32), mat("#b89a58", 0.9)), 0, 0.62 * i * 0.24, 0); ri.rotation.x = Math.PI / 2; } return g; };
// Schaufel (Graben): Holzstiel 2,4 m, Blatt unten. Spitze bei y = 0.
export const schaufel = () => { const g = new THREE.Group(); an(g, zyl(0.06, 0.06, 2.2, mat("#a87a4a", 0.8), 8), 0, 1.4, 0); an(g, rb(0.5, 0.14, 0.14, 0.04, mat("#a87a4a", 0.8)), 0, 2.5, 0);
  const b = an(g, rb(0.55, 0.7, 0.06, 0.08, metall("#8a9098")), 0, 0.35, 0); b.rotation.x = 0.15; return g; };
Object.assign(ALLE, { falltuer, lehmofen, oellampe, geldkassette, strohhut, schaufel });

// ======================= Crash for Parts (15.12., Probe-Video Roblox „Crash for Parts“) =======================
// Zerlegbare Autos im Roblox-Look (kantig, bunt). Maßstab wie sportwagen (Länge ≈ 4,4–5,4 × groesse 1,7). Vorne = +z, Boden y 0.
// userData.teile = [{o, art: "haube"|"tuer"|"rad"|"spoiler"}] – einzeln wegfliegen lassen mit crashSetzen (fester Zufall, flackerfrei).
// userData.koerper = Karosserie (bleibt), userData.flamme = Auspuff-Glühen (optional), userData.L = Länge lokal.
const AUTO_TYP = {
  smart:   { L: 2.8, W: 1.65, hb: 0.62, hc: 0.95, cab: [-1.2, 0.55], hood: 0.75, r: 0.36, farbe: "#f2c21a", zwei: "#1a1a20" },
  impala:  { L: 5.6, W: 2.05, hb: 0.62, hc: 0.55, cab: [-1.5, 0.6], hood: 1.9, r: 0.4, farbe: "#2aa89a", chrom: true },
  charger: { L: 5.1, W: 2.0, hb: 0.7, hc: 0.52, cab: [-1.35, 0.45], hood: 1.8, r: 0.44, farbe: "#e8641a", streifen: "#111114", hutze: true },
  jesko:   { L: 4.7, W: 2.08, hb: 0.48, hc: 0.44, cab: [-0.9, 0.55], hood: 1.6, r: 0.42, farbe: "#f4f6f8", flossen: true, keil: true },
  klein:   { L: 3.4, W: 1.7, hb: 0.62, hc: 0.68, cab: [-1.2, 0.5], hood: 1.0, r: 0.36, farbe: "#c8743a", beulen: true },
};
export const crashauto = ({ typ = "impala", farbe, groesse = 1.7, saat = 3 } = {}) => {
  const T = AUTO_TYP[typ] ?? AUTO_TYP.impala, r = zufall(saat), F = farbe ?? T.farbe; const g = new THREE.Group(), koerper = new THREE.Group(); g.add(koerper);
  const lack = new THREE.MeshPhysicalMaterial({ color: F, roughness: 0.25, metalness: 0.15, clearcoat: 1, clearcoatRoughness: 0.08 });
  const dunkel = mat("#16161a", 0.5), glas = new THREE.MeshPhysicalMaterial({ color: "#1a2a3a", roughness: 0.05, clearcoat: 1, metalness: 0.2 }), chrom = metall("#dfe3e8");
  const { L, W, hb, hc, r: R } = T, y0 = R * 0.75, yTop = y0 + hb, [c0, c1] = T.cab;
  an(koerper, rb(W, hb, L, 0.14, lack), 0, y0 + hb / 2, 0);                                                     // Unterteil
  an(koerper, bx(W * 0.98, 0.12, L * 0.98, dunkel), 0, y0 + 0.02, 0);                                          // Schweller
  if (T.zwei) { an(koerper, bx(W * 1.01, 0.14, L * 0.6, mat(T.zwei, 0.4)), 0, yTop - 0.05, -0.1); }          // Smart: schwarze Tridion-Zelle
  const cw = W * (T.keil ? 0.78 : 0.86), cl = c1 - c0, cz = (c0 + c1) / 2;
  const kab = an(koerper, rb(cw, hc, cl, 0.12, T.zwei ? mat(T.zwei, 0.4) : lack), 0, yTop + hc / 2, cz);
  for (const [z, ry] of [[c1 + 0.01, 0], [c0 - 0.01, Math.PI]]) { const s = an(koerper, bx(cw * 0.86, hc * 0.72, 0.05, glas), 0, yTop + hc * 0.52, z); s.rotation.y = ry; }
  for (const sx of [-1, 1]) an(koerper, bx(0.05, hc * 0.62, cl * 0.82, glas), sx * (cw / 2 + 0.01), yTop + hc * 0.55, cz);
  if (T.keil) { const n = an(koerper, rb(W * 0.95, 0.2, 1.3, 0.08, lack), 0, yTop - 0.06, L / 2 - 0.62); n.rotation.x = 0.12;          // flache Nase
    const sp = an(koerper, bx(0.08, 0.06, 1.0, mat("#2a7ae8", 0.3)), 0, yTop + 0.02, L / 2 - 1.1); }                              // Akzentlinie
  if (T.keil) { const mo = an(koerper, rb(W * 0.82, 0.34, L / 2 + c0 - 0.15, 0.1, lack), 0, yTop + 0.14, (c0 - L / 2) / 2 - 0.05); mo.rotation.x = -0.06;   // Motorabdeckung hinter dem Cockpit (kein Pick-up-Look)
    for (const sx of [-1, 1]) an(koerper, bx(0.06, 0.1, 0.9, mat("#111114", 0.5)), sx * 0.3, yTop + 0.32, (c0 - L / 2) / 2); }
  if (T.flossen) for (const sx of [-0.7, 0.7]) { const f = an(koerper, rb(0.08, 0.55, 1.2, 0.03, lack), sx, yTop + 0.25, -L / 2 + 0.6); f.rotation.x = -0.25; }   // Absolut: zwei Heckflossen
  if (T.streifen) for (const sx of [-0.22, 0.22]) an(koerper, bx(0.22, 0.02, L * 0.98, mat(T.streifen, 0.4)), sx, yTop + 0.005, 0);
  if (T.chrom) for (const z of [L / 2 + 0.02, -L / 2 - 0.02]) an(koerper, bx(W * 1.02, 0.18, 0.12, chrom), 0, y0 + 0.22, z);
  for (const sx of [-1, 1]) { an(koerper, bx(0.45, 0.12, 0.05, leucht(2, 1.95, 1.7)), sx * W * 0.32, yTop - 0.18, L / 2 + 0.01); an(koerper, bx(0.5, 0.1, 0.05, leucht(2.4, 0.25, 0.15)), sx * W * 0.32, yTop - 0.18, -L / 2 - 0.01); }
  if (T.beulen) for (let i = 0; i < 6; i++) { const b = an(koerper, rb(0.5 + r() * 0.4, 0.3, 0.5 + r() * 0.4, 0.12, mat("#9a5a2a", 0.85)), (r() < 0.5 ? -1 : 1) * (W / 2 - 0.08), y0 + 0.2 + r() * (hb - 0.3), (r() - 0.5) * L * 0.8); b.scale.x = 0.25; }
  const teile = [];
  const teil = (o, art) => { o.userData.basis = { p: o.position.clone(), r: o.rotation.clone() }; teile.push({ o, art }); return o; };
  const hl = T.hood; const haube = new THREE.Group(); haube.position.set(0, yTop + 0.04, L / 2 - hl / 2 - 0.05); g.add(haube);
  an(haube, rb(W * 0.94, 0.08, hl, 0.04, lack), 0, 0, 0); if (T.streifen) for (const sx of [-0.22, 0.22]) an(haube, bx(0.22, 0.02, hl * 0.98, mat(T.streifen, 0.4)), sx, 0.05, 0);
  if (T.hutze) an(haube, rb(0.7, 0.18, 0.8, 0.06, mat("#111114", 0.4)), 0, 0.12, 0); teil(haube, "haube");
  for (const sx of [-1, 1]) { const tuer = new THREE.Group(); tuer.position.set(sx * (W / 2 + 0.03), y0 + hb * 0.55, cz); g.add(tuer);
    an(tuer, rb(0.08, hb * 0.9, cl * 0.9, 0.03, T.zwei ? mat(T.zwei, 0.4) : lack), 0, 0, 0); an(tuer, bx(0.1, 0.06, 0.3, chrom), sx * 0.02, hb * 0.2, cl * 0.25); teil(tuer, "tuer"); }
  for (const [sx, sz] of [[-1, 1], [1, 1], [-1, -1], [1, -1]]) { const rad = new THREE.Group(); rad.position.set(sx * (W / 2 - 0.1), R, sz * (L / 2 - R - 0.35)); g.add(rad);
    const reifen = an(rad, zyl(R, R, 0.34, mat("#141418", 0.6), 20), 0, 0, 0); reifen.rotation.z = Math.PI / 2;
    const felge = an(rad, zyl(R * 0.6, R * 0.6, 0.36, typ === "jesko" ? metall("#2a2c30") : chrom, 14), 0, 0, 0); felge.rotation.z = Math.PI / 2; teil(rad, "rad"); }
  const auspuff = an(koerper, zyl(0.09, 0.09, 0.2, metall("#555"), 10), W * 0.3, y0 + 0.15, -L / 2 - 0.05); auspuff.rotation.x = Math.PI / 2;
  g.userData = { teile, koerper, L: L * groesse, W: W * groesse, R: R * groesse, typ };
  g.scale.setScalar(groesse); return g; };
// Crash: Teile fliegen ab t0 weg (fester Zufall je Auto), landen flach auf dem Boden (lokal y 0), rutschen aus. Karosserie sackt ein und kippt leicht.
// Aufruf pro Bild: crashSetzen(auto, t, t0, {kraft, saat}). Vor t0 sitzt alles an seinem Platz. Das Auto muss beim Crash waagerecht auf dem Boden stehen.
export const crashSetzen = (auto, t, t0, { kraft = 1, saat = 7 } = {}) => { const r = zufall(saat), dt = t - t0, G = 7.5;
  const kp = auto.userData.koerper; const e = dt > 0 ? 1 - Math.exp(-dt * 9) : 0;
  kp.scale.set(1 + 0.04 * e, 1 - 0.16 * e, 1 - 0.08 * e); kp.position.y = -0.1 * e; kp.rotation.set(0.05 * e * (r() - 0.5) * 2, 0, 0.09 * e * (r() < 0.5 ? -1 : 1));
  for (const { o, art } of auto.userData.teile) { const b = o.userData.basis; const vx = (r() - 0.5) * 6 * kraft, vy = (2.5 + r() * 4) * kraft, vz = (r() * 1.4 - 0.3) * 6 * kraft;
    const sx = Math.sign(b.p.x) || (r() < 0.5 ? -1 : 1), wx = (r() - 0.5) * 14, wy = (r() - 0.5) * 8, wz = (r() - 0.5) * 14;
    if (dt <= 0) { o.position.copy(b.p); o.rotation.copy(b.r); continue; }
    const vxs = art === "tuer" || art === "rad" ? sx * Math.abs(vx) + sx * 2 : vx;
    const yEnd = art === "rad" ? b.p.y : 0.06, h = b.p.y - yEnd, tl = (vy + Math.sqrt(vy * vy + 2 * G * Math.max(0, h))) / G;
    const flug = Math.min(dt, tl), rest = Math.max(0, dt - tl), dmp = (1 - Math.exp(-rest * 2.5)) / 2.5;
    o.position.set(b.p.x + vxs * (flug + dmp), dt < tl ? b.p.y + vy * dt - 0.5 * G * dt * dt : yEnd, b.p.z + vz * (flug + dmp));
    const fx = art === "tuer" ? 0 : 0, fz = art === "tuer" ? sx * Math.PI / 2 : 0, fy = b.r.y + wy * tl;
    if (dt < tl) o.rotation.set(b.r.x + wx * dt, b.r.y + wy * dt, b.r.z + wz * dt * (art === "rad" ? 0 : 1));
    else { const k = Math.min(1, rest / 0.22), s = k * k * (3 - 2 * k); const ax = b.r.x + wx * tl, az = b.r.z + wz * tl * (art === "rad" ? 0 : 1);
      const ziel = art === "rad" ? b.r.x + wx * tl + vz * dmp / 0.25 : fx; o.rotation.set(art === "rad" ? ziel : ax + (fx - ax) * s, fy, art === "rad" ? 0 : az + (fz - az) * s); } } };
// Münzregen: n Goldmünzen (Instanzen) spritzen ab t0 aus einem Punkt und bleiben flach liegen. m.userData.setze(t, t0, {x, y, z, kraft, boden})
export const muenzregen = ({ n = 60, saat = 11 } = {}) => { const r = zufall(saat); const D = Array.from({ length: n }, () => ({ a: r() * Math.PI * 2, v: 3 + r() * 9, up: 5 + r() * 9, w: 4 + r() * 10, dt: r() * 0.15 }));
  const geo = new THREE.CylinderGeometry(0.32, 0.32, 0.07, 18); const m = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ color: "#ffc828", metalness: 0.9, roughness: 0.25, emissive: "#6a4a00", emissiveIntensity: 0.5 }), n);
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), p = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1), s0 = new THREE.Vector3(0, 0, 0), G = 9.8;
  m.userData.setze = (t, t0, { x = 0, y = 1, z = 0, kraft = 1, boden = 0 } = {}) => { D.forEach((d, i) => { const dt = t - t0 - d.dt; if (dt < 0) { M.compose(p.set(x, y, z), q.identity(), s0); m.setMatrixAt(i, M); return; }
      const vy = d.up * kraft, h = y - boden - 0.04, tl = (vy + Math.sqrt(vy * vy + 2 * G * h)) / G, fl = Math.min(dt, tl), rest = Math.max(0, dt - tl), hor = d.v * kraft * (fl + (1 - Math.exp(-rest * 4)) / 4);
      p.set(x + Math.cos(d.a) * hor, dt < tl ? y + vy * dt - 0.5 * G * dt * dt : boden + 0.04, z + Math.sin(d.a) * hor);
      if (dt < tl) e.set(d.w * dt, d.a, d.w * 0.7 * dt); else e.set(0, d.a, 0); q.setFromEuler(e); M.compose(p, q, s1); m.setMatrixAt(i, M); }); m.instanceMatrix.needsUpdate = true; };
  m.frustumCulled = false; return m; };
// Turbo-Teil (Turbolader, glänzend): Schnecken-Gehäuse + Ansaugrohr, ≈ 0,9 m, Mitte bei (0, 0, 0). userData.glanz = Material (emissiveIntensity).
export const turbo = () => { const g = new THREE.Group(), ch = new THREE.MeshStandardMaterial({ color: "#e8ecf2", metalness: 1, roughness: 0.12, emissive: "#ffd070", emissiveIntensity: 0.25 });
  const s = an(g, new THREE.Mesh(new THREE.TorusGeometry(0.28, 0.14, 14, 28), ch), 0, 0, 0); an(g, zyl(0.2, 0.2, 0.3, ch, 20), 0, 0, 0).rotation.x = Math.PI / 2;
  const rohr = an(g, zyl(0.12, 0.12, 0.5, ch, 16), 0.42, 0.22, 0); rohr.rotation.z = Math.PI / 2; an(g, zyl(0.17, 0.17, 0.08, metall("#3a6ae8"), 16), 0, 0, 0.16).rotation.x = Math.PI / 2;
  g.userData.glanz = ch; return g; };
// Sprungschanze („riesige Startrampe“): Fahrbahn steigt entlang +z von (0, 0, 0) bis (0, hoehe, laenge), wird zum Ende steiler (Absprungwinkel ≈ 38°).
// Stützen bis zum Boden, gelb-schwarze Kanten, Geländer. userData.bahn(u) → {p: Vector3 lokal, w: Steigungswinkel} für u 0…1 (Mitte der Fahrbahn, Oberfläche).
export const schanze = ({ laenge = 46, hoehe = 18, breite = 9, saat = 5 } = {}) => { const g = new THREE.Group(), asph = mat("#3a3c42", 0.85), gelb = mat("#f2c21a", 0.5), schw = mat("#1a1a1e", 0.6), st = metall("#9aa0aa");
  const Y = (z) => hoehe * Math.pow(z / laenge, 1.8), dY = (z) => hoehe * 1.8 * Math.pow(z / laenge, 0.8) / laenge; const N = 16;
  for (let i = 0; i < N; i++) { const z0 = laenge * i / N, z1 = laenge * (i + 1) / N, zm = (z0 + z1) / 2, l = Math.hypot(z1 - z0, Y(z1) - Y(z0)) + 0.05, w = Math.atan2(Y(z1) - Y(z0), z1 - z0);
    const seg = new THREE.Group(); seg.position.set(0, (Y(z0) + Y(z1)) / 2, zm); seg.rotation.x = -w; g.add(seg);
    an(seg, bx(breite, 0.6, l, asph), 0, -0.3, 0); for (const sx of [-1, 1]) { an(seg, bx(0.4, 0.62, l, i % 2 ? gelb : schw), sx * (breite / 2 + 0.2), -0.29, 0); an(seg, bx(0.12, 1.1, l, st), sx * (breite / 2 + 0.35), 0.55, 0); }
    an(seg, bx(0.25, 0.01, l * 0.5, mat("#f4f4f4", 0.6)), 0, 0.005, 0);
    const hy = Y(zm) - 0.6; if (hy > 0.4) for (const sx of [-1, 1]) an(g, bx(0.6, hy, 0.6, st), sx * (breite / 2 - 0.5), hy / 2, zm); }
  for (let i = 1; i < N; i += 2) { const z = laenge * i / N, hy = Y(z) - 0.6; if (hy > 1) { const q = an(g, bx(breite - 1, 0.3, 0.3, st), 0, hy * 0.5, z); } }
  const fahne = (sx) => { const m = an(g, zyl(0.12, 0.12, 6, st, 8), sx * (breite / 2 + 1), hoehe + 3, laenge - 0.5); an(g, bx(0.05, 1.6, 2.4, mat(sx < 0 ? "#e83a3a" : "#2a6ae8", 0.6)), sx * (breite / 2 + 1), hoehe + 5.2, laenge + 0.7); };
  fahne(-1); fahne(1);
  g.userData.bahn = (u) => { const z = laenge * Math.min(1, Math.max(0, u)); return { p: new THREE.Vector3(0, Y(z), z), w: Math.atan(dY(z)) }; }; g.userData.laenge = laenge; g.userData.hoehe = hoehe;
  return g; };
// Garage/Werkstatt: Halle (breite × tiefe × hoehe), Front (+z) mit Rolltor (userData.tor(q): 0 zu … 1 offen), innen Werkbank, Werkzeugwand,
// Reifenstapel, Licht (userData.licht = PointLight). Wände innen und außen sichtbar (Kamera darf hinein). Boden y 0.
export const garage = ({ breite = 12, tiefe = 12, hoehe = 7, wand = "#e8d8b8", dach = "#5a6a7a", tor = "#c8ccd4", saat = 4 } = {}) => { const g = new THREE.Group(), wm = mat(wand, 0.85), d = 0.4;
  an(g, bx(breite, 0.06, tiefe, mat("#9a9a9e", 0.9)), 0, 0.03, 0);
  for (const sx of [-1, 1]) an(g, bx(d, hoehe, tiefe, wm), sx * (breite / 2 - d / 2), hoehe / 2, 0);
  an(g, bx(breite, hoehe, d, wm), 0, hoehe / 2, -tiefe / 2 + d / 2); an(g, bx(breite + 0.6, 0.5, tiefe + 0.6, mat(dach, 0.7)), 0, hoehe + 0.25, 0);
  const sturz = an(g, bx(breite, 1.2, d, wm), 0, hoehe - 0.6, tiefe / 2 - d / 2);
  const th = hoehe - 1.2, tw = breite - 2 * d; const torG = new THREE.Group(); torG.position.set(0, hoehe - 1.2, tiefe / 2 - d / 2); g.add(torG);
  const lam = tex(64, 512, (x, w, h) => { x.fillStyle = tor; x.fillRect(0, 0, w, h); x.fillStyle = "rgba(0,0,0,0.18)"; for (let i = 0; i < 16; i++) x.fillRect(0, i * h / 16, w, 4); });
  const torM = an(torG, bx(tw, th, 0.12, new THREE.MeshStandardMaterial({ map: lam, roughness: 0.5, metalness: 0.4 })), 0, -th / 2, 0);
  g.userData.tor = (q) => { const k = 1 - Math.min(1, Math.max(0, q)); torM.visible = k > 0.01; torM.scale.y = Math.max(0.001, k); torM.position.y = -th * k / 2; };
  const holz = mat("#a8743a", 0.7); const bank = new THREE.Group(); bank.position.set(-breite / 2 + 1.4, 0, -tiefe / 2 + 2.2); g.add(bank);
  an(bank, bx(1.6, 0.18, 4.5, holz), 0, 2.4, 0); for (const z of [-2, 2]) for (const x of [-0.6, 0.6]) an(bank, bx(0.14, 2.4, 0.14, holz), x, 1.2, z);
  const brett = an(g, bx(0.1, 2.8, 5, mat("#d8c8a0", 0.8)), -breite / 2 + d + 0.06, 4.2, -tiefe / 2 + 2.6);
  const r = zufall(saat); for (let i = 0; i < 7; i++) { const w = an(g, bx(0.06, 0.9 + r() * 0.6, 0.18, metall(["#c8ccd4", "#e83a3a", "#2a6ae8"][i % 3])), -breite / 2 + d + 0.15, 4.2 + (r() - 0.5) * 1.2, -tiefe / 2 + 0.6 + i * 0.65); w.rotation.x = (r() - 0.5) * 0.5; }
  for (let i = 0; i < 4; i++) { const rf = an(g, zyl(0.75, 0.75, 0.5, mat("#18181c", 0.7), 20), breite / 2 - 1.3, 0.25 + i * 0.5, -tiefe / 2 + 1.4); }
  for (let i = 0; i < 3; i++) an(g, bx(2.4, 0.1, 0.2, leucht(2.6, 2.6, 2.4)), 0, hoehe - 0.08, -tiefe / 2 + 2 + i * (tiefe - 3) / 2);
  const licht = new THREE.PointLight("#fff2d8", 0, 30, 1.6); licht.position.set(0, hoehe - 1, 0); g.add(licht); g.userData.licht = licht; g.userData.th = th;
  g.userData.tor(0); return g; };
// Schraubenschlüssel ≈ 0,9 m (passt in die Hand), Längsachse +y, Griffmitte bei (0, 0, 0)
export const schluessel = ({ farbe = "#c8ccd4" } = {}) => { const g = new THREE.Group(), m = metall(farbe); an(g, bx(0.12, 0.8, 0.05, m), 0, 0, 0);
  for (const [y, s] of [[0.48, 1], [-0.48, -1]]) { const k = an(g, new THREE.Mesh(new THREE.TorusGeometry(0.11, 0.045, 8, 16, Math.PI * 1.5), m), 0, y, 0); k.rotation.z = s > 0 ? -Math.PI * 0.25 : Math.PI * 0.75; } return g; };
// Berg (Low-Poly-Kegel mit Schneekappe), Unterkante y 0, Höhe hoehe. Fester Zufall.
export const berg = ({ hoehe = 120, breite = 1.4, saat = 2 } = {}) => { const g = new THREE.Group(), r = zufall(saat);
  const geo = new THREE.ConeGeometry(hoehe * breite * 0.5, hoehe, 9, 4); const pos = geo.attributes.position; for (let i = 0; i < pos.count; i++) { const y = pos.getY(i); if (y < hoehe / 2 - 1) { pos.setX(i, pos.getX(i) * (0.85 + r() * 0.3)); pos.setZ(i, pos.getZ(i) * (0.85 + r() * 0.3)); } }
  geo.computeVertexNormals(); an(g, new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: "#6a8a5a", roughness: 0.95, flatShading: true })), 0, hoehe / 2, 0);
  const kap = new THREE.ConeGeometry(hoehe * breite * 0.5 * 0.3, hoehe * 0.3, 9, 1); an(g, new THREE.Mesh(kap, new THREE.MeshStandardMaterial({ color: "#f4f8fc", roughness: 0.8, flatShading: true })), 0, hoehe * 0.86, 0); return g; };
// Kleines Raumschiff (Untertasse mit Kuppel und Lichterring), Durchmesser ≈ 10 m. userData.lichter = Material.
export const raumschiff = ({ farbe = "#b8c4d4", kuppel = "#7ae0ff" } = {}) => { const g = new THREE.Group(), m = metall(farbe);
  const s = an(g, kugel(5, m, 28), 0, 0, 0); s.scale.set(1, 0.24, 1); an(g, kugel(2, new THREE.MeshPhysicalMaterial({ color: kuppel, roughness: 0.05, transmission: 0, clearcoat: 1, emissive: kuppel, emissiveIntensity: 0.35 }), 20), 0, 0.9, 0);
  const lm = leucht(3, 2.4, 0.8); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; an(g, kugel(0.25, lm, 8), Math.cos(a) * 4.4, -0.2, Math.sin(a) * 4.4); } g.userData.lichter = lm; return g; };
Object.assign(ALLE, { crashauto, turbo, schanze, garage, schluessel, berg, raumschiff });

// ======================= Dschungel / Cu Chi (16.12., Folge 17 „Der Tunnel“, Geschichte #51) =======================
// Termitenhügel (getarntes Luftloch der Tunnel von Cu Chi): klumpiger Lehmkegel ≈ 3 m hoch, oben seitlich ein kleines dunkles Luftloch.
// Unterkante y = 0, Loch zeigt nach +z (userData.loch = Lochmitte lokal).
export const termitenhuegel = ({ farbe = "#a8744a", hoehe = 3 } = {}) => { const g = new THREE.Group(), r = zufall(13), m = mat(farbe, 0.97), dm = mat(new THREE.Color(farbe).multiplyScalar(0.82), 0.97);
  const k = an(g, new THREE.Mesh(new THREE.ConeGeometry(1.5, hoehe, 14, 4), m), 0, hoehe / 2, 0); k.scale.set(1, 1, 0.9);
  for (let i = 0; i < 9; i++) { const a = r() * Math.PI * 2, y = 0.3 + r() * hoehe * 0.6, rr = 1.5 * (1 - y / hoehe) * 0.85; const b = an(g, kugel(0.35 + r() * 0.3, i % 2 ? m : dm, 10), Math.cos(a) * rr, y, Math.sin(a) * rr * 0.9); b.scale.y = 1.3; }
  for (let i = 0; i < 3; i++) { const s = an(g, new THREE.Mesh(new THREE.ConeGeometry(0.35, 1.0 + r() * 0.6, 8), dm), (r() - 0.5) * 0.8, hoehe - 0.1 + r() * 0.2, (r() - 0.5) * 0.6); s.rotation.z = (r() - 0.5) * 0.4; }
  const loch = an(g, new THREE.Mesh(new THREE.CircleGeometry(0.17, 16), new THREE.MeshBasicMaterial({ color: "#0a0503" })), 0, hoehe * 0.62, 0.62); loch.rotation.x = -0.35; g.userData.loch = loch.position.clone();
  return g; };
// Hubschrauber (Silhouette am Abendhimmel, keine Abzeichen): olivgrüner Rumpf mit Glaskanzel, Heckausleger, Kufen. userData.rotor (oben) und
// userData.heck (Heckrotor) drehen. Länge ≈ 13 m, Unterkante (Kufen) y = 0, vorne = +z.
export const hubschrauber = ({ farbe = "#4a5a3a" } = {}) => { const g = new THREE.Group(), m = mat(farbe, 0.6), d = mat("#2a2e26", 0.6), glas = mat("#8ab0c8", 0.15, 0.3);
  const rumpf = an(g, kugel(1.5, m, 20), 0, 2.2, 1.0); rumpf.scale.set(1, 1, 1.75); const k = an(g, kugel(1.1, glas, 18), 0, 2.4, 2.9); k.scale.set(1.05, 0.95, 0.9);
  const heck = an(g, zyl(0.22, 0.45, 7.2, m, 10), 0, 2.6, -4.4); heck.rotation.x = Math.PI / 2 - 0.05; an(g, rb(0.15, 1.6, 1.0, 0.06, m), 0, 3.3, -7.9);
  for (const sx of [-1, 1]) { an(g, rb(0.14, 0.14, 4.6, 0.06, d), sx * 1.25, 0.1, 1.0); for (const z of [0, 2]) an(g, rb(0.1, 1.0, 0.1, 0.04, d), sx * 1.1, 0.6, z); }
  an(g, zyl(0.18, 0.18, 0.7, d, 8), 0, 3.85, 1.0); const rotor = new THREE.Group(); rotor.position.set(0, 4.2, 1.0); g.add(rotor);
  for (const a of [0, Math.PI / 2]) { const b = an(rotor, rb(13, 0.08, 0.4, 0.04, d)); b.rotation.y = a; } g.userData.rotor = rotor;
  const hr = new THREE.Group(); hr.position.set(0.15, 3.4, -8.0); g.add(hr); an(hr, rb(0.06, 2.0, 0.22, 0.03, d)); g.userData.heck = hr;
  return g; };
// Stelzenhütte (Dorf am Dschungelrand): Bambus-Plattform auf Pfählen, Wände aus Flechtwerk, steiles Strohdach. Breite ≈ 7 m, vorne = +z.
export const stelzenhuette = ({ breite = 7, tiefe = 5.5, saat = 3 } = {}) => { const g = new THREE.Group(), r = zufall(saat), holz = mat("#8a6a42", 0.85), wand = mat("#c8a46a", 0.95), stroh = mat("#b8944a", 0.95);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) an(g, zyl(0.16, 0.18, 1.8, holz, 8), sx * (breite / 2 - 0.3), 0.9, sz * (tiefe / 2 - 0.3));
  an(g, rb(breite, 0.25, tiefe, 0.05, holz), 0, 1.85, 0); an(g, rb(breite - 0.4, 2.8, tiefe - 0.4, 0.05, wand), 0, 3.35, 0);
  an(g, bx(1.4, 2.0, 0.1, mat("#3a2a1a", 0.9)), -0.8, 2.95, tiefe / 2 - 0.15); an(g, bx(1.2, 0.9, 0.1, mat("#2a1e12", 0.9)), 1.9, 3.6, tiefe / 2 - 0.15);
  const dach = an(g, new THREE.Mesh(new THREE.ConeGeometry(Math.max(breite, tiefe) * 0.78, 3.4, 4, 1), stroh), 0, 6.4, 0); dach.rotation.y = Math.PI / 4; dach.scale.set(breite / Math.max(breite, tiefe), 1, tiefe / Math.max(breite, tiefe));
  const l = an(g, new THREE.Group(), -0.8, 0, tiefe / 2 + 0.8); for (const sx of [-0.45, 0.45]) { const s = an(l, rb(0.1, 2.2, 0.1, 0.03, holz), sx, 1.0, 0); s.rotation.x = -0.4; } for (let i = 0; i < 4; i++) an(l, rb(0.9, 0.07, 0.08, 0.02, holz), 0, 0.3 + i * 0.45, 0.4 - i * 0.18);
  return g; };
Object.assign(ALLE, { termitenhuegel, hubschrauber, stelzenhuette });

// ---------- Zeit anhalten (17.12., Folge 18 „Zeit anhalten“) ----------
// ballonfeld({n, breite, tiefe, y0, y1, saat}): n Luftballons (Instanzen, je Ballon + Knoten + Schnur) in einem Quader über dem Boden verteilt
// (Mitte lokal 0, Breite x, Tiefe z, Höhe y0…y1). Wirkt aus der Luft wie „zehntausend Ballons über der Stadt“. Feste Lage (Zufall mit saat) →
// flackerfrei. userData.setze(dt): dt = 0 → erstarrt (Zeit steht); dt > 0 → Ballons steigen weiter und wiegen sich (Zeit läuft wieder).
export const ballonfeld = ({ n = 1500, breite = 120, tiefe = 120, y0 = 8, y1 = 60, saat = 11, groesse = 1 } = {}) => {
  const g = new THREE.Group(), r = zufall(saat), FARBEN = ["#ff4a5a", "#ffd23a", "#4ab8ff", "#5ad85a", "#c85aff", "#ff8a3a", "#ff7ac8", "#ffffff"];
  const bG = new THREE.SphereGeometry(0.9, 14, 10).scale(1, 1.22, 1), kG = new THREE.ConeGeometry(0.16, 0.3, 8), sG = new THREE.CylinderGeometry(0.025, 0.025, 3.2, 4);
  const ball = new THREE.InstancedMesh(bG, new THREE.MeshPhysicalMaterial({ roughness: 0.22, clearcoat: 1, clearcoatRoughness: 0.15 }), n);
  const knot = new THREE.InstancedMesh(kG, new THREE.MeshStandardMaterial({ roughness: 0.5 }), n), schnur = new THREE.InstancedMesh(sG, mat("#f4f4f4", 0.8), n);
  [ball, knot, schnur].forEach(m => { m.frustumCulled = false; g.add(m); });
  const D = [], c = new THREE.Color();
  for (let i = 0; i < n; i++) { const d = { x: (r() - 0.5) * breite, y: y0 + r() * (y1 - y0), z: (r() - 0.5) * tiefe, s: (0.85 + r() * 0.35) * groesse, v: 1.2 + r() * 1.4, ph: r() * 6.28, kz: (r() - 0.5) * 0.3, kx: (r() - 0.5) * 0.3 };
    D.push(d); c.set(FARBEN[i % FARBEN.length]); ball.setColorAt(i, c); knot.setColorAt(i, c); }
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), p = new THREE.Vector3(), s = new THREE.Vector3(), o = new THREE.Vector3();
  g.userData.setze = (dt = 0) => { for (let i = 0; i < n; i++) { const d = D[i]; const wx = dt > 0 ? Math.sin(dt * 0.9 + d.ph) * 0.5 * Math.min(1, dt) : 0, wz = dt > 0 ? Math.cos(dt * 0.8 + d.ph) * 0.5 * Math.min(1, dt) : 0;
      const y = d.y + dt * d.v; e.set(d.kx, 0, d.kz); q.setFromEuler(e); s.setScalar(d.s);
      p.set(d.x + wx, y, d.z + wz); m4.compose(p, q, s); ball.setMatrixAt(i, m4);
      o.set(0, -1.12, 0).applyQuaternion(q).multiplyScalar(d.s); p.set(d.x + wx + o.x, y + o.y, d.z + wz + o.z); m4.compose(p, q, s); knot.setMatrixAt(i, m4);
      o.set(0, -2.9, 0).applyQuaternion(q).multiplyScalar(d.s); p.set(d.x + wx + o.x, y + o.y, d.z + wz + o.z); m4.compose(p, q, s); schnur.setMatrixAt(i, m4); }
    [ball, knot, schnur].forEach(m => m.instanceMatrix.needsUpdate = true); };
  g.userData.setze(0); return g; };
// eistropfen({n, radius, hoehe, saat}): erstarrte Wassertropfen (Glas-Kugeln) im Bogen um einen Brunnenstrahl – „das Wasser steht in der Luft“.
// Mitte lokal 0 = Strahl-Fuß; Tropfen fallen (bis y = boden) in n Bögen von der Strahlspitze (hoehe) nach außen bis radius. userData.setze(dt): dt > 0 → Tropfen
// fallen weiter (Schleife), dt = 0 → erstarrt.
export const eistropfen = ({ n = 140, radius = 4.2, hoehe = 6.4, boden = 0.6, saat = 4 } = {}) => {
  const g = new THREE.Group(), r = zufall(saat);
  const m = new THREE.InstancedMesh(new THREE.SphereGeometry(0.07, 10, 8).scale(1, 1.35, 1), new THREE.MeshPhysicalMaterial({ color: "#d8f2ff", roughness: 0.04, transmission: 0.2, transparent: true, opacity: 0.85, clearcoat: 1 }), n);
  m.frustumCulled = false; g.add(m); const D = []; for (let i = 0; i < n; i++) D.push({ a: (i / n) * Math.PI * 2 * 7 + r() * 0.3, u: r(), rr: radius * (0.8 + r() * 0.3), s: 0.7 + r() * 0.6 });
  const m4 = new THREE.Matrix4(), p = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3();
  g.userData.setze = (dt = 0) => { for (let i = 0; i < n; i++) { const d = D[i], u = (d.u + dt * 0.9) % 1, rr = d.rr * u;
      p.set(Math.cos(d.a) * rr, hoehe + 1.4 * Math.sin(u * Math.PI * 0.7) - (hoehe - boden) * u * u, Math.sin(d.a) * rr); s.setScalar(d.s); m4.compose(p, q, s); m.setMatrixAt(i, m4); }
    m.instanceMatrix.needsUpdate = true; };
  g.userData.setze(0); return g; };
Object.assign(ALLE, { ballonfeld, eistropfen });

// ---------- Trabant (19.12., Folge 19 „Mauerfall“): kleiner kastiger DDR-Wagen, zweifarbig (helles Dach), runde Scheinwerfer, schmale Räder.
// Länge ca. 8,5 (≈ 3,5 m), vorne = +z. trabi({ farbe, dach, groesse })
export const trabi = ({ farbe = "#a8c8d8", dach = "#f4f0e6", groesse = 1.7 } = {}) => { const g = new THREE.Group(), lack = new THREE.MeshPhysicalMaterial({ color: farbe, roughness: 0.45, clearcoat: 0.4 });
  const dm = new THREE.MeshPhysicalMaterial({ color: dach, roughness: 0.5, clearcoat: 0.3 }), glas = new THREE.MeshPhysicalMaterial({ color: "#1e2a36", roughness: 0.05, clearcoat: 1, metalness: 0.2 });
  an(g, rb(1.9, 0.62, 4.9, 0.16, lack), 0, 0.68, 0);                                   // Wanne
  an(g, rb(1.84, 0.2, 1.3, 0.08, lack), 0, 1.02, 1.7).rotation.x = 0.06;                // Haube vorn
  an(g, rb(1.8, 0.18, 0.9, 0.08, lack), 0, 1.0, -1.95);                                 // Kofferraum
  const kab = an(g, rb(1.76, 0.62, 2.4, 0.12, glas), 0, 1.3, -0.25);                     // Kabine (Glas)
  an(g, rb(1.8, 0.12, 2.3, 0.06, dm), 0, 1.64, -0.3);                                   // helles Dach
  for (const sx of [-1, 1]) { an(g, bx(0.06, 0.6, 0.08, lack), sx * 0.88, 1.3, 0.55); an(g, bx(0.06, 0.6, 0.08, lack), sx * 0.88, 1.3, -1.35); an(g, bx(0.06, 0.6, 0.08, lack), sx * 0.88, 1.3, -0.4); }
  an(g, bx(1.7, 0.08, 0.1, metall("#c8ccd4")), 0, 0.42, 2.47); an(g, bx(1.7, 0.08, 0.1, metall("#c8ccd4")), 0, 0.42, -2.47);   // Stoßstangen
  for (const sx of [-0.62, 0.62]) { const s = an(g, zyl(0.17, 0.17, 0.06, leucht(2, 1.95, 1.7), 16), sx, 0.82, 2.46); s.rotation.x = Math.PI / 2; an(g, bx(0.3, 0.14, 0.05, leucht(2.2, 0.3, 0.2)), sx, 0.82, -2.46); }
  an(g, bx(0.9, 0.18, 0.04, mat("#2a2a2e", 0.6)), 0, 0.66, 2.46);                       // Kühlergrill
  for (const [x, z] of [[-0.86, 1.55], [0.86, 1.55], [-0.86, -1.55], [0.86, -1.55]]) { const rd = an(g, zyl(0.34, 0.34, 0.24, mat("#141418", 0.6), 18), x, 0.34, z); rd.rotation.z = Math.PI / 2; const fg = an(g, zyl(0.2, 0.2, 0.26, mat("#e8e4da", 0.5), 12), x, 0.34, z); fg.rotation.z = Math.PI / 2; }
  g.scale.setScalar(groesse); return g; };

// ---------- Hammer (19.12., Folge 19 „Mauerfall“: Mauerspechte). Stiel entlang +y (Griff unten bei y 0), Kopf oben quer (x). Länge ca. 1,4.
export const hammer = ({ stiel = "#b07a46", kopf = "#5a5e66" } = {}) => { const g = new THREE.Group();
  an(g, zyl(0.07, 0.08, 1.35, mat(stiel, 0.6), 10), 0, 0.68, 0); const k = an(g, rb(0.62, 0.24, 0.24, 0.05, metall(kopf)), 0, 1.38, 0); g.userData.kopf = k; return g; };

// ---------- Eltern-Tausch (20.12., Folge 20) ----------
// Vertrag: Blatt 1,1 × 1,5 m mit Überschrift, Schreiblinien, Unterschrift(en) und Kleingedrucktem unten. Beidseitig sichtbar, Vorderseite +z.
// userData.setze({titel, text, unterschrift, klein, lupe}) zeichnet neu: lupe = true vergrößert das Kleingedruckte in einem roten Kasten (lesbar im Video).
// Texte vorher mit B.T(...) auflösen. Halten wie die Klassenarbeit (Mitte der Hände, lookAt Kamera).
export const vertrag = (o = {}) => { const c = document.createElement("canvas"); c.width = 560; c.height = 760;
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const g = new THREE.Group(); an(g, new THREE.Mesh(new THREE.PlaneGeometry(1.1, 1.5), new THREE.MeshStandardMaterial({ map: t, roughness: 0.85, side: THREE.DoubleSide })));
  const F = (px) => `900 ${px}px 'Inter Display', Inter, sans-serif`;
  const pass = (x, s, px, max) => { x.font = F(px); while (x.measureText(s).width > max && px > 12) { px -= 2; x.font = F(px); } return px; };
  g.userData.setze = (p = {}) => { const q = { titel: "VERTRAG", text: "24 STUNDEN TAUSCH", unterschrift: "", klein: "", lupe: false, ...o, ...p };
    const x = c.getContext("2d"), w = c.width, h = c.height; x.fillStyle = "#fbfaf2"; x.fillRect(0, 0, w, h);
    x.strokeStyle = "#c8a85a"; x.lineWidth = 10; x.strokeRect(16, 16, w - 32, h - 32);
    x.fillStyle = "#1e2a5a"; x.textAlign = "center"; x.textBaseline = "middle"; pass(x, q.titel, 84, w - 80); x.fillText(q.titel, w / 2, 90);
    x.fillStyle = "#c82a2a"; pass(x, q.text, 52, w - 80); x.fillText(q.text, w / 2, 175);
    x.strokeStyle = "#9aa6bf"; x.lineWidth = 6; x.lineCap = "round"; for (let j = 0; j < 6; j++) { x.beginPath(); x.moveTo(50, 245 + j * 34); x.lineTo(w - 50 - ((j * 61) % 110), 245 + j * 34); x.stroke(); }
    x.strokeStyle = "#1e2a5a"; x.lineWidth = 4; x.beginPath(); x.moveTo(60, 530); x.lineTo(w - 60, 530); x.stroke();
    if (q.unterschrift) { x.strokeStyle = "#1a3ac8"; x.lineWidth = 6; x.beginPath(); const s0 = 90; x.moveTo(s0, 515);
      for (let i = 0; i < 26; i++) x.lineTo(s0 + i * 15, 515 - 22 * Math.sin(i * 1.3) - (i % 5 === 0 ? 26 : 0)); x.stroke();
      x.fillStyle = "#1e2a5a"; pass(x, q.unterschrift, 28, w - 120); x.fillText(q.unterschrift, w / 2, 560); }
    if (q.klein) { x.fillStyle = "#5a6070"; x.font = F(15); x.fillText(q.klein, w / 2, 640); x.fillText("§ 1  § 2  § 3  § 4  § 5  § 6  § 7", w / 2, 662); }
    if (q.lupe && q.klein) { x.fillStyle = "rgba(255,255,255,0.96)"; x.strokeStyle = "#e02a2a"; x.lineWidth = 10; x.beginPath(); x.roundRect(34, 300, w - 68, 300, 24); x.fill(); x.stroke();
      x.fillStyle = "#e02a2a"; const teile = q.klein.split(" | "); teile.forEach((s, i) => { pass(x, s, 66, w - 110); x.fillText(s, w / 2, 450 + (i - (teile.length - 1) / 2) * 86); }); }
    t.needsUpdate = true; };
  g.userData.setze(); return g; };
// Pizzakarton (≈ 1,3 × 0,2 × 1,3 m, Blockfiguren-Maßstab), Deckel mit rotem Kreis-Logo und Schrift; pizzastapel({n}) = Turm aus n Kartons,
// jeder leicht verdreht (Unterkante y = 0). Logo-Text vorher mit B.T(...) auflösen.
const PIZZA_TEX = {};
export const pizzakarton = ({ text = "PIZZA" } = {}) => { const g = new THREE.Group();
  const top = PIZZA_TEX[text] ??= tex(256, 256, (x, w, h) => { x.fillStyle = "#e8d2a8"; x.fillRect(0, 0, w, h); x.strokeStyle = "#c8a878"; x.lineWidth = 6; x.strokeRect(8, 8, w - 16, h - 16);
    x.fillStyle = "#d8322a"; x.beginPath(); x.arc(w / 2, h * 0.44, w * 0.27, 0, 7); x.fill(); x.fillStyle = "#ffd23a"; x.beginPath(); x.arc(w / 2, h * 0.44, w * 0.2, 0, 7); x.fill();
    x.fillStyle = "#d8322a"; for (const [a, r] of [[0.3, 0.1], [2.2, 0.12], [4.1, 0.09], [5.4, 0.05]]) { x.beginPath(); x.arc(w / 2 + Math.cos(a) * r * w, h * 0.44 + Math.sin(a) * r * w, w * 0.035, 0, 7); x.fill(); }
    x.fillStyle = "#a8221a"; x.font = "900 40px 'Inter Display', Inter, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(text, w / 2, h * 0.84); });
  const km = mat("#dcc49a", 0.85), tm = new THREE.MeshStandardMaterial({ map: top, roughness: 0.85 });
  const k = an(g, rb(1.3, 0.2, 1.3, 0.03, km), 0, 0.1, 0); const d = an(g, new THREE.Mesh(new THREE.PlaneGeometry(1.26, 1.26).rotateX(-Math.PI / 2), tm), 0, 0.202, 0);
  return g; };
export const pizzastapel = ({ n = 10, text = "PIZZA", saat = 5 } = {}) => { const g = new THREE.Group(), r = zufall(saat);
  for (let i = 0; i < n; i++) { const p = pizzakarton({ text }); p.position.set((r() - 0.5) * 0.08, i * 0.205, (r() - 0.5) * 0.08); p.rotation.y = (r() - 0.5) * 0.25; g.add(p); } return g; };
Object.assign(ALLE, { vertrag, pizzakarton, pizzastapel });

// Losrad (q07 „Silvester-Los“, 25.12.): goldene Lostrommel auf einem Gestell, ca. 3,3 Figuren hoch (≈ „sechs Meter“), voller Karten.
// Trommel = Drahtkorb (Ringe + Stäbe + leicht durchsichtige Hülle), dreht um die x-Achse (userData.dreh(winkel)), Klappe auf der Hülle
// (userData.klappe(0…1)), roter Knopf ganz oben (userData.knopf, userData.druck(0…1)), Schildfläche vorne am Sockel (userData.schildPos).
// Innen: Instanz-Karten (userData.karten), ganz unten am Magneten die Metallkarte (userData.metall, im Trommel-System, dreht mit).
// Maße (Gruppe unskaliert): Achse y = 7,6, Trommel-Radius 4,2, Länge 7; vorne = +z.
export const losrad = ({ n = 420 } = {}) => {
  const g = new THREE.Group(), gold = new THREE.MeshStandardMaterial({ color: "#e8b83a", metalness: 0.75, roughness: 0.28 }), dunkel = new THREE.MeshStandardMaterial({ color: "#a8741a", metalness: 0.6, roughness: 0.4 });
  const AY = 7.6, R = 4.2, L = 7;
  // Sockel mit Treppe vorne und Schildfläche
  an(g, rb(11, 1.2, 7.4, 0.2, mat("#7a2030", 0.6)), 0, 0.6, 0);
  an(g, rb(11.4, 0.25, 7.8, 0.08, gold), 0, 1.25, 0);
  // Gestell: je Seite zwei schräge Stützen (A-Form) + Querholm, Lager
  for (const sx of [-1, 1]) { const x = sx * (L / 2 + 0.7);
    for (const sz of [-1, 1]) { const s = an(g, rb(0.55, 7.2, 0.55, 0.12, gold), x, 1.3 + 3.4, sz * 1.5); s.rotation.x = -sz * 0.28; }
    an(g, rb(0.7, 1.0, 1.1, 0.15, dunkel), x, AY, 0);
    const kap = an(g, zyl(0.55, 0.55, 0.5, gold, 20), x, AY, 0); kap.rotation.z = Math.PI / 2; }
  // Trommel
  const tr = new THREE.Group(); tr.position.y = AY; g.add(tr);
  for (const x of [-L / 2, -L / 6, L / 6, L / 2]) { const r = an(tr, new THREE.Mesh(new THREE.TorusGeometry(R, x === -L / 2 || x === L / 2 ? 0.24 : 0.13, 10, 48), gold), x, 0, 0); r.rotation.y = Math.PI / 2; }
  for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; const s = an(tr, zyl(0.09, 0.09, L, gold, 8), 0, Math.sin(a) * R, Math.cos(a) * R); s.rotation.z = Math.PI / 2; }
  for (const sx of [-1, 1]) { for (let i = 0; i < 6; i++) { const sp = an(tr, rb(0.12, R * 2 - 0.3, 0.12, 0.04, gold), sx * L / 2, 0, 0); sp.rotation.x = i / 6 * Math.PI; }
    const nabe = an(tr, zyl(0.7, 0.7, 0.4, dunkel, 20), sx * L / 2, 0, 0); nabe.rotation.z = Math.PI / 2; }
  const huelle = an(tr, new THREE.Mesh(new THREE.CylinderGeometry(R - 0.05, R - 0.05, L, 48, 1, true), new THREE.MeshPhysicalMaterial({ color: "#fff2c8", roughness: 0.08, transmission: 0, transparent: true, opacity: 0.16, side: THREE.DoubleSide, depthWrite: false })), 0, 0, 0);
  huelle.rotation.z = Math.PI / 2; huelle.renderOrder = 2;
  // Klappe (vorne auf der Hülle, Scharnier oben)
  const kl = new THREE.Group(); kl.position.set(0, 1.25, R + 0.02); tr.add(kl);
  const kb = new THREE.Group(); kl.add(kb);
  an(kb, rb(2.4, 0.16, 0.16, 0.05, gold), 0, 0, 0); an(kb, rb(2.4, 0.16, 0.16, 0.05, gold), 0, -2.4, 0); an(kb, rb(0.16, 2.4, 0.16, 0.05, gold), -1.2, -1.2, 0); an(kb, rb(0.16, 2.4, 0.16, 0.05, gold), 1.2, -1.2, 0);
  const kg = an(kb, new THREE.Mesh(new THREE.PlaneGeometry(2.3, 2.3), new THREE.MeshPhysicalMaterial({ color: "#fff2c8", roughness: 0.1, transparent: true, opacity: 0.22, side: THREE.DoubleSide, depthWrite: false })), 0, -1.2, 0.02);
  an(kb, kugel(0.16, dunkel, 10), 0.9, -2.2, 0.15);
  // Karten innen (dicht gepackt im unteren Teil, drehen mit)
  const r = zufall(23), farben = ["#ffffff", "#f8e8b0", "#ffd8d8", "#d8ecff", "#e0ffd8", "#f0e0ff"];
  const kartGeo = new THREE.BoxGeometry(0.9, 0.04, 0.6), km = new THREE.MeshStandardMaterial({ roughness: 0.75 });
  const im = new THREE.InstancedMesh(kartGeo, km, n); const lage = [];
  for (let i = 0; i < n; i++) { let y, z; do { const a = r() * Math.PI * 2, rr = Math.sqrt(r()) * (R - 0.45); y = Math.sin(a) * rr; z = Math.cos(a) * rr; } while (y > -R * 0.05 + (r() - 0.5) * 1.2);
    lage.push([(r() - 0.5) * (L - 0.8), y, z, r() * 6.28, r() * 6.28, r() * 6.28]); im.setColorAt(i, new THREE.Color(farben[i % farben.length])); }
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), s1 = new THREE.Vector3(1, 1, 1), p = new THREE.Vector3();
  const kartenSetzen = (wirbel = 0, t = 0) => { for (let i = 0; i < n; i++) { const [x, y, z, a, b, c] = lage[i]; const w = wirbel * (i % 7 / 7 + 0.3);
      const ang = Math.atan2(y, z) + w * Math.sin(t * 1.3 + i), rr = Math.hypot(y, z) * (1 - 0.25 * wirbel * Math.abs(Math.sin(t * 2 + i)));
      p.set(x + w * 0.4 * Math.sin(t * 3 + i), Math.sin(ang) * rr, Math.cos(ang) * rr); e.set(a + w * t * 3, b, c + w * t * 2); q.setFromEuler(e); m4.compose(p, q, s1); im.setMatrixAt(i, m4); }
    im.instanceMatrix.needsUpdate = true; };
  kartenSetzen(0); im.instanceColor.needsUpdate = true; tr.add(im);
  // Magnet + Metallkarte ganz unten innen
  const mag = new THREE.Group(); mag.position.set(-1.6, -R + 0.35, 0); tr.add(mag);
  const hu = an(mag, new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.16, 10, 20, Math.PI), mat("#d8262e", 0.5)), 0, 0.1, 0); hu.rotation.set(Math.PI / 2, 0, Math.PI);
  for (const sx of [-0.42, 0.42]) an(mag, bx(0.32, 0.1, 0.34, metall("#c8ccd4")), sx, 0.12, 0);
  const metallKarte = an(mag, rb(1.3, 0.06, 0.85, 0.04, new THREE.MeshStandardMaterial({ color: "#d8dce4", metalness: 0.95, roughness: 0.15 })), 0, 0.32, 0);
  // Knopf ganz oben auf einem Bügel über der Trommel
  const bh = AY + R + 1.5;
  for (const sx of [-1, 1]) an(g, rb(0.35, bh - AY - 0.2, 0.35, 0.1, gold), sx * (L / 2 + 0.7), (AY + bh) / 2, 0);
  an(g, rb(L + 1.75, 0.4, 0.5, 0.12, gold), 0, bh, 0);
  an(g, rb(1.2, 0.5, 1.2, 0.15, dunkel), 0, bh + 0.45, 0);
  const knopf = an(g, new THREE.Mesh(new THREE.SphereGeometry(0.55, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshPhysicalMaterial({ color: "#e81a2a", roughness: 0.25, clearcoat: 0.9 })), 0, bh + 0.7, 0);
  g.userData = { trommel: tr, karten: im, metall: metallKarte, magnet: mag, knopf, klappeGruppe: kl, AY, R, L, knopfY: bh + 0.7,
    schildPos: new THREE.Vector3(0, 0.62, 3.75), schildHoch: new THREE.Vector3(0, bh + 1.9, 0),
    dreh: (w) => { tr.rotation.x = w; }, klappe: (o) => { kb.rotation.x = -1.9 * o; }, druck: (d) => { knopf.scale.y = 1 - 0.6 * d; }, wirbel: kartenSetzen };
  return g;
};

// Pappkarton-Zuhause (q07, 25.12.): große Umzugskiste (≈ 1,5 Figuren hoch), offene Deckelklappen, ausgeschnittenes Fenster mit
// Stoffvorhang, Tür-Lasche vorne (userData.tuer(0…1)), Klebeband, „ZERBRECHLICH“-Pfeile, innen Decke + Kerze; Blechdose einzeln
// (userData.dose, kann in eine Hand). Vorne = +z, Boden y 0, innen frei bis x ±3,6 / z ±2,6.
export const pappkarton = ({ breite = 8, tiefe = 6, hoehe = 6.2 } = {}) => {
  const g = new THREE.Group(), papp = mat("#c8955a", 0.92), dunkel = mat("#a8763e", 0.95), innen = mat("#8a5e30", 0.95), band = mat("#d8b878", 0.6);
  const W = breite, D = tiefe, H = hoehe, d = 0.12;
  an(g, bx(W, H, d, papp), 0, H / 2, -D / 2);                       // Rückwand
  for (const sx of [-1, 1]) an(g, bx(d, H, D, dunkel), sx * W / 2, H / 2, 0);   // Seiten
  // Vorderwand mit Türöffnung (2,6 breit, 4,4 hoch) und Fenster rechts
  const TB = 2.6, TH = 4.4, tx = -1.4;
  an(g, bx((W / 2 + tx) - TB / 2, H, d, papp), (-W / 2 + (tx - TB / 2)) / 2, H / 2, D / 2);
  const rx0 = tx + TB / 2, rbreit = W / 2 - rx0; const FX = rx0 + rbreit / 2, FB = 1.8, FH = 1.4, FY = 3.6;
  an(g, bx(rbreit, FY - FH / 2, d, papp), FX, (FY - FH / 2) / 2, D / 2);
  an(g, bx(rbreit, H - FY - FH / 2, d, papp), FX, H - (H - FY - FH / 2) / 2, D / 2);
  for (const sx of [-1, 1]) an(g, bx((rbreit - FB) / 2, FH, d, papp), FX + sx * (FB / 2 + (rbreit - FB) / 4), FY, D / 2);
  an(g, bx(TB, H - TH, d, papp), tx, TH + (H - TH) / 2, D / 2);
  an(g, bx(W, 0.06, D, innen), 0, 0.03, 0);                           // Boden (Pappe)
  // Vorhang im Fenster (rot kariert = Geschirrtuch) und Innenseite dunkler
  const vh = an(g, new THREE.Mesh(new THREE.PlaneGeometry(FB * 0.55, FH), mat("#c83a3a", 0.9)), FX - FB * 0.22, FY, D / 2 - 0.1); vh.material.side = THREE.DoubleSide;
  an(g, bx(W - 0.3, H - 0.2, 0.04, innen), 0, H / 2, -D / 2 + 0.1);
  // Deckelklappen schräg nach außen
  for (const [w, l, x, z, rx, rz] of [[W, D / 2, 0, -D / 2, -0.5, 0], [W, D / 2, 0, D / 2, 0.55, 0], [D, D / 2, -W / 2, 0, 0, 0.6], [D, D / 2, W / 2, 0, 0, -0.45]]) {
    const k = new THREE.Group(); k.position.set(x, H, z); g.add(k); const p = an(k, bx(rz ? d : w, 0.02 + (rz ? w : d) * 0 + (rz ? 0 : 0), rz ? w : d, papp), 0, 0, 0);
    p.geometry.dispose(); p.geometry = rz ? new THREE.BoxGeometry(l, d, w) : new THREE.BoxGeometry(w, d, l); p.position.set(rz ? Math.sign(x) * l / 2 : 0, 0, rz ? 0 : Math.sign(z) * l / 2);
    k.rotation.x = rx ? -Math.sign(z) * (Math.PI / 2 - Math.abs(rx) * 1.6) * 0 + (z < 0 ? 0.9 : -0.9) * (rx ? 1 : 0) : 0; k.rotation.z = rz ? (x < 0 ? -1 : 1) * 0.9 : 0; }
  // Klebeband und Aufdruck
  an(g, bx(0.5, H + 0.01, 0.01, band), W / 2 - 1.0, H / 2, D / 2 + 0.07);
  const schrift = tex(512, 256, (x, w, h) => { x.fillStyle = "#c8955a"; x.fillRect(0, 0, w, h); x.fillStyle = "#3a2410"; x.font = "900 70px sans-serif"; x.textAlign = "center"; x.fillText("↑↑ OBEN", w / 2, 100); x.font = "800 46px sans-serif"; x.fillText("ZERBRECHLICH", w / 2, 190); });
  an(g, new THREE.Mesh(new THREE.PlaneGeometry(2.4, 1.2), new THREE.MeshStandardMaterial({ map: schrift, roughness: 0.92 })), -W / 2 - 0.07, 4.4, 0).rotation.y = -Math.PI / 2;
  // Tür-Lasche (Scharnier links)
  const tuer = new THREE.Group(); tuer.position.set(tx - TB / 2, 0, D / 2 + 0.02); g.add(tuer); an(tuer, bx(TB, TH, d, papp), TB / 2, TH / 2, 0);
  // Innen: Decke, Kissen, Kerze im Glas
  const decke = an(g, rb(3.4, 0.35, 2.6, 0.15, mat("#3a6ac8", 0.9)), -1.6, 0.2, -1.2); decke.rotation.y = 0.1;
  an(g, rb(1.2, 0.45, 0.8, 0.2, mat("#f4e8d0", 0.9)), -2.6, 0.45, -2.1);
  const kerze = an(g, zyl(0.14, 0.14, 0.5, mat("#f8f0e0", 0.6), 12), 2.2, 0.3, -1.8);
  an(g, kugel(0.08, leucht(1.6, 1.1, 0.4), 8), 2.2, 0.62, -1.8);
  // Blechdose (Familienkasse)
  const dose = new THREE.Group(); an(dose, zyl(0.32, 0.32, 0.55, metall("#b8bcc4"), 18), 0, 0.275, 0); an(dose, zyl(0.34, 0.34, 0.08, metall("#d8262e"), 18), 0, 0.57, 0);
  dose.position.set(1.2, 0.06, -0.6); g.add(dose);
  g.userData = { tuer: (o) => { tuer.rotation.y = -1.9 * o; }, dose, kerze, innen: { x: W / 2 - 0.4, z: D / 2 - 0.4 }, tuerPos: new THREE.Vector3(tx, 0, D / 2), fenster: new THREE.Vector3(FX, FY, D / 2) };
  return g;
};
