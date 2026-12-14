// Folge 15 „Goldener Stift“ – eigenständige Folge (#45, #47, #48; aktuell.md 12.12.): In meiner Stadt bekommst du für jede Eins tausend Euro.
// Satz 2 = Geständnis mit Bild: Ich habe gestern einen goldenen Stift gefunden, er schreibt nur Einsen (leuchtender Stift in meiner Hand).
// Eskalation: 10 Arbeiten, 10 Einsen = 10.000 € → Papa: erste Eins seines Lebens (Führerschein) → halbe Stadt vor unserem Haus, ich verleihe den
// Stift (100 € pro Eins), 50.000 Einsen = 5 Mio. € → Fernsehen: klügste Stadt der Welt. Offene Frage (Opa): „Den habe ich vor fünfzig Jahren
// weggeworfen. Aus gutem Grund.“ Wendung: Eilmeldung – ab sofort kostet jede Eins tausend Euro, auch die von heute → alle 50.000 wollen das Geld
// von mir (−50 Mio. €), Mama: „Wirf das Ding weg!“ Twist: Ich werfe den Stift weit weg – am nächsten Morgen liegt er wieder auf meinem Tisch.
// Letztes Bild: Klasse, zehn neue Arbeiten auf meinem Tisch, daneben der Stift, Zähler −10.000 €.
// Neue Elemente (Bibliothek): O.goldstift, O.klassenarbeit; Warteschlange/Menge auf der Vorstadt-Straße (nur Fahrbahn, nicht in Gärten/Zäunen).
// Realistisch (#46/#49): Menge nur auf der Fahrbahn, Stift in der Hand bzw. liegend auf der Tischplatte, Blätter vor dem Bauch, nichts steckt ineinander.
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
const EN = { tausend: "thousand", eins: "a", goldenen: "golden", einsen: "a's", mathe: "math", deutsch: "english", englisch: "spanish", zehn: "ten",
  zehntausend: "ten", papa: "dad", führerscheinprüfung: "driving", eine: "an", leben: "life", morgen: "morning", haus: "house", stift: "pen", verleihe: "rent",
  hundert: "hundred", fünfzigtausend: "fifty", millionen: "million", fernsehen: "tv", welt: "world", opa: "grandpa", fünfzig: "fifty", weggeworfen: "threw",
  grund: "reason", eilmeldung: "breaking", sofort: "now", kostet: "costs", heute: "today's", mir: "me", millionen15: "million", weg: "away", werfe: "throw",
  weit: "far", tisch: "desk", wieder: "again", arbeiten: "tests", heute18: "today", zehn18: "ten",
  eins2a: "a", deutsch2: "english", englisch2: "spanish", zehn3: "ten", einsen3: "a's", zehntausend3: "ten", eins13: "a" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const betrag = (n) => { const s = Math.abs(Math.round(n)).toLocaleString(EN_ ? "en-US" : "de-DE"); return (n < 0 ? "−" : "") + (EN_ ? "$" + s : s + " €"); };
const geld = (wert, farbe) => { Z_.zaehler = { wert: betrag(wert), einheit: "", farbe: farbe ?? (wert < 0 ? "rot" : "gruen") }; };
const plus = (text, t0, farbe = "gruen") => { Z_.plus = { text, t0, farbe }; };
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en }), einheit: "", farbe }; };
const GRUEN = "#4ef07a", ROT = "#ff4a4a", GOLD = "#ffd23a";
const FONT = (px) => `900 ${px}px 'Inter Display', Inter, sans-serif`;
const NOTE = EN_ ? "A" : "1";

const S = { struktur: true };
const ICH = { haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", schuhe: "#e8e8e8", kapuze: true, haare: "#5a3418", frisur: "strubbel", skala: 0.78, ...S };
const ich = Fg.figur(ICH);
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S });
const lehrer = Fg.figur({ haut: "#e8b890", hemd: "#f4f4f4", jacke: "#2ab0a0", hose: "#c8a878", haare: "#6a4a2a", brille: true, skala: 1.05, ...S });
const ALLE_F = [ich, mama, papa, opa, lehrer];

