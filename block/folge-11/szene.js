// Folge 11 „Zocken“ – eigenständige Folge (#45, #47, #48; aktuell.md 05.12.): In meiner Stadt bekommst du 100 € für jede Stunde Zocken,
// aber jede verlorene Runde kostet 1.000 €. Satz 2 = Geständnis: ich habe noch nie eine Runde gewonnen. Offene Frage: Wer ist schuld?
// Eskalation: ich (−1.000, −10.000) → Papa (kündigt, zockt nachts Fortnite: +800 €) → Stadt (Schule wird Spielhalle, 5.000 Leute vor dem
// Riesenbildschirm) → Welt (keiner geht mehr arbeiten, alle Läden „BIN ZOCKEN“). Einsatz: −3 Millionen, Mama will das Haus verkaufen.
// Letzte Runde verloren. Wendung: mein Controller war nie eingesteckt – Opa hat den Stecker jeden Abend für sein Hörgerät gezogen.
// Die Stadt streicht alle Niederlagen, erste Runde mit Kabel: gewonnen. Schluss-Gag: Opa lädt jetzt bei Papa (Papas Bildschirm geht aus).
// Neue Elemente (Bibliothek): O.konsole, O.controller, O.kabel/kabelSetzen (Controller-Kabel, lose mit Stecker), O.lowboard, O.hoergeraet,
// LOGO.fortnite, LOGO.fortniteSpiel (Spielbild mit Banner/Countdown) auf Fernseher, Tafel und Riesenbildschirm.
// Realistisch (#46): Sofa für diese Folge zum Fernseher gedreht, Couchtisch daneben (nichts steht ineinander), Kabel liegt auf dem Boden,
// Menge auf dem Platz ohne Leute vor der Kamera, Läden mit Nasenschildern quer zur Fassade.
import * as B from "../folge.js";
import * as O from "../objekte.js";
import { LOGO } from "../logos.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
const EN = { zocken: "gaming", verlorene: "lose", tausend: "thousand", gewonnen: "won", schuld: "blame", fortnite: "fortnite", achthundert: "hundred",
  gekündigt: "quit", verloren: "lost", zehntausend: "thousand", niederlagen: "losses", stadt: "town", schule: "school", spielhalle: "arcade",
  fünftausend: "thousand", riesenbildschirm: "screen", welt: "world", arbeit: "work", jahr: "year", millionen: "million", haus: "house",
  drei: "three", zwei: "two", eins: "one", kabel: "cable", eingesteckt: "plugged", opa: "grandpa", hörgerät: "hearing", ladekabel: "charger",
  dreitausend: "thousand", weg: "gone", gewonnen17: "win", papa: "console", neeein: "nooo", finale: "final", stunde: "hour", jeden: "every", stecker: "plug" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const betrag = (n) => { const s = Math.abs(Math.round(n)).toLocaleString(EN_ ? "en-US" : "de-DE"); return (n < 0 ? "−" : "") + (EN_ ? "$" + s : s + " €"); };
const geld = (wert, farbe) => { Z_.zaehler = { wert: betrag(wert), einheit: "", farbe: farbe ?? (wert < 0 ? "rot" : "gruen") }; };
const plus = (text, t0, farbe = "gruen") => { Z_.plus = { text, t0, farbe }; };
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en }), einheit: "", farbe }; };
const GRUEN = "#4ef07a", ROT = "#ff4a4a", GOLD = "#ffd23a";

const S = { struktur: true };
const ich = Fg.figur({ haut: "#f0c8a0", hemd: "#2ab0a0", hose: "#2a3a5a", haare: "#5a3418", frisur: "strubbel", kapuze: true, skala: 0.78, schuhe: "#e8e8e8", ...S });
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S });
// Klasse: 6 Kinder + Lehrer
const KIND = [["#e84a4a", "kurz", "#1a1010"], ["#f2c21a", "zopf", "#c8864a"], ["#4ab84a", "strubbel", "#3a2414"], ["#c85ae8", "dutt", "#7a3a1a"], ["#3a8ae8", "kurz", "#e4c070"], ["#e8803a", "zopf", "#1a1010"]]
  .map(([hemd, frisur, haare], i) => Fg.figur({ haut: ["#f0c8a0", "#c88a5a", "#e8b890", "#8a5a3a", "#f2cfa8", "#d89a6a"][i], hemd, hose: "#2a3a5a", haare, frisur, skala: 0.78, ...S }));
