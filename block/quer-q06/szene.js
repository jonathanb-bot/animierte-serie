// q06 „In meiner Stadt gehört jedes Haus dem, der zuletzt darin geschlafen hat“ – Querformat lang im 3D-Stil (20.12., Weihnachten)
// Welt: VORSTADT im Schnee (Heiligabend, blaue Stunde → Nacht → Morgenrot), unser Haus links an der Straße, innen: Stube mit
// Tannenbaum (STUBE), Kinderzimmer (ZIMMER), neu: Schlafzimmer + Flur mit Treppe + Bad, Dachboden. Neu: Schnee (Boden, Dächer,
// fallende Flocken), Tannenbaum, Schlafbus, Holzschlitten, Schneemann, Schneewehe, Wecker (einzeln + 400 in Händen), Kuckucksuhren,
// Trompete, Topfdeckel, Stempel, Weihnachtsmann-Opa mit Ohrenschützern. Regeln #56: jede Einstellung mit Handlung, Nebenfiguren mit
// eigenen Tätigkeiten, kein Licht-Motiv. Kein Wackeln, kein Flackern, nichts steckt ineinander (#46/#49).
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, blick, licht, kamera, ease, easeIO, lerp, lerpV, Fg, Al, Rq, Wt, Z_, THREE } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const wz = (w, i) => B.F.wz(w, i);
const M = (i, a) => lerp(Z[i], E[i], a);
const VS = Al.VORSTADT, VP = VS.pos, VG = VS.g;

// ---------- Hilfen ----------
const S = { struktur: true };
const std = (o) => new THREE.MeshStandardMaterial(o);
const phys = (c, r = 0.4, cc = 0.4) => new THREE.MeshPhysicalMaterial({ color: c, roughness: r, clearcoat: cc });
const box = (w, h, d, mm) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mm);
const kug = (r, mm, s = 16) => new THREE.Mesh(new THREE.SphereGeometry(r, s, Math.max(8, s * 0.7 | 0)), mm);
const zyl = (r1, r2, h, mm, s = 16) => new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, s), mm);
const zuf = (s) => () => (s = (s * 16807) % 2147483647) / 2147483647;
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const stell = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); return f; };
const richt = (von, nach) => Math.atan2(nach.x - von.x, nach.z - von.z);
const lauf = (t, ph = 0, s = 6) => Math.sin(t * s + ph);
const geh = (f, p0, p1, t, t0, t1, pose = {}, renn = false) => { const a = Math.min(1, Math.max(0, (t - t0) / (t1 - t0))); const p = lerpV(p0, p1, a); const ry = richt(p0, p1);
  return stell(f, p, ry, { ...(a > 0 && a < 1 ? (renn ? { renn: 1 } : { lauf: 1 }) : {}), phase: t * (renn ? 9 : 6), ...pose }); };
const nahK = (q, f, abst, seite = 0, h = 0, fov = 42) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); kamera.fahrt(q, f.localToWorld(V(seite, 3.4 + h, abst)), f.localToWorld(V(seite * 0.85, 3.4 + h, abst - 0.6)), V(k.x, k.y - 0.15, k.z), V(k.x, k.y - 0.1, k.z), fov); };
let LETZT = null; const LZ = (fn) => { LETZT = fn; };
const FILL = new THREE.PointLight("#fff0e0", 0, 24, 1.2); Wt.scene.add(FILL); let FILL_S = 0;
const kz = (wer, text, farbe = "#4ef07a", groesse = 1) => Al.kopfzahl(wer, text, { farbe, groesse });
const uhr = (txt, farbe = "gelb") => { Z_.zaehler = { wert: txt, farbe, einheit: "" }; };

// ---------- Figuren ----------
const ich = Fg.figur({ haut: "#f0c8a0", hemd: "#e83a3a", jacke: "#2a6ad8", hose: "#2a3a5a", haare: "#5a3418", frisur: "strubbel", muetze: "#f2c21a", schal: "#f2c21a", skala: 0.78, schuhe: "#3a2a1a", ...S });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#c83a3a", jacke: "#3a5a3a", hose: "#3a3a44", haare: "#3a2414", frisur: "kurz", muetze: "#c83a3a", schal: "#f4f4f4", skala: 1.1, ...S, muster: { hemd: "karo" } });
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", jacke: "#8a3a5a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", schal: "#f4e8d8", skala: 1.0, ...S });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#d8262e", jacke: "#d8262e", hose: "#d8262e", haare: "#f4f4f4", frisur: "glatze", bart: "#f8f8f8", muetze: "#d8262e", skala: 1.02, schuhe: "#1a1a1a", ...S });
{ const w = phys("#ffffff", 0.9, 0); const bom = kug(0.34, w); bom.position.set(0, 2.0, -0.4); opa.userData.kopfG.add(bom);           // Bommel der Weihnachtsmütze
  const rot = phys("#e81a2a", 0.6, 0.2); for (const sx of [-1, 1]) { const o = kug(0.42, rot); o.scale.set(0.6, 1, 1); o.position.set(sx * 0.98, 0.1, 0); opa.userData.kopfG.add(o); }   // rote Ohrenschützer
  const bg = box(0.12, 1.8, 0.12, rot); bg.position.set(0, 1.0, 0); bg.visible = false; }
const krall = Fg.figur({ haut: "#f2d4c0", hemd: "#f4b8d8", jacke: "#f4b8d8", hose: "#f4b8d8", haare: "#e8d8b0", frisur: "dutt", skala: 1.02, schuhe: "#f8f8f8", ...S, muster: { jacke: "punkte" } });
const MASKE = (() => { const g = new THREE.Group(); const m = box(1.5, 0.42, 0.12, phys("#ff5aa8", 0.5, 0.3)); g.add(m); for (const sx of [-0.4, 0.4]) { const a = box(0.42, 0.18, 0.04, phys("#ffffff", 0.6, 0)); a.position.set(sx, 0, 0.08); g.add(a); }
  krall.userData.kopfG.add(g); return g; })();
const maske = (auf) => { MASKE.position.set(0, auf ? 0.05 : 0.72, 0.62); MASKE.rotation.x = auf ? 0 : -0.25; };   // auf = über den Augen, sonst auf der Stirn
for (let i = 0; i < 4; i++) { const w = zyl(0.16, 0.16, 0.5, phys(["#5ab0f0", "#f2c21a", "#5ad08a", "#ff8ac8"][i], 0.5), 10); w.rotation.z = Math.PI / 2; w.position.set(-0.45 + i * 0.3, 1.05, 0.1 - (i % 2) * 0.3); krall.userData.kopfG.add(w); }   // Lockenwickler
const bruno = Fg.figur({ haut: "#c88a5a", hemd: "#f4f4f4", jacke: "#16161c", hose: "#16161c", haare: "#1a1a1a", frisur: "glatze", krawatte: "#16161c", skala: 1.34, schuhe: "#0a0a0a", ...S });
const ben = Fg.figur({ haut: "#8a5a3a", hemd: "#3ab88a", jacke: "#e8603a", hose: "#2a3a5a", haare: "#1a1a1a", frisur: "kurz", muetze: "#3ab88a", skala: 0.78, ...S });
const sommer = Fg.figur({ haut: "#f2d0b0", hemd: "#c85a8a", jacke: "#8a4ac8", hose: "#4a3a4a", haare: "#d0d0d0", frisur: "dutt", brille: true, skala: 0.92, ...S });
for (let i = 0; i < 3; i++) { const w = zyl(0.15, 0.15, 0.45, phys(["#5ab0f0", "#ff8ac8", "#f2c21a"][i], 0.5), 10); w.rotation.z = Math.PI / 2; w.position.set(-0.3 + i * 0.3, 1.1, 0.0); sommer.userData.kopfG.add(w); }
const pfeiffer = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#6a4a2a", hose: "#3a3a3a", haare: "#a8a8a8", frisur: "glatze", brille: true, bart: "#a8a8a8", skala: 0.98, ...S, weste: "#8a6a3a" });
const pruefer = Fg.figur({ haut: "#e0b090", hemd: "#f4f4f4", jacke: "#4a5a7a", hose: "#2a2a3a", haare: "#5a4a3a", frisur: "kurz", zylinder: "#2a2a3a", zylinderBand: "#c83a3a", brille: true, skala: 1.04, krawatte: "#c83a3a", ...S });
const yil = [Fg.figur({ haut: "#c88a5a", hemd: "#3a6ac8", jacke: "#2a2a3a", hose: "#2a2a3a", haare: "#1a1a1a", frisur: "kurz", bart: "#1a1a1a", skala: 1.06, ...S }),
  Fg.figur({ haut: "#c88a5a", hemd: "#e8c040", jacke: "#c83a3a", hose: "#3a3a52", haare: "#2a1a10", frisur: "zopf", skala: 0.98, ...S }),
  Fg.figur({ haut: "#c88a5a", hemd: "#8a4ac8", jacke: "#4ab05a", hose: "#2a3a5a", haare: "#1a1a1a", frisur: "strubbel", skala: 0.64, muetze: "#e83a3a", ...S })];
// Schlafkolonne: 8 Schläfer im gestreiften Schlafanzug, die Oma aus der Badewanne (Haube) ist SCHL[7]
const SFARB = ["#6a8ae8", "#e86a8a", "#5ac8a0", "#e8a83a", "#8a6ae8", "#4ab0e8", "#e8603a", "#c8a0e8"];
const SCHL = SFARB.map((c, i) => Fg.figur({ haut: ["#f2cfa8", "#c88a5a", "#e0a878", "#9a6038", "#f2d0b0", "#6a4028", "#e8b890", "#f2d0b0"][i], hemd: c, hose: c,
  haare: ["#5a3a1a", "#1a1a1a", "#c8a050", "#2a1a10", "#8a8a8a", "#1a1a1a", "#7a3a1a", "#e0e0e0"][i], frisur: ["kurz", "glatze", "strubbel", "kurz", "glatze", "zopf", "kurz", "dutt"][i],
  bart: i === 4 ? "#8a8a8a" : undefined, skala: [1.08, 1.12, 1.0, 1.04, 1.1, 0.98, 1.0, 0.92][i], ...S, muster: { hemd: "streifen", hose: "streifen" } }));
for (const f of SCHL) { const k = new THREE.Group(); const c = zyl(0.0, 0.62, 1.5, phys("#f4f4f4", 0.8, 0), 12); c.position.y = 1.55; c.rotation.z = -0.35; k.add(c); const b = kug(0.2, phys("#f4f4f4", 0.8, 0)); b.position.set(0.5, 2.15, 0); k.add(b); k.visible = false; f.userData.kopfG.add(k); f.userData.zipfel = k; }
// Nachbarn (eigene Tätigkeiten)
const NB = [0, 1, 2, 3, 4, 5, 6, 7].map(i => Fg.figur({ haut: ["#f2cfa8", "#c88a5a", "#e0a878", "#9a6038", "#f2d0b0", "#6a4028", "#e8b890", "#c88a5a"][i],
  hemd: ["#3a6ac8", "#e8c040", "#c85a8a", "#4a9a5a", "#e8603a", "#3aa0a0", "#8a4ac8", "#f4f4f4"][i], jacke: ["#2a3a5a", "#c83a3a", "#4a4a52", "#e8a83a", "#2a6a4a", "#6a3a8a", "#3a5ac8", "#8a5a3a"][i],
  hose: ["#2a2a3a", "#3a3a52", "#4a3a2a", "#2a3a5a"][i % 4], haare: ["#5a3a1a", "#1a1a1a", "#c8a050", "#2a1a10", "#8a8a8a", "#1a1a1a", "#7a3a1a", "#3a2a1a"][i],
  frisur: ["kurz", "zopf", "strubbel", "dutt", "glatze", "kurz", "zopf", "kurz"][i], muetze: i % 3 === 0 ? ["#c83a3a", "#3a8ae8", "#f2c21a"][i % 3] : undefined,
  skala: [1.0, 0.95, 0.62, 1.05, 1.02, 0.98, 0.66, 1.04][i], ...S, ...(i % 2 ? { muster: { hemd: "streifen", hose: "streifen" } } : {}) }));
const ALLE = [ich, papa, mama, opa, krall, bruno, ben, sommer, pfeiffer, pruefer, ...yil, ...SCHL, ...NB];
const zipfel = (f, an) => { if (f.userData.zipfel) f.userData.zipfel.visible = an; };

// ---------- Schnee: Boden, Dächer, Flocken ----------
{ const schneeM = std({ color: "#eef2f8", roughness: 0.95 });
  VG.children.forEach(c => { if (c.isMesh && c.geometry.type === "PlaneGeometry" && c.geometry.parameters.width === 600) c.material = schneeM; });
  VG.traverse(o => { if (o.isMesh && o.geometry.type === "ExtrudeGeometry") { o.material = o.material.clone(); o.material.color.set("#f2f4f8"); o.material.roughness = 0.95; } });
  // Schneeränder an der Straße
  for (const sx of [-1, 1]) { const r = box(1.0, 0.5, 600, std({ color: "#f4f6fa", roughness: 0.95 })); r.position.set(sx * 5.6, 0.2, 0); VG.add(r); } }
// Bäume: dunkelgrüne Krone mit weißem Schneehäubchen (nur Kronen-Material aufhellen)
VG.traverse(o => { if (o.isMesh && o.material && o.material.color && o.material.color.getHexString() === "5ab84a") { o.material = o.material.clone(); o.material.color.set("#c8dcd0"); } });
const FLOCKEN = (() => { const N = 2600, r = zuf(5); const pos = new Float32Array(N * 3), basis = []; for (let i = 0; i < N; i++) basis.push([r() * 80 - 40, r() * 30, r() * 80 - 40, r() * 6]);
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
  const p = new THREE.Points(geo, new THREE.PointsMaterial({ color: "#ffffff", size: 0.16, sizeAttenuation: true, transparent: true, opacity: 0.85, depthWrite: false })); p.frustumCulled = false; Wt.scene.add(p); p.visible = false;
  p.setzen = (t, mitte, staerke = 1) => { p.visible = staerke > 0; if (!p.visible) return; const n = Math.round(N * staerke); for (let i = 0; i < N; i++) { const b = basis[i]; if (i >= n) { pos[i * 3 + 1] = -999; continue; }
      pos[i * 3] = mitte.x + b[0] + Math.sin(t * 0.6 + b[3]) * 0.8; pos[i * 3 + 1] = ((b[1] - t * 1.1) % 30 + 30) % 30 - 2; pos[i * 3 + 2] = mitte.z + b[2] + Math.cos(t * 0.5 + b[3]) * 0.8; }
    geo.attributes.position.needsUpdate = true; };
  return p; })();

// ---------- Unser Haus: linke Straßenseite, Haus am nächsten an z = 0 ----------
const HAUS = (() => { const k = VG.children.filter(c => c.isGroup && Math.abs(c.position.x + 23) < 0.5 && c.userData && c.userData.fenster).sort((a, b) => Math.abs(a.position.z) - Math.abs(b.position.z))[0];
  const bb = new THREE.Box3().setFromObject(k.children[0]); const breite = bb.max.z - bb.min.z, tiefe = bb.max.x - bb.min.x, H = bb.max.y; return { g: k, z: k.position.z, breite, tiefe, H, front: -23 + tiefe / 2 }; })();
const HZ = HAUS.z;
const VOR = (x, y, z) => VP(HAUS.front + x, y, HZ + z);   // vor unserer Haustür: x > 0 Richtung Straße, z entlang der Straße
// Kamin oben drauf (eigener, falls das Haus keinen hat) und Weihnachtskranz an der Tür
const KAMIN_P = VP(-23 - HAUS.tiefe * 0.15, 0, HZ - HAUS.breite * 0.25);
{ const ziegel = std({ color: "#a8443a", roughness: 0.8 }); const hatK = HAUS.g.children.some(c => c.isMesh && c.geometry.parameters && c.geometry.parameters.width === 1.2 && c.geometry.parameters.height === 2.6);
  if (!hatK) { const k = box(1.2, 2.6, 1.2, ziegel); k.position.set(HAUS.breite * 0.25, HAUS.H + HAUS.breite * 0.25, -HAUS.tiefe * 0.15); HAUS.g.add(k); }
  const kr = new THREE.Mesh(new THREE.TorusGeometry(0.55, 0.2, 10, 24), phys("#2a7a3a", 0.8, 0)); kr.position.set(0, 2.6, HAUS.tiefe / 2 + 0.2); HAUS.g.add(kr);
  const sl = kug(0.16, phys("#e81a2a", 0.3, 0.8)); sl.position.set(0, 2.1, HAUS.tiefe / 2 + 0.36); HAUS.g.add(sl); }
const DACH_Y = HAUS.H + HAUS.breite * 0.36;        // First
const FENSTER_KZ = VOR(0.25, 6.6, HAUS.breite / 3); // Kinderzimmerfenster oben (Front, rechts von der Tür von der Straße aus)
// Tannenbaum im Wohnzimmerfenster (von draußen sichtbar) → im Haus steht er in STUBE

// ---------- Requisiten ----------
const holzM = std({ color: "#a8743a", roughness: 0.7 });
const LEITER = O.leiter({ hoehe: 7.4, schief: 0.05 }); Wt.scene.add(LEITER); LEITER.visible = false;
// Holzschlitten (Kufen, Sitzbretter, Zugseil)
const SCHLITTEN = (() => { const g = new THREE.Group(); const kuf = std({ color: "#c83a2a", roughness: 0.5 });
  for (const sx of [-0.8, 0.8]) { const k = box(0.16, 0.16, 4.2, kuf); k.position.set(sx, 0.1, 0); g.add(k); const v = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.08, 8, 16, Math.PI / 2), kuf); v.rotation.y = Math.PI / 2; v.position.set(sx, 0.6, 2.1); g.add(v);
    for (const z of [-1.3, 0, 1.3]) { const s = box(0.12, 0.7, 0.12, holzM); s.position.set(sx, 0.5, z); g.add(s); } }
  for (let i = 0; i < 6; i++) { const b = box(1.9, 0.1, 0.5, holzM); b.position.set(0, 0.88, -1.5 + i * 0.6); g.add(b); }
  g.visible = false; Wt.scene.add(g); return g; })();
const SCHNEEMANN = (() => { const g = new THREE.Group(); const w = std({ color: "#f8fafc", roughness: 0.95 }); const teile = [];
  for (const [r, y] of [[1.4, 1.2], [1.0, 3.1], [0.7, 4.5]]) { const k = kug(r, w, 20); k.position.y = y; g.add(k); teile.push(k); }
  const nase = new THREE.Mesh(new THREE.ConeGeometry(0.12, 0.7, 10), phys("#ff7a1a", 0.5)); nase.rotation.x = Math.PI / 2; nase.position.set(0, 4.5, 0.95); g.add(nase); teile.push(nase);
  const hut = zyl(0.5, 0.5, 0.8, phys("#1a1a1e", 0.5)); hut.position.y = 5.4; g.add(hut); teile.push(hut);
  for (const sx of [-0.25, 0.25]) { const a = kug(0.08, phys("#111", 0.3)); a.position.set(sx, 4.7, 0.62); g.add(a); teile.push(a); }
  g.userData.teile = teile.map(k => [k, k.position.clone()]); g.visible = false; Wt.scene.add(g); return g; })();
const schneemannSetzen = (p, zerfall = 0, t = 0) => { SCHNEEMANN.visible = true; SCHNEEMANN.position.copy(p); SCHNEEMANN.userData.teile.forEach(([k, p0], i) => { const a = (i * 2.3) % 6.28;
  k.position.set(p0.x + Math.cos(a) * 3.5 * zerfall, Math.max(0.5, p0.y + 3 * zerfall - 9 * zerfall * zerfall), p0.z + Math.sin(a) * 3.5 * zerfall + 2 * zerfall); }); };
const WEHE = (() => { const k = kug(6, std({ color: "#f4f6fa", roughness: 0.95 }), 28); k.scale.set(1.6, 0.55, 1.1); k.visible = false; Wt.scene.add(k); return k; })();
const BUS = O.bus({ farbe: "#8a4ac8", text: "SCHLAFKOLONNE KRALL" }); Wt.scene.add(BUS); BUS.visible = false;
const busSetzen = (p, ry, neig = 0) => { BUS.visible = true; BUS.position.copy(p); BUS.rotation.set(neig, ry, 0, "YXZ"); };
const ZETTEL = box(0.5, 0.7, 0.02, std({ color: "#fff8e0", roughness: 0.9 })); ZETTEL.visible = false; Wt.scene.add(ZETTEL);
const AUTO = O.trabi({ farbe: "#5a8ac8", groesse: 1.7 }); Wt.scene.add(AUTO); AUTO.visible = false;
{ const s = box(1.8, 0.1, 2.3, std({ color: "#f4f6fa", roughness: 0.95 })); s.position.set(0, 1.75, -0.3); AUTO.children[0].parent.add(s);
  AUTO.traverse(o => { if (o.isMesh && o.material && o.material.color && o.material.color.getHexString() === "1e2a36") { o.material = o.material.clone(); o.material.transparent = true; o.material.opacity = 0.28; o.material.depthWrite = false; } }); }
// Schilder „Bitte nicht stören“ an den Türen der Nachbarhäuser (Leinwände)
const SCHILD_T = []; VG.children.filter(c => c.isGroup && c.userData && c.userData.fenster && Math.abs(c.position.z) < 80 && c !== HAUS.g).forEach(h => { const l = Al.leinwand(1.6, 0.8, { px: 256 }); l.position.set(0, 4.4, 0); h.add(l);
  l.position.set(0, 4.5, (h.position.x < 0 ? 1 : 1) * 0); SCHILD_T.push([h, l]); });
// Schild direkt an die Tür (Tür liegt im Haus-lokalen z = tiefe/2)
SCHILD_T.forEach(([h, l]) => { const bb = new THREE.Box3().setFromObject(h.children[0]); const td = (h.position.x < 0 ? bb.max.x - bb.min.x : bb.max.x - bb.min.x) / 2; l.position.set(0, 4.6, td + 0.12);
  Al.schreibe(l, ["BITTE NICHT", "STÖREN"], { bg: "#8a4ac8", fg: "#ffffff", font: "900 64px 'Inter Display', sans-serif" }); l.visible = false; });
const schilder = (an) => SCHILD_T.forEach(([, l]) => l.visible = an);
// Wecker (rot, zwei Glocken, Hammer) – einzeln für Großaufnahmen, als Instanzen in Händen
const weckerGeo = (() => { const ms = []; const k = zyl(0.42, 0.42, 0.26, null, 20); k.rotation.x = Math.PI / 2; ms.push(k); for (const sx of [-0.28, 0.28]) { const g = kug(0.17, null, 10); g.position.set(sx, 0.42, 0); ms.push(g); } const f1 = box(0.08, 0.2, 0.08); f1.position.set(-0.25, -0.42, 0); ms.push(f1); const f2 = f1.clone(); f2.position.x = 0.25; ms.push(f2);
  return ms; })();
const wecker = () => { const g = new THREE.Group(); const rot = phys("#e81a2a", 0.3, 0.8), gold = std({ color: "#e8c040", metalness: 0.7, roughness: 0.3 }); const k = zyl(0.42, 0.42, 0.26, rot, 20); k.rotation.x = Math.PI / 2; g.add(k);
  const zb = new THREE.Mesh(new THREE.CircleGeometry(0.34, 20), std({ color: "#fffaf0" })); zb.position.z = 0.135; g.add(zb); for (const [w, l] of [[0.6, 0.22], [2.2, 0.3]]) { const z = box(0.04, l, 0.01, std({ color: "#111" })); z.geometry.translate(0, l / 2, 0); z.rotation.z = -w; z.position.z = 0.145; g.add(z); }
  for (const sx of [-0.28, 0.28]) { const b = kug(0.17, gold, 12); b.position.set(sx, 0.42, 0); g.add(b); } for (const sx of [-0.25, 0.25]) { const f = box(0.08, 0.2, 0.08, gold); f.position.set(sx, -0.42, 0); g.add(f); } g.scale.setScalar(1.2); return g; };
