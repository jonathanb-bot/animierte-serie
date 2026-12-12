// Folge 13 „Festhalten“ – eigenständige Folge (#45, #47, #48; aktuell.md 05.12.): In meiner Stadt gehört dir alles, was du zehn Sekunden
// festhältst. Satz 2 = Geständnis: gestern aus Versehen Papas Autoschlüssel → mit 11 gehört mir sein Auto (Papa: „Gib mir sofort mein Auto zurück!“).
// Offene Frage: Was passiert, wenn du einen Menschen festhältst? Eskalation: ich (Auto) → Opa (Gartenzaun → ganzes Haus, Miete 100 €/Tag)
// → Mama (Kühlschrank, Joghurt 5 €) → Stadt (300 Leute halten einen Bus) → Welt (Mann umarmt den Eiffelturm, ihm gehört Paris).
// Auflösung: Opas „Zaubertrick“ – er hält meine Hand, ich gehöre Opa (Füße massieren). Wendung: Opa schläft im Sessel ein, ich halte seine
// Hand → Opa und alles, was ihm gehört, ist meins (Haus, Sparbuch 2 Mio. €). Schluss-Twist: Mama hält seit neun Sekunden meine Hand.
// Neue Elemente (Bibliothek): O.autoschluessel; Händchenhalten (Hand an Hand ausrichten, `handInHand`), Preisschild am Kühlschrank.
// Realistisch (#46/#49): Hände berühren sich nur, Figuren stehen auf Boden/Gehweg, Menge nie im Bus, Opa hinter dem Zaun (nicht darin).
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
const EN = { abend: "night", zehn: "ten", sekunden: "seconds", festhältst: "hold", autoschlüssel: "keys", auto: "car", elf: "eleven", menschen: "person", gartenzaun: "fence",
  haus: "house", miete: "rent", hundert: "hundred", kühlschrank: "fridge", joghurt: "yogurt", fünf: "five", dreihundert: "three", bus: "bus", fernsehen: "tv",
  eiffelturm: "eiffel", paris: "paris", zaubertrick: "trick", hand: "hand", gehöre: "belong", füße: "feet", schläft: "asleep", acht: "eight", neun: "nine",
  zehn16: "ten", mir: "mine", gehört17: "owns", sparbuch: "savings", millionen: "million", mama: "mom", jetzt: "now" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const betrag = (n) => { const s = Math.abs(Math.round(n)).toLocaleString(EN_ ? "en-US" : "de-DE"); return (n < 0 ? "−" : "") + (EN_ ? "$" + s : s + " €"); };
const geld = (wert, farbe) => { Z_.zaehler = { wert: betrag(wert), einheit: "", farbe: farbe ?? (wert < 0 ? "rot" : "gruen") }; };
const plus = (text, t0, farbe = "gruen") => { Z_.plus = { text, t0, farbe }; };
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en }), einheit: "", farbe }; };
// Sekunden zählen 1 … 10 (sichtbarer Zähler oben), danach „MEINS!“-Karte
const sek = (t, t0, t1, von = 1, bis = 10) => { const n = Math.min(bis, Math.floor(von + (bis - von + 1) * kl((t - t0) / Math.max(0.01, t1 - t0)))); karte(n + " SEK.", n + " SEC", n >= bis ? "gruen" : "gelb"); return n; };
const GRUEN = "#4ef07a", ROT = "#ff4a4a", GOLD = "#ffd23a", WEISS = "#ffffff";
const schild = (wer, de, en, farbe = GOLD, o = {}) => Al.kopfzahl(wer, B.T({ de, en }), { farbe, groesse: 0.7, ...o });

const S = { struktur: true };
const ich = Fg.figur({ haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", schuhe: "#e8e8e8", kapuze: true, haare: "#5a3418", frisur: "strubbel", skala: 0.78, ...S });
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S });
const fremder = Fg.figur({ haut: "#c88a5a", hemd: "#5a8a3a", hose: "#3a3a48", haare: "#2a1a10", frisur: "kurz", skala: 1.05, ...S, muster: { hemd: "streifen" } });
const ALLE_F = [ich, mama, papa, opa, fremder];

