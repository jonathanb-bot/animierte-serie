// Folge 22 „Briefkasten MORGEN“ (b22, 23.12.) – Art „Was wäre, wenn du …“ (Bauplan, neuer Look). Vorproduktion 22.12.
// Regel: Was hineinkommt, kommt morgen DOPPELT zurück. Orte: Vorgarten/Straße (Tag, Abend, Nacht, Morgen), Klassenzimmer, Kinderzimmer, Schlafzimmer, Haustüren.
// Saat: das Eis rutscht in den Schlitz (Z. 3) → Ernte: zwei Eis (Z. 17). Kein Paket steckt im Haus oder ineinander (festes Raster).
import * as B from "../folge.js";
B.neuerLook();
await B.laden(); const { Z, E, DAUER } = B.F;
const { ich, opa, mama, papa } = await import("../bibliothek-2d/figuren.js");
const { ROLLEN } = await import("../bibliothek-2d/rollen.js");
const S = await import("../bausteine.js");
const { V, sh, kamera, Fg, Al, Wt, Z_, THREE, T } = B; const { std, phys, box, kug, zyl, zuf, kl, stell, richt, geh, kopf, nahK, cut, anteil, karte, kz, weg, liegt, O } = S;
const wz = S.wortzeit({ morgen: "tomorrow", darauf: "it", schule: "school", zahnarzttermin: "dentist", eis: "ice", mist: "darn", stadt: "town", abend: "evening", bundeskanzler: "president", klingelt: "rings", tür: "doorstep", doppelt: "doubled", zwanzigtausend: "twenty",
  hol: "come", das: "i", aber: "but", dann: "then", klingle: "ring", und: "and" });
const H = S.unserHaus(), { VOR, VP, HZ } = H; const SZ = S.schlafzimmer(); const KL = Al.KLASSE;
const TXT = (de, en) => T({ de, en });

// ---------- Figuren ----------
const f_ = (o) => Fg.figur({ aufloesung: 1.2, ...o });
const lehrer = f_({ ...ROLLEN.lehrer });
const kanzler = f_({ hemd: "#ffffff", jacke: "#1e2a48", krawatte: "#c82a2a", kragen: true, hose: "#1e2a48", haare: "#8a8a8a", frisur: "kurz", brille: true, schuhe: "#141418", skala: 1.08, haut: "#f0c8a8" });
const kanzlerP = f_({ hemd: "#6a8ae8", hose: "#6a8ae8", muster: { hemd: "streifen", hose: "streifen" }, haare: "#8a8a8a", frisur: "strubbel", brille: true, schuhe: "#e86a8a", skala: 1.08, haut: "#f0c8a8" });
const leute = ["nachbarin", "nachbar", "polizist", "baecker", "aerztin", "oma2", "bauarbeiter", "maedchen", "buergermeister"].map((r, i) => f_({ ...ROLLEN[r], haut: ["#e8b890", "#8a5a3a", "#f0c8a8", "#e0a878", "#c88a5a", "#f2d0b0", "#d89a6a", "#f0c8a0", "#f0d0b8"][i] }));
const kinder = [f_({ ...ROLLEN.kind, haut: "#8a5a3a", haare: "#1a1a1a" }), f_({ ...ROLLEN.maedchen, haut: "#f0c8a0" }), f_({ ...ROLLEN.kind, hemd: "#8a5ae8", haut: "#e0a878", haare: "#7a3a1a", frisur: "locken" })];

// ---------- Der Briefkasten MORGEN (Front = +z lokal) ----------
const KASTEN = (() => { const g = new THREE.Group(), blau = phys("#2a5ad8", 0.4, 0.5), dunkel = std({ color: "#12182a" }), gold = std({ color: "#e8b83a", metalness: 0.6, roughness: 0.35 });
  const sockel = box(1.5, 0.3, 1.3, std({ color: "#3a3e4a" })); sockel.position.y = 0.15; g.add(sockel); const st = box(0.7, 0.8, 0.6, std({ color: "#3a3e4a" })); st.position.y = 0.6; g.add(st);
  const k = box(2.0, 2.3, 1.6, blau); k.position.y = 2.1; g.add(k); const d = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 1.0, 1.6, 28, 1, false, 0, Math.PI), blau); d.rotation.set(-Math.PI / 2, 0, Math.PI / 2, "YXZ"); d.rotation.set(Math.PI / 2, Math.PI / 2, 0, "XYZ"); d.position.y = 3.25; g.add(d);
  const kante = box(2.12, 0.12, 1.7, gold); kante.position.y = 0.98; g.add(kante);
  const rahmen = box(1.5, 0.42, 0.1, gold); rahmen.position.set(0, 3.2, 0.82); g.add(rahmen); const sl = box(1.24, 0.2, 0.04, dunkel); sl.position.set(0, 3.2, 0.88); g.add(sl); const klappe = box(1.3, 0.24, 0.05, gold); klappe.geometry.translate(0, 0.12, 0); klappe.position.set(0, 3.3, 0.9); g.add(klappe);
  const s = Al.leinwand(1.7, 0.62, { px: 768 }); s.userData.zeichne((x, w, h) => { x.fillStyle = "#fff6dc"; x.fillRect(0, 0, w, h); x.strokeStyle = "#2a5ad8"; x.lineWidth = 14; x.strokeRect(12, 12, w - 24, h - 24); x.fillStyle = "#1a2a5a"; x.textAlign = "center"; x.textBaseline = "middle"; const t = TXT("MORGEN", "TOMORROW"); x.font = S.FONT(t.length > 6 ? 118 : 165); x.fillText(t, w / 2, h / 2 + 8); }); s.position.set(0, 2.45, 0.815); g.add(s);
  for (const [sx, sy] of [[-0.8, 1.2], [0.8, 1.2]]) { const n = kug(0.07, gold, 10); n.position.set(sx, sy, 0.82); g.add(n); }
  g.userData.klappe = klappe; Wt.scene.add(g); return g; })();