const WK = [0, 1, 2, 3, 4, 5].map(() => { const w = wecker(); w.visible = false; Wt.scene.add(w); return w; });
const weckerHand = (w, f, rechts = true, wackel = 0, t = 0) => { w.visible = true; w.position.copy(Fg.handPos(f, rechts)).add(V(0, 0.3, 0)); w.rotation.set(0, f.rotation.y, wackel * Math.sin(t * 40)); };
// Wecker-Berg (Instanzen) für die Sammel-Montage
const WBERG = (() => { const N = 400, r = zuf(9); const im = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.42, 0.42, 0.26, 14).rotateX(Math.PI / 2), phys("#e81a2a", 0.3, 0.6), N); im.frustumCulled = false; im.visible = false; Wt.scene.add(im);
  const pl = []; for (let i = 0; i < N; i++) { const a = r() * 6.28, rr = Math.sqrt(r()) * 4.2; const hgt = Math.max(0, 3.2 * (1 - rr / 4.4)) * r(); pl.push([Math.cos(a) * rr, 0.42 + hgt, Math.sin(a) * rr, r() * 6.28, r() * 0.8]); }
  im.setzen = (p, n) => { im.visible = true; const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(); for (let i = 0; i < N; i++) { if (i >= n) { m.makeScale(0, 0, 0); im.setMatrixAt(i, m); continue; } const [x, y, z, ry, rx] = pl[i];
      q.setFromEuler(e.set(rx, ry, 0)); m.compose(V(p.x + x, p.y + y * 0.9, p.z + z), q, V(1.2, 1.2, 1.2)); im.setMatrixAt(i, m); } im.instanceMatrix.needsUpdate = true; };
  return im; })();
// Kuckucksuhren (7, Holzhäuschen) für Herrn Pfeiffer
const KUCKUCK = [0, 1, 2, 3, 4, 5, 6].map(i => { const g = new THREE.Group(); const h = box(0.9, 1.0, 0.5, std({ color: ["#7a4a2a", "#8a5a32", "#6a3a22"][i % 3], roughness: 0.7 })); g.add(h);
  const d = new THREE.Mesh(new THREE.ConeGeometry(0.8, 0.5, 4), std({ color: "#4a2a1a", roughness: 0.7 })); d.rotation.y = Math.PI / 4; d.position.y = 0.72; d.scale.z = 0.6; g.add(d);
  const zb = new THREE.Mesh(new THREE.CircleGeometry(0.28, 16), std({ color: "#f8f0dc" })); zb.position.set(0, -0.05, 0.26); g.add(zb); g.visible = false; Wt.scene.add(g); return g; });
// Trompete, Topfdeckel, Stempel, Klemmbrett, Ohrstöpsel
const TROMPETE = (() => { const g = new THREE.Group(); const m = std({ color: "#e8c040", metalness: 0.85, roughness: 0.25 }); const r = zyl(0.07, 0.07, 1.6, m, 10); r.rotation.x = Math.PI / 2; g.add(r);
  const t = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.07, 0.7, 20, 1, true), m); t.rotation.x = Math.PI / 2; t.position.z = 1.1; g.add(t); for (let i = 0; i < 3; i++) { const v = zyl(0.05, 0.05, 0.4, m, 8); v.position.set(0, 0.2, -0.2 + i * 0.18); g.add(v); }
  g.visible = false; Wt.scene.add(g); return g; })();
const DECKEL = (() => { const g = new THREE.Group(); const d = zyl(0.75, 0.75, 0.06, std({ color: "#c8ccd4", metalness: 0.8, roughness: 0.3 }), 28); g.add(d); const k = kug(0.14, phys("#1a1a1a", 0.4)); k.position.y = 0.1; g.add(k); g.visible = false; Wt.scene.add(g); return g; })();
const STEMPEL = (() => { const g = new THREE.Group(); const f = box(0.9, 0.3, 0.6, phys("#2a2a30", 0.5)); g.add(f); const h = zyl(0.1, 0.1, 0.6, holzM, 10); h.position.y = 0.45; g.add(h); const k = kug(0.22, holzM); k.position.y = 0.8; g.add(k); g.scale.setScalar(1.3); g.visible = false; Wt.scene.add(g); return g; })();
const BRETT = Al.leinwand(1.1, 1.5, { px: 512 }); BRETT.visible = false; Wt.scene.add(BRETT);
const brettZeichnen = (gestempelt) => BRETT.userData.zeichne((x, w, h) => { x.fillStyle = "#b8864a"; x.fillRect(0, 0, w, h); x.fillStyle = "#fffdf6"; x.fillRect(26, 60, w - 52, h - 86); x.fillStyle = "#555"; x.fillRect(w / 2 - 70, 20, 140, 50);
  x.fillStyle = "#222"; x.textAlign = "center"; x.font = "900 40px 'Inter Display', sans-serif"; x.fillText("SCHLAFPRÜFUNG", w / 2, 130); x.font = "700 30px 'Inter Display', sans-serif"; x.fillText("25.12. · 8:00 UHR", w / 2, 180);
  for (let i = 0; i < 5; i++) { x.fillStyle = "#c8c8c8"; x.fillRect(60, 230 + i * 44, w - 120, 10); }
  if (gestempelt) { x.save(); x.translate(w / 2, h * 0.68); x.rotate(-0.18); x.strokeStyle = "#d81a2a"; x.lineWidth = 12; x.strokeRect(-210, -95, 420, 190); x.fillStyle = "#d81a2a"; x.font = "900 44px 'Inter Display', sans-serif"; x.fillText("LETZTER SCHLÄFER:", 0, -18); x.font = "900 78px 'Inter Display', sans-serif"; x.fillText("FRITZ", 0, 62); x.restore(); } });
brettZeichnen(false);
// Kuscheltier (Bär), Wärmflasche, Plätzchenteller, Handy-Nachricht
const BAER = (() => { const g = new THREE.Group(); const m = phys("#b8864a", 0.8, 0); const k = kug(0.42, m); g.add(k); const kp = kug(0.32, m); kp.position.y = 0.55; g.add(kp); for (const sx of [-0.2, 0.2]) { const o = kug(0.12, m); o.position.set(sx, 0.82, 0); g.add(o); } g.visible = false; Wt.scene.add(g); return g; })();
const FLASCHE = (() => { const g = box(0.8, 1.0, 0.25, phys("#e83a6a", 0.5, 0.3)); g.visible = false; Wt.scene.add(g); return g; })();
const TELLER = (() => { const g = new THREE.Group(); const t = zyl(0.6, 0.5, 0.06, phys("#ffffff", 0.3, 0.6), 24); g.add(t); for (let i = 0; i < 7; i++) { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.14, 0.05, 6), std({ color: i % 2 ? "#e8b060" : "#8a5a2a" })); p.position.set(Math.cos(i) * 0.3 * (i ? 1 : 0), 0.06, Math.sin(i) * 0.3 * (i ? 1 : 0)); g.add(p); } g.visible = false; Wt.scene.add(g); return g; })();

// ---------- Innen: Stube mit Tannenbaum (STUBE), neue Räume ----------
const ST = Al.STUBE; const STP = (x, y, z) => V(ST.g.position.x + x, y, ST.g.position.z + z);
const TANNE = (() => { const g = new THREE.Group(); const gr = std({ color: "#1f6a3a", roughness: 0.8 }); const st = zyl(0.25, 0.3, 1.0, std({ color: "#6a4a2a" }), 10); st.position.y = 0.5; g.add(st);
  for (const [r, y, h] of [[2.0, 1.6, 2.4], [1.6, 2.9, 2.1], [1.15, 4.0, 1.8], [0.7, 5.0, 1.4]]) { const c = new THREE.Mesh(new THREE.ConeGeometry(r, h, 18), gr); c.position.y = y; g.add(c); }
  const r = zuf(3); for (let i = 0; i < 26; i++) { const y = 1.2 + r() * 4.0, rr = Math.max(0.35, 2.0 * (1 - (y - 0.9) / 5.2)) + 0.02, a = r() * 6.28; const k = kug(0.17, phys(["#e81a2a", "#e8c040", "#3a8ae8", "#f4f4f4"][i % 4], 0.2, 1), 10); k.position.set(Math.cos(a) * rr, y, Math.sin(a) * rr); g.add(k); }
  const stern = new THREE.Mesh(new THREE.OctahedronGeometry(0.35), std({ color: "#ffd23a", metalness: 0.6, roughness: 0.3 })); stern.position.y = 6.0; g.add(stern);
  const gs = []; for (let i = 0; i < 9; i++) { const k = O.geschenk({ farbe: ["#e84a6a", "#3a8ae8", "#5ac85a", "#f2c21a", "#8a4ac8"][i % 5], band: ["#ffd23a", "#ffffff", "#e81a2a"][i % 3], groesse: 0.7 + (i % 3) * 0.2 }); k.position.set(Math.cos(i * 0.9) * (2.2 + (i % 2) * 0.5), 0, Math.sin(i * 0.9) * (1.6 + (i % 2) * 0.4) + 0.6); k.rotation.y = i; g.add(k); gs.push(k); }
  g.userData.geschenke = gs; g.position.copy(STP(4.4, 0, -3.4)); g.scale.setScalar(0.95); Wt.scene.add(g); return g; })();
// Raum-Baukasten (Boden, Wände mit Tapete, Decke), eigenes Licht
const RL = new THREE.PointLight("#ffe8c8", 0, 30, 1.3); Wt.scene.add(RL);
const raumBau = (x, z, Bb, T, Hh, wand, boden) => { const g = new THREE.Group(); g.position.set(x, 0, z); Wt.scene.add(g); const bo = box(Bb, 0.2, T, std({ color: boden, roughness: 0.7 })); bo.position.y = -0.1; g.add(bo);
  const de = box(Bb, 0.2, T, std({ color: "#f4f2ee", roughness: 0.9 })); de.position.y = Hh + 0.1; g.add(de); const wm = std({ color: wand, roughness: 0.9 }), lm = std({ color: "#ffffff", roughness: 0.6 });
  for (const [w, xx, zz, ry] of [[Bb, 0, -T / 2, 0], [T, -Bb / 2, 0, Math.PI / 2], [T, Bb / 2, 0, Math.PI / 2], [Bb, 0, T / 2, 0]]) { const m = box(w, Hh, 0.3, wm); m.position.set(xx, Hh / 2, zz); m.rotation.y = ry; g.add(m); const l = box(w, 0.3, 0.4, lm); l.position.set(xx, 0.15, zz); l.rotation.y = ry; g.add(l); }
  return { g, pos: (a, b, c) => V(x + a, b, z + c), H: Hh }; };
const tuer = (R, xx, zz, ry, farbe = "#f4f0e8") => { const t = new THREE.Group(); const b = box(2.2, 4.6, 0.2, std({ color: farbe, roughness: 0.6 })); b.position.y = 2.3; t.add(b); const k = kug(0.12, std({ color: "#c8a040", metalness: 0.7, roughness: 0.3 })); k.position.set(0.8, 2.2, 0.16); t.add(k);
  const r = box(2.5, 4.8, 0.12, std({ color: "#d8d0c0" })); r.position.set(0, 2.4, -0.05); t.add(r); t.position.set(xx, 0, zz); t.rotation.y = ry; R.g.add(t); return t; };
const fensterNacht = (R, xx, y, zz, ry, w = 3, h = 2.6) => { const f = new THREE.Group(); const gl = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.16, 0.22, 0.42) })); f.add(gl);
  const rm = std({ color: "#f4f4f4", roughness: 0.5 }); for (const [ww, hh, xx2, yy] of [[w + 0.3, 0.2, 0, h / 2], [w + 0.3, 0.2, 0, -h / 2], [0.2, h, -w / 2, 0], [0.2, h, w / 2, 0], [0.12, h, 0, 0]]) { const r = box(ww, hh, 0.2, rm); r.position.set(xx2, yy, 0.05); f.add(r); }
  const sb = box(w + 0.4, 0.15, 0.5, std({ color: "#f4f6fa" })); sb.position.set(0, -h / 2 + 0.05, 0.25); f.add(sb); f.position.set(xx, y, zz); f.rotation.y = ry; R.g.add(f); return f; };
// Schlafzimmer der Eltern (Krall schläft hier): Doppelbett, Nachttische, Fenster, Tür zum Flur
const SZ = raumBau(3000, 3000, 14, 12, 6.5, "#a8c8e8", "#b8865a");
const DBETT = (() => { const g = new THREE.Group(); const h = std({ color: "#7a5232", roughness: 0.6 }); const ge = box(5.6, 1.0, 6.4, h); ge.position.y = 0.8; g.add(ge); const kt = box(5.8, 3.2, 0.4, h); kt.position.set(0, 1.9, -3.2); g.add(kt);
  const ma = box(5.3, 0.5, 6.0, std({ color: "#f4f4fa", roughness: 0.9 })); ma.position.y = 1.55; g.add(ma); const de = box(5.4, 0.45, 4.0, std({ color: "#6a8ad8", roughness: 0.9 })); de.position.set(0, 1.95, 0.9); g.add(de); g.userData.decke = de;
  for (const sx of [-1.3, 1.3]) { const k = box(2.0, 0.5, 1.1, std({ color: "#ffffff", roughness: 0.9 })); k.position.set(sx, 2.0, -2.3); g.add(k); }
  for (const sx of [-3.8, 3.8]) { const n = box(1.4, 1.8, 1.2, h); n.position.set(sx, 0.9, -2.6); g.add(n); } g.position.copy(SZ.pos(0, 0, -2.4)); Wt.scene.add(g); return g; })();
fensterNacht(SZ, -6.84, 3.6, 0, Math.PI / 2, 3, 2.6); const SZ_TUER = tuer(SZ, 3.5, 5.84, Math.PI);
{ const bild = box(2.4, 1.6, 0.1, std({ color: "#f2c21a" })); bild.position.set(0, 4.8, -5.82); SZ.g.add(bild); const sch = box(2.6, 5.2, 1.6, std({ color: "#f4f0e8", roughness: 0.7 })); sch.position.set(5.6, 2.6, -4.4); SZ.g.add(sch); }
// Flur oben mit Treppe nach unten, Türen, Läufer
const FL = raumBau(3000, 3040, 7, 18, 6.5, "#f4e0b8", "#a8743a");
{ const lae = box(2.6, 0.04, 14, std({ color: "#c83a3a", roughness: 0.95 })); lae.position.set(0, 0.02, -1.5); FL.g.add(lae); tuer(FL, -3.34, -5, Math.PI / 2); tuer(FL, -3.34, 1, Math.PI / 2, "#a8c8e8"); tuer(FL, 3.34, -2, -Math.PI / 2, "#f2c21a");
  // Treppenloch am Ende (z > 6): Geländer, Stufen nach unten
  const gel = std({ color: "#7a5232", roughness: 0.6 }); for (let i = 0; i < 6; i++) { const s = box(0.12, 2.2, 0.12, gel); s.position.set(-0.6 + 0, 1.1, 5.4 + i * 0.6); FL.g.add(s); } const hl = box(0.2, 0.2, 3.8, gel); hl.position.set(-0.6, 2.25, 6.9); FL.g.add(hl);
  for (let i = 0; i < 6; i++) { const s = box(2.6, 0.25, 0.7, std({ color: "#b8864a", roughness: 0.6 })); s.position.set(1.8, -0.15 - i * 0.55, 5.6 + i * 0.6); FL.g.add(s); }
  const loch = box(2.8, 0.25, 3.8, std({ color: "#1a1410" })); loch.position.set(1.8, -0.06 - 3.6, 6.8); FL.g.add(loch);
  for (const [z, f] of [[-6, "#3a8ae8"], [3, "#e8c040"]]) { const b = box(1.8, 1.3, 0.1, std({ color: f })); b.position.set(3.32, 4.2, z); b.rotation.y = -Math.PI / 2; FL.g.add(b); } }
// Bad: Badewanne, Kacheln, Waschbecken
const BAD = raumBau(3000, 3080, 9, 9, 6.0, "#bfe4ec", "#e8eef2");
const WANNE = (() => { const g = new THREE.Group(); const w = std({ color: "#ffffff", roughness: 0.25 }); const a = box(5.2, 1.8, 2.6, w); a.position.y = 0.9; g.add(a); const i = box(4.8, 0.3, 2.2, std({ color: "#d8eef6", roughness: 0.2 })); i.position.y = 1.7; g.add(i);
  const hahn = zyl(0.08, 0.08, 0.8, std({ color: "#c8ccd4", metalness: 0.8, roughness: 0.2 }), 8); hahn.position.set(-2.3, 2.2, 0); g.add(hahn); g.position.copy(BAD.pos(-1, 0, -2.9)); Wt.scene.add(g); return g; })();
{ const wb = box(1.8, 0.4, 1.2, std({ color: "#ffffff", roughness: 0.25 })); wb.position.set(3.2, 2.6, -3.6); BAD.g.add(wb); const sp = box(1.6, 2.0, 0.08, std({ color: "#cfe8f4", metalness: 0.6, roughness: 0.1 })); sp.position.set(3.2, 4.4, -4.28); BAD.g.add(sp); tuer(BAD, 0, 4.34, Math.PI); }
// Dachboden: Holzboden, Dachschrägen, Balken, Dachluke mit Leiter, Geschenke-Berg, alte Matratze
const DB = (() => { const x = 3000, z = 3130, g = new THREE.Group(); g.position.set(x, 0, z); Wt.scene.add(g); const holz = std({ color: "#a8743a", roughness: 0.75 }), dunkel = std({ color: "#6a4a2a", roughness: 0.8 });
  const bo = box(18, 0.2, 14, holz); bo.position.y = -0.1; g.add(bo);
  for (const sx of [-1, 1]) { const d = box(0.3, 11.2, 14, std({ color: "#c8a070", roughness: 0.85 })); d.position.set(sx * 4.6, 3.9, 0); d.rotation.z = sx * 0.95; g.add(d); }
  for (const sz of [-7, 7]) { const w = new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape([new THREE.Vector2(-9, 0), new THREE.Vector2(9, 0), new THREE.Vector2(0, 7.6)])), std({ color: "#d8b888", roughness: 0.9, side: THREE.DoubleSide })); w.position.z = sz; g.add(w); }
  const fi = box(0.5, 0.5, 14, dunkel); fi.position.y = 7.4; g.add(fi); for (let i = -2; i <= 2; i++) { for (const sx of [-1, 1]) { const b = box(0.35, 10.6, 0.35, dunkel); b.position.set(sx * 4.5, 3.8, i * 3); b.rotation.z = sx * 0.95; g.add(b); } }
  const fen = new THREE.Mesh(new THREE.CircleGeometry(1.1, 20), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.16, 0.22, 0.42) })); fen.position.set(0, 4.2, -6.95); g.add(fen);
  const luke = new THREE.Group(); const lf = box(2.4, 0.15, 2.4, new THREE.MeshBasicMaterial({ color: new THREE.Color(0.14, 0.2, 0.4) })); luke.add(lf); luke.position.set(3.6, 4.6, 3.2); luke.rotation.z = 0.95; g.add(luke);
  const lei = O.leiter({ hoehe: 6, schief: 0.0 }); lei.position.set(-5.2, 0, 4.6); lei.rotation.y = Math.PI / 2; g.add(lei);   // Bodenleiter (Klappe nach unten) – hier liegt sie hochgezogen
  const mat2 = box(3.2, 0.5, 6.2, std({ color: "#d8c8a8", roughness: 0.95 })); mat2.position.set(-1.2, 0.25, -1); g.add(mat2);
  const gs = []; for (let i = 0; i < 22; i++) { const k = O.geschenk({ farbe: ["#e84a6a", "#3a8ae8", "#5ac85a", "#f2c21a", "#8a4ac8", "#e8803a"][i % 6], band: ["#ffd23a", "#ffffff", "#e81a2a"][i % 3], groesse: 0.7 + (i % 4) * 0.2 });
    const a = i * 0.8; k.position.set(2.6 + Math.cos(a) * (1 + (i % 5) * 0.4), (i > 14 ? 1.0 : 0), -1.5 + Math.sin(a) * (1.4 + (i % 3) * 0.6)); k.rotation.y = i; g.add(k); gs.push(k); }
  const sack = kug(1.4, std({ color: "#8a6a3a", roughness: 0.95 })); sack.scale.set(1, 1.2, 1); sack.position.set(4.6, 1.3, -4.2); g.add(sack);
  const klappe = box(2.4, 0.15, 3.0, holz); klappe.position.set(-5.2, 0.02, 4.6); g.add(klappe);
  return { g, pos: (a, b, c) => V(x + a, b, z + c), klappe }; })();

// ---------- 400 Menschen mit Weckern auf den Dächern und auf der Straße (Instanzen) ----------
const HAEUSER = VG.children.filter(c => c.isGroup && c.userData && c.userData.fenster && Math.abs(c.position.z) < 150).map(h => { const bb = new THREE.Box3().setFromObject(h.children[0]);
  return { h, x: h.position.x, z: h.position.z, br: bb.max.z - bb.min.z, ti: bb.max.x - bb.min.x, H: bb.max.y }; });
const DP = []; { const r = zuf(17);
  for (const hs of HAEUSER) { const y = hs.H + hs.br * 0.36 - 0.05; const n = Math.floor((hs.ti + 0.6) / 2.3); for (let i = 0; i < n; i++) { const lx = -hs.ti / 2 + 1.1 + i * 2.3; DP.push({ x: VG.position.x + hs.x + lx, y, z: VG.position.z + hs.z + (r() - 0.5) * 0.2, dach: true, ry: (hs.x < 0 ? 1 : -1) * Math.PI / 2 + (r() - 0.5) * 0.6, s: 0.84 + r() * 0.2, ph: r() * 6, c: Math.floor(r() * 10), hh: Math.floor(r() * 6), b: Math.floor(r() * 5), art: Math.floor(r() * 4), haus: hs }); } }
  // Straße/Gehweg (für Summen + Jubel vor unserem Haus)
  let n = 0; while (DP.length < 520 && n < 20000) { n++; const x = -9 + r() * 18, z = -70 + r() * 140; if (DP.some(p => !p.dach && Math.abs(p.x - VP(x, 0, 0).x) < 2.2 && Math.abs(p.z - VP(0, 0, z).z) < 2.2)) continue;
    DP.push({ x: VP(x, 0, 0).x, y: 0.3, z: VP(0, 0, z).z, dach: false, ry: 0, s: 0.84 + r() * 0.24, ph: r() * 6, c: Math.floor(r() * 10), hh: Math.floor(r() * 6), b: Math.floor(r() * 5), art: Math.floor(r() * 4) }); } }
