// Nachbau 1:1 OHNE Stimme (Jonathan 24.12.): das fertige Beispiel aus dem YouTube-Tutorial -fgNFJCQZGk (11:52–12:24),
// „Was wäre, wenn jede Lüge dich kleiner macht?“ – Leo und die Lieblingstasse seiner Mitbewohnerin.
// Wie im Vorbild: hochkant, 3 Einstellungen mit stehender Kamera (Halbtotale → Froschperspektive → Halbtotale), flache 2D-Strichfiguren
// mit weißem Kopf und Punktaugen, moderne Küche mit braunen Fliesen und Fensterlicht von links, Schrumpfen als schneller Stauch-Streck-Ruck
// (unter 0,5 s, ohne Rauch), Untertitel 1–3 Wörter in Großbuchstaben (weiß, aktuelles Wort größer), leichte Musik + Geräusche. Keine Stimme.
import * as B from "../folge.js";
B.neuerLook({ haut: 1.0 });   // haut = Weißanteil 1 → weiße Köpfe wie im Vorbild (sonst natürliche Hauttöne)
await B.laden(); const { Z, E, DAUER } = B.F;
const S = await import("../bausteine.js");
const { V, sh, kamera, Fg, Wt, THREE } = B; const { std, box, kug, zyl, kl, stell, anteil } = S; const ease = B.ease, eio = B.easeIO;
const wz = S.wortzeit({});

// =================== KÜCHE (modern, warm: braune Fliesen, helle beige Schränke, Fenster mit Tageslicht links hinten) ===================
const R0 = V(12000, 0, 12000), RP = (x, y, z) => V(R0.x + x, y, R0.z + z), KR = { pos: RP, H: 6.6 };
const KG = new THREE.Group(); KG.position.copy(R0); Wt.scene.add(KG);
const an = (m, x, y, z, ry = 0) => { m.position.set(x, y, z); m.rotation.y = ry; KG.add(m); return m; };
const tex = (w, h, f, rep = [1, 1]) => { const c = document.createElement("canvas"); c.width = w; c.height = h; f(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); t.anisotropy = 8; return t; };
const WAND = std({ color: "#efe6d8", roughness: 0.92 }), BEIGE = std({ color: "#e8dbc0", roughness: 0.62 }), PLATTE = std({ color: "#f1ede6", roughness: 0.3 }),
  CHROM = std({ color: "#d6dadf", metalness: 0.8, roughness: 0.22 }), DUNKEL = std({ color: "#3a3a3f", metalness: 0.5, roughness: 0.4 }), WEISS = std({ color: "#f8f6f2", roughness: 0.5 });
