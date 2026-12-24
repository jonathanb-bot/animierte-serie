// Beispiel „Gleich!“ (24.12.) – Format aus Jonathans Vorbild-Video (3D-Kulisse, 2D-Figuren spielen genau, was der Erzähler sagt, ~36 s).
// Regel: Jedes „Gleich!“ macht mich 20 Jahre älter (10 → 30 → 50 → 70). Orte: Küche (Al.KUECHE), vor unserem Haus mit Mülltonne.
// Figuren: ich in vier Altersstufen (+ Pointe: Kind mit langem weißem Bart), Mama, Star Turbo (Raketenschnecke), Leute: Postbote, Nachbarin Amira.
// Wie im Vorbild: wenige Schnitte, ruhige Kamera, Verwandlung als schneller Stauch-Streck-„Plopp“ (unter 0,5 s), Geräusch auf jeder Tat.
// Titelbild-Motiv: Einstellung 7 (ich mit 70, Bart und Stock, neben Mama in der Küche).
import * as B from "../folge.js";
B.neuerLook();
await B.laden(); const { Z, E, DAUER } = B.F;
const { mama } = await import("../bibliothek-2d/figuren.js"); const { STARS, LEUTE } = await import("../bibliothek-2d/stars.js");
const S = await import("../bausteine.js");
const { V, sh, kamera, Fg, Al, Wt, THREE } = B; const { std, box, kug, zyl, kl, stell, nahK, cut, anteil, karte } = S; const ease = B.ease, eio = B.easeIO;
const wz = S.wortzeit({});

// ---------- Orte ----------
const KU = Al.KUECHE, KP = (x, z, y = 0.06) => V(KU.g.position.x + x, y, KU.g.position.z + z);
const STUEHLE = KU.g.children.filter(c => c.isGroup && Math.abs(Math.abs(c.position.x) - 2.8) < 0.01 && Math.abs(c.position.z - 0.5) < 0.01);
const KC = (x, y, z) => KP(x, z, y);   // Kamera: (x, Höhe, z)
const kueche = () => { S.innen({ pos: (a, b, c) => V(KU.g.position.x + a, b, KU.g.position.z + c), H: 6.5 }, 20, "#ffe8c8", 9); KU.tisch.visible = false; STUEHLE.forEach(s => { s.visible = false; }); KU.schale.visible = false; };
const HAUS = S.unserHaus(); const VOR = HAUS.VOR;
const draussen = () => { S.tag(); B.sonne(0.75, 0.85); Wt.himmel.visible = true; Wt.boden.visible = true; };

// ---------- Figuren ----------
const f_ = (o) => Fg.figur({ aufloesung: 1.35, ...o });
const ICH = { hemd: "#26222a", jacke: "#f6a52a", brust: "◆", kopfhoerer: true, kurzeHose: true, hose: "#2a3858", schuhe: "#e8343a", schuhTyp: "hightop", haare: "#5a3418", frisur: "stachel", haut: "#f0c8a0" };
const ich10 = f_({ ...ICH, skala: 0.78, haelt: "handy" });
const ich30 = f_({ ...ICH, skala: 1.0, kind: false, bart: "#5a3418", haelt: "handy" });
const ich50 = f_({ ...ICH, skala: 1.0, kind: false, koerper: "rund", haare: "#a9a6a0", bart: "#a9a6a0", brille: true });
const ich70 = f_({ ...ICH, skala: 0.95, kind: false, haare: "#f2f0ec", frisur: "glatze", extras: ["langbart"], bartFarbe: "#f4f2ee", brille: true, haelt: "gehstock" });
const ichBart = f_({ ...ICH, skala: 0.78, extras: ["langbart"], bartFarbe: "#f4f2ee" });
const turbo = f_(STARS.turbo.opt), post = f_({ ...LEUTE.postbote }), amira = f_({ ...LEUTE.nachbarinAmira });
const ALLE = [ich10, ich30, ich50, ich70, ichBart, mama, turbo, post, amira]; const BASIS = new Map(ALLE.map(f => [f, f.scale.x]));

