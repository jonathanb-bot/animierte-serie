// Folge 09 „Gehalt“ – eigenständige Folge (#45, #47, #48): In meiner Stadt bekommen Kinder das Gehalt und Eltern nur fünf Euro Taschengeld.
// Offene Frage: Wem gehört am Ende alles – jemandem, der noch nicht mal sprechen kann? Eskalation: ich (3.000 €, Achterbahn im Garten) →
// Papa (5 €, um acht ins Bett) → ganze Stadt (Zehnjähriger kauft die Einkaufsstraße, Eltern-Schlange zwei Kilometer) → Welt (Präsidentin
// ist neun, Schule weltweit verboten). Einsatz: Miete, Strom, Essen – nach einer Woche ist jedes Kind pleite. Twist: Nur ein Konto ist nicht
// auf null – meine einjährige Schwester. Alle verkaufen ihr alles für 1 €, ihr gehört die Stadt. Zweiter Twist: Gesetz Nr. 1 „Nur noch Brei“ – Opa jubelt.
// Neue Elemente (Bibliothek): O.schule als Rathaus, Baby mit Krone im Kinderwagen, Kinder-Menge (Z_.menge.groesse 0.72), Warteschlange aus der Menge
// (Streifen über `ohne`), Achterbahn im Garten (VORSTADT, hinter dem Haus), Schilder „VERKAUFT“ an Ladenfronten.
// Realistisch (#46/#49): Menge nur auf freiem Pflaster/Rasen, niemand im Brunnen, im Rathaus, im Stand oder in der Achterbahn.
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
// Englische Fassung: deutsche Stichwörter → englische Wörter derselben Zeile
const EN = { gehalt: "salary", fünf: "five", sprechen: "talk", zahltag: "payday", dreitausend: "thousand", acht: "eight", achterbahn: "coaster", garten: "yard",
  kinder: "kids", einkaufsstraße: "street", schlange: "line", kilometer: "mile", neun: "nine", schule: "school", welt: "world", rechnung: "bill",
  miete: "rent", strom: "power", essen: "food", kaputt: "broken", pleite: "broke", null: "zero", eins: "one", schwester: "sister", jahr: "year",
  laufen: "walk", euro: "dollar", rathaus: "hall", stadt: "town", gesetz: "law", brei: "mush" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const pop = (t, t0, d = 0.28) => { const u = kl((t - t0) / d); return u <= 0 ? 0.0001 : (u >= 1 ? 1 : B.ease(u) * (1 + 0.12 * Math.sin(u * Math.PI))); };
const EU = EN_ ? "$" : " €";
const betrag = (n) => { const s = Math.abs(Math.round(n)).toLocaleString(EN_ ? "en-US" : "de-DE"); return (n < 0 ? "−" : "") + (EN_ ? "$" + s : s + " €"); };
const geld = (wert, farbe) => { Z_.zaehler = { wert: betrag(wert), einheit: "", farbe: farbe ?? (wert < 0 ? "rot" : "gruen") }; };
const plus = (text, t0, farbe = "gruen") => { Z_.plus = { text, t0, farbe }; };
const GRUEN = "#4ef07a", ROT = "#ff4a4a", GOLD = "#ffd23a";

const S = { struktur: true };
const ich = Fg.figur({ haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", haare: "#5a3418", frisur: "strubbel", kapuze: true, skala: 0.78, schuhe: "#e8e8e8", ...S });
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S });
const baby = Fg.figur({ haut: "#f6d2b0", hemd: "#f8b8d0", hose: "#f8b8d0", haare: "#c8864a", frisur: "strubbel", baby: true, skala: 0.45, ...S });
const babyKrone = Fg.figur({ haut: "#f6d2b0", hemd: "#f8b8d0", hose: "#f8b8d0", haare: "#c8864a", frisur: "strubbel", baby: true, krone: true, skala: 0.45, ...S });
const reich = Fg.figur({ haut: "#c88a5a", hemd: "#2ab0a0", hose: "#2a2a30", haare: "#1a1010", frisur: "kurz", skala: 0.8, sonnenbrille: true, goldkette: true, ...S });
const praesidentin = Fg.figur({ haut: "#f2cfa8", hemd: "#f4f4f4", jacke: "#e8406a", hose: "#1e2436", haare: "#e8b040", frisur: "zopf", skala: 0.8, ...S });
const ALLE_F = [ich, mama, papa, opa, baby, babyKrone, reich, praesidentin];

const DP = Al.BUNTDORF.pos, VS = Al.VORSTADT.pos, A = Al.AULA, R_K = Al.KUECHE, R_S = Al.STUBE;
const loc = (R, x, y, z) => V(R.g.position.x + x, y, R.g.position.z + z);
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const innen = (st = 0.6) => licht(st, "#ffe8d0", 0.4, "#f0d0ff");
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;
const nahBei = (p, r) => (x, z) => Math.hypot(x - p.x, z - p.z) < r;
const kopfZiel = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
const nah = (q, f, abst, seite = 0, h = 0, fov = 46, dy = -0.1) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); const s = f.scale.x / (0.9 * (f.userData.skala ?? 1)) || 1;
  kamera.fahrt(q, f.localToWorld(V(seite, 3.4 + h, abst)), f.localToWorld(V(seite * 0.85, 3.4 + h, abst - 0.6)), V(k.x, k.y + dy, k.z), V(k.x, k.y + dy, k.z), fov); };

