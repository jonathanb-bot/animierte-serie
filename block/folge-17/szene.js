// Folge 17 „Der Tunnel“ – reine Geschichts-Folge (Test, Jonathan 15.12.; Vorgabe taeglich/analyse/vorgabe-2026-12-16-tunnel.md, #51/#52).
// 1966 bei Cu Chi: Ich (8) werde in der Dämmerung von Soldaten gesucht (nur Stiefel, Rufe, Taschenlampen, Hund, Hubschrauber in der Ferne –
// keine Waffen im Bild, keine Gewalt, keine Abzeichen), springe zwischen die Büsche, finde eine getarnte Holzklappe, krieche hinein.
// Querschnitt (SCHNITT_CUCHI): Stiefel direkt über mir, enger Gang, drei Etagen bis 10 m, Schlafraum/Brunnen/Krankenzimmer, Küche ohne Rauch
// (Kanal, weit weg wie Nebel), Luftloch unter einem Termitenhügel, über 200 km. Hund bellt, Licht durch die Ritzen der Klappe. Eine Frau, die
// hier unten lebt, führt mich in Etage 3 zum gefluteten Gang → Wasserschacht → Saigon-Fluss. Twist: 60 Jahre später – ich bin Opa, der Tunnel
// ist ein Museum, Touristen kriechen hindurch (für sie verbreitert). Neue Bibliothek: dschungel.js (DSCHUNGEL), tunnel.js SCHNITT_CUCHI,
// O.termitenhuegel, O.hubschrauber, O.stelzenhuette. Realismus (#46): Figuren im Loch stehen in der Lochmitte, Kopf im Fluss über dem Wasser.
import * as B from "../folge.js";
import * as O from "../objekte.js";
import * as TU from "../tunnel.js";
import { DSCHUNGEL } from "../dschungel.js";
const { V, sh, licht, kamera, Fg, Al, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
const EN = { acht: "eight", näher: "closer", busch: "bush", leere: "nothing", loch: "hole", holzklappe: "trapdoor", stiefel: "boots", gebaut: "built", führt: "lead",
  kriechen: "crawl", zehn: "ten", etagen: "levels", brunnen: "well", krankenzimmer: "hospital", küche: "kitchen", rauch: "smoke", weit: "far", morgennebel: "fog",
  termitenhügel: "termite", zweihundert: "two", stadt: "city", hund: "dog", licht: "light", hand: "hand", wochen: "weeks", schnell: "quick", wasser: "water",
  fluss: "river", tauchen: "dive", saigon: "saigon", lichter: "lights", sechzig: "sixty", museum: "museum", breiter: "wider" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { return B.F.Z[i] + 0.4 * (B.F.E[i] - B.F.Z[i]); } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en }), einheit: "", farbe }; };
const GOLD = "#ffd23a", ROT = "#ff5a4a";
const FONT = (px) => `900 ${px}px 'Inter Display', Inter, sans-serif`;
const THREE = B.THREE;

// ---- Figuren ----
const S = { struktur: true };
const ich = Fg.figur({ haut: "#e0b088", hemd: "#e8dcc0", hose: "#3a3a30", schuhe: "#3a2a1a", haare: "#1a1410", frisur: "strubbel", skala: 0.78, ...S });
const FRAU = Fg.figur({ haut: "#d8a878", hemd: "#2a3a5a", hose: "#1e1e24", haare: "#141010", frisur: "zopf", skala: 0.98, ...S });
{ const hut = O.strohhut(); hut.position.set(0, 1.28, 0); hut.scale.setScalar(1.05); FRAU.userData.kopfG.add(hut); }
const opa = Fg.figur({ haut: "#e0b088", hemd: "#f4f0e8", jacke: "#6a7a5a", hose: "#5a5048", haare: "#e8e8e8", frisur: "kurz", brille: true, skala: 1.0, ...S });
const enkel = Fg.figur({ haut: "#e0b088", hemd: "#e8a020", hose: "#2a3a5a", schuhe: "#e8e8e8", haare: "#1a1410", frisur: "strubbel", skala: 0.72, ...S });
const SOLDAT = { haut: "#e8c0a0", hemd: "#4e5a3c", hose: "#434c34", schuhe: "#2a2418", haare: "#3a2a1a", helm: "#4a5638", skala: 1.05, ...S };
const SOLD = [0, 1, 2, 3].map(i => Fg.figur({ ...SOLDAT, haut: ["#e8c0a0", "#c89068", "#f0c8a8", "#a8704a"][i] }));
const BAUER = [["#3a4a6a", "#2a2a30"], ["#6a5a3a", "#3a3428"], ["#4a5a48", "#2e3028"]].map(([h, ho]) => { const f = Fg.figur({ haut: "#d8a878", hemd: h, hose: ho, haare: "#1a1410", frisur: "kurz", skala: 0.95, ...S });
  const hut = O.strohhut(); hut.position.set(0, 1.28, 0); hut.scale.setScalar(1.05); f.userData.kopfG.add(hut); return f; });
const TOUR = [["#e85a7a", "#2a5ad8"], ["#4ab0e0", "#3a3a40"], ["#f0c040", "#5a4a3a"], ["#7ac87a", "#2a2a30"]].map(([h, ho], i) => Fg.figur({ haut: ["#f0c8a8", "#c89068", "#e8b890", "#f4d0b0"][i], hemd: h, hose: ho,
  haare: ["#7a3a1a", "#1a1410", "#e8c870", "#3a2414"][i], frisur: ["zopf", "kurz", "dutt", "kurz"][i], muetze: i === 1 ? "#e83a3a" : undefined, skala: 1.0, ...S }));
