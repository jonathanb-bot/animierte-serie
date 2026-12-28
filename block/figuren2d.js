// 2D-Figuren in der 3D-Welt (Jonathan 20.12.: „besondere Figuren, 2D in einer 3D-Welt“, Rundkopf-Stil, abgenommen als „ich“-Testbild
// block/stiltest/ich2d_cool.svg). Jede Figur ist eine gezeichnete Pappfigur (Leinwand), die sich immer zur Kamera dreht, mit:
//   großem runden Kopf (weich schattiert), dünnen Strich-Armen und -Beinen, Kleidung mit Verlauf, dicker dunkler Kontur,
//   Frisuren, Zubehör, ~30 Gesichtsausdrücken, Blinzeln, Blickrichtung, Handgesten, Comic-Symbolen.
// Gleiche Schnittstelle wie die Blockfiguren: Fg.figur(o) / Fg.pose(f, o) / Fg.handPos / Fg.kopfPos (Weiche in figuren.js).
// Einschalten pro Folge: ganz oben in szene.js `B.Fg.zweiD();` (vor dem Anlegen der Figuren) – dann sind alle Figuren und die Menge 2D.
//
// Zusätzliche Figuren-Optionen (o): kind (Kinder-Proportionen, sonst ab skala < 0.85), kurzeHose, kleid, schuhTyp ("hightop"),
//   kopfhoerer, jacke/weste (offen über dem Hemd), kapuze, krawatte, kragen, goldkette, brust ("◆" oder Text), schal, ranzen,
//   frisur: stachel | strubbel | kurz | zopf | dutt | lang | locken | glatze, bart, schnurrbart, brille, sonnenbrille,
//   kappe, muetze (Polizei), zylinder, krone, helm, stahlhelm (Soldat 1944), propeller, nikolaus, muster { hemd, hose: streifen | karo | punkte }.
//   punktAugen (schwarze Punktaugen ohne Weiß, Stil „Rick's Clips“), rock (mit kleid = Rockfarbe: Oberteil in hemd darüber) – beide 24.12.
// Zusätzliche Pose-Optionen: handL/handR ("offen" | "faust" | "zeigen" | "peace" | "daumen" | "tasche"), symbol ("!!" | "?" | "schweiss" |
//   "wut" | "zzz" | "herzen" | "sterne" | "idee" | "noten"), blickX/blickY (−1…1, Pupillen), mund ("reden" | "o" | …, überschreibt ges),
//   seite (−1…1 erzwingt die Drehung), blinzeln: false.
// NEUER LOOK (22.12., Schalter FIGURSTIL.neu, in Folgen B.neuerLook()): zusätzlich
//   zielR / zielL: Hand geht genau dorthin – "mund" | "kinn" | "stirn" | "wange" | "huefte" | "brust" oder THREE.Vector3 (Weltpunkt, z. B. Panzerwand);
//     Hände am Kopf werden VOR dem Gesicht gezeichnet. Finger auf den Mund: { zielR: "mund", handR: "zeigen" }.
//   spricht: true → Mund folgt den Wortzeiten der Stimme, Augen/Brauen behalten den Ausdruck `ges`; dazu Nicken auf betonten Wörtern.
//   Automatisch: Posen federn (ausholen, überschwingen), Atmen, Gewicht verlagern, Lider, Blicksprünge, Hals, Lichtkante, Schatten in Sonnenrichtung.
import { THREE, FIGURSTIL } from "./welt.js";
import * as Bw from "./bewegung.js";
import * as Zb from "./zubehoer2d.js";   // Körperformen, Hüte, Gegenstände (23.12.)
import { WESEN } from "./wesen2d.js";     // Tiere, Roboter, Fantasiewesen (23.12.)

export const U = 5.6 / 1000;                                    // Designeinheit → lokale Figureneinheit (Blockfigur = 5,6 hoch)
const BOX = { x0: -560, x1: 560, y0: -1300, y1: 80 }, BW = BOX.x1 - BOX.x0, BH = BOX.y1 - BOX.y0;
const INK = "#1d161b";
const col = (c) => new THREE.Color(c);
const hex = (c) => "#" + c.getHexString();
const mix = (a, b, q) => hex(col(a).lerp(col(b), q));
const dunkel = (c, f) => hex(col(c).multiplyScalar(f));

// ---------- Proportionen ----------
const PROP = {
  kind: { kr: 182, ky: -700, sy: -495, hy: -262, bw: 80, bwh: 88, arm: 225, lw: 13 },
  erw: { kr: 160, ky: -832, sy: -640, hy: -338, bw: 94, bwh: 98, arm: 292, lw: 14 },
};

const prop = (s) => (s.P ??= s.koerper || s.masse ? { ...(s.kind ? PROP.kind : PROP.erw), ...(Zb.KOERPER[s.koerper] ?? {}), ...(s.masse ?? {}) } : s.kind ? PROP.kind : PROP.erw);

// ---------- Gesichtsausdrücke ----------
// augen: offen | halb | weit | zu_froh | zu | kneif | herz | x | stern | spirale | traurig ; brauen: [hebenL, neigL, hebenR, neigR] (neig > 0 = böse)
// mund: laecheln | smirk | grinsen | lachen | o | klein_o | reden | flach | traurig | heulen | wellig | schrei | zaehne | zunge
export const GES = {
  froh: { augen: "offen", brauen: [4, -0.2, 4, -0.2], mund: "laecheln", wangen: 1 },
  lachen: { augen: "zu_froh", brauen: [14, -0.4, 14, -0.4], mund: "lachen", wangen: 1 },
  reden: { augen: "offen", brauen: [4, 0, 4, 0], mund: "reden", wangen: 0.6 },
  reden2: { augen: "offen", brauen: [6, 0, 6, 0], mund: "o", wangen: 0.6 },
  cool: { augen: ["offen", "halb"], brauen: [18, -0.5, -6, 0.1], mund: "smirk", wangen: 0.6 },
  grinsen: { augen: "offen", brauen: [12, -0.3, 12, -0.3], mund: "grinsen", wangen: 1 },
  zwinkern: { augen: ["offen", "zu_froh"], brauen: [12, -0.2, 2, 0.2], mund: "smirk", wangen: 0.8 },
  stolz: { augen: "zu_froh", brauen: [16, -0.3, 16, -0.3], mund: "smirk", wangen: 0.8, extra: ["glanz"] },
  begeistert: { augen: "stern", brauen: [20, -0.4, 20, -0.4], mund: "lachen", wangen: 1 },
  verliebt: { augen: "herz", brauen: [16, -0.3, 16, -0.3], mund: "laecheln", wangen: 1.4, extra: ["herzen"] },
  idee: { augen: "offen", pupille: 1.2, brauen: [22, -0.3, 22, -0.3], mund: "grinsen", wangen: 0.8, extra: ["idee"] },
  staunen: { augen: "weit", brauen: [26, -0.2, 26, -0.2], mund: "o", wangen: 0 },
  geschockt: { augen: "weit", pupille: 0.55, brauen: [30, -0.3, 30, -0.3], mund: "schrei", extra: ["!!"] },
  angst: { augen: "weit", pupille: 0.7, brauen: [18, -0.7, 18, -0.7], mund: "wellig", extra: ["schweiss"] },
  panik: { augen: "weit", pupille: 0.5, brauen: [24, -0.8, 24, -0.8], mund: "schrei", extra: ["schweiss", "schweiss2"] },
  schwitzen: { augen: "offen", brauen: [8, -0.6, 8, -0.6], mund: "wellig", extra: ["schweiss"] },
  peinlich: { augen: "offen", blickX: 0.7, brauen: [8, -0.6, 8, -0.6], mund: "wellig", wangen: 2, extra: ["schweiss"] },
  verwirrt: { augen: "offen", brauen: [24, -0.3, -4, 0.3], mund: "wellig", extra: ["?"] },
  nachdenken: { augen: "offen", blickX: 0.5, blickY: -0.8, brauen: [16, -0.2, 2, 0.2], mund: "flach_seite" },
  ernst: { augen: "halb", brauen: [-6, 0.35, -6, 0.35], mund: "flach" },
  wuetend: { augen: "offen", pupille: 0.75, brauen: [-10, 0.9, -10, 0.9], mund: "zaehne", extra: ["wut"] },
  schreien: { augen: "offen", pupille: 0.7, brauen: [-8, 0.8, -8, 0.8], mund: "schrei" },
  schadenfroh: { augen: "halb", brauen: [-2, 0.6, -2, 0.6], mund: "grinsen" },
  traurig: { augen: "traurig", brauen: [10, -0.7, 10, -0.7], mund: "traurig" },
  weinen: { augen: "zu", brauen: [12, -0.8, 12, -0.8], mund: "heulen", extra: ["traenen"] },
  kneifen: { augen: "kneif", brauen: [-6, 0.6, -6, 0.6], mund: "zaehne" },
  ekel: { augen: "halb", brauen: [-4, 0.5, 6, -0.2], mund: "zunge" },
  muede: { augen: "halb", schwer: 1, brauen: [0, 0, 0, 0], mund: "flach", extra: ["ringe"] },
  schlaf: { augen: "zu", brauen: [2, 0, 2, 0], mund: "klein_o", extra: ["zzz"] },
  schwindelig: { augen: "spirale", brauen: [10, -0.4, 10, -0.4], mund: "wellig", extra: ["sterne"] },
  ko: { augen: "x", brauen: [6, -0.3, 6, -0.3], mund: "zunge", extra: ["sterne"] },
  gierig: { augen: "stern", brauen: [10, 0.3, 10, 0.3], mund: "grinsen", extra: ["glanz"] },
  // 22.12. (b22–b24): fehlten bisher, die Figur lächelte dann einfach
  genervt: { augen: "halb", blickX: 0.6, blickY: -0.5, brauen: [2, 0.15, -8, 0.3], mund: "flach_seite" },
  skeptisch: { augen: ["halb", "offen"], brauen: [-8, 0.35, 20, -0.25], mund: "flach_seite" },
  frech: { augen: "halb", brauen: [16, -0.4, -4, 0.35], mund: "smirk", wangen: 0.8 },
  geheimnis: { augen: "offen", blickX: 0.6, brauen: [18, -0.3, 6, 0.1], mund: "smirk", wangen: 0.5 },
  nachdenklich: { augen: "offen", blickX: -0.5, blickY: -0.6, brauen: [12, -0.4, 4, 0.1], mund: "flach_seite" },
  nervoes: { augen: "offen", pupille: 0.8, brauen: [14, -0.7, 14, -0.7], mund: "wellig", extra: ["schweiss"] },
  anstrengung: { augen: "kneif", brauen: [-4, 0.5, -4, 0.5], mund: "zaehne", wangen: 1.4, extra: ["schweiss"] },
  liebevoll: { augen: "zu_froh", brauen: [14, -0.6, 14, -0.6], mund: "laecheln", wangen: 1.4 },
};
const GES_FEHLT = new Set(), gesPruefen = (g) => { if (g && !GES[g] && !GES_FEHLT.has(g)) { GES_FEHLT.add(g); console.log("fehler: Gesichtsausdruck gibt es nicht: " + g); } };
export const AUSDRUECKE = Object.keys(GES);

// ---------- Frisuren (SVG-Pfade im Designraum des Kopfes: Mitte 350/300, Radius 182) ----------
const HAAR = {
  stachel: "M168 290 Q150 190 220 140 L200 80 L268 110 L272 30 L330 92 L372 10 L400 88 L470 36 L462 112 L540 104 L500 160 Q550 210 532 290 Q500 210 430 205 Q400 232 350 212 Q300 240 262 212 Q205 222 168 290 Z",
  strubbel: "M172 285 Q160 140 290 95 Q270 30 340 12 Q345 60 385 62 Q420 0 500 20 Q460 60 480 95 Q560 140 530 285 Q505 200 440 190 Q410 225 360 200 Q320 235 270 205 Q215 215 172 285 Z",
  kurz: "M174 282 Q166 150 300 116 Q430 96 506 168 Q540 220 528 282 Q500 212 430 196 Q380 186 332 212 Q298 172 248 202 Q204 218 174 282 Z",
  zopf: "M168 300 Q150 150 290 104 Q420 80 510 160 Q552 220 534 304 Q506 214 420 190 Q352 210 300 196 Q236 214 168 300 Z",
  dutt: "M172 292 Q160 150 296 110 Q428 92 508 166 Q544 222 530 292 Q500 214 424 198 Q360 214 306 200 Q236 214 172 292 Z",
  lang: "M168 300 Q150 150 290 104 Q420 80 510 160 Q552 220 534 304 Q506 214 420 190 Q352 210 300 196 Q236 214 168 300 Z",
  locken: "M176 290 Q150 240 180 200 Q170 150 220 130 Q230 80 290 90 Q320 40 370 66 Q420 40 456 90 Q510 92 516 140 Q560 170 540 220 Q560 260 528 296 Q500 220 440 210 Q400 236 350 214 Q300 236 260 212 Q206 222 176 290 Z",
};
const HINTEN = {   // Teile hinter dem Kopf
  zopf: "M500 170 Q640 150 628 300 Q620 400 560 450 Q590 340 520 270 Z",
  dutt: "M290 120 Q300 40 350 36 Q400 40 410 120 Z",
  lang: "M168 300 Q150 420 190 560 L250 540 Q230 420 240 300 Z M532 300 Q552 420 512 560 L452 540 Q472 420 462 300 Z",
};
const GLANZ = { stachel: "M250 150 Q300 118 350 120 M395 112 Q440 112 478 140", strubbel: "M240 150 Q290 110 345 112 M395 100 Q445 100 480 130", kurz: "M250 150 Q300 125 350 122 M400 120 Q440 125 470 150",
  zopf: "M240 150 Q300 115 360 112 M410 112 Q450 120 480 150", dutt: "M250 150 Q300 122 350 120", lang: "M240 150 Q300 115 360 112 M410 112 Q450 120 480 150", locken: "M250 140 Q280 120 300 122 M400 110 Q430 112 450 130" };

