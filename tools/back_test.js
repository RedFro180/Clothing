// Phone Back button: must close pop-ups (product, preorder list, recently viewed) and only leave the shop when nothing is open.
// Run: node tools/back_test.js   (exit 1 on failure)
const { chromium, devices } = require("playwright");
const path = require("path");
const URL0 = "file://" + path.join(__dirname, "..", "site", "index.html");
const OTHER = "file://" + path.join(__dirname, "..", "site", "policies.html");
(async () => {
  const b = await chromium.launch(); let fails = 0; const errs = [];
  for (const dev of ["Pixel 7", "iPhone 13"]) {
    const c = await b.newContext({ ...devices[dev] }); await c.addInitScript(() => { try { localStorage.setItem("drop-prompt", JSON.stringify({ until: 9e15 })); localStorage.setItem("mascot-hush", "9e15"); } catch (e) {} }); const p = await c.newPage(); p.on("pageerror", e => errs.push(e.message));
    const open = () => p.evaluate(() => [...document.querySelectorAll("dialog[open]")].map(d => d.id).join(",") || "-");
    const ok = (name, cond, extra = "") => { if (!cond) { fails++; console.log(`  FAIL ${dev}: ${name} ${extra}`); } };
    const back = async () => { await p.goBack(); await p.waitForTimeout(350); };
    await p.goto(OTHER); await p.goto(URL0); await p.waitForTimeout(500);
    await p.evaluate(() => document.querySelector("#grid .card").click()); await p.waitForTimeout(300);
    ok("product opens", (await open()) === "pd");
    await p.evaluate(() => document.querySelector("#pdAlsoList .also:nth-child(2)") && document.querySelector("#pdAlsoList .also:nth-child(2)").click()); await p.waitForTimeout(300);
    await back(); ok("Back closes the product", (await open()) === "-", await open()); ok("still in the shop", /index\.html/.test(p.url()), p.url());
    await p.evaluate(() => document.querySelectorAll("#grid .card")[2].click()); await p.waitForTimeout(300);
    await p.evaluate(() => document.querySelector("#pd [data-close]").click()); await p.waitForTimeout(400);
    ok("X closes without reopening", (await open()) === "-", await open());
    await p.evaluate(() => document.querySelector("#bagBtn").click()); await p.waitForTimeout(300);
    await back(); ok("Back closes the list", (await open()) === "-", await open());
    await p.evaluate(() => document.querySelector("#grid .card").click()); await p.waitForTimeout(300);
    await p.keyboard.press("Escape"); await p.waitForTimeout(400); ok("Esc closes", (await open()) === "-");
    // full-screen picture: Back / × / Esc close only the picture, the product stays open
    await p.evaluate(() => document.querySelector("#grid .card").click()); await p.waitForTimeout(300);
    await p.evaluate(() => document.querySelector("#pdImgWrap").click()); await p.waitForTimeout(300);
    ok("tap picture opens full screen", (await open()) === "pd,zoom", await open());
    ok("full screen shows the same picture", await p.evaluate(() => document.querySelector("#zoomImg").src === document.querySelector("#pdImg").src));
    await back(); ok("Back closes only full screen", (await open()) === "pd", await open());
    await p.evaluate(() => document.querySelector("#gFull").click()); await p.waitForTimeout(300);
    ok("corner button opens full screen", (await open()) === "pd,zoom", await open());
    await p.evaluate(() => document.querySelector("#zoom [data-close]").click()); await p.waitForTimeout(400);
    ok("× closes only full screen", (await open()) === "pd", await open());
    await p.evaluate(() => document.querySelector("#pdImgWrap").click()); await p.waitForTimeout(300);
    await p.keyboard.press("Escape"); await p.waitForTimeout(400); ok("Esc closes only full screen", (await open()) === "pd", await open());
    // Forward after Back brings the full-screen view back over the product (not: closes the product)
    await p.evaluate(() => document.querySelector("#gFull").click()); await p.waitForTimeout(300);
    await back(); await p.goForward(); await p.waitForTimeout(350);
    ok("Forward reopens full screen", (await open()) === "pd,zoom", await open());
    // zoom is done on the picture, and closing resets it (the shop is never left magnified)
    await p.evaluate(() => { const i = document.querySelector("#zoomImg"), r = i.getBoundingClientRect(), o = { bubbles: true, pointerType: "touch", pointerId: 7, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2 };
      for (let k = 0; k < 2; k++) { i.dispatchEvent(new PointerEvent("pointerdown", o)); i.dispatchEvent(new PointerEvent("pointerup", o)); } }); await p.waitForTimeout(350);
    ok("double-tap zooms the picture", await p.evaluate(() => /scale\(2\.5\)/.test(document.querySelector("#zoomImg").style.transform)), await p.evaluate(() => document.querySelector("#zoomImg").style.transform));
    ok("page itself is not zoomed", await p.evaluate(() => !window.visualViewport || visualViewport.scale === 1));
    await back(); ok("Back closes zoomed full screen", (await open()) === "pd", await open());
    ok("zoom is reset after closing", await p.evaluate(() => document.querySelector("#zoomImg").style.transform === ""));
    await back(); ok("then Back closes the product", (await open()) === "-", await open());
    await back(); ok("Back with nothing open leaves the shop", /policies\.html/.test(p.url()), p.url());
    await p.goto(URL0 + "#everyone-gets-a-toe-tag"); await p.waitForTimeout(600); ok("shared link opens product", (await open()) === "pd");
    await back(); ok("Back closes a shared-link product", (await open()) === "-", await open());
    await p.evaluate(() => { location.hash = "my-worries-have-unionized"; }); await p.waitForTimeout(400);
    ok("changing the #product link opens it", (await open()) === "pd", await open());
    await c.close();
  }
  if (errs.length) { fails++; console.log("  page errors:", errs); }
  console.log(fails ? `BACK TEST FAILED (${fails})` : "BACK TEST PASSED");
  await b.close(); process.exit(fails ? 1 : 0);
})();
