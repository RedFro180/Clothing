"""Build the storefront data and product images.
Run: python3 tools/build_site.py
Writes site/img/*.svg (clean product mockups) and site/products.js (all product data), then fills the generated
search/AI blocks in site/index.html and site/policies.html (tools/seo.py).
`python3 tools/build_site.py --seo` refreshes only those blocks from the current products.js + config.js (no pictures).
Edit FEATURED, PRICE and TYPES/ITEMS here; edit brand name, labels and form settings in site/config.js."""
import os, sys, json, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import svgs_dark as S
import items as I
import seo

SITE = os.path.normpath(os.path.join(HERE, "..", "site"))
IMG = os.path.join(SITE, "img")
PHOTOS = os.path.join(SITE, "photos")   # drop real photos here as NN-anything.jpg (e.g. 11-front.jpg); they show first

# The shop carries only these designs (owner decision 2026-11-30), each on every item in both lines.
DESIGNS = []                  # 2026-12-07: the old generated designs (11, 66, 105) are off the shop; only the owner's own art is sold
# The spinning ring at the top, in order: (picture kind, design number). A mix of the 3 designs across item types.
# Swap for real best sellers once orders exist.
FEATURED = []                 # (kind, design) pairs for the generated designs (none left)
def feat(kind, num): return FEATURED.index((kind, num)) + 1 if (kind, num) in FEATURED else None
# The ring now shows the owner's art, by product slug, in this order (a mix of item types and both lines).
FEATURED_SLUGS = ["load-bearing-natural", "my-worries-have-unionized", "head-office", "running-on-whats-left",
                  "warm-skull-drafty-soul", "the-bones-are-fine", "the-knees-are-in-negotiations", "the-footnotes-are-mostly-bones"]
PRICE = 150          # hoodie price, USD (docs/margin-model.xlsx: ~52% margin at $150, US conventional)
SIZES = ["S", "M", "L", "XL", "2XL", "3XL", "4XL"]

# Item types (docs/other-products.md). Live types get products; the rest show as "coming soon".
# id, menu label, singular word, plural word, price (one price per type), live
TYPES = [
    ("hoodie", "Hoodies", "hoodie", "hoodies", PRICE, True),
    ("tee", "Tees", "tee", "tees", 60, True),
    ("hats", "Hats", "hat", "hats", 60, True),
    ("underwear", "Underwear", "pair of boxers", "boxers", 38, True),
    ("socks", "Socks", "pair of socks", "socks", 24, True),
    ("sweatpants", "Sweatpants", "pair of sweatpants", "sweatpants", 140, True),
]
TPRICE = {t[0]: t[4] for t in TYPES}
NATURAL_DYE = "Natural-dye prints and colors are softer and less sharp than plastic-based prints, vary from piece to piece, and fade gradually with sun and washing"
PREORDER = "Preorder: no charge until we confirm a ship date"
HOODIE_DETAILS = ["~30% hemp / 70% cotton brushed fleece, heavyweight", "Cotton rib, thread, drawcord and labels. No plastic."]
# Non-hoodie items: picture kind (tools/items.py), product type, name suffix, sizes, placement, details, notes[, price if not the type's price]
ITEMS = [
    ("tee", "tee", "Tee", SIZES, None,
     ["30% hemp / 70% cotton jersey, heavyweight", "Cotton rib collar, cotton thread and labels. No plastic.",
      "The collar has no spandex, so it can relax over time"], ["All sales final: check the size guide"]),
    ("hats-beanie", "hats", "Beanie", ["One size"], "Embroidered cotton patch on the cuff",
     ["100% cotton or merino rib knit, cuffed", "Cotton patch, cotton thread and label. No plastic.", "Stretches to fit most heads"],
     ["All sales final"]),
    ("hats-cap", "hats", "Dad cap", ["One size"], "Embroidered front",
     ["100% cotton twill, unstructured", "Cotton sweatband and thread, cardboard brim (no plastic), brass buckle strap",
      "Adjustable strap, fits most heads"], ["All sales final"]),
    ("underwear", "underwear", "Boxers", ["S", "M", "L", "XL", "2XL"], "Leg print + printed cotton waistband",
     ["100% woven cotton boxers, loose fit", "Waistband: natural rubber elastic inside a printed cotton casing. No plastic, no spandex.",
      "Line dry or tumble low: heat wears out natural rubber faster"],
     ["Contains natural rubber latex (not for latex allergies)", "Final sale (hygiene)"]),
    ("socks", "socks", "Crew socks", ["S/M", "L/XL"], "Design knitted in",
     ["Cotton or merino crew sock, knitted with the design in it", "No nylon or spandex. No plastic."],
     ["No nylon or spandex: they slide more and wear faster at heel and toe", "Final sale (hygiene)"]),
    ("sweatpants", "sweatpants", "Sweatpants", SIZES, "Print on the left thigh",
     ["~30% hemp / 70% cotton brushed fleece, same as the hoodies", "Heavy cotton rib cuffs, cotton drawcord, cotton thread and labels",
      "Waist: natural rubber elastic inside a cotton casing. No plastic, no spandex.", "Line dry or tumble low: heat wears out natural rubber faster"],
     ["Contains natural rubber latex (not for latex allergies)", "All sales final: check the size guide"]),
    ("socks-ankle", "socks", "Ankle socks", ["S/M", "L/XL"], "Design knitted in at the ankle",
     ["Quarter height: just above the ankle bone", "Cotton or merino, knitted with the design in it", "No nylon or spandex. No plastic."],
     ["No spandex: may slip a little in low shoes and wears faster at heel and toe", "Final sale (hygiene)"], 16),
]
SINGULAR = {t[0]: t[2] for t in TYPES}

