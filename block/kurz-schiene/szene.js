// Stummes Kurzvideo (60 s, ohne Ton, Auftrag Jonathan 28.12.): „Die Lücke in der Schiene“ – nach Art des TikTok-Vorbilds
// (Western-Canyon, gezeichnete Rundkopf-Figuren in 3D-Welt, Gleisbauer mit gestreifter Mütze, Chef mit Melone, reicher Konkurrent mit Zylinder),
// eigene Umsetzung: Gleisbauer sägt Dehnungslücken, Konkurrent baut lückenlose „perfekte“ Schiene, im Juli verbiegt sie sich, unsere Lücken schließen sich.
// Kulisse: block/schienen.js. Keine Untertitel, keine Stimme; Text nur im Bild (Schild, Zeitung, Ausrufe, Temperatur).
import * as B from "../folge.js";
B.neuerLook();
await B.laden(); const { Z, E } = B.F;
const S = await import("../bausteine.js"), M = await import("../memes.js"), SC = await import("../schienen.js");
const { LEUTE } = await import("../bibliothek-2d/stars.js");
const { V, sh, kamera, Fg, Wt, Z_, THREE } = B; const { kl, stell, cut, anteil } = S; const ease = B.ease, eio = B.easeIO;
const C = SC.canyonBahn(), P = C.pos, SP = C.schlucht.pos, SY = SC.SCHIENE_Y, PA = C.A.P, gapX = (k) => (k + 0.5) * PA;
const lerp = (a, b, u) => a + (b - a) * u;

// ---------- Figuren ----------
const f_ = (o) => Fg.figur({ aufloesung: 1.1, ...o });
const ARB = { hemd: "#f4f1e8", weste: "#1f9a8a", hose: "#5a4632", haut: "#e0b890", frisur: "kurz", haare: "#4a2a1a", hut: "lokfuehrer", schuhe: "#3a2a1a", skala: 0.98 };
const CHEF = { koerper: "rund", hemd: "#f6f4ee", weste: "#e0a820", hose: "#4a3626", haut: "#f0c8a8", hut: "melone", schnurrbart: "#3a2a1a", haare: "#3a2a1a", frisur: "kurz", haelt: "gehstock", schuhe: "#2a1a14", skala: 1.02 };
const REICH = { koerper: "breit", jacke: "#4a2266", hemd: "#ffffff", krawatte: "#c8283a", hose: "#2a1a3a", zylinder: true, goldkette: true, schnurrbart: "#e0d8c8", haare: "#e0d8c8", frisur: "kurz", extras: ["monokel"], haelt: "gehstock", stockFarbe: "#1a1a1a", schuhe: "#1a1a1a", haut: "#f4dcc8", skala: 1.04 };
const arb = f_(ARB), chef = f_(CHEF), chefLila = f_({ ...CHEF, haut: "#b27ad6" }), reich = f_(REICH), reichOhne = f_({ ...REICH, zylinder: null, haelt: null, haeltL: null });
const NAM = ["cowboy", "koechin", "postbote", "gaertner", "reporterin"], leute = NAM.map(n => f_({ ...LEUTE[n], haelt: null, haeltL: null }));
const FG = ["cowboy", "koechin", "postbote", "gaertner", "reporterin", "saengerin", "professor", "nachbarinAmira"];
const gast = (n, i) => Fg.figur({ ...LEUTE[n], haelt: null, haeltL: null, hut: LEUTE[n].hut ?? null, skala: 0.8, aufloesung: 0.8 });
const gaesteA = FG.map(gast), gaesteB = [...FG.slice(3), ...FG.slice(0, 3)].map(gast);