Object.assign(HAAR, Zb.HAAR2); Object.assign(HINTEN, Zb.HINTEN2); Object.assign(GLANZ, Zb.GLANZ2);

// ---------- kleine Zeichenhelfer ----------
const pfad = (x, d, fuell, strich = INK, lw = 10) => { const p = new Path2D(d); if (fuell) { x.fillStyle = fuell; x.fill(p); } if (strich && lw) { x.strokeStyle = strich; x.lineWidth = lw; x.stroke(p); } };
const kreis = (x, cx, cy, r, fuell, lw = 8, strich = INK) => { x.beginPath(); x.arc(cx, cy, r, 0, Math.PI * 2); if (fuell) { x.fillStyle = fuell; x.fill(); } if (lw) { x.strokeStyle = strich; x.lineWidth = lw; x.stroke(); } };
const ellipse = (x, cx, cy, rx, ry, fuell, lw = 7, rot = 0, strich = INK) => { x.beginPath(); x.ellipse(cx, cy, rx, ry, rot, 0, Math.PI * 2); if (fuell) { x.fillStyle = fuell; x.fill(); } if (lw) { x.strokeStyle = strich; x.lineWidth = lw; x.stroke(); } };
const linie = (x, pts, lw, farbe = INK) => { x.beginPath(); x.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) x.lineTo(pts[i], pts[i + 1]); x.strokeStyle = farbe; x.lineWidth = lw; x.stroke(); };
const bogen = (x, a, c, b, lw, farbe = INK) => { x.beginPath(); x.moveTo(a[0], a[1]); x.quadraticCurveTo(c[0], c[1], b[0], b[1]); x.strokeStyle = farbe; x.lineWidth = lw; x.stroke(); };
const verlauf = (x, farbe, x0, y0, x1, y1, hell = 0.2, dunk = 0.8) => { const g = x.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, mix(farbe, "#ffffff", hell)); g.addColorStop(1, dunkel(farbe, dunk)); return g; };
const tropfen = (x, cx, cy, s, farbe = "#6ac8f8") => { x.beginPath(); x.moveTo(cx, cy - 26 * s); x.quadraticCurveTo(cx + 20 * s, cy + 2 * s, cx + 14 * s, cy + 14 * s); x.arc(cx, cy + 10 * s, 15 * s, 0.25, Math.PI - 0.25); x.quadraticCurveTo(cx - 20 * s, cy + 2 * s, cx, cy - 26 * s); x.fillStyle = farbe; x.fill(); x.strokeStyle = INK; x.lineWidth = 5 * s; x.stroke(); x.fillStyle = "rgba(255,255,255,0.85)"; x.beginPath(); x.ellipse(cx - 5 * s, cy + 4 * s, 4 * s, 7 * s, 0.4, 0, 7); x.fill(); };
const herz = (x, cx, cy, s, farbe = "#ff3a6a") => { x.beginPath(); x.moveTo(cx, cy + 16 * s); x.bezierCurveTo(cx - 30 * s, cy - 4 * s, cx - 16 * s, cy - 28 * s, cx, cy - 12 * s); x.bezierCurveTo(cx + 16 * s, cy - 28 * s, cx + 30 * s, cy - 4 * s, cx, cy + 16 * s); x.fillStyle = farbe; x.fill(); x.strokeStyle = INK; x.lineWidth = 4 * s; x.stroke(); };
const stern = (x, cx, cy, r, farbe = "#ffd23a", lw = 4) => { x.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r; x.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr); } x.closePath(); x.fillStyle = farbe; x.fill(); x.strokeStyle = INK; x.lineWidth = lw; x.stroke(); };
const text = (x, t, cx, cy, groesse, farbe) => { x.font = `900 ${groesse}px 'Inter Display', Inter, sans-serif`; x.textAlign = "center"; x.textBaseline = "middle"; x.lineJoin = "round"; x.strokeStyle = "#ffffff"; x.lineWidth = groesse * 0.22; x.strokeText(t, cx, cy); x.strokeStyle = INK; x.lineWidth = groesse * 0.08; x.strokeText(t, cx, cy); x.fillStyle = farbe; x.fillText(t, cx, cy); };

export const HELFER = { pfad, kreis, ellipse, linie, bogen, verlauf, tropfen, herz, stern, text, dunkel, mix, INK };

// ---------- Muster ----------
const muster = (x, art, farbe, box) => { if (!art) return; const [x0, y0, x1, y1] = box; x.save(); const d = dunkel(farbe, 0.62), h = mix(farbe, "#ffffff", 0.75);
  if (art === "streifen") { x.fillStyle = h; for (let y = y0 + 12; y < y1; y += 44) x.fillRect(x0, y, x1 - x0, 20); }
  else if (art === "punkte") { x.fillStyle = h; for (let y = y0 + 20, r = 0; y < y1; y += 40, r++) for (let xx = x0 + (r % 2) * 20; xx < x1; xx += 40) { x.beginPath(); x.arc(xx, y, 8.5, 0, 7); x.fill(); } }
  else if (art === "karo") { x.globalAlpha = 0.45; x.fillStyle = d; for (let xx = x0; xx < x1; xx += 46) x.fillRect(xx, y0, 18, y1 - y0); for (let y = y0; y < y1; y += 46) x.fillRect(x0, y, x1 - x0, 18); x.globalAlpha = 0.8; x.fillStyle = h; for (let xx = x0 + 30; xx < x1; xx += 46) x.fillRect(xx, y0, 3, y1 - y0); for (let y = y0 + 30; y < y1; y += 46) x.fillRect(x0, y, x1 - x0, 3); }
  x.restore(); };

// ---------- Hände ----------
let HANDFARBE = "#ffffff";   // neuer Look mit Hautton: Hände in Hautfarbe
const hand = (x, hx, hy, ang, art, k = 1) => { x.save(); x.translate(hx, hy); x.rotate(ang); x.scale(k, k); x.lineCap = x.lineJoin = "round";
  const weiss = HANDFARBE, finger = (pts) => { x.beginPath(); x.moveTo(pts[0], pts[1]); x.lineTo(pts[2], pts[3]); x.strokeStyle = INK; x.lineWidth = 26; x.stroke(); x.strokeStyle = weiss; x.lineWidth = 13; x.stroke(); };
  if (art === "peace") { finger([-9, 6, -20, 74]); finger([9, 6, 24, 70]); ellipse(x, 0, -4, 24, 23, weiss, 7); bogen(x, [-14, 2], [0, 10], [14, 2], 5); }
  else if (art === "zeigen") { finger([4, 4, 6, 76]); ellipse(x, 0, -4, 24, 22, weiss, 7); bogen(x, [-14, -14], [-2, -4], [-14, 6], 5); }
  else if (art === "daumen") { x.rotate(-ang); finger([-6, -14, -8, -58]); ellipse(x, 0, 0, 28, 24, weiss, 7); for (const yy of [-6, 4, 14]) bogen(x, [6, yy], [20, yy + 3], [26, yy], 4); }
  else if (art === "faust") { ellipse(x, 0, 0, 25, 23, weiss, 7); for (const yy of [-8, 2, 12]) bogen(x, [4, yy], [16, yy + 3], [22, yy], 4); }
  else if (art === "offen") { for (const a of [-0.9, -0.4, 0, 0.4]) finger([0, 0, Math.sin(a) * 52, Math.cos(a) * 52]); finger([-14, -6, -44, -26]); ellipse(x, 0, 0, 25, 24, weiss, 7); }
  else ellipse(x, 0, 0, 21, 24, weiss, 8);
  x.restore(); };

// ---------- Aufbau aus Optionen ----------
const dunkleHaut = (c) => { if (!c) return false; const k = col(c); return 0.3 * k.r + 0.59 * k.g + 0.11 * k.b < 0.2; };   // dunkle Haut nicht weiß überlagern, sonst wirkt sie grau (23.12.)
export const spec = (o = {}) => { const sk = o.skala ?? 1, kind = o.kind ?? sk < 0.85; return { ...o, kind, sk,
  kurzeHose: o.kurzeHose ?? kind, hemd: o.hemd ?? "#4a7ae8", hose: o.hose ?? "#2a3858", schuhe: o.schuhe ?? "#2a2a30", frisur: o.frisur ?? "kurz",
  kopf: mix(o.haut ?? "#f0d4b8", "#ffffff", FIGURSTIL.neu && FIGURSTIL.hautMix !== undefined && dunkleHaut(o.haut) ? 0.02 : FIGURSTIL.hautMix ?? 0.74) }; };

// ---------- Geometrie einer Pose (für Zeichnen, handPos, kopfPos) ----------
export const layout = (s, p) => { const P = prop(s), L = Math.max(p.lauf, p.renn), amp = p.lauf * 0.7 + p.renn * 1.1;
  const sn = Math.sin(p.phase), cs = Math.cos(p.phase * 2), seite = p.seite;
  const bob = -(0.5 - 0.5 * cs) * (28 * p.lauf + 52 * p.renn) - Math.sin(p.atmen * 2.2) * 4 - p.huepf / U - (p.sitz > 1.5 ? 0 : p.sitz * 20);
  const hip = P.hy + bob, bein = -P.hy, neu = FIGURSTIL.neu;
  // Oberkörper-Neigung in der Bildebene
  const kipp = -(p.neig * 0.35 + 0.05 * p.renn) * (seite >= 0 ? 1 : -1) + p.kipp;
  const rot = (px, py) => { const dx = px, dy = py - hip; return [dx * Math.cos(kipp) - dy * Math.sin(kipp), hip + dx * Math.sin(kipp) + dy * Math.cos(kipp)]; };
  // Arme: rechter Arm der Figur = links im Bild (von vorn), von hinten gespiegelt
  const arme = {}; for (const [name, dir] of [["R", p.hinten ? 1 : -1], ["L", p.hinten ? -1 : 1]]) {
    const hoch = name === "R" ? p.armR : p.armL, z = name === "R" ? p.armRz : p.armLz;
    const schwung = sn * (0.25 * p.lauf + 0.45 * p.renn) * (name === "R" ? 1 : -1);
    let th = 0.14 + z + hoch * 0.93 + schwung; th = Math.max(-0.5, Math.min(2.5 + Math.max(0, z) * 0.3, th));
    const sh = rot(dir * (P.bw - 8), P.sy + 22 + bob); const shoulder = [sh[0], sh[1]];
    const art = name === "R" ? p.handR : p.handL;
    let h; if (art === "tasche") h = rot(dir * (P.bwh - 6), hip - 28); else { const a = th + kipp * dir; h = [shoulder[0] + dir * P.arm * Math.sin(a), shoulder[1] + P.arm * Math.cos(a)]; }
    let ce = null; if (neu && art !== "tasche") {   // Ellbogen + Zielpunkt (Mund, Kinn, Weltpunkt …)
      const g = name === "R" ? p.gR ?? 0 : p.gL ?? 0, z = name === "R" ? p.zR : p.zL;
      if (z && g > 0.001) { const kp = rot(0, P.ky + bob), kk = P.kr / 182; const ZP = { mund: [8 + seite * 52, 158], kinn: [dir * 34 + seite * 40, 178], stirn: [dir * 30, -70], wange: [dir * 168, 96], huefte: null, brust: null };
        const zp = Array.isArray(z) ? z : z === "huefte" ? rot(dir * (P.bwh + 14), hip - 34) : z === "brust" ? rot(dir * 26, P.sy + 110 + bob) : [kp[0] + ZP[z][0] * kk, kp[1] + ZP[z][1] * kk];
        const bg = dir * 340 * Math.max(0, g * (1 - g)); h = [h[0] + (zp[0] - h[0]) * g + bg, h[1] + (zp[1] - h[1]) * g];   // Hand fliegt im Bogen außen herum
        const I = Bw.ik(shoulder[0], shoulder[1], h[0], h[1], P.arm * 1.12, z === "huefte" || (Array.isArray(z) && h[0] * dir > shoulder[0] * dir + 60) ? -dir : dir); h = I.h; const c = [2 * I.e[0] - (shoulder[0] + h[0]) / 2, 2 * I.e[1] - (shoulder[1] + h[1]) / 2];
        ce = [c, g]; } }
    const mid = [(shoulder[0] + h[0]) / 2, (shoulder[1] + h[1]) / 2], bx = 30 * (1 - 0.3 * Math.sin(th)), by = 24 * Math.sin(th);
    arme[name] = { s: shoulder, h, c: ce ? [mid[0] + dir * bx + (ce[0][0] - mid[0] - dir * bx) * ce[1], mid[1] + by + (ce[0][1] - mid[1] - by) * ce[1]] : [mid[0] + dir * bx, mid[1] + by], th, dir, art,
      vorn: neu && ce && ce[1] > 0.5 && ["mund", "kinn", "stirn", "wange"].includes(name === "R" ? p.zR : p.zL), finger: ce && (name === "R" ? p.zR : p.zL) === "mund" ? Bw.glatt((ce[1] - 0.25) / 0.6) : 0 }; }
  // Beine
  const beine = {}; for (const [name, dir, ph] of [["R", p.hinten ? 1 : -1, 1], ["L", p.hinten ? -1 : 1, -1]]) {
    const hp = [dir * P.bwh * 0.42, hip]; let f, c;
    if (p.sitz > 1.5) { f = [dir * P.bwh * 0.86 + seite * bein * 0.72, hip + 58]; c = [dir * P.bwh * 0.7 + seite * bein * 0.4, hip + 4]; beine[name] = { h: hp, c, f }; continue; }   // auf dem Boden/Schlitten sitzen, Beine nach vorn (Ursprung = Sitzfläche, siehe sitzTief)
    if (p.sitz > 0.5) { const kn = [dir * P.bwh * 0.62 + seite * 40, hip + 34]; f = [kn[0] + seite * 6, kn[1] + bein * 0.6]; c = kn; beine[name] = { h: hp, c, f, knie: kn }; continue; }
    const lift = Math.max(0, ph * sn) * (60 * p.lauf + 110 * p.renn), stride = seite * sn * ph * bein * 0.42 * Math.min(1, amp);
    f = [dir * (P.bwh * 0.5 + 6) + stride + dir * 4 * L, -lift]; c = [(hp[0] + f[0]) / 2 + (lift ? seite * lift * 0.7 + dir * lift * 0.25 : dir * 6), (hp[1] + f[1]) / 2];
    beine[name] = { h: hp, c, f }; }
  const kopf = rot(0, P.ky + bob + (neu ? (p.nick ?? 0) * 13 + (p.atem ?? 0) * 2.5 : 0)); return { P, hip, bob, kipp, arme, beine, kopf, rot }; };