# Exact fiber content for the "Fabric" line shown first in every product's Details (FTC Textile Rule style:
# generic fiber names, percent by weight, largest first). Natural-line blends are targets until the fabric is bought.
TARGET = " (target blend; final % on the sewn-in label)"
FABRIC = {"hoodie": "Fabric: 70% Cotton, 30% Hemp" + TARGET, "tee": "Fabric: 70% Cotton, 30% Hemp" + TARGET,
          "sweatpants": "Fabric: 70% Cotton, 30% Hemp" + TARGET,
          "hats-beanie": "Fabric: 100% Cotton or 100% Merino Wool (final choice on the label)", "hats-cap": "Fabric: 100% Cotton",
          "underwear": "Fabric: 100% Cotton (waistband: natural rubber inside a cotton casing)",
          "socks": "Fabric: Cotton or Merino Wool (exact % on the label)", "socks-ankle": "Fabric: Cotton or Merino Wool (exact % on the label)"}

# ---------- Basics line (docs/value-line.md, docs/value-line-manufacturing.md) ----------
# Lower-price line on ready-made blanks with a 1-color plastisol print. Polyester and plastisol are allowed here, so
# NOTHING on these products may say natural, eco, sustainable or plastic-free (FTC Green Guides).
# Same 3 designs as the Natural line; Basics reuse the Natural pictures of the same design (no new files).
BASICS_HOODIES = DESIGNS
BASICS_TEES = DESIGNS
BASICS_PRICE = {"hoodie": 70, "tee": 35}
BASICS_SIZES = ["S", "M", "L", "XL", "2XL", "3XL"]
FULL_COLOR = "Print: full-color DTF or DTG print (plastic-based ink)"
PLASTISOL = "Print: 1-color plastisol screen print (plastisol is a PVC-based ink)"
BASICS_HOODIE_DETAILS = ["Brushed fleece, midweight (~300–330 GSM)",
    "Rib cuffs and hem: cotton/polyester with a little spandex (exact % on the label)", PLASTISOL,
    "Thread, drawcord and labels: standard (may be polyester)",
    "Care: wash cold inside out, tumble low or hang dry. Don't iron the print."]
BASICS_TEE_DETAILS = ["Ringspun cotton jersey, ~200–220 GSM", PLASTISOL,
    "Cotton fabric, but the ink is plastic-based, so this tee is not part of the no-plastic line",
    "Care: wash cold inside out, tumble low or hang dry. Don't iron the print."]