const DP = Al.BUNTDORF.pos, R_K = Al.KUECHE, R_S = Al.STUBE, VS = (x, y, z) => Al.VORSTADT.pos(x, y, z - 24);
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
const inHand = (o, f, rechts = true, dy = -0.15, ry = 0) => { f.updateMatrixWorld(true); o.visible = true; o.position.copy(Fg.handPos(f, rechts)).add(V(0, dy, 0)); o.rotation.set(0, f.rotation.y + Math.PI / 2 + ry, 0); };
// Händchenhalten: b wird waagerecht so verschoben, dass seine Hand genau auf der Hand von a liegt (Hände berühren sich, nichts steckt ineinander)
const handInHand = (a, rechtsA, b, rechtsB, abstand = 0.12) => { const ha = Fg.handPos(a, rechtsA), hb = Fg.handPos(b, rechtsB); const d = ha.clone().sub(hb); d.y = 0;
  const r = d.clone(); if (r.length() > 1e-4) r.normalize(); b.position.add(d).sub(r.multiplyScalar(abstand)); b.updateMatrixWorld(true); return ha; };

// ---- Requisiten ----
const EIS = O.eiswaffel({ kugeln: ["#f8c8d8", "#8a5a3a", "#f4f0c8"] }); Wt.scene.add(EIS);
const KEY = O.autoschluessel(); Wt.scene.add(KEY);
const AUTO = O.sportwagen({ farbe: "#e82a2a" }); Wt.scene.add(AUTO);
const AUTO_P = VS(3.6, 0.06, 4.5);
const BUS = O.bus({ farbe: "#f2c21a", text: B.T({ de: "LINIE 13", en: "LINE 13" }) }); Wt.scene.add(BUS);
const BUS_P = V(25, 0.05, 0);
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.9, px: 1024 }); Wt.scene.add(tvBild);
// Preisschild am Kühlschrank (Küche-lokal: Tür vorn bei z −3,3)
const PREIS = Al.leinwand(1.5, 1.0, { px: 512 }); PREIS.position.copy(loc(R_K, 2.3, 4.7, -5.42)); Wt.scene.add(PREIS);
Al.schreibe(PREIS, [B.T({ de: "JOGHURT 5 €", en: "YOGURT $5" })], { bg: "#fff6c8", fg: "#c82a2a", font: "900 120px 'Inter Display', Inter, sans-serif" });

// Fernseher: Nachrichten – Mann umarmt den Eiffelturm, „PARIS GEHÖRT IHM“
const TV = () => { R_S.tv.updateMatrixWorld(true); tvBild.position.copy(R_S.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R_S.tv.getWorldQuaternion(new B.THREE.Quaternion())); tvBild.visible = true;
  tvBild.userData.zeichne((x, w, h) => { const v = x.createLinearGradient(0, 0, 0, h); v.addColorStop(0, "#5aa8e8"); v.addColorStop(0.75, "#cfe8ff"); x.fillStyle = v; x.fillRect(0, 0, w, h);
    x.fillStyle = "#6aa84a"; x.fillRect(0, h * 0.7, w, h * 0.1);
    // Eiffelturm (Silhouette mit Gitter), mittig
    const cx = w * 0.56, top = h * 0.06, fuss = h * 0.76, b = h * 0.34; x.fillStyle = "#5a4a3a";
    x.beginPath(); x.moveTo(cx - b, fuss); x.quadraticCurveTo(cx - b * 0.25, h * 0.45, cx - b * 0.06, top + h * 0.08); x.lineTo(cx + b * 0.06, top + h * 0.08); x.quadraticCurveTo(cx + b * 0.25, h * 0.45, cx + b, fuss);
    x.lineTo(cx + b * 0.55, fuss); x.quadraticCurveTo(cx, h * 0.55, cx - b * 0.55, fuss); x.closePath(); x.fill(); x.fillRect(cx - h * 0.012, top, h * 0.024, h * 0.1);
    x.fillStyle = "#7a6a58"; x.fillRect(cx - b * 0.55, h * 0.5, b * 1.1, h * 0.03); x.fillRect(cx - b * 0.3, h * 0.3, b * 0.6, h * 0.025);
    // winziger Mann, der den Turmfuß umarmt (Arme um die Stütze), mit Herz
    const mx = cx - b * 0.86, my = fuss; x.fillStyle = "#e83a3a"; x.fillRect(mx - h * 0.025, my - h * 0.1, h * 0.05, h * 0.06); x.fillStyle = "#f0c8a0"; x.fillRect(mx - h * 0.018, my - h * 0.14, h * 0.036, h * 0.04);
    x.fillStyle = "#2a2a3a"; x.fillRect(mx - h * 0.022, my - h * 0.04, h * 0.018, h * 0.04); x.fillRect(mx + h * 0.004, my - h * 0.04, h * 0.018, h * 0.04);
    x.fillStyle = "#ff3a6a"; x.font = `900 ${Math.round(h * 0.09)}px 'Noto Color Emoji', sans-serif`; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText("❤", mx - h * 0.06, my - h * 0.2);
    x.fillStyle = "#c82a2a"; x.fillRect(0, h * 0.8, w, h * 0.2); x.fillStyle = "#ffffff"; let px = Math.round(h * 0.12); x.font = `900 ${px}px 'Inter Display', Inter, sans-serif`;
    const txt = B.T({ de: "PARIS GEHÖRT JETZT IHM", en: "HE NOW OWNS PARIS" }); while (x.measureText(txt).width > w * 0.92) { px -= 4; x.font = `900 ${px}px 'Inter Display', Inter, sans-serif`; } x.fillText(txt, w / 2, h * 0.9 + 2);
    x.fillStyle = "#ffffff"; x.fillRect(w * 0.03, h * 0.05, w * 0.16, h * 0.1); x.fillStyle = "#c82a2a"; x.font = `900 ${Math.round(h * 0.07)}px 'Inter Display', Inter, sans-serif`; x.fillText("LIVE", w * 0.11, h * 0.1 + 2); }, "tv" + B.SPRACHE); };

