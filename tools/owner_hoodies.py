"""The owner's own finished art (designs/owner-hoodies/src/*.png) as Common-line hoodie pictures for the shop.

1. Background out: GIMP-style "colour to alpha" against the art's own background colour (median of the border),
   so a black background becomes bare fabric on a black hoodie (what a real print does) and a pink/tan paper
   background disappears on a matching hoodie. Low alpha is cut (paper grain/noise), edges are feathered.
   -> designs/owner-hoodies/art/NN-slug.png (transparent master, max 1000 px)
2. Mockup: the shaded hoodie from svgs_dark.hoodie("front") with the art in the front print area (over the drawcords,
   so the cords never cross the words).
   Rendered with Playwright to transparent WebP (an SVG shown in <img> can't load linked pictures).
   -> designs/owner-hoodies/web/NN-slug.webp (front) and NN-slug-c.webp (print close-up)
   build_site.py copies these into site/img and adds the plain back + fabric swatch SVGs per colour.

Natural line (2026-12-06): the owner's "Natural Print Collection" PDF (designs/owner-natural/natural-print-previews.pdf).
   Its embedded images already carry a soft mask, so the masters in designs/owner-natural/src are transparent:
   no background removal, only trim + resize. Same mockup + render -> designs/owner-natural/web/.

Run:  python3 tools/owner_hoodies.py [common|natural]   (default both; then python3 tools/build_site.py)
"""
import os, sys, io, json, base64, subprocess, tempfile
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SRC = os.path.join(ROOT, "designs", "owner-hoodies", "src")
ART = os.path.join(ROOT, "designs", "owner-hoodies", "art")
WEB = os.path.join(ROOT, "designs", "owner-hoodies", "web")

# (number, slug, caption, colour name, theme, alt text for the art, tags, ad risk)
OWNER_HOODIES = [
    (1, "everyone-gets-a-toe-tag", "Everyone gets a toe tag.", "Black", "morgue",
     "feet with a toe tag on a morgue table", "toe tag morgue feet corpse dead body", "H"),
    (2, "something-is-watching-campfire", "Something is watching. (campfire)", "Black", "grave",
     "a tent and campfire under a skull in the clouds and a red moon", "camping campfire tent forest woods skull moon creepy outdoors", "M"),
    (3, "something-is-watching-hiker", "Something is watching. (hiker)", "Black", "grave",
     "a hiker looking at a forest shaped like a skull under the moon", "hiking hiker forest woods skull moon creepy outdoors", "M"),
    (4, "we-all-break-the-same-way", "We all break the same way.", "Black", "anatomy",
     "a cracked skull with moss, leaves and cotton bolls", "skull cracked bones cotton moss leaves", "M"),
    (5, "ashes-to-ashes", "Ashes to ashes. Dust to dust.", "Black", "grave",
     "an hourglass with a skull in the sand, cotton bolls around it", "hourglass time sand skull cotton funeral", "M"),
    (6, "running-on-whats-left", "Running on what's left.", "Black", "iron",
     "a skeleton running a mountain trail under a red sun", "running runner trail run cardio skeleton mountains", "M"),
    (7, "im-not-arguing", "I'm not arguing, I'm just explaining why I'm right.", "Black", "grief",
     "two cartoon figures at a desk, one pointing at a board of proof", "funny argue argument right sarcastic", "L"),
    (8, "lift-heavy-things", "Lift heavy things. Carry heavy thoughts. Put both down sometimes.", "Black", "iron",
     "a hooded skeleton resting on a barbell beside a bag of worries", "gym lift barbell rest mental health anxiety overthinking skeleton", "M"),
    (9, "load-bearing", "Load-bearing.", "Sand", "iron",
     "a skeleton pressing a log overhead with a teddy bear on each end", "gym lift overhead press teddy bears skeleton load bearing", "M"),
    (10, "nothing-goes-to-waste", "Nothing goes to waste.", "Dusty rose", "rot",
     "a dead tree with a crow, a skull in the ground and mountains", "crow raven dead tree skull mountains decay", "M"),
    (11, "nothing-left-to-hide", "Nothing left to hide.", "Dusty rose", "anatomy",
     "a skeleton with arms raised in a pine forest under the sun", "skeleton freedom sun forest mountains", "M"),
    (12, "bury-me-softly-peonies", "Bury me softly. (peonies)", "Black", "grief",
     "a half face and skull with peonies", "half face skull peonies flowers", "M"),
    (13, "bury-me-softly-thorns", "Bury me softly. (thorns)", "Black", "grief",
     "a crown of thorns with blood", "thorns crown blood", "H"),
]
COLOR_HEX = {"Black": "#151515", "Dusty rose": "#cfa39b", "Sand": "#cdbf9e"}