BASICS_TAGS = "basics budget cheap value lower price"
# The owner's own item mock-ups (tools/owner_items.py), sold in both lines. Common = standard fabrics and prints.
COMMON_PRINT = "Print: plastisol screen print or full-color DTF/DTG print (plastic-based ink)"
CARE = "Care: wash cold inside out, tumble low or hang dry. Don't iron the print."
# kind: (label, price, sizes, chart, fabric line, details, notes, search words)
COMMON_ITEMS = {
    "tee": ("Tee", 35, BASICS_SIZES, "tee-basics", "Fabric: 100% Cotton",
            ["Ringspun cotton jersey, ~200–220 GSM, relaxed fit", COMMON_PRINT, CARE],
            ["All sales final: check the size guide"], "tee tees t-shirt tshirt shirt cotton jersey"),
    "underwear": ("Boxer briefs", 20, ["S", "M", "L", "XL", "2XL"], "underwear", "Fabric: 95% Cotton, 5% Spandex",
            ["Fitted knit boxer briefs with a pouch front", "Elastic waistband with the words woven or printed on it (polyester/spandex elastic)",
             COMMON_PRINT, "Care: wash cold inside out, tumble low. Don't iron the print."],
            ["Final sale (hygiene)"], "underwear boxers boxer briefs trunks cotton stretch"),
    "socks": ("Crew socks", 15, ["S/M", "L/XL"], "socks", "Fabric: Cotton blend with polyester and spandex (exact % on the label)",
            ["Cushioned crew sock, design knitted in", "Stretch from spandex; reinforced heel and toe", "Care: wash warm, tumble low"],
            ["Final sale (hygiene)"], "sock socks crew cotton blend"),
    "hats-cap": ("Dad cap", 30, ["One size"], "hats", "Fabric: 100% Cotton twill",
            ["Washed cotton twill, unstructured, curved brim", "Embroidered front (polyester thread), woven side label",
             "Plastic brim insert, metal buckle strap. Fits most heads", "Care: spot clean"],
            ["All sales final"], "hat hats cap dad cap baseball cotton twill"),
    "hats-beanie": ("Beanie", 30, ["One size"], "hats", "Fabric: 100% Acrylic",
            ["Rib knit, cuffed, stretches to fit most heads", "Embroidered cuff (polyester thread)", "Care: hand wash cold, lay flat to dry"],
            ["All sales final"], "hat hats beanie toque knit acrylic"),
    "sweatpants": ("Sweatpants", 60, BASICS_SIZES, "sweatpants", "Fabric: 80% Cotton, 20% Polyester",
            ["Brushed fleece, midweight (~300–330 GSM), relaxed straight leg", "Elastic waistband with a drawcord, side pockets",
             COMMON_PRINT, "Thread, drawcord and labels: standard (may be polyester)", CARE],
            ["All sales final: check the size guide"], "sweatpants sweats joggers pants trackpants bottoms cotton polyester fleece"),
}
PICTURE_NOTE = {
    "underwear": "Picture shows the Common version, a fitted boxer brief. The Natural version is a loose woven cotton boxer printed in 1–2 natural-dye inks, so the cut, colours and fine detail will differ.",
    "socks": "Picture shows the Common version. The Natural version has the design knitted in with 2 yarn colours, so colours and fine detail will differ.",
    "hats-cap": "Picture shows the Common version. The Natural version is embroidered in cotton thread in 1–2 colours, so colours and fine detail will differ.",
    "hats-beanie": "Picture shows the Common version. The Natural version has a cotton patch embroidered in cotton thread, so colours and fine detail will differ.",
    "tee": "Picture shows the Common version. The Natural version is printed in 1–2 natural-dye inks, so colours and fine detail will differ.",
    "sweatpants": "Picture shows the Common version. The Natural version is printed in 1–2 natural-dye inks, so colours and fine detail will differ.",
}
OWNER_PLACE = {"underwear": "Print on the front", "socks": "Design knitted in", "hats-cap": "Embroidered front", "hats-beanie": "Embroidered cuff",
               "tee": "Front print", "sweatpants": "Print on the leg"}

THEMES = {
    "morgue": "Morgue & autopsy", "rot": "Rot & decay", "anatomy": "Anatomy",
    "grave": "Graves & funerals", "grief": "Grief & the mind", "iron": "Iron & sweat",
}
ICON_THEME = {
    **dict.fromkeys(["toe_tag", "body_bag", "morgue_drawer", "y_incision", "autopsy_report", "bottle"], "morgue"),
    **dict.fromkeys(["rot_skull", "rot_lifter", "flower", "skull_flies", "maggots", "flies"], "rot"),
    **dict.fromkeys(["anatomical_heart", "flayed_figure", "brain", "heart", "flatline", "skull",
                     "death_grip", "hand_skel"], "anatomy"),
    **dict.fromkeys(["coffin", "tombstone", "open_grave", "reaper", "obituary", "wreath", "hourglass"], "grave"),
    **dict.fromkeys(["ghost", "clock", "eye", "moon", "sun", "candle", "battery", "checklist"], "grief"),
    **dict.fromkeys(["barbell", "plate", "rack", "dumbbell", "kettlebell", "figure", "figures2"], "iron"),
}
KEYWORDS = [("rot", ["ROT", "MAGGOT", "WORM"]), ("grave", ["GRAVE", "ASHES", "COFFIN", "BURIED"]),
            ("iron", ["LIFT", "SET", "BAR ", "REP", "CHALK", "SWEAT"]),]
