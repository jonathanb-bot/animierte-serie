// Titelbild-Szene für folge-32 (Meme-Folge): FOLGE=titel-32 node thumbnail.cjs 1 → thumb_roh, Text mit titelbild.py
import * as B from "../folge.js"; B.neuerLook(); await B.laden();
const S = await import("../bausteine.js"), G = await import("../geldregen.js"); const { V, sh, kamera, Fg, Al, Wt } = B; const { stell } = S; const { ich } = await import("../bibliothek-2d/figuren.js"); const { LEUTE } = await import("../bibliothek-2d/stars.js");
const BD = Al.BUNTDORF, BP = (x, z, y = 0.28) => BD.pos(x, y, z), P = (o, a = 1.2) => Fg.figur({ ...o, haelt: null, haeltL: null, extras: [...(o.extras ?? []), "nasenpommes"], aufloesung: a });
const du = P(ich.userData.s, 2.4), L = ["wikinger", "saengerin", "koechin", "postbote", "trainer", "gaertner"].map(n => P(LEUTE[n]));
sh(B.F.DAUER + 50, (t) => { S.tag(); B.sonne(0.75, 0.85); BD.brunnen.visible = false; G.regen(1.3, BP(40, -3), { rx: 9, rz: 5, h: 13, n: 170 });
  [[-2.7, -2.6], [2.8, -2.6], [1.5, -4.6], [-1.4, -4.8], [4.6, -5.2], [-4.6, -5.2]].forEach(([x, z], i) => stell(L[i], BP(40 + x, z), -0.08 * x, { ges: "schreien", armL: 2.5, armR: 2.5, handL: "offen", handR: "offen" }));
  stell(du, BP(40, 3.6), 0, { ges: "schreien", armL: 2.25, armR: 2.25, handL: "offen", handR: "offen" }); kamera.fahrt(0, BP(40, 10.2, 3.4), BP(40, 10.2, 3.4), BP(40, 3, 3.62), BP(40, 3, 3.62), 49); });
B.start({ untertitel: false, grund: (t) => { S.grund(t); G.regenAus(); BD.brunnen.visible = true; }, nach: S.nach });