const nul4 = new THREE.Matrix4().makeScale(0, 0, 0);
const DMENGE = (() => { const g = new THREE.Group(); Wt.scene.add(g); g.visible = false; const N = DP.length;
  const geo = (w, h, d, x, y, z) => new THREE.BoxGeometry(w, h, d).translate(x, y, z);
  const mk = (geom, mm) => { const im = new THREE.InstancedMesh(geom, mm ?? new THREE.MeshPhysicalMaterial({ color: "#ffffff", roughness: 0.5, clearcoat: 0.3 }), N); im.frustumCulled = false; g.add(im); return im; };
  const hemdT = ["#6a8ae8", "#e86a8a", "#5ac8a0", "#e8a83a", "#8a6ae8", "#4ab0e8", "#e8603a", "#c8a0e8", "#f4f4f4", "#3a8a5a"], hautT = ["#f2cfa8", "#e0a878", "#c88a5a", "#9a6038", "#6a4028", "#f2d0b0"];
  const W = { k: mk(geo(2, 2, 1, 0, 2.95, 0)), aL: mk(geo(0.96, 1.5, 0.96, -1.5, 3.15, 0)), aR: mk(geo(0.96, 1.5, 0.96, 1.5, 3.15, 0)), h: mk(geo(1.25, 1.2, 1.25, 0, 4.62, 0)),
    haar: mk(geo(1.36, 0.5, 1.36, 0, 5.3, 0)), bL: mk(geo(0.96, 1.95, 0.96, -0.5, 0.98, 0)), bR: mk(geo(0.96, 1.95, 0.96, 0.5, 0.98, 0)),
    w: mk(new THREE.CylinderGeometry(0.42, 0.42, 0.26, 14).rotateX(Math.PI / 2).translate(1.5, 2.05, 0.35), phys("#e81a2a", 0.3, 0.7)) };
  // Schlafanzug: Hemd und Hose gleiche Farbe (alle kamen aus dem Bett)
  DP.forEach((p, i) => { const c = new THREE.Color(hemdT[p.c]); W.k.setColorAt(i, c); W.aL.setColorAt(i, c); W.aR.setColorAt(i, c); W.bL.setColorAt(i, c); W.bR.setColorAt(i, c); W.h.setColorAt(i, new THREE.Color(hautT[p.hh]));
    W.haar.setColorAt(i, new THREE.Color(["#2a1a10", "#5a3a1a", "#1a1a1a", "#c8a050", "#8a8a8a"][p.b])); });
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = V(0, 0, 0), sc = V(1, 1, 1), A = new THREE.Matrix4(), T1 = new THREE.Matrix4(), T2 = new THREE.Matrix4();
  // setzen(t, {dach, strasse, modus: "stehen"|"hoch"|"jubel"|"summen", wecker, blick(x,z) Welt, ohne(p)})
  g.setzen = (t, o = {}) => { g.visible = true;
    DP.forEach((p, i) => { const weg = (p.dach ? !o.dach : !o.strasse) || (o.ohne && o.ohne(p)) || (o.weg && o.weg.has(i)); if (weg) { for (const k in W) W[k].setMatrixAt(i, nul4); return; }
      const mod = o.modus ?? "stehen"; const ry = o.blick && !p.dach ? Math.atan2(o.blick.x - p.x, o.blick.z - p.z) + (p.ph - 3) * 0.08 : p.ry + Math.sin(t * 0.6 + p.ph) * 0.1;
      const hu = mod === "jubel" && p.art < 2 ? 0.4 * Math.max(0, Math.sin(t * 6 + p.ph)) : 0, schw = mod === "summen" ? 0.12 * Math.sin(t * 1.6 + p.ph) : 0;
      q.setFromEuler(e.set(0, ry, schw, "YXZ")); sc.setScalar(0.9 * p.s); v.set(p.x, p.y + hu, p.z); m.compose(v, q, sc); for (const k of ["k", "h", "haar", "bL", "bR"]) W[k].setMatrixAt(i, m);
      let wL = 0.15, wR = 0.15; if (mod === "hoch") { wR = Math.PI * (0.8 + 0.1 * Math.sin(t * 2 + p.ph)); wL = 0.3; } else if (mod === "jubel") { wR = Math.PI * 0.95; wL = p.art % 2 ? Math.PI * 0.9 : 0.5; } else if (mod === "summen") { wL = wR = 0.9 + 0.1 * Math.sin(t * 1.6 + p.ph); }
      for (const [im, x0, w] of [[W.aL, -1.5, wL], [W.aR, 1.5, wR], [W.w, 1.5, wR]]) { if (im === W.w && !o.wecker) { im.setMatrixAt(i, nul4); continue; } T1.makeTranslation(x0, 3.9, 0); A.makeRotationX(-w); T2.makeTranslation(-x0, -3.9, 0); im.setMatrixAt(i, m.clone().multiply(T1).multiply(A).multiply(T2)); } });
    for (const k in W) { W[k].instanceMatrix.needsUpdate = true; if (W[k].instanceColor) W[k].instanceColor.needsUpdate = true; } };
  return g; })();
// Wer zwischen Kamera und Motiv steht (oder direkt vor der Kamera), bleibt die ganze Einstellung weg (wie q05)
const MV = new Map(); const shotIdx = (t) => { const G = window.GRENZEN ?? []; const k = G.findIndex(b => t < b); return k < 0 ? G.length - 1 : k; };
let DM_O = null; const dmenge = (t, o = {}) => { DM_O = o; DMENGE.setzen(t, { ...o, weg: MV.get(shotIdx(t)) }); };
const mengeFrei = (t) => { if (!DMENGE.visible) return; const k = shotIdx(t); if (MV.has(k)) return; const G = window.GRENZEN, von = k ? G[k - 1] : 0, bis = Math.min(G[k], DAUER);
  const segs = []; for (const qq of [0.01, 0.25, 0.5, 0.75, 0.99]) { const r = window.renderAt(von + (bis - von) * qq, true); segs.push([r.kam.clone(), r.ziel.clone()]); }
  const set = new Set(); const a = V(0, 0, 0), b = V(0, 0, 0), p = V(0, 0, 0), d = V(0, 0, 0), h = V(0, 0, 0);
  DP.forEach((m, i) => { for (const [kam, ziel] of segs) { const L = kam.distanceTo(ziel); a.copy(kam); b.copy(kam).lerp(ziel, Math.max(0, (L - 3.5) / L)); d.subVectors(b, a);
      for (const y of [1.2, 3.0, 4.8]) { p.set(m.x, m.y + y * m.s * 0.9, m.z); const u = Math.max(0, Math.min(1, d.dot(h.subVectors(p, a)) / Math.max(1e-6, d.lengthSq())));
        if (a.clone().addScaledVector(d, u).distanceTo(p) < 2.2 + 0.04 * u * L || p.distanceTo(kam) < 6.5) { set.add(i); return; } } } });
  MV.set(k, set); window.renderAt(t); };

// ---------- Unsere Haustür (eigene, schwenkbar), Zaun vor unserem Haus weg ----------
HAUS.g.children.forEach(c => { if (c.isMesh && c.geometry.parameters && c.geometry.parameters.width === 1.6 && c.geometry.parameters.height === 3.4) c.visible = false; });
VG.children.forEach(c => { if (c.isGroup && Math.abs(c.position.x + 11.2) < 0.3 && Math.abs(c.position.z - HZ) < 4) c.visible = false; });
const TUER = (() => { const g = new THREE.Group(); const b = box(1.6, 3.4, 0.2, std({ color: "#c83a3a", roughness: 0.6 })); b.position.set(0.8, 1.7, 0); g.add(b); const k = kug(0.12, std({ color: "#e8c040", metalness: 0.7, roughness: 0.3 })); k.position.set(1.35, 1.7, 0.15); g.add(k);
  g.position.copy(VOR(0.06, 0.04, 0.8)); g.rotation.y = Math.PI / 2; Wt.scene.add(g); return g; })();
const tuerAuf = (a) => { TUER.rotation.y = Math.PI / 2 - a * 1.6; };
// Telefon in Papas Hand mit Bildschirm (Text)
const TEL = (() => { const g = new THREE.Group(); const k = box(0.5, 0.95, 0.08, phys("#1a1a1e", 0.3, 0.6)); g.add(k); const s = Al.leinwand(0.44, 0.86, { px: 256, leuchtet: true, hell: 1.2 }); s.position.z = 0.045; g.add(s); g.userData.s = s; g.visible = false; Wt.scene.add(g); return g; })();
const telText = (zeilen, bg = "#1a2a4a") => Al.schreibe(TEL.userData.s, zeilen, { bg, fg: "#ffffff", font: "800 44px 'Inter Display', sans-serif" });
const telHand = (f, rechts = true) => { TEL.visible = true; TEL.position.copy(Fg.handPos(f, rechts)).add(V(0, 0.45, 0)); TEL.rotation.set(-0.3, f.rotation.y, 0); };
// Zettel aus dem Bus (Leinwand)
const ZT = Al.leinwand(1.2, 0.9, { px: 512 }); ZT.visible = false; Wt.scene.add(ZT); ZT.userData.zeichne((x, w, h) => { x.fillStyle = "#fff8e0"; x.fillRect(0, 0, w, h); x.fillStyle = "#6a2a8a"; x.textAlign = "center";
  x.font = "italic 700 54px 'Inter Display', sans-serif"; x.fillText(B.T({ de: "Danke fürs", en: "Thanks for the" }), w / 2, 140); x.fillText(B.T({ de: "Ablenken.", en: "distraction." }), w / 2, 210); x.font = "italic 800 64px 'Inter Display', sans-serif"; x.fillText(B.T({ de: "Gruß, K.", en: "Regards, K." }), w / 2, 320); });
// Ohrstöpsel (gelb) an Kralls Kopf, Koffer, Zelt + Gewitter (Opa-Erinnerung), Schnee-Platte auf unserem Dach
const STOEPSEL = (() => { const g = new THREE.Group(); for (const sx of [-1, 1]) { const s = zyl(0.14, 0.12, 0.3, phys("#ffd23a", 0.6, 0), 10); s.rotation.z = Math.PI / 2; s.position.set(sx * 1.02, 0.1, 0); g.add(s); } krall.userData.kopfG.add(g); g.visible = false; return g; })();
const KOFFER = [O.koffer({ farbe: "#c83a3a" }), O.koffer({ farbe: "#3a6ac8" }), O.koffer({ farbe: "#4ab05a" })]; KOFFER.forEach(k => { k.visible = false; Wt.scene.add(k); });
const ZELT = (() => { const g = new THREE.Group(); const c = new THREE.Mesh(new THREE.ConeGeometry(4, 5, 4, 1, true), std({ color: "#e8803a", roughness: 0.8, side: THREE.DoubleSide })); c.rotation.y = Math.PI / 4; c.position.y = 2.5; g.add(c);
  const bo = box(6, 0.1, 6, std({ color: "#5aa83a" })); g.add(bo); g.position.set(-2400, 0, 2400); Wt.scene.add(g); g.visible = false; return g; })();
const DSCHNEE = (() => { const m = box(HAUS.tiefe + 1.0, 0.45, HAUS.breite * 0.62, std({ color: "#f4f6fa", roughness: 0.95 })); m.visible = false; Wt.scene.add(m); return m; })();
const GARAGE = O.garage({ breite: 8, tiefe: 10, hoehe: 5.5 }); GARAGE.position.copy(VP(-21, 0.04, HZ + HAUS.breite / 2 + 6)); GARAGE.rotation.y = Math.PI / 2; VG.parent.add(GARAGE);

// ---------- Stimmungen / Orte ----------
const nachtAussen = (t, o = {}) => { Wt.U.uTag.value = 0; Wt.U.uWolken.value = 0.3; VS.nacht(true); Wt.hemi.intensity = 1.0; Wt.hemi.color.set("#a8bcff"); Wt.hemi.groundColor.set("#dfe6f4");
  LZ(() => licht(1.15, "#d8e2ff", 0.8, "#ffcf9a")); FLOCKEN.setzen(t, o.flocken ?? VOR(6, 0, 0), o.schnee ?? 0.8); schilder(!!o.schilder); };
const morgenAussen = (t, o = {}) => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 0.6; Wt.U.uAbend.value = 0.55; VS.nacht(false); Wt.hemi.intensity = 0.85; Wt.hemi.color.set("#ffd8c0"); Wt.hemi.groundColor.set("#c8c4d8");
  LZ(() => licht(1.1, "#ffe0c0", 0.7, "#c8b0ff")); FLOCKEN.setzen(t, o.flocken ?? VOR(6, 0, 0), o.schnee ?? 0.25); schilder(!!o.schilder); };
const innen = (R, st = 22, farbe = "#ffe8c8", fill = 10) => { Wt.U.uTag.value = 0; Wt.hemi.intensity = 0.55; Wt.hemi.color.set("#fff0e0"); RL.intensity = st; RL.color.set(farbe); RL.position.copy(R.pos ? R.pos(0, (R.H ?? 6.5) - 1.2, 0) : R); FILL_S = fill;
  LZ(() => licht(0.85, "#fff0d8", 0.45, "#a8c0ff")); };
const stube = (st = 22) => { innen({ pos: STP, H: 6.5 }, st); TANNE.visible = true; };
const zimmerNacht = () => { Rq.ZIMMER.licht.intensity = 9; Rq.ZIMMER.licht.color.set("#ffc890"); Wt.hemi.intensity = 0.45; FILL_S = 12; Wt.U.uTag.value = 0; LZ(() => licht(0.8, "#ffd8b0", 0.5, "#8aa0ff")); };
const ZI = (x, y, z) => { Rq.zimmer.updateMatrixWorld(true); return V(x, y, z).applyMatrix4(Rq.zimmer.matrixWorld); };
const ZROT = Math.PI / 4;
// Familie vor dem Haus (Weg), Krall in der Tür, Bruno dahinter
const FAM = { papa: VOR(7.6, 0.12, -1.9), mama: VOR(7.9, 0.12, 1.9), ich: VOR(9.2, 0.12, 0.1) };
const familie = (t, o = {}) => { const g = o.ges ?? "traurig";
  stell(papa, FAM.papa, -Math.PI / 2 + 0.15, { ges: o.papa ?? g, armR: 0.3 + 0.1 * lauf(t, 0, 1.5), kopfDreh: 0.1 * lauf(t, 1, 0.7) });
  stell(mama, FAM.mama, -Math.PI / 2 - 0.2, { ges: o.mama ?? g, armL: 0.4, armR: 0.5 + 0.1 * lauf(t, 2, 1.3) });
  stell(ich, FAM.ich, -Math.PI / 2, { ges: o.ich ?? g, armL: 0.3, kopfNeig: 0.05 * lauf(t, 0, 2) });
  if (o.koffer !== false) KOFFER.forEach((k, i) => { k.visible = true; k.position.copy(VOR(10.6 + i * 0.4, 0.12, -2.4 + i * 2.4)); k.rotation.y = i; }); };
const krallTuer = (t, pose = {}) => { tuerAuf(1); maske(false); stell(krall, VOR(0.55, 0.3, 0.1), Math.PI / 2, { ges: "ernst", armL: 0.4, ...pose }); stell(bruno, VOR(0.9, 0.3, -3.5), Math.PI / 2 + 0.3, { ges: "ernst", armL: 0.2, armR: 0.2, kopfDreh: 0.1 * lauf(t, 0, 0.5) }); };
const KAM_TUER = (q, fov = 46) => kamera.fahrt(q, VOR(21, 6.5, -10), VOR(20, 6.2, -9), VOR(4, 3.2, 0), VOR(4, 3.2, 0), fov);
const KAM_KRALL = (q, fov = 34) => kamera.fahrt(q, VOR(6.2, 4.8, 2.8), VOR(5.8, 4.8, 2.5), VOR(0.6, 4.3, 0.1), VOR(0.6, 4.3, 0.1), fov);
const KAM_OTS = (q, fov = 34) => kamera.fahrt(q, VOR(13, 6.2, -6.4), VOR(12.4, 6.1, -6.0), VOR(0.6, 3.8, 0.1), VOR(0.6, 3.9, 0.1), fov);
const KAM_FAM = (q, ziel, fov = 40) => kamera.fahrt(q, VOR(2.8, 4.2, ziel.z - VOR(0, 0, 0).z + 1.8), VOR(3.0, 4.2, ziel.z - VOR(0, 0, 0).z + 1.5), ziel.clone().add(V(0, 3.5, 0)), ziel.clone().add(V(0, 3.6, 0)), fov);
const nachbarn = (t, liste = [0, 1, 2]) => { liste.forEach((i, k) => { const f = NB[i]; const z0 = -30 + i * 13; geh(f, VP(7.8 + (i % 2) * 0.8, 0.3, z0), VP(7.8 + (i % 2) * 0.8, 0.3, z0 + 40), t % 40, 0, 40, { ges: "froh", armR: i === 1 ? 1.6 : 0.3 }); }); };
// Schläfer in Betten
const KOPF_H = new Map(); const kopfH = (f) => { if (!KOPF_H.has(f)) { const p = f.position.clone(), r = f.rotation.clone(); f.position.set(0, 0, 0); f.rotation.set(0, 0, 0); Fg.pose(f, {}); KOPF_H.set(f, Fg.kopfPos(f).y); f.position.copy(p); f.rotation.copy(r); } return KOPF_H.get(f); };
// liegt(f, kopf, richtung zum Kopf (Welt, waagerecht), t): Rücken auf kopf.y, Gesicht nach oben
const liegt = (f, kopf, dir, t, pose = {}) => { const d = dir.clone().setY(0).normalize(); const L = kopfH(f); const fuss = kopf.clone().addScaledVector(d, -L); fuss.y = kopf.y; const ry = Math.atan2(-d.x, -d.z);
  return stell(f, fuss, ry, { liegen: 1, ges: "schlaf", atmen: 1, phase: t, ...pose }); };
const schlaeft = (f, kopf, dir, t, ph = 0) => { zipfel(f, true); return liegt(f, kopf, dir, t + ph, { kopfNeig: 0.05 * Math.sin(t * 1.2 + ph) }); };
// Betten: Kopfpunkte (Rücken-Höhe) und Richtung zum Kopfende
const BETT_SZ = (seite) => [SZ.pos(seite * 1.3, 2.75, -4.5), V(0, 0, -1)];      // Doppelbett, seite -1 = Mamas Seite (Krall), +1 = Papas Seite
const BETT_KZ = () => [ZI(-2.2, 2.6, 4.3), ZI(-2.2, 0, 5).sub(ZI(-2.2, 0, 0))];   // Kinderbett
const MATRATZE_DB = () => [DB.pos(-1.2, 1.0, 1.3), V(0, 0, 1)];                    // Opas Matratze auf dem Dachboden
const ZZ = (p, t, ph = 0) => kz(p.clone().add(V(0.3 * Math.sin(t + ph), 0.4 * ((t * 0.7 + ph) % 1), 0)), "Zzz", "#ffffff", 0.5);

// Stube: Fenster mit Vorhang (Bello bellt), Hund
const ST_FEN = fensterNacht(ST, -6.84, 3.4, -1.5, Math.PI / 2, 3, 2.6);
const VORHANG = box(0.12, 3.4, 1.0, std({ color: "#a83a5a", roughness: 0.9 })); ST.g.add(VORHANG); const vorhang = (a) => { VORHANG.position.set(-6.6, 3.5, -1.5 - 1.6 + a * 1.6); VORHANG.scale.z = 1 + a * 2.2; }; vorhang(0);
const BELLO = O.hund({ fell: "#c8864a", groesse: 0.9 }); Wt.scene.add(BELLO); BELLO.visible = false;
const SOFA_S = (i) => STP(-1.3 + i * 2.6, 0.0, -3.7);   // zwei Schläfer sitzen schlafend auf dem Sofa
const sofaSchlaf = (f, i, t, ph = 0) => { zipfel(f, true); return stell(f, SOFA_S(i), 0, { sitz: 1, neig: -0.25, kopfNeig: 0.35 + 0.04 * Math.sin(t * 1.3 + ph), kopfDreh: (i ? -0.4 : 0.4), ges: "schlaf", atmen: 1, phase: t + ph, armL: 0.5, armR: 0.5 }); };
const cut = (t, tc) => { Wt.grade.uniforms.uWisch.value = Math.max(Wt.grade.uniforms.uWisch.value, B.wisch(t, tc - 0.06)); };
const teil = (t, grenzen) => { let k = 0; for (let j = 0; j < grenzen.length; j++) if (t >= grenzen[j]) k = j + 1; return k; };   // Index des Unterschnitts

// =================== EINSTELLUNGEN ===================
// 0 Die Regel: verschneite Straße an Heiligabend, wir ziehen Koffer zu unserem Haus (Kamera steigt)
sh(E[0] + 0.1, (t, q) => { nachtAussen(t, { flocken: VOR(14, 0, 0) });
  geh(papa, VOR(17, 0.3, -9), VOR(12.5, 0.3, -4.5), t, 0, E[0], { ges: "froh", armR: 0.5 }); geh(mama, VOR(18, 0.3, -6.5), VOR(13.5, 0.3, -2.2), t, 0, E[0], { ges: "froh" }); geh(ich, VOR(16, 0.3, -4.5), VOR(11.6, 0.3, -0.4), t, 0, E[0], { ges: "froh", armL: 0.6 });
  KOFFER.forEach((k, i) => { k.visible = true; const f = [papa, mama, ich][i]; f.updateMatrixWorld(true); k.position.copy(f.localToWorld(V(1.4, 0, -0.6))); k.position.y = f.position.y; k.rotation.y = f.rotation.y; });
  geh(NB[2], VP(1.5, 0.06, HZ + 40), VP(1.5, 0.06, HZ - 10), t, 0, 12, { ges: "lachen", armR: 1.2 }, true);
  kamera.fahrt(q, VOR(26, 4.5, -18), VOR(24, 12, -14), VOR(6, 3.5, -2), VOR(2, 6, 0), 50); });
// 1 Fremde Frau im Bett meiner Mama: Schlafzimmer, Krall schläft mit Maske, Kamera fährt heran
sh(E[1] + 0.3, (t, q) => { innen(SZ, 16, "#ffd8b0", 9); maske(true); const [k, d] = BETT_SZ(-1); schlaeft(krall, k, d, t); ZZ(k.clone().add(V(0.4, 1.4, 0)), t);
  kamera.fahrt(q, SZ.pos(3.6, 5.4, -1.0), SZ.pos(2.4, 5.0, -2.2), SZ.pos(-1.3, 2.8, -3.4), SZ.pos(-1.3, 2.9, -4.0), 44); });
// 2 Geschenke unterm Baum (Stube) – dann Papa mit dem Handy, Opa geht nicht ran
sh(E[2] + 0.1, (t, q) => { const tc = wz("Und", 2) - 0.1; if (t < tc) { stube(20); kamera.fahrt(q, STP(0.6, 2.6, 1.8), STP(1.4, 2.3, 1.0), STP(4.4, 1.4, -3.0), STP(4.4, 1.8, -3.2), 44); return; }
  nachtAussen(t); cut(t, tc); familie(t, { ges: "traurig", koffer: true }); stell(papa, FAM.papa, -Math.PI / 2 + 0.7, { ges: "traurig", armR: 2.7, armRz: 0.4, kopfNeig: 0.15 }); telHand(papa); telText(["OPA", "", B.T({ de: "keine Antwort", en: "no answer" })]);
  KAM_FAM(q, FAM.papa, 40); });
// 3 Vorschau: 400 Menschen im Schlafanzug auf den Dächern, Wecker in der Hand
sh(E[3] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, HZ - 20), schnee: 0.5 }); dmenge(t, { dach: true, modus: "hoch", wecker: true });
  kamera.fahrt(q, VP(2, 22, HZ + 36), VP(4, 26, HZ + 18), VP(-14, 10, HZ - 30), VP(-12, 9, HZ - 44), 52); });