// ---- Orte ----
const HK = DP(37, 4.2, 23.2), ICH_H = DP(36.7, 0.28, 16.0);   // Dorfplatz-Ecke (Kamera an der Hauswand, ich davor)
const TISCH_Y = 2.85, ICH_K = loc(R_K, -2.75, -0.03, 0.5);
const kueche = (st = 9, farbe = null) => { Al.raumlicht(R_K, st, farbe); R_K.schale.visible = false; };
const OPA_SESSEL = loc(R_S, -5.25, 0.3, 0.5);
const stube = (farbe = "#fff0d8", st = 7) => { Al.raumlicht(R_S, st, farbe); };
const opaSitzt = (ges, o = {}) => stellen(opa, OPA_SESSEL, Math.PI / 2, { sitz: 1, ges, armL: 0.35, armR: 0.35, ...o });
const opaSchlaeft = (o = {}) => opaSitzt("schlaf", { armL: 0.25, armR: 0.25, kopfNeig: 0.35, ...o });
const vorstadt = () => { tag(); Al.VORSTADT.nacht(false); };
const OPA_ZAUN = VS(12.5, 0.08, 1.2), ZAUN_X = VS(11.2, 0, 0).x;

// =================== Einstellungen ===================
// 0 Hook: Dorfplatz, ich halte eine Eiswaffel hoch – der Zähler läuft 1 … 10 Sekunden, dann „MEINS!“ über dem Eis
sh(E[0] + 0.1, (t, q) => { tag(); const tz = wz("zehn", 0), tf = wz("festhältst", 0);
  stellen(ich, ICH_H, zu(ICH_H, HK), { ges: t > tf ? "lachen" : "staunen", armR: 1.9, armRz: -0.15, armL: 0.35 }); inHand(EIS, ich, true, -0.05, -Math.PI / 2);
  if (t > tz - 0.3) sek(t, tz - 0.3, tf + 0.2); if (t > tf + 0.25) Al.kopfzahl(EIS.position.clone().add(V(0, 0.9, 0)), B.T({ de: "MEINS!", en: "MINE!" }), { farbe: GRUEN, groesse: 0.7, hoehe: 0 });
  kamera.fahrt(q, HK, DP(36.9, 3.8, 21.6), DP(36.7, 3.2, 13.5), DP(36.7, 3.3, 13.2), 60); tagLicht(); });
