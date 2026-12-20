// q05 „In meiner Stadt bekommst du für jeden Menschen, den du zum Lachen bringst, einen Euro“ – Querformat lang im 3D-Stil (18.12.)
// Welt: BUNTDORF am Tag (Bäckerei „SONNE“ mit Wohnung an der Hauptstraße links, gegenüber der Dorfplatz mit Brunnen), Abend für die
// Lach-Show (Bühne auf dem Platz), Bäckerei innen (Laden + Backstube), Opas Zimmer (Schlafzimmer), Aula (Rückblende vor 60 Jahren).
// Neu: Bagger, Rückwärts-Uhr an der Ladentür, Witzebuch, Torten-Einkaufswagen, Clowns mit roter Nase und Riesenschuhen,
// Hamburger-Kostüm für Bens Hund, Konfetti-Kanone (Backofen + Laubbläser), Zwiebelwolke, Holzkiste, altes Furzkissen, Foto,
// Hüpfburg → Riesenfurzkissen, Videowand mit Livestream, große Menge (Instanzen). Regeln #56: jede Einstellung mit Handlung,
// Nebenfiguren mit eigenen Tätigkeiten, kein Licht-Motiv. Kein Wackeln, kein Flackern, nichts steckt ineinander (#46/#49).
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, blick, licht, kamera, ease, easeIO, lerp, lerpV, Fg, Al, Rq, Wt, Z_, THREE } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const wz = (w, i) => B.F.wz(w, i);
const M = (i, a) => lerp(Z[i], E[i], a);          // Zeitpunkt innerhalb einer Zeile (a 0…1)
const P = Al.BUNTDORF.pos;                         // Buntdorf lokal → Welt
const DG = Al.BUNTDORF.g;

// ---------- Figuren (struktur: true) ----------
const S = { struktur: true };
const ich = Fg.figur({ haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", haare: "#5a3418", frisur: "strubbel", kapuze: true, skala: 0.78, schuhe: "#e8e8e8", ...S });
const ichPyj = Fg.figur({ haut: "#f0c8a0", hemd: "#6a8ae8", hose: "#6a8ae8", haare: "#5a3418", frisur: "strubbel", skala: 0.78, schuhe: "#f0f0f0", ...S, muster: { hemd: "streifen", hose: "streifen" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#f6f4ee", hose: "#3a3a44", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S, muster: { hose: "karo" } });
{ const wm = new THREE.MeshPhysicalMaterial({ color: "#fbfaf6", roughness: 0.7 }); const k = new THREE.Mesh(new THREE.CylinderGeometry(0.72, 0.66, 0.5, 22), wm); k.position.y = 1.35; papa.userData.kopfG.add(k);
  const t = new THREE.Mesh(new THREE.SphereGeometry(0.86, 22, 12), wm); t.scale.y = 0.55; t.position.y = 1.75; papa.userData.kopfG.add(t); }   // Bäckermütze
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#f2eee4", jacke: "#8a5a3a", hose: "#4a4a52", haare: "#d8d8d8", frisur: "glatze", brille: true, bart: "#d8d8d8", skala: 1.02, ...S });
const ben = Fg.figur({ haut: "#8a5a3a", hemd: "#3ab88a", hose: "#2a3a5a", haare: "#1a1a1a", frisur: "kurz", skala: 0.78, ...S, muster: { hemd: "karo" } });
const grau = Fg.figur({ haut: "#ecd2bc", hemd: "#d8d8dc", jacke: "#5e626a", hose: "#5e626a", haare: "#c4c4c4", frisur: "kurz", zylinder: "#7a7e86", zylinderBand: "#3a3a40", skala: 1.08, ...S });
const fahrer = Fg.figur({ haut: "#c88a5a", hemd: "#1a1a20", hose: "#1a1a20", haare: "#1a1a1a", frisur: "kurz", muetze: "#1a1a20", skala: 1.08, ...S });
const helfer = Fg.figur({ haut: "#f0c8a8", hemd: "#2a2a30", hose: "#2a2a30", haare: "#3a2a1a", frisur: "glatze", sonnenbrille: true, skala: 1.12, ...S });
const bm = Fg.figur({ haut: "#f0c8a8", hemd: "#2a2a34", jacke: "#2a3a6a", hose: "#141418", haare: "#8a6a4a", frisur: "kurz", goldkette: true, skala: 1.06, ...S });
const frau1 = Fg.figur({ haut: "#c88a5a", hemd: "#8a5ae8", hose: "#2a2a3a", haare: "#2a1a10", frisur: "zopf", skala: 1.0, ...S });
const mann1 = Fg.figur({ haut: "#f2d0b0", hemd: "#e8603a", hose: "#2a3a5a", haare: "#c88a3a", frisur: "kurz", bart: "#c88a3a", skala: 1.06, ...S, muster: { hemd: "streifen" } });
const kind1 = Fg.figur({ haut: "#f2cfa8", hemd: "#f2c21a", hose: "#3a8ae8", haare: "#c8a050", frisur: "zopf", skala: 0.6, ...S });
const oma1 = Fg.figur({ haut: "#9a6038", hemd: "#c85a8a", hose: "#4a3a4a", haare: "#d0d0d0", frisur: "dutt", brille: true, skala: 0.95, ...S });
const post = Fg.figur({ haut: "#e0a878", hemd: "#f2c21a", hose: "#2a2a3a", haare: "#3a2a1a", frisur: "dutt", muetze: "#f2c21a", skala: 1.0, ...S });
// Rückblende vor 60 Jahren: Opa und Gustav (Grau) als Kinder
const opaKind = Fg.figur({ haut: "#f0c8a8", hemd: "#c83a3a", hose: "#3a3a52", haare: "#8a5a2a", frisur: "strubbel", skala: 0.72, ...S, muster: { hemd: "streifen" } });
const gustav = Fg.figur({ haut: "#ecd2bc", hemd: "#f4f4f4", jacke: "#7a7e86", hose: "#5e626a", haare: "#3a2a1a", frisur: "kurz", zylinder: "#7a7e86", zylinderBand: "#3a3a40", skala: 0.7, ...S });
// Passanten (eigene Tätigkeiten) – 8 Stück, mehrfach verwendbar
const PASS = [0, 1, 2, 3, 4, 5, 6, 7].map(i => Fg.figur({ haut: ["#f2cfa8", "#c88a5a", "#e0a878", "#9a6038", "#f2d0b0", "#6a4028", "#e8b890", "#c88a5a"][i],
  hemd: ["#3a6ac8", "#e8c040", "#c85a8a", "#4a9a5a", "#e8603a", "#3aa0a0", "#8a4ac8", "#f4f4f4"][i], hose: ["#2a2a3a", "#3a3a52", "#4a3a2a", "#2a3a5a"][i % 4],
  haare: ["#5a3a1a", "#1a1a1a", "#c8a050", "#2a1a10", "#8a8a8a", "#1a1a1a", "#7a3a1a", "#3a2a1a"][i], frisur: ["kurz", "zopf", "strubbel", "dutt", "glatze", "kurz", "zopf", "kurz"][i],
  skala: [1.0, 0.95, 0.62, 1.05, 1.02, 0.98, 0.66, 1.04][i], brille: i === 4, ...S, ...(i === 3 ? { muster: { hemd: "punkte" } } : {}) }));
// Clowns aus dem Lachpalast (20): bunte Hemden, rote Haare, rote Nase, Riesenschuhe
const CLOWNS = Array.from({ length: 20 }, (_, i) => { const f = Fg.figur({ haut: "#f6e6da", hemd: ["#e83a3a", "#3a8ae8", "#f2c21a", "#3ab85a", "#c85ae8"][i % 5], hose: ["#f2c21a", "#e83a3a", "#3a8ae8", "#c85ae8", "#3ab85a"][(i + 2) % 5],
  haare: ["#e83a3a", "#ff8a1a", "#3a8ae8", "#3ab85a"][i % 4], frisur: "strubbel", skala: 0.98 + (i % 3) * 0.04, ...S, muster: { hemd: i % 2 ? "punkte" : "streifen" } });
  const nase = new THREE.Mesh(new THREE.SphereGeometry(0.26, 16, 12), new THREE.MeshPhysicalMaterial({ color: "#e81a1a", roughness: 0.25, clearcoat: 1 })); nase.position.set(0, 0.05, 0.66); f.userData.kopfG.add(nase);
  return f; });
const ALLE = [ich, ichPyj, papa, mama, opa, ben, grau, fahrer, helfer, bm, frau1, mann1, kind1, oma1, post, opaKind, gustav, ...PASS, ...CLOWNS];
// Riesenschuhe der Clowns: eigene Boxen, die pro Bild an die Fußposition gesetzt werden
const SCHUHE = new THREE.InstancedMesh(new THREE.BoxGeometry(0.9, 0.42, 2.1).translate(0, 0.21, 0.45), new THREE.MeshPhysicalMaterial({ color: "#e81a1a", roughness: 0.35, clearcoat: 0.6 }), 40); SCHUHE.frustumCulled = false; Wt.scene.add(SCHUHE);
const nul4 = new THREE.Matrix4().makeScale(0, 0, 0);
const schuheSetzen = (liste) => { const m = new THREE.Matrix4(); for (let i = 0; i < 40; i++) SCHUHE.setMatrixAt(i, nul4); let n = 0;
  for (const f of liste) { if (!f.visible) continue; f.updateMatrixWorld(true); for (const sx of [-0.5, 0.5]) { const p = f.localToWorld(V(sx, 0, 0)); p.y = Math.max(0.02, f.position.y); m.makeRotationY(f.rotation.y); m.setPosition(p); m.scale(V(f.scale.x / 0.9, f.scale.x / 0.9, f.scale.x / 0.9)); SCHUHE.setMatrixAt(n++, m); } }
  SCHUHE.instanceMatrix.needsUpdate = true; };

// ---------- Hilfen ----------
const std = (o) => new THREE.MeshStandardMaterial(o);
const box = (w, h, d, mm) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mm);
const zuf = (s) => () => (s = (s * 16807) % 2147483647) / 2147483647;
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const stell = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); return f; };
const richt = (von, nach) => Math.atan2(nach.x - von.x, nach.z - von.z);     // Drehung, damit Figur bei „von“ zu „nach“ schaut
const geh = (f, p0, p1, t, t0, t1, pose = {}, renn = false) => { const a = Math.min(1, Math.max(0, (t - t0) / (t1 - t0))); const p = lerpV(p0, p1, a); const ry = richt(p0, p1);
  return stell(f, p, ry, { ...(a > 0 && a < 1 ? (renn ? { renn: 1 } : { lauf: 1 }) : {}), phase: t * (renn ? 9 : 6), ...pose }); };
const nahK = (q, f, abst, seite = 0, h = 0, fov = 42) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); kamera.fahrt(q, f.localToWorld(V(seite, 3.4 + h, abst)), f.localToWorld(V(seite * 0.85, 3.4 + h, abst - 0.6)), V(k.x, k.y - 0.15, k.z), V(k.x, k.y - 0.1, k.z), fov); };
// Licht immer NACH der Kamera setzen (licht() richtet Key/Rim an der Kamera aus): die Einstellung merkt sich nur, welches Licht gilt, B.start → nach() setzt es
let LETZT = null; const LZ = (fn) => { LETZT = fn; };
// Aufheller für Innenräume (Decke wirft sonst Schatten aufs Gesicht): Punktlicht knapp über der Kamera
const FILL = new THREE.PointLight("#fff0e0", 0, 24, 1.2); Wt.scene.add(FILL); let FILL_S = 0;
const TAG_L = () => LZ(() => licht(1.6, "#fff4e0", 1.0, "#ffffff")), RAUM_L = (st = 0.75) => LZ(() => licht(st, "#fff0d8", 0.45, "#e0f0ff")), ABEND_L = () => LZ(() => licht(1.25, "#ffb880", 0.9, "#b090ff")), NACHT_L = () => LZ(() => licht(0.7, "#c8d0ff", 0.5, "#c0a0ff"));
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const abend = () => { tag(); Wt.U.uAbend.value = 1; Wt.hemi.intensity = 0.95; Wt.hemi.color.set("#ffc8a0"); };
const lauf = (t, ph = 0, s = 6) => Math.sin(t * s + ph);                     // Hilfe für Arm-/Kopfbewegungen
const zaehler = (wert, farbe = null) => { Z_.zaehler = { wert, farbe: farbe ?? (wert < 0 ? "rot" : "gruen"), vorzeichen: false }; };
const plus = (text, t0, farbe = "gruen") => { Z_.plus = { text, t0, farbe }; };
const kz = (wer, text, farbe = "#4ef07a", groesse = 1) => Al.kopfzahl(wer, text, { farbe, groesse });
const ROT = "#ff4a4a";

// ---------- Unsere Bäckerei „SONNE“ (Hauptstraße links, gegenüber dem Platz) ----------
// Das erste Haus der linken Reihe ab z = 6 wird ausgeblendet und durch unsere Bäckerei ersetzt (gleiche Breite).
const BAK = (() => { const kand = DG.children.filter(c => c.position && Math.abs(c.position.x + 16.2) < 0.5 && c.position.z > 6 && c.position.z < 30).sort((a, b) => a.position.z - b.position.z);
  const alt = kand[0]; const z = alt ? alt.position.z : 13, b = Math.max(10, 2 * (z - 6)); if (alt) alt.visible = false;
  const h = O.reihenhaus({ wand: "#f6dc8a", stock: 3, breite: b, tiefe: 12, laden: "BÄCKEREI SONNE", markise: ["#ffffff", "#e8a020"], tuer: "#c83a3a", dach: "giebel", saat: 77 });
  h.position.set(-16.2, 0.05, z); h.rotation.y = Math.PI / 2; DG.add(h); return { h, z, b, front: -10.2 }; })();
const BZ = BAK.z;                                     // Mitte der Bäckerei entlang der Straße
const VOR = (x, y, z) => P(BAK.front + x, y, BZ + z);  // vor unserer Bäckerei: x > 0 = Richtung Straße
// Rückwärts-Uhr an der Ladentür (rechts neben der Tür), zeigt hh:mm:ss bis Sonntag 18:00
const UHR = Al.leinwand(2.6, 1.1, { px: 512, leuchtet: true, hell: 1.25 }); UHR.position.copy(VOR(0.28, 4.6, 2.6)); UHR.rotation.y = Math.PI / 2; Wt.scene.add(UHR); UHR.visible = false;
const UHR_K = box(2.9, 1.4, 0.2, std({ color: "#2a2a30", roughness: 0.4, metalness: 0.4 })); UHR_K.position.copy(VOR(0.16, 4.6, 2.6)); UHR_K.rotation.y = Math.PI / 2; Wt.scene.add(UHR_K); UHR_K.visible = false;
const rest = (h, m = 0, s = 0) => h * 3600 + m * 60 + s;
const uhrZeigen = (sek, rot = false) => { UHR.visible = UHR_K.visible = true; sek = Math.max(0, Math.round(sek)); const t = `${String(Math.floor(sek / 3600)).padStart(2, "0")}:${String(Math.floor(sek / 60) % 60).padStart(2, "0")}:${String(sek % 60).padStart(2, "0")}`;
  Al.schreibe(UHR, [t], { bg: "#0e0e10", fg: rot ? "#ff3a2a" : "#ffb02a", font: "700 150px 'DejaVu Sans Mono', monospace" }); };

// ---------- Bagger (gelb, Ketten, Arm mit Schaufel) ----------
const BAGGER = (() => { const g = new THREE.Group(); const gelb = new THREE.MeshPhysicalMaterial({ color: "#f2b81a", roughness: 0.35, clearcoat: 0.5 }), dunkel = std({ color: "#2a2a2e", roughness: 0.6 }), glas = new THREE.MeshPhysicalMaterial({ color: "#9ad0f0", roughness: 0.05, transparent: true, opacity: 0.5 });
  for (const s of [-1, 1]) { const k = box(1.4, 1.5, 7, dunkel); k.position.set(s * 2.0, 0.75, 0); g.add(k); for (let i = 0; i < 5; i++) { const r = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 1.45, 16), std({ color: "#5a5a60", metalness: 0.5, roughness: 0.4 })); r.rotation.z = Math.PI / 2; r.position.set(s * 2.0, 0.6, -2.8 + i * 1.4); g.add(r); } }
  const dreh = new THREE.Group(); dreh.position.y = 1.6; g.add(dreh);
  const rumpf = box(4.6, 2.2, 6, gelb); rumpf.position.set(0, 1.1, -0.6); dreh.add(rumpf);
  const kab = box(2.2, 2.6, 2.6, gelb); kab.position.set(-1.1, 3.5, 1.2); dreh.add(kab); const sch = box(2.0, 1.8, 0.1, glas); sch.position.set(-1.1, 3.7, 2.52); dreh.add(sch);
  const sch2 = box(0.1, 1.6, 2.2, glas); sch2.position.set(-2.22, 3.7, 1.2); dreh.add(sch2);
  const gegen = box(4.4, 1.6, 1.2, dunkel); gegen.position.set(0, 1.3, -3.6); dreh.add(gegen);
  const schild = Al.leinwand(3.6, 1.0, { px: 512 }); schild.position.set(0, 1.4, -4.22); schild.rotation.y = Math.PI; dreh.add(schild); Al.schreibe(schild, ["GRAU BAU"], { bg: "#2a2a30", fg: "#f2b81a", font: "900 150px 'Inter Display', sans-serif" });
  const arm1 = new THREE.Group(); arm1.position.set(1.0, 2.2, 1.6); dreh.add(arm1); const a1 = box(0.9, 0.9, 7.5, gelb); a1.position.z = 3.6; arm1.add(a1);
  const arm2 = new THREE.Group(); arm2.position.z = 7.3; arm1.add(arm2); const a2 = box(0.7, 0.7, 5, gelb); a2.position.z = 2.4; arm2.add(a2);
  const schau = new THREE.Group(); schau.position.z = 4.9; arm2.add(schau); const sb = box(2.2, 0.2, 1.6, dunkel); sb.position.set(0, -0.9, 0.6); schau.add(sb); const sr = box(2.2, 1.6, 0.2, dunkel); sr.position.set(0, -0.2, 0); schau.add(sr);
  for (let i = 0; i < 5; i++) { const z = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.5, 6), dunkel); z.rotation.x = Math.PI / 2; z.position.set(-0.9 + i * 0.45, -0.9, 1.5); schau.add(z); }
  g.userData = { dreh, arm1, arm2, schau }; g.visible = false; g.scale.setScalar(1.9); DG.add(g);
  // stellung(h 0…1): 0 = Arm unten/eingeklappt, 1 = Schaufel hoch über dem Dach
  g.userData.stellung = (h) => { arm1.rotation.x = lerp(-0.05, -0.95, h); arm2.rotation.x = lerp(1.5, 0.6, h); schau.rotation.x = lerp(0.6, -0.4, h); };
  g.userData.stellung(0); return g; })();
const baggerSetzen = (x, z, ry, h = 0) =>   /* x, z lokal im Buntdorf */ { BAGGER.visible = true; BAGGER.position.set(x, 0.05, z); BAGGER.scale.setScalar(1.9); BAGGER.rotation.y = ry; BAGGER.userData.stellung(h); };

// ---------- Weitere Requisiten ----------
const limo = O.limousine({ farbe: "#141418" }); Wt.scene.add(limo); limo.visible = false;
const limoSetzen = (p, ry) => { limo.visible = true; limo.position.copy(p); limo.rotation.y = ry; };
// Witzebuch (dick, rot, Goldschrift, Stempel)
const BUCH = new THREE.Group(); { const k = box(1.5, 0.45, 2.0, std({ color: "#a8222a", roughness: 0.6 })); BUCH.add(k); const s = box(1.45, 0.4, 1.95, std({ color: "#f4ecd8" })); s.position.x = 0.04; BUCH.add(s);
  const d = Al.leinwand(1.45, 1.95, { px: 512 }); d.rotation.x = -Math.PI / 2; d.position.y = 0.232; BUCH.add(d);
  d.userData.zeichne((x, w, h) => { x.fillStyle = "#a8222a"; x.fillRect(0, 0, w, h); x.strokeStyle = "#e8c050"; x.lineWidth = 10; x.strokeRect(20, 20, w - 40, h - 40); x.fillStyle = "#e8c050"; x.textAlign = "center"; x.font = "900 74px 'Inter Display', sans-serif";
    x.fillText(B.T({ de: "WITZE", en: "JOKES" }), w / 2, h * 0.3); x.font = "700 40px 'Inter Display', sans-serif"; x.fillText(B.T({ de: "ALLE 12.480", en: "ALL 12,480" }), w / 2, h * 0.42);
    x.save(); x.translate(w / 2, h * 0.7); x.rotate(-0.25); x.strokeStyle = "#5a5e66"; x.lineWidth = 12; x.strokeRect(-190, -60, 380, 120); x.fillStyle = "#5a5e66"; x.font = "900 52px 'Inter Display', sans-serif"; x.fillText(B.T({ de: "EIGENTUM", en: "PROPERTY" }), 0, -6); x.fillText("GRAU", 0, 46); x.restore(); }, "buch"); }
Wt.scene.add(BUCH); BUCH.visible = false;
const buchIn = (f, rechts = true) => { BUCH.visible = true; const h = Fg.handPos(f, rechts); BUCH.position.copy(h).add(V(0, 0.4, 0)); BUCH.rotation.set(Math.PI / 2 - 0.15, f.rotation.y, 0, "YXZ"); BUCH.scale.setScalar(f.scale.y); };
// Einkaufswagen mit Sahnetorten
const WAGEN = O.einkaufswagen({ voll: false }); { for (let i = 0; i < 6; i++) { const tt = O.torte({ text: "", farbe: ["#f8c8d8", "#fff4e0", "#c8e8f8"][i % 3], stufen: 1 + (i % 2) }); tt.scale.setScalar(0.42); tt.position.set(i % 2 ? 0.45 : -0.45, 1.7 + Math.floor(i / 2) * 0.05, -1.0 + Math.floor(i / 2) * 1.0); WAGEN.add(tt); }
  for (let i = 0; i < 4; i++) { const tt = O.torte({ text: "", farbe: ["#fff4e0", "#f8c8d8"][i % 2], stufen: 1 }); tt.scale.setScalar(0.4); tt.position.set(i % 2 ? 0.4 : -0.4, 2.15, -0.6 + Math.floor(i / 2) * 1.2); WAGEN.add(tt); } }
Wt.scene.add(WAGEN); WAGEN.visible = false;
// Gemüsestand (fliegt auseinander: einzelne Kisten mit Gemüse kippen)
const GSTAND = O.marktstand({ name: "GEMÜSE", markise: ["#ffffff", "#4ab84a"], ware: "gemuese", breite: 5.6 }); DG.add(GSTAND); GSTAND.visible = false;
const GFLUG = Array.from({ length: 14 }, (_, i) => { const g = O.gemuese({ art: ["karotte", "tomate", "brokkoli", "gurke"][i % 4], saat: i + 3 }); g.scale.setScalar(1.3); Wt.scene.add(g); g.visible = false; return g; });
// Sahne-Kleckse (weiß, auf Figuren/Boden)
const SAHNE = Array.from({ length: 16 }, (_, i) => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.3 + (i % 3) * 0.08, 14, 10), new THREE.MeshPhysicalMaterial({ color: "#fffdf6", roughness: 0.35, clearcoat: 0.4 })); m.scale.y = 0.55; Wt.scene.add(m); m.visible = false; return m; });
const sahneAuf = (f, n0, n, dy = 0) => { const k = Fg.kopfPos(f); for (let i = 0; i < n; i++) { const s = SAHNE[n0 + i]; s.visible = true; const a = i * 2.1; s.position.set(k.x + Math.cos(a) * 0.35 * f.scale.y, k.y + 0.55 * f.scale.y - i * 0.18 + dy, k.z + Math.sin(a) * 0.3 * f.scale.y); s.scale.set(f.scale.y, f.scale.y * 0.5, f.scale.y); } };
// Hund im Hamburger-Kostüm (Brötchenhälften oben und unten, Salatblatt)
const HUND = O.hund({ fell: "#c8864a", groesse: 1 }); { const bun = new THREE.MeshPhysicalMaterial({ color: "#e0a050", roughness: 0.5, clearcoat: 0.3 }); const o = new THREE.Mesh(new THREE.SphereGeometry(1.0, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), bun); o.scale.set(0.95, 0.55, 1.4); o.position.set(0, 1.62, 0); HUND.add(o);
  for (let i = 0; i < 9; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.06, 6, 4), std({ color: "#fff4d0" })); s.position.set(Math.cos(i * 2.4) * 0.5, 2.1 + (i % 3) * 0.05, Math.sin(i * 2.4) * 0.7); HUND.add(s); }
  const salat = new THREE.Mesh(new THREE.CylinderGeometry(1.05, 1.05, 0.08, 18), std({ color: "#5ac83a" })); salat.scale.z = 1.4; salat.position.y = 1.62; HUND.add(salat);
  const kaese = box(1.9, 0.07, 2.6, std({ color: "#f2c21a" })); kaese.position.y = 1.66; kaese.rotation.y = 0.4; HUND.add(kaese);
  const u = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 0.95, 0.35, 20), bun); u.scale.z = 1.4; u.position.y = 0.72; HUND.add(u); }
