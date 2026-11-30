// Folge 06 „Nein“ – eigenständige Folge (#45, #47, #48): In meiner Stadt bekommst du zehn Euro für jedes Nein, jedes Ja kostet fünfzig.
// Offene Frage: eine Million auf dem Konto, aber kein Eis. Eskalation: ich → Mama/Opa → Papa + Menge am Bäckerstand → Präsident im Fernsehen,
// weltweit kein Brot. Twist: Ich nicke nur. Zweiter Twist: „Jedes Nicken kostet hundert Euro“ – und Opa nickt beim Fernsehen ein.
// Neue Elemente (Bibliothek): O.marktstand (Bäcker- und Eisstand mit Kasse), O.eiswaffel, Z_.menge.ohne (niemand steht in Brunnen/Bäumen/Bänken, #49).
// Realistisch (#46/#49): Menge nur auf freiem Pflaster, Verkäufer hinter der Theke, Opa im Sessel, Präsident hinter dem Pult.
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
// Englische Fassung: deutsche Stichwörter → englische Wörter derselben Zeile
const EN = { nein: "no", ja: "yes", million: "million", eis: "ice", bezahlen: "pay", hunger: "hungry", fernsehen: "tv", bauch: "stomach", idee: "idea",
  nicke: "nod", null: "zero", hand: "hand", nicken: "nod", nickt: "nods" };
const wz = (w, i) => B.F.wz(EN_ ? (EN[w] ?? w) : w, i);
// alle Zeitpunkte eines Wortes in einer Zeile (z. B. die vier „Nein“ von Opa)
const alleWz = (w, i) => B.F.plan.zeilen[i].woerter.filter(x => B.F.sauber(x[2]).toLowerCase() === (EN_ ? (EN[w] ?? w) : w)).map(x => x[0]);
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const EU = EN_ ? " $" : " €";
const geld = (wert, farbe = "gruen") => { Z_.zaehler = { wert: Math.round(wert), einheit: EU, vorzeichen: false, farbe }; };
const plus = (text, t0, farbe = "gruen") => { Z_.plus = { text, t0, farbe }; };
const P10 = "+10" + EU, M50 = "−50" + EU, M100 = "−100" + EU;

const S = { struktur: true };
const ich = Fg.figur({ haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", haare: "#5a3418", frisur: "strubbel", kapuze: true, skala: 0.78, schuhe: "#e8e8e8", ...S });
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S });
const baecker = Fg.figur({ haut: "#e8b890", hemd: "#f8f8f8", hose: "#3a3a48", haare: "#3a2a1a", frisur: "kurz", muetze: "#f8f8f8", skala: 1.05, ...S });
const eisfrau = Fg.figur({ haut: "#c88a5a", hemd: "#f4a8c8", hose: "#3a3a5a", haare: "#2a1a10", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "streifen" } });
const praesident = Fg.figur({ haut: "#e8c0a0", hemd: "#f4f4f4", jacke: "#1e2436", hose: "#1e2436", haare: "#c8c8c8", frisur: "kurz", skala: 1.1, ...S });
const nachbar = Fg.figur({ haut: "#c88a5a", hemd: "#5a8a3a", hose: "#3a3a48", haare: "#2a1a10", frisur: "kurz", skala: 1.05, ...S, muster: { hemd: "streifen" } });

const DP = Al.BUNTDORF.pos;
const loc = (R, x, y, z) => V(R.g.position.x + x, y, R.g.position.z + z);
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const nah = (q, f, abst, seite = 0, h = 0, fov = 46) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); kamera.fahrt(q, f.localToWorld(V(seite, 3.4 + h, abst)), f.localToWorld(V(seite * 0.85, 3.4 + h, abst - 0.6)), V(k.x, k.y - 0.1, k.z), V(k.x, k.y - 0.1, k.z), fov); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;   // Drehung, damit eine Figur bei `von` nach `nach` schaut (Figuren schauen bei 0 nach +z)
const nahBei = (p, r) => (x, z) => Math.hypot(x - p.x, z - p.z) < r;
// Nicken: Kopf geht n-mal runter und hoch (kopfNeig), ab t0
const nicken = (t, t0, n = 2, dauer = 0.42, tief = 0.32) => { const u = (t - t0) / dauer; return u < 0 || u > n ? 0 : tief * Math.sin(Math.PI * (u % 1)); };

