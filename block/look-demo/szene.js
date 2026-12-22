// Folge 21 „Die Geisterarmee“ – Art Geschichte (3-Tage-Wechsel 15.12., #51/#52): Frankreich 1944, Täuschung statt Kampf (keine Gewalt im Bild).
// Neutraler Erzähler (Orus) in der Du-Form, Opa (Gacrux). 2D-Figuren in der 3D-Welt (#59): du = Junge 1944 (ROLLEN.junge44), Opa aus der Familie,
// Soldaten = ROLLEN.soldat44 (Stahlhelm). Neue Bibliothek: geisterarmee.js (Gummipanzer, Lautsprecher-Laster, Pumpe, Zelte, Funkgerät, NORMANDIE, RHEIN).
// Hook: vier Soldaten heben einen Panzer → Opa glaubt es nicht → Nacht: 50 Panzer, Motorenlärm aus dem Wald → Lautsprecher → Gummi, 42 kg →
// Geisterarmee (1.100, Künstler), Gummi/Lärm/Funk → Taschenlampe, Wachposten: psst → Feind mit Fernglas → Rhein März 1945, 600 Attrappen →
// echte Armee setzt woanders über → 40 Jahre geheim → Opa erzählt jedem, er habe einen Panzer allein hochgehoben (letztes Bild: tut er).
import * as B from "../folge.js";
B.neuerLook({ haut: Number(new URLSearchParams(location.search).get("haut") ?? 0) || undefined });
import { NORMANDIE as N, RHEIN as R, panzer, pumpe } from "../geisterarmee.js";
const { V, sh, licht, kamera, Fg, Al, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const { opa } = await import("../bibliothek-2d/figuren.js");
const { ROLLEN } = await import("../bibliothek-2d/rollen.js");
const THREE = B.THREE, EN_ = B.SPRACHE === "en";
const EN = { panzer: "tank", "1944": "1944", zehn: "ten", dreißig: "thirty", tonnen: "tons", tisch: "table", grinst: "grins", stark: "strong", unsinn: "nonsense", nacht: "night",
  leer: "empty", fünfzig: "fifty", motoren: "engines", niemand: "nobody", lautsprecher: "speakers", zwanzig: "twelve", siehst: "watch", drückst: "push", echte: "real", gummi: "rubber", nach: "gives", zweiundvierzig: "ninety-three",
  luftmatratze: "mattress", geisterarmee: "ghost", elfhundert: "eleven", künstler: "artists", lärm: "noise", funksprüchen: "radio", armee: "army", taschenlampe: "flashlight",
  entdeckt: "spotted", mund: "lips", wort: "word", feind: "enemy", gummipanzer: "tank", märz: "march", sechshundert: "six", rhein: "rhine", dorthin: "there", woanders: "elsewhere",
  vierzig: "forty", geheim: "secret", opa: "grandpa", stolz: "proudly", allein: "myself" };
const wz = (w, i, frac = 0.4) => { try { return B.F.wz(EN_ ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { return Z[i] + frac * (E[i] - Z[i]); } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en: en || de }), einheit: "", farbe }; };
const plus = (de, en, t0, farbe = "gelb") => { Z_.plus = { text: B.T({ de, en: en || de }), t0, farbe }; };
const FONT = (px) => `900 ${px}px 'Inter Display', Inter, sans-serif`;
const P = N.pos, RP = R.pos;

// ---- Figuren (1944) ----
const ich = Fg.figur({ ...ROLLEN.junge44, aufloesung: 1.4 }); ich.name = "ich";
const TRAEGER_SK = 1.0; const SOLD = ["#f0c8a8", "#e0b090", "#c89068", "#8a5a3a"].map((haut, i) => Fg.figur({ ...ROLLEN.soldat44, skala: TRAEGER_SK, aufloesung: 1.25, haut, haare: ["#4a3420", "#2a1a10", "#8a5a30", "#1a1410"][i] }));
const WACHE = Fg.figur({ ...ROLLEN.soldat44, aufloesung: 1.3, haut: "#f0c8a8", haare: "#6a4a30", schnurrbart: true, skala: 1.08 });
const MALER = Fg.figur({ ...ROLLEN.soldat44, aufloesung: 1.25, stahlhelm: null, kappe: null, haare: "#3a2414", frisur: "locken", brille: true, haut: "#e8c0a0" });
const FUNKER = Fg.figur({ ...ROLLEN.soldat44, aufloesung: 1.3, stahlhelm: null, kopfhoerer: true, kopfhoererFarbe: "#2a2a28", haare: "#6a4a28", frisur: "kurz", haut: "#f0c8a8" });
const NACHBARN = [Fg.figur({ ...ROLLEN.bauer44 }), Fg.figur({ ...ROLLEN.oma2, kleid: "#5a6a8a", schal: "#c8a04a" }), Fg.figur({ ...ROLLEN.junge44, hemd: "#c8d8e8", haare: "#c8a050", skala: 0.68 })];
const ALLE_F = [ich, opa, ...SOLD, WACHE, MALER, FUNKER, ...NACHBARN];

// ---- Licht ----
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uAbend.value = 0; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const abend = () => { Wt.U.uTag.value = 0.45; Wt.U.uAbend.value = 1; Wt.U.uWolken.value = 0; Wt.hemi.intensity = 1.0; Wt.hemi.color.set("#ffd0b0"); Wt.hemi.groundColor.set("#5a4a40"); };
const nacht = () => { lager(true); Wt.U.uTag.value = 0; Wt.U.uAbend.value = 0; Wt.U.uWolken.value = 0; Wt.hemi.intensity = 0.8; Wt.hemi.color.set("#8a98d8"); Wt.hemi.groundColor.set("#2a2a30"); };
const morgen = () => { Wt.U.uTag.value = 0.7; Wt.U.uAbend.value = 0.6; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.1; Wt.hemi.color.set("#e8e0ff"); Wt.hemi.groundColor.set("#6a6050"); };
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const abendLicht = () => licht(1.3, "#ffc08a", 1.0, "#a8b0ff");
const nachtLicht = () => licht(1.15, "#c8d4ff", 1.0, "#8aa8ff");
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = Math.max(Wt.grade.uniforms.uWisch.value, B.wisch(t, Z[i] - 0.06 + d)); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); return f; };
const zu = (von, nach) => Math.atan2(nach.x - von.x, nach.z - von.z);
const kopf = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
const redet = (t, ges = "froh") => (Fg.mund(t) === "reden" ? "reden" : ges);
const Y = 0.08;   // Wiesenboden

