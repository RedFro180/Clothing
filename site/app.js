(() => {
  "use strict";
  const C = window.SITE_CONFIG, CAT = window.CATALOG, P = CAT.products;
  // ---------- two lines (tiers): names come from config.js so the owner can rename them ----------
  const TN0 = (C.TIER_NAMES || {});
  const TIER = { natural: (typeof TN0.natural === "string" && TN0.natural.trim()) || "Natural", basics: (typeof TN0.basics === "string" && TN0.basics.trim()) || "Common" };
  const TIERS = ["natural", "basics"].filter(t => P.some(p => (p.tier || "natural") === t));
  P.forEach(p => { p.tier = p.tier || "natural"; p.baseLabel = p.baseLabel || p.typeLabel; });
  const bothTiers = type => TIERS.every(t => P.some(p => p.type === type && p.tier === t));
  // a Basics item whose type also exists in the Natural line gets the line name in its label ("Basics hoodie"), so the two never look alike
  P.forEach(p => { if (p.tier === "basics" && bothTiers(p.type)) p.typeLabel = `${TIER.basics} ${p.baseLabel.toLowerCase()}`; });
  const tierName = p => TIER[p.tier] || TIER.natural;
  // label with the line name where both lines have the item (for the design picker): "Natural hoodie" / "Basics hoodie"
  const lineLabel = q => q.tier === "natural" && bothTiers(q.type) ? `${TIER.natural} ${q.baseLabel.toLowerCase()}` : q.typeLabel;
  const $ = (s, r = document) => r.querySelector(s);
  const el = (tag, attrs = {}, ...kids) => {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (k === "class") n.className = v; else if (k === "text") n.textContent = v;
      else if (k.startsWith("on")) n.addEventListener(k.slice(2), v); else if (v !== false && v != null) n.setAttribute(k, v);
    }
    kids.flat().forEach(c => c != null && n.append(c));
    return n;
  };
  const money = n => new Intl.NumberFormat("en-US", { style: "currency", currency: C.CURRENCY, maximumFractionDigits: 0 }).format(n);
  const track = (n, p) => { try { window.track && window.track(n, p); } catch (e) {} };
  const trackPurchase = (...x) => { try { window.trackPurchase && window.trackPurchase(...x); } catch (e) {} };
  // One price per item type? Then prices come off the cards and the shop says each type's price once, clearly.
  const typeOf = id => CAT.types.find(t => t.id === id) || { id, label: "Items", one: "item", many: "items" };
  const LIVE = CAT.types.filter(t => P.some(p => p.type === t.id));
  const ONE_BY = {};
  LIVE.forEach(t => { const pr = [...new Set(P.filter(p => p.type === t.id).map(p => p.price))]; if (pr.length === 1) ONE_BY[t.id] = pr[0]; });
  // one price per item kind (Crew socks $24, Ankle socks $16...): cards still hide prices when each kind has a single price
  const KIND = {}; P.forEach(p => { (KIND[p.typeLabel] = KIND[p.typeLabel] || new Set()).add(p.price); });
  const EACH = LIVE.length > 0 && Object.values(KIND).every(s => s.size === 1);
  const onePrice = p => KIND[p.typeLabel].size === 1;
  const MIN_BY = {}, MAX_BY = {};
  LIVE.forEach(t => { const pr = P.filter(p => p.type === t.id).map(p => p.price); MIN_BY[t.id] = Math.min(...pr); MAX_BY[t.id] = Math.max(...pr); });
  const ONE = LIVE.length === 1 && EACH ? ONE_BY[LIVE[0].id] : null;       // only one type in the shop: say "Every hoodie $150"
  const shipLine = () => {
    const f = Number(C.SHIPPING_FLAT) || 0, q = Number(C.FREE_SHIP_QTY) || 0, o = Number(C.FREE_SHIP_OVER) || 0;
    if (!f) return "Free shipping";
    return o ? `${money(f)} shipping · free on orders ${money(o)}+` : q ? `${money(f)} shipping · free on ${q}+ items` : `${money(f)} shipping`;
  };
  const cfg = k => (typeof C[k] === "string" ? C[k].trim() : "");
  const SHIP_WINDOW = cfg("SHIP_WINDOW"), ORIGIN = cfg("ORIGIN");
  const filled = v => !!v && !/\[|\]/.test(v);          // placeholders like "[country on blank label]" are not shown to shoppers
  const ORIGIN_B = filled(cfg("ORIGIN_BASICS")) ? cfg("ORIGIN_BASICS") : "";
  const PROP65 = C.PROP65_SHOW === true && cfg("PROP65_WARNING") ? cfg("PROP65_WARNING") : "";
  const originOf = p => p.tier === "basics" ? ORIGIN_B : ORIGIN;
  const tierRange = t => { const pr = P.filter(p => p.tier === t).map(p => p.price); return pr.length ? [Math.min(...pr), Math.max(...pr)] : null; };
  // one line under the line switch, built from the products' own fabric data (plastic-free wording only for Natural)
  const lineNote = t => {
    const bh = P.find(p => p.tier === "basics" && p.type === "hoodie"), bf = bh && bh.fabric ? bh.fabric.replace(/^Fabric:\s*/, "").replace(/\s*\(.*\)$/, "").replace(", ", " / ").toLowerCase() : "";
    if (t === "natural") return `Hemp/cotton and other natural fibers, natural dye, no plastic anywhere · ${rangeText("natural")}.`;
    if (t === "basics") return `Standard fabrics (cotton, cotton/polyester, acrylic beanies), plastic-based prints · lower price, ${rangeText("basics")}.`;
    return `Two lines: ${TIER.natural || "Natural"} (natural fiber, no plastic) and ${TIER.basics || "Basics"} (lower price).`;
  };
  const rangeText = t => { const r = tierRange(t); return !r ? "" : r[0] === r[1] ? money(r[0]) : `${money(r[0])}–${money(r[1])}`; };
  const FIT = C.FIT || {}, WEIGHT = C.WEIGHT || {}, SET_OFF = Math.max(0, Number(C.SET_DISCOUNT) || 0);
  // fit + weight are per size-chart key: hoodie, tee, sweatpants... and hoodie-basics, tee-basics
  const fitText = p => { const t = p.chart || p.type; return [typeof FIT[t] === "string" && FIT[t].trim() ? "Fit: " + FIT[t].trim() : "", typeof WEIGHT[t] === "string" && WEIGHT[t].trim() ? "Fabric weight: " + WEIGHT[t].trim() : ""].filter(Boolean).join(" · "); };
  // saved items (on this device only)
  const savedIds = () => { try { const v = JSON.parse(localStorage.getItem("saved")); return Array.isArray(v) ? v.filter(id => byId[id]).slice(0, 50) : []; } catch { return []; } };
  const isSaved = id => savedIds().includes(id);
  const SVGNS = "http://www.w3.org/2000/svg";
  const heartIcon = () => { const s = document.createElementNS(SVGNS, "svg"); s.setAttribute("viewBox", "0 0 24 24"); s.setAttribute("width", "20"); s.setAttribute("height", "20"); s.setAttribute("aria-hidden", "true");
    const pth = document.createElementNS(SVGNS, "path"); pth.setAttribute("d", "M12 20s-7-4.4-9.2-8.6C1.2 8.2 3 4.8 6.3 4.5c2-.2 3.6 1 4.4 2.5h.6c.8-1.5 2.4-2.7 4.4-2.5 3.3.3 5.1 3.7 3.5 6.9C19 15.6 12 20 12 20z"); s.append(pth); return s; };
  const MAXQ = Math.max(1, Number(C.MAX_QTY_PER_ITEM) || 3), MAXN = Math.max(1, Number(C.MAX_ITEMS_PER_ORDER) || 8);
  const LARGE = Number(C.LARGE_ORDER_ITEMS) || 4;
  const clampQ = n => Math.max(1, Math.min(MAXQ, parseInt(n, 10) || 1));
  const safeUrl = u => /^https:\/\/[^\s"'<>]+$/i.test(String(u || "")) ? u : "";
  const byId = Object.fromEntries(P.map(p => [p.id, p]));

  const bySlug = Object.fromEntries(P.map(p => [p.slug, p]));
  // ---------- reviews data (real reviews only, from config; every one counts toward the average) ----------
  const REVS = (C.REVIEWS_ON !== false && Array.isArray(C.REVIEWS) ? C.REVIEWS : [])
    .filter(r => r && typeof r.text === "string" && r.text.trim() && Number.isInteger(r.rating) && r.rating >= 1 && r.rating <= 5)
    .map((r, i) => ({ i, name: String(r.name || "Customer").trim().slice(0, 40), rating: r.rating, text: r.text.trim().slice(0, 1000),
      product: typeof r.product === "string" && bySlug[r.product] ? r.product : "", date: Date.parse(r.date) > 0 ? r.date : "",
      verified: r.verified === true, gifted: r.gifted === true }));
  const revAvg = list => list.length ? list.reduce((a, r) => a + r.rating, 0) / list.length : 0;
  const starText = n => { n = Math.max(0, Math.min(5, Math.round(n - 0.01))); return "★★★★★".slice(0, n) + "☆☆☆☆☆".slice(0, 5 - n); };   // 4.5 shows 4 stars, never rounds up
  const revDesign = slug => (bySlug[slug] || {}).design;
  // reviews for a product: the exact item first, else every item of the same design
  const revsFor = p => { const a = REVS.filter(r => r.product === p.slug); return a.length ? a : REVS.filter(r => r.product && revDesign(r.product) === p.design); };
  // ---------- feature switches (config.js; missing = on) ----------
  const on = k => C[k] !== false;
  const VOICE = on("VOICE"), MOTION = on("MOTION_REVEAL"), SHARE_SAVED = on("SHARE_SAVED");
  const pickOne = a => a[Math.floor(Math.random() * a.length)];
  // a shared saved list (?saved=slug1,slug2): only real product links, max 50; shown apart from the visitor's own saves
  const SHARED_PARAM = SHARE_SAVED ? [...new Set((new URLSearchParams(location.search).get("saved") || "").split(",").map(x => x.trim()).filter(x => bySlug[x]))].slice(0, 50).join(",") : "";
  const SHARED = SHARED_PARAM ? SHARED_PARAM.split(",").map(x => bySlug[x].id) : [];

  // ---------- branding ----------
  document.title = TIERS.length > 1 ? `${C.BRAND} | Dark-humor clothing in two lines: ${TIER.natural} and ${TIER.basics}` : `${C.BRAND} | Dark-humor clothing`;
  document.querySelectorAll("[data-tier]").forEach(n => { if (TIER[n.dataset.tier]) n.textContent = TIER[n.dataset.tier]; });
  document.querySelectorAll("[data-tier-range]").forEach(n => { n.textContent = rangeText(n.dataset.tierRange) || "–"; });
  document.querySelectorAll("[data-origin]").forEach(n => { const v = n.dataset.origin === "basics" ? ORIGIN_B : ORIGIN; n.textContent = v || "Shown on the label (to be confirmed)"; });
  document.querySelectorAll("[data-brand]").forEach(n => n.textContent = C.BRAND);
  document.querySelectorAll("[data-contact]").forEach(a => { a.href = "mailto:" + C.CONTACT_EMAIL; a.textContent = C.CONTACT_EMAIL; });
  document.querySelectorAll("[data-tagline]").forEach(n => { n.textContent = cfg("TAGLINE"); n.hidden = !cfg("TAGLINE"); });
  const kick = $("[data-kicker]"); if (kick && cfg("KICKER")) kick.textContent = cfg("KICKER").replace(/\{natural\}/g, TIER.natural).replace(/\{basics\}/g, TIER.basics);
  $("[data-featured-label]").textContent = C.FEATURED_LABEL;
  $("#year").textContent = new Date().getFullYear();

  // ---------- cards ----------
  if (!document.getElementById("spinHint")) document.querySelector("main").append(el("p", { id: "spinHint", class: "sr", text: "Left and right arrows turn it." }));
  function card(p) {
    const back = (p.imgs && p.imgs[1] && p.imgs[1].src) || p.img;
    const stage = el("div", { class: "stage" },
      el("div", { class: "turn" },
        el("img", { class: "face front", src: p.img, alt: "", loading: "lazy", width: 560, height: 570, draggable: "false" }),
        el("img", { class: "face back", "data-src": back, alt: "", width: 560, height: 570, draggable: "false" })),
      el("span", { class: "shadow", "aria-hidden": "true" }),
      el("span", { class: "spin-ico", "aria-hidden": "true", text: "\u21BB" }));
    // accessible name = the visible text (WCAG 2.5.3); price stays for screen readers even when it's hidden on the card
    const c = el("button", { class: "card", type: "button", "aria-describedby": "spinHint", onclick: () => openProduct(p) },
      stage,
      // every card: name, then price (same order on every card); only the cheaper line gets a badge
      TIERS.length > 1 && p.tier === "basics" ? el("span", { class: "tier-badge tier-" + p.tier, text: tierName(p) }) : null,
      el("h3", { text: p.name }),
      el("p", { class: "price", text: money(p.price) }),
      el("div", { class: "row" },
        el("span", {}, el("span", { class: "swatch", style: `background:${p.hex}` }), `${p.color} · ${p.baseLabel}`)));
    spinnable(stage, c);
    const heart = el("button", { type: "button", class: "save-heart", "data-id": p.id, "aria-pressed": String(isSaved(p.id)), "aria-label": `Save ${p.name}, ${p.typeLabel}`,
      onclick: e => { e.stopPropagation(); toggleSave(p); } }, heartIcon());
    return el("div", { class: "card-cell" }, c, heart);
  }

  // ---------- spin: drag (computer) or swipe sideways (phone) to turn a hoodie between front and back ----------
  const STILL = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function spinnable(stage, card) {
    const turn = stage.querySelector(".turn"), faces = [...stage.querySelectorAll(".face")], shadow = stage.querySelector(".shadow");
    let a = 0, v = 0, raf = 0, down = null, lastX = 0, lastT = 0, moved = false, justSpun = false, hover = false, t0 = 0;
    const loadBack = () => { const b = faces[1]; if (b.dataset.src) { b.src = b.dataset.src; delete b.dataset.src; } };
    function draw() {
      const c = Math.cos(a * Math.PI / 180), lit = 0.55 + 0.45 * Math.abs(c);
      turn.style.transform = `rotateY(${a.toFixed(2)}deg)`;
      faces.forEach(f => f.style.filter = `brightness(${lit.toFixed(3)}) drop-shadow(0 0 1.2px rgba(236,229,216,${(0.5 * lit).toFixed(2)}))`);
      shadow.style.transform = `scaleX(${(0.55 + 0.45 * Math.abs(c)).toFixed(3)})`;
    }
    function loop(now) {
      raf = 0; if (down && moved) return;
      if (Math.abs(v) > 0.05) { a += v; v *= 0.94; }
      else {
        v = 0;
        const target = Math.round(a / 180) * 180, idle = hover && !STILL ? Math.sin((now - t0) / 700) * 10 : 0;
        a += (target + idle - a) * 0.12;
        if (Math.abs(target + idle - a) < 0.05 && !hover) { a = target; draw(); return; }
      }
      draw(); raf = requestAnimationFrame(loop);
    }
    const kick = () => { if (!raf) raf = requestAnimationFrame(loop); };
    stage.addEventListener("pointerdown", e => { if (e.button > 0) return; loadBack(); justSpun = false; down = { x: e.clientX, y: e.clientY, a, id: e.pointerId }; moved = false; v = 0; lastX = e.clientX; lastT = e.timeStamp; });
    stage.addEventListener("pointermove", e => {
      if (!down || e.pointerId !== down.id) return;
      const dx = e.clientX - down.x, dy = e.clientY - down.y;
      if (!moved && Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(dy)) { moved = true; try { stage.setPointerCapture(e.pointerId); } catch {} }
      if (!moved) return;
      a = down.a + dx * 0.7;
      const dt = Math.max(8, e.timeStamp - lastT); v = (e.clientX - lastX) * 0.7 * (16 / dt); lastX = e.clientX; lastT = e.timeStamp;
      draw();
    });
    const end = () => { if (!down) return; if (moved) justSpun = true; down = null; moved = false; kick(); };
    stage.addEventListener("pointerup", end); stage.addEventListener("pointercancel", end);
    card.addEventListener("click", e => { if (justSpun) { e.stopPropagation(); e.preventDefault(); justSpun = false; } }, true);   // a spin isn't a click
    card.addEventListener("keydown", e => { if (e.key === "ArrowRight" || e.key === "ArrowLeft") { e.preventDefault(); loadBack(); v = (e.key === "ArrowRight" ? 1 : -1) * 9; kick(); } });
    card.addEventListener("pointerenter", e => { if (e.pointerType === "mouse") { hover = true; t0 = performance.now(); loadBack(); kick(); } });
    card.addEventListener("pointerleave", () => { hover = false; kick(); });
  }

  // ---------- featured ring: featured items standing in a slowly turning 3-D circle ----------
  // Cheap by design (audit 2026-11-30): the frame loop only runs while the ring is on screen, no pop-up is open, the tab is
  // visible and it's actually turning; place() skips frames where nothing moved and only writes styles that changed;
  // the dimming of side/back items is a cross-fade between two copies of the picture (one with a fixed, pre-drawn
  // brightness filter), so no filter is animated per frame.
  (function ring() {
    const box = $("#ring"); if (!box) return;
    const list = P.filter(p => p.featured).sort((a, b) => a.featured - b.featured);
    if (!list.length) { box.closest(".ring-sec").hidden = true; return; }
    const N = list.length, step = Math.PI * 2 / N;
    const items = list.map(p => el("button", { class: "ring-card", type: "button", "aria-label": `${p.name}, ${p.color} ${p.typeLabel.toLowerCase()}, ${money(p.price)}. View`, onclick: () => openProduct(p) },
      el("div", { class: "tile" },
        el("img", { class: "ring-dim", src: p.img, alt: "", "aria-hidden": "true", width: 560, height: 570, draggable: "false" }),
        el("img", { class: "ring-lit", src: p.img, alt: `${p.color} ${p.typeLabel.toLowerCase()}: ${p.name}`, width: 560, height: 570, draggable: "false" })),
      el("span", { class: "shadow", "aria-hidden": "true" }),
      onePrice(p) ? null : el("p", { class: "price", text: money(p.price) })));
    box.append(...items);
    const lit = items.map(it => it.querySelector(".ring-lit"));
    const still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    const speed = (Math.PI * 2) / ((Number(C.HERO_SPEED) || 40) * 1000);   // radians per ms
    let angle = 0, target = null, hover = false, kbd = false, stopped = false, last = 0, raf = 0, onScreen = true;
    let placedAngle = null, placedW = -1;
    const prev = items.map(() => ({}));   // last written values per card: only write what changed
    const put = (i, k, v, fn) => { if (prev[i][k] !== v) { prev[i][k] = v; fn(v); } };
    function place(force) {
      const W = box.clientWidth;
      if (!force && angle === placedAngle && W === placedW) return;
      placedAngle = angle; placedW = W;
      const R = Math.min(W * (W < 600 ? 0.4 : 0.33), 600), lift = Math.min(W * 0.05, 46);
      items.forEach((it, i) => {
        const t = angle + i * step, x = Math.sin(t) * R, z = Math.cos(t);       // z: 1 front, -1 back
        const s = 0.55 + 0.45 * (z + 1) / 2;
        const op = Math.max(0, Math.min(1, (z + 0.25) / 0.75));      // fades out as it turns away, gone at the back
        put(i, "tf", `translate(-50%, -50%) translate3d(${x.toFixed(1)}px, ${(z * lift).toFixed(1)}px, 0) scale(${s.toFixed(3)})`, v => it.style.transform = v);
        put(i, "z", String(Math.round((z + 1) * 50)), v => it.style.zIndex = v);
        put(i, "op", op.toFixed(2), v => it.style.opacity = v);
        put(i, "vis", op < 0.02 ? "hidden" : "visible", v => it.style.visibility = v);
        put(i, "pe", op > 0.6 ? "auto" : "none", v => it.style.pointerEvents = v);
        put(i, "lit", ((z + 1) / 2).toFixed(2), v => lit[i].style.opacity = v);   // bright copy over the pre-dimmed copy
        put(i, "tab", z > 0.7 ? 0 : -1, v => it.tabIndex = v);
        put(i, "front", z > 0.97, v => it.classList.toggle("front", v));
        put(i, "near", z > 0.3, v => it.classList.toggle("near", v));   // red floor light only under items facing the viewer
      });
    }
    function turn(dir) {   // step to the next/previous item
      const k = Math.round(-angle / step) + dir; target = -k * step; kick();
    }
    const dialogOpen = () => !!document.querySelector("dialog[open]");
    const spinning = () => !stopped && !hover && !kbd && !still;
    const wants = () => onScreen && !document.hidden && !dialogOpen() && (target !== null || spinning());
    function frame(now) {
      raf = 0;
      if (!wants()) { last = 0; return; }   // asleep until kick()
      const dt = last ? Math.min(now - last, 50) : 16; last = now;
      if (target !== null) {
        const d = target - angle; angle += d * 0.12; if (Math.abs(d) < 0.002) { angle = target; target = null; }
      } else angle -= speed * dt;                                // continuous slow spin
      place();
      raf = requestAnimationFrame(frame);
    }
    function kick() { if (!raf && wants()) { last = 0; raf = requestAnimationFrame(frame); } }
    // reduced motion: no continuous spin, just a gentle step every 5 s (paused, hidden, off screen or under a pop-up = no step)
    if (still) setInterval(() => { if (!stopped && !hover && !kbd && onScreen && !document.hidden && !dialogOpen()) turn(1); }, 5000);
    // keyboard: left/right arrows turn the ring when an item in it has focus
    box.addEventListener("keydown", e => { if (e.key === "ArrowLeft" || e.key === "ArrowRight") { e.preventDefault(); turn(e.key === "ArrowRight" ? 1 : -1); } });
    const sec = box.closest(".ring-sec");
    // pause only while a mouse is over an item or the keyboard is on one; taps don't stop it
    items.forEach(it => {
      it.addEventListener("pointerenter", e => { if (e.pointerType === "mouse") hover = true; });
      it.addEventListener("pointerleave", () => { hover = false; kick(); });
      it.addEventListener("focus", () => { kbd = it.matches(":focus-visible"); });
      it.addEventListener("blur", () => { kbd = false; kick(); });
    });
    const pp = $("#ringPause");
    pp.addEventListener("click", () => { stopped = !stopped; pp.setAttribute("aria-pressed", stopped); pp.textContent = stopped ? "\u25B6" : "\u275A\u275A";
      pp.setAttribute("aria-label", stopped ? "Start spinning" : "Stop spinning"); kick(); });
    let sx = null, swiped = false;
    box.addEventListener("pointerdown", e => { sx = e.clientX; swiped = false; });
    box.addEventListener("pointerup", e => { if (sx !== null && Math.abs(e.clientX - sx) > 40) { swiped = true; turn(e.clientX < sx ? 1 : -1); } sx = null; });
    box.addEventListener("click", e => { if (swiped) { e.stopPropagation(); e.preventDefault(); swiped = false; } }, true);
    window.addEventListener("resize", () => place(true));
    document.addEventListener("visibilitychange", kick);
    if ("IntersectionObserver" in window) new IntersectionObserver(es => { onScreen = es[es.length - 1].isIntersecting; kick(); }).observe(sec);
    // wake up when the last pop-up closes
    const mo = new MutationObserver(kick); document.querySelectorAll("dialog").forEach(d => mo.observe(d, { attributes: true, attributeFilter: ["open"] }));
    place(true); kick();
  })();

  // ---------- filters ----------
  const fCat = $("#fCat"), fTheme = $("#fTheme"), fColor = $("#fColor"), fSort = $("#fSort"), fSearch = $("#fSearch"), fTier = $("#fTier");
  const countType = id => P.filter(p => p.type === id).length;
  fCat.append(el("option", { value: "", text: `All products (${P.length})` }),
    ...CAT.types.map(t => el("option", { value: t.id, text: t.live ? `${t.label} (${countType(t.id)})` : `${t.label} (coming soon)` })));
  fTheme.append(el("option", { value: "", text: "All themes" }),
    ...Object.entries(CAT.themes).map(([k, v]) => el("option", { value: k, text: `${v} (${P.filter(p => p.theme === k).length})` })));
  fTier.append(el("option", { value: "", text: "All lines" }), ...TIERS.map(t => el("option", { value: t, text: TIER[t] })));
  if (TIERS.length < 2) fTier.closest(".linebar").hidden = true;
  // color dots are color families: the near-identical creams and roses of the two lines share one dot (exact names stay on the product)
  const FAM = { "Unbleached cotton": "Cream", "Warm flax": "Cream", "Raw hemp": "Cream", "Sand": "Cream", "Undyed oatmeal": "Cream", "Madder rose": "Rose", "Dusty rose": "Rose" };
  const FAM_HEX = { Cream: "#e6d9c2", Rose: "#cfa39b" };
  P.forEach(p => { p.shade = FAM[p.color] || p.color; });
  const colors = [...new Set(P.map(p => p.shade))].sort();
  fColor.append(el("option", { value: "", text: "All colors" }), ...colors.map(c => el("option", { value: c, text: c })));

  // ---------- one-tap chips on top of the hidden native selects (selects stay the source of truth) ----------
  const menus = [];
  const colorHex = Object.assign(Object.fromEntries(P.map(p => [p.shade, p.hex])), FAM_HEX);
  function chips(sel) {
    const box = document.querySelector(`.chips[data-for="${sel.id}"]`);
    box.setAttribute("role", "radiogroup"); box.setAttribute("aria-labelledby", sel.id + "Lbl");
    const toggle = sel.id === "fCat" || sel.id === "fColor";   // the line switch is a real 3-way switch: "All lines" is its own button   // no "All" button: nothing selected = everything; tap the selected one again to clear
    const items = [...sel.options].filter(o => !(toggle && o.value === "")).map(o => {
      const soon = /\(coming soon\)/.test(o.text);
      const m = o.text.replace(/\s*\(coming soon\)/, "").match(/^(.*?)(?:\s*\((\d+)\))?$/);
      let label = m[1], n = m[2];
      if (o.value === "") label = sel.id === "fTier" ? "All lines" : "All";
      const full = label;
      if (sel.id === "fTheme" && o.value) label = label.split(" & ")[0];          // short theme names on the buttons ("Morgue", "Rot"...)
      const dot = sel.id === "fColor";                                              // colors are swatch dots ("All" = a mixed dot); names stay for screen readers
      if (dot && !o.value) label = "All colors";
      const tabPrice = sel.id === "fTier" && o.value ? rangeText(o.value) : sel.id !== "fCat" || !o.value ? "" : tabPriceFor(o.value);
      const b = el("button", { type: "button", class: "chip" + (soon ? " is-soon" : "") + (dot ? " dot" : ""), role: "radio", "data-v": o.value,
          "aria-label": sel.id === "fTier" && tabPrice ? `${full} line, ${tabPrice}` : tabPrice ? `${full}, ${tabPrice} each` : dot ? label : o.text, title: dot ? label : label !== full ? full : null },
        dot ? el("span", { class: "sw" + (o.value ? "" : " sw-all"), style: o.value ? `background:${colorHex[o.value]}` : null }) : null,
        el("span", { class: dot ? "sr" : "cl", text: label }),
        tabPrice ? el("span", { class: "tp", text: tabPrice }) : null,
        soon ? el("span", { class: "tag", text: "soon" }) : null);
      b.addEventListener("click", e => {
        const next = toggle && sel.value === o.value && e.detail !== -1 ? "" : o.value;   // keyboard arrows (detail -1) never clear
        if (sel.value !== next) { sel.value = next; sel.dispatchEvent(new Event("change")); } sync(); });
      return b;
    });
    box.append(...items);
    box.addEventListener("keydown", e => {   // arrow keys move between chips in the same row
      const vis = items.filter(b => !b.hidden), i = vis.indexOf(document.activeElement); if (i < 0) return;
      const k = e.key === "ArrowRight" ? i + 1 : e.key === "ArrowLeft" ? i - 1 : e.key === "Home" ? 0 : e.key === "End" ? vis.length - 1 : null;
      if (k === null) return; e.preventDefault();
      const t = vis[Math.max(0, Math.min(vis.length - 1, k))]; t.focus(); t.dispatchEvent(new MouseEvent("click", { detail: -1, bubbles: true }));
    });
    function sync() {
      // with a line picked, item buttons show that line's price and items/colors the line doesn't have are hidden (unless selected)
      if (sel.id === "fCat") items.forEach(b => {
        const tp = b.querySelector(".tp"), v = tabPriceFor(b.dataset.v); if (!tp) return;
        b.hidden = /only/.test(v) && sel.value !== b.dataset.v;
        tp.textContent = v; b.setAttribute("aria-label", `${b.querySelector(".cl").textContent}, ${/only/.test(v) ? v : v + " each"}`); });
      if (sel.id === "fTier") {   // sliding marker under the picked line + the one-line note below the switch
        const i = Math.max(0, items.findIndex(b => b.dataset.v === sel.value));
        box.style.setProperty("--seg-i", i); box.style.setProperty("--seg-n", items.length);
        const n = $("#tierNoteText"); if (n) n.textContent = lineNote(sel.value).replace(/(\$\d+)–(\$\d+)/g, "$1\u2060–\u2060$2");   // keep "$16–$150" on one line
      }
      if (sel.id === "fColor") items.forEach(b => { b.hidden = !!fTier.value && sel.value !== b.dataset.v && !P.some(p => p.tier === fTier.value && p.shade === b.dataset.v); });
      items.forEach(b => { const on = b.dataset.v === sel.value; b.setAttribute("aria-checked", on); b.tabIndex = on ? 0 : -1; });
      const first = items.find(b => !b.hidden);
      if (!items.some(b => b.dataset.v === sel.value) && first) first.tabIndex = 0;   // nothing picked: first button is the way in
      const on = items.find(b => b.dataset.v === sel.value);
      if (on && box.scrollWidth > box.clientWidth) {   // keep the selected chip in view in its row
        const l = on.offsetLeft - box.offsetLeft, r = l + on.offsetWidth;
        if (l < box.scrollLeft || r > box.scrollLeft + box.clientWidth) box.scrollTo({ left: l - 16, behavior: "smooth" });
      }
    }
    const api = { sync, close() {}, wrap: box };
    menus.push(api); return api;
  }
  function tabPriceFor(type) {
    const tier = fTier.value, list = P.filter(p => p.type === type && (!tier || p.tier === tier));
    if (!list.length) { const other = TIERS.find(t => t !== tier && P.some(p => p.type === type && p.tier === t)); return other ? `${TIER[other]} only` : ""; }
    const pr = list.map(p => p.price), lo = Math.min(...pr), hi = Math.max(...pr);
    return lo === hi ? money(lo) : `from ${money(lo)}`;
  }
  [fCat, fTier, fColor, fSort].forEach(chips);   // themes: no buttons (user removed them); the hidden select still honors ?theme= links

  // read filters from the URL so filtered views can be shared
  const q = new URLSearchParams(location.search);
  const setIf = (sel, v) => { if (v && [...sel.options].some(o => o.value === v)) sel.value = v; };
  setIf(fCat, q.get("cat")); setIf(fTheme, q.get("theme")); setIf(fTier, q.get("tier")); setIf(fColor, q.get("color")); setIf(fSort, q.get("sort"));
  fSearch.value = q.get("q") || "";

  function writeURL() {
    const u = new URLSearchParams();
    if (fCat.value) u.set("cat", fCat.value); if (fTheme.value) u.set("theme", fTheme.value); if (fTier.value) u.set("tier", fTier.value);
    if (fColor.value) u.set("color", fColor.value); if (fSort.value !== "featured") u.set("sort", fSort.value);
    if (fSearch.value.trim()) u.set("q", fSearch.value.trim());
    if (SHARED_PARAM) u.set("saved", SHARED_PARAM);
    const s = u.toString();
    history.replaceState(history.state, "", location.pathname + (s ? "?" + s : "") + location.hash);
  }

  // Default order: featured first, then 3 hoodies (or the biggest type) for every 1 other item, cycling through the other types,
  // so tees, hats, boxers and socks show up early instead of after all 107 hoodies.
  function mixTypes(list) {
    const feat = list.filter(p => p.featured), rest = list.filter(p => !p.featured);
    const groups = {}; rest.forEach(p => (groups[p.type] = groups[p.type] || []).push(p));
    const keys = Object.keys(groups).sort((a, b) => groups[b].length - groups[a].length);
    if (keys.length < 2) return list;
    const main = groups[keys[0]], others = keys.slice(1).map(k => groups[k]), out = [...feat];
    let oi = 0;
    while (main.length || others.some(g => g.length)) {
      out.push(...main.splice(0, 3));
      for (let tries = 0; tries < others.length; tries++) { const g = others[oi++ % others.length]; if (g.length) { out.push(g.shift()); break; } }
      if (!main.length) others.forEach(g => out.push(...g.splice(0)));
    }
    return out;
  }
  function render() {
    menus.forEach(m => m.sync());
    const grid = $("#grid"); grid.replaceChildren();
    const type = CAT.types.find(t => t.id === fCat.value);
    const any = fCat.value || fTheme.value || fColor.value || fTier.value || fSearch.value.trim();
    $("#clearBtn").hidden = !any;
    if (type && !type.live) {
      $("#resultCount").textContent = `${type.label}: coming soon`;
      grid.append(soonCard(type));
      writeURL(); return;
    }
    const words = searchWords(fSearch.value);
    let list = P.filter(p =>
      (!fCat.value || p.type === fCat.value) && (!fTheme.value || p.theme === fTheme.value) &&
      (!fColor.value || p.shade === fColor.value) && (!fTier.value || p.tier === fTier.value) &&
      words.every(w => haystack(p).includes(w)));
    if (fSort.value === "az") list.sort((a, b) => a.name.localeCompare(b.name) || TYPE_ORDER.indexOf(a.type) - TYPE_ORDER.indexOf(b.type)
      || (a.tier === b.tier ? 0 : a.tier === "natural" ? -1 : 1) || b.price - a.price || a.typeLabel.localeCompare(b.typeLabel));   // same caption: grouped by item type
    else if (fSort.value === "new") list.sort((a, b) => b.id - a.id);
    else list = mixTypes(list.sort((a, b) => (a.featured || 999) - (b.featured || 999) || a.id - b.id));
    const tt = type || (LIVE.length === 1 ? LIVE[0] : null);
    $("#resultCount").textContent = `${list.length} ${tt ? (list.length === 1 ? tt.one : tt.many) : (list.length === 1 ? "item" : "items")}`
      + (() => { if (!tt) return ""; const pr = list.map(p => p.price); if (!pr.length) return ""; const lo = Math.min(...pr), hi = Math.max(...pr); return lo === hi ? ` · ${money(lo)} each` : ` · ${money(lo)}–${money(hi)}`; })() + (fTier.value ? ` · ${TIER[fTier.value]}` : "") + (fColor.value ? ` · ${fColor.value}` : "") + (fTheme.value && CAT.themes[fTheme.value] ? ` · ${CAT.themes[fTheme.value]}` : "");
    priceTag(type);
    const elsewhere = !list.length && fTier.value ? TIERS.find(t => t !== fTier.value && P.some(p => (!fCat.value || p.type === fCat.value) && p.tier === t)) : null;
    if (elsewhere && fCat.value) {   // e.g. Basics + Socks: say socks are only in the other line and offer to show them
      grid.append(el("div", { class: "empty" },
        el("p", { text: `No ${TIER[fTier.value]} ${(type || { many: "items" }).many}. ${type ? type.label : "These"} come in the ${TIER[elsewhere]} line only.` }),
        el("p", { class: "tips" }, el("button", { type: "button", class: "chip", text: `Show ${TIER[elsewhere]} ${(type || { many: "items" }).many}`,
          onclick: () => { fTier.value = elsewhere; render(); } }))));
    } else if (!list.length) {
      const tips = ["skeleton", "heart", "flies", "rot", "socks", "pink"].filter(w => P.some(p => haystack(p).includes(w)));
      const qq = fSearch.value.trim();
      grid.append(el("div", { class: "empty" }, EGGS ? graveArt() : null,
        EGGS && VOICE ? el("p", { class: "empty-grave", text: "Nothing buried here." }) : null,
        el("p", { text: words.length ? (VOICE ? `Nothing buried under "${qq}". Dig somewhere else.` : `Nothing matches "${qq}".`) : (VOICE ? "Nothing here. Even the flies moved on." : "Nothing matches these filters.") }),
        el("p", { class: "tips" }, "Try: ", ...tips.map(w => el("button", { type: "button", class: "chip", text: w,
          onclick: () => { fCat.value = fTheme.value = fColor.value = fTier.value = ""; fSearch.value = w; render(); } })))));
      track("search_no_results", { q: fSearch.value.trim() });
    }
    else grid.append(...list.map(card));
    if (rendered && MOTION) { grid.querySelectorAll(".card").forEach((c, i) => c.style.setProperty("--i", Math.min(i, 11)));   // short fade-up after a filter change
      grid.classList.remove("refresh"); void grid.offsetWidth; grid.classList.add("refresh"); clearTimeout(refreshT); refreshT = setTimeout(() => grid.classList.remove("refresh"), 700); }
    rendered = true;
    writeURL();
  }
  let rendered = false, refreshT = 0;

  // search: ignore filler words, map common shopper words, match picture tags too
  const STOP = new Set(["a", "an", "the", "with", "and", "of", "for"]);
  const ALIAS = { "3am": "3 a.m.", "3": "3 a.m.", "skulls": "skull", "skeletons": "skeleton", "coffins": "coffin", "graves": "grave", "funny": "", "dark": "",
    "sad": "grief", "depressed": "grief", "depression": "grief", "anxiety": "grief", "mental": "grief", "workout": "gym", "lifting": "lift", "weights": "gym",
    "gray": "grey", "dead": "dead", "hoodies": "hoodie", "hoody": "hoodie", "sweatshirt": "hoodie", "sweater": "hoodie", "pullover": "hoodie",
    "tshirt": "tee", "t-shirt": "tee", "tees": "tee", "shirts": "shirt", "hats": "hat", "beanies": "beanie", "caps": "cap", "boxer": "boxers", "sock": "socks", "sweats": "sweatpants", "joggers": "sweatpants", "zip": "", "up": "", "xl": "", "xxl": "", "2xl": "", "3xl": "", "small": "", "medium": "", "large": "" };
  function searchWords(q) {
    return q.toLowerCase().replace(/[^a-z0-9.' -]/g, " ").split(/\s+/).filter(Boolean)
      .map(w => (w in ALIAS ? ALIAS[w] : w)).filter(w => w && !STOP.has(w));
  }
  const hay = {};
  const haystack = p => hay[p.id] || (hay[p.id] = `${p.name} ${p.sub} ${p.color} ${p.colorNote} ${CAT.themes[p.theme]} ${p.placement} ${p.typeLabel} ${p.type} ${p.tags || ""}`.toLowerCase());

  // the one-price tag beside "All products": the chosen type's price, or every type's price on "All"
  function priceTag(type) {
    const op = $("#onePrice"); if (!op) return;
    op.hidden = true; return;   // prices now sit on the item tabs (see chips()); the old price box stays hidden
    if (type && ONE_BY[type.id] != null) {
      op.replaceChildren(el("span", { class: "op-k", text: "One price" }), el("span", { class: "op-v", text: money(ONE_BY[type.id]) }),
        el("span", { class: "op-s", text: `every ${type.one.startsWith("pair of") ? "pair" : type.one}` }));
    } else if (LIVE.length === 1) {
      op.replaceChildren(el("span", { class: "op-k", text: "One price" }), el("span", { class: "op-v", text: money(ONE_BY[LIVE[0].id]) }), el("span", { class: "op-s", text: "every design" }));
    } else {
      op.replaceChildren(el("span", { class: "op-k", text: "One price each" }),
        ...LIVE.map(t => el("span", { class: "op-i" }, el("span", { class: "op-l", text: t.label }), el("span", { class: "op-v", text: money(ONE_BY[t.id]) }))));
    }
  }

  function soonCard(t) {
    const msg = el("p", { class: "pd-msg", role: "status" });
    const email = el("input", { type: "email", required: true, placeholder: "you@email.com", "aria-label": "Email" });
    return el("div", { class: "soon" },
      el("h3", { text: `${t.label} are coming` }),
      el("p", { text: `Planned price around ${money(t.price)}. Leave your email and you'll hear first.` }),
      el("form", { onsubmit: e => { e.preventDefault(); send({ type: "notify", product: t.label, email: email.value }, msg); } },
        email, el("button", { class: "btn", type: "submit", text: "Notify me" })), msg);
  }

  $("#filters").addEventListener("submit", e => e.preventDefault());
  [fCat, fTheme, fColor, fSort, fTier].forEach(s => s.addEventListener("change", render));
  let t, ts; fSearch.addEventListener("input", () => { clearTimeout(t); t = setTimeout(render, 150);
    clearTimeout(ts); ts = setTimeout(() => fSearch.value.trim() && track("search", { q: fSearch.value.trim(), results: $("#grid").querySelectorAll(".card").length }), 1200); });
  $("#clearBtn").addEventListener("click", () => { fCat.value = fTheme.value = fColor.value = fTier.value = ""; fSearch.value = ""; render(); });

  // ---------- product dialog ----------
  const pd = $("#pd"); let cur = null, size = null;
  function openProduct(p, push = true) {
    cur = p; size = null; opening = true;
    gallery(p);
    $("#sizeGuide").hidden = true; $("#sgBtn").setAttribute("aria-expanded", "false");
    $("#pdMeta").textContent = [p.featured ? C.FEATURED_LABEL : "", CAT.themes[p.theme], p.placement].filter(Boolean).join(" · ");
    $("#pdName").textContent = p.name; $("#pdSub").textContent = p.sub || "";
    { const rl = revsFor(p), b = $("#pdRating"); b.hidden = !rl.length;
      if (rl.length) { const a = revAvg(rl); b.replaceChildren(el("span", { class: "rev-stars", "aria-hidden": "true", text: starText(a) }), el("span", { class: "rev-n", text: `${a.toFixed(1)} · ${rl.length} review${rl.length > 1 ? "s" : ""}` }));
        b.setAttribute("aria-label", `Rated ${a.toFixed(1)} out of 5 from ${rl.length} review${rl.length > 1 ? "s" : ""}. Read them.`); b.onclick = () => { pd.close(); openRevs(p.slug); }; } }
    const tp = typeOf(p.type);
    const kindWord = ONE_BY[p.type] != null ? (p.type === "hats" ? "hat" : p.type === "underwear" ? "pair of boxers" : p.type === "socks" ? "pair of socks" : tp.one)
      : (p.type === "socks" ? `pair of ${p.typeLabel.toLowerCase()}` : bothTiers(p.type) ? `${tierName(p)} ${p.baseLabel.toLowerCase()}` : p.typeLabel.toLowerCase());
    $("#pdPrice").replaceChildren(money(p.price), onePrice(p) ? el("span", { class: "same-price", text: `Same price for every ${kindWord}` }) : "");
    $("#pdShip").textContent = shipLine() + (SHIP_WINDOW ? ` · ${SHIP_WINDOW}` : "");
    $("#pdShare").textContent = `Copy link to this ${p.tier === "basics" && bothTiers(p.type) ? `${TIER.basics} ${p.baseLabel.toLowerCase()}` : p.typeLabel.toLowerCase()}`;
    // which line + exact fabric, right under the price (full fiber line is first in Details)
    const fab = (p.fabric || "").replace(/^Fabric:\s*/, "").replace(/\s*\(.*?\)\s*/g, " ").trim();
    $("#pdLine").hidden = TIERS.length < 2;
    $("#pdLine").replaceChildren(el("span", { class: "tier-badge tier-" + p.tier, text: `${tierName(p)} line` }),
      el("span", { class: "pd-line-fab", text: fab + (p.tier === "natural" ? " · no plastic" : (p.details || []).some(d => /plastisol.*DTF|^Print: full-color/.test(d)) ? ((p.details || []).some(d => /^Print: full-color/.test(d)) ? " · full-color print" : " · plastic-based print") : (p.details || []).some(d => /plastisol/i.test(d)) ? " · plastisol print" : "") }),
      el("button", { type: "button", class: "link", text: "Compare lines", onclick: () => { pd.close(); setTimeout(() => $("#lines").scrollIntoView(), 60); } }));
    const ft = fitText(p); $("#pdFit").textContent = ft; $("#pdFit").hidden = !ft;
    syncSave();
    drawAlso(p);
    $("#pdQty").value = 1; $("#pdMsg").textContent = "";
    const out = (C.SOLD_OUT && C.SOLD_OUT[p.id]) || [];
    $("#pdSizes").replaceChildren(...p.sizes.map(s => el("button", { type: "button", "aria-pressed": "false", "data-s": s,
      class: out.includes(s) ? "is-out" : "", "aria-label": out.includes(s) ? `${s}, sold out` : s, text: s,
      onclick: () => pickSize(s, false) })));
    $("#sizeNote").textContent = "";
    track("product_viewed", { id: p.id, name: p.name, theme: p.theme, color: p.color, tier: p.tier });
    const single = p.sizes.length === 1;
    pd.classList.toggle("one-size", single);
    sizeGuideFor(p);
    const remembered = store.get("last-size-" + p.type) || (p.type === "hoodie" ? store.get("last-size") : null);
    if (single) pickSize(p.sizes[0], true, true);
    else if (remembered && p.sizes.includes(remembered)) pickSize(remembered, true); else setBuyMode(false);
    $("#pdNotes").replaceChildren(...(p.notes || []).map(t => el("li", { text: t })));
    $("#pdNotes").hidden = !(p.notes || []).length;
    // short screens: keep the Add button in view by putting the notes right under it (they're still on screen next to it)
    if (innerHeight < 700) $("#pdAdd").after($("#pdNotes")); else $("#sizeNote").after($("#pdNotes"));
    $("#pdBody").scrollTop = 0; pd.scrollTop = 0;
    // Fabric (exact fiber %) is always the first line; origin per line; Prop 65 only when the owner turns it on (Basics)
    const det = [...(p.details || [])], fi = det.findIndex(s => /^Fabric:/.test(s));
    if (fi > 0) det.unshift(det.splice(fi, 1)[0]);
    const og = originOf(p);
    $("#pdDetails").replaceChildren(...[...det, ...(og ? [og] : []), ...(PROP65 && p.tier === "basics" ? [PROP65] : [])]
      .map((s, i) => el("li", { class: i === 0 && /^Fabric:/.test(s) ? "pd-fabric" : null, text: s })));
    remember(p.id);
    if (!pd.open) { pd.showModal(); noteOpen(); }   // adds the Back step first, so the link below goes on that step, not the page underneath
    if (push) history.replaceState(history.state, "", location.pathname + location.search + "#" + p.slug);
    // very short screens: if the design picker pushes the Add button off screen, move the picker under the Add button (and its notes)
    $("#pdShip").after($("#pdAlso")); $("#pdPrice").after($("#pdLine"));
    const visBottom = Math.min(innerHeight, pd.getBoundingClientRect().bottom);   // the pop-up can end above the screen bottom
    // short screens: the line + fabric note goes under the Add button (and its notes) so Add stays on screen
    if (!$("#pdLine").hidden && $("#pdAdd").getBoundingClientRect().bottom > visBottom - 4) {
      const n = $("#pdNotes"); (n.previousElementSibling === $("#pdAdd") && !n.hidden ? n : $("#pdAdd")).after($("#pdLine"));
    }
    if (!$("#pdAlso").hidden && $("#pdAdd").getBoundingClientRect().bottom > visBottom - 4) {
      const n = $("#pdNotes"), l = $("#pdLine"); (l.previousElementSibling && (l.previousElementSibling === $("#pdAdd") || l.previousElementSibling === n) ? l : n.previousElementSibling === $("#pdAdd") && !n.hidden ? n : $("#pdAdd")).after($("#pdAlso"));
    }
    $("#pdName").focus({ preventScroll: true }); // start on the product name, not the close button
    opening = false;
    requestAnimationFrame(() => setTimeout(() => { if (cur === p) $("#pdAlsoList").querySelectorAll("img[data-src]").forEach(i => { i.src = i.dataset.src; i.removeAttribute("data-src"); }); }, 0));
  }

  // ---------- small storage helper (works even if storage is blocked) ----------
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
  };

  // ---------- size memory + sold-out sizes ----------
  function pickSize(s, auto, single) {
    size = s;
    const out = ((C.SOLD_OUT && C.SOLD_OUT[cur.id]) || []).includes(s);
    $("#pdSizes").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", b.dataset.s === s));
    $("#pdMsg").textContent = "";
    if (!auto) store.set("last-size-" + cur.type, s);
    $("#sizeNote").textContent = single ? (out ? "Sold out." : "One size.") : auto ? (out ? `Your size (${s}) is sold out in this one.` : `Size ${s} selected (your last size).`) : (out ? `${s} is sold out.` : "");
    setBuyMode(out);
  }
  // The sections under the Add button (Available in, Buy it with, Get the set) are built after the pop-up's first paint
  // while it opens, so a tap shows the pop-up sooner (audit 2026-11-30). Later size changes redraw them at once.
  let opening = false, lowerJob = 0;
  function drawLower(out) { drawAlts(out); drawWith(); drawSet(); }
  function setBuyMode(out) {
    $("#pdAdd").hidden = out; $(".qty").hidden = out;
    $("#notifyForm").hidden = !out;
    if (out) { $("#notifyTitle").textContent = `Tell me when ${size} is back`; setMethod("email"); }
    if (opening) {
      ["#pdAlts", "#pdWith", "#pdSet"].forEach(s => { $(s).hidden = true; });
      const job = ++lowerJob, p = cur;
      requestAnimationFrame(() => setTimeout(() => { if (job === lowerJob && cur === p && pd.open) drawLower(out); }, 0));
    } else { lowerJob++; drawLower(out); }
  }
  const soldOut = (p, s) => ((C.SOLD_OUT && C.SOLD_OUT[p.id]) || []).includes(s);
  function similar(p, n, s, sameType = true) {   // same type, same theme first, then same color, never the same item; only ones in size s if given
    const ok = q => q.id !== p.id && (!sameType || (q.type === p.type && q.tier === p.tier)) && (!s || !soldOut(q, s));
    const a = P.filter(q => ok(q) && q.theme === p.theme), b = P.filter(q => ok(q) && q.theme !== p.theme && q.color === p.color);
    const c = P.filter(q => ok(q) && q.theme !== p.theme && q.color !== p.color);   // small catalog: anything else of that item
    return [...a, ...b, ...c].slice(0, n);
  }
  function mini(q, btn) {
    return el("div", { class: "mini" },
      el("button", { type: "button", class: "mini-open", "aria-label": `View ${q.name}`, onclick: () => { track("suggestion_opened", { from: cur.id, to: q.id }); openProduct(q); } },
        el("span", { class: "mini-pic" }, el("img", { src: q.img, alt: "", loading: "lazy" })),
        el("span", { class: "mini-name", text: q.name }),
        el("span", { class: "mini-meta", text: `${q.typeLabel} · ${money(q.price)}` })), btn || null);
  }
  function drawAlts(out) {
    const box = $("#pdAlts");
    if (!out) { box.hidden = true; return; }
    const list = similar(cur, 4, size);
    box.hidden = !list.length;
    $("#pdAltsTitle").textContent = `Available in ${size}`;
    $("#pdAltsList").replaceChildren(...list.map(q => mini(q)));
  }
  // ---------- same design + color on the other items (hoodie, tee, hats, boxers, socks, sweatpants) ----------
  const TYPE_ORDER = CAT.types.map(t => t.id);
  const designOf = q => q.design != null ? q.design : q.id % 1000;
  function drawAlso(p) {
    const list = P.filter(q => designOf(q) === designOf(p))
      .sort((a, b) => (a.tier === b.tier ? 0 : a.tier === "natural" ? -1 : 1) || TYPE_ORDER.indexOf(a.type) - TYPE_ORDER.indexOf(b.type) || b.price - a.price || a.typeLabel.localeCompare(b.typeLabel));
    $("#pdAlso").hidden = list.length < 2;
    if (list.length < 2) { $("#pdAlsoList").replaceChildren(); return; }
    $("#pdAlsoK").textContent = `Also in this design · ${p.color}`;
    const btns = list.map(q => el("button", { type: "button", role: "radio", class: "also", "aria-checked": String(q.id === p.id),
      tabindex: q.id === p.id ? "0" : "-1", "aria-label": `${lineLabel(q)}, ${money(q.price)}`,
      onclick: () => { if (q.id === p.id) return; track("variant_switched", { from: p.id, to: q.id, type: q.type }); openProduct(q); } },
      el("span", { class: "also-pic" }, el("img", { "data-src": q.img, alt: "", width: 56, height: 56 })),   // pictures load after the pop-up shows
      el("span", { class: "also-l", text: lineLabel(q) }), el("span", { class: "also-p", text: money(q.price) })));
    btns.forEach((b, i) => b.addEventListener("keydown", e => {   // radio-group arrow keys
      const k = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!k) return;
      e.preventDefault(); const n = btns[(i + k + btns.length) % btns.length]; n.focus(); n.click();
    }));
    $("#pdAlsoList").replaceChildren(...btns);
    const on = btns.find(b => b.getAttribute("aria-checked") === "true");
    const row = $("#pdAlsoList");   // center the selected one inside the row only (scrollIntoView would also scroll the page)
    if (on) requestAnimationFrame(() => { row.scrollLeft = Math.max(0, on.offsetLeft - (row.clientWidth - on.offsetWidth) / 2); });
  }
  function drawWith() {
    // 2 of the same type, plus up to 2 add-ons of other types with the same design or theme (socks, hats...)
    const fresh = q => !bag.some(i => i.id === q.id);
    const same = similar(cur, 4, size).filter(fresh);
    const others = P.filter(q => q.type !== cur.type && fresh(q) && designOf(q) !== designOf(cur))
      .sort((a, b) => (b.theme === cur.theme) - (a.theme === cur.theme) || a.sizes.length - b.sizes.length);
    const pick = [], seen = new Set();
    for (const q of others) { if (pick.length >= 2) break; if (!seen.has(q.type)) { seen.add(q.type); pick.push(q); } }
    const list = [...same.slice(0, 4 - pick.length), ...pick];
    $("#pdWith").hidden = !list.length || !$("#notifyForm").hidden;
    $("#pdWithList").replaceChildren(...list.map(q => {
      // two labels only: "+ Add" when it can be added right now (one size, or same item type in the size already picked), else "Choose size"
      const qOne = q.sizes.length === 1, qSize = qOne ? q.sizes[0] : q.type === cur.type && size && q.sizes.includes(size) ? size : null;
      return mini(q, el("button", { type: "button", class: "mini-add",
      text: qSize ? "+ Add" : "Choose size", "aria-label": qSize ? `Add ${q.name}, ${qOne ? q.typeLabel : qSize}` : `Choose a size for ${q.name}`,
      onclick: e => {
        if (!qSize) { track("suggestion_opened", { from: cur.id, to: q.id }); openProduct(q); return; }
        if (soldOut(q, qSize)) { e.currentTarget.textContent = qOne ? "Sold out" : `${qSize} sold out`; return; }
        const btn = e.currentTarget, got = addToBag(q.id, qSize, 1, "buy_it_with");
        if (!got) return;
        added([{ id: q.id, size: qSize, n: got }], btn.closest(".mini").querySelector("img"));
        btn.textContent = "Added ✓"; btn.disabled = true;
        $("#pdMsg").textContent = `Added ${q.name} (${qOne ? q.typeLabel : qSize}). `;
        $("#pdMsg").append(el("button", { class: "link", type: "button", text: "View list", onclick: () => { pd.close(); openBag(); } }));
      } }));
    }));
  }
  $("#notifyTabs").hidden = !C.SMS_ENABLED;
  function setMethod(m) {
    $("#notifyTabs").querySelectorAll("button").forEach(b => b.setAttribute("aria-checked", b.dataset.m === m));
    $("#notifyForm").querySelectorAll("[data-for]").forEach(l => l.hidden = l.dataset.for !== m);
    $("#nfEmail").required = m === "email"; $("#nfPhone").required = m === "text"; $("#nfConsent").required = m === "text";
    $("#notifyForm").dataset.m = m;
  }
  $("#notifyTabs").querySelectorAll("button").forEach(b => b.addEventListener("click", () => setMethod(b.dataset.m)));
  $("#notifyForm").addEventListener("submit", e => {
    e.preventDefault();
    const m = e.target.dataset.m || "email";
    const data = { type: "restock", product: `#${cur.id} ${cur.name} (${cur.color})`, size, method: m };
    if (m === "text") { data.phone = $("#nfPhone").value; data.sms_consent = "yes, one-time restock text"; } else data.email = $("#nfEmail").value;
    send(data, $("#pdMsg"), () => { $("#pdMsg").textContent = `You're on the list for ${size}.`; });
  });

  // ---------- recently viewed + previous ----------
  let trail = [];   // products opened in this visit, for the Previous button
  function remember(id) {
    if (trail[trail.length - 1] !== id) trail.push(id);
    const list = (store.get("recent") || []).filter(x => x !== id && byId[x]);
    list.unshift(id); store.set("recent", list.slice(0, 8));
    $("#rvBtn").hidden = false;
    const prev = trail.length > 1 ? byId[trail[trail.length - 2]] : null;
    $("#pdPrevBtn").hidden = !prev;
    if (prev) $("#pdPrevBtn").setAttribute("aria-label", `Back to ${prev.name}`);
  }
  $("#pdPrevBtn").addEventListener("click", () => {
    trail.pop(); const id = trail.pop(); if (byId[id]) openProduct(byId[id]);
  });
  const rv = $("#rv");
  $("#rvBtn").hidden = !(store.get("recent") || []).length;
  $("#rvBtn").addEventListener("click", () => { drawList("recent"); rv.showModal(); });
  $("#rvClear").addEventListener("click", () => {
    if (listKind === "saved") { store.set("saved", []); syncSave(); drawList("saved"); return; }
    store.set("recent", []); trail = []; drawList("recent"); $("#rvBtn").hidden = true; });

  // ---------- back to top ----------
  const top = $("#toTop");
  const onScroll = () => { top.hidden = window.scrollY < innerHeight * 1.5; };
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  top.addEventListener("click", () => window.scrollTo({ top: 0, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }));
  // ---------- product pictures ----------
  let pics = [], gi = 0;
  function gallery(p) {
    pics = (p.imgs && p.imgs.length) ? p.imgs : [{ src: p.img, alt: p.placement }];
    $("#gThumbs").replaceChildren(...pics.map((im, i) => el("button", { type: "button", class: "g-thumb", "aria-label": `Picture ${i + 1}: ${im.alt}`, onclick: () => show(i) },
      el("img", { src: im.src, alt: "", loading: "lazy" }))));
    $("#pdImgWrap").className = "pd-img" + (p.light ? " dark" : "");
    const multi = pics.length > 1;
    $("#gPrev").hidden = $("#gNext").hidden = $("#gCount").hidden = !multi; $("#gThumbs").hidden = !multi;
    show(0);
  }
  function show(i) {
    gi = (i + pics.length) % pics.length;
    $("#pdImg").src = pics[gi].src; $("#pdImg").alt = `${cur.color} ${cur.typeLabel.toLowerCase()}, ${cur.name}: ${pics[gi].alt}`;
    $("#gCount").textContent = `${gi + 1} / ${pics.length}`;
    $("#gThumbs").querySelectorAll(".g-thumb").forEach((b, k) => b.setAttribute("aria-current", k === gi));
    if (zm.open) zShow();
  }
  $("#gPrev").addEventListener("click", () => show(gi - 1));
  $("#gNext").addEventListener("click", () => show(gi + 1));
  pd.addEventListener("keydown", e => {
    if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
    if (e.key === "ArrowLeft") { show(gi - 1); e.preventDefault(); }
    if (e.key === "ArrowRight") { show(gi + 1); e.preventDefault(); }
  });
  let sx = null, swiped = false;
  $("#pdImgWrap").addEventListener("pointerdown", e => { sx = e.clientX; swiped = false; });
  $("#pdImgWrap").addEventListener("pointerup", e => { if (sx !== null && Math.abs(e.clientX - sx) > 40) { swiped = true; setTimeout(() => { swiped = false; }, 400); show(gi + (e.clientX < sx ? 1 : -1)); } sx = null; });

  // ---------- full-screen picture: tap the picture (or the corner button) ----------
  // Own history step so phone Back closes only the full-screen view and leaves the product open.
  // Zoom and pan are done here on the image (not the browser's page zoom), so closing always resets them.
  const zm = $("#zoom"), zImg = $("#zoomImg");
  const fine = matchMedia("(hover: hover) and (pointer: fine)");
  const ZMAX = 4, ZCLICK = 2.2;
  let zs = 1, ztx = 0, zty = 0;                       // scale and offset of the picture
  const zPts = new Map(); let zStart = null, zMoved = false, zLastTap = 0, zTouchAt = 0;
  const zHint = () => { $("#zHint").textContent = fine.matches ? (zs > 1 ? "Click to zoom out" : "Click to zoom in") : (zs > 1 ? "Drag to move · double-tap to reset" : "Pinch or double-tap to zoom"); };
  function zApply(anim) {
    zs = Math.min(ZMAX, Math.max(1, zs));
    const mx = zm.clientWidth * (zs - 1) / 2, my = zm.clientHeight * (zs - 1) / 2;
    ztx = Math.min(mx, Math.max(-mx, ztx)); zty = Math.min(my, Math.max(-my, zty));
    zImg.style.transition = anim ? "" : "none";
    zImg.style.transform = zs === 1 ? "" : `translate(${ztx}px, ${zty}px) scale(${zs})`;
    zm.classList.toggle("zin", zs > 1); zHint();
  }
  const zReset = anim => { zs = 1; ztx = zty = 0; zPts.clear(); zStart = null; zApply(anim); };
  // zoom to scale k keeping the screen point (x, y) under the finger / pointer
  function zAt(k, x, y, anim) {
    const r = zm.getBoundingClientRect(), cx = x - r.left - r.width / 2, cy = y - r.top - r.height / 2;
    k = Math.min(ZMAX, Math.max(1, k));
    ztx = cx - (cx - ztx) * (k / zs); zty = cy - (cy - zty) * (k / zs); zs = k; zApply(anim);
  }
  function zShow() {
    zReset(false);
    zImg.src = pics[gi].src; zImg.alt = $("#pdImg").alt;
    $("#zCount").textContent = `${gi + 1} / ${pics.length}`;
    $("#zPrev").hidden = $("#zNext").hidden = $("#zCount").hidden = pics.length < 2;
  }
  function openZoom(push = true) {
    if (zm.open || !pics.length || !pd.open) return;
    zm.showModal(); zShow();
    if (push) { try { history.pushState({ dlg: 1, zoom: 1 }, "", location.href); } catch {} track("picture_fullscreen", { product: cur && cur.slug, picture: gi + 1 }); }
  }
  $("#gFull").addEventListener("click", e => { e.stopPropagation(); swiped = false; openZoom(); });
  $("#pdImgWrap").addEventListener("click", e => {
    if (e.target.closest(".g-nav")) return;
    if (swiped) { swiped = false; return; }
    openZoom();
  });
  $("#zPrev").addEventListener("click", () => show(gi - 1));
  $("#zNext").addEventListener("click", () => show(gi + 1));
  zm.addEventListener("keydown", e => {
    if (e.key === "ArrowLeft") { show(gi - 1); e.preventDefault(); }
    if (e.key === "ArrowRight") { show(gi + 1); e.preventDefault(); }
  });
  // mouse: click toggles a close-up; moving the mouse moves the close-up so the point under the pointer stays in view
  const zFollow = e => { const r = zm.getBoundingClientRect(); ztx = (0.5 - (e.clientX - r.left) / r.width) * r.width * (zs - 1); zty = (0.5 - (e.clientY - r.top) / r.height) * r.height * (zs - 1); zApply(false); };
  zImg.addEventListener("click", e => { if ((e.pointerType && e.pointerType !== "mouse") || Date.now() - zTouchAt < 700) return; if (zs > 1) zReset(true); else { zs = ZCLICK; zFollow(e); zApply(true); } });
  zImg.addEventListener("mousemove", e => { if (zs > 1 && !zPts.size) zFollow(e); });
  // touch / pen: pinch to zoom, drag to move when zoomed, swipe to change picture when not, double-tap to toggle
  const zDist = () => { const [a, b] = [...zPts.values()]; return { d: Math.hypot(a.x - b.x, a.y - b.y) || 1, x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }; };
  zImg.addEventListener("pointerdown", e => {
    if (e.pointerType === "mouse") return;
    try { zImg.setPointerCapture(e.pointerId); } catch {}
    zPts.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (zPts.size === 1) { zStart = { x: e.clientX, y: e.clientY, tx: ztx, ty: zty }; zMoved = false; }
    else if (zPts.size === 2) { const g = zDist(); zStart = { d: g.d, s: zs }; zMoved = true; }
  });
  zImg.addEventListener("pointermove", e => {
    if (!zPts.has(e.pointerId)) return;
    zPts.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (zPts.size === 2 && zStart && zStart.d) { const g = zDist(); zAt(zStart.s * g.d / zStart.d, g.x, g.y, false); }
    else if (zPts.size === 1 && zStart && zStart.tx !== undefined) {
      const dx = e.clientX - zStart.x, dy = e.clientY - zStart.y;
      if (Math.abs(dx) + Math.abs(dy) > 8) zMoved = true;
      if (zs > 1) { ztx = zStart.tx + dx; zty = zStart.ty + dy; zApply(false); }
    }
  });
  const zEnd = e => {
    if (!zPts.has(e.pointerId)) return;
    zTouchAt = Date.now();
    const had = zPts.size; zPts.delete(e.pointerId);
    if (had === 2) {   // one finger left after a pinch: carry on as a drag from where it is
      const [q] = [...zPts.values()]; zStart = q ? { x: q.x, y: q.y, tx: ztx, ty: zty } : null; if (zs < 1.05) zReset(true); return;
    }
    if (e.type === "pointerup" && zStart && zStart.tx !== undefined) {
      const dx = e.clientX - zStart.x;
      if (zs === 1 && Math.abs(dx) > 40 && pics.length > 1) show(gi + (dx < 0 ? 1 : -1));
      else if (!zMoved) { const now = Date.now(); if (now - zLastTap < 320) { if (zs > 1) zReset(true); else zAt(2.5, e.clientX, e.clientY, true); zLastTap = 0; } else zLastTap = now; }
    }
    zStart = null;
  };
  zImg.addEventListener("pointerup", zEnd); zImg.addEventListener("pointercancel", zEnd); zImg.addEventListener("lostpointercapture", zEnd);
  addEventListener("resize", () => { if (zm.open) zApply(false); });

  // ---------- size guide (per item type; numbers come from config.js) ----------
  const GUIDE = {
    hoodie: { cols: [["chest", "Chest"], ["length", "Length"], ["sleeve", "Sleeve"]], how: ["Use a hoodie you own that fits the way you like. Lay it flat.",
      "Chest: armpit to armpit, then double it.", "Length: top of the shoulder next to the collar, straight down to the hem.", "Sleeve: center back of the collar to the end of the cuff."] },
    tee: { cols: [["chest", "Chest"], ["length", "Length"], ["sleeve", "Sleeve"]], how: ["Use a tee you own that fits the way you like. Lay it flat.",
      "Chest: armpit to armpit, then double it.", "Length: top of the shoulder next to the collar, straight down to the hem.", "Sleeve: shoulder seam to the end of the sleeve."] },
    underwear: { cols: [["waist", "Waist"], ["inseam", "Inseam"]], how: ["Measure around your waist where the waistband sits.",
      "Inseam: on boxers you own, crotch seam to the leg hem."] },
    socks: { cols: [["us_men", "US men's shoe"], ["us_women", "US women's shoe"]], how: ["Pick by your usual shoe size."] },
    sweatpants: { cols: [["waist", "Waist (relaxed)"], ["hip", "Hip"], ["inseam", "Inseam"]], how: ["Use sweatpants you own that fit the way you like. Lay them flat.",
      "Waist: edge to edge across the waistband, relaxed, then double it.", "Hip: edge to edge at the widest point, then double it.", "Inseam: crotch seam to the bottom of the cuff."] },
  };
  GUIDE["hoodie-basics"] = GUIDE.hoodie; GUIDE["tee-basics"] = GUIDE.tee;
  function sizeGuideFor(p) {
    const box = $("#sizeGuide"); box.replaceChildren();
    const key = p.chart || p.type, g = GUIDE[key], u = C.SIZE_UNITS || "in";
    $("#sgBtn").hidden = !g;
    if (!g) return;
    const rows = (key === "hoodie" ? C.SIZE_CHART : ((C.SIZE_CHARTS || {})[key])) || [];
    const filled = rows.some(r => g.cols.some(([k]) => r[k]));
    const unit = p.type === "socks" ? "" : ` (${u})`;
    const ftx = fitText(p); if (ftx) box.append(el("p", { class: "sg-fit", text: ftx }));
    if (C.FIT_FINDER === true && filled && g.cols.some(([k]) => k === "chest") && rows.some(r => parseFloat(r.chest) > 0)) box.append(fitFinder(p, rows, u));
    if (on("FIT_SILHOUETTE") && filled) { const fs = fitSilhouette(p, rows, u); if (fs) box.append(fs); }
    box.append(
      el("p", { class: "sg-title", text: "How to measure" }),
      el("ol", {}, ...g.how.map(t => el("li", { text: t }))),
      filled
        ? el("table", {}, el("thead", {}, el("tr", {}, ...["Size", ...g.cols.map(([, l]) => l + unit)].map(t => el("th", { text: t })))),
            el("tbody", {}, ...rows.map(r => el("tr", {}, ...[r.size, ...g.cols.map(([k]) => r[k] || "–")].map(t => el("td", { text: String(t) }))))))
        : el("p", { class: "sg-note", text: "Measurements coming soon." }),
      el("p", { class: "sg-note", text: "All sales are final, so please check before ordering." }));
  }
  $("#sgBtn").addEventListener("click", () => { const box = $("#sizeGuide"); box.hidden = !box.hidden; $("#sgBtn").setAttribute("aria-expanded", !box.hidden); });

  pd.addEventListener("close", () => { if (bySlug[location.hash.slice(1)]) history.replaceState(history.state, "", location.pathname + location.search); });
  $("#pdAdd").addEventListener("click", () => {
    if (!size) { $("#pdMsg").textContent = "Pick a size first."; return; }
    const n = clampQ($("#pdQty").value);
    const got = addToBag(cur.id, size, n);
    if (!got) return;
    $("#pdMsg").textContent = `Added ${got} × ${size}. `;
    $("#pdMsg").append(el("button", { class: "link", type: "button", text: "View list", onclick: () => { pd.close(); openBag(); } }));
    added([{ id: cur.id, size, n: got }], $("#pdImg"));
  });
  $("#pdShare").addEventListener("click", async () => {
    const url = location.origin + location.pathname + "#" + cur.slug;
    try { await navigator.clipboard.writeText(url); $("#pdMsg").textContent = "Link copied."; }
    catch { $("#pdMsg").textContent = url; }
  });
  let backNav = false;
  function fromHash() {
    if (backNav) return;   // Back just closed a pop-up: don't reopen a product from the older link
    const p = bySlug[decodeURIComponent(location.hash.slice(1))];
    if (p) openProduct(p, false);
  }
  window.addEventListener("hashchange", fromHash);

  // Phone Back button closes pop-ups instead of leaving the shop: opening one adds a history step; closing it any other way removes that step.
  let backClosing = false, skipPop = false, keepY = null;
  // the browser restores an old scroll position when we step history back; hold the page where it is instead
  const holdY = y => { const f = () => { if (Math.abs(scrollY - y) > 1) scrollTo({ top: y, behavior: "instant" }); }; f(); requestAnimationFrame(f); };
  const anyOpen = () => !!document.querySelector("dialog[open]");
  zm.addEventListener("close", () => {   // closed by ×, Esc or tap outside the picture: drop its history step
    zReset(false);
    if (!backClosing && history.state && history.state.zoom) { skipPop = true; keepY = scrollY; history.back(); }
  });
  document.querySelectorAll("dialog:not([data-nohist])").forEach(d => {
    const show = d.showModal.bind(d);
    // scrollRestoration is stored per history entry and used when returning TO it: set it on the page's entry before adding the pop-up step
    d.showModal = () => { if (!(history.state && history.state.dlg)) { try { history.scrollRestoration = "manual"; } catch {} history.pushState({ dlg: 1 }, "", location.href); } show(); };
    d.addEventListener("close", () => {
      if (backClosing) return;
      setTimeout(() => { if (!anyOpen() && history.state && history.state.dlg) { skipPop = true; keepY = scrollY; history.back(); } }, 0);
    });
  });
  if (history.state && history.state.zoom) history.back();   // reloaded while full screen was open: step off its leftover history entry
  window.addEventListener("popstate", () => {
    // Forward (or a stale entry after a reload) lands on the full-screen step while it is closed: reopen it over the product, else step past it
    if (history.state && history.state.zoom && !zm.open && !skipPop) { if (pd.open) openZoom(false); else history.back(); return; }
    if (zm.open && !skipPop) { backClosing = true; zm.close(); backClosing = false; return; }   // Back from full screen: product stays open
    if (skipPop || anyOpen()) { backNav = true; setTimeout(() => { backNav = false; }, 50); }   // only when Back is closing a pop-up, not for a new #product link
    setTimeout(() => { try { if (!(history.state && history.state.dlg)) history.scrollRestoration = "auto"; } catch {} }, 0);   // normal restore for real page visits
    if (skipPop) { skipPop = false; if (keepY != null) { holdY(keepY); keepY = null; } return; }
    const y = scrollY;
    if (anyOpen()) { requestAnimationFrame(() => holdY(y)); backClosing = true; document.querySelectorAll("dialog[open]").forEach(d => d.close()); backClosing = false; }
  });

  // close any dialog on backdrop click or close button
  document.querySelectorAll("dialog").forEach(d => {
    d.addEventListener("click", e => { if (e.target === d) d.close(); });
    d.querySelectorAll("[data-close]").forEach(b => b.addEventListener("click", () => d.close()));
  });

  // ---------- preorder list (saved in this browser) ----------
  const KEY = "preorder-list-v1";
  let bag = [];
  try { bag = JSON.parse(localStorage.getItem(KEY)) || []; } catch { bag = []; }
  bag = (Array.isArray(bag) ? bag : []).filter(i => i && byId[i.id] && byId[i.id].sizes.includes(i.size))
    .map(i => ({ id: i.id, size: i.size, qty: clampQ(i.qty) }));
  while (bag.reduce((s, i) => s + i.qty, 0) > MAXN) { const last = bag[bag.length - 1]; if (last.qty > 1) last.qty--; else bag.pop(); }
  function limitMsg(t) { const m = $("#pd").open ? $("#pdMsg") : $("#reqMsg"); m.textContent = t; }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(bag)); } catch {} updateCount(); };
  const updateCount = () => { $("#bagCount").textContent = bag.reduce((s, i) => s + i.qty, 0); coffinSync(); };
  const bagQty = () => bag.reduce((s, i) => s + i.qty, 0);
  function addToBag(id, sz, n, from) {
    const room = MAXN - bagQty();
    const hit0 = bag.find(i => i.id === id && i.size === sz);
    n = Math.min(n, room, MAXQ - (hit0 ? hit0.qty : 0));
    if (n <= 0) { limitMsg(hit0 && hit0.qty >= MAXQ ? `Limit is ${MAXQ} of the same item and size.` : `Limit is ${MAXN} items per order. Email us for bigger orders.`); return false; }
    track("added_to_list", { id, name: byId[id].name, size: sz, qty: n, from: from || "product", tier: byId[id].tier });
    const hit = bag.find(i => i.id === id && i.size === sz);
    if (hit) hit.qty = Math.min(MAXQ, hit.qty + n); else bag.push({ id, size: sz, qty: n });
    save(); coffinPuff(); return n;   // how many were added (for Undo)
  }
  const bagEl = $("#bag");
  function shipping(qty, subtotal) {
    if (!qty) return 0;
    const over = Number(C.FREE_SHIP_OVER) || 0, q = Number(C.FREE_SHIP_QTY) || 0;
    if ((over && subtotal >= over) || (q && qty >= q)) return 0;
    return Number(C.SHIPPING_FLAT) || 0;
  }
  function drawBag() {
    const box = $("#bagItems"); box.replaceChildren();
    if (!bag.length) box.append(el("p", { class: "note", text: VOICE ? "Your list is empty. So is everything, eventually. Open something, pick a size and add it." : "Your list is empty. Open something, pick a size and add it." }));
    bag.forEach((i, idx) => {
      const p = byId[i.id];
      box.append(el("div", { class: "bag-item" },
        el("div", { class: "tile" + (p.light ? " dark" : "") }, el("img", { src: p.img, alt: "" })),
        el("div", {}, el("h3", { text: p.name }), el("p", { text: `${lineLabel(p)} · ${p.color} · ${p.sizes.length === 1 ? i.size : "Size " + i.size} · ${money(p.price)}` }),
          (p.notes || []).some(n => /latex/i.test(n)) ? el("p", { class: "bag-warn", text: "Contains natural rubber latex" }) : null,
          el("button", { class: "link", type: "button", text: "Remove", onclick: () => { bag.splice(idx, 1); save(); drawBag(); } })),
        el("input", { type: "number", min: 1, max: MAXQ, value: i.qty, "aria-label": `Quantity for ${p.name}`,
          onchange: e => { const others = bagQty() - i.qty; i.qty = Math.min(clampQ(e.target.value), MAXN - others); save(); drawBag(); } })));
    });
    const sub0 = bag.reduce((s, i) => s + byId[i.id].price * i.qty, 0), qty = bag.reduce((s, i) => s + i.qty, 0);
    const disc = setDiscount(bag), sub = sub0 - disc;
    const ship = shipping(qty, sub), over = Number(C.FREE_SHIP_OVER) || 0, fq = Number(C.FREE_SHIP_QTY) || 0;
    const needD = over ? over - sub : 0, need = fq ? fq - qty : 0, hasRule = !!(over || fq);
    $("#bagTotal").replaceChildren(...(bag.length ? [
      ship && over && needD > 0 ? el("p", { class: "ship-nudge", text: `Add ${money(needD)} more for free shipping.` })
      : ship && fq && need > 0 ? el("p", { class: "ship-nudge", text: `Add ${need} more item${need > 1 ? "s" : ""} for free shipping.` })
      : hasRule && !ship ? el("p", { class: "ship-nudge ok", text: "You've got free shipping." }) : null,
      el("div", { class: "sum" }, el("span", { text: "Subtotal" }), el("span", { text: money(sub0) })),
      disc ? el("div", { class: "sum" }, el("span", { text: "Set discount" }), el("span", { text: "−" + money(disc) })) : null,
      el("div", { class: "sum" }, el("span", { text: "Shipping" }), el("span", { text: ship ? money(ship) : "Free" })),
      el("div", { class: "sum total" }, el("span", { text: "Estimated total" }), el("span", { text: money(sub + ship) })),
      el("p", { class: "note", text: "Plus tax where it applies." + (SHIP_WINDOW ? ` ${SHIP_WINDOW}.` : "") })].filter(Boolean) : []));
    $("#reqForm").hidden = !bag.length;
    const qn = bagQty();
    $("#orderFlag").hidden = qn < LARGE;
    $("#orderFlag").textContent = qn >= MAXN ? `That's the most per order (${MAXN}). For bigger orders, email ${C.CONTACT_EMAIL}.`
      : `Large order (${qn} items): we'll confirm by email before sending a payment link.`;
  }
  $("#bagNote").textContent = `No payment now. Send the list and we'll email a ship date and payment link. Or email ${C.CONTACT_EMAIL} directly.`;
  function openBag() { drawBag(); $("#reqMsg").textContent = ""; formOpenedAt = Date.now(); bagEl.showModal(); }
  $("#bagBtn").addEventListener("click", openBag);

  // ---------- preorder request: anti-spam, limits, order id, evidence for disputes ----------
  let formOpenedAt = 0;
  // What the buyer agrees to with the tick box (recorded with each request, with the terms date, as proof of agreement)
  const POLICY = `I agree to the Terms of Sale dated ${cfg("POLICY_UPDATED") || "(undated)"} (policies page), including the warranty disclaimer and limit of liability. All sales are final. Check the size chart before ordering. If we send the wrong item, or it arrives faulty, or it's lost or damaged in shipping, email us within 7 days and we'll fix it. Natural and Common prints look different: natural-dye prints are softer, less detailed and fade.`;
  function catalogStamp() {   // short fingerprint of prices so you can spot an edited order
    let h = 0; const s = P.map(p => p.id + ":" + p.price).join("|");
    for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0;
    return h.toString(36);
  }
  function orderId() {
    const d = new Date(), r = Math.random().toString(36).slice(2, 6).toUpperCase();
    return `PO-${d.getFullYear() % 100}${String(d.getMonth() + 1).padStart(2, "0")}${String(d.getDate()).padStart(2, "0")}-${r}`;
  }
  function rateOk() {   // max 3 requests per 10 minutes from this browser
    const now = Date.now(), win = 10 * 60 * 1000;
    let log = []; try { log = JSON.parse(localStorage.getItem("req-log")) || []; } catch {}
    log = log.filter(t => now - t < win);
    if (log.length >= 3) return false;
    log.push(now); try { localStorage.setItem("req-log", JSON.stringify(log)); } catch {}
    return true;
  }
  const emailOk = s => /^[^\s@]{1,64}@[^\s@]{1,190}\.[a-z]{2,24}$/i.test(String(s || "").trim());
  $("#reqForm").addEventListener("submit", e => {
    e.preventDefault();
    const f = new FormData(e.target), msg = $("#reqMsg"), btn = $("#reqBtn");
    if (btn.disabled) return;
    if (f.get("_gotcha")) { msg.textContent = "Sent."; return; }                       // bot filled the hidden field: pretend, send nothing
    if (Date.now() - formOpenedAt < 2500) { msg.textContent = "Please check your details, then send."; return; }  // instant submits are bots
    const name = String(f.get("name") || "").trim().slice(0, 80), email = String(f.get("email") || "").trim().slice(0, 120);
    const note = String(f.get("note") || "").trim().slice(0, 500);
    if (name.length < 2) { msg.textContent = "Please enter your name."; return; }
    if (!emailOk(email)) { msg.textContent = "Please enter a valid email."; return; }
    if (!f.get("agree")) { msg.textContent = "Please tick the box to agree to the Terms of Sale."; return; }
    if (!bag.length) return;
    if (!rateOk()) { msg.textContent = `Too many requests from this device. Try again in a few minutes or email ${C.CONTACT_EMAIL}.`; return; }
    const qty = bagQty(), sub0 = bag.reduce((s, i) => s + byId[i.id].price * i.qty, 0), disc = setDiscount(bag), sub = sub0 - disc, ship = shipping(qty, sub);
    const id = orderId(), large = qty >= LARGE;
    const tag = { id, email, lines: bag.map(i => ({ q: i.qty, p: byId[i.id], size: i.size })), sub0, disc, ship, total: sub + ship, at: new Date() };
    const items = bag.map(i => `${i.qty} x #${i.id} ${lineLabel(byId[i.id]).toUpperCase()}: ${byId[i.id].name} (${byId[i.id].color}, ${i.size}) @ ${money(byId[i.id].price)}`);
    const latex = bag.some(i => (byId[i.id].notes || []).some(n => /latex/i.test(n)));
    trackPurchase(bag.map(i => ({ id: i.id, name: byId[i.id].name, size: i.size, qty: i.qty })), sub, ship);
    btn.disabled = true;
    send({ type: "preorder", order_id: id, large_order: large ? "YES - verify before taking payment" : "no",
      name, email, note, items: items.join("\n"), item_count: qty,
      subtotal: money(sub0), set_discount: disc ? "-" + money(disc) : "none", shipping: money(ship), total: money(sub + ship), price_check: catalogStamp(),
      agreed_to: POLICY + (latex ? " I understand this order contains natural rubber latex (waistband elastic)." : ""), agreed_at: new Date().toISOString(), page: location.href.split("#")[0],
      _subject: `${large ? "[LARGE] " : ""}Preorder ${id} from ${name}` }, msg,
      () => { bag = []; save(); drawBag(); msg.textContent = `Sent. Your order number is ${id}. We'll email ${email} with a ship date and payment link.`; showToe(tag, false); });
    if (!safeUrl(C.FORM_ENDPOINT)) showToe(tag, true);   // email-app route: the request is handed to the email app now
    setTimeout(() => { btn.disabled = false; }, 4000);
  });

  // ---------- sending requests ----------
  async function send(data, msg, done) {
    const endpoint = safeUrl(C.FORM_ENDPOINT);
    if (endpoint) {
      msg.textContent = "Sending…";
      try {
        const r = await fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data) });
        if (!r.ok) throw new Error(r.status);
        msg.textContent = "Sent. We'll email you."; done && done();
      } catch { msg.textContent = `Couldn't send. Email ${C.CONTACT_EMAIL} instead.`; }
      return;
    }
    // no form service set up: open the visitor's email app with everything filled in
    const subject = data._subject || (data.type === "restock" ? `Restock alert: ${data.product} ${data.size}` : `Notify me: ${data.product}`);
    const body = Object.entries(data).filter(([k]) => k !== "type" && !k.startsWith("_")).map(([k, v]) => `${k}: ${v}`).join("\n");
    location.href = `mailto:${C.CONTACT_EMAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    msg.textContent = data.order_id
      ? `Your email app should open with order ${data.order_id}. Press Send there to finish. If it doesn't open, email ${C.CONTACT_EMAIL}.`
      : `Your email app should open. If not, email ${C.CONTACT_EMAIL}.`;
  }

  // ---------- save / wishlist (device only) ----------
  function toggleSave(p) {
    let ids = savedIds(); const on = !ids.includes(p.id);
    ids = on ? [p.id, ...ids].slice(0, 50) : ids.filter(x => x !== p.id);
    store.set("saved", ids);
    if (on) track("saved", { id: p.id, name: p.name });
    syncSave();
  }
  function syncSave() {
    const ids = savedIds();
    document.querySelectorAll(".save-heart").forEach(b => b.setAttribute("aria-pressed", String(ids.includes(Number(b.dataset.id)))));
    if (cur) { const on = ids.includes(cur.id); $("#pdSave").setAttribute("aria-pressed", String(on)); $("#pdSave").textContent = on ? "♥ Saved" : "♡ Save"; }
    $("#svBtn").hidden = !ids.length; $("#svCount").textContent = ids.length ? String(ids.length) : "";
  }
  $("#pdSave").addEventListener("click", () => cur && toggleSave(cur));
  let listKind = "recent";
  function drawList(kind) {
    listKind = kind;
    const saved = kind === "saved", shared = kind === "shared";
    $("#rvTitle").textContent = saved ? "Saved" : shared ? "Shared with you" : "Recently viewed";
    $("#tabSaved").setAttribute("aria-selected", String(saved)); $("#tabRecent").setAttribute("aria-selected", String(kind === "recent"));
    $("#tabShared").setAttribute("aria-selected", String(shared)); $("#tabShared").hidden = !SHARED.length;
    [$("#tabSaved"), $("#tabRecent"), $("#tabShared")].forEach(t => { t.tabIndex = t.getAttribute("aria-selected") === "true" ? 0 : -1; });
    $("#rvClear").textContent = saved ? "Clear saved" : "Clear history";
    const list = (saved ? savedIds() : shared ? SHARED : (store.get("recent") || [])).map(id => byId[id]).filter(Boolean);
    $("#rvClear").hidden = !list.length || shared;
    // share a saved list as a link; a shared list can be copied into your own saves (never overwritten automatically)
    $("#shareMsg").textContent = "";
    $("#rvShare").hidden = !SHARE_SAVED || !list.length || kind === "recent";
    $("#shareSaved").hidden = !saved; $("#saveShared").hidden = !shared;
    $("#rvList").replaceChildren(...(list.length ? list.map(p => el("div", { class: "rv-row" },
      el("button", { type: "button", class: "rv-item", onclick: () => { rv.close(); openProduct(p); } },
        el("div", { class: "tile" }, el("img", { src: p.img, alt: "" })),
        el("span", { class: "rv-name", text: p.name }), el("span", { class: "rv-price", text: `${p.typeLabel} · ${money(p.price)}` })),
      saved ? el("button", { type: "button", class: "link rv-x", "aria-label": `Remove ${p.name} from saved`, text: "Remove", onclick: () => { toggleSave(p); drawList("saved"); } }) : null))
      : [el("p", { class: "note", text: saved ? (VOICE ? "Nothing saved. Nothing lasts either. Tap the heart anyway." : "Nothing saved yet. Tap the heart on anything you like.") : shared ? "Nothing in this shared list exists anymore." : "Nothing yet. Items you open show up here." })]));
  }
  $("#tabSaved").addEventListener("click", () => drawList("saved"));
  $("#tabRecent").addEventListener("click", () => drawList("recent"));
  $("#tabShared").addEventListener("click", () => drawList("shared"));
  // tabs: arrow keys move between them (WAI-ARIA tabs pattern)
  $(".rv-tabs").addEventListener("keydown", e => {
    const tabs = [...document.querySelectorAll(".rv-tabs [role=tab]")].filter(t => !t.hidden), i = tabs.indexOf(document.activeElement);
    const k = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0; if (!k || i < 0) return;
    e.preventDefault(); const t = tabs[(i + k + tabs.length) % tabs.length]; t.focus(); t.click(); });
  $("#svBtn").addEventListener("click", () => { drawList("saved"); rv.showModal(); });

  // ---------- get the set: hoodie + sweatpants in the same design ----------
  const SET_PAIR = { hoodie: "sweatpants", sweatpants: "hoodie" };
  const setPick = {};
  function drawSet() {
    const box = $("#pdSet"), p = cur;
    const other = p && SET_PAIR[p.type] ? P.find(q => q.type === SET_PAIR[p.type] && q.tier === p.tier && designOf(q) === designOf(p)) : null;
    box.hidden = !other || !$("#notifyForm").hidden;
    if (box.hidden) return;
    const pair = p.type === "hoodie" ? [p, other] : [other, p];
    pair.forEach(q => { if (!setPick[q.id] || !q.sizes.includes(setPick[q.id])) setPick[q.id] = (q.id === p.id && size) || store.get("last-size-" + q.type) || (q.type === "hoodie" ? store.get("last-size") : null) || null; });
    if (size) setPick[p.id] = size;
    const total = pair.reduce((s, q) => s + q.price, 0);
    const rows = pair.map(q => el("div", { class: "set-row" },
      el("span", { class: "set-pic" }, el("img", { src: q.img, alt: "" })),
      el("div", { class: "set-info" },
        el("span", { class: "set-name", text: `${q.typeLabel} · ${money(q.price)}` }),
        el("div", { class: "set-sizes", role: "radiogroup", "aria-label": `${q.typeLabel} size` },
          ...q.sizes.map(sz => el("button", { type: "button", role: "radio", "aria-checked": String(setPick[q.id] === sz), class: soldOut(q, sz) ? "is-out" : "", text: sz,
            "aria-label": soldOut(q, sz) ? `${q.typeLabel} ${sz}, sold out` : `${q.typeLabel} ${sz}`,
            onclick: () => { setPick[q.id] = sz; drawSet(); } }))))));
    const btn = el("button", { type: "button", class: "btn wide set-add", text: SET_OFF ? `Add both · ${money(total - SET_OFF)} (save ${money(SET_OFF)})` : `Add both · ${money(total)}`,
      onclick: () => {
        const miss = pair.filter(q => !setPick[q.id]);
        if (miss.length) { $("#pdMsg").textContent = `Pick a size for the ${miss.map(q => q.typeLabel.toLowerCase()).join(" and ")}.`; return; }
        const out = pair.filter(q => soldOut(q, setPick[q.id]));
        if (out.length) { $("#pdMsg").textContent = `${out.map(q => `${q.typeLabel} ${setPick[q.id]}`).join(" and ")} is sold out. Pick another size.`; return; }
        const ok = pair.map(q => addToBag(q.id, setPick[q.id], 1, "set"));
        const done = pair.map((q, i) => ({ id: q.id, size: setPick[q.id], n: ok[i] })).filter(x => x.n);
        if (done.length) added(done, $("#pdSetBody img"));
        if (!ok.every(Boolean)) return;
        pair.forEach(q => store.set("last-size-" + q.type, setPick[q.id]));
        track("set_added", { design: designOf(p), hoodie: setPick[pair[0].id], sweatpants: setPick[pair[1].id] });
        $("#pdMsg").textContent = `Added the set: hoodie ${setPick[pair[0].id]} + sweatpants ${setPick[pair[1].id]}. `;
        $("#pdMsg").append(el("button", { class: "link", type: "button", text: "View list", onclick: () => { pd.close(); openBag(); } }));
      } });
    $("#pdSetBody").replaceChildren(el("p", { class: "set-note", text: SET_OFF ? `Hoodie + sweatpants in this design. ${money(SET_OFF)} off when both are in your order.` : "Hoodie + sweatpants in this design." }), ...rows, btn);
  }
  // set discount: one per hoodie + sweatpants pair of the same design in the list
  function setDiscount(items) {
    if (!SET_OFF) return 0;
    const by = {};
    items.forEach(i => { const q = byId[i.id]; if (!q || !SET_PAIR[q.type] || q.tier !== "natural") return; const d = by[designOf(q)] = by[designOf(q)] || { hoodie: 0, sweatpants: 0 }; d[q.type] += i.qty; });
    return Object.values(by).reduce((s, d) => s + Math.min(d.hoodie, d.sweatpants), 0) * SET_OFF;
  }

  // ---------- small drop-alert card (once; not again for 30 days; never after joining) ----------
  const dropCard = $("#dropCard"), DAY = 864e5;
  let opens = 0, dropShown = false;
  const dropState = () => store.get("drop-prompt") || {};
  function dropAllowed() { const s = dropState(); return C.DROP_PROMPT !== false && !s.joined && !(s.until > Date.now()) && !dropShown; }
  function showDrop() {
    if (!dropAllowed()) return;
    if (document.querySelector("dialog[open]")) { setTimeout(showDrop, 4000); return; }   // never on top of another pop-up
    dropShown = true; dropCard.hidden = false; track("drop_prompt_shown", {});
  }
  function hideDrop(days) { dropCard.hidden = true; store.set("drop-prompt", { ...dropState(), until: Date.now() + days * DAY }); }
  $("#dropCardX").addEventListener("click", () => hideDrop(30));
  document.addEventListener("keydown", e => { if (e.key === "Escape" && !dropCard.hidden) hideDrop(30); });
  $("#dropCardForm").addEventListener("submit", e => { e.preventDefault();
    const email = e.target.querySelector("input").value.trim();
    if (!emailOk(email)) { $("#dropCardMsg").textContent = "Please enter a valid email."; return; }
    store.set("drop-prompt", { ...dropState(), joined: true });
    track("drop_prompt_joined", {});
    send({ type: "notify", product: "Drop alerts", email }, $("#dropCardMsg"));
    setTimeout(() => { dropCard.hidden = true; }, 3500); });
  if (dropAllowed()) setTimeout(showDrop, 30000);
  const noteOpen = () => { opens++; if (opens === 2) showDrop(); };

  // ---------- About section (only when filled in config) ----------
  (() => {
    const A = C.ABOUT || {}, text = typeof A.text === "string" ? A.text.trim() : "";
    if (!text) return;
    $("#story").hidden = false;
    if (typeof A.title === "string" && A.title.trim()) $("#storyTitle").textContent = A.title.trim();
    $("#storyText").replaceWith(...text.split(/\n\s*\n/).map(t => el("p", { class: "story-text", text: t.trim() })));
    const ph = typeof A.photo === "string" ? A.photo.trim() : "";
    if (/^[\w\-./]+\.(jpe?g|png|webp|svg)$/i.test(ph) && !ph.startsWith("/") && !ph.includes("..")) { $("#storyPhoto").src = ph; $("#storyPhoto").hidden = false; }
    document.querySelectorAll("[data-story-link]").forEach(a => { a.hidden = false; });
  })();

  // ---------- footer: drop alerts + social links ----------
  $("#dropForm").addEventListener("submit", e => { e.preventDefault();
    store.set("drop-prompt", { ...(store.get("drop-prompt") || {}), joined: true });
    send({ type: "notify", product: "Drop alerts", email: e.target.querySelector("input").value }, $("#dropMsg")); });
  const soc = [["Instagram", safeUrl(C.INSTAGRAM)], ["TikTok", safeUrl(C.TIKTOK)]].filter(([, u]) => u);
  $("#social").append(...soc.map(([n, u]) => el("a", { href: u, rel: "noopener", text: n })));

  $("#heroShip").replaceChildren(...(TIERS.length > 1 ? [...TIERS.flatMap(t => [el("strong", { text: `${TIER[t]} from ${money(tierRange(t)[0])}` }), " · "])]
    : ONE ? [el("strong", { text: `Every ${LIVE[0].one} ${money(ONE)}` }), " · "] : EACH ? [el("strong", { text: "One price per item" }), " · "] : []), shipLine());
  const sf = document.querySelector("[data-ship-faq]");
  if (sf) sf.textContent = `${shipLine()}. ${SHIP_WINDOW ? SHIP_WINDOW + ". " : ""}Shipping is shown on each product and in your preorder list before you send anything. US only for now.`;
  // footer legal line: business name + address once set
  const legal = document.querySelector("[data-business]");
  if (legal) legal.textContent = [cfg("BUSINESS_NAME"), cfg("BUSINESS_ADDRESS")].filter(Boolean).join(" · ");


  // =====================================================================================================
  // FEATURES (2026-11-30): voice, add feedback, news strip, search suggestions, dig one up, scroll reveal,
  // shared saves, fit finder, honest drop countdown. Each can be switched off in config.js.
  // =====================================================================================================

  // ---------- "added" feedback: picture flies to the list button, count pulses, message with Undo ----------
  const toastEl = $("#toast"), toastText = $("#toastText"), toastActs = $("#toastActs");
  let toastT = 0, toastHold = false, lastAdd = null;
  function hideToast() { const had = toastEl.contains(document.activeElement); toastEl.classList.remove("show"); toastActs.hidden = true; toastText.textContent = ""; lastAdd = null;
    if (had) (pd.open ? $("#pdAdd") : $("#bagBtn")).focus({ preventScroll: true }); }
  function armToast() { clearTimeout(toastT); toastT = setTimeout(() => { if (toastHold) armToast(); else hideToast(); }, 7000); }
  toastEl.addEventListener("pointerenter", () => { toastHold = true; }); toastEl.addEventListener("pointerleave", () => { toastHold = false; });
  toastEl.addEventListener("focusin", () => { toastHold = true; }); toastEl.addEventListener("focusout", () => { toastHold = false; });
  function fly(img) {
    if (STILL || !img || !img.getBoundingClientRect || !img.currentSrc && !img.src) return;
    const a = img.getBoundingClientRect(), b = $("#bagBtn").getBoundingClientRect(); if (!a.width || !b.width) return;
    const sz = Math.min(140, a.width, a.height), x0 = a.left + (a.width - sz) / 2, y0 = a.top + (a.height - sz) / 2;
    const ghost = el("img", { src: img.currentSrc || img.src, alt: "", "aria-hidden": "true", class: "fly-ghost", style: `left:${x0}px;top:${y0}px;width:${sz}px;height:${sz}px` });
    (document.querySelector("dialog[open]") || document.body).append(ghost);
    const dx = b.left + b.width / 2 - (x0 + sz / 2), dy = b.top + b.height / 2 - (y0 + sz / 2);
    const an = ghost.animate([{ transform: "translate(0,0) scale(1)", opacity: 1 }, { transform: `translate(${dx * 0.5}px, ${dy * 0.5 - 60}px) scale(.55)`, opacity: .9, offset: .45 },
      { transform: `translate(${dx}px, ${dy}px) scale(.12)`, opacity: .2 }], { duration: 560, easing: "cubic-bezier(.45,.05,.55,.95)" });
    an.onfinish = an.oncancel = () => ghost.remove();
  }
  function added(entries, img) {
    const cnt = $("#bagCount");
    if (!on("ADD_FEEDBACK")) return;
    if (!STILL) { cnt.classList.remove("pulse"); void cnt.offsetWidth; cnt.classList.add("pulse"); }
    fly(img);
    lastAdd = entries.map(x => ({ ...x }));
    const what = entries.map(x => { const q = byId[x.id]; return q.sizes.length === 1 ? q.typeLabel.toLowerCase() : `${q.typeLabel.toLowerCase()}, ${x.size}`; }).join(" + ");
    const host = document.querySelector("dialog[open]") || document.body;
    if (toastEl.parentNode !== host) host.append(toastEl);   // a pop-up is in the top layer: the message must be inside it to show and be read out
    toastActs.hidden = false; toastEl.classList.add("show");
    toastText.textContent = "";
    requestAnimationFrame(() => { toastText.textContent = `${VOICE ? pickOne(["Bagged:", "Tagged and bagged:", "On the list:"]) : "Added:"} ${what} · ${bagQty()} on your list`; });
    armToast();
  }
  $("#toastUndo").addEventListener("click", () => {
    if (!lastAdd) return;
    lastAdd.forEach(x => { const i = bag.findIndex(b => b.id === x.id && b.size === x.size); if (i < 0) return; bag[i].qty -= x.n; if (bag[i].qty <= 0) bag.splice(i, 1); });
    track("add_undone", { items: lastAdd.map(x => x.id).join(",") });
    save(); if (bagEl.open) drawBag();
    lastAdd = null; toastActs.hidden = true; toastText.textContent = VOICE ? "Dug back out. Removed from your list." : "Removed from your list.";
    if (pd.open) { $("#pdMsg").textContent = ""; pd.querySelectorAll(".mini-add[disabled]").forEach(b => { b.disabled = false; b.textContent = "+ Add"; }); }
    (pd.open && !$("#pdAdd").hidden ? $("#pdAdd") : $("#bagBtn")).focus({ preventScroll: true });   // the Undo button goes away: keep focus somewhere sensible
    armToast();
  });
  $("#toastView").addEventListener("click", () => { hideToast(); if (pd.open) pd.close(); openBag(); });
  document.querySelectorAll("dialog").forEach(d => d.addEventListener("close", () => { if (toastEl.parentNode === d) { hideToast(); document.body.append(toastEl); } }));

  // ---------- news strip (real facts from config) with pause (WCAG 2.2.2); no auto-change under reduced motion ----------
  (function ticker() {
    const box = $("#ticker"); if (!box || C.TICKER_ON === false || !Array.isArray(C.TICKER)) return;
    const tokens = { ship_window: SHIP_WINDOW, free_ship_over: Number(C.FREE_SHIP_OVER) > 0 ? money(Number(C.FREE_SHIP_OVER)) : "", shipping: shipLine() };
    const lines = C.TICKER.filter(t => typeof t === "string").map(t => {
      let missing = false; const v = t.replace(/\{(\w+)\}/g, (m, k) => { const x = tokens[k]; if (!x) missing = true; return x || ""; });
      return missing ? "" : v.trim(); }).filter(Boolean).slice(0, 8);
    if (!lines.length) return;
    box.hidden = false;
    const line = $("#tkLine"), btn = $("#tkBtn");
    let i = 0, paused = false, hold = false;
    const showLine = () => { line.classList.remove("in"); void line.offsetWidth; line.textContent = lines[i]; line.classList.add("in"); };
    showLine();
    if (lines.length < 2) { btn.hidden = true; return; }
    if (STILL) {   // nothing changes on its own: the button steps to the next fact
      btn.textContent = "›"; btn.setAttribute("aria-label", "Next news line"); btn.removeAttribute("aria-pressed");
      btn.addEventListener("click", () => { i = (i + 1) % lines.length; showLine(); }); return;
    }
    btn.addEventListener("click", () => { paused = !paused; btn.setAttribute("aria-pressed", String(paused)); btn.textContent = paused ? "▶" : "❚❚";
      btn.setAttribute("aria-label", paused ? "Play news" : "Pause news"); });
    box.addEventListener("pointerenter", () => { hold = true; }); box.addEventListener("pointerleave", () => { hold = false; });
    box.addEventListener("focusin", () => { hold = true; }); box.addEventListener("focusout", () => { hold = false; });
    setInterval(() => { if (paused || hold || document.hidden) return; i = (i + 1) % lines.length; showLine(); }, 6000);
  })();

  // ---------- reviews: cycling quotes at the top (where the headline was) + panel with every review ----------
  const revs = $("#revs");
  let revFilter = "";   // product slug or "" = all
  function fmtDate(d) { try { return new Intl.DateTimeFormat(undefined, { month: "short", year: "numeric" }).format(new Date(d)); } catch { return ""; } }
  function revCard(r) {
    const p = r.product ? bySlug[r.product] : null;
    return el("article", { class: "rev-card" },
      el("p", { class: "rev-stars", role: "img", "aria-label": `${r.rating} out of 5 stars`, text: starText(r.rating) }),
      el("p", { class: "rev-body", text: r.text }),
      el("p", { class: "rev-meta" }, el("span", { class: "rev-name", text: r.name }),
        r.verified ? el("span", { class: "rev-ver", text: "Verified buyer" }) : null,
        r.gifted ? el("span", { class: "rev-ver", text: "Got this item free" }) : null,
        r.date ? el("span", { text: fmtDate(r.date) }) : null),
      p ? el("button", { type: "button", class: "link rev-prod", text: `${p.name} · ${p.typeLabel}`, onclick: () => { revs.close(); openProduct(p); } }) : null);
  }
  function drawRevs() {
    const list = revFilter ? REVS.filter(r => r.product && revDesign(r.product) === revDesign(revFilter)) : REVS;
    const avg = revAvg(list), n = list.length;
    const counts = [5, 4, 3, 2, 1].map(k => [k, list.filter(r => r.rating === k).length]);
    $("#revsSum").replaceChildren(!n ? el("p", { class: "note", text: "No reviews yet. Be the first once your order arrives." }) :
      el("div", { class: "revs-avg" }, el("strong", { text: avg.toFixed(1) }),
        el("span", { class: "rev-stars", role: "img", "aria-label": `Average ${avg.toFixed(1)} out of 5 stars`, text: starText(avg) }),
        el("span", { class: "note", text: `${n} review${n > 1 ? "s" : ""}` })),
      n ? el("ul", { class: "revs-dist", "aria-label": "Reviews by star rating" }, counts.map(([k, c]) => el("li", {},
        el("span", { text: `${k} ★` }), el("span", { class: "bar" }, el("i", { style: `width:${n ? (c / n) * 100 : 0}%` })), el("span", { text: String(c) })))) : "");
    const f = $("#revsFilter"); f.hidden = !revFilter;
    if (revFilter) f.replaceChildren(`Showing reviews for ${bySlug[revFilter].name.replace(/[.!?]+$/, "")}. `, el("button", { type: "button", class: "link", text: "Show all reviews", onclick: () => { revFilter = ""; drawRevs(); } }));
    const sort = $("#revsSort").value, by = { new: (a, b) => (Date.parse(b.date) || 0) - (Date.parse(a.date) || 0) || b.i - a.i, high: (a, b) => b.rating - a.rating || b.i - a.i, low: (a, b) => a.rating - b.rating || b.i - a.i }[sort];
    $("#revsList").replaceChildren(...[...list].sort(by).map(revCard));
  }
  $("#revsSort").addEventListener("change", drawRevs);
  function openRevs(slug = "") { revFilter = slug; $("#revsSort").value = "new"; drawRevs(); $("#revForm").hidden = true; $("#revWriteBtn").setAttribute("aria-expanded", "false"); $("#revMsg").textContent = ""; revs.showModal(); revs.scrollTop = 0; $("#revsTitle").focus?.(); track("reviews_opened", { filtered: !!slug, count: REVS.length }); }
  // write a review: goes to the owner like a preorder request; nothing is posted automatically
  (function reviewForm() {
    const btn = $("#revWriteBtn"), form = $("#revForm"); if (!btn) return;
    if (C.REVIEW_FORM === false) { btn.hidden = true; return; }
    const sel = $("#revProduct"); sel.append(el("option", { value: "", text: "Choose the item" }), ...P.map(p => el("option", { value: p.slug, text: `${p.name} · ${p.typeLabel}` })));
    let opened = 0;
    btn.addEventListener("click", () => { form.hidden = !form.hidden; btn.setAttribute("aria-expanded", String(!form.hidden)); if (!form.hidden) { opened = Date.now(); if (revFilter) sel.value = revFilter; form.querySelector("input[name=rating]").focus({ preventScroll: true }); form.scrollIntoView({ block: "start", behavior: STILL ? "auto" : "smooth" }); } });
    form.addEventListener("submit", e => {
      e.preventDefault(); const msg = $("#revMsg");
      const rating = Number((form.querySelector("input[name=rating]:checked") || {}).value || 0), text = $("#revBody").value.trim(), name = $("#revName").value.trim(), email = $("#revEmail").value.trim();
      if ($("#revTrap").value || Date.now() - opened < 2500) { msg.textContent = "Couldn't send. Try again in a moment."; return; }
      if (!rating) { msg.textContent = "Pick a star rating."; return; }
      if (text.length < 10) { msg.textContent = "Write a few words about it."; $("#revBody").focus(); return; }
      if (!name) { msg.textContent = "Add your first name."; $("#revName").focus(); return; }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { msg.textContent = "Add a valid email (it isn't shown)."; $("#revEmail").focus(); return; }
      if (!$("#revOk").checked) { msg.textContent = "Tick the box so we can post it."; return; }
      const last = store.get("review-sent") || 0; if (Date.now() - last < 10 * 60e3) { msg.textContent = "Thanks, we already got a review from this device. Try again later."; return; }
      store.set("review-sent", Date.now());
      send({ type: "review", rating, review: text, name, email, order_id: $("#revOrder").value.trim() || "not given", product: sel.value || "not given",
        consent: "Customer agreed: post first name and review on the site.", sent_at: new Date().toISOString(), _subject: `Review ${rating}/5 from ${name}` }, msg,
        () => { form.reset(); msg.textContent = "Thanks. We read every review and post it once we match it to an order."; });
      track("review_sent", { rating });
    });
  })();
  // the cycling quotes at the top
  (function revHero() {
    const box = $("#revHero"); if (!box) return;
    const show = REVS.filter(r => r.rating >= 4 && r.text.length <= 220).sort((a, b) => (Date.parse(b.date) || 0) - (Date.parse(a.date) || 0) || b.i - a.i).slice(0, 12);
    if (!show.length) return;   // no reviews yet: the brand name stays as the headline
    box.hidden = false; document.documentElement.classList.add("has-reviews");
    const avg = revAvg(REVS);
    $("#revAll").replaceChildren(el("span", { class: "rev-stars", "aria-hidden": "true", text: "★" }), ` ${avg.toFixed(1)} out of 5 · ${REVS.length} review${REVS.length > 1 ? "s" : ""} · Read all`);
    $("#revAll").addEventListener("click", () => openRevs());
    let i = 0, paused = false, hold = false;
    const slide = $("#revSlide");
    const paint = () => {
      const r = show[i], p = r.product ? bySlug[r.product] : null;
      $("#revStars").textContent = starText(r.rating); $("#revStars").setAttribute("aria-label", `${r.rating} out of 5 stars`);
      $("#revText").textContent = `“${r.text}”`;
      $("#revWho").textContent = [r.name, r.verified ? "verified buyer" : "", p ? (p.name.length <= 26 ? `${p.name.replace(/\.$/, "")} ${p.typeLabel.toLowerCase()}` : `${tierName(p)} ${(p.baseLabel || p.typeLabel).toLowerCase()}`) : ""].filter(Boolean).join(" · ");
      $("#revQuote").setAttribute("aria-label", `Review ${i + 1} of ${show.length}: ${r.rating} stars. ${r.text} ${r.name}. Open all reviews.`);
      slide.classList.remove("in"); void slide.offsetWidth; slide.classList.add("in");
    };
    paint();
    $("#revQuote").addEventListener("click", () => openRevs());
    const pb = $("#revPause");
    if (show.length < 2) { pb.hidden = true; return; }
    if (STILL) {   // reduced motion: nothing changes on its own; the button steps to the next review
      pb.textContent = "›"; pb.setAttribute("aria-label", "Next review"); pb.removeAttribute("aria-pressed");
      pb.addEventListener("click", () => { i = (i + 1) % show.length; paint(); }); return;
    }
    pb.addEventListener("click", () => { paused = !paused; pb.setAttribute("aria-pressed", String(paused)); pb.textContent = paused ? "▶" : "❚❚"; pb.setAttribute("aria-label", paused ? "Play reviews" : "Pause reviews"); });
    box.addEventListener("pointerenter", () => { hold = true; }); box.addEventListener("pointerleave", () => { hold = false; });
    box.addEventListener("focusin", () => { hold = true; }); box.addEventListener("focusout", () => { hold = false; });
    // swipe to the next / previous review on phones
    let sx = null; slide.addEventListener("pointerdown", e => { sx = e.clientX; }); slide.addEventListener("pointerup", e => { if (sx == null) return; const dx = e.clientX - sx; sx = null;
      if (Math.abs(dx) > 40) { i = (i + (dx < 0 ? 1 : show.length - 1)) % show.length; paint(); } });
    setInterval(() => { if (paused || hold || document.hidden || anyOpen()) return; i = (i + 1) % show.length; paint(); }, 7000);
  })();

  // ---------- honest drop countdown: a real future date from config, gone once it passes, never resets ----------
  (function countdown() {
    const box = $("#dropCount"), when = Date.parse(cfg("NEXT_DROP"));
    if (!box || !(when > Date.now())) return;
    const label = cfg("NEXT_DROP_LABEL") || "Next drop";
    const date = new Intl.DateTimeFormat(undefined, { weekday: "short", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" }).format(new Date(when));
    function tick() {
      const ms = when - Date.now(); if (ms <= 0) { box.hidden = true; return; }
      const d = Math.floor(ms / 864e5), h = Math.floor(ms / 36e5) % 24, m = Math.floor(ms / 6e4) % 60;
      box.textContent = `${label}: ${date} · in ${d ? `${d} day${d > 1 ? "s" : ""} ${h} h` : h ? `${h} h ${m} min` : `${m} min`}`;
      box.hidden = false; setTimeout(tick, 60000 - (Date.now() % 60000) + 50);
    }
    tick();
  })();

  // ---------- search suggestions as you type (combobox + listbox, up to 6 with pictures) ----------
  (function suggest() {
    const box = $("#sugList"); if (!box || C.SEARCH_SUGGEST === false) return;
    const inp = fSearch; let act = -1, found = [], tmr = 0, quiet = false;
    inp.setAttribute("role", "combobox"); inp.setAttribute("aria-autocomplete", "list"); inp.setAttribute("aria-controls", "sugList"); inp.setAttribute("aria-expanded", "false");
    function close() { box.hidden = true; inp.setAttribute("aria-expanded", "false"); inp.removeAttribute("aria-activedescendant"); act = -1; }
    function mark(k) {
      act = k; box.querySelectorAll("[role=option]").forEach((o, j) => o.setAttribute("aria-selected", String(j === k)));
      if (k >= 0) { inp.setAttribute("aria-activedescendant", "sug-" + k); box.children[k].scrollIntoView({ block: "nearest" }); } else inp.removeAttribute("aria-activedescendant");
    }
    function draw() {
      const words = searchWords(inp.value);
      if (!inp.value.trim() || !words.length || document.activeElement !== inp) return close();
      found = mixTypes(P.filter(p => words.every(w => haystack(p).includes(w))).sort((a, b) => (a.featured || 999) - (b.featured || 999) || a.id - b.id)).slice(0, 6);
      if (!found.length) return close();
      box.replaceChildren(...found.map((p, k) => el("li", { role: "option", id: "sug-" + k, "aria-selected": "false", class: "sug",
          onpointerdown: e => e.preventDefault(), onclick: () => pick(k) },
        el("span", { class: "sug-pic" }, el("img", { src: p.img, alt: "", width: 44, height: 44 })),
        el("span", { class: "sug-name", text: p.name }),
        el("span", { class: "sug-meta", text: `${p.color} · ${lineLabel(p)} · ${money(p.price)}` }))));
      box.hidden = false; inp.setAttribute("aria-expanded", "true"); mark(-1);
    }
    function pick(k) {
      const p = found[k]; if (!p) return;
      track("search_preview_click", { q: inp.value.trim(), id: p.id, rank: k + 1 });
      close(); quiet = true; openProduct(p);   // focus comes back here when the pop-up closes: don't reopen the list then
    }
    inp.addEventListener("input", () => { clearTimeout(tmr); tmr = setTimeout(draw, 90); });
    inp.addEventListener("focus", () => { if (quiet) { quiet = false; return; } if (inp.value.trim()) draw(); });
    inp.addEventListener("pointerdown", () => { quiet = false; });
    inp.addEventListener("blur", () => setTimeout(close, 120));
    inp.addEventListener("keydown", e => {
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        if (box.hidden) { draw(); if (box.hidden) return; }
        e.preventDefault(); const n = found.length; mark(e.key === "ArrowDown" ? (act + 1) % n : (act - 1 + n) % n);
      } else if (e.key === "Enter") {
        if (!box.hidden && act >= 0) { e.preventDefault(); pick(act); } else close();
      } else if (e.key === "Escape" && !box.hidden) { e.preventDefault(); close(); }
    });
  })();

  // ---------- dig one up: a random product (never the same twice in a row) ----------
  (function dig() {
    const b = $("#digBtn"); if (!b || C.DIG_BUTTON === false || P.length < 2) return;
    b.hidden = false; let lastDug = null, busy = false;
    b.setAttribute("aria-label", "Dig one up: open a random product");
    b.addEventListener("click", () => {
      if (busy) return;
      const pool = P.filter(p => p.id !== lastDug && (!cur || !pd.open || p.id !== cur.id)), q = pickOne(pool.length ? pool : P);
      lastDug = q.id; track("random_design", { id: q.id });
      if (STILL) { openProduct(q); return; }
      busy = true; b.classList.add("digging");
      setTimeout(() => { b.classList.remove("digging"); busy = false; openProduct(q); }, 650);
    });
  })();

  // ---------- scroll reveal + filter fade (CSS does the work; off under reduced motion) ----------
  if (MOTION) document.documentElement.classList.add("fx");

  // ---------- share a saved list / open one that was shared ----------
  $("#shareSaved").addEventListener("click", async () => {
    const ids = savedIds(); if (!ids.length) return;
    const url = location.href.split(/[?#]/)[0] + "?saved=" + ids.map(id => byId[id].slug).join(",");
    const msg = $("#shareMsg"); let method = "shown";
    try {
      if (navigator.share) { await navigator.share({ title: `${C.BRAND}: saved`, text: VOICE ? "Things I'd be buried in." : "My saved list", url }); method = "share"; msg.textContent = "Shared."; }
      else { await navigator.clipboard.writeText(url); method = "copy"; msg.textContent = "Link copied. Anyone with it sees this list; their own saves stay theirs."; }
    } catch (e) {
      if (e && e.name === "AbortError") return;
      msg.replaceChildren("Copy this link: ", el("span", { class: "share-url", text: url }));
    }
    track("saves_shared", { count: ids.length, method });
  });
  $("#saveShared").addEventListener("click", () => {
    const mine = savedIds(), add = SHARED.filter(id => !mine.includes(id));
    store.set("saved", [...add, ...mine].slice(0, 50)); syncSave();
    $("#shareMsg").textContent = add.length ? `Saved ${add.length} to your list.` : "They're all in your saves already.";
    track("shared_saves_kept", { count: add.length });
  });

  // ---------- fit finder: height + weight + fit → a suggested size (only when the chart has real chest numbers) ----------
  function fitFinder(p, rows, unit) {
    const cm = unit === "cm", out = el("p", { class: "ff-out", role: "status" });
    const h = el("input", { type: "number", inputmode: "decimal", min: cm ? 120 : 48, max: cm ? 230 : 90, required: true, id: "ffH" });
    const w = el("input", { type: "number", inputmode: "decimal", min: cm ? 35 : 80, max: cm ? 250 : 550, required: true, id: "ffW" });
    const fits = [["closer", "Closer"], ["regular", "Regular"], ["relaxed", "Roomy"]];
    const form = el("form", { class: "ff", "aria-labelledby": "ffTitle" },
      el("p", { class: "sg-title", id: "ffTitle", text: "Find my size" }),
      el("div", { class: "ff-row" },
        el("label", { for: "ffH", text: cm ? "Height (cm)" : "Height (inches)" }), h,
        el("label", { for: "ffW", text: cm ? "Weight (kg)" : "Weight (lb)" }), w),
      el("fieldset", { class: "ff-fit" }, el("legend", { text: "How do you like it to fit?" }),
        ...fits.map(([v, l], k) => el("label", {}, el("input", { type: "radio", name: "ffFit", value: v, checked: k === 1 ? "" : null }), " " + l))),
      el("button", { type: "submit", class: "btn", text: "Suggest a size" }), out);
    form.addEventListener("submit", e => {
      e.preventDefault();
      let hi = parseFloat(h.value), wi = parseFloat(w.value); if (!(hi > 0 && wi > 0)) { out.textContent = "Enter your height and weight."; return; }
      if (cm) { hi /= 2.54; wi *= 2.2046; }
      const body = 0.36 * hi + 0.068 * wi + 3;                     // rough chest estimate (inches) from height + weight
      const pref = (form.querySelector("input[name=ffFit]:checked") || {}).value || "regular", ease = { closer: 2, regular: 4, relaxed: 7 }[pref];
      const want = body + ease;
      const chest = r => { let c = parseFloat(r.chest); if (cm) c /= 2.54; return c > 0 && c < 32 ? c * 2 : c; };   // flat width → around
      const ok = rows.filter(r => chest(r) > 0 && p.sizes.includes(r.size));
      const pickR = ok.find(r => chest(r) >= want) || ok[ok.length - 1];
      if (!pickR) { out.textContent = "No measurements for this item yet."; return; }
      const f = n => cm ? `${Math.round(n * 2.54)} cm` : `${Math.round(n)} in`;
      out.replaceChildren(el("strong", { text: `Suggested: ${pickR.size}. ` }),
        `Your chest is probably about ${f(body)}; with a ${pref === "relaxed" ? "roomy" : pref} fit you want about ${f(want)}, and ${pickR.size} measures ${f(chest(pickR))} around. `,
        chest(pickR) < want ? "That's the biggest size, so it may fit closer than you like. " : "",
        "It's an estimate: compare with something you own. ",
        el("button", { type: "button", class: "link", text: `Pick ${pickR.size}`, onclick: () => { pickSize(pickR.size, false); track("fit_finder_used", { id: p.id, size: pickR.size, fit: pref }); } }));
    });
    return form;
  }

  // footer voice line
  if (VOICE) { $("#footVoice").textContent = "Everything ends. The stitching shouldn't."; $("#footVoice").hidden = false; }


  // =====================================================================================================
  // STANDOUT (2026-11-30): easter eggs, mascot, coffin list icon, night shift, epitaph maker, toe-tag receipt,
  // field-to-grave story, fit silhouette. Each can be switched off in config.js (missing = on).
  // =====================================================================================================
  const EGGS = on("EASTER_EGGS"), COFFIN = on("COFFIN_ICON");
  const say = t => { const n = $("#eggSay"); if (!n) return; n.textContent = ""; setTimeout(() => { n.textContent = t; }, 60); setTimeout(() => { if (n.textContent === t) n.textContent = ""; }, 6000); };
  const SVG = (tag, attrs = {}) => { const n = document.createElementNS(SVGNS, tag); for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v); return n; };
  const dlP = window.claude && window.claude.use ? window.claude.use("downloads").catch(() => null) : Promise.resolve(null);
  async function saveBlob(blob, name) {   // artifact viewer: its downloads capability; a normal website: a plain download link
    const dl = await dlP;
    if (dl) { try { await dl.save({ filename: name, data: blob }); return true; } catch (e) { if (e && e.code === "declined") return false; throw e; } }
    const a = el("a", { href: URL.createObjectURL(blob), download: name }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    return true;
  }
  const canvasBlob = c => new Promise((res, rej) => c.toBlob(b => b ? res(b) : rej(new Error("png")), "image/png"));

  // ---------- 1. easter eggs: ↑↑↓↓←→←→BA or a 1-second hold on the logo → a skeleton strolls along the bottom ----------
  function graveArt() {
    const s = SVG("svg", { viewBox: "0 0 120 70", class: "grave-art", "aria-hidden": "true", focusable: "false" });
    s.innerHTML = '<g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 62h108"/><path d="M42 62V26a18 18 0 0 1 36 0v36"/><path d="M52 32h16M60 25v18" opacity=".7"/><path d="M28 62c6-9 16-12 32-12s26 3 32 12" opacity=".55"/><path d="M18 62c0-4 1-7 3-8M100 62c0-3 2-6 4-7M86 62c0-3-1-5-3-6" opacity=".6"/></g>';
    return s;
  }
  (function eggs() {
    const egg = $("#egg"); if (!EGGS || !egg) return;
    let walking = false;
    function stroll(how) {
      if (walking || document.querySelector("dialog[open]")) return;
      walking = true; egg.hidden = false; track("easter_egg", { how });
      say("A skeleton strolls along the bottom of the page.");
      const done = () => { egg.hidden = true; egg.classList.remove("walking"); walking = false; };
      if (STILL || !egg.animate) {   // reduced motion: it just appears for a moment and fades
        egg.classList.add("still"); setTimeout(() => { egg.classList.remove("still"); done(); }, 2600); return;
      }
      egg.classList.add("walking");
      const ltr = Math.random() < 0.5, w = innerWidth + 140;
      egg.style.transform = ltr ? "" : "scaleX(-1)";
      const an = egg.animate([{ translate: `${ltr ? -90 : w}px 0` }, { translate: `${ltr ? w : -90}px 0` }], { duration: 4200, easing: "linear" });
      an.onfinish = an.oncancel = done;
    }
    const CODE = ["ArrowUp", "ArrowUp", "ArrowDown", "ArrowDown", "ArrowLeft", "ArrowRight", "ArrowLeft", "ArrowRight", "b", "a"];
    let k = 0;
    document.addEventListener("keydown", e => {
      const t = e.target; if (t && (/INPUT|TEXTAREA|SELECT/.test(t.tagName) || t.isContentEditable)) { k = 0; return; }
      const key = e.key.length === 1 ? e.key.toLowerCase() : e.key;
      k = key === CODE[k] ? k + 1 : key === CODE[0] ? 1 : 0;
      if (k === CODE.length) { k = 0; stroll("code"); }
    });
    document.querySelectorAll(".brand").forEach(b => {
      let tm = 0, fired = false;
      const stop = () => clearTimeout(tm);
      b.addEventListener("pointerdown", e => { if (e.button > 0) return; fired = false; stop(); tm = setTimeout(() => { fired = true; stroll("logo"); }, 1000); });
      ["pointerup", "pointerleave", "pointercancel"].forEach(ev => b.addEventListener(ev, stop));
      b.addEventListener("click", e => { if (fired) { e.preventDefault(); fired = false; } });
      b.addEventListener("contextmenu", e => { if (fired) e.preventDefault(); });
    });
  })();

  // ---------- 2. mascot: a cotton skeleton asleep in the bottom-left corner; wakes on hover, tap or focus ----------
  (function mascot() {
    const M = $("#mascot"), btn = $("#mBtn"), bub = $("#mBubble"); if (!M || !on("MASCOT")) return;
    if ((store.get("mascot-hush") || 0) > Date.now()) return;
    M.hidden = false;
    if (!VOICE) $("#mHi").textContent = "Need help?";
    let awake = false, wokeAt = 0, leaveT = 0, gone = false;
    function wake(v) {
      awake = v; if (v) wokeAt = Date.now();
      M.classList.toggle("awake", v); bub.hidden = !v; btn.setAttribute("aria-expanded", String(v));
      btn.setAttribute("aria-label", v ? "Shop helper (awake). Close help" : "Shop helper (asleep). Open for help");
    }
    btn.addEventListener("click", () => { if (awake && Date.now() - wokeAt < 450) return; wake(!awake); });   // just woken by hover/focus: a click keeps it open
    M.addEventListener("pointerenter", e => { if (e.pointerType !== "mouse") return; clearTimeout(leaveT); if (!awake) wake(true); });
    M.addEventListener("pointerleave", e => { if (e.pointerType !== "mouse") return; leaveT = setTimeout(() => { if (!M.contains(document.activeElement)) wake(false); }, 700); });
    btn.addEventListener("focus", () => { if (btn.matches(":focus-visible") && !awake) wake(true); });
    M.addEventListener("focusout", e => { if (!M.contains(e.relatedTarget)) setTimeout(() => { if (!M.contains(document.activeElement) && !M.matches(":hover")) wake(false); }, 0); });
    M.addEventListener("keydown", e => { if (e.key === "Escape" && awake) { e.stopPropagation(); wake(false); btn.focus(); } });
    bub.addEventListener("click", e => {
      const b = e.target.closest("[data-m]"); if (!b) return;
      const act = b.dataset.m; track("mascot_action", { action: act }); wake(false);
      if (act === "size") sizeHelp();
      else if (act === "dig") { const d = $("#digBtn"); if (d && !d.hidden) d.click(); else openProduct(pickOne(P)); }
      else if (act === "hush") { store.set("mascot-hush", Date.now() + 7 * DAY); M.hidden = true; say("The helper is hidden for 7 days."); $("#bagBtn").focus(); }
    });
    // "Need a size?": the last thing you looked at (or the first featured item) with its size guide open
    function sizeHelp() {
      const hasGuide = q => q && q.sizes.length > 1;
      const recent = (store.get("recent") || []).map(id => byId[id]).find(hasGuide);
      const p = recent || P.filter(q => q.featured).sort((a, b) => a.featured - b.featured).find(hasGuide) || P.find(hasGuide);
      if (!p) return;
      openProduct(p);
      const sg = $("#sgBtn"); if (sg.hidden) return;
      if ($("#sizeGuide").hidden) sg.click();
      sg.focus({ preventScroll: true });
      requestAnimationFrame(() => (($("#sizeGuide .fsil") || $("#sizeGuide"))).scrollIntoView({ block: "nearest" }));
    }
    // out of the way: never under or over a pop-up, the drop-alert card, the "added" message or the footer (988 line)
    let footIn = false, epiIn = false, typing = false, over = false;
    const sync = () => {
      const off = footIn || epiIn || typing || over || !!document.querySelector("dialog[open]") || !$("#dropCard").hidden || toastEl.classList.contains("show");
      if (off === gone) return; gone = off; M.classList.toggle("m-off", off); if (off && awake) wake(false);
      M.inert = off;
    };
    const mo = new MutationObserver(sync);
    document.querySelectorAll("dialog").forEach(d => mo.observe(d, { attributes: true, attributeFilter: ["open"] }));
    mo.observe($("#dropCard"), { attributes: true, attributeFilter: ["hidden"] });
    mo.observe(toastEl, { attributes: true, attributeFilter: ["class"] });
    if ("IntersectionObserver" in window) {
      const seen = new Map(), io = new IntersectionObserver(es => { es.forEach(x => seen.set(x.target, x.isIntersecting));
        footIn = !!seen.get($(".foot")); epiIn = !!seen.get($("#epitaph")); sync(); });
      io.observe($(".foot")); io.observe($("#epitaph"));   // the epitaph form has fields at the left edge
    }
    // never sit on top of a control (filter buttons, links, fields): checked while scrolling; big product cards don't count
    const CTRL = "a[href], button, input, select, textarea, summary, [role=radio], [role=tab]", BIG = ".card, .ring-card, .card-cell";
    let chkT = 0;
    const underCheck = () => {
      chkT = 0; const r = btn.getBoundingClientRect(); if (!r.width && !gone) return;
      const pts = [[r.left + 8, r.top + r.height / 2], [r.left + r.width / 2, r.top + 6], [r.right - 8, r.top + r.height / 2], [r.left + r.width / 2, r.bottom - 6]];
      const hit = pts.some(([px, py]) => document.elementsFromPoint(px, py).some(n => !M.contains(n) && n.closest(CTRL) && !n.closest(BIG) && !n.closest("#toTop")));
      if (hit !== over) { over = hit; sync(); }
    };
    window.addEventListener("scroll", () => { if (!chkT) chkT = setTimeout(underCheck, 120); }, { passive: true });
    window.addEventListener("resize", () => { if (!chkT) chkT = setTimeout(underCheck, 120); });
    // typing anywhere (search, forms): the phone keyboard is up, get out of the way
    document.addEventListener("focusin", e => { typing = /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) && !/radio|checkbox|range/.test(e.target.type || ""); sync(); });
    document.addEventListener("focusout", () => { setTimeout(() => { const a = document.activeElement; typing = !!a && /INPUT|TEXTAREA|SELECT/.test(a.tagName) && !/radio|checkbox|range/.test(a.type || ""); sync(); }, 0); });
    sync(); [400, 1500].forEach(t => setTimeout(underCheck, t)); window.addEventListener("load", () => setTimeout(underCheck, 50));
  })();

  // ---------- 3. coffin list icon: fills up to the order maximum; dirt puff on add ----------
  function coffinSync() {
    const q = bagQty(), b = $("#bagBtn"); if (!b) return;
    b.setAttribute("aria-label", `Preorder list, ${q} item${q === 1 ? "" : "s"}`);
    const c = $("#coffin"); if (!c) return;
    c.toggleAttribute("hidden", !COFFIN); if (!COFFIN) return;   // an <svg>: .hidden is not a property here
    c.style.setProperty("--f", Math.min(1, q / MAXN).toFixed(3)); c.classList.toggle("full", q >= MAXN);
  }
  let puffT = 0;
  function coffinPuff() {
    if (!COFFIN || STILL) return;
    const pf = $("#puff"); if (!pf) return;
    clearTimeout(puffT);
    puffT = setTimeout(() => { pf.classList.remove("go"); void pf.offsetWidth; pf.classList.add("go"); setTimeout(() => pf.classList.remove("go"), 700); }, on("ADD_FEEDBACK") ? 520 : 0);   // lands with the flying picture
  }

  // ---------- 4. night shift: visitor's local time. 00–05 darker smoke + thin moon + kicker line; 05–07 faint warm tint ----------
  (function nightShift() {
    if (!on("NIGHT_SHIFT")) return;
    const k = $("[data-kicker]"), dayText = k ? k.textContent : "", line = cfg("NIGHT_SHIFT_LINE") || "Still up? Same.";
    let cur = "";
    function apply() {
      const h = new Date().getHours(), m = h < 5 ? "night" : h < 7 ? "dawn" : "day";
      if (m === cur) return; cur = m;
      document.documentElement.classList.toggle("night", m === "night"); document.documentElement.classList.toggle("dawn", m === "dawn");
      if (window.fogMode) window.fogMode(m);
      $("#nightMoon").toggleAttribute("hidden", m !== "night");
      if (k) k.textContent = m === "night" ? line : dayText;
    }
    apply(); setInterval(apply, 5 * 60 * 1000);
  })();

  // ---------- 5. epitaph maker: a headstone picture made on the device. Nothing typed is stored or sent ----------
  // Lines that stay off the stone: suicide and self-harm, method words, a wish to die, violence, slurs (slurs kept ROT13 so the file stays clean)
  const BLOCK = ["suicide", "suicidal", "sewer slide", "self harm", "selfharm", "harm myself", "hurt myself", "cut myself", "cutting myself", "slit", "cut my wrist", "cut my wrists", "slit my wrists",
    "overdose", "overdosed", "pills", "noose", "rope", "hang myself", "hanged myself", "hanging myself", "jump off", "jumped off", "jump in front", "shoot myself", "shot myself",
    "gun to my head", "blow my brains", "kill myself", "killed myself", "killing myself", "kms", "kys", "kill yourself", "end myself", "end it all", "end my life", "ended my life",
    "take my life", "take my own life", "took my own life", "unalive", "die by", "want to die", "wanna die", "wish i was dead", "wish i were dead", "wish i was never born",
    "want to be dead", "rather be dead", "better off dead", "ready to die", "let me die", "dont want to live", "do not want to live", "dont wanna live", "no reason to live",
    "nothing to live for", "tired of living", "tired of being alive", "done with life", "cant go on", "want it to end", "want out", "kill me", "end me",
    "kill you", "kill them", "kill him", "kill her", "murder", "shoot up", "school shooting", "bomb"];
  const SLURS = "avttre avttn snttbg snt qlxr genaal ergneq fcvp puvax xvxr jrgonpx tbbx pbba enturnq gbjryurnq ornare cnxv furznyr".split(" ")
    .map(w => w.replace(/[a-z]/g, c => String.fromCharCode((c.charCodeAt(0) - 84) % 26 + 97)));
  const LEET = { 0: "o", 1: "i", 3: "e", 4: "a", 5: "s", 7: "t", 8: "b", "@": "a", "$": "s", "!": "i", "|": "l" };
  const norm = t => String(t).toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "").replace(/['’`]/g, "")
    .replace(/[0134578@$!|]/g, c => LEET[c]).replace(/[^a-z]+/g, " ").trim();
  const squash = t => t.replace(/([a-z])\1+/g, "$1");
  const PATS = [...BLOCK, ...SLURS].map(w => squash(norm(w)));
  function blocked(...parts) {
    const t = squash(norm(parts.join(" "))), spaced = ` ${t} `, compact = t.replace(/ /g, "");
    return PATS.some(w => spaced.includes(` ${w} `) || (w.replace(/ /g, "").length >= 6 && compact.includes(w.replace(/ /g, ""))));
  }
  function wrapLines(x, text, maxW, maxLines, noBal) {
    const out = []; let line = "";
    for (const w of text.split(/\s+/).filter(Boolean)) { const t = line ? line + " " + w : w; if (x.measureText(t).width > maxW && line) { out.push(line); line = w; } else line = t; }
    if (line) out.push(line);
    if (out.length > maxLines) return null;
    if (out.length > 1 && !noBal) {   // balance: the narrowest width that keeps the same number of lines (no lonely last word)
      let w = maxW, best = out;
      while (w > maxW * 0.5) { w -= 12; const t = wrapLines(x, text, w, out.length, true); if (!t) break; best = t; }
      return best;
    }
    return out;
  }
  function fitFont(x, font, size, text, maxW, min) { let s = size; do { x.font = font.replace("{s}", s); if (x.measureText(text).width <= maxW) break; s -= 4; } while (s > min); return s; }
  function stonePath(x, style, cx, top, w, h) {
    const l = cx - w / 2, r = cx + w / 2, b = top + h;
    x.beginPath();
    if (style === "gothic") { x.moveTo(l, b); x.lineTo(l, top + w * 0.42); x.quadraticCurveTo(l, top + w * 0.12, cx, top); x.quadraticCurveTo(r, top + w * 0.12, r, top + w * 0.42); x.lineTo(r, b); }
    else if (style === "slab") { const c = w * 0.07; x.moveTo(l, b); x.lineTo(l, top + c); x.lineTo(l + c, top); x.lineTo(r - c, top); x.lineTo(r, top + c); x.lineTo(r, b); }
    else { x.moveTo(l, b); x.lineTo(l, top + w / 2); x.arc(cx, top + w / 2, w / 2, Math.PI, 0); x.lineTo(r, b); }
  }
  function pine(x, cx, base, h) {
    x.beginPath(); x.moveTo(cx, base); x.lineTo(cx, base - h);
    for (let i = 0; i < 5; i++) { const y = base - h + h * (0.12 + i * 0.17), sp = h * (0.08 + i * 0.055); x.moveTo(cx - sp, y + h * 0.08); x.lineTo(cx, y - h * 0.06); x.lineTo(cx + sp, y + h * 0.08); }
    x.stroke();
  }
  function drawEpitaph(c, o) {
    const W = c.width, H = c.height, x = c.getContext("2d"), k = W / 1080, post = H === W;
    const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#1c1815"); g.addColorStop(1, "#0b0a09");
    x.fillStyle = g; x.fillRect(0, 0, W, H);
    const v = x.createRadialGradient(W / 2, H * 0.45, W * 0.2, W / 2, H * 0.45, H * 0.75); v.addColorStop(0, "rgba(0,0,0,0)"); v.addColorStop(1, "rgba(0,0,0,.55)");
    x.fillStyle = v; x.fillRect(0, 0, W, H);
    const bone = "#ece4d0"; x.strokeStyle = bone; x.fillStyle = bone; x.lineCap = "round"; x.lineJoin = "round";
    // thin moon + a few stars
    x.globalAlpha = 0.75; x.lineWidth = 4 * k;
    const mx = W * 0.8, my = post ? H * 0.14 : H * 0.12, mr = 56 * k;
    x.beginPath(); x.arc(mx, my, mr, 0.35 * Math.PI, 1.65 * Math.PI); x.quadraticCurveTo(mx - mr * 0.15, my, mx + mr * Math.cos(0.35 * Math.PI), my + mr * Math.sin(0.35 * Math.PI)); x.stroke();
    [[0.14, 0.08], [0.27, 0.16], [0.62, 0.06], [0.9, 0.24], [0.08, 0.27]].forEach(([a, b2]) => { x.beginPath(); x.arc(W * a, H * b2 * (post ? 1.3 : 1), 3.2 * k, 0, 7); x.fill(); });
    // ground: horizon, distant pines, hatching that fades
    const gy = post ? H * 0.83 : H * 0.76;
    x.globalAlpha = 0.45; x.lineWidth = 3 * k;
    pine(x, W * 0.1, gy, 220 * k); pine(x, W * 0.18, gy, 150 * k); pine(x, W * 0.88, gy, 250 * k); pine(x, W * 0.8, gy, 140 * k);
    x.globalAlpha = 0.9; x.lineWidth = 5 * k;
    x.beginPath(); x.moveTo(W * 0.03, gy); for (let i = 1; i <= 12; i++) x.lineTo(W * (0.03 + i * 0.078), gy + Math.sin(i * 1.7) * 4 * k); x.stroke();
    x.lineWidth = 2.5 * k;
    for (let r = 1; r <= 6; r++) { x.globalAlpha = 0.4 - r * 0.055; const y = gy + r * 26 * k; x.beginPath();
      for (let i = 0; i < 9; i++) { const sx = W * (0.08 + i * 0.105 + (r % 2) * 0.04); x.moveTo(sx, y); x.lineTo(sx + 50 * k, y + 3 * k); } x.stroke(); }
    // headstone
    const sw = (post ? 600 : 740) * k, sh = (post ? 660 : 1010) * k, top = gy + 14 * k - sh, cx = W / 2;
    x.globalAlpha = 1; stonePath(x, o.style, cx, top, sw, sh); x.closePath(); x.fillStyle = "#2a2521"; x.fill(); x.lineWidth = 7 * k; x.stroke();
    x.save(); x.globalAlpha = 0.3; x.lineWidth = 2.5 * k; stonePath(x, o.style, cx, top + 26 * k, sw - 52 * k, sh - 40 * k); x.stroke(); x.restore();
    if (o.style === "slab") { x.lineWidth = 3.5 * k; x.globalAlpha = 0.6; x.beginPath(); x.moveTo(cx + sw * 0.22, top); x.lineTo(cx + sw * 0.17, top + 60 * k); x.lineTo(cx + sw * 0.24, top + 110 * k); x.lineTo(cx + sw * 0.2, top + 150 * k); x.stroke(); x.globalAlpha = 1; }
    // grass at the foot of the stone
    x.lineWidth = 3.5 * k; x.globalAlpha = 0.85;
    for (let i = 0; i < 11; i++) {   // little grass tufts along the foot of the stone: 3 blades each
      const bx = cx - sw / 2 - 40 * k + i * (sw + 80 * k) / 10, hh = (20 + (i * 37 % 18)) * k, b0 = gy + 14 * k; x.beginPath();
      const lean = (i % 3 - 1) * 5 * k;
      x.moveTo(bx, b0); x.quadraticCurveTo(bx - 2 * k, b0 - hh * 0.5, bx - 7 * k + lean, b0 - hh);
      x.moveTo(bx + 5 * k, b0); x.quadraticCurveTo(bx + 7 * k, b0 - hh * 0.4, bx + 12 * k + lean, b0 - hh * 0.62); x.stroke(); }
    x.globalAlpha = 1;
    // inscription
    x.fillStyle = bone; x.textAlign = "center"; x.textBaseline = "alphabetic";
    const inner = sw - 130 * k, archTop = o.style === "slab" ? top + 90 * k : top + (o.style === "gothic" ? sw * 0.36 : sw * 0.3);
    let y = archTop + (post ? 30 : 70) * k;
    if (!o.blocked) {   // centre the whole inscription in the stone's face (measured first, then drawn)
      let hgt = 0; x.font = `400 10px "Pirata One"`;
      const nameS = o.name ? fitFont(x, `400 {s}px "Pirata One", Georgia, serif`, (post ? 104 : 120) * k, o.name, inner, 48 * k) : 0;
      let es = (post ? 56 : 66) * k, el2 = null; while (es > 30 * k) { x.font = `italic 400 ${es}px Georgia, "Times New Roman", serif`; el2 = wrapLines(x, o.text || "Never skipped leg day", inner, post ? 3 : 4); if (el2) break; es -= 4 * k; }
      hgt = 30 * k + (o.name ? nameS * 1.05 : 0) + 34 * k + (el2 ? el2.length : 1) * es * 1.25 + (o.dates ? 90 * k : 0);
      const faceTop = archTop - (post ? 20 : 40) * k, faceBot = top + sh - 50 * k;
      y = Math.max(faceTop + 30 * k, faceTop + (faceBot - faceTop - hgt) / 2 + 30 * k);
    }
    if (o.blocked) { x.globalAlpha = 0.5; x.font = `700 ${40 * k}px Oswald, "Arial Narrow", sans-serif`; x.fillText("R.I.P.", cx, y + 80 * k); x.globalAlpha = 1; }
    else {
      x.globalAlpha = 0.7; x.font = `700 ${30 * k}px Oswald, "Arial Narrow", sans-serif`;
      const kick = o.name ? "HERE LIES" : "R.I.P."; x.fillText(kick.split("").join(" "), cx, y); x.globalAlpha = 1;
      if (o.name) { const s = fitFont(x, `400 {s}px "Pirata One", Georgia, serif`, (post ? 104 : 120) * k, o.name, inner, 48 * k); y += s * 1.05; x.fillText(o.name, cx, y); }
      y += 34 * k; x.globalAlpha = 0.6; x.lineWidth = 3 * k; x.beginPath(); x.moveTo(cx - 70 * k, y); x.lineTo(cx + 70 * k, y); x.stroke(); x.globalAlpha = 1;
      const text = o.text || "Never skipped leg day";
      let size = (post ? 56 : 66) * k, lines = null;
      while (size > 30 * k) { x.font = `italic 400 ${size}px Georgia, "Times New Roman", serif`; lines = wrapLines(x, text, inner, post ? 3 : 4); if (lines) break; size -= 4 * k; }
      lines = lines || [text]; x.globalAlpha = o.text ? 1 : 0.45;
      lines.forEach(l => { y += size * 1.25; x.fillText(l, cx, y); }); x.globalAlpha = 1;
      if (o.dates) { y += 90 * k; fitFont(x, `700 {s}px Oswald, "Arial Narrow", sans-serif`, 38 * k, o.dates, inner, 22 * k); x.globalAlpha = 0.85; x.fillText(o.dates, cx, y); x.globalAlpha = 1; }
    }
    // brand mark + site name
    const site = (() => { try { const u = cfg("SITE_URL"); if (u) return new URL(u).host.replace(/^www\./, ""); } catch {} return /^https?:$/.test(location.protocol) && !/^(localhost|127\.)/.test(location.hostname) ? location.host.replace(/^www\./, "") : ""; })();
    const by = H - (post ? 70 : 120) * k;
    x.font = `400 ${52 * k}px Satisfy, "Pirata One", cursive`; x.globalAlpha = 0.9; x.fillText(C.BRAND, cx, by);
    if (site) { x.font = `700 ${24 * k}px Oswald, "Arial Narrow", sans-serif`; x.globalAlpha = 0.55; x.fillText(site.toUpperCase().split("").join(" "), cx, by + 40 * k); }
    x.globalAlpha = 1;
  }
  (function epitaph() {
    const sec = $("#epitaph"); if (!sec || !on("EPITAPH_MAKER")) return;
    sec.hidden = false; document.querySelectorAll("[data-epitaph-link]").forEach(a => { a.hidden = false; });
    if (!VOICE) $("#epiTitle").textContent = "Headstone maker";
    const cv = $("#epiCanvas"), name = $("#epiName"), text = $("#epiText"), dates = $("#epiDates"), msg = $("#epiMsg"), saveB = $("#epiSave"), shareB = $("#epiShare");
    const REFUSE = "That one stays off the stone. If it's more than a joke tonight, call or text 988 (Suicide & Crisis Lifeline), or text HOME to 741741.";
    const val = n => n.value.replace(/\s+/g, " ").trim();
    const opts = () => ({ name: val(name), text: val(text), dates: val(dates), style: (sec.querySelector("input[name=epiStyle]:checked") || {}).value || "arch",
      size: (sec.querySelector("input[name=epiSize]:checked") || {}).value || "story" });
    let raf = 0, fontsReady = false, isBlocked = false;
    function draw() {
      raf = 0; const o = opts();
      isBlocked = blocked(o.name, o.text, o.dates);
      $("#epiCount").textContent = `${text.value.length} / 60`;
      msg.textContent = isBlocked ? REFUSE : ""; msg.classList.toggle("refuse", isBlocked);
      [saveB, shareB].forEach(b => { b.disabled = isBlocked; });
      text.setAttribute("aria-invalid", String(isBlocked));
      const h = o.size === "post" ? 1080 : 1920; if (cv.height !== h) { cv.height = h; cv.classList.toggle("post", h === 1080); }
      drawEpitaph(cv, { ...o, blocked: isBlocked });
      cv.setAttribute("aria-label", isBlocked ? "Preview: a blank headstone" : `Preview: a headstone${o.name ? " for " + o.name : ""} reading "${o.text || "Never skipped leg day"}"${o.dates ? ", " + o.dates : ""}`);
    }
    const later = () => { if (!raf) raf = requestAnimationFrame(draw); };
    sec.addEventListener("input", later); sec.addEventListener("change", later);
    // draw once fonts are in (Pirata One, Satisfy, Oswald), only when the section gets near the screen
    const first = () => { if (fontsReady) return; fontsReady = true; Promise.all([document.fonts.load('400 40px "Pirata One"'), document.fonts.load('400 40px Satisfy'), document.fonts.load('700 40px Oswald')]).catch(() => {}).then(draw); };
    if ("IntersectionObserver" in window) { const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); first(); } }, { rootMargin: "400px" }); io.observe(sec); } else first();
    sec.addEventListener("focusin", first);
    async function png() {
      first(); draw();
      const o = opts();
      if (isBlocked) return null;
      if (!o.text) { msg.textContent = "Write an epitaph first."; text.focus(); return null; }
      track("epitaph_made", { style: o.style, size: o.size });   // never the words
      return canvasBlob(cv);
    }
    const fname = () => `epitaph-${opts().size}.png`;
    saveB.addEventListener("click", async () => {
      try { const b = await png(); if (!b) return; msg.textContent = (await saveBlob(b, fname())) ? "Saved. Post it wherever you like." : "Save cancelled."; }
      catch { msg.textContent = "Saving isn't available here. Press and hold the picture to save it."; }
    });
    // Share: only where the browser can share picture files
    let canFiles = false;
    try { canFiles = !!(navigator.canShare && navigator.canShare({ files: [new File([new Blob(["x"], { type: "image/png" })], "t.png", { type: "image/png" })] })); } catch {}
    shareB.hidden = !canFiles;
    shareB.addEventListener("click", async () => {
      try { const b = await png(); if (!b) return;
        await navigator.share({ files: [new File([b], fname(), { type: "image/png" })], title: C.BRAND });
        track("epitaph_shared", { size: opts().size }); msg.textContent = "Shared.";
      } catch (e) { if (!(e && e.name === "AbortError")) msg.textContent = "Sharing didn't work here. Use Download PNG."; }
    });
  })();

  // ---------- 6. toe-tag receipt: the request just sent, drawn as a toe tag (Save tag / Print). Only data already in the request ----------
  function toeSvg(t, email) {
    const items = t.lines.slice(0, 8), more = t.lines.length - items.length;
    const W = 340, rowH = 22, H = 270 + items.length * rowH + (more ? rowH : 0) + (SHIP_WINDOW ? 22 : 0);
    const s = SVG("svg", { viewBox: `0 0 ${W + 70} ${H + 20}`, width: W + 70, height: H + 20, role: "img", "aria-labelledby": "toeSvgT" });
    const add = (tag, a, txt) => { const n = SVG(tag, a); if (txt != null) n.textContent = txt; s.append(n); return n; };
    const date = new Intl.DateTimeFormat("en-US", { year: "numeric", month: "short", day: "numeric" }).format(t.at);
    add("title", { id: "toeSvgT" }, `Toe tag for order ${t.id}, ${date}: ${t.lines.map(l => `${l.q} × ${l.p.name}, ${lineLabel(l.p)}, ${l.p.sizes.length === 1 ? "one size" : "size " + l.size}`).join("; ")}. Total ${money(t.total)}.`);
    // string loop through the hole
    add("path", { d: `M ${W + 62} 18 C ${W + 40} -6, ${W + 4} 22, ${W - 22} 44 C ${W - 4} 66, ${W + 36} 64, ${W + 66} 40`, fill: "none", stroke: "#8a7656", "stroke-width": 2.4, "stroke-linecap": "round" });
    // tag body: square end left, clipped corners right with the hole
    add("path", { d: `M 10 10 H ${W - 46} L ${W} 50 V ${H - 30} L ${W - 46} ${H + 10} H 10 Z`, fill: "#efe7d8", stroke: "#6b5d45", "stroke-width": 2, "stroke-linejoin": "round" });
    add("circle", { cx: W - 22, cy: 44, r: 11, fill: "none", stroke: "#8a7656", "stroke-width": 5 });
    add("circle", { cx: W - 22, cy: 44, r: 6, fill: "#1a1714" });
    const mono = "ui-monospace, Menlo, Consolas, 'Courier New', monospace";
    add("text", { x: 30, y: 50, "font-family": "Georgia, serif", "font-size": 26, "font-weight": 700, fill: "#1a1714" }, VOICE ? "TOE TAG" : "ORDER TAG");
    add("text", { x: 30, y: 72, "font-family": mono, "font-size": 12, fill: "#5e554b" }, (C.BRAND || "").toUpperCase());
    add("line", { x1: 30, y1: 86, x2: W - 60, y2: 86, stroke: "#b8a989", "stroke-width": 1.5, "stroke-dasharray": "4 4" });
    const row = (y, a, b, bold) => { add("text", { x: 30, y, "font-family": mono, "font-size": 13, "font-weight": bold ? 700 : 400, fill: "#1a1714" }, a); if (b != null) add("text", { x: W - 30, y, "text-anchor": "end", "font-family": mono, "font-size": 13, "font-weight": bold ? 700 : 400, fill: "#1a1714" }, b); };
    row(108, "NO.", t.id, true); row(128, "DATE", date);
    let y = 158;
    const cut = (str, n) => str.length > n ? str.slice(0, n - 1) + "…" : str;
    items.forEach(l => { row(y, cut(`${l.q}× ${l.p.name}`, 30), l.p.sizes.length === 1 ? "1 SIZE" : l.size); add("text", { x: 44, y: y + 13, "font-family": mono, "font-size": 10.5, fill: "#6b6258" }, cut(`${lineLabel(l.p)} · ${l.p.color} · ${money(l.p.price)}`, 44)); y += rowH + 6; });
    if (more) { row(y, `+ ${more} more`); y += rowH; }
    add("line", { x1: 30, y1: y - 4, x2: W - 60, y2: y - 4, stroke: "#b8a989", "stroke-width": 1.5, "stroke-dasharray": "4 4" });
    y += 16; row(y, "SUBTOTAL", money(t.sub0)); if (t.disc) { y += 20; row(y, "SET", "−" + money(t.disc)); }
    y += 20; row(y, "SHIPPING", t.ship ? money(t.ship) : "FREE"); y += 22; row(y, "EST. TOTAL", money(t.total), true);
    if (SHIP_WINDOW) { y += 24; add("text", { x: 30, y, "font-family": mono, "font-size": 11.5, fill: "#5e554b" }, cut(SHIP_WINDOW, 44)); }
    y += 26; add("text", { x: 30, y, "font-family": "Georgia, serif", "font-style": "italic", "font-size": 13, fill: "#5e554b" }, VOICE ? "Tagged. Waiting on a ship date." : "No payment yet. A ship date comes by email.");
    s.setAttribute("viewBox", `0 0 ${W + 70} ${Math.max(H, y + 30) + 20}`); s.setAttribute("height", Math.max(H, y + 30) + 20);
    s.querySelector("path:nth-of-type(2)").setAttribute("d", `M 10 10 H ${W - 46} L ${W} 50 V ${Math.max(H, y + 30) - 30} L ${W - 46} ${Math.max(H, y + 30) + 10} H 10 Z`);
    return s;
  }
  let toeCur = null;
  function showToe(t, viaMail) {
    const box = $("#toeTag"); if (!box || !on("TOE_TAG") || !t.lines.length) return;
    toeCur = t;
    $("#toeTitle").textContent = VOICE ? "Tagged" : "Your order";
    $("#toeSub").textContent = viaMail ? `Order ${t.id} is ready in your email app. It isn't sent until you press Send there.` : `Sent. Order ${t.id}. We'll email ${t.email} with a ship date and payment link.`;
    $("#toeArt").replaceChildren(toeSvg(t)); $("#toeMsg").textContent = "";
    box.hidden = false;
    requestAnimationFrame(() => bagEl.scrollTo({ top: box.offsetTop - 12, left: 0, behavior: STILL ? "auto" : "smooth" }));
  }
  async function toePng() {
    const svg = $("#toeArt svg"); if (!svg) throw new Error("no tag");
    const w = +svg.getAttribute("width"), h = +svg.getAttribute("height"), sc = 3;
    const url = URL.createObjectURL(new Blob([new XMLSerializer().serializeToString(svg)], { type: "image/svg+xml" }));
    try {
      const img = new Image(); img.src = url; await img.decode();
      const c = el("canvas", { width: w * sc, height: h * sc }), x = c.getContext("2d");
      x.fillStyle = "#1a1714"; x.fillRect(0, 0, c.width, c.height); x.drawImage(img, 0, 0, c.width, c.height);
      return await canvasBlob(c);
    } finally { URL.revokeObjectURL(url); }
  }
  $("#toeSave").addEventListener("click", async () => {
    const m = $("#toeMsg");
    try { m.textContent = (await saveBlob(await toePng(), `toe-tag-${toeCur ? toeCur.id : "order"}.png`)) ? "Tag saved." : "Save cancelled."; track("toe_tag_saved", {}); }
    catch { m.textContent = "Saving isn't available here. Take a screenshot instead."; }
  });
  $("#toePrint").addEventListener("click", () => {
    const svg = $("#toeArt svg"); if (!svg) return;
    $("#printTag").replaceChildren(svg.cloneNode(true)); document.body.classList.add("print-tag");
    const off = () => { document.body.classList.remove("print-tag"); $("#printTag").replaceChildren(); };
    window.addEventListener("afterprint", off, { once: true });
    try { window.print(); } catch { off(); $("#toeMsg").textContent = "Printing isn't available here. Use Save tag."; }
    setTimeout(() => { if (!matchMedia("print").matches) off(); }, 1500);
    track("toe_tag_printed", {});
  });
  bagEl.addEventListener("close", () => { $("#toeTag").hidden = true; });

  // ---------- 7. field to grave: how a Natural-line piece is made (real photos replace drawings when set) ----------
  (function field() {
    const sec = $("#field"); if (!sec || !on("FIELD_STORY")) return;
    sec.hidden = false;
    const ph = Array.isArray(C.STORY_PHOTOS) ? C.STORY_PHOTOS : [];
    sec.querySelectorAll(".fs-pic").forEach((box, i) => {
      const f = typeof ph[i] === "string" ? ph[i].trim() : "";
      if (/^[\w\-./]+\.(jpe?g|png|webp)$/i.test(f) && !f.startsWith("/") && !f.includes("..")) box.replaceChildren(el("img", { src: f, alt: "", loading: "lazy" }));
    });
    // scroll-driven reveal in CSS; older browsers get the same rise from an observer; reduced motion = no motion
    if (!STILL && !(window.CSS && CSS.supports && CSS.supports("animation-timeline: view()")) && "IntersectionObserver" in window) {
      sec.classList.add("fs-io");
      const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -10% 0px" });
      sec.querySelectorAll(".fs-step").forEach(s => io.observe(s));
    }
  })();

  // ---------- 8. fit silhouette: body outline at your height + the item at a chosen size (needs chest + length in the chart) ----------
  function fitSilhouette(p, rows, unit) {
    if (!/^(hoodie|tee)/.test(p.chart || p.type)) return null;
    const cm = unit === "cm", toIn = n => cm ? n / 2.54 : n;
    const around = r => { const c = toIn(parseFloat(r.chest)); return c > 0 && c < 32 ? c * 2 : c; };
    const ok = rows.filter(r => parseFloat(r.chest) > 0 && parseFloat(r.length) > 0 && p.sizes.includes(r.size));
    if (!ok.length) return null;
    const hood = /^hoodie/.test(p.chart || p.type), word = hood ? "hoodie" : "tee";
    let sz = (size && ok.some(r => r.size === size) ? size : (ok.find(r => r.size === "M") || ok[Math.floor(ok.length / 2)]).size);
    let H = 69, build = "average";
    const wrap = el("div", { class: "fsil" });
    const range = el("input", { type: "range", id: "fsH", min: 58, max: 80, step: 1, value: H });
    const hOut = el("output", { for: "fsH", class: "fs-hv" });
    const builds = [["slim", "Slim"], ["average", "Average"], ["broad", "Broad"]];
    const sizesBox = el("div", { class: "fs-sizes", role: "radiogroup", "aria-labelledby": "fsSzL" });
    const art = el("div", { class: "fs-art" }), out = el("p", { class: "fs-out", "aria-live": "polite" });
    wrap.append(el("p", { class: "sg-title", text: "See the fit" }),
      el("div", { class: "fs-ctl" },
        el("label", { for: "fsH", class: "fs-hl" }, "Your height ", hOut), range,
        el("fieldset", { class: "fs-build" }, el("legend", { text: "Build" }), ...builds.map(([v, l]) => el("label", {}, el("input", { type: "radio", name: "fsBuild", value: v, checked: v === build ? "" : null }), " " + l))),
        el("p", { class: "fs-szl", id: "fsSzL", text: "Size" }), sizesBox),
      art, out);
    const ftIn = n => `${Math.floor(n / 12)}′${Math.round(n % 12)}″`;
    function sizeBtns() {
      sizesBox.replaceChildren(...ok.map(r => el("button", { type: "button", role: "radio", "aria-checked": String(r.size === sz), tabindex: r.size === sz ? "0" : "-1", text: r.size,
        onclick: () => { sz = r.size; sizeBtns(); draw(); },
        onkeydown: e => { const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!d) return; e.preventDefault();
          const i = (ok.findIndex(q => q.size === sz) + d + ok.length) % ok.length; sz = ok[i].size; sizeBtns(); draw(); sizesBox.querySelector('[aria-checked="true"]').focus(); } })));
    }
    function draw() {
      const r = ok.find(q => q.size === sz), gC = around(r), gL = toIn(parseFloat(r.length)), gS = parseFloat(r.sleeve) > 0 ? toIn(parseFloat(r.sleeve)) : null;
      hOut.textContent = cm ? `${Math.round(H * 2.54)} cm` : ftIn(H);
      range.setAttribute("aria-valuetext", cm ? `${Math.round(H * 2.54)} centimeters` : `${Math.floor(H / 12)} feet ${Math.round(H % 12)} inches`);
      const bC = H * { slim: 0.52, average: 0.57, broad: 0.63 }[build];      // rough chest around (inches) for this height + build
      const F = 84, top = F - H, hr = H * 0.064, hcy = top + hr, hps = top + 0.165 * H, sh = top + 0.185 * H, chest = top + 0.27 * H, waist = top + 0.38 * H, hip = top + 0.48 * H, crotch = top + 0.53 * H;
      const bw = bC / 6, shw = bw * 1.32, ww = bw * 0.86, hw = bw * 0.98;
      const svg = SVG("svg", { viewBox: "-17 -1 34 87", class: "fs-svg", role: "img", "aria-labelledby": "fsDesc" });
      const P2 = (d, cls) => svg.append(SVG("path", { d, class: cls }));
      // body (dashed outline), arms hanging
      const limb = (x1, y1, x2, y2, w1, w2) => { const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L;
        return `M${x1 + nx * w1} ${y1 + ny * w1}L${x2 + nx * w2} ${y2 + ny * w2}L${x2 - nx * w2} ${y2 - ny * w2}L${x1 - nx * w1} ${y1 - ny * w1}Z`; };
      const wristY = top + 0.485 * H, armX = shw + 0.6, wristX = hw + 3.6;
      [-1, 1].forEach(sg => P2(limb(sg * armX, sh + 1.2, sg * wristX, wristY, 1.9, 1.2), "fs-body"));
      [-1, 1].forEach(sg => P2(limb(sg * hw * 0.5, crotch - 1, sg * hw * 0.42, F - 1, hw * 0.48, 1.5), "fs-body"));
      P2(`M${-1.9} ${hps}L${-shw} ${sh + 0.8}Q${-bw - 0.6} ${chest - 2} ${-bw} ${chest}Q${-ww} ${waist} ${-ww} ${waist}Q${-hw - 0.4} ${hip - 2} ${-hw} ${hip}L${-hw * 0.9} ${crotch}L${hw * 0.9} ${crotch}L${hw} ${hip}Q${hw + 0.4} ${hip - 2} ${ww} ${waist}Q${bw} ${chest} ${bw} ${chest}Q${bw + 0.6} ${chest - 2} ${shw} ${sh + 0.8}L1.9 ${hps}Z`, "fs-body");
      svg.append(SVG("circle", { cx: 0, cy: hcy, r: hr, class: "fs-body" }));
      // the item at the chosen size
      const gw = Math.max(gC / 6, bw * 0.98), hem = hps + gL, gsh = Math.max(shw, gw * 0.98);
      const dirX = wristX - armX, dirY = wristY - sh, dL = Math.hypot(dirX, dirY);
      const reach = Math.min(hood ? (gS ? gS - gsh : dL) : (gS || 8), dL + 2.5), cx2 = gsh + dirX / dL * reach, cy2 = sh + 0.6 + dirY / dL * reach;
      // sleeves first (centred on the arm), then the body of the item over their tops
      [-1, 1].forEach(sg => { const sl = SVG("path", { class: "fs-item", d: limb(sg * (gsh - 1.4), sh + 2.2, sg * cx2, cy2, 3.3, hood ? 1.9 : 2.9) }); sl.style.fill = p.hex; svg.append(sl);
        if (hood) P2(limb(sg * (cx2 - dirX / dL * 1.6), cy2 - dirY / dL * 1.6, sg * cx2, cy2, 1.95, 1.9), "fs-seam"); });
      const g = SVG("path", { class: "fs-item", d: `M-2.6 ${hps - 0.3}L${-gsh} ${sh + 0.4}L${-gw} ${chest + 1}L${-gw * 0.98} ${hem}L${gw * 0.98} ${hem}L${gw} ${chest + 1}L${gsh} ${sh + 0.4}L2.6 ${hps - 0.3}Q0 ${hps + 1.8} -2.6 ${hps - 0.3}Z` });
      g.style.fill = p.hex; svg.append(g);
      if (hood) { P2(`M${-gw * 0.98} ${hem - 2.2}L${gw * 0.98} ${hem - 2.2}`, "fs-seam"); P2(`M${-gw * 0.55} ${hem - 2.4}L${-gw * 0.45} ${hem - 9}L${gw * 0.45} ${hem - 9}L${gw * 0.55} ${hem - 2.4}`, "fs-seam");
        P2(`M-4.6 ${hps}C-6 ${hps - 3.4} 6 ${hps - 3.4} 4.6 ${hps}Q0 ${hps + 4.6} -4.6 ${hps}Z`, "fs-hood"); }
      // height scale on the left
      P2(`M-16.5 ${top}H-14M-16.5 ${F}H-14M-15.25 ${top}V${F}`, "fs-scale");
      // where it lands
      const ease = gC - bC;
      const lands = hem < waist + 1 ? "above the waist" : hem < hip - 1.5 ? "around the waist" : hem < crotch - 0.8 ? "around the hip" : hem < crotch + 3.5 ? "at the top of the thigh" : "below the seat";
      const f = n => cm ? `${Math.round(Math.abs(n) * 2.54)} cm` : `${Math.round(Math.abs(n))} in`;
      const t = `${sz} ${word} on ${cm ? Math.round(H * 2.54) + " cm" : ftIn(H)}, ${build} build: ${ease >= 1 ? `about ${f(ease)} of room at the chest` : ease > -1 ? "close to the body at the chest" : `about ${f(ease)} tighter than an average chest`}; the hem lands ${lands}.`;
      svg.prepend(SVG("desc", { id: "fsDesc" })); svg.querySelector("desc").textContent = t;
      art.replaceChildren(svg); out.textContent = t + " Body shapes are rough estimates: compare with something you own.";
    }
    range.addEventListener("input", () => { H = +range.value; draw(); });
    wrap.addEventListener("change", e => { if (e.target.name === "fsBuild") { build = e.target.value; draw(); } });
    sizeBtns(); draw();
    return wrap;
  }

  syncSave(); updateCount(); render(); fromHash();
  // someone shared their saved list: show it (their saves stay apart from this visitor's own)
  if (SHARED.length && !pd.open) { drawList("shared"); rv.showModal(); track("shared_saves_opened", { count: SHARED.length }); }

  // FLOAT (2026-12-01): clothes hover above the gallery floor drawn by fog.js. Only items on screen animate
  // (IntersectionObserver), each on its own timing so they don't bob in step; low-end devices keep a still float.
  (function floatItems() {
    if (!on("FLOAT")) return;
    const root = document.documentElement; root.classList.add("float-on");
    if ((navigator.hardwareConcurrency || 8) <= 4 || (navigator.deviceMemory || 8) <= 4) root.classList.add("low-motion");
    if (STILL || !("IntersectionObserver" in window)) return;
    const io = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle("afloat", e.isIntersecting)), { rootMargin: "80px 0px" });
    const prep = n => {
      if (n.dataset.bob) return; n.dataset.bob = "1";
      const t = 5 + Math.random() * 2;
      n.style.setProperty("--bob-t", t.toFixed(2) + "s"); n.style.setProperty("--bob-d", (-Math.random() * t).toFixed(2) + "s");
      n.style.setProperty("--bob", (-4 - Math.random() * 3).toFixed(1) + "px"); io.observe(n);
    };
    const scan = () => document.querySelectorAll(".card-cell, .ring-card").forEach(prep);
    scan(); const g = $("#grid"); if (g) new MutationObserver(scan).observe(g, { childList: true });
  })();
})();

// NEON (2026-12-04): a pressed button flashes neon red long enough to be seen on a quick tap (CSS :active is too brief on phones).
// Products themselves (grid cards, ring items) glow through CSS hover/active instead, so they are skipped here.
(() => {
  document.addEventListener("pointerdown", e => {
    const b = e.target.closest && e.target.closest("button, .chip");
    if (!b || b.disabled || b.closest(".card, .ring-card")) return;
    b.classList.add("neon-on"); clearTimeout(b._neon);
    b._neon = setTimeout(() => b.classList.remove("neon-on"), 380);
  }, { passive: true });
})();
