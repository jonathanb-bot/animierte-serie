// Folge 07 „Handy-Zentimeter“ – eigenständige Folge (#45, #47, #48): In meiner Stadt kostet dich jede Stunde am Handy zehn Zentimeter.
// Offene Frage: Warum ist Opa plötzlich der wichtigste Mensch der Stadt? Eskalation: ich (Minecraft, kleiner als der Küchentisch) →
// Mama (Rezept) / Papa (Fußball, kleiner als der Hund) → ganze Stadt schrumpft live, keiner größer als ein Hydrant, Bus-Stufe →
// Präsident auf dem Rednerpult, acht Milliarden Menschen. Auflösung: Opa hatte nie ein Handy – der Riese der Stadt, trägt die Familie,
// wird Bürgermeister. Twist: Wir schenken ihm sein erstes Handy, zwölf Stunden später sind wir endlich wieder alle gleich groß.
// Neue Elemente (Bibliothek): Z_.menge.groesse (geschrumpfte Menge), O.smartphone (mehrere Handys gleichzeitig), Figuren live schrumpfen (gr).
// Realistisch (#46/#49): alle stehen auf Boden, Schultern, Hand, Pult oder Sitzfläche; niemand steckt in Möbeln, Brunnen, Bäumen.
import * as B from "../folge.js";
import * as O from "../objekte.js";
import { LOGO } from "../logos.js";
const { V, sh, licht, kamera, blick, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
// Englische Fassung: deutsche Stichwörter → englische Wörter derselben Zeile
const EN = { zehn: "ten", stunden: "hours", minecraft: "minecraft", küchentisch: "table", opa: "grandpa", zack: "boom", fußball: "soccer", hund: "dog",
  schlimm: "bad", handy: "phones", woche: "week", hydrant: "hydrant", stufe: "step", rednerpult: "podium", milliarden: "billion", einer: "one",
  schultern: "shoulders", bürgermeister: "mayor", geburtstag: "birthday", später: "later", groß: "size", nie: "never" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ein = (t, t0, d = 0.3) => B.ease((t - t0) / d);
// Englisch bleibt metrisch, weil die Stimme „ten centimeters“ sagt (nur Dezimalpunkt statt Komma)
const GROSS = (cm) => cm >= 100 ? (cm / 100).toFixed(2).replace(".", EN_ ? "." : ",") + " m" : cm + " cm";

const S = { struktur: true };
const ich = Fg.figur({ haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", haare: "#5a3418", frisur: "strubbel", kapuze: true, skala: 0.78, schuhe: "#e8e8e8", ...S });
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const OPA = { haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S };
const opa = Fg.figur(OPA);
const opaBM = Fg.figur({ ...OPA, kragen: "#c82a3a", goldkette: true });   // Bürgermeister-Opa (gleiche Figur mit Amtskette)
const praesident = Fg.figur({ haut: "#e8c0a0", hemd: "#f4f4f4", jacke: "#1e2436", hose: "#1e2436", haare: "#c8c8c8", frisur: "kurz", skala: 1.1, ...S });
const LEUTE = [
  Fg.figur({ haut: "#c88a5a", hemd: "#5a8a3a", hose: "#3a3a48", haare: "#2a1a10", frisur: "kurz", skala: 1.05, ...S, muster: { hemd: "streifen" } }),
  Fg.figur({ haut: "#f2cfa8", hemd: "#c83a3a", hose: "#2a3a5a", haare: "#c8a050", frisur: "zopf", skala: 1.0, ...S }),
  Fg.figur({ haut: "#9a6038", hemd: "#8a4ac8", hose: "#1a1a22", haare: "#1a1a1a", frisur: "kurz", skala: 1.0, ...S }),
  Fg.figur({ haut: "#e0a878", hemd: "#e8c040", hose: "#3a3a3a", haare: "#5a3a1a", frisur: "dutt", skala: 0.95, ...S }),
];
const ALLE_F = [ich, mama, papa, opa, opaBM, praesident, ...LEUTE];
// Größe live ändern: k = Anteil der normalen Größe (Füße bleiben am Boden). Im grund() wieder auf 1.
const gr = (f, k) => f.scale.setScalar(0.9 * f.userData.skala * k);
// Endgröße „alle gleich groß“ (≈ 1,4 Welt-Einheiten): k je Figur
const KLEIN = { ich: 0.44, mama: 0.34, papa: 0.31, opa: 0.34 };

const DP = Al.BUNTDORF.pos;
const loc = (R, x, y, z) => V(R.g.position.x + x, y, R.g.position.z + z);
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const innen = (farbe = "#ffe8d0") => licht(0.7, farbe, 0.4, "#f0d0ff");
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;
const nahBei = (p, r) => (x, z) => Math.hypot(x - p.x, z - p.z) < r;
const kopfZiel = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
const hoehe = (f, text, farbe = "#4ef07a", o = {}) => Al.kopfzahl(f, text, { farbe, groesse: o.groesse ?? 0.75, hoehe: o.hoehe ?? 2.3 });
const ROT = "#ff4a4a", GRUEN = "#4ef07a", GOLD = "#ffd23a";
const minus10 = "−10 cm";

// ---- Handy-Bildschirme ----
const SEITE = {
  minecraft: [(x, w, h) => LOGO.minecraft(x, w, h), "minecraft"],
  rezept: [(x, w, h) => { x.fillStyle = "#fff6ec"; x.fillRect(0, 0, w, h); x.fillStyle = "#e85a3a"; x.fillRect(0, 0, w, 150); x.fillStyle = "#fff"; x.font = "900 64px 'Inter Display', sans-serif"; x.textAlign = "center"; x.fillText(B.T({ de: "REZEPTE", en: "RECIPES" }), w / 2, 100);
    for (let i = 0; i < 3; i++) { const y = 200 + i * 360; x.fillStyle = ["#f0b860", "#e8603a", "#8ac85a"][i]; x.beginPath(); x.roundRect(40, y, w - 80, 300, 30); x.fill(); x.fillStyle = "#fff"; x.font = "900 58px 'Inter Display', sans-serif";
      x.fillText(B.T([{ de: "KUCHEN", en: "CAKE" }, { de: "PIZZA", en: "PIZZA" }, { de: "SALAT", en: "SALAD" }][i]), w / 2, y + 170); } }, "rezept" + B.SPRACHE],
  fussball: [(x, w, h) => { x.fillStyle = "#2a8a3a"; x.fillRect(0, 0, w, h); for (let i = 0; i < 8; i++) { x.fillStyle = i % 2 ? "#2f9a42" : "#2a8a3a"; x.fillRect(0, i * h / 8, w, h / 8); }
    x.strokeStyle = "#fff"; x.lineWidth = 8; x.strokeRect(40, 40, w - 80, h - 80); x.beginPath(); x.moveTo(40, h / 2); x.lineTo(w - 40, h / 2); x.stroke(); x.beginPath(); x.arc(w / 2, h / 2, 90, 0, 7); x.stroke();
    x.fillStyle = "#111"; x.fillRect(0, 0, w, 110); x.fillStyle = "#fff"; x.font = "900 60px 'Inter Display', sans-serif"; x.textAlign = "center"; x.fillText("2 : 2   90+", w / 2, 78);
    x.fillStyle = "#fff"; x.beginPath(); x.arc(w * 0.62, h * 0.4, 22, 0, 7); x.fill(); }, "fussball"],
  hallo: [(x, w, h) => { const v = x.createLinearGradient(0, 0, 0, h); v.addColorStop(0, "#5ab0ff"); v.addColorStop(1, "#8a5ae8"); x.fillStyle = v; x.fillRect(0, 0, w, h);
    x.fillStyle = "#fff"; x.font = "900 96px 'Inter Display', sans-serif"; x.textAlign = "center"; x.fillText(B.T({ de: "HALLO", en: "HELLO" }), w / 2, h * 0.42); x.fillText(B.T({ de: "OPA!", en: "GRANDPA!" }), w / 2, h * 0.42 + 120); }, "hallo" + B.SPRACHE],
};
const zeige = (s) => Al.handySeite(...SEITE[s]);
// Smartphones für das Schlussbild (alle gleichzeitig, Al.handy gibt es nur einmal)
const PHONES = [0, 1, 2, 3].map(() => { const p = O.smartphone({ schirmBild: (x, w, h) => LOGO.minecraft(x, w, h) }); Wt.scene.add(p); return p; });
const phoneHalten = (p, f) => { const h = Fg.handPos(f, true, -1.95, 0.35), k = Fg.kopfPos(f), sk = f.scale.x * 1.15; p.visible = true; p.position.copy(h); p.scale.setScalar(sk); p.up.set(0, 1, 0); p.lookAt(k); p.translateZ(0.55 * sk); p.translateY(0.35 * sk); };
const HALTE = { armR: 1.45, armRz: -0.3, kopfNeig: 0.3 };

// ---- Requisiten ----
const hund = O.hund({ fell: "#c8864a", groesse: 1.0 }); Wt.scene.add(hund);
const hydrant = O.hydrant(); Wt.scene.add(hydrant);
const bus = O.bus({ farbe: "#f2c21a", text: B.T({ de: "LINIE 7", en: "LINE 7" }) }); Wt.scene.add(bus);
const geschenk = O.geschenk({ farbe: "#3aa8e8", band: "#ffd23a", groesse: 1.0 }); Wt.scene.add(geschenk);
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.85 }); Wt.scene.add(tvBild);
const A = Al.AULA;
const pultSchild = Al.leinwand(2.2, 0.6, { px: 512 }); pultSchild.position.copy(A.pos(0, 4.1, -24.27)); Wt.scene.add(pultSchild);
Al.schreibe(pultSchild, [B.T({ de: "PRÄSIDENT", en: "PRESIDENT" })], { bg: "#1e2a5a", fg: "#ffd23a", font: "900 96px 'Inter Display', Inter, sans-serif" });

// Menge auf dem Dorfplatz – nur auf freiem Pflaster (Brunnen, Bäume, Bänke, Platzrand), Issue #49
const PL = (x, z) => { const p = DP(x, 0, z); return [p.x, p.z]; };
const [BRx, BRz] = PL(38, 0), BAEUME = [[20, -18], [56, -18], [20, 18], [56, 18]].map(([x, z]) => PL(x, z)), BAENKE = [[30, -14], [46, -14], [30, 14], [46, 14]].map(([x, z]) => PL(x, z));
const [P0x, P0z] = PL(14, -24), [P1x, P1z] = PL(62, 24);
const frei = (x, z) => !(Math.hypot(x - BRx, z - BRz) < 9.2 || BAEUME.some(([a, b]) => Math.hypot(x - a, z - b) < 2.8) || BAENKE.some(([a, b]) => Math.abs(x - a) < 2.6 && Math.abs(z - b) < 1.6)
  || x < P0x + 1.2 || x > P1x - 1.2 || z < P0z + 1.2 || z > P1z - 1.2);
const MC = DP(40, 0, 0);
const menge = (o = {}) => { Z_.menge = { dx: MC.x, dz: MC.z, groesse: o.groesse ?? 1, huepf: o.huepf ?? (() => 0), armeHoch: o.armeHoch ?? (() => 0), ohne: (x, z) => !frei(x, z) || (o.ohne ? o.ohne(x, z) : false) }; };

// ---- Orte ----
const R_K = Al.KUECHE, R_S = Al.STUBE;
const OPA_SESSEL = loc(R_S, -5.25, 0.3, 0.5);
const stube = (farbe = null, st = 6) => { Al.raumlicht(R_S, st, farbe); R_S.tv.updateMatrixWorld(true); tvBild.position.copy(R_S.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R_S.tv.getWorldQuaternion(new B.THREE.Quaternion())); };
const TV = (zeilen, o = {}) => { tvBild.visible = true; Al.schreibe(tvBild, zeilen, { bg: o.bg ?? "#c82a2a", fg: "#ffffff", font: o.font ?? "900 110px 'Inter Display', Inter, sans-serif" }); };
const kueche = () => { Al.raumlicht(R_K, 9); };
const zm = Rq.zimmer; const ZI = (x, y, z) => { zm.updateMatrixWorld(true); return V(x, y, z).applyMatrix4(zm.matrixWorld); };

// 0 Hook: Dorfplatz, ich vorn mit Handy – Zähler „1 h = −10 cm“, ich schrumpfe sichtbar ein Stück
const K0 = DP(37, 4.6, 23);
sh(E[0] + 0.1, (t, q) => { tag(); menge({ ohne: (x, z) => z > DP(0, 0, 10.5).z, huepf: (i) => 0.04 * Math.max(0, Math.sin(t * 3 + i)) });
  const tz = wz("zehn", 0), u = ein(t, tz, 0.4); const p = DP(36.5, 0.28, 15.5); stellen(ich, p, zu(p, K0), { ges: t > tz ? "staunen" : "froh", ...HALTE }); gr(ich, 1 - 0.07 * u);
  Al.handyHalten(ich, Fg.handPos, Fg.kopfPos); zeige("minecraft");
  hoehe(ich, GROSS(t > tz ? 130 : 140), t > tz ? ROT : GRUEN); Z_.zaehler = { wert: "1 h = −10 cm", einheit: "", farbe: "gelb" }; if (t > tz) Z_.plus = { text: minus10, t0: tz, farbe: "rot" };
  kamera.fahrt(q, K0, DP(36.6, 4.2, 21.6), DP(36.6, 3.2, 9), DP(36.6, 3.0, 9), 56); tagLicht(); });
// 1 Gestern Nacht: fünf Stunden Minecraft (über die Schulter aufs Handy, Wecker 03:00, Stundenzähler)
const amFenster = (ges = "froh") => { stellen(ich, ZI(0.0, 0, -2.4), Math.PI / 4 + Math.PI, { ges, ...HALTE }); ich.position.y = ZI(0, 0, 0).y;
  Rq.ZIMMER.licht.intensity = 3; Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAus; Rq.weckerZeichnen("03:00"); zeige("minecraft");
  const kam = Fg.kopfPos(ich).add(V(0.9, 0.5, -1.4).applyAxisAngle(V(0, 1, 0), Math.PI / 4 + Math.PI)); Al.handyHalten(ich, Fg.handPos, Fg.kopfPos, { zu: kam }); return kam; };
sh(E[1] + 0.06, (t, q) => { const kam = amFenster("froh"); const ts = wz("stunden", 1), tm = wz("minecraft", 1);
  const k2 = kam.clone().lerp(Al.handy.position, 0.15 * B.easeIO(q)); blick(k2, Al.handy.position); Wt.cam.fov = 40 - q * 4; licht(0.35, "#8ab0ff", 0.4); Z_.vignette = 0.45;
  Z_.zaehler = { wert: Math.round(B.zaehlen(t, Z[1], ts, 0, 5)) + " h", einheit: "", farbe: "gelb" }; if (t > tm) { Z_.zaehler = { wert: "−50 cm", einheit: "", farbe: "rot" }; Z_.plus = { text: "−50 cm", t0: tm, farbe: "rot" }; }
  wisch(t, 1); });
// 2 Heute Morgen: der Küchentisch ist größer als ich (tiefe Kamera, ich klein vor dem Tisch)
const ICH_K = () => loc(R_K, -1.0, 0, 2.75);
sh(E[2] + 0.06, (t, q) => { kueche(); const p = ICH_K(); stellen(ich, p, zu(p, loc(R_K, 2.5, 0, 4.9)), { ges: t > wz("küchentisch", 2) ? "angst" : "staunen", armL: 0.4, armR: 0.4 }); gr(ich, 0.6);
  hoehe(ich, GROSS(90), ROT, { groesse: 0.55 }); kamera.fahrt(q, loc(R_K, 2.6, 1.5, 4.9), loc(R_K, 2.2, 1.4, 4.8), loc(R_K, -1.4, 1.7, 1.9), loc(R_K, -1.4, 1.8, 1.9), 58); innen(); wisch(t, 2); });
// 3 Aber Opa ist plötzlich der wichtigste Mensch der Stadt: Opa im Sessel, goldenes „?“ über dem Kopf
sh(E[3] + 0.06, (t, q) => { stube("#fff0d8"); tvBild.visible = false; stellen(opa, OPA_SESSEL, Math.PI / 2, { sitz: 1, ges: "froh", armL: 0.35, armR: 0.35 });
  if (t > wz("opa", 3) - 0.1) hoehe(opa, "?", GOLD, { groesse: 1.0 });
  const k = kopfZiel(opa, -0.4); kamera.fahrt(q, loc(R_S, 1.6, 4.6, 4.2), loc(R_S, -0.6, 4.2, 2.6), k, k, 46); innen("#fff0d8"); Z_.vignette = 0.5; wisch(t, 3); });
// 4–5 Küche: Mama mit Rezept-Handy, ich klein daneben – „Zack“: Mama schrumpft zehn Zentimeter
const MAMA_K = () => loc(R_K, -4.6, 0, 1.4), CAM_K = () => loc(R_K, 1.6, 3.4, 4.9);
const mamaKueche = (t, ges, k = 1) => { kueche(); const pm = MAMA_K(); stellen(mama, pm, zu(pm, CAM_K()) + 0.55, { ges, ...HALTE }); gr(mama, k); Al.handyHalten(mama, Fg.handPos, Fg.kopfPos); zeige("rezept");
  const pi = loc(R_K, -5.4, 0, 3.4); stellen(ich, pi, zu(pi, pm), { ges: "ernst", armL: 0.3, armR: 0.3 }); gr(ich, 0.6); };
sh(E[4] + 0.06, (t, q) => { mamaKueche(t, Fg.mund(t)); hoehe(mama, GROSS(165), GRUEN);
  const k = kopfZiel(mama, -1.0); kamera.fahrt(q, CAM_K(), loc(R_K, 1.2, 3.4, 4.7), k, k, 52); innen(); wisch(t, 4); });
sh(E[5] + 0.06, (t, q) => { const tz = wz("zack", 5), u = ein(t, tz, 0.25); mamaKueche(t, t > tz ? "staunen" : "froh", 1 - 0.07 * u);
  hoehe(mama, GROSS(t > tz ? 155 : 165), t > tz ? ROT : GRUEN); if (t > tz) Z_.plus = { text: minus10, t0: tz, farbe: "rot" };
  kamera.fahrt(q, loc(R_K, -0.6, 2.4, 4.9), loc(R_K, -0.9, 2.4, 4.7), loc(R_K, -4.2, 2.6, 1.8), loc(R_K, -4.2, 2.4, 1.8), 56); innen(); wisch(t, 5); });
// 6–7 Abends: Papa schaut Fußball auf dem Handy und schrumpft im Zeitraffer
const PAPA_S = () => loc(R_S, 2.8, 0, 3.0);
const papaStube = (t, ges, k, farbe = "#ffc890") => { stube(farbe, 9); tvBild.visible = false; const p = PAPA_S(); stellen(papa, p, zu(p, loc(R_S, -2.2, 0, 5.3)) + 0.5, { ges, ...HALTE, kopfNeig: 0.1 }); gr(papa, k); Al.handyHalten(papa, Fg.handPos, Fg.kopfPos); zeige("fussball"); };
sh(E[6] + 0.06, (t, q) => { const u = kl((t - Z[6]) / (E[6] - Z[6])); const k = 1 - 0.33 * u; papaStube(t, "froh", k); hoehe(papa, GROSS(Math.round((180 - 60 * u) / 10) * 10), u > 0.1 ? ROT : GRUEN, { groesse: 0.6 });
  kamera.fahrt(q, loc(R_S, -2.4, 3.0, 5.4), loc(R_S, -2.2, 2.8, 5.2), loc(R_S, 2.8, 3.2, 3.0), loc(R_S, 2.8, 2.6, 3.0), 66); licht(1.1, "#ffe0c0", 0.5, "#f0d0ff"); wisch(t, 6); });
sh(E[7] + 0.06, (t, q) => { papaStube(t, Fg.mund(t), 0.67); hoehe(papa, GROSS(120), ROT, { groesse: 0.55, hoehe: 1.8 });
  const k = kopfZiel(papa, -0.9); kamera.fahrt(q, loc(R_S, -0.8, 3.0, 5.3), loc(R_S, -0.5, 3.0, 5.1), k, k, 58); licht(1.1, "#ffe0c0", 0.5, "#f0d0ff"); wisch(t, 7); });
// 8 Jetzt ist unser Hund größer als Papa (tiefe Kamera, Hund schaut auf Papa herab)
sh(E[8] + 0.06, (t, q) => { stube("#ffb878", 5); tvBild.visible = false; const ph = loc(R_S, 3.4, 0, 0.4), pp = loc(R_S, 3.7, 0, 2.6);
  hund.visible = true; hund.position.copy(ph); hund.rotation.set(0, zu(ph, pp), 0); hund.userData.schwanz.rotation.z = 0.4 * Math.sin(t * 9);
  stellen(papa, pp, zu(pp, ph), { ges: t > wz("hund", 8) ? "schwitzen" : "staunen", armL: 0.6, armR: 0.6, armLz: 0.4, armRz: -0.4 }); gr(papa, 0.33); hoehe(papa, GROSS(60), ROT, { groesse: 0.5 });
  kamera.fahrt(q, loc(R_S, -0.2, 1.3, 5.0), loc(R_S, 0.2, 1.2, 4.8), loc(R_S, 3.9, 1.6, 1.8), loc(R_S, 3.9, 1.7, 1.8), 56); innen("#ffb878"); wisch(t, 8); });
// 9 Aber dann wurde es richtig schlimm: Gewitter über dem Dorfplatz, alle schauen aufs Handy (−10 cm über allen Köpfen)
sh(E[9] + 0.1, (t, q) => { tag(); menge({ ohne: (x, z) => z > DP(0, 0, 14).z }); Wt.U.uGewitter.value = kl((t - Z[9]) / 1.2) * 0.85;
  if (t > wz("schlimm", 9) - 0.2) Z_.mengeZahl = { text: () => minus10, farbe: ROT, groesse: 0.7 };
  kamera.fahrt(q, DP(36, 12, 26), DP(35, 10.5, 23), DP(38, 2, -2), DP(38, 2.5, -3), 58); tagLicht(); wisch(t, 9); });
// 10 Die ganze Stadt starrt den ganzen Tag aufs Handy: die Menge schrumpft live
sh(E[10] + 0.06, (t, q) => { tag(); const u = kl((t - Z[10]) / (E[10] - Z[10])); menge({ groesse: 1 - 0.5 * u, ohne: (x, z) => z > DP(0, 0, 14).z }); Wt.U.uGewitter.value = 0.85;
  Z_.mengeZahl = { text: () => minus10, farbe: ROT, groesse: 0.7 };
  kamera.fahrt(q, DP(48, 6.0, 21), DP(46, 5.0, 19), DP(38, 1.8, 2), DP(38, 1.2, 2), 56); tagLicht(); wisch(t, 10); });
// 11 Nach einer Woche ist keiner größer als ein Hydrant (tiefe Kamera, Hydrant vorn)
const HYD = DP(25.5, 0.28, 11.0);
sh(E[11] + 0.06, (t, q) => { tag(); menge({ groesse: 0.3, ohne: (x, z) => z > DP(0, 0, 13).z || nahBei(HYD, 2.4)(x, z) }); hydrant.visible = true; hydrant.position.copy(HYD); hydrant.scale.setScalar(1);
  if (t > wz("hydrant", 11) - 0.3) Z_.mengeZahl = { text: () => GROSS(50), farbe: ROT, groesse: 0.55 };
  Z_.zaehler = { wert: EN_ ? "DAY 7" : "TAG 7", einheit: "", farbe: "gelb" };
  kamera.fahrt(q, DP(23.6, 1.3, 18.6), DP(24.0, 1.2, 17.6), DP(31, 1.0, 5), DP(31.5, 1.1, 4), 56); tagLicht(); wisch(t, 11); });
// 12 Der Bus hält, aber keiner kommt mehr die Stufe hoch (winzige Leute vor der offenen Tür)
const BUSP = DP(-3.6, 0.05, 40);
const busLeute = (t) => { const tst = wz("stufe", 12);
  [[-6.6, 41.2, 0], [-7.4, 39.8, 1], [-7.9, 42.6, 2], [-6.9, 38.6, 3]].forEach(([x, z, i]) => { const f = LEUTE[i], p = DP(x, 0.3, z); const klettert = i === 0 && t > tst - 0.2;
    stellen(f, p, -Math.PI / 2 + Math.PI + (i - 1.5) * 0.25, { ges: klettert ? "kneifen" : (i % 2 ? "staunen" : "ernst"), armL: klettert ? 2.6 : 0.3, armR: klettert ? 2.6 : 0.3, huepf: klettert ? 0.12 * Math.abs(Math.sin(t * 8)) : 0 }); gr(f, 0.3); }); };
sh(E[12] + 0.06, (t, q) => { tag(); bus.visible = true; bus.position.copy(BUSP); bus.rotation.set(0, 0, 0); busLeute(t);
  kamera.fahrt(q, DP(-7.0, 1.7, 50.5), DP(-7.0, 1.5, 49.5), DP(-6.6, 1.0, 40.4), DP(-6.4, 1.0, 40.4), 54); tagLicht(); wisch(t, 12); });
// 13 Sogar der Präsident muss auf seinem Rednerpult stehen (winzig, oben auf dem Pult)
const praes = (t) => { Al.raumlicht(A, 30); A.kinder(0); pultSchild.visible = true; Al.schreibe(A.banner, [B.T({ de: "LIVE", en: "LIVE" })], { bg: "#c82a2a", fg: "#ffffff", font: "900 220px 'Inter Display', Inter, sans-serif" });
  stellen(praesident, A.pos(0, 4.8, -25.0), 0, { ges: Fg.mund(t) === "reden" ? "reden" : "ernst", armL: 0.45, armR: 1.2 + 0.3 * Math.sin(t * 5), armLz: 0.15, armRz: -0.3 }); gr(praesident, 0.3); };
sh(E[13] + 0.06, (t, q) => { praes(t); kamera.fahrt(q, A.pos(1.2, 5.8, -17.0), A.pos(0.6, 5.6, -19.0), A.pos(0, 5.0, -25), A.pos(0, 5.3, -25), 44); licht(0.8, "#fff4e4", 0.5, "#e0e8ff"); wisch(t, 13); });
// 14 Acht Milliarden Menschen geschrumpft: Eilmeldung im Fernseher, Zähler läuft hoch
sh(E[14] + 0.06, (t, q) => { stube("#fff0d8"); TV([B.T({ de: "EILMELDUNG", en: "BREAKING NEWS" }), B.T({ de: "WELT GESCHRUMPFT", en: "WORLD SHRUNK" })]);
  Z_.zaehler = { wert: (Math.round(B.zaehlen(t, Z[14], wz("milliarden", 14) + 0.3, 0, 8e9) / 1e6) * 1e6).toLocaleString(EN_ ? "en-US" : "de-DE"), einheit: "", farbe: "rot" };
  kamera.fahrt(q, loc(R_S, -2.6, 3.3, 1.0), loc(R_S, -2.0, 3.3, 1.0), loc(R_S, 6.8, 3.2, 1), loc(R_S, 6.8, 3.2, 1), 46); innen("#fff0d8"); wisch(t, 14); });
// 15 Nur einer ist noch genauso groß: winzige Menge, riesige Beine laufen ins Bild (Kopf noch nicht zu sehen)
const OPA_P = DP(36, 0.28, 8);
sh(E[15] + 0.06, (t, q) => { tag(); const u = kl((t - Z[15]) / (E[15] - Z[15] + 0.6)); const p = DP(30 + 6 * u, 0.28, 8); menge({ groesse: 0.3, ohne: (x, z) => z > DP(0, 0, 13).z || nahBei(p, 3)(x, z) || nahBei(OPA_P, 3)(x, z) });
  stellen(opa, p, Math.PI / 2, { lauf: 1, phase: t * 5 }); Z_.vignette = 0.5;
  kamera.fahrt(q, DP(38.5, 0.6, 15.0), DP(38.2, 0.6, 14.4), DP(34, 1.6, 8), DP(36, 1.6, 8), 60); tagLicht(); wisch(t, 15); });
// 16 Mein Opa – er hatte noch nie ein Handy: Opa steht groß zwischen der winzigen Menge
sh(E[16] + 0.06, (t, q) => { tag(); menge({ groesse: 0.3, ohne: (x, z) => z > DP(0, 0, 13.5).z || nahBei(OPA_P, 3)(x, z), huepf: (i) => 0.05 * Math.max(0, Math.sin(t * 4 + i)) });
  const K16 = DP(36.4, 1.4, 17.0); stellen(opa, OPA_P, zu(OPA_P, K16), { ges: "lachen", armL: 0.3, armR: 0.3 });
  hoehe(opa, GROSS(180), GRUEN, { groesse: 0.9 }); if (t > wz("nie", 16) - 0.2) Z_.mengeZahl = { text: () => GROSS(50), farbe: ROT, groesse: 0.5 };
  const k = kopfZiel(opa, -0.6); kamera.fahrt(q, K16, DP(36.4, 1.6, 16.0), k, k, 54); tagLicht(); wisch(t, 16); });
// 17 Jetzt trägt er die ganze Familie auf seinen Schultern (Mama und Papa stehen auf den Schultern, ich auf seiner Hand)
const tragen = (t, f, p, ry) => { stellen(f, p, ry, { ges: "lachen", armR: 1.45, armRz: 0.0, armL: 0.3, lauf: 1, phase: t * 3, huepf: 0 }); f.updateMatrixWorld(true);
  const sl = f.localToWorld(V(1.35, 3.95, 0)), sr = f.localToWorld(V(-1.35, 3.95, 0)), oben = 0;
  stellen(mama, V(sl.x, sl.y + oben, sl.z), ry, { ges: "lachen", armL: 2.6, armR: 2.2 }); gr(mama, 0.24);
  stellen(papa, V(sr.x, sr.y + oben, sr.z), ry, { ges: "lachen", armL: 2.2, armR: 2.6 }); gr(papa, 0.22);
  const h = Fg.handPos(f, true); stellen(ich, V(h.x, h.y + 0.12, h.z), ry, { ges: "lachen", armL: 2.4, armR: 2.4 }); gr(ich, 0.3); };
sh(E[17] + 0.06, (t, q) => { tag(); const u = kl((t - Z[17]) / (E[17] - Z[17])); const p = DP(0.5, 0.05, 52 + 3 * u); tragen(t, opa, p, 0);
  kamera.fahrt(q, DP(3.0, 4.6, 66), DP(2.6, 4.6, 64.5), DP(0.5, 5.2, 54), DP(0.5, 5.2, 55.5), 50); tagLicht(); wisch(t, 17); });
// 18 Die ganze Stadt wählt ihn zum Bürgermeister: Opa mit Amtskette, winzige Menge jubelt, Konfetti
sh(E[18] + 0.06, (t, q) => { tag(); Wt.U.uAbend.value = 0.4; menge({ groesse: 0.3, ohne: (x, z) => z > DP(0, 0, 13.5).z || nahBei(OPA_P, 3)(x, z), armeHoch: (i) => (i % 2 === 0 ? 1 : 0), huepf: (i) => 0.12 * Math.max(0, Math.sin(t * 6 + i)) });
  Rq.konfettiSetzen(t, true); const K18 = DP(37, 3.4, 20); stellen(opaBM, OPA_P, zu(OPA_P, K18), { ges: "lachen", armL: 2.4, armR: 2.4 });
  if (t > wz("bürgermeister", 18) - 0.3) hoehe(opaBM, B.T({ de: "BÜRGERMEISTER", en: "MAYOR" }), GOLD, { groesse: 0.8 });
  kamera.fahrt(q, K18, DP(37, 4.0, 18.6), DP(36.4, 4.2, 8), DP(36.4, 4.6, 8), 56); tagLicht(); wisch(t, 18); });
// 19 Geburtstag: die winzige Familie schiebt ein Geschenk vor Opas Sessel, Ballons
const FAM_S = [[ich, loc(R_S, -2.9, 0, 1.6), 0.44], [mama, loc(R_S, -2.7, 0, -0.4), 0.34], [papa, loc(R_S, -3.0, 0, 0.6), 0.31]];
const familieBoden = (t, o = {}) => FAM_S.forEach(([f, p, k], i) => { stellen(f, p, -Math.PI / 2 + (i - 1) * 0.3, { ges: o.ges ?? "lachen", armL: o.arme ?? 2.4, armR: o.arme ?? 2.4, huepf: o.huepf ? 0.1 * Math.abs(Math.sin(t * 6 + i)) : 0 }); gr(f, k); });
sh(E[19] + 0.06, (t, q) => { stube("#fff0d8"); tvBild.visible = false; stellen(opa, OPA_SESSEL, Math.PI / 2, { sitz: 1, ges: "staunen", armL: 0.35, armR: 0.35 });
  familieBoden(t, { arme: 1.4 }); geschenk.visible = true; geschenk.position.copy(loc(R_S, -3.7, 0, 0.6)); geschenk.scale.setScalar(1.0); geschenk.rotation.set(0, 0.2, 0);
  Al.ballonsSetzen(t, true, { x: loc(R_S, -3, 0, 0).x, z: loc(R_S, -3, 0, 0).z, t0: Z[19] - 2 });
  kamera.fahrt(q, loc(R_S, 0.8, 3.0, 4.4), loc(R_S, 0.2, 2.8, 3.8), loc(R_S, -3.8, 2.4, 0.6), loc(R_S, -3.8, 2.6, 0.6), 50); innen("#fff0d8"); wisch(t, 19); });
// 20 Sein allererstes Handy: Opa hält es staunend, die Familie jubelt
sh(E[20] + 0.06, (t, q) => { stube("#fff0d8"); tvBild.visible = false; stellen(opa, OPA_SESSEL, Math.PI / 2, { sitz: 1, ges: "staunen", ...HALTE, kopfNeig: 0.2 });
  Al.handyHalten(opa, Fg.handPos, Fg.kopfPos, { zu: kopfZiel(opa, -0.5).lerp(loc(R_S, -0.8, 3.6, 3.6), 0.6) }); zeige("hallo"); familieBoden(t, { huepf: true });
  const k = kopfZiel(opa, -1.0).lerp(Al.handy.position, 0.35); kamera.fahrt(q, loc(R_S, -0.6, 3.6, 3.8), loc(R_S, -1.0, 3.6, 3.4), k, k, 54); innen("#fff0d8"); wisch(t, 20); });
// 21 Opa: „Wie geht denn dieses Minecraft?“ (über die Schulter aufs Handy)
sh(E[21] + 0.06, (t, q) => { stube("#fff0d8"); tvBild.visible = false; stellen(opa, OPA_SESSEL, Math.PI / 2, { sitz: 1, ges: Fg.mund(t), ...HALTE });
  const kam = loc(R_S, -1.6, 3.8, 2.8), kz = kopfZiel(opa, -0.5); Al.handyHalten(opa, Fg.handPos, Fg.kopfPos, { zu: kz.clone().lerp(kam, 0.6) }); zeige("minecraft");
  const kz2 = kz.clone().lerp(Al.handy.position, 0.4); kamera.fahrt(q, loc(R_S, -0.8, 3.8, 3.4), loc(R_S, -1.2, 3.8, 3.0), kz2, kz2, 52); innen("#fff0d8"); wisch(t, 21); });
// 22 Zwölf Stunden später: Opa steht mit dem Handy im Zimmer und schrumpft im Zeitraffer, Licht wird Nacht
const OPA_ST = loc(R_S, -2.2, 0, 2.2);
sh(E[22] + 0.06, (t, q) => { const u = kl((t - Z[22] + 0.1) / (E[22] - Z[22] + 0.3)); const farbe = new B.THREE.Color("#fff0d8").lerp(new B.THREE.Color("#6a7ac8"), u);
  stube("#" + farbe.getHexString(), 6 - 2 * u); tvBild.visible = false; stellen(opa, OPA_ST, zu(OPA_ST, loc(R_S, 1.8, 0, 5.2)) + 0.5, { ges: "froh", ...HALTE }); gr(opa, 1 - (1 - KLEIN.opa) * u);
  Al.handyHalten(opa, Fg.handPos, Fg.kopfPos); zeige("minecraft"); hoehe(opa, GROSS(Math.round((180 - 120 * u) / 10) * 10), u > 0.05 ? ROT : GRUEN, { groesse: 0.6, hoehe: 1.6 });
  Z_.zaehler = { wert: Math.round(12 * u) + " h", einheit: "", farbe: "gelb" };
  kamera.fahrt(q, loc(R_S, 1.8, 2.8, 5.2), loc(R_S, 1.5, 2.4, 5.0), loc(R_S, -2.2, 2.6, 2.2), loc(R_S, -2.2, 1.4, 2.2), 66); innen("#" + farbe.getHexString()); Z_.vignette = 0.45; });
// 23 Jetzt sind wir endlich wieder alle gleich groß: die ganze Familie winzig auf dem Sofa, jeder mit Handy, der Hund schaut verwirrt
const SOFA = [[ich, -1.8], [mama, -0.6], [papa, 0.6], [opa, 1.8]];
sh(DAUER + 1, (t, q) => { stube("#8a9ae8", 4); tvBild.visible = false; R_S.kuchen.visible = false; R_S.teller.visible = false;
  SOFA.forEach(([f, x], i) => { const p = loc(R_S, x, 1.5, -3.0); stellen(f, p, 0, { ges: "froh", ...HALTE }); gr(f, KLEIN[["ich", "mama", "papa", "opa"][i]]); phoneHalten(PHONES[i], f); hoehe(f, GROSS(60), "#ffffff", { groesse: 0.42 }); });
  const ph = loc(R_S, 4.0, 0, -1.2); hund.visible = true; hund.position.copy(ph); hund.rotation.set(0, zu(ph, loc(R_S, 0, 0, -3)), 0); hund.userData.schwanz.rotation.z = 0.3 * Math.sin(t * 4);
  kamera.fahrt(q, loc(R_S, 0.6, 2.8, 3.4), loc(R_S, 0.8, 3.6, 5.6), loc(R_S, 0.2, 2.2, -3.0), loc(R_S, 0.6, 2.2, -3.0), 50); innen("#a8b0ff"); Z_.vignette = 0.45; wisch(t, 23); });

B.start({ grund: (t) => { ALLE_F.forEach(f => gr(f, 1)); pultSchild.visible = false; hund.visible = false; hydrant.visible = false; bus.visible = false; geschenk.visible = false; tvBild.visible = false;
  PHONES.forEach(p => p.visible = false); R_S.kuchen.visible = true; R_S.teller.visible = true; Rq.konfettiSetzen(t, false); } });