const lehrer = Fg.figur({ haut: "#e8b890", hemd: "#f4f4f4", jacke: "#4a5a7a", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", brille: true, skala: 1.05, ...S });
// Platz: drei Zocker vorne
const ZOCKER = [["#e8603a", "kurz", "#1a1010"], ["#c85ae8", "dutt", "#c8864a"], ["#2ab0a0", "zopf", "#3a2414"]]
  .map(([hemd, frisur, haare], i) => Fg.figur({ haut: ["#e8b890", "#c88a5a", "#f2cfa8"][i], hemd, hose: "#2a2a30", haare, frisur, skala: 0.95, ...S }));
const ALLE_F = [ich, mama, papa, opa, ...KIND, lehrer, ...ZOCKER];

const R = Al.STUBE, KL = Al.KLASSE, DP = Al.BUNTDORF.pos;
const loc = (Rm, x, y, z) => V(Rm.g.position.x + x, y, Rm.g.position.z + z);
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const nacht = () => { Wt.U.uTag.value = 0; Wt.U.uWolken.value = 0; };
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const innen = (farbe = "#ffe8d0") => licht(0.7, farbe, 0.4, "#f0d0ff");
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;
const kopfZiel = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
const redet = (t, ges = "froh") => (Fg.mund(t) === "reden" ? "reden" : ges);

// ---- Wohnzimmer für diese Folge: Sofa zum Fernseher gedreht, Couchtisch daneben, Lowboard + Konsole unter dem Fernseher ----
R.sofa.position.set(R.g.position.x - 0.6, 0, R.g.position.z + 1.0); R.sofa.rotation.y = Math.PI / 2;
R.g.children.forEach(c => { if (c.isGroup && Math.abs(c.position.x) < 0.01 && Math.abs(c.position.z - 0.3) < 0.01) { c.position.set(2.8, 0, -3.2); c.rotation.y = Math.PI / 2; c.scale.setScalar(0.8); } });
const LOW = O.lowboard({ breite: 4.4 }); LOW.position.copy(loc(R, 6.15, 0.07, 1)); LOW.rotation.y = -Math.PI / 2; Wt.scene.add(LOW);
const KONS = O.konsole(); KONS.position.copy(loc(R, 6.1, 1.07, 0.1)); KONS.rotation.y = -Math.PI / 2; Wt.scene.add(KONS);
KONS.updateMatrixWorld(true); const PORT = KONS.localToWorld(KONS.userData.port.clone());
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.95, px: 1024 }); Wt.scene.add(tvBild);
R.tv.updateMatrixWorld(true); tvBild.position.copy(R.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R.tv.getWorldQuaternion(new B.THREE.Quaternion()));
const TV = (o = {}) => { tvBild.visible = true; tvBild.userData.zeichne((x, w, h) => (o.logo ? LOGO.fortnite(x, w, h) : LOGO.fortniteSpiel(x, w, h, o)), JSON.stringify(o)); };
const TV_AUS = () => { tvBild.visible = true; tvBild.userData.zeichne((x, w, h) => { x.fillStyle = "#050508"; x.fillRect(0, 0, w, h); }, "aus"); };
const VERL = () => B.T({ de: "VERLOREN", en: "DEFEAT" }), SIEG = () => "#1 VICTORY ROYALE";
const stube = (st = 6, farbe = null) => Al.raumlicht(R, st, farbe);
// Controller in beiden Händen (Mitte zwischen den Händen, Tasten nach oben, Buchse zum Fernseher)
const PAD = O.controller(); Wt.scene.add(PAD); const PAD2 = O.controller({ farbe: "#f2f2f4" }); Wt.scene.add(PAD2);
const HALTEN = { armL: 1.15, armR: 1.15, armLz: 0.32, armRz: -0.32 };
const controllerHalten = (pad, f) => { const a = Fg.handPos(f, true, -1.85, 0.25), b = Fg.handPos(f, false, -1.85, 0.25); pad.visible = true; pad.position.copy(a).add(b).multiplyScalar(0.5);
  pad.rotation.set(0.35, f.rotation.y, 0, "YXZ"); pad.scale.setScalar(f.scale.x * 1.9 / 0.9); pad.updateMatrixWorld(true); return pad.localToWorld(pad.userData.port.clone()); };
