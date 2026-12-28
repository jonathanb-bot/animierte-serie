// q07 „Silvester-Los“ – Querformat lang im 3D-Stil (Lauf 26.12., erscheint Do 31.12.2026 11:00). Handlung, Saat/Ernte: zeilen.py + plan.md.
// Orte: (A) Kiosk-Platz bei Nacht, unser Pappkarton neben Kalles Kiosk (K.kiosk + O.pappkarton) · (B) Rathausplatz im BUNTDORF bei Nacht:
// Losrad (O.losrad) statt Brunnen, Rathaus mit Säulen, Leinwand und Fahnenmast im Osten, roter Teppich, Menge mit eigenen Tätigkeiten,
// Feuerwerk, Schnee · (C) Hauptstraße mit Bäckerei bis zum Ortsschild (Bus „RAUS“). Stars: Herr Stempel (Gegner), Toni Toast (Helfer).
// Leute: Reporterin (Mikrofon), Feuerwehrfrau (Drehleiter), Richterin, Kiosk-Kalle. Meme-Gag: M.trainiert (Countdown, neben dem Bus).
// Regeln: neuer Look, Figuren im Bild handeln, kein Licht-Motiv, nichts steckt ineinander (#46/#49), kein Wackeln, höchstens 8 Texttafeln.
import * as B from "../folge.js"; import * as O from "../objekte.js";
B.neuerLook();
await B.laden(); const { Z, E, DAUER } = B.F;
const { ich, papa, mama, opa } = await import("../bibliothek-2d/figuren.js"); const { STARS, LEUTE } = await import("../bibliothek-2d/stars.js");
const S = await import("../bausteine.js"), M = await import("../memes.js"), K = await import("../kulissen.js"), Rq = await import("../requisiten.js");
const { V, sh, kamera, Fg, Al, Wt, Z_, THREE, T, lerpV } = B; const { kl, stell, cut, anteil, teil, karte, kopf, std, phys, box, kug, zyl, zuf, FONT } = S;
const ease = B.ease, eio = B.easeIO, TXT = (de, en) => T({ de, en: en || de }), lerp = (a, b, u) => a + (b - a) * u;
const wz = S.wortzeit({}); const W_ = (w, i, f = 0.5) => wz(w, i, f);
const fahrt = (q, a, b, c, d, fov = 46) => kamera.fahrt(q, a, b, c, d, fov);
const legen = (m, p, ry = 0, rx = 0, rz = 0) => { m.visible = true; m.position.copy(p); m.rotation.set(rx, ry, rz, "YXZ"); return m; };
const AN = (t, i) => anteil(t, Z[i], E[i]);

// ---------- Orte ----------
const BD = Al.BUNTDORF, P = (x, z, y = 0.28) => BD.pos(x, y, z), Q = (x, y, z) => BD.pos(x, y, z);                     // Rathausplatz: Mitte (38, 0), Platte x 14…62, z −24…24
const KI = K.kiosk(), KP = KI.pos;                                                     // Kiosk-Platz, Kalles Kiosk bei KP(−6, 0, −12)
BD.g.children.filter(c => c.isGroup && ((c.position.x > 66 && c.position.x < 70) || (Math.abs(c.position.x - 20) < 0.5 && Math.abs(c.position.z - 18) < 0.5))).forEach(c => { c.visible = false; c.userData.q07weg = true; });   // Häuser hinter dem Rathaus, Baum vor dem Bus   // Häuser hinter dem Rathaus
{ const pl = BD.g.children.find(c => c.isMesh && c.geometry.parameters?.width === 48 && c.geometry.parameters?.depth === 48); if (pl) { pl.material = pl.material.clone(); pl.material.color.set("#e4e9f2"); } }
// Schnee am Platzrand (Haufen, nicht im Weg)
const SCHNEE = new THREE.Group(); BD.g.add(SCHNEE); { const m = std({ color: "#f2f5fa", roughness: 0.95 }); [[16, -22, 3], [60, -22, 2.4], [16, 22, 2.6], [60, 22, 3.2], [22, -24, 2], [52, 24, 2.2]].forEach(([x, z, r]) => { const k = kug(r, m, 20); k.scale.y = 0.35; k.position.set(x, 0.28, z); SCHNEE.add(k); }); }
// Losrad vor dem Rathaus, Vorderseite (Klappe) nach Westen zur Menge
const LR = O.losrad(); LR.rotation.y = -Math.PI / 2; LR.position.copy(P(44, -8)); Wt.scene.add(LR); const LU = LR.userData;
const LRW = (x, y, z) => LR.localToWorld(V(x, y, z));                                  // Losrad lokal → Welt (vorne = +z lokal)
LR.updateMatrixWorld(true);
const tafel = (w, h, zeichne, px = 512) => { const l = Al.leinwand(w, h, { px }); l.userData.zeichne(zeichne); return l; };
// Schild ganz oben: BEI BETRUG NEU LOSEN · Sockel: Stempels Schrift
const SCH_OBEN = tafel(5.2, 1.3, (x, w, h) => { x.fillStyle = "#fff6e0"; x.fillRect(0, 0, w, h); x.strokeStyle = "#c81a2a"; x.lineWidth = h * 0.08; x.strokeRect(6, 6, w - 12, h - 12); x.fillStyle = "#c81a2a"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.42); x.fillText(TXT("BEI BETRUG NEU LOSEN", "IF CHEATED: DRAW AGAIN"), w / 2, h * 0.53, w * 0.92); }, 1024);
SCH_OBEN.position.copy(LU.schildHoch).add(V(0, 0.75, 0.2)); LR.add(SCH_OBEN);
const SCH_SOCKEL = tafel(9.6, 1.0, (x, w, h) => { x.fillStyle = "#7a2030"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffe8a8"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = `italic 700 ${h * 0.42}px 'DejaVu Serif', serif`; x.fillText(TXT("Wer betrügt, wohnt ein Jahr im Pappkarton. Für jedes Mal. – H. Stempel", "Cheaters live in a cardboard box for a year. Every time. – H. Stempel"), w / 2, h * 0.52, w * 0.95); }, 1024);
SCH_SOCKEL.position.set(0, 0.62, 3.73); LR.add(SCH_SOCKEL);
// Zettel auf der Metallkarte: STEMPEL → ICH
const ZETTEL_TX = (wer) => (x, w, h) => { x.fillStyle = "#fff59a"; x.fillRect(0, 0, w, h); x.fillStyle = wer === "stempel" ? "#4a2a7a" : "#e8343a"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * (wer === "stempel" ? 0.4 : 0.55)); x.fillText(wer === "stempel" ? "STEMPEL" : TXT("ICH!", "ME!"), w / 2, h * 0.55, w * 0.9); };
const ZET = tafel(1.1, 0.5, ZETTEL_TX("stempel"), 256); ZET.rotation.x = -Math.PI / 2; ZET.position.set(0, 0.045, 0); LU.metall.add(ZET); let ZET_WER = "stempel";
const zettel = (wer) => { if (ZET_WER !== wer) { ZET.userData.zeichne(ZETTEL_TX(wer)); ZET_WER = wer; } };
// Rathaus (Säulen, Leinwand, Fahnenmast), Vorderseite nach Westen
const RH = O.schule({ name: TXT("RATHAUS", "CITY HALL"), banner: TXT("FROHES NEUES!", "HAPPY NEW YEAR!") }); RH.rotation.y = -Math.PI / 2; RH.position.copy(P(76, 0, 0.05)); Wt.scene.add(RH);
const RHW = (x, y, z) => RH.localToWorld(V(x, y, z));
{ const w = std({ color: "#f4f0e8", roughness: 0.5 }); for (const sx of [-8.6, -12.8, 8.6, 12.8]) { const s = zyl(0.55, 0.6, 11.4, w, 16); s.position.set(sx, 5.7, 7.9); RH.add(s); const k = box(1.5, 0.4, 1.5, w); k.position.set(sx, 11.5, 7.9); RH.add(k); }
  const g = box(34, 0.6, 2.4, w); g.position.set(0, 12.2, 7.9); RH.add(g);
  const dr = new THREE.Shape(); dr.moveTo(-17.4, 0); dr.lineTo(0, 4.2); dr.lineTo(17.4, 0); dr.closePath(); const gi = new THREE.Mesh(new THREE.ExtrudeGeometry(dr, { depth: 1.4, bevelEnabled: false }), w); gi.position.set(0, 12.5, 7.2); RH.add(gi); }
const MAST = new THREE.Group(); { const m = std({ color: "#d8dce4", metalness: 0.7, roughness: 0.35 }); const s = zyl(0.16, 0.2, 11, m, 12); s.position.y = 5.5; MAST.add(s); const k = kug(0.32, std({ color: "#e8b83a", metalness: 0.7, roughness: 0.3 })); k.position.y = 11.1; MAST.add(k);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 2.1, 8, 2), std({ color: "#e8343a", roughness: 0.8, side: THREE.DoubleSide })); fl.position.set(1.8, 9.6, 0); MAST.add(fl); MAST.userData.flagge = fl; }
MAST.position.set(0, 12.6, 0); RH.add(MAST); const MAST_OBEN = () => RHW(0, 12.6 + 10.0, 0);
// Leinwand am Rathaus: zeigt das Live-Bild der zweiten Kamera (Al.handyBlick)
const LW = new THREE.Group(); LW.scale.setScalar(1.2); { const r = box(12.6, 7.4, 0.5, std({ color: "#1c1e26", roughness: 0.5 })); LW.add(r); const s = new THREE.Mesh(new THREE.PlaneGeometry(12, 6.75), Al.HANDY.weltMat); s.position.z = 0.26; LW.add(s);
  const aus = new THREE.Mesh(new THREE.PlaneGeometry(12, 6.75), new THREE.MeshBasicMaterial({ color: "#10131c" })); aus.position.z = 0.27; LW.add(aus); LW.userData.aus = aus; }
LW.position.set(10.4, 18.4, 5.6); RH.add(LW); { const m = std({ color: "#3a3e48", roughness: 0.5 }); for (const x of [-4, 4]) { const p = box(0.4, 6.0, 0.4, m); p.position.set(x, -6.0, -0.4); LW.add(p); } }
const leinwand = (an, von, nach, fov = 30) => { LW.userData.aus.visible = !an; if (an) { Al.handyBlick(von, nach, fov); Al.videowand.visible = true; Al.videowand.position.set(0, -400, 0); } };
// Roter Teppich vom Rathaus zum Losrad (x 47 … 63, z +4)
const TEPPICH = new THREE.Mesh(new THREE.BoxGeometry(17, 0.05, 3.2), std({ color: "#c8142a", roughness: 0.85 })); TEPPICH.position.copy(P(56, 0, 0.31)); Wt.scene.add(TEPPICH); TEPPICH.visible = false;
{ const g = std({ color: "#e8b83a", metalness: 0.6, roughness: 0.35 }); for (const z of [-1.9, 1.9]) for (let x = 49; x <= 63; x += 3.5) { const p = zyl(0.12, 0.16, 1.6, g, 10); p.position.copy(P(x, z, 0.28 + 0.8)); p.userData.teppich = 1; Wt.scene.add(p); p.visible = false; } }
const teppich = (an) => { TEPPICH.visible = an; Wt.scene.children.forEach(c => { if (c.userData.teppich) c.visible = an; }); };
// Bäckerei und Ortsschild an der Hauptstraße (Bus-Flucht nach Süden, −z)
const nasen = (text, farbe, z) => { const l = tafel(3.9, 1.5, (x, w, h) => { x.fillStyle = farbe; x.fillRect(0, 0, w, h); x.fillStyle = "#ffffff"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.42); x.fillText(text, w / 2, h * 0.54, w * 0.9); }); l.material.side = THREE.DoubleSide; l.position.copy(BD.pos(-8.1, 6.4, z)); l.rotation.y = Math.PI; Wt.scene.add(l); return l; };
const BAECKER = nasen(TXT("BÄCKEREI", "BAKERY"), "#e84a6a", -96);
const ORT = new THREE.Group(); { const p = zyl(0.12, 0.12, 4.2, std({ color: "#c8ccd4", metalness: 0.6 }), 10); p.position.y = 2.1; ORT.add(p); const s = tafel(4.2, 2.2, (x, w, h) => { x.fillStyle = "#f6d21a"; x.fillRect(0, 0, w, h); x.strokeStyle = "#1c1820"; x.lineWidth = h * 0.05; x.strokeRect(h * 0.06, h * 0.06, w - h * 0.12, h - h * 0.12); x.fillStyle = "#1c1820"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.36); x.fillText("BUNTDORF", w / 2, h * 0.52, w * 0.86); }); s.position.set(0, 4.6, 0.14); ORT.add(s); }
ORT.position.copy(BD.pos(7.6, 0.3, -128)); ORT.rotation.y = 0; Wt.scene.add(ORT);   // Schild schaut nach Norden (zum Platz hin)
// Fallende Flocken
const FLOCKEN = (() => { const N = 2200, r = zuf(5), pos = new Float32Array(N * 3), basis = []; for (let i = 0; i < N; i++) basis.push([r() * 80 - 40, r() * 30, r() * 80 - 40, r() * 6]);
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); const p = new THREE.Points(geo, new THREE.PointsMaterial({ color: "#ffffff", size: 0.14, transparent: true, opacity: 0.8, depthWrite: false })); p.frustumCulled = false; Wt.scene.add(p); p.visible = false;
  p.setzen = (t, m, st = 1) => { p.visible = st > 0; const n = Math.round(N * st); for (let i = 0; i < N; i++) { const b = basis[i]; if (i >= n) { pos[i * 3 + 1] = -999; continue; } pos[i * 3] = m.x + b[0] + Math.sin(t * 0.6 + b[3]) * 0.8; pos[i * 3 + 1] = ((b[1] - t * 1.0) % 30 + 30) % 30 - 1; pos[i * 3 + 2] = m.z + b[2] + Math.cos(t * 0.5 + b[3]) * 0.8; } geo.attributes.position.needsUpdate = true; };
  return p; })();
// Feuerwerk: Bursts am Himmel, reine Funktion von t (gedämpfte Farben, kein Dauerleuchten)
const FW = (() => { const NB = 10, NP = 56, N = NB * NP, im = new THREE.InstancedMesh(new THREE.SphereGeometry(0.16, 6, 4), new THREE.MeshBasicMaterial({ color: "#ffffff", fog: false }), N); im.frustumCulled = false; Wt.scene.add(im); im.visible = false;
  const r = zuf(41), FB = ["#ffd23a", "#ff5a6a", "#6ac8ff", "#8aff9a", "#ff9a3a", "#d89aff"], bur = [], dir = []; for (let b = 0; b < NB; b++) bur.push({ dx: (r() - 0.5) * 60, dy: 22 + r() * 16, dz: (r() - 0.5) * 30, off: r() * 3, per: 2.6 + r() * 1.6, f: new THREE.Color(FB[b % 6]).multiplyScalar(1.15) });
  for (let i = 0; i < NP; i++) { const a = r() * 6.28, c = r() * 2 - 1, s = Math.sqrt(1 - c * c); dir.push(V(Math.cos(a) * s, c, Math.sin(a) * s)); }
  for (let i = 0; i < N; i++) im.setColorAt(i, bur[Math.floor(i / NP)].f); const m4 = new THREE.Matrix4();
  im.setzen = (t, mitte, st = 1, nb = NB) => { im.visible = st > 0; if (!im.visible) return; for (let b = 0; b < NB; b++) { const B_ = bur[b], u = (((t + B_.off) / B_.per) % 1 + 1) % 1;
      for (let i = 0; i < NP; i++) { const k = b * NP + i; if (b >= nb || u < 0.12) { m4.makeScale(0, 0, 0); im.setMatrixAt(k, m4); continue; } const w = (u - 0.12) / 0.88, rr = 7 * (1 - Math.pow(1 - w, 3)), d = dir[i];
        const s = (1 - w) * 1.4 * st; m4.makeScale(s, s, s).setPosition(mitte.x + B_.dx + d.x * rr, mitte.y + B_.dy + d.y * rr - 5 * w * w, mitte.z + B_.dz + d.z * rr); im.setMatrixAt(k, m4); } } im.instanceMatrix.needsUpdate = true; };
  im.instanceColor.needsUpdate = true; return im; })();

// ---------- Requisiten ----------
const PK = O.pappkarton(); PK.position.copy(KP(6.5, 0, -10.5)); PK.rotation.y = -0.35; Wt.scene.add(PK); const PKW = (x, y, z) => PK.localToWorld(V(x, y, z));
const PK2 = O.pappkarton(); PK2.visible = false; Wt.scene.add(PK2);   // Stempels Karton (Schluss)
const DOSE = PK.userData.dose; PK.updateMatrixWorld(true); Wt.scene.attach(DOSE);
const TOAST = S.weg((() => { const g = new THREE.Group(); g.add(box(0.72, 0.78, 0.12, std({ color: "#e8b868", roughness: 0.9 }))); const k = box(0.8, 0.86, 0.1, std({ color: "#a8662a", roughness: 0.9 })); k.position.z = -0.02; g.add(k); return g; })());
const toastFlug = (a, b, u, h = 3) => { const p = a.clone().lerp(b, u); p.y += h * 4 * u * (1 - u); TOAST.visible = u > 0 && u < 1.0001; TOAST.position.copy(p); TOAST.rotation.set(u * 9, u * 4, 0); };
const KETTE = S.weg((() => { const g = new THREE.Group(), gold = std({ color: "#ffd23a", metalness: 0.35, roughness: 0.35, emissive: "#8a6200", emissiveIntensity: 0.55 }); const r = new THREE.Mesh(new THREE.TorusGeometry(0.66, 0.1, 8, 28, Math.PI), gold); r.rotation.z = Math.PI; g.add(r);
  const a = new THREE.Group(); a.position.y = -0.78; a.scale.setScalar(1.35); g.add(a); a.add(box(0.62, 0.42, 0.1, std({ color: "#fff6e0", roughness: 0.5, emissive: "#5a5040", emissiveIntensity: 0.5 }))); const d = new THREE.Mesh(new THREE.ConeGeometry(0.4, 0.24, 4), gold); d.rotation.y = Math.PI / 4; d.position.y = 0.32; a.add(d); for (const x of [-0.2, 0, 0.2]) { const s = box(0.06, 0.32, 0.12, gold); s.position.set(x, -0.02, 0.02); a.add(s); } return g; })());
const kette = (f) => { f.updateMatrixWorld(true); const k = kopf(f), sk = f.scale.y; legen(KETTE, k.clone().add(V(0, -1.05 * sk, 0)).add(V(Math.sin(f.rotation.y), 0, Math.cos(f.rotation.y)).multiplyScalar(0.42 * sk)), f.rotation.y, 0.12); KETTE.scale.setScalar(sk); };
const METALL = S.weg(box(1.0, 0.66, 0.05, std({ color: "#e8ecf4", metalness: 0.45, roughness: 0.25, emissive: "#4a5060", emissiveIntensity: 0.6 }))); { const z = tafel(0.6, 0.28, ZETTEL_TX("ich"), 256); z.position.z = 0.03; METALL.add(z); }
const hand = (f, r = true) => { f.updateMatrixWorld(true); return Fg.handPos(f, r); };
const SCHULTUETE = S.weg((() => { const g = new THREE.Group(); const c = new THREE.Mesh(new THREE.ConeGeometry(0.45, 2.2, 16), std({ color: "#3a8ae8", roughness: 0.6 })); c.rotation.x = Math.PI; c.position.y = 0.4; g.add(c); const o = new THREE.Mesh(new THREE.CylinderGeometry(0.47, 0.42, 0.5, 16), std({ color: "#f2c21a", roughness: 0.8 })); o.position.y = 1.7; g.add(o); return g; })());
const KELLE = S.weg((() => { const g = new THREE.Group(); const s = zyl(0.05, 0.05, 1.2, std({ color: "#f4f4f4" }), 8); s.position.y = 0.6; g.add(s); const k = zyl(0.42, 0.42, 0.06, std({ color: "#f4f4f4" }), 24); k.rotation.x = Math.PI / 2; k.position.y = 1.4; g.add(k); const r = zyl(0.3, 0.3, 0.08, std({ color: "#e8343a" }), 24); r.rotation.x = Math.PI / 2; r.position.y = 1.4; g.add(r); return g; })());
const LAMPE = Rq.taschenlampe, KEGEL = Rq.lampenKegel;
const MONO = S.weg(new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.035, 8, 20), std({ color: "#e8b83a", metalness: 0.8, roughness: 0.3 })));
const STAPEL = S.weg((() => { const g = new THREE.Group(); for (let i = 0; i < 14; i++) { const b = box(0.9, 0.025, 1.2, std({ color: i % 4 ? "#fbf8ee" : "#f0ead8", roughness: 0.9 })); b.position.set((i % 3 - 1) * 0.02, i * 0.03, (i % 2) * 0.03); b.rotation.y = (i % 5 - 2) * 0.03; g.add(b); } return g; })());
const GESETZ = S.weg(S.blatt(1.0, 1.35, (x, w, h) => { x.fillStyle = "#fbf8ee"; x.fillRect(0, 0, w, h); x.fillStyle = "#2a2430"; x.textAlign = "center"; x.font = FONT(w * 0.085); x.fillText(TXT("GESETZ NR. 2", "LAW NO. 2"), w / 2, h * 0.12); x.font = `600 ${w * 0.05}px sans-serif`;
  [TXT("Wer zweimal hintereinander", "Whoever draws the box"), TXT("Pappkarton zieht, fährt um", "twice in a row leaves"), TXT("1 Uhr mit dem Bus aus der", "town on the 1 a.m. bus."), TXT("Stadt. Für immer.", "Forever.")].forEach((s, i) => x.fillText(s, w / 2, h * (0.24 + i * 0.07)));
  for (let i = 0; i < 6; i++) { x.fillStyle = "#c8c4bc"; x.fillRect(w * 0.12, h * (0.56 + i * 0.045), w * 0.76, h * 0.012); } x.strokeStyle = "#2a4ad8"; x.lineWidth = w * 0.012; x.beginPath(); x.moveTo(w * 0.55, h * 0.9); for (let i = 0; i < 9; i++) x.lineTo(w * (0.58 + i * 0.035), h * (0.9 + (i % 2 ? -0.04 : 0.02))); x.stroke(); }));