// 1 Geständnis: Küche nachts, Papas Autoschlüssel in meiner Hand, Zähler 1 … 10, dann „AUTO: MEINS“
sh(E[1] + 0.06, (t, q) => { nacht(); kueche(4, "#8a9aff"); const ta = wz("autoschlüssel", 1);
  stellen(ich, ICH_K, Math.PI / 2, { sitz: 1, ges: t > E[1] - 0.6 ? "staunen" : redet(t, "froh"), armL: 0.9, armR: 2.1, armRz: -0.1 }); inHand(KEY, ich, true, -0.02);
  if (t > ta - 0.2) sek(t, ta - 0.2, E[1] - 0.5);
  kamera.fahrt(q, loc(R_K, 2.6, 4.6, 3.8), loc(R_K, 2.2, 4.4, 3.4), loc(R_K, -2.0, 2.9, 0.4), loc(R_K, -2.0, 2.9, 0.4), 50);
  licht(0.55, "#a0b0ff", 0.6, "#8aa0ff"); Z_.vignette = 0.5; wisch(t, 1); });
// 2 Jetzt gehört mir sein Auto – und ich bin elf: Vorstadt, ich stolz mit Schlüssel hoch neben dem roten Auto, „MEINS“ über dem Auto, „11 JAHRE“
const ICH_AUTO = VS(7.6, 0.3, 6.2);
sh(E[2] + 0.06, (t, q) => { vorstadt(); AUTO.visible = true; AUTO.position.copy(AUTO_P); AUTO.rotation.set(0, 0, 0);
  stellen(ich, ICH_AUTO, zu(ICH_AUTO, VS(-3, 0, 13)), { ges: "lachen", armR: 2.6, armRz: -0.1, armL: 0.35 }); inHand(KEY, ich, true, 0.05);
  schild(AUTO_P.clone().add(V(0, 4.2, 0)), "MEINS", "MINE", GRUEN, { hoehe: 0, groesse: 0.9 }); if (t > wz("elf", 2) - 0.3) karte("11 JAHRE ALT", "11 YEARS OLD", "gelb");
  kamera.fahrt(q, VS(-2.0, 3.8, 15.5), VS(-1.4, 3.6, 14.2), VS(6.4, 2.2, 4.8), VS(6.4, 2.1, 4.6), 56); tagLicht(); wisch(t, 2); });
// 3 Papa: „Gib mir sofort mein Auto zurück!“ (Nahaufnahme, zeigt aufs Auto)
const PAPA_A = VS(9.0, 0.3, 1.6);
sh(E[3] + 0.06, (t, q) => { vorstadt(); AUTO.visible = true; AUTO.position.copy(AUTO_P); AUTO.rotation.set(0, 0, 0);
  stellen(papa, PAPA_A, zu(PAPA_A, ICH_AUTO), { ges: redet(t, "ernst"), armL: 0.3, armR: 1.0 + 0.1 * Math.sin(t * 6), armRz: 0.25 });
  stellen(ich, ICH_AUTO, zu(ICH_AUTO, PAPA_A), { ges: "lachen", armR: 2.6, armRz: -0.1, armL: 0.35 }); inHand(KEY, ich, true, 0.05);
  const k = kopfZiel(papa, -0.6); kamera.fahrt(q, VS(11.8, 4.0, 8.8), VS(11.4, 3.9, 8.2), k, k, 52); tagLicht(); wisch(t, 3); });
// 4 Aber keiner weiß, was passiert, wenn du einen Menschen festhältst: Dorf, ein Fremder geht vorbei, goldenes „?“ über ihm, ich starre auf seine Hand
const FREMD = DP(34.4, 0.28, 12.2);
sh(E[4] + 0.06, (t, q) => { tag(); const ph = (t - Z[4]) * 2.4;
  stellen(fremder, FREMD.clone().add(V(-0.9 * (t - Z[4]), 0, 0)), -Math.PI / 2, { lauf: 1, phase: ph, ges: "froh" }); if (t > wz("menschen", 4) - 0.4) Al.kopfzahl(fremder, "?", { farbe: GOLD, groesse: 1.1, hoehe: 2.4 });
  stellen(ich, ICH_H, zu(ICH_H, FREMD), { ges: "staunen", armL: 0.35, armR: 0.35 });
  kamera.fahrt(q, HK, DP(36.9, 4.0, 22.4), DP(35.6, 3.2, 12.8), DP(35.2, 3.2, 12.6), 62); tagLicht(); Z_.vignette = 0.45; wisch(t, 4); });
