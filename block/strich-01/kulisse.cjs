// Küchen-Standbilder rendern: node kulisse.cjs [weit theke tuer] [--klein]
const { chromium } = require("playwright"); const fs = require("fs"); const path = require("path");
(async () => { process.chdir(path.join(__dirname, "..")); await require("../server.cjs")();
  const b = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
  const klein = process.argv.includes("--klein"); const W = klein ? 540 : 1440, H = klein ? 960 : 2560;
  const p = await b.newPage({ viewport: { width: W, height: H } }); p.on("pageerror", e => console.log("[fehler]", e.message)); p.on("console", m => { if (!/GL Driver|404|GPU stall/.test(m.text())) console.log("[seite]", m.text()); });
  const ks = process.argv.slice(2).filter(a => !a.startsWith("--")); fs.mkdirSync(path.join(__dirname, "hg"), { recursive: true });
  for (const k of (ks.length ? ks : ["weit", "theke", "tuer"])) {
    await p.goto(`http://127.0.0.1:8767/strich-01/kulisse.html?kamera=${k}&w=${W}&h=${H}`); await p.waitForFunction(() => window.bereit === true, null, { timeout: 300000 });
    const d = await p.evaluate(() => window.bild()); fs.writeFileSync(path.join(__dirname, "hg", `roh_${k}${klein ? "_klein" : ""}.png`), Buffer.from(d.split(",")[1], "base64")); console.log(k, "ok"); }
  await b.close(); process.exit(0); })();
