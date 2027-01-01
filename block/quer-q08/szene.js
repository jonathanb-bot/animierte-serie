// q08 „Zwei Zentimeter Opa“ – Querformat lang im 3D-Stil mit 3D-Blockfiguren (#67), Lauf Fr 01.01.2027, erscheint So 03.01.2027 9:00.
// Handlung, Saat/Ernte: zeilen.py + plan.md. Regel: 1 € = 1 cm (im Bild gestaucht: Opa „2 cm“ ≈ Handgröße, Riesen ×15 … ×45).
// Orte: (W) Opas Werkstatt in einer Lücke der Buntdorf-Hauptstraße (links, z 10…30), innen Werkbank unter dem Fenster mit Streichholzschachtel,
// Werkzeugwand, Lampe · (S) Buntdorf-Straße/Platz am Tag, Riesen auf dem Platz · (K) Kalles Kiosk (K.kiosk) · (H) Papas Handy über den Wolken
// · (G) Hügel hinter der Stadt. Stars: Baron Bling (Gegner, gold), Kiosk-Kalle (Helfer). Leute: Herr Pleite (bis zum Bauch im Gehweg),
// Influencerin, Trainer, Baggerfahrer (chef), Nachbarn. Meme: M.trainiert (Z30–32, Z78). Regeln: neuer Look, kein Licht-Motiv, nichts steckt ineinander.
import * as B from "../folge.js"; import * as O from "../objekte.js";
B.neuerLook({ figuren: "3d" });
await B.laden(); const { Z, E, DAUER } = B.F;
const { STARS, LEUTE } = await import("../bibliothek-2d/stars.js");
const S = await import("../bausteine.js"), M = await import("../memes.js"), K = await import("../kulissen.js");
const { V, sh, kamera, Fg, Al, Wt, Z_, THREE, T } = B; const { kl, stell, cut, anteil, kopf, std, phys, box, kug, zyl, zuf, FONT } = S;
const ease = B.ease, eio = B.easeIO, TXT = (de, en) => T({ de, en: en || de }), lerp = (a, b, u) => a + (b - a) * u;
const wz = S.wortzeit({}); const W_ = (w, i, f = 0.5) => wz(w, i, f);
const fahrt = (q, a, b, c, d, fov = 46) => kamera.fahrt(q, a, b, c, d, fov);
const legen = (m, p, ry = 0, rx = 0, rz = 0) => { m.visible = true; m.position.copy(p); m.rotation.set(rx, ry, rz, "YXZ"); return m; };
const AN = (t, i) => anteil(t, Z[i], E[i]);
const tafel = (w, h, zeichne, px = 512) => { const l = Al.leinwand(w, h, { px }); l.userData.zeichne(zeichne); l.material.side = THREE.DoubleSide; return l; };
const zahl = (txt, p, farbe = "#ffd23a", gr = 1.4) => S.kz(p, txt, farbe, gr);
const BD = Al.BUNTDORF, P = (x, z, y = 0.3) => BD.pos(x, y, z), Q = (x, y, z) => BD.pos(x, y, z);
const NEBEL0 = Wt.scene.fog.density; const nebel = (d) => { Wt.scene.fog.density = d; };

// ---------- Straße: Lücke links (z 8…36) für Opas Werkstatt, Platz ohne Brunnen/Bänke (Riesen stehen dort) ----------
BD.g.children.filter(c => c.isGroup && c.position.x < -12 && c.position.z > 6 && c.position.z < 37).forEach(c => { c.visible = false; c.userData.q08weg = true; });
BD.g.children.filter(c => c.isGroup && c.position.x > 25 && c.position.x < 50 && Math.abs(Math.abs(c.position.z) - 14) < 1).forEach(c => { c.visible = false; });   // Bänke auf dem Platz
BD.g.children.filter(c => c.isGroup && Math.abs(c.position.x + 8.6) < 0.8 && c.position.z > 8 && c.position.z < 37).forEach(c => { c.visible = false; });       // Bäume/Deko vor der Lücke
// Hof der Werkstatt: Kies
{ const k = box(14, 0.1, 30, std({ color: "#c8bca8", roughness: 0.95 })); k.position.copy(P(-17, 22, 0.08)); Wt.scene.add(k); }

// ---------- (W) Opas Werkstatt: Haus x −22…−12 (Front zur Straße bei x = −12), z 14…28, innen 7 hoch ----------
const WX0 = -22, WX1 = -12, WZ0 = 14, WZ1 = 28, WH = 7;
const WP = (x, y, z) => BD.pos(x, y, z);                              // Buntdorf-lokal
const WERK = new THREE.Group(); Wt.scene.add(WERK);
const WERK_KAPUTT = new THREE.Group(); Wt.scene.add(WERK_KAPUTT); WERK_KAPUTT.visible = false;
{ const wand = std({ color: "#d8b890", roughness: 0.85 }), wandI = std({ color: "#e8d4b4", roughness: 0.9 }), holz = std({ color: "#8a5a34", roughness: 0.8 }), dach = std({ color: "#b8503a", roughness: 0.7 }), rahmen = std({ color: "#f4f0e8", roughness: 0.6 });
  const an = (m, x, y, z) => { m.position.copy(WP(x, y, z)); m.castShadow = m.receiveShadow = true; WERK.add(m); return m; };
  an(box(WX1 - WX0, 0.2, WZ1 - WZ0, std({ color: "#9a8a78", roughness: 0.95 })), (WX0 + WX1) / 2, 0.2, (WZ0 + WZ1) / 2);                     // Boden (Beton)
  an(box(0.4, WH, WZ1 - WZ0, wand), WX0, WH / 2 + 0.3, (WZ0 + WZ1) / 2);                                                                   // Rückwand
  for (const z of [WZ0, WZ1]) an(box(WX1 - WX0, WH, 0.4, wand), (WX0 + WX1) / 2, WH / 2 + 0.3, z);                                          // Seiten
  // Front (x = −12): Fenster z 16…23, y 3.0…5.8 · Tür z 24.2…26.8, y 0…5.6
  const F = (z0, z1, y0, y1) => an(box(0.4, y1 - y0, z1 - z0, wand), WX1, (y0 + y1) / 2 + 0.3, (z0 + z1) / 2);
  F(WZ0, 16, 0, WH); F(23, 24.2, 0, WH); F(26.8, WZ1, 0, WH); F(16, 23, 0, 3.0); F(16, 23, 5.8, WH); F(24.2, 26.8, 5.6, WH);
  for (const [z0, z1, y0, y1] of [[16, 23, 3.0, 5.8]]) { an(box(0.5, 0.2, z1 - z0 + 0.3, rahmen), WX1, y0 + 0.3, (z0 + z1) / 2); an(box(0.5, 0.2, z1 - z0 + 0.3, rahmen), WX1, y1 + 0.3, (z0 + z1) / 2); for (const z of [z0, (z0 + z1) / 2, z1]) an(box(0.5, y1 - y0, 0.2, rahmen), WX1, (y0 + y1) / 2 + 0.3, z); an(box(0.45, 0.14, z1 - z0, rahmen), WX1, (y0 + y1) / 2 + 0.3, (z0 + z1) / 2); }
  const tuer = an(box(0.25, 5.5, 2.5, std({ color: "#2a7a4a", roughness: 0.6 })), WX1 + 0.1, 3.05, 25.5); tuer.position.copy(WP(WX1 + 1.3, 3.05, 24.2 + 1.25 * 0)); tuer.rotation.y = -1.2; tuer.rotation.y = 0; tuer.position.copy(WP(WX1 + 0.2, 3.05, 28.05)); WERK.userData.tuer = tuer;
  an(box(WX1 - WX0 + 1.2, 0.4, WZ1 - WZ0 + 1.2, dach), (WX0 + WX1) / 2, WH + 0.5, (WZ0 + WZ1) / 2);                                        // Flachdach
  const schild = tafel(6, 1.3, (x, w, h) => { x.fillStyle = "#2a3a5a"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffe8a8"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.46); x.fillText(TXT("REPARATUR – UMSONST", "REPAIRS – FREE"), w / 2, h * 0.54, w * 0.92); });
  schild.position.copy(WP(WX1 + 0.25, WH - 0.3, 21)); schild.rotation.y = Math.PI / 2; WERK.add(schild);
  // innen: Werkbank unter dem Fenster (x −14.6…−12.2), Werkzeugwand an der Rückwand, Regal, Lampe
  const bank = new THREE.Group(); WERK.add(bank); const bp = WP(-13.4, 0.3, 19.5); bank.position.copy(bp);
  { const pl = box(2.4, 0.3, 7.4, holz); pl.position.y = 2.5; bank.add(pl); for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const b = box(0.25, 2.5, 0.25, holz); b.position.set(sx * 1.0, 1.25, sz * 3.4); bank.add(b); } const bo = box(2.2, 0.15, 7.0, holz); bo.position.y = 0.7; bank.add(bo); }
  WERK.userData.bankOben = WP(-13.4, 0.3 + 2.65, 19.5);
  const lochwand = box(0.1, 3.6, 8, std({ color: "#c8a878", roughness: 0.8 })); lochwand.position.copy(WP(WX0 + 0.26, 4.2, 21)); WERK.add(lochwand);
  const werkz = std({ color: "#aab0ba", metalness: 0.7, roughness: 0.35 });
  for (let i = 0; i < 7; i++) { const s = box(0.08, 1.4 - (i % 3) * 0.2, 0.18, werkz); s.position.copy(WP(WX0 + 0.38, 4.6, 17.6 + i * 0.55)); WERK.add(s); const k = box(0.1, 0.3, 0.36, werkz); k.position.copy(WP(WX0 + 0.38, 5.4 - (i % 3) * 0.1, 17.6 + i * 0.55)); WERK.add(k); }
  const hm = O.hammer(); hm.position.copy(WP(WX0 + 0.5, 4.0, 22.6)); hm.rotation.set(0, Math.PI / 2, Math.PI); hm.scale.setScalar(1.1); WERK.add(hm);
  for (let i = 0; i < 3; i++) { const z = zyl(0.35, 0.35, 0.9, std({ color: ["#e84a3a", "#3a8ae8", "#f2c21a"][i], roughness: 0.6 }), 14); z.position.copy(WP(WX0 + 0.6, 2.7, 23.6 + i * 0.9)); WERK.add(z); }
  const regal = box(1.2, 0.15, 5, holz); regal.position.copy(WP(WX0 + 0.8, 2.2, 24.8)); WERK.add(regal);
  // reparierte Sachen der Nachbarn im Regal: Toaster, Radio, Fahrradrad
  const toaster = box(0.9, 0.6, 0.5, phys("#d8dce4", 0.25, 0.6)); toaster.position.copy(WP(WX0 + 0.8, 2.6, 23.4)); WERK.add(toaster);
  const radio = box(0.6, 0.6, 1.2, std({ color: "#c84a3a", roughness: 0.6 })); radio.position.copy(WP(WX0 + 0.8, 2.6, 25.4)); WERK.add(radio);
  const rad = new THREE.Mesh(new THREE.TorusGeometry(1.3, 0.08, 8, 30), std({ color: "#2a2a30", roughness: 0.6 })); rad.position.copy(WP(WX0 + 0.4, 5.6, 25.8)); rad.rotation.y = Math.PI / 2; WERK.add(rad);
  const lampe = new THREE.Group(); { const k = new THREE.Mesh(new THREE.ConeGeometry(0.8, 0.6, 20, 1, true), std({ color: "#2a3a34", roughness: 0.5, side: THREE.DoubleSide })); lampe.add(k); const b = kug(0.28, new THREE.MeshBasicMaterial({ color: new THREE.Color(2.0, 1.7, 1.1) }), 12); b.position.y = -0.2; lampe.add(b); const s = zyl(0.02, 0.02, 1.6, std({ color: "#222" }), 4); s.position.y = 1.1; lampe.add(s); }
  lampe.position.copy(WP(-14.2, WH - 1.6, 19.5)); WERK.add(lampe);
  // kaputte Werkstatt (Z56, Z61, Z65–67): flachgedrückte Teile
  const an2 = (m, x, y, z, ry = 0, rz = 0) => { m.position.copy(WP(x, y, z)); m.rotation.set(0, ry, rz); m.castShadow = m.receiveShadow = true; WERK_KAPUTT.add(m); return m; };
  an2(box(10.5, 0.7, 14.5, wand), -17, 0.6, 21, 0.03, 0.02); an2(box(11, 0.4, 15, dach), -17.2, 1.1, 20.8, -0.05, 0.03); an2(box(2.6, 0.3, 7.6, holz), -13.6, 1.4, 19.2, 0.2, 0.1);
  an2(box(0.6, 0.15, 0.4, std({ color: "#e8c07a" })), -12.6, 1.6, 17.8, 0.6); an2(box(0.9, 0.3, 0.6, phys("#d8dce4", 0.25, 0.6)), -20, 1.5, 24, 0.4, 0.2); an2(new THREE.Mesh(new THREE.TorusGeometry(1.3, 0.08, 8, 30), std({ color: "#2a2a30" })), -19, 1.5, 17, 0, Math.PI / 2 - 0.1);
  for (let i = 0; i < 9; i++) { const s = box(0.08, 0.1, 1.2, werkz); an2(s, -21 + (i % 5) * 1.6, 1.45, 15.5 + i * 1.3, i * 0.7); }
}
const WERKSTATT = { pos: (x, y, z) => WP(-17 + x, 0.3 + y, 21 + z), H: WH };
const werkstatt = (an = true) => { WERK.visible = an; WERK_KAPUTT.visible = !an; };

// Streichholzschachtel (Opas Haus) auf der Werkbank, Schraubenzieher „wie ein Baumstamm“
const SCHACHTEL = (() => { const g = new THREE.Group(), pap = std({ color: "#f4e8c8", roughness: 0.8 }), rot = std({ color: "#c8342a", roughness: 0.7 });
  const h = box(0.62, 0.22, 0.4, pap); h.position.y = 0.11; g.add(h); const e = box(0.64, 0.24, 0.02, rot); e.position.set(0, 0.11, 0.2); g.add(e); const e2 = e.clone(); e2.position.z = -0.2; g.add(e2);
  const sch = box(0.56, 0.18, 0.36, std({ color: "#e8d8b0", roughness: 0.85 })); sch.position.set(0.3, 0.1, 0); g.add(sch);             // herausgezogene Schublade = Opas Zimmer
  const bett = box(0.14, 0.04, 0.26, std({ color: "#5a8ad8" })); bett.position.set(0.44, 0.2, 0.0); g.add(bett); const tuer = box(0.005, 0.12, 0.07, std({ color: "#2a7a4a" })); tuer.position.set(-0.311, 0.07, 0.05); g.add(tuer);
  const etikett = tafel(0.5, 0.16, (x, w, h) => { x.fillStyle = "#f4e8c8"; x.fillRect(0, 0, w, h); x.fillStyle = "#c8342a"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.6); x.fillText(TXT("OPA", "GRANDPA"), w / 2, h * 0.55); }, 256);
  etikett.position.set(-0.05, 0.11, 0.211); g.add(etikett); g.userData.schublade = sch; return g; })();
Wt.scene.add(SCHACHTEL); SCHACHTEL.position.copy(V(0, 0, 0));
const SCHRAUBER = (() => { const g = new THREE.Group(); const gr = zyl(0.055, 0.06, 0.34, std({ color: "#e8342a", roughness: 0.5 }), 14); gr.position.y = 0.17; g.add(gr); const s = zyl(0.016, 0.016, 0.5, std({ color: "#c8ccd4", metalness: 0.8, roughness: 0.3 }), 8); s.position.y = 0.58; g.add(s); return g; })();
Wt.scene.add(SCHRAUBER);
const schachtelAuf = () => { const o = WERK.userData.bankOben; legen(SCHACHTEL, o.clone().add(V(0.2, 0, -1.2)), Math.PI / 2); legen(SCHRAUBER, o.clone().add(V(0.0, 0.06, 0.2)), 0.3, 0, Math.PI / 2); };

