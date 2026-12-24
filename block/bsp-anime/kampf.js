// Bausteine für den Anime-Endkampf (bsp-anime, 24.12.): ECHTE 3D-Figuren (keine Pappfiguren) mit Gelenken, Ruinen-Arena unter rotem Mond,
// Effekte (Klingen-Schweif, Schockwelle, Trümmer, Funken, Staub, Flammen, Aura, Glut, Speedlines). Eigene Figuren und eigene Choreografie.
// Achsen der Figuren: schauen nach +z, rechts = −x. Posen: Winkel je Gelenk (siehe haltung()).
import { THREE, scene, mergeGeometries, renderer } from "../welt.js";
import { std } from "../bausteine.js";
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const zufall = (s) => () => ((s = (s * 16807) % 2147483647) / 2147483647);
const leinwand = (w, h, f) => { const c = document.createElement("canvas"); c.width = w; c.height = h; f(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const leucht = (farbe, glut, st = 2) => new THREE.MeshStandardMaterial({ color: farbe, emissive: glut, emissiveIntensity: st, roughness: 0.4 });
const kap = (r, l, s = 14) => new THREE.CapsuleGeometry(r, l, 6, s);
renderer.localClippingEnabled = true;

// ---------- gemeinsames Gelenk-Gerüst ----------
const geruest = () => { const R = { g: new THREE.Group(), J: {} };
  R.gelenk = (name, eltern, x, y, z) => { const j = new THREE.Group(); j.position.set(x, y, z); eltern.add(j); if (name) R.J[name] = j; return j; };
  R.teil = (geo, m, eltern, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, s = null) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); if (s) o.scale.set(s[0], s[1], s[2]); eltern.add(o); return o; };
  return R; };
// Haltung setzen. h = { huefte:[x,y,z], bauch, brust, hals, kopf, armL:{vor,seit,dreh,ell,hand:[x,y,z]}, armR, beinL:{vor,seit,knie,fuss}, beinR, tief }
export const haltung = (R, h) => { const J = R.J, a = (j, v) => { if (j) j.rotation.set(v?.[0] ?? 0, v?.[1] ?? 0, v?.[2] ?? 0); };
  a(J.huefte, h.huefte); a(J.bauch, h.bauch); a(J.brust, h.brust); a(J.hals, h.hals); a(J.kopf, h.kopf); J.huefte.position.y = R.H0 - (h.tief ?? 0) * R.H0;
  for (const [s, n] of [[1, "L"], [-1, "R"]]) { const m = h["arm" + n] ?? {}; J["oa" + n].rotation.set(-(m.vor ?? 0), m.dreh ?? 0, s * (m.seit ?? 0.12), "XZY"); J["ua" + n].rotation.set(-(m.ell ?? 0.15), 0, 0); a(J["hand" + n], m.hand);
    const b = h["bein" + n] ?? {}; J["os" + n].rotation.set(-(b.vor ?? 0), b.dreh ?? 0, s * (b.seit ?? 0.04), "XZY"); J["us" + n].rotation.set(b.knie ?? 0, 0, 0); J["fuss" + n].rotation.set(b.fuss ?? 0, 0, 0); } };
// zwei Haltungen mischen (u = 0…1), Zahlen und Felder einzeln
export const mische = (A, B, u) => { const f = (x, y) => { if (typeof x === "number" || typeof y === "number") return (x ?? 0) + ((y ?? 0) - (x ?? 0)) * u;
  if (Array.isArray(x) || Array.isArray(y)) return [0, 1, 2].map(i => (x?.[i] ?? 0) + ((y?.[i] ?? 0) - (x?.[i] ?? 0)) * u); const o = {}; for (const k of new Set([...Object.keys(x ?? {}), ...Object.keys(y ?? {})])) o[k] = f(x?.[k], y?.[k]); return o; };
  return f(A, B); };
// Haltung einer ganzen Kette Keyframes [[t, haltung], …] zur Zeit t (weich)
export const ablauf = (K, t, e = (u) => u * u * (3 - 2 * u)) => { if (t <= K[0][0]) return K[0][1]; for (let i = 0; i < K.length - 1; i++) { const [a, A] = K[i], [b, B] = K[i + 1]; if (t <= b) return mische(A, B, e((t - a) / (b - a))); } return K[K.length - 1][1]; };
export const weltPos = (o) => { o.updateWorldMatrix(true, false); return o.getWorldPosition(V(0, 0, 0)); };

