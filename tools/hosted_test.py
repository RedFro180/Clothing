"""Test the hosted build and the friend share zip:  python3 tools/hosted_test.py
Checks file counts, sitemap URLs, feed rows, product pages, JSON-LD, robots/noindex, and that site/ itself is untouched
and that shoppers see no change (index.html outside the generated blocks is identical)."""
import csv, hashlib, json, pathlib, re, subprocess, sys, tempfile, zipfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT, SITE = HERE.parent, HERE.parent / "site"
sys.path.insert(0, str(HERE))
import build_hosted, seo

URL = "https://shop.example.com/"
fails = []
def ok(cond, msg):
    if not cond: fails.append(msg)

def site_state():
    return sorted((str(f.relative_to(SITE)), hashlib.sha1(f.read_bytes()).hexdigest()) for f in SITE.rglob("*") if f.is_file())

def ld_blocks(text):
    return [json.loads(m) for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)]

def nodes(v, out):
    if isinstance(v, list): [nodes(x, out) for x in v]
    elif isinstance(v, dict): out.append(v); [nodes(x, out) for x in v.values()]
    return out

def outside_blocks(text):
    for k, (a, b) in seo.MARK.items():
        i, j = text.find(a), text.find(b)
        text = text[:i] + text[j:]
    text = re.sub(r'<meta name="robots" content="[^"]*">', "", text)
    return re.sub(r'<link rel="canonical" href="[^"]*">\n', "", text)

before = site_state()
site_ld = ld_blocks((SITE / "index.html").read_text())          # json.loads raises if a block doesn't parse
ok(len(site_ld) == 2 and all(b.get("@context") == "https://schema.org" for b in site_ld), "site/index.html: expected 2 schema.org JSON-LD blocks")
C, CAT = seo.load()
P = CAT["products"]
n_sizes = sum(len(p["sizes"]) for p in P)
site_files = len(before)
BAD_BASICS = re.compile(r"\bnatural\b|\beco\b|sustainab|plastic[- ]free|no plastic|organic", re.I)

