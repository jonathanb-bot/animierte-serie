// Folge 20 „Eltern-Tausch“ – Art „Was wäre, wenn du …“ (3-Tage-Wechsel #55, 20.12.; Rollentausch Kind ↔ Erwachsene, aktuell.md Punkt 5).
// Hook: „Was wäre, wenn deine Eltern einen Tag lang deine Kinder wären?“ – erstes Bild: ich im Anzug mit Krawatte, Papa und Mama mit Schulranzen.
// Geständnis mit Bild: der Vertrag, Papa unterschreibt sofort, Zähler 24:00:00. Eskalation mit Uhrzeit: Papa an der Tafel (7 · 8 = 65, Note 6)
// → Mama vor drei Tellern Brokkoli („Ich will Pommes!“) → 50 Pizzen mit Papas Karte für die ganze Straße → die ganze Stadt tauscht (Kinder im Anzug,
// Eltern mit Ranzen) → Fernsehen: die ganze Welt. Offene Frage: Papa grinst die ganze Zeit. Wendung: Rechnungen (−1.950 €), Papas Chef ruft an,
// ich koche/putze, die Eltern zocken („Nur noch fünf Minuten!“), 23 Uhr ich am Ende. Mitternacht vorbei … Twist: Kleingedrucktes – der Vertrag
// verlängert sich automatisch um ein Jahr (365 Tage). Letztes Bild: Papa und Mama jubeln mit Controllern, ich im Anzug mit Rechnungsstapel.
// Neue Elemente (Bibliothek): Figuren-Optionen krawatte + ranzen, O.vertrag (mit Lupe fürs Kleingedruckte), O.pizzakarton/O.pizzastapel.
// Realistisch (#46): Papa ohne Ranzen auf dem Sofa (Ranzen würde in der Lehne stecken), Menge nur auf freiem Pflaster, Pizzatürme auf dem Boden.
import * as B from "../folge.js";
import * as O from "../objekte.js";
import { LOGO } from "../logos.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
const EN = { kinder: "kids", unterschrieben: "signed", vierundzwanzig: "twenty-four", papa2: "dad", ranzen2: "backpack", sieben: "seven", sechs: "f", drei: "three",
  pommes: "fries", fünfzig: "fifty", straße: "street", grinst: "grinning", anzug: "suits", ranzen8: "backpacks", zwei: "two", miete: "rent", strom: "power", pizzen: "pizzas",
  mitternacht: "midnight", putze: "clean", eltern12: "parents", fünf13: "five", kind: "kid", vorbei: "over", endlich: "finally", jahr: "year", ganzes: "whole" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en }), einheit: "", farbe }; };
const plus = (de, en, t0, farbe = "gruen") => { Z_.plus = { text: B.T({ de, en }), t0, farbe }; };
const plusT = (text, _x, t0, farbe = "gruen") => { Z_.plus = { text, t0, farbe }; };
const GOLD = "#ffd23a", ROT = "#ff4a4a";
const FONT = (px) => `900 ${px}px 'Inter Display', Inter, sans-serif`;
const uhr = (s) => karte(s, EN_ ? ({ "07:00": "7:00 AM", "08:00": "8:00 AM", "12:00": "12:00 PM", "17:00": "5:00 PM", "23:00": "11:00 PM", "00:00": "12:00 AM" }[s] ?? s) : s, "gelb");

// ---- Figuren ----
const S = { struktur: true };
const ANZUG = { haut: "#f0c8a0", hemd: "#f4f4f4", jacke: "#2a3346", hose: "#2a3346", schuhe: "#1a1a1e", krawatte: "#d8322a", haare: "#5a3418", frisur: "strubbel", skala: 0.78, ...S };
const ich = Fg.figur(ANZUG);
const PAPA = { haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2a1a", frisur: "kurz", skala: 1.1, ...S };
const papa = Fg.figur(PAPA), papaR = Fg.figur({ ...PAPA, ranzen: "#2a8ae8" });
const MAMA = { haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } };
const mama = Fg.figur(MAMA), mamaR = Fg.figur({ ...MAMA, ranzen: "#e84a9a" });
const lehrer = Fg.figur({ haut: "#e8b890", hemd: "#f4f4f4", jacke: "#2ab0a0", hose: "#c8a878", haare: "#6a4a2a", brille: true, skala: 1.05, ...S });
const kinder = [{ hemd: "#e84a5a", haare: "#2a1a10", frisur: "zopf", haut: "#c88a5a" }, { hemd: "#4ab84a", haare: "#e8c070", frisur: "kurz", haut: "#f0c8a0" },
  { hemd: "#8a5ae8", haare: "#3a2414", frisur: "strubbel", haut: "#a86a40" }].map(o => Fg.figur({ ...o, hose: "#2a3a5a", skala: 0.78, ...S }));
// Stadt: Kinder im Anzug, Erwachsene mit Ranzen
const anzugKinder = [["#2a3346", "#3a8ae8", "#c88a5a", "#2a1a10", "zopf"], ["#3a2a2a", "#f0c020", "#f0c8a0", "#e8c070", "kurz"], ["#1e3a2a", "#e84a9a", "#a86a40", "#3a2414", "strubbel"]]
  .map(([j, k, h, ha, fr]) => Fg.figur({ haut: h, hemd: "#f4f4f4", jacke: j, hose: j, krawatte: k, haare: ha, frisur: fr, skala: 0.78, ...S }));
const ranzenEltern = [["#e8a020", "#c8402a", "#c88a5a", "#2a1a10", "kurz", 1.08], ["#5ab4a0", "#4a5ae8", "#f0c8a0", "#c87a3a", "zopf", 1.0], ["#8a6ad8", "#e8c020", "#8a5a3a", "#1a1a1a", "glatze", 1.1]]
  .map(([hemd, r, h, ha, fr, sk]) => Fg.figur({ haut: h, hemd, hose: "#3a3a48", ranzen: r, haare: ha, frisur: fr, skala: sk, ...S }));
const ALLE_F = [ich, papa, papaR, mama, mamaR, lehrer, ...kinder, ...anzugKinder, ...ranzenEltern];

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
const laufen = (t, ges = "froh", extra = {}) => ({ lauf: 1, phase: t * 7, ges, armL: 0.35, armR: 0.35, ...extra });
const HUEFTE = { armL: 0.5, armR: 0.5, armLz: 0.75, armRz: -0.75 };   // Hände in die Hüften (streng wie ein Erwachsener)