// ---------- Figuren (3D-Blockfiguren, #67; Farben wie im Thumbnail) ----------
const ST = { struktur: true };
const ICH = { haut: "#f0c8a0", hemd: "#1e1e26", jacke: "#f2b21a", hose: "#2a4a8a", haare: "#6a3a1a", frisur: "strubbel", brust: "◆", brustFarbe: "#ffd23a", schuhe: "#e8343a", skala: 0.78, ...ST };
const PAPA = { haut: "#e8b890", hemd: "#f6f4ee", hose: "#8a8c96", muster: { hose: "streifen" }, haare: "#1c1a1a", frisur: "kurz", schuhe: "#2a2a2e", skala: 1.1, ...ST };
const MAMA = { haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, muster: { hemd: "punkte" }, ...ST };
const OPA = { haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a5a34", hose: "#6a6a70", haare: "#e4e4e4", frisur: "glatze", brille: true, bart: "#e0e0e0", schuhe: "#3a2a1a", skala: 1.0, ...ST };
const BLING = { haut: "#f0c8a0", hemd: "#1c1820", jacke: "#f0b820", hose: "#f0b820", haare: "#ffe06a", frisur: "strubbel", sonnenbrille: true, goldkette: true, schuhe: "#f0c030", skala: 1.06, ...ST };
const KALLE = { haut: "#e8b890", hemd: "#ffffff", muster: { hemd: "streifen" }, weste: undefined, jacke: "#2a9a5a", hose: "#5a4a3a", haare: "#3a2a1a", frisur: "glatze", bart: "#3a2a1a", kappe: "#2a9a5a", schuhe: "#2a2a30", skala: 1.0, ...ST };
const f_ = (o) => Fg.figur(o);
const ich = f_(ICH), papa = f_(PAPA), mama = f_(MAMA), kalle = f_(KALLE);
const opa = f_({ ...OPA, skala: 0.05 });                  // Opa „2 cm“ (gestaucht: handgroß)
const opaR = f_({ ...OPA });                              // Opa als Riese (Skala wird pro Einstellung gesetzt)
const papaR = f_({ ...PAPA }), papaH = f_({ ...PAPA, zylinder: "#f0b820", zylinderBand: "#1c1820" });   // Papa als Riese (mit Goldhut)
const bling = f_(BLING), blingR = f_({ ...BLING });
const pleite = f_({ haut: "#e8b890", hemd: "#8a9aa8", hose: "#4a4a52", haare: "#8a8a8a", frisur: "kurz", skala: 0.95, ...ST });   // Herr Pleite
const L_ = (n, o = {}) => f_({ ...LEUTE[n], ...o, ...ST });
const influ = L_("influencerin"), trainer = L_("trainer"), fahrer = f_({ haut: "#d89a6a", hemd: "#f2b81a", weste: "#ff8a1a", hose: "#3a4a6a", helm: true, skala: 1.0, ...ST });
const NB = [["#3a8ae8", "#f0c8a0", "#5a3418", "kurz"], ["#e84a9a", "#d89a6a", "#2a1a10", "zopf"], ["#4ab84a", "#f0c8a8", "#c8c8c8", "glatze"], ["#8a5ae8", "#a86a40", "#1a1a1a", "strubbel"], ["#f08a3a", "#f0c8a0", "#c87a2a", "dutt"], ["#2ab0a0", "#e8b890", "#3a2414", "kurz"]]
  .map(([h, ha, hr, fr], i) => f_({ hemd: h, haut: ha, haare: hr, frisur: fr, hose: ["#2a3a5a", "#3a3a48", "#5a4a3a"][i % 3], skala: i === 3 ? 0.78 : 1.0, ...ST }));
const ALLEF = [ich, papa, mama, kalle, opa, opaR, papaR, papaH, bling, blingR, pleite, influ, trainer, fahrer, ...NB];
const hand = (f, r = true) => { f.updateMatrixWorld(true); return Fg.handPos(f, r); };
const groesse = (f, k) => { f.scale.setScalar(f.userData.skala * k); };      // Riesen: Faktor auf die Grundskala
// Daumen hoch (Blockhand ohne Daumen → kleiner Daumen am rechten Arm, zeigt bei vorgestrecktem Arm nach oben)
const daumen = (f, an = true, links = false) => { const arm = links ? f.userData.armL : f.userData.armR; let d = arm.userData.daumen; if (!d) { d = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.32, 0.62), Fg.figur && f.userData.armR.children[0].material); d.material = new THREE.MeshPhysicalMaterial({ color: f.userData.haut, roughness: 0.55, clearcoat: 0.2 }); d.position.set(links ? 0.32 : -0.32, -1.62, 0.62); d.castShadow = true; arm.add(d); arm.userData.daumen = d; } d.visible = an; };
// Gesprungene Sonnenbrille (Riss) an Bling: feine helle Linie über dem rechten Glas
const riss = (f, st = 1) => { let r = f.userData.riss; if (!r) { const c = document.createElement("canvas"); c.width = 128; c.height = 80; const x = c.getContext("2d"); x.strokeStyle = "#f4f8ff"; x.lineWidth = 5; x.lineCap = "round"; x.beginPath(); x.moveTo(8, 10); x.lineTo(44, 34); x.lineTo(38, 46); x.lineTo(82, 58); x.lineTo(120, 74); x.moveTo(44, 34); x.lineTo(70, 18); x.stroke();
    const tx = new THREE.CanvasTexture(c); r = new THREE.Mesh(new THREE.PlaneGeometry(0.44, 0.28), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false })); r.position.set(0.3, 0.72, 0.69); f.userData.kopfG.add(r); f.userData.riss = r; }
  r.visible = st > 0; r.scale.set(0.6 + 0.6 * st, 0.6 + 0.6 * st, 1); };
const RISSE = [bling, blingR];

// ---------- Requisiten ----------
const weg = S.weg;
// Goldener Brief (groß wie eine Haustür) + Bling-Rechnung
const BRIEF = weg(tafel(3.2, 5.0, (x, w, h) => { x.fillStyle = "#f4d262"; x.fillRect(0, 0, w, h); x.strokeStyle = "#b08a1a"; x.lineWidth = w * 0.03; x.strokeRect(w * 0.04, w * 0.04, w * 0.92, h - w * 0.08); x.fillStyle = "#3a2a10"; x.textAlign = "center"; x.font = FONT(w * 0.1);
  x.fillText("BARON BLING", w / 2, h * 0.14); x.font = FONT(w * 0.16); x.fillStyle = "#c8142a"; x.fillText("1.000 €", w / 2, h * 0.38); x.fillStyle = "#3a2a10"; x.font = FONT(w * 0.075); x.fillText(TXT("MIETE BIS", "RENT DUE"), w / 2, h * 0.52); x.fillText(TXT("MONTAG 8:00", "MONDAY 8:00"), w / 2, h * 0.6);
  x.font = FONT(w * 0.06); x.fillText(TXT("SONST KOMMT DER BAGGER", "OR THE DIGGER COMES"), w / 2, h * 0.74); x.strokeStyle = "#3a2a10"; x.lineWidth = w * 0.01; x.beginPath(); x.moveTo(w * 0.3, h * 0.88); for (let i = 0; i < 8; i++) x.lineTo(w * (0.34 + i * 0.05), h * (0.88 + (i % 2 ? -0.03 : 0.02))); x.stroke(); }, 512));
const BRIEF2 = weg(tafel(3.2, 4.2, (x, w, h) => { x.fillStyle = "#f4d262"; x.fillRect(0, 0, w, h); x.fillStyle = "#3a2a10"; x.textAlign = "center"; x.font = FONT(w * 0.1); x.fillText(TXT("ZWEI ANGEBOTE", "TWO OFFERS"), w / 2, h * 0.16);
  x.font = FONT(w * 0.065); x.textAlign = "left"; [TXT("A: Alles an Bling.", "A: Everything to Bling."), TXT("   Du wirst klein.", "   You get small."), TXT("   Grundstück: Bling.", "   The land: Bling's."), "", TXT("B: Du behältst alles.", "B: You keep it all."), TXT("   Allein. Für immer.", "   Alone. Forever.")].forEach((s, i) => x.fillText(s, w * 0.08, h * (0.32 + i * 0.1))); }, 512));
const RECHNUNG = weg(tafel(1.4, 2.0, (x, w, h) => { x.fillStyle = "#fbf8ee"; x.fillRect(0, 0, w, h); x.fillStyle = "#2a2430"; x.textAlign = "center"; x.font = FONT(w * 0.11); x.fillText(TXT("RECHNUNG", "INVOICE"), w / 2, h * 0.1);
  x.textAlign = "left"; x.font = `700 ${w * 0.058}px sans-serif`; [TXT("Reparatur einer", "Repair of one"), TXT("Riesen-Sonnenbrille", "giant sunglasses"), "", TXT("Preis:", "Price:"), TXT("Alles, was Sie haben.", "Everything you have."), TXT("+ 1 Euro", "+ 1 euro"), TXT("+ die Werkstatt", "+ the workshop")].forEach((s, i) => x.fillText(s, w * 0.08, h * (0.22 + i * 0.075)));
  x.fillStyle = "#c8c4bc"; x.fillRect(w * 0.1, h * 0.86, w * 0.6, h * 0.006); x.fillStyle = "#2a2430"; x.font = `600 ${w * 0.05}px sans-serif`; x.fillText(TXT("Unterschrift", "Signature"), w * 0.1, h * 0.91); }, 512)); RECHNUNG.material.side = THREE.FrontSide; { const b = box(1.4, 2.0, 0.01, std({ color: "#f4f0e4" })); b.position.z = -0.008; RECHNUNG.add(b); }
const UNTERSCHRIFT = weg(tafel(0.9, 0.22, (x, w, h) => { x.fillStyle = "#fbf8ee"; x.fillRect(0, 0, w, h); x.strokeStyle = "#2a4ad8"; x.lineWidth = h * 0.08; x.lineCap = "round"; x.beginPath(); x.moveTo(w * 0.04, h * 0.6); for (let i = 0; i < 12; i++) x.lineTo(w * (0.08 + i * 0.075), h * (0.5 + (i % 2 ? -0.3 : 0.25))); x.stroke(); }, 256));
// Rubbelkarte (Glücks-Flakes) + Packung
const RUBBEL_TX = (n) => (x, w, h) => { x.fillStyle = "#f2d21a"; x.fillRect(0, 0, w, h); x.fillStyle = "#e8343a"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.14); x.fillText(TXT("GLÜCKS-FLAKES", "LUCKY FLAKES"), w / 2, h * 0.14);
  for (let i = 0; i < 3; i++) { const cx = w * (0.2 + i * 0.3), cy = h * 0.55; if (i < n) { x.fillStyle = "#ffffff"; x.fillRect(cx - w * 0.13, cy - h * 0.22, w * 0.26, h * 0.44); x.fillStyle = "#1a9a4a"; x.font = FONT(h * 0.12); x.fillText("1 MIO", cx, cy, w * 0.24); } else { x.fillStyle = "#a8acb4"; x.fillRect(cx - w * 0.13, cy - h * 0.22, w * 0.26, h * 0.44); x.fillStyle = "#d8dce4"; x.font = FONT(h * 0.2); x.fillText("?", cx, cy); } }
  x.fillStyle = "#3a2a10"; x.font = `600 ${h * 0.055}px sans-serif`; x.fillText(TXT("Gewinn geht auf das Konto eines Erwachsenen", "Prize goes to an adult's account"), w / 2, h * 0.92, w * 0.95); };
const RUBBEL = weg(tafel(1.0, 0.62, RUBBEL_TX(0), 512)); RUBBEL.material.side = THREE.FrontSide; { const b = box(1.0, 0.62, 0.008, std({ color: "#f4f0e4" })); b.position.z = -0.006; RUBBEL.add(b); } let RUBBEL_N = 0; const rubbel = (n) => { if (n !== RUBBEL_N) { RUBBEL.userData.zeichne(RUBBEL_TX(n)); RUBBEL_N = n; } };
const FLAKES = weg((() => { const g = new THREE.Group(); const b = box(0.9, 1.3, 0.35, std({ color: "#f2d21a", roughness: 0.6 })); b.position.y = 0.65; g.add(b); const f = tafel(0.8, 1.1, (x, w, h) => { x.fillStyle = "#f2d21a"; x.fillRect(0, 0, w, h); x.fillStyle = "#e8343a"; x.textAlign = "center"; x.font = FONT(w * 0.16); x.fillText(TXT("GLÜCKS", "LUCKY"), w / 2, h * 0.2); x.fillText("FLAKES", w / 2, h * 0.36); x.fillStyle = "#e89a2a"; for (let i = 0; i < 14; i++) { x.beginPath(); x.ellipse(w * (0.2 + (i % 4) * 0.2), h * (0.5 + Math.floor(i / 4) * 0.12), w * 0.07, w * 0.045, i, 0, 7); x.fill(); } }, 256); f.position.set(0, 0.65, 0.18); g.add(f); return g; })());
const KAFFEE = weg((() => { const g = new THREE.Group(); const b = zyl(0.2, 0.16, 0.45, std({ color: "#ffffff", roughness: 0.5 }), 14); b.position.y = 0.22; g.add(b); const d = zyl(0.21, 0.21, 0.06, std({ color: "#2a9a5a" }), 14); d.position.y = 0.46; g.add(d); return g; })());
const BLOCK = weg(box(0.7, 0.05, 1.0, std({ color: "#fbf8ee", roughness: 0.8 })));
// Goldbarren (Bling) und Klapphandy (Opa)
const KLAPP = weg((() => { const g = new THREE.Group(); const u = box(0.5, 0.08, 0.9, std({ color: "#3a3e48", roughness: 0.4 })); g.add(u); const o = box(0.5, 0.08, 0.9, std({ color: "#3a3e48", roughness: 0.4 })); o.position.set(0, 0.45, -0.45); o.rotation.x = -1.2; g.add(o); const s = tafel(0.38, 0.5, (x, w, h) => { x.fillStyle = "#9ad0a0"; x.fillRect(0, 0, w, h); x.fillStyle = "#1a3a20"; x.font = FONT(h * 0.1); x.textAlign = "center"; x.fillText(TXT("ALLE", "ALL"), w / 2, h * 0.3); x.fillText(TXT("KONTAKTE", "CONTACTS"), w / 2, h * 0.45); x.font = FONT(h * 0.13); x.fillText(TXT("SENDEN", "SEND"), w / 2, h * 0.8); }, 256); s.position.set(0, 0.5, -0.42); s.rotation.x = -1.2 - Math.PI / 2 + Math.PI / 2; s.rotation.x = 0.37; s.position.set(0, 0.47, -0.43); g.add(s); return g; })());
// Kehrmaschine von Bling (gold, zwei Bürsten, Rüssel)
const KEHR = weg((() => { const g = new THREE.Group(), gold = phys("#e8b83a", 0.3, 0.6), dk = std({ color: "#2a2a30", roughness: 0.6 }), gl = new THREE.MeshPhysicalMaterial({ color: "#9ad0f0", roughness: 0.05, transparent: true, opacity: 0.45 });
  const k = box(3.2, 2.6, 6.5, gold); k.position.y = 2.2; g.add(k); const kab = box(3.0, 2.2, 2.4, gold); kab.position.set(0, 4.5, 2.0); g.add(kab); const sch = box(2.8, 1.6, 0.08, gl); sch.position.set(0, 4.6, 3.22); g.add(sch);
  for (const [x, z] of [[-1.5, 2.2], [1.5, 2.2], [-1.5, -2.2], [1.5, -2.2]]) { const r = zyl(0.75, 0.75, 0.5, dk, 18); r.rotation.z = Math.PI / 2; r.position.set(x, 0.75, z); g.add(r); }
  const bu = []; for (const sx of [-1, 1]) { const b = new THREE.Group(); b.position.set(sx * 1.9, 0.45, 3.4); g.add(b); const s = zyl(0.9, 0.9, 0.25, std({ color: "#c8a030", roughness: 0.9 }), 18); b.add(s); for (let i = 0; i < 16; i++) { const a = i / 16 * 6.28, st = box(0.06, 0.1, 0.55, std({ color: "#8a6a1a" })); st.position.set(Math.cos(a) * 0.9, 0, Math.sin(a) * 0.9); st.rotation.y = -a; b.add(st); } bu.push(b); }
  const ruessel = new THREE.Group(); ruessel.position.set(0, 1.2, 3.3); g.add(ruessel); for (let i = 0; i < 7; i++) { const r = zyl(0.42, 0.42, 0.5, i % 2 ? dk : std({ color: "#3a3a42" }), 14); r.rotation.x = Math.PI / 2; r.position.set(0, -0.08 * i, 0.5 * i + 0.25); ruessel.add(r); } const mund = zyl(0.62, 0.45, 0.5, dk, 16); mund.rotation.x = Math.PI / 2; mund.position.set(0, -0.6, 3.6); ruessel.add(mund);
  const logo = tafel(3.0, 1.0, (x, w, h) => { x.fillStyle = "#1c1820"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffd23a"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.5); x.fillText("BLING", w / 2, h * 0.55); }, 256); logo.position.set(1.62, 2.6, -0.8); logo.rotation.y = Math.PI / 2; g.add(logo);
  const l2 = logo.clone(); l2.position.x = -1.62; l2.rotation.y = -Math.PI / 2; g.add(l2);
  g.userData = { bu, ruessel }; return g; })());
const kehr = (p, ry, t) => { legen(KEHR, p, ry); KEHR.userData.bu.forEach((b, i) => b.rotation.y = t * (i ? 9 : -9)); };
// Bagger (wie q05, gold-schwarz „BLING BAU“)
const BAGGER = weg((() => { const g = new THREE.Group(); const gelb = phys("#f2b81a", 0.35, 0.5), dunkel = std({ color: "#2a2a2e", roughness: 0.6 }), glas = new THREE.MeshPhysicalMaterial({ color: "#9ad0f0", roughness: 0.05, transparent: true, opacity: 0.5 });
  for (const s of [-1, 1]) { const k = box(1.4, 1.5, 7, dunkel); k.position.set(s * 2.0, 0.75, 0); g.add(k); }
  const dreh = new THREE.Group(); dreh.position.y = 1.6; g.add(dreh); const rumpf = box(4.6, 2.2, 6, gelb); rumpf.position.set(0, 1.1, -0.6); dreh.add(rumpf);
  const kab = box(2.2, 2.6, 2.6, gelb); kab.position.set(-1.1, 3.5, 1.2); dreh.add(kab); const sch = box(2.0, 1.8, 0.1, glas); sch.position.set(-1.1, 3.7, 2.52); dreh.add(sch);
  const schild = tafel(3.6, 1.0, (x, w, h) => { x.fillStyle = "#1c1820"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffd23a"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.5); x.fillText("BLING BAU", w / 2, h * 0.55); }, 512); schild.position.set(0, 1.4, -3.62); schild.rotation.y = Math.PI; dreh.add(schild);
  const arm1 = new THREE.Group(); arm1.position.set(1.0, 2.2, 1.6); dreh.add(arm1); const a1 = box(0.9, 0.9, 7.5, gelb); a1.position.z = 3.6; arm1.add(a1);
  const arm2 = new THREE.Group(); arm2.position.z = 7.3; arm1.add(arm2); const a2 = box(0.7, 0.7, 5, gelb); a2.position.z = 2.4; arm2.add(a2);
  const schau = new THREE.Group(); schau.position.z = 4.9; arm2.add(schau); const sb = box(2.2, 0.2, 1.6, dunkel); sb.position.set(0, -0.9, 0.6); schau.add(sb); const sr = box(2.2, 1.6, 0.2, dunkel); sr.position.set(0, -0.2, 0); schau.add(sr);
  g.userData = { dreh, arm1, arm2, schau, stellung: (h) => { arm1.rotation.x = lerp(-0.05, -0.95, h); arm2.rotation.x = lerp(1.5, 0.6, h); schau.rotation.x = lerp(0.6, -0.4, h); } }; g.userData.stellung(0.3); g.scale.setScalar(1.6); return g; })());
// Kran (Baustelle am Platzrand) und Laterne als Werkzeug in Opas Riesenhand
const LATERNE = weg(O.laterne({ hoehe: 8, an: false, punktlicht: false }));
const KRAN = weg((() => { const g = new THREE.Group(), ge = phys("#f2c21a", 0.4, 0.4); const m = box(0.8, 14, 0.8, ge); m.position.y = 7; g.add(m); const a = box(12, 0.6, 0.6, ge); a.position.set(3.5, 14, 0); g.add(a); const s = zyl(0.03, 0.03, 4, std({ color: "#222" }), 4); s.position.set(8.5, 12, 0); g.add(s); const h = box(0.5, 0.5, 0.5, std({ color: "#c8342a" })); h.position.set(8.5, 10, 0); g.add(h); return g; })());
// Goldener Hut (groß, zum Verkaufen), Gürtel, Badewanne (Angebote)
const GOLD = phys("#f0c030", 0.25, 0.8);
const HUT = weg((() => { const g = new THREE.Group(); const k = zyl(0.62, 0.62, 1.3, GOLD, 24); k.position.y = 0.65; g.add(k); const r = zyl(1.0, 1.0, 0.08, GOLD, 28); g.add(r); const b = zyl(0.63, 0.63, 0.2, std({ color: "#1c1820" }), 24); b.position.y = 0.2; g.add(b); return g; })());
const WANNE = weg((() => { const g = new THREE.Group(); const w = box(2.2, 0.9, 1.1, GOLD); w.position.y = 0.6; g.add(w); for (const [x, z] of [[-0.9, -0.4], [0.9, -0.4], [-0.9, 0.4], [0.9, 0.4]]) { const f = kug(0.14, GOLD, 8); f.position.set(x, 0.12, z); g.add(f); } return g; })());
const GUERTEL = weg((() => { const g = new THREE.Group(); const r = new THREE.Mesh(new THREE.TorusGeometry(0.9, 0.1, 6, 28), GOLD); g.add(r); const s = box(0.5, 0.36, 0.14, GOLD); s.position.y = -0.9; g.add(s); return g; })());
// Papas Handy (riesig, Bildschirm als Leinwand mit Bank-App; Tasten begehbar)
const HANDY_TX = (z) => (x, w, h) => { x.fillStyle = "#f4f6fa"; x.fillRect(0, 0, w, h); x.fillStyle = "#2a5ad8"; x.fillRect(0, 0, w, h * 0.12); x.fillStyle = "#fff"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.045); x.fillText(TXT("MEINE BANK", "MY BANK"), w / 2, h * 0.06);
  x.fillStyle = "#2a2430"; x.font = FONT(h * 0.03); x.fillText(TXT("Überweisung an: OPA", "Transfer to: GRANDPA"), w / 2, h * 0.16); x.fillStyle = "#e8ecf4"; x.fillRect(w * 0.08, h * 0.19, w * 0.84, h * 0.08); x.fillStyle = "#1a9a4a"; x.font = FONT(h * 0.06); x.fillText(z.betrag, w / 2, h * 0.232);
  const tasten = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "", "0", "⌫"]; for (let i = 0; i < 12; i++) { const cx = w * (0.22 + (i % 3) * 0.28), cy = h * (0.36 + Math.floor(i / 3) * 0.1); x.fillStyle = z.gedrueckt === tasten[i] && tasten[i] ? "#9ac0ff" : "#ffffff"; x.fillRect(cx - w * 0.12, cy - h * 0.042, w * 0.24, h * 0.084); x.fillStyle = "#2a2430"; x.font = FONT(h * 0.05); x.fillText(tasten[i], cx, cy); }
  x.fillStyle = "#2a5ad8"; x.fillRect(w * 0.08, h * 0.79, w * 0.84, h * 0.07); x.fillStyle = "#fff"; x.font = FONT(h * 0.035); x.fillText(TXT("ÜBERWEISEN", "SEND"), w / 2, h * 0.825);
  x.fillStyle = z.alles ? "#ff7a2a" : "#e8343a"; x.fillRect(w * 0.08, h * 0.88, w * 0.84, h * 0.07); x.fillStyle = "#fff"; x.fillText(TXT("ALLES ÜBERWEISEN", "SEND EVERYTHING"), w / 2, h * 0.915, w * 0.8); };
const HANDY = (() => { const g = new THREE.Group(); const k = box(1.1, 0.12, 2.2, std({ color: "#1c1e26", roughness: 0.35 })); g.add(k); const s = tafel(1.0, 2.0, HANDY_TX({ betrag: "0 €" }), 1024); s.rotation.x = -Math.PI / 2; s.position.y = 0.061; g.add(s); g.userData.schirm = s; g.visible = false; Wt.scene.add(g); return g; })();
let HZ = ""; const handyZ = (z) => { const k = JSON.stringify(z); if (k !== HZ) { HANDY.userData.schirm.userData.zeichne(HANDY_TX(z)); HZ = k; } };
const HS = 60;                                          // Handy-Skala (Bildschirm 60 × 120 – „so groß wie unser Schulhof“)
const HX = V(4000, 600, -4000);                         // Handy-Ort über den Wolken (weit weg von allem)
const handyPunkt = (u, v) => V(HX.x + (u - 0.5) * 1.0 * HS, HX.y + 0.07 * HS, HX.z + (v - 0.5) * 2.0 * HS);   // u 0…1 quer, v 0…1 von oben nach unten (Bildschirm)
const WOLKEN = []; { const r = zuf(8); for (let i = 0; i < 26; i++) { const w = O.wolke({ groesse: 6 + r() * 6, saat: i + 3 }); w.position.set(HX.x + (r() - 0.5) * 900, HX.y - 40 - r() * 60, HX.z + (r() - 0.5) * 900); if (Math.hypot(w.position.x - HX.x, w.position.z - HX.z) < 90) w.position.x += 180; Wt.scene.add(w); w.visible = false; WOLKEN.push(w); } }
const wolken = (an) => WOLKEN.forEach(w => w.visible = an);
// Wolken über dem Buntdorf (Riesen stecken mit Brust/Kopf darin)
const SWOLKEN = []; { const r = zuf(21); for (let i = 0; i < 22; i++) { const w = O.wolke({ groesse: 0.7 + r() * 0.6, saat: i + 40 }); w.userData.a = r() * 6.28; w.userData.r = 60 + r() * 180; w.userData.dy = r() * 14; Wt.scene.add(w); w.visible = false; SWOLKEN.push(w); } }
const swolken = (an, y = 95, mitte = P(40, 0)) => SWOLKEN.forEach((w) => { w.visible = an; const u = w.userData; w.position.set(mitte.x + Math.cos(u.a) * u.r, y + u.dy, mitte.z + Math.sin(u.a) * u.r); });
// Hügel hinter der Stadt (westlich, hinter den Häusern links)
const HUEGEL = weg((() => { const m = new THREE.Mesh(new THREE.SphereGeometry(150, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2), std({ color: "#7ab860", roughness: 0.95 })); m.scale.y = 0.38; m.receiveShadow = true; return m; })());
const HUEGEL_P = BD.pos(-250, 0, 30);
// Gehweg-Loch (Risse) für Herrn Pleite und Bling
const LOCH = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"); x.strokeStyle = "#5a544a"; x.lineWidth = 6; x.lineCap = "round"; for (let i = 0; i < 9; i++) { const a = i / 9 * 6.28; x.beginPath(); x.moveTo(128 + Math.cos(a) * 40, 128 + Math.sin(a) * 40); x.lineTo(128 + Math.cos(a + 0.2) * 90, 128 + Math.sin(a + 0.2) * 90); x.lineTo(128 + Math.cos(a - 0.1) * 122, 128 + Math.sin(a - 0.1) * 122); x.stroke(); }
  x.fillStyle = "rgba(40,34,28,0.7)"; x.beginPath(); x.arc(128, 128, 46, 0, 7); x.fill(); const tx = new THREE.CanvasTexture(c); return () => { const m = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 3.2).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false })); m.visible = false; Wt.scene.add(m); return m; }; })();