// =================== DER KÄMPFER (≈ 4,6 Einheiten groß) ===================
export const kaempfer = () => { const R = geruest(), g = R.g; R.H0 = 2.3;
  const M = R.M = { haut: std({ color: "#f2d2bb", roughness: 0.62 }), haar: std({ color: "#e4ebf6", roughness: 0.32, metalness: 0.2 }), mantel: std({ color: "#18213e", roughness: 0.68 }), futter: std({ color: "#3f548c", roughness: 0.5 }),
    hose: std({ color: "#13151b", roughness: 0.8 }), stiefel: std({ color: "#1e1f26", roughness: 0.38, metalness: 0.4 }), metall: std({ color: "#aab6ca", roughness: 0.2, metalness: 0.95 }), leder: std({ color: "#3a291e", roughness: 0.62 }), dunkel: std({ color: "#0c0d11", roughness: 0.6 }),
    auge: leucht("#e0fdff", "#46e6ff", 1.0), klinge: std({ color: "#e8f0ff", roughness: 0.1, metalness: 1.0 }), schneide: leucht("#d0fbff", "#3fe2ff", 0.6) };
  const T = R.teil, J = R.gelenk;
  const wurzel = J("wurzel", g, 0, 0, 0), huefte = J("huefte", wurzel, 0, R.H0, 0);
  T(kap(0.29, 0.3), M.hose, huefte, 0, 0, 0, 0, 0, Math.PI / 2, [1, 1, 0.82]);
  const bauch = J("bauch", huefte, 0, 0.16, 0); T(kap(0.27, 0.3), M.mantel, bauch, 0, 0.24, 0, 0, 0, 0, [1.12, 1, 0.76]); T(new THREE.BoxGeometry(0.64, 0.1, 0.44), M.leder, bauch, 0, 0.02, 0);
  T(new THREE.BoxGeometry(0.12, 0.1, 0.05), std({ color: "#5c6472", roughness: 0.5, metalness: 0.7 }), bauch, 0, 0.02, 0.23);   // Gürtelschnalle (matter, spiegelt das Feuer nicht grell)
  const brust = J("brust", bauch, 0, 0.48, 0); T(kap(0.33, 0.42), M.mantel, brust, 0, 0.3, 0, 0, 0, 0, [1.3, 1, 0.8]); T(new THREE.BoxGeometry(0.3, 0.62, 0.05), M.futter, brust, 0, 0.3, 0.27);
  T(new THREE.CylinderGeometry(0.25, 0.31, 0.36, 18, 1, true, Math.PI * 0.35, Math.PI * 1.3), M.mantel, brust, 0, 0.86, -0.02);   // hoher Kragen, vorn offen
  const ruest = T(new THREE.SphereGeometry(0.24, 14, 10, 0, Math.PI * 2, 0, Math.PI / 2), M.metall, brust, -0.47, 0.66, 0, 0, 0, 0.35, [1, 0.7, 1.05]);   // Schulterpanzer rechts
  const hals = J("hals", brust, 0, 0.74, 0); T(kap(0.1, 0.16), M.haut, hals, 0, 0.12, 0);
  const kopf = J("kopf", hals, 0, 0.24, 0);
  T(new THREE.SphereGeometry(0.33, 30, 22), M.haut, kopf, 0, 0.3, 0.01, 0, 0, 0, [0.92, 1.0, 0.95]); T(new THREE.SphereGeometry(0.2, 16, 12), M.haut, kopf, 0, 0.15, 0.07, 0, 0, 0, [1.05, 0.8, 1]);
  // Anime-Augen als Schichten auf der Gesichtsfläche (Weiß, leuchtende Iris, Pupille, Glanzpunkt, dunkler Lidstrich), Brauen, Mund
  const weiss = new THREE.MeshStandardMaterial({ color: "#f4f6fa", roughness: 0.3 }), pup = new THREE.MeshBasicMaterial({ color: "#04121a" }), glanz = new THREE.MeshBasicMaterial({ color: "#ffffff" }), lid = new THREE.MeshBasicMaterial({ color: "#14161c" }), braue = std({ color: "#5b6170", roughness: 0.5 });
  R.augen = []; for (const s of [-1, 1]) { const e = R.gelenk(null, kopf, s * 0.112, 0.3, 0.303); e.rotation.set(0, s * 0.42, 0);
    T(new THREE.CircleGeometry(0.052, 24), weiss, e, 0, 0, 0.002, 0, 0, s * 0.12, [1.25, 0.66, 1]); R.augen.push(T(new THREE.CircleGeometry(0.034, 24), M.auge, e, s * -0.006, -0.002, 0.005, 0, 0, 0, [0.95, 1.05, 1]));
    T(new THREE.CircleGeometry(0.014, 16), pup, e, s * -0.006, -0.002, 0.007); T(new THREE.CircleGeometry(0.008, 12), glanz, e, s * -0.018, 0.013, 0.009);
    T(new THREE.BoxGeometry(0.135, 0.016, 0.004), lid, e, s * 0.002, 0.03, 0.007, 0, 0, s * -0.16);   // Lidstrich (scharfer Blick)
    T(new THREE.BoxGeometry(0.13, 0.022, 0.03), braue, kopf, s * 0.118, 0.392, 0.29, 0, s * 0.35, s * -0.22); }
  T(new THREE.BoxGeometry(0.085, 0.014, 0.012), new THREE.MeshBasicMaterial({ color: "#6a3a34" }), kopf, 0, 0.15, 0.268);
  T(new THREE.ConeGeometry(0.022, 0.06, 6), M.haut, kopf, 0, 0.228, 0.318, Math.PI / 2, 0, 0);
  // Haare: Stacheln nach hinten/oben, Pony nach vorn unten (eine Geometrie)
  const HG = [], M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), r = zufall(19), K0 = V(0, 0.32, 0.0);
  const stachel = (az, el, rad, h, lean = 0) => { const d = V(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el)).normalize(), b = K0.clone().add(d.clone().multiplyScalar(0.27)); const dir = d.clone().add(V(0, lean, -0.35)).normalize();
    const c = new THREE.ConeGeometry(rad, h, 7); Q.setFromUnitVectors(V(0, 1, 0), dir); M4.compose(b.clone().add(dir.clone().multiplyScalar(h * 0.42)), Q, V(1, 1, 1)); c.applyMatrix4(M4); HG.push(c); };
  for (let i = 0; i < 18; i++) stachel(Math.PI + (i / 17 - 0.5) * 3.9 + (r() - 0.5) * 0.2, 0.12 + r() * 0.95, 0.1 + r() * 0.05, 0.36 + r() * 0.26, 0.2);
  for (const [az, el, h] of [[-0.95, 0.42, 0.3], [-0.62, 0.72, 0.26], [0.62, 0.74, 0.27], [0.98, 0.44, 0.3], [0.12, 0.98, 0.22], [-0.2, 0.92, 0.2]]) stachel(az, el, 0.085, h, -0.9);   // Pony seitlich, Augen bleiben frei
  HG.push(new THREE.SphereGeometry(0.315, 22, 16).applyMatrix4(new THREE.Matrix4().compose(V(0, 0.36, -0.03), new THREE.Quaternion(), V(0.95, 0.95, 1.0))));   // Haarkappe
  R.haar = T(mergeGeometries(HG), M.haar, kopf);
  for (const [s, n] of [[1, "L"], [-1, "R"]]) {
    const oa = J("oa" + n, brust, s * 0.46, 0.62, 0); T(new THREE.SphereGeometry(0.15, 14, 10), M.mantel, oa); T(kap(0.115, 0.55), M.mantel, oa, 0, -0.38, 0);
    const ua = J("ua" + n, oa, 0, -0.78, 0); T(kap(0.1, 0.5), M.mantel, ua, 0, -0.33, 0); T(new THREE.CylinderGeometry(0.118, 0.11, 0.14, 12), M.futter, ua, 0, -0.62, 0);
    const hd = J("hand" + n, ua, 0, -0.74, 0); T(new THREE.SphereGeometry(0.1, 12, 10), M.haut, hd, 0, -0.07, 0.01, 0, 0, 0, [0.85, 1.1, 1.0]);
    const os = J("os" + n, huefte, s * 0.19, -0.05, 0); T(kap(0.15, 0.72), M.hose, os, 0, -0.52, 0);
    const us = J("us" + n, os, 0, -1.08, 0); T(kap(0.12, 0.72), M.hose, us, 0, -0.5, 0); T(new THREE.CylinderGeometry(0.138, 0.12, 0.52, 12), M.stiefel, us, 0, -0.78, 0);
    const fu = J("fuss" + n, us, 0, -1.06, 0); T(new THREE.BoxGeometry(0.22, 0.16, 0.44), M.stiefel, fu, 0, -0.06, 0.08); }
  // Mantelschöße (wehen), Scheide am linken Hüftgurt
  R.schoesse = []; for (const [x, z, ry, w] of [[0.15, -0.22, 0, 0.34], [-0.15, -0.22, 0, 0.34], [0.32, 0.0, -1.35, 0.32], [-0.32, 0.0, 1.35, 0.32], [0.2, 0.2, 0.25, 0.2], [-0.2, 0.2, -0.25, 0.2]]) {
    const h = R.gelenk(null, huefte, x, 0.1, z); h.rotation.y = ry; T(new THREE.BoxGeometry(w, 1.6, 0.035), M.mantel, h, 0, -0.8, 0); T(new THREE.BoxGeometry(w * 0.94, 1.56, 0.01), M.futter, h, 0, -0.8, z < 0 ? 0.024 : -0.024); R.schoesse.push({ h, hinten: z < 0, seite: Math.abs(x) > 0.3 }); }
  const scheide = R.gelenk("scheide", huefte, 0.33, 0.06, 0.12); scheide.rotation.set(-2.05, 0.15, 0.1); T(new THREE.BoxGeometry(0.075, 2.42, 0.15), M.dunkel, scheide, 0, 1.3, 0); T(new THREE.BoxGeometry(0.085, 0.1, 0.17), M.metall, scheide, 0, 0.1, 0);
  // Schwert: Klinge entlang lokal +y
  const sw = R.schwert = new THREE.Group(); T(new THREE.CylinderGeometry(0.034, 0.034, 0.42, 10), M.leder, sw); T(new THREE.CylinderGeometry(0.11, 0.11, 0.026, 20), M.metall, sw, 0, 0.23, 0);
  T(new THREE.BoxGeometry(0.034, 2.26, 0.1), M.klinge, sw, 0, 1.38, 0); R.schneide = T(new THREE.BoxGeometry(0.012, 2.22, 0.028), M.schneide, sw, 0, 1.37, 0.054);
  T(new THREE.ConeGeometry(0.05, 0.18, 4), M.klinge, sw, 0, 2.58, 0, 0, Math.PI / 4, 0, [0.7, 1, 2]);
  R.spitze = new THREE.Object3D(); R.spitze.position.set(0, 2.65, 0); sw.add(R.spitze); R.heft = new THREE.Object3D(); R.heft.position.set(0, 0.25, 0); sw.add(R.heft);
  R.schwertIn = (ort, raus = 0) => { if (ort === "hand") { R.J.handR.add(sw); sw.position.set(0, -0.07, -0.06); sw.rotation.set(Math.PI / 2, 0, 0); } else { scheide.add(sw); sw.position.set(0, 0.05 - raus * 2.45, 0); sw.rotation.set(0, 0, 0); } };
  R.schwertIn("scheide");
  // Mantel wehen lassen: w = Wind/Bewegung 0…2, t = Zeit
  R.wehen = (t, w = 0.5, vor = 0) => R.schoesse.forEach((s, i) => { const f = Math.sin(t * (5 + i) + i * 1.7) * 0.06 * (0.4 + w); s.h.rotation.x = s.hinten ? 0.08 + 0.55 * w + f + 0.2 * vor : s.seite ? 0.05 + 0.2 * w + f : -0.05 - 0.15 * w + f - 0.25 * vor; s.h.rotation.z = s.seite ? (s.h.position.x > 0 ? 1 : -1) * (0.1 + 0.25 * w) : 0; });
  R.leuchten = (augen, klinge) => { M.auge.emissiveIntensity = augen; M.schneide.emissiveIntensity = klinge; };
  return R; };

