// Folge 10 „Rückwärts“ – eigenständige Folge (#45, #47, #48): In meiner Stadt ist alles gratis – aber nur, wenn du rückwärts läufst.
// Gegenregel: jeder Schritt nach vorne kostet 1.000 €. Ich kann nicht rückwärts laufen. Offene Frage: Wie rettet genau das 10.000 Menschen?
// Eskalation: ich (−5.000 € beim Bäcker) → Papa (rückwärts ins Autohaus, Sportwagen gratis) / Mama (drei Einkaufswagen gratis) → ganze Stadt
// (alle rückwärts, sogar Busse, Rückwärts-Marathon mit 10.000 Läufern) → Welt (Flugzeuge fliegen rückwärts). Wendung: rückwärts sieht keiner,
// wo er hinläuft – ein Bus kommt rückwärts auf die Läufer zu, nur ich sehe ihn. 100 Schritte = 100.000 €, ich renne trotzdem, alle springen zur
// Seite, der Bus hält. Twist: 10.000 Leute drehen sich um und machen einen Schritt auf mich zu → 10 Millionen €. Opa: „Wer nach vorne schaut …“
// Neue Elemente (Bibliothek): O.einkaufswagen (Drahtkorb, Waren), O.spruchband (Start-Banner über der Straße), Läden „SUPERMARKT“/„AUTOHAUS“/
// „BÄCKEREI“ (O.laden/O.gluehbirnenladen) an der Platz-Rückseite, Läufer-Feld aus 30 Figuren (rückwärts laufen = Blick +z, Bewegung −z,
// Beinphase rückwärts), Bus fährt rückwärts, Flugzeuge fliegen mit dem Heck voran.
// Realistisch (#46/#49): Läufer nur auf der Fahrbahn (zwischen den Bordsteinen), weichen auf die Fahrbahnränder aus (nicht in Bäume), Bus hält
// mit Abstand, Einkaufswagen stehen frei hintereinander (Griff an der Spitze des vorderen), Menge nur auf freiem Platz-Pflaster.
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
// Englische Fassung: deutsche Stichwörter → englische Wörter derselben Zeile
const EN = { rückwärts: "backwards", gratis: "free", tausend: "thousand", zehntausend: "thousand", autohaus: "dealer", null: "zero", einkaufswagen: "carts",
  bäcker: "bakery", minus: "minus", viermal: "four", fünftausend: "five", busse: "buses", flugzeuge: "planes", bus: "bus", vorne: "forward", schritte: "steps",
  hunderttausend: "thousand", schreie: "scream", seite: "aside", hält: "stops", pleite: "broke", um: "around", schritt: "step", millionen: "million", stadt: "town",
  welt: "world", hinläuft: "going", sehe: "see", sportwagen: "car", liebe: "love", trotzdem: "anyway" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const pop = (t, t0, d = 0.28) => { const u = kl((t - t0) / d); return u <= 0 ? 0.0001 : (u >= 1 ? 1 : B.ease(u) * (1 + 0.12 * Math.sin(u * Math.PI))); };
const betrag = (n) => { const s = Math.abs(Math.round(n)).toLocaleString(EN_ ? "en-US" : "de-DE"); return (n < 0 ? "−" : "") + (EN_ ? "$" + s : s + " €"); };
const geld = (wert, farbe) => { Z_.zaehler = { wert: betrag(wert), einheit: "", farbe: farbe ?? (wert < 0 ? "rot" : "gruen") }; };
const plus = (text, t0, farbe = "gruen") => { Z_.plus = { text, t0, farbe }; };
// Englisch ohne Stolper-Zeile 8 (YouTube-Kürzung): Stand vor dem Rennen −1.000 statt −5.000
const VOR = () => (E[8] - Z[8] > 0.1 ? 5000 : 1000);
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en }), einheit: "", farbe }; };
const GRUEN = "#4ef07a", ROT = "#ff4a4a", GOLD = "#ffd23a";

const S = { struktur: true };
const ich = Fg.figur({ haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", haare: "#5a3418", frisur: "strubbel", kapuze: true, skala: 0.78, schuhe: "#e8e8e8", ...S });
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S });
// Passanten im Hook
const PASS = [["#2ab0a0", "#2a2a30", "kurz", "#1a1010"], ["#c85ae8", "#3a3a5a", "dutt", "#c8864a"], ["#e8603a", "#2a3a5a", "zopf", "#3a2414"]]
  .map(([hemd, hose, frisur, haare], i) => Fg.figur({ haut: ["#e8b890", "#c88a5a", "#f2cfa8"][i], hemd, hose, haare, frisur, skala: 0.95, ...S }));
