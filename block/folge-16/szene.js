// Folge 16 „Tunnel“ – eigenständige Folge (#45, #47, #48), freier Einstieg ohne „In meiner Stadt“ (#52), Geschichte (#51): Tunnel von Cu Chi.
// Hook: Unter meinem Bett beginnt ein Tunnel, 200 km lang (Falltür im Kinderzimmer → langer Gang). Offene Frage: Küche im Tunnel, Ofen noch warm – wer?
// Drei Etagen (Querschnitt unter unserem Haus), Eingänge nur für Kinder (Luke mit Laub im Vorgarten). Eskalation: ich krieche in 2 Minuten zur Schule
// (tauche in der Klasse aus dem Boden auf) → Papa bleibt mit dem Bauch stecken → Tickets 5 €, 1.000 Kinder = 5.000 € → Fernsehen: längster Kindertunnel.
// Opa wird blass: „So haben sie im Vietnamkrieg gebaut. In Cu Chi.“ → Querschnitt im Dschungel: über 200 km Gänge, drei Etagen, Küchenrauch durch einen
// langen Kanal weit weg, oben wie Nebel (nur Bauweise und Tricks, keine Waffen, keine Gewalt). Twist: Mama kocht jeden Abend da unten – eigener Eingang
// hinter dem Kühlschrank, zehn Jahre Ruhe. Schluss: Seitdem kostet jede Fahrt zehn Euro – an Mama (sie sitzt mit der Kasse an der Luke).
// Neue Elemente (Bibliothek): tunnel.js (ERDTUNNEL, SCHNITT_HAUS, SCHNITT_WALD), O.falltuer, O.lehmofen, O.oellampe, O.geldkassette, O.strohhut, O.schaufel.
// Realistisch (#46/#49): Figuren im Loch stehen in der Lochmitte (Lochfläche verdeckt den Körper), Möbel auf dem Boden, Menge nur auf der Fahrbahn.
import * as B from "../folge.js";
import * as O from "../objekte.js";
import * as TU from "../tunnel.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
await B.laden(); const { Z, E, DAUER } = B.F;
const EN_ = B.SPRACHE === "en";
const EN = { zweihundert: "two", tunnel: "tunnel", kilometer: "kilometers", warm: "warm", schlafräume: "bedrooms", brunnen: "well", krankenzimmer: "hospital", etagen: "levels",
  kinder: "kids", zwei: "two", stecken: "stuck", fünf: "five", fünftausend: "five", welt: "world", blass: "pale", cu: "cu", vietnamkrieg: "vietnam", nebel: "fog", weit: "far",
  kocht: "cooking", eingang: "entrance", kühlschrank: "fridge", ruhe: "peace", zehn: "ten", mama: "mom" };
const wz = (w, i) => { try { return B.F.wz(EN_ ? (EN[w + i] ?? EN[w] ?? w) : w, i); } catch (e) { if (B.F.plan.probe) return B.F.Z[i] + 0.6; throw e; } };
const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const betrag = (n) => { const s = Math.abs(Math.round(n)).toLocaleString(EN_ ? "en-US" : "de-DE"); return (n < 0 ? "−" : "") + (EN_ ? "$" + s : s + " €"); };
const geld = (wert, farbe) => { Z_.zaehler = { wert: betrag(wert), einheit: "", farbe: farbe ?? (wert < 0 ? "rot" : "gruen") }; };
const plus = (text, t0, farbe = "gruen") => { Z_.plus = { text, t0, farbe }; };
const karte = (de, en, farbe = "gelb") => { Z_.zaehler = { wert: B.T({ de, en }), einheit: "", farbe }; };
const GRUEN = "#4ef07a", GOLD = "#ffd23a";
const FONT = (px) => `900 ${px}px 'Inter Display', Inter, sans-serif`;

const S = { struktur: true };
const ICH = { haut: "#f0c8a0", hemd: "#e8a020", hose: "#2a3a5a", schuhe: "#e8e8e8", kapuze: true, haare: "#5a3418", frisur: "strubbel", skala: 0.78, ...S };
const ich = Fg.figur(ICH);
const MAMA = { haut: "#e8b890", hemd: "#e85a7a", hose: "#3a3a5a", haare: "#7a3a1a", frisur: "zopf", skala: 1.0, ...S, muster: { hemd: "punkte" } };
const mama = Fg.figur(MAMA);
const papa = Fg.figur({ haut: "#d89a6a", hemd: "#3a6ac8", hose: "#2a2a30", haare: "#3a2414", frisur: "kurz", skala: 1.1, ...S });
const OPA = { haut: "#f0c8a8", hemd: "#f4f0e8", jacke: "#8a6a4a", hose: "#5a5048", haare: "#e4e4e4", frisur: "glatze", brille: true, skala: 1.0, ...S };
const opa = Fg.figur(OPA), opaBlass = Fg.figur({ ...OPA, haut: "#f2ece6" });
const lehrer = Fg.figur({ haut: "#e8b890", hemd: "#f4f4f4", jacke: "#2ab0a0", hose: "#c8a878", haare: "#6a4a2a", brille: true, skala: 1.05, ...S });
// Menschen in Cu Chi (Dschungel-Querschnitt): einfache Kleidung, Strohhut, nur Arbeit (graben, kochen, tragen)
const BAUER = [["#3a4a6a", "#2a2a30"], ["#6a5a3a", "#3a3428"], ["#4a5a48", "#2e3028"]].map(([h, ho], i) => { const f = Fg.figur({ haut: "#d8a878", hemd: h, hose: ho, haare: "#1a1410", frisur: "kurz", skala: 0.95, ...S });
  const hut = O.strohhut(); hut.position.set(0, 1.28, 0); hut.scale.setScalar(1.05); f.userData.kopfG.add(hut); return f; });
const ALLE_F = [ich, mama, papa, opa, opaBlass, lehrer, ...BAUER];