// Boden: braune Fliesen mit hellen Fugen
const FLIESEN = tex(1024, 1024, (x, w) => { x.fillStyle = "#c9b291"; x.fillRect(0, 0, w, w); const n = 4, s = w / n;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const v = ((i * 7 + j * 13) % 5) / 5, g = x.createLinearGradient(i * s, j * s, (i + 1) * s, (j + 1) * s); g.addColorStop(0, `hsl(25, 40%, ${36 + v * 6}%)`); g.addColorStop(1, `hsl(22, 42%, ${30 + v * 5}%)`); x.fillStyle = g; x.fillRect(i * s + 5, j * s + 5, s - 10, s - 10); } }, [3.6, 3.1]);
an(new THREE.Mesh(new THREE.PlaneGeometry(14, 12).rotateX(-Math.PI / 2), std({ map: FLIESEN, roughness: 0.38, metalness: 0.03 })), 0, 0.004, 0.6);
an(new THREE.Mesh(new THREE.PlaneGeometry(14, 12).rotateX(Math.PI / 2), WEISS), 0, 6.6, 0.6);   // Decke
// Rückwand mit Fensteröffnung (x −3,5 … −0,9, y 3,0 … 5,6), Seitenwände
const BZ = -4.85, FX0 = -3.5, FX1 = -0.9, FY0 = 3.0, FY1 = 5.6;
an(box(7 + FX0, 6.6, 0.25, WAND), (-7 + FX0) / 2, 3.3, BZ); an(box(7 - FX1, 6.6, 0.25, WAND), (7 + FX1) / 2, 3.3, BZ);
an(box(FX1 - FX0, FY0, 0.25, WAND), (FX0 + FX1) / 2, FY0 / 2, BZ); an(box(FX1 - FX0, 6.6 - FY1, 0.25, WAND), (FX0 + FX1) / 2, (6.6 + FY1) / 2, BZ);
an(box(0.25, 6.6, 12, WAND), -7, 3.3, 0.6); an(box(0.25, 6.6, 12, WAND), 7, 3.3, 0.6);
// Fenster: weißer Rahmen, Sprosse, Fensterbank, draußen Himmel + Garten (leuchtende Fläche)
for (const [w, h, x, y] of [[FX1 - FX0 + 0.24, 0.14, (FX0 + FX1) / 2, FY1 + 0.05], [FX1 - FX0 + 0.24, 0.14, (FX0 + FX1) / 2, FY0 - 0.05], [0.14, FY1 - FY0, FX0 - 0.05, (FY0 + FY1) / 2], [0.14, FY1 - FY0, FX1 + 0.05, (FY0 + FY1) / 2], [0.09, FY1 - FY0, (FX0 + FX1) / 2, (FY0 + FY1) / 2]]) an(box(w, h, 0.18, WEISS), x, y, BZ + 0.02);
an(box(FX1 - FX0 + 0.5, 0.1, 0.42, WEISS), (FX0 + FX1) / 2, FY0 - 0.04, BZ + 0.24);
const DRAUSSEN = tex(1024, 768, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#a9d3f2"); g.addColorStop(0.55, "#e6f3fb"); g.addColorStop(1, "#f7fbf2"); x.fillStyle = g; x.fillRect(0, 0, w, h);
  const r = x.createRadialGradient(w * 0.25, h * 0.25, 10, w * 0.25, h * 0.25, 360); r.addColorStop(0, "rgba(255,250,225,0.95)"); r.addColorStop(1, "rgba(255,250,225,0)"); x.fillStyle = r; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 26; i++) { x.fillStyle = `hsl(${105 + (i * 17) % 30}, ${35 + (i * 7) % 20}%, ${42 + (i * 11) % 16}%)`; x.beginPath(); x.ellipse((i * 97) % w, h * 0.72 + ((i * 53) % 90), 120 + (i * 29) % 90, 90 + (i * 31) % 70, 0, 0, 7); x.fill(); }
  x.fillStyle = "#7aa860"; x.fillRect(0, h * 0.86, w, h * 0.14); });