// ---- Kulissen (Bibliothek) ----
const BS = O.marktstand({ name: B.T({ de: "BÄCKER", en: "BAKERY" }), markise: ["#ffffff", "#e8603a"], ware: "brot" }); BS.position.copy(DP(19, 0.28, -4)); BS.rotation.y = Math.PI / 2; Wt.scene.add(BS);
const ES = O.marktstand({ name: B.T({ de: "EIS", en: "ICE CREAM" }), markise: ["#ffffff", "#3aa8e8"], ware: "eis" }); ES.position.copy(DP(57, 0.28, 5)); ES.rotation.y = -Math.PI / 2; Wt.scene.add(ES);
const eisIch = O.eiswaffel({ kugeln: ["#f8c8d8", "#8a5a3a"] }); Wt.scene.add(eisIch);
const eisHand = [O.eiswaffel({ kugeln: ["#fff2c8", "#9ae0a0"] }), O.eiswaffel({ kugeln: ["#8a5a3a"] }), O.eiswaffel({ kugeln: ["#f0e060", "#f8c8d8"] }), O.eiswaffel({ kugeln: ["#c8a0f0"] })]; eisHand.forEach(e => Wt.scene.add(e));
const brot = O.broetchen(); Wt.scene.add(brot);
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.85 }); Wt.scene.add(tvBild);
const halten = (eis, f, rechts = true, dy = -0.2) => { eis.visible = true; const h = Fg.handPos(f, rechts); eis.position.set(h.x, h.y + dy, h.z); eis.rotation.set(0, 0, 0); };

// Menge auf dem Dorfplatz – nur auf freiem Pflaster (Brunnen r 8,2 m, Bäume, Bänke, Stände, Platzrand), Issue #49
const PL = (x, z) => { const p = DP(x, 0, z); return [p.x, p.z]; };
const [BRx, BRz] = PL(38, 0), BAEUME = [[20, -18], [56, -18], [20, 18], [56, 18]].map(([x, z]) => PL(x, z)), BAENKE = [[30, -14], [46, -14], [30, 14], [46, 14]].map(([x, z]) => PL(x, z));
const [P0x, P0z] = PL(14, -24), [P1x, P1z] = PL(62, 24), [BSx, BSz] = PL(19, -4), [ESx, ESz] = PL(57, 5);
const frei = (x, z) => !(Math.hypot(x - BRx, z - BRz) < 9.2 || BAEUME.some(([a, b]) => Math.hypot(x - a, z - b) < 2.8) || BAENKE.some(([a, b]) => Math.abs(x - a) < 2.6 && Math.abs(z - b) < 1.6)
  || x < P0x + 1.2 || x > P1x - 1.2 || z < P0z + 1.2 || z > P1z - 1.2 || (x < BSx + 5.5 && Math.abs(z - BSz) < 5) || (x > ESx - 5 && Math.abs(z - ESz) < 5));
const MC = DP(40, 0, 0);
const menge = (t, o = {}) => { Z_.menge = { dx: MC.x, dz: MC.z, huepf: o.huepf ?? (() => 0), armeHoch: o.armeHoch ?? (() => 0), ohne: (x, z) => !frei(x, z) || (o.ohne ? o.ohne(x, z) : false) }; };

// Platz-Figuren
const ICH_ES = DP(54.3, 0.28, 5.3);      // ich vor dem Eisstand (Blick +x)
const EISFRAU = DP(58.6, 0.28, 5);       // hinter der Theke (Blick −x)
const BAECKER = DP(17.4, 0.28, -4);      // hinter der Bäckertheke (Blick +x)
const PAPA_BS = DP(21.7, 0.28, -4.4);    // Papa vor der Theke (Blick −x)

// 0 Hook: Dorfplatz, Menge mit „+10 €“ über den Köpfen, ich vorn
sh(E[0] + 0.1, (t, q) => { tag(); menge(t, { huepf: (i) => 0.05 * Math.max(0, Math.sin(t * 4 + i)) }); Z_.mengeZahl = { text: () => P10, farbe: "#4ef07a", groesse: 0.7 };
  const K0 = DP(37, 4.6, 23), K1 = DP(36.4, 4.3, 22); menge(t, { huepf: (i) => 0.05 * Math.max(0, Math.sin(t * 4 + i)), ohne: (x, z) => z > DP(0, 0, 10.5).z });
  const p = DP(36.5, 0.28, 15.5); stellen(ich, p, zu(p, K0), { ges: t > wz("nein", 0) ? "lachen" : "froh", armR: t > wz("nein", 0) ? 2.4 : 0.3, armRz: -0.2 });
  if (t > wz("nein", 0)) plus(P10, wz("nein", 0));
  kamera.fahrt(q, K0, K1, DP(36.6, 3.4, 9), DP(36.6, 3.3, 8), 58); tagLicht(); });