const ET = TU.ERDTUNNEL, SH = TU.SCHNITT_HAUS, SW = TU.SCHNITT_WALD;
const R_K = Al.KUECHE, R_S = Al.STUBE, KL = Al.KLASSE;
const VP = (x, y, z) => Al.VORSTADT.pos(x, y, z);
const loc = (R, x, y, z) => V(R.g.position.x + x, y, R.g.position.z + z);
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const nacht = () => { Wt.U.uTag.value = 0; Wt.U.uWolken.value = 0; };
const tagLicht = () => licht(1.6, "#fff4e0", 1.0, "#ffffff");
const innen = (st = 0.6, farbe = "#ffe8d0") => licht(st, farbe, 0.4, "#f0d0ff");
const erde = (st = 0.45) => { nacht(); Wt.hemi.intensity = st; Wt.hemi.color.set("#c08a58"); Wt.hemi.groundColor.set("#2a1a10"); Wt.mondLicht.intensity = 0; };
const wisch = (t, i, d = 0) => { Wt.grade.uniforms.uWisch.value = Math.max(Wt.grade.uniforms.uWisch.value, B.wisch(t, Z[i] - 0.06 + d)); };
const stellen = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const zu = (von, nach, extra = 0) => Math.atan2(nach.x - von.x, nach.z - von.z) + extra;
const kopfZiel = (f, dy = 0) => { f.updateMatrixWorld(true); const k = Fg.kopfPos(f); return V(k.x, k.y + dy, k.z); };
const redet = (t, ges = "froh") => (Fg.mund(t) === "reden" ? "reden" : ges);
// Kriechen: Figur liegt bäuchlings (liegen −1, Kopf nach lokal +z), Arme greifen abwechselnd nach vorn
const kriechen = (f, p, ry, t, ges = "lachen") => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0);
  Fg.pose(f, { liegen: -1, lauf: 1, phase: t * 7, armL: 2.6 + 0.35 * Math.sin(t * 7), armR: 2.6 - 0.35 * Math.sin(t * 7), ges, kopfNeig: -0.5 }); };
// Taschenlampe in der Hand (Kegel nach vorn)
const lampeHalten = (f, ziel) => { f.updateMatrixWorld(true); const h = Fg.handPos(f, true); Rq.taschenlampe.visible = true; Rq.taschenlampe.position.copy(h); Rq.taschenlampe.lookAt(ziel);
  if (Rq.lampenKegel) { Rq.lampenKegel.visible = true; if (Rq.lampenKegel.userData.richte) Rq.lampenKegel.userData.richte(h, ziel); } };

// ---- Requisiten ----
const LUKE_Z = O.falltuer({ breite: 2.4, tiefe: 2.4, offen: 1 }); Wt.scene.add(LUKE_Z);          // Kinderzimmer (unter dem Bett)
const LUKE_G = O.falltuer({ breite: 1.7, tiefe: 1.7, offen: 1, laub: true }); Wt.scene.add(LUKE_G); // Vorgarten, getarnt mit Laub
const LUKE_K = O.falltuer({ breite: 2.2, tiefe: 2.2, offen: 1 }); Wt.scene.add(LUKE_K);          // Klassenzimmer
const KASSE = O.geldkassette(); Wt.scene.add(KASSE);
const TISCHCHEN = O.tisch({ breite: 2.4, tiefe: 1.4, farbe: "#c89a62" }); TISCHCHEN.scale.setScalar(0.7); Wt.scene.add(TISCHCHEN);
const STUHL = O.stuhl({ farbe: "#e84a6a" }); Wt.scene.add(STUHL);
const SCHILD = Al.leinwand(2.6, 1.6); Wt.scene.add(SCHILD);
const PFOSTEN = new B.THREE.Mesh(new B.THREE.BoxGeometry(0.18, 2.6, 0.18), new B.THREE.MeshStandardMaterial({ color: "#8a6a4a", roughness: 0.8 })); Wt.scene.add(PFOSTEN);
const schild = (p, ry, zeilen, bg = "#f4f0e0", fg = "#c82a2a") => { PFOSTEN.visible = true; PFOSTEN.position.set(p.x, p.y + 1.3, p.z); SCHILD.visible = true; SCHILD.position.set(p.x, p.y + 3.2, p.z); SCHILD.rotation.set(0, ry, 0);
  SCHILD.translateZ(0.12); Al.schreibe(SCHILD, zeilen, { bg, fg, font: FONT(150) }); };
const SCHAUFEL = O.schaufel(); Wt.scene.add(SCHAUFEL);
const KUEHL = O.kuehlschrank({ voll: false }); Wt.scene.add(KUEHL); KUEHL.userData.faecher.forEach(f => f.visible = false);
// Durchgang im Kühlschrank: gemalter Tunnel mit warmem Licht und Leiter nach unten
const portal = new B.THREE.Mesh(new B.THREE.PlaneGeometry(1.94, 4.6), new B.THREE.MeshBasicMaterial({ map: (() => { const c = document.createElement("canvas"); c.width = 256; c.height = 600; const x = c.getContext("2d");
  x.fillStyle = "#2a1a0e"; x.fillRect(0, 0, 256, 600); for (let i = 0; i < 9; i++) { const k = i / 9; const w = 256 * (1 - k * 0.85), h = 600 * (1 - k * 0.8); x.fillStyle = `rgb(${Math.round(120 - 80 * k + 60 * k * k)},${Math.round(76 - 50 * k + 40 * k * k)},${Math.round(40 - 26 * k + 10 * k * k)})`;
    x.beginPath(); x.ellipse(128, 300 + h * 0.06, w / 2, h / 2, 0, 0, 7); x.fill(); }
  const gl = x.createRadialGradient(128, 330, 4, 128, 330, 70); gl.addColorStop(0, "rgba(255,200,110,1)"); gl.addColorStop(1, "rgba(255,160,60,0)"); x.fillStyle = gl; x.fillRect(0, 0, 256, 600);
  x.fillStyle = "#b08050"; for (const sx of [70, 186]) x.fillRect(sx - 6, 360, 12, 240); for (let k = 0; k < 6; k++) x.fillRect(64, 380 + k * 38, 128, 9);
  const t = new B.THREE.CanvasTexture(c); t.colorSpace = B.THREE.SRGBColorSpace; return t; })(), color: new B.THREE.Color(1.15, 1.1, 1.05) }));