const LOCH_P = LOCH(), LOCH_B = LOCH();
const PLEITE_P = P(-7.6, 34), BLING_LOCH = P(-7.6, 24.5);
const imBoden = (f, p, tiefe, ry = 0, pose = {}) => { stell(f, p.clone().add(V(0, -tiefe, 0)), ry, pose); };   // tiefe in Welt-Einheiten
const herrPleite = (t, o = {}) => { imBoden(pleite, PLEITE_P, o.tiefe ?? 2.2, o.ry ?? Math.PI / 2, { ges: o.ges ?? "traurig", armL: 0.6, armR: o.armR ?? (0.9 + 0.2 * Math.sin(t * 1.3)), ...o.pose }); legen(LOCH_P, PLEITE_P.clone().add(V(0, 0.02, 0)), 0); if (o.kaffee !== false) legen(KAFFEE, hand(pleite).add(V(0, 0.12, 0)), 0); };

// ---------- Licht ----------
const draussen = (t, o = {}) => { S.tag(); nebel(o.nebel ?? NEBEL0); if (o.wolken) swolken(true, o.wolkenY, o.wolkenM); };
const drinnen = (t, o = {}) => { werkstatt(true); S.innen(WERKSTATT, o.st ?? 26, "#ffe0b0", o.fill ?? 10); Wt.U.uTag.value = 1; };
const kiosk = (t) => { const KI = K.kiosk(); KI.an(t); K.licht(KI); S.tag(); Wt.boden.visible = false; return KI; };
const himmel = (t) => { S.tag(); nebel(0.0004); wolken(true); Wt.boden.visible = false; };

// ---------- Orte, Kamera-Helfer ----------
const KI = K.kiosk(), KP = KI.pos;
const KALLE_P = () => KP(-6, 0.9, -13.2), ICH_KIOSK = () => KP(-6.2, 0, -7.6); const ICH_RY = Math.PI - 0.9;
const kalleSteht = (t, pose = {}) => { stell(kalle, KALLE_P(), 0.1, { ges: "froh", armR: 0.9 + 0.2 * Math.sin(t * 2), armL: 0.4, ...pose }); };
const nah = (q, f, abst = 6.5, seite = 0.6, h = 0, fov = 40) => S.nahK(q, f, abst, seite, h, fov);
const ry_ = (von, nach) => Math.atan2(nach.x - von.x, nach.z - von.z);
const riese = (f, k, p, ry, pose = {}) => { groesse(f, k); stell(f, p, ry, pose); f.updateMatrixWorld(true); return f; };
const ICH_BANK = () => WP(-15.4, 0.3, 19.6);
const opaAuf = (f, rechts = true, pose = {}) => { const h = hand(f, rechts); stell(opa, h.clone().add(V(0, 0.25 * f.scale.y / 0.78, 0)), f.rotation.y + Math.PI, { ges: "lachen", ...pose }); return opa; };
const opaAufBank = (dx, dz, ry, pose = {}) => stell(opa, WERK.userData.bankOben.clone().add(V(dx, 0, dz)), ry, { ges: "froh", ...pose });
const KAM_INNEN = (q, fov = 46) => fahrt(q, WP(-20.6, 4.4, 22.6), WP(-20.2, 4.2, 21.8), WP(-14.2, 3.0, 19.6), WP(-14.2, 3.0, 19.4), fov);
const PAPA_P = P(40, 0), PAPA_RY = -Math.PI / 2;       // Riesen-Papa steht auf dem Platz, Blick zur Straße
const papaRiese = (t, k = 22, pose = {}) => riese(papaR, k, PAPA_P, PAPA_RY, { ges: "froh", armL: 0.1, armR: 0.1, atmen: t, ...pose });
const OPA_P = P(-17.5, 21), OPA_RY = Math.PI / 2;      // Riesen-Opa über seiner Werkstatt, Blick zur Straße
const opaRiese = (t, k = 15, pose = {}) => riese(opaR, k, OPA_P, OPA_RY, { ges: "traurig", armL: 0.1, armR: 0.1, atmen: t, ...pose });
const SUED = (q, ziel = Q(30, 60, 0), fov = 58) => fahrt(q, Q(-1.5, 3.2, -150), Q(-1.5, 3.6, -138), ziel, ziel.clone().add(V(0, 4, 0)), fov);
// Nachbarn mit eigenen Tätigkeiten auf dem Gehweg (Fahrrad schieben, Toaster tragen, Hörgerät, Zeitung)
const nachbarn = (t, o = {}) => { const orte = [[7.2, -12, 0], [8.2, 44, Math.PI], [-7.4, -20, 0.2], [7.6, 62, Math.PI], [-7.2, 50, Math.PI], [8.0, -34, 0]];
  NB.forEach((f, i) => { if (o.n !== undefined && i >= o.n) return; const [x, z, ry] = orte[i]; const guck = o.hoch ? { kopfNeig: -0.5, ges: "staunen", armR: 0.4 + (i % 2) * 1.8 } : { ges: "froh", armR: 0.6 + 0.3 * Math.sin(t * 2 + i), armL: 0.3 };
    if (o.geh && i < 2) S.geh(f, P(x, z), P(x, z + (i ? -8 : 8)), t, o.t0 ?? 0, (o.t0 ?? 0) + 8, guck); else stell(f, P(x, z), o.hoch ? ry_(P(x, z), PAPA_P) : ry, guck); }); };

// =================== EINSTELLUNGEN ===================
// ===== Kapitel 1: Samstag – Opa, 2 cm =====
// 0 Hook: Regel · Opa winzig auf meiner Hand in der Werkstatt (Thumbnail links: ich weinend)
sh(E[0] + 0.1, (t, q) => { drinnen(t); schachtelAuf(); const tz = W_("und", 0, 0.62) - 0.15; cut(t, tz);
  if (t < tz) { draussen(t); nachbarn(t); herrPleite(t); stell(ich, P(-4.5, 12), Math.PI * 0.85, { ges: "froh", lauf: 1, phase: t * 6 }); stell(kalle, P(7.4, 16), -Math.PI / 2, { ges: "froh", armR: 1.2 }); stell(influ, P(7.6, 8), -Math.PI / 2 + 0.5, { ges: "lachen", armR: 1.6 });
    const sk = t > W_("euro", 0, 0.3) ? 1 : 0; if (sk) { zahl("1 € = 1 cm", Q(0, 9, 14), "#4ef07a", 2.4); }
    fahrt(eio(anteil(t, 0, tz)), Q(2, 14, -14), Q(1, 9, -6), Q(-4, 3, 18), Q(-4, 2.6, 16), 52); return; }
  ichThumb(); zahl("2 cm", kopf(opa, 0.35), "#ff5a5a", 0.4); const m = hand(ich).lerp(kopf(ich), 0.5);
  fahrt(eio(anteil(t, tz, E[0])), m.clone().add(V(-4.6, 0.2, -0.6)), m.clone().add(V(-3.9, 0.1, -0.4)), m, m, 44); });
const ichThumb = () => { stell(ich, ICH_BANK(), -Math.PI / 2 - 0.35, { ges: "weinen", armR: 1.5, armRz: 0.35, armL: 2.7, armLz: 0.2 }); groesse(opa, 2.2); opaAuf(ich, true, { ges: "lachen", armR: Math.PI / 2 }); opa.rotation.y = -Math.PI / 2 + 0.3; daumen(opa, true); };
// 1 Vorschau: zwei Tage später Papa 10 km groß · „fast alles gekostet“: zerdrückte Werkstatt
sh(E[1] + 0.1, (t, q) => { const tk = W_("fast", 1, 0.5) - 0.3; cut(t, tk);
  if (t < tk) { draussen(t, { nebel: 0.0007, wolken: true }); papaRiese(t, 22, { ges: "zwinkern", armR: Math.PI / 2, armRz: 0.5 }); daumen(papaR, true); nachbarn(t, { hoch: true });
    SUED(anteil(t, Z[1], tk), Q(34, 70, 0)); return; }
  draussen(t); werkstatt(false); opaRiese(t, 15, { ges: "traurig", kopfNeig: 0.5 }); stell(ich, P(-4, 18), -Math.PI / 2, { ges: "traurig" });
  fahrt(eio(anteil(t, tk, E[1])), Q(6, 5, 2), Q(5, 6, 4), Q(-15, 2, 22), Q(-15, 3, 22), 52); });
// 2 Samstag 8 Uhr · Opa in der Streichholzschachtel, Schraubenzieher wie ein Baumstamm
sh(E[2] + 0.1, (t, q) => { drinnen(t); schachtelAuf(); S.karte(TXT("SAMSTAG 8:00", "SATURDAY 8:00")); const o = WERK.userData.bankOben, ts = W_("schraubenzieher", 2, 0.55) - 0.2; cut(t, ts);
  if (t < ts) { SCHACHTEL.userData.schublade.position.x = 0.3; opaAufBank(0.2, -1.2 + 0.05, Math.PI, { ges: "froh", armR: 0.6 + 0.3 * Math.sin(t * 3) }); opa.position.copy(SCHACHTEL.localToWorld(V(0.3, 0.2, -0.05)));
    fahrt(eio(anteil(t, Z[2], ts)), o.clone().add(V(-2.2, 1.0, -1.6)), o.clone().add(V(-1.4, 0.6, -1.4)), o.clone().add(V(0, 0.1, -1.2)), o.clone().add(V(0, 0.12, -1.2)), 42); return; }
  opaAufBank(-0.1, 0.55, Math.PI / 2, { ges: "staunen", armL: 1.5, armR: 1.5, lauf: 0 }); fahrt(eio(anteil(t, ts, E[2])), o.clone().add(V(-0.9, 0.18, 1.0)), o.clone().add(V(-0.8, 0.22, 0.8)), o.clone().add(V(0, 0.15, 0.3)), o.clone().add(V(0, 0.15, 0.3)), 44); });
// 3 Seit 40 Jahren repariert er alles in unserer Straße – umsonst: Opa dreht winzige Schraube am Toaster der Nachbarin
sh(E[3] + 0.1, (t, q) => { drinnen(t); schachtelAuf(); const o = WERK.userData.bankOben; const TOA = WERK.children.find(c => c.geometry?.parameters?.width === 0.9 && c.geometry.parameters.height === 0.6);
  opaAufBank(0.4, 0.9, Math.PI, { ges: "froh", armR: 1.4 + 0.3 * Math.sin(t * 8), armL: 1.2 }); stell(NB[1], WP(-19.6, 0.3, 17.0), Math.PI / 2 - 0.6, { ges: "froh", armL: 1.0, armR: 1.0 });
  if (t > W_("umsonst", 3, 0.6) - 0.1) zahl("0 €", kopf(opa, 0.45), "#4ef07a", 0.9);
  fahrt(eio(AN(t, 3)), o.clone().add(V(-3.6, 1.4, 2.6)), o.clone().add(V(-3.2, 1.2, 2.2)), o.clone().add(V(0, 0.2, 0.8)), o.clone().add(V(0, 0.2, 0.8)), 44); });
// 4 Dann ist es dunkel geworden · vor dem Fenster ein goldener Schuh, groß wie ein Bus
sh(E[4] + 0.1, (t, q) => { drinnen(t, { st: 18 }); schachtelAuf(); riese(blingR, 10, P(-1, 21), -Math.PI / 2, { ges: "grinsen", armL: 0.2, armR: 0.2 }); const ts = W_("schuh", 4, 0.3) - 0.3;
  opaAufBank(0.3, -0.3, Math.PI / 2, { ges: "staunen", kopfNeig: -0.3 }); stell(ich, WP(-17.6, 0.3, 16.4), Math.PI / 2, { ges: t > ts ? "angst" : "staunen", armL: 0.3, armR: 0.3 });
  fahrt(eio(AN(t, 4)), WP(-20.2, 3.6, 21.8), WP(-19.4, 3.4, 21.0), WP(-10, 3.0 + 1.5 * ease(anteil(t, ts, E[4])), 20.5), WP(-8, 3.4, 20.5), 52); });