// =================== DER DÄMON (Figur in Menschengröße gebaut, × 8,3 skaliert ≈ 38 Einheiten) ===================
export const daemon = () => { const R = geruest(), g = R.g; R.H0 = 2.05; R.S = 8.3;
  const M = R.M = { stein: std({ color: "#3e3238", roughness: 0.58, metalness: 0.25 }), panzer: std({ color: "#54454d", roughness: 0.42, metalness: 0.45 }), horn: std({ color: "#cdbfa6", roughness: 0.55 }), umhang: std({ color: "#3a0c12", roughness: 0.85, side: THREE.DoubleSide }),
    lava: leucht("#ff8a3a", "#ff4410", 2.4), auge: leucht("#ffd2a0", "#ff3a0a", 0.4), klinge: std({ color: "#3b3337", roughness: 0.28, metalness: 0.9 }), rune: leucht("#ffb070", "#ff5a14", 1.2) };
  const T = R.teil, J = R.gelenk; const riss = (eltern, x, y, z, l, rz, b = 0.035) => T(new THREE.BoxGeometry(b, l, 0.02), M.lava, eltern, x, y, z, 0, 0, rz);
  const wurzel = J("wurzel", g, 0, 0, 0), huefte = J("huefte", wurzel, 0, R.H0, 0);
  T(kap(0.38, 0.3), M.stein, huefte, 0, 0, 0, 0, 0, Math.PI / 2, [1, 1, 0.85]);
  for (let i = 0; i < 7; i++) { const a = -1.9 + i * 0.63; T(new THREE.BoxGeometry(0.32, 0.62, 0.06), M.panzer, huefte, Math.sin(a) * 0.46, -0.3, Math.cos(a) * 0.4, 0.2 * Math.cos(a), a, 0); }   // Panzerrock
  T(new THREE.BoxGeometry(0.2, 0.16, 0.08), M.lava, huefte, 0, 0.08, 0.42);
  const bauch = J("bauch", huefte, 0, 0.2, 0); T(kap(0.42, 0.3), M.stein, bauch, 0, 0.26, 0, 0, 0, 0, [1.15, 1, 0.85]); riss(bauch, 0.1, 0.3, 0.37, 0.4, 0.4); riss(bauch, -0.14, 0.24, 0.36, 0.32, -0.6);
  const brust = J("brust", bauch, 0, 0.52, 0); T(kap(0.52, 0.42), M.stein, brust, 0, 0.36, 0, 0, 0, 0, [1.42, 1, 0.92]);
  T(new THREE.BoxGeometry(0.95, 0.6, 0.12), M.panzer, brust, 0, 0.45, 0.42, -0.12, 0, 0);   // Brustplatte
  for (const [x, y, l, rz] of [[0, 0.44, 0.5, 0.15], [0.18, 0.55, 0.3, -0.9], [-0.2, 0.36, 0.34, 0.8], [0.3, 0.3, 0.26, 0.3], [-0.05, 0.7, 0.22, -0.4]]) riss(brust, x, y, 0.49, l, rz, 0.04);
  for (const [s, n] of [[1, "L"], [-1, "R"]]) {
    const oa = J("oa" + n, brust, s * 0.78, 0.72, 0); T(new THREE.SphereGeometry(0.42, 18, 12, 0, Math.PI * 2, 0, Math.PI * 0.6), M.panzer, oa, 0, 0.05, 0, 0, 0, s * -0.25, [1.1, 0.85, 1.05]);   // Schulterpanzer
    for (let k = 0; k < 3; k++) T(new THREE.ConeGeometry(0.07, 0.42, 6), M.horn, oa, s * (0.12 + k * 0.12), 0.34 - k * 0.04, -0.1 + k * 0.1, -0.2, 0, s * -(0.35 + k * 0.2));
    T(kap(0.2, 0.5), M.stein, oa, 0, -0.42, 0); riss(oa, s * 0.05, -0.4, 0.2, 0.4, 0.2);
    const ua = J("ua" + n, oa, 0, -0.86, 0); T(kap(0.18, 0.5), M.stein, ua, 0, -0.36, 0); T(new THREE.CylinderGeometry(0.24, 0.21, 0.38, 14), M.panzer, ua, 0, -0.42, 0); riss(ua, 0, -0.42, 0.24, 0.3, 0.1);
    const hd = J("hand" + n, ua, 0, -0.8, 0); T(new THREE.BoxGeometry(0.3, 0.32, 0.3), M.stein, hd, 0, -0.12, 0.02);
    const os = J("os" + n, huefte, s * 0.27, -0.08, 0); T(kap(0.22, 0.62), M.stein, os, 0, -0.48, 0); T(new THREE.SphereGeometry(0.2, 12, 8), M.panzer, os, 0, -0.98, 0.12, 0, 0, 0, [1, 0.9, 0.7]);
    T(new THREE.ConeGeometry(0.06, 0.3, 6), M.horn, os, 0, -0.98, 0.3, Math.PI / 2, 0, 0);
    const us = J("us" + n, os, 0, -1.0, 0); T(kap(0.19, 0.58), M.stein, us, 0, -0.45, 0); T(new THREE.CylinderGeometry(0.24, 0.27, 0.5, 14), M.panzer, us, 0, -0.66, 0); riss(us, 0, -0.42, 0.21, 0.36, -0.2);
    const fu = J("fuss" + n, us, 0, -0.96, 0); T(new THREE.BoxGeometry(0.36, 0.2, 0.55), M.stein, fu, 0, -0.04, 0.1); }
  const hals = J("hals", brust, 0, 0.86, 0); T(kap(0.22, 0.2), M.stein, hals, 0, 0.12, 0);
  const kopf = J("kopf", hals, 0, 0.26, 0); T(new THREE.DodecahedronGeometry(0.36, 1), M.panzer, kopf, 0, 0.3, -0.02, 0, 0, 0, [0.92, 0.95, 1.12]);
  T(new THREE.BoxGeometry(0.56, 0.1, 0.2), M.stein, kopf, 0, 0.36, 0.27, 0.35, 0, 0);   // Brauenwulst (verschattet die Augen)
  T(new THREE.BoxGeometry(0.46, 0.22, 0.36), M.stein, kopf, 0, 0.12, 0.16); T(new THREE.BoxGeometry(0.12, 0.2, 0.1), M.stein, kopf, 0, 0.22, 0.36, 0.25, 0, 0);   // Schnauze, Nasenrücken
  R.maul = T(new THREE.BoxGeometry(0.3, 0.05, 0.05), M.lava, kopf, 0, 0.04, 0.33);
  R.kiefer = R.gelenk("kiefer", kopf, 0, 0.02, 0.0); T(new THREE.BoxGeometry(0.42, 0.12, 0.38), M.stein, R.kiefer, 0, -0.05, 0.14);
  for (let i = 0; i < 7; i++) { const x = -0.15 + i * 0.05; T(new THREE.ConeGeometry(0.018, 0.07, 5), M.horn, kopf, x, 0.03, 0.315, Math.PI, 0, 0); T(new THREE.ConeGeometry(0.018, 0.06, 5), M.horn, R.kiefer, x, 0.02, 0.3); }
  for (const s of [-1, 1]) { T(new THREE.ConeGeometry(0.035, 0.2, 6), M.horn, R.kiefer, s * 0.2, 0.06, 0.28, -0.25, 0, s * -0.2);   // Hauer
    T(new THREE.BoxGeometry(0.13, 0.022, 0.02), M.auge, kopf, s * 0.13, 0.29, 0.355, 0, s * -0.25, s * 0.32); }   // schmale, schräge Augenschlitze
  // Hörner: gebogene Ketten (das rechte Horn kann abbrechen: R.hornSpitze)
  R.hoerner = []; for (const s of [-1, 1]) { let e = R.gelenk(null, kopf, s * 0.25, 0.5, -0.02); e.rotation.set(-0.3, 0, s * -0.65); const kette = [];
    for (let k = 0; k < 7; k++) { const rr = 0.14 * (1 - k * 0.12); const st = T(new THREE.CylinderGeometry(rr * 0.86, rr, 0.26, 12), M.horn, e, 0, 0.13, 0); kette.push(st); const n2 = R.gelenk(null, e, 0, 0.26, 0); n2.rotation.set(-0.34, 0, s * 0.1); e = n2; }
    const sp = T(new THREE.ConeGeometry(0.05, 0.24, 8), M.horn, e, 0, 0.12, 0); R.hoerner.push({ e, sp, kette }); }
  R.hornSpitze = R.hoerner[0];   // rechtes Horn (−x)
  // Umhang
  R.umhang = []; for (const s of [-1, 1]) { const h = R.gelenk(null, brust, s * 0.42, 0.8, -0.42); const p = T(new THREE.PlaneGeometry(0.75, 2.4, 1, 6), M.umhang, h, 0, -1.2, 0); R.umhang.push(h); }
  // Großschwert (Klinge lokal +y), in der rechten Hand
  const sw = R.schwert = new THREE.Group(); T(new THREE.CylinderGeometry(0.06, 0.06, 0.7, 10), M.stein, sw); T(new THREE.BoxGeometry(0.8, 0.12, 0.16), M.panzer, sw, 0, 0.4, 0);
  R.klinge = T(new THREE.BoxGeometry(0.09, 4.0, 0.5), M.klinge, sw, 0, 2.46, 0); R.rune = T(new THREE.BoxGeometry(0.1, 3.6, 0.06), M.rune, sw, 0, 2.4, 0);
  T(new THREE.ConeGeometry(0.25, 0.5, 4), M.klinge, sw, 0, 4.7, 0, 0, Math.PI / 4, 0, [0.4, 1, 1]);
  R.spitze = new THREE.Object3D(); R.spitze.position.set(0, 4.9, 0); sw.add(R.spitze); R.mitte = new THREE.Object3D(); R.mitte.position.set(0, 2.6, 0); sw.add(R.mitte);
  R.J.handR.add(sw); sw.position.set(0, -0.12, 0.02); sw.rotation.set(Math.PI / 2, 0, 0);
  g.scale.setScalar(R.S);
  R.glut = (augen, lava = 2.4) => { M.auge.emissiveIntensity = augen; M.lava.emissiveIntensity = lava; };
  R.wehen = (t, w = 0.4) => R.umhang.forEach((h, i) => { h.rotation.x = 0.12 + 0.25 * w + 0.05 * Math.sin(t * 2 + i); });
  // Zwei Hälften für den Schluss: Klone mit Schnittebene, Innenseite glüht
  R.haelften = () => [1, -1].map(sign => { const k = g.clone(true), plane = new THREE.Plane(); k.visible = false; scene.add(k);
    k.traverse(o => { if (!o.isMesh) return; const m = o.material.clone(); m.clippingPlanes = [plane]; m.clipShadows = true; m.side = THREE.DoubleSide;
      m.onBeforeCompile = (S) => { S.fragmentShader = S.fragmentShader.replace("#include <dithering_fragment>", "#include <dithering_fragment>\nif (!gl_FrontFacing) gl_FragColor = vec4(0.42, 0.07, 0.02, 1.0);"); }; o.material = m; });
    return { k, plane, sign }; });
  return R; };