Wt.scene.add(HUND); HUND.visible = false;
const hundSetzen = (p, ry, t, renn = 0) => { HUND.visible = true; HUND.position.copy(p).add(V(0, renn ? 0.15 * Math.abs(Math.sin(t * 9)) : 0, 0)); HUND.rotation.y = ry; if (HUND.userData.schwanz) HUND.userData.schwanz.rotation.z = Math.sin(t * 10) * 0.5; };
const nase = new THREE.Mesh(new THREE.SphereGeometry(0.22, 14, 10), new THREE.MeshPhysicalMaterial({ color: "#e81a1a", roughness: 0.25, clearcoat: 1 })); Wt.scene.add(nase); nase.visible = false;   // Clownsnase im Maul
// Brote an Luftballons
const BROTE = Array.from({ length: 10 }, (_, i) => { const g = new THREE.Group(); const b = new THREE.Mesh(new THREE.CapsuleGeometry(0.32, 0.9, 6, 12), new THREE.MeshPhysicalMaterial({ color: "#c8843a", roughness: 0.6, clearcoat: 0.2 })); b.rotation.z = Math.PI / 2; g.add(b);
  for (let k = 0; k < 3; k++) { const r = box(0.06, 0.05, 0.5, std({ color: "#f0d090" })); r.position.set(-0.35 + k * 0.35, 0.3, 0); r.rotation.y = 0.5; g.add(r); }
  const sch = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 2.4, 4), std({ color: "#f4f4f4" })); sch.position.y = 1.5; g.add(sch);
  const bal = new THREE.Mesh(new THREE.SphereGeometry(0.62, 18, 14), new THREE.MeshPhysicalMaterial({ color: ["#e83a3a", "#3a8ae8", "#f2c21a", "#3ab85a", "#e85aa8"][i % 5], roughness: 0.2, clearcoat: 1 })); bal.scale.y = 1.2; bal.position.y = 3.2; g.add(bal);
  Wt.scene.add(g); g.visible = false; return g; });
// Grimassen-Brötchen (Brötchen mit Gesicht)
const grimasse = (x, w, h) => { x.fillStyle = "#d8944a"; x.fillRect(0, 0, w, h); x.fillStyle = "#3a1a08"; x.beginPath(); x.arc(w * 0.33, h * 0.38, w * 0.08, 0, 7); x.arc(w * 0.67, h * 0.38, w * 0.08, 0, 7); x.fill();
  x.lineWidth = w * 0.06; x.strokeStyle = "#3a1a08"; x.beginPath(); x.arc(w / 2, h * 0.52, w * 0.24, 0.15, Math.PI - 0.15); x.stroke(); x.fillStyle = "#e85a6a"; x.beginPath(); x.ellipse(w / 2, h * 0.78, w * 0.1, h * 0.1, 0, 0, 7); x.fill(); };
const GRIM = Array.from({ length: 12 }, (_, i) => { const g = new THREE.Group(); const k = new THREE.Mesh(new THREE.SphereGeometry(0.42, 20, 14), new THREE.MeshPhysicalMaterial({ color: "#d8944a", roughness: 0.6, clearcoat: 0.2 })); k.scale.y = 0.72; g.add(k);
  const ge = Al.leinwand(0.5, 0.5, { px: 128 }); ge.position.set(0, 0.04, 0.4); ge.userData.zeichne(grimasse, "g"); ge.material.transparent = true; g.add(ge); Wt.scene.add(g); g.visible = false; return g; });

// ---------- Bäckerei innen (Laden vorn, Backstube hinten), bei (2600, 0, 2600) ----------
// 20 × 14 × 7. Laden: Theke quer (z 1), Regale an der Rückwand voller Brote, Schaufenster vorn (z +7). Backstube: rechts (x > 4) mit Ofen und Teigtisch.
const kasten = (x, z, Bw, T, H, wand, boden) => { const g = new THREE.Group(); g.position.set(x, 0, z); Wt.scene.add(g);
  const m = (c, r = 0.8) => typeof c === "string" ? std({ color: c, roughness: r }) : c;
  const bo = box(Bw, 0.2, T, m(boden, 0.6)); bo.position.y = -0.1; g.add(bo); const de = box(Bw, 0.2, T, m("#f2eee6")); de.position.y = H + 0.1; g.add(de);
  for (const [w, d, px, pz] of [[Bw, 0.3, 0, -T / 2], [0.3, T, -Bw / 2, 0], [0.3, T, Bw / 2, 0]]) { const wd = box(w, H, d, m(wand, 0.85)); wd.position.set(px, H / 2, pz); g.add(wd); }
  const R = { g, B: Bw, T, H }; R.pos = (a, y, b) => V(x + a, y, z + b); R.lampe = V(x, H - 1, z); return R; };
const kachel = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"); x.fillStyle = "#f4ead8"; x.fillRect(0, 0, 256, 256); x.strokeStyle = "#d8c8a8"; x.lineWidth = 4; for (let i = 0; i <= 4; i++) { x.beginPath(); x.moveTo(i * 64, 0); x.lineTo(i * 64, 256); x.moveTo(0, i * 64); x.lineTo(256, i * 64); x.stroke(); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(5, 2); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const LA = kasten(2600, 2600, 20, 14, 7, std({ map: kachel, roughness: 0.7 }), "#c8925a");
{ const g = LA.g; const holz = std({ color: "#a8703a", roughness: 0.6 }), glasM = new THREE.MeshPhysicalMaterial({ color: "#e8f4ff", roughness: 0.05, transparent: true, opacity: 0.25 });
  // Vorderwand mit großem Schaufenster und Tür (z = +7), dahinter die Straße als helles Bild
  for (const [w, x] of [[2, -9], [3, 1.5], [2, 9]]) { const wd = box(w, 7, 0.3, std({ color: "#f6dc8a", roughness: 0.8 })); wd.position.set(x, 3.5, 7); g.add(wd); }
  const ob = box(20, 1.4, 0.3, std({ color: "#f6dc8a" })); ob.position.set(0, 6.3, 7); g.add(ob); const ub = box(20, 1.0, 0.3, std({ color: "#f6dc8a" })); ub.position.set(0, 0.5, 7); g.add(ub);
  const draussen = Al.leinwand(30, 9, { px: 1024 }); draussen.position.set(0, 4, 9.5); draussen.rotation.y = Math.PI; g.add(draussen);
  draussen.userData.zeichne((x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#9ad0f8"); gr.addColorStop(0.55, "#d8eefa"); gr.addColorStop(0.56, "#c8c2b8"); gr.addColorStop(1, "#a8a29a"); x.fillStyle = gr; x.fillRect(0, 0, w, h);
    const F = ["#9ad8c8", "#a8cff0", "#f4b8c4", "#c8b8ec", "#b8e4a8"]; for (let i = 0; i < 8; i++) { x.fillStyle = F[i % 5]; x.fillRect(i * 130, h * 0.12, 120, h * 0.45); x.fillStyle = "#ffffff"; for (let k = 0; k < 6; k++) x.fillRect(i * 130 + 14 + (k % 2) * 52, h * 0.18 + Math.floor(k / 2) * 52, 38, 34); } }, "d");
  for (const [w, x] of [[5.5, -5.25], [5.5, 5.25]]) { const gl = box(w, 4.9, 0.08, glasM); gl.position.set(x, 3.45, 7); g.add(gl); }
  const theke = box(12, 2.4, 1.6, holz); theke.position.set(-2, 1.2, 1.2); g.add(theke); const glTheke = box(12, 1.0, 1.4, glasM); glTheke.position.set(-2, 2.9, 1.2); g.add(glTheke);
  const kasse = O.fernseher ? null : null;
  for (let i = 0; i < 3; i++) { const r = O.regal({ farbe: "#a8703a", boeden: 4, saat: i + 3 }); r.position.set(-7 + i * 4, 0, -6.4); g.add(r); }
  // Brote in den Regalen und in der Glastheke
  const bm = new THREE.MeshPhysicalMaterial({ color: "#c8843a", roughness: 0.6, clearcoat: 0.2 }), bm2 = new THREE.MeshPhysicalMaterial({ color: "#a8642a", roughness: 0.6 });
  for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) for (let k = 0; k < 4; k++) { const b = new THREE.Mesh(new THREE.CapsuleGeometry(0.22, 0.45, 4, 10), (i + j + k) % 2 ? bm : bm2); b.rotation.z = Math.PI / 2; b.position.set(-8.1 + i * 4 + k * 0.62, 0.95 + j * 1.15, -6.3); g.add(b); }
  for (let k = 0; k < 14; k++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.28, 14, 10), k % 2 ? bm : bm2); b.scale.y = 0.7; b.position.set(-7.4 + k * 0.78, 2.55, 1.2); g.add(b); }
  // Backstube rechts: Durchgang, großer Ofen, Teigtisch mit Teig
  const tr = box(0.3, 7, 8, std({ map: kachel, roughness: 0.7 })); tr.position.set(4.5, 3.5, -3); g.add(tr);
  const ofen = box(4, 5, 2, std({ color: "#8a8e96", metalness: 0.5, roughness: 0.35 })); ofen.position.set(7.6, 2.5, -5.8); g.add(ofen);
  for (let i = 0; i < 3; i++) { const k = box(3.4, 1.1, 0.1, std({ color: "#2a2a2e", roughness: 0.3 })); k.position.set(7.6, 1.0 + i * 1.5, -4.75); g.add(k); const gl = box(3.0, 0.7, 0.05, new THREE.MeshBasicMaterial({ color: new THREE.Color(1.6, 0.8, 0.3) })); gl.position.set(7.6, 1.0 + i * 1.5, -4.72); g.add(gl); }
  const tt = box(5, 0.3, 2.6, std({ color: "#e8d8b8", roughness: 0.8 })); tt.position.set(7.2, 2.4, -0.6); g.add(tt); for (const [x, z] of [[5, -1.6], [9.4, -1.6], [5, 0.4], [9.4, 0.4]]) { const b = box(0.25, 2.3, 0.25, holz); b.position.set(x, 1.15, z); g.add(b); }
  const mehl = box(0.9, 1.2, 0.6, std({ color: "#f4f0e6", roughness: 0.95 })); mehl.position.set(9.3, 0.6, 2.6); g.add(mehl); }
const TEIG = new THREE.Mesh(new THREE.SphereGeometry(0.9, 22, 14), std({ color: "#f4e8d0", roughness: 0.85 })); TEIG.scale.y = 0.45; TEIG.position.copy(LA.pos(7.2, 2.72, -0.6)); Wt.scene.add(TEIG);
const laden = (st = 16) => { Al.raumlicht(LA, st, "#fff0d8"); RAUM_L(); };
// Holzkiste, altes Furzkissen (rot, Flicken), Foto
const KISTE = new THREE.Group(); { const h = std({ color: "#8a5a32", roughness: 0.75 }); const u = box(2.4, 0.9, 1.6, h); u.position.y = 0.45; KISTE.add(u); const d = box(2.5, 0.15, 1.7, h); d.position.set(0, 0.98, 0); KISTE.add(d); KISTE.userData.deckel = d; }
Wt.scene.add(KISTE); KISTE.visible = false;
const kissenGeo = new THREE.SphereGeometry(1, 28, 18); const kissenMat = new THREE.MeshPhysicalMaterial({ color: "#d8222a", roughness: 0.35, clearcoat: 0.5 });
const kissen = (r = 0.55) => { const g = new THREE.Group(); const k = new THREE.Mesh(kissenGeo, kissenMat); k.scale.set(r, r * 0.32, r); g.add(k); const v = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.16, r * 0.24, r * 0.55, 14), kissenMat); v.rotation.x = Math.PI / 2; v.position.set(0, 0, r * 1.1); g.add(v); g.userData.k = k; return g; };
const KISSEN = kissen(0.55); { const f = box(0.35, 0.05, 0.3, std({ color: "#3a6ac8", roughness: 0.9 })); f.position.set(0.2, 0.18, -0.1); KISSEN.add(f); } Wt.scene.add(KISSEN); KISSEN.visible = false;
const FOTO = Al.leinwand(1.3, 0.95, { px: 512 }); Wt.scene.add(FOTO); FOTO.visible = false;
FOTO.userData.zeichne((x, w, h) => { x.fillStyle = "#e8dcc0"; x.fillRect(0, 0, w, h); x.fillStyle = "#b8a888"; x.fillRect(24, 24, w - 48, h - 48); x.fillStyle = "#d8c8a0"; x.fillRect(24, h * 0.62, w - 48, h * 0.38 - 24);
  const kind = (cx, hut) => { x.fillStyle = "#4a3a2a"; x.fillRect(cx - 40, h * 0.42, 80, 110); x.fillStyle = "#e8c8a8"; x.fillRect(cx - 34, h * 0.2, 68, 66); x.fillStyle = "#2a1a10"; x.fillRect(cx - 14, h * 0.27, 8, 10); x.fillRect(cx + 8, h * 0.27, 8, 10);
    x.fillStyle = "#2a1a10"; x.fillRect(cx - 16, h * 0.34, 32, 7); x.fillStyle = "#e8c8a8"; x.fillRect(cx - 4, h * 0.34, 8, 7); if (hut) { x.fillStyle = "#3a3a40"; x.fillRect(cx - 46, h * 0.18, 92, 10); x.fillRect(cx - 28, h * 0.04, 56, 52); } else { x.fillStyle = "#6a4a2a"; x.fillRect(cx - 36, h * 0.17, 72, 16); } };
  kind(w * 0.38, false); kind(w * 0.62, true); x.fillStyle = "#4a3a2a"; x.fillRect(w * 0.38 + 30, h * 0.46, w * 0.24 - 60, 22);
  x.fillStyle = "rgba(90,60,30,0.25)"; x.fillRect(0, 0, w, h); }, "foto");
// Hüpfburg (bunt, Türme) und Riesenfurzkissen (5 m)
const HUEPF = new THREE.Group(); { const m = (c) => new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.4, clearcoat: 0.3 }); const b = box(7, 1.6, 6, m("#3a8ae8")); b.position.y = 0.8; HUEPF.add(b);
  for (const [x, z] of [[-3.2, -2.7], [3.2, -2.7], [-3.2, 2.7], [3.2, 2.7]]) { const tu = new THREE.Mesh(new THREE.CylinderGeometry(0.6, 0.6, 4.6, 16), m("#f2c21a")); tu.position.set(x, 2.3, z); HUEPF.add(tu); const ku = new THREE.Mesh(new THREE.SphereGeometry(0.75, 16, 12), m("#e83a3a")); ku.position.set(x, 4.8, z); HUEPF.add(ku); }
  for (const z of [-2.85, 2.85]) { const w = box(5.6, 2.6, 0.5, m("#e83a3a")); w.position.set(0, 2.9, z); HUEPF.add(w); } }
DG.add(HUEPF); HUEPF.visible = false;
const RIESE = kissen(2.6); DG.add(RIESE); RIESE.visible = false;
// riese(p, ry, platt 0…1): platt = wie weit die Luft raus ist (Opa sitzt drauf)
const riese = (p, ry, platt = 0, farbe = null) => { RIESE.visible = true; RIESE.position.copy(p); RIESE.rotation.set(0, ry, 0); RIESE.userData.k.scale.set(2.6 * (1 + 0.12 * platt), 2.6 * 0.42 * (1 - 0.55 * platt), 2.6 * (1 + 0.12 * platt)); kissenMat.color.set(farbe ?? "#d8222a"); };
// Bühne auf dem Platz (bei x 58, Front zur Straße = −x), Banner „LACH-SHOW“, Konfetti-Kanone
const BUEHNE = new THREE.Group(); { const pl = box(10, 1.6, 14, std({ color: "#6a3a22", roughness: 0.6 })); pl.position.y = 0.8; BUEHNE.add(pl);
  const rw = box(0.4, 8, 14, std({ color: "#a8222a", roughness: 0.8 })); rw.position.set(4.8, 4, 0); BUEHNE.add(rw);
  for (const z of [-6.8, 6.8]) { const ma = box(0.5, 9, 0.5, std({ color: "#2a2a30" })); ma.position.set(-4.8, 4.5, z); BUEHNE.add(ma); }
  const ban = Al.leinwand(13, 2.2, { px: 1024 }); ban.position.set(-4.85, 8.2, 0); ban.rotation.y = -Math.PI / 2; BUEHNE.add(ban); Al.schreibe(ban, B.T({ de: ["LACH-SHOW"], en: ["LAUGH SHOW"] }), { bg: "#f2c21a", fg: "#c83a3a", font: "900 200px 'Inter Display', sans-serif" });
  for (let i = 0; i < 12; i++) { const l = new THREE.Mesh(new THREE.SphereGeometry(0.16, 8, 6), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 2.0, 1.0) })); l.position.set(-4.85, 7.0, -6 + i * 1.1); BUEHNE.add(l); }
  const stuhl = O.stuhl ? O.stuhl() : box(1, 2, 1, std({ color: "#5a3a22" })); stuhl.position.set(0, 1.6, 4.5); stuhl.rotation.y = -Math.PI / 2; BUEHNE.add(stuhl); BUEHNE.userData.stuhl = stuhl; }
BUEHNE.position.set(58, 0.28, 0); DG.add(BUEHNE); BUEHNE.visible = false;
const BUE = (x, y, z) => P(58 + x, 0.28 + 1.6 + y, z);       // auf der Bühne (y über der Bühnenfläche)
const KANONE = new THREE.Group(); { const of = box(2.4, 2.0, 2.0, std({ color: "#c8ccd4", metalness: 0.5, roughness: 0.35 })); of.position.y = 1.4; KANONE.add(of); const tu = box(2.0, 1.2, 0.1, std({ color: "#2a2a2e" })); tu.position.set(0, 1.4, 1.02); KANONE.add(tu);
  const rohr = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.6, 3.2, 18), new THREE.MeshPhysicalMaterial({ color: "#e8603a", roughness: 0.3, clearcoat: 0.6 })); rohr.rotation.x = -0.9; rohr.position.set(0, 3.2, -0.6); KANONE.add(rohr);
  for (const [x, z] of [[-1, -0.8], [1, -0.8], [-1, 0.8], [1, 0.8]]) { const r = new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.35, 0.2, 14), std({ color: "#1a1a1e" })); r.rotation.z = Math.PI / 2; r.position.set(x * 1.1, 0.35, z); KANONE.add(r); }
  const sack = new THREE.Mesh(new THREE.SphereGeometry(0.7, 14, 10), std({ color: "#c8a878", roughness: 0.95 })); sack.scale.set(0.8, 1.1, 0.7); sack.position.set(1.8, 0.75, 0.3); KANONE.add(sack); KANONE.userData.sack = sack;
  const decke = box(2.8, 0.1, 2.4, std({ color: "#6a5a8a", roughness: 0.95 })); decke.position.set(0, 2.45, 0); KANONE.add(decke); KANONE.userData.decke = decke; }
DG.add(KANONE); KANONE.visible = false;
// Zwiebelwolke / Konfetti: 600 Teilchen (Instanzen), fallen aus der Kanone über die Menge
const WOLKE_N = 700; const WOLKE = new THREE.InstancedMesh(new THREE.SphereGeometry(0.22, 6, 5), new THREE.MeshStandardMaterial({ color: "#e8dcb8", roughness: 1, transparent: true, opacity: 0.85, depthWrite: false }), WOLKE_N); WOLKE.frustumCulled = false; Wt.scene.add(WOLKE);
const wolD = []; { const r = zuf(57); for (let i = 0; i < WOLKE_N; i++) wolD.push([r(), r(), r(), r()]); }
const wolke = (t, t0, an, ursprung) => { const m = new THREE.Matrix4(); for (let i = 0; i < WOLKE_N; i++) { const [a, b, c, d] = wolD[i]; const dt = t - t0 - d * 0.4;
    if (!an || dt < 0) { WOLKE.setMatrixAt(i, nul4); continue; } const u = Math.min(1, dt / 1.3); const x = ursprung.x - (6 + a * 34) * ease(u), z = ursprung.z + (b - 0.5) * 40 * ease(u), y = Math.max(0.3, ursprung.y + 9 * Math.sin(Math.PI * Math.min(1, u * 1.1)) - Math.max(0, dt - 1.3) * 1.2 - c * 3);
    const s = 0.8 + c * 1.6 + Math.min(2, dt * 0.6); m.makeScale(s, s, s); m.setPosition(x, y, z); WOLKE.setMatrixAt(i, m); } WOLKE.instanceMatrix.needsUpdate = true; };
// Videowand (Livestream) auf dem Platz
const VW = Al.leinwand(16, 9, { px: 1024, leuchtet: true, hell: 1.15 }); VW.position.copy(P(36, 11, -22.6)); Wt.scene.add(VW); VW.visible = false;
const VW_G = new THREE.Group(); { const r = box(17, 10, 0.6, std({ color: "#1a1a1e" })); r.position.set(0, 0, -0.35); VW_G.add(r); for (const x of [-6, 6]) { const s = box(0.6, 6, 0.6, std({ color: "#3a3a40" })); s.position.set(x, -8, -0.4); VW_G.add(s); } }
VW_G.position.copy(VW.position); Wt.scene.add(VW_G); VW_G.visible = false;
const vwZeichnen = (zuschauer, plusWert = null) => { VW.visible = VW_G.visible = true; const key = Math.round(zuschauer / 1000) + ":" + plusWert; VW.userData.zeichne((x, w, h) => {
  x.fillStyle = "#f2dc8a"; x.fillRect(0, 0, w, h); x.fillStyle = "#9ad0f8"; x.fillRect(0, 0, w, h * 0.45); x.fillStyle = "#e8a020"; x.fillRect(w * 0.25, h * 0.2, w * 0.5, h * 0.6);
  x.fillStyle = "#c83a3a"; x.fillRect(w * 0.42, h * 0.5, w * 0.16, h * 0.3); x.fillStyle = "#ffffff"; x.font = "900 54px 'Inter Display', sans-serif"; x.textAlign = "center"; x.fillText("SONNE", w / 2, h * 0.32);
  x.fillStyle = "#e81a1a"; x.beginPath(); x.roundRect(30, 26, 170, 66, 12); x.fill(); x.fillStyle = "#fff"; x.font = "900 46px 'Inter Display', sans-serif"; x.textAlign = "left"; x.fillText("● LIVE", 44, 76);
  x.fillStyle = "rgba(0,0,0,0.6)"; x.beginPath(); x.roundRect(w - 420, 26, 390, 66, 12); x.fill(); x.fillStyle = "#fff"; x.textAlign = "right"; x.fillText("👁 " + B.euro(zuschauer, false), w - 50, 76);
  if (plusWert) { x.fillStyle = "#4ef07a"; x.font = "900 120px 'Inter Display', sans-serif"; x.textAlign = "center"; x.fillText(plusWert, w / 2, h * 0.95); } }, key); };