const KP = VOR(11.6, 0.3, 3.4), KRY = Math.PI / 2; const kp = (x, y, z) => V(KP.x + z, KP.y + y, KP.z - x);   // Kasten-lokal → Welt (Front zur Straße)
const SLOT = kp(0, 3.2, 0.95); const kasten = (o = {}) => { KASTEN.visible = !o.weg; KASTEN.position.copy(o.pos ?? KP); KASTEN.position.y += 0.9 * Math.abs(Math.sin(o.kipp ?? 0)); KASTEN.rotation.set(0, o.ry ?? KRY, o.kipp ?? 0, "YXZ"); KASTEN.scale.set(1, 1 + (o.puls ?? 0) * 0.05, 1); KASTEN.userData.klappe.rotation.x = -(o.auf ?? 0) * 1.3; };
const SEITE = (q, k0 = 8.6, k1 = 8.0, m = 0.95) => kamera.fahrt(q, kp(m - 3.75, 4.6, k0), kp(m - 3.55, 4.4, k1), kp(m, 3.0, 1.0), kp(m, 3.05, 1.0), 46);   // Schild und Gesicht zugleich
const ICHS = kp(1.85, 0, 1.7), PAPS = kp(2.0, 0, 1.9), GRIFF = kp(0.75, 3.25, 1.3);
const ICHK = kp(0.35, 0, 2.15);   // ich vor dem Schlitz

// ---------- Papiere, Eis, Pakete ----------
const zettel = (de, en, note, farbe, w = 0.8, h = 1.05) => S.blatt(w, h, (x, W, HH) => { x.fillStyle = "#fffdf4"; x.fillRect(0, 0, W, HH); x.fillStyle = farbe; x.fillRect(0, 0, W, HH * 0.2); x.fillStyle = "#fff"; x.textAlign = "center"; x.textBaseline = "middle"; const t = TXT(de, en); x.font = S.FONT(Math.min(96, 720 / t.length)); x.fillText(t, W / 2, HH * 0.105);
  x.fillStyle = "#b8bcc8"; for (let i = 0; i < 6; i++) x.fillRect(W * 0.12, HH * (0.3 + i * 0.1), W * (0.5 + 0.26 * ((i * 7) % 3) / 2), HH * 0.022); if (note) { x.fillStyle = "#d8282a"; x.font = S.FONT(230); x.fillText(note, W * 0.7, HH * 0.72); x.strokeStyle = "#d8282a"; x.lineWidth = 12; x.beginPath(); x.arc(W * 0.7, HH * 0.71, W * 0.23, 0, 7); x.stroke(); } });
const NOTE = TXT("6", "F"), MATHE = zettel("MATHE", "MATH", NOTE, "#3a6ac8"), MATHE2 = zettel("MATHE", "MATH", NOTE, "#3a6ac8"), ZAHN = zettel("ZAHNARZT", "DENTIST", "", "#2ab0a8"), REFORM = zettel("REFORM", "REFORM", "", "#1a1a24"); const BRIEFE = [0, 1, 2, 3, 4, 5, 6, 7].map(i => zettel(["RECHNUNG", "STEUER", "PUTZPLAN", "CHEFSACHE"][i % 4], ["BILL", "TAXES", "CHORES", "BOSS STUFF"][i % 4], "", ["#c83a3a", "#8a5ae8", "#e8a83a", "#3a8a5a"][i % 4]));
const EIS = [O.eiswaffel(), O.eiswaffel({ kugeln: ["#f8c8d8", "#8a5a3a"] })].map(e => { e.scale.setScalar(1.2); return weg(e); });
const STEUER = (() => { const g = new THREE.Group(), r = zuf(4); for (let i = 0; i < 20; i++) { const b = box(1.0, 0.055, 1.3, std({ color: i % 6 === 2 ? "#e8a83a" : i % 9 === 4 ? "#e86a8a" : "#fbf8ee" })); b.position.set((r() - 0.5) * 0.12, i * 0.058, (r() - 0.5) * 0.12); b.rotation.y = (r() - 0.5) * 0.25; g.add(b); } return weg(g); })();
const legen = (m, p, ry = 0, rx = 0, rz = 0) => { m.visible = true; m.position.copy(p); m.rotation.set(rx, ry, rz, "YXZ"); return m; };
const inHand = (m, f, re = true, dy = 0.4, neig = 0) => legen(m, Fg.handPos(f, re).add(V(0, dy, 0)), 0, 0, neig).lookAt(Wt.cam.position.x, m.position.y + 0.2, Wt.cam.position.z);
// Flug von a zum Schlitz (Bogen, wird am Ende klein und verschwindet)
const flug = (m, a, u, hoch = 0.6) => { if (u <= 0 || u >= 1) { m.visible = false; return; } const p = a.clone().lerp(SLOT, u); p.y += Math.sin(u * Math.PI) * hoch; legen(m, p, KRY, -0.4 * u, 0.6 * (1 - u) * Math.sin(u * 5)); m.scale.setScalar(u > 0.8 ? Math.max(0.05, (1 - u) / 0.2) : 1); };
// Paketberg auf der Straße: festes Raster 2,1 m, Pakete ≤ 1,95 m und fast gerade → nichts steckt ineinander; Säulen ohne Lücken
const BERG = (() => { const r = zuf(31), pl = []; for (let ix = -4; ix <= 4; ix++) for (let iz = -19; iz <= 19; iz++) { const x = ix * 2.1, z = iz * 2.1; const a = Math.max(0, 1 - Math.pow(Math.abs(ix) / 5.2, 2.2)) * Math.max(0, 1 - Math.pow(Math.abs(iz) / 20.5, 4)); const h1 = Math.max(0, Math.round(a * 11 + (r() - 0.5) * 2.2)), h2 = Math.round(h1 * 1.9); let y = 0;
    for (let k = 0; k < h2; k++) { const h = 1.35 + r() * 0.55; pl.push({ x: x + (r() - 0.5) * 0.12, z: z + (r() - 0.5) * 0.12, y, h, w: 1.6 + r() * 0.3, d: 1.6 + r() * 0.3, ry: (r() - 0.5) * 0.12, k, n: h1, zuf: r() }); y += h; } }
  const im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0), new THREE.MeshStandardMaterial({ map: S.paketTex, roughness: 0.85 }), pl.length); im.frustumCulled = false; im.castShadow = im.receiveShadow = true; const c = new THREE.Color(), FA = ["#c8935a", "#b8824a", "#d8a870", "#c08850", "#a87440", "#d8b080", "#e8e0d0", "#d85a4a", "#4a8ad8", "#e8b83a"];
  pl.forEach((p, i) => im.setColorAt(i, c.set(FA[p.zuf < 0.8 ? Math.floor(p.zuf / 0.8 * 7) : 7 + (i % 3)]))); Wt.scene.add(im); const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(); let letzt = "";
  const nul = new THREE.Matrix4().makeScale(0, 0, 0);
  return { im, h: 11 * 1.62, setzen(teil = 1, doppelt = 0) { im.visible = teil > 0; const key = teil.toFixed(3) + "_" + doppelt.toFixed(3); if (key === letzt) return; letzt = key; pl.forEach((p, i) => { const grenze = doppelt ? p.n * (1 + 0.9 * doppelt) : p.n * teil; if (p.k >= Math.round(grenze)) { im.setMatrixAt(i, nul); return; } m.compose(VP(p.x, 0.32 + p.y, HZ + p.z), q.setFromEuler(e.set(0, p.ry, 0)), V(p.w, p.h * 0.995, p.d)); im.setMatrixAt(i, m); }); im.instanceMatrix.needsUpdate = true; } }; })();
