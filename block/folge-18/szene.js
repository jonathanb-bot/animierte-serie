// Folge 18 „Zeit anhalten“ – Art „Was wäre, wenn du …“ (3-Tage-Wechsel 15.12., Vorgabe taeglich/analyse/vorgabe-2026-12-17-was-waere-wenn.md).
// Hook: „Was wäre, wenn du die Zeit eine Woche lang anhalten könntest?“ – erstes Bild schon eingefroren (Menge mitten im Sprung, Vögel in der Luft,
// Wassertropfen stehen über dem Brunnen), nur ich laufe. Geständnis mit Bild: ich schnipse, alles bleibt stehen.
// Eskalation mit Tag-Zähler: Eisdiele leer (100 Kugeln) → Papa mitten im Niesen bekommt eine Propellermütze → 30 Einsen für die Klasse →
// 10.000 Ballons über der Stadt. Offene Frage: Opas Teetasse ist leer. Wendung: in der erstarrten Menge dreht sich ein Kopf – Opa (hält die Zeit
// seit 50 Jahren an, 10 h am Tag, ist in Wahrheit erst 60). Ich schnipse zurück, die Welt rätselt (Fernsehen). Letztes Bild: Papa mit grauen Haaren
// (die ganze Folge über grau – Hinweis), hebt die Hand zum Schnipsen, „?“.
// Neue Elemente (Bibliothek): O.ballonfeld, O.eistropfen, STUBE.tee/STUBE.tasse (leere Tasse). Realistisch (#46/#49): Menge nur auf freiem Pflaster.
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, licht, kamera, Fg, Al, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
const EN = { wäre: "what", anhalten: "stop", ausprobiert: "tried", schnipsen: "snap", alles: "everything", stehen: "stops", autos: "cars", vögel: "birds",
  wasserstrahl: "water", brunnen: "fountain", nur: "only", bewege: "move", eins: "one", eisdiele: "cream", hundert: "hundred", gratis: "free",
  zwei: "two", niest: "sneeze", propellermütze: "propeller", drei: "three", mathearbeit: "math", klasse: "class", dreißig: "thirty",
  vier: "four", zehntausend: "ten", ballons: "balloons", allein: "myself", fünf: "five", teetasse: "teacup", leer: "empty", voll: "full",
  sechs: "six", kopf: "head", opa: "grandpa", auch: "too", fünfzig: "fifty", zehn: "ten", mittagsschlaf: "nap", achtzig: "eighty", sechzig: "sixty",
  älter: "older", siebten: "seven", schnipse: "snap", weiter: "going", fernsehen: "news", nichts: "nowhere", welt: "world", rätselt: "puzzled",
  grinst: "grins", papa: "dad", haare: "hair", graue: "gray", zehntausend14: "ten", ballons14: "balloons", opa15: "grandpa" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en }), einheit: "", farbe }; };
const plus = (de, en, t0, farbe = "gruen") => { Z_.plus = { text: B.T({ de, en }), t0, farbe }; };
const tagK = (n) => karte("TAG " + n, "DAY " + n, "gelb");
const GRUEN = "#4ef07a", ROT = "#ff4a4a", GOLD = "#ffd23a";
const FONT = (px) => `900 ${px}px 'Inter Display', Inter, sans-serif`;

const S = { struktur: true };
const ICH = { haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", schuhe: "#e8e8e8", kapuze: true, haare: "#5a3418", frisur: "strubbel", skala: 0.78, ...S };
const ich = Fg.figur(ICH);
const PAPA = { haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#a9a9a6", frisur: "kurz", skala: 1.1, ...S };   // graue Haare (Hinweis auf den Schluss)
const papa = Fg.figur(PAPA), papaP = Fg.figur({ ...PAPA, propeller: true });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S });
const eisfrau = Fg.figur({ haut: "#c88a5a", hemd: "#f4a8c8", hose: "#3a3a5a", haare: "#2a1a10", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "streifen" } });
const lehrer = Fg.figur({ haut: "#e8b890", hemd: "#f4f4f4", jacke: "#2ab0a0", hose: "#c8a878", haare: "#6a4a2a", brille: true, skala: 1.05, ...S });
const kinder = [{ hemd: "#e84a5a", haare: "#2a1a10", frisur: "zopf", haut: "#c88a5a" }, { hemd: "#4ab84a", haare: "#e8c070", frisur: "kurz", haut: "#f0c8a0" },
  { hemd: "#8a5ae8", haare: "#3a2414", frisur: "strubbel", haut: "#a86a40" }].map(o => Fg.figur({ ...o, hose: "#2a3a5a", skala: 0.78, ...S }));
const ALLE_F = [ich, papa, papaP, opa, eisfrau, lehrer, ...kinder];