const R_K = Al.KUECHE, R_S = Al.STUBE, KL = Al.KLASSE;
const VP = (x, y, z) => Al.VORSTADT.pos(x, y, z);   // Vorstadt lokal: Straße x −6…6, Gehweg bis 9,2, Zaun 11,2, Häuser x ±23
const loc = (R, x, y, z) => V(R.g.position.x + x, y, R.g.position.z + z);
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const abend = () => { tag(); Wt.U.uAbend.value = 1; };
const nacht = () => { Wt.U.uTag.value = 0; Wt.U.uWolken.value = 0; };
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const abendLicht = () => licht(1.3, "#ffc890", 0.9, "#ff9ad0");
const innen = (st = 0.6, farbe = "#ffe8d0") => licht(st, farbe, 0.4, "#f0d0ff");
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;
const kopfZiel = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
const redet = (t, ges = "froh") => (Fg.mund(t) === "reden" ? "reden" : ges);
const nahBei = (p, r) => (x, z) => Math.hypot(x - p.x, z - p.z) < r;

// ---- Requisiten ----
const STIFT = O.goldstift(); Wt.scene.add(STIFT);
const glanz = (t, st = 0.6) => { STIFT.userData.leucht.emissiveIntensity = st + 0.15 * Math.sin(t * 3); };
// Stift aufrecht in der Faust (Spitze unten), leicht zur Kamera geneigt
const inHand = (f, rechts = true, dy = -0.32, neig = 0.25) => { f.updateMatrixWorld(true); STIFT.visible = true; STIFT.position.copy(Fg.handPos(f, rechts)).add(V(0, dy, 0)); STIFT.rotation.set(0, f.rotation.y, 0); STIFT.rotateX(neig); };
// Stift liegt auf einer Tischplatte (Höhe y), längs zu Richtung ry
const liegt = (p, y, ry = 0) => { STIFT.visible = true; STIFT.position.set(p.x, y + 0.07, p.z); STIFT.rotation.set(0, ry, Math.PI / 2); };
const ARB = O.klassenarbeit(); Wt.scene.add(ARB);
const arbeit = (fach, note = NOTE) => ARB.userData.setze(fach, note);
// Blatt mit beiden Händen vor dem Bauch / über dem Kopf, zur Kamera gedreht
const blattHoch = (f, kam, dy = 0.3) => { f.updateMatrixWorld(true); const a = Fg.handPos(f, true), b = Fg.handPos(f, false); const m = a.clone().add(b).multiplyScalar(0.5); m.y += dy;
  ARB.visible = true; ARB.position.copy(m); ARB.lookAt(kam.x, m.y, kam.z); };
const STAPEL = O.papierstapel({ n: 10, titel: B.T({ de: "ARBEIT", en: "TEST" }), saat: 5 }); Wt.scene.add(STAPEL);
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.9, px: 1024 }); Wt.scene.add(tvBild);
const TISCH = O.tisch({ breite: 2.6, tiefe: 1.6, farbe: "#c89a62" }); Wt.scene.add(TISCH);

// Fernseher: Globus mit leuchtenden Punkten + Schriftband, oder rote Eilmeldung
const TV = (art) => { R_S.tv.updateMatrixWorld(true); tvBild.position.copy(R_S.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R_S.tv.getWorldQuaternion(new B.THREE.Quaternion())); tvBild.visible = true;
  tvBild.userData.zeichne((x, w, h) => {
    if (art === "eil") { x.fillStyle = "#b81e1e"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffffff"; x.fillRect(0, h * 0.06, w, h * 0.2); x.fillStyle = "#b81e1e"; x.font = FONT(Math.round(h * 0.15)); x.textAlign = "center"; x.textBaseline = "middle";
      x.fillText(B.T({ de: "EILMELDUNG", en: "BREAKING NEWS" }), w / 2, h * 0.165); x.fillStyle = "#ffffff"; let px = Math.round(h * 0.2); x.font = FONT(px);
      const a = B.T({ de: "ZU VIELE EINSEN!", en: "TOO MANY A'S!" }); while (x.measureText(a).width > w * 0.9) { px -= 4; x.font = FONT(px); } x.fillText(a, w / 2, h * 0.5);
      x.fillStyle = "#ffd23a"; px = Math.round(h * 0.13); x.font = FONT(px); const b = B.T({ de: "1 = −1.000 €", en: "A = −$1,000" }); x.fillText(b, w / 2, h * 0.76); return; }
    x.fillStyle = "#0e1a3a"; x.fillRect(0, 0, w, h);
    const cx = w * 0.5, cy = h * 0.42, r = h * 0.34; const og = x.createRadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.1, cx, cy, r); og.addColorStop(0, "#5ab0f0"); og.addColorStop(1, "#1e5aa8");
    x.fillStyle = og; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill();
    x.save(); x.beginPath(); x.arc(cx, cy, r, 0, 7); x.clip(); x.fillStyle = "#5ac85a";
    [[-0.55, -0.35, 0.38, 0.3], [-0.35, 0.15, 0.22, 0.42], [0.1, -0.45, 0.42, 0.28], [0.25, -0.05, 0.3, 0.45], [0.55, 0.35, 0.2, 0.16]].forEach(([a, b, c, d]) => { x.beginPath(); x.ellipse(cx + a * r, cy + b * r, c * r, d * r, 0.3, 0, 7); x.fill(); });
    x.restore(); x.fillStyle = "#ffd23a"; x.font = FONT(Math.round(h * 0.3)); x.textAlign = "center"; x.textBaseline = "middle"; x.fillText("#1", cx + r * 0.05, cy + 6);
    x.fillStyle = "#c82a2a"; x.fillRect(0, h * 0.8, w, h * 0.2); x.fillStyle = "#ffffff"; let px = Math.round(h * 0.11); x.font = FONT(px);
    const txt = B.T({ de: "DIE KLÜGSTE STADT DER WELT", en: "SMARTEST TOWN IN THE WORLD" }); while (x.measureText(txt).width > w * 0.92) { px -= 4; x.font = FONT(px); } x.fillText(txt, w / 2, h * 0.9 + 2);
    x.fillStyle = "#ffffff"; x.fillRect(w * 0.03, h * 0.05, w * 0.16, h * 0.1); x.fillStyle = "#c82a2a"; x.font = FONT(Math.round(h * 0.07)); x.fillText("LIVE", w * 0.11, h * 0.1 + 2); }, "tv" + art + B.SPRACHE); };