// ---- Requisiten ----
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.85 }); Wt.scene.add(tvBild);
const TV = (zeilen, o = {}) => { R_S.tv.updateMatrixWorld(true); tvBild.position.copy(R_S.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R_S.tv.getWorldQuaternion(new B.THREE.Quaternion())); tvBild.visible = true;
  Al.schreibe(tvBild, zeilen, { bg: o.bg ?? "#c82a2a", fg: o.fg ?? "#ffffff", font: o.font ?? "900 120px 'Inter Display', Inter, sans-serif" }); };
// Wanduhr „20:00“ über dem Fernseher (Papa muss um acht ins Bett)
const wanduhr = Al.leinwand(1.8, 0.8, { leuchtet: true, hell: 1.0, px: 512 }); Wt.scene.add(wanduhr);
Al.schreibe(wanduhr, [B.T({ de: "20:00", en: "8:00 PM" })], { bg: "#14141a", fg: "#ff3a2a", font: "700 150px 'DejaVu Sans Mono', monospace" });
// Rechnung (Zettel in meiner Hand)
const rechnung = Al.leinwand(1.3, 1.8, { px: 512 }); Wt.scene.add(rechnung);
Al.schreibe(rechnung, [B.T({ de: "RECHNUNG", en: "BILL" }), B.T({ de: "MIETE", en: "RENT" }), B.T({ de: "STROM", en: "POWER" }), B.T({ de: "ESSEN", en: "FOOD" })], { bg: "#f8f6ee", fg: "#c82a2a", font: "900 84px 'Inter Display', Inter, sans-serif" });
// Achterbahn im Garten hinter unserem Haus (VORSTADT, rechte Straßenseite, Haus bei x 23)
const bahn = O.achterbahn({ laenge: 40, hoehe: 11, farbe: "#e83a3a" }); bahn.rotation.y = Math.PI / 2; Wt.scene.add(bahn);
const BAHN_P = VS(50, 0.04, -24);
const bahnSchild = Al.leinwand(4.2, 1.6, { px: 768 }); Wt.scene.add(bahnSchild);
// Einkaufsstraße (Hauptstraße im Buntdorf): Schilder an den Ladenfronten
// Nasenschilder: stehen quer zur Fassade über dem Gehweg (−10,1 … −6,1), damit man sie die Straße entlang lesen kann
const SCHILDER = [[-8.1, -36], [8.1, -46], [-8.1, -58], [8.1, -70], [-8.1, -84]].map(([x, z]) => {
  const l = Al.leinwand(3.9, 1.5, { px: 768 }); l.position.copy(DP(x, 6.4, z)); Wt.scene.add(l); return l; });
const schilder = (text, farbe = "#c82a2a") => SCHILDER.forEach(l => { l.visible = true; Al.schreibe(l, [text], { bg: farbe, fg: "#ffffff", font: "900 130px 'Inter Display', Inter, sans-serif" }); });
// Taschengeld-Schalter auf der Hauptstraße (Eltern-Schlange)
const TS = O.marktstand({ name: B.T({ de: "TASCHENGELD", en: "ALLOWANCE" }), markise: ["#ffffff", "#2a8ae8"], ware: null }); TS.position.copy(DP(0, 0.05, 44)); TS.rotation.y = Math.PI; Wt.scene.add(TS);
// Rathaus (Schulgebäude der Bibliothek), an der Querstraße
const RATHAUS = O.schule({ name: B.T({ de: "RATHAUS", en: "CITY HALL" }), banner: B.T({ de: "WILLKOMMEN", en: "WELCOME" }) }); RATHAUS.position.copy(DP(-72, 0.05, -28)); Wt.scene.add(RATHAUS);
const RH_TUER = DP(-72, 0, -21);
const rhSchild = Al.leinwand(12, 3.2, { px: 1024 }); rhSchild.position.copy(DP(-72, 9.6, -20.7)); Wt.scene.add(rhSchild);
const wagen = O.kinderwagen({ farbe: "#c87ab8" }); wagen.scale.setScalar(1.35); Wt.scene.add(wagen);
const bett = O.babybett(); Wt.scene.add(bett);
const zm = Rq.zimmer; const ZI = (x, y, z) => { zm.updateMatrixWorld(true); return V(x, y, z).applyMatrix4(zm.matrixWorld); };
const BETT_L = [2.6, 0, -3.4];
const babyImBett = (f, ges, o = {}) => { bett.visible = true; bett.position.copy(ZI(...BETT_L)); bett.rotation.set(0, zm.rotation.y, 0); stellen(f, ZI(BETT_L[0], 1.95, BETT_L[2] - 0.2), zm.rotation.y, { sitz: 1, ges, armL: 0.6, armR: 0.6, ...o }); };
const babyImWagen = (f, p, ry, ges, o = {}) => { wagen.visible = true; wagen.position.copy(p); wagen.rotation.set(0, ry, 0); const s = V(0, 2.25, -0.25).applyAxisAngle(V(0, 1, 0), ry); stellen(f, p.clone().add(s), ry, { sitz: 1, ges, armL: 0.6, armR: 0.6, ...o }); };
const zimmerTag = () => { Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAn; Rq.ZIMMER.licht.intensity = 5; Rq.ZIMMER.licht.color.set("#ffe0b0"); Wt.hemi.intensity = 0.7; Wt.hemi.color.set("#8a9ad0"); };
const zimmerNacht = () => { Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAn; Rq.ZIMMER.licht.intensity = 3; Rq.ZIMMER.licht.color.set("#ffc890"); Wt.hemi.intensity = 0.5; Wt.hemi.color.set("#5a6ab0"); };
const ZF = (q, a0, a1, z0, z1 = z0, fov = 50) => kamera.fahrt(q, ZI(...a0), ZI(...a1), ZI(...z0), ZI(...z1), fov);

