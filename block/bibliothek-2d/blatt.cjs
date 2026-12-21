// Übersichtsblätter der 2D-Bibliothek: node bibliothek-2d/blatt.cjs [gesichter|figuren] [figur] → bibliothek-2d/blatt_<art>.png
const { chromium } = require("playwright"); const path = require("path"); const fs = require("fs");
process.chdir(path.join(__dirname));
(async () => { await require("../server.cjs")(); const b = await chromium.launch({ executablePath: fs.existsSync("/opt/pw-browsers/chromium") ? "/opt/pw-browsers/chromium" : undefined, args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"] });
  const art = process.argv[2] || "gesichter", fig = process.argv[3] || "ich"; const p = await b.newPage({ viewport: { width: 1200, height: 800 } }); p.on("pageerror", e => console.log("[fehler]", e.message));
  await p.goto(`http://127.0.0.1:8767/bibliothek-2d/blatt.html?art=${art}&figur=${fig}`); await p.waitForFunction(() => window.fertig === true, null, { timeout: 120000 });
  const el = await p.$("#c"); const ziel = `blatt_${art}${art === "gesichter" ? "_" + fig : ""}.png`; await el.screenshot({ path: ziel }); console.log(ziel); await b.close(); process.exit(0); })();