const ALLE_F = [ich, FRAU, opa, enkel, ...SOLD, ...BAUER, ...TOUR];

// ---- Orte und Licht ----
const D = DSCHUNGEL, DP = D.pos, CU = TU.SCHNITT_CUCHI, CP = CU.pos; const [L1, L2, L3] = CU.ETAGE;
const LUKE = DP(D.LUKE.x, 0, D.LUKE.z);
const daemmerung = (st = 1) => { Wt.U.uTag.value = 0.35; Wt.U.uAbend.value = 1; Wt.U.uWolken.value = 0; Wt.hemi.intensity = 0.75 * st; Wt.hemi.color.set("#a8b0e0"); Wt.hemi.groundColor.set("#2a3020"); };
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const nacht = () => { Wt.U.uTag.value = 0; Wt.U.uWolken.value = 0; Wt.hemi.intensity = 0.6; Wt.hemi.color.set("#6a7ac0"); Wt.hemi.groundColor.set("#1a2018"); };
const abendLicht = () => licht(1.1, "#ffb88a", 0.9, "#8aa0ff");
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const unten = () => { Wt.U.uTag.value = 0.35; Wt.U.uAbend.value = 1; Wt.hemi.intensity = 0.95; Wt.hemi.color.set("#e0b890"); Wt.hemi.groundColor.set("#5a3a22"); };   // Querschnitt: warm
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = Math.max(Wt.grade.uniforms.uWisch.value, B.wisch(t, Z[i] - 0.06 + d)); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;
const redet = (t, ges = "froh") => (Fg.mund(t) === "reden" ? "reden" : ges);
const kriechen = (f, p, ry, t, ges = "angst") => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0);
  Fg.pose(f, { liegen: -1, lauf: 1, phase: t * 7, armL: 2.6 + 0.35 * Math.sin(t * 7), armR: 2.6 - 0.35 * Math.sin(t * 7), ges, kopfNeig: -0.5 }); };

// ---- Requisiten ----
// Taschenlampen der Soldaten: kleine Lampe in der Hand + sichtbarer Lichtkegel
const LAMPE = SOLD.map(() => { const g = new THREE.Group(); const k = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.09, 0.55, 10), new THREE.MeshStandardMaterial({ color: "#2a2a2a", roughness: 0.5 }));
  k.rotation.x = Math.PI / 2; g.add(k); const gl = new THREE.Mesh(new THREE.CircleGeometry(0.11, 12), new THREE.MeshBasicMaterial({ color: new THREE.Color(3, 2.8, 2.2) })); gl.position.z = 0.28; g.add(gl); Wt.scene.add(g); return g; });
const KEGEL = SOLD.map(() => Wt.kegel("#fff0c8", 0.32, 30, 3.6));
const SPALT = Wt.kegel("#fff4d0", 0.45, 12, 1.2);   // Licht durch die Ritzen der Klappe
const lampe = (i, ziel) => { const f = SOLD[i]; f.updateMatrixWorld(true); const h = Fg.handPos(f, true); LAMPE[i].visible = true; LAMPE[i].position.copy(h); LAMPE[i].lookAt(ziel); KEGEL[i].visible = true; KEGEL[i].userData.richte(h, ziel); };
// Soldat: geht mit Lampe vor sich (rechter Arm vorn), kein Gewehr, keine Abzeichen
const soldat = (i, p, ry, t, ziel, lauf = 1) => { stellen(SOLD[i], p, ry, { lauf, phase: t * 5 + i * 1.7, armR: 1.25, armL: 0.25 * lauf, ges: "ernst" }); lampe(i, ziel); };
const hund = O.hund({ fell: "#5a4a3a", groesse: 0.85 }); Wt.scene.add(hund);
const heli = O.hubschrauber(); heli.scale.setScalar(1.2); Wt.scene.add(heli);
const heliFlug = (t, p) => { heli.visible = true; heli.position.copy(p); heli.rotation.set(0.08, 0.9, 0); heli.userData.rotor.rotation.y = t * 2.6; heli.userData.heck.rotation.x = t * 3.1; };
const SCHILD = Al.leinwand(3.4, 1.9); Wt.scene.add(SCHILD);
const PFOSTEN = new THREE.Mesh(new THREE.BoxGeometry(0.18, 3.0, 0.18), new THREE.MeshStandardMaterial({ color: "#6a4a2a", roughness: 0.8 })); Wt.scene.add(PFOSTEN);
const schild = (p, ry, zeilen, bg = "#f4ecd8", fg = "#8a2a1a") => { PFOSTEN.visible = true; PFOSTEN.position.set(p.x, p.y + 1.5, p.z); PFOSTEN.rotation.set(0, ry, 0); SCHILD.visible = true; SCHILD.position.set(p.x, p.y + 3.6, p.z); SCHILD.rotation.set(0, ry, 0);
  SCHILD.translateZ(0.12); Al.schreibe(SCHILD, zeilen, { bg, fg, font: FONT(130) }); };