// ---------- Züge, Dinge ----------
const zugA = S.weg(SC.zug({ kessel: "#23303a", akzent: "#c8283a", wagen: "#2a6a4a", name: "WÜSTEN-BAHN" }));
const zugB = S.weg(SC.zug({ kessel: "#2a1a3a", akzent: "#7a2aa8", wagen: "#4a2266", gold: "#ffd23a", name: "PERFEKT-EXPRESS" }));
const SCHILD = S.weg(C.schild(["PERFEKTE SCHIENE", "OHNE LÜCKEN!"], "#3a1a5a", "#ffd23a", 7.2, 3.7));
const THERMO = S.weg(SC.thermometer());
const STUECK = S.weg(new THREE.Mesh(new THREE.BoxGeometry(PA - C.A.L0 - 0.04, 0.42, 0.34), C.A.stahl));
const SAEGE = S.weg((() => { const g = new THREE.Group(); const bl = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.5, 2.8).translate(0, 0.25, -1.4), new THREE.MeshStandardMaterial({ color: "#f2f5fa", metalness: 0.25, roughness: 0.35 })); g.add(bl); const gr = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.95, 0.75), new THREE.MeshStandardMaterial({ color: "#c8402a", roughness: 0.6 })); gr.position.set(0, 0.55, 0.2); g.add(gr); g.scale.setScalar(1.7); g.traverse(o => { if (o.isMesh) o.castShadow = true; }); return g; })());
const SPAENE = (() => { const m = new THREE.InstancedMesh(new THREE.BoxGeometry(0.09, 0.09, 0.09), new THREE.MeshStandardMaterial({ color: "#d8d8e0", metalness: 0.5, roughness: 0.4 }), 40); m.frustumCulled = false; m.visible = false; Wt.scene.add(m); return m; })();
const ZEITUNG = S.blatt(4.4, 5.6, (x, w, h) => { x.fillStyle = "#f2ead6"; x.fillRect(0, 0, w, h); x.fillStyle = "#1c1820"; x.textAlign = "center"; x.textBaseline = "middle";
  x.font = `900 ${w * 0.09}px Georgia, serif`; x.fillText("WÜSTEN-ZEITUNG", w / 2, h * 0.075, w * 0.92); x.fillRect(w * 0.05, h * 0.12, w * 0.9, h * 0.008); x.fillRect(w * 0.05, h * 0.135, w * 0.9, h * 0.003);
  x.font = S.FONT(w * 0.125); x.fillText("KLACK-KLACK-", w / 2, h * 0.215, w * 0.92); x.fillText("LINIE!", w / 2, h * 0.31, w * 0.92);
  x.font = `700 ${w * 0.052}px Georgia, serif`; x.fillText("Ganze Stadt lacht über die Lücken", w / 2, h * 0.39, w * 0.92);
  x.fillStyle = "#d8ccb0"; x.fillRect(w * 0.08, h * 0.43, w * 0.84, h * 0.3); x.strokeStyle = "#1c1820"; x.lineWidth = w * 0.008; x.strokeRect(w * 0.08, h * 0.43, w * 0.84, h * 0.3);
  x.fillStyle = "#1c1820"; for (let k = 0; k < 4; k++) x.fillRect(w * (0.1 + k * 0.205), h * 0.665, w * 0.18, h * 0.012);   // Schiene mit Lücken
  x.fillRect(w * 0.42, h * 0.56, w * 0.32, h * 0.09); x.fillRect(w * 0.26, h * 0.55, w * 0.15, h * 0.1); x.fillRect(w * 0.64, h * 0.5, w * 0.04, h * 0.06); for (const a of [0.32, 0.5, 0.66]) { x.beginPath(); x.arc(w * a, h * 0.655, w * 0.03, 0, 7); x.fill(); }
  x.font = S.FONT(w * 0.06); x.fillText("KLACK!", w * 0.2, h * 0.49); x.fillText("KLACK!", w * 0.8, h * 0.6);
  x.fillStyle = "#6a6050"; for (let k = 0; k < 9; k++) x.fillRect(w * (k % 2 ? 0.52 : 0.08), h * (0.77 + Math.floor(k / 2) * 0.045), w * 0.4, h * 0.012); }, 768);

// ---------- Hilfen ----------
const dLuecke = (x) => { const g = x / PA - 0.5; return Math.abs(g - Math.round(g)) * PA; };   // Abstand zur nächsten Lücke (Gleis A)
// Zug setzen: x = Lage des Zug-Nullpunkts entlang des Gleises, holpern bei offenen Lücken (Gleis A)
const fahre = (Zg, gaeste, x, zG, t, { holpern = 0, gesG = "froh", y0 = SY, basis = P, gast = null, rauch = 1 } = {}) => {
  Zg.visible = true; Zg.position.copy(basis(x, y0, zG)); Zg.userData.raeder(x); Zg.userData.rauch(t, rauch);
  const hp = (xx) => holpern * Math.exp(-((dLuecke(xx) / 0.7) ** 2));
  const lokH = Math.max(hp(x + 5.6), hp(x - 5.5)); Zg.userData.lok.position.y = -0.16 * lokH;
  const wH = Zg.userData.wagen.map((w, i) => { const cx = x - 21.5 - i * 24, h = Math.max(hp(cx + 7.4), hp(cx - 7.4)); w.position.y = -0.2 * h; w.rotation.z = 0.006 * (hp(cx + 7.4) - hp(cx - 7.4)); return h; });
  Zg.userData.plaetze.forEach((pl, i) => { const f = gaeste[i]; if (!f) return; const h = wH[pl.wagen]; const p = Zg.localToWorld(pl.p.clone()).add(V(0, -0.2 * h + 0.5 * h, 0)); const o = gast ? gast(i, h) : {}; stell(f, p, 0, { ges: gesG, armL: 0.3, armR: 0.3, huepf: 0.5 * h, ...o }); });
  return { lokH, wH }; };
