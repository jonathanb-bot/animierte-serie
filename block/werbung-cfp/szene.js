// Probe-Video „Crash for Parts“ (Roblox) – Jonathan 14./15.12. (AUFTRAG.md): 6 Szenen, Ich-Erzähler (Junge, rote Kappe, blaues Shirt),
// sonniger Comic-Look, schnelle Schnitte, kein Text im Bild außer Rangliste/Weitenanzeige (Teil der Szene) und der Schluss-Einblendung.
// Eigene Kulisse „Crash-Stadt“ bei Welt (9000, 0, 9000): Landebahn entlang +x, Startrampe am Stadtrand (Absprung bei x 0, Höhe 18),
// Schlange bunter Autos davor, Häuser + Garagen links/rechts der Landebahn, Berge und Raumschiffe auf der Jesko-Flugbahn, Landung bei x ≈ 1100.
// Realismus (#46): Autos landen auf dem Boden, Teile liegen flach, niemand steht in Autos/Garagen, Kamera nie in Wänden.
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
const THREE = B.THREE;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = (x) => { x = kl(x); return x * x * (3 - 2 * x); };
// Crash-Stadt weit weg von allen anderen Kulissen (sonst stehen Weltall-Kugel/Aula am Horizont)
const OX = 9000, OZ = 9000; const C = (x, y, z) => V(OX + x, y, OZ + z);
const mat = (c, r = 0.8) => new THREE.MeshStandardMaterial({ color: c, roughness: r });
const FONT = (px) => `900 ${px}px 'Inter Display', Inter, sans-serif`;
const S = { struktur: true };

