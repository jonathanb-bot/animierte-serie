// Folge 14 „Kinder-Bürgermeister“ – eigenständige Folge (#45, #47, #48; aktuell.md 12.12.): In meiner Stadt ist jeden Montag das jüngste Kind
// 24 Stunden Bürgermeister. Satz 2 = Geständnis mit Bild: heute Nacht schon 100 Gesetze geschrieben (Papierstapel neben dem Bett).
// Eskalation: Lehrer machen unsere Hausaufgaben → Papa: „Jawohl, Herr Bürgermeister!“ → 1.000 € pro Kind und Tag, 12.000 Kinder = 12 Mio. €
// → Fernsehen: 190 Länder wollen einen Kinder-Montag. Offene Frage (Opa, blass): „Vor sechzig Jahren hat ein Kind nicht mehr aufgehört.“
// Einsatz: Stadtkasse leer (Tresor), um Mitternacht zurückzahlen, sonst nimmt die Stadt unser Haus (Mama). Wendung: 23:59 Gesetz 100 „Ab heute
// ist jeden Tag Montag!“ → 00:00, immer noch Montag. Twist: Opa hat genau das vor 60 Jahren auch gemacht – seit 22.000 Tagen Montag.
// Schluss-Twist: mein Gesetz drei gilt jetzt auch jeden Tag – jeden Tag 12 Mio. € mehr Schulden (roter Zähler rast).
// Neue Elemente (Bibliothek): O.papierstapel, O.tresor, Wandkalender (leinwand), Krone + Bürgermeisterkette an der Ich-Figur.
// Realistisch (#46/#49): Menge nur auf freiem Pflaster vor dem Rathaus, Stapel steht auf Boden/Tisch, Tresor auf der Bühne, nichts steckt ineinander.
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
const EN = { vierundzwanzig: "twenty-four", hundert: "hundred", eins: "one", lehrer: "teachers", hausaufgaben: "homework", zwei: "two", bürgermeister: "mayor",
  jawohl: "yes", drei: "three", tausend: "thousand", tag: "day", zwölftausend: "twelve", millionen: "million", fernsehen: "tv", hundertneunzig: "ninety",
  blass: "pale", sechzig: "sixty", stadtkasse: "treasury", leer: "empty", mitternacht: "midnight", haus: "house", zwölf: "twelve", verrückt: "crazy",
  neunundfünfzig: "fifty-nine", gesetz: "law", montag: "monday", grinst: "grins", gemacht: "did", zweiundzwanzigtausend: "twenty-two", jeden: "every",
  schulden: "debt", immer: "forever", hundert14: "hundred", montag14: "monday", mitternacht15: "midnight", montag15: "monday", zurückzahlen15: "back", drei19: "three", tag19: "day" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const betrag = (n) => { const s = Math.abs(Math.round(n)).toLocaleString(EN_ ? "en-US" : "de-DE"); return (n < 0 ? "−" : "") + (EN_ ? "$" + s : s + " €"); };
const geld = (wert, farbe) => { Z_.zaehler = { wert: betrag(wert), einheit: "", farbe: farbe ?? (wert < 0 ? "rot" : "gruen") }; };
const plus = (text, t0, farbe = "gruen") => { Z_.plus = { text, t0, farbe }; };
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en }), einheit: "", farbe }; };
const zahl = (n) => Math.round(n).toLocaleString(EN_ ? "en-US" : "de-DE");
const GRUEN = "#4ef07a", ROT = "#ff4a4a", GOLD = "#ffd23a";
const schild = (wer, de, en, farbe = GOLD, o = {}) => Al.kopfzahl(wer, B.T({ de, en }), { farbe, groesse: 0.7, ...o });
const FONT = (px) => `900 ${px}px 'Inter Display', Inter, sans-serif`;