// Haltung eines Gerüsts auf einen Klon übertragen (gleiche Struktur)
export const kopiereHaltung = (von, nach) => { nach.position.copy(von.position); nach.quaternion.copy(von.quaternion); nach.scale.copy(von.scale); if (von.isMesh) nach.visible = von.visible; for (let i = 0; i < von.children.length; i++) if (nach.children[i]) kopiereHaltung(von.children[i], nach.children[i]); };

// =================== ARENA: Ruinenplatz unter rotem Mond ===================
export const arena = (x0, z0) => { const g = new THREE.Group(); g.position.set(x0, 0, z0); scene.add(g); g.visible = false; const A = (x, y, z) => V(x0 + x, y, z0 + z); const r = zufall(23);
  const PL = leinwand(1024, 1024, (x, w, h) => { x.fillStyle = "#3a3740"; x.fillRect(0, 0, w, h); const rr = zufall(5);
    for (let i = 0; i < 8; i++) for (let k = 0; k < 8; k++) { const v = 44 + rr() * 22; x.fillStyle = `rgb(${v},${v - 3},${v + 6})`; x.fillRect(i * 128 + 3, k * 128 + 3, 122, 122); }
    x.strokeStyle = "rgba(10,8,14,0.85)"; x.lineWidth = 3; for (let i = 0; i < 40; i++) { x.beginPath(); let px = rr() * w, py = rr() * h; x.moveTo(px, py); for (let s = 0; s < 6; s++) { px += (rr() - 0.5) * 90; py += (rr() - 0.5) * 90; x.lineTo(px, py); } x.stroke(); } });
  PL.wrapS = PL.wrapT = THREE.RepeatWrapping; PL.repeat.set(60, 60);
  const boden = new THREE.Mesh(new THREE.PlaneGeometry(500, 500).rotateX(-Math.PI / 2), std({ map: PL, roughness: 0.88 })); g.add(boden);
  const stein = std({ color: "#5b5762", roughness: 0.9 }), stein2 = std({ color: "#46424c", roughness: 0.92 }), dunkel = std({ color: "#17141c", roughness: 0.95 });
  // Säulen im Kreis, manche abgebrochen
  R_SAEULEN.length = 0;
  for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2 + 0.2, rad = 58 + r() * 8; if (Math.abs(Math.sin(a)) < 0.25 && Math.cos(a) > 0) continue; const h = 7 + r() * 22, s = new THREE.Group(); s.position.set(Math.sin(a) * rad, 0, Math.cos(a) * rad);
    const st = new THREE.Mesh(new THREE.CylinderGeometry(1.5, 1.7, h, 14), stein); st.position.y = h / 2; s.add(st); const fuss = new THREE.Mesh(new THREE.BoxGeometry(4.2, 1.2, 4.2), stein2); fuss.position.y = 0.6; s.add(fuss);
    const kap_ = new THREE.Mesh(new THREE.ConeGeometry(1.75, 2.2, 7), stein); kap_.position.y = h + 0.6; kap_.rotation.set(r() * 0.8, r() * 6, r() * 0.8); s.add(kap_); g.add(s); R_SAEULEN.push({ s, h, p: s.position.clone() }); }
  // Ruinen-Häuser im Hintergrund (Fensterlöcher, einige brennen)
  const FE = leinwand(256, 512, (x, w, h) => { x.fillStyle = "#24212a"; x.fillRect(0, 0, w, h); const rr = zufall(9); for (let i = 0; i < 4; i++) for (let k = 0; k < 10; k++) { x.fillStyle = rr() < 0.55 ? "#08070b" : "#1a1820"; x.fillRect(18 + i * 60, 14 + k * 50, 36, 30); }
    x.fillStyle = "rgba(0,0,0,0.5)"; for (let i = 0; i < 30; i++) { x.beginPath(); x.arc(rr() * w, rr() * h, 6 + rr() * 30, 0, 7); x.fill(); } });
  const GL = leinwand(256, 512, (x, w, h) => { x.fillStyle = "#000"; x.fillRect(0, 0, w, h); const rr = zufall(9); for (let i = 0; i < 4; i++) for (let k = 0; k < 10; k++) { if (rr() < 0.55) { rr(); continue; } if (rr() < 0.07) { x.fillStyle = "#ff8a3a"; x.fillRect(18 + i * 60, 14 + k * 50, 36, 30); } } });
  FE.wrapS = FE.wrapT = GL.wrapS = GL.wrapT = THREE.RepeatWrapping; const haus = new THREE.MeshStandardMaterial({ map: FE, roughness: 0.92, emissiveMap: GL, emissive: "#ff6a20", emissiveIntensity: 0.55 });
  for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2, rad = 140 + r() * 70, w = 16 + r() * 26, h = 30 + r() * 70, d = 14 + r() * 16; const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), haus); m.position.set(Math.sin(a) * rad, h / 2, Math.cos(a) * rad); m.rotation.y = a + (r() - 0.5) * 0.3; g.add(m);
    for (let k = 0; k < 3; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(w * (0.25 + r() * 0.35), h * (0.08 + r() * 0.2), d * 0.9), k ? dunkel : haus); b.position.set(m.position.x + (r() - 0.5) * w * 0.6, h + h * 0.04 * k, m.position.z); b.rotation.set(r() * 0.5 - 0.25, a, r() * 0.9 - 0.45); g.add(b); } }
  // Trümmer verstreut
  const TG = new THREE.DodecahedronGeometry(1, 0), tr = new THREE.InstancedMesh(TG, stein2, 260), MM = new THREE.Matrix4(), QQ = new THREE.Quaternion();
  for (let i = 0; i < 260; i++) { const a = r() * 6.28, d = 12 + r() * 110, s = 0.3 + r() * r() * 3.2; const tx = Math.sin(a) * d, tz = Math.cos(a) * d; if ((d < 34 && Math.abs(Math.sin(a)) < 0.5) || (Math.abs(tx) < 11 && tz < -24 && tz > -72)) { i--; continue; } QQ.setFromEuler(new THREE.Euler(r() * 3, r() * 3, r() * 3)); MM.compose(V(Math.sin(a) * d, s * 0.35, Math.cos(a) * d), QQ, V(s, s * (0.5 + r() * 0.5), s)); tr.setMatrixAt(i, MM); }
  g.add(tr);
  // Himmel: Kuppel mit Verlauf und Sternen, roter Mond mit Hof
  const HT = leinwand(1024, 1024, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#04040c"); gr.addColorStop(0.38, "#0d0818"); gr.addColorStop(0.47, "#2a0f22"); gr.addColorStop(0.5, "#5a1a24"); gr.addColorStop(0.53, "#1a0c14"); gr.addColorStop(1, "#0a0608");
    x.fillStyle = gr; x.fillRect(0, 0, w, h); const rr = zufall(3); x.fillStyle = "#ffffff"; for (let i = 0; i < 700; i++) { const yy = rr() * h * 0.44; x.globalAlpha = 0.2 + rr() * 0.7; x.fillRect(rr() * w, yy, rr() < 0.1 ? 2 : 1, 1); } x.globalAlpha = 1; });
  const himmel = new THREE.Mesh(new THREE.SphereGeometry(1900, 48, 24), new THREE.MeshBasicMaterial({ map: HT, side: THREE.BackSide, fog: false, depthWrite: false })); himmel.renderOrder = -10; g.add(himmel);
  const MT = leinwand(512, 512, (x, w) => { const c = w / 2, gr = x.createRadialGradient(c * 0.92, c * 0.9, 10, c, c, c * 0.98); gr.addColorStop(0, "#ffd7b0"); gr.addColorStop(0.55, "#ff6a3c"); gr.addColorStop(0.92, "#c02a1e"); gr.addColorStop(1, "rgba(160,20,20,0)"); x.fillStyle = gr; x.beginPath(); x.arc(c, c, c * 0.98, 0, 7); x.fill();
    x.fillStyle = "rgba(120,20,20,0.35)"; const rr = zufall(8); for (let i = 0; i < 18; i++) { x.beginPath(); x.arc(c + (rr() - 0.5) * c * 1.2, c + (rr() - 0.5) * c * 1.2, 8 + rr() * 34, 0, 7); x.fill(); } });
  const mond = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: MT, transparent: true, fog: false, depthWrite: false, color: "#ffffff" })); mond.scale.setScalar(260); mond.position.set(-160, 330, -1300); g.add(mond);
  const HOF = leinwand(256, 256, (x, w) => { const c = w / 2, gr = x.createRadialGradient(c, c, 0, c, c, c); gr.addColorStop(0, "rgba(255,90,50,0.55)"); gr.addColorStop(0.4, "rgba(200,40,40,0.18)"); gr.addColorStop(1, "rgba(120,10,30,0)"); x.fillStyle = gr; x.fillRect(0, 0, w, w); });
  const hof = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: HOF, transparent: true, fog: false, depthWrite: false, blending: THREE.AdditiveBlending })); hof.scale.setScalar(900); hof.position.set(-160, 330, -1302); g.add(hof);
  const feuer = []; for (const [x, z] of [[-70, -40], [80, -60], [-110, 30], [95, 50], [20, -120]]) { const l = new THREE.PointLight("#ff7a30", 0, 60, 1.6); l.position.set(x0 + x, 4, z0 + z); scene.add(l); feuer.push(l); }
  return { g, A, mond, hof, feuer, an: (t, cam) => { g.visible = true; feuer.forEach((l, i) => { l.intensity = 40 + 8 * Math.sin(t * 1.3 + i); }); if (cam) { mond.quaternion.copy(cam.quaternion); hof.quaternion.copy(cam.quaternion); himmel.position.set(cam.position.x - x0, 0, cam.position.z - z0); } } }; };