// Kabel: Controller → Boden → (lose neben dem Lowboard | Konsole); Opa-Kabel: Konsole → Boden → Ohr
const KABEL = O.kabel([V(0, 0, 0), V(0, 1, 0), V(0, 2, 0)], { stecker: true, dicke: 0.035 }); Wt.scene.add(KABEL);
const OPAKABEL = O.kabel([V(0, 0, 0), V(0, 1, 0), V(0, 2, 0)], { farbe: "#f2f2f2", dicke: 0.03 }); Wt.scene.add(OPAKABEL);
const LOSE = loc(R, 5.15, 0.11, 2.3);   // loses Kabelende mit Stecker auf dem Boden vor dem Lowboard
const bodenWeg = (von, bis) => [V(von.x + 0.5, 0.07, von.z + 0.9), V((von.x + bis.x) / 2, 0.07, R.g.position.z + 4.9), V(bis.x - 0.6, 0.07, bis.z + 0.9)];
const kabelLegen = (port, steckt = false) => { KABEL.visible = true; const ende = steckt ? PORT : LOSE;
  const pk = [port, V(port.x + 0.4, port.y - 0.6, port.z + 0.2), V(port.x + 0.9, 0.07, port.z + 1.4), V(R.g.position.x + 3.4, 0.07, R.g.position.z + 4.6),
    V(ende.x - 1.1, 0.07, ende.z + (steckt ? 1.4 : 0.6)), steckt ? V(PORT.x - 0.5, 0.6, PORT.z) : V(ende.x - 0.4, 0.09, ende.z + 0.1), ende];
  O.kabelSetzen(KABEL, pk); KABEL.userData.stecker.visible = !steckt; };
// Hörgerät an Opas rechtem Ohr
const HG = O.hoergeraet(); HG.scale.setScalar(2.2); HG.position.set(-0.66, 0.66, -0.12); opa.userData.kopfG.add(HG);
const ohr = () => { opa.updateMatrixWorld(true); return HG.localToWorld(V(0, -0.02, 0.03)); };
const opaKabel = (bis) => { OPAKABEL.visible = true; const o = ohr();
  O.kabelSetzen(OPAKABEL, [PORT, V(PORT.x - 0.5, 0.5, PORT.z), V(PORT.x - 1.0, 0.07, PORT.z + 1.2), ...(bis ?? []), V(o.x + 0.6, 0.07, o.z + 0.4), V(o.x + 0.5, o.y * 0.45, o.z + 0.3), V(o.x + 0.1, o.y - 0.4, o.z + 0.05), o]); };
// Sitzplätze (Sofa schaut nun +x zum Fernseher; Sitzfläche Oberkante y 1,5)
const SITZ_ICH = loc(R, -0.55, 0.62, 1.7), SITZ_PAPA = loc(R, -0.55, 0.2, 0.0), OPA_SESSEL = loc(R, -5.25, 0.3, 0.5);
const RY_TV = Math.PI / 2;
const ichSitzt = (ges, o = {}) => { stellen(ich, SITZ_ICH, RY_TV, { sitz: 1, ges, ...HALTEN, ...o }); return controllerHalten(PAD, ich); };
const papaSitzt = (ges, o = {}) => { stellen(papa, SITZ_PAPA, RY_TV, { sitz: 1, ges, ...HALTEN, ...o }); return controllerHalten(PAD2, papa); };
const KAM_TV = loc(R, 6.8, 3.2, 1);
const fenster = (an) => { /* Fenster zeigt Tag/Nacht über den Himmel */ };

// ---- Schule: Tafel als Spielbildschirm ----
const kindSitzt = (f, p, ges, t) => { f.visible = true; f.position.set(KL.plaetze[p].x, -0.05, KL.plaetze[p].z - 0.2); f.rotation.set(0, Math.PI, 0);
  Fg.pose(f, { sitz: 1, ges, ...HALTEN, huepf: 0 }); };
const PADS = [0, 1, 2, 3, 4, 5, 6].map(i => { const p = O.controller({ farbe: ["#1c1c24", "#f2f2f4", "#e83a3a", "#2a6ae8", "#1c1c24", "#f2f2f4", "#1c1c24"][i] }); Wt.scene.add(p); return p; });

// ---- Platz: Riesenbildschirm mit Fortnite ----
const WAND_P = V(0, 0, -44);
const wandBild = Al.leinwand(9, 16, { leuchtet: true, hell: 1.2, px: 720 });
const riesen = (o) => { Al.videowand.visible = true; Al.videowand.position.copy(WAND_P); Al.videowand.rotation.y = 0; Al.videowand.scale.setScalar(1.5);
  Al.HANDY.wandSchirm.material = wandBild.material;
  wandBild.userData.zeichne((x, w, h) => { const hl = Math.round(h * 0.3); x.save(); LOGO.fortnite(x, w, hl); x.restore(); x.save(); x.translate(0, hl); LOGO.fortniteSpiel(x, w, h - hl, o); x.restore(); }, "w" + JSON.stringify(o)); };
const PADS_Z = [0, 1, 2].map(i => { const p = O.controller({ farbe: ["#f2f2f4", "#1c1c24", "#e83a3a"][i] }); Wt.scene.add(p); return p; });