const RAKETEN = S.weg(new THREE.InstancedMesh(new THREE.CylinderGeometry(0.07, 0.07, 1.1, 6), std({ color: "#e8343a", roughness: 0.6 }), 160)); RAKETEN.frustumCulled = false;
const raketen = (mitte, u, t) => { RAKETEN.visible = true; const m4 = new THREE.Matrix4(), r = zuf(77); for (let i = 0; i < 160; i++) { const a = r() * 6.28, rr = Math.sqrt(r()) * 1.3, sp = r(), x = mitte.x + Math.cos(a) * rr * (1 + u * 9 * sp), z = mitte.z + Math.sin(a) * rr * (1 + u * 9 * sp), y = mitte.y + 0.55 + u * (14 + 20 * sp) + 0.3 * r();
    m4.makeRotationZ(u * (r() - 0.5) * 1.2).setPosition(x, y, z); RAKETEN.setMatrixAt(i, m4); } RAKETEN.instanceMatrix.needsUpdate = true; };
const WUNDER = S.weg(new THREE.InstancedMesh(new THREE.SphereGeometry(0.05, 4, 3), new THREE.MeshBasicMaterial({ color: new THREE.Color("#fff0b0").multiplyScalar(1.3) }), 240)); WUNDER.frustumCulled = false;
const wunderkerzen = (orte, t) => { WUNDER.visible = true; const m4 = new THREE.Matrix4(); orte.forEach((p, j) => { for (let i = 0; i < 40; i++) { const a = i * 2.39 + t * 11, rr = 0.15 + ((i * 7 + Math.floor(t * 24)) % 9) * 0.05; m4.makeScale(1, 1, 1).setPosition(p.x + Math.cos(a) * rr, p.y + Math.sin(a * 1.3) * rr, p.z + Math.sin(a) * rr); WUNDER.setMatrixAt(j * 40 + i, m4); } }); for (let k = orte.length * 40; k < 240; k++) { m4.makeScale(0, 0, 0); WUNDER.setMatrixAt(k, m4); } WUNDER.instanceMatrix.needsUpdate = true; };
// Karten, die das Losrad um Mitternacht ausspuckt (fliegen in die Menge)
const KFLUG = S.weg(new THREE.InstancedMesh(new THREE.BoxGeometry(0.6, 0.03, 0.42), std({ color: "#fbf6e8", roughness: 0.7 }), 140)); KFLUG.frustumCulled = false;
const kartenFlug = (u) => { KFLUG.visible = u > 0 && u < 1; const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), r = zuf(13), a0 = LRW(0, LU.AY + 4.6, 0);
  for (let i = 0; i < 140; i++) { const a = r() * 6.28, d = 8 + r() * 22, ziel = V(a0.x - 6 - Math.abs(Math.cos(a)) * d, 5 + r() * 2, a0.z + Math.sin(a) * d), v = kl(u * 1.3 - r() * 0.3); const p = a0.clone().lerp(ziel, v); p.y += 9 * 4 * v * (1 - v);
    e.set(v * 12 + i, v * 6, v * 9); m4.compose(p, q.setFromEuler(e), V(1, 1, 1)); KFLUG.setMatrixAt(i, m4); } KFLUG.instanceMatrix.needsUpdate = true; };

// ---------- Figuren ----------
const f_ = (o) => Fg.figur({ aufloesung: 1.15, ...o });
const stempel = f_(STARS.stempel.opt), stempelO = f_({ ...STARS.stempel.opt, extras: [] }), stempelL = f_({ ...STARS.stempel.opt, haelt: null }), toni = f_(STARS.toni.opt), kalle = f_(STARS.kalle.opt);
const reporterin = f_(LEUTE.reporterin), feuerwehrfrau = f_(LEUTE.feuerwehrfrau), richterin = f_(LEUTE.richterin);
const ICH = ich.userData.s, ichM = f_({ ...ICH, haelt: "mikrofon" }), ichS = f_({ ...ICH, haelt: null });
const papaF = f_({ ...papa.userData.s, extras: ["schutzbrille"] }), opaL = f_({ ...opa.userData.s, weste: "#ff8a1a" }), mamaK = f_({ ...mama.userData.s });
const NAM = ["postbote", "koechin", "saengerin", "trainer", "gaertner", "influencerin", "nachbarinAmira", "skater", "malerin", "chef", "verkehrskind", "ballerina"];
const LT = NAM.map(n => f_({ ...LEUTE[n], haelt: n === "influencerin" ? "handy" : null }));
const MITTE_MENGE = P(28, 2);
const menge = (t, o = {}) => { Z_.menge = { dx: MITTE_MENGE.x, dz: MITTE_MENGE.z, armeHoch: (i) => (o.jubel && i % 2 === 0 ? 1 : 0), huepf: (i) => (o.jubel ? 0.4 * Math.max(0, Math.sin(t * 5.2 + i * 1.7)) : 0),
  ohne: (x, z) => { const l = V(x, 0, z).sub(BD.pos(0, 0, 0)); return (l.x > 35 && l.z < -1 && l.z > -16) || (l.x > 44) || (Math.abs(l.z) < 2.6 && l.x > 33) || (o.bus && Math.abs(l.z - 17) < 4.2 && l.x > 14 && l.x < 50) || (o.frei && o.frei(l.x, l.z)) || (Math.abs(l.x - 30) < 2.5 && Math.abs(Math.abs(l.z) - 14) < 2) || (Math.abs(l.x - 46) < 2.5 && Math.abs(Math.abs(l.z) - 14) < 2); }, ...(o.groesse ? { groesse: o.groesse } : {}) }; };

// ---------- Licht pro Ort ----------
const platz = (t, o = {}) => { S.nacht(); BD.brunnen.visible = false; FLOCKEN.setzen(t, o.mitte ?? P(38, 0), o.schnee ?? 0.6); if (o.fw) FW.setzen(t, o.fwMitte ?? P(46, -6, 0), o.fw, o.nb); };
const kiosk = (t, o = {}) => { KI.an(t); K.licht(KI); S.nacht(); Wt.boden.visible = false; FLOCKEN.setzen(t, KP(2, 0, -6), o.schnee ?? 0.5); if (o.fw) FW.setzen(t, KP(0, 0, -40), o.fw); };
const strasse = (t, o = {}) => { S.nacht(); FLOCKEN.setzen(t, o.mitte ?? BD.pos(0, 0, -100), 0.6); };
// Bus „RAUS“ (hohl, damit man Mama hinten und Stempel am Steuer durch die Scheiben sieht). Vorne = +z, 4,4 breit, 16 lang.
const BUS = (() => { const g = new THREE.Group(), lk = phys("#6a3aa8", 0.35, 0.6), dk = std({ color: "#2a2430", roughness: 0.6 }), gl = new THREE.MeshPhysicalMaterial({ color: "#a8c8e8", roughness: 0.05, transparent: true, opacity: 0.22, depthWrite: false, side: THREE.DoubleSide }), an = (m, x, y, z) => { m.position.set(x, y, z); g.add(m); return m; };
  an(box(4.4, 0.3, 16, dk), 0, 0.85, 0); an(box(4.5, 0.5, 16.1, lk), 0, 5.45, 0);                 // Boden, Dach
  for (const sx of [-1, 1]) { an(box(0.14, 2.3, 16, lk), sx * 2.18, 1.95, 0); for (let z = -8; z <= 8.01; z += 2.665) an(box(0.16, 2.1, 0.3, lk), sx * 2.18, 4.15, z); an(box(0.05, 2.0, 15.6, gl), sx * 2.2, 4.15, 0); }
  an(box(4.4, 2.3, 0.14, lk), 0, 1.95, 7.95); an(box(4.4, 2.3, 0.14, lk), 0, 1.95, -7.95); an(box(4.2, 2.0, 0.05, gl), 0, 4.15, 7.97); an(box(4.2, 2.0, 0.05, gl), 0, 4.15, -7.97);
  for (const sx of [-1, 1]) { an(box(0.3, 2.1, 0.3, lk), sx * 2.05, 4.15, 7.9); an(box(0.3, 2.1, 0.3, lk), sx * 2.05, 4.15, -7.9); }
  for (const [x, z] of [[-2, 5.5], [2, 5.5], [-2, -5.5], [2, -5.5]]) { const r = an(zyl(1, 1, 0.8, std({ color: "#16161a", roughness: 0.7 }), 20), x, 1, z); r.rotation.z = Math.PI / 2; }
  for (const x of [-1.5, 1.5]) an(kug(0.3, new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 2.2, 1.7) }), 12), x, 1.6, 8.05);
  for (const x of [-1.5, 1.5]) an(kug(0.22, new THREE.MeshBasicMaterial({ color: new THREE.Color(1.6, 0.2, 0.2) }), 10), x, 1.6, -8.05);
  const st = Al.leinwand(3.4, 0.7, { px: 512 }); st.userData.zeichne((x, w, h) => { x.fillStyle = "#111"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffb02a"; x.font = "900 74px 'DejaVu Sans Mono', monospace"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(TXT("RAUS", "OUT"), w / 2, h / 2 + 4); }); an(st, 0, 5.0, 8.03);
  for (let i = 0; i < 4; i++) for (const sx of [-1, 1]) { if (i === 3 && sx < 0) continue; const b = an(box(1.6, 0.9, 0.9, std({ color: "#3a4a8a", roughness: 0.8 })), sx * 1.1, 1.45, -6.4 + i * 3.2); an(box(1.6, 1.4, 0.25, std({ color: "#3a4a8a", roughness: 0.8 })), sx * 1.1, 2.4, -6.9 + i * 3.2); }
  const lenk = an(new THREE.Mesh(new THREE.TorusGeometry(0.45, 0.07, 8, 20), dk), -1.1, 3.0, 6.7); lenk.rotation.x = -0.9; an(box(1.4, 0.9, 0.9, std({ color: "#2a2a34" })), -1.1, 1.45, 5.0);
  g.visible = false; Wt.scene.add(g); g.userData = { fahrer: (b) => b.localToWorld(V(-1.1, 1.0, 5.0)), hinten: (b) => b.localToWorld(V(1.1, 1.0, -6.4)) }; return g; })();
const bus = (p, ry) => { legen(BUS, p, ry); BUS.updateMatrixWorld(true); };
const BW = (x, y, z) => BUS.localToWorld(V(x, y, z));
// Bauzaun vor dem Losrad (23:30)
const ZAUN = S.weg((() => { const g = new THREE.Group(), m = std({ color: "#c8ccd4", metalness: 0.6, roughness: 0.4 }), f = std({ color: "#2a2a30", roughness: 0.6 }); for (let i = 0; i < 6; i++) { const z0 = -3.5 - i * 3.0; for (const y of [0.1, 2.3]) { const b = zyl(0.05, 0.05, 3.0, m, 6); b.rotation.x = Math.PI / 2; b.position.set(0, y, z0 - 1.5); g.add(b); } for (let k = 0; k <= 10; k++) { const s = zyl(0.03, 0.03, 2.2, m, 5); s.position.set(0, 1.2, z0 - k * 0.3); g.add(s); } const fu = box(0.6, 0.2, 0.3, f); fu.position.set(0, 0.1, z0); g.add(fu); } g.position.copy(P(32.5, 0)); return g; })());
// Pult auf der Rathaustreppe (Unterschreiben)
const PULT = S.weg((() => { const g = new THREE.Group(), h = std({ color: "#7a4a2a", roughness: 0.6 }); const p = box(2.4, 0.15, 1.4, h); p.position.y = 1.9; g.add(p); for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const b = box(0.14, 1.9, 0.14, h); b.position.set(sx * 1.05, 0.95, sz * 0.55); g.add(b); } return g; })());
const PULT_P = P(59.5, -3.6), STIFT = S.weg(zyl(0.04, 0.04, 0.6, std({ color: "#2a4ad8" }), 6));
const pult = (n = 14) => { legen(PULT, PULT_P, 0); legen(STAPEL, PULT_P.clone().add(V(-0.2, 1.99, 0)), 0.2); STAPEL.children.forEach((b, i) => b.visible = i < n); };
// Drehleiter: Feuerwehrauto + lange Leiter bis zum Dach
const FWA = S.weg((await import("../geldregen.js")).feuerwehr()), DLEIT = S.weg(O.leiter({ hoehe: 16, schief: 0 }));
// kleiner Zettel „STEMPEL“ in meiner Hand
const NAMEZ = S.weg(S.blatt(0.9, 0.42, ZETTEL_TX("stempel"), 256));

// ---------- Helfer ----------
const SP_ = (f, o = {}) => ({ spricht: true, ...o });
const nah = (q, f, abst = 6.5, seite = 0.6, h = 0, fov = 40) => S.nahK(q, f, abst, seite, h, fov);
const blick = (f, p) => Math.atan2(p.x - f.position.x, p.z - f.position.z);
const winken = (t, k = 7) => 2.5 + 0.35 * Math.sin(t * k);
// Kiosk: Familie vor dem Karton (eigene Tätigkeiten)
const FAMK = { papa: () => PKW(-2.9, 0, 4.6), mama: () => PKW(-0.9, 0, 5.3), opa: () => PKW(3.0, 0, 4.8), ich: () => PKW(1.0, 0, 6.2) };
const KAM_K = (q, fov = 46) => fahrt(q, PKW(0.6, 4.4, 19.5), PKW(0.3, 4.2, 17.8), PKW(0, 2.6, 4), PKW(0, 2.6, 4.2), fov);
const familieK = (t, o = {}) => { const ry = PK.rotation.y; if (!o.ohne?.includes("papa")) stell(o.papa ?? papa, FAMK.papa(), ry + 0.35, { ges: "froh", armR: 1.3 + 0.15 * Math.sin(t * 3), zielR: PKW(-3.6, 3.2, 3.1), handR: "offen", ...o.pPapa });
  if (!o.ohne?.includes("mama")) stell(mama, FAMK.mama(), ry + 0.15, { ges: "ernst", armL: 0.4, armR: 0.4, ...o.pMama });
  if (!o.ohne?.includes("opa")) { stell(opa, FAMK.opa(), ry - 0.3, { ges: "traurig", armL: 1.3, armR: 1.3, handL: "offen", handR: "offen", ...o.pOpa }); if (!o.keineDose) { legen(DOSE, hand(opa).lerp(hand(opa, false), 0.5).add(V(0, -0.25, 0)), 0); } }
  if (!o.ohne?.includes("ich")) stell(o.ich ?? ich, FAMK.ich(), ry, { ges: "traurig", armL: 0.3, armR: 0.3, ...o.pIch });
  stell(kalle, KP(-6, 0.9, -13.2), 0.2, { ges: "froh", armR: 0.9 + 0.2 * Math.sin(t * 2), armL: 0.4 }); };
const doseZurueck = () => { legen(DOSE, PKW(1.2, 0.06, -0.6), PK.rotation.y); DOSE.scale.set(1, 1, 1); };
// Platz: Familie und Stempel vor dem Losrad (Blick nach Osten)
const VORN = { ich: P(32.4, -5.4), papa: P(30.4, -8.6), mama: P(30.0, -2.6), opa: P(31.8, -10.8), stempel: P(33.6, 0.6), toni: P(31.6, -3.6) };
const KAM_L = (q, fov = 50) => fahrt(q, P(23.5, 5.4, 2.6), P(24.6, 5.2, 1.6), P(41, 4.6, -7), P(41, 4.8, -7), fov);
// Ich im Losrad: Punkt im Trommel-System (dreht mit) → Welt
const imRad = (x, y, z, w) => { const c = Math.cos(w), s = Math.sin(w); return LRW(x, LU.AY + y * c - z * s, y * s + z * c); };
const ichImRad = (t, w, pose = {}) => { const p = imRad(-0.4, -LU.R + 0.55, 1.2, w); stell(ich, p, Math.PI / 2 - Math.PI / 2, { ges: "staunen", ...pose }); ich.position.y -= 0.1; };
// Leute mit eigener Tätigkeit (Mitternacht): filmen, Wunderkerzen, tanzende Kinder, trainiert (Meme)
const LEUTE_ORTE = [P(31, 6.5), P(29.5, 9), P(33, 9.5), P(27.5, 5), P(30.5, -16.5), P(28, -14), P(26, 11.5), P(32, 12.5)];
const leute = (t, o = {}) => { const n = o.n ?? 8; for (let i = 0; i < n; i++) { const f = LT[i], p = LEUTE_ORTE[i], ry = Math.PI / 2 + (i % 3 - 1) * 0.3;
    if (i === 5) { stell(f, p, ry, { ges: "begeistert", armR: 2.4, armL: 0.5 }); continue; }   // Influencerin filmt (Handy)
    if (i === 10 || i === 11) continue;
    const jub = o.jubel ? 0.3 * Math.abs(Math.sin(t * 6 + i)) : 0; stell(f, p, ry, { ges: o.still ? "geschockt" : o.jubel ? "lachen" : "froh", armR: o.still ? 0.3 : 2.2 + 0.3 * Math.sin(t * 5 + i), armL: o.still ? 0.3 : 0.6, huepf: jub, handR: "faust" }); }
  if (!o.still && o.kerzen !== false) wunderkerzen([0, 2, 4].filter(i => i < n).map(i => hand(LT[i]).add(V(0, 0.9, 0))), t); };
const kinderTanz = (t, p, n = 3) => { for (let i = 0; i < n; i++) { const f = LT[10 + (i % 2)]; if (i > 1) continue; stell(f, p.clone().add(V(i * 2.2, 0, i * 1.4)), -Math.PI / 2 + 0.4 * Math.sin(t * 3 + i), { ges: "lachen", armL: 2.4 + 0.4 * Math.sin(t * 8 + i), armR: 2.4 - 0.4 * Math.sin(t * 8 + i), huepf: 0.35 * Math.abs(Math.sin(t * 7 + i)) }); } };
const zahl = (txt, p, farbe = "#ffd23a", gr = 1.4) => S.kz(p, txt, farbe, gr);

// =================== EINSTELLUNGEN ===================
// ===== Kapitel 1: 23:00 – Der Pappkarton =====
// 0 Hook: Mitternacht, das Losrad spuckt Karten in die jubelnde Menge · dann ich weinend vor dem Pappkarton im Schnee (Thumbnail links)
sh(E[0] + 0.1, (t, q) => { const tu = W_("und", 0, 0.62) - 0.12; cut(t, tu);
  if (t < tu) { platz(t, { fw: 1 }); menge(t, { jubel: true }); leute(t, { jubel: true }); LU.dreh(t * 1.6); LU.wirbel(1, t); kartenFlug(((t * 0.45) % 1)); stell(ich, P(34.5, -2.5), Math.PI / 2 + 0.3, { ges: "staunen", armL: 0.4, armR: 0.4 });
    fahrt(eio(anteil(t, 0, tu)), Q(14, 13, 12), Q(19, 10.5, 8), Q(44, 8.5, -8), Q(44, 7.5, -8), 50); return; }
  kiosk(t); stell(ich, PKW(0.6, 0, 5.4), PK.rotation.y + 0.1, { ges: "weinen", armL: 1.3, armR: 1.3, handL: "offen", handR: "offen" }); legen(DOSE, hand(ich).lerp(hand(ich, false), 0.5).add(V(0, -0.2, 0)), 0);
  fahrt(eio(anteil(t, tu, E[0])), PKW(0.8, 3.0, 9.8), PKW(1.2, 4.0, 15.5), PKW(0.5, 2.6, 4.5), PKW(0.3, 3.1, 3.2), 44); });