const DP = Al.BUNTDORF.pos;
const loc = (R, x, y, z) => V(R.g.position.x + x, y, R.g.position.z + z);
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const innen = (st = 0.6, farbe = "#ffe8d0") => licht(st, farbe, 0.4, "#f0d0ff");
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;
const kopfZiel = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
const redet = (t, ges = "froh") => (Fg.mund(t) === "reden" ? "reden" : ges);
const nahBei = (p, r) => (x, z) => Math.hypot(x - p.x, z - p.z) < r;
// Sichtlinie Kamera → Ziel freihalten (Menge): Punkt näher als r an der Strecke (waagerecht)
const sicht = (a, b, r = 2.6) => (x, z) => { const dx = b.x - a.x, dz = b.z - a.z, L2 = dx * dx + dz * dz; const u = Math.max(0, Math.min(1, ((x - a.x) * dx + (z - a.z) * dz) / L2)); return Math.hypot(x - a.x - u * dx, z - a.z - u * dz) < r; };
const oder = (...f) => (x, z) => f.some(g => g && g(x, z));

// ---- Weltzeit: läuft bis zum Schnipsen (Zeile 1), steht bis zum Zurückschnipsen (Zeile 13), läuft dann weiter ----
const T_STOP = () => wz("alles", 1) - 0.1, T_LOS = () => wz("schnipse", 13) + 0.15;
const wt = (t) => (t < T_STOP() ? t : t < T_LOS() ? T_STOP() : T_STOP() + (t - T_LOS()));
const laeuft = (t) => t < T_STOP() || t >= T_LOS();

// ---- Dorfplatz (Bibliothek BUNTDORF), Menge nur auf freiem Pflaster (#49) ----
const ES = O.marktstand({ name: B.T({ de: "EIS", en: "ICE CREAM" }), markise: ["#ffffff", "#3aa8e8"], ware: "eis" }); ES.position.copy(DP(57, 0.28, 5)); ES.rotation.y = -Math.PI / 2; Wt.scene.add(ES);
const EISFRAU = DP(58.6, 0.28, 5), ICH_ES = DP(54.3, 0.28, 5.3);
const eisIch = O.eiswaffel({ kugeln: ["#f8c8d8", "#8a5a3a", "#fff2c8"] }), eisFrauW = O.eiswaffel({ kugeln: ["#9ae0a0", "#f0e060"] }); Wt.scene.add(eisIch); Wt.scene.add(eisFrauW);
const halten = (eis, f, rechts = true, dy = -0.2) => { f.updateMatrixWorld(true); eis.visible = true; const h = Fg.handPos(f, rechts); eis.position.set(h.x, h.y + dy, h.z); eis.rotation.set(0, 0, 0); };
const PL = (x, z) => { const p = DP(x, 0, z); return [p.x, p.z]; };
const [BRx, BRz] = PL(38, 0), BAEUME = [[20, -18], [56, -18], [20, 18], [56, 18]].map(([x, z]) => PL(x, z)), BAENKE = [[30, -14], [46, -14], [30, 14], [46, 14]].map(([x, z]) => PL(x, z));
const [P0x, P0z] = PL(14, -24), [P1x, P1z] = PL(62, 24), [ESx, ESz] = PL(57, 5);
const frei = (x, z) => !(Math.hypot(x - BRx, z - BRz) < 9.2 || BAEUME.some(([a, b]) => Math.hypot(x - a, z - b) < 2.8) || BAENKE.some(([a, b]) => Math.abs(x - a) < 2.6 && Math.abs(z - b) < 1.6)
  || x < P0x + 1.2 || x > P1x - 1.2 || z < P0z + 1.2 || z > P1z - 1.2 || (x > ESx - 5 && Math.abs(z - ESz) < 5));
const MC = DP(40, 0, 0);
// Menge: vor dem Schnipsen hüpfen/jubeln die Leute (Fest auf dem Platz), danach stehen sie mitten im Sprung still
const menge = (t, o = {}) => { const w = wt(t); Z_.menge = { dx: MC.x, dz: MC.z, armeHoch: (i) => (i % 3 === 0 ? 1 : 0), huepf: (i) => 0.55 * Math.max(0, Math.sin(w * 5.2 + i * 1.7)),
  ohne: (x, z) => !frei(x, z) || (o.ohne ? o.ohne(x, z) : false) }; };