const DOPPEL = [S.paket(1.3, 0.9, 1.2), S.paket(1.3, 0.9, 1.2)], KLEIN = S.paket(0.95, 0.75, 0.95, "#e8b0c0"), PAKP = S.paket(1.3, 1.0, 1.1, "#d8a870"), PAKN = S.paket(1.2, 0.9, 1.1, "#c8935a");
const SANI = O.krankenwagen(); SANI.visible = false; Wt.scene.add(SANI); const LIMO = O.limousine({ groesse: 1.7 }); LIMO.visible = false; Wt.scene.add(LIMO);
const DREHER = (() => { const g = new THREE.Group(); const gr = zyl(0.13, 0.15, 0.65, phys("#e8342a", 0.35, 0.6), 12); gr.position.y = -0.25; g.add(gr); const s = zyl(0.045, 0.045, 0.8, std({ color: "#c8ccd4", metalness: 0.8, roughness: 0.25 }), 10); s.position.y = 0.45; g.add(s); const k = box(0.16, 0.12, 0.03, std({ color: "#c8ccd4", metalness: 0.8, roughness: 0.25 })); k.position.y = 0.88; g.add(k); g.scale.setScalar(1.25); return weg(g); })();
const FUSS = V(0, 0.32, 0);
const STUFE = (z) => VOR(1.5, 0.12, z);   // direkt vor der Haustür

// ---------- Schlange vor dem Kasten + ganze Stadt ----------
const SCHL = leute.map((_, i) => VP(-4.6 + (i % 2) * 1.5, 0.12, HZ - 1.5 - i * 2.5));
const MENGE = Fg.F2.mengeEigen(Wt.scene, 90, Array.from({ length: 14 }, (_, i) => ({ hemd: ["#e83a5a", "#3a8ae8", "#f2c21a", "#3ab86a", "#8a5ae8", "#f4f4f4", "#e8803a"][i % 7], hose: ["#2a2a3a", "#3a4a6a", "#5a4a3a"][i % 3], haut: ["#f2cfa8", "#e0a878", "#c88a5a", "#9a6038", "#6a4028"][(i * 3) % 5], haare: ["#2a1a10", "#5a3a1a", "#1a1a1a", "#c8a050", "#a8a8a8"][(i * 2) % 5], frisur: ["kurz", "zopf", "strubbel", "locken", "dutt", "glatze", "lang"][(i * 3) % 7], brille: i % 5 === 1, kind: i % 6 === 4 })),
  [{ ges: "froh", armL: 0.4, armR: 1.7 }, { ges: "lachen", armL: 0.4, armR: 2.6, handR: "offen" }]);
const MP = (() => { const r = zuf(19), l = []; for (let i = 0; i < 90; i++) l.push({ x: -5.0 + (i % 5) * 2.4 + (r() - 0.5) * 0.4, z: -27 - Math.floor(i / 5) * 2.7 + (r() - 0.5) * 0.5, ph: r() * 6, s: 0.92 + r() * 0.16 }); return l; })();
let MENGE_AN = false; const stadt = (t) => { MENGE_AN = true; MENGE.setzen(MP.map((p, i) => ({ x: VP(p.x, 0, 0).x, y: 0.1 + 0.12 * Math.max(0, Math.sin(t * 5 + p.ph)), z: VP(0, 0, HZ + p.z).z, s: p.s, v: i, p: Math.sin(t * 1.3 + p.ph) > 0.2 ? 1 : 0, hinten: false })), Wt.cam, Wt); };

// ---------- Klasse ----------
const PL = KL.plaetze; const sitzt = (f, i, pose) => stell(f, V(PL[i].x, 0, PL[i].z), Math.PI, { sitz: 1, ...pose });
const KLP = (x, y, z) => V(KL.g.position.x + x, y, KL.g.position.z + z);
const tafel = (a, b) => Al.schreibe(KL.tafel, [a, b], { kreide: true });
const tafelK = (zz) => KL.tafel.userData.zeichne((x, w, h) => { x.fillStyle = "#1f4a3c"; x.fillRect(0, 0, w, h); x.fillStyle = "#f4f4ec"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = "700 150px 'Comic Neue', 'Inter Display', sans-serif"; zz.forEach((s, i) => x.fillText(s, w * 0.5, h * (zz.length > 1 ? 0.32 + i * 0.34 : 0.5))); });
const klasse = () => { Al.raumlicht(KL, 26); S.L.letzt = () => B.licht(0.7, "#fff4e0", 0.5, "#a8d0ff"); };

// =================== EINSTELLUNGEN ===================
// 0 Hook: dein Gesicht groß am Schlitz, du stopfst die Mathearbeit hinein – sie wird eingesaugt
sh(E[0] + 0.06, (t, q) => { S.tag(); const tw = wz("morgen", 0, 0.6) - 0.35, u = anteil(t, tw, tw + 0.55); kasten({ auf: kl((t - tw + 0.5) / 0.3) - kl((t - tw - 0.6) / 0.2), puls: Math.sin(kl((t - tw - 0.5) / 0.5) * Math.PI) });
  stell(ich, ICHK, richt(ICHK, KP) - 0.75 * (1 - anteil(t, tw - 0.9, tw - 0.5)), { spricht: true, ges: t > tw + 0.4 ? "grinsen" : t < tw - 0.7 ? "nervoes" : "zwinkern", armL: 0.4, armR: 2.1, ...(t > tw - 0.45 && t < tw + 0.5 ? { zielR: kp(0.1, 3.3, 1.35) } : {}) });
  if (u <= 0) inHand(MATHE, ich, true, 0.45, 0.1); else flug(MATHE, Fg.handPos(ich, true).add(V(0, 0.2, 0)), u, 0.15);
  const k = kopf(ich, -0.5); kamera.fahrt(q, KP.clone().add(V(-0.7, 4.3, -4.9)), KP.clone().add(V(-0.4, 4.2, -5.9)), k.clone().add(V(-0.1, 0, 0)), k.clone().add(V(-0.75, -0.25, 0)), 44); });
