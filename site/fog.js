// Background. Default (2026-12-04): CRYPT = the stone-crypt photo behind the hero, all CSS (style.css CRYPT block), no canvas.
// config BACKGROUND: "black" = plain black; "room" brings back the old gallery room below (smoke, lamps, grain).
// Old notes: a warm near-black "darkroom" with slow drifting smoke, film grain and a soft vignette.
// Colors come from the brand (bone, a hint of oxblood), not Halloween orange/green/purple.
// Draws on <canvas id="space"> behind the page. Pauses when the tab is hidden or a pop-up is open;
// one still frame if the visitor prefers reduced motion.
(() => {
  "use strict";
  const cv = document.getElementById("space");
  if (!cv || !cv.getContext) return;
  const ctx = cv.getContext("2d");
  const still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const rnd = (a, b) => a + Math.random() * (b - a);
  let W = 0, H = 0, dpr = 1, last = 0, scrollY = window.scrollY || 0, grainT = 0, gi = 0;
  let plumes = [], sprites = [], grains = [], buf, bx;
  // night shift (set by app.js from the visitor's local time): "night" = darker, thinner smoke; "dawn" = a faint warm tint
  let mode = "day";

  function offscreen(w, h) { const c = document.createElement("canvas"); c.width = w; c.height = h; return c; }

  // a soft smoke puff: many faint blobs clustered along a lazy curve
  function makeSprite(rgb) {
    const s = 512, c = offscreen(s, s), g = c.getContext("2d");
    const a0 = rnd(0, Math.PI * 2);
    for (let i = 0; i < 70; i++) {
      const t = i / 70, ang = a0 + t * rnd(2, 4);
      const x = s / 2 + Math.cos(ang) * s * 0.22 * t + rnd(-40, 40), y = s / 2 + Math.sin(ang) * s * 0.16 * t + rnd(-40, 40);
      const r = rnd(40, 120) * (1 - t * 0.4);
      const rg = g.createRadialGradient(x, y, 0, x, y, r);
      rg.addColorStop(0, `rgba(${rgb},${rnd(0.05, 0.12).toFixed(3)})`); rg.addColorStop(1, `rgba(${rgb},0)`);
      g.fillStyle = rg; g.fillRect(x - r, y - r, r * 2, r * 2);
    }
    return c;
  }

  function makeGrain() {
    const s = 220, c = offscreen(s, s), g = c.getContext("2d"), img = g.createImageData(s, s);
    for (let i = 0; i < img.data.length; i += 4) {
      const v = Math.random() * 255;
      img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255;
    }
    g.putImageData(img, 0, 0);
    return c;
  }

  // DEPTH (2026-12-01): red lamps glowing through the smoke + three smoke layers that move at different speeds.
  // The smoke is drawn white into a small buffer, then colored by a "light map" (source-atop): smoke near a lamp
  // glows red, smoke far from it stays grey-black. Lamps sit far back (they scroll slowly), near wisps scroll fastest.
  // Config (read lazily: config.js loads after this file): GLOW_STRENGTH 0–1 (0 = no lamps), GLOW_COLOR "#rrggbb".
  let roomOn = true, room = null, hz = 0, reflPic = null, fno = 0, sb, sx, lm, lx, t = 0, mx = 0, my = 0, tmx = 0, tmy = 0, layers = [], cfgRead = false, glowS = 0.7, glowRGB = [196, 50, 42];
  function readCfg() {
    const C = window.SITE_CONFIG; if (!C) return; cfgRead = true; lampKey = "";
    if (C.ROOM === false && roomOn) { roomOn = false; room = null; }
    const s = parseFloat(C.GLOW_STRENGTH); if (!isNaN(s)) glowS = Math.max(0, Math.min(1, s));
    const m = /^#?([0-9a-f]{6})$/i.exec(String(C.GLOW_COLOR || "").trim());
    if (m) glowRGB = [0, 2, 4].map(i => parseInt(m[1].slice(i, i + 2), 16));
    document.documentElement.style.setProperty("--glow-o", String(Math.min(1, glowS / 0.8)));   // floor light under the ring follows the same setting
  }
  const mix = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
  const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${a.toFixed(3)})`;
  // Lamp pictures are drawn once (per screen size / setting) and then only stamped each frame with a breathing alpha:
  // making gradients every frame cost ~20% of the frame rate on a slowed phone.
  let lampPic = {}, lightPic = null, lampKey = "";
  function buildLamps(R) {
    const key = [R | 0, W, H, glowRGB.join()].join(); if (key === lampKey) return; lampKey = key;
    const core = mix(glowRGB, [255, 150, 110], 0.45), deep = mix(glowRGB, [0, 0, 0], 0.35), S = Math.ceil(R), D = S * 3;
    for (const side of ["r", "l"]) {
      const c = offscreen(Math.ceil(D / 2), Math.ceil(D / 2)), g = c.getContext("2d"); g.setTransform(0.5, 0, 0, 0.5, 0, 0);
      const cx = D / 2, cy = D / 2, rg = g.createRadialGradient(cx, cy, 0, cx, cy, R);
      rg.addColorStop(0, rgba(core, 0.75)); rg.addColorStop(0.06, rgba(core, 0.42)); rg.addColorStop(0.2, rgba(glowRGB, 0.2));
      rg.addColorStop(0.55, rgba(deep, 0.06)); rg.addColorStop(1, rgba(deep, 0));
      g.fillStyle = rg; g.fillRect(cx - R, cy - R, R * 2, R * 2);
      // three faint shafts fanning toward the middle of the screen
      const dir = side === "r" ? Math.PI * 0.82 : Math.PI * 0.18, len = R * 1.45;
      for (let k = 0; k < 3; k++) {
        const an = dir + (k - 1) * 0.28, w = 0.05 + 0.025 * k;
        const sg = g.createLinearGradient(cx, cy, cx + Math.cos(an) * len, cy + Math.sin(an) * len);
        sg.addColorStop(0, rgba(core, 0.09)); sg.addColorStop(1, rgba(glowRGB, 0));
        g.fillStyle = sg; g.beginPath(); g.moveTo(cx, cy);
        g.lineTo(cx + Math.cos(an - w) * len, cy + Math.sin(an - w) * len); g.lineTo(cx + Math.cos(an + w) * len, cy + Math.sin(an + w) * len); g.closePath(); g.fill();
      }
      lampPic[side] = { c, D };
    }
    // light map stamp: how strongly smoke is lit red around a lamp
    const r = R * 1.6, L = Math.ceil(r * 2 / 8) + 2, c = offscreen(L, L), g = c.getContext("2d"), h = L / 2;
    const lg = g.createRadialGradient(h, h, 0, h, h, h);
    lg.addColorStop(0, rgba(core, 1)); lg.addColorStop(0.18, rgba(glowRGB, 1)); lg.addColorStop(0.5, rgba(deep, 0.6)); lg.addColorStop(1, rgba(deep, 0));
    g.fillStyle = lg; g.fillRect(0, 0, L, L); lightPic = { c, r };
  }

  // ROOM (2026-12-01): a dark gallery the clothes float in. Drawn ONCE per screen size (not every frame):
  // back wall of dark plaster, two side walls and a polished concrete floor in one-point perspective, baked vignette.
  function buildRoom() {
    const w = Math.ceil(W / 2), h = Math.ceil(H / 2), c = offscreen(w, h), g = c.getContext("2d"); g.setTransform(0.5, 0, 0, 0.5, 0, 0);
    const phone = W < 700, night = mode === "night";
    hz = H * (phone ? 0.7 : 0.64);
    const xl = W * (phone ? 0.03 : 0.08), xr = W - xl;              // back wall edges
    const vx = W / 2, vy = hz - H * 0.9;                              // where the floor seams meet (far behind the wall)
    // back wall
    let gr = g.createLinearGradient(0, 0, 0, hz);
    gr.addColorStop(0, night ? "#100d0c" : "#171312"); gr.addColorStop(1, night ? "#161211" : "#1f1a18");
    g.fillStyle = gr; g.fillRect(0, 0, W, hz);
    // plaster: faint mottled blotches (fixed seed so it doesn't change on resize)
    let seed = 7; const r01 = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < 90; i++) {
      const x = r01() * W, y = r01() * hz, r = (0.04 + r01() * 0.12) * Math.max(W, H), light = r01() < 0.5;
      const bg = g.createRadialGradient(x, y, 0, x, y, r);
      bg.addColorStop(0, light ? "rgba(236,225,210,.018)" : "rgba(0,0,0,.05)"); bg.addColorStop(1, "rgba(0,0,0,0)");
      g.fillStyle = bg; g.fillRect(x - r, y - r, r * 2, r * 2);
    }
    // side walls: darker panels from the screen edge to the back wall
    for (const [x0, x1] of [[0, xl], [W, xr]]) {
      const sg = g.createLinearGradient(x0, 0, x1, 0);
      sg.addColorStop(0, "rgba(0,0,0,.55)"); sg.addColorStop(1, "rgba(0,0,0,.25)");
      g.fillStyle = sg; g.beginPath(); g.moveTo(x0, 0); g.lineTo(x1, 0); g.lineTo(x1, hz); g.lineTo(x0, H + H * 0.1); g.closePath(); g.fill();
      g.strokeStyle = "rgba(236,225,210,.05)"; g.lineWidth = 2; g.beginPath(); g.moveTo(x1, 0); g.lineTo(x1, hz); g.stroke();   // corner
    }
    // floor: polished concrete, a touch lighter at the far edge, darker toward the viewer
    gr = g.createLinearGradient(0, hz, 0, H);
    gr.addColorStop(0, night ? "#161211" : "#1d1816"); gr.addColorStop(0.35, night ? "#0d0b0a" : "#121010"); gr.addColorStop(1, "#070606");
    g.fillStyle = gr; g.beginPath(); g.moveTo(xl, hz); g.lineTo(xr, hz); g.lineTo(W + W * 0.4, H); g.lineTo(-W * 0.4, H); g.closePath(); g.fill();
    // floor seams: lines running toward the back + a few cross seams spaced by perspective
    g.strokeStyle = "rgba(236,225,210,.035)"; g.lineWidth = 1.5;
    for (let k = -6; k <= 6; k++) {
      const bx0 = vx + k * (xr - xl) / 6.5, t0 = (hz - vy) / (H - vy);
      const fx = vx + (bx0 - vx) / t0;   // x at the bottom of the screen
      g.beginPath(); g.moveTo(vx + (bx0 - vx), hz); g.lineTo(fx, H); g.stroke();
    }
    for (let k = 1; k <= 4; k++) { const y = hz + (H - hz) * Math.pow(k / 4.6, 1.7); g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
    // skirting line where wall meets floor, soft
    gr = g.createLinearGradient(0, hz - 10, 0, hz + 8);
    gr.addColorStop(0, "rgba(0,0,0,0)"); gr.addColorStop(0.55, "rgba(0,0,0,.45)"); gr.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = gr; g.fillRect(xl, hz - 10, xr - xl, 18);
    // vignette (baked: no gradient work per frame)
    const vg = g.createRadialGradient(W / 2, H * 0.45, Math.min(W, H) * 0.2, W / 2, H * 0.45, Math.max(W, H) * 0.8);
    vg.addColorStop(0, "rgba(0,0,0,0)"); vg.addColorStop(1, "rgba(0,0,0,0.5)");
    g.fillStyle = vg; g.fillRect(0, 0, W, H);
    room = c;
  }
  // red light on the polished floor under a lamp: a tall soft streak + a pool where wall meets floor (drawn once)
  function buildRefl() {
    const w = 128, h = 256, c = offscreen(w, h), g = c.getContext("2d");
    g.save(); g.translate(w / 2, 0); g.scale(0.32, 1);
    let rg = g.createRadialGradient(0, 0, 0, 0, 0, h);
    rg.addColorStop(0, rgba(glowRGB, 0.5)); rg.addColorStop(0.4, rgba(glowRGB, 0.14)); rg.addColorStop(1, rgba(glowRGB, 0));
    g.fillStyle = rg; g.fillRect(-h, 0, h * 2, h); g.restore();
    reflPic = c;
  }

  function setup() {
    dpr = 1;   // soft smoke needs no extra resolution; keeps it fast on high-DPI screens
    W = window.innerWidth; H = window.innerHeight;
    // the canvas itself is half size and CSS stretches it to the screen (free on the graphics chip): the smoke is soft,
    // so it looks the same, and it saves copying a full-screen picture every frame (the biggest cost while scrolling)
    cv.width = Math.ceil(W / 2); cv.height = Math.ceil(H / 2);
    ctx.setTransform(0.5, 0, 0, 0.5, 0, 0); bx = ctx;
    // smoke + light map at quarter size: soft shapes, so it costs little and looks the same
    sb = offscreen(Math.ceil(W / 4), Math.ceil(H / 4)); sx = sb.getContext("2d"); sx.setTransform(0.25, 0, 0, 0.25, 0, 0);
    lm = offscreen(Math.ceil(W / 8), Math.ceil(H / 8)); lx = lm.getContext("2d"); lx.setTransform(0.125, 0, 0, 0.125, 0, 0);
    room = null; reflPic = null;
    if (!sprites.length) {
      sprites = [makeSprite("255,255,255"), makeSprite("255,255,255"), makeSprite("255,255,255")];
    }
    grainLayer();
    const M = Math.max(W, H);
    // far haze (small, slow), mid smoke, near wisps (big, faint, fast): par = scroll speed, mouse = px of mouse sway
    const L = (n, size, alpha, par, mouse, speed) => Array.from({ length: n }, () => ({
      sp: sprites[Math.floor(Math.random() * sprites.length)], x: rnd(-0.2, 1.2) * W, y: rnd(-0.1, 1.1) * H,
      size: M * rnd(size[0], size[1]), vx: rnd(0.004, 0.012) * speed * (Math.random() < 0.5 ? -1 : 1), vy: rnd(-0.006, -0.002) * speed,
      rot: rnd(0, 6.28), vr: rnd(-0.00003, 0.00003), alpha: rnd(alpha[0], alpha[1]), par, mouse }));
    layers = [L(5, [0.35, 0.6], [0.5, 0.7], 0.03, 6, 0.5), L(5, [0.7, 1.1], [0.65, 0.85], 0.12, 18, 1), L(2, [1.3, 1.8], [0.3, 0.4], 0.32, 46, 1.6)];
    plumes = layers.flat();
    if (still) frame(0);
  }

  // lamps live far behind the page: one per ~1.25 screens of scrolling, alternating sides, scrolling at 35% speed
  function lamps() {
    if (roomOn) {   // lamps hang on the gallery wall; a tiny scroll drift gives depth without leaving the room
      const R = Math.max(W, H) * (W < 700 ? 0.42 : 0.36), dy = Math.min(40, scrollY * 0.03), out = [];
      const spots = W < 700 ? [[0.97, 0.26, 0.62], [0.04, 0.6, 0.38]] : [[0.85, 0.24, 0.78], [0.12, 0.5, 0.45]];
      spots.forEach(([fx, fy, k], i) => {
        const ph = i * 1.7, breathe = still ? 1 : 1 + 0.08 * Math.sin(t / 1700 + ph) + 0.03 * Math.sin(t / 430 + ph * 2) * Math.sin(t / 2900);
        out.push({ x: fx * W - mx * 10, y: fy * H - dy - my * 8, r: R * (i ? 0.85 : 1), i: glowS * k * breathe * (mode === "night" ? 0.6 : 1) });
      });
      return out;
    }
    const out = [], par = 0.35, step = 1.25 * H, R = Math.max(W, H) * (W < 700 ? 0.5 : 0.42);
    const off = scrollY * par, k0 = Math.max(0, Math.floor((off - R) / step)), k1 = Math.floor((off + H + R) / step) + 1;
    for (let k = k0; k <= k1; k++) {
      const y = (W < 700 ? 0.42 : 0.3) * H + k * step - off; if (y < -R || y > H + R) continue;
      const right = k % 2 === 0, x = (right ? (W < 700 ? 0.98 : 0.86) : (W < 700 ? 0.02 : 0.12)) * W;
      const ph = k * 1.7, breathe = still ? 1 : 1 + 0.08 * Math.sin(t / 1700 + ph) + 0.03 * Math.sin(t / 430 + ph * 2) * Math.sin(t / 2900);
      out.push({ x: x - mx * 10, y: y - my * 8, r: R * (k === 0 ? 1 : 0.85), i: glowS * (k === 0 ? 1 : 0.75) * breathe * (mode === "night" ? 0.6 : 1) });
    }
    return out;
  }

  function frame(dt) {
    if (!cfgRead) readCfg();
    t += dt;
    if (!still) { mx += (tmx - mx) * Math.min(1, dt / 900); my += (tmy - my) * Math.min(1, dt / 900); }
    const ctx2 = bx, ls = lamps();
    ctx2.globalCompositeOperation = "source-over"; ctx2.globalAlpha = 1;
    if (roomOn) { if (!room) buildRoom(); ctx2.drawImage(room, 0, 0, W, H); }
    else {
      const base = ctx2.createLinearGradient(0, 0, 0, H);
      base.addColorStop(0, mode === "night" ? "#0d0b0b" : "#141110"); base.addColorStop(1, mode === "night" ? "#070606" : "#0b0909");
      ctx2.fillStyle = base; ctx2.fillRect(0, 0, W, H);
    }

    // the lamps themselves: a soft red bloom with faint shafts, behind everything
    if (ls.length) buildLamps(ls[0].r);
    ctx2.globalCompositeOperation = "screen";
    for (const l of ls) {
      if (l.i <= 0) continue;
      const pic = lampPic[l.x > W / 2 ? "r" : "l"], d = pic.D * (l.r / ls[0].r);
      ctx2.globalAlpha = Math.min(1, l.i); ctx2.drawImage(pic.c, l.x - d / 2, l.y - d / 2, d, d);
    }
    // reflections of the lamps on the polished floor
    if (roomOn) {
      if (!reflPic) buildRefl();
      for (const l of ls) { if (l.i <= 0) continue; const w = l.r * 0.5, h = (H - hz) * 1.05; ctx2.globalAlpha = Math.min(1, l.i * 0.8); ctx2.drawImage(reflPic, l.x - w / 2, hz - 6, w, h); }
    }
    ctx2.globalAlpha = 1;

    // light map: dim warm grey everywhere, glowing red around each lamp
    if ((fno++ & 1) === 0 || still) {
    lx.globalCompositeOperation = "source-over"; lx.fillStyle = mode === "night" ? "rgb(38,34,32)" : "rgb(58,53,49)"; lx.fillRect(0, 0, W, H);
    for (const l of ls) {
      if (l.i <= 0) continue;
      const r = lightPic.r * (l.r / ls[0].r);
      lx.globalAlpha = Math.min(1, l.i * 1.1); lx.drawImage(lightPic.c, l.x - r, l.y - r, r * 2, r * 2);
    }
    lx.globalAlpha = 1;
    }

    // smoke: three layers, each with its own scroll and mouse speed (that difference is what reads as depth)
    sx.globalCompositeOperation = "source-over"; sx.clearRect(0, 0, W, H);
    for (const p of plumes) {
      p.x += p.vx * dt; p.y += p.vy * dt; p.rot += p.vr * dt;
      const half = p.size / 2;
      if (p.x - half > W) p.x = -half; if (p.x + half < 0) p.x = W + half;
      if (p.y + half < 0) { p.y = H + half; p.x = rnd(0, W); }
      const span = H + p.size, py = p.y - scrollY * p.par;
      sx.save(); sx.globalAlpha = p.alpha * (mode === "night" ? 0.55 : 1);
      sx.translate(p.x - mx * p.mouse, ((py % span) + span) % span - half / 2 - my * p.mouse * 0.6);
      sx.rotate(p.rot); sx.drawImage(p.sp, -half, -half, p.size, p.size); sx.restore();
    }
    sx.globalCompositeOperation = "source-atop"; sx.drawImage(lm, 0, 0, W, H);   // color the smoke by the light
    ctx2.globalCompositeOperation = "screen"; ctx2.drawImage(sb, 0, 0, W, H);

    // vignette (the room has it baked in)
    ctx2.globalCompositeOperation = "source-over"; ctx2.globalAlpha = 1;
    if (!roomOn) {
    const vg = ctx2.createRadialGradient(W / 2, H * 0.45, Math.min(W, H) * 0.2, W / 2, H * 0.45, Math.max(W, H) * 0.8);
    vg.addColorStop(0, "rgba(0,0,0,0)"); vg.addColorStop(1, "rgba(0,0,0,0.55)");
    ctx2.fillStyle = vg; ctx2.fillRect(0, 0, W, H);
    }
    if (mode === "dawn") { ctx2.fillStyle = "rgba(196,120,70,.07)"; ctx2.fillRect(0, 0, W, H); }

  }
  // film grain: one small noise tile on a CSS layer that jumps position a few times a second (compositor only,
  // instead of a full-screen pattern fill every frame)
  function grainLayer() {
    if (document.getElementById("grain")) return;
    const d = document.createElement("div"); d.id = "grain"; d.setAttribute("aria-hidden", "true");
    d.style.backgroundImage = `url(${makeGrain().toDataURL("image/png")})`;
    cv.after(d);
  }
  // mouse sway on desktop only (touch screens get depth from scrolling)
  if (!still) window.addEventListener("pointermove", e => { if (e.pointerType !== "mouse") return; tmx = e.clientX / (W || 1) * 2 - 1; tmy = e.clientY / (H || 1) * 2 - 1; }, { passive: true });

  // Speed (audit 2026-11-30): sleeps while a pop-up covers the page or the tab is hidden; 30 fps on low-end devices
  // (4 or fewer CPU cores / 4 GB or less memory) or when frames are measured slow; a still frame if even that is too slow.
  const lowEnd = (navigator.hardwareConcurrency || 8) <= 4 || (navigator.deviceMemory || 8) <= 4;
  let started = performance.now(), minGap = 33, raf = 0, ema = 16, n = 0, frozen = false, slow30 = 0;
  const covered = () => !!document.querySelector("dialog[open]");
  function loop(now) {
    raf = 0;
    if (document.hidden || covered() || frozen) { last = 0; return; }   // asleep until wake()
    const gap = last ? now - last : Infinity;   // first frame after waking always draws
    if (gap >= minGap - 2) {
      if (last && now - started > 4000) { ema = ema * 0.92 + Math.min(gap, 200) * 0.08; n++; }   // ignore the busy first seconds of page load
      const dt = last ? Math.min(gap, 50) : 16; last = now;
      frame(dt);
      // measured: frames keep arriving late → drop to 30 fps; still late at 30 fps for ~3 s → keep one still frame
      if (n > 90 && minGap && ema > 60) { if (++slow30 > 1) { frozen = true; return; } n = 0; }
    }
    raf = requestAnimationFrame(loop);
  }
  let active = false;   // true only when BACKGROUND is "room"
  function wake() { if (!active) return; if (!still && !raf && !frozen && !document.hidden && !covered()) { last = 0; raf = requestAnimationFrame(loop); } }

  let rt; window.addEventListener("resize", () => { if (!active) return; clearTimeout(rt); rt = setTimeout(() => { setup(); if (frozen) frame(0); }, 150); });
  window.addEventListener("scroll", () => { scrollY = window.scrollY || 0; if (active && (still || frozen)) frame(0); }, { passive: true });
  document.addEventListener("visibilitychange", wake);
  // pop-ups are dialogs: watch their open attribute (dialogs exist before this runs only if the script is after them, so watch the body too)
  const mo = new MutationObserver(wake);
  const watch = () => document.querySelectorAll("dialog").forEach(d => mo.observe(d, { attributes: true, attributeFilter: ["open"] }));
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", watch); else watch();
  window.fogMode = m => { if (!active) return; m = m === "night" || m === "dawn" ? m : "day"; if (m === mode) return; mode = m; room = null; if (still || frozen || !raf) frame(0); };
  window.fogRedraw = () => { if (active) { cfgRead = false; frame(0); } };
  // config.js loads after this file, so choose the background once the page has parsed
  function start() {
    const C = window.SITE_CONFIG || {}, root = document.documentElement;
    const m = /^#[0-9a-f]{6}$/i.exec(String(C.NEON_COLOR || "").trim());
    if (m) root.style.setProperty("--neon", m[0]);
    const g = parseFloat(C.GLOW_STRENGTH); root.style.setProperty("--glow-o", String(isNaN(g) ? 1 : Math.max(0, Math.min(1, g / 0.8))));
    if (C.BACKGROUND !== "room") { cv.style.display = "none"; root.classList.add(C.BACKGROUND === "black" ? "bg-black" : "bg-crypt");
      // crypt covers the whole page: darken it a little once the hero has scrolled away, so product text stays readable
      const sc = document.getElementById("scene");
      if (sc && "IntersectionObserver" in window) new IntersectionObserver(([e]) => root.classList.toggle("past-hero", e.intersectionRatio < 0.35), { threshold: [0, 0.35, 1] }).observe(sc);
      return; }   // black: CSS does everything
    active = true; root.classList.add("bg-room");
    setup();
    if (!still) wake();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