// ---- Der eine Gummipanzer + Träger: 4 Soldaten an den Ecken, im Panzer-Bezug (Länge entlang lokal z) ----
const EZ = N.EINZEL; const E0 = P(-46, 0, 16), E0L = V(-46, 0, 16);
const ECKEN = [[-3.3, 5.4], [3.3, 5.4], [-3.3, -5.4], [3.3, -5.4]];   // unter den Ketten: Panzer über den Köpfen
const tragen = (t, ry, hoch, o = {}) => { EZ.visible = true; EZ.position.copy(E0L).add(V(0, hoch, 0)); EZ.rotation.set(0, ry, 0.03 * Math.sin(t * 2.2) * (hoch > 0.3 ? 1 : 0));
  const geh = o.geh ?? 0; ECKEN.forEach(([lx, lz], i) => { const c = Math.cos(ry), s = Math.sin(ry); const x = lx * c + lz * s, z = -lx * s + lz * c;
    if (o.ohne === i) return; const sp = V(E0.x + x, Y, E0.z + z); stellen(SOLD[i], sp, o.blick ? zu(sp, o.blick) : ry + Math.PI / 2, { ges: o.ges?.(i) ?? (i === 1 ? "grinsen" : "froh"), armL: 0.4 + 2.3 * kl(hoch / 5.6), armR: 0.4 + 2.3 * kl(hoch / 5.6), armLz: 0, armRz: 0, handL: "offen", handR: "offen",
      lauf: geh, phase: t * 6 + i, atmen: t + i }); }); };

// ---- Schallringe aus den Lautsprechern ----
const RINGE = []; const RMAT = new THREE.MeshBasicMaterial({ color: new THREE.Color(1.6, 1.5, 1.1), transparent: true, opacity: 0.5, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending });
for (let i = 0; i < 18; i++) { const m = new THREE.Mesh(new THREE.TorusGeometry(1, 0.05, 6, 48), RMAT.clone()); m.visible = false; Wt.scene.add(m); RINGE.push(m); }
const schall = (t, laster, an = true) => { laster.updateMatrixWorld(true); const tr = laster.userData.trichter; const dir = V(1, 0, 0).transformDirection(laster.matrixWorld);
  RINGE.forEach((m, i) => { if (!an) { m.visible = false; return; } const k = i % tr.length, ph = ((t * 0.9 + Math.floor(i / tr.length) / 3) % 1);
    const p = laster.localToWorld(tr[k].clone()); m.visible = true; m.position.copy(p).addScaledVector(dir, 1 + ph * 9); m.lookAt(m.position.clone().add(dir));
    m.scale.setScalar(1.2 + ph * 2.6); m.material.opacity = 0.28 * (1 - ph); }); };

// ---- Lagerlaternen (Nacht): warme Punktlichter + Glas ----
const LAGER = [P(58, 7.0, 26), P(-12, 6.5, 38), P(22, 6.5, 33)].map(p => { const l = new THREE.PointLight("#ffc880", 0, 46, 1.6); l.position.copy(p); Wt.scene.add(l);
  const gl = new THREE.Mesh(new THREE.SphereGeometry(0.35, 12, 8), new THREE.MeshBasicMaterial({ color: new THREE.Color(4, 3, 1.6) })); gl.position.copy(p); Wt.scene.add(gl);
  const st = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.1, p.y, 8), new THREE.MeshStandardMaterial({ color: "#3a3a30" })); st.position.set(p.x, p.y / 2 - 0.3, p.z); Wt.scene.add(st); return { l, gl, st }; });
const lager = (an) => LAGER.forEach(({ l, gl, st }) => { l.intensity = an ? 150 : 0; gl.visible = st.visible = true; gl.material.color.setRGB(an ? 4 : 0.3, an ? 3 : 0.3, an ? 1.6 : 0.25); });
// ---- Taschenlampe (Wache) ----
const LAMPE = (() => { const g = new THREE.Group(); const k = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.12, 0.7, 12), new THREE.MeshStandardMaterial({ color: "#3a3e30", roughness: 0.5 }));
  k.rotation.x = Math.PI / 2; g.add(k); const gl = new THREE.Mesh(new THREE.CircleGeometry(0.15, 14), new THREE.MeshBasicMaterial({ color: new THREE.Color(4, 3.6, 2.6) })); gl.position.z = 0.36; g.add(gl); Wt.scene.add(g); return g; })();
const KEGEL = Wt.kegel("#fff0c8", 0.32, 30, 3.2);
const leuchte = (f, ziel, re = true) => { f.updateMatrixWorld(true); const h = Fg.handPos(f, re); LAMPE.visible = true; LAMPE.position.copy(h); LAMPE.lookAt(ziel); KEGEL.visible = true; KEGEL.userData.richte(h, ziel); };

// ---- Vollbild-Tafeln vor der Kamera (Fernglas-Maske, Karte, Akte) ----
const vorKamera = (m, abst = 4) => { const c = Wt.cam; const h = 2 * abst * Math.tan(c.fov * Math.PI / 360), w = h * c.aspect; m.visible = true;
  m.position.copy(c.position).add(V(0, 0, -abst).applyQuaternion(c.quaternion)); m.quaternion.copy(c.quaternion); m.scale.set(w / m.userData.w, h / m.userData.h, 1); };
const vollbild = (w, h, px, transparent = false) => { const m = Al.leinwand(w, h, { leuchtet: true, hell: 1, px }); m.material.transparent = transparent; m.material.depthTest = false; m.material.depthWrite = false; m.renderOrder = 999; m.userData.w = w; m.userData.h = h; Wt.scene.add(m); return m; };
const FERNGLAS = B.tafel(720, true);
FERNGLAS.userData.zeichne((x, w, h) => { x.fillStyle = "#050608"; x.fillRect(0, 0, w, h); x.globalCompositeOperation = "destination-out";
  const r = w * 0.36; for (const cx of [w * 0.3, w * 0.7]) { const g = x.createRadialGradient(cx, h * 0.5, r * 0.82, cx, h * 0.5, r); g.addColorStop(0, "rgba(0,0,0,1)"); g.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = g; x.beginPath(); x.arc(cx, h * 0.5, r, 0, 7); x.fill(); }
  x.globalCompositeOperation = "source-over"; x.strokeStyle = "rgba(255,255,255,0.25)"; x.lineWidth = 3; x.beginPath(); x.moveTo(w * 0.5, h * 0.44); x.lineTo(w * 0.5, h * 0.56); x.moveTo(w * 0.44, h * 0.5); x.lineTo(w * 0.56, h * 0.5); x.stroke(); }, "fg");
