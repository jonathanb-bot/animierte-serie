// Die Familie als 2D-Figuren (Jonathan 20.12.) – gleiche Farben/Erkennungszeichen wie die Blockfiguren (q05/q06):
//   ich: oranger Hoodie offen über schwarzem Shirt, Kopfhörer, rote High-Tops, stachelige braune Haare (abgenommenes Testbild)
//   Opa: Glatze mit weißem Haarkranz, runde Brille, weißer Vollbart, braune Weste über weißem Hemd
//   Mama: rotbraune Haare mit Zopf, pinkes Oberteil mit weißen Punkten   Papa: kurze dunkle Haare, weißes Hemd, karierte graue Hose
//   Bruder: kleiner, strubbelige Haare, rot-weiß gestreiftes Shirt        Oma: grauer Dutt, lila Strickjacke, Brille
// In neuen Folgen: `const { ich, opa, mama, papa, bruder, oma } = await import("../bibliothek-2d/figuren.js");` (nach B.Fg.zweiD()).
import * as B from "../folge.js";
const { Fg } = B;
const mit = (f, id) => { f.name = id; return f; };
export const ich = mit(Fg.figur({ hemd: "#26222a", jacke: "#f6a52a", brust: "◆", kopfhoerer: true, kurzeHose: true, hose: "#2a3858", schuhe: "#e8343a", schuhTyp: "hightop", haare: "#5a3418", frisur: "stachel", haut: "#f0c8a0", skala: 0.78, aufloesung: 1.4 }), "ich");
export const opa = mit(Fg.figur({ hemd: "#f2eee4", weste: "#8a5a3a", hose: "#6a6a72", haare: "#e8e6e2", frisur: "glatze", bart: true, brille: true, haut: "#f0c8a8", skala: 1.02, schuhe: "#3a2a20", aufloesung: 1.25 }), "opa");
export const mama = mit(Fg.figur({ hemd: "#e85a9a", muster: { hemd: "punkte" }, hose: "#2a3a6a", haare: "#8a3a1a", frisur: "zopf", haut: "#e8b890", skala: 1.0, schuhe: "#f0f0f0", aufloesung: 1.25 }), "mama");
export const papa = mit(Fg.figur({ hemd: "#f6f4ee", kragen: true, hose: "#6a6a78", muster: { hose: "karo" }, haare: "#2a1a10", frisur: "kurz", haut: "#d89a6a", skala: 1.1, schuhe: "#2a2a30", aufloesung: 1.25 }), "papa");
export const bruder = mit(Fg.figur({ hemd: "#e83a3a", muster: { hemd: "streifen" }, kurzeHose: true, hose: "#2a3858", haare: "#6a3a18", frisur: "strubbel", haut: "#f0c8a0", skala: 0.62, schuhe: "#2a8ae8", aufloesung: 1.15 }), "bruder");
export const oma = mit(Fg.figur({ hemd: "#f2eee4", jacke: "#8a5ab8", hose: "#4a4a5a", kleid: "#8a5ab8", haare: "#d8d8dc", frisur: "dutt", brille: true, haut: "#f0d0b8", skala: 0.95, schuhe: "#5a3a2a", aufloesung: 1.15 }), "oma");