// ---------- Dinge ----------
const legen = (m, p, ry = 0, rx = 0, rz = 0) => { m.visible = true; m.position.copy(p); m.rotation.set(rx, ry, rz, "YXZ"); return m; };
const SACKM = std({ color: "#30343c", roughness: 0.24, metalness: 0.12 });
// Müllsack: mehrere Beulen, oben zugedreht mit zwei Zipfeln (eine glatte Kugel mit Knoten sah wie eine Bombe aus)
const sack = (gr = 1) => { const g = new THREE.Group();
  for (const [x, y, z, a, b, c] of [[0, 0.62, 0, 0.74, 0.6, 0.7], [0.4, 0.5, 0.18, 0.5, 0.44, 0.5], [-0.42, 0.47, -0.08, 0.48, 0.42, 0.5], [0.08, 0.98, -0.12, 0.56, 0.46, 0.55], [-0.16, 0.42, 0.38, 0.46, 0.38, 0.42], [0.28, 0.92, 0.3, 0.42, 0.36, 0.4], [-0.3, 0.88, 0.2, 0.36, 0.32, 0.36]]) { const k = new THREE.Mesh(new THREE.SphereGeometry(1, 26, 18), SACKM); k.position.set(x * gr, y * gr, z * gr); k.scale.set(a * gr, b * gr, c * gr); g.add(k); }
  const hals = zyl(0.07 * gr, 0.3 * gr, 0.45 * gr, SACKM, 14); hals.position.y = 1.45 * gr; g.add(hals);
  for (const sd of [-1, 1]) { const o = new THREE.Mesh(new THREE.ConeGeometry(0.15 * gr, 0.46 * gr, 10), SACKM); o.position.set(0.14 * sd * gr, 1.76 * gr, 0); o.rotation.z = -0.95 * sd; g.add(o); } return g; };
// Küchen-Treteimer mit überquellendem Sack, Deckel steht offen (Bananenschale, Dose, Papier obendrauf)
const EIMER = S.weg((() => { const g = new THREE.Group(), m = std({ color: "#c9ced6", metalness: 0.55, roughness: 0.32 }); const k = zyl(0.8, 0.72, 1.6, m, 32); k.position.y = 0.8; g.add(k);
  const pe = box(0.55, 0.12, 0.34, std({ color: "#3a3d44" })); pe.position.set(0, 0.12, 0.82); g.add(pe);
  const de = zyl(0.84, 0.84, 0.08, m, 32); de.position.set(0, 1.62 + 0.8, -0.86); de.rotation.x = -1.45; g.add(de);
  const sk = sack(1.05); sk.position.y = 1.05; g.add(sk);
  const ba = new THREE.Group(); for (const sd of [-1, 0, 1]) { const b = zyl(0.07, 0.11, 0.55, std({ color: "#f2c93a", roughness: 0.55 }), 10); b.position.set(0.12 * sd, 0.22, 0); b.rotation.z = 0.7 * sd; ba.add(b); } ba.position.set(-0.45, 2.3, 0.42); ba.rotation.z = 0.3; g.add(ba);
  const do_ = zyl(0.17, 0.17, 0.55, std({ color: "#d8343a", metalness: 0.5, roughness: 0.35 }), 18); do_.position.set(0.5, 2.2, 0.35); do_.rotation.z = -0.6; g.add(do_);
  const pa = box(0.6, 0.06, 0.45, std({ color: "#f4f2ea" })); pa.position.set(0.05, 2.45, 0.2); pa.rotation.set(0.5, 0.3, 0.5); g.add(pa); return g; })());