// ---------------- Kulisse ----------------
const W = new THREE.Group(); Wt.scene.add(W);
const flach = (w, d, farbe, x, z, y = 0.02) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d).rotateX(-Math.PI / 2), mat(farbe, 0.95)); m.position.copy(C(x, y, z)); W.add(m); return m; };
const WIESE = new THREE.Mesh(new THREE.CircleGeometry(2950, 64).rotateX(-Math.PI / 2), mat("#7ac85a", 0.95)); W.add(WIESE);
// Wiese bis zum Horizont, folgt der Kamera (einfarbig → kein Schwimmen)
flach(300, 56, "#c8a878", 140, 0, 0.04);                              // Landebahn (Erde)
flach(260, 12, "#4a4c52", -170, 0, 0.05);                             // Zufahrt zur Rampe
for (let i = 0; i < 26; i++) flach(4, 0.35, "#f4f4f4", -295 + i * 10, 0, 0.06);
flach(70, 70, "#c8a878", 1110, 0, 0.04);                              // Landefläche des Jesko
const RAMPE = O.schanze({ laenge: 46, hoehe: 18, breite: 9 }); RAMPE.position.copy(C(-46, 0, 0)); RAMPE.rotation.y = Math.PI / 2; W.add(RAMPE);
const bahn = (u) => { const b = RAMPE.userData.bahn(u); RAMPE.updateMatrixWorld(true); return { p: RAMPE.localToWorld(b.p.clone()), w: b.w }; };
const TOP = bahn(1).p;
// Häuser und Garagen links/rechts der Landebahn (Raster, nichts überlappt)
const WAND = ["#f4e8b8", "#cfe4f4", "#f4d0d8", "#d8f0d0", "#f8dcb8", "#e8d8f4", "#fff4e0"], DACH = ["#3a4a6a", "#c84a3a", "#3a5a4a", "#7a3a2a", "#2a6ae8"];
let k = 0; const rnd = (() => { let s = 9; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
for (const sz of [-1, 1]) for (let x = -20; x <= 280; x += 26) for (const reihe of [0, 1]) {
  const z = sz * (52 + reihe * 30); if (sz > 0 && reihe === 0 && (x === 32 || x === 84)) continue;   // Platz für die beiden Garagen
  if (rnd() < 0.3) { const ga = O.garage({ breite: 10, tiefe: 11, hoehe: 6, wand: WAND[k % 7], dach: DACH[k % 5], saat: k }); ga.position.copy(C(x, 0, z)); ga.rotation.y = sz > 0 ? Math.PI : 0; ga.userData.tor(rnd() < 0.5 ? 0 : 1); W.add(ga); }
  else { const h = O.haus({ wand: WAND[k % 7], dach: DACH[(k * 3) % 5], tuer: "#c83a3a", breite: 11 + rnd() * 3, tiefe: 9, stock: rnd() < 0.6 ? 2 : 1, saat: k + 5 }); h.position.copy(C(x, 0.04, z)); h.rotation.y = sz > 0 ? Math.PI : 0; W.add(h); }
  if (rnd() < 0.55) { const b = O.baum({ art: rnd() < 0.7 ? "rund" : "kegel", groesse: 0.7, saat: k * 3 }); b.position.copy(C(x + 13, 0.04, z - sz * 10)); W.add(b); }
  k++; }
// zwei besondere Garagen: A (eng, meine Werkstatt) und B (groß, Jesko)
const GA = O.garage({ breite: 13, tiefe: 12, hoehe: 6.5, wand: "#f4d8a8", dach: "#c84a3a", saat: 21 }); GA.position.copy(C(32, 0, 52)); GA.rotation.y = Math.PI; W.add(GA); GA.userData.tor(1);
const GB = O.garage({ breite: 17, tiefe: 16, hoehe: 8.5, wand: "#e4e8ee", dach: "#2a2c34", tor: "#9aa0aa", saat: 22 }); GB.position.copy(C(84, 0, 56)); GB.rotation.y = Math.PI; W.add(GB);
const LA = (x, y, z) => { GA.updateMatrixWorld(true); return GA.localToWorld(V(x, y, z)); }, LB = (x, y, z) => { GB.updateMatrixWorld(true); return GB.localToWorld(V(x, y, z)); };
const ryA = (lokal) => Math.PI + lokal;   // Blickrichtung lokal → Welt (Garagen um π gedreht)
// Berge (neben der Flugbahn, Bahn bei z 0 weit darüber) und Raumschiffe
for (const [x, z, h] of [[480, -110, 170], [560, 95, 210], [650, -150, 230], [720, 120, 190], [800, -80, 160], [380, 160, 140], [900, 140, 150], [620, -320, 260], [700, 330, 240]]) { const b = O.berg({ hoehe: h, saat: x }); b.position.copy(C(x, 0, z)); W.add(b); }
const SCHIFFE = [[0.36, -22, 6], [0.5, 26, -4], [0.63, -18, 10]].map(([u, dz, dy], i) => { const s = O.raumschiff({ farbe: ["#c8d0dc", "#f4c84a", "#b8e0c8"][i] }); W.add(s); return { s, u, dz, dy }; });
// Anzeige-Tafel an der Jesko-Landung (Weitenanzeige → Rangliste)
const TAFEL = Al.leinwand(16, 12, { leuchtet: true, hell: 0.95, px: 1024 }); TAFEL.position.copy(C(1100, 15, -48)); TAFEL.rotation.y = 0.35; W.add(TAFEL);
const tafelBein = new THREE.Mesh(new THREE.BoxGeometry(1, 9, 1), mat("#5a5e66", 0.5)); tafelBein.position.copy(C(1100, 4.5, -48.3)); W.add(tafelBein);
const NAMEN = [["TurboTim", 912], ["CrashQueen", 845], ["Blocky_Ben", 790], ["MaxSpeed", 702], ["NoobNinja", 655], ["RedCap", 12]];
const rangliste = (leinwand, ichOben, titel = true) => leinwand.userData.zeichne((x, w, h) => {
  x.fillStyle = "#1a2240"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffd23a"; x.font = FONT(Math.round(h * 0.09)); x.textAlign = "center"; x.textBaseline = "middle";
  if (titel) x.fillText(EN_ ? "LEADERBOARD" : "RANGLISTE", w / 2, h * 0.09);
  const L = ichOben ? [["RedCap", 1104], ...NAMEN.slice(0, 5)] : NAMEN; const zahl = (n) => n.toLocaleString(EN_ ? "en-US" : "de-DE") + " m";
  L.forEach(([n, m], i) => { const y = h * (0.22 + i * 0.13), ich = n === "RedCap"; x.fillStyle = ich ? (ichOben ? "#3ac85a" : "#c83a3a") : (i % 2 ? "#26305a" : "#2e3a6a"); x.fillRect(w * 0.05, y - h * 0.055, w * 0.9, h * 0.11);
    x.fillStyle = "#ffffff"; x.font = FONT(Math.round(h * 0.07)); x.textAlign = "left"; x.fillText(`#${ich && !ichOben ? 99 : i + 1}  ${n}`, w * 0.09, y + 2); x.textAlign = "right"; x.fillText(zahl(m), w * 0.91, y + 2); });
}, "rl" + (ichOben ? 1 : 0) + B.SPRACHE);
const weite = (leinwand, n) => leinwand.userData.zeichne((x, w, h) => { x.fillStyle = "#1a2240"; x.fillRect(0, 0, w, h); x.fillStyle = "#9ab0ff"; x.font = FONT(Math.round(h * 0.1)); x.textAlign = "center"; x.textBaseline = "middle";
  x.fillText(EN_ ? "DISTANCE" : "WEITE", w / 2, h * 0.2); x.fillStyle = "#ffd23a"; x.font = FONT(Math.round(h * 0.3)); x.fillText(Math.round(n).toLocaleString(EN_ ? "en-US" : "de-DE") + " m", w / 2, h * 0.58); }, "weite" + Math.round(n) + B.SPRACHE);
// Rangliste an der Rückwand der engen Garage A
const RL_A = Al.leinwand(4.2, 3.2, { px: 768 }); W.add(RL_A);

// ---------------- Autos ----------------
const SCHLANGE = [["impala", "#e85a8a"], ["smart", "#2ab0e8"], ["charger", "#2a6ae8"], ["klein", "#f2c21a"], ["impala", "#8a5ae8"], ["smart", "#e83a3a"], ["charger", "#3ab86a"], ["klein", "#f4f4f4"]].map(([typ, farbe], i) => { const a = O.crashauto({ typ, farbe, saat: i + 30 }); a.position.copy(C(-62 - i * 12, 0.05, 0)); a.rotation.y = Math.PI / 2; W.add(a); return a; });
const MONTAGE = [{ typ: "smart", farbe: "#f2c21a", t0: 8.0, weit: 62, dz: -6, H: 22 }, { typ: "impala", farbe: "#2aa89a", t0: 10.9, weit: 96, dz: 5, H: 30 }, { typ: "charger", farbe: "#e8641a", t0: 13.8, weit: 132, dz: -4, H: 36 }]
  .map((m, i) => ({ ...m, auto: (() => { const a = O.crashauto({ typ: m.typ, farbe: m.farbe, saat: 40 + i }); W.add(a); return a; })(), coins: (() => { const c = O.muenzregen({ n: 50, saat: 60 + i }); W.add(c); return c; })() }));
const KLEIN = O.crashauto({ typ: "klein", saat: 50 }); W.add(KLEIN);
const JESKO = O.crashauto({ typ: "jesko", saat: 51 }); W.add(JESKO); const J_COINS = O.muenzregen({ n: 70, saat: 70 }); W.add(J_COINS);
const J_LAND = C(1100, 0.05, 0), J_T0 = 36.2, J_HOCH = 37.9, J_LANDUNG = 44.4;
const TURBO = O.turbo(); W.add(TURBO);
// Funken (fester Zufall, einmal anlegen)
for (const m of MONTAGE) B.Ws?.funkenAnlegen?.(C(m.weit, 1.2, m.dz), m.t0 + 2.0, 90, 10);
B.Ws?.funkenAnlegen?.(V(J_LAND.x, 1.5, J_LAND.z), J_LANDUNG, 220, 16);

// Auto auf der Rampe (u 0…1) bzw. im Flug von der Rampe zum Landepunkt (q 0…1, Scheitel H über der Geraden)
const aufRampe = (a, u) => { const b = bahn(u); a.position.copy(b.p).add(V(0, 0.05, 0)); a.rotation.set(0, Math.PI / 2, 0); a.rotateX(-b.w); };
const imFlug = (a, q, ziel, H, dreh = 0) => { const p = TOP.clone().lerp(ziel, q); p.y = TOP.y + (ziel.y - TOP.y) * q + 4 * H * q * (1 - q);
  const d = 0.002, p2 = TOP.clone().lerp(ziel, q + d); p2.y = TOP.y + (ziel.y - TOP.y) * (q + d) + 4 * H * (q + d) * (1 - q - d); const w = Math.atan2(p2.y - p.y, Math.hypot(p2.x - p.x, p2.z - p.z));
  a.position.copy(p); a.rotation.set(0, Math.PI / 2 + Math.atan2(-(ziel.z - TOP.z), ziel.x - TOP.x) * 0, 0); a.rotateX(-w); a.rotateZ(dreh); return p; };
const amBoden = (a, ziel) => { a.position.copy(ziel); a.rotation.set(0, Math.PI / 2, 0); };

// ---------------- Figuren ----------------
const ICH = Fg.figur({ haut: "#f0c8a0", hemd: "#2a6ae8", hose: "#2a3a5a", schuhe: "#f4f4f4", haare: "#5a3418", frisur: "kurz", kappe: "#e8282a", skala: 0.85, ...S });
const F1 = Fg.figur({ haut: "#d89a6a", hemd: "#3ab86a", hose: "#2a2a30", haare: "#1a1a1a", frisur: "strubbel", skala: 0.85, ...S });
const F2 = Fg.figur({ haut: "#f0c8a8", hemd: "#e85a8a", hose: "#3a3a5a", haare: "#e8c060", frisur: "zopf", skala: 0.82, ...S });
const F3 = Fg.figur({ haut: "#a8704a", hemd: "#f2c21a", hose: "#2a3a5a", haare: "#2a1a10", frisur: "kurz", skala: 0.88, sonnenbrille: true, ...S });
const ALLE_F = [ICH, F1, F2, F3];
const WZ = [O.schluessel(), O.schluessel({ farbe: "#e83a3a" }), O.schluessel({ farbe: "#2a6ae8" }), O.schluessel()]; WZ.forEach(w => W.add(w));
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach) => Math.atan2(nach.x - von.x, nach.z - von.z);
const kopf = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
const inHand = (o, f, rechts = true, dy = -0.1, neig = 0.3) => { f.updateMatrixWorld(true); o.visible = true; o.position.copy(Fg.handPos(f, rechts)).add(V(0, dy, 0)); o.rotation.set(0, f.rotation.y, 0); o.rotateX(neig); };
// Werkzeug fällt aus der Hand auf den Boden (liegt danach flach)
const faellt = (o, f, t, t0, rechts = true) => { if (t < t0) return inHand(o, f, rechts); f.updateMatrixWorld(true); const h = Fg.handPos(f, rechts), d = t - t0, y = Math.max(0.06, h.y - 0.5 * 9.8 * d * d);
  o.visible = true; o.position.set(h.x, y, h.z); o.rotation.set(0, f.rotation.y, y > 0.06 ? d * 6 : Math.PI / 2); };

// ---------------- Licht / Look ----------------
const sonne = () => { Wt.scene.fog.color.set("#b8d4f0"); Wt.scene.fog.density = 0.0007; Wt.U.uTag.value = 1;   // heller Tagesdunst statt Nachtnebel
  Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.35; Wt.hemi.color.set("#d4e8ff"); Wt.hemi.groundColor.set("#8a8a6a"); };
const sonnenLicht = () => licht(1.7, "#fff2d8", 1.0, "#ffffff");
const wisch = (t, s) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, s); };
const blitz = (t, t0, st = 0.6) => { if (t >= t0 && t < t0 + 0.35) Wt.grade.uniforms.uFlash.value = st * (1 - (t - t0) / 0.35); };