export const R_SAEULEN = [];
// Umgebung für Spiegelungen auf Metall: dunkle Kugel mit rotem Horizontband, rotem Mond und kaltem Gegenlicht
export const umgebung = () => { const T2 = leinwand(512, 256, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#0a0a18"); gr.addColorStop(0.45, "#1c1022"); gr.addColorStop(0.52, "#7a2a30"); gr.addColorStop(0.6, "#1a0e12"); gr.addColorStop(1, "#08060a"); x.fillStyle = gr; x.fillRect(0, 0, w, h);
    const m = x.createRadialGradient(w * 0.47, h * 0.38, 0, w * 0.47, h * 0.38, 40); m.addColorStop(0, "#ffb090"); m.addColorStop(1, "rgba(255,90,60,0)"); x.fillStyle = m; x.fillRect(0, 0, w, h); const c = x.createRadialGradient(w * 0.97, h * 0.42, 0, w * 0.97, h * 0.42, 60); c.addColorStop(0, "#9ad8ff"); c.addColorStop(1, "rgba(80,140,255,0)"); x.fillStyle = c; x.fillRect(0, 0, w, h); });
  T2.mapping = THREE.EquirectangularReflectionMapping; const pm = new THREE.PMREMGenerator(renderer); const env = pm.fromEquirectangular(T2).texture; pm.dispose(); return env; };