// ---- Buntdorf-Hauptstraße: Nasenschilder „BIN ZOCKEN“ an allen Läden ----
const NASEN = [[-8.1, -40], [8.1, -28], [-8.1, -14], [8.1, 0], [-8.1, 14], [8.1, 28]].map(([x, z], i) => { const s = Al.leinwand(3.9, 1.5, { px: 512 }); s.position.copy(DP(x, 6.4, z)); s.rotation.y = x < 0 ? Math.PI / 2 : -Math.PI / 2; Wt.scene.add(s);
  Al.schreibe(s, [B.T({ de: "BIN ZOCKEN", en: "GONE GAMING" })], { bg: ["#e83a3a", "#2a6ae8", "#f2c21a", "#4ab84a", "#c85ae8", "#e8803a"][i], fg: "#ffffff", font: "900 140px 'Inter Display', Inter, sans-serif" }); return s; });
const NASEN2 = NASEN.map((s, i) => { const r = s.clone(); r.rotation.y += Math.PI; r.position.copy(s.position); Wt.scene.add(r); return r; });   // Rückseite (beidseitig lesbar)
const BUS = O.bus({ farbe: "#f2c21a", text: B.T({ de: "PAUSE", en: "BREAK" }) }); Wt.scene.add(BUS);

// ---- Mamas Schild ----
const SCHILD = Al.leinwand(2.6, 1.6, { px: 512 }); Wt.scene.add(SCHILD);
Al.schreibe(SCHILD, [B.T({ de: "ZU", en: "FOR" }), B.T({ de: "VERKAUFEN", en: "SALE" })], { bg: "#ffffff", fg: "#e82a2a", font: "900 150px 'Inter Display', Inter, sans-serif", rahmen: "#e82a2a" });

// =================== Einstellungen ===================
// 0 Hook: über die Schulter aufs Spiel, „+100 €/Stunde“, dann „VERLOREN = −1.000 €“
sh(E[0] + 0.1, (t, q) => { tag(); stube(7); const tv = wz("verlorene", 0); TV(t > tv ? { banner: VERL() } : {});
  const port = ichSitzt(t > tv ? "angst" : "froh"); kabelLegen(port);
  if (t > tv - 0.15) karte("VERLOREN = −1.000 €", "LOST = −$1,000", "rot"); else if (t > wz("zocken", 0) - 0.5) karte("+100 € / STUNDE", "+$100 / HOUR", "gruen");
  kamera.fahrt(q, loc(R, -3.8, 5.6, 3.7), loc(R, -3.2, 5.4, 3.3), loc(R, 6.8, 2.6, 1), loc(R, 6.8, 2.6, 1), 56); innen(); });
// 1 Geständnis: Nahaufnahme, „0 SIEGE“
sh(E[1] + 0.06, (t, q) => { tag(); stube(7); TV({ banner: VERL() }); const port = ichSitzt("traurig"); kabelLegen(port);
  karte("0 SIEGE", "0 WINS", "rot"); const k = kopfZiel(ich, -0.4);
  kamera.fahrt(q, V(k.x + 4.4, k.y + 0.3, k.z - 1.0), V(k.x + 3.8, k.y + 0.3, k.z - 0.8), k, k, 46); innen(); wisch(t, 1); });
// 2 Offene Frage: Fahrt auf Fernseher + Konsole, goldenes „?“ (das lose Kabelende liegt als Hinweis im Bild)
sh(E[2] + 0.06, (t, q) => { tag(); stube(4, "#c8b8ff"); TV({ logo: true }); const port = ichSitzt("ernst"); kabelLegen(port); ich.visible = false; PAD.visible = false;
  Al.kopfzahl(KONS.position.clone().add(V(-0.3, 0.2, 0)), "?", { farbe: GOLD, groesse: 0.9, hoehe: 0.8 });
  kamera.fahrt(q, loc(R, 1.2, 3.6, -1.2), loc(R, 2.4, 3.0, -0.4), loc(R, 6.0, 1.9, 1.0), loc(R, 6.0, 1.7, 1.0), 50); innen("#d8d0ff"); Z_.vignette = 0.55; wisch(t, 2); });
// 3 Papa zockt die ganze Nacht Fortnite: +800 € (Zähler steigt), Raum dunkel, Fernseher leuchtet
sh(E[3] + 0.06, (t, q) => { nacht(); stube(5, "#8a9aff"); TV({ spieler: 37 }); papaSitzt(t > wz("achthundert", 3) ? "lachen" : "froh");
  const tf = wz("fortnite", 3); geld(t < tf ? 0 : B.zaehlen(t, tf, wz("achthundert", 3) + 0.2, 0, 800)); if (t > wz("achthundert", 3)) plus("+" + betrag(800), wz("achthundert", 3));
  Rq.weckerZeichnen && 0; const kp = kopfZiel(papa, -1.4); kamera.fahrt(q, loc(R, 4.6, 5.4, -1.6), loc(R, 4.2, 5.3, -1.3), kp, kp, 58); licht(0.6, "#9aa8ff", 0.6, "#6a7aff"); wisch(t, 3); });
