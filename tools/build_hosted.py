"""Build the hosted copy of the shop: site/ plus files that exist ONLY in the hosted build (not in site/, which has to
stay within the preview artifact's 512-file limit).

    python3 tools/build_hosted.py OUT_DIR                     private copy (noindex), like the friend share zip
    python3 tools/build_hosted.py OUT_DIR --public            real public deploy: indexable, needs SITE_URL
    python3 tools/build_hosted.py OUT_DIR --public --site-url https://yourbrand.com

Adds (docs/intel/ai-shopping.md §2):
  p/<slug>/index.html   one plain page per product (design + item type + line): same facts as the shop pop-up, a
                        "View in shop" link to /#slug, canonical URL and full ProductGroup JSON-LD (one Product per size).
                        Same page for people and bots (no cloaking, no redirects).
  sitemap.xml           /, /policies.html and every /p/<slug>/ (needs a site URL; skipped without one)
  feed/google.tsv       Google Merchant Center format, one row per size (needs a site URL; skipped without one)
  products.json         the catalog as plain data (fiber, price, sizes, line, policy facts)
  llms.txt              short factual summary + links (no instructions to AI)
  robots.txt            public: site/robots.txt + Sitemap line. Private: Disallow everything.
Private builds also set noindex on every page and in _headers (make_share_zip.py uses this).
"""
import argparse, csv, datetime, html, io, json, os, pathlib, re, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import seo

SITE = HERE.parent / "site"
NOINDEX = "noindex, nofollow, noarchive, noai, noimageai"
INDEX = "index, follow, noai, noimageai"          # same as site/index.html
esc = seo.esc

PAGE_CSS = """body{margin:0;background:#15120f;color:#ece6db;font:16px/1.5 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
a{color:#e9b8a4}header,main,footer{max-width:960px;margin:0 auto;padding:16px 20px}header a{font-weight:700;font-size:20px;text-decoration:none;color:#ece6db}
.pics{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px;margin:16px 0}
.pics img{width:100%;height:auto;background:#e8e2d6;border-radius:12px}.price{font-size:22px;font-weight:700;margin:4px 0}
.meta{color:#b8ad9c;font-size:14px}.btn{display:inline-block;margin:12px 0;padding:12px 22px;border-radius:999px;background:#8f2a25;color:#fff;text-decoration:none;font-weight:600}
li{margin:4px 0}footer{color:#9a9083;font-size:14px}"""

def date_of(path):
    return datetime.date.fromtimestamp(os.path.getmtime(path)).isoformat()