const KORDEL = [O.absperrung({ breite: 4 }), O.absperrung({ breite: 4 })]; KORDEL.forEach(k => Wt.scene.add(k));
// Wasserring, wo ich auftauche, und Luftblasen im Wasserschacht
const RING = new THREE.Mesh(new THREE.TorusGeometry(1.0, 0.07, 8, 40), new THREE.MeshBasicMaterial({ color: "#c8e0f0", transparent: true, opacity: 0.7 })); RING.rotation.x = Math.PI / 2; Wt.scene.add(RING);
const BN = 18; const BLASEN = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 10, 8), new THREE.MeshStandardMaterial({ color: "#e0f0ff", roughness: 0.1, transparent: true, opacity: 0.75 }), BN); BLASEN.frustumCulled = false; BLASEN.renderOrder = 3; Wt.scene.add(BLASEN);
const blasen = (t, an, x, y0, y1) => { const m = new THREE.Matrix4(); for (let i = 0; i < BN; i++) { if (!an) { m.makeScale(0, 0, 0); } else { const f = (t * 0.45 + i / BN) % 1; const s = 0.12 + 0.1 * ((i * 7) % 5) / 5;
  m.makeScale(s, s, s); m.setPosition(x + 0.7 * Math.sin(i * 2.3 + t * 2), y0 + (y1 - y0) * f, -3.4 + 0.6 * Math.cos(i * 1.7)); } BLASEN.setMatrixAt(i, m); } BLASEN.instanceMatrix.needsUpdate = true; BLASEN.visible = an; };
// Rauch durch den Kanal (wie b16, gleiche Lage im Querschnitt)
const RN = 30; const RAUCHK = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 12, 8), new THREE.MeshStandardMaterial({ color: "#c8c8cc", roughness: 1, transparent: true, opacity: 0.85, depthWrite: false }), RN); RAUCHK.frustumCulled = false; Wt.scene.add(RAUCHK);
const RPFAD = [[16.5, -10.5, -3.6], [17.6, -9.6, -4.4], [20.8, -6.6, -4.6], [26, -6.5, -3.8], [33, -6.5, -3.8], [39.5, -6.5, -3.8], [39.5, -3, -3.8], [39.5, -0.2, -3.6], [39.5, 2.2, -3.6]].map(([x, y, z]) => CP(x, y, z));
const pfadPunkt = (s) => { const n = RPFAD.length - 1, f = kl(s) * n, i = Math.min(n - 1, Math.floor(f)); return RPFAD[i].clone().lerp(RPFAD[i + 1], f - i); };
const kanalRauch = (t, an) => { const m = new THREE.Matrix4(); for (let i = 0; i < RN; i++) { const s = (t * 0.11 + i / RN) % 1; if (!an) { m.makeScale(0, 0, 0); } else { const p = pfadPunkt(s); const sc = s > 0.86 ? 0.45 + (s - 0.86) * 9 : 0.42 + 0.05 * Math.sin(i); m.makeScale(sc, sc, sc); m.setPosition(p.x, p.y, p.z); } RAUCHK.setMatrixAt(i, m); } RAUCHK.instanceMatrix.needsUpdate = true; RAUCHK.visible = an; };
// Querschnitt: Kamera vor der Schnittfläche (z > 0) und niedrig halten (TU-Regel)
const schnittBild = (t) => { unten(); CU.flammen(t); };

// =================== Einstellungen ===================
// 0 Hook: Dämmerung, ich renne auf dem Pfad auf die Kamera zu, hinten Taschenlampen-Kegel und ein Hubschrauber über den Palmen. „1966 · CỦ CHI“
sh(E[0] + 0.06, (t, q) => { daemmerung(); const z = -10 + 3.4 * (t - Z[0]); const ip = DP(0.4, 0.06, z);
  stellen(ich, ip, 0, { renn: 1, phase: t * 9, ges: "angst" });
  for (let i = 0; i < 3; i++) { const sz = -40 + 2.4 * (t - Z[0]) - i * 2.5; soldat(i, DP(-1.6 + i * 1.6, 0.06, sz), 0, t, DP(-1 + i * 1.2 + 1.5 * Math.sin(t * 1.3 + i), 0, sz + 13)); }
  heliFlug(t, DP(-26 + 2 * (t - Z[0]), 34, -95));
  kamera.fahrt(q, DP(2.2, 3.0, z + 9.5), DP(2.0, 2.8, z + 9.0), DP(0.2, 2.2, z - 6), DP(0.2, 2.2, z - 6), 54);
  karte("1966 · CỦ CHI, VIETNAM", "1966 · CU CHI, VIETNAM", "gelb"); abendLicht(); Z_.vignette = 0.5; });
// 1 Stiefel, Rufe, Taschenlampen: tiefe Kamera, drei Soldaten kommen den Pfad entlang, Kegel suchen den Boden ab
sh(E[1] + 0.06, (t, q) => { daemmerung(0.9); const tn = wz("näher", 1);
  for (let i = 0; i < 3; i++) { const sz = -24 + 2.0 * (t - Z[1]) - (i === 1 ? 2 : 0); soldat(i, DP(-2.2 + i * 2.2, 0.06, sz), 0.05 * (i - 1), t, DP(-3 + i * 3 + 2 * Math.sin(t * 1.5 + i * 2), 0, sz + 10)); }
  const zv = -24 + 2.0 * (t - Z[1]);
  kamera.fahrt(q, DP(1.6, 0.9, zv + 9.5), DP(1.4, 0.8, zv + 7.5), DP(0, 1.6, zv), DP(0, 1.8, zv), 58);
  if (t > tn - 0.3) karte("SIE KOMMEN NÄHER", "THEY'RE GETTING CLOSER", "rot"); abendLicht(); Z_.vignette = 0.6; wisch(t, 1); });