// 4 Teaser: Dachboden im Dunkeln, Geschenke, ein roter Stiefel ragt hinter dem Sack hervor (Opa – noch nicht verraten)
sh(E[4] + 0.3, (t, q) => { innen(DB, 6, "#9ab0ff", 5); liegt(opa, ...MATRATZE_DB(), t, { ges: "schlaf", atmen: 1, phase: t }); ZZ(DB.pos(-1.2, 2.4, -3.8), t);
  kamera.fahrt(q, DB.pos(5.5, 2.2, 5.5), DB.pos(4.6, 2.0, 4.0), DB.pos(2.6, 1.2, -1.5), DB.pos(1.8, 1.0, -2.0), 40); });
// 5 Like & Abo: ich vor dem Haus, winke in die Kamera, Schnee fällt
sh(E[5] + 0.1, (t, q) => { nachtAussen(t, { flocken: VOR(10, 0, 3) }); stell(ich, VOR(9.5, 0.3, 3.2), Math.PI / 2 + 0.5, { ges: t < M(5, 0.55) ? "froh" : "lachen", armR: 2.6 + 0.35 * lauf(t, 0, 7), armRz: -0.3, kopfNeig: 0.06 * lauf(t, 0, 2) });
  geh(papa, VOR(15, 0.3, -2), VOR(11.5, 0.3, -0.5), t, Z[5], E[5], { ges: "froh" }); KOFFER[0].visible = true; papa.updateMatrixWorld(true); KOFFER[0].position.copy(papa.localToWorld(V(1.4, 0, -0.6))); KOFFER[0].position.y = 0.3; KOFFER[0].rotation.y = papa.rotation.y;
  kamera.fahrt(q, VOR(15.5, 4.2, 6.6), VOR(15.0, 4.0, 6.3), VOR(9.5, 3.6, 3.2), VOR(9.5, 3.6, 3.2), 40); });
// 6 Heiligabend 18 Uhr: wir kommen den Weg herauf, im Haus brennt Licht (Tanne im Fenster)
sh(E[6] + 0.1, (t, q) => { nachtAussen(t); for (const [f, z0, p1] of [[papa, -1.3, FAM.papa], [mama, 1.5, FAM.mama], [ich, 0.1, FAM.ich]]) geh(f, VOR(12.5, 0.12, z0), p1, t, Z[6], E[6] - 0.3, { ges: "froh", armL: 0.4 });
  KOFFER.forEach((k, i) => { const f = [papa, mama, ich][i]; f.updateMatrixWorld(true); k.visible = true; k.position.copy(f.localToWorld(V(1.4, 0, -0.6))); k.position.y = 0.12; k.rotation.y = f.rotation.y; });
  geh(NB[4], VP(8.4, 0.3, HZ - 20), VP(8.4, 0.3, HZ + 20), t, Z[6] - 3, E[6] + 6, { ges: "froh" });
  kamera.fahrt(q, VOR(17, 3.6, 9), VOR(15, 4.2, 7), VOR(4, 3.4, 0), VOR(2, 3.6, 0), 48); });
// 7 Papa steckt den Schlüssel ins Schloss – er passt nicht
sh(E[7] + 0.1, (t, q) => { nachtAussen(t); tuerAuf(0); const dreh = t > wz("passt", 7) - 0.4; stell(papa, VOR(1.6, 0.3, 1.0), -Math.PI / 2, { ges: dreh ? "staunen" : "ernst", armR: 1.5 + (dreh ? 0.12 * Math.sin(t * 18) : 0), armRz: 0.15, neig: 0.1 });
  stell(mama, FAM.mama, -Math.PI / 2 - 0.3, { ges: "ernst", armL: 0.3 }); stell(ich, FAM.ich, -Math.PI / 2 + 0.3, { ges: dreh ? "staunen" : "froh" });
  kamera.fahrt(q, VOR(8.4, 4.8, -4.2), VOR(8.0, 4.6, -3.8), VOR(1.0, 3.0, 0.6), VOR(1.0, 2.9, 0.6), 36); });
// 8 Die Tür geht auf: Krall in Mamas Bademantel, Schlafmaske auf der Stirn
sh(E[8] + 0.1, (t, q) => { nachtAussen(t); const a = ease((t - Z[8]) / 1.2); tuerAuf(a); maske(false); stell(krall, VOR(lerp(-0.2, 0.55, ease((t - Z[8] - 0.6) / 1.0)), 0.3, 0.1), Math.PI / 2, { ges: "ernst", armL: 0.4, armR: t > wz("rosa", 8) ? 2.7 : 0.4, armRz: 0.2 });
  familie(t, { ges: "staunen", koffer: true }); KAM_OTS(q, 40); });
// 9 Krall: „Ich habe letzte Nacht hier geschlafen. Frohe Weihnachten. Mein Haus.“
sh(E[9] + 0.1, (t, q) => { nachtAussen(t); krallTuer(t, { ges: t > wz("Frohe", 9) ? "froh" : "reden", armR: t > wz("Mein", 9) ? 1.6 : 0.4, armL: 0.3, kopfNeig: -0.12 }); familie(t, { ges: "staunen" }); KAM_KRALL(q, 34); });
// 10 Bruno, der Butler im Frack, trägt ihr Kopfkissen wie eine Krone
const KISSEN = box(1.9, 0.5, 1.2, std({ color: "#f4e8ff", roughness: 0.9 })); KISSEN.visible = false; Wt.scene.add(KISSEN);
sh(E[10] + 0.1, (t, q) => { nachtAussen(t); krallTuer(t, { ges: "froh" }); stell(bruno, VOR(0.9, 0.3, -2.2), Math.PI / 2 + 0.3, { ges: "ernst", armL: 2.9, armR: 2.9, armLz: 0.15, armRz: -0.15 });
  KISSEN.visible = true; bruno.updateMatrixWorld(true); KISSEN.position.copy(Fg.handPos(bruno, true)).lerp(Fg.handPos(bruno, false), 0.5).add(V(0, 0.45, 0)); KISSEN.rotation.y = bruno.rotation.y;
  kamera.fahrt(q, VOR(9.5, 2.8, -7.0), VOR(9.0, 2.7, -6.6), VOR(0.9, 5.2, -2.7), VOR(0.9, 6.4, -2.7), 42); });
// 11 Drinnen bellt Bello am Fenster, Bruno zieht den Vorhang zu
sh(E[11] + 0.1, (t, q) => { stube(20); BELLO.visible = true; BELLO.position.copy(STP(-5.2, 0.1 + 0.15 * Math.max(0, Math.sin(t * 7)), -1.5)); BELLO.rotation.set(-0.2 + 0.06 * Math.max(0, Math.sin(t * 14)), -Math.PI / 2, 0, "YXZ");
  const tz = wz("Vorhang", 11) - 0.6; vorhang(ease((t - tz) / 0.8)); geh(bruno, STP(-2.0, 0, -4.4), STP(-5.4, 0, -3.6), t, Z[11], tz, { ges: "ernst", armR: t > tz ? 2.2 : 0.4, armRz: 0.3 });
  kamera.fahrt(q, STP(2.6, 4.0, 3.8), STP(2.0, 3.8, 3.2), STP(-4.8, 2.4, -2.2), STP(-5.0, 2.6, -2.4), 46); });
// 12 Das war Frau Krall, die Schlafkönigin: 312 Häuser (lila Zahl über ihrem Kopf)
sh(E[12] + 0.1, (t, q) => { nachtAussen(t); krallTuer(t, { ges: "froh", armL: 1.1, armLz: 0.5, kopfNeig: -0.15 }); familie(t, { ges: "staunen" }); if (t > wz("dreihundertzwölf", 12) - 0.2) kz(krall, B.T({ de: "312 HÄUSER", en: "312 HOUSES" }), "#d89aff", 1.15);
  kamera.fahrt(q, VOR(5.2, 2.6, 6.0), VOR(4.8, 2.8, 5.4), VOR(0.6, 4.8, 0.1), VOR(0.6, 5.2, 0.1), 42); });
// 13 Mama: „Da drin liegen die Geschenke für die Kinder!“
sh(E[13] + 0.1, (t, q) => { nachtAussen(t); krallTuer(t); familie(t, { ges: "traurig" }); stell(mama, FAM.mama, -Math.PI / 2 - 0.2, { ges: "weinen", armL: 1.8 + 0.2 * lauf(t, 0, 5), armR: 1.8 + 0.2 * lauf(t, 1, 5), armLz: 0.4, armRz: -0.4 });
  KAM_FAM(q, FAM.mama, 40); });
// 14 Krall: Morgen um acht kommt der Schlafprüfer … für immer
sh(E[14] + 0.1, (t, q) => { nachtAussen(t); krallTuer(t, { ges: "reden", armR: t > wz("acht", 14) && t < wz("Wer", 14) ? 2.6 : 1.0, armRz: -0.1, kopfDreh: 0.1 * lauf(t, 0, 0.8) }); familie(t, { ges: "angst" });
  if (t > wz("acht", 14)) uhr(B.T({ de: "8:00 – SCHLAFPRÜFER", en: "8:00 – SLEEP INSPECTOR" }), "gelb"); KAM_OTS(q, 34); });
// 15 Die Tür geht zu – drinnen der Weihnachtsbaum (Blick von innen durch die Tür nach draußen auf uns)
sh(E[15] + 0.3, (t, q) => { const tc = wz("Mit", 15) - 0.1; if (t < tc) { nachtAussen(t); tuerAuf(1 - ease((t - Z[15]) / 0.8)); familie(t, { ges: "traurig" }); KAM_TUER(q, 46); return; }
  cut(t, tc); stube(14); kamera.fahrt(q, STP(-2.5, 2.8, 3.6), STP(-1.8, 3.0, 2.6), STP(4.4, 3.0, -3.4), STP(4.4, 3.2, -3.4), 46); });
// 16 Wir hatten 14 Stunden (Zähler) – einer muss rein, einschlafen, nach ihr aufwachen
sh(E[16] + 0.1, (t, q) => { nachtAussen(t); tuerAuf(0); familie(t, { ges: "ernst" }); stell(ich, FAM.ich, -Math.PI / 2, { ges: "ernst", armR: t > wz("einschlafen", 16) ? 1.4 : 0.3, kopfDreh: t > wz("einschlafen", 16) ? -0.4 : 0 });
  uhr(B.T({ de: "NOCH 14:00:00", en: "14:00:00 LEFT" })); kamera.fahrt(q, VOR(18, 5.4, 6), VOR(17, 5.6, 5), VOR(8.4, 3.4, 0), VOR(8.2, 3.6, 0), 44); });
// 17 Und Opa? Papa ruft wieder an – „keine Antwort“; Mama sucht die Straße ab
sh(E[17] + 0.1, (t, q) => { nachtAussen(t); familie(t, { ges: "traurig", koffer: false }); stell(papa, VOR(9, 0.3, -2.4), -Math.PI / 2 + 0.8, { ges: "traurig", armR: 2.7, armRz: 0.4 }); telHand(papa); telText(["OPA", "", B.T({ de: "Anruf …", en: "Calling …" })]);
  stell(mama, VOR(12, 0.3, 3.4), 0.6 + 0.5 * lauf(t, 0, 0.4), { ges: "ernst", armR: 2.0, armRz: -0.6 });
  kamera.fahrt(q, VOR(17, 4.8, -9), VOR(16.4, 4.8, -8.2), VOR(9.6, 3.8, -1.4), VOR(9.8, 3.8, -1.2), 44); });
// ===== 19:30 =====
// 18 Papa hält die Leiter, ich klettere zum Kinderzimmerfenster
const KZ_F = () => VOR(0.25, 0, -HAUS.breite / 3);
sh(E[18] + 0.1, (t, q) => { nachtAussen(t); const f = KZ_F(); LEITER.visible = true; LEITER.position.copy(f).add(V(1.6, 0.04, 0)); LEITER.rotation.set(0, Math.PI / 2, 0); LEITER.rotation.order = "YXZ"; LEITER.rotation.x = -0.2;
  const k = Math.min(1, Math.max(0, (t - Z[18] - 1) / (E[18] - Z[18] - 1))); stell(ich, f.clone().add(V(1.6 - 0.2 - k * 1.1, 0.4 + k * 4.4, 0)), -Math.PI / 2, { armL: 2.8 + 0.3 * Math.sin(t * 6), armR: 2.8 - 0.3 * Math.sin(t * 6), ges: "ernst", lauf: 0.6, phase: t * 6 });
  stell(papa, f.clone().add(V(3.4, 0.12, 0.2)), -Math.PI / 2, { ges: "ernst", armL: 1.5, armR: 1.5, armLz: 0.2, armRz: -0.2 });
  kamera.fahrt(q, f.clone().add(V(9, 3.2, 7)), f.clone().add(V(8, 4.6, 6)), f.clone().add(V(1.4, 3.6, 0)), f.clone().add(V(1.2, 5.0, 0)), 46); });
// 19 Das Fenster klemmt, springt auf – Schnee vom Sims fällt auf Papas Mütze
const SBROCK = [0, 1, 2, 3, 4, 5].map(() => { const k = kug(0.25, std({ color: "#f8fafc", roughness: 0.95 }), 10); k.visible = false; Wt.scene.add(k); return k; });
sh(E[19] + 0.1, (t, q) => { nachtAussen(t); const f = KZ_F(); LEITER.visible = true; LEITER.position.copy(f).add(V(1.6, 0.04, 0)); LEITER.rotation.set(-0.2, Math.PI / 2, 0, "YXZ");
  const auf = t > wz("springt", 19); stell(ich, f.clone().add(V(0.5, 4.8, 0)), -Math.PI / 2, { armL: 2.4 + (auf ? 0 : 0.15 * Math.sin(t * 16)), armR: 2.4 - (auf ? 0 : 0.15 * Math.sin(t * 16)), ges: auf ? "staunen" : "angst", neig: 0.15 });
  stell(papa, f.clone().add(V(3.4, 0.12, 0.2)), -Math.PI / 2, { ges: t > wz("Papas", 19) ? "staunen" : "ernst", armL: 1.5, armR: 1.5, kopfNeig: -0.4 });
  const t0 = wz("Schnee", 19); SBROCK.forEach((k, i) => { const a = t - t0; if (a < 0) { k.visible = false; return; } k.visible = true; k.position.copy(f).add(V(0.8 + (i % 3) * 0.3 + a * 0.8, Math.max(papa.position.y + 5.4, 6.2 - 4.9 * a * a), -0.4 + i * 0.16)); });
  kamera.fahrt(q, f.clone().add(V(10, 4.2, 7)), f.clone().add(V(9.4, 4.4, 6.4)), f.clone().add(V(1.5, 4.4, 0)), f.clone().add(V(2.0, 4.0, 0)), 46); });
// 20 Ich rutsche rein, Zimmer dunkel, in meinem Bett ein fremder Mann im gestreiften Schlafanzug
sh(E[20] + 0.1, (t, q) => { zimmerNacht(); Rq.ZIMMER.licht.intensity = 5; const tc = wz("Und", 20); const [k, d] = BETT_KZ(); schlaeft(SCHL[0], k, d, t); Rq.ZIMMER.decke.visible = true;
  if (t < tc) stell(ich, ZI(1.2, 0, lerp(-5, -3.2, ease((t - Z[20]) / 1.5))), ZROT, { ges: "ernst", armL: 0.8, armR: 0.8, neig: 0.2, lauf: 0.5, phase: t * 4 });
  else stell(ich, ZI(1.2, 0, -3.2), ZROT - 0.6, { ges: "angst", armL: 2.0, armR: 2.0, armLz: 0.4, armRz: -0.4 });
  ZZ(k.clone().add(V(0, 1.4, 0)), t); kamera.fahrt(q, ZI(4.6, 6.0, -1.6), ZI(4.2, 5.8, -1.2), ZI(-1.2, 2.4, 1.6), ZI(-1.6, 2.4, 2.4), 50); });
// 21 Er schnarcht – mit meinem Kuscheltier im Arm (nah)
sh(E[21] + 0.1, (t, q) => { zimmerNacht(); Rq.ZIMMER.licht.intensity = 5; const [k, d] = BETT_KZ(); schlaeft(SCHL[0], k, d, t); SCHL[0].updateMatrixWorld(true); BAER.visible = true; BAER.position.copy(SCHL[0].localToWorld(V(0.2, 3.0, 0.9))); BAER.rotation.set(0.3, ZROT, 0);
  ZZ(k.clone().add(V(0, 1.4, 0)), t); kamera.fahrt(q, ZI(1.4, 4.6, 1.0), ZI(1.2, 4.4, 1.4), ZI(-2.0, 2.6, 3.0), ZI(-2.0, 2.6, 3.2), 42); });
// 22 Flur: ich schleiche; Elternbett: noch einer; Sofa: zwei; Badewanne: Oma mit Wärmflasche
sh(E[22] + 0.1, (t, q) => { const g1 = wz("Bett", 22) - 0.3, g2 = wz("Sofa", 22) - 0.3, g3 = wz("Badewanne", 22) - 0.3; const k = teil(t, [g1, g2, g3]);
  if (k === 0) { innen(FL, 12, "#ffd8b0", 8); geh(ich, FL.pos(-0.6, 0, 4.0), FL.pos(-0.6, 0, 0.5), t, Z[22], g1, { ges: "angst", neig: 0.25, armL: 0.8, armR: 0.8 }); kamera.fahrt(q, FL.pos(1.6, 4.6, -7.6), FL.pos(1.4, 4.4, -7.0), FL.pos(-0.6, 2.4, 3.0), FL.pos(-0.6, 2.4, 0.8), 46); return; }
  if (k === 1) { cut(t, g1); innen(SZ, 9, "#ffc8a0", 7); const [kp, d] = BETT_SZ(1); schlaeft(SCHL[1], kp, d, t); ZZ(kp.clone().add(V(0, 1.4, 0)), t); kamera.fahrt(q, SZ.pos(4.6, 5.2, 3.6), SZ.pos(4.0, 5.0, 3.0), SZ.pos(1.2, 2.2, -2.8), SZ.pos(1.2, 2.2, -3.0), 46); return; }
  if (k === 2) { cut(t, g2); stube(10); sofaSchlaf(SCHL[2], 0, t); sofaSchlaf(SCHL[3], 1, t, 2); ZZ(STP(-1.3, 5.0, -3.4), t); ZZ(STP(1.3, 5.0, -3.4), t, 1.7);
    kamera.fahrt(q, STP(0, 4.4, 3.4), STP(0, 4.2, 2.8), STP(0, 2.6, -3.4), STP(0, 2.6, -3.4), 48); return; }
  cut(t, g3); innen(BAD, 7, "#eaf4ff", 5); stell(SCHL[7], BAD.pos(-1.4, -0.3, -2.9), Math.PI / 2, { sitz: 1, ges: "schlaf", neig: -0.4, kopfNeig: 0.3, atmen: 1, phase: t, armL: 1.4, armR: 1.4, armLz: 0.4, armRz: -0.4 }); zipfel(SCHL[7], true);
  FLASCHE.visible = true; FLASCHE.position.copy(Fg.handPos(SCHL[7], true)).lerp(Fg.handPos(SCHL[7], false), 0.5); FLASCHE.rotation.y = Math.PI / 2; ZZ(Fg.kopfPos(SCHL[7]).add(V(0, 1, 0)), t);
  kamera.fahrt(q, BAD.pos(2.4, 4.0, 2.6), BAD.pos(2.0, 3.8, 2.0), BAD.pos(-1.2, 2.6, -2.9), BAD.pos(-1.2, 2.6, -2.9), 40); });
// 23 Acht Schläfer – ich zähle an den Fingern (Zahl über dem Kopf)
sh(E[23] + 0.1, (t, q) => { innen(FL, 12, "#ffd8b0", 9); const n = Math.min(8, 1 + Math.floor((t - Z[23]) * 3)); stell(ich, FL.pos(-0.6, 0, 0.5), Math.PI, { ges: "staunen", armR: 1.8, armL: 1.8, armLz: 0.3, armRz: -0.3, kopfDreh: 0.2 * lauf(t, 0, 3) });
  kz(ich, String(n), "#d89aff", 1.1); kamera.fahrt(q, FL.pos(0.4, 4.0, -4.4), FL.pos(0.2, 3.9, -3.8), FL.pos(-0.6, 3.6, 0.5), FL.pos(-0.6, 3.6, 0.5), 42); });
// 24 Dann höre ich sie unten am Telefon: ich am Geländer, Blick über die Treppe nach unten
sh(E[24] + 0.2, (t, q) => { innen(FL, 11, "#ffd8b0", 9); stell(ich, FL.pos(0.6, 0, 4.6), 0.3, { ges: "angst", neig: 0.35, kopfNeig: 0.35, armL: 0.9, armR: 0.9 });
  kamera.fahrt(q, FL.pos(-2.4, 4.4, 1.2), FL.pos(-2.2, 4.2, 1.6), FL.pos(1.4, 0.8, 7.0), FL.pos(1.6, 0.2, 7.4), 48); });
// 25 Krall unten am Telefon (Stube): „… heute Nacht schlafen wir in allen vierzig Häusern.“
sh(E[25] + 0.1, (t, q) => { stube(18); maske(false); stell(krall, STP(1.6, 0, 0.6), -0.4 + 0.2 * lauf(t, 0, 0.6), { ges: t > wz("vierzig", 25) - 0.3 ? "froh" : "reden", armR: 2.6, armRz: 0.35, armL: t > wz("vierzig", 25) ? 1.4 : 0.4 }); TEL.visible = true; TEL.position.copy(Fg.kopfPos(krall)).add(V(0.55, -0.1, 0.25)); TEL.rotation.set(0, -0.4, 0.3); telText([""], "#111");
  stell(bruno, STP(-2.5, 0, -0.4), 0.5, { ges: "ernst", armL: 2.9, armR: 2.9 }); KISSEN.visible = true; KISSEN.position.copy(Fg.handPos(bruno, true)).lerp(Fg.handPos(bruno, false), 0.5).add(V(0, 0.45, 0));
  if (t > wz("vierzig", 25)) kz(krall, "40", "#d89aff", 1.2); kamera.fahrt(q, STP(-1.0, 4.2, 5.0), STP(-0.6, 4.1, 4.6), STP(1.4, 3.8, 0.6), STP(1.4, 3.8, 0.6), 40); });
// 26 Alle vierzig: Kamerafahrt über die Straße – Ben, Yilmaz, Frau Sommer (Namen über den Häusern)
const HAUS_BEN = HAEUSER.filter(h => h.x < 0 && h.z > HZ + 10).sort((a, b) => a.z - b.z)[0], HAUS_YIL = HAEUSER.filter(h => h.x > 0).sort((a, b) => Math.abs(a.z - HZ) - Math.abs(b.z - HZ))[0], HAUS_SOM = HAEUSER.filter(h => h.x < 0 && h.z < HZ - 10).sort((a, b) => b.z - a.z)[0];
const VW = (x, y, zw) => V(VG.position.x + x, y, zw);
const hausP = (h, y = 14) => V(VG.position.x + h.x, y, VG.position.z + h.z);
sh(E[26] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, HZ) }); if (t > wz("Ben", 26) - 0.2) kz(hausP(HAUS_BEN, HAUS_BEN.H + 7), "BEN", "#ffd23a", 1.2); if (t > wz("Yilmaz", 26) - 0.2) kz(hausP(HAUS_YIL, HAUS_YIL.H + 7), "YILMAZ", "#ffd23a", 1.2);
  if (t > wz("Sommer", 26) - 0.2) kz(hausP(HAUS_SOM, HAUS_SOM.H + 7), "FRAU SOMMER", "#ffd23a", 1.2);
  kamera.fahrt(q, VP(2, 16, HZ + 46), VP(2, 18, HZ - 34), VP(-10, 5, HZ + 18), VP(-10, 5, HZ - 50), 58); });