// 1 Jedes Ja kostet 50 €: Nachbar sagt Ja → Geld fliegt davon, Zähler rot
sh(E[1] + 0.1, (t, q) => { tag(); const tj = wz("ja", 1); const weg = t > tj;
  const K1a = DP(29.2, 4.8, 19.6); const pn = DP(25, 0.28, 9.5); stellen(nachbar, pn, zu(pn, K1a), { ges: weg ? "schwitzen" : "froh", armL: weg ? 1.3 : 0.2, armR: weg ? 1.3 : 0.2, armLz: weg ? 0.6 : 0, armRz: weg ? -0.6 : 0 });
  if (weg) { const k = Fg.kopfPos(nachbar); Al.geldSetzen(t, true, { x: k.x, y: k.y - 1.2, z: k.z, t0: tj, kraft: 4, n: 60 }); Z_.zaehler = { wert: M50, einheit: "", farbe: "rot" }; }
  kamera.fahrt(q, K1a, DP(28.6, 4.7, 18.6), DP(25, 4.0, 9.5), DP(25, 4.2, 9.5), 50); tagLicht(); wisch(t, 1); });
// 2 Eine Million auf dem Konto: Geldregen um mich, Zähler zählt hoch
sh(E[2] + 0.1, (t, q) => { tag(); const K2 = DP(34, 2.8, 20.5), p2 = DP(36, 0.28, 12.5); stellen(ich, p2, zu(p2, K2), { ges: "lachen", armL: 2.6, armR: 2.6, huepf: 0.2 * Math.abs(Math.sin(t * 5)) });
  const k = Fg.kopfPos(ich); Al.geldSetzen(t, true, { x: k.x, y: k.y + 1.0, z: k.z, t0: Z[2], kraft: 6 }); geld(B.zaehlen(t, Z[2], wz("million", 2) + 0.2, 0, 1000000));
  kamera.fahrt(q, K2, DP(34.4, 2.6, 19.4), DP(36, 3.8, 12.5), DP(36, 4.0, 12.5), 56); tagLicht(); wisch(t, 2); });
// 3 … kein einziges Eis: ich vor dem Eisstand, traurig; Verkäuferin dahinter
const eisstand = (t, gesIch, gesFrau, o = {}) => { tag(); stellen(ich, ICH_ES, Math.PI / 2 - (o.drehIch ?? 0.35), { ges: gesIch, ...(o.ich ?? {}) }); stellen(eisfrau, EISFRAU, -Math.PI / 2, { ges: gesFrau, ...(o.frau ?? {}) }); };
sh(E[3] + 0.1, (t, q) => { eisstand(t, t > wz("eis", 3) ? "traurig" : "ernst", "froh"); geld(1000000);
  kamera.fahrt(q, DP(55.0, 4.8, 15.0), DP(55.2, 4.6, 14.2), DP(55.6, 3.4, 5.0), DP(55.6, 3.4, 5.0), 52); tagLicht(); wisch(t, 3); });
// 4–5 Küche: Mama fragt „Willst du Frühstück?“ – ich: „Nein! Zehn Euro.“
const kueche = (t, gesIch, gesMama) => { const R = Al.KUECHE; Al.raumlicht(R, 9); R.schale.visible = false;
  brot.visible = true; brot.scale.setScalar(0.8); brot.position.copy(loc(R, -1.2, 2.32, 0.5));
  stellen(ich, loc(R, -2.75, -0.03, 0.5), Math.PI / 2, { sitz: 1, ges: gesIch, armL: 0.9, armR: 0.9 });
  stellen(mama, loc(R, 0.9, 0, -2.3), -0.95, { ges: gesMama, armR: 0.5, armRz: -0.2 }); };
