// Renders site/share.png (1200x630 link preview) from tools/share_card.html.  Run: node tools/share_card.js
const { chromium } = require("playwright"), path = require("path");
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto("file://" + path.join(__dirname, "share_card.html")); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  await p.screenshot({ path: path.join(__dirname, "..", "site", "share.png") }); await b.close(); console.log("wrote site/share.png");
})();