const S = { struktur: true };
const ICH = { haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", schuhe: "#e8e8e8", kapuze: true, haare: "#5a3418", frisur: "strubbel", skala: 0.78, ...S };
const ich = Fg.figur(ICH);
const ichK = Fg.figur({ ...ICH, krone: true, goldkette: true });   // ich als Bürgermeister: Krone + Amtskette
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const OPA = { haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S };
const opa = Fg.figur(OPA);
const opaBlass = Fg.figur({ ...OPA, haut: "#ece4de" });   // „Opa wird ganz blass“
const lehrer = Fg.figur({ haut: "#e8b890", hemd: "#f4f4f4", jacke: "#2ab0a0", hose: "#c8a878", haare: "#6a4a2a", brille: true, skala: 1.05, ...S });
const bm = Fg.figur({ haut: "#e8c0a0", hemd: "#f4f4f4", jacke: "#1e2436", hose: "#1e2436", haare: "#c8c8c8", frisur: "kurz", skala: 1.1, goldkette: true, ...S });   // echter Bürgermeister
const ALLE_F = [ich, ichK, mama, papa, opa, opaBlass, lehrer, bm];

const DP = Al.BUNTDORF.pos, R_K = Al.KUECHE, R_S = Al.STUBE, KL = Al.KLASSE, A = Al.AULA, VS = (x, y, z) => Al.VORSTADT.pos(x, y, z - 24);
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
const RATHAUS = O.schule({ name: B.T({ de: "RATHAUS", en: "CITY HALL" }), banner: B.T({ de: "WILLKOMMEN", en: "WELCOME" }) }); RATHAUS.position.copy(DP(-72, 0.05, -28)); Wt.scene.add(RATHAUS);
const rhSchild = Al.leinwand(12, 3.2, { px: 1024 }); rhSchild.position.copy(DP(-72, 9.6, -20.7)); Wt.scene.add(rhSchild);
const rhText = (de, en, bg = "#1e2a5a", fg = "#ffd23a") => { rhSchild.visible = true; Al.schreibe(rhSchild, [B.T({ de, en })], { bg, fg, font: FONT(150) }); };
const STAPEL = O.papierstapel({ n: 100, titel: B.T({ de: "GESETZ", en: "LAW" }) }); Wt.scene.add(STAPEL);
const STAPEL2 = O.papierstapel({ n: 36, titel: B.T({ de: "HAUSAUFG.", en: "HOMEWORK" }), saat: 7 }); Wt.scene.add(STAPEL2);
const TRESOR = O.tresor({ titel: B.T({ de: "STADTKASSE", en: "TREASURY" }) }); Wt.scene.add(TRESOR);
const blatt = Al.leinwand(1.1, 1.5, { px: 512 }); Wt.scene.add(blatt);   // Gesetz-Blatt in der Hand
const blattText = (zeilen, farbe = "#c82a2a") => Al.schreibe(blatt, zeilen, { bg: "#fbfaf4", fg: farbe, font: FONT(96) });
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.9, px: 1024 }); Wt.scene.add(tvBild);
const kalender = Al.leinwand(1.6, 2.0, { px: 512 }); kalender.position.copy(loc(R_S, -6.82, 4.2, 3.4)); kalender.rotation.y = Math.PI / 2; Wt.scene.add(kalender);
const kalenderText = (nr) => Al.schreibe(kalender, [B.T({ de: "MONTAG", en: "MONDAY" }), nr], { bg: "#fbfaf4", fg: "#c82a2a", font: FONT(88) });

// Fernseher: Weltkarte/Globus mit leuchtenden Ländern, Schriftband „190 LÄNDER: KINDER-MONTAG?“
const TV = () => { R_S.tv.updateMatrixWorld(true); tvBild.position.copy(R_S.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R_S.tv.getWorldQuaternion(new B.THREE.Quaternion())); tvBild.visible = true;
  tvBild.userData.zeichne((x, w, h) => { x.fillStyle = "#0e1a3a"; x.fillRect(0, 0, w, h);
    const cx = w * 0.5, cy = h * 0.42, r = h * 0.34; const og = x.createRadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.1, cx, cy, r); og.addColorStop(0, "#5ab0f0"); og.addColorStop(1, "#1e5aa8");
    x.fillStyle = og; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill();
    x.save(); x.beginPath(); x.arc(cx, cy, r, 0, 7); x.clip(); x.fillStyle = "#5ac85a";
    const L = [[-0.55, -0.35, 0.38, 0.3], [-0.35, 0.15, 0.22, 0.42], [0.1, -0.45, 0.42, 0.28], [0.25, -0.05, 0.3, 0.45], [0.55, 0.35, 0.2, 0.16]];
    L.forEach(([a, b, c, d]) => { x.beginPath(); x.ellipse(cx + a * r, cy + b * r, c * r, d * r, 0.3, 0, 7); x.fill(); });
    x.fillStyle = "#ffd23a"; for (let i = 0; i < 26; i++) { const a = i * 2.39, rr = r * (0.2 + 0.7 * ((i * 37) % 100) / 100); x.beginPath(); x.arc(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr, h * 0.012, 0, 7); x.fill(); }
    x.restore();
    x.fillStyle = "#c82a2a"; x.fillRect(0, h * 0.8, w, h * 0.2); x.fillStyle = "#ffffff"; let px = Math.round(h * 0.11); x.font = FONT(px); x.textAlign = "center"; x.textBaseline = "middle";
    const txt = B.T({ de: "190 LÄNDER: KINDER-MONTAG?", en: "190 COUNTRIES: KIDS' MONDAY?" }); while (x.measureText(txt).width > w * 0.92) { px -= 4; x.font = FONT(px); } x.fillText(txt, w / 2, h * 0.9 + 2);
    x.fillStyle = "#ffffff"; x.fillRect(w * 0.03, h * 0.05, w * 0.16, h * 0.1); x.fillStyle = "#c82a2a"; x.font = FONT(Math.round(h * 0.07)); x.fillText("LIVE", w * 0.11, h * 0.1 + 2); }, "tv" + B.SPRACHE); };