// ---- Vertrag ----
const VTXT = () => ({ titel: B.T({ de: "VERTRAG", en: "CONTRACT" }), text: B.T({ de: "24 STUNDEN TAUSCH", en: "24-HOUR SWAP" }),
  klein: B.T({ de: "VERLÄNGERT SICH AUTOMATISCH | UM 1 JAHR", en: "RENEWS AUTOMATICALLY | FOR 1 YEAR" }) });
const VERTRAG = O.vertrag(VTXT()); Wt.scene.add(VERTRAG);
const blattHoch = (blatt, f, kam, dy = 0.3, s = 1) => { f.updateMatrixWorld(true); const a = Fg.handPos(f, true), b = Fg.handPos(f, false); const m = a.clone().add(b).multiplyScalar(0.5); m.y += dy;
  blatt.visible = true; blatt.position.copy(m); blatt.scale.setScalar(s); blatt.lookAt(kam.x, m.y, kam.z); };
const HALTEN_B = { armL: 0.98, armR: 0.98, armLz: 0.16, armRz: -0.16 };

// ---- Wohnzimmer (STUBE): freie Fläche z 1,5…5, Kamera von der Fernseher-Seite ----
const R_S = Al.STUBE, R_K = Al.KUECHE, KL = Al.KLASSE;
const stube = (st = 7, farbe = "#fff0d8") => Al.raumlicht(R_S, st, farbe);
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.95, px: 1024 }); Wt.scene.add(tvBild);
const tvAn = (zeichne, key) => { R_S.tv.updateMatrixWorld(true); tvBild.position.copy(R_S.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R_S.tv.getWorldQuaternion(new B.THREE.Quaternion()));
  tvBild.visible = true; tvBild.userData.zeichne(zeichne, key + B.SPRACHE); };
const tvSpiel = () => tvAn((x, w, h) => LOGO.fortniteSpiel(x, w, h, { spieler: 2 }), "spiel");
// Weltnachrichten: Erdkugel, darum Schulbänke voller Erwachsener (Köpfe), Laufband „2 MRD. ELTERN IN DER SCHULE“
const tvWelt = () => tvAn((x, w, h) => { const hg = x.createLinearGradient(0, 0, 0, h); hg.addColorStop(0, "#0e2a5a"); hg.addColorStop(1, "#1a4a8a"); x.fillStyle = hg; x.fillRect(0, 0, w, h);
  const cx = w * 0.5, cy = h * 0.4, r = h * 0.3; x.fillStyle = "#2a7ad8"; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); x.fillStyle = "#4ac86a";
  for (const [a, b, rx, ry] of [[-0.35, -0.3, 0.32, 0.22], [0.3, -0.15, 0.28, 0.35], [-0.1, 0.35, 0.22, 0.18], [0.45, 0.4, 0.14, 0.1]]) { x.beginPath(); x.ellipse(cx + a * r, cy + b * r, rx * r, ry * r, 0.4, 0, 7); x.fill(); }
  let s = 5; const rnd = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; const HT = ["#f0c8a0", "#c88a5a", "#a86a40", "#e8b890", "#8a5a3a"], RZ = ["#2a8ae8", "#e84a9a", "#e8c020", "#c8402a", "#4ac86a"];
  for (let i = 0; i < 46; i++) { const a = i / 46 * 6.283 + rnd() * 0.1, rr = r * (1.18 + (i % 2) * 0.22), px = cx + Math.cos(a) * rr * 1.55, py = cy + Math.sin(a) * rr * 0.95;
    if (py > h * 0.74) continue; x.fillStyle = "#8a5a2a"; x.fillRect(px - 14, py + 10, 28, 8); x.fillStyle = RZ[i % 5]; x.fillRect(px - 9, py - 4, 18, 14); x.fillStyle = HT[i % 5]; x.fillRect(px - 7, py - 18, 14, 14); }
  x.fillStyle = "#c82a2a"; x.fillRect(0, h * 0.76, w, h * 0.24); x.fillStyle = "#ffffff"; let px = Math.round(h * 0.1); x.font = FONT(px); x.textAlign = "center"; x.textBaseline = "middle";
  const a = B.T({ de: "2 MRD. ELTERN IN DER SCHULE", en: "2 BILLION PARENTS IN SCHOOL" }); while (x.measureText(a).width > w * 0.93) { px -= 3; x.font = FONT(px); } x.fillText(a, w / 2, h * 0.88);
  x.fillStyle = "#ffffff"; x.fillRect(w * 0.03, h * 0.05, w * 0.16, h * 0.1); x.fillStyle = "#c82a2a"; x.font = FONT(Math.round(h * 0.07)); x.fillText("LIVE", w * 0.11, h * 0.1 + 2); }, "welt");
// Sofa zum Fernseher gedreht (wie Folge 11), Couchtisch daneben; Lowboard + Konsole unter dem Fernseher
R_S.sofa.position.set(R_S.g.position.x - 0.6, 0, R_S.g.position.z + 1.0); R_S.sofa.rotation.y = Math.PI / 2;
R_S.g.children.forEach(c => { if (c.isGroup && Math.abs(c.position.x) < 0.01 && Math.abs(c.position.z - 0.3) < 0.01) { c.position.set(2.8, 0, -3.2); c.rotation.y = Math.PI / 2; c.scale.setScalar(0.8); } });
const LOW = O.lowboard({ breite: 4.4 }); LOW.position.copy(loc(R_S, 6.15, 0.07, 1)); LOW.rotation.y = -Math.PI / 2; Wt.scene.add(LOW);
const KONS = O.konsole(); KONS.position.copy(loc(R_S, 6.1, 1.07, 0.1)); KONS.rotation.y = -Math.PI / 2; Wt.scene.add(KONS);
const PAD = O.controller(), PAD2 = O.controller({ farbe: "#f2f2f4" }); Wt.scene.add(PAD); Wt.scene.add(PAD2);
const HALTEN = { armL: 1.15, armR: 1.15, armLz: 0.32, armRz: -0.32 };
const controllerHalten = (pad, f) => { const a = Fg.handPos(f, true, -1.85, 0.25), b = Fg.handPos(f, false, -1.85, 0.25); pad.visible = true; pad.position.copy(a).add(b).multiplyScalar(0.5);
  pad.rotation.set(0.35, f.rotation.y, 0, "YXZ"); pad.scale.setScalar(f.scale.x * 1.9 / 0.9); };
