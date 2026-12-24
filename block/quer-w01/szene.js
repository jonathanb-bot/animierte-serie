// w01 „Zeitreise“ – Wissenschafts-Test (Querformat lang, 3D-Welt + 2D-Figuren, neuer Look + Comic, erscheint So 27.12.2026).
// Handlung, Fakten und Zeilennummern: zeilen.py / plan.md. Orte: Opas Garage mit Karton-Zeitmaschine (Thumbnail-Motiv 1), Vorstadt mit
// unserem Haus und Finsters Zaun, Flughafen, Bergsee mit Papas Auto, Weltall mit Raumstation und goldener Uhr (Thumbnail-Motiv 2),
// Keller („Schwerkraft-Raum“), Menge vor dem Haus, Opas Stube, Opas alter Klassenraum (Hawking-Party), Finsters Garage.
// Regeln: #46/#49 nichts steckt ineinander, #56 jede Einstellung mit Handlung + Nebenfiguren, kein Licht-Motiv, kein Wackeln.
import * as B from "../folge.js";
B.neuerLook(); B.Fg.comic();
await B.laden(); const { Z, E, DAUER } = B.F;
const S = await import("../bausteine.js"), K = await import("../kulissen.js"), W = await import("../welten.js"), M = await import("../memes.js"), O = await import("../objekte.js");
const { ich, opa, mama, papa, bruder } = await import("../bibliothek-2d/figuren.js"); const { STARS, LEUTE } = await import("../bibliothek-2d/stars.js");
const { V, sh, kamera, Fg, Wt, Al, THREE, T } = B; const { stell, kl, anteil, cut, teil, std, phys, box, kug, zyl, weg, kz } = S;
const ease = B.ease, eio = B.easeIO, lerp = B.lerp, lerpV = B.lerpV, TXT = (de, en) => T({ de, en: en ?? de });
const wz = S.wortzeit({});
const M_ = (i, a) => lerp(Z[i], E[i], a);   // Zeitpunkt innerhalb einer Zeile
const LK = B.Lk.LOOK;

// =================== FIGUREN ===================
const f_ = (o) => Fg.figur({ aufloesung: 1.2, ...o });
const ruby = f_(STARS.ruby.opt), finster = f_(STARS.finster.opt), fritz = f_(STARS.fritz.opt);
const finsterK = f_({ ...STARS.finster.opt, haelt: "handy" });          // Finster filmt
const pilot = f_(LEUTE.pilot), astro = f_(LEUTE.astronautin), repo = f_({ ...LEUTE.reporterin, haelt: "mikrofon" }), prof = f_(LEUTE.professor), koechin = f_(LEUTE.koechin);
const ichAstro = f_({ ...LEUTE.astronautin, koerper: undefined, hemd: "#fbfbfd", hose: "#fbfbfd", schuhe: "#fbfbfd", guertel: "#d8262e", brust: "▬", brustFarbe: "#d8262e", haut: "#f0c8a0", haare: "#5a3418", frisur: "strubbel", kopfhoerer: true, skala: ich.userData.s.skala ?? 0.74 });   // wie in Jonathans Thumbnail: weißer Anzug, rote Streifen, Glashelm, Kopfhörer
const ALLE = [ich, opa, mama, papa, bruder, ruby, finster, finsterK, fritz, pilot, astro, repo, prof, koechin, ichAstro];
const geh = (f, p0, p1, t, t0, t1, pose = {}, renn = false) => { const a = kl((t - t0) / (t1 - t0)); return stell(f, lerpV(p0, p1, a), S.richt(p0, p1), { ...(a > 0 && a < 1 ? (renn ? { renn: 1 } : { lauf: 1 }) : {}), phase: t * (renn ? 10 : 6), ...pose }); };
const nah = (q, f, abst, seite = 0, h = 0, fov = 40) => S.nahK(q, f, KE.g.visible ? Math.min(abst, 4.2) : abst, seite, h, KE.g.visible ? fov + 8 : fov);
const ziel2 = (q, von0, von1, auf0, auf1, fov = 46) => kamera.fahrt(q, von0, von1, auf0, auf1, fov);

// =================== REQUISITEN ===================
const leinw = (w, h, px, zeichne) => { const l = Al.leinwand(w, h, { px }); l.userData.zeichne(zeichne); return l; };
const rund = (x, X, Y, W_, H_, r) => { x.beginPath(); x.roundRect(X, Y, W_, H_, r); };
// --- Handy (groß genug für Nahaufnahmen), Bildschirm neu zeichnen mit handyBild(art) ---
const HANDY = (() => { const g = new THREE.Group(); g.add(S.box(0.95, 1.7, 0.1, phys("#16161c", 0.3, 0.6))); const s = Al.leinwand(0.84, 1.52, { px: 600 }); s.position.z = 0.056; g.add(s); g.userData.s = s; return weg(g); })();
let HANDY_ART = null;
const NOVA_FACE = (x, cx, cy, r, ges = "neutral") => { const v = x.createRadialGradient(cx, cy, r * 0.2, cx, cy, r); v.addColorStop(0, "#7af6ff"); v.addColorStop(1, "#1a7ab8"); x.fillStyle = v; x.beginPath(); x.arc(cx, cy, r, 0, 6.29); x.fill();
  x.fillStyle = "#06223a"; for (const d of [-1, 1]) { x.beginPath(); x.ellipse(cx + d * r * 0.32, cy - r * 0.12, r * 0.1, r * (ges === "zu" ? 0.03 : 0.16), 0, 0, 6.29); x.fill(); }
  x.strokeStyle = "#06223a"; x.lineWidth = r * 0.07; x.lineCap = "round"; x.beginPath(); if (ges === "froh") x.arc(cx, cy + r * 0.2, r * 0.3, 0.3, Math.PI - 0.3); else { x.moveTo(cx - r * 0.25, cy + r * 0.38); x.lineTo(cx + r * 0.25, cy + r * 0.38); } x.stroke(); };
const handyBild = (art) => { if (HANDY_ART === art) return; HANDY_ART = art; HANDY.userData.s.userData.zeichne((x, w, h) => {
  const bg = x.createLinearGradient(0, 0, 0, h); bg.addColorStop(0, "#0e1a36"); bg.addColorStop(1, "#1a0e36"); x.fillStyle = bg; x.fillRect(0, 0, w, h); x.textAlign = "center"; x.fillStyle = "#fff";
  const txt = (s, y, px, farbe = "#ffffff", fett = 900) => { x.font = `${fett} ${px}px 'Inter Display', Inter, sans-serif`; x.fillStyle = farbe; String(s).split("\n").forEach((z, i) => x.fillText(z, w / 2, y + i * px * 1.15)); };
  const [a, ...rest] = art.split("|");
  if (a === "geloescht") { x.fillStyle = "#e83a3a"; x.beginPath(); x.arc(w / 2, h * 0.3, 70, 0, 6.29); x.fill(); txt("✕", h * 0.3 + 34, 96); txt(B.T({ de: "Video gelöscht", en: "Video deleted" }), h * 0.52, 46);
    txt(B.T({ de: "In den Papierkorb verschoben.\nWird nach 7 Tagen endgültig gelöscht.", en: "Moved to trash.\nPermanently deleted after 7 days." }), h * 0.6, rest[0] === "gross" ? 27 : 15, rest[0] === "gross" ? "#ffffff" : "#a8b0c8", rest[0] === "gross" ? 800 : 600); }
  if (a === "nova") { NOVA_FACE(x, w / 2, h * 0.3, 110, rest[1] || "neutral"); txt("NOVA", h * 0.52, 40, "#7af6ff"); txt(rest[0] || "", h * 0.64, rest[0]?.length > 14 ? 40 : 66); }
  if (a === "kanal") { x.fillStyle = "#c8283a"; x.fillRect(0, 0, w, h * 0.12); txt("FINSTER TV", h * 0.085, 42); x.fillStyle = "#2a2a34"; x.fillRect(40, h * 0.18, w - 80, h * 0.34); txt("▶", h * 0.4, 110, "#fff"); txt(rest[0] || "", h * 0.62, 34); txt(rest[1] || "", h * 0.75, 50, "#ffd23a"); }
  if (a === "akku") { x.fillStyle = "#000"; x.fillRect(0, 0, w, h); x.strokeStyle = "#e83a3a"; x.lineWidth = 12; rund(x, w / 2 - 90, h * 0.4, 180, 90, 14); x.stroke(); x.fillStyle = "#e83a3a"; x.fillRect(w / 2 - 78, h * 0.4 + 12, 14, 66); }
  if (a === "papierkorb") { txt("🗑", h * 0.3, 140); txt(rest[0] || "", h * 0.5, 44); x.fillStyle = "#2a3a5a"; rund(x, 60, h * 0.6, w - 120, 110, 30); x.fill(); txt(B.T({ de: "Wiederherstellen", en: "Restore" }), h * 0.6 + 70, 44, "#7af6ff"); }
  if (a === "ok") { x.fillStyle = "#2ac85a"; x.beginPath(); x.arc(w / 2, h * 0.32, 90, 0, 6.29); x.fill(); txt("✓", h * 0.32 + 44, 120); txt(B.T({ de: "Wiederhergestellt", en: "Restored" }), h * 0.55, 48); txt("11:59:58", h * 0.66, 60, "#ffd23a"); }
  if (a === "mail") { txt("✉", h * 0.25, 130, "#7af6ff"); txt("27.12.2087", h * 0.42, 52, "#ffd23a"); txt(B.T({ de: "Von: ich", en: "From: me" }), h * 0.52, 40); txt(B.T({ de: "Es hat funktioniert.", en: "It worked." }), h * 0.65, 44, "#ffffff"); }
  if (a === "navi") { x.fillStyle = "#e8eef0"; x.fillRect(0, 0, w, h); x.strokeStyle = "#c8d0d8"; x.lineWidth = 30; for (let i = 0; i < 5; i++) { x.beginPath(); x.moveTo(0, 120 + i * 220); x.lineTo(w, 60 + i * 230); x.stroke(); } x.fillStyle = "#5ab0e8"; x.beginPath(); x.ellipse(w * 0.75, h * 0.8, 160, 110, 0, 0, 6.29); x.fill();
    x.fillStyle = "#2a6ae8"; x.beginPath(); x.arc(w * 0.3, h * 0.35, 22, 0, 6.29); x.fill(); x.fillStyle = "#e83a3a"; x.beginPath(); x.arc(w * 0.72, h * 0.78, 22, 0, 6.29); x.fill(); x.setLineDash([16, 12]); x.strokeStyle = "#e83a3a"; x.lineWidth = 6; x.beginPath(); x.moveTo(w * 0.3, h * 0.35); x.lineTo(w * 0.72, h * 0.78); x.stroke(); x.setLineDash([]);
    txt(B.T({ de: "+10 km am Tag", en: "+10 km a day" }), h * 0.12, 48, "#e83a3a"); }
  if (a === "strahl") { txt("NOVA", h * 0.1, 40, "#7af6ff"); ["2030", "2050", "2087"].forEach((j, i) => { const y = h * (0.25 + i * 0.22); x.fillStyle = "#2a3a5a"; rund(x, 50, y - 50, w - 100, 120, 26); x.fill(); txt(j, y + 10, 52); txt("0 %", y + 56, 40, "#ff5a5a"); }); }
}); };
const handyIn = (f, rechts = true, dy = 0, kipp = -0.25) => { HANDY.visible = true; HANDY.scale.setScalar(0.42); f.updateMatrixWorld(true); const p = Fg.handPos(f, rechts); HANDY.position.copy(p).add(V(0, 0.3 + dy, 0)); HANDY.rotation.set(kipp, f.rotation.y, 0, "YXZ"); return HANDY; };
const handyNah = (q, f, art, abst = 2.0) => { handyBild(art); handyIn(f, true, 0.35, 0); const p = HANDY.position.clone(), d = V(Math.sin(f.rotation.y), 0, Math.cos(f.rotation.y)); kamera.fahrt(q, p.clone().addScaledVector(d, abst + 0.4).add(V(0, 0.15, 0)), p.clone().addScaledVector(d, abst), p, p, 40); };

// --- Karton-Zeitmaschine (Thumbnail: Kartons, runde Luke mit lila Wirbel, zwei Spulen mit Glühbirnen, Satellitenschüssel, Zeigeranzeige, 3 Knöpfe rot/gelb/grün, Klebeband, rote + blaue Kabel) ---
const KARTON = std({ color: "#c8935a", roughness: 0.9 }), KLEBE = std({ color: "#d8d0b8", roughness: 0.5 });
const ZM = (() => { const g = new THREE.Group();
  const k1 = box(3.4, 3.2, 2.6, KARTON); k1.position.y = 1.6; g.add(k1); const k2 = box(2.2, 1.4, 2.0, KARTON); k2.position.set(-0.3, 3.9, 0); g.add(k2); const k3 = box(1.2, 1.0, 1.2, KARTON); k3.position.set(1.0, 3.7, 0.2); g.add(k3);
  for (const [x, y, w_, h_] of [[0, 1.6, 3.42, 0.22], [0, 2.7, 3.42, 0.18], [-0.3, 3.9, 2.22, 0.2]]) { const b = box(w_, h_, 2.64, KLEBE); b.position.set(x, y, 0); g.add(b); }
  const luke = new THREE.Group(); luke.position.set(-0.2, 1.7, 1.32); g.add(luke); const ring = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.14, 12, 40), phys("#8a8c96", 0.3, 0.6)); luke.add(ring);
  const wirbel = Al.leinwand(1.9, 1.9, { px: 400 }); wirbel.position.z = 0.012; luke.add(wirbel);   /* vor der Kartonwand (z 1,30), sonst Z-Fighting */ g.userData.wirbel = (t, an = 1) => wirbel.userData.zeichne((x, w, h) => { x.fillStyle = "#1a0a2e"; x.fillRect(0, 0, w, h); x.save(); x.translate(w / 2, h / 2); x.rotate(t * 2.2);
    for (let i = 0; i < 5; i++) { x.strokeStyle = ["#b05aff", "#7a3aff", "#ff7af0", "#5a8aff", "#d8a0ff"][i]; x.globalAlpha = 0.25 + 0.65 * an; x.lineWidth = 16; x.beginPath(); for (let a = 0; a < 9; a += 0.1) { const r = a * 20 + i * 4; x.lineTo(Math.cos(a + i * 1.25) * r, Math.sin(a + i * 1.25) * r); } x.stroke(); } x.restore(); x.globalAlpha = 1;
    x.globalCompositeOperation = "destination-in"; x.beginPath(); x.arc(w / 2, h / 2, w / 2 - 4, 0, 6.29); x.fill(); x.globalCompositeOperation = "source-over"; });
  g.userData.luke = luke;
  const BIRNEN = []; for (const sx of [-1, 1]) { const sp = new THREE.Group(); sp.position.set(sx * 2.15, 0, 0.4); g.add(sp); const z = zyl(0.42, 0.42, 2.2, std({ color: "#b87333", metalness: 0.7, roughness: 0.35 }), 20); z.position.y = 1.1; sp.add(z);
    for (let i = 0; i < 9; i++) { const r_ = new THREE.Mesh(new THREE.TorusGeometry(0.45, 0.05, 6, 20), std({ color: "#d8904a", metalness: 0.8, roughness: 0.3 })); r_.rotation.x = Math.PI / 2; r_.position.y = 0.3 + i * 0.2; sp.add(r_); }
    const fass = zyl(0.16, 0.2, 0.25, std({ color: "#9a9aa4", metalness: 0.6 })); fass.position.y = 2.35; sp.add(fass); const bi = kug(0.3, new THREE.MeshStandardMaterial({ color: "#fff6d0", emissive: "#ffd060", emissiveIntensity: 0.2, roughness: 0.2 })); bi.position.y = 2.7; sp.add(bi); BIRNEN.push(bi); }
  g.userData.birnen = (a) => BIRNEN.forEach(b => { b.material.emissiveIntensity = 0.2 + 1.6 * a; });
  const sch = new THREE.Group(); sch.position.set(-0.6, 4.6, 0); g.add(sch); const sm = new THREE.Mesh(new THREE.SphereGeometry(0.9, 24, 12, 0, 6.29, 0, 0.9), std({ color: "#e8eaee", side: THREE.DoubleSide, metalness: 0.3, roughness: 0.4 })); sm.rotation.x = -2.2; sm.position.y = 0.6; sch.add(sm);
  const st_ = zyl(0.06, 0.06, 0.8, std({ color: "#8a8c96" })); st_.position.y = 0.3; sch.add(st_);
  const anz = leinw(0.9, 0.7, 220, (x, w, h) => { x.fillStyle = "#f4f0e0"; x.fillRect(0, 0, w, h); x.strokeStyle = "#222"; x.lineWidth = 6; x.strokeRect(3, 3, w - 6, h - 6); x.beginPath(); x.arc(w / 2, h * 0.85, h * 0.6, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); x.fillStyle = "#e83a3a"; x.fillRect(w * 0.7, h * 0.2, 8, h * 0.2); });
  anz.position.set(1.0, 2.6, 1.32); g.add(anz); const zeiger = box(0.04, 0.34, 0.03, std({ color: "#e83a3a" })); zeiger.geometry.translate(0, 0.17, 0); zeiger.position.set(1.0, 2.36, 1.36); g.add(zeiger); g.userData.zeiger = (a) => { zeiger.rotation.z = 0.9 - 1.8 * a; };
  g.userData.knopf = []; ["#e83a3a", "#f2c21a", "#2ac85a"].forEach((c, i) => { const b = zyl(0.16, 0.16, 0.14, std({ color: c, roughness: 0.4 }), 18); b.rotation.x = Math.PI / 2; b.position.set(0.7 + i * 0.4, 1.0, 1.34); g.add(b); g.userData.knopf.push(b); });
  const kab = (pts, c) => { const cu = new THREE.CatmullRomCurve3(pts.map(p => V(...p))); const m = new THREE.Mesh(new THREE.TubeGeometry(cu, 40, 0.06, 8), std({ color: c, roughness: 0.5 })); g.add(m); return m; };
  g.userData.rotKabel = kab([[1.3, 3.3, 1.3], [1.9, 3.0, 1.6], [2.15, 2.4, 0.9]], "#e8242e"); kab([[-1.3, 3.3, 1.3], [-1.9, 2.8, 1.6], [-2.15, 2.4, 0.9]], "#2a5ae8"); kab([[1.7, 0.2, 1.2], [2.6, 0.08, 2.0], [3.4, 0.08, 1.0]], "#e8242e"); kab([[-1.7, 0.2, 1.2], [-2.6, 0.08, 2.2], [-3.6, 0.08, 1.2]], "#2a5ae8");
  g.userData.wirbel(0, 0.6); g.userData.birnen(0); g.userData.zeiger(0); return weg(g); })();
