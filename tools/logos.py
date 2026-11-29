"""Bury Me Softly: logo directions A-H + sewn-in tag layouts at real size.
Output: designs/logos/  (SVG, outlined text, no font files needed)
Run: python3 tools/logos.py
Tag rules (woven / embroidered, one color): lines >= 0.5 mm, capitals >= 2 mm (checked by tools/logo_check.py)."""
import os, sys, math, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import svgs_dark as sd

sd.FILES.update({"cinzel": "cinzel-latin-700-normal.woff2", "cinzelb": "cinzel-latin-900-normal.woff2",
                 "corm": "cormorant-garamond-latin-700-normal.woff2", "fell": "im-fell-english-sc-latin-400-normal.woff2",
                 "hand": "caveat-latin-600-normal.woff2"})
OUT = os.path.normpath(os.path.join(HERE, "..", "designs", "logos"))
INK = "#1b1a18"

REC = []            # (font, size) of every text drawn, for the cap-height check
def T(text, font, size, x, y, track=0.0, anchor="middle", fill=None):
    """Outlined text with letter spacing (track = fraction of size)."""
    fill = fill or INK; REC.append((font, size))
    ws = [sd.measure(c, font, size) for c in text]
    total = sum(ws) + track * size * (len(text) - 1)
    cx = x - (total / 2 if anchor == "middle" else (total if anchor == "end" else 0))
    out = ""
    for c, w in zip(text, ws):
        if c != " ": out += sd.tpath(c, font, size, cx, y, anchor="start", fill=fill)
        cx += w + track * size
    return out
def width(text, font, size, track=0.0):
    return sum(sd.measure(c, font, size) for c in text) + track * size * (len(text) - 1)
def P(d, w, fill="none", c=None, cap="round"):
    return f'<path d="{d}" fill="{fill}" stroke="{c or INK}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/>'

# ---------- marks (each returns (svg, (x0, y0, w, h)) in its own units) ----------
def headstone_shape(cx, top, w, h):
    r = w / 2
    return f"M{cx-r} {top+h} L{cx-r} {top+r} A{r} {r} 0 0 1 {cx+r} {top+r} L{cx+r} {top+h} Z"
def A():   # headstone badge
    g = P(headstone_shape(150, 10, 300, 370), 12)
    g += T("BURY ME", "cinzelb", 40, 150, 196, 0.10)
    g += P("M96 218 L204 218", 7)
    g += T("SOFTLY", "cinzelb", 50, 150, 280, 0.10)
    g += P("M150 74 L150 136 M128 96 L172 96", 10)
    return g, (0, 0, 300, 380)
def pillow(cx, by, w=96, h=34, sw=9):
    """Classic pillow: four pinched corners, sides bowed in, a soft dent in the middle."""
    l, r, t = cx - w / 2, cx + w / 2, by - h
    d = (f"M{l} {t} Q{cx} {t+h*0.22} {r} {t} Q{r-w*0.08} {t+h/2} {r} {by} Q{cx} {by-h*0.22} {l} {by} Q{l+w*0.08} {t+h/2} {l} {t} Z")
    return P(d, sw) + P(f"M{cx-w*0.18} {t+h*0.45} Q{cx} {t+h*0.62} {cx+w*0.18} {t+h*0.45}", sw * 0.6)
def B():   # pillow on the grave
    g = P(headstone_shape(110, 96, 84, 118), 11) + P("M110 126 L110 170 M94 142 L126 142", 9)
    g += P("M30 236 Q150 186 270 236", 12) + P("M14 240 L286 240", 12)
    g += pillow(196, 218, 92, 34, 10)
    g += T("BURY ME SOFTLY", "cinzelb", 34, 150, 300, 0.12)
    return g, (0, 90, 300, 220)
def pine(x, base, h, w):
    g = P(f"M{x} {base} L{x} {base-h}", w)
    n = 6
    for i in range(n):
        t = (i + 1) / n; yy = base - h + h * t * 0.92; s = h * 0.30 * t
        g += P(f"M{x} {yy-8} Q{x-s*0.6} {yy-3} {x-s} {yy+6} M{x} {yy-8} Q{x+s*0.6} {yy-3} {x+s} {yy+6}", w)
    return g
def C():   # line-art scene mark
    g = pine(196, 214, 170, 9) + P("M70 214 Q130 176 190 214", 11) + P("M30 220 L270 220", 11)
    g += P("M118 196 L118 166 M106 176 L130 176", 8)
    g += T("BURY ME SOFTLY", "cinzelb", 34, 150, 286, 0.12)
    return g, (0, 30, 300, 270)
def D():   # serif wordmark, stacked
    g = T("BURY ME", "cinzelb", 62, 200, 90, 0.14) + P("M70 116 L330 116", 7) + T("SOFTLY", "cinzelb", 96, 200, 210, 0.10)
    return g, (0, 20, 400, 210)
def D1():  # one line (tag)
    g = T("BURY ME SOFTLY", "cinzel", 60, 330, 80, 0.2)
    return g, (0, 20, 660, 80)
def E():   # hand-lettered, thickened
    t = T("Bury me softly", "hand", 120, 250, 120)
    thick = t.replace('fill="%s"/>' % INK, 'fill="%s" stroke="%s" stroke-width="5" stroke-linejoin="round"/>' % (INK, INK))
    return thick + P("M70 150 Q250 136 430 150", 8), (0, 20, 500, 150)
def F():   # gothic
    return T("Bury Me Softly", "black", 92, 300, 110), (0, 20, 600, 120)
def F_tag():
    return T("Bury Me Softly", "pirata", 84, 290, 104), (0, 26, 580, 104)