// Sitzplätze auf dem Sofa (Blick +x zum Fernseher): Papa vorn, Mama hinten (y wie Folge 11: Erwachsene 0,2)
const SITZ_PAPA = loc(R_S, -0.55, 0.2, 0.0), SITZ_MAMA = loc(R_S, -0.55, 0.2, 2.3), RY_TV = Math.PI / 2;
const elternZocken = (t, ges = "lachen", o = {}) => { tvSpiel();
  stellen(papa, SITZ_PAPA, RY_TV, { sitz: 1, ges: o.papaGes ?? ges, ...HALTEN, armR: 1.15 + 0.08 * Math.sin(t * 13), ...(o.papa ?? {}) }); controllerHalten(PAD2, papa);
  stellen(mama, SITZ_MAMA, RY_TV, { sitz: 1, ges, ...HALTEN, armL: 1.15 + 0.08 * Math.sin(t * 11 + 1), ...(o.mama ?? {}) }); controllerHalten(PAD, mama); };
const S_ICH = loc(R_S, 2.4, 0, 3.4), S_PAPA = loc(R_S, 0.2, 0, 1.6), S_MAMA = loc(R_S, 0.2, 0, 4.9), KAM_TV = loc(R_S, 6.3, 4.6, 3.0);

// ---- Klasse ----
const tafel = (zeilen) => Al.schreibe(KL.tafel, zeilen, { kreide: true, font: "700 120px 'Inter Display', sans-serif" });
const ARB = O.klassenarbeit(); Wt.scene.add(ARB);
const kindSitzt = (f, p, ges, o = {}) => { f.visible = true; f.position.set(KL.plaetze[p].x, -0.05, KL.plaetze[p].z - 0.2); f.rotation.set(0, Math.PI, 0); Fg.pose(f, { sitz: 1, ges, ...o }); };
const TAFEL_P = loc(KL, 0.4, 0, -5.3), LEHRER_P = loc(KL, 4.4, 0, -4.4);

// ---- Küche: Tischplatte y 2,3 (Platte 2,2 + 0,1; gemessen 20.12. in der Seitenansicht), Tisch bei Küche-lokal (0 | 0,5), Fläche x ±2,1, z −0,9…1,9; links sitzen (Blick +x), rechts sitzen (Blick −x) ----
const TISCH_Y = 2.3;
const kueche = (st = 9, farbe = null) => { Al.raumlicht(R_K, st, farbe); R_K.schale.visible = false; };
const LI_K = loc(R_K, -2.75, -0.03, 0.5), RE_K = loc(R_K, 2.75, -0.03, 0.5), STEH_K = loc(R_K, 1.0, 0, -2.6);
const TELLER = [0, 1, 2].map(i => { const s = O.schuessel({ art: "brokkoli", n: 12, radius: 0.8 }); Wt.scene.add(s); return s; });
const teller = () => [[1.0, -0.75], [1.0, 0.75], [-0.4, 0]].forEach(([x, z], i) => { const s = TELLER[i]; s.visible = true; s.position.copy(loc(R_K, x, TISCH_Y, 0.5 + z)); s.scale.setScalar(0.5); });
const RECHN = O.papierstapel({ n: 140, titel: B.T({ de: "RECHNUNG", en: "BILL" }), saat: 20 }); Wt.scene.add(RECHN);
const RECHN2 = O.papierstapel({ n: 90, titel: B.T({ de: "RECHNUNG", en: "BILL" }), saat: 21 }); Wt.scene.add(RECHN2);
const rechnungen = (n = 1) => { RECHN.visible = true; RECHN.position.copy(loc(R_K, -0.9, TISCH_Y, 1.5)); RECHN.rotation.set(0, 0.3, 0);
  if (n > 1) { RECHN2.visible = true; RECHN2.position.copy(loc(R_K, 0.4, TISCH_Y, 1.2)); RECHN2.rotation.set(0, -0.2, 0); } };
const SCH_KOCH = O.suppenteller(); Wt.scene.add(SCH_KOCH);
const BESEN = O.besen(); Wt.scene.add(BESEN);

// ---- Handys: Lieferando-Bestellung (50 × Pizza), Anruf vom Chef ----
const HANDY_P = O.smartphone({ schirmBild: (x, w, h) => { LOGO.lieferando(x, w, h * 0.34); x.fillStyle = "#ffffff"; x.fillRect(0, h * 0.34, w, h * 0.66);
  x.fillStyle = "#d8322a"; x.beginPath(); x.arc(w * 0.5, h * 0.55, w * 0.2, 0, 7); x.fill(); x.fillStyle = "#ffd23a"; x.beginPath(); x.arc(w * 0.5, h * 0.55, w * 0.15, 0, 7); x.fill();
  x.fillStyle = "#1a1a1a"; x.font = FONT(64); x.textAlign = "center"; x.textBaseline = "middle"; x.fillText("50 ×", w * 0.5, h * 0.75);
  x.fillStyle = "#ff8000"; x.beginPath(); x.roundRect(w * 0.1, h * 0.83, w * 0.8, h * 0.1, 20); x.fill(); x.fillStyle = "#ffffff"; x.font = FONT(38); x.fillText(B.T({ de: "BESTELLEN", en: "ORDER" }), w * 0.5, h * 0.88 + 2); } });
const HANDY_C = O.smartphone({ schirmBild: (x, w, h) => { const v = x.createLinearGradient(0, 0, 0, h); v.addColorStop(0, "#1a2a4a"); v.addColorStop(1, "#0a1020"); x.fillStyle = v; x.fillRect(0, 0, w, h);
  x.fillStyle = "#c8d0e0"; x.beginPath(); x.arc(w * 0.5, h * 0.3, w * 0.17, 0, 7); x.fill(); x.fillStyle = "#1a2a4a"; x.beginPath(); x.arc(w * 0.5, h * 0.27, w * 0.07, 0, 7); x.fill(); x.beginPath(); x.ellipse(w * 0.5, h * 0.37, w * 0.11, w * 0.06, 0, Math.PI, 0); x.fill();
  x.fillStyle = "#ffffff"; x.font = FONT(64); x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(B.T({ de: "CHEF", en: "BOSS" }), w * 0.5, h * 0.5);
  x.fillStyle = "#9aa8c0"; x.font = FONT(26); x.fillText(B.T({ de: "ruft an …", en: "calling …" }), w * 0.5, h * 0.57);
  for (const [cx, c] of [[0.28, "#e83a3a"], [0.72, "#3ad86a"]]) { x.fillStyle = c; x.beginPath(); x.arc(w * cx, h * 0.83, w * 0.11, 0, 7); x.fill(); } } });