const SACK = S.weg(sack(1.0));   // den schleppe ich raus
// Mülltonne mit Deckel am Scharnier (hinten oben): userData.deckel(0 = zu … 1 = offen)
const TONNE = S.weg((() => { const g = new THREE.Group(), gr = std({ color: "#33485e", roughness: 0.5 }), dk = std({ color: "#25374a", roughness: 0.45 }); const k = box(2.1, 3.1, 2.1, gr); k.position.y = 1.9; g.add(k);
  for (const x of [-0.7, 0.7]) { const r = zyl(0.32, 0.32, 0.22, std({ color: "#15161a", roughness: 0.6 }), 18); r.rotation.z = Math.PI / 2; r.position.set(x, 0.32, -0.95); g.add(r); }
  const piv = new THREE.Group(); piv.position.set(0, 3.45, -1.08); g.add(piv); const d = box(2.22, 0.2, 2.24, dk); d.position.set(0, 0.1, 1.1); piv.add(d); const gf = box(0.7, 0.14, 0.18, dk); gf.position.set(0, 0.08, 2.24); piv.add(gf);
  const w = box(1.2, 0.5, 0.02, std({ color: "#f4f4f4" })); w.position.set(0, 2.2, 1.06); g.add(w);   // Etikett vorn
  g.userData.deckel = (a) => { piv.rotation.x = -1.95 * a; }; return g; })());
// Plopp-Wolke (wie ein Comic-Puff), einmal pro Verwandlung
const PUFFM = std({ color: "#ffffff", emissive: "#ffffff", emissiveIntensity: 0.35, roughness: 0.95, transparent: true, opacity: 1, depthWrite: false });
const PUFF = S.weg((() => { const g = new THREE.Group(); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; const s = kug(1, PUFFM); s.userData.r = [Math.cos(a), 0.15 + ((i * 5) % 7) / 7, Math.sin(a), 0.45 + 0.25 * ((i * 7) % 3)]; g.add(s); } return g; })());
const puff = (t, t0, p, gr = 1) => { const u = (t - t0) / 0.75; if (u < 0 || u > 1) return; legen(PUFF, p); PUFFM.opacity = 1 - ease(Math.max(0, (u - 0.3) / 0.7));
  PUFF.children.forEach(s => { const [x, y, z, r0] = s.userData.r, r = gr * (0.5 + 1.5 * ease(u)); s.position.set(x * r, (y - 0.5) * 2.6 * gr + 0.5 * u, z * r * 0.45); s.scale.setScalar(gr * r0 * (0.4 + 0.8 * Math.sin(Math.PI * Math.min(1, 0.15 + u * 1.2)))); }); };
// Verwandlung: alte Figur staucht sich (0,14 s), neue schießt gestreckt heraus und federt nach (wie im Vorbild, unter 0,5 s)
const plopp = (t, tp, alt, neu, p, ry, poseAlt, poseNeu) => {
  if (t < tp) { const s = ease(kl((t - tp + 0.14) / 0.14)), b = BASIS.get(alt); stell(alt, p, ry, poseAlt); alt.scale.set(b * (1 + 0.3 * s), b * (1 - 0.32 * s), b); return alt; }
  const u = (t - tp) / 0.5, b = BASIS.get(neu), k = u < 1 ? 0.32 * Math.exp(-4.5 * u) * Math.cos(u * 13) : 0; stell(neu, p, ry, poseNeu); neu.scale.set(b * (1 - 0.45 * k), b * (1 + k), b); return neu; };
const mitte = (f) => f.position.clone().add(V(0, 2.3 * f.scale.y / 0.9, 0));
const tragen = (m, f, re = false, dy = -1.0, vor = 0.15) => legen(m, Fg.handPos(f, re).clone().add(V(0, dy, vor)));
const alter = (t, t0, txt) => { if (t > t0) karte(txt, txt, "gelb"); };

// ---------- Stellen (lokale Küchen-Koordinaten: Theke hinten bei z −4,6, Kühlschrank rechts bei x 4,6) ----------
const P_ICH = KP(-0.35, -1.7), P_MAMA = KP(1.45, -2.0), P_EIMER = KP(3.2, -3.1);
const kuecheMitEimer = () => { kueche(); legen(EIMER, P_EIMER, -0.3); };
const handy = (o = {}) => ({ zielR: "brust", armR: 1.15, handR: "faust", blickY: 0.55, ...o });

