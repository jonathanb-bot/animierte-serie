// Folge 12 „Gemüse“ – eigenständige Folge (#45, #47, #48; aktuell.md 05.12.): In meiner Stadt bekommst du 50 € für jedes Gemüse,
// aber jede Süßigkeit macht dich ein Jahr älter. Satz 2 = Geständnis: gestern eine ganze Tüte Gummibärchen (40 Stück) → heute bin ich 51.
// Offene Frage: der einzige Weg zurück, den jedes Kind hasst. Eskalation: ich (51, Lehrer jünger als ich) → Papa (300 Karotten, +15.000 €,
// will einen Ferrari) → Stadt (Gemüse ausverkauft, 5.000 Leute für eine Gurke) → Welt (Halloween abgesagt). Tiefpunkt: Freunde nennen mich Opa.
// Wendung: Kleingedrucktes am Rathaus – jeder Rosenkohl macht dich ein Jahr jünger (nur die Rosenkohl-Kiste am Stand ist nie leer).
// 40 Rosenkohl: +2.000 € und wieder 11. Schluss: Opa isst 90 Rosenkohl, ist 8 und sitzt neben mir in der Klasse („Darf ich abschreiben?“).
// Neue Elemente (Bibliothek): O.gemuese (Karotte, Brokkoli, Gurke, Tomate, Rosenkohl), O.schuessel, O.tuete (Gummibärchen), O.gummibaer,
// O.bonbon, O.marktstand({ware: "gemuese"}) mit einzeln leerbaren Kisten, Figuren-Option bart (alter Ich mit grauem Bart).
// Realistisch (#46): Gemüse liegt auf Tisch/Theke (y = Tischplatte), Menge nur hinter dem Stand in der Schlange, niemand im Stand.
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
const EN = { gemüse: "vegetable", süßigkeit: "candy", jahr: "year", älter: "older", gummibärchen: "gummy", vierzig: "forty", einundfünfzig: "fifty", schule: "school",
  lehrer: "teacher", sie: "sir", weg: "way", hasst: "hates", karotten: "carrots", fünfzehntausend: "thousand", ferrari: "ferrari", ausverkauft: "out", fünftausend: "thousand",
  gurke: "cucumber", welt: "world", halloween: "halloween", opa: "grandpa", rathaus: "hall", kleingedruckte: "print", rosenkohl: "sprout", jünger: "younger",
  rosenkohl14: "sprouts", gelesen: "read", zweitausend: "thousand", elf: "eleven", neunzig: "ninety", acht: "eight", klasse: "class", abschreiben: "copy" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const betrag = (n) => { const s = Math.abs(Math.round(n)).toLocaleString(EN_ ? "en-US" : "de-DE"); return (n < 0 ? "−" : "") + (EN_ ? "$" + s : s + " €"); };
const geld = (wert, farbe) => { Z_.zaehler = { wert: betrag(wert), einheit: "", farbe: farbe ?? (wert < 0 ? "rot" : "gruen") }; };
const plus = (text, t0, farbe = "gruen") => { Z_.plus = { text, t0, farbe }; };
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en }), einheit: "", farbe }; };
const GRUEN = "#4ef07a", ROT = "#ff4a4a", GOLD = "#ffd23a", WEISS = "#ffffff";
const alter = (f, n, farbe = WEISS, o = {}) => Al.kopfzahl(f, String(Math.round(n)), { farbe, groesse: 0.75, ...o });

const S = { struktur: true };
const ICH_O = { haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", schuhe: "#e8e8e8", kapuze: true, ...S };
const ich = Fg.figur({ ...ICH_O, haare: "#5a3418", frisur: "strubbel", skala: 0.78 });
const ichAlt = Fg.figur({ ...ICH_O, haare: "#d4d4d4", frisur: "strubbel", brille: true, bart: true, skala: 1.0 });
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S });
const opaKind = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#8a5a3a", frisur: "kurz", brille: true, skala: 0.74, ...S });
const lehrer = Fg.figur({ haut: "#e8b890", hemd: "#f4f4f4", jacke: "#4a5a7a", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.05, ...S });
const KIND = [["#e84a4a", "kurz", "#1a1010"], ["#f2c21a", "zopf", "#c8864a"], ["#4ab84a", "strubbel", "#3a2414"], ["#c85ae8", "dutt", "#7a3a1a"]]
  .map(([hemd, frisur, haare], i) => Fg.figur({ haut: ["#f0c8a0", "#c88a5a", "#e8b890", "#8a5a3a"][i], hemd, hose: "#2a3a5a", haare, frisur, skala: 0.78, ...S }));
const ALLE_F = [ich, ichAlt, mama, papa, opa, opaKind, lehrer, ...KIND];