// KLACK-Ausrufe, wenn die Vorderräder der Lok über eine Lücke rollen
const klack = (xFront, tNow, v, zG, slot0 = 0) => { const k = Math.floor(xFront / PA - 0.5); for (let j = 0; j < 2; j++) { const kk = k - j, tk = tNow - (xFront - gapX(kk)) / v, u = (tNow - tk) / 0.75; M.ruf(slot0 + (((kk % 2) + 2) % 2), "KLACK!", P(gapX(kk) + 1.2, 7.2 + (kk % 2) * 1.4, zG + 5), u, 1.1, "#ffe45a"); } };
const spaene = (t, an, p) => { const m = SPAENE, Mx = new THREE.Matrix4(); m.visible = an; if (!an) return; for (let i = 0; i < 40; i++) { const a = ((t * 2.2 + i / 40) % 1), vx = Math.sin(i * 2.7) * 1.4, vz = 0.6 + Math.abs(Math.cos(i * 1.3)) * 1.6; Mx.makeTranslation(p.x + vx * a, p.y + 1.2 * a - 3.2 * a * a + 0.1, p.z + vz * a); m.setMatrixAt(i, Mx); } m.instanceMatrix.needsUpdate = true; };
const tag = (warm = 0) => { S.tag(); B.sonne(0.55, 0.9); Wt.grade.uniforms.uWarm.value = warm; };
const temp = (u) => Math.round(lerp(24, 48, kl(u)));

// =================== EINSTELLUNGEN ===================
// 0 Canyon von oben, dann: der Gleisbauer sägt eine Lücke in die Schiene (das Reststück fällt ab)
sh(E[0], (t, q) => { tag(); C.hitze(0); const tc = 2.0; cut(t, tc); const gx = gapX(0), gp = P(gx, SY, SPUR_N());
  if (t < tc) { stell(arb, P(gx + 0.4, 0, 5.2), 0, { ges: "anstrengung", armR: 1.0 }); legen(STUECK, P(gx, SY - 0.21, SPUR_N())); kamera.fahrt(anteil(t, 0, tc), P(-40, 34, 70), P(-26, 22, 52), P(10, 4, -30), P(8, 3, -14), 52); return; }
  const fall = kl((t - 4.0) / 0.45), sw = Math.sin((t - tc) * 11);
  legen(STUECK, P(gx, SY - 0.21 - 0.8 * fall * fall, SPUR_N() + 0.5 * fall), 0, 0, 0.6 * fall);
  const sx = gx + 2.3 + 0.6 * sw, saegeAn = t < 4.0; legen(SAEGE, saegeAn ? P(sx, SY - 0.25, SPUR_N()) : P(gx + 3.2, 0.3, SPUR_N() + 1.4), Math.PI / 2, 0, saegeAn ? 0 : Math.PI / 2);
  spaene(t, saegeAn, P(gx, SY + 0.05, SPUR_N() + 0.4));
  stell(arb, P(gx + 3.9, 0, 4.4), -0.5, { ges: saegeAn ? "anstrengung" : "stolz", neig: saegeAn ? 0.35 : 0, zielR: saegeAn ? P(sx + 0.4, SY + 1.1, SPUR_N() + 0.2) : null, armR: saegeAn ? 1 : 0.4, handR: "faust", armL: saegeAn ? 0.5 : 1.3, handL: saegeAn ? "offen" : "daumen" });
  kamera.fahrt(anteil(t, tc, E[0]), P(gx + 2.3, 3.4, 15.5), P(gx + 2.5, 3.1, 14.2), P(gx + 2.8, 2.3, 3.4), P(gx + 2.8, 2.1, 3.4), 48); });