portal.position.set(0, 2.65, -0.62); KUEHL.add(portal); KUEHL.userData.licht.color.set("#ffb060"); KUEHL.userData.licht.intensity = 2.5;
// Rauch durch den Kanal (Dschungel-Querschnitt): Wölkchen wandern vom Topf durchs Rohr, den Kanal entlang und kommen weit weg oben heraus
const RN = 30; const RAUCHK = new B.THREE.InstancedMesh(new B.THREE.SphereGeometry(1, 12, 8), new B.THREE.MeshStandardMaterial({ color: "#c8c8cc", roughness: 1, transparent: true, opacity: 0.85, depthWrite: false }), RN); RAUCHK.frustumCulled = false; Wt.scene.add(RAUCHK);
const RPFAD = [[16.5, -10.5, -3.6], [17.6, -9.6, -4.4], [20.8, -6.6, -4.6], [26, -6.5, -3.8], [33, -6.5, -3.8], [39.5, -6.5, -3.8], [39.5, -3, -3.8], [39.5, -0.2, -3.6], [39.5, 2.2, -3.6]].map(([x, y, z]) => SW.pos(x, y, z));
const pfadPunkt = (s) => { const n = RPFAD.length - 1, f = kl(s) * n, i = Math.min(n - 1, Math.floor(f)); return RPFAD[i].clone().lerp(RPFAD[i + 1], f - i); };
const kanalRauch = (t, an) => { const m = new B.THREE.Matrix4(); for (let i = 0; i < RN; i++) { const s = (t * 0.11 + i / RN) % 1; if (!an) { m.makeScale(0, 0, 0); } else { const p = pfadPunkt(s); const sc = s > 0.86 ? 0.45 + (s - 0.86) * 9 : 0.42 + 0.05 * Math.sin(i); m.makeScale(sc, sc, sc); m.setPosition(p.x, p.y, p.z); } RAUCHK.setMatrixAt(i, m); } RAUCHK.instanceMatrix.needsUpdate = true; RAUCHK.visible = an; };
// Fernseher in der Stube: Nachrichten „Längster Kindertunnel der Welt“ mit gezeichnetem Querschnitt
const tvBild = Al.leinwand(4.1, 2.3, { leuchtet: true, hell: 0.9, px: 1024 }); Wt.scene.add(tvBild);
const TV = () => { R_S.tv.updateMatrixWorld(true); tvBild.position.copy(R_S.tv.localToWorld(V(0, 0, 0.15))); tvBild.quaternion.copy(R_S.tv.getWorldQuaternion(new B.THREE.Quaternion())); tvBild.visible = true;
  tvBild.userData.zeichne((x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h * 0.3); g.addColorStop(0, "#7ac4f0"); g.addColorStop(1, "#c8e8ff"); x.fillStyle = g; x.fillRect(0, 0, w, h * 0.3);
    x.fillStyle = "#4aa84a"; x.fillRect(0, h * 0.27, w, h * 0.05); x.fillStyle = "#8e5e38"; x.fillRect(0, h * 0.32, w, h * 0.68);
    x.fillStyle = "#f4d0d8"; x.fillRect(w * 0.1, h * 0.12, w * 0.16, h * 0.15); x.fillStyle = "#5a3a3a"; x.beginPath(); x.moveTo(w * 0.08, h * 0.12); x.lineTo(w * 0.18, h * 0.03); x.lineTo(w * 0.28, h * 0.12); x.fill();
    x.fillStyle = "#2a1608"; for (const [a, b, c, d] of [[0.17, 0.27, 0.03, 0.14], [0.17, 0.4, 0.83, 0.07], [0.5, 0.4, 0.03, 0.18], [0.08, 0.55, 0.92, 0.07], [0.3, 0.55, 0.03, 0.17], [0.15, 0.69, 0.8, 0.07]]) x.fillRect(w * a, h * b, w * c, h * d);
    for (let i = 0; i < 9; i++) { x.fillStyle = "#ffc060"; x.beginPath(); x.arc(w * (0.2 + i * 0.08), h * (0.43 + (i % 3) * 0.145), 5, 0, 7); x.fill(); }
    x.fillStyle = "#c82a2a"; x.fillRect(0, h * 0.8, w, h * 0.2); x.fillStyle = "#ffffff"; let px = Math.round(h * 0.11); x.font = FONT(px); x.textAlign = "center"; x.textBaseline = "middle";
    const txt = B.T({ de: "LÄNGSTER KINDERTUNNEL DER WELT", en: "LONGEST KIDS' TUNNEL IN THE WORLD" }); while (x.measureText(txt).width > w * 0.92) { px -= 4; x.font = FONT(px); } x.fillText(txt, w / 2, h * 0.9 + 2);
    x.fillStyle = "#ffffff"; x.fillRect(w * 0.78, h * 0.05, w * 0.18, h * 0.1); x.fillStyle = "#c82a2a"; x.font = FONT(Math.round(h * 0.07)); x.fillText("LIVE", w * 0.87, h * 0.1 + 2);
    x.fillStyle = "#ffd23a"; x.font = FONT(Math.round(h * 0.12)); x.fillText("200 KM", w * 0.72, h * 0.6); }, "tv" + B.SPRACHE); };

// ---- Orte ----
// Kinderzimmer (Rq.zimmer, lokal; Bett verschoben, Luke dort, wo das Bett stand)
const zm = Rq.zimmer; const ZI = (x, y, z) => { zm.updateMatrixWorld(true); return V(x, y, z).applyMatrix4(zm.matrixWorld); };
const LUKE_ZI = ZI(1.1, 0.07, 1.4);   // über dem Teppich (Oberkante 0,045)
const zimmerNacht = (st = 4) => { nacht(); Rq.ZIMMER.schirm.material = Rq.ZIMMER.schirmAn; Rq.ZIMMER.licht.intensity = st; Rq.ZIMMER.licht.color.set("#ffc890"); Wt.hemi.intensity = 0.5; Wt.hemi.color.set("#5a6ab0");
  LUKE_Z.visible = true; LUKE_Z.position.copy(LUKE_ZI); LUKE_Z.rotation.set(0, zm.rotation.y + Math.PI / 2, 0); LUKE_Z.userData.glut(1); };