def G():   # monogram seal
    g = f'<circle cx="150" cy="150" r="136" fill="none" stroke="{INK}" stroke-width="12"/>'
    g += f'<circle cx="150" cy="150" r="88" fill="none" stroke="{INK}" stroke-width="7"/>'
    REC.append(("cinzelb", 30)); g += sd.arctext("BURY ME SOFTLY", "cinzelb", 30, 150, 150, 102).replace(sd.INK, INK)
    g += T("BMS", "cinzelb", 66, 150, 174, 0.02)
    return g, (0, 0, 300, 300)
def H():   # minimal
    g = T("B·M·S", "cinzelb", 90, 200, 110, 0.10) + P("M70 150 Q200 120 330 150", 9)
    return g, (0, 20, 400, 150)

# ---------- tag lockups: icon + two-line name, sized so capitals clear 2 mm ----------
def icon_A():
    return P(headstone_shape(60, 6, 96, 124), 9) + P("M60 40 L60 96 M42 58 L78 58", 9), (0, 0, 120, 140)
def icon_B():
    g = P(headstone_shape(42, 10, 46, 64), 8) + P("M42 26 L42 52 M33 36 L51 36", 7)
    g += P("M4 120 Q60 92 116 120", 9) + P("M0 124 L120 124", 9) + pillow(84, 106, 58, 26, 7)
    return g, (0, 0, 120, 130)
def icon_C():
    return pine(78, 124, 112, 7) + P("M6 124 Q34 100 64 124", 9) + P("M0 128 L118 128", 9) + P("M34 108 L34 88 M26 95 L42 95", 6), (0, 8, 120, 124)
def icon_G():
    return f'<circle cx="60" cy="60" r="54" fill="none" stroke="{INK}" stroke-width="9"/>' + T("BMS", "cinzel", 31, 60, 71, 0.12), (0, 0, 120, 120)
def name_block(x, top, h, anchor="start", font="cinzel"):
    """BURY ME over SOFTLY, both lines the same width; total height h."""
    s1 = h * 0.40; w1 = width("BURY ME", font, s1, 0.13)
    s2 = s1 * 1.0; tr2 = (w1 - width("SOFTLY", font, s2, 0)) / (s2 * 5)
    ax = x + (w1 / 2 if anchor == "start" else 0)
    g = T("BURY ME", font, s1, ax, top + s1 * 0.72, 0.13) + T("SOFTLY", font, s2, ax, top + h, tr2)
    return g, w1
def lock_land(icon):
    ig, (ix, iy, iw, ih) = icon()
    H = 100; k = H / ih
    g = f'<g transform="translate({-ix*k:.2f} {-iy*k:.2f}) scale({k:.4f})">{ig}</g>'
    nb, w = name_block(iw * k + 18, 8, 84)
    return g + nb, (0, 0, iw * k + 18 + w, H)
def lock_port(icon):
    ig, (ix, iy, iw, ih) = icon()
    W = 200; k = min(150 / iw, 150 / ih)
    g = f'<g transform="translate({(W-iw*k)/2 - ix*k:.2f} {-iy*k:.2f}) scale({k:.4f})">{ig}</g>'
    nb, w = name_block(W / 2, ih * k + 22, 92, anchor="middle")
    return g + nb, (min(0, (W - w) / 2), 0, max(W, w), ih * k + 22 + 92)
def text_land():
    nb, w = name_block(0, 0, 70); return nb, (0, 0, w, 70)
def F_port():
    return T("Bury Me", "pirata", 84, 150, 80) + T("Softly", "pirata", 84, 150, 170), (0, 16, 300, 170)
def E_port():
    t = T("Bury me", "hand", 110, 150, 100) + T("softly", "hand", 110, 150, 190)
    return t.replace('fill="%s"/>' % INK, 'fill="%s" stroke="%s" stroke-width="5" stroke-linejoin="round"/>' % (INK, INK)), (0, 20, 300, 200)

MARKS = {"A": ("Headstone badge", A), "B": ("Pillow on the grave", B), "C": ("Line-art scene", C), "D": ("Serif wordmark", D),
         "E": ("Hand-lettered", E), "F": ("Gothic", F), "G": ("Monogram seal", G), "H": ("Minimal", H)}
# tag variant per direction: (landscape for neck/small, portrait for the loop label)
TAG_MARK = {"A": (lambda: lock_land(icon_A), lambda: lock_port(icon_A)), "B": (lambda: lock_land(icon_B), lambda: lock_port(icon_B)),
            "C": (lambda: lock_land(icon_C), lambda: lock_port(icon_C)), "D": (D1, text_land), "E": (E, E_port), "F": (text_land, lambda: lock_port(lambda: (T("B", "black", 120, 60, 110), (0, 10, 120, 110)))),
            "G": (lambda: lock_land(icon_G), lambda: lock_port(icon_G)), "H": (H, H)}

def cap_ratio(font):
    from fontTools.ttLib import TTFont
    f = TTFont(os.path.join(sd.FD, sd.FILES[font])); os2 = f["OS/2"]
    ch = getattr(os2, "sCapHeight", 0) or int(f["head"].unitsPerEm * 0.7)
    return ch / f["head"].unitsPerEm