def product_page(p, CAT, C, base, robots, by_design):
    """base: absolute site URL ('https://shop/') or '../../' when no URL is set; used for canonical/og/JSON-LD.
    Links and pictures in the page itself are always relative (R), so the build works on any host or preview URL."""
    R = "../../"
    T = seo.tier_names(C)
    brand = seo.cfg(C, "BRAND") or "Brand"
    url = base + seo.page_path(p)
    t = seo.title(p, CAT, C)
    sizes_out = seo.sold_out(p, C)
    graph = seo.org_nodes(C, base) + [seo.product_group(p, CAT, C, base, True)]
    sw = seo.cfg(C, "SHIP_WINDOW")
    fab = seo.fabric(p)      # keep "target blend" wherever the shop says so; drop only the long label note
    fab_short = re.sub(r"\s*\(.*?\)\s*", " ", fab).strip() + (" (target blend)" if "target blend" in fab else "")
    desc = f"{t}. {T[p.get('tier', 'natural')]} line, {fab_short}. {seo.money(p['price'])}, preorder. All sales final."
    head = [f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">',
            f"<title>{esc(t)} | {esc(brand)}</title>", f'<meta name="description" content="{esc(desc)}">',
            f'<meta name="robots" content="{robots}">', f'<link rel="icon" href="{R}icon.svg" type="image/svg+xml">']
    if base.startswith("https://"):
        head += [f'<link rel="canonical" href="{esc(url)}">', f'<meta property="og:url" content="{esc(url)}">']
    head += ['<meta property="og:type" content="product">', f'<meta property="og:title" content="{esc(t)}">',
             f'<meta property="og:description" content="{esc(desc)}">', f'<meta property="og:image" content="{esc(base)}share.png">',
             f"<style>{PAGE_CSS}</style>", seo.ld_script({"@context": "https://schema.org", "@graph": graph}), "</head>"]
    meta = " · ".join(x for x in [f"{T[p.get('tier', 'natural')]} line", CAT["themes"].get(p["theme"], ""), p.get("placement", "")] if x)
    ship = "Shipping: " + seo.ship_line(C) + ". United States only." + (f" {sw}." if sw else f" {seo.ship_window(C)}.")
    sizes = ", ".join(s + (" (sold out)" if s in sizes_out else "") for s in p["sizes"])
    pics = "".join(f'<img src="{esc(R + im["src"])}" alt="{esc(im["alt"])}" width="400" height="400" loading="lazy">' for im in p["imgs"])
    also = [q for q in by_design.get(p["design"], []) if q["id"] != p["id"]]
    body = [f'<body>\n<header><a href="{R}">{esc(brand)}</a></header>\n<main>',
            f'<p class="meta">{esc(meta)}</p>', f"<h1>{esc(p['name'])}</h1>"]
    if p.get("sub"): body.append(f"<p>{esc(p['sub'])}</p>")
    body += [f'<p class="price">{esc(seo.money(p["price"]))} <span class="meta">({esc(seo.cfg(C, "CURRENCY") or "USD")}, preorder: no charge until we confirm a ship date)</span></p>',
             f"<p>{esc(seo.line_label(p, CAT, C))} · {esc(fab_short)}</p>",
             f"<p>{esc(ship)}</p>", f"<p>Sizes: {esc(sizes)}</p>"]
    for k, v in seo.fit_lines(p, C): body.append(f"<p>{esc(k)}: {esc(v)}</p>")
    body.append(f'<p><a class="btn" href="{R}#{esc(p["slug"])}">View in shop and preorder</a></p>')
    body.append(f'<div class="pics">{pics}</div>')
    body.append("<h2>Details</h2>\n<ul>" + "".join(f"<li>{esc(d)}</li>" for d in seo.details(p, C)) + "</ul>")
    notes = [n for n in (p.get("notes") or []) if n not in seo.details(p, C)]
    if notes: body.append("<h2>Good to know</h2>\n<ul>" + "".join(f"<li>{esc(n)}</li>" for n in notes) + "</ul>")
    if also:
        body.append("<h2>Also in this design</h2>\n<ul>" + "".join(
            f'<li><a href="{esc(R + seo.page_path(q))}">{esc(seo.line_label(q, CAT, C))}</a>, {esc(seo.money(q["price"]))}</li>' for q in also) + "</ul>")
    body.append(f"<h2>Returns</h2>\n<p>{esc(seo.RETURNS_TEXT)} <a href=\"{R}policies.html#returns\">Full policies</a>.</p>")
    body.append("</main>\n<footer><p>If it's more than a joke tonight: call or text <strong>988</strong> (US Suicide &amp; Crisis Lifeline), or text <strong>HOME</strong> to <strong>741741</strong>.</p>"
                f'<p><a href="{R}">Shop</a> · <a href="{R}policies.html">Policies</a></p></footer>\n</body>\n</html>\n')
    return "\n".join(head + body)

def feed_rows(C, CAT, base):
    T = seo.tier_names(C)
    cur = seo.cfg(C, "CURRENCY") or "USD"
    flat = float(C.get("SHIPPING_FLAT") or 0)
    cols = ["id", "item_group_id", "title", "description", "link", "image_link", "additional_image_link", "availability", "price",
            "brand", "condition", "identifier_exists", "gender", "age_group", "color", "size", "size_system", "material",
            "product_type", "shipping"]
    rows = []
    clean = lambda s: re.sub(r"\s+", " ", str(s)).strip()
    for p in CAT["products"]:
        out = seo.sold_out(p, C)
        imgs = [base + im["src"] for im in p["imgs"]]
        for s in p["sizes"]:
            rows.append({"id": f"P{p['id']}-{s.replace('/', '')}", "item_group_id": f"P{p['id']}", "title": clean(seo.title(p, CAT, C))[:150],
                         "description": clean(seo.description(p, C))[:5000], "link": base + seo.page_path(p),
                         "image_link": imgs[0], "additional_image_link": ",".join(imgs[1:11]),
                         "availability": "out_of_stock" if s in out else "preorder", "price": f"{p['price']:.2f} {cur}",
                         "brand": seo.cfg(C, "BRAND") or "Brand", "condition": "new", "identifier_exists": "no", "gender": "unisex",
                         "age_group": "adult", "color": p["color"], "size": s, "size_system": "US", "material": clean(seo.fabric(p))[:200],
                         "product_type": f"{T[p.get('tier', 'natural')]} > {p['typeLabel']}", "shipping": f"US:::{flat:.2f} {cur}" if seo.has_shipping(C) else ""})
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    w.writeheader(); w.writerows(rows)
    return buf.getvalue(), len(rows)

