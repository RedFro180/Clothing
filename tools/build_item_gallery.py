"""Build designs/item-ideas.md and the private gallery page designs/items/gallery/ (index.html + png cards).
Run after: python3 tools/svgs_items.py && node tools/svg_sheet.js designs/items
NOT part of the website (site/ is untouched)."""
import os, json, shutil, html
from PIL import Image
import item_ideas_data as D
from svgs_items import KIND_NAME

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
ITEMS = os.path.join(ROOT, "designs", "items")
GAL = os.path.join(ITEMS, "gallery")
E = html.escape
ORDER = ["tee", "underwear", "socks", "socks-ankle", "hats-beanie", "hats-cap", "sweatpants"]
REVIEW = """## Review log (sketches)
Two self-review rounds of every card at contact-sheet size (about 580 px per card), checked like a buyer: does it read, does it make sense on the item, any gallows-like or method-like shapes.

**Round 1 (40 fixes):**
- Every single-view card's second panel was a plain back, which added nothing. It is now an automatic close-up of the print.
- Crew and ankle sock close-ups missed the print; the crop is now computed from the art.
- Pair-sock layout was clipped at the right edge.
- Arrow characters printed as "?", so captions 435 and 446 were reworded.
- Redrawn because they didn't read:
  - morgue drawer (406, now a wall of cooler doors with one tray out);
  - beach-chair skeleton (407, now lying on a towel);
  - sneaker (ankle socks: collar, tongue, laces, toe cap and tread instead of a blob);
  - snow-angel imprint (492, it read as an eye);
  - case folder (497).
- Overlaps fixed: 474, 475, 477, 480, 505, 521, 528, 529.
- 402/416 sleeve prints moved onto the sleeve.
- 411 skull-with-roots read as a spider, so it is now a skull with a sprout.
- 449/473 dirt read as snow on dark socks, so both are now sand with dark ink.

**Round 2:**
- Pair socks get a "One sock" full-size panel.
- Snow angel scaled down so it doesn't sit on the text.
- 447 bucket now tipped over ("kicked") so it isn't a cup.
- 417 hourglass raised out of the pocket.
- 506/520 strap-only so the close-up shows the strap.
- 402/416 sleeve angle matched to the cuff.

Known weak spots left as-is (sketches, not final art): 407 skeleton is small; 501 under-brim view is schematic; 537 squat figure is stiff; 499 is a classic skull-and-crossbones (reads as poison/pirate to some people).
"""

def md():
    out = ["# Item design ideas 401–540 (2026-12-04)", "",
           "Designs made for each item rather than copied from the hoodies. Not on the website (owner decision).",
           "", "- Scoring: designs/humor-rubric.md (6 tests, 0–2 each).",
           "- Sketches: designs/items/<item>/ (SVG, plus PNG in png/), and contact sheets designs/items/overview-<item>.png.",
           "- Data: tools/item_ideas_data.py. Renderer: tools/svgs_items.py.",
           "- **Format fit** = scores 1 on 'uses this item': it leans on the item's culture (club-patch dad cap, winter beanie) rather than a physical part.",
           "- Trademark notes come from web searches only. The owner must run a USPTO class 25 search before printing any line.", ""]
    tot = {}
    for k in ORDER:
        rows = [i for i in D.IDEAS if i["kind"] == k]
        out += [f"## {KIND_NAME[k]} ({len(rows)})", "", "| # | Caption | Placement | Art | Why it works on this item | Score | Ad risk | Notes |", "|---|---|---|---|---|---|---|---|"]
        for i in rows:
            sc = sum(i["sc"]); tot[i["risk"]] = tot.get(i["risk"], 0) + 1
            fit = " · format fit" if i["sc"][2] == 1 else ""
            cell = lambda t: t.replace("|", "/")
            out.append(f'| {i["id"]} | {cell(i["cap"])} | {cell(i["place"])} | {cell(i["art"])} | {cell(i["why"])} | {sc}/12{fit} | {i["risk"]} | {cell(i["tm"])} |')
        out.append("")
    out.insert(9, f"Ad risk totals: L {tot.get('L', 0)}, M {tot.get('M', 0)}, H {tot.get('H', 0)}. Format fit: {sum(1 for i in D.IDEAS if i['sc'][2] == 1)} of {len(D.IDEAS)}.\n")
    out += ["## Cut during drafting", "", "| Item | Line | Why cut |", "|---|---|---|"]
    out += [f"| {KIND_NAME[k]} | {c} | {w} |" for k, c, w in D.CUT]
    out += ["", REVIEW]
    open(os.path.join(ROOT, "designs", "item-ideas.md"), "w").write("\n".join(out))