// Läufer-Feld: 3 Spalten × 10 Reihen, Startnummern-Farben gemischt
const LF = ["#e84a4a", "#3a8ae8", "#f2c21a", "#4ab84a", "#c85ae8", "#e8803a", "#2ab0a0", "#f4f4f4", "#e85a9a", "#5a6ae8"];
const HAUT = ["#f0c8a0", "#e8b890", "#c88a5a", "#d89a6a", "#f2cfa8", "#8a5a3a"];
const FRIS = ["kurz", "zopf", "strubbel", "dutt", "glatze", "kurz"];
const LAEUFER = Array.from({ length: 30 }, (_, i) => Fg.figur({ haut: HAUT[(i * 5) % 6], hemd: LF[(i * 7) % 10], hose: ["#2a2a30", "#2a3a5a", "#3a3a5a"][i % 3],
  haare: ["#3a2414", "#1a1010", "#c8864a", "#7a3a1a", "#e4e4e4"][(i * 3) % 5], frisur: FRIS[(i * 11) % 6], skala: 0.8, ...S }));
const ALLE_F = [ich, mama, papa, opa, ...PASS, ...LAEUFER];

const DP = Al.BUNTDORF.pos;
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;
const kopfZiel = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
// rückwärts gehen: Blick ry, Bewegung entgegengesetzt, Beine laufen rückwärts (Phase nimmt ab)
const rueck = (f, von, nach, u, t, o = {}) => { const p = von.clone().lerp(nach, kl(u)); stellen(f, p, zu(nach, von), { lauf: o.lauf ?? 0.8, phase: -t * (o.tempo ?? 5), ges: o.ges ?? "froh", armL: o.armL ?? 0, armR: o.armR ?? 0, armLz: o.armLz ?? 0, armRz: o.armRz ?? 0, renn: o.renn ?? 0 }); return p; };

// ---- Kulisse: Läden an der Platz-Rückseite (Hausfronten bei Buntdorf-z −24,2; Platz-Pflaster y 0,28) ----
// Die drei Häuser dort werden für diese Folge gegen Reihenhäuser mit eigenem Laden getauscht (sonst stünde ihre Markise durch eine vorgesetzte Fassade, #46)
Al.BUNTDORF.g.children.forEach(c => { if (Math.abs(c.position.z + 30.2) < 0.01 && [20, 32, 44].some(x => Math.abs(c.position.x - x) < 0.01)) c.visible = false; });
const laden = (x, de, en, wand, markise, tuer, stock) => { const h = O.reihenhaus({ wand, stock, breite: 12, laden: B.T({ de, en }), markise, tuer, saat: 70 + x }); h.position.copy(DP(x, 0.05, -30.2)); Wt.scene.add(h); return h; };
laden(20, "BÄCKEREI", "BAKERY", "#f4b8c4", ["#ffffff", "#e84a6a"], "#c83a3a", 3);
laden(32, "SUPERMARKT", "SUPERMARKET", "#b8e4a8", ["#ffffff", "#4ab84a"], "#2a7a4a", 4);
laden(44, "AUTOHAUS", "CAR DEALER", "#a8cff0", ["#ffffff", "#2a6ae8"], "#2a5ad8", 3);
const AUTO_TUER = DP(48.44, 0.28, -23.4);
// Bank vor dem Autohaus (Buntdorf 46 | −14) stünde zwischen Kamera und Papa → für diese Folge weg
Al.BUNTDORF.g.children.forEach(c => { if (Math.abs(c.position.x - 46) < 0.01 && Math.abs(c.position.z + 14) < 0.01) c.visible = false; });
// Papas neuer Sportwagen vor dem Autohaus (quer, Front nach −x), Preisschild „0 €“
const CAR = O.sportwagen({ farbe: "#e82a2a", groesse: 1.7 }); CAR.position.copy(DP(40.5, 0.28, -19.0)); CAR.rotation.y = -Math.PI / 2; Wt.scene.add(CAR);
const preis = Al.leinwand(2.4, 1.2, { px: 512 }); Wt.scene.add(preis);
// Einkaufswagen: 3 für Mama (hintereinander, Spitze Richtung Laden), 1 für eine Passantin
const WAGEN = [0, 1, 2, 3].map(i => { const w = O.einkaufswagen({ griff: ["#e83a3a", "#2a8ae8", "#f2c21a", "#4ab84a"][i], saat: 7 + i * 13 }); w.scale.setScalar(0.92); Wt.scene.add(w); return w; });
// Mama zieht die Wagen: sie schaut zum Laden (−z) und geht rückwärts (+z); die Wagen hängen vor ihr, Griff an der Spitze des vorderen
const mamaZug = (t, zm, o = {}) => { const x = 36.2, mp = DP(x, 0.28, zm); stellen(mama, mp, Math.PI, { lauf: o.lauf ?? 0.7, phase: -t * 4, ges: o.ges ?? "lachen", armL: 1.1, armR: 1.1, armLz: 0.15, armRz: -0.15 });
  WAGEN.slice(0, 3).forEach((w, k) => { w.visible = true; w.position.copy(DP(x, 0.28, zm - 2.25 - 3.3 * k)); w.rotation.set(0, Math.PI, 0); }); return mp; };
