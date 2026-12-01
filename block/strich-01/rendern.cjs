// Alle Bilder (Issue #50: 30 fps, Kodieren auf 1080×1920; FPS=60 nur auf Wunsch) nach frames/: PLAN=plan_final.json [VON=0 BIS=n] [TEILE=3] node rendern.cjs
const { chromium } = require("playwright"); const fs = require("fs"); const path = require("path");
(async () => { process.chdir(path.join(__dirname, "..")); await require("../server.cjs")();
  const plan = process.env.PLAN || "plan_final.json", ord = path.join(__dirname, process.env.ORDNER || "frames"); fs.mkdirSync(ord, { recursive: true });
  const b = await chromium.launch(); const n = +(process.env.TEILE || 3); const seiten = [];
  for (let i = 0; i < n; i++) { const p = await b.newPage({ viewport: { width: 400, height: 400 } }); p.on("pageerror", e => console.log("[fehler]", e.message));
    await p.goto(`http://127.0.0.1:8767/strich-01/strich.html?plan=${plan}`); await p.waitForFunction(() => window.bereit === true, null, { timeout: 60000 }); seiten.push(p); }
  const FPS = +(process.env.FPS || 30), D = await seiten[0].evaluate(() => window.DAUER), N = Math.ceil(D * FPS), von = +(process.env.VON || 0), bis = Math.min(N, +(process.env.BIS || N)); let fertig = 0; const t0 = Date.now();
  await Promise.all(seiten.map(async (p, k) => { for (let f = von + k; f < bis; f += n) { const datei = path.join(ord, String(f).padStart(5, "0") + ".jpg"); if (process.env.WEITER && fs.existsSync(datei)) continue;
    const d = await p.evaluate(t => { window.renderAt(t); return document.getElementById("c").toDataURL("image/jpeg", 0.93); }, f / FPS); fs.writeFileSync(datei, Buffer.from(d.split(",")[1], "base64"));
    if (++fertig % 300 === 0) console.log(fertig, "Bilder,", ((Date.now() - t0) / fertig).toFixed(0), "ms/Bild"); } }));
  console.log("fertig", bis - von, "Bilder von", N, "in", ((Date.now() - t0) / 1000).toFixed(0), "s"); await b.close(); process.exit(0); })();