// ---------------- Nebel + Gegenlicht im großen Garagentor ----------------
const NEBEL = []; { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"); const g = x.createRadialGradient(128, 128, 10, 128, 128, 126); g.addColorStop(0, "rgba(255,255,255,0.55)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 256, 256);
  const tx = new THREE.CanvasTexture(c); for (let i = 0; i < 10; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(9, 5), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false, opacity: 0.5, color: "#f4f0ff" })); m.renderOrder = 5; W.add(m); NEBEL.push(m); } }
const GEGEN = new THREE.Mesh(new THREE.PlaneGeometry(15.5, 7), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.6, 2.5, 2.3) })); W.add(GEGEN);
const nebelSetzen = (t, an) => NEBEL.forEach((m, i) => { m.visible = an; if (!an) return; const p = LB(-5 + (i % 5) * 2.5 + Math.sin(t * 0.4 + i) * 0.6, 0.9 + (i % 3) * 0.9, 4.5 + Math.floor(i / 5) * 2.2 + Math.sin(t * 0.3 + i * 2) * 0.4); m.position.copy(p); });

// ---------------- Schluss-Einblendung (einziger Text im Bild) ----------------
const KARTE = document.createElement("div"); KARTE.style.cssText = "position:absolute;left:0;right:0;bottom:120px;white-space:nowrap;display:none;text-align:center;font-family:'Inter Display',Inter,sans-serif;color:#fff;";
KARTE.innerHTML = `<div style="display:inline-flex;align-items:center;gap:16px;background:rgba(10,14,30,0.8);padding:18px 26px;border-radius:26px;box-shadow:0 10px 0 rgba(0,0,0,0.35)">
  <div style="width:64px;height:64px;background:#fff;transform:rotate(-14deg);display:flex;align-items:center;justify-content:center;border-radius:10px"><div style="width:20px;height:20px;background:#111"></div></div>
  <div style="text-align:left"><div style="font-weight:900;font-size:52px;line-height:1;letter-spacing:1px;color:#ffd23a;-webkit-text-stroke:3px #1a1a1a;paint-order:stroke fill">Crash for Parts</div>
  <div style="font-weight:800;font-size:26px;margin-top:8px">${EN_ ? "now on Roblox · Link in bio" : "jetzt auf Roblox · Link im Profil"}</div></div></div>`;