PLACE = {"front": "Front print", "back": "Back print", "chest": "Left-chest print",
         "sleeve": "Sleeve print", "pocket": "Pocket print", "hood": "Hood print"}

def theme_for(d):
    if d.get("theme"):
        return d["theme"]
    if d["icon"] in ICON_THEME:
        return ICON_THEME[d["icon"]]
    text = " ".join(d["lines"]) + " "
    for t, words in KEYWORDS:
        if any(w in text for w in words):
            return t
    return "grief"

# Words a shopper might type, by what is drawn on the hoodie (icon) and by theme, for search.
ICON_TAGS = {
    "skull": "skull bones death", "rot_skull": "skull rot decay bones", "skull_flies": "skull flies rot",
    "skeleton": "skeleton bones", "figure": "skeleton bones gym lift", "figures2": "skeletons friends gym together",
    "rot_lifter": "skeleton rot gym lift", "hand_skel": "skeleton hand bones", "death_grip": "skeleton hands grip bones",
    "coffin": "coffin casket funeral", "tombstone": "tombstone gravestone grave rip cemetery", "open_grave": "grave shovel dirt cemetery",
    "reaper": "grim reaper scythe death", "wreath": "funeral flowers wreath", "obituary": "obituary newspaper funeral",
    "toe_tag": "toe tag morgue tag", "body_bag": "body bag morgue", "morgue_drawer": "morgue drawer", "y_incision": "autopsy surgery",
    "autopsy_report": "autopsy coroner report", "bottle": "jar specimen formaldehyde", "anatomical_heart": "heart anatomy organ",
    "heart": "heart love broken", "brain": "brain mind mental", "flayed_figure": "anatomy muscles body", "flatline": "heartbeat ekg flatline hospital",
    "barbell": "barbell gym lift weights", "plate": "weight plate gym lift", "rack": "squat rack gym", "dumbbell": "dumbbell gym weights",
    "kettlebell": "kettlebell gym", "candle": "candle", "moon": "moon night", "sun": "sun", "eye": "eye watching",
    "ghost": "ghost haunted", "clock": "clock time 3am night", "hourglass": "hourglass time", "battery": "battery tired low",
    "checklist": "list checklist", "flower": "flower rose plants", "maggots": "maggots worms rot", "flies": "flies rot",
}
THEME_TAGS = {"morgue": "morgue corpse dead body coroner", "rot": "rot decay decompose worms", "anatomy": "anatomy body organs blood",
              "grave": "grave funeral burial cemetery buried dead death", "grief": "grief sad depression mental health anxiety loss lonely tired",
              "iron": "gym lift lifting workout fitness weights training"}
COLOR_TAGS = {"Raw hemp": "beige tan natural undyed hemp", "Unbleached cotton": "cream off-white ivory natural undyed",
              "Warm flax": "beige cream tan natural undyed flax", "Madder rose": "pink rose dusty madder",
              "Dusty rose": "pink rose", "Undyed oatmeal": "cream white beige natural off-white", "Sand": "beige tan khaki",
              "Heather grey": "gray grey", "Charcoal": "gray grey dark", "Indigo": "blue navy", "Oxblood": "red maroon burgundy wine",
              "Olive": "green army", "Plum": "purple", "Black": "black",
              "Cream": "cream off-white ivory beige", "Taupe": "taupe grey gray beige tan", "Brown": "brown tan chocolate", "Rust": "rust orange terracotta red", "Sage": "sage green light green"}

TYPE_TAGS = {"tee": "tee tees t-shirt tshirt shirt hemp cotton jersey", "hats-beanie": "hat hats beanie toque knit cotton merino wool",
             "hats-cap": "hat hats cap dad cap baseball cotton twill", "underwear": "underwear boxers boxer shorts cotton woven",
             "socks": "sock socks crew cotton merino wool", "socks-ankle": "sock socks ankle quarter low short cotton merino wool",
             "sweatpants": "sweatpants sweats joggers pants trackpants bottoms hemp cotton fleece"}
