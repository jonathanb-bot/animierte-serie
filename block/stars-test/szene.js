// Test: alle STARS und LEUTE (bibliothek-2d/stars.js) in der 3D-Welt.  FORMAT=quer python3 bogen.py stars-test 2,6,10,14,18,22
import * as B from "../folge.js";
B.neuerLook();
const { V, sh, licht, kamera, Fg, Al, Wt } = B;
await B.laden();
const { STARS, LEUTE } = await import("../bibliothek-2d/stars.js"); const { ich, opa } = await import("../bibliothek-2d/figuren.js");
const P = Al.BUNTDORF.pos, S = {}, L = {};
for (const n in STARS) { S[n] = Fg.figur({ ...STARS[n].opt, aufloesung: 1.2 }); S[n].name = n; } for (const n in LEUTE) { L[n] = Fg.figur(LEUTE[n]); L[n].name = n; }
const tag = () => { Wt.U.uTag.value = 1; Wt.U.uWolken.value = 1; Wt.hemi.intensity = 1.2; Wt.hemi.color.set("#cfe4ff"); Wt.hemi.groundColor.set("#8a8070"); };
const st = (f, p, ry, pose = {}) => { f.visible = true; f.position.copy(p); f.rotation.set(0, ry, 0); Fg.pose(f, pose); };
const kam = (q, z, b = 6.5, h = 3.0) => kamera.fahrt(q, P(b, h, z), P(b - 0.5, h, z), P(-7.4, 2.2, z), P(-7.4, 2.2, z), 50);
const reihe = (l, z0, ab, t, G) => l.forEach((f, i) => st(f, P(-7.4 + (i % 2) * 0.9, 0.3, z0 + (i - (l.length - 1) / 2) * ab), Math.PI / 2, { atmen: t + i, ...(G?.[f.name] ?? { ges: "froh" }) }));
sh(4, (t, q) => { tag(); reihe([S.toni, S.gerda, ich, S.karl, S.bob], 31, 3.0, t, { toni: { ges: "idee" }, gerda: { ges: "wuetend" }, ich: { ges: "geschockt" }, karl: { ges: "liebevoll", armL: 1.2, armR: 1.2 }, bob: { ges: "lachen", armR: 2.4 } }); kam(q, 31); licht(); });
sh(8, (t, q) => { tag(); reihe([S.zopp, S.miez, S.willi, S.bello, S.turbo], 31, 3.2, t, { zopp: { ges: "staunen" }, miez: { ges: "genervt" }, willi: { ges: "lachen" }, bello: { ges: "lachen", armL: 1.6, armR: 1.6 }, turbo: { ges: "froh", lauf: 1, phase: t * 8 } }); kam(q, 31); licht(); });
sh(12, (t, q) => { tag(); reihe([S.stempel, S.bling, S.ruby, S.kalle, S.blitz, S.finster], 31, 2.7, t, { stempel: { ges: "stolz", armR: 0.8 }, bling: { ges: "grinsen", armR: 0.9 }, ruby: { ges: "frech", armR: 1.2 }, kalle: { ges: "froh", armR: 0.9 }, blitz: { ges: "lachen" }, finster: { ges: "wuetend" } }); kam(q, 31, 7.5, 3.2); licht(); });
const N = Object.values(L); const gr = (a) => (t, q) => { tag(); reihe(N.slice(a, a + 8), 31, 2.2, t, Object.fromEntries(N.map((f, i) => [f.name, { ges: ["froh", "lachen", "frech", "stolz", "staunen"][i % 5], armR: L[f.name].userData.s.haelt ? 0.7 : 0.1 }]))); kam(q, 31, 8.5, 3.2); licht(); };
sh(16, gr(0)); sh(20, gr(8)); sh(24, gr(16)); sh(28, gr(24));
// laufen von der Seite, von hinten, sitzend, liegend
sh(32, (t, q) => { tag(); const l = [S.toni, S.gerda, S.karl, S.bob, S.blitz, S.stempel]; l.forEach((f, i) => st(f, P(-7.4, 0.3, 24 + i * 2.6 + (t - 28)), 0, { lauf: 1, phase: t * 7 + i, ges: "froh" })); kam(q, 31.5, 8, 3.2); licht(); });
sh(36, (t, q) => { tag(); reihe([S.toni, S.zopp, S.miez, S.finster, S.karl, S.bob, S.kalle], 31, 2.4, t); [S.toni, S.zopp, S.miez, S.finster, S.karl, S.bob, S.kalle].forEach(f => { f.rotation.y = -Math.PI / 2; }); kam(q, 31, 8, 3.2); licht(); });
sh(B.F.DAUER + 50, () => { tag(); kam(0, 31); });
B.start({ untertitel: false });