// 2 Ich springe zwischen die Büsche (Lücke im Ring zum Pfad), knie an der Lichtung, die Hand greift ins Laub
sh(E[2] + 0.06, (t, q) => { daemmerung(0.9); const tl = wz("leere", 2); const D0 = DP(0.2, 0.06, -4.0), D1 = DP(3.9, 0.06, -4.0);
  if (t < tl - 0.5) { const qq = B.easeIO(kl((t - Z[2]) / (tl - 0.5 - Z[2]))); const p = D0.clone().lerp(D1, qq); p.y += 1.2 * Math.sin(Math.PI * kl((qq - 0.2) / 0.6));
    stellen(ich, p, Math.PI / 2, { renn: 1 - qq, phase: t * 9, ges: "angst", armL: 1.4 * qq, armR: 1.4 * qq });
    kamera.fahrt(qq, DP(-6.5, 3.3, -1.0), DP(-5.6, 3.2, -1.4), DP(4, 1.8, -4), DP(5.5, 1.5, -4), 52); }
  else { stellen(ich, D1, Math.PI / 2, { sitz: 0.7, neig: 0.3, ges: t > tl - 0.2 ? "staunen" : "angst", armR: 1.1, armL: 0.3, kopfNeig: 0.05 });
    const qq = kl((t - tl + 0.5) / (E[2] - tl + 0.5)); kamera.fahrt(qq, DP(4.4, 7.8, 3.6), DP(4.7, 7.5, 3.2), DP(5.8, 0.8, -4.2), DP(6.0, 0.6, -4.2), 50); }
  soldat(0, DP(-0.6, 0.06, -22 + 1.5 * (t - Z[2])), 0, t, DP(1.5, 0, -10)); abendLicht(); Z_.vignette = 0.55; wisch(t, 2); });
// 3 Unter den Blättern: die Klappe hebt sich ein Stück, darunter ein dunkles Loch. Karte „GETARNT“
sh(E[3] + 0.06, (t, q) => { daemmerung(0.9); const th = wz("holzklappe", 3); const o = 0.5 * B.easeIO(kl((t - th + 0.6) / 0.8));
  D.luke.userData.setze(o); D.luke.userData.glut(0);
  stellen(ich, DP(3.9, 0.06, -4.0), Math.PI / 2, { sitz: 0.7, neig: 0.3, ges: o > 0.2 ? "staunen" : "angst", armR: 1.1 + 0.5 * o, armL: 0.3, kopfNeig: 0.05 });
  kamera.fahrt(q, DP(4.6, 7.6, 3.4), DP(4.9, 7.3, 3.0), DP(6.0, 0.6, -4.2), DP(6.2, 0.5, -4.2), 50);
  if (t > wz("loch", 3) - 0.3) karte("GETARNT", "HIDDEN", "gelb"); abendLicht(); Z_.vignette = 0.55; wisch(t, 3); });
// 4 Ich steige hinein, ziehe die Klappe zu (Lochmitte) → Querschnitt: ich auf der Leiter, oben stehen Stiefel direkt auf der Klappe
sh(E[4] + 0.06, (t, q) => { const ts = wz("stiefel", 4);
  if (t < ts - 0.7) { daemmerung(0.9); const qq = kl((t - Z[4]) / (ts - 0.7 - Z[4])); D.luke.userData.setze(qq < 0.5 ? 0.95 : 0.95 * (1 - (qq - 0.5) / 0.5)); D.luke.userData.glut(0);
    stellen(ich, LUKE.clone().add(V(0, -0.4 - 2.6 * kl(qq / 0.55), 0)), -Math.PI / 2, { ges: "angst", armL: 2.6, armR: 2.6 });
    kamera.fahrt(qq, DP(6.0, 8.0, 3.2), DP(6.2, 7.7, 2.8), DP(7, 0.8, -4.2), DP(7, 0.5, -4.2), 50); abendLicht(); Z_.vignette = 0.55; }
  else { schnittBild(t); CU.luke.userData.setze(0); const qq = kl((t - ts + 0.7) / (E[4] - ts + 0.7));
    stellen(ich, CP(-6.25, -4.2, -2.4), 0, { ges: "angst", armL: 2.2, armR: 2.2, kopfNeig: -0.35 });
    for (let i = 0; i < 2; i++) soldat(i, CP(-7.4 + i * 2.4, 0.04 + 0.14, -3.6 + 0.4 * i), 0.4 - 0.9 * i, t, CP(-12 + 18 * i, 0, 4), 0.25);
    kamera.fahrt(qq, CP(-3.2, -2.2, 13), CP(-3.6, -2.0, 12), CP(-6.25, -1.6, -3.5), CP(-6.25, -1.5, -3.5), 52);
    if (t > ts - 0.3) karte("STIEFEL ÜBER MIR", "BOOTS ABOVE ME", "rot"); licht(1.0, "#ffd0a0", 0.8, "#8aa0ff"); Z_.vignette = 0.6; }
  wisch(t, 4); wisch(t, 4, ts - 0.7 - Z[4] + 0.06); });