// 5 Opa hält sich zehn Sekunden am Gartenzaun fest: Opa im Vorgarten, Hand auf der Zaunlatte, Zähler 1 … 10
const opaAmZaun = (ges) => { stellen(opa, OPA_ZAUN, -Math.PI / 2, { ges, armR: 0.75, armL: 0.35 }); const h = Fg.handPos(opa, true); opa.position.x += (ZAUN_X + 0.35) - h.x; opa.updateMatrixWorld(true); };
sh(E[5] + 0.06, (t, q) => { vorstadt(); opaAmZaun(t > E[5] - 0.5 ? "lachen" : "ernst"); const tz = wz("zehn", 5);
  if (t > tz - 0.2) sek(t, tz - 0.2, E[5] - 0.3);
  const k = kopfZiel(opa, -1.2); kamera.fahrt(q, VS(5.4, 3.4, 6.6), VS(6.0, 3.3, 5.8), k, k, 50); tagLicht(); wisch(t, 5); });
// 6 Jetzt gehört ihm unser ganzes Haus: Totale aufs Haus, „OPA“ in Gold über dem Dach
sh(E[6] + 0.06, (t, q) => { vorstadt(); opaAmZaun("lachen"); AUTO.visible = true; AUTO.position.copy(AUTO_P); AUTO.rotation.set(0, 0, 0);
  if (t > wz("haus", 6) - 0.4) { schild(VS(17.5, 8.0, 2.5), "OPA", "GRANDPA", GOLD, { hoehe: 0, groesse: 2.6 }); karte("HAUS = OPAS", "HOUSE = GRANDPA'S", "gelb"); }
  kamera.fahrt(q, VS(-4.0, 6.0, 20.0), VS(-3.2, 6.4, 18.0), VS(18, 6.0, 2), VS(18, 6.4, 2), 58); tagLicht(); wisch(t, 6); });
// 7 Opa: „Ab heute zahlt ihr Miete. Hundert Euro am Tag!“ (Nahaufnahme am Zaun, Zeigefinger hoch)
sh(E[7] + 0.06, (t, q) => { vorstadt(); stellen(opa, OPA_ZAUN, -Math.PI / 2 + 0.25, { ges: redet(t, "lachen"), armR: 2.4, armRz: -0.2, armL: 0.35 });
  if (t > wz("miete", 7) - 0.3) karte("MIETE: 100 € / TAG", "RENT: $100 / DAY", "rot");
  const k = kopfZiel(opa, -0.2); kamera.fahrt(q, VS(6.6, 3.8, 4.6), VS(7.4, 3.7, 4.0), k, k, 46); tagLicht(); wisch(t, 7); });
// 8 Mama hält den Kühlschrank fest – jeder Joghurt kostet jetzt fünf Euro (Preisschild an der Tür)
const MAMA_K = loc(R_K, 4.6, 0, -2.55);
sh(E[8] + 0.06, (t, q) => { kueche(); stellen(mama, MAMA_K, -0.12, { ges: t > wz("joghurt", 8) ? "lachen" : "ernst", armL: 0.45, armLz: 1.05, armR: 0.45, armRz: -1.05 });
  PREIS.visible = t > wz("joghurt", 8) - 0.3; if (t > wz("fünf", 8) - 0.3) karte("JOGHURT: 5 €", "YOGURT: $5", "rot");
  kamera.fahrt(q, loc(R_K, -1.6, 4.6, 4.6), loc(R_K, -1.2, 4.5, 4.2), loc(R_K, 3.4, 3.4, -2.8), loc(R_K, 3.4, 3.4, -2.8), 58); innen(); wisch(t, 8); });
// 9 300 Leute halten gleichzeitig einen Bus fest: Platz am Tag, Bus in der Mitte, Menge rundherum mit Armen hoch
sh(E[9] + 0.06, (t, q) => { tag(); BUS.visible = true; BUS.position.copy(BUS_P); BUS.rotation.set(0, 0, 0);
  Z_.menge = { dx: BUS_P.x, dz: BUS_P.z, armeHoch: () => 1, huepf: (i) => 0.06 * Math.max(0, Math.sin(t * 5 + i)), ohne: (x, z) => Math.abs(x - BUS_P.x) < 3.6 && Math.abs(z - BUS_P.z) < 9.4 };
  if (t > wz("dreihundert", 9) - 0.3) karte("300", "300", "gelb");
  kamera.fahrt(q, V(BUS_P.x + 26, 11, 24), V(BUS_P.x + 23, 10, 21), V(BUS_P.x, 2.4, 0), V(BUS_P.x, 2.6, 0), 58); tagLicht(); wisch(t, 9); });