Wt.scene.add(HANDY_P); Wt.scene.add(HANDY_C);
const handyHalten = (hy, f, kam, dy = 0.25) => { f.updateMatrixWorld(true); const h = Fg.handPos(f, true); hy.visible = true; hy.position.set(h.x, h.y + dy, h.z); hy.lookAt(kam.x, h.y + dy, kam.z); hy.scale.setScalar(f.scale.x / 0.9); };

// ---- Dorfplatz (BUNTDORF), Menge nur auf freiem Pflaster (#49) ----
const PL = (x, z) => { const p = DP(x, 0, z); return [p.x, p.z]; };
const [BRx, BRz] = PL(38, 0), BAEUME = [[20, -18], [56, -18], [20, 18], [56, 18]].map(([x, z]) => PL(x, z)), BAENKE = [[30, -14], [46, -14], [30, 14], [46, 14]].map(([x, z]) => PL(x, z));
const [P0x, P0z] = PL(14, -24), [P1x, P1z] = PL(62, 24);
const PIZZA_ORT = DP(38, 0, 13.5);
const frei = (x, z) => !(Math.hypot(x - BRx, z - BRz) < 9.2 || BAEUME.some(([a, b]) => Math.hypot(x - a, z - b) < 2.8) || BAENKE.some(([a, b]) => Math.abs(x - a) < 2.6 && Math.abs(z - b) < 1.6)
  || x < P0x + 1.2 || x > P1x - 1.2 || z < P0z + 1.2 || z > P1z - 1.2);
const MC = DP(40, 0, 0);
const menge = (t, o = {}) => { Z_.menge = { dx: MC.x, dz: MC.z, armeHoch: (i) => (o.jubel && i % 2 === 0 ? 1 : 0), huepf: (i) => (o.jubel ? 0.45 * Math.max(0, Math.sin(t * 5.2 + i * 1.7)) : 0),
  ohne: (x, z) => !frei(x, z) || (o.ohne ? o.ohne(x, z) : false) }; };
const nahBei = (p, r) => (x, z) => Math.hypot(x - p.x, z - p.z) < r;
const sicht = (a, b, r = 2.6) => (x, z) => { const dx = b.x - a.x, dz = b.z - a.z, L2 = dx * dx + dz * dz; const u = Math.max(0, Math.min(1, ((x - a.x) * dx + (z - a.z) * dz) / L2)); return Math.hypot(x - a.x - u * dx, z - a.z - u * dz) < r; };
const oder = (...f) => (x, z) => f.some(g => g && g(x, z));
// Pizzatürme (5 × 10 = 50) vor dem Brunnen + Lieferando-Roller
const TUERME = [0, 1, 2, 3, 4].map(i => { const s = O.pizzastapel({ n: 10, text: "PIZZA", saat: 30 + i }); Wt.scene.add(s); return s; });
const ROLLER = O.roller({ farbe: "#ff8000", box: "#ff8000" }); Wt.scene.add(ROLLER);
const pizzen = (anteil = 1) => { TUERME.forEach((s, i) => { s.visible = true; const a = (i - 2) * 0.5; s.position.copy(PIZZA_ORT.clone().add(V(Math.sin(a) * 3.2, 0.28, -Math.cos(a) * 1.2 + 0.8)));
  s.children.forEach((k, j) => k.visible = j < Math.round(anteil * 10)); });
  ROLLER.visible = true; ROLLER.position.copy(PIZZA_ORT.clone().add(V(6.8, 0.28, 0.5))); ROLLER.rotation.y = -0.4; };
const OHNE_PIZZA = nahBei(PIZZA_ORT, 8.5);
const platz = (t, o = {}) => { tag(); menge(t, o); };

// =================== Einstellungen ===================
// 0 Hook: Dorfplatz am Morgen – ich im Anzug mit Krawatte (Hände in den Hüften), Papa und Mama mit Schulranzen, schmollend
const H_ICH = DP(38, 0.28, 15.4), H_PAPA = DP(35.7, 0.28, 12.8), H_MAMA = DP(40.3, 0.28, 12.8), KAM_H = DP(38.4, 5.2, 23.6);
const OHNE_H = oder(nahBei(H_ICH, 3), nahBei(H_PAPA, 3.2), nahBei(H_MAMA, 3.2), (x, z) => z > DP(0, 0, 11).z);
sh(E[0] + 0.1, (t, q) => { platz(t, { ohne: OHNE_H }); const tk = wz("kinder", 0);
  stellen(ich, H_ICH, zu(H_ICH, KAM_H), { ges: "ernst", ...HUEFTE });
  stellen(papaR, H_PAPA, zu(H_PAPA, KAM_H) + 0.7, { ges: t > tk - 0.3 ? "kneifen" : "staunen", armL: 0.35, armR: 0.35 });
  stellen(mamaR, H_MAMA, zu(H_MAMA, KAM_H) - 0.7, { ges: t > tk - 0.3 ? "kneifen" : "staunen", armL: 0.35, armR: 0.35 });
  if (t > tk - 0.3) karte("ELTERN = KINDER", "PARENTS = KIDS", "gelb");
  kamera.fahrt(q, KAM_H, KAM_H.clone().add(V(-0.2, -0.3, -1.2)), DP(38, 4.6, 13.5), DP(38, 4.4, 13.5), 60); tagLicht(); });
// 1 Geständnis: Ich halte den Vertrag hoch – Papa (mit Ranzen) unterschreibt sofort, grinst. Zähler 24:00:00
const KAM_V = DP(37.2, 3.6, 22.0);
sh(E[1] + 0.06, (t, q) => { platz(t, { ohne: OHNE_H }); const tu = wz("unterschrieben", 1), tv = wz("vierundzwanzig", 1);
  stellen(ich, H_ICH, zu(H_ICH, KAM_V), { ges: t > tu ? "lachen" : "froh", ...HALTEN_B });
  VERTRAG.userData.setze({ ...VTXT(), unterschrift: t > tu - 0.2 ? B.T({ de: "PAPA", en: "DAD" }) : "" }); blattHoch(VERTRAG, ich, KAM_V, 0.25);
  stellen(papaR, H_PAPA, zu(H_PAPA, KAM_V) + 0.2, { ges: t > tu - 0.3 ? "lachen" : "froh", armR: t > tu - 0.6 ? 1.3 : 0.35, armRz: -0.2, armL: 0.35 });
  if (t > tu - 0.2) plusT(B.T({ de: "UNTERSCHRIEBEN!", en: "SIGNED!" }), "", tu - 0.2, "gruen");
  if (t > tv - 0.3) karte("24:00:00", "24:00:00", "gelb");
  const m = VERTRAG.position.clone().lerp(kopfZiel(papaR, 0), 0.6); kamera.fahrt(q, KAM_V, KAM_V.clone().add(V(0.3, -0.1, -0.7)), m, m, 56); tagLicht(); wisch(t, 1); });