// ---- Orte ----
// Rathausplatz (Buntdorf): ich mit Krone vor dem Rathaus, Kinder-Menge davor (nur freies Pflaster, nicht im Rathaus, nicht an mir)
const RW_P = DP(-72, 0.05, -10.5);
const kinder = (o = {}) => { Z_.menge = { dx: RW_P.x, dz: DP(0, 0, 8).z, groesse: 0.72, huepf: o.huepf ?? (() => 0), armeHoch: o.armeHoch ?? (() => 0), ohne: (x, z) => z < DP(0, 0, -6).z || nahBei(RW_P, 4.5)(x, z) || (o.ohne ? o.ohne(x, z) : false) }; };
const jubel = (t, ohne) => kinder({ armeHoch: () => 1, huepf: (i) => 0.08 * Math.max(0, Math.sin(t * 6 + i)), ohne });
const KAM_F = DP(-72, 4.4, -1.0), frontFrei = (x, z) => Math.abs(x - KAM_F.x) < 4.5 && z < KAM_F.z + 5;
const gang = (x, z) => Math.abs(x - RW_P.x) < 1.8 && z < DP(0, 0, 10).z;   // Gang vor mir frei, damit die Kamera mich sieht
// Kinderzimmer
const zm = Rq.zimmer; const ZI = (x, y, z) => { zm.updateMatrixWorld(true); return V(x, y, z).applyMatrix4(zm.matrixWorld); };
const ZF = (q, a0, a1, z0, z1 = z0, fov = 50) => kamera.fahrt(q, ZI(...a0), ZI(...a1), ZI(...z0), ZI(...z1), fov);
const zimmerNacht = (st = 4) => { Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAn; Rq.ZIMMER.licht.intensity = st; Rq.ZIMMER.licht.color.set("#ffc890"); Wt.hemi.intensity = 0.5; Wt.hemi.color.set("#5a6ab0"); };
const ICH_Z = ZI(2.3, 0, 0.8), ST_Z = ZI(0.8, 0, 1.6), KAM_Z = ZI(3.2, 3.4, -4.2);
const stapelZimmer = () => { STAPEL.visible = true; STAPEL.position.copy(ST_Z); STAPEL.rotation.set(0, zm.rotation.y + 0.3, 0); };
// Blatt mit beiden Händen über dem Kopf, zur Kamera gedreht
const blattHoch = (f, kam, dy = 0.5) => { f.updateMatrixWorld(true); const a = Fg.handPos(f, true), b = Fg.handPos(f, false); const m = a.clone().add(b).multiplyScalar(0.5); m.y += dy;
  blatt.visible = true; blatt.position.copy(m); blatt.lookAt(kam.x, m.y, kam.z); };
const nachtLicht = () => licht(0.55, "#a0b0ff", 0.6, "#8aa0ff");
// Küche / Stube
const ICH_K = loc(R_K, -2.75, -0.03, 0.5);
const kueche = (st = 9) => { Al.raumlicht(R_K, st); R_K.schale.visible = false; };
const OPA_SESSEL = loc(R_S, -5.25, 0.3, 0.5);
const stube = (farbe = "#fff0d8", st = 7) => { Al.raumlicht(R_S, st, farbe); };
const vorstadt = () => { abend(); Al.VORSTADT.nacht(false); };

// =================== Einstellungen ===================
// 0 Hook: Rathausplatz am Tag – ich mit Krone und Amtskette vor dem Rathaus, Kinder jubeln, Schild „KINDER-MONTAG“, Karte „24 STUNDEN“
sh(E[0] + 0.1, (t, q) => { tag(); rhText("KINDER-MONTAG", "KIDS' MONDAY"); jubel(t, gang); const tv = wz("vierundzwanzig", 0);
  stellen(ichK, RW_P, 0, { ges: "lachen", armR: 2.6 + 0.2 * Math.sin(t * 6), armRz: -0.2, armL: 0.35 });
  if (t > tv - 0.3) karte("24 STUNDEN", "24 HOURS", "gelb");
  kamera.fahrt(q, DP(-71.5, 11.0, 18.0), DP(-71.8, 6.4, 2.0), DP(-72, 3.6, -10.5), DP(-72, 3.2, -10.5), 58); tagLicht(); });