// 5 Unten im Gang: ich schaue in die Dunkelheit, Fragezeichen über mir. „WER? WOHIN?“
sh(E[5] + 0.06, (t, q) => { schnittBild(t); const ip = CP(-3.6, L1, -3.4);
  stellen(ich, ip, -Math.PI / 2 + 0.5, { ges: "staunen", armL: 0.4, armR: 0.4 }); Al.kopfzahl(ich, "?", { farbe: GOLD, groesse: 0.8, hoehe: 2.0 });
  kamera.fahrt(q, CP(1.8, -9.0, 9.5), CP(1.2, -9.2, 8.5), CP(-6, -10.2, -3.4), CP(-6.5, -10.2, -3.4), 50);
  if (t > wz("führt", 5) - 0.4) karte("WOHIN?", "WHERE TO?", "gelb"); else if (t > wz("gebaut", 5) - 0.3) karte("WER?", "WHO?", "gelb");
  licht(0.9, "#ffc890", 0.6, "#ffd0a0"); Z_.vignette = 0.55; wisch(t, 5); });
// 6 Kriechen: Etage 1 (eng), dann Etage 3 – Kamera fährt nach unten, Karte „10 M TIEF“
sh(E[6] + 0.06, (t, q) => { schnittBild(t); const tt = wz("tiefer", 6) - 0.2, tz = wz("zehn", 6);
  if (t < tt) { const x = -4.2 + 2.0 * (t - Z[6]); kriechen(ich, CP(Math.min(x, 2.4), L1 + 0.55, -3.4), Math.PI / 2, t);
    kamera.fahrt(kl((t - Z[6]) / (tt - Z[6])), CP(x - 0.6, -9.6, 8.5), CP(x + 0.4, -9.7, 8.0), CP(x + 1.2, -10.8, -3.4), CP(x + 1.8, -10.8, -3.4), 50); }
  else { const x = 0.5 + 1.6 * (t - tt); kriechen(ich, CP(Math.min(x, 8.0), L3 + 0.55, -3.4), Math.PI / 2, t);
    const qq = B.easeIO(kl((t - tt) / 1.4)); B.blick(CP(x - 2 + 4 * qq, -12 - 14 * qq, 26 - 10 * qq), CP(x + 1, -14 - 14 * qq, -3.4)); Wt.cam.fov = 56; }
  if (t > tz - 0.3) karte("10 M TIEF", "10 M DEEP", "rot"); licht(0.9, "#ffc890", 0.6, "#ffd0a0"); Z_.vignette = 0.5; wisch(t, 6); wisch(t, 6, tt - Z[6] + 0.06); });
// 7 Drei Etagen: Totale, dann Schlafraum (jemand schläft), Brunnen, Krankenzimmer
sh(E[7] + 0.06, (t, q) => { schnittBild(t);
  stellen(BAUER[0], CP(-18.6, L1 + 0.45, -3.6), Math.PI / 2, { liegen: 1, ges: "muede" });
  stellen(BAUER[1], CP(11.4, L2, -2.6), Math.PI / 2, { ges: "froh", armR: 1.4 + 0.3 * Math.sin(t * 3), armL: 1.2 });
  stellen(BAUER[2], CP(-15.0, L2, -2.6), -Math.PI / 2 + 0.5, { ges: "ernst", armR: 0.8, armL: 0.3 });
  const t1 = wz("schlafräume", 7), t2 = wz("brunnen", 7), t3 = wz("krankenzimmer", 7);
  const P = [[CP(-2, -12, 62), CP(-3, -18, 0)], [CP(-2, -14, 60), CP(-2, -20, 0)], [CP(-13, -10, 26), CP(-16, -11, -4)], [CP(13, -22, 30), CP(14, -25, -4)], [CP(-13, -18, 26), CP(-16, -19, -4)]];
  const ts = [Z[7], Z[7] + 0.9, t1 - 0.15, t2 - 0.15, t3 - 0.15, E[7] + 0.06]; let k = 0; while (k < 4 && t > ts[k + 1]) k++;
  const qq = B.easeIO(kl((t - ts[k]) / Math.min(0.8, ts[k + 1] - ts[k]))); const a = P[Math.min(k, 4)], b = P[Math.min(k + 1, 4)];
  B.blick(a[0].clone().lerp(b[0], qq), a[1].clone().lerp(b[1], qq)); Wt.cam.fov = 54;
  karte("3 ETAGEN", "3 LEVELS", "gelb"); licht(1.0, "#ffd0a0", 0.6, "#ffd0a0"); Z_.vignette = 0.4; wisch(t, 7); });
// 8 Küche mit Feuer: eine Frau kocht am Lehmofen – kein Rauch über dem Topf. Fragezeichen über mir, „RAUCH?“
sh(E[8] + 0.06, (t, q) => { schnittBild(t); CU.ofen.userData.glut.emissiveIntensity = 1.5 + 0.2 * Math.sin(t * 2);
  stellen(BAUER[0], CP(14.6, L1 - 1, -2.6), Math.PI / 2 - 0.3, { ges: "froh", armR: 1.3 + 0.25 * Math.sin(t * 4), armL: 0.6 });
  const ip = CP(10.4, L1, -3.0); stellen(ich, ip, Math.PI / 2 - 0.2, { ges: t > wz("rauch", 8) - 0.4 ? "staunen" : "froh", armL: 0.4, armR: 0.4 });
  if (t > wz("rauch", 8) - 0.4) { Al.kopfzahl(ich, "?", { farbe: GOLD, groesse: 0.8, hoehe: 2.0 }); karte("RAUCH?", "SMOKE?", "gelb"); } else karte("KÜCHE", "KITCHEN", "gelb");
  kamera.fahrt(q, CP(12.0, -8.6, 11), CP(12.6, -8.8, 10), CP(14.5, -10.2, -3.4), CP(15.0, -10.0, -3.4), 50);
  licht(1.1, "#ffb070", 0.6, "#ffd0a0"); Z_.vignette = 0.45; wisch(t, 8); });
