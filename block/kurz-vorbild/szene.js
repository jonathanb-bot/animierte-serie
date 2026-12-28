// 10-s-Test (Jonathan 28.12.): derselbe Look wie das TikTok-Vorbild „Schienen“ – weiße Rundköpfe mit Punktaugen, Schotter/Sand/Fels mit
// echten Texturen (Poly Haven, CC0), tiefe Kamera am Gleis, warmes Licht, weiße Wort-Untertitel in der Bildmitte. Eigene Figuren und Einstellungen,
// keine 1:1-Kopie. Ohne Ton. Kulisse: block/schienen.js.
import * as B from "../folge.js";
B.neuerLook();
await B.laden(); const { Z, E } = B.F;
const S = await import("../bausteine.js"), SC = await import("../schienen.js"), PH = await import("../polyhaven.js");
const { V, sh, kamera, Fg, Wt, THREE } = B; const { kl, stell, cut, anteil } = S; const ease = B.ease;
const Lk = await import("../look.js"); Lk.LOOK.dunst = 0.35; Lk.LOOK.dunstFarbe = "#f0c8a0";   // klare, warme Luft wie im Vorbild
const C = SC.canyonBahn(), P = C.pos, SY = SC.SCHIENE_Y, SPUR = SC.SPUR, gx = C.A.luecke(0);

// ---------- Materialien wie im Vorbild: Schotter, Sand, Fels mit Struktur ----------
const T = "../assets/polyhaven/texturen";
const kies = await PH.ladeTextur(T, "gravel_stones", "1k", { wiederholen: [0.2, 0.2], color: "#f0b890" });
const sand = await PH.ladeTextur(T, "gravelly_sand", "1k", { wiederholen: [320, 320], color: "#ffffff", vertexColors: true });
const felsN = await PH.ladeTextur(T, "worn_rock_natural_01", "1k", { wiederholen: [2.5, 2.5] });
const fels = new THREE.MeshStandardMaterial({ vertexColors: true, flatShading: false, normalMap: felsN.normalMap, normalScale: new THREE.Vector2(1.6, 1.6), roughness: 0.95 });
C.g.traverse(o => { if (!o.isMesh) return; const m = o.material; if (m?.color?.getHexString() === "9a8a78") o.material = kies; else if (o.geometry.parameters?.width === 1600) o.material = sand; else if (m?.color?.getHexString() === "6a4a30" && o.isInstancedMesh) m.color.set("#4e3a2a"); });
C.felsen.forEach(f => { f.material = fels; });

// ---------- Figuren im Vorbild-Stil: weißes Gesicht, Punktaugen, keine Bäckchen ----------
const WEISS = { haut: "#fbfaf6", punktAugen: true, ohneWangen: true, aufloesung: 1.4 };
const arb = Fg.figur({ ...WEISS, jacke: "#1f9a8a", hemd: "#1f9a8a", schal: "#c8283a", hose: "#3a3a44", frisur: "kurz", haare: "#5a3420", hut: "lokfuehrer", schuhe: "#2a2420", skala: 0.98 });
const chef = Fg.figur({ ...WEISS, koerper: "rund", hemd: "#f4f2ec", weste: "#d8a820", hose: "#2e2a30", frisur: "kurz", haare: "#2a2024", hut: "melone", haelt: "gehstock", stockFarbe: "#3a2a20", schuhe: "#1c1a1c", skala: 1.04 });

// ---------- Säge, Späne, Zug ----------
const SAEGE = S.weg((() => { const g = new THREE.Group(); const bl = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.5, 2.8).translate(0, 0.25, -1.4), new THREE.MeshStandardMaterial({ color: "#eef1f6", metalness: 0.5, roughness: 0.25 })); g.add(bl); const gr = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.95, 0.75), new THREE.MeshStandardMaterial({ color: "#7a4a2a", roughness: 0.6 })); gr.position.set(0, 0.55, 0.2); g.add(gr); g.scale.setScalar(1.15); g.traverse(o => { if (o.isMesh) o.castShadow = true; }); return g; })());
const SPAENE = (() => { const m = new THREE.InstancedMesh(new THREE.BoxGeometry(0.07, 0.07, 0.07), new THREE.MeshStandardMaterial({ color: "#e8e8ee", metalness: 0.5, roughness: 0.3 }), 50); m.frustumCulled = false; m.visible = false; Wt.scene.add(m); return m; })();
const spaene = (t, p) => { const Mx = new THREE.Matrix4(); SPAENE.visible = true; for (let i = 0; i < 50; i++) { const a = ((t * 2.4 + i / 50) % 1), vx = Math.sin(i * 2.7) * 1.2, vz = Math.cos(i * 1.9) * 0.8; Mx.makeTranslation(p.x + vx * a, p.y + 1.0 * a - 3.0 * a * a + 0.1, p.z + vz * a); SPAENE.setMatrixAt(i, Mx); } SPAENE.instanceMatrix.needsUpdate = true; };
const zug = S.weg(SC.zug({ kessel: "#2a2a30", akzent: "#8a2a2a", wagen: "#6a2a2a", gold: "#e0b040", name: "EXPRESS" }));
const legen = (m, p, ry = 0, rx = 0, rz = 0) => { m.visible = true; m.position.copy(p); m.rotation.set(rx, ry, rz, "YXZ"); return m; };

