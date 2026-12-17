// q04 „In meiner Stadt geht jede Nacht um 22 Uhr überall der Strom aus – nur bei uns nicht“ – Querformat lang im 3D-Stil (11.12.)
// Welten: Nachtstadt mit Stromausfall-Welle (uAus/uAn) und Kraftwerk, unser Hochhaus am Platz (leuchtfassade), Kinderzimmer, Stube als
// unser Wohnzimmer, Küche. Neu: Keller mit Fahrrad auf Gestell, Dynamo, Glühbirne und Strichliste (2.920 Striche), Kraftwerks-Leitstand
// mit rotem Hebel und Stadtnetz-Tafel, Bad mit Wanne, Kellerfenster an der Hauswand, große Menge (1.400 Leute als Instanzen, mit
// Fahrrädern), Hubschrauber, Reporter-Wagen, Kabel und Lichterketten aus den Fenstern, Kino-Leinwand mit Minecraft, Satellitenfoto.
import * as B from "../folge.js";
import * as O from "../objekte.js";
import { LOGO } from "../logos.js";
const { V, sh, blick, licht, kamera, ease, easeIO, lerp, lerpV, Fg, Al, Rq, Wt, Z_, THREE } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const PL = B.F.plan.zeilen;
const EN_ = B.SPRACHE === "en";
// Englische Fassung (?sprache=en): deutsche Stichwörter → englische Wörter derselben Zeile (beim Freitag-Teil ergänzen)
const EN = { "0:aus": "out", "3:zwanzigtausend": "twenty", "9:zehn": "ten", "14:glück": "lucky", "17:zieht": "pulls", "33:vierzehn": "fourteen", "39:dreihundert": "three", "40:kühlschrank": "fridge", "41:mehrfachstecker": "strips", "49:gelächelt": "smiled", "51:foto": "picture", "54:aufrufe": "views", "57:glück": "lucky", "69:zwanzigtausend": "twenty", "74:stehen": "stopped", "75:schlüssel": "key", "77:aufgeschlossen": "unlocked", "79:kabel": "cable", "81:striche": "marks", "84:dunkel": "dark", "86:uhr": "clock", "86:zehn": "ten", "86:gezogen": "pulled", "89:oben": "upstairs", "91:zange": "cutters", "94:treppe": "stairs", "97:opa": "grandpa", "97:wand": "wall", "101:ausgegangen": "went", "106:geschickt": "sent", "109:zehn": "ten", "109:hundert": "hundred", "109:drittes": "third", "111:daneben": "next", "117:aber": "but", "117:fahrrad": "bikes", "119:dann": "then" };
const wz = (w, i) => B.F.wz(EN_ ? (EN[i + ":" + w] ?? EN[w] ?? w) : w, i);
const M = (i, a) => lerp(Z[i], E[i], a);          // Zeitpunkt innerhalb einer Zeile (a 0…1)

// ---------- Figuren (struktur: true) ----------
const S = { struktur: true };
const ich = Fg.figur({ haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", haare: "#5a3418", frisur: "strubbel", kapuze: true, skala: 0.78, schuhe: "#e8e8e8", ...S });
const ichPyj = Fg.figur({ haut: "#f0c8a0", hemd: "#6a8ae8", hose: "#6a8ae8", haare: "#5a3418", frisur: "strubbel", skala: 0.78, schuhe: "#f0f0f0", ...S, muster: { hemd: "streifen", hose: "streifen" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#2a3a5a", weste: "#ff7a1a", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const papaH = Fg.figur({ haut: "#d89a6a", hemd: "#2a3a5a", weste: "#ff7a1a", hose: "#2a2a30", haare: "#3a2414", helm: true, skala: 1.1, ...S });
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#7a8a5a", jacke: "#8a5a3a", hose: "#4a4a52", haare: "#d8d8d8", frisur: "glatze", brille: true, bart: "#d8d8d8", skala: 1.02, ...S });
const ben = Fg.figur({ haut: "#8a5a3a", hemd: "#3ab88a", hose: "#3ab88a", haare: "#1a1a1a", frisur: "kurz", skala: 0.78, ...S, muster: { hemd: "karo", hose: "karo" } });
const benJ = Fg.figur({ haut: "#8a5a3a", hemd: "#3ab88a", hose: "#3a3a5a", haare: "#1a1a1a", frisur: "kurz", kapuze: true, skala: 0.78, ...S });
const benMama = Fg.figur({ haut: "#8a5a3a", hemd: "#f2c21a", hose: "#4a4a52", haare: "#1a1a1a", frisur: "dutt", skala: 1.0, ...S });
const benOma = Fg.figur({ haut: "#8a5a3a", hemd: "#c85a8a", stoff: true, hose: "#4a3a4a", haare: "#d0d0d0", frisur: "dutt", brille: true, skala: 0.95, ...S });
const yilmazF = Fg.figur({ haut: "#c88a5a", hemd: "#8a5ae8", hose: "#2a2a3a", haare: "#2a1a10", frisur: "zopf", skala: 1.0, ...S });
const yilmazM = Fg.figur({ haut: "#c88a5a", hemd: "#e8603a", hose: "#2a3a5a", haare: "#1a1a1a", frisur: "kurz", bart: "#1a1a1a", skala: 1.08, ...S, muster: { hemd: "streifen" } });
const yilmazK = Fg.figur({ haut: "#c88a5a", hemd: "#4a8ae8", hose: "#2a2a3a", haare: "#2a1a10", frisur: "strubbel", skala: 0.6, ...S });
const novak = Fg.figur({ haut: "#f2d0b0", hemd: "#f4f4f4", hose: "#f4f4f4", haare: "#c88a3a", frisur: "glatze", skala: 1.05, ...S });
const bm = Fg.figur({ haut: "#f0c8a8", hemd: "#2a2a34", jacke: "#141418", hose: "#141418", haare: "#d8d8d8", frisur: "kurz", zylinder: true, goldkette: true, skala: 1.1, ...S });
const rep1 = Fg.figur({ haut: "#f2d0b0", hemd: "#f4f4f4", jacke: "#c83a3a", hose: "#2a2a30", haare: "#e8c060", frisur: "zopf", skala: 1.0, ...S });
const rep2 = Fg.figur({ haut: "#f0d0b0", hemd: "#f4f4f4", jacke: "#2a4a8a", hose: "#2a2a30", haare: "#1a1a1a", frisur: "kurz", brille: true, skala: 1.0, ...S });
const rep3 = Fg.figur({ haut: "#9a6038", hemd: "#f2c21a", jacke: "#3a9a5a", hose: "#2a2a30", haare: "#2a1a10", frisur: "dutt", skala: 1.0, ...S });
const kam = Fg.figur({ haut: "#e0a878", hemd: "#3a3a3a", hose: "#2a2a30", haare: "#3a2a1a", frisur: "kurz", muetze: "#c83a3a", skala: 1.05, ...S });
const demo = [0, 1, 2, 3].map(i => Fg.figur({ haut: ["#f2cfa8", "#c88a5a", "#e0a878", "#9a6038"][i], hemd: ["#3a6ac8", "#e8c040", "#c85a8a", "#4a9a5a"][i], hose: "#2a2a3a",
  haare: ["#5a3a1a", "#1a1a1a", "#c8a050", "#2a1a10"][i], frisur: ["kurz", "zopf", "strubbel", "dutt"][i], skala: [1.0, 0.95, 0.8, 1.05][i], ...S }));
const ALLE = [ich, ichPyj, papa, papaH, mama, opa, ben, benJ, benMama, benOma, yilmazF, yilmazM, yilmazK, novak, bm, rep1, rep2, rep3, kam, ...demo];

// ---------- Hilfen ----------
const loc = (R, x, y, z) => V(R.g.position.x + x, y, R.g.position.z + z);
const zm = Rq.zimmer; const ZI = (x, y, z) => { zm.updateMatrixWorld(true); return V(x, y, z).applyMatrix4(zm.matrixWorld); };
const RZ = Math.PI / 4;                 // Drehung des Kinderzimmers (lokal a → Welt RZ + a)
const KU = Al.KUECHE, ST = Al.STUBE;
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const zurKam = (p) => Math.atan2(Wt.cam.position.x - p.x, Wt.cam.position.z - p.z);
const nah = (q, f, abst, seite = 0, h = 0, fov = 46) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); kamera.fahrt(q, f.localToWorld(V(seite, 3.4 + h, abst)), f.localToWorld(V(seite * 0.85, 3.4 + h, abst - 0.6)), V(k.x, k.y - 0.1, k.z), V(k.x, k.y - 0.1, k.z), fov); };
const stell = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); return f; };
const uhrzeit = (de, en) => { Z_.zaehler = { wert: B.T({ de, en }), farbe: "gelb", einheit: "" }; };
const NACHT_L = () => licht(0.9, "#9ab8ff", 0.7, "#c0a0ff"), RAUM_L = (s = 0.6) => licht(s, "#fff0d8", 0.4, "#e0f0ff"), GOLD_L = () => licht(1.1, "#ffc070", 0.8, "#ffd8a0");
// Strom: hell (alles an), T_AUS (Welle ab Zeitpunkt), dunkel (schon aus), an(T) Welle zurück
const STROM_AN = () => { Wt.U.uAus.value = 1e6; Wt.U.uAn.value = 1e6; };
const STROM_AUS = (t0 = -100) => { Wt.U.uAus.value = t0; Wt.U.uAn.value = 1e6; };
const STROM_ZURUECK = (t0) => { Wt.U.uAus.value = -100; Wt.U.uAn.value = t0; };

// ---------- Unser Haus am Platz (leuchtet golden) ----------
const HAUS = Wt.LOTS.filter(l => l.z > 70 && l.z < 140 && Math.abs(l.x) < 80 && l.h > 30 && l.h < 90 && !l.aufsatz).sort((a, b) => Math.abs(a.x) - Math.abs(b.x))[0];
const fassade = Al.leuchtfassade(HAUS, { farbe: [1.55, 0.98, 0.38] });
const HF = HAUS.z - HAUS.d / 2;                          // Hausfront zum Platz (z)
const HLICHT = new THREE.PointLight("#ffb050", 0, 90, 1.3); HLICHT.position.set(HAUS.x, 9, HF - 20); Wt.scene.add(HLICHT);
const hausLeuchtet = (a = 1) => { fassade.userData.setze(a); HLICHT.intensity = 40 * a; };
// Kabel und Lichterketten aus den Fenstern (Mittwoch)
const KABEL = new THREE.Group(); Wt.scene.add(KABEL); KABEL.visible = false;
{ let s = 3; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 26; i++) { const x = HAUS.x - HAUS.w / 2 + 2 + r() * (HAUS.w - 4), y = 6 + r() * (HAUS.h - 12), zf = HF - 0.25;
    const zEnde = HF - 14 - r() * 26, xEnde = x + (r() - 0.5) * 30;
    const pts = [V(x, y, zf), V(x, y - 0.6, zf - 0.6), V(lerp(x, xEnde, 0.5), Math.max(0.6, y * 0.35), lerp(zf, zEnde, 0.45)), V(xEnde, 0.08, zEnde)];
    KABEL.add(O.kabel(pts, { farbe: ["#16161a", "#f4f4f4", "#e8a020", "#3a6ac8"][i % 4], dicke: 0.09 }));
    const st = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.4, 0.5), new THREE.MeshStandardMaterial({ color: "#f4f4f4", roughness: 0.5 })); st.position.set(xEnde, 0.2, zEnde); KABEL.add(st); }
  for (let i = 0; i < 7; i++) { const k = O.lichterkette({ laenge: HAUS.w - 2, n: 34, durchhang: 1.2, farbe: [[3, 2.4, 1.2], [1.4, 2.6, 3], [3, 1.4, 2], [2, 3, 1.4]][i % 4] }); k.position.set(HAUS.x, 8 + i * (HAUS.h - 14) / 6, HF - 0.3); KABEL.add(k); } }

// ---------- Große Menge auf dem Platz (Instanzen, billig, flackerfrei) ----------
// 1.400 Leute zwischen Obelisk und Hausfront, optional mit Fahrrad. Für Nahaufnahmen zusätzlich Z_.menge (150 schöne Figuren).
const MASSE_P = []; { let s = 21; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const frei = (x, z) => { if (Math.hypot(x, z) < 9) return false; for (let a = 0; a < 16; a++) { const bx = Math.cos(a / 16 * Math.PI * 2) * 52, bz = Math.sin(a / 16 * Math.PI * 2) * 52; if (Math.hypot(x - bx, z - bz) < 4.2) return false; } return true; };
  let n = 0; while (MASSE_P.length < 1400 && n < 30000) { n++; const x = -60 + r() * 120, z = -62 + r() * (HF - 6 + 62); if (!frei(x, z)) continue;
    if (MASSE_P.some(p => Math.abs(p.x - x) < 2.3 && Math.abs(p.z - z) < 2.3)) continue; MASSE_P.push({ x, z, ry: Math.atan2(HAUS.x - x, HF - z) + (r() - 0.5) * 0.8, s: 0.85 + r() * 0.25, ph: r() * 6, c: Math.floor(r() * 10), h: Math.floor(r() * 6), b: Math.floor(r() * 5) }); } }
const MASSE = (() => { const g = new THREE.Group(); Wt.scene.add(g); g.visible = false; const N = MASSE_P.length;
  const RB = Wt.RoundedBoxGeometry ?? THREE.BoxGeometry; const geo = (w, h, d, x, y, z) => new THREE.BoxGeometry(w, h, d).translate(x, y, z);
  const mk = (geom, farbe) => { const im = new THREE.InstancedMesh(geom, new THREE.MeshPhysicalMaterial({ color: farbe ?? "#ffffff", roughness: 0.45, clearcoat: 0.4 }), N); im.frustumCulled = false; g.add(im); return im; };
  const hemdT = ["#c83a3a", "#3a6ac8", "#e8c040", "#4a9a5a", "#8a4ac8", "#e87a2a", "#f0f0f0", "#2a2a30", "#3aa0a0", "#c85a8a"], hautT = ["#f2cfa8", "#e0a878", "#c88a5a", "#9a6038", "#6a4028", "#f2cf52"];
  const W = { k: mk(geo(2, 2, 1, 0, 2.95, 0)), aL: mk(geo(0.96, 1.5, 0.96, -1.5, 3.15, 0)), aR: mk(geo(0.96, 1.5, 0.96, 1.5, 3.15, 0)), h: mk(geo(1.25, 1.2, 1.25, 0, 4.62, 0)),
    haar: mk(geo(1.36, 0.5, 1.36, 0, 5.3, 0)), bL: mk(geo(0.96, 1.95, 0.96, -0.5, -0.98, 0)), bR: mk(geo(0.96, 1.95, 0.96, 0.5, -0.98, 0)) };
  // Fahrrad als zusammengefügte Instanz (2 Räder, Rahmen, Sattel, Lenker)
  const rad = (z) => new THREE.TorusGeometry(0.75, 0.1, 6, 18).rotateY(Math.PI / 2).translate(0, 0.85, z);
  const rohr = (a, b) => { const v = new THREE.Vector3().subVectors(b, a), L = v.length(); const c = new THREE.CylinderGeometry(0.08, 0.08, L, 6); const q = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), v.clone().normalize()); c.applyQuaternion(q); c.translate(a.x + v.x / 2, a.y + v.y / 2, a.z + v.z / 2); return c; };
  const merge = (arr) => { const pos = [], nor = [], idx = []; let off = 0; for (const gg of arr) { const ng = gg.index ? gg : gg; const p = ng.attributes.position, n = ng.attributes.normal; for (let i = 0; i < p.count; i++) { pos.push(p.getX(i), p.getY(i), p.getZ(i)); nor.push(n.getX(i), n.getY(i), n.getZ(i)); }
      if (ng.index) for (let i = 0; i < ng.index.count; i++) idx.push(ng.index.getX(i) + off); off += p.count; } const r = new THREE.BufferGeometry(); r.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); r.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3)); r.setIndex(idx); return r; };
  const Vz = (y, z) => V(0, y, z);
  W.rad = mk(merge([rad(-1.2), rad(1.2)]), "#18181c");
  W.rahmen = mk(merge([rohr(Vz(0.85, -1.2), Vz(1.0, 0)), rohr(Vz(1.0, 0), Vz(0.85, 1.2)), rohr(Vz(1.0, 0), Vz(1.9, -0.3)), rohr(Vz(1.9, -0.3), Vz(2.0, 0.9)), rohr(Vz(2.0, 0.9), Vz(0.85, 1.2)), rohr(Vz(0.85, -1.2), Vz(1.9, -0.3)),
    new THREE.BoxGeometry(0.4, 0.14, 0.75).translate(0, 2.02, -0.35), new THREE.CylinderGeometry(0.05, 0.05, 1.2, 6).rotateZ(Math.PI / 2).translate(0, 2.15, 0.9)]));
  MASSE_P.forEach((p, i) => { const c = new THREE.Color(hemdT[p.c]); W.k.setColorAt(i, c); W.aL.setColorAt(i, c); W.aR.setColorAt(i, c); W.h.setColorAt(i, new THREE.Color(hautT[p.h]));
    W.haar.setColorAt(i, new THREE.Color(["#2a1a10", "#5a3a1a", "#1a1a1a", "#c8a050", "#8a8a8a"][p.b])); const hc = new THREE.Color(["#2a3a5a", "#3a3a3a", "#5a4a3a", "#1a1a22"][i % 4]); W.bL.setColorAt(i, hc); W.bR.setColorAt(i, hc);
    W.rad.setColorAt(i, new THREE.Color("#202024")); W.rahmen.setColorAt(i, new THREE.Color(["#e83a3a", "#3a8ae8", "#3ab85a", "#f2c21a", "#e85aa8", "#f4f4f4", "#ff8a2a"][(i * 3) % 7])); });
  const nul = new THREE.Matrix4().makeScale(0, 0, 0), m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = V(0, 0, 0), sc = V(1, 1, 1), mb = new THREE.Matrix4();
  // setzen(t, {anteil, arme, rad, tritt, ohne(x,z), huepf}): anteil 0…1 = wie viele (von hinten = nah am Haus nach vorn), rad = sitzen auf dem Fahrrad, tritt = treten
  g.setzen = (t, o = {}) => { g.visible = true; const n = Math.round((o.anteil ?? 1) * N);
    MASSE_P.forEach((p, i) => { const weg = i >= n || (o.ohne && o.ohne(p.x, p.z)); if (weg) { for (const k in W) W[k].setMatrixAt(i, nul); return; }
      const ry = o.rad ? p.ry : p.ry + Math.sin(t * 0.7 + p.ph) * 0.12, s = 0.9 * p.s, hy = o.rad ? 1.95 : (o.huepf ? o.huepf * Math.max(0, Math.sin(t * 5 + p.ph)) : 0) + 1.95 * s;
      q.setFromEuler(e.set(0, ry, 0)); sc.setScalar(s);
      // Körper (Ursprung = Hüfte)
      v.set(p.x, hy - 1.95 * s, p.z); m.compose(v, q, sc); W.k.setMatrixAt(i, m); W.h.setMatrixAt(i, m); W.haar.setMatrixAt(i, m);
      const ah = o.arme ? (o.arme(i) ? 1 : 0) : 0; const armM = (x0) => { const mm = new THREE.Matrix4().makeTranslation(x0, 3.9, 0).multiply(new THREE.Matrix4().makeRotationX(o.rad ? -1.1 : ah ? Math.PI : 0)).multiply(new THREE.Matrix4().makeTranslation(-x0, -3.9, 0)); return m.clone().multiply(mm); };
      W.aL.setMatrixAt(i, armM(-1.5)); W.aR.setMatrixAt(i, armM(1.5));
      const bein = (x0, ph) => { const w = o.rad ? -0.55 + 0.45 * Math.sin(t * (o.tritt ?? 0) * 7 + p.ph + ph) : 0; const mm = new THREE.Matrix4().makeTranslation(0, 1.95, 0).multiply(new THREE.Matrix4().makeRotationX(w)); return m.clone().multiply(mm); };
      W.bL.setMatrixAt(i, bein(-0.5, 0)); W.bR.setMatrixAt(i, bein(0.5, Math.PI));
      if (o.rad) { const bq = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ry, 0)); mb.compose(V(p.x, 0, p.z).add(V(0, 0, 0.35).applyQuaternion(bq)), bq, V(1, 1, 1)); W.rad.setMatrixAt(i, mb); W.rahmen.setMatrixAt(i, mb); }
      else if (o.raeder) { const bq = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ry + Math.PI / 2, 0)); mb.compose(V(p.x, 0, p.z).add(V(1.9, 0, 0).applyQuaternion(new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ry, 0)))), bq, V(1, 1, 1)); W.rad.setMatrixAt(i, mb); W.rahmen.setMatrixAt(i, mb); }
      else { W.rad.setMatrixAt(i, nul); W.rahmen.setMatrixAt(i, nul); } });
    for (const k in W) { W[k].instanceMatrix.needsUpdate = true; if (W[k].instanceColor) W[k].instanceColor.needsUpdate = true; } };
  return g; })();

// ---------- Neue Räume ----------
const kasten = (x, z, Bw, T, H, wand, boden, lampe = 12, farbe = "#fff4e4") => { const g = new THREE.Group(); g.position.set(x, 0, z); Wt.scene.add(g);
  const m = (c, r = 0.8) => typeof c === "string" ? new THREE.MeshStandardMaterial({ color: c, roughness: r }) : c;
  const bo = new THREE.Mesh(new THREE.BoxGeometry(Bw, 0.2, T), m(boden, 0.6)); bo.position.y = -0.1; g.add(bo);
  const de = new THREE.Mesh(new THREE.BoxGeometry(Bw, 0.2, T), m("#d8d4cc")); de.position.y = H + 0.1; g.add(de);
  for (const [w, d, px, pz] of [[Bw, 0.3, 0, -T / 2], [Bw, 0.3, 0, T / 2], [0.3, T, -Bw / 2, 0], [0.3, T, Bw / 2, 0]]) { const wd = new THREE.Mesh(new THREE.BoxGeometry(w, H, d), m(wand, 0.85)); wd.position.set(px, H / 2, pz); g.add(wd); }
  const l = new THREE.PointLight(farbe, 0, 50, 1.4); l.position.set(0, H - 1, 0); g.add(l); const R = { g, B: Bw, T, H, licht: l, staerke: lampe };
  R.pos = (a, y, b) => V(x + a, y, z + b); R.an = (s = lampe) => { l.intensity = s; }; return R; };