// ---- Menge (Issue #49: nur auf freiem Pflaster) ----
const PL = (x, z) => { const p = DP(x, 0, z); return [p.x, p.z]; };
const [BRx, BRz] = PL(38, 0), BAEUME = [[20, -18], [56, -18], [20, 18], [56, 18]].map(([x, z]) => PL(x, z)), BAENKE = [[30, -14], [46, -14], [30, 14], [46, 14]].map(([x, z]) => PL(x, z));
const [P0x, P0z] = PL(14, -24), [P1x, P1z] = PL(62, 24);
const frei = (x, z) => !(Math.hypot(x - BRx, z - BRz) < 9.2 || BAEUME.some(([a, b]) => Math.hypot(x - a, z - b) < 2.8) || BAENKE.some(([a, b]) => Math.abs(x - a) < 2.6 && Math.abs(z - b) < 1.6)
  || x < P0x + 1.2 || x > P1x - 1.2 || z < P0z + 1.2 || z > P1z - 1.2);
const MC = DP(40, 0, 0);
const kinder = (o = {}) => { Z_.menge = { dx: MC.x, dz: MC.z, groesse: 0.72, huepf: o.huepf ?? (() => 0), armeHoch: o.armeHoch ?? (() => 0), ohne: (x, z) => !frei(x, z) || (o.ohne ? o.ohne(x, z) : false) }; };
const KS = Rq.MENGE.map((p, i) => i);   // Zahl über jedem Kopf

// 0 Hook: Küche – über mir „3.000 €“ (grün), über Papa und Mama „5 €“ (rot); Geld regnet auf mich
const ICH_K = loc(R_K, -2.75, -0.03, 0.5), PAPA_K = loc(R_K, 2.75, -0.03, 0.5), MAMA_K = loc(R_K, 0.9, 0, -2.3);
const kueche = (gesIch, gesPapa, gesMama, o = {}) => { Al.raumlicht(R_K, 9); R_K.schale.visible = false;
  stellen(ich, ICH_K, Math.PI / 2, { sitz: 1, ges: gesIch, armL: 0.9, armR: 0.9, ...(o.ich ?? {}) });
  if (gesPapa) stellen(papa, PAPA_K, -Math.PI / 2, { sitz: 1, ges: gesPapa, armL: 0.9, armR: 0.9, ...(o.papa ?? {}) });
  if (gesMama) stellen(mama, MAMA_K, -0.95, { ges: gesMama, armR: 0.5, armRz: -0.2, ...(o.mama ?? {}) }); };
// Hook auf dem Dorfplatz: ich vorn mit „3.000 €“ (grün), Geld regnet; Papa und Mama hinter mir mit „5 €“ (rot)
const HK = DP(37, 4.2, 23.2), ICH_H = DP(36.7, 0.28, 16.0), PAPA_H = DP(34.3, 0.28, 12.6), MAMA_H = DP(39.2, 0.28, 12.8);
sh(E[0] + 0.1, (t, q) => { tag(); const tg = wz("gehalt", 0), tf = wz("fünf", 0);
  stellen(ich, ICH_H, zu(ICH_H, HK), { ges: t > tg ? "lachen" : "froh", armL: t > tg ? 2.8 : 0.4, armR: t > tg ? 2.8 : 0.4, huepf: t > tg ? 0.1 * Math.abs(Math.sin(t * 7)) : 0 });
  stellen(papa, PAPA_H, zu(PAPA_H, HK), { ges: t > tf ? "traurig" : "froh", armL: 0.3, armR: 0.3 }); stellen(mama, MAMA_H, zu(MAMA_H, HK), { ges: t > tf ? "schwitzen" : "froh", armL: 0.3, armR: 0.3 });
  if (t > tg - 0.3) { Al.kopfzahl(ich, betrag(3000), { farbe: GRUEN, groesse: 0.8 }); Al.geldSetzen(t, true, { x: ICH_H.x, y: 9, z: ICH_H.z, t0: tg - 0.3, kraft: 2.0 }); }
  if (t > tf - 0.3) { Al.kopfzahl(papa, betrag(5), { farbe: ROT, groesse: 0.8 }); Al.kopfzahl(mama, betrag(5), { farbe: ROT, groesse: 0.8 }); }
  kamera.fahrt(q, HK, DP(36.9, 4.0, 22.6), DP(36.7, 3.8, 12), DP(36.7, 3.8, 11.6), 62); tagLicht(); });
// 1 Meine kleine Schwester im Babybett, goldenes „?“ – sie kann noch nicht mal sprechen
sh(E[1] + 0.06, (t, q) => { zimmerNacht(); Rq.ZIMMER.licht.intensity = 6; babyImBett(baby, "schlaf"); if (t > wz("sprechen", 1) - 0.8) Al.kopfzahl(baby, "?", { farbe: GOLD, groesse: 1.0, hoehe: 2.6 });
  const k = kopfZiel(baby, -0.2); kamera.fahrt(q, ZI(2.6, 4.2, 0.6), ZI(2.6, 3.8, -0.6), k, k, 46); licht(0.5, "#a0b0ff", 0.6, "#8aa0ff"); Z_.vignette = 0.55; wisch(t, 1); });