// 1 Der Chef kommt, sieht die Lücke und wird lila vor Wut · der Gleisbauer bleibt ruhig
sh(E[1], (t, q) => { cut(t, Z[1]); tag(); C.hitze(0); const gx = gapX(0), tw = Z[1] + 2.0, wut = t >= tw;
  const u = ease(anteil(t, Z[1], Z[1] + 1.8)); const cx = lerp(gx - 8, gx - 1.8, u);
  stell(wut ? chefLila : chef, P(cx, 0, 5.0), u < 1 ? Math.PI / 2 : 0.2, u < 1 ? { lauf: 1, phase: t * 7, ges: "froh" } : wut ? { ges: "wuetend", symbol: "wut", huepf: 0.35 * Math.abs(Math.sin(t * 9)), zielR: P(gx, SY, 2.3), handR: "zeigen", armL: 2.2, handL: "faust" } : { ges: "geschockt", symbol: "!!", armL: 1.3, armR: 1.3, handL: "offen", handR: "offen" });
  stell(arb, P(gx + 2.6, 0, 5.6), -0.3, t < tw + 0.8 ? { ges: "nachdenken", armL: 0.3, armR: 0.3 } : { ges: "cool", armL: 0.9, armR: 0.9, handL: "offen", handR: "offen" });
  kamera.fahrt(q, P(gx + 0.2, 4.0, 18.5), P(gx + 0.5, 3.8, 16.8), P(gx + 0.2, 3.1, 3.4), P(gx + 0.4, 3.0, 3.4), 46); });
// 2 Der reiche Konkurrent: PERFEKTE SCHIENE – OHNE LÜCKEN! · die Leute jubeln
sh(E[2], (t, q) => { cut(t, Z[2]); tag(); C.hitze(0); const tb = Z[2] + 1.6; cut(t, tb);
  if (t < tb) { kamera.fahrt(anteil(t, Z[2], tb), P(2, 1.9, -25.4), P(5, 1.9, -25.4), P(16, 1.25, -27.8), P(19, 1.25, -27.8), 40); return; }   // Schiene ganz nah: keine einzige Lücke
  legen(SCHILD, P(12.2, 0, -23.4), -0.1); stell(reich, P(8.0, 0, -19.6), 0.2, { ges: "stolz", zielR: P(10, 4, -24), handR: "offen", armL: 0.6 });
  [[1.6, -17.6], [4.0, -18.4], [-0.6, -19.2], [5.6, -16.2], [2.4, -15.2]].forEach(([x, z], i) => stell(leute[i], P(x, 0, z), 0.3, { ges: i % 2 ? "begeistert" : "lachen", armL: 2.3 + 0.3 * Math.sin(t * 8 + i), armR: 2.3 - 0.3 * Math.sin(t * 8 + i), handL: "offen", handR: "offen", huepf: 0.3 * Math.abs(Math.sin(t * 6 + i * 1.3)), symbol: i === 2 ? "sterne" : undefined }));
  kamera.fahrt(anteil(t, tb, E[2]), P(8.0, 5.4, 9.0), P(8.0, 5.2, 6.8), P(8.2, 4.6, -21), P(8.2, 4.6, -21), 48); });
// 3 Sein Zug gleitet ganz glatt über die Schiene · Fahrgäste begeistert, der Reiche stolz
sh(E[3], (t, q) => { cut(t, Z[3]); tag(); C.hitze(0); const u = anteil(t, Z[3], E[3]), x = lerp(-6, 86, u);
  fahre(zugB, gaesteB, x, -30, t, { gesG: "froh", gast: (i) => i % 3 === 0 ? { ges: "verliebt", symbol: i === 3 ? "herzen" : undefined } : { ges: "froh" } });
  stell(reich, P(42, 0, -21.5), -0.3, { ges: "stolz", zielL: "huefte", zielR: "huefte", huepf: 0 });
  kamera.fahrt(u, P(46, 4.6, -6), P(50, 4.4, -7), P(28, 6.0, -30), P(52, 6.0, -30), 52); });