NAT_NOTE = {"Raw hemp": "undyed", "Unbleached cotton": "undyed", "Warm flax": "undyed", "Madder rose": "madder root dye"}
HOODIE_TAGS = "hoodie hoodies sweatshirt pullover hemp cotton fleece heavyweight"
def fab_of(num): return S.color_for(num)[1]

def search_tags(d, theme, color):
    return " ".join([ICON_TAGS.get(d["icon"], ""), THEME_TAGS.get(theme, ""), COLOR_TAGS.get(color, "")]).strip()

def title_case(lines):
    """Sentence case: capitalize each sentence start and the word I (I'm, I'll, I've)."""
    import re
    s = " ".join(lines).strip().lower()
    s = re.sub(r"(^|(?<!a\.m)(?<!p\.m)[.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), s)
    s = re.sub(r"\bi\b", "I", s)
    return s

def lum(hexc):
    return sum(int(hexc[i:i + 2], 16) for i in (1, 3, 5))

def dedupe(products):
    """Many pictures are identical (a plain back or a fabric swatch only depends on the color), so keep one copy of each:
    identical files become one shared file named by content (s-<hash>.svg). Fewer files to host (preview limit 512)."""
    import hashlib
    first = {}
    for f in sorted(os.listdir(IMG)):
        if not f.endswith(".svg"):
            continue
        h = hashlib.sha1(open(os.path.join(IMG, f), "rb").read()).hexdigest()[:10]
        first.setdefault(h, []).append(f)
    rename = {}
    for h, files in first.items():
        if len(files) > 1:
            shared = f"s-{h}.svg"
            os.replace(os.path.join(IMG, files[0]), os.path.join(IMG, shared))
            for f in files[1:]:
                os.remove(os.path.join(IMG, f))
            for f in files:
                rename["img/" + f] = "img/" + shared
    for p in products:
        p["img"] = rename.get(p["img"], p["img"])
        for im in p["imgs"]:
            im["src"] = rename.get(im["src"], im["src"])

def main():
    os.makedirs(IMG, exist_ok=True)
    for f in os.listdir(IMG):
        if os.path.isfile(os.path.join(IMG, f)):    # keep sub-folders (img/bg = crypt background from build_bg.py)
            os.remove(os.path.join(IMG, f))
    products = []
    for i, d in enumerate(S.all_designs(), 1):
        if i not in DESIGNS:
            continue
        f = S.render(i, d, clean=True, out=IMG)
        extra = S.extra_views(i, d, IMG)
        cname, fab, ink = S.color_for(i)
        prefix = f.split("-")[0] + "-"
        photos = sorted(x for x in os.listdir(PHOTOS) if x.startswith(prefix) and x.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))) if os.path.isdir(PHOTOS) else []
        main_side = "Back" if d["place"] in ("back", "hood") else "Front"
        other_side = "Front" if main_side == "Back" else "Back"
        imgs = [{"src": "photos/" + x, "alt": "Photo"} for x in photos] + [
            {"src": "img/" + f, "alt": f"{main_side}, with print"},
            {"src": "img/" + extra[0], "alt": f"{other_side}, plain"},
            {"src": "img/" + extra[1], "alt": "Print close-up"},
            {"src": "img/" + extra[2], "alt": f"Fabric color: {cname}"}]
        products.append({
            "id": i, "design": i, "slug": d["slug"], "name": title_case(d["lines"]), "sub": d["sub"],
            "type": "hoodie", "typeLabel": "Hoodie", "word": "hoodie", "theme": theme_for(d), "color": cname.split(" (")[0],
            "colorNote": cname, "tags": search_tags(d, theme_for(d), cname.split(" (")[0]) + " " + HOODIE_TAGS, "hex": fab, "light": lum(fab) > 450,
            "placement": PLACE[d["place"]], "price": PRICE, "sizes": SIZES, "img": "img/" + f, "imgs": imgs,
            "featured": feat("hoodie", i),
            "tier": "natural", "chart": "hoodie", "fabric": FABRIC["hoodie"],
            "details": [FABRIC["hoodie"], f"Color: {cname}"] + HOODIE_DETAILS + [f"{PLACE[d['place']]}, natural-dye or embroidered", NATURAL_DYE, PREORDER, "All sales final: check the size guide"],
            "notes": [],
        })
    designs = S.all_designs()
    for k, (kind, typ, label, sizes, placement, details, notes, *rest) in enumerate(ITEMS, 1):
        price = rest[0] if rest else TPRICE[typ]
        for num in DESIGNS:
            d = designs[num - 1]
            main, extra, sides, cname = I.render_item(kind, num, d, IMG)
            color = cname.split(" (")[0]
            pid = k * 1000 + num        # hoodies keep ids 1-107; tee #10 is 1010, beanie #10 is 2010, etc.
            prefix = f"{kind}-{num:02d}-"
            photos = sorted(x for x in os.listdir(PHOTOS) if x.startswith(prefix) and x.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))) if os.path.isdir(PHOTOS) else []
            imgs = [{"src": "photos/" + x, "alt": "Photo"} for x in photos] + [
                {"src": "img/" + main, "alt": f"{sides[0]}, with design"},
                {"src": "img/" + extra[0], "alt": sides[1] if kind.startswith("socks") else f"{sides[1]}, plain"},
                {"src": "img/" + extra[1], "alt": "Design close-up"},
                {"src": "img/" + extra[2], "alt": f"Fabric color: {cname}"}]
            theme = theme_for(d)
            products.append({
                "id": pid, "design": num, "slug": f"{d['slug']}-{kind.replace('hats-', '')}", "name": title_case(d["lines"]), "sub": d["sub"] if typ == "tee" else "",
                "type": typ, "typeLabel": label, "word": SINGULAR[typ] if typ != "hats" else label.lower(), "theme": theme, "color": color, "colorNote": cname,
                "tags": search_tags(d, theme, color) + " " + TYPE_TAGS[kind], "hex": fab_of(num), "light": lum(fab_of(num)) > 450,
                "placement": placement or PLACE[d["place"]], "price": price, "sizes": sizes, "img": "img/" + main, "imgs": imgs,
                "featured": feat(kind, num),
                "tier": "natural", "chart": typ, "fabric": FABRIC[kind],
                "details": [FABRIC[kind], f"Color: {cname}"] + details + ([f"{placement or PLACE[d['place']]}, natural dye"] if typ in ("tee", "sweatpants") else []) + [NATURAL_DYE, PREORDER],
                "notes": notes,
            })
    # ---------- Basics line ----------
    def plain(n): return S.color_for(n)[0].split(" (")[0].replace("Undyed ", "").capitalize()
    by_num = {p["id"]: p for p in products if p["type"] == "hoodie"}
    for num in BASICS_HOODIES:        # same pictures as the Natural hoodie of this design (no new files)
        d, h = designs[num - 1], by_num[num]
        color = plain(num)
        imgs = [dict(im) for im in h["imgs"] if not im["src"].startswith("photos/")]
        imgs[-1]["alt"] = f"Fabric color: {color}"
        products.append({
            "id": 8000 + num, "design": num, "slug": d["slug"] + "-basics", "name": h["name"], "sub": h["sub"],
            "type": "hoodie", "typeLabel": "Hoodie", "word": "hoodie", "theme": h["theme"], "color": color, "colorNote": color,
            "tags": search_tags(d, h["theme"], color) + " hoodie hoodies sweatshirt pullover cotton polyester poly blend fleece " + BASICS_TAGS,
            "hex": h["hex"], "light": h["light"], "placement": h["placement"], "price": BASICS_PRICE["hoodie"], "sizes": BASICS_SIZES,
            "img": h["img"], "imgs": imgs, "featured": None, "tier": "basics", "chart": "hoodie-basics",
            "fabric": "Fabric: 80% Cotton, 20% Polyester",
            "details": ["Fabric: 80% Cotton, 20% Polyester", f"Color: {color}"] + BASICS_HOODIE_DETAILS + [PREORDER, "All sales final: check the size guide"],
            "notes": ["All sales final: check the size guide"],
        })
    by_tee = {p["design"]: p for p in products if p["type"] == "tee" and p["tier"] == "natural"}
    for num in BASICS_TEES:           # same pictures as the Natural tee of this design (no new files)
        d, t = designs[num - 1], by_tee[num]
        color, theme = plain(num), theme_for(d)
        imgs = [dict(im) for im in t["imgs"] if not im["src"].startswith("photos/")]
        for im in imgs:
            im["alt"] = im["alt"].replace("with design", "with print").replace("Design close-up", "Print close-up")
        imgs[-1]["alt"] = f"Fabric color: {color}"
        products.append({
            "id": 9000 + num, "design": num, "slug": d["slug"] + "-basics-tee", "name": title_case(d["lines"]), "sub": d["sub"],
            "type": "tee", "typeLabel": "Tee", "word": "tee", "theme": theme, "color": color, "colorNote": color,
            "tags": search_tags(d, theme, color) + " tee tees t-shirt tshirt shirt cotton jersey " + BASICS_TAGS,
            "hex": fab_of(num), "light": lum(fab_of(num)) > 450, "placement": PLACE[d["place"]], "price": BASICS_PRICE["tee"], "sizes": BASICS_SIZES,
            "img": t["img"], "imgs": imgs, "featured": None, "tier": "basics", "chart": "tee-basics", "fabric": "Fabric: 100% Cotton",
            "details": ["Fabric: 100% Cotton", f"Color: {color}"] + BASICS_TEE_DETAILS + [PREORDER, "All sales final: check the size guide"],
            "notes": ["All sales final: check the size guide"],
        })
    # The owner's own finished art: Common-line hoodies only (full-colour DTF/DTG print, not part of the no-plastic line)
    import owner_hoodies as OH
    pics = OH.site_files(IMG)
    for n, slug, cap, color, theme, alt, tags, risk in OH.OWNER_HOODIES:
        fab = OH.COLOR_HEX[color]
        main_name, _, sub = cap.partition(" (")
        products.append({
            "id": 11000 + n, "design": 1000 + n, "slug": slug, "name": main_name, "sub": sub.rstrip(")").capitalize(),
            "type": "hoodie", "typeLabel": "Hoodie", "word": "hoodie", "theme": theme, "color": color, "colorNote": color,
            "tags": " ".join([tags, THEME_TAGS.get(theme, ""), COLOR_TAGS.get(color, "")]) + " hoodie hoodies sweatshirt pullover cotton polyester poly blend fleece " + BASICS_TAGS,
            "hex": fab, "light": lum(fab) > 450, "placement": "Front print", "price": BASICS_PRICE["hoodie"], "sizes": BASICS_SIZES,
            "img": pics[n][0]["src"], "imgs": pics[n], "featured": None, "tier": "basics", "chart": "hoodie-basics",
            "fabric": "Fabric: 80% Cotton, 20% Polyester",
            "details": ["Fabric: 80% Cotton, 20% Polyester", f"Color: {color}"] + [FULL_COLOR if x == PLASTISOL else x for x in BASICS_HOODIE_DETAILS] + [PREORDER, "All sales final: check the size guide"],
            "notes": ["All sales final: check the size guide"],
        })
    # The owner's "Natural Print Collection": same art redrawn for 1-2 natural-dye inks on undyed / madder fabric
    npics = OH.site_files(IMG, "natural")
    for n, slug, cap, color, theme, alt, tags, risk, red in OH.NATURAL_PRINTS:
        fab = OH.NAT_HEX[color]
        main_name, _, sub = cap.partition(" (")
        note = NAT_NOTE[color]
        products.append({
            "id": 12000 + n, "design": 1100 + n, "slug": slug + "-natural", "name": main_name, "sub": sub.rstrip(")").capitalize(),
            "type": "hoodie", "typeLabel": "Hoodie", "word": "hoodie", "theme": theme, "color": color, "colorNote": f"{color} ({note})",
            "tags": " ".join([tags, THEME_TAGS.get(theme, ""), COLOR_TAGS.get(color, "")]) + " " + HOODIE_TAGS,
            "hex": fab, "light": lum(fab) > 450, "placement": "Front print", "price": PRICE, "sizes": SIZES,
            "img": npics[n][0]["src"], "imgs": npics[n], "featured": None, "tier": "natural", "chart": "hoodie", "fabric": FABRIC["hoodie"],
            "details": [FABRIC["hoodie"], f"Color: {color} ({note})"] + HOODIE_DETAILS
                       + ["Front print, natural-dye screen print" + (": 2 inks (dark + madder red)" if red else ": 1 ink"),
                          NATURAL_DYE, PREORDER, "All sales final: check the size guide"],
            "notes": ["All sales final: check the size guide"],
        })
    # The owner's own item mock-ups: boxers, caps, beanies, sweatpants, socks, tees. Each design in both lines.
    import owner_items as OI
    ipics = OI.site_files(IMG)
    nat = {row[0]: row for row in ITEMS}
    for n, kind, slug, cap, color, theme, alt, tags, risk, *_ in OI.OWNER_ITEMS:
        fab = OI.COLOR_HEX[color]
        place = "Print on the back" if n in OI.BACK_PRINT else OWNER_PLACE[kind]
        base = {"name": cap, "sub": "", "theme": theme, "color": color, "colorNote": color, "hex": fab, "light": lum(fab) > 450,
                "placement": place, "img": ipics[n][0]["src"]}
        clabel, cprice, csizes, cchart, cfab, cdet, cnotes, cwords = COMMON_ITEMS[kind]
        if n in OI.BOYSHORTS:
            clabel, cdet, cwords = "Boyshorts", ["Fitted knit boyshorts"] + cdet[1:], cwords + " boyshorts boy shorts women"
        _, typ, nlabel, nsizes, _, ndet, nnotes, *rest = nat[kind]
        word = lambda label: SINGULAR[typ] if typ != "hats" else label.lower()
        products.append({**base, "id": 13000 + n, "design": 1200 + n, "slug": slug, "type": typ, "typeLabel": clabel, "word": word(clabel),
            "tags": " ".join([tags, THEME_TAGS.get(theme, ""), COLOR_TAGS.get(color, ""), cwords, BASICS_TAGS]),
            "price": cprice, "sizes": csizes, "imgs": [dict(im) for im in ipics[n]], "featured": None, "tier": "basics", "chart": cchart, "fabric": cfab,
            "details": [cfab, f"Color: {color}", place] + cdet + [PREORDER], "notes": cnotes})
        products.append({**base, "id": 14000 + n, "design": 1300 + n, "slug": slug + "-natural", "type": typ, "typeLabel": nlabel, "word": word(nlabel),
            "tags": " ".join([tags, THEME_TAGS.get(theme, ""), COLOR_TAGS.get(color, ""), TYPE_TAGS[kind]]),
            "price": rest[0] if rest else TPRICE[typ], "sizes": nsizes, "imgs": [dict(im) for im in ipics[n]], "featured": None, "tier": "natural",
            "chart": typ, "fabric": FABRIC[kind],
            "details": [FABRIC[kind], f"Color: {color}"] + ndet + [place + (", natural dye" if kind in ("tee", "sweatpants", "underwear") else ""), NATURAL_DYE, PREORDER],
            "notes": [PICTURE_NOTE[kind]] + nnotes})
    for p in products:
        if p["slug"] in FEATURED_SLUGS:
            p["featured"] = FEATURED_SLUGS.index(p["slug"]) + 1
    assert len({p["slug"] for p in products}) == len(products), "duplicate slugs"
    dedupe(products)
    fonts = os.path.join(SITE, "fonts")
    os.makedirs(fonts, exist_ok=True)
    for f in os.listdir(S.FD):   # the site uses Satisfy (brand signature), Pirata One (headlines) and Oswald (buttons, labels)
        if (f.split("-")[0] in ("pirata", "oswald", "satisfy") and f.endswith(".woff2")) or f in ("LICENSE-pirata-one.txt", "LICENSE-oswald.txt", "LICENSE-satisfy.txt"):
            shutil.copy(os.path.join(S.FD, f), fonts)
    used = {p["theme"] for p in products}
    data = {"products": products, "themes": {k: v for k, v in THEMES.items() if k in used},
            "types": [{"id": i, "label": l, "one": one, "many": many, "live": live, "price": pr} for i, l, one, many, pr, live in TYPES]}
    with open(os.path.join(SITE, "products.js"), "w") as fh:
        fh.write("// Generated by tools/build_site.py. Do not edit by hand.\nwindow.CATALOG = ")
        json.dump(data, fh, indent=1)
        fh.write(";\n")
    counts = {t: sum(p["theme"] == t for p in products) for t in THEMES}
    print("index.html:", seo.write_site(SITE) // 1024, "KB with structured data")
    print(len(products), "products;", {t: sum(p["tier"] == t for p in products) for t in ("natural", "basics")}, counts, {t[0]: sum(p["type"] == t[0] for p in products) for t in TYPES if t[5]})

if __name__ == "__main__":
    if "--seo" in sys.argv:
        print("index.html:", seo.write_site(SITE) // 1024, "KB with structured data (pictures and products.js unchanged)")
    else:
        main()