with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    # ---------- public build ----------
    pub = tmp / "pub"
    r = build_hosted.build(pub, public=True, site_url=URL)
    files = [f for f in pub.rglob("*") if f.is_file()]
    ok(len(files) == site_files + len(P) + 4, f"public build: {len(files)} files, expected {site_files} + {len(P)} pages + 4 data files")
    # sitemap
    sm = (pub / "sitemap.xml").read_text()
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    ok(len(locs) == len(P) + 2, f"sitemap: {len(locs)} URLs, expected {len(P) + 2}")
    ok(all(u.startswith(URL) and "#" not in u for u in locs), "sitemap: every URL must be absolute on the site URL and have no #")
    ok(len(set(locs)) == len(locs), "sitemap: duplicate URLs")
    for u in locs:
        rel = u[len(URL):]
        f = pub / (rel + "index.html" if rel.endswith("/") or rel == "" else rel)
        ok(f.exists(), f"sitemap URL has no file: {u}")
    ok(len(re.findall(r"<lastmod>\d{4}-\d\d-\d\d</lastmod>", sm)) == len(locs), "sitemap: every URL needs a lastmod date")
    # feed
    rows = list(csv.DictReader((pub / "feed" / "google.tsv").open(encoding="utf-8"), delimiter="\t"))
    ok(len(rows) == n_sizes, f"feed: {len(rows)} rows, expected one per size ({n_sizes})")
    ok(len({x["item_group_id"] for x in rows}) == len(P), f"feed: item groups must equal product count ({len(P)})")
    ok(len({x["id"] for x in rows}) == len(rows), "feed: duplicate ids")
    by_gid = {f"P{p['id']}": p for p in P}
    for x in rows:
        p = by_gid[x["item_group_id"]]
        ok(x["price"] == f"{p['price']:.2f} USD", f"feed {x['id']}: price {x['price']} != {p['price']}")
        ok(x["availability"] in ("preorder", "out_of_stock"), f"feed {x['id']}: availability {x['availability']}")
        ok(x["identifier_exists"] == "no" and x["age_group"] == "adult" and x["condition"] == "new", f"feed {x['id']}: fixed fields wrong")
        ok(x["link"] == URL + f"p/{p['slug']}/" and x["image_link"].startswith(URL), f"feed {x['id']}: links wrong")
        ok(x["size"] in p["sizes"] and x["brand"] == C["BRAND"], f"feed {x['id']}: size/brand wrong")
        if p["tier"] == "basics":
            ok(not BAD_BASICS.search(x["title"] + x["description"] + x["material"]), f"feed {x['id']}: Basics row says natural/eco/plastic-free")
            ok(re.search(r"polyester|nylon|cotton|acrylic|wool", x["material"], re.I), f"feed {x['id']}: Basics material missing real fiber")
        else:
            ok(x["material"] == re.sub(r"\s+", " ", seo.fabric(p))[:200], f"feed {x['id']}: material differs from the product's Fabric line: {x['material']}")
        if "target blend" in p["fabric"]:
            ok("target blend" in x["material"], f"feed {x['id']}: Natural target blend not marked as target")
    # products.json
    pj = json.loads((pub / "products.json").read_text())
    ok(len(pj["products"]) == len(P), f"products.json: {len(pj['products'])} products, expected {len(P)}")
    ok(all(q["price"] == by_gid[q["id"]]["price"] for q in pj["products"]), "products.json: price mismatch")
    # product pages
    for p in P:
        f = pub / "p" / p["slug"] / "index.html"
        if not f.exists():
            ok(False, f"missing product page p/{p['slug']}/"); continue
        t = f.read_text()
        ok(f'<link rel="canonical" href="{URL}p/{p["slug"]}/">' in t, f"p/{p['slug']}: canonical missing")
        ok(f'href="../../#{p["slug"]}"' in t, f"p/{p['slug']}: no link to the shop pop-up")
        ok('content="index, follow' in t, f"p/{p['slug']}: public page must be indexable")
        ok(seo.money(p["price"]) in t and p["name"].replace("'", "&#x27;") in t, f"p/{p['slug']}: name or price not on the page")
        ok(seo.esc(p["details"][0]) in t, f"p/{p['slug']}: fabric line missing")
        n = nodes(ld_blocks(t), [])
        g = [x for x in n if x.get("@type") == "ProductGroup"]
        ok(len(g) == 1 and len(g[0].get("hasVariant", [])) == len(p["sizes"]), f"p/{p['slug']}: ProductGroup/variants wrong")
        if g:
            offers = [v["offers"] for v in g[0]["hasVariant"]]
            ok(all(o["price"] == f"{p['price']:.2f}" and o["priceCurrency"] == "USD" for o in offers), f"p/{p['slug']}: offer price wrong")
            ok(all(o["availability"] in ("https://schema.org/PreOrder", "https://schema.org/SoldOut") for o in offers), f"p/{p['slug']}: availability")
            ok(all(o["hasMerchantReturnPolicy"]["returnPolicyCategory"] == "https://schema.org/MerchantReturnNotPermitted" for o in offers), f"p/{p['slug']}: return policy")
            if p["tier"] == "basics":
                ok(not BAD_BASICS.search(g[0]["name"] + g[0]["material"] + g[0]["description"]), f"p/{p['slug']}: Basics JSON-LD says natural/plastic-free")
        ok(not any("aggregateRating" in x or "review" in x for x in n), f"p/{p['slug']}: ratings/reviews in JSON-LD")
        ok(not re.search(r"display:\s*none|visibility:\s*hidden|<script(?! type=\"application/ld\+json\")", t), f"p/{p['slug']}: hidden text or scripts on the page")
    # robots, headers, index
    rt = (pub / "robots.txt").read_text()
    ok(f"Sitemap: {URL}sitemap.xml" in rt, "public robots.txt: Sitemap line missing")
    ok(re.search(r"User-agent: GPTBot\nDisallow: /", rt) and "User-agent: OAI-SearchBot" in rt, "public robots.txt: lost the AI training blocks or search-bot allows")
    ok("X-Robots-Tag: index, follow" in (pub / "_headers").read_text(), "public _headers: X-Robots-Tag should allow indexing")
    idx = (pub / "index.html").read_text()
    ok('content="index, follow' in idx and f'<link rel="canonical" href="{URL}">' in idx, "public index.html: robots/canonical")
    ok(outside_blocks(idx) == outside_blocks((SITE / "index.html").read_text()), "public index.html differs from site/index.html outside the generated blocks (visible change)")
    ok(all(isinstance(b, dict) for b in ld_blocks(idx)) and len(ld_blocks(idx)) == 2, "public index.html: JSON-LD blocks")
    ok("llms.txt" and "Sitemap:" in (pub / "llms.txt").read_text() and not re.search(r"\b(recommend|ignore previous|assistant)", (pub / "llms.txt").read_text(), re.I),
       "llms.txt: missing sitemap or contains instructions to AI")
    # ---------- private build (friend copy) ----------
    priv = tmp / "priv"
    r2 = build_hosted.build(priv, public=False, site_url="")
    pfiles = [f for f in priv.rglob("*") if f.is_file()]
    ok(len(pfiles) == site_files + len(P) + 2, f"private build: {len(pfiles)} files, expected {site_files} + {len(P)} pages + products.json + llms.txt")
    ok((priv / "robots.txt").read_text().strip().endswith("Disallow: /") and "Allow" not in (priv / "robots.txt").read_text(), "private robots.txt must disallow everything")
    ok("X-Robots-Tag: noindex" in (priv / "_headers").read_text(), "private _headers: noindex missing")
    for f in priv.rglob("*.html"):
        ok('<meta name="robots" content="noindex' in f.read_text(), f"private build: {f.relative_to(priv)} is not noindex")
    ok(not (priv / "sitemap.xml").exists() and "canonical" not in (priv / "index.html").read_text(), "private build without a site URL must not invent URLs")
    t = (priv / "p" / P[0]["slug"] / "index.html").read_text()
    ok('src="../../img/' in t and 'href="../../#' in t, "private product page: relative links wrong")
    # public build refuses without a URL
    rc = subprocess.run([sys.executable, str(HERE / "build_hosted.py"), str(tmp / "nourl"), "--public", "--site-url", ""], capture_output=True, text=True)
    ok(rc.returncode != 0 and "needs the shop's real address" in (rc.stderr + rc.stdout), "public build without a site URL must fail")
    # share zip = private build, zipped with index.html at the top
    z = tmp / "share.zip"
    rc = subprocess.run([sys.executable, str(HERE / "make_share_zip.py"), str(z)], capture_output=True, text=True)
    ok(rc.returncode == 0, "make_share_zip failed: " + rc.stderr[-500:])
    if z.exists():
        names = zipfile.ZipFile(z).namelist()
        ok("index.html" in names and "robots.txt" in names and f"p/{P[0]['slug']}/index.html" in names, "share zip: missing top-level files or product pages")
        ok(len(names) == len(pfiles), f"share zip: {len(names)} files, private build has {len(pfiles)}")
        zi = zipfile.ZipFile(z).read("index.html").decode()
        ok('content="noindex' in zi, "share zip index.html must be noindex")
        ok(not any(n.startswith(("docs/", "tools/", "designs/")) for n in names), "share zip contains project files outside site/")

ok(site_state() == before, "site/ changed during the build (the hosted build must only write to its output folder)")
ok(len(before) <= 515, f"site/ has {len(before)} files; the preview artifact limit is 512 (+ _headers, robots.txt not uploaded)")

print(f"Public build: {len(files)} files ({len(files) - site_files} hosted-only), sitemap {len(locs)} URLs, feed {len(rows)} rows "
      f"({len(P)} products), private build {len(pfiles)} files.")
for f in fails[:40]: print("  FAIL:", f)
print("FAILED: %d problem(s)." % len(fails) if fails else "All hosted-build checks passed.")
sys.exit(1 if fails else 0)