// Brunnen: erstarrte Tropfen um den Strahl
const BR = Al.BUNTDORF.brunnen; const TROPFEN = O.eistropfen({ n: 160, radius: 1.85, hoehe: 6.6, boden: 4.35, saat: 9 }); BR.add(TROPFEN); TROPFEN.visible = false;
const brunnen = (t) => { TROPFEN.visible = true; TROPFEN.userData.setze(wt(t)); BR.userData.strahl.scale.set(1, 1 + (laeuft(t) ? 0.06 * Math.sin(t * 9) : 0), 1); };
// Vögel: fliegen im Kreis über dem Platz, erstarren mit offenen Flügeln
const VOEGEL = [0, 1, 2, 3, 4, 5].map(i => { const v = O.vogel({ farbe: ["#4ab8ff", "#ff8a3a", "#ffffff", "#ffd23a", "#4ab8ff", "#ffffff"][i], groesse: 1.0 }); Wt.scene.add(v); return v; });
const voegel = (t) => { const w = wt(t); VOEGEL.forEach((v, i) => { v.visible = true; const a = w * 0.35 + i * 1.05, r = 5 + (i % 3) * 2.2;
  const p = DP(38 + Math.cos(a) * r, 9.0 + (i % 3) * 1.5 + 0.4 * Math.sin(w * 2 + i), 7 + Math.sin(a) * r * 0.8); v.position.copy(p); v.rotation.set(0, -a, 0.25);
  const f = 0.9 * Math.sin(w * 14 + i); v.userData.fluegelL.rotation.z = -0.2 - f; v.userData.fluegelR.rotation.z = 0.2 + f; }); };
// Auto auf der Hauptstraße (fährt, erstarrt mitten in der Fahrt, fährt weiter)
const AUTO = O.sportwagen({ farbe: "#e84a4a", groesse: 1.25 }); Wt.scene.add(AUTO);
const auto = (t) => { AUTO.visible = true; const z = 18 + 7 * (T_STOP() - wt(t)); AUTO.position.copy(DP(-2.6, 0.05, z)); AUTO.rotation.set(0, Math.PI, 0); };
// Ballon-Meer über der Stadt (10.000 sehen aus der Luft aus wie ein Teppich)
const BALL = O.ballonfeld({ n: 2600, breite: 170, tiefe: 240, y0: 9, y1: 75, saat: 18, groesse: 1.1 }); BALL.position.copy(DP(30, 0, 0)); Wt.scene.add(BALL); BALL.visible = false;
const ballons = (t) => { BALL.visible = true; BALL.userData.setze(laeuft(t) && t > T_STOP() ? t - T_LOS() : 0); };
const platz = (t, o = {}) => { tag(); menge(t, o); brunnen(t); voegel(t); auto(t); if (o.ballons) ballons(t); };
const laufen = (t, ges = "froh", extra = {}) => ({ lauf: 1, phase: t * 7, ges, armL: 0.35, armR: 0.35, ...extra });

// Orte auf dem Platz
const ICH_P0 = DP(38, 0.28, 12.6), ICH_P1 = DP(38, 0.28, 16.4);      // ich laufe vom Brunnen zwischen den Bänken nach vorn (+z)
const ICH_S = DP(38.4, 0.28, 15.6), KAM_S0 = DP(39.4, 4.3, 22.6), KAM_S1 = DP(39.1, 4.4, 21.7), ZIEL_S = DP(38, 4.6, 6);   // Schnipsen: vorn, Brunnen + Menge dahinter
const OPA_P = DP(31.5, 0.28, -11.2), ICH_OPA = DP(33.6, 0.28, -9.4);   // Opa in der Menge, ich vor ihm
const ohneOpa = (x, z) => nahBei(OPA_P, 3.2)(x, z) || nahBei(ICH_OPA, 3.2)(x, z);

// ---- Innenräume ----
const R_K = Al.KUECHE, R_S = Al.STUBE, KL = Al.KLASSE;
const STEH_K = loc(R_K, -1.0, 0, 2.8), ICH_K = loc(R_K, -2.9, 0, 1.9);
const kueche = (st = 9) => { Al.raumlicht(R_K, st); R_K.schale.visible = false; };
const stube = (farbe = "#fff0d8", st = 7) => { Al.raumlicht(R_S, st, farbe); };
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.9, px: 1024 }); Wt.scene.add(tvBild);
const OPA_SOFA = loc(R_S, 0.6, -0.05, -3.4);
const TV = () => { R_S.tv.updateMatrixWorld(true); tvBild.position.copy(R_S.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R_S.tv.getWorldQuaternion(new B.THREE.Quaternion())); tvBild.visible = true;
  tvBild.userData.zeichne((x, w, h) => {
    const hg = x.createLinearGradient(0, 0, 0, h); hg.addColorStop(0, "#5ab4f0"); hg.addColorStop(1, "#bfe4ff"); x.fillStyle = hg; x.fillRect(0, 0, w, h);
    const F = ["#ff4a5a", "#ffd23a", "#4ab8ff", "#5ad85a", "#c85aff", "#ff8a3a", "#ff7ac8", "#ffffff"]; let s = 7; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
    for (let i = 0; i < 140; i++) { const bx = r() * w, by = r() * h * 0.72, br = h * (0.025 + r() * 0.02); x.strokeStyle = "rgba(255,255,255,0.7)"; x.lineWidth = 2; x.beginPath(); x.moveTo(bx, by + br * 1.2); x.lineTo(bx, by + br * 3); x.stroke();
      x.fillStyle = F[i % F.length]; x.beginPath(); x.ellipse(bx, by, br, br * 1.2, 0, 0, 7); x.fill(); }
    x.fillStyle = "#c82a2a"; x.fillRect(0, h * 0.76, w, h * 0.24); x.fillStyle = "#ffffff"; let px = Math.round(h * 0.1); x.font = FONT(px); x.textAlign = "center"; x.textBaseline = "middle";
    const a = B.T({ de: "10.000 BALLONS AUS DEM NICHTS", en: "10,000 BALLOONS OUT OF NOWHERE" }); while (x.measureText(a).width > w * 0.93) { px -= 3; x.font = FONT(px); } x.fillText(a, w / 2, h * 0.88);
    x.fillStyle = "#ffffff"; x.fillRect(w * 0.03, h * 0.05, w * 0.16, h * 0.1); x.fillStyle = "#c82a2a"; x.font = FONT(Math.round(h * 0.07)); x.fillText("LIVE", w * 0.11, h * 0.1 + 2); }, "tv18" + B.SPRACHE); };