// ---------- Große Menge (Instanzen, billig, flackerfrei) auf Platz und Hauptstraße ----------
const MP = []; { const r = zuf(21); const frei = (x, z) => { if (Math.hypot(x - 38, z) < 7.5) return false; for (const [bx, bz] of [[20, -18], [56, -18], [20, 18], [56, 18]]) if (Math.hypot(x - bx, z - bz) < 3.2) return false;
    for (const [bx, bz] of [[30, -14], [46, -14], [30, 14], [46, 14]]) if (Math.abs(x - bx) < 2.4 && Math.abs(z - bz) < 1.4) return false; if (x > 52 && Math.abs(z) < 8) return false; if (x < 14 && (Math.abs(z - BZ) < 12)) return false; return true; };
  let n = 0; while (MP.length < 2400 && n < 60000) { n++; const strasse = r() < 0.35; const x = strasse ? -5 + r() * 18 : 15 + r() * 46, z = strasse ? -150 + r() * 300 : -23 + r() * 46; if (!frei(x, z)) continue;
    if (MP.some(p => Math.abs(p.x - x) < 2.1 && Math.abs(p.z - z) < 2.1)) continue; MP.push({ x, z, ry: Math.atan2(58 - x, 0 - z) + (r() - 0.5) * 0.9, s: 0.82 + r() * 0.26, ph: r() * 6, c: Math.floor(r() * 10), h: Math.floor(r() * 6), b: Math.floor(r() * 5), art: Math.floor(r() * 4) }); } }
const MASSE = (() => { const g = new THREE.Group(); DG.add(g); g.visible = false; const N = MP.length;
  const geo = (w, h, d, x, y, z) => new THREE.BoxGeometry(w, h, d).translate(x, y, z);
  const mk = (geom) => { const im = new THREE.InstancedMesh(geom, new THREE.MeshPhysicalMaterial({ color: "#ffffff", roughness: 0.45, clearcoat: 0.4 }), N); im.frustumCulled = false; g.add(im); return im; };
  const hemdT = ["#c83a3a", "#3a6ac8", "#e8c040", "#4a9a5a", "#8a4ac8", "#e87a2a", "#f0f0f0", "#2a2a30", "#3aa0a0", "#c85a8a"], hautT = ["#f2cfa8", "#e0a878", "#c88a5a", "#9a6038", "#6a4028", "#f2d0b0"];
  const W = { k: mk(geo(2, 2, 1, 0, 2.95, 0)), aL: mk(geo(0.96, 1.5, 0.96, -1.5, 3.15, 0)), aR: mk(geo(0.96, 1.5, 0.96, 1.5, 3.15, 0)), h: mk(geo(1.25, 1.2, 1.25, 0, 4.62, 0)),
    haar: mk(geo(1.36, 0.5, 1.36, 0, 5.3, 0)), bL: mk(geo(0.96, 1.95, 0.96, -0.5, -0.98, 0)), bR: mk(geo(0.96, 1.95, 0.96, 0.5, -0.98, 0)) };
  MP.forEach((p, i) => { const c = new THREE.Color(hemdT[p.c]); W.k.setColorAt(i, c); W.aL.setColorAt(i, c); W.aR.setColorAt(i, c); W.h.setColorAt(i, new THREE.Color(hautT[p.h]));
    W.haar.setColorAt(i, new THREE.Color(["#2a1a10", "#5a3a1a", "#1a1a1a", "#c8a050", "#8a8a8a"][p.b])); const hc = new THREE.Color(["#2a3a5a", "#3a3a3a", "#5a4a3a", "#1a1a22"][i % 4]); W.bL.setColorAt(i, hc); W.bR.setColorAt(i, hc); });
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = V(0, 0, 0), sc = V(1, 1, 1), A = new THREE.Matrix4(), T1 = new THREE.Matrix4(), T2 = new THREE.Matrix4();
  // setzen(t, {anteil, modus, ohne(x,z), blick(x,z)}): modus "stehen" | "lachen" (Arme hoch, hüpfen, je nach Art) | "weinen" (Hände vors Gesicht, Kopf runter) | "still"
  g.setzen = (t, o = {}) => { g.visible = true; const n = Math.round((o.anteil ?? 1) * N);
    MP.forEach((p, i) => { const mod = o.modusFn ? o.modusFn(p, i) : (o.modus ?? "stehen"); const weg = i >= n || (o.ohne && o.ohne(p.x, p.z)) || (o.weg && o.weg.has(i)); if (weg) { for (const k in W) W[k].setMatrixAt(i, nul4); return; }
      const P0 = V(p.x, 0, p.z); const ry = (o.blick ? Math.atan2(o.blick.x - p.x, o.blick.z - p.z) + (p.ph - 3) * 0.08 : p.ry) + (mod === "stehen" ? Math.sin(t * 0.7 + p.ph) * 0.12 : 0), s = 0.9 * p.s;
      const hu = mod === "lachen" && p.art < 2 ? 0.35 * Math.max(0, Math.sin(t * 6 + p.ph)) : 0, gebeugt = mod === "weinen" ? 0.35 : mod === "lachen" && p.art === 3 ? 0.3 * (0.5 + 0.5 * Math.sin(t * 5 + p.ph)) : 0;
      q.setFromEuler(e.set(gebeugt, ry, 0, "YXZ")); sc.setScalar(s); v.set(P0.x, hu, P0.z + 0); m.compose(v, q, sc); W.k.setMatrixAt(i, m); W.h.setMatrixAt(i, m); W.haar.setMatrixAt(i, m); W.bL.setMatrixAt(i, m); W.bR.setMatrixAt(i, m);
      let wink = 0; if (mod === "lachen") wink = p.art === 0 ? Math.PI * 0.95 : p.art === 1 ? Math.PI * (0.6 + 0.3 * Math.sin(t * 7 + p.ph)) : p.art === 2 ? 0.6 : 0.2; else if (mod === "weinen") wink = 2.5 + 0.1 * Math.sin(t * 3 + p.ph); else if (mod === "jubel") wink = Math.PI * 0.95;
      for (const [im, x0] of [[W.aL, -1.5], [W.aR, 1.5]]) { T1.makeTranslation(x0, 3.9, 0); A.makeRotationX(-wink); T2.makeTranslation(-x0, -3.9, 0); im.setMatrixAt(i, m.clone().multiply(T1).multiply(A).multiply(T2)); } });
    for (const k in W) { W[k].instanceMatrix.needsUpdate = true; if (W[k].instanceColor) W[k].instanceColor.needsUpdate = true; } };
  return g; })();
// Wer zwischen Kamera und Motiv steht (oder direkt vor der Kamera), bleibt die GANZE Einstellung weg (Kamera an 5 Zeitpunkten geprüft) – kein Auftauchen/Verschwinden
const MV = new Map(); const shotIdx = (t) => { const G = window.GRENZEN ?? []; const k = G.findIndex(b => t < b); return k < 0 ? G.length - 1 : k; };
const masse = (t, o = {}) => MASSE.setzen(t, { ...o, weg: MV.get(shotIdx(t)) });
const masseFrei = (t) => { if (!MASSE.visible) return; const k = shotIdx(t); if (MV.has(k)) return; const G = window.GRENZEN, von = k ? G[k - 1] : 0, bis = Math.min(G[k], DAUER);
  const segs = []; for (const qq of [0.01, 0.25, 0.5, 0.75, 0.99]) { const r = window.renderAt(von + (bis - von) * qq, true); segs.push([r.kam.clone(), r.ziel.clone()]); }
  const set = new Set(); const a = V(0, 0, 0), b = V(0, 0, 0), p = V(0, 0, 0), d = V(0, 0, 0), h = V(0, 0, 0);
  MP.forEach((m, i) => { for (const [kam, ziel] of segs) { const L = kam.distanceTo(ziel); a.copy(kam); b.copy(kam).lerp(ziel, Math.max(0, (L - 3.5) / L)); d.subVectors(b, a);
      for (const y of [1.2, 3.0, 4.8]) { p.copy(DG.position).add(V(m.x, y * m.s * 0.9, m.z)); const u = Math.max(0, Math.min(1, d.dot(h.subVectors(p, a)) / Math.max(1e-6, d.lengthSq())));
        const nah = a.clone().addScaledVector(d, u).distanceTo(p); if (nah < 2.2 + 0.05 * u * L || p.distanceTo(kam) < 6.5) { set.add(i); return; } } } });
  MV.set(k, set); window.renderAt(t); };
const menge = (dx, dz, o = {}) => { Z_.menge = { dx: P(dx, 0, dz).x, dz: P(dx, 0, dz).z, licht: o.licht ?? 1, armeHoch: o.arme ?? (() => 0), huepf: o.huepf ?? (() => 0), ohne: o.ohne }; };
const nicht = (p, r = 8) => (x, z) => Math.hypot(P(x, 0, z).x - p.x, P(x, 0, z).z - p.z) < r;     // MASSE: lokale Koordinaten

// ---------- Passanten-Hilfen (jede Nebenfigur mit eigener Tätigkeit, versetzte Phase) ----------
const pass = (i, p0, p1, t, dauer = 14, pose = {}) => { const f = PASS[i]; const u = ((t / dauer + i * 0.37) % 1); return geh(f, p0, p1, u, 0, 1, { ges: "froh", ...pose }); };
// Straßenleben vor der Bäckerei: 5 Passanten mit eigenen Tätigkeiten
const strassenleben = (t, ohne = []) => {
  if (!ohne.includes(0)) pass(0, P(8.5, 0.3, BZ - 30), P(8.5, 0.3, BZ + 30), t, 22);                                                                  // geht auf dem Gehweg gegenüber
  if (!ohne.includes(1)) stell(PASS[1], P(8.8, 0.3, BZ + 14), -Math.PI / 2, { ges: "reden", armR: 2.4, armRz: -0.2, kopfDreh: 0.3 * Math.sin(t * 0.8) });    // telefoniert
  if (!ohne.includes(2)) pass(2, P(-7.2, 0.3, BZ + 26), P(-7.2, 0.3, BZ - 26), t, 9, {}, true);                                                         // Kind rennt
  if (!ohne.includes(3)) stell(PASS[3], P(-7.6, 0.3, BZ - 14), Math.PI / 2, { ges: "froh", armL: 0.8 + 0.3 * Math.sin(t * 2), armR: 0.8 + 0.3 * Math.sin(t * 2 + 1), neig: 0.15 });   // gießt Blumen
  if (!ohne.includes(4)) pass(4, P(9.0, 0.3, BZ + 40), P(9.0, 0.3, BZ - 40), t, 26, { armR: 0.4 });                                                   // älterer Herr spaziert
};

// ---------- Zusätzliche kleine Requisiten ----------
// Geldscheine, die von mir zu Graus Limousine fliegen (47 Stück, Bogen)
const SCH_N = 47; const SCHEINE = new THREE.InstancedMesh(new THREE.PlaneGeometry(1.5, 0.75), new THREE.MeshStandardMaterial({ color: "#5ac878", roughness: 0.6, side: THREE.DoubleSide }), SCH_N); SCHEINE.frustumCulled = false; Wt.scene.add(SCHEINE);
const schD = []; { const r = zuf(5); for (let i = 0; i < SCH_N; i++) schD.push([r(), r(), r(), r()]); }
const scheine = (t, t0, von, nach, an = true) => { const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(); for (let i = 0; i < SCH_N; i++) { const [a, b, c, d] = schD[i]; const u = Math.min(1, Math.max(0, (t - t0 - a * 1.6) / 1.4));
    if (!an || u <= 0 || u >= 1) { SCHEINE.setMatrixAt(i, nul4); continue; } const p = lerpV(von, nach, easeIO(u)); p.y += Math.sin(Math.PI * u) * (3 + b * 3); p.x += (c - 0.5) * 2 * Math.sin(Math.PI * u); p.z += (d - 0.5) * 2 * Math.sin(Math.PI * u);
    q.setFromEuler(e.set(t * 3 + a * 6, t * 2 + b * 6, c * 3)); m.compose(p, q, V(1, 1, 1)); SCHEINE.setMatrixAt(i, m); } SCHEINE.instanceMatrix.needsUpdate = true; };
// Zwiebelringe an Bens Ohren
const RINGE = [-1, 1].map(sx => { const r = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.12, 10, 22), std({ color: "#f2e6b8", roughness: 0.8 })); r.position.set(sx * 0.82, -0.25, 0); r.rotation.y = Math.PI / 2; ben.userData.kopfG.add(r); r.visible = false; return r; });
// Zwiebelsack mit Aufschrift (neben der Kanone bzw. in Graus Hand)
const ZSACK = new THREE.Group(); { const s = new THREE.Mesh(new THREE.SphereGeometry(0.8, 16, 12), std({ color: "#c8a878", roughness: 0.95 })); s.scale.set(0.85, 1.15, 0.6); s.position.y = 0.9; ZSACK.add(s);
  const l = Al.leinwand(1.1, 0.8, { px: 256 }); l.position.set(0, 0.95, 0.5); ZSACK.add(l); Al.schreibe(l, B.T({ de: ["ZWIEBEL-", "PULVER", "20 KG"], en: ["ONION", "POWDER", "44 LB"] }), { bg: "#e8d8b0", fg: "#6a3a1a", font: "900 64px 'Inter Display', sans-serif" }); }
Wt.scene.add(ZSACK); ZSACK.visible = false;
// Vögel auf den Dächern (fliegen beim Pups auf)
const VOEGEL = Array.from({ length: 14 }, (_, i) => { const v = O.vogel({ farbe: ["#8a8a92", "#f4f4f4", "#4ab8ff"][i % 3], groesse: 0.55 }); Wt.scene.add(v); v.visible = false; return v; });
const voegel = (t, t0) => VOEGEL.forEach((v, i) => { v.visible = true; const r = zuf(i * 7 + 3); const x = 14 + r() * 50, z = -30.5 - r() * 2, y0 = 14 + r() * 3; const u = Math.max(0, t - t0 - r() * 0.3);
  v.position.copy(P(x + u * (r() - 0.3) * 8, y0 + u * (3 + r() * 3), z + u * (2 + r() * 3))); v.rotation.y = r() * 6; const fl = u > 0 ? Math.sin(t * 22 + i) * 0.8 : 0; if (v.userData.fluegelL) { v.userData.fluegelL.rotation.z = fl; v.userData.fluegelR.rotation.z = -fl; } });
// Laterne am Platzrand (der Wagen fährt drum herum) und Schere
const LAT = O.laterne({ hoehe: 8, an: false, punktlicht: false }); LAT.position.copy(P(12.6, 0.28, 9)); Wt.scene.add(LAT);
const SCHERE = new THREE.Group(); { const m = std({ color: "#c8ccd4", metalness: 0.7, roughness: 0.25 }); for (const s of [-1, 1]) { const k = box(0.12, 0.05, 1.2, m); k.position.set(s * 0.06, 0, 0.6); k.rotation.y = s * 0.2; SCHERE.add(k); const g = new THREE.Mesh(new THREE.TorusGeometry(0.18, 0.05, 8, 14), std({ color: "#e83a3a" })); g.rotation.x = Math.PI / 2; g.position.set(s * 0.18, 0, -0.15); SCHERE.add(g); } }
Wt.scene.add(SCHERE); SCHERE.visible = false;
const inHand = (obj, f, rechts = true, dy = 0.2, s = 1) => { obj.visible = true; const h = Fg.handPos(f, rechts); obj.position.copy(h).add(V(0, dy, 0)); obj.rotation.set(0, f.rotation.y, 0); obj.scale.setScalar(s * f.scale.y / 0.9); };

// ---------- Orte ----------
const VOR_TUER = VOR(0.6, 0.3, 0), GRAUP = VOR(5.4, 0.05, -1.0);
const familieVor = (t, o = {}) => { stell(papa, VOR(2.0, 0.3, -1.8), Math.PI / 2 + 0.25, { ges: o.papa ?? "traurig", armL: 0.2 + 0.1 * lauf(t, 1, 1.3), kopfNeig: 0.08 });
  stell(mama, VOR(1.6, 0.3, 1.5), Math.PI / 2 + 0.1, { ges: o.mama ?? "angst", armL: 0.3, armR: 0.3, kopfDreh: 0.15 * lauf(t, 2, 0.9) });
  stell(ich, VOR(2.9, 0.3, 3.2), Math.PI / 2 + 0.5, { ges: o.ich ?? "angst", armR: 0.2, kopfDreh: 0.2 * lauf(t, 0, 0.7) }); };
const baeckereiTag = (t, o = {}) => { tag(); TAG_L(); strassenleben(t, o.ohne ?? []); if (o.uhr !== false) uhrZeigen(o.uhrSek ?? rest(48)); };
const PLATZ = (x, a, b) => b === undefined ? P(x, 0.28, a) : P(x, a, b);    // (x, z) am Boden oder (x, y, z)
const platzTag = (t, o = {}) => { tag(); TAG_L(); if (o.menge !== false) menge(o.mx ?? 30, o.mz ?? 4, { arme: o.arme, huepf: o.huepf, ohne: o.ohne }); };
const ZI = (x, y, z) => { Rq.zimmer.updateMatrixWorld(true); return V(x, y, z).applyMatrix4(Rq.zimmer.matrixWorld); };
const RZ = Math.PI / 4;
const zimmerNacht = (st = 10) => { Rq.ZIMMER.licht.intensity = st; Rq.ZIMMER.licht.color.set("#ffc890"); Wt.hemi.intensity = 0.4; FILL_S = 14; LZ(() => licht(0.85, "#ffd8b0", 0.5, "#8aa0ff")); };
const zimmerTag = () => { Rq.ZIMMER.licht.intensity = 26; Rq.ZIMMER.licht.color.set("#fff0d8"); Wt.hemi.intensity = 0.8; FILL_S = 10; RAUM_L(0.9); };
const opaBett = (ges = "traurig", o = {}) => stell(opa, ZI(0.3, 0.55, 0.6), RZ + Math.PI / 2, { sitz: 1, ges, kopfNeig: o.kopfNeig ?? 0.35, neig: o.neig ?? 0.25, armL: o.armL ?? 0.45, armR: o.armR ?? 0.45, armLz: 0.15, armRz: -0.15 });
const AU = Al.AULA; const AUp = (x, y, z) => V(AU.g.position.x + x, y, AU.g.position.z + z);
const frueher = () => { Wt.grade.uniforms.uWarm.value = 0.6; Z_.vignette = 0.6; };
const zahlStr = (n) => B.euro(n, true) + " €";

// ===================== HOOK =====================
// 0 Dorfplatz: Ich erzähle einen Witz, ein Mann lacht – über meinem Kopf „+1 €“
sh(E[0] + 0.1, (t, q) => { platzTag(t, { mx: 26, mz: -8, ohne: (x, z) => Math.hypot(x - PLATZ(30.5, 5.5).x, z - PLATZ(30.5, 5.5).z) < 8.5 }); stell(ich, PLATZ(28, 3), -2.0, { ges: "lachen", armR: 1.2 + 0.5 * lauf(t, 0, 5), armL: 0.6, huepf: 0.1 * Math.max(0, lauf(t, 0, 8)) });
  stell(mann1, PLATZ(25.2, 5.2), richt(PLATZ(25.2, 5.2), PLATZ(28, 3)), { ges: t > wz("lachen", 0) ? "lachen" : "froh", neig: t > wz("lachen", 0) ? 0.25 * (0.5 + 0.5 * lauf(t, 0, 9)) : 0, armL: 0.5, armR: 0.5 });
  stell(ben, PLATZ(29.8, 0.4), -2.2, { ges: "froh", armR: 0.4 + 0.2 * lauf(t, 2, 4) }); if (t > wz("Euro", 0) - 0.3) kz(ich, "+1 €");
  kamera.fahrt(q, PLATZ(33.5, 4.2, 8.5), PLATZ(32.8, 4.0, 7.8), PLATZ(27.4, 3.4, 3.2), PLATZ(27.4, 3.6, 3.2), 44); });
// 1 Ein Kind lässt sein Eis fallen und weint – über dem Jungen, der es angerempelt hat, „−100 €“ in Rot
const EIS = O.eiswaffel({ kugeln: ["#f8c8d8", "#8a5a3a"] }); Wt.scene.add(EIS); EIS.visible = false;
sh(E[1] + 0.3, (t, q) => { platzTag(t, { mx: 40, mz: 10, ohne: nicht(PLATZ(24, -6), 7) }); const u = (t - Z[1]) / (E[1] - Z[1]);
  stell(kind1, PLATZ(24, -6), 1.2, { ges: u > 0.45 ? "weinen" : "froh", armR: u > 0.45 ? 2.4 : 1.4, armL: u > 0.45 ? 2.4 : 0.2 }); geh(PASS[5], PLATZ(20, -10), PLATZ(25, -10.5), t, Z[1], E[1], { ges: u > 0.45 ? "angst" : "froh" }, true);
  EIS.visible = true; const h = Fg.handPos(kind1, true); if (u < 0.4) EIS.position.copy(h).add(V(0, 0.35, 0)); else EIS.position.copy(lerpV(h.clone().add(V(0, 0.35, 0)), PLATZ(24.6, 0.05, -5.2), ease((u - 0.4) / 0.12)));
  EIS.rotation.set(u > 0.45 ? 1.6 : 0, 0, 0); EIS.scale.setScalar(0.6); if (u > 0.5) kz(PASS[5], "−100 €", ROT);
  kamera.fahrt(q, PLATZ(28.5, 3.4, -1.0), PLATZ(28.0, 3.2, -1.5), PLATZ(24, 2.4, -6), PLATZ(24.2, 2.4, -6), 44); wisch(t, 1); });
// 2 Meine Familie vor der Bäckerei, die Uhr springt an: 48:00:00, Zähler 0 € / 10.000 €
sh(E[2] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(48) - Math.max(0, t - wz("achtundvierzig", 2)) }); familieVor(t); stell(opa, VOR(0.9, 0.3, -0.2), Math.PI / 2, { ges: "ernst", armL: 0.2 });
  Z_.zaehler = { wert: B.T({ de: "0 € von 10.000 €", en: "€0 of €10,000" }), farbe: "gelb", einheit: "" }; kamera.fahrt(q, VOR(13, 4.2, 6), VOR(11.5, 4.4, 4), VOR(1, 3.6, 1), VOR(0.5, 4.2, 1.8), 48); wisch(t, 2); });
// 3 Grau zeigt auf unsere Bäckerei, der Bagger hebt die Schaufel über das Dach (Vorschau, ohne Menge)
sh(E[3] + 0.1, (t, q) => { baeckereiTag(t, { uhr: false }); baggerSetzen(4.5, BZ, -Math.PI / 2, ease((t - Z[3]) / 2.5) * 0.9); stell(grau, VOR(6, 0.05, -7), Math.PI / 2 + 0.6, { ges: "ernst", armR: 1.5, armRz: 0.1, kopfDreh: -0.2 });
  stell(papa, VOR(2.2, 0.3, -1.5), Math.PI / 2 - 0.5, { ges: "angst", armL: 0.8, armR: 0.8, kopfNeig: -0.2 }); kamera.fahrt(q, VOR(30, 7, -24), VOR(29, 7.5, -22), VOR(2, 8, 0), VOR(2, 10, 0), 52); wisch(t, 3); });
// 4 Bei uns lacht keiner: im Laden versuche ich eine Grimasse – Papa, Mama, Opa schauen ernst
sh(E[4] + 0.1, (t, q) => { laden(); stell(ich, LA.pos(-2, 0, 3.4), Math.PI, { ges: t < M(4, 0.4) ? "lachen" : "traurig", armL: t < M(4, 0.5) ? 2.6 : 0.3, armR: t < M(4, 0.5) ? 2.6 : 0.3, armLz: 0.3, armRz: -0.3, huepf: t < M(4, 0.5) ? 0.15 * Math.max(0, lauf(t, 0, 9)) : 0 });
  stell(papa, LA.pos(-4, 0, -0.6), 0, { ges: "ernst", armL: 0.4, armR: 0.4 }); stell(mama, LA.pos(-0.4, 0, -0.6), -0.1, { ges: "ernst", armR: 0.5, kopfNeig: 0.1 }); stell(opa, LA.pos(2.4, 0, -1.2), -0.4, { ges: "ernst" });
  kamera.fahrt(q, LA.pos(-2.2, 4.6, 6.4), LA.pos(-2.0, 4.4, 5.6), LA.pos(-1.6, 3.2, -0.6), LA.pos(-1.2, 3.4, -0.6), 52); wisch(t, 4); });