const DP = Al.BUNTDORF.pos, R_K = Al.KUECHE, R_S = Al.STUBE, KL = Al.KLASSE;
const loc = (R, x, y, z) => V(R.g.position.x + x, y, R.g.position.z + z);
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const nacht = () => { Wt.U.uTag.value = 0; Wt.U.uWolken.value = 0; };
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const innen = (st = 0.6, farbe = "#ffe8d0") => licht(st, farbe, 0.4, "#f0d0ff");
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;
const kopfZiel = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
const redet = (t, ges = "froh") => (Fg.mund(t) === "reden" ? "reden" : ges);
const zaehlen = (t, t0, t1, a, b) => B.zaehlen(t, t0, t1, a, b);

// ---- Küche: Tischplatte y 2,85 (Tisch bei Küche-lokal (0 | 0,5)); ich links (Blick +x), Papa/Opa rechts (Blick −x) ----
const TISCH_Y = 2.85;
const ICH_K = loc(R_K, -2.75, -0.03, 0.5), RE_K = loc(R_K, 2.75, -0.03, 0.5), MAMA_K = loc(R_K, 0.9, 0, -2.3), STEH_K = loc(R_K, 2.4, 0, -2.4);
const kueche = (st = 9, farbe = null) => { Al.raumlicht(R_K, st, farbe); R_K.schale.visible = false; };
const sitztLinks = (f, ges, o = {}) => stellen(f, ICH_K, Math.PI / 2, { sitz: 1, ges, armL: 0.9, armR: 0.9, ...o });
const sitztRechts = (f, ges, o = {}) => stellen(f, RE_K, -Math.PI / 2, { sitz: 1, ges, armL: 0.9, armR: 0.9, ...o });
const KAM_L = (q, fov = 56) => kamera.fahrt(q, loc(R_K, 3.6, 5.4, 4.6), loc(R_K, 3.2, 5.2, 4.2), loc(R_K, -2.2, 3.1, 0.3), loc(R_K, -2.2, 3.1, 0.3), fov);
const KAM_R = (q, fov = 56) => kamera.fahrt(q, loc(R_K, -3.6, 5.4, 4.6), loc(R_K, -3.2, 5.2, 4.2), loc(R_K, 2.2, 3.3, 0.3), loc(R_K, 2.2, 3.3, 0.3), fov);
const legen = (o, x, z, ry = 0, s = 1) => { o.visible = true; o.position.copy(loc(R_K, x, TISCH_Y, 0.5 + z)); o.rotation.set(0, ry, 0); o.scale.setScalar(s); return o; };
const BROK = O.gemuese({ art: "brokkoli" }); Wt.scene.add(BROK);
const BON = O.bonbon({ farbe: "#e84ac8" }); Wt.scene.add(BON);
const TUETE = O.tuete({ text: B.T({ de: "GUMMIBÄRCHEN", en: "GUMMY BEARS" }), offen: true }); Wt.scene.add(TUETE);
const BAEREN = ["#ffd23a", "#4ad86a", "#ff5a3a", "#ff8a3a", "#f2f2f2", "#ff5a3a", "#4ad86a"].map(c => { const b = O.gummibaer({ farbe: c }); Wt.scene.add(b); return b; });
const KAROTTEN = Array.from({ length: 14 }, (_, i) => { const k = O.gemuese({ art: "karotte", saat: i + 3 }); Wt.scene.add(k); return k; });
const HAND_K = O.gemuese({ art: "karotte", saat: 40 }); Wt.scene.add(HAND_K);
const inHand = (o, f, rechts = true, dy = -0.15) => { f.updateMatrixWorld(true); o.visible = true; o.position.copy(Fg.handPos(f, rechts)).add(V(0, dy, 0)); o.rotation.set(0, f.rotation.y + Math.PI / 2, 0.9); o.scale.setScalar(f.scale.x / 0.9); };
const SCH_ICH = O.schuessel({ art: "rosenkohl", n: 26 }); Wt.scene.add(SCH_ICH);
const SCH_OPA = O.schuessel({ art: "rosenkohl", n: 34, radius: 1.0 }); Wt.scene.add(SCH_OPA);
const aufessen = (sch, anteil) => { const n = sch.userData.stuecke.length; sch.userData.stuecke.forEach((s, i) => s.visible = i >= Math.round(anteil * n)); };
const HAND_R = O.gemuese({ art: "rosenkohl", saat: 50 }); Wt.scene.add(HAND_R);

// ---- Kinderzimmer (Morgen): Zimmer-lokal, Bett x −4,3…−0,1 ----
const zm = Rq.zimmer; const ZI = (x, y, z) => { zm.updateMatrixWorld(true); return V(x, y, z).applyMatrix4(zm.matrixWorld); };
const zimmerMorgen = () => { Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAus; Rq.ZIMMER.licht.intensity = 7; Rq.ZIMMER.licht.color.set("#ffe8c8"); Wt.hemi.intensity = 0.8; Wt.hemi.color.set("#c8d8ff"); };