an(new THREE.Mesh(new THREE.PlaneGeometry(9, 6.75), new THREE.MeshBasicMaterial({ map: DRAUSSEN })), (FX0 + FX1) / 2 - 0.5, 4.1, BZ - 2.4);
// Unterschränke mit Fugen und Griffen, Sockel, Arbeitsplatte, Spüle unter dem Fenster, Kochfeld
const UX0 = -6.9, UX1 = 2.95, UZ = -3.85;
an(box(UX1 - UX0, 2.3, 1.85, BEIGE), (UX0 + UX1) / 2, 1.3, UZ); an(box(UX1 - UX0 - 0.1, 0.15, 1.7, std({ color: "#6a5848", roughness: 0.7 })), (UX0 + UX1) / 2, 0.075, UZ - 0.06);
for (let x0 = UX0 + 1.65; x0 < UX1 - 0.2; x0 += 1.65) an(box(0.025, 2.2, 0.02, std({ color: "#b8a888" })), x0, 1.3, UZ + 0.935);
for (let x0 = UX0 + 0.82; x0 < UX1; x0 += 1.65) an(box(0.5, 0.06, 0.07, DUNKEL), x0, 2.22, UZ + 0.97);
an(box(UX1 - UX0 + 0.12, 0.14, 2.02, PLATTE), (UX0 + UX1) / 2, 2.52, UZ + 0.06);
an(box(1.75, 0.03, 1.05, std({ color: "#8e959d", metalness: 0.7, roughness: 0.3 })), -2.2, 2.6, -3.7);
an(zyl(0.06, 0.07, 0.8, CHROM, 14), -2.2, 2.98, -4.42); an(box(0.07, 0.07, 0.62, CHROM), -2.2, 3.36, -4.15);
an(box(1.8, 0.03, 1.2, std({ color: "#141418", roughness: 0.15, metalness: 0.2 })), 1.05, 2.6, -3.7);
for (const [x, z] of [[0.62, -3.42], [1.48, -3.42], [0.62, -4.0], [1.48, -4.0]]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.014, 6, 28).rotateX(Math.PI / 2), std({ color: "#5a5a62" })); an(r, x, 2.62, z); }
// Fliesenspiegel (weiße Riemchen) zwischen Arbeitsplatte und Oberschränken
const RIEMCHEN = tex(512, 256, (x, w, h) => { x.fillStyle = "#d8d4cc"; x.fillRect(0, 0, w, h); for (let j = 0; j < 4; j++) for (let i = -1; i < 4; i++) { x.fillStyle = "#faf8f4"; x.fillRect(i * 128 + (j % 2) * 64 + 3, j * 64 + 3, 122, 58); } }, [4, 2]);
an(new THREE.Mesh(new THREE.PlaneGeometry(UX1 - FX1, 1.65), std({ map: RIEMCHEN, roughness: 0.25 })), (FX1 + UX1) / 2, 3.42, BZ + 0.13);
// Oberschränke rechts vom Fenster, Dunstabzug über dem Kochfeld
an(box(UX1 - FX1 - 0.25, 1.7, 1.0, BEIGE), (FX1 + 0.25 + UX1) / 2, 5.1, BZ + 0.6);
for (let x0 = FX1 + 0.25 + 1.2; x0 < UX1 - 0.3; x0 += 1.2) an(box(0.025, 1.6, 0.02, std({ color: "#b8a888" })), x0, 5.1, BZ + 1.11);
for (let x0 = FX1 + 0.25 + 0.6; x0 < UX1; x0 += 1.2) an(box(0.4, 0.06, 0.07, DUNKEL), x0, 4.34, BZ + 1.14);
// Kühlschrank (Edelstahl) rechts
an(box(1.95, 5.5, 1.9, std({ color: "#c6cad0", metalness: 0.55, roughness: 0.3 })), 4.05, 2.75, -3.8); an(box(1.9, 0.03, 0.02, DUNKEL), 4.05, 3.6, -2.84);
an(box(0.07, 1.1, 0.1, CHROM), 3.25, 4.5, -2.8); an(box(0.07, 1.4, 0.1, CHROM), 3.25, 2.5, -2.8);
// Kleinkram: Wasserkocher, Brett mit Zitrone, Basilikum auf der Fensterbank, Hängelampe
const KOCHER = new THREE.Group(); { const k = zyl(0.3, 0.34, 0.62, std({ color: "#f4f2ee", roughness: 0.3 }), 24); k.position.y = 0.31; KOCHER.add(k); const d = zyl(0.18, 0.28, 0.1, std({ color: "#2a2a2e" }), 24); d.position.y = 0.66; KOCHER.add(d); const g = box(0.08, 0.42, 0.14, std({ color: "#2a2a2e" })); g.position.set(0.36, 0.36, 0); KOCHER.add(g); } an(KOCHER, 2.3, 2.59, -4.0, 0.5);
an(box(1.1, 0.06, 0.7, std({ color: "#c89058", roughness: 0.6 })), -0.45, 2.62, -3.55, 0.15); an(kug(0.13, std({ color: "#f4d23a", roughness: 0.45 })), -0.3, 2.77, -3.5);
{ const t = zyl(0.2, 0.15, 0.35, std({ color: "#c8643a", roughness: 0.7 }), 18); an(t, -2.9, 3.13, BZ + 0.22); for (let i = 0; i < 7; i++) { const b = kug(0.13, std({ color: i % 2 ? "#3f8a3a" : "#5aa64a", roughness: 0.6 })); b.scale.set(1, 0.7, 1); an(b, -2.9 + 0.13 * Math.cos(i * 0.9), 3.42 + 0.06 * (i % 3), BZ + 0.22 + 0.13 * Math.sin(i * 0.9)); } }
{ an(zyl(0.012, 0.012, 1.1, DUNKEL, 6), 0.2, 6.05, -0.6); const sch = new THREE.Mesh(new THREE.ConeGeometry(0.42, 0.45, 28, 1, true), std({ color: "#2f4a3e", roughness: 0.5, side: THREE.DoubleSide })); an(sch, 0.2, 5.32, -0.6); an(kug(0.13, new THREE.MeshBasicMaterial({ color: "#fff1cf" })), 0.2, 5.12, -0.6); }
// Sonnenlicht durch das Fenster (warm, mit Schatten des Fensterkreuzes)
const SONNE = new THREE.SpotLight("#ffe2b8", 0, 0, 0.5, 0.65, 0); SONNE.position.copy(RP(-3.6, 9.5, -13)); SONNE.target.position.copy(RP(-0.4, 0, 1.2)); SONNE.castShadow = true; SONNE.shadow.mapSize.set(1024, 1024); SONNE.shadow.bias = -0.0006; SONNE.shadow.normalBias = 0.03; Wt.scene.add(SONNE, SONNE.target);
const kueche = () => { S.innen(KR, 16, "#ffe9cc", 8); SONNE.intensity = 4.5; };