// 1 Vorschau: ich mit Kette auf dem roten Teppich, Feuerwerk · „fünf nach zwölf“: Panik, hinter mir rollt der Bus RAUS
sh(E[1] + 0.1, (t, q) => { const tf = W_("und", 1, 0.45) - 0.1; cut(t, tf); platz(t, { fw: t < tf ? 1 : 0.4 }); teppich(true);
  if (t < tf) { stell(ich, P(55, 0), -Math.PI / 2, { ges: "begeistert", armL: 2.6, armR: 2.6, handL: "faust", handR: "faust", huepf: 0.2 * Math.abs(Math.sin(t * 5)) }); kette(ich); menge(t, { jubel: true });
    fahrt(eio(anteil(t, Z[1], tf)), Q(47.5, 3.4, 4.4), Q(48.2, 3.6, 3.8), Q(55.5, 3.4, 0), Q(55.5, 3.8, 0), 44); return; }
  stell(ich, P(52, 0.8), Math.PI / 2 + 0.5, { ges: "panik", zielL: "wange", zielR: "wange", handL: "offen", handR: "offen" }); kette(ich); bus(P(30 + 6 * (1 - ease(anteil(t, tf, E[1] - 0.5))), 17), -Math.PI / 2);
  fahrt(eio(anteil(t, tf, E[1])), Q(57.5, 3.6, -3.4), Q(57, 3.6, -3.0), Q(46, 3.2, 6), Q(45, 3.2, 7), 46); });
// 2 23:00 · seit einem Jahr wohnen wir hinter Kalles Kiosk · das Los vom letzten Jahr
sh(E[2] + 0.1, (t, q) => { kiosk(t); S.karte("23:00", "11 PM"); familieK(t, { pIch: { ges: "traurig", armR: 1.4, zielR: hand(ich, false).add(V(0, 0.3, 0)) } }); const tl = W_("letztes", 2, 0.6);
  if (t > tl - 0.2) zahl(TXT("LETZTES JAHR: PAPPKARTON", "LAST YEAR: CARDBOARD BOX"), PKW(0.6, 4.4, 3.8), "#ff8a5a", 1.8);
  fahrt(eio(AN(t, 2)), PKW(-6, 6.5, 22), PKW(0.6, 4.6, 18.5), PKW(-1, 3.0, 2), PKW(0, 2.8, 4), 50); });
// 3 Papa: „Kein Problem! Diesmal ziehen wir eine Villa.“
sh(E[3] + 0.1, (t, q) => { kiosk(t); familieK(t, { pPapa: SP_(papa, { ges: "begeistert", armR: 2.3, handR: "zeigen", armL: 1.7, handL: "offen", zielR: null }) , pIch: { ges: "skeptisch" } }); nah(q, papa, 7.5, -1.2, 0, 40); });
// 4 Mama: „Das hast du letztes Jahr auch gesagt.“
sh(E[4] + 0.1, (t, q) => { kiosk(t); familieK(t, { pMama: SP_(mama, { ges: "skeptisch", zielL: "huefte", zielR: "huefte", kopfNeig: 0.12 }), pPapa: { ges: "peinlich", armR: 1.2, zielR: "kinn" } }); nah(q, mama, 7.2, 1.4, 0, 40); });
// 5 Ein langer Schatten: Herr Stempel kommt (Amt für alles, sieben Jahre Bürgermeister)
sh(E[5] + 0.1, (t, q) => { kiosk(t); const ry = PK.rotation.y; familieK(t, { pIch: { ges: "angst" }, pMama: { ges: "ernst" }, pPapa: { ges: "nervoes", armR: 0.4 } }); const tz = W_("seit", 5, 0.45);
  S.geh(stempel, KP(-6, 0, 6), PKW(-0.6, 0, 10.2), t, Z[5], Z[5] + 2.6, { ges: "stolz", armR: 1.2 }); if (t > Z[5] + 2.6) stell(stempel, PKW(-0.6, 0, 10.2), ry + Math.PI, { ges: t > W_("pappkartons", 5) ? "ekel" : "stolz", armR: 1.2, armL: 0.4 });
  if (t > tz) zahl(TXT("7 JAHRE BÜRGERMEISTER", "MAYOR FOR 7 YEARS"), kopf(stempel).add(V(0, 1.6, 0)), "#d89aff", 1.1);
  fahrt(eio(AN(t, 5)), PKW(5.4, 2.0, 6.0), PKW(5.0, 2.3, 6.6), PKW(-1.5, 4.0, 12), PKW(-0.6, 4.2, 10.2), 50); });
// 6 Stempel: Gesetz Nummer zwei (Blatt in der Hand)
sh(E[6] + 0.1, (t, q) => { kiosk(t); const ry = PK.rotation.y; familieK(t, { pIch: { ges: "geschockt" }, pMama: { ges: "angst" }, pPapa: { ges: "geschockt", armR: 0.4 }, pOpa: { ges: "angst", armL: 1.3, armR: 1.3 } });
  stell(stempelL, PKW(-0.6, 0, 10.2), ry + Math.PI, SP_(stempelL, { ges: "stolz", armR: 1.9, armL: 0.4 })); legen(GESETZ, kopf(stempelL).add(V(0, -1.6, 0)).add(V(Math.sin(ry + Math.PI), 0, Math.cos(ry + Math.PI)).multiplyScalar(0.9)), ry + Math.PI, -0.1); GESETZ.scale.setScalar(1.7);
  fahrt(eio(AN(t, 6)), PKW(5.6, 3.6, 4.4), PKW(5.2, 3.6, 5.0), PKW(-0.4, 3.4, 10.2), PKW(-0.4, 3.5, 10.2), 44); });
// 7 Unterschreiben um fünf nach zwölf – er zeigt auf das Rathaus in der Ferne
sh(E[7] + 0.1, (t, q) => { kiosk(t); const ry = PK.rotation.y; familieK(t, { pIch: { ges: "angst" } }); stell(stempel, PKW(-0.6, 0, 10.2), ry + Math.PI - 0.9, { ges: "schadenfroh", armL: 2.2, handL: "zeigen", armR: 1.2 });
  zahl("00:05", kopf(stempel).add(V(0.6, 1.2, 0)), "#ffd23a", 1.1); fahrt(eio(AN(t, 7)), PKW(5.5, 3.8, 20), PKW(4.8, 4.0, 19), PKW(-0.6, 3.0, 9.5), PKW(-0.6, 3.2, 9.5), 46); });
// 8 Opa drückt die Blechdose, bis sie knackt
sh(E[8] + 0.1, (t, q) => { kiosk(t); const tk = W_("geknackt", 8, 0.75), k = ease(kl((t - tk + 0.4) / 0.4)); familieK(t, { keineDose: true, pOpa: { ges: k > 0.5 ? "weinen" : "wuetend", armL: 1.25, armR: 1.25, handL: "faust", handR: "faust", zielL: null } });
  const p = hand(opa).lerp(hand(opa, false), 0.5).add(V(0, -0.2, 0)); legen(DOSE, p, 0); DOSE.scale.set(1 - 0.35 * k, 1, 1 + 0.1 * k); if (k > 0) S.kz(p.clone().add(V(0.6, 1.2, 0)), TXT("KNACK", "CRACK"), "#ffffff", 0.9 * kl((t - tk + 0.4) / 0.2));
  nah(q, opa, 6.0, -0.6, -1.3, 42); });
// 9 Like & Abo: ich vor dem Karton, Daumen hoch, Schnee
sh(E[9] + 0.1, (t, q) => { kiosk(t); familieK(t, { ohne: ["ich"], pPapa: { ges: "froh", armR: 1.3 }, pOpa: { ges: "froh" } }); stell(ich, PKW(1.2, 0, 8.2), PK.rotation.y + 0.15, SP_(ich, { ges: t < W_("kosten", 9) ? "froh" : "zwinkern", armR: 2.0, handR: "faust", zielR: "brust", armL: 0.4 }));
  nah(q, ich, 6.2, 0.4, 0, 40); });
// 10 Noch eine Stunde – Stempel stapft davon, ich schaue zum Rathaus (Lichter in der Ferne)
sh(E[10] + 0.1, (t, q) => { kiosk(t); S.geh(stempel, PKW(-0.6, 0, 10.2), KP(-20, 0, 12), t, Z[10] - 0.3, E[10] + 4, { ges: "stolz", armR: 1.2 }); stell(ich, PKW(1.2, 0, 8.2), PK.rotation.y + Math.PI + 0.5, { ges: "ernst", armL: 0.4, armR: 1.4, handR: "faust" });
  familieK(t, { ohne: ["ich"], pPapa: { ges: "traurig", armR: 0.3 }, pMama: { ges: "traurig" } }); fahrt(eio(AN(t, 10)), PKW(2.4, 3.4, 4.0), PKW(2.2, 3.5, 4.6), PKW(-2, 3, 14), PKW(-4, 3, 16), 46); });
// 11 Pling! Neben mir springt ein Toaster hinter der Mülltonne hervor
sh(E[11] + 0.1, (t, q) => { kiosk(t); const tp = W_("pling", 11, 0.7); stell(ich, PKW(1.2, 0, 8.2), PK.rotation.y + 0.9, { ges: t > tp ? "geschockt" : "ernst", armL: t > tp ? 1.4 : 0.3, armR: t > tp ? 1.4 : 0.3, handL: "offen", handR: "offen" });
  const a = ease(kl((t - tp + 0.3) / 0.35)); stell(toni, PKW(3.4, 0, 9.2).add(V(0, -1.5 * (1 - a), 0)), PK.rotation.y - 0.7, { ges: t > tp ? "begeistert" : "froh", armL: 1.6, armR: 1.6 }); M.ruf(1, "PLING!", kopf(toni).add(V(0.2, 1.4, 0)), kl((t - tp) / 1.3, 0, 1), 0.8, "#ffd23a");
  fahrt(eio(AN(t, 11)), PKW(3.4, 3.0, 15.4), PKW(3.0, 2.9, 14.6), PKW(2.2, 1.9, 8.6), PKW(2.2, 2.0, 8.6), 44); });
// 12 Toni Toast: lebt seit sieben Jahren in Stempels Büro, will endlich ein Held sein (Heldenpose)
sh(E[12] + 0.1, (t, q) => { kiosk(t); const th = W_("held", 12, 0.85); stell(toni, PKW(3.4, 0, 9.2), PK.rotation.y - 0.25, t > th - 0.3 ? { ges: "stolz", zielL: "huefte", zielR: null, armR: 2.7, handR: "faust" } : { ges: "froh", armL: 0.6, armR: 0.6 });
  stell(ich, PKW(1.2, 0, 8.2), PK.rotation.y + 0.9, { ges: "staunen", armL: 0.4, armR: 0.4 }); zahl("TONI TOAST", kopf(toni).add(V(0, 1.6, 0)), "#ff6a5a", 1.0); nah(q, toni, 7.5, -1.2, -0.6, 44); });
// 13 Toni: „Ich weiß, warum er immer gewinnt. Seine Karte ist nicht aus Papier!“
sh(E[13] + 0.1, (t, q) => { kiosk(t); stell(toni, PKW(2.6, 0, 8.8), PK.rotation.y - 1.2, SP_(toni, { ges: "geheimnis", armR: 1.6, zielR: "mund", handR: "offen" })); stell(ich, PKW(1.0, 0, 8.4), PK.rotation.y + 1.2, { ges: t > W_("karte", 13) ? "geschockt" : "nachdenklich", armL: 0.4, armR: 0.4 });
  fahrt(eio(AN(t, 13)), PKW(1.8, 2.7, 15.2), PKW(1.8, 2.6, 14.4), PKW(1.8, 2.3, 8.6), PKW(1.8, 2.3, 8.6), 42); });
// 14 Bei Schreck schießt der Toast raus – Papa tippt ihm auf die Schulter, der Toast trifft Papa an der Stirn
sh(E[14] + 0.1, (t, q) => { kiosk(t); const td = W_("diesmal", 14, 0.75) - 0.6, u = kl((t - td) / 0.5); stell(toni, PKW(2.6, 0, 8.8), PK.rotation.y, { ges: t > td ? "geschockt" : "froh", armL: t > td ? 2.4 : 0.5, armR: t > td ? 2.4 : 0.5 });
  stell(papa, PKW(4.6, 0, 8.4), PK.rotation.y - 1.4, { ges: u >= 1 ? "ko" : "froh", armR: t < td ? 1.6 : 0.6, kopfNeig: u >= 1 ? -0.3 : 0 }); stell(ich, PKW(0.6, 0, 8.6), PK.rotation.y + 0.6, { ges: u >= 1 ? "lachen" : "froh", armL: 0.4, armR: 0.4 });
  if (t > td) toastFlug(kopf(toni).add(V(0, 0.1, 0)), kopf(papa).add(V(-0.3, 0.3, 0.2)), Math.min(u, 0.999), 1.2); if (u >= 1) M.ruf(2, "PLING!", kopf(papa).add(V(0, 1.6, 0)), kl((t - td - 0.5) / 1.2, 0, 1), 0.8);
  fahrt(eio(AN(t, 14)), PKW(2.6, 3.0, 17.5), PKW(2.6, 2.9, 16.4), PKW(2.8, 2.4, 8.6), PKW(2.8, 2.4, 8.6), 42); });
// ===== Kapitel 2: 23:30 – Im Losrad =====
const W0 = 0.9, KLAPPE = (w = W0) => imRad(0, 0.05 - 1.2, LU.R + 0.1, w);   // Klappe liegt in Ruhe vorne unten (gut erreichbar)
const HEBEL = S.weg((() => { const g = new THREE.Group(); const k = box(1.4, 2.4, 1.0, std({ color: "#4a2a7a", roughness: 0.5 })); k.position.y = 1.2; g.add(k); const h = new THREE.Group(); h.position.set(0, 2.4, 0); g.add(h); const s = zyl(0.08, 0.08, 1.6, std({ color: "#c8ccd4", metalness: 0.7 }), 8); s.position.y = 0.8; h.add(s); const kn = kug(0.22, phys("#e81a2a", 0.3, 0.9)); kn.position.y = 1.6; h.add(kn); g.userData.h = h; return g; })());
const hebel = (a) => { legen(HEBEL, LRW(7.6, 0, 3.2), -Math.PI / 2); HEBEL.userData.h.rotation.x = -0.6 + 1.2 * a; };
// Karten mit Aufschrift im Losrad (drehen mit)
const KARTEN_T = [["BÄCKER", "BAKER"], ["PILOT", "PILOT"], ["VILLA", "MANSION"], ["PAPPKARTON", "CARDBOARD BOX"], ["ZAHNÄRZTIN", "DENTIST"], ["PIRAT", "PIRATE"]].map(([de, en], i) => { const k = tafel(1.3, 0.85, (x, w, h) => { x.fillStyle = ["#ffffff", "#f8e8b0", "#d8ecff", "#ffd8d8", "#e0ffd8", "#f0e0ff"][i]; x.fillRect(0, 0, w, h); x.strokeStyle = "#8a6a2a"; x.lineWidth = 10; x.strokeRect(8, 8, w - 16, h - 16); x.fillStyle = "#2a2430"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.26); x.fillText(TXT(de, en), w / 2, h * 0.54, w * 0.86); }, 384);
  k.material.side = THREE.DoubleSide; const a = -Math.PI / 2 - 0.5 + i * 0.22, rr = LU.R - 0.75; k.position.set(-2.8 + i * 0.9, Math.sin(a) * rr, Math.cos(a) * rr); k.rotation.set(a + Math.PI / 2 + (i % 2 ? 0.3 : -0.3), (i - 2.5) * 0.25, 0.2 * (i % 3 - 1)); LU.trommel.add(k); return k; });
const MAG_W = () => { LU.metall.updateMatrixWorld(true); return LU.metall.getWorldPosition(V(0, 0, 0)); };
const MAG_N = () => V(0, 1, 0).applyQuaternion(LU.metall.getWorldQuaternion(new THREE.Quaternion()));
const kamMetall = (q, abst = 2.2, seite = 0.6) => { const m = MAG_W(), n = MAG_N(), s = V(0, 0, 1).applyQuaternion(LR.quaternion); fahrt(q, m.clone().addScaledVector(n, abst).addScaledVector(s, seite).add(V(-0.6, 0, 0)), m.clone().addScaledVector(n, abst * 0.85).addScaledVector(s, seite * 0.8).add(V(-0.5, 0, 0)), m, m, 44); };
const vorher = (t) => { platz(t, { schnee: 0.45 }); LU.dreh(W0); legen(ZAUN, ZAUN.position, 0); S.geh(LT[1], P(18, 12), P(30, 12), t, Z[15] - 4, Z[33], { ges: "froh", armR: 1.4, armL: 1.4 }); stell(LT[4], P(22, -15), 0.8, { ges: "anstrengung", armL: 1.2 + 0.4 * Math.sin(t * 3), armR: 1.4 + 0.4 * Math.sin(t * 3), neig: 0.3 }); };
const ichRaus = (t, w, pose = {}) => { const r = 1.5, phi = (w - W0) * 0.45; stell(ich, LRW(-0.6, LU.AY - r * Math.cos(phi) - 1.4, r * Math.sin(phi) * 0.6 + 0.6), -Math.PI / 2, { ges: "panik", armL: 2.4 + 0.4 * Math.sin(t * 9), armR: 2.4 - 0.4 * Math.sin(t * 9), handL: "offen", handR: "offen", ...pose }); ich.rotateOnWorldAxis(V(1, 0, 0), 0.5 * Math.sin(phi * 1.3)); };
const KAM_RAD = (q, fov = 46) => fahrt(q, LRW(1.5, 5.6, 14.5), LRW(1.0, 5.8, 13.5), LRW(-0.4, LU.AY - 1.6, 0), LRW(-0.4, LU.AY - 1.4, 0), fov), KAM_SPIN = (q) => fahrt(q, LRW(1.4, 6.6, 13.5), LRW(1.0, 7.0, 12.6), LRW(-0.5, LU.AY - 0.4, 0), LRW(-0.5, LU.AY - 0.2, 0), 48);
// 15 Zehn Minuten später: über den Bauzaun am Rathausplatz, Toni unter dem Arm
sh(E[15] + 0.1, (t, q) => { vorher(t); const u = AN(t, 15), x = lerp(29.8, 35.4, kl((u - 0.15) / 0.7)), hoch = Math.sin(Math.PI * kl((u - 0.2) / 0.55)) * 2.4; stell(ich, P(x, -8, 0.28 + hoch), Math.PI / 2, { ges: "anstrengung", armL: 2.6, armR: 1.4, lauf: hoch > 0.1 ? 0 : 1, phase: t * 7 });
  ich.updateMatrixWorld(true); stell(toni, ich.localToWorld(V(0.6, 0.3, -0.3)), Math.PI / 2, { ges: "nervoes", armL: 0.4, armR: 0.4 });
  fahrt(eio(u), Q(27.4, 3.4, -1.6), Q(28, 3.6, -2.6), Q(32.5, 2.8, -8), Q(33, 2.9, -8), 46); });
// 16 Das Losrad: sechs Meter, Gold, voller Karten – oben der rote Knopf „Bei Betrug neu losen“
sh(E[16] + 0.1, (t, q) => { vorher(t); stell(ich, P(39.4, -6.8), Math.PI / 2 + 0.2, { ges: "staunen", armL: 0.4, armR: 0.4, kopfNeig: -0.3 }); stell(toni, P(39.2, -9), Math.PI / 2 - 0.2, { ges: "staunen", armL: 0.4, armR: 0.4 });
  const u = eio(AN(t, 16)); fahrt(u, Q(35, 2.2, -4.5), Q(35.5, 8.6, -5.6), Q(43.5, lerp(4, 13.4, u), -8), Q(44, 13.8, -8), lerp(54, 40, u)); });