// ---- Klasse ----
const sitzen = (f, p, ges, o = {}) => { f.visible = true; f.position.set(KL.plaetze[p].x, -0.05, KL.plaetze[p].z - 0.2); f.rotation.set(0, Math.PI, 0); Fg.pose(f, { sitz: 1, ges, ...o }); };
const tafel = (zeilen) => Al.schreibe(KL.tafel, zeilen, { kreide: true, font: "700 120px 'Inter Display', sans-serif" });

// ---- Stube: Fernseher mit Nachrichten, Opa im Sessel ----
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.9, px: 1024 }); Wt.scene.add(tvBild);
const TV = () => { R_S.tv.updateMatrixWorld(true); tvBild.position.copy(R_S.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R_S.tv.getWorldQuaternion(new B.THREE.Quaternion())); tvBild.visible = true;
  tvBild.userData.zeichne((x, w, h) => { const v = x.createLinearGradient(0, 0, 0, h); v.addColorStop(0, "#1a1030"); v.addColorStop(1, "#3a1a10"); x.fillStyle = v; x.fillRect(0, 0, w, h);
    // Kürbis mit rotem Verbotskreis
    const cx = w * 0.5, cy = h * 0.42, r = h * 0.24; x.fillStyle = "#f08a1a"; for (const dx of [-0.5, 0, 0.5]) { x.beginPath(); x.ellipse(cx + dx * r * 0.9, cy, r * 0.62, r * 0.82, 0, 0, 7); x.fill(); }
    x.fillStyle = "#3a8a3a"; x.fillRect(cx - r * 0.08, cy - r * 1.05, r * 0.16, r * 0.3); x.fillStyle = "#2a1406"; for (const s of [-1, 1]) { x.beginPath(); x.moveTo(cx + s * r * 0.45, cy - r * 0.3); x.lineTo(cx + s * r * 0.2, cy - r * 0.05); x.lineTo(cx + s * r * 0.6, cy - r * 0.05); x.fill(); }
    x.beginPath(); x.moveTo(cx - r * 0.5, cy + r * 0.25); x.quadraticCurveTo(cx, cy + r * 0.65, cx + r * 0.5, cy + r * 0.25); x.fill();
    x.strokeStyle = "#e82a2a"; x.lineWidth = h * 0.045; x.beginPath(); x.arc(cx, cy, r * 1.25, 0, 7); x.stroke(); x.beginPath(); x.moveTo(cx - r * 0.88, cy - r * 0.88); x.lineTo(cx + r * 0.88, cy + r * 0.88); x.stroke();
    x.fillStyle = "#c82a2a"; x.fillRect(0, h * 0.78, w, h * 0.22); x.fillStyle = "#ffffff"; let px = Math.round(h * 0.13); x.font = `900 ${px}px 'Inter Display', Inter, sans-serif`; x.textAlign = "center"; x.textBaseline = "middle";
    const txt = B.T({ de: "HALLOWEEN ABGESAGT", en: "HALLOWEEN CANCELED" }); while (x.measureText(txt).width > w * 0.92) { px -= 4; x.font = `900 ${px}px 'Inter Display', Inter, sans-serif`; } x.fillText(txt, w / 2, h * 0.89 + 2);
    x.fillStyle = "#ffffff"; x.fillRect(w * 0.03, h * 0.05, w * 0.16, h * 0.1); x.fillStyle = "#c82a2a"; x.font = `900 ${Math.round(h * 0.07)}px 'Inter Display', Inter, sans-serif`; x.fillText("LIVE", w * 0.11, h * 0.1 + 2); }, "tv" + B.SPRACHE); };
const OPA_S = loc(R_S, -5.25, 0.3, 0.5);

// ---- Buntdorf: Gemüsestand auf der Hauptstraße (Front nach −z), Schlange davor ----
const STAND = O.marktstand({ name: B.T({ de: "GEMÜSE", en: "VEGGIES" }), markise: ["#ffffff", "#3aa84a"], ware: "gemuese" }); STAND.position.copy(DP(0, 0.05, 44)); STAND.rotation.y = Math.PI; Wt.scene.add(STAND);
const KISTEN = STAND.userData.kisten;
const leer = (alle = true) => Object.entries(KISTEN).forEach(([art, g]) => g.visible = !alle || art === "rosenkohl");
const AUSV = Al.leinwand(3.6, 1.0, { px: 768 }); Wt.scene.add(AUSV);
Al.schreibe(AUSV, [B.T({ de: "AUSVERKAUFT", en: "SOLD OUT" })], { bg: "#e82a2a", fg: "#ffffff", font: "900 150px 'Inter Display', Inter, sans-serif" });
const ausvSetzen = () => { STAND.updateMatrixWorld(true); AUSV.visible = true; AUSV.position.copy(STAND.localToWorld(V(-0.4, 1.35, 0.83))); AUSV.rotation.set(0, Math.PI, 0); };
const GURKE = O.gemuese({ art: "gurke" }); Wt.scene.add(GURKE);
const kistePos = (art) => { STAND.updateMatrixWorld(true); return KISTEN[art].getWorldPosition(V(0, 0, 0)); };
const Q_X = DP(0, 0, 0).x;