// Start-Banner über der Hauptstraße
const BANNER = O.spruchband({ text: B.T({ de: "RÜCKWÄRTS-MARATHON", en: "BACKWARDS MARATHON" }), breite: 13.4, hoehe: 7.6, farbe: "#e83a3a" }); BANNER.position.copy(DP(0, 0.05, 30)); Wt.scene.add(BANNER);
// Bus (fährt rückwärts: Front zeigt nach −z, Bewegung +z)
const BUS = O.bus({ farbe: "#f2c21a", text: B.T({ de: "LINIE 7", en: "LINE 7" }) }); Wt.scene.add(BUS);
const bus = (zb, ry = Math.PI) => { BUS.visible = true; BUS.position.copy(DP(0, 0.05, zb)); BUS.rotation.set(0, ry, 0); };
// Flugzeuge am Himmel (fliegen mit dem Heck voran)
const FLIEGER = [0, 1, 2].map(i => { const f = O.flugzeug({ farbe: "#f4f4f4", akzent: ["#2a6ae8", "#e83a3a", "#2ab0a0"][i] }); Wt.scene.add(f); return f; });

// Geparktes Auto bei Buntdorf (4,4 | 52) stünde im Läufer-Feld (Issue #46) → für diese Folge ausblenden
Al.BUNTDORF.g.children.forEach(c => { if (Math.abs(c.position.x - 4.4) < 0.1 && Math.abs(c.position.z - 52) < 0.1) c.visible = false; });
// ---- Läufer ----
// Spalten x −3,3 / 0 / 3,3, Reihen alle 3,6 m; Zg = z der hintersten Reihe (die Läufer laufen rückwärts Richtung −z)
const LP = (i) => { const c = i % 3, r = Math.floor(i / 3); return [(c - 1) * 3.3 + ((r * 7 + c * 3) % 5 - 2) * 0.12, r * 3.6 + ((i * 13) % 7) * 0.15]; };
// beiseite: 0 = in der Spalte, 1 = am Fahrbahnrand (Bus hat 4,4 m Platz in der Mitte)
const laeufer = (t, Zg, o = {}) => { const bs = o.beiseite ?? 0, um = o.um ?? 0;
  LAEUFER.forEach((f, i) => { const [x0, z0] = LP(i), c = i % 3, r = Math.floor(i / 3); if (o.nur && !o.nur(i)) { f.visible = false; return; }
    const xs = c === 0 ? -4.7 : c === 2 ? 4.7 : (r % 2 ? -4.7 : 4.7), zs = c === 1 ? 1.8 : 0;
    const x = x0 + (xs - x0) * B.ease(bs), z = Zg + z0 + zs * B.ease(bs) - (o.schritt ?? 0);
    const ry = um ? Math.PI : 0, lauf = o.steh ? 0 : 0.85, sp = bs > 0 && bs < 1 ? Math.sin(bs * Math.PI) : 0;
    stellen(f, DP(x, 0.05 + 0.5 * sp, z), ry, { lauf, renn: o.renn ?? 0, phase: -t * 6 - i * 0.7, ges: o.ges ? o.ges(i) : (i % 4 ? "lachen" : "froh"),
      armL: o.arme ? o.arme(i) : 0.2, armR: o.arme ? o.arme(i) : 0.2, huepf: o.steh ? (o.huepf ? o.huepf(i) : 0) : 0 });
    if (o.zahl) Al.kopfzahl(f, o.zahl(i), { farbe: o.zahlFarbe ?? GRUEN, groesse: 0.55 }); }); };
// Zuschauer: Menge auf dem Platz (nur freies Pflaster, nicht im Brunnen, unter Bäumen oder auf Bänken)
const PL = (x, z) => { const p = DP(x, 0, z); return [p.x, p.z]; };
const [BRx, BRz] = PL(38, 0), BAEUME = [[20, -18], [56, -18], [20, 18], [56, 18]].map(([x, z]) => PL(x, z)), BAENKE = [[30, -14], [46, -14], [30, 14], [46, 14]].map(([x, z]) => PL(x, z));
const [P0x, P0z] = PL(14, -24), [P1x, P1z] = PL(62, 24);
const frei = (x, z) => !(Math.hypot(x - BRx, z - BRz) < 9.2 || BAEUME.some(([a, b]) => Math.hypot(x - a, z - b) < 2.8) || BAENKE.some(([a, b]) => Math.abs(x - a) < 2.6 && Math.abs(z - b) < 1.6)
  || x < P0x + 1.2 || x > P1x - 1.2 || z < P0z + 1.2 || z > P1z - 1.2);
const MC = DP(30, 0, 2);
const zuschauer = (o = {}) => { Z_.menge = { dx: MC.x, dz: MC.z, huepf: o.huepf ?? (() => 0), armeHoch: o.armeHoch ?? (() => 0), ohne: (x, z) => !frei(x, z) || (o.ohne ? o.ohne(x, z) : false) }; };