// 17 Saat: darunter Stempels Schrift – Wer betrügt, wohnt ein Jahr im Pappkarton. Für jedes Mal.
sh(E[17] + 0.1, (t, q) => { vorher(t); const s = LRW(0, 0.75, 3.75); stell(ich, LRW(-3.2, 0, 5.6), -Math.PI / 2 + 0.6, { ges: "nachdenklich", armL: 0.4, zielR: "kinn" }); stell(toni, LRW(3.4, 0, 5.4), -Math.PI / 2 - 0.5, { ges: "nervoes", armL: 0.4, armR: 0.4 });
  fahrt(eio(AN(t, 17)), s.clone().add(V(-4.4, 1.9, 1.2)), s.clone().add(V(-4.0, 1.6, 0.8)), s.clone().add(V(0, 0.5, 0)), s.clone().add(V(0, 0.2, 0)), 64); });
// 18 Toni flüstert: Da drin war noch nie jemand. Außer ihm.
sh(E[18] + 0.1, (t, q) => { vorher(t); stell(toni, LRW(1.2, 1.25, 3.2), -Math.PI / 2 - 0.9, { ges: "geheimnis", armR: 1.6, zielR: "mund", handR: "offen" }); stell(ich, LRW(-0.6, 1.25, 3.0), -Math.PI / 2 + 1.0, { ges: "nervoes", armL: 0.4, armR: 0.4 });
  fahrt(eio(AN(t, 18)), LRW(0.5, 3.4, 10.5), LRW(0.4, 3.3, 9.8), LRW(0.3, 2.9, 3.1), LRW(0.3, 3.0, 3.1), 42); });
// 19 Ich mache die Klappe auf und krieche hinein
sh(E[19] + 0.1, (t, q) => { vorher(t); const u = AN(t, 19); LU.klappe(ease(kl(u / 0.35))); const k = KLAPPE(), a = kl((u - 0.35) / 0.6); stell(ich, k.clone().lerp(LRW(-0.4, LU.AY - LU.R + 0.6, 1.6), a).add(V(0, -2.1 * (1 - a), 0)), Math.PI / 2, { ges: "anstrengung", armL: 2.6, armR: 2.6, neig: 0.5 * a });
  stell(toni, LRW(2.4, 1.25, 3.4), -Math.PI / 2 - 0.4, { ges: "nervoes", armL: 1.2, armR: 1.2 }); fahrt(eio(u), LRW(-2.4, 4.0, 10), LRW(-2.0, 4.2, 9.2), k.clone().add(V(0, -1, 0)), k.clone().add(V(0, -1.2, 0)), 46); });
// 20 Drinnen: Tausende Karten (Bäcker, Pilot, Villa, Pappkarton) – ganz unten am Magneten eine Karte aus Metall
sh(E[20] + 0.1, (t, q) => { vorher(t); LU.klappe(1); stell(ich, LRW(-0.6, LU.AY - LU.R + 0.55, 1.0), -Math.PI / 2 + 0.3, { ges: t > W_("metall", 20) ? "staunen" : "verwirrt", armL: 1.2, armR: 1.6, handR: "zeigen", kopfDreh: 0.3 * Math.sin(t * 0.8) });
  KAM_RAD(eio(AN(t, 20)) * 0.6 + 0.4 * eio(kl((t - W_("unten", 20)) / 1.5)), 44); });
// 21 Bürgermeister – und darauf ein Zettel mit einem Namen: Stempel (Großaufnahme Metallkarte)
sh(E[21] + 0.1, (t, q) => { vorher(t); LU.klappe(1); LU.karten.visible = false; stell(ich, LRW(-0.6, LU.AY - LU.R + 0.55, 1.4), -Math.PI / 2 + 0.9, { ges: t > W_("stempel", 21) ? "geschockt" : "staunen", armL: 0.4, armR: 1.4, handR: "zeigen" });
  if (t > W_("bürgermeister", 21) - 0.1 && t < W_("und", 21)) zahl(TXT("BÜRGERMEISTER", "MAYOR"), MAG_W().add(V(0, 1.0, 0)), "#ffd23a", 0.9); kamMetall(eio(AN(t, 21)), 2.4, 0.4); });
// 22 Sieben Jahre lang. Jedes Mal dieselbe Karte.
sh(E[22] + 0.1, (t, q) => { vorher(t); LU.klappe(1); stell(ich, LRW(-0.6, LU.AY - LU.R + 0.55, 1.2), -Math.PI / 2 + 0.2, { ges: "wuetend", armL: 1.3, armR: 1.3, handL: "faust", handR: "faust" }); zahl(TXT("7 JAHRE", "7 YEARS"), kopf(ich).add(V(0, 1.4, 0)), "#d89aff", 1.0);
  KAM_RAD(0.6 + 0.4 * eio(AN(t, 22)), 40); });
// 23 Ich reiße seinen Namen ab, stecke ihn ein und klebe meinen drauf
sh(E[23] + 0.1, (t, q) => { vorher(t); LU.klappe(1); LU.karten.visible = false; const tm = W_("meinen", 23, 0.7); zettel(t > tm + 0.2 ? "ich" : "stempel"); ZET.visible = !(t > W_("abgerissen", 23) + 0.2 && t < tm + 0.2);
  stell(ich, LRW(-0.6, LU.AY - LU.R + 0.55, 1.4), -Math.PI / 2 + 0.9, { ges: t > tm ? "frech" : "anstrengung", armL: 0.4, armR: 1.4, zielR: MAG_W().add(V(0.3, 0.3, 0)), handR: "faust" });
  if (t > W_("abgerissen", 23) && t < tm) { NAMEZ.visible = true; NAMEZ.position.copy(hand(ich)); NAMEZ.lookAt(Wt.cam.position); } kamMetall(eio(AN(t, 23)) * 0.3, 2.8, 0.8); });
// 24 Draußen zischt Toni: Schnell! (Taschenlampe in der Ferne)
sh(E[24] + 0.1, (t, q) => { vorher(t); LU.klappe(1); stell(toni, LRW(2.4, 1.25, 3.4), -Math.PI / 2 - 1.2, { ges: "panik", armL: 2.2, armR: 1.8, handR: "zeigen" }); M.ruf(2, TXT("SCHNELL!", "HURRY!"), kopf(toni).add(V(0, 1.5, 0)), kl((t - Z[24]) / 1.6, 0, 1), 0.8, "#ffffff");
  stell(stempel, P(lerp(24, 30, AN(t, 24)), -20), Math.PI / 2 - 0.6, { ges: "ernst", lauf: 1, phase: t * 6, armR: 1.2 }); fahrt(eio(AN(t, 24)), LRW(3.4, 3.2, 9.0), LRW(3.0, 3.1, 8.4), LRW(2.0, 2.6, 3.4), LRW(1.4, 2.6, 3.4), 46); });
// 25 Und dann bewegt sich das Losrad
sh(E[25] + 0.1, (t, q) => { vorher(t); LU.klappe(1); const w = W26(t); LU.dreh(w); ichRaus(t, w, { ges: "angst", armL: 0.6 + w - W0, armR: 0.6 + w - W0 }); KAM_RAD(0.2, 42); });
// 26 Stempel macht die Probe am Hebel – das Rad dreht immer schneller, ich mittendrin
const W_STOP = () => W0 + Math.PI * 10, W26 = (t) => W0 + (W_STOP() - W0) * eio(kl((t - Z[25]) / (Z[29] - Z[25])));
sh(E[26] + 0.1, (t, q) => { vorher(t); LU.klappe(1); const tm = W_("und", 26, 0.75) - 0.1; cut(t, tm); const w = W26(t); LU.dreh(w); LU.wirbel(kl((t - Z[26]) / 3), t); hebel(1);
  if (t < tm) { stell(stempel, LRW(8.6, 0, 3.6), -Math.PI / 2 - 0.4, SP_(stempel, { ges: "stolz", armR: 1.5, zielR: LRW(7.6, 3.9, 3.2), armL: 0.4 })); fahrt(eio(anteil(t, Z[26], tm)), LRW(9.4, 3.6, 12.5), LRW(9.0, 3.6, 11.5), LRW(6.0, 4.4, 2.0), LRW(5.4, 4.6, 1.6), 48); return; }
  ichRaus(t, w); KAM_SPIN(eio(anteil(t, tm, E[26]))); });
// 27 Oben, unten, oben – tausend Karten im Gesicht; Toni schreit, sein Toast knallt gegen das Gold
sh(E[27] + 0.1, (t, q) => { vorher(t); LU.klappe(1); const w = W26(t); LU.dreh(w); LU.wirbel(1, t); const td = W_("draußen", 27, 0.5); cut(t, td);
  if (t < td) { ichRaus(t, w); KAM_SPIN(1); return; }
  stell(toni, LRW(2.8, 1.25, 4.6), -Math.PI / 2 - 0.5, { ges: "schreien", armL: 2.6, armR: 2.6, handL: "offen", handR: "offen" }); const u = kl((t - W_("toast", 27, 0.7) + 0.3) / 0.5); if (u > 0) toastFlug(kopf(toni), LRW(0.8, LU.AY - 1, LU.R + 0.2), Math.min(u, 0.999), 1.5); if (u >= 1) M.ruf(3, TXT("KLONG!", "CLONK!"), LRW(0.8, LU.AY + 0.6, LU.R + 0.6), kl((t - W_("toast", 27, 0.7) - 0.2) / 1.0, 0, 1), 0.9);
  fahrt(eio(anteil(t, td, E[27])), LRW(4.6, 3.6, 12.5), LRW(4.0, 3.8, 12), LRW(1.6, 4.0, 3.5), LRW(1.4, 4.2, 3.5), 50); });
// 28 „Wer ist da drin?“, ruft Herr Stempel
sh(E[28] + 0.1, (t, q) => { vorher(t); LU.klappe(1); const w = W26(t); LU.dreh(w); LU.wirbel(1 - AN(t, 28), t); hebel(0);
  stell(stempel, LRW(6.4, 0, 6.2), -Math.PI / 2 - 0.9, { ges: "skeptisch", armL: 1.5, armR: 0.4, zielL: "mund", handL: "offen", kopfNeig: -0.1 }); M.ruf(4, TXT("WER IST DA?!", "WHO'S THERE?!"), kopf(stempel).add(V(-0.6, 1.4, 0)), kl((t - Z[28]) / 1.8, 0, 1), 0.85, "#ffffff"); nah(q, stempel, 7, 1.4, 0, 42); });
const lampe = (f, ziel) => { const h = hand(f); LAMPE.visible = true; LAMPE.position.copy(h); LAMPE.lookAt(ziel); KEGEL.visible = true; const d = ziel.clone().sub(h), l = d.length(); KEGEL.position.copy(h).addScaledVector(d, 0.5); KEGEL.scale.set(1, l / 7, 1); KEGEL.quaternion.setFromUnitVectors(V(0, -1, 0), d.normalize()); KEGEL.material.opacity = 0.16; };
// 29 Das Rad hält an. Ich halte die Luft an. Die Taschenlampe leuchtet genau auf die Klappe.
sh(E[29] + 0.1, (t, q) => { vorher(t); LU.klappe(0.35); LU.dreh(W_STOP()); const tl = W_("taschenlampe", 29, 0.6) - 0.2; cut(t, tl);
  if (t < tl) { stell(ich, LRW(-0.6, LU.AY - LU.R + 0.55, 1.0), -Math.PI / 2, { ges: "angst", zielL: "mund", zielR: "mund", handL: "offen", handR: "offen", kipp: -0.2 }); KAM_RAD(0.9, 40); return; }
  stell(stempel, LRW(2.4, 0, 9.6), Math.PI / 2 + 0.25, { ges: "skeptisch", armR: 1.6, armL: 0.4 }); lampe(stempel, KLAPPE(W_STOP())); fahrt(eio(anteil(t, tl, E[29])), LRW(5.6, 4.4, 15.5), LRW(5.2, 4.2, 14.6), LRW(0.8, 3.4, 5), LRW(0.8, 3.4, 5), 50); });
// 30 Toni springt ins Licht: „Nur ich! Pling!“ – der Toast springt raus
sh(E[30] + 0.1, (t, q) => { vorher(t); LU.klappe(0.35); LU.dreh(W_STOP()); stell(stempel, LRW(5.2, 0, 9.0), Math.PI / 2 + 0.55, { ges: "skeptisch", armR: 1.6, armL: 0.4 }); lampe(stempel, kopf(toni));
  const a = ease(kl((t - Z[30]) / 0.4)); stell(toni, LRW(0.4, 1.25 + 0.6 * Math.sin(Math.PI * a), lerp(2.4, 4.4, a)), -Math.PI / 2, SP_(toni, { ges: t > W_("pling", 30) ? "begeistert" : "froh", armL: 2.6, armR: 2.6, handL: "offen", handR: "offen" }));
  M.ruf(5, "PLING!", kopf(toni).add(V(0, 1.5, 0)), kl((t - W_("pling", 30)) / 1.0, 0, 1), 0.9); fahrt(eio(AN(t, 30)), LRW(-2.6, 2.8, 11.6), LRW(-2.4, 2.9, 10.8), LRW(1.2, 2.6, 4.6), LRW(1.2, 2.7, 4.6), 48); });
// 31 Stempel hebt Toni am Kabel hoch und nimmt ihn mit · ich falle aus der Klappe in den Schnee
sh(E[31] + 0.1, (t, q) => { vorher(t); LU.dreh(W_STOP()); const tu = W_("und", 31, 0.6) - 0.1; cut(t, tu);
  if (t < tu) { LU.klappe(0.35); const u = anteil(t, Z[31], tu), p = LRW(1.4 + 3 * kl(u - 0.4), 0, lerp(9.5, 14, kl((u - 0.4) / 0.6))); stell(stempel, p, -Math.PI / 2 + Math.PI + (u > 0.4 ? -0.6 : 0.1), { ges: "schadenfroh", armR: 2.6, armL: 0.4, lauf: u > 0.4 ? 1 : 0, phase: t * 6 });
    stell(toni, hand(stempel).add(V(0, -2.2, 0)), Math.PI / 2, { ges: "traurig", armL: 0.4, armR: 0.4 }); fahrt(eio(u), LRW(-3, 3.4, 15), LRW(-3, 3.6, 16), p.clone().add(V(0, 3, 0)), p.clone().add(V(0, 3, 0)), 50); return; }
  LU.klappe(1); const u = anteil(t, tu, E[31]), k = KLAPPE(W_STOP()), f = ease(kl(u / 0.45)); const p = k.clone().lerp(LRW(-0.5, 0, 6.6), f); p.y = lerp(k.y - 1.8, 0.28, f) + 1.8 * Math.sin(Math.PI * f) * 0.4;
  stell(ich, p, -Math.PI / 2, { ges: f >= 1 ? "schwindelig" : "panik", armL: 2.4, armR: 2.4, handL: "offen", handR: "offen", sitz: f >= 1 ? 1 : 0 }); if (f > 0.95) zahl("PUFF", LRW(-0.5, 1.6, 6.8), "#ffffff", 0.8 * kl((u - 0.45) / 0.2));
  fahrt(eio(u), LRW(-1.2, 3.4, 13.5), LRW(-1.0, 3.0, 12.4), LRW(-0.5, 2.4, 6.0), LRW(-0.5, 1.8, 6.6), 46); });
// 32 Noch fünf Minuten bis Mitternacht – und Stempel hatte meinen einzigen Helfer (die Leute kommen)
sh(E[32] + 0.1, (t, q) => { platz(t, { schnee: 0.6 }); LU.dreh(W_STOP()); S.karte("23:55", "11:55 PM"); menge(t); stell(ich, LRW(-0.5, 0.35, 6.6), -Math.PI / 2 + 0.5, { ges: "traurig", sitz: 2, armL: 0.6, armR: 0.6 });
  fahrt(eio(AN(t, 32)), LRW(-2.4, 3.4, 10.5), LRW(-3.5, 7.5, 14.5), LRW(-0.5, 2.0, 6.6), LRW(-0.5, 2.4, 6.6), 48); });

// ===== Kapitel 3: Mitternacht =====
const KARTE_S = tafel(1.0, 0.66, (x, w, h) => { x.fillStyle = "#fbf6e8"; x.fillRect(0, 0, w, h); x.strokeStyle = "#8a6a2a"; x.lineWidth = 8; x.strokeRect(6, 6, w - 12, h - 12); x.fillStyle = "#2a2430"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.2); x.fillText(TXT("BUSFAHRER", "BUS DRIVER"), w / 2, h * 0.54, w * 0.86); }, 256); KARTE_S.material.side = THREE.DoubleSide; S.weg(KARTE_S);
const mitte = (t, o = {}) => { platz(t, { fw: o.fw ?? 0, schnee: 0.4, fwMitte: o.fwMitte, nb: o.nb }); LU.dreh(W_STOP() + (o.dreh ?? 0)); menge(t, { jubel: o.jubel, bus: o.bus, frei: o.frei }); leute(t, { jubel: o.jubel, still: o.still, n: o.n }); };
const VORNFREI = (x, z) => x > 30.6;
const famV = (t, o = {}) => { const ry = Math.PI / 2; stell(o.papa ?? papa, VORN.papa, ry - 0.2, { ges: "froh", armL: 0.4, armR: 0.4, ...o.pPapa }); stell(o.mama ?? mama, VORN.mama, ry + 0.2, { ges: "ernst", armL: 0.4, armR: 0.4, ...o.pMama });
  stell(o.opa ?? opa, VORN.opa, ry - 0.3, { ges: "froh", armL: 0.4, armR: 0.4, ...o.pOpa }); if (!o.ohneIch) stell(ich, VORN.ich, ry, { ges: "nervoes", armL: 0.4, armR: 0.4, ...o.pIch }); if (!o.ohneStempel) stell(stempel, VORN.stempel, ry + 0.3, { ges: "stolz", armL: 0.4, armR: 0.9, ...o.pStempel }); };
const KAM_GES = (q, z0, z1, fov = 44) => fahrt(q, Q(38.4, 3.6, z0), Q(38.4, 3.6, z1), Q(31, 3.0, z0 - 0.6), Q(31, 3.0, z1 - 0.6), fov);   // Gesichter von vorn (Blick nach Westen, Menge dahinter)
const ZIFFER = ["10", "9", "8", "7", "6", "5", "4", "3", "2", "1"];
// 33 Der ganze Platz ist voll: Zehn, neun, acht … (hinten prellt einer stur seinen Ball – „HUSS!“)
sh(E[33] + 0.1, (t, q) => { mitte(t); famV(t, { pIch: { ges: "nervoes" } }); M.trainiert(t, LT[3], P(23, -17), 0.6, { t0: Z[33], gr: 0.8 }); const ws = [["zehn", "10"], ["neun", "9"], ["acht", "8"]];
  ws.forEach(([w, z], i) => { const a = W_(w, 33, 0.5 + i * 0.15); M.ruf(4 + i, z, Q(43, 16.5, -8), kl((t - a + 0.05) / 0.9, 0, 1), 3.4, "#ffffff"); }); fahrt(eio(AN(t, 33)), Q(14, 12, 12), Q(18, 10.5, 9), Q(42, 9, -8), Q(42, 8.5, -8), 52); });
// 34 Drei, zwei, eins – Gesichter (Papa, Opa, Mama, ich), Stempel grinst
sh(E[34] + 0.1, (t, q) => { mitte(t, { n: 0, frei: VORNFREI }); famV(t, { pPapa: { ges: "begeistert", armL: 1.2, armR: 1.2, handL: "faust", handR: "faust" }, pOpa: { ges: "nervoes" }, pMama: { ges: "nervoes", zielL: "mund" }, pIch: { ges: "angst" }, pStempel: { ges: "schadenfroh" } });
  [["drei", "3"], ["zwei", "2"], ["eins", "1"]].forEach(([w, z], i) => { const a = W_(w, 34, 0.3 + i * 0.3); M.ruf(4 + i, z, Q(33.5, 6.2, lerp(-9, -3, i / 2)), kl((t - a + 0.05) / 0.8, 0, 1), 1.4, "#ffffff"); }); KAM_GES(eio(AN(t, 34)), -11.5, -3, 50); });
// 35 Feuerwerk! Das Losrad spuckt die Karten aus, jeder fängt seine
sh(E[35] + 0.1, (t, q) => { mitte(t, { fw: 1, jubel: true, dreh: (t - Z[35]) * 1.5 }); LU.wirbel(1, t); kartenFlug(AN(t, 35) * 1.1); famV(t, { pPapa: { ges: "lachen", armL: 2.6, armR: 2.6 }, pIch: { ges: "staunen", armL: 2.2, armR: 2.2, handL: "offen", handR: "offen" } });
  fahrt(eio(AN(t, 35)), Q(22, 4.5, 10), Q(21, 6, 12), Q(40, 12, -6), Q(40, 16, -6), 56); });