// Karte vom Rhein: Fluss von oben nach unten, links Attrappen (bei q1 rote Pfeile dorthin), rechts unten die echte Überquerung (grüne Pfeile bei q2)
const KARTE = B.tafel(900);
const karteZeichnen = (q1, q2) => KARTE.userData.zeichne((x, w, h) => {
  x.fillStyle = "#e8dcbc"; x.fillRect(0, 0, w, h); const r = (s => () => (s = (s * 16807) % 2147483647) / 2147483647)(5);
  for (let i = 0; i < 260; i++) { x.fillStyle = `rgba(120,100,60,${0.04 + r() * 0.06})`; x.fillRect(r() * w, r() * h, 3 + r() * 6, 3 + r() * 6); }
  for (let i = 0; i < 40; i++) { x.fillStyle = "rgba(90,130,70,0.28)"; x.beginPath(); x.ellipse(r() * w, r() * h, 20 + r() * 40, 14 + r() * 26, r() * 3, 0, 7); x.fill(); }
  // Rhein als geschwungenes Band
  x.strokeStyle = "#4a7ab0"; x.lineWidth = w * 0.09; x.lineCap = "round"; x.beginPath(); x.moveTo(w * 0.52, -20); x.bezierCurveTo(w * 0.3, h * 0.3, w * 0.75, h * 0.55, w * 0.48, h + 20); x.stroke();
  x.strokeStyle = "#7aa8d8"; x.lineWidth = w * 0.03; x.stroke();
  x.fillStyle = "#2a4a7a"; x.font = `italic 800 ${Math.round(w * 0.06)}px Georgia, serif`; x.save(); x.translate(w * 0.56, h * 0.2); x.rotate(1.25); x.fillText(B.T({ de: "RHEIN", en: "RHINE" }), 0, 0); x.restore();
  // Attrappen (links oben): kleine Panzer-Symbole
  const panz = (cx, cy, s, c) => { x.fillStyle = c; x.strokeStyle = "#1a1a1a"; x.lineWidth = 3; x.beginPath(); x.roundRect(cx - s, cy - s * 0.45, s * 2, s * 0.9, s * 0.2); x.fill(); x.stroke(); x.beginPath(); x.arc(cx, cy - s * 0.45, s * 0.45, Math.PI, 0); x.fill(); x.stroke(); x.fillRect(cx, cy - s * 0.62, s * 1.1, s * 0.14); };
  for (let i = 0; i < 9; i++) panz(w * (0.1 + (i % 3) * 0.1), h * (0.2 + Math.floor(i / 3) * 0.06), w * 0.032, "#6a7a4a");
  x.fillStyle = "#1a1a1a"; x.font = FONT(Math.round(w * 0.05)); x.textAlign = "center"; x.fillText(B.T({ de: "GUMMI", en: "RUBBER" }), w * 0.2, h * 0.16);
  // rote Pfeile (Feind) von rechts oben zu den Attrappen
  const pfeil = (x0, y0, x1, y1, farbe, q) => { if (q <= 0) return; const xe = x0 + (x1 - x0) * q, ye = y0 + (y1 - y0) * q; x.strokeStyle = farbe; x.fillStyle = farbe; x.lineWidth = w * 0.022; x.lineCap = "round";
    x.beginPath(); x.moveTo(x0, y0); x.lineTo(xe, ye); x.stroke(); const a = Math.atan2(ye - y0, xe - x0), s = w * 0.05; x.beginPath(); x.moveTo(xe + Math.cos(a) * s, ye + Math.sin(a) * s); x.lineTo(xe + Math.cos(a + 2.4) * s, ye + Math.sin(a + 2.4) * s); x.lineTo(xe + Math.cos(a - 2.4) * s, ye + Math.sin(a - 2.4) * s); x.fill(); };
  pfeil(w * 0.92, h * 0.08, w * 0.42, h * 0.22, "#c8302a", q1); pfeil(w * 0.94, h * 0.3, w * 0.44, h * 0.3, "#c8302a", q1); pfeil(w * 0.9, h * 0.45, w * 0.46, h * 0.36, "#c8302a", q1);
  // echte Armee (unten links → über den Fluss nach rechts)
  if (q2 > 0) { for (let i = 0; i < 3; i++) pfeil(w * 0.12, h * (0.74 + i * 0.05), w * 0.86, h * (0.72 + i * 0.05), "#2a9a3a", q2); x.fillStyle = "#1a5a2a"; x.font = FONT(Math.round(w * 0.05)); x.fillText(B.T({ de: "ECHTE ARMEE", en: "REAL ARMY" }), w * 0.3, h * 0.69); }
}, "karte" + Math.round(q1 * 30) + "_" + Math.round(q2 * 30) + B.SPRACHE);
// Akte „STRENG GEHEIM“ mit Stempel
const AKTE = Al.leinwand(6, 8, { px: 768 }); AKTE.material.side = THREE.DoubleSide; Wt.scene.add(AKTE);
const akteZeichnen = (stempel) => AKTE.userData.zeichne((x, w, h) => { x.fillStyle = "#e8d8a8"; x.fillRect(0, 0, w, h); x.fillStyle = "#c8b07a"; x.fillRect(0, 0, w, h * 0.08);
  x.fillStyle = "#2a2a2a"; x.textAlign = "left"; x.font = `700 ${Math.round(w * 0.05)}px 'Courier New', monospace`;
  const z = B.T({ de: ["23rd HEADQUARTERS", "SPECIAL TROOPS", "", "OPERATION VIERSEN", "März 1945", "", "600 Attrappen", "2 Divisionen vorgetäuscht"], en: ["23rd HEADQUARTERS", "SPECIAL TROOPS", "", "OPERATION VIERSEN", "March 1945", "", "600 decoys", "2 divisions faked"] });
  z.forEach((s, i) => x.fillText(s, w * 0.08, h * 0.17 + i * w * 0.08));
  if (stempel > 0) { x.save(); x.translate(w * 0.5, h * 0.78); x.rotate(-0.22); x.scale(1 + (1 - stempel) * 0.8, 1 + (1 - stempel) * 0.8); x.globalAlpha = Math.min(1, stempel * 1.5);
    x.strokeStyle = "#c8282a"; x.lineWidth = w * 0.02; x.strokeRect(-w * 0.4, -h * 0.07, w * 0.8, h * 0.14); x.fillStyle = "#c8282a"; x.textAlign = "center"; x.textBaseline = "middle";
    x.font = FONT(Math.round(w * 0.1)); x.fillText(B.T({ de: "STRENG GEHEIM", en: "TOP SECRET" }), 0, 0); x.restore(); } }, "akte" + Math.round(stempel * 20) + B.SPRACHE);

// ---- Pinsel (Maler malt den Stern), Kiste/Tisch für die Akte ----
const PINSEL = (() => { const g = new THREE.Group(); const s = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.4, 8), new THREE.MeshStandardMaterial({ color: "#c89a5a" })); s.position.y = 0.5; g.add(s);
  const b = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.06, 0.35, 8), new THREE.MeshStandardMaterial({ color: "#f2f0e6" })); b.position.y = -0.3; g.add(b); Wt.scene.add(g); return g; })();