// 9 Rauch durch den Kanal, kommt weit weg zwischen den Büschen heraus – wie Morgennebel
sh(E[9] + 0.06, (t, q) => { schnittBild(t); const tn = wz("morgennebel", 9); CU.nebel(t, 0.6 + 0.8 * kl((t - Z[9]) / 2.5)); kanalRauch(t, true);
  stellen(BAUER[0], CP(14.6, L1 - 1, -2.6), Math.PI / 2 - 0.3, { ges: "froh", armR: 1.3 + 0.25 * Math.sin(t * 4), armL: 0.6 });
  if (t > tn - 0.3) karte("WIE MORGENNEBEL", "LIKE MORNING FOG", "gelb"); else if (t > wz("weit", 9) - 0.3) karte("RAUCH → WEIT WEG", "SMOKE → FAR AWAY", "gelb");
  const qq = B.easeIO(kl((t - Z[9]) / (E[9] - Z[9] - 0.3)));
  B.blick(CP(17 + 21 * qq, -8.5 + 8.5 * qq, 15 + 5 * qq), CP(18 + 21.5 * qq, -8.5 + 8.5 * qq, -3.5)); Wt.cam.fov = 54; licht(1.0, "#ffd0a0", 0.6, "#ffd0a0"); wisch(t, 9); });
// 10 Luftloch: ich im Gang unter dem schmalen Schacht, oben ein Termitenhügel – Kamera schwenkt hoch
sh(E[10] + 0.06, (t, q) => { schnittBild(t); const x = CU.LUFT_X; const ip = CP(x + 1.4, L1, -3.2);
  stellen(ich, ip, -Math.PI / 2 + 0.3, { ges: "staunen", armR: 1.1, armL: 0.3, kopfNeig: -0.5 });
  const qq = B.easeIO(kl((t - Z[10]) / (E[10] - Z[10] - 0.2)));
  B.blick(CP(x + 4, -10 + 9.6 * qq, 15), CP(x, -10 + 10.5 * qq, -3.5)); Wt.cam.fov = 50;
  if (t > wz("termitenhügel", 10) - 0.3) karte("TERMITEN- HÜGEL", "TERMITE MOUND", "gelb"); else karte("LUFTLOCH", "AIR HOLE", "gelb");
  licht(1.0, "#ffd0a0", 0.6, "#ffd0a0"); Z_.vignette = 0.45; wisch(t, 10); });
// 11 Über 200 km: Kamera fährt weit zurück, überall Lichter und Menschen – eine Stadt unter der Erde
sh(E[11] + 0.06, (t, q) => { schnittBild(t); CU.nebel(t, 0.6); kanalRauch(t, true);
  stellen(BAUER[0], CP(14.6, L1 - 1, -2.6), Math.PI / 2 - 0.3, { ges: "froh", armR: 1.3 + 0.25 * Math.sin(t * 4), armL: 0.6 });
  stellen(BAUER[1], CP(-30 + 2.0 * (t - Z[11]), L2, -3.4), Math.PI / 2, { lauf: 1, phase: t * 6, ges: "froh" });
  stellen(BAUER[2], CP(20 - 1.8 * (t - Z[11]), L2, -3.0), -Math.PI / 2, { lauf: 1, phase: t * 6 + 1, ges: "froh" });
  kriechen(ich, CP(-2 + 1.5 * (t - Z[11]), L3 + 0.55, -3.4), Math.PI / 2, t, "staunen");
  const qq = B.easeIO(kl((t - Z[11]) / (E[11] - Z[11])));
  B.blick(CP(0, -16 + 2 * qq, 40 + 40 * qq), CP(0, -17 + 2 * qq, -3.5)); Wt.cam.fov = 58;
  if (t > wz("stadt", 11) - 0.3) karte("STADT UNTER DER ERDE", "CITY UNDERGROUND", "gelb"); else karte("> 200 KM", "> 200 KM", "gelb");
  licht(1.0, "#ffd0a0", 0.6, "#ffd0a0"); wisch(t, 11); });