// Klasse: Lehrer an der Tafel (Kreide steht in der Luft), drei Kinder erstarrt, ich mit dem Stapel
const PLK = KL.plaetze[4], ICH_KL = loc(KL, 2.1, 0, 0.4), KAM_KL = loc(KL, 3.4, 4.7, 6.0);
const STAPEL = O.papierstapel({ n: 30, titel: B.T({ de: "MATHE", en: "MATH" }), saat: 8 }); Wt.scene.add(STAPEL);
const ARB = O.klassenarbeit(); Wt.scene.add(ARB);
const KREIDE = new B.THREE.Mesh(new B.THREE.CylinderGeometry(0.06, 0.06, 0.42, 10), new B.THREE.MeshStandardMaterial({ color: "#f8f8f4", roughness: 0.9 })); Wt.scene.add(KREIDE);
const blattHoch = (f, kam, dy = 0.3) => { f.updateMatrixWorld(true); const a = Fg.handPos(f, true), b = Fg.handPos(f, false); const m = a.clone().add(b).multiplyScalar(0.5); m.y += dy;
  ARB.visible = true; ARB.position.copy(m); ARB.lookAt(kam.x, m.y, kam.z); };

// =================== Einstellungen ===================
// 0 Hook: eingefrorener Platz – Menge mitten im Sprung, Vögel stehen in der Luft, Tropfen über dem Brunnen; nur ich laufe auf die Kamera zu
const SICHT_S = oder(sicht(DP(39.8, 0, 23.4), DP(38, 0, 11), 3.0), (x, z) => z > DP(0, 0, 18.2).z);
sh(E[0] + 0.1, (t, q) => { platz(T_STOP() + 1, { ohne: SICHT_S });   // Welt schon erstarrt (Weltzeit = Schnips-Moment)
  const p = ICH_P0.clone().lerp(ICH_P1, q); stellen(ich, p, 0, laufen(t, t > wz("anhalten", 0) - 0.3 ? "lachen" : "staunen"));
  if (t > wz("anhalten", 0) - 0.2) karte("ZEIT: STOPP", "TIME: STOPPED", "gelb");
  kamera.fahrt(q, DP(39.8, 5.2, 23.4), DP(39.3, 4.7, 22.2), DP(38, 5.0, 6), DP(38, 4.6, 9), 62); tagLicht(); });
// 1 Geständnis: gestern – Fest auf dem Platz, alle hüpfen, ich schnipse (Arm hoch) → alles bleibt stehen
sh(E[1] + 0.06, (t, q) => { platz(t, { ohne: SICHT_S }); const ts = wz("schnipsen", 1) - 0.25;
  const arm = kl((t - ts) / 0.25); stellen(ich, ICH_S, zu(ICH_S, KAM_S0) - 0.25, { ges: t > T_STOP() ? "staunen" : "froh", armR: 0.35 + 2.3 * arm, armRz: -0.15, armL: 0.35 });
  if (t > ts + 0.15) plus("SCHNIPS!", "SNAP!", ts + 0.15, "gelb");
  if (t > T_STOP()) karte("ZEIT: STOPP", "TIME: STOPPED", "gelb");
  kamera.fahrt(q, KAM_S0, KAM_S1, ZIEL_S, ZIEL_S, 62); tagLicht(); wisch(t, 1); });
