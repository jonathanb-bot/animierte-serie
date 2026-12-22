// Bewegungs-Baukasten für den neuen Look (22.12., Recherche „Blockstadt Videos sichtbar verbessern“). Alles reine Funktionen der Zeit t:
// jedes Bild kommt gleich heraus, egal in welcher Reihenfolge gerendert wird (kein Flackern).
export const glatt = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
// Sprungantwort einer Feder 0 → 1 (f = Hz, z = Dämpfung < 1): schwingt über und beruhigt sich
export const feder = (t, f = 3, z = 0.6) => { if (t <= 0) return 0; const w = 2 * Math.PI * f, a = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * t) * (Math.cos(a * t) + (z * w / a) * Math.sin(a * t)); };
// Impuls: an, halten, ab
export const puls = (t, t0, an = 0.1, halt = 0.1, ab = 0.1) => glatt((t - t0) / an) * (1 - glatt((t - t0 - an - halt) / ab));
const h = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

// ---------- Augen ----------
export const lidAt = (d) => (d < 0 || d >= 0.2 ? 0 : d < 0.0667 ? d / 0.0667 : d < 0.1 ? 1 : 1 - (d - 0.1) / 0.1);   // 2 Bilder zu, 1 geschlossen, 3 auf
export const lid = (t, seed, T = 3.2) => { const n = Math.floor(t / T); let m = 0; for (let k = n - 1; k <= n; k++) { const b = (k + 0.15 + 0.7 * h(k + seed * 17)) * T; m = Math.max(m, lidAt(t - b)); if (h(k * 3 + seed * 5) < 0.15) m = Math.max(m, lidAt(t - b - 0.3)); } return m; };
export const blickSprung = (t, seed, T = 1.4) => { const u = t / T + seed, n = Math.floor(u), q = glatt((u - n) * T / 0.08), a = (h(n - 1 + seed) - 0.5) * 0.6, b = (h(n + seed) - 0.5) * 0.6; return a + (b - a) * q; };

// ---------- Arm mit Ellbogen: Schulter → Ziel, gleich lange Knochen; b = Seite des Ellbogens ----------
export const ik = (sx, sy, zx, zy, L, b) => { const l = L / 2; let dx = zx - sx, dy = zy - sy; const d = Math.hypot(dx, dy) || 1e-4, dd = Math.min(d, L * 1.08), ll = Math.max(l, dd / 2); dx /= d; dy /= d;
  const q = Math.min(l * 0.72, Math.sqrt(Math.max(0, ll * ll - dd * dd / 4)));   // stark gebeugt: Arm wird etwas kürzer statt spitz zu knicken
   return { e: [sx + dx * dd / 2 - dy * q * b, sy + dy * dd / 2 + dx * q * b], h: [sx + dx * dd, sy + dy * dd] }; };

// ---------- Mundformen aus den Wortzeiten (keine Änderung an der Stimme, nur Zeiten lesen) ----------
const V = [["tsch", "E"], ["sch", "E"], ["sh", "E"], ["ch", "B"], ["qu", "U"], ["ph", "F"], ["pf", "F"], ["th", "L"], ["ee", "B"], ["oo", "U"], ["ou", "O"], ["ow", "O"], ["ie", "B"], ["ei", "A"], ["ai", "A"], ["au", "A"], ["eu", "O"], ["äu", "O"],
  ["m", "M"], ["b", "M"], ["p", "M"], ["f", "F"], ["v", "F"], ["w", "W"], ["a", "A"], ["ä", "C"], ["e", "C"], ["i", "B"], ["y", "B"], ["o", "O"], ["ö", "O"], ["u", "U"], ["ü", "U"], ["l", "L"]];
const G = { A: 1.6, O: 1.5, U: 1.4, C: 1.1, B: 1, E: 1, F: 0.8, M: 0.8, L: 0.7 };
// Breite, Höhe, Zähne, Zunge (Design-Einheiten)
export const FORM = { M: [42, 2, 0, 0], B: [48, 15, 1, 0], C: [46, 27, 1, 1], A: [52, 46, 1, 1], O: [32, 36, 0, 1], U: [18, 20, 0, 0], F: [40, 13, 1, 0], L: [46, 26, 1, 1], E: [26, 22, 1, 0] };
const formen = (wort, en) => { let w = wort.toLowerCase().replace(/[^a-zäöüß0-9]/g, ""); if (/\d/.test(w)) w = "eanzeina".slice(0, Math.max(3, Math.min(8, w.length * 2)));
  if (en && w.length > 3) w = w.replace(/e$/, ""); const r = []; while (w) { const v = V.find(([a]) => w.startsWith(a)); let f = v ? v[1] : "B"; if (f === "W") f = en ? "U" : "F"; if (r[r.length - 1] !== f) r.push(f); w = w.slice(v ? v[0].length : 1); } return r; };
