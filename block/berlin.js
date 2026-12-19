// Berliner Mauer 1989 (19.12., Folge 19 „Mauerfall“, Geschichte #51 – 9. November 1989, keine Gewalt: Grenzsoldaten ohne Waffen).
//   MAUER   Außenset bei (2600, 0, −2600). Lokale Achsen: Mauer läuft entlang x, Westen = +z, Osten = −z.
//           Vorderlandmauer (Betonplatten mit Rohr oben, Westseite bunt besprüht) bei z = 0, Höhe 8,4 (≈ 3,6 m), von x −170 bis 170,
//           Lücke für den Grenzübergang bei x −76…−44 (Straße „Bornholmer Straße“ entlang z, Mitte x = −60).
//           Todesstreifen z −1…−26 (Sand, Kolonnenweg aus Betonplatten bei z −17, Lampenmasten bei z −6, Wachturm bei x 34, z −13),
//           Hinterlandmauer (hell, ohne Rohr) bei z −26, Höhe 6.
//           Ostseite: Straße z −27…−40, Altbauten (grau/braun, 5 Stockwerke) mit Fassade bei z −46, Balkon „ich“ (MAUER.BALKON_OST).
//           Westseite: Straße z 2…16, Altbauten (bunter) mit Fassade bei z 22, Balkon Opa (MAUER.BALKON_WEST), Haustür Opa (MAUER.TUER_WEST).
//           Grenzübergang (Ostseite der Lücke): Schranke über die Straße bei z −12 (MAUER.schranke, userData.arm drehen: rotation.z),
//           Wachhäuschen, Flutlichter, Schild „GRENZÜBERGANG BORNHOLMER STRASSE“. Freie Fläche für die Menge: Straße x −74…−46, z −28…−110
//           (Häuser dort erst ab |x + 60| > 22) und im Westen x −74…−46, z 2…60.
//           MAUER.pos(x, y, z) → Weltkoordinaten. MAUER.loch(true) öffnet ein Loch in der Mauer bei x 10 (Mauerspechte, Tage danach),
//           MAUER.lampen(an) schaltet die Lampenmasten (leuchtende Köpfe), MAUER.turm.userData.licht (Suchscheinwerfer-Glas).
import { THREE, RoundedBoxGeometry, scene } from "./welt.js";
import * as O from "./objekte.js";
import { mergeGeometries } from "three/addons/utils/BufferGeometryUtils.js";
const mat = (c, r = 0.8, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
const bx = (w, h, d, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
const rb = (w, h, d, r, m) => new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 2, Math.min(r, w / 2, h / 2, d / 2)), m);
const an = (g, o, x = 0, y = 0, z = 0) => { o.position.set(x, y, z); g.add(o); return o; };
const zufall = (s = 1) => () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
const canvasTex = (w, h, fn, rep = null) => { const c = document.createElement("canvas"); c.width = w; c.height = h; fn(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t; };
const fleckTex = (grund, flecken, rep, saat, n = 90) => canvasTex(256, 256, (x, w, h) => { const r = zufall(saat); x.fillStyle = grund; x.fillRect(0, 0, w, h);
  for (let i = 0; i < n; i++) { x.fillStyle = flecken[i % flecken.length]; x.globalAlpha = 0.18 + r() * 0.25; x.beginPath(); x.ellipse(r() * w, r() * h, 5 + r() * 16, 3 + r() * 9, r() * 3, 0, 7); x.fill(); } x.globalAlpha = 1; }, rep);
// Betonplatte: graue Fläche mit feinen Poren, senkrechte Fuge links/rechts (eine Textur pro Platte, wiederholt über die Mauer)
const betonTex = (grund, rep) => canvasTex(128, 256, (x, w, h) => { const r = zufall(11); x.fillStyle = grund; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 260; i++) { x.fillStyle = r() < 0.5 ? "rgba(0,0,0,0.07)" : "rgba(255,255,255,0.06)"; x.fillRect(r() * w, r() * h, 1 + r() * 2, 1 + r() * 2); }
  const v = x.createLinearGradient(0, 0, 0, h); v.addColorStop(0, "rgba(0,0,0,0)"); v.addColorStop(1, "rgba(40,36,30,0.18)"); x.fillStyle = v; x.fillRect(0, 0, w, h);   // Schmutz unten
  x.fillStyle = "rgba(30,30,30,0.45)"; x.fillRect(0, 0, 2, h); x.fillStyle = "rgba(255,255,255,0.12)"; x.fillRect(2, 0, 1, h); }, rep);