// ---- Orte ----
// Klasse (lokal x ±8, z ±7, Höhe 7; Tafel an der Wand bei −z, Tische bei x −4,2/0/4,2, z −1/2,2/5,4, Stuhl +1,2)
const tafel = (a, b) => { Al.raumlicht(KL); Al.schreibe(KL.tafel, [a, b], { kreide: true, font: "700 100px 'Inter Display', sans-serif" }); };
const klasse = () => tafel(B.T({ de: "EINS = 1.000 €", en: "A = $1,000" }), B.T({ de: "SECHS = 0 €", en: "F = $0" }));
const PL = KL.plaetze[4];                    // mein Platz (Mitte)
const ICH_SITZ = V(PL.x, -0.05, PL.z - 0.2), TISCH_KL = V(PL.x, 0, PL.z - 1.2);
const ICH_VORN = loc(KL, -0.6, 0, -3.6), LEHRER_VORN = loc(KL, 0.9, 0, -5.0);
const KAM_VORN = loc(KL, -0.2, 4.0, 1.8);    // aus der Klasse zur Tafel
// Kinderzimmer
const zm = Rq.zimmer; const ZI = (x, y, z) => { zm.updateMatrixWorld(true); return V(x, y, z).applyMatrix4(zm.matrixWorld); };
const ZF = (q, a0, a1, z0, z1 = z0, fov = 50) => kamera.fahrt(q, ZI(...a0), ZI(...a1), ZI(...z0), ZI(...z1), fov);
const zimmerNacht = (st = 4) => { Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAn; Rq.ZIMMER.licht.intensity = st; Rq.ZIMMER.licht.color.set("#ffc890"); Wt.hemi.intensity = 0.5; Wt.hemi.color.set("#5a6ab0"); };
const zimmerMorgen = () => { Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAus; Rq.ZIMMER.licht.intensity = 7; Rq.ZIMMER.licht.color.set("#fff0d8"); Wt.hemi.intensity = 1.4; Wt.hemi.color.set("#dfe8ff"); };
const ICH_Z = ZI(2.3, 0, 0.8), KAM_Z = ZI(3.2, 3.4, -4.2), TISCH_Z = ZI(4.6, 0, 1.6);
const tischZimmer = () => { TISCH.visible = true; TISCH.position.copy(TISCH_Z); TISCH.rotation.set(0, zm.rotation.y, 0); };
const nachtLicht = () => licht(0.55, "#a0b0ff", 0.6, "#8aa0ff");
// Küche / Stube
const SITZ_K = loc(R_K, -2.75, -0.03, 0.5), STEH_K = loc(R_K, -1.0, 0, 2.8);
const kueche = (st = 9) => { Al.raumlicht(R_K, st); R_K.schale.visible = false; };
const stube = (farbe = "#fff0d8", st = 7) => { Al.raumlicht(R_S, st, farbe); };
const OPA_ST = loc(R_S, 0.4, 0, 2.0), ICH_ST = loc(R_S, 0.4, 0, 3.8), RY_L = Math.PI / 2 - 0.35, RY_R = Math.PI / 2 + 0.35;
// Vorstadt: unser Haus rechts (lokal x 23, z −20), ich auf dem Gehweg davor, die Menge NUR auf der Fahrbahn
const ICH_V = VP(8.0, 0.3, -20), MITTE = VP(0, 0, -8);
const strasse = (o = {}) => { Z_.menge = { dx: MITTE.x, dz: MITTE.z, huepf: o.huepf ?? (() => 0), armeHoch: o.armeHoch ?? (() => 0),
  ohne: (x, z) => Math.abs(x - MITTE.x) > 5.4 || nahBei(ICH_V, 3.5)(x, z) || (o.ohne ? o.ohne(x, z) : false) }; };