// 27 Die Treppe knarrt unter meinem Fuß (nah auf Fuß und Gesicht)
sh(E[27] + 0.3, (t, q) => { innen(FL, 11, "#ffd8b0", 9); const tk = wz("knarrt", 27); stell(ich, FL.pos(1.8, -0.55, 6.2), 0, { ges: t > tk ? "angst" : "ernst", lauf: t < tk ? 0.4 : 0, phase: 1.2, armL: t > tk ? 2.0 : 0.6, armR: t > tk ? 2.0 : 0.6, armLz: 0.3, armRz: -0.3 });
  kamera.fahrt(q, FL.pos(-0.4, 3.2, 9.0), FL.pos(-0.2, 3.0, 8.8), FL.pos(1.8, 2.4, 6.2), FL.pos(1.8, 2.6, 6.2), 44); });
// 28 Bruno packt mich am Kragen, trägt mich durchs Haus, setzt mich draußen in den Schnee
sh(E[28] + 0.1, (t, q) => { const tc = wz("setzt", 28) - 0.2; if (t < tc) { innen(FL, 12, "#ffd8b0", 9); geh(bruno, FL.pos(-0.4, 0, 5.4), FL.pos(-0.4, 0, -0.6), t, Z[28], tc, { ges: "ernst", armR: 2.2 });
    bruno.updateMatrixWorld(true); stell(ich, Fg.handPos(bruno, true).add(V(0, -2.4, 0)), bruno.rotation.y + Math.PI, { ges: "schreien", lauf: 1, phase: t * 14, armL: 2.4, armR: 2.4 });
    kamera.fahrt(q, FL.pos(-1.8, 4.8, -8.0), FL.pos(-1.6, 4.6, -7.6), FL.pos(-0.4, 4.0, 3.0), FL.pos(-0.4, 4.0, -2.0), 46); return; }
  cut(t, tc); nachtAussen(t); tuerAuf(1); stell(bruno, VOR(0.7, 0.3, 0.1), Math.PI / 2, { ges: "ernst", armR: lerp(2.0, 0.8, ease((t - tc) / 0.8)) }); stell(ich, VOR(4.2, lerp(1.6, 0.1, ease((t - tc) / 0.5)), 0.4), -Math.PI / 2, { sitz: 1, ges: "traurig", armL: 0.6, armR: 0.6 });
  kamera.fahrt(q, VOR(11, 3.4, 5.0), VOR(10.5, 3.4, 4.5), VOR(2.2, 2.8, 0.2), VOR(2.4, 2.6, 0.2), 44); });
// 29 Mein Kuscheltier hat er gleich dabehalten (Bruno in der Tür, Bär in der Hand, Tür zu)
sh(E[29] + 0.1, (t, q) => { nachtAussen(t); tuerAuf(1 - ease((t - wz("dabehalten", 29)) / 0.6)); stell(bruno, VOR(0.2, 0.3, 0.3), Math.PI / 2, { ges: "ernst", armR: 1.6, armRz: 0.2 }); BAER.visible = true; BAER.position.copy(Fg.handPos(bruno, true)).add(V(0, 0.4, 0)); BAER.rotation.set(0, Math.PI / 2, 0);
  stell(ich, VOR(4.2, 0.1, 0.4), -Math.PI / 2, { sitz: 1, ges: "traurig", armR: 1.6, armRz: -0.2 }); kamera.fahrt(q, VOR(10, 2.4, -5.0), VOR(9.4, 2.4, -4.6), VOR(1.0, 3.4, 0.2), VOR(1.0, 3.4, 0.2), 40); });
// 30 Vor dem Haus springt der Schlafbus an (Schrift), fährt los, die Straße runter
sh(E[30] + 0.1, (t, q) => { nachtAussen(t); const tl = wz("fährt", 30); const u = Math.max(0, t - tl); busSetzen(VP(3, 0.06, HZ - 3 - 4 * u * u), Math.PI); stell(ich, VOR(4.2, 0.1, 0.4), -Math.PI / 2 + 0.9, { sitz: t < tl ? 1 : 0, ges: "staunen", armR: t > tl ? 2.2 : 0.4 });
  if (t > tl) rauchBus(t, tl); kamera.fahrt(q, VOR(5.5, 3.6, 7.5), VOR(6.0, 3.8, 6.5), VP(3, 3.4, HZ - 2), VP(3, 3.4, HZ - 12), 50); });
const rauchBus = (t, t0) => { BUS.updateMatrixWorld(true); const p = BUS.localToWorld(V(1.4, 0.8, -8.4)); Al.rauch(t, true, { x: p.x, y: p.y, z: p.z, t0, staerke: 0.6 }); };
// ===== 20:00 Verfolgung =====
// Strecke: Straße entlang -z, Bus vorn, Schlitten dahinter; bei Z_GARTEN der Sprung über den Zaun (rechte Seite), Schneewehe am Ende
const Z_GARTEN = HZ - 62, Z_WEHE = HZ - 128;
const busZ = (t) => { const t0 = wz("fährt", 30); const u = Math.max(0, t - t0); return HZ - 3 - Math.min(4 * u * u, 8 * u + 0) - Math.max(0, u - 2) * 4; };
const schl = (p, ry, t, mitPapa = true, ges = "schreien") => { SCHLITTEN.visible = true; SCHLITTEN.position.copy(p); SCHLITTEN.rotation.set(0, ry, 0); SCHLITTEN.updateMatrixWorld(true);
  stell(ich, SCHLITTEN.localToWorld(V(0, 0.95, 0.9)), ry, { sitz: 1, ges, armL: 1.4, armR: 1.4, armLz: 0.3, armRz: -0.3 }); if (mitPapa) stell(papa, SCHLITTEN.localToWorld(V(0, 0.95, -0.9)), ry, { sitz: 1, ges, armL: 1.6, armR: 1.6, armLz: 0.5, armRz: -0.5, neig: 0.15 }); };
// 31 Ich renne in die Garage und reiße Opas Holzschlitten von der Wand
sh(E[31] + 0.1, (t, q) => { nachtAussen(t, { flocken: GARAGE.position }); const g = GARAGE.position; const tw = wz("reiße", 31); const p0 = VOR(8, 0.12, 2), p1 = V(g.x + 7.2, 0.1, g.z + 1.2);
  geh(ich, p0, p1, t, Z[31], tw - 0.2, { ges: "ernst", armL: 1.0 }, true); if (t > tw - 0.2) stell(ich, p1, -Math.PI / 2 - 0.3, { ges: "schreien", armL: 2.4, armR: 2.4, neig: -0.1 });
  SCHLITTEN.visible = true; const a = ease((t - tw) / 0.7); SCHLITTEN.position.set(g.x + 5.4 + a * 0.6, lerp(2.1, 0.1, a), g.z - 1.2); SCHLITTEN.rotation.set(lerp(-1.35, 0, a), Math.PI / 2, 0, "YXZ");
  kamera.fahrt(q, V(g.x + 16, 4.0, g.z + 7), V(g.x + 14.5, 3.8, g.z + 6), V(g.x + 5, 2.4, g.z), V(g.x + 6, 2.0, g.z), 46); });
// 32 Papa springt hinter mich, wir sausen hinter dem Bus her (von vorn, Bus im Hintergrund)
sh(E[32] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, HZ - 30) }); const u = (t - Z[32]) / (E[32] - Z[32]); const z = HZ - 8 - u * 34; schl(VP(-1, 0.1, z), Math.PI, t, t > wz("springt", 32) + 0.3, "lachen");
  if (t < wz("springt", 32) + 0.3) stell(papa, VP(-1, 0.06, z + 2.6), Math.PI, { renn: 1, phase: t * 9, ges: "schreien", armL: 2.4 }); busSetzen(VP(3, 0.06, z - 22 - u * 6), Math.PI); rauchBus(t, Z[32]);
  kamera.fahrt(q, VP(2.6, 3.4, z - 7.5), VP(2.4, 3.2, z - 7.5), VP(-1, 2.6, z), VP(-1, 2.4, z), 50); });
// 33 Der Bus biegt ab, wir nicht: über den Gartenzaun, durch den Schneemann, zurück auf die Straße
const SPRUNG = (u) => { const pts = [VP(-1, 0.1, Z_GARTEN + 24), VP(6, 0.1, Z_GARTEN + 10), VP(12, 1.8, Z_GARTEN + 4), VP(15, 0.1, Z_GARTEN), VP(16, 0.1, Z_GARTEN - 4), VP(10, 1.5, Z_GARTEN - 10), VP(2, 0.1, Z_GARTEN - 16)]; const c = new THREE.CatmullRomCurve3(pts); return { p: c.getPointAt(u), d: c.getTangentAt(u) }; };
sh(E[33] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(8, 0, Z_GARTEN) }); const u = Math.min(1, Math.max(0, (t - Z[33]) / (E[33] - Z[33] - 0.3))); const { p, d } = SPRUNG(u); schl(p, Math.atan2(d.x, d.z), t, true, u > 0.4 && u < 0.7 ? "angst" : "schreien");
  const tm = Z[33] + 0.62 * (E[33] - Z[33] - 0.3); schneemannSetzen(VP(16, 0.04, Z_GARTEN - 3), Math.max(0, Math.min(1, (t - tm) / 1.2)));
  busSetzen(VP(lerp(3, -14, ease((t - Z[33]) / 3)), 0.06, Z_GARTEN - 26), Math.PI + ease((t - Z[33]) / 3) * 0.8);
  kamera.fahrt(q, VP(-4, 7, Z_GARTEN + 16), VP(-4, 8, Z_GARTEN - 6), VP(12, 1.6, Z_GARTEN + 2), VP(6, 1.6, Z_GARTEN - 12), 54); });
// 34 Die Karotte vom Schneemann steckt in Papas Schal (nah, Papa schaut runter)
const KAROTTE = new THREE.Mesh(new THREE.ConeGeometry(0.12, 0.7, 10), phys("#ff7a1a", 0.5)); KAROTTE.visible = false; Wt.scene.add(KAROTTE);
sh(E[34] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, Z_GARTEN - 24) }); const z = Z_GARTEN - 20 - (t - Z[34]) * 8; schl(VP(-1, 0.1, z), Math.PI, t, true, "lachen"); stell(papa, papa.position, Math.PI, { sitz: 1, ges: "staunen", kopfNeig: 0.45, armL: 1.6, armR: 1.6 });
  papa.updateMatrixWorld(true); KAROTTE.visible = true; KAROTTE.position.copy(papa.localToWorld(V(0.2, 3.3, 1.0))); KAROTTE.rotation.set(Math.PI / 2 + 0.3, Math.PI, 0.4); nahK(q, papa, 6.0, 1.2, -0.6, 40); });
// 35 Unten am Berg holen wir ihn ein: Schlitten vor den Bus, Bus bremst, rutscht, dreht sich
sh(E[35] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, Z_WEHE + 20) }); const u = (t - Z[35]) / (E[35] - Z[35]); const tb = wz("bremst", 35); const zb = Z_WEHE + 40 - u * 28;
  const dreh = ease(Math.max(0, (t - tb) / 2.4)); busSetzen(VP(lerp(-2, 0, dreh), 0.06, zb), Math.PI + dreh * 0.9); schl(VP(lerp(4, 1, ease(u)), 0.1, zb - 12 - u * 4 + (t > tb ? 0 : 6 * (1 - u))), Math.PI + 0.3 * Math.sin(u * 3), t, true, "schreien");
  for (let i = 0; i < 3; i++) Al.rauch(t, t > tb, { x: BUS.position.x + (i - 1) * 2, y: 0.4, z: BUS.position.z + 6, t0: tb, staerke: 0.5 });
  kamera.fahrt(q, VP(16, 6, Z_WEHE + 30), VP(15, 6.5, Z_WEHE + 22), VP(0, 2.5, Z_WEHE + 20), VP(0, 2.5, Z_WEHE + 12), 54); });
// 36 … und bleibt mit der Nase in der riesigen Schneewehe stecken
sh(E[36] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, Z_WEHE) }); WEHE.visible = true; WEHE.position.copy(VP(0, -0.6, Z_WEHE)); const a = ease((t - Z[36]) / 1.4); busSetzen(VP(-1 + a, 0.06 + 0.4 * a, Z_WEHE + lerp(18, 10.5, a)), Math.PI + 0.9 - a * 0.7, -0.08 * a);
  SCHNEEW(t, Z[36] + 1.2, VP(0, 2, Z_WEHE + 6)); schl(VP(6, 0.1, Z_WEHE + 16), Math.PI - 0.6, t, true, "staunen");
  kamera.fahrt(q, VP(14, 4, Z_WEHE + 24), VP(13, 4.4, Z_WEHE + 22), VP(0, 3, Z_WEHE + 10), VP(0, 3, Z_WEHE + 10), 50); });
// Schneewolke beim Aufprall
const SW = (() => { const N = 160, r = zuf(31), pos = new Float32Array(N * 3), dir = []; for (let i = 0; i < N; i++) dir.push([r() * 2 - 1, r() * 1.4, r() * 2 - 1, 0.5 + r()]);
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); const p = new THREE.Points(g, new THREE.PointsMaterial({ color: "#ffffff", size: 0.5, transparent: true, opacity: 0.9, depthWrite: false })); p.frustumCulled = false; p.visible = false; Wt.scene.add(p); p.userData = { pos, dir, g }; return p; })();
const SCHNEEW = (t, t0, mitte) => { const a = t - t0; if (a < 0 || a > 2.5) { SW.visible = false; return; } SW.visible = true; SW.material.opacity = 0.9 * (1 - a / 2.5); const { pos, dir, g } = SW.userData;
  dir.forEach((d, i) => { pos[i * 3] = mitte.x + d[0] * a * 4 * d[3]; pos[i * 3 + 1] = Math.max(0.2, mitte.y + d[1] * a * 4 - 2.5 * a * a); pos[i * 3 + 2] = mitte.z + d[2] * a * 4 * d[3]; }); g.attributes.position.needsUpdate = true; };
// 37 Wir haben gejubelt – bis ich durchs Fenster geschaut habe
const busStecken = () => { WEHE.visible = true; WEHE.position.copy(VP(0, -0.6, Z_WEHE)); busSetzen(VP(0, 0.46, Z_WEHE + 10.5), Math.PI + 0.2, -0.08); };
sh(E[37] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, Z_WEHE + 10) }); busStecken(); const tb = wz("Bis", 37); SCHLITTEN.visible = true; SCHLITTEN.position.copy(VP(6, 0.1, Z_WEHE + 18)); SCHLITTEN.rotation.set(0, Math.PI - 0.6, 0);
  BUS.updateMatrixWorld(true); const seite = BUS.localToWorld(V(3.6, 0, 1)); seite.y = 0.06;
  if (t < tb) { stell(papa, VP(5, 0.06, Z_WEHE + 15), -2.2, { ges: "lachen", armL: 2.8, armR: 2.8, huepf: 0.4 * Math.max(0, Math.sin(t * 8)) }); stell(ich, VP(3, 0.06, Z_WEHE + 16), -2.4, { ges: "lachen", armL: 2.8, armR: 2.8, huepf: 0.4 * Math.max(0, Math.sin(t * 8 + 1)) }); }
  else { stell(papa, VP(5, 0.06, Z_WEHE + 15), -2.2, { ges: "froh", armL: 0.4 }); stell(ich, seite, richt(seite, BUS.position), { ges: "staunen", neig: 0.1, armL: 1.6, armR: 1.6 }); }
  kamera.fahrt(q, VP(12, 3.6, Z_WEHE + 26), VP(11, 3.8, Z_WEHE + 24), VP(3, 2.6, Z_WEHE + 14), VP(3, 2.8, Z_WEHE + 13), 46); });
// 38 Der Bus war leer – nur ein Zettel am Lenkrad (ich halte ihn hoch)
sh(E[38] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, Z_WEHE + 10) }); busStecken(); BUS.updateMatrixWorld(true); const seite = BUS.localToWorld(V(3.6, 0, 1)); seite.y = 0.06; stell(ich, seite, richt(seite, BUS.position) + Math.PI, { ges: t > wz("Zettel", 38) ? "angst" : "staunen", armR: t > wz("Zettel", 38) ? 2.4 : 0.4, armRz: 0.2 });
  if (t > wz("Zettel", 38)) { ZT.visible = true; ZT.position.copy(Fg.handPos(ich, true)).add(V(0, 0.6, 0)); ZT.rotation.set(0, ich.rotation.y, 0); }
  nahK(q, ich, 5.4, -0.8, -0.2, 42); });
// 39 „Danke fürs Ablenken. Gruß, K.“ (Zettel groß)
sh(E[39] + 0.3, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, Z_WEHE + 10) }); busStecken(); BUS.updateMatrixWorld(true); const seite = BUS.localToWorld(V(3.6, 0, 1)); seite.y = 0.06; stell(ich, seite, richt(seite, BUS.position) + Math.PI, { ges: "angst", armR: 2.4, armRz: 0.2 });
  ZT.visible = true; ZT.position.copy(Fg.handPos(ich, true)).add(V(0, 0.6, 0)); ZT.rotation.set(0, ich.rotation.y, 0); ich.updateMatrixWorld(true); const z = ZT.position.clone(), r = V(Math.sin(ich.rotation.y), 0, Math.cos(ich.rotation.y));
  kamera.fahrt(q, z.clone().addScaledVector(r, 2.6).add(V(0, 0.15, 0)), z.clone().addScaledVector(r, 2.2).add(V(0, 0.15, 0)), z, z, 40); });
// 40 Währenddessen schleichen ihre Leute in alle Häuser: Kellerfenster, Katzenklappe, Kamin
sh(E[40] + 0.1, (t, q) => { const g1 = wz("Kellerfenster", 40) - 0.3, g2 = wz("Katzenklappen", 40) - 0.2, g3 = wz("Kamine", 40) - 0.2; const k = teil(t, [g1, g2, g3]); nachtAussen(t, { flocken: hausP(HAUS_YIL, 0) });
  const h = k === 3 ? HAUS_SOM : k === 2 ? HAUS_BEN : HAUS_YIL; const hp = hausP(h, 0); const sx = h.x < 0 ? 1 : -1; const front = V(hp.x + sx * h.ti / 2, 0, hp.z);
  if (k === 0) { for (let i = 0; i < 4; i++) geh(SCHL[i], VP(3 + i * 1.6, 0.06, HZ - 10 - i * 4), VP(sx > 0 ? -12 : 12, 0.04, HZ - 20 - i * 10), t, Z[40], g1, { ges: "froh", neig: 0.25, armL: 0.6 }, true); kamera.fahrt(q, VP(0, 9, HZ + 10), VP(0, 10, HZ + 4), VP(0, 1, HZ - 14), VP(0, 1, HZ - 22), 54); return; }
  if (k === 1) { cut(t, g1); const p = front.clone().add(V(sx * 0.6, 0.04, 2.5)); stell(SCHL[1], p.clone().add(V(sx * lerp(1.6, 0.2, ease((t - g1) / 1.4)), 0.3, 0)), sx > 0 ? -Math.PI / 2 : Math.PI / 2, { liegen: 0.85, ges: "angst", armL: 2.8, armR: 2.8, lauf: 1, phase: t * 8 }); zipfel(SCHL[1], true);
    kamera.fahrt(q, p.clone().add(V(sx * 6, 2.4, 3.5)), p.clone().add(V(sx * 5.5, 2.2, 3)), p.clone().add(V(0, 0.8, 0)), p.clone().add(V(0, 0.8, 0)), 44); return; }
  if (k === 2) { cut(t, g2); const p = front.clone().add(V(sx * 0.3, 0.04, -2.6)); stell(SCHL[5], p.clone().add(V(sx * lerp(2.2, 0.6, ease((t - g2) / 1.2)), 0.1, 0)), sx > 0 ? -Math.PI / 2 : Math.PI / 2, { liegen: 0.9, ges: "froh", armL: 2.8, armR: 2.8 }); zipfel(SCHL[5], true);
    const klappe = box(0.1, 0.8, 0.9, std({ color: "#5a3a2a" })); kamera.fahrt(q, p.clone().add(V(sx * 5, 1.8, -3)), p.clone().add(V(sx * 4.6, 1.6, -2.6)), p.clone().add(V(0, 0.6, 0)), p.clone().add(V(0, 0.6, 0)), 44); return; }
  cut(t, g3); const kp = V(hp.x - sx * h.ti * 0.15, h.H + h.br * 0.25 + 1.3, hp.z - h.br * 0.25); const ab = ease((t - g3) / 1.6); stell(SCHL[4], kp.clone().add(V(0, 1.0 - 4 * ab, 0)), 0, { ges: "froh", armL: 3.0, armR: 3.0, armLz: 0.1, armRz: -0.1 }); zipfel(SCHL[4], true);
  kamera.fahrt(q, kp.clone().add(V(sx * 8, 3, 9)), kp.clone().add(V(sx * 7, 2.6, 8)), kp.clone().add(V(0, 0.5, 0)), kp.clone().add(V(0, -0.5, 0)), 46); });
// 41 In allen vierzig Häusern lag ein Fremder im Bett: Straße von oben, Schilder an jeder Tür
sh(E[41] + 0.1, (t, q) => { nachtAussen(t, { schilder: true, flocken: VP(0, 0, HZ) }); uhr(B.T({ de: "40 / 40 HÄUSER BESETZT", en: "40 / 40 HOUSES TAKEN" }), "rot");
  kamera.fahrt(q, VP(0, 40, HZ + 60), VP(0, 34, HZ + 30), VP(0, 0, HZ - 10), VP(0, 0, HZ - 30), 56); });
// 42 Papas Handy vibriert: Nachricht von Opa, gestern 15:02
sh(E[42] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, Z_WEHE + 10) }); busStecken(); stell(papa, VP(4, 0.06, Z_WEHE + 18), 0.6, { ges: t > wz("Opa", 42) ? "staunen" : "ernst", armR: 2.2, armRz: 0.4, kopfNeig: 0.3 }); telHand(papa); TEL.rotation.z = t < wz("Nachricht", 42) ? 0.06 * Math.sin(t * 60) : 0;
  telText(t > wz("Opa", 42) ? ["OPA", B.T({ de: "gestern 15:02", en: "yesterday 3:02 pm" })] : [B.T({ de: "1 NACHRICHT", en: "1 MESSAGE" })]); stell(ich, VP(2.6, 0.06, Z_WEHE + 18.5), 1.0, { ges: "staunen", armL: 0.4 });
  nahK(q, papa, 4.6, -1.0, -0.4, 40); });
// 43 Nur ein Wort: Pssst. (Handybildschirm groß)
sh(E[43] + 0.4, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, Z_WEHE + 10) }); stell(papa, VP(4, 0.06, Z_WEHE + 18), 0.6, { ges: "staunen", armR: 2.2, armRz: 0.4, kopfNeig: 0.3 }); telHand(papa); telText(["OPA:", "", "PSSST.", "🤫"]);
  const z = TEL.position.clone(); const r = V(Math.sin(papa.rotation.y), 0.35, Math.cos(papa.rotation.y)).normalize(); kamera.fahrt(q, z.clone().addScaledVector(r, 2.2), z.clone().addScaledVector(r, 1.7), z, z, 38); });