// ---------- Figur zeichnen ----------
export const zeichneFigur = (x, s, p, t = 0) => { const G = layout(s, p), P = G.P, k = P.kr / 182, lw = P.lw, seite = p.seite, hinten = p.hinten;
  if (s.wesen) return WESEN[s.wesen](x, s, p, t, G, { ...HELFER, gesicht: hinten ? () => {} : gesicht, symbol, hand, GES });
  x.lineCap = x.lineJoin = "round";
  const umh = () => { x.save(); x.translate(0, G.hip); x.rotate(G.kipp); x.translate(0, -G.hip); Zb.umhang(x, HELFER, s.umhang, P.bw, P.sy + G.bob, P.bwh, G.hip, Math.sin(t * 2 + (s.seed ?? 0)) * 6 - seite * 60 * Math.max(p.lauf, p.renn)); x.restore(); };
  if (s.umhang && !hinten) umh();
  // 1) Beine, Hose, Schuhe
  const beinZug = (b, farbe, breite) => { x.beginPath(); x.moveTo(b.h[0], b.h[1]); x.quadraticCurveTo(b.c[0], b.c[1], b.f[0], b.f[1] - 6); if (breite) { x.strokeStyle = INK; x.lineWidth = breite + 12; x.stroke(); x.strokeStyle = farbe; x.lineWidth = breite; x.stroke(); } else { x.strokeStyle = INK; x.lineWidth = lw; x.stroke(); } };
  const schuh = (b, dir) => { const vorn = Math.abs(seite) > 0.3 ? Math.sign(seite) : dir; x.save(); x.translate(b.f[0], b.f[1]); x.scale(vorn, 1);
    if (s.schuhTyp === "hightop") { pfad(x, "M-18 -40 h30 v26 q30 2 34 20 q-2 12 -14 12 h-66 q-8 -2 -8 -14 z", s.schuhe, INK, 7); x.fillStyle = "#ffffff"; x.fillRect(-26, 4, 84, 9); x.strokeStyle = INK; x.lineWidth = 5; x.strokeRect(-26, 4, 84, 9); linie(x, [-12, -28, 4, -32], 4, "#fff"); linie(x, [-12, -18, 4, -22], 4, "#fff"); }
    else pfad(x, "M-20 -22 q4 -14 24 -12 q36 2 44 18 q2 14 -12 16 h-50 q-10 0 -6 -22 z", s.schuhe, INK, 7);
    x.restore(); };
  for (const n of ["R", "L"]) { const b = G.beine[n]; if (s.kurzeHose || s.kleid) beinZug(b); else { beinZug(b, s.hose, 40);
    if (s.muster?.hose) { x.save(); x.beginPath(); x.moveTo(b.h[0], b.h[1]); x.quadraticCurveTo(b.c[0], b.c[1], b.f[0], b.f[1] - 6); x.strokeStyle = mix(s.hose, "#ffffff", 0.45); x.lineWidth = 40; x.setLineDash([5, 22]); x.stroke();
      if (s.muster.hose === "karo") { x.strokeStyle = dunkel(s.hose, 0.6); x.lineWidth = 6; x.setLineDash([]); for (const o of [-11, 11]) { x.beginPath(); x.moveTo(b.h[0] + o, b.h[1]); x.quadraticCurveTo(b.c[0] + o, b.c[1], b.f[0] + o, b.f[1] - 14); x.stroke(); } } x.restore(); } } }
  for (const n of ["R", "L"]) schuh(G.beine[n], n === "R" ? (hinten ? 1 : -1) : (hinten ? -1 : 1));
  if (FIGURSTIL.neu) { HANDFARBE = s.handschuhe ?? (FIGURSTIL.hautMix === undefined ? "#ffffff" : s.kopf);   // Hals: Kopf schwebt nicht mehr
    const [nx, ny] = G.kopf, un = G.rot(0, P.sy + G.bob + 16), bz = 24 * k; x.beginPath(); x.moveTo(nx, ny + P.kr - 14); x.lineTo(un[0], un[1]); x.strokeStyle = INK; x.lineWidth = bz * 2 + 16; x.stroke(); x.strokeStyle = dunkel(s.kopf, 0.86); x.lineWidth = bz * 2; x.stroke(); }
  // 2) Oberkörper (gekippt um die Hüfte)
  x.save(); x.translate(0, G.hip); x.rotate(G.kipp); x.translate(0, -G.hip);
  const sy = P.sy + G.bob, unten = G.hip + 12, bw = P.bw, bwh = P.bwh;
  if (s.kurzeHose && !s.kleid) { const hd = `M${-bwh - 8} ${G.hip - 40} L${-bwh + 4} ${G.hip + 78} L${-10} ${G.hip + 78} L0 ${G.hip + 30} L10 ${G.hip + 78} L${bwh - 4} ${G.hip + 78} L${bwh + 8} ${G.hip - 40} Z`;
    x.save(); pfad(x, hd, verlauf(x, s.hose, -bwh, G.hip - 40, bwh, G.hip + 80, 0.12, 0.8), INK, 8); x.restore(); }
  if (s.ranzen && hinten) { pfad(x, `M${-bw} ${sy + 20} h${2 * bw} v${unten - sy - 40} q0 20 -20 20 h${-2 * bw + 40} q-20 0 -20 -20 z`, s.ranzen === true ? "#2a8ae8" : s.ranzen, INK, 8); }
  const rumpf = s.kleid ? `M${-bw} ${sy + 8} Q0 ${sy - 22} ${bw} ${sy + 8} L${bwh + 60} ${unten + 150} Q0 ${unten + 175} ${-bwh - 60} ${unten + 150} Z`
    : `M${-bw} ${sy + 8} Q0 ${sy - 22} ${bw} ${sy + 8} L${bwh + 10} ${unten} Q0 ${unten + 22} ${-bwh - 10} ${unten} Z`;
  const hemdFarbe = s.kleid && s.kleid !== true ? s.kleid : s.hemd;
  x.save(); const rp = new Path2D(rumpf); x.fillStyle = verlauf(x, hemdFarbe, -bw, sy, bwh, unten, 0.18, 0.78); x.fill(rp); x.clip(rp); muster(x, s.muster?.hemd, hemdFarbe, [-bwh - 70, sy - 30, bwh + 70, unten + 190]); x.restore();
  x.strokeStyle = INK; x.lineWidth = 9; x.stroke(new Path2D(rumpf));
  if (s.rock && s.kleid) { const op = new Path2D(`M${-bw} ${sy + 8} Q0 ${sy - 22} ${bw} ${sy + 8} L${bwh + 8} ${unten - 16} Q0 ${unten + 2} ${-bwh - 8} ${unten - 16} Z`); x.save(); x.fillStyle = verlauf(x, s.hemd, -bw, sy, bwh, unten, 0.18, 0.78); x.fill(op); x.restore(); x.strokeStyle = INK; x.lineWidth = 9; x.stroke(op); }   // Rock (24.12.): kleid = Rockfarbe, Oberteil in hemd
  if (!hinten) {
    if (s.kapuze && !s.jacke) { pfad(x, `M${-bw * 0.42} ${unten - 70} h${bw * 0.84} q8 0 8 8 v24 q${-bw * 0.5} 10 ${-bw * 1.0} 0 v-24 q0 -8 8 -8z`, dunkel(s.hemd, 0.82), INK, 6);
      linie(x, [-30, sy + 6, -34, sy + 66], 6, "#f6f0e0"); linie(x, [30, sy + 6, 34, sy + 66], 6, "#f6f0e0"); kreis(x, -34, sy + 72, 6, "#f6f0e0", 3); kreis(x, 34, sy + 72, 6, "#f6f0e0", 3); }
    if (s.kragen) { const kf = s.kragen === true ? "#ffffff" : s.kragen; pfad(x, `M-40 ${sy - 6} L0 ${sy + 46} L-6 ${sy - 10} Z`, kf, INK, 6); pfad(x, `M40 ${sy - 6} L0 ${sy + 46} L6 ${sy - 10} Z`, kf, INK, 6); }
    if (s.krawatte) { const kf = s.krawatte === true ? "#c82a2a" : s.krawatte; pfad(x, `M-14 ${sy + 4} h28 l-6 22 h-16 z`, kf, INK, 6); pfad(x, `M-9 ${sy + 26} h18 l14 ${unten - sy - 110} l-23 30 l-23 -30 z`, kf, INK, 6); }
    if (s.brust) { if (s.brust === "◆") pfad(x, `M0 ${sy + 70} l26 34 l-26 34 l-26 -34 z`, s.brustFarbe ?? "#ffcf3a", INK, 5); else text(x, s.brust, 0, sy + 105, 70, s.brustFarbe ?? "#ffcf3a"); }
    if (s.goldkette) { bogen(x, [-48, sy + 4], [0, sy + 90], [48, sy + 4], 9, "#e8b830"); kreis(x, 0, sy + 54, 17, "#ffd23a", 5); }
    if (s.ranzen) { const rf = dunkel(s.ranzen === true ? "#2a8ae8" : s.ranzen, 0.7); linie(x, [-bw + 18, sy + 14, -bw + 24, unten - 20], 16, INK); linie(x, [-bw + 18, sy + 14, -bw + 24, unten - 20], 9, rf); linie(x, [bw - 18, sy + 14, bw - 24, unten - 20], 16, INK); linie(x, [bw - 18, sy + 14, bw - 24, unten - 20], 9, rf); }
    for (const [o, f] of [["jacke", s.jacke], ["weste", s.weste]]) if (f) { const lg = o === "weste" ? unten - 6 : unten + 6, innen = o === "weste" ? bw * 0.42 : bw * 0.36;
      for (const d of [-1, 1]) pfad(x, `M${d * (bw + 4)} ${sy + 8} Q${d * (bw - 14)} ${sy - 2} ${d * innen} ${sy - 4} L${d * (innen - 4)} ${lg} Q${d * (bwh + 4)} ${lg + 8} ${d * (bwh + 14)} ${lg - 4} Z`, verlauf(x, f, d * bw, sy, d * innen, lg, 0.2, 0.78), INK, 9);
      if (o === "jacke") { const tb = s.koerper ? bwh + 8 : bw + 4; linie(x, [-tb, lg - 34, -innen + 2, lg - 34], 6); linie(x, [tb, lg - 34, innen - 2, lg - 34], 6); } }
  } else if (FIGURSTIL.neu && (s.jacke || s.weste)) { const f = s.jacke || s.weste, lg = s.jacke ? unten + 6 : unten - 6;   // Jacke/Weste auch von hinten
    pfad(x, `M${-bw - 4} ${sy + 8} Q0 ${sy - 24} ${bw + 4} ${sy + 8} L${bwh + 14} ${lg - 4} Q0 ${lg + 20} ${-bwh - 14} ${lg - 4} Z`, verlauf(x, f, -bw, sy, bw, lg, 0.14, 0.76), INK, 9); linie(x, [0, sy + 30, 0, lg - 14], 4, dunkel(f, 0.6)); if (s.jacke) linie(x, [-bwh - 4, lg - 34, bwh + 4, lg - 34], 6);
  } else if (s.kapuze || s.jacke) pfad(x, `M${-bw * 0.7} ${sy - 4} Q0 ${sy + 40} ${bw * 0.7} ${sy - 4} Q0 ${sy - 30} ${-bw * 0.7} ${sy - 4} Z`, s.jacke || s.hemd, INK, 7);
  if (!hinten && s.schuerze) { pfad(x, `M${-bw * 0.62} ${sy + 60} h${bw * 1.24} L${bwh * 0.9} ${unten + 44} Q0 ${unten + 62} ${-bwh * 0.9} ${unten + 44} Z`, s.schuerze, INK, 8); linie(x, [-bw * 0.6, sy + 62, -bw * 0.42, sy], 7); linie(x, [bw * 0.6, sy + 62, bw * 0.42, sy], 7); pfad(x, `M${-bwh * 0.4} ${unten - 60} h${bwh * 0.8} v44 q${-bwh * 0.4} 12 ${-bwh * 0.8} 0 z`, dunkel(s.schuerze, 0.9), INK, 6); }
  if (!hinten && s.guertel) { linie(x, [-bwh - 4, unten - 22, bwh + 4, unten - 22], 34); linie(x, [-bwh, unten - 22, bwh, unten - 22], 22, s.guertel); pfad(x, `M-24 ${unten - 42} h48 v40 h-48 z`, "#ffd23a", INK, 7); if (s.guertelTaste) { kreis(x, bwh * 0.62, unten - 18, 32, "#c8ccd8", 7); kreis(x, bwh * 0.62, unten - 22, 24, "#e8202e", 6); for (const o of [-9, 5]) pfad(x, `M${bwh * 0.62 + o - 5} ${unten - 22} l12 -9 v18 z`, "#ffffff", null, 0); } }
  if (!hinten && s.schleifeHals) for (const d of [-1, 1]) pfad(x, `M0 ${sy + 22} L${d * 48} ${sy - 4} L${d * 48} ${sy + 50} Z`, s.schleifeHals, INK, 7);
  x.restore(); if (s.umhang && hinten) umh();
  // 3) Arme + Hände (Punkte sind schon gekippt)
  const armZug = (n) => { const a = G.arme[n]; x.beginPath(); x.moveTo(a.s[0], a.s[1]); x.quadraticCurveTo(a.c[0], a.c[1], a.h[0], a.h[1]); x.strokeStyle = INK; x.lineWidth = lw; x.stroke();
    if (!hinten || Math.abs(seite) > 0.3) { const hd = n === "R" ? s.haelt : s.haeltL, hf = Zb.HAND[hd]; if (hf && a.art !== "tasche") { x.save(); x.translate(a.h[0], a.h[1]); x.scale(s.kind ? 0.9 : 1, s.kind ? 0.9 : 1); hf(x, HELFER, s); x.restore(); } }
    if (a.art === "tasche") { bogen(x, [a.h[0] - 18 * a.dir, a.h[1] - 4], [a.h[0], a.h[1] - 16], [a.h[0] + 18 * a.dir, a.h[1] + 2], 9); return; }
    const ang = Math.atan2(a.h[1] - a.c[1], a.h[0] - a.c[0]) - Math.PI / 2; hand(x, a.h[0], a.h[1], a.finger ? ang + (Math.PI - ((ang + 4 * Math.PI) % (2 * Math.PI))) * a.finger : ang, a.art, s.kind ? 1 : 1.12); };
  for (const n of ["R", "L"]) if (!G.arme[n].vorn) armZug(n);
  if (s.an?.decke) { const o = sy + 96, u = 40, b = bwh + 78, df = s.an.decke; pfad(x, `M${-b} ${o + 10} Q0 ${o - 26} ${b} ${o + 10} L${b + 16} ${u - 30} Q${b + 10} ${u + 14} ${b - 30} ${u + 14} L${-b + 30} ${u + 14} Q${-b - 10} ${u + 14} ${-b - 16} ${u - 30} Z`, verlauf(x, df, -b, o, b, u, 0.16, 0.76), INK, 10);   // Bettdecke (22.12.)
    pfad(x, `M${-b - 4} ${o + 8} Q0 ${o - 30} ${b + 4} ${o + 8} L${b + 6} ${o + 62} Q0 ${o + 26} ${-b - 6} ${o + 62} Z`, mix(df, "#ffffff", 0.72), INK, 8); for (const q of [0.36, 0.66]) bogen(x, [-b + 30, o + (u - o) * q + 20], [0, o + (u - o) * q - 6], [b - 30, o + (u - o) * q + 20], 5, dunkel(df, 0.7)); }
  // 4) Kopf
  const [kx, ky] = G.kopf, kr = P.kr; x.save(); x.translate(kx, ky); x.rotate(G.kipp * 0.5 + p.kopfNeig * 0.45 * (seite >= 0 ? 1 : -1)); if (s.kopfform) x.scale(...Zb.KOPFFORM[s.kopfform]); x.translate(-kx, -ky);
  const H = (d) => { x.save(); x.translate(kx, ky); x.scale(k, k); x.translate(-350, -300); d(); x.restore(); };   // Designraum der Frisur
  const fh = s.haare ?? "#5a3418", fr = (s.pudel || s.an?.zipfel) && ["strubbel", "stachel", "locken"].includes(s.frisur) ? "kurz" : s.frisur, hx = seite * kr * 0.08;
  if (s.schal) { x.save(); pfad(x, `M${-P.bw} ${ky + kr - 30} Q0 ${ky + kr + 40} ${P.bw} ${ky + kr - 30} L${P.bw + 6} ${ky + kr + 10} Q0 ${ky + kr + 80} ${-P.bw - 6} ${ky + kr + 10} Z`, s.schal, INK, 8); x.restore(); }
  if (HINTEN[fr] && s.haare && !hinten) H(() => { x.save(); x.translate(hx / k, 0); pfad(x, HINTEN[fr], verlauf(x, fh, 300, 100, 600, 500, 0.15, 0.7), INK, 10); x.restore(); });
  const kg = x.createRadialGradient(kx - kr * 0.3, ky - kr * 0.36, kr * 0.1, kx, ky, kr * 1.05); kg.addColorStop(0, FIGURSTIL.neu && dunkleHaut(s.haut) ? mix(s.kopf, "#ffd8b0", 0.22) : "#ffffff"); kg.addColorStop(0.66, s.kopf); kg.addColorStop(1, dunkel(s.kopf, 0.84));
  kreis(x, kx, ky, kr, kg, 10);
  if (hinten) {   // Hinterkopf: Haare decken den Kopf ab
    if (s.haare && fr !== "glatze") { x.save(); x.beginPath(); x.arc(kx, ky, kr - 5, 0, 7); x.clip(); x.fillStyle = verlauf(x, fh, kx - kr, ky - kr, kx + kr, ky + kr, 0.1, 0.75); if (FIGURSTIL.neu) { x.beginPath(); x.moveTo(kx - kr, ky - kr); x.lineTo(kx + kr, ky - kr); x.lineTo(kx + kr, ky + kr * 0.45); x.quadraticCurveTo(kx + kr * 0.55, ky + kr * 0.98, kx, ky + kr * 0.8); x.quadraticCurveTo(kx - kr * 0.55, ky + kr * 0.98, kx - kr, ky + kr * 0.45); x.closePath(); x.fill(); }
      else x.fillRect(kx - kr, ky - kr, 2 * kr, kr * 1.45); x.restore(); kreis(x, kx, ky, kr, null, 10); }
    if (HINTEN[fr] && s.haare) H(() => pfad(x, HINTEN[fr], verlauf(x, fh, 300, 100, 600, 500, 0.15, 0.7), INK, 10));
  }
  if (s.bart && !hinten) H(() => { const bf = s.bart === true ? "#d6d2cc" : s.bart; pfad(x, "M176 320 Q170 420 230 462 Q290 500 350 498 Q410 500 470 462 Q530 420 524 320 Q500 392 440 390 Q400 420 350 416 Q300 420 260 390 Q200 392 176 320 Z", verlauf(x, bf, 200, 320, 500, 500, 0.3, 0.82), INK, 9);
    x.strokeStyle = dunkel(bf, 0.78); x.lineWidth = 4; for (const [a, b] of [[230, 430], [290, 460], [410, 460], [470, 430]]) { x.beginPath(); x.moveTo(a, b); x.quadraticCurveTo(a + 10, b + 14, a + 4, b + 26); x.stroke(); } });
  if (s.kopfhoerer && !hinten) { x.save(); x.translate(kx, ky); x.scale(k, k); bogen(x, [-88, 152], [0, 240], [88, 152], 18); bogen(x, [-88, 152], [0, 240], [88, 152], 9, "#4a4a56");
    for (const d of [-1, 1]) { ellipse(x, d * 92, 158, 26, 33, "#2a2a34", 7, d * 0.35); ellipse(x, d * 92, 158, 13, 18, s.kopfhoererFarbe ?? "#e8343a", 4, d * 0.35); } x.restore(); }
  if (!hinten) gesicht(x, kx, ky, k, kr, s, p, t);
  // Frisur vorn
  if (s.haare) H(() => { x.save(); x.translate(hx / k, 0);
    if (fr === "glatze") { for (const d of [-1, 1]) { x.save(); x.translate(350, 0); x.scale(d, 1); x.translate(-350, 0); pfad(x, "M170 318 Q154 250 196 214 Q206 262 224 300 Q200 330 170 318 Z", verlauf(x, fh, 160, 220, 230, 330, 0.2, 0.8), INK, 8); x.restore(); } }
    else if (!hinten) { pfad(x, HAAR[fr] ?? HAAR.kurz, verlauf(x, fh, 200, 20, 520, 300, 0.22, 0.65), INK, 10); if (GLANZ[fr]) { x.strokeStyle = mix(fh, "#ffffff", 0.35); x.lineWidth = 8; x.stroke(new Path2D(GLANZ[fr])); }
      if (fr === "zopf") { pfad(x, "M500 176 q14 -10 26 0 q-4 18 -26 14 z", s.haarband ?? "#ff6aa0", INK, 6); } }
    else if (fr !== "glatze") pfad(x, HAAR[fr] ?? HAAR.kurz, verlauf(x, fh, 200, 20, 520, 300, 0.1, 0.7), INK, 10);
    x.restore(); });
  if (s.schlafmaske && s.an && !hinten) { const my = s.an.maske ? 2 : -104; x.save(); x.translate(kx + seite * kr * 0.2, ky); x.scale(k, k); linie(x, [-172, my - 6, 172, my - 6], 20, INK); linie(x, [-172, my - 6, 172, my - 6], 10, dunkel(s.schlafmaske, 0.8));
    x.beginPath(); x.roundRect(-118, my - 40, 236, 76, 36); x.fillStyle = s.schlafmaske; x.fill(); x.strokeStyle = INK; x.lineWidth = 9; x.stroke(); for (const d of [-1, 1]) bogen(x, [d * 58 - 24, my - 6], [d * 58, my + 18], [d * 58 + 24, my - 6], 7, "#ffffff"); x.restore(); }
  // Brille, Hüte
  if (!hinten) { const ex = seite * kr * 0.28; x.save(); x.translate(kx + ex, ky); x.scale(k, k);
    if (s.brille) { for (const d of [-1, 1]) kreis(x, d * 58, 2, 36, "rgba(220,240,255,0.18)", 7); bogen(x, [-22, -2], [0, -12], [22, -2], 6); linie(x, [-94, -4, -160, -16], 6); linie(x, [94, -4, 160, -16], 6); }
    if (s.sonnenbrille) { for (const d of [-1, 1]) pfad(x, `M${d * 22} -18 h${d * 72} q${d * 4} 0 ${d * 2} 14 q${-d * 6} 34 ${-d * 38} 32 q${-d * 32} -2 ${-d * 36} -32 z`, "#14121a", INK, 6); linie(x, [-22, -14, 22, -14], 7); x.fillStyle = "rgba(255,255,255,0.55)"; x.fillRect(-80, -12, 16, 6); x.fillRect(50, -12, 16, 6); }
    x.restore(); }
  if (s.extras && !hinten) { x.save(); x.translate(kx + seite * kr * 0.2, ky); x.scale(k, k); for (const e of s.extras) { if (!Zb.VORN[e]) throw new Error("Extra gibt es nicht: " + e); Zb.VORN[e](x, HELFER, s); } x.restore(); }
  if (s.hut) H(() => { if (!Zb.HUETE[s.hut]) throw new Error("Hut gibt es nicht: " + s.hut); x.translate(hx / k, 0); Zb.HUETE[s.hut](x, HELFER, s.hutFarbe); });
  H(() => { x.save(); x.translate(hx / k, 0);
    if (s.kappe) { const kf = s.kappe; pfad(x, "M176 210 Q190 96 350 90 Q510 96 524 210 Q350 180 176 210 Z", verlauf(x, kf, 200, 90, 500, 210, 0.2, 0.75), INK, 10); const d = seite >= 0 ? 1 : -1; pfad(x, `M${350 + d * 40} 200 Q${350 + d * 190} 186 ${350 + d * 250} 214 Q${350 + d * 180} 232 ${350 + d * 40} 222 Z`, dunkel(kf, 0.8), INK, 9); kreis(x, 350, 92, 12, kf, 6); }
    if (s.muetze) { const mf = s.muetze; pfad(x, "M190 200 Q200 70 350 60 Q500 70 510 200 Z", verlauf(x, mf, 200, 60, 500, 200, 0.15, 0.75), INK, 10); pfad(x, "M180 196 Q350 170 520 196 L520 226 Q350 204 180 226 Z", "#141418", INK, 8); stern(x, 350, 130, 24, "#f0c030", 4); }
    if (s.pagenkappe) { const pf = s.pagenkappe; pfad(x, "M232 176 L244 84 Q350 58 456 84 L468 176 Q350 150 232 176 Z", verlauf(x, pf, 230, 70, 470, 180, 0.15, 0.75), INK, 10); pfad(x, "M230 150 Q350 124 470 150 L471 178 Q350 152 229 178 Z", "#e0b040", INK, 6); linie(x, [250, 104, 450, 104], 5, "#e0b040"); }   // Hotelpage (Folge 27)
    if (s.zylinder) { const zf = s.zylinder === true ? "#1a1a1e" : s.zylinder; pfad(x, "M250 150 L262 -120 Q350 -136 438 -120 L450 150 Z", verlauf(x, zf, 250, -130, 450, 150, 0.25, 0.8), INK, 10); pfad(x, "M256 100 L444 100 L448 150 L252 150 Z", s.zylinderBand ?? "#c8a030", INK, 6); pfad(x, "M160 160 Q350 120 540 160 Q350 196 160 160 Z", zf, INK, 9); }
    if (s.krone) pfad(x, "M240 140 L230 40 L290 90 L350 20 L410 90 L470 40 L460 140 Z", verlauf(x, "#ffd23a", 230, 20, 470, 140, 0.3, 0.8), INK, 9);
    if (s.helm) { const hf = s.helm; pfad(x, "M180 210 Q186 70 350 64 Q514 70 520 210 Z", verlauf(x, hf, 200, 60, 500, 210, 0.3, 0.8), INK, 10); pfad(x, "M150 206 Q350 186 550 206 L550 228 Q350 214 150 228 Z", dunkel(hf, 0.85), INK, 8); linie(x, [350, 70, 350, 200], 8); }
    if (s.propeller) { pfad(x, "M180 220 Q186 90 350 84 Q514 90 520 220 Q350 196 180 220 Z", "#2a6ae8", INK, 10); pfad(x, "M180 220 Q186 90 350 84 L350 206 Q260 208 180 220 Z", "#e83a3a", INK, 8); linie(x, [350, 84, 350, 40], 8); const w = Math.sin((t || 0) * 12); pfad(x, `M${350 - 90 * w} 36 Q350 20 ${350 + 90 * w} 36 Q350 52 ${350 - 90 * w} 36 Z`, "#ffd23a", INK, 6); }
    if (s.kochmuetze) { pfad(x, "M226 214 L236 120 Q180 100 200 50 Q240 10 290 40 Q330 -10 390 30 Q450 0 490 50 Q520 100 464 120 L474 214 Z", "#ffffff", INK, 10); linie(x, [240, 170, 460, 170], 6, "#d8d8d8"); }
    if (s.stahlhelm) { const hf = s.stahlhelm; pfad(x, "M164 242 Q160 58 350 52 Q540 58 536 242 Q350 206 164 242 Z", verlauf(x, hf, 200, 50, 500, 240, 0.25, 0.85), INK, 10); pfad(x, "M150 236 Q350 196 550 236 L552 258 Q350 222 148 258 Z", dunkel(hf, 0.8), INK, 8);   // US-Stahlhelm 1944 (22.12.)
      for (let k = 0; k < 9; k++) linie(x, [196 + k * 38, 120 + Math.abs(k - 4) * 14, 214 + k * 34, 200], 3); }
    if (s.ritterhelm) { pfad(x, "M168 330 Q150 110 350 96 Q550 110 532 330 L500 330 Q500 236 350 232 Q200 236 200 330 Z", verlauf(x, "#b8bcc8", 200, 90, 500, 330, 0.35, 0.7), INK, 10); linie(x, [250, 170, 450, 170], 8); pfad(x, "M330 96 Q350 20 420 10 Q380 60 372 98 Z", "#e8343a", INK, 8); }
    if (s.pudel) { const mf = s.pudel; kreis(x, 350, 42, 40, mix(mf, "#ffffff", 0.7), 9); pfad(x, "M178 214 Q180 66 350 60 Q520 66 522 214 Z", verlauf(x, mf, 200, 60, 500, 214, 0.2, 0.75), INK, 10); for (let i = 0; i < 5; i++) linie(x, [230 + i * 60, 96 + Math.abs(i - 2) * 16, 222 + i * 64, 176], 5, dunkel(mf, 0.7));   // Wintermütze mit Bommel (22.12.)
      pfad(x, "M166 192 Q350 158 534 192 Q546 220 532 246 Q350 208 168 246 Q154 220 166 192 Z", mix(mf, "#ffffff", 0.45), INK, 9); }
    if (s.wickler && !hinten) for (const [cx, cy, r, f] of [[236, 128, -0.5, 0], [312, 92, -0.15, 1], [392, 92, 0.15, 2], [466, 128, 0.5, 3]]) { x.save(); x.translate(cx, cy); x.rotate(r); const wf = s.wickler[f % s.wickler.length]; x.beginPath(); x.roundRect(-38, -21, 76, 42, 14); x.fillStyle = wf; x.fill(); x.strokeStyle = INK; x.lineWidth = 8; x.stroke(); for (const o of [-16, 0, 16]) linie(x, [o, -14, o, 14], 4, dunkel(wf, 0.7)); x.restore(); }
    if (s.an?.zipfel) { const zf = s.zipfelFarbe ?? "#f4f4f4"; pfad(x, "M180 214 Q200 40 380 60 Q540 84 628 236 Q540 170 476 176 Q506 210 520 214 Z", verlauf(x, zf, 200, 60, 560, 220, 0.2, 0.86), INK, 10); pfad(x, "M168 200 Q350 170 532 200 L532 246 Q350 214 168 246 Z", mix(zf, "#ffffff", 0.6), INK, 9); kreis(x, 630, 246, 32, "#ffffff", 9); }
    if (s.ohrenschuetzer) for (const d of [-1, 1]) ellipse(x, 350 + d * 186, 312, 34, 50, s.ohrenschuetzer, 9);
    if (s.an?.stoepsel && !hinten) for (const d of [-1, 1]) ellipse(x, 350 + d * 184, 306, 22, 15, "#ffd23a", 7);
    if (s.nikolaus) { pfad(x, "M180 214 Q200 40 380 60 Q520 80 600 200 Q520 150 470 170 Q500 210 520 214 Z", "#e2283a", INK, 10); pfad(x, "M168 200 Q350 170 532 200 L532 246 Q350 214 168 246 Z", "#ffffff", INK, 9); kreis(x, 606, 206, 34, "#ffffff", 9); }
    x.restore(); });
  x.restore();
  for (const n of ["R", "L"]) if (G.arme[n].vorn && !hinten) armZug(n);   // Hand vor dem Gesicht (Finger am Mund, Hand am Kinn)
  // 5) Symbole am Kopf
  const sym = [...(GES[p.ges]?.extra ?? []).filter(e => !["glanz", "traenen", "ringe"].includes(e)), ...(p.symbol ? [].concat(p.symbol) : [])];
  for (const e of sym) symbol(x, e, kx, ky, kr, t); };