// 1 „Vor meinem Haus steht ein Briefkasten. Darauf steht: MORGEN.“ – Totale mit Haus, dann Schild groß
sh(E[1] + 0.06, (t, q) => { S.tag(); const tc = wz("darauf", 1, 0.55) - 0.12; kasten({ puls: 0.4 * Math.sin(t * 3) ** 2 });
  if (t < tc) { stell(ich, kp(-1.9, 0, 1.3), Math.PI / 2 + 0.25, { ges: "grinsen", armL: 1.5, zielL: undefined, handL: "zeigen", armR: 0.3, spricht: true }); stell(opa, VOR(3.4, 0.12, -4.2), 0.9, { ges: "froh", armR: 1.2 + 0.2 * Math.sin(t * 3), lauf: 0 });
    kamera.fahrt(kl((t - Z[1]) / (tc - Z[1])), VP(9.5, 5.6, HZ + 7.5), VP(7.4, 5.2, HZ + 6.6), VOR(6.5, 5.0, 1.6), VOR(7.5, 4.6, 2.0), 54); }
  else { cut(t, tc); kamera.fahrt(anteil(t, tc, E[1]), kp(0.9, 3.4, 5.4), kp(0.4, 3.2, 4.1), kp(0, 2.75, 0.8), kp(0, 2.7, 0.8), 42); } cut(t, Z[1]); });
// 2 Mathearbeit rein – in der Schule weiß keiner mehr davon
sh(E[2] + 0.06, (t, q) => { const tc = wz("schule", 2, 0.45) - 0.5; cut(t, Z[2]);
  if (t < tc) { S.tag(); const tw = Z[2] + 0.55, u = anteil(t, tw, tw + 0.5); kasten({ auf: kl((t - tw + 0.3) / 0.2) - kl((t - tw - 0.55) / 0.2), puls: Math.sin(kl((t - tw - 0.4) / 0.4) * Math.PI) });
    stell(ich, ICHS, richt(ICHS, KP) + 0.35, { ges: "frech", armL: 0.4, armR: 2.0, zielR: t < tw + 0.4 ? GRIFF : undefined }); if (u <= 0) inHand(MATHE, ich, true, 0.35); else flug(MATHE, Fg.handPos(ich, true).add(V(0, 0.2, 0)), u, 0.1);
    SEITE(kl((t - Z[2]) / (tc - Z[2]))); }
  else { cut(t, tc); klasse(); tafelK(TXT(["MATHE-", "ARBEIT?"], ["MATH", "TEST?"])); stell(lehrer, KLP(-2.6, 0, -4.9), 0.15, { ges: "verwirrt", zielR: "kinn", armL: 0.5, handL: "offen", kopfNeig: 0.05 });
    sitzt(ich, 3, { ges: "grinsen", armL: 0.5, armR: 0.5 }); ich.rotation.y = 0.3; sitzt(kinder[0], 0, { ges: "froh", armR: 2.7 }); sitzt(kinder[1], 6, { ges: "froh" });
    kamera.fahrt(anteil(t, tc, E[2]), KLP(1.6, 5.0, 6.3), KLP(1.4, 4.9, 5.7), KLP(-0.9, 2.2, -3.2), KLP(-0.9, 2.2, -3.2), 50); } });
// 3 Zahnarzttermin hinterher – das Eis rutscht mit hinein. Mist!
sh(E[3] + 0.1, (t, q) => { S.tag(); cut(t, Z[3]); const tw = wz("zahnarzttermin", 3, 0.25) + 0.25, te = wz("eis", 3, 0.6) - 0.15, tm = wz("mist", 3, 0.92) - 0.25; const u = anteil(t, tw, tw + 0.5), v = anteil(t, te, te + 0.75);
  kasten({ auf: kl((t - tw + 0.3) / 0.2) - kl((t - te - 0.9) / 0.2), puls: Math.sin(kl((t - te - 0.75) / 0.5) * Math.PI) });
  stell(ich, ICHS, richt(ICHS, KP) + (t > tm ? 0.8 : 0.35), { ges: t > te + 0.5 ? "geschockt" : t > te - 0.1 ? "staunen" : "froh", armR: 2.0, zielR: t < tw + 0.4 ? GRIFF : t > tm ? "wange" : undefined, zielL: t > tm ? "wange" : t > te - 1.4 ? kp(0.95, 3.1, 1.75) : undefined, armL: 1.7, handL: v > 0 ? "offen" : undefined, handR: t > tm ? "offen" : undefined, symbol: t > tm ? "!!" : null });
  if (u <= 0) inHand(ZAHN, ich, true, 0.35); else flug(ZAHN, Fg.handPos(ich, true).add(V(0, 0.2, 0)), u, 0.1);
  const a = Fg.handPos(ich, false).add(V(0, -0.25, 0.05)); if (v <= 0) { legen(EIS[0], a, 0, 0, 0); } else if (v < 1) { const p = a.clone().lerp(SLOT, v); p.y += Math.sin(v * Math.PI) * 0.3; legen(EIS[0], p, 0, 0, 1.4 * v); EIS[0].scale.setScalar(1.2 * (v > 0.8 ? (1 - v) / 0.2 + 0.01 : 1)); }
  if (t < tm) SEITE(anteil(t, Z[3], tm), 8.0, 6.8); else { cut(t, tm); nahK(anteil(t, tm, E[3]), ich, 4.2, 0.6, 0.1, 42); } });
// 4 Papa: „Passt da auch meine Steuer rein?“ – mit Papierstapel
sh(E[4] + 0.06, (t, q) => { S.tag(); cut(t, Z[4]); kasten(); const pp = kp(-0.6, 0, 3.0); stell(papa, pp, richt(pp, kp(-4, 0, 6.5)), { spricht: true, ges: "froh", armL: 0.85, armR: 0.85, handL: "offen", handR: "offen" });
  const h = Fg.handPos(papa, true).lerp(Fg.handPos(papa, false), 0.5); legen(STEUER, h.add(V(0.3, -1.05, -0.05)), papa.rotation.y); stell(ich, kp(2.0, 0, 2.4), 0.1, { ges: "verwirrt", armL: 0.4, armR: 0.4 });
  const k = kopf(papa, -1.0); kamera.fahrt(q, kp(-4.6, 4.4, 7.6), kp(-4.1, 4.3, 7.0), k, k, 46); });