// Vorstadt: Vorgarten vor unserem Haus (rechts, lokal x 23, z −20), Luke im Rasen, Menge nur auf der Fahrbahn
const LUKE_V = VP(15.2, 0.05, -15.6), ICH_V = VP(15.6, 0.04, -13.0), MITTE = VP(0, 0, -6);
const VG_WEG = Al.VORSTADT.g.children.filter(o => o.isGroup && o.position.x > 12.5 && o.position.x < 19.5 && o.position.z > -19 && o.position.z < -6);
const vorgarten = () => { tag(); Al.VORSTADT.nacht(false); VG_WEG.forEach(o => o.visible = false); LUKE_G.visible = true; LUKE_G.position.copy(LUKE_V); LUKE_G.rotation.set(0, -Math.PI / 2, 0); LUKE_G.userData.glut(0.4); };
const strasse = (o = {}) => { Z_.menge = { dx: MITTE.x, dz: MITTE.z, groesse: 0.72, huepf: o.huepf ?? (() => 0), armeHoch: o.armeHoch ?? (() => 0),
  ohne: (x, z) => Math.abs(x - MITTE.x) > 5.0 || (o.ohne ? o.ohne(x, z) : false) }; };
// Klasse: Luke vorne im freien Bereich
const LUKE_KL = loc(KL, -2.6, 0.07, -3.4), LEHRER_VORN = loc(KL, 1.2, 0, -4.6);
const klasse = () => { Al.raumlicht(KL); Al.schreibe(KL.tafel, [B.T({ de: "MATHE", en: "MATH" }), ""], { kreide: true, font: "700 100px 'Inter Display', sans-serif" }); LUKE_K.visible = true; LUKE_K.position.copy(LUKE_KL); LUKE_K.rotation.set(0, 0, 0); LUKE_K.userData.glut(0.6); };
// Stube
const stube = (farbe = "#fff0d8", st = 7) => { Al.raumlicht(R_S, st, farbe); Wt.hemi.intensity = 0.95; Wt.hemi.color.set("#fff0e0"); Wt.hemi.groundColor.set("#6a5a50"); };
const OPA_ST = loc(R_S, 0.4, 0, 2.0), RY_L = Math.PI / 2 - 0.35;
// Erdtunnel: Kammer (Küche) und Gang
const tunnelGang = (t) => { erde(0.35); ET.flammen(t); };
const kammer = (t, st = 22) => { erde(0.5); ET.flammen(t); Al.raumlicht(ET, st, "#ffb070"); };

// =================== Einstellungen ===================
// 0 Hook: Kinderzimmer nachts, Bett verschoben, offene Luke leuchtet von unten, ich mit Taschenlampe → Kamera taucht hinab → langer Gang mit Lampen, „200 KM“
sh(E[0] + 0.1, (t, q) => { const tt = wz("zweihundert", 0) - 0.2;
  if (t < tt) { zimmerNacht(3.2); Rq.weckerZeichnen("23:47"); const ip = ZI(2.5, 0, -0.9); stellen(ich, ip, zu(ip, ZI(4.6, 0, 4.4)) - 0.5, { ges: t > wz("tunnel", 0) - 0.4 ? "staunen" : "angst", armL: 0.5, armR: 0.5, armLz: 0.3, armRz: -0.3 });
    const qq = kl((t - Z[0]) / (tt - Z[0])); const q1 = kl(qq / 0.7), q2 = kl((qq - 0.7) / 0.3);
    if (qq < 0.7) kamera.fahrt(q1, ZI(4.7, 5.6, 4.6), ZI(4.3, 5.3, 4.1), ZI(1.4, 0.9, 0.5), ZI(1.3, 0.7, 0.7), 56);
    else kamera.fahrt(q2, ZI(4.3, 5.3, 4.1), ZI(1.7, 3.4, 1.9), ZI(1.3, 0.7, 0.7), ZI(1.1, 0, 1.4), 56);
    licht(0.8, "#ffd0a0", 0.6, "#8aa0ff"); Z_.vignette = 0.55; }
  else { tunnelGang(t); const qq = kl((t - tt) / (E[0] + 0.1 - tt)); ET.licht(0, ET.pos(0, 2.6, -6 - 6 * qq), 20); ET.licht(1, ET.pos(0, 2.6, -24 - 6 * qq), 14);
    kamera.fahrt(qq, ET.pos(0.2, 2.0, -1.0), ET.pos(0.1, 1.9, -7.5), ET.pos(0, 1.7, -60), ET.pos(0, 1.7, -66), 58);
    if (t > wz("kilometer", 0) - 0.3) karte("200 KM", "200 KM", "gelb"); Z_.vignette = 0.6; Wt.grade.uniforms.uWisch.value = B.wisch(t, tt); } });
// 1 Küche im Tunnel: ich stehe in der Bogenöffnung, Ofen glüht, Dampf über dem Topf, „NOCH WARM“, Fragezeichen über mir
sh(E[1] + 0.06, (t, q) => { kammer(t, 16); ET.haengelampe.forEach(o => o.visible = false); const ip = ET.pos(0.0, 0, 5.0), ofen = ET.pos(2.4, 0, 8.4), KM = ET.pos(-0.6, 4.6, 0.7);
  const tw = wz("warm", 1); stellen(ich, ip, t > tw - 0.4 ? zu(ip, KM) : zu(ip, ofen), { ges: t > tw - 0.4 ? "angst" : "staunen", armL: 0.5, armR: 0.5 });
  Al.rauch(t, true, { x: ofen.x, y: 2.9, z: ofen.z, t0: 0, staerke: 0.14 }); ET.licht(0, ET.pos(2.4, 2.2, 6.6), 10, "#ff8a3a");
  if (t > wz("warm", 1) - 0.3) { karte("NOCH WARM", "STILL WARM", "rot"); Al.kopfzahl(ich, "?", { farbe: GOLD, groesse: 0.8, hoehe: 2.0 }); }
  kamera.fahrt(q, KM, KM.clone().add(V(0.2, -0.2, 0.7)), ET.pos(1.4, 1.4, 7.0), ET.pos(1.5, 1.5, 7.2), 56); licht(0.5, "#ffb070", 0.5, "#ffd0a0"); wisch(t, 1); });