// 5 Baron Bling: 500.000 €, 5 km groß · ihm gehört das Grundstück (Blick von der Straße nach oben)
sh(E[5] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); werkstatt(true); riese(blingR, 10, P(-1, 21), -Math.PI / 2, { ges: "grinsen", armL: 0.2 + 0.8 * ease(anteil(t, Z[5] + 2.2, Z[5] + 3.4)), armR: 0.3 });
  const tg = W_("grundstück", 5, 0.5) - 0.3; if (t > Z[5] + 0.8) zahl("500.000 €", kopf(blingR, 8), "#ffd23a", 7); cut(t, tg);
  if (t < tg) { fahrt(eio(anteil(t, Z[5], tg)), Q(6, 2.6, -36), Q(5, 3.0, -32), Q(-1, 24, 21), Q(-1, 34, 21), 62); return; }
  fahrt(eio(anteil(t, tg, E[5])), Q(14, 24, -8), Q(12, 28, -4), Q(-15, 2, 21), Q(-15, 3, 21), 56); });
// 6 Ein goldener Brief segelt herunter, groß wie unsere Haustür
sh(E[6] + 0.1, (t, q) => { draussen(t); werkstatt(true); const u = AN(t, 6), p = Q(-8 + 2 * Math.sin(u * 7), 30 - 27 * ease(u), 21 + 1.5 * Math.cos(u * 5));
  legen(BRIEF, p, Math.PI / 2 + 0.6 * Math.sin(u * 6), 0.4 * Math.sin(u * 9), 0.3 * Math.cos(u * 7)); stell(ich, P(-9, 18), Math.PI * 0.15, { ges: "staunen", kopfNeig: -0.4 });
  fahrt(eio(u), Q(2, 3, 8), Q(2, 3.4, 9), p, p, 54); });
// 7 Brief: 1.000 € Miete bis Montag 8 Uhr, sonst kommt der Bagger (Bling spricht von oben)
sh(E[7] + 0.1, (t, q) => { draussen(t); werkstatt(true); const tb = W_("bagger", 7, 0.3) - 0.2; cut(t, tb);
  if (t < tb) { legen(BRIEF, P(-11.5, 19.5, 2.8), Math.PI / 2, -0.12); stell(ich, P(-8.6, 16.2), Math.PI * 0.2, { ges: "staunen", armL: 0.3 });
    fahrt(eio(anteil(t, Z[7], tb)), Q(-4, 3.0, 19.2), Q(-4.8, 3.0, 19.4), Q(-11.4, 2.9, 19.5), Q(-11.4, 2.9, 19.5), 44); return; }
  riese(blingR, 10, P(-1, 21), -Math.PI / 2, { ges: "reden", armR: 1.6, armL: 0.2 }); fahrt(eio(anteil(t, tb, E[7])), Q(-9, 2.5, 18), Q(-9, 2.5, 18.5), Q(-1, 50, 21), Q(-1, 51, 21), 50); });
// 8 Opa schaut auf den Brief: Tausend Euro. Er hat zwei. (Opa winzig vor dem riesigen Brief)
sh(E[8] + 0.1, (t, q) => { drinnen(t); const o = WERK.userData.bankOben; legen(BRIEF, o.clone().add(V(0.9, 2.5, 1.0)), -Math.PI / 2, 0.1); BRIEF.scale.setScalar(0.5); stell(opa, o.clone().add(V(-0.3, 0, 1.0)), Math.PI / 2, { ges: "traurig", kopfNeig: -0.4 });
  const tz = W_("zwei", 8, 0.5) - 0.2; if (t > tz) zahl("2 €", kopf(opa, 0.45), "#ff5a5a", 0.9); stell(ich, WP(-16.6, 0.3, 21.3), Math.PI / 2 + 0.4, { ges: "traurig" });
  fahrt(eio(AN(t, 8)), o.clone().add(V(-1.8, 0.4, 0.2)), o.clone().add(V(-1.5, 0.35, 0.4)), o.clone().add(V(0.5, 1.0, 1.0)), o.clone().add(V(0, 0.25, 1.0)), 50); });
// 9 Like/Abo: ich drehe mich zur Kamera, Daumen hoch, Opa auf meiner Schulter winkt
sh(E[9] + 0.1, (t, q) => { drinnen(t); schachtelAuf(); stell(ich, WP(-15.4, 0.3, 21.0), -Math.PI / 2 - 0.2, { ges: "froh", armR: Math.PI / 2 + 0.1 * Math.sin(t * 3) }); daumen(ich, true);
  const k = kopf(ich); stell(opa, k.clone().add(V(0, -1.05, -0.72)).add(V(0, 0, 0)), ich.rotation.y, { ges: "lachen", armR: 2.6 + 0.3 * Math.sin(t * 7) }); opa.position.copy(ich.localToWorld(V(-1.1, 4.0, 0)));
  nah(q, ich, 4.2, 0.6, -0.6, 44); });
// 10 Mama rechnet: Papa 181, Mama 168, ich 152 (Küchentisch? nein: Familie vor der Werkstatt, Zahlen über den Köpfen)
const FAM = { papa: P(-8.6, 14), mama: P(-8.4, 17.6), ich: P(-8.0, 20.6) };
sh(E[10] + 0.1, (t, q) => { draussen(t); werkstatt(true); stell(papa, FAM.papa, Math.PI / 2 - 0.3, { ges: "froh", armL: 0.3, armR: 0.3 }); stell(mama, FAM.mama, Math.PI / 2, { ges: "ernst", armR: 1.5, armL: 1.3 }); stell(ich, FAM.ich, Math.PI / 2 + 0.3, { ges: "staunen" });
  if (t > W_("hunderteinundachtzig", 10, 0.5) - 0.2) zahl("181 €", kopf(papa, 1.3), "#4ef07a", 1.3); if (t > W_("hundertachtundsechzig", 10, 0.5) - 0.2) zahl("168 €", kopf(mama, 1.3), "#4ef07a", 1.3); if (t > W_("hundertzweiundfünfzig", 10, 0.5) - 0.2) zahl("152 €", kopf(ich, 1.3), "#4ef07a", 1.3);
  fahrt(eio(AN(t, 10)), Q(3.2, 4.4, 13.5), Q(2.6, 4.2, 16.5), Q(-8.4, 3.6, 16.2), Q(-8.4, 3.6, 17.4), 50); });
// 11 Zusammen 500 – und wenn wir sie Opa geben, sind wir alle drei so groß wie ein Gartenzwerg
const ZWERG = weg((() => { const g = new THREE.Group(); const k = zyl(0.3, 0.45, 0.9, std({ color: "#3a7ae8" }), 12); k.position.y = 0.45; g.add(k); const h = kug(0.28, std({ color: "#f0c8a0" })); h.position.y = 1.1; g.add(h); const m = new THREE.Mesh(new THREE.ConeGeometry(0.3, 0.8, 12), std({ color: "#e8343a" })); m.position.y = 1.6; g.add(m); const b = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.5, 10), std({ color: "#f4f4f4" })); b.rotation.x = Math.PI; b.position.set(0, 0.85, 0.15); g.add(b); return g; })());
sh(E[11] + 0.1, (t, q) => { draussen(t); werkstatt(true); const tg = W_("geben", 11, 0.5) - 0.2, u = ease(anteil(t, tg, tg + 1.6)), k = lerp(1, 0.32, u); legen(ZWERG, P(-6.6, 22.6), -Math.PI / 2 - 0.4); ZWERG.scale.setScalar(1.3);
  [[papa, FAM.papa], [mama, FAM.mama], [ich, FAM.ich]].forEach(([f, p]) => { groesse(f, k); stell(f, p.clone().add(V(0, 0, 0)), Math.PI / 2 + 0.2, { ges: u > 0.5 ? "angst" : "ernst", armL: 0.3, armR: 0.3 }); });
  if (t < tg) zahl(TXT("ZUSAMMEN: 500 €", "TOGETHER: 500 €"), Q(-8.4, 7.8, 17.4), "#4ef07a", 1.6);
  fahrt(eio(AN(t, 11)), Q(1.5, 3.6, 21), Q(0.5, 2.2, 21), Q(-8.2, 2.6, 18), Q(-8.2, 1.0, 19), 50); });
// 12 Kleiner als ein Gartenzwerg ist gefährlich · Herr Pleite von nebenan steckt bis zum Bauch im Gehweg (Saat: Schulden → Boden)
sh(E[12] + 0.1, (t, q) => { draussen(t); werkstatt(true); const tp = W_("pleite", 12, 0.5) - 0.3, ts = W_("sinkt", 12, 0.4) - 0.1; cut(t, tp); stell(trainer, P(7.2, 48), Math.PI, { ges: "froh", lauf: 1, phase: t * 7 }); trainer.position.z -= (t - Z[12]) * 2.4;
  herrPleite(t, { ges: t > ts ? "schwitzen" : "traurig", tiefe: t > ts ? 2.2 + 0.25 * ease(anteil(t, ts, E[12])) : 2.2, kaffee: true }); if (t > W_("schulden", 12, 0.5)) zahl("−30 €", kopf(pleite, 1.2), "#ff5a5a", 1.2);
  if (t < tp) { fahrt(eio(anteil(t, Z[12], tp)), Q(0, 3.0, 26), Q(-0.5, 2.6, 27), Q(-7.6, 1.6, 34), Q(-7.6, 1.6, 34), 44); return; }
  fahrt(eio(anteil(t, tp, E[12])), Q(-3.0, 1.6, 31.2), Q(-3.6, 1.4, 31.8), Q(-7.6, 1.2, 34), Q(-7.6, 0.8, 34), 46); });
// 13 Da hat draußen etwas laut gebrummt (innen: Werkzeug zittert an der Wand, Opa auf dem Boden dreht sich um)
sh(E[13] + 0.1, (t, q) => { drinnen(t); schachtelAuf(); SCHRAUBER.position.x += 0.02 * Math.sin(t * 60); stell(opa, WP(-13.8, 0.3, 24.0), Math.PI / 2 + 0.3, { ges: "staunen", lauf: 0 }); stell(ich, WP(-16.5, 0.3, 16.6), Math.PI / 2 + 0.6, { ges: "staunen", kopfDreh: 0.4 });
  fahrt(eio(AN(t, 13)), WP(-20.5, 3.6, 17.6), WP(-20.1, 3.6, 18.0), WP(-13.6, 1.6, 23.4), WP(-13.6, 1.4, 23.6), 48); });
// 14 Blings Kehrmaschine saugt alles unter 5 cm · Opa auf dem Weg zur Tür
sh(E[14] + 0.1, (t, q) => { const tk = W_("kleiner", 14, 0.2) - 0.2, to = W_("opa", 14, 0.5) - 0.3; cut(t, to); const kp = P(-6.0 - 0.6 * ease(AN(t, 14)), 25.5, 0.3);
  if (t < to) { draussen(t); werkstatt(true); kehr(kp, -Math.PI / 2, t); stell(fahrer, kp.clone().add(V(0.6, 3.0, -1.0)), -Math.PI / 2, { ges: "ernst", sitz: 0 }); fahrer.visible = false;
    if (t > tk) zahl("< 5 cm", Q(-5, 8, 25.5), "#ff5a5a", 1.6); fahrt(eio(anteil(t, Z[14], to)), Q(6, 4.2, 12), Q(5, 4.0, 15), Q(-7, 1.8, 25.5), Q(-8, 1.6, 25.5), 50); return; }
  drinnen(t); kehr(kp, -Math.PI / 2, t); S.geh(opa, WP(-14.2, 0.3, 21.6), WP(-13.2, 0.3, 24.4), t, to, E[14], { ges: "froh" });
  fahrt(eio(anteil(t, to, E[14])), WP(-14.8, 0.55, 20.2), WP(-14.7, 0.5, 20.8), WP(-13.0, 0.35, 24.4), WP(-12.6, 0.35, 25.0), 50); });
// 15 Ich springe quer über die Werkbank · die Bürsten an der Schwelle
sh(E[15] + 0.1, (t, q) => { drinnen(t); schachtelAuf(); const u = ease(AN(t, 15)), p = WP(lerp(-16.2, -13.6, u), 0.3 + 3.2 * Math.sin(Math.PI * Math.min(1, u * 1.2)), lerp(18.0, 23.6, u)); kehr(P(-5.0, 25.5), -Math.PI / 2, t);
  stell(ich, p, ry_(WP(-16.2, 0, 18), WP(-13.6, 0, 23.6)), { ges: "schreien", renn: 1, phase: t * 9, armL: 2.6, armR: 2.6 }); S.geh(opa, WP(-13.2, 0.3, 24.4), WP(-12.9, 0.3, 25.0), t, Z[15], E[15], { ges: "froh" });
  fahrt(eio(AN(t, 15)), WP(-21.0, 4.8, 15.4), WP(-20.6, 4.8, 15.8), WP(-14.8, 2.4, 21.0), WP(-13.6, 1.8, 23.6), 58); });
// 16 Opa an der Jacke erwischt, 1 cm vor dem Rüssel (Bodennähe: nur meine Hand kommt ins Bild)
sh(E[16] + 0.1, (t, q) => { drinnen(t); kehr(P(-5.0, 25.5), -Math.PI / 2, t); const u = ease(anteil(t, Z[16] + 0.6, Z[16] + 1.4)), o0 = WP(-12.7, 0.3, 25.3);
  stell(ich, WP(-16.0, 0.3, 24.2), Math.PI / 2 + 0.25, { ges: "schreien", neig: 0.55, armR: 1.35, armL: 0.4 }); const h = hand(ich); const z = o0.clone().lerp(h.clone().add(V(0, -0.35, 0)), u);
  stell(opa, z, Math.PI / 2, { ges: "angst", armL: 2.4, armR: 2.4, renn: u < 0.5 ? 1 : 0, phase: t * 12 }); groesse(opa, 1.6); if (u > 0.5) zahl("1 cm", o0.clone().add(V(0.2, 0.7, 0)), "#ff5a5a", 0.35);
  fahrt(eio(AN(t, 16)), WP(-13.6, 0.55, 27.3), WP(-13.6, 0.6, 27.1), WP(-12.9, 0.45, 25.2), WP(-13.0, 0.55, 25.0), 52); });
// 17 Opa: „Danke, mein Junge. Aber am Montag kannst du mich nicht festhalten.“ (Cliffhanger)
sh(E[17] + 0.1, (t, q) => { drinnen(t, { st: 20 }); schachtelAuf(); stell(ich, WP(-15.2, 0.3, 21.6), -Math.PI / 2 + 0.3, { ges: "traurig", armR: 1.45 }); opaAuf(ich, true, { ges: t > W_("aber", 17, 0.4) ? "traurig" : "reden", armR: 0.4 }); opa.rotation.y = ich.rotation.y + Math.PI;
  const tm = W_("montag", 17, 0.4); if (t > tm) S.karte(TXT("MONTAG 8:00", "MONDAY 8:00"), "", "rot");
  fahrt(eio(AN(t, 17)), hand(ich).add(V(-1.7, 0.6, 0.9)), hand(ich).add(V(-1.4, 0.5, 0.7)), hand(ich).add(V(0, 0.2, 0)), hand(ich).add(V(0, 0.2, 0)), 42); });

// ===== Kapitel 2: Die Rubbelkarte =====
// 18 Ich renne zu Kalle · Kiosk-Kalle verkauft wirklich alles, aber mit Haken
sh(E[18] + 0.1, (t, q) => { kiosk(t); const tk = W_("kiosk-kalle", 18, 0.3) - 0.3; cut(t, tk); kalleSteht(t, { ges: "lachen", armR: 1.6 + 0.3 * Math.sin(t * 4) });
  if (t < tk) { S.geh(ich, KP(14, 0, 6), ICH_KIOSK(), t, Z[18], tk + 0.4, { ges: "ernst" }, true); fahrt(eio(anteil(t, Z[18], tk)), KP(10, 3, 14), KP(6, 3.2, 10), KP(2, 2.6, -4), KP(-3, 2.6, -8), 50); return; }
  stell(ich, ICH_KIOSK(), ICH_RY, { ges: "ernst", armL: 0.3 }); legen(KAFFEE, hand(kalle).add(V(0, 0.1, 0)), 0); if (t > W_("haken", 18, 0.5) - 0.2) zahl("?", kopf(kalle, 1.6), "#ffd23a", 2.0);
  nah(q, kalle, 8, -1.4, -0.4, 42); });
// 19 Kalle: „Eine Million? Hab ich da! Die letzte Packung Glücks-Flakes. Mit Rubbelkarte. Ein Euro.“
sh(E[19] + 0.1, (t, q) => { kiosk(t); const tp = W_("packung", 19, 0.2) - 0.3; stell(ich, ICH_KIOSK(), ICH_RY, { ges: "staunen" });
  kalleSteht(t, { ges: t < tp ? "lachen" : "reden", armR: t < tp ? 2.5 : 1.5, armL: t < tp ? 0.4 : 1.5 }); if (t > tp) legen(FLAKES, hand(kalle).lerp(hand(kalle, false), 0.5).add(V(0, -0.5, 0.3)), 0.1);
  if (t > W_("euro", 19, 0.5) - 0.2) zahl("1 €", kopf(kalle, 1.5), "#ffd23a", 1.4); nah(q, kalle, 7.2, 1.6, -0.6, 42); });
// 20 Ich gebe meinen Euro · ich schrumpfe 1 cm, Kalle wächst 1 cm
sh(E[20] + 0.1, (t, q) => { kiosk(t); const ts = W_("geschrumpft", 20, 0.3) - 0.2, u = ease(anteil(t, ts, ts + 0.8)); groesse(ich, 1 - 0.04 * u); groesse(kalle, 1 + 0.04 * u);
  stell(ich, ICH_KIOSK(), ICH_RY, { ges: u > 0.5 ? "staunen" : "froh", armR: t < ts ? 1.5 : 0.4 }); kalleSteht(t, { ges: "lachen", armR: 1.5 }); if (t > ts) { zahl("−1 cm", kopf(ich, 1.0), "#ff5a5a", 1.0); zahl("+1 cm", kopf(kalle, 1.2), "#4ef07a", 1.0); }
  fahrt(eio(AN(t, 20)), KP(0.5, 3.8, -5.0), KP(0.0, 3.8, -5.6), KP(-6.1, 3.2, -10), KP(-6.1, 3.2, -10), 50); });