// 2 Zahltag in der Küche: Geld regnet auf den Tisch, Zähler 0 → 3.000 €

sh(E[2] + 0.06, (t, q) => { Al.raumlicht(R_K, 9); R_K.schale.visible = false; const tz = wz("dreitausend", 2) - 0.3;
  stellen(ich, ICH_K, Math.PI / 2, { sitz: 1, ges: t > tz ? "lachen" : "froh", armL: t > tz ? 2.4 : 0.9, armR: t > tz ? 2.4 : 0.9 });
  Al.geldSetzen(t, t > Z[2], { x: ICH_K.x + 1.4, y: 6.4, z: ICH_K.z, t0: Z[2], kraft: 1.2, n: 50 }); geld(B.zaehlen(t, Z[2] + 0.2, tz + 0.5, 0, 3000)); if (t > tz) plus("+" + betrag(3000), tz);
  kamera.fahrt(q, loc(R_K, 0.2, 4.4, 2.8), loc(R_K, -0.2, 4.3, 2.4), loc(R_K, -2.6, 3.0, 0.5), loc(R_K, -2.6, 3.0, 0.5), 50); innen(); wisch(t, 2); });
// 3 Papa kriegt fünf Euro und muss um acht ins Bett: Stube, Papa im Sessel, Wanduhr 20:00, ich zeige aufs Bett
const PAPA_S = loc(R_S, -5.25, 0.3, 0.5), ICH_S = loc(R_S, -2.4, 0, -1.4);
const stube = (farbe = null) => { Al.raumlicht(R_S, 6, farbe); };
const uhrAn = () => { R_S.tv.updateMatrixWorld(true); wanduhr.visible = true; wanduhr.position.copy(R_S.tv.localToWorld(V(0, 2.25, 0.12))); wanduhr.quaternion.copy(R_S.tv.getWorldQuaternion(new B.THREE.Quaternion())); };
sh(E[3] + 0.06, (t, q) => { stube(); uhrAn(); TV([B.T({ de: "FUSSBALL", en: "FOOTBALL" }), "2 : 1"], { bg: "#2a8a4a" }); const ta = wz("acht", 3) - 0.3;
  stellen(papa, PAPA_S, Math.PI / 2, { sitz: 1, ges: t > ta ? "traurig" : "froh", armL: 0.35, armR: 0.35 }); Al.kopfzahl(papa, betrag(5), { farbe: ROT, groesse: 0.8 });
  stellen(ich, ICH_S, zu(ICH_S, PAPA_S), { ges: "ernst", armR: t > ta ? 1.5 : 0.3, armRz: -0.1 }); if (t > ta) Z_.zaehler = { wert: B.T({ de: "20:00", en: "8:00 PM" }), einheit: "", farbe: "rot" };
  kamera.fahrt(q, loc(R_S, 3.4, 5.8, 4.6), loc(R_S, 2.8, 5.6, 4.3), loc(R_S, -3.8, 3.4, 0.4), loc(R_S, -3.8, 3.4, 0.4), 62); innen(0.7); wisch(t, 3); });
// 4 Papa: „Bitte! Nur noch zehn Minuten Fernsehen!“ (bettelt, Hände zusammen)
sh(E[4] + 0.06, (t, q) => { stube(); uhrAn(); TV([B.T({ de: "FUSSBALL", en: "FOOTBALL" }), "2 : 1"], { bg: "#2a8a4a" });
  stellen(papa, PAPA_S, Math.PI / 2, { sitz: 1, ges: Fg.mund(t) === "reden" ? "reden" : "traurig", armL: 1.5, armR: 1.5, armLz: 0.45, armRz: -0.45 });
  const k = kopfZiel(papa, -0.5); kamera.fahrt(q, loc(R_S, -1.2, 4.4, 2.2), loc(R_S, -1.7, 4.3, 1.8), k, k, 48); innen(0.7); Z_.zaehler = { wert: B.T({ de: "20:00", en: "8:00 PM" }), einheit: "", farbe: "rot" }; wisch(t, 4); });
// 5 Achterbahn im Garten: Wagen fährt, ich jubele, Zähler 3.000 → 400 €
const vorstadtTag = () => { Al.VORSTADT.nacht(false); tag(); };
const ICH_B = VS(59, 0.04, -10);
const bahnFahrt = (t, an = true) => { bahn.visible = true; bahn.position.copy(BAHN_P); bahn.userData.setze(an ? (0.3 + (t * 0.09)) % 1 : 0.55); };
sh(E[5] + 0.06, (t, q) => { vorstadtTag(); const ta = wz("achterbahn", 5); bahn.scale.setScalar(pop(t, ta - 0.1, 0.4)); bahnFahrt(t);
  stellen(ich, ICH_B, zu(ICH_B, VS(62, 0, -2)), { ges: t > ta ? "lachen" : "idee", armL: t > ta ? 2.5 : 0.4, armR: t > ta ? 2.5 : 1.8, huepf: t > ta ? 0.12 * Math.abs(Math.sin(t * 7)) : 0 });
  geld(t > ta ? 400 : 3000); if (t > ta) plus("−" + betrag(2600), ta, "rot");
  kamera.fahrt(q, VS(64, 4.0, -2), VS(63, 4.2, -4), VS(46, 6.0, -22), VS(46, 6.5, -22), 62); tagLicht(); wisch(t, 5); });