CMD = re.compile(r"([MLQCAZHV])([^MLQCAZHV]*)", re.I)
def bbox(svg):
    """Bounding box of absolute path data + circles, padded by half the stroke width."""
    xs, ys = [], []
    for tag in re.findall(r"<(?:path|circle)[^>]*>", svg):
        sw = float((re.search(r'stroke-width="([\d.]+)"', tag) or [0, 0])[1]) / 2
        if tag.startswith("<circle"):
            a = dict(re.findall(r'(\w+)="([-\d.]+)"', tag)); r = float(a["r"]) + sw
            xs += [float(a["cx"]) - r, float(a["cx"]) + r]; ys += [float(a["cy"]) - r, float(a["cy"]) + r]; continue
        d = re.search(r' d="([^"]+)"', tag).group(1)
        for c, args in CMD.findall(d):
            n = [float(v) for v in re.findall(r"-?\d*\.?\d+", args)]
            if c.upper() == "A":
                for i in range(0, len(n) - 6, 7):
                    rx = n[i]; ex, ey = n[i + 5], n[i + 6]
                    xs += [ex - sw, ex + sw]; ys += [ey - rx - sw, ey + sw]     # half-circle tops (headstones)
                continue
            for i in range(0, len(n) - 1, 2):
                xs += [n[i] - sw, n[i] + sw]; ys += [n[i + 1] - sw, n[i + 1] + sw]
    return (min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))
def color(svg, ink):
    return svg.replace(INK, ink)
def svg_doc(inner, box, w_px=None, bg=None, ink=INK, units=None):
    x, y, w, h = box
    size = f' width="{units[0]}mm" height="{units[1]}mm"' if units else (f' width="{w_px}" height="{w_px*h/w:.0f}"' if w_px else "")
    back = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}"{size}>{back}{color(inner, ink)}</svg>'
def pad(box, p):
    x, y, w, h = box
    return (x - p, y - p, w + 2 * p, h + 2 * p)

# ---------- tags at real size (mm) ----------
LABEL = "#efe9dc"          # natural cotton ground
TAGS = {"neck-50x20": (50, 20, 3.5), "small-38x15": (38, 15, 2.8), "loop-25x50": (25, 50, 3)}   # w, h, margin (mm) (loop: visible face after fold)
def tag_svg(key, mark_inner, box, ink=INK, ground=LABEL):
    W, H, m = TAGS[key]
    x, y, w, h = box if "transform" in mark_inner else bbox(mark_inner)
    k = min((W - 2 * m) / w, (H - 2 * m) / h)
    tx, ty = (W - w * k) / 2 - x * k, (H - h * k) / 2 - y * k
    edge = f'<rect x="0.15" y="0.15" width="{W-0.3}" height="{H-0.3}" fill="{ground}" stroke="#b9ae97" stroke-width="0.3"/>'
    stitch = f'<path d="M1.2 0.8 L1.2 {H-0.8} M{W-1.2} 0.8 L{W-1.2} {H-0.8}" stroke="#9c917b" stroke-width="0.25" stroke-dasharray="0.8 0.6"/>' if key != "loop-25x50" else \
             f'<path d="M0.8 1.2 L{W-0.8} 1.2" stroke="#9c917b" stroke-width="0.25" stroke-dasharray="0.8 0.6"/>'
    # weaving: thicken outlined text by 0.22 mm so hairlines clear 0.5 mm; lift any stroke under 0.55 mm
    inner = mark_inner.replace(f'fill="{INK}"/>', f'fill="{INK}" stroke="{INK}" stroke-width="{0.08/k:.2f}" stroke-linejoin="round"/>')
    inner = re.sub(r'stroke-width="([0-9.]+)"', lambda m: f'stroke-width="{max(float(m.group(1)), 0.55/k):.2f}"', inner)
    body = f'<g transform="translate({tx:.3f} {ty:.3f}) scale({k:.5f})">{color(inner, ink)}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{edge}{stitch}{body}</svg>', k
def size_tab(letter):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 12 10" width="12mm" height="10mm"><rect x="0.15" y="0.15" width="11.7" height="9.7" fill="{LABEL}" stroke="#b9ae97" stroke-width="0.3"/>'
            + T(letter, "cinzelb", 5.4, 6, 7.0) + '</svg>')
def care_label():
    """FTC content/care label template, 34 mm wide; every capital >= 2 mm (Oswald cap height ~0.81 em)."""
    W = 34
    body = [("70% COTTON", 3.0), ("30% HEMP", 3.0), ("EXCLUSIVE OF DECORATION", 2.6), None, ("MADE IN USA", 3.0), ("RN ______", 2.6), None,
            ("MACHINE WASH COLD", 2.6), ("TUMBLE DRY LOW", 2.6), ("DO NOT BLEACH", 2.6), ("COOL IRON IF NEEDED", 2.6), ("NATURAL DYES MAY FADE", 2.6)]
    ns = sd.fitsize("BURY ME SOFTLY", "cinzel", W - 6, 3.4)
    g, y = T("BURY ME SOFTLY", "cinzel", ns * 0.9, W / 2, 7, 0.08), 9.5
    for item in body:
        if not item: y += 1.8; continue
        t, s2 = item; s2 = min(s2, sd.fitsize(t, "osw", W - 5, s2) * 0.98); y += s2 * 1.05
        g += T(t, "osw", s2, W / 2, y, 0.03); y += s2 * 0.35
    H = y + 4
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.1f}" width="{W}mm" height="{H:.1f}mm"><rect x="0.15" y="0.15" width="{W-0.3}" height="{H-0.3:.1f}" fill="#f6f3ec" stroke="#b9ae97" stroke-width="0.3"/>{g}</svg>')
def main():
    os.makedirs(OUT, exist_ok=True)
    report = []
    for key, (name, fn) in MARKS.items():
        inner, b0 = fn()
        bx = pad(b0 if "transform" in inner else bbox(inner), 24)
        open(os.path.join(OUT, f"{key}-logo.svg"), "w").write(svg_doc(inner, bx, 900))
        open(os.path.join(OUT, f"{key}-logo-reversed.svg"), "w").write(svg_doc(inner, bx, 900, bg="#141414", ink="#ece4d0"))
        for tk in TAGS:
            REC.clear()
            fnk = text_land if (tk.startswith("small") and key in "ABCGFD") else TAG_MARK[key][1 if tk.startswith("loop") else 0]
            tinner, tbox = fnk(); recs = list(REC)
            s, k = tag_svg(tk, tinner, tbox)
            open(os.path.join(OUT, f"{key}-tag-{tk}.svg"), "w").write(s)
            cap = min(sz * k * cap_ratio(f) for f, sz in recs) if recs else 0
            report.append((key, tk, round(cap, 2)))
    for L in "S M L XL 2XL 3XL 4XL".split():
        open(os.path.join(OUT, f"size-tab-{L}.svg"), "w").write(size_tab(L))
    open(os.path.join(OUT, "care-label-template.svg"), "w").write(care_label())
    return report