sh(E[4] + 0.06, (t, q) => { kueche(t, "froh", Fg.mund(t)); geld(1000000); const R = Al.KUECHE; mama.updateMatrixWorld(true); const k = Fg.kopfPos(mama);
  kamera.fahrt(q, loc(R, -1.9, 4.6, 3.6), loc(R, -1.6, 4.6, 3.2), V(k.x, k.y - 0.3, k.z), V(k.x, k.y - 0.3, k.z), 48); licht(0.6, "#ffe8d0", 0.4, "#f0d0ff"); wisch(t, 4); });
sh(E[5] + 0.06, (t, q) => { const tn = wz("nein", 5); kueche(t, t > tn ? "lachen" : "froh", "staunen"); geld(t > tn ? 1000010 : 1000000); if (t > tn) plus(P10, tn);
  const R = Al.KUECHE; kamera.fahrt(q, loc(R, 0.2, 4.4, 2.8), loc(R, -0.2, 4.3, 2.4), loc(R, -2.6, 3.0, 0.5), loc(R, -2.6, 3.0, 0.5), 48); licht(0.6, "#ffe8d0", 0.4, "#f0d0ff"); wisch(t, 5); });
// 6–8 Opas Stube: Opa im Sessel vor dem Fernseher, sagt seit drei Wochen nur Nein; Geld regnet
const stube = (t, R = Al.STUBE, farbe = null) => { Al.raumlicht(R, 6, farbe); R.tv.updateMatrixWorld(true); tvBild.position.copy(R.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R.tv.getWorldQuaternion(new B.THREE.Quaternion())); };
const OPA_SESSEL = loc(Al.STUBE, -5.25, 0.3, 0.5), ICH_STUBE = loc(Al.STUBE, -3.0, 0, 3.0);
const opaSitzt = (t, ges, o = {}) => stellen(opa, OPA_SESSEL, Math.PI / 2, { sitz: 1, ges, armL: 0.35, armR: 0.35, ...o });
const TV = (zeilen, o = {}) => { tvBild.visible = true; Al.schreibe(tvBild, zeilen, { bg: o.bg ?? "#c82a2a", fg: "#ffffff", font: o.font ?? "900 120px 'Inter Display', Inter, sans-serif" }); };
const OPA_GELD = 4380210;
sh(E[6] + 0.06, (t, q) => { const R = Al.STUBE; stube(t); opaSitzt(t, "ernst"); TV([B.T({ de: "TAG 21", en: "DAY 21" }), B.T({ de: "OPA SAGT NUR NEIN", en: "GRANDPA SAYS NO" })], { bg: "#2a4ab8" });
  Al.kopfzahl(opa, B.T({ de: "NEIN", en: "NO" }), { farbe: "#ff4a4a", groesse: 0.8 });
  kamera.fahrt(q, loc(R, 1.6, 5.2, 4.6), loc(R, 1.0, 5.0, 4.2), loc(R, -4.8, 3.2, 0.6), loc(R, -4.8, 3.2, 0.6), 52); licht(0.7, "#ffe8d0", 0.4, "#f0d0ff"); wisch(t, 6); });
sh(E[7] + 0.06, (t, q) => { const R = Al.STUBE; stube(t); const ns = alleWz("nein", 7); const n = ns.filter(x => t > x).length;
  opaSitzt(t, Fg.mund(t) === "reden" ? "schreien" : "ernst", { armR: 1.6 + 0.4 * Math.sin(t * 9), armRz: -0.4 }); tvBild.visible = false;
  geld(OPA_GELD - 40 + n * 10); if (n) plus(P10, ns[n - 1]);
  opa.updateMatrixWorld(true); const k = Fg.kopfPos(opa); kamera.fahrt(q, loc(R, -1.0, 4.4, 1.9), loc(R, -1.5, 4.3, 1.6), V(k.x, k.y - 0.4, k.z), V(k.x, k.y - 0.4, k.z), 48); licht(0.7, "#ffe8d0", 0.4, "#f0d0ff"); wisch(t, 7); });
sh(E[8] + 0.06, (t, q) => { const R = Al.STUBE; stube(t); opaSitzt(t, "lachen", { armL: 2.4, armR: 2.4 }); tvBild.visible = false;
  Al.geldSetzen(t, true, { x: OPA_SESSEL.x + 1.0, y: 4.8, z: OPA_SESSEL.z - 1.3, t0: Z[8] - 0.2, kraft: 1.2, n: 50 }); geld(B.zaehlen(t, Z[8], E[8], OPA_GELD, OPA_GELD * 3));
  kamera.fahrt(q, loc(R, 2.2, 4.4, 4.6), loc(R, 1.6, 4.4, 4.2), loc(R, -4.6, 3.4, 0.5), loc(R, -4.6, 3.5, 0.5), 54); licht(0.7, "#ffe8d0", 0.4, "#f0d0ff"); wisch(t, 8); });
