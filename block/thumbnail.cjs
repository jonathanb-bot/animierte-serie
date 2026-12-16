// Rohbild für ein YouTube-Thumbnail (Jonathan 16.12.: „bei den langen Videos ein Thumbnail, interessant, spannend, passend“).
// Rendert die Szene einer Folge zu Zeitpunkt(en) in 1920×1080 bzw. 1080×1920 OHNE Untertitel, Karten und Zähler (nur das 3D-Bild).
//   FOLGE=quer-q05 FORMAT=quer [SPRACHE=en] [PLAN=en/plan_final.json] node block/thumbnail.cjs 123.4[,200.1] → <folge>/thumb_roh/<t>.png
// Danach python3 block/thumbnail.py setzt den Titel-Text darauf.
const { chromium } = require("playwright"); const path = require("path"); const fs = require("fs");
const FOLGE = process.env.FOLGE; process.chdir(path.join(__dirname, FOLGE)); const QUER = process.env.FORMAT === "quer";
(async () => { await require("./server.cjs")(); const b = await chromium.launch({ executablePath: fs.existsSync("/opt/pw-browsers/chromium") ? "/opt/pw-browsers/chromium" : undefined, args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
  const p = await b.newPage({ viewport: QUER ? { width: 1280, height: 720 } : { width: 720, height: 1280 }, deviceScaleFactor: 1.5 }); p.on("pageerror", e => console.log("[fehler]", e.message));
  await p.goto(`http://127.0.0.1:8767/folge.html?folge=${FOLGE}&plan=${process.env.PLAN || "plan_final.json"}${process.env.SPRACHE ? "&sprache=" + process.env.SPRACHE : ""}${QUER ? "&format=quer" : ""}`);
  await p.waitForFunction(() => window.bereit === true, null, { timeout: 300000 });
  fs.mkdirSync("thumb_roh", { recursive: true });
  for (const t of (process.argv[2] || "").split(",").filter(Boolean).map(Number)) {
    await p.evaluate(t => window.renderAt(t), t);
    // alles außer dem 3D-Bild ausblenden (Untertitel, Karten, Zähler, Plus-Anzeige)
    await p.evaluate(() => document.querySelectorAll("body *").forEach(e => { if (e.tagName !== "CANVAS" && !e.querySelector("canvas")) e.style.visibility = "hidden"; }));
    await p.screenshot({ path: `thumb_roh/${t.toFixed(2)}.png` }); console.log("thumb_roh/" + t.toFixed(2) + ".png");
    await p.evaluate(() => document.querySelectorAll("body *").forEach(e => e.style.visibility = ""));
  }
  await b.close(); })();