# Natural line: (PDF page, slug, caption, colour name as on the owner's page, theme, alt, tags, ad risk, red 2nd ink?)
NSRC = os.path.join(ROOT, "designs", "owner-natural", "src")
NWEB = os.path.join(ROOT, "designs", "owner-natural", "web")
NATURAL_PRINTS = [
    (1, "cotton-skull-emblem", "Bury Me Softly. (cotton skull emblem)", "Raw hemp", "grave",
     "a skull inside an open cotton boll above the BURY ME SOFTLY wordmark", "emblem logo wordmark cotton boll skull flower", "M", False),
    (2, "nothing-goes-to-waste", "Nothing goes to waste.", "Madder rose", "rot",
     "a dead tree with a crow, a skull in the ground and mountains", "crow raven dead tree skull mountains decay", "M", False),
    (3, "load-bearing", "Load-bearing.", "Unbleached cotton", "iron",
     "a skeleton pressing a log overhead with a teddy bear on each end, red sun", "gym lift overhead press teddy bears skeleton load bearing", "M", True),
    (4, "running-on-whats-left", "Running on what's left.", "Raw hemp", "iron",
     "a skeleton running a mountain trail under a red sun", "running runner trail run cardio skeleton mountains", "M", True),
    (5, "we-all-break-the-same-way", "We all break the same way.", "Warm flax", "anatomy",
     "two cracked skulls with cotton bolls inside a red ring", "skull skulls cracked bones cotton", "M", True),
    (6, "something-is-watching", "Something is watching.", "Unbleached cotton", "grave",
     "a hiker looking at a forest shaped like a skull under the moon", "hiking hiker forest woods skull moon creepy outdoors", "M", False),
    (7, "ashes-to-ashes", "Ashes to ashes. Dust to dust.", "Raw hemp", "grave",
     "an hourglass with a skull in the sand, cotton bolls around it", "hourglass time sand skull cotton funeral", "M", False),
    (8, "nothing-left-to-hide", "Nothing left to hide.", "Madder rose", "anatomy",
     "a skeleton with arms raised in a pine forest under the sun", "skeleton freedom sun forest mountains", "M", False),
    (9, "everyone-gets-a-toe-tag", "Everyone gets a toe tag.", "Warm flax", "morgue",
     "feet with a toe tag on a morgue table", "toe tag morgue feet corpse dead body", "H", False),
    (10, "lift-heavy-things", "Lift heavy things. Carry heavy thoughts. Put both down sometimes.", "Unbleached cotton", "iron",
     "a hooded skeleton resting on a barbell beside a bag tagged heavy thoughts", "gym lift barbell rest mental health overthinking skeleton", "M", False),
    (12, "bury-me-softly-landscape", "Bury Me Softly. (quiet landscape)", "Raw hemp", "grief",
     "a figure sitting on a grassy hill under a pine, moon over mountains and a river", "landscape moon mountains river pine calm wordmark", "L", False),
]
NAT_HEX = {"Raw hemp": "#e1d2b8", "Madder rose": "#c7928c", "Unbleached cotton": "#eee1c9", "Warm flax": "#e9d6b9"}

def trim(path):
    """PDF art already has its alpha: crop to the inked area and cap at 1000 px."""
    out = Image.open(path).convert("RGBA")
    m = out.split()[3].point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MaxFilter(5))
    bb = m.getbbox()
    if bb: out = out.crop(bb)
    out.thumbnail((1000, 1000), Image.LANCZOS)
    return out
BOX = (300, 210, 222)    # front print: centre x, top y, max width/height (fits above the pocket, under the hood)

def name(n, slug): return f"{n:02d}-{slug}"