// 5 Papa wirft · die ganze Stadt wirft · abends sogar der Bundeskanzler
const wurf = (t, f, m, tw) => { const u = ((t - tw) % 0.8 + 0.8) % 0.8 / 0.6; if (u > 0 && u < 1) flug(m, Fg.handPos(f, true), u, 0.9); };
sh(E[5] + 0.1, (t, q) => { const t1 = wz("stadt", 5, 0.35) - 0.45, t2 = wz("abend", 5, 0.6) - 0.35; cut(t, Z[5]);
  if (t < t1) { S.tag(); const pp = PAPS; kasten({ auf: 1, puls: 0.6 * Math.abs(Math.sin(t * 7)) }); stell(papa, pp, richt(pp, KP) + 0.35, { ges: "lachen", armL: 1.4, armR: 1.6 + 0.5 * Math.sin(t * 14), zielR: kp(0.8, 3.5, 1.4) }); [0, 1, 2].forEach(i => { const u = ((t - Z[5]) / 0.5 + i / 3) % 1; flug(BRIEFE[i], pp.clone().add(V(-0.3, 3.0, 0)), u * 0.98 + 0.01, 0.5); });
    SEITE(anteil(t, Z[5], t1), 9, 8.6, 1.2); }
  else if (t < t2) { cut(t, t1); S.tag(); kasten({ auf: 1, puls: Math.abs(Math.sin(t * 8)) }); stadt(t); leute.forEach((f, i) => { stell(f, SCHL[i], richt(SCHL[i], KP), { ges: i % 2 ? "lachen" : "froh", armR: 1.9 + 0.7 * Math.sin(t * 6 + i), armL: 0.5 }); }); BRIEFE.forEach((b, i) => { const u = ((t - t1) / 0.7 + i / 8) % 1; flug(b, SCHL[i % 6].clone().add(V(0, 4, 0)), u * 0.98 + 0.01, 2.6); });
    kamera.fahrt(anteil(t, t1, t2), VP(1.6, 7.5, HZ + 17), VP(1.0, 10.5, HZ + 19), VP(-7.6, 2.4, HZ - 1), VP(-5.6, 1.0, HZ - 9), 56); }
  else { cut(t, t2); S.abend(); kasten({ auf: 1 }); const pk = PAPS; const tw = wz("bundeskanzler", 5, 0.85) + 0.15, u = anteil(t, tw, tw + 0.5); LIMO.visible = true; LIMO.position.copy(VP(3.0, 0.08, HZ - 9)); LIMO.rotation.y = LIMOR; stell(kanzler, pk, richt(pk, KP) + 0.4, { ges: "nervoes", kopfDreh: 0.35 * Math.sin((t - t2) * 4), armL: 0.3, armR: 1.9, zielR: kp(0.85, 3.5, 1.4) });
    if (u <= 0) inHand(REFORM, kanzler, true, 0.4); else flug(REFORM, Fg.handPos(kanzler, true), u, 0.1); SEITE(anteil(t, t2, E[5]), 9, 8.6, 1.2); } });
const LIMOR = Math.PI / 2;
// 6 Opa: „Und wer holt das morgen alles ab?“
sh(E[6] + 0.2, (t, q) => { S.abend(); cut(t, Z[6]); kasten({ puls: 0.8 * Math.sin(t * 2.4) ** 2 }); const po = kp(-3.0, 0, 1.0); stell(opa, po, 0.75, { spricht: true, ges: t > E[6] - 0.5 ? "skeptisch" : "ernst", zielR: "huefte", armL: 1.35, handL: "zeigen", kopfNeig: 0.05 }); const pi = kp(-0.2, 0, 3.1); stell(ich, pi, richt(pi, po), { ges: t > E[6] - 0.8 ? "peinlich" : "froh", armL: 0.5, armR: 0.5, handL: "offen", handR: "offen" });
  const k = kopf(opa, -0.7); kamera.fahrt(q, k.clone().add(V(4.2, 0.4, 6.0)), k.clone().add(V(3.6, 0.3, 5.2)), k.clone().add(V(0.2, 0, -0.2)), k.clone().add(V(0.1, 0, -0.1)), 42); });
// 7 Mitternacht: es klingelt (Kinderzimmer) → vor der Tür die Mathearbeit, doppelt
sh(E[7] + 0.1, (t, q) => { const tc = wz("tür", 7, 0.42) - 0.35; cut(t, Z[7]);
  if (t < tc) { S.zimmerNacht(); B.Rq.weckerZeichnen("00:00", true); const auf = t > wz("klingelt", 7, 0.25) - 0.1; const [k0, d] = S.BETT_KZ(); B.Rq.ZIMMER.decke.visible = true; if (!auf) { ich.userData.s.an = { decke: "#2a62d8" }; liegt(ich, k0, d, t); } else stell(ich, S.ZI(0.7, 0, 0.6), Math.PI / 4 + Math.PI, { ges: "geschockt", armL: 0.6, armR: 0.6, handL: "offen", handR: "offen", symbol: "!" });
    if (auf) Z_.plus = { text: TXT("DING DONG!", "DING DONG!"), t0: wz("klingelt", 7, 0.25), farbe: "gelb" }; karte("0:00", "12:00 AM"); kamera.fahrt(anteil(t, Z[7], tc), S.ZI(-1.9, 5.8, -4.6), S.ZI(-1.7, 5.6, -4.4), S.ZI(-1.6, 2.4, 2.4), S.ZI(-1.0, 2.5, 1.8), 54); if (auf) { const ta = wz("klingelt", 7, 0.25) - 0.1; cut(t, ta); nahK(anteil(t, ta, tc), ich, 5.6, -0.5, 0.3, 44); } }
  else { cut(t, tc); S.nacht(); kasten(); H.tuerAuf(1); const td = wz("doppelt", 7, 0.9) - 0.2; stell(ich, VOR(0.75, 0.12, -0.2), Math.PI / 2, { ges: t > td ? "geschockt" : "staunen", kopfNeig: 0.18, armL: 0.5, armR: 0.5, zielR: t > td ? "wange" : undefined, zielL: t > td ? "wange" : undefined, handL: "offen", handR: "offen" });
    legen(MATHE, VOR(2.7, 1.12, -0.75), Math.PI / 2, -0.75); DOPPEL[0].visible = true; DOPPEL[0].position.copy(VOR(2.7, 0.57, -0.75)); if (t > td - 0.05) { const h = 1.8 * (1 - B.ease((t - td) / 0.25)); DOPPEL[1].visible = true; DOPPEL[1].position.copy(VOR(2.7, 0.57 + h, 0.95)); legen(MATHE2, VOR(2.7, 1.12 + h, 0.95), Math.PI / 2, -0.75); karte("× 2", "× 2", "rot"); }
    kamera.fahrt(anteil(t, tc, E[7]), VOR(10.4, 5.0, -2.2), VOR(9.6, 4.8, -1.9), VOR(1.5, 2.1, 0.1), VOR(1.6, 2.0, 0.1), 46); } });