// ---------- Gesicht ----------
const gesicht = (x, kx, ky, k, kr, s, p, t) => { gesPruefen(p.ges); const g = { ...(GES[p.ges] ?? GES.froh) }; if (p.mund) g.mund = GES[p.mund]?.mund ?? p.mund;
  const seite = p.seite, fx = seite * kr * 0.28; x.save(); x.translate(kx + fx, ky); x.scale(k, k); x.lineCap = x.lineJoin = "round";
  const bx = (p.blickX ?? g.blickX ?? 0) + seite * 0.5, byy = p.blickY ?? g.blickY ?? 0, pup = g.pupille ?? 1;
  const neu = FIGURSTIL.neu, lidZu = neu && p.blinzeln !== false ? p.lid ?? 0 : 0, hebt = (p.nick ?? 0) * 8 - lidZu * 4;
  const blink = !neu && p.blinzeln !== false && ((t + (s.seed ?? 0)) % (3.1 + (s.seed ?? 0) % 1.7)) < 0.12;
  const augen = Array.isArray(g.augen) ? g.augen : [g.augen, g.augen];
  // Wangen
  if (g.wangen && !s.ohneWangen) { x.fillStyle = `rgba(242,130,130,${0.32 * g.wangen})`; for (const d of [-1, 1]) { x.beginPath(); x.ellipse(d * 92, 54, 24, 12, 0, 0, 7); x.fill(); } }
  if (g.extra?.includes("ringe")) { x.strokeStyle = "rgba(110,80,130,0.5)"; x.lineWidth = 6; for (const d of [-1, 1]) { x.beginPath(); x.arc(d * 58, 26, 22, 0.2 * Math.PI, 0.8 * Math.PI); x.stroke(); } }
  for (let i = 0; i < 2; i++) { const d = i ? 1 : -1, ex = d * 58, ey = 0, schmal = 1 - Math.abs(seite) * (d * seite < 0 ? 0.22 : 0); let art = augen[i];
    if ((blink || lidZu > 0.75) && ["offen", "halb", "weit", "traurig"].includes(art)) art = "blinzeln";
    x.save(); x.translate(ex, ey); x.scale(schmal, 1);
    const weiss = (rx, ry) => ellipse(x, 0, 0, rx, ry, "#ffffff", 7);
    const pupille = (r) => { const ox = bx * 9 + 5, oy = byy * 9 + 5; kreis(x, ox, oy, r * pup, INK, 0); kreis(x, ox + 4, oy - 4, 3.6, "#ffffff", 0); };
    if (s.punktAugen && ["offen", "halb", "weit", "traurig"].includes(art)) { const ox = bx * 7, oy = byy * 7 + (art === "offen" || art === "weit" ? 0 : 4), r = art === "weit" ? 15 : 12.5; ellipse(x, ox, oy, r, r * 1.22, INK, 0); kreis(x, ox + 4, oy - 6, 3.4, "#ffffff", 0);   // Punktaugen (24.12., Option punktAugen)
      if (art === "halb") linie(x, [-20, -11, 20, -11], 7); else if (art === "traurig") linie(x, [18 * d, -6, -18 * d, -19], 7); }
    else if (art === "offen") { weiss(21, 28); pupille(10.5); }
    else if (art === "halb" || art === "traurig") { const rx = 21, ry = 26; weiss(rx, ry); pupille(10.5);
      const lid = art === "halb" ? `M-30 ${g.schwer ? 2 : -8} Q0 ${g.schwer ? -6 : -20} 30 ${g.schwer ? 2 : -8} L30 -40 L-30 -40 Z` : `M${30 * d} -2 L${-30 * d} -18 L${-30 * d} -40 L${30 * d} -40 Z`;
      x.save(); x.beginPath(); x.ellipse(0, 0, rx - 3, ry - 3, 0, 0, 7); x.clip(); x.fillStyle = mix(s.kopf, "#e0d6d0", 0.35); x.fill(new Path2D(lid)); x.restore(); ellipse(x, 0, 0, rx, ry, null, 7);
      if (art === "halb") bogen(x, [-21, g.schwer ? 2 : -8], [0, g.schwer ? -6 : -20], [21, g.schwer ? 2 : -8], 7); else linie(x, [20 * d, -3, -20 * d, -16], 7); }
    else if (art === "weit") { weiss(27, 33); pupille(9); }
    else if (art === "zu_froh") bogen(x, [-20, 8], [0, -18], [20, 8], 8);
    else if (art === "zu") bogen(x, [-20, -2], [0, 16], [20, -2], 8);
    else if (art === "blinzeln") { linie(x, [-20, 2, 20, 2], 8); }
    else if (art === "kneif") linie(x, [-d * 20, -16, d * 14, 0, -d * 20, 16], 8);
    else if (art === "herz") herz(x, 0, 2, 1.35);
    else if (art === "x") { linie(x, [-16, -16, 16, 16], 8); linie(x, [16, -16, -16, 16], 8); }
    else if (art === "stern") stern(x, 0, 0, 28, "#ffd23a", 5);
    else if (art === "spirale") { x.beginPath(); for (let a = 0; a < 14; a += 0.2) { const r = a * 1.9; x.lineTo(Math.cos(a + t * 6) * r, Math.sin(a + t * 6) * r); } x.strokeStyle = INK; x.lineWidth = 5; x.stroke(); }
    if (lidZu > 0.02 && !s.punktAugen && ["offen", "halb", "weit", "traurig"].includes(art)) { const [rx, ry] = art === "weit" ? [27, 33] : art === "offen" ? [21, 28] : [21, 26], uy = -ry + 2 * ry * lidZu;   // Lid fährt über das Auge
      x.save(); x.beginPath(); x.ellipse(0, 0, rx + 1, ry + 1, 0, 0, 7); x.clip(); x.fillStyle = dunkel(s.kopf, 0.8); x.fillRect(-40, -44, 80, uy + 44); linie(x, [-40, uy, 40, uy], 7); x.restore(); ellipse(x, 0, 0, rx, ry, null, 7); }
    x.restore();
    // Augenbraue
    const [hb, nb] = i ? [g.brauen[2], g.brauen[3]] : [g.brauen[0], g.brauen[1]], by = -54 - hb - hebt;
    const innen = [ex - d * 30, by + nb * 14], aussen = [ex + d * 32, by - nb * 14]; bogen(x, innen, [ex, Math.min(innen[1], aussen[1]) - 10], aussen, 10);
  }
  if (g.extra?.includes("traenen")) for (const d of [-1, 1]) { x.fillStyle = "#5ab8f0"; x.strokeStyle = INK; x.lineWidth = 4; const w = Math.sin(t * 8 + d) * 3; x.beginPath(); x.moveTo(d * 58 - 10, 14); x.quadraticCurveTo(d * 64 + w, 80, d * 58 + 10, 150); x.lineTo(d * 58 + 26, 150); x.quadraticCurveTo(d * 74 + w, 80, d * 58 + 10, 14); x.closePath(); x.fill(); x.stroke(); }
  if (s.schnurrbart) { const sb = s.schnurrbart === true ? (s.haare ?? "#5a3418") : s.schnurrbart; pfad(x, "M0 52 Q-30 40 -60 62 Q-36 74 0 64 Q36 74 60 62 Q30 40 0 52 Z", sb, INK, 6); }
  if (s.nase) ellipse(x, 0, 36, 24, 22, s.nase === true ? "#ff2a3a" : s.nase, 6);
  // Mund
  const m = g.mund, my = 84; x.save(); x.translate(seite * 6, 0);
  const mf = neu && (p.spricht || p.ges === "reden") ? p.mundform : null;
  if (mf) { const e = ({ lachen: 9, froh: 7, grinsen: 9, begeistert: 9, stolz: 6, zwinkern: 7, cool: 5, reden: 5, idee: 7, schadenfroh: 7, traurig: -8, weinen: -9, angst: -6, panik: -6, schwitzen: -5, wuetend: -5, schreien: -5 })[p.ges] ?? 0, bb = mf.w / 2, hh = mf.h;
    if (hh < 6) bogen(x, [-bb, my + 2 - e], [0, my + 6 + e], [bb, my + 2 - e], 9);
    else { const d = `M${-bb} ${my + 2 - e} Q0 ${my - 5 - Math.max(0, -e)} ${bb} ${my + 2 - e} Q${bb * 0.95} ${my + hh} 0 ${my + hh + 2} Q${-bb * 0.95} ${my + hh} ${-bb} ${my + 2 - e} Z`; pfad(x, d, "#3a1218", null, 0); x.save(); x.clip(new Path2D(d));
      if (mf.u && hh > 18) ellipse(x, 0, my + hh + 1, bb * 0.62, hh * 0.36, "#ef6a7a", 0); if (mf.z) { x.fillStyle = "#ffffff"; x.fillRect(-bb, my - 10, bb * 2, 10 + Math.min(9, hh * 0.45)); } x.restore(); pfad(x, d, null, INK, 7); } }
  else if (m === "laecheln") bogen(x, [-42, my - 10], [0, my + 26], [44, my - 14], 9);
  else if (m === "smirk") { bogen(x, [-48, my - 6], [0, my + 18], [54, my - 24], 9); pfad(x, `M-20 ${my + 4} Q10 ${my + 14} 40 ${my - 12} Q10 ${my + 2} -20 ${my + 4} Z`, "#ffffff", INK, 5); bogen(x, [50, my - 26], [58, my - 26], [60, my - 16], 6); }
  else if (m === "grinsen") { pfad(x, `M-52 ${my - 14} Q0 ${my + 52} 52 ${my - 14} Z`, INK, INK, 6); pfad(x, `M-44 ${my - 10} L44 ${my - 10} L38 ${my + 6} L-38 ${my + 6} Z`, "#ffffff", null, 0); }
  else if (m === "lachen") { pfad(x, `M-56 ${my - 18} Q0 ${my + 80} 56 ${my - 18} Z`, INK, INK, 6); x.save(); x.clip(new Path2D(`M-56 ${my - 18} Q0 ${my + 80} 56 ${my - 18} Z`)); ellipse(x, 0, my + 36, 30, 20, "#ef6a7a", 0); x.fillStyle = "#fff"; x.fillRect(-50, my - 20, 100, 14); x.restore(); }
  else if (m === "o") ellipse(x, 0, my + 6, 17, 22, INK, 0);
  else if (m === "klein_o") ellipse(x, 0, my + 6, 9, 10, INK, 0);
  else if (m === "reden") { pfad(x, `M-26 ${my - 4} Q0 ${my - 10} 26 ${my - 4} Q22 ${my + 26} 0 ${my + 26} Q-22 ${my + 26} -26 ${my - 4} Z`, INK, INK, 4); ellipse(x, 0, my + 18, 12, 6, "#ef6a7a", 0); }
  else if (m === "flach") linie(x, [-28, my + 4, 28, my + 4], 9);
  else if (m === "flach_seite") linie(x, [-10, my + 4, 36, my - 2], 9);
  else if (m === "traurig") bogen(x, [-36, my + 18], [0, my - 14], [36, my + 18], 9);
  else if (m === "heulen") { pfad(x, `M-44 ${my + 22} Q0 ${my - 30} 44 ${my + 22} Q0 ${my + 10} -44 ${my + 22} Z`, INK, INK, 6); ellipse(x, 0, my + 12, 14, 6, "#ef6a7a", 0); }
  else if (m === "wellig") { x.beginPath(); for (let i = 0; i <= 8; i++) x.lineTo(-40 + i * 10, my + 6 + (i % 2 ? -7 : 7)); x.strokeStyle = INK; x.lineWidth = 7; x.stroke(); }
  else if (m === "schrei") { ellipse(x, 0, my + 18, 34, 42, INK, 0); x.save(); x.beginPath(); x.ellipse(0, my + 18, 34, 42, 0, 0, 7); x.clip(); x.fillStyle = "#fff"; x.fillRect(-34, my - 24, 68, 12); ellipse(x, 0, my + 50, 22, 14, "#ef6a7a", 0); x.restore(); }
  else if (m === "zaehne") { pfad(x, `M-40 ${my - 10} h80 q8 0 8 8 v22 q0 8 -8 8 h-80 q-8 0 -8 -8 v-22 q0 -8 8 -8 z`, "#ffffff", INK, 7); linie(x, [-48, my + 4, 48, my + 4], 4); for (const xx of [-20, 0, 20]) linie(x, [xx, my - 10, xx, my + 18], 4); }
  else if (m === "zunge") { bogen(x, [-40, my - 4], [0, my + 20], [40, my - 4], 9); pfad(x, `M2 ${my + 8} q2 32 18 30 q16 -2 10 -34 z`, "#ef6a7a", INK, 5); }
  x.restore(); x.restore(); };