const KISTE = (() => { const m = new THREE.Mesh(new THREE.BoxGeometry(5, 2.4, 3.6), new THREE.MeshStandardMaterial({ color: "#6a5a3a", roughness: 0.9 })); Wt.scene.add(m); return m; })();
// zweiter Gummipanzer zum Aufpumpen (neben der Pumpe) und dritter für Opa (am Ende)
const AUF = panzer({ gummi: true }); AUF.position.copy(P(0, 0, 36)); AUF.rotation.y = Math.PI / 2; AUF.scale.setScalar(0.92); Wt.scene.add(AUF);
const OPA_P = panzer({ gummi: true }); OPA_P.scale.setScalar(0.62); Wt.scene.add(OPA_P);

// ---- Standorte ----
const TOR = P(-60, Y, 32), ICH0 = P(-59, Y, 33.5);       // du am Tor, Fahrrad daneben
const HAUS_T = P(-93.6, Y, 30), ICH_H = P(-88.8, Y, 31.5);  // Opas Haustür / du davor
const N_ICH = P(-58, Y, 30.5), N_OPA = P(-60.4, Y, 33.2);  // nachts am Tor
const NAH_P = N.ATTRAPPEN[36]; // vorderste Reihe, ganz links (x −53, z 13 → z 5,2…20,8)

// =================== Einstellungen ===================
// 0 Hook: 1944, Frankreich. Über deine Schulter: vier Soldaten heben sofort einen Panzer an → bei „siehst“ dein Gesicht → bei „Panzer“ Totale, Panzer oben
sh(E[0] + 0.06, (t, q) => { tag(); N.zeige(0); const ts = wz("siehst", 0, 0.45) - 0.15, tp = wz("panzer", 0, 0.8) - 0.3; const hoch = 5.6 * B.easeIO(kl((t - 0.05) / 1.4));
  tragen(t, Math.PI / 2, hoch, { blick: t < tp ? ICH0 : P(-30, 0, 30) });
  stellen(ich, ICH0, zu(ICH0, E0), { ges: t > tp ? "geschockt" : "staunen", armL: 0.4, armR: 0.5, symbol: t > tp + 0.3 ? "!!" : null });
  karte("1944 · FRANKREICH", "1944 · FRANCE");
  if (t < ts) kamera.fahrt(kl(t / ts), P(-61.8, 4.0, 37.6), P(-61.2, 4.2, 36.8), P(-47, 5.2, 17), P(-46.5, 5.6, 16.5), 54);
  else if (t < tp) { const k = ICH0.clone().add(V(0, 2.9, 0)); kamera.fahrt(kl((t - ts) / (tp - ts)), ICH0.clone().add(V(5.2, 3.3, -1.8)), ICH0.clone().add(V(4.4, 3.2, -1.5)), k, k, 46); }
  else kamera.fahrt(kl((t - tp) / (E[0] - tp)), P(-30, 6.5, 30), P(-32, 6.0, 28.5), P(-46, 4.2, 16), P(-46, 4.4, 16), 52);
  tagLicht(); wisch(t, 0, ts - Z[0] + 0.06); wisch(t, 0, tp - Z[0] + 0.06); });
// 1 Über dreißig Tonnen – sie drehen ihn um wie einen Tisch (Totale, Panzer dreht sich, Träger gehen mit)
sh(E[1] + 0.06, (t, q) => { tag(); N.zeige(0); const u = B.easeIO(kl((t - Z[1] - 0.4) / (E[1] - Z[1] - 0.6)));
  tragen(t, Math.PI / 2 + 1.1 * u, 5.6, { geh: u > 0 && u < 1 ? 1 : 0, blick: P(-22, 0, 41) }); stellen(ich, ICH0, zu(ICH0, E0), { ges: "staunen", armL: 0.4, armR: 0.4 });
  if (t > wz("tonnen", 1) - 0.3) karte(B.T({ de: "30 TONNEN?!", en: "30 TONS?!" }), "", "rot");
  kamera.fahrt(q, P(-20, 9, 42), P(-24, 8.5, 40), P(-46, 3.6, 16), P(-46, 3.8, 16), 54); tagLicht(); wisch(t, 1); });
// 2 Ein Soldat grinst dich an: „Wir Amerikaner sind eben sehr stark.“ (Über die Schulter auf den Soldaten; die anderen tragen weiter)
sh(E[2] + 0.06, (t, q) => { tag(); N.zeige(0); tragen(t, Math.PI / 2 + 1.1, 5.6, { ohne: 1, blick: ICH0 });
  const ps = P(-54.6, Y, 27.2); stellen(SOLD[1], ps, zu(ps, ICH0), { ges: t > wz("stark", 2) - 0.6 ? "zwinkern" : "grinsen", armR: 1.5, handR: "daumen", armL: 0.3, zielL: "huefte", spricht: t > wz("wir", 2) - 0.1 });
  stellen(ich, ICH0, zu(ICH0, ps), { ges: "staunen", armL: 0.4, armR: 0.4 });
  if (t > wz("stark", 2) - 0.3) plus("STARK!", "STRONG!", wz("stark", 2) - 0.3);
  const k = kopf(SOLD[1], -0.5); kamera.fahrt(q, ICH0.clone().add(V(-4.6, 4.2, 3.0)), ICH0.clone().add(V(-4.0, 4.0, 2.4)), k.clone().add(V(-0.5, -0.9, 0)), k.clone().add(V(-0.4, -0.8, 0)), 44); tagLicht(); Z_.vignette = 0.45; wisch(t, 2); });
// 3 Opa (Gacrux) vor seinem Haus: „Unsinn! Kein Mensch hebt einen Panzer hoch.“ (Abendrot)
sh(E[3] + 0.06, (t, q) => { abend(); N.zeige(0); EZ.visible = false;
  stellen(opa, HAUS_T, zu(HAUS_T, ICH_H), { spricht: true, ges: t < wz("mensch", 3) - 0.3 ? "wuetend" : "verwirrt", armR: t < wz("mensch", 3) - 0.2 ? 2.3 : 1.2, handR: t < wz("mensch", 3) - 0.2 ? "faust" : "zeigen", armL: 0.3, zielL: "huefte", neig: t < wz("mensch", 3) - 0.3 ? 0.35 : 0 });
  stellen(ich, ICH_H, zu(ICH_H, HAUS_T), { ges: "peinlich", armL: 0.9, armR: 0.9, handL: "offen", handR: "offen" });
  const k = kopf(opa, -0.6).lerp(kopf(ich, -0.3), 0.25); kamera.fahrt(q, P(-83.5, 4.3, 38.6), P(-84.4, 4.2, 37.6), k.clone().add(V(0, -0.5, 0)), k.clone().add(V(0, -0.4, 0)), 40); abendLicht(); wisch(t, 3); });