// =================== EFFEKTE ===================
const weich = leinwand(128, 128, (x, w) => { const c = w / 2, gr = x.createRadialGradient(c, c, 0, c, c, c); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(0.35, "rgba(255,255,255,0.55)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, w, w); });
// Sprite-Wolke (Staub, Flammen, Aura, Dampf): n Sprites, setze(liste [{p, s, o, farbe}])
export const wolke = (n, { farbe = "#9a94a0", add = false, tiefe = true } = {}) => { const L = []; for (let i = 0; i < n; i++) { const m = new THREE.SpriteMaterial({ map: weich, color: farbe, transparent: true, depthWrite: false, depthTest: tiefe, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending, fog: !add }); const s = new THREE.Sprite(m); s.visible = false; scene.add(s); L.push(s); }
  return { L, setze: (liste) => L.forEach((s, i) => { const o = liste[i]; if (!o || o.o <= 0.003) { s.visible = false; return; } s.visible = true; s.position.copy(o.p); s.scale.setScalar(o.s); s.material.opacity = Math.min(1, o.o); if (o.farbe) s.material.color.set(o.farbe); s.material.rotation = o.r ?? 0; }), aus: () => L.forEach(s => { s.visible = false; }) }; };
// Instanzierte Teilchen (Trümmer, Funken, Glut)
export const teilchen = (n, geo, mat) => { const im = new THREE.InstancedMesh(geo, mat, n), m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(); im.frustumCulled = false; im.count = 0; scene.add(im);
  return { im, setze: (liste) => { const k = Math.min(n, liste.length); for (let i = 0; i < k; i++) { const o = liste[i]; if (o.q) q.copy(o.q); else { e.set(o.rx ?? 0, o.ry ?? 0, o.rz ?? 0); q.setFromEuler(e); } m.compose(o.p, q, o.sv ?? V(o.s ?? 1, o.s ?? 1, o.s ?? 1)); im.setMatrixAt(i, m); } im.count = k; im.instanceMatrix.needsUpdate = true; im.visible = k > 0; } }; };
// Klingen-Schweif: gebogenes Band (Bogen um mitte, Ebene aus achseA/achseB), Kopf hell, Ende verblasst
export const schweif = (n = 40) => { const pos = new Float32Array(n * 2 * 3), col = new Float32Array(n * 2 * 3), idx = []; for (let i = 0; i < n - 1; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3)); geo.setIndex(idx);
  const mesh = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, depthWrite: false, fog: false })); mesh.frustumCulled = false; mesh.visible = false; scene.add(mesh);
  return { mesh, setze: (mitte, a, b, w0, w1, rInnen, rAussen, hell = 1, farbe = [0.75, 0.97, 1.0]) => { mesh.visible = hell > 0.01; for (let i = 0; i < n; i++) { const u = i / (n - 1), w = w1 + (w0 - w1) * u, k = Math.pow(1 - u, 1.6) * hell, c = Math.cos(w), s = Math.sin(w);
      for (const [j, r] of [[0, rInnen + (rAussen - rInnen) * 0.35 * u], [1, rAussen]]) { const p = mitte.clone().addScaledVector(a, c * r).addScaledVector(b, s * r); pos.set([p.x, p.y, p.z], (i * 2 + j) * 3); col.set(farbe.map(f => f * k * (j ? 1 : 0.35)), (i * 2 + j) * 3); } }
    geo.attributes.position.needsUpdate = true; geo.attributes.color.needsUpdate = true; geo.computeBoundingSphere(); }, aus: () => { mesh.visible = false; } }; };