// 6 Aber dann bekommen alle Kinder der Stadt ihr Gehalt: Dorfplatz voller Kinder, „3.000 €“ über jedem Kopf, Geld fliegt
sh(E[6] + 0.1, (t, q) => { tag(); const tk = wz("kinder", 6) - 0.2; kinder({ armeHoch: (i) => (t > tk && i % 3 !== 1 ? 1 : 0), huepf: (i) => (t > tk ? 0.08 * Math.max(0, Math.sin(t * 6 + i)) : 0) });
  if (t > tk) { Z_.mengeZahl = { text: () => betrag(3000), farbe: GRUEN, groesse: 0.45 }; Al.geldSetzen(t, true, { x: MC.x - 4, y: 14, z: MC.z + 6, t0: tk, kraft: 5 }); }
  kamera.fahrt(q, DP(44, 13, 34), DP(43, 11.5, 31), DP(38, 1.5, 4), DP(38, 2.0, 2), 60); tagLicht(); wisch(t, 6); });
// 7 Ein Zehnjähriger kauft die ganze Einkaufsstraße: Sonnenbrille, Goldkette, an allen Läden „VERKAUFT“
const REICH_P = DP(0.5, 0.05, -24);
sh(E[7] + 0.06, (t, q) => { tag(); const te = wz("einkaufsstraße", 7) - 0.3; if (t > te) schilder(B.T({ de: "VERKAUFT", en: "SOLD" }));
  stellen(reich, REICH_P, zu(REICH_P, DP(2.5, 0, -8)), { ges: t > te ? "lachen" : "froh", armL: 0.4, armR: t > te ? 2.4 : 0.4 }); Al.kopfzahl(reich, "10", { farbe: GOLD, groesse: 0.7 });
  kamera.fahrt(q, DP(2.8, 2.6, -11), DP(2.4, 2.8, -13), DP(-1, 4.6, -46), DP(-1, 5.0, -50), 60); tagLicht(); wisch(t, 7); });
// 8 Eltern-Schlange am Taschengeld-Schalter, zwei Kilometer lang, „5 €“ über jedem Kopf
const Q_X = DP(0, 0, 0).x, Q_Z = DP(0, 0, 18).z;
sh(E[8] + 0.06, (t, q) => { tag(); TS.visible = true; Z_.menge = { dx: Q_X, dz: Q_Z, ohne: (x, z) => Math.abs(x - Q_X) > 2.4 || z > DP(0, 0, 40.5).z };
  Z_.mengeZahl = { text: () => betrag(5), farbe: ROT, groesse: 0.55 };
  const pp = DP(0.2, 0.05, 41.0); stellen(papa, pp, Math.PI, { ges: "traurig", armL: 0.3, armR: 1.2 }); Al.kopfzahl(papa, betrag(5), { farbe: ROT, groesse: 0.7 });
  if (t > wz("kilometer", 8) - 0.3) Z_.zaehler = { wert: B.T({ de: "2 km", en: "1 mile" }), einheit: "", farbe: "gelb" };
  kamera.fahrt(q, DP(5.6, 3.3, 45.5), DP(5.5, 3.2, 44.8), DP(3.8, 2.4, 35.5), DP(3.8, 2.4, 34.8), 60); tagLicht(); wisch(t, 8); });
// 9 Die neue Präsidentin ist neun: Aula, Banner „SCHULE VERBOTEN“, Kinder jubeln; Zähler Schulen weltweit → 0
const pultSchild = Al.leinwand(2.2, 0.6, { px: 512 }); pultSchild.position.copy(A.pos(0, 4.1, -24.27)); Wt.scene.add(pultSchild);
Al.schreibe(pultSchild, [B.T({ de: "PRÄSIDENTIN", en: "PRESIDENT" })], { bg: "#1e2a5a", fg: "#ffd23a", font: "900 96px 'Inter Display', Inter, sans-serif" });
sh(E[9] + 0.06, (t, q) => { const ts = wz("schule", 9) - 0.2, tw = wz("welt", 9) - 0.3; Al.raumlicht(A, 30); pultSchild.visible = true;
  A.kinder(1, t > ts ? 0.5 : 0, t); Al.schreibe(A.banner, [t > ts ? B.T({ de: "SCHULE VERBOTEN", en: "NO MORE SCHOOL" }) : B.T({ de: "LIVE", en: "LIVE" })], { bg: "#c82a2a", fg: "#ffffff", font: "900 200px 'Inter Display', Inter, sans-serif" });
  stellen(praesidentin, A.pos(2.8, 2.2, -25.6), -0.15, { ges: t > ts ? "lachen" : Fg.mund(t), armL: 0.45, armR: t > ts ? 2.5 + 0.2 * Math.sin(t * 6) : 0.6, armLz: 0.15, armRz: -0.2 });
  Al.kopfzahl(praesidentin, "9", { farbe: GOLD, groesse: 0.7, hoehe: 2.0 });
  if (t > tw) Z_.zaehler = { wert: B.T({ de: "SCHULEN WELTWEIT: 0", en: "SCHOOLS WORLDWIDE: 0" }), einheit: "", farbe: "gelb" };
  const k = kopfZiel(praesidentin, -0.3); kamera.fahrt(q, A.pos(4.5, 6.4, -6.0), A.pos(4.0, 6.2, -9.0), V(k.x - 0.6, k.y - 1.4, k.z), V(k.x - 0.6, k.y - 1.2, k.z), 54); licht(0.8, "#fff4e4", 0.5, "#e0e8ff"); wisch(t, 9); });