// 4 Papa: „Ich hab gekündigt! Zocken ist jetzt mein Job!“ (springt auf, Arme hoch)
sh(E[4] + 0.06, (t, q) => { nacht(); stube(7, "#a8b4ff"); TV({ spieler: 37 }); const p = loc(R, 1.2, 0.07, -0.6), cp = loc(R, 5.4, 4.6, -1.8);
  stellen(papa, p, zu(p, cp), { ges: redet(t, "lachen"), armL: 2.6, armR: 2.6, armLz: 0.3, armRz: -0.3 }); geld(800);
  const k = kopfZiel(papa, -0.8); kamera.fahrt(q, cp, loc(R, 5.1, 4.5, -1.6), k, k, 54); licht(0.7, "#c8d0ff", 0.6, "#6a7aff"); wisch(t, 4); });
// 5 Und ich? Erste Runde. Verloren. Minus tausend.
sh(E[5] + 0.06, (t, q) => { tag(); stube(7); const tv = wz("verloren", 5); TV(t > tv ? { banner: VERL() } : {}); const port = ichSitzt(t > tv ? "staunen" : "ernst"); kabelLegen(port);
  geld(t > tv ? -1000 : 0); if (t > tv) plus("−" + betrag(1000), tv, "rot");
  kamera.fahrt(q, loc(R, -2.4, 4.0, 3.4), loc(R, -2.0, 3.9, 3.1), KAM_TV, KAM_TV, 56); innen(); wisch(t, 5); });
// 6 Zehn Runden, zehn Niederlagen, −10.000 (Zähler fällt, Banner blinkt)
sh(E[6] + 0.06, (t, q) => { tag(); stube(7); const t0 = Z[6] + 0.2, t1 = wz("zehntausend", 6); const n = Math.min(10, 1 + Math.floor(kl((t - t0) / (t1 - t0)) * 9.99));
  TV(Math.floor((t - t0) * 3) % 2 ? { banner: VERL() } : { spieler: 12 + n }); const port = ichSitzt("kneifen", { kopfNeig: 0.2 }); kabelLegen(port);
  geld(-1000 * n); plus("−" + betrag(1000), t0 + (t1 - t0) * (n - 1) / 9.99, "rot");
  const k = kopfZiel(ich, -0.6); kamera.fahrt(q, loc(R, 2.8, 4.2, 5.6), loc(R, 2.6, 4.0, 5.2), loc(R, 1.0, 2.6, 1.4), loc(R, 1.0, 2.6, 1.4), 72); innen(); wisch(t, 6); });
// 7 Die Schule wird zur Spielhalle: Kinder mit Controllern, Fortnite an der Tafel, sogar der Lehrer zockt
sh(E[7] + 0.06, (t, q) => { tag(); Al.raumlicht(KL, 12); const tsch = wz("schule", 7);
  KL.tafel.userData.zeichne((x, w, h) => LOGO.fortniteSpiel(x, w, h, { spieler: 30, banner: B.T({ de: "1. STUNDE: FORTNITE", en: "PERIOD 1: FORTNITE" }), bannerFarbe: "#6a3ac8" }), "tafel" + B.SPRACHE);
  [0, 1, 2, 3, 5, 7].forEach((p, i) => { kindSitzt(KIND[i], p, i % 2 ? "lachen" : "froh", t); controllerHalten(PADS[i], KIND[i]); });
  const lp = loc(KL, 4.8, 0.07, -4.6); stellen(lehrer, lp, zu(lp, loc(KL, 0, 0, -7)) + 0.6, { ges: "lachen", ...HALTEN }); controllerHalten(PADS[6], lehrer);
  if (t > wz("spielhalle", 7) - 0.4) karte("SCHULE = SPIELHALLE", "SCHOOL = ARCADE", "gelb");
  kamera.fahrt(q, loc(KL, -5.6, 6.0, -5.6), loc(KL, -5.0, 5.6, -5.2), loc(KL, 0.6, 1.8, 1.8), loc(KL, 0.6, 1.8, 2.0), 66); innen("#fff4e4"); wisch(t, 7); });
