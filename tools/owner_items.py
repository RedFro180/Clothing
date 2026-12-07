"""The owner's own item mock-ups (designs/owner-items/src/*.png: sheets of 2 x 2 items on a beige background)
as shop pictures: boxers, dad caps, beanies, sweatpants, crew socks and tees.

1. Crop each item's cell out of its sheet.
2. Background out with rembg (pip install "rembg[cpu]"): model isnet-general-use, or u2net where isnet tore
   holes in the item (cream items on the cream background, all-over prints). Colour keying can't do this:
   cream fabric and the backdrop are the same colour.
3. Save transparent WebP on the shop's 560:570 picture shape:
   designs/owner-items/web/NN-slug.webp (whole item), NN-slug-c.webp (design close-up), NN-slug-b.webp (back, if any).
   build_site.py copies these into site/img as items-*.

Run:  python3 tools/owner_items.py     (then python3 tools/build_site.py)
"""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SRC = os.path.join(ROOT, "designs", "owner-items", "src")
WEB = os.path.join(ROOT, "designs", "owner-items", "web")
W, H = 900, 916          # same shape as the hoodie pictures (560:570)

# number, kind, slug, caption, colour, theme, alt text, search tags, ad risk, sheet, cell (1-4: TL TR BL BR), cut-out model,
# close-up box as fractions of the item (x0, y0, x1, y1)
U, N = "u2net", "isnet-general-use"
MID = (.2, .12, .8, .72)
OWNER_ITEMS = [
    # ---- boxers
    (1, "underwear", "decomposition-postponed", "Decomposition postponed until laundry day.", "Charcoal", "rot",
     "mushrooms growing on piles of laundry and socks, all over", "mushrooms laundry socks fungi all-over pattern", "L", "boxers-a", 1, N, (.05, .0, .6, .55)),
    (2, "underwear", "everyone-here-is-under-cover", "Everyone here is under cover.", "Indigo", "grief",
     "ghosts asleep in beds under quilts, all over", "ghost ghosts bed sleep quilt all-over pattern", "L", "boxers-a", 2, U, (.05, .0, .6, .55)),
    (3, "underwear", "official-bone-count-pending", "Official bone count: pending.", "Taupe", "anatomy",
     "a skeleton accountant with an abacus counting bones", "skeleton abacus accountant bones counting", "M", "boxers-a", 3, U, (.25, .15, .78, .75)),
    (4, "underwear", "private-exhibit", "Private exhibit. Admission by invitation.", "Black", "anatomy",
     "a skeleton usher beside a bone in a museum display case behind a rope", "skeleton usher museum bone rope exhibit", "M", "boxers-a", 4, U, (.25, .15, .78, .75)),
    (5, "underwear", "under-all-this-bones", "Under all this: bones.", "Black", "anatomy",
     "a skeleton inspector with a magnifying glass studying one large bone, 'Enlarged to show detail.'", "skeleton inspector magnifying glass bone enlarged", "M", "boxers-b", 1, N, (.28, .2, .75, .85)),
    (6, "underwear", "the-pouch-has-a-union", "The pouch has a union.", "Charcoal", "anatomy",
     "four skeletons in hard hats holding picket signs", "skeleton skeletons union picket strike hard hat", "M", "boxers-c", 1, U, (.25, .15, .78, .75)),
    (7, "underwear", "afterlife-emissions-department", "Afterlife emissions department.", "Olive", "grief",
     "a small ghost drifting up, printed on the back", "ghost fart back print funny", "L", "boxers-c", 2, N, (.15, .1, .85, .7)),
    (8, "underwear", "my-dignity-is-machine-washable", "My dignity is machine washable.", "Oxblood", "anatomy",
     "a skeleton tumbling inside a washing machine", "skeleton washing machine laundry dignity", "M", "boxers-c", 3, N, (.0, .35, .5, .95)),
    (9, "underwear", "the-bones-were-not-briefed", "The bones were not briefed.", "Cream", "anatomy",
     "confused skeletons in shorts with question marks, all over", "skeleton skeletons confused question marks all-over pattern", "M", "boxers-c", 4, U, (.2, .1, .8, .7)),
    # ---- dad caps
    (10, "hats-cap", "head-office", "Head office: structurally questionable.", "Black", "anatomy",
     "a skull held up by scaffolding with a flag and a traffic cone", "skull scaffolding construction head office", "M", "caps", 1, N, (.15, .05, .85, .65)),
    (11, "hats-cap", "bad-ideas-good-shade", "Bad ideas. Good shade.", "Indigo", "anatomy",
     "a skeleton in a deck chair under a beach umbrella", "skeleton beach umbrella deck chair shade summer", "M", "caps", 2, N, (.15, .05, .85, .65)),
    (12, "hats-cap", "thoughts-did-not-pass-inspection", "The thoughts did not pass inspection.", "Brown", "grief",
     "a skull behind a REJECTED stamp", "skull rejected stamp thoughts inspection", "M", "caps", 3, N, (.15, .1, .85, .7)),
    (13, "hats-cap", "bird-brain-rent-controlled", "Bird brain. Rent controlled.", "Olive", "anatomy",
     "a bird nesting inside an open skull", "bird nest skull bird brain rent", "M", "caps", 4, N, (.15, .1, .85, .7)),
    # ---- beanies
    (14, "hats-beanie", "warm-skull-drafty-soul", "Warm skull. Drafty soul.", "Charcoal", "grief",
     "a skeleton wrapped in a scarf with a small ghost leaving it", "skeleton scarf ghost soul winter cold", "M", "beanies", 1, N, (.05, .45, .95, 1)),
    (15, "hats-beanie", "insulated-against-good-advice", "Insulated against good advice.", "Oxblood", "grief",
     "a skull wearing earmuffs", "skull earmuffs advice winter", "M", "beanies", 2, N, (.05, .45, .95, 1)),
    (16, "hats-beanie", "the-chaos-is-thermally-protected", "The chaos is thermally protected.", "Cream", "grief",
     "a skull with a tornado inside it", "skull tornado storm chaos mind", "M", "beanies", 3, N, (.05, .45, .95, 1)),
    (17, "hats-beanie", "thoughts-have-been-winterized", "Thoughts have been winterized.", "Olive", "grief",
     "a brain in a bobble hat walking past a snowflake", "brain bobble hat snowflake winter thoughts", "L", "beanies", 4, N, (.05, .45, .95, 1)),
    # ---- sweatpants
    (18, "sweatpants", "mental-baggage-actual-pockets", "Mental baggage. Actual pockets.", "Charcoal", "grief",
     "a small suitcase above the words, on the left thigh", "suitcase baggage pockets mental health", "L", "sweatpants", 1, N, (.3, .05, 1, .5)),
    (19, "sweatpants", "the-knees-are-in-negotiations", "The knees are in negotiations.", "Olive", "iron",
     "two skeletons bargaining across a table, at the knee", "skeleton skeletons table negotiation knees gym leg day", "M", "sweatpants", 2, N, (.3, .52, 1, .98)),
    (20, "sweatpants", "executive-function-lower-management", "Executive function: lower management.", "Oxblood", "grief",
     "a skeleton in a suit reading a clipboard", "skeleton suit clipboard office executive function adhd", "M", "sweatpants", 3, N, (.3, .05, 1, .55)),
    (21, "sweatpants", "the-past-is-in-my-back-pocket", "The past is in my back pocket.", "Taupe", "grief",
     "a ghost peeking out of the back pocket", "ghost back pocket past", "L", "sweatpants", 4, N, (.2, .0, .9, .4)),
    # ---- crew socks
    (22, "socks", "toe-tag-not-yet-issued", "Toe tag: not yet issued.", "Charcoal", "morgue",
     "a paper toe tag on a string at the toe", "toe tag morgue string", "M", "socks", 1, N, (.45, .5, 1, 1)),
    (23, "socks", "the-footnotes-are-mostly-bones", "The footnotes are mostly bones.", "Cream", "anatomy",
     "the bones of the foot drawn on the sole", "foot bones skeleton sole anatomy footnotes", "M", "socks", 2, N, (.1, .1, 1, .95)),
    (24, "socks", "i-walked-it-off", "I walked it off. It came with me.", "Indigo", "grief",
     "a walking skeleton followed by its shadow", "skeleton walking shadow walk it off", "M", "socks", 3, U, (.4, .0, 1, .6)),
    (25, "socks", "the-feet-are-unsupervised", "The feet are unsupervised.", "Oxblood", "anatomy",
     "foot bones scattered all over", "foot bones feet skeleton all-over pattern", "M", "socks", 4, N, (.0, .0, 1, .5)),
    # ---- tees
    (26, "tee", "last-nerve-pocket", "This pocket is where I keep my last nerve.", "Charcoal", "grief",
     "a wide-eyed nerve cell peeking out of the chest pocket", "nerve neuron pocket tee last nerve stress", "L", "tees-a", 1, U, (.42, .15, .92, .65)),
    (27, "tee", "cotton-outside-chaos-in-the-seams", "Cotton outside. Chaos in the seams.", "Cream", "grief",
     "a little devil and a ghost climbing out of the side seam", "devil ghost seam chaos cotton", "L", "tees-a", 2, U, (.45, .5, 1, 1)),
    (28, "tee", "my-anxiety-has-a-relaxed-fit", "My anxiety has a relaxed fit.", "Indigo", "grief",
     "a nervous ghost in an oversized sheet", "ghost anxiety relaxed fit oversized", "L", "tees-a", 3, N, (.4, .15, .95, .7)),
    (29, "tee", "chest-day", "Chest day. The heart was not consulted.", "Oxblood", "iron",
     "a skeleton bench pressing while a cross heart holds a clipboard", "gym bench press chest day skeleton heart lift", "M", "tees-a", 4, N, (.12, .2, .88, .75)),
    (30, "tee", "my-worries-have-unionized", "My worries have unionized.", "Cream", "grief",
     "small worried figures with picket signs crowding out of an open skull", "skull worries union picket anxiety", "M", "tees-b", 1, U, (.1, .12, .9, .92)),
    (31, "tee", "my-back-has-a-backstory", "My back has a backstory.", "Brown", "iron",
     "a skeleton whose spine is a stack of old books, under an arch", "skeleton spine books back pain backstory gym", "M", "tees-b", 2, U, (.1, .08, .9, .92)),
    (32, "tee", "the-bones-are-fine", "The bones are fine. It's the occupant.", "Charcoal", "grief",
     "a rib cage diagram with a sad ghost curled up inside", "rib cage ribs ghost anatomy diagram sad", "M", "tees-b", 3, U, (.1, .1, .9, .95)),
    (33, "tee", "everything-i-bottled-up-is-carbonated", "Everything I bottled up is carbonated.", "Dusty rose", "grief",
     "a cartoon skeleton opening a bottle as little ghosts fizz out", "skeleton bottle soda fizz ghosts bottled up feelings", "M", "tees-b", 4, U, (.1, .1, .95, .98)),
    # ---- more boxers (2026-12-07, 3 more sheets)
    (34, "underwear", "the-family-jewels-have-security", "The family jewels have security.", "Charcoal", "anatomy",
     "two skeleton guards in sunglasses beside a safe with two diamonds", "skeleton guards safe diamonds family jewels security", "M", "boxers-d", 1, U, (.15, .1, .85, .8)),
    (35, "underwear", "room-for-growth", "Room for growth.", "Cream", "grief",
     "a seedling in a clay pot", "plant seedling pot growth", "L", "boxers-d", 2, U, (.25, .15, .75, .8)),
    (36, "underwear", "the-crack-is-structural", "The crack is structural.", "Indigo", "anatomy",
     "a skeleton building inspector studying a cracked brick wall, printed on the back", "skeleton inspector hard hat brick wall crack back print", "M", "boxers-d", 3, U, (.1, .1, .9, .9)),
    (37, "underwear", "two-nuts-zero-strategy", "Two nuts. Zero strategy.", "Brown", "grief",
     "two confused acorns over a chess board", "acorns nuts chess confused", "L", "boxers-d", 4, U, (.1, .1, .9, .9)),
    (38, "underwear", "my-hormones-have-a-group-chat", "My hormones have a group chat.", "Black", "grief",
     "angry little characters shouting around a phone full of messages", "hormones group chat phone mood period", "L", "boxers-e", 1, U, (.1, .1, .9, .9)),
    (39, "underwear", "my-cramps-are-doing-parkour", "My cramps are doing parkour.", "Plum", "anatomy",
     "lightning bolt characters vaulting over a pelvis bone", "cramps period parkour lightning pelvis bone", "M", "boxers-e", 2, U, (.1, .1, .9, .9)),
    (40, "underwear", "this-peach-is-off-duty", "This peach is off duty.", "Rust", "grief",
     "a peach in sunglasses on a deck chair, printed on the back", "peach sunglasses deck chair off duty back print", "L", "boxers-e", 3, U, (.1, .1, .9, .9)),
    (41, "underwear", "the-cotton-coven", "The cotton coven.", "Sage", "grief",
     "sleeping cotton bolls in witch hats with moons and stars, all over", "cotton witch hat coven moon stars all-over pattern", "L", "boxers-e", 4, U, (.1, .05, .8, .7)),
    (42, "underwear", "potential-souls-wiped-on-these", "Potential souls wiped on these.", "Black", "grief",
     "three tired ghosts with tissues walking away from a cotton plant, printed on the back", "ghosts tissues cotton plant adult humor back print", "H", "boxers-f", 1, U, (.05, .05, .95, .9)),
    (43, "underwear", "many-bones-have-been-here", "Many bones have been here.", "Oxblood", "anatomy",
     "skeleton archaeologists digging up bones in a marked grid, printed on the back", "skeleton archaeologist dig bones adult humor back print", "H", "boxers-f", 2, U, (.05, .05, .95, .9)),
    (44, "underwear", "someone-was-just-here", "Someone was just here.", "Charcoal", "grief",
     "a ghost in a top hat slipping out past a do-not-disturb sign, printed on the back", "ghost top hat door do not disturb adult humor back print", "H", "boxers-f", 3, U, (.05, .05, .95, .9)),
    (45, "underwear", "how-they-cum-and-go", "How they cum and go.", "Olive", "anatomy",
     "two dressed-up skeletons passing through a revolving door, printed on the back", "skeleton skeletons revolving door adult humor back print", "H", "boxers-f", 4, U, (.05, .05, .95, .9)),
]
BACK_PRINT = {7, 21, 36, 40, 42, 43, 44, 45}      # the picture shows the back of the item
BOYSHORTS = {38, 39, 40, 41}                      # cut like boyshorts in the owner's picture
BACKS = {5: ("boxers-b", 2, N)}      # item number -> (sheet, cell, model) for a real back view
ONE_ROW = {"boxers-b"}               # sheets that are 1 x 2 instead of 2 x 2
COLOR_HEX = {"Black": "#1b1a19", "Charcoal": "#3b3937", "Indigo": "#3d4c6c", "Olive": "#555a3b", "Oxblood": "#6f2c2b",
             "Cream": "#e6d9c2", "Taupe": "#a39078", "Brown": "#6a4a33", "Dusty rose": "#cfa39b",
             "Plum": "#4b2f40", "Rust": "#a8543f", "Sage": "#8d9b79"}