// =================== FIGUREN (wie im Vorbild: weißer Kopf, Punktaugen, Strich-Arme/-Beine) ===================
const f_ = (o) => Fg.figur({ aufloesung: 1.45, ...o });
const leo = f_({ hemd: "#d6322b", kurzeHose: true, hose: "#2d5ca6", schuhe: "#29292f", haare: "#17171b", frisur: "strubbel", punktAugen: true, skala: 1.0 });   // rotes T-Shirt, blaue Shorts
const mitb = f_({ hemd: "#f2c21a", kleid: "#5c3b2a", rock: true, haare: "#17171b", frisur: "bob", schuhe: "#29292f", punktAugen: true, skala: 0.96 });   // gelbes Oberteil, brauner Rock, Bob
const BASIS = leo.scale.x;
const P_LEO = RP(-1.1, 0, -0.5), P_MB0 = RP(1.6, 0, -1.4), P_MB1 = RP(0.45, 0, -1.25), P_BRUCH = RP(-0.5, 0, 0.2);

// =================== TASSE (blau, innen weiß, mit Kaffee) und Scherben ===================
const BLAU = std({ color: "#2e6bd3", roughness: 0.26, metalness: 0.04 }), INNEN = std({ color: "#f6f3ee", roughness: 0.3, side: THREE.BackSide });
const TR = 0.21, TH = 0.48;
const TASSE = S.weg((() => { const g = new THREE.Group(); const k = zyl(TR, TR * 0.9, TH, BLAU, 32); k.position.y = TH / 2; g.add(k); const i = zyl(TR * 0.9, TR * 0.82, TH * 0.95, INNEN, 32); i.position.y = TH / 2 + 0.02; g.add(i);
  const kf = new THREE.Mesh(new THREE.CircleGeometry(TR * 0.88, 28).rotateX(-Math.PI / 2), std({ color: "#4a2a16", roughness: 0.15 })); kf.position.y = TH * 0.82; g.add(kf);
  const h = new THREE.Mesh(new THREE.TorusGeometry(0.11, 0.032, 10, 22, Math.PI * 1.15), BLAU); h.rotation.z = -Math.PI / 2 - 0.07; h.position.set(TR + 0.02, TH * 0.52, 0); g.add(h); return g; })());