const tex = (w, h, fn, rx = 1, ry = 1) => { const c = document.createElement("canvas"); c.width = w; c.height = h; fn(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.anisotropy = 8; return t; };
const zuf = (s) => () => (s = (s * 16807) % 2147483647) / 2147483647;
const ziegel = (rx, ry) => tex(512, 512, (x, w, h) => { x.fillStyle = "#d8cfc0"; x.fillRect(0, 0, w, h); const r = zuf(7); const zh = h / 12, zw = w / 4;
  for (let j = 0; j < 12; j++) for (let i = -1; i < 5; i++) { const off = j % 2 ? zw / 2 : 0, v = r(); x.fillStyle = `rgb(${150 + v * 40},${76 + v * 22},${54 + v * 14})`; x.fillRect(i * zw + off + 3, j * zh + 3, zw - 6, zh - 6);
    x.fillStyle = "rgba(255,255,255,0.07)"; x.fillRect(i * zw + off + 3, j * zh + 3, zw - 6, 4); x.fillStyle = "rgba(0,0,0,0.14)"; x.fillRect(i * zw + off + 3, j * zh + zh - 7, zw - 6, 4); } }, rx, ry);
const std = (o) => new THREE.MeshStandardMaterial(o);
const box = (w, h, d, mm) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mm);

// KELLER (2600, −1400): 16 × 12 × 9. Treppe hinten links hoch zum Absatz (y 5) mit Tür in der linken Wand, dahinter ein Stück Flur.
// Mitte: Fahrrad auf Gestell (Blick +x), Dynamo am Hinterrad, Kabel zur Decke, Glühbirne darüber, Strichliste an der Rückwand rechts.
const KE = kasten(2600, -1400, 16, 12, 9, std({ map: ziegel(4, 2), roughness: 0.9 }), "#8a7a68", 0, "#ffc890");
{ const g = KE.g;
  const holz = std({ color: "#8a5a3a", roughness: 0.75 }), metall = std({ color: "#6a7078", roughness: 0.4, metalness: 0.6 });
  // Linke Wand mit Türöffnung (z −4,3 … −1,7, Höhe 4,2); draußen das Treppenhaus: 9 Stufen von x −9 (y 0,55) hoch bis x −13,5 (y 5), oben Flur
  g.children[4].visible = false; const wm = std({ map: ziegel(1.5, 2), roughness: 0.9 });
  for (const [d, zc, h, y] of [[6 - 4.3, (-6 + -4.3) / 2, 9, 4.5], [6 - 1.7, (-1.7 + 6) / 2, 9, 4.5], [2.6, -3.0, 4.8, 4.2 + 2.4]]) { const w = box(0.3, h, d, wm); w.position.set(-8, y, zc); g.add(w); }
  KE.tuer = new THREE.Group(); const tb = box(0.18, 4.15, 2.55, std({ color: "#6a4228", roughness: 0.6 })); tb.position.set(0, 2.08, 1.28); KE.tuer.add(tb);
  for (const r of [0.45, 1.6, 2.9]) { const lei = box(0.22, 0.1, 2.3, std({ color: "#5a3820", roughness: 0.6 })); lei.position.set(0, r + 0.5, 1.28); KE.tuer.add(lei); }
  const kl = new THREE.Mesh(new THREE.SphereGeometry(0.13, 12, 10), std({ color: "#d8b050", metalness: 0.8, roughness: 0.3 })); kl.position.set(0.15, 2.0, 2.2); KE.tuer.add(kl); const kl2 = kl.clone(); kl2.position.x = -0.15; KE.tuer.add(kl2);
  KE.tuer.position.set(-8, 0, -4.3); g.add(KE.tuer); KE.auf = (a) => { KE.tuer.rotation.y = -a * 1.6; };
  KE.loch = new THREE.Mesh(new THREE.PlaneGeometry(0.1, 0.22), new THREE.MeshBasicMaterial({ color: new THREE.Color(4, 3, 1.4) })); KE.loch.rotation.y = -Math.PI / 2; KE.loch.position.set(-0.1, 1.72, 2.2); KE.tuer.add(KE.loch);
  const th = std({ color: "#a89880", roughness: 0.85 }); KE.stufen = [];
  for (let i = 0; i < 9; i++) { const st = box(0.5, (i + 1) * 0.555, 2.6, std({ color: i % 2 ? "#9a8a78" : "#a89880", roughness: 0.85 })); st.position.set(-8.75 - 0.25 - i * 0.5, (i + 1) * 0.555 / 2, -3.0); g.add(st); KE.stufen.push(st); }
  const bodenTH = box(1.0, 0.2, 2.6, th); bodenTH.position.set(-8.5, -0.1, -3.0); g.add(bodenTH);
  const flur = box(6, 0.2, 6, std({ color: "#b8a080", roughness: 0.8 })); flur.position.set(-16.5, 4.9, -3.0); g.add(flur);
  for (const sz of [-1, 1]) { const tw = box(13, 13, 0.25, std({ color: "#e8dcc4", roughness: 0.9 })); tw.position.set(-14.5, 5.5, -3.0 + sz * 1.42); g.add(tw); }
  const decke = box(13, 0.2, 3.1, std({ color: "#e8e4dc", roughness: 0.9 })); decke.position.set(-14.5, 12.0, -3.0); g.add(decke);
  const ende = box(0.3, 13, 3.1, std({ color: "#e8dcc4", roughness: 0.9 })); ende.position.set(-21, 5.5, -3.0); g.add(ende);
  KE.tl = new THREE.PointLight("#ffd8a8", 0, 9, 1.6); KE.tl.position.set(-9.6, 4.2, -3.0); g.add(KE.tl);
  KE.flurL = new THREE.PointLight("#9ab0ff", 0, 16, 1.5); KE.flurL.position.set(-13.5, 10.5, -3.0); g.add(KE.flurL);
  // meine Zimmertür oben im Flur (Hausschuhe davor)
  KE.zimmertuer = Al.leinwand(2.6, 4.2, { px: 512 }); KE.zimmertuer.position.set(-17.5, 7.0, -1.76); KE.zimmertuer.rotation.y = Math.PI; g.add(KE.zimmertuer);
  KE.zimmertuer.userData.zeichne((x, w, h) => { x.fillStyle = "#f4efe4"; x.fillRect(0, 0, w, h); x.strokeStyle = "#c8bca8"; x.lineWidth = 12; x.strokeRect(30, 30, w - 60, h * 0.42); x.strokeRect(30, h * 0.5, w - 60, h * 0.45);
    x.fillStyle = "#3a8ae8"; x.beginPath(); x.moveTo(w / 2, 90); x.lineTo(w / 2 + 50, 220); x.lineTo(w / 2 - 50, 220); x.fill(); x.fillStyle = "#e83a3a"; x.fillRect(w / 2 - 50, 220, 100, 60); x.fillStyle = "#c8a050"; x.beginPath(); x.arc(w - 70, h * 0.52, 22, 0, 7); x.fill(); }, "tuer");
  // Gestell + Fahrrad (Blick +x), Hinterrad hochgebockt
  KE.rad = O.fahrrad({ farbe: "#2a6a9a" }); KE.rad.rotation.y = Math.PI / 2; KE.rad.scale.setScalar(1.3); KE.rad.position.set(1.4, 0.35, 0.6); g.add(KE.rad);
  for (const s of [-1, 1]) { const a = box(0.12, 1.5, 0.12, metall); a.position.set(-0.16, 0.72, 0.6 + s * 0.45); a.rotation.x = s * 0.35; g.add(a); }
  const ach = box(0.12, 0.12, 1.1, metall); ach.position.set(-0.16, 1.45, 0.6); g.add(ach);
  const vorne = box(0.9, 0.35, 0.9, holz); vorne.position.set(2.96, 0.17, 0.6); g.add(vorne);
  KE.dyn = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.5, 16), std({ color: "#c8ccd2", metalness: 0.7, roughness: 0.25 })); KE.dyn.position.set(-0.8, 2.2, 0.82); g.add(KE.dyn);
  KE.kabel = O.kabel([V(2600 - 0.8, 2.4, -1400 + 0.82), V(2600 - 0.9, 3.5, -1400 + 2.2), V(2600 - 0.4, 8.85, -1400 + 2.6), V(2600 + 2.4, 8.85, -1400 + 0.6)], { farbe: "#c83a2a", dicke: 0.07 }); Wt.scene.add(KE.kabel);
  // Glühbirne über dem Fahrrad
  const fass = box(0.24, 0.3, 0.24, std({ color: "#3a3a3a", roughness: 0.5 })); fass.position.set(2.4, 7.4, 0.6); g.add(fass);
  const schnur = box(0.04, 1.4, 0.04, std({ color: "#1a1a1a" })); schnur.position.set(2.4, 8.2, 0.6); g.add(schnur);
  KE.birneM = new THREE.MeshBasicMaterial({ color: new THREE.Color(1, 1, 1) }); KE.birne = new THREE.Mesh(new THREE.SphereGeometry(0.32, 20, 16), KE.birneM); KE.birne.position.set(2.4, 7.05, 0.6); g.add(KE.birne);
  KE.birnL = new THREE.PointLight("#ffb050", 0, 30, 1.4); KE.birnL.position.set(2.4, 6.6, 0.6); g.add(KE.birnL);
  // Strichliste (Rückwand rechts)
  KE.liste = Al.leinwand(7.2, 5.4, { px: 2048 }); KE.liste.position.set(4.0, 4.4, -5.82); g.add(KE.liste);
  KE.liste.userData.zeichne((x, w, h) => { x.fillStyle = "#e8dcc4"; x.fillRect(0, 0, w, h); x.strokeStyle = "#1a1a24"; x.lineCap = "round"; const r = zuf(5); const sp = 26, rh = 30, gw = 72, gh = 56;
    let k = 0; for (let j = 0; j < sp && k < 2920; j++) for (let i = 0; i < rh && k < 2920; i++) { const ox = 30 + i * (w - 60) / rh, oy = 36 + j * (h - 60) / sp; x.lineWidth = 4.2;
      for (let s = 0; s < 4 && k < 2920; s++, k++) { x.beginPath(); const xx = ox + s * 12 + (r() - 0.5) * 3; x.moveTo(xx, oy); x.lineTo(xx + (r() - 0.5) * 4, oy + gh * 0.6); x.stroke(); }
      if (k < 2920) { x.beginPath(); x.moveTo(ox - 6, oy + gh * 0.5); x.lineTo(ox + 48, oy + gh * 0.1); x.stroke(); k++; } } }, "liste");
  // Kram: Regal mit Gläsern, Thermoskanne, Werkzeug, Fenster oben in der Rückwand
  const reg = O.regal ? O.regal() : null; if (reg) { reg.position.set(7.0, 0, 3.5); reg.rotation.y = -Math.PI / 2; g.add(reg); }
  KE.kanne = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.9, 16), std({ color: "#c83a3a", roughness: 0.35, metalness: 0.3 })); KE.kanne.position.set(-0.3, 0.45, 2.2); g.add(KE.kanne);
  const kf = box(2.6, 1.3, 0.2, std({ color: "#3a3a40", roughness: 0.5 })); kf.position.set(-2.5, 7.6, -5.86); g.add(kf);
  KE.fenster = new THREE.Mesh(new THREE.PlaneGeometry(2.3, 1.05), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.08, 0.1, 0.2) })); KE.fenster.position.set(-2.5, 7.6, -5.75); g.add(KE.fenster);
  const gitter = box(0.06, 1.05, 0.06, metall); for (const gx of [-0.6, 0, 0.6]) { const p = gitter.clone(); p.position.set(-2.5 + gx, 7.6, -5.72); g.add(p); }
  // Babyfoto mit Datum neben der Liste
  KE.foto = Al.leinwand(1.1, 1.4, { px: 512 }); KE.foto.position.set(-0.2, 4.2, -5.82); g.add(KE.foto);
  KE.foto.userData.zeichne((x, w, h) => { x.fillStyle = "#f4f0e8"; x.fillRect(0, 0, w, h); x.fillStyle = "#1a2a4a"; x.fillRect(30, 30, w - 60, h * 0.7); x.fillStyle = "#ffcf6a"; x.beginPath(); x.arc(w / 2, h * 0.36, 70, 0, 7); x.fill();
    x.fillStyle = "#f0c8a0"; x.beginPath(); x.arc(w / 2, h * 0.5, 80, 0, 7); x.fill(); x.fillStyle = "#1a1a1a"; x.beginPath(); x.arc(w / 2 - 28, h * 0.49, 8, 0, 7); x.arc(w / 2 + 28, h * 0.49, 8, 0, 7); x.fill();
    x.fillStyle = "#3a3a3a"; x.font = "700 52px 'Inter Display', sans-serif"; x.textAlign = "center"; x.fillText(B.T({ de: "Nacht 1", en: "Night 1" }), w / 2, h - 40); }, "foto"); }
const birne = (a) => { const k = Math.max(0, a); KE.birneM.color.setRGB(0.25 + 3.2 * k, 0.22 + 2.4 * k, 0.15 + 1.0 * k); KE.birnL.intensity = 80 * k; };
const KEL = (a, b, c) => KE.pos(a, b, c);
// Radeln: Figur auf dem Kellerfahrrad (oder einem Rad r), tritt mit Tempo v
const auf = (f, r, t, v = 1, o = {}) => { r.updateMatrixWorld(true); const sitz = r.localToWorld(V(0, 2.09, -0.45)); const s = f.scale.y, hu = 1.95 * s;
  f.visible = true; f.position.set(sitz.x, sitz.y - hu + 0.05, sitz.z); f.rotation.set(0, r.rotation.y + (r.parent?.rotation?.y ?? 0), 0); const ph = t * 7 * v;
  Fg.pose(f, { ges: o.ges ?? "froh", armL: 1.15, armR: 1.15, armLz: -0.05, armRz: 0.05, kopfNeig: o.kopfNeig ?? 0.05, neig: o.neig ?? 0.18 });
  f.userData.beinL.rotation.x = -0.55 + 0.4 * Math.sin(ph); f.userData.beinR.rotation.x = -0.55 + 0.4 * Math.sin(ph + Math.PI); };

// LEITSTAND im Kraftwerk (2600, 1400): 18 × 12 × 8. Stadtnetz-Tafel (Punkte gehen aus, nur unser Haus bleibt gold), Uhr, Pult mit rotem Hebel.
const LS = kasten(2600, 1400, 18, 12, 8, "#c8d2dc", "#3a4048", 14, "#e8f0ff");
{ const g = LS.g;
  LS.tafel = Al.leinwand(12, 5.2, { px: 2048, leuchtet: true, hell: 1.2 }); LS.tafel.position.set(0, 4.6, -5.8); g.add(LS.tafel);
  LS.uhr = Al.leinwand(3.4, 1.0, { px: 1024, leuchtet: true, hell: 1.4 }); LS.uhr.position.set(0, 7.45, -5.8); g.add(LS.uhr);
  const pult = box(9, 2.1, 2.2, std({ color: "#5a6470", roughness: 0.4, metalness: 0.4 })); pult.position.set(0, 1.05, -1.2); g.add(pult);
  const pd = box(9.2, 0.15, 2.4, std({ color: "#2a3038", roughness: 0.3 })); pd.position.set(0, 2.18, -1.2); g.add(pd);
  for (let i = 0; i < 14; i++) { const k = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.12, 0.1, 12), new THREE.MeshBasicMaterial({ color: new THREE.Color(...[[0.3, 2.4, 0.5], [2.6, 1.8, 0.2], [0.3, 1.2, 2.6]][i % 3]) })); k.position.set(-4 + i * 0.36, 2.3, -1.9 + (i % 2) * 0.3); g.add(k); }
  for (const sx of [-3, 3]) { const sch = Al.leinwand(2.6, 1.6, { px: 512, leuchtet: true }); sch.position.set(sx, 3.35, -2.1); sch.rotation.x = -0.25; g.add(sch);
    Al.schreibe(sch, [sx < 0 ? B.T({ de: "STADTNETZ", en: "CITY GRID" }) : B.T({ de: "LAST 100 %", en: "LOAD 100 %" })], { bg: "#0a2a3a", fg: "#4ef0c0", font: "700 90px 'DejaVu Sans Mono', monospace" }); }
  // Hebel: Sockel + Arm (dreht um x), roter Griff
  const sockel = box(1.4, 1.0, 1.2, std({ color: "#3a3f46", roughness: 0.4, metalness: 0.5 })); sockel.position.set(0, 2.7, -0.7); g.add(sockel);
  LS.hebel = new THREE.Group(); LS.hebel.position.set(0, 3.1, -0.7); g.add(LS.hebel);
  const arm = box(0.22, 2.6, 0.22, std({ color: "#b8bec6", metalness: 0.8, roughness: 0.25 })); arm.position.y = 1.3; LS.hebel.add(arm);
  const griff = new THREE.Mesh(new THREE.CylinderGeometry(0.32, 0.32, 0.9, 20), new THREE.MeshPhysicalMaterial({ color: "#e02a2a", roughness: 0.3, clearcoat: 1 })); griff.rotation.z = Math.PI / 2; griff.position.y = 2.6; LS.hebel.add(griff);
  const schild = Al.leinwand(2.6, 0.7, { px: 1024 }); schild.position.set(0, 2.5, -0.09); g.add(schild);
  Al.schreibe(schild, [B.T({ de: "STADT AUS · 22:00", en: "CITY OFF · 10 PM" })], { bg: "#f2c21a", fg: "#141414", font: "900 120px 'Inter Display', sans-serif" });
  const fen = new THREE.Mesh(new THREE.PlaneGeometry(5, 3), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.04, 0.06, 0.14) })); fen.position.set(-8.84, 4.8, 0); fen.rotation.y = Math.PI / 2; g.add(fen);
  LS.zange = new THREE.Group(); const zm2 = std({ color: "#c83a2a", roughness: 0.4 }), zs = std({ color: "#9aa0a8", metalness: 0.8, roughness: 0.3 });
  for (const s of [-1, 1]) { const gr = box(0.22, 1.9, 0.22, zm2); gr.position.set(s * 0.25, -0.95, 0); gr.rotation.z = s * 0.15; LS.zange.add(gr); const b = box(0.2, 0.9, 0.12, zs); b.position.set(s * 0.12, 0.45, 0); LS.zange.add(b); }
  Wt.scene.add(LS.zange); LS.zange.visible = false; }
// Stadtnetz-Tafel: an = 0…1 (wie viele Punkte leuchten), unser Haus immer gold
const tafelZeichnen = (an, unser = 1, gruen = 0) => { const k = Math.round(an * 20) / 20; const key = k + ":" + unser + ":" + gruen; if (LS.tafel.userData.key === key) return; LS.tafel.userData.key = key;
  LS.tafel.userData.zeichne((x, w, h) => { x.fillStyle = "#06121e"; x.fillRect(0, 0, w, h); x.strokeStyle = "#1a3a5a"; x.lineWidth = 3; for (let i = 1; i < 16; i++) { x.beginPath(); x.moveTo(i * w / 16, 0); x.lineTo(i * w / 16, h); x.stroke(); } for (let j = 1; j < 7; j++) { x.beginPath(); x.moveTo(0, j * h / 7); x.lineTo(w, j * h / 7); x.stroke(); }
    const r = zuf(13); for (let i = 0; i < 900; i++) { const px = 40 + r() * (w - 80), py = 40 + r() * (h - 80), o = r(); if (o < an) { x.fillStyle = gruen ? "#5af07a" : "#ffd04a"; x.fillRect(px, py, 9, 9); } else { x.fillStyle = "#1a2632"; x.fillRect(px, py, 7, 7); } }
    if (unser) { x.fillStyle = "#ffb030"; x.shadowColor = "#ffb030"; x.shadowBlur = 40; x.beginPath(); x.arc(w * 0.52, h * 0.46, 22, 0, 7); x.fill(); x.shadowBlur = 0; } }); };
// Uhren im Bild: englisch im 12-Stunden-Format (21:59 → 9:59)
const u12 = (txt) => EN_ ? txt.replace(/^(\d\d):(\d\d)$/, (_, h, m) => `${(+h % 12) || 12}:${m}`) : txt;
const uhrZeigen = (txt, rot = false) => Al.schreibe(LS.uhr, [u12(txt)], { bg: "#0a0a0c", fg: rot ? "#ff3a2a" : "#4ef07a", font: "700 300px 'DejaVu Sans Mono', monospace" });
const hebel = (a) => { LS.hebel.rotation.x = lerp(-0.75, 0.75, a); };   // a 0 = oben (Strom an), 1 = unten (aus)
const hebelGriff = () => { LS.hebel.updateMatrixWorld(true); return LS.hebel.localToWorld(V(0, 2.6, 0)); };

// BAD (2600, 200): Wanne mit Wasser, Fliesen
const BAD = kasten(2600, 200, 9, 8, 6.5, std({ map: tex(256, 256, (x, w, h) => { x.fillStyle = "#c8dce8"; x.fillRect(0, 0, w, h); x.fillStyle = "#e8f2f8"; for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) x.fillRect(i * 64 + 3, j * 64 + 3, 58, 58); }, 6, 3), roughness: 0.4 }), "#e8e8ec", 12);
{ const g = BAD.g; const wan = box(6.2, 1.9, 3.0, new THREE.MeshPhysicalMaterial({ color: "#ffffff", roughness: 0.2, clearcoat: 1 })); wan.position.set(0, 0.95, -2.3); g.add(wan);
  const in_ = box(5.6, 0.1, 2.4, std({ color: "#7ac8f0", roughness: 0.1, metalness: 0.1, transparent: true, opacity: 0.92 })); in_.position.set(0, 1.75, -2.3); g.add(in_);
  for (let i = 0; i < 26; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.2 + (i % 4) * 0.08, 10, 8), std({ color: "#ffffff", roughness: 0.6 })); s.position.set(-2.6 + (i * 0.43) % 5.2, 1.85, -3.3 + ((i * 0.77) % 2.0)); g.add(s); }
  BAD.ente = new THREE.Group(); const ek = new THREE.Mesh(new THREE.SphereGeometry(0.32, 16, 12), std({ color: "#ffd020", roughness: 0.4 })); ek.scale.set(1.2, 0.8, 1); BAD.ente.add(ek);
  const ekk = new THREE.Mesh(new THREE.SphereGeometry(0.2, 14, 10), std({ color: "#ffd020", roughness: 0.4 })); ekk.position.set(0.25, 0.3, 0); BAD.ente.add(ekk); const sn = box(0.18, 0.06, 0.12, std({ color: "#f07a1a" })); sn.position.set(0.48, 0.28, 0); BAD.ente.add(sn);
  BAD.ente.position.set(1.8, 1.95, -1.6); g.add(BAD.ente);
  const hahn = box(0.2, 0.9, 0.2, std({ color: "#c8ccd2", metalness: 0.8, roughness: 0.2 })); hahn.position.set(-2.9, 2.4, -3.6); g.add(hahn); }