// 2 Autos (rotes Auto mitten auf der Straße), Vögel (in der Luft), Wasserstrahl (Tropfen stehen) – nur ich bewege mich
sh(E[2] + 0.06, (t, q) => { platz(t, { ohne: SICHT_S }); const tv = wz("vögel", 2) - 0.15, tw = wz("wasserstrahl", 2) - 0.15, tn = wz("nur", 2) - 0.1;
  if (t < tv) { const u = kl((t - Z[2]) / (tv - Z[2])); stellen(ich, DP(1.6, 0.05, 11 + 2.2 * u), 0, laufen(t, "staunen"));
    kamera.fahrt(u, DP(4.6, 3.6, 2.2), DP(4.2, 3.4, 3.4), DP(-1.2, 2.4, 16), DP(-1.0, 2.4, 16.5), 60); }
  else if (t < tw) { stellen(ich, ICH_P0, Math.PI + 0.3, { ges: "staunen", kopfNeig: -0.3, armL: 0.35, armR: 0.35 });
    kamera.fahrt(kl((t - tv) / (tw - tv)), DP(41.5, 3.2, 17.5), DP(41.0, 3.6, 17.0), DP(38, 9.5, 4), DP(37.5, 10.8, 2), 62); }
  else if (t < tn) { const b = DP(38, 6.5, 0); kamera.fahrt(kl((t - tw) / (tn - tw)), DP(42.6, 8.6, 4.6), DP(41.8, 8.1, 3.8), b, b, 50); }
  else { const u = kl((t - tn) / (E[2] + 0.06 - tn)); const p = ICH_P0.clone().lerp(ICH_P1, u); stellen(ich, p, 0, laufen(t, "lachen"));
    kamera.fahrt(u, DP(39.6, 4.4, 22.6), DP(39.3, 4.2, 22.0), DP(38, 3.0, 10), DP(38, 3.0, 12), 56); }
  tagLicht(); wisch(t, 2); wisch(t, 2, tv - Z[2] + 0.06); wisch(t, 2, tw - Z[2] + 0.06); wisch(t, 2, tn - Z[2] + 0.06); });
// 3 Tag eins: Eisstand – die Verkäuferin erstarrt mit der Waffel in der Hand, ich esse den Stand leer (Eis in der Hand)
sh(E[3] + 0.06, (t, q) => { platz(t); tagK(1); const th = wz("hundert", 3);
  stellen(eisfrau, EISFRAU, -Math.PI / 2, { ges: "froh", armR: 1.5, armRz: 0 }); halten(eisFrauW, eisfrau, true);
  stellen(ich, ICH_ES, Math.PI / 2 - 1.0, { ges: t > th - 0.3 ? "lachen" : "froh", armR: 1.4, armRz: -0.1, armL: 0.35 }); halten(eisIch, ich, true, -0.2);
  if (t > th - 0.3) plus("100 KUGELN", "100 SCOOPS", th - 0.3);
  const m = kopfZiel(ich, -0.4).lerp(kopfZiel(eisfrau), 0.35); kamera.fahrt(q, DP(52.2, 4.4, 11.8), DP(52.6, 4.3, 11.0), m, m, 54); tagLicht(); wisch(t, 3); });
// 4 Tag zwei: Papa erstarrt mitten im Niesen (Küche), ich setze ihm eine Propellermütze auf
sh(E[4] + 0.06, (t, q) => { kueche(); tagK(2); const tp = wz("propellermütze", 4) - 0.1; const P = t > tp ? papaP : papa;
  stellen(P, STEH_K, zu(STEH_K, loc(R_K, -1.2, 0, -1.6)), { ges: "kneifen", kopfNeig: -0.28, armL: 0.9, armR: 0.9, armLz: 0.45, armRz: -0.45 });
  stellen(ich, ICH_K, zu(ICH_K, STEH_K), { ges: t > tp ? "lachen" : "froh", armL: 2.4, armR: 2.4, armLz: 0.1, armRz: -0.1 });
  plus("HAAA…TSCHI", "AAAH…CHOO", Z[4] + 0.2, "gelb"); if (t > tp) Z_.plus = { text: B.T({ de: "HAAA…TSCHI", en: "AAAH…CHOO" }), t0: t - 0.6, farbe: "gelb" };
  const k = kopfZiel(P, -0.9).lerp(kopfZiel(ich), 0.4); kamera.fahrt(q, loc(R_K, 2.4, 4.8, -2.6), loc(R_K, 2.0, 4.6, -2.0), k, k, 56); innen(); wisch(t, 4); });