// ---------- Comic-Symbole ----------
const symbol = (x, e, kx, ky, kr, t) => { const w = Math.sin(t * 6) * 4;
  if (e === "!!") text(x, "!!", kx + kr * 1.05, ky - kr * 0.95 + w, kr * 0.85, "#ff2a2a");
  else if (e === "?") text(x, "?", kx + kr * 1.0, ky - kr * 1.0 + w, kr * 0.9, "#ffd23a");
  else if (e === "schweiss") tropfen(x, kx + kr * 0.92, ky - kr * 0.55 + Math.abs(w) * 2, kr / 110);
  else if (e === "schweiss2") tropfen(x, kx - kr * 0.95, ky - kr * 0.4 + Math.abs(w), kr / 140);
  else if (e === "wut") { x.save(); x.translate(kx + kr * 0.72, ky - kr * 0.82); x.scale(kr / 182, kr / 182); x.strokeStyle = "#e8243a"; x.lineWidth = 11; x.lineCap = "round";
    for (const r of [0, 1, 2, 3]) { x.save(); x.rotate(r * Math.PI / 2); x.beginPath(); x.moveTo(8, 8); x.quadraticCurveTo(30, 6, 34, 30); x.stroke(); x.restore(); } x.restore(); }
  else if (e === "zzz") { const q = (t * 0.6) % 1; text(x, "Z", kx + kr * 0.9, ky - kr * 0.9, kr * 0.42, "#9ad0ff"); text(x, "z", kx + kr * 1.25, ky - kr * 1.3 - q * 20, kr * 0.32, "#9ad0ff"); }
  else if (e === "herzen") for (let i = 0; i < 3; i++) { const q = (t * 0.5 + i / 3) % 1; herz(x, kx + (i - 1) * kr * 0.7 + Math.sin(t * 2 + i) * 10, ky - kr * (1.1 + q * 0.7), kr / 130 * (1 - q * 0.3)); }
  else if (e === "sterne") for (let i = 0; i < 4; i++) { const a = t * 3 + i * Math.PI / 2; stern(x, kx + Math.cos(a) * kr * 0.95, ky - kr * 1.02 + Math.sin(a) * kr * 0.22, kr * 0.13, "#ffd23a", 4); }
  else if (e === "idee") { x.save(); x.translate(kx + kr * 0.15, ky - kr * 1.45); x.scale(kr / 182, kr / 182); x.strokeStyle = "#ffe25a"; x.lineWidth = 8; for (let i = 0; i < 7; i++) { const a = -Math.PI + i * Math.PI / 6; linie(x, [Math.cos(a) * 66, Math.sin(a) * 66, Math.cos(a) * 92, Math.sin(a) * 92], 8, "#ffcf2a"); }
    pfad(x, "M-40 0 Q-46 -52 0 -56 Q46 -52 40 0 Q24 20 22 40 L-22 40 Q-24 20 -40 0 Z", "#fff07a", INK, 8); pfad(x, "M-20 40 h40 v22 q-20 10 -40 0 z", "#b8b8c0", INK, 6); x.restore(); }
  else if (e === "noten") for (let i = 0; i < 2; i++) { const q = (t * 0.7 + i / 2) % 1; text(x, i ? "♫" : "♪", kx + kr * (0.9 + i * 0.35), ky - kr * (0.8 + q * 0.8), kr * 0.4, "#ffd23a"); } };

