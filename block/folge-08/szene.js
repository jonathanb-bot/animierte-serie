// Folge 08 „Mitternacht“ – eigenständige Folge (#45, #47, #48): In meiner Stadt wird alles, was du um Mitternacht sagst, eine Stunde lang wahr.
// Offene Frage: Was hat Opa im Schlaf gesagt? Eskalation: ich (eine Million Euro im Zimmer) → Mama (Pool im Vorgarten) / Papa (roter
// Sportwagen) → ganze Stadt (Torte so groß wie ein Haus, Hund so groß wie ein Hochhaus) → Präsident fliegt zum Mond, drei Milliarden
// Wünsche. Einsatz: um 1 Uhr ist alles weg – auch die Rakete, mit dem Präsidenten auf dem Mond. Twist: Opa murmelt „Ich wünschte, diese
// Stunde würde nie enden“ – die Uhr bleibt auf 00:59 stehen, alles bleibt. Zweiter Twist: Jetzt wird alles wahr, was irgendwer sagt –
// Mama: „Jetzt aber sofort ins Bett!“ – Zack, ich liege schlafend im Bett. Gute Nacht.
// Neue Elemente (Bibliothek): Al.geldBoden (Geldscheine liegen flach im Zimmer, flackerfrei gestaffelt), Al.uhrTafel (große Uhr auf der Videowand),
// Riesen-Objekte (Hund ×14, Torte ×5) auf freiem Pflaster, Präsident auf dem Mond (WELTALL).
// Realistisch (#46/#49): alles steht auf dem Boden, Menge nie in Torte/Hund/Rakete/Obelisk, Pool im freigeräumten Vorgarten.
import * as B from "../folge.js";
import * as O from "../objekte.js";
const { V, sh, licht, kamera, blick, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
// Englische Fassung: deutsche Stichwörter → englische Wörter derselben Zeile
const EN = { mitternacht: "midnight", opa: "grandpa", eins: "one", zwei: "two", stunde: "hour", wünschte: "wish", million: "million", zack: "boom", pool: "pool", sportwagen: "car", tür: "door",
  stadt: "town", torte: "cake", hund: "dog", mond: "moon", los: "off", uhr: "o'clock", rakete: "rocket", minute: "minute", murmelt: "mumbles",
  stehen: "stops", riesenhund: "dog", geld: "money", wahr: "true", bett: "bed", nacht: "night" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ein = (t, t0, d = 0.3) => B.ease((t - t0) / d);
const pop = (t, t0, d = 0.28) => { const u = kl((t - t0) / d); return u <= 0 ? 0.0001 : (u >= 1 ? 1 : B.ease(u) * (1 + 0.12 * Math.sin(u * Math.PI))); };

const S = { struktur: true };
const ich = Fg.figur({ haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", haare: "#5a3418", frisur: "strubbel", kapuze: true, skala: 0.78, schuhe: "#e8e8e8", ...S });
const mama = Fg.figur({ haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } });
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const opa = Fg.figur({ haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S });
const praesident = Fg.figur({ haut: "#e8c0a0", hemd: "#f4f4f4", jacke: "#1e2436", hose: "#1e2436", haare: "#c8c8c8", frisur: "kurz", skala: 1.1, ...S });
const baecker = Fg.figur({ haut: "#f2cfa8", hemd: "#f6f6f2", hose: "#3a3a48", haare: "#3a2414", frisur: "kurz", muetze: "#f6f6f2", skala: 1.05, ...S });
const nachbar = Fg.figur({ haut: "#c88a5a", hemd: "#5a8a3a", hose: "#3a3a48", haare: "#2a1a10", frisur: "kurz", skala: 1.05, ...S, muster: { hemd: "streifen" } });
const ALLE_F = [ich, mama, papa, opa, praesident, baecker, nachbar];

const tag0 = () => { Wt.hemi.intensity = 0.55; Wt.hemi.color.set("#7a8ad0"); Wt.hemi.groundColor.set("#3a3040"); };
const nachtLicht = (st = 0.9) => licht(st, "#b8c4ff", 0.7, "#8aa0ff");
const innen = (farbe = "#ffe8d0") => licht(0.7, farbe, 0.4, "#f0d0ff");
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = B.wisch(t, Z[i] - 0.06 + d); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;
const nahBei = (p, r) => (x, z) => Math.hypot(x - p.x, z - p.z) < r;
const kopfZiel = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
const GOLD = "#ffd23a", ROT = "#ff4a4a";
const UHR = (s) => ({ wert: s, einheit: "", farbe: "gelb" });

// ---- Orte ----
const R_S = Al.STUBE, A = Al.AULA, VS = (x, y, z) => Al.VORSTADT.pos(x, y, z - 24), WA = Al.WELTALL;
const loc = (R, x, y, z) => V(R.g.position.x + x, y, R.g.position.z + z);
const zm = Rq.zimmer; const ZI = (x, y, z) => { zm.updateMatrixWorld(true); return V(x, y, z).applyMatrix4(zm.matrixWorld); };
const ZF = (q, a0, a1, z0, z1 = z0, fov = 50) => kamera.fahrt(q, ZI(...a0), ZI(...a1), ZI(...z0), ZI(...z1), fov);
const zimmerNacht = (st = 5) => { Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAn; Rq.ZIMMER.licht.intensity = st; Rq.ZIMMER.licht.color.set("#ffc890"); Wt.hemi.intensity = 0.5; Wt.hemi.color.set("#5a6ab0"); };
const OPA_SESSEL = loc(R_S, -5.25, 0.3, 0.5);
const stubeNacht = () => { Al.raumlicht(R_S, 7, "#ffd8b0"); };
const opaSchlaeft = (ges = "schlaf") => stellen(opa, OPA_SESSEL, Math.PI / 2, { sitz: 1, ges, armL: 0.25, armR: 0.25, kopfNeig: 0.35 });

// ---- Requisiten ----
// Geld liegt flach im Zimmer (jeder Schein eigene Höhe → kein Z-Kampf, kein Flackern). Nicht auf Bett und Nachttisch.
const geldBoden = new B.THREE.InstancedMesh(new B.THREE.PlaneGeometry(0.9, 0.45).rotateX(-Math.PI / 2), Al.geldW.material, 220); geldBoden.frustumCulled = false; zm.add(geldBoden);
{ let s = 31; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; const m = new B.THREE.Matrix4(), q = new B.THREE.Quaternion(); let n = 0;
  while (n < 220) { const x = -5.3 + r() * 10.6, z = -5.3 + r() * 10.6; if (x > -4.6 && x < 0.2 && z > -1.4 && z < 4.8) continue; if (x > 0.1 && x < 2.3 && z > 3.4 && z < 5.4) continue;
    q.setFromAxisAngle(V(0, 1, 0), r() * Math.PI * 2); m.compose(V(x, 0.06 + n * 0.0035, z), q, V(1, 1, 1)); geldBoden.setMatrixAt(n++, m); } }
const hund = O.hund({ fell: "#c8864a", groesse: 1 }); Wt.scene.add(hund);
const HUND_P = V(0, 0, -34), HUND_S = 14;   // auf dem Platz (bei z −96 steht ein Hochhaus, #46), längs zur x-Achse
const torte = O.torte({ text: "", stufen: 3 }); Wt.scene.add(torte);
const TORTE_P = V(-30, 0, -34), TORTE_S = 5;
const rakete = O.rakete({ hoehe: 16 }); Wt.scene.add(rakete); const rampe = O.startrampe({}); Wt.scene.add(rampe);
const RAK_P = V(30, 0, 20);
const mondRakete = O.rakete({ hoehe: 16 }); Wt.scene.add(mondRakete);
const pool = O.pool({ breite: 3.6, laenge: 8 }); Wt.scene.add(pool);
const POOL_P = VS(14.6, 0.05, -3.6);
const auto = O.sportwagen({ farbe: "#e82a2a" }); Wt.scene.add(auto);
const AUTO_P = VS(3.6, 0.06, 4.5);
// Vorgarten frei räumen: Kübel/Bäume/Briefkästen, die im Pool stünden
const IM_POOL = Al.VORSTADT.g.children.filter(o => { const p = o.position; return p.x > 11.4 && p.x < 18 && p.z > -33.5 && p.z < -22.2 && !(o.geometry); });
// Große Uhr auf der Videowand (Platz): Leinwand vor dem Bildschirm
const uhrTafel = Al.leinwand(9.0, 6.0, { leuchtet: true, hell: 1.3, px: 900 }); Wt.scene.add(uhrTafel);
const WAND_P = V(0, 0, -44);
const uhr = (zeilen) => { Al.videowand.visible = true; Al.videowand.position.copy(WAND_P); Al.videowand.rotation.y = 0; uhrTafel.visible = true; uhrTafel.position.set(WAND_P.x, 14, WAND_P.z + 0.5);
  Al.schreibe(uhrTafel, zeilen, { bg: "#0c0c12", fg: "#ff3a2a", font: "700 300px 'DejaVu Sans Mono', monospace" }); };
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.85 }); Wt.scene.add(tvBild);
const TV = (zeilen, o = {}) => { R_S.tv.updateMatrixWorld(true); tvBild.position.copy(R_S.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R_S.tv.getWorldQuaternion(new B.THREE.Quaternion())); tvBild.visible = true;
  Al.schreibe(tvBild, zeilen, { bg: o.bg ?? "#c82a2a", fg: "#ffffff", font: o.font ?? "900 110px 'Inter Display', Inter, sans-serif" }); };
const pultSchild = Al.leinwand(2.2, 0.6, { px: 512 }); pultSchild.position.copy(A.pos(0, 4.1, -24.27)); Wt.scene.add(pultSchild);
Al.schreibe(pultSchild, [B.T({ de: "PRÄSIDENT", en: "PRESIDENT" })], { bg: "#1e2a5a", fg: "#ffd23a", font: "900 96px 'Inter Display', Inter, sans-serif" });

// Menge auf dem Platz (Nachtstadt) – nie im Obelisken, in Torte, Hund, Rakete oder Videowand (Issue #49)
const menge = (o = {}) => { Z_.menge = { huepf: o.huepf ?? (() => 0), armeHoch: o.armeHoch ?? (() => 0), ohne: (x, z) => Math.hypot(x, z) < 6.5 || (o.ohne ? o.ohne(x, z) : false) }; };
const riesen = (t, o = {}) => { hund.visible = o.hund ?? true; hund.position.copy(HUND_P); hund.rotation.set(0, o.hundRy ?? Math.PI / 2, 0); hund.scale.setScalar(HUND_S * (o.hundK ?? 1)); hund.userData.schwanz.rotation.z = 0.35 * Math.sin(t * 3);
  torte.visible = o.torte ?? true; torte.position.copy(TORTE_P); torte.rotation.set(0, 0.3, 0); torte.scale.setScalar(TORTE_S * (o.torteK ?? 1)); };
const ohneRiesen = (x, z) => nahBei(TORTE_P, 12)(x, z) || nahBei(HUND_P, 22)(x, z);

// 0 Hook: Platz um Mitternacht, ich vorn; hinter mir die Torte so groß wie ein Haus und der Hund so groß wie ein Hochhaus
const K0 = V(6.5, 1.5, 36);
sh(E[0] + 0.1, (t, q) => { tag0(); riesen(t); menge({ ohne: (x, z) => ohneRiesen(x, z) || z > 18, armeHoch: (i) => (i % 3 === 0 ? 1 : 0), huepf: (i) => 0.06 * Math.max(0, Math.sin(t * 4 + i)) });
  const p = V(4.2, 0, 28.5); stellen(ich, p, zu(p, K0), { ges: t > wz("mitternacht", 0) ? "staunen" : "froh", armL: 0.4, armR: 0.4 });
  Z_.zaehler = UHR(t > wz("stunde", 0) - 0.2 ? "00:00 → 01:00" : "00:00");
  kamera.fahrt(q, K0, V(6.0, 1.5, 34.6), V(-4, 14, -50), V(-3, 16, -56), 64); nachtLicht(); });
// 1 Opa schläft im Sessel, goldenes „?“ über dem Kopf (offene Frage)
sh(E[1] + 0.06, (t, q) => { stubeNacht(); opaSchlaeft(); if (t > wz("opa", 1) - 0.1) Al.kopfzahl(opa, "?", { farbe: GOLD, groesse: 1.0, hoehe: 2.3 });
  const k = kopfZiel(opa, -0.4); kamera.fahrt(q, loc(R_S, 1.6, 4.6, 4.2), loc(R_S, -0.6, 4.2, 2.6), k, k, 46); innen("#8a9ae8"); Z_.vignette = 0.55; wisch(t, 1); });
// 2 Drei, zwei, eins – Mitternacht: Wecker springt von 23:59 auf 00:00, ich hellwach neben dem Bett
const ichZimmer = (ges, o = {}, ry = zm.rotation.y + Math.PI + 0.5) => stellen(ich, ZI(1.4, 0, 1.6), ry, { ges, armL: 0.4, armR: 0.4, ...o });
sh(E[2] + 0.06, (t, q) => { zimmerNacht(3); const tm = wz("mitternacht", 2); Rq.weckerZeichnen(t > tm ? "00:00" : "23:59"); geldBoden.visible = false;
  const zahl = t < wz("zwei", 2) ? "3" : t < wz("eins", 2) ? "2" : t < tm ? "1" : "00:00"; Z_.zaehler = UHR(zahl); stellen(ich, ZI(2.7, 0, 2.3), zu(ZI(2.7, 0, 2.3), ZI(0.0, 0, -1.8)), { ges: t > tm ? "staunen" : "ernst", armL: 0.4, armR: 0.4 });
  ZF(q, [0.4, 3.3, -2.4], [0.6, 3.2, -1.9], [2.0, 2.4, 2.9], [2.0, 2.4, 3.0], 60); licht(0.5, "#a0b0ff", 0.6, "#8aa0ff"); Z_.vignette = 0.5; wisch(t, 2); });
// 3 Ich rufe: Ich will eine Million Euro! (Arme hoch, Nahaufnahme)
sh(E[3] + 0.06, (t, q) => { zimmerNacht(4); Rq.weckerZeichnen("00:00"); geldBoden.visible = false; ichZimmer(t > wz("million", 3) - 0.6 ? "schreien" : "idee", { armL: 2.6, armR: 2.6 });
  const k = kopfZiel(ich, -0.3); kamera.fahrt(q, ZI(-0.6, 2.8, -1.2), ZI(-0.2, 2.6, -0.6), k, k, 48); licht(0.6, "#a0b0ff", 0.6, "#8aa0ff"); Z_.zaehler = UHR("00:00"); wisch(t, 3); });
// 4 Zack: Geld regnet von der Decke, der Boden ist voller Scheine, Zähler bis 1.000.000 €
sh(E[4] + 0.06, (t, q) => { zimmerNacht(5); Rq.weckerZeichnen("00:00"); const tz = wz("zack", 4); geldBoden.visible = t > tz + 0.25;
  const c = ZI(0.6, 0, 0.2); Al.geldSetzen(t, t > tz, { x: c.x, y: c.y + 5.2, z: c.z, t0: tz, kraft: 1.8 });
  ichZimmer(t > tz ? "lachen" : "staunen", { armL: 2.4, armR: 2.4, huepf: t > tz ? 0.12 * Math.abs(Math.sin(t * 7)) : 0 });
  { const n = Math.round(B.zaehlen(t, tz, tz + 1.4, 0, 1000000)).toLocaleString(EN_ ? "en-US" : "de-DE"); Z_.zaehler = { wert: EN_ ? "$" + n : n + " €", einheit: "", farbe: "gruen" }; } if (t > tz) Z_.plus = { text: B.T({ de: "+1.000.000 €", en: "+$1,000,000" }), t0: tz };
  ZF(q, [-1.4, 4.6, -4.2], [-1.0, 4.4, -3.6], [1.2, 2.2, 1.8], [1.2, 2.4, 1.8], 58); licht(0.7, "#ffe0b0", 0.5, "#8aa0ff"); wisch(t, 4); });
// 5 Mama will einen Pool – Zack, im Vorgarten (Pool springt auf, Mama staunt)
const vorstadt = () => { Al.VORSTADT.nacht(true); tag0(); };
const MAMA_V = VS(13.4, 0.08, 4.2);
sh(E[5] + 0.06, (t, q) => { vorstadt(); const tz = wz("zack", 5); IM_POOL.forEach(o => o.visible = false); pool.visible = true; pool.position.copy(POOL_P); pool.rotation.set(0, 0, 0); pool.scale.setScalar(pop(t, tz));
  stellen(mama, MAMA_V, zu(MAMA_V, POOL_P), { ges: t > tz ? "staunen" : "froh", armL: t > tz ? 2.2 : 0.4, armR: t > tz ? 2.2 : 0.4 });
  kamera.fahrt(q, VS(3.0, 8.0, 9.0), VS(3.6, 7.6, 8.0), VS(14.0, 1.4, 2.4), VS(14.0, 1.3, 2.0), 60); nachtLicht(1.0); wisch(t, 5); });
// 6 Papa: „Und ich will einen roten Sportwagen!“ (am Gartentor, Pool hinter ihm)
const PAPA_V = VS(12.6, 0.08, 5.2);
sh(E[6] + 0.06, (t, q) => { vorstadt(); IM_POOL.forEach(o => o.visible = false); pool.visible = true; pool.position.copy(POOL_P); pool.scale.setScalar(1);
  stellen(papa, PAPA_V, zu(PAPA_V, VS(4, 0, 8)), { ges: Fg.mund(t), armL: 0.3, armR: 1.6 + 0.3 * Math.sin(t * 5), armRz: -0.3 });
  stellen(mama, MAMA_V.clone().add(V(1.6, 0, -1.2)), zu(MAMA_V, PAPA_V), { ges: "froh", armL: 0.3, armR: 0.3 });
  const k = kopfZiel(papa, -0.8); kamera.fahrt(q, VS(6.4, 3.4, 7.6), VS(7.2, 3.4, 7.2), k, k, 50); nachtLicht(1.0); wisch(t, 6); });
// 7 Zack: Der rote Sportwagen steht schon vor der Tür, Papa jubelt
sh(E[7] + 0.06, (t, q) => { vorstadt(); const tz = wz("zack", 7); IM_POOL.forEach(o => o.visible = false); pool.visible = true; pool.position.copy(POOL_P); pool.scale.setScalar(1);
  auto.visible = true; auto.position.copy(AUTO_P); auto.rotation.set(0, 0, 0); auto.scale.setScalar(pop(t, tz));
  stellen(papa, PAPA_V, zu(PAPA_V, AUTO_P), { ges: t > tz ? "lachen" : "staunen", armL: t > tz ? 2.5 : 0.5, armR: t > tz ? 2.5 : 0.5, huepf: t > tz ? 0.15 * Math.abs(Math.sin(t * 7)) : 0 });
  kamera.fahrt(q, VS(-3.5, 3.6, 14.5), VS(-3.0, 3.4, 13.0), VS(7.0, 1.4, 3.0), VS(7.0, 1.2, 2.6), 54); nachtLicht(1.0); wisch(t, 7); });
// 8 Aber dann hat die ganze Stadt gleichzeitig gerufen: Menge auf dem Platz, alle Arme hoch, „!“ über jedem Kopf
sh(E[8] + 0.1, (t, q) => { tag0(); menge({ armeHoch: () => 1, huepf: (i) => 0.1 * Math.max(0, Math.sin(t * 6 + i)) });
  if (t > wz("stadt", 8) - 0.2) Z_.mengeZahl = { text: () => "!", farbe: GOLD, groesse: 0.7 }; Z_.zaehler = UHR("00:00");
  kamera.fahrt(q, V(14, 13, 40), V(12, 11, 36), V(0, 2, 0), V(0, 3, -2), 60); nachtLicht(); wisch(t, 8); });
// 9 Der Bäcker will eine Torte, so groß wie ein Haus (Torte springt auf, Bäcker winzig davor)
const BAE_P = V(-26.5, 0, -18.5);
sh(E[9] + 0.06, (t, q) => { tag0(); const tt = wz("torte", 9); riesen(t, { hund: false, torteK: pop(t, tt, 0.35) });
  stellen(baecker, BAE_P, zu(BAE_P, V(-18, 0, 6)), { ges: t > tt ? "lachen" : "reden", armL: t > tt ? 2.4 : 0.5, armR: t > tt ? 2.4 : 1.4 });
  kamera.fahrt(q, V(-17, 2.4, 6), V(-18, 2.6, 3.5), V(-28, 6, -30), V(-29, 8, -32), 58); nachtLicht(); wisch(t, 9); });
// 10 Mein Nachbar will einen Hund, so groß wie ein Hochhaus (tiefe Kamera, Nachbar winzig vor der Pfote)
const NB_P = V(20, 0, -21);
sh(E[10] + 0.06, (t, q) => { tag0(); const th = wz("hund", 10); riesen(t, { torte: false, hundK: pop(t, th, 0.4) });
  stellen(nachbar, NB_P, zu(NB_P, HUND_P), { ges: t > th ? "staunen" : "froh", armL: t > th ? 2.0 : 0.4, armR: t > th ? 2.0 : 0.4 });
  kamera.fahrt(q, V(31, 1.6, -4), V(30, 1.5, -6), V(14, 16, -34), V(13, 20, -34), 64); nachtLicht(); wisch(t, 10); });
// 11 Der Präsident ruft live im Fernsehen: „Ich will auf den Mond!“ (Aula als Pressekonferenz, Banner LIVE)
const praes = (t, ges) => { Al.raumlicht(A, 30); A.kinder(0); pultSchild.visible = true; Al.schreibe(A.banner, [B.T({ de: "LIVE", en: "LIVE" })], { bg: "#c82a2a", fg: "#ffffff", font: "900 220px 'Inter Display', Inter, sans-serif" });
  stellen(praesident, A.pos(0, 2.2, -26.4), 0, { ges, armL: 0.45, armR: 2.5 + 0.2 * Math.sin(t * 6), armLz: 0.15, armRz: -0.2 }); };
sh(E[11] + 0.06, (t, q) => { praes(t, t > wz("mond", 11) - 0.8 ? "schreien" : Fg.mund(t)); const k = kopfZiel(praesident, -0.6);
  kamera.fahrt(q, A.pos(1.8, 5.6, -16.5), A.pos(1.0, 5.4, -19.0), k, k, 46); licht(0.8, "#fff4e4", 0.5, "#e0e8ff"); wisch(t, 11); });
// 12 Zehn Sekunden später fliegt seine Rakete los (Countdown oben, Rauch, Menge schaut vom Platz)
sh(E[12] + 0.06, (t, q) => { tag0(); const tl = wz("los", 12); const h = Math.max(0, t - tl); rampe.visible = true; rampe.position.copy(RAK_P);
  rakete.visible = true; rakete.position.set(RAK_P.x, 1.6 * h * h + 0.0, RAK_P.z); if (rakete.userData.flamme) { rakete.userData.flamme.visible = t > tl - 0.3; rakete.userData.flamme.scale.setScalar(0.8 + 0.25 * Math.sin(t * 9) ** 2); }
  Al.rauch(t, t > tl - 0.4, { x: RAK_P.x, y: 0.5, z: RAK_P.z, t0: tl - 0.4, staerke: 1.6 });
  menge({ ohne: (x, z) => nahBei(RAK_P, 10)(x, z) || z > 34, huepf: (i) => (t > tl ? 0.08 * Math.max(0, Math.sin(t * 6 + i)) : 0), armeHoch: (i) => (t > tl && i % 2 ? 1 : 0) });
  Z_.zaehler = UHR(t < tl ? String(Math.max(1, Math.ceil(10 - 10 * kl((t - Z[12]) / (tl - Z[12]))))) + " s" : "0 s");
  const yk = Math.min(40, 1.6 * h * h); kamera.fahrt(q, V(8, 4.0, 58), V(9, 4.5, 56), V(30, 9 + yk, 20), V(30, 11 + yk, 20), 58); nachtLicht(); wisch(t, 12); });
// 13 Doch um 1 Uhr verschwindet alles wieder: Eilmeldung im Fernseher, Zähler drei Milliarden Wünsche, dann „um 1:00 ist alles weg“
sh(E[13] + 0.06, (t, q) => { stubeNacht(); opaSchlaeft(); const tu = wz("uhr", 13) - 0.4;
  if (t < tu) TV([B.T({ de: "EILMELDUNG", en: "BREAKING NEWS" }), B.T({ de: "3 MILLIARDEN WÜNSCHE", en: "3 BILLION WISHES" })]);
  else TV([B.T({ de: "UM 01:00 UHR", en: "AT 1:00 AM" }), B.T({ de: "IST ALLES WEG", en: "IT'S ALL GONE" })], { bg: "#1a1a1a" });
  Z_.zaehler = { wert: (Math.round(B.zaehlen(t, Z[13] - 0.3, tu, 0, 3e9) / 1e6) * 1e6).toLocaleString(EN_ ? "en-US" : "de-DE"), einheit: "", farbe: t < tu ? "gelb" : "rot" };
  kamera.fahrt(q, loc(R_S, -2.6, 3.3, 1.0), loc(R_S, -2.0, 3.3, 1.0), loc(R_S, 6.8, 3.2, 1), loc(R_S, 6.8, 3.2, 1), 46); innen("#8a9ae8"); wisch(t, 13); });
// 14 Auch die Rakete – mit dem Präsidenten auf dem Mond (Weltall, Erde unten)
const MOND = WA.pos(-120, 110, -160), MR = 40;
const aufMond = (wx, wz2) => { const d = V(wx, 0, wz2); const n = V(d.x, Math.sqrt(Math.max(0, MR * MR - d.x * d.x - d.z * d.z)), d.z); return MOND.clone().add(n); };
const PM = aufMond(4, 30);
sh(E[14] + 0.06, (t, q) => { WA.an(true); const tm = wz("mond", 14); mondRakete.visible = true; mondRakete.position.copy(aufMond(10, 28)); mondRakete.position.y -= 0.3; mondRakete.rotation.set(0, 0, -0.12);
  const kam = PM.clone().add(V(-6, 3.2, 14)); stellen(praesident, PM, zu(PM, kam), { ges: t > tm - 0.5 ? "staunen" : "froh", armL: 0.4, armR: 2.6 + 0.3 * Math.sin(t * 6) });
  const k = PM.clone().add(V(2, 3.2, 0)); kamera.fahrt(q, kam, PM.clone().add(V(-5, 3.0, 12)), k, k, 52); licht(1.2, "#ffffff", 0.8, "#a0c0ff"); wisch(t, 14); });
// 15 Noch eine Minute – alle starren auf die große Uhr (00:59) auf dem Platz
sh(E[15] + 0.06, (t, q) => { tag0(); uhr(["00:59"]); menge({ ohne: (x, z) => z < WAND_P.z + 6 });
  Z_.zaehler = UHR("00:59"); kamera.fahrt(q, V(4, 3.0, 34), V(3, 3.2, 30), V(0, 11, -44), V(0, 13, -44), 58); nachtLicht(); wisch(t, 15); });
// 16 Nur mein Opa schläft im Sessel und murmelt etwas (langsame Fahrt auf ihn zu)
sh(E[16] + 0.06, (t, q) => { stubeNacht(); opaSchlaeft(Fg.mund(t) === "reden" && t > wz("murmelt", 16) ? "muede" : "schlaf"); tvBild.visible = false;
  const k = kopfZiel(opa, -0.6); kamera.fahrt(q, loc(R_S, 1.2, 3.6, 4.4), loc(R_S, -0.8, 3.4, 3.0), k, k, 50); innen("#8a9ae8"); Z_.vignette = 0.55; Z_.zaehler = UHR("00:59"); wisch(t, 16); });
// 17 Opa im Schlaf: „Ich wünschte, diese Stunde würde nie enden.“ (Nahaufnahme)
sh(E[17] + 0.06, (t, q) => { stubeNacht(); opaSchlaeft(Fg.mund(t) === "reden" ? "muede" : "schlaf"); const k = kopfZiel(opa, -0.3);
  kamera.fahrt(q, loc(R_S, -2.6, 3.4, 2.6), loc(R_S, -3.0, 3.3, 2.0), k, k, 44); innen("#8a9ae8"); Z_.vignette = 0.6; Z_.zaehler = UHR("00:59"); wisch(t, 17); });
// 18 Die Uhr bleibt stehen – für immer 00:59 (Uhr vorn, Menge erstarrt)
sh(E[18] + 0.06, (t, q) => { tag0(); const ts = wz("stehen", 18); uhr(t < ts ? ["00:59"] : ["00:59", "∞"]); menge({ ohne: (x, z) => z < WAND_P.z + 6, armeHoch: (i) => (t > ts + 1.2 && i % 2 ? 1 : 0) });
  Z_.zaehler = UHR(t < ts ? "00:59" : "00:59 ∞"); kamera.fahrt(q, V(-3, 9, -14), V(-2, 10, -18), V(0, 13, -44), V(0, 14, -44), 50); nachtLicht(); wisch(t, 18); });
// 19 Das Geld bleibt (Zimmer). Der Pool bleibt (Mama im Pool). Der Riesenhund bleibt (wedelt).
sh(wz("pool", 19) - 0.2, (t, q) => { zimmerNacht(5); Rq.weckerZeichnen("00:59"); geldBoden.visible = true; ichZimmer("lachen", { armL: 2.4, armR: 2.4 });
  ZF(q, [-1.6, 4.2, -4.0], [-1.2, 4.0, -3.4], [1.2, 1.6, 1.8], [1.2, 1.6, 1.8], 60); licht(0.7, "#ffe0b0", 0.5, "#8aa0ff"); wisch(t, 19); });
sh(wz("riesenhund", 19) - 0.2, (t, q) => { vorstadt(); IM_POOL.forEach(o => o.visible = false); pool.visible = true; pool.position.copy(POOL_P); pool.scale.setScalar(1);
  stellen(mama, POOL_P.clone().add(V(-0.4, -0.2, -1.4)), zu(POOL_P, VS(3, 0, 6)), { ges: "lachen", armL: 2.4, armR: 2.4 });
  auto.visible = true; auto.position.copy(AUTO_P); auto.scale.setScalar(1);
  kamera.fahrt(q, VS(5.0, 5.4, 6.0), VS(5.6, 5.2, 5.0), VS(14.4, 1.0, -3.4), VS(14.4, 1.0, -3.4), 52); nachtLicht(1.0); wisch(t, 19, wz("pool", 19) - 0.2 - Z[19] + 0.06); });
sh(E[19] + 0.06, (t, q) => { tag0(); riesen(t, { torte: false, hundRy: Math.PI / 2 + 0.06 * Math.sin(t * 2) }); menge({ ohne: (x, z) => ohneRiesen(x, z) });
  kamera.fahrt(q, V(29, 2.0, -3), V(28, 2.2, -5), V(8, 17, -34), V(8, 19, -34), 66); nachtLicht(); wisch(t, 19, wz("riesenhund", 19) - 0.2 - Z[19] + 0.06); });
// 20 Und der Präsident bleibt für immer auf dem Mond (sitzt, winkt traurig, Erde im Hintergrund)
sh(E[20] + 0.06, (t, q) => { WA.an(true); mondRakete.visible = false; const p = aufMond(-2, 32); const kam = p.clone().add(V(4, 2.0, 11));
  stellen(praesident, p.clone().add(V(0, -0.15, 0)), zu(p, kam), { ges: "traurig", armL: 0.3, armR: 1.8 + 0.4 * Math.sin(t * 4) });   // steht (sitzend schwebte er, Endkontrolle #46)
  const k = p.clone().add(V(0, 2.6, 0)); kamera.fahrt(q, kam, p.clone().add(V(3.4, 2.2, 9.5)), k, k, 50); licht(1.2, "#ffffff", 0.8, "#a0c0ff"); wisch(t, 20); });
// 21 Aber jetzt wird für immer wahr, was irgendwer sagt: Mama kommt ins Zimmer, ich stehe im Geld
sh(E[21] + 0.06, (t, q) => { zimmerNacht(5); Rq.weckerZeichnen("00:59"); geldBoden.visible = true; ichZimmer(t > wz("wahr", 21) ? "schwitzen" : "froh");
  const u = kl((t - Z[21]) / (E[21] - Z[21])); mama.visible = true; mama.position.lerpVectors(ZI(3.8, 0, -4.0), ZI(2.6, 0, -1.4), u); mama.rotation.set(0, zm.rotation.y - 0.6, 0); Fg.pose(mama, { lauf: u < 1 ? 0.6 : 0, phase: t * 5, ges: "ernst" });
  ZF(q, [4.9, 4.0, 3.8], [4.7, 3.9, 3.4], [1.8, 2.2, -0.6], [1.8, 2.2, -0.8], 62); licht(0.7, "#ffe0b0", 0.5, "#8aa0ff"); Z_.zaehler = UHR("00:59 ∞"); wisch(t, 21); });
// 22 Mama: „Jetzt aber sofort ins Bett!“ (zeigt aufs Bett)
const MAMA_Z = () => ZI(2.6, 0, -1.4), MAMA_B = () => ZI(1.9, 0, 0.0);
sh(E[22] + 0.06, (t, q) => { zimmerNacht(5); Rq.weckerZeichnen("00:59"); geldBoden.visible = true; ichZimmer("schwitzen");
  stellen(mama, MAMA_Z(), zm.rotation.y - 0.6, { ges: Fg.mund(t) === "reden" ? "reden" : "ernst", armL: 0.3, armR: 1.7, armRz: 0.4 });
  const k = kopfZiel(mama, -0.6); ZF(q, [-0.4, 3.8, 2.6], [-0.2, 3.7, 2.2], [2.6, 2.6, -1.4], [2.6, 2.6, -1.4], 50); licht(0.7, "#ffe0b0", 0.5, "#8aa0ff"); wisch(t, 22); });
// 23 Zack – ich liege schlafend im Bett, Geld überall, Mama staunt. Gute Nacht.
const imBett = () => stellen(ich, ZI(-2.2, 2.35, 0.5), Math.PI / 4 + Math.PI, { liegen: 1, ges: "schlaf" });
sh(DAUER + 1, (t, q) => { const tz = wz("zack", 23); zimmerNacht(t > tz + 0.6 ? 2.5 : 5); Rq.weckerZeichnen("00:59"); geldBoden.visible = true;
  if (t < tz) ichZimmer("schwitzen"); else imBett();
  stellen(mama, MAMA_B(), zm.rotation.y + Math.PI / 2 + 0.3, { ges: t > tz ? "staunen" : "ernst", armL: 0.3, armR: t > tz ? 0.4 : 1.7, armRz: 0.4 });
  if (t < tz) ZF(q, [4.6, 4.2, 2.6], [4.8, 4.6, 2.8], [-0.4, 2.2, 1.6], [-0.4, 2.2, 1.6], 58); else { const hk = zm.worldToLocal(kopfZiel(ich)); ZF(q, [hk.x + 3.4, hk.y + 2.6, hk.z - 1.2], [hk.x + 3.8, hk.y + 3.0, hk.z - 1.4], [hk.x + 0.6, hk.y, hk.z], [hk.x + 0.6, hk.y, hk.z], 56); }; licht(t > tz + 0.6 ? 0.45 : 0.7, "#ffe0b0", 0.5, "#8aa0ff"); Z_.vignette = 0.5 + 0.15 * kl((t - tz) / 1.5); wisch(t, 23); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [hund, torte, rakete, rampe, mondRakete, pool, auto, uhrTafel, tvBild, pultSchild].forEach(o => o.visible = false);
  pool.scale.setScalar(1); auto.scale.setScalar(1); geldBoden.visible = false; IM_POOL.forEach(o => o.visible = true); Al.videowand.rotation.y = 0; } });