// 2 Drei Etagen: Querschnitt unter unserem Haus, Kamera fährt zurück und zeigt Schlafraum, Brunnen, Krankenzimmer; ich gehe mit Lampe durch Etage 1
sh(E[2] + 0.06, (t, q) => { tag(); SH.flammen(t); const ip = SH.pos(-1 + 2.0 * q, SH.ETAGE[0], -3.4);
  stellen(ich, ip, Math.PI / 2, { lauf: 1, phase: t * 6, ges: "staunen", armR: 1.0, armL: 0.35 }); lampeHalten(ich, SH.pos(14, SH.ETAGE[0] + 1, -3.4));
  const t1 = wz("schlafräume", 2), t2 = wz("brunnen", 2), t3 = wz("krankenzimmer", 2);
  const P = [[SH.pos(-2, -6, 58), SH.pos(-3, -9, 0)], [SH.pos(-2, -16, 74), SH.pos(-2, -16, 0)], [SH.pos(-12, -12, 34), SH.pos(-15, -10, -4)], [SH.pos(10, -24, 36), SH.pos(14, -25, -4)], [SH.pos(-12, -19, 34), SH.pos(-16, -19, -4)]];
  const ts = [Z[2], Z[2] + 0.9, t1 - 0.15, t2 - 0.15, t3 - 0.15, E[2] + 0.06]; let k = 0; while (k < 4 && t > ts[k + 1]) k++;
  const qq = B.easeIO(kl((t - ts[k]) / Math.min(0.8, ts[k + 1] - ts[k]))); const a = P[Math.min(k, 4)], b = P[Math.min(k + 1, 4)];
  B.blick(a[0].clone().lerp(b[0], qq), a[1].clone().lerp(b[1], qq)); Wt.cam.fov = 56;
  if (t > wz("etagen", 2) - 0.3) karte("3 ETAGEN", "3 LEVELS", "gelb"); tagLicht(); wisch(t, 2); });
// 3 Eingänge nur für Kinder: Luke mit Laub im Vorgarten, ich stecke bis zum Bauch drin und grinse
sh(E[3] + 0.06, (t, q) => { vorgarten(); const tk = wz("kinder", 3); const ein = kl((t - Z[3]) / 1.2);
  stellen(ich, LUKE_V.clone().add(V(0, -0.4 - 1.1 * B.easeIO(ein), 0)), Math.atan2(-5.6, 4.2), { ges: t > tk - 0.3 ? "lachen" : "froh", armL: 2.4, armR: 2.4, armLz: 0.3, armRz: -0.3 });
  if (t > tk - 0.3) karte("NUR KINDER", "KIDS ONLY", "gelb");
  const k = LUKE_V.clone().add(V(0, 1.6, 0)); kamera.fahrt(q, LUKE_V.clone().add(V(-5.6, 3.4, 4.2)), LUKE_V.clone().add(V(-4.6, 3.0, 3.4)), k, k, 52); tagLicht(); wisch(t, 3); });
// 4 Ich krieche zur Schule (Gang, Kamera fährt vor mir rückwärts) → ich tauche in der Klasse aus dem Boden auf, Lehrer staunt, „2 MIN STATT 20“
sh(E[4] + 0.06, (t, q) => { const tz = wz("zwei", 4) - 0.15;
  if (t < tz) { tag(); SH.flammen(t); const x = -32 + 4.0 * (t - Z[4]);   /* nur im freien Gang (x < −21), nicht über Schächten */ kriechen(ich, SH.pos(x, SH.ETAGE[0] + 0.55, -3.4), Math.PI / 2, t); SH.luke.visible = true;
    kamera.fahrt(kl((t - Z[4]) / (tz - Z[4])), SH.pos(x + 0.4, -9.4, 9.5), SH.pos(x + 1.4, -9.5, 9.0), SH.pos(x + 1.6, -10.6, -3.4), SH.pos(x + 2.0, -10.6, -3.4), 50); karte("8:05", "8:05", "gelb"); tagLicht(); }
  else { klasse(); const auf = kl((t - tz) / 0.5); stellen(ich, LUKE_KL.clone().add(V(0, -2.2 + 0.75 * B.easeIO(auf), 0)), 0.5, { ges: "lachen", armL: 2.5, armR: 2.5, armLz: 0.25, armRz: -0.25 });
    stellen(lehrer, LEHRER_VORN, zu(LEHRER_VORN, LUKE_KL), { ges: "staunen", armL: 0.5, armR: 1.4, armRz: -0.2 });
    karte("8:07 – 2 MIN STATT 20", "8:07 – 2 MIN, NOT 20", "gruen");
    kamera.fahrt(kl((t - tz) / (E[4] - tz)), loc(KL, -1.2, 3.4, 2.4), loc(KL, -1.4, 3.2, 1.6), loc(KL, -1.8, 1.6, -3.8), loc(KL, -1.8, 1.6, -3.8), 56); licht(0.7, "#fff4e0", 0.4, "#e0f0ff");
    Wt.grade.uniforms.uWisch.value = B.wisch(t, tz); } wisch(t, 4); });
// 5 Papa will auch mal – er bleibt mit dem Bauch in der Luke stecken (Lochfläche verdeckt den Körper darunter), ich lache daneben
sh(E[5] + 0.06, (t, q) => { vorgarten(); const ts = wz("stecken", 5);
  stellen(papa, LUKE_V.clone().add(V(0, -2.35, 0)), Math.atan2(-6.8, 5.0) + 0.25, { ges: t > ts - 0.4 ? "schwitzen" : "froh", armL: 1.6 + 0.2 * Math.sin(t * 6), armR: 1.6 + 0.2 * Math.sin(t * 6 + 1), armLz: 0.5, armRz: -0.5 });
  stellen(ich, ICH_V, zu(ICH_V, LUKE_V), { ges: t > ts - 0.4 ? "lachen" : "froh", armL: 0.35, armR: 0.35 });
  if (t > ts - 0.3) karte("FEST!", "STUCK!", "rot");
  const k = LUKE_V.clone().add(V(0, 1.4, 0)); kamera.fahrt(q, LUKE_V.clone().add(V(-6.8, 4.4, 5.0)), LUKE_V.clone().add(V(-6.0, 4.0, 4.2)), k, k, 52); tagLicht(); wisch(t, 5); });