(document.getElementById("cap")?.parentElement ?? document.body).appendChild(KARTE);

// =================== Einstellungen ===================
// 1 (0–8 s) Luftaufnahme über die Crash-Stadt zur Rampe, Schlange bunter Autos davor
sh(4.1, (t, q) => { sonne(); kamera.fahrt(q, C(230, 175, 150), C(170, 150, 120), C(30, 0, 0), C(0, 0, 0), 58); sonnenLicht(); });
sh(8.0, (t, q) => { sonne(); kamera.fahrt(q, C(-20, 62, 58), C(-36, 48, 44), C(-110, 0, 0), C(-92, 2, 0), 56); sonnenLicht(); wisch(t, 4.1); });
// 2 (8–18 s) Montage: Smart, Impala, Charger – Rampe, Flug, Crash mit Teilen, Funken, Münzen
MONTAGE.forEach((m, i) => { const ziel = C(m.weit, 0.05, m.dz), a = m.auto;
  sh(m.t0 + 0.8, (t, q) => { sonne(); aufRampe(a, ease(q) * 0.999); const p = a.position; kamera.fahrt(q, C(-30, 3.5, 26), C(-16, 6, 24), p.clone().add(V(0, 2, 0)), p.clone().add(V(0, 3, 0)), 50); sonnenLicht(); if (i) wisch(t, m.t0); });
  sh(m.t0 + 1.8, (t, q) => { sonne(); const p = imFlug(a, ease(q * 0.9), ziel, m.H, 0.15 * Math.sin(q * 3)); kamera.fahrt(q, p.clone().add(V(-12, 2, 20)), p.clone().add(V(-8, 1, 16)), p, p, 54); sonnenLicht(); wisch(t, m.t0 + 0.8); });
  sh(m.t0 + 2.9, (t, q) => { sonne(); const tc = m.t0 + 1.85; if (t < tc) imFlug(a, 0.9 + 0.1 * kl((t - m.t0 - 1.8) / 0.05), ziel, m.H); else amBoden(a, ziel); O.crashSetzen(a, t, tc, { kraft: 1.1, saat: 80 + i });
    m.coins.userData.setze(t, tc, { x: ziel.x, y: 1.5, z: ziel.z, kraft: 0.9 }); 
    kamera.fahrt(q, ziel.clone().add(V(-16, 3.2, 15)), ziel.clone().add(V(-13, 2.6, 12)), ziel.clone().add(V(0, 1.4, 0)), ziel.clone().add(V(0, 1.2, 0)), 54); sonnenLicht(); wisch(t, m.t0 + 1.8); }); });
