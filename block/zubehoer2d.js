// Zubehör für die 2D-Figuren (Jonathan 23.12.: „einprägsame Figuren, viele weitere Personen“). Wird von figuren2d.js aufgerufen, nichts hier läuft ohne neue Optionen.
//   koerper: "rund" | "muskel" | "lang" | "klein" | "breit" (Umriss!)   ·   kopfform: "ei" | "breit" | "schmal"
//   hut: Name aus HUETE   ·   extras: [Namen aus VORN]   ·   umhang: Farbe   ·   haelt / haeltL: Name aus HAND (rechte / linke Hand)
//   frisur zusätzlich: irokese | afro | bob | tolle | hochzopf | dreads | seitenscheitel | wild | kopftuch
// Alle Funktionen bekommen (x, h, …) – h = Zeichenhelfer aus figuren2d.js (pfad, kreis, ellipse, linie, bogen, verlauf, stern, text, dunkel, mix, INK).

export const KOERPER = {
  rund: { bw: 112, bwh: 158, kr: 164, arm: 296 },
  breit: { bw: 132, bwh: 138, kr: 156, arm: 300 },
  muskel: { bw: 158, bwh: 92, kr: 138, arm: 312, lw: 24 },
  lang: { kr: 138, ky: -1002, sy: -832, hy: -480, bw: 72, bwh: 70, arm: 372 },
  klein: { kr: 176, ky: -610, sy: -420, hy: -190, bw: 104, bwh: 122, arm: 212 },
};
export const KOPFFORM = { ei: [0.88, 1.1], breit: [1.14, 0.92], schmal: [0.82, 1.04] };

// ---------- Frisuren (Designraum: Kopfmitte 350/300, Radius 182) ----------
export const HAAR2 = {
  irokese: "M262 128 L236 20 L292 62 L306 -52 L352 40 L402 -56 L414 60 L468 14 L440 130 Q350 104 262 128 Z",
  afro: "M168 306 Q92 280 112 196 Q92 100 184 66 Q230 -22 332 0 Q420 -32 486 40 Q592 60 588 168 Q622 262 534 306 Q512 218 430 200 Q350 186 268 202 Q190 220 168 306 Z",
  bob: "M166 300 Q148 150 290 104 Q420 80 512 160 Q554 220 536 300 Q520 236 500 206 Q350 196 200 206 Q180 236 166 300 Z",
  tolle: "M174 284 Q158 170 214 130 Q170 40 330 16 Q500 -8 548 92 Q560 142 510 158 Q540 214 528 284 Q504 204 440 188 Q340 196 262 176 Q200 206 174 284 Z",
  hochzopf: "M172 292 Q160 150 296 110 Q428 92 508 166 Q544 222 530 292 Q500 214 424 198 Q360 214 306 200 Q236 214 172 292 Z",
  dreads: "M168 300 Q150 150 290 104 Q420 80 510 160 Q552 220 534 304 Q506 214 420 190 Q352 210 300 196 Q236 214 168 300 Z",
  seitenscheitel: "M172 300 Q156 140 300 100 Q460 80 520 180 Q546 230 530 296 Q516 240 492 214 Q360 232 236 150 Q196 220 172 300 Z",
  wild: "M160 320 L112 268 L150 236 L92 176 L160 164 L118 84 L206 108 L206 18 L280 76 L330 -12 L374 72 L452 4 L466 96 L556 62 L532 148 L604 170 L548 230 L590 280 L536 316 Q506 214 420 194 Q350 214 290 196 Q206 220 160 320 Z",
  kopftuch: "M160 330 Q140 130 350 104 Q560 130 540 330 Q520 236 470 206 Q350 170 230 206 Q180 236 160 330 Z",
};
export const HINTEN2 = {
  bob: "M166 280 Q140 400 176 476 Q230 500 262 470 L250 300 Z M534 280 Q560 400 524 476 Q470 500 438 470 L450 300 Z",
  hochzopf: "M316 122 Q250 20 330 -36 Q470 -70 520 40 Q548 130 612 190 Q500 196 440 120 Z",
  dreads: "M170 260 Q120 400 140 520 Q152 548 172 520 Q176 560 200 548 Q214 580 236 544 L256 300 Z M530 260 Q580 400 560 520 Q548 548 528 520 Q524 560 500 548 Q486 580 464 544 L444 300 Z",
  kopftuch: "M162 300 Q130 440 208 520 Q350 580 492 520 Q570 440 538 300 Z",
};
export const GLANZ2 = { afro: "M190 120 Q240 50 320 40 M400 34 Q450 40 490 80", bob: "M240 150 Q300 115 360 112 M410 112 Q450 120 480 150", tolle: "M250 90 Q310 48 390 44 M430 50 Q480 60 500 90", hochzopf: "M250 150 Q300 122 350 120",
  dreads: "M240 150 Q300 115 360 112", seitenscheitel: "M240 140 Q310 110 380 110 M420 116 Q460 126 490 160", kopftuch: "M210 180 Q270 132 340 126" };