PAGE = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Item design ideas</title><style>
:root{--bg:#f3f1ec;--ink:#1a1714;--mut:#6b6357;--acc:#8f2a25;--card:#fff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,-apple-system,Segoe UI,sans-serif}
header{padding:18px 18px 6px;max-width:1300px;margin:auto}h1{margin:0 0 4px;font-size:22px}header p{margin:0;color:var(--mut)}
.bar{position:sticky;top:0;z-index:2;background:var(--bg);padding:10px 18px;max-width:1300px;margin:auto;display:flex;gap:8px;flex-wrap:wrap;border-bottom:1px solid #ddd6ca}
.bar button{font:inherit;border:1px solid #cfc6b6;background:#fff;border-radius:999px;padding:7px 13px;cursor:pointer;min-height:40px}
.bar button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}.sep{width:1px;background:#cfc6b6;margin:4px 4px}
main{max-width:1300px;margin:auto;padding:14px 18px 40px;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.c{background:var(--card);border-radius:14px;overflow:hidden;box-shadow:0 1px 3px #0002;cursor:zoom-in;border:0;padding:0;text-align:left;font:inherit;color:inherit}
.c img{width:100%;display:block;aspect-ratio:1160/580;object-fit:cover;object-position:top}.c div{padding:8px 12px 12px}
.c b{color:var(--acc);font-size:12px;letter-spacing:.04em}.c h3{margin:2px 0 4px;font-size:16px}.c small{color:var(--mut)}
.r{display:inline-block;padding:1px 7px;border-radius:9px;font-size:11px;margin-left:6px;background:#e6efe3}.r.M{background:#f3e7c9}.r.H{background:#f2d4d0}
dialog{border:0;padding:0;max-width:min(1200px,96vw);width:96vw;border-radius:14px;background:#fff}dialog img{width:100%;display:block}
dialog::backdrop{background:#000a}dialog .x{position:absolute;right:8px;top:8px;border:0;background:#fff;border-radius:50%;width:44px;height:44px;font-size:22px;cursor:pointer}
dialog .t{padding:10px 16px 16px}
</style></head><body>
<header><h1>Item design ideas (private)</h1><p>140 ideas made for each item, 401–540. Sketches only, not on the store. Tap a card to enlarge. Scores: humor rubric, 12 max.</p></header>
<nav class="bar" aria-label="Filters"><span id="kinds"></span><span class="sep"></span><span id="risks"></span></nav>
<main id="g"></main>
<dialog id="d"><button class="x" aria-label="Close">×</button><img id="di" alt=""><div class="t" id="dt"></div></dialog>
<script>
const DATA = __DATA__, NAMES = __NAMES__;
let kind = "", risk = "";
const g = document.getElementById("g"), d = document.getElementById("d");
function btn(host, label, val, get, set){const b=document.createElement("button");b.textContent=label;b.onclick=()=>{set(get()===val?"":val);draw()};b.dataset.v=val;host.appendChild(b);return b}
const kb = [btn(document.getElementById("kinds"),"All items","",()=>kind,v=>kind=v)].concat(Object.keys(NAMES).map(k=>btn(document.getElementById("kinds"),NAMES[k],k,()=>kind,v=>kind=v)));
const rb = ["L","M","H"].map(r=>btn(document.getElementById("risks"),"Ad risk "+r,r,()=>risk,v=>risk=v));
function draw(){
  kb.forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.v===kind)));rb.forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.v===risk)));
  g.textContent="";
  DATA.filter(i=>(!kind||i.kind===kind)&&(!risk||i.risk===risk)).forEach(i=>{
    const c=document.createElement("button");c.className="c";c.setAttribute("aria-label",i.id+" "+NAMES[i.kind]+": "+i.cap);
    const im=document.createElement("img");im.loading="lazy";im.src=i.img;im.alt="";c.appendChild(im);
    const t=document.createElement("div");
    const b=document.createElement("b");b.textContent=i.id+" · "+NAMES[i.kind].toUpperCase();const rr=document.createElement("span");rr.className="r "+i.risk;rr.textContent="ad risk "+i.risk;b.appendChild(rr);
    const h=document.createElement("h3");h.textContent=i.cap;const s=document.createElement("small");s.textContent=i.place+" · "+i.score+"/12"+(i.fit?" · format fit":"");
    t.append(b,h,s);c.appendChild(t);c.onclick=()=>open(i);g.appendChild(c)});
}
function open(i){document.getElementById("di").src=i.img;document.getElementById("di").alt=i.cap;
  const t=document.getElementById("dt");t.textContent="";
  [["",i.id+" · "+NAMES[i.kind]+" — "+i.cap],["Art: ",i.art],["Why: ",i.why],["Notes: ",i.tm]].forEach(([k,v])=>{const p=document.createElement("p");p.style.margin="4px 0";if(k){const s=document.createElement("b");s.textContent=k;p.appendChild(s)}p.append(v);t.appendChild(p)});
  d.showModal()}
d.querySelector(".x").onclick=()=>d.close();d.addEventListener("click",e=>{if(e.target===d)d.close()});
draw();
</script></body></html>"""

def gallery():
    if os.path.isdir(GAL): shutil.rmtree(GAL)
    os.makedirs(os.path.join(GAL, "img"))
    data = []
    for i in D.IDEAS:
        src = os.path.join(ITEMS, i["kind"], "png", f'{i["id"]}-{i["slug"]}.png')
        n = f'{i["id"]}.jpg'
        im = Image.open(src).convert("RGB").resize((928, 608), Image.LANCZOS)
        im.save(os.path.join(GAL, "img", n), quality=82, optimize=True)
        data.append(dict(id=i["id"], kind=i["kind"], cap=i["cap"], place=i["place"], art=i["art"], why=i["why"], tm=i["tm"],
                         risk=i["risk"], score=sum(i["sc"]), fit=i["sc"][2] == 1, img="img/" + n))
    page = PAGE.replace("__DATA__", json.dumps(data)).replace("__NAMES__", json.dumps({k: KIND_NAME[k] for k in ORDER}))
    open(os.path.join(GAL, "index.html"), "w").write(page)
    print("gallery", len(data), "cards")

if __name__ == "__main__":
    md(); gallery()