// ===== 22:00 =====
// 44 Papa ruft die Nachbarn an, einen nach dem anderen (läuft vor dem Haus auf und ab), Zahl der Anrufe
sh(E[44] + 0.1, (t, q) => { nachtAussen(t, { schilder: true }); const a = (t - Z[44]) * 0.35; stell(papa, VOR(6 + Math.sin(a) * 2.5, 0.3, -2 + Math.cos(a * 1.3) * 3), Math.cos(a) > 0 ? 0.4 : Math.PI - 0.4, { ges: "reden", lauf: 1, phase: t * 5, armR: 2.7, armRz: 0.4 }); telHand(papa); telText([["YILMAZ", "BEN", "SOMMER", "PFEIFFER", "MÜLLER"][Math.floor(Math.max(0, t - Z[44]) / 1.2) % 5], "", B.T({ de: "Anruf …", en: "Calling …" })]);
  stell(mama, VOR(4, 0.12, 2), -Math.PI / 2, { ges: "ernst", armL: 0.4 }); stell(ich, VOR(3.4, 0.12, -0.6), -Math.PI / 2 + 0.6, { ges: "ernst", armL: 0.4 }); uhr(B.T({ de: "22:00 – NOCH 10 STUNDEN", en: "10 PM – 10 HOURS LEFT" }));
  kamera.fahrt(q, VOR(14, 4.2, 6), VOR(13, 4.4, 4), VOR(5, 3.0, -1), VOR(5, 3.0, -1), 48); });
// 45 Familie Yilmaz (Auto), Ben und Eltern, Frau Sommer im Taxi mit Lockenwicklern
sh(E[45] + 0.1, (t, q) => { nachtAussen(t, { schilder: true }); const g1 = wz("Ben", 45) - 0.2, g2 = wz("Frau", 45) - 0.2; const k = teil(t, [g1, g2]);
  if (k === 0) { const a = ease((t - Z[45]) / 2.2); AUTO.visible = true; AUTO.scale.setScalar(1.3); AUTO.position.copy(VP(3, 0.06, lerp(HZ - 40, HZ - 6, a))); AUTO.rotation.y = 0; const ta = Z[45] + 2.2;
    yil.forEach((f, i) => { if (t > ta) geh(f, VP(5.2, 0.06, HZ - 6 + i * 1.6 - 2), hausP(HAUS_YIL, 0.3).add(V(-HAUS_YIL.ti / 2 - 3, 0, i * 1.4 - 1.4)), t, ta, ta + 3, { ges: "ernst" }); else f.visible = false; });
    kamera.fahrt(q, VP(0.5, 6.0, HZ + 22), VP(0.5, 6.0, HZ + 18), VP(3, 2.4, HZ - 8), VP(6, 2.6, HZ - 4), 48); return; }
  if (k === 1) { cut(t, g1); const hb = hausP(HAUS_BEN, 0); [ben, NB[0], NB[1]].forEach((f, i) => geh(f, VW(-3, 0.06, hb.z + 10 + i * 1.6), V(hb.x + HAUS_BEN.ti / 2 + 3, 0.3, hb.z + i * 1.4), t, g1, g1 + 2.6, { ges: "ernst", armR: i === 0 ? 1.0 : 0.4 }, i === 0));
    kamera.fahrt(q, VW(5, 4.4, hb.z - 9), VW(5, 4.4, hb.z - 7), VW(-6, 2.4, hb.z + 4), VW(-6, 2.6, hb.z + 2), 48); return; }
  cut(t, g2); const hs = hausP(HAUS_SOM, 0); AUTO.visible = true; AUTO.scale.setScalar(1.3); AUTO.position.copy(VW(3, 0.06, hs.z + 4)); AUTO.rotation.y = Math.PI; const tt = V(hs.x + HAUS_SOM.ti / 2 + 4, 0.3, hs.z);
  geh(sommer, VW(5.4, 0.06, hs.z + 3), tt, t, g2 + 0.4, E[45], { ges: "ernst", armR: 1.2 }); kamera.fahrt(q, VW(10.5, 4.0, hs.z - 6), VW(10.2, 4.0, hs.z - 5), VW(4, 3.2, hs.z + 2), VW(2, 3.2, hs.z + 1), 42); });
// 46 Um elf: 40 Familien im Schnee vor ihren Häusern, keiner kommt rein (Menge auf der Straße, Koffer)
sh(E[46] + 0.1, (t, q) => { nachtAussen(t, { schilder: true, flocken: VP(0, 0, HZ - 10) }); dmenge(t, { strasse: true, modus: "stehen", blick: { x: VP(-23, 0, 0).x, z: VP(0, 0, HZ).z } }); uhr("23:00");
  kamera.fahrt(q, VP(14, 12, HZ + 40), VP(12, 14, HZ + 22), VP(-2, 2, HZ - 6), VP(-4, 2, HZ - 20), 54); });
// 47 Hinter jedem Fenster schnarcht ein Fremder; vor jeder Tür ein Schild „Bitte nicht stören“
sh(E[47] + 0.1, (t, q) => { nachtAussen(t, { schilder: true, flocken: hausP(HAUS_YIL, 0) }); const tc = wz("Und", 47) - 0.1; const hp = hausP(HAUS_YIL, 0); const front = V(hp.x - HAUS_YIL.ti / 2, 0, hp.z);
  if (t < tc) { [0, 1, 2].forEach(i => ZZ(front.clone().add(V(-0.4, 2.6 + (i % 2) * 4.2, (i - 1) * HAUS_YIL.br / 3)), t, i)); kamera.fahrt(q, front.clone().add(V(-12, 4, 6)), front.clone().add(V(-11, 4.4, 4)), front.clone().add(V(0, 4, 0)), front.clone().add(V(0, 4, 0)), 50); return; }
  cut(t, tc); kamera.fahrt(q, front.clone().add(V(-4, 4.4, 1.8)), front.clone().add(V(-3.4, 4.5, 1.4)), front.clone().add(V(0, 4.6, 0)), front.clone().add(V(0, 4.6, 0)), 40); });
// 48 Da hatte ich eine Idee (ich in der Menge, Gesicht)
sh(E[48] + 0.1, (t, q) => { nachtAussen(t, { schilder: true }); dmenge(t, { strasse: true, modus: "stehen", ohne: (p) => p.x > VOR(0, 0, 0).x - 1 && Math.abs(p.z - VOR(0, 0, 0).z) < 14 && p.x < VP(-4, 0, 0).x }); familie(t, { ges: "traurig", koffer: true });
  stell(ich, VOR(11.5, 0.3, 0.8), Math.PI / 2 + 0.2, { ges: t > wz("Idee", 48) ? "idee" : "ernst", armR: t > wz("Idee", 48) ? 2.8 : 0.3, armRz: -0.1, huepf: t > wz("Idee", 48) ? 0.15 : 0 }); nahK(q, ich, 5.2, 0.8, -0.3, 42); });
// 49 Was holt jeden aus dem Bett? Ein Wecker. (ich halte einen Wecker hoch)
sh(E[49] + 0.1, (t, q) => { nachtAussen(t, { schilder: true }); familie(t, { ges: "staunen", koffer: true }); const tw = wz("Wecker", 49) - 0.3; stell(ich, VOR(11.5, 0.3, 0.8), Math.PI / 2 + 0.2, { ges: t > tw ? "lachen" : "reden", armR: t > tw ? 2.9 : 0.6, armRz: -0.1 });
  if (t > tw) weckerHand(WK[0], ich, true, 0.15, t); nahK(q, ich, 6.0, -0.6, 0.2, 42); });
// 50 Alle Wecker der Stadt: Leute bringen Wecker, der Berg wächst (Küchen, Kinderzimmer, Uhrenladen)
sh(E[50] + 0.1, (t, q) => { nachtAussen(t, { schilder: true }); const mitte = VP(2, 0.06, HZ - 8); const n = Math.round(B.zaehlen(t, Z[50], E[50], 5, 60)); WBERG.setzen(mitte, n);
  [NB[0], NB[1], NB[3], NB[4], NB[5], NB[7], ben].forEach((f, i) => { const a = ((t - Z[50]) * 0.25 + i / 7) % 1; const w = i * 0.9; const aus = V(mitte.x + Math.cos(w) * 16, 0.06, mitte.z + Math.sin(w) * 16), ein = V(mitte.x + Math.cos(w) * 5, 0.06, mitte.z + Math.sin(w) * 5);
    const hin = a < 0.5; geh(f, hin ? aus : ein, hin ? ein : aus, a < 0.5 ? a : a - 0.5, 0, 0.5, { ges: "froh", armR: hin ? 1.6 : 0.3 }, i % 2 === 0); if (hin && i < 5) weckerHand(WK[i + 1], f, true); });
  uhr(B.T({ de: n + " WECKER", en: n + " ALARM CLOCKS" }), "gruen"); kamera.fahrt(q, VP(-6, 8, HZ + 8), VP(-5.6, 8.4, HZ + 5), VP(2, 1.4, HZ - 8), VP(2, 1.4, HZ - 8), 50); });
// 51 Herr Pfeiffer mit sieben Kuckucksuhren unter dem Arm
sh(E[51] + 0.1, (t, q) => { nachtAussen(t, { schilder: true }); const p0 = VP(-4, 0.06, HZ + 14), p1 = VP(0, 0.06, HZ - 2); geh(pfeiffer, p0, p1, t, Z[51], E[51] + 1, { ges: "froh", armL: 1.0, armR: 1.0, armLz: 0.6, armRz: -0.6 });
  pfeiffer.updateMatrixWorld(true); KUCKUCK.forEach((k, i) => { k.visible = true; const s = i < 4 ? -1 : 1, j = i < 4 ? i : i - 4; k.position.copy(pfeiffer.localToWorld(V(s * 1.6, 2.4 + j * 1.05 + 0.1 * Math.sin(t * 6 + i), 0.3))); k.rotation.set(0, pfeiffer.rotation.y + s * 0.3, 0.05 * Math.sin(t * 5 + i)); });
  WBERG.setzen(VP(2, 0.06, HZ - 8), 60); kamera.fahrt(q, VP(4, 3.8, HZ - 6), VP(3.6, 3.8, HZ - 5), VP(-2, 3.4, HZ + 6), VP(-0.4, 3.4, HZ + 1), 46); });
// 52 Fünfzig, hundert, zweihundert … um halb drei vierhundert Wecker (Berg, Zähler)
sh(E[52] + 0.1, (t, q) => { nachtAussen(t, { schilder: true }); const st = [[Z[52], 50], [wz("Hundert", 52), 100], [wz("Zweihundert", 52), 200], [wz("vierhundert", 52), 400]]; let n = 50; for (const [tt, v] of st) if (t > tt - 0.1) n = v;
  WBERG.setzen(VP(2, 0.06, HZ - 8), n); uhr(B.T({ de: n + " WECKER", en: n + " ALARM CLOCKS" }), "gruen"); stell(ich, VP(7, 0.06, HZ - 8), -Math.PI / 2, { ges: "lachen", armR: 2.8, armL: 2.8, huepf: n === 400 ? 0.3 * Math.max(0, Math.sin(t * 8)) : 0 });
  kamera.fahrt(q, VP(10, 5, HZ + 2), VP(12, 8, HZ - 2), VP(2, 2, HZ - 8), VP(2, 2, HZ - 8), 48); });
// ===== Dächer =====
const LEITERN = HAEUSER.filter(h => Math.abs(h.z - HZ) < 60).map(h => { const l = O.leiter({ hoehe: h.H + 1.4, schief: 0.05 }); const sx = h.x < 0 ? 1 : -1; l.position.copy(hausP(h, 0.04)).add(V(sx * (h.ti / 2 + 1.2), 0, h.br / 2 - 1.5)); l.rotation.set(sx * -0.18, sx > 0 ? Math.PI / 2 : -Math.PI / 2, 0, "YXZ"); l.visible = false; Wt.scene.add(l); return l; });
const leitern = (an) => LEITERN.forEach(l => l.visible = an);
// 53 Leitern an jedes Haus, um halb vier 400 Menschen im Schlafanzug auf den Dächern
sh(E[53] + 0.1, (t, q) => { nachtAussen(t, { schilder: true, flocken: VP(0, 0, HZ) }); leitern(true); const tc = wz("Und", 53) - 0.1;
  if (t < tc) { [NB[0], NB[3], NB[5]].forEach((f, i) => { const l = LEITERN[i * 2 + 1]; const k = Math.min(1, Math.max(0, (t - Z[53] - i * 0.5) / 3)); stell(f, l.position.clone().add(V(0, k * 5, 0)), l.rotation.y + Math.PI, { ges: "ernst", armL: 2.8 + 0.3 * Math.sin(t * 6 + i), armR: 2.8 - 0.3 * Math.sin(t * 6 + i), lauf: 0.6, phase: t * 6 }); });
    dmenge(t, { strasse: true, modus: "stehen" }); kamera.fahrt(q, VP(8, 5, HZ + 30), VP(8, 7, HZ + 18), VP(-14, 5, HZ + 10), VP(-14, 6, HZ), 52); return; }
  cut(t, tc); uhr("3:30"); dmenge(t, { dach: true, modus: "stehen", wecker: true }); kamera.fahrt(q, VP(0, 24, HZ + 50), VP(0, 28, HZ + 34), VP(-10, 10, HZ), VP(-10, 10, HZ - 10), 56); });
// 54 Jeder mit einem Wecker, jeder an einem Kamin, alle auf vier Uhr (Nachbarn nah auf dem Dach)
sh(E[54] + 0.1, (t, q) => { nachtAussen(t, { schilder: true, flocken: hausP(HAUS_YIL, 0) }); dmenge(t, { dach: true, modus: "hoch", wecker: true }); const hp = hausP(HAUS_YIL, 0); const y = HAUS_YIL.H + HAUS_YIL.br * 0.36;
  kamera.fahrt(q, V(hp.x + 15, y + 4.5, hp.z + 9), V(hp.x + 13.5, y + 4.8, hp.z + 6), V(hp.x - 2, y + 2.6, hp.z), V(hp.x - 2, y + 2.8, hp.z), 48); });
// 55 Ich auf unserem Dach, unter mir schläft Krall, noch 30 Sekunden
const DACH_I = () => VP(-23 + 1.6, DACH_Y - 0.05, HZ);
sh(E[55] + 0.1, (t, q) => { const tc = wz("Unter", 55) - 0.1, tc2 = wz("Noch", 55) - 0.1; const k = teil(t, [tc, tc2]);
  if (k === 1) { cut(t, tc); innen(SZ, 7, "#ffc8a0", 6); maske(true); schlaeft(krall, ...BETT_SZ(-1), t); ZZ(Fg.kopfPos(krall).add(V(0.4, 1, 0)), t); kamera.fahrt(q, SZ.pos(-1.2, 6.2, 0.6), SZ.pos(-1.2, 6.0, 0.0), SZ.pos(-1.2, 2.2, -3.4), SZ.pos(-1.2, 2.2, -3.4), 46); return; }
  nachtAussen(t, { schilder: true, flocken: DACH_I() }); dmenge(t, { dach: true, modus: "hoch", wecker: true, ohne: (p) => Math.abs(p.z - HZ - VG.position.z) < 2 && p.x < VP(-12, 0, 0).x });
  stell(ich, DACH_I(), Math.PI / 2, { ges: "ernst", armR: 2.6, armRz: -0.1 }); weckerHand(WK[0], ich, true); if (k === 2) { cut(t, tc2); uhr("3:59:" + String(Math.max(30, Math.min(59, 30 + Math.floor(t - tc2)))).padStart(2, "0"), "rot"); }
  nahK(q, ich, 6.0, k === 2 ? -1.6 : 1.2, -0.2, 44); });
// ===== 4:00 =====
// 56 Vier Uhr: 400 Wecker klingeln gleichzeitig (Dächer, Wecker zittern)
sh(E[56] + 0.1, (t, q) => { nachtAussen(t, { schilder: true, flocken: VP(0, 0, HZ) }); leitern(true); dmenge(t, { dach: true, modus: "hoch", wecker: true }); uhr("4:00", "rot"); const tc = wz("Die", 56) - 0.1;
  if (t < tc) { const hp = hausP(HAUS_YIL, 0); const y = HAUS_YIL.H + HAUS_YIL.br * 0.36; kamera.fahrt(q, V(hp.x + 11, y + 4.0, hp.z + 6), V(hp.x + 10.4, y + 4.0, hp.z + 5.4), V(hp.x - 1, y + 3.4, hp.z), V(hp.x - 1, y + 3.4, hp.z), 44); return; }
  cut(t, tc); kamera.fahrt(q, VP(0, 30, HZ + 40), VP(0, 36, HZ + 30), VP(-6, 6, HZ - 10), VP(-6, 6, HZ - 14), 58); });
// Wecker der Menge zittern: Instanz-Matrix leicht drehen → über modus "hoch" und Sinus; zusätzlich Schüttel-Unruhe im Bild durch Figuren (kein Kamera-Wackeln)
// 57 Die Schläfer fliegen aus den Betten (mein Zimmer, Sofa)
sh(E[57] + 0.1, (t, q) => { const tc = M(57, 0.5); if (t < tc) { zimmerNacht(); Rq.ZIMMER.licht.intensity = 7; const a = ease((t - Z[57]) / 0.45); zipfel(SCHL[0], true); const [k, d] = BETT_KZ();
    if (a < 1) liegt(SCHL[0], k.clone().add(V(0, a * 1.6, 0)), d, t, { ges: "schreien", armL: 2.8 * a, armR: 2.8 * a }); else stell(SCHL[0], ZI(-0.2, 0, 1.6), ZROT + Math.PI / 2, { ges: "schreien", armL: 2.8, armR: 2.8, huepf: 0.6 });
    kamera.fahrt(q, ZI(3.0, 4.6, -3.2), ZI(2.8, 4.6, -2.8), ZI(-1.2, 3.0, 2.0), ZI(-1.2, 3.4, 2.0), 46); return; }
  cut(t, tc); stube(14); const a = ease((t - tc) / 0.5); [2, 3].forEach((i, k) => { zipfel(SCHL[i], true); stell(SCHL[i], SOFA_S(k).add(V(0, a * 0.8, a * 2.4)), 0, { sitz: 1 - a, ges: "schreien", armL: 2.8 * a, armR: 2.8 * a, huepf: a * 0.4 }); });
  kamera.fahrt(q, STP(0, 4.0, 4.4), STP(0, 4.0, 4.0), STP(0, 3.0, -2.6), STP(0, 3.2, -2.6), 48); });
// 58 Einer springt in Unterhose aus dem Fenster in den Schnee; zwei rennen gegeneinander; die Badewannen-Oma rennt mit Wärmflasche
const UNTERHOSE = Fg.figur({ haut: "#f2d0b0", hemd: "#f2d0b0", hose: "#3a8ae8", haare: "#5a3a1a", frisur: "kurz", skala: 1.06, schuhe: "#f2d0b0", ...S, muster: { hose: "punkte" } }); ALLE.push(UNTERHOSE);
sh(E[58] + 0.1, (t, q) => { nachtAussen(t, { schilder: true, flocken: hausP(HAUS_YIL, 0) }); dmenge(t, { dach: true, modus: "jubel", wecker: true }); const g1 = wz("Zwei", 58) - 0.2, g2 = wz("Oma", 58) - 0.4; const k = teil(t, [g1, g2]);
  const hp = hausP(HAUS_YIL, 0), fr = V(hp.x - HAUS_YIL.ti / 2, 0, hp.z);
  if (k === 0) { const a = Math.max(0, t - Z[58] - 0.6); const p = fr.clone().add(V(-0.6 - a * 3.2, Math.max(0.05, 6.4 + 3 * a - 6 * a * a), HAUS_YIL.br / 3)); stell(UNTERHOSE, p, -Math.PI / 2, { ges: "schreien", armL: 2.9, armR: 2.9, armLz: 0.6, armRz: -0.6, renn: p.y < 0.1 ? 1 : 0, phase: t * 9 });
    if (p.y < 0.1) SCHNEEW(t, Z[58] + 0.6 + 1.47, p.clone().add(V(0, 0.4, 0))); kamera.fahrt(q, fr.clone().add(V(-12, 3.4, -6)), fr.clone().add(V(-11, 3.4, -5)), fr.clone().add(V(-2, 3.4, 3)), fr.clone().add(V(-4, 2.0, 3)), 48); return; }
  if (k === 1) { cut(t, g1); const a = Math.min(1, (t - g1) / 1.0); const m = VP(-2, 0.06, HZ - 30); stell(SCHL[1], m.clone().add(V(0, 0, lerp(-6, -0.9, a))), 0, { renn: a < 1 ? 1 : 0, phase: t * 9, ges: a < 1 ? "schreien" : "staunen", liegen: a >= 1 ? 0.3 : 0 }); stell(SCHL[2], m.clone().add(V(0, 0, lerp(6, 0.9, a))), Math.PI, { renn: a < 1 ? 1 : 0, phase: t * 9 + 1, ges: a < 1 ? "schreien" : "staunen", liegen: a >= 1 ? 0.3 : 0 });
    zipfel(SCHL[1], true); zipfel(SCHL[2], true); kamera.fahrt(q, m.clone().add(V(7, 2.6, 0)), m.clone().add(V(6.4, 2.6, 0)), m.clone().add(V(0, 2.0, 0)), m.clone().add(V(0, 2.0, 0)), 44); return; }
  cut(t, g2); const z = HZ - 10 - (t - g2) * 7; stell(SCHL[7], VP(-1, 0.06, z), Math.PI, { renn: 1, phase: t * 9, ges: "schreien", armR: 2.2, armL: 1.0 }); zipfel(SCHL[7], true); FLASCHE.visible = true; FLASCHE.position.copy(Fg.handPos(SCHL[7], true)).add(V(0, 0.3, 0));
  kamera.fahrt(q, VP(-1, 3.2, z - 9), VP(-1, 3.2, z - 9), VP(-1, 2.6, z), VP(-1, 2.6, z), 44); });
// 59 Und wir rennen rein: jede Familie in ihr eigenes Haus
sh(E[59] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, HZ) }); dmenge(t, { strasse: true, modus: "jubel", ohne: (p) => Math.abs(p.z - VOR(0, 0, 0).z) < 10 }); const a = (t - Z[59]) / (E[59] - Z[59]);
  [ben, NB[0], NB[1], ...yil].forEach((f, i) => { const h = i < 3 ? HAUS_BEN : HAUS_YIL; const hp = hausP(h, 0.3); const sx = h.x < 0 ? 1 : -1; const tuerP = hp.clone().add(V(sx * (h.ti / 2 + 0.6), 0, 0)); geh(f, tuerP.clone().add(V(sx * 9, -0.24, (i % 3 - 1) * 1.6)), tuerP, t, Z[59] + i * 0.25, Z[59] + 2.6 + i * 0.25, { ges: "lachen" }, true); if (t > Z[59] + 2.6 + i * 0.25) f.visible = false; });
  kamera.fahrt(q, VP(0, 9, HZ + 40), VP(0, 10, HZ + 30), VP(0, 2, HZ + 14), VP(0, 2, HZ + 8), 54); });
// 60 Bei den Yilmaz wieder ihr Haus, bei Ben wieder seins, Frau Sommer schläft schon auf der Treppe
sh(E[60] + 0.1, (t, q) => { const g1 = wz("Ben", 60) - 0.2, g2 = wz("Frau", 60) - 0.2; const k = teil(t, [g1, g2]);
  if (k < 2) { nachtAussen(t, { flocken: VP(0, 0, HZ) }); const h = k === 0 ? HAUS_YIL : HAUS_BEN; if (k) cut(t, g1); kz(hausP(h, h.H + 7), "✓", "#4ef07a", 1.6); kz(hausP(h, h.H + 3.8), k === 0 ? "YILMAZ" : "BEN", "#ffffff", 0.9); const hp = hausP(h, 0); const sx = h.x < 0 ? 1 : -1;
    kamera.fahrt(q, hp.clone().add(V(sx * 26, 8, 10)), hp.clone().add(V(sx * 24, 8.6, 8)), hp.clone().add(V(0, 6, 0)), hp.clone().add(V(0, 6.4, 0)), 48); return; }
  cut(t, g2); innen(FL, 12, "#ffd8b0", 9); stell(sommer, FL.pos(1.8, -0.4, 6.2), Math.PI, { liegen: 0.7, ges: "schlaf", atmen: 1, phase: t, armL: 2.6, armR: 0.4 }); ZZ(Fg.kopfPos(sommer).add(V(0, 1, 0)), t);
  kamera.fahrt(q, FL.pos(-0.4, 3.6, 2.4), FL.pos(-0.2, 3.4, 2.8), FL.pos(1.8, 0.8, 6.0), FL.pos(1.8, 0.8, 6.0), 46); });