// 5 Opa knetet Teig, Gesicht wie Stein – Kamera fährt langsam heran
sh(E[5] + 0.3, (t, q) => { laden(14); stell(opa, LA.pos(7.2, 0, -2.4), 0, { ges: "ernst", armL: 1.0 + 0.25 * lauf(t, 0, 3), armR: 1.0 + 0.25 * lauf(t, 2, 3), neig: 0.2 }); TEIG.scale.set(1 + 0.08 * lauf(t, 1, 3), 0.45, 1);
  kamera.fahrt(q, LA.pos(6.2, 4.2, 3.4), LA.pos(6.8, 3.9, 1.4), Fg.kopfPos(opa).add(V(0, -0.5, 0)), Fg.kopfPos(opa).add(V(0, -0.3, 0)), 46); wisch(t, 5); });
// 6 Like/Abo: ich zur Kamera, Daumen hoch, Ben im Hintergrund hängt einen Luftballon an ein Brot
sh(E[6] + 0.2, (t, q) => { baeckereiTag(t, { uhr: false, ohne: [1] }); stell(ich, VOR(3.0, 0.3, 1.2), Math.PI / 2, { ges: "lachen", armR: 2.2 + 0.15 * lauf(t, 0, 4), armRz: -0.2, kopfNeig: 0.05 * lauf(t, 0, 2) });
  stell(ben, VOR(1.4, 0.3, 4.6), Math.PI / 2 - 0.5, { ges: "froh", armR: 2.0 + 0.3 * lauf(t, 1, 3), armL: 1.2 }); const b = BROTE[0]; b.visible = true; b.position.copy(VOR(1.6, 1.6 + 0.2 * lauf(t, 0, 2), 5.8)); b.rotation.y = 0.4;
  kamera.fahrt(q, VOR(9.5, 3.6, 2.4), VOR(8.8, 3.5, 2.0), Fg.kopfPos(ich).add(V(0, -0.6, 0)), Fg.kopfPos(ich).add(V(0, -0.5, 0.4)), 40); wisch(t, 6); });
// 7 Vorschau: Sonntag 17:59 – ich (von hinten) vor 10.000 Menschen, neben mir ein Furzkissen so groß wie ein Auto
sh(E[7] + 0.1, (t, q) => { abend(); ABEND_L(); BUEHNE.visible = true; masse(t, { modus: "stehen", blick: { x: 56, z: 0 } }); riese(BUE(-1.6, 0, -2.6).sub(DG.position), 0.4, 0); stell(ich, BUE(-3.0, 0, 1.2), -Math.PI / 2, { ges: "ernst", armL: 0.3 });
  Z_.zaehler = { wert: "17:59", farbe: "gelb", einheit: "" }; kamera.fahrt(q, BUE(3.2, 3.4, 4.5), BUE(2.6, 3.8, 3.8), BUE(-14, 2, -2), BUE(-16, 3, -3), 54); wisch(t, 7); });

// ===================== FREITAG, 18:00 – noch 48 Stunden =====================
// 8 Ein Bagger rollt durch die Straße und hält vor der Bäckerei; Leute springen zur Seite
sh(E[8] + 0.1, (t, q) => { baeckereiTag(t, { uhr: false, ohne: [2, 3] }); const u = ease((t - Z[8]) / (wz("hält", 8) - Z[8] + 0.6)); baggerSetzen(4.5, lerp(BZ + 60, BZ, u), u < 1 ? Math.PI : lerp(Math.PI, -Math.PI / 2, ease((t - wz("hält", 8) - 0.6) / 1.2)), 0);
  stell(PASS[2], P(-7.4, 0.3, BZ + 6), Math.PI / 2, { ges: "staunen", armL: 1.8, armR: 1.8 }); stell(PASS[6], P(-7.8, 0.3, BZ + 8.5), Math.PI / 2 + 0.3, { ges: "angst", armL: 0.8 });
  Z_.zaehler = { wert: B.T({ de: "Fr 18:00", en: "Fri 6 PM" }), farbe: "gelb", einheit: "" }; kamera.fahrt(q, P(-8, 2.6, BZ - 14), P(-7.4, 2.8, BZ - 12), P(4, 4, BZ + 18), P(4, 5, BZ + 2), 52); wisch(t, 8); });
// 9 Aus der Limousine steigt Herr Grau und geht auf die Bäckerei zu (tiefe Kamera)
sh(E[9] + 0.1, (t, q) => { baeckereiTag(t, { uhr: false }); baggerSetzen(4.5, BZ, -Math.PI / 2, 0); limoSetzen(P(-3.2, 0.05, BZ - 16), 0); fahrer.visible = true; stell(fahrer, P(-6.6, 0.3, BZ - 15), Math.PI / 2, { ges: "ernst", armL: 0.6 });
  geh(grau, P(-5.2, 0.05, BZ - 12), VOR(5.0, 0.05, -2.2), t, Z[9] + 0.6, E[9] - 0.4, { ges: "ernst" }); familieVor(t, { papa: "angst" });
  kamera.fahrt(q, P(-1.0, 1.3, BZ - 3), P(-1.4, 1.4, BZ - 4), Fg.kopfPos(grau).add(V(0, -1.2, 0)), Fg.kopfPos(grau).add(V(0, -0.8, 0)), 50); wisch(t, 9); });
// 10 Er nagelt eine Uhr an die Ladentür: 48:00:00 – und sie läuft rückwärts
sh(E[10] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: t < wz("rückwärts", 10) ? rest(48) : rest(48) - (t - wz("rückwärts", 10)) }); stell(grau, VOR(1.6, 0.3, 4.5), -Math.PI / 2 - 0.7, { ges: "ernst", armR: 2.0 + 0.5 * Math.max(0, Math.sin(t * 9)), armRz: 0.1, armL: 1.6 });
  if (t < wz("nagelt", 10) + 0.3) { UHR.visible = UHR_K.visible = false; } kamera.fahrt(q, VOR(6.4, 4.4, -0.8), VOR(6.0, 4.5, -0.4), VOR(0.3, 4.4, 2.9), VOR(0.3, 4.5, 2.9), 44); wisch(t, 10); });
// 11 Papa bittet (Hände gefaltet), Grau im Vordergrund unscharf von hinten
sh(E[11] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(48) - (t - Z[10]) }); stell(grau, VOR(4.6, 0.05, -0.2), -Math.PI / 2 - 0.2, { ges: "ernst" }); stell(papa, VOR(2.0, 0.3, -0.6), Math.PI / 2 + 0.1, { ges: "traurig", armL: 1.3, armR: 1.3, armLz: 0.5, armRz: -0.5, neig: 0.1 * lauf(t, 0, 2) });
  stell(mama, VOR(1.4, 0.3, 2.2), Math.PI / 2, { ges: "angst", armL: 0.3 }); stell(ich, VOR(2.6, 0.3, 3.6), Math.PI / 2 + 0.4, { ges: "angst" });
  kamera.fahrt(q, VOR(6.6, 4.2, -4.4), VOR(6.2, 4.0, -4.0), Fg.kopfPos(papa).add(V(0, -0.4, 0)), Fg.kopfPos(papa).add(V(0, -0.3, 0)), 42); wisch(t, 11); });
// 12 Grau sagt die Frist an und zeigt auf den Bagger (Gegenschuss)
sh(E[12] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(48) - (t - Z[10]) }); baggerSetzen(4.5, BZ, -Math.PI / 2, 0.15); stell(papa, VOR(2.0, 0.3, -0.6), Math.PI / 2 + 0.1, { ges: "traurig" });
  stell(grau, VOR(4.6, 0.05, -0.2), -Math.PI / 2 - 0.2, { ges: "reden", armR: t > wz("Bagger", 12) - 0.6 ? 1.6 : 0.4, armRz: t > wz("Bagger", 12) - 0.6 ? -0.9 : 0, kopfDreh: t > wz("Bagger", 12) - 0.6 ? -0.5 : 0 });
  kamera.fahrt(q, VOR(1.2, 5.0, -4.0), VOR(1.4, 4.9, -3.6), Fg.kopfPos(grau).add(V(0, -0.4, 0)), Fg.kopfPos(grau).add(V(0, -0.3, 0)), 42); wisch(t, 12); });
// 13 Mama hält sich die Schürze vors Gesicht und weint, ich umarme sie
sh(E[13] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(48) - (t - Z[10]) }); stell(mama, VOR(1.6, 0.3, 1.5), Math.PI / 2, { ges: "weinen", armL: 2.5, armR: 2.5, armLz: 0.35, armRz: -0.35, neig: 0.2 + 0.05 * lauf(t, 0, 4) });
  stell(ich, VOR(2.6, 0.3, 2.4), Math.PI / 2 + 2.4, { ges: "traurig", armL: 1.5, armR: 1.5, armLz: 0.5 }); stell(papa, VOR(2.0, 0.3, -1.4), Math.PI / 2 + 0.6, { ges: "traurig", armR: 0.8 });
  kamera.fahrt(q, VOR(7.6, 3.8, 3.6), VOR(7.0, 3.6, 3.0), Fg.kopfPos(mama).add(V(0, -0.8, 0)), Fg.kopfPos(mama).add(V(0, -0.7, 0)), 42); wisch(t, 13); });
// 14 Über Graus Kopf leuchtet „−100 €“ rot – er schaut nicht mal hin (schaut auf die Taschenuhr)
sh(E[14] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(48) - (t - Z[10]) }); stell(grau, VOR(4.6, 0.05, -0.2), -Math.PI / 2 + 0.6, { ges: "ernst", armR: 1.4, armL: 1.3, kopfNeig: 0.35 }); stell(mama, VOR(1.6, 0.3, 1.5), Math.PI / 2, { ges: "weinen", armL: 2.4, armR: 2.4 });
  if (t > wz("rote", 14)) kz(grau, "−100 €", ROT, 1.2); kamera.fahrt(q, VOR(9.5, 3.8, -5), VOR(9.0, 4.2, -4.2), Fg.kopfPos(grau).add(V(0, 0.4, 0)), Fg.kopfPos(grau).add(V(0, 1.2, 0)), 46); wisch(t, 14); });
// 15 Ihm gehört der Lachpalast: drei Clowns an der Limousine bringen Kinder zum Lachen, über den Clowns „+1 €“, Grau steckt Geld ein
sh(E[15] + 0.1, (t, q) => { baeckereiTag(t, { uhr: false }); limoSetzen(P(-3.2, 0.05, BZ - 16), 0); stell(grau, P(-6.2, 0.05, BZ - 13.5), 0.3, { ges: "ernst", armR: 1.1 + 0.2 * lauf(t, 0, 2) });
  for (let i = 0; i < 3; i++) { const c = CLOWNS[i]; stell(c, P(-1.2 + i * 2.2, 0.05, BZ - 9.5), Math.PI + 0.3 * (i - 1), { ges: "lachen", armL: 2.4 + 0.5 * lauf(t, i, 6), armR: 2.4 + 0.5 * lauf(t, i + 1.5, 6), huepf: 0.2 * Math.max(0, lauf(t, i, 7)) });
    if (t > M(15, 0.35 + i * 0.12)) kz(c, "+1 €"); } schuheSetzen(CLOWNS.slice(0, 3));
  for (const [k, f] of [[0, kind1], [1, PASS[2]], [2, PASS[6]]]) stell(f, P(-0.8 + k * 2.4, 0.05, BZ - 14), 0.1 * (k - 1), { ges: "lachen", neig: 0.25 * (0.5 + 0.5 * lauf(t, k, 9)), armL: 0.6, armR: 0.6 });
  kamera.fahrt(q, P(8, 4.6, BZ - 22), P(7, 4.4, BZ - 20), P(-1.5, 3, BZ - 11), P(-1.5, 3, BZ - 12), 48); wisch(t, 15); });
// 16 „Hier baue ich meinen zweiten“: Grau zeigt hoch, Kamera fährt am Schild „BÄCKEREI SONNE“ hoch, Bagger-Arm im Bild
sh(E[16] + 0.3, (t, q) => { baeckereiTag(t, { uhrSek: rest(47, 58) - (t - Z[16]) }); baggerSetzen(4.5, BZ, -Math.PI / 2, 0.35); stell(grau, VOR(5.0, 0.05, -2), -Math.PI / 2 - 0.3, { ges: "reden", armR: 2.2, armRz: -0.2, kopfNeig: -0.25 });
  familieVor(t, { mama: "weinen" }); kamera.fahrt(q, VOR(14, 2.6, -15), VOR(14, 4.6, -14), VOR(0, 3.5, -1), VOR(0, 8.5, 0), 50); wisch(t, 16); });

// ===================== FREITAG, 19:00 – noch 47 Stunden =====================
const KISTE_P = PLATZ(26, 2);
const buehneIch = (t, ges = "lachen", o = {}) => { KISTE.visible = true; KISTE.position.copy(KISTE_P); KISTE.rotation.y = 0.3; KISTE.userData.deckel.rotation.x = 0;
  return stell(ich, KISTE_P.clone().add(V(0, 1.05, 0)), -2.2, { ges, armR: o.armR ?? 1.6 + 0.6 * lauf(t, 0, 4), armL: o.armL ?? 0.8 + 0.4 * lauf(t, 1, 3), kopfDreh: 0.25 * lauf(t, 0, 1.2), ...o }); };
const zuhoerer = (t, lachen) => menge(22, 9, { arme: (i) => lachen && i % 4 === 0 ? 1 : 0, huepf: (i) => lachen && i % 3 === 0 ? 0.25 * Math.max(0, Math.sin(t * 7 + i)) : 0, ohne: nicht(KISTE_P, 5) });
// 17 Ich stehe auf einer Kiste auf dem Dorfplatz und erzähle meinen besten Witz, Ben sammelt Zuhörer
sh(E[17] + 0.1, (t, q) => { platzTag(t, { menge: false }); zuhoerer(t, false); buehneIch(t, "reden"); stell(ben, PLATZ(23.8, 4.6), -1.2, { ges: "froh", armR: 1.8 + 0.6 * lauf(t, 0, 5), armRz: -0.4 });
  Z_.zaehler = { wert: B.T({ de: "Fr 19:00", en: "Fri 7 PM" }), farbe: "gelb", einheit: "" }; kamera.fahrt(q, PLATZ(14, 6, 12), PLATZ(16, 5.4, 10), PLATZ(25, 3, 2), PLATZ(25.5, 3.2, 2), 50); wisch(t, 17); });
// 18 Die Leute lachen – grün „+1 €“ über meinem Kopf, dreimal
sh(E[18] + 0.1, (t, q) => { platzTag(t, { menge: false }); zuhoerer(t, true); buehneIch(t, "lachen"); const n = Math.max(0, Math.min(3, Math.floor((t - wz("plus", 18) + 0.3) / 1.1) + 1)); if (t > wz("plus", 18) - 0.3) kz(ich, "+" + n + " €");
  zaehler(Math.max(0, n)); kamera.fahrt(q, PLATZ(20.5, 4.4, 6.5), PLATZ(21.2, 4.6, 5.6), Fg.kopfPos(ich).add(V(0, 0.4, 0)), Fg.kopfPos(ich).add(V(0, 0.9, 0)), 44); wisch(t, 18); });
// 19 Nach zehn Minuten: 47 € – Ben zählt an den Fingern und hüpft
sh(E[19] + 0.1, (t, q) => { platzTag(t, { menge: false }); zuhoerer(t, true); buehneIch(t, "lachen", { armR: 2.6, armL: 2.6 }); zaehler(Math.round(B.zaehlen(t, Z[19], E[19] - 0.4, 3, 47)));
  stell(ben, PLATZ(24.4, 4.4), -1.0, { ges: "lachen", huepf: 0.35 * Math.max(0, lauf(t, 0, 8)), armL: 2.2, armR: 2.2 }); kamera.fahrt(q, PLATZ(18, 3.8, 7), PLATZ(18.6, 3.6, 6.4), PLATZ(25, 3, 3), PLATZ(25, 3, 3.2), 46); wisch(t, 19); });
// 20 Die Limousine hält neben uns, Grau steigt aus und hält das Witzebuch hoch (Stempel „Eigentum von Grau“)
sh(E[20] + 0.1, (t, q) => { platzTag(t, { menge: false }); menge(24, 12, { ohne: (x, z) => Math.hypot(x - PLATZ(12.4, 7.5).x, z - PLATZ(12.4, 7.5).z) < 5 || Math.hypot(x - KISTE_P.x, z - KISTE_P.z) < 4 }); buehneIch(t, "staunen", { armR: 0.3, armL: 0.3 }); const u = ease((t - Z[20]) / 2.0); limoSetzen(P(4.2, 0.05, lerp(40, 9, u)), Math.PI);
  if (t > Z[20] + 2.2) { stell(grau, PLATZ(12.4, 7.5), -Math.PI / 2 + 0.6 + Math.PI, { ges: "ernst", armR: 1.5 }); buchIn(grau, true); } zaehler(47);
  kamera.fahrt(q, PLATZ(20, 4.4, 2.5), PLATZ(19, 4.4, 3.2), PLATZ(10, 3.6, 8), PLATZ(12.4, 4.6, 7.5), 46); wisch(t, 20); });
// 21 Grau (nah): „Ich habe alle Witze der Stadt gekauft …“ – Buch in der Hand, die Zuhörer drehen sich zu ihm
sh(E[21] + 0.1, (t, q) => { platzTag(t, { menge: false }); zuhoerer(t, false); limoSetzen(P(4.2, 0.05, 9), Math.PI); stell(grau, PLATZ(12.4, 7.5), Math.PI / 2 + 0.6, { ges: "reden", armR: 1.5, armRz: -0.1, kopfDreh: 0.2 * lauf(t, 0, 0.8) });
  buchIn(grau, true); zaehler(47); nahK(q, grau, 6.2, -1.6, 0.1, 40); wisch(t, 21); });
// 22 Meine 47 Euro fliegen mir vor den Augen weg – direkt in sein Auto (Zähler fällt auf 0)
sh(E[22] + 0.1, (t, q) => { platzTag(t, { menge: false }); menge(30, 14, { ohne: (x, z) => z < P(0, 0, 13).z && x < P(30, 0, 0).x }); limoSetzen(P(4.2, 0.05, 9), Math.PI); buehneIch(t, "angst", { armR: 2.0 + 0.4 * lauf(t, 0, 6), armL: 2.0 + 0.4 * lauf(t, 1, 6), armRz: -0.4 });
  stell(grau, PLATZ(12.6, 9.2), Math.PI / 2, { ges: "ernst", armL: 1.0 }); const t0 = wz("weggeflogen", 22) - 0.4; scheine(t, t0, Fg.kopfPos(ich), P(4.2, 2.6, 9), true); zaehler(Math.round(B.zaehlen(t, t0, t0 + 2.6, 47, 0)));
  if (t > t0 && t < t0 + 3) kz(grau, "+" + Math.round(B.zaehlen(t, t0, t0 + 2.6, 0, 47)) + " €"); kamera.fahrt(q, PLATZ(30, 5.6, -0.6), PLATZ(29.6, 5.8, -0.2), PLATZ(14, 3, 6.5), PLATZ(10, 3, 8), 50); wisch(t, 22); });
// 23 Ich auf der Kiste, allein, die Zuhörer gehen; Ben legt mir den Arm um
sh(E[23] + 0.3, (t, q) => { platzTag(t, { menge: false }); buehneIch(t, "traurig", { armR: 0.1, armL: 0.1, kopfNeig: 0.3 }); zaehler(0);
  for (let i = 0; i < 5; i++) geh(PASS[i], PLATZ(24 - i * 2, 6 + i), PLATZ(14 - i * 3, 18 + i * 2), t, Z[23] - i * 0.4, E[23] + 2, { ges: "froh" });
  stell(ben, PLATZ(25, 3.2), -2.6, { ges: "traurig", armL: 1.4, armLz: 0.6 }); kamera.fahrt(q, PLATZ(32, 3, -2), PLATZ(33, 4.5, -4), PLATZ(26, 2.6, 2), PLATZ(26, 2.4, 2), 46); wisch(t, 23); });

// ===================== SAMSTAG, 7:00 – noch 35 Stunden =====================
// Weg des Einkaufswagens: Hauptstraße hinunter (z fällt), am Gemüsestand vorbei durch die Kisten, um die Laterne, in den Brunnen
const WEG = new THREE.CatmullRomCurve3([P(2, 0.05, 130), P(2, 0.05, 80), P(2.5, 0.05, 45), P(6, 0.05, 24), P(10, 0.28, 16), P(15.5, 0.28, 10.5), P(18, 0.28, 6.5), P(28, 0.28, 2.6), P(31.5, 0.28, 1.4)]);
const T_W0 = Z[24] - 0.2, T_W1 = wz("Brunnen", 28) + 0.25;
const wegU = (t) => { const a = Math.min(1, Math.max(0, (t - T_W0) / (T_W1 - T_W0))); return a < 0.6 ? a * 0.8 : 0.48 + (a - 0.6) * 1.3; };   // erst Abfahrt, dann schneller zum Platz
GSTAND.position.copy(P(9.2, 0.28, 20)); GSTAND.rotation.y = -Math.PI / 2 - 0.4; GSTAND.position.sub(DG.position);
const wagen = (t, o = {}) => { const u = Math.min(1, o.u ?? wegU(t)); const p = WEG.getPointAt(u), d = WEG.getTangentAt(Math.min(0.999, u)); WAGEN.visible = true; WAGEN.position.copy(p); WAGEN.rotation.set(0, Math.atan2(d.x, d.z), 0);
  if (o.wackeln !== false) WAGEN.rotation.z = 0.04 * Math.sin(t * 13); stell(ich, WAGEN.localToWorld(V(0, 0.15, 0.3)), WAGEN.rotation.y, { sitz: 1, ges: o.ges ?? "schreien", armL: o.armL ?? 2.6, armR: o.armR ?? 2.6, armLz: 0.4, armRz: -0.4 }); return { p, d }; };
const gemueseFlug = (t, t0) => { GSTAND.visible = true; GFLUG.forEach((g, i) => { const r = zuf(i * 11 + 1); const dt = t - t0; if (dt < 0) { g.visible = false; return; } g.visible = true; const a = r() * 6.28, v = 4 + r() * 5;
  g.position.copy(P(9.2, 2.6, 20)).add(V(Math.cos(a) * v * dt, Math.max(-2.3, 3 * dt - 4.9 * dt * dt * 0.6), Math.sin(a) * v * dt)); g.rotation.set(dt * 5 * r(), dt * 4, dt * 3 * r()); }); };
const STRASSE_L = (t) => { tag(); TAG_L(); };
// 24 Samstag, 7 Uhr: ich im Einkaufswagen voller Torten, die Hauptstraße hinunter (Kamera fährt seitlich mit)
sh(E[24] + 0.1, (t, q) => { STRASSE_L(t); const { p } = wagen(t, { ges: "lachen" }); stell(PASS[3], P(-7.6, 0.3, p.z - 8 - (p.z < 70 ? 0 : 0)), Math.PI / 2, { ges: "staunen", armL: 1.6, armR: 1.6 });
  stell(PASS[0], P(8.6, 0.3, 92), -Math.PI / 2, { ges: "staunen", kopfDreh: 0.6 * Math.sin((t - Z[24]) * 0.6) }); Z_.zaehler = { wert: B.T({ de: "Sa 7:00", en: "Sat 7 AM" }), farbe: "gelb", einheit: "" };
  blick(p.clone().add(V(-9, 3.6, -6)), p.clone().add(V(0, 2.2, -2))); Wt.cam.fov = 50; wisch(t, 24); });
