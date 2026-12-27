// Probe 26.12.: Blockfiguren (3D) im neuen Look – Grundlage für den Wechsel zurück zu 3D-Figuren (Auftrag Jonathan 26.12.)
import * as B from "../folge.js";
B.neuerLook({ figuren: "3d" });
const { V, sh, kamera, Fg, Al, Wt } = B;
await B.laden();
const S = await import("../bausteine.js");
const P = Al.BUNTDORF.pos;
const ich = Fg.figur({ hemd: "#f6a52a", hose: "#2a3858", haare: "#5a3418", skala: 0.74 });
const papa = Fg.figur({ hemd: "#f6f4ee", hose: "#6a6a78", haare: "#2a1a10", skala: 1.0 });
const finster = Fg.figur({ hemd: "#3a2a4a", hose: "#1c1820", haare: "#1c1820", skala: 0.74 });
sh(4, (t, q) => { S.tag(); B.sonne(0.75, 0.85); [[ich, -1.6, "froh"], [papa, 0.4, "lachen"], [finster, 2.4, "wuetend"]].forEach(([f, x, g]) => S.stell(f, P(38 + x, 0.28, 4), 0, { ges: g, armR: 1.4 }));
  kamera.fahrt(q, P(38.4, 3.4, 13), P(38.4, 3.4, 12), P(38.4, 2.4, 4), P(38.4, 2.4, 4), 44); });
sh(B.F.DAUER + 1, (t, q) => { S.tag(); kamera.fahrt(0, P(38, 3, 12), P(38, 3, 12), P(38, 2, 4), P(38, 2, 4), 44); });
B.start({ eigeneAutos: true, nach: S.nach, grund: (t) => { S.grund(t); } });
