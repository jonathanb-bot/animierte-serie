// Bibliothek der 2D-Figuren (Jonathan 20.12.): Hauptfiguren + Menge im Rundkopf-Stil in der 3D-Welt (Buntdorf). Testbilder:
//   FOLGE=bibliothek-2d FORMAT=quer node mitten.cjs 2,6,10,14,18   (Tag, Gehen, Menge, Nacht, Sitzen/Liegen)
import * as B from "../folge.js";
const { V, sh, licht, kamera, Fg, Al, Rq, Wt, Z_ } = B;
Fg.zweiD();
await B.laden();
export const FIG = await import("./figuren.js");
const { ich, opa, mama, papa, bruder, oma } = FIG;
const P = Al.BUNTDORF.pos;
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const nacht = () => { Wt.U.uTag.value = 0; Wt.hemi.intensity = 0.7; Wt.hemi.color.set("#7a8ad0"); };
const stell = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); return f; };
const REIHE = [[opa, -3.6], [mama, -1.8], [ich, 0], [bruder, 1.5], [papa, 3.2], [oma, 5.0]];
const reihe = (t, o = {}) => REIHE.forEach(([f, z], i) => stell(f, P(-7.4, 0.3, 30 + z), Math.PI / 2 + (o.dreh ?? 0) * (i - 2.5) * 0.12, { atmen: t + i, ...(o.pose?.(f, i, t) ?? {}) }));
const POSEN = { [opa.name]: { ges: "grinsen", armR: 1.2, handR: "daumen" }, [mama.name]: { ges: "froh", armL: 2.5, handL: "offen" }, [ich.name]: { ges: "cool", armR: 2.6, armRz: -0.2, handR: "peace", handL: "tasche" },
  [bruder.name]: { ges: "lachen", armL: 2.9, armR: 2.9, handL: "offen", handR: "offen" }, [papa.name]: { ges: "zwinkern", armR: 1.5, handR: "zeigen" }, [oma.name]: { ges: "froh", armL: 0.6 } };
// 0–4 s: Familie am Tag vor den Läden
sh(4, (t, q) => { tag(); reihe(t, { pose: (f) => POSEN[f.name] }); kamera.fahrt(q, P(6.5, 3.0, 31.6), P(5.8, 2.9, 30.8), P(-7.4, 2.6, 30.7), P(-7.4, 2.6, 30.7), 50); licht(); });
// 4–8 s: ich läuft, Bruder rennt hinterher
sh(8, (t, q) => { tag(); const z = 24 + (t - 4) * 2.4; stell(ich, P(-7.2, 0.3, z), 0, { lauf: 1, phase: t * 7, ges: "reden", mund: Math.sin(t * 9) > 0 ? "reden" : "froh", handL: "tasche" });
  stell(bruder, P(-8.4, 0.3, z - 3.2), 0, { renn: 1, phase: t * 10, ges: "begeistert", armR: 0.4 }); kamera.fahrt(q, P(4, 2.8, z - 6), P(4, 2.8, z - 4), P(-7.6, 2.3, z - 1), P(-7.6, 2.3, z), 48); licht(); });
// 8–12 s: Menge auf dem Platz jubelt, ich vorne
sh(12, (t, q) => { tag(); Z_.menge = { dx: Al.BUNTDORF.platz.x, dz: Al.BUNTDORF.platz.z, armeHoch: (i) => (Math.sin(t * 3 + i) > 0 ? 1 : 0), huepf: (i) => Math.max(0, Math.sin(t * 6 + i)) * 0.4 };
  const p0 = Al.BUNTDORF.platz.clone().add(V(-18, 0.3, 0)); stell(ich, p0, Math.PI / 2, { ges: "geschockt", armL: 1.0, armR: 1.0, handL: "offen", handR: "offen" });
  kamera.fahrt(q, p0.clone().add(V(-9, 4.5, -3)), p0.clone().add(V(-8, 4.2, -2)), p0.clone().add(V(8, 1.5, 0)), p0.clone().add(V(8, 1.5, 0)), 52); licht(); });
// 12–16 s: Nacht, gleiche Familie, andere Gesichter
sh(16, (t, q) => { nacht(); reihe(t, { pose: (f, i) => ({ ges: ["angst", "staunen", "verwirrt", "weinen", "wuetend", "schwitzen"][i] }) }); kamera.fahrt(q, P(6.5, 3.0, 31.6), P(6.0, 3.0, 31.2), P(-7.4, 2.6, 30.7), P(-7.4, 2.6, 30.7), 50); licht(1.0, "#c8d0ff", 0.8, "#c0a0ff"); });
// 16–20 s: Opa sitzt auf einer Kiste, ich liegt schlafend daneben
sh(20, (t, q) => { tag(); stell(opa, P(-7.4, 1.25, 30), Math.PI / 2, { sitz: 1, ges: "nachdenken" }); stell(ich, P(-7.2, 0.4, 33.2), Math.PI, { liegen: 1, ges: "schlaf" });
  stell(mama, P(-8.2, 0.3, 27.4), Math.PI / 2 + 0.4, { ges: "peinlich", armR: 2.2, handR: "offen" }); kamera.fahrt(q, P(5, 3, 30.5), P(5, 3, 30.5), P(-7.4, 1.8, 30.5), P(-7.4, 1.8, 30.5), 50); licht(); });
sh(B.F.DAUER + 50, () => { tag(); kamera.fahrt(0, P(5, 3, 30), P(5, 3, 30), P(-7, 2, 30)); });
B.start({ untertitel: false });