// Turbo aus den Trümmern des Charger (16,7–18 s)
const CH = MONTAGE[2], CH_Z = C(CH.weit, 0.05, CH.dz);
sh(18.0, (t, q) => { sonne(); amBoden(CH.auto, CH_Z); O.crashSetzen(CH.auto, t, CH.t0 + 1.85, { kraft: 1.1, saat: 82 }); CH.coins.userData.setze(t, CH.t0 + 1.85, { x: CH_Z.x, y: 1.5, z: CH_Z.z, kraft: 0.9 });
  const fp = C(CH.weit - 3, 0.05, CH.dz + 9); const hoch = ease((t - 16.9) / 0.6); stellen(F3, fp, zu(fp, CH_Z) + 0.9, { ges: "lachen", armR: 0.6 + 2.2 * hoch, armRz: -0.15, armL: 0.35 });
  inHand(TURBO, F3, true, 0.1, 0); TURBO.rotation.y += t * 1.2; TURBO.userData.glanz.emissiveIntensity = 0.3 + 0.5 * hoch;
  const k = kopf(F3, 0.3); kamera.fahrt(q, k.clone().add(V(-7.5, -1.6, 9.5)), k.clone().add(V(-6.5, -1.8, 8.2)), k, k.clone().add(V(0, 0.8, 0)), 50); sonnenLicht(); wisch(t, 16.7); });