// 4 Unser Zug: KLACK-KLACK über jede Lücke · Fahrgäste hüpfen · dann lacht die ganze Stadt, der Chef schämt sich
sh(E[4], (t, q) => { cut(t, Z[4]); tag(); C.hitze(0); const tb = Z[4] + 2.7; cut(t, tb); const v = 24, x = -30 + v * (t - Z[4]);
  const gst = (i, h) => ({ ges: h > 0.3 ? "geschockt" : "verwirrt", armL: 0.3 + 1.4 * h, armR: 0.3 + 1.4 * h, handL: "offen", handR: "offen" });
  if (t < tb) { fahre(zugA, gaesteA, x, 0, t, { holpern: 1, gast: gst }); klack(x + 13.4, t, v, 0, 0); kamera.fahrt(anteil(t, Z[4], tb), P(-14, 6.0, 27), P(-6, 5.8, 26), P(-10, 6.4, 0), P(8, 6.4, 0), 50); return; }
  fahre(zugA, gaesteA, x, 0, t, { holpern: 1, gast: gst }); klack(x + 13.4, t, v, 0, 0);
  [[13.6, 8.2], [17.4, 8.8], [21.2, 8.0], [15.4, 10.6], [19.6, 10.9]].forEach(([xx, z], i) => stell(leute[i], P(xx, 0, z), -0.2, { ges: i % 2 ? "schadenfroh" : "lachen", armL: i % 2 ? 0.5 : 1.4, zielL: i % 2 ? null : "brust", armR: 1.5, handR: "zeigen", huepf: 0.22 * Math.abs(Math.sin(t * 9 + i)) }));
  stell(chefLila, P(10.2, 0, 11.2), 0.3, { ges: "peinlich", symbol: "schweiss", zielR: "stirn", armL: 0.4 });
  kamera.fahrt(anteil(t, tb, E[4]), P(15.6, 4.6, 26), P(15.2, 4.4, 24.6), P(16, 4.4, 5), P(16, 4.4, 5), 50); });
// 5 Die Zeitung: KLACK-KLACK-LINIE! · Chef lila, der Gleisbauer zeigt ruhig den Daumen
sh(E[5], (t, q) => { cut(t, Z[5]); tag(); C.hitze(0); const X0 = -40, zp = P(X0 - 2.1, 3.5, 7.0);
  legen(ZEITUNG, zp, 0.12, -0.05, 0.03 * Math.sin(t * 7)); ZEITUNG.scale.setScalar(0.74);
  stell(chefLila, P(X0 + 1.0, 0, 6.0), 0, { ges: "wuetend", symbol: "wut", zielL: P(X0 - 0.6, 4.4, 7.0), handL: "faust", armR: 2.3 + 0.25 * Math.sin(t * 10), handR: "faust", huepf: 0.2 * Math.abs(Math.sin(t * 8)) });
  const tz = Z[5] + 2.1; stell(arb, P(X0 + 4.8, 0, 6.6), -0.3, t < tz ? { ges: "cool", armL: 0.3, armR: 0.3 } : { ges: "zwinkern", armR: 1.5, handR: "daumen", armL: 0.3 });
  kamera.fahrt(eio(anteil(t, Z[5], E[5])), P(X0 - 2.0, 3.8, 12.6), P(X0 + 1.2, 4.4, 20.0), P(X0 - 2.0, 3.5, 7.0), P(X0 + 1.2, 3.8, 6.6), 46); });
// 6 Juli: die Hitze steigt auf 48 °C · der Gleisbauer schwitzt
sh(E[6], (t, q) => { cut(t, Z[6]); const u = anteil(t, Z[6] + 0.3, E[6] - 0.2); tag(0.5 * u); C.hitze(0.25 * u, 0.3 * u); B.sonne(0.55, 1.15);
  legen(THERMO, P(-12, 0, 9.0), 0.15); THERMO.userData.setze(lerp(0.48, 0.96, ease(u)));
  Z_.zaehler = { wert: `JULI · ${temp(u)} °C`, einheit: "", farbe: u > 0.6 ? "rot" : "gelb" };
  stell(arb, P(-8.2, 0, 10.4), -0.4, { ges: "schwitzen", symbol: "schweiss", zielR: "stirn", handR: "offen", armL: 0.3 });
  kamera.fahrt(q, P(-10.4, 6.2, 30), P(-10.2, 6.8, 28), P(-10.8, 10.4, 8), P(-10.8, 10.8, 8), 50); });