const vorstadt = (morgen = true) => { tag(); if (!morgen) Wt.U.uAbend.value = 1; Al.VORSTADT.nacht(false); };

// =================== Einstellungen ===================
// 0 Hook: Klasse, der Lehrer gibt mir die Mathe-Arbeit – große rote Eins, Geld flattert, Tafel „EINS = 1.000 €“
sh(E[0] + 0.1, (t, q) => { klasse(); const tt = wz("tausend", 0);
  stellen(ich, ICH_VORN, zu(ICH_VORN, KAM_VORN), { ges: t > tt - 0.4 ? "lachen" : "staunen", armL: 0.95, armR: 0.95, armLz: 0.15, armRz: -0.15 });
  stellen(lehrer, LEHRER_VORN, zu(LEHRER_VORN, ICH_VORN), { ges: "froh", armR: 0.8, armRz: -0.1, armL: 0.35 });
  arbeit(B.T({ de: "MATHE", en: "MATH" })); blattHoch(ich, KAM_VORN, 0.1);
  if (t > tt - 0.4) { geld(1000); plus("+" + betrag(1000), tt - 0.4); Al.geldSetzen(t, true, { x: ICH_VORN.x, y: 5.5, z: ICH_VORN.z, t0: tt - 0.4, kraft: 1.2, n: 50 }); }
  kamera.fahrt(q, loc(KL, -0.3, 4.1, 2.2), loc(KL, -0.3, 3.9, 1.2), loc(KL, 0.1, 3.2, -4.6), loc(KL, 0.1, 3.2, -4.6), 58); licht(0.7, "#fff4e0", 0.4, "#e0f0ff"); });
// 1 Geständnis: Kinderzimmer nachts, ich halte den goldenen Stift hoch, er leuchtet; Karte „NUR EINSEN“
sh(E[1] + 0.06, (t, q) => { nacht(); zimmerNacht(3.5); Rq.weckerZeichnen("23:12"); const tg = wz("goldenen", 1), te = wz("einsen", 1);
  stellen(ich, ICH_Z, zu(ICH_Z, KAM_Z), { ges: t > te - 0.3 ? "lachen" : "staunen", armR: 1.7, armRz: -0.25, armL: 0.35 });
  inHand(ich, true, -0.32, 0.2); glanz(t, t > tg - 0.3 ? 1.0 : 0.5);
  if (t > te - 0.4) karte("NUR EINSEN", "ONLY A'S", "gelb");
  { const m = kopfZiel(ich).add(STIFT.position).multiplyScalar(0.5), d = KAM_Z.clone().sub(ICH_Z).setY(0).normalize(); kamera.fahrt(q, m.clone().add(d.clone().multiplyScalar(6.4)).add(V(0, 0.5, 0)), m.clone().add(d.clone().multiplyScalar(5.6)).add(V(0, 0.4, 0)), m, m, 50); } licht(0.9, "#ffd8a0", 0.6, "#8aa0ff"); Z_.vignette = 0.5; wisch(t, 1); });
// 2 Mathe, Deutsch, Englisch: ich sitze an meinem Platz und halte die Arbeiten hoch, die Tafel schreibt mit, Zähler 1.000 → 3.000
const FAECHER = [["MATHE", "MATH"], ["DEUTSCH", "ENGLISH"], ["ENGLISCH", "SPANISH"]];
sh(E[2] + 0.06, (t, q) => { const t1 = wz("mathe", 2), t2 = wz("deutsch", 2), t3 = wz("englisch", 2); const k = t > t3 - 0.2 ? 2 : t > t2 - 0.2 ? 1 : 0;
  tafel(B.T({ de: FAECHER.slice(0, k + 1).map(f => f[0] + " 1").join("  "), en: FAECHER.slice(0, k + 1).map(f => f[1] + " A").join("  ") }), "");
  stellen(ich, ICH_SITZ, Math.PI, { sitz: 1, ges: "lachen", armL: 1.0, armR: 1.0, armLz: 0.15, armRz: -0.15 });
  const KAM = loc(KL, PL.x - KL.g.position.x + 0.4, 3.6, PL.z - KL.g.position.z - 4.8);
  arbeit(B.T({ de: FAECHER[k][0], en: FAECHER[k][1] })); blattHoch(ich, KAM, 0.15);
  geld(1000 * (k + 1)); plus("+" + betrag(1000), [t1, t2, t3][k] - 0.2);
  kamera.fahrt(q, KAM.clone().add(V(0.3, 0.2, -0.4)), KAM, V(PL.x, 2.9, PL.z - 0.2), V(PL.x, 2.9, PL.z - 0.2), 56); licht(0.7, "#fff4e0", 0.4, "#e0f0ff"); wisch(t, 2); });