// ---------- Weitere Requisiten ----------
const handyB = O.smartphone({}); Wt.scene.add(handyB); handyB.visible = false;
const hc = document.createElement("canvas"); hc.width = 360; hc.height = 640; const hTex = new THREE.CanvasTexture(hc); hTex.colorSpace = THREE.SRGBColorSpace;
handyB.userData.schirm.material = new THREE.MeshBasicMaterial({ map: hTex, color: new THREE.Color(1.15, 1.15, 1.15) });
const akkuSeite = (x, w, h, p = 1) => { x.fillStyle = "#101014"; x.fillRect(0, 0, w, h); x.strokeStyle = "#f4f4f4"; x.lineWidth = 14; x.strokeRect(w * 0.2, h * 0.3, w * 0.6, h * 0.3); x.fillStyle = "#f4f4f4"; x.fillRect(w * 0.8, h * 0.4, w * 0.06, h * 0.1);
  x.fillStyle = p < 0.05 ? "#ff3a2a" : "#4ef07a"; x.fillRect(w * 0.2 + 12, h * 0.3 + 12, Math.max(10, (w * 0.6 - 24) * p), h * 0.3 - 24); x.fillStyle = "#ffffff"; x.font = "900 120px 'Inter Display', sans-serif"; x.textAlign = "center"; x.fillText(Math.round(p * 100) + " %", w / 2, h * 0.78); };
const seite = (fn, key) => { if (hc.key === key) return; hc.key = key; const x = hc.getContext("2d"); x.clearRect(0, 0, 360, 640); fn(x, 360, 640); hTex.needsUpdate = true; };
const handyHand = (f, rechts = true, dy = 0, dz = 0.15) => { handyB.visible = true; const h = Fg.handPos(f, rechts); handyB.position.copy(h).add(V(0, 0.55 + dy, 0)); handyB.rotation.set(-0.25, f.rotation.y, 0);
  handyB.translateZ(dz); handyB.scale.setScalar(f.scale.y / 0.9 * 0.55); };
// Waschmaschine auf Sackkarre
const wasch = new THREE.Group(); { const w = box(2.2, 2.4, 2.0, new THREE.MeshPhysicalMaterial({ color: "#f4f4f6", roughness: 0.3, clearcoat: 0.6 })); w.position.y = 1.55; wasch.add(w);
  const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.7, 0.12, 28), std({ color: "#3a4a5a", roughness: 0.1, metalness: 0.4 })); tr.rotation.x = Math.PI / 2; tr.position.set(0, 1.45, 1.02); wasch.add(tr);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.72, 0.08, 10, 28), std({ color: "#c8ccd2", metalness: 0.8, roughness: 0.2 })); ring.position.set(0, 1.45, 1.06); wasch.add(ring);
  const kn = box(1.8, 0.3, 0.1, std({ color: "#d8dce0" })); kn.position.set(0, 2.55, 1.02); wasch.add(kn);
  const sk = box(2.4, 0.12, 1.0, std({ color: "#c83a2a", roughness: 0.5 })); sk.position.set(0, 0.25, 0.1); wasch.add(sk);
  for (const s of [-1, 1]) { const st = box(0.12, 3.6, 0.12, std({ color: "#c83a2a" })); st.position.set(s * 1.1, 1.9, -1.1); wasch.add(st); const r = new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.35, 0.2, 18), std({ color: "#1a1a1a" })); r.rotation.z = Math.PI / 2; r.position.set(s * 1.25, 0.35, -0.9); wasch.add(r); } }
Wt.scene.add(wasch); wasch.visible = false;
// Teekanne in Mamas Hand
const kanne = new THREE.Group(); { const k = new THREE.Mesh(new THREE.SphereGeometry(0.5, 20, 16), new THREE.MeshPhysicalMaterial({ color: "#3ab8a0", roughness: 0.3, clearcoat: 1 })); k.scale.y = 0.8; kanne.add(k);
  const t = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.1, 0.6, 8), k.material); t.rotation.z = -1.0; t.position.set(0.55, 0.12, 0); kanne.add(t); const d = new THREE.Mesh(new THREE.TorusGeometry(0.28, 0.06, 8, 16, Math.PI), k.material); d.position.set(-0.5, 0.1, 0); d.rotation.z = Math.PI / 2; kanne.add(d); }
Wt.scene.add(kanne); kanne.visible = false;
// Tassen auf dem Couchtisch
const tassen = new THREE.Group(); for (let i = 0; i < 6; i++) { const ta = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.18, 0.35, 14), new THREE.MeshPhysicalMaterial({ color: ["#f4f4f4", "#e85a7a", "#3a8ae8", "#f2c21a"][i % 4], roughness: 0.3, clearcoat: 0.6 })); ta.position.set(-1.1 + (i % 3) * 1.0, 1.58, -0.45 + Math.floor(i / 3) * 0.9); tassen.add(ta); }
ST.g.add(tassen); tassen.visible = false; tassen.position.set(0, 0, 0.3);
// Hausschuhe auf der Treppe / vor der Zimmertür
const schuhe = new THREE.Group(); for (const s of [-1, 1]) { const sc = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.28, 0.95), std({ color: "#3a8ae8", roughness: 0.9 })); sc.position.x = s * 0.32; schuhe.add(sc); const bo = new THREE.Mesh(new THREE.SphereGeometry(0.16, 10, 8), std({ color: "#ffffff", roughness: 0.9 })); bo.position.set(s * 0.32, 0.2, 0.32); schuhe.add(bo); }
Wt.scene.add(schuhe); schuhe.visible = false;
// Schlüssel in der Hand
const schluessel = new THREE.Group(); { const r = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.05, 8, 16), std({ color: "#d8b050", metalness: 0.8, roughness: 0.3 })); schluessel.add(r); const b = box(0.08, 0.5, 0.04, r.material); b.position.y = -0.4; schluessel.add(b); }
Wt.scene.add(schluessel); schluessel.visible = false;
// Limousine, Reporter-Wagen, Hubschrauber, Schilder, Mikrofone, Kamera
const limo = O.limousine(); Wt.scene.add(limo); limo.visible = false;
const tvWagen = ["CNN", "NHK", "GLOBO"].map((tx, i) => { const w = O.werkstattwagen({ farbe: ["#c82a2a", "#f4f4f4", "#1a8a3a"][i], kasten: ["#f4f4f4", "#e8e8ec", "#f4f4f4"][i], schrift: ["#c82a2a", "#c82a2a", "#1a8a3a"][i], text: tx }); Wt.scene.add(w); w.visible = false; return w; });
const heli = new THREE.Group(); { const rot = new THREE.MeshPhysicalMaterial({ color: "#1a2a4a", roughness: 0.3, clearcoat: 1 });
  const k = new THREE.Mesh(new THREE.SphereGeometry(2.2, 20, 16), rot); k.scale.set(1, 0.85, 1.5); heli.add(k);
  const gl = new THREE.Mesh(new THREE.SphereGeometry(1.6, 18, 14), std({ color: "#8ac8f0", roughness: 0.05, metalness: 0.3 })); gl.scale.set(1, 0.8, 1); gl.position.set(0, 0.3, 1.6); heli.add(gl);
  const sw = box(0.5, 0.5, 6, rot); sw.position.set(0, 0.6, -5); heli.add(sw); const fl = box(0.15, 1.6, 1.2, rot); fl.position.set(0, 1.3, -7.8); heli.add(fl);
  heli.userData.rotor = new THREE.Group(); for (const a of [0, Math.PI / 2]) { const b = box(11, 0.1, 0.45, std({ color: "#2a2a2e" })); b.rotation.y = a; heli.userData.rotor.add(b); } heli.userData.rotor.position.y = 2.2; heli.add(heli.userData.rotor);
  for (const s of [-1, 1]) { const ku = box(0.15, 0.15, 5, std({ color: "#2a2a2e" })); ku.position.set(s * 1.4, -2.2, 0); heli.add(ku); }
  heli.userData.kegel = Wt.kegel("#e8f0ff", 1.1, 50, 9); Wt.scene.add(heli.userData.kegel); heli.userData.kegel.visible = false; }
Wt.scene.add(heli); heli.visible = false;
const heliSetzen = (t, an, mitte = V(HAUS.x, 0, HF - 6), r = 26, h = 62) => { heli.visible = an; heli.userData.kegel.visible = an; if (!an) return; const a = t * 0.25;
  heli.position.set(mitte.x + Math.sin(a) * r, h, mitte.z + Math.cos(a) * r); heli.rotation.set(0.08, a + Math.PI / 2, 0); heli.userData.rotor.rotation.y = t * 22; heli.userData.kegel.userData.richte(heli.position.clone().add(V(0, -2, 0)), V(mitte.x, 0, mitte.z)); };
const schilder = demo.map((f, i) => { const s = Al.leinwand(3.4, 1.4, { px: 1024 }); Wt.scene.add(s); s.visible = false; const st = box(0.12, 2.6, 0.12, std({ color: "#8a5a3a" })); st.position.y = -1.9; s.add(st);
  Al.schreibe(s, [B.T({ de: ["LICHT AN!", "LASST DAS LICHT AN!", "DANKE ❤", "STROM FÜR ALLE!"][i], en: ["LIGHTS ON!", "LEAVE THE LIGHTS ON!", "THANK YOU ❤", "POWER FOR ALL!"][i] })], { bg: ["#ffe53a", "#ffffff", "#ff7aa8", "#7ae0ff"][i], fg: "#141414", font: "900 150px 'Inter Display', sans-serif" }); return s; });
const schildHoch = (i, f, t) => { const s = schilder[i]; s.visible = true; const h = Fg.handPos(f, true); s.position.copy(h).add(V(0, 2.3 + 0.15 * Math.sin(t * 3 + i), 0)); s.rotation.set(0, f.rotation.y, 0); };
const mikro = new THREE.Group(); { const st = box(0.12, 0.7, 0.12, std({ color: "#1a1a1a" })); mikro.add(st); const k = new THREE.Mesh(new THREE.SphereGeometry(0.2, 12, 10), std({ color: "#2a2a2e", roughness: 0.8 })); k.position.y = 0.45; mikro.add(k); }
const mikros = [0, 1, 2].map(() => { const m = mikro.clone(); Wt.scene.add(m); m.visible = false; return m; });
const tvKamera = new THREE.Group(); { const k = box(0.9, 0.9, 1.8, std({ color: "#2a2a30", roughness: 0.4 })); tvKamera.add(k); const o = new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.4, 0.6, 16), std({ color: "#1a1a1a" })); o.rotation.x = Math.PI / 2; o.position.z = 1.1; tvKamera.add(o);
  const l = new THREE.Mesh(new THREE.SphereGeometry(0.08, 8, 6), new THREE.MeshBasicMaterial({ color: new THREE.Color(3, 0.3, 0.3) })); l.position.set(0.3, 0.5, 0.6); tvKamera.add(l); }
Wt.scene.add(tvKamera); tvKamera.visible = false;
// Kino-Leinwand auf dem Platz (Minecraft), Popcorn-Wagen
const kino = Al.leinwand(19, 8.5, { px: 1600, leuchtet: true, hell: 1.25 }); Wt.scene.add(kino); kino.visible = false;
kino.userData.zeichne((x, w, h) => { LOGO.minecraft(x, w, h, { landschaft: true }); }, "kino");
const kinoGestell = new THREE.Group(); for (const s of [-1, 1]) { const p = box(0.4, 13, 0.4, std({ color: "#2a2a30", metalness: 0.5, roughness: 0.4 })); p.position.set(s * 9.8, 6.5, 0); kinoGestell.add(p); } Wt.scene.add(kinoGestell); kinoGestell.visible = false;
// Satellitenfoto (Leinwand fern, Kamera davor), NASA-Anruf
const sat = Al.leinwand(16, 9, { px: 1600, leuchtet: true, hell: 1.2 }); sat.position.set(3000, 60, 3000); Wt.scene.add(sat);
const satZeichnen = (punkt = 1, alle = 0) => { const key = punkt + ":" + Math.round(alle * 20); if (sat.userData.key === key) return; sat.userData.key = key; sat.userData.zeichne((x, w, h) => { x.fillStyle = "#02040a"; x.fillRect(0, 0, w, h);
  const r = zuf(3); x.fillStyle = "#0a1220"; x.beginPath(); x.moveTo(w * 0.32, h * 0.08); x.lineTo(w * 0.62, h * 0.05); x.lineTo(w * 0.7, h * 0.3); x.lineTo(w * 0.66, h * 0.62); x.lineTo(w * 0.7, h * 0.92); x.lineTo(w * 0.36, h * 0.95); x.lineTo(w * 0.3, h * 0.6); x.lineTo(w * 0.26, h * 0.3); x.closePath(); x.fill();
  x.strokeStyle = "#16243a"; x.lineWidth = 4; x.stroke();
  for (let i = 0; i < 1400; i++) { const px = w * (0.27 + r() * 0.42), py = h * (0.07 + r() * 0.86), ok = r() < alle; if (ok) { x.fillStyle = "rgba(255,200,90," + (0.4 + r() * 0.6) + ")"; x.fillRect(px, py, 3 + r() * 4, 3 + r() * 4); } }
  if (punkt) { const gx = w * 0.49, gy = h * 0.47; const gr = x.createRadialGradient(gx, gy, 0, gx, gy, 60); gr.addColorStop(0, "rgba(255,230,160,1)"); gr.addColorStop(0.25, "rgba(255,180,60,0.8)"); gr.addColorStop(1, "rgba(255,160,40,0)"); x.fillStyle = gr; x.fillRect(gx - 60, gy - 60, 120, 120); }
  x.fillStyle = "rgba(255,255,255,0.75)"; x.font = "700 34px 'DejaVu Sans Mono', monospace"; x.textAlign = "left"; x.fillText("SAT-7 · 22:04 · 51.2°N", 40, h - 40); }); };
const satBlick = (q, nah = 0) => { kamera.fahrt(q, V(3000, 60, 3000 + 13 - nah * 4), V(3000, 60, 3000 + 12 - nah * 9), V(3000, 60, 3000), V(3000 + 0.4 * nah, 60, 3000), 40); Z_.fovQuer = 1; };
const nasa = (x, w, h) => { x.fillStyle = "#0b1a3a"; x.fillRect(0, 0, w, h); const lw = w * 0.62; x.save(); x.translate((w - lw) / 2, h * 0.12); LOGO.nasa(x, lw, lw * 0.83); x.restore();
  x.fillStyle = "#ffffff"; x.font = "700 64px 'Inter Display', sans-serif"; x.textAlign = "center"; x.fillText(B.T({ de: "ruft an …", en: "calling …" }), w / 2, h * 0.7); x.fillStyle = "#3ad86a"; x.beginPath(); x.arc(w * 0.7, h * 0.86, 56, 0, 7); x.fill(); x.fillStyle = "#e83a3a"; x.beginPath(); x.arc(w * 0.3, h * 0.86, 56, 0, 7); x.fill(); };

// ---------- Kellerfenster an der Hauswand (von innen nach draußen schauen) ----------
// Rahmen außen an der Hausfront bei x = HAUS.x + 6, Unterkante y 0,15. Kamera dahinter (im Haus) schaut auf den Platz.
const KF = new THREE.Group(); { const m = std({ color: "#3a3a40", roughness: 0.5 }); for (const [w, h, x, y] of [[3.4, 0.35, 0, 1.6], [3.4, 0.35, 0, 0.17], [0.35, 1.8, -1.55, 0.9], [0.35, 1.8, 1.55, 0.9]]) { const b = box(w, h, 0.5, m); b.position.set(x, y, 0); KF.add(b); }
  for (const gx of [-0.6, 0, 0.6]) { const s = box(0.07, 1.25, 0.07, std({ color: "#5a5e66", metalness: 0.6, roughness: 0.4 })); s.position.set(gx, 0.9, 0.05); KF.add(s); } }
KF.position.set(HAUS.x + 6, 0.02, HF - 0.3); Wt.scene.add(KF); KF.visible = false;
const KFP = (x, y, z) => V(KF.position.x + x, y, KF.position.z + z);

// ---------- Figuren-Plätze ----------
const sofaSitz = (f, x, ges = "froh", o = {}) => stell(f, loc(ST, x, f === ich || f === ichPyj || f === ben || f === yilmazK ? 0.62 : 0.2, -3.3), 0, { sitz: 1, ges, ...o });
const stube = (s = 14) => { STROM_AN(); Al.raumlicht(ST, s, "#ffe8c8"); };
const kueche = () => { STROM_AN(); Al.raumlicht(KU, 12, "#ffe8c8"); };
const keller = (b = 1) => { birne(b); Al.raumlicht(null); Wt.hemi.intensity = 0.25; };
const leit = () => { LS.an(); Al.raumlicht(null); };
const zimmerNacht = () => { Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAn ?? Rq.ZIMMER.schirm.material; Rq.ZIMMER.licht.intensity = 18; Rq.ZIMMER.lichterkette.visible = true; };
const platzNacht = () => { Wt.hemi.intensity = 0.45; };

// ---------- Kerzen in den Fenstern ringsum (nachts immer) ----------
const KERZEN = (() => { const P = []; const r = zuf(17); for (const l of Wt.LOTS) { if (l === HAUS || Math.abs(l.x) > 170 || Math.abs(l.z) > 170) continue;
    for (let k = 0; k < 7; k++) { const seite = Math.floor(r() * 4), y = 3 + Math.floor(r() * Math.max(1, (l.h - 6) / 3.2)) * 3.2; const u = (r() - 0.5) * 0.8;
      const [x, z, ry] = seite === 0 ? [l.x + u * l.w, l.z + l.d / 2 + 0.2, 0] : seite === 1 ? [l.x + u * l.w, l.z - l.d / 2 - 0.2, Math.PI] : seite === 2 ? [l.x + l.w / 2 + 0.2, l.z + u * l.d, Math.PI / 2] : [l.x - l.w / 2 - 0.2, l.z + u * l.d, -Math.PI / 2];
      P.push({ x, y, z, ry }); } }
  const m = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.9, 1.3), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 1.3, 0.45) }), P.length); m.frustumCulled = false;
  const M4 = new THREE.Matrix4(); P.forEach((p, i) => { M4.makeRotationY(p.ry); M4.setPosition(p.x, p.y, p.z); m.setMatrixAt(i, M4); }); Wt.scene.add(m); m.visible = false; return m; })();
// Haustür + Klingel an unserer Hausfront, Verteilerkasten mit dicker Leitung
const tuerHaus = Al.leinwand(4.4, 6.6, { px: 512 }); tuerHaus.position.set(HAUS.x, 3.3, HF - 0.22); tuerHaus.rotation.y = Math.PI; Wt.scene.add(tuerHaus);
tuerHaus.userData.zeichne((x, w, h) => { x.fillStyle = "#3a2618"; x.fillRect(0, 0, w, h); x.fillStyle = "#4e3422"; x.fillRect(24, 24, w - 48, h - 48); x.fillStyle = "#ffd890"; x.fillRect(70, 70, w - 140, h * 0.45);
  x.strokeStyle = "#2a1a10"; x.lineWidth = 12; x.strokeRect(70, 70, w - 140, h * 0.45); x.fillStyle = "#c8a050"; x.beginPath(); x.arc(w - 80, h * 0.64, 20, 0, 7); x.fill(); }, "haustuer");
const klingel = Al.leinwand(0.9, 1.4, { px: 256, leuchtet: true, hell: 1.1 }); klingel.position.set(HAUS.x + 3.0, 3.6, HF - 0.22); klingel.rotation.y = Math.PI; Wt.scene.add(klingel);
klingel.userData.zeichne((x, w, h) => { x.fillStyle = "#c8ccd4"; x.fillRect(0, 0, w, h); for (let i = 0; i < 4; i++) { const y = 26 + i * 72; x.fillStyle = "#f4f2ea"; x.fillRect(18, y, w - 80, 50); x.fillStyle = "#1a1a1a"; x.font = "700 28px 'Inter Display', sans-serif"; x.textBaseline = "middle"; x.textAlign = "left";
  x.fillText(["Novak", "Yilmaz", "Wir", "Huber"][i], 26, y + 26); x.fillStyle = i === 2 ? "#ffd04a" : "#e8e8e8"; x.beginPath(); x.arc(w - 34, y + 25, 18, 0, 7); x.fill(); } }, "klingel");
const vert = new THREE.Group(); { const k = box(2.4, 3.2, 1.2, std({ color: "#9aa4a8", roughness: 0.5, metalness: 0.4 })); k.position.y = 1.6; vert.add(k);
  const bl = Al.leinwand(0.9, 0.8, { px: 256 }); bl.position.set(0, 2.4, 0.61); vert.add(bl); Al.schreibe(bl, ["⚡"], { bg: "#f2c21a", fg: "#141414", font: "900 200px sans-serif" }); }
