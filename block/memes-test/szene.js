// Test Meme-Baukasten: FOLGE=memes-test node mitten.cjs 1.2,1.5,…  (0–4 trainiert, 4–8 Hase, 8–12 singen, 12–16 alle zusammen)
import * as B from "../folge.js"; B.neuerLook(); await B.laden();
const S = await import("../bausteine.js"), K = await import("../kulissen.js"), M = await import("../memes.js"); const { V, sh, kamera, Fg, Wt } = B;
const { STARS, LEUTE } = await import("../bibliothek-2d/stars.js"); const { ich, opa, bruder } = await import("../bibliothek-2d/figuren.js"); const f = (o) => Fg.figur({ ...o, aufloesung: 1.2 });
const hugo = f(STARS.hugo.opt), fritz = f(STARS.fritz.opt), sk = f({ ...LEUTE.trainer, haelt: null }), kind = f({ ...LEUTE.verkehrskind, haelt: "kohlblatt", skala: 0.74 }), chor = ["wikinger", "saengerin", "gaertner", "postbote"].map(n => f({ ...LEUTE[n], haelt: null })); const O = K.freizeitpark(); const P = O.pos;
const ort = (t) => { O.an(t); K.licht(O); Wt.boden.visible = false; }; const cam = (q, x = 0, d = 15) => kamera.fahrt(q, P(x + 0.4, 4.0, d + 1), P(x, 4.0, d), P(x, 3.1, 0), P(x, 3.1, 0), 46);
sh(4, (t, q) => { ort(t); M.trainiert(t, sk, P(0, 0, 1), 0.2); cam(q, 0, 13); });
sh(8, (t, q) => { ort(t); M.hoertNicht(t, kind, hugo, P(0, 0, 1), { ab: 6.6 }); cam(q, 0.3, 14); });
sh(12, (t, q) => { ort(t); M.singen(t, fritz, chor, P(0, 0, 1.5)); cam(q, 0, 17); });
sh(B.F.DAUER + 50, (t, q) => { ort(t); M.singen(t, fritz, chor, P(0, 0, -5), { breite: 2.6 }); M.trainiert(t, sk, P(-2.2, 0, 2), 0.2); M.hoertNicht(t, kind, hugo, P(2.1, 0, 3), { abstand: 1.9 }); cam(0, 0, 18); });
B.start({ untertitel: false, grund: (t) => { S.grund(t); K.aus(); M.aus(); Wt.himmel.visible = true; Wt.boden.visible = true; }, nach: S.nach });