// ---- Rathaus mit Aushang (Gesetz + Kleingedrucktes) ----
const RATHAUS = O.schule({ name: B.T({ de: "RATHAUS", en: "CITY HALL" }), banner: B.T({ de: "GESETZE", en: "LAWS" }) }); RATHAUS.position.copy(DP(-72, 0.05, -28)); Wt.scene.add(RATHAUS);
const AUSHANG = Al.leinwand(3.6, 4.6, { px: 1024 }); AUSHANG.position.copy(DP(-64.5, 5.4, -20.55)); Wt.scene.add(AUSHANG);
const AUSH_P = DP(-64.5, 5.4, -20.55);
AUSHANG.userData.zeichne((x, w, h) => { x.fillStyle = "#f8f4e6"; x.fillRect(0, 0, w, h); x.strokeStyle = "#1e2a5a"; x.lineWidth = 16; x.strokeRect(10, 10, w - 20, h - 20);
  x.fillStyle = "#1e2a5a"; x.fillRect(10, 10, w - 20, h * 0.15); x.textAlign = "center"; x.textBaseline = "middle";
  const zeile = (txt, y, px, farbe, gew = 900) => { x.fillStyle = farbe; let p = px; x.font = `${gew} ${p}px 'Inter Display', Inter, sans-serif`; while (x.measureText(txt).width > w * 0.86 && p > 10) { p -= 2; x.font = `${gew} ${p}px 'Inter Display', Inter, sans-serif`; } x.fillText(txt, w / 2, y); };
  zeile(B.T({ de: "GESETZ DER STADT", en: "TOWN LAW" }), h * 0.085, 96, "#ffd23a");
  zeile(B.T({ de: "GEMÜSE", en: "VEGETABLE" }), h * 0.27, 110, "#2a8a3a"); zeile(B.T({ de: "+50 €", en: "+$50" }), h * 0.38, 130, "#2a8a3a");
  zeile(B.T({ de: "SÜSSIGKEIT", en: "CANDY" }), h * 0.53, 110, "#c82a2a"); zeile(B.T({ de: "+1 JAHR", en: "+1 YEAR" }), h * 0.64, 130, "#c82a2a");
  x.strokeStyle = "rgba(30,42,90,0.25)"; x.lineWidth = 3; x.beginPath(); x.moveTo(w * 0.15, h * 0.75); x.lineTo(w * 0.85, h * 0.75); x.stroke();
  // Kleingedrucktes ganz unten rechts
  x.textAlign = "right"; x.fillStyle = "#3a3a4a"; x.font = "600 19px 'Inter Display', Inter, sans-serif";
  x.fillText(B.T({ de: "* Jeder Rosenkohl macht dich ein Jahr jünger.", en: "* Every Brussels sprout makes you one year younger." }), w * 0.9, h * 0.935); }, "aushang" + B.SPRACHE);
// Kleingedrucktes vergrößert (Lupen-Einblendung): eigene Tafel direkt vor dem Aushang
const LUPE = Al.leinwand(3.2, 0.9, { leuchtet: true, hell: 1.0, px: 1024 }); Wt.scene.add(LUPE);
Al.schreibe(LUPE, [B.T({ de: "ROSENKOHL = −1 JAHR", en: "SPROUT = −1 YEAR" })], { bg: "#fff6c8", fg: "#2a6a2a", font: "900 120px 'Inter Display', Inter, sans-serif" });
const ROSE_LUPE = O.gemuese({ art: "rosenkohl", saat: 9 }); Wt.scene.add(ROSE_LUPE);

// =================== Einstellungen ===================
// 0 Hook: Küche – Brokkoli vor mir: „+50 € / GEMÜSE“; dann Bonbon: „SÜSSIGKEIT = +1 JAHR“ (Zahl 11 über meinem Kopf)
sh(E[0] + 0.1, (t, q) => { kueche(); const tg = wz("gemüse", 0), ts = wz("süßigkeit", 0);
  sitztLinks(ich, t > ts ? "staunen" : t > tg ? "lachen" : "froh", t > tg && t < ts ? { armR: 1.4 } : {}); alter(ich, 11);
  legen(BROK, -1.5, -0.55); if (t > ts - 0.4) legen(BON, -1.3, -0.6, 0.3, 2.2);
  if (t > ts - 0.2) karte("SÜSSIGKEIT = +1 JAHR", "CANDY = +1 YEAR", "rot"); else if (t > tg - 0.3) karte("GEMÜSE = +50 €", "VEGGIE = +$50", "gruen");
  KAM_L(q); innen(); });