// 21 Kleingedrucktes: „Gewinn geht auf das Konto eines Erwachsenen“ (Rubbelkarte groß)
const karteVor = (f, d = 1.5) => { const k = kopf(f); legen(RUBBEL, k.clone().add(V(Math.sin(f.rotation.y) * d, -1.3, Math.cos(f.rotation.y) * d)), f.rotation.y + Math.PI, -0.7); };
const karteKam = (q, f, fov = 36, nah_ = 1.4) => { const c = RUBBEL.position, vor = V(Math.sin(f.rotation.y), 0, Math.cos(f.rotation.y)), re = V(vor.z, 0, -vor.x); const C = c.clone().addScaledVector(re, -nah_).addScaledVector(vor, 0.5).add(V(0, 0.35, 0)); RUBBEL.rotation.set(0, ry_(c, C), 0); RUBBEL.rotation.x = -0.15; fahrt(q, C, C.clone().lerp(c, 0.12), c, c, fov); };
const schulter = (q, f, ziel, d = 1.0, fov = 40) => { const k = kopf(f), vor = V(Math.sin(f.rotation.y), 0, Math.cos(f.rotation.y)), re = V(vor.z, 0, -vor.x); const a = k.clone().addScaledVector(vor, -0.15 * d).addScaledVector(re, -0.55 * d).add(V(0, 1.0 * d, 0)); fahrt(q, a, a.clone().addScaledVector(vor, 0.15), ziel, ziel, fov); };
sh(E[21] + 0.1, (t, q) => { kiosk(t); rubbel(0); stell(ich, ICH_KIOSK(), ICH_RY, { ges: "froh", armL: 1.3, armR: 1.3 }); kalleSteht(t); karteVor(ich); karteKam(AN(t, 21), ich, 30, 1.3); });
// 22 Ich habe nicht hingeschaut, ich habe gerubbelt
sh(E[22] + 0.1, (t, q) => { kiosk(t); rubbel(0); stell(ich, ICH_KIOSK(), ICH_RY, { ges: "kneifen", armL: 1.3, armR: 1.3 + 0.2 * Math.sin(t * 30) }); kalleSteht(t); karteVor(ich);
  nah(q, ich, 4.2, 0.8, -0.6, 44); });
// 23 Erstes Feld: eine Million. Zweites Feld: eine Million.
sh(E[23] + 0.1, (t, q) => { kiosk(t); rubbel(t > W_("zweites", 23, 0.5) + 0.3 ? 2 : t > Z[23] + 0.6 ? 1 : 0); stell(ich, ICH_KIOSK(), ICH_RY, { ges: "staunen", armL: 1.3, armR: 1.3 }); kalleSteht(t); karteVor(ich); karteKam(AN(t, 23), ich, 36, 1.4); });
// 24 Drittes Feld … (Nahaufnahme, Spannung)
sh(E[24] + 0.1, (t, q) => { kiosk(t); rubbel(2); stell(ich, ICH_KIOSK(), ICH_RY, { ges: "schwitzen", armL: 1.3, armR: 1.3 }); kalleSteht(t, { ges: "staunen" }); karteVor(ich); karteKam(AN(t, 24), ich, 24, 1.2); });
// 25 Eine Million.
sh(E[25] + 0.1, (t, q) => { kiosk(t); rubbel(3); stell(ich, ICH_KIOSK(), ICH_RY, { ges: "staunen", armL: 1.3, armR: 1.3 }); kalleSteht(t, { ges: "staunen" }); karteVor(ich); zahl("1.000.000 €", kopf(ich, 1.6), "#4ef07a", 1.6);
  nah(q, ich, 5.2, -0.4, -0.2, 44); });
// 26 Kalle lässt den Kaffee fallen · ich schreie · Papa (wollte Brötchen) nimmt die Karte
sh(E[26] + 0.1, (t, q) => { kiosk(t); rubbel(3); const tp = W_("papa", 26, 0.3) - 0.3, tn = W_("genommen", 26, 0.3) - 0.2; cut(t, tp);
  if (t < tp) { const u = anteil(t, Z[26] + 0.2, Z[26] + 0.9); kalleSteht(t, { ges: "staunen", armR: 1.0 - u }); legen(KAFFEE, hand(kalle).add(V(0, 0.1 - 2.2 * u * u, 0.6 * u)), 0, u * 2); stell(ich, ICH_KIOSK(), ICH_RY, { ges: "schreien", armL: 2.8, armR: 2.8, huepf: 0.4 * Math.abs(Math.sin(t * 7)) });
    fahrt(eio(anteil(t, Z[26], tp)), KP(-0.2, 3.4, -7.0), KP(-0.6, 3.5, -7.6), KP(-6, 2.8, -11), KP(-6, 2.8, -11), 50); return; }
  kalleSteht(t, { ges: "staunen" }); stell(ich, ICH_KIOSK(), Math.PI - 0.6, { ges: "angst", armL: 0.4, armR: t < tn ? 1.3 : 0.5 });
  S.geh(papa, KP(-2, 0, -5), KP(-4.4, 0, -8.0), t, tp, tn, { ges: "froh" }); if (t > tn - 0.3) { stell(papa, KP(-4.4, 0, -8.0), -Math.PI / 2 - 0.4, { ges: "lachen", armR: 1.7 }); legen(RUBBEL, hand(papa).add(V(0, 0.35, 0)), papa.rotation.y + Math.PI, 0.3); legen(FLAKES, KP(-5.2, 0, -7.2), 0.3); }
  fahrt(eio(anteil(t, tp, E[26])), KP(1.4, 3.6, -3.6), KP(0.8, 3.6, -4.2), KP(-5.2, 3.0, -8.8), KP(-5.2, 3.0, -8.8), 48); });
// 27 Papa: „Kein Problem! Ich bin der Erwachsene!“
sh(E[27] + 0.1, (t, q) => { kiosk(t); rubbel(3); kalleSteht(t, { ges: "staunen" }); stell(papa, KP(-4.4, 0, -8.0), -Math.PI / 2 - 0.2, { ges: "lachen", armR: 2.5 }); legen(RUBBEL, hand(papa).add(V(0, 0.35, 0)), papa.rotation.y + Math.PI, 0.3);
  stell(ich, ICH_KIOSK(), Math.PI - 0.9, { ges: "angst" }); fahrt(AN(t, 27), KP(1.0, 4.2, -3.2), KP(0.6, 4.1, -3.6), kopf(papa, -0.4), kopf(papa, -0.4), 44); });
// 28 Und dann ist mein Papa gewachsen (vor dem Kiosk: erst ×2, die Kamera fährt zurück)
sh(E[28] + 0.1, (t, q) => { kiosk(t); const u = ease(AN(t, 28)); kalleSteht(t, { ges: "angst" }); riese(papa, 1 + 2.2 * u, KP(-3.2, 0, -6.0), -Math.PI / 2 - 0.3, { ges: "staunen", armL: 0.5, armR: 0.5 }); stell(ich, ICH_KIOSK(), Math.PI - 1.2, { ges: "staunen", kopfNeig: -0.4 });
  fahrt(eio(u), KP(4, 3.4, 2), KP(8, 4.4, 8), KP(-4, 4, -8), KP(-4, 10, -8), 52); });
// 29 Erst durch das Dach der Bushaltestelle, dann über die Laterne, dann über unser Haus (Straße: Papa wächst an der Haltestelle am Platz)
const HALT = O.haltestelle({ farbe: "#2a8ae8" }); HALT.position.copy(P(34, 0)); HALT.rotation.y = -Math.PI / 2; Wt.scene.add(HALT); HALT.visible = false;
const LAT2 = O.laterne({ hoehe: 8, an: false, punktlicht: false }); LAT2.position.copy(P(31, -6)); Wt.scene.add(LAT2); LAT2.visible = false;
sh(E[29] + 0.1, (t, q) => { draussen(t, { nebel: 0.0009 }); HALT.visible = LAT2.visible = true; const u = AN(t, 29), k = u < 0.33 ? lerp(1, 2.4, ease(u / 0.33)) : u < 0.66 ? lerp(2.4, 4.5, ease((u - 0.33) / 0.33)) : lerp(4.5, 9, ease((u - 0.66) / 0.34));
  if (u < 0.2) HALT.visible = false; papaRiese(t, k, { ges: "staunen", armL: 0.4, armR: 0.4 }); nachbarn(t, { hoch: true, n: 4 }); stell(ich, P(7.8, 4), PAPA_RY + Math.PI, { ges: "staunen", kopfNeig: -0.5 });
  fahrt(eio(u), Q(-2, 3.2, -24), Q(-3, 4.0, -30), Q(30, 6 + 4.2 * k, 0), Q(30, 6 + 4.6 * k, 0), 56); });
// 30 Autos hupen um seine Schuhe · Tauben aus den Haaren · Herr Pleite reibt sich die Augen · Meme: einer prellt stur den Ball (HUSS!)
const AUTOS = [O.sportwagen({ farbe: "#e84a4a", groesse: 1.25 }), O.sportwagen({ farbe: "#3a8ae8", groesse: 1.25 }), O.sportwagen({ farbe: "#f2c21a", groesse: 1.25 })]; AUTOS.forEach(a => { a.visible = false; Wt.scene.add(a); });
const TAUBEN = weg(new THREE.InstancedMesh(new THREE.BoxGeometry(0.9, 0.5, 1.2), std({ color: "#9aa4b8", roughness: 0.8 }), 24)); TAUBEN.frustumCulled = false;
const tauben = (mitte, u) => { TAUBEN.visible = true; const m4 = new THREE.Matrix4(), r = zuf(5); for (let i = 0; i < 24; i++) { const a = r() * 6.28, d = u * (30 + r() * 40); m4.makeRotationY(a).setPosition(mitte.x + Math.cos(a) * d, mitte.y + u * (10 + r() * 20) + 3 * Math.sin(u * 30 + i), mitte.z + Math.sin(a) * d); TAUBEN.setMatrixAt(i, m4); } TAUBEN.instanceMatrix.needsUpdate = true; };
sh(E[30] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008, wolken: true }); papaRiese(t, 22, { ges: "staunen" }); const ta = W_("tauben", 30, 0.3) - 0.3, tp = W_("pleite", 30, 0.3) - 0.3; cut(t, ta); cut(t, tp);
  if (t < ta) { const fu = PAPA_P; AUTOS.forEach((a, i) => { a.visible = true; const w = t * 0.35 + i * 2.1; a.position.copy(fu.clone().add(V(Math.cos(w) * 30, 0.3, Math.sin(w) * 30))); a.rotation.y = -w; });
    stell(influ, P(22, -10), ry_(P(22, -10), PAPA_P) + 0.6, { ges: "lachen", armR: 2.3 }); M.trainiert(t, NB[3], P(20, 10), 0.4, { wort: "HUSS!", gr: 0.8 });
    fahrt(eio(anteil(t, Z[30], ta)), Q(14, 2.0, -20), Q(15, 2.2, -16), Q(36, 4, -8), Q(38, 5, -6), 54); return; }
  if (t < tp) { tauben(kopf(papaR, 4), anteil(t, ta, tp)); fahrt(eio(anteil(t, ta, tp)), kopf(papaR).add(V(-90, -20, 40)), kopf(papaR).add(V(-80, -16, 36)), kopf(papaR, 6), kopf(papaR, 8), 50); return; }
  herrPleite(t, { ges: "staunen", armR: 2.6 + 0.2 * Math.sin(t * 9), ry: Math.PI / 2 + 0.5, pose: { armL: 2.6, kopfNeig: -0.4 } }); fahrt(eio(anteil(t, tp, E[30])), Q(-1.6, 1.8, 31.4), Q(-2, 1.8, 31.8), Q(-7.6, 1.3, 34), Q(-7.6, 1.5, 34), 44); });
// 31 10 km · Kopf über den Wolken · zwinkert, Daumen hoch (Thumbnail rechts, Pflicht)
sh(E[31] + 0.1, (t, q) => { draussen(t, { nebel: 0.0006, wolken: true }); const tz = W_("gezwinkert", 31, 0.3) - 0.2, tw = W_("wolken", 31, 0.2) - 0.3; cut(t, tw);
  papaRiese(t, 22, { ges: t > tz ? "zwinkern" : "froh", armR: t > tz ? Math.PI / 2 * ease(anteil(t, tz, tz + 0.6)) : 0.1, armRz: 0.3, kopfNeig: 0.3 }); daumen(papaR, t > tz);
  if (t < tw) { zahl("10 km", Q(14, 150, 0), "#4ef07a", 12); SUED(anteil(t, Z[31], tw), Q(34, 70, 0)); return; }
  fahrt(eio(anteil(t, tw, E[31])), kopf(papaR).add(V(-70, -14, 26)), kopf(papaR).add(V(-64, -12, 20)), kopf(papaR, -8), kopf(papaR, -6), 52); });
// 32 Zum ersten Mal muss Baron Bling nach oben schauen
sh(E[32] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007, wolken: true }); papaRiese(t, 22, { ges: "froh" }); riese(blingR, 10, P(44, -46), ry_(P(44, -46), PAPA_P), { ges: "ernst", kopfNeig: -0.5, armL: 0.2, armR: 0.2 });
  fahrt(eio(AN(t, 32)), Q(76, 8, -82), Q(72, 10, -78), kopf(blingR).lerp(kopf(papaR), 0.25), kopf(blingR).lerp(kopf(papaR), 0.45), 56); });

// ===== Kapitel 3: Zehn Kilometer Papa =====
const imHand = (o, f, k, dy = 0, rechts = true, ry = null) => { const h = hand(f, rechts); legen(o, h.add(V(0, dy * f.scale.y, 0)), ry ?? f.rotation.y); o.scale.setScalar(k); };
const papaHandy = (t, z, k = 22, pose = {}) => { papaRiese(t, k, { armR: 1.3, armL: 1.4, armLz: -0.3, kopfNeig: 0.55, ges: "froh", ...pose }); handyZ(z); const h = hand(papaR).lerp(hand(papaR, false), 0.5); legen(HANDY, h.add(V(0, 0.35 * papaR.scale.y, 0.0)), PAPA_RY, 0.5); HANDY.scale.setScalar(papaR.scale.y * 0.8); };
const papaKopfH = () => { groesse(papaR, 150); stell(papaR, HX.clone().add(V(0, -560, -430)), 0, { ges: "froh", kopfNeig: 0.25 }); };
const handySet = (t, z) => { himmel(t); legen(HANDY, HX, 0); HANDY.scale.setScalar(HS); handyZ(z); };
// 33 Papa will Opa 1.000 € überweisen · sein Daumen so groß wie ein Fußballfeld
sh(E[33] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007, wolken: true, wolkenY: 66 }); papaHandy(t, { betrag: "0 €" }); const td = W_("daumen", 33, 0.3) - 0.3; cut(t, td);
  if (t < td) { SUED(anteil(t, Z[33], td), Q(34, 86, 0)); return; } const h = HANDY.position; fahrt(eio(anteil(t, td, E[33])), h.clone().add(V(-40, 16, 22)), h.clone().add(V(-34, 14, 18)), h, h, 50); });
// 34 Dreimal getippt – dreimal den ganzen Bildschirm gedrückt
sh(E[34] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007, wolken: true, wolkenY: 66 }); const n = Math.floor(anteil(t, Z[34], E[34]) * 6); papaHandy(t, { betrag: ["0 €", "#?!", "0 €", "###", "0 €", "?!?!"][n], gedrueckt: n % 2 ? "5" : "" }, 22, { armR: 1.3 + (n % 2 ? 0.12 : 0) });
  const h = HANDY.position; fahrt(eio(AN(t, 34)), h.clone().add(V(-22, 20, 8)), h.clone().add(V(-20, 18, 6)), h, h, 46); });
// 35 Papa hebt mich durch die Wolken bis zu seinem Handy · Bildschirm so groß wie unser Schulhof
sh(E[35] + 0.1, (t, q) => { handySet(t, { betrag: "0 €" }); papaKopfH(); const u = ease(anteil(t, Z[35], E[35] - 1.2)); stell(ich, handyPunkt(0.5, 0.62).add(V(0, 40 * (1 - u), 0)), Math.PI, { ges: u < 1 ? "staunen" : "froh", armL: 2.5 * (1 - u), armR: 2.5 * (1 - u) });
  fahrt(eio(AN(t, 35)), handyPunkt(0.5, 1.15).add(V(18, 30, 24)), handyPunkt(0.5, 1.1).add(V(14, 22, 18)), handyPunkt(0.5, 0.55), handyPunkt(0.5, 0.5), 56); });
// 36 Ich renne über die Tasten: Eins. Null. Null. Null.
const TASTE = { "1": [0.22, 0.36], "0": [0.5, 0.66] };
sh(E[36] + 0.1, (t, q) => { handySet(t, {}); papaKopfH(); const ws = ["eins", "null"], t1 = W_("eins", 36, 0.3), u = anteil(t, Z[36], E[36]); const n = u < 0.3 ? 1 : u < 0.55 ? 2 : u < 0.78 ? 3 : 4;
  handyZ({ betrag: ["0 €", "1 €", "10 €", "100 €", "1.000 €"][n], gedrueckt: n === 1 ? "1" : "0" }); const p = u < 0.3 ? handyPunkt(lerp(0.4, 0.22, u / 0.3), 0.36 + 0.02) : handyPunkt(0.5 + 0.04 * Math.sin(u * 20), 0.66);
  stell(ich, p, u < 0.3 ? -Math.PI / 2 : Math.PI, { ges: "lachen", renn: u < 0.3 || (u * 10) % 2.5 < 1.2 ? 1 : 0, phase: t * 9, huepf: (u * 10) % 2.5 < 1.2 ? 0.8 : 0 });
  fahrt(eio(u), handyPunkt(0.5, 0.95).add(V(6, 22, 12)), handyPunkt(0.5, 0.9).add(V(4, 20, 10)), handyPunkt(0.38, 0.45), handyPunkt(0.45, 0.5), 56); });
// 37 Und dann hat jemand Papa auf die Schulter getippt (Bling auf Zehenspitzen)
const BLING_P = P(8, -38);
sh(E[37] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007, wolken: true, wolkenY: 66 }); papaHandy(t, { betrag: "1.000 €" }); riese(blingR, 10, BLING_P, ry_(BLING_P, PAPA_P), { ges: "grinsen", armR: 2.9, armL: 0.3, huepf: 0.15 * 10 });
  fahrt(eio(AN(t, 37)), Q(-6, 30, -110), Q(-6, 34, -104), Q(24, 70, -20), Q(26, 74, -18), 56); });