// ---- Einstellungen ----
// 0 Hook: Platz am Morgen – Leute kommen rückwärts aus den Läden (Einkaufswagen, Tüten), „0 €“ grün über ihnen; ich vorn, staune
const ICH_0 = DP(30.5, 0.28, -5.0);
const passanten = (t, u) => {
  rueck(PASS[0], DP(25.4, 0.28, -18.4), DP(25.4, 0.28, -13.0), u, t, { ges: "lachen", armL: 1.1, armR: 1.1, armLz: 0.15, armRz: -0.15 });
  const w = WAGEN[3]; w.visible = true; w.position.copy(PASS[0].position.clone().add(V(0, 0, -2.3))); w.rotation.set(0, Math.PI, 0);
  rueck(PASS[1], DP(35.4, 0.28, -21.6), DP(36.0, 0.28, -16.5), u, t, { ges: "froh", armR: 0.9 });
  rueck(PASS[2], DP(47.4, 0.28, -21.6), DP(50.5, 0.28, -12.0), u, t, { ges: "lachen", armL: 0.5 });
  PASS.forEach(f => Al.kopfzahl(f, betrag(0), { farbe: GRUEN, groesse: 0.7 })); };
sh(E[0] + 0.1, (t, q) => { tag(); const tr = wz("rückwärts", 0); passanten(t, (t - Z[0]) / (E[0] - Z[0]) * 0.8);
  stellen(ich, ICH_0, zu(ICH_0, DP(31, 0, 6)), { ges: t > tr ? "staunen" : "froh", armL: 0.3, armR: 0.3 });
  if (t > tr - 0.2) karte("GRATIS", "FREE", "gruen");
  kamera.fahrt(q, DP(31.5, 4.4, 4.5), DP(31.3, 4.3, 3.4), DP(31, 3.4, -14), DP(31, 3.4, -14.5), 60); tagLicht(); });
// 1 Gegenregel: ein Schritt nach vorne = 1.000 € (Karte); ich versuche rückwärts und wackle (kneifen)
sh(E[1] + 0.06, (t, q) => { tag(); const tt = wz("tausend", 1), tr = wz("rückwärts", 1);
  const vor = kl((t - (tt - 0.6)) / 0.5), wackel = t > tr - 0.2 ? Math.sin((t - tr) * 9) * 0.22 * kl((t - tr + 0.2) / 0.3) : 0;
  const p = ICH_0.clone().add(V(0, 0, -0.9 * vor)); stellen(ich, p, Math.PI, { lauf: vor > 0 && vor < 1 ? 0.8 : 0, phase: t * 6, ges: t > tr - 0.2 ? "kneifen" : "ernst", armL: t > tr ? 1.6 : 0.2, armR: t > tr ? 1.6 : 0.2, armLz: 0.4, armRz: -0.4, neig: wackel });
  if (t > tt - 0.4) karte("1 SCHRITT VOR = 1.000 €", "1 STEP FORWARD = $1,000", "rot");
  const k = kopfZiel(ich, -0.6); kamera.fahrt(q, V(k.x + 2.2, k.y + 0.6, k.z - 5.6), V(k.x + 1.8, k.y + 0.5, k.z - 5.0), k, k, 50); tagLicht(); wisch(t, 1); });
// 2 Offene Frage: Hauptstraße von oben voller Läufer (Vorschau), goldenes „?“ über mir am Straßenrand
sh(E[2] + 0.06, (t, q) => { tag(); laeufer(t, 10 - (t - Z[2]) * 1.5); zuschauer({ armeHoch: (i) => (i % 3 ? 1 : 0) });
  const p = DP(9.0, 0.3, 21); stellen(ich, p, Math.PI + 0.5, { ges: "ernst", armL: 0.2, armR: 0.2 }); Al.kopfzahl(ich, "?", { farbe: GOLD, groesse: 1.0 });
  if (t > wz("zehntausend", 2) - 0.3) karte("10.000", "10,000", "gelb");
  kamera.fahrt(q, DP(22, 26, 52), DP(20, 24, 48), DP(2, 0, 16), DP(2, 0, 14), 56); tagLicht(); wisch(t, 2); });
// 3 Papa läuft rückwärts ins Autohaus – und kommt mit dem Sportwagen „0 €“ wieder (Schnitt auf „null“)
const PAPA_A = DP(49.5, 0.28, -11.0);
const t3n = () => wz("null", 3) - 0.35;
sh(t3n(), (t, q) => { tag(); const u = (t - Z[3]) / (t3n() - Z[3]); CAR.visible = false;
  rueck(papa, PAPA_A, AUTO_TUER.clone().add(V(0, 0, 1.2)), u * 1.05, t, { ges: "lachen", armL: 0.3, armR: 0.3, tempo: 4.5 });
  kamera.fahrt(q, DP(53.0, 4.4, -4.0), DP(52.6, 4.3, -5.0), DP(48.0, 3.4, -18), DP(48.2, 3.4, -19), 56); tagLicht(); wisch(t, 3); });