// 1 Geständnis: Küche nachts, offene Tüte Gummibärchen, Bärchen auf dem Tisch, ich kaue glücklich
sh(E[1] + 0.06, (t, q) => { nacht(); kueche(4, "#8a9aff"); sitztLinks(ich, redet(t, "lachen"), { armR: 1.3 + 0.25 * Math.sin(t * 5), armL: 0.9 }); alter(ich, 11);
  legen(TUETE, -1.2, -0.3, Math.PI / 2 + 0.2, 1.0); BAEREN.forEach((b, i) => legen(b, -1.5 + (i % 4) * 0.35, 0.2 + Math.floor(i / 4) * 0.4, i, 1.3));
  const k = kopfZiel(ich, -0.9); kamera.fahrt(q, V(k.x + 2.4, k.y + 1.6, k.z + 4.4), V(k.x + 2.1, k.y + 1.4, k.z + 3.9), V(k.x + 0.6, k.y + 0.7, k.z), V(k.x + 0.6, k.y + 0.7, k.z), 54); licht(0.55, "#a0b0ff", 0.6, "#8aa0ff"); Z_.vignette = 0.5; wisch(t, 1); });
// 2 Vierzig Stück → heute Morgen bin ich 51: Kinderzimmer, alter Ich mit grauem Bart im Kinderpulli, Zahl springt 11 → 51
sh(E[2] + 0.06, (t, q) => { zimmerMorgen(); Rq.weckerZeichnen("07:00"); const tv = wz("vierzig", 2), te = wz("einundfünfzig", 2);
  stellen(ichAlt, ZI(1.4, 0, 1.6), zm.rotation.y + Math.PI + 0.5, { ges: t > te ? "staunen" : "froh", armL: 0.3, armLz: t > te ? 0.5 : 0, armR: 0.3, armRz: t > te ? -0.5 : 0 });
  alter(ichAlt, t < te - 0.2 ? 11 : zaehlen(t, te - 0.2, te + 0.4, 11, 51), t > te - 0.2 ? ROT : WEISS);
  if (t > tv - 0.2) karte("+40 JAHRE", "+40 YEARS", "rot");
  kamera.fahrt(q, ZI(1.0, 4.6, -4.2), ZI(1.1, 4.4, -3.4), ZI(1.2, 4.4, 2.4), ZI(1.2, 4.4, 2.4), 56); innen(0.6); wisch(t, 2); });
// 3 Mama: „Trotzdem gehst du in die Schule!“ (Küche, zeigt zur Tür; alter Ich daneben)
sh(E[3] + 0.06, (t, q) => { kueche(); stellen(mama, MAMA_K, -0.95, { ges: redet(t, "ernst"), armL: 0.3, armR: 1.2, armRz: -0.7 });
  stellen(ichAlt, STEH_K, zu(STEH_K, MAMA_K), { ges: "traurig", armL: 0.3, armR: 0.3 }); alter(ichAlt, 51, ROT);
  kamera.fahrt(q, loc(R_K, -1.4, 5.2, 4.8), loc(R_K, -1.0, 5.0, 4.4), loc(R_K, 1.6, 3.5, -2.3), loc(R_K, 1.6, 3.5, -2.3), 58); innen(); wisch(t, 3); });
// 4 Mein Lehrer ist jünger als ich (34 vs. 51) – er sagt Sie zu mir: Klasse, ich riesig mit Bart zwischen den Kindern
sh(E[4] + 0.06, (t, q) => { tag(); Al.raumlicht(KL); tafel([B.T({ de: "GUTEN MORGEN,", en: "GOOD MORNING," }), B.T({ de: "HERR SCHÜLER!", en: "SIR!" })]);
  const lp = loc(KL, -2.4, 0, -1.6); stellen(lehrer, lp, zu(lp, loc(KL, 0, 0, 0.2)), { ges: redet(t, "froh"), armR: 1.4, armRz: -0.2 }); alter(lehrer, 34, GOLD, { hoehe: 2.1 });
  sitzen(ichAlt, 3, "schwitzen"); alter(ichAlt, 51, ROT, { hoehe: 2.1 }); sitzen(KIND[0], 0, "lachen"); sitzen(KIND[1], 5, "staunen"); sitzen(KIND[2], 4, "lachen");
  kamera.fahrt(q, loc(KL, 3.2, 6.8, -6.7), loc(KL, 3.0, 6.6, -6.4), loc(KL, -1.0, 3.6, -0.6), loc(KL, -1.0, 3.6, -0.6), 70); licht(0.6, "#fff4e4", 0.4, "#e0f0ff"); wisch(t, 4); });