// 1 Geständnis: Kinderzimmer nachts, neben mir ein riesiger Papierstapel, ich halte ein Gesetz-Blatt, Zähler 1 … 100 GESETZE
sh(E[1] + 0.06, (t, q) => { nacht(); zimmerNacht(4); Rq.weckerZeichnen("03:00"); stapelZimmer(); const th = wz("hundert", 1);
  stellen(ich, ICH_Z, zu(ICH_Z, KAM_Z), { ges: t > th ? "lachen" : "idee", armL: 0.95, armR: 0.95, armLz: 0.15, armRz: -0.15 });
  blattHoch(ich, KAM_Z, -0.2); blattText([B.T({ de: "GESETZ", en: "LAW" }), B.T({ de: "Nr. 1", en: "No. 1" })]);
  if (t > th - 0.8) { const n = Math.round(B.zaehlen(t, th - 0.8, th + 0.2, 1, 100)); karte(B.T({ de: "GESETZE: ", en: "LAWS: " }) + n, B.T({ de: "GESETZE: ", en: "LAWS: " }) + n, n >= 100 ? "gruen" : "gelb"); }
  ZF(q, [3.4, 3.6, -4.6], [3.2, 3.4, -4.2], [1.6, 2.4, 1.6], [1.6, 2.4, 1.6], 52); nachtLicht(); Z_.vignette = 0.5; wisch(t, 1); });
// 2 Gesetz eins: Lehrer machen unsere Hausaufgaben – Lehrer schwitzt am Schülertisch vor einem Stapel, ich am Lehrerpult, Tafel
const klasse = () => { Al.raumlicht(KL); Al.schreibe(KL.tafel, [B.T({ de: "GESETZ 1:", en: "LAW 1:" }), B.T({ de: "LEHRER MACHEN HAUSAUFGABEN", en: "TEACHERS DO HOMEWORK" })], { kreide: true, font: "700 100px 'Inter Display', sans-serif" }); };
sh(E[2] + 0.06, (t, q) => { klasse(); const p = KL.plaetze[3];
  stellen(lehrer, V(p.x, -0.05, p.z - 0.2), Math.PI, { sitz: 1, ges: "schwitzen", armL: 1.1 + 0.15 * Math.sin(t * 9), armR: 1.1 + 0.15 * Math.sin(t * 9 + 2) });
  STAPEL2.visible = true; STAPEL2.position.set(p.x + 0.55, 1.95, p.z - 1.45); STAPEL2.rotation.set(0, 0.2, 0);
  const ip = loc(KL, -2.1, 0, -0.4); stellen(ichK, ip, zu(ip, V(p.x, 0, p.z)), { ges: "lachen", armR: 2.2, armRz: -0.3, armL: 0.35 });
  if (t > wz("hausaufgaben", 2) - 0.3) Al.kopfzahl(lehrer, "!", { farbe: ROT, groesse: 0.8, hoehe: 2.0 });
  karte("GESETZ 1", "LAW 1", "gelb");
  kamera.fahrt(q, loc(KL, 3.0, 4.6, -5.0), loc(KL, 2.8, 4.4, -4.4), loc(KL, -0.4, 2.6, 0.2), loc(KL, -0.4, 2.6, 0.2), 58); licht(0.6, "#fff4e0", 0.4, "#e0f0ff"); wisch(t, 2); });
// 3 Gesetz zwei: Papa muss mich „Herr Bürgermeister“ nennen – Küche, ich sitze mit Krone, Papa steht daneben
const PAPA_K = loc(R_K, -1.0, 0, 2.8);
sh(E[3] + 0.06, (t, q) => { kueche(); stellen(ichK, ICH_K, Math.PI / 2, { sitz: 1, ges: redet(t, "lachen"), armL: 0.9, armR: 2.2, armRz: -0.2 });
  stellen(papa, PAPA_K, zu(PAPA_K, ICH_K), { ges: "staunen", armL: 0.35, armR: 0.35 });
  karte("GESETZ 2", "LAW 2", "gelb");
  kamera.fahrt(q, loc(R_K, 3.6, 5.0, -2.4), loc(R_K, 3.2, 4.8, -2.1), loc(R_K, -1.7, 3.2, 1.8), loc(R_K, -1.7, 3.2, 1.8), 60); innen(); wisch(t, 3); });