// =================== EINSTELLUNGEN ===================
// 0 Hook: mein Gesicht groß, ich zocke am Handy; Mama hinten mit Händen an der Hüfte
sh(E[0] + 0.06, (t, q) => { kuecheMitEimer(); const ta = wz("älter", 0, 0.8) - 0.1;
  stell(ich10, P_ICH, 0.25, handy({ ges: t < ta ? "grinsen" : "verwirrt", blickY: t < ta ? 0.55 : 0, symbol: t > ta + 0.15 ? "?" : undefined }));
  stell(mama, P_MAMA.clone().add(V(0.6, 0, -1.0)), -0.35, { ges: "skeptisch", zielL: "huefte", zielR: "huefte", armL: 0.6, armR: 0.6 });
  nahK(eio(anteil(t, 0, E[0])), ich10, 4.4, 0.55, 0.15, 44, 0.9); });
// 1 Mama: „Bring sofort den Müll raus!“ – zeigt auf den vollen Eimer
sh(E[1] + 0.1, (t, q) => { cut(t, Z[1]); kuecheMitEimer(); stell(mama, P_MAMA, -0.3, { spricht: true, ges: "ernst", armR: 1.6, handR: "zeigen", zielR: P_EIMER.clone().add(V(-0.3, 2.9, 0.6)), zielL: "huefte", armL: 0.6 });
  stell(ich10, P_ICH, 0.35, handy({ ges: "grinsen" }));
  kamera.fahrt(eio(anteil(t, Z[1], E[1] + 0.1)), KC(1.9, 4.1, 3.4), KC(1.95, 3.9, 2.9), KC(2.2, 2.9, -2.2), KC(2.2, 2.85, -2.2), 50); });
// 2 „Ich sag: Gleich!“ – Zack: dreißig (Plopp, Bart, Kinderklamotten)
sh(E[2] + 0.22, (t, q) => { cut(t, Z[2]); kuecheMitEimer(); const tp = wz("zack", 2, 0.5) - 0.05, td = wz("dreißig", 2, 0.8);
  const f = plopp(t, tp, ich10, ich30, P_ICH, 0.3, handy({ spricht: true, ges: "genervt" }), { ges: t > td - 0.15 ? "geschockt" : "staunen", armL: 1.4, armR: 1.3, handL: "offen", handR: "faust", blickY: 0.4 });
  puff(t, tp, mitte(f), 1.25); alter(t, tp + 0.25, "30 JAHRE");
  stell(mama, P_MAMA, -0.3, { ges: t > tp + 0.2 ? "geschockt" : "genervt", zielL: "huefte", zielR: t > tp + 0.2 ? "wange" : "huefte", armL: 0.6, armR: 1.4 });
  kamera.fahrt(eio(anteil(t, Z[2], E[2] + 0.22)), KC(0.55, 3.6, 4.4), KC(0.55, 3.55, 4.15), KC(0.55, 3.35, -2.0), KC(0.55, 3.35, -2.0), 64); });
// 3 Mama: „Müll! Jetzt!“ (wütend) – ich (30) zocke weiter
sh(E[3] + 0.1, (t, q) => { cut(t, Z[3]); kuecheMitEimer(); stell(mama, P_MAMA, -0.4, { spricht: true, ges: "wuetend", symbol: "wut", armR: 1.7, handR: "zeigen", zielR: P_EIMER.clone().add(V(-0.3, 2.9, 0.6)), zielL: "huefte", armL: 0.6 });
  stell(ich30, P_ICH, 0.3, handy({ ges: "genervt" }));
  kamera.fahrt(eio(anteil(t, Z[3], E[3] + 0.1)), KC(0.6, 3.7, 4.4), KC(0.62, 3.65, 4.1), KC(0.6, 3.4, -2.0), KC(0.62, 3.4, -2.0), 64); });