vert.position.set(HAUS.x - 8, 0, HF - 1.0); vert.rotation.y = Math.PI; Wt.scene.add(vert); vert.visible = false;
const leitung = O.kabel([V(HAUS.x - 8, 1.0, HF - 1.7), V(HAUS.x - 8, 0.2, HF - 3), V(HAUS.x - 8, 0.15, HF - 12), V(HAUS.x - 8, 0.15, HF - 40)], { farbe: "#1a1a1a", dicke: 0.22 }); Wt.scene.add(leitung); leitung.visible = false;
const leitung2 = O.kabel([V(HAUS.x - 8, 0.15, HF - 4.2), V(HAUS.x - 8.4, 0.15, HF - 12), V(HAUS.x - 8, 0.15, HF - 40)], { farbe: "#1a1a1a", dicke: 0.22 }); Wt.scene.add(leitung2); leitung2.visible = false;
// Fernseher in der Stube zeigt Minecraft
const tvBild = Al.leinwand(4.1, 2.3, { px: 1024, leuchtet: true, hell: 1.2 }); tvBild.position.copy(loc(ST, 6.66, 3.2, 1)); tvBild.rotation.y = -Math.PI / 2; Wt.scene.add(tvBild); tvBild.visible = false;
tvBild.userData.zeichne((x, w, h) => LOGO.minecraft(x, w, h), "mc");
// Wanduhr in der Stube
const wanduhr = Al.leinwand(1.6, 0.6, { px: 512, leuchtet: true, hell: 1.3 }); wanduhr.position.copy(loc(ST, -0.2, 5.6, -5.83)); Wt.scene.add(wanduhr); wanduhr.visible = false;
const wanduhrZ = (txt) => { wanduhr.visible = true; Al.schreibe(wanduhr, [u12(txt)], { bg: "#111", fg: "#ff3a2a", font: "700 260px 'DejaVu Sans Mono', monospace" }); };
// Babybett und Baby (Rückblick), Gesetz-Plakat im Leitstand, Eis, goldenes Fahrrad, Fahrräder vor dem Kellerfenster, Laptop, Kühlschrank auf Rollen
const babybett = O.babybett(); zm.add(babybett); babybett.visible = false;
const baby = Fg.figur({ haut: "#f0c8a0", hemd: "#f8e8a0", hose: "#f8e8a0", haare: "#5a3418", frisur: "glatze", baby: true, skala: 0.45, ...S });
const gesetz = Al.leinwand(3.6, 4.6, { px: 1024 }); gesetz.position.copy(LS.pos(6.5, 4.4, -5.82)); Wt.scene.add(gesetz);
Al.schreibe(gesetz, B.T({ de: ["GESETZ", "§ 1", "UM 22:00", "SCHLÄFT", "DIE STADT.", "SEIT 1996"], en: ["LAW", "§ 1", "AT 10 PM", "THE CITY", "SLEEPS.", "SINCE 1996"] }), { bg: "#f4ecd8", fg: "#2a1a10", font: "900 120px 'Inter Display', sans-serif" });
const eis = O.eiswaffel({ kugeln: ["#f8c8d8", "#8a5a3a", "#f4f0e0"] }); Wt.scene.add(eis); eis.visible = false;
const goldRad = O.fahrrad({ farbe: "#e8b830" }); Wt.scene.add(goldRad); goldRad.visible = false;
const radBen = O.fahrrad({ farbe: "#3ab88a" }); Wt.scene.add(radBen); radBen.visible = false;
const raeder = [0, 1, 2, 3, 4, 5].map(i => { const r = O.fahrrad({ farbe: ["#e83a3a", "#3a8ae8", "#f2c21a", "#e85aa8", "#f4f4f4", "#ff8a2a"][i] }); Wt.scene.add(r); r.visible = false; return r; });
const laptop = new THREE.Group(); { const u = box(1.3, 0.08, 0.9, std({ color: "#b8bec6", metalness: 0.6, roughness: 0.3 })); laptop.add(u); const o = box(1.3, 0.9, 0.06, u.material); o.position.set(0, 0.45, -0.45); o.rotation.x = -0.2; laptop.add(o);
  const sc = new THREE.Mesh(new THREE.PlaneGeometry(1.15, 0.75), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.6, 1.1, 1.8) })); sc.position.set(0, 0.45, -0.41); sc.rotation.x = -0.2; laptop.add(sc); }
Wt.scene.add(laptop); laptop.visible = false;
const kuehlR = O.kuehlschrank({ farbe: "#f2f4f8" }); kuehlR.scale.setScalar(0.62); Wt.scene.add(kuehlR); kuehlR.visible = false;
const steckdosen = new THREE.Group(); for (let i = 0; i < 5; i++) { const l = box(1.8, 0.35, 0.6, std({ color: "#f4f4f4", roughness: 0.5 })); l.position.set(-3 + i * 1.5, 0.18, (i % 2) * 0.9); steckdosen.add(l);
  for (let k = 0; k < 4; k++) { const d = new THREE.Mesh(new THREE.CircleGeometry(0.11, 10).rotateX(-Math.PI / 2), std({ color: "#3a3a3a" })); d.position.set(-3.6 + i * 1.5 + k * 0.4, 0.36, (i % 2) * 0.9); steckdosen.add(d); } }
Wt.scene.add(steckdosen); steckdosen.visible = false;
const funkenL = new THREE.PointLight("#9ad0ff", 0, 20, 1.5); Wt.scene.add(funkenL);

// ---------- Gemeinsame Einstellungs-Hilfen ----------
const DOOR = (x = 0, y = 0, z = 0) => V(HAUS.x + x, y, HF + z);        // vor unserer Haustür (−z = zum Platz)
const PLATZM = V(HAUS.x, 0, HF - 30);
const nacht = (strom = "aus", t0) => { Wt.U.uTag.value = 0; KERZEN.visible = true; platzNacht(); if (strom === "an") STROM_AN(); else if (strom === "welle") STROM_AUS(t0); else if (strom === "zurueck") STROM_ZURUECK(t0); else STROM_AUS(); };
const tagHell = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); STROM_AN(); KERZEN.visible = false; };
const TAG_L = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const menge = (o = {}) => { Z_.menge = { dx: HAUS.x + (o.x ?? 0), dz: HF - (o.abst ?? 26), licht: o.licht ?? 0.5, armeHoch: o.arme ?? (() => 0), huepf: o.huepf ?? (() => 0), ohne: o.ohne }; };
const masse = (t, o = {}) => MASSE.setzen(t, o);
const nichtNah = (p, r = 10) => (x, z) => Math.hypot(x - p.x, z - p.z) < r;
const kellerIch = (t, v, ges = "schwitzen", f = ich) => auf(f, KE.rad, t, v, { ges, neig: 0.15 + 0.1 * Math.min(1, v) });
const opaTreppe = (ges = "muede", o = {}) => stell(opa, KEL(-10.5, 0.98, -3.0), Math.PI / 2, { sitz: 1, ges, armL: 0.3, armR: o.armR ?? 0.3, kopfNeig: o.kopfNeig ?? 0.15 });
const stufeY = (x) => x > -8.75 ? 0 : x < -13.25 ? 5 : (Math.max(0, Math.min(8, Math.round((-x - 9) / 0.5))) + 1) * 0.555;
const tuerOffen = (a = 1) => { KE.auf(a); KE.flurL.intensity = 18; };

// ===================== HOOK =====================
const T_AUS0 = wz("aus", 0) - 0.6;
// 0 Stadt hell → um Punkt zehn geht überall der Strom aus (Luft über dem Platz, unser Haus golden)
sh(E[0] + 0.1, (t, q) => { nacht("welle", T_AUS0); hausLeuchtet(1); uhrzeit(t < T_AUS0 + 0.2 ? "21:59" : "22:00", t < T_AUS0 + 0.2 ? "9:59 PM" : "10:00 PM");
  kamera.fahrt(q, V(HAUS.x - 6, 110, -40), V(HAUS.x - 2, 92, -26), V(HAUS.x, 14, HF), V(HAUS.x, 18, HF), 54); NACHT_L(); });
// 1 Straße für Straße (Straße mit Laternen, Fenster gehen aus)
sh(E[1] + 0.1, (t, q) => { nacht("welle", T_AUS0); hausLeuchtet(1); kamera.fahrt(q, V(-60, 4, 40), V(-60, 5, 20), V(-60, 6, -120), V(-58, 8, -140), 52); NACHT_L(); wisch(t, 1); });
// 2 Nur ein Haus leuchtet: unseres
sh(E[2] + 0.3, (t, q) => { nacht(); hausLeuchtet(1); kamera.fahrt(q, V(HAUS.x - 30, 40, HF - 74), V(HAUS.x - 18, 32, HF - 58), V(HAUS.x, 26, HF), V(HAUS.x, 30, HF), 50); GOLD_L(); wisch(t, 2); });
// 3 Zwanzigtausend Menschen vor unserer Tür
sh(E[3] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); masse(t, { huepf: 0.12, arme: i => i % 3 === 0 }); menge({ abst: 14, licht: 0.9, arme: i => i % 2 === 0, huepf: i => 0.1 * Math.max(0, Math.sin(t * 5 + i)) });
  Z_.zaehler = { wert: Math.round(B.zaehlen(t, Z[3], wz("zwanzigtausend", 3) + 0.6, 0, 20000)), farbe: "gelb", vorzeichen: false, einheit: B.T({ de: " Menschen", en: " people" }) };
  kamera.luft(q, V(HAUS.x, 4, HF - 24), 62, 70, 30, 40, Math.PI - 0.5, Math.PI - 0.2, 56); GOLD_L(); wisch(t, 3); });
// 4 Der Bürgermeister wollte uns den Strom abstellen
sh(E[4] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); limo.visible = true; limo.position.copy(DOOR(-9, 0, -16)); limo.rotation.y = Math.PI / 2;
  stell(bm, DOOR(-2, 0, -12), 0.3, { ges: "schreien", armR: 1.6 + 0.15 * Math.sin(t * 6), armRz: -0.1 }); masse(t, { ohne: nichtNah(DOOR(-4, 0, -14), 14) });
  kamera.fahrt(q, DOOR(-6, 4.2, -21), DOOR(-5, 4.0, -19.5), Fg.kopfPos(bm).add(V(1.5, 0.4, 3)), Fg.kopfPos(bm).add(V(1.5, 0.6, 3)), 48); GOLD_L(); wisch(t, 4); });
// 5 Keiner wusste, woher das Licht kommt – bis ich in den Keller gegangen bin (Treppenhaus, Tür mit leuchtendem Schlüsselloch)
sh(E[5] + 0.3, (t, q) => { keller(0.9); KE.auf(0); KE.flurL.intensity = 8; stell(ichPyj, KEL(-11.5, stufeY(-11.5), -3.0), Math.PI / 2, { ges: "staunen" }); kamera.fahrt(q, KEL(-15.6, 9.0, -3.4), KEL(-14.6, 8.6, -3.3), KEL(-8, 2.4, -2.6), KEL(-8, 1.9, -2.6), 50); licht(0.4, "#ffd8a0", 0.3, "#8aa0ff"); wisch(t, 5); });
// 6 Aber von vorn
sh(E[6] + 0.1, (t, q) => { nacht("an"); hausLeuchtet(1); kamera.luft(q, V(HAUS.x, 8, HF - 30), 120, 100, 50, 44, 2.6, 2.4, 52); NACHT_L(); wisch(t, 6); });

// ===================== MONTAG, 21:59 =====================
// 7 Die ganze Stadt macht sich bereit
sh(E[7] + 0.1, (t, q) => { nacht("an"); hausLeuchtet(1); menge({ abst: 30, licht: 0.7 }); uhrzeit(B.T({ de: "Mo 21:59", en: "Mon 9:59 PM" }), "");
  kamera.fahrt(q, V(HAUS.x + 30, 5, HF - 70), V(HAUS.x + 26, 6, HF - 64), V(HAUS.x, 8, HF - 20), V(HAUS.x, 10, HF - 18), 54); NACHT_L(); wisch(t, 7); });
// 8 Kerzen ins Fenster, Handys laden (Menge mit Akkus, die laden)
sh(E[8] + 0.1, (t, q) => { nacht("an"); hausLeuchtet(1); menge({ abst: 22, licht: 0.8 }); Z_.mengeZahl = { akku: (i) => Math.min(100, 40 + ((i * 37) % 50) + (t - Z[8]) * 12), groesse: 0.8 };
  kamera.fahrt(q, DOOR(10, 6, -46), DOOR(8, 6.5, -44), DOOR(0, 5, -22), DOOR(0, 5.5, -22), 50); NACHT_L(); wisch(t, 8); });
// 9 Die Uhr schlägt zehn → Licht geht aus, Straße für Straße (Blick vom Platz Richtung Kraftwerk)
const T_AUS9 = wz("zehn", 9) + 0.4;
sh(E[9] + 0.1, (t, q) => { nacht("welle", T_AUS9); hausLeuchtet(0); uhrzeit(t < T_AUS9 ? B.T({ de: "Mo 21:59", en: "Mon 9:59 PM" }) : B.T({ de: "Mo 22:00", en: "Mon 10:00 PM" }), "");
  kamera.fahrt(q, V(10, 18, 40), V(10, 20, 30), V(0, 30, -300), V(0, 30, -300), 56); NACHT_L(); wisch(t, 9); });
// 10 Erst die Laternen, dann die Fenster, dann die Ampeln (Straßenecke, tief)
sh(E[10] + 0.1, (t, q) => { nacht("welle", T_AUS9); hausLeuchtet(0); kamera.fahrt(q, V(30, 3.2, 62), V(32, 3.6, 50), V(24, 6, -60), V(24, 8, -60), 50); NACHT_L(); wisch(t, 10); });
// 11 Nach zehn Sekunden ist alles schwarz – nur noch die Sterne
sh(E[11] + 0.3, (t, q) => { nacht(); hausLeuchtet(0); kamera.fahrt(q, V(-40, 60, -60), V(-40, 64, -64), V(-160, 50, -360), V(-160, 130, -360), 58); NACHT_L(); wisch(t, 11); });
// 12 Und unser Haus leuchtet wie ein Leuchtturm
sh(E[12] + 0.1, (t, q) => { nacht(); hausLeuchtet(ease((t - Z[12] - 0.2) / 0.6)); kamera.luft(q, V(HAUS.x, HAUS.h * 0.45, HAUS.z), 112, 92, 40, 30, Math.PI + 0.35, Math.PI + 0.12, 50); GOLD_L(); wisch(t, 12); });
// 13 Bei uns läuft der Fernseher, der Kühlschrank brummt, mein Handy hat volles Netz
sh(E[13] + 0.1, (t, q) => { stube(); tvBild.visible = true; sofaSitz(ich, -0.9, "froh", { armR: 1.2, armRz: -0.25 }); handyHand(ich, true, 0.05);
  seite((x, w, h) => { x.fillStyle = "#1a2a4a"; x.fillRect(0, 0, w, h); x.fillStyle = "#fff"; for (let i = 0; i < 4; i++) x.fillRect(40 + i * 40, 140 - i * 28, 28, 40 + i * 28); x.fillStyle = "#4ef07a"; x.fillRect(230, 60, 90, 120); x.fillStyle = "#fff"; x.font = "900 54px sans-serif"; x.textAlign = "center"; x.fillText("5G", w / 2, 300); x.fillText("100 %", w / 2, 380); }, "netz");
  kamera.fahrt(q, loc(ST, 3.6, 4.2, 4.2), loc(ST, 2.8, 4.0, 3.4), loc(ST, 2, 3.2, -1.2), loc(ST, 0, 3.0, -2.4), 50); RAUM_L(); wisch(t, 13); });
// 14 Papa findet das normal: „Wir haben eben Glück.“
sh(E[14] + 0.1, (t, q) => { stube(); tvBild.visible = true; sofaSitz(papa, 1.2, t > wz("glück", 14) - 0.8 ? "lachen" : "froh"); sofaSitz(ich, -1.1, "froh");
  nah(q, papa, 6.2, 1.0, 0.2, 46); RAUM_L(); wisch(t, 14); });
// 15 Denn Papa ist der Mann, der den Strom abstellt
sh(E[15] + 0.1, (t, q) => { stube(); tvBild.visible = true; sofaSitz(papa, 1.2, "ernst"); sofaSitz(ich, -1.1, "staunen", { kopfDreh: 0.5 }); kamera.vorFigur(q, papa, 5.4, 3.6, 0.6, -0.2, 42); RAUM_L(0.5); wisch(t, 15); });
// 16 Kraftwerk, riesiger roter Hebel
sh(E[16] + 0.1, (t, q) => { leit(); hebel(0); tafelZeichnen(1); uhrZeigen("21:59"); stell(papaH, LS.pos(0.4, 0, 0.9), Math.PI, { ges: "froh" });
  kamera.fahrt(q, LS.pos(6.5, 5.5, 6.5), LS.pos(5.2, 5.0, 5.0), LS.pos(0, 3.8, -1), LS.pos(0, 4.0, -1.5), 50); RAUM_L(0.8); wisch(t, 16); });
// 17 Jeden Abend um Punkt zehn zieht Papa daran (Hebel fällt, Tafel wird dunkel)
const T_HEB17 = wz("zieht", 17);
sh(E[17] + 0.1, (t, q) => { leit(); const a = easeIO((t - T_HEB17) / 0.5); hebel(a); tafelZeichnen(1 - easeIO((t - T_HEB17 - 0.3) / 0.8), 1); uhrZeigen(t < T_HEB17 ? "21:59" : "22:00", t >= T_HEB17);
  stell(papaH, LS.pos(0.4, 0, 0.9), Math.PI, { ges: a > 0.2 ? "ernst" : "froh", armR: 1.5 - 0.6 * a, armL: 1.5 - 0.6 * a, armRz: 0.25, armLz: -0.25, neig: 0.15 * a });
  kamera.fahrt(q, LS.pos(5.2, 4.6, -1.9), LS.pos(4.8, 4.5, -1.7), LS.pos(0.2, 4.4, 0), LS.pos(0.2, 4.3, -0.1), 50); RAUM_L(0.8); wisch(t, 17); });
// 18 Gesetz seit dreißig Jahren (Plakat im Leitstand)
sh(E[18] + 0.1, (t, q) => { leit(); hebel(1); tafelZeichnen(0, 1); uhrZeigen("22:00", true); stell(papaH, LS.pos(3.9, 0, -4.6), 0.3, { ges: "ernst" });
  kamera.fahrt(q, LS.pos(5.4, 5.0, -0.4), LS.pos(5.6, 5.0, -1.0), LS.pos(5.6, 4.2, -5.6), LS.pos(5.8, 4.3, -5.6), 50); RAUM_L(0.8); wisch(t, 18); });
// 19 Nur bei uns schläft keiner – vor allem nicht Opa (Opa im Sessel, hellwach)
const opaSessel = (ges = "froh", o = {}) => stell(opa, loc(ST, -5.0, 0.32, 0.5), Math.PI / 2, { sitz: 1, ges, armL: 0.4, armR: o.armR ?? 0.4, kopfDreh: o.kopfDreh ?? 0, kopfNeig: o.kopfNeig ?? 0 });
sh(E[19] + 0.1, (t, q) => { stube(); tvBild.visible = true; opaSessel("staunen"); nah(q, opa, 6.6, 0.6, 0.3, 48); RAUM_L(); wisch(t, 19); });
// 20 Um zwei Minuten vor zehn passiert etwas Seltsames (Wanduhr 21:58)
sh(E[20] + 0.1, (t, q) => { stube(); tvBild.visible = true; opaSessel("ernst", { kopfDreh: 0.5, kopfNeig: -0.2 }); wanduhrZ("21:58");
  kamera.fahrt(q, loc(ST, 2.5, 4.0, 3.8), loc(ST, 1.6, 4.4, 2.8), loc(ST, -3.2, 3.6, -1.4), loc(ST, -1.8, 5.0, -5.6), 46); RAUM_L(); wisch(t, 20); });
// 21 Opa nimmt seine Thermoskanne und geht in den Keller (Treppenhaus runter)
sh(E[21] + 0.1, (t, q) => { keller(0); KE.auf(0); KE.flurL.intensity = 8; KE.tl.intensity = 6; const w = easeIO((t - Z[21]) / (E[21] - Z[21]));
  const x = lerp(-16.5, -11.6, w);
  stell(opa, KEL(x, stufeY(x), -3.0), Math.PI / 2, { lauf: 0.5, phase: t * 4, ges: "ernst", armR: 0.6 });
  KE.kanne.visible = true; KE.kanne.position.copy(Fg.handPos(opa, true)).sub(KE.g.position).add(V(0, -0.3, 0));
  kamera.fahrt(q, KEL(-8.6, 1.6, -2.0), KEL(-8.7, 1.8, -2.1), KEL(-14.5, 8.4, -3.0), KEL(-11.0, 4.6, -3.0), 58); licht(0.5, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 21); });
// 22 Er schließt hinter sich ab – Surren von unten (Tür zu, Schlüsselloch leuchtet)
sh(E[22] + 0.3, (t, q) => { keller(1); KE.auf(0); KE.flurL.intensity = 10; KE.kanne.visible = false; kamera.fahrt(q, KEL(-13.8, 6.8, -3.0), KEL(-12.4, 5.6, -3.0), KEL(-8, 1.9, -3.0), KEL(-8, 1.8, -3.0), 46); licht(0.4, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 22); });
// 23 Opa: „Nie in den Keller nach zehn. Versprochen?“ (an der Tür, Zeigefinger)
sh(E[23] + 0.35, (t, q) => { keller(0.3); KE.auf(0.25); KE.flurL.intensity = 16; stell(opa, KEL(-9.0, stufeY(-9.0), -3.0), -Math.PI / 2 + 0.3, { ges: Fg.mund(t) === "reden" ? "reden" : "ernst", armR: 2.2, armRz: 0.25 });
  KE.kanne.visible = true; KE.kanne.position.copy(Fg.handPos(opa, false)).sub(KE.g.position).add(V(0, -0.3, 0)); kamera.fahrt(q, KEL(-12.0, 4.5, -3.4), KEL(-11.6, 4.4, -3.3), Fg.kopfPos(opa).add(V(0, -0.2, 0)), Fg.kopfPos(opa).add(V(0, -0.1, 0)), 46); licht(0.6, "#ffd8a0", 0.3, "#8aa0ff"); wisch(t, 23); });
// 24 Ich schleiche trotzdem die Treppe runter
sh(E[24] + 0.1, (t, q) => { keller(1); KE.auf(0); KE.flurL.intensity = 6; KE.kanne.visible = false; const w = easeIO((t - Z[24] - 1.2) / (E[24] - Z[24] - 1.2)); const x = lerp(-14.5, -10.0, w);
  stell(ichPyj, KEL(x, stufeY(x), -3.0), Math.PI / 2, { lauf: 0.35, phase: t * 3, ges: "angst", armL: 0.7, armR: 0.7, neig: 0.15 });
  kamera.fahrt(q, KEL(-9.0, 2.6, -2.2), KEL(-9.2, 3.0, -2.3), Fg.kopfPos(ichPyj), Fg.kopfPos(ichPyj), 50); licht(0.35, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 24); });
// 25 Durchs Schlüsselloch: warmes gelbes Licht, Geräusch wie ein Zug
sh(E[25] + 0.1, (t, q) => { keller(1); KE.auf(0); KE.flurL.intensity = 5; stell(ichPyj, KEL(-9.1, 0, -2.4), Math.PI / 2 + 0.25, { ges: "staunen", neig: 0.35, kopfNeig: 0.2 });
  ichPyj.visible = false; kamera.fahrt(q, KEL(-9.8, 2.4, -2.4), KEL(-9.2, 2.0, -2.3), KEL(-8.05, 1.75, -2.1), KEL(-8.05, 1.72, -2.1), 36); licht(0.3, "#ffd090", 0.3, "#8aa0ff"); wisch(t, 25); });