def products_json(C, CAT, base):
    T = seo.tier_names(C)
    return {"brand": seo.cfg(C, "BRAND") or "Brand", "shop": base or "./", "currency": seo.cfg(C, "CURRENCY") or "USD",
            "generated": datetime.date.today().isoformat(),
            "policies": {"returns": seo.RETURNS_TEXT, "shipping": seo.ship_line(C), "ship_window": seo.ship_window(C),
                         "ships_to": ["US"], "payment": "Preorder request only: no payment on the site; we email a ship date and payment link.",
                         "url": base + "policies.html"},
            "lines": {"natural": T["natural"], "basics": T["basics"]},
            "products": [{"id": f"P{p['id']}", "slug": p["slug"], "url": base + seo.page_path(p), "shop_link": f"{base or './'}#{p['slug']}",
                          "title": seo.title(p, CAT, C), "name": p["name"], "line": T[p.get("tier", "natural")], "type": p["typeLabel"],
                          "price": p["price"], "availability": "preorder", "sizes": p["sizes"],
                          "sold_out_sizes": sorted(seo.sold_out(p, C)), "color": p.get("colorNote") or p["color"],
                          "fabric": seo.fabric(p), "placement": p.get("placement", ""), "details": seo.details(p, C),
                          "notes": p.get("notes") or [], "fit": dict(seo.fit_lines(p, C)),
                          "images": [{"url": base + im["src"], "alt": im["alt"]} for im in p["imgs"]]} for p in CAT["products"]]}

def llms_txt(C, CAT, base, has_sitemap):
    T = seo.tier_names(C)
    root = base or "./"
    lines = [f"# {seo.cfg(C, 'BRAND') or 'Brand'}", "",
             f"> Dark-humor clothing in two lines. {T['natural']} line: hemp, cotton and merino wool, natural dyes, no plastic in the "
             f"fabric, rib, thread, drawcords, labels or print. {T['basics']} line: lower price, cotton/polyester with plastic-based "
             "prints (plastisol or full-color DTF/DTG); hoodie 80% cotton / 20% polyester, tee 100% cotton. Exact fiber content is on each product page.",
             "", "Preorder requests only: the site takes no payment. We email a ship date and payment link.", "",
             f"- Shop: {root}", f"- Product data (JSON): {base}products.json"]
    if has_sitemap: lines.append(f"- Sitemap: {base}sitemap.xml")
    lines += [f"- Policies: {base}policies.html (all sales final; wrong, lost or damaged items fixed if you email within 7 days; "
              f"shipping {seo.ship_line(C)}; US only; {seo.ship_window(C)[:1].lower() + seo.ship_window(C)[1:]})", "", "## Products", ""]
    lines += [f"- [{seo.title(p, CAT, C)}]({base}{seo.page_path(p)}): {seo.money(p['price'])}, {T[p.get('tier', 'natural')]} line, {seo.fabric(p)}"
              for p in CAT["products"]]
    return "\n".join(lines) + "\n"

def sitemap(C, CAT, base, dst):
    d_prod, d_idx, d_pol = date_of(dst / "products.js"), date_of(SITE / "index.html"), date_of(SITE / "policies.html")
    urls = [(base, d_idx), (base + "policies.html", d_pol)] + [(base + seo.page_path(p), d_prod) for p in CAT["products"]]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"  <url><loc>{html.escape(u)}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n"), len(urls)

def set_robots_meta(text, value, where):
    text, n = re.subn(r'<meta name="robots" content="[^"]*">', f'<meta name="robots" content="{value}">', text)
    if n != 1: sys.exit(f"{where}: robots meta tag not found; not building.")
    return text