// Rauch: graue Kugeln, steigen, wachsen (reine Funktion von t)
const RAUCH = (() => { const g = new THREE.Group(), r = S.zuf(9), m = new THREE.MeshStandardMaterial({ color: "#8a8a92", roughness: 1, transparent: true, opacity: 0.75, depthWrite: false }); g.userData.k = [];
  for (let i = 0; i < 26; i++) { const k = kug(0.6, m, 10); k.userData.b = [r() * 2.4 - 1.2, r() * 0.8, r() * 1.6 - 0.8, r() * 3, 0.6 + r() * 0.8]; g.add(k); g.userData.k.push(k); }
  g.userData.setze = (t, staerke = 1) => { g.visible = staerke > 0; g.userData.k.forEach((k) => { const [x, y, z, ph, s] = k.userData.b, u = ((t * 0.35 + ph / 3) % 1); k.position.set(x * (1 + u), 1.0 + y + u * 6, z * (1 + u)); k.scale.setScalar(s * (0.5 + u * 1.6) * staerke); }); m.opacity = 0.75 * staerke; }; return weg(g); })();
const LUKE_AB = weg((() => { const l = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.14, 12, 40), phys("#8a8c96", 0.3, 0.6)); return l; })());

// --- Goldene Uhr (Thumbnail-Motiv 2) ---
const machUhr = () => { const g = new THREE.Group(); const r = new THREE.Mesh(new THREE.TorusGeometry(2.0, 0.28, 16, 48), phys("#e8b83a", 0.25, 0.8)); g.add(r); const zc = document.createElement("canvas"); zc.width = zc.height = 512; ((x, w, h) => { x.fillStyle = "#fffaf0"; x.fillRect(0, 0, w, h); x.fillStyle = "#3a2a1a"; x.font = "900 54px Inter"; x.textAlign = "center"; x.textBaseline = "middle"; for (let i = 1; i <= 12; i++) { const a = i / 12 * 6.283; x.fillText(i, w / 2 + Math.sin(a) * w * 0.38, h / 2 - Math.cos(a) * h * 0.38); } })(zc.getContext("2d"), 512, 512);
  const ztx = new THREE.CanvasTexture(zc); ztx.colorSpace = THREE.SRGBColorSpace; const z = new THREE.Mesh(new THREE.CircleGeometry(1.95, 48), new THREE.MeshBasicMaterial({ map: ztx })); z.position.z = -0.05; g.add(z); const zg = (l, b, c) => { const m = box(b, l, 0.06, std({ color: c })); m.geometry.translate(0, l / 2, 0); m.position.z = 0.05; g.add(m); return m; }; g.userData.std = zg(1.1, 0.14, "#2a1a10"); g.userData.min = zg(1.6, 0.09, "#2a1a10"); g.userData.sek = zg(1.7, 0.04, "#e83a3a"); return g; }; const GUHR = weg(machUhr());
const guhr = (t, tempo = 1) => { GUHR.userData.sek.rotation.z = -t * tempo * 1.2; GUHR.userData.min.rotation.z = -t * tempo * 0.1; GUHR.userData.std.rotation.z = -1.2 - t * tempo * 0.01; };

// --- Kleinkram ---
const ENTE = weg((() => { const g = new THREE.Group(), ge = std({ color: "#f2c21a", roughness: 0.5 }); const k = kug(0.35, ge); k.scale.set(1.2, 0.8, 1); g.add(k); const h = kug(0.2, ge); h.position.set(0.25, 0.32, 0); g.add(h); const s = box(0.16, 0.06, 0.1, std({ color: "#ff8a1a" })); s.position.set(0.45, 0.3, 0); g.add(s); for (const z of [-0.08, 0.08]) { const a = kug(0.03, std({ color: "#111" })); a.position.set(0.37, 0.38, z); g.add(a); } return g; })());
const SPARSCHWEIN = weg((() => { const g = new THREE.Group(), r = std({ color: "#ff8ab0", roughness: 0.4 }); const k = kug(0.55, r); k.scale.set(1.3, 1, 1); k.position.y = 0.6; g.add(k); const n = zyl(0.2, 0.2, 0.2, r); n.rotation.z = Math.PI / 2; n.position.set(0.75, 0.6, 0); g.add(n); for (const [x, z] of [[-0.4, -0.3], [-0.4, 0.3], [0.4, -0.3], [0.4, 0.3]]) { const b = zyl(0.1, 0.1, 0.3, r); b.position.set(x, 0.15, z); g.add(b); } const sl = box(0.4, 0.04, 0.06, std({ color: "#3a1a2a" })); sl.position.y = 1.15; g.add(sl); return g; })());
const SPIEGEL = [0, 1].map(() => weg((() => { const g = new THREE.Group(); g.add(box(1.0, 1.4, 0.06, std({ color: "#e4eef6", metalness: 0.25, roughness: 0.15 }))); const r = box(1.1, 1.5, 0.02, std({ color: "#c8d0d8", metalness: 0.3, roughness: 0.3 })); r.position.z = -0.045; g.add(r); return g; })()));
const PAPIER = weg((() => { const g = new THREE.Group(); const p = box(1.6, 2.2, 0.02, std({ color: "#fbfaf4" })); g.add(p); const s = zyl(0.04, 0.04, 1.2, std({ color: "#f2c21a" })); s.rotation.x = Math.PI / 2; g.add(s); return g; })());
const SCHLUESSEL = weg(O.goldschluessel ? O.goldschluessel() : box(0.2, 0.5, 0.05, std({ color: "#d8b040" })));
const SPAGHETTI = weg((() => { const g = new THREE.Group(); for (let i = 0; i < 5; i++) { const s = zyl(0.02, 0.02, 1.6, std({ color: "#f2d88a" })); s.position.x = i * 0.05 - 0.1; g.add(s); } return g; })());
const PFANNE_EI = weg((() => { const g = new THREE.Group(); const e = zyl(0.3, 0.32, 0.03, std({ color: "#ffffff" }), 20); g.add(e); const d = kug(0.13, std({ color: "#ffb81a" })); d.scale.y = 0.5; d.position.y = 0.03; g.add(d); return g; })());

// =================== ORTE ===================
const ort = (x, z) => (a, b, c) => V(x + a, b, z + c);
// --- Opas Garage (auch Finsters Garage, dann mit Postern) ---
const GA = O.garage({ breite: 16, tiefe: 14, hoehe: 7.5, wand: "#e4d4b4" }); GA.position.set(4000, 0, 0); Wt.scene.add(GA); GA.visible = false; const GP = ort(4000, 0); const GAR = { g: GA, pos: GP, H: 7.5 };
const POSTER = weg((() => { const g = new THREE.Group(); [["FINSTER TV", "#c8283a", -4], ["ZITTERT!", "#2a2a34", 4]].forEach(([s, c, x]) => { const p = leinw(3, 2, 400, (q, w, h) => { q.fillStyle = c; q.fillRect(0, 0, w, h); q.fillStyle = "#fff"; q.font = "900 70px Inter"; q.textAlign = "center"; q.fillText(s, w / 2, h / 2 + 24); }); p.position.set(x, 4.6, -6.45); g.add(p); }); return g; })()); GA.add(POSTER);
const garage = (t, { finsters = false, dunkel = false } = {}) => { GA.visible = true; POSTER.visible = finsters; if (dunkel) { Wt.himmel.visible = false; Wt.boden.visible = false; } S.innen(GAR, dunkel ? 1.5 : 18, dunkel ? "#5a6a9a" : "#ffe8c8", dunkel ? 2 : 9); GA.userData.licht.intensity = dunkel ? 0 : 8; GA.userData.tor(1);
  ZM.visible = true; ZM.position.copy(GP(1.5, 0, -2.6)); ZM.rotation.y = 0; ZM.scale.setScalar(1); };
// --- Vorstadt: unser Haus, Finsters Haus nebenan mit Zaun ---
const HAUS = S.unserHaus(); const VOR = HAUS.VOR;
const ZAUN = weg(O.zaun ? O.zaun({ laenge: 14 }) : box(14, 1.6, 0.2, std({ color: "#f4f0e8" })));
const aussen = (t) => { S.tag(); Wt.himmel.visible = true; Wt.boden.visible = true; };
// --- Flughafen, Klassenzimmer, Raumstation (kulissen.js) ---
const FH = K.flughafen(), KZ = K.klassenzimmer();
// --- Bergsee (welten.js) und Weltall ---
const WI = W.wildnis(), WR = W.weltraum(); const WELT = [WI, WR]; let AN = null; const zeige = (w) => { AN = w; };
const HELM = W.helm(1.0);
const AUTO = weg(O.trabi ? O.trabi({ farbe: "#2a6ae8" }) : O.sportwagen());
// --- Keller ---
const KE = S.raumBau(-6000, 3000, 16, 12, 5.6, "#9aa0a8", "#6a6a70"); KE.g.visible = false; const KP = KE.pos;
const KELLER = (() => { const g = KE.g, h = std({ color: "#8a6a4a", roughness: 0.8 }), me = std({ color: "#3a3a44", metalness: 0.5, roughness: 0.4 });
  const regal = new THREE.Group(); regal.position.set(-4, 0, -4.8); g.add(regal); for (const y of [0.2, 1.6, 3.0, 4.2]) { const b = box(5, 0.15, 1.4, h); b.position.y = y; regal.add(b); } for (const x of [-2.4, 2.4]) { const s = box(0.15, 4.4, 1.4, h); s.position.set(x, 2.2, 0); regal.add(s); }
  const ware = []; for (let i = 0; i < 8; i++) { const b = i % 3 === 0 ? zyl(0.35, 0.35, 0.6, me) : box(0.7, 0.6, 0.6, std({ color: ["#c8935a", "#5a7ab8", "#c83a3a"][i % 3] })); b.position.set(-1.8 + (i % 4) * 1.2, 1.95 + Math.floor(i / 4) * 1.4, 0); regal.add(b); ware.push(b); }
  const HANT = []; for (let i = 0; i < 4; i++) { const hg = new THREE.Group(); const st_ = zyl(0.06, 0.06, 1.4, me); st_.rotation.z = Math.PI / 2; hg.add(st_); for (const s of [-1, 1]) { const sc = zyl(0.35, 0.35, 0.18, std({ color: "#1a1a22" }), 18); sc.rotation.z = Math.PI / 2; sc.position.x = s * 0.55; hg.add(sc); } g.add(hg); HANT.push(hg); }
  const SACK = []; for (let i = 0; i < 6; i++) { const s = box(1.3, 0.5, 0.9, std({ color: "#7a5a3a", roughness: 1 })); g.add(s); SACK.push(s); }
  const lampe = kug(0.25, new THREE.MeshStandardMaterial({ color: "#fff2c0", emissive: "#ffd070", emissiveIntensity: 1.2 })); lampe.position.set(0, 5.2, 0); g.add(lampe);
  const stell_ = (k) => { const a = ease(kl(k)); regal.rotation.x = 1.45 * a; regal.position.z = -4.8 + 0.4 * a; HANT.forEach((hh, i) => { hh.position.set(-5 + i * 1.6 + 3.2 * a * (i % 2 ? 1 : -0.3), 0.35, -2.8 + 3.6 * a + i * 0.2); hh.rotation.y = a * (i + 1); });
    SACK.forEach((s, i) => { s.position.set(2.2 + (i % 3) * 1.4 - 2.0 * a, 0.25 + Math.floor(i / 3) * 0.5 * (1 - a), -4.4 + 3.4 * a * (0.4 + i * 0.12)); s.rotation.y = a * i * 0.5; }); };
  stell_(0); return { kippen: stell_ }; })();
const keller = (t) => { KE.g.visible = true; S.innen(KE, 12, "#ffd8a0", 7); };
// --- Opas Stube (Sofa, alter Fernseher) ---
const ST = S.raumBau(-9000, -3000, 16, 13, 6.5, "#d8c8a8", "#9a6a3a"); ST.g.visible = false; const SP = ST.pos;
const STUBE = (() => { const g = ST.g; const so = O.sofa({ farbe: "#8a5a3a", kissen: "#e8c860" }); so.position.set(0, 0, -4.4); g.add(so); const fe = O.fernseher({ breite: 3.4 }); fe.position.set(5.6, 2.6, 0); fe.rotation.y = -Math.PI / 2; g.add(fe);
  const schr = box(1.4, 1.4, 4, std({ color: "#6a4a2a" })); schr.position.set(6.6, 0.7, 0); g.add(schr); const bild = leinw(3.1, 1.85, 600, () => {}); bild.position.set(5.4, 2.6, 0); bild.rotation.y = -Math.PI / 2; g.add(bild);
  const lade = box(1.6, 2.4, 0.9, std({ color: "#7a5232" })); lade.position.set(-6.5, 1.2, -4.5); g.add(lade); const la = new THREE.PointLight("#ffd8a0", 0, 18, 1.5); la.position.set(-5, 4, 2); g.add(la);
  return { bild, lampe: la, tvAn: (an, t = 0) => bild.userData.zeichne((x, w, h) => { if (!an) { x.fillStyle = "#101014"; x.fillRect(0, 0, w, h); return; } const v = x.createLinearGradient(0, 0, 0, h); v.addColorStop(0, "#ffd8a8"); v.addColorStop(1, "#c87a5a"); x.fillStyle = v; x.fillRect(0, 0, w, h);
    x.fillStyle = "#f0d0b8"; x.beginPath(); x.arc(w * 0.5, h * 0.42, 70, 0, 6.29); x.fill(); x.fillStyle = "#d8d8dc"; x.beginPath(); x.arc(w * 0.5, h * 0.34, 74, Math.PI, 0); x.fill(); x.fillStyle = "#8a5ab8"; x.fillRect(w * 0.36, h * 0.6, w * 0.28, h * 0.4);
    x.fillStyle = "#3a2a1a"; x.beginPath(); x.arc(w * 0.5, h * 0.5, 14 + 6 * Math.abs(Math.sin(t * 5)), 0, 6.29); x.fill(); x.fillStyle = "#fff"; x.font = "900 60px Inter"; x.fillText("♪", w * 0.7, h * 0.3 - 10 * Math.sin(t * 2)); x.fillText("♫", w * 0.22, h * 0.4 + 10 * Math.sin(t * 2.3)); }) }; })();