const preisSchild = (text, farbe = "#2a9a4a") => { preis.visible = true; preis.position.copy(DP(40.5, 2.45, -17.05)); preis.rotation.set(0, 0, 0); Al.schreibe(preis, [text], { bg: farbe, fg: "#ffffff", font: "900 150px 'Inter Display', Inter, sans-serif" }); };
sh(E[3] + 0.06, (t, q) => { tag(); CAR.visible = true; const tn = t3n() + 0.35; preisSchild(betrag(0));
  stellen(papa, DP(48.6, 0.28, -16.6), -0.5, { ges: "lachen", armL: 0.3, armR: t > tn ? 2.6 : 1.0 }); geld(0, "gruen"); if (t > tn) plus(betrag(0), tn);
  kamera.fahrt(q, DP(43.6, 4.2, -2.5), DP(43.6, 4.2, -3.5), DP(43.0, 2.6, -18), DP(43.0, 2.6, -18), 64); tagLicht(); wisch(t, 3, t3n() - Z[3] + 0.06); });
// 4 Papa: „Gratis! Ich kann ihn halt nur rückwärts fahren!“ (am Wagen, zeigt nach hinten)
sh(E[4] + 0.06, (t, q) => { tag(); CAR.visible = true; preisSchild(betrag(0));
  const p = DP(48.6, 0.28, -16.6); stellen(papa, p, -0.5, { ges: Fg.mund(t) === "reden" ? "reden" : "lachen", armL: t > wz("rückwärts", 4) - 0.3 ? 1.6 : 0.3, armLz: 0.6, armR: 0.9 });
  const k = kopfZiel(papa, -0.7); kamera.fahrt(q, V(k.x - 2.4, k.y + 0.4, k.z + 6.8), V(k.x - 2.1, k.y + 0.4, k.z + 6.0), V(k.x - 0.9, k.y - 0.3, k.z), V(k.x - 0.9, k.y - 0.3, k.z), 50); tagLicht(); wisch(t, 4); });
// 5 Mama zieht rückwärts drei volle Einkaufswagen aus dem Supermarkt
sh(E[5] + 0.06, (t, q) => { tag(); const u = (t - Z[5]) / (E[5] - Z[5]); mamaZug(t, -12.4 + 3.6 * u);
  if (t > wz("einkaufswagen", 5) - 0.3) karte("3 × 🛒 = 0 €", "3 × 🛒 = $0", "gruen");
  kamera.fahrt(q, DP(44.0, 4.6, -17.0), DP(43.6, 4.5, -16.0), DP(36.0, 2.8, -12.0), DP(36.0, 2.8, -10.5), 58); tagLicht(); wisch(t, 5); });
// 6 Mama: „Null Euro! Ich liebe diese Stadt!“ (Nahaufnahme, „0 €“ grün)
sh(E[6] + 0.06, (t, q) => { tag(); mamaZug(t, -8.8, { lauf: 0, ges: Fg.mund(t) === "reden" ? "reden" : "lachen" }); Al.kopfzahl(mama, betrag(0), { farbe: GRUEN, groesse: 0.7 });
  const k = kopfZiel(mama, -0.6); kamera.fahrt(q, V(k.x + 2.2, k.y + 0.4, k.z - 5.4), V(k.x + 1.9, k.y + 0.3, k.z - 4.8), k, k, 48); tagLicht(); wisch(t, 6); });
// 7 Und ich? Ein Schritt zum Bäcker – minus 1.000 €
const ICH_B = DP(24.6, 0.28, -10.5);
sh(E[7] + 0.06, (t, q) => { tag(); const tb = wz("bäcker", 7), tm = wz("minus", 7); const s = kl((t - (tb - 0.4)) / 0.5);
  stellen(ich, ICH_B.clone().add(V(0, 0, -1.0 * s)), Math.PI, { lauf: s > 0 && s < 1 ? 0.8 : 0, phase: t * 6, ges: t > tm ? "staunen" : "froh", armL: 0.2, armR: 0.2 });
  geld(t > tm - 0.1 ? -1000 : 0); if (t > tm - 0.1) plus("−" + betrag(1000), tm - 0.1, "rot");
  kamera.fahrt(q, DP(28.5, 4.0, -3.0), DP(28.0, 3.9, -3.6), DP(23.2, 3.2, -15), DP(23.2, 3.2, -15.5), 56); tagLicht(); wisch(t, 7); });