// 7 Die lückenlose Schiene glüht, knarrt und verbiegt sich zur Seite · der Reiche ist entsetzt
sh(E[7], (t, q) => { cut(t, Z[7]); tag(0.55); const XK = C.B.XK, tr = E[7] - 1.6; cut(t, tr);
  const uH = kl(0.3 + 0.7 * anteil(t, Z[7], Z[7] + 1.8)), kn = ease(anteil(t, Z[7] + 1.4, Z[7] + 2.6)) + 0.04 * Math.sin(Math.max(0, t - Z[7] - 2.6) * 22) * Math.exp(-Math.max(0, t - Z[7] - 2.6) * 3);
  C.hitze(0.32, uH); C.B.knick(kn); Z_.zaehler = { wert: "48 °C", einheit: "", farbe: "rot" };
  M.ruf(4, "KNARR…", P(XK - 5, 5.2, -24), anteil(t, Z[7] + 0.5, Z[7] + 1.6), 1.1, "#ffffff"); M.ruf(5, "KRACK!", P(XK - 1, 6.0, -24), anteil(t, Z[7] + 1.7, Z[7] + 3.0), 1.4, "#ff6a3a");
  if (t < tr) { kamera.fahrt(anteil(t, Z[7], tr), P(XK - 20, 2.4, -24.5), P(XK - 17, 3.4, -21.5), P(XK + 2, 1.3, -30), P(XK + 1, 1.3, -30), 42); return; }
  stell(reich, P(XK - 7, 0, -21.8), 0.3, { ges: "panik", symbol: "!!", armL: 2.2, armR: 2.2, handL: "offen", handR: "offen", huepf: 0.15 });
  kamera.fahrt(anteil(t, tr, E[7]), P(XK - 6.4, 4.8, -6.5), P(XK - 6.0, 5.4, -8.0), P(XK - 3.5, 3.4, -26), P(XK - 3, 3.6, -26), 48); });
// 8 Der Zug der Konkurrenz kommt – und bremst gerade noch vor der Beule · Fahrgäste kippen nach vorn
sh(E[8], (t, q) => { cut(t, Z[8]); tag(0.55); const XK = C.B.XK; C.hitze(0.34, 1); C.B.knick(1); Z_.zaehler = null;
  const t0 = Z[8], t1 = Z[8] + 3.3, s = kl((t - t0) / (t1 - t0)), x1 = XK - 13 - 16.5, x = x1 - 60 * (1 - s) * (1 - s), stand = s >= 1;
  const tc = Z[8] + 3.6; cut(t, tc); const ruck = stand ? Math.exp(-(t - t1) * 3) * Math.abs(Math.sin((t - t1) * 9)) : 0;
  fahre(zugB, gaesteB, x, -30, t, { rauch: stand ? 0.4 : 1, gast: (i) => ({ ges: stand ? "geschockt" : "froh", symbol: stand && i === 1 ? "!!" : undefined, neig: stand ? 0.4 * ruck + 0.15 : 0, armL: stand ? 2 : 0.3, armR: stand ? 2 : 0.3, handL: "offen", handR: "offen" }) });
  M.ruf(6, "QUIIIETSCH!", P(x + 10, 9.5, -25), anteil(t, t0 + 1.4, t0 + 3.2), 1.3, "#ffffff");
  if (t < tc) { kamera.fahrt(anteil(t, t0, tc), P(XK + 14, 4.4, -16), P(XK + 13, 4.0, -15), P(XK - 14, 5.0, -30), P(XK - 10, 4.6, -30), 50); return; }
  kamera.fahrt(anteil(t, tc, E[8]), P(x - 18, 9.2, -6.5), P(x - 18, 9.0, -8.0), P(x - 18, 8.0, -30), P(x - 18, 8.0, -30), 46); });