// ---------- Hüte (gleicher Designraum) ----------
export const HUETE = {
  cowboy: (x, h, f = "#8a5a30") => { h.pfad(x, "M210 168 Q216 20 300 34 Q350 62 400 34 Q484 20 490 168 Z", h.verlauf(x, f, 210, 20, 490, 170, 0.25, 0.75), h.INK, 10); h.pfad(x, "M212 132 Q350 104 488 132 L490 168 Q350 140 210 168 Z", h.dunkel(f, 0.5), h.INK, 6); h.pfad(x, "M96 128 Q150 210 350 176 Q550 210 604 128 Q592 236 350 214 Q108 236 96 128 Z", h.verlauf(x, f, 100, 130, 600, 230, 0.15, 0.8), h.INK, 10); },
  pirat: (x, h, f = "#2a2430") => { h.pfad(x, "M124 196 Q150 40 350 24 Q550 40 576 196 Q470 128 350 150 Q230 128 124 196 Z", h.verlauf(x, f, 130, 20, 560, 190, 0.2, 0.8), h.INK, 10); h.bogen(x, [140, 176], [350, 92], [560, 176], 9, "#e8b830"); h.kreis(x, 350, 84, 24, "#ffffff", 5); h.kreis(x, 341, 82, 5, h.INK, 0); h.kreis(x, 359, 82, 5, h.INK, 0); h.linie(x, [318, 118, 382, 100], 8, "#ffffff"); h.linie(x, [318, 100, 382, 118], 8, "#ffffff"); },
  beanie: (x, h, f = "#e8343a") => { h.pfad(x, "M186 190 Q190 44 350 36 Q510 44 514 190 Z", h.verlauf(x, f, 190, 40, 510, 190, 0.2, 0.75), h.INK, 10); for (const d of [-90, -30, 30, 90]) h.linie(x, [350 + d, 74 + Math.abs(d) * 0.3, 350 + d * 1.2, 150], 4, h.dunkel(f, 0.7)); h.pfad(x, "M174 166 Q350 128 526 166 L530 214 Q350 178 170 214 Z", h.mix(f, "#ffffff", 0.25), h.INK, 9); },
  bommel: (x, h, f = "#2a8ae8") => { HUETE.beanie(x, h, f); h.kreis(x, 350, 22, 36, "#ffffff", 9); },
  baskenmuetze: (x, h, f = "#c8283a") => { h.pfad(x, "M168 176 Q110 60 300 48 Q540 30 560 130 Q566 190 500 180 Q350 142 210 186 Q180 192 168 176 Z", h.verlauf(x, f, 160, 50, 540, 190, 0.2, 0.75), h.INK, 10); h.linie(x, [340, 48, 350, 20], 12); },
  strohhut: (x, h, f = "#ecc870") => { h.pfad(x, "M222 170 Q224 56 350 50 Q476 56 478 170 Z", h.verlauf(x, f, 220, 50, 480, 170, 0.3, 0.8), h.INK, 10); h.pfad(x, "M222 132 Q350 108 478 132 L478 170 Q350 146 222 170 Z", "#d8402a", h.INK, 6); h.pfad(x, "M84 186 Q350 118 616 186 Q600 226 350 200 Q100 226 84 186 Z", h.verlauf(x, f, 90, 150, 600, 220, 0.2, 0.8), h.INK, 10); },
  detektiv: (x, h, f = "#6a5a48") => { h.pfad(x, "M220 166 Q222 44 300 44 Q350 70 400 44 Q478 44 480 166 Z", h.verlauf(x, f, 220, 40, 480, 170, 0.25, 0.75), h.INK, 10); h.pfad(x, "M220 128 Q350 104 480 128 L482 166 Q350 140 218 166 Z", "#1c1820", h.INK, 6); h.pfad(x, "M128 178 Q350 136 572 178 Q560 214 350 196 Q140 214 128 178 Z", h.verlauf(x, f, 130, 150, 560, 210, 0.15, 0.8), h.INK, 10); },
  kapitaen: (x, h, f = "#ffffff") => { h.pfad(x, "M168 140 Q180 40 350 36 Q520 40 532 140 Q350 96 168 140 Z", h.verlauf(x, f, 170, 40, 530, 140, 0, 0.86), h.INK, 10); h.pfad(x, "M196 132 Q350 98 504 132 L508 178 Q350 146 192 178 Z", "#1c2444", h.INK, 7); h.pfad(x, "M210 176 Q350 146 490 176 Q470 224 350 212 Q230 224 210 176 Z", "#15151c", h.INK, 8); h.stern(x, 350, 128, 24, "#f0c030", 4); },
  weltraum: (x, h) => { x.save(); x.globalAlpha = 0.28; h.kreis(x, 350, 300, 236, "#a8dcff", 0); x.restore(); h.kreis(x, 350, 300, 236, null, 14, "#e8ecf4"); h.kreis(x, 350, 300, 245, null, 6); h.kreis(x, 350, 300, 228, null, 5); h.bogen(x, [196, 200], [226, 130], [290, 104], 14, "rgba(255,255,255,0.85)"); },
  zauberer: (x, h, f = "#5a3ab8") => { h.pfad(x, "M214 170 Q290 40 300 -70 Q380 -120 452 -60 Q404 -50 420 20 Q440 100 486 170 Z", h.verlauf(x, f, 220, -80, 480, 170, 0.25, 0.7), h.INK, 10); for (const [a, b, r] of [[330, 110, 20], [390, 40, 15], [348, 14, 11], [420, 124, 12]]) h.stern(x, a, b, r, "#ffd23a", 3); h.pfad(x, "M120 186 Q350 122 580 186 Q560 226 350 202 Q140 226 120 186 Z", h.verlauf(x, f, 130, 150, 560, 220, 0.15, 0.75), h.INK, 10); },
  schiffchen: (x, h, f = "#ffffff") => { h.pfad(x, "M190 176 L232 62 Q350 40 468 62 L510 176 Q350 140 190 176 Z", h.verlauf(x, f, 190, 50, 510, 176, 0, 0.86), h.INK, 10); h.pfad(x, "M196 176 L214 128 Q350 98 486 128 L504 176 Q350 142 196 176 Z", "#2a9a5a", h.INK, 6); },
  mitra: (x, h) => { h.pfad(x, "M214 170 Q196 20 350 -96 Q504 20 486 170 Q350 134 214 170 Z", h.verlauf(x, "#fbf6e8", 220, -90, 480, 170, 0.1, 0.84), h.INK, 10); h.pfad(x, "M216 170 L212 128 Q350 92 488 128 L484 170 Q350 134 216 170 Z", "#e8b830", h.INK, 6); h.pfad(x, "M334 -78 h32 V104 h-32 Z", "#e8b830", h.INK, 6); },
  federbarett: (x, h, f = "#2a3a6a") => { h.pfad(x, "M166 184 Q110 90 260 62 Q460 26 548 100 Q584 160 520 186 Q350 146 166 184 Z", h.verlauf(x, f, 160, 50, 540, 190, 0.25, 0.7), h.INK, 10); h.pfad(x, "M180 190 Q350 152 520 190 L516 212 Q350 176 186 212 Z", "#e8b830", h.INK, 6); h.pfad(x, "M470 96 Q560 -60 668 -34 Q640 60 500 116 Z", "#fbf6e8", h.INK, 8); h.bogen(x, [490, 100], [570, 20], [650, -24], 5); },
  lorbeer: (x, h) => { for (const d of [-1, 1]) for (let i = 0; i < 6; i++) { const a = -Math.PI / 2 + d * (0.22 + i * 0.22), px = 350 + Math.cos(a) * 186, py = 300 + Math.sin(a) * 186; h.ellipse(x, px, py, 32, 14, i % 2 ? "#e8b830" : "#ffd23a", 5, a + Math.PI / 2 - d * 0.5); } },
  krone_gross: (x, h) => { h.pfad(x, "M212 158 L180 -10 L272 62 L350 -50 L428 62 L520 -10 L488 158 Q350 126 212 158 Z", h.verlauf(x, "#ffd23a", 200, -40, 500, 160, 0.35, 0.75), h.INK, 10); for (const [a, b, c] of [[260, 116, "#e8343a"], [350, 102, "#2a8ae8"], [440, 116, "#3ab85a"]]) h.kreis(x, a, b, 17, c, 5); },
  schaf: (x, h) => { for (const [a, b, r] of [[230, 170, 56], [290, 110, 62], [370, 96, 64], [448, 128, 58], [490, 190, 46]]) h.kreis(x, a, b, r, "#fffaf0", 9); for (const [a, b, r] of [[290, 126, 46], [370, 112, 50], [440, 142, 42], [244, 172, 40]]) h.kreis(x, a, b, r, "#fffaf0", 0); },
  blume: (x, h, f = "#ff6aa8") => { for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; h.kreis(x, 486 + Math.cos(a) * 30, 146 + Math.sin(a) * 30, 22, f, 5); } h.kreis(x, 486, 146, 20, "#ffd23a", 5); },
  schleife: (x, h, f = "#ff4a8a") => { for (const d of [-1, 1]) h.pfad(x, `M350 96 Q${350 + d * 60} 20 ${350 + d * 118} 50 Q${350 + d * 130} 110 ${350 + d * 104} 150 Q${350 + d * 50} 146 350 104 Z`, h.verlauf(x, f, 240, 40, 460, 150, 0.25, 0.8), h.INK, 9); h.ellipse(x, 350, 100, 22, 26, h.dunkel(f, 0.8), 8); },
  topf: (x, h) => { h.pfad(x, "M196 190 L206 30 Q350 10 494 30 L504 190 Q350 160 196 190 Z", h.verlauf(x, "#b8bcc8", 200, 20, 500, 190, 0.45, 0.65), h.INK, 10); h.pfad(x, "M190 190 Q350 158 510 190 L510 212 Q350 180 190 212 Z", "#8a8e9a", h.INK, 8); h.pfad(x, "M500 88 h110 q18 14 0 28 h-108 Z", "#3a3a44", h.INK, 8); h.kreis(x, 350, 12, 18, "#3a3a44", 7); },
  // Lokführer-/Gleisbauer-Mütze mit hellblauen Streifen (28.12., Schienen-Video) · Melone (Bowler) für den Chef
  lokfuehrer: (x, h, f = "#2a5ab8") => { const d = "M184 200 Q170 64 350 54 Q530 64 516 200 Q350 176 184 200 Z", p = new Path2D(d); x.save(); x.clip(p); x.fillStyle = "#f4f6fa"; x.fillRect(150, 40, 400, 180); x.fillStyle = f; for (let k = 0; k < 9; k++) x.fillRect(160 + k * 46, 40, 23, 180); x.fillStyle = "rgba(0,0,0,0.16)"; x.fillRect(150, 150, 400, 60); x.restore(); h.pfad(x, d, null, h.INK, 10); h.pfad(x, "M178 198 Q350 170 522 198 L524 222 Q350 194 176 222 Z", h.dunkel(f, 0.7), h.INK, 7); h.pfad(x, "M250 214 Q350 196 450 214 Q440 252 350 250 Q260 252 250 214 Z", h.dunkel(f, 0.45), h.INK, 8); },
  melone: (x, h, f = "#24222a") => { h.pfad(x, "M226 176 Q214 40 350 34 Q486 40 474 176 Z", h.verlauf(x, f, 220, 34, 480, 176, 0.3, 0.7), h.INK, 10); h.pfad(x, "M228 140 Q350 120 472 140 L474 172 Q350 152 226 172 Z", "#8a2a2a", h.INK, 6); h.pfad(x, "M150 180 Q350 140 550 180 Q562 206 520 204 Q350 178 180 204 Q138 206 150 180 Z", h.verlauf(x, f, 150, 150, 550, 206, 0.25, 0.75), h.INK, 9); h.bogen(x, [262, 80], [290, 56], [330, 50], 8, "rgba(255,255,255,0.35)"); },
  verkehrshut: (x, h) => { h.pfad(x, "M250 170 L326 -90 Q350 -104 374 -90 L450 170 Z", h.verlauf(x, "#ff7a1a", 250, -90, 450, 170, 0.2, 0.8), h.INK, 10); h.pfad(x, "M304 -14 L396 -14 L412 40 L288 40 Z", "#ffffff", h.INK, 6); h.pfad(x, "M272 94 L428 94 L440 138 L260 138 Z", "#ffffff", h.INK, 6); h.pfad(x, "M176 168 Q350 140 524 168 L528 200 Q350 172 172 200 Z", "#ff7a1a", h.INK, 9); },
};