def color_to_alpha(path):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    h, w, _ = a.shape
    b = max(4, min(h, w) // 60)
    border = np.concatenate([a[:b].reshape(-1, 3), a[-b:].reshape(-1, 3), a[:, :b].reshape(-1, 3), a[:, -b:].reshape(-1, 3)])
    bg = np.median(border, axis=0)
    up = np.where(a > bg, (a - bg) / np.maximum(255 - bg, 1), 0)
    dn = np.where(a < bg, (bg - a) / np.maximum(bg, 1), 0)
    al = np.max(np.maximum(up, dn), axis=2)
    # noise/grain in the background shows as low alpha: cut it, then stretch the rest back to full
    lo, hi = (0.22, 0.62) if bg.mean() < 60 else (0.13, 0.5)
    a2 = np.clip((al - lo) / (hi - lo), 0, 1)
    safe = np.maximum(al, 1e-3)[..., None]
    col = np.clip(bg + (a - bg) / safe, 0, 255)
    col = np.where(al[..., None] > 1e-3, col, a)
    # soft edge so a full-bleed picture never shows a square border on the fabric
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(np.float32)
    feather = np.clip(d / (min(h, w) * 0.09), 0, 1) ** 1.5
    alpha = (a2 * feather * 255).astype(np.uint8)
    out = Image.fromarray(np.dstack([col.astype(np.uint8), alpha]), "RGBA")
    m = Image.fromarray(alpha).point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MaxFilter(5))
    bb = m.getbbox()
    if bb: out = out.crop(bb)
    out.thumbnail((1000, 1000), Image.LANCZOS)
    return out, tuple(int(v) for v in bg)

def svg_for(art_png, fab, closeup=False):
    import svgs_dark as S
    S.FAB = fab
    w, h = art_png.size
    cx, top, box = BOX
    sc = min(box / w, box / h)
    aw, ah = w * sc, h * sc
    x, y = cx - aw / 2, top + (box - ah) / 2 if ah < box * 0.8 else top
    buf = io.BytesIO(); art_png.save(buf, "PNG")
    href = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    light = sum(int(fab[i:i + 2], 16) for i in (1, 3, 5)) > 300
    cord = S.shade(fab, 0.6) if light else S.shade(fab, 1.35)
    # long cords would cross the print (and show through its clear parts): use short ones that end above it
    import re
    body = re.sub(r'<path d="M282 188 [^>]*/>|<rect x="(272|321)" y="250"[^>]*/>', "", S.hoodie("front"))
    cords = (f'<path d="M283 186 Q281 192 280 197 M317 186 Q319 192 320 197" stroke="{cord}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
             f'<rect x="276.5" y="195" width="6" height="9" rx="2" fill="{cord}"/><rect x="317.5" y="195" width="6" height="9" rx="2" fill="{cord}"/>')
    vb = f"{x - 22:.0f} {y - 22:.0f} {aw + 44:.0f} {ah + 44:.0f}" if closeup else "20 36 560 570"
    vw, vh = (aw + 44, ah + 44) if closeup else (560, 570)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{vw:.0f}" height="{vh:.0f}">'
            f'{body}{cords}<image href="{href}" x="{x:.1f}" y="{y:.1f}" width="{aw:.1f}" height="{ah:.1f}" '
            f'preserveAspectRatio="xMidYMid meet" opacity=".96"/></svg>')

def site_files(out, which="common"):
    """Copy the pictures into site/img and write one plain back + one fabric swatch per colour.
    Returns {number: [{"src","alt"}...]} for build_site.py (front, back, close-up, fabric)."""
    import shutil, svgs_dark as S
    pre, hexes, rows, web = (("owner-", COLOR_HEX, OWNER_HOODIES, WEB) if which == "common"
                             else ("natural-", NAT_HEX, NATURAL_PRINTS, NWEB))
    shared = {}
    for color, fab in hexes.items():
        S.FAB = fab
        back = f"{pre}{color.lower().replace(' ', '-')}-back.svg"
        open(os.path.join(out, back), "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="20 36 560 570" width="560" height="570">'
            f'<title>{color}, back (plain)</title>{S.hoodie("back")}</svg>')
        knit = S.shade(fab, 0.86) if sum(int(fab[i:i+2], 16) for i in (1, 3, 5)) > 300 else S.shade(fab, 1.18)
        sw = f"{pre}{color.lower().replace(' ', '-')}-fabric.svg"
        open(os.path.join(out, sw), "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 570" width="560" height="570"><title>{color} fabric</title>'
            f'<defs><pattern id="k" width="8" height="8" patternUnits="userSpaceOnUse">'
            f'<path d="M0 8 L4 0 L8 8" fill="none" stroke="{knit}" stroke-width="1.2" opacity=".55"/></pattern>'
            f'<radialGradient id="v" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity=".22"/></radialGradient></defs>'
            f'<rect width="560" height="570" fill="{fab}"/><rect width="560" height="570" fill="url(#k)"/>'
            f'<rect width="560" height="570" fill="url(#v)"/></svg>')
        shared[color] = (back, sw)
    res = {}
    for row in rows:
        n, slug, color, alt = row[0], row[1], row[3], row[5]
        nm = name(n, slug)
        for k in ("", "-c"):
            shutil.copy(os.path.join(web, nm + k + ".webp"), os.path.join(out, f"{pre}{nm}{k}.webp"))
        back, sw = shared[color]
        res[n] = [{"src": f"img/{pre}{nm}.webp", "alt": f"{color} hoodie, front, with print: {alt}"},
                  {"src": "img/" + back, "alt": f"{color} hoodie, back (plain)"},
                  {"src": f"img/{pre}{nm}-c.webp", "alt": "Print close-up"},
                  {"src": "img/" + sw, "alt": f"Fabric color: {color}"}]
    return res