// 4 Nacht: du und Opa schleichen am Feldweg entlang der Hecke zurück (Mond, leise)
sh(E[4] + 0.06, (t, q) => { nacht(); N.zeige(50); EZ.visible = false; const z = 62 - 22 * q;
  stellen(ich, P(-72.6, Y, z), Math.PI, { lauf: 0.55, phase: t * 6, ges: "angst", armL: 0.5, armR: 0.5 }); stellen(opa, P(-71.0, Y, z + 3.2), Math.PI, { lauf: 0.55, phase: t * 6 + 1, ges: "ernst", armL: 0.4, armR: 0.4 });
  karte(B.T({ de: "NACHTS", en: "AT NIGHT" }), "");
  kamera.fahrt(q, P(-66, 3.4, z - 9), P(-66.5, 3.2, z - 8.2), P(-72, 2.6, z + 1.2), P(-72, 2.6, z + 1.4), 50); nachtLicht(); Z_.vignette = 0.55; wisch(t, 4); });
// 5 Durchs Tor: Gestern leer – jetzt stehen da fünfzig Panzer (Kran über eure Köpfe, Zähler 0 → 50)
sh(E[5] + 0.06, (t, q) => { nacht(); N.zeige(50); EZ.visible = false;
  stellen(ich, N_ICH, zu(N_ICH, P(0, 0, -10)), { ges: t > wz("fünfzig", 5) - 0.4 ? "geschockt" : "angst", armL: 0.4, armR: 0.4 }); stellen(opa, N_OPA, zu(N_OPA, P(0, 0, -10)), { ges: t > wz("fünfzig", 5) - 0.2 ? "staunen" : "ernst", armL: 0.3, armR: 0.3 });
  const tf = wz("fünfzig", 5) - 0.4; if (t < tf) karte(B.T({ de: "GESTERN: 0", en: "YESTERDAY: 0" }), "", "gelb");
  else Z_.zaehler = { wert: Math.round(B.zaehlen(t, tf, tf + 0.9, 0, 50)), einheit: B.T({ de: " PANZER", en: " TANKS" }), farbe: "rot", vorzeichen: false };
  kamera.fahrt(q, P(-67, 4.0, 37), P(-70, 13, 44), P(-58, 3.0, 30), P(-20, 2, -6), 54); nachtLicht(); wisch(t, 5); });
// 6 Aus dem Wald dröhnen Motoren und Ketten – ihr duckt euch hinter einen Panzer (Nahaufnahme, Schallringe ohne Quelle sichtbar)
sh(E[6] + 0.06, (t, q) => { nacht(); N.zeige(50); EZ.visible = false; const pi = P(-51.4, Y, 23.4), po = P(-54.2, Y, 21.2);
  stellen(ich, pi, zu(pi, P(-40, 0, -60)), { ges: "panik", armL: 1.2, armR: 1.2, handL: "offen", handR: "offen", huepf: 0.15 * Math.abs(Math.sin(t * 18)) }); stellen(opa, po, zu(po, P(-40, 0, -60)), { ges: "angst", armL: 0.5, armR: 0.5 });
  if (t > wz("motoren", 6) - 0.2) plus("BRUMMMM!", "VROOOOM!", wz("motoren", 6) - 0.2, "rot");
  const k = kopf(ich, -0.4).lerp(kopf(opa, -0.4), 0.5); kamera.fahrt(q, P(-48.0, 4.4, 32.5), P(-48.8, 4.2, 31.4), k, k, 48); nachtLicht(); Z_.vignette = 0.55; wisch(t, 6); });
// 7 Doch da ist niemand – nur riesige Lautsprecher auf einem Laster (Schallringe), 20 km weit
sh(E[7] + 0.06, (t, q) => { nacht(); N.zeige(50); EZ.visible = false; schall(t, N.LASTER, t > wz("lautsprecher", 7) - 0.6);
  if (t < wz("lautsprecher", 7) - 0.3) karte(B.T({ de: "NIEMAND?", en: "NOBODY?" }), "", "gelb"); else if (t > wz("zwanzig", 7) - 0.3) karte(B.T({ de: "20 KM WEIT", en: "12 MILES" }), "", "gelb");
  const tl = wz("lautsprecher", 7) - 0.6;
  if (t < tl) kamera.fahrt(kl((t - Z[7]) / (tl - Z[7])), P(-10, 9, 30), P(8, 9, 30), P(30, 3, -30), P(40, 4, -20), 52);
  else kamera.fahrt(kl((t - tl) / (E[7] - tl)), P(31, 10, 21), P(30, 10.5, 23.5), P(48, 6.4, 37), P(48, 6.6, 37.4), 50);
  nachtLicht(); wisch(t, 7); wisch(t, 7, tl - Z[7] + 0.06); });
// 8 Du drückst gegen einen Panzer – er gibt nach. Gummi! (Nah: du an der Seite, Panzer wabbelt)
sh(E[8] + 0.06, (t, q) => { nacht(); N.zeige(50); EZ.visible = false; const td = wz("drückst", 8, 0.1) - 0.1, tg = wz("gummi", 8, 0.8) - 0.3;
  const pi = P(-50.6, Y, 22.15), po = P(-53.4, Y, 25.6), an8 = P(-50.6, 2.75, 21.0), an9 = P(-50.6, 2.1, 21.0); const druck = kl((t - td) / 0.4);
  stellen(ich, pi, Math.PI, { zielR: druck > 0 ? an8 : null, zielL: druck > 0 ? an9 : null, neig: 0.5 * druck, ges: t > tg ? "begeistert" : (druck > 0 ? "kneifen" : "angst"), armL: 1.5 * druck + 0.3, armR: 1.5 * druck + 0.3, handL: "offen", handR: "offen", symbol: t > tg ? "!!" : null });
  stellen(opa, po, zu(po, pi), { ges: t > tg ? "geschockt" : "angst", armL: 0.4, armR: 0.4 });
  NAH_P.userData.wackel = null; const w = t > td + 0.3 ? Math.exp(-(t - td - 0.3) * 1.5) : 0; const s = 0.92 * (1 + Math.sin(t * 16) * 0.05 * w); NAH_P.scale.set(s, 0.92 * (1 - Math.sin(t * 16) * 0.06 * w), 0.92 * (1 + Math.sin(t * 16 + 1) * 0.03 * w));
  if (t > tg) karte(B.T({ de: "GUMMI!", en: "RUBBER!" }), "", "gruen"); if (t > td + 0.3) plus("QUIETSCH!", "SQUEAK!", td + 0.3);
  kamera.fahrt(q, P(-42.4, 3.4, 23.2), P(-43.2, 3.3, 23.0), P(-51, 2.7, 22.2), P(-51, 2.7, 22.1), 46); nachtLicht(); wisch(t, 8); });