// 10 Im Fernsehen: Mann umarmt den Eiffelturm – Paris gehört ihm (Opa staunt vor dem Fernseher)
sh(E[10] + 0.06, (t, q) => { stube(); TV(); const op = loc(R_S, 2.8, 0.07, -0.2); stellen(opa, op, zu(op, loc(R_S, 6.5, 0, 1)), { ges: "staunen", armL: 0.35, armR: 0.35 });
  if (t > wz("paris", 10) - 0.3) karte("PARIS = 1 MANN", "PARIS = 1 MAN", "gelb");
  kamera.fahrt(q, loc(R_S, -3.8, 5.6, 4.4), loc(R_S, -3.2, 5.4, 4.0), loc(R_S, 4.2, 3.0, 0.6), loc(R_S, 4.4, 3.0, 0.6), 64); innen(0.7); wisch(t, 10); });
// 11 Dann will Opa mir einen Zaubertrick zeigen: Stube, Opa grinst verschmitzt, ich neugierig
const OPA_ST = loc(R_S, 0.4, 0, 2.0), ICH_ST = loc(R_S, 0.4, 0, 3.8), KAM_ST = loc(R_S, 6.3, 4.6, 3.0), RY_L = Math.PI / 2 - 0.35, RY_R = Math.PI / 2 + 0.35;
sh(E[11] + 0.06, (t, q) => { stube(); stellen(opa, OPA_ST, RY_L, { ges: "idee", armL: 0.35, armR: 0.35 }); stellen(ich, ICH_ST, RY_R, { ges: "froh", armL: 0.35, armR: 0.35 });
  if (t > wz("zaubertrick", 11) - 0.3) Al.kopfzahl(opa, "?", { farbe: GOLD, groesse: 0.8, hoehe: 2.0 });
  kamera.fahrt(q, KAM_ST, KAM_ST.clone().add(V(-0.3, -0.1, 0)), loc(R_S, 0.2, 3.0, 2.9), loc(R_S, 0.2, 3.0, 2.9), 58); innen(); wisch(t, 11); });
// 12 Opa: „Gib mir mal deine Hand.“ (Nahaufnahme, Hand ausgestreckt)
sh(E[12] + 0.06, (t, q) => { stube(); stellen(opa, OPA_ST, RY_L, { ges: redet(t, "lachen"), armL: 1.2, armR: 0.35 }); stellen(ich, ICH_ST, RY_R, { ges: "froh", armL: 0.35, armR: 0.35 });
  const k = kopfZiel(opa, -0.9); kamera.fahrt(q, k.clone().add(V(5.2, 0.5, 1.4)), k.clone().add(V(4.8, 0.45, 1.3)), k, k, 50); innen(); wisch(t, 12); });
// 13 Zehn Sekunden – jetzt gehöre ich Opa: Hand in Hand, Zähler bis 10, über mir „OPAS“
const haendeOpaIch = (gesO, gesI) => { stellen(opa, OPA_ST, RY_L, { ges: gesO, armL: 0.9, armR: 0.35 }); stellen(ich, ICH_ST, RY_R, { ges: gesI, armL: 0.35, armR: 1.0 });
  return handInHand(opa, false, ich, true); };
sh(E[13] + 0.06, (t, q) => { stube(); const tg = wz("gehöre", 13); haendeOpaIch("lachen", t > tg ? "angst" : "staunen");
  if (t < tg) sek(t, Z[13], tg - 0.2); else { schild(ich, "OPAS", "GRANDPA'S", ROT, { hoehe: 2.3 }); karte("ICH = OPAS", "ME = GRANDPA'S", "rot"); }
  kamera.fahrt(q, KAM_ST, KAM_ST.clone().add(V(-0.6, -0.2, 0)), loc(R_S, 0.2, 2.8, 3.6), loc(R_S, 0.2, 2.8, 3.6), 64); innen(); wisch(t, 13); });