// ---------- Pose-Zustand ----------
const NULLPOSE = { phase: 0, lauf: 0, renn: 0, sitz: 0, liegen: 0, kopfNeig: 0, kopfDreh: 0, armL: 0, armR: 0, armLz: 0, armRz: 0, ges: "froh", huepf: 0, atmen: 0, neig: 0, kipp: 0,
  handL: null, handR: null, symbol: null, blickX: null, blickY: null, mund: null, seite: null, blinzeln: true };

// ---------- Figur (Pappfigur in der Welt) ----------
let SEED = 0;
export const figur2d = (o = {}) => { const s = spec(o); s.seed = (SEED++ * 0.737) % 1 * 3;
  const aufl = o.aufloesung ?? (o.kind ?? (o.skala ?? 1) < 0.85 ? 1.15 : 1.0);
  const c = document.createElement("canvas"); c.width = Math.round(1024 * aufl); c.height = Math.round(1024 * aufl * BH / BW);
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; tex.minFilter = THREE.LinearMipmapLinearFilter;
  const geo = new THREE.PlaneGeometry(BW * U, BH * U); geo.translate((BW / 2 + BOX.x0) * U, (BH / 2 - BOX.y1) * U, 0);   // Füße (0/0 im Design) = Ursprung
  const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: 0.03, side: THREE.DoubleSide, toneMapped: true });
  const mesh = new THREE.Mesh(geo, mat); mesh.rotation.order = "YXZ"; mesh.renderOrder = 2; mesh.layers.set(1);   // Ebene 1: keine Comic-Weltlinien über der Figur
  const f = new THREE.Group(); f.add(mesh);
  const blob = new THREE.Mesh(new THREE.PlaneGeometry(3.0, 1.6).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: schattenTex(), transparent: true, depthWrite: false, opacity: 0.85 })); blob.position.y = 0.03; f.add(blob);
  f.userData = { zwei: true, s, p: { ...NULLPOSE }, mesh, c, x: c.getContext("2d"), tex, mat, blob, schluessel: "", skala: s.sk, kopfG: new THREE.Object3D(), armL: new THREE.Object3D(), armR: new THREE.Object3D(), koerper: new THREE.Object3D() };
  f.add(f.userData.kopfG, f.userData.armL, f.userData.armR, f.userData.koerper);
  if (FIGURSTIL.neu) { const sg = geo.clone().rotateX(-Math.PI / 2), sm = new THREE.Mesh(sg, new THREE.MeshBasicMaterial({ map: tex, color: 0x05070f, transparent: true, opacity: 0.34, depthWrite: false, alphaTest: 0.03, side: THREE.DoubleSide, toneMapped: false }));   // Schlagschatten: dieselbe Zeichnung liegt am Boden
    sm.layers.set(1); sm.renderOrder = 1; sm.position.y = 0.05; f.add(sm); f.userData.schlag = sm; f.userData.proben = []; }
  f.scale.setScalar(0.9 * s.sk); return f; };