// 4 Papa: „Jawohl, Herr Bürgermeister!“ (Nahaufnahme, Hand an der Stirn – Salut)
sh(E[4] + 0.06, (t, q) => { kueche(); stellen(papa, PAPA_K, zu(PAPA_K, ICH_K), { ges: redet(t, "ernst"), armR: 2.75, armRz: 0.55, armL: 0.3 });
  stellen(ichK, ICH_K, Math.PI / 2, { sitz: 1, ges: "lachen", armL: 0.9, armR: 0.9 });
  karte("HERR BÜRGERMEISTER", "MISTER MAYOR", "gelb");
  const k = kopfZiel(papa, -0.9); kamera.fahrt(q, loc(R_K, -4.9, 4.6, 0.7), loc(R_K, -4.7, 4.55, 0.85), k, k, 50); innen(); wisch(t, 4); });
// 5 Gesetz drei: Jedes Kind bekommt tausend Euro, jeden Tag – Geld regnet auf den Rathausplatz, Kinder jubeln
sh(E[5] + 0.06, (t, q) => { tag(); jubel(t, frontFrei); const tt = wz("tausend", 5);
  stellen(ichK, RW_P, 0, { ges: t > tt ? "lachen" : "froh", armL: 2.6, armR: 2.6 });
  if (t > tt - 0.4) { Al.geldSetzen(t, true, { x: RW_P.x, y: 10, z: RW_P.z + 2, t0: tt - 0.4, kraft: 2.0, n: 80 }); karte("+1.000 € / KIND", "+$1,000 / KID", "gruen"); }
  else karte("GESETZ 3", "LAW 3", "gelb");
  kamera.fahrt(q, KAM_F, KAM_F.clone().add(V(0, -0.2, -1.4)), DP(-72, 4.0, -12), DP(-72, 3.8, -12), 58); tagLicht(); wisch(t, 5); });
// 6 Zwölftausend Kinder – zwölf Millionen Euro am Tag: Totale von oben, „+1.000 €“ über jedem Kind, Zähler bis 12.000.000 €
sh(E[6] + 0.06, (t, q) => { tag(); rhText("GESETZ 3", "LAW 3"); jubel(t); stellen(ichK, RW_P, 0, { ges: "lachen", armL: 2.6, armR: 2.6 });
  Z_.mengeZahl = { text: () => (EN_ ? "+$1,000" : "+1.000 €"), farbe: GRUEN, groesse: 0.5 };
  const tz = wz("zwölftausend", 6), tm = wz("millionen", 6); geld(B.zaehlen(t, tz, tm + 0.3, 0, 12000000)); if (t > tm) plus("+" + betrag(12000000), tm);
  Al.geldSetzen(t, true, { x: RW_P.x, y: 14, z: RW_P.z + 14, t0: Z[6] - 1.2, kraft: 2.4, n: 80 });
  kamera.fahrt(q, DP(-60, 20, 30), DP(-62, 18, 26), DP(-72, 1.5, 4), DP(-72, 1.5, 2), 60); tagLicht(); wisch(t, 6); });
// 7 Im Fernsehen: Kinder in 190 Ländern wollen auch einen Kinder-Montag (Opa staunt vor dem Fernseher)
sh(E[7] + 0.06, (t, q) => { stube(); TV(); const op = loc(R_S, 2.8, 0.07, -0.2); stellen(opa, op, zu(op, loc(R_S, 6.5, 0, 1)), { ges: "staunen", armL: 0.35, armR: 0.35 });
  if (t > wz("hundertneunzig", 7) - 0.3) karte("190 LÄNDER", "190 COUNTRIES", "gelb");
  kamera.fahrt(q, loc(R_S, -3.8, 5.6, 4.4), loc(R_S, -3.2, 5.4, 4.0), loc(R_S, 4.2, 3.0, 0.6), loc(R_S, 4.4, 3.0, 0.6), 64); innen(0.7); wisch(t, 7); });
// 8 Nur Opa wird ganz blass (Nahaufnahme, blasse Haut, Angst)
const OPA_ST = loc(R_S, 0.4, 0, 2.0), ICH_ST = loc(R_S, 0.4, 0, 3.8), KAM_ST = loc(R_S, 6.3, 4.6, 3.0), RY_L = Math.PI / 2 - 0.35, RY_R = Math.PI / 2 + 0.35;
sh(E[8] + 0.06, (t, q) => { stube(); const tb = wz("blass", 8); const f = t > tb - 0.2 ? opaBlass : opa; stellen(f, OPA_ST, RY_L, { ges: t > tb - 0.2 ? "angst" : "ernst", armL: 0.35, armR: 0.35 });
  stellen(ichK, ICH_ST, RY_R, { ges: "froh", armL: 0.35, armR: 0.35 });
  const k = kopfZiel(opa, -0.5); kamera.fahrt(q, k.clone().add(V(5.0, 0.5, 1.6)), k.clone().add(V(4.4, 0.45, 1.4)), k, k, 46); innen(); Z_.vignette = 0.5; wisch(t, 8); });