if __name__ == "__main__":
    import json
    rep = main()
    json.dump(rep, open(os.path.join(OUT, "cap-heights.json"), "w"))
    for r in rep: print(*r)

# ---------- review page ----------
NOTES = {
 "A": "A headstone with the name carved in. The most direct read of the name. On the tag: the stone icon beside the name.",
 "B": "A headstone with a pillow on the grave: the joke in 'softly'. The most memorable, but the pillow gets small on the tag (still reads as a cushion at the 50 mm size; drops out on the small tag).",
 "C": "One pine and a grave mound in the same pen style as the sketches, so the logo and the art match.",
 "D": "Name only in wide carved capitals. Quiet and premium; easiest to weave and embroider; needs strong art on the hoodie to carry the brand.",
 "E": "The sketch handwriting, thickened. Friendly and personal; reads more 'merch' than 'label'.",
 "F": "Blackletter. Fits the gothic/alt crowd but is the most common look in dark apparel. Blackletter turns to mush below ~4 mm, so the tags use the plain capitals (loop tag keeps a gothic B).",
 "G": "A BMS seal with the name around it. Good for sleeve, hood back, packaging stickers. The ring text is too small for tags, so tags use the seal with BMS only, next to the name.",
 "H": "Initials and a soft mound line. Cheapest to make and very clean; on its own 'BMS' doesn't say the name, so pair it with the full name somewhere (hang tag, care label).",
}
def build_page():
    K = list(MARKS)
    card = lambda k: f'''<article class="opt" id="opt-{k}"><h3><b>{k}</b> {MARKS[k][0]}</h3>
<div class="pair"><img src="{k}-logo.svg" alt="{MARKS[k][0]} logo"><img class="rev" src="{k}-logo-reversed.svg" alt="{MARKS[k][0]} logo reversed"></div>
<p>{NOTES[k]}</p>
<div class="tags"><figure><img class="t50" src="{k}-tag-neck-50x20.svg" alt="Neck label 50 by 20 mm"><figcaption>Neck 50×20 mm</figcaption></figure>
<figure><img class="t38" src="{k}-tag-small-38x15.svg" alt="Small label 38 by 15 mm"><figcaption>Small 38×15 mm</figcaption></figure>
<figure><img class="t25" src="{k}-tag-loop-25x50.svg" alt="Loop label 25 by 50 mm"><figcaption>Loop 25×50 mm</figcaption></figure></div>
<p class="real">Actual size: <img class="r50" src="{k}-tag-neck-50x20.svg" alt=""> <img class="r25" src="{k}-tag-loop-25x50.svg" alt=""></p></article>'''
    html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bury Me Softly: logo options</title>