def build(dst, public=False, site_url=None):
    """Copy site/ to dst (must not exist) and add the hosted-only files. Returns a summary dict."""
    dst = pathlib.Path(dst)
    shutil.copytree(SITE, dst)
    C, CAT = seo.load(str(dst))
    base = seo.site_url(C, site_url)
    if base and not re.match(r"^https://[^/\s]+\.[^/\s]+/", base):
        sys.exit(f"Site URL must look like https://yourbrand.com (got {base!r}).")
    if public and not base:
        sys.exit("A public build needs the shop's real address: set SITE_URL in site/config.js or pass --site-url https://...")
    robots = INDEX if public else NOINDEX
    warn = []
    # index.html + policies.html: generated blocks with absolute URLs when known
    idx = (dst / "index.html").read_text(encoding="utf-8")
    idx = set_robots_meta(seo.fill_index(idx, C, CAT, base), robots, "index.html")
    pol = set_robots_meta(seo.fill_policies((dst / "policies.html").read_text(encoding="utf-8"), C), robots, "policies.html")
    if base:
        idx = idx.replace("</head>", f'<link rel="canonical" href="{esc(base)}">\n</head>', 1)
        pol = pol.replace("</head>", f'<link rel="canonical" href="{esc(base)}policies.html">\n</head>', 1)
    (dst / "index.html").write_text(idx, encoding="utf-8")
    (dst / "policies.html").write_text(pol, encoding="utf-8")
    # product pages
    by_design = {}
    for p in CAT["products"]: by_design.setdefault(p["design"], []).append(p)
    for p in CAT["products"]:
        d = dst / "p" / p["slug"]
        d.mkdir(parents=True, exist_ok=False)          # duplicate slug = error
        (d / "index.html").write_text(product_page(p, CAT, C, base or "../../", robots, by_design), encoding="utf-8")
    # data files
    (dst / "products.json").write_text(json.dumps(products_json(C, CAT, base), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n_urls = n_rows = 0
    if base:
        sm, n_urls = sitemap(C, CAT, base, dst)
        (dst / "sitemap.xml").write_text(sm, encoding="utf-8")
        (dst / "feed").mkdir()
        tsv, n_rows = feed_rows(C, CAT, base)
        (dst / "feed" / "google.tsv").write_text(tsv, encoding="utf-8")
    else:
        warn.append("No SITE_URL: sitemap.xml and feed/google.tsv skipped (both need full https:// links).")
    (dst / "llms.txt").write_text(llms_txt(C, CAT, base, bool(base)), encoding="utf-8")
    # robots.txt + headers
    if public:
        rt = (SITE / "robots.txt").read_text(encoding="utf-8").rstrip("\n")
        (dst / "robots.txt").write_text(rt + f"\n\nSitemap: {base}sitemap.xml\n", encoding="utf-8")
    else:
        (dst / "robots.txt").write_text("# Private preview: not for search engines or AI crawlers.\nUser-agent: *\nDisallow: /\n", encoding="utf-8")
    hdr = (dst / "_headers").read_text(encoding="utf-8")
    hdr, n = re.subn(r"X-Robots-Tag: [^\n]*", f"X-Robots-Tag: {robots}", hdr)
    if n != 1: sys.exit("_headers: X-Robots-Tag line not found; not building.")
    hdr = hdr.rstrip("\n") + ("\n/feed/*\n  Content-Type: text/tab-separated-values; charset=utf-8\n  Cache-Control: no-cache\n"
                              "/products.json\n  Cache-Control: no-cache\n")
    (dst / "_headers").write_text(hdr, encoding="utf-8")
    if seo.cfg(C, "BRAND") in ("", "Brand Name"): warn.append('BRAND is still the placeholder "Brand Name" (it appears in the data as-is).')
    if not seo.real_email(C): warn.append("CONTACT_EMAIL is the example address, so no email is given in the structured data.")
    if not seo.cfg(C, "SHIP_WINDOW"): warn.append("SHIP_WINDOW is empty: no handling time in the shipping data (the 30-day fallback text is used).")
    files = sum(1 for f in dst.rglob("*") if f.is_file())
    return {"files": files, "site_files": sum(1 for f in SITE.rglob("*") if f.is_file()), "pages": len(CAT["products"]),
            "sitemap_urls": n_urls, "feed_rows": n_rows, "public": public, "base": base, "warnings": warn}

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out"); ap.add_argument("--public", action="store_true"); ap.add_argument("--site-url")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    if out.exists():
        if not (out / "index.html").exists() or not (out / "products.js").exists():
            sys.exit(f"{out} exists and doesn't look like an earlier build; not deleting it.")
        shutil.rmtree(out)
    r = build(out, a.public, a.site_url)
    for w in r["warnings"]: print("  warning:", w)
    print(f"Built {out}: {r['files']} files ({r['site_files']} from site/ + {r['files'] - r['site_files']} hosted-only), "
          f"{r['pages']} product pages, sitemap {r['sitemap_urls']} URLs, feed {r['feed_rows']} rows, "
          + ("PUBLIC (indexable)" if r["public"] else "private (noindex)"))

if __name__ == "__main__":
    main()