// 26 Jemand atmet schwer (mein Gesicht im Schlüsselloch-Licht)
sh(E[26] + 0.3, (t, q) => { keller(1); KE.auf(0); KE.flurL.intensity = 4; stell(ichPyj, KEL(-8.7, 0, -2.5), Math.PI / 2 + 0.25, { ges: "angst", neig: 0.35, kopfNeig: 0.2, atmen: 1 });
  funkenL.position.copy(KEL(-8.3, 1.8, -2.2)); funkenL.color.set("#ffb060"); funkenL.intensity = 6 + 2 * Math.sin(t * 3); nah(q, ichPyj, 3.6, -0.6, 0.2, 44); licht(0.25, "#ffc070", 0.2, "#8aa0ff"); wisch(t, 26); });
// 27 Ich renne ins Bett – Hausschuhe bleiben auf der Treppe
sh(E[27] + 0.1, (t, q) => { keller(1); KE.flurL.intensity = 6; const w = easeIO((t - Z[27]) / 1.6); const x = lerp(-10, -16, w);
  stell(ichPyj, KEL(x, stufeY(x), -3.0), -Math.PI / 2, { renn: 1, phase: t * 9, ges: "angst" });
  schuhe.visible = true; schuhe.position.copy(KEL(-10.0, 3 * 0.555 + 0.14, -3.2)); schuhe.rotation.y = 0.3; kamera.fahrt(q, KEL(-8.6, 3.6, -2.0), KEL(-8.8, 4.2, -2.2), KEL(-12, 3.6, -3.0), KEL(-14, 5.6, -3.0), 52); licht(0.35, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 27); });
// 28 Am Morgen stehen sie vor meiner Zimmertür, ordentlich nebeneinander
sh(E[28] + 0.1, (t, q) => { keller(0); KE.flurL.intensity = 22; KE.flurL.color.set("#ffe8c8"); schuhe.visible = true; schuhe.position.copy(KEL(-17.5, 5.14, -2.6)); schuhe.rotation.y = 0;
  kamera.fahrt(q, KEL(-14.6, 6.2, -3.6), KEL(-15.2, 6.0, -3.4), KEL(-17.5, 5.6, -2.4), KEL(-17.5, 6.4, -2.2), 44); licht(0.7, "#ffe8c8", 0.4, "#ffffff"); wisch(t, 28); });

// ===================== DIENSTAG, 22:01 =====================
const gastStube = (t, n = 14, o = {}) => { // n Leute in unserem Wohnzimmer (Sofa, Sessel, Teppich, stehend), festen Plätzen
  const P = [[mama, 3.2, 0, 1.6, -1.9, "froh"], [papa, 1.2, 0.2, -3.3, 0, "froh", 1], [ben, -0.9, 0.62, -3.3, 0, "froh", 1], [benMama, -2.6, 0.2, -3.3, 0.2, "lachen", 1], [benOma, -5.0, 0.32, 0.5, Math.PI / 2, "froh", 1],
    [yilmazF, 4.4, 0, -1.4, -1.2, "reden"], [yilmazM, 5.2, 0, 1.6, -1.6, "lachen"], [yilmazK, 1.4, 0, 3.4, Math.PI - 0.4, "froh"], [demo[0], -3.4, 0, 3.4, 2.6, "reden"], [demo[1], -1.4, 0, 4.4, 3.1, "froh"],
    [demo[2], 3.0, 0, 4.6, -2.6, "froh"], [demo[3], -5.4, 0, 3.6, 2.1, "lachen"], [ichPyj, 0.4, 0, 2.2, Math.PI, "froh"]];
  P.slice(0, Math.max(0, n - 1)).forEach(([f, x, y, z, ry, ges, sitz]) => stell(f, loc(ST, x, y, z), ry, { sitz: sitz ? 1 : 0, ges: o.ges?.(f) ?? (Fg.mund(t + x) === "reden" && ges === "reden" ? "reden" : ges), armR: f === ben ? 1.2 : 0, armRz: f === ben ? -0.25 : 0 })); };
// 29 Dienstag, eine Minute nach zehn: es klingelt
sh(E[29] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); uhrzeit(B.T({ de: "Di 22:01", en: "Tue 10:01 PM" }), ""); const w = easeIO((t - Z[29]) / 1.6);
  stell(ben, DOOR(lerp(-14, 2.2, w), 0, -2.4), w < 1 ? Math.PI / 2 : Math.PI * 0.95, w < 1 ? { renn: 1, phase: t * 9, ges: "schwitzen" } : { ges: "schwitzen", armR: t > Z[29] + 1.9 ? 1.9 : 0.4, armRz: -0.2 });
  kamera.fahrt(q, DOOR(-6, 4.5, -11), DOOR(-4, 4.2, -9), DOOR(0, 3.4, -1), DOOR(1.5, 3.4, -1), 50); NACHT_L(); wisch(t, 29); });
// 30 Ben im Schlafanzug, Handy auf einem Prozent
sh(E[30] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); stell(ben, DOOR(1.4, 0, -2.6), Math.PI, { ges: "schwitzen", armR: 1.3, armRz: -0.3 }); handyHand(ben, true, 0.1, 0.25); handyB.rotation.y = Math.PI;
  seite((x, w, h) => akkuSeite(x, w, h, 0.01), "akku1"); kamera.fahrt(q, DOOR(2.6, 4.4, -9.5), DOOR(2.0, 4.0, -7.6), Fg.kopfPos(ben).add(V(0, -0.8, 0)), Fg.kopfPos(ben).add(V(0, -0.6, 0)), 46); GOLD_L(); wisch(t, 30); });
// 31 Mitten in einer Fortnite-Runde, bettelt (ich öffne die Tür)
sh(E[31] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); stell(ben, DOOR(1.4, 0, -2.6), Math.PI * 0.92, { ges: "traurig", armL: 1.3, armR: 1.3, armLz: -0.45, armRz: 0.45, huepf: 0.1 * Math.abs(Math.sin(t * 6)) });
  stell(ichPyj, DOOR(-1.4, 0, -1.6), -0.3, { ges: "staunen" }); handyHand(ben, true, -0.1, 0.4); handyB.rotation.y = Math.PI * 0.92; seite((x, w, h) => LOGO.fortniteSpiel ? LOGO.fortniteSpiel(x, w, h, { zahl: 3 }) : LOGO.fortnite(x, w, h), "fn");
  kamera.fahrt(q, DOOR(-0.4, 4.0, -9.4), DOOR(0.2, 3.8, -8.2), DOOR(0, 3.6, -2), DOOR(0.4, 3.6, -2), 46); GOLD_L(); wisch(t, 31); });
// 32 Dann seine Mama, seine Oma, Familie Yilmaz (kommen durch die Tür ins Wohnzimmer)
sh(E[32] + 0.1, (t, q) => { stube(); tvBild.visible = true; const reihe = [benMama, benOma, yilmazF, yilmazM, yilmazK];
  reihe.forEach((f, k) => { const t0 = Z[32] + k * (E[32] - Z[32]) / 5.5, w = easeIO((t - t0) / 1.6); if (t < t0 - 0.05) { f.visible = false; return; } stell(f, loc(ST, lerp(6.2, 3.6 - k * 1.7, w), 0, lerp(5.4, 1.8 + (k % 2) * 1.6, w)), -Math.PI / 2 - 0.4, w < 1 ? { lauf: 0.7, phase: t * 6 + k, ges: "lachen" } : { ges: "lachen", armR: 0.8 }); });
  sofaSitz(ben, -0.9, "lachen", { armR: 1.2, armRz: -0.25 }); stell(ichPyj, loc(ST, -2.2, 0, 1.6), 0.6, { ges: "staunen" });
  kamera.fahrt(q, loc(ST, -5.2, 4.8, 4.6), loc(ST, -4.6, 4.6, 4.2), loc(ST, 2.4, 3.0, 0.6), loc(ST, 1.6, 3.0, 0.4), 54); RAUM_L(); wisch(t, 32); });
// 33 Um elf: vierzehn Leute in unserem Wohnzimmer
sh(E[33] + 0.1, (t, q) => { stube(); tvBild.visible = true; gastStube(t, 14); stell(ichPyj, loc(ST, 0.4, 0, 2.2), Math.PI, { ges: "staunen" }); wanduhrZ("23:00");
  Z_.zaehler = { wert: Math.round(B.zaehlen(t, Z[33], wz("vierzehn", 33) + 0.4, 2, 14)), farbe: "gelb", vorzeichen: false, einheit: B.T({ de: " Leute", en: " people" }) };
  kamera.fahrt(q, loc(ST, 6.2, 6.1, 5.4), loc(ST, 5.8, 5.9, 5.0), loc(ST, -1.5, 1.8, -1.5), loc(ST, -1.2, 1.8, -1.2), 64); RAUM_L(); wisch(t, 33); });
// 34 Frau Yilmaz hat ihre Waschmaschine mitgebracht – auf einer Sackkarre
sh(E[34] + 0.1, (t, q) => { stube(); gastStube(t, 6); mama.visible = false; wasch.visible = true; const w = easeIO((t - Z[34] - 0.3) / 1.8); wasch.position.copy(loc(ST, lerp(6.2, 4.4, w), 0, 4.2)); wasch.rotation.y = -Math.PI / 2;
  stell(yilmazF, loc(ST, lerp(7.9, 6.1, w), 0, 4.2), -Math.PI / 2, w < 1 ? { lauf: 0.6, phase: t * 5, ges: "lachen", armL: 1.3, armR: 1.3 } : { ges: "lachen", armL: 1.1, armR: 1.1 });
  kamera.fahrt(q, loc(ST, -2.6, 4.4, 1.0), loc(ST, -2.2, 4.2, 1.4), loc(ST, 4.8, 2.4, 4.2), loc(ST, 4.8, 2.6, 4.2), 50); RAUM_L(); wisch(t, 34); });
// 35 Herr Novak badet in unserer Badewanne (Badeente)
sh(E[35] + 0.1, (t, q) => { BAD.an(14); Al.raumlicht(null); stell(novak, BAD.pos(-0.6, -0.7, -3.3), 0, { sitz: 1, ges: Fg.mund(t) === "reden" ? "lachen" : "froh", armR: 1.4 + 0.3 * Math.sin(t * 2), armRz: -0.4, kopfNeig: -0.1 });
  BAD.ente.position.set(1.6 + 0.2 * Math.sin(t), 1.95, -1.8); kamera.fahrt(q, BAD.pos(2.8, 4.4, 2.8), BAD.pos(2.2, 4.0, 2.2), BAD.pos(0, 2.8, -2.4), BAD.pos(-0.3, 3.0, -2.6), 50); RAUM_L(0.7); wisch(t, 35); });
// 36 Mama kocht die ganze Nacht Tee (Küche, viele Tassen)
sh(E[36] + 0.1, (t, q) => { kueche(); KU.schale.visible = false; stell(mama, loc(KU, -0.6, 0, -2.4), 0.3, { ges: "froh", armR: 1.2, armRz: 0.1 }); kanne.visible = true; kanne.position.copy(Fg.handPos(mama, true)).add(V(0.2, 0.3, 0.3)); kanne.rotation.set(0, 0, -0.3 - 0.2 * Math.sin(t * 2));
  kamera.fahrt(q, loc(KU, 2.0, 4.2, 3.4), loc(KU, 1.6, 4.0, 3.0), Fg.kopfPos(mama).add(V(0, -1.0, 0)), Fg.kopfPos(mama).add(V(0, -0.8, 0)), 50); RAUM_L(); wisch(t, 36); });
// 37 Mama (Kore): „Wer möchte noch Tee? Wir haben ja Strom!“
sh(E[37] + 0.35, (t, q) => { stube(); tvBild.visible = true; gastStube(t, 13); stell(mama, loc(ST, 1.8, 0, 2.6), Math.PI - 0.3, { ges: Fg.mund(t) === "reden" ? "lachen" : "reden", armR: 1.5, armRz: 0.1, armL: 2.2 + 0.2 * Math.sin(t * 4), armLz: -0.3 });
  kanne.visible = true; kanne.position.copy(Fg.handPos(mama, true)).add(V(0, 0.3, 0.3)); tassen.visible = true; ichPyj.visible = false; yilmazK.visible = false; kamera.fahrt(q, loc(ST, 2.2, 4.6, -0.6), loc(ST, 2.3, 4.4, -0.2), Fg.kopfPos(mama).add(V(0, -0.4, 0)), Fg.kopfPos(mama).add(V(0, -0.3, 0)), 50); RAUM_L(); wisch(t, 37); });
// 38 Am nächsten Morgen kannte die ganze Straße unser Geheimnis (Tag, Nachbarn zeigen auf unser Haus)
sh(E[38] + 0.1, (t, q) => { tagHell(); hausLeuchtet(0); demo.forEach((f, k) => stell(f, DOOR(-8 + k * 4, 0, -20 - (k % 2) * 3), Math.PI * 0.05 * (k - 1.5), { ges: k % 2 ? "staunen" : "reden", armR: k % 2 ? 2.1 : 0, armRz: 0.1 }));
  stell(benOma, DOOR(9, 0, -18), -0.4, { ges: "reden", armL: 1.6 }); kamera.fahrt(q, DOOR(2, 3.6, -36), DOOR(1, 4.2, -33), DOOR(0, 10, 0), DOOR(0, 16, 0), 56); TAG_L(); wisch(t, 38); });

// ===================== MITTWOCH, 22:00 =====================
// 39 Um zehn standen dreihundert Menschen vor unserem Haus
sh(E[39] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); uhrzeit(B.T({ de: "Mi 22:00", en: "Wed 10:00 PM" }), ""); masse(t, { anteil: 0.12 }); menge({ abst: 18, licht: 0.9 });
  Z_.zaehler = { wert: Math.round(B.zaehlen(t, Z[39] + 0.5, wz("dreihundert", 39) + 0.6, 14, 300)), farbe: "gelb", vorzeichen: false, einheit: B.T({ de: " Leute", en: " people" }) };
  kamera.luft(q, DOOR(0, 4, -16), 46, 40, 22, 18, Math.PI + 0.5, Math.PI + 0.25, 54); GOLD_L(); wisch(t, 39); });
// 40 Handys, Laptops, E-Scooter und ein Kühlschrank auf Rollen
sh(E[40] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); menge({ abst: 22, licht: 0.9 }); stell(demo[0], DOOR(-4, 0, -6), 0.2, { ges: "froh", armL: 1.2, armR: 1.2 }); laptop.visible = true; laptop.position.copy(Fg.handPos(demo[0], true)).add(V(-0.8, 0.1, 0.5)); laptop.rotation.y = 0.2;
  const w = easeIO((t - wz("kühlschrank", 40) + 1.0) / 1.6); stell(yilmazM, DOOR(lerp(10, 4.5, w), 0, -7.0), -Math.PI / 2, w < 1 ? { lauf: 0.6, phase: t * 5, ges: "lachen", armL: 1.3, armR: 1.3 } : { ges: "lachen", armL: 1.2, armR: 1.2 });
  kuehlR.visible = true; kuehlR.position.copy(DOOR(lerp(10, 4.5, w) - 2.6, 0, -7.0)); kuehlR.rotation.y = -Math.PI / 2;
  stell(benJ, DOOR(0.5, 0, -9.5), 0, { ges: "lachen", armR: 1.2, armRz: -0.2 }); handyHand(benJ, true);
  kamera.fahrt(q, DOOR(0, 7, -26), DOOR(0.4, 6.5, -23), DOOR(1, 2.5, -7), DOOR(1.5, 2.5, -7), 54); GOLD_L(); wisch(t, 40); });
// 41 Papa hat zweihundert Mehrfachstecker gekauft und aus allen Fenstern gehängt
sh(E[41] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); KABEL.visible = true; steckdosen.visible = true; steckdosen.position.copy(DOOR(-2, 0, -12));
  stell(papa, DOOR(-2.5, 0, -10), Math.PI, { ges: "lachen", armR: 1.5, armRz: -0.2, armL: 1.5, neig: 0.3 }); menge({ abst: 26, licht: 0.8 });
  Z_.zaehler = { wert: Math.round(B.zaehlen(t, Z[41] + 0.4, wz("mehrfachstecker", 41) + 0.4, 0, 200)), farbe: "gelb", vorzeichen: false, einheit: " 🔌" };
  kamera.fahrt(q, DOOR(-8, 3.2, -22), DOOR(-6, 6, -24), DOOR(-1, 8, 0), DOOR(-1, 26, 0), 56); GOLD_L(); wisch(t, 41); });
// 42 Unser Haus sah aus wie ein Weihnachtsbaum, nur mit Kabeln
sh(E[42] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); KABEL.visible = true; masse(t, { anteil: 0.12 }); kamera.fahrt(q, DOOR(-22, 18, -58), DOOR(-16, 22, -52), DOOR(0, HAUS.h * 0.45, 0), DOOR(0, HAUS.h * 0.5, 0), 56); GOLD_L(); wisch(t, 42); });
// 43 Kino auf dem Platz, mit Popcorn, mit unserem Strom (Minecraft auf der Leinwand)
sh(E[43] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); kino.visible = kinoGestell.visible = true; kino.position.set(HAUS.x - 26, 9.5, HF - 46); kino.rotation.y = 0.5; kinoGestell.position.set(HAUS.x - 26, 0, HF - 46.1); kinoGestell.rotation.y = 0.5;
  menge({ x: -20, abst: 32, licht: 0.9 }); Z_.menge.dx = HAUS.x - 18; Z_.menge.dz = HF - 30; kamera.fahrt(q, V(HAUS.x - 6, 6, HF - 14), V(HAUS.x - 8, 6.5, HF - 16), V(HAUS.x - 26, 8, HF - 46), V(HAUS.x - 26, 9, HF - 46), 56); NACHT_L(); wisch(t, 43); });
// 44 Um Mitternacht hat die halbe Stadt vor unserer Tür getanzt
sh(E[44] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); uhrzeit("00:00", "12:00 AM"); masse(t, { anteil: 0.5, huepf: 0.5, arme: i => (i + Math.floor(t * 2)) % 3 === 0 }); menge({ abst: 14, licht: 1, arme: i => (i + Math.floor(t * 3)) % 2 === 0, huepf: i => 0.4 * Math.max(0, Math.sin(t * 6 + i)) });
  Rq.konfettiSetzen(t, true); Rq.konfettiW.position.copy(DOOR(0, 0, -14)); kamera.luft(q, DOOR(0, 4, -18), 34, 30, 16, 20, Math.PI + 0.6, Math.PI + 0.9, 58); GOLD_L(); wisch(t, 44); });
// 45 Ich war der beliebteste Junge der Stadt
sh(E[45] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); stell(ich, DOOR(0, 0, -10), Math.PI, { ges: "lachen", armL: 2.6, armR: 2.6, armLz: -0.3, armRz: 0.3, huepf: 0.2 * Math.abs(Math.sin(t * 5)) });
  [benJ, yilmazK, demo[2]].forEach((f, k) => stell(f, DOOR([-3, 3, -2][k], 0, [-12.5, -12, -7.6][k]), [Math.PI * 0.8, -Math.PI * 0.8 + Math.PI * 2, Math.PI * 0.6][k], { ges: "lachen", armR: 2.4, armRz: 0.2 }));
  menge({ abst: 16, licht: 1, arme: () => 1, huepf: i => 0.3 * Math.max(0, Math.sin(t * 6 + i)) }); Rq.konfettiSetzen(t, true); Rq.konfettiW.position.copy(DOOR(0, 0, -10));
  kamera.fahrt(q, DOOR(0, 5.6, -20), DOOR(0, 4.6, -17), Fg.kopfPos(ich), Fg.kopfPos(ich).add(V(0, 0.4, 0)), 50); GOLD_L(); wisch(t, 45); });
// 46 Aber Opa war im Keller – wie jede Nacht (Tür, Schlüsselloch)
sh(E[46] + 0.1, (t, q) => { keller(1); KE.auf(0); KE.flurL.intensity = 6; kamera.fahrt(q, KEL(-12.6, 5.6, -2.0), KEL(-11.4, 4.6, -2.2), KEL(-8, 1.8, -3.0), KEL(-8, 1.8, -3.0), 46); licht(0.35, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 46); });
// 47 Um sechs Uhr morgens kommt er hoch, so müde wie noch nie (Tür auf, Opa kommt heraus)
sh(E[47] + 0.1, (t, q) => { keller(0.6); tuerOffen(1); KE.flurL.color.set("#ffe8c8"); KE.flurL.intensity = 20; const w = easeIO((t - Z[47]) / (E[47] - Z[47])); const x = lerp(-6.5, -10.5, w);
  stell(opa, KEL(x, stufeY(x), -3.0), -Math.PI / 2, { lauf: 0.35, phase: t * 3, ges: "muede", neig: 0.2, kopfNeig: 0.25 }); uhrzeit("6:00", "6:00 AM");
  kamera.fahrt(q, KEL(-14.6, 6.4, -3.6), KEL(-14.2, 6.2, -3.5), Fg.kopfPos(opa), Fg.kopfPos(opa), 50); licht(0.6, "#ffe8c8", 0.4, "#ffffff"); wisch(t, 47); });
// 48 Seine Hände haben gezittert. Seine Beine auch.
sh(E[48] + 0.1, (t, q) => { kueche(); stell(opa, loc(KU, -1.0, 0, 1.6), 0.3, { ges: "muede", armL: 0.9 + 0.08 * Math.sin(t * 31), armR: 0.9 + 0.08 * Math.sin(t * 29 + 1), armLz: 0.2, armRz: -0.2, kopfNeig: 0.2, neig: 0.12 });
  opa.position.x += 0.03 * Math.sin(t * 27); kamera.fahrt(q, loc(KU, 1.6, 3.0, 5.6), loc(KU, 1.2, 2.8, 4.8), loc(KU, -1.0, 2.6, 1.6), loc(KU, -1.0, 2.8, 1.6), 50); RAUM_L(); wisch(t, 48); });