// 9 Opa: „Vor sechzig Jahren hat ein Kind nicht mehr aufgehört.“ (Nahaufnahme, goldenes „?“)
sh(E[9] + 0.06, (t, q) => { stube("#fff0e0", 6); stellen(opaBlass, OPA_ST, RY_L + 0.25, { ges: redet(t, "ernst"), armL: 0.35, armR: 1.1, armRz: -0.1 });
  if (t > wz("sechzig", 9) - 0.2) Al.kopfzahl(opaBlass, "?", { farbe: GOLD, groesse: 0.8, hoehe: 1.9 });
  const k = kopfZiel(opaBlass, -0.1); kamera.fahrt(q, k.clone().add(V(4.6, 0.3, 0.2)), k.clone().add(V(4.1, 0.3, 0.2)), k, k, 46); innen(0.55, "#fff0e0"); Z_.vignette = 0.55; wisch(t, 9); });
// 10 Der echte Bürgermeister zeigt mir die Stadtkasse – der Tresor ist leer (Saal im Rathaus = Aula, Banner „STADTKASSE“)
const T_P = A.pos(7.6, 2.2, -28.4), BM_P = A.pos(5.4, 2.2, -26.0), ICH_A = A.pos(3.2, 2.2, -24.0);
const saal = () => { Al.raumlicht(A, 30); A.kinder(0); Al.schreibe(A.banner, [B.T({ de: "RATHAUS", en: "CITY HALL" })], { bg: "#1e2a5a", fg: "#ffd23a", font: FONT(220) });
  TRESOR.visible = true; TRESOR.position.copy(T_P); TRESOR.rotation.set(0, -0.5, 0); };
sh(E[10] + 0.06, (t, q) => { saal(); const tl = wz("leer", 10);
  stellen(bm, BM_P, zu(BM_P, ICH_A) - 0.4, { ges: t > tl ? "ernst" : "froh", armR: 0.35, armL: 0.35 });
  stellen(ichK, ICH_A, zu(ICH_A, T_P), { ges: t > tl - 0.3 ? "angst" : "staunen", armL: 0.35, armR: 0.35 });
  if (t > tl - 0.3) geld(0, "rot"); else karte("STADTKASSE", "TREASURY", "gelb");
  kamera.fahrt(q, A.pos(5.4, 6.4, -14.0), A.pos(5.3, 6.2, -15.5), A.pos(5.2, 4.6, -26.4), A.pos(5.3, 4.5, -26.6), 56); licht(0.8, "#fff4e4", 0.5, "#e0e8ff"); wisch(t, 10); });
// 11 Um Mitternacht muss ich alles zurückzahlen – sonst nimmt die Stadt unser Haus (Abendrot, rotes „STADT?“ über dem Haus, Zähler −12 Mio.)
const ICH_V = VS(7.6, 0.3, 6.2);
sh(E[11] + 0.06, (t, q) => { vorstadt(); const th = wz("haus", 11);
  stellen(ichK, ICH_V, zu(ICH_V, VS(18, 0, 2)), { ges: t > th - 0.3 ? "angst" : "schwitzen", armL: 0.35, armR: 0.35 });
  geld(-12000000, "rot"); if (t > th - 0.3) schild(VS(11.0, 9.4, 7.0), "STADT?", "CITY'S?", ROT, { hoehe: 0, groesse: 1.6 });
  kamera.fahrt(q, VS(-3.0, 4.6, 16.0), VS(-2.4, 4.4, 14.6), VS(14, 4.4, 2.5), VS(14, 4.8, 2.5), 58); abendLicht(); wisch(t, 11); });
// 12 Mama: „Zwölf Millionen Euro? Bist du verrückt?“ (Nahaufnahme vor dem Haus, Abendrot)
const MAMA_V = VS(9.4, 0.3, 2.2);
sh(E[12] + 0.06, (t, q) => { vorstadt(); stellen(mama, MAMA_V, zu(MAMA_V, ICH_V), { ges: redet(t, "schreien"), armL: 1.2 + 0.15 * Math.sin(t * 7), armR: 1.2 + 0.15 * Math.sin(t * 7 + 1), armLz: 0.3, armRz: -0.3 });
  stellen(ichK, ICH_V, zu(ICH_V, MAMA_V), { ges: "schwitzen", armL: 0.35, armR: 0.35 }); geld(-12000000, "rot");
  const k = kopfZiel(mama, -0.6); kamera.fahrt(q, VS(11.6, 4.0, 8.8), VS(11.2, 3.9, 8.2), k, k, 50); abendLicht(); wisch(t, 12); });