// 4 ich (30): „Jaja, gleich!“ → Plopp → fünfzig (nah)
sh(Z[5] + 0.85, (t, q) => { cut(t, Z[4]); kuecheMitEimer(); const tp = E[4] + 0.08;
  const f = plopp(t, tp, ich30, ich50, P_ICH, 0.3, handy({ spricht: true, ges: "genervt", armL: 1.3, handL: "offen" }), { ges: "geschockt", armL: 1.2, armR: 1.2, handL: "offen", handR: "offen" });
  puff(t, tp, mitte(f), 1.3); alter(t, tp + 0.25, "50 JAHRE");
  kamera.fahrt(eio(anteil(t, Z[4], Z[5] + 0.85)), KC(0.0, 4.7, 2.7), KC(-0.02, 4.65, 2.4), KC(-0.3, 4.5, -1.7), KC(-0.3, 4.45, -1.7), 46); });
// 5 Fünfzig: graue Haare (Hand an den Kopf), Rücken kaputt (Hand ans Kreuz, krumm)
sh(E[5] + 0.18, (t, q) => { cut(t, Z[5] + 0.85); kuecheMitEimer(); const tr = wz("rücken", 5, 0.6) - 0.05, r = ease(anteil(t, tr, tr + 0.25));
  stell(ich50, P_ICH, 0.3, { ges: t < tr ? "staunen" : "anstrengung", zielL: t < tr ? "stirn" : "huefte", armL: 1.5, handL: "offen", zielR: t > tr ? "huefte" : undefined, armR: 0.5, neig: 0.22 * r, symbol: t > tr + 0.1 && t < tr + 0.9 ? "!!" : undefined });
  stell(mama, P_MAMA, -0.3, { ges: "geschockt", zielL: "wange", zielR: "wange", armL: 1.4, armR: 1.4 }); alter(t, 0, "50 JAHRE");
  kamera.fahrt(eio(anteil(t, Z[5] + 0.85, E[5] + 0.18)), KC(0.55, 3.6, 4.4), KC(0.58, 3.55, 4.15), KC(0.55, 3.35, -2.0), KC(0.58, 3.35, -2.0), 64); });
// 6 + 7 „Gleich, Mama …“ (Opa-Stimme) → Plopp → siebzig; Mama ist jetzt jünger als ich
sh(E[7] + 0.2, (t, q) => { cut(t, Z[6]); kuecheMitEimer(); const tp = E[6] + 0.12, tj = wz("jünger", 7, 0.55) - 0.3;
  const f = plopp(t, tp, ich50, ich70, P_ICH, 0.35, { spricht: true, ges: "muede", zielL: "huefte", armL: 1.5, handL: "offen", neig: 0.2 }, { ges: t < tj ? "geschockt" : "muede", armR: 0.85, handR: "faust", neig: 0.3, zielL: "huefte", armL: 1.4, handL: "offen" });
  puff(t, tp, mitte(f), 1.3); alter(t, tp + 0.4, "70 JAHRE");
  stell(mama, P_MAMA, -0.35, { ges: t < tp + 0.2 ? "genervt" : t < tj ? "geschockt" : "verwirrt", symbol: t > tj ? "?" : undefined, zielL: t > tp + 0.2 ? "mund" : "huefte", zielR: "huefte", armL: 1.3, armR: 0.6, handL: "offen" });
  kamera.fahrt(eio(anteil(t, Z[6], E[7] + 0.2)), KC(0.55, 3.65, 4.4), KC(0.55, 3.5, 3.85), KC(0.55, 3.4, -2.0), KC(0.55, 3.35, -2.0), 64); });
// 8 „Aber noch ein einziges Gleich …“: Hand vor den Mund, Schweiß (nah, langsam näher)
sh(E[8] + 0.25, (t, q) => { cut(t, Z[8]); kuecheMitEimer(); const tg = wz("gleich", 8, 0.45) - 0.2, m = ease(anteil(t, tg, tg + 0.25));
  stell(ich70, P_ICH, 0.35, { ges: t < tg ? "nervoes" : "angst", symbol: "schweiss", zielL: m > 0.5 ? "mund" : "huefte", armL: 1.4 + 0.2 * m, handL: "offen", armR: 0.85, handR: "faust", neig: 0.3 });
  nahK(eio(anteil(t, Z[8], E[8] + 0.25)), ich70, 4.6, 0.4, -0.1, 42, 1.3); });