// 49 Ich frage ihn, was er da unten macht – er lächelt nur
sh(E[49] + 0.1, (t, q) => { kueche(); KU.schale.visible = false; stell(opa, loc(KU, -1.0, 0, 1.6), 0.3, { ges: t > wz("gelächelt", 49) - 0.6 ? "froh" : "muede", kopfNeig: 0.1 }); stell(ichPyj, loc(KU, 2.2, 0, 1.2), -Math.PI / 2 - 0.3, { ges: Fg.mund(t), armL: 0.8, armLz: 0.3 });
  kamera.fahrt(q, loc(KU, 0.4, 3.8, 4.4), loc(KU, 0.2, 3.7, 4.2), loc(KU, 0.4, 3.0, 1.4), loc(KU, 0.2, 3.1, 1.4), 64); RAUM_L(); wisch(t, 49); });
// 50 Opa (Gacrux): „Ich passe auf, dass es bei dir nie dunkel wird.“
sh(E[50] + 0.35, (t, q) => { kueche(); KU.schale.visible = false; stell(opa, loc(KU, -1.0, 0, 1.6), 0.3, { ges: Fg.mund(t) === "reden" ? "reden" : "froh", kopfNeig: 0.15, armR: 0.7, armRz: -0.2 }); stell(ichPyj, loc(KU, 2.2, 0, 1.2), -Math.PI / 2 - 0.3, { ges: "staunen" });
  kamera.fahrt(q, loc(KU, -2.6, 3.9, 4.3), loc(KU, -2.4, 3.8, 4.0), Fg.kopfPos(opa).add(V(0, -0.2, 0)), Fg.kopfPos(opa).add(V(0, -0.15, 0)), 44); RAUM_L(); wisch(t, 50); });

// ===================== DONNERSTAG, 22:00 =====================
// 51 Ein Satellit hat ein Foto von unserem Land gemacht (Foto erscheint, Blitz)
sh(E[51] + 0.1, (t, q) => { satZeichnen(1, 0); uhrzeit(B.T({ de: "Do 22:04", en: "Thu 10:04 PM" }), ""); satBlick(q, 0); Wt.grade.uniforms.uFlash.value = Math.max(0, 1 - Math.abs(t - wz("foto", 51)) / 0.25) * 0.6; wisch(t, 51); });
// 52 Alles schwarz, und genau in der Mitte ein heller Punkt
sh(E[52] + 0.1, (t, q) => { satZeichnen(1, 0); kamera.fahrt(q, V(3000, 60, 3012), V(3000 - 0.1, 60 - 0.06, 3003.2), V(3000, 60, 3000), V(3000 - 0.16, 60 + 0.03, 3000), 40); wisch(t, 52); });
// 53 Das waren wir (Flug vom Punkt auf unser goldenes Haus)
sh(E[53] + 0.4, (t, q) => { nacht(); hausLeuchtet(1); kamera.fahrt(q, DOOR(0, 260, -60), DOOR(0, 110, -70), DOOR(0, 0, 10), DOOR(0, 10, 0), 50); GOLD_L(); wisch(t, 53); });
// 54 Nach einer Stunde achtzig Millionen Aufrufe (Bens Handy)
sh(E[54] + 0.1, (t, q) => { stube(); sofaSitz(ben, -0.9, "staunen", { armR: 1.3, armRz: -0.3 }); sofaSitz(ich, 0.6, "staunen", { kopfDreh: -0.5 }); handyHand(ben, true, 0.1, 0.2);
  seite((x, w, h) => { x.fillStyle = "#02040a"; x.fillRect(0, 0, w, h); const gr = x.createRadialGradient(w / 2, h * 0.38, 0, w / 2, h * 0.38, 60); gr.addColorStop(0, "#ffe6a0"); gr.addColorStop(1, "rgba(255,160,40,0)"); x.fillStyle = gr; x.fillRect(0, 0, w, h);
    x.fillStyle = "#fff"; x.font = "900 46px sans-serif"; x.textAlign = "center"; x.fillText(EN_ ? "❤ 12M" : "❤ 12 Mio", w / 2, h * 0.78); x.fillText(EN_ ? "👁 80M" : "👁 80 Mio", w / 2, h * 0.88); }, "viral");
  Z_.zaehler = { wert: Math.round(B.zaehlen(t, Z[54] + 0.3, wz("aufrufe", 54), 0, 80000000)), farbe: "gelb", vorzeichen: false, einheit: B.T({ de: " Aufrufe", en: " views" }) };
  nah(q, ben, 4.6, 0.6, 0.0, 46); RAUM_L(); wisch(t, 54); });
// 55 Reporter aus Amerika, Japan, Brasilien vor unserer Tür, Hubschrauber
sh(E[55] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); tvWagen.forEach((w, k) => { w.visible = true; w.position.copy(DOOR(-16 + k * 15, 0, -26 - (k % 2) * 3)); w.rotation.y = Math.PI / 2 + (k - 1) * 0.3; });
  [rep1, rep2, rep3].forEach((f, k) => { stell(f, DOOR(-6 + k * 6, 0, -9 - (k % 2)), Math.PI + (k - 1) * 0.3, { ges: Fg.mund(t + k), armR: 1.3, armRz: -0.2 }); mikros[k].visible = true; mikros[k].position.copy(Fg.handPos(f, true)).add(V(0, 0.4, 0)); });
  stell(kam, DOOR(4, 0, -16), Math.PI, { ges: "ernst", armL: 1.4, armR: 1.4 }); tvKamera.visible = true; tvKamera.position.copy(Fg.kopfPos(kam)).add(V(-1.2, -0.4, 0.4)); tvKamera.rotation.y = Math.PI; heliSetzen(t, true);
  menge({ abst: 30, licht: 0.8 }); kamera.fahrt(q, DOOR(-12, 5, -30), DOOR(-9, 6, -27), DOOR(0, 4, -8), DOOR(0, 12, -6), 56); GOLD_L(); wisch(t, 55); });
// 56 Sogar die NASA hat angerufen
sh(E[56] + 0.1, (t, q) => { stube(); stell(papa, loc(ST, 1.0, 0, 1.8), Math.PI + 0.4, { ges: "staunen", armR: 1.5, armRz: -0.3 }); handyHand(papa, true, 0.1, 0.3); handyB.rotation.y = Math.PI + 0.4; seite(nasa, "nasa");
  kamera.fahrt(q, loc(ST, -0.6, 4.6, -2.2), loc(ST, -0.2, 4.4, -1.6), Fg.handPos(papa, true).add(V(0, 0.6, 0)), Fg.kopfPos(papa).add(V(0, -0.6, 0)), 44); RAUM_L(); wisch(t, 56); });
// 57 Papa: „Nein. Wir haben eben Glück.“
sh(E[57] + 0.1, (t, q) => { stube(); stell(papa, loc(ST, 1.0, 0, 1.8), Math.PI + 0.4, { ges: t > wz("glück", 57) - 0.6 ? "lachen" : "froh", armR: 1.5, armRz: -0.3 }); handyHand(papa, true, 0.1, 0.3); handyB.rotation.y = Math.PI + 0.4; seite(nasa, "nasa");
  nah(q, papa, 5.2, 0.6, 0.2, 44); RAUM_L(); wisch(t, 57); });
// 58 Ein langes schwarzes Auto fährt vor
sh(E[58] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); heliSetzen(t, true); limo.visible = true; const w = easeIO((t - Z[58]) / (E[58] - Z[58])); limo.position.copy(DOOR(lerp(-60, -6, w), 0, -16)); limo.rotation.y = Math.PI / 2;
  menge({ abst: 30, licht: 0.8, ohne: (x, z) => Math.abs(z - (HF - 16)) < 5 }); kamera.fahrt(q, DOOR(10, 3.0, -26), DOOR(8, 3.2, -24), limo.position.clone().add(V(0, 2, 0)), limo.position.clone().add(V(0, 2, 0)), 50); GOLD_L(); wisch(t, 58); });
// 59 Der Bürgermeister – mit Zylinder und goldener Kette
sh(E[59] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); limo.visible = true; limo.position.copy(DOOR(-6, 0, -16)); limo.rotation.y = Math.PI / 2; const w = easeIO((t - Z[59]) / 1.4);
  stell(bm, DOOR(-4, 0, lerp(-13.4, -11, w)), 0.3, w < 1 ? { lauf: 0.5, phase: t * 4, ges: "ernst" } : { ges: "ernst", armL: 0.3 }); kamera.fahrt(q, DOOR(-1.5, 2.6, -3.5), DOOR(-1.8, 2.8, -4.6), Fg.kopfPos(bm).add(V(0, -0.8, 0)), Fg.kopfPos(bm).add(V(0, -0.3, 0)), 48); GOLD_L(); wisch(t, 59); });
// 60 „Gesetz ist Gesetz. Um zehn Uhr schläft die Stadt. Alle.“
const familieTuer = (gP = "ernst", gM = "ernst", gI = "staunen") => { stell(papa, DOOR(1.6, 0, -3.0), Math.PI + 0.2, { ges: gP }); stell(mama, DOOR(3.8, 0, -2.6), Math.PI + 0.3, { ges: gM }); stell(ich, DOOR(-0.4, 0, -2.6), Math.PI - 0.1, { ges: gI }); };
sh(E[60] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); limo.visible = true; limo.position.copy(DOOR(-6, 0, -16)); limo.rotation.y = Math.PI / 2; familieTuer();
  stell(bm, DOOR(-4, 0, -11), 0.3, { ges: Fg.mund(t) === "reden" ? "schreien" : "ernst", armR: 2.3, armRz: 0.15 }); [rep1, rep2].forEach((f, k) => { stell(f, DOOR(-8 + k * 8.5, 0, -12 + k), k ? -0.8 : 0.9, { ges: "staunen", armR: 1.3 }); mikros[k].visible = true; mikros[k].position.copy(Fg.handPos(f, true)).add(V(0, 0.4, 0)); });
  heliSetzen(t, true); kamera.fahrt(q, DOOR(-2.6, 4.4, -4.2), DOOR(-2.3, 4.2, -4.8), Fg.kopfPos(bm).add(V(0, -0.4, 0)), Fg.kopfPos(bm).add(V(0, -0.3, 0)), 48); GOLD_L(); wisch(t, 60); });
// 61 Dann dreht er sich zu meinem Papa
sh(E[61] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); familieTuer("staunen"); const d = easeIO((t - Z[61]) / 0.8); stell(bm, DOOR(-4, 0, -11), lerp(0.3, 0.75, d), { ges: "ernst", armR: 0.3 });
  kamera.fahrt(q, DOOR(-9, 3.8, -6.5), DOOR(-8.4, 3.8, -6.0), DOOR(-2.4, 3.8, -8), DOOR(-2.0, 3.8, -7.6), 54); GOLD_L(); wisch(t, 61); });
// 62 „Morgen um zehn ziehen Sie den Hebel – und kappen die Leitung zu Ihrem eigenen Haus.“
sh(E[62] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); familieTuer("staunen", "angst", "angst"); stell(bm, DOOR(-2, 0, -7.6), 0.7, { ges: Fg.mund(t) === "reden" ? "schreien" : "ernst", armR: 1.5, armRz: -0.1 });
  kamera.fahrt(q, DOOR(4.8, 4.6, -6.4), DOOR(4.4, 4.5, -6.6), Fg.kopfPos(bm).add(V(0, -0.3, 0)), Fg.kopfPos(bm).add(V(0, -0.3, 0)), 48); GOLD_L(); wisch(t, 62); });
// 63 Sonst verlieren Sie Ihre Arbeit – und Ihre Wohnung gleich mit
sh(E[63] + 0.3, (t, q) => { nacht(); hausLeuchtet(1); familieTuer("angst", "traurig", "angst"); stell(bm, DOOR(-2, 0, -7.6), 0.7, { ges: "ernst", armR: 1.5, armRz: -0.1 }); kamera.fahrt(q, DOOR(1.2, 4.4, -9.4), DOOR(1.3, 4.3, -8.6), Fg.kopfPos(papa).add(V(0, -0.3, 0)), Fg.kopfPos(papa).add(V(0, -0.3, 0)), 44); GOLD_L(); wisch(t, 63); });
// 64 Papa guckt nur auf seine Schuhe
sh(E[64] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); familieTuer("traurig", "traurig", "traurig"); Fg.pose(papa, { ges: "traurig", kopfNeig: 0.55 }); kamera.fahrt(q, DOOR(0.4, 1.4, -8.6), DOOR(0.8, 1.6, -8.0), DOOR(1.6, 3.6, -3.0), DOOR(1.6, 4.4, -3.0), 48); GOLD_L(); wisch(t, 64); });
// 65 Spät in der Nacht höre ich ihn in der Küche (ich lausche an der Tür)
const kuechenNacht = () => { STROM_AN(); Al.raumlicht(KU, 6, "#ffc890"); };
const papaMamaTisch = (gp, gm) => { stell(papa, loc(KU, 0.9, -0.05, -1.4), -0.3, { sitz: 1, ges: gp, armR: 1.2, armL: 1.1, kopfNeig: 0.25 }); stell(mama, loc(KU, -1.6, -0.05, -1.2), 0.5, { sitz: 1, ges: gm, armR: 1.3, armRz: 0.3, armL: 1.0 }); };
sh(E[65] + 0.1, (t, q) => { kuechenNacht(); KU.schale.visible = false; papaMamaTisch("traurig", "traurig"); stell(ichPyj, loc(KU, 4.4, 0, 3.6), -Math.PI * 0.75, { ges: "traurig", neig: 0.1 }); wanduhrZ("01:00");
  kamera.fahrt(q, loc(KU, 5.0, 4.4, 5.0), loc(KU, 4.6, 4.2, 4.6), loc(KU, -0.4, 2.8, -1.2), loc(KU, -0.4, 2.9, -1.2), 54); RAUM_L(0.4); wisch(t, 65); });
// 66 Papa (Orus): „Ich muss es tun. Sonst stehen wir auf der Straße.“
sh(E[66] + 0.35, (t, q) => { kuechenNacht(); KU.schale.visible = false; papaMamaTisch(Fg.mund(t) === "reden" ? "reden" : "traurig", "traurig"); nah(q, papa, 5.2, -0.8, -0.4, 44); RAUM_L(0.4); wisch(t, 66); });
// 67 Mama (Kore): „Dann sitzen wir eben im Dunkeln. Wie alle anderen.“
sh(E[67] + 0.35, (t, q) => { kuechenNacht(); papaMamaTisch("traurig", Fg.mund(t) === "reden" ? "reden" : "froh"); Fg.pose(mama, { sitz: 1, ges: Fg.mund(t) === "reden" ? "reden" : "froh", armR: 1.5, armRz: 0.6, armL: 1.0 }); KU.schale.visible = false; kamera.fahrt(q, loc(KU, 0.6, 3.4, 2.6), loc(KU, 0.4, 3.3, 2.2), Fg.kopfPos(mama).add(V(0, -0.2, 0)), Fg.kopfPos(mama).add(V(0, -0.2, 0)), 46); RAUM_L(0.4); wisch(t, 67); });

// ===================== FREITAG, 21:00 =====================
// 68 Freitag. Unser letzter Abend mit Licht.
sh(E[68] + 0.1, (t, q) => { nacht("an"); hausLeuchtet(1); KABEL.visible = true; uhrzeit(B.T({ de: "Fr 21:00", en: "Fri 9:00 PM" }), ""); kamera.fahrt(q, DOOR(-10, 30, -90), DOOR(-6, 26, -80), DOOR(0, 26, 0), DOOR(0, 24, 0), 52); GOLD_L(); wisch(t, 68); });
// 69 Zwanzigtausend Menschen, der ganze Platz voll
sh(E[69] + 0.1, (t, q) => { nacht("an"); hausLeuchtet(1); masse(t, { anteil: 1 }); menge({ abst: 12, licht: 1 });
  Z_.zaehler = { wert: Math.round(B.zaehlen(t, Z[69] + 0.3, wz("zwanzigtausend", 69) + 0.6, 300, 20000)), farbe: "gelb", vorzeichen: false, einheit: B.T({ de: " Menschen", en: " people" }) };
  kamera.luft(q, V(HAUS.x, 0, HF - 40), 90, 80, 70, 56, Math.PI - 0.15, Math.PI + 0.2, 56); GOLD_L(); wisch(t, 69); });
// 70 Schilder: „Lasst das Licht an!“
sh(E[70] + 0.1, (t, q) => { nacht("an"); hausLeuchtet(1); masse(t, { anteil: 1, ohne: nichtNah(DOOR(0, 0, -22), 14) }); menge({ abst: 30, licht: 1 });
  demo.forEach((f, k) => { stell(f, DOOR(-6 + k * 4, 0, -18 - (k % 2) * 2.2), (k - 1.5) * 0.1, { ges: "schreien", armR: 2.7, armRz: 0.05 }); schildHoch(k, f, t); });
  kamera.fahrt(q, DOOR(-2, 6.4, -6), DOOR(1, 6.2, -7), DOOR(0, 6, -20), DOOR(0, 6.5, -20), 54); GOLD_L(); wisch(t, 70); });
const kwWagen = O.werkstattwagen({ farbe: "#f07a1a", text: B.T({ de: "KRAFTWERK", en: "POWER PLANT" }) }); Wt.scene.add(kwWagen); kwWagen.visible = false;
// 71 Papa setzt den Helm auf und fährt ins Kraftwerk (geht zum orangen Wagen)
sh(E[71] + 0.1, (t, q) => { nacht("an"); hausLeuchtet(1); kwWagen.visible = true; kwWagen.position.copy(DOOR(14, 0, -6)); kwWagen.rotation.y = Math.PI / 2;
  const w = easeIO((t - Z[71] - 1.0) / 2.6); stell(papaH, DOOR(lerp(2, 8.5, w), 0, -4.4), w > 0 && w < 1 ? Math.PI / 2 : Math.PI * 0.7, w > 0 && w < 1 ? { lauf: 0.6, phase: t * 5, ges: "traurig" } : { ges: "traurig", kopfNeig: 0.3 });
  stell(ich, DOOR(-1, 0, -3.6), Math.PI * 0.6, { ges: "traurig" }); kamera.fahrt(q, DOOR(-3, 4.0, -18), DOOR(-1, 4.0, -16), DOOR(6, 3.4, -4), DOOR(9, 3.4, -5), 50); GOLD_L(); wisch(t, 71); });
// 72 Opa im Sessel, so müde, dass er kaum aufstehen kann
sh(E[72] + 0.1, (t, q) => { stube(8); opaSessel("muede", { kopfNeig: 0.35 }); wanduhrZ("21:56"); kamera.fahrt(q, loc(ST, -1.2, 3.2, 3.8), loc(ST, -1.8, 3.0, 3.0), Fg.kopfPos(opa).add(V(0, -0.6, 0)), Fg.kopfPos(opa).add(V(0, -0.5, 0)), 46); RAUM_L(0.4); wisch(t, 72); });
// 73 Um zwei vor zehn versucht er es trotzdem – zur Kellertür (Flur, oben an der Treppe)
sh(E[73] + 0.1, (t, q) => { keller(0); KE.auf(0); KE.flurL.intensity = 14; uhrzeit("21:58", "9:58 PM"); const w = easeIO((t - Z[73] - 0.6) / (E[73] - Z[73] - 0.6)); const x = lerp(-19.5, -15.4, w);
  stell(opa, KEL(x, stufeY(x), -3.0), Math.PI / 2, { lauf: 0.35, phase: t * 2.5, ges: "muede", neig: 0.2 }); stell(ichPyj, KEL(-19.2, 5, -2.4), Math.PI / 2 + 0.3, { ges: "traurig" });
  kamera.fahrt(q, KEL(-11.4, 10.4, -2.6), KEL(-11.8, 10.2, -2.7), Fg.kopfPos(opa).add(V(0, -0.8, 0)), Fg.kopfPos(opa).add(V(0, -0.8, 0)), 56); licht(0.5, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 73); });
// 74 Auf der Treppe bleibt er stehen – seine Beine wollen nicht mehr
sh(E[74] + 0.1, (t, q) => { keller(0); KE.auf(0); KE.flurL.intensity = 10; KE.tl.intensity = 10; const k = easeIO((t - wz("stehen", 74)) / 1.0); stell(opa, KEL(-11.0, stufeY(-11.0), -3.0), Math.PI / 2, { ges: k > 0.3 ? "schwitzen" : "muede", neig: 0.2 + 0.25 * k, kopfNeig: 0.3, armL: 0.6 * k, armLz: 0.5 * k });
  kamera.fahrt(q, KEL(-8.7, 2.2, -2.0), KEL(-8.8, 2.4, -2.2), Fg.kopfPos(opa).add(V(0, -1.2, 0)), Fg.kopfPos(opa).add(V(0, -1.0, 0)), 52); licht(0.5, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 74); });
// 75 Er setzt sich auf eine Stufe und drückt mir seinen Schlüssel in die Hand
sh(E[75] + 0.1, (t, q) => { keller(0); KE.auf(0); KE.flurL.intensity = 10; KE.tl.intensity = 10; opaTreppe("muede", { armR: 1.1 }); stell(ichPyj, KEL(-8.7, 0, -3.8), -Math.PI / 2 + 0.2, { ges: "staunen", armL: 1.1, armLz: -0.2 });
  schluessel.visible = true; schluessel.position.copy(Fg.handPos(opa, true).lerp(Fg.handPos(ichPyj, false), easeIO((t - wz("schlüssel", 75)) / 0.8))).add(V(0, 0.2, 0));
  kamera.fahrt(q, KEL(-14.2, 7.8, -2.6), KEL(-13.8, 7.6, -2.6), KEL(-9.2, 2.6, -3.4), KEL(-9.2, 2.8, -3.4), 48); licht(0.5, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 75); });
// 76 Opa (Gacrux): „Du musst treten. Ganz schnell. Bevor der Hebel fällt.“
sh(E[76] + 0.35, (t, q) => { keller(0); KE.auf(0); KE.flurL.intensity = 10; KE.tl.intensity = 10; opaTreppe(Fg.mund(t) === "reden" ? "reden" : "ernst", { armR: 1.6, kopfNeig: 0 }); kamera.fahrt(q, KEL(-8.6, 4.6, -2.2), KEL(-8.7, 4.5, -2.3), Fg.kopfPos(opa).add(V(0, -0.2, 0)), Fg.kopfPos(opa).add(V(0, -0.15, 0)), 44); licht(0.55, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 76); });
// 77 Treten? Ich schließe auf – und sehe es (Tür geht auf, Licht von innen)
sh(E[77] + 0.4, (t, q) => { keller(0); const a = easeIO((t - wz("aufgeschlossen", 77)) / 1.2); tuerOffen(a); KE.an(a * 4); opaTreppe("muede"); stell(ichPyj, KEL(-8.7, 0, -3.0), Math.PI / 2, { ges: a > 0.5 ? "staunen" : "ernst", armR: 1.2 * (1 - a), armRz: 0.1 }); KE.tl.intensity = 10;
  kamera.fahrt(q, KEL(-2.6, 2.6, -0.6), KEL(-3.2, 2.7, -1.0), KEL(-8, 2.4, -3.0), KEL(-8.2, 2.8, -3.0), 50); licht(0.5, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 77); });