let SCHATTEN = null;
const schattenTex = () => { if (SCHATTEN) return SCHATTEN; const c = document.createElement("canvas"); c.width = c.height = 128; const x = c.getContext("2d"); const g = x.createRadialGradient(64, 64, 4, 64, 64, 62); g.addColorStop(0, "rgba(0,0,0,0.6)"); g.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return SCHATTEN = new THREE.CanvasTexture(c); };

// Zeit, Wortzeiten und Schattenrichtung setzt folge.js (neuer Look)
export const LEBEN = { t: 0, probe: -1, spur: null, betont: [], sonne: null };
export const pose2d = (f, o = {}) => { const u = f.userData; if (!FIGURSTIL.neu) { u.p = { ...NULLPOSE, ...o }; return; }
  let p = { ...NULLPOSE, ...o, zR: o.zielR ?? null, zL: o.zielL ?? null, gR: o.zielR ? 1 : 0, gL: o.zielL ? 1 : 0 };
  if (LEBEN.probe >= 0) { u.proben[LEBEN.probe] = p; u.p = p; return; }
  const t = LEBEN.t, sd = u.s.seed;
  if (u.proben.length) { const pr = u.proben; for (let i = 0; i < Bw.N; i++) if (!pr[i]) pr[i] = null; pr[Bw.VOR] = p; for (let i = Bw.VOR + 1; i < Bw.N; i++) pr[i] ??= pr[i - 1]; for (let i = Bw.VOR - 1; i >= 0; i--) pr[i] ??= pr[i + 1];
    const g = Bw.glaetten(p, pr); g.zR ??= pr.find(q => q.zR)?.zR ?? null; g.zL ??= pr.find(q => q.zL)?.zL ?? null; p = g; }
  // Leben im Stand: Atmen, Gewicht verlagern, Lider, Blicksprünge
  const angst = ["angst", "panik", "geschockt", "schwitzen"].includes(p.ges), schlaeft = p.liegen > 0.5 || p.ges === "schlaf"; p.atmen = (angst ? 1.4 : 0.7) * t + sd * 2; p.atem = Math.sin(2 * Math.PI * (angst ? 0.5 : 0.25) * t + sd * 5);
  if (!schlaeft) { p.kipp += 0.016 * Math.sin(2 * Math.PI * 0.11 * t + sd * 4) + 0.009 * Math.sin(2 * Math.PI * 0.19 * t + sd * 9); p.kopfNeig += 0.05 * Math.sin(2 * Math.PI * 0.13 * t + sd * 7); }
  p.lid = Math.max(Bw.lid(t, sd, angst ? 5.5 : 3.2), p.wechsel === null || p.wechsel === undefined ? 0 : Bw.lidAt(p.wechsel + 0.085));
  if (p.blickX === null && !angst && !Array.isArray(GES[p.ges]?.augen) && GES[p.ges]?.blickX === undefined) p.blickX = Bw.blickSprung(t, sd);
  if (p.spricht || p.ges === "reden") { p.mundform = LEBEN.spur ? Bw.mundBei(LEBEN.spur, t) : null; p.nick = Bw.nicken(LEBEN.betont, t); if (p.mundform === null && p.ges === "reden") p.ges = "froh"; }
  u.stauch = Bw.stauchen(p.wechsel, p.schock) + 0.006 * p.atem; u.p = p; };

// Ausrichten zur Kamera: Pappfigur dreht sich um die Hochachse zur Kamera und neigt sich leicht nach oben; Blickseite aus der Drehung der Figur
const V1 = new THREE.Vector3(), V2 = new THREE.Vector3(), LA = new THREE.Vector3(), LC = new THREE.Vector3(), LN = new THREE.Vector3(), LO = new THREE.Vector3(), LR = new THREE.Vector3(), LM = new THREE.Matrix4(), LQ = new THREE.Quaternion();
export const ausrichten = (f, cam) => { const u = f.userData, m = u.mesh; f.updateMatrixWorld(true); const wp = f.getWorldPosition(V1);
  const dx = cam.position.x - wp.x, dz = cam.position.z - wp.z, dist = Math.hypot(dx, dz) || 1e-4, yaw = Math.atan2(dx, dz);
  const fy = f.rotation.y, fwdX = Math.sin(fy), fwdZ = Math.cos(fy), tx = dx / dist, tz = dz / dist;
  const vorn = fwdX * tx + fwdZ * tz, rechts = fwdX * tz - fwdZ * tx;   // Bild-rechts = (tz, −tx)
  const p = u.p; p.hinten = vorn < -0.35; p.seite = p.seite ?? Math.max(-1, Math.min(1, (p.hinten ? -1 : 1) * rechts * 1.25 + p.kopfDreh * 0.8));
  if (FIGURSTIL.neu) { const q = u.stauch ?? 0; m.scale.set(1 / (1 + q), 1 + q, 1);
    if (u.schlag) { const so = LEBEN.sonne; u.schlag.visible = !!so && !p.liegen; if (so) { const wy = Math.atan2(so.x, so.z) - fy; u.schlag.rotation.y = wy; u.schlag.scale.set(1, 1, Math.min(1.5, so.lang)); } } }
  const sk = f.scale.y || 1, dy = cam.position.y - (wp.y + 2.6 * sk), pitch = Math.atan2(dy, dist);
  m.rotation.set(0, 0, 0); m.rotation.y = yaw - fy; m.rotation.x = -Math.max(-0.5, Math.min(0.7, pitch)) * 0.55; m.position.set(0, 0, 0);
  if (FIGURSTIL.neu && p.liegen > 0.5) {   // neuer Look: liegt wirklich in der Achse des Betts, Bildebene zur Kamera, auch von oben richtig (22.12.)
    const ky = -prop(u.s).ky, A = LA.set(-fwdX, 0, -fwdZ), C = LC.copy(wp).addScaledVector(A, ky * U * sk), n = LN.subVectors(cam.position, C).normalize(); C.y += sk * (0.2 + 0.5 * (1 - Math.max(0, n.y))); n.subVectors(cam.position, C).normalize();
    const o = LO.copy(A).addScaledVector(n, -A.dot(n)), len = o.length(); if (len > 1e-3) o.normalize(); else o.set(0, 1, 0); const r = LR.crossVectors(o, n), sy = Math.max(0.5, len), vor = FIGURSTIL.vor === 0 ? 0 : 1.1, dc = cam.position.distanceTo(C), kl = Math.max(0.5, (dc - vor) / dc);
    m.quaternion.setFromRotationMatrix(LM.makeBasis(r, o, n)); m.quaternion.premultiply(LQ.copy(f.getWorldQuaternion(LQ)).invert()); m.scale.set(kl, kl * sy, 1);
    C.addScaledVector(n, dc * (1 - kl)).addScaledVector(o, -ky * U * sk * kl * sy); m.position.copy(f.worldToLocal(C)); p.liegeWinkel = 0; p.hinten = false; p.seite = p.liegeSeite ?? 0; if (u.schlag) u.schlag.visible = false; m.updateMatrixWorld(true); return; }
  if (p.liegen > 0.5) {   // liegend: Kopf zeigt (wie bei den Blockfiguren) nach lokal −z
    const hs = -(fwdX * tz - fwdZ * tx); p.liegeWinkel = hs >= 0 ? Math.PI / 2 : -Math.PI / 2; m.rotation.x = -Math.max(0, Math.min(0.9, pitch)) * 0.8;
    m.position.set(0, (0.55 - 520 * U * Math.cos(m.rotation.x)) , -2.8); }
  else p.liegeWinkel = 0;
  if (FIGURSTIL.neu && FIGURSTIL.vor) { const w = V2.set(wp.x, wp.y + 2.4 * sk, wp.z), dc = cam.position.distanceTo(w), v = Math.min(FIGURSTIL.vor, dc * 0.15), kl = (dc - v) / dc;   // Pappfigur ein Stück zur Kamera, gleich groß im Bild: steckt nicht in Wänden (22.12.)
    m.scale.multiplyScalar(kl); w.copy(wp).lerp(cam.position, 1 - kl); m.position.copy(f.worldToLocal(w)); }
  m.updateMatrixWorld(true);
  if (FIGURSTIL.neu) for (const k of ["zR", "zL"]) if (p[k]?.isVector3) { const v = m.worldToLocal(p[k].clone()); p[k] = [v.x / U, -v.y / U]; } };

// Punkt der Zeichnung (Design) → Welt
const designZuWelt = (f, px, py) => { const m = f.userData.mesh, p = f.userData.p; let x = px, y = py;
  if (p.liegeWinkel) { const a = p.liegeWinkel, cx = 0, cy = -520; const dx = x - cx, dy = y - cy; x = cx + dx * Math.cos(a) - dy * Math.sin(a); y = cy + dx * Math.sin(a) + dy * Math.cos(a); }
  return m.localToWorld(new THREE.Vector3(x * U, -y * U, 0.03)); };
export const handPos2d = (f, rechts = true, cam) => { if (cam) ausrichten(f, cam); const G = layout(f.userData.s, f.userData.p), a = G.arme[rechts ? "R" : "L"]; return designZuWelt(f, a.h[0], a.h[1]); };
export const kopfPos2d = (f, cam) => { if (cam) ausrichten(f, cam);
  if (FIGURSTIL.neu && f.userData.p.liegen > 0.5) { f.updateMatrixWorld(true); return f.localToWorld(new THREE.Vector3(0, 0.6, prop(f.userData.s).ky * U)); }   // liegend: fester Punkt, unabhängig von der Kamera
  if (FIGURSTIL.neu && !f.userData.p.liegeWinkel) { const u = f.userData, m = u.mesh, sx = m.scale.x, sy = m.scale.y, rx = m.rotation.x, po = m.position.clone(); m.scale.set(1, 1, 1); m.position.set(0, 0, 0); m.rotation.x = 0; m.updateMatrixWorld(true); const P = prop(u.s);   // ruhiger Punkt für die Kamera: ohne Nicken, Atmen, Federn (sonst wackelt das Bild)
    const v = designZuWelt(f, 0, P.ky - u.p.huepf / U - (u.p.sitz > 0.5 ? 20 : 0)); m.scale.set(sx, sy, 1); m.position.copy(po); m.rotation.x = rx; m.updateMatrixWorld(true); return v; } const G = layout(f.userData.s, f.userData.p); return designZuWelt(f, G.kopf[0], G.kopf[1]); };

// Licht: Pappfiguren sind ungeschattet (flacher Zeichenstil); Helligkeit/Farbe folgt grob dem Szenenlicht (Tag/Abend/Nacht)
export const LICHT = { wert: null };
const lichtFarbe = (welt) => { if (LICHT.wert) return LICHT.wert; const h = welt.hemi, k = welt.key; const st = Math.min(0.9, Math.max(0.48, 0.38 + 0.33 * h.intensity + 0.1 * Math.min(2, k.intensity)));
  const c = new THREE.Color(1, 1, 1).lerp(h.color, 0.18).lerp(k.color, 0.1).multiplyScalar(st); const abend = welt.U?.uAbend?.value ?? 0; if (abend) c.lerp(new THREE.Color(1.0, 0.86, 0.72).multiplyScalar(st), 0.35 * abend); return c; };

// Pro Bild (folge.js, nach Kamera und allen Einstellungen): alle sichtbaren 2D-Figuren zeichnen und ausrichten
// Sticker-Rand (Comic-Look, Jonathan 21.12.: Figuren stechen heraus): weißer Rand + weicher Schatten um die ganze Figur
const sticker = (sc) => { const r = Math.max(2, 8 * sc), d = (dx, dy) => `drop-shadow(${dx.toFixed(1)}px ${dy.toFixed(1)}px 0 #ffffff)`;
  return [d(r, 0), d(-r, 0), d(0, r), d(0, -r), `drop-shadow(0 ${(r * 0.9).toFixed(1)}px ${(r * 1.8).toFixed(1)}px rgba(10,8,20,0.5))`].join(" "); };