// 38 Baron Bling auf den Zehenspitzen hält einen Hut hoch – ganz aus Gold
sh(E[38] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); riese(blingR, 10, BLING_P, ry_(BLING_P, PAPA_P) - 0.6, { ges: "grinsen", armR: Math.PI, armL: 0.3, huepf: 1.5 }); imHand(HUT, blingR, 10 * 1.4, 0.25, true, 0); papaRiese(t, 22, { ges: "froh" });
  const th = W_("hut", 38, 0.2) - 0.2; cut(t, th); if (t < th) { nah(anteil(t, Z[38], th), blingR, 110, -30, 0, 46); return; } const h = HUT.position; fahrt(eio(anteil(t, th, E[38])), h.clone().add(V(-40, -8, -40)), h.clone().add(V(-34, -6, -34)), h, h.clone().add(V(0, 3, 0)), 46); });
// 39 Bling: „Für den größten Mann der Stadt. Dreihunderttausend. Ein Schnäppchen.“
sh(E[39] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); riese(blingR, 10, BLING_P, ry_(BLING_P, PAPA_P) - 0.6, { ges: "reden", armR: Math.PI, armL: 1.2 }); imHand(HUT, blingR, 14, 0.25, true, 0);
  if (t > W_("dreihunderttausend", 39, 0.4) - 0.2) zahl("300.000 €", kopf(blingR, 18), "#ffd23a", 7); nah(q, blingR, 90, -20, -8, 44); });
// 40 Papa: „Kein Problem!“ (riesiges Gesicht über den Wolken)
sh(E[40] + 0.1, (t, q) => { draussen(t, { nebel: 0.0006, wolken: true, wolkenY: 66 }); papaRiese(t, 22, { ges: "lachen", armR: 1.5, kopfNeig: 0.2 }); daumen(papaR, true); nah(q, papaR, 70, 10, -4, 44); });
// 41 Ich schreie – Papa kann mich nicht hören, sein Ohr ist 1 km weit weg
sh(E[41] + 0.1, (t, q) => { handySet(t, { betrag: "1.000 €" }); papaKopfH(); stell(ich, handyPunkt(0.5, 0.2), Math.PI, { ges: "schreien", armL: 2.8, armR: 2.8, huepf: 0.5 * Math.abs(Math.sin(t * 8)) });
  const to = W_("ohr", 41, 0.3) - 0.3; cut(t, to); if (t < to) { nah(anteil(t, Z[41], to), ich, 7, 1.5, -0.5, 44); return; }
  fahrt(eio(anteil(t, to, E[41])), handyPunkt(0.5, 0.1).add(V(30, 18, 40)), handyPunkt(0.5, 0.1).add(V(40, 30, 60)), handyPunkt(0.5, 0.0).add(V(0, 40, -150)), handyPunkt(0.5, 0.0).add(V(0, 50, -200)), 50); if (t > to + 0.4) zahl("1 km", handyPunkt(0.5, 0).add(V(0, 60, -120)), "#ffd23a", 14); });
// 42 Papa bezahlt und schrumpft: 10, 9, 8, 7 km (mit Goldhut)
sh(E[42] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007, wolken: true, wolkenY: 66 }); const ts = W_("geschrumpft", 42, 0.2), u = ease(anteil(t, ts, E[42] - 0.3)), k = lerp(22, 15, u);
  riese(papaH, k, PAPA_P, PAPA_RY, { ges: u > 0 ? "staunen" : "lachen", armL: 0.2, armR: 0.2 }); riese(blingR, 10, BLING_P, ry_(BLING_P, PAPA_P), { ges: "grinsen", armR: 0.9 });
  const km = ["10", "9", "8", "7"][Math.min(3, Math.floor(u * 4))]; if (t > ts) zahl(km + " km", kopf(papaH, 14), "#ff5a5a", 9); SUED(AN(t, 42), Q(30, 54, -8)); });
// 43 Bling wächst: 6, 7, 8 · es knackt · Riss quer durch die Sonnenbrille (Saat)
sh(E[43] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007, wolken: true, wolkenY: 66 }); const tk = W_("geknackt", 43, 0.3) - 0.15, u = ease(anteil(t, Z[43] + 0.3, tk)), k = lerp(10, 17, u); cut(t, tk);
  riese(papaH, 15, P(34, 8), PAPA_RY, { ges: "staunen" }); riese(blingR, k, P(48, -8), PAPA_RY + 0.2, { ges: "lachen", armL: 2.4 * u, armR: 2.4 * u }); riss(blingR, t > tk ? ease(anteil(t, tk, tk + 0.5)) : 0); if (t > tk) papaH.visible = false;
  if (t < tk) { zahl(["6", "7", "8"][Math.min(2, Math.floor(u * 3))] + " km", kopf(blingR, 16), "#ffd23a", 9); SUED(anteil(t, Z[43], tk), Q(34, 60, -4)); return; }
  nah(anteil(t, tk, E[43]), blingR, 40, -18, 0, 34); });
// 44 Bling: „Egal! Was kostet eine neue? Egal, ich nehm's!“
sh(E[44] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); riese(blingR, 17, P(48, -8), PAPA_RY + 0.3, { ges: "lachen", armR: 1.8 + 0.3 * Math.sin(t * 5), armL: 0.4 }); riss(blingR, 1); nah(q, blingR, 120, -30, -6, 46); });
// 45 Goldener Gürtel, goldene Badewanne – Papa sagt schon wieder „Kein Problem“
sh(E[45] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007, wolken: true, wolkenY: 66 }); const tw = W_("badewanne", 45, 0.2) - 0.2, tp = W_("papa", 45, 0.2) - 0.2; riese(papaH, 15, P(34, 8), PAPA_RY + 0.3, { ges: t > tp ? "lachen" : "froh", armR: t > tp ? 1.6 : 0.2 }); riss(blingR, 1);
  riese(blingR, 17, P(48, -8), PAPA_RY - 0.4, { ges: "grinsen", armR: 1.6, armL: t > tw ? 1.6 : 0.2 }); imHand(GUERTEL, blingR, 17 * 1.3, 0.2, true); if (t > tw) imHand(WANNE, blingR, 17 * 1.1, 0.0, false);
  fahrt(eio(AN(t, 45)), Q(-24, 30, -90), Q(-20, 36, -84), Q(40, 64, 0), Q(40, 66, 0), 60); });
// 46 Bis heute Abend gehört Papas Million Bling – und Opas Werkstatt gleich mit (Cliffhanger: Blick über die Werkstatt zu den Riesen)
sh(E[46] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007, wolken: true, wolkenY: 66 }); werkstatt(true); riese(papaH, 15, P(34, 8), PAPA_RY, { ges: "froh" }); riese(blingR, 17, P(48, -8), PAPA_RY, { ges: "grinsen", armR: 1.2 }); riss(blingR, 1); imHand(WANNE, blingR, 18, 0, true);
  SUED(AN(t, 46), Q(36, 58, 0)); });

// ===== Kapitel 4: Alles an Opa =====
// 47 Ich stehe immer noch auf Papas Handy · ich mache etwas, ohne zu fragen
sh(E[47] + 0.1, (t, q) => { handySet(t, { betrag: "1.000 €" }); papaKopfH(); S.geh(ich, handyPunkt(0.5, 0.66), handyPunkt(0.5, 0.86), t, Z[47], E[47] - 0.6, { ges: "ernst" }); nah(q, ich, 9, -2, 0.5, 46); });
// 48 Nicht tausend getippt – „Alles überweisen“ gedrückt. An Opa. (Die Entscheidung: meine Tat)
sh(E[48] + 0.1, (t, q) => { const ta = W_("alles", 48, 0.2) - 0.1; handySet(t, { betrag: t > ta ? TXT("ALLES", "ALL") : "1.000 €", alles: t > ta }); papaKopfH(); const sp = anteil(t, ta - 0.5, ta);
  stell(ich, handyPunkt(0.5, 0.915), Math.PI, { ges: "ernst", huepf: 1.4 * Math.sin(Math.PI * sp), armL: 0.3, armR: 0.3 }); fahrt(eio(AN(t, 48)), handyPunkt(0.5, 1.02).add(V(8, 6, 6)), handyPunkt(0.5, 1.0).add(V(6, 5, 5)), handyPunkt(0.5, 0.9).add(V(0, 2, 0)), handyPunkt(0.5, 0.9).add(V(0, 2, 0)), 50); });
// 49 Opa sollte nie wieder so klein sein. Nie wieder.
sh(E[49] + 0.1, (t, q) => { handySet(t, { betrag: TXT("ALLES", "ALL"), alles: true }); papaKopfH(); stell(ich, handyPunkt(0.5, 0.915), Math.PI - 0.4, { ges: "ernst", armL: 0.3, armR: 0.3 }); nah(q, ich, 4.5, 1.2, -0.3, 40); });
// 50 Papa schrumpft so schnell, dass das Handy unter meinen Füßen verschwindet
sh(E[50] + 0.1, (t, q) => { handySet(t, { betrag: "0 €" }); const u = ease(anteil(t, Z[50] + 0.5, E[50] - 0.6)); HANDY.scale.setScalar(HS * (1 - 0.985 * u)); HANDY.position.y = HX.y - 30 * u; papaR.visible = false;
  stell(ich, V(HX.x, HX.y + 0.07 * HS, HX.z + 0.415 * HS * 2 * (1 - u) * 0.5), Math.PI, { ges: u > 0.6 ? "angst" : "staunen", armL: 2.6 * u, armR: 2.6 * u }); fahrt(eio(AN(t, 50)), V(HX.x + 22, HX.y + 12, HX.z + 40), V(HX.x + 26, HX.y + 10, HX.z + 44), V(HX.x, HX.y, HX.z + 12), V(HX.x, HX.y - 10, HX.z + 10), 56); });
// 51 Ich falle sieben Kilometer durch die Wolken
sh(E[51] + 0.1, (t, q) => { himmel(t); const u = AN(t, 51), p = V(HX.x, HX.y - 10 - 150 * u, HX.z + 10); stell(ich, p, Math.PI, { ges: "schreien", armL: 2.8 + 0.3 * Math.sin(t * 9), armR: 2.8 - 0.3 * Math.sin(t * 9), neig: 0.3 }); ich.rotation.z = 0.3 * Math.sin(t * 3);
  fahrt(0, p.clone().add(V(3, -2.5, 5)), p.clone().add(V(3, -2.5, 5)), p, p, 56); zahl("7 km", p.clone().add(V(-4, 7, 0)), "#ff5a5a", 2); });
// 52 Unten in der Werkstatt wächst Opa (aus der Schachtel heraus)
sh(E[52] + 0.1, (t, q) => { drinnen(t); schachtelAuf(); const u = ease(AN(t, 52)); groesse(opa, 1 + 11 * u); stell(opa, WERK.userData.bankOben.clone().add(V(0.2, 0, -1.2)), Math.PI / 2, { ges: "staunen", armL: 0.6, armR: 0.6 }); SCHACHTEL.visible = u < 0.25;
  KAM_INNEN(AN(t, 52), 52); });
// 53 Durch die Schachtel, durch die Werkbank, durch das Dach (von draußen)
sh(E[53] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); const u = ease(AN(t, 53)), k = lerp(0.9, 15, u); werkstatt(u < 0.35); riese(opaR, k, OPA_P, OPA_RY, { ges: "angst", armL: 0.8, armR: 0.8 }); nachbarn(t, { hoch: true, n: 3 });
  fahrt(eio(u), Q(14, 3, -6), Q(22, 8, -26), Q(-17, 4, 21), Q(-17, 60, 21), 56); });
// 54 Eine riesige Hand fängt mich auf · Öl unter den Fingernägeln
const OEL = weg(box(0.9, 0.06, 0.2, std({ color: "#2a2420", roughness: 0.4 })));
sh(E[54] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008, wolken: true, wolkenY: 66, wolkenM: OPA_P }); werkstatt(false); opaRiese(t, 15, { ges: "angst", armR: Math.PI / 2, kopfNeig: 0.6 }); const h = hand(opaR), u = ease(anteil(t, Z[54], Z[54] + 1.4));
  stell(ich, h.clone().add(V(0, 0.55 * 15 + 30 * (1 - u), 0)), OPA_RY + Math.PI, { ges: u < 1 ? "schreien" : "angst", armL: 2.6 * (1 - u), armR: 2.6 * (1 - u), sitz: u >= 1 ? 1 : 0 });
  const tf = W_("öl", 54, 0.2) - 0.2; cut(t, tf); if (t < tf) { fahrt(eio(anteil(t, Z[54], tf)), h.clone().add(V(52, 6, -50)), h.clone().add(V(48, 6, -46)), h.clone().add(V(0, 10, 0)), h.clone().add(V(0, 6, 0)), 50); return; }
  legen(OEL, h.clone().add(V(-0.5 * 15 * 0, -0.25 * 15, 0.5 * 15 * 0)), OPA_RY); OEL.scale.setScalar(15); fahrt(eio(anteil(t, tf, E[54])), h.clone().add(V(14, 2, -10)), h.clone().add(V(12, 2, -9)), h, h, 48); });
// 55 Opa, 7 km groß, setzt mich ganz vorsichtig auf seinen Daumen
sh(E[55] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008, wolken: true, wolkenY: 66, wolkenM: OPA_P }); werkstatt(false); opaRiese(t, 15, { ges: "staunen", armR: 1.9, kopfNeig: 0.2 }); daumen(opaR, true); const d = opaR.userData.armR.userData.daumen; d.updateMatrixWorld(true); const dp = d.getWorldPosition(V(0, 0, 0));
  stell(ich, dp.add(V(0, 0.16 * 15, 0)), OPA_RY + Math.PI, { ges: "staunen", sitz: 1 }); if (t < Z[55] + 1.2) zahl("7 km", kopf(opaR, 14), "#4ef07a", 8); nah(q, opaR, 75, -22, -12, 46); });
// 56 Unter seinen Schuhen die zerdrückte Werkstatt: Werkbank, Schachtel, 40 Jahre Werkzeug
sh(E[56] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); werkstatt(false); opaRiese(t, 15, { ges: "traurig", kopfNeig: 0.6 }); fahrt(eio(AN(t, 56)), Q(0, 12, -6), Q(-0.5, 12.5, -4), Q(-16, 1.2, 18), Q(-18, 1.6, 22), 50); });
// 57 Opa: „Was hast du gemacht?“
sh(E[57] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008, wolken: true, wolkenY: 66, wolkenM: OPA_P }); werkstatt(false); opaRiese(t, 15, { ges: "traurig", armR: 1.6, kopfNeig: 0.3 }); stell(ich, hand(opaR).add(V(0, 0.55 * 15, 0)), OPA_RY + Math.PI, { ges: "traurig", sitz: 1 }); nah(q, opaR, 55, 8, -2, 40); });
// 58 Ich hatte Opa groß gemacht – und ihm das kaputt gemacht, was er am meisten liebt
sh(E[58] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); werkstatt(false); opaRiese(t, 15, { ges: "traurig", armR: 1.2, kopfNeig: 0.4 }); const h = hand(opaR); stell(ich, h.clone().add(V(0, 0.55 * 15, 0)), OPA_RY + Math.PI - 0.4, { ges: "weinen", sitz: 1 });
  fahrt(eio(AN(t, 58)), h.clone().add(V(14, 10, -12)), h.clone().add(V(11, 9, -10)), h.clone().add(V(0, 9, 0)), h.clone().add(V(0, 9, 0)), 40); });
// 59 Bling rückt die gesprungene Brille zurecht und lacht – es donnert in den Wolken
sh(E[59] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008, wolken: true, wolkenY: 66 }); Wt.U.uGewitter.value = t > W_("gedonnert", 59, 0.2) - 0.3 ? 0.6 : 0; riese(blingR, 17, P(48, -8), PAPA_RY, { ges: t > W_("gelacht", 59, 0.3) - 0.2 ? "lachen" : "grinsen", armR: 2.9, armL: 0.3 }); riss(blingR, 1);
  nah(q, blingR, 110, -40, -10, 46); });
// 60 Bling: „Danke! Keine Werkstatt, kein Problem. Montag acht Uhr ist das hier mein Parkplatz.“
const PSCHILD = weg((() => { const g = new THREE.Group(); const p = zyl(0.12, 0.12, 4, std({ color: "#c8ccd4", metalness: 0.6 }), 8); p.position.y = 2; g.add(p); const s = tafel(1.8, 1.8, (x, w, h) => { x.fillStyle = "#2a5ad8"; x.fillRect(0, 0, w, h); x.fillStyle = "#fff"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.6); x.fillText("P", w / 2, h * 0.45); x.font = FONT(h * 0.13); x.fillText("BLING", w / 2, h * 0.86); }, 256); s.position.set(0, 4.4, 0.14); g.add(s); return g; })());
sh(E[60] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); werkstatt(false); riese(blingR, 17, P(48, -8), PAPA_RY, { ges: "lachen", armR: 1.5, armL: 0.3 }); riss(blingR, 1); const tp = W_("parkplatz", 60, 0.2) - 0.4; cut(t, tp);
  if (t < tp) { nah(anteil(t, Z[60], tp), blingR, 100, -20, -8, 46); return; } legen(PSCHILD, P(-10.6, 17), Math.PI / 2); PSCHILD.scale.setScalar(1.2); fahrt(eio(anteil(t, tp, E[60])), Q(-3, 2.5, 10), Q(-3.5, 2.8, 12), Q(-11, 3.5, 18), Q(-11, 4, 19), 48); });
// 61 Opa hat 700.000 € – zahlen nur am Bankschalter von Bling, Tür 2 m hoch
const BANK = (() => { const g = new THREE.Group(); const f = box(0.4, 14, 14, phys("#f0c030", 0.3, 0.6)); f.position.set(0, 7, 0); g.add(f); const t = box(0.5, 5.4, 2.6, std({ color: "#3a2a10" })); t.position.set(-0.1, 2.7, 0); g.add(t);
  const s = tafel(10, 2.2, (x, w, h) => { x.fillStyle = "#1c1820"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffd23a"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.55); x.fillText("BLING BANK", w / 2, h * 0.55); }, 512); s.position.set(-0.25, 10, 0); s.rotation.y = -Math.PI / 2; g.add(s);
  g.position.copy(P(10.0, -50, 0.3)); g.visible = false; Wt.scene.add(g); return g; })();
sh(E[61] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); BANK.visible = true; const tb = W_("bankschalter", 61, 0.2) - 0.3, tt = W_("tür", 61, 0.2) - 0.3; riese(opaR, 15, P(0, -34), 2.5, { ges: "traurig", kopfNeig: 0.6, armR: 0.3 });
  if (t < tb) { zahl("700.000 €", kopf(opaR, 16), "#4ef07a", 8); fahrt(eio(anteil(t, Z[61], tb)), Q(-3, 4, -150), Q(-3, 5, -144), Q(0, 45, -34), Q(0, 48, -34), 58); cut(t, tb); return; }
  cut(t, tb); if (t > tt) zahl("2 m", P(7.6, -50, 7), "#ffd23a", 1.4); stell(NB[0], P(7.5, -47.5), -Math.PI / 2, { ges: "froh" }); fahrt(eio(anteil(t, tb, E[61])), Q(-2, 3.2, -64), Q(-2.5, 3.4, -62), Q(9, 5, -50), Q(9, 4, -50), 50); });
