"""Builds designs/all-designs/: one private gallery page with the latest version of every design.

Sets: hoodie sketches 01-207 (current line-art redraws), night designs 208-219, moment drops 301-306,
item ideas 401-540, Bury Me Softly set 2 (S01-S12) and the owner's own pieces (Y1-Y4).
Every picture becomes one JPG (900 px wide) so the page stays light on phones and under the 512-file artifact limit.
Old filled-icon versions of 01-219 stay on the Sketch review page.

Run after build_review.py / moments.py / build_item_gallery.py / bms_set.py:  python3 tools/build_all_designs.py
"""
import os, sys, json, re, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.normpath(os.path.join(HERE, ".."))
D = lambda *p: os.path.join(ROOT, "designs", *p)
OUT = D("all-designs")

KIND = {"tee": "Tee", "underwear": "Boxers", "socks": "Crew socks", "socks-ankle": "Ankle socks", "hats-beanie": "Beanie",
        "hats-cap": "Dad cap", "sweatpants": "Sweatpants", "hoodie": "Hoodie"}

# Bury Me Softly set 2: (line, image, hoodie, placement) from designs/bms-set/README.md
SET2 = [
    ("Grief grows slow.", "Weeping willow over a low grave", "Indigo", "Back big + \"SLOW\" chest"),
    ("Rest is not giving up.", "Poppies, bud, seed pod (2 inks)", "Oatmeal", "Front centre"),
    ("drawn to the soft light", "Night moth", "Plum", "Back big + moth chest"),
    ("Keep warm.", "Urn with ivy, steaming like a mug", "Black", "Front centre"),
    ("Rest between sets.", "Poppies laid across a barbell", "Charcoal", "Back big + \"REST\" chest"),
    ("Time, but softer.", "Hourglass draining cotton", "Sand", "Back big + cotton chest"),
    ("Low flame. Still lit.", "Burnt-down candle (2 inks)", "Black", "Front centre"),
    ("In loving memory of the old me.", "Funeral memorial card", "Oatmeal", "Back big + poppy chest"),
    ("Still here.", "Funeral wreath, forget-me-nots", "Olive", "Front centre"),
    ("(no words)", "Moth / poppy / cotton repeat", "Dusty rose", "All over"),
    ("Here rests a soft heart.", "Cross-stitch sampler", "Oatmeal", "Front centre (embroidery)"),
    ("bury me SOFTLY", "Wordmark + cotton boll", "Black, rose ink", "Back shoulders + cotton chest"),
]
OWNER = [
    ("bms-cotton-skull-serif.png", "Bury Me Softly: cotton boll + skull (serif)", "Cleanest and most on-brand of the four. Needs a vector redraw before printing (about 100 dpi at 12 in)."),
    ("bms-cotton-skull-blackletter.png", "Bury Me Softly: cotton boll + skull (blackletter)", "Dark text only works on light fabric; red speckles from background removal. Needs a vector redraw."),
    ("bms-half-face-peonies.png", "Bury Me Softly: half face + peonies", "Common half-face look; blackletter is hard to read. Needs a vector redraw."),
    ("bms-thorns-crown-blood.png", "Bury Me Softly: crown of thorns + blood", "Crucifixion imagery and blood: not usable in ads; needs 3+ colors."),
]

def risk(note):
    m = re.search(r"Ad risk ([HML])", note or "")
    return m.group(1) if m else ""

def main():
    from moments import MOMENTS
    from item_ideas_data import IDEAS
    rv = json.load(open(D("review-viewer", "data.json")))
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "img"))
    rows, jobs = [], []  # jobs: (source path, output jpg name) for the renderer

    for r in rv:
        n = r["n"]; night = n >= 208
        src = D("review-viewer", "o" if night else "n", f"{n:03d}.svg")
        name = f"{n:03d}.jpg"; jobs.append((src, name))
        rows.append({"id": f"{n:02d}", "set": "night" if night else "hoodie", "item": "Hoodie", "cap": r["cap"],
                     "place": r["place"].capitalize(), "group": r["group"], "risk": r["risk"], "note": r["note"], "img": "img/" + name})

    msvg = sorted(f for f in os.listdir(D("moments")) if f.endswith(".svg"))
    for f, m in zip(msvg, MOMENTS):
        n = int(f[:3]); name = f"{n}.jpg"; jobs.append((D("moments", f), name))
        cap = " ".join(m["lines"]) + (" / " + m["sub"] if m.get("sub") else "")
        rows.append({"id": str(n), "set": "moments", "item": "Hoodie", "cap": cap, "place": m["place"].capitalize(),
                     "group": "Moment drop", "risk": risk(m["note"]), "note": re.sub(r"\s*Ad risk [HML]\.?", "", m["note"]).strip(), "img": "img/" + name})

    for i in IDEAS:
        name = f"{i['id']}.jpg"; shutil.copy(D("items", "gallery", "img", name), os.path.join(OUT, "img", name))
        rows.append({"id": str(i["id"]), "set": "items", "item": KIND.get(i["kind"], i["kind"]), "cap": i["cap"], "place": i["place"],
                     "group": "Item idea", "risk": i["risk"], "note": i["art"] + " " + i["why"], "score": sum(i["sc"]), "img": "img/" + name})

    s2 = sorted(f for f in os.listdir(D("bms-set", "set2")) if f.endswith(".svg"))
    for k, (f, (line, image, color, place)) in enumerate(zip(s2, SET2), 1):
        name = f"s{k:02d}.jpg"; jobs.append((D("bms-set", "set2", f), name))
        rows.append({"id": f"S{k:02d}", "set": "set2", "item": "Hoodie", "cap": line, "place": place, "group": "Set 2 (block print)",
                     "risk": "L", "note": f"{image}. {color} hoodie.", "img": "img/" + name})

    from PIL import Image
    for k, (f, title, note) in enumerate(OWNER, 1):
        name = f"y{k}.jpg"; im = Image.open(D("owner", f)).convert("RGBA")
        bg = Image.new("RGB", im.size, (24, 22, 21)); bg.paste(im, mask=im.split()[3])
        bg.thumbnail((1200, 1200)); bg.save(os.path.join(OUT, "img", name), quality=84)
        rows.append({"id": f"Y{k}", "set": "yours", "item": "Hoodie", "cap": title, "place": "", "group": "Your design",
                     "risk": "H" if "thorns" in f else "M", "note": note, "img": "img/" + name})

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as t:
        json.dump([[s, os.path.join(OUT, "img", n)] for s, n in jobs], t)
    subprocess.run(["node", os.path.join(HERE, "render_jpgs.js"), t.name], check=True)
    os.unlink(t.name)

    with open(os.path.join(OUT, "data.json"), "w") as f:
        f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n")
    shutil.copy(os.path.join(HERE, "all_designs_index.html"), os.path.join(OUT, "index.html"))
    from collections import Counter
    print(len(rows), "designs", dict(Counter(r["set"] for r in rows)))

if __name__ == "__main__":
    main()