// Scherben: gebogene Wandstücke (außen blau, innen weiß), Henkel, Boden, Splitter
const scherbe = (a0, da, h) => { const g = new THREE.Group(); const geo = new THREE.CylinderGeometry(TR, TR * 0.94, h, 10, 1, true, a0, da); const o = new THREE.Mesh(geo, std({ color: "#2e6bd3", roughness: 0.26, side: THREE.FrontSide })); const i = new THREE.Mesh(geo, INNEN); g.add(o, i); return g; };
const SCHERBEN = [[0.0, 1.5, 0.44, [0.38, 0.02, 0.22], [1.45, 0.3, 0.1]], [1.7, 1.3, 0.36, [-0.32, 0.02, 0.18], [1.5, -0.8, 0.4]], [3.2, 1.6, 0.4, [0.1, 0.02, -0.3], [1.35, 1.9, -0.2]], [4.9, 1.2, 0.3, [-0.18, 0.02, 0.48], [1.55, 2.6, 0.3]]]
  .map(([a0, da, h, p, r]) => { const m = S.weg(scherbe(a0, da, h)); m.userData = { p: V(...p), r }; return m; });
const HENKEL = S.weg(new THREE.Mesh(new THREE.TorusGeometry(0.11, 0.032, 10, 22, Math.PI * 1.15), BLAU)); HENKEL.userData = { p: V(0.58, 0.035, -0.12), r: [Math.PI / 2, 0.6, 0] };
const BODEN = S.weg(zyl(TR * 0.9, TR * 0.9, 0.05, BLAU, 24)); BODEN.userData = { p: V(-0.05, 0.03, 0.05), r: [0, 0, 0.12] };
const SPLITTER = Array.from({ length: 7 }, (_, i) => { const m = S.weg(box(0.07 + 0.03 * (i % 3), 0.03, 0.05, std({ color: i % 2 ? "#2e6bd3" : "#f6f3ee", roughness: 0.3 }))); m.userData = { p: V(0.7 * Math.cos(i * 1.9), 0.02, 0.5 * Math.sin(i * 1.9) + 0.1), r: [0, i * 0.9, 0] }; return m; });
const PFUETZE = S.weg(new THREE.Mesh(new THREE.CircleGeometry(0.5, 40).rotateX(-Math.PI / 2), std({ color: "#3e2414", roughness: 0.08, metalness: 0.1 })));
const TEILE = [TASSE, ...SCHERBEN, HENKEL, BODEN, ...SPLITTER, PFUETZE];
const legen = (m, p, rx = 0, ry = 0, rz = 0) => { m.visible = true; m.position.copy(p); m.rotation.set(rx, ry, rz); return m; };

// =================== ZEITEN ===================
const tFall = wz("zerbrach", 1, 0.3) - 0.05, tBruch = tFall + 0.36;
const tS1 = wz("sofort", 2, 0.6) + 0.05, tS2 = wz("kleiner", 3, 0.85), tS3 = wz("kleiner", 4, 0.85), tG = wz("normal", 8, 0.65), tB = wz("leider", 9, 0.1);
const C1 = Z[4] - 0.15, C2 = Z[7] - 0.15;   // die zwei Schnitte
// Größe: Stauch-Streck-Ruck unter 0,5 s (Vorbild: „schlagartig, Squash-and-Stretch“)
const WECHSEL = [[tS1, 1, 0.5], [tS2, 0.5, 0.25], [tS3, 0.25, 0.11], [tG, 0.11, 1]];
const groesse = (t) => { let k = 1, sx = 1, sy = 1; for (const [te, a, b] of WECHSEL) { if (t < te) break; const u = (t - te) / 0.42; if (u >= 1) { k = b; sx = sy = 1; continue; }
  k = a + (b - a) * ease(u); const w = Math.sin(Math.PI * Math.min(1, u * 1.15)) * (1 - u); if (b < a) { sx = 1 + 0.34 * w; sy = 1 - 0.3 * w; } else { sx = 1 - 0.24 * w; sy = 1 + 0.32 * w; } } return [k * sx, k * sy, k]; };
const leoGroesse = (t) => { const [x, y, z] = groesse(t); leo.scale.set(BASIS * x, BASIS * y, BASIS * z); };
// „Ich war's nicht“: beide Handflächen vor der Brust (mit Leos aktueller Größe), nicht seitlich in sie hinein
const abwehr = (t) => { const k = groesse(t)[2]; return { zielL: P_LEO.clone().add(V(-0.5 * k, 3.0 * k, 0.5 * k)), zielR: P_LEO.clone().add(V(0.5 * k, 3.0 * k, 0.5 * k)), armL: 1.2, armR: 1.2, handL: "offen", handR: "offen" }; };
const schluck = (t) => ease(kl((t - 0.75) / 0.35)) * (1 - ease(kl((t - 2.4) / 0.35)));
const schuetteln = (t, a, b) => (t > a && t < b ? 0.42 * Math.sin((t - a) * 17) * Math.sin(Math.PI * kl((t - a) / (b - a))) : 0);   // Kopfschütteln = Lügen