// 2 Sieben Uhr: Ich wecke Papa (Küche, schläft am Tisch) – „Ranzen auf“: Papa geht mit Ranzen über den Platz zur Schule, ich winke
sh(E[2] + 0.06, (t, q) => { const tr = wz("ranzen", 2) - 0.15; uhr("07:00");
  if (t < tr) { kueche(); const u = kl((t - Z[2]) / (tr - Z[2])), wach = t > wz("papa", 2);
    stellen(papaR, RE_K, -Math.PI / 2, { sitz: 1, ges: wach ? "staunen" : "schlaf", kopfNeig: wach ? 0 : 0.35, armL: 0.9, armR: 0.9 });
    const IP = loc(R_K, 3.4, 0, -2.2); stellen(ich, IP, zu(IP, RE_K), { ges: "lachen", armR: 2.5, armRz: -0.2, armL: 0.35 });
    const k = kopfZiel(papaR, -0.6).lerp(kopfZiel(ich, -0.4), 0.4); kamera.fahrt(u, loc(R_K, -3.2, 5.4, 4.8), loc(R_K, -2.8, 5.3, 4.4), k, k, 60); innen(); }
  else { const u = kl((t - tr) / (E[2] + 0.06 - tr)); const p = DP(38, 0.28, 13).lerp(DP(38.6, 0.28, 8.6), u);
    const IP = DP(34.6, 0.28, 16.6); platz(t, { ohne: oder(nahBei(IP, 3), sicht(DP(41.6, 0, 21), p, 3), (x, z) => z > DP(0, 0, 6).z) });
    stellen(papaR, p, Math.PI - 0.1, laufen(t, "muede"));
    stellen(ich, IP, zu(IP, DP(38, 0, 10)), { ges: "lachen", armR: 2.5 + 0.25 * Math.sin(t * 9), armRz: -0.3, armL: 0.35 });
    kamera.fahrt(u, DP(41.6, 4.0, 21.0), DP(41.2, 4.0, 20.2), DP(37.4, 3.0, 11.5), DP(37.6, 3.0, 10.0), 56); tagLicht(); }
  wisch(t, 2); wisch(t, 2, tr - Z[2] + 0.06); });
// 3 Acht Uhr: Papa (mit Ranzen) an der Tafel: 7 · 8 = 65 – Lehrer, Note 6, Kinder lachen
sh(E[3] + 0.06, (t, q) => { Al.raumlicht(KL); uhr("08:00"); const ts = wz("sieben", 3) - 0.2, tn = wz("sechs", 3);
  tafel([t > ts ? (t > tn - 0.5 ? "7 · 8 = 65" : "7 · 8 = ?") : ""]);
  stellen(papaR, TAFEL_P, Math.PI - 0.35, { ges: t > tn - 0.3 ? "angst" : "schwitzen", armR: t < tn - 0.5 ? 2.2 : 0.35, armRz: 0.25, armL: 0.35, kopfDreh: t > tn - 0.3 ? -0.8 : 0 });
  stellen(lehrer, LEHRER_P, zu(LEHRER_P, loc(KL, 0, 0, 2)) - 0.4, { ges: t > tn - 0.3 ? "ernst" : "froh", ...HALTEN_B }); ARB.userData.setze(B.T({ de: "MATHE", en: "MATH" }), EN_ ? "F" : "6");
  if (t > tn - 0.3) blattHoch(ARB, lehrer, loc(KL, 2.6, 4.4, 5.2), 0.2);
  [0, 1, 2].forEach((p, k) => kindSitzt(kinder[k], [0, 2, 4][k], t > tn - 0.3 ? "lachen" : "froh", { armR: t > tn - 0.3 && k === 1 ? 2.6 : 0.6, armL: 0.6 }));
  if (t > tn - 0.3) karte(EN_ ? "GRADE: F" : "NOTE: 6", "GRADE: F", "rot");
  kamera.fahrt(q, loc(KL, 3.4, 4.9, 6.2), loc(KL, 3.2, 4.8, 5.6), loc(KL, 1.6, 3.4, -3.6), loc(KL, 1.6, 3.4, -3.8), 62); licht(0.7, "#fff4e0", 0.4, "#e0f0ff"); wisch(t, 3); });
// 4 Mama (sitzt) vor drei Tellern Brokkoli, ich stehe daneben (Hände in den Hüften)
sh(E[4] + 0.06, (t, q) => { kueche(); const td = wz("drei", 4);
  stellen(mama, RE_K, -Math.PI / 2, { sitz: 1, ges: t > td - 0.3 ? "weinen" : "kneifen", armL: 0.9, armR: 0.9 }); teller();
  stellen(ich, STEH_K, zu(STEH_K, loc(R_K, 0, 0, 3)), { ges: "ernst", ...HUEFTE });
  if (t > td - 0.3) plusT(B.T({ de: "3 × BROKKOLI", en: "3 × BROCCOLI" }), "", td - 0.3, "gruen");
  const m = kopfZiel(mama, -0.8); kamera.fahrt(q, loc(R_K, -3.2, 5.0, 4.4), loc(R_K, -2.8, 4.9, 4.0), m.clone().lerp(loc(R_K, 0.2, 3.0, 0.5), 0.45), m.clone().lerp(loc(R_K, 0.2, 3.0, 0.5), 0.35), 56); innen(); wisch(t, 4); });
// 5 Mama: „Das ist unfair! Ich will Pommes!“ – Nahaufnahme, schmollt, Arme verschränkt
sh(E[5] + 0.06, (t, q) => { kueche(); teller();
  stellen(mama, RE_K, -Math.PI / 2, { sitz: 1, ges: redet(t, "kneifen"), armL: 1.3, armR: 1.3, armLz: 0.6, armRz: -0.6 });
  if (t > wz("pommes", 5) - 0.3) plusT(B.T({ de: "POMMES!", en: "FRIES!" }), "", wz("pommes", 5) - 0.3, "gelb");
  const k = kopfZiel(mama, -0.3); kamera.fahrt(q, k.clone().add(V(-5.4, 0.6, 1.4)), k.clone().add(V(-4.8, 0.5, 1.2)), k, k, 46); innen(); wisch(t, 5); });