export const alle = (figuren, cam, t, welt) => { const lf = lichtFarbe(welt);
  for (const f of figuren) { const u = f.userData; if (!u.zwei || !f.visible) continue; ausrichten(f, cam); u.mat.color.copy(lf); if (FIGURSTIL.neu) { u.kante = LEBEN.kante; u.blob.scale.setScalar(0.72); }
    const p = u.p, blinkPhase = ((t + u.s.seed) % (3.1 + u.s.seed % 1.7)) < 0.12;
    const key = (FIGURSTIL.neu ? (u.kante ?? "") : "") + (u.s.an ? JSON.stringify(u.s.an) : "") + JSON.stringify(p, FIGURSTIL.neu ? (k, v) => (typeof v === "number" ? Math.round(v * 500) / 500 : k === "wechsel" ? undefined : v) : undefined) + (blinkPhase ? "b" : "") + (needsT(u.s, p) ? Math.round(t * 30) : "");
    if (key !== u.schluessel) { u.schluessel = key; const x = u.x, c = u.c, sc = c.width / BW; x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, c.width, c.height);
      x.setTransform(sc, 0, 0, sc, -BOX.x0 * sc, -BOX.y0 * sc);
      if (FIGURSTIL.comic) { const o = u.off ?? (u.off = Object.assign(document.createElement("canvas"), { width: c.width, height: c.height })), ox = o.getContext("2d");
        ox.setTransform(1, 0, 0, 1, 0, 0); ox.clearRect(0, 0, o.width, o.height); ox.setTransform(sc, 0, 0, sc, -BOX.x0 * sc, -BOX.y0 * sc);
        if (p.liegeWinkel) { ox.translate(0, -520); ox.rotate(p.liegeWinkel); ox.translate(0, 520); }
        zeichneFigur(ox, u.s, p, t); x.setTransform(1, 0, 0, 1, 0, 0); x.filter = sticker(sc); x.drawImage(o, 0, 0); x.filter = "none"; }
      else if (FIGURSTIL.neu && u.kante) { const mk = () => Object.assign(document.createElement("canvas"), { width: c.width, height: c.height }), o = u.off ?? (u.off = mk()), ox = o.getContext("2d"), e = u.off2 ?? (u.off2 = mk()), ex = e.getContext("2d");
        ox.setTransform(1, 0, 0, 1, 0, 0); ox.clearRect(0, 0, o.width, o.height); ox.setTransform(sc, 0, 0, sc, -BOX.x0 * sc, -BOX.y0 * sc); if (p.liegeWinkel) { ox.translate(0, -520); ox.rotate(p.liegeWinkel); ox.translate(0, 520); } zeichneFigur(ox, u.s, p, t);
        ex.globalCompositeOperation = "copy"; ex.drawImage(o, 0, 0); ex.globalCompositeOperation = "source-in"; ex.fillStyle = u.kante; ex.fillRect(0, 0, e.width, e.height);
        x.setTransform(1, 0, 0, 1, 0, 0); const rr = 5.5 * sc; for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; x.drawImage(e, Math.cos(a) * rr, Math.sin(a) * rr); } x.drawImage(o, 0, 0); }
      else { if (p.liegeWinkel) { x.translate(0, -520); x.rotate(p.liegeWinkel); x.translate(0, 520); } zeichneFigur(x, u.s, p, t); }
      u.tex.needsUpdate = true; }
    u.blob.visible = !p.liegen; } };
const needsT = (s, p) => s.propeller || p.symbol || ["schwindelig", "ko", "weinen", "verliebt", "schlaf", "angst", "panik", "schwitzen", "peinlich", "geschockt", "verwirrt", "idee"].includes(p.ges);

// ---------- 2D-Menge (Rq.MENGE als Pappfiguren aus einem Atlas) ----------
const MV = 16, MP = 3, ZW = 240, ZH = Math.round(ZW * BH / BW), MC = 8, MR = Math.ceil(MV * MP / MC);
let MENGE2 = null;
const mengeVarianten = () => { const R = (i, a) => a[i % a.length];
  const hemd = ["#e8343a", "#2a8ae8", "#3ab85a", "#f0b020", "#8a4ae8", "#e86aa8", "#20b8b0", "#f07a2a", "#4a5ad8", "#c8c8d0", "#2a2a34", "#a8d84a", "#e8e0c8", "#d8402a", "#3a6a9a", "#ff9ac8"];
  const haare = ["#2a1a10", "#5a3418", "#e8c060", "#8a4a20", "#c8c8c8", "#1a1a1a", "#b85a2a", "#6a4a30"], fris = ["kurz", "strubbel", "zopf", "locken", "dutt", "stachel", "lang", "glatze"];
  return Array.from({ length: MV }, (_, i) => spec({ hemd: R(i, hemd), hose: R(i * 3 + 1, ["#2a3858", "#3a3a44", "#5a4a3a", "#1e2740", "#6a6a78"]), haare: R(i * 5 + 2, haare), frisur: R(i * 3, fris), kind: i % 5 === 3,
    haut: R(i * 7, ["#f0d4b8", "#e0b890", "#c89060", "#8a5a3a", "#f4dcc8"]), brille: i % 6 === 1, kappe: i % 7 === 2 ? R(i, ["#e8343a", "#2a6ae8"]) : null, bart: i % 9 === 4 ? "#6a4a30" : null, muster: i % 4 === 0 ? { hemd: R(i, ["streifen", "punkte", "karo"]) } : null, kapuze: i % 5 === 1 })); };
const mengeAufbauen = () => { const c = document.createElement("canvas"); c.width = MC * ZW; c.height = MR * ZH; const x = c.getContext("2d"); const vs = mengeVarianten(); const sc = ZW / BW;
  const posen = [{ ges: "froh", armL: 0, armR: 0 }, { ges: "lachen", armL: 2.9, armR: 2.9, armLz: 0.3, armRz: 0.3, handL: "offen", handR: "offen" }, { ges: "staunen", armL: 0.2, armR: 2.4, handR: "offen" }];
  const zelle = Object.assign(document.createElement("canvas"), { width: ZW, height: ZH }), zx = zelle.getContext("2d");
  vs.forEach((s, v) => posen.forEach((po, pi) => { const z = v * MP + pi, cx = (z % MC) * ZW, cy = Math.floor(z / MC) * ZH;
    zx.setTransform(1, 0, 0, 1, 0, 0); zx.clearRect(0, 0, ZW, ZH); zx.setTransform(sc, 0, 0, sc, -BOX.x0 * sc, -BOX.y0 * sc); zeichneFigur(zx, s, { ...NULLPOSE, ...po, seite: ((v * 37) % 7 - 3) / 6, hinten: false }, 0);
    x.setTransform(1, 0, 0, 1, 0, 0); if (FIGURSTIL.comic) x.filter = sticker(sc * 1.6); x.drawImage(zelle, cx, cy); x.filter = "none"; }));
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: 0.05, side: THREE.DoubleSide });
  mat.onBeforeCompile = (sh) => { sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nattribute float zelle;").replace("#include <uv_vertex>",
    `#include <uv_vertex>\n vMapUv = (vMapUv + vec2(mod(zelle, ${MC}.0), ${MR - 1}.0 - floor(zelle / ${MC}.0))) / vec2(${MC}.0, ${MR}.0);`); };
  const geo = new THREE.PlaneGeometry(BW * U, BH * U); geo.translate((BW / 2 + BOX.x0) * U, (BH / 2 - BOX.y1) * U, 0);
  return { tex, mat, geo, im: null }; };
export const menge2d = (scene, MENGE, daten, o) => { if (!MENGE2) MENGE2 = mengeAufbauen(); const M = MENGE2;
  if (!M.im) { M.im = new THREE.InstancedMesh(M.geo, M.mat, MENGE.length); M.im.frustumCulled = false; M.im.layers.set(1); M.zelle = new THREE.InstancedBufferAttribute(new Float32Array(MENGE.length), 1); M.geo.setAttribute("zelle", M.zelle); scene.add(M.im); }
  const { cam, groesse = 1, dx = 0, dz = 0, welt, t = 0, sichtbar = true } = o; M.im.visible = sichtbar; if (!sichtbar) return; M.mat.color.copy(lichtFarbe(welt));
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), nul = new THREE.Matrix4().makeScale(0, 0, 0), e = new THREE.Euler(0, 0, 0, "YXZ");
  MENGE.forEach((p, i) => { const d = daten[i]; if (!d) { M.im.setMatrixAt(i, nul); return; }
    const px = p.x + dx, pz = p.z + dz, yaw = Math.atan2(cam.position.x - px, cam.position.z - pz), dist = Math.hypot(cam.position.x - px, cam.position.z - pz), pitch = Math.atan2(cam.position.y - 2.5, dist);
    e.set(-Math.max(-0.4, Math.min(0.7, pitch)) * 0.5, yaw, Math.sin(t * 1.3 + p.ph) * 0.03); q.setFromEuler(e); v.set(px, d.y, pz); s.setScalar(0.9 * p.s * groesse); m.compose(v, q, s); M.im.setMatrixAt(i, m);
    const variante = i % MV, pose = d.hoch ? 1 : (Math.sin(t * 0.4 + p.ph * 3) > 0.92 ? 2 : 0); M.zelle.setX(i, variante * MP + pose); });
  M.im.instanceMatrix.needsUpdate = true; M.zelle.needsUpdate = true; };
// Eigene Menge einer Folge (z. B. 400 Nachbarn im Schlafanzug): specs = Figuren-Optionen, posen = Posen ({ wecker: true } malt einen Wecker in die rechte Hand); jede Pose auch von hinten.
//   const M = mengeEigen(scene, n, specs, posen); M.setzen([{ x, y, z, s, v (Figur), p (Pose), hinten, kipp } | null, …], cam, welt)
export const mengeEigen = (scene, n, optionen, posen, zw = 300) => { const vs = optionen.map(o => spec(o)), zh = Math.round(zw * BH / BW), PZ = posen.length * 2, SP = 16, RE = Math.ceil(vs.length * PZ / SP), sc = zw / BW;
  const c = Object.assign(document.createElement("canvas"), { width: SP * zw, height: RE * zh }), x = c.getContext("2d"), ze = Object.assign(document.createElement("canvas"), { width: zw, height: zh }), zx = ze.getContext("2d");
  vs.forEach((s, v) => posen.forEach((po, pi) => [false, true].forEach((hinten, h) => { const i = v * PZ + pi * 2 + h, p = { ...NULLPOSE, ...po, seite: ((v * 37) % 7 - 3) / 6, hinten }; zx.setTransform(1, 0, 0, 1, 0, 0); zx.clearRect(0, 0, zw, zh); zx.setTransform(sc, 0, 0, sc, -BOX.x0 * sc, -BOX.y0 * sc); zeichneFigur(zx, s, p, 0);
    if (po.wecker) { const [hx, hy] = layout(s, p).arme.R.h; for (const d of [-1, 1]) kreis(zx, hx + d * 34, hy - 74, 22, "#ffd23a", 8); kreis(zx, hx, hy - 34, 54, "#e8242e", 10); kreis(zx, hx, hy - 34, 36, "#fffaf0", 6); linie(zx, [hx, hy - 34, hx, hy - 58], 7); linie(zx, [hx, hy - 34, hx + 16, hy - 28], 7); }
    x.drawImage(ze, (i % SP) * zw, Math.floor(i / SP) * zh); })));
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: 0.05, side: THREE.DoubleSide });
  mat.onBeforeCompile = (sh) => { sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nattribute float zelle;").replace("#include <uv_vertex>", `#include <uv_vertex>\n vMapUv = (vMapUv + vec2(mod(zelle, ${SP}.0), ${RE - 1}.0 - floor(zelle / ${SP}.0))) / vec2(${SP}.0, ${RE}.0);`); }; mat.customProgramCacheKey = () => "mengeEigen" + RE;
  const geo = new THREE.PlaneGeometry(BW * U, BH * U); geo.translate((BW / 2 + BOX.x0) * U, (BH / 2 - BOX.y1) * U, 0); const zelle = new THREE.InstancedBufferAttribute(new Float32Array(n), 1); geo.setAttribute("zelle", zelle);
  const im = new THREE.InstancedMesh(geo, mat, n); im.frustumCulled = false; im.layers.set(1); im.visible = false; scene.add(im); const m = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), e = new THREE.Euler(0, 0, 0, "YXZ");
  return { im, setzen: (liste, cam, welt) => { im.visible = true; mat.color.copy(lichtFarbe(welt)); const l = liste.filter(Boolean).sort((a, b) => cam.position.distanceToSquared(v.set(b.x, b.y, b.z)) - cam.position.distanceToSquared(s.set(a.x, a.y, a.z)));   // hinten zuerst, damit die Ränder sauber überblenden
    l.forEach((d, i) => { const dx = cam.position.x - d.x, dz = cam.position.z - d.z, pitch = Math.atan2(cam.position.y - d.y - 2.5, Math.hypot(dx, dz)); e.set(-Math.max(-0.4, Math.min(0.7, pitch)) * 0.5, Math.atan2(dx, dz), d.kipp ?? 0); m.compose(v.set(d.x, d.y, d.z), q.setFromEuler(e), s.setScalar(0.9 * d.s)); im.setMatrixAt(i, m); zelle.setX(i, (d.v % vs.length) * PZ + d.p * 2 + (d.hinten ? 1 : 0)); });
    im.count = l.length; im.instanceMatrix.needsUpdate = true; zelle.needsUpdate = true; } }; };
export const menge2dAus = () => { if (MENGE2?.im) MENGE2.im.visible = false; };
