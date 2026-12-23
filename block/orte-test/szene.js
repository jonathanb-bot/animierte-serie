// Test: alle Kulissen aus kulissen.js mit STARS und LEUTEN.  FORMAT=quer|(leer) python3 bogen.py orte-test 1,5,9,…  (?nur=0 nicht nötig, jeder Ort wird erst bei Bedarf gebaut)
import * as B from "../folge.js"; B.neuerLook(); await B.laden();
const S = await import("../bausteine.js"), K = await import("../kulissen.js"); const { V, sh, kamera, Fg, Wt } = B; const { stell } = S;
const { STARS, LEUTE } = await import("../bibliothek-2d/stars.js"); const { ich, opa, bruder } = await import("../bibliothek-2d/figuren.js"); const { ROLLEN } = await import("../bibliothek-2d/rollen.js");
const F = {}; const f = (n) => F[n] ??= (() => { const x = Fg.figur({ ...(STARS[n]?.opt ?? LEUTE[n] ?? ROLLEN[n]), aufloesung: 1.1 }); x.name = n; return x; })();
const hoch = innerHeight > innerWidth;
const G = { freizeitpark: [["bello", -5, 1, { ges: "lachen", armL: 1.5, armR: 1.5 }], ["karl", 3.4, 0.5, { ges: "liebevoll", armL: 1.2, armR: 1.2 }], ["influencerin", -9, -4, { armR: 1.6, ges: "lachen" }], ["verkehrskind", 7.5, -3, { armR: 1.2, ges: "froh" }]],
  supermarkt: [["blitz", 3.6, 0, { ges: "lachen", armR: 2.2 }], ["toni", -3.6, 0.6, { ges: "geschockt" }], ["schlafmuetze", 11.6, -2.4, { ges: "muede", armR: 0.9 }], ["koechin", -5.2, -7, { ges: "froh", armR: 1.2 }]],
  flughafen: [["turbo", 4, 1, { ges: "froh", lauf: 1 }], ["pilot", -5, -3, { ges: "cool", armR: 2.2 }], ["stempel", 8.5, -4, { ges: "ernst", armR: 0.8 }], ["reporterin", -9, -4, { ges: "froh", armR: 1.2 }]],
  unterwasser: [["miez", 3.4, 0, { ges: "genervt" }], ["zopp", -3.6, 0.5, { ges: "staunen" }], ["kapitaen", 7, -5, { ges: "froh", armR: 1.4 }]],
  raumstation: [["bob", -4.6, -3, { ges: "froh", armR: 2.2 }], ["zopp", 4, -1, { ges: "lachen", armL: 2 }], ["astronautin", 8, -6, { ges: "froh" }]],
  burg: [["ritter", -4.4, -3, { ges: "ernst" }], ["koenig", 3.6, -3, { ges: "grinsen" }], ["hirte", -8, -6, { ges: "froh", armR: 0.4 }], ["prinzessin", 7, -7, { ges: "staunen" }]],
  klassenzimmer: [["lehrer", -4.6, -11, { ges: "ernst", armR: 1.8, handR: "zeigen" }], ["ruby", 6, -6, { ges: "frech", armR: 1.2 }], ["skater", 9.6, -3, { ges: "genervt" }]],
  kiosk: [["kalle", -6, -13.2, { ges: "froh", armR: 1.2 }, 0.0], ["gerda", 3.2, 0, { ges: "wuetend" }], ["postbote", -11, -5, { ges: "froh" }], ["finster", 7.5, -4, { ges: "wuetend" }]] };
Object.keys(G).forEach((n, i) => sh((i + 1) * 4, (t, q) => { const O = K[n](); O.an(t); K.licht(O); Wt.boden.visible = false;
  const m = { klassenzimmer: [0.2, -7], raumstation: [0, -4] }[n] ?? [0, 0]; stell(ich, O.pos(m[0], 0, m[1]), 0.1, { ges: "begeistert", armL: 2.4, handL: "offen" }); for (const [w, x, z, p, y] of G[n]) stell(f(w), O.pos(x * (hoch && Math.abs(x) < 6 ? 0.6 : 1), n === "kiosk" && w === "kalle" ? 0.9 : 0, z), x > 0 ? -0.2 : 0.2, { phase: t * 8, ...p });
  const z0 = m[1], a = hoch ? [18, 5.2, 5.4] : [15, 4.4, 5.6]; kamera.fahrt(q, O.pos(0.8, a[1], z0 + a[0]), O.pos(-0.6, a[1], z0 + a[0] - 1), O.pos(0, a[2], z0 - 8), O.pos(0, a[2], z0 - 8), hoch ? 58 : 52); }));
sh(B.F.DAUER + 50, (t) => { K.kiosk().an(t); S.tag(); kamera.fahrt(0, V(0, 5, 10), V(0, 5, 10), V(0, 3, 0)); });
B.start({ untertitel: false, grund: (t) => { S.grund(t); K.aus(); Wt.himmel.visible = true; Wt.boden.visible = true; }, nach: S.nach });