// 62 Und Opa? Kein Online-Banking. Nur ein altes Klapphandy.
sh(E[62] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); BANK.visible = true; riese(opaR, 15, P(0, -34), 2.5, { ges: "traurig", armR: 1.6, kopfNeig: 0.5 }); imHand(KLAPP, opaR, 15 * 0.9, 0.35, true); const h = KLAPP.position;
  fahrt(eio(AN(t, 62)), h.clone().add(V(-6, 9, -26)), h.clone().add(V(-5, 8, -23)), h, h, 44); });

// ===== Kapitel 5: Sonntag – nichts mehr zu reparieren =====
// 63 Sonntag · Opa versucht, wieder klein zu werden: wer Geld ausgibt, schrumpft (kauft ein Eis, −1 €)
sh(E[63] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); S.karte(TXT("SONNTAG", "SUNDAY")); riese(opaR, 15, P(0, -80), Math.PI - 0.3, { ges: "ernst", armR: 1.3, kopfNeig: 0.6 }); stell(NB[4], P(7.6, -96), -Math.PI / 2, { ges: "staunen", kopfNeig: -0.6, armR: 1.6 });
  if (t > W_("schrumpft", 63, 0.2) - 0.3) zahl("−1 €", kopf(opaR, 10), "#ff5a5a", 6); fahrt(eio(AN(t, 63)), Q(-4, 4, -170), Q(-4, 5, -164), Q(0, 40, -80), Q(0, 44, -80), 58); });
// 64 Jeder Laden gehört Bling · jeder Euro macht Bling größer
sh(E[64] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007, wolken: true, wolkenY: 66 }); BANK.visible = true; const u = ease(anteil(t, W_("größer", 64, 0.2) - 0.6, E[64])); riese(blingR, 17 + 1.5 * u, P(48, -8), PAPA_RY - 0.3, { ges: "lachen", armL: 2.4, armR: 2.4 }); riss(blingR, 1);
  if (t > Z[64] + 1.4) zahl("+1 €", kopf(blingR, 14), "#4ef07a", 8); fahrt(eio(AN(t, 64)), Q(-4, 3, -72), Q(-3, 8, -66), Q(10, 8, -50), Q(40, 70, -8), 56); });
// 65 Dann wollte Opa die Werkstatt wieder aufbauen. Allein.
sh(E[65] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); werkstatt(false); riese(opaR, 15, P(-17.5, 22), OPA_RY, { ges: "ernst", sitz: 0, neig: 0.3, armR: 0.6, armL: 0.6, kopfNeig: 0.6 });
  fahrt(eio(AN(t, 65)), Q(4, 10, -60), Q(3, 13, -64), Q(-14, 20, 22), Q(-14, 24, 22), 56); });
// 66 Schraubenzieher kleiner als sein Fingernagel – er fühlt ihn nicht
sh(E[66] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); werkstatt(false); riese(opaR, 15, P(-17.5, 22), OPA_RY, { ges: "staunen", neig: 0.3, armR: 1.1, kopfNeig: 0.6 }); const h = hand(opaR); legen(SCHRAUBER, h.clone().add(V(0, 0.27 * 15, 0)), 0.5, 0, Math.PI / 2); SCHRAUBER.scale.setScalar(4);
  fahrt(eio(AN(t, 66)), h.clone().add(V(20, 14, -20)), h.clone().add(V(19, 13, -19)), h.clone().add(V(0, 3.5, 0)), h.clone().add(V(0, 3.5, 0)), 42); });
// 67 Hammer: ein Schlag – die ganze Straße wackelt, bei Herrn Pleite schwappt der Kaffee über
const HAMMER = weg(O.hammer());
sh(E[67] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); werkstatt(false); const ts = W_("schlag", 67, 0.2), hb = t < ts ? ease(anteil(t, Z[67], ts)) : 0, sp = t > ts ? Math.exp(-(t - ts) * 3) : 0; const tp = W_("pleite", 67, 0.2) - 0.3; cut(t, tp);
  riese(opaR, 15, P(-17.5, 22), OPA_RY, { ges: "ernst", neig: 0.4, armR: 1.0 + 1.8 * hb, kopfNeig: 0.5 }); imHand(HAMMER, opaR, 15 * 1.0, 0, true, Math.PI); HAMMER.rotation.set(-(1.0 + 1.8 * hb), Math.PI, 0);
  if (t < tp) { AUTOS.forEach((a, i) => { a.visible = true; a.position.copy(P(3.5 * (i % 2 ? 1 : -1), -8 - i * 14, 0.05 + 1.2 * sp * Math.abs(Math.sin(t * 20 + i)))); a.rotation.y = i % 2 ? Math.PI : 0; });
    NB.slice(0, 3).forEach((f, i) => stell(f, P(7.6, -4 - i * 10), -Math.PI / 2, { ges: "angst", huepf: 0.8 * sp * Math.abs(Math.sin(t * 18 + i)), armL: 2.4, armR: 2.4 })); fahrt(eio(anteil(t, Z[67], tp)), Q(4, 6, -62), Q(3, 8, -66), Q(-12, 24, 22), Q(-12, 28, 22), 56); return; }
  herrPleite(t, { ges: "angst", kaffee: false }); const h = hand(pleite); legen(KAFFEE, h.clone().add(V(0, 0.12, 0)), 0, 0.6); Al.rauch && 0; fahrt(eio(anteil(t, tp, E[67])), Q(-3.6, 1.7, 31.6), Q(-3.8, 1.6, 32), Q(-7.6, 1.2, 34), Q(-7.6, 1.2, 34), 42); });
// 68 Opa: „Ich kann nichts mehr reparieren. Nicht mal das hier.“
sh(E[68] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); werkstatt(false); riese(opaR, 15, P(-17.5, 22), OPA_RY, { ges: "weinen", neig: 0.1, armR: 0.2, kopfNeig: 0.1 }); imHand(HAMMER, opaR, 15, 0, true, Math.PI); nah(q, opaR, 50, 8, -2, 40); });
// 69 Am Abend kommt Bling durch die Wolken – mit einem neuen Brief
sh(E[69] + 0.1, (t, q) => { S.abend(); nebel(0.0008); swolken(true, 66); const u = ease(AN(t, 69)); riese(blingR, 17, P(48, -8 - 30 * (1 - u)), PAPA_RY, { ges: "grinsen", lauf: u < 1 ? 1 : 0, phase: t * 3, armR: 1.4 }); riss(blingR, 1); imHand(BRIEF2, blingR, 17 * 0.8, 0.9, true);
  riese(opaR, 15, P(-17.5, 22), OPA_RY, { ges: "traurig" }); fahrt(eio(u), Q(-2, 4, -90), Q(-2, 6, -86), Q(40, 80, -20), Q(44, 70, -8), 58); });
// 70 „Zwei Angebote, alter Mann. Du gibst mir alles und bist wieder klein. Aber das Grundstück bleibt meins.“
sh(E[70] + 0.1, (t, q) => { S.abend(); nebel(0.0008); riese(blingR, 17, P(48, -8), PAPA_RY, { ges: "reden", armR: 1.4 }); riss(blingR, 1); imHand(BRIEF2, blingR, 17 * 0.8, 0.9, true); const b = BRIEF2.position;
  const tk = W_("klein", 70, 0.3); cut(t, tk); if (t < tk) { nah(anteil(t, Z[70], tk), blingR, 90, -24, -6, 46); return; } fahrt(eio(anteil(t, tk, E[70])), b.clone().add(V(-34, 4, 18)), b.clone().add(V(-30, 3, 16)), b, b, 46); });
// 71 „Oder du behältst dein Geld. Dann bleibst du da oben. Allein. Für immer.“
sh(E[71] + 0.1, (t, q) => { S.abend(); nebel(0.0008); riese(blingR, 17, P(48, -8), PAPA_RY - 0.3, { ges: "grinsen", armR: 2.6, armL: 0.3 }); riss(blingR, 1); nah(q, blingR, 100, 24, -8, 46); });
// 72 Opa sitzt auf dem Hügel hinter der Stadt · 7 km groß, so allein wie nie (Tiefpunkt)
const huegel = () => { legen(HUEGEL, HUEGEL_P, 0); HUEGEL.scale.set(1, 0.3, 1); return HUEGEL_P.clone().add(V(0, 150 * 0.3, 0)); };
const opaHuegel = (t, pose = {}) => { const o = huegel(); groesse(opaR, 15); stell(opaR, o, Math.PI / 2, { ges: "traurig", sitz: 1, armL: 0.9, armR: 0.9, kopfNeig: 0.4, ...pose }); opaR.position.y = o.y - 1.9 * 15; return o; };
const ichSchulter = (pose = {}) => { const p = opaR.localToWorld(V(-1.25, 4.05, -0.1)); stell(ich, p, opaR.rotation.y, { ges: "traurig", sitz: 1, ...pose }); return p; };
sh(E[72] + 0.1, (t, q) => { S.abend(); nebel(0.0007); opaHuegel(t); ichSchulter(); fahrt(eio(AN(t, 72)), Q(-40, 30, 110), Q(-50, 36, 120), Q(-250, 70, 30), Q(-250, 76, 30), 52); });
// 73 Opa: „Ich wollte nie groß sein. Ich wollte nur meine Werkstatt.“
sh(E[73] + 0.1, (t, q) => { S.abend(); nebel(0.0007); opaHuegel(t, { ges: "weinen" }); ichSchulter(); nah(q, opaR, 50, 10, -4, 40); });
// 74 Ich saß auf seiner Schulter – mir ist nichts eingefallen
sh(E[74] + 0.1, (t, q) => { S.abend(); nebel(0.0007); opaHuegel(t); const p = ichSchulter({ ges: "traurig", kopfNeig: 0.3 }); fahrt(eio(AN(t, 74)), p.clone().add(V(7, 3, 6)), p.clone().add(V(6, 2.6, 5)), p.clone().add(V(0, 2, 0)), p.clone().add(V(0, 2, 0)), 42); });
// 75 Bis ich nach oben geschaut habe – zu Bling, zu seiner Sonnenbrille
sh(E[75] + 0.1, (t, q) => { S.abend(); nebel(0.0007); opaHuegel(t); const p = ichSchulter({ ges: "staunen", kopfNeig: -0.5 }); riese(blingR, 17, BD.pos(-190, 0, 215), ry_(BD.pos(-190, 0, 215), HUEGEL_P), { ges: "grinsen" }); riss(blingR, 1);
  fahrt(eio(AN(t, 75)), p.clone().add(V(2, 2, 7)), p.clone().add(V(1.6, 1.6, 6)), p.clone().add(V(0, 3, 0)), kopf(blingR, 0.6 * 17), 50); });
// 76 Der Riss ist über Nacht größer geworden · eine Brille für 8 km kann nur einer reparieren
sh(E[76] + 0.1, (t, q) => { S.abend(); nebel(0.0007); riese(blingR, 17, BD.pos(-190, 0, 215), ry_(BD.pos(-190, 0, 215), HUEGEL_P), { ges: "grinsen" }); riss(blingR, 1 + 0.5 * ease(anteil(t, Z[76], Z[76] + 2)));
  nah(q, blingR, 40, 5, 0.6 * 17, 34); });
// 77 Jemand, der groß genug ist – und vierzig Jahre Übung hat (Opa, Idee)
sh(E[77] + 0.1, (t, q) => { S.abend(); nebel(0.0007); opaHuegel(t, { ges: t > W_("übung", 77, 0.2) - 0.3 ? "idee" : "staunen", kopfNeig: 0 }); ichSchulter({ ges: "idee", armR: 2.6 }); nah(q, opaR, 56, -14, -6, 42); });

// ===== Kapitel 6: Montag, 7:50 =====
const baggerAuf = (z, t) => { legen(BAGGER, P(-3, z, 0.05), Math.PI); BAGGER.scale.setScalar(1.6); BAGGER.userData.stellung(0.3); stell(fahrer, BAGGER.localToWorld(V(-1.1, 3.0, 1.2)), Math.PI, { ges: "ernst", sitz: 1 }); };
const OPA_F = P(14, -4), BLING_F = P(44, 6);          // Finale: Opa kniet auf der Straße, Bling kniet auf dem Platz
const opaFinale = (t, pose = {}) => { riese(opaR, 15, OPA_F, ry_(OPA_F, BLING_F), { ges: "ernst", armR: 1.6, armL: 1.4, neig: 0.3, ...pose }); };
const blingFinale = (t, pose = {}) => { riese(blingR, 17, BLING_F, ry_(BLING_F, OPA_F), { ges: "staunen", sitz: 0, neig: 0.15, kopfNeig: 0.2, armL: 0.5, armR: 0.5, ...pose }); };
// 78 Montag 7:50 – der Bagger rollt durch unsere Straße (Meme: einer prellt stur den Ball)
sh(E[78] + 0.1, (t, q) => { draussen(t); werkstatt(false); S.karte(TXT("MONTAG 7:50", "MONDAY 7:50"), "", "rot"); const u = AN(t, 78); baggerAuf(-20 + 18 * u, t); M.trainiert(t, NB[3], P(7.6, 8), -Math.PI / 2, { wort: "HUSS!", gr: 0.8 });
  fahrt(eio(u), Q(6, 3, 30), Q(5.5, 3.4, 28), Q(-3, 3, 0), Q(-3, 3, 2), 52); });
// 79 Bling läuft gegen eine Wolke – mit dem Riss sieht er nichts mehr
sh(E[79] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007, wolken: true, wolkenY: 66, wolkenM: BLING_F }); const u = AN(t, 79); riese(blingR, 17, BLING_F.clone().add(V(0, 0, -20 + 20 * u)), Math.PI * 0.9, { ges: u > 0.6 ? "angst" : "staunen", lauf: u < 0.6 ? 1 : 0, phase: t * 3, armL: 1.6, armR: 1.6, neig: u > 0.6 ? -0.2 : 0 }); riss(blingR, 1.5);
  fahrt(eio(u), Q(0, 20, -80), Q(0, 26, -74), kopf(blingR, -20), kopf(blingR, -10), 56); });
// 80 Opa: „Herr Baron! Ich kann das reparieren.“
sh(E[80] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); werkstatt(false); opaFinale(t, { ges: "reden", armR: 2.2, armL: 0.4 }); blingFinale(t); riss(blingR, 1.5); fahrt(AN(t, 80), Q(-3, 20, -60), Q(-3, 24, -56), kopf(opaR), kopf(opaR), 46); });
// 81 Laterne als Schraubenzieher, Kran als Pinzette
sh(E[81] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); opaFinale(t, { ges: "ernst", armR: 1.9 + 0.1 * Math.sin(t * 6), armL: 1.9 }); blingFinale(t); riss(blingR, 1.5); imHand(LATERNE, opaR, 1.6, 0.2, true, opaR.rotation.y); LATERNE.rotation.x = -1.3; imHand(KRAN, opaR, 0.9, 0.1, false, opaR.rotation.y); KRAN.rotation.x = -1.4;
  const m = kopf(blingR).lerp(hand(opaR), 0.5); fahrt(eio(AN(t, 81)), Q(-3, 30, -80), Q(-3, 34, -74), m, m, 50); });
// 82 Ich renne zu Kalle, bis an die Theke
sh(E[82] + 0.1, (t, q) => { kiosk(t); kalleSteht(t, { ges: "staunen" }); S.geh(ich, KP(12, 0, 4), ICH_KIOSK(), t, Z[82], E[82], { ges: "ernst" }, true); fahrt(eio(AN(t, 82)), KP(8, 3, 12), KP(4, 3, 8), KP(0, 2.5, -2), KP(-5, 2.5, -8), 50); });
// 83 „Ich brauche einen Rechnungsblock!“
sh(E[83] + 0.1, (t, q) => { kiosk(t); kalleSteht(t, { ges: "staunen" }); stell(ich, ICH_KIOSK(), ICH_RY, { ges: "schreien", armR: 1.6, armL: 1.6 }); nah(q, ich, 4.5, -1.4, -0.3, 44); });
// 84 Kalle: „Hab ich da!“
sh(E[84] + 0.1, (t, q) => { kiosk(t); kalleSteht(t, { ges: "lachen", armR: 2.3 }); legen(BLOCK, hand(kalle).add(V(0, 0.2, 0)), 0.1); stell(ich, ICH_KIOSK(), ICH_RY, { ges: "froh" }); nah(q, kalle, 6, 1.4, -0.3, 42); });
// 85 7:54 – ich schreibe so schnell wie noch nie
sh(E[85] + 0.1, (t, q) => { kiosk(t); kalleSteht(t, { ges: "staunen" }); S.karte(TXT("7:54", "7:54"), "", "rot"); stell(ich, ICH_KIOSK(), ICH_RY, { ges: "ernst", armR: 1.0 + 0.15 * Math.sin(t * 24), armL: 1.0, kopfNeig: 0.5 }); karteVor(ich, 0.8); RUBBEL.visible = false;
  const k = kopf(ich), p = k.clone().add(V(Math.sin(ICH_RY) * 0.9, -1.2, Math.cos(ICH_RY) * 0.9)); legen(RECHNUNG, p, ICH_RY + Math.PI, -1.2); RECHNUNG.scale.setScalar(0.6); fahrt(eio(AN(t, 85)), KP(-1.6, 4.4, -5.0), KP(-2.0, 4.3, -5.4), p, p, 40); });
// 86 Ich klettere Opas Arm hoch, über den Ellbogen, bis zu seiner Hand
sh(E[86] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); opaFinale(t, { armR: 0.9, armL: 1.9 }); blingFinale(t); riss(blingR, 1.5); const u = ease(AN(t, 86)); const arm = opaR.userData.armR; arm.updateMatrixWorld(true);
  const p = arm.localToWorld(V(0, lerp(0.2, -1.8, u), 0.55)); stell(ich, p, opaR.rotation.y + Math.PI / 2, { ges: "ernst", renn: 1, phase: t * 8 }); legen(RECHNUNG, hand(ich).add(V(0, 0.3, 0)), ich.rotation.y, -0.3); RECHNUNG.scale.setScalar(0.5);
  fahrt(eio(u), p.clone().add(V(14, 8, 10)), p.clone().add(V(12, 7, 9)), p, p, 46); });