// 3 Zehn Arbeiten, zehn Einsen, 10.000 € an einem Tag – Stapel auf meinem Tisch, Geldregen in der Klasse, Zähler bis 10.000
sh(E[3] + 0.06, (t, q) => { klasse(); const tz = wz("zehntausend", 3);
  stellen(ich, ICH_SITZ, Math.PI, { sitz: 1, ges: "lachen", armL: 2.5, armR: 2.5, armLz: 0.2, armRz: -0.2 });
  STAPEL.visible = true; STAPEL.position.set(PL.x + 0.6, 1.95, PL.z - 1.5); STAPEL.rotation.set(0, 0.25, 0);
  geld(B.zaehlen(t, Z[2] + 0.2, tz + 0.4, 3000, 10000)); if (t > tz) plus("+" + betrag(10000), tz);
  Al.geldSetzen(t, true, { x: PL.x, y: 5.8, z: PL.z - 1, t0: Z[2] + 0.1, kraft: 3.2, n: 45 });
  kamera.fahrt(q, V(PL.x + 0.8, 5.4, PL.z - 6.2), V(PL.x + 0.6, 5.0, PL.z - 5.4), V(PL.x, 3.0, PL.z - 0.4), V(PL.x, 3.0, PL.z - 0.4), 58); licht(0.7, "#fff4e0", 0.4, "#e0f0ff"); wisch(t, 3); });
// 4 Papa leiht sich den Stift – Küche, Papa sitzt über dem Führerschein-Bogen, ich stehe daneben
sh(E[4] + 0.06, (t, q) => { kueche(); const tp = wz("führerscheinprüfung", 4);
  stellen(papa, STEH_K, zu(STEH_K, loc(R_K, -1.6, 0, -1.6)), { ges: t > tp - 0.3 ? "schwitzen" : "idee", armR: 1.9, armRz: -0.1, armL: 0.35 }); inHand(papa, true, -0.3, 0.3); glanz(t, 0.9);
  stellen(ich, SITZ_K, Math.PI / 2, { sitz: 1, ges: "froh", armL: 0.9, armR: 0.9 });
  if (t > tp - 0.3) karte("FÜHRERSCHEIN", "DRIVING TEST", "gelb");
  kamera.fahrt(q, loc(R_K, -0.6, 5.0, -3.6), loc(R_K, -0.8, 4.8, -3.0), loc(R_K, -1.7, 3.4, 1.6), loc(R_K, -1.7, 3.4, 1.6), 60); innen(); wisch(t, 4); });
// 5 Papa: „Eine Eins! Zum ersten Mal in meinem Leben!“ – Nahaufnahme, Bogen mit Eins hoch
sh(E[5] + 0.06, (t, q) => { kueche(); stellen(papa, STEH_K, zu(STEH_K, loc(R_K, -1.2, 0, -1.6)), { ges: redet(t, "lachen"), armL: 1.0, armR: 1.0, armLz: 0.15, armRz: -0.15 });
  stellen(ich, SITZ_K, Math.PI / 2, { sitz: 1, ges: "lachen", armL: 0.9, armR: 0.9 });
  const KAM = loc(R_K, -1.2, 4.4, -1.6); arbeit(B.T({ de: "FÜHRERSCHEIN", en: "DRIVING TEST" })); blattHoch(papa, KAM, 0.25);
  karte("1. EINS!", "1ST A!", "gruen");
  const k = kopfZiel(papa, -0.7); kamera.fahrt(q, KAM.clone().add(V(-0.2, 0.05, -0.15)), KAM, k, k, 50); innen(); wisch(t, 5); });