// 8 Marktplatz: 5.000 Leute vor dem Riesenbildschirm, vorne drei Zocker mit Controllern
sh(E[8] + 0.06, (t, q) => { tag(); riesen({ spieler: 5000, banner: t > wz("riesenbildschirm", 8) - 0.2 ? "LIVE" : null, bannerFarbe: "#e82a3a" });
  Z_.menge = { armeHoch: (i) => (i % 3 ? 1 : 0), huepf: (i) => 0.06 * Math.max(0, Math.sin(t * 6 + i)), ohne: (x, z) => z > 18 };
  ZOCKER.forEach((f, i) => { const p = V(-5.5 + i * 5.2, 0.05, 25 + (i % 2) * 1.5); stellen(f, p, Math.PI + (i - 1) * 0.15, { ges: "lachen", ...HALTEN }); controllerHalten(PADS_Z[i], f); });
  if (t > wz("fünftausend", 8) - 0.3) karte("5.000", "5,000", "gelb");
  kamera.fahrt(q, V(3.0, 6.0, 40), V(2.4, 6.6, 36), V(0, 11, -44), V(0, 12, -44), 58); tagLicht(); wisch(t, 8); });
// 9 Auf der ganzen Welt geht keiner mehr zur Arbeit: leere Hauptstraße, an jedem Laden „BIN ZOCKEN“, Bus mit „PAUSE“
sh(E[9] + 0.06, (t, q) => { tag(); [...NASEN, ...NASEN2].forEach(s => s.visible = true); BUS.visible = true; BUS.position.copy(DP(4.0, 0.05, -6)); BUS.rotation.set(0, Math.PI, 0);
  if (t > wz("welt", 9) - 0.3) karte("WELTWEIT", "WORLDWIDE", "gelb");
  kamera.fahrt(q, DP(-2.0, 4.2, 48), DP(-1.6, 4.6, 42), DP(0, 4.5, -30), DP(0, 4.8, -34), 56); tagLicht(); wisch(t, 9); });
// 10 Nach einem Jahr: −3 Millionen (Zähler stürzt, ich weine)
sh(E[10] + 0.06, (t, q) => { tag(); stube(5, "#ffd8c0"); TV({ banner: VERL() }); const port = ichSitzt(t > wz("millionen", 10) - 0.3 ? "weinen" : "traurig", { ...HALTEN, armL: 0.9, armR: 0.9 }); kabelLegen(port);
  const tj = wz("jahr", 10); geld(t < tj ? -10000 : B.zaehlen(t, tj, wz("millionen", 10) + 0.3, -10000, -3000000));
  const k = kopfZiel(ich, -0.5); kamera.fahrt(q, V(k.x + 3.6, k.y + 0.6, k.z + 1.4), V(k.x + 3.1, k.y + 0.5, k.z + 1.2), k, k, 48); innen("#ffe0d0"); Z_.vignette = 0.5; wisch(t, 10); });
// 11 Mama: „Noch eine verlorene Runde, und wir verkaufen das Haus!“ (mit Schild „ZU VERKAUFEN“)
sh(E[11] + 0.06, (t, q) => { tag(); stube(7); TV({ banner: VERL() }); const p = loc(R, 1.6, 0.07, -1.6); stellen(mama, p, zu(p, SITZ_ICH), { ges: redet(t, "ernst"), armL: 0.95, armR: 0.95, armLz: 0.15, armRz: -0.15 });
  mama.updateMatrixWorld(true); const a = Fg.handPos(mama, true), b = Fg.handPos(mama, false); SCHILD.visible = t > wz("haus", 11) - 0.8 || true; SCHILD.position.copy(a).add(b).multiplyScalar(0.5).add(V(0, -0.35, 0));
  SCHILD.rotation.set(0, mama.rotation.y, 0); SCHILD.translateZ(0.25); geld(-3000000);
  const k = kopfZiel(mama, -1.9); kamera.fahrt(q, V(k.x - 2.6, k.y + 0.5, k.z + 7.8), V(k.x - 2.3, k.y + 0.5, k.z + 7.2), k, k, 54); innen(); wisch(t, 11); });
// 12 Letzte Runde: 3 … 2 … 1 … verloren (Countdown auf dem Fernseher)
sh(E[12] + 0.06, (t, q) => { tag(); stube(6); const t3 = wz("drei", 12), t2 = wz("zwei", 12), t1 = wz("eins", 12), tv = wz("verloren", 12);
  TV(t > tv ? { banner: VERL() } : t > t1 ? { zahl: 1 } : t > t2 ? { zahl: 2 } : t > t3 ? { zahl: 3 } : { spieler: 2 });
  const port = ichSitzt(t > tv ? "weinen" : "schwitzen"); kabelLegen(port); geld(-3000000);
  kamera.fahrt(q, loc(R, -3.6, 5.5, 3.4), loc(R, -3.1, 5.3, 3.1), loc(R, 6.8, 2.8, 1), loc(R, 6.8, 2.8, 1), 46); innen(); wisch(t, 12); });