// 14 Ich muss ihm jeden Abend die Füße massieren: Opa im Sessel (Abendlicht), ich beuge mich zu seinen Füßen
sh(E[14] + 0.06, (t, q) => { stube("#ffc890", 6); opaSitzt("lachen", { kopfNeig: -0.1 }); const p = loc(R_S, -3.2, 0, 2.7);
  stellen(ich, p, zu(p, loc(R_S, -4.2, 0, 0.6)), { ges: "traurig", neig: 0.45, armL: 0.8 + 0.12 * Math.sin(t * 6), armR: 0.8 + 0.12 * Math.sin(t * 6 + 1.5) }); 
  if (t > wz("abend", 14) - 0.3) karte("JEDEN ABEND", "EVERY NIGHT", "rot");
  kamera.fahrt(q, loc(R_S, 1.6, 4.4, 1.6), loc(R_S, 1.2, 4.3, 1.5), loc(R_S, -4.2, 2.6, 1.0), loc(R_S, -4.2, 2.6, 1.0), 56); innen(0.5, "#ffc890"); wisch(t, 14); });
// 15 Doch dann schläft Opa im Sessel ein: Nacht, „Zzz“ über Opa, ich schleiche heran
sh(E[15] + 0.06, (t, q) => { stube("#b0b8f0", 6); opaSchlaeft(); if (t > wz("schläft", 15) - 0.3) Al.kopfzahl(opa, "Zzz", { farbe: "#a8c8ff", groesse: 0.8, hoehe: 2.3 });
  const p = loc(R_S, -2.6, 0, -1.2); stellen(ich, p.clone().add(V(-0.3 * kl((t - Z[15]) / 2), 0, 0.2 * kl((t - Z[15]) / 2))), zu(p, OPA_SESSEL), { ges: "idee", lauf: 0.4, phase: t * 3, armL: 0.35, armR: 0.35 });
  kamera.fahrt(q, loc(R_S, -0.6, 4.6, 5.0), loc(R_S, -0.9, 4.4, 4.6), loc(R_S, -4.4, 2.6, 1.4), loc(R_S, -4.4, 2.6, 1.4), 58); innen(0.6, "#b0b8f0"); Z_.vignette = 0.5; wisch(t, 15); });
// 16 Ich halte seine Hand – acht, neun, zehn! (Zähler grün)
const haendeSessel = (gesI, o = {}) => { opaSchlaeft(); opaSitzt("schlaf", { armL: 0.6, armR: 0.25, kopfNeig: 0.35 }); stellen(ich, loc(R_S, -4.4, 0, 2.7), Math.PI - 0.4, { ges: gesI, armL: 0.35, armR: 0.8, ...o }); return handInHand(opa, false, ich, true, 0.1); };
sh(E[16] + 0.06, (t, q) => { stube("#b0b8f0", 6); const h = haendeSessel(t > wz("zehn", 16) ? "lachen" : "kneifen"); Al.kopfzahl(opa, "Zzz", { farbe: "#a8c8ff", groesse: 0.7, hoehe: 2.3 });
  const ta = wz("acht", 16); if (t > ta - 0.2) { const n = t < wz("neun", 16) - 0.1 ? 8 : t < wz("zehn", 16) - 0.1 ? 9 : 10; karte(n + " SEK.", n + " SEC", n === 10 ? "gruen" : "gelb"); }
  kamera.fahrt(q, loc(R_S, 0.4, 4.3, 3.6), loc(R_S, 0.0, 4.2, 3.4), loc(R_S, -4.6, 2.5, 1.9), loc(R_S, -4.6, 2.5, 1.9), 60); innen(0.6, "#b0b8f0"); Z_.vignette = 0.45; wisch(t, 16); });