// 3 (18–26 s) enge Garage A: ich schraube am kleinen, verbeulten Auto, Rangliste an der Wand (ich ganz unten), Freunde lachen freundlich
const garageA = () => { Al.raumlicht(null); GA.userData.licht.intensity = 28; KLEIN.visible = true; KLEIN.position.copy(LA(2.4, 0.05, -1.2)); KLEIN.rotation.set(0, ryA(0), 0);
  RL_A.visible = true; RL_A.position.copy(LA(1.6, 4.3, -5.75)); RL_A.rotation.set(0, ryA(0), 0); rangliste(RL_A, false); };
const ICH_A = LA(0.1, 0.06, 2.7), F1_A = LA(-4.6, 0.06, 0.8), F2_A = LA(-2.6, 0.06, -3.0);
sh(22.0, (t, q) => { sonne(); garageA(); stellen(ICH, ICH_A, zu(ICH_A, LA(1.6, 0, 1.0)), { ges: "ernst", armR: 1.1 + 0.25 * Math.sin(t * 9), armRz: -0.1, armL: 0.9, neig: 0.25 }); inHand(WZ[0], ICH, true, -0.1, 1.2 + 0.4 * Math.sin(t * 9));
  kamera.fahrt(q, LA(5.4, 4.2, 5.6), LA(5.2, 4.1, 5.2), LA(-1.2, 2.8, -1.4), LA(-1.0, 2.9, -1.8), 62); licht(0.9, "#fff0d8", 0.6, "#ffffff"); wisch(t, 18.0); });
sh(26.0, (t, q) => { sonne(); garageA(); const tb = Z[4] + 0.9;
  stellen(ICH, ICH_A, zu(ICH_A, LA(4.0, 0, 6.0)), { ges: t > tb ? "lachen" : "froh", armR: 0.9, armL: 0.35 }); inHand(WZ[0], ICH, true, -0.1, 0.8);
  stellen(F1, F1_A, zu(F1_A, ICH_A), { ges: "lachen", armL: 0.35, armR: 0.5 }); stellen(F2, F2_A, zu(F2_A, ICH_A), { ges: "lachen", armL: 0.6, armR: 0.4, huepf: 0.05 * Math.abs(Math.sin(t * 8)) });
  kamera.fahrt(q, LA(5.4, 4.0, 5.4), LA(5.2, 3.9, 5.0), LA(-2.6, 2.6, -0.4), LA(-2.8, 2.7, -0.8), 64); licht(0.9, "#fff0d8", 0.6, "#ffffff"); wisch(t, 22.0); });
// 4 (26–36 s) großes Garagentor öffnet sich langsam, Nebel, Gegenlicht: weißer Jesko Absolut; Freunde lassen die Werkzeuge fallen, ich grinse
const JB = LB(0, 0.07, -1.0), TOR_0 = 26.2, TOR_1 = 30.2, T_FALL = 31.0;
const garageB = (t) => { GB.userData.tor(ease((t - TOR_0) / (TOR_1 - TOR_0))); GB.userData.licht.intensity = 120; JESKO.visible = true; JESKO.position.copy(JB); JESKO.rotation.set(0, ryA(0), 0); O.crashSetzen(JESKO, 0, 1);
  nebelSetzen(t, true); GEGEN.visible = true; GEGEN.position.copy(LB(0, 3.6, -7.6)); GEGEN.rotation.set(0, ryA(0), 0); };