// 8 Dahinter 20.000 Pakete, höher als unser Haus (Kamera steigt hinter dir hoch)
sh(E[8] + 0.12, (t, q) => { S.nacht(); cut(t, Z[8]); kasten({ weg: true }); BERG.setzen(1); H.tuerAuf(1); const p = VOR(7.2, 0.12, -0.6); stell(ich, p, Math.PI / 2 + 0.2, { ges: "panik", armL: 1.2, armR: 1.2, handL: "offen", handR: "offen" }); const tz = wz("zwanzigtausend", 8, 0.2);
  Z_.zaehler = { wert: Math.round(B.zaehlen(t, tz - 0.3, tz + 1.0, 0, 20000)), einheit: "", farbe: "rot", vorzeichen: false };
  const tc = tz + 0.9; if (t < tc) kamera.fahrt(anteil(t, Z[8], tc), VOR(-0.2 + 0.6, 6.6, -9.5), VOR(0.6, 7.6, -11.5), VOR(9, 4, 2), VOR(9, 6.5, 2), 56);
  else { cut(t, tc); stell(ich, VOR(5.4, 0.12, -3), Math.PI / 2 + 0.2, { ges: "panik", zielL: "wange", zielR: "wange", handL: "offen", handR: "offen" }); kamera.fahrt(anteil(t, tc, E[8]), VP(-11, 24, HZ - 58), VP(-13, 30, HZ - 62), VP(-8, 7, HZ - 14), VP(-9, 6, HZ - 10), 54); } });
// 9 Um sieben muss die Straße frei sein, sonst kommt kein Krankenwagen durch
sh(E[9] + 0.1, (t, q) => { S.nacht(); cut(t, Z[9]); kasten({ weg: true }); BERG.setzen(1); SANI.visible = true; SANI.position.copy(VP(0, 0.08, HZ + 52)); SANI.rotation.y = Math.PI; karte(TXT("NOCH 7 STUNDEN", "7 HOURS LEFT"), "", "rot"); const p = VP(-3.9, 0.1, HZ + 57); stell(leute[4], p, richt(p, VP(1, 0, HZ + 68)), { ges: "nervoes", armL: 1.6, armR: 1.6, handL: "offen", handR: "offen" });
  kamera.fahrt(q, VP(3.4, 5.6, HZ + 71), VP(2.8, 6.6, HZ + 70), VP(-1.0, 4.6, HZ + 50), VP(-1.0, 6.0, HZ + 48), 54); });
const SANIR = 0;
// 10 Papa wecken: „Hol dein Paket ab!“
const ELT = (t, pp = {}) => { S.innen(SZ, 15, "#ffd8b0", 9); const [k, d] = SZ.bett(1); papa.userData.s.an = { decke: "#5a78d8" }; return [k, d]; };
sh(E[10] + 0.06, (t, q) => { cut(t, Z[10]); const [k, d] = ELT(t); liegt(papa, k, d, t); const mk = SZ.bett(-1); mama.userData.s.an = { decke: "#5a78d8" }; liegt(mama, mk[0], mk[1], t + 1); const p = SZ.pos(3.7, 0, -0.5); const r = 0.12 * Math.sin(t * 16); stell(ich, p, -0.95, { spricht: t > wz("hol", 10, 0.5) - 0.1, ges: t > wz("hol", 10, 0.5) - 0.1 ? "schreien" : "panik", armL: 1.5 + r, armR: 1.5 - r, handL: "offen", handR: "offen", neig: 0.15 });
  kz(k.clone().add(V(0.3, 1.3, 0.5)), "Zzz", "#ffffff", 0.5); kamera.fahrt(q, SZ.pos(0.6, 6.2, 5.2), SZ.pos(0.8, 6.0, 4.7), SZ.pos(2.35, 2.4, -2.4), SZ.pos(2.45, 2.5, -2.4), 50); });
// 11 Papa: „Welches Paket? Das hab ich doch weggeworfen!“
sh(E[11] + 0.1, (t, q) => { cut(t, Z[11]); S.innen(SZ, 15, "#ffd8b0", 9); const p = SZ.pos(3.6, 0, 1.6); papa.userData.s.an = {}; stell(papa, p, -0.55, { spricht: true, ges: t < wz("das", 11, 0.45) ? "verwirrt" : "frech", armL: 1.15, armR: 1.15, handL: "offen", handR: "offen", kopfNeig: -0.03 }); stell(ich, SZ.pos(0.6, 0, 3.4), 2.2, { ges: "genervt", zielL: "huefte", armR: 0.4 });
  const k = kopf(papa, -0.75); kamera.fahrt(q, SZ.pos(0.2, 4.6, 5.0), SZ.pos(0.5, 4.6, 4.7), k, k, 44); });