// ---------- Vorn auf dem Gesicht / Kopf (Designraum 0/0 = Kopfmitte, 182 = Radius) ----------
export const VORN = {
  nasenpommes: (x, h) => { for (const d of [-1, 1]) { x.save(); x.translate(d * 15, 40); x.rotate(-d * 0.22); h.pfad(x, "M-11 -8 H11 V92 H-11 Z", h.verlauf(x, "#ffd04a", -11, 0, 11, 0, 0.35, 0.82), h.INK, 7); x.restore(); } },
  augenklappe: (x, h) => { h.linie(x, [-160, -88, 150, 40], 10); h.pfad(x, "M26 -30 Q58 -44 94 -28 Q98 26 60 40 Q24 28 26 -30 Z", "#1c1820", h.INK, 7); },
  monokel: (x, h) => { h.kreis(x, 58, 2, 40, "rgba(220,240,255,0.3)", 9, "#c89a20"); h.kreis(x, 58, 2, 45, null, 3); h.bogen(x, [94, 22], [140, 90], [120, 176], 5, "#c89a20"); },
  narbe: (x, h) => { h.linie(x, [96, 36, 132, 92], 8, "#b85a5a"); for (const q of [0.25, 0.6]) h.linie(x, [90 + 36 * q, 46 + 56 * q, 118 + 36 * q, 34 + 56 * q], 6, "#b85a5a"); },
  sommersprossen: (x, h) => { for (const d of [-1, 1]) for (const [a, b] of [[86, 44], [106, 54], [92, 66]]) h.kreis(x, d * a, b, 5, "#c87a4a", 0); },
  pflaster: (x, h) => { x.save(); x.translate(104, 66); x.rotate(-0.5); x.beginPath(); x.roundRect(-34, -13, 68, 26, 12); x.fillStyle = "#f0b888"; x.fill(); x.strokeStyle = h.INK; x.lineWidth = 6; x.stroke(); x.fillStyle = "#e09a6a"; x.fillRect(-12, -9, 24, 18); x.restore(); },
  herzbrille: (x, h) => { for (const d of [-1, 1]) { x.save(); x.translate(d * 58, 4); x.scale(2.7, 2.3); x.beginPath(); x.moveTo(0, 16); x.bezierCurveTo(-30, -4, -16, -28, 0, -12); x.bezierCurveTo(16, -28, 30, -4, 0, 16); x.fillStyle = "#ff3a7a"; x.fill(); x.strokeStyle = h.INK; x.lineWidth = 3; x.stroke(); x.restore(); } h.linie(x, [-14, -10, 14, -10], 8); },
  schutzbrille: (x, h) => { h.linie(x, [-176, -2, 176, -2], 26); h.linie(x, [-176, -2, 176, -2], 14, "#6a4a30"); for (const d of [-1, 1]) { h.kreis(x, d * 58, 2, 52, null, 20, "#c8a050"); h.kreis(x, d * 58, 2, 62, null, 6); h.kreis(x, d * 58, 2, 42, "rgba(160,230,255,0.28)", 6); h.linie(x, [d * 58 - 22, -16, d * 58 - 6, -28], 7, "rgba(255,255,255,0.9)"); } },
  stirnbrille: (x, h) => { h.linie(x, [-170, -96, 170, -96], 26); h.linie(x, [-170, -96, 170, -96], 14, "#6a4a30"); for (const d of [-1, 1]) { h.kreis(x, d * 54, -104, 44, "#8ae0ff", 14); h.kreis(x, d * 54, -104, 40, null, 9, "#c8a050"); h.linie(x, [d * 54 - 18, -116, d * 54 - 4, -128], 7, "#ffffff"); } },
  stirnband: (x, h, s) => { const f = s.stirnbandFarbe ?? "#e8343a"; h.pfad(x, "M-176 -66 Q0 -122 176 -66 L180 -26 Q0 -84 -180 -26 Z", f, h.INK, 8); },
  headset: (x, h) => { h.bogen(x, [-174, -20], [0, -350], [174, -20], 24); h.bogen(x, [-174, -20], [0, -350], [174, -20], 12, "#3a3a48"); for (const d of [-1, 1]) h.ellipse(x, d * 178, 6, 30, 46, "#3ad8c8", 9); h.bogen(x, [-172, 46], [-150, 126], [-66, 122], 9); h.ellipse(x, -58, 120, 16, 11, "#3a3a48", 5); },
  ohrringe: (x, h) => { for (const d of [-1, 1]) h.kreis(x, d * 176, 76, 20, null, 9, "#e8b830"); },
  lippenstift: (x, h) => h.pfad(x, "M-34 82 Q-14 66 0 76 Q14 66 34 82 Q0 112 -34 82 Z", "#e8243a", h.INK, 5),
  langbart: (x, h, s) => { const f = s.bartFarbe ?? "#f0eee8"; h.pfad(x, "M-172 24 Q-176 130 -120 180 Q-130 300 -44 330 Q0 420 48 330 Q132 300 120 180 Q176 130 172 24 Q150 92 90 92 Q50 60 0 64 Q-50 60 -90 92 Q-150 92 -172 24 Z", h.verlauf(x, f, -160, 20, 140, 380, 0.3, 0.8), h.INK, 9); for (const d of [-60, 0, 58]) h.bogen(x, [d, 170], [d + 12, 230], [d - 4, 280], 5, h.dunkel(f, 0.72)); h.bogen(x, [-26, 116], [0, 132], [26, 116], 8); },
  antennen: (x, h, s) => { for (const d of [-1, 1]) { h.bogen(x, [d * 60, -164], [d * 70, -250], [d * 116, -262], 11); h.kreis(x, d * 120, -264, 22, s.antennenFarbe ?? "#ffd23a", 8); } },
  katzenohren: (x, h, s) => { for (const d of [-1, 1]) { h.pfad(x, `M${d * 60} -164 L${d * 150} -256 L${d * 164} -92 Z`, s.haare ?? "#3a3a44", h.INK, 10); h.pfad(x, `M${d * 92} -158 L${d * 140} -214 L${d * 148} -120 Z`, "#ff9ab8", null, 0); } },
};