// ===================== FREITAG, 21:59 =====================
const kellerHell = (b = 0) => { keller(b); tuerOffen(1); KE.an(7); KE.tl.intensity = 8; opaTreppe("muede"); };
// 78 Mitten im Keller: ein altes Fahrrad, festgeschraubt auf einem Gestell
sh(E[78] + 0.1, (t, q) => { kellerHell(0); uhrzeit("21:59", "9:59 PM"); stell(ichPyj, KEL(-6.2, 0, -2.6), Math.PI / 2 + 0.2, { ges: "staunen" });
  kamera.fahrt(q, KEL(-7.2, 5.2, 4.6), KEL(-6.0, 4.6, 4.0), KEL(1.2, 1.8, 0.6), KEL(1.2, 2.2, 0.6), 54); licht(0.5, "#ffd8a0", 0.3, "#8aa0ff"); wisch(t, 78); });
// 79 Dynamo am Hinterrad, dickes Kabel nach oben in unsere Wohnung
sh(E[79] + 0.1, (t, q) => { kellerHell(0); const k = easeIO((t - wz("kabel", 79) + 0.6) / 2.0); kamera.fahrt(q, KEL(-2.0, 2.8, 3.2), KEL(-2.6, 5.2, 4.6), lerpV(KEL(-0.5, 1.8, 0.8), KEL(-0.5, 1.8, 0.8), 0), KEL(1.0, 8.6, 1.8), 46);
  blick(Wt.cam.position, lerpV(KEL(-0.5, 1.8, 0.8), KEL(1.0, 8.6, 1.8), k)); licht(0.5, "#ffd8a0", 0.3, "#8aa0ff"); wisch(t, 79); });
// 80 Daneben eine Wand voller Striche
sh(E[80] + 0.1, (t, q) => { kellerHell(0); kamera.fahrt(q, KEL(-1.0, 4.6, 4.8), KEL(0.0, 4.6, 3.6), KEL(4.0, 4.4, -5.8), KEL(4.0, 4.4, -5.8), 52); licht(0.6, "#ffd8a0", 0.3, "#8aa0ff"); wisch(t, 80); });
// 81 Zweitausendneunhundertzwanzig Striche – für jede Nacht einen
sh(E[81] + 0.35, (t, q) => { kellerHell(0); Z_.zaehler = { wert: Math.round(B.zaehlen(t, Z[81], wz("striche", 81), 0, 2920)), farbe: "gelb", vorzeichen: false, einheit: B.T({ de: " Nächte", en: " nights" }) };
  kamera.fahrt(q, KEL(2.6, 4.6, -2.4), KEL(4.6, 3.6, -3.6), KEL(2.6, 5.0, -5.8), KEL(6.0, 3.0, -5.8), 40); licht(0.6, "#ffd8a0", 0.3, "#8aa0ff"); wisch(t, 81); });
// 82 Opa ist jede Nacht Fahrrad gefahren – acht Jahre lang (ich schaue zu Opa an der Tür)
sh(E[82] + 0.1, (t, q) => { kellerHell(0); stell(ichPyj, KEL(-4.2, 0, 0.6), -Math.PI / 2 - 0.3, { ges: "staunen" }); kamera.fahrt(q, KEL(0.6, 1.4, -1.6), KEL(0.0, 1.4, -2.0), KEL(-9.5, 3.4, -3.0), KEL(-10.2, 3.6, -3.0), 50); licht(0.5, "#ffd8a0", 0.3, "#8aa0ff"); wisch(t, 82); });
// 83 Seit der Nacht, in der ich als Baby im Dunkeln so schlimm geweint habe (Rückblick: Babybett, dunkles Zimmer)
const rueck = () => { Rq.ZIMMER.lichterkette.visible = false; Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAus; Rq.ZIMMER.licht.intensity = 0.6; Wt.hemi.intensity = 0.22; Rq.ZIMMER.mond.intensity = 6; STROM_AUS(); Z_.vignette = 0.6; babybett.visible = true; babybett.position.set(1.6, 0, -2.6); babybett.rotation.y = 0; };
sh(E[83] + 0.1, (t, q) => { rueck(); stell(baby, ZI(1.6, 1.95, -2.4), RZ + Math.PI, { liegen: 1, ges: "weinen", armL: 1.2 + 0.4 * Math.sin(t * 7), armR: 1.2 + 0.4 * Math.sin(t * 7 + 2) });
  kamera.fahrt(q, ZI(4.2, 4.0, -4.6), ZI(3.6, 3.6, -4.0), ZI(1.5, 2.4, -2.0), ZI(1.5, 2.3, -2.2), 48); licht(0.25, "#8aa0ff", 0.4, "#8aa0ff"); wisch(t, 83); });
// 84 Opa verspricht: „Bei dir wird es nie dunkel.“ – und die Lampe geht an
sh(E[84] + 0.3, (t, q) => { rueck(); const an = ease((t - wz("dunkel", 84) - 0.2) / 0.8); Rq.ZIMMER.schirm.material = an > 0.5 ? Rq.ZIMMER.schirmAn : Rq.ZIMMER.schirmAus; Rq.ZIMMER.licht.intensity = 0.6 + 24 * an; Rq.ZIMMER.licht.color.set("#ffb050");
  stell(baby, ZI(1.6, 1.95, -2.4), RZ + Math.PI, { liegen: 1, ges: an > 0.3 ? "froh" : "traurig" }); stell(opa, ZI(1.6, 0, -0.4), RZ + Math.PI, { ges: "froh", kopfNeig: 0.4, armR: 0.6, armRz: -0.2 });
  kamera.fahrt(q, ZI(4.4, 4.6, -4.8), ZI(4.0, 4.4, -4.4), ZI(1.5, 3.0, -1.6), ZI(1.5, 3.2, -1.4), 50); licht(0.3 + 0.4 * an, "#ffc890", 0.4, "#8aa0ff"); wisch(t, 84); });
// 85 Ich setze mich auf das Fahrrad – meine Füße kommen kaum an die Pedale
sh(E[85] + 0.1, (t, q) => { kellerHell(0); kellerIch(t, 0, "ernst", ichPyj); ichPyj.userData.beinL.rotation.x = -0.5; ichPyj.userData.beinR.rotation.x = -0.9;
  kamera.fahrt(q, KEL(1.2, 3.4, 6.0), KEL(1.2, 3.6, 5.2), KEL(1.2, 3.0, 0.6), KEL(1.2, 3.2, 0.6), 50); licht(0.5, "#ffd8a0", 0.3, "#8aa0ff"); wisch(t, 85); });
// 86 Im Kraftwerk: zehn Uhr – Papa zieht den Hebel
const T_HEB86 = wz("gezogen", 86) - 0.3;
sh(E[86] + 0.1, (t, q) => { leit(); const a = easeIO((t - T_HEB86) / 0.5); hebel(a); tafelZeichnen(1 - easeIO((t - T_HEB86 - 0.3) / 0.8), 1); uhrZeigen(t < wz("zehn", 86) ? "21:59" : "22:00", t >= wz("zehn", 86));
  stell(papaH, LS.pos(0.4, 0, 0.9), Math.PI, { ges: "traurig", armR: 1.5 - 0.6 * a, armL: 1.5 - 0.6 * a, armRz: 0.25, armLz: -0.25, kopfDreh: t < wz("uhr", 86) + 0.8 && t > wz("uhr", 86) - 0.3 ? 0 : 0, kopfNeig: -0.25 });
  kamera.fahrt(q, LS.pos(-4.6, 4.8, 2.6), LS.pos(-4.0, 4.6, 2.0), LS.pos(0, 4.4, -0.6), LS.pos(0, 4.6, -1.2), 50); RAUM_L(0.8); wisch(t, 86); });
// 87 Durchs Kellerfenster: die Stadt wird dunkel (Kamera hinter dem Fenstergitter, draußen die Menge)
const T_AUS87 = Z[87] + 0.2;
sh(E[87] + 0.1, (t, q) => { nacht("welle", T_AUS87 - 2.5); hausLeuchtet(1); KF.visible = true; masse(t, { anteil: 1, ohne: nichtNah(KFP(0, 0, -4), 8) });
  kamera.fahrt(q, KFP(0, 0.95, 1.6), KFP(0, 0.95, 1.2), KFP(0, 6, -60), KFP(0, 10, -60), 56); Z_.fovQuer = 1; NACHT_L(); wisch(t, 87); });
// 88 Und ich bin getreten. So schnell ich konnte.
sh(E[88] + 0.1, (t, q) => { kellerHell(ease((t - Z[88] - 0.3) / 2.0) * 0.5); kellerIch(t, 2.2, "kneifen", ichPyj); kamera.fahrt(q, KEL(5.6, 3.4, 4.4), KEL(5.0, 3.2, 3.8), Fg.kopfPos(ichPyj).add(V(-0.2, -0.6, 0)), Fg.kopfPos(ichPyj).add(V(-0.2, -0.8, 0)), 46); licht(0.6, "#ffc070", 0.3, "#8aa0ff"); wisch(t, 88); });
// 89 Die Glühbirne wird heller, oben gehen die Fenster an, eins nach dem anderen
sh(wz("oben", 89) - 0.15, (t, q) => { kellerHell(lerp(0.5, 1, ease((t - Z[89]) / 1.4))); kellerIch(t, 2.2, "schwitzen", ichPyj); kamera.fahrt(q, KEL(4.2, 6.0, 3.0), KEL(3.6, 6.4, 2.4), KE.birne.getWorldPosition(V(0, 0, 0)).add(V(0, -1.4, 0)), KE.birne.getWorldPosition(V(0, 0, 0)), 46); GOLD_L(); });
sh(E[89] + 0.1, (t, q) => { nacht(); hausLeuchtet(ease((t - wz("oben", 89)) / (E[89] - wz("oben", 89) - 0.3))); masse(t, { anteil: 1 }); kamera.fahrt(q, DOOR(-26, 12, -50), DOOR(-22, 16, -46), DOOR(0, 22, 0), DOOR(0, 30, 0), 54); GOLD_L(); });
// 90 Draußen jubeln zwanzigtausend Menschen
sh(E[90] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); masse(t, { anteil: 1, arme: i => (i + Math.floor(t * 3)) % 2 === 0, huepf: 0.5 }); menge({ abst: 14, licht: 1, arme: () => 1, huepf: i => 0.4 * Math.max(0, Math.sin(t * 6 + i)) });
  kamera.luft(q, DOOR(0, 4, -16), 32, 36, 12, 18, Math.PI + 0.25, Math.PI - 0.1, 60); GOLD_L(); wisch(t, 90); });
// 91 Um fünf nach zehn kappt Papa die Leitung zu unserem Haus – mit einer riesigen Zange
const T_KNIPS = wz("zange", 91) + 0.3;
sh(E[91] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); vert.visible = true; const ab = t > T_KNIPS; leitung.visible = !ab; leitung2.visible = ab; uhrzeit("22:05", "10:05 PM");
  stell(papaH, DOOR(-8, 0, -6.2), 0, { ges: "traurig", armL: 1.3, armR: 1.3, armLz: -0.2, armRz: 0.2, neig: 0.35 }); LS.zange.visible = true; LS.zange.position.copy(DOOR(-8, 1.0, -4.3)); LS.zange.rotation.set(0, 0, ab ? 0 : 0.25 * Math.sin(Math.min(1, (t - Z[91]) / 2) * 3));
  stell(bm, DOOR(-3, 0, -9), -0.6, { ges: "ernst", armL: 0.4 }); funkenL.position.copy(DOOR(-8, 0.8, -4.2)); funkenL.intensity = 60 * Math.max(0, 1 - Math.abs(t - T_KNIPS) / 0.25);
  Wt.grade.uniforms.uFlash.value = 0.25 * Math.max(0, 1 - Math.abs(t - T_KNIPS) / 0.15); kamera.fahrt(q, DOOR(-14.0, 3.2, -11), DOOR(-13.2, 2.8, -10), DOOR(-8, 1.4, -4.4), DOOR(-8, 1.2, -4.4), 48); GOLD_L(); wisch(t, 91); });
// 92 Und nichts passiert – unser Haus leuchtet einfach weiter
sh(E[92] + 0.35, (t, q) => { nacht(); hausLeuchtet(1); vert.visible = true; leitung2.visible = true; stell(papaH, DOOR(-8, 0, -6.2), Math.PI, { ges: "staunen", kopfNeig: -0.5 }); stell(bm, DOOR(-3, 0, -9), Math.PI - 0.3, { ges: "staunen", kopfNeig: -0.5 });
  kamera.fahrt(q, DOOR(-4, 1.6, -18), DOOR(-4, 1.8, -17), DOOR(-4, 10, 0), DOOR(-4, 34, 0), 58); GOLD_L(); wisch(t, 92); });
// 93 Der Bürgermeister schreit: „Das ist unmöglich!“
sh(E[93] + 0.1, (t, q) => { nacht(); hausLeuchtet(1); stell(bm, DOOR(-3, 0, -9), 0.2, { ges: "schreien", armL: 2.4 + 0.3 * Math.sin(t * 9), armR: 2.4 + 0.3 * Math.sin(t * 9 + 2), armLz: -0.4, armRz: 0.4, huepf: 0.15 * Math.abs(Math.sin(t * 9)) });
  nah(q, bm, 6.0, 0, 0.6, 46); GOLD_L(); wisch(t, 93); });
// 94 Er stürmt mit Papa ins Haus – die Treppe runter, direkt in den Keller
sh(wz("treppe", 94) - 0.1, (t, q) => { nacht(); hausLeuchtet(1); const w = easeIO((t - Z[94]) / 1.6); stell(bm, DOOR(lerp(-3, -0.6, w), 0, lerp(-9, -1.2, w)), 0.25, { renn: 1, phase: t * 9, ges: "schreien" }); stell(papaH, DOOR(lerp(-6, -2.6, w), 0, lerp(-7, -1.0, w)), 0.4, { renn: 1, phase: t * 9 + 1, ges: "angst" });
  kamera.fahrt(q, DOOR(-4, 4.2, -17), DOOR(-3, 4.0, -15), DOOR(-1, 3, -1), DOOR(-1, 3, -1), 50); GOLD_L(); wisch(t, 94); });
sh(E[94] + 0.1, (t, q) => { kellerHell(0.35); opa.visible = false; kellerIch(t, 1.6, "schwitzen", ichPyj); const w = easeIO((t - wz("treppe", 94)) / (E[94] - wz("treppe", 94))); const x = lerp(-17, -12.5, w);
  stell(bm, KEL(x, stufeY(x), -2.4), Math.PI / 2, { renn: 1, phase: t * 9, ges: "schreien" }); stell(papaH, KEL(x - 2.2, stufeY(x - 2.2), -3.5), Math.PI / 2, { renn: 1, phase: t * 9 + 1, ges: "angst" });
  kamera.fahrt(q, KEL(-8.6, 1.4, -1.9), KEL(-8.7, 1.6, -2.0), KEL(-13, 6, -3), KEL(-12, 5, -3), 58); licht(0.5, "#a8b8ff", 0.3, "#8aa0ff"); });
// 95 Da saß ich – knallroter Kopf, Beine wie Feuer
sh(E[95] + 0.1, (t, q) => { kellerHell(0.3); kellerIch(t, 1.3, "schwitzen", ichPyj); Al.kopfzahl(ichPyj, "🔥", { groesse: 0.8, hoehe: 2.6 }); nah(q, ichPyj, 4.4, -0.7, -0.4, 46); licht(0.6, "#ff9a70", 0.3, "#8aa0ff"); wisch(t, 95); });
// 96 Die Glühbirne ist nur noch ein kleines Glimmen
sh(E[96] + 0.1, (t, q) => { kellerHell(0.12 + 0.04 * Math.sin(t * 2)); kellerIch(t, 0.9, "kneifen", ichPyj); kamera.fahrt(q, KEL(2.4, 5.4, 2.4), KEL(2.4, 5.8, 2.0), KEL(2.4, 6.9, 0.6), KEL(2.4, 6.95, 0.6), 40); licht(0.3, "#ffc070", 0.2, "#8aa0ff"); wisch(t, 96); });
// 97 Papa sieht das Fahrrad, die Wand mit den Strichen und Opa auf der Treppe
sh(E[97] + 0.1, (t, q) => { kellerHell(0.12); kellerIch(t, 0.8, "kneifen", ichPyj); stell(papaH, KEL(-6.4, 0, -2.4), Math.PI / 2 - 0.1 + (t > wz("opa", 97) - 0.4 ? -Math.PI * 0.9 : t > wz("wand", 97) - 0.4 ? 0.6 : 0), { ges: "staunen" }); stell(bm, KEL(-6.0, 0, 1.2), Math.PI / 2 + 0.3, { ges: "staunen" });
  kamera.fahrt(q, KEL(3.4, 4.0, 4.6), KEL(2.8, 3.8, 4.2), KEL(-6.4, 3.6, -1.8), KEL(-7.0, 3.6, -2.4), 50); licht(0.4, "#ffc070", 0.3, "#8aa0ff"); wisch(t, 97); });
// 98 Da hat er es verstanden: acht Jahre lang, jede Nacht
sh(E[98] + 0.3, (t, q) => { kellerHell(0.12); stell(papaH, KEL(-6.4, 0, -2.4), Math.PI / 2 + 0.3, { ges: "traurig" }); nah(q, papaH, 5.0, 0.6, 0, 44); licht(0.4, "#ffc070", 0.3, "#8aa0ff"); wisch(t, 98); });
// 99 Papa (Orus): „Papa. Warum hast du nie etwas gesagt?“
sh(E[99] + 0.35, (t, q) => { kellerHell(0.12); stell(papaH, KEL(-6.6, 0, -2.2), -0.3, { ges: Fg.mund(t) === "reden" ? "reden" : "traurig" }); KE.tl.intensity = 10; kamera.fahrt(q, KEL(-7.6, 4.8, 1.6), KEL(-7.6, 4.8, 1.3), Fg.kopfPos(papaH), Fg.kopfPos(papaH), 46); licht(0.4, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 99); });
// 100 Opa (Gacrux): „Weil man ein Versprechen am besten leise hält.“
sh(E[100] + 0.4, (t, q) => { kellerHell(0.12); opaTreppe(Fg.mund(t) === "reden" ? "reden" : "froh", { kopfNeig: -0.05 }); KE.tl.intensity = 10; kamera.fahrt(q, KEL(-7.9, 4.9, -2.4), KEL(-8.1, 4.9, -2.5), Fg.kopfPos(opa), Fg.kopfPos(opa), 44); licht(0.5, "#a8b8ff", 0.3, "#8aa0ff"); wisch(t, 100); });
// 101 Meine Beine können nicht mehr – die Glühbirne geht aus
const T_AUS101 = wz("ausgegangen", 101) - 0.4;
sh(E[101] + 0.4, (t, q) => { kellerHell(Math.max(0, 0.12 * (1 - ease((t - T_AUS101) / 0.6)))); KE.an(4 * (1 - ease((t - T_AUS101) / 0.6)) + 1); kellerIch(t, Math.max(0, 0.6 - (t - Z[101]) * 0.3), "muede", ichPyj);
  kamera.fahrt(q, KEL(4.4, 3.6, 4.6), KEL(4.0, 3.8, 4.0), Fg.kopfPos(ichPyj).add(V(0, -0.6, 0)), KE.birne.getWorldPosition(V(0, 0, 0)).add(V(0, -2, 0)), 50); licht(0.3, "#8aa0ff", 0.3, "#8aa0ff"); wisch(t, 101); });
// 102 Zum ersten Mal in meinem Leben war unser Haus dunkel
sh(E[102] + 0.45, (t, q) => { nacht(); hausLeuchtet(1 - ease((t - Z[102]) / 1.2)); KABEL.visible = true; masse(t, { anteil: 1 }); kamera.fahrt(q, DOOR(-30, 16, -60), DOOR(-26, 18, -56), DOOR(0, 22, 0), DOOR(0, 24, 0), 54); NACHT_L(); Z_.vignette = 0.55; wisch(t, 102); });
// 103 Draußen ein Klingeln, ganz viele Klingeln (dunkler Keller, Blick zum Fenster)
sh(E[103] + 0.1, (t, q) => { keller(0); tuerOffen(1); KE.an(1); kellerIch(t, 0, "staunen", ichPyj); ichPyj.userData.kopfG && (ichPyj.userData.kopfG.rotation.x = -0.3); kamera.fahrt(q, KEL(4.0, 3.4, 4.6), KEL(3.4, 3.8, 4.0), KEL(-1.2, 4.4, -3), KEL(-2.5, 7.0, -5.8), 50); licht(0.25, "#8aa0ff", 0.3, "#8aa0ff"); wisch(t, 103); });
// 104 Fahrradklingeln (Bens Daumen auf der Klingel, draußen vor dem Kellerfenster)
sh(E[104] + 0.4, (t, q) => { nacht(); hausLeuchtet(0); KF.visible = true; radBen.visible = true; radBen.position.copy(KFP(1.2, 0, -3.2)); radBen.rotation.y = Math.PI / 2; stell(benJ, KFP(1.0, 0, -4.8), Math.PI * 0.15, { ges: "lachen", armR: 1.3, armRz: -0.4 + 0.1 * Math.sin(t * 20) });
  masse(t, { anteil: 1, raeder: true, ohne: nichtNah(KFP(0, 0, -5), 8) }); kamera.fahrt(q, KFP(3.6, 2.6, -1.6), KFP(3.2, 2.4, -1.8), radBen.localToWorld(V(0, 2.15, 0.9)), radBen.localToWorld(V(0, 2.15, 0.9)), 40); NACHT_L(); wisch(t, 104); });