// 9 Nur 42 Kilo – Opa hebt ein Ende mit einer Hand / aufgepumpt wie eine Luftmatratze (Pumpe, Panzer bläst sich auf)
sh(E[9] + 0.06, (t, q) => { nacht(); N.zeige(50); EZ.visible = false; const ta = wz("luftmatratze", 9, 0.55) - 0.9;
  if (t < ta) { const u = B.easeIO(kl((t - Z[9] - 0.2) / 0.8)); NAH_P.rotation.x = -0.22 * u; NAH_P.position.y = 1.72 * u;
    const po = P(-53, Y, 22.4); stellen(opa, po, Math.PI, { ges: u > 0.6 ? "begeistert" : "staunen", armR: 2.4 * u + 0.3, handR: "offen", armL: 0.3 });
    stellen(ich, P(-49.6, Y, 22.8), zu(P(-49.6, 0, 22.8), po), { ges: "lachen", armL: 2.6, armR: 2.6, handL: "offen", handR: "offen" });
    Z_.zaehler = { wert: Math.round(B.zaehlen(t, Z[9] + 0.2, Z[9] + 1.0, EN_ ? 66000 : 30000, EN_ ? 93 : 42)), einheit: EN_ ? " LB" : " KG", farbe: "gruen", vorzeichen: false };
    kamera.fahrt(kl((t - Z[9]) / (ta - Z[9])), P(-42.5, 5.0, 32.5), P(-43.5, 5.2, 31.5), P(-52.5, 4.4, 20.5), P(-52.5, 4.6, 20.5), 52); }
  else { const pu = (t - ta) * 2.4, hub = 0.5 - 0.5 * Math.cos(pu * Math.PI * 2); N.PUMPE.userData.hub(hub); AUF.visible = true; AUF.userData.luft(kl((t - ta) / (E[9] - ta + 0.4) * 0.8 + 0.2));
    const pp = P(12, Y, 31.8); stellen(SOLD[2], pp, 0, { ges: "kneifen", armL: 1.3 - 0.6 * hub, armR: 1.3 - 0.6 * hub, handL: "faust", handR: "faust", huepf: 0.2 * hub });
    karte("42 KG", "93 LB", "gruen"); kamera.fahrt(kl((t - ta) / (E[9] - ta)), P(22, 5.4, 46.5), P(20.5, 6.0, 47), P(11, 3.0, 34), P(10, 3.2, 34.5), 56); }
  nachtLicht(); wisch(t, 9); wisch(t, 9, ta - Z[9] + 0.06); });
// 10 Das ist die Geisterarmee: 1.100 Amerikaner, viele davon Künstler (Lager bei Nacht, Maler malt einen Stern, Funker, Soldaten bei den Zelten)
sh(E[10] + 0.06, (t, q) => { nacht(); N.zeige(50); EZ.visible = false; AUF.visible = true; AUF.userData.luft(1);
  const pm = P(-2.2, Y, 41.6); stellen(MALER, pm, 0, { ges: "froh", armR: 1.5 + 0.25 * Math.sin(t * 5), handR: "faust", armL: 0.3, symbol: t > wz("künstler", 10) - 0.3 ? "idee" : null });
  MALER.updateMatrixWorld(true); const h = Fg.handPos(MALER, true); PINSEL.visible = true; PINSEL.position.copy(h); PINSEL.rotation.set(0.6, 0, 0.4);
  stellen(FUNKER, P(31.6, Y, 40.6), 0, { ges: redet(t, "ernst"), armL: 1.2, handL: "offen", armR: 0.3 });
  stellen(SOLD[0], P(19, Y, 38), 0.4, { ges: "lachen", armL: 0.4, armR: 1.0 }); stellen(SOLD[3], P(44.5, Y, 30), 0.3, { ges: "froh", armR: 1.4, handR: "daumen" });
  stellen(SOLD[2], P(12, Y, 31.8), Math.PI, { ges: "froh", armL: 1.0, armR: 1.0, handL: "faust", handR: "faust" });
  if (t > wz("elfhundert", 10) - 0.3) karte(B.T({ de: "1.100 SOLDATEN", en: "1,100 SOLDIERS" }), "", "gelb"); if (t > wz("künstler", 10) - 0.3) karte(B.T({ de: "KÜNSTLER", en: "ARTISTS" }), "", "gelb");
  kamera.fahrt(q, P(-14, 7.0, 47), P(-8, 5.6, 47), P(10, 3.0, 37), P(1, 3.2, 38), 54); nachtLicht(); wisch(t, 10); });
// 11 Mit Gummi, Lärm und falschen Funksprüchen spielen sie eine ganze Armee (3 schnelle Bilder)
sh(E[11] + 0.06, (t, q) => { nacht(); N.zeige(50); EZ.visible = false; const tl = wz("lärm", 11, 0.3) - 0.15, tf = wz("funksprüchen", 11, 0.5) - 0.2, ta = wz("armee", 11, 0.85) - 0.4;
  if (t < tl) { AUF.visible = true; AUF.userData.luft(kl(0.25 + (t - Z[11]) * 0.7)); N.PUMPE.userData.hub(0.5 - 0.5 * Math.cos(t * 15)); stellen(SOLD[2], P(12, Y, 31.8), 0, { ges: "kneifen", armL: 1.0, armR: 1.0, handL: "faust", handR: "faust" });
    karte(B.T({ de: "GUMMI", en: "RUBBER" }), ""); kamera.fahrt(kl((t - Z[11]) / (tl - Z[11])), P(16, 4.4, 47), P(14, 4.8, 47), P(2, 2.6, 36), P(2, 2.6, 36), 52); }
  else if (t < tf) { schall(t, N.LASTER); karte(B.T({ de: "LÄRM", en: "NOISE" }), ""); kamera.fahrt(kl((t - tl) / (tf - tl)), P(33, 9, 24), P(34, 9.5, 25), P(47, 6.4, 37), P(47, 6.6, 37.4), 50); }
  else if (t < ta) { stellen(FUNKER, P(31.6, Y, 40.6), 0, { ges: redet(t, "cool"), armL: 1.2, handL: "offen", armR: 0.3 }); N.FUNK.userData.lampe.material.color.setRGB(Math.sin(t * 20) > 0 ? 4 : 0.4, 0.6, 0.3);
    karte(B.T({ de: "FALSCHER FUNK", en: "FAKE RADIO" }), ""); const k = kopf(FUNKER, -1.2); kamera.fahrt(kl((t - tf) / (ta - tf)), P(28.6, 4.4, 46.6), P(29.0, 4.2, 45.8), k.clone().add(V(0.6, 0, 0)), k.clone().add(V(0.6, 0, 0)), 48); }
  else { AUF.visible = true; AUF.userData.luft(1); karte(B.T({ de: "EINE GANZE ARMEE", en: "A WHOLE ARMY" }), "", "gruen"); kamera.fahrt(kl((t - ta) / (E[11] - ta)), P(-10, 22, 46), P(-10, 30, 47), P(0, 2, -14), P(0, 2, -18), 56); }
  nachtLicht(); wisch(t, 11); wisch(t, 11, tl - Z[11] + 0.06); wisch(t, 11, tf - Z[11] + 0.06); wisch(t, 11, ta - Z[11] + 0.06); });