// 12 Oben bellt ein Hund am Versteck, eine Taschenlampe leuchtet auf die Klappe → unten: Licht durch die Ritzen, ich schaue hoch
sh(E[12] + 0.06, (t, q) => { const tl = wz("licht", 12) - 0.3;
  if (t < tl) { nacht(); D.luke.userData.setze(0); const qq = kl((t - Z[12]) / (tl - Z[12]));
    hund.visible = true; hund.position.copy(DP(4.0, 0.06, -4.2)); hund.rotation.set(0, Math.PI / 2, 0); hund.userData.schwanz.rotation.x = 0.7 + 0.3 * Math.sin(t * 9);
    soldat(0, DP(1.0, 0.06, -5.5 + 0.5 * qq), Math.PI / 2 - 0.3, t, LUKE.clone(), 0.2);
    kamera.fahrt(qq, DP(4.2, 6.6, 3.6), DP(4.4, 6.3, 3.2), DP(4.4, 1.0, -4.6), DP(4.8, 0.8, -4.6), 50);
    if (t > wz("hund", 12) - 0.3) karte("WUFF!", "WOOF!", "rot"); abendLicht(); Z_.vignette = 0.6; }
  else { schnittBild(t); Wt.hemi.intensity = 0.6; const qq = kl((t - tl) / (E[12] - tl));
    stellen(ich, CP(-4.0, L1, -3.2), -Math.PI / 2 + 0.2, { ges: "angst", armL: 0.5, armR: 0.5, kopfNeig: -0.5 });
    SPALT.visible = true; SPALT.userData.richte(CP(-6.25, 0.1, -3.5), CP(-5.6, L1, -3.3));
    kamera.fahrt(qq, CP(-1.0, -9.0, 9.5), CP(-1.6, -8.6, 9.0), CP(-5.2, -7.5, -3.4), CP(-5.5, -7.0, -3.4), 52);
    karte("LICHT!", "LIGHT!", "rot"); licht(0.7, "#ffc890", 0.6, "#ffd0a0"); Z_.vignette = 0.65; }
  wisch(t, 12); wisch(t, 12, tl - Z[12] + 0.06); });
// 13 Eine Frau packt meine Hand (Etage 2, Öllampe). Sie lebt hier unten – seit Wochen. Karte „SEIT WOCHEN“
sh(E[13] + 0.06, (t, q) => { schnittBild(t); const tw = wz("hand", 13);
  const fp = CP(-1.2, L2, -3.2), ip = CP(1.6, L2, -3.2);
  stellen(FRAU, fp, Math.PI / 2, { ges: "ernst", armR: t > tw - 0.5 ? 1.25 : 0.3, armL: 0.3 });
  stellen(ich, ip, -Math.PI / 2, { ges: t > tw - 0.3 ? "staunen" : "angst", armL: t > tw - 0.3 ? 1.1 : 0.4, armR: 0.4 });
  kamera.fahrt(q, CP(0.6, -18.6, 8.5), CP(0.2, -18.8, 7.6), CP(0.2, -19.6, -3.2), CP(0.2, -19.6, -3.2), 50);
  if (t > wz("wochen", 13) - 0.3) karte("LEBT HIER – SEIT WOCHEN", "LIVES HERE – FOR WEEKS", "gelb");
  licht(1.0, "#ffc890", 0.6, "#ffd0a0"); Z_.vignette = 0.45; wisch(t, 13); });
// 14 Frau: „Hier entlang. Schnell!“ (Nahaufnahme, zeigt nach links in die Tiefe)
sh(E[14] + 0.06, (t, q) => { schnittBild(t); const fp = CP(-1.0, L2, -3.2);
  stellen(FRAU, fp, 0.35, { ges: redet(t, "ernst"), armR: 0.2, armRz: 1.35, armL: 0.25 });
  stellen(ich, CP(1.4, L2, -3.2), -Math.PI / 2, { ges: "staunen", armL: 0.4, armR: 0.4 });
  kamera.fahrt(q, CP(1.6, -18.2, 8.0), CP(1.3, -18.3, 7.4), CP(-0.6, -18.6, -3.2), CP(-0.6, -18.6, -3.2), 48);
  licht(1.1, "#ffc890", 0.6, "#ffd0a0"); Z_.vignette = 0.45; wisch(t, 14); });
// 15 Etage 3 nach links: wir kriechen zum gefluteten Gang, darüber der Wasserschacht bis in den Fluss. „AUSGANG: FLUSS“
sh(E[15] + 0.06, (t, q) => { schnittBild(t); const x = -26 - 3.0 * (t - Z[15]);
  kriechen(FRAU, CP(Math.max(x - 2.4, -42), L3 + 0.55, -3.6), -Math.PI / 2, t + 0.3, "ernst"); kriechen(ich, CP(Math.max(x, -40), L3 + 0.55, -3.0), -Math.PI / 2, t);
  const qq = B.easeIO(kl((t - Z[15]) / (E[15] - Z[15])));
  B.blick(CP(-32 - 14 * qq, -24 + 6 * qq, 34 + 8 * qq), CP(-38 - 10 * qq, -22 + 6 * qq, -3.5)); Wt.cam.fov = 56;
  if (t > wz("fluss", 15) - 0.3) karte("AUSGANG UNTER DEM FLUSS", "EXIT UNDER THE RIVER", "gelb"); else if (t > wz("wasser", 15) - 0.3) karte("WASSER!", "WATER!", "rot");
  licht(1.0, "#ffd0a0", 0.6, "#8ab0ff"); wisch(t, 15); });