// 5 Tag drei: Klasse erstarrt (Lehrer schreibt, Kreide in der Luft, Kinder mitten im Gähnen/Melden), ich mit 30 Arbeiten – alle mit Eins
sh(E[5] + 0.06, (t, q) => { Al.raumlicht(KL); tagK(3); const td = wz("dreißig", 5);
  Al.schreibe(KL.tafel, [B.T({ de: "2 + 2 =", en: "2 + 2 =" })], { kreide: true, font: "700 110px 'Inter Display', sans-serif" });
  const LP = loc(KL, 1.6, 0, -5.4); stellen(lehrer, LP, Math.PI, { ges: "ernst", armR: 2.2, armRz: 0.25, armL: 0.35 });
  lehrer.updateMatrixWorld(true); const h = Fg.handPos(lehrer, true); KREIDE.visible = true; KREIDE.position.set(h.x + 0.3, h.y + 0.5, h.z - 0.3); KREIDE.rotation.set(0.6, 0, 0.9);
  [0, 2, 6].forEach((pi, k) => { const pl = KL.plaetze[pi]; stellen(kinder[k], V(pl.x, -0.05, pl.z - 0.2), Math.PI, { sitz: 1, ges: ["schlaf", "idee", "muede"][k], armR: k === 1 ? 2.6 : 0.6, armL: 0.6 }); });
  stellen(ich, ICH_KL, zu(ICH_KL, KAM_KL), { ges: t > td - 0.3 ? "lachen" : "froh", armL: 0.95, armR: 0.95, armLz: 0.15, armRz: -0.15 });
  const KAM = KAM_KL;
  ARB.userData.setze(B.T({ de: "MATHE", en: "MATH" }), EN_ ? "A" : "1"); blattHoch(ich, KAM, 0.15);
  STAPEL.visible = true; STAPEL.position.copy(loc(KL, 0.7, 1.95, -1.3)); STAPEL.rotation.set(0, 0.3, 0);
  if (t > td - 0.3) plus("30 EINSEN", "30 A'S", td - 0.3);
  kamera.fahrt(q, KAM.clone().add(V(0.3, 0.2, 0.5)), KAM, loc(KL, 1.0, 3.2, -2.4), loc(KL, 1.0, 3.2, -2.8), 62); licht(0.7, "#fff4e0", 0.4, "#e0f0ff"); wisch(t, 5); });
// 6 Tag vier: 10.000 Ballons über der Stadt – von unten (ich schaue hoch) in die Luft
sh(E[6] + 0.06, (t, q) => { platz(t, { ballons: true, ohne: SICHT_S }); tagK(4); const tz = wz("zehntausend", 6);
  stellen(ich, ICH_P1, Math.PI + 0.5, { ges: "lachen", kopfNeig: -0.35, armL: 2.6, armR: 2.6, armLz: 0.2, armRz: -0.2 });
  if (t > tz - 0.3) plus("10.000 BALLONS", "10,000 BALLOONS", tz - 0.3);
  const u = B.easeIO(q); kamera.fahrt(q, DP(39.6, 3.6, 22.6), DP(52, 52, 23.5), DP(38, 8.5, 8), DP(36, 14, -10), 62 + 4 * u); tagLicht(); wisch(t, 6); });
// 7 Tag fünf: Opa erstarrt auf dem Sofa – aber seine Teetasse ist leer (gestern war sie voll)
sh(E[7] + 0.06, (t, q) => { stube(); tagK(5); const tl = wz("leer", 7), tv = wz("voll", 7);
  R_S.tee.visible = false; stellen(opa, OPA_SOFA, 0, { sitz: 1, ges: "ernst", armL: 0.35, armR: 0.35 });
  if (t > tl - 0.3) plus("LEER?!", "EMPTY?!", tl - 0.3, "rot"); if (t > tv - 0.3) karte("GESTERN: VOLL", "YESTERDAY: FULL", "gelb");
  R_S.tasse.updateMatrixWorld(true); const tz = R_S.tasse.getWorldPosition(V(0, 0, 0)); const k = kopfZiel(opa, -0.6);
  const ziel0 = k.clone().lerp(tz, 0.5), ziel1 = tz.clone().add(V(0, 0.2, 0));
  kamera.fahrt(q, tz.clone().add(V(-1.6, 3.2, 5.4)), tz.clone().add(V(-0.5, 1.4, 2.0)), ziel0, ziel1, 52); innen(0.6); Z_.vignette = 0.5; wisch(t, 7); });