// 5 Es gibt nur einen Weg zurück, den jedes Kind hasst: Rathaus, goldenes „?“ vor dem Aushang
sh(E[5] + 0.06, (t, q) => { tag(); Al.kopfzahl(AUSH_P.clone().add(V(0, 0.2, 0.6)), "?", { farbe: GOLD, groesse: 1.4, hoehe: 0 });
  kamera.fahrt(q, DP(-60, 5.4, 4), DP(-61.5, 5.6, -2), DP(-66, 5.6, -21), DP(-65.5, 5.4, -21), 56); tagLicht(); Z_.vignette = 0.45; wisch(t, 5); });
// 6 Papa isst dreihundert Karotten: Berg auf dem Tisch, Zähler 0 → 15.000 €
sh(E[6] + 0.06, (t, q) => { kueche(); const tk = wz("karotten", 6), tf = wz("fünfzehntausend", 6);
  sitztRechts(papa, t > tf ? "lachen" : redet(t, "froh"), { armR: 1.4 + 0.3 * Math.sin(t * 6), armL: 0.9 }); inHand(HAND_K, papa, true);
  KAROTTEN.forEach((k, i) => legen(k, 0.5 + (i % 4) * 0.32, -0.6 + Math.floor(i / 4) * 0.36, 0.2 + i * 0.4, 0.6));
  geld(zaehlen(t, tk - 0.2, tf + 0.3, 0, 15000)); if (t > tf) plus("+" + betrag(15000), tf);
  KAM_R(q); innen(); wisch(t, 6); });
// 7 Papa: „Noch zehn Karotten, dann kaufe ich einen Ferrari!“ (steht, Karotte hoch)
sh(E[7] + 0.06, (t, q) => { kueche(); stellen(papa, STEH_K, 0.1, { ges: redet(t, "lachen"), armL: 0.4, armR: 2.5, armRz: -0.2 }); inHand(HAND_K, papa, true, -0.05); geld(15000);
  const tf = wz("ferrari", 7); if (t > tf - 0.2) karte("FERRARI", "FERRARI", "rot");
  const k = kopfZiel(papa, -0.2); kamera.fahrt(q, loc(R_K, 1.6, 5.0, 3.8), loc(R_K, 1.7, 4.9, 3.4), k, k, 56); innen(); wisch(t, 7); });
// 8 Bald ist das Gemüse ausverkauft: leere Kisten am Stand, Schild „AUSVERKAUFT“ (nur die Rosenkohl-Kiste ist voll – Hinweis)
sh(E[8] + 0.06, (t, q) => { tag(); leer(true); ausvSetzen(); if (t > wz("ausverkauft", 8) - 0.3) karte("AUSVERKAUFT", "SOLD OUT", "rot");
  kamera.fahrt(q, DP(3.5, 5.2, 33), DP(2.6, 5.0, 35.5), DP(0.4, 3.8, 44), DP(0.4, 3.8, 44), 58); tagLicht(); wisch(t, 8); });
// 9 Fünftausend Leute stehen für eine einzige Gurke an: Schlange auf der Hauptstraße, Gurke auf der Theke
sh(E[9] + 0.06, (t, q) => { tag(); leer(true); STAND.updateMatrixWorld(true); GURKE.visible = true; GURKE.position.copy(STAND.localToWorld(V(-0.9, 2.3, 0.4))); GURKE.rotation.set(0, 0.2, 0); GURKE.scale.setScalar(1.4);
  Z_.menge = { dx: Q_X, dz: DP(0, 0, 18).z, ohne: (x, z) => Math.abs(x - Q_X) > 2.4 || z > DP(0, 0, 40.5).z };
  if (t > wz("fünftausend", 9) - 0.3) karte("5.000", "5,000", "gelb");
  kamera.fahrt(q, DP(5.6, 3.3, 45.5), DP(5.5, 3.2, 44.8), DP(3.8, 2.4, 35.5), DP(3.8, 2.4, 34.8), 60); tagLicht(); wisch(t, 9); });
// 10 Auf der ganzen Welt wird Halloween abgesagt: Nachrichten im Fernseher, Opa (98) im Sessel
sh(E[10] + 0.06, (t, q) => { Al.raumlicht(R_S, 6); TV(); const op = loc(R_S, 2.8, 0.07, -0.2); stellen(opa, op, zu(op, loc(R_S, 6.5, 0, 1)), { ges: "staunen", armL: 0.35, armR: 0.35 }); alter(opa, 98);
  if (t > wz("welt", 10) - 0.3) karte("WELTWEIT", "WORLDWIDE", "gelb");
  kamera.fahrt(q, loc(R_S, -3.8, 5.6, 4.4), loc(R_S, -3.2, 5.4, 4.0), loc(R_S, 4.2, 3.0, 0.6), loc(R_S, 4.4, 3.0, 0.6), 64); innen(0.7); wisch(t, 10); });