// 61 39 Häuser zurück, 39 von 40 (Zähler, Häkchen über den Häusern)
sh(E[61] + 0.1, (t, q) => { nachtAussen(t, { flocken: VP(0, 0, HZ) }); const n = Math.round(B.zaehlen(t, Z[61], M(61, 0.6), 1, 39)); uhr(B.T({ de: n + " / 40 HÄUSER ZURÜCK", en: n + " / 40 HOUSES BACK" }), "gruen");
  HAEUSER.filter(h => h.h !== HAUS.g && Math.abs(h.z - HZ) < 70).forEach((h, i) => { if (i < n) kz(hausP(h, h.H + h.br * 0.36 + 3), "✓", "#4ef07a", 1.3); }); kz(hausP({ x: -23, z: HZ, H: HAUS.H, br: HAUS.breite }, HAUS.H + HAUS.breite * 0.36 + 3), "✗", ROT, 1.4);
  kamera.fahrt(q, VP(30, 44, HZ + 40), VP(26, 40, HZ + 20), VP(-4, 0, HZ - 6), VP(-6, 0, HZ - 6), 56); });
const ROT = "#ff4a4a";
// 62 Nur unser Haus nicht (Schild an unserer Tür, Familie davor)
sh(E[62] + 0.4, (t, q) => { nachtAussen(t); familie(t, { ges: "traurig", koffer: false }); SCHILD_UNS.visible = true; kamera.fahrt(q, VOR(21, 6.4, -7), VOR(20, 6.0, -6.2), VOR(0.3, 4, 0), VOR(0.3, 4.2, 0), 44); });
const SCHILD_UNS = (() => { const l = Al.leinwand(1.6, 0.8, { px: 256 }); l.position.copy(VOR(0.14, 4.6, 0)); l.rotation.y = Math.PI / 2; Wt.scene.add(l); Al.schreibe(l, ["BITTE NICHT", "STÖREN"], { bg: "#8a4ac8", fg: "#ffffff", font: "900 64px 'Inter Display', sans-serif" }); l.visible = false; return l; })();
// 63 Krall schläft einfach weiter – Ohrstöpsel, zwei in jedem Ohr (nah)
sh(E[63] + 0.1, (t, q) => { innen(SZ, 10, "#ffc8a0", 8); maske(true); STOEPSEL.visible = t > wz("Ohrstöpsel", 63) - 0.4; schlaeft(krall, ...BETT_SZ(-1), t); ZZ(Fg.kopfPos(krall).add(V(0.4, 1, 0)), t);
  krall.updateMatrixWorld(true); const k = Fg.kopfPos(krall); kamera.fahrt(q, k.clone().add(V(2.6, 2.0, 1.6)), k.clone().add(V(2.0, 1.6, 1.2)), k, k, 40); });
// 64 Bruno vor der Schlafzimmertür, hellwach, mit Topfdeckel
sh(E[64] + 0.1, (t, q) => { innen(FL, 12, "#ffd8b0", 9); stell(bruno, FL.pos(-2.2, 0, 1), Math.PI / 2, { ges: "ernst", armR: 1.6, armRz: 0.2, kopfDreh: 0.3 * lauf(t, 0, 0.5) }); DECKEL.visible = t > wz("Topfdeckel", 64) - 0.8; DECKEL.position.copy(Fg.handPos(bruno, true)).add(V(0, 0.5, 0.3)); DECKEL.rotation.set(Math.PI / 2, 0, 0);
  kamera.fahrt(q, FL.pos(2.4, 5.0, 8.6), FL.pos(2.2, 5.0, 8.2), FL.pos(-2.2, 3.8, 1), FL.pos(-2.2, 4.0, 1), 46); });
// 65 Frau Krall hatte ihm gesagt: Wer mich weckt, fliegt raus (Bruno nah, schluckt)
sh(E[65] + 0.1, (t, q) => { innen(FL, 12, "#ffd8b0", 9); stell(bruno, FL.pos(-2.2, 0, 1), Math.PI / 2 + 0.3, { ges: t > wz("fliegt", 65) ? "schwitzen" : "ernst", armR: 1.6, armRz: 0.2 }); DECKEL.visible = true; DECKEL.position.copy(Fg.handPos(bruno, true)).add(V(0, 0.5, 0.3)); DECKEL.rotation.set(Math.PI / 2, 0, 0);
  kamera.fahrt(q, FL.pos(2.4, 5.4, 6.8), FL.pos(2.2, 5.4, 6.4), FL.pos(-2.2, 5.0, 1.2), FL.pos(-2.2, 5.0, 1.2), 36); });
// 66 Papa versucht es trotzdem: Bruno hebt ihn hoch und stellt ihn zum Fenster raus, barfuß in den Vorgarten
sh(E[66] + 0.1, (t, q) => { const tc = wz("zum", 66) - 0.2; if (t < tc) { innen(FL, 12, "#ffd8b0", 9); const h = ease((t - wz("hochgehoben", 66) + 0.4) / 0.6); stell(bruno, FL.pos(-1.4, 0, 1), Math.PI / 2, { ges: "ernst", armL: 2.6 * h + 0.3, armR: 2.6 * h + 0.3 });
    stell(papa, FL.pos(lerp(1.6, 0.6, h), 1.8 * h, -0.2 + 0.4 * h), -Math.PI / 2, { ges: h > 0 ? "schreien" : "ernst", lauf: h > 0 ? 1 : 0.6, phase: t * (h > 0 ? 14 : 5), armL: h > 0 ? 2.2 : 0.6, armR: h > 0 ? 2.2 : 0.6 });
    kamera.fahrt(q, FL.pos(1.2, 4.6, -7.6), FL.pos(1.0, 4.4, -7.0), FL.pos(-0.4, 3.6, 0.6), FL.pos(-0.4, 4.0, 0.6), 50); return; }
  cut(t, tc); nachtAussen(t); const f = VOR(0.25, 0, -HAUS.breite / 3); const a = ease((t - tc) / 1.2); stell(papa, f.clone().add(V(lerp(0.8, 2.6, a), lerp(4.8, 0.04, a), 0)), Math.PI / 2, { ges: a > 0.95 ? "traurig" : "schreien", armL: 2.6, armR: 2.6 });
  kamera.fahrt(q, f.clone().add(V(10, 3.4, 5)), f.clone().add(V(9.4, 3.4, 4.6)), f.clone().add(V(1.6, 3.2, 0)), f.clone().add(V(2.4, 2.0, 0)), 46); });
// 67 Um sechs: Familie im Auto vor dem Haus, Heizung, Schnee
const autoFam = (t, o = {}) => { AUTO.visible = true; AUTO.scale.setScalar(3.6); AUTO.position.copy(VP(-2.6, 0.06, HZ + 4)); AUTO.rotation.y = 0; AUTO.updateMatrixWorld(true);
  const sitzP = (x, z) => { const p = AUTO.localToWorld(V(x, 0, z)); p.y = 1.9; return p; }; for (const f of [papa, mama, ich]) f.userData.klein = 0.78;
  stell(papa, sitzP(-0.42, 0.25), 0, { sitz: 1, ges: o.papa ?? "traurig", armL: 1.3, armR: 1.3, skala: 0 }); stell(mama, sitzP(0.42, 0.25), 0, { sitz: 1, ges: o.mama ?? "traurig", armL: 0.6 }); stell(ich, sitzP(0, -0.75), 0, { sitz: 1, ges: o.ich ?? "traurig" }); };
sh(E[67] + 0.1, (t, q) => { nachtAussen(t, { schnee: 1, flocken: VP(-2.6, 0, HZ + 6) }); autoFam(t); Al.rauch(t, true, { x: AUTO.position.x, y: 0.7, z: AUTO.position.z - 9.5, t0: Z[67] - 2, staerke: 0.4 }); uhr("6:00");
  kamera.fahrt(q, VP(6.5, 6.4, HZ + 19), VP(6.0, 6.2, HZ + 17.5), VP(-2.6, 4.0, HZ + 3), VP(-2.6, 4.0, HZ + 3), 44); });
// 68 Mama: „Dann feiern wir Weihnachten eben hier im Auto …“ (durch die Frontscheibe)
sh(E[68] + 0.1, (t, q) => { nachtAussen(t, { schnee: 0.6, flocken: VP(-2.6, 0, HZ + 10) }); autoFam(t, { mama: "reden" }); stell(mama, mama.position, -0.35, { sitz: 1, ges: "reden", armL: 1.4, armR: 0.6, kopfDreh: -0.3 });
  kamera.fahrt(q, VP(-0.6, 5.6, HZ + 15.5), VP(-0.8, 5.5, HZ + 14.8), mama.position.clone().add(V(0, 3.6, 0)), mama.position.clone().add(V(0, 3.6, 0)), 34); });
// 69 Aber Opa fehlte immer noch (ich hinten, schaue aufs Haus; leerer Platz)
sh(E[69] + 0.3, (t, q) => { nachtAussen(t, { schnee: 0.8, flocken: VP(-2.6, 0, HZ + 4) }); autoFam(t); stell(ich, ich.position, -1.0, { sitz: 1, ges: "traurig", kopfNeig: 0.2 });
  kamera.fahrt(q, VP(-12.5, 5.2, HZ + 1), VP(-12.2, 5.2, HZ + 1.4), ich.position.clone().add(V(0, 3.3, 0)), ich.position.clone().add(V(0, 3.3, 0)), 34); });
// ===== 7:30 =====
// 70 Halb acht: ich noch einmal auf dem Dach am Kamin, Morgenrot
const KAMIN_O = () => { const p = KAMIN_P.clone(); p.y = HAUS.H + HAUS.breite * 0.25 + 1.3; return p; };
sh(E[70] + 0.1, (t, q) => { morgenAussen(t, { flocken: DACH_I() }); DSCHNEE.visible = true; DSCHNEE.position.copy(VP(-23, HAUS.H + HAUS.breite * 0.2, HZ + HAUS.breite * 0.2)); DSCHNEE.rotation.set(0.6, 0, 0);
  const p = DACH_I().add(V(-1.4, 0, 0)); stell(ich, p, Math.PI / 2 + 0.3, { ges: t > wz("höre", 70) ? "staunen" : "traurig", kopfNeig: t > wz("höre", 70) ? 0.3 : 0, kopfDreh: t > wz("höre", 70) ? 0.4 : 0, armL: 0.4 }); uhr("7:30");
  kamera.fahrt(q, p.clone().add(V(7.5, 2.2, 6.5)), p.clone().add(V(6.5, 2.2, 5.6)), p.clone().add(V(0, 2.8, 0)), p.clone().add(V(0, 2.8, 0)), 44); });
// 71 Ein Schnarchen, ganz tief, aus dem Dach (Ohr ans Dach, Zzz aus der Dachluke)
sh(E[71] + 0.1, (t, q) => { morgenAussen(t, { flocken: DACH_I() }); const p = DACH_I().add(V(-1.4, -1.0, -2.4)); stell(ich, p, Math.PI / 2 + 1.2, { ges: "staunen", neig: 0.5, kopfNeig: 0.4, armL: 1.2, armR: 1.2 });
  ZZ(VP(-23 - 2.6, DACH_Y - 1.4, HZ + 1.6), t); ZZ(VP(-23 - 2.0, DACH_Y - 1.2, HZ + 2.2), t, 2.1); nahK(q, ich, 5.4, 1.6, 0, 42); });
// 72 Ich klettere durch die Dachluke auf den Dachboden – und da liegt er
sh(E[72] + 0.1, (t, q) => { innen(DB, 12, "#ffd8c0", 9); const a = ease((t - Z[72]) / 1.6); stell(ich, DB.pos(lerp(3.6, 2.6, a), lerp(4.0, 0, a), lerp(3.2, 2.6, a)), Math.PI + 0.4, { ges: t > wz("liegt", 72) ? "staunen" : "ernst", armL: lerp(2.8, 0.5, a), armR: lerp(2.8, 0.5, a) });
  liegt(opa, ...MATRATZE_DB(), t, { ges: "schlaf", atmen: 1, phase: t }); kamera.fahrt(q, DB.pos(-4.6, 3.4, 5), DB.pos(-4.2, 3.2, 4.4), DB.pos(2.6, 2.2, 2.6), DB.pos(1.2, 1.6, 0.6), 48); });
// 73 Mein Opa im Weihnachtsmann-Kostüm, rote Ohrenschützer, zwischen hundert Geschenken (Enthüllung nah)
sh(E[73] + 0.1, (t, q) => { innen(DB, 13, "#ffd8c0", 10); liegt(opa, ...MATRATZE_DB(), t, { ges: "schlaf", atmen: 1, phase: t, armR: 0.4 }); ZZ(Fg.kopfPos(opa).add(V(0, 1.2, 0)), t);
  opa.updateMatrixWorld(true); const k = Fg.kopfPos(opa); kamera.fahrt(q, k.clone().add(V(1.6, 3.0, -1.6)), k.clone().add(V(1.4, 4.0, -3.4)), k, k.clone().add(V(0.6, -0.6, -1.2)), 44); });
// 74 Er hat gestern die Geschenke versteckt, sich kurz hingelegt … Pssst (ich lache, halte Handy mit „Pssst“)
sh(E[74] + 0.1, (t, q) => { innen(DB, 13, "#ffd8c0", 10); liegt(opa, ...MATRATZE_DB(), t, { ges: "schlaf", atmen: 1, phase: t, armL: 2.0, armLz: 0.4 }); ZZ(Fg.kopfPos(opa).add(V(0, 1.2, 0)), t);
  stell(ich, DB.pos(1.0, 0, 1.4), -2.4, { ges: t > wz("Pssst", 74) - 0.3 ? "lachen" : "froh", armR: 2.2, armRz: -0.2, kopfNeig: 0.15 }); if (t > wz("Pssst", 74) - 0.4) kz(ich, "PSSST!", "#ffffff", 0.9);
  kamera.fahrt(q, DB.pos(4.6, 3.0, -2.0), DB.pos(4.2, 3.0, -1.4), DB.pos(0, 1.6, 0.2), DB.pos(0, 1.6, 0.2), 46); });
// 75 Opa hat einmal ein ganzes Gewitter verschlafen – im Zelt (Erinnerung)
const ZELT_P = VP(-70, 0.04, HZ + 60); ZELT.position.copy(ZELT_P);
sh(E[75] + 0.1, (t, q) => { nachtAussen(t, { flocken: ZELT_P, schnee: 0 }); Wt.U.uGewitter.value = 1; ZELT.visible = true; liegt(opa, ZELT_P.clone().add(V(0, 0.6, -1.6)), V(0, 0, -1), t);
  if (t > M(75, 0.35)) Al.blitz(true, V(ZELT_P.x + 5, 11, ZELT_P.z - 3), V(ZELT_P.x + 7, 0, ZELT_P.z - 5));
  ZZ(ZELT_P.clone().add(V(0, 4.0, 0)), t); kamera.fahrt(q, ZELT_P.clone().add(V(9, 3.4, 10)), ZELT_P.clone().add(V(8, 3.6, 9)), ZELT_P.clone().add(V(0, 2.4, 0)), ZELT_P.clone().add(V(0, 2.6, 0)), 46); });
// 76 Dann habe ich es verstanden: Opa hat länger geschlafen als Krall, er schläft immer noch
sh(E[76] + 0.1, (t, q) => { innen(DB, 13, "#ffd8c0", 10); liegt(opa, ...MATRATZE_DB(), t, { ges: "schlaf", atmen: 1, phase: t }); stell(ich, DB.pos(1.0, 0, 1.4), -2.4, { ges: t > wz("verstanden", 76) ? "idee" : "staunen", armR: t > wz("verstanden", 76) ? 2.8 : 0.4, huepf: t > wz("Länger", 76) ? 0.12 : 0 });
  if (t > wz("Länger", 76) - 0.2) kz(Fg.kopfPos(opa).add(V(0, 2.2, 0)), B.T({ de: "SCHLÄFT SEIT 15:02", en: "ASLEEP SINCE 3:02" }), "#4ef07a", 0.95); nahK(q, ich, 5.8, -1.4, -0.2, 44); });
// 77 Wenn Opa nach ihr aufwacht, gehört das Haus uns (Opa schnarcht, Krall unten – Schnitt hin und her)
sh(E[77] + 0.1, (t, q) => { const tc = wz("gehört", 77) - 0.2; if (t < tc) { innen(SZ, 9, "#ffc8a0", 7); maske(true); STOEPSEL.visible = true; schlaeft(krall, ...BETT_SZ(-1), t); kamera.fahrt(q, SZ.pos(3, 4.6, 2.6), SZ.pos(2.6, 4.4, 2.0), SZ.pos(-1.2, 2.4, -3.2), SZ.pos(-1.2, 2.4, -3.2), 44); return; }
  cut(t, tc); innen(DB, 13, "#ffd8c0", 10); liegt(opa, ...MATRATZE_DB(), t, { ges: "schlaf", atmen: 1, phase: t }); kz(Fg.kopfPos(opa).add(V(0, 2.2, 0)), "🏠 ✓", "#4ef07a", 1.1); kamera.fahrt(q, DB.pos(1.6, 3.4, 2.4), DB.pos(1.2, 3.2, 1.8), DB.pos(-1.2, 1.2, -1.6), DB.pos(-1.2, 1.2, -1.6), 44); });
// 78 Krall wecken, Opa schlafen lassen – in dreißig Minuten (ich zähle an den Fingern, Uhr)
sh(E[78] + 0.1, (t, q) => { innen(DB, 13, "#ffd8c0", 10); liegt(opa, ...MATRATZE_DB(), t, { ges: "schlaf", atmen: 1, phase: t }); stell(ich, DB.pos(1.4, 0, 2.2), -2.6, { ges: "ernst", armR: t > wz("wecken", 78) ? 2.4 : 0.4, armL: t > wz("schlafen", 78) ? 2.4 : 0.4, armLz: 0.3, armRz: -0.3 }); uhr(B.T({ de: "NOCH 30 MINUTEN", en: "30 MINUTES LEFT" }), "rot");
  kamera.fahrt(q, DB.pos(-3.6, 3.6, 4.6), DB.pos(-3.2, 3.4, 4.0), DB.pos(1.2, 2.6, 2.0), DB.pos(1.2, 2.6, 2.0), 46); });
// 79 Ich winke Papa (aus der Dachluke); unten im Flur schaut Bruno nach oben
sh(E[79] + 0.3, (t, q) => { const tc = wz("Und", 79) - 0.1; if (t < tc) { morgenAussen(t, { flocken: DACH_I() }); const p = DACH_I().add(V(-1.2, 0, 0)); autoFam(t, { papa: "staunen" }); ich.userData.klein = 1; stell(ich, p, Math.PI / 2 + 0.6, { ges: "reden", armR: 2.8 + 0.3 * lauf(t, 0, 8), armRz: -0.3 }); kamera.fahrt(q, p.clone().add(V(8.0, 1.2, 6.8)), p.clone().add(V(7.4, 1.4, 6.2)), p.clone().add(V(0, 2.8, 0)), p.clone().add(V(0, 2.8, 0)), 46); return; }
  cut(t, tc); innen(FL, 12, "#ffe8d8", 9); stell(bruno, FL.pos(-2.2, 0, 1), Math.PI / 2 + 0.4, { ges: "staunen", kopfNeig: -0.6, armR: 1.4 }); DECKEL.visible = true; DECKEL.position.copy(Fg.handPos(bruno, true)).add(V(0, 0.5, 0.3)); DECKEL.rotation.set(Math.PI / 2, 0, 0);
  kamera.fahrt(q, FL.pos(2.2, 1.8, 8.4), FL.pos(2.0, 1.8, 8.0), FL.pos(-2.2, 5.4, 1), FL.pos(-2.2, 5.6, 1), 44); });
// ===== 7:55 =====
// Dachboden-Klappe im Flur (Decke), Leiter hängt herunter: im Flur bei z = -3
const KLAPPE_FL = (() => { const g = new THREE.Group(); const loch = box(2.4, 0.06, 2.8, new THREE.MeshBasicMaterial({ color: "#1a1410" })); loch.position.set(0, 6.55, 0); g.add(loch); const l = O.leiter({ hoehe: 6.6, schief: 0 }); l.position.set(0, 0, 0); l.rotation.x = 0.22; g.add(l); g.userData.leiter = l;
  g.position.copy(FL.pos(1.2, 0, -6.4)); Wt.scene.add(g); return g; })();
const leiterHoch = (a) => { const l = KLAPPE_FL.userData.leiter; l.position.y = a * 5.2; l.position.z = -1.44 * (1 - a); l.rotation.x = 0.22 * (1 - a); };
// 80 Fünf vor acht: Bruno reißt Krall die Ohrstöpsel raus
sh(E[80] + 0.1, (t, q) => { innen(SZ, 14, "#ffe8d8", 9); uhr("7:55", "rot"); const tr = wz("reißt", 80); maske(t < tr + 0.6); STOEPSEL.visible = t < tr; const [k, d] = BETT_SZ(-1);
  const a = ease((t - tr - 0.3) / 0.6); liegt(krall, k.clone().add(V(0, a * 0.6, 0)), d, t, { ges: a > 0.2 ? "schreien" : "schlaf", armL: 2.0 * a, armR: 2.0 * a }); stell(bruno, SZ.pos(-4.4, 0, -2.6), Math.PI / 2 - 0.3, { ges: "angst", armR: t > tr ? 2.2 : 1.2, armRz: 0.3 });
  kamera.fahrt(q, SZ.pos(3.6, 5.0, 2.4), SZ.pos(3.2, 4.8, 1.8), SZ.pos(-2.4, 3.0, -3.6), SZ.pos(-2.4, 3.2, -3.6), 44); });
// 81 Krall: „Auf dem Dachboden schläft einer? Weckt ihn! Sofort!“
sh(E[81] + 0.1, (t, q) => { innen(SZ, 14, "#ffe8d8", 9); maske(false); stell(krall, SZ.pos(-3.4, 0, -0.2), 0.5, { ges: "schreien", armR: t > wz("Weckt", 81) ? 2.8 : 1.4, armRz: -0.2, armL: 1.0 }); stell(bruno, SZ.pos(-5.4, 0, 3.6), 2.6, { ges: "angst", armR: 1.2 });
  kamera.fahrt(q, SZ.pos(2.6, 4.6, 5.2), SZ.pos(2.4, 4.6, 4.8), SZ.pos(-3.2, 4.0, -0.4), SZ.pos(-3.2, 4.0, -0.4), 40); });