// 36 Papa: Feuerwerk-Tester (Schutzbrille) · Opa: Schüler, erste Klasse
sh(E[36] + 0.1, (t, q) => { mitte(t, { n: 0, frei: VORNFREI, fw: 0.7, jubel: true }); const to = W_("opa", 36, 0.5) - 0.1; cut(t, to);
  if (t < to) { famV(t, { papa: papaF, pPapa: { ges: "begeistert", armR: 2.6, handR: "faust", armL: 1.3, huepf: 0.25 * Math.abs(Math.sin(t * 6)) } }); zahl(TXT("FEUERWERK-TESTER", "FIREWORKS TESTER"), kopf(papaF).add(V(0, 1.4, 0)), "#ff9a3a", 1.0); nah(q, papaF, 7.5, 1.4, 0, 42); return; }
  famV(t, { papa: papaF, pOpa: { ges: "geschockt", armL: 1.4, armR: 1.4, handL: "offen", handR: "offen" } }); zahl(TXT("SCHÜLER, 1. KLASSE", "PUPIL, 1ST GRADE"), kopf(opa).add(V(0, 1.4, 0)), "#6ac8ff", 1.0); nah(q, opa, 7.0, 1.2, 0, 42); });
// 37 Opa: „Ich muss morgen in die Schule?“ (jemand drückt ihm eine Schultüte in den Arm)
sh(E[37] + 0.1, (t, q) => { mitte(t, { n: 0, frei: VORNFREI, fw: 0.6, jubel: true }); famV(t, { papa: papaF, pOpa: SP_(opa, { ges: "verwirrt", armL: 1.4, armR: 1.0, handL: "offen" }) }); legen(SCHULTUETE, hand(opa, false).add(V(0, 0.1, 0)), Math.PI / 2, 0, 0.3); zahl(TXT("SCHÜLER, 1. KLASSE", "PUPIL, 1ST GRADE"), kopf(opa).add(V(0, 1.4, 0)), "#6ac8ff", 1.0);
  nah(q, opa, 6.6, -1.0, 0, 40); });
// 38 Mamas Karte: Pappkarton. Schon wieder.
sh(E[38] + 0.1, (t, q) => { mitte(t, { n: 0, frei: VORNFREI, fw: 0.5, jubel: true }); famV(t, { papa: papaF, pMama: { ges: "traurig", armR: 1.4, armL: 0.3, kopfNeig: 0.25 } }); if (t > W_("pappkarton", 38, 0.4) - 0.2) zahl(TXT("PAPPKARTON", "CARDBOARD BOX"), kopf(mama).add(V(0, 1.4, 0)), "#ff5a5a", 1.1); nah(q, mama, 6.8, 1.0, 0, 42); });
// 39 Herr Stempel: Busfahrer – er dreht seine Karte dreimal um
sh(E[39] + 0.1, (t, q) => { mitte(t, { n: 0, frei: VORNFREI, fw: 0.5, jubel: true }); famV(t, { papa: papaF, ohneStempel: true }); stell(stempelL, VORN.stempel, Math.PI / 2 + 0.3, { ges: t > W_("dreimal", 39) ? "verwirrt" : "geschockt", armR: 1.6, armL: 0.4 });
  legen(KARTE_S, hand(stempelL).add(V(0, 0.45, 0)), Math.PI / 2 + 0.3 + Math.PI * 2 * 3 * kl((t - W_("karte", 39, 0.5)) / 1.6)); zahl(TXT("BUSFAHRER", "BUS DRIVER"), kopf(stempelL).add(V(0, 1.4, 0)), "#d89aff", 1.0); nah(q, stempelL, 7, -1.2, 0, 42); });
// 40 Und ich? Meine Karte war schwer. Aus Metall.
sh(E[40] + 0.1, (t, q) => { mitte(t, { n: 0, frei: VORNFREI, fw: 0.4, jubel: true }); famV(t, { papa: papaF, pIch: { ges: t > W_("metall", 40) ? "staunen" : "anstrengung", armL: 1.2, armR: 1.2, handL: "faust", handR: "faust", neig: 0.2 } }); legen(METALL, hand(ich).lerp(hand(ich, false), 0.5).add(V(0.25, 0.25, 0)), Math.PI / 2, -0.3); nah(q, ich, 5.6, 0.6, -0.4, 42); });
// 41 Bürgermeister.
sh(E[41] + 0.1, (t, q) => { mitte(t, { n: 0, frei: VORNFREI, fw: 0.4, still: true }); famV(t, { papa: papaF, pIch: { ges: "staunen", armL: 1.9, armR: 1.9, handL: "faust", handR: "faust" }, pPapa: { ges: "geschockt" }, pMama: { ges: "geschockt" }, pOpa: { ges: "geschockt" }, pStempel: { ges: "geschockt" } });
  legen(METALL, kopf(ich).add(V(0.2, 1.0, 0)), Math.PI / 2, 0.1); zahl(TXT("BÜRGERMEISTER", "MAYOR"), kopf(ich).add(V(0, 2.1, 0)), "#ffd23a", 1.4); nah(q, ich, 8.5, 0.6, 0.4, 44); });
// 42 Herrn Stempel fällt das Monokel aus dem Auge
sh(E[42] + 0.1, (t, q) => { mitte(t, { n: 0, frei: VORNFREI, fw: 0.4, still: true }); const tf = W_("monokel", 42, 0.4) - 0.1, u = kl((t - tf) / 0.7); stell(u > 0 ? stempelO : stempel, VORN.stempel, Math.PI / 2 - 0.5, { ges: "geschockt", armL: 0.3, armR: 0.3, kopfNeig: -0.05 });
  if (u > 0) { const k = kopf(stempelO), r = V(Math.sin(Math.PI / 2 - 0.5 + Math.PI / 2), 0, Math.cos(Math.PI / 2 - 0.5 + Math.PI / 2)); legen(MONO, k.clone().addScaledVector(r, 0.28).add(V(0, 0.15 - 3.3 * u * u, 0.0)), u * 6, u * 4); }
  nah(q, u > 0 ? stempelO : stempel, 4.6, -0.6, 0, 40); });
// 43 Roter Teppich, Feuerwerk – die Richterin hängt mir die goldene Kette um (Thumbnail rechts)
sh(E[43] + 0.1, (t, q) => { platz(t, { fw: 1, fwMitte: P(78, 0, -10) }); LU.dreh(W_STOP()); teppich(true); const tk = W_("kette", 43, 0.6), k = ease(kl((t - tk + 0.6) / 0.8));
  stell(ich, P(53.5, 0), -Math.PI / 2, { ges: k > 0.6 ? "begeistert" : "staunen", armL: k > 0.6 ? 2.6 : 0.6, armR: k > 0.6 ? 2.6 : 0.6, handL: "faust", handR: "faust", huepf: k > 0.8 ? 0.2 * Math.abs(Math.sin(t * 5)) : 0 });
  stell(richterin, P(55.2, -1.4), -Math.PI / 2 - 0.4, { ges: "froh", armL: 2.4 - 1.4 * k, armR: 2.4 - 1.4 * k }); if (k > 0.05) { kette(ich); KETTE.position.y += 1.2 * (1 - k); }
  stell(LT[10], P(51, 4.4), -Math.PI / 2 + 0.5, { ges: "lachen", armL: 2.4, armR: 2.4, huepf: 0.3 * Math.abs(Math.sin(t * 6)) }); stell(LT[11], P(51, -4.6), -Math.PI / 2 - 0.4, { ges: "lachen", armL: 2.4 + 0.3 * Math.sin(t * 7), armR: 2.4, huepf: 0.3 * Math.abs(Math.sin(t * 6 + 1)) });
  fahrt(eio(AN(t, 43)), Q(47.6, 2.4, 1.8), Q(48.4, 2.6, 1.2), Q(53.8, 3.4, 0.1), Q(54, 4.0, 0), 50); });
// 44 Die ganze Stadt jubelt – nur einer nicht (Stempel vorn, Arme verschränkt)
sh(E[44] + 0.1, (t, q) => { mitte(t, { fw: 0.8, jubel: true }); teppich(true); const tn = W_("nur", 44, 0.6) - 0.1; cut(t, tn); stell(ich, P(53.5, 0), -Math.PI / 2, { ges: "begeistert", armL: 2.6, armR: 2.6 }); kette(ich);
  if (t < tn) { fahrt(eio(anteil(t, Z[44], tn)), Q(57, 7, 7), Q(57, 9, 9), Q(36, 3, -2), Q(36, 3, -2), 56); return; }
  stell(stempel, P(47.5, 4.4), -Math.PI / 2 + 0.3, { ges: "wuetend", zielL: "brust", zielR: "brust", handL: "faust", handR: "faust" }); fahrt(eio(anteil(t, tn, E[44])), Q(44.2, 3.4, 7.6), Q(44.6, 3.4, 7.2), Q(48.5, 3.8, 3), Q(49, 3.8, 2.4), 42); });
// 45 Stempel: „Herzlichen Glückwunsch, Herr Bürgermeister. Sie haben noch Arbeit.“
sh(E[45] + 0.1, (t, q) => { mitte(t, { fw: 0.4, jubel: true }); teppich(true); stell(ich, P(53.5, 0), -Math.PI / 2 + 0.3, { ges: "froh", armL: 0.4, armR: 0.4 }); kette(ich);
  stell(stempel, P(51.2, 1.6), Math.PI / 2 - 0.3, SP_(stempel, { ges: t > W_("arbeit", 45) - 0.4 ? "schadenfroh" : "grinsen", neig: t < W_("bürgermeister", 45) ? 0.4 : 0.05, armR: 1.0, armL: 0.4 })); fahrt(eio(AN(t, 45)), Q(51.6, 3.6, 8.6), Q(51.8, 3.6, 8.0), Q(52.4, 3.4, 0.8), Q(52.4, 3.4, 0.8), 42); });
// 46 Er legt mir einen Stapel Papier hin. Und einen Stift.
sh(E[46] + 0.1, (t, q) => { mitte(t, { fw: 0.3 }); teppich(true); pult(14); stell(ich, P(60.9, -3.6), -Math.PI / 2, { ges: "staunen", armL: 0.4, armR: 0.4 }); kette(ich); stell(stempelL, P(58.6, -1.6), Math.PI - 0.4, { ges: "grinsen", armR: 1.7, zielR: PULT_P.clone().add(V(0.4, 2.1, 0.3)), armL: 0.4 });
  if (t > W_("stift", 46, 0.6) - 0.3) legen(STIFT, PULT_P.clone().add(V(0.5, 2.0, 0.5)), 0.4, 0, Math.PI / 2); fahrt(eio(AN(t, 46)), Q(53.8, 4.0, -5.4), Q(54.4, 3.8, -5.0), Q(59.8, 2.7, -3.2), Q(59.8, 2.7, -3.2), 46); });

// ===== Kapitel 4: 00:05 – Herr Bürgermeister =====
const KAM_PULT = (q, fov = 44) => fahrt(q, Q(54.2, 3.4, -1.8), Q(54.8, 3.4, -2.2), Q(60, 2.6, -3.6), Q(60, 2.6, -3.6), fov);
const unterschreiben = (t, pose = {}) => { pult(14 - Math.floor(kl((t - Z[47]) / 18) * 10)); stell(ich, P(60.9, -3.6), -Math.PI / 2, { ges: "begeistert", armR: 1.2, zielR: PULT_P.clone().add(V(0.3 + 0.15 * Math.sin(t * 22), 2.05, 0.2 * Math.cos(t * 17))), armL: 0.6, ...pose }); kette(ich); legen(STIFT, hand(ich).add(V(0, 0.2, 0)), 0.4, 0.4, 0.6); };
// 47 00:05 – ich unterschreibe so schnell ich kann, ohne zu lesen
sh(E[47] + 0.1, (t, q) => { mitte(t, { fw: 0.3, n: 6 }); teppich(true); S.karte("00:05", "12:05 AM"); unterschreiben(t); stell(stempel, P(57.6, -6.4), -Math.PI / 4, { ges: "schadenfroh", armL: 0.4, armR: 0.9 }); KAM_PULT(eio(AN(t, 47)), 44); });
// 48 Eis zum Frühstück – unterschrieben. Hausaufgaben verboten – unterschrieben.
sh(E[48] + 0.1, (t, q) => { mitte(t, { fw: 0.3, n: 6 }); teppich(true); unterschreiben(t, { ges: "lachen" }); const t2 = W_("hausaufgaben", 48, 0.5) - 0.1;
  zahl(t < t2 ? TXT("EIS ZUM FRÜHSTÜCK ✓", "ICE CREAM BREAKFAST ✓") : TXT("HAUSAUFGABEN VERBOTEN ✓", "HOMEWORK BANNED ✓"), PULT_P.clone().add(V(0, 3.6, 0)), t < t2 ? "#6ac8ff" : "#4ef07a", 0.9); fahrt(eio(AN(t, 48)), Q(54.6, 3.4, -5.6), Q(55.0, 3.4, -5.2), Q(60, 3.4, -3.6), Q(60, 3.6, -3.6), 46); });
// 49 Vor dem Rathaus tanzen die Kinder, die Erwachsenen starren mich an
sh(E[49] + 0.1, (t, q) => { mitte(t, { fw: 0.3, n: 8 }); teppich(true); unterschreiben(t, { ges: "froh" }); kinderTanz(t, P(54, 4.5)); [6, 7, 8].forEach((k, i) => stell(LT[k], P(51.5 - i * 1.6, -7 - i * 1.2), -Math.PI / 2 + 1.2, { ges: ["skeptisch", "geschockt", "genervt"][i], armL: 0.3, armR: 0.3 }));
  fahrt(eio(AN(t, 49)), Q(47, 4.4, 7), Q(47.6, 4.6, 5.6), Q(56, 2.8, -1), Q(56.5, 2.8, -1.5), 52); });
// 50 Sogar Papa sagt „Herr Bürgermeister“ zu mir (Verbeugung)
sh(E[50] + 0.1, (t, q) => { mitte(t, { fw: 0.3, n: 6 }); teppich(true); pult(8); stell(ich, P(60.9, -3.6), -Math.PI / 2 - 0.6, { ges: "stolz", armL: 0.4, armR: 0.4 }); kette(ich); stell(papaF, P(58.4, -6.6), Math.PI / 4 + 0.2, { ges: "froh", neig: 0.55 * Math.sin(Math.PI * AN(t, 50)), armL: 0.3, armR: 1.4, zielR: "brust" });
  fahrt(eio(AN(t, 50)), Q(54.2, 3.4, -1.2), Q(54.6, 3.4, -1.6), Q(59.6, 2.6, -5), Q(59.6, 2.6, -5), 44); });
// 51 Opa (mit Schultüte) zieht mich am Ärmel
sh(E[51] + 0.1, (t, q) => { mitte(t, { fw: 0.3, n: 6 }); teppich(true); pult(8); stell(ich, P(60.9, -3.6), -Math.PI / 2 + 0.6, { ges: "verwirrt", armL: 0.8, armR: 0.4 }); kette(ich); stell(opa, P(60.2, -1.5), Math.PI, { ges: "nervoes", armR: 1.5, zielR: hand(ich, false), armL: 1.3 }); legen(SCHULTUETE, hand(opa, false).add(V(0, 0.1, 0)), Math.PI, 0, 0.3);
  fahrt(eio(AN(t, 51)), Q(54.0, 3.4, -0.4), Q(54.6, 3.4, -0.8), Q(60.5, 2.8, -2.6), Q(60.5, 2.8, -2.6), 46); });
// 52 Ob ich die Schule abschaffen kann – nur für Erstklässler über siebzig
sh(E[52] + 0.1, (t, q) => { mitte(t, { fw: 0.3, n: 6 }); teppich(true); pult(8); stell(ich, P(60.9, -3.6), -Math.PI / 2 + 0.9, { ges: t > W_("siebzig", 52) ? "lachen" : "nachdenklich", armL: 0.4, zielR: "kinn" }); kette(ich);
  stell(opa, P(60.2, -1.9), Math.PI + 0.4, { ges: "geheimnis", armR: 1.6, zielR: "mund", handR: "offen", armL: 1.3 }); legen(SCHULTUETE, hand(opa, false).add(V(0, 0.1, 0)), Math.PI, 0, 0.3);
  if (t > W_("nur", 52, 0.5)) zahl(TXT("SCHULFREI AB 70?", "NO SCHOOL AFTER 70?"), Q(60.4, 5.6, -2.8), "#6ac8ff", 1.0); fahrt(eio(AN(t, 52)), Q(54.6, 3.4, -0.8), Q(55.2, 3.4, -1.0), Q(60.6, 3.2, -2.6), Q(60.6, 3.2, -2.6), 44); });
// 53 Mama schiebt sich durch die Menge, ihre Karte in der Hand – die Hand zittert
sh(E[53] + 0.1, (t, q) => { mitte(t, { fw: 0.2, n: 8, frei: (x, z) => Math.abs(z + 6) < 2.4 && x > 40 }); teppich(true); const u = AN(t, 53); S.geh(mama, P(44, -6), P(55.6, -6), t, Z[53], E[53] - 1, { ges: "angst", armR: 1.5, armL: 0.4 });
  if (u > 0.85) stell(mama, P(55.6, -6), Math.PI / 2, { ges: "angst", armR: 1.5 + 0.06 * Math.sin(t * 40), armL: 0.4 }); legen(KARTE_S, hand(mama).add(V(0, 0.35 + 0.03 * Math.sin(t * 40), 0)), Math.PI / 2); KARTE_S.material.map && 0;
  fahrt(eio(u), Q(48, 3.4, -11.5), Q(53, 3.4, -11), Q(48, 3.0, -6), Q(55.6, 3.0, -6), 46); });
// 54 Mama: „Was hast du da gerade unterschrieben?“
sh(E[54] + 0.1, (t, q) => { mitte(t, { fw: 0.2, n: 6 }); teppich(true); pult(4); stell(ich, P(60.9, -3.6), -Math.PI / 2 - 0.5, { ges: "nervoes", armL: 0.4, armR: 0.4 }); kette(ich); stell(mama, P(57.6, -5.8), Math.PI / 4 + 0.3, SP_(mama, { ges: "angst", armR: 1.8, handR: "zeigen", zielR: PULT_P.clone().add(V(-0.5, 2.6, -0.4)), armL: 0.4 }));
  nah(q, mama, 7.2, -2.0, 0, 44); });
// 55 Ich schaue auf den Stapel. Ganz oben, mit meiner Unterschrift: Gesetz Nummer zwei.
sh(E[55] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 4 }); teppich(true); pult(4); legen(GESETZ, PULT_P.clone().add(V(-0.2, 2.2, 0)), -Math.PI / 2, -Math.PI / 2 + 0.02); stell(ich, P(60.9, -3.6), -Math.PI / 2, { ges: "staunen", armL: 0.4, armR: 0.4, neig: 0.25, kopfNeig: 0.3 }); kette(ich);
  const g = PULT_P.clone().add(V(-0.2, 2.2, 0)), u = eio(AN(t, 55)); fahrt(u, Q(57.2, 4.6, -3.4), g.clone().add(V(-0.9, 1.8, 0)), Q(60.4, 3.2, -3.6).lerp(g, 0.2), g, lerp(44, 40, u)); });
// 56 „Wer zweimal hintereinander Pappkarton zieht, fährt um ein Uhr mit dem Bus aus der Stadt.“
sh(E[56] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 4 }); teppich(true); pult(4); const g = PULT_P.clone().add(V(-0.2, 2.2, 0)); legen(GESETZ, g, -Math.PI / 2, -Math.PI / 2 + 0.02); stell(ich, P(60.9, -3.6), -Math.PI / 2, { ges: "geschockt", armL: 0.4, armR: 0.4 }); kette(ich);
  fahrt(eio(AN(t, 56)), g.clone().add(V(-0.9, 1.8, 0)), g.clone().add(V(-0.7, 1.4, 0.05)), g, g, 40); });
// 57 Ich hatte gerade meine eigene Mama aus der Stadt geworfen.
sh(E[57] + 0.1, (t, q) => { mitte(t, { fw: 0, still: true, n: 4 }); teppich(true); pult(4); stell(ich, P(60.9, -3.6), -Math.PI / 2 - 0.4, { ges: "geschockt", zielL: "wange", zielR: "wange", handL: "offen", handR: "offen" }); kette(ich); stell(mama, P(57.6, -5.8), Math.PI / 4 + 0.3, { ges: "traurig", armL: 0.4, armR: 0.4 });
  fahrt(eio(AN(t, 57)), Q(56.8, 3.2, -1.6), Q(57.6, 3.1, -2.0), Q(60.4, 3.0, -3.6), Q(60.6, 3.0, -3.6), 40); });