// 25 Vor dem Wagen, tief: Torten wackeln, ich jubele (Kamera fährt rückwärts vor mir her)
sh(E[25] + 0.1, (t, q) => { STRASSE_L(t); const { p, d } = wagen(t, { ges: "lachen" }); strassenleben(t, [0, 4]); blick(p.clone().add(d.clone().multiplyScalar(9)).add(V(1.5, 2.2, 0)), p.clone().add(V(0, 2.6, 0))); Wt.cam.fov = 48; wisch(t, 25); });
// 26 Ben rennt hinterher und brüllt (Kamera seitlich auf Ben)
sh(E[26] + 0.1, (t, q) => { STRASSE_L(t); const { p, d } = wagen(t); const bp = p.clone().sub(d.clone().multiplyScalar(7 + 2 * (t - Z[26]))); stell(ben, bp, Math.atan2(d.x, d.z), { renn: 1, phase: t * 9, ges: "schreien", armL: 2.4 + 0.3 * lauf(t, 0, 9), armR: 2.0 });
  blick(bp.clone().add(V(6.5, 3.0, -3)), bp.clone().add(V(0, 2.4, -1.5))); Wt.cam.fov = 46; wisch(t, 26); });
// 27 Es gab keine Bremsen: ich greife nach hinten ins Leere
sh(E[27] + 0.15, (t, q) => { STRASSE_L(t); const { p, d } = wagen(t, { ges: "angst", armL: 0.4, armR: 2.0 }); blick(p.clone().add(V(3.4, 3.4, 2.2)).add(d.clone().multiplyScalar(2)), p.clone().add(V(0, 2.4, 0))); Wt.cam.fov = 44; wisch(t, 27); });
// 28 Durch den Gemüsestand (Gemüse fliegt), um die Laterne herum, mitten in den Brunnen (Totale, Kamera folgt)
sh(E[28] + 0.15, (t, q) => { platzTag(t, { mx: 40, mz: -8, ohne: (x, z) => Math.hypot(x - P(38, 0, 0).x, z - P(38, 0, 0).z) < 9 || z > P(0, 0, 0).z + 4 }); const { p } = wagen(t, { ges: "schreien" });
  gemueseFlug(t, wz("Gemüsestand", 28) + 0.1); stell(post, P(11.5, 0.28, 22.5), -2.2, { ges: t > wz("Gemüsestand", 28) ? "angst" : "froh", armL: t > wz("Gemüsestand", 28) ? 2.6 : 0.4, armR: t > wz("Gemüsestand", 28) ? 2.6 : 0.4 });
  if (t > wz("Brunnen", 28)) { for (let i = 0; i < 6; i++) { const s = SAHNE[i]; s.visible = true; const a = i * 1.1; const r0 = 1.5 + Math.min(4, (t - wz("Brunnen", 28)) * 9) * (0.5 + 0.1 * i); s.position.copy(P(31.5 + Math.cos(a) * r0 * 0.6, 2.2 + Math.sin(i) * 0.5, 1.4 + Math.sin(a) * r0)); s.scale.setScalar(1.4); } }
  kamera.fahrt(q, P(-2, 9, 34), P(11, 12, 15), p.clone().add(V(0, 1, 0)), p.clone().add(V(0, 1, 0)), 54); wisch(t, 28); });
// 29 Sahne überall: auf mir, auf Ben, auf dem Bürgermeister – alle tropfen
const brunnenGruppe = (t, ges = "staunen") => { WAGEN.visible = true; WAGEN.position.copy(P(31.5, 0.28, 1.4)); WAGEN.rotation.set(0, 1.9, 0.2); stell(ich, P(30.4, 0.28, 3.6), -2.4, { ges, armL: 0.9, armR: 0.9 });
  stell(ben, P(28.6, 0.28, 5.6), 2.2, { ges, armL: 0.6, armR: 0.6 }); stell(bm, P(30, 0.28, -2.0), -1.0, { ges: ges === "lachen" ? "lachen" : "schreien", armL: 1.8, armR: 1.8, armLz: 0.5, armRz: -0.5 });
  sahneAuf(ich, 0, 4); sahneAuf(ben, 4, 3); sahneAuf(bm, 7, 5); };
sh(E[29] + 0.1, (t, q) => { platzTag(t, { mx: 42, mz: -10, ohne: (x, z) => Math.hypot(x - PLATZ(31, 1).x, z - PLATZ(31, 1).z) < 9 || Math.hypot(x - PLATZ(24.5, -2.5).x, z - PLATZ(24.5, -2.5).z) < 6 }); brunnenGruppe(t, "staunen"); kamera.fahrt(q, PLATZ(24.5, 4.2, -2.5), PLATZ(25, 4.0, -2.0), PLATZ(29.5, 3.0, 1.8), PLATZ(29.8, 3.2, 1.4), 46); wisch(t, 29); });
// 30 Der ganze Platz lacht – 312 Leute auf einmal (Menge lacht, jeder anders)
sh(E[30] + 0.1, (t, q) => { platzTag(t, { menge: false }); brunnenGruppe(t, "lachen"); masse(t, { anteil: 0.25, modus: "lachen", blick: { x: 31, z: 1.4 }, ohne: (x, z) => x < 14 || Math.hypot(x - 31, z - 1.4) < 8 });
  Z_.zaehler = { wert: Math.round(B.zaehlen(t, wz("Dreihundertzwölf", 30) - 0.6, E[30], 0, 312)), farbe: "gelb", vorzeichen: false, einheit: B.T({ de: " Lacher", en: " laughs" }) };
  kamera.luft(q, PLATZ(31, 2, 1.4), 34, 40, 14, 18, -1.2, -0.7, 54); wisch(t, 30); });
// 31 Über meinem Kopf: +312 € (groß), Zähler springt; ich staune mit Sahne auf dem Kopf
sh(E[31] + 0.1, (t, q) => { platzTag(t, { mx: 40, mz: 8, ohne: nicht(PLATZ(31, 1), 9), huepf: (i) => i % 2 ? 0.25 * Math.max(0, Math.sin(t * 7 + i)) : 0, arme: (i) => i % 3 === 0 ? 1 : 0 }); brunnenGruppe(t, t > wz("einziger", 31) ? "lachen" : "staunen");
  if (t > wz("plus", 31) - 0.2) kz(ich, "+312 €", "#4ef07a", 1.3); nahK(q, ich, 7.0, -2.2, 1.0, 46); wisch(t, 31); });
// 32 Papa bezahlt die Gemüsefrau – und grinst dabei zum ersten Mal seit Wochen
sh(E[32] + 0.1, (t, q) => { platzTag(t, { mx: 40, mz: -6, ohne: nicht(PLATZ(10, 20), 8) }); GSTAND.visible = true; stell(post, P(10.8, 0.28, 21.6), -2.4, { ges: "froh", armR: 1.3 });
  stell(papa, P(8.2, 0.28, 18.6), 0.9, { ges: t > wz("gegrinst", 32) - 0.8 ? "lachen" : "ernst", armR: 1.3 + 0.1 * lauf(t, 0, 3) }); const s = SCHEINE; scheine(t, -99, V(0, 0, 0), V(0, 0, 0), false);
  for (let i = 0; i < 6; i++) { const g = GFLUG[i]; g.visible = true; g.position.copy(P(7 + i * 0.9, 0.32, 15 + (i % 3) * 1.2)); g.rotation.set(Math.PI / 2, i, 0); }
  kamera.fahrt(q, P(13.2, 4.0, 19.6), P(12.8, 3.9, 19.8), Fg.kopfPos(papa).add(V(0, -0.6, 0)), Fg.kopfPos(papa).add(V(0, -0.4, 0)), 44); wisch(t, 32); });
// 33 Idee: Witze gehören Grau, verrückte Sachen gehören jedem – ich auf dem Brunnenrand, Finger hoch
sh(E[33] + 0.3, (t, q) => { platzTag(t, { mx: 44, mz: -8, ohne: nicht(PLATZ(31, 1), 9) }); brunnenGruppe(t, "idee"); stell(ich, P(30.4, 0.28 + 0.4 * ease((t - Z[33]) / 0.6), 3.6), -2.0, { ges: "idee", armR: 2.8, armRz: -0.1, armL: 0.5 }); sahneAuf(ich, 0, 4);
  kamera.fahrt(q, PLATZ(25.2, 2.2, 1.0), PLATZ(25.6, 2.0, 1.4), Fg.kopfPos(ich).add(V(0, -0.5, 0)), Fg.kopfPos(ich).add(V(0, 0.2, 0)), 48); wisch(t, 33); });

// ===================== SAMSTAG, 10:00 – noch 32 Stunden =====================
const schlange = (t, o = {}) => { for (let i = 0; i < 8; i++) { const f = PASS[i]; stell(f, VOR(1.6 + (i % 2) * 0.9, 0.3, -3 - i * 2.3), Math.PI, { ges: i % 3 ? "froh" : "lachen", kopfDreh: 0.4 * Math.sin(t * 0.7 + i), armR: i % 4 === 1 ? 2.2 : 0.3, armL: i % 4 === 3 ? 1.4 : 0.2 }); } };
// Spruchband über der Ladentür: LACH-BÄCKEREI
const SPRUCH = O.spruchband({ text: B.T({ de: "LACH-BÄCKEREI", en: "LAUGH BAKERY" }), breite: 13, hoehe: 7.4, farbe: "#e8a020", schrift: "#ffffff" }); SPRUCH.position.copy(VOR(2.4, 0.3, 0)); SPRUCH.rotation.y = Math.PI / 2; Wt.scene.add(SPRUCH); SPRUCH.visible = false;
// 34 Die erste Lach-Bäckerei der Welt macht auf: Spruchband, Papa schließt auf, Leute strömen herein
sh(E[34] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(32) - (t - Z[34]), ohne: [0, 1, 2, 3, 4] }); SPRUCH.visible = true; schlange(t); stell(papa, VOR(1.0, 0.3, -0.4), Math.PI / 2 + 0.3, { ges: "lachen", armR: 2.6, armL: 2.6 });
  stell(mama, VOR(1.4, 0.3, 2.2), Math.PI / 2 - 0.3, { ges: "froh", armR: 1.6 + 0.6 * lauf(t, 0, 5) }); Z_.zaehler = { wert: B.T({ de: "Sa 10:00", en: "Sat 10 AM" }), farbe: "gelb", einheit: "" };
  kamera.fahrt(q, VOR(16, 7, 12), VOR(15, 6, 10), VOR(1, 4, -2), VOR(1, 4, -3), 52); wisch(t, 34); });
// 35 Laden innen: Papa hält Grimassen-Brötchen hin, ein Kunde grinst zurück → „+1 €“ über Papa
sh(E[35] + 0.1, (t, q) => { laden(); stell(papa, LA.pos(-3, 0, -0.4), 0, { ges: "lachen", armR: 1.6, armL: 1.6 }); for (let i = 0; i < 5; i++) { const g = GRIM[i]; g.visible = true; g.position.copy(Fg.handPos(papa, true)).add(V(-0.9 + i * 0.45, 0.5, 0.4)); }
  stell(frau1, LA.pos(-3.2, 0, 3.2), Math.PI, { ges: t > M(35, 0.55) ? "lachen" : "froh", neig: t > M(35, 0.55) ? 0.2 * (0.5 + 0.5 * lauf(t, 0, 9)) : 0 }); stell(mann1, LA.pos(0, 0, 4.4), Math.PI - 0.3, { ges: "froh", armR: 1.4 }); stell(kind1, LA.pos(-5.4, 0, 3.6), Math.PI + 0.4, { ges: "lachen", huepf: 0.2 * Math.max(0, lauf(t, 0, 8)) });
  if (t > M(35, 0.6)) kz(papa, "+1 €"); kamera.fahrt(q, LA.pos(3.4, 4.2, 3.0), LA.pos(3.0, 4.0, 2.6), LA.pos(-3.2, 3.0, 1.4), LA.pos(-3.0, 3.2, 1.2), 50); wisch(t, 35); });
// 36 Draußen: Brote an Luftballons schweben aus der Tür, Kunden springen danach, Mama bindet den nächsten Ballon
sh(E[36] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(31, 50) - (t - Z[36]), ohne: [0, 1, 4] }); SPRUCH.visible = true; stell(mama, VOR(1.4, 0.3, 1.6), Math.PI / 2, { ges: "lachen", armL: 1.8 + 0.3 * lauf(t, 0, 5), armR: 1.8 + 0.3 * lauf(t, 1, 5) });
  BROTE.forEach((b, i) => { const t0 = Z[36] + i * 0.5; const u = Math.max(0, t - t0); b.visible = t > t0; b.position.copy(VOR(2.2 + i * 0.5, 2.2 + u * 1.1, -6 + i * 1.4 + Math.sin(t + i) * 0.4)); b.rotation.y = i; });
  for (let i = 0; i < 4; i++) { const f = PASS[[5, 6, 7, 3][i]]; stell(f, VOR(4.8 + (i % 2) * 2, i % 2 ? 0.05 : 0.05, -6 + i * 2.8), -Math.PI / 2 + 0.3 * (i - 1.5), { ges: "lachen", armR: 2.8, armL: 2.5, huepf: 0.6 * Math.max(0, Math.sin(t * 5 + i * 1.7)) }); }
  kamera.fahrt(q, VOR(14, 3.4, 8), VOR(13.5, 4.6, 7), VOR(2, 4, -1), VOR(3, 8, -1), 54); wisch(t, 36); });
// 37 Mama ruft mit den Händen am Mund: „Wer sein Brot fängt, bekommt es umsonst!“
sh(E[37] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(31, 45) - (t - Z[37]), ohne: [0, 1, 4] }); SPRUCH.visible = true; stell(mama, VOR(1.6, 0.3, 1.4), Math.PI / 2 - 0.2, { ges: "schreien", armL: 2.3, armR: 2.3, armLz: 0.5, armRz: -0.5 });
  BROTE.forEach((b, i) => { b.visible = i < 6; b.position.copy(VOR(3 + i * 0.6, 6 + i * 0.5 + 0.3 * Math.sin(t + i), -4 + i * 1.6)); }); nahK(q, mama, 5.4, 1.4, 0.2, 42); wisch(t, 37); });
// 38 Bens Hund im Hamburger-Kostüm gibt Pfötchen, ein Kind lacht, Ben strahlt
sh(E[38] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(31, 40) - (t - Z[38]), ohne: [0, 1, 2, 3, 4] }); SPRUCH.visible = true; hundSetzen(VOR(3.2, 0.3, 4.2), Math.PI, t); stell(kind1, VOR(3.2, 0.3, 1.6), 0, { ges: "lachen", armR: 1.4 + 0.3 * lauf(t, 0, 4), huepf: 0.2 * Math.max(0, lauf(t, 0, 7)) });
  stell(ben, VOR(1.8, 0.3, 5.4), Math.PI / 2 + 0.6, { ges: "lachen", armR: 2.4, armL: 0.6 }); if (HUND.userData.pfote) HUND.userData.pfote.rotation.x = -0.8; if (t > M(38, 0.7)) kz(ben, "+1 €");
  kamera.fahrt(q, VOR(8.4, 2.4, 3.8), VOR(7.8, 2.2, 3.4), VOR(3.0, 1.4, 3.0), VOR(3.0, 1.6, 3.0), 42); wisch(t, 38); });
// 39 Die Schlange: bis zur Schule, bis zum Bahnhof, bis ans Ende der Stadt (Luftbild über der Hauptstraße)
sh(E[39] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(31, 30) - (t - Z[39]), ohne: [0, 1, 2, 3, 4] }); SPRUCH.visible = true; schlange(t);
  masse(t, { modus: "stehen", blick: { x: -10, z: BZ }, ohne: (x, z) => x > 12 || (z > BZ - 20 && z < BZ + 8) }); kamera.fahrt(q, P(18, 16, BZ + 10), P(26, 46, BZ - 30), P(0, 2, BZ - 18), P(0, 2, BZ - 120), 56); wisch(t, 39); });
// 40 Mittags 2.000 €, um drei 4.000 € – Papa und Mama klatschen sich im Laden ab
sh(E[40] + 0.1, (t, q) => { laden(); zaehler(Math.round(t < wz("drei", 40) ? B.zaehlen(t, Z[40], wz("zweitausend", 40) + 0.5, 312, 2000) : B.zaehlen(t, wz("drei", 40), E[40], 2000, 4000)));
  const hi = Math.max(0, Math.sin((t - Z[40]) * 2.2)); stell(papa, LA.pos(-3.0, 0, -0.6), -0.9, { ges: "lachen", armR: 2.2 + 0.4 * hi }); stell(mama, LA.pos(-1.0, 0, -0.6), 0.9, { ges: "lachen", armL: 2.2 + 0.4 * hi });
  for (const [k, f] of [[0, frau1], [1, mann1], [2, oma1]]) stell(f, LA.pos([-7.6, 3.6, -9][k], 0, 3.6 + (k % 2)), Math.PI + 0.2 * (k - 1), { ges: "lachen", neig: 0.2 * Math.max(0, lauf(t, k, 8)) });
  kamera.fahrt(q, LA.pos(-2, 3.6, 6.6), LA.pos(-2, 3.6, 6.0), LA.pos(-2, 3.8, -0.6), LA.pos(-2, 3.9, -0.6), 50); wisch(t, 40); });
// 41 Zwanzig Clowns aus dem Lachpalast stellen sich vor unsere Tür und erzählen Graus Witze – die Schlange läuft rüber
const clownReihe = (t, o = {}) => { CLOWNS.forEach((c, i) => { const p = VOR(5.6 + (i % 2) * 2.4, 0.05, -11 + (i >> 1) * 2.4); const u = o.fall ? ease((t - o.fall - (i % 7) * 0.18) / 0.5) : 0;
    stell(c, p.clone().add(V(0, 0, 0)), -Math.PI / 2 + 0.25 * Math.sin(i), u > 0 ? { liegen: u, ges: "staunen", armL: 2.8 * u, armR: 2.8 * u } : { ges: "lachen", armL: 1.6 + 0.8 * lauf(t, i, 5), armR: 2.4 + 0.5 * lauf(t, i + 1, 6), huepf: 0.2 * Math.max(0, lauf(t, i, 6)), kopfDreh: 0.3 * lauf(t, i, 1.4) });
    if (u > 0) c.position.y += 0.5 * u; c.userData.liegt = u > 0; }); schuheSetzen(CLOWNS.filter(c => !c.userData.liegt)); };
sh(E[41] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(28) - (t - Z[41]), ohne: [0, 1, 2, 3, 4] }); SPRUCH.visible = true; clownReihe(t);
  for (let i = 0; i < 8; i++) { const f = PASS[i]; const u = ease((t - M(41, 0.55) - i * 0.15) / 1.2); stell(f, lerpV(VOR(1.6 + (i % 2) * 0.9, 0.3, -3 - i * 2.3), VOR(9.6, 0.3, -8 - i * 1.6), u), u > 0 && u < 1 ? -0.8 : Math.PI / 2 * (u > 0.5 ? -1 : 1), { ges: "froh", ...(u > 0 && u < 1 ? { lauf: 1, phase: t * 6 } : {}) }); }
  kamera.fahrt(q, VOR(15, 7, 6), VOR(14, 6.6, 4.6), VOR(6, 2.6, -8), VOR(7, 2.6, -10), 52); wisch(t, 41); });
// 42 Bens Hamburger-Hund rennt los, mitten durch die Clowns, mit einer roten Clownsnase im Maul
sh(E[42] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(27, 59) - (t - Z[42]), ohne: [0, 1, 2, 3, 4] }); clownReihe(t); const u = Math.min(1, Math.max(0, (t - Z[42] - 0.4) / 4.2)); const hp = VOR(lerp(3, 9, u), 0.05, lerp(4, -26, u));
  hundSetzen(hp, Math.PI + 0.15 * Math.sin(t * 3), t, 1); if (t > wz("Clownsnase", 42) - 0.8) { nase.visible = true; HUND.updateMatrixWorld(true); nase.position.copy(HUND.localToWorld(V(0, 1.3, 1.25))); }
  stell(ben, VOR(1.6, 0.3, 5), Math.PI, { ges: "schreien", armR: 2.6, armL: 1.2 }); kamera.fahrt(q, VOR(14, 3, -2), VOR(14, 3.4, -12), hp.clone().add(V(0, 1.4, 0)), hp.clone().add(V(0, 1.4, 0)), 50); wisch(t, 42); });
// 43 Zwanzig Clowns fallen über ihre Riesenschuhe, die Leute lachen – am Abend 6.400 €
sh(E[43] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(27, 50) - (t - Z[43]), ohne: [0, 1, 2, 3, 4] }); SPRUCH.visible = true; clownReihe(t, { fall: Z[43] + 0.2 });
  for (let i = 0; i < 8; i++) stell(PASS[i], VOR(10.2 + (i % 3), 0.3, -6 - i * 1.7), -Math.PI / 2 - 0.3, { ges: "lachen", neig: 0.3 * (0.5 + 0.5 * lauf(t, i, 9)), armL: i % 2 ? 2.6 : 0.6, armR: i % 2 ? 2.6 : 0.6 });
  zaehler(Math.round(B.zaehlen(t, wz("sechstausendvierhundert", 43) - 1.2, E[43], 4000, 6400))); kamera.fahrt(q, VOR(17, 6, 2), VOR(16, 6.4, 0), VOR(6.5, 1.4, -9), VOR(6.5, 1.4, -10), 52); wisch(t, 43); });
// 44 Backstube: Opa knetet Teig, als wäre nichts (Kamera vom Laden durch den Durchgang)
sh(E[44] + 0.1, (t, q) => { laden(); stell(opa, LA.pos(7.2, 0, -2.4), 0, { ges: "ernst", armL: 1.0 + 0.3 * lauf(t, 0, 3), armR: 1.0 + 0.3 * lauf(t, 2, 3), neig: 0.2 }); TEIG.scale.set(1 + 0.1 * lauf(t, 1, 3), 0.45, 1);
  stell(papa, LA.pos(-3, 0, -0.6), 0.3, { ges: "lachen", armR: 1.6 }); stell(frau1, LA.pos(-3, 0, 3.4), Math.PI, { ges: "lachen", neig: 0.2 * Math.max(0, lauf(t, 0, 8)) });
  kamera.fahrt(q, LA.pos(2.6, 4.6, 6.0), LA.pos(3.2, 4.2, 4.4), LA.pos(7, 3, -2), LA.pos(7.2, 3.2, -2.4), 48); wisch(t, 44); });
// 45 Ich halte Opa mein lustigstes Grimassen-Brötchen hin – er zuckt nicht mal
sh(E[45] + 0.1, (t, q) => { laden(); stell(opa, LA.pos(7.2, 0, -2.4), 0, { ges: "ernst", armL: 1.0, armR: 1.0 + 0.2 * lauf(t, 0, 3), neig: 0.15 }); stell(ich, LA.pos(5.6, 0, 0.2), 2.4, { ges: "lachen", armR: 1.8, armRz: -0.2 });
  const g = GRIM[0]; g.visible = true; g.position.copy(Fg.handPos(ich, true)).add(V(0, 0.4, 0)); g.rotation.y = ich.rotation.y; kamera.fahrt(q, LA.pos(9.6, 4.0, 2.4), LA.pos(9.2, 3.8, 1.8), LA.pos(6.4, 3.2, -1.2), LA.pos(6.6, 3.4, -1.2), 44); wisch(t, 45); });