// 82 Sie rennt die Treppe hoch, im Bademantel, mit Trompete; Bruno mit Topfdeckel hinterher
sh(E[82] + 0.1, (t, q) => { innen(FL, 14, "#ffe8d8", 9); maske(false); geh(krall, FL.pos(-2.6, 0, 3.6), FL.pos(0.4, 0, -1.6), t, Z[82], Z[82] + 2.2, { ges: "schreien", armR: 2.0 }, true);
  TROMPETE.visible = true; TROMPETE.position.copy(Fg.handPos(krall, true)).add(V(0, 0.3, 0)); TROMPETE.rotation.set(0, krall.rotation.y, 0); geh(bruno, FL.pos(-2.6, 0, 4.6), FL.pos(-1.4, 0, -3.6), t, wz("Bruno", 82) - 0.4, E[82], { ges: "angst", armR: 2.0 }, true);
  DECKEL.visible = true; DECKEL.position.copy(Fg.handPos(bruno, true)).add(V(0, 0.5, 0.3)); DECKEL.rotation.set(Math.PI / 2, 0, 0); leiterHoch(0);
  kamera.fahrt(q, FL.pos(-2.0, 4.6, -8.7), FL.pos(-1.8, 4.4, -8.5), FL.pos(-1.0, 3.0, 1.0), FL.pos(0.2, 3.0, -3.0), 52); });
// 83 Ich ziehe die Leiter hoch – sie springt und hält sich an der letzten Sprosse fest
sh(E[83] + 0.1, (t, q) => { innen(FL, 14, "#ffe8d8", 9); maske(false); const th = wz("ziehe", 83), ts = wz("springt", 83); const h = ease((t - th) / 1.4) * 0.6; leiterHoch(h); const l = KLAPPE_FL.userData.leiter; KLAPPE_FL.updateMatrixWorld(true);
  const sprosse = KLAPPE_FL.localToWorld(V(0, l.position.y + 0.5, l.position.z)); const sp = Math.min(1, Math.max(0, (t - ts) / 0.4));
  if (sp <= 0) stell(krall, FL.pos(0.4, 0, -6.0), Math.PI, { ges: "schreien", armL: 2.4, armR: 1.4 }); else stell(krall, V(sprosse.x, Math.max(0, sprosse.y - 5.0), sprosse.z + 0.4), Math.PI, { ges: "schreien", armL: 3.0, armR: 3.0, armLz: 0.1, armRz: -0.1, lauf: 1, phase: t * 12 });
  stell(bruno, FL.pos(2.6, 0, -5.0), Math.PI + 0.6, { ges: "angst", armR: 2.0, kopfNeig: -0.4 }); DECKEL.visible = true; DECKEL.position.copy(Fg.handPos(bruno, true)).add(V(0, 0.5, 0.3)); DECKEL.rotation.set(Math.PI / 2, 0, 0);
  kamera.fahrt(q, FL.pos(-2.8, 2.4, 2.0), FL.pos(-2.6, 2.4, 1.6), FL.pos(0.8, 4.0, -6.4), FL.pos(0.8, 3.8, -6.4), 50); });
// 84 Sie bläst die Trompete – vom Dach rutscht der ganze Schnee
sh(E[84] + 0.1, (t, q) => { const tc = wz("So", 84) - 0.1; if (t < tc) { innen(FL, 14, "#ffe8d8", 9); maske(false); leiterHoch(0.6); KLAPPE_FL.updateMatrixWorld(true); const unten = KLAPPE_FL.localToWorld(V(0, 5.2 * 0.6 + 0.5, 0));
    stell(krall, V(unten.x, Math.max(0.2, unten.y - 5.0), unten.z + 0.4), Math.PI, { ges: "reden", armL: 3.0, armR: 2.4 }); TROMPETE.visible = true; TROMPETE.position.copy(Fg.kopfPos(krall)).add(V(0, -0.1, -0.9)); TROMPETE.rotation.set(-0.5, Math.PI, 0);
    kamera.fahrt(q, FL.pos(-1.8, 4.0, -2.0), FL.pos(-1.6, 4.0, -2.4), FL.pos(1.2, 4.0, -6.0), FL.pos(1.2, 4.0, -6.0), 44); return; }
  cut(t, tc); morgenAussen(t); const a = Math.max(0, t - tc - 0.3); DSCHNEE.visible = true; DSCHNEE.rotation.set(0.6, 0, 0); DSCHNEE.position.copy(VP(-23 + Math.min(16, 2.5 * a * a + a), Math.max(0.4, HAUS.H + HAUS.breite * 0.2 - 2.6 * a * a), HZ + HAUS.breite * 0.2));
  if (DSCHNEE.position.y < 1) SCHNEEW(t, tc + 0.3 + Math.sqrt((HAUS.H + HAUS.breite * 0.2 - 1) / 2.6), DSCHNEE.position.clone().add(V(0, 1, 0)));
  autoFam(t, { papa: "staunen", mama: "staunen" }); kamera.fahrt(q, VOR(22, 5, -12), VOR(21, 5.4, -11), VOR(0, 7, 3), VOR(2, 4, 3), 54); });
// 85 Opa zuckt, dreht sich um, der Bart wackelt
sh(E[85] + 0.1, (t, q) => { innen(DB, 13, "#ffe8d8", 10); const z1 = wz("gezuckt", 85), z2 = wz("umgedreht", 85); const dreh = ease((t - z2) / 0.8); const [k0, d0] = MATRATZE_DB();
  liegt(opa, k0.clone().add(V(0, t > z1 && t < z1 + 0.3 ? 0.2 : 0, 0)), d0, t, { ges: t > z1 && t < z1 + 0.5 ? "kneifen" : "schlaf", armL: dreh * 1.4, kopfDreh: 0.5 * dreh + 0.15 * Math.sin(t * 14) * (t > wz("Bart", 85) ? 1 : 0) });
  opa.updateMatrixWorld(true); const k = Fg.kopfPos(opa); kamera.fahrt(q, k.clone().add(V(2.2, 2.8, -0.6)), k.clone().add(V(1.9, 2.5, -0.4)), k, k, 40); });
// 86 Ich halte ihm die Ohrenschützer fest – von draußen kommt ein Summen
sh(E[86] + 0.1, (t, q) => { innen(DB, 13, "#ffe8d8", 10); liegt(opa, ...MATRATZE_DB(), t, { ges: "schlaf", atmen: 1, phase: t }); opa.updateMatrixWorld(true); const k = Fg.kopfPos(opa);
  stell(ich, k.clone().add(V(0.4, -0.6, 2.4)).setY(0), Math.PI - 0.2, { ges: t > wz("Summen", 86) ? "staunen" : "ernst", neig: 0.6, armL: 2.2, armR: 2.2, armLz: 0.6, armRz: -0.6, kopfDreh: t > wz("Summen", 86) ? 0.6 : 0 });
  kamera.fahrt(q, DB.pos(2.8, 3.4, 6.0), DB.pos(2.6, 3.3, 5.6), k.clone().add(V(0.2, 0.8, 1.4)), k.clone().add(V(0.2, 0.8, 1.4)), 46); });
// 87 400 Menschen im Schlafanzug vor unserem Haus summen „Stille Nacht“
sh(E[87] + 0.1, (t, q) => { morgenAussen(t, { flocken: VOR(10, 0, 0) }); dmenge(t, { strasse: true, modus: "summen", blick: { x: VOR(0, 0, 0).x, z: VOR(0, 0, 0).z }, ohne: (p) => p.z > VOR(0, 0, 0).z + 40 || p.z < VOR(0, 0, 0).z - 40 });
  [[ben, 5, -3], [sommer, 6, 2.6], [pfeiffer, 7.4, -1], [yil[0], 8, 3.4], [yil[2], 5.6, 4.2]].forEach(([f, x, z], i) => stell(f, VOR(x, 0.12, z), -Math.PI / 2 + (z > 0 ? -0.3 : 0.3), { ges: "froh", armL: 0.9 + 0.1 * lauf(t, i, 1.6), armR: 0.9 + 0.1 * lauf(t, i + 1, 1.6), kopfNeig: 0.1 * Math.sin(t * 1.6 + i) }));
  kamera.fahrt(q, VOR(1.6, 6.6, -6), VOR(1.2, 6.8, -4), VOR(12, 2.6, 4), VOR(12, 2.4, 2), 54); });
// 88 Opa lächelt – und schnarcht weiter
sh(E[88] + 0.3, (t, q) => { innen(DB, 13, "#ffe8d8", 10); liegt(opa, ...MATRATZE_DB(), t, { ges: t > wz("gelächelt", 88) ? "froh" : "schlaf", atmen: 1, phase: t }); opa.updateMatrixWorld(true); const k = Fg.kopfPos(opa); if (t > wz("weitergeschnarcht", 88) - 0.3) ZZ(k.clone().add(V(0, 1.2, 0)), t);
  kamera.fahrt(q, k.clone().add(V(1.6, 2.2, 1.2)), k.clone().add(V(1.3, 2.0, 1.0)), k, k, 38); });
// 89 7:59 – Krall im Flur, hellwach, wütend, aufgewacht
sh(E[89] + 0.1, (t, q) => { innen(FL, 14, "#ffe8d8", 9); uhr("7:59", "rot"); maske(false); stell(krall, FL.pos(-0.4, 0, -2.2), Math.PI, { ges: "schreien", armL: 1.2 + 0.3 * lauf(t, 0, 4), armR: 1.4, armRz: -0.3 }); TROMPETE.visible = true; TROMPETE.position.copy(Fg.handPos(krall, true)).add(V(0, 0.3, 0)); TROMPETE.rotation.set(0, Math.PI, 0); leiterHoch(0.55);
  nahK(q, krall, 6.0, -1.0, 0.0, 42); });
// 90 Acht Uhr: es klingelt – der Schlafprüfer mit Hut, Klemmbrett und riesigem Stempel
sh(E[90] + 0.1, (t, q) => { morgenAussen(t); uhr("8:00", "gelb"); tuerAuf(t > wz("Schlafprüfer", 90) ? 1 : 0); stell(pruefer, VOR(1.8, 0.3, 0.4), -Math.PI / 2 + 1.1, { ges: "ernst", armL: 1.4, armR: 1.4, armRz: 0.2 }); pruefer.updateMatrixWorld(true);
  BRETT.visible = true; BRETT.position.copy(Fg.handPos(pruefer, false)).add(V(0, 0.8, 0)); BRETT.rotation.set(-0.2, pruefer.rotation.y, 0); brettZeichnen(false); STEMPEL.visible = true; STEMPEL.position.copy(Fg.handPos(pruefer, true)).add(V(0, 0.3, 0)); STEMPEL.rotation.y = pruefer.rotation.y;
  autoFam(t, { papa: "staunen", mama: "staunen" }); kamera.fahrt(q, VOR(5.6, 4.0, 6.2), VOR(5.2, 4.0, 5.6), VOR(1.8, 3.8, 0.4), VOR(1.8, 3.8, 0.4), 42); });
// 91 Er geht durchs Haus, schaut auf Krall, klettert auf den Dachboden, schaut auf Opa
sh(E[91] + 0.1, (t, q) => { const g1 = wz("schaut", 91) - 0.2, g2 = wz("klettert", 91) - 0.2, g3 = wz("Er", 91, 3) || (wz("auf", 91) + 99); const k = teil(t, [g1, g2]);
  const brett = (f) => { BRETT.visible = true; BRETT.position.copy(Fg.handPos(f, false)).add(V(0, 0.8, 0)); BRETT.rotation.set(-0.2, f.rotation.y, 0); };
  if (k === 0) { innen(FL, 14, "#ffe8d8", 9); geh(pruefer, FL.pos(1.8, -1.4, 7.6), FL.pos(0.4, 0, -1.4), t, Z[91], g1, { ges: "ernst", armL: 1.4 }); brett(pruefer); kamera.fahrt(q, FL.pos(-1.8, 4.6, -8.4), FL.pos(-1.6, 4.4, -8.0), FL.pos(0.6, 3, 4), FL.pos(0.4, 3.2, -1.4), 50); return; }
  if (k === 1) { cut(t, g1); innen(FL, 14, "#ffe8d8", 9); maske(false); stell(krall, FL.pos(-0.4, 0, -2.2), Math.PI, { ges: "schreien", armL: 1.6 }); stell(pruefer, FL.pos(1.8, 0, -1.0), richt(FL.pos(1.8, 0, -1.0), FL.pos(-0.4, 0, -2.2)), { ges: "ernst", armL: 1.4, kopfNeig: 0.1 }); brett(pruefer); TROMPETE.visible = true; TROMPETE.position.copy(Fg.handPos(krall, true)).add(V(0, 0.3, 0)); TROMPETE.rotation.set(0, Math.PI, 0);
    kamera.fahrt(q, FL.pos(-2.6, 4.4, -8.4), FL.pos(-2.4, 4.4, -8.0), FL.pos(0.6, 3.4, -1.6), FL.pos(0.6, 3.4, -1.6), 46); return; }
  cut(t, g2); innen(DB, 13, "#ffe8d8", 10); liegt(opa, ...MATRATZE_DB(), t, { ges: "schlaf", atmen: 1, phase: t }); const a = ease((t - g2) / 1.4);
  stell(pruefer, DB.pos(lerp(3.6, 1.4, a), lerp(3.6, 0, a), lerp(3.2, 1.6, a)), -2.5, { ges: "ernst", armL: 1.4, kopfNeig: 0.35 }); brett(pruefer); stell(ich, DB.pos(-2.6, 0, -2.4), 1.0, { ges: "angst", armL: 2.0, armR: 2.0, armLz: 0.4, armRz: -0.4 });
  kamera.fahrt(q, DB.pos(-4.6, 3.4, 5.2), DB.pos(-4.2, 3.2, 4.6), DB.pos(0.6, 1.8, 0.6), DB.pos(0.4, 1.6, 0.4), 50); });
// 92 Er stempelt: Letzter Schläfer: Fritz. Das Haus gehört uns. (Klemmbrett groß)
sh(E[92] + 0.1, (t, q) => { innen(DB, 13, "#ffe8d8", 10); const ts = wz("gestempelt", 92); brettZeichnen(t > ts + 0.2); stell(pruefer, DB.pos(1.4, 0, 1.6), -2.5, { ges: t > ts ? "froh" : "ernst", armL: 1.6, armR: t > ts - 0.3 && t < ts + 0.3 ? 2.4 : 1.6 });
  BRETT.visible = true; BRETT.position.copy(Fg.handPos(pruefer, false)).add(V(0, 0.8, 0)); BRETT.rotation.set(-0.5, pruefer.rotation.y, 0); STEMPEL.visible = true; STEMPEL.position.copy(BRETT.position).add(V(0, t > ts - 0.3 && t < ts + 0.2 ? 0.25 : 1.0, 0)); STEMPEL.rotation.y = pruefer.rotation.y;
  if (t > wz("Das", 92)) kz(BRETT.position.clone().add(V(0, 1.6, 0)), "🏠 ✓", "#4ef07a", 1.0); const z = BRETT.position.clone(); const r = V(Math.sin(pruefer.rotation.y), 0.9, Math.cos(pruefer.rotation.y)).normalize();
  kamera.fahrt(q, z.clone().addScaledVector(r, 2.6), z.clone().addScaledVector(r, 2.1), z, z, 40); });
// 93 Die ganze Straße jubelt – Krall steht allein im Schnee
sh(E[93] + 0.1, (t, q) => { morgenAussen(t); const tc = wz("Und", 93) - 0.1; if (t < tc) { dmenge(t, { strasse: true, modus: "jubel", blick: { x: VOR(0, 0, 0).x, z: VOR(0, 0, 0).z } }); [[papa, 4, -1.4], [mama, 4.4, 1.0], [ich, 5.6, 0]].forEach(([f, x, z], i) => stell(f, VOR(x, 0.12, z), Math.PI / 2, { ges: "lachen", armL: 2.8, armR: 2.8, huepf: 0.4 * Math.max(0, Math.sin(t * 8 + i)) }));
    Rq.konfettiSetzen(t, true); Rq.konfettiW.position.copy(VOR(6, 0, 0)); kamera.fahrt(q, VOR(-0.6, 6, -8), VOR(-0.4, 6.6, -6), VOR(8, 2.6, 0), VOR(8, 2.6, 0), 56); return; }
  cut(t, tc); stell(krall, VOR(11, 0.3, 6), Math.PI, { ges: "traurig", kopfNeig: 0.3, armL: 0.2, armR: 0.2 }); maske(false); TROMPETE.visible = true; TROMPETE.position.copy(Fg.handPos(krall, true)).add(V(0, -0.1, 0)); TROMPETE.rotation.set(Math.PI / 2, 0, 0);
  kamera.fahrt(q, VOR(11, 3.6, -2), VOR(11, 4.6, -6), VOR(11, 2.6, 6), VOR(11, 2.6, 6), 44); });
// 94 Mama hält ihr einen Teller Plätzchen hin und holt sie rein
sh(E[94] + 0.1, (t, q) => { morgenAussen(t); const tr = wz("reingeholt", 94); maske(false); const a = ease((t - tr + 0.4) / 1.4);
  stell(mama, VOR(lerp(9.2, 6, a), 0.3, lerp(4.6, 2, a)), richt(VOR(9.2, 0, 4.6), VOR(11, 0, 6)) + (a > 0 ? Math.PI : 0), { ges: "froh", armR: 1.8, armL: a > 0 ? 1.4 : 0.4, lauf: a > 0 && a < 1 ? 1 : 0, phase: t * 6 });
  TELLER.visible = true; TELLER.position.copy(Fg.handPos(mama, true)).add(V(0, 0.3, 0)); stell(krall, VOR(lerp(11, 7.4, a), 0.3, lerp(6, 3.0, a)), a > 0 ? richt(VOR(11, 0, 6), VOR(7, 0, 3)) : Math.PI + 0.8, { ges: t > wz("Plätzchen", 94) ? "staunen" : "traurig", armL: 1.0, lauf: a > 0 && a < 1 ? 1 : 0, phase: t * 6 });
  kamera.fahrt(q, VOR(18.5, 4.4, -3.5), VOR(18.0, 4.4, -2.8), VOR(9.6, 3.0, 4.6), VOR(8, 3.0, 3.4), 48); });
// 95 Um neun wacht Opa auf und fragt, warum 400 Leute im Schlafanzug im Vorgarten stehen (Opa in der Tür, Menge)
sh(E[95] + 0.1, (t, q) => { morgenAussen(t, { schnee: 0.15 }); tuerAuf(1); dmenge(t, { strasse: true, modus: "jubel", blick: { x: VOR(0, 0, 0).x, z: VOR(0, 0, 0).z } }); uhr("9:00", "gelb");
  stell(opa, VOR(0.6, 0.3, 0.3), Math.PI / 2, { ges: t > wz("gefragt", 95) ? "staunen" : "muede", armL: t < wz("gefragt", 95) ? 2.6 : 0.6, armR: t > wz("gefragt", 95) ? 1.8 : 2.6, armLz: 0.2, kopfDreh: 0.3 * Math.sin(t * 0.8) });
  nahK(q, opa, 6.4, 1.6, -0.2, 46); });
// 96 Krall ist nach dem Essen auf unserem Sofa eingeschlafen – zum ersten Mal seit 30 Jahren
sh(E[96] + 0.1, (t, q) => { stube(20); maske(true); schlaeft(krall, STP(-1.9, 2.05, -3.5), V(-1, 0, 0), t); ZZ(Fg.kopfPos(krall).add(V(0, 1, 0)), t); TELLER.visible = true; TELLER.position.copy(STP(-0.6, 1.45, 0.3));
  stell(ich, STP(3.4, 0, -1.4), -2.2, { ges: "froh", armL: 0.4 }); stell(mama, STP(-3.4, 0, 0.0), 2.6, { ges: "froh", armR: 0.6 }); BELLO.visible = true; BELLO.position.copy(STP(1.4, 0, 1.6)); BELLO.rotation.set(0, -2.4, 0);
  kamera.fahrt(q, STP(0.4, 4.6, 4.6), STP(0.2, 4.2, 3.6), STP(0, 2.0, -3.2), STP(0, 2.0, -3.2), 48); });
// 97 Und Opa war schon wach. (Opa neben dem Sofa, schaut auf Krall – dann in die Kamera)
sh(DAUER + 1, (t, q) => { stube(20); maske(true); schlaeft(krall, STP(-1.9, 2.05, -3.5), V(-1, 0, 0), t); ZZ(Fg.kopfPos(krall).add(V(0, 1, 0)), t); const tw = wz("wach", 97);
  stell(opa, STP(-3.8, 0, -0.6), t > tw ? 0.5 : 2.6, { ges: t > tw ? "staunen" : "froh", armL: 0.4, armR: t > tw ? 2.6 : 0.6, armRz: -0.2 }); kamera.fahrt(q, STP(1.4, 4.4, 4.6), STP(1.0, 4.4, 4.2), STP(-3.2, 3.4, -1.4), STP(-3.6, 3.6, -0.8), 42); });
// Nur fürs Thumbnail (nach dem Videoende): Opa als Weihnachtsmann schläft auf dem Dachboden, Krall mit Trompete in der Luke
sh(DAUER + 6, (t, q) => { innen(DB, 18, "#ffe8d8", 12); liegt(opa, ...MATRATZE_DB(), t, { ges: "schlaf" }); opa.updateMatrixWorld(true); const k = Fg.kopfPos(opa);
  stell(ich, DB.pos(-1.2, 0, 4.6), Math.PI, { ges: "staunen", armL: 2.2, armR: 2.2, armLz: 0.5, armRz: -0.5, neig: 0.25 }); ZZ(k.clone().add(V(-0.8, 1.6, -0.6)), 1.0);
  kamera.fahrt(0, DB.pos(0.2, 6.2, -3.4), DB.pos(0.2, 6.2, -3.4), DB.pos(-1.0, 2.0, 2.0), DB.pos(-1.0, 2.0, 2.0), 50); });
ALLE.forEach(f => { f.userData.s0 = f.scale.x; f.userData.klein = 1; });
B.start({ eigeneAutos: true, nach: (t) => { ALLE.forEach(f => f.scale.setScalar(f.userData.s0 * (f.userData.klein ?? 1))); mengeFrei(t); if (LETZT) LETZT(); FILL.intensity = FILL_S; if (FILL_S) FILL.position.copy(Wt.cam.position).add(V(0, 1.2, 0)); },
  grund: (t) => { LETZT = null; FILL_S = 0; RL.intensity = 0; Wt.autosSetzen(t, 1e9, new Set(), () => true); Wt.U.uAbend.value = 0; Wt.U.uGewitter.value = 0;
    LEITER.visible = false; SCHLITTEN.visible = false; SCHNEEMANN.visible = false; WEHE.visible = false; BUS.visible = false; ZETTEL.visible = false; AUTO.visible = false; AUTO.scale.setScalar(1); KOFFER.forEach(k => k.visible = false);
    WK.forEach(w => w.visible = false); WBERG.visible = false; KUCKUCK.forEach(k => k.visible = false); TROMPETE.visible = false; DECKEL.visible = false; STEMPEL.visible = false; BRETT.visible = false; BAER.visible = false; FLASCHE.visible = false; TELLER.visible = false;
    TEL.visible = false; TEL.rotation.set(0, 0, 0); ZT.visible = false; STOEPSEL.visible = false; ZELT.visible = false; DSCHNEE.visible = false; KISSEN.visible = false; BELLO.visible = false; BELLO.rotation.set(0, 0, 0); KAROTTE.visible = false; SW.visible = false; SBROCK.forEach(k => k.visible = false);
    DMENGE.visible = false; FLOCKEN.visible = false; schilder(false); SCHILD_UNS.visible = false; leitern(false); leiterHoch(0); tuerAuf(0); vorhang(0); maske(false); TANNE.visible = true; Rq.konfettiSetzen(t, false);
    Rq.ZIMMER.lichterkette.visible = false; Rq.ZIMMER.decke.visible = true; Al.raumlicht(null); ALLE.forEach(f => { f.visible = false; zipfel(f, false); f.userData.klein = 1; }); },
});