<style>
:root{{--bg:#141414;--card:#1f1e1c;--ink:#ece4d0;--dim:#a79f8e;--line:#34312c;--acc:#c9b88f}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,Segoe UI,sans-serif}}
header,section{{max-width:1180px;margin:auto;padding:24px 20px}}
h1{{font:700 clamp(30px,5vw,46px)/1.1 Georgia,serif;letter-spacing:.06em;margin:8px 0}}h2{{font:600 22px/1.3 Georgia,serif;margin:0 0 10px;letter-spacing:.03em}}
.lede{{color:var(--dim);max-width:72ch}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,520px),1fr));gap:18px}}
.opt{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px}}
.opt h3{{margin:0 0 10px;font:600 18px Georgia,serif}}.opt h3 b{{color:var(--acc);margin-right:6px}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}.pair img{{width:100%;aspect-ratio:3/2;object-fit:contain;background:#f1ece2;border-radius:10px;padding:10px}}
.pair img.rev{{background:#141414;border:1px solid var(--line)}}
.opt p{{color:#d6cfbf;margin:10px 0}}
.tags{{display:flex;gap:10px;align-items:flex-start;flex-wrap:wrap;background:#5a564f;border-radius:10px;padding:10px}}
.tags figure{{margin:0}}.tags figcaption{{font-size:12px;color:#e8e2d4}}
.t50{{width:230px}}.t38{{width:175px}}.t25{{width:70px}}
.real{{font-size:13px;color:var(--dim)}}.real img{{vertical-align:middle;margin-left:6px}}.r50{{width:50mm;height:20mm}}.r25{{width:25mm;height:50mm}}
.box{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px}}
.box li{{margin:4px 0}}a{{color:var(--acc)}}
.row{{display:flex;gap:14px;flex-wrap:wrap;align-items:flex-start}}
.mock{{background:#f1ece2;border-radius:12px;padding:10px;width:min(460px,100%)}}
</style></head><body>
<header><p class="lede">Brand name under consideration</p><h1>BURY ME SOFTLY</h1>
<p class="lede">Eight logo directions. Each has a full logo (light and dark), and a version redrawn for the small label sewn into the neck. Every label version was checked by computer at real size: capitals at least 2&nbsp;mm tall and no line thinner than 0.5&nbsp;mm, the usual limits for a woven or embroidered label. Pick one or two to refine.</p></header>
<section class="box"><h2>Check the name first</h2>
<p>A web search on 2026-11-29 found <b>no clothing brand and no trademark</b> using "Bury Me Softly". It did find a print-on-demand shirt with the phrase on TeePublic (a wrestling joke), a 2022 song by The Bankrobber, a 2025 novel by Persephone Steele, and a DeviantArt user named bury-me-softly. None of these is a clothing label, but a web search is not a trademark search. Before paying for labels:</p>
<ul><li>Search the exact phrase and close variants in class 25 (clothing) at <a href="https://tmsearch.uspto.gov/">USPTO trademark search</a>.</li>
<li>Check the domain (.com) and the TikTok and Instagram handles.</li>
<li>Note that sketch 208 already uses "Bury me softly" as a caption; fine to keep as the brand's signature design.</li></ul>
<p class="real">Sources: <a href="https://www.teepublic.com/t-shirt/2632542-bury-me-softly">TeePublic</a> · <a href="https://open.spotify.com/track/6a0AOeXT9XKoZERdt7RxYv">The Bankrobber</a> · <a href="https://www.goodreads.com/en/book/show/242705523-bury-me-softly">Goodreads</a> · <a href="https://www.deviantart.com/bury-me-softly">DeviantArt</a></p></section>
<section><h2>The eight directions</h2><div class="grid">{"".join(card(k) for k in K)}</div></section>
<section><h2>Logo images (the witty marks)</h2><p class="lede">Small one-color pictures that carry the joke on their own: for the chest or sleeve hit, the hood, stickers, the neck label and social avatars. Each comes plain, reversed, with the name underneath, and on a 50×20 mm neck label and a 20×20 mm square label (also checked for woven limits).</p>
<div class="grid">{{ICON_CARDS}}</div></section>
<section class="box"><h2>On the hoodie</h2><div class="row">
<div class="mock"><svg viewBox="0 0 440 300" width="100%" role="img" aria-label="Inside back neck of a hoodie with the A label sewn in">
<path d="M20 300 L20 120 Q120 40 220 40 Q320 40 420 120 L420 300 Z" fill="#2b2a28"/><path d="M60 300 L60 140 Q140 80 220 80 Q300 80 380 140 L380 300 Z" fill="#3a3835"/>
<path d="M90 300 L90 150 Q155 105 220 105 Q285 105 350 150 L350 300 Z" fill="#22211f"/>
<path d="M110 160 Q220 118 330 160" fill="none" stroke="#55524c" stroke-width="3" stroke-dasharray="6 5"/>
<image href="A-tag-neck-50x20.svg" x="160" y="140" width="120" height="48"/><image href="size-tab-M.svg" x="284" y="146" width="28" height="23"/></svg>
<p class="real" style="color:#55524c">Inside back neck (sketch, not to scale): main label centered, size tab beside it.</p></div>
<div style="flex:1;min-width:260px"><p>The size goes on its own small tab (S–4XL) so the main label is the same for every size and cheaper to order. A separate care/content label is required by the FTC (fiber %, country of origin, RN or business name, care) and usually sits in the side seam.</p>
<div class="row"><img src="size-tab-M.svg" alt="Size tab M" style="width:24mm"><img src="size-tab-XL.svg" alt="Size tab XL" style="width:24mm"><img src="care-label-template.svg" alt="Care label template" style="width:34mm"></div>
<p class="real">Care label is a template only: fill in the real fiber blend, origin and RN, and confirm care steps with your fabric's wash test.</p></div></div></section>
<section class="box"><h2>Ordering the labels without plastic</h2><ul>
<li>Most woven "damask" labels are polyester, and most printed cotton labels use pigment ink with an acrylic binder. Both break the no-plastic rule.</li>
<li>Ask for a <b>woven label in 100% cotton yarn</b> (Weavabel lists cotton and organic cotton woven labels; get the yarn composition in writing), or <b>cotton-thread embroidery</b> on cotton tape, or a natural-dye print on cotton.</li>
<li>Ask for <b>sewn edges, no heat-cut or ultrasonic edge, no iron-on backing</b> (those are polyester or glue).</li>
<li>Keep it <b>one color</b> (ink on natural). Cotton yarn holds less detail than polyester and can shrink in hot washes, so pre-wash a sample.</li>
<li>Limits to give the supplier: capitals 2 mm or taller, lines 0.5 mm or thicker. All the label files here meet that.</li>
<li>Ask for a <b>woven proof</b> before the full run, and print this page's labels at 100% scale to judge them at arm's length first.</li></ul>
<p class="real">Sources: <a href="https://superlabelstore.com/blog/woven-label-design-and-best-practices/">Super Label Store</a> · <a href="https://wunderlabel.com/frequently-asked-questions/">Wunderlabel</a> · <a href="https://weavabel.com/labels">Weavabel</a> · <a href="https://www.dutchlabelshop.com/en_us/cotton-labels/">Dutch Label Shop</a> · <a href="https://za.labelpartners.com/design_rules_woven_label.html">Label Partners</a></p></section>
<section class="real">Fonts: Cinzel, UnifrakturCook, Pirata One, Caveat (SIL Open Font License; free for logos). All text is converted to shapes in the files.</section>
</body></html>'''
    ic = "" if "ICONS" not in globals() else "".join(f'''<article class="opt"><h3><b>{k}</b> {n}</h3><div class="pair"><img src="icons/{k}.svg" alt="{n}"><img class="rev" src="icons/{k}-lockup-reversed.svg" alt="{n} with the name"></div><p>{note}</p>
<div class="tags"><figure><img class="t50" src="icons/{k}-tag-neck-50x20.svg" alt="Neck label"><figcaption>Neck 50×20 mm</figcaption></figure><figure><img style="width:92px" src="icons/{k}-tag-square-20x20.svg" alt="Square label"><figcaption>Square 20×20 mm</figcaption></figure></div>
<p class="real">Actual size: <img src="icons/{k}-tag-square-20x20.svg" alt="" style="width:20mm;height:20mm"> <img src="icons/{k}.svg" alt="" style="height:10mm;background:#f1ece2"> 1 cm</p></article>''' for k, (n, _, note) in ICONS.items())
    open(os.path.join(OUT, "index.html"), "w").write(html.replace("{ICON_CARDS}", ic))

if __name__ == "__main__":
    build_page()

# ---------- witty icon marks (one color, 200x200 box) ----------
def dots(pts, r=6):
    return "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{INK}"/>' for x, y in pts)
def tufted_headstone():
    """A headstone upholstered like a Chesterfield sofa: button tufting and a soft rolled edge."""
    g = P(headstone_shape(100, 12, 150, 176), 12)
    g += P(headstone_shape(100, 30, 118, 150).replace(f" L{100+59} {30+150} Z", f" L{100+59} {30+150}").replace(f"M{100-59} {30+150} ", f"M{100-59} {30+150} "), 6)
    # diamond tufting: buttons on a staggered grid, creases between them
    btn = [(100, 70), (72, 104), (128, 104), (100, 138), (72, 172), (128, 172)]
    cre = [((100, 70), (72, 104)), ((100, 70), (128, 104)), ((72, 104), (100, 138)), ((128, 104), (100, 138)), ((100, 138), (72, 172)), ((100, 138), (128, 172))]
    g += "".join(P(f"M{a[0]} {a[1]} Q{(a[0]+b[0])/2 + (4 if a[0] < b[0] else -4)} {(a[1]+b[1])/2} {b[0]} {b[1]}", 6) for a, b in cre)
    g += dots(btn, 7)
    return g + P("M14 188 L186 188", 12)
def grave_bed():
    """The grave made up like a bed: headstone headboard, pillow, blanket turned down over the mound."""
    g = P(headstone_shape(42, 40, 56, 140), 11) + P("M42 70 L42 110 M28 84 L56 84", 8)
    g += pillow(92, 150, 54, 30, 9)
    g += P("M70 180 Q70 128 128 124 Q176 122 188 180", 11)            # blanket over the mound
    g += P("M104 152 Q118 124 136 128 Q132 148 120 156 Z", 8)           # turned-down corner
    g += P("M150 140 Q160 158 160 178", 6)                              # fold
    return g + P("M6 184 L196 184", 12)
def sleeping_skull():
    """Skull asleep on a pillow: closed-eye curves instead of sockets, and a small z."""
    g = pillow(100, 186, 176, 54, 10)
    sx, sy = 96, 104
    g += (f'<path d="M{sx-46} {sy+6} C{sx-52} {sy-62} {sx+52} {sy-62} {sx+46} {sy+6} L{sx+32} {sy+18} L{sx+30} {sy+40} '
          f'L{sx-30} {sy+40} L{sx-32} {sy+18} Z" fill="none" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>')
    g += P(f"M{sx-30} {sy-4} Q{sx-18} {sy+8} {sx-6} {sy-4} M{sx+6} {sy-4} Q{sx+18} {sy+8} {sx+30} {sy-4}", 9)   # closed eyes
    g += P(f"M{sx-5} {sy+20} L{sx} {sy+12} L{sx+5} {sy+20}", 7) + "".join(P(f"M{sx+u} {sy+32} L{sx+u} {sy+40}", 6) for u in (-14, 0, 14))
    g += T("z", "cinzelb", 34, 158, 52) + T("z", "cinzelb", 24, 178, 28)
    return g
def tufted_coffin():
    """Classic six-sided coffin, lid quilted like a mattress."""
    pts = [(100, 8), (146, 26), (160, 66), (132, 192), (68, 192), (40, 66), (54, 26)]
    g = P("M" + " L".join(f"{x} {y}" for x, y in pts) + " Z", 12)
    btn = [(100, 56), (76, 92), (124, 92), (100, 128), (82, 162), (118, 162)]
    cre = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5)]
    g += "".join(P(f"M{btn[a][0]} {btn[a][1]} L{btn[b][0]} {btn[b][1]}", 6) for a, b in cre)
    return g + dots(btn, 7)
def pillow_dumbbell():
    """A dumbbell whose weights are pillows: lift softly."""
    g = P("M62 100 L138 100", 14)
    for cx in (40, 160):
        l, r, t, b = cx - 26, cx + 26, 48, 152
        d = f"M{l} {t} Q{cx} {t+12} {r} {t} Q{r-8} {100} {r} {b} Q{cx} {b-12} {l} {b} Q{l+8} 100 {l} {t} Z"
        g += P(d, 11) + P(f"M{cx-10} {92} Q{cx} {104} {cx+10} {92}", 6)
    return g
def soft_shovel():
    """A grave shovel with a pillow on the blade."""
    g = P("M60 18 L140 18", 12) + P("M100 18 L100 112", 12)
    g += P("M64 112 L136 112 L136 150 Q100 196 64 150 Z", 12)
    return g + pillow(100, 104, 92, 34, 9)

ICONS = {"I1": ("Tufted headstone", tufted_headstone, "A headstone upholstered like a Chesterfield sofa. The whole name in one picture: a grave, made soft."),
         "I2": ("Grave made like a bed", grave_bed, "The headstone is the headboard, the mound is tucked in with a turned-down blanket and a pillow. Reads as 'rest in peace' literally."),
         "I3": ("Sleeping skull", sleeping_skull, "A skull asleep on a pillow, closed eyes and a little z. The friendliest of the set; works great as a sleeve or chest hit."),
         "I4": ("Tufted coffin", tufted_coffin, "A coffin with a quilted mattress lid. Instantly readable even very small."),
         "I5": ("Pillow dumbbell", pillow_dumbbell, "A dumbbell with pillows for weights. The gym side of the brand: lift heavy, rest soft."),
         "I6": ("Soft shovel", soft_shovel, "A grave shovel with a pillow on the blade: someone's digging gently.")}

def build_icons():
    d = os.path.join(OUT, "icons"); os.makedirs(d, exist_ok=True)
    rep = []
    for k, (name, fn, _) in ICONS.items():
        g = fn(); bx = pad(bbox(g), 14)
        open(os.path.join(d, f"{k}.svg"), "w").write(svg_doc(g, bx, 600))
        open(os.path.join(d, f"{k}-reversed.svg"), "w").write(svg_doc(g, bx, 600, bg="#141414", ink="#ece4d0"))
        # lockup: icon above the name
        x, y, w, h = bbox(g); k2 = 150 / max(w, h)
        nb, nw = name_block(100, 0, 1)            # placeholder to keep REC sane
        REC.clear()
        lock = f'<g transform="translate({100 - (x + w / 2) * k2:.2f} {-y * k2:.2f}) scale({k2:.4f})">{g}</g>'
        nb, nw = name_block(100, h * k2 + 20, 64, anchor="middle", font="cinzelb")
        lb = (min(0, 100 - nw / 2) - 16, -16, max(200, nw) + 32, h * k2 + 20 + 64 + 32)
        open(os.path.join(d, f"{k}-lockup.svg"), "w").write(svg_doc(lock + nb, lb, 600))
        open(os.path.join(d, f"{k}-lockup-reversed.svg"), "w").write(svg_doc(lock + nb, lb, 600, bg="#141414", ink="#ece4d0"))
        # tags: icon beside the name on the neck label; icon alone on a 20x20 mm square label
        land = lambda g=g: lock_land(lambda: (g, bbox(g)))
        s, kk = tag_svg("neck-50x20", *land()); open(os.path.join(d, f"{k}-tag-neck-50x20.svg"), "w").write(s)
        TAGS["square-20x20"] = (20, 20, 2.5)
        s, kk = tag_svg("square-20x20", g, bbox(g)); open(os.path.join(d, f"{k}-tag-square-20x20.svg"), "w").write(s)
        rep.append((k, round(kk * 6, 2)))     # width in mm of a 6-unit detail on the square label
    return rep

if __name__ == "__main__":
    print(build_icons())

# ---------- v2 icon fixes ----------
def tuft(cx, cy, cols, rows, dx, dy, clip_w=None):
    """Chesterfield diamond tufting: offset rows of buttons joined by diagonal creases."""
    pts = []
    for r in range(rows):
        n = cols if r % 2 == 0 else cols - 1
        x0 = cx - (n - 1) * dx / 2
        pts += [(x0 + i * dx, cy + r * dy, r) for i in range(n)]
    g = ""
    for (x1, y1, r1) in pts:
        for (x2, y2, r2) in pts:
            if r2 == r1 + 1 and abs(x2 - x1) - dx / 2 < 0.1 and abs(abs(x2 - x1) - dx / 2) < 0.1:
                g += P(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}", 6.5)
    return g + dots([(x, y) for x, y, _ in pts], 7.5)
def tufted_headstone():
    g = P(headstone_shape(100, 10, 156, 178), 12)
    g += tuft(100, 66, 3, 4, 46, 34)
    return g + P("M10 188 L190 188", 12)
def tufted_coffin():
    pts = [(100, 6), (148, 24), (164, 66), (134, 194), (66, 194), (36, 66), (52, 24)]
    g = P("M" + " L".join(f"{x} {y}" for x, y in pts) + " Z", 12)
    return g + tuft(100, 50, 3, 5, 40, 32)
def grave_bed():
    """Headstone headboard, pillow, smooth blanket over the mound with a folded-back hem."""
    g = P(headstone_shape(44, 30, 60, 150), 11) + P("M44 64 L44 110 M28 80 L60 80", 9)
    g += pillow(98, 152, 50, 28, 9)
    g += P("M76 180 L76 160 Q76 150 88 148 L120 140 Q176 132 186 180", 11)   # blanket top edge, over the mound
    g += P("M80 160 L124 150", 8)                                              # folded-back hem line
    return g + P("M6 184 L196 184", 12)
def cushion(cx, cy, w, h, sw=11):
    """Puffy cushion seen edge-on: bulging sides, pinched corners, centre button."""
    l, r, t, b = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    d = (f"M{l} {t} Q{cx} {t-10} {r} {t} Q{r+12} {cy} {r} {b} Q{cx} {b+10} {l} {b} Q{l-12} {cy} {l} {t} Z")
    return P(d, sw) + dots([(cx, cy)], 7)
def pillow_dumbbell():
    g = P("M70 100 L130 100", 14)
    return g + cushion(44, 100, 44, 104) + cushion(156, 100, 44, 104)
def sleep_mask_stone():
    """A headstone wearing a sleep mask (strap behind it), a small z."""
    g = P(headstone_shape(92, 30, 136, 160), 12) + P("M10 190 L176 190", 12)
    g += P("M24 92 L160 92", 7)                                                   # strap
    mask = "M46 80 Q70 70 92 84 Q114 70 138 80 Q146 98 132 112 Q112 120 92 106 Q72 120 52 112 Q38 98 46 80 Z"
    g += f'<path d="{mask}" fill="{INK}"/>'
    g += T("z", "cinzelb", 36, 166, 50) + T("z", "cinzelb", 24, 186, 24)
    return g
ICONS["I1"] = ("Tufted headstone", tufted_headstone, ICONS["I1"][2])
ICONS["I2"] = ("Grave made like a bed", grave_bed, "The headstone is the headboard, with a pillow and a made bed in front of it. 'Rest in peace', taken literally.")
ICONS["I4"] = ("Tufted coffin", tufted_coffin, ICONS["I4"][2])
ICONS["I5"] = ("Cushion dumbbell", pillow_dumbbell, "A dumbbell with puffy cushions for weights. The gym side of the brand: lift heavy, rest soft.")
ICONS["I6"] = ("Headstone in a sleep mask", sleep_mask_stone, "A headstone wearing a sleep mask, dozing. Dead tired, literally. Simple enough to read at 1 cm.")
def tuft(cx, cy, cols, rows, dx, dy, clip_w=None):
    """Buttons in an offset diamond grid, each with four short pinch creases (reads as upholstery, not a net)."""
    g = ""
    for r in range(rows):
        n = cols if r % 2 == 0 else cols - 1
        x0 = cx - (n - 1) * dx / 2
        for i in range(n):
            x, y = x0 + i * dx, cy + r * dy
            g += P(f"M{x-13} {y-10} L{x-5} {y-4} M{x+13} {y-10} L{x+5} {y-4} M{x-13} {y+10} L{x-5} {y+4} M{x+13} {y+10} L{x+5} {y+4}", 6)
            g += dots([(x, y)], 7)
    return g
def tufted_headstone():
    g = P(headstone_shape(100, 10, 156, 178), 12) + P(headstone_shape(100, 30, 118, 158), 6)
    g += tuft(100, 74, 3, 3, 40, 34)
    return g + P("M10 188 L190 188", 12)
def tufted_coffin():
    pts = [(100, 6), (148, 24), (164, 66), (134, 194), (66, 194), (36, 66), (52, 24)]
    g = P("M" + " L".join(f"{x} {y}" for x, y in pts) + " Z", 12)
    return g + tuft(100, 56, 2, 4, 40, 36)
def grave_bed():
    """Headstone headboard; a flat pillow; blanket pulled over the mound with a turned-down hem."""
    g = P(headstone_shape(40, 40, 56, 144), 11) + P("M40 70 L40 112 M26 86 L54 86", 9)
    g += pillow(102, 150, 60, 22, 9)
    g += P("M80 184 L80 166 L190 166 L190 184", 11)          # blanket (box-like bedding over the mound)
    g += P("M80 174 L190 174", 7)                             # turned-down hem
    return g + P("M6 186 L196 186", 12)
def tufted_headstone():
    """Upholstered headstone: padded vertical channels like a headboard, a button at the top of each seam."""
    g = P(headstone_shape(100, 10, 156, 178), 12)
    for x in (61, 100, 139):
        top = 10 + 78 - (78**2 - (x - 100)**2) ** 0.5 + 16
        g += P(f"M{x} {top+10:.1f} Q{x-6} 120 {x} 176", 6) if x != 100 else P(f"M{x} {top+10:.1f} L{x} 176", 6)
        g += dots([(x, top + 4)], 7.5)
    g += "".join(P(f"M{x-10} {y} Q{x} {y+8} {x+10} {y}", 5) for x, y in ((80, 128), (120, 128)))   # puffs
    return g + P("M10 188 L190 188", 12)
def tufted_coffin():
    """Coffin lid padded in channels like a mattress."""
    pts = [(100, 6), (148, 24), (164, 66), (134, 194), (66, 194), (36, 66), (52, 24)]
    g = P("M" + " L".join(f"{x} {y}" for x, y in pts) + " Z", 12)
    for x0, x1 in ((80, 85), (120, 115)):
        g += P(f"M{x0} 34 L{x1} 182", 6) + dots([(x0, 40), (x1 - (x1-x0)*0.02, 110)], 7)
    return g + "".join(P(f"M{x-9} {y} Q{x} {y+7} {x+9} {y}", 5) for x, y in ((62, 80), (100, 80), (138, 80), (100, 150)))
ICONS["I1"] = ("Upholstered headstone", tufted_headstone, "A headstone padded like a headboard. The whole name in one picture: a grave, made soft.")
ICONS["I2"] = ("Grave made like a bed", grave_bed, "The headstone is the headboard, with a pillow and a made bed in front of it. 'Rest in peace', taken literally.")
ICONS["I4"] = ("Padded coffin", tufted_coffin, "A coffin with a padded mattress lid. Readable even very small.")
def coffin_pillow():
    """Open coffin seen from above: lined inside, a big soft pillow at the head end."""
    pts = [(100, 6), (148, 24), (164, 66), (134, 194), (66, 194), (36, 66), (52, 24)]
    inner = [(100, 22), (136, 36), (148, 68), (124, 180), (76, 180), (52, 68), (64, 36)]
    g = P("M" + " L".join(f"{x} {y}" for x, y in pts) + " Z", 12) + P("M" + " L".join(f"{x} {y}" for x, y in inner) + " Z", 6)
    return g + pillow(100, 82, 76, 40, 10)
ICONS.pop("I4", None)
ICONS["I1"] = ("Coffin with a pillow", coffin_pillow, "An open coffin seen from above with a big soft pillow inside. 'Softly' in one look; clear even at 1 cm.")
if __name__ == "__main__":
    import glob
    for f in glob.glob(os.path.join(OUT, "icons", "*")): os.remove(f)
    print(build_icons()); build_page()