// 46 Opa (nah): „Lachen ist nicht immer lustig, mein Junge.“
sh(E[46] + 0.1, (t, q) => { laden(); stell(opa, LA.pos(7.2, 0, -2.4), 0.5, { ges: "reden", armL: 0.8, armR: 0.8, kopfNeig: 0.1 }); stell(ich, LA.pos(5.6, 0, 0.2), 2.4, { ges: "traurig", armR: 0.6 }); nahK(q, opa, 5.0, -1.2, 0, 40); wisch(t, 46); });
// 47 Opas Zimmer: Opa schiebt schnell eine alte Holzkiste unters Bett, ich schaue durch die Tür
sh(E[47] + 0.1, (t, q) => { zimmerTag(); const u = ease((t - Z[47] - 0.5) / 1.6); KISTE.visible = true; KISTE.position.copy(ZI(lerp(1.4, -1.8, u), 0.02, 1.0)); KISTE.rotation.y = RZ + Math.PI / 2; KISTE.scale.set(0.9, 0.35, 0.9);
  stell(opa, ZI(lerp(3.6, 1.2, u), 0, 1.0), RZ - Math.PI / 2, { ges: "angst", neig: 0.55, armL: 1.3, armR: 1.3 }); stell(ich, ZI(4.4, 0, -4.4), RZ - 0.4, { ges: "staunen", kopfDreh: 0.2 });
  kamera.fahrt(q, ZI(5.2, 5.4, 5.0), ZI(4.8, 5.0, 4.4), ZI(0.6, 1.0, 0.4), ZI(0.2, 1.0, 0.6), 56); wisch(t, 47); });
// 48 Draußen vor dem Schaufenster: Grau schaut auf unsere Uhr und flüstert ins Telefon
sh(E[48] + 0.3, (t, q) => { baeckereiTag(t, { uhrSek: rest(26, 10) - (t - Z[48]), ohne: [0, 1, 2, 3] }); SPRUCH.visible = true; stell(grau, VOR(2.0, 0.3, 4.8), -Math.PI / 2 + 0.6, { ges: "ernst", armR: 2.5, armRz: -0.1, kopfDreh: -0.2 });
  limoSetzen(P(-3.2, 0.05, BZ + 18), Math.PI); kamera.fahrt(q, VOR(7.2, 4.0, 2.4), VOR(6.6, 4.1, 2.8), VOR(0.5, 4.4, 3.4), VOR(1.0, 4.2, 4.2), 46); wisch(t, 48); });

// ===================== SAMSTAG, 20:00 – noch 22 Stunden =====================
KANONE.position.set(54.5, 0.28 + 1.6, 4.6); KANONE.rotation.y = -Math.PI / 2;   // auf der Bühne vorn rechts, Rohr zeigt über die Menge (−x)
const show = (t, o = {}) => { abend(); ABEND_L(); BUEHNE.visible = true; KANONE.visible = o.kanone !== false; Z_.vignette = 0.4;
  masse(t, { anteil: o.anteil ?? 0.62, modus: o.modus ?? "stehen", modusFn: o.modusFn, blick: { x: 56, z: 0 }, ohne: (x, z) => x < 13 || (o.ohne && o.ohne(x, z)) }); };
const KAN_MUND = () => { KANONE.updateMatrixWorld(true); return P(54.5 - 2.2, 0.28 + 1.6 + 4.6, 4.6); };
const reiheWeint = (t, t0, v = 9) => (p) => (t > t0 + (p.x - 50) * -1 / v ? "weinen" : "stehen");      // vorne (nah an der Bühne) zuerst
// 49 Acht Uhr abends: große Lach-Show, 3.000 Leute, ich winke auf der Bühne
sh(E[49] + 0.1, (t, q) => { show(t); stell(ich, BUE(-3.6, 0, -1), -Math.PI / 2, { ges: "lachen", armR: 2.6 + 0.3 * lauf(t, 0, 5), armL: 0.5 }); stell(ben, BUE(-3.2, 0, 1.6), -Math.PI / 2 - 0.2, { ges: "lachen", armL: 2.6, armR: 2.6 });
  Z_.zaehler = { wert: B.T({ de: "Sa 20:00", en: "Sat 8 PM" }), farbe: "gelb", einheit: "" }; kamera.fahrt(q, PLATZ(18, 18, -16), PLATZ(22, 14, -12), BUE(-2, 1, 0), BUE(-2, 2, 0), 52); wisch(t, 49); });
// 50 Uns fehlen nur noch 3.600 € – Zähler 6.400 von 10.000, Papa prüft nervös die Kanone, Mama verteilt Brötchen
sh(E[50] + 0.1, (t, q) => { show(t); zaehler(6400); Z_.plus = { text: B.T({ de: "noch 3.600 €", en: "€3,600 to go" }), t0: wz("dreitausendsechshundert", 50) - 0.3, farbe: "gelb" };
  stell(papa, BUE(-0.4, 0, 3.4), -Math.PI / 2 + 0.9, { ges: "schwitzen", armR: 1.4 + 0.3 * lauf(t, 0, 3), neig: 0.2 }); stell(mama, BUE(-3.8, 0, -3.6), -Math.PI / 2, { ges: "froh", armR: 1.6, armL: 0.4 + 0.5 * Math.max(0, lauf(t, 0, 3)) });
  kamera.fahrt(q, BUE(-8.4, 3.4, 0.6), BUE(-8.0, 3.2, 1.0), BUE(-1.2, 3, 1.6), BUE(-1.0, 3, 2.0), 48); wisch(t, 50); });
// 51 Papa jongliert zwölf Brötchen, Ben reitet auf dem Hamburger-Hund durchs Publikum
sh(E[51] + 0.1, (t, q) => { show(t, { modus: "lachen", ohne: nicht(PLATZ(44, -4), 3) }); stell(papa, BUE(-3.4, 0, -1.2), -Math.PI / 2, { ges: "lachen", armL: 1.8 + 0.6 * lauf(t, 0, 7), armR: 1.8 + 0.6 * lauf(t, Math.PI, 7) });
  GRIM.forEach((g, i) => { g.visible = true; const a = t * 4 + i / 12 * Math.PI * 2; g.position.copy(BUE(-4.2, 5.2 + Math.sin(a) * 1.6, -1.2 + Math.cos(a) * 1.6)); g.rotation.set(0, -Math.PI / 2, a); });
  const hp = PLATZ(lerp(30, 46, (t - Z[51]) / 4.7), -4 + Math.sin(t) * 1.5); hundSetzen(hp, Math.PI / 2, t, 1); HUND.scale.setScalar(1.25); stell(ben, hp.clone().add(V(0, 2.0, 0)), Math.PI / 2, { sitz: 1, ges: "lachen", armR: 2.6, armL: 0.8 });
  kamera.fahrt(q, PLATZ(24, 6, 10), PLATZ(26, 6, 8), BUE(-3, 3, -1), BUE(-3, 3.4, -1.4), 50); wisch(t, 51); });
// 52 7.000 – 8.000 – 9.200: Zähler rast, Menge lacht und klatscht, noch 800
sh(E[52] + 0.1, (t, q) => { show(t, { modus: "lachen" }); const z = t < wz("Achttausend", 52) ? 7000 : t < wz("Neuntausendzweihundert", 52) ? 8000 : 9200; zaehler(z);
  if (t > wz("achthundert", 52) - 0.4) Z_.plus = { text: B.T({ de: "noch 800 €", en: "€800 to go" }), t0: wz("achthundert", 52) - 0.4, farbe: "gelb" }; stell(ich, BUE(-3.8, 0, 0.4), -Math.PI / 2, { ges: "lachen", armL: 2.6, armR: 2.6, huepf: 0.3 * Math.max(0, lauf(t, 0, 7)) });
  kamera.luft(q, BUE(-12, 0, 0), 30, 26, 10, 8, -2.0, -1.6, 54); wisch(t, 52); });
// 53 Hinter der Bühne: Graus Fahrer stellt einen schweren Sack an unsere Kanone – ich sehe es und denke: Popcorn
sh(E[53] + 0.1, (t, q) => { show(t, { modus: "lachen" }); const u = ease((t - Z[53]) / 2.4); geh(fahrer, BUE(3.6, 0, 8.5), BUE(1.6, 0, 5.4), t, Z[53], Z[53] + 2.4, { ges: "ernst", armL: 1.0, armR: 1.0, neig: 0.2 });
  KANONE.userData.sack.visible = u > 0.98; if (u < 0.98) { ZSACK.visible = true; ZSACK.position.copy(Fg.handPos(fahrer, true)).add(V(0, -0.4, 0.4)); ZSACK.scale.setScalar(0.8); ZSACK.rotation.y = fahrer.rotation.y; }
  stell(ich, BUE(-1.8, 0, 2.6), 0.6, { ges: "froh", kopfDreh: 0.4, armR: 0.4 }); kamera.fahrt(q, BUE(-4.4, 3.2, -1.6), BUE(-4.0, 3.0, -1.2), BUE(1.6, 1.8, 5.6), BUE(1.4, 1.8, 5.4), 46); wisch(t, 53); });
// 54 Der Höhepunkt: Papa präsentiert die Konfetti-Kanone (Backofen + Laubbläser), dreht an der Kurbel
sh(E[54] + 0.1, (t, q) => { show(t); KANONE.userData.sack.visible = true; stell(papa, BUE(-2.6, 0, 6.6), -Math.PI / 2 + 0.6, { ges: "lachen", armR: 2.3, armRz: -0.4, armL: 1.0 + 0.4 * lauf(t, 0, 4) });
  stell(ich, BUE(-3.8, 0, 2.2), -Math.PI / 2 + 0.3, { ges: "froh", armL: 0.5 }); kamera.fahrt(q, BUE(-9.6, 3.6, 3.0), BUE(-9.0, 3.4, 3.4), BUE(-2.6, 3, 5.4), BUE(-2.4, 3.2, 5.0), 48); wisch(t, 54); });
// 55 Ben zählt runter: drei, zwei, eins (Finger), die Menge zählt mit
sh(E[55] + 0.1, (t, q) => { show(t, { modus: "jubel" }); KANONE.userData.sack.visible = true; const k = t < wz("Zwei", 55) ? 3 : t < wz("Eins", 55) ? 2 : 1; stell(ben, BUE(-3.6, 0, 3.6), -Math.PI / 2, { ges: "schreien", armR: 2.8, armL: k > 1 ? 2.2 : 0.4 });
  Z_.zaehler = { wert: String(k), farbe: "gelb", einheit: "" }; nahK(q, ben, 5.0, -0.8, 0.2, 42); wisch(t, 55); });
// 56 Bumm! Eine riesige Wolke regnet auf 3.000 Menschen herunter (Totale)
sh(E[56] + 0.1, (t, q) => { show(t, { modus: "jubel" }); KANONE.userData.sack.visible = true; wolke(t, Z[56] + 0.1, true, KAN_MUND()); stell(papa, BUE(-1.2, 0, 7.2), -Math.PI / 2 + 0.4, { ges: "lachen", armL: 2.6, armR: 2.6 });
  kamera.fahrt(q, PLATZ(14, 12, 22), PLATZ(15, 14, 20), PLATZ(40, 4, 2), PLATZ(40, 6, 2), 56); wisch(t, 56); });
// 57 Aber es war kein Konfetti: Nahaufnahme – beige Pulver rieselt auf eine Frau in der ersten Reihe
sh(E[57] + 0.15, (t, q) => { show(t, { ohne: nicht(PLATZ(49, 2), 4) }); wolke(t, Z[56] + 0.1, true, KAN_MUND()); stell(frau1, PLATZ(49, 2), Math.PI / 2, { ges: "staunen", armR: 1.6, kopfNeig: -0.3 });
  nahK(q, frau1, 4.6, 1.0, 0.6, 44); wisch(t, 57); });
// 58 Es war Zwiebelpulver. Zwanzig Kilo. (leerer Sack neben der Kanone, Aufschrift)
sh(E[58] + 0.1, (t, q) => { show(t); wolke(t, Z[56] + 0.1, true, KAN_MUND()); ZSACK.visible = true; ZSACK.position.copy(BUE(-1.0, 0, 6.4)); ZSACK.rotation.y = -Math.PI / 2; ZSACK.scale.set(0.9, 0.7 + 0.25 * (1 - ease((t - Z[58]) / 2)), 0.9);
  stell(ich, BUE(-2.6, 0, 7.6), -Math.PI / 2 + 2.6, { ges: "angst", armL: 2.4, armR: 2.4, armLz: 0.3, armRz: -0.3 }); kamera.fahrt(q, BUE(-4.4, 1.8, 5.2), BUE(-3.8, 1.6, 5.6), BUE(-1.0, 1.0, 6.4), BUE(-1.0, 1.0, 6.4), 40); wisch(t, 58); });
// 59 Erst schnieft eine Frau in der ersten Reihe, dann ihr Mann, dann die ganze Reihe
sh(E[59] + 0.1, (t, q) => { const t0 = Z[59] + 0.4; show(t, { modusFn: reiheWeint(t, t0 + 2.2, 3), ohne: nicht(PLATZ(49, 1), 4) }); wolke(t, Z[56] + 0.1, true, KAN_MUND());
  stell(frau1, PLATZ(49, 2), Math.PI / 2 - 0.2, { ges: t > t0 ? "weinen" : "staunen", armL: t > t0 ? 2.5 : 0.4, armR: t > t0 ? 2.5 : 0.4, armLz: 0.3, armRz: -0.3 }); const t1 = wz("Mann", 59);
  stell(mann1, PLATZ(49, -0.4), Math.PI / 2 + 0.2, { ges: t > t1 ? "weinen" : "staunen", armL: t > t1 ? 2.5 : 0.3, armR: t > t1 ? 2.5 : 0.3, armLz: 0.3, armRz: -0.3 });
  kamera.fahrt(q, BUE(-5, 3.0, 3.6), BUE(-5.4, 3.2, 2.6), PLATZ(47, 3, 0.8), PLATZ(44, 3, 0), 46); wisch(t, 59); });
// 60 Nach einer Minute weinen 3.000 Menschen (Totale, jeder hält sich die Hände vors Gesicht)
sh(E[60] + 0.1, (t, q) => { show(t, { modus: "weinen" }); wolke(t, Z[56] - 3, true, KAN_MUND()); kamera.luft(q, PLATZ(36, 2, 0), 44, 40, 20, 16, -2.1, -2.5, 56); wisch(t, 60); });
// 61 Für jeden von ihnen muss ich bezahlen – „−100 €“ über meinem Kopf, ich auf der Bühne erstarrt
sh(E[61] + 0.1, (t, q) => { show(t, { modus: "weinen" }); stell(ich, BUE(-3.4, 0, 1.2), -Math.PI / 2, { ges: "angst", armL: 0.4, armR: 0.4 }); if (t > wz("bezahlen", 61) - 0.3) kz(ich, "−100 €", ROT, 1.3);
  nahK(q, ich, 8.0, 1.6, 0.4, 46); wisch(t, 61); });
// 62 Minus hundert, minus hundert … die Zahl über meinem Kopf wird rot und immer länger
sh(E[62] + 0.1, (t, q) => { show(t, { modus: "weinen" }); stell(ich, BUE(-3.4, 0, 1.2), -Math.PI / 2, { ges: "weinen", armL: 2.4, armR: 2.4, armLz: 0.35, armRz: -0.35 });
  const w = Math.round(B.zaehlen(t, Z[61], E[62], 9200, -293600)); kz(ich, zahlStr(w), ROT, 1.2 + 0.5 * ease((t - Z[62]) / 4)); zaehler(w);
  kamera.fahrt(q, BUE(-9, 2.4, -2.5), BUE(-9.6, 2.6, -2.0), Fg.kopfPos(ich).add(V(0, 1.4, 0)), Fg.kopfPos(ich).add(V(0, 2.2, 0)), 46); wisch(t, 62); });
// 63 Am Ende: −293.600 € – eine Zahl, die ich nicht aussprechen kann (Kamera weiter weg, die Zahl riesig)
sh(E[63] + 0.3, (t, q) => { show(t, { modus: "weinen" }); stell(ich, BUE(-3.4, 0, 1.2), -Math.PI / 2, { ges: "traurig", armL: 0.2, armR: 0.2, kopfNeig: 0.3 }); kz(ich, "−293.600 €", ROT, 1.9); zaehler(-293600);
  stell(ben, BUE(-2.4, 0, 3.0), -Math.PI / 2 - 0.4, { ges: "angst", armL: 2.4, armR: 2.4 }); kamera.fahrt(q, PLATZ(45, 5.4, 7), PLATZ(44, 6.0, 7), BUE(-3.4, 4, 1.4), BUE(-3.4, 5, 1.4), 50); wisch(t, 63); });
// 64 Ganz hinten neben der Limousine: Herr Grau mit einem leeren Zwiebelsack in der Hand
const LIMO_ABEND = P(6.0, 0.05, -6);
sh(E[64] + 0.1, (t, q) => { show(t, { modus: "weinen" }); limoSetzen(LIMO_ABEND, Math.PI); stell(grau, P(10.2, 0.28, -3.2), Math.PI / 2 + 0.3, { ges: "ernst", armR: 1.2 }); inHand(ZSACK, grau, true, -0.6, 0.6); ZSACK.scale.y = 0.4;
  stell(fahrer, P(7.4, 0.05, -1.2), Math.PI / 2, { ges: "ernst" }); kamera.fahrt(q, PLATZ(22, 3.4, -2), PLATZ(21, 3.4, -2.6), P(10, 3, -3), P(10, 3.2, -3.2), 44); wisch(t, 64); });
// 65 Er lässt den Sack fallen, zeigt Richtung Uhr an unserer Tür und steigt ein
sh(E[65] + 0.1, (t, q) => { show(t, { modus: "weinen" }); limoSetzen(LIMO_ABEND, Math.PI); const tF = Z[65] + 0.8, tZ = wz("gezeigt", 65) - 0.4, tE = wz("eingestiegen", 65) - 0.6;
  if (t < tF) inHand(ZSACK, grau, true, -0.6, 0.6); else { ZSACK.visible = true; ZSACK.position.copy(P(10.6, 0.28, -2.6)); ZSACK.rotation.set(0, 0, 1.4); ZSACK.scale.set(0.6, 0.3, 0.6); }
  if (t < tE) stell(grau, P(10.2, 0.28, -3.2), Math.PI / 2 + (t > tZ ? -2.6 : 0.3), { ges: "ernst", armR: t > tZ ? 2.0 : 0.5, armRz: t > tZ ? -0.2 : 0 }); else geh(grau, P(10.2, 0.28, -3.2), P(7.6, 0.05, -4.6), t, tE, tE + 1.2, { ges: "ernst" });
  kamera.fahrt(q, P(18, 3.6, 3), P(17.4, 3.6, 2.4), P(9, 3, -4), P(8.4, 3, -4.6), 46); wisch(t, 65); });
// 66 Ben hängt sich Zwiebelringe an die Ohren und macht Faxen – ich kann nicht mal lächeln
sh(E[66] + 0.1, (t, q) => { show(t, { modus: "weinen", anteil: 0.4 }); RINGE.forEach(r => r.visible = true); stell(ben, BUE(-2.6, 0, 2.6), -Math.PI / 2 - 1.2, { ges: "lachen", armL: 2.4 + 0.4 * lauf(t, 0, 6), armR: 2.4 + 0.4 * lauf(t, 1, 6), kopfNeig: 0.25 * lauf(t, 0, 3), huepf: 0.2 * Math.max(0, lauf(t, 0, 6)) });
  stell(ich, BUE(-3.0, 0, 0.6), 0.6, { sitz: 1, ges: "traurig", kopfNeig: 0.3 }); ich.position.y -= 0.6; kamera.fahrt(q, BUE(-7.4, 3.0, 0.8), BUE(-7.0, 2.8, 1.2), BUE(-2.8, 2.4, 1.6), BUE(-2.8, 2.4, 1.6), 46); wisch(t, 66); });
// 67 Papa deckt die Kanone langsam mit einer Decke zu, Mama steht stumm daneben
sh(E[67] + 0.1, (t, q) => { show(t, { modus: "still", anteil: 0.2 }); KANONE.userData.decke.visible = true; const u = ease((t - Z[67]) / 2.6); KANONE.userData.decke.position.y = lerp(4.6, 2.45, u); KANONE.userData.decke.scale.set(1, 1, 1);
  stell(papa, BUE(-2.4, 0, 3.2), -Math.PI / 2 + 0.7, { ges: "traurig", armL: lerp(2.2, 1.2, u), armR: lerp(2.2, 1.2, u), neig: 0.25 }); stell(mama, BUE(-3.4, 0, 6.8), -Math.PI / 2 + 2.6, { ges: "traurig", kopfNeig: 0.3 });
  kamera.fahrt(q, BUE(-8.6, 3.4, 4.6), BUE(-8.2, 3.2, 4.2), BUE(-1.8, 2.8, 4.4), BUE(-1.8, 2.6, 4.6), 46); wisch(t, 67); });
// 68 Es war vorbei: unsere Bäckerei in der Nacht, die Uhr zeigt 22:00:00, ich sitze auf der Stufe, die letzten Leute gehen
sh(E[68] + 0.1, (t, q) => { abend(); Wt.U.uAbend.value = 1; Wt.hemi.intensity = 0.55; ABEND_L(); uhrZeigen(rest(22) - (t - Z[68]), true); stell(ich, VOR(3.8, 0.3, 1.6), Math.PI / 2, { sitz: 1, ges: "traurig", kopfNeig: 0.35, armL: 0.6, armR: 0.6 }); ich.position.y -= 0.55;
  for (let i = 0; i < 4; i++) geh(PASS[i], P(8.6 - (i % 2) * 1.2, 0.3, BZ - 2 + i * 3), P(8.6 - (i % 2) * 1.2, 0.3, BZ + 40 + i * 3), t, Z[68] - i * 0.7, E[68] + 4, { ges: "traurig" });
  kamera.fahrt(q, VOR(10, 2.4, -1.6), VOR(9.4, 2.3, -1.0), VOR(3.6, 1.8, 1.7), VOR(3.6, 1.9, 1.8), 46); wisch(t, 68); });
// 69 Mitten in der Nacht: Opas Hand öffnet die Holzkiste, ich stehe im Schlafanzug in der Tür
sh(E[69] + 0.3, (t, q) => { zimmerNacht(8); KISTE.visible = true; KISTE.position.copy(ZI(2.3, 0.02, 0.8)); KISTE.rotation.y = RZ + Math.PI / 2; KISTE.scale.set(0.9, 0.6, 0.9); KISTE.userData.deckel.rotation.x = -1.2 * ease((t - wz("aufgemacht", 69) + 0.6) / 0.8);
  opaBett("traurig", { armL: 0.7 + 0.3 * ease((t - Z[69]) / 2), armR: 0.7 + 0.3 * ease((t - Z[69]) / 2), kopfNeig: 0.45, neig: 0.4 }); opa.rotation.y += 0; stell(ichPyj, ZI(4.4, 0, -4.4), RZ - 0.5, { ges: "staunen" });
  kamera.fahrt(q, ZI(5.2, 4.4, -2.4), ZI(5.0, 4.2, -2.0), ZI(0.9, 3.4, 0.6), ZI(1.4, 2.6, 0.7), 52); Z_.vignette = 0.55; wisch(t, 69); });

// ===================== SAMSTAG, 23:00 – noch 19 Stunden =====================
const opaKiste = (t, o = {}) => { zimmerNacht(10); opaBett(o.ges ?? "traurig", o); KISTE.visible = true; KISTE.position.copy(ZI(2.3, 0.02, 0.8)); KISTE.rotation.y = RZ + Math.PI / 2; KISTE.scale.set(0.9, 0.6, 0.9); KISTE.userData.deckel.rotation.x = -1.4;
  stell(ichPyj, ZI(0.3, 0.9, 3.2), RZ + Math.PI / 2 - 0.3, { sitz: 1, ges: o.ich ?? "staunen", kopfDreh: -0.3, armL: 0.6 }); Z_.vignette = 0.55; };