// Schockwellen-Ring am Boden oder in der Luft
const RINGT = leinwand(256, 256, (x, w) => { const c = w / 2, gr = x.createRadialGradient(c, c, c * 0.55, c, c, c); gr.addColorStop(0, "rgba(255,255,255,0)"); gr.addColorStop(0.86, "rgba(255,255,255,0.9)"); gr.addColorStop(0.92, "rgba(255,255,255,0.3)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, w, w); });
export const ring = (farbe = "#ffd0a0") => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: RINGT, color: farbe, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false })); m.visible = false; scene.add(m);
  return { m, setze: (p, r, o, normal = V(0, 1, 0)) => { m.visible = o > 0.01; m.position.copy(p); m.scale.setScalar(r * 2); m.quaternion.setFromUnitVectors(V(0, 0, 1), normal); m.material.opacity = o; } }; };
// Speedlines und Bildwirkungen als Zeichenfläche über dem Bild
export const ueberlagerung = () => { const c = document.createElement("canvas"); c.width = 1920; c.height = 1080; c.style.cssText = "position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;z-index:5"; document.getElementById("wrap").appendChild(c); const x = c.getContext("2d");
  return { leeren: () => x.clearRect(0, 0, 1920, 1080),
    linien: (t, st, cx = 960, cy = 540, farbe = "255,255,255") => { if (st <= 0.01) return; const rr = zufall(1 + Math.floor(t * 15) * 7919); x.save(); for (let i = 0; i < 90; i++) { const a = rr() * Math.PI * 2, r0 = 330 + rr() * 330, r1 = r0 + 260 + rr() * 900, b = 1 + rr() * 4;
      x.strokeStyle = `rgba(${farbe},${(0.25 + rr() * 0.55) * st})`; x.lineWidth = b; x.beginPath(); x.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); x.lineTo(cx + Math.cos(a) * r1, cy + Math.sin(a) * r1); x.stroke(); } x.restore(); },
    schwarz: (o) => { if (o <= 0) return; x.fillStyle = `rgba(0,0,0,${Math.min(1, o)})`; x.fillRect(0, 0, 1920, 1080); },
    balken: (o) => { if (o <= 0) return; x.fillStyle = "#000"; x.fillRect(0, 0, 1920, 108 * o); x.fillRect(0, 1080 - 108 * o, 1920, 108 * o); } }; };