// 8 Ich stolpere noch viermal – Zähler −2.000 … −5.000
sh(E[8] + 0.06, (t, q) => { tag(); const t0 = Z[8] + 0.2, t1 = wz("fünftausend", 8); const n = Math.min(4, Math.floor(kl((t - t0) / (t1 - t0)) * 4 + (t > t1 ? 1 : 0)));
  const ph = ((t - t0) / ((t1 - t0) / 4)) % 1, st = t > t0 && n < 4 ? Math.sin(ph * Math.PI) : 0;
  stellen(ich, ICH_B.clone().add(V(0, 0, -1.0 - 0.45 * Math.min(4, (t - t0) / ((t1 - t0) / 4)) * (t > t0 ? 1 : 0))), Math.PI, { lauf: n < 4 ? 0.6 : 0, phase: t * 6, ges: "kneifen", neig: 0.35 * st, armL: 1.2 * st, armR: 1.2 * st, armLz: 0.5, armRz: -0.5 });
  geld(-1000 - 1000 * n); if (n > 0) plus("−" + betrag(1000), t0 + (t1 - t0) * (n - 1) / 4 + (n === 4 ? (t1 - t0) / 4 : 0) - 0.05, "rot");
  const k = kopfZiel(ich, -0.6); kamera.fahrt(q, V(k.x + 2.6, k.y + 0.3, k.z - 4.8), V(k.x + 2.3, k.y + 0.3, k.z - 4.4), k, V(k.x, k.y, k.z - 0.6), 50); tagLicht(); wisch(t, 8); });
// 9 Bald läuft die ganze Stadt rückwärts – sogar die Busse (Hauptstraße, Bus fährt mit dem Heck voran an der Kamera vorbei)
sh(E[9] + 0.06, (t, q) => { tag(); const u = (t - Z[9]) / (E[9] - Z[9]); const tb = wz("busse", 9);
  laeufer(t, -40 - 6 * u, { nur: (i) => i % 3 !== 1 && i < 12, beiseite: 1 });
  bus(-62 + 26 * kl((t - (tb - 1.0)) / 2.0));
  kamera.fahrt(q, DP(-4.6, 3.0, -12), DP(-4.4, 3.0, -13), DP(1.5, 2.8, -36), DP(1.5, 2.8, -38), 60); tagLicht(); wisch(t, 9); });
// 10 Rückwärts-Marathon: Start-Banner, 30 Läufer rückwärts, Zuschauer auf dem Platz, Zähler 10.000
sh(E[10] + 0.06, (t, q) => { tag(); const u = (t - Z[10]) / (E[10] - Z[10]); BANNER.visible = true; laeufer(t, 24 - 5 * u);
  zuschauer({ armeHoch: (i) => (i % 2 ? 1 : 0), huepf: (i) => 0.06 * Math.max(0, Math.sin(t * 6 + i)) });
  if (t > wz("zehntausend", 10) - 0.4) karte("10.000 LÄUFER", "10,000", "gelb");
  kamera.fahrt(q, DP(-2.5, 11, 78), DP(-2.0, 10, 72), DP(1, 2.0, 34), DP(1, 2.0, 32), 50); tagLicht(); wisch(t, 10); });
// 11 Auf der ganzen Welt fliegen Flugzeuge rückwärts (drei Flieger mit dem Heck voran über der Stadt)
sh(E[11] + 0.06, (t, q) => { tag(); const u = (t - Z[11]) / (E[11] - Z[11]);
  FLIEGER.forEach((f, i) => { f.visible = true; const p0 = DP(-34 + i * 32, 40 + i * 9, -80 - i * 22); f.position.copy(p0.add(V(0, 0, 0))); f.rotation.set(0.05, Math.PI / 2 + 0.25 * (i - 1), 0);
    const r = V(0, 0, -1).applyEuler(f.rotation); f.position.addScaledVector(r, (u - 0.5) * 40); });
  if (t > wz("welt", 11) - 0.3) karte("WELTWEIT ✈", "WORLDWIDE ✈", "gelb");
  kamera.fahrt(q, DP(10, 2.4, 20), DP(10, 2.6, 18), DP(0, 42, -80), DP(0, 46, -84), 62); tagLicht(); wisch(t, 11); });
// 12 Doch rückwärts sieht keiner, wo er hinläuft (Kamera fährt vor den Läufern her, fröhliche Gesichter)
sh(E[12] + 0.06, (t, q) => { tag(); const u = (t - Z[12]) / (E[12] - Z[12]); const Zg = 18 - 4 * u; laeufer(t, Zg); zuschauer();
  kamera.fahrt(q, DP(1.6, 4.4, Zg + 44), DP(1.2, 4.3, Zg + 43), DP(0, 3.4, Zg + 26), DP(0, 3.4, Zg + 25), 50); tagLicht(); Z_.vignette = 0.45; wisch(t, 12); });
// 13 Hinter den Läufern kommt ein Bus – rückwärts, direkt auf sie zu
const zb13 = (t) => -78 + 24 * kl((t - Z[13]) / (E[13] - Z[13]));
sh(E[13] + 0.06, (t, q) => { tag(); const u = (t - Z[13]) / (E[13] - Z[13]); const Zg = 14 - 3 * u; laeufer(t, Zg); zuschauer(); bus(zb13(t));
  if (t > wz("bus", 13) - 0.3) karte("🚌 ⚠", "🚌 ⚠", "rot");
  kamera.fahrt(q, DP(-1.0, 7.5, Zg + 50), DP(-0.8, 7.0, Zg + 48), DP(0, 3.0, -20), DP(0, 3.0, -24), 46); tagLicht(); wisch(t, 13); });