// Westseite: bunte Graffiti (Flächen, Buchstabenformen, Herzen, Pfeile, Gesichter) – fester Zufall, flackerfrei
const graffitiTex = (laenge, hoehe) => canvasTex(4096, 256, (x, w, h) => { const r = zufall(23); x.fillStyle = "#cfcac0"; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 1400; i++) { x.fillStyle = r() < 0.5 ? "rgba(0,0,0,0.06)" : "rgba(255,255,255,0.06)"; x.fillRect(r() * w, r() * h, 2, 2); }
  const F = ["#e8342a", "#f4c020", "#2a8ae8", "#3ac04a", "#e84ab0", "#8a4ae8", "#ff8a1a", "#1ac0c0", "#ffffff", "#1a1a1a"];
  for (let i = 0; i < 150; i++) { const cx = r() * w, cy = h * (0.2 + r() * 0.75), s = 18 + r() * 60; x.fillStyle = F[i % F.length]; x.globalAlpha = 0.75 + r() * 0.25;
    const art = i % 5; x.beginPath();
    if (art === 0) { x.ellipse(cx, cy, s * 1.6, s * 0.7, r() - 0.5, 0, 7); x.fill(); }
    else if (art === 1) { x.moveTo(cx - s, cy + s * 0.5); x.lineTo(cx, cy - s); x.lineTo(cx + s, cy + s * 0.5); x.closePath(); x.fill(); }
    else if (art === 2) { x.moveTo(cx, cy + s * 0.6); x.bezierCurveTo(cx - s * 1.4, cy - s * 0.4, cx - s * 0.4, cy - s * 1.2, cx, cy - s * 0.4); x.bezierCurveTo(cx + s * 0.4, cy - s * 1.2, cx + s * 1.4, cy - s * 0.4, cx, cy + s * 0.6); x.fill(); }
    else if (art === 3) { x.lineWidth = 6 + r() * 8; x.strokeStyle = x.fillStyle; x.moveTo(cx - s * 1.5, cy); for (let k = 0; k < 4; k++) x.quadraticCurveTo(cx - s + k * s * 0.8, cy + (k % 2 ? s : -s) * 0.6, cx - s * 0.6 + k * s * 0.8, cy); x.stroke(); }
    else { x.font = `900 ${Math.round(s * 1.3)}px 'Inter Display', Inter, sans-serif`; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(["OPEN", "FREI", "LOVE", "ART", "1989", "PEACE", "WIR", "HALLO", "★"][i % 9], cx, cy); } }
  x.globalAlpha = 1; x.fillStyle = "rgba(30,30,30,0.35)"; for (let k = 0; k < laenge / 2.9; k++) x.fillRect(Math.round(k * w * 2.9 / laenge), 0, 2, h); });