// 12 Zurückwerfen? Heute Ruhe – aber morgen kommt noch mehr (Berg wächst in der Vorstellung auf das Doppelte)
sh(E[12] + 0.1, (t, q) => { S.nacht(); cut(t, Z[12]); const tm = wz("aber", 12, 0.6) - 0.15; BERG.setzen(1, t > tm ? B.easeIO(anteil(t, tm, tm + 0.9)) : 0); kasten(t < tm ? { weg: true } : { pos: KN, ry: -Math.PI / 2 });   // die Kamera stünde sonst im Kasten
  if (t < tm) { const p = KN.clone().add(V(-0.35 + 0, 0, 0)); const pi = VOR(8.6, 0.12, -2.8); stell(ich, pi, 0.5, { spricht: true, ges: "skeptisch", armL: 1.1, armR: 1.1, handL: "offen", handR: "offen", kopfDreh: 0.25 }); PAKN.visible = true; PAKN.position.copy(Fg.handPos(ich, true).lerp(Fg.handPos(ich, false), 0.5)).add(V(0.15, 0.0, 0.5)); PAKN.rotation.set(0, 0.35, 0); const k = kopf(ich, -0.8); kamera.fahrt(anteil(t, Z[12], tm), k.clone().add(V(-0.6, 0.5, 6.4)), k.clone().add(V(-0.5, 0.4, 5.6)), k.clone().add(V(0.35, 0, 0)), k.clone().add(V(0.3, 0, 0)), 46); }
  else { cut(t, tm); stell(ich, VOR(6.2, 0.12, -6), Math.PI / 2 + 0.3, { ges: "panik", armL: 1.4, armR: 1.4, handL: "offen", handR: "offen" }); Z_.zaehler = { wert: Math.round(B.zaehlen(t, tm, tm + 1.0, 20000, 40000)), einheit: "", farbe: "rot", vorzeichen: false }; kamera.fahrt(anteil(t, tm, E[12]), VP(-12, 13, HZ - 50), VP(-14, 18, HZ - 56), VP(-4, 9, HZ - 14), VP(-3, 13, HZ - 12), 56); } });
const KN = VOR(8.2, 0.12, 2.2);   // nachts steht der Kasten neben dem Berg im Vorgarten sichtbar
// 13 Oder abschrauben – dann muss ich da heute durch (Gesicht groß, Schraubenzieher)
sh(Z[14] - 0.06, (t, q) => { S.nacht(); cut(t, Z[13]); BERG.setzen(1); kasten({ pos: KN, ry: -Math.PI / 2 }); const pi = KN.clone().add(V(-0.3, 0, -3.0)); const th = wz("dann", 13, 0.55); stell(ich, pi, -0.55, { spricht: true, ges: t > th ? "ernst" : "nachdenklich", armR: 1.9, armL: 0.4, zielR: pi.clone().add(V(-0.85, 2.3, -0.95)), kopfDreh: t > th ? 0 : 0.2 }); const h = Fg.handPos(ich, true); legen(DREHER, h.add(V(0, 0.3, 0.1)), 0, 0, 0.12);
  const k = kopf(ich, -0.45); kamera.fahrt(q, k.clone().add(V(-5.2, 0.6, 4.4)), k.clone().add(V(-4.0, 0.3, 3.0)), k.clone().add(V(0.1, -0.1, 0.55)), k.clone().add(V(0.05, 0, 0.1)), 42); });
// 14 Schraubenzieher: Kasten kippt · an jeder Tür: Das hier gehört dir!
const NB_T = H.nachbarn.filter(n => n.seite < 0 && Math.abs(n.z - HZ) < 45).sort((a, b) => Math.abs(a.z - HZ) - Math.abs(b.z - HZ)).slice(0, 2);
const anTuer = (t, k, wer, ges, t0) => { const n = NB_T[k]; const P = (x, y, z) => VP(n.front + x, y, n.z + z); const pw = P(1.0, 0.12, -0.2), pi = P(3.6, 0.12, 0.9); const g = B.ease((t - t0 - 0.15) / 0.3); stell(wer, pw, richt(pw, pi), { ges, armL: 0.6 + 0.5 * g, armR: 0.6 + 0.5 * g, handL: "offen", handR: "offen" }); stell(ich, pi, richt(pi, pw), { spricht: true, ges: "ernst", armL: 1.35, armR: 1.35, handL: "offen", handR: "offen" });
  PAKN.visible = true; const a = Fg.handPos(ich, true).lerp(Fg.handPos(ich, false), 0.5).add(V(-0.35, 0.1, 0)), b = Fg.handPos(wer, true).lerp(Fg.handPos(wer, false), 0.5).add(V(0.45, 0.15, 0.1)); PAKN.position.copy(a.lerp(b, g)); PAKN.rotation.set(0, wer.rotation.y, 0); return P; };
sh(E[14] + 0.1, (t, q) => { S.nacht(); const t1 = wz("klingle", 14, 0.35) - 0.25, t2 = t1 + (E[14] + 0.1 - t1) * 0.36, t3 = t1 + (E[14] + 0.1 - t1) * 0.68; cut(t, Z[14]);
  if (t < t1) { BERG.setzen(1); const kipp = -1.45 * Math.pow(anteil(t, t1 - 0.6, t1 - 0.05), 2); kasten({ pos: KN, ry: -Math.PI / 2, kipp }); const pi = KN.clone().add(V(-0.2, 0, -2.3)); stell(ich, pi, 0.35, { ges: "wuetend", neig: 0.12, armR: 1.4, armL: 0.6, zielR: KN.clone().add(V(-0.3, 1.9, -1.35)) }); legen(DREHER, Fg.handPos(ich, true).add(V(0, 0, 0.35)), 0, Math.PI / 2, t * 9); kamera.fahrt(anteil(t, Z[14], t1), KN.clone().add(V(-5.4, 4.0, 3.2)), KN.clone().add(V(-5.0, 3.8, 2.8)), KN.clone().add(V(0, 2.4, -1.2)), KN.clone().add(V(0, 2.2, -1.2)), 48); }
  else { BERG.setzen(1 - 0.75 * anteil(t, t1, E[14])); kasten({ weg: true }); const k = t < t2 ? 0 : t < t3 ? 1 : 2; cut(t, t1); cut(t, t2); cut(t, t3);
    if (k < 2) { const P = anTuer(t, k, [leute[1], leute[5]][k], ["peinlich", "staunen"][k], k ? t2 : t1); kamera.fahrt(anteil(t, k ? t2 : t1, k ? t3 : t2), P(7.4, 4.8, -6.6), P(7.0, 4.7, -6.2), P(2.0, 3.0, 0.2), P(2.0, 3.0, 0.2), 48); }
    else { const pp = VOR(1.6, 0.12, -0.6), pi = VOR(4.4, 0.12, 0.6); H.tuerAuf(1); const g = B.ease((t - t3 - 0.1) / 0.3); stell(papa, pp, richt(pp, pi), { ges: "peinlich", armL: 1.1, armR: 1.1, handL: "offen", handR: "offen" }); stell(ich, pi, richt(pi, pp), { spricht: true, ges: "frech", armL: 1.35, armR: 1.35, handL: "offen", handR: "offen" }); PAKP.visible = true; const a = Fg.handPos(ich, true).lerp(Fg.handPos(ich, false), 0.5).add(V(-0.35, 0.1, 0)), b = Fg.handPos(papa, true).lerp(Fg.handPos(papa, false), 0.5).add(V(0.5, 0.15, 0.1)); PAKP.position.copy(a.lerp(b, g)); PAKP.rotation.set(0, papa.rotation.y, 0);
      kamera.fahrt(anteil(t, t3, E[14]), VOR(8.0, 5.0, -7.0), VOR(7.7, 4.9, -6.6), VOR(2.8, 3.1, 0), VOR(2.8, 3.1, 0), 48); } } });