def name(n, slug): return f"{n:02d}-{slug}"

def cell_of(im, sheet, i):
    w, h = im.size
    if sheet in ONE_ROW:
        return im.crop(((i - 1) * w // 2, 0, i * w // 2, h))
    x, y = (i - 1) % 2, (i - 1) // 2
    return im.crop((x * w // 2, y * h // 2, (x + 1) * w // 2, (y + 1) * h // 2))

def on_canvas(cut, fill=.9):
    from PIL import Image
    sc = min(W * fill / cut.width, H * fill / cut.height)
    c = cut.resize((max(1, round(cut.width * sc)), max(1, round(cut.height * sc))), Image.LANCZOS)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(c, ((W - c.width) // 2, (H - c.height) // 2), c)
    return out

def main():
    from PIL import Image
    from rembg import remove, new_session
    os.makedirs(WEB, exist_ok=True)
    sess, sheets = {}, {}
    def cut_of(sheet, cell, model):
        if sheet not in sheets: sheets[sheet] = Image.open(os.path.join(SRC, sheet + ".png")).convert("RGB")
        if model not in sess: sess[model] = new_session(model)
        cut = remove(cell_of(sheets[sheet], sheet, cell), session=sess[model], post_process_mask=(model == N))
        bb = cut.split()[3].point(lambda v: 255 if v > 30 else 0).getbbox()
        return cut.crop(bb)
    def save(im, nm): im.save(os.path.join(WEB, nm + ".webp"), "WEBP", quality=84, method=6)
    for n, kind, slug, cap, color, theme, alt, tags, risk, sheet, cell, model, box in OWNER_ITEMS:
        nm = name(n, slug); cut = cut_of(sheet, cell, model)
        save(on_canvas(cut), nm)
        x0, y0, x1, y1 = box
        save(on_canvas(cut.crop((int(x0 * cut.width), int(y0 * cut.height), int(x1 * cut.width), int(y1 * cut.height))), .98), nm + "-c")
        if n in BACKS:
            save(on_canvas(cut_of(*BACKS[n])), nm + "-b")
        print(nm, cut.size, flush=True)
    print(len(os.listdir(WEB)), "pictures,", sum(os.path.getsize(os.path.join(WEB, f)) for f in os.listdir(WEB)) // 1024, "KB")

WORD = {"underwear": "boxers", "hats-cap": "dad cap", "hats-beanie": "beanie", "sweatpants": "sweatpants", "socks": "crew socks", "tee": "tee"}

def site_files(out):
    """Copy the pictures into site/img. Returns {number: [{"src","alt"}...]}: whole item, close-up (or back, then close-up)."""
    res = {}
    for row in OWNER_ITEMS:
        n, kind, slug, color, alt = row[0], row[1], row[2], row[4], row[6]
        nm = name(n, slug); what = f"{color} {WORD[kind]}"
        view = "back" if n in BACK_PRINT else "front"
        pics = [("", f"{what}, {view}: {alt}")]
        if n in BACKS: pics.append(("-b", f"{what}, back"))
        pics.append(("-c", "Design close-up"))
        for k, _ in pics:
            shutil.copy(os.path.join(WEB, nm + k + ".webp"), os.path.join(out, f"items-{nm}{k}.webp"))
        res[n] = [{"src": f"img/items-{nm}{k}.webp", "alt": a} for k, a in pics]
    return res

if __name__ == "__main__":
    main()