// 10 Doch dann kommt die erste Rechnung: Küche, ich halte den langen Zettel
const zettel = (f) => { f.updateMatrixWorld(true); const h = Fg.handPos(f, true), h2 = Fg.handPos(f, false); rechnung.visible = true; rechnung.position.set((h.x + h2.x) / 2, (h.y + h2.y) / 2 - 0.3, (h.z + h2.z) / 2); rechnung.rotation.set(0, f.rotation.y, 0); rechnung.translateZ(0.25); };
const ICH_KS = loc(R_K, 2.4, 0, -2.4);
sh(E[10] + 0.06, (t, q) => { Al.raumlicht(R_K, 9); R_K.schale.visible = false; stellen(ich, ICH_KS, 0.1, { ges: t > wz("rechnung", 10) - 0.2 ? "staunen" : "froh", armL: 1.3, armR: 1.3, armLz: 0.25, armRz: -0.25 }); zettel(ich); geld(400);
  const k = kopfZiel(ich, -1.1); kamera.fahrt(q, loc(R_K, 3.0, 4.4, 1.8), loc(R_K, 2.9, 4.3, 1.5), k, k, 52); innen(); wisch(t, 10); });
// 11 Miete, Strom, Essen (Zähler stürzt ins Minus) – und die Achterbahn ist kaputt (Rauch, Wagen steht)
const tM = () => wz("miete", 11), tSt = () => wz("strom", 11), tEs = () => wz("essen", 11);
sh(wz("achterbahn", 11) - 0.25, (t, q) => { Al.raumlicht(R_K, 9); R_K.schale.visible = false; const n = [tM(), tSt(), tEs()].filter(x => t > x).length;
  stellen(ich, ICH_KS, 0.1, { ges: n >= 2 ? "schwitzen" : "staunen", armL: 1.3, armR: 1.3, armLz: 0.25, armRz: -0.25 }); zettel(ich);
  geld([400, -800, -1100, -2000][n]); if (n) plus(["", "−" + betrag(1200), "−" + betrag(300), "−" + betrag(900)][n], [0, tM(), tSt(), tEs()][n], "rot");
  const k = kopfZiel(ich, -0.6); kamera.fahrt(q, loc(R_K, 2.0, 4.2, 1.7), loc(R_K, 2.1, 4.1, 1.4), k, k, 48); innen(); wisch(t, 11); });
sh(E[11] + 0.06, (t, q) => { vorstadtTag(); bahn.scale.setScalar(1); bahnFahrt(t, false); geld(-2000);
  const w = bahn.userData.wagen; w.updateMatrixWorld(true); const wp = w.getWorldPosition(V(0, 0, 0)); Al.rauch(t, true, { x: wp.x, y: wp.y + 0.6, z: wp.z, t0: wz("achterbahn", 11) - 0.3, staerke: 0.8 });
  stellen(ich, ICH_B, zu(ICH_B, wp), { ges: "weinen", armL: 0.3, armR: 0.3 });
  kamera.fahrt(q, VS(66, 3.6, 2), VS(65, 3.8, 0.5), V(wp.x, wp.y - 3, wp.z), V(wp.x, wp.y - 2.6, wp.z), 62); tagLicht(); wisch(t, 11, wz("achterbahn", 11) - 0.25 - Z[11] + 0.06); });
// 12 Mama: „Tja, Schatz. Willkommen im echten Leben.“ (lehnt an der Theke, ganz ruhig)
sh(E[12] + 0.06, (t, q) => { Al.raumlicht(R_K, 9); R_K.schale.visible = false; stellen(mama, MAMA_K, -0.95, { ges: Fg.mund(t) === "reden" ? "reden" : "froh", armL: 0.3, armR: 1.3, armRz: -0.3 });
  stellen(ich, ICH_KS, Math.PI + 0.6, { ges: "traurig", armL: 0.4, armR: 0.4 }); geld(-2000);
  const k = kopfZiel(mama, -0.5); kamera.fahrt(q, loc(R_K, -1.9, 4.6, 3.6), loc(R_K, -1.6, 4.6, 3.2), k, k, 46); innen(); wisch(t, 12); });
// 13 Nach einer Woche ist jedes Kind pleite: Dorfplatz, Gewitter, „0 €“ rot über jedem Kopf, ich vorn traurig
sh(E[13] + 0.1, (t, q) => { tag(); Wt.U.uGewitter.value = kl((t - Z[13]) / 1.2) * 0.8; kinder({ ohne: (x, z) => z > DP(0, 0, 12).z }); Z_.mengeZahl = { text: () => betrag(0), farbe: ROT, groesse: 0.45 };
  const p = DP(36.5, 0.28, 15.5), K = DP(37, 4.4, 23.5); stellen(ich, p, zu(p, K), { ges: "weinen", armL: 0.3, armR: 0.3, neig: 0.1 }); Al.kopfzahl(ich, betrag(0), { farbe: ROT, groesse: 0.8 });
  Z_.zaehler = { wert: B.T({ de: "TAG 7", en: "DAY 7" }), einheit: "", farbe: "rot" };
  kamera.fahrt(q, K, DP(36.8, 4.6, 22.4), DP(37, 3.0, 9), DP(37, 3.3, 6), 58); licht(1.1, "#d8e0f0", 0.8, "#ffffff"); wisch(t, 13); });