// ---------- draußen (VOR: x vom Haus zur Straße, z entlang der Hauswand; Weg bei z ≈ 0,9, Bürgersteig ab x ≈ 10,5) ----------
const WEG0 = VOR(1.8, 0, 0.9), WEG1 = VOR(8.0, 0, 0.9), P_TONNE = VOR(9.9, 0, -1.7), P_ALT = VOR(8.6, 0, 0.1), RX = S.richt(VOR(0, 0, 0), VOR(1, 0, 0));
const gehAlt = (s) => WEG0.clone().lerp(WEG1, s); const sAlt = (t) => 0.58 * anteil(t, Z[9] - 0.2, Z[9] + 5.3);
const KAM9 = VOR(15.2, 3.3, 3.0);
const K10 = VOR(15.2, 4.3, 3.1);
const tonne = (d = 0) => { legen(TONNE, P_TONNE, S.richt(P_TONNE, K10)); TONNE.userData.deckel(d); };
// Sack am Boden neben mir, die linke Hand hält den Knoten (schleifen)
const schleppen = (f, p, ziel, t) => { const r = S.richt(p, ziel), seite = V(Math.cos(r), 0, -Math.sin(r)), pb = p.clone().add(seite.multiplyScalar(-1.05)).add(V(Math.sin(r) * -0.55, 0.02, Math.cos(r) * -0.55)); legen(SACK, pb, r, 0, 0.12 + 0.05 * Math.sin(t * 4.4)); return pb.clone().add(V(0, 1.72, 0)); };
// 9a Draußen: ich schleppe den Sack den Weg runter, ganz langsam; Mama schaut aus der Tür
sh(Z[9] + 3.75, (t, q) => { cut(t, Z[9]); draussen(); tonne(); const p = gehAlt(sAlt(t)), hz = schleppen(ich70, p, KAM9, t);
  stell(ich70, p, S.richt(p, KAM9), { ges: "anstrengung", lauf: 0.35, phase: (t - Z[9]) * 2.2, neig: 0.32, armR: 0.85, handR: "faust", zielL: hz, armL: 0.6, handL: "faust" });
  stell(mama, VOR(0.8, 0, 3.0), S.richt(VOR(0.8, 0, 3.0), KAM9), { ges: "staunen", zielL: "mund", armL: 1.3, handL: "offen", zielR: "huefte", armR: 0.6 });
  kamera.fahrt(eio(anteil(t, Z[9], Z[9] + 3.75)), KAM9, VOR(14.6, 3.2, 2.8), VOR(3.4, 2.8, 1.6), VOR(4.4, 2.7, 1.4), 44); });
// 9b „Sogar eine Schnecke überholt mich“: Turbo zischt bodennah vorbei, ich im Hintergrund
sh(E[9] + 0.05, (t, q) => { cut(t, Z[9] + 3.75); draussen(); tonne(); const p = gehAlt(sAlt(t)), C = p.clone().add(VOR(0.8, 1.35, -7.4)).sub(VOR(0, 0, 0)), hz = schleppen(ich70, p, C, t);
  stell(ich70, p, RX, { ges: t > wz("überholt", 9, 0.6) ? "geschockt" : "anstrengung", lauf: 0.35, phase: (t - Z[9]) * 2.2, neig: 0.32, armR: 0.85, handR: "faust", zielL: hz, armL: 0.6, handL: "faust" });
  const ts = Z[9] + 3.75, u = kl((t - ts) / 1.5), tp = p.clone().add(VOR(-3.8 + 8.0 * u, 0, -1.4)).sub(VOR(0, 0, 0)); stell(turbo, tp, RX, { ges: "begeistert", kipp: -0.12 });
  const Z0 = p.clone().add(VOR(0.5, 2.1, -0.6)).sub(VOR(0, 0, 0)); kamera.fahrt(0, C, C, Z0, Z0, 54); });