// 8 Tag sechs: erstarrte Menge – mitten darin dreht sich ein Kopf zu mir. Es ist Opa!
sh(E[8] + 0.06, (t, q) => { platz(t, { ballons: true, ohne: ohneOpa }); tagK(6); const tk = wz("kopf", 8), to = wz("opa", 8);
  const dreh = kl((t - tk + 0.4) / 0.5); stellen(opa, OPA_P, zu(OPA_P, ICH_OPA) - 1.2, { ges: t > to - 0.2 ? "froh" : "ernst", kopfDreh: 1.2 * dreh, armL: 0.35, armR: 0.35 });
  stellen(ich, ICH_OPA, zu(ICH_OPA, OPA_P), { ges: t > to - 0.3 ? "staunen" : "ernst", armL: 0.35, armR: 0.35 });
  if (t > to - 0.2) karte("OPA?!", "GRANDPA?!", "gelb");
  const k = kopfZiel(opa, -0.5), d = ICH_OPA.clone().sub(OPA_P).setY(0).normalize(), s = V(-d.z, 0, d.x);
  kamera.fahrt(q, ICH_OPA.clone().add(d.clone().multiplyScalar(4.0)).add(s.clone().multiplyScalar(2.4)).add(V(0, 4.4, 0)), ICH_OPA.clone().add(d.clone().multiplyScalar(3.2)).add(s.clone().multiplyScalar(2.1)).add(V(0, 4.3, 0)), k, k, 46); tagLicht(); wisch(t, 8); });
// 9–12 Opa erzählt (Nahaufnahmen in der erstarrten Menge)
const opaNah = (t, q, i, ges = "froh", o = {}) => { platz(t, { ballons: true, ohne: ohneOpa }); tagK(6);
  stellen(opa, OPA_P, zu(OPA_P, ICH_OPA), { ges: redet(t, ges), armL: 0.35, armR: o.armR ?? 0.35, armRz: -0.1 });
  stellen(ich, ICH_OPA, zu(ICH_OPA, OPA_P), { ges: o.ichGes ?? "staunen", armL: 0.35, armR: 0.35 });
  const k = kopfZiel(opa, o.dy ?? -0.5), d = ICH_OPA.clone().sub(OPA_P).setY(0).normalize(), s = V(-d.z, 0, d.x);
  kamera.fahrt(q, k.clone().add(d.clone().multiplyScalar(o.ab ?? 5.4)).add(s.clone().multiplyScalar(1.8)).add(V(0, 0.4, 0)), k.clone().add(d.clone().multiplyScalar((o.ab ?? 5.4) - 0.6)).add(s.clone().multiplyScalar(1.6)).add(V(0, 0.35, 0)), k, k, o.fov ?? 46);
  tagLicht(); wisch(t, i); };
sh(E[9] + 0.06, (t, q) => { opaNah(t, q, 9, "froh"); if (t > wz("fünfzig", 9) - 0.3) karte("50 JAHRE", "50 YEARS", "gelb"); });
sh(E[10] + 0.06, (t, q) => { opaNah(t, q, 10, "lachen", { armR: 1.3 }); if (t > wz("zehn", 10) - 0.3) karte("10 STUNDEN / TAG", "10 HOURS A DAY", "gelb");
  if (t > wz("mittagsschlaf", 10) - 0.3) plus("ZZZ…", "ZZZ…", wz("mittagsschlaf", 10) - 0.3, "gelb"); });
sh(E[11] + 0.06, (t, q) => { opaNah(t, q, 11, "ernst", { ab: 7.6, fov: 52, dy: 0.3 }); Z_.zaehler = null; const ts = wz("sechzig", 11);
  Al.kopfzahl(opa, t > ts - 0.3 ? "60" : "80", { farbe: t > ts - 0.3 ? GRUEN : ROT, groesse: 0.7, hoehe: 1.9 }); });
const M12 = OPA_P.clone().lerp(ICH_OPA, 0.5), S12 = (() => { const d = ICH_OPA.clone().sub(OPA_P).setY(0).normalize(); return M12.clone().add(V(-d.z, 0, d.x).multiplyScalar(-11.6)); })();
sh(E[12] + 0.06, (t, q) => { platz(t, { ballons: true, ohne: oder(ohneOpa, sicht(S12, M12, 2.8)) }); tagK(6);
  stellen(opa, OPA_P, zu(OPA_P, ICH_OPA), { ges: redet(t, "ernst"), armL: 0.35, armR: 1.1, armRz: -0.1 });
  stellen(ich, ICH_OPA, zu(ICH_OPA, OPA_P), { ges: t > wz("älter", 12) - 0.3 ? "angst" : "staunen", armL: 0.35, armR: 0.35 });
  if (t > wz("älter", 12) - 0.3) { karte("ICH: +1 WOCHE", "ME: +1 WEEK", "rot"); Al.kopfzahl(opa, B.T({ de: "+20 J.", en: "+20 YRS" }), { farbe: ROT, groesse: 0.6, hoehe: 2.2 }); }
  const m = kopfZiel(opa, -0.6).lerp(kopfZiel(ich, -0.3), 0.5), d = ICH_OPA.clone().sub(OPA_P).setY(0).normalize(), s = V(-d.z, 0, d.x);
  kamera.fahrt(q, m.clone().add(s.clone().multiplyScalar(-11.6)).add(V(0, 1.6, 0)), m.clone().add(s.clone().multiplyScalar(-10.8)).add(V(0, 1.5, 0)), m.clone().add(V(0, 0.6, 0)), m.clone().add(V(0, 0.6, 0)), 54); tagLicht(); Z_.vignette = 0.5; wisch(t, 12); });