// ===================== FREITAG, 22:15 =====================
// 105 Ben vor unserem Kellerfenster, mit seinem Fahrrad
sh(E[105] + 0.1, (t, q) => { nacht(); hausLeuchtet(0); KF.visible = true; uhrzeit("22:15", "10:15 PM"); radBen.visible = true; radBen.position.copy(KFP(3.4, 0, -3.0)); radBen.rotation.y = Math.PI / 2;
  stell(benJ, KFP(0.2, 0, -2.4), 0, { ges: "lachen", armR: 2.3, armRz: 0.2 }); masse(t, { anteil: 1, raeder: true, ohne: nichtNah(KFP(0, 0, -4), 9) });
  kamera.fahrt(q, KFP(-4.5, 3.0, -4.5), KFP(-4.0, 2.8, -4.2), KFP(0, 1.8, -1.2), KFP(0, 1.7, -1.2), 50); NACHT_L(); wisch(t, 105); });
// 106 Er hat durchs Fenster alles gefilmt und an die ganze Stadt geschickt
sh(E[106] + 0.1, (t, q) => { nacht(); hausLeuchtet(0); KF.visible = true; stell(benJ, KFP(0.2, 0, -2.8), 0, { ges: "lachen", armR: 1.4, armRz: -0.2 }); handyHand(benJ, true, 0.1, 0.25); handyB.rotation.y = Math.PI;
  seite((x, w, h) => { x.fillStyle = "#1a1410"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffb050"; x.beginPath(); x.arc(w / 2, h * 0.3, 40, 0, 7); x.fill(); x.fillStyle = "#3a6ac8"; x.fillRect(w * 0.3, h * 0.42, w * 0.4, h * 0.2); x.fillStyle = "#fff"; x.font = "900 40px sans-serif"; x.textAlign = "center";
    x.fillText(B.T({ de: "GESENDET AN:", en: "SENT TO:" }), w / 2, h * 0.74); x.fillText(B.T({ de: "ALLE 🏙", en: "EVERYONE 🏙" }), w / 2, h * 0.84); }, "film");
  Z_.zaehler = { wert: Math.round(B.zaehlen(t, wz("geschickt", 106) - 0.6, E[106], 0, 20000)), farbe: "gelb", vorzeichen: false, einheit: " 📲" };
  kamera.fahrt(q, Fg.kopfPos(benJ).add(V(0.9, 0.5, -2.2)), Fg.kopfPos(benJ).add(V(0.8, 0.4, -1.8)), Fg.handPos(benJ, true).add(V(0, 0.6, 0.15)), Fg.handPos(benJ, true).add(V(0, 0.6, 0.15)), 44); NACHT_L(); wisch(t, 106); });
// 107 Hinter ihm der ganze Platz – zwanzigtausend Menschen, fast alle mit Fahrrad
sh(E[107] + 0.1, (t, q) => { nacht(); hausLeuchtet(0); KF.visible = true; radBen.visible = true; radBen.position.copy(KFP(3.4, 0, -3.0)); radBen.rotation.y = Math.PI / 2; stell(benJ, KFP(0.2, 0, -2.8), 0, { ges: "lachen" });
  masse(t, { anteil: 1, raeder: true, ohne: nichtNah(KFP(0, 0, -3), 6) }); kamera.fahrt(q, KFP(0, 4, 2.0), KFP(0, 22, -2), KFP(0, 3, -20), KFP(0, 2, -60), 58); NACHT_L(); wisch(t, 107); });
// 108 Papa reicht das Kabel vom Dynamo durchs Fenster nach draußen
const kab1 = O.kabel([V(0, 0, 0), V(0, 0, 1), V(0, 0, 2)], { farbe: "#c83a2a", dicke: 0.08 }); Wt.scene.add(kab1); kab1.visible = false;
sh(E[108] + 0.1, (t, q) => { nacht(); hausLeuchtet(0); KF.visible = true; const k = easeIO((t - Z[108] - 0.8) / 1.6); stell(benJ, KFP(0.4, 0, -2.6), 0.2, { ges: "lachen", armR: 1.3, armRz: 0.1 });
  kab1.visible = true; O.kabelSetzen(kab1, [KFP(0, 0.9, 1.0), KFP(0, 0.9, -0.4), KFP(0.2, 0.9 + 0.2 * k, lerp(-0.6, -2.0, k)), lerpV(KFP(0.2, 0.7, -1.0), Fg.handPos(benJ, true), k)]);
  masse(t, { anteil: 1, raeder: true, ohne: nichtNah(KFP(0, 0, -4), 8) }); kamera.fahrt(q, KFP(4.2, 2.6, -5.4), KFP(3.6, 2.4, -5.0), KFP(0, 1.2, -1.0), KFP(0.2, 1.4, -1.6), 46); NACHT_L(); wisch(t, 108); });
// 109 Novak, Yilmaz, dann zehn, dann hundert Kabel
const kabMehr = [0, 1, 2, 3, 4, 5, 6, 7].map(i => { const k = O.kabel([V(0, 0, 0), V(0, 0, 1), V(0, 0, 2)], { farbe: ["#c83a2a", "#16161a", "#f4f4f4", "#e8a020"][i % 4], dicke: 0.08 }); Wt.scene.add(k); k.visible = false; return k; });
sh(E[109] + 0.1, (t, q) => { nacht(); hausLeuchtet(0); KF.visible = true; stell(novak, KFP(-4.0, 0, -5.4), Math.PI * 0.8, { ges: "lachen", armR: 1.2 }); stell(yilmazF, KFP(4.4, 0, -5.6), -Math.PI * 0.8, { ges: "lachen", armL: 1.2 });
  const n = t < wz("zehn", 109) ? (t < wz("drittes", 109) ? 2 : 3) : 8; kabMehr.forEach((k, i) => { k.visible = i < n; if (!k.visible) return; const a = (i - 3.5) * 0.35; O.kabelSetzen(k, [KFP(0, 0.9, 0.4), KFP(Math.sin(a) * 2, 0.4, -1.5), KFP(Math.sin(a) * 10, 0.12, -6 - (i % 3) * 3), KFP(Math.sin(a) * 18, 0.12, -14 - i)]); });
  masse(t, { anteil: 1, raeder: true, ohne: nichtNah(KFP(0, 0, -5), 9) }); Z_.zaehler = { wert: n < 8 ? n : Math.round(B.zaehlen(t, wz("zehn", 109), wz("hundert", 109) + 0.3, 10, 100)), farbe: "gelb", vorzeichen: false, einheit: B.T({ de: " Kabel", en: " cables" }) };
  kamera.fahrt(q, KFP(0, 9, -3.0), KFP(0, 12, -6.0), KFP(0, 0, -10), KFP(0, 0, -16), 58); NACHT_L(); wisch(t, 109); });
// 110 Fahrräder auf den Ständer, tausende treten gleichzeitig
sh(E[110] + 0.1, (t, q) => { nacht(); hausLeuchtet(0); masse(t, { anteil: 1, rad: true, tritt: ease((t - Z[110] - 1.0) / 1.0) * 1.2, ohne: (x, z) => z > HF - 30 && Math.abs(x - HAUS.x) < 14 }); raeder.forEach((r, k) => { r.visible = true; r.position.copy(DOOR(-8 + k * 3.2, 0.25, -14 - (k % 2) * 3)); r.rotation.y = Math.PI; });
  [demo[0], demo[1], demo[2], demo[3], yilmazM, benMama].forEach((f, k) => auf(f, raeder[k], t + k, ease((t - Z[110] - 1.0) / 1.0) * 1.2, { ges: "lachen" }));
  kamera.fahrt(q, DOOR(0, 4.4, -26), DOOR(0, 6, -24), DOOR(0, 3, -12), DOOR(0, 5, -12), 56); NACHT_L(); wisch(t, 110); });
// 111 Erst unser Haus, dann das daneben, dann die ganze Straße
const T_AN = wz("daneben", 111) - 0.2;
sh(E[111] + 0.1, (t, q) => { nacht("aus"); Wt.U.uAn.value = T_AN; hausLeuchtet(ease((t - Z[111]) / 1.0)); masse(t, { anteil: 1, rad: true, tritt: 1.2 }); kamera.fahrt(q, DOOR(-40, 24, -70), DOOR(-30, 30, -64), DOOR(0, 20, 0), DOOR(-20, 24, 0), 58); GOLD_L(); wisch(t, 111); });
// 112 Dann die Laternen, die Ampeln, die ganze Stadt
sh(E[112] + 0.1, (t, q) => { nacht("aus"); Wt.U.uAn.value = T_AN; hausLeuchtet(1); masse(t, { anteil: 1, rad: true, tritt: 1.2 }); kamera.luft(q, V(HAUS.x, 10, HF - 30), 150, 190, 165, 190, Math.PI - 0.3, Math.PI - 0.1, 56); GOLD_L(); wisch(t, 112); });
// 113 Um halb elf leuchtet unsere Stadt zum ersten Mal seit dreißig Jahren in der Nacht
sh(E[113] + 0.3, (t, q) => { nacht("an"); hausLeuchtet(1); masse(t, { anteil: 1, rad: true, tritt: 1.2 }); uhrzeit("22:30", "10:30 PM"); Rq.konfettiSetzen(t, true); Rq.konfettiW.position.copy(DOOR(0, 0, -20));
  kamera.luft(q, V(HAUS.x, 10, HF - 30), 190, 170, 130, 115, Math.PI - 0.1, Math.PI + 0.25, 58); GOLD_L(); wisch(t, 113); });
// 114 Mitten auf dem Platz: der Bürgermeister auf einem goldenen Fahrrad
sh(E[114] + 0.1, (t, q) => { nacht("an"); hausLeuchtet(1); masse(t, { anteil: 1, rad: true, tritt: 1.2, ohne: (x, z) => nichtNah(DOOR(0, 0, -30), 9)(x, z) || nichtNah(DOOR(-5, 0, -39), 7)(x, z) }); goldRad.visible = true; goldRad.position.copy(DOOR(0, 0.25, -30)); goldRad.rotation.y = Math.PI + 0.4;
  auf(bm, goldRad, t, 1.5, { ges: "lachen" }); kamera.fahrt(q, DOOR(-6, 5, -40), DOOR(-4, 4.4, -38), DOOR(0, 3.4, -30), DOOR(0, 3.6, -30), 50); GOLD_L(); wisch(t, 114); });
// 115 Mit Zylinder.
sh(E[115] + 0.3, (t, q) => { nacht("an"); hausLeuchtet(1); masse(t, { anteil: 1, rad: true, tritt: 1.2, ohne: nichtNah(DOOR(0, 0, -30), 9) }); goldRad.visible = true; goldRad.position.copy(DOOR(0, 0.25, -30)); goldRad.rotation.y = Math.PI + 0.4;
  auf(bm, goldRad, t, 1.5, { ges: "schwitzen" }); kamera.fahrt(q, Fg.kopfPos(bm).add(V(-1.6, 0.6, -4.6)), Fg.kopfPos(bm).add(V(-1.0, 1.0, -3.4)), Fg.kopfPos(bm).add(V(0, 0.6, 0)), Fg.kopfPos(bm).add(V(0, 0.9, 0)), 44); GOLD_L(); wisch(t, 115); });

// ===================== SEITDEM =====================
// 116 Am nächsten Morgen ein neues Gesetz (Tag, Bürgermeister am Obelisken mit Plakat)
const plakat = Al.leinwand(9, 5, { px: 1600 }); Wt.scene.add(plakat); plakat.visible = false;
Al.schreibe(plakat, B.T({ de: ["NEUES GESETZ", "22:00 STROM AUS", "→ ALLE AUFS FAHRRAD! 🚲"], en: ["NEW LAW", "10 PM: POWER OFF", "→ EVERYONE ON A BIKE! 🚲"] }), { bg: "#fff4d8", fg: "#2a1a10", font: "900 150px 'Inter Display', sans-serif" });
sh(E[116] + 0.1, (t, q) => { tagHell(); hausLeuchtet(0); plakat.visible = true; plakat.position.copy(DOOR(0, 6.5, -22)); plakat.rotation.y = Math.PI; stell(bm, DOOR(5.6, 0, -21), Math.PI - 0.4, { ges: "lachen", armL: 1.6, armLz: 0.3 });
  menge({ abst: 36, licht: 1 }); kamera.fahrt(q, DOOR(-2, 5, -44), DOOR(-1, 6, -40), DOOR(1, 5, -22), DOOR(1, 6, -22), 54); TAG_L(); wisch(t, 116); });
// 117 Um zehn geht der Strom aus – dann steigt die ganze Stadt aufs Fahrrad
sh(E[117] + 0.1, (t, q) => { nacht("welle", Z[117] - 0.5); Wt.U.uAn.value = wz("fahrrad", 117) - 0.6; hausLeuchtet(1); masse(t, { anteil: 1, rad: t > wz("aber", 117), tritt: 1.2, raeder: t <= wz("aber", 117) }); uhrzeit("22:00", "10:00 PM");
  kamera.luft(q, V(HAUS.x, 0, HF - 36), 70, 64, 48, 40, Math.PI + 0.5, Math.PI + 0.2, 58); GOLD_L(); wisch(t, 117); });
// 118 Jeder eine halbe Stunde – wer am meisten tritt, bekommt am Samstag ein Eis gratis
const eisStand = O.marktstand ? O.marktstand({ name: B.T({ de: "EIS GRATIS", en: "FREE ICE CREAM" }), ware: "eis" }) : new THREE.Group(); Wt.scene.add(eisStand); eisStand.visible = false;
sh(E[118] + 0.1, (t, q) => { tagHell(); eisStand.visible = true; eisStand.position.copy(DOOR(8, 0, -24)); eisStand.rotation.y = Math.PI; stell(yilmazK, DOOR(6.0, 0, -30), Math.PI * 0.1 + Math.PI, { ges: "lachen", armR: 1.3, armRz: 0 });
  stell(ben, DOOR(9.6, 0, -30.4), Math.PI * 0.9, { ges: "lachen" }); eis.visible = true; eis.position.copy(Fg.handPos(yilmazK, true)).add(V(0, -0.2, 0)); eis.scale.setScalar(0.8);
  Al.kopfzahl(yilmazK, "🏆 41 km", { groesse: 0.7, hoehe: 2.3 }); kamera.fahrt(q, DOOR(5, 3.2, -40), DOOR(6, 3.0, -37), DOOR(7.5, 3, -28), DOOR(7.5, 3, -28), 50); TAG_L(); wisch(t, 118); });
// 119 Papa zieht immer noch den Hebel – dann fährt er nach Hause und tritt mit
sh(wz("dann", 119) - 0.1, (t, q) => { leit(); const a = easeIO((t - Z[119] - 0.4) / 0.5); hebel(a); tafelZeichnen(1 - a, 1); uhrZeigen("22:00", true); stell(papaH, LS.pos(0.4, 0, 0.9), Math.PI, { ges: "lachen", armR: 1.5 - 0.6 * a, armL: 1.5 - 0.6 * a, armRz: 0.25, armLz: -0.25 });
  kamera.fahrt(q, LS.pos(5.2, 4.6, -1.9), LS.pos(4.8, 4.5, -1.7), LS.pos(0.2, 4.4, 0), LS.pos(0.2, 4.3, -0.1), 50); RAUM_L(0.8); wisch(t, 119); });
sh(E[119] + 0.1, (t, q) => { nacht("an"); hausLeuchtet(1); masse(t, { anteil: 1, rad: true, tritt: 1.2, ohne: nichtNah(DOOR(0, 0, -16), 8) }); raeder[0].visible = true; raeder[0].position.copy(DOOR(0, 0.25, -16)); raeder[0].rotation.y = Math.PI + 0.5;
  auf(papaH, raeder[0], t, 1.4, { ges: "lachen" }); kamera.fahrt(q, DOOR(-5, 4.4, -24), DOOR(-4, 4.2, -22.5), DOOR(0, 3.6, -16), DOOR(0, 3.6, -16), 50); GOLD_L(); });
// 120 Auf dem Satellitenfoto ist unser Land kein schwarzer Fleck mehr, sondern ein riesiges Leuchten
sh(E[120] + 0.1, (t, q) => { satZeichnen(1, ease((t - Z[120] - 1.0) / 2.5)); kamera.fahrt(q, V(3000.6, 60, 3003), V(3000, 60, 3013), V(3000, 60, 3000), V(3000, 60, 3000), 40); wisch(t, 120); });
// 121 Und Opa? (unser Haus, ruhig)
sh(E[121] + 0.4, (t, q) => { nacht("an"); hausLeuchtet(1); kamera.fahrt(q, DOOR(-10, 16, -40), DOOR(-8, 18, -36), DOOR(0, 22, 0), DOOR(0, 24, 0), 50); GOLD_L(); Z_.vignette = 0.5; wisch(t, 121); });
// 122 Opa geht jetzt jeden Abend um zehn ins Bett – zum ersten Mal seit acht Jahren
const opaBett = (ges = "schlaf") => { opa.visible = true; opa.position.copy(ZI(-2.2, 2.35, -0.6)); opa.rotation.set(0, RZ + Math.PI, 0); Fg.pose(opa, { liegen: 1, ges }); Rq.ZIMMER.decke.visible = true; };
sh(E[122] + 0.1, (t, q) => { STROM_AN(); Rq.ZIMMER.lichterkette.visible = true; Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAn; Rq.ZIMMER.licht.intensity = 10; Rq.ZIMMER.licht.color.set("#ffb060"); Wt.hemi.intensity = 0.35; Rq.weckerZeichnen(u12("22:00"), true);
  opaBett(t < Z[122] + 1.2 ? "muede" : "schlaf"); kamera.fahrt(q, ZI(0.8, 4.6, 0.6), ZI(0.5, 4.3, 1.2), ZI(-2.2, 2.6, 3.2), ZI(-2.2, 2.5, 3.4), 48); licht(0.5, "#ffc890", 0.4, "#8aa0ff"); wisch(t, 122); });
// 123 Unten im Keller steht immer noch sein altes Fahrrad
sh(E[123] + 0.1, (t, q) => { keller(0.25); KE.auf(0); KE.an(1.5); kamera.fahrt(q, KEL(-4.6, 4.0, 5.2), KEL(-3.6, 3.6, 4.4), KEL(1.2, 1.8, 0.6), KEL(1.2, 2.0, 0.6), 48); licht(0.35, "#ffc070", 0.3, "#8aa0ff"); wisch(t, 123); });
// 124 Manchmal, wenn alle schlafen, gehe ich runter und trete ein paar Runden
sh(E[124] + 0.1, (t, q) => { keller(0.55); KE.auf(0); KE.an(1.5); kellerIch(t, 0.7, "froh", ichPyj); kamera.fahrt(q, KEL(5.6, 3.6, 4.6), KEL(4.8, 3.4, 4.0), Fg.kopfPos(ichPyj).add(V(0, -1, 0)), Fg.kopfPos(ichPyj).add(V(0, -0.8, 0)), 48); licht(0.5, "#ffc070", 0.3, "#8aa0ff"); wisch(t, 124); });
// 125 Nicht für den Strom – den haben wir jetzt genug
sh(E[125] + 0.3, (t, q) => { keller(0.75); KE.auf(0); KE.an(1.5); kellerIch(t, 0.7, "froh", ichPyj); kamera.fahrt(q, KEL(2.6, 5.6, 3.2), KEL(2.6, 6.0, 2.6), KE.birne.getWorldPosition(V(0, 0, 0)).add(V(0, -0.6, 0)), KE.birne.getWorldPosition(V(0, 0, 0)), 40); GOLD_L(); wisch(t, 125); });
// 126 Sondern damit es bei Opa nie dunkel wird (Opas Lampe leuchtet, er schläft, Kamera fährt zum Fenster hinaus auf die leuchtende Stadt)
sh(DAUER + 1, (t, q) => { STROM_AN(); Rq.ZIMMER.lichterkette.visible = true; Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAn; Rq.ZIMMER.licht.intensity = 12; Rq.ZIMMER.licht.color.set("#ffb060"); Wt.hemi.intensity = 0.35; Rq.weckerZeichnen(u12("22:00"), true);
  opaBett("schlaf"); kamera.fahrt(q, ZI(0.8, 4.4, 1.4), ZI(1.8, 6.0, -2.4), ZI(-2.2, 2.6, 3.4), ZI(-2.2, 2.4, 2.0), 50); licht(0.5, "#ffc890", 0.4, "#8aa0ff"); wisch(t, 126); });

B.start({ eigeneAutos: true,
  grund: (t) => { Wt.autosSetzen(t, 1e9, new Set(), (v) => Math.abs(v.x - HAUS.x) < 90 && v.z > -80 && v.z < HF + 14); KABEL.visible = false; MASSE.visible = false; limo.visible = false; KE.kanne.visible = false; schuhe.visible = false; tvBild.visible = false; wanduhr.visible = false; handyB.visible = false; handyB.scale.setScalar(1);
    birne(0); KE.flurL.intensity = 0; KE.flurL.color.set("#9ab0ff"); LS.licht.intensity = 0; BAD.licht.intensity = 0; KE.licht.intensity = 0; funkenL.intensity = 0; funkenL.color.set("#9ad0ff"); hausLeuchtet(0); KERZEN.visible = false; KE.auf(0);
    wasch.visible = kanne.visible = tassen.visible = schluessel.visible = false; tvWagen.forEach(w => w.visible = false); heliSetzen(t, false); schilder.forEach(s => s.visible = false); mikros.forEach(m => m.visible = false); tvKamera.visible = false;
    kino.visible = kinoGestell.visible = false; babybett.visible = false; eis.visible = false; eis.scale.setScalar(1); goldRad.visible = radBen.visible = false; raeder.forEach(r => r.visible = false); laptop.visible = kuehlR.visible = steckdosen.visible = false;
    vert.visible = leitung.visible = leitung2.visible = false; LS.zange.visible = false; KF.visible = false; kab1.visible = false; kabMehr.forEach(k => k.visible = false); kwWagen.visible = false; plakat.visible = false; eisStand.visible = false;
    Wt.U.uTag.value = 0; Wt.U.uWolken.value = 0; Wt.hemi.intensity = 0.45; Wt.hemi.color.set("#8a9ad0"); Wt.grade.uniforms.uFlash.value = 0; Rq.konfettiSetzen(t, false); Rq.konfettiW.position.set(0, 0, 0);
    Rq.ZIMMER.lichterkette.visible = false; Rq.ZIMMER.mond.intensity = 8; Rq.ZIMMER.licht.color.set("#ffc080"); Al.fernseherAus(); ALLE.forEach(f => f.scale.setScalar(f.userData.skala ? 0.9 * f.userData.skala : f.scale.x)); },
});