// 70 Opa sitzt auf dem Bett; in der Kiste liegt ein altes rotes Furzkissen mit Flicken
sh(E[70] + 0.1, (t, q) => { opaKiste(t); KISSEN.visible = true; KISSEN.position.copy(ZI(2.3, 0.62, 0.8)); KISSEN.rotation.y = RZ; KISSEN.scale.setScalar(1.2);
  kamera.fahrt(q, ZI(4.8, 4.2, 3.6), ZI(4.4, 3.8, 3.0), ZI(1.0, 2.6, 0.8), ZI(2.2, 0.9, 0.8), 50); wisch(t, 70); });
// 71 Ein Foto: zwei Jungs Arm in Arm, beide mit Zahnlücke – Opa hält es, Kamera auf das Foto
sh(E[71] + 0.1, (t, q) => { opaKiste(t, { armR: 1.9, armL: 1.9 }); FOTO.visible = true; const h = Fg.handPos(opa, true); FOTO.position.copy(lerpV(h, Fg.handPos(opa, false), 0.5)).add(V(0, 0.55, 0)); FOTO.lookAt(Wt.cam.position); FOTO.scale.setScalar(1.1);
  const fp = FOTO.position.clone(); kamera.fahrt(q, fp.clone().add(V(2.4, 1.0, 1.8)), fp.clone().add(V(1.4, 0.5, 1.1)), fp, fp, 42); FOTO.lookAt(Wt.cam.position); wisch(t, 71); });
// 72 Der andere hatte einen kleinen grauen Hut auf (Kamera ganz nah auf den Jungen mit Hut)
sh(E[72] + 0.45, (t, q) => { opaKiste(t, { armR: 1.9, armL: 1.9 }); FOTO.visible = true; const h = Fg.handPos(opa, true); FOTO.position.copy(lerpV(h, Fg.handPos(opa, false), 0.5)).add(V(0, 0.55, 0)); FOTO.scale.setScalar(1.1);
  const fp = FOTO.position.clone(); const kp = lerpV(fp.clone().add(V(1.3, 0.5, 1.0)), fp.clone().add(V(0.6, 0.25, 0.45)), easeIO(q)); FOTO.lookAt(kp); FOTO.updateMatrixWorld(true); const ziel = FOTO.localToWorld(V(0.16, 0.12, 0)); blick(kp, ziel); Wt.cam.fov = 36; wisch(t, 72); });
// 73 Opa: „Gustav Grau war mein bester Freund.“ (nah, ich daneben)
sh(E[73] + 0.1, (t, q) => { opaKiste(t, { ges: "reden", ich: "traurig" }); nahK(q, opa, 5.0, -1.4, 0, 40); wisch(t, 73); });
// Rückblende Aula (vor 60 Jahren, warm getönt)
const auluft = () => { Al.raumlicht(AU, 34, "#ffe0b0"); frueher(); Wt.hemi.intensity = 0.8; LZ(() => licht(1.1, "#ffe0b0", 0.6, "#ffffff")); };
const STUHL_A = AUp(0, 2.2, -25.5); const stuhlA = O.stuhl ? O.stuhl() : box(1.2, 2, 1.2, std({ color: "#5a3a22" })); stuhlA.position.copy(STUHL_A); Wt.scene.add(stuhlA); stuhlA.visible = false;
// 74 Bei der Schulaufführung lege ich (Opa als Kind) Gustav das Kissen auf den Stuhl – vor der ganzen Schule
sh(E[74] + 0.1, (t, q) => { auluft(); AU.kinder(1, 0, t); stuhlA.visible = true; const u = ease((t - Z[74] - 0.5) / 1.6); KISSEN.visible = true; KISSEN.scale.setScalar(1.0);
  stell(opaKind, AUp(lerp(-3.4, -1.4, u), 2.2, -24.6), lerp(1.2, 0.4, u), { ges: "lachen", neig: 0.4 * u, armR: 1.2 + 0.4 * u }); KISSEN.position.copy(u < 1 ? Fg.handPos(opaKind, true).add(V(0, 0.2, 0.3)) : STUHL_A.clone().add(V(0, 1.15, 0)));
  geh(gustav, AUp(6, 2.2, -27.5), AUp(1.4, 2.2, -26.5), t, Z[74], E[74] - 0.6, { ges: "froh" }); kamera.fahrt(q, AUp(-6, 5.4, -14), AUp(-5, 5.0, -16), AUp(0, 3.4, -25.5), AUp(0, 3.6, -25.5), 50); wisch(t, 74); });
// 75 600 Kinder lachen über Gustav, Gustav weint und rennt von der Bühne
sh(E[75] + 0.1, (t, q) => { auluft(); AU.kinder(1, 0.35, t); stuhlA.visible = true; KISSEN.visible = true; KISSEN.position.copy(STUHL_A.clone().add(V(0, 1.15, 0))); KISSEN.scale.set(1.15, 0.45, 1.15);
  const tR = wz("gerannt", 75) - 1.0; if (t < tR) stell(gustav, STUHL_A.clone().add(V(0, 0.15, 0)), 0, { sitz: 1, ges: t > wz("geweint", 75) - 0.3 ? "weinen" : "staunen", armL: 2.4, armR: 2.4 }); else geh(gustav, STUHL_A.clone().add(V(0, 0, 0.5)), AUp(14, 2.2, -27), t, tR, tR + 1.6, { ges: "weinen", armL: 2.4 }, true);
  stell(opaKind, AUp(-2.2, 2.2, -24.4), 0.4, { ges: t > wz("geweint", 75) ? "angst" : "lachen", neig: t > wz("geweint", 75) ? 0 : 0.3 });
  kamera.fahrt(q, AUp(0, 6, 2), AUp(0, 5.2, -4), AUp(0, 3, -24), AUp(2, 3, -25), 54); wisch(t, 75); });
// 76 Opa (Kind) muss 100 € bezahlen – sein ganzes Erspartes aus der Spardose, „−100 €“ rot über ihm
sh(E[76] + 0.1, (t, q) => { auluft(); AU.kinder(0.4, 0, t); stell(opaKind, AUp(-8, 0, -20.2), 0.5, { ges: "traurig", armL: 1.4, armR: 1.4, kopfNeig: 0.3 }); if (t > wz("hundert", 76) - 0.3) kz(opaKind, "−100 €", ROT, 1.1);
  stell(PASS[4], AUp(-6.4, 0, -18.8), -2.4, { ges: "ernst", armR: 1.5 }); scheine(t, wz("Euro", 76) - 0.2, Fg.handPos(opaKind, true), Fg.handPos(PASS[4], true), true);
  kamera.fahrt(q, AUp(-11, 5.6, -13), AUp(-10.4, 5.2, -13.8), AUp(-7.6, 2.4, -19.8), AUp(-7.6, 2.6, -19.8), 48); wisch(t, 76); });
// 77 Gustav dreht sich weg und geht – sechzig Jahre lang kein Wort (Schulhof, Gustav geht, Opa-Kind bleibt stehen)
sh(E[77] + 0.1, (t, q) => { tag(); TAG_L(); frueher(); stell(opaKind, PLATZ(30, 6), -2.6, { ges: "traurig", armR: 1.4 + 0.2 * lauf(t, 0, 3), armRz: -0.3 }); geh(gustav, PLATZ(28, 3), PLATZ(18, -14), t, Z[77], E[77] + 2, { ges: "ernst" });
  kamera.fahrt(q, PLATZ(36, 3.0, 10), PLATZ(35, 3.2, 9), PLATZ(26, 2, 0), PLATZ(22, 2, -6), 50); wisch(t, 77); });
// 78 Opa (jetzt, nah): „Seitdem lache ich nicht mehr …“
sh(E[78] + 0.1, (t, q) => { opaKiste(t, { ges: "traurig", ich: "traurig", kopfNeig: 0.35 }); KISSEN.visible = true; KISSEN.position.copy(Fg.handPos(opa, true).add(V(0.2, 0.3, 0))); KISSEN.scale.setScalar(1.1); nahK(q, opa, 4.6, 1.2, -0.1, 40); wisch(t, 78); });
// 79 Und auf einmal verstand ich alles (ich, nah, Augen weit)
sh(E[79] + 0.1, (t, q) => { opaKiste(t, { ges: "traurig", ich: "staunen" }); nahK(q, ichPyj, 4.2, 1.2, 0.3, 42); wisch(t, 79); });
// 80 Grau allein nachts auf einer Bank am leeren Platz, das Witzebuch auf dem Schoß, schaut zu unserer Bäckerei
sh(E[80] + 0.1, (t, q) => { abend(); Wt.U.uAbend.value = 1; Wt.hemi.intensity = 0.4; NACHT_L(); stell(grau, PLATZ(30, -13.4), Math.PI, { sitz: 1, ges: "traurig", armL: 1.0, armR: 1.0, kopfNeig: 0.2 }); grau.position.y += 0.35;
  BUCH.visible = true; BUCH.position.copy(PLATZ(30, -12.6).add(V(0, 2.0, 0))); BUCH.rotation.set(0, Math.PI, 0); BUCH.scale.setScalar(0.9); uhrZeigen(rest(19) - (t - Z[80]), true);
  kamera.fahrt(q, PLATZ(36, 4.5, -2), PLATZ(35, 4.0, -4), PLATZ(30, 2.6, -13), PLATZ(30, 2.8, -13.4), 46); wisch(t, 80); });
// 81 Ich nehme das alte Kissen – Idee (Gesicht hellt sich auf)
sh(E[81] + 0.1, (t, q) => { opaKiste(t, { ges: "traurig", ich: t > wz("Plan", 81) - 0.4 ? "idee" : "ernst" }); stell(ichPyj, ZI(2.4, 0, -1.4), RZ + Math.PI / 2, { ges: t > wz("Plan", 81) - 0.4 ? "idee" : "ernst", armR: 1.3, armL: 1.3 });
  KISSEN.visible = true; KISSEN.position.copy(lerpV(Fg.handPos(ichPyj, true), Fg.handPos(ichPyj, false), 0.5).add(V(0, 0.05, 0))); KISSEN.scale.setScalar(1.2); kamera.fahrt(q, ZI(5.5, 3.4, -1.8), ZI(5.3, 3.2, -1.5), Fg.kopfPos(ichPyj).add(V(0, -0.6, 0)), Fg.kopfPos(ichPyj).add(V(0, -0.4, 0)), 50); wisch(t, 81); });
// 82 Ich halte das Kissen ans Fenster, draußen die Stadt: „das größte Furzkissen der Welt – bis morgen um sechs“
sh(E[82] + 0.3, (t, q) => { zimmerNacht(8); Rq.ZIMMER.lichterkette.visible = true; stell(ichPyj, ZI(0, 0, -4.4), RZ + Math.PI, { ges: "idee", armL: 2.4, armR: 2.4 }); KISSEN.visible = true; KISSEN.position.copy(lerpV(Fg.handPos(ichPyj, true), Fg.handPos(ichPyj, false), 0.5).add(V(0, 0.5, 0))); KISSEN.scale.setScalar(1.3);
  KISSEN.scale.setScalar(1.3 + 0.6 * ease((t - wz("größte", 82) + 0.2) / 1.2)); kamera.fahrt(q, ZI(2.6, 4.0, 2.4), ZI(1.8, 3.6, 1.0), ZI(0, 3.2, -5), ZI(0, 3.4, -5.4), 48); wisch(t, 82); });

// ===================== SONNTAG, 6:00 – noch 12 Stunden =====================
const HUEPF_P = P(-1.5, 0.05, BZ + 2);
// 83 Sonntag früh: Papa, Ben und ich schneiden die alte Hüpfburg auf (vor der Bäckerei auf der Straße)
sh(E[83] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(12) - (t - Z[83]), ohne: [1, 3] }); HUEPF.visible = true; HUEPF.position.copy(HUEPF_P).sub(DG.position); HUEPF.rotation.y = 0.2;
  stell(papa, P(2.6, 0.05, BZ + 3), -Math.PI / 2, { ges: "ernst", armR: 1.4 + 0.3 * Math.abs(lauf(t, 0, 6)), neig: 0.2 }); inHand(SCHERE, papa, true, 0.1, 2.2); SCHERE.rotation.y = -Math.PI / 2;
  stell(ben, P(-1, 0.05, BZ - 2.4), 0, { ges: "froh", armL: 1.6 + 0.4 * lauf(t, 1, 5), armR: 1.6 }); stell(ich, P(-4.8, 0.05, BZ + 1), Math.PI / 2, { ges: "ernst", armR: 1.8, armL: 1.4 + 0.4 * lauf(t, 0, 5) });
  Z_.zaehler = { wert: B.T({ de: "So 6:00", en: "Sun 6 AM" }), farbe: "gelb", einheit: "" }; kamera.fahrt(q, P(10, 6, BZ + 14), P(9, 5.4, BZ + 12), P(-1, 1.6, BZ + 1), P(-1, 1.8, BZ + 1), 50); wisch(t, 83); });
// 84 Wir nähen, kleben und pumpen – das Kissen wächst auf fünf Meter (Ben pumpt mit dem Fuß)
sh(E[84] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(11, 40) - (t - Z[84]), ohne: [1, 3] }); const u = ease((t - Z[84]) / (E[84] - Z[84])); riese(HUEPF_P.clone().sub(DG.position).add(V(0, 0, 0)), 0.2, 0.95 * (1 - u), "#3a8ae8"); stell(ben, P(3.8, 0.05, BZ + 6), -Math.PI / 2, { ges: "lachen", huepf: 0.4 * Math.max(0, lauf(t, 0, 7)), armL: 1.2, armR: 1.2 }); stell(papa, P(-1.5, 0.05, BZ - 4.6), 0, { ges: "froh", armL: 1.6 + 0.4 * lauf(t, 0, 6), armR: 1.6 + 0.4 * lauf(t, 1, 6), neig: 0.2 });
  stell(ich, P(-5.2, 0.05, BZ + 4.6), Math.PI / 2 + 0.5, { ges: "lachen", armR: 2.2 }); kamera.fahrt(q, P(12, 5, BZ - 6), P(11, 5.6, BZ - 4), P(-1.5, 1.6, BZ + 2), P(-1.5, 2.4, BZ + 2), 50); wisch(t, 84); });
// 85 Mama malt es knallrot an, Opa sitzt daneben und hält den kleinen Flicken
const STUHL_O = O.stuhl ? O.stuhl() : null; if (STUHL_O) { Wt.scene.add(STUHL_O); STUHL_O.visible = false; }
sh(E[85] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(11, 20) - (t - Z[85]), ohne: [1, 3] }); const u = ease((t - Z[85]) / 3.5); RIESE.scale.setScalar(1); riese(HUEPF_P.clone().sub(DG.position), 0.2, 0, "#" + new THREE.Color("#3a8ae8").lerp(new THREE.Color("#d8222a"), u).getHexString());
  stell(mama, P(1.8, 0.05, BZ - 1.2), -1.0, { ges: "froh", armR: 1.6 + 0.6 * lauf(t, 0, 4), armRz: -0.3 }); if (STUHL_O) { STUHL_O.visible = true; STUHL_O.position.copy(VOR(2.6, 0.3, 4.6)); STUHL_O.rotation.y = Math.PI / 2 + 0.5; }
  stell(opa, VOR(2.6, 0.3 + 0.0, 4.6), Math.PI / 2 + 0.5, { sitz: 1, ges: "ernst", armR: 1.3, kopfNeig: 0.2 }); KISSEN.visible = false;
  kamera.fahrt(q, P(10, 4.0, BZ + 10), P(9, 4.0, BZ + 8.6), P(0, 2.4, BZ + 1), VOR(2.6, 2.6, 4.6), 50); wisch(t, 85); });
// 86 Um vier quietscht es: der Bagger kommt zwei Stunden zu früh, alle drehen sich um
sh(E[86] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(2) - (t - Z[86]), ohne: [0, 1, 2, 3, 4] }); riese(HUEPF_P.clone().sub(DG.position), 0.2, 0); const u = ease((t - Z[86]) / 3.0); baggerSetzen(4.5, lerp(BZ - 50, BZ - 14, u), 0, 0);
  for (const [f, p, ry] of [[papa, P(2.4, 0.05, BZ - 3), Math.PI], [mama, P(-4.4, 0.05, BZ - 3.4), Math.PI - 0.3], [ich, P(-0.6, 0.05, BZ - 4.4), Math.PI + 0.2], [ben, P(1.0, 0.05, BZ - 5.2), Math.PI - 0.2]]) stell(f, p, t > Z[86] + 0.5 ? ry : ry + Math.PI, { ges: t > Z[86] + 0.5 ? "angst" : "froh", armL: 0.5, armR: 0.5 });
  Z_.zaehler = { wert: B.T({ de: "So 16:00", en: "Sun 4 PM" }), farbe: "gelb", einheit: "" }; kamera.fahrt(q, P(-2, 3.4, BZ + 12), P(-2, 3.6, BZ + 10), P(2, 3, BZ - 20), P(3, 4, BZ - 16), 52); wisch(t, 86); });
// 87 Hinter dem Bagger: 10.000 Menschen auf dem Dorfplatz, Grau sitzt auf der Bühne auf seinem Stuhl
sh(E[87] + 0.1, (t, q) => { tag(); TAG_L(); Wt.U.uAbend.value = 0.5; BUEHNE.visible = true; masse(t, { modus: "stehen", blick: { x: 56, z: 0 } }); baggerSetzen(4.5, BZ, -Math.PI / 2, 0.2);
  stell(grau, BUE(0, 0.2, 4.5), -Math.PI / 2, { sitz: 1, ges: "ernst", armL: 0.8, armR: 0.8 }); kamera.fahrt(q, P(-4, 22, BZ + 14), P(2, 26, BZ + 4), P(34, 0, 0), P(40, 0, 0), 56); wisch(t, 87); });
// 88 Videowand: LIVE, Zuschauer zählen hoch – die halbe Welt sieht zu
sh(E[88] + 0.1, (t, q) => { tag(); TAG_L(); Wt.U.uAbend.value = 0.5; BUEHNE.visible = true; masse(t, { modus: "stehen", blick: { x: 36, z: -22 } }); vwZeichnen(Math.round(B.zaehlen(t, Z[88], E[88], 120000, 2300000)));
  kamera.fahrt(q, PLATZ(36, 9, 4), PLATZ(36, 9.6, 1), P(36, 11, -22.6), P(36, 11, -22.6), 50); wisch(t, 88); });
// 89 Unser Konto: −293.600 € – die Familie schaut sich an (Zähler rot)
sh(E[89] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(1, 58) - (t - Z[89]), ohne: [0, 1, 2, 3, 4] }); riese(HUEPF_P.clone().sub(DG.position), 0.2, 0); zaehler(-293600);
  stell(papa, P(2.4, 0.05, BZ - 3), -0.6, { ges: "traurig" }); stell(mama, P(-0.4, 0.05, BZ - 5.4), 0.4, { ges: "angst", armL: 1.6, armLz: 0.4 }); stell(ich, P(1.2, 0.05, BZ - 6.4), -0.2, { ges: "ernst" }); stell(ben, P(3.6, 0.05, BZ - 5.6), -0.9, { ges: "angst" });
  kamera.fahrt(q, P(1.4, 4.8, BZ - 13), P(1.4, 4.6, BZ - 12), P(1.4, 3, BZ - 4.6), P(1.4, 3, BZ - 4.6), 46); wisch(t, 89); });
// 90 300.000 Lacher in zwei Stunden mit einem Kissen – Ben und ich stemmen uns gegen das Riesenkissen und schieben los
sh(E[90] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(1, 57) - (t - Z[90]), ohne: [0, 1, 2, 3, 4] }); const u = ease((t - M(90, 0.6)) / 2.0); const rp = HUEPF_P.clone().sub(DG.position).add(V(u * 3, 0, -u * 2)); riese(rp, 0.2 + u * 0.3, 0);
  stell(ich, P(-5.4 + u * 3, 0.05, BZ + 2 - u * 2), Math.PI / 2, { ges: "ernst", armL: 1.6, armR: 1.6, neig: 0.35, ...(u > 0 && u < 1 ? { lauf: 1, phase: t * 5 } : {}) }); stell(ben, P(-4.6 + u * 3, 0.05, BZ + 5.4 - u * 2), Math.PI / 2 + 0.3, { ges: "ernst", armL: 1.6, armR: 1.6, neig: 0.35, ...(u > 0 && u < 1 ? { lauf: 1, phase: t * 5 + 1 } : {}) });
  kamera.fahrt(q, P(8.6, 3.8, BZ + 9), P(8.2, 3.6, BZ + 8), P(-2, 2.4, BZ + 2), P(0, 2.4, BZ + 0.6), 48); wisch(t, 90); });

// ===================== SONNTAG, 17:55 – noch 5 Minuten =====================
const finale = (t, o = {}) => { tag(); TAG_L(); Wt.U.uAbend.value = 0.6; Wt.hemi.color.set("#ffd8c0"); BUEHNE.visible = true; masse(t, { modus: o.modus ?? "stehen", modusFn: o.modusFn, blick: o.blick ?? { x: 56, z: 0 }, ohne: o.ohne });
  if (o.vw !== false) vwZeichnen(o.zuschauer ?? 2300000, o.vwPlus ?? null); if (o.grau !== false) stell(grau, BUE(0, 0.2, 4.5), -Math.PI / 2, { sitz: 1, ges: o.grauGes ?? "ernst", armL: 0.8, armR: 0.8, ...(o.grauPose ?? {}) }); };
// 91 Fünf vor sechs: die Baggerschaufel hebt sich über unser Dach, die Uhr zeigt 00:05:00
sh(E[91] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: rest(0, 5) - (t - Z[91]), ohne: [0, 1, 2, 3, 4] }); baggerSetzen(4.5, BZ, -Math.PI / 2, 0.2 + 0.8 * ease((t - Z[91]) / 3.0)); stell(fahrer, P(9.4, 0.3, BZ - 6), -Math.PI / 2 - 0.4, { ges: "ernst", armR: 2.0 });
  masse(t, { anteil: 0.4, modus: "stehen", blick: { x: -10, z: BZ }, ohne: (x, z) => x > 14 || Math.abs(z - BZ) < 16 }); kamera.fahrt(q, VOR(15, 4, -30), VOR(14.4, 4.4, -28.5), VOR(1, 9, 0), VOR(1, 11, 0), 50); wisch(t, 91); });
// 92 Ben und ich rollen das Riesenkissen durch die Menge, zwei von Graus Männern rennen hinterher
const RW0 = PLATZ(16, -10), RW1 = PLATZ(48, -8);
const riesePfad = (t, t0, t1) => { const u = Math.min(1, Math.max(0, (t - t0) / (t1 - t0))); return lerpV(RW0, RW1, u); };
sh(E[92] + 0.1, (t, q) => { finale(t, { ohne: (x, z) => Math.abs(z + 9) < 5 && x < 50 }); const rp = riesePfad(t, Z[92], E[93]); riese(rp.clone().sub(DG.position).add(V(0, 0, 0)), t * 1.3, 0);
  geh(ich, rp.clone().add(V(-3.4, 0, -1.6)), rp.clone().add(V(-3.4, 0, -1.6)), t, 0, 1, { renn: 1, phase: t * 9, ges: "ernst", armL: 1.6, armR: 1.6 }); ich.rotation.y = Math.PI / 2; stell(ben, rp.clone().add(V(-3.4, 0, 1.8)), Math.PI / 2, { renn: 1, phase: t * 9 + 1, ges: "schreien", armL: 1.6, armR: 1.6 });
  stell(helfer, rp.clone().add(V(-9 + Math.sin(t) * 0.4, 0, -0.4)), Math.PI / 2, { renn: 1, phase: t * 8, ges: "schreien", armR: 1.8 }); stell(fahrer, rp.clone().add(V(-11.5, 0, 1.6)), Math.PI / 2, { renn: 1, phase: t * 8 + 2, ges: "ernst", armL: 1.6 });
  blick(rp.clone().add(V(-6, 4.4, 10)), rp.clone().add(V(-3, 2, 0))); Wt.cam.fov = 52; wisch(t, 92); });