// =================== TASSE UND SCHERBEN STELLEN ===================
const tasseUndScherben = (t) => {
  if (t < tFall) { const h = Fg.handPos(leo, true); legen(TASSE, h.clone().add(V(0.08, -0.22, 0.12)), 0, -0.4, 0.55 * schluck(t)); return; }
  if (t < tBruch) { const u = (t - tFall) / (tBruch - tFall), p0 = Fg.handPos(leo, true).clone().add(V(0.08, -0.22, 0.12)), p1 = P_BRUCH.clone().add(V(0, 0.02, 0)); legen(TASSE, p0.clone().lerp(p1, u).add(V(0.1 * u, -0.0 * u * u, 0)).setY(p0.y + (p1.y - p0.y) * u * u), 0.3 * u, 0, -2.2 * u); return; }
  const u = ease(kl((t - tBruch) / 0.2)), hop = (k) => 0.18 * Math.sin(Math.PI * kl((t - tBruch) / 0.22)) * (0.5 + 0.5 * ((k * 7) % 3) / 2);
  [...SCHERBEN, HENKEL, BODEN, ...SPLITTER].forEach((m, k) => { const d = m.userData; legen(m, P_BRUCH.clone().add(d.p.clone().multiplyScalar(0.25 + 0.75 * u)).add(V(0, hop(k), 0)), d.r[0], d.r[1], d.r[2]); });
  const pf = ease(kl((t - tBruch) / 0.5)); legen(PFUETZE, P_BRUCH.clone().add(V(0.05, 0.008, 0.05))); PFUETZE.scale.set(0.2 + 1.05 * pf, 1, 0.2 + 0.75 * pf);
  if (t > tB + 0.9) { const s = SCHERBEN[0], h = Fg.handPos(leo, true); legen(s, h.clone().add(V(0.05, -0.12, 0.1)), 0.4, 0.3, 0.2); }   // Leo hebt eine Scherbe auf
};

// =================== UNTERTITEL wie im Vorbild: 1–3 Wörter, Großbuchstaben, weiß mit Kontur, aktuelles Wort gelb und größer ===================
const CAP = document.createElement("div");
CAP.style.cssText = "position:absolute;left:22px;right:22px;top:870px;text-align:center;font:900 62px 'Inter Display','Inter',sans-serif;color:#fff;-webkit-text-stroke:11px #0a0a0a;paint-order:stroke fill;text-transform:uppercase;line-height:1.08;letter-spacing:0.4px;text-shadow:0 7px 0 rgba(0,0,0,.42)";
document.getElementById("wrap").appendChild(CAP);
const MESS = document.createElement("canvas").getContext("2d"); MESS.font = "900 62px 'Inter Display', Inter, sans-serif";
const GRUPPEN = []; B.F.plan.zeilen.forEach(z => { let g = []; z.woerter.forEach((w, k) => { const zeichen = g.reduce((s, q) => s + q[2].length + 1, 0) + w[2].length; if (g.length && (g.length >= 3 || zeichen > 14)) { GRUPPEN.push(g); g = []; } g.push(w); if (/[.,!?…]$/.test(w[2]) || k === z.woerter.length - 1) { GRUPPEN.push(g); g = []; } }); });
const untertitel = (t) => { const g = GRUPPEN.find(q => t >= q[0][0] - 0.04 && t < q[q.length - 1][1] + 0.1); if (!g) { CAP.innerHTML = ""; return; }
  const breit = Math.max(...g.map(w => MESS.measureText(w[2].toUpperCase()).width)), gr = Math.min(62, Math.floor(62 * 600 / breit)); CAP.style.fontSize = gr + "px";
  let ak = 0; g.forEach((w, k) => { if (t >= w[0] - 0.03) ak = k; });   // genau ein aktives Wort
  CAP.innerHTML = g.map((w, k) => { const an_ = k === ak, pop = an_ ? 1.1 + 0.1 * Math.max(0, 1 - (t - w[0]) / 0.12) : 1; return `<span style="display:inline-block;margin:0 16px;color:${an_ ? "#ffe53a" : "#ffffff"};transform:scale(${pop.toFixed(3)})">${w[2].replace(/[„“"]/g, "")}</span>`; }).join(" "); };