// 6 Am nächsten Morgen steht die halbe Stadt vor unserem Haus – Totale über der Straße, Menge auf der Fahrbahn, ich auf dem Gehweg
sh(E[6] + 0.06, (t, q) => { vorstadt(); strasse();
  stellen(ich, ICH_V, zu(ICH_V, MITTE), { ges: t > wz("haus", 6) - 0.3 ? "staunen" : "froh", armL: 0.35, armR: 0.35 });
  kamera.fahrt(q, VP(14.5, 13, 8), VP(13.5, 10, 2), VP(1, 1.5, -14), VP(2, 1.5, -16), 60); tagLicht(); wisch(t, 6); });
// 7 Jeder will den Stift – ich verleihe ihn: 100 € pro Eins (ich halte den Stift hoch, Zahl über jedem Kopf)
sh(E[7] + 0.06, (t, q) => { vorstadt(); strasse({ armeHoch: (i) => (i % 3 === 0 ? 1 : 0) }); const th = wz("hundert", 7);
  stellen(ich, ICH_V, zu(ICH_V, MITTE), { ges: t > th - 0.3 ? "lachen" : "idee", armR: 2.4, armRz: -0.15, armL: 0.35 }); inHand(ich, true, -0.32, 0.2); glanz(t, 0.9);
  if (t > th - 0.3) { karte("100 € / EINS", "$100 / A", "gruen"); Z_.mengeZahl = { text: () => (EN_ ? "$100" : "100 €"), farbe: GRUEN, groesse: 0.5 }; }
  const k = kopfZiel(ich, 0.1); kamera.fahrt(q, VP(4.2, 4.6, -13.2), VP(4.8, 4.4, -14.2), k, k, 56); tagLicht(); wisch(t, 7); });
// 8 Fünfzigtausend Einsen – fünf Millionen Euro für mich: „1“ über jedem Kopf, Geldregen über der Straße, Zähler bis 5.000.000
sh(E[8] + 0.06, (t, q) => { vorstadt(); strasse({ armeHoch: () => 1, huepf: (i) => 0.08 * Math.max(0, Math.sin(t * 6 + i)) }); const tm = wz("millionen", 8);
  Z_.mengeZahl = { text: () => NOTE, farbe: GOLD, groesse: 0.6 };
  stellen(ich, ICH_V, zu(ICH_V, MITTE), { ges: "lachen", armL: 2.6, armR: 2.6 });
  geld(B.zaehlen(t, Z[7] + 0.2, tm + 0.3, 10000, 5000000)); if (t > tm) plus("+" + betrag(5000000), tm);
  Al.geldSetzen(t, true, { x: MITTE.x, y: 14, z: MITTE.z, t0: Z[7] - 0.4, kraft: 3, n: 80 });
  kamera.fahrt(q, VP(-2, 22, 26), VP(-1, 19, 20), VP(2, 1, -10), VP(2, 1, -12), 60); tagLicht(); wisch(t, 8); });
// 9 Im Fernsehen: die klügste Stadt der Welt (Globus „#1“), Opa schaut zu
sh(E[9] + 0.06, (t, q) => { stube(); TV("welt"); const op = loc(R_S, 2.8, 0.07, -0.2); stellen(opa, op, zu(op, loc(R_S, 6.5, 0, 1)), { ges: "ernst", armL: 0.35, armR: 0.35 });
  if (t > wz("welt", 9) - 0.3) karte("#1 DER WELT", "#1 IN THE WORLD", "gelb");
  kamera.fahrt(q, loc(R_S, -3.8, 5.6, 4.4), loc(R_S, -3.2, 5.4, 4.0), loc(R_S, 4.2, 3.0, 0.6), loc(R_S, 4.4, 3.0, 0.6), 64); innen(0.7); wisch(t, 9); });
// 10 Nur Opa starrt den Stift an – ich halte ihn, Opa erstarrt (Nahaufnahme über meine Schulter)
sh(E[10] + 0.06, (t, q) => { stube(); stellen(opa, OPA_ST, RY_L, { ges: "angst", armL: 0.35, armR: 0.35 });
  stellen(ich, ICH_ST, RY_R, { ges: "froh", armR: 1.6, armRz: -0.1, armL: 0.35 }); inHand(ich, true, -0.3, 0.3); glanz(t, 0.9);
  const k = kopfZiel(opa, -0.6); kamera.fahrt(q, k.clone().add(V(5.0, 0.5, 2.2)), k.clone().add(V(4.4, 0.4, 1.9)), k.clone().add(V(0, 0, 0.8)), k.clone().add(V(0, 0, 0.8)), 50); innen(); Z_.vignette = 0.5; wisch(t, 10); });