// 13 Es ist 23:59 – ich habe noch ein Gesetz (Kinderzimmer nachts, Wecker 23:59, ich schreibe)
sh(E[13] + 0.06, (t, q) => { nacht(); zimmerNacht(3); Rq.weckerZeichnen("23:59"); stapelZimmer(); karte("23:59", "11:59 PM", "rot");
  stellen(ichK, ICH_Z, zu(ICH_Z, KAM_Z), { ges: t > wz("gesetz", 13) - 0.3 ? "idee" : "schwitzen", armL: 0.9, armR: 0.9, armLz: 0.15, armRz: -0.15, kopfNeig: 0.2 });
  blattHoch(ichK, KAM_Z, -0.25); blattText([B.T({ de: "GESETZ", en: "LAW" }), B.T({ de: "Nr. 100", en: "No. 100" })]);
  ZF(q, [3.6, 3.4, -5.0], [3.4, 3.3, -4.6], [1.2, 2.4, 2.8], [1.2, 2.4, 2.8], 54); nachtLicht(); Z_.vignette = 0.55; wisch(t, 13); });
// 14 Gesetz hundert: Ab heute ist jeden Tag Montag! (Blatt hoch über dem Kopf)
sh(E[14] + 0.06, (t, q) => { nacht(); zimmerNacht(4); Rq.weckerZeichnen("23:59"); stapelZimmer(); const tm = wz("montag", 14);
  stellen(ichK, ICH_Z, zu(ICH_Z, KAM_Z), { ges: "lachen", armL: 2.7, armR: 2.7, armLz: 0.15, armRz: -0.15 });
  blattHoch(ichK, KAM_Z, 0.55); blattText(t > tm - 0.4 ? [B.T({ de: "JEDEN TAG", en: "EVERY DAY" }), B.T({ de: "MONTAG!", en: "MONDAY!" })] : [B.T({ de: "GESETZ", en: "LAW" }), B.T({ de: "Nr. 100", en: "No. 100" })]);
  karte("GESETZ 100", "LAW 100", "gelb");
  ZF(q, [3.0, 2.8, -4.0], [3.0, 3.0, -3.6], [2.2, 3.8, 0.8], [2.2, 4.0, 0.8], 56); nachtLicht(); wisch(t, 14); });
// 15 Mitternacht – immer noch Montag, ich muss nie zurückzahlen (Wecker 00:00, Karte „MONTAG“, Konfetti im Zimmer)
sh(E[15] + 0.06, (t, q) => { nacht(); zimmerNacht(6); stapelZimmer(); const tm = wz("mitternacht", 15), tmo = wz("montag", 15); Rq.weckerZeichnen(t > tm - 0.2 ? "00:00" : "23:59");
  stellen(ichK, ICH_Z, zu(ICH_Z, KAM_Z), { ges: t > tmo ? "lachen" : "staunen", armL: t > tmo ? 2.6 : 0.4, armR: t > tmo ? 2.6 : 0.4, huepf: t > tmo ? 0.12 * Math.abs(Math.sin(t * 7)) : 0 });
  if (t > tmo - 0.3) karte("MONTAG!", "MONDAY!", "gruen"); else karte("00:00", "12:00 AM", "gelb");
  Rq.konfettiW.position.copy(ZI(2.3, -19.5, 0.8)); Rq.konfettiW.scale.set(0.3, 0.25, 0.3); Rq.konfettiSetzen(t, t > tmo);
  ZF(q, [3.6, 3.8, -5.0], [3.3, 3.6, -4.4], [1.4, 2.6, 2.2], [1.4, 2.6, 2.2], 58); licht(0.8, "#ffd8a0", 0.6, "#8aa0ff"); wisch(t, 15); });
// 16 Nur Opa grinst (Stube, Opa im Sessel, verschmitzt)
const opaSitzt = (ges, o = {}) => stellen(opa, OPA_SESSEL, Math.PI / 2, { sitz: 1, ges, armL: 0.35, armR: 0.35, ...o });
sh(E[16] + 0.06, (t, q) => { stube("#ffe0b0", 7); opaSitzt("lachen", { kopfNeig: -0.05 });
  const k = kopfZiel(opa, -0.2); kamera.fahrt(q, k.clone().add(V(4.4, 0.6, 1.2)), k.clone().add(V(3.8, 0.5, 1.0)), k, k, 46); innen(0.6, "#ffd8b0"); wisch(t, 16); });
