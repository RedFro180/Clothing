// Safety check for the website. Run before publishing:  node tools/check_site.js
// Catches the mistakes that break a live shop: a typo in config.js, a sold-out design number that
// doesn't exist, a missing image, a negative price, an http link, a missing security header.
// Exit code 0 = safe to publish, 1 = fix the errors listed.
const fs = require("fs"), path = require("path"), vm = require("vm");
const SITE = path.join(__dirname, "..", "site");
const errors = [], warnings = [];
const err = m => errors.push(m), warn = m => warnings.push(m);

function load(file, global) {
  const box = { window: {} };
  try { vm.runInNewContext(fs.readFileSync(path.join(SITE, file), "utf8"), box, { filename: file }); }
  catch (e) { err(`${file} has a typo and would break the whole site: ${e.message}`); return null; }
  return box.window[global];
}
const C = load("config.js", "SITE_CONFIG"), CAT = load("products.js", "CATALOG");

if (C) {
  const str = k => typeof C[k] === "string", num = k => typeof C[k] === "number" && isFinite(C[k]);
  for (const k of ["BRAND", "TAGLINE", "FEATURED_LABEL", "CONTACT_EMAIL", "CURRENCY"]) if (!str(k)) err(`config.js: ${k} must be text in quotes.`);
  if (str("BRAND") && C.BRAND === "Brand Name") warn("config.js: BRAND is still the placeholder \"Brand Name\".");
  if (str("CONTACT_EMAIL") && !/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(C.CONTACT_EMAIL)) err("config.js: CONTACT_EMAIL is not a valid email.");
  if (str("CONTACT_EMAIL") && /example\.com$/.test(C.CONTACT_EMAIL)) warn("config.js: CONTACT_EMAIL is still the example address.");
  const blank = k => !(typeof C[k] === "string" && C[k].trim());
  if (blank("BUSINESS_NAME") || blank("BUSINESS_ADDRESS")) warn("config.js: BUSINESS_NAME / BUSINESS_ADDRESS are empty (policies page, footer, CAN-SPAM).");
  if (blank("SHIP_WINDOW")) warn("config.js: SHIP_WINDOW is empty: with no stated ship time the FTC Mail Order Rule expects shipping within 30 days.");
  const fit = C.FIT || {};
  if (!["hoodie", "tee", "sweatpants", "hoodie-basics", "tee-basics"].every(t => typeof fit[t] === "string" && fit[t].trim())) warn("config.js: FIT is empty for some items. All sales are final, so tell buyers how each item fits (tools/admin.html → Fit).");
  if (C.SET_DISCOUNT !== undefined && !(Number(C.SET_DISCOUNT) >= 0 && Number(C.SET_DISCOUNT) < 140)) err("config.js: SET_DISCOUNT must be a number of dollars from 0 to less than the sweatpants price.");
  const ab = C.ABOUT || {};
  if (ab.photo && !(/^[\w\-./]+\.(jpe?g|png|webp|svg)$/i.test(ab.photo) && !ab.photo.startsWith("/") && !ab.photo.includes(".."))) err("config.js: ABOUT.photo must be a file inside the site folder, e.g. photos/about.jpg.");
  if (ab.text && ab.text.length > 1500) warn("config.js: ABOUT.text is long; keep it under ~150 words.");
  if (blank("ORIGIN")) warn("config.js: ORIGIN is empty: online listings should say Made in USA or Imported (FTC Textile Rule).");
  // two lines (Natural / Basics)
  const TN = C.TIER_NAMES;
  if (TN !== undefined && !(TN && typeof TN === "object" && typeof TN.natural === "string" && TN.natural.trim() && typeof TN.basics === "string" && TN.basics.trim()))
    err('config.js: TIER_NAMES must look like { natural: "Natural", basics: "Basics" } (both filled in).');
  else if (TN && TN.natural.trim().toLowerCase() === TN.basics.trim().toLowerCase()) err("config.js: the two TIER_NAMES must be different.");
  if (TN && /natural|eco|sustainab|plastic/i.test(TN.basics || "")) err("config.js: TIER_NAMES.basics must not say natural, eco, sustainable or plastic (that line has polyester, nylon and plastisol).");
  if (!str("ORIGIN_BASICS") || !C.ORIGIN_BASICS.trim() || /\[|\]/.test(C.ORIGIN_BASICS)) warn("config.js: ORIGIN_BASICS is still a placeholder: copy the country from the blank's label, e.g. \"Made in Honduras, printed in USA\" (FTC Textile Rule). Until then no origin shows on Basics products.");
  if (C.PROP65_SHOW === true && !(typeof C.PROP65_WARNING === "string" && C.PROP65_WARNING.trim())) warn("config.js: PROP65_SHOW is on but PROP65_WARNING is empty, so nothing shows.");
  if (typeof C.PROP65_WARNING === "string" && C.PROP65_WARNING.trim() && !/P65Warnings\.ca\.gov/i.test(C.PROP65_WARNING)) warn("config.js: PROP65_WARNING should use the official wording, ending with www.P65Warnings.ca.gov.");
  // whole-shop claims: with a Basics line, "no plastic" / "natural fiber" must name the Natural line (FTC Green Guides)
  for (const k of ["TAGLINE", "KICKER"]) {
    const v = str(k) ? C[k] : "";
    if (/plastic|natural fib|eco|sustainab/i.test(v) && !/\{natural\}|\bnatural\b.*\(|\(no plastic\)/i.test(v.replace(/natural fib/i, "")))
      err(`config.js: ${k} makes a no-plastic / natural claim for the whole shop, but the Basics line has polyester, nylon and plastisol. Tie the claim to the Natural line.`);
  }
  if (C.FEATURED_LABEL && /best ?sell/i.test(C.FEATURED_LABEL)) warn("config.js: FEATURED_LABEL says best seller. Only use that once real sales back it up.");
  if (C.FREE_SHIP_OVER !== undefined && !(typeof C.FREE_SHIP_OVER === "number" && C.FREE_SHIP_OVER >= 0)) err("config.js: FREE_SHIP_OVER must be a number of 0 or more (no quotes).");
  for (const k of ["SHIPPING_FLAT", "FREE_SHIP_QTY", "MAX_QTY_PER_ITEM", "MAX_ITEMS_PER_ORDER", "LARGE_ORDER_ITEMS", "HERO_SPEED"])
    if (!num(k) || C[k] < 0) err(`config.js: ${k} must be a number of 0 or more (no quotes).`);
  if (num("MAX_QTY_PER_ITEM") && C.MAX_QTY_PER_ITEM < 1) err("config.js: MAX_QTY_PER_ITEM must be at least 1.");
  if (num("MAX_ITEMS_PER_ORDER") && num("LARGE_ORDER_ITEMS") && C.LARGE_ORDER_ITEMS > C.MAX_ITEMS_PER_ORDER) warn("config.js: LARGE_ORDER_ITEMS is above MAX_ITEMS_PER_ORDER, so the large-order flag never shows.");
  for (const k of ["FORM_ENDPOINT", "INSTAGRAM", "TIKTOK", "POSTHOG_HOST"]) if (C[k] && !/^https:\/\/\S+$/.test(C[k])) err(`config.js: ${k} must start with https://`);
  // shop features (2026-11-30): on/off switches, honest news strip, real drop date only
  for (const k of ["VOICE", "ADD_FEEDBACK", "TICKER_ON", "SEARCH_SUGGEST", "DIG_BUTTON", "MOTION_REVEAL", "SHARE_SAVED", "FIT_FINDER"])
    if (C[k] !== undefined && typeof C[k] !== "boolean") err(`config.js: ${k} must be true or false (no quotes).`);
  // stand-out extras (2026-11-30): on/off switches, story photos inside the site, night line on the right side of the design line
  for (const k of ["EASTER_EGGS", "MASCOT", "COFFIN_ICON", "NIGHT_SHIFT", "EPITAPH_MAKER", "TOE_TAG", "FIELD_STORY", "FIT_SILHOUETTE", "ROOM", "FLOAT"])
    if (C[k] !== undefined && typeof C[k] !== "boolean") err(`config.js: ${k} must be true or false (no quotes).`);
  if (C.GLOW_STRENGTH !== undefined && !(typeof C.GLOW_STRENGTH === "number" && C.GLOW_STRENGTH >= 0 && C.GLOW_STRENGTH <= 1)) err("config.js: GLOW_STRENGTH must be a number from 0 to 1.");
  if (C.BACKGROUND !== undefined && !["crypt", "black", "room"].includes(C.BACKGROUND)) err('config.js: BACKGROUND must be "crypt", "black" or "room".');
  if (C.NEON_COLOR !== undefined && !/^#[0-9a-f]{6}$/i.test(C.NEON_COLOR)) err("config.js: NEON_COLOR must look like #b3121b.");
  if (C.GLOW_COLOR !== undefined && !/^#[0-9a-f]{6}$/i.test(C.GLOW_COLOR)) err("config.js: GLOW_COLOR must look like #c4322a.");
  if (C.NIGHT_SHIFT_LINE !== undefined && typeof C.NIGHT_SHIFT_LINE !== "string") err("config.js: NIGHT_SHIFT_LINE must be text in quotes.");
  else if (/\b(die|dying|dead|kill|suicid|end it)/i.test(C.NIGHT_SHIFT_LINE || "")) err("config.js: NIGHT_SHIFT_LINE mentions dying or killing. Keep it about being awake (design line: no wish to die).");
  if (C.STORY_PHOTOS !== undefined) {
    if (!Array.isArray(C.STORY_PHOTOS) || C.STORY_PHOTOS.some(f => typeof f !== "string")) err('config.js: STORY_PHOTOS must be a list like ["photos/story-1.jpg", "", "", ""].');
    else C.STORY_PHOTOS.forEach((f, i) => {
      if (!f) return;
      if (!(/^[\w\-./]+\.(jpe?g|png|webp)$/i.test(f) && !f.startsWith("/") && !f.includes(".."))) err(`config.js: STORY_PHOTOS ${i + 1} must be a picture inside the site folder, e.g. photos/story-${i + 1}.jpg.`);
      else if (!fs.existsSync(path.join(SITE, f))) err(`config.js: STORY_PHOTOS ${i + 1}: site/${f} doesn't exist.`);
    });
  }
  if (C.TICKER !== undefined) {
    if (!Array.isArray(C.TICKER) || C.TICKER.some(t => typeof t !== "string")) err("config.js: TICKER must be a list of lines in quotes.");
    else for (const t of C.TICKER) {
      if (t.length > 140) warn(`config.js: TICKER line is long (${t.length} characters); keep news lines short.`);
      if (/only \d+ left|selling fast|almost gone|\d+ (people|others) (are )?(viewing|looking|watching)|ends (soon|tonight)|hurry|last chance/i.test(t))
        err(`config.js: TICKER line "${t}" reads as fake urgency or fake social proof (FTC dark patterns). Only state real facts.`);
      const bad = (t.match(/\{(\w+)\}/g) || []).filter(x => !["{ship_window}", "{free_ship_over}", "{shipping}"].includes(x));
      if (bad.length) err(`config.js: TICKER uses unknown ${bad.join(", ")} (use {ship_window}, {free_ship_over} or {shipping}).`);
    }
  }
  if (C.NEXT_DROP) {
    const d = Date.parse(C.NEXT_DROP);
    if (!(d > 0)) err('config.js: NEXT_DROP is not a date. Use e.g. "2027-01-15T18:00:00-05:00" or "" to hide it.');
    else if (d < Date.now()) warn("config.js: NEXT_DROP is in the past, so the countdown is hidden. Set the next real date or \"\".");
  }
  if (!C.FORM_ENDPOINT) warn("config.js: FORM_ENDPOINT is empty, so orders open the shopper's email app (many won't finish).");
  if (C.POSTHOG_KEY && !/^phc_[A-Za-z0-9]+$/.test(C.POSTHOG_KEY)) err("config.js: POSTHOG_KEY should look like phc_ followed by letters/numbers.");
  if (C.SMS_ENABLED && !C.FORM_ENDPOINT) warn("config.js: SMS_ENABLED is on but there's no FORM_ENDPOINT to receive the phone numbers.");
  if (!Array.isArray(C.SIZE_CHART)) err("config.js: SIZE_CHART must be a list.");
  else if (!C.SIZE_CHART.some(r => r.chest || r.length || r.sleeve)) warn("config.js: SIZE_CHART has no measurements yet (all sales are final, so add them).");
  if (C.SIZE_CHARTS !== undefined) {
    if (typeof C.SIZE_CHARTS !== "object" || Array.isArray(C.SIZE_CHARTS)) err("config.js: SIZE_CHARTS must look like { tee: [...], underwear: [...], socks: [...] }.");
    else for (const [t, rows] of Object.entries(C.SIZE_CHARTS)) {
      if (!Array.isArray(rows)) err(`config.js SIZE_CHARTS.${t} must be a list.`);
      else if (!rows.some(r => Object.entries(r).some(([k, v]) => k !== "size" && v))) warn(`config.js: SIZE_CHARTS.${t} has no measurements yet.`);
    }
  }
  const headers = fs.existsSync(path.join(SITE, "_headers")) ? fs.readFileSync(path.join(SITE, "_headers"), "utf8") : "";
  if (!headers.includes("Content-Security-Policy")) err("site/_headers is missing the security policy.");
  if (C.FORM_ENDPOINT && headers) {
    const host = new URL(C.FORM_ENDPOINT).origin;
    if (!headers.includes(host)) err(`site/_headers: add ${host} to connect-src and form-action, or orders will be blocked.`);
  }
  if (C.POSTHOG_HOST && headers && !headers.includes(new URL(C.POSTHOG_HOST).origin)) err(`site/_headers: add ${new URL(C.POSTHOG_HOST).origin} to connect-src.`);
}

if (CAT) {
  const ids = new Set(CAT.products.map(p => p.id));
  for (const p of CAT.products) {
    if (!(p.price > 0)) err(`products.js: #${p.id} has a bad price.`);
    for (const im of [p.img, ...(p.imgs || []).map(i => i.src)])
      if (!fs.existsSync(path.join(SITE, im))) err(`Missing picture for #${p.id}: site/${im}`);
  }
  for (const t of (CAT.types || []).filter(t => t.live)) {
    const pr = [...new Set(CAT.products.filter(p => p.type === t.id).map(p => p.price))];
    if (!pr.length) warn(`${t.label} is marked live but has no products.`);
  }
  // one price per item kind (e.g. Crew socks $24, Ankle socks $16 is fine); a kind with several prices shows prices on every card
  const kinds = {}; (CAT.products || []).forEach(p => { const k = (p.tier === "basics" ? "Basics " : "") + p.typeLabel; (kinds[k] = kinds[k] || new Set()).add(p.price); });
  for (const [k, pr] of Object.entries(kinds)) if (pr.size > 1) warn(`${k} have different prices (${[...pr].join(", ")}), so prices show under each item instead of once.`);
  // Basics products: no natural / eco / plastic-free claims, and every product shows exact fiber content first
  for (const p of CAT.products) {
    if (!p.tier) err(`products.js: #${p.id} has no tier (natural or basics).`);
    if (!(p.details || [])[0] || !/^Fabric:/.test(p.details[0])) err(`products.js: #${p.id} Details must start with the "Fabric:" line (fiber %).`);
    if (p.tier === "basics") {
      const t = [p.name, p.sub, p.colorNote, p.tags, ...(p.details || []), ...(p.notes || []), ...(p.imgs || []).map(i => i.alt)].join(" ");
      const bad = t.match(/\bnatural\b|\beco\b|sustainab|plastic[- ]free|organic/i);
      if (bad) err(`products.js: Basics #${p.id} says "${bad[0]}". Basics may not claim natural, eco, sustainable, organic or plastic-free.`);
    }
  }
  // reviews (2026-12-06): real ones only (FTC 16 CFR 465); every review counts toward the average shown
  for (const k of ["REVIEWS_ON", "REVIEW_FORM"]) if (C[k] !== undefined && typeof C[k] !== "boolean") err(`config.js: ${k} must be true or false (no quotes).`);
  if (C.REVIEWS !== undefined && !Array.isArray(C.REVIEWS)) err("config.js: REVIEWS must be a list [ ... ].");
  else if (Array.isArray(C.REVIEWS)) {
    const slugs = new Set((CAT.products || []).map(p => p.slug));
    C.REVIEWS.forEach((r, i) => {
      const at = `config.js: REVIEWS #${i + 1}${r && r.name ? ` (${r.name})` : ""}`;
      if (!r || typeof r !== "object") { err(`${at} must look like { name: "Sam", rating: 5, text: "...", date: "2027-01-20", verified: true }.`); return; }
      if (!Number.isInteger(r.rating) || r.rating < 1 || r.rating > 5) err(`${at}: rating must be a whole number 1 to 5 (no quotes).`);
      if (typeof r.text !== "string" || !r.text.trim()) err(`${at}: text is empty.`);
      else if (r.text.length > 1000) warn(`${at}: text is over 1000 characters; the site cuts it.`);
      if (!r.name || typeof r.name !== "string") warn(`${at}: no name; it shows as "Customer".`);
      if (r.product && !slugs.has(r.product)) err(`${at}: product "${r.product}" isn't in the shop (use the part after # in a product link).`);
      if (r.date && !(Date.parse(r.date) > 0)) err(`${at}: date isn't a date (e.g. 2027-01-20).`);
      else if (r.date && Date.parse(r.date) > Date.now() + 864e5) err(`${at}: date is in the future.`);
      if (!r.date) warn(`${at}: no date; add the date it was written.`);
      if (/@|https?:|\b\d{3}[\s.-]?\d{3}[\s.-]?\d{4}\b/.test(r.text || "")) warn(`${at}: text has an email, link or phone number; remove personal details before posting.`);
    });
    const n = C.REVIEWS.length, fives = C.REVIEWS.filter(r => r && r.rating === 5).length;
    if (n >= 10 && fives === n) warn("config.js: every review is 5 stars. That's fine only if it's true: post every review you get, including bad ones (FTC rule on review suppression).");
  }
  if ((CAT.products || []).some(p => !p.imgs || p.imgs.length < 2)) err("products.js: some products have fewer than 2 pictures.");
  if (!CAT.products.some(p => p.featured)) warn("No featured items: the spinning ring will be empty.");
  if (C && C.SOLD_OUT) {
    if (typeof C.SOLD_OUT !== "object" || Array.isArray(C.SOLD_OUT)) err("config.js: SOLD_OUT must look like { 11: [\"S\", \"XL\"] }.");
    else for (const [k, v] of Object.entries(C.SOLD_OUT)) {
      if (!ids.has(Number(k))) err(`config.js SOLD_OUT: design ${k} doesn't exist.`);
      const p = CAT.products.find(x => x.id === Number(k));
      if (!Array.isArray(v)) err(`config.js SOLD_OUT ${k}: sizes must be a list like ["S", "M"].`);
      else if (p) for (const s of v) if (!p.sizes.includes(s)) err(`config.js SOLD_OUT ${k}: "${s}" is not a size (use ${p.sizes.join(", ")}).`);
      if (p && Array.isArray(v) && v.length === p.sizes.length) warn(`Design ${k} is sold out in every size.`);
    }
  }
}
for (const f of ["index.html", "app.js", "style.css", "analytics.js", "fog.js", "icon.svg", "share.png"])
  if (!fs.existsSync(path.join(SITE, f))) err(`Missing file: site/${f}`);
const html = fs.existsSync(path.join(SITE, "index.html")) ? fs.readFileSync(path.join(SITE, "index.html"), "utf8") : "";
if (/\son[a-z]+="/i.test(html)) err("index.html has an inline on...= handler; the security policy will block it. Move it into app.js.");
if (/<script>(?!\s*<\/script>)/.test(html)) err("index.html has an inline <script>; the security policy will block it.");


// ---------- epitaph maker block list (app.js): must keep refusing suicide/self-harm, a wish to die, violence and slurs ----------
{
  const app = fs.existsSync(path.join(SITE, "app.js")) ? fs.readFileSync(path.join(SITE, "app.js"), "utf8") : "";
  const m = app.match(/const BLOCK = (\[[\s\S]*?\]);/), sl = app.match(/const SLURS = "([a-z ]+)"/);
  let list = [];
  try { list = m ? vm.runInNewContext(m[1]) : []; } catch (e) { err("app.js: the epitaph BLOCK list has a typo: " + e.message); }
  const must = ["suicide", "self harm", "kill myself", "kms", "kys", "noose", "overdose", "want to die", "wish i was dead", "better off dead", "end my life", "unalive", "kill you", "murder"];
  const miss = must.filter(w => !list.includes(w));
  if (!m) err("app.js: the epitaph maker's BLOCK list is missing (it must refuse suicide/self-harm words, a wish to die and slurs).");
  else if (miss.length) err(`app.js: the epitaph BLOCK list lost: ${miss.join(", ")}.`);
  if (!sl || sl[1].split(" ").length < 10) err("app.js: the epitaph SLURS list (ROT13) is missing or too short.");
  if (!/988/.test(app.slice(app.indexOf("const REFUSE")))) err("app.js: the epitaph refusal must point to 988.");
  if (/localStorage[^;]*epi|store\.set\([^)]*epi|track\([^)]*(epiText|epiName|o\.text|o\.name)/.test(app)) err("app.js: the epitaph maker must never store or send what people type.");
}

// ---------- search / AI shopping data (tools/seo.py; docs/intel/ai-shopping.md §2) ----------
// JSON-LD in index.html must parse, use schema.org names, and say exactly what the shop shows: same products, prices,
// fiber and policies. No ratings/reviews until real ones exist. Basics may never be called natural / plastic-free.
if (C) {
  const su = typeof C.SITE_URL === "string" ? C.SITE_URL.trim() : undefined;
  if (su === undefined) warn("config.js: SITE_URL is missing (add SITE_URL: \"\" and fill it with the shop's address once it has one).");
  else if (!su) warn("config.js: SITE_URL is empty: no canonical links, sitemap or product feed until the shop's real address is set (e.g. https://yourbrand.com).");
  else if (!/^https:\/\/[^/\s]+\.[^/\s]+\/?$/.test(su)) err("config.js: SITE_URL must be just the address, like https://yourbrand.com");
}
const MARKS = ["org", "products", "noscript"];
for (const k of MARKS) if (!html.includes(`<!-- seo:${k}:start`) || !html.includes(`<!-- seo:${k}:end -->`))
  err(`index.html: the generated "${k}" block markers are missing (search/AI data). Restore them and run: python3 tools/build_site.py --seo`);
const ld = [];
for (const m of html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) {
  try { ld.push(JSON.parse(m[1])); } catch (e) { err(`index.html: a JSON-LD block doesn't parse: ${e.message}`); }
}
if (!ld.length) err("index.html has no JSON-LD structured data. Run: python3 tools/build_site.py --seo");
const SCHEMA_TYPES = new Set(["Organization", "Brand", "MerchantReturnPolicy", "OfferShippingDetails", "PeopleAudience", "WebSite", "ItemList",
  "ListItem", "ProductGroup", "Product", "Offer", "MonetaryAmount", "DefinedRegion", "ShippingDeliveryTime", "QuantitativeValue"]);
const nodes = [];
const walk = v => { if (Array.isArray(v)) v.forEach(walk); else if (v && typeof v === "object") { nodes.push(v); Object.values(v).forEach(walk); } };
for (const b of ld) {
  if (b["@context"] !== "https://schema.org") err('index.html: JSON-LD must use "@context": "https://schema.org".');
  walk(b);
}
for (const n of nodes) {
  if (n["@type"] && !SCHEMA_TYPES.has(n["@type"])) err(`index.html JSON-LD: unexpected type "${n["@type"]}" (check the schema.org name).`);
  if ("aggregateRating" in n || "review" in n) err("index.html JSON-LD has ratings/reviews. Only add them from real, collected reviews (FTC 16 CFR 465).");
}
const byType = t => nodes.filter(n => n["@type"] === t);
if (ld.length && C && CAT) {
  const org = byType("Organization")[0], brand = byType("Brand")[0], ret = byType("MerchantReturnPolicy")[0], ship = byType("OfferShippingDetails")[0];
  if (!org || !byType("WebSite").length) err("index.html JSON-LD: Organization or WebSite is missing. Run: python3 tools/build_site.py --seo");
  if (brand && brand.name !== C.BRAND) err(`index.html JSON-LD brand is "${brand.name}" but config.js BRAND is "${C.BRAND}". Run: python3 tools/build_site.py --seo`);
  if (!ret || ret.returnPolicyCategory !== "https://schema.org/MerchantReturnNotPermitted") err("index.html JSON-LD: the return policy must be MerchantReturnNotPermitted (all sales final).");
  if (!ship || Number(ship.shippingRate && ship.shippingRate.value) !== Number(C.SHIPPING_FLAT || 0)) err("index.html JSON-LD: shipping rate doesn't match SHIPPING_FLAT. Run: python3 tools/build_site.py --seo");
  const groups = byType("ProductGroup"), gid = Object.fromEntries(groups.map(g => [g.productGroupID, g]));
  if (groups.length !== CAT.products.length) err(`index.html JSON-LD lists ${groups.length} products but products.js has ${CAT.products.length}. Run: python3 tools/build_site.py --seo`);
  const BAD_BASICS = /\bnatural\b|\beco\b|sustainab|plastic[- ]free|no plastic|organic/i;
  let stale = 0;
  for (const p of CAT.products) {
    const g = gid["P" + p.id];
    if (!g) { stale++; continue; }
    const o = g.offers || {};
    if (Number(o.price) !== p.price || o.priceCurrency !== (C.CURRENCY || "USD")) err(`index.html JSON-LD: #${p.id} price ${o.price} ${o.priceCurrency} doesn't match products.js ($${p.price}). Run: python3 tools/build_site.py --seo`);
    if (!/^https:\/\/schema\.org\/(PreOrder|SoldOut)$/.test(o.availability || "")) err(`index.html JSON-LD: #${p.id} availability must be PreOrder (or SoldOut), not ${o.availability}.`);
    if (g.material !== (p.fabric || "").replace(/^Fabric:\s*/, "")) { stale++; }
    if (p.tier === "basics") {
      const t = [g.name, g.material, g.description, g.category].join(" ");
      if (BAD_BASICS.test(t)) err(`index.html JSON-LD: Basics #${p.id} is described as "${t.match(BAD_BASICS)[0]}". Basics have polyester, nylon or plastisol.`);
      if (!/polyester|nylon|cotton|acrylic|wool/i.test(g.material || "")) err(`index.html JSON-LD: Basics #${p.id} must state its real fiber (got "${g.material}").`);
    }
  }
  if (stale) err(`index.html JSON-LD is out of date for ${stale} product(s) (fiber or missing). Run: python3 tools/build_site.py --seo`);
  const ns = html.slice(html.indexOf("<!-- seo:noscript:start"), html.indexOf("<!-- seo:noscript:end"));
  const nsLinks = (ns.match(/<li><a href="p\/[^"]+\/">/g) || []).length;
  if (nsLinks !== CAT.products.length) err(`index.html <noscript> list has ${nsLinks} products, products.js has ${CAT.products.length}. Run: python3 tools/build_site.py --seo`);
  if (/aggregateRating|ratingValue/.test(html)) err("index.html mentions ratings. Only use real, collected reviews.");
  // policies.html is pre-filled with the same values policies.js writes (for crawlers without JavaScript)
  const pol = fs.existsSync(path.join(SITE, "policies.html")) ? fs.readFileSync(path.join(SITE, "policies.html"), "utf8") : "";
  for (const m of pol.matchAll(/data-c="([A-Z_]+)" data-fallback="([^"]*)">([^<]*)</g)) {
    const want = (typeof C[m[1]] === "string" && C[m[1]].trim()) || m[2];
    const unesc = s => s.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
    if (unesc(m[3]) !== unesc(want)) { warn(`policies.html: ${m[1]} text is out of date (crawlers without JavaScript see old text). Run: python3 tools/build_site.py --seo`); break; }
  }
}

for (const w of warnings) console.log("  warning: " + w);
for (const e of errors) console.log("  ERROR:   " + e);
console.log(errors.length ? `\nNOT SAFE to publish: ${errors.length} error(s).` : `\nSafe to publish. (${warnings.length} warning(s) to look at.)`);
process.exit(errors.length ? 1 : 0);