// 11 Opa: „Den habe ich vor fünfzig Jahren weggeworfen. Aus gutem Grund.“ (Nahaufnahme, goldenes „?“)
sh(E[11] + 0.06, (t, q) => { stube("#fff0e0", 6); stellen(opa, OPA_ST, RY_L + 0.25, { ges: redet(t, "ernst"), armL: 0.35, armR: 1.1, armRz: -0.1 });
  if (t > wz("grund", 11) - 0.3) Al.kopfzahl(opa, "?", { farbe: GOLD, groesse: 0.8, hoehe: 1.9 });
  const k = kopfZiel(opa, -0.1); kamera.fahrt(q, k.clone().add(V(4.6, 0.3, 0.2)), k.clone().add(V(4.1, 0.3, 0.2)), k, k, 46); innen(0.55, "#fff0e0"); Z_.vignette = 0.55; wisch(t, 11); });
// 12 Eilmeldung: Zu viele Einsen! (Fernseher rot, Opa und ich davor)
sh(E[12] + 0.06, (t, q) => { stube(); TV("eil"); const op = loc(R_S, 2.8, 0.07, -1.6), ip = loc(R_S, 2.2, 0.07, 2.6);
  void op; void ip;   // nur der Fernseher (Figuren davor standen als Klötze im Vordergrund)
  kamera.fahrt(q, loc(R_S, -1.8, 5.4, 0.6), loc(R_S, -1.2, 5.3, 0.7), loc(R_S, 5.6, 3.2, 0.8), loc(R_S, 5.6, 3.2, 0.8), 56); innen(0.6); wisch(t, 12); });
// 13 Ab sofort kostet jede Eins tausend Euro, auch die von heute – Straße, über jedem Kopf rot „−1.000 €“
sh(E[13] + 0.06, (t, q) => { vorstadt(false); strasse(); const tk = wz("kostet", 13);
  stellen(ich, ICH_V, zu(ICH_V, MITTE), { ges: t > tk ? "angst" : "staunen", armL: 0.35, armR: 0.35 });
  if (t > tk - 0.2) { Z_.mengeZahl = { text: () => betrag(-1000), farbe: ROT, groesse: 0.5 }; karte(EN_ ? "A = −$1,000" : "1 = −1.000 €", EN_ ? "A = −$1,000" : "1 = −1.000 €", "rot"); }
  else Z_.mengeZahl = { text: () => NOTE, farbe: GOLD, groesse: 0.6 };
  kamera.fahrt(q, VP(14.5, 13, 8), VP(13.5, 10.5, 3), VP(1, 1.5, -14), VP(2, 1.5, -16), 60); abendLicht(); wisch(t, 13); });
// 14 Und alle fünfzigtausend wollen das Geld von mir – Menge drängt mit erhobenen Armen, Zähler rast auf −50.000.000
sh(E[14] + 0.06, (t, q) => { vorstadt(false); strasse({ armeHoch: () => 1, huepf: (i) => 0.06 * Math.max(0, Math.sin(t * 8 + i)) }); const tm = wz("mir", 14);
  stellen(ich, ICH_V, zu(ICH_V, MITTE), { ges: "schwitzen", armL: 0.35, armR: 0.35 });
  geld(B.zaehlen(t, Z[13] + 0.2, tm + 0.2, 5000000, -50000000), "rot"); Z_.mengeZahl = { text: () => "!", farbe: ROT, groesse: 0.6 };
  const k = kopfZiel(ich, -0.3); kamera.fahrt(q, k.clone().add(V(4.2, 0.4, 4.4)), k.clone().add(V(3.6, 0.3, 3.8)), k.clone().add(V(-1.5, 0, -1.5)), k.clone().add(V(-1.5, 0, -1.5)), 54); abendLicht(); wisch(t, 14); });
// 15 Mama: „Fünfzig Millionen? Wirf das Ding sofort weg!“ (Nahaufnahme auf dem Gehweg, Abendrot)
const MAMA_V = VP(8.4, 0.3, -16.4);
sh(E[15] + 0.06, (t, q) => { vorstadt(false); stellen(mama, MAMA_V, zu(MAMA_V, ICH_V), { ges: redet(t, "schreien"), armL: 1.2 + 0.15 * Math.sin(t * 7), armR: 1.2 + 0.15 * Math.sin(t * 7 + 1), armLz: 0.3, armRz: -0.3 });
  stellen(ich, ICH_V, zu(ICH_V, MAMA_V), { ges: "schwitzen", armR: 1.5, armL: 0.35 }); inHand(ich, true, -0.3, 0.3); glanz(t, 0.8); geld(-50000000, "rot");
  const k = kopfZiel(mama, -0.6); kamera.fahrt(q, VP(3.6, 4.2, -20.5), VP(4.2, 4.1, -20.0), k, k, 50); abendLicht(); wisch(t, 15); });