RENDER_JS = r"""
const {chromium} = require('playwright'); const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [svgPath, out, W] of jobs) {
    const svg = fs.readFileSync(svgPath, 'utf8');
    const m = svg.match(/width="([\d.]+)" height="([\d.]+)"/); const H = Math.round(W * m[2] / m[1]);
    await p.setViewportSize({width: W, height: H});
    const fitted = svg.replace(/width="[\d.]+" height="[\d.]+"/, `width="${W}" height="${H}"`);
    await p.setContent(`<html><body style="margin:0;background:transparent">${fitted}</body></html>`);
    await p.waitForTimeout(50);
    await p.screenshot({path: out, omitBackground: true, clip: {x: 0, y: 0, width: W, height: H}});
  }
  await b.close(); console.log('rendered', jobs.length);
})();
"""

def render_all(jobs, web):
    tmp = os.path.dirname(jobs[0][0])
    jf = os.path.join(tmp, "jobs.json"); json.dump(jobs, open(jf, "w"))
    js = os.path.join(tmp, "render.js"); open(js, "w").write(RENDER_JS)
    subprocess.run(["node", js, jf], check=True, cwd=ROOT)
    for sp, png, _ in jobs:
        Image.open(png).save(os.path.join(web, os.path.basename(png)[:-4] + ".webp"), "WEBP", quality=82, method=6)
    total = sum(os.path.getsize(os.path.join(web, f)) for f in os.listdir(web))
    print(len(jobs), "pictures,", total // 1024, "KB in", os.path.relpath(web, ROOT))

def main(which=("common", "natural")):
    if "common" in which:
        os.makedirs(ART, exist_ok=True); os.makedirs(WEB, exist_ok=True)
        tmp = tempfile.mkdtemp(); jobs = []
        for n, slug, cap, color, theme, alt, tags, risk in OWNER_HOODIES:
            nm = name(n, slug)
            art, bg = color_to_alpha(os.path.join(SRC, nm + ".png"))
            art.save(os.path.join(ART, nm + ".png"))
            for k, close in (("", False), ("-c", True)):
                sp = os.path.join(tmp, nm + k + ".svg")
                open(sp, "w").write(svg_for(art, COLOR_HEX[color], close))
                jobs.append([sp, os.path.join(tmp, nm + k + ".png"), 900])
            print(nm, "background", bg, "art", art.size)
        render_all(jobs, WEB)
    if "natural" in which:
        os.makedirs(NWEB, exist_ok=True)
        tmp = tempfile.mkdtemp(); jobs = []
        for row in NATURAL_PRINTS:
            nm = name(row[0], row[1]); art = trim(os.path.join(NSRC, nm + ".png"))
            for k, close in (("", False), ("-c", True)):
                sp = os.path.join(tmp, nm + k + ".svg")
                open(sp, "w").write(svg_for(art, NAT_HEX[row[3]], close))
                jobs.append([sp, os.path.join(tmp, nm + k + ".png"), 900])
            print(nm, "art", art.size)
        render_all(jobs, NWEB)

if __name__ == "__main__":
    main(tuple(sys.argv[1:]) or ("common", "natural"))