// 9 Das große Problem: Gewitter zieht auf, Papa vor dem Bäckerstand, Menge dahinter
const baeckerstand = (t, gesPapa, gesB, oP = {}) => { tag(); stellen(baecker, BAECKER, Math.PI / 2, { ges: gesB, armL: 0.5, armR: 0.5 }); stellen(papa, PAPA_BS, -Math.PI / 2, { ges: gesPapa, ...oP }); };
sh(E[9] + 0.1, (t, q) => { baeckerstand(t, "ernst", "froh"); menge(t, { ohne: (x, z) => nahBei(DP(35, 0, 19), 12)(x, z) || z > DP(0, 0, 12).z }); Wt.U.uGewitter.value = kl((t - Z[9]) / 1.5) * 0.8;
  kamera.fahrt(q, DP(36, 9.5, 20), DP(34, 9.0, 18), DP(24, 3.4, -3), DP(24, 3.4, -3.5), 56); tagLicht(); wisch(t, 9); });
// 10 Bäcker fragt: „Möchten Sie bezahlen?“ (über Papas Schulter)
sh(E[10] + 0.06, (t, q) => { baeckerstand(t, "ernst", t > wz("bezahlen", 10) - 0.6 ? Fg.mund(t) : "froh"); menge(t); Wt.U.uGewitter.value = 0.8;
  baecker.updateMatrixWorld(true); const k = Fg.kopfPos(baecker); kamera.fahrt(q, DP(25.2, 6.4, -1.8), DP(24.6, 6.2, -2.4), V(k.x, k.y - 0.4, k.z), V(k.x, k.y - 0.4, k.z), 44); tagLicht(); wisch(t, 10); });
// 11 Papa (Orus): „Nein! Natürlich nicht!“
sh(E[11] + 0.06, (t, q) => { const tn = wz("nein", 11); baeckerstand(t, t > tn ? "schreien" : "ernst", "staunen", { armL: 1.2, armR: 1.2, armLz: 1.0, armRz: -1.0 }); menge(t); Wt.U.uGewitter.value = 0.8;
  if (t > tn) { plus(P10, tn); Al.kopfzahl(papa, P10, { farbe: "#4ef07a", groesse: 0.8 }); }
  papa.updateMatrixWorld(true); const k = Fg.kopfPos(papa); kamera.fahrt(q, DP(16.6, 6.6, -6.4), DP(17.0, 6.4, -6.0), V(k.x, k.y - 0.4, k.z), V(k.x, k.y - 0.4, k.z), 46); tagLicht(); wisch(t, 11); });
// 12 Hinter ihm 2.000 Leute: über den Köpfen „NEIN!“, Kamera hinter der Theke
const NEIN = B.T({ de: "NEIN!", en: "NO!" });
sh(E[12] + 0.06, (t, q) => { baeckerstand(t, "ernst", "schwitzen"); menge(t, { armeHoch: (i) => (i % 3 === 0 ? 1 : 0) }); Wt.U.uGewitter.value = 0.8;
  Z_.mengeZahl = { text: () => NEIN, farbe: "#ff5a4a", groesse: 0.75 }; Z_.zaehler = { wert: B.T({ de: "2.000 × NEIN", en: "2,000 × NO" }), einheit: "", farbe: "gelb" };
  kamera.fahrt(q, DP(15.6, 9.2, -12.8), DP(16.0, 9.6, -11.8), DP(34, 3.0, 1), DP(36, 3.0, 1), 58); tagLicht(); wisch(t, 12); });