// 6 Papa: „Ich stecke fest! Holt mich hier raus!“ (Nahaufnahme)
sh(E[6] + 0.06, (t, q) => { vorgarten(); const pp = LUKE_V.clone().add(V(0, -2.35, 0));
  stellen(papa, pp, Math.atan2(-4.6, 2.4), { ges: redet(t, "schreien"), armL: 2.75 + 0.15 * Math.sin(t * 8), armR: 2.75 + 0.15 * Math.sin(t * 8 + 1.5), armLz: 0.35, armRz: -0.35 });
  const k = kopfZiel(papa, -0.4); const d = V(-Math.sin(0.5 + Math.PI / 2), 0, -Math.cos(Math.PI / 2 + 0.5)); void d;
  kamera.fahrt(q, k.clone().add(V(-4.6, 0.6, 2.4)), k.clone().add(V(-4.0, 0.5, 2.1)), k, k, 48); tagLicht(); wisch(t, 6); });
// 7 Ich verkaufe Tickets: Schild „TUNNEL-TICKET 5 €“, Kasse auf dem Tischchen, erste Kinder auf der Straße
sh(E[7] + 0.06, (t, q) => { vorgarten(); strasse({ ohne: (x, z) => z < MITTE.z - 14 || z > MITTE.z + 6 }); const tf = wz("fünf", 7);
  const tp = VP(13.4, 0.04, -13.6); TISCHCHEN.visible = true; TISCHCHEN.position.copy(tp); TISCHCHEN.rotation.set(0, Math.PI / 2, 0); KASSE.visible = true; KASSE.position.set(tp.x, tp.y + 1.58, tp.z); KASSE.rotation.set(0, -Math.PI / 2, 0);
  schild(VP(12.0, 0.04, -10.6), -Math.PI / 2 - 0.5, [B.T({ de: "TUNNEL", en: "TUNNEL" }), B.T({ de: "5 € / FAHRT", en: "$5 / RIDE" })]);
  const ip = VP(14.8, 0.04, -12.0); stellen(ich, ip, zu(ip, MITTE), { ges: t > tf - 0.3 ? "lachen" : "idee", armR: 2.2, armRz: -0.2, armL: 0.35 });
  if (t > tf - 0.3) { karte("5 € / FAHRT", "$5 / RIDE", "gruen"); geld(5); }
  kamera.fahrt(q, VP(10.4, 4.2, -22.6), VP(10.6, 4.0, -21.6), VP(14.0, 2.2, -13.4), VP(14.0, 2.2, -13.2), 54); tagLicht(); wisch(t, 7); });
// 8 Tausend Kinder stehen an – Menge (Kinder) auf der Straße, Zähler bis 5.000 €, Geldregen über der Luke
sh(E[8] + 0.06, (t, q) => { vorgarten(); strasse({ armeHoch: (i) => (i % 4 === 0 ? 1 : 0), huepf: (i) => 0.06 * Math.max(0, Math.sin(t * 6 + i)) }); const tf = wz("fünftausend", 8);
  const tp = VP(13.4, 0.04, -13.6); TISCHCHEN.visible = true; TISCHCHEN.position.copy(tp); TISCHCHEN.rotation.set(0, Math.PI / 2, 0); KASSE.visible = true; KASSE.position.set(tp.x, tp.y + 1.58, tp.z); KASSE.rotation.set(0, -Math.PI / 2, 0);
  schild(VP(12.0, 0.04, -10.6), -Math.PI / 2 - 0.5, [B.T({ de: "TUNNEL", en: "TUNNEL" }), B.T({ de: "5 € / FAHRT", en: "$5 / RIDE" })]);
  stellen(ich, VP(14.8, 0.04, -12.0), zu(VP(14.8, 0, -12), MITTE), { ges: "lachen", armL: 2.5, armR: 2.5 });
  geld(B.zaehlen(t, Z[8] + 0.3, tf + 0.3, 5, 5000)); if (t > tf) plus("+" + betrag(5000), tf);
  if (t < tf - 0.3) Z_.mengeZahl = { text: () => (EN_ ? "$5" : "5 €"), farbe: GRUEN, groesse: 0.45 };
  Al.geldSetzen(t, true, { x: LUKE_V.x - 3, y: 7, z: LUKE_V.z, t0: tf - 0.5, kraft: 3, n: 60 });
  kamera.fahrt(q, VP(-14, 20, 30), VP(-12, 17, 24), VP(4, 1, -10), VP(5, 1, -12), 58); tagLicht(); wisch(t, 8); });
// 9 Fernsehen: „Längster Kindertunnel der Welt“, Opa steht davor
sh(E[9] + 0.06, (t, q) => { stube(); TV(); const op = loc(R_S, 3.8, 0, 4.2); stellen(opa, op, zu(op, loc(R_S, 6.8, 0, 1)), { ges: "staunen", armL: 0.35, armR: 0.35 });
  if (t > wz("welt", 9) - 0.3) karte("#1 DER WELT", "#1 IN THE WORLD", "gelb");
  kamera.fahrt(q, loc(R_S, -3.4, 5.2, -0.4), loc(R_S, -2.6, 5.0, 0.0), loc(R_S, 5.0, 3.0, 2.9), loc(R_S, 5.2, 3.0, 2.9), 60); innen(0.7); wisch(t, 9); });
