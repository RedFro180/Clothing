"""Machine-readable shop data for search engines and AI shopping tools (docs/intel/ai-shopping.md §2).

Everything here mirrors what shoppers already see (same price, fiber, policy text). Nothing is hidden, nothing is
aimed only at bots, no ratings or reviews are made up.

Used by:
  tools/build_site.py      fills marker blocks in site/index.html (Organization/WebSite + product JSON-LD, <noscript>
                           product list and policy facts) and pre-fills site/policies.html with config values.
                           `python3 tools/build_site.py --seo` does only this (no picture rebuild).
  tools/build_hosted.py    same blocks with absolute URLs, plus files that exist ONLY in the hosted build:
                           /p/<slug>/index.html, sitemap.xml, products.json, feed/google.tsv, llms.txt.
"""
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", "site"))
SCHEMA = "https://schema.org/"

# ---------- read config.js (a JS object literal with comments) without running JavaScript ----------
def parse_js_object(src, var):
    i = src.index(var)
    i = src.index("=", i) + 1
    pos = [i]
    def ws():
        while True:
            while pos[0] < len(src) and src[pos[0]] in " \t\r\n":
                pos[0] += 1
            if src.startswith("//", pos[0]):
                pos[0] = src.find("\n", pos[0])
                if pos[0] < 0: pos[0] = len(src)
            elif src.startswith("/*", pos[0]):
                pos[0] = src.index("*/", pos[0]) + 2
            else:
                return
    def value():
        ws(); c = src[pos[0]]
        if c == "{":
            pos[0] += 1; out = {}
            while True:
                ws()
                if src[pos[0]] == "}": pos[0] += 1; return out
                if src[pos[0]] in "\"'": k = string()
                else:
                    m = re.compile(r"[A-Za-z_$][\w$]*|\d+").match(src, pos[0]); k = m.group(0); pos[0] = m.end()
                ws(); assert src[pos[0]] == ":", f"config.js: expected ':' at {pos[0]}"; pos[0] += 1
                out[k] = value(); ws()
                if src[pos[0]] == ",": pos[0] += 1
        if c == "[":
            pos[0] += 1; out = []
            while True:
                ws()
                if src[pos[0]] == "]": pos[0] += 1; return out
                out.append(value()); ws()
                if src[pos[0]] == ",": pos[0] += 1
        if c in "\"'": return string()
        m = re.compile(r"-?\d+(\.\d+)?|true|false|null").match(src, pos[0])
        if not m: raise ValueError(f"config.js: can't read value at {pos[0]}: {src[pos[0]:pos[0] + 30]!r}")
        pos[0] = m.end(); t = m.group(0)
        if t in ("true", "false", "null"): return {"true": True, "false": False, "null": None}[t]
        return float(t) if "." in t else int(t)
    def string():
        q = src[pos[0]]; pos[0] += 1; out = []
        while src[pos[0]] != q:
            if src[pos[0]] == "\\":
                pos[0] += 1; e = src[pos[0]]
                if e == "u": out.append(chr(int(src[pos[0] + 1:pos[0] + 5], 16))); pos[0] += 4
                else: out.append({"n": "\n", "t": "\t", "r": "\r"}.get(e, e))
            else:
                out.append(src[pos[0]])
            pos[0] += 1
        pos[0] += 1
        return "".join(out)
    return value()

def load(site=SITE):
    with open(os.path.join(site, "config.js"), encoding="utf-8") as f:
        C = parse_js_object(f.read(), "window.SITE_CONFIG")
    with open(os.path.join(site, "products.js"), encoding="utf-8") as f:
        t = f.read()
    CAT = json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
    return C, CAT

# ---------- shared facts, worded like the visible site ----------
def cfg(C, k):
    v = C.get(k)
    return v.strip() if isinstance(v, str) else ""

def filled(v):            # "[country on blank label]" style placeholders are never shown or emitted
    return bool(v) and not re.search(r"\[|\]", v)

def money(n):
    return f"${n:,.0f}" if float(n).is_integer() else f"${n:,.2f}"

def site_url(C, override=None):
    u = (override if override is not None else cfg(C, "SITE_URL")).strip()
    if u and not u.endswith("/"): u += "/"
    return u

def real_email(C):
    e = cfg(C, "CONTACT_EMAIL")
    return e if re.match(r"^[^\s@]+@[^\s@]+\.[a-z]{2,}$", e, re.I) and not e.lower().endswith("example.com") else ""

def tier_names(C):
    T = C.get("TIER_NAMES") or {}
    return {k: (T.get(k).strip() if isinstance(T.get(k), str) and T.get(k).strip() else d) for k, d in (("natural", "Natural"), ("basics", "Common"))}