// ---------- Untertitel wie im Vorbild: weiß, schwarz umrandet, 1–3 Wörter, Bildmitte ----------
const cap = document.createElement("div"); cap.style.cssText = "position:absolute;left:30px;right:30px;top:850px;text-align:center;font:800 54px 'Inter Display',Inter,sans-serif;color:#ffffff;-webkit-text-stroke:9px #141014;paint-order:stroke fill;letter-spacing:0.5px;line-height:1.05";
document.getElementById("wrap").appendChild(cap);
const UT = [[0.15, "Jeden Tag"], [0.95, "sägte er"], [1.7, "Lücken"], [2.4, "in die Schiene."], [3.7, "Sein Chef"], [4.5, "hielt ihn"], [5.3, "für verrückt."], [6.7, "Dann kam"], [7.5, "der Juli."], [8.3, "Und die Schiene"], [9.1, "nebenan …"]];
const untertitel = (t) => { let w = ""; for (const [a, s] of UT) if (t >= a) w = s; cap.textContent = t < UT[0][0] ? "" : w; const k = UT.filter(([a]) => t >= a).pop(); const pop = k ? ease(kl((t - k[0]) / 0.1)) : 1; cap.style.transform = `scale(${0.86 + 0.14 * pop})`; };

// =================== EINSTELLUNGEN ===================
// 0 Tief am Gleis: der Gleisbauer sägt eine Lücke in die Schiene
sh(E[0], (t, q) => { S.tag(); Lk.LOOK.dunst = 0.35; B.sonne(0.35, 0.55); C.hitze(0); const sw = Math.sin(t * 10.5), sz = SPUR - 2.0 + 0.45 * sw;
  legen(SAEGE, P(gx, SY - 0.12, sz), Math.PI); spaene(t, P(gx, SY + 0.05, SPUR + 0.3));
  stell(arb, P(gx + 1.3, 0.98, 0.0), 0.3, { ges: "anstrengung", neig: 0.25, zielR: P(gx + 0.05, SY + 1.1, sz - 0.3), handR: "faust", armL: 0.4, blickX: -0.6, blickY: 0.6 });
  kamera.fahrt(q, P(gx - 3.4, 2.9, 12.0), P(gx - 2.8, 2.6, 10.6), P(gx + 0.6, 2.4, 1.6), P(gx + 0.6, 2.3, 1.6), 50); });
// 1 Der Chef steht auf dem Gleis und schaut skeptisch · Kamera tief, leicht von unten
sh(E[1], (t, q) => { cut(t, Z[1]); S.tag(); Lk.LOOK.dunst = 0.35; B.sonne(0.35, 0.55); C.hitze(0); const tw = Z[1] + 1.4;
  legen(SAEGE, P(gx + 1.2, 0.95, SPUR + 3.2), 1.2, 0, Math.PI / 2); SAEGE.visible = false;
  stell(chef, P(gx - 3.5, 0.98, 0.3), 0.2, t < tw ? { ges: "skeptisch", armL: 0.25, blickX: 0.6 } : { ges: "genervt", armL: 0.9, zielL: "huefte", blickX: 0.7, kopfNeig: 0.12 });
  stell(arb, P(gx - 0.4, 0.98, 1.0), -0.4, { ges: "cool", armL: 0.3, armR: 0.3, blickX: -0.6 });
  kamera.fahrt(q, P(gx - 11.0, 1.6, 7.6), P(gx - 9.6, 1.7, 6.8), P(gx - 3.2, 4.0, 0.5), P(gx - 3.3, 4.2, 0.5), 50); });
// 2 Abend, große Hitze: die lückenlose Schiene nebenan biegt sich wie eine Schlange · in der Ferne die Lampe des Zuges
sh(B.F.DAUER + 1, (t, q) => { cut(t, Z[2]); S.abend(); Lk.LOOK.dunst = 0.18; B.sonne(1.3, 0.2); const XK = C.B.XK, u = anteil(t, Z[2], B.F.DAUER);
  C.hitze(0.2, 0.55 + 0.45 * kl(u * 1.6)); C.B.knick(ease(anteil(t, Z[2] + 1.2, Z[2] + 3.0)));
  zug.visible = true; zug.position.copy(P(XK + 120 - 18 * u, SY, -30)); zug.rotation.y = Math.PI; zug.userData.raeder(-18 * u); zug.userData.rauch(t, 1, 0.6);
  kamera.fahrt(q, P(XK - 34, 6.5, -27.6), P(XK - 30, 6.0, -27.8), P(XK + 6, 1.6, -30), P(XK + 6, 1.6, -30), 46); });

B.start({ eigeneAutos: true, untertitel: false, nach: (t) => { S.nach(); untertitel(t); }, grund: (t) => { S.grund(t); Wt.boden.visible = false; zug.visible = false; SAEGE.visible = false; SPAENE.visible = false; zug.rotation.y = 0; C.B.knick(0); } });