// 16 Ich werfe den Stift ganz weit weg – Wurf in den Abendhimmel, der Stift fliegt leuchtend davon
sh(E[16] + 0.06, (t, q) => { vorstadt(false); const tw = wz("werfe", 16) - 0.1, ZIEL = VP(-4, 0, -70);
  const wurf = kl((t - tw) / 0.35), ry = zu(ICH_V, ZIEL);
  stellen(ich, ICH_V, ry, { ges: t > tw ? "kneifen" : "ernst", armR: 2.9 - 1.6 * wurf, armRz: -0.1, armL: 0.35 + 0.4 * wurf });
  if (t < tw + 0.3) inHand(ich, true, -0.25, -0.4);
  else { ich.updateMatrixWorld(true); const s = Fg.handPos(ich, true), d = t - tw - 0.3, dir = V(ZIEL.x - ICH_V.x, 0, ZIEL.z - ICH_V.z).normalize();
    STIFT.visible = true; STIFT.position.set(s.x + dir.x * 14 * d, s.y + 9 * d - 2.2 * d * d, s.z + dir.z * 14 * d); STIFT.rotation.set(d * 9, ry, d * 4); }
  glanz(t, 1.2);
  kamera.fahrt(q, VP(10.5, 3.2, -14.5), VP(10.8, 3.0, -13.5), VP(2, 7.5, -36), VP(1, 9.5, -40), 58); abendLicht(); wisch(t, 16); });
// 17 Am nächsten Morgen liegt er wieder auf meinem Tisch – Kinderzimmer, Morgenlicht, Stift leuchtet auf dem Tisch, ich erstarre
sh(E[17] + 0.06, (t, q) => { tag(); zimmerMorgen(); Rq.weckerZeichnen("07:00"); tischZimmer();
  liegt(ZI(4.4, 0, 1.6), TISCH_Z.y + 2.31, zm.rotation.y + 0.4); glanz(t, 1.0);
  const ip = ZI(4.7, 0, 3.1); stellen(ich, ip, zu(ip, ZI(4.3, 0, -3.0)), { ges: t > wz("wieder", 17) - 0.3 ? "angst" : "muede", armL: 0.35, armR: 0.35 });
  ZF(q, [4.0, 3.8, -3.6], [4.1, 3.6, -3.0], [4.5, 2.9, 2.0], [4.5, 2.8, 2.0], 54); licht(1.3, "#fff4e0", 0.5, "#e0f0ff"); wisch(t, 17); });
// 18 Und heute schreibe ich zehn Arbeiten – Klasse, zehn Arbeiten auf meinem Tisch, daneben der goldene Stift, Zähler −10.000 €
sh(DAUER + 1, (t, q) => { tafel(B.T({ de: "HEUTE:", en: "TODAY:" }), B.T({ de: "10 ARBEITEN", en: "10 TESTS" })); const tz = wz("zehn", 18);
  stellen(ich, ICH_SITZ, Math.PI, { sitz: 1, ges: "schwitzen", armL: 0.9, armR: 0.9, armLz: 0.1, armRz: -0.1 });
  STAPEL.visible = true; STAPEL.position.set(PL.x + 0.5, 1.95, PL.z - 1.5); STAPEL.rotation.set(0, 0.2, 0);
  liegt(V(PL.x - 0.55, 0, PL.z - 1.5), 1.95, 0.3); glanz(t, 1.0);
  const lp = V(PL.x + 2.0, 0, PL.z - 2.6); stellen(lehrer, lp, zu(lp, ICH_SITZ), { ges: "froh", armL: 0.35, armR: 0.35 });
  if (t > tz - 0.3) geld(-10000, "rot"); else karte("10 ARBEITEN", "10 TESTS", "gelb");
  kamera.fahrt(q, V(PL.x - 0.4, 5.2, PL.z - 5.2), V(PL.x - 0.2, 4.6, PL.z - 4.4), V(PL.x, 2.3, PL.z - 1.0), V(PL.x, 2.4, PL.z - 0.8), 56); licht(0.7, "#fff4e0", 0.4, "#e0f0ff"); Z_.vignette = 0.5; wisch(t, 18); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [STIFT, ARB, STAPEL, tvBild, TISCH].forEach(o => o.visible = false);
  Wt.U.uAbend.value = 0; STIFT.userData.leucht.emissiveIntensity = 0.6; } });