export const mundSpur = (woerter, en = false) => { const spur = []; woerter.forEach(([a, b, text], i) => { const naechst = woerter[i + 1]?.[0] ?? b + 0.12; b = Math.max(b, Math.min(naechst, a + 0.12)); let f = formen(text, en);
    const max = Math.max(1, Math.floor((b - a) / 0.067)); while (f.length > max) { let k = -1; f.forEach((c, j) => { if (!"MF".includes(c) && (k < 0 || G[c] < G[f[k]])) k = j; }); f.splice(k < 0 ? f.length - 1 : k, 1); }
    const S = f.reduce((s, c) => s + G[c], 0); let z = a; for (const c of f) { spur.push([z, c]); z += (b - a) * G[c] / S; } if (naechst - b > 0.09) spur.push([b, "X"]); }); return spur; };
// Zustand zur Zeit t (Mund läuft 2 Bilder vor dem Ton): null = Pause, sonst { w, h, z, u, an }
export const mundBei = (spur, t) => { t += 0.067; let k = -1; for (let lo = 0, hi = spur.length - 1; lo <= hi;) { const m = (lo + hi) >> 1; if (spur[m][0] <= t) { k = m; lo = m + 1; } else hi = m - 1; }
  if (k < 0) return null; const jetzt = spur[k][1], vor = k ? spur[k - 1][1] : "X", q = glatt((t - spur[k][0]) / 0.067), ruhe = [40, 2, 0, 0], A = FORM[vor] ?? ruhe, B = FORM[jetzt] ?? ruhe;
  if (jetzt === "X" && q >= 1) return null; return { w: A[0] + (B[0] - A[0]) * q, h: A[1] + (B[1] - A[1]) * q, z: q > 0.5 ? B[2] : A[2], u: q > 0.5 ? B[3] : A[3] }; };
// Betonung: kurzes Nicken auf langen Wörtern (höchstens alle 0,9 s)
export const betonungen = (woerter) => { const r = []; for (const [a, b, w] of woerter) if (w.replace(/[^a-zäöüß0-9]/gi, "").length >= 6 && b - a > 0.28 && a - (r[r.length - 1] ?? -9) > 0.9) r.push(a + 0.05); return r; };
export const nicken = (liste, t) => { let s = 0; for (const a of liste) if (t > a - 0.1 && t < a + 0.4) s += puls(t, a - 0.05); return Math.min(1, s); };

// ---------- Posen glätten ----------
// Die Einstellung wird zusätzlich kurz vor und nach t abgefragt (nur Posen, kein Bild). Aus den Werten entsteht die Antwort einer Feder:
// Aus „Arm springt von 0,3 auf 2,4“ wird ausholen, überschwingen, beruhigen – in jeder Folge, ohne dass die Szene etwas dafür tun muss.
export const DT = 1 / 30, VOR = 3, NACH = 11, N = VOR + NACH + 1;    // Abfragen t + 3/30 … t − 11/30
const gew = (f, z) => { const g = []; let s = 0; for (let i = 0; i < N; i++) { const w = i < N - 1 ? feder((i + 1) * DT, f, z) - feder(i * DT, f, z) : 1 - s; g.push(w); s += w; } return g; };
const ARM = gew(4, 0.45), KOPF = gew(3, 0.6), RUMPF = gew(2.2, 0.75);
const KANAL = { armL: ARM, armR: ARM, armLz: ARM, armRz: ARM, gL: ARM, gR: ARM, kopfNeig: KOPF, kopfDreh: KOPF, blickX: null, neig: RUMPF, kipp: RUMPF, lauf: RUMPF, renn: RUMPF };
const SCHOCK = new Set(["geschockt", "staunen", "panik", "begeistert", "schreien", "angst"]);   // große Reaktion: stärkere Stauchung (vor und nach dem Wechsel gleich)
// proben: Array (Index 0 = t + VOR·DT … N−1) von Posen; leere Plätze (Schnitt, Figur nicht da) sind schon mit dem Nachbarwert gefüllt
export const glaetten = (p, proben) => { const r = { ...p }; for (const [k, g] of Object.entries(KANAL)) { if (!g) continue; let s = 0; for (let i = 0; i < N; i++) s += g[i] * (proben[i][k] ?? 0); r[k] = s; }
  let d = null; const still = (g) => g === "reden" || g === "reden2"; for (let i = 0; i < N - 1; i++) { const a = proben[i].ges, b = proben[i + 1].ges; if (a !== b && !still(a) && !still(b)) { const x = (i - VOR) * DT + DT / 2; if (d === null || Math.abs(x) < Math.abs(d)) { d = x; r.schock = SCHOCK.has(a) || SCHOCK.has(b); } } }
  r.wechsel = d; return r; };
export const stauchen = (d, schock) => { if (d === null || d === undefined) return 0; const a = schock ? 0.075 : 0.035; return d < 0 ? -a * glatt((d + 0.1) / 0.1) : -a * (1 - feder(d, 4, 0.3)); };