export const MAUER = (() => {
  const g = new THREE.Group(); g.position.set(2600, 0, -2600); scene.add(g); const R = { g, LUECKE: [-76, -44], UEBERGANG_X: -60 }; const r = zufall(31);
  // ---- Boden: Asphalt, Gehwege, Sand im Todesstreifen ----
  const boden = an(g, new THREE.Mesh(new THREE.PlaneGeometry(420, 340).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: fleckTex("#5a5a5e", ["#4a4a4e", "#6a6a6c", "#525256"], [60, 50], 4), roughness: 0.95 })), 0, 0.05, 0);
  const sand = an(g, new THREE.Mesh(new THREE.PlaneGeometry(340, 25).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: fleckTex("#c8b48a", ["#b8a47a", "#d8c49a", "#a8946a"], [50, 4], 6), roughness: 0.98 })), 0, 0.08, -13.5);
  const weg = an(g, new THREE.Mesh(new THREE.PlaneGeometry(340, 3.4).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: betonTex("#9a968e", [120, 1]), roughness: 0.9 })), 0, 0.1, -17);
  // Gehwege (heller) vor den Häusern und an der Mauer
  const geh = new THREE.MeshStandardMaterial({ map: fleckTex("#8a8680", ["#7a7670", "#9a968e"], [80, 2], 8), roughness: 0.9 });
  for (const [z, d] of [[-43, 6], [19, 6], [1.2, 2.2]]) an(g, new THREE.Mesh(new THREE.PlaneGeometry(400, d).rotateX(-Math.PI / 2), geh), 0, 0.09, z);
  // Mittellinien der Straßen
  const linie = mat("#e8e4d8", 0.6); for (let x = -190; x < 190; x += 9) { an(g, bx(4, 0.04, 0.3, linie), x, 0.1, -33.5); an(g, bx(4, 0.04, 0.3, linie), x, 0.1, 9); }
  for (let z = -130; z < 70; z += 9) if (z < -28 || z > 2) an(g, bx(0.3, 0.04, 4, linie), -60, 0.1, z);
  // ---- Vorderlandmauer: Platten 2,9 breit, 8,4 hoch, Rohr oben; Lücke am Übergang ----
  const H = 8.4, PL = 2.9; const ost = new THREE.MeshStandardMaterial({ map: betonTex("#b4b0a6", [1, 1]), roughness: 0.92 });
  const teile = [[-170, R.LUECKE[0]], [R.LUECKE[1], 170]]; R.mauerTeile = [];
  for (const [a, b] of teile) { const L = b - a, gt = graffitiTex(L, H);
    const west = new THREE.MeshStandardMaterial({ map: gt, roughness: 0.9 }); const om = ost.clone(); om.map = ost.map.clone(); om.map.needsUpdate = true; om.map.repeat.set(L / PL, 1);
    const sm = mat("#a8a49a", 0.9);
    const m = an(g, new THREE.Mesh(new THREE.BoxGeometry(L, H, 0.5), [sm, sm, sm, sm, west, om]), (a + b) / 2, H / 2, 0); R.mauerTeile.push(m);
    const rohr = an(g, new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.62, L, 18), mat("#c4c0b6", 0.85)), (a + b) / 2, H + 0.45, 0); rohr.rotation.z = Math.PI / 2;
    // L-Fuß auf der Ostseite (Stützwand der „Mauer 75“)
    an(g, bx(L, 0.7, 2.6, mat("#a8a49a", 0.92)), (a + b) / 2, 0.35, -1.5); }
  // Loch (Tage danach): ein Stück Mauer bei x 10 wird ausgeblendet und durch ein Teil mit Loch ersetzt
  { const lochG = new THREE.Group(); lochG.visible = false; g.add(lochG); R.lochG = lochG; const LX = 10, LB = 5.8, LH = 4.6;
    const deck = new THREE.MeshStandardMaterial({ color: "#d4d0c6", roughness: 0.9 });
    // Ersatz-Stück: zwei Seiten und ein Sturz über dem Loch, unten Bröckel
    an(lochG, bx(0.9, H, 0.56, deck), LX - LB / 2 - 0.45, H / 2, 0); an(lochG, bx(0.9, H, 0.56, deck), LX + LB / 2 + 0.45, H / 2, 0);
    an(lochG, bx(LB + 0.1, H - LH, 0.56, deck), LX, LH + (H - LH) / 2, 0);
    const rr = zufall(5); for (let i = 0; i < 26; i++) { const s = an(lochG, new THREE.Mesh(new THREE.DodecahedronGeometry(0.18 + rr() * 0.3, 0), mat(["#c8c4ba", "#a8a49a", "#e0dcd2"][i % 3], 0.95)), LX + (rr() - 0.5) * LB * 1.2, 0.2, (rr() - 0.5) * 3); s.rotation.set(rr() * 3, rr() * 3, 0); }
    // Bewehrungsstäbe im Loch (rostig)
    for (let i = 0; i < 4; i++) { const st = an(lochG, new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, LH, 6), mat("#7a4a2a", 0.6, 0.4)), LX - LB / 2 + 1.2 + i * 1.2, LH / 2 + 0.3, 0); st.rotation.z = (i % 2 ? 0.25 : -0.2); }
    R.LOCH = { x: LX, breite: LB, hoehe: LH }; }
  R.loch = (an_) => { R.lochG.visible = an_; const m = R.mauerTeile[1]; // Lücke in der Box: das Box-Stück rechts bleibt, aber im Bereich des Lochs schneiden wir per clipping nicht – stattdessen Box teilen:
    if (!R._geteilt) { R._geteilt = true; const a = R.LUECKE[1], b = 170, LX = R.LOCH.x, LB = R.LOCH.breite + 1.8; const mats = m.material;
      R.mauerA = an(g, new THREE.Mesh(new THREE.BoxGeometry(LX - LB / 2 - a, H, 0.5), mats.map(x => x.clone())), (a + LX - LB / 2) / 2, H / 2, 0);
      R.mauerB = an(g, new THREE.Mesh(new THREE.BoxGeometry(b - (LX + LB / 2), H, 0.5), mats.map(x => x.clone())), (LX + LB / 2 + b) / 2, H / 2, 0);
      // Texturen auf die Teilstücke zuschneiden (Graffiti auf der Westseite fortlaufend)
      const L = b - a; for (const [mm, x0, x1] of [[R.mauerA, a, LX - LB / 2], [R.mauerB, LX + LB / 2, b]]) { for (const k of [4, 5]) { mm.material[k].map = mats[k].map.clone(); mm.material[k].map.needsUpdate = true;
        if (k === 4) { mm.material[k].map.repeat.set((x1 - x0) / L, 1); mm.material[k].map.offset.set((x0 - a) / L, 0); mm.material[k].map.wrapS = THREE.ClampToEdgeWrapping; }
        else { mm.material[k].map.repeat.set((x1 - x0) / PL, 1); mm.material[k].map.offset.set(0, 0); } } } }
    m.visible = !an_; R.mauerA.visible = an_; R.mauerB.visible = an_; };
  // ---- Hinterlandmauer (hell, glatt) mit Lücke ----
  for (const [a, b] of teile) an(g, bx(b - a, 6, 0.5, mat("#dedad0", 0.9)), (a + b) / 2, 3, -26);
  // ---- Lampenmasten im Todesstreifen (Peitschenleuchten Richtung Streifen) ----
  const mast = mat("#5a5e66", 0.6, 0.3), kopfAus = mat("#8a8a84", 0.5), kopfAn = new THREE.MeshStandardMaterial({ color: "#fff4d8", emissive: "#fff0c8", emissiveIntensity: 2.2 });
  R.lampenKoepfe = [];
  for (let x = -160; x <= 160; x += 24) { if (x > R.LUECKE[0] - 4 && x < R.LUECKE[1] + 4) continue;
    an(g, new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.22, 11, 10), mast), x, 5.5, -6);
    const arm = an(g, bx(0.18, 0.18, 2.6, mast), x, 11, -7.2); const k = an(g, rb(0.9, 0.35, 1.4, 0.12, kopfAn), x, 10.8, -8.4); R.lampenKoepfe.push(k); }
  R.lampen = (an_) => R.lampenKoepfe.forEach(k => k.material = an_ ? kopfAn : kopfAus);
  // ---- Wachturm (Rundblick, BT-11-artig): Säule, achteckige Kanzel mit Fenstern, Scheinwerfer oben ----
  const turm = new THREE.Group(); turm.position.set(34, 0, -13); g.add(turm); R.turm = turm;
  { const beton = new THREE.MeshStandardMaterial({ map: betonTex("#c0bcb2", [1, 4]), roughness: 0.92 });
    an(turm, bx(3.0, 18, 3.0, beton), 0, 9, 0);
    const kanzel = an(turm, new THREE.Mesh(new THREE.CylinderGeometry(3.4, 3.2, 4.2, 8), mat("#cfcbc2", 0.9)), 0, 20.1, 0); kanzel.rotation.y = Math.PI / 8;
    const glas = new THREE.MeshPhysicalMaterial({ color: "#1a2430", roughness: 0.08, clearcoat: 1, emissive: "#ffcf80", emissiveIntensity: 0.35 });
    for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; const f = an(turm, bx(2.2, 1.6, 0.06, glas), Math.sin(a) * 3.22, 20.7, Math.cos(a) * 3.22); f.rotation.y = a; }
    an(turm, new THREE.Mesh(new THREE.CylinderGeometry(3.8, 3.8, 0.4, 8), mat("#8a8680", 0.8)), 0, 22.4, 0).rotation.y = Math.PI / 8;
    an(turm, bx(0.9, 0.9, 0.9, mat("#3a3e48", 0.5, 0.3)), 0, 23.1, 0);
    const sl = an(turm, new THREE.Mesh(new THREE.CircleGeometry(0.36, 16), new THREE.MeshStandardMaterial({ color: "#fff8e0", emissive: "#fff4d0", emissiveIntensity: 2.0 })), 0, 23.1, 0.47); turm.userData.licht = sl; }
  // ---- Grenzübergang: Schranke, Häuschen, Flutlichter, Schild ----
  const UX = R.UEBERGANG_X;
  const schranke = O.schranke({ laenge: 26, text: "GRENZE" }); schranke.position.set(UX + 14, 0.05, -12); schranke.rotation.y = Math.PI; g.add(schranke); R.schranke = schranke;
  for (const [x, z, ry] of [[UX - 17, -8, 0.5], [UX + 17, -23.5, -2.6], [UX - 17, -22, 2.6]]) { const f = O.flutlicht({ hoehe: 9 }); f.position.set(x, 0.05, z); f.rotation.y = ry; g.add(f); f.userData.flaeche.material.emissiveIntensity = 1.6; }
  R.SCHILD_POS = new THREE.Vector3(UX - 18, 0, -30);
  // Kontroll-Baracke auf der Mittelinsel (flach, Fensterband, Dach)
  { const bar = new THREE.Group(); bar.position.set(UX + 22, 0.05, -18); g.add(bar);
    an(bar, rb(8, 4.4, 5, 0.12, mat("#d8d2c0", 0.85)), 0, 2.2, 0); an(bar, bx(8.6, 0.4, 5.6, mat("#4a4e56", 0.6)), 0, 4.6, 0);
    const gl = new THREE.MeshPhysicalMaterial({ color: "#2a3a4a", roughness: 0.06, clearcoat: 1, emissive: "#ffe0a0", emissiveIntensity: 0.6 });
    for (const x of [-2.6, 0, 2.6]) an(bar, bx(2.0, 1.4, 0.05, gl), x, 2.8, -2.53); R.baracke = bar; }
  // ---- Häuser: Ost (grau/braun, gedeckt) und West (bunter, Ladenzeile) ----
  const OSTF = ["#9a9288", "#8a8070", "#a8a092", "#7e786c", "#b0a690", "#948a7a"], WESTF = ["#e8c890", "#b8d0e0", "#e8a890", "#c8e0b0", "#f0d8a0", "#d0b8e0"];
  const haus = (x, z, ry, farbe, stock, saat, laden = null) => { const h = O.reihenhaus({ wand: farbe, stock, breite: 14, tiefe: 12, laden, markise: ["#ffffff", "#c83a3a"], dach: "flach", saat }); h.position.set(x, 0.05, z); h.rotation.y = ry; g.add(h); return h; };
  R.hausOst = []; R.hausWest = [];
  for (let x = -166; x <= 166; x += 14.4) { const nahUeber = Math.abs(x - UX) < 22;
    if (!nahUeber) R.hausOst.push(haus(x, -52, 0, OSTF[Math.floor(r() * 6)], 5, 100 + Math.round(x)));
    if (!nahUeber) R.hausWest.push(haus(x, 28, Math.PI, WESTF[Math.floor(r() * 6)], 5, 300 + Math.round(x), r() < 0.4 ? "LADEN" : null)); }
  // Häuser entlang der Bornholmer Straße (Ost), Straße frei
  for (let z = -70; z >= -150; z -= 14.4) for (const s of [-1, 1]) { const h = O.reihenhaus({ wand: OSTF[Math.floor(r() * 6)], stock: 5, breite: 14, tiefe: 12, dach: "flach", saat: 700 + z * s }); h.position.set(UX + s * 30, 0.05, z); h.rotation.y = -s * Math.PI / 2; g.add(h); }
  // ---- Balkone: ich (Ost, 3. Stock) und Opa (West, 3. Stock) direkt gegenüber bei x 10 ----
  const balkon = (x, z, ry) => { const b = new THREE.Group(); b.position.set(x, 13.2, z); b.rotation.y = ry; g.add(b);
    an(b, bx(6, 0.35, 2.6, mat("#c8c2b4", 0.85)), 0, 0, 1.3); const gel = mat("#3a3a3e", 0.5, 0.4);
    an(b, bx(6, 0.14, 0.14, gel), 0, 2.4, 2.55); for (const s of [-1, 1]) an(b, bx(0.14, 0.14, 2.5, gel), s * 2.95, 2.4, 1.3);
    for (let i = 0; i <= 14; i++) an(b, bx(0.07, 2.4, 0.07, gel), -2.95 + i * 5.9 / 14, 1.2, 2.55);
    // Balkontür (leuchtet warm) in der Fassade
    const tuer = an(b, bx(2.2, 4.0, 0.08, new THREE.MeshStandardMaterial({ color: "#ffd890", emissive: "#ffc870", emissiveIntensity: 0.9 })), 0, 2.2, 0.05); b.userData.tuer = tuer; return b; };
  // Fassaden: Ost z −46 (Front zeigt +z), West z 22 (Front zeigt −z)
  R.BALKON_OST = balkon(10, -45.95, 0); R.BALKON_WEST = balkon(10, 21.95, Math.PI);
  R.STAND_OST = new THREE.Vector3(10, 13.4, -44.4); R.STAND_WEST = new THREE.Vector3(10, 13.4, 20.4);   // lokal, Stehplatz auf dem Balkon
  // Haustür Opa (West, unten) mit Licht
  R.TUER_WEST = new THREE.Vector3(10, 0.1, 21.2);
  { const t = an(g, bx(2.6, 4.2, 0.1, new THREE.MeshStandardMaterial({ color: "#ffe0a0", emissive: "#ffd080", emissiveIntensity: 0.8 })), 10, 2.15, 21.94); R.tuerLicht = t;
    an(g, bx(3.4, 0.3, 1.2, mat("#c8c2b4", 0.8)), 10, 4.5, 21.5); }
  // Bäume an den Gehwegen, Laternen (West hell, Ost gelblich)
  for (let x = -150; x <= 150; x += 30) { if (Math.abs(x - UX) < 24 || Math.abs(x - 10) < 9) continue;
    const b = O.baum({ art: "rund", groesse: 0.9, krone: "#4a7a3a", saat: 900 + x }); b.position.set(x + 7, 0.05, -42); g.add(b);
    const b2 = O.baum({ art: "rund", groesse: 0.9, krone: "#5a8a3a", saat: 950 + x }); b2.position.set(x - 7, 0.05, 18.4); g.add(b2); }
  for (let x = -156; x <= 156; x += 30) { if (Math.abs(x - UX) < 20 || Math.abs(x + 15 - 10) < 8) continue; const l = O.laterne(); l.position.set(x, 0.05, -40.6); g.add(l); const l2 = O.laterne(); l2.position.set(x + 15, 0.05, 16.6); l2.rotation.y = Math.PI; g.add(l2); }
  // Trabis und Westautos am Straßenrand
  for (const [x, z, f, ry] of [[-120, -37.5, "#a8c8d8", Math.PI / 2], [-96, -37.5, "#e8e0c8", Math.PI / 2], [64, -37.5, "#8aa08a", Math.PI / 2], [110, -37.5, "#c8b8a0", Math.PI / 2],
    [-130, 13.6, "#c83a3a", -Math.PI / 2], [48, 13.6, "#2a5ac8", -Math.PI / 2], [92, 13.6, "#e8e8e8", -Math.PI / 2]]) { const a = O.trabi({ farbe: f }); a.position.set(x, 0.05, z); a.rotation.y = ry; g.add(a); }
  R.pos = (x, y, z) => new THREE.Vector3(g.position.x + x, g.position.y + y, g.position.z + z);
  return R; })();