// 6 Zwölf Uhr: auf dem Platz, Handy mit Lieferando (50 ×) – „Straße“: Pizzatürme, Nachbarn jubeln, Zähler 0 → 50
const I6 = PIZZA_ORT.clone().add(V(0, 0.28, 4.2)), KAM6 = I6.clone().add(V(0.6, 3.4, 6.6));
sh(E[6] + 0.06, (t, q) => { uhr("12:00"); const tf = wz("fünfzig", 6), ts = wz("straße", 6) - 0.2;
  if (t < ts) { platz(t, { ohne: oder(OHNE_PIZZA, nahBei(I6, 3), (x, z) => z > DP(0, 0, 13).z) });
    stellen(ich, I6, zu(I6, KAM6), { ges: t > tf - 0.3 ? "lachen" : "froh", armR: 1.25, armRz: 0.1, armL: 0.35 });
    handyHalten(HANDY_P, ich, KAM6, 0.35); if (t > tf - 0.3) plusT(B.T({ de: "50 PIZZEN", en: "50 PIZZAS" }), "", tf - 0.3, "gruen");
    const h = HANDY_P.position.clone(), k = kopfZiel(ich, -0.3); kamera.fahrt(kl((t - Z[6]) / (ts - Z[6])), KAM6, KAM6.clone().add(V(-0.3, -0.3, -1.2)), k.clone().lerp(h, 0.35), k.clone().lerp(h, 0.45), 50); tagLicht(); }
  else { platz(t, { jubel: true, ohne: oder(OHNE_PIZZA, nahBei(I6, 3), (x, z) => z > DP(0, 0, 16).z) }); pizzen(kl((t - ts) / 0.8));
    const I6b = PIZZA_ORT.clone().add(V(4.6, 0.28, 3.0)); stellen(ich, I6b, zu(I6b, DP(38.4, 0, 30)), { ges: "lachen", armL: 2.5, armR: 2.5, armLz: 0.2, armRz: -0.2 });
    const n = Math.round(B.zaehlen(t, ts, ts + 0.9, 0, 50)); karte(n + " PIZZEN", n + " PIZZAS", "gruen");
    const u = kl((t - ts) / (E[6] + 0.06 - ts)); kamera.fahrt(u, DP(38.0, 6.0, 23.4), DP(38.2, 7.6, 22.6), DP(39, 2.6, 13.5), DP(39, 2.4, 12.5), 58); tagLicht(); }
  wisch(t, 6); wisch(t, 6, ts - Z[6] + 0.06); });
// 7 Nur eins ist komisch: Papa grinst die ganze Zeit (Klasse, Nahaufnahme, Fragezeichen)
sh(E[7] + 0.06, (t, q) => { Al.raumlicht(KL); tafel(["7 · 8 = 65"]); const tg = wz("grinst", 7);
  const P = loc(KL, 0.6, 0, -4.0); stellen(papaR, P, 0.15, { ges: t > tg - 0.4 ? "lachen" : "froh", armL: 0.35, armR: 0.35 });
  if (t > tg - 0.2) Al.kopfzahl(papaR, "?", { farbe: GOLD, groesse: 0.9, hoehe: 2.2 });
  const k = kopfZiel(papaR, -0.3); kamera.fahrt(q, k.clone().add(V(0.9, 0.3, 6.2)), k.clone().add(V(0.7, 0.2, 5.2)), k, k, 44); licht(0.7, "#fff4e0", 0.4, "#e0f0ff"); Z_.vignette = 0.5; wisch(t, 7); });
// 8 Die ganze Stadt tauscht: Platz voller Menschen, vorn Kinder im Anzug und Erwachsene mit Ranzen
const REIHE_K = [DP(34.5, 0.28, 15.6), DP(37.8, 0.28, 16.4), DP(41.2, 0.28, 15.8)], REIHE_E = [DP(33, 0.28, 11.8), DP(38.6, 0.28, 12.2), DP(43.8, 0.28, 11.6)];
const OHNE_R = (x, z) => [...REIHE_K, ...REIHE_E].some(p => Math.hypot(x - p.x, z - p.z) < 3.0) || z > DP(0, 0, 9).z;
sh(E[8] + 0.06, (t, q) => { platz(t, { ohne: OHNE_R }); const ta = wz("anzug", 8), tr = wz("ranzen", 8);
  anzugKinder.forEach((f, i) => stellen(f, REIHE_K[i], Math.PI + (i - 1) * 0.6, laufen(t + i, "lachen")));
  ranzenEltern.forEach((f, i) => stellen(f, REIHE_E[i], (i - 1) * 0.5 + Math.PI * (i === 1 ? 1 : 0), laufen(t + i * 0.7, i === 1 ? "kneifen" : "muede")));
  karte("GANZE STADT", "WHOLE TOWN", "gelb");
  const u = B.easeIO(q); kamera.fahrt(q, DP(38.4, 4.6, 22.6), DP(38.4, 20, 23.6), DP(38, 3.2, 12), DP(38, 2, 0), 58 + 4 * u); tagLicht(); wisch(t, 8); });
// 9 Fernsehen: die ganze Welt macht mit – 2 Mrd. Eltern in der Schule
sh(E[9] + 0.06, (t, q) => { stube(); tvWelt(); const tz = wz("zwei", 9);
  if (t > tz - 0.3) karte("WELTWEIT", "WORLDWIDE", "gelb");
  kamera.fahrt(q, loc(R_S, 0.2, 3.6, 1.0), loc(R_S, 0.9, 3.4, 1.0), loc(R_S, 6.6, 3.1, 1.0), loc(R_S, 6.6, 3.1, 1.0), 50); innen(0.6); wisch(t, 9); });