// 17 Opa: „Genau das habe ich vor sechzig Jahren auch gemacht.“ (Opa mit Krone-Foto? – nein: ich neben ihm, Opa zeigt auf mich)
sh(E[17] + 0.06, (t, q) => { stube("#ffe0b0", 7); opaSitzt(redet(t, "lachen"), { armR: 1.4, armRz: -0.2 }); const p = loc(R_S, -3.4, 0, -1.6);
  stellen(ichK, p, zu(p, OPA_SESSEL), { ges: t > wz("gemacht", 17) - 0.3 ? "staunen" : "froh", armL: 0.35, armR: 0.35 });
  kamera.fahrt(q, loc(R_S, 0.8, 4.4, 4.0), loc(R_S, 0.5, 4.3, 3.7), loc(R_S, -4.2, 2.8, -0.2), loc(R_S, -4.2, 2.8, -0.2), 54); innen(0.6, "#ffd8b0"); wisch(t, 17); });
// 18 Darum ist bei uns seit 22.000 Tagen Montag (Wandkalender „MONTAG“, Zähler 1 → 22.000 MONTAGE)
sh(E[18] + 0.06, (t, q) => { stube("#ffe0b0", 7); opaSitzt("lachen"); const tz = wz("zweiundzwanzigtausend", 18);
  const n = Math.round(B.zaehlen(t, Z[18] + 0.2, tz + 0.5, 1, 22000)); kalender.visible = true; kalenderText(B.T({ de: "Nr. ", en: "No. " }) + zahl(n));
  karte(zahl(n) + " MONTAGE", zahl(n) + " MONDAYS", n >= 22000 ? "rot" : "gelb");
  kamera.fahrt(q, loc(R_S, -0.8, 4.4, 4.2), loc(R_S, -1.6, 4.3, 3.9), loc(R_S, -6.8, 3.9, 3.4), loc(R_S, -6.8, 3.9, 3.4), 52); innen(0.6, "#ffd8b0"); wisch(t, 18); });
// 19 Aber mein Gesetz drei gilt jetzt auch jeden Tag – wieder Geldregen auf dem Rathausplatz, ich erschrecke
sh(E[19] + 0.06, (t, q) => { tag(); rhText("GESETZ 3", "LAW 3"); jubel(t); const tg = wz("jeden", 19);
  stellen(ichK, RW_P, 0, { ges: t > tg - 0.2 ? "angst" : "staunen", armL: 0.4, armR: 0.4 });
  Al.geldSetzen(t, true, { x: RW_P.x, y: 12, z: RW_P.z + 14, t0: Z[19] - 0.4, kraft: 2.4, n: 80 });
  if (t > tg - 0.3) karte("JEDEN TAG", "EVERY DAY", "rot"); else karte("GESETZ 3", "LAW 3", "gelb");
  const k = kopfZiel(ichK, -0.2); kamera.fahrt(q, k.clone().add(V(0.8, 0.6, 5.4)), k.clone().add(V(0.6, 0.5, 4.6)), k, k, 50); tagLicht(); wisch(t, 19); });
// 20 Jeden Tag zwölf Millionen Euro mehr Schulden, für immer – Abendrot, Kinder jubeln, mein roter Zähler rast nach unten
sh(DAUER + 1, (t, q) => { abend(); jubel(t, gang); const tz = wz("zwölf", 20);
  stellen(ichK, RW_P, 0, { ges: "schwitzen", armL: 0.4, armR: 0.4 });
  const tage = 1 + Math.max(0, Math.floor((t - tz + 0.2) / 0.45)); geld(-12000000 * tage, "rot"); if (t > tz) plus("−" + betrag(12000000), tz + 0.45 * Math.floor((t - tz) / 0.45), "rot");
  Al.geldSetzen(t, true, { x: RW_P.x, y: 12, z: RW_P.z + 14, t0: Z[20] - 0.6, kraft: 2.4, n: 80 });
  kamera.fahrt(q, DP(-68.5, 7.5, 3), DP(-70.2, 4.6, -3.5), DP(-72, 3.2, -10.5), DP(-72, 3.0, -10.5), 58); abendLicht(); wisch(t, 20); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [rhSchild, STAPEL, STAPEL2, TRESOR, blatt, tvBild, kalender].forEach(o => o.visible = false);
  Wt.U.uAbend.value = 0; Rq.konfettiW.position.set(0, 0, 0); Rq.konfettiW.scale.set(1, 1, 1); Rq.konfettiSetzen(t, false); } });