// 13 Doch dann sehe ich das Kabel: Kamera am Boden das Kabel entlang bis zum losen Stecker – die Buchse der Konsole ist leer
sh(E[13] + 0.06, (t, q) => { tag(); stube(7); TV({ banner: VERL() }); const port = ichSitzt("staunen"); kabelLegen(port);
  const te = wz("eingesteckt", 13); if (t > te - 0.4) karte("NIE EINGESTECKT", "NEVER PLUGGED IN", "rot");
  const u = kl((t - Z[13]) / (E[13] - Z[13])); const c0 = loc(R, 2.2, 1.0, 5.6), c1 = loc(R, 3.6, 0.9, 4.4);
  kamera.fahrt(q, c0, c1, loc(R, 4.4, 0.2, 3.6), LOSE.clone().add(V(0.1, 0.25, 0)), 50); innen(); Z_.vignette = 0.4; wisch(t, 13); });
// 14 Jeden Abend hat jemand den Stecker gezogen – Licht an: Opa, im Sessel, das Kabel am Hörgerät
sh(E[14] + 0.06, (t, q) => { nacht(); const to = wz("opa", 14); stube(t > to - 0.1 ? 10 : 2, "#ffd8a8"); TV_AUS();
  stellen(opa, OPA_SESSEL, Math.PI / 2, { sitz: 1, ges: t > to ? "froh" : "schlaf", armL: 0.35, armR: 0.35 }); opaKabel([V(R.g.position.x + 1.0, 0.07, R.g.position.z + 5.0), V(R.g.position.x - 3.2, 0.07, R.g.position.z + 4.2)]);
  PAD.visible = true; PAD.position.copy(loc(R, -0.3, 1.6, 2.4)); PAD.rotation.set(0, 0.6, 0); PAD.scale.setScalar(0.78 * 1.9 / 0.9); PAD.updateMatrixWorld(true); kabelLegen(PAD.localToWorld(PAD.userData.port.clone()));
  if (t > wz("hörgerät", 14) - 0.3) Al.kopfzahl(ohr(), "🔋", { farbe: GRUEN, groesse: 0.6, hoehe: 0.9 });
  kamera.fahrt(q, loc(R, -0.2, 4.6, 3.6), loc(R, -0.8, 4.4, 3.2), loc(R, -4.6, 3.0, 1.4), loc(R, -4.8, 3.2, 0.8), 56); innen(t > to ? "#ffd8a8" : "#8a9aff"); Z_.vignette = t > to ? 0.4 : 0.6; wisch(t, 14); });
// 15 Opa: „Was? Ich dachte, das ist mein Ladekabel!“ (Nahaufnahme, Kabel am Ohr)
sh(E[15] + 0.06, (t, q) => { nacht(); stube(6, "#ffd8a8"); TV_AUS(); stellen(opa, OPA_SESSEL, Math.PI / 2, { sitz: 1, ges: redet(t, "staunen"), armL: 0.35, armR: 0.35 });
  opaKabel([V(R.g.position.x + 1.0, 0.07, R.g.position.z + 5.0), V(R.g.position.x - 3.2, 0.07, R.g.position.z + 4.2)]);
  const k = kopfZiel(opa, -0.5); kamera.fahrt(q, V(k.x + 4.4, k.y + 0.3, k.z + 2.4), V(k.x + 3.8, k.y + 0.3, k.z + 2.1), V(k.x, k.y, k.z + 0.15), V(k.x, k.y, k.z + 0.15), 46); innen("#ffd8a8"); wisch(t, 15); });
// 16 Die Stadt streicht alle Niederlagen: Zähler −3.000.000 → 0, Mama und Opa jubeln hinter mir
sh(E[16] + 0.06, (t, q) => { tag(); stube(8); TV({ logo: true }); const tw = wz("weg", 16);
  const port = ichSitzt(t > tw - 0.3 ? "lachen" : "staunen"); kabelLegen(port);
  const pm = loc(R, -2.6, 0.07, -0.8), po = loc(R, -2.6, 0.07, 3.6); stellen(mama, pm, zu(pm, KAM_TV) - 0.3, { ges: t > tw ? "lachen" : "staunen", armL: t > tw ? 2.4 : 0.3, armR: t > tw ? 2.4 : 0.3 });
  stellen(opa, po, zu(po, KAM_TV) + 0.3, { ges: t > tw ? "lachen" : "staunen", armL: t > tw ? 2.2 : 0.3, armR: 0.3 });
  geld(B.zaehlen(t, Z[16] + 0.4, tw, -3000000, 0), t > tw - 0.1 ? "gruen" : "rot"); if (t > tw) plus(B.T({ de: "SCHULDENFREI", en: "DEBT FREE" }), tw);
  kamera.fahrt(q, loc(R, 4.4, 4.4, 1.4), loc(R, 4.0, 4.2, 1.3), loc(R, -1.4, 2.8, 1.4), loc(R, -1.4, 2.8, 1.4), 68); innen(); wisch(t, 16); });