// 12 Doch dann: eine Taschenlampe – ein Wachposten hat euch entdeckt (Lichtkegel auf dich und Opa)
const W_POS = P(-42, Y, 30); const I12 = P(-50, Y, 26.4), O12 = P(-52.8, Y, 28.4);
sh(E[12] + 0.06, (t, q) => { nacht(); N.zeige(50); EZ.visible = false; const tlmp = wz("taschenlampe", 12, 0.3) - 0.3, an = t > tlmp;
  stellen(WACHE, W_POS, zu(W_POS, I12), { ges: an ? "ernst" : "froh", armR: 1.4, armL: 0.3 }); if (an) leuchte(WACHE, kopf(ich, -1.4).lerp(kopf(opa, -1.4), 0.4));
  stellen(ich, I12, zu(I12, W_POS), { ges: an ? "geschockt" : "angst", armL: an ? 2.4 : 0.4, armR: an ? 2.4 : 0.4, handL: "offen", handR: "offen", symbol: an ? "!!" : null });
  stellen(opa, O12, zu(O12, W_POS), { ges: an ? "panik" : "angst", armL: an ? 2.2 : 0.4, armR: an ? 2.2 : 0.4, handL: "offen", handR: "offen" });
  if (t > wz("entdeckt", 12) - 0.3) karte(B.T({ de: "ENTDECKT!", en: "SPOTTED!" }), "", "rot");
  const k = kopf(ich, -0.6).lerp(kopf(opa, -0.6), 0.4); kamera.fahrt(q, P(-39.6, 5.2, 24.4), P(-40.4, 5.0, 24.8), k, k, 48); nachtLicht(); Z_.vignette = 0.6; wisch(t, 12); });
// 13 Er legt den Finger auf den Mund. Kein Wort. Zu niemandem. (Nahaufnahme Wache, Zeigefinger hoch)
sh(E[13] + 0.06, (t, q) => { nacht(); N.zeige(50); EZ.visible = false;
  stellen(WACHE, W_POS, zu(W_POS, I12), { ges: "ernst", armR: 0.4, zielR: t > Z[13] + 0.35 ? "mund" : null, handR: "zeigen", armL: 0.3, mund: t > Z[13] + 0.35 ? "klein_o" : null, symbol: t > wz("wort", 13) - 0.2 ? "!!" : null }); leuchte(WACHE, P(-50, 0, 26), false);
  stellen(ich, I12, zu(I12, W_POS), { ges: "angst", armL: 0.4, armR: 0.4 }); stellen(opa, O12, zu(O12, W_POS), { ges: "schwitzen", armL: 0.4, armR: 0.4 });
  if (t > Z[13] + 0.6) plus("PSST!", "SHH!", Z[13] + 0.6, "gelb"); if (t > wz("wort", 13) - 0.3) karte(B.T({ de: "KEIN WORT", en: "NOT A WORD" }), "", "rot");
  kamera.vorFigur(q, WACHE, 8.0, 6.8, 1.6, 0.4, 46); nachtLicht(); Z_.vignette = 0.6; wisch(t, 13); });
// 14 Drüben beobachtet der Feind die Wiese – Blick durchs Fernglas (Morgendämmerung) – und glaubt jeden Gummipanzer
sh(E[14] + 0.06, (t, q) => { morgen(); N.zeige(50); EZ.visible = true; EZ.position.copy(E0L); EZ.rotation.set(0, Math.PI / 2, 0);
  const tg = wz("gummipanzer", 14, 0.7) - 0.5; if (t < tg) { kamera.fahrt(kl((t - Z[14]) / (tg - Z[14])), P(-10, 62, -150), P(6, 62, -150), P(-10, 2, -6), P(4, 2, -10), 11); B.vorKamera(FERNGLAS); karte(B.T({ de: "DER FEIND", en: "THE ENEMY" }), "", "rot"); }
  else { kamera.fahrt(kl((t - tg) / (E[14] - tg)), P(-34, 14, 30), P(-36, 17, 36), P(4, 3, -14), P(4, 3, -16), 52); karte(B.T({ de: "ALLES GUMMI", en: "ALL RUBBER" }), "", "gruen"); }
  licht(1.4, "#ffe0c0", 1.0, "#c0c8ff"); wisch(t, 14); wisch(t, 14, tg - Z[14] + 0.06); });
// 15 März 1945: 600 Gummifahrzeuge am Rhein (Luftbild in der Morgendämmerung, Zähler 0 → 600)
sh(E[15] + 0.06, (t, q) => { morgen(); N.zeige(0);
  if (t > wz("märz", 15) - 0.3) karte(B.T({ de: "MÄRZ 1945 · RHEIN", en: "MARCH 1945 · RHINE" }), "");
  const ts = wz("sechshundert", 15, 0.6) - 0.3; if (t > ts) Z_.zaehler = { wert: Math.round(B.zaehlen(t, ts, ts + 1.0, 0, 600)), einheit: B.T({ de: " ATTRAPPEN", en: " DECOYS" }), farbe: "gruen", vorzeichen: false };
  kamera.fahrt(q, RP(-90, 30, 150), RP(-40, 40, 160), RP(0, 0, 50), RP(10, 0, 40), 54); licht(1.4, "#ffd8b0", 1.0, "#c0c8ff"); wisch(t, 15); });