const F1_B = LB(-5.5, 0.06, 13), F2_B = LB(-2.8, 0.06, 15.5), F3_B = LB(5.2, 0.06, 13.5), ICH_B = LB(2.6, 0.06, 16.2);
const freundeB = (t) => { [[F1, F1_B, WZ[1]], [F2, F2_B, WZ[2]], [F3, F3_B, WZ[3]]].forEach(([f, p, w], i) => { const st = t > T_FALL - 0.4; stellen(f, p, zu(p, JB), { ges: st ? "staunen" : "froh", armR: st ? 0.4 : 1.0, armL: 0.35 }); faellt(w, f, t, T_FALL + i * 0.12); }); };
sh(30.6, (t, q) => { sonne(); garageB(t); freundeB(t); stellen(ICH, ICH_B, zu(ICH_B, JB), { ges: "froh", armL: 0.35, armR: 0.35 });
  kamera.fahrt(q, LB(0.5, 3.6, 31), LB(0.4, 3.4, 26), LB(0, 3.4, 0), LB(0, 3.2, 0), 54); licht(1.2, "#fff2d8", 1.4, "#ffffff"); wisch(t, 26.0); });
sh(33.2, (t, q) => { sonne(); garageB(t); freundeB(t); stellen(ICH, ICH_B, zu(ICH_B, JB), { ges: "froh", armL: 0.35, armR: 0.35 });
  kamera.fahrt(q, LB(-2.6, 3.4, 8.4), LB(-2.8, 3.3, 8.9), LB(-3.8, 2.4, 14.2), LB(-3.8, 2.0, 14.2), 58); sonnenLicht(); wisch(t, 30.6); });
sh(36.0, (t, q) => { sonne(); garageB(t); freundeB(t); const kp = LB(0, 0, 0); stellen(ICH, ICH_B, zu(ICH_B, LB(2.6, 0, 40)), { ges: "lachen", armL: 0.35, armR: 0.5, kopfNeig: -0.05 });
  const k = kopf(ICH, -0.4); kamera.fahrt(q, k.clone().add(V(0.6, 0.2, -5.4)), k.clone().add(V(0.4, 0.1, -4.6)), k.clone().add(V(-0.6, 0, 0)), k.clone().add(V(-0.6, 0.1, 0)), 50); licht(1.0, "#fff2d8", 0.5, "#ffffff"); wisch(t, 33.2); });
// 5 (36–48 s) Jesko: Rampe hoch, Zeitlupen-Flug über Stadt, Berge, an Raumschiffen vorbei, riesiger Crash, Weitenanzeige, Rangliste Platz 1, Konfetti
const J_H = 300; const jFlug = (t) => ease((t - J_HOCH) / (J_LANDUNG - J_HOCH)) * 0.5 + kl((t - J_HOCH) / (J_LANDUNG - J_HOCH)) * 0.5;
const schiffe = (t) => SCHIFFE.forEach(({ s, u, dz, dy }, i) => { const p = TOP.clone().lerp(J_LAND, u); p.y = TOP.y + (J_LAND.y - TOP.y) * u + 4 * J_H * u * (1 - u) + dy; s.position.set(p.x, p.y + Math.sin(t * 1.5 + i) * 1.2, p.z + dz); s.rotation.y = t * 0.6 + i; });
sh(J_HOCH, (t, q) => { sonne(); JESKO.visible = true; aufRampe(JESKO, ease((t - J_T0) / (J_HOCH - J_T0)) * 0.999); const p = JESKO.position; kamera.fahrt(q, C(-70, 4, -14), C(-40, 6, -16), p.clone().add(V(4, 1.5, 0)), p.clone().add(V(4, 3, 0)), 52); sonnenLicht(); wisch(t, 36.0); });
sh(40.0, (t, q) => { sonne(); schiffe(t); JESKO.visible = true; const p = imFlug(JESKO, jFlug(t), J_LAND, J_H); kamera.fahrt(q, p.clone().add(V(-26, 9, 22)), p.clone().add(V(-20, 7, 18)), p, p, 56); sonnenLicht(); wisch(t, J_HOCH); });
sh(42.4, (t, q) => { sonne(); schiffe(t); JESKO.visible = true; const p = imFlug(JESKO, jFlug(t), J_LAND, J_H); kamera.fahrt(q, p.clone().add(V(-30, 18, -40)), p.clone().add(V(-22, 12, -34)), p.clone().add(V(10, -30, 0)), p.clone().add(V(6, -14, 0)), 62); sonnenLicht(); wisch(t, 40.0); });
sh(J_LANDUNG + 0.05, (t, q) => { sonne(); schiffe(t); JESKO.visible = true; weite(TAFEL, 0); const p = imFlug(JESKO, jFlug(t), J_LAND, J_H); kamera.fahrt(q, p.clone().add(V(-14, 4, 26)), p.clone().add(V(-15, 5, 24)), p, p, 52); sonnenLicht(); wisch(t, 42.4); });
const jeskoWrack = (t) => { JESKO.visible = true; amBoden(JESKO, J_LAND); O.crashSetzen(JESKO, t, J_LANDUNG, { kraft: 1.7, saat: 91 }); J_COINS.userData.setze(t, J_LANDUNG, { x: J_LAND.x, y: 1.6, z: J_LAND.z, kraft: 1.3 }); Al.rauch(t, true, { x: J_LAND.x, y: 1.5, z: J_LAND.z, t0: J_LANDUNG, staerke: 1.3 }); };
sh(46.2, (t, q) => { sonne(); jeskoWrack(t);  weite(TAFEL, B.zaehlen(t, J_LANDUNG + 0.3, 45.9, 0, 1104));
  kamera.fahrt(q, C(1084, 11, -10), C(1087, 12, -16), C(1098, 13, -44), C(1099, 14, -46), 56); sonnenLicht(); wisch(t, J_LANDUNG + 0.05); });