// =================== EINSTELLUNGEN ===================
const KAM_A = [RP(0.1, 3.55, 7.3), RP(0.05, 2.72, -1.2), 56];
// 1) Halbtotale (0 s – C1): Leo trinkt aus IHRER Tasse, sie fällt, zerspringt; er lügt zweimal und schrumpft zweimal
sh(C1, (t, q) => { kueche();
  const vorBruch = t < tBruch, ss = schuetteln(t, Z[2] + 0.2, tS1 - 0.08) + schuetteln(t, Z[3] + 0.15, tS2 - 0.08);
  let pl;
  if (t < tFall) { const sc = schluck(t), basis = { ges: "froh", armR: 1.3, handR: "faust", zielL: "huefte", armL: 0.6 };   // Hand gleitet zwischen Brust und Mund (Zielpunkte aus der Figur selbst)
    stell(leo, P_LEO, 0.15, { ...basis, zielR: "brust" }); const hB = Fg.handPos(leo, true).clone(); stell(leo, P_LEO, 0.15, { ...basis, zielR: "mund" }); const hM = Fg.handPos(leo, true).clone();
    pl = { ...basis, ges: sc > 0.5 ? "zwinkern" : "froh", zielR: sc <= 0.001 ? "brust" : sc >= 0.97 ? "mund" : hB.lerp(hM, sc) }; }
  else if (t < tBruch) pl = { ges: "geschockt", zielR: "brust", armR: 1.3, handR: "offen", armL: 0.6, handL: "offen" };   // Hand bleibt, wo die Tasse war
  else if (t < Z[2] + 0.1) pl = { ges: "geschockt", zielL: "wange", zielR: "wange", armL: 1.4, armR: 1.4, handL: "offen", handR: "offen", blickY: 0.8 };
  else if (t < tS1) pl = { ges: "nervoes", seite: ss, ...abwehr(t) };
  else if (t < Z[3]) pl = { ges: "geschockt", armL: 1.2, armR: 1.2, handL: "offen", handR: "offen", blickY: 0.7 };
  else if (t < tS2) pl = { ges: "nervoes", seite: ss, ...abwehr(t), blickY: -0.4 };
  else pl = { ges: "panik", zielL: "wange", zielR: "wange", armL: 1.4, armR: 1.4, handL: "offen", handR: "offen", blickY: -0.6 };
  stell(leo, P_LEO, 0.15, pl); leoGroesse(t); tasseUndScherben(t);
  const geh = eio(anteil(t, Z[3] + 0.1, Z[3] + 1.2)), pm = P_MB0.clone().lerp(P_MB1, geh); let pm_;
  if (t < tBruch + 0.05) pm_ = { ges: "froh", zielL: "huefte", zielR: "huefte", armL: 0.6, armR: 0.6 };
  else if (t < tBruch + 0.75) pm_ = { ges: "geschockt", zielL: "wange", zielR: "wange", armL: 1.4, armR: 1.4 };
  else if (t < tS1 + 0.05) pm_ = { ges: "wuetend", symbol: t < Z[2] ? "wut" : undefined, armR: 1.0, handR: "zeigen", zielR: P_BRUCH.clone().add(V(0.9, 1.9, 0.2)), zielL: "huefte", armL: 0.6 };
  else if (t < tS1 + 0.8) pm_ = { ges: "geschockt", zielL: "wange", zielR: "wange", armL: 1.4, armR: 1.4, blickY: 0.6 };
  else pm_ = { ges: t < tS2 ? "skeptisch" : "verwirrt", zielL: "huefte", zielR: "huefte", armL: 0.6, armR: 0.6, blickY: 0.8, neig: 0.12 * geh, symbol: t > tS2 + 0.3 ? "?" : undefined };
  stell(mitb, pm, -0.35, pm_);
  kamera.fahrt(0, KAM_A[0], KAM_A[0], KAM_A[1], KAM_A[1], KAM_A[2]); });