// 14 Alle Konten stehen auf null – bis auf eins (Fernseher: Bank-Übersicht)
sh(E[14] + 0.06, (t, q) => { stube("#e8f0ff"); const te = wz("eins", 14) - 0.2;
  if (t < te) TV([B.T({ de: "ALLE KONTEN", en: "ALL ACCOUNTS" }), betrag(0)], { bg: "#1a1a22", fg: "#ff4a4a" });
  else TV([B.T({ de: "1 KONTO", en: "1 ACCOUNT" }), betrag(36000)], { bg: "#123a22", fg: "#4ef07a" });
  kamera.fahrt(q, loc(R_S, -1.6, 3.3, 1.0), loc(R_S, -1.0, 3.3, 1.0), loc(R_S, 6.8, 3.2, 1), loc(R_S, 6.8, 3.2, 1), 44); innen(0.7); wisch(t, 14); });
// 15 Meine kleine Schwester, ein Jahr alt: Babybett, „36.000 €“ über ihrem Kopf
sh(E[15] + 0.06, (t, q) => { zimmerTag(); babyImBett(baby, t > wz("schwester", 15) ? "lachen" : "froh", { armL: 1.2, armR: 1.2 }); Al.kopfzahl(baby, betrag(36000), { farbe: GRUEN, groesse: 0.8, hoehe: 2.6 });
  if (t > wz("jahr", 15) - 0.4) Z_.zaehler = { wert: B.T({ de: "1 JAHR", en: "1 YEAR" }), einheit: "", farbe: "gelb" };
  const k = kopfZiel(baby, 0.2); kamera.fahrt(q, ZI(2.2, 4.4, 0.8), ZI(2.4, 4.0, 0.0), k, k, 52); licht(0.7, "#ffe8d0", 0.4, "#f0d0ff"); wisch(t, 15); });
// 16 Sie hat nie etwas ausgegeben, sie kann ja noch nicht mal laufen: Baby will aufstehen und plumpst zurück; ich staune daneben
sh(E[16] + 0.06, (t, q) => { zimmerTag(); const tl = wz("laufen", 16); const hoch = t > tl - 0.8 && t < tl ? Math.sin(Math.PI * (t - tl + 0.8) / 0.8) : 0;
  babyImBett(baby, t > tl ? "lachen" : "froh", { armL: 1.5 + hoch, armR: 1.5 + hoch, huepf: 0.25 * hoch }); Al.kopfzahl(baby, betrag(36000), { farbe: GRUEN, groesse: 0.8, hoehe: 2.6 });
  const pi = ZI(4.4, 0, -1.4); stellen(ich, pi, zu(pi, ZI(...BETT_L)), { ges: "staunen", armL: 0.5, armR: 0.5 }); Al.kopfzahl(ich, betrag(0), { farbe: ROT, groesse: 0.6 });
  ZF(q, [0.2, 4.6, 2.2], [0.4, 4.4, 1.7], [3.2, 2.9, -2.4], [3.2, 2.9, -2.4], 60); licht(0.7, "#ffe8d0", 0.4, "#f0d0ff"); wisch(t, 16); });
// 17 Also verkauft ihr die ganze Stadt alles – für einen Euro: Baby im Kinderwagen auf dem Platz, alle Kinder davor mit „1 €“
const WAGEN_P = DP(22, 0.28, 0);
sh(E[17] + 0.06, (t, q) => { tag(); babyImWagen(baby, WAGEN_P, -Math.PI / 2, "lachen", { armL: 1.4, armR: 1.4 });
  kinder({ armeHoch: (i) => (i % 2 ? 1 : 0), ohne: (x, z) => nahBei(WAGEN_P, 5)(x, z) }); if (t > wz("euro", 17) - 0.4) Z_.mengeZahl = { text: () => betrag(1), farbe: GOLD, groesse: 0.6 };
  geld(B.zaehlen(t, wz("euro", 17), E[17], 36000, 35000), "gruen");
  kamera.fahrt(q, DP(15.2, 3.6, 4.0), DP(15.8, 3.5, 3.6), DP(24, 2.6, -0.2), DP(24, 2.6, -0.4), 58); tagLicht(); wisch(t, 17); });
// 18 Die Achterbahn. Die Einkaufsstraße. Sogar das Rathaus. (drei schnelle Schnitte, überall „VERKAUFT FÜR 1 €“)
const SOLD = () => B.T({ de: "VERKAUFT FÜR 1 €", en: "SOLD FOR $1" });
const t18a = () => wz("einkaufsstraße", 18) - 0.25, t18b = () => wz("rathaus", 18) - 0.45;
sh(t18a(), (t, q) => { vorstadtTag(); bahn.scale.setScalar(1); bahnFahrt(t); bahnSchild.visible = true; bahnSchild.position.copy(VS(55.5, 2.2, -5)); bahnSchild.rotation.y = zu(VS(55.5, 0, -5), VS(62, 0, 2));
  Al.schreibe(bahnSchild, [SOLD()], { bg: "#c82a2a", fg: "#ffffff", font: "900 120px 'Inter Display', Inter, sans-serif" });
  kamera.fahrt(q, VS(62, 4.0, 2), VS(61, 4.2, 0), VS(46, 4.5, -18), VS(46, 4.8, -18), 62); tagLicht(); wisch(t, 18); });
sh(t18b(), (t, q) => { tag(); schilder(SOLD());
  kamera.fahrt(q, DP(-1.5, 3.2, -22), DP(-1.2, 3.4, -25), DP(1.5, 6.0, -60), DP(1.5, 6.2, -64), 56); tagLicht(); wisch(t, 18, t18a() - Z[18] + 0.06); });