// 10a „Deckel zu“: Deckel knallt auf den Sack
sh(Z[10] + 0.75, (t, q) => { cut(t, E[9] + 0.05); draussen(); const td = wz("zu", 10, 0.4) - 0.22, d = t < td ? 1 : 1 - ease(kl((t - td) / 0.2)); tonne(d);
  stell(ich70, P_ALT, S.richt(P_ALT, K10) + 0.5, { ges: "anstrengung", neig: 0.3, armR: 0.85, handR: "faust", armL: 2.0, handL: "offen", zielL: TONNE.localToWorld(V(-0.7, 3.5 + 1.6 * d, 1.0 - 0.9 * d)) });
  kamera.fahrt(0, K10, K10, VOR(9.3, 2.7, -0.7), VOR(9.3, 2.7, -0.7), 52); });
// 10b Plopp → wieder zehn: nur die Beine (alte Beine mit Stock → rote Turnschuhe), der Bart kommt erst in 11
const K10b = VOR(11.6, 0.42, 1.3);
sh(Z[11] - 0.12, (t, q) => { cut(t, Z[10] + 0.75); draussen(); tonne(); const tp = Z[10] + 0.95, th = wz("zehn", 10, 0.5) - 0.1, ry = S.richt(P_ALT, K10b);
  const f = plopp(t, tp, ich70, ichBart, P_ALT, ry, { ges: "anstrengung", neig: 0.3, armR: 0.85, handR: "faust" }, { ges: "begeistert", armL: 2.4, armR: 2.4, handL: "faust", handR: "faust", huepf: t > th ? 0.6 * Math.max(0, Math.sin((t - th) * 9)) * kl(1.2 - (t - th)) : 0 });
  puff(t, tp, P_ALT.clone().add(V(0, 1.1, 0)), 1.1);
  alter(t, tp + 0.3, "10 JAHRE"); kamera.fahrt(0, K10b, K10b, P_ALT.clone().add(V(0, 0.36, 0)), P_ALT.clone().add(V(0, 0.36, 0)), 36); });
// 11 Pointe: Nur der Bart ist geblieben (nah, von der Hausseite; hinten auf dem Bürgersteig lachen Amira und der Postbote)
sh(DAUER + 5, (t, q) => { cut(t, Z[11] - 0.12); draussen(); tonne(); const tb = wz("bart", 11, 0.4), KH = VOR(4.2, 0, 1.0);
  stell(ichBart, P_ALT, S.richt(P_ALT, VOR(4.5, 0, 0.05)), { ges: t < tb + 0.4 ? "geschockt" : "peinlich", zielR: "kinn", armR: 1.5, handR: "offen", armL: 0.5, blickY: 0.5 });
  const pa = VOR(15.5, 0, 2.6), pp = VOR(16.6, 0, 4.9); stell(amira, pa, S.richt(pa, P_ALT), { ges: "lachen", zielL: "huefte", armL: 0.6, armR: 2.2, handR: "zeigen", huepf: 0.12 * Math.abs(Math.sin(t * 9)) });
  stell(post, pp, S.richt(pp, P_ALT), { ges: "staunen", zielL: "mund", armL: 1.3, handL: "offen" });
  const q11 = eio(anteil(t, Z[11] - 0.12, DAUER)), k = S.kopf(ichBart), d = (x, y, z) => k.clone().add(VOR(x, y, z).sub(VOR(0, 0, 0))); kamera.fahrt(q11, d(-4.3, 0.35, -0.35), d(-3.7, 0.3, -0.3), d(0, -0.45, 0.45), d(0, -0.45, 0.42), 48); });

const TEILE = [EIMER, SACK, TONNE, PUFF];
B.start({ nach: () => { S.nach(); }, grund: (t) => { S.grund(t); Wt.boden.visible = true; TEILE.forEach(o => { o.visible = false; }); ALLE.forEach(f => f.scale.setScalar(BASIS.get(f))); } });