// 58 Auf den Platz rollt ein Bus: vorne steht RAUS – am Steuer der neue Busfahrer
const BUS_P = P(30, 17), BUS_RY = -Math.PI / 2;
const fahrer = (f = stempel, pose = {}) => { BUS.updateMatrixWorld(true); stell(f, BUS.userData.fahrer(BUS).add(V(0, 0.35, 0)), BUS.rotation.y, { sitz: 2, ges: "schadenfroh", armL: 1.4, armR: 1.4, zielL: BW(-1.4, 3.0, 6.6), zielR: BW(-0.8, 3.0, 6.6), ...pose }); };
sh(E[58] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 0 }); const u = ease(kl((t - Z[58]) / 3.2)); bus(P(lerp(46, 30, u), 17), BUS_RY); fahrer(stempel, { ges: "schadenfroh" }); const tw = W_("steuer", 58, 0.7) - 0.4; cut(t, tw);
  if (t < tw) { fahrt(eio(anteil(t, Z[58], tw)), Q(22, 3.0, 9), Q(23, 3.2, 8.5), Q(lerp(44, 32, u), 3.6, 17), Q(lerp(44, 31, u), 3.6, 17), 50); return; } fahrt(eio(anteil(t, tw, E[58])), BW(-0.4, 3.6, 14), BW(-0.6, 3.5, 12.5), BW(-1.1, 3.2, 5), BW(-1.1, 3.2, 5), 40); });
// 59 „Abfahrt ein Uhr“, sagt Herr Stempel. „Pünktlich.“ (er lehnt sich aus der Tür, tippt auf die Uhr)
sh(E[59] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 0, frei: (x, z) => z > 12 && x > 26 }); bus(BUS_P, BUS_RY); stell(stempel, BW(2.9, 0, 6.2), BUS_RY + Math.PI / 2 + 0.4, { ges: "schadenfroh", armL: 1.4, zielL: hand(stempel).add(V(0, 0.2, 0)), armR: 1.6 }); zahl(TXT("ABFAHRT 01:00", "LEAVES AT 1:00"), BW(0, 6.4, 4), "#ffb02a", 1.1);
  fahrt(eio(AN(t, 59)), BW(5.6, 3.8, 11.5), BW(5.3, 3.7, 11.0), BW(2.6, 3.4, 5.6), BW(2.6, 3.4, 5.6), 50); });
// 60 Der ganze Platz geht einen Schritt zurück – keiner will als Nächster einsteigen
sh(E[60] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, still: true, n: 8 }); bus(BUS_P, BUS_RY); fahrer(stempel, { ges: "grinsen" }); const u = ease(kl((t - Z[60] - 0.6) / 0.8));
  [0, 1, 2, 3].forEach(i => stell(LT[i + 4], P(24 + i * 3, 11.5 - u * 2.2), Math.PI - 0.2 * (i - 1.5), { ges: "angst", armL: 0.6, armR: 0.6, lauf: u > 0 && u < 1 ? 1 : 0, phase: t * 6 }));
  fahrt(eio(AN(t, 60)), Q(28, 5.5, 0), Q(29, 5.4, 1.2), Q(30, 3, 14), Q(30, 3, 14), 50); });

// ===== Kapitel 5: 00:15 – Abgelehnt =====
const halb = (seite) => S.blatt(0.5, 1.35, (x, w, h) => { x.fillStyle = "#fbf8ee"; x.fillRect(0, 0, w, h); x.fillStyle = "#2a2430"; x.font = FONT(w * 0.17); x.textAlign = seite ? "left" : "right"; x.fillText(seite ? TXT("NR. 2", "NO. 2") : TXT("GESETZ", "LAW"), seite ? w * 0.05 : w * 0.95, h * 0.12); for (let i = 0; i < 9; i++) { x.fillStyle = "#c8c4bc"; x.fillRect(w * 0.08, h * (0.24 + i * 0.07), w * 0.84, h * 0.014); } x.strokeStyle = "#8a8070"; x.lineWidth = 6; x.beginPath(); for (let i = 0; i <= 12; i++) x.lineTo(seite ? 3 + (i % 2) * 10 : w - 3 - (i % 2) * 10, h * i / 12); x.stroke(); }, 256);
const GH = [halb(0), halb(1)];
const MEDAILLE = S.weg((() => { const g = new THREE.Group(); const b = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.05, 6, 20, Math.PI), std({ color: "#c81a2a" })); b.rotation.z = Math.PI; g.add(b); const m = zyl(0.3, 0.3, 0.06, std({ color: "#f2c21a", metalness: 0.85, roughness: 0.25 }), 20); m.rotation.x = Math.PI / 2; m.position.y = -0.5; g.add(m); return g; })());
const TABLETT = S.weg((() => { const g = new THREE.Group(); g.add(box(1.4, 0.08, 0.9, std({ color: "#c8925a" }))); const c = zyl(0.16, 0.13, 0.3, std({ color: "#ffffff" }), 12); c.position.set(-0.35, 0.19, 0); g.add(c); const h = new THREE.Mesh(new THREE.TorusGeometry(0.34, 0.14, 8, 14, Math.PI), std({ color: "#e8a040" })); h.position.set(0.3, 0.1, 0); h.rotation.x = -Math.PI / 2; g.add(h); return g; })());
const leiterZu = (a, b) => { const d = b.clone().sub(a); DLEIT.visible = true; DLEIT.position.copy(a); DLEIT.quaternion.setFromUnitVectors(V(0, 1, 0), d.clone().normalize()); DLEIT.scale.set(1, d.length() / 16, 1); };
const papaMast = (t, pose = {}) => { const m = MAST_OBEN(); stell(papaF, m.clone().add(V(-0.35, -4.2, 0)), -Math.PI / 2, { ges: "froh", armL: 3.0, armR: 3.0, zielL: m.clone().add(V(-0.1, -0.9, 0.2)), zielR: m.clone().add(V(-0.1, -0.5, -0.2)), handL: "faust", handR: "faust", ...pose }); };
const KAM_MAST = (q, fov = 40) => fahrt(q, Q(63, 16, 7), Q(64, 17, 6.4), MAST_OBEN().add(V(0, -3.8, 0)), MAST_OBEN().add(V(0, -3.4, 0)), fov);
const TREPPE = Q(65.0, 0.95, 0);
// 61 Ich renne die Rathaustreppe hoch und reiße das Gesetz in zwei Stücke
sh(E[61] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 4 }); bus(BUS_P, BUS_RY); teppich(true); const u = AN(t, 61), tr = W_("stücke", 61, 0.8) - 0.5, r = kl((t - tr) / 0.6);
  if (t < tr) { S.geh(ich, P(55, 0), TREPPE, t, Z[61], tr - 0.2, { ges: "wuetend", armL: 2.2, armR: 2.2 }, true); if (t > tr - 0.2) stell(ich, TREPPE, -Math.PI / 2, { ges: "wuetend", armL: 2.2, armR: 2.2 }); kette(ich); legen(GESETZ, hand(ich).lerp(hand(ich, false), 0.5).add(V(-0.3, 0.6, 0)), -Math.PI / 2); }
  else { stell(ich, TREPPE, -Math.PI / 2, { ges: "wuetend", armL: 2.4 + r, armR: 2.4 + r, armLz: 0.6 * r, armRz: -0.6 * r, handL: "faust", handR: "faust" }); kette(ich); GH.forEach((h, i) => legen(h, hand(ich, i === 0).add(V(-0.3, 0.6, (i ? 1 : -1) * 0.3 * r)), -Math.PI / 2, 0, (i ? 1 : -1) * 0.3 * r)); }
  fahrt(eio(u), Q(55, 3.4, 7.4), Q(57.5, 3.6, 6.4), Q(62, 3.2, 0), Q(64.6, 3.6, 0), 46); });
// 62 Stempel: „Abgelehnt. Gesetze ändert nur das Amt – und das öffnet erst am 1. Januar um neun.“
sh(E[62] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 4 }); teppich(true); stell(ich, TREPPE, -Math.PI / 2 + 0.6, { ges: "traurig", armL: 0.6, armR: 0.6 }); kette(ich); GH.forEach((h, i) => legen(h, Q(63.6 + i * 0.7, 0.35, 1.6 - i * 0.5), i, -Math.PI / 2));
  stell(stempel, P(61.2, 3.8), -Math.PI / 2 + 2.2, SP_(stempel, { ges: t < W_("amt", 62) ? "schadenfroh" : "stolz", armR: 1.7, armL: 0.4 })); if (t > W_("januar", 62) - 0.3) zahl(TXT("AMT: 1.1. – 9:00", "OFFICE: JAN 1 – 9 AM"), kopf(stempel).add(V(0, 1.3, 0)), "#d89aff", 1.0);
  fahrt(eio(AN(t, 62)), Q(55.4, 3.6, 8.6), Q(55.8, 3.6, 8.0), Q(62.6, 3.2, 2.0), Q(62.6, 3.2, 2.0), 44); });
// 63 Die Richterin nickt: „Unterschrift ist Unterschrift. Auch mit dreizehn.“
sh(E[63] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 4 }); teppich(true); stell(ich, TREPPE, -Math.PI / 2 - 0.8, { ges: "traurig", armL: 0.6, armR: 0.6 }); kette(ich);
  stell(richterin, P(61.0, -4.2), -2.43, { ges: "ernst", kopfNeig: 0.18 * Math.max(0, Math.sin((t - Z[63]) * 5)), armL: 0.4, armR: 0.4, zielR: "brust" }); fahrt(eio(AN(t, 63)), Q(57.0, 3.4, -8.8), Q(57.4, 3.4, -8.4), Q(61, 3.4, -4.2), Q(61, 3.4, -4.2), 44); });
// 64 Plan zwei: Papa ist Feuerwerk-Tester – und hat fünfhundert Raketen
const RAK_P = P(19.2, 13.2);
const FREI_R = (x, z) => x < 26 && z > 6;
sh(E[64] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 0, frei: FREI_R }); bus(BUS_P, BUS_RY); raketen(RAK_P, 0, t); stell(papaF, P(17.2, 13.8), Math.PI / 2 - 0.3, { ges: "begeistert", armR: 1.6, handR: "zeigen", zielR: RAK_P.clone().add(V(0, 1.2, 0)), armL: 0.4 });
  if (t > W_("fünfhundert", 64, 0.7) - 0.2) zahl("500", RAK_P.clone().add(V(0, 3.0, 0)), "#ff9a3a", 1.4); fahrt(eio(AN(t, 64)), Q(12.5, 3.2, 3.5), Q(13.2, 3.2, 4.4), Q(19, 2.0, 14), Q(19, 2.2, 14), 46); });
// 65 Papa: „Kein Problem! Ich blockiere den Bus.“
sh(E[65] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 0, frei: FREI_R }); bus(BUS_P, BUS_RY); fahrer(stempel, { ges: "skeptisch" }); raketen(RAK_P, 0, t); stell(papaF, P(17.2, 13.8), -0.3, SP_(papaF, { ges: "begeistert", armR: 2.5, handR: "faust", armL: 0.4 })); fahrt(eio(AN(t, 65)), Q(14.4, 3.4, 7.2), Q(14.8, 3.4, 7.8), Q(17.6, 3.2, 13.8), Q(17.6, 3.2, 13.8), 42); });
// 66 Er zündet alle fünfhundert auf einmal an
sh(E[66] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 0, frei: FREI_R }); bus(BUS_P, BUS_RY); const u = kl((t - W_("angezündet", 66, 0.5)) / 1.4); raketen(RAK_P, u * 0.12, t); stell(papaF, P(17.6, 13.6).add(V(0, 3.5 * u * u, 0)), Math.PI / 2 - 0.3, { ges: u > 0.3 ? "panik" : "begeistert", armR: 1.2, armL: 1.2, zielR: RAK_P.clone().add(V(0, 1.0 + 3.5 * u * u, 0)), handR: "faust" });
  if (u > 0) { Al.rauch(t, true, { x: RAK_P.x, y: RAK_P.y + 0.6, z: RAK_P.z, t0: W_("angezündet", 66, 0.5) - 0.2 }); M.ruf(3, TXT("ZISCH!", "FSSSH!"), RAK_P.clone().add(V(1, 3.4, 0)), kl(u * 1.2, 0, 1), 1.0); }
  fahrt(eio(AN(t, 66)), Q(11.5, 3.0, 4.8), Q(12.0, 3.6, 5.6), Q(19, 2.4, 13.4), Q(19, 4.8, 13.4), 50); });
// 67 Der Bus bewegt sich keinen Zentimeter – aber Papa landet auf dem Rathausdach, am Fahnenmast
sh(E[67] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 0, frei: FREI_R }); const ta = W_("aber", 67, 0.4) - 0.1; cut(t, ta);
  if (t < ta) { bus(BUS_P, BUS_RY); fahrer(stempel, { ges: "grinsen" }); Al.rauch(t, true, { x: RAK_P.x, y: RAK_P.y + 1, z: RAK_P.z, t0: Z[66], staerke: 0.45 }); raketen(RAK_P, 0.5 + 0.5 * anteil(t, Z[67], ta), t); fahrt(eio(anteil(t, Z[67], ta)), BW(-4.5, 3.6, 15.5), BW(-4.4, 3.6, 14.5), BW(-1.1, 3.4, 5), BW(-1.1, 3.4, 5), 44); return; }
  papaMast(t, { ges: "schwindelig" }); MAST.userData.flagge.rotation.y = 0.2 * Math.sin(t * 3); KAM_MAST(eio(anteil(t, ta, E[67]))); });
// 68 „Kein Problem!“, ruft er von oben
sh(E[68] + 0.1, (t, q) => { platz(t, { schnee: 0.5 }); papaMast(t, { ges: "lachen", armR: winken(t), zielR: null, handR: "offen", spricht: true }); M.ruf(4, TXT("KEIN PROBLEM!", "NO PROBLEM!"), MAST_OBEN().add(V(-1.5, -1.2, 2)), kl((t - Z[68]) / 1.8, 0, 1), 1.0, "#ffffff"); KAM_MAST(0.8 + 0.2 * AN(t, 68), 36); });
// 69 Die Feuerwehrfrau holt ihn mit der Drehleiter · Plan drei: Opa ist Schülerlotse und stellt sich mit der Kelle vor den Bus
sh(E[69] + 0.1, (t, q) => { const tp = W_("plan", 69, 0.4) - 0.15; cut(t, tp);
  if (t < tp) { platz(t, { schnee: 0.5 }); legen(FWA, P(62.5, 10), Math.PI / 2 + 0.4); const a = Q(63, 3.8, 9.6), b = MAST_OBEN().add(V(-0.8, -6.5, 1.0)); leiterZu(a, b); const u = kl(anteil(t, Z[69], tp) * 1.4);
    papaMast(t, { ges: "froh", armR: 2.0 }); stell(feuerwehrfrau, a.clone().lerp(b, 0.55 + 0.4 * u).add(V(0, 0.1, 0)), -Math.PI / 2 + 0.3, { ges: "anstrengung", armL: 2.8, armR: 2.0 + 0.6 * Math.sin(t * 5) });
    fahrt(eio(anteil(t, Z[69], tp)), Q(48, 8, 18), Q(49, 9, 17), Q(68, 12, 4), Q(70, 14, 3), 48); return; }
  mitte(t, { fw: 0, bus: true, n: 4 }); bus(BUS_P, BUS_RY); fahrer(stempel, { ges: "skeptisch" }); stell(opaL, P(19.4, 17), Math.PI / 2, { ges: "stolz", armR: 2.8, armL: 0.4 }); legen(KELLE, hand(opaL).add(V(0, -0.2, 0)), Math.PI / 2);
  fahrt(eio(anteil(t, tp, E[69])), Q(12.5, 3.0, 12.5), Q(13, 3.0, 13.2), Q(20, 3.2, 17), Q(20, 3.4, 17), 46); });
// 70 „Schülerlotsen gelten nur auf dem Schulweg“, sagt Stempel. „Abgelehnt.“
sh(E[70] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 4 }); bus(BUS_P, BUS_RY); fahrer(stempel, { ges: t > W_("abgelehnt", 70) - 0.3 ? "schadenfroh" : "skeptisch", spricht: true }); stell(opaL, P(19.4, 17), Math.PI / 2, { ges: t > W_("abgelehnt", 70) ? "traurig" : "stolz", armR: t > W_("abgelehnt", 70) ? 0.4 : 2.8, armL: 0.4 }); legen(KELLE, hand(opaL).add(V(0, -0.2, 0)), Math.PI / 2);
  if (t > W_("abgelehnt", 70) - 0.1) M.ruf(5, TXT("ABGELEHNT!", "DENIED!"), BW(-1, 6.6, 8), kl((t - W_("abgelehnt", 70)) / 1.4, 0, 1), 1.0, "#ff6a6a"); fahrt(eio(AN(t, 70)), BW(-3.4, 3.6, 17.5), BW(-3.2, 3.6, 16.5), BW(-1.0, 3.4, 6), BW(-1.0, 3.4, 6), 46); });
// 71 Plan vier: Mama versteckt sich in Kalles Kiosk hinter den Chips, Toni (aus dem Büro abgehauen) hält Wache
const kioskVersteck = (t, o = {}) => { kiosk(t); stell(kalle, KP(-8.4, 0.9, -13.2), 0.3, { ges: "nervoes", armL: 0.4, armR: 0.4 }); stell(mama, KP(-3.6, 0.9 - (o.auf ? 0 : 0.9), -13.4), 0, { ges: o.auf ? "geschockt" : "angst", neig: o.auf ? 0 : 0.4, armL: 1.3, armR: 1.3, zielL: "mund", handL: "offen" });
  stell(toni, KP(-5.2, 2.6, -10.2), 0, { ges: "ernst", armL: 0.4, armR: 0.4, ...o.toni }); };
sh(E[71] + 0.1, (t, q) => { const tt = W_("toni", 71, 0.5) - 0.1; cut(t, tt); kioskVersteck(t, { toni: t < tt ? { ges: "nervoes" } : { ges: "stolz", zielL: "huefte", zielR: "huefte" } }); if (t < tt) fahrt(eio(anteil(t, Z[71], tt)), KP(-2.6, 3.8, -4), KP(-2.8, 3.8, -4.6), KP(-3.6, 3.2, -13), KP(-3.6, 3.0, -13), 40); else fahrt(eio(anteil(t, tt, E[71])), KP(-4.0, 3.4, -4.6), KP(-4.4, 3.4, -5.4), KP(-5.2, 3.6, -10.2), KP(-5.2, 3.6, -10.2), 42); });
// 72 Dann klopft es (Stempel vorn an der Klappe)
sh(E[72] + 0.1, (t, q) => { kioskVersteck(t, { toni: { ges: "angst" } }); stell(stempel, KP(-5.0, 0, -7.4), Math.PI, { ges: "ernst", armR: 1.6 + 0.3 * Math.max(0, Math.sin((t - Z[72]) * 12)), zielR: KP(-5.0, 2.4, -9.3), handR: "faust", armL: 0.4 });
  M.ruf(3, TXT("KLOPF KLOPF", "KNOCK KNOCK"), KP(-5, 5.4, -8.4), kl((t - Z[72]) / 1.6, 0, 1), 1.0, "#ffffff"); fahrt(eio(AN(t, 72)), KP(2.6, 3.6, -3), KP(2.0, 3.6, -3.4), KP(-4.6, 3.0, -9), KP(-4.6, 3.0, -9), 44); });
// 73 Toni erschrickt – der Toast schießt durch die Klappe, mitten in Stempels Gesicht
sh(E[73] + 0.1, (t, q) => { kioskVersteck(t, { toni: { ges: "geschockt", armL: 2.4, armR: 2.4 } }); stell(stempel, KP(-5.0, 0, -7.4), Math.PI, { ges: "ernst", armL: 0.4, armR: 0.4 }); const tg = W_("gesicht", 73, 0.6) - 0.5, u = kl((t - tg) / 0.45);
  if (u < 1) toastFlug(kopf(toni).add(V(0, 0.2, 0)), kopf(stempel).add(V(0, 0, 0.45)), u, 0.6); else legen(TOAST, kopf(stempel).add(V(0, 0, 0.45)), 0); if (u >= 1) M.ruf(4, "PLING!", kopf(stempel).add(V(0.5, 1.4, 0.5)), kl((t - tg - 0.45) / 1.2, 0, 1), 0.9);
  fahrt(eio(AN(t, 73)), KP(-0.4, 3.4, -3.4), KP(-0.6, 3.4, -3.8), KP(-5, 3.6, -8.6), KP(-5, 3.6, -8.6), 44); });