// 87 Opa setzt das letzte Stück Glas ein. Klick.
sh(E[87] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); opaFinale(t, { armR: 2.0, armL: 1.9 }); blingFinale(t); const tk = W_("klick", 87, 0.2); riss(blingR, t > tk ? 0 : 1.5); nah(q, blingR, 42, -4, 0, 34); if (t > tk) zahl(TXT("KLICK", "CLICK"), kopf(blingR, 8 * 1.7), "#ffd23a", 5); });
// 88 Bling schaut durch seine Brille – zum ersten Mal seit Tagen sieht er alles
sh(E[88] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); opaFinale(t, { ges: "froh" }); blingFinale(t, { ges: "lachen" }); nah(q, blingR, 80, 20, -4, 44); });
// 89 Ich halte ihm die Rechnung hin und tippe auf die Unterschrift
const ichAufHand = (pose = {}) => { const h = hand(opaR); stell(ich, h.clone().add(V(0, 0.55 * 15, 0)), opaR.rotation.y, { ges: "ernst", armR: 1.5, armL: 1.5, ...pose }); legen(RECHNUNG, hand(ich).lerp(hand(ich, false), 0.5).add(V(0, 0.8, 0)), ich.rotation.y, 0); RECHNUNG.scale.setScalar(1.2); return h; };
sh(E[89] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); opaFinale(t, { armR: 1.6, ges: "froh" }); blingFinale(t, { ges: "staunen", kopfNeig: 0.4 }); const h = ichAufHand(); fahrt(eio(AN(t, 89)), h.clone().add(V(-10, 14, 10)), h.clone().add(V(-9, 13, 9)), h.clone().add(V(0, 9, 0)), h.clone().add(V(0, 9, 0)), 46); });
// 90 Bling: „Was kostet das? Egal, ich nehm's!“
sh(E[90] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); opaFinale(t, { armR: 1.6 }); blingFinale(t, { ges: "lachen", armR: 1.6 }); ichAufHand(); nah(q, blingR, 90, -20, -6, 44); });
// 91 Er unterschreibt, ohne zu lesen – so wie immer
sh(E[91] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); opaFinale(t, { armR: 1.6 }); blingFinale(t, { ges: "grinsen", armR: 1.9 }); ichAufHand(); const r = RECHNUNG; const u = anteil(t, Z[91] + 0.3, Z[91] + 1.6); if (u > 0) { legen(UNTERSCHRIFT, r.localToWorld(V(-0.2, -0.75, 0.01)), r.rotation.y); UNTERSCHRIFT.scale.set(1.2 * u, 1.2, 1); }
  fahrt(eio(AN(t, 91)), r.position.clone().add(V(Math.sin(r.rotation.y) * 4, 0.4, Math.cos(r.rotation.y) * 4)), r.position.clone().add(V(Math.sin(r.rotation.y) * 3.4, 0.3, Math.cos(r.rotation.y) * 3.4)), r.position, r.position, 44); });
// 92 Auf der Rechnung: Reparatur einer Riesen-Sonnenbrille. Alles, was Sie haben. Plus 1 €. Plus die Werkstatt.
sh(E[92] + 0.1, (t, q) => { draussen(t, { nebel: 0.0007 }); opaFinale(t, { armR: 1.6 }); blingFinale(t, { ges: "grinsen" }); ichAufHand(); const r = RECHNUNG; legen(UNTERSCHRIFT, r.localToWorld(V(-0.2, -0.75, 0.01)), r.rotation.y); UNTERSCHRIFT.scale.set(1.2, 1.2, 1);
  const n = V(Math.sin(r.rotation.y), 0, Math.cos(r.rotation.y)), y0 = lerp(0.5, -0.5, ease(AN(t, 92))); fahrt(0, r.localToWorld(V(0, y0, 2.0)), r.localToWorld(V(0, y0, 2.0)), r.localToWorld(V(0, y0, 0)), r.localToWorld(V(0, y0, 0)), 44); });
// 93 7:59 – Bling schrumpft: 8 km, 1, 100 m, 2 m
sh(E[93] + 0.1, (t, q) => { draussen(t, { nebel: 0.0008 }); S.karte(TXT("7:59", "7:59"), "", "rot"); const u = ease(anteil(t, W_("geschrumpft", 93, 0.2), E[93] - 0.2)), k = Math.exp(lerp(Math.log(17), 0, u)); blingFinale(t, { ges: "angst", neig: 0.5 * (1 - u), armL: 2.4, armR: 2.4 }); groesse(blingR, k); blingR.updateMatrixWorld(true);
  opaFinale(t, { ges: "froh", armR: 0.4 }); const km = ["8 km", "1 km", "100 m", "2 m"][Math.min(3, Math.floor(u * 4))]; zahl(km, kopf(blingR, 1.5 * k), "#ff5a5a", Math.max(1.4, k * 0.5)); fahrt(eio(AN(t, 93)), Q(0, 30, -60), Q(4, 14, -40), kopf(blingR).lerp(BLING_F, 0.4), BLING_F.clone().add(V(0, 2, 0)), 56); });
// 94 Null Euro. Und dann der eine Euro zu viel.
sh(E[94] + 0.1, (t, q) => { draussen(t); stell(bling, BLING_F, ry_(BLING_F, OPA_F), { ges: "staunen", armL: 0.3, armR: 0.3 }); riese(opaR, 15, OPA_F, ry_(OPA_F, BLING_F), { ges: "froh", neig: 0.2 }); const te = W_("euro", 94, 0.2) + 0.6;
  zahl(t < te ? "0 €" : "−1 €", kopf(bling, 1.3), t < te ? "#ffffff" : "#ff5a5a", 1.6); nah(q, bling, 7, 1.2, -0.3, 44); });
// 95 Und wer Schulden hat, sinkt in den Boden (Ernte)
sh(E[95] + 0.1, (t, q) => { draussen(t); const u = ease(AN(t, 95)); imBoden(bling, BLING_F, 2.4 * u, ry_(BLING_F, OPA_F), { ges: "angst", armL: 2.5, armR: 2.5 }); legen(LOCH_B, BLING_F.clone().add(V(0, 0.02, 0)), 0); fahrt(eio(u), BLING_F.clone().add(V(-6, 3, -5)), BLING_F.clone().add(V(-5, 2.4, -4)), BLING_F.clone().add(V(0, 3, 0)), BLING_F.clone().add(V(0, 1.6, 0)), 46); });
// 96 Bling versinkt vor Opas Werkstatt im Gehweg – bis zum Hals, nur die goldene Tolle schaut raus
sh(E[96] + 0.1, (t, q) => { draussen(t); werkstatt(false); imBoden(bling, BLING_LOCH, 4.75, Math.PI / 2, { ges: "traurig" }); legen(LOCH_B, BLING_LOCH.clone().add(V(0, 0.02, 0)), 0); herrPleite(t, { ges: "staunen" });
  fahrt(eio(AN(t, 96)), Q(-2.6, 2.2, 20.6), Q(-3.2, 1.6, 22), Q(-7.6, 0.6, 24.5), Q(-7.6, 0.7, 24.5), 44); });
// 97 8:00 – der Bagger hält · der Fahrer sucht seinen Chef und findet ihn nicht
sh(E[97] + 0.1, (t, q) => { draussen(t); werkstatt(false); S.karte("8:00", "8:00", "rot"); baggerAuf(14, t); fahrer.rotation.y = Math.PI + 0.8 * Math.sin(t * 1.5); fahrer.userData.kopfG.rotation.y = 0.5 * Math.sin(t * 2); imBoden(bling, BLING_LOCH, 4.75, Math.PI / 2, { ges: "traurig" }); legen(LOCH_B, BLING_LOCH.clone().add(V(0, 0.02, 0)), 0);
  const tf = W_("fahrer", 97, 0.2) - 0.3; cut(t, tf); if (t < tf) { fahrt(eio(anteil(t, Z[97], tf)), Q(8, 4, 38), Q(7, 4.2, 34), Q(-3, 3, 16), Q(-3, 3, 14), 50); return; } fahrt(eio(anteil(t, tf, E[97])), Q(6, 6, -4), Q(5.6, 6.2, -3), Q(-3, 4, 14), Q(-3, 4, 14), 48); });

// ===== Kapitel 7: Der eine Euro =====
// 98 Opa 15 km · Klapphandy auf · „Alle Kontakte“: die ganze Straße – jeder, dem er je umsonst etwas repariert hat
sh(E[98] + 0.1, (t, q) => { draussen(t, { nebel: 0.0006, wolken: true, wolkenY: 66 }); werkstatt(false); const tk = W_("klapphandy", 98, 0.2) - 0.3, ts = W_("straße", 98, 0.2) - 0.3; riese(opaR, 22, PAPA_P, PAPA_RY, { ges: "froh", armR: t > tk ? 1.5 : 0.2, kopfNeig: 0.4 }); if (t > tk) imHand(KLAPP, opaR, 22 * 0.9, 0.35, true);
  cut(t, ts); if (t < ts) { if (t < tk) zahl("15 km", kopf(opaR, 16), "#4ef07a", 10); SUED(anteil(t, Z[98], ts), Q(34, 80, 0)); return; }
  nachbarn(t, { hoch: true }); stell(NB[1], P(7.4, 20), -Math.PI / 2 + 0.6, { ges: "froh", armL: 1.3, armR: 1.3 }); stell(papa, P(7.8, -6), -Math.PI / 2, { ges: "staunen" }); stell(mama, P(7.2, -8.5), -Math.PI / 2, { ges: "froh" });
  fahrt(eio(anteil(t, ts, E[98])), Q(-4, 3.2, -40), Q(-4.5, 3.4, -34), Q(4, 3, 20), Q(4, 3, 24), 52); });
// 99 Ich drücke auf Senden · Opa verschenkt alles bis auf 2 € · die Straße wächst · Herr Pleite hüpft raus · Opa schrumpft, lachend
sh(E[99] + 0.1, (t, q) => { draussen(t, { nebel: 0.0006 }); werkstatt(false); const ts = W_("senden", 99, 0.2) - 0.2, tp = W_("pleite", 99, 0.2) - 0.3, to = W_("geschrumpft", 99, 0.2) - 0.6; cut(t, tp); cut(t, to);
  if (t < tp) { riese(opaR, 22, PAPA_P, PAPA_RY, { ges: "lachen", armR: 1.5 }); imHand(KLAPP, opaR, 22 * 0.9, 0.35, true); const k = KLAPP.position; const p = k.clone().add(V(0, 0.6 * 22, 0)); stell(ich, p, PAPA_RY + Math.PI, { ges: "froh", huepf: t > ts ? 0.6 * Math.abs(Math.sin(t * 6)) : 0 });
    const g = 1 + 0.1 * ease(anteil(t, ts + 1, tp)); nachbarn(t, { hoch: true }); NB.forEach(f => groesse(f, g)); fahrt(eio(anteil(t, Z[99], tp)), k.clone().add(V(-46, 18, 34)), k.clone().add(V(-42, 16, 30)), k, k, 48); if (t > ts) zahl("2 €", kopf(opaR, 10), "#4ef07a", 7); return; }
  if (t < to) { const u = anteil(t, tp, to); stell(pleite, PLEITE_P.clone().add(V(0, -2.2 + 2.2 * Math.min(1, u * 2) + 2.5 * Math.sin(Math.PI * Math.min(1, u * 1.4)), 0)), Math.PI / 2, { ges: "lachen", armL: 2.6, armR: 2.6 }); legen(LOCH_P, PLEITE_P.clone().add(V(0, 0.02, 0)), 0);
    fahrt(eio(u), Q(-2.4, 2.2, 30), Q(-2.8, 2.4, 30.6), Q(-7.6, 2.4, 34), Q(-7.6, 2.8, 34), 46); return; }
  const u = ease(anteil(t, to, E[99] - 0.2)), k = Math.exp(lerp(Math.log(22), Math.log(0.05), u)); riese(opaR, k, P(8, 0), -Math.PI / 2, { ges: "lachen", armL: 2.4, armR: 2.4 }); stell(ich, P(4.5, -3), Math.PI / 2 - 0.5, { ges: "lachen", kopfNeig: -0.4 * (1 - u) });
  fahrt(eio(anteil(t, to, E[99])), Q(-10, 8 + 30 * (1 - u), -20), Q(0, 2 + 4 * (1 - u), -8), P(8, 0, 1 + 60 * (1 - u)), P(7, 0, 0.6 + 1 * (1 - u)), 50); });
// 100 Die Nachbarn bauen die Werkstatt an einem Tag wieder auf · Papa hat keine Million mehr · mir fehlt bis heute der eine Zentimeter
sh(E[100] + 0.1, (t, q) => { draussen(t); werkstatt(true); const tp = W_("papa", 100, 0.2) - 0.3, tz = W_("mir", 100, 0.2) - 0.3; cut(t, tp); cut(t, tz);
  if (t < tp) { NB.forEach((f, i) => stell(f, P(-9.5 + (i % 2) * 2.2, 15 + i * 2.2), Math.PI / 2 + (i % 2 ? 0.4 : -0.4), { ges: "lachen", armR: 1.6 + 0.6 * Math.abs(Math.sin(t * 6 + i)), armL: 0.6 })); legen(HAMMER, hand(NB[0]).add(V(0, 0.3, 0)), 0); HAMMER.scale.setScalar(1);
    fahrt(eio(anteil(t, Z[100], tp)), Q(6, 6, 6), Q(5, 5, 10), Q(-14, 3, 21), Q(-14, 3, 22), 52); return; }
  stell(papa, P(-7.6, 18), Math.PI / 2 + 0.2, { ges: "froh", armR: 0.3 }); stell(ich, P(-7.4, 21), Math.PI / 2 - 0.2, { ges: "froh" }); if (t < tz) zahl("181 €", kopf(papa, 1.3), "#4ef07a", 1.2); else zahl("151 €", kopf(ich, 1.2), "#ffd23a", 1.2);
  fahrt(eio(anteil(t, tp, E[100])), Q(2, 4, 19.5), Q(1, 3.8, 20), Q(-7.5, 3.6, 19.5), Q(-7.5, 3.4, 20.5), 46); });
// 101 Opa wohnt wieder in der Schachtel · 2 cm, freiwillig · Bling bis zum Hals im Gehweg vor seiner Tür · Opa bringt ihm jeden Morgen Kaffee · „Den Euro nicht.“ (Schlussbild bis zum Ende)
sh(DAUER + 1, (t, q) => { draussen(t); werkstatt(true); const tb = W_("baron", 101, 0.2) - 0.3, tk = W_("kaffee", 101, 0.2) - 0.6; cut(t, tb);
  if (t < tb) { drinnen(t); schachtelAuf(); opaAufBank(0.2, -0.6, Math.PI / 2, { ges: "lachen", armR: 0.6 }); zahl("2 cm", kopf(opa, 0.45), "#4ef07a", 0.9); const o = WERK.userData.bankOben; fahrt(eio(anteil(t, Z[101], tb)), o.clone().add(V(-2.4, 0.9, 0.8)), o.clone().add(V(-1.8, 0.7, 0.6)), o.clone().add(V(0.1, 0.15, -0.8)), o.clone().add(V(0.1, 0.15, -0.8)), 44); return; }
  imBoden(bling, BLING_LOCH, 4.75, Math.PI / 2, { ges: t > tk + 2 ? "froh" : "traurig" }); legen(LOCH_B, BLING_LOCH.clone().add(V(0, 0.02, 0)), 0);
  const u = anteil(t, tb, tk + 1.5), p = P(lerp(-11.6, -8.0, u), lerp(25.8, 24.9, u)); stell(opa, p, ry_(P(-11.6, 25.8), BLING_LOCH), { ges: "froh", lauf: u < 1 ? 1 : 0, phase: t * 7, armR: 1.4, armL: 1.4 });
  const km = KAFFEE; legen(km, hand(opa).lerp(hand(opa, false), 0.5).add(V(0, 0.02, 0)), 0); km.scale.setScalar(0.12);
  fahrt(eio(anteil(t, tb, E[101] + 1)), Q(-5.4, 1.2, 26.6), Q(-5.8, 0.9, 26.0), Q(-8.4, 0.5, 25.0), Q(-8.0, 0.55, 24.9), 44); });
// Nur für das Thumbnail (nach dem Videoende): links ich weinend mit Opa auf der Hand, rechts Papa riesig, zwinkernd, Daumen hoch
sh(DAUER + 6, (t, q) => { drinnen(t); schachtelAuf(); ichThumb(); const m = hand(ich).lerp(kopf(ich), 0.5); fahrt(0, m.clone().add(V(-5.0, 0.1, -0.5)), m.clone().add(V(-5.0, 0.1, -0.5)), m, m, 44); });
sh(DAUER + 11, (t, q) => { draussen(t, { nebel: 0.0006 }); papaRiese(t, 22, { ges: "zwinkern", armR: Math.PI / 2, armRz: 0.35, kopfNeig: 0.5, kopfDreh: -0.3 }); daumen(papaR, true); fahrt(0, Q(-4, 2, -70), Q(-4, 2, -70), Q(36, 82, -2), Q(36, 82, -2), 60); });

// ---------- Ende ----------
const TEILE = [SCHACHTEL, SCHRAUBER, BRIEF, BRIEF2, RECHNUNG, UNTERSCHRIFT, RUBBEL, FLAKES, KAFFEE, BLOCK, KLAPP, KEHR, BAGGER, LATERNE, KRAN, HUT, WANNE, GUERTEL, HANDY, HUEGEL, LOCH_P, LOCH_B, ZWERG, HALT, LAT2, TAUBEN, OEL, PSCHILD, HAMMER, BANK, ...AUTOS];
B.start({ eigeneAutos: true, nach: S.nach, grund: (t) => { S.grund(t); M.aus(); K.aus(); BD.brunnen.visible = false; Wt.boden.visible = true; Wt.himmel.visible = true; nebel(NEBEL0);
  ALLEF.forEach(f => { f.visible = false; f.scale.setScalar(f.userData.skala); }); TEILE.forEach(o => { o.visible = false; if (o !== ZWERG) o.scale.setScalar(1); }); werkstatt(true); wolken(false); swolken(false);
  SCHACHTEL.userData.schublade.position.x = 0.3; RISSE.forEach(f => riss(f, 0)); [papaR, papaH, opaR, opa, papa, ich].forEach(f => daumen(f, false)); } });