// 16 Der Feind schickt seine Truppen dorthin (Karte, rote Pfeile) – die echte Armee überquert den Fluss woanders (Boote im Morgennebel)
sh(E[16] + 0.06, (t, q) => { morgen(); N.zeige(0); const tw = wz("echte", 16, 0.45) - 0.3;
  if (t < tw) { kamera.fahrt(0, RP(0, 30, 160), RP(0, 30, 160), RP(0, 0, 40)); karteZeichnen(kl((t - Z[16] - 0.3) / 1.4), 0); B.vorKamera(KARTE); karte(B.T({ de: "FALLE!", en: "TRAP!" }), "", "rot"); }
  else { const u = kl((t - tw) / (E[16] - tw)); R.BOOTE.forEach((b, i) => { b.position.z = 20 - Math.floor(i / 3) * 18 - i * 2 - 30 * u; });
    const bs = R.BOOTE.map((b, i) => [b, SOLD[i % 4]]).slice(0, 4); bs.forEach(([b, f], i) => stellen(f, RP(b.position.x, 1.42, b.position.z + 0.6), 0, { ges: "ernst", armL: 0.3, armR: 0.3 }));
    karte(B.T({ de: "ECHTE ARMEE", en: "REAL ARMY" }), "", "gruen"); kamera.fahrt(u, RP(350, 9, 40), RP(354, 10, 30), RP(316, 1.5, 0), RP(316, 1.5, -16), 50); }
  licht(1.4, "#ffd8b0", 1.0, "#c0c8ff"); wisch(t, 16); wisch(t, 16, tw - Z[16] + 0.06); });
// 17 Vierzig Jahre lang blieb alles geheim (Akte auf der Kiste, Stempel „STRENG GEHEIM“, Zähler 40 JAHRE)
sh(E[17] + 0.06, (t, q) => { abend(); N.zeige(0); EZ.visible = false; const kp = P(30, 1.2, 30); KISTE.visible = true; KISTE.position.copy(kp);
  AKTE.visible = true; AKTE.position.copy(kp).add(V(0, 1.22, 0)); AKTE.rotation.set(-Math.PI / 2, 0, 0.12); akteZeichnen(kl((t - wz("geheim", 17, 0.7) + 0.3) / 0.25));
  karte(B.T({ de: "40 JAHRE GEHEIM", en: "SECRET FOR 40 YEARS" }), "", "rot");
  kamera.fahrt(q, kp.clone().add(V(0.3, 12.5, 5.2)), kp.clone().add(V(0.2, 11.0, 4.0)), kp.clone().add(V(0, 1.2, 0.3)), kp.clone().add(V(0, 1.2, 0.5)), 46); abendLicht(); Z_.vignette = 0.55; wisch(t, 17); });
// 18 Und Opa? Erzählt seitdem jedem stolz … (Tag, vor dem Hof, Nachbarn hören zu)
const opaHof = (t, ges, arme) => { const po = P(-90.5, Y, 30); stellen(opa, po, Math.PI / 2, { ges, ...arme });
  [P(-86.4, Y, 27.4), P(-86.0, Y, 32.6), P(-84.2, Y, 30.9)].forEach((p, i) => stellen(NACHBARN[i], p, zu(p, po), { ges: ["verwirrt", "nachdenken", "staunen"][i], armL: 0.3, armR: i === 0 ? 1.0 : 0.3 }));
  stellen(ich, P(-88.6, Y, 26.0), zu(P(-88.6, 0, 26.0), po), { ges: "grinsen", armL: 0.3, armR: 0.3, handR: "tasche" }); };
sh(E[18] + 0.06, (t, q) => { tag(); N.zeige(0); EZ.visible = false; opaHof(t, "stolz", { armL: 0.6, armR: 0.6 });
  kamera.fahrt(q, P(-73, 5.8, 30.4), P(-75, 5.4, 30.2), P(-88, 3.2, 30), P(-88.5, 3.4, 30), 52); tagLicht(); wisch(t, 18); });
// 19 Opa (Gacrux): „Ich habe mal einen Panzer hochgehoben. Ganz allein!“ – Schluss: Opa hält einen (Gummi-)Panzer über dem Kopf und zwinkert
sh(DAUER + 1, (t, q) => { tag(); N.zeige(0); EZ.visible = false; const ta = wz("allein", 19, 0.8) + 0.2;
  if (t < ta) { opaHof(t, "stolz", { spricht: true, armL: 2.6, armR: 2.6, handL: "faust", handR: "faust" }); const k = kopf(opa, -0.6);
    kamera.fahrt(kl((t - Z[19]) / (ta - Z[19])), P(-83.5, 4.6, 30.8), P(-84.5, 4.5, 30.6), k, k, 44); if (t > wz("allein", 19, 0.8) - 0.3) plus("GANZ ALLEIN!", "ALL BY MYSELF!", wz("allein", 19, 0.8) - 0.3, "gelb"); }
  else { const po = P(-90.5, Y, 30); stellen(opa, po, Math.PI / 2, { ges: "zwinkern", armL: 2.7, armR: 2.7, handL: "offen", handR: "offen" });
    [P(-86.4, Y, 27.4), P(-86.0, Y, 32.6), P(-84.2, Y, 30.9)].forEach((p, i) => stellen(NACHBARN[i], p, zu(p, po), { ges: ["geschockt", "staunen", "begeistert"][i], armL: 1.0, armR: 1.0, handL: "offen", handR: "offen" }));
    stellen(ich, P(-88.6, Y, 26.0), zu(P(-88.6, 0, 26.0), po), { ges: "lachen", armL: 2.6, armR: 2.6, handL: "offen", handR: "offen" });
    const u = B.easeIO(kl((t - ta) / 0.7)); OPA_P.visible = true; OPA_P.position.copy(po).add(V(0, 5.9 + 0.7 * u, 0)); OPA_P.rotation.set(0, 0.2, 0.06 * Math.sin(t * 3));   // Länge entlang z: Nachbarn (x-Abstand ≥ 4) bleiben außerhalb, Unterkante über allen Köpfen
    karte(B.T({ de: "GANZ ALLEIN", en: "ALL BY MYSELF" }), "", "gruen");
    kamera.fahrt(kl((t - ta) / (DAUER - ta)), P(-75, 3.6, 30.6), P(-72, 4.4, 30.8), P(-89, 5.0, 30), P(-89, 5.4, 30), 56); }
  tagLicht(); wisch(t, 19); wisch(t, 19, ta - Z[19] + 0.06); });

B.start({ untertitel: true, grund: (t) => { lager(false); ALLE_F.forEach(f => f.visible = false); [EZ, AUF, OPA_P, LAMPE, KEGEL, FERNGLAS, KARTE, AKTE, PINSEL, KISTE, ...RINGE].forEach(o => o.visible = false);
  EZ.position.copy(E0L); EZ.rotation.set(0, Math.PI / 2, 0); EZ.scale.setScalar(1); NAH_P.scale.setScalar(0.92); NAH_P.rotation.x = 0; NAH_P.position.y = 0; N.PUMPE.userData.hub(0); AUF.userData.luft(0.1);
  R.BOOTE.forEach((b, i) => { b.position.z = 20 - Math.floor(i / 3) * 18 - i * 2; }); } });