// 74 „Gefunden“, sagt Herr Stempel (Toast im Gesicht, Mama taucht auf)
sh(E[74] + 0.1, (t, q) => { kioskVersteck(t, { auf: true, toni: { ges: "peinlich" } }); stell(stempel, KP(-5.6, 0, -6.6), 0.25, SP_(stempel, { ges: "stolz", armL: 1.9, handL: "zeigen", zielL: kopf(mama), armR: 0.4 })); legen(TOAST, kopf(stempel).add(V(Math.sin(0.25) * 0.5, 0.05, Math.cos(0.25) * 0.5)), 0.25, 0.15);
  fahrt(eio(AN(t, 74)), KP(-3.6, 3.8, 1.8), KP(-3.8, 3.8, 1.0), KP(-5.0, 3.4, -8.2), KP(-5.0, 3.4, -8.2), 46); });
// 75 00:50 – Mama sitzt im Bus, ganz hinten, mit unserer Blechdose (daneben prellt einer stur seinen Ball)
const mamaHinten = (pose = {}) => { BUS.updateMatrixWorld(true); stell(mama, BUS.userData.hinten(BUS).add(V(0, 0.35, 0)), BUS.rotation.y + Math.PI, { sitz: 2, ges: "traurig", armL: 1.2, armR: 1.2, handL: "offen", handR: "offen", ...pose }); legen(DOSE, hand(mama).lerp(hand(mama, false), 0.5).add(V(0, -0.1, 0)), 0); };
sh(E[75] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 4 }); bus(BUS_P, BUS_RY); S.karte("00:50", "12:50 AM"); mamaHinten(); M.trainiert(t, LT[3], BW(4.2, 0, -3), BUS_RY + Math.PI / 2, { t0: Z[75], gr: 0.7 });
  fahrt(eio(AN(t, 75)), BW(0.8, 4.4, -16), BW(1.0, 4.2, -14.5), BW(1.1, 3.4, -6.4), BW(1.1, 3.4, -6.4), 42); });
// 76 Mama: „Pass auf Opa auf. Und auf Papa.“ (durch die Heckscheibe)
sh(E[76] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 4 }); bus(BUS_P, BUS_RY); mamaHinten({ spricht: true, ges: "weinen" }); stell(ich, BW(0.8, 0, -10.6), BUS_RY, { ges: "weinen", armL: 2.4, armR: 2.4, zielL: BW(0.4, 4.0, -8.0), zielR: BW(1.4, 4.0, -8.0), handL: "offen", handR: "offen" }); kette(ich);
  fahrt(eio(AN(t, 76)), BW(2.6, 4.0, -15.2), BW(2.4, 4.0, -14.6), BW(1.1, 3.6, -7), BW(1.1, 3.6, -7), 44); });
// 77 Opa setzt sich mit seiner Schultüte an den Bordstein und sagt gar nichts mehr
sh(E[77] + 0.1, (t, q) => { strasse(t, { mitte: BD.pos(0, 0, 14) }); bus(BUS_P, BUS_RY); stell(opaL, BD.pos(6.6, 0.62, 13), -Math.PI / 2, { sitz: 2, ges: "traurig", armL: 1.3, armR: 1.1, kopfNeig: 0.3 }); legen(SCHULTUETE, hand(opaL, false).add(V(0, 0.2, 0)), -Math.PI / 2, 0, 0.5);
  fahrt(eio(AN(t, 77)), BD.pos(-1.5, 2.6, 6), BD.pos(-1.0, 2.8, 7.4), BD.pos(6.6, 1.8, 13), BD.pos(6.6, 2.0, 13), 44); });
// 78 Herr Stempel beugt sich zu mir herunter
const SZENE_K = (t) => { mitte(t, { fw: 0, bus: true, n: 4 }); bus(BUS_P, BUS_RY); teppich(true); };
sh(E[78] + 0.1, (t, q) => { SZENE_K(t); stell(ich, P(54, 3.4), Math.PI / 2 + 0.9, { ges: "traurig", armL: 0.4, armR: 0.4 }); kette(ich); stell(stempel, P(52.2, 5.2), Math.PI / 2 - 0.7, { ges: "grinsen", neig: 0.6 * ease(AN(t, 78)), armL: 0.4, armR: 0.6 });
  fahrt(eio(AN(t, 78)), Q(57.4, 3.2, 10.0), Q(57.0, 3.2, 9.4), Q(53, 3.0, 4.2), Q(53, 2.8, 4.2), 44); });
// 79 Stempel: „Gib mir die Kette. Dann bin ich wieder Bürgermeister. Und ein Bürgermeister darf einen Fahrgast aussteigen lassen.“
sh(E[79] + 0.1, (t, q) => { SZENE_K(t); stell(ich, P(54, 3.4), Math.PI / 2 + 0.9, { ges: "nervoes", armL: 1.2, armR: 1.2, zielL: "brust", zielR: "brust" }); kette(ich); stell(stempel, P(52.2, 5.2), Math.PI / 2 - 0.7, SP_(stempel, { ges: "geheimnis", neig: 0.55, armR: 1.4, handR: "offen", zielR: kopf(ich).add(V(-0.4, -1.4, 0.6)), armL: 0.4 }));
  nah(q, stempel, 5.6, -1.4, -0.3, 40); });
// 80 Dann wäre er Bürgermeister – mit seiner Metallkarte, für immer. Jeder im Pappkarton bliebe im Pappkarton.
sh(E[80] + 0.1, (t, q) => { SZENE_K(t); const tj = W_("jeder", 80, 0.55) - 0.1; cut(t, tj);
  if (t < tj) { zahl(TXT("FÜR IMMER: STEMPEL", "FOREVER: STEMPEL"), LRW(0, LU.knopfY + 2.6, 0), "#d89aff", 3.4); stell(stempel, P(38.5, -3), Math.PI / 2 + 0.3, { ges: "schadenfroh", armL: 0.4, armR: 0.9 }); fahrt(eio(anteil(t, Z[80], tj)), Q(28, 5, 4), Q(29, 5.6, 3.4), Q(42, 9, -8), Q(42, 10, -8), 48); return; }
  kiosk(t); stell(papa, PKW(-1.4, 0, 4.6), PK.rotation.y + 0.2, { ges: "traurig", armL: 0.4, armR: 0.4 }); [6, 7, 8].forEach((k, i) => stell(LT[k], PKW(-5.5 + i * 4.6, 0, 7.5), PK.rotation.y + (i - 1) * 0.3, { ges: "traurig", armL: 0.3, armR: 0.3 }));
  fahrt(eio(anteil(t, tj, E[80])), PKW(0.5, 5.0, 21), PKW(0.5, 4.4, 19), PKW(0, 3, 4), PKW(0, 3, 4), 50); });
// 81 Oder ich sage allen die Wahrheit – dann bin ich der Betrüger. Und wer betrügt, wohnt im Pappkarton.
sh(E[81] + 0.1, (t, q) => { SZENE_K(t); const s = LRW(0, 0.75, 3.75); stell(ich, LRW(-1.8, 0, 6.0), -Math.PI / 2 + Math.PI, { ges: "nachdenklich", armL: 0.4, zielR: "kinn" }); kette(ich);
  fahrt(eio(AN(t, 81)), s.clone().add(V(-5.6, 2.2, -2.6)), s.clone().add(V(-5.0, 1.8, -2.2)), s.clone().add(V(0, 0.8, 0)), s.clone().add(V(0, 0.5, 0)), 56); });
// 82 00:58 – der Bus lässt den Motor an
sh(E[82] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 0, frei: (x, z) => z > 5 && x > 20 }); bus(BUS_P, BUS_RY); S.karte("00:58", "12:58 AM"); fahrer(stempel, { ges: "schadenfroh" }); mamaHinten(); const ex = BW(1.4, 1.0, -8.4); Al.rauch(t, t > W_("motor", 82, 0.5), { x: ex.x, y: ex.y, z: ex.z, t0: W_("motor", 82, 0.5), staerke: 0.6 });
  fahrt(eio(AN(t, 82)), BW(-9, 3.4, -10), BW(-8.4, 3.4, -9.4), BW(0, 2.6, -4), BW(0, 2.6, -4), 48); });

// ===== Kapitel 6: 00:58 – Die Wahrheit =====
const ICH_W = P(54, 3.4), REP_P = P(56.2, 5.6);
const F2 = await import("../figuren2d.js"), NP2 = { phase: 0, lauf: 0, renn: 0, sitz: 0, liegen: 0, kopfNeig: 0, kopfDreh: 0, armL: 0, armR: 0, armLz: 0, armRz: 0, huepf: 0, atmen: 0, neig: 0, kipp: 0, seite: 0, hinten: false, blinzeln: false };
const LWT = tafel(12, 6.75, () => {}, 1024); LWT.position.z = 0.29; LW.add(LWT); let LW_K = null;
// Leinwand-Bild: mein Gesicht (gezeichnet wie die Figur, Mikrofon in der Hand) oder der Zettel STEMPEL; reine Funktion des Modus
const lwZeige = (modus, ges = "ernst") => { const k = modus + ":" + ges; LWT.visible = modus !== "aus"; LW.userData.aus.visible = modus === "aus"; if (k === LW_K || modus === "aus") return; LW_K = k;
  LWT.userData.zeichne((x, w, h) => { const g = x.createRadialGradient(w / 2, h * 0.45, 10, w / 2, h * 0.45, w * 0.6); g.addColorStop(0, "#3a5a9a"); g.addColorStop(1, "#141c34"); x.fillStyle = g; x.fillRect(0, 0, w, h);
    if (modus === "gesicht") { const sp = F2.spec({ ...ICH, haelt: "mikrofon" }), pp = { ...NP2, ges, armR: 1.5, armL: 0.2 }, G = F2.layout(sp, pp), sc = h / 520; x.save(); x.setTransform(sc, 0, 0, sc, w / 2 - G.kopf[0] * sc, h * 0.4 - G.kopf[1] * sc); F2.zeichneFigur(x, sp, pp, 0.3); x.restore(); }
    else { x.save(); x.translate(w / 2, h * 0.46); x.rotate(-0.05); x.fillStyle = "#fff59a"; x.fillRect(-w * 0.3, -h * 0.2, w * 0.6, h * 0.4); x.fillStyle = "#4a2a7a"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = FONT(h * 0.17); x.fillText("STEMPEL", 0, h * 0.01, w * 0.55); x.restore(); }
    x.fillStyle = "#d81a2a"; x.fillRect(0, h * 0.86, w, h * 0.14); x.fillStyle = "#ffffff"; x.font = FONT(h * 0.075); x.textAlign = "left"; x.textBaseline = "middle"; x.fillText(TXT("● LIVE  ·  RATHAUSPLATZ  ·  SILVESTER", "● LIVE  ·  TOWN SQUARE  ·  NEW YEAR'S EVE"), w * 0.03, h * 0.93, w * 0.94); }); };
const screen = (f, ges = "ernst") => lwZeige("gesicht", ges);
const KAM_LW = (q, fov = 62) => fahrt(q, Q(42.6, 2.8, -0.8), Q(43.2, 2.9, -0.5), Q(60.5, 8.2, 6.6), Q(60.5, 8.4, 6.8), fov);   // ich vorn, dahinter Rathaus mit Leinwand
// 83 Ich gebe ihm die Kette nicht (halte sie fest, schüttle den Kopf)
sh(E[83] + 0.1, (t, q) => { SZENE_K(t); stell(ich, ICH_W, Math.PI / 2 + 0.9, { ges: "wuetend", armL: 1.3, armR: 1.3, zielL: "brust", zielR: "brust", handL: "faust", handR: "faust", kopfDreh: 0.35 * Math.sin((t - Z[83]) * 9) * kl(1 - (t - Z[83]) / 2) }); kette(ich);
  stell(stempel, P(52.2, 5.2), Math.PI / 2 - 0.7, { ges: "genervt", neig: 0.4, armR: 1.4, handR: "offen", zielR: kopf(ich).add(V(-0.5, -1.4, 0.6)), armL: 0.4 }); nah(q, ich, 6.2, 1.6, 0, 42); });
// 84 Ich nehme der Reporterin das Mikrofon aus der Hand – auf der großen Leinwand am Rathaus: mein Gesicht
sh(E[84] + 0.1, (t, q) => { SZENE_K(t); const tg = W_("genommen", 84, 0.4), tl = W_("leinwand", 84, 0.6) - 0.2; cut(t, tl); const hat = t > tg;
  stell(hat ? ichM : ich, ICH_W, hat ? -Math.PI / 2 + 0.2 : 0.6, { ges: "ernst", armR: hat ? 1.7 : 1.4, zielR: hat ? "mund" : hand(reporterin), armL: 0.4 }); kette(hat ? ichM : ich);
  stell(reporterin, REP_P, Math.PI + 0.4, { ges: hat ? "geschockt" : "reden", armR: hat ? 1.2 : 1.6, armL: 0.4 });
  if (t > tl) { screen(ichM); KAM_LW(eio(anteil(t, tl, E[84]))); return; } fahrt(eio(anteil(t, Z[84], tl)), Q(51.4, 3.4, 9.6), Q(51.8, 3.4, 9.0), Q(55, 3.2, 4.4), Q(55, 3.2, 4.4), 42); });
// 85 „Ich habe betrogen. Meine Karte ist aus Metall. Sie hing im Losrad an einem Magneten.“
sh(E[85] + 0.1, (t, q) => { SZENE_K(t); stell(ichM, ICH_W, -Math.PI / 2 + 0.2, SP_(ichM, { ges: "traurig", armR: 1.7, zielR: "mund", armL: 0.4 })); kette(ichM); screen(ichM, Math.floor(t * 6) % 2 ? "reden" : "traurig"); stell(reporterin, REP_P, Math.PI + 0.4, { ges: "staunen", armL: 0.4, armR: 0.4 });
  const tw = W_("metall", 85, 0.5) - 0.2; cut(t, tw); if (t < tw) { nah(q, ichM, 6.0, -0.8, 0, 42); return; } KAM_LW(0.5 + 0.5 * eio(anteil(t, tw, E[85])), 44); });
// 86 Der ganze Platz wird still. Sogar das Feuerwerk.
sh(E[86] + 0.1, (t, q) => { mitte(t, { fw: kl(1 - (t - Z[86]) / 1.8) * 0.8, bus: true, still: true }); bus(BUS_P, BUS_RY); teppich(true); stell(ichM, ICH_W, -Math.PI / 2 + 0.2, { ges: "traurig", armR: 1.7, zielR: "mund", armL: 0.4 }); kette(ichM); screen(ichM, "traurig");
  fahrt(eio(AN(t, 86)), Q(60, 7.5, 5.5), Q(60.5, 8.5, 6), Q(34, 3.0, 2), Q(34, 3.0, 2), 54); });
// 87 Ich halte den Zettel aus meiner Tasche hoch: STEMPEL. Sieben Jahre lang dieselbe Karte.
sh(E[87] + 0.1, (t, q) => { SZENE_K(t); const th = W_("hochgehalten", 87, 0.4) - 0.3, a = ease(kl((t - th) / 0.5)); stell(ichM, ICH_W, -Math.PI / 2 + 0.2, { ges: "ernst", armR: 1.7, zielR: "mund", armL: 0.4 + 2.4 * a }); kette(ichM);
  ichM.updateMatrixWorld(true); NAMEZ.visible = true; NAMEZ.position.copy(hand(ichM, false)).add(V(0, 0.35, 0)); NAMEZ.rotation.set(0, ichM.rotation.y, 0); if (a > 0.5) lwZeige("zettel"); else screen(ichM);
  if (t > W_("sieben", 87, 0.6)) zahl(TXT("7 JAHRE", "7 YEARS"), kopf(ichM).add(V(0, 1.5, 0)), "#d89aff", 1.1); KAM_LW(0.6 + 0.4 * eio(AN(t, 87)), 42); });
// 88 „Sieben Jahre?“ – erst einer, dann noch einer, dann der ganze Platz
sh(E[88] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, jubel: true, n: 8 }); bus(BUS_P, BUS_RY); const rufe = [W_("gerufen", 88, 0.3), W_("noch", 88, 0.5), W_("platz", 88, 0.8)];
  rufe.forEach((a, i) => M.ruf(3 + i, TXT("SIEBEN JAHRE?!", "SEVEN YEARS?!"), [Q(30, 7, 6), Q(26, 8, -6), Q(33, 10, 0)][i], kl((t - a) / 2.2, 0, 1), [0.9, 1.1, 1.6][i], "#ffffff"));
  fahrt(eio(AN(t, 88)), Q(52, 6, 1), Q(50, 7.5, 1.5), Q(30, 3.5, 1), Q(30, 3.5, 1), 56); });
// 89 Stempel: „Abgelehnt!“
sh(E[89] + 0.1, (t, q) => { SZENE_K(t); stell(stempel, P(52.2, 5.2), Math.PI / 2 + 0.6, SP_(stempel, { ges: "wuetend", armL: 2.4, armR: 2.4, handL: "faust", handR: "faust", huepf: 0.15 * Math.abs(Math.sin(t * 8)) })); M.ruf(5, TXT("ABGELEHNT!", "DENIED!"), kopf(stempel).add(V(0.2, 1.5, 0)), kl((t - Z[89]) / 1.4, 0, 1), 1.0, "#ff6a6a");
  nah(q, stempel, 6.0, 1.0, 0, 42); });
// 90 Aber auf dem Losrad steht es in seiner eigenen Schrift: Bei Betrug neu losen. Der rote Knopf. Ganz oben.
sh(E[90] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 0 }); const u = eio(AN(t, 90)); fahrt(u, Q(33.5, 3.0, -3), Q(37, 10, -5.6), Q(43, lerp(2, 14, u), -8), Q(44, 14.2, -8), lerp(54, 36, u)); });
// 91 Und der Bus fährt los
sh(E[91] + 0.1, (t, q) => { mitte(t, { fw: 0, bus: true, n: 0, still: true, frei: (x, z) => z > 4 && x > 30 }); const u = kl((t - Z[91]) / 3.4); bus(P(30 - 18 * u * u, 17), BUS_RY); fahrer(stempel, { ges: "schadenfroh" }); mamaHinten(); Al.rauch(t, true, { x: BW(1.4, 1, -8.4).x, y: 1.2, z: BW(1.4, 1, -8.4).z, t0: Z[91] - 1, staerke: 0.6 });
  fahrt(eio(AN(t, 91)), Q(38, 6.4, 4), Q(37, 6.4, 4.6), Q(28 - 14 * u * u, 3, 17), Q(26 - 14 * u * u, 3, 17), 50); });
// 92 Ich renne – durch die Menge, über den roten Teppich, auf das Losrad
sh(E[92] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 6, still: true }); teppich(true); const u = AN(t, 92), p = u < 0.55 ? P(lerp(56, 48.6, u / 0.55), 0) : P(lerp(48.6, 46.6, (u - 0.55) / 0.45), lerp(0, -3.4, (u - 0.55) / 0.45)); stell(ichM, p, u < 0.55 ? -Math.PI / 2 : -Math.PI / 2 - 0.9, { renn: 1, phase: t * 10, ges: "anstrengung", armR: 1.6, zielR: "mund", armL: 0.4 });
  if (u > 0.85) stell(ichM, LRW(-3.2, 1.25 * kl((u - 0.85) / 0.1), 4.4), -Math.PI / 2 + 0.6, { ges: "anstrengung", armL: 2.6, armR: 2.6 }); kette(ichM); fahrt(eio(u), Q(56, 3.6, 7.5), Q(50, 3.6, 7.5), Q(52, 2.6, 0), Q(46, 3, -4), 50); });
// 93 Sechs Meter. Das Gold ist glatt vom Schnee. Zweimal rutsche ich ab.
const KLETTER = (t, i) => { const u = AN(t, i), ab = (a, b, x) => kl((x - a) / (b - a)); let h = 1.3 + 7.5 * u; h -= 2.0 * ab(0.38, 0.45, u) * (1 - ab(0.45, 0.6, u)) + 2.0 * ab(0.7, 0.76, u) * (1 - ab(0.76, 0.92, u)); return h; };
sh(E[93] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 0 }); const h = KLETTER(t, 93), rutsch = (AN(t, 93) > 0.38 && AN(t, 93) < 0.5) || (AN(t, 93) > 0.7 && AN(t, 93) < 0.8);
  stell(ichM, LRW(-4.6, h, 2.4), -Math.PI / 2 + 0.25, { ges: rutsch ? "panik" : "anstrengung", armL: rutsch ? 2.9 : 2.7 + 0.3 * Math.sin(t * 6), armR: rutsch ? 2.2 : 2.7 - 0.3 * Math.sin(t * 6), handL: "faust", handR: "faust", lauf: rutsch ? 0 : 0.5, phase: t * 6 }); kette(ichM);
  if (rutsch) M.ruf(3, TXT("RUTSCH!", "SLIP!"), LRW(-4.6, h + 3.2, 3.4), (AN(t, 93) - (AN(t, 93) < 0.6 ? 0.38 : 0.7)) / 0.12, 0.9, "#ffffff"); fahrt(eio(AN(t, 93)), LRW(-6, 4, 11), LRW(-6.5, 8, 11.5), LRW(-4.6, h + 1.8, 2.4), LRW(-4.6, h + 2, 2.4), 48); });