// 10 Nur Opa wird ganz blass (Nahaufnahme, Gesicht wechselt bei „blass“ zur blassen Haut)
sh(E[10] + 0.06, (t, q) => { stube("#f8f8ff", 11); const bl = t > wz("blass", 10) - 0.25; const o = bl ? opaBlass : opa;
  stellen(o, OPA_ST, RY_L, { ges: bl ? "angst" : "ernst", armL: 0.35, armR: 0.35 });
  const k = kopfZiel(o, -0.1); kamera.fahrt(q, k.clone().add(V(4.6, 0.3, 0.6)), k.clone().add(V(4.0, 0.3, 0.5)), k, k, 44); innen(1.5, "#f8f8ff"); Z_.vignette = 0.6; wisch(t, 10); });
// 11 Opa: „So haben sie im Vietnamkrieg gebaut. In Cu Chi.“ – Karte mit Jahreszahlen, dann Ortsname
sh(E[11] + 0.06, (t, q) => { stube("#f8f8ff", 11); stellen(opaBlass, OPA_ST, RY_L + 0.2, { ges: redet(t, "ernst"), armL: 0.35, armR: 1.2, armRz: -0.15 });
  if (t > wz("cu", 11) - 0.3) karte("CU CHI, VIETNAM", "CU CHI, VIETNAM", "gelb"); else if (t > wz("vietnamkrieg", 11) - 0.3) karte("VIETNAMKRIEG 1955–1975", "VIETNAM WAR 1955–1975", "gelb");
  const k = kopfZiel(opaBlass, -0.2); kamera.fahrt(q, k.clone().add(V(4.8, 0.4, 1.4)), k.clone().add(V(4.3, 0.35, 1.2)), k, k, 46); innen(1.5, "#f8f8ff"); Z_.vignette = 0.55; wisch(t, 11); });
// 12 Cu Chi: Querschnitt im Dschungel – über 200 km Gänge, drei Etagen; Menschen mit Strohhut graben, kochen, tragen (keine Waffen)
sh(E[12] + 0.06, (t, q) => { tag(); SW.flammen(t); SW.nebel(t, 0.5); const [L1, L2, L3] = SW.ETAGE;
  const g = BAUER[0]; stellen(g, SW.pos(7.0, L3, -3.4), Math.PI / 2, { ges: "ernst", armR: 1.2 + 0.5 * Math.sin(t * 4), armL: 1.1 + 0.5 * Math.sin(t * 4), armRz: -0.1, neig: 0.25 + 0.15 * Math.sin(t * 4) });
  g.updateMatrixWorld(true); const h = Fg.handPos(g, true); SCHAUFEL.visible = true; SCHAUFEL.position.copy(h).add(V(0.9, -1.6, 0)); SCHAUFEL.rotation.set(0, 0, -0.5 - 0.3 * Math.sin(t * 4));
  stellen(BAUER[1], SW.pos(15.2, L1 - 1, -3.0), 0.4, { ges: "froh", armR: 1.3, armL: 0.35 });
  stellen(BAUER[2], SW.pos(-8 + 2.2 * q, L2, -3.4), Math.PI / 2, { lauf: 1, phase: t * 6, ges: "froh", armL: 1.0, armR: 1.0 });
  const tk = wz("kilometer", 12), te = wz("etagen", 12);
  if (t > te - 0.3) karte("3 ETAGEN", "3 LEVELS", "gelb"); else if (t > tk - 0.3) karte("> 200 KM", "> 200 KM", "gelb"); else karte("CU CHI", "CU CHI", "gelb");
  const q1 = B.easeIO(kl((t - Z[12]) / 1.8)); B.blick(SW.pos(2, 1.2 - 15 * q1, 40 + 32 * q1), SW.pos(2, 3 - 19 * q1, -12 + 12 * q1)); Wt.cam.fov = 58;
  tagLicht(); wisch(t, 12); });
// 13 Küchenrauch: Wölkchen ziehen vom Topf durch den langen Kanal und kommen weit weg zwischen den Büschen heraus – wie Nebel
sh(E[13] + 0.06, (t, q) => { tag(); SW.flammen(t); const tn = wz("nebel", 13); SW.nebel(t, 0.6 + 0.8 * kl((t - Z[13]) / 2.5)); kanalRauch(t, true);
  stellen(BAUER[1], SW.pos(15.2, SW.ETAGE[0] - 1, -3.0), 0.4, { ges: "froh", armR: 1.3, armL: 0.35 });
  if (t > tn - 0.3) karte("WIE NEBEL", "LIKE FOG", "gelb"); else if (t > wz("weit", 13) - 0.3) karte("RAUCH → WEIT WEG", "SMOKE → FAR AWAY", "gelb");
  const qq = B.easeIO(kl((t - Z[13]) / (E[13] - Z[13] - 0.3)));
  B.blick(SW.pos(17 + 21 * qq, -8.5 + 8.5 * qq, 15 + 5 * qq), SW.pos(18 + 21.5 * qq, -8.5 + 8.5 * qq, -3.5)); Wt.cam.fov = 54; tagLicht(); wisch(t, 13); });
// 14 Opa: „Und ich weiß, wer da unten jeden Abend kocht.“ (Nahaufnahme, wieder normale Farbe, verschmitzt)
sh(E[14] + 0.06, (t, q) => { stube("#fff0d8", 11); stellen(opa, OPA_ST, RY_L + 0.3, { ges: redet(t, "idee"), armL: 0.35, armR: 1.4, armRz: -0.2 });
  if (t > wz("kocht", 14) - 0.3) Al.kopfzahl(opa, "?", { farbe: GOLD, groesse: 0.8, hoehe: 1.9 });
  const k = kopfZiel(opa, -0.2); kamera.fahrt(q, k.clone().add(V(4.4, 0.4, -1.2)), k.clone().add(V(3.9, 0.35, -1.0)), k, k, 46); innen(1.5); wisch(t, 14); });