// 10 Doch um fünf: Rechnungen – ich (sitze) vor dem Stapel, Zähler läuft ins Minus
sh(E[10] + 0.06, (t, q) => { kueche(); uhr("17:00"); const tm = wz("miete", 10), ts = wz("strom", 10), tp = wz("pizzen", 10);
  stellen(ich, LI_K, Math.PI / 2, { sitz: 1, ges: t > ts - 0.3 ? "angst" : "staunen", armL: 0.9, armR: 0.9 }); rechnungen(t > tm - 0.3 ? 2 : 1);
  const wert = t < tm - 0.3 ? 0 : t < ts - 0.3 ? -1200 : t < tp - 0.3 ? -1350 : -1950; if (t > tm - 0.3) Z_.zaehler = EN_ ? { wert: "−$" + (-wert).toLocaleString("en-US"), einheit: "", farbe: "rot" } : { wert, einheit: " €", farbe: "rot" };
  if (t > tp - 0.3) plusT(B.T({ de: "PIZZEN −600 €", en: "PIZZAS −$600" }), "", tp - 0.3, "rot"); else if (t > ts - 0.3) plusT(B.T({ de: "STROM −150 €", en: "POWER −$150" }), "", ts - 0.3, "rot");
  else if (t > tm - 0.3) plusT(B.T({ de: "MIETE −1.200 €", en: "RENT −$1,200" }), "", tm - 0.3, "rot");
  const k = kopfZiel(ich, -0.4); kamera.fahrt(q, loc(R_K, 2.0, 5.0, -3.8), loc(R_K, 1.6, 4.8, -3.2), k.clone().lerp(loc(R_K, -0.4, 3.8, 1.6), 0.5), k.clone().lerp(loc(R_K, -0.4, 3.8, 1.6), 0.4), 56); innen(); Z_.vignette = 0.5; wisch(t, 10); });
// 11 Papas Chef ruft an: ich halte das Handy (Anruf), Angst – „bis Mitternacht!“
sh(E[11] + 0.06, (t, q) => { kueche(); rechnungen(2); const tm = wz("mitternacht", 11); const KAM = loc(R_K, 0.4, 3.8, -2.4);
  stellen(ich, LI_K, Math.PI / 2 + 0.4, { sitz: 1, ges: t > tm - 0.3 ? "angst" : "staunen", armR: 1.25, armRz: 0.1, armL: 0.9 }); handyHalten(HANDY_C, ich, KAM, 0.3);
  if (t > tm - 0.3) plusT(B.T({ de: "BIS 24:00!", en: "UNTIL MIDNIGHT!" }), "", tm - 0.3, "rot");
  const h = HANDY_C.position.clone(), k = kopfZiel(ich, -0.2); kamera.fahrt(q, KAM, KAM.clone().add(V(-0.6, -0.1, -0.6)), k.clone().lerp(h, 0.5), k.clone().lerp(h, 0.5), 48); innen(); wisch(t, 11); });
// 12 Ich koche, ich putze, ich wasche – „Eltern?“: Papa und Mama zocken auf dem Sofa
sh(E[12] + 0.06, (t, q) => { const tp = wz("putze", 12) - 0.15, te = wz("eltern", 12) - 0.15;
  if (t < tp) { kueche(); const P = loc(R_K, 0.0, 0, 3.0); stellen(ich, P, Math.PI, { ges: "schwitzen", ...HALTEN_B });
    f_teller(ich); const k = kopfZiel(ich, -0.8); kamera.fahrt(kl((t - Z[12]) / (tp - Z[12])), loc(R_K, 0.8, 4.2, -2.2), loc(R_K, 0.7, 4.1, -1.8), k, k, 52); innen(); }
  else if (t < te) { stube(); const P = loc(R_S, 2.6, 0, 3.6), w = Math.sin(t * 9); stellen(ich, P, zu(P, loc(R_S, 6.0, 0, 5.2)) - 0.5, { ges: "schwitzen", armR: 1.0 + 0.2 * w, armL: 1.0 + 0.2 * w, armLz: 0.1, armRz: -0.3 });
    besenHalten(ich, w); elternZocken(t); const k = kopfZiel(ich, -1.3); kamera.fahrt(kl((t - tp) / (te - tp)), loc(R_S, 6.2, 4.4, 5.4), loc(R_S, 6.0, 4.3, 5.1), k, k, 64); innen(); }
  else { stube(); elternZocken(t); const P = loc(R_S, 2.8, 0, 4.4); stellen(ich, P, zu(P, SITZ_PAPA), { ges: "schwitzen", armR: 1.0, armL: 1.0, armLz: 0.1, armRz: -0.3 }); besenHalten(ich, 0);
    if (t > te + 0.2) plusT(B.T({ de: "ZOCKEN!", en: "GAMING!" }), "", te + 0.2, "gelb");
    const m = kopfZiel(papa, -0.6).lerp(kopfZiel(mama, -0.6), 0.5); kamera.fahrt(kl((t - te) / (E[12] + 0.06 - te)), loc(R_S, 5.4, 4.0, 0.6), loc(R_S, 5.0, 3.9, 0.9), m, m, 54); innen(); }
  wisch(t, 12); wisch(t, 12, tp - Z[12] + 0.06); wisch(t, 12, te - Z[12] + 0.06); });
// 13 Papa: „Nur noch fünf Minuten! Bitte!“ – Nahaufnahme mit Controller, ich (Hände in den Hüften) daneben
sh(E[13] + 0.06, (t, q) => { stube(); elternZocken(t, "froh", { papaGes: redet(t, "lachen") }); const P = loc(R_S, 2.2, 0, -1.2);
  stellen(ich, P, zu(P, SITZ_PAPA), { ges: "ernst", ...HUEFTE });
  if (t > wz("fünf", 13) - 0.3) plusT(B.T({ de: "5 MIN?!", en: "5 MIN?!" }), "", wz("fünf", 13) - 0.3, "gelb");
  const k = kopfZiel(papa, -0.3); kamera.fahrt(q, k.clone().add(V(4.6, 0.6, 1.6)), k.clone().add(V(4.0, 0.5, 1.4)), k, k, 46); innen(); wisch(t, 13); });
// 14 Um elf kann ich nicht mehr – ich am Küchentisch, müde, Rechnungsstapel, dunkel
sh(E[14] + 0.06, (t, q) => { kueche(4, "#8a9aff"); uhr("23:00"); rechnungen(2);
  stellen(ich, LI_K, Math.PI / 2, { sitz: 1, ges: t > wz("kind", 14) - 0.4 ? "weinen" : "muede", kopfNeig: 0.25, armL: 0.9, armR: 0.9 });
  const k = kopfZiel(ich, -0.3); kamera.fahrt(q, k.clone().add(V(3.6, 0.5, -3.0)), k.clone().add(V(3.0, 0.4, -2.5)), k, k, 48); innen(0.5, "#c8d0ff"); Z_.vignette = 0.55; wisch(t, 14); });