sh(48.0, (t, q) => { sonne(); jeskoWrack(t); const sp = t > 46.75; rangliste(TAFEL, sp); if (sp) { Rq.konfettiW.position.copy(C(1100, -4, -36)); Rq.konfettiW.scale.set(0.8, 0.7, 0.8); Rq.konfettiSetzen(t, true); }
  const ziel = TAFEL.position.clone(); kamera.fahrt(q, ziel.clone().add(V(4, -3, 22)), ziel.clone().add(V(3, -2.5, 19)), ziel, ziel, 58); sonnenLicht(); wisch(t, 46.2); });
// 6 (48 s–Ende) ich lässig vor dem rauchenden Wrack, drehe mich zur Kamera, zeige nach unten; Schluss-Einblendung
const ICH_W = C(1092, 0.06, 13), KAM_W = C(1089, 3.6, 22.5);
sh(DAUER + 1, (t, q) => { sonne(); jeskoWrack(t); rangliste(TAFEL, true); const dreh = ease((t - 48.4) / 0.8), zeig = ease((t - (Z[9] ?? 51) + 0.6) / 0.35);
  stellen(ICH, ICH_W, zu(ICH_W, J_LAND) * (1 - dreh) + zu(ICH_W, KAM_W) * dreh, { ges: "lachen", armR: 0.35 + 0.5 * zeig, armRz: 0.15 * zeig, armL: 0.35, kopfNeig: -0.04 + 0.12 * zeig });   // zeigt deutlich nach unten-vorn (auf den Link)
  const k = kopf(ICH, -0.9); kamera.fahrt(q, KAM_W, KAM_W.clone().add(V(0.3, -0.2, -1.8)), k.clone().add(V(-1.2, 0, 0)), k.clone().add(V(-1.0, -0.4, 0)), 54); sonnenLicht(); wisch(t, 48.0);
  const ein = ease((t - (Z[8] + 1.5)) / 0.35); KARTE.style.display = ein > 0 ? "block" : "none"; KARTE.style.opacity = ein; KARTE.style.transform = `scale(${0.85 + 0.15 * ein})`; });

B.start({ untertitel: false, nach: () => { WIESE.position.set(Wt.cam.position.x, 0.015, Wt.cam.position.z); NEBEL.forEach(m => { if (m.visible) m.lookAt(Wt.cam.position); }); }, grund: (t) => { ALLE_F.forEach(f => f.visible = false); [KLEIN, JESKO, TURBO, RL_A, GEGEN, ...WZ].forEach(o => o.visible = false); NEBEL.forEach(m => m.visible = false);
  MONTAGE.forEach(m => { m.coins.userData.setze(0, 1e9); O.crashSetzen(m.auto, 0, 1e9); m.auto.position.copy(C(-500, -50, 0)); }); J_COINS.userData.setze(0, 1e9);
  GB.userData.tor(0); GB.userData.licht.intensity = 0; GA.userData.licht.intensity = 0; KARTE.style.display = "none"; Rq.konfettiW.position.set(0, 0, 0); Rq.konfettiW.scale.set(1, 1, 1); Rq.konfettiSetzen(t, false); } });