const stube = (t, abend = false) => { ST.g.visible = true; S.innen(ST, abend ? 10 : 16, abend ? "#ffc888" : "#ffe8c8", abend ? 6 : 9); STUBE.lampe.intensity = abend ? 6 : 0; };
// --- Menge (Tag 4) ---
const MENGE_P = (() => { const r = S.zuf(41), p = []; for (let i = 0; i < 96; i++) { const reihe = Math.floor(i / 16), x = 6 + reihe * 1.9 + r() * 0.8, z = -14 + (i % 16) * 1.8 + r() * 0.6; if (Math.abs(z) < 2.4 && x < 9) continue; p.push({ x, z, ph: r() * 6, s: 0.85 + r() * 0.3 }); } return p; })();
const MENGE = Fg.F2.mengeEigen(Wt.scene, MENGE_P.length, Array.from({ length: 18 }, (_, i) => ({ hemd: ["#e8603a", "#3a6ac8", "#e8c040", "#4a9a5a", "#c85a8a", "#3aa0a0", "#8a4ac8", "#f4f4f4", "#2a2a3a"][i % 9], hose: ["#2a2a3a", "#3a3a52", "#4a3a2a", "#2a3a5a"][i % 4],
  haut: ["#f2cfa8", "#e0a878", "#c88a5a", "#9a6038", "#6a4028", "#f2d0b0"][(i * 5) % 6], haare: ["#2a1a10", "#5a3a1a", "#1a1a1a", "#c8a050", "#a8a8a8"][(i * 3) % 5], frisur: ["kurz", "zopf", "strubbel", "locken", "dutt", "glatze", "lang"][(i * 3) % 7], brille: i % 6 === 1, kind: i % 5 === 3, kurzeHose: false })),
  [{ ges: "staunen", armL: 0.1, armR: 0.1 }, { ges: "froh", armL: 0.2, armR: 1.6 }, { ges: "lachen", armL: 0.4, armR: 2.6 }, { ges: "traurig", armL: 0.1, armR: 0.1 }]);
let MENGE_AN = null; const menge = (t, modus = 0, weg = null) => { MENGE_AN = { t, modus, weg }; };   // weg = [Start, Ende] der Kamerafahrt: Leute zu nah an der ganzen Fahrt bleiben die ganze Einstellung weg (kein Aufploppen)
const abstandWeg = (x, z, C, weg) => { if (!weg) return Math.hypot(x - C.x, z - C.z); const [a, b] = weg, dx = b.x - a.x, dz = b.z - a.z, L = dx * dx + dz * dz || 1, u = Math.max(0, Math.min(1, ((x - a.x) * dx + (z - a.z) * dz) / L)); return Math.hypot(x - a.x - u * dx, z - a.z - u * dz); };
const mengeFertig = () => { MENGE.im.visible = !!MENGE_AN; if (!MENGE_AN) return; const { t, modus, weg } = MENGE_AN; const C = Wt.cam.position; MENGE.setzen(MENGE_P.map((p, i) => abstandWeg(VOR(p.x, 0, p.z).x, VOR(p.x, 0, p.z).z, C, weg) < 6.5 ? null : ({ x: VOR(p.x, 0, p.z).x, y: 0.1, z: VOR(p.x, 0, p.z).z, s: p.s, v: i % 18, p: modus === 1 ? (i % 3 ? 1 : 0) : modus === 2 ? (i % 2 ? 2 : 1) : modus === 3 ? 3 : 0, hinten: false, kipp: 0.03 * Math.sin(t * 1.3 + p.ph) })), Wt.cam, Wt); };

// =================== HILFEN FÜR LICHT ===================
const all = () => { zeige(WR); Wt.himmel.visible = false; Wt.boden.visible = false; Wt.U.uTag.value = 1; Wt.hemi.intensity = 0.2; Wt.hemi.color.set("#8aa0d0"); Wt.hemi.groundColor.set("#10121c"); LK.dunst = 0; WR.licht(2.7); S.L.letzt = () => B.licht(0, "#fff", 0, "#fff"); };
const see = () => { zeige(WI); S.tag(); Wt.boden.visible = false; };

// =================== WEITERE REQUISITEN ===================
const FLIEGER = weg(K.flugzeug("#e83a3a"));
const GUHR2 = weg(machUhr());
const SAT = weg((() => { const g = new THREE.Group(); g.add(box(1.2, 1.2, 1.6, phys("#d8b040", 0.3, 0.7))); for (const s of [-1, 1]) { const p = box(3.2, 0.06, 1.2, std({ color: "#2a4ab8", metalness: 0.5, roughness: 0.3 })); p.position.x = s * 2.3; g.add(p); } const a = zyl(0.05, 0.05, 1, std({ color: "#ccc" })); a.position.y = 1; g.add(a); return g; })());
const LOCH = weg((() => { const g = new THREE.Group(); g.add(kug(6, new THREE.MeshBasicMaterial({ color: "#000000" }), 32)); const r = new THREE.Mesh(new THREE.RingGeometry(7.5, 16, 64), new THREE.MeshBasicMaterial({ color: "#ff9a3a", side: THREE.DoubleSide, transparent: true, opacity: 0.85 })); r.rotation.x = -Math.PI / 2 + 0.25; g.add(r);
  const r2 = new THREE.Mesh(new THREE.RingGeometry(6.4, 7.4, 64), new THREE.MeshBasicMaterial({ color: "#fff0c0", side: THREE.DoubleSide })); r2.rotation.x = -Math.PI / 2 + 0.25; g.add(r2); g.userData.ring = r; return g; })());
const WURM = weg((() => { const g = new THREE.Group(); const prof = []; for (let i = 0; i <= 20; i++) { const y = i / 20 * 10 - 5; prof.push(new THREE.Vector2(0.8 + 0.09 * y * y * Math.abs(y) * 0.35 + 0.02, y)); }
  const m = new THREE.Mesh(new THREE.LatheGeometry(prof, 40), new THREE.MeshBasicMaterial({ color: "#7af6ff", wireframe: true, transparent: true, opacity: 0.8 })); g.add(m); g.userData.m = m; return g; })());