// 9 Unsere Lücke: die Hitze schiebt die Schienen zusammen, die Lücke schließt sich genau · Chef versteht es (Idee)
sh(E[9], (t, q) => { cut(t, Z[9]); tag(0.5); const gx = gapX(2), tc = Z[9] + 2.9; cut(t, tc); const u = 0.32 + 0.68 * ease(anteil(t, Z[9] + 0.4, Z[9] + 2.5)); C.hitze(u, 1); C.B.knick(1);
  Z_.zaehler = null; const zu = u > 0.93; M.ruf(7, zu ? "PASST!" : "LÜCKE", P(gx, 2.2, SPUR_N() - 0.3), zu ? anteil(t, Z[9] + 2.3, tc + 0.4) : Math.min(0.5, anteil(t, Z[9], Z[9] + 2)), 0.2, zu ? "#7af07a" : "#ffe45a");
  if (t < tc) { kamera.fahrt(anteil(t, Z[9], tc), P(gx, 4.6, SPUR_N() + 2.6), P(gx, 4.2, SPUR_N() + 2.3), P(gx, 1.3, SPUR_N() - 0.2), P(gx, 1.3, SPUR_N() - 0.2), 34); return; }
  stell(arb, P(gx + 1.7, 0, 5.6), -0.3, { ges: "stolz", zielR: P(gx, SY, SPUR_N()), handR: "zeigen", armL: 0.4 });
  const ti = tc + 0.6; stell(chef, P(gx - 1.9, 0, 5.4), 0.3, t < ti ? { ges: "staunen", armL: 0.4, armR: 0.4 } : { ges: "idee", symbol: "idee", armR: 1.5, handR: "zeigen", armL: 0.3 });
  kamera.fahrt(anteil(t, tc, E[9]), P(gx, 3.8, 15.6), P(gx, 4.0, 14.4), P(gx, 2.9, 3.6), P(gx, 3.1, 3.6), 46); });
// 10 Unser Zug fährt glatt und sicher durch · Chef und Gleisbauer jubeln · drüben steht der Reiche traurig neben seiner Beule
sh(E[10], (t, q) => { cut(t, Z[10]); tag(0.4); C.hitze(1, 1); C.B.knick(1); const tb = Z[10] + 2.9; cut(t, tb);
  if (t < tb) { const x = -26 + 20 * (t - Z[10]); fahre(zugA, gaesteA, x, 0, t, { holpern: 0, gast: (i) => ({ ges: i % 2 ? "froh" : "lachen", armL: i % 3 ? 0.3 : 2.2, armR: i % 3 ? 0.3 : 2.2 }) });
    stell(chef, P(8.2, 0, 8.4), 0.2, { ges: "begeistert", armL: 2.4, armR: 2.4, handL: "offen", handR: "offen", huepf: 0.3 * Math.abs(Math.sin(t * 7)) });
    stell(arb, P(12.2, 0, 8.6), -0.2, { ges: "froh", armR: 1.5, handR: "daumen", armL: 0.4 });
    kamera.fahrt(anteil(t, Z[10], tb), P(10.4, 4.4, 24), P(10.2, 4.2, 22.8), P(10.2, 4.6, 3), P(10.2, 4.6, 3), 50); return; }
  stell(reichOhne, P(C.B.XK - 6, 0, -22.0), 0.3, { ges: "weinen", armL: 0.2, armR: 0.2 });
  kamera.fahrt(anteil(t, tb, E[10]), P(C.B.XK - 6.4, 4.4, -9.0), P(C.B.XK - 6.2, 4.2, -10.2), P(C.B.XK - 4.2, 3.2, -26), P(C.B.XK - 4.2, 3.2, -26), 46); });
// 11 Abends: unser Zug fährt über die Holzbrücke der Schlucht (Lücken sind wieder offen, die Nacht ist kühl)
sh(B.F.DAUER + 1, (t, q) => { cut(t, Z[11]); S.abend(); B.sonne(1.0, 0.22); const u = anteil(t, Z[11], B.F.DAUER), x = lerp(-34, 46, u), H = C.schlucht.H;
  fahre(zugA, gaesteA, x, 0, t, { y0: H + SY, basis: SP, holpern: 0, gast: () => ({ ges: "froh" }) });
  kamera.fahrt(u, SP(-24, 7, 74), SP(-14, 9, 68), SP(-6, 33, 0), SP(4, 35, 0), 52); });

// Platzhalter-Funktionen (unten definiert, damit die Einstellungen oben lesbar bleiben)
function SPUR_N() { return SC.SPUR; }
function legen(m, p, ry = 0, rx = 0, rz = 0) { m.visible = true; m.position.copy(p); m.rotation.set(rx, ry, rz, "YXZ"); return m; }

B.start({ eigeneAutos: true, untertitel: false, nach: () => { S.nach(); }, grund: (t) => { S.grund(t); Wt.boden.visible = false; zugA.visible = zugB.visible = false; SPAENE.visible = false; M.aus(); for (const o of [STUECK, SAEGE, SCHILD, THERMO, ZEITUNG]) o.visible = false; zugA.userData.lok.position.y = zugB.userData.lok.position.y = 0; C.B.knick(0); } });
