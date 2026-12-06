// Reviews: brand headline when there are none; with reviews, quotes cycle at the top, "Read all" shows EVERY review and the
// true average (FTC 16 CFR 465: no hiding bad ones), pause works, reduced motion never auto-changes, the form validates.
// Test reviews are injected in the browser only; site/config.js is not touched.  Run: node tools/reviews_test.js (exit 1 on failure)
const { chromium, devices } = require("playwright");
const path = require("path");
const URL0 = "file://" + path.join(__dirname, "..", "site", "index.html");
const DEMO = [
  { name: "Jess", rating: 5, text: "Heaviest hoodie I own and somehow the softest.", product: "lift-heavy-things-natural", date: "2026-11-12", verified: true },
  { name: "Marco", rating: 4, text: "Runs a little long in the body. Print is crisp.", product: "lift-heavy-things-natural", date: "2026-11-03", verified: true },
  { name: "Dee", rating: 2, text: "Color was lighter than the photos.", date: "2026-10-28", verified: true },
  { name: "Rae", rating: 5, text: "Finally a dark joke that doesn't feel cheap.", date: "2026-10-20", verified: true, gifted: true },
  { name: "Bad", rating: 9, text: "invalid rating must be ignored" },
];
const inject = reviews => {
  try { localStorage.setItem("drop-prompt", JSON.stringify({ until: 9e15 })); localStorage.setItem("mascot-hush", "9e15"); } catch (e) {}
  if (reviews) { let v; Object.defineProperty(window, "SITE_CONFIG", { configurable: true, get: () => v, set: x => { v = x; v.REVIEWS = reviews; } }); }
};
(async () => {
  const b = await chromium.launch(); let fails = 0; const errs = [];
  const ok = (name, cond, extra = "") => { if (!cond) { fails++; console.log(`  FAIL ${name} ${extra}`); } else console.log(`  ok   ${name}`); };
  // 1. no reviews: brand name is the headline, no review strip
  { const c = await b.newContext({ ...devices["iPhone 13"] }); await c.addInitScript(inject, null); const p = await c.newPage(); p.on("pageerror", e => errs.push(e.message));
    await p.goto(URL0); await p.waitForTimeout(600);
    ok("no reviews: brand headline visible", await p.isVisible("#heroBrand"));
    ok("no reviews: review strip hidden", !(await p.isVisible("#revHero")));
    ok("no reviews: product has no rating line", await p.evaluate(() => { document.querySelector("#grid .card").click(); return document.querySelector("#pdRating").hidden; }));
    await c.close(); }
  // 2. with reviews
  for (const [dev, still] of [["Desktop Chrome", false], ["Pixel 7", false], ["iPhone SE", true]]) {
    const c = await b.newContext({ ...devices[dev], reducedMotion: still ? "reduce" : "no-preference" }); await c.addInitScript(inject, DEMO);
    const p = await c.newPage(); p.on("pageerror", e => errs.push(e.message)); await p.goto(URL0); await p.waitForTimeout(700);
    const tag = `${dev}${still ? " (reduced motion)" : ""}:`;
    ok(`${tag} review strip shows`, await p.isVisible("#revHero"));
    ok(`${tag} brand headline hidden visually but still in the page`, await p.evaluate(() => { const r = document.querySelector("#heroBrand").getBoundingClientRect(); return r.width <= 2 && !!document.querySelector("#heroBrand").textContent.trim(); }));
    ok(`${tag} no sideways scroll`, await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    const t0 = await p.textContent("#revText");
    ok(`${tag} first quote is a 4-5 star review`, /Heaviest|long in the body|dark joke/.test(t0), t0);
    ok(`${tag} summary counts every valid review (4) and true average 4.0`, /4\.0 out of 5 · 4 reviews/.test(await p.textContent("#revAll")), await p.textContent("#revAll"));
    if (still) {
      await p.waitForTimeout(7600); ok(`${tag} does not change on its own`, (await p.textContent("#revText")) === t0);
      await p.click("#revPause"); await p.waitForTimeout(200); ok(`${tag} Next button steps`, (await p.textContent("#revText")) !== t0);
    } else {
      await p.click("#revPause"); await p.mouse.move(0, 0); await p.waitForTimeout(7600);
      ok(`${tag} paused: quote stays`, (await p.textContent("#revText")) === t0);
      await p.click("#revPause"); await p.mouse.move(0, 0); await p.waitForTimeout(7600);
      ok(`${tag} playing: quote changes`, (await p.textContent("#revText")) !== t0);
    }
    await p.click("#revAll"); await p.waitForTimeout(300);
    ok(`${tag} Read all opens the panel`, await p.evaluate(() => document.querySelector("#revs").open));
    ok(`${tag} panel lists all 4 reviews, including the 2-star`, await p.evaluate(() => document.querySelectorAll("#revsList .rev-card").length === 4 && /lighter than the photos/.test(document.querySelector("#revsList").textContent)));
    ok(`${tag} gifted review is labeled`, /Got this item free/.test(await p.textContent("#revsList")));
    await p.selectOption("#revsSort", "low"); ok(`${tag} lowest first puts the 2-star on top`, /lighter/.test(await p.textContent("#revsList .rev-card")));
    // form validation
    await p.click("#revWriteBtn"); await p.waitForTimeout(2700);
    await p.click("#revSend"); ok(`${tag} form asks for a rating`, /rating/i.test(await p.textContent("#revMsg")));
    await p.check("#revForm input[name=rating][value='3']"); await p.fill("#revBody", "ok"); await p.click("#revSend");
    ok(`${tag} form asks for more words`, /few words/i.test(await p.textContent("#revMsg")));
    await p.keyboard.press("Escape"); await p.waitForTimeout(300);
    ok(`${tag} Esc closes the panel`, !(await p.evaluate(() => document.querySelector("#revs").open)));
    // product pop-up rating line -> filtered panel
    await p.evaluate(() => { location.hash = "lift-heavy-things-natural"; }); await p.waitForTimeout(500);
    ok(`${tag} product shows its rating`, /4\.5 · 2 reviews/.test(await p.textContent("#pdRating")), await p.textContent("#pdRating"));
    await p.evaluate(() => document.querySelector("#pdRating").click()); await p.waitForTimeout(400);
    ok(`${tag} rating opens reviews for that design only`, await p.evaluate(() => document.querySelector("#revs").open && document.querySelectorAll("#revsList .rev-card").length === 2 && !document.querySelector("#revsFilter").hidden));
    await c.close();
  }
  await b.close();
  if (errs.length) { fails++; console.log("page errors:", errs); }
  console.log(fails ? `REVIEWS TEST FAILED (${fails})` : "REVIEWS TEST PASSED"); process.exit(fails ? 1 : 0);
})();