// 13 Die ganze Stadt ist Millionär – und hat Hunger: „1 MIO €“ über allen Köpfen, Papa hält sich den Bauch
const MIO = B.T({ de: "1 MIO €", en: "$1 MILLION" });
const K13 = DP(15.0, 6.0, -6.8);
sh(E[13] + 0.06, (t, q) => { baeckerstand(t, t > wz("hunger", 13) - 0.3 ? "traurig" : "ernst", "ernst", { armL: 0.6, armR: 0.6, armLz: 0.5, armRz: -0.5 }); menge(t, { ohne: nahBei(K13, 8) }); Wt.U.uGewitter.value = 0.8;
  Z_.mengeZahl = { text: () => MIO, farbe: "#4ef07a", groesse: 0.7 };
  kamera.fahrt(q, K13, DP(15.2, 5.8, -6.4), DP(24, 4.0, -3.4), DP(24.5, 4.0, -3.2), 52); tagLicht(); wisch(t, 13); });
// 14 Präsident im Fernsehen sagt nur Nein: erst direkt am Pult (Aula), dann auf Opas Fernseher
const A = Al.AULA;
const pultSchild = Al.leinwand(2.2, 0.6, { px: 512 }); pultSchild.position.copy(A.pos(0, 4.1, -24.27)); Wt.scene.add(pultSchild);
Al.schreibe(pultSchild, [B.T({ de: "PRÄSIDENT", en: "PRESIDENT" })], { bg: "#1e2a5a", fg: "#ffd23a", font: "900 96px 'Inter Display', Inter, sans-serif" });
const praes = (t, ges) => { Al.raumlicht(A, 30); A.kinder(0); pultSchild.visible = true; Al.schreibe(A.banner, [B.T({ de: "LIVE", en: "LIVE" })], { bg: "#c82a2a", fg: "#ffffff", font: "900 220px 'Inter Display', Inter, sans-serif" });
  stellen(praesident, A.pos(0, 2.2, -26.5), 0, { ges, armL: 0.45, armR: 0.45, armLz: 0.15, armRz: -0.15 }); Al.kopfzahl(praesident, NEIN, { farbe: "#ff4a4a", groesse: 0.9, hoehe: 2.0 }); };
const tP = wz("fernsehen", 14) - 0.1;
sh(tP, (t, q) => { praes(t, "ernst"); kamera.fahrt(q, A.pos(0.8, 6.0, -16.5), A.pos(0.5, 6.0, -17.8), A.pos(0, 6.6, -26.5), A.pos(0, 6.8, -26.5), 50); licht(0.8, "#fff4e4", 0.5, "#e0e8ff"); wisch(t, 14); });
sh(E[14] + 0.06, (t, q) => { const R = Al.STUBE; stube(t); praes(t, Fg.mund(t) === "reden" ? "schreien" : "ernst"); opaSitzt(t, "staunen"); stellen(ich, ICH_STUBE, 1.3, { ges: "staunen" });
  Al.handyBlick(A.pos(0, 6.9, -19.0), A.pos(0, 6.6, -26.5), 96); Al.raumlicht(A, 60); Al.fernseherAn(); tvBild.visible = false;
  kamera.fahrt(q, loc(R, -2.0, 3.4, 1.0), loc(R, -1.4, 3.4, 1.0), loc(R, 6.8, 3.2, 1), loc(R, 6.8, 3.2, 1), 50); licht(0.7, "#ffe8d0", 0.4, "#f0d0ff"); });
// 15 Weltweit kein Brot verkauft: Eilmeldung im Fernseher
sh(E[15] + 0.06, (t, q) => { const R = Al.STUBE; stube(t); opaSitzt(t, "angst"); stellen(ich, ICH_STUBE, 1.3, { ges: "angst" });
  TV([B.T({ de: "EILMELDUNG", en: "BREAKING NEWS" }), B.T({ de: "BROTE WELTWEIT: 0", en: "BREAD SOLD: 0" })]);
  kamera.fahrt(q, loc(R, -1.6, 3.3, 1.0), loc(R, -1.2, 3.3, 1.0), loc(R, 6.8, 3.2, 1), loc(R, 6.8, 3.2, 1), 50); licht(0.7, "#ffe8d0", 0.4, "#f0d0ff"); wisch(t, 15); });