// 17 Jetzt gehört Opa mir – und alles, was Opa gehört! (Opa schläft, über ihm „MEINS“, ich jubele, Konfetti)
sh(E[17] + 0.06, (t, q) => { stube("#ffe0b0", 8); opaSchlaeft(); const p = loc(R_S, -1.3, 0, 1.4); const tm = wz("mir", 17);
  stellen(ich, p, zu(p, loc(R_S, 0.6, 0, 5.4)), { ges: "lachen", armL: 2.6, armR: 2.6, huepf: 0.15 * Math.abs(Math.sin(t * 7)) });
  if (t > tm - 0.3) { schild(opa, "MEINS", "MINE", GRUEN, { hoehe: 2.3 }); }
  Rq.konfettiW.position.copy(loc(R_S, -3.0, -19.5, 1.0)); Rq.konfettiW.scale.set(0.42, 0.3, 0.42); Rq.konfettiSetzen(t, t > tm);
  kamera.fahrt(q, loc(R_S, 0.8, 4.6, 5.6), loc(R_S, 0.4, 4.4, 5.3), loc(R_S, -3.6, 3.4, 0.8), loc(R_S, -3.6, 3.4, 0.8), 64); innen(0.7); wisch(t, 17); });
// 18 Das Haus und Opas geheimes Sparbuch: zwei Millionen Euro – Geld regnet in der Stube, Zähler 0 → 2.000.000 €
sh(E[18] + 0.06, (t, q) => { stube("#ffe0b0", 8); opaSchlaeft(); const p = loc(R_S, -2.0, 0, 2.6); const tm = wz("millionen", 18), ts = wz("sparbuch", 18);
  stellen(ich, p, zu(p, loc(R_S, 0.8, 0, 5.4)), { ges: t > tm ? "lachen" : "staunen", armL: 2.4, armR: 2.4, huepf: t > tm ? 0.12 * Math.abs(Math.sin(t * 7)) : 0 });
  if (t < ts - 0.2) { karte("HAUS = MEINS", "HOUSE = MINE", "gruen"); }
  else { Al.geldSetzen(t, true, { x: p.x, y: 6.2, z: p.z, t0: ts - 0.2, kraft: 1.4, n: 60 }); geld(B.zaehlen(t, ts - 0.1, tm + 0.4, 0, 2000000)); if (t > tm) plus("+" + betrag(2000000), tm); }
  const k = kopfZiel(ich, -0.3); kamera.fahrt(q, k.clone().add(V(2.2, 1.0, 3.6)), k.clone().add(V(1.8, 0.9, 3.0)), k, k, 58); innen(0.7); wisch(t, 18); });
// 19 Nur Mama hält seit neun Sekunden meine Hand: Mama steht neben mir, Hand in Hand, roter Zähler „9 SEK.“
const MAMA_ST = loc(R_S, 0.4, 0, 2.0), ICH_M = loc(R_S, 0.4, 0, 3.8);
const haendeMama = (gesM, gesI) => { stellen(mama, MAMA_ST, RY_L, { ges: gesM, armL: 0.8, armR: 0.35 }); stellen(ich, ICH_M, RY_R, { ges: gesI, armL: 0.35, armR: 1.0 }); return handInHand(mama, false, ich, true); };
sh(E[19] + 0.06, (t, q) => { stube("#ffe0b0", 8); const tn = wz("neun", 19); haendeMama("froh", t > tn ? "angst" : "lachen");
  if (t > tn - 0.3) karte("9 SEK.", "9 SEC", "rot");
  kamera.fahrt(q, KAM_ST, KAM_ST.clone().add(V(-0.3, -0.1, 0)), loc(R_S, 0.2, 3.0, 3.6), loc(R_S, 0.2, 3.1, 3.6), 64); innen(0.7); wisch(t, 19); });
// 20 Mama: „Und wem gehörst du jetzt?“ (Nahaufnahme, verschmitzt; Zähler springt auf 10, über mir „MAMAS“)
sh(DAUER + 1, (t, q) => { stube("#ffe0b0", 8); haendeMama(redet(t, "lachen"), "angst"); const tj = wz("jetzt", 20);
  if (t > tj) { karte("10 SEK.", "10 SEC", "rot"); schild(ich, "MAMAS", "MOM'S", ROT, { hoehe: 2.3 }); } else karte("9 SEK.", "9 SEC", "rot");
  const k = kopfZiel(mama, -0.9); kamera.fahrt(q, k.clone().add(V(5.2, 0.5, -1.6)), k.clone().add(V(4.8, 0.45, -1.5)), k, k, 50); innen(0.7); wisch(t, 20); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [EIS, KEY, AUTO, BUS, tvBild, PREIS].forEach(o => o.visible = false);
  Rq.konfettiW.position.set(0, 0, 0); Rq.konfettiW.scale.set(1, 1, 1); Rq.konfettiSetzen(t, false); } });
