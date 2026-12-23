// Meme-Baukasten (Jonathan 23.12.: „schauen, wie du das mit den Memes hinbekommst, also dass es aktuell ist“). Welche Memes gerade frisch sind: memes.json, prüfen mit `python3 memes.py`.
// Idee: nur die GESTE und das WORT eines Memes übernehmen, gespielt von unseren eigenen Figuren. Nie echte Personen (vor allem keine Kinder), nie fremde Aufnahmen oder Figuren nachbauen.
// Alle Gags sind reine Funktionen von t und laufen als Hintergrund-Gag neben der Handlung (in grund(): M.aus()).
import * as B from "./folge.js"; import * as S from "./bausteine.js";
const { V, Fg, Wt, THREE } = B; const { stell, kl, FONT } = S;

// ---------- Ausruf als Comic-Wort im Raum: ruf(0, "HUSS!", Ort, Alter 0…1, Größe) ----------
const texte = new Map(); const RUFE = [];
const tex = (wort, farbe) => { const k = wort + farbe; if (texte.has(k)) return texte.get(k); const c = document.createElement("canvas"); c.width = 768; c.height = 288; const x = c.getContext("2d"); x.textAlign = "center"; x.textBaseline = "middle"; let g = 190; do { x.font = FONT(g); g -= 8; } while (x.measureText(wort).width > 660);
  x.lineJoin = "round"; x.strokeStyle = "#1c1820"; x.lineWidth = 46; x.strokeText(wort, 384, 150); x.fillStyle = farbe; x.fillText(wort, 384, 150); const m = new THREE.CanvasTexture(c); m.colorSpace = THREE.SRGBColorSpace; m.anisotropy = 4; texte.set(k, m); return m; };
export const ruf = (i, wort, p, u, gr = 1, farbe = "#ffe45a") => { const s = RUFE[i] ??= (() => { const q = new THREE.Sprite(new THREE.SpriteMaterial({ transparent: true, depthWrite: false, fog: false, toneMapped: false })); Wt.scene.add(q); return q; })(); s.visible = u > 0 && u < 1; if (!s.visible) return s;
  if (s.material.map !== tex(wort, farbe)) { s.material.map = tex(wort, farbe); s.material.needsUpdate = true; } const auf = kl(u / 0.16), k = gr * (auf < 1 ? auf * 1.15 : 1.15 - 0.15 * kl((u - 0.16) / 0.1)); s.scale.set(3.2 * k, 1.2 * k, 1); s.material.opacity = 1 - kl((u - 0.75) / 0.25); s.material.rotation = 0.08 * (i % 2 ? -1 : 1); s.position.copy(p).add(V(0, 0.5 * u, 0)); return s; };

// ---------- 1) „Alle feiern, nur einer trainiert“: Basketball prellen, bei jedem Prellen ein Ausruf ----------
const ballTex = () => { const c = document.createElement("canvas"); c.width = 512; c.height = 256; const x = c.getContext("2d"); x.fillStyle = "#d8702a"; x.fillRect(0, 0, 512, 256); x.strokeStyle = "#2a1a14"; x.lineWidth = 9; for (const a of [0, 128, 256, 384, 512]) { x.beginPath(); x.moveTo(a, 0); x.lineTo(a, 256); x.stroke(); } x.beginPath(); x.moveTo(0, 128); x.lineTo(512, 128); x.stroke(); const m = new THREE.CanvasTexture(c); m.colorSpace = THREE.SRGBColorSpace; return m; };
let BALL = null; export const ball = () => BALL ??= S.weg(new THREE.Mesh(new THREE.SphereGeometry(0.42, 28, 20), new THREE.MeshStandardMaterial({ map: ballTex(), roughness: 0.8 })));
export const trainiert = (t, f, p, ry = 0, { wort = "HUSS!", tempo = 1.5, gr = 0.8, t0 = 0, rufen = true, ...pose } = {}) => { const s = f.scale.y || 1, u = (((t - t0) * tempo) % 1 + 1) % 1, hoch = 4 * u * (1 - u), n = Math.floor((t - t0) * tempo), b = ball(), re = V(Math.cos(ry), 0, -Math.sin(ry)), vo = V(Math.sin(ry), 0, Math.cos(ry));
  const bp = p.clone().addScaledVector(re, -1.15).addScaledVector(vo, 0.75).add(V(0, 0.42 + 1.35 * hoch, 0)); b.visible = true; b.position.copy(bp); b.rotation.set(t * 5, 0, 0.4);
  stell(f, p.clone(), ry, { ges: "anstrengung", armL: 0.7, handL: "faust", handR: "offen", zielR: bp.clone().add(V(0, 0.46 + 0.75 * (1 - hoch), 0)), huepf: 0.1 * hoch, ...pose });
  if (rufen) ruf(0, wort, p.clone().addScaledVector(re, n % 2 ? 0.5 : -0.5).add(V(0, 4.0 * s + 1.5, 0)), (t - t0) * tempo - n, gr); return u; };

// ---------- 2) „Der Hase hört nicht“: jemand hält ein Kohlblatt hin und ruft, der Hase schaut weg ----------
// rufer braucht haelt: "kohlblatt". ab = Zeitpunkt, an dem der Hase gelangweilt weggeht (optional)
export const hoertNicht = (t, rufer, hase, p, { wort = "HUGO!", abstand = 2.6, gr = 0.8, takt = 1.4, t0 = 0, ab = Infinity, rufen = true } = {}) => { const u = (((t - t0) / takt) % 1 + 1) % 1, w = Math.max(0, t - ab), L = p.clone().add(V(-abstand / 2, 0, 0)), R = p.clone().add(V(abstand / 2 + w * 1.5, 0, 0));
  stell(rufer, L, 0.5, { ges: w ? "traurig" : u < 0.55 ? "schreien" : "froh", armR: 0.5, armL: 1.3, handL: "faust", handR: "offen" }); stell(hase, R, w ? 1.35 : 0.35, w ? { ges: "cool", lauf: 0.7, phase: t * 7 } : { ges: "genervt", armL: 0.3, armR: 0.3, kopfNeig: 0.15 }); if (rufen && !w) ruf(1, wort, L.clone().add(V(0.4, 4.3, 0)), u * 1.25, gr, "#ffffff"); };

// ---------- 3) „Der Ohrwurm“: einer singt im falschen Moment, alle machen dieselbe Bewegung mit ----------
export const singen = (t, vorn, chor = [], p, { wort = "LA LA LA!", takt = 0.5, gr = 0.9, t0 = 0, rufen = true, breite = 3.0 } = {}) => { const n = Math.floor((t - t0) / takt), s = Math.sin(Math.PI * (t - t0) / takt), pose = (d) => ({ ges: "lachen", armL: 1.6 + 0.8 * s * d, armR: 1.6 - 0.8 * s * d, handL: "offen", handR: "offen", kipp: 0.09 * s, huepf: 0.22 * Math.abs(s) });
  if (vorn) stell(vorn, p, 0, pose(1)); chor.forEach((f, i) => stell(f, p.clone().add(V((i % 2 ? 1 : -1) * breite * (1 + Math.floor(i / 2)), 0, -1.6 - 0.8 * (i % 3))), 0, pose(1))); if (rufen) ruf(2, wort, p.clone().add(V(0.9 * (n % 4 < 2 ? 1 : -1), 4.9, 0)), ((t - t0) / takt / 2 % 1 + 1) % 1, gr); };

export const aus = () => { for (const r of RUFE) if (r) r.visible = false; if (BALL) BALL.visible = false; };