// 11 Meine Freunde nennen mich jetzt Opa: Dorfplatz, drei Kinder lachen und zeigen auf mich
const HK = DP(37, 4.2, 23.2), ICH_H = DP(36.7, 0.28, 16.0);
sh(E[11] + 0.06, (t, q) => { tag(); stellen(ichAlt, ICH_H, zu(ICH_H, HK), { ges: "traurig", armL: 0.3, armR: 0.3, neig: 0.08 }); alter(ichAlt, 51, ROT);
  [[33.6, 12.4], [40.0, 12.6], [36.9, 10.6]].forEach(([x, z], i) => { const p = DP(x, 0.28, z); stellen(KIND[i], p, zu(p, ICH_H), { ges: "lachen", armR: 1.5 + 0.1 * Math.sin(t * 5 + i), armRz: -0.1, huepf: 0.05 * Math.abs(Math.sin(t * 6 + i)) }); });
  if (t > wz("opa", 11) - 0.3) karte("„OPA!“", "\"GRANDPA!\"", "rot");
  kamera.fahrt(q, HK, DP(36.9, 4.0, 22.6), DP(36.7, 3.4, 12), DP(36.7, 3.4, 11.6), 62); tagLicht(); wisch(t, 11); });
// 12 Doch dann finde ich am Rathaus das Kleingedruckte: ich vor dem Aushang, Kamera fährt auf die unterste Zeile
sh(E[12] + 0.06, (t, q) => { tag(); const p = DP(-67.6, 0.05, -17.2); stellen(ichAlt, p, zu(p, AUSH_P) , { ges: "staunen", armL: 0.3, armR: 0.3 }); alter(ichAlt, 51, ROT);
  kamera.fahrt(q, DP(-62.0, 5.8, -9.0), DP(-63.6, 5.0, -15.0), AUSH_P.clone().add(V(0, -0.3, 0)), AUSH_P.clone().add(V(0.7, -2.0, 0)), 50); tagLicht(); wisch(t, 12); });
// 13 Jeder Rosenkohl macht dich ein Jahr jünger: Kleingedrucktes, davor leuchtet die vergrößerte Zeile auf, Rosenkohl daneben
sh(E[13] + 0.06, (t, q) => { tag(); const tr = wz("rosenkohl", 13) - 0.3; const zl = AUSH_P.clone().add(V(0.7, -2.0, 0.02));
  const u = kl((t - tr) / 0.3); LUPE.visible = true; LUPE.position.copy(zl.clone().add(V(-0.7, 0.9, 0.5))); LUPE.scale.setScalar(0.02 + 0.6 * u);
  ROSE_LUPE.visible = u > 0.5; ROSE_LUPE.position.copy(zl.clone().add(V(-0.7, 0.1, 0.7))); ROSE_LUPE.scale.setScalar(1.6);
  const z = zl.clone().add(V(-0.7, 0.75, 0)); kamera.fahrt(q, z.clone().add(V(0.2, 0.3, 5.4)), z.clone().add(V(0.1, 0.25, 4.6)), z, z, 46); tagLicht(); Z_.vignette = 0.4; wisch(t, 13); });
// 14 Keiner hat es gelesen, weil keiner Rosenkohl isst: alle Kisten leer – nur die Rosenkohl-Kiste ist voll, „0 VERKAUFT“
sh(E[14] + 0.06, (t, q) => { tag(); leer(true); ausvSetzen(); const k = kistePos("rosenkohl");
  if (t > wz("rosenkohl", 14) - 0.3) karte("ROSENKOHL: 0 VERKAUFT", "SPROUTS: 0 SOLD", "gelb");
  kamera.fahrt(q, k.clone().add(V(1.2, 2.0, -4.6)), k.clone().add(V(0.9, 1.6, -3.6)), k.clone().add(V(0, 0.3, 0)), k.clone().add(V(0, 0.2, 0)), 50); tagLicht(); wisch(t, 14); });