// 16 Luft anhalten – tauchen: ich steige im Wasserschacht nach oben, Blasen
sh(E[16] + 0.06, (t, q) => { schnittBild(t); const xs = (CU.WSCHACHT[0] + CU.WSCHACHT[1]) / 2; const qq = kl((t - Z[16]) / (E[16] - Z[16]));
  const y = -28.6 + 22.5 * B.easeIO(qq); stellen(ich, CP(xs, y, -3.4), 0, { ges: qq < 0.35 ? "staunen" : "angst", armL: 2.9, armR: 2.9, atmen: 0 });
  blasen(t, true, CP(xs, 0, 0).x, y + 2.5, y + 9);
  B.blick(CP(xs + 3, y + 2.0, 16), CP(xs, y + 1.6, -3.4)); Wt.cam.fov = 52;
  if (t > wz("tauchen", 16) - 0.3) karte("TAUCHEN!", "DIVE!", "rot"); else karte("LUFT ANHALTEN", "HOLD YOUR BREATH", "gelb");
  licht(0.9, "#a8d0ff", 0.6, "#8ab0ff"); Z_.vignette = 0.55; wisch(t, 16); });
// 17 Saigon-Fluss: ich tauche auf (nur der Kopf über Wasser), weit hinten am Ufer kleine Lichter der Soldaten
sh(E[17] + 0.06, (t, q) => { nacht(); const qq = kl((t - Z[17]) / 0.7); const ip = DP(6, -3.0 + 0.55 * B.easeIO(qq), 52);
  stellen(ich, ip, 0.45, { ges: t > wz("lichter", 17) - 0.4 ? "lachen" : "staunen", armL: 0.2, armR: 0.2 });
  RING.visible = true; RING.position.set(ip.x, DP(0, 0.14, 0).y, ip.z); RING.scale.setScalar(1 + 0.5 * kl((t - Z[17]) / 1.5));
  for (let i = 0; i < 3; i++) soldat(i, DP(-14 + i * 9, 0.06, 26 - i * 1.5), 0.2 * (i - 1), t, DP(-12 + i * 9 + 4 * Math.sin(t + i), 0.1, 44));
  kamera.fahrt(q, DP(10.0, 1.7, 60.5), DP(9.6, 1.5, 59.6), DP(4.5, 0.6, 40), DP(4.5, 0.6, 40), 52);
  if (t > wz("saigon", 17) - 0.3) karte("SAIGON-FLUSS", "SAIGON RIVER", "gelb");
  licht(0.9, "#b0c0ff", 0.8, "#8aa0ff"); Z_.vignette = 0.5; wisch(t, 17); });
// 18 Das war vor sechzig Jahren: derselbe Wald, heute bei Tag – die Klappe im Waldboden, Kamera senkt sich. „60 JAHRE SPÄTER“
sh(E[18] + 0.06, (t, q) => { tag(); D.ring.forEach(b => b.visible = false); D.luke.userData.setze(0); const qq = B.easeIO(q);
  B.blick(DP(-1.5 + 2 * qq, 9 - 4.5 * qq, 4 - 3 * qq), DP(6.8, 0.3, -4)); Wt.cam.fov = 52;
  karte("60 JAHRE SPÄTER", "60 YEARS LATER", "gelb"); tagLicht(); Z_.vignette = 0.3; wisch(t, 18); });
// 19 Heute: ich bin Opa, Museum mit Schild und Kordel, Touristen in der Schlange, einer steigt in die Luke. Ich erzähle es meinem Enkel.
sh(E[19] + 0.06, (t, q) => { tag(); D.ring.forEach(b => b.visible = false); D.luke.userData.setze(1); D.luke.userData.glut(0.6);
  schild(DP(2.6, 0.06, -8.6), 0.5, [B.T({ de: "CỦ CHI TUNNEL", en: "CU CHI TUNNELS" }), "MUSEUM"]);
  KORDEL.forEach((k, i) => { k.visible = true; k.position.copy(DP(5.2, 0.06, -6.6 + i * 5.2)); k.rotation.set(0, 0, 0); });
  stellen(TOUR[0], LUKE.clone().add(V(0, -1.6, 0)), -Math.PI / 2, { ges: "lachen", armL: 2.4, armR: 2.4 });
  [[2.8, -6.2], [1.4, -7.4], [0.2, -8.8]].forEach(([x, z], i) => stellen(TOUR[i + 1], DP(x, 0.06, z), zu(DP(x, 0, z), LUKE) , { ges: i === 1 ? "staunen" : "froh", armR: i === 2 ? 1.1 : 0.3, armL: 0.3 }));
  const op = DP(4.4, 0.06, -1.6), ep = DP(3.0, 0.06, -0.2);
  stellen(opa, op, 0.6, { ges: redet(t, "lachen"), armR: 1.1, armRz: 0.4, armL: 0.3 }); stellen(enkel, ep, 1.4, { ges: "staunen", armL: 0.3, armR: 0.3 });
  kamera.fahrt(q, DP(3.8, 3.6, 10.2), DP(4.0, 3.4, 9.2), DP(4.2, 2.2, -3.0), DP(4.4, 2.1, -3.2), 54);
  if (t > wz("breiter", 19) - 0.3) karte("EXTRA BREITER GEMACHT", "MADE EXTRA WIDE", "gelb"); else if (t > wz("museum", 19) - 0.3) karte("HEUTE: MUSEUM", "TODAY: MUSEUM", "gelb");
  tagLicht(); Z_.vignette = 0.3; wisch(t, 19); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [...LAMPE, ...KEGEL, SPALT, hund, heli, SCHILD, PFOSTEN, ...KORDEL, RING].forEach(o => o.visible = false);
  D.ring.forEach(b => b.visible = true); kanalRauch(t, false); blasen(t, false, 0, 0, 0); CU.nebel(t, 0); D.luke.userData.setze(0); D.luke.userData.glut(0); Wt.U.uAbend.value = 0; } });