// 17 Erste Runde mit Kabel: eingesteckt → „#1 VICTORY ROYALE“, ich springe auf, Konfetti
sh(E[17] + 0.06, (t, q) => { tag(); stube(9); const tg = wz("gewonnen", 17); TV(t > tg - 0.1 ? { banner: SIEG(), bannerFarbe: "#d89a1a" } : { spieler: 1 });
  const sp = t > tg ? 0.25 * Math.abs(Math.sin((t - tg) * 7)) : 0; const p = loc(R, 0.6, 0.07 + sp, 1.7);
  stellen(ich, p, RY_TV, { ges: t > tg ? "lachen" : "staunen", ...(t > tg ? { armL: 2.6, armR: 2.6, armLz: 0.3, armRz: -0.3 } : HALTEN) });
  const port = controllerHalten(PAD, ich); kabelLegen(port, true); if (t > tg) karte("GEWONNEN!", "I WON!", "gruen"); else geld(0, "gruen");
  Rq.konfettiW.position.copy(loc(R, 1.0, -19.5, 1.5)); Rq.konfettiW.scale.set(0.5, 1, 0.5); Rq.konfettiSetzen(t, t > tg);
  const k = kopfZiel(ich, -0.8); kamera.fahrt(q, V(k.x + 5.0, k.y + 0.6, k.z + 1.6), V(k.x + 4.6, k.y + 0.4, k.z + 1.4), k, k, 56); innen(); wisch(t, 17); });
// 18 Und Opa? Lädt sein Hörgerät jetzt bei Papa: Papa zockt, Opa steckt Papas Kabel aus und in sein Ohr – Papas Fernseher geht aus
sh(E[18] + 0.06, (t, q) => { nacht(); stube(8, "#9aa8ff"); const tp = wz("papa", 18); TV(t > tp ? { banner: B.T({ de: "VERBINDUNG GETRENNT", en: "CONTROLLER DISCONNECTED" }), bannerFarbe: "#2a2a3a" } : { spieler: 3 });
  papaSitzt(t > tp ? "staunen" : "lachen"); const po = loc(R, 2.6, 0.07, 3.4); stellen(opa, po, zu(po, loc(R, 0, 0, 1)), { ges: "froh", armL: 0.3, armR: 1.8, armRz: -0.5 });
  opaKabel([]); geld(800, "gruen");
  kamera.fahrt(q, loc(R, 4.2, 4.4, -4.4), loc(R, 4.0, 4.3, -4.1), loc(R, 0.9, 3.2, 1.2), loc(R, 0.9, 3.2, 1.2), 70); licht(0.45, "#9aa8ff", 0.6, "#6a7aff"); wisch(t, 18); });
// 19 Papa: „Neeein! Ich war fast im Finale!“
sh(DAUER + 1, (t, q) => { nacht(); stube(8, "#9aa8ff"); TV({ banner: B.T({ de: "VERBINDUNG GETRENNT", en: "CONTROLLER DISCONNECTED" }), bannerFarbe: "#2a2a3a" });
  papaSitzt(redet(t, "weinen"), { armL: 0.3, armR: 0.3, kopfNeig: -0.15 }); PAD2.visible = false;
  const k = kopfZiel(papa, -0.7); kamera.fahrt(q, V(k.x + 4.6, k.y + 0.9, k.z - 1.0), V(k.x + 4.0, k.y + 0.8, k.z - 0.9), V(k.x, k.y - 0.4, k.z), V(k.x, k.y - 0.4, k.z), 50); licht(0.45, "#9aa8ff", 0.6, "#6a7aff"); wisch(t, 19); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [tvBild, PAD, PAD2, ...PADS, ...PADS_Z, KABEL, OPAKABEL, ...NASEN, ...NASEN2, BUS, SCHILD].forEach(o => o.visible = false);
  Wt.U.uGewitter.value = 0; Rq.konfettiW.position.set(0, 0, 0); Rq.konfettiW.scale.set(1, 1, 1); Rq.konfettiSetzen(t, false); } });
