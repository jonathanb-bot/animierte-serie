// Probe: neuer Look in den Standard-Kulissen (Buntdorf Tag/Nacht/Menge, Vorstadt, Küche, Stube, Klasse, Aula)
import * as B from "../folge.js";
B.neuerLook();
const { V, sh, licht, kamera, Fg, Al, Wt, Z_ } = B; await B.laden();
const { ich, opa, mama, papa } = await import("../bibliothek-2d/figuren.js");
const P = Al.BUNTDORF.pos, stell = (f, p, ry, o = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, o); };
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); }, nacht = () => { Wt.hemi.intensity = 0.7; Wt.hemi.color.set("#7a8ad0"); };
sh(2, (t, q) => { tag(); stell(ich, P(-7.4, 0.3, 30), 1.57, { ges: "lachen", armR: 2.6, handR: "offen" }); stell(opa, P(-7.4, 0.3, 33), 1.57, { ges: "nachdenken", zielR: "kinn", zielL: "huefte" }); kamera.fahrt(q, P(6.5, 3, 31.6), P(5.8, 2.9, 31), P(-7.4, 2.8, 31.5), P(-7.4, 2.8, 31.5), 46); licht(); });
sh(4, (t, q) => { tag(); Z_.menge = { dx: Al.BUNTDORF.platz.x, dz: Al.BUNTDORF.platz.z }; const p = Al.BUNTDORF.platz.clone().add(V(-18, 0.3, 0)); kamera.fahrt(q, p.clone().add(V(-9, 6, -3)), p.clone().add(V(-8, 6, -2)), p.clone().add(V(8, 1.5, 0)), p.clone().add(V(8, 1.5, 0)), 52); licht(); });
sh(6, (t, q) => { nacht(); stell(mama, P(-7.4, 0.3, 30), 1.57, { ges: "geschockt", zielL: "wange", zielR: "wange", handL: "offen", handR: "offen" }); kamera.fahrt(q, P(4, 3, 31), P(4, 3, 31), P(-7.4, 2.8, 30.5), P(-7.4, 2.8, 30.5), 50); licht(1.0, "#c8d0ff", 0.8, "#c0a0ff"); });
const raum = (n, x, z) => (t, q) => { const R = Al[n], g = R.g.position; Al.raumlicht(R, 12); stell(papa, V(g.x + x, 0, g.z + z), 0.2, { ges: "stolz", zielL: "huefte", armR: 1.4, handR: "zeigen" }); kamera.fahrt(q, V(g.x - 3.4, 4.4, g.z + 6.2), V(g.x - 3.2, 4.3, g.z + 6), V(g.x + x, 2.9, g.z + z), V(g.x + x, 2.9, g.z + z), 58); licht(0.6, "#ffe8d0", 0.4, "#f0d0ff"); };
sh(8, (t, q) => { const R = Al.KUECHE, g = R.g.position; Al.raumlicht(R, 12); stell(papa, V(g.x + 1.2, 0, g.z - 1), 0.2, { ges: "froh", zielL: "huefte" }); kamera.fahrt(q, V(g.x - 1.5, 4, g.z + 4), V(g.x - 1.5, 4, g.z + 4), V(g.x + 1, 2.9, g.z - 1), V(g.x + 1, 2.9, g.z - 1), 58); licht(0.6); }); sh(10, raum("STUBE", 1.5, 0.5)); sh(12, raum("KLASSE", 1.5, -1)); sh(14, raum("AULA", 0, 6));
sh(16, (t, q) => { tag(); const g = Al.VORSTADT.g.position; stell(ich, V(g.x + 6, 0.05, g.z), 0.3, { ges: "froh", lauf: 1, phase: t * 7 }); kamera.fahrt(q, V(g.x + 1, 4, g.z + 14), V(g.x + 1, 4, g.z + 13), V(g.x + 6, 3, g.z), V(g.x + 6, 3, g.z), 52); licht(); });
sh(B.F.DAUER + 9, () => { tag(); licht(); });
B.start({ untertitel: false });