// 16 Mein Bauch knurrt lauter als Opas Fernseher (ich halte mir den Bauch, Opa schaut weiter)
sh(E[16] + 0.06, (t, q) => { const R = Al.STUBE; stube(t); opaSitzt(t, "ernst"); TV([B.T({ de: "EILMELDUNG", en: "BREAKING NEWS" }), B.T({ de: "BROTE WELTWEIT: 0", en: "BREAD SOLD: 0" })]);
  stellen(ich, ICH_STUBE, 1.5, { ges: t > wz("bauch", 16) ? "kneifen" : "traurig", armL: 0.7, armR: 0.7, armLz: 0.7, armRz: -0.7, neig: 0.12 });
  ich.updateMatrixWorld(true); const k = Fg.kopfPos(ich); kamera.fahrt(q, loc(R, 0.4, 3.6, 3.4), loc(R, 0.0, 3.5, 3.2), V(k.x, k.y - 0.6, k.z), V(k.x, k.y - 0.5, k.z), 54); licht(0.7, "#ffe8d0", 0.4, "#f0d0ff"); wisch(t, 16); });
// 17 Dann hatte ich eine Idee (Nahaufnahme)
sh(E[17] + 0.06, (t, q) => { const R = Al.STUBE; stube(t); opaSitzt(t, "ernst"); tvBild.visible = false; stellen(ich, ICH_STUBE, 1.5, { ges: t > wz("idee", 17) - 0.2 ? "idee" : "ernst", armR: t > wz("idee", 17) ? 2.2 : 0.3, armRz: -0.2 });
  nah(q, ich, 4.6, 0.6, 0.1, 44); licht(0.8, "#ffe8d0", 0.5, "#f0d0ff"); wisch(t, 17); });
// 18 Eisverkäuferin fragt: „Möchtest du ein Eis?“ und hält eine Waffel hoch
const eisHoch = (t) => { const u = kl((t - Z[18] - 0.2) / 0.5); return { armR: 1.4 * u + 0.2, armRz: 0 }; };
sh(E[18] + 0.06, (t, q) => { eisstand(t, "ernst", Fg.mund(t), { frau: eisHoch(t) }); halten(eisIch, eisfrau, true); geld(1000010);
  const k = Fg.kopfPos(eisfrau), hz = Fg.handPos(eisfrau, true), m = k.clone().lerp(hz, 0.4); kamera.fahrt(q, DP(51.4, 4.9, 3.2), DP(52.0, 4.8, 3.6), m, m, 52); tagLicht(); wisch(t, 18); });
// 19 Ich sage nichts. Ich nicke nur. (Nahaufnahme, Mund zu, Kopf nickt zweimal; Zähler bleibt)
sh(E[19] + 0.06, (t, q) => { const tn = wz("nicke", 19); eisstand(t, "froh", "staunen", { drehIch: 0.7, ich: { kopfNeig: nicken(t, tn - 0.15, 2) }, frau: eisHoch(t + 10) }); halten(eisIch, eisfrau, true); geld(1000010, "gelb");
  ich.updateMatrixWorld(true); const k = Fg.kopfPos(ich); kamera.fahrt(q, DP(56.0, 3.9, 9.2), DP(55.8, 3.9, 8.8), V(k.x, k.y - 0.2, k.z), V(k.x, k.y - 0.2, k.z), 44); tagLicht(); wisch(t, 19); });
// 20 Null Euro weg – und ein Eis in meiner Hand
sh(E[20] + 0.06, (t, q) => { const tn = wz("null", 20); eisstand(t, "lachen", "froh", { drehIch: 1.1, ich: { armR: 1.3, armRz: 0.1, huepf: t > wz("hand", 20) ? 0.15 * Math.abs(Math.sin(t * 6)) : 0 } }); halten(eisIch, ich, true, -0.15);
  geld(1000010); if (t > tn) plus("−0" + EU, tn, "gelb");
  const k = Fg.kopfPos(ich), hz = Fg.handPos(ich, true), m = k.clone().lerp(hz, 0.45); kamera.fahrt(q, DP(55.8, 3.7, 11.2), DP(55.6, 3.6, 10.6), m, m, 50); tagLicht(); wisch(t, 20); });
// 21 Eine Stunde später nickt die ganze Stadt: Menge hüpft, Familie vorn mit Eis, alle nicken
const K21 = DP(37.3, 5.0, 23.4), FAM = [[papa, DP(34.6, 0.28, 12.4)], [mama, DP(36.6, 0.28, 13.6)], [opa, DP(40.0, 0.28, 12.6)], [ich, DP(38.3, 0.28, 14.6)]];
sh(E[21] + 0.1, (t, q) => { tag(); Wt.U.uAbend.value = 0.5; menge(t, { huepf: (i) => 0.12 * Math.max(0, Math.sin(t * 5 + i)), ohne: (x, z) => z > DP(0, 0, 11).z }); Rq.konfettiSetzen(t, true);
  FAM.forEach(([f, p], i) => { stellen(f, p, zu(p, K21), { ges: "lachen", armR: 1.3, armRz: 0.1, kopfNeig: nicken(t, Z[21] + 0.3 + i * 0.15, 3, 0.5, 0.28) }); halten(i === 3 ? eisIch : eisHand[i], f, true, -0.15); });
  kamera.fahrt(q, K21, DP(37.3, 5.8, 22.8), DP(37.3, 3.5, 10), DP(37.3, 3.7, 7), 60); tagLicht(); wisch(t, 21); });
