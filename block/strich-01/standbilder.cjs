// Standbilder (Mitte jeder Einstellung oder Zeiten als Argument): PLAN=plan_dummy.json node standbilder.cjs [t1,t2,…]
const { chromium } = require("playwright"); const fs = require("fs"); const path = require("path");
(async () => { process.chdir(path.join(__dirname, "..")); await require("../server.cjs")();
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1440, height: 2560 } }); p.on("pageerror", e => console.log("[fehler]", e.message)); p.on("console", m => console.log("[seite]", m.text()));
  await p.goto(`http://127.0.0.1:8767/strich-01/strich.html?plan=${process.env.PLAN || "plan_final.json"}`); await p.waitForFunction(() => window.bereit === true, null, { timeout: 60000 });
  const G = await p.evaluate(() => window.GRENZEN); let zt = process.argv[2] ? process.argv[2].split(",").map(Number) : G.map((g, i) => ((i ? G[i - 1] : 0) + g) / 2);
  const ord = path.join(__dirname, "bilder"); fs.rmSync(ord, { recursive: true, force: true }); fs.mkdirSync(ord);
  for (const [i, t] of zt.entries()) { await p.evaluate(t => window.renderAt(t), t); const d = await p.evaluate(() => document.getElementById("c").toDataURL("image/jpeg", 0.85)); fs.writeFileSync(path.join(ord, `${String(i).padStart(2, "0")}_${t.toFixed(2)}.jpg`), Buffer.from(d.split(",")[1], "base64")); }
  console.log("fertig", zt.length); await b.close(); process.exit(0); })();