// 15 Ich esse vierzig Rosenkohl: Zähler +2.000 €, Zahl über dem Kopf 51 → 11, am Ende bin ich wieder ich (Konfetti)
sh(E[15] + 0.06, (t, q) => { kueche(10); const t0 = Z[15] + 0.3, tz = wz("zweitausend", 15), te = wz("elf", 15); const jung = t > te - 0.15;
  const f = jung ? ich : ichAlt; sitztLinks(f, jung ? "lachen" : (Math.sin(t * 9) > 0 ? "kneifen" : "schwitzen"), jung ? { armL: 2.5, armR: 2.5, armLz: 0.3, armRz: -0.3 } : { armR: 1.3 + 0.3 * Math.abs(Math.sin(t * 7)) });
  if (!jung) inHand(HAND_R, f, true, -0.1);
  SCH_ICH.visible = true; SCH_ICH.position.copy(loc(R_K, -1.45, TISCH_Y, 0.5)); SCH_ICH.scale.setScalar(0.55); aufessen(SCH_ICH, kl((t - t0) / (te - 0.15 - t0)));
  alter(f, jung ? 11 : zaehlen(t, t0, te - 0.15, 51, 12), jung ? GRUEN : ROT); geld(zaehlen(t, t0, tz + 0.2, 0, 2000)); if (t > tz) plus("+" + betrag(2000), tz);
  Rq.konfettiW.position.copy(loc(R_K, -2.0, -19.5, 0.5)); Rq.konfettiW.scale.set(0.42, 0.3, 0.42); Rq.konfettiSetzen(t, jung);
  kamera.fahrt(q, loc(R_K, 3.6, 5.4, 4.6), loc(R_K, 3.2, 5.2, 4.2), loc(R_K, -2.2, 4.9, 0.3), loc(R_K, -2.2, 4.9, 0.3), 56); innen(); wisch(t, 15); });
// 16 Und Opa? Isst neunzig Rosenkohl auf einmal: riesige Schüssel, 98 → 8
sh(E[16] + 0.06, (t, q) => { kueche(10); const tn = wz("neunzig", 16) - 0.2; sitztRechts(opa, Math.sin(t * 8) > 0 ? "kneifen" : "lachen", { armR: 1.3 + 0.3 * Math.abs(Math.sin(t * 8)), armL: 1.1 }); inHand(HAND_R, opa, true, -0.1);
  SCH_OPA.visible = true; SCH_OPA.position.copy(loc(R_K, 1.4, TISCH_Y, 0.5)); SCH_OPA.scale.setScalar(0.62); aufessen(SCH_OPA, kl((t - tn) / (E[16] - tn)) * 0.85); alter(opa, zaehlen(t, tn, E[16] + 0.3, 98, 8), GOLD);
  KAM_R(q, 52); innen(); wisch(t, 16); });
// 17 Jetzt ist er acht und sitzt neben mir in der Klasse (Opa-Kind mit Brille und Strickjacke, „8“)
sh(E[17] + 0.06, (t, q) => { tag(); Al.raumlicht(KL); tafel([B.T({ de: "MATHE", en: "MATH" }), "7 × 8 = ?"]); sitzen(ich, 3, "staunen"); alter(ich, 11, WEISS, { hoehe: 2.1 });
  sitzen(opaKind, 6, "lachen"); alter(opaKind, 8, GOLD, { hoehe: 2.0 }); sitzen(KIND[0], 0, "froh"); sitzen(KIND[1], 5, "froh"); sitzen(KIND[3], 4, "froh");
  kamera.fahrt(q, loc(KL, 2.1, 6.6, -6.7), loc(KL, 2.1, 6.5, -6.5), loc(KL, 2.1, 3.4, 0.2), loc(KL, 2.1, 3.4, 0.2), 76); licht(0.6, "#fff4e4", 0.4, "#e0f0ff"); wisch(t, 17); });
// 18 Opa: „Darf ich bei dir abschreiben?“ (Nahaufnahme Opa-Kind, schaut zu mir)
sh(DAUER + 1, (t, q) => { tag(); Al.raumlicht(KL); tafel([B.T({ de: "MATHE", en: "MATH" }), "7 × 8 = ?"]); sitzen(ich, 3, "ernst"); sitzen(opaKind, 6, redet(t, "lachen"));
  alter(opaKind, 8, GOLD, { hoehe: 2.0 }); const k = kopfZiel(opaKind, -0.1);
  kamera.fahrt(q, V(k.x - 1.4, k.y + 0.6, k.z - 4.0), V(k.x - 1.2, k.y + 0.5, k.z - 3.4), k, k, 48); licht(0.6, "#fff4e4", 0.4, "#e0f0ff"); wisch(t, 18); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false);
  [BROK, BON, TUETE, ...BAEREN, ...KAROTTEN, HAND_K, SCH_ICH, SCH_OPA, HAND_R, tvBild, STAND, AUSV, GURKE, LUPE, ROSE_LUPE].forEach(o => o.visible = false);
  STAND.visible = true; Object.values(KISTEN).forEach(g => g.visible = true);
  Rq.konfettiW.position.set(0, 0, 0); Rq.konfettiW.scale.set(1, 1, 1); Rq.konfettiSetzen(t, false); } });