// 22 Am nächsten Morgen: Eilmeldung „Neue Regel“
sh(E[22] + 0.06, (t, q) => { const R = Al.STUBE; stube(t, R, "#fff0d8"); opaSitzt(t, "staunen"); TV([B.T({ de: "NEUE REGEL", en: "NEW RULE" }), B.T({ de: "AB HEUTE", en: "STARTING TODAY" })]);
  kamera.fahrt(q, loc(R, -6.3, 5.2, -0.6), loc(R, -5.9, 5.0, -0.4), loc(R, 6.8, 3.2, 1), loc(R, 6.8, 3.2, 1), 40); licht(0.8, "#fff0d8", 0.4, "#f0d0ff"); wisch(t, 22); });
// 23 Jedes Nicken kostet hundert Euro: Küche, ich nicke aus Gewohnheit → −100 €
sh(E[23] + 0.06, (t, q) => { const tn = wz("nicken", 23), weg = t > tn + 0.3; kueche(t, weg ? "kneifen" : "froh", "staunen"); ich.userData && Fg.pose(ich, { sitz: 1, ges: weg ? "kneifen" : "froh", armL: 0.9, armR: 0.9, kopfNeig: nicken(t, tn - 0.1, 1, 0.45) });
  geld(weg ? 1000010 - 100 : 1000010, weg ? "rot" : "gruen"); if (weg) plus(M100, tn + 0.3, "rot");
  const R = Al.KUECHE; kamera.fahrt(q, loc(R, 0.2, 4.4, 2.8), loc(R, -0.2, 4.3, 2.4), loc(R, -2.6, 3.0, 0.5), loc(R, -2.6, 3.0, 0.5), 46); licht(0.6, "#ffe8d0", 0.4, "#f0d0ff"); wisch(t, 23); });
// 24 Und Opa nickt beim Fernsehen jeden Abend ein: Abendlicht, Kopf sinkt immer wieder, jedes Mal −100 €
sh(DAUER + 1, (t, q) => { const R = Al.STUBE; stube(t, R, "#ffc890"); tvBild.visible = false; Al.handyBlick(DP(20, 9, 40), DP(40, 6, 0), 84); Al.fernseherAn();
  const t0 = wz("nickt", 24) - 0.1, per = 0.9; const u = Math.max(0, t - t0), n = t > t0 ? Math.floor(u / per) + 1 : 0, ph = (u % per) / per;
  const neig = t > t0 ? 0.42 * Math.sin(Math.PI * Math.min(1, ph * 1.4)) : 0;
  opaSitzt(t, t > t0 ? "schlaf" : "muede", { kopfNeig: neig }); geld(OPA_GELD * 3 - 100 * n, n ? "rot" : "gruen"); if (n) plus(M100, t0 + (n - 1) * per, "rot");
  if (t > t0 + 0.5) { opa.updateMatrixWorld(true); const k = Fg.kopfPos(opa); Al.kopfzahl(k.clone().add(V(0, 1.0, 0.9)), "Zzz", { farbe: "#ffffff", groesse: 0.6 }); }
  kamera.fahrt(q, loc(R, 1.4, 4.8, 4.6), loc(R, 0.8, 4.6, 4.1), loc(R, -4.9, 3.3, 0.5), loc(R, -4.9, 3.2, 0.5), 50); licht(0.55, "#ffc890", 0.5, "#a0b0ff"); Z_.vignette = 0.5; wisch(t, 24); });

B.start({ grund: (t) => { pultSchild.visible = false; BS.visible = true; ES.visible = true; eisIch.visible = false; eisHand.forEach(e => e.visible = false); brot.visible = false; tvBild.visible = false; Al.KUECHE.schale.visible = true; } });