// 14 Nur ich sehe ihn – ich stehe am Platz-Rand und schaue nach vorne (Über-die-Schulter, Bus hinter den Läufern)
const ICH_R = DP(9.6, 0.3, 21);
sh(E[14] + 0.06, (t, q) => { tag(); const u = (t - Z[14]) / (E[14] - Z[14]); const Zg = 11 - 1.5 * u; laeufer(t, Zg); bus(-54 + 8 * u); zuschauer();
  stellen(ich, ICH_R, Math.PI + 0.12, { ges: "angst", armL: 0.4, armR: 0.4 }); if (t > wz("sehe", 14) - 0.2) Al.kopfzahl(ich, "!", { farbe: ROT, groesse: 1.0 });
  kamera.fahrt(q, DP(11.6, 5.0, 27.5), DP(11.4, 4.9, 26.8), DP(2, 2.6, -24), DP(2, 2.6, -26), 52); tagLicht(); wisch(t, 14); });
// 15 Um sie zu warnen: 100 Schritte = 100.000 € (Nahaufnahme, schwitzen, Karte)
sh(E[15] + 0.06, (t, q) => { tag(); laeufer(t, 9.5 - 1.0 * (t - Z[15]) / (E[15] - Z[15])); zuschauer();
  stellen(ich, ICH_R, Math.PI + 0.12, { ges: "schwitzen", armL: 0.3, armR: 0.3 }); geld(-VOR());
  if (t > wz("schritte", 15) - 0.3) karte(t > wz("hunderttausend", 15) - 0.3 ? "100 SCHRITTE = −100.000 €" : "100 SCHRITTE", t > wz("hunderttausend", 15) - 0.3 ? "−$100,000" : "100 STEPS", "rot");
  const k = kopfZiel(ich, -0.5); kamera.fahrt(q, V(k.x - 1.6, k.y + 0.3, k.z - 5.2), V(k.x - 1.4, k.y + 0.3, k.z - 4.6), k, k, 48); tagLicht(); wisch(t, 15); });
// 16 Ich renne trotzdem: vom Platz-Rand nach vorne, an den Läufern vorbei (Zähler stürzt)
const ICH_V = DP(0, 0.05, -1.6);
const lauf16 = (u) => { const a = ICH_R, m = DP(8.8, 0.3, 1.0), b = ICH_V; return u < 0.75 ? a.clone().lerp(m, u / 0.75) : m.clone().lerp(b, (u - 0.75) / 0.25); };
sh(E[16] + 0.06, (t, q) => { tag(); const u = kl((t - Z[16]) / (E[16] - Z[16] + 0.4)); laeufer(t, 8.5 - 0.5 * u); zuschauer(); bus(-50 + 4 * u);
  const p = lauf16(u); stellen(ich, p, zu(p, lauf16(Math.min(1, u + 0.05)).add(V(0, 0, -0.01))), { renn: 1, phase: t * 9, ges: "angst" });
  geld(B.zaehlen(t, Z[16], E[16], -VOR(), -VOR() - 100000)); if (t > Z[16] + 0.2) plus("−" + betrag(100000), Z[16] + 0.2, "rot");
  kamera.fahrt(q, DP(14.0, 4.6, 10), DP(13.0, 4.4, 2), V(p.x, 2.6, p.z), V(p.x, 2.6, p.z), 56); tagLicht(); wisch(t, 16); });
// 17 Ich schreie, alle springen zur Seite, der Bus hält einen Meter vor mir
const ZB_STOP = -12.6;   // Bus-Mitte; Heck (lokal −8 → Welt +8) bei z −4,6, ich stehe bei −1,6
sh(E[17] + 0.06, (t, q) => { tag(); const ts = wz("seite", 17) - 0.4, th = wz("hält", 17) - 0.2; laeufer(t, 8, { beiseite: kl((t - ts) / 0.6), steh: t > ts + 0.6 }); zuschauer();
  bus(ZB_STOP - Math.max(0, th - t) * 7);
  stellen(ich, ICH_V, Math.PI, { ges: t < th ? "schreien" : "angst", armL: t < th ? 2.6 : 1.5, armR: t < th ? 2.6 : 1.5, armLz: 0.3, armRz: -0.3 });
  kamera.fahrt(q, DP(-4.4, 5.6, -13.5), DP(-4.4, 5.6, -14.5), DP(0, 2.4, 3), DP(0, 2.4, 4), 60); tagLicht(); wisch(t, 17); });