// 13 Am siebten Tag schnipse ich zurück – die Welt läuft weiter (Menge springt weiter, Ballons steigen, Vögel fliegen)
sh(E[13] + 0.06, (t, q) => { platz(t, { ballons: true, ohne: SICHT_S }); const ts = wz("schnipse", 13) - 0.25;
  if (t < T_LOS()) tagK(7); else karte("ZEIT LÄUFT", "TIME: ON", "gruen");
  const arm = kl((t - ts) / 0.25); stellen(ich, ICH_S, zu(ICH_S, KAM_S0) - 0.25, { ges: t > T_LOS() ? "lachen" : "ernst", armR: 0.35 + 2.3 * arm, armRz: -0.15, armL: 0.35 });
  if (t > ts + 0.15) plus("SCHNIPS!", "SNAP!", ts + 0.15, "gelb");
  kamera.fahrt(q, KAM_S0, DP(40, 10.5, 23.2), ZIEL_S, DP(38, 10, 2), 62); tagLicht(); wisch(t, 13); });
// 14 Im Fernsehen: 10.000 Ballons aus dem Nichts – die ganze Welt rätselt
sh(E[14] + 0.06, (t, q) => { stube(); TV(); R_S.tee.visible = true;
  if (t > wz("welt", 14) - 0.3) karte("WELTWEIT", "WORLDWIDE", "gelb");
  kamera.fahrt(q, loc(R_S, -3.6, 4.2, 1.0), loc(R_S, -2.6, 4.0, 1.0), loc(R_S, 6.6, 3.1, 1.0), loc(R_S, 6.6, 3.1, 1.0), 50); innen(0.6); wisch(t, 14); });
// 15 Nur Opa grinst mich an (Platz, Menge bewegt sich wieder)
sh(E[15] + 0.06, (t, q) => { platz(t, { ballons: true, ohne: ohneOpa });
  stellen(opa, OPA_P, zu(OPA_P, ICH_OPA), { ges: "lachen", kopfNeig: 0.1, armL: 0.35, armR: 0.35 });
  stellen(ich, ICH_OPA, zu(ICH_OPA, OPA_P), { ges: "staunen", armL: 0.35, armR: 0.35 });
  const k = kopfZiel(opa, -0.5), d = ICH_OPA.clone().sub(OPA_P).setY(0).normalize(), s = V(-d.z, 0, d.x);
  kamera.fahrt(q, k.clone().add(d.clone().multiplyScalar(4.8)).add(s.clone().multiplyScalar(1.4)).add(V(0, 0.3, 0)), k.clone().add(d.clone().multiplyScalar(4.2)).add(s.clone().multiplyScalar(1.2)).add(V(0, 0.3, 0)), k, k, 44); tagLicht(); wisch(t, 15); });
// 16 Opa: „Und was glaubst du, warum dein Papa schon graue Haare hat?“ – bei „Papa“ Schnitt: Papa in der Küche hebt die Hand zum Schnipsen
sh(DAUER + 1, (t, q) => { const tp = wz("papa", 16) - 0.15;
  if (t < tp) { opaNah(t, kl((t - Z[16]) / (tp - Z[16])), 16, "froh", { ab: 4.8, fov: 44 }); Z_.zaehler = null; return; }
  kueche(); const arm = kl((t - wz("haare", 16) + 0.2) / 0.3);
  stellen(papa, STEH_K, zu(STEH_K, loc(R_K, -1.2, 0, -1.6)), { ges: t > wz("haare", 16) ? "froh" : "ernst", armR: 0.35 + 2.3 * arm, armRz: -0.55 * arm, armL: 0.35 });
  if (t > wz("haare", 16) + 0.2) Al.kopfzahl(papa, "?", { farbe: GOLD, groesse: 0.9, hoehe: 2.3 });
  const k = kopfZiel(papa, -0.2); kamera.fahrt(kl((t - tp) / (DAUER - tp)), loc(R_K, -0.6, 4.4, -4.2), loc(R_K, -0.7, 4.3, -3.4), k.clone().add(V(0.5, -0.5, 0)), k.clone().add(V(0.5, -0.5, 0)), 60); innen(); Z_.vignette = 0.5;
  Wt.grade.uniforms.uWisch.value = B.wisch(t, tp + 0.06); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [eisIch, eisFrauW, tvBild, STAPEL, ARB, KREIDE, AUTO, BALL, TROPFEN, ...VOEGEL].forEach(o => o.visible = false);
  R_S.tee.visible = true; BR.userData.strahl.scale.set(1, 1, 1); } });