// 15 Mitternacht: Vertrag vorbei – ich jubele im Wohnzimmer, Konfetti, 00:00:00
sh(E[15] + 0.06, (t, q) => { stube(5, "#d8d8ff"); const te = wz("endlich", 15);
  if (t < wz("vorbei", 15) - 0.3) uhr("00:00"); else karte("00:00:00", "00:00:00", "gruen");
  stellen(ich, S_ICH, zu(S_ICH, KAM_TV), { ges: t > te - 0.3 ? "lachen" : "froh", armL: t > te - 0.3 ? 2.6 : 0.35, armR: t > te - 0.3 ? 2.6 : 0.35, armLz: 0.2, armRz: -0.2, huepf: t > te - 0.3 ? 0.4 * Math.max(0, Math.sin((t - te) * 9)) : 0 });
  if (t > te - 0.3) { Rq.konfettiW.position.copy(loc(R_S, 2.4, -19.5, 3.4)); Rq.konfettiW.scale.set(0.42, 0.3, 0.42); Rq.konfettiSetzen(t - te + 0.3, true); }
  const k = kopfZiel(ich, -0.6); kamera.fahrt(q, KAM_TV, KAM_TV.clone().add(V(-0.6, -0.2, 0)), k, k, 56); innen(0.7, "#e0e0ff"); wisch(t, 15); });
// 16 Papa (ohne Ranzen, Controller weg) hält den Vertrag hoch: „Hast du eigentlich das Kleingedruckte gelesen?“
const P16 = loc(R_S, 1.8, 0, 2.0), I16 = loc(R_S, 3.8, 0, 4.6), KAM16 = loc(R_S, 6.0, 3.9, 0.6);
sh(E[16] + 0.06, (t, q) => { stube(5, "#d8d8ff");
  stellen(papa, P16, zu(P16, KAM16) - 0.2, { ges: redet(t, "lachen"), ...HALTEN_B }); VERTRAG.userData.setze({ ...VTXT(), unterschrift: B.T({ de: "PAPA", en: "DAD" }) }); blattHoch(VERTRAG, papa, KAM16, 0.3);
  stellen(ich, I16, zu(I16, P16), { ges: "staunen", armL: 0.35, armR: 0.35 });
  const k = kopfZiel(papa, -0.2).lerp(VERTRAG.position, 0.4); kamera.fahrt(q, KAM16.clone().add(V(0.3, 0.3, -0.3)), KAM16.clone().add(V(0, 0.2, 0)), k, k, 58); innen(0.5, "#e0e0ff"); Z_.vignette = 0.5; wisch(t, 16); });
// 17 Kleingedrucktes groß (Lupe): „Verlängert sich automatisch – um 1 Jahr“ → letztes Bild: Eltern jubeln mit Controllern, ich im Anzug mit Rechnungen
sh(DAUER + 1, (t, q) => { const tj = wz("jahr", 17), tl = wz("ganzes", 17) - 0.2;
  if (t < tl) { stube(5, "#d8d8ff"); stellen(papa, P16, zu(P16, KAM16) - 0.2, { ges: "lachen", ...HALTEN_B }); VERTRAG.userData.setze({ ...VTXT(), unterschrift: B.T({ de: "PAPA", en: "DAD" }), lupe: true }); blattHoch(VERTRAG, papa, KAM16, 0.3);
    stellen(ich, I16, zu(I16, P16), { ges: "angst", armL: 0.35, armR: 0.35 });
    const v = VERTRAG.position.clone(); kamera.fahrt(kl((t - Z[17]) / (tl - Z[17])), v.clone().lerp(KAM16, 0.7), v.clone().lerp(KAM16, 0.62), v, v, 46); innen(0.5, "#e0e0ff"); }
  else { stube(5, "#d8d8ff"); elternZocken(t, "lachen", { papa: { armR: 2.4, armRz: -0.2 }, mama: { armL: 2.4, armLz: 0.2 } }); karte("365 TAGE", "365 DAYS", "rot");
    const P = loc(R_S, 3.4, 0, 3.7), KF = loc(R_S, 6.0, 4.6, 4.8); stellen(ich, P, zu(P, KF), { ges: "angst", ...HALTEN_B }); RECHN2.visible = true; ich.updateMatrixWorld(true);
    const a = Fg.handPos(ich, true), b = Fg.handPos(ich, false); RECHN2.position.copy(a.add(b).multiplyScalar(0.5)).add(V(0, -0.25, 0)); RECHN2.scale.setScalar(0.6); RECHN2.rotation.set(0, ich.rotation.y, 0);
    const m = kopfZiel(papa, -0.8).lerp(kopfZiel(ich, -0.6), 0.5); kamera.fahrt(kl((t - tl) / (DAUER - tl)), KF, KF.clone().add(V(-0.3, -0.1, -0.2)), loc(R_S, 0.2, 3.0, 1.0), loc(R_S, 0.2, 3.0, 1.0), 62); innen(0.5, "#e0e0ff"); }
  Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[17] - 0.06) + B.wisch(t, tl + 0.06); });

// Teller beim Kochen in beiden Händen, Besen in der rechten Hand (schwingt beim Putzen)
function f_teller(f) { f.updateMatrixWorld(true); const a = Fg.handPos(f, true), b = Fg.handPos(f, false); SCH_KOCH.visible = true; SCH_KOCH.position.copy(a.add(b).multiplyScalar(0.5)).add(V(0, -0.1, 0)); SCH_KOCH.rotation.set(0, 0, 0); SCH_KOCH.scale.setScalar(0.9); }
function besenHalten(f, w) { f.updateMatrixWorld(true); const h = Fg.handPos(f, true), ry = f.rotation.y + 0.35 * w;   // Borsten schräg vor mir auf dem Boden, Stiel endet in der Hand
  const b = V(h.x + Math.sin(ry) * 1.7, 0.05, h.z + Math.cos(ry) * 1.7), d = h.clone().sub(b), L = d.length(); BESEN.visible = true; BESEN.position.copy(b);
  BESEN.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); BESEN.scale.setScalar((L + 0.3) / 4.5); }

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [VERTRAG, tvBild, PAD, PAD2, ARB, ...TELLER, RECHN, RECHN2, SCH_KOCH, BESEN, HANDY_P, HANDY_C, ...TUERME, ROLLER].forEach(o => o.visible = false);
  RECHN2.scale.setScalar(1); Rq.konfettiW.position.set(0, 0, 0); Rq.konfettiW.scale.set(1, 1, 1); Rq.konfettiSetzen(t, false); } });