// 18 Minus 100.000 € – ich bin pleite (Nahaufnahme vor dem Bus-Heck, Zähler rot)
sh(E[18] + 0.06, (t, q) => { tag(); laeufer(t, 8, { beiseite: 1, steh: true, ges: () => "staunen" }); bus(ZB_STOP); zuschauer();
  stellen(ich, ICH_V, 0, { ges: t > wz("pleite", 18) - 0.3 ? "weinen" : "traurig", armL: 0.2, armR: 0.2 }); geld(-VOR() - 100000);
  const k = kopfZiel(ich, -0.6); kamera.fahrt(q, V(k.x + 1.2, k.y + 0.4, k.z + 5.6), V(k.x + 1.0, k.y + 0.4, k.z + 5.0), k, k, 50); tagLicht(); wisch(t, 18); });
// 19 Zehntausend Leute drehen sich um und machen einen Schritt auf mich zu („+1.000 €“ über jedem)
sh(E[19] + 0.06, (t, q) => { tag(); const tu = wz("um", 19), ts = wz("schritt", 19) - 0.2; const s = kl((t - ts) / 0.5);
  laeufer(t, 8, { beiseite: 1, steh: s <= 0 || s >= 1, um: t > tu - 0.2 ? 1 : 0, schritt: 1.2 * s, ges: () => "froh", zahl: t > ts + 0.3 ? () => "+" + betrag(1000) : null });
  bus(ZB_STOP); zuschauer({ armeHoch: () => (t > ts ? 1 : 0) });
  stellen(ich, ICH_V, 0, { ges: "staunen", armL: 0.3, armR: 0.3 }); geld(-VOR() - 100000);
  kamera.fahrt(q, DP(3.9, 4.6, -6.0), DP(3.9, 4.8, -6.8), DP(0, 2.8, 8), DP(0, 2.8, 9), 62); tagLicht(); wisch(t, 19); });
// 20 Zehn Millionen Euro – die Stadt schenkt alles mir (Geldregen, Konfetti, Zähler steigt)
sh(E[20] + 0.06, (t, q) => { tag(); const tm = wz("millionen", 20) - 0.4;
  laeufer(t, 8, { beiseite: 1, steh: true, um: 1, schritt: 1.2, ges: () => "lachen", arme: (i) => (i % 2 ? 2.6 : 2.2), huepf: (i) => 0.12 * Math.max(0, Math.sin(t * 7 + i)) });
  bus(ZB_STOP); zuschauer({ armeHoch: () => 1, huepf: (i) => 0.08 * Math.max(0, Math.sin(t * 6 + i)) });
  stellen(ich, ICH_V, 0, { ges: "lachen", armL: 2.6, armR: 2.6, huepf: 0.12 * Math.abs(Math.sin(t * 7)) });
  geld(t < Z[20] + 0.3 ? -VOR() - 100000 : B.zaehlen(t, Z[20] + 0.3, tm + 0.3, -VOR() - 100000, 10000000)); if (t > tm) plus("+" + betrag(10000000), tm);
  Al.geldSetzen(t, t > Z[20] + 0.2, { x: ICH_V.x, y: 12, z: ICH_V.z + 2, t0: Z[20] + 0.2, kraft: 4 });
  Rq.konfettiW.position.copy(ICH_V.clone().add(V(0, 0, 4))); Rq.konfettiSetzen(t, t > tm);
  kamera.fahrt(q, DP(-3.0, 5.4, 9.5), DP(-2.6, 6.0, 11.5), DP(0, 2.6, -1.8), DP(0, 2.8, -1.8), 60); tagLicht(); wisch(t, 20); });
// 21 Opa: „Siehst du? Wer nach vorne schaut, kommt weiter.“ (Opa neben mir, Hand auf meiner Schulter, Geld liegt noch in der Luft)
sh(DAUER + 1, (t, q) => { tag(); laeufer(t, 8, { beiseite: 1, steh: true, um: 1, schritt: 1.2, ges: () => "froh" }); bus(ZB_STOP);
  stellen(ich, ICH_V, 0.25, { ges: "lachen", armL: 0.3, armR: 0.3 }); geld(10000000);
  const po = ICH_V.clone().add(V(-2.6, 0, 0.4)); stellen(opa, po, 0.5, { ges: Fg.mund(t) === "reden" ? "reden" : "froh", armL: 0.3, armR: 0.3 });
  const k = kopfZiel(opa, -1.3); kamera.fahrt(q, V(k.x + 1.4, k.y + 0.8, k.z + 8.6), V(k.x + 1.3, k.y + 0.8, k.z + 7.8), V(k.x + 1.3, k.y - 0.3, k.z), V(k.x + 1.3, k.y - 0.3, k.z), 50); tagLicht(); wisch(t, 21); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [CAR, preis, BANNER, BUS, ...WAGEN, ...FLIEGER].forEach(o => o.visible = false);
  Wt.U.uGewitter.value = 0; Rq.konfettiW.position.set(0, 0, 0); Rq.konfettiW.scale.set(1, 1, 1); } });