def ship_line(C):
    """Same wording as policies.js."""
    f, o, q = float(C.get("SHIPPING_FLAT") or 0), float(C.get("FREE_SHIP_OVER") or 0), float(C.get("FREE_SHIP_QTY") or 0)
    if not f: return "free"
    if o: return f"{money(f)} per order, free on orders of {money(o)} or more"
    if q: return f"{money(f)} per order, free on {q:g}+ items"
    return f"{money(f)} per order"

def ship_window(C):
    return cfg(C, "SHIP_WINDOW") or "We ship within 30 days of payment"     # policies.html fallback (FTC Mail Order Rule)

RETURNS_TEXT = ("All sales are final: no returns or exchanges for fit, color or change of mind. If we send the wrong item, "
                "or it arrives damaged, faulty or never arrives, email us within 7 days and we'll replace it or refund you.")

def window_days(text):
    """'Ships 4–6 weeks after payment' -> (28, 42). None if the text has no clear range."""
    m = re.search(r"(\d+)\s*(?:[–-]|to)\s*(\d+)\s*(business days|days|weeks)", text or "", re.I)
    if not m:
        m1 = re.search(r"within\s+(\d+)\s*(days|weeks)", text or "", re.I)
        if not m1: return None
        n = int(m1.group(1)) * (7 if m1.group(2).lower().startswith("week") else 1)
        return (0, n)
    k = 7 if m.group(3).lower().startswith("week") else 1
    return (int(m.group(1)) * k, int(m.group(2)) * k)

def both_tiers(CAT, typ):
    return all(any(p["type"] == typ and p.get("tier", "natural") == t for p in CAT["products"]) for t in ("natural", "basics"))

def line_label(p, CAT, C):
    """Item label as the shop shows it: 'Natural hoodie' / 'Basics hoodie' where both lines have the type, else 'Crew socks'..."""
    T = tier_names(C)
    if both_tiers(CAT, p["type"]):
        return f"{T[p.get('tier', 'natural')]} {p['typeLabel'].lower()}"
    return p["typeLabel"]

def title(p, CAT, C):
    return f"{p['name']} – {line_label(p, CAT, C)}"

def fabric(p):
    return re.sub(r"^Fabric:\s*", "", p.get("fabric") or (p.get("details") or [""])[0])

def origin(p, C):
    o = cfg(C, "ORIGIN_BASICS") if p.get("tier") == "basics" else cfg(C, "ORIGIN")
    return o if filled(o) else ""

def details(p, C):
    """Details exactly as the pop-up lists them (fabric first, then origin; Prop 65 only when the owner turns it on)."""
    d = list(p.get("details") or [])
    o = origin(p, C)
    if o: d.append(o)
    if p.get("tier") == "basics" and C.get("PROP65_SHOW") is True and cfg(C, "PROP65_WARNING"): d.append(cfg(C, "PROP65_WARNING"))
    return d

def fit_lines(p, C):
    key = p.get("chart") or p["type"]
    F, W = C.get("FIT") or {}, C.get("WEIGHT") or {}
    out = []
    if isinstance(F.get(key), str) and F[key].strip(): out.append(("Fit", F[key].strip()))
    if isinstance(W.get(key), str) and W[key].strip(): out.append(("Fabric weight", W[key].strip()))
    return out

def description(p, C):
    parts = [p.get("sub") or ""] + details(p, C) + [n for n in (p.get("notes") or []) if n not in (p.get("details") or [])]
    parts += [f"{k}: {v}" for k, v in fit_lines(p, C)]
    return " ".join(s if s.endswith((".", "!", "?")) else s + "." for s in parts if s)

def sold_out(p, C):
    so = C.get("SOLD_OUT") or {}
    return set(so.get(str(p["id"])) or so.get(p["id"]) or [])

def page_path(p): return f"p/{p['slug']}/"

# ---------- JSON-LD ----------
def org_nodes(C, base):
    """Organization, Brand, return policy, shipping, WebSite. base = '' gives page-relative URLs (resolved against the page)."""
    brand = cfg(C, "BRAND") or "Brand"
    org = {"@type": "Organization", "@id": base + "#org", "name": brand, "url": base or "./", "logo": base + "icon.svg",
           "brand": {"@id": base + "#brand"}, "hasMerchantReturnPolicy": {"@id": base + "#returns"}}
    if cfg(C, "BUSINESS_NAME"): org["legalName"] = cfg(C, "BUSINESS_NAME")
    if cfg(C, "BUSINESS_ADDRESS"): org["address"] = cfg(C, "BUSINESS_ADDRESS")
    if real_email(C): org["email"] = real_email(C)
    same = [cfg(C, k) for k in ("INSTAGRAM", "TIKTOK") if cfg(C, k).startswith("https://")]
    if same: org["sameAs"] = same
    return [org,
            {"@type": "Brand", "@id": base + "#brand", "name": brand},
            returns_node(C, base)] + ([shipping_node(C, base)] if has_shipping(C) else []) + [
            dict(audience(), **{"@id": base + "#adults"}),
            {"@type": "WebSite", "@id": base + "#site", "name": brand, "url": base or "./", "publisher": {"@id": base + "#org"}}]