// ---------- In der Hand (0/0 = Handmitte, Zeichnung steht aufrecht, 24 = Handradius) ----------
export const HAND = {
  zahnbuerste: (x, h) => { h.linie(x, [0, 46, 0, -110], 22); h.linie(x, [0, 46, 0, -110], 11, "#2a8ae8"); h.pfad(x, "M6 -124 h30 v44 h-30 z", "#ffffff", h.INK, 7); },
  kohlblatt: (x, h) => { h.pfad(x, "M0 24 Q-20 -10 -66 -30 Q-104 -74 -72 -116 Q-78 -160 -30 -168 Q0 -200 34 -168 Q80 -158 74 -116 Q104 -72 66 -30 Q20 -10 0 24 Z", h.verlauf(x, "#7ac84a", -80, -190, 80, 20, 0.35, 0.8), h.INK, 9); h.linie(x, [0, 20, 0, -146], 9, "#e4f6c4"); for (const [a, b] of [[-46, -84], [46, -88], [-34, -128], [36, -130]]) h.linie(x, [0, b + 34, a, b], 6, "#e4f6c4"); },
  lupe: (x, h) => { h.linie(x, [0, 10, 0, -50], 22); h.linie(x, [0, 10, 0, -50], 11, "#8a5a30"); h.kreis(x, 0, -100, 50, "rgba(180,230,255,0.45)", 16); h.kreis(x, 0, -100, 50, null, 8, "#c8c8d0"); h.bogen(x, [-24, -112], [-14, -134], [8, -134], 7, "#ffffff"); },
  megafon: (x, h) => { h.pfad(x, "M-20 -46 L84 -104 L84 26 L-20 -10 Z", h.verlauf(x, "#e8343a", -20, -100, 84, 20, 0.25, 0.8), h.INK, 9); h.ellipse(x, 84, -39, 18, 65, "#ffffff", 8); h.pfad(x, "M-54 -48 h34 v40 h-34 z", "#ffffff", h.INK, 8); },
  klemmbrett: (x, h) => { x.save(); x.rotate(-0.12); h.pfad(x, "M-62 -130 h124 v164 h-124 z", "#a8703a", h.INK, 9); h.pfad(x, "M-48 -112 h96 v134 h-96 z", "#ffffff", h.INK, 5); for (const y of [-84, -58, -32, -6]) h.linie(x, [-32, y, 32, y], 6, "#8a93a8"); h.pfad(x, "M-24 -144 h48 v24 h-48 z", "#8a8e9a", h.INK, 6); x.restore(); },
  lolli: (x, h) => { h.linie(x, [0, 16, 0, -60], 14); h.linie(x, [0, 16, 0, -60], 6, "#ffffff"); h.kreis(x, 0, -112, 56, "#ff5a9a", 9); x.beginPath(); for (let a = 0; a < 15; a += 0.2) x.lineTo(Math.cos(a) * a * 3.4, -112 + Math.sin(a) * a * 3.4); x.strokeStyle = "#ffffff"; x.lineWidth = 10; x.stroke(); },
  kochloeffel: (x, h) => { h.linie(x, [0, 30, 0, -110], 22); h.linie(x, [0, 30, 0, -110], 11, "#c89058"); h.ellipse(x, 0, -140, 30, 42, "#d8a068", 9); },
  schraubenschluessel: (x, h) => { h.linie(x, [0, 34, 0, -100], 32); h.linie(x, [0, 34, 0, -100], 18, "#b8bcc8"); h.pfad(x, "M-40 -168 Q-58 -112 -14 -92 h28 Q58 -112 40 -168 L16 -146 v24 h-32 v-24 Z", "#c8ccd8", h.INK, 9); },
  mikrofon: (x, h) => { h.pfad(x, "M-13 24 L-20 -64 h40 L13 24 Z", "#2a2a34", h.INK, 8); h.kreis(x, 0, -88, 34, "#a8aebc", 9); h.linie(x, [-28, -98, 28, -98], 5, "#5a6070"); h.linie(x, [-30, -82, 30, -82], 5, "#5a6070"); },
  aktenkoffer: (x, h) => { h.pfad(x, "M-26 8 v-12 h52 v12", null, h.INK, 14); h.pfad(x, "M-92 10 h184 v116 h-184 z", h.verlauf(x, "#5a3420", -90, 10, 90, 126, 0.2, 0.8), h.INK, 10); h.linie(x, [-92, 58, 92, 58], 6); h.pfad(x, "M-16 48 h32 v22 h-32 z", "#e8b830", h.INK, 6); },
  saege: (x, h) => { h.linie(x, [0, 34, 0, -40], 30); h.pfad(x, "M-26 -40 h52 v-34 h-52 z", "#c8402a", h.INK, 8); h.pfad(x, "M-18 -74 L-30 -300 L30 -300 L26 -74 Z", h.verlauf(x, "#e4e8f0", -30, -300, 30, -74, 0.4, 0.7), h.INK, 8); h.pfad(x, Array.from({ length: 11 }, (_, k) => `${k ? "L" : "M"}${30 + (k % 2) * 12} ${-290 + k * 21}`).join(" "), null, h.INK, 5); },
  gehstock: (x, h, s) => { h.linie(x, [0, -14, 0, 300], 24); h.linie(x, [0, -14, 0, 300], 12, s.stockFarbe ?? "#5a3420"); h.kreis(x, 0, -30, 26, "#ffd23a", 8); },
  zauberstab: (x, h) => { h.linie(x, [0, 26, 0, -106], 18); h.linie(x, [0, 26, 0, -106], 8, "#5a3420"); h.stern(x, 0, -134, 44, "#ffd23a", 7); },
  pinsel: (x, h) => { h.linie(x, [0, 40, 0, -80], 20); h.linie(x, [0, 40, 0, -80], 9, "#c89058"); h.pfad(x, "M-18 -80 h36 L22 -110 Q10 -150 0 -166 Q-10 -150 -22 -110 Z", "#2a8ae8", h.INK, 8); },
  kaffee: (x, h) => { h.pfad(x, "M-34 -88 h68 l-10 104 h-48 z", "#ffffff", h.INK, 9); h.pfad(x, "M-31 -58 h62 l-5 42 h-52 z", "#8a5a30", h.INK, 5); h.pfad(x, "M-40 -106 h80 v20 h-80 z", "#3a3a44", h.INK, 7); },
  handy: (x, h) => { x.beginPath(); x.roundRect(-36, -118, 72, 130, 14); x.fillStyle = "#15151c"; x.fill(); x.strokeStyle = h.INK; x.lineWidth = 9; x.stroke(); x.fillStyle = "#5ad8ff"; x.fillRect(-27, -102, 54, 96); },
  blumenstrauss: (x, h) => { h.pfad(x, "M-52 -62 L0 40 L52 -62 Z", "#f4e8d8", h.INK, 8); for (const [a, b, c] of [[-40, -84, "#ff5a8a"], [0, -104, "#ffd23a"], [40, -84, "#8a5ae8"], [-18, -66, "#ff8a3a"], [22, -64, "#ff5a8a"]]) { h.kreis(x, a, b, 27, c, 7); h.kreis(x, a, b, 9, "#fff2b0", 0); } },
  goldbarren: (x, h) => { h.pfad(x, "M-70 6 L-46 -46 H54 L78 6 Z", h.verlauf(x, "#ffd23a", -70, -46, 78, 6, 0.4, 0.75), h.INK, 9); h.linie(x, [-40, -32, 20, -32], 6, "#fff2b0"); },
  stoppuhr: (x, h) => { h.pfad(x, "M-12 -118 h24 v24 h-24 z", "#c8ccd8", h.INK, 7); h.kreis(x, 0, -48, 54, "#e8343a", 9); h.kreis(x, 0, -48, 38, "#ffffff", 6); h.linie(x, [0, -48, 0, -76], 7); h.linie(x, [0, -48, 18, -40], 7); },
  gitarre: (x, h) => { x.save(); x.rotate(0.5); h.linie(x, [0, -210, 0, -20], 24); h.linie(x, [0, -210, 0, -20], 12, "#5a3420"); h.pfad(x, "M-22 -250 h44 v44 h-44 z", "#2a2a34", h.INK, 8); h.pfad(x, "M-46 -40 Q-60 -90 0 -76 Q60 -90 46 -40 Q34 -10 64 30 Q80 104 0 104 Q-80 104 -64 30 Q-34 -10 -46 -40 Z", h.verlauf(x, "#e8343a", -70, -80, 70, 100, 0.25, 0.75), h.INK, 10); h.kreis(x, 0, 18, 20, "#2a1a10", 6); x.restore(); },
  schwert: (x, h) => { h.pfad(x, "M-15 -30 L-15 -230 L0 -262 L15 -230 L15 -30 Z", h.verlauf(x, "#d8dce8", -15, -260, 15, -30, 0.5, 0.75), h.INK, 8); h.pfad(x, "M-52 -36 h104 v20 h-104 z", "#e8b830", h.INK, 7); h.linie(x, [0, -16, 0, 34], 20); h.linie(x, [0, -16, 0, 34], 10, "#6a3a20"); },
};
export const umhang = (x, h, f, bw, sy, bwh, unten, wehen = 0) => h.pfad(x, `M${-bw + 6} ${sy} Q0 ${sy - 26} ${bw - 6} ${sy} L${bwh + 92 + wehen} ${unten + 214} Q${bwh * 0.5 + wehen} ${unten + 172} ${wehen} ${unten + 226} Q${-bwh * 0.5 + wehen} ${unten + 172} ${-bwh - 92 + wehen} ${unten + 214} Z`, h.verlauf(x, f, -bwh - 60, sy, bwh + 60, unten + 200, 0.15, 0.65), h.INK, 10);