// 2) Froschperspektive (C1 – C2): Leo winzig neben den Scherben, sie ragt über ihm auf und schaut herunter
sh(C2, (t, q) => { S.cut(t, C1); kueche();
  let pl;
  if (t < tS3) pl = { ges: "frech", armR: 2.0, handR: "zeigen", armL: 0.5, seite: -0.2, blickX: -0.6 };
  else if (t < Z[5]) pl = { ges: "geschockt", armL: 1.3, armR: 1.3, handL: "offen", handR: "offen", blickY: -0.5 };
  else if (t < Z[6]) pl = { ges: "staunen", armL: 1.0, armR: 0.6, handL: "offen", blickX: 0.7, blickY: -0.4 };
  else pl = { ges: "schwitzen", zielL: "mund", armL: 1.5, handL: "offen", armR: 0.5, blickY: -0.7 };
  stell(leo, P_LEO, 0.3, pl); leoGroesse(t); tasseUndScherben(t);
  stell(mitb, P_MB1, -0.25, { ges: t < tS3 ? "wuetend" : t < Z[5] + 0.4 ? "verwirrt" : "skeptisch", zielL: "huefte", zielR: "huefte", armL: 0.6, armR: 0.6, blickY: 1.0, neig: 0.14, symbol: t > tS3 + 0.2 && t < Z[5] + 0.4 ? "?" : undefined });
  const C = RP(-0.35, 0.26, 2.7), Zi = RP(-0.55, 2.05, -1.2); kamera.fahrt(eio(anteil(t, Z[6], E[6] + 0.3)) * 0.4, C, RP(-0.55, 0.26, 1.9), Zi, RP(-0.75, 1.85, -1.2), 70); });
// 3) Halbtotale (C2 – Ende): er gibt es zu, wird wieder groß, bückt sich nach den Scherben – die Tasse bleibt kaputt
sh(DAUER + 5, (t, q) => { S.cut(t, C2); kueche();
  let pl;
  if (t < tG) pl = { ges: t < Z[8] ? "traurig" : "peinlich", zielR: "brust", armR: 1.2, handR: "offen", armL: 0.4, nick: t < Z[8] ? 0.55 * Math.max(0, Math.sin((t - Z[7]) * 7)) : 0 };
  else if (t < tB) pl = { ges: "staunen", zielL: "brust", zielR: "brust", armL: 1.2, armR: 1.2, handL: "offen", handR: "offen" };
  else pl = { ges: "peinlich", neig: 0.34 * ease(anteil(t, tB, tB + 0.7)), armR: 0.6, handR: "faust", zielR: t > tB + 0.3 ? P_BRUCH.clone().add(V(0.25, 0.75, 0.2)) : undefined, armL: 0.5, blickY: 0.9 };
  stell(leo, P_LEO, 0.15, pl); leoGroesse(t); tasseUndScherben(t);
  stell(mitb, P_MB1, -0.3, { ges: t < tG ? "skeptisch" : t < tB ? "geschockt" : "genervt", zielL: "huefte", zielR: "huefte", armL: 0.6, armR: 0.6, blickY: t < tG ? 0.8 : 0.3 });
  kamera.fahrt(0, RP(-0.6, 3.0, 5.0), RP(-0.6, 3.0, 5.0), RP(-0.6, 2.62, -1.0), RP(-0.6, 2.62, -1.0), 60); });

let T_ = 0;
B.start({ untertitel: false, nach: () => { S.nach(); untertitel(T_); }, grund: (t) => { T_ = t; S.grund(t); SONNE.intensity = 0; TEILE.forEach(o => { o.visible = false; }); leo.scale.setScalar(BASIS); } });