// Atmosphäre: Bodennebel (weiche Sprites) und Glut (leuchtende Teilchen), die um einen Mittelpunkt aufsteigen
export const atmosphaere = () => { const nebel = wolke(46, { farbe: "#3a2a3e" }), glut = teilchen(260, new THREE.SphereGeometry(0.05, 6, 4), new THREE.MeshBasicMaterial({ color: "#ffb064", fog: false })); glut.im.userData.ohneSchatten = true;
  const r = zufall(41), N = Array.from({ length: 46 }, () => [r(), r(), r(), r()]), G = Array.from({ length: 260 }, () => [r(), r(), r(), r()]);
  return { setze: (t, mitte, { weite = 60, nebelO = 0.16, glutN = 160, hoch = 22 } = {}) => {
    nebel.setze(N.map(([a, b, c, d]) => ({ p: mitte.clone().add(V((a - 0.5) * 2 * weite + Math.sin(t * 0.1 + d * 6) * 3, 1 + c * 5, (b - 0.5) * 2 * weite)), s: 14 + d * 22, o: nebelO * (0.5 + 0.5 * c) })));
    glut.setze(G.slice(0, glutN).map(([a, b, c, d]) => { const h = ((c * hoch + t * (0.8 + d * 1.6)) % hoch); return { p: mitte.clone().add(V((a - 0.5) * weite + Math.sin(t * (0.5 + d) + a * 9) * 1.5, h, (b - 0.5) * weite)), s: 0.6 + d * 1.4 }; })); },
    aus: () => { nebel.aus(); glut.setze([]); } }; };

// Zerbersten: Klon des Dämons, jedes Teil fliegt vom Mittelpunkt weg, dreht sich, schrumpft zu Glut (zerstörungsfrei, pro Bild neu berechnet)
export const zerbersten = (R) => { const k = R.g.clone(true); k.visible = false; scene.add(k); const teile = []; const r = zufall(61);
  k.traverse(o => { if (o.isMesh) teile.push({ o, p0: o.position.clone(), r0: o.rotation.clone(), s0: o.scale.clone(), v: V(r() - 0.5, r() * 0.9 + 0.2, r() - 0.5).normalize(), w: V(r() - 0.5, r() - 0.5, r() - 0.5).multiplyScalar(4), sp: 0.6 + r() * 1.2 }); });
  const WP = new THREE.Vector3();
  return { k, setze: (u, mitte, kraft = 30) => { k.visible = true; kopiereHaltung(R.g, k); teile.forEach(t => { t.o.position.copy(t.p0); t.o.rotation.copy(t.r0); t.o.scale.copy(t.s0); t.o.visible = true; }); k.updateMatrixWorld(true);
      if (u <= 0) return; teile.forEach(t => { t.o.getWorldPosition(WP); const d = WP.clone().sub(mitte); d.y *= 0.4; const dir = d.normalize().add(t.v.clone().multiplyScalar(0.6)).normalize();
        const ziel = WP.clone().addScaledVector(dir, kraft * t.sp * u).add(V(0, -9 * u * u, 0)); t.o.position.copy(t.o.parent.worldToLocal(ziel)); t.o.rotation.set(t.r0.x + t.w.x * u, t.r0.y + t.w.y * u, t.r0.z + t.w.z * u); t.o.scale.copy(t.s0).multiplyScalar(Math.max(0.001, 1 - u * (0.55 + 0.35 * t.sp))); }); },
    aus: () => { k.visible = false; } }; };