const SCHILD = weg(leinw(6, 1.3, 900, (x, w, h) => { x.fillStyle = "#2a2a6a"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffd23a"; x.font = "900 58px Inter"; x.textAlign = "center"; x.fillText(B.T({ de: "WILLKOMMEN, ZEITREISENDE!", en: "WELCOME, TIME TRAVELLERS!" }), w / 2, h / 2 + 34); }));
const BALLONS = weg((() => { const g = new THREE.Group(), r = S.zuf(3); for (let i = 0; i < 14; i++) { const b = kug(0.45, std({ color: ["#e83a3a", "#f2c21a", "#3a8ae8", "#2ac85a", "#c85ac8"][i % 5], roughness: 0.3 })); b.scale.y = 1.2; b.position.set(r() * 16 - 8, 6.4 + r() * 1.2, -12 + r() * 10); g.add(b); } return g; })());
const TORTE = weg(O.torte({ text: "2009", stufen: 2 })); TORTE.userData.s = 0.45;
const TISCH = weg((() => { const g = new THREE.Group(), h = std({ color: "#f4f4f4" }); const p = box(5, 0.15, 2, h); p.position.y = 2.2; g.add(p); const d = box(5.2, 1.6, 2.1, std({ color: "#e8404a" })); d.position.y = 1.5; g.add(d); return g; })());
const MOLEKUEL = weg((() => { const g = new THREE.Group(), r = S.zuf(5); const pts = []; for (let i = 0; i < 9; i++) { const p = V(r() - 0.5, r() - 0.5, r() - 0.5).multiplyScalar(1.4); pts.push(p); const k = kug(0.14, std({ color: ["#e83a3a", "#3a8ae8", "#f4f4f4"][i % 3] })); k.position.copy(p); g.add(k); }
  for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i], l = a.distanceTo(b); const s = zyl(0.03, 0.03, l, std({ color: "#888" })); s.position.copy(a).lerp(b, 0.5); s.lookAt(b); s.rotateX(Math.PI / 2); g.add(s); } return g; })());
const LICHTRING = weg((() => { const g = new THREE.Group(); const k = []; for (let i = 0; i < 18; i++) { const q = kug(0.09, new THREE.MeshBasicMaterial({ color: "#ffe86a" })); g.add(q); k.push(q); } const bahn = new THREE.Mesh(new THREE.TorusGeometry(1.4, 0.03, 8, 64), new THREE.MeshBasicMaterial({ color: "#5a6a9a" })); g.add(bahn); g.userData.setze = (t) => k.forEach((q, i) => { const a = t * 2 + i * 0.35; q.position.set(Math.cos(a) * 1.4, Math.sin(a) * 1.4, 0); q.visible = i < 6; }); return g; })());
const LAMPE = weg((() => { const g = new THREE.Group(); const z = zyl(0.12, 0.09, 0.6, std({ color: "#2a2a34" })); z.rotation.x = Math.PI / 2; g.add(z); const l = new THREE.SpotLight("#fff2c8", 0, 30, 0.5, 0.5, 1.2); l.position.z = 0.3; const tg = new THREE.Object3D(); tg.position.z = 5; g.add(l, tg); l.target = tg; g.userData.l = l; return g; })());
const HECKE = weg(O.hecke({ laenge: 10 }));

// =================== HILFEN ===================
const neu = (t, i) => cut(t, Z[i]);
const tag_ = (t, nr) => S.karte(B.T({ de: `TAG ${nr}`, en: `DAY ${nr}` }), null, "gelb");
const legen = (m, p, ry = 0, rx = 0, rz = 0) => { m.visible = true; m.position.copy(p); m.rotation.set(rx, ry, rz, "YXZ"); return m; };
// Handy groß vor der Kamera (Bildschirm füllt ~70 % der Höhe), Kamera bleibt fast stehen
const handyVor = (t, i, art, von, auf, push = 0.25, abst = 2.6) => { handyBild(art); const q = anteil(t, Z[i], E[i]), d = auf.clone().sub(von).normalize(), c = von.clone().addScaledVector(d, push * q);
  kamera.fahrt(0, c, c, auf, auf, 40); HANDY.visible = true; HANDY.scale.setScalar(1); HANDY.position.copy(c).addScaledVector(d, abst).add(V(0, -0.05 * abst / 2.6, 0)); HANDY.lookAt(c); HANDY.rotateZ(0.04 * Math.sin(t * 0.8)); };
const fliegt = (t, p0, p1, t0, t1, s = 1) => { const a = anteil(t, t0, t1); legen(FLIEGER, lerpV(p0, p1, a), S.richt(p0, p1) - Math.PI / 2, 0, 0); FLIEGER.scale.setScalar(s); };
// Standorte
const G_ICH = GP(-3.4, 0, 1.8), G_RUBY = GP(-5.4, 0, -0.6), G_OPA = GP(4.6, 0, 2.2), G_TUER = GP(0.5, 0, 6.2);
const garTotale = (q, fov = 52) => kamera.fahrt(q, GP(-0.6, 4.3, 12.5), GP(0.4, 4.1, 11.5), GP(0, 2.9, -1.5), GP(0.2, 2.9, -1.5), fov);
const zmNah = (q) => kamera.fahrt(q, GP(0.2, 3.4, 6.5), GP(0.6, 3.2, 5.6), GP(1.4, 2.4, -1.4), GP(1.5, 2.3, -1.4), 44);
const vorTotale = (q, fov = 50) => kamera.fahrt(q, VOR(21, 5.2, 7), VOR(20, 5.0, 5.5), VOR(3, 2.6, -2.5), VOR(3, 2.6, -3), fov);
const zaunK = (q) => kamera.fahrt(q, VOR(12.5, 3.6, -1.5), VOR(12.0, 3.5, -2.5), VOR(4.5, 2.6, -8.5), VOR(4.5, 2.6, -8.8), 46);
const Z_ICH = VOR(4.2, 0.1, -6.6), Z_FIN = VOR(4.8, 0.1, -10.8);
const fhTotale = (q, fov = 52) => kamera.fahrt(q, FH.pos(-1, 4.4, 15), FH.pos(1, 4.2, 13.5), FH.pos(0, 3.8, -6), FH.pos(0.5, 3.8, -6), fov);
const ALL_P = WR.pos(0, 70, 90);
const allK = (q, p, fov = 50, s = 1) => kamera.fahrt(q, p.clone().add(V(1 * s, 3 * s, 12 * s)), p.clone().add(V(-0.5 * s, 3.2 * s, 11 * s)), p.clone().add(V(1.5, 2.4, -10)), p.clone().add(V(1.2, 2.5, -10)), fov);
const kelTotale = (q, fov = 58) => kamera.fahrt(q, KP(-0.5, 3.6, 5.2), KP(0.5, 3.4, 4.8), KP(0, 2.0, -2.5), KP(0, 2.0, -2.5), fov);
const stTotale = (q, fov = 52) => kamera.fahrt(q, SP(-0.4, 4.0, 5.8), SP(0.4, 3.8, 5.4), SP(0, 2.2, -3), SP(0, 2.2, -3), fov);
const kzTotale = (q, fov = 52) => kamera.fahrt(q, KZ.pos(-0.4, 4.6, 8.5), KZ.pos(0.4, 4.4, 7.6), KZ.pos(0, 3.6, -8), KZ.pos(0, 3.6, -8), fov);
const SITZ_OPA = SP(-1.0, 1.5, -4.0), SITZ_ICH = SP(1.3, 1.5, -4.0);
const ZM_T = (t) => { ZM.userData.wirbel(t, 1); };
const sitzSofa = (f, p, pose = {}) => stell(f, p, 0, { sitz: 2, ...pose });
const rauchen = (t, st = 1) => { RAUCH.visible = true; RAUCH.position.copy(GP(1.2, 0.5, -2.4)); RAUCH.userData.setze(t, st); };
const fhBack = (t) => { FH.an(t); K.licht(FH); stell(repo, FH.pos(8, 0, -2 + 0.0), -0.4, { lauf: 1, phase: t * 6, ges: "froh" }); geh(koechin, FH.pos(-14, 0, -6.5), FH.pos(12, 0, -6.5), t, Z[22] - 4, Z[27] + 4, { ges: "froh", haelt: "aktenkoffer" }); };
const kreuzen = (f, p, ry, t, ph = 0) => stell(f, p, ry, { ges: "froh", armL: 0.3 + 0.1 * Math.sin(t * 1.3 + ph), armR: 0.3 });

// =================== EINSTELLUNGEN ===================
// ---------- Tag 1: Gelöscht ----------
// 0 Ich drücke auf dem Handy – Opa döst im Hintergrund auf dem Sofa und ahnt nichts
sh(E[0] + 0.1, (t, q) => { stube(t); sitzSofa(opa, SITZ_OPA, { ges: "schlaf", kopfNeig: 0.25 }); const td = M_(0, 0.6); stell(ich, SP(2.2, 0, 1.6), -0.35, { ges: t < td ? "froh" : "geschockt", armR: 1.5, haelt: undefined, zielL: t > td ? "wange" : undefined, handL: "offen", armL: t > td ? 1.8 : 0.3 });
  handyIn(ich, true, 0, -0.5); handyBild("geloescht|klein"); kamera.fahrt(anteil(t, 0, E[0]), SP(4.6, 3.6, 5.6), SP(4.0, 3.4, 4.8), SP(1.2, 2.4, -0.4), SP(1.3, 2.5, -0.2), 46); });
// 1 Handy groß: „Video gelöscht“ + Kleingedrucktes (Saat)
sh(E[1] + 0.1, (t, q) => { stube(t); sitzSofa(opa, SITZ_OPA, { ges: "schlaf", kopfNeig: 0.25 }); handyVor(t, 1, "geloescht|klein", SP(2.4, 3.2, 3.6), SP(-0.6, 2.4, -3.8), 0.4); });
// 2 Der Fernseher zeigt Oma, die singt – Opa schaut mit leuchtenden Augen (so jedes Jahr)
sh(E[2] + 0.1, (t, q) => { neu(t, 2); stube(t, true); STUBE.tvAn(true, t); sitzSofa(opa, SITZ_OPA, { ges: "liebevoll", kopfDreh: 0.5, armL: 0.6, zielR: "brust" }); kamera.fahrt(anteil(t, Z[2], E[2]), SP(-6.2, 3.8, 5.0), SP(-5.6, 3.6, 4.6), SP(1.6, 2.4, -2.2), SP(1.8, 2.4, -2.0), 52); });
// 3 Kalender an der Wand: Opas Geburtstag in 7 Tagen, rot eingekreist – ich panisch davor
const KALENDER = weg(leinw(1.6, 2.0, 400, (x, w, h) => { x.fillStyle = "#fffaf0"; x.fillRect(0, 0, w, h); x.fillStyle = "#c8283a"; x.fillRect(0, 0, w, h * 0.2); x.fillStyle = "#fff"; x.font = "900 56px Inter"; x.textAlign = "center"; x.fillText(B.T({ de: "DEZEMBER", en: "DECEMBER" }), w / 2, h * 0.14);
  x.fillStyle = "#333"; x.font = "700 34px Inter"; for (let i = 0; i < 28; i++) x.fillText(String(i + 1), 50 + (i % 7) * 50, h * 0.3 + Math.floor(i / 7) * 70); x.strokeStyle = "#e83a3a"; x.lineWidth = 6; x.beginPath(); x.arc(50 + 5 * 50, h * 0.3 + 3 * 70 - 12, 26, 0, 6.29); x.stroke(); x.fillStyle = "#e83a3a"; x.font = "900 26px Inter"; x.fillText("🎂", 50 + 5 * 50, h * 0.3 + 3 * 70 + 30); }));
sh(E[3] + 0.1, (t, q) => { neu(t, 3); stube(t); S.karte(B.T({ de: "NOCH 7 TAGE", en: "7 DAYS LEFT" }), null, "gelb"); legen(KALENDER, SP(-7.8, 3.4, -1), Math.PI / 2); stell(ich, SP(-5.4, 0, 0.6), 0.5, { ges: "panik", zielL: "wange", zielR: "wange", handL: "offen", handR: "offen" });
  kamera.fahrt(anteil(t, Z[3], E[3]), SP(-1.6, 3.6, 3.8), SP(-2.2, 3.5, 3.2), SP(-7.2, 3.0, -0.6), SP(-7.4, 3.1, -0.8), 44); });
// 4 Ich muss zurück – Vorschau: ich als Astronaut vor der Erde, die goldene Uhr läuft langsam
sh(E[4] + 0.1, (t, q) => { neu(t, 4); all(); WR.raketen(0); WR.dreh(1.2 + t * 0.01); stell(ichAstro, ALL_P, 0.35, { ges: "staunen", armL: 1.8, handL: "offen", armR: 0.4 }); legen(GUHR, ALL_P.clone().add(V(4.2, 3.2, -1)), -0.3); guhr(t, 0.3); allK(anteil(t, Z[4], E[4]), ALL_P); });
// 5 Like + Abo: vor dem Haus, Daumen hoch; im Hintergrund schaut Finster über den Zaun
sh(E[5] + 0.1, (t, q) => { neu(t, 5); aussen(t); legen(ZAUN, VOR(5, 0, -9)); stell(ich, VOR(6, 0.1, -1), Math.PI / 2 + 0.3, { ges: "lachen", spricht: true, armR: 2.4, handR: "daumen", armL: 0.4 }); stell(finster, Z_FIN, 0.6, { ges: "skeptisch", armL: 1.2, armR: 1.2 });
  geh(ruby, VOR(16, 0.1, -16), VOR(16, 0.1, 10), t, Z[5] - 1, E[5] + 2, { ges: "froh" }); kamera.fahrt(anteil(t, Z[5], E[5]), VOR(14, 3.9, 2.4), VOR(13.4, 3.8, 1.8), VOR(6, 3.0, -1.6), VOR(6, 3.0, -1.8), 44); });
// 6 Ich frage NOVA (im Garten, Handy vor dem Gesicht)
sh(E[6] + 0.1, (t, q) => { neu(t, 6); aussen(t); legen(ZAUN, VOR(5, 0, -9)); stell(ich, Z_ICH, Math.PI / 2 + 0.6, { ges: "nachdenklich", spricht: true, armR: 1.6 }); handyIn(ich, true, 0, -0.3); handyBild("nova||neutral"); stell(bruder, VOR(9, 0.1, 2), -1.2, { ges: "lachen", renn: 1, phase: t * 9 });
  nah(anteil(t, Z[6], E[6]), ich, 6.5, 1.4, 0, 40); });
// 7 NOVA: Wahrscheinlichkeit 0 %
sh(E[7] + 0.1, (t, q) => { aussen(t); handyVor(t, 7, "nova|0 %|neutral", VOR(10, 3.4, -4), VOR(3, 2.8, -8), 0.3); });
// 8 Über den Zaun schaut Doktor Finster – Kamera an
sh(E[8] + 0.1, (t, q) => { neu(t, 8); aussen(t); legen(ZAUN, VOR(5, 0, -9)); const tf = M_(8, 0.15), a = ease(anteil(t, tf, tf + 0.8)); stell(finsterK, VOR(4.8, 0.1 - 1.4 * (1 - a), -10.8), 0.35, { ges: "frech", armR: 2.1, armL: 0.6 }); stell(ich, Z_ICH, Math.PI - 0.2, { ges: "genervt" }); zaunK(anteil(t, Z[8], E[8])); });
// 9 „Hundert Euro, dass du dieses Video nie wiedersiehst.“
sh(E[9] + 0.1, (t, q) => { aussen(t); legen(ZAUN, VOR(5, 0, -9)); stell(finsterK, Z_FIN, 0.35, { ges: "schadenfroh", spricht: true, armR: 2.1, armL: 1.6, handL: "zeigen" }); stell(ich, Z_ICH, Math.PI - 0.2, { ges: "skeptisch" }); nah(anteil(t, Z[9], E[9]), finsterK, 5.0, -1.0, 0.2, 38); });
// 10 Handschlag über den Zaun
sh(E[10] + 0.1, (t, q) => { aussen(t); legen(ZAUN, VOR(5, 0, -9)); const hs = V(4.6, 2.0, -9).add(VOR(0, 0, 0)).sub(VOR(0, 0, 0)); const p = VOR(4.6, 1.9, -9);
  stell(finster, Z_FIN, 0.2, { ges: "grinsen", armR: 1.5, zielR: p, handR: "offen" }); stell(ich, VOR(4.4, 0.1, -7.6), Math.PI - 0.1, { ges: "cool", armR: 1.5, zielR: p, handR: "offen" }); kamera.fahrt(anteil(t, Z[10], E[10]), VOR(11, 3.0, -8.2), VOR(10.4, 3.0, -8.6), VOR(4.6, 2.2, -9), VOR(4.6, 2.2, -9), 40); });
// 11 Ruby kommt mit dem Schraubenschlüssel angerannt
sh(E[11] + 0.1, (t, q) => { neu(t, 11); aussen(t); geh(ruby, VOR(16, 0.1, 6), VOR(6.5, 0.1, 0.5), t, Z[11], M_(11, 0.6), { ges: "frech", armR: 1.2 }, true); stell(ich, VOR(5.0, 0.1, -1.5), Math.PI / 2, { ges: "froh", armL: 2.2, handL: "offen" }); vorTotale(anteil(t, Z[11], E[11]), 46); });
// 12 Bauen in Opas Garage: Ruby schraubt, ich klebe, Kartons, Satellitenschüssel
sh(E[12] + 0.1, (t, q) => { neu(t, 12); garage(t); ZM_T(t); stell(ruby, GP(-1.2, 0, 0.6), -0.3, { ges: "anstrengung", armR: 1.6, zielR: GP(-0.6, 1.8, -1.2), haelt: "schraubenschluessel" }); stell(ich, GP(3.7, 0, 0.4), -0.6, { ges: "froh", armL: 1.8, zielL: GP(3.4, 2.6, -1.6), armR: 1.4 });
  stell(bruder, GP(-6, 0, 2.5), 0.8, { ges: "lachen", armR: 2.3, armL: 2.3, huepf: 0.3 * Math.abs(Math.sin(t * 5)) }); kamera.fahrt(anteil(t, Z[12], E[12]), GP(-5.5, 4.0, 10), GP(4.5, 4.4, 10.5), GP(0, 2.6, -2), GP(1.5, 2.6, -2), 50); });
// 13 Zehn Uhr abends: ich klettere zur Luke, Ruby drückt den roten Knopf
sh(E[13] + 0.1, (t, q) => { neu(t, 13); garage(t); GA.userData.licht.intensity = 3; ZM_T(t); const tk = M_(13, 0.7); stell(ich, GP(1.2, 0, -0.9), Math.PI, { ges: "cool", armL: 1.9, armR: 1.9 }); stell(ruby, GP(3.4, 0, -0.6), -2.6, { ges: "frech", armR: t > tk - 0.3 ? 1.6 : 0.6, zielR: t > tk - 0.3 ? GP(2.2, 1.0, -1.25) : undefined, handR: "zeigen" });
  ZM.userData.knopf[0].position.z = t > tk ? 1.28 : 1.34; kamera.fahrt(anteil(t, Z[13], E[13]), GP(5.5, 3.6, 7.5), GP(5.0, 3.4, 6.8), GP(1.6, 2.2, -1.2), GP(1.6, 2.2, -1.2), 44); });
// 14 Es summt, die Lampen werden heller, ich kneife die Augen zu
sh(E[14] + 0.1, (t, q) => { garage(t); GA.userData.licht.intensity = 3; const a = anteil(t, Z[14], E[14] + 0.4); ZM.userData.wirbel(t * (1 + 3 * a), 0.6 + 0.4 * a); ZM.userData.birnen(a); ZM.userData.zeiger(a); stell(ich, GP(1.2, 0, -0.9), Math.PI - 0.15, { ges: "kneifen", armL: 1.5, armR: 1.5 });
  stell(ruby, GP(3.4, 0, -0.6), -2.6, { ges: "begeistert", armL: 1.5, armR: 1.5, handL: "faust", handR: "faust" }); zmNah(a); });
// 15 Es knallt: weißer Blitz, die Kartons springen kurz hoch
sh(E[15] + 0.1, (t, q) => { garage(t); const tk = Z[15] + 0.15, b = Math.exp(-Math.max(0, t - tk) * 6) * (t > tk ? 1 : 0); Wt.grade.uniforms.uFlash && (Wt.grade.uniforms.uFlash.value = 0.8 * b); ZM.position.y = 0.25 * Math.max(0, Math.sin(Math.min(Math.PI, (t - tk) * 8))) * (t > tk ? 1 : 0); ZM.userData.birnen(1 - b * 0.5); rauchen(t, kl((t - tk) * 2));
  stell(ruby, GP(3.6, 0, 0.6), -2.4, { ges: "geschockt", armL: 2.6, armR: 2.6, handL: "offen", handR: "offen", kipp: 0.15 }); garTotale(0, 50); });
// 16 Rauch, die Luke ist abgefallen, Strom weg (Garage dunkel)
sh(E[16] + 0.1, (t, q) => { garage(t, { dunkel: t > M_(16, 0.5) }); rauchen(t, 1); ZM.userData.luke.visible = false; legen(LUKE_AB, GP(-0.4, 0.15, 0.4), 0.4, Math.PI / 2); ZM.userData.wirbel(0, 0); ZM.userData.birnen(0); stell(ruby, GP(3.8, 0, 1.2), -2.2, { ges: "peinlich", zielR: "kinn", armR: 1.4 }); garTotale(anteil(t, Z[16], E[16]), 50); });
// 17 Im Dunkeln: Opa in der Garagentür mit Taschenlampe
sh(E[17] + 0.1, (t, q) => { garage(t, { dunkel: true }); rauchen(t, 0.8); ZM.userData.luke.visible = false; legen(LUKE_AB, GP(-0.4, 0.15, 0.4), 0.4, Math.PI / 2); stell(opa, G_TUER, Math.PI, { ges: "ernst", armR: 1.7 }); legen(LAMPE, Fg.handPos(opa, true).add(V(0, 0.1, -0.3)), Math.PI, -0.25); LAMPE.userData.l.intensity = 60;
  kamera.fahrt(anteil(t, Z[17], E[17]), GP(-2.5, 3.2, -1), GP(-2.0, 3.1, -0.4), GP(0.5, 3.0, 6.2), GP(0.5, 3.0, 6.2), 46); });
// 18 opa: Was ist das denn?
sh(E[18] + 0.1, (t, q) => { garage(t, { dunkel: true }); rauchen(t, 0.6); stell(opa, G_TUER, Math.PI, { ges: "staunen", spricht: true, armR: 1.7, armL: 0.6 }); legen(LAMPE, Fg.handPos(opa, true).add(V(0, 0.1, -0.3)), Math.PI, -0.25); LAMPE.userData.l.intensity = 60; nah(anteil(t, Z[18], E[18]), opa, 6.0, 0.8, 0, 38); });
// 19 Ich sitze im rauchenden Karton und heule – Finster filmt an der Tür (Thumbnail-Motiv 1)
sh(E[19] + 0.1, (t, q) => { garage(t); GA.userData.licht.intensity = 4; rauchen(t, 0.9); ZM.userData.luke.visible = false; legen(LUKE_AB, GP(-0.4, 0.15, 0.4), 0.4, Math.PI / 2); stell(ich, GP(-0.2, 0, 0.6), 0.15, { ges: "weinen", zielL: "stirn", armL: 2.0, handL: "offen", armR: 0.4 });
  stell(finsterK, GP(-5.5, 0, 5.2), 2.6, { ges: "schadenfroh", armR: 2.2 }); stell(opa, GP(4.6, 0, 3.4), -0.8, { ges: "staunen" }); kamera.fahrt(anteil(t, Z[19], E[19]), GP(1.2, 3.4, 9.0), GP(0.8, 3.2, 8.0), GP(0.2, 2.6, -0.8), GP(0.0, 2.5, -0.8), 46); });
// 20 Opa war Physiklehrer – ich frage, ob Zeitreisen gehen (Opa wischt Ruß von meiner Nase)
sh(E[20] + 0.1, (t, q) => { neu(t, 20); garage(t); ZM.userData.luke.visible = false; legen(LUKE_AB, GP(-0.4, 0.15, 0.4), 0.4, Math.PI / 2); rauchen(t, 0.3); stell(opa, GP(1.6, 0, 3.4), -1.4, { ges: "nachdenklich", zielR: "kinn", armR: 1.4 }); stell(ich, GP(-1.2, 0, 3.4), 1.3, { ges: "traurig", spricht: true, armL: 0.5 });
  kamera.fahrt(anteil(t, Z[20], E[20]), GP(0.2, 3.3, 9.6), GP(0.2, 3.1, 8.6), GP(0.2, 2.6, 3.0), GP(0.2, 2.6, 3.0), 42); });
// 21 opa: „Gibt es … die echte Zeitmaschine fliegt jeden Tag über unser Haus.“ → Flugzeug über unserem Haus
sh(E[21] + 0.1, (t, q) => { const tc = wz("Und", 21) - 0.1; if (t < tc) { garage(t); stell(opa, GP(1.6, 0, 3.4), -1.4, { ges: "grinsen", spricht: true, armR: 2.6, handR: "zeigen" }); stell(ich, GP(-1.2, 0, 3.4), 1.3, { ges: "staunen" }); nah(anteil(t, Z[21], tc), opa, 6.4, 1.0, 0, 40); return; }
  cut(t, tc); aussen(t); fliegt(t, VOR(6, 20, -46), VOR(6, 20, 40), tc - 0.2, E[21] + 0.8, 2.2); kamera.fahrt(anteil(t, tc, E[21]), VOR(22, 3.0, 8), VOR(22, 3.2, 8), VOR(2, 12, -2), VOR(2, 15, -2), 56); });

// ---------- Tag 2: Die Zukunft ist leicht ----------
// 22 Flughafen: wir am Fenster, Finster filmt hinter uns, draußen startet ein Flugzeug
sh(E[22] + 0.1, (t, q) => { neu(t, 22); fhBack(t); tag_(t, 2); stell(opa, FH.pos(-1.8, 0, 1.6), Math.PI, { ges: "froh", armR: 2.5, handR: "zeigen" }); stell(ich, FH.pos(0.2, 0, 1.8), Math.PI, { ges: "staunen" }); stell(ruby, FH.pos(2.0, 0, 1.6), Math.PI, { ges: "begeistert" }); stell(finsterK, FH.pos(4.5, 0, 5.5), 2.8, { ges: "frech", armR: 2.2 });
  kamera.fahrt(anteil(t, Z[22], E[22]), FH.pos(3, 3.8, 12), FH.pos(1, 4.6, 11), FH.pos(0, 4.2, -8), FH.pos(0, 6, -8), 52); });
// 23 opa erklärt (nah), Flugzeug draußen
sh(E[23] + 0.1, (t, q) => { fhBack(t); stell(opa, FH.pos(-1.8, 0, 1.6), 0.4, { ges: "froh", spricht: true, armL: 1.6, handL: "offen" }); stell(ich, FH.pos(0.6, 0, 2.4), -0.8, { ges: "nachdenklich" }); nah(anteil(t, Z[23], E[23]), opa, 6.2, -1.2, 0, 40); });
// 24 1971: Pilot trägt eine Atomuhr zum Flugzeug – sie bekommt einen eigenen Sitzplatz mit Gurt
sh(E[24] + 0.1, (t, q) => { neu(t, 24); fhBack(t); const tg = wz("Mit", 24) - 0.1; GUHR.scale.setScalar(0.42); guhr(t, 1);
  if (t < tg) { geh(pilot, FH.pos(-8, 0, 2), FH.pos(2, 0, 2), t, Z[24], tg, { ges: "stolz", armL: 1.6, armR: 1.6 }); pilot.updateMatrixWorld(true); legen(GUHR, Fg.handPos(pilot, true).lerp(Fg.handPos(pilot, false), 0.5).add(V(0, 0.4, 0.3)), pilot.rotation.y); fhTotale(anteil(t, Z[24], tg), 48); return; }
  cut(t, tg); legen(GUHR, FH.pos(3.0, 2.3, -1.5), 0); stell(pilot, FH.pos(6.6, 0, -2.8), -0.9, { ges: "grinsen", armR: 1.5, handR: "daumen" }); kamera.fahrt(anteil(t, tg, E[24]), FH.pos(4.0, 3.0, 4.6), FH.pos(3.6, 2.9, 4.0), FH.pos(3.0, 2.3, -1.5), FH.pos(3.0, 2.3, -1.5), 42); });
// 25 Nach der Landung: zwei Uhren nebeneinander – die geflogene geht ein winziges bisschen anders
sh(E[25] + 0.1, (t, q) => { neu(t, 25); fhBack(t); GUHR.scale.setScalar(0.42); GUHR2.scale.setScalar(0.42); legen(GUHR, FH.pos(-0.7, 3.0, 0), 0); legen(GUHR2, FH.pos(0.7, 3.0, 0), 0); guhr(t, 1); GUHR2.userData.sek.rotation.z = -t * 1.2 - 0.06; GUHR2.userData.min.rotation.z = -t * 0.1; GUHR2.userData.std.rotation.z = -1.2 - t * 0.01;
  stell(prof, FH.pos(-2.8, 0, 0.6), 0.6, { ges: "staunen", haelt: "lupe", armR: 1.8 }); kz(FH.pos(0.7, 4.3, 0), "+0,000000059 s", "#ffd23a", 0.9); kamera.fahrt(anteil(t, Z[25], E[25]), FH.pos(0, 3.2, 5.6), FH.pos(0, 3.1, 4.8), FH.pos(0, 3.0, 0), FH.pos(0, 3.0, 0), 44); });
// 26 In die Zukunft geht's – ich will aber zurück (ich traurig am Fenster, Flugzeug draußen)
sh(E[26] + 0.1, (t, q) => { neu(t, 26); fhBack(t); stell(ich, FH.pos(0.2, 0, -4), Math.PI - 0.3, { ges: "traurig", zielR: "kinn", armR: 1.3 }); kamera.fahrt(anteil(t, Z[26], E[26]), FH.pos(2.4, 3.2, 1.5), FH.pos(1.8, 3.1, 0.8), FH.pos(0, 2.8, -6), FH.pos(-0.4, 2.8, -6), 46); });
// 27 opa: Dein Papa benutzt jeden Tag eine Zeitmaschine. Im Auto.
sh(E[27] + 0.1, (t, q) => { fhBack(t); stell(opa, FH.pos(-1.4, 0, -2.4), 0.6, { ges: "frech", spricht: true, armR: 1.8, handR: "zeigen" }); stell(ich, FH.pos(0.6, 0, -3.2), -0.9, { ges: "verwirrt" }); nah(anteil(t, Z[27], E[27]), opa, 6.0, -1.0, 0, 40); });
// 28 Satelliten kreisen um die Erde, ihre Uhren gehen anders
sh(E[28] + 0.1, (t, q) => { neu(t, 28); all(); WR.raketen(0); WR.dreh(2.0 + t * 0.03); const a = 1.1 + t * 0.05; legen(SAT, WR.pos(Math.cos(a) * 82, 14, Math.sin(a) * 82), a, 0.3); SAT.scale.setScalar(5); GUHR.scale.setScalar(1.6); SAT.updateMatrixWorld(true); legen(GUHR, SAT.position.clone().add(V(0, 8, 0)), 0); guhr(t, 1.1);
  const sp = SAT.position; kamera.fahrt(anteil(t, Z[28], E[28]), sp.clone().add(V(16, 10, 40)), sp.clone().add(V(10, 8, 36)), sp.clone().add(V(-6, 2, -8)), sp.clone().add(V(-6, 2, -8)), 50); });
// 29 Ohne Korrektur: Navi-Karte, unser Punkt rutscht kilometerweit weg
sh(E[29] + 0.1, (t, q) => { neu(t, 29); aussen(t); handyBild("navi"); handyVor(t, 29, "navi", VOR(18, 3.2, 4), VOR(10, 2.8, -2), 0.3); });
// 30 Ruby schraubt an Papas Navi (Auto vor dem Haus), Papa wartet mit dem Schlüssel
sh(E[30] + 0.1, (t, q) => { neu(t, 30); aussen(t); legen(AUTO, VOR(11, 0.05, 2), 0); AUTO.scale.setScalar(1); stell(ruby, VOR(9.0, 0.1, 2.4), Math.PI / 2, { ges: "frech", haelt: "schraubenschluessel", armR: 1.5, neig: 0.3 }); stell(papa, VOR(9.5, 0.1, -2), 0.8, { ges: "cool", armR: 1.2, zielL: "huefte" });
  stell(ich, VOR(7.4, 0.1, 0.4), 1.3, { ges: "geheimnis", zielR: "mund", handR: "zeigen", armR: 1.5 }); kamera.fahrt(anteil(t, Z[30], E[30]), VOR(4, 4.0, 9), VOR(4.5, 3.8, 8), VOR(10, 2.0, 0.5), VOR(10, 2.0, 0.5), 46); });
// 31 Papa fährt los, das Navi sagt: rechts abbiegen
sh(E[31] + 0.1, (t, q) => { aussen(t); const a = anteil(t, Z[31], E[31] + 1), p = VOR(16, 0.05, -12 + 40 * eio(a)); legen(AUTO, p, 0); stell(papa, p.clone().add(V(0, 0.9, -0.2)), 0, { sitz: 1, ges: "cool", armL: 1.3, armR: 1.3 });
  kz(p.clone().add(V(0, 4.6, 0)), "➡", "#4ef07a", 1.4); kamera.fahrt(a, VOR(24, 3.0, -6), VOR(24, 3.4, 10), p, p, 48); });
// 32 Rechts war der See – das Auto rollt in den Bergsee
sh(E[32] + 0.1, (t, q) => { neu(t, 32); see(); const a = ease(anteil(t, Z[32], E[32] + 0.6)), p = WI.pos(-18, -1.1 * a, -12 - 22 * a); legen(AUTO, p, Math.PI); AUTO.rotation.x = -0.15 * Math.sin(Math.PI * a);
  kamera.fahrt(0, WI.pos(-9, 4.2, 4), WI.pos(-9, 4.2, 4), WI.pos(-18, 0.6, -24), WI.pos(-18, 0.6, -24), 46); });
// 33 Papa sitzt auf dem Autodach mitten im See, eine Ente auf dem Kopf; am Ufer angelt jemand weiter
const DACH = () => { const bb = new THREE.Box3().setFromObject(AUTO); return bb.max.y; };
sh(E[33] + 0.1, (t, q) => { neu(t, 33); see(); const p = WI.pos(-18, -1.1, -34); legen(AUTO, p, Math.PI); const dy = DACH(); stell(papa, V(p.x, dy, p.z), 0.25, { sitz: 2, ges: "genervt", armL: 0.4, armR: 0.4 }); papa.updateMatrixWorld(true); legen(ENTE, Fg.kopfPos(papa).add(V(0, 0.75, 0)), 0.8);
  stell(prof, WI.pos(-6, 0.2, -12), -0.7, { ges: "froh", sitz: 1, haelt: "zauberstab", armR: 2.0 }); kamera.fahrt(anteil(t, Z[33], E[33]), WI.pos(-10, 3.8, -16), WI.pos(-12, 3.6, -18), V(p.x, dy + 1.6, p.z), V(p.x, dy + 1.7, p.z), 40); });
// 34 papa: Kein Problem! (Daumen hoch, Ente quakt)
sh(E[34] + 0.1, (t, q) => { see(); const p = WI.pos(-18, -1.1, -34); legen(AUTO, p, Math.PI); const dy = DACH(); stell(papa, V(p.x, dy, p.z), 0.25, { sitz: 2, ges: "lachen", spricht: true, armR: 2.2, handR: "daumen" }); papa.updateMatrixWorld(true); legen(ENTE, Fg.kopfPos(papa).add(V(0, 0.75, 0)), 0.8 + 0.3 * Math.sin(t * 3)); nah(anteil(t, Z[34], E[34]), papa, 5.5, 0.6, 0.2, 40); });
// 35 Am Abend: ich stelle mir vor, ich wäre Astronaut – Raumstation, goldene Uhr läuft langsamer (Thumbnail-Motiv 2)
const ISS = weg((() => { const g = new THREE.Group(); const m = zyl(1.2, 1.2, 10, phys("#e8ecf4", 0.35, 0.5), 20); m.rotation.z = Math.PI / 2; g.add(m); for (const s of [-1, 1]) for (const z of [-3, 3]) { const p = box(6, 0.08, 2.6, std({ color: "#2a3a8a", metalness: 0.5, roughness: 0.3 })); p.position.set(s * 8, 0, z); g.add(p); } const st_ = box(22, 0.3, 0.3, phys("#c8ccd4")); g.add(st_); return g; })());
sh(E[35] + 0.1, (t, q) => { neu(t, 35); all(); WR.raketen(0); WR.dreh(0.6 + t * 0.01); stell(ichAstro, ALL_P, 0.35, { ges: "begeistert", armL: 2.2, armR: 1.4, handL: "offen", handR: "offen", kipp: 0.08 * Math.sin(t * 0.7) }); legen(GUHR, ALL_P.clone().add(V(4.2, 3.4, -1)), -0.3); GUHR.scale.setScalar(1); guhr(t, 0.25);
  legen(ISS, ALL_P.clone().add(V(-9, 6, -14)), 0.4, 0.2); kamera.fahrt(anteil(t, Z[35], E[35]), ALL_P.clone().add(V(2, 3.6, 13)), ALL_P.clone().add(V(0, 3.0, 11)), ALL_P.clone().add(V(1.5, 2.6, -8)), ALL_P.clone().add(V(1.4, 2.8, -8)), 52); });
// 36 NOVA: Gewonnene Zeit: fast nichts. Verlorene Zeit: ein ganzer Tag.
sh(E[36] + 0.1, (t, q) => { neu(t, 36); stube(t, true); handyVor(t, 36, B.T({ de: "nova|FAST NICHTS|zu", en: "nova|ALMOST NOTHING|zu" }), SP(2, 3.2, 3.6), SP(-1, 2.4, -3.8), 0.3); });
// 37 Noch fünf Tage – Opa: Wer zurück will, braucht ein schwarzes Loch (Stube, Abend)
sh(E[37] + 0.1, (t, q) => { stube(t, true); sitzSofa(opa, SITZ_OPA, { ges: "geheimnis", spricht: t > wz("Und", 37), armR: 1.3, handR: "zeigen" }); sitzSofa(ich, SITZ_ICH, { ges: "nachdenklich", zielR: "kinn", armR: 1.3 }); stTotale(anteil(t, Z[37], E[37]), 44); });

// ---------- Tag 3: Schwerkraft ----------
// 38 Opa zeigt auf die Kellertür
const KTUER = weg((() => { const g = new THREE.Group(); const b = box(2.4, 4.8, 0.15, std({ color: "#6a4a2a" })); b.position.y = 2.4; g.add(b); const k = kug(0.1, std({ color: "#e8c040", metalness: 0.7 })); k.position.set(0.9, 2.4, 0.1); g.add(k); return g; })());
sh(E[38] + 0.1, (t, q) => { neu(t, 38); stube(t); tag_(t, 3); legen(KTUER, SP(-7.75, 0, 2.6), Math.PI / 2); stell(opa, SP(-4.6, 0, 0.6), -0.9, { ges: "geheimnis", armR: 2.0, handR: "zeigen" }); stell(ich, SP(-2.6, 0, 3.0), -0.4, { ges: "skeptisch", spricht: true });
  kamera.fahrt(anteil(t, Z[38], E[38]), SP(1.2, 3.4, 5.4), SP(0.6, 3.3, 5.0), SP(-6.0, 2.6, 1.6), SP(-6.2, 2.6, 1.8), 50); });
// 39 opa: Schwerkraft bremst die Zeit (im Keller, Opa mit Hand oben/unten)
sh(E[39] + 0.1, (t, q) => { neu(t, 39); keller(t); KELLER.kippen(0); stell(opa, KP(-1.5, 0, 1.0), 0.4, { ges: "froh", spricht: true, armR: 2.6, armL: 0.9, handR: "offen", handL: "offen" }); stell(ich, KP(1.8, 0, 1.6), -0.6, { ges: "nachdenklich" }); nah(anteil(t, Z[39], E[39]), opa, 6.0, -0.8, 0, 42); });
// 40 2010: zwei Atomuhren, eine 33 cm höher – die obere geht schneller
sh(E[40] + 0.1, (t, q) => { neu(t, 40); keller(t); KELLER.kippen(0); GUHR.scale.setScalar(0.4); GUHR2.scale.setScalar(0.4); legen(GUHR, KP(-0.8, 2.0, -1), 0); legen(GUHR2, KP(0.8, 2.8, -1), 0); guhr(t, 1); GUHR2.userData.sek.rotation.z = -t * 1.25;
  const pf = box(0.06, 0.8, 0.06, std({ color: "#ffd23a" })); kz(KP(1.7, 2.4, -1), "33 cm", "#ffd23a", 0.8); if (t > wz("Und", 40)) kz(KP(0.8, 3.9, -1), "⏩", "#4ef07a", 0.9); stell(ruby, KP(-2.6, 0, 0.2), 0.6, { ges: "staunen", haelt: "lupe", armR: 1.8 });
  kamera.fahrt(anteil(t, Z[40], E[40]), KP(0, 2.8, 4.0), KP(0, 2.7, 3.4), KP(0, 2.4, -1), KP(0, 2.4, -1), 46); });
// 41 Wir schleppen alles Schwere runter – sogar meinen Bruder (Bruder sitzt genervt auf den Säcken)
sh(E[41] + 0.1, (t, q) => { neu(t, 41); keller(t); KELLER.kippen(0); geh(ich, KP(5.5, 0, 2.0), KP(1.5, 0, 0.5), t, Z[41], M_(41, 0.6), { ges: "anstrengung", armL: 1.3, armR: 1.3 }); geh(ruby, KP(6.5, 0, 0.6), KP(3.0, 0, -0.8), t, Z[41], M_(41, 0.6), { ges: "anstrengung", armL: 1.3, armR: 1.3 });
  stell(bruder, KP(3.6, 0.95, -3.8), 0.3, { sitz: 2, ges: "genervt", armL: 1.0, armR: 1.0, zielL: "brust", zielR: "brust" }); kelTotale(anteil(t, Z[41], E[41])); });
// 42 Ich stelle mich in die Mitte, Ruby startet die Stoppuhr
sh(E[42] + 0.1, (t, q) => { keller(t); KELLER.kippen(0); stell(ich, KP(0, 0, -0.5), 0.05, { ges: "stolz", zielL: "huefte", zielR: "huefte" }); stell(ruby, KP(3.0, 0, 1.2), -0.9, { ges: "frech", haelt: "stoppuhr", armR: 2.0 }); stell(bruder, KP(3.6, 0.95, -3.8), 0.3, { sitz: 2, ges: "skeptisch" }); kelTotale(anteil(t, Z[42], E[42]), 54); });
// 43 Das Regal knackt (alle schauen hoch)
sh(E[43] + 0.1, (t, q) => { keller(t); KELLER.kippen(0.06 * Math.sin(Math.min(1, (t - Z[43]) * 2) * Math.PI)); stell(ich, KP(0, 0, -0.5), -0.6, { ges: "geschockt", kopfNeig: -0.25 }); stell(ruby, KP(3.0, 0, 1.2), -0.9, { ges: "angst", haelt: "stoppuhr", armR: 2.0 });
  kamera.fahrt(anteil(t, Z[43], E[43]), KP(2.0, 1.8, 3.6), KP(2.0, 1.7, 3.2), KP(-3.6, 3.0, -4.5), KP(-3.6, 3.2, -4.5), 46); });
// 44 Alles kippt und rutscht auf mich
sh(E[44] + 0.1, (t, q) => { keller(t); const a = anteil(t, Z[44] + 0.2, M_(44, 0.7)); KELLER.kippen(a); stell(ich, KP(0, 0, -0.5 + 0.8 * a), -0.3, { ges: a > 0.6 ? "ko" : "panik", armL: 2.6, armR: 2.6, handL: "offen", handR: "offen", kipp: -0.4 * a }); stell(ruby, KP(3.6, 0, 2.2), -0.9, { ges: "geschockt", zielL: "wange", zielR: "wange" });
  kelTotale(0, 58); });
// 45 mama: Raus aus meinem Keller!
sh(E[45] + 0.1, (t, q) => { neu(t, 45); keller(t); KELLER.kippen(1); stell(mama, KP(-5.5, 0, 3.6), 2.2, { ges: "wuetend", spricht: true, zielL: "huefte", armR: 2.0, handR: "zeigen" }); nah(anteil(t, Z[45], E[45]), mama, 5.2, 0.8, 0, 40); });
// 46 opa: Lass ihn. Das ist Wissenschaft.
sh(E[46] + 0.1, (t, q) => { keller(t); KELLER.kippen(1); stell(mama, KP(-5.5, 0, 3.6), 2.2, { ges: "genervt" }); stell(opa, KP(-3.6, 0, 4.2), 2.6, { ges: "stolz", spricht: true, zielL: "brust", armL: 1.0 }); nah(anteil(t, Z[46], E[46]), opa, 5.4, -0.8, 0, 40); });
// 47 NOVA: ein paar Milliardstel Sekunden
sh(E[47] + 0.1, (t, q) => { keller(t); KELLER.kippen(1); handyVor(t, 47, B.T({ de: "nova|0,000000001 s|zu", en: "nova|0.000000001 s|zu" }), KP(1, 2.6, 4.5), KP(-1, 1.6, -3), 0.3); });
// 48 Schwarzes Loch: eine Stunde daneben = Jahre draußen (Uhr am Rand fast stehend)
sh(E[48] + 0.1, (t, q) => { neu(t, 48); all(); WR.raketen(0); WR.dreh(t * 0.01); const p = WR.pos(-160, 60, -40); legen(LOCH, p, 0); LOCH.userData.ring.rotation.z = t * 0.1; GUHR.scale.setScalar(0.7); legen(GUHR, p.clone().add(V(11, 3, 14)), -0.4); guhr(t, 0.03);
  kamera.fahrt(anteil(t, Z[48], E[48]), p.clone().add(V(14, 8, 40)), p.clone().add(V(10, 6, 34)), p.clone().add(V(3, 0, 0)), p.clone().add(V(3, 0, 0)), 50); });
// 49 Spaghettifizierung: ich werde lang gezogen wie eine Nudel – dann Ruby mit Spaghetti im Keller
sh(E[49] + 0.1, (t, q) => { const tc = wz("Das", 49) - 0.1; if (t < tc) { all(); WR.raketen(0); const p = WR.pos(-160, 60, -40); legen(LOCH, p, 0); const a = anteil(t, Z[49], tc); stell(ichAstro, p.clone().add(V(9, -1, 12)), -0.6, { ges: "schwindelig", armL: 2.6, armR: 2.6 }); const s0 = ichAstro.userData.s0; ichAstro.scale.set(s0 * (1 - 0.5 * a), s0 * (1 + 1.4 * a), s0);
    kamera.fahrt(a, p.clone().add(V(16, 4, 26)), p.clone().add(V(14, 4, 24)), p.clone().add(V(8, 2, 12)), p.clone().add(V(8, 2, 12)), 44); return; }
  cut(t, tc); keller(t); KELLER.kippen(1); stell(ruby, KP(0.5, 0, 1.0), 0.1, { ges: "lachen", armR: 2.6, armL: 0.6 }); ruby.updateMatrixWorld(true); legen(SPAGHETTI, Fg.handPos(ruby, true).add(V(0, -0.6, 0.1)), 0); kz(KP(0.5, 4.6, 1.0), B.T({ de: "SPAGHETTI-\nFIZIERUNG", en: "SPAGHETTI-\nFICATION" }), "#ffd23a", 0.7); nah(anteil(t, tc, E[49]), ruby, 6, 0.8, 0, 42); });
// 50 Noch vier Tage: ich auf der Kellertreppe mit dem Handy
sh(E[50] + 0.1, (t, q) => { neu(t, 50); keller(t); KELLER.kippen(1); stell(ich, KP(-4.8, 0.9, 4.4), 0.6, { sitz: 2, ges: "traurig", armR: 1.5 }); handyIn(ich, true, 0, -0.4); handyBild("nova||neutral"); stell(bruder, KP(2.0, 0, 0.5), -0.4, { ges: "lachen", armR: 2.4, huepf: 0.4 * Math.abs(Math.sin(t * 5)) });
  kamera.fahrt(anteil(t, Z[50], E[50]), KP(-0.5, 3.0, 4.6), KP(-1.0, 2.9, 4.4), KP(-4.6, 2.0, 3.6), KP(-4.6, 2.0, 3.6), 44); });
// 51 Ein Wurmloch.
sh(E[51] + 0.1, (t, q) => { keller(t); KELLER.kippen(1); handyVor(t, 51, B.T({ de: "nova|WURMLOCH|froh", en: "nova|WORMHOLE|froh" }), KP(-1, 2.6, 4.6), KP(-4, 1.6, -2), 0.35); });

// ---------- Tag 4: Das Wurmloch ----------
const VOR_TREPPE = VOR(2.2, 0.1, 0.4);
const mengeK = (q, fov = 52) => kamera.fahrt(q, VOR(1.2, 8.6, -4.5), VOR(1.6, 8.4, -3.5), VOR(12, 2.0, 2), VOR(12, 2.0, 3), fov);
const reporter = (t) => { stell(repo, VOR(6.2, 0.1, 3.6), -2.2, { ges: "froh", spricht: true, armR: 1.8 }); stell(prof, VOR(7.0, 0.1, -3.4), -0.9, { ges: "nachdenklich", haelt: "klemmbrett", armR: 1.4 }); stell(koechin, VOR(8.6, 0.1, 6.4), -1.8, { ges: "froh", haelt: "kochloeffel", armR: 1.2 + 0.4 * Math.sin(t * 4) }); };
// 52 Hundert Leute vor unserem Haus
sh(E[52] + 0.1, (t, q) => { neu(t, 52); aussen(t); tag_(t, 4); menge(t, 1); reporter(t); stell(ich, VOR_TREPPE, Math.PI / 2, { ges: "geschockt" }); kamera.fahrt(anteil(t, Z[52], E[52]), VOR(1.0, 9.5, -3), VOR(1.2, 10.5, -1.5), VOR(13, 1.6, 1), VOR(13, 1.6, 1), 58); });
// 53 Finsters Video: „Junge baut Zeitmaschine und heult“ – 1 Million Aufrufe
sh(E[53] + 0.1, (t, q) => { aussen(t); menge(t, 2); handyVor(t, 53, B.T({ de: "kanal|JUNGE BAUT ZEITMASCHINE\nUND HEULT|1.000.000", en: "kanal|BOY BUILDS TIME MACHINE\nAND CRIES|1,000,000" }), VOR(3, 3.6, -3), VOR(12, 2.6, 2), 0.3); });
// 54 Reporterin, Professor, jemand verkauft Würstchen
sh(E[54] + 0.1, (t, q) => { neu(t, 54); aussen(t); menge(t, 1); reporter(t); kamera.fahrt(anteil(t, Z[54], E[54]), VOR(1.6, 6.8, -1.5), VOR(1.8, 6.6, 0.5), VOR(8, 2.2, 3), VOR(8, 2.2, 1), 52); });
// 55 Ich auf der Treppe: „Heute baue ich ein Wurmloch.“
sh(E[55] + 0.1, (t, q) => { aussen(t); menge(t, 2); reporter(t); stell(ich, VOR_TREPPE, Math.PI / 2, { ges: "stolz", spricht: true, armR: 2.6, handR: "faust", zielL: "huefte" }); kamera.fahrt(anteil(t, Z[55], E[55]), VOR(9.5, 2.6, -1), VOR(9.0, 2.4, -0.4), VOR(2.2, 3.2, 0.4), VOR(2.2, 3.4, 0.4), 42); });
// 56 Ein Wurmloch: Trichter durch den Raum (Weltall)
sh(E[56] + 0.1, (t, q) => { neu(t, 56); all(); WR.raketen(0); const p = WR.pos(120, 70, -60); legen(WURM, p, 0, 0, Math.PI / 2); WURM.scale.setScalar(5); WURM.userData.m.rotation.y = t * 0.3; kamera.fahrt(anteil(t, Z[56], E[56]), p.clone().add(V(0, 20, 70)), p.clone().add(V(14, 16, 64)), p, p, 50); });
// 57 Opa faltet Papier und sticht mit dem Bleistift durch
sh(E[57] + 0.1, (t, q) => { neu(t, 57); aussen(t); menge(t, 0); stell(opa, VOR(3.0, 0.1, -1.2), Math.PI / 2, { ges: "froh", spricht: true, armL: 1.9, armR: 1.9, zielL: VOR(4.0, 2.1, -1.5), zielR: VOR(4.0, 2.1, -0.8) }); legen(PAPIER, VOR(4.2, 2.1, -1.15), Math.PI / 2); PAPIER.scale.setScalar(0.7); PAPIER.children[1].position.z = -0.6 + 1.2 * ease(anteil(t, M_(57, 0.4), M_(57, 0.8)));
  kamera.fahrt(anteil(t, Z[57], E[57]), VOR(9.4, 3.2, 1.2), VOR(8.8, 3.1, 0.8), VOR(3.4, 2.6, -1.2), VOR(3.4, 2.6, -1.2), 42); });
// 58 Kip Thorne: ein Ende schnell bewegt (Trichter mit wanderndem Ende)
sh(E[58] + 0.1, (t, q) => { neu(t, 58); all(); WR.raketen(0); const p = WR.pos(120, 70, -60); legen(WURM, p, 0, 0, Math.PI / 2 + 0.4 * Math.sin(t * 1.4)); WURM.scale.setScalar(5); WURM.userData.m.rotation.y = t * 0.6; GUHR.scale.setScalar(1.4); legen(GUHR, p.clone().add(V(28, 8, 0)), -0.6); guhr(t, 3);
  kamera.fahrt(anteil(t, Z[58], E[58]), p.clone().add(V(-10, 14, 70)), p.clone().add(V(4, 12, 66)), p.clone().add(V(8, 2, 0)), p.clone().add(V(8, 2, 0)), 52); });
// 59 Es fällt sofort in sich zusammen – man bräuchte negative Energie
sh(E[59] + 0.1, (t, q) => { all(); WR.raketen(0); const p = WR.pos(120, 70, -60), a = ease(anteil(t, Z[59] + 0.3, M_(59, 0.45))); legen(WURM, p, 0, 0, Math.PI / 2); WURM.scale.set(5 * (1 - 0.92 * a), 5, 5 * (1 - 0.92 * a)); WURM.userData.m.rotation.y = t * 0.3;
  if (t > wz("Negative", 59)) kz(p.clone().add(V(0, 14, 0)), "−E ?", "#ff5a8a", 1.4); kamera.fahrt(0, p.clone().add(V(0, 20, 70)), p.clone().add(V(0, 20, 70)), p, p, 50); });
// 60 Zwischen zwei Metallplatten, ganz nah: winzige negative Energie (Casimir) – Platten auf dem Gartentisch
sh(E[60] + 0.1, (t, q) => { neu(t, 60); aussen(t); menge(t, 0); const a = ease(anteil(t, Z[60], M_(60, 0.7))); legen(SPIEGEL[0], VOR(4.0, 1.6, -0.2 - 0.6 * (1 - a)), 0); legen(SPIEGEL[1], VOR(4.0, 1.6, 0.2 + 0.6 * (1 - a)), Math.PI); SPIEGEL.forEach(s => s.rotation.y += Math.PI / 2);
  stell(ruby, VOR(3.0, 0.1, 0), Math.PI / 2, { ges: "anstrengung", armL: 1.6, armR: 1.6, zielL: VOR(4.0, 1.6, -0.3 - 0.6 * (1 - a)), zielR: VOR(4.0, 1.6, 0.3 + 0.6 * (1 - a)) }); kamera.fahrt(anteil(t, Z[60], E[60]), VOR(8.2, 3.0, 3.0), VOR(7.6, 2.9, 2.6), VOR(3.6, 2.4, 0), VOR(3.6, 2.4, 0), 40); });
// 61 Ruby hält die Spiegel vor hundert Leuten
sh(E[61] + 0.1, (t, q) => { aussen(t); menge(t, 0); reporter(t); legen(SPIEGEL[0], VOR(4.0, 1.6, -0.12), Math.PI / 2); legen(SPIEGEL[1], VOR(4.0, 1.6, 0.12), -Math.PI / 2); stell(ruby, VOR(3.0, 0.1, 0), Math.PI / 2, { ges: "stolz", armL: 1.6, armR: 1.6, zielL: VOR(4.0, 1.6, -0.2), zielR: VOR(4.0, 1.6, 0.2) }); stell(ich, VOR(2.4, 0.1, 2.4), 1.4, { ges: "begeistert" }); mengeK(anteil(t, Z[61], E[61]), 50); });
// 62 Alle halten die Luft an (Menge staunt, Kamera gleitet über die Gesichter)
sh(E[62] + 0.1, (t, q) => { aussen(t); menge(t, 0, [VOR(1.6, 4.4, -6), VOR(1.6, 4.4, 6)]); reporter(t); kamera.fahrt(anteil(t, Z[62], E[62] + 0.4), VOR(1.6, 4.4, -6), VOR(1.6, 4.4, 6), VOR(10, 2.6, -4), VOR(10, 2.6, 4), 42); });
// 63 Nichts ist passiert.
sh(E[63] + 0.1, (t, q) => { aussen(t); menge(t, 3); legen(SPIEGEL[0], VOR(4.0, 1.6, -0.12), Math.PI / 2); legen(SPIEGEL[1], VOR(4.0, 1.6, 0.12), -Math.PI / 2); stell(ruby, VOR(3.0, 0.1, 0), Math.PI / 2, { ges: "peinlich", armL: 1.6, armR: 1.6, zielL: VOR(4.0, 1.6, -0.2), zielR: VOR(4.0, 1.6, 0.2) }); kamera.fahrt(0, VOR(7.4, 3.4, 4.6), VOR(7.4, 3.4, 4.6), VOR(3.4, 2.9, 0), VOR(3.4, 2.9, 0), 40); });
// 64 NOVA: Energie wie ein ganzer Planet
sh(E[64] + 0.1, (t, q) => { aussen(t); menge(t, 3); handyVor(t, 64, B.T({ de: "nova|1 PLANET|zu", en: "nova|1 PLANET|zu" }), VOR(3, 3.6, -3), VOR(12, 2.6, 2), 0.3); });
// 65 Die Leute gehen – Finster lädt hoch: „Tag 4: Er scheitert schon wieder“
sh(E[65] + 0.1, (t, q) => { neu(t, 65); S.abend(); menge(t, 3); stell(finsterK, VOR(6.5, 0.1, -5), 0.9, { ges: "schadenfroh", armR: 2.2, huepf: 0.2 * Math.abs(Math.sin(t * 6)) }); stell(ich, VOR_TREPPE, Math.PI / 2 + 0.4, { ges: "traurig", sitz: 1 });
  kz(Fg.kopfPos(finsterK).add(V(0, 1.6, 0)), B.T({ de: "TAG 4: ER SCHEITERT", en: "DAY 4: HE FAILS" }), "#ff5a5a", 0.7); vorTotale(anteil(t, Z[65], E[65]), 48); });
// 66 Am Abend auf dem Sofa: ich sage es Opa
sh(E[66] + 0.1, (t, q) => { neu(t, 66); stube(t, true); sitzSofa(opa, SITZ_OPA, { ges: "ernst", kopfDreh: 0.4 }); sitzSofa(ich, SITZ_ICH, { ges: "traurig", spricht: true, kopfNeig: 0.2, armL: 0.6, armR: 0.6 }); kamera.fahrt(anteil(t, Z[66], E[66]), SP(1.2, 3.2, 3.2), SP(0.6, 3.1, 2.6), SP(0.2, 2.4, -4), SP(0.2, 2.4, -4), 42); });
// 67 Opa sagt lange nichts (Stille)
sh(E[67] + 0.1, (t, q) => { stube(t, true); sitzSofa(opa, SITZ_OPA, { ges: "traurig", kopfNeig: 0.3 }); sitzSofa(ich, SITZ_ICH, { ges: "traurig", kopfNeig: 0.3 }); nah(anteil(t, Z[67], E[67]), opa, 4.8, 0.4, -0.2, 38); });
// 68 Opa steht auf und holt einen alten Schlüssel aus der Schublade
sh(E[68] + 0.1, (t, q) => { stube(t, true); const a = anteil(t, Z[68], M_(68, 0.7)); geh(opa, SP(-0.9, 0, -2.8), SP(-5.5, 0, -3.4), t, Z[68], M_(68, 0.6), { ges: "ernst" }); if (a >= 1) { stell(opa, SP(-5.5, 0, -3.4), -2.4, { ges: "ernst", armR: 1.7 }); opa.updateMatrixWorld(true); legen(SCHLUESSEL, Fg.handPos(opa, true).add(V(0, 0.2, 0)), 0); }
  sitzSofa(ich, SITZ_ICH, { ges: "staunen", kopfDreh: -0.5 }); stTotale(anteil(t, Z[68], E[68]), 50); });
// 69 opa: Dann musst du erst verstehen, warum das Universum Zeitreisen verbietet.
sh(E[69] + 0.1, (t, q) => { stube(t, true); stell(opa, SP(-5.0, 0, -2.6), -0.6 + Math.PI / 2, { ges: "ernst", spricht: true, armR: 1.7 }); opa.updateMatrixWorld(true); legen(SCHLUESSEL, Fg.handPos(opa, true).add(V(0, 0.2, 0)), 0); nah(anteil(t, Z[69], E[69]), opa, 5.4, -0.6, 0, 38); });

// ---------- Tag 5: Das Großvater-Paradox ----------
const KZ_O = KZ.pos(-1.5, 0, -10.5), KZ_I = KZ.pos(2.6, 0, -6.0);
// 70 Opas alter Klassenraum: Opa schließt auf, Staub, wir kommen rein
sh(E[70] + 0.1, (t, q) => { neu(t, 70); KZ.an(t); K.licht(KZ); tag_(t, 5); KZ.tafel([""]); geh(opa, KZ.pos(12, 0, -10), KZ.pos(4, 0, -9), t, Z[70], E[70], { ges: "liebevoll" }); geh(ich, KZ.pos(13, 0, -7.5), KZ.pos(6, 0, -6.5), t, Z[70] + 0.4, E[70], { ges: "staunen" }); kzTotale(anteil(t, Z[70], E[70]), 54); });
// 71 Tafel: Das Großvater-Paradox
sh(E[71] + 0.1, (t, q) => { KZ.an(t); K.licht(KZ); KZ.tafel([B.T({ de: "Das Großvater-Paradox", en: "The Grandfather Paradox" })]); stell(opa, KZ.pos(-8.6, 0, -12.6), 0.5, { ges: "stolz", armR: 2.4, handR: "zeigen" });
  kamera.fahrt(anteil(t, Z[71], E[71]), KZ.pos(-1, 4.4, -3), KZ.pos(-1, 4.4, -4), KZ.pos(-1, 4.3, -14.5), KZ.pos(-1, 4.3, -14.5), 48); });
// 72 opa: Stell dir vor, du sorgst dafür, dass ich Oma nie treffe (Tafel: Opa + Oma, Herz durchgestrichen)
sh(E[72] + 0.1, (t, q) => { KZ.an(t); K.licht(KZ); KZ.tafel(["OPA ♥ OMA", t > M_(72, 0.6) ? "✗" : ""]); stell(opa, KZ_O, 0.3, { ges: "ernst", spricht: true, armR: 2.0, handR: "zeigen" }); stell(ich, KZ_I, -2.6, { ges: "nachdenklich", sitz: 1 }); nah(anteil(t, Z[72], E[72]), opa, 6.4, -1.4, 0, 42); });
// 73 Dann gibt es Papa nicht und mich auch nicht – wer ist dann zurückgereist?
sh(E[73] + 0.1, (t, q) => { KZ.an(t); K.licht(KZ); KZ.tafel(["OPA ✗ OMA", "→ PAPA ?", "→ ICH ?"]); stell(ich, KZ_I, -2.9, { ges: "verwirrt", zielL: "stirn", armL: 2.0 }); kz(Fg.kopfPos(ich).add(V(0, 1.4, 0)), "?", "#ffd23a", 1.2); kamera.fahrt(anteil(t, Z[73], E[73]), KZ.pos(1.0, 3.8, -12.4), KZ.pos(1.4, 3.7, -11.8), KZ.pos(2.6, 2.6, -6.0), KZ.pos(2.6, 2.6, -6.0), 46); });
// 74 opa: Reise nicht in meine Jugend. Ich habe sie beim ersten Mal kaum geschafft.
sh(E[74] + 0.1, (t, q) => { KZ.an(t); K.licht(KZ); KZ.tafel(["OPA ✗ OMA", "→ PAPA ?", "→ ICH ?"]); stell(opa, KZ_O, 0.4, { ges: "zwinkern", spricht: true, armL: 1.8, handL: "offen", zielR: "brust" }); nah(anteil(t, Z[74], E[74]), opa, 5.6, -0.8, 0, 40); });
// 75 Vielleicht kann man nichts ändern – oder eine zweite Zeitlinie (Tafel: Linie verzweigt sich)
sh(E[75] + 0.1, (t, q) => { neu(t, 75); KZ.an(t); K.licht(KZ); const a = anteil(t, Z[75], E[75]); KZ.tafel(a < 0.5 ? ["───●───▶", B.T({ de: "nichts ändern", en: "change nothing" })] : ["───●───▶", "      ╲───▶", B.T({ de: "zweite Zeitlinie", en: "second timeline" })]);
  stell(opa, KZ.pos(-7.2, 0, -12.4), 0.6, { ges: "froh", spricht: true, armR: 2.2, handR: "zeigen" }); kamera.fahrt(a, KZ.pos(-2, 4.4, -3.4), KZ.pos(-1.2, 4.4, -4.4), KZ.pos(-1.4, 4.3, -14.5), KZ.pos(-1.0, 4.3, -14.5), 50); });
// 76 Hawking: die Natur als Türsteher – Opa spielt den Türsteher vor der Tür, ich will vorbei
sh(E[76] + 0.1, (t, q) => { neu(t, 76); KZ.an(t); K.licht(KZ); stell(opa, KZ.pos(11.8, 0, -6.4), -Math.PI / 2 + 0.3, { ges: "cool", zielL: "brust", zielR: "brust", armL: 1.0, armR: 1.0 }); const a = Math.sin(t * 2.2); stell(ich, KZ.pos(9.2, 0, -6.4 + 0.8 * a), Math.PI / 2 - 0.3, { ges: "frech", lauf: 1, phase: t * 6 });
  kamera.fahrt(anteil(t, Z[76], E[76]), KZ.pos(10.4, 3.2, -0.6), KZ.pos(10.6, 3.1, -1.2), KZ.pos(10.4, 2.6, -6.6), KZ.pos(10.4, 2.6, -6.6), 48); });
// 77 Hawkings Party 2009: Luftballons, Häppchen – Einladung erst danach verschickt (Tafel zeigt die Einladung)
sh(E[77] + 0.1, (t, q) => { neu(t, 77); KZ.an(t); K.licht(KZ); const tc = wz("Die", 77) - 0.1; BALLONS.visible = true; BALLONS.position.copy(KZ.pos(0, 0, 0)); legen(TISCH, KZ.pos(2.5, 0, -10), 0); legen(TORTE, KZ.pos(2.5, 2.3, -10), 0); TORTE.scale.setScalar(0.45);
  KZ.tafel(t < tc ? ["PARTY", B.T({ de: "für Zeitreisende", en: "for time travellers" }), "28.06.2009"] : [B.T({ de: "EINLADUNG", en: "INVITATION" }), B.T({ de: "verschickt: DANACH", en: "sent: AFTERWARDS" })]); kzTotale(anteil(t, Z[77], E[77]), 54); });
// 78 Wer kommen wollte, musste aus der Zukunft kommen (leere Party, Uhr tickt)
sh(E[78] + 0.1, (t, q) => { KZ.an(t); K.licht(KZ); BALLONS.visible = true; BALLONS.position.copy(KZ.pos(0, 0, 0)); legen(TISCH, KZ.pos(2.5, 0, -10), 0); legen(TORTE, KZ.pos(2.5, 2.3, -10), 0); TORTE.scale.setScalar(0.45); KZ.uhr && KZ.uhr(5, Math.floor((t * 4) % 60)); KZ.tafel(["PARTY", "28.06.2009"]);
  kamera.fahrt(anteil(t, Z[78], E[78]), KZ.pos(8, 3.0, -4), KZ.pos(7, 3.2, -5), KZ.pos(2.5, 2.6, -10), KZ.pos(2.5, 2.6, -10), 46); });
// 79 Es kam niemand. (Totale, still)
sh(E[79] + 0.1, (t, q) => { KZ.an(t); K.licht(KZ); BALLONS.visible = true; BALLONS.position.copy(KZ.pos(0, 0, 0)); legen(TISCH, KZ.pos(2.5, 0, -10), 0); legen(TORTE, KZ.pos(2.5, 2.3, -10), 0); TORTE.scale.setScalar(0.45); KZ.tafel(["PARTY", "28.06.2009"]); kamera.fahrt(0, KZ.pos(0, 6.6, 9.5), KZ.pos(0, 6.6, 9.5), KZ.pos(0, 2.4, -8), KZ.pos(0, 2.4, -8), 58); });
// 80 Opa und ich bauen die Party nach: Schild „Willkommen, Zeitreisende!“
sh(E[80] + 0.1, (t, q) => { neu(t, 80); KZ.an(t); K.licht(KZ); BALLONS.visible = true; BALLONS.position.copy(KZ.pos(0, 0, 0)); legen(TISCH, KZ.pos(2.5, 0, -10), 0); legen(TORTE, KZ.pos(2.5, 2.3, -10), 0); TORTE.scale.setScalar(0.45); KZ.tafel([""]); legen(SCHILD, KZ.pos(-1, 6.6, -14.4), 0);
  stell(opa, KZ.pos(-4.5, 0, -12.6), 0.2, { ges: "froh", armL: 2.8, armR: 0.5 }); stell(ich, KZ.pos(2.5, 0, -12.6), -0.2, { ges: "froh", armR: 2.8, armL: 0.5 }); kamera.fahrt(anteil(t, Z[80], E[80]), KZ.pos(-0.6, 4.6, 1.5), KZ.pos(-0.6, 4.8, 0.5), KZ.pos(-1, 4.8, -13), KZ.pos(-1, 5.0, -13), 56); });
// 81 Eine Stunde warten – dann geht die Tür auf
const PARTY = (t) => { KZ.an(t); K.licht(KZ); BALLONS.visible = true; BALLONS.position.copy(KZ.pos(0, 0, 0)); legen(TISCH, KZ.pos(2.5, 0, -10), 0); legen(TORTE, KZ.pos(2.5, 2.3, -10), 0); TORTE.scale.setScalar(0.45); KZ.tafel([""]); legen(SCHILD, KZ.pos(-1, 6.6, -14.4), 0); };
sh(E[81] + 0.1, (t, q) => { PARTY(t); stell(opa, KZ.pos(0.4, 0.95, -8.4), 0.6, { sitz: 2, ges: t < M_(81, 0.55) ? "muede" : "staunen", kopfDreh: t < M_(81, 0.55) ? 0 : -0.6 }); stell(ich, KZ.pos(4.6, 0, -8.4), -0.5, { ges: t < M_(81, 0.55) ? "muede" : "staunen", zielL: "kinn", armL: 1.3 });
  kamera.fahrt(anteil(t, Z[81], E[81]), KZ.pos(-4, 3.8, -1), KZ.pos(-3, 3.6, -2), KZ.pos(5, 2.6, -9), KZ.pos(7, 2.6, -9.5), 48); });
// 82 Herein kommt eine singende Pommestüte (Meme-Gag Fritz, LA LA LA) – sie will nur zum Kuchen
sh(E[82] + 0.1, (t, q) => { neu(t, 82); PARTY(t); const a = anteil(t, Z[82], M_(82, 0.7)); const p = lerpV(KZ.pos(12, 0, -10), KZ.pos(4.6, 0, -10.6), a); M.singen(t, fritz, [], p, { t0: Z[82] }); fritz.position.copy(p);
  stell(opa, KZ.pos(0.4, 0.95, -8.4), -0.8, { sitz: 2, ges: "verwirrt" }); stell(ich, KZ.pos(2.2, 0, -7.6), -1.0, { ges: "staunen" }); kamera.fahrt(a, KZ.pos(7.4, 3.0, -4), KZ.pos(5.4, 3.0, -5), KZ.pos(8, 2.2, -10), KZ.pos(4.8, 2.2, -10.4), 46); });
// 83 NOVA: Ich werde in Zukunft so klug, dass ich es selbst löse.
sh(E[83] + 0.1, (t, q) => { PARTY(t); handyVor(t, 83, B.T({ de: "nova|ICH LÖSE ES.|froh", en: "nova|I'LL SOLVE IT.|froh" }), KZ.pos(-2, 3.6, -2), KZ.pos(3, 2.6, -10), 0.3); });

// ---------- Tag 6: Die KI ----------
// 84 Nachts rechnet NOVA, das Handy wird heiß – Ruby brät ein Spiegelei darauf
sh(E[84] + 0.1, (t, q) => { neu(t, 84); garage(t); GA.userData.licht.intensity = 2; S.innen(GAR, 6, "#8aa0ff", 5); tag_(t, 6); handyBild("nova||froh"); legen(HANDY, GP(-5.4, 2.62, -4.6), 0, -Math.PI / 2); const ei = ease(anteil(t, M_(84, 0.5), M_(84, 0.7)));
  if (ei > 0) legen(PFANNE_EI, GP(-5.4, 2.72, -4.6), 0); PFANNE_EI.scale.setScalar(Math.max(0.01, ei)); stell(ruby, GP(-3.4, 0, -4.2), -1.4, { ges: "lachen", armR: 2.0, haelt: "kochloeffel" }); stell(ich, GP(-6.6, 0, -2.6), 1.6, { ges: "staunen" });
  kz(GP(-5.4, 3.8, -4.6), "🔥", "#ff8a3a", 0.8); kamera.fahrt(anteil(t, Z[84], E[84]), GP(-2.4, 3.6, 0.6), GP(-2.8, 3.4, 0.0), GP(-5.4, 2.6, -4.6), GP(-5.4, 2.6, -4.6), 44); });
// 85 KI kann keine Naturgesetze brechen, hilft aber Forschern (Professor mit Molekül-Modell)
sh(E[85] + 0.1, (t, q) => { neu(t, 85); garage(t); stell(prof, GP(-1.6, 0, 2.6), 0.5, { ges: "begeistert", spricht: true, armR: 2.0, armL: 2.0 }); prof.updateMatrixWorld(true); legen(MOLEKUEL, Fg.handPos(prof, true).lerp(Fg.handPos(prof, false), 0.5).add(V(0, 0.8, 0.2)), t * 0.6); stell(ich, GP(1.6, 0, 3.4), -1.0, { ges: "nachdenklich", zielR: "kinn", armR: 1.3 });
  kamera.fahrt(anteil(t, Z[85], E[85]), GP(0.6, 3.6, 10), GP(0.2, 3.4, 9), GP(0, 2.8, 2.6), GP(0, 2.8, 2.6), 44); });
// 86 Zeitschleifen mit einzelnen Lichtteilchen nachgespielt (Laborbahn im dunklen Keller, wir schauen zu)
sh(E[86] + 0.1, (t, q) => { neu(t, 86); keller(t); KELLER.kippen(0); S.innen(KE, 3, "#6a7ab8", 3); legen(LICHTRING, KP(0, 2.4, -2.5), 0); LICHTRING.userData.setze(t); stell(ich, KP(-2.4, 0, 0.8), -0.6, { ges: "staunen" }); stell(ruby, KP(2.4, 0, 0.8), 0.6, { ges: "begeistert" }); kelTotale(anteil(t, Z[86], E[86]), 54); });
// 87 NOVA-Zeitstrahl: 2030, 2050, 2087 – überall 0 %
sh(E[87] + 0.1, (t, q) => { garage(t); handyVor(t, 87, "strahl", GP(0, 3.4, 6), GP(0, 2.6, -3), 0.3); });
// 88 Zurück wohl nie: ich sitze allein auf dem Bordstein, Abend
sh(E[88] + 0.1, (t, q) => { neu(t, 88); S.abend(); stell(ich, VOR(9.4, 0.25, -0.5), Math.PI / 2, { sitz: 1, ges: "traurig", kopfNeig: 0.35, armL: 0.6, armR: 0.6 }); geh(koechin, VOR(15, 0.1, -16), VOR(15, 0.1, 12), t, Z[88] - 2, E[88] + 3, { ges: "froh" });
  kamera.fahrt(anteil(t, Z[88], E[88]), VOR(18, 3.0, 4), VOR(17, 3.6, 2), VOR(9.4, 1.6, -0.5), VOR(9.4, 1.8, -0.5), 46); });
// 89 Ich gebe auf und stelle Finster mein Sparschwein hin
sh(E[89] + 0.1, (t, q) => { neu(t, 89); S.abend(); legen(ZAUN, VOR(5, 0, -9)); legen(SPARSCHWEIN, VOR(4.6, 1.62, -9), Math.PI / 2); stell(finster, Z_FIN, 0.2, { ges: "gierig", armL: 1.5, armR: 1.5, handL: "offen", handR: "offen" }); stell(ich, VOR(4.4, 0.1, -7.6), Math.PI - 0.1, { ges: "traurig" }); zaunK(anteil(t, Z[89], E[89])); });
// 90 Finster ist so glücklich, dass er mir sein Video vom ersten Tag zeigt – in Zeitlupe
sh(E[90] + 0.1, (t, q) => { S.abend(); legen(ZAUN, VOR(5, 0, -9)); stell(finsterK, VOR(4.8, 0.1, -10.4), 0.2, { ges: "lachen", spricht: true, armR: 2.3 }); finsterK.updateMatrixWorld(true); stell(ich, VOR(4.4, 0.1, -7.6), Math.PI - 0.1, { ges: "genervt" }); nah(anteil(t, Z[90], E[90]), finsterK, 5.6, 1.6, 0, 40); });
// 91 Zeitlupe: mein Daumen, mein Handy, ganz groß – darunter das Kleingedruckte
sh(E[91] + 0.1, (t, q) => { neu(t, 91); S.abend(); handyVor(t, 91, "geloescht|klein", VOR(6, 3.0, -8), VOR(3, 2.4, -10.5), 0.9); });
// 92 In den Papierkorb verschoben. Wird nach sieben Tagen endgültig gelöscht. (groß)
sh(E[92] + 0.1, (t, q) => { S.abend(); handyVor(t, 92, "geloescht|gross", VOR(6, 3.0, -8), VOR(3, 2.4, -10.5), 0.5, 1.5); HANDY.position.y += 0.4; });
// 93 Ich wusste nicht mal, dass mein Handy einen Papierkorb hat – morgen um zwölf
sh(E[93] + 0.1, (t, q) => { neu(t, 93); S.abend(); legen(ZAUN, VOR(5, 0, -9)); stell(ich, VOR(4.4, 0.1, -7.6), Math.PI - 0.3, { ges: "geschockt", zielL: "wange", zielR: "wange", handL: "offen", handR: "offen" }); kz(Fg.kopfPos(ich).add(V(0, 1.6, 0)), "12:00", "#ff5a5a", 1.0); nah(anteil(t, Z[93], E[93]), ich, 5.2, 0.8, 0, 38); });

// ---------- Tag 7: Die echte Zeitmaschine ----------
// 94 Elf Uhr fünfzig: ich öffne den Papierkorb – das Handy geht aus
sh(E[94] + 0.1, (t, q) => { neu(t, 94); aussen(t); tag_(t, 7); const ta = wz("Und", 94) - 0.1; stell(ich, VOR(6, 0.1, -1), Math.PI / 2 + 0.4, { ges: t < ta ? "begeistert" : "geschockt", armR: 1.6 }); handyIn(ich, true, 0, -0.3); handyBild(t < ta ? B.T({ de: "papierkorb|1 VIDEO", en: "papierkorb|1 VIDEO" }) : "akku");
  kz(VOR(6, 5.8, -1), "11:50", "#ffd23a", 0.9); nah(anteil(t, Z[94], E[94]), ich, 6.0, 1.0, 0, 40); });
// 95 Akku leer
sh(E[95] + 0.1, (t, q) => { aussen(t); handyVor(t, 95, "akku", VOR(12, 3.2, 2), VOR(4, 2.6, -2), 0.3); });
// 96 Mein Ladekabel steckte in der Zeitmaschine – als eins von den roten Kabeln (Kamera fährt an das rote Kabel)
sh(E[96] + 0.1, (t, q) => { neu(t, 96); garage(t, { finsters: true }); ZM.userData.luke.visible = false; kamera.fahrt(anteil(t, Z[96], E[96]), GP(4.5, 3.6, 4), GP(3.8, 3.4, 1.6), GP(2.6, 3.0, -1.6), GP(3.5, 2.8, -1.8), 44); });
// 97 Die Zeitmaschine steht bei Finster, als Trophäe (Poster FINSTER TV)
sh(E[97] + 0.1, (t, q) => { garage(t, { finsters: true }); ZM.userData.luke.visible = false; stell(finster, GP(-3.6, 0, 1.4), 0.4, { ges: "stolz", zielL: "huefte", zielR: "huefte" }); garTotale(anteil(t, Z[97], E[97]), 52); });
// 98 Ich renne rüber, Ruby hinter mir: über den Zaun, durch die Hecke
sh(E[98] + 0.1, (t, q) => { neu(t, 98); aussen(t); legen(ZAUN, VOR(5, 0, -9)); legen(HECKE, VOR(9.5, 0, -12), Math.PI / 2); const a = anteil(t, Z[98], E[98]); const x = lerp(4.6, 4.6, a), z = lerp(-3, -16, a); const sprung = Math.max(0, Math.sin(Math.PI * kl((z + 7.6) / -2.8))) * 1.8;
  stell(ich, VOR(x, 0.1 + sprung, z), Math.PI, { renn: 1, phase: t * 11, ges: "anstrengung" }); const z2 = z + 2.6, s2 = Math.max(0, Math.sin(Math.PI * kl((z2 + 7.6) / -2.8))) * 1.8; stell(ruby, VOR(x + 0.8, 0.1 + s2, z2), Math.PI, { renn: 1, phase: t * 11 + 1, ges: "lachen" });
  kamera.fahrt(a, VOR(13, 3.6, -2), VOR(13, 3.6, -14), VOR(4.6, 2.4, -4), VOR(4.6, 2.4, -14), 50); });
// 99 Finster vor der Maschine, Kamera an
sh(E[99] + 0.1, (t, q) => { neu(t, 99); garage(t, { finsters: true }); ZM.userData.luke.visible = false; stell(finsterK, GP(1.6, 0, 1.4), 0.1, { ges: "schadenfroh", armR: 2.2, armL: 1.2, handL: "offen" }); stell(ich, GP(-1.0, 0, 5.4), 2.8, { ges: "anstrengung" }); stell(ruby, GP(-3.0, 0, 5.8), 2.6, { ges: "wuetend" });
  kamera.fahrt(anteil(t, Z[99], E[99]), GP(3.6, 3.4, 10.4), GP(3.0, 3.3, 9.8), GP(0.6, 2.4, 2.0), GP(0.6, 2.4, 2.0), 50); });
// 100 „Das Kabel kriegst du, wenn du in meine Kamera sagst: Zeitreisen gehen nicht, und Finster hat gewonnen.“
sh(E[100] + 0.1, (t, q) => { garage(t, { finsters: true }); ZM.userData.luke.visible = false; stell(finsterK, GP(1.6, 0, 1.4), 0.4, { ges: "frech", spricht: true, armR: 2.2, armL: 1.4, handL: "zeigen" }); nah(anteil(t, Z[100], E[100]), finsterK, 5.2, -1.0, 0.2, 38); });
// 101 Vor einer Million Leuten. Elf Uhr achtundfünfzig. (Live-Anzeige auf Finsters Handy)
sh(E[101] + 0.1, (t, q) => { garage(t, { finsters: true }); handyVor(t, 101, B.T({ de: "kanal|● LIVE|1.000.000", en: "kanal|● LIVE|1,000,000" }), GP(0, 3.2, 7.5), GP(-1, 2.6, 3), 0.3); kz(GP(0.6, 4.4, 4.4), "11:58", "#ff5a5a", 0.6); });
// 102 Ich schaue in seine Kamera und sage es. Jedes Wort. (die Entscheidung)
sh(E[102] + 0.1, (t, q) => { neu(t, 102); garage(t, { finsters: true }); ZM.userData.luke.visible = false; stell(ich, GP(-1.0, 0, 4.2), 0.2, { ges: "traurig", spricht: true, armL: 0.4, armR: 0.4 }); stell(ruby, GP(-3.2, 0, 4.8), 0.6, { ges: "traurig", zielL: "brust", armL: 1.0 }); nah(anteil(t, Z[102], E[102]), ich, 4.6, 0, 0, 36); });
// 103 Ich reiße das Kabel aus dem Karton, stecke es ein – Wiederherstellen
sh(E[103] + 0.1, (t, q) => { garage(t, { finsters: true }); ZM.userData.luke.visible = false; const tr = M_(103, 0.25); ZM.userData.rotKabel.visible = t < tr; stell(ich, GP(3.4, 0, 0.8), -2.6, { ges: "anstrengung", armR: 2.0, zielR: t < tr ? GP(3.6, 2.6, -1.0) : undefined, armL: 1.6 }); if (t > tr) { handyIn(ich, false, 0, -0.4); handyBild(B.T({ de: "papierkorb|1 VIDEO", en: "papierkorb|1 VIDEO" })); }
  stell(finsterK, GP(-1.4, 0, 2.6), 0.9, { ges: "staunen", armR: 2.2 }); kamera.fahrt(anteil(t, Z[103], E[103]), GP(6.4, 3.4, 5.6), GP(5.8, 3.3, 4.8), GP(3.0, 2.6, -0.4), GP(3.0, 2.6, -0.4), 44); });
// 104 11:59:58 – wiederhergestellt, live in Finsters Kamera
sh(E[104] + 0.1, (t, q) => { garage(t, { finsters: true }); handyVor(t, 104, "ok", GP(4.5, 3.4, 5.5), GP(2.6, 2.6, -0.5), 0.3); });
// 105 „Hundert Euro, dass du dieses Video nie wiedersiehst.“ – Finster gibt mir das Sparschwein zurück
sh(E[105] + 0.1, (t, q) => { neu(t, 105); garage(t, { finsters: true }); ZM.userData.luke.visible = false; const a = ease(anteil(t, M_(105, 0.4), M_(105, 0.8))); stell(finster, GP(0.0, 0, 2.6), -1.2, { ges: "genervt", armL: 1.6, armR: 1.6 }); stell(ich, GP(-2.2, 0, 2.6), 1.3, { ges: a > 0.5 ? "lachen" : "staunen", armL: 1.5, armR: 1.5 });
  legen(SPARSCHWEIN, lerpV(GP(-0.6, 2.0, 2.6), GP(-1.6, 2.0, 2.6), a), Math.PI / 2); SPARSCHWEIN.scale.setScalar(0.8); stell(ruby, GP(-4.0, 0, 3.4), 1.0, { ges: "lachen", armL: 2.6, armR: 2.6 }); kamera.fahrt(anteil(t, Z[105], E[105]), GP(-1.0, 3.0, 8.6), GP(-1.0, 2.9, 7.8), GP(-1.0, 2.4, 2.6), GP(-1.0, 2.4, 2.6), 42); });
// 106 Am Abend: Opa singt leise zu Omas Lied mit (alter Fernseher)
sh(E[106] + 0.1, (t, q) => { neu(t, 106); stube(t, true); STUBE.tvAn(true, t); sitzSofa(opa, SITZ_OPA, { ges: "liebevoll", spricht: true, kopfDreh: 0.5, kopfNeig: 0.06 * Math.sin(t * 1.6) }); sitzSofa(ich, SITZ_ICH, { ges: "liebevoll", kopfDreh: -0.4 }); legen(TISCH, SP(0, -0.9, -1.4), 0); TISCH.scale.set(0.45, 1, 0.7); legen(TORTE, SP(0, 1.38, -1.4), 0); TORTE.scale.setScalar(0.3);
  kamera.fahrt(anteil(t, Z[106], E[106]), SP(4.4, 3.4, 4.6), SP(3.6, 3.3, 4.0), SP(0.2, 2.3, -3.2), SP(0.2, 2.3, -3.2), 46); });
// 107 opa: Die echte Zeitmaschine? Das ist eine Erinnerung.
sh(E[107] + 0.1, (t, q) => { stube(t, true); STUBE.tvAn(true, t); sitzSofa(opa, SITZ_OPA, { ges: "liebevoll", spricht: true, kopfDreh: 0.3, zielL: "brust", armL: 1.0 }); sitzSofa(ich, SITZ_ICH, { ges: "froh", kopfDreh: -0.4 }); nah(anteil(t, Z[107], E[107]), opa, 4.8, 0.6, -0.2, 38); });
// 108 Mein Handy piept: E-Mail vom 27.12.2087, Absender ich, „Es hat funktioniert.“
sh(DAUER + 1, (t, q) => { stube(t, true); STUBE.tvAn(true, t); const tc = M_(108, 0.25); if (t < tc) { sitzSofa(opa, SITZ_OPA, { ges: "froh" }); sitzSofa(ich, SITZ_ICH, { ges: "staunen", armR: 1.6 }); handyIn(ich, true, 0, -0.3); handyBild("mail"); stTotale(0, 44); return; }
  cut(t, tc); handyVor(t, 108, "mail", SP(1.6, 3.2, 2.4), SP(1.0, 2.2, -4.5), 0.5); });

// =================== NUR FÜRS THUMBNAIL (nach dem Videoende) ===================
// A: rauchende Karton-Zeitmaschine, ich heule und halte mir den Kopf
sh(DAUER + 6, (t, q) => { garage(t); GA.userData.licht.intensity = 6; rauchen(t, 1); ZM.userData.wirbel(t, 1); ZM.userData.birnen(0.4); stell(ich, GP(-1.6, 0, 1.6), 0.25, { ges: "weinen", zielL: "stirn", zielR: "stirn", armL: 2, armR: 2, handL: "offen", handR: "offen" });
  kamera.fahrt(0, GP(-0.6, 3.6, 8.4), GP(-0.6, 3.6, 8.4), GP(0.2, 2.8, -1), GP(0.2, 2.8, -1), 48); });
// B: ich als Astronaut vor der Erde, große goldene Uhr
sh(DAUER + 9, (t, q) => { all(); WR.raketen(0); WR.dreh(1.2); stell(ichAstro, ALL_P, 0.35, { ges: "begeistert", armL: 2.0, handL: "offen" }); legen(GUHR, ALL_P.clone().add(V(4.0, 3.0, -1)), -0.3); GUHR.scale.setScalar(1.2); guhr(4, 0.3); kamera.fahrt(0, ALL_P.clone().add(V(2.4, 3.0, 9.5)), ALL_P.clone().add(V(2.4, 3.0, 9.5)), ALL_P.clone().add(V(2.2, 2.6, -6)), ALL_P.clone().add(V(2.2, 2.6, -6)), 46); });

ALLE.forEach(f => { f.userData.s.an = f.userData.s.an || {}; f.userData.s0 = f.scale.x; });
const EXTRA_WEG = [FLIEGER, GUHR2, SAT, LOCH, WURM, SCHILD, BALLONS, TORTE, TISCH, MOLEKUEL, LICHTRING, LAMPE, HECKE, KALENDER, ISS, KTUER];
B.start({ grund: (t) => { S.grund(t); K.aus(); M.aus(); AN = null; MENGE_AN = null; Wt.himmel.visible = true; Wt.boden.visible = true;
    GA.visible = false; KE.g.visible = false; ST.g.visible = false; [ZM, RAUCH, LUKE_AB, GUHR, ENTE, SPARSCHWEIN, ...SPIEGEL, PAPIER, SCHLUESSEL, SPAGHETTI, PFANNE_EI, HANDY, AUTO, HELM, ZAUN].forEach(o => { o.visible = false; });
    ALLE.forEach(f => { f.visible = false; f.scale.setScalar(f.userData.s0); }); EXTRA_WEG.forEach(o => { o.visible = false; }); LAMPE.userData.l.intensity = 0; [GUHR, GUHR2, SAT, TORTE, SPARSCHWEIN, PFANNE_EI].forEach(o => o.scale.setScalar(1)); ZM.userData.luke.visible = true; ZM.userData.rotKabel.visible = true; ZM.position.y = 0; ZM.userData.knopf[0].position.z = 1.34; ZM.userData.birnen(0); ZM.userData.zeiger(0); if (Wt.grade.uniforms.uFlash) Wt.grade.uniforms.uFlash.value = 0; },
  nach: (t) => { WELT.forEach(w => { w.g.visible = w === AN; }); mengeFertig(); if (HELM.visible && HELM.userData.folge) HELM.userData.folge(ichAstro); S.nach(t); } });