// 15 Mama! Sie steht in der Tunnelküche am Ofen und rührt im Topf → ihr eigener Eingang: der Kühlschrank in unserer Küche führt nach unten
sh(E[15] + 0.06, (t, q) => { const tk = wz("eingang", 15) - 0.2;
  if (t < tk) { kammer(t, 11); const mp = ET.pos(2.2, 0, 6.2), ofen = ET.pos(2.4, 0, 8.4), KM = ET.pos(3.4, 3.6, 2.2);
    stellen(mama, mp, t > Z[15] + 0.5 ? zu(mp, KM) : zu(mp, ofen), { ges: t > Z[15] + 0.5 ? "staunen" : "froh", armR: t > Z[15] + 0.5 ? 0.6 : 1.5, armL: 0.35 });
    Al.rauch(t, true, { x: ofen.x, y: 2.9, z: ofen.z, t0: 0, staerke: 0.28 }); ET.licht(0, ET.pos(2.8, 3.4, 4.0), 6, "#ffa050");
    karte("MAMA?!", "MOM?!", "gelb"); kamera.fahrt(kl((t - Z[15]) / (tk - Z[15])), KM, KM.clone().add(V(-0.2, -0.1, 0.8)), kopfZiel(mama, -0.8), kopfZiel(mama, -0.8), 52); licht(0.45, "#ffb070", 0.4, "#ffd0a0"); }
  else { Al.raumlicht(R_K, 9); R_K.kuehl.forEach(m => m.visible = false); KUEHL.visible = true; KUEHL.position.copy(loc(R_K, 4.6, 0, -4.3)); KUEHL.rotation.set(0, 0, 0); KUEHL.userData.setze(1);
    const ip = loc(R_K, 3.4, 0, 0.6); stellen(ich, ip, zu(ip, loc(R_K, 4.6, 0, -4.3)), { ges: "staunen", armL: 0.35, armR: 0.35 });
    if (t > wz("kühlschrank", 15) - 0.3) karte("GEHEIMER EINGANG", "SECRET ENTRANCE", "gelb");
    kamera.fahrt(kl((t - tk) / (E[15] - tk)), loc(R_K, 1.0, 4.0, 1.4), loc(R_K, 1.6, 3.8, 0.4), loc(R_K, 4.5, 2.7, -4.0), loc(R_K, 4.6, 2.7, -4.2), 56); innen(0.8);
    Wt.grade.uniforms.uWisch.value = B.wisch(t, tk); } wisch(t, 15); });
// 16 Mama: „Zehn Jahre hatte ich da unten meine Ruhe!“ – sitzt in ihrer Ruheecke im Tunnel (Sofa, Lampe, Tee)
sh(E[16] + 0.06, (t, q) => { kammer(t, 12); const mp = ET.pos(-3.45, 0.3, 6.8); stellen(mama, mp, Math.PI / 2, { sitz: 1, ges: redet(t, "ernst"), armL: 0.9, armR: 1.3 + 0.2 * Math.sin(t * 5), armRz: -0.2 });
  if (t > wz("ruhe", 16) - 0.3) karte("10 JAHRE RUHE", "10 YEARS OF PEACE", "gelb");
  const k = kopfZiel(mama, -0.5); kamera.fahrt(q, k.clone().add(V(4.6, 0.6, 1.0)), k.clone().add(V(4.0, 0.5, 0.8)), k, k, 50); licht(0.55, "#ffc890", 0.5, "#ffd0a0"); ET.licht(0, ET.pos(-1.0, 3.6, 6.8), 8, "#ffc890"); wisch(t, 16); });
// 17 Seitdem kostet jede Fahrt zehn Euro – an Mama: Mama sitzt mit der Kasse an der Luke, neues Schild, Kinderschlange, ich daneben
sh(DAUER + 1, (t, q) => { vorgarten(); strasse({ ohne: (x, z) => z < MITTE.z - 16 }); const tz = wz("zehn", 17), tm = wz("mama", 17);
  const tp = VP(13.4, 0.04, -13.6); TISCHCHEN.visible = true; TISCHCHEN.position.copy(tp); TISCHCHEN.rotation.set(0, Math.PI / 2, 0); KASSE.visible = true; KASSE.position.set(tp.x, tp.y + 1.58, tp.z); KASSE.rotation.set(0, -Math.PI / 2, 0);
  STUHL.visible = true; const sp = VP(15.4, 0.04, -13.6); STUHL.position.copy(sp); STUHL.rotation.set(0, -Math.PI / 2, 0); STUHL.rotation.set(0, -Math.PI / 2 - 0.6, 0); stellen(mama, sp.clone().add(V(0.1, -0.03, 0)), -Math.PI / 2 - 0.6, { sitz: 1, ges: "lachen", armL: 0.9, armR: 1.3 });
  schild(VP(12.0, 0.04, -10.6), -Math.PI / 2 - 0.5, [B.T({ de: "TUNNEL", en: "TUNNEL" }), B.T({ de: "10 € → MAMA", en: "$10 → MOM" })]);
  const ip = VP(13.2, 0.04, -10.4); stellen(ich, ip, zu(ip, sp), { ges: t > tm - 0.3 ? "schwitzen" : "staunen", armL: 0.35, armR: 0.35 });
  if (t > tm - 0.3) { Z_.zaehler = { wert: B.T({ de: "MEINS: 0 €", en: "MINE: $0" }), einheit: "", farbe: "rot" }; plus(B.T({ de: "+10 € MAMA", en: "+$10 MOM" }), tm - 0.3); }
  else if (t > tz - 0.3) karte("10 € / FAHRT", "$10 / RIDE", "gelb");
  kamera.fahrt(q, VP(10.4, 4.0, -22.4), VP(10.6, 3.8, -21.4), VP(14.4, 2.5, -13.4), VP(14.4, 2.5, -13.2), 52); tagLicht(); Z_.vignette = 0.45; wisch(t, 17); });

B.start({ grund: (t) => { ALLE_F.forEach(f => f.visible = false); [LUKE_Z, LUKE_G, LUKE_K, KASSE, TISCHCHEN, STUHL, SCHILD, PFOSTEN, SCHAUFEL, KUEHL, tvBild].forEach(o => o.visible = false);
  kanalRauch(t, false); SH.nebel(t, 0); SW.nebel(t, 0); ET.aus(); R_K.kuehl.forEach(m => m.visible = true); VG_WEG.forEach(o => o.visible = true); ET.haengelampe.forEach(o => o.visible = true); Wt.U.uAbend.value = 0; } });