// 93 Ich krieche zwischen Beinen durch, Ben springt über eine Bank, das Kissen hüpft über die Köpfe
sh(E[93] + 0.1, (t, q) => { finale(t, { ohne: (x, z) => Math.abs(z + 9) < 3 && x < 50 && x > 30 }); const rp = riesePfad(t, Z[92], E[93]); const hb = Math.abs(Math.sin((t - Z[93]) * 2.6)) * 5; riese(rp.clone().sub(DG.position).add(V(0, hb, 0)), t * 1.3, 0);
  stell(ich, PLATZ(lerp(28, 36, (t - Z[93]) / 5), -9.5), Math.PI / 2, { liegen: 0.85, ges: "ernst", armL: 2.6 + 0.3 * lauf(t, 0, 8), armR: 2.6 + 0.3 * lauf(t, 2, 8) }); ich.position.y += 0.4;
  const bj = Math.max(0, Math.sin(Math.PI * Math.min(1, Math.max(0, (t - wz("springt", 93) + 0.2) / 0.9)))); stell(ben, PLATZ(lerp(27, 33, ease((t - Z[93]) / 4)), -14 + 0.6).add(V(0, bj * 1.8, 0)), Math.PI / 2, { renn: 1, phase: t * 9, ges: "lachen", armL: 2.4, armR: 2.4 });
  kamera.fahrt(q, PLATZ(24, 7, -1), PLATZ(27, 8, 0), PLATZ(32, 2, -11), PLATZ(38, 4, -9), 54); wisch(t, 93); });
// 94 Noch eine Minute: wir wuchten das Kissen auf die Bühne, direkt vor Graus Stuhl
sh(E[94] + 0.1, (t, q) => { finale(t); const u = ease((t - Z[94]) / 2.6); riese(lerpV(PLATZ(50, -4), BUE(-1.8, 0.1, 1.2), u).sub(DG.position), 0.4, 0);
  stell(ich, lerpV(PLATZ(49, -1), BUE(-3.6, 0, -1.2), u), Math.PI / 2, { ges: "schwitzen", armL: 2.4, armR: 2.4, neig: 0.2 }); stell(ben, lerpV(PLATZ(49, -6), BUE(-3.6, 0, 3.4), u), Math.PI / 2, { ges: "schwitzen", armL: 2.4, armR: 2.4, neig: 0.2 });
  uhrZeigen(60 - (t - Z[94]), true); Z_.zaehler = { wert: "17:59", farbe: "rot", einheit: "" }; kamera.fahrt(q, PLATZ(40, 4.4, 8), PLATZ(41, 4.8, 7), BUE(-2, 1.6, 1.6), BUE(-1.6, 2, 2), 50); wisch(t, 94); });
// 95 Ich will es ihm unterschieben – genau wie damals (ich schleiche hinter Graus Stuhl, Kissen in den Armen)
sh(E[95] + 0.1, (t, q) => { finale(t); riese(BUE(-1.8, 0.1, 1.2).sub(DG.position), 0.4, 0); stell(ich, BUE(2.6, 0, 2.0), -0.6, { ges: "ernst", neig: 0.3, armL: 1.8, armR: 1.8 }); KISSEN.visible = true; KISSEN.position.copy(lerpV(Fg.handPos(ich, true), Fg.handPos(ich, false), 0.5).add(V(0, 0.3, 0))); KISSEN.scale.setScalar(1.3);
  stell(opa, BUE(2.6, 0, 7.8), -Math.PI / 2 - 0.9, { ges: "ernst" }); kamera.fahrt(q, BUE(-3.6, 3.2, -1.2), BUE(-3.2, 3.1, -0.9), BUE(1.6, 2.6, 2.8), BUE(1.6, 2.5, 2.9), 46); wisch(t, 95); });
// 96 Aber Opa hält meine Hand fest (nah auf die Hände)
sh(E[96] + 0.1, (t, q) => { finale(t); riese(BUE(-1.8, 0.1, 1.2).sub(DG.position), 0.4, 0); stell(ich, BUE(1.8, 0, 4.0), -0.2, { ges: "staunen", armR: 1.6, armL: 1.0, kopfDreh: 0.6 }); stell(opa, BUE(2.4, 0, 6.2), -Math.PI + 0.3, { ges: "ernst", armL: 1.5, armR: 0.3 });
  KISSEN.visible = true; KISSEN.position.copy(Fg.handPos(ich, false).add(V(0, 0.2, 0))); const hp = Fg.handPos(ich, true); kamera.fahrt(q, BUE(4.0, 3.4, 1.2), BUE(3.8, 3.3, 1.5), BUE(2.1, 2.6, 5.1), BUE(2.1, 2.6, 5.1), 44); wisch(t, 96); });
// 97 Opa: „Nicht er. Diesmal ich.“ (nah)
sh(E[97] + 0.1, (t, q) => { finale(t); stell(opa, BUE(2.4, 0, 6.2), -Math.PI + 0.3, { ges: "reden", armL: 1.5 }); stell(ich, BUE(3.8, 0, 4.6), -1.2, { ges: "staunen" }); nahK(q, opa, 5.6, -1.6, 0, 42); wisch(t, 97); });
// 98 Opa, siebzig Jahre alt, setzt sich vor zehntausend Menschen auf das größte Furzkissen der Welt (langsam, Kamera von vorn unten)
sh(E[98] + 0.1, (t, q) => { finale(t, { grauGes: "staunen" }); riese(BUE(-1.8, 0.1, 1.2).sub(DG.position), 0.4, 0); const u = ease((t - M(98, 0.45)) / 2.2); const p0 = BUE(-1.8, 0, -2.6), p1 = BUE(-1.8, 1.2, 1.2);
  if (u <= 0) geh(opa, BUE(1.0, 0, 4.4), p0, t, Z[98], M(98, 0.45), { ges: "ernst" }); else stell(opa, lerpV(p0, p1, u), Math.PI / 2 + Math.PI, { sitz: u, ges: "ernst", armL: 0.6 + u, armR: 0.6 + u });
  stell(ich, BUE(1.2, 0, 3.4), -1.2, { ges: "staunen", armL: 1.4, armR: 1.4 }); kamera.fahrt(q, BUE(-12, 2.0, 1.2), BUE(-10.6, 2.4, 1.2), BUE(-1.8, 2.6, 1.0), BUE(-1.8, 3.4, 1.0), 48); wisch(t, 98); });
// 99 PFFFRRT – so laut, dass im Rathaus die Fenster klirren: das Kissen sackt zusammen, Tauben fliegen von allen Dächern auf
sh(E[99] + 0.1, (t, q) => { finale(t, { grauGes: "staunen" }); const tP = Z[99]; riese(BUE(-1.8, 0.1, 1.2).sub(DG.position), 0.4, ease((t - tP) / 0.6)); stell(opa, BUE(-1.8, lerp(1.2, 0.55, ease((t - tP) / 0.6)), 1.2), Math.PI / 2 + Math.PI, { sitz: 1, ges: "staunen", armL: 1.6, armR: 1.6 });
  voegel(t, tP + 0.2); kamera.fahrt(q, PLATZ(30, 6, 14), PLATZ(29, 9, 12), PLATZ(40, 12, -28), PLATZ(40, 16, -28), 52); wisch(t, 99); });
// 100 Stille: zehntausend Menschen halten die Luft an (alle still, Kamera gleitet über die Gesichter)
sh(E[100] + 0.45, (t, q) => { finale(t, { modus: "still", grauGes: "staunen" }); riese(BUE(-1.8, 0.1, 1.2).sub(DG.position), 0.4, 1); stell(opa, BUE(-1.8, 0.55, 1.2), Math.PI / 2 + Math.PI, { sitz: 1, ges: "ernst" });
  menge(36, 10, { ohne: (x, z) => Math.hypot(x - PLATZ(38, 0).x, z - PLATZ(38, 0).z) < 7 || x > PLATZ(40, 0).x }); kamera.fahrt(q, PLATZ(46, 3.4, 16), PLATZ(46, 3.4, 6), PLATZ(30, 3, 12), PLATZ(30, 3, 0), 48); wisch(t, 100); });
// 101 Herr Grau lacht – zum ersten Mal seit sechzig Jahren (nah, er krümmt sich)
sh(E[101] + 0.1, (t, q) => { const la = t > wz("gelacht", 101) - 0.4; finale(t, { grauGes: la ? "lachen" : "staunen", grauPose: la ? { neig: 0.25 * (0.5 + 0.5 * lauf(t, 0, 9)), armL: 1.6, armR: 1.6 } : {} });
  if (la) kz(opa, "+1 €"); nahK(q, grau, 5.4, -1.4, 0, 40); wisch(t, 101); });
// 102 Und Opa lacht mit, bis ihm die Lachtränen kommen (beide nebeneinander)
sh(E[102] + 0.1, (t, q) => { finale(t, { grauGes: "lachen", grauPose: { neig: 0.25 * (0.5 + 0.5 * lauf(t, 0, 9)), armL: 1.6, armR: 1.6 } }); riese(BUE(-1.8, 0.1, 1.2).sub(DG.position), 0.4, 1);
  stell(opa, BUE(-1.8, 0.55, 1.2), Math.PI / 2 + Math.PI + 0.4, { sitz: 1, ges: t > wz("Tränen", 102) - 0.3 ? "weinen" : "lachen", neig: 0.2 * (0.5 + 0.5 * lauf(t, 1, 8)), armL: 1.8, armR: 1.8 });
  kz(opa, "+" + Math.round(B.zaehlen(t, Z[102], E[102], 1, 2)) + " €"); kamera.fahrt(q, BUE(-9, 3.0, 4.6), BUE(-8.4, 3.0, 4.2), BUE(-1, 2.6, 2.8), BUE(-1, 2.8, 2.8), 46); wisch(t, 102); });
// 103 Dann lacht der ganze Platz, die Videowand, die halbe Welt im Livestream (jeder anders)
sh(E[103] + 0.1, (t, q) => { finale(t, { modus: "lachen", zuschauer: Math.round(B.zaehlen(t, Z[103], E[103], 2300000, 4800000)), grauGes: "lachen" }); riese(BUE(-1.8, 0.1, 1.2).sub(DG.position), 0.4, 1); stell(opa, BUE(-1.8, 0.55, 1.2), Math.PI / 2 + Math.PI, { sitz: 1, ges: "lachen", armL: 2.6, armR: 2.6 });
  menge(38, -14, { arme: (i) => i % 2, huepf: (i) => 0.3 * Math.max(0, Math.sin(t * 6 + i)) }); kamera.luft(q, PLATZ(38, 4, 0), 26, 34, 10, 18, -0.9, -0.4, 56); wisch(t, 103); });
// 104 Über Opas Kopf explodieren die Zahlen: +10.000, +100.000, +1.000.000
sh(E[104] + 0.1, (t, q) => { finale(t, { modus: "lachen", grauGes: "lachen" }); riese(BUE(-1.8, 0.1, 1.2).sub(DG.position), 0.4, 1); stell(opa, BUE(-1.8, 0.55, 1.2), Math.PI / 2 + Math.PI, { sitz: 1, ges: "lachen", armL: 2.6, armR: 2.6 });
  const w = t < wz("hunderttausend", 104) ? 10000 : t < wz("Million", 104) - 0.2 ? 100000 : 1000000; kz(opa, "+" + B.euro(w, false) + " €", "#4ef07a", 1.3 + 0.3 * Math.log10(w / 10000));
  zaehler(Math.round(B.zaehlen(t, Z[104], E[104], -293600, 1000000 - 293600))); { const k = Fg.kopfPos(opa); { const k = Fg.kopfPos(opa); kamera.fahrt(q, k.clone().add(V(-2.6, 0.6, 4.8)), k.clone().add(V(-2.4, 0.7, 4.4)), k.clone().add(V(0, 1.3, 0)), k.clone().add(V(0, 1.5, 0)), 52); } } wisch(t, 104); });
// 105 17:59:58 – Schulden weg, Miete bezahlt: Uhr bleibt stehen, Familie springt, Konfetti (echtes!)
sh(E[105] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: 2, ohne: [0, 1, 2, 3, 4] }); baggerSetzen(4.5, BZ, -Math.PI / 2, lerp(1, 0.1, ease((t - wz("Schulden", 105)) / 2))); Rq.konfettiSetzen(t, t > wz("Schulden", 105)); Rq.konfettiW.position.copy(VOR(4, 0, 0));
  Z_.zaehler = { wert: t > wz("Schulden", 105) ? B.T({ de: "+10.000 € MIETE ✓", en: "+€10,000 RENT ✓" }) : "17:59:58", farbe: t > wz("Schulden", 105) ? "gruen" : "gelb", einheit: "" };
  for (const [k, f] of [[0, papa], [1, mama], [2, ich], [3, ben]]) stell(f, VOR(2.0 + (k % 2) * 1.2, 0.3, -2.4 + k * 1.8), Math.PI / 2, { ges: "lachen", armL: 2.8, armR: 2.8, huepf: t > wz("Schulden", 105) ? 0.6 * Math.max(0, Math.sin(t * 7 + k)) : 0 });
  kamera.fahrt(q, VOR(11, 4.2, 6), VOR(10.4, 4.6, 5), VOR(0.3, 4.6, 2.6), VOR(1.6, 4.0, 0.4), 48); wisch(t, 105); });
// 106 Grau nimmt die Uhr selbst von unserer Tür und gibt meinem Opa die Hand
sh(E[106] + 0.1, (t, q) => { baeckereiTag(t, { uhrSek: 2, ohne: [0, 1, 2, 3, 4] }); const tA = wz("genommen", 106) - 0.3; if (t > tA) { UHR.visible = UHR_K.visible = false; }
  stell(grau, VOR(t < tA ? 1.6 : 2.4, 0.3, t < tA ? 2.6 : 1.2), t < tA ? -Math.PI / 2 : richt(VOR(2.4, 0, 1.2), VOR(3.0, 0, -1.2)), { ges: "froh", armR: t < tA ? 2.2 : 1.4, armL: t < tA ? 2.2 : 0.4 }); stell(opa, VOR(3.0, 0.3, -1.2), richt(VOR(3.0, 0, -1.2), VOR(2.4, 0, 1.2)), { ges: "froh", armR: t > wz("Hand", 106) - 0.5 ? 1.4 : 0.3 });
  for (const [k, f] of [[0, papa], [1, mama], [2, ich]]) stell(f, VOR(1.4 + k * 0.5, 0.3, 4.4 + k * 1.4), Math.PI / 2 - 0.6, { ges: "lachen", armL: 1.2 + 0.4 * lauf(t, k, 5) });
  kamera.fahrt(q, VOR(10, 3.8, -6), VOR(9.4, 3.6, -5.2), VOR(1.8, 3.4, 0.4), VOR(2.0, 3.4, 0.2), 46); wisch(t, 106); });
// 107 Grau (nah, lächelt): „Hallo, Fritz.“
sh(E[107] + 0.35, (t, q) => { baeckereiTag(t, { uhr: false, ohne: [0, 1, 2, 3, 4] }); stell(grau, VOR(2.4, 0.3, 1.2), richt(VOR(2.4, 0, 1.2), VOR(3.0, 0, -1.2)) + 0.5, { ges: "froh", armR: 1.4 }); stell(opa, VOR(3.0, 0.3, -1.2), richt(VOR(3.0, 0, -1.2), VOR(2.4, 0, 1.2)), { ges: "lachen", armR: 1.4 }); kamera.fahrt(q, VOR(6.6, 4.0, -2.6), VOR(6.3, 3.9, -2.3), Fg.kopfPos(grau).add(V(0, -0.3, 0)), Fg.kopfPos(grau).add(V(0, -0.2, 0)), 40); wisch(t, 107); });
// 108 Seitdem: Sonntag um sechs sitzen zwei alte Männer auf dem Riesenkissen am Brunnen und lachen, Kinder springen drumherum (Kamera steigt)
sh(DAUER + 1, (t, q) => { tag(); TAG_L(); Wt.U.uAbend.value = 1; Wt.hemi.color.set("#ffc8a0"); menge(40, -12, { ohne: nicht(PLATZ(26, 8), 7) }); const kp = PLATZ(26, 8); riese(kp.clone().sub(DG.position), 0.6, 0.6 + 0.2 * Math.max(0, Math.sin(t * 2.2)));
  stell(opa, kp.clone().add(V(-0.9, 1.8, 0)), 2.2, { sitz: 1, ges: "lachen", neig: 0.2 * Math.max(0, lauf(t, 0, 7)), armL: 1.8, armR: 1.2 }); stell(grau, kp.clone().add(V(1.1, 1.8, 0.5)), 2.2, { sitz: 1, ges: "lachen", neig: 0.2 * Math.max(0, lauf(t, 1, 7)), armL: 1.4, armR: 1.8 });
  for (let i = 0; i < 4; i++) { const a = t * 0.8 + i * 1.57; stell([kind1, PASS[2], PASS[6], ben][i], kp.clone().add(V(Math.cos(a) * 6, 0, Math.sin(a) * 6)), a + Math.PI, { renn: 1, phase: t * 9 + i, ges: "lachen" }); }
  kamera.fahrt(q, PLATZ(18, 5.0, 2), PLATZ(15, 12, -2), kp.clone().add(V(0, 2.6, 0)), kp.clone().add(V(0, 2, 0)), 48); wisch(t, 108); });


// Nur fürs Thumbnail (nach dem Videoende, wird nicht gerendert): ich auf der Bühne neben dem Riesenfurzkissen, dahinter 10.000 Menschen
sh(DAUER + 6, (t, q) => { tag(); TAG_L(); Wt.U.uAbend.value = 0.7; Wt.hemi.color.set("#ffd8c0"); BUEHNE.visible = true; MASSE.setzen(t, { modus: "jubel", blick: { x: 56, z: 0 } }); riese(BUE(-1.6, 0.1, -5.0).sub(DG.position), 0.9, 0); RIESE.scale.setScalar(1.1);
  const kp = BUE(3.0, 6.2, 3.4); stell(ich, BUE(-2.8, 0, -1.4), richt(BUE(-2.8, 0, -1.4), kp) - 0.3, { ges: "staunen", armL: 1.4, armLz: 0.4, armR: 0.5 }); kamera.fahrt(0, kp, kp, BUE(-12, 0.6, -1.4), BUE(-12, 0.6, -1.4), 50); });
let ZIEL_T = null;
// Thumbnail im Vergleichs-Stil (Jonathan 20.12.): je eine große Figur pro Bildhälfte, window.GRUEN = Freisteller auf Grün
const gruen = (...fs) => { if (window.OHNE) { fs.forEach(f => f.visible = false); const c = Wt.cam.position, z = ZIEL_T; kamera.fahrt(0, c.clone().add(V(9, 1.5, 0)), c.clone().add(V(9, 1.5, 0)), z, z, 50); return; } if (!window.GRUEN) return; Wt.scene.children.forEach(c => { if (!c.isLight && !fs.includes(c)) c.visible = false; }); Wt.scene.background = new THREE.Color("#00ff00"); Wt.scene.fog = null; };
sh(DAUER + 10, (t, q) => { STRASSE_L(t); const p = VOR(6, 0.3, 0); stell(ich, p, Math.PI / 2, { ges: "lachen", armL: 2.7, armR: 2.7, armLz: 0.5, armRz: -0.5, kopfNeig: -0.15 });
  kamera.fahrt(0, p.clone().add(V(3.6, 3.0, 0)), p.clone().add(V(3.6, 3.0, 0)), p.clone().add(V(0, 2.75, 0)), p.clone().add(V(0, 2.75, 0)), 50); ZIEL_T = p.clone().add(V(-6, 3.5, 0)); gruen(ich); });
sh(DAUER + 12, (t, q) => { if (window.GRUEN) STRASSE_L(t); else { NACHT_L(); Wt.hemi.intensity = 0.9; } const p = VOR(6, 0.3, 0); stell(opa, p, Math.PI / 2, { ges: "weinen", armR: 3.15, armRz: -0.55, armL: 0.25, kopfNeig: 0.12 });
  kamera.fahrt(0, p.clone().add(V(4.4, 4.6, 0)), p.clone().add(V(4.4, 4.6, 0)), p.clone().add(V(0, 4.35, 0)), p.clone().add(V(0, 4.35, 0)), 50); ZIEL_T = p.clone().add(V(-6, 4.5, 0)); gruen(opa); });
// Stil-Test (Jonathan 20.12.): ganze Figur auf der Straße; window.TOON = Comic-Look (Toon-Stufen + Umriss), window.LEER = ohne Figur
const toonAn = (f) => { if (f.userData.toon) return; f.userData.toon = true; const stufen = new THREE.DataTexture(new Uint8Array([120, 120, 120, 255, 255, 255, 255, 255]), 2, 1); stufen.needsUpdate = true; stufen.minFilter = stufen.magFilter = THREE.NearestFilter;
  const huellen = []; f.traverse(m => { if (!m.isMesh || !m.material) return; const alt = m.material; const neu = new THREE.MeshToonMaterial({ color: alt.color ? alt.color.clone() : new THREE.Color(1, 1, 1), map: alt.map || null, gradientMap: stufen, transparent: alt.transparent, alphaTest: alt.alphaTest || 0 }); m.material = neu;
    if (!alt.transparent) huellen.push(m); });
  huellen.forEach(m => { const h = new THREE.Mesh(m.geometry, new THREE.MeshBasicMaterial({ color: "#14101a", side: THREE.BackSide })); h.scale.setScalar(1.09); m.add(h); }); };
sh(DAUER + 14, (t, q) => { STRASSE_L(t); const p = VOR(6, 0.3, 0); stell(ich, p, Math.PI / 2 + 0.35, { ges: "froh", armR: 2.5, armRz: -0.4, armL: 0.3, kopfNeig: -0.05 }); if (window.TOON) toonAn(ich); if (window.LEER) ich.visible = false;
  kamera.fahrt(0, p.clone().add(V(7.0, 2.4, -1.0)), p.clone().add(V(7.0, 2.4, -1.0)), p.clone().add(V(0, 2.2, -0.3)), p.clone().add(V(0, 2.2, -0.3)), 45); });
sh(DAUER + 16, () => {});

B.start({ eigeneAutos: true, nach: (t) => { masseFrei(t); if (LETZT) LETZT(); FILL.intensity = FILL_S; if (FILL_S) FILL.position.copy(Wt.cam.position).add(V(0, 1.2, 0)); },
  grund: (t) => { LETZT = null; FILL_S = 0; Wt.autosSetzen(t, 1e9, new Set(), () => true); BAGGER.visible = false; UHR.visible = UHR_K.visible = false; limo.visible = false; BUCH.visible = false; WAGEN.visible = false; GSTAND.visible = false;
    GFLUG.forEach(g => g.visible = false); SAHNE.forEach(s => s.visible = false); HUND.visible = false; nase.visible = false; BROTE.forEach(b => b.visible = false); GRIM.forEach(g => g.visible = false);
    KISTE.visible = false; KISSEN.visible = false; FOTO.visible = false; HUEPF.visible = false; RIESE.visible = false; BUEHNE.visible = false; KANONE.visible = false; KANONE.userData.decke.visible = false; KANONE.userData.sack.visible = false;
    wolke(t, 0, false, V(0, 0, 0)); VW.visible = VW_G.visible = false; MASSE.visible = false; schuheSetzen([]); Al.raumlicht(null); TEIG.visible = true;
    SPRUCH.visible = false; ZSACK.visible = false; RINGE.forEach(r => r.visible = false); VOEGEL.forEach(v => v.visible = false); scheine(t, -99, V(0, 0, 0), V(0, 0, 0), false); EIS.visible = false; stuhlA.visible = false; if (STUHL_O) STUHL_O.visible = false;
    SCHERE.visible = false; Rq.konfettiSetzen(t, false); HUND.scale.setScalar(1); KISTE.scale.setScalar(1); KISTE.userData.deckel.rotation.x = 0; RIESE.scale.setScalar(1); RIESE.position.set(0, -100, 0);
    Rq.ZIMMER.lichterkette.visible = false; ALLE.forEach(f => f.scale.setScalar(f.userData.skala ? 0.9 * f.userData.skala : f.scale.x)); },
});