sh(E[18] + 0.06, (t, q) => { tag(); rhSchild.visible = true; Al.schreibe(rhSchild, [SOLD()], { bg: "#c82a2a", fg: "#ffffff", font: "900 150px 'Inter Display', Inter, sans-serif" });
  kamera.fahrt(q, DP(-58, 3.0, 12), DP(-60, 3.4, 10), DP(-72, 8.0, -21), DP(-72, 8.4, -21), 60); tagLicht(); wisch(t, 18, t18b() - Z[18] + 0.06); });
// 19 Jetzt gehört ihr die ganze Stadt: Baby mit Krone im Kinderwagen vor dem Rathaus, Kinder-Menge jubelt, Konfetti
const RW_P = DP(-72, 0.05, -10.5);
const rathausPlatz = (o = {}) => { Z_.menge = { dx: RW_P.x, dz: DP(0, 0, 8).z, groesse: 0.72, huepf: o.huepf ?? (() => 0), armeHoch: o.armeHoch ?? (() => 0), ohne: (x, z) => z < DP(0, 0, -6).z || nahBei(RW_P, 4.5)(x, z) }; };
sh(E[19] + 0.06, (t, q) => { tag(); rhSchild.visible = true; Al.schreibe(rhSchild, [B.T({ de: "UNSERE CHEFIN", en: "OUR BOSS" })], { bg: "#e8b830", fg: "#3a2a10", font: "900 150px 'Inter Display', Inter, sans-serif" });
  babyImWagen(babyKrone, RW_P, 0, "lachen", { armL: 2.4, armR: 2.4 }); rathausPlatz({ armeHoch: () => 1, huepf: (i) => 0.08 * Math.max(0, Math.sin(t * 6 + i)) });
  Rq.konfettiW.position.copy(RW_P.clone().add(V(0, 0, 10))); Rq.konfettiSetzen(t, true);
  kamera.fahrt(q, DP(-68.5, 9.5, 1), DP(-69, 9.0, -0.5), DP(-72, 2.8, -11), DP(-72, 2.6, -11), 58); tagLicht(); wisch(t, 19); });
// 20 Und ihr erstes Gesetz? (Nahaufnahme Baby mit Krone, goldenes „?“, alle still)
sh(E[20] + 0.06, (t, q) => { tag(); rathausPlatz(); babyImWagen(babyKrone, RW_P, 0, "ernst", { armL: 0.6, armR: 0.6 }); Al.kopfzahl(babyKrone, "?", { farbe: GOLD, groesse: 0.9, hoehe: 1.8 });
  const k = kopfZiel(babyKrone, 0.1); kamera.fahrt(q, RW_P.clone().add(V(1.2, 4.4, 5.0)), RW_P.clone().add(V(0.9, 4.2, 4.2)), k, k, 46); tagLicht(); Z_.vignette = 0.5; wisch(t, 20); });
// 21 Ab heute gibt es für alle nur noch Brei: Banner am Rathaus, Baby zeigt drauf, Menge erstarrt
sh(E[21] + 0.06, (t, q) => { tag(); const tb = wz("brei", 21) - 0.3; rhSchild.visible = true;
  Al.schreibe(rhSchild, [t > tb ? B.T({ de: "NUR NOCH BREI", en: "ONLY MUSH" }) : B.T({ de: "GESETZ NR. 1", en: "LAW NO. 1" })], { bg: t > tb ? "#f4ecd0" : "#1e2a5a", fg: t > tb ? "#8a5a2a" : "#ffd23a", font: "900 150px 'Inter Display', Inter, sans-serif" });
  babyImWagen(babyKrone, RW_P, 0, "lachen", { armL: 0.6, armR: t > tb ? 2.6 : 0.6 }); rathausPlatz();
  if (t > tb) Z_.mengeZahl = { text: () => "!", farbe: GOLD, groesse: 0.6 };
  kamera.fahrt(q, DP(-66, 7.5, 8), DP(-67, 7.8, 6), DP(-72, 5.0, -16), DP(-72, 5.6, -17), 62); tagLicht(); wisch(t, 21); });
// 22 Opa: „Endlich! Ich hab sowieso keine Zähne mehr!“ (Küche, Breischale, jubelt)
sh(DAUER + 1, (t, q) => { Al.raumlicht(R_K, 9); R_K.schale.visible = true; const po = loc(R_K, -2.75, -0.03, 0.5); stellen(opa, po, Math.PI / 2, { sitz: 1, ges: Fg.mund(t) === "reden" ? "lachen" : "froh", armL: 0.9, armR: 2.3 + 0.3 * Math.sin(t * 7), armRz: -0.2 });
  const k = kopfZiel(opa, -0.6); kamera.fahrt(q, loc(R_K, 0.6, 4.4, 2.6), loc(R_K, 0.2, 4.3, 2.2), V(k.x + 0.6, k.y, k.z), V(k.x + 0.6, k.y, k.z), 50); innen(); wisch(t, 22); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [tvBild, wanduhr, rechnung, bahn, bahnSchild, TS, rhSchild, wagen, bett, pultSchild, ...SCHILDER].forEach(o => o.visible = false);
  bahn.scale.setScalar(1); Al.KUECHE.schale.visible = true; Wt.U.uGewitter.value = 0; Rq.konfettiW.position.set(0, 0, 0); Rq.konfettiW.scale.set(1, 1, 1); } });