// 15 Um sieben ist die Straße frei (Krankenwagen fährt durch) – und du schreibst zwei Mathearbeiten
sh(E[15] + 0.12, (t, q) => { const tc = wz("und", 15, 0.5) - 0.12; cut(t, Z[15]);
  if (t < tc) { S.morgen(); kasten({ weg: true }); karte("7:00", "7:00 AM", "gruen"); SANI.visible = true; SANI.position.copy(VP(0, 0.08, HZ - 30 + 33 * anteil(t, Z[15], tc))); SANI.rotation.y = SANIR; stell(ich, VP(-6.7, 0.3, HZ + 0.5), Math.PI * 0.62, { ges: "lachen", armR: 2.6 + 0.3 * Math.sin(t * 9), handR: "offen", armL: 0.4 }); stell(opa, VP(-7.9, 0.3, HZ - 3), Math.PI * 0.62, { ges: "froh", armR: 2.2, handR: "daumen", armL: 0.3 });
    kamera.fahrt(anteil(t, Z[15], tc), VP(5.4, 5.2, HZ + 24), VP(5.2, 5.0, HZ + 23), VP(-3.2, 2.6, HZ - 4), VP(-3.2, 2.6, HZ - 4), 54); }
  else { cut(t, tc); klasse(); tafelK(["× 2"]); stell(lehrer, KLP(-0.4, 0, -5.2), 0.1, { ges: "froh", zielL: "huefte", armR: 1.7, handR: "zeigen" }); sitzt(ich, 4, { ges: "schwitzen", armL: 0.9, armR: 0.9 + 0.12 * Math.sin(t * 17), neig: 0.12 }); ich.rotation.y = Math.PI * 0.6; for (const [m, dx] of [[MATHE, -0.55], [MATHE2, 0.45]]) { legen(m, KLP(0 + dx, 1.97, 2.2), Math.PI, -Math.PI / 2 + 0.02); }
    sitzt(kinder[0], 1, { ges: "schadenfroh" }); kinder[0].rotation.y = 0.3; kamera.fahrt(anteil(t, tc, E[15]), KLP(3.0, 4.4, 1.2), KLP(2.7, 4.2, 1.4), KLP(-0.2, 2.6, 2.6), KLP(-0.2, 2.6, 2.6), 50); } });
// 16 Nur ein kleines Paket liegt noch da
sh(Z[17] - 0.06, (t, q) => { S.morgen(); cut(t, Z[16]); kasten({ weg: true }); KLEIN.visible = true; const pk = VOR(4.2, 0.5, 0); KLEIN.position.copy(pk); KLEIN.rotation.set(0, 0.4, 0); stell(ich, VOR(6.5, 0.12, 0.9), richt(VOR(6.5, 0, 0.9), pk) - 0.4, { ges: "verwirrt", armL: 0.4, armR: 0.4, neig: 0.12, kopfNeig: 0.15 }); H.tuerAuf(0.0);
  kamera.fahrt(q, VOR(8.4, 3.0, -8.4), VOR(7.6, 2.4, -6.4), VOR(5.4, 1.9, 0.6), VOR(5.2, 1.7, 0.6), 48); });
// 17 Es ist mein Eis. Aber doppelt. – hinten geht der Kanzler im Schlafanzug mit seinem Paket nach Hause
sh(DAUER + 1, (t, q) => { S.morgen(); cut(t, Z[17]); kasten({ weg: true }); const td = wz("doppelt", 17, 0.8) - 0.2; const p = VOR(7.4, 0.12, 0); stell(ich, p, Math.PI / 2 - 0.15, { spricht: true, ges: t > td ? "lachen" : "staunen", armR: 2.0, armL: t > td ? 2.0 : 0.6, huepf: t > td ? 0.25 * Math.abs(Math.sin((t - td) * 7)) : 0 });
  legen(EIS[0], Fg.handPos(ich, true).add(V(0.12, -0.25, 0)), 0); if (t > td) { legen(EIS[1], Fg.handPos(ich, false).add(V(0.12, -0.25, 0)), 0); EIS[1].scale.setScalar(1.3 * B.ease((t - td) / 0.15) + 0.01); }
  geh(kanzlerP, VOR(4.2, 0.12, -10.5), VOR(4.2, 0.12, 6.5), t, Z[17], DAUER + 0.6, { ges: "muede", armL: 1.1, armR: 1.1, handL: "offen", handR: "offen" }); PAKP.visible = true; kanzlerP.updateMatrixWorld(true); PAKP.position.copy(Fg.handPos(kanzlerP, true).lerp(Fg.handPos(kanzlerP, false), 0.5)).add(V(0, 0.1, 0.45)); PAKP.rotation.set(0, 0, 0);
  const k = kopf(ich, -0.6); kamera.fahrt(q, k.clone().add(V(6.2, 0.4, 0.9)), k.clone().add(V(7.0, 0.7, 1.3)), k, k.clone().add(V(0, -0.1, 0)), 44); });

const TEILE = [MATHE, MATHE2, ZAHN, REFORM, ...BRIEFE, ...EIS, STEUER, ...DOPPEL, KLEIN, PAKP, PAKN, SANI, LIMO, DREHER];
B.start({ eigeneAutos: true, nach: () => { S.nach(); MENGE.im.visible = MENGE_AN; },
  grund: (t) => { S.grund(t); MENGE_AN = false; TEILE.forEach(o => { o.visible = false; }); [MATHE, MATHE2, ZAHN, REFORM, ...BRIEFE].forEach(o => o.scale.setScalar(1)); EIS.forEach(e => e.scale.setScalar(1.2)); BERG.setzen(0); H.tuerAuf(0); kasten({ weg: true }); papa.userData.s.an = {}; mama.userData.s.an = {}; ich.userData.s.an = {}; } });