// 94 Der Bus ist schon an der Bäckerei – noch dreihundert Meter bis zum Ortsschild
sh(E[94] + 0.1, (t, q) => { strasse(t, { mitte: BD.pos(0, 0, -92) }); const z = lerp(-84, -100, AN(t, 94)); bus(BD.pos(3, 0.05, z), Math.PI); fahrer(stempel, { ges: "schadenfroh" }); mamaHinten(); zahl(TXT("NOCH 300 M", "300 M LEFT"), BD.pos(3, 8.4, z - 2), "#ffb02a", 1.3);
  fahrt(eio(AN(t, 94)), BD.pos(-4.4, 3.0, -112), BD.pos(-4.2, 3.0, -110), BD.pos(2, 3, z + 2), BD.pos(2, 3, z), 50); });
// 95 Stempel hupt zweimal – als würde er winken
sh(E[95] + 0.1, (t, q) => { strasse(t, { mitte: BD.pos(0, 0, -100) }); const z = lerp(-100, -106, AN(t, 95)); bus(BD.pos(3, 0.05, z), Math.PI); fahrer(stempel, { ges: "schadenfroh", armR: t > W_("winken", 95, 0.5) ? winken(t) : 1.4, zielR: t > W_("winken", 95, 0.5) ? null : BW(-0.8, 3.0, 6.6) });
  [W_("gehupt", 95, 0.3), W_("zweimal", 95, 0.5)].forEach((a, i) => M.ruf(3 + i, TXT("HUP!", "HONK!"), BW(i ? 1.6 : -1.6, 6.8, 8.6), kl((t - a) / 1.0, 0, 1), 1.0, "#ffd23a"));
  fahrt(eio(AN(t, 95)), BW(-0.4, 3.8, 15), BW(-0.6, 3.8, 14), BW(-1.1, 3.4, 5.2), BW(-1.1, 3.4, 5.2), 42); });
// 96 Ich hänge ganz oben am Rad, die Hand ausgestreckt – der Knopf ist einen halben Meter zu weit weg
const BH = LU.knopfY - 0.7, haengen = (t, a = 0, pose = {}) => { const bar = LRW(-1.5, BH - 0.15, 0); stell(ichM, LRW(-1.5, BH - 3.4, 0.4), -Math.PI / 2, { ges: "anstrengung", armL: 3.0, zielL: bar, handL: "faust", armR: 2.6, zielR: LRW(-0.4 + 0.25 * Math.sin(t * 3), LU.knopfY, 0.2), handR: "offen", ...pose }); kette(ichM); };
sh(E[96] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 0 }); haengen(t); if (t > W_("halben", 96, 0.6)) zahl(TXT("50 CM", "50 CM"), LRW(-0.7, LU.knopfY + 0.9, 0.4), "#ffffff", 0.8);
  fahrt(eio(AN(t, 96)), LRW(-0.4, BH - 0.4, 7.2), LRW(-0.6, BH - 0.6, 6.4), LRW(-0.9, BH - 1.2, 0), LRW(-0.9, BH - 1.0, 0), 42); });
// 97 Unten steht Toni und schaut zu mir hoch
sh(E[97] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 0 }); haengen(t); stell(toni, LRW(1.0, 1.25, 4.8), -Math.PI / 2 + 0.3, { ges: "nervoes", armL: 0.4, armR: 0.4, kopfNeig: -0.35 }); fahrt(eio(AN(t, 97)), LRW(2.0, 2.0, 9.2), LRW(1.8, 1.8, 8.6), LRW(0.2, 5.5, 2), LRW(-0.4, 7.0, 1), 56); });
// 98 Hinter Toni explodiert eine von Papas Raketen (Papa unten, Schutzbrille)
sh(E[98] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 0 }); haengen(t); const te = W_("explodiert", 98, 0.6) - 0.15; stell(toni, LRW(1.0, 1.25, 4.8), -Math.PI / 2 + 0.3, { ges: "nervoes", armL: 0.4, armR: 0.4, kopfNeig: -0.35 }); stell(papaF, LRW(6.4, 0, 12.5), -Math.PI / 2 - 0.6, { ges: t > te ? "peinlich" : "begeistert", armR: 1.6, armL: 0.4 });
  if (t > te) { FW.setzen(t - te + 2.62 * 0, LRW(3.2, -22, 7.0), 0.7, 1); M.ruf(4, TXT("BUMM!", "BOOM!"), LRW(3.2, 5.8, 7.4), kl((t - te) / 1.2, 0, 1), 1.2, "#ffd23a"); } fahrt(eio(AN(t, 98)), LRW(-1.8, 3.2, 14), LRW(-1.6, 3.2, 13.2), LRW(1.6, 2.6, 5.6), LRW(1.6, 2.6, 5.6), 46); });
// 99 Toni erschrickt sich so
sh(E[99] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 0 }); stell(toni, LRW(1.0, 1.25, 4.8), -Math.PI / 2 + 0.2, { ges: "geschockt", armL: 2.4, armR: 2.4, handL: "offen", handR: "offen", huepf: 0.3 * Math.max(0, Math.sin((t - Z[99]) * 6)) }); nah(q, toni, 5.6, -0.6, -0.3, 42); });
// 100 Pling.
sh(E[100] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 0 }); stell(toni, LRW(1.0, 1.25, 4.8), -Math.PI / 2 + 0.2, { ges: "panik", armL: 2.6, armR: 2.6, handL: "offen", handR: "offen" }); const u = kl((t - Z[100]) / 0.6); toastFlug(kopf(toni).add(V(0, 0.4, 0)), kopf(toni).add(V(0, 2.6, 0)), u * 0.5, 0.2);
  M.ruf(5, "PLING!", kopf(toni).add(V(0.6, 1.6, 0)), kl((t - Z[100]) / 1.0, 0, 1), 1.2, "#ffd23a"); nah(q, toni, 6.4, -0.6, 0.2, 42); });
// 101 Der Toast fliegt quer über den Platz – und trifft den roten Knopf
const TOAST_A = () => kopf(toni).add(V(0, 1.4, 0)), KNOPF = () => LRW(0, LU.knopfY + 0.3, 0);
sh(E[101] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 0 }); haengen(t, 0, { ges: t > W_("knopf", 101, 0.3) ? "begeistert" : "staunen" }); stell(toni, LRW(1.0, 1.25, 4.8), -Math.PI / 2 + 0.2, { ges: "staunen", armL: 2.0, armR: 2.0 }); const th = W_("getroffen", 101, 0.5), u = kl((t - Z[101] - 0.2) / (th - Z[101] - 0.2));
  if (u < 1) toastFlug(TOAST_A(), KNOPF(), u, 5); else { legen(TOAST, KNOPF().add(V(0, 0.4, 0)), 0, 0.4); LU.druck(ease(kl((t - th) / 0.25))); M.ruf(3, TXT("KLICK!", "CLICK!"), KNOPF().add(V(-1.2, 1.6, 1)), kl((t - th) / 1.3, 0, 1), 1.1, "#ffffff"); }
  const p = u < 1 ? TOAST.position.clone() : KNOPF(); fahrt(0, LRW(-5, LU.knopfY - 3.5, 12), LRW(-5, LU.knopfY - 3.5, 12), p, p, 50); });
// 102 Das Rad dreht sich – jede Karte in der Stadt ist auf einmal ungültig, auch die vom Busfahrer
sh(E[102] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 8, dreh: (t - Z[102]) * 2, still: true }); LU.druck(1); LU.wirbel(1, t); Z_.mengeZahl = { text: () => "✗", farbe: "#ff5a5a" }; legen(TOAST, KNOPF().add(V(0, 0.4, 0)), 0, 0.4);
  [0, 1, 2, 4].forEach((k, i) => zahl(TXT("UNGÜLTIG", "VOID"), kopf(LT[k]).add(V(0, 1.2, 0)), "#ff5a5a", 0.8)); fahrt(eio(AN(t, 102)), Q(22, 9, 10), Q(20, 10, 12), Q(36, 4, -2), Q(38, 5, -3), 54); });
// 103 Stempel schaut auf seine Karte: ungültig. Und Herr Stempel hält sich an jede Regel.
sh(E[103] + 0.1, (t, q) => { strasse(t, { mitte: BD.pos(0, 0, -112) }); const z = lerp(-110, -116, AN(t, 103)); bus(BD.pos(3, 0.05, z), Math.PI); fahrer(stempelL, { ges: t > W_("ungültig", 103, 0.5) ? "geschockt" : "verwirrt", armR: 1.5, zielR: null, armL: 1.4 });
  legen(KARTE_S, hand(stempelL).add(V(0, 0.4, 0)), Math.PI); if (t > W_("ungültig", 103, 0.5) - 0.2) zahl(TXT("UNGÜLTIG", "VOID"), BW(-1.1, 4.9, 6.6), "#ff5a5a", 0.9); fahrt(eio(AN(t, 103)), BW(-1.0, 3.9, 12), BW(-1.0, 3.8, 11), BW(-1.1, 3.4, 5.2), BW(-1.1, 3.4, 5.2), 40); });
// 104 Er bremst. Einen Meter vor dem Ortsschild.
sh(E[104] + 0.1, (t, q) => { strasse(t, { mitte: BD.pos(0, 0, -124) }); const u = 1 - Math.pow(1 - kl((t - Z[104]) / 1.6), 2), z = lerp(-112, -119.2, u); bus(BD.pos(3, 0.05, z), Math.PI, 0); BUS.rotation.x = -0.04 * Math.sin(Math.PI * kl((t - Z[104] - 1.4) / 0.5)); fahrer(stempelL, { ges: "ernst" }); mamaHinten();
  if (u >= 1) zahl(TXT("1 M", "1 M"), BD.pos(6, 4.6, -127.6), "#4ef07a", 1.2); fahrt(eio(AN(t, 104)), BD.pos(8.6, 2.2, -136), BD.pos(8.8, 2.4, -135), BD.pos(4, 2.6, -124), BD.pos(4, 2.6, -124), 48); });

// ===== Kapitel 7: 01:00 – Neu gelost =====
// 105 Um ein Uhr lost das Rad neu – ehrlich, ohne Magnet: Mama wird Bürgermeisterin
sh(E[105] + 0.1, (t, q) => { mitte(t, { fw: 1, jubel: true, dreh: (t - Z[105]) * 0.8, fwMitte: P(78, 0, -10) }); teppich(true); S.karte("01:00", "1 AM"); const tm = W_("mamas", 105, 0.5) - 0.1; cut(t, tm);
  if (t < tm) { LU.wirbel(0.6, t); LU.metall.visible = false; fahrt(eio(anteil(t, Z[105], tm)), Q(30, 6, 4), Q(31, 6.4, 2.6), Q(43, 7, -7), Q(43, 7.4, -7), 46); return; }
  LU.metall.visible = false; stell(mama, P(53.5, 0), -Math.PI / 2, { ges: "begeistert", armL: 2.6, armR: 2.6, handL: "faust", handR: "faust", huepf: 0.15 * Math.abs(Math.sin(t * 5)) }); kette(mama); stell(ich, P(51.8, 3.0), -Math.PI / 2 - 0.6, { ges: "lachen", armL: 2.0 + 0.3 * Math.sin(t * 9), armR: 2.0 - 0.3 * Math.sin(t * 9) });
  if (t > W_("bürgermeisterin", 105, 0.4) - 0.2) zahl(TXT("BÜRGERMEISTERIN", "MAYOR"), kopf(mama).add(V(0, 1.5, 0)), "#ffd23a", 1.2); fahrt(eio(anteil(t, tm, E[105])), Q(47.4, 2.6, 2.2), Q(48.0, 2.8, 1.6), Q(53, 3.6, 0.6), Q(53, 4.0, 0.4), 48); });
// 106 Opa ist Busfahrer und fährt Mama zurück · Toni bekommt die erste Medaille, die je ein Toaster bekommen hat
sh(E[106] + 0.1, (t, q) => { mitte(t, { fw: 0.6, jubel: true, bus: true, n: 6 }); teppich(true); LU.metall.visible = false; const tt = W_("toni", 106, 0.5) - 0.1; cut(t, tt);
  if (t < tt) { const u = ease(kl((t - Z[106]) / 3)); bus(P(lerp(12, 30, u), 17), Math.PI / 2); fahrer(opa, { ges: "lachen", armR: u >= 1 ? winken(t) : 1.4, zielR: u >= 1 ? null : BW(-0.8, 3.0, 6.6) }); fahrt(eio(anteil(t, Z[106], tt)), Q(42, 3.8, 9), Q(41, 3.8, 9.6), Q(lerp(18, 32, u), 3.4, 17), Q(lerp(20, 34, u), 3.4, 17), 46); return; }
  stell(toni, P(53.5, 0), -Math.PI / 2, { ges: "stolz", armL: 2.4, armR: 2.4, handL: "faust", handR: "faust" }); legen(MEDAILLE, kopf(toni).add(V(-0.45, -0.6, 0)), -Math.PI / 2); stell(mama, P(55, -1.6), -Math.PI / 2 - 0.4, { ges: "froh", armR: 1.6, armL: 0.4 }); kette(mama);
  fahrt(eio(anteil(t, tt, E[106])), Q(48.2, 2.4, 1.4), Q(48.8, 2.5, 0.9), Q(53.5, 2.4, -0.2), Q(53.5, 2.6, -0.2), 44); });
// 107 Für Herrn Stempel und mich hat das Rad keine Karte: Für uns gilt seine eigene Schrift. Ein Jahr Pappkarton. Für jedes Mal.
sh(E[107] + 0.1, (t, q) => { mitte(t, { fw: 0, n: 0 }); LU.metall.visible = false; const s = LRW(0, 0.75, 3.75), ts = W_("schrift", 107, 0.3) - 0.2; cut(t, ts);
  stell(ich, LRW(-4.0, 0, 5.4), -Math.PI / 2 - 0.35, { ges: "peinlich", armL: 0.4, armR: 0.4 }); stell(stempelO, LRW(4.2, 0, 5.6), -Math.PI / 2 + 0.35, { ges: "genervt", armL: 0.4, armR: 0.4 });
  if (t < ts) { fahrt(eio(anteil(t, Z[107], ts)), LRW(0.2, 3.6, 16), LRW(0.2, 3.4, 15), LRW(0.1, 2.6, 5.5), LRW(0.1, 2.6, 5.5), 46); return; }
  fahrt(eio(anteil(t, ts, E[107])), s.clone().add(V(-7.4, 2.4, 0.6)), s.clone().add(V(-6.6, 2.0, 0.4)), s.clone().add(V(0, 1.0, 0)), s.clone().add(V(0, 0.8, 0)), 64); });
// 108 Mama bringt mir jeden Morgen Frühstück an den Karton (Morgen, Kiosk-Platz, zwei Kartons nebeneinander)
const ZWEI = (t) => { KI.an(t); K.licht(KI); S.morgen(); Wt.boden.visible = false; FLOCKEN.setzen(t, KP(2, 0, -6), 0.15); legen(PK2, PKW(9.4, 0, -0.6), PK.rotation.y - 0.15); stell(kalle, KP(-6, 0.9, -13.2), 0.2, { ges: "froh", armR: 0.9 + 0.2 * Math.sin(t * 2), armL: 0.4 }); };
sh(E[108] + 0.1, (t, q) => { ZWEI(t); const u = AN(t, 108); S.geh(mama, PKW(5.5, 0, 12), PKW(1.6, 0, 6.6), t, Z[108], E[108] - 0.6, { ges: "froh", armL: 1.5, armR: 1.5, zielL: "brust", zielR: "brust" }); kette(mama); legen(TABLETT, hand(mama).lerp(hand(mama, false), 0.5).add(V(0, 0.15, 0)), mama.rotation.y);
  stell(ich, PKW(-0.2, 0, 4.6), PK.rotation.y + 0.4, { ges: "froh", armL: 1.0, armR: 1.4 }); fahrt(eio(u), PKW(2.6, 4.8, 19.5), PKW(2.2, 4.4, 17.8), PKW(1.4, 2.8, 4), PKW(1.0, 2.8, 4.4), 50); });
// 109 Und mein neuer Nachbar? Hat sieben Jahre. Ich nur eins. (Schlussbild bis zum Ende)
sh(DAUER + 1, (t, q) => { ZWEI(t); stell(ich, PKW(-0.6, 0, 4.4), PK.rotation.y - 0.2, { ges: t > W_("eins", 109, 0.6) - 0.2 ? "zwinkern" : "frech", armL: 0.4, armR: 1.5, zielR: "huefte" }); stell(stempelO, PKW(8.6, 0, 4.0), PK.rotation.y - 0.4, { ges: "genervt", zielL: "brust", zielR: "brust", handL: "faust", handR: "faust" });
  if (t > W_("sieben", 109, 0.5) - 0.2) zahl(TXT("7 JAHRE", "7 YEARS"), PKW(9.2, 7.6, 2.4), "#d89aff", 2.2); if (t > W_("eins", 109, 0.6) - 0.2) zahl(TXT("1 JAHR", "1 YEAR"), PKW(0, 7.6, 3.4), "#4ef07a", 2.2);
  fahrt(eio(anteil(t, Z[109], E[109] + 1)), PKW(4.6, 4.2, 17), PKW(4.6, 5.0, 21.5), PKW(4.6, 3.2, 2.6), PKW(4.6, 3.6, 2.6), 54); });
// Nur für das Thumbnail (nach dem Videoende): links ich weinend am Karton, rechts ich mit Kette vor dem Rathaus
sh(DAUER + 6, (t, q) => { kiosk(t); stell(ich, PKW(0.6, 0, 5.4), PK.rotation.y + 0.1, { ges: "weinen", armL: 1.3, armR: 1.3, handL: "offen", handR: "offen" }); legen(DOSE, hand(ich).lerp(hand(ich, false), 0.5).add(V(0, -0.2, 0)), 0); fahrt(0, PKW(0.6, 3.0, 11.5), PKW(0.6, 3.0, 11.5), PKW(0.5, 2.9, 4), PKW(0.5, 2.9, 4), 40); });
sh(DAUER + 11, (t, q) => { platz(t, { fw: 1, fwMitte: P(78, 0, -10) }); teppich(true); stell(ich, P(53.5, 0), -Math.PI / 2, { ges: "begeistert", armL: 2.6, armR: 2.6, handL: "faust", handR: "faust" }); kette(ich); fahrt(0, Q(47.2, 2.6, 1.2), Q(47.2, 2.6, 1.2), Q(54, 4.2, 0), Q(54, 4.2, 0), 46); });

// ---------- Ende ----------
const ALLEF = [ich, papa, mama, opa, ichM, ichS, papaF, opaL, mamaK, stempel, stempelO, stempelL, toni, kalle, reporterin, feuerwehrfrau, richterin, ...LT];
const TEILE = [...GH, MEDAILLE, TABLETT, KARTE_S, HEBEL, TOAST, KETTE, METALL, SCHULTUETE, KELLE, MONO, STAPEL, GESETZ, RAKETEN, WUNDER, KFLUG, BUS, PK2, ZAUN, PULT, STIFT, FWA, DLEIT, NAMEZ];
B.start({ eigeneAutos: true, nach: S.nach, grund: (t) => { S.grund(t); M.aus(); K.aus(); BD.brunnen.visible = true; Wt.boden.visible = true; Wt.himmel.visible = true; ALLEF.forEach(f => { f.visible = false; });
  TEILE.forEach(o => { o.visible = false; }); LAMPE.visible = false; KEGEL.visible = false; FLOCKEN.visible = false; FW.visible = false; teppich(false); leinwand(false); lwZeige("aus"); Al.rauch(0, false);
  LU.klappe(0); LU.dreh(0); LU.druck(0); LU.wirbel(0); LU.karten.visible = true; LU.metall.visible = true; ZET.visible = true; Z_.mengeZahl = null; BUS.rotation.x = 0; GESETZ.scale.setScalar(1); HEBEL.visible = false; zettel("stempel"); doseZurueck(); LR.visible = true; } });