def returns_node(C, base):
    return {"@type": "MerchantReturnPolicy", "@id": base + "#returns", "applicableCountry": "US", "returnPolicyCountry": "US",
            "returnPolicyCategory": SCHEMA + "MerchantReturnNotPermitted", "merchantReturnLink": base + "policies.html#returns",
            "description": RETURNS_TEXT}

def has_shipping(C):
    """SHIPPING_FLAT left blank = not decided yet: emit no shipping data rather than a made-up $0."""
    v = C.get("SHIPPING_FLAT")
    return isinstance(v, (int, float)) and not isinstance(v, bool) or (isinstance(v, str) and re.fullmatch(r"\s*\d+(\.\d+)?\s*", v) is not None)

def shipping_node(C, base):
    cur = cfg(C, "CURRENCY") or "USD"
    n = {"@type": "OfferShippingDetails", "@id": base + "#ship",
         "description": f"Shipping: {ship_line(C)}. United States only. {ship_window(C)}.",
         "shippingRate": {"@type": "MonetaryAmount", "value": f"{float(C.get('SHIPPING_FLAT') or 0):.2f}", "currency": cur},
         "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "US"}}
    days = window_days(cfg(C, "SHIP_WINDOW"))          # only when the owner has set a real ship time
    if days:
        n["deliveryTime"] = {"@type": "ShippingDeliveryTime",
                             "handlingTime": {"@type": "QuantitativeValue", "minValue": days[0], "maxValue": days[1], "unitCode": "DAY"}}
    return n

def abs_img(base, src, prefix=""):
    return (base + src) if base else prefix + src

def offer(p, C, base, url, size=None, refs=True):
    out = sold_out(p, C)
    avail = "SoldOut" if (size in out if size else out >= set(p["sizes"])) else "PreOrder"
    o = {"@type": "Offer", "url": url, "price": f"{p['price']:.2f}", "priceCurrency": cfg(C, "CURRENCY") or "USD",
         "availability": SCHEMA + avail, "itemCondition": SCHEMA + "NewCondition", "seller": {"@id": base + "#org"}}
    if refs:
        o["hasMerchantReturnPolicy"] = {"@id": base + "#returns"}
        if has_shipping(C): o["shippingDetails"] = {"@id": base + "#ship"}
    else:
        o["hasMerchantReturnPolicy"] = returns_node(C, base)
        if has_shipping(C): o["shippingDetails"] = shipping_node(C, base)
    return o

def audience():
    # adult sizes only, not made for children (policies.html); Google's "adult" age group = 13+
    return {"@type": "PeopleAudience", "suggestedGender": "unisex", "suggestedMinAge": 13}

def product_group(p, CAT, C, base, full, img_prefix=""):
    """full=False: compact group-level offer (index.html). full=True: one Product per size under hasVariant (/p/ pages)."""
    url = base + page_path(p) if base else page_path(p)
    if not full:      # compact summary for index.html (keeps the page small); the full record is on the /p/ page
        return {"@type": "ProductGroup", "productGroupID": f"P{p['id']}", "name": title(p, CAT, C), "url": url,
                "image": abs_img(base, p["imgs"][0]["src"], img_prefix), "material": fabric(p),
                "color": p.get("colorNote") or p["color"], "size": p["sizes"], "brand": {"@id": base + "#brand"},
                "audience": {"@id": base + "#adults"},
                "offers": {"@type": "Offer", "price": f"{p['price']:.2f}", "priceCurrency": cfg(C, "CURRENCY") or "USD",
                           "availability": offer(p, C, base, url)["availability"]}}
    g = {"@type": "ProductGroup", "@id": url + "#group", "productGroupID": f"P{p['id']}", "name": title(p, CAT, C), "url": url,
         "image": [abs_img(base, im["src"], img_prefix) for im in p["imgs"]],
         "material": fabric(p), "color": p.get("colorNote") or p["color"], "brand": {"@id": base + "#brand"},
         "audience": audience(), "category": line_label(p, CAT, C), "variesBy": [SCHEMA + "size"]}
    g["description"] = description(p, C)
    g["hasVariant"] = [{"@type": "Product", "sku": f"P{p['id']}-{s.replace('/', '')}", "name": f"{title(p, CAT, C)}, {s}",
                        "size": s, "color": g["color"], "material": g["material"], "image": g["image"][0],
                        "offers": offer(p, C, base, url, s, refs=False)} for s in p["sizes"]]
    return g

def ld_script(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return f'<script type="application/ld+json">{s}</script>'

# ---------- index.html blocks ----------
def esc(s): return html.escape(str(s), quote=True)

def noscript_block(C, CAT, base=""):
    T = tier_names(C)
    email = real_email(C)
    rows = []
    for p in CAT["products"]:
        href = (base + page_path(p)) if base else page_path(p)
        rows.append(f'<li><a href="{esc(href)}">{esc(title(p, CAT, C))}</a>: {esc(T[p.get("tier", "natural")])} line, '
                    f'{esc(fabric(p))}, {esc(p.get("colorNote") or p["color"])}, {esc(money(p["price"]))}, preorder</li>')
    facts = [f"Shipping: {ship_line(C)}. United States only.", f"{ship_window(C)}.",
             RETURNS_TEXT, "Prices in US dollars. No payment now: send a preorder request and we email a ship date and payment link."]
    contact = f' Email: <a href="mailto:{esc(email)}">{esc(email)}</a>.' if email else ""
    return ("<noscript><div class=\"noscript\">\n<p>This shop needs JavaScript to show products. Turn it on, or email us to order."
            f"{contact}</p>\n<ul>" + "".join(f"<li>{esc(f)}</li>" for f in facts) + "</ul>\n"
            f'<p><a href="{esc(base + "policies.html" if base else "policies.html")}">Policies: terms, shipping, returns, privacy</a></p>\n'
            f"<h2>All products ({len(CAT['products'])})</h2>\n<ul>\n" + "\n".join(rows) + "\n</ul>\n</div></noscript>")

MARK = {"org": ("<!-- seo:org:start (generated by tools/build_site.py from config.js; do not edit) -->", "<!-- seo:org:end -->"),
        "products": ("<!-- seo:products:start (generated by tools/build_site.py from products.js; do not edit) -->", "<!-- seo:products:end -->"),
        "noscript": ("<!-- seo:noscript:start (generated by tools/build_site.py; shown only with JavaScript off) -->", "<!-- seo:noscript:end -->")}

def put_block(text, key, body):
    a, b = MARK[key]
    i, j = text.find(a), text.find(b)
    if i < 0 or j < 0:
        raise SystemExit(f"index.html: marker {a[:22]}... not found")
    return text[:i + len(a)] + "\n" + body + "\n" + text[j:]

def fill_index(text, C, CAT, base=""):
    text = put_block(text, "org", ld_script({"@context": "https://schema.org", "@graph": org_nodes(C, base)}))
    text = put_block(text, "products", ld_script({"@context": "https://schema.org",
                                                  "@graph": [product_group(p, CAT, C, base, False) for p in CAT["products"]]}))
    text = put_block(text, "noscript", noscript_block(C, CAT))      # plain relative links: work on any host
    return text

def fill_policies(text, C):
    """Write the values policies.js would fill straight into the HTML (crawlers without JavaScript see them; people see no change)."""
    T = tier_names(C)
    def fill(pattern, value):
        nonlocal text
        text = re.sub(r'(<(span|strong|a)\b[^>]*?' + pattern + r'[^>]*>)[^<]*(</\2>)', lambda m: m.group(1) + esc(value) + m.group(3), text)
    for m in set(re.findall(r'data-c="([A-Z_]+)" data-fallback="([^"]*)"', text)):
        fill(f'data-c="{m[0]}" data-fallback="{re.escape(m[1])}"', cfg(C, m[0]) or html.unescape(m[1]))
    fill(r"data-ship-line", ship_line(C))
    fill(r"data-brand", cfg(C, "BRAND") or "Brand")
    fill(r'data-tier="natural"', T["natural"]); fill(r'data-tier="basics"', T["basics"])
    ob = cfg(C, "ORIGIN_BASICS")
    fill(r"data-origin-basics", ob if filled(ob) else "shown on each product and label")
    fill(r"data-contact", cfg(C, "CONTACT_EMAIL") or "(email to be set)")
    text = re.sub(r"<title>Policies \| [^<]*</title>", lambda m: f"<title>Policies | {esc(cfg(C, 'BRAND') or 'Brand')}</title>", text)
    return text

def write_site(site=SITE):
    """Called by build_site.py: refresh the generated blocks in site/index.html and site/policies.html."""
    C, CAT = load(site)
    base = site_url(C)
    for name, fn in (("index.html", lambda t: fill_index(t, C, CAT, base)), ("policies.html", lambda t: fill_policies(t, C))):
        path = os.path.join(site, name)
        with open(path, encoding="utf-8") as f: old = f.read()
        new = fn(old)
        if new != old:
            with open(path, "w", encoding="utf-8") as f: f.write(new)
    return os.path.getsize(os.path.join(site, "index.html"))
