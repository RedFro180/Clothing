"""Item-specific design sketches 401-540 (tees, boxers, crew + ankle socks, beanies, dad caps, sweatpants).
Run: python3 tools/svgs_items.py [ids...]   -> designs/items/<kind>/NNN-slug.svg (2-panel card per idea)
Then:  node tools/svg_sheet.js designs/items   -> PNG cards + overview-<kind>.png contact sheets
Data: tools/item_ideas_data.py. Garments come from tools/items.py, icons from tools/svgs_dark.py (+ set 3).
New art lives in CUSTOM here (not in svgs_dark.ICONS) so the hoodie renders stay unchanged.
NOT used by the website (owner decision 2026-12-04)."""
import os, sys, math
import svgs_dark as S
import svgs_set3  # noqa: F401  (adds set-3 icons to S.ICONS)
import items as IT
import item_ideas_data as D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "designs", "items"))
S.FILES.update({"cinzel": "cinzel-latin-700-normal.woff2", "caveat": "caveat-latin-600-normal.woff2",
                "marker": "permanent-marker-latin-400-normal.woff2"})
E = S.E

# ---------------------------------------------------------------- text helper
def T(text, font, x, y, size, o=None):
    """Outlined text centred on (x, y). o: w (fit width), rot (deg), fill ('fab' or hex), anchor."""
    o = o or {}
    if o.get("w"): size = S.fitsize(text, font, o["w"], size)
    fill = S.FAB if o.get("fill") == "fab" else (o.get("fill") or S.INK)
    g = S.tpath(text, font, size, x, y + size * .35, anchor=o.get("anchor", "middle"), fill=fill)
    if o.get("rot"): g = f'<g transform="rotate({o["rot"]} {x} {y})">{g}</g>'
    return g

def ln(d, w=3, c=None, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c or S.INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def ground():   # fabric-coloured fill used for knockouts inside ink shapes
    return S.FAB

# ---------------------------------------------------------------- stick-skeleton poses (svgs_dark.figure has no flex/run/squat/stretch)
def pose_fig(x, y, s, pose):
    """Simple bone figure, ink line art. (x, y) = centre; height ~180*s."""
    w = max(2.2, 7 * s)
    hx, hy = x, y - 62 * s
    head = S.ICONS["skull"](hx, hy, .38 * s)
    P = {  # (neck, hip, l-hand, l-elbow, r-hand, r-elbow, l-knee, l-foot, r-knee, r-foot) offsets
        "stand": ((0, -38), (0, 30), (-22, 40), (-16, 0), (22, 40), (16, 0), (-10, 62), (-12, 96), (10, 62), (12, 96)),
        "flex": ((0, -38), (0, 30), (-40, -48), (-44, -14), (40, -48), (44, -14), (-12, 62), (-16, 96), (12, 62), (16, 96)),
        "run": ((6, -38), (-2, 28), (30, -4), (24, -22), (-30, 18), (-20, -6), (20, 50), (8, 90), (-18, 56), (-40, 80)),
        "squat": ((10, -30), (-12, 34), (46, -16), (24, -20), (46, -6), (24, -10), (24, 44), (18, 92), (22, 48), (14, 92)),
        "stretch": ((0, -38), (0, 30), (-46, -58), (-30, -28), (46, -58), (30, -28), (-26, 60), (-44, 96), (26, 60), (44, 96)),
    }[pose]
    pt = lambda p: (x + p[0] * s, y + p[1] * s)
    nk, hp = pt(P[0]), pt(P[1])
    g = ln(f"M{nk[0]:.1f} {nk[1]:.1f} L{hp[0]:.1f} {hp[1]:.1f}", w)
    for i in range(3):   # ribs
        yy = nk[1] + (10 + i * 10) * s
        g += ln(f"M{nk[0] - 14 * s:.1f} {yy:.1f} Q{nk[0]:.1f} {yy - 6 * s:.1f} {nk[0] + 14 * s:.1f} {yy:.1f}", w * .6)
    for hand, elb in ((2, 3), (4, 5)):
        e, h = pt(P[elb]), pt(P[hand])
        g += ln(f"M{nk[0]:.1f} {nk[1] + 6 * s:.1f} L{e[0]:.1f} {e[1]:.1f} L{h[0]:.1f} {h[1]:.1f}", w)
    for kn, ft in ((6, 7), (8, 9)):
        k, f = pt(P[kn]), pt(P[ft])
        g += ln(f"M{hp[0]:.1f} {hp[1]:.1f} L{k[0]:.1f} {k[1]:.1f} L{f[0]:.1f} {f[1]:.1f}", w)
    g += ln(f"M{hp[0] - 12 * s:.1f} {hp[1]:.1f} L{hp[0] + 12 * s:.1f} {hp[1]:.1f}", w)
    return g + head

def icon(name, x, y, s, args=None):
    args = dict(args or {})
    if name == "figure" and args.get("pose") in ("flex", "run", "squat", "stretch", None):
        return pose_fig(x, y, s, args.get("pose") or "stand")
    return S.ICONS[name](x, y, s, **args)

# ---------------------------------------------------------------- custom art
def pocket(x=372, y=232, w=74, h=78):
    line = S.shade(S.FAB, .62)
    d = f"M{x - w/2} {y - h/2} L{x + w/2} {y - h/2} L{x + w/2} {y + h/2 - 10} L{x} {y + h/2} L{x - w/2} {y + h/2 - 10} Z"
    return (f'<path d="{d}" fill="{S.shade(S.FAB, .94)}" stroke="{line}" stroke-width="1.6"/>'
            + IT._stitch(f"M{x - w/2 + 5} {y - h/2 + 6} L{x + w/2 - 5} {y - h/2 + 6}", S.shade(S.FAB, .78)))

def pocket_hand(p):
    # hand first, then the pocket over its wrist so it reads as coming OUT of the pocket
    return icon("hand_skel", 372, 170, .78) + pocket()

def pocket_item(p):
    return icon(p["icon"], 372, p.get("y", 186), p.get("s", .3)) + pocket()

def neck_label(p):
    lines = p["lines"]; w, h = 132, 18 + 15 * len(lines)
    g = (f'<rect x="{300 - w/2}" y="128" width="{w}" height="{h}" rx="4" fill="none" stroke="{S.INK}" stroke-width="1.6"/>')
    for i, t in enumerate(lines):
        g += T(t, "type", 300, 146 + i * 15, 11, {"w": w - 14})
    return g

def pit_arrows(p):
    g = ""
    for sx in (-1, 1):
        x0, y0, x1, y1 = 300 + sx * 70, 262, 300 + sx * 140, 228
        g += ln(f"M{x0} {y0} Q{300 + sx * 120} {y0 + 4} {x1} {y1}", 3)
        a = math.atan2(y1 - (y0 + 4), x1 - (300 + sx * 120))
        for da in (2.6, -2.6):
            g += ln(f"M{x1} {y1} L{x1 + 14 * math.cos(a + da):.1f} {y1 + 14 * math.sin(a + da):.1f}", 3)
    return g

def cut_y(p):
    dash = 'stroke-dasharray="9 7"'
    g = ln("M220 138 L300 230 L380 138", 3.5, extra=dash) + ln("M300 230 L300 360", 3.5, extra=dash)
    # scissors
    g += (f'<circle cx="208" cy="128" r="8" fill="none" stroke="{S.INK}" stroke-width="3"/>'
          f'<circle cx="222" cy="114" r="8" fill="none" stroke="{S.INK}" stroke-width="3"/>' + ln("M214 134 L240 150 M228 120 L244 146", 3))
    return g

def hello(p):
    x, y, w, h = 372, 236, 120, 86
    g = (f'<rect x="{x - w/2}" y="{y - h/2}" width="{w}" height="{h}" rx="10" fill="#b3261e"/>'
         f'<rect x="{x - w/2 + 6}" y="{y - h/2 + 30}" width="{w - 12}" height="{h - 40}" fill="#f4efe6"/>')
    g += T("HELLO", "osw", x, y - h/2 + 12, 13, {"fill": "#f4efe6"}) + T("my name is", "type", x, y - h/2 + 24, 8, {"fill": "#f4efe6"})
    g += T(p["name"], "caveat", x, y + 12, 26, {"w": w - 20, "fill": "#171412"})
    return g

def tour(p):
    rows = [("CRADLE", "SOLD OUT"), ("GYM", "SOLD OUT"), ("COUCH", "RESCHEDULED"), ("GRAVE", "ONE NIGHT ONLY")]
    g = T("THE LONG NAP", "black", 300, 170, 40) + T("WORLD TOUR", "osw", 300, 206, 20)
    for i, (a, b) in enumerate(rows):
        y = 262 + i * 52
        g += T(a, "osw", 200, y, 26, {"anchor": "start"}) + T(b, "type", 400, y, 15, {"anchor": "end"})
        g += ln(f"M200 {y + 20} L400 {y + 20}", 1.2)
    g += T("(FOREVER)", "type", 400, 476, 12, {"anchor": "end"})
    return g

def stamp(p):
    x, y, w = p.get("x", 300), p.get("y", 260), p.get("w", 260)
    h = w * .42
    g = (f'<rect x="{x - w/2}" y="{y - h/2}" width="{w}" height="{h}" rx="8" fill="none" stroke="{S.INK}" stroke-width="5"/>'
         f'<rect x="{x - w/2 + 9}" y="{y - h/2 + 9}" width="{w - 18}" height="{h - 18}" rx="4" fill="none" stroke="{S.INK}" stroke-width="2"/>')
    words = p["text"].split()
    if p.get("small") or len(words) > 2:
        half = (len(words) + 1) // 2
        fs = min(30, h * .3)
        g += T(" ".join(words[:half]), "osw", x, y - h * .17, fs, {"w": w - 34}) + T(" ".join(words[half:]), "osw", x, y + h * .19, fs, {"w": w - 34})
    else:
        g += T(p["text"], "osw", x, y, 40, {"w": w - 34})
    return f'<g transform="rotate(-8 {x} {y})">{g}</g>'

def clock_bar(p):
    g = ln("M150 270 L450 270", 8)
    for cx in (190, 410):
        g += f'<circle cx="{cx}" cy="270" r="58" fill="{S.INK}"/><circle cx="{cx}" cy="270" r="48" fill="{S.FAB}"/>'
        for k in range(12):
            a = k * math.pi / 6
            g += ln(f"M{cx + 40 * math.cos(a):.1f} {270 + 40 * math.sin(a):.1f} L{cx + 46 * math.cos(a):.1f} {270 + 46 * math.sin(a):.1f}", 2.5)
        g += ln(f"M{cx} 270 L{cx} 236", 4) + ln(f"M{cx} 270 L{cx + 24} 282", 4)
    return g

def spine(p):
    g = ""
    for i in range(17):
        y = 140 + i * 22; w = 26 + i * .9
        g += f'<rect x="{300 - w/2:.1f}" y="{y}" width="{w:.1f}" height="15" rx="5" fill="{S.INK}"/>'
        g += ln(f"M{300 - w/2 - 12:.1f} {y + 4} L{300 - w/2:.1f} {y + 8}", 3) + ln(f"M{300 + w/2 + 12:.1f} {y + 4} L{300 + w/2:.1f} {y + 8}", 3)
    return g + f'<path d="M272 520 Q300 504 328 520 L318 530 Q300 520 282 530 Z" fill="{S.INK}"/>'

def band(p):
    """Boxer waistband (y150-200) text, repeated; 'odd' replaces the last repeat."""
    t = p["text"]; fs = min(22, S.fitsize(t, "osw", 250, 22))
    reps = 2 if S.measure(t, "osw", fs) > 130 else 3
    xs = (224, 376) if reps == 2 else (196, 300, 404)
    width = 140 if reps == 2 else 96
    g = ""
    for i, x in enumerate(xs):
        tt = p.get("odd") if (p.get("odd") and i == len(xs) - 1) else t
        g += T(tt, "osw", x, 175, 22, {"w": width, "fill": "fab"})
    return g

def pattern(p):
    """All-over print clipped to the boxer body."""
    g = ""
    k = 0
    for row, y in enumerate(range(214, 480, 52)):
        for x in range(150 + (row % 2) * 34, 470, 68):
            nm = p["icon"] if not p.get("alt") or k % 2 == 0 else p["alt"]
            ss = p["s"] * (1.0 if nm == p["icon"] else .9)
            a = (k * 37) % 50 - 25
            g += f'<g transform="rotate({a} {x} {y})">{icon(nm, x, y, ss)}</g>'
            k += 1
    return f'<defs><clipPath id="bxc"><path d="{IT.BOX}"/></clipPath></defs><g clip-path="url(#bxc)">{g}</g>'

def card(p):
    x, y, w, h = p.get("x", 300), p.get("y", 320), p.get("w", 190), p.get("h", 120)
    g = (f'<rect x="{x - w/2}" y="{y - h/2}" width="{w}" height="{h}" rx="6" fill="none" stroke="{S.INK}" stroke-width="4"/>'
         f'<rect x="{x - w/2 + 7}" y="{y - h/2 + 7}" width="{w - 14}" height="{h - 14}" rx="3" fill="none" stroke="{S.INK}" stroke-width="1.5"/>')
    n = len(p["lines"]); step = (h - 24) / n
    for i, t in enumerate(p["lines"]):
        g += T(t, "cinzel", x, y - h/2 + 12 + step * (i + .5), 26 if i == 0 else 20, {"w": w - 30})
    return g

def sign(p):
    g = f'<path d="M210 250 Q300 226 390 250 L390 370 L210 370 Z" fill="{S.INK}"/>'
    for i, t in enumerate(p["lines"]):
        g += T(t, "cinzel", 300, 276 + i * 32, 26, {"w": 160, "fill": "fab"})
    return g

def arrow_down(p):
    x, y = p["x"], p["y"]
    return ln(f"M{x} {y} L{x} {y + 50} M{x - 16} {y + 34} L{x} {y + 50} L{x + 16} {y + 34}", 5)

def horseshoe(p):
    x, y = p["x"], p["y"]
    return (ln(f"M{x - 26} {y + 18} L{x - 26} {y - 4} Q{x - 26} {y - 32} {x} {y - 32} Q{x + 26} {y - 32} {x + 26} {y - 4} L{x + 26} {y + 18}", 11)
            + icon("skull", x, y - 2, .16))

# ---- socks
def sock_toetag(p):
    # tag on the toe, string running back over the foot
    g = ln("M500 506 Q470 470 420 452", 2.5)
    g += f'<g transform="rotate(-18 500 520)"><rect x="474" y="500" width="62" height="38" rx="5" fill="{S.INK}"/>'
    g += f'<circle cx="482" cy="519" r="4" fill="{S.FAB}"/>' + T("TOE", "osw", 512, 512, 11, {"fill": "fab"}) + T("TAG", "osw", 512, 527, 11, {"fill": "fab"}) + '</g>'
    return g

SOLE = "M300 92 Q368 92 372 190 Q378 300 356 380 Q350 440 362 500 Q366 560 300 566 Q234 560 238 500 Q250 440 244 380 Q222 300 228 190 Q232 92 300 92 Z"
def sole_view():
    FAB = S.FAB; line = S.shade(FAB, .62)
    k = "sl"
    defs, over = IT._shade_layers(k, SOLE)
    g = defs + f'<path d="{SOLE}" fill="{FAB}"/>' + over + '</g>'
    g += f'<path d="{SOLE}" fill="none" stroke="{line}" stroke-width="2"/>'
    g += f'<path d="M244 120 Q300 70 356 120 L360 150 Q300 120 240 150 Z" fill="#000" fill-opacity=".12"/>'   # toe
    g += f'<path d="M240 500 Q244 560 300 562 Q356 560 360 500 Q300 520 240 500 Z" fill="#000" fill-opacity=".12"/>'  # heel
    return g

def sole_text(p):
    lines = p["lines"]; n = len(lines)
    g = ""
    y0 = 300 - (n - 1) * 26
    for i, t in enumerate(lines):
        g += T(t, "osw", 300, y0 + i * 52, 44, {"w": 112})
    yb = y0 + n * 52
    if p.get("arrow"):
        g += ln(f"M300 {yb} L300 {yb + 70} M282 {yb + 52} L300 {yb + 70} L318 {yb + 52}", 6)
    if p.get("toe_arrow"):
        g += ln(f"M300 {y0 - 46} L300 {y0 - 110} M284 {y0 - 94} L300 {y0 - 110} L316 {y0 - 94}", 6)
    if p.get("skull"): g += icon("skull", 300, yb + 40, .3)
    if p.get("ghosts"): g += icon("ghost", 274, yb + 44, .32) + icon("ghost", 328, yb + 60, .28)
    return g

def bucket(p):
    x, y = p["x"], p["y"]
    return f'<g transform="rotate(-70 {x} {y})">' + _bucket(x, y) + '</g>'
def _bucket(x, y):
    return (f'<path d="M{x - 30} {y - 34} L{x + 30} {y - 34} L{x + 22} {y + 30} L{x - 22} {y + 30} Z" fill="{S.INK}"/>'
            + ln(f"M{x - 30} {y - 34} Q{x} {y - 74} {x + 30} {y - 34}", 3)
            + f'<ellipse cx="{x}" cy="{y - 34}" rx="30" ry="7" fill="{S.shade(S.INK, .8)}" stroke="{S.FAB}" stroke-width="1.5"/>')

def daisy(x, y, r=12):
    g = ""
    for k in range(8):
        a = k * math.pi / 4
        g += f'<ellipse cx="{x + r * math.cos(a):.1f}" cy="{y + r * math.sin(a):.1f}" rx="{r * .55:.1f}" ry="{r * .3:.1f}" transform="rotate({k * 45} {x + r * math.cos(a):.1f} {y + r * math.sin(a):.1f})" fill="{S.INK}"/>'
    return g + f'<circle cx="{x}" cy="{y}" r="{r * .42:.1f}" fill="{S.FAB}" stroke="{S.INK}" stroke-width="2"/>'

def daisies(p):
    if "x0" in p:   # ankle sock: a clump at the shoe line
        g = ""
        for i in range(p.get("n", 4)):
            x = p["x0"] + i * 34; h = 40 + (i % 2) * 18
            g += ln(f"M{x} {p['y']} Q{x + 6} {p['y'] - h / 2} {x} {p['y'] - h}", 3) + daisy(x, p["y"] - h, 10)
        return g
    g = ""
    for i, (x, y) in enumerate([(250, 520), (300, 520), (350, 522), (400, 516), (446, 506), (490, 512)]):
        h = 36 + (i % 3) * 14
        g += ln(f"M{x} {y + 30} Q{x + 6} {y + 10} {x} {y - h + 30}", 3) + daisy(x, y - h + 30, 11)
    return g

LAST_PAIR = []
def pair_view(a_ops_fn, b_ops_fn, quarter=False):
    """Two socks side by side; each gets its own ops (functions returning svg in sock space)."""
    top, cuff = (IT.QTOP, IT.QCUFF) if quarter else (70, 84)
    LAST_PAIR[:] = [b_ops_fn, quarter]
    g = ""
    for i, (tx, fn, k) in enumerate(((-80, a_ops_fn, "pa"), (180, b_ops_fn, "pb"))):
        if quarter:
            inner = IT.sock("side", k, top, cuff) + fn()
            g += f'<g transform="translate({tx} 40) scale(.6)">{inner}</g>'
        else:
            inner = IT.sock("side", k, top, cuff) + fn()
            g += f'<g transform="translate({tx} 140) scale(.6)">{inner}</g>'
    return g

def pair_words(p):
    q = p.get("quarter")
    y = 330 if q else 250
    def side(word, ic):
        def f():
            out = T(word, "osw", 296, y, 36 if not p.get("small") else 26, {"w": 120})
            if ic: out += icon(ic, 296, y + 110, .42 if ic != "tombstone" else .45, {"label": "", "hand": False} if ic == "tombstone" else None)
            elif not q: out += icon("skull", 296, y + 110, .3)
            return out
        return f
    return pair_view(side(p["a"], p.get("ia")), side(p["b"], p.get("ib")), quarter=q)

def dirt(p):
    top = p["top"]
    k = "dr%d" % top
    path = IT.sock_path(70 if top < 300 else IT.QTOP)
    g = f'<defs><clipPath id="{k}"><path d="{path}"/></clipPath></defs><g clip-path="url(#{k})">'
    pts = " ".join(f"{x},{top + 8 * math.sin(x / 17):.1f}" for x in range(200, 571, 10))
    g += f'<polygon points="200,600 {pts} 570,600" fill="{S.INK}"/>'
    for i in range(40):   # specks of soil above the line
        x = 214 + (i * 47) % 340; y = top - 6 - (i * 13) % 34
        g += f'<circle cx="{x}" cy="{y}" r="{1.5 + (i % 3)}" fill="{S.INK}"/>'
    # worm + roots knocked out
    g += ln(f"M250 {top + 70} q14 -14 28 0 t28 0 t28 0", 5, S.FAB)
    g += ln(f"M330 {top + 20} Q320 {top + 60} 340 {top + 110} M326 {top + 60} L304 {top + 84}", 2, S.FAB)
    return g + '</g>'

def pair_grave(p):
    def clean():
        return icon("skull", 296, 220, .3) + T("ONE FOOT", "osw", 296, 300, 28, {"w": 120})
    def buried():
        return dirt({"top": 300}) + icon("tombstone", 296, 230, .45, {"label": "", "hand": False}) + T("IN THE GRAVE", "osw", 296, 150, 24, {"w": 120})
    return pair_view(clean, buried)

def footprints(p):
    q = p.get("quarter")
    pts = ([(282, 372), (306, 404), (350, 432), (400, 456), (446, 480), (492, 504)] if q
           else [(280, 140), (310, 190), (280, 240), (310, 290), (280, 340), (310, 390), (360, 440), (420, 470)])
    g = ""
    for i, (x, y) in enumerate(pts):
        op = 1 - i / len(pts) * (.85 if q else .2)
        g += f'<g opacity="{op:.2f}"><ellipse cx="{x}" cy="{y}" rx="8" ry="13" fill="{S.INK}"/><circle cx="{x - 2}" cy="{y - 18}" r="4" fill="{S.INK}"/></g>'
    if not q: g += mound({"x": 500, "y": 520, "small": True})
    return g

def zipper(p):
    g = ln("M300 76 L300 380 Q306 430 360 450 L520 500", 10)
    for i in range(46):
        t = i / 46
        if t < .62: x, y = 300, 80 + t / .62 * 300
        else:
            u = (t - .62) / .38; x, y = 312 + u * 200, 420 + u * 78
        g += f'<rect x="{x - 8:.1f}" y="{y - 2:.1f}" width="16" height="4" fill="{S.FAB}" opacity=".7"/>'
    g += f'<rect x="288" y="84" width="24" height="40" rx="5" fill="{S.INK}" stroke="{S.FAB}" stroke-width="2"/>'
    g += T("BODY BAG", "osw", 336, 230, 22, {"rot": 90}) + T("(FEET EDITION)", "type", 262, 230, 13, {"rot": 90})
    return g

def poster(p):
    x, y, w, h = 296, 260, 116, 200
    g = f'<rect x="{x - w/2}" y="{y - h/2}" width="{w}" height="{h}" fill="none" stroke="{S.INK}" stroke-width="4"/>'
    g += T(p["lines"][0], "osw", x, y - h/2 + 24, 30, {"w": w - 16})
    g += f'<path d="M{x - 22} {y - 40} L{x + 22} {y - 40} L{x + 22} {y + 6} Q{x + 22} {y + 16} {x + 34} {y + 22} L{x + 36} {y + 34} L{x - 18} {y + 34} Q{x - 24} {y + 34} {x - 22} {y + 22} Z" fill="{S.INK}"/>'
    for i, t in enumerate(p["lines"][1:]):
        g += T(t, "type", x, y + 52 + i * 16, 13, {"w": w - 14})
    return g

def shoe(p=None):
    """Low sneaker covering the foot of an ankle sock (quarter sock coordinates)."""
    FAB = "#efeae0" if IT._lum(S.FAB) < 450 else "#2b2724"
    line = "#8f877a" if FAB == "#efeae0" else "#111"
    # upper with a padded collar at the ankle, tongue, laces, toe cap, sole with tread
    d = "M200 452 Q206 424 238 426 Q270 436 300 428 Q336 418 356 436 L404 452 Q492 470 540 500 Q566 520 560 548 L204 548 Q194 520 200 452 Z"
    g = f'<path d="{d}" fill="{FAB}" stroke="{line}" stroke-width="2.5" stroke-linejoin="round"/>'
    g += f'<path d="M206 442 Q236 432 268 442 Q298 446 326 434" fill="none" stroke="{line}" stroke-width="7" stroke-linecap="round" opacity=".55"/>'   # collar
    g += f'<path d="M318 432 Q340 416 362 426 L372 448" fill="{S.shade(FAB, .93)}" stroke="{line}" stroke-width="2"/>'   # tongue
    for i in range(4):
        x = 352 + i * 24
        g += f'<circle cx="{x}" cy="{452 + i * 7}" r="3" fill="{line}"/>' + ln(f"M{x - 8} {446 + i * 7} L{x + 14} {462 + i * 7}", 3, line)
    g += f'<path d="M480 486 Q536 498 556 530 L556 548 L470 548 Q474 512 480 486 Z" fill="{S.shade(FAB, .9)}" stroke="{line}" stroke-width="2"/>'  # toe cap
    g += ln("M236 500 Q300 484 360 500 Q420 516 470 506", 2, line, 'opacity=".6"')   # side panel line
    g += f'<path d="M198 546 L562 546 Q570 562 552 574 L210 574 Q194 570 198 546 Z" fill="{S.shade(FAB, .78)}" stroke="{line}" stroke-width="2"/>'
    g += "".join(ln(f"M{x} 564 L{x + 8} 574", 2, line) for x in range(214, 548, 14))
    return g

def banner2(p):
    x, y, w = p["x"], p["y"], p["w"]
    g = f'<path d="M{x - w/2} {y - 12} L{x + w/2} {y - 12} L{x + w/2 + 14} {y} L{x + w/2} {y + 12} L{x - w/2} {y + 12} L{x - w/2 - 14} {y} Z" fill="{S.INK}"/>'
    return g + T(p["text"], "osw", x, y, 16, {"w": w - 8, "fill": "fab"})

def pointer(p):
    x, y = p["x"], p["y"]; big = p.get("big")
    tx = x + (60 if big else 0); ty = y - (0 if big else 56)
    g = f'<circle cx="{x}" cy="{y}" r="{8 if big else 6}" fill="none" stroke="{S.INK}" stroke-width="3"/>'
    if big:
        g += ln(f"M{x + 8} {y} L{x + 40} {y}", 2.5)
        for i, t in enumerate(p["lines"]):
            g += T(t, "type", x + 44, y - 18 + i * 22, 20, {"anchor": "start"})
        return g
    g += ln(f"M{x} {y - 6} L{x} {y - 34}", 2.5)
    for i, t in enumerate(p["lines"]):
        fs = p.get("fs", 15)
        g += T(t, "type", x, ty - 12 - (len(p["lines"]) - 1 - i) * (fs + 4), fs, {"w": 130})
    return g

def monitor_box(p):
    x, y = p["x"], p["y"]
    g = f'<rect x="{x - 40}" y="{y - 26}" width="80" height="52" rx="10" fill="{S.INK}"/>'
    g += f'<rect x="{x - 30}" y="{y - 16}" width="60" height="32" rx="4" fill="{S.FAB}"/>'
    g += ln(f"M{x - 26} {y} L{x - 10} {y} L{x - 4} {y - 12} L{x + 4} {y + 12} L{x + 10} {y} L{x + 26} {y}", 2.5)
    g += f'<rect x="{x - 70}" y="{y - 8}" width="30" height="16" fill="{S.INK}"/><rect x="{x + 40}" y="{y - 8}" width="30" height="16" fill="{S.INK}"/>'
    return g

def heel_tab(p):
    g = f'<path d="M234 212 Q248 204 262 212 L262 262 L234 262 Z" fill="{S.INK}"/>'
    g += T(p["text"], "osw", 248, 238, 12, {"rot": 90, "w": 44, "fill": "fab"})
    return g + T("FOOTNOTE:", "type", 300, 330, 16) + T("temporary.", "type", 300, 352, 16)

def mound(p):
    x, y = p["x"], p["y"]; k = .5 if p.get("small") else 1
    g = f'<path d="M{x - 90 * k} {y} Q{x} {y - 48 * k} {x + 90 * k} {y} Z" fill="{S.INK}"/>'
    g += ln(f"M{x} {y - 34 * k} L{x} {y - 110 * k} M{x - 22 * k} {y - 88 * k} L{x + 22 * k} {y - 88 * k}", 8 * k)
    return g

def shovel(p):
    x, y = p["x"], p["y"]
    return (ln(f"M{x} {y - 70} L{x} {y + 30}", 6) + ln(f"M{x - 14} {y - 70} L{x + 14} {y - 70}", 6)
            + f'<path d="M{x - 18} {y + 26} L{x + 18} {y + 26} L{x + 16} {y + 62} Q{x} {y + 80} {x - 16} {y + 62} Z" fill="{S.INK}"/>')

def worms(p):
    y = p["y"]
    g = ""
    for x0, d in ((240, 1), (346, -1)):
        g += ln(f"M{x0} {y} q10 {-12 * d} 20 0 t20 0 t18 -6", 7)
        g += f'<circle cx="{x0 + 58}" cy="{y - 6}" r="3" fill="{S.FAB}"/>'
    return g

def roots(p):
    g = ""
    for x, dx in ((262, -24), (290, -6), (316, 10), (342, 28)):
        g += ln(f"M{x} 380 Q{x + dx / 2} 410 {x + dx} 460 M{x + dx / 2:.0f} 420 L{x + dx / 2 + 14:.0f} 440", 3)
    return icon("root_skull", 300, 330, .0001) + g   # roots only

def bpatch(p):
    """Beanie cuff patch with a drawn icon + up to two text lines (beanie coords: cuff y380-502)."""
    INK, FAB = S.INK, S.FAB
    x, y, w, h = 300, 440, 200, 104
    ground_c = S.shade(FAB, .78) if IT._lum(FAB) > 360 else S.shade(FAB, 1.32)
    g = (f'<rect x="{x - w/2}" y="{y - h/2}" width="{w}" height="{h}" rx="10" fill="{ground_c}"/>'
         f'<rect x="{x - w/2 + 5}" y="{y - h/2 + 5}" width="{w - 10}" height="{h - 10}" rx="7" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    ic = p.get("icon"); ix, iy = x - 62, y
    old = S.FAB; S.FAB = ground_c
    if ic == "angel":
        ix += 4
        # top-down snow-angel imprint: head, wing fans, skirt fan
        g += (f'<g transform="translate({ix} {iy}) scale(.72) translate({-ix} {-iy})"><path d="M{ix} {iy - 8} Q{ix - 44} {iy - 44} {ix - 40} {iy - 6} Q{ix - 30} {iy + 4} {ix - 12} {iy + 2} L{ix - 30} {iy + 36} '
              f'Q{ix} {iy + 48} {ix + 30} {iy + 36} L{ix + 12} {iy + 2} Q{ix + 30} {iy + 4} {ix + 40} {iy - 6} Q{ix + 44} {iy - 44} {ix} {iy - 8} Z" '
              f'fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
              f'<circle cx="{ix}" cy="{iy - 20}" r="10" fill="none" stroke="{INK}" stroke-width="3"/></g>')
    elif ic == "folder":
        g += (f'<path d="M{ix - 30} {iy - 24} L{ix - 8} {iy - 24} L{ix - 2} {iy - 16} L{ix + 30} {iy - 16} L{ix + 30} {iy + 26} L{ix - 30} {iy + 26} Z" fill="{INK}"/>'
              + f'<rect x="{ix - 20}" y="{iy - 4}" width="40" height="12" fill="{ground_c}"/>' + T("CASE", "osw", ix, iy + 2, 10))
    elif ic == "moon":
        g += icon("moon", ix + 6, iy - 18, .22) + "".join(
            f'<path d="M{ix + dx - 9} {iy + 34} L{ix + dx - 9} {iy + 18} Q{ix + dx} {iy + 8} {ix + dx + 9} {iy + 18} L{ix + dx + 9} {iy + 34} Z" fill="{INK}"/>' for dx in (-22, 0, 22))
    else:
        sc = {"skull": .4, "tombstone": .3, "coffin": .4, "brain": .42, "thermo": .34, "hourglass": .4, "moth": .3,
              "reaper": .26, "bones": .38, "rib_rack": .24}.get(ic, .34)
        args = {"label": "", "hand": False} if ic == "tombstone" else None
        g += icon(ic, ix, iy, sc, args)
        if p.get("beanie_on"):
            g += f'<path d="M{ix - 20} {iy - 16} Q{ix} {iy - 52} {ix + 20} {iy - 16} Z" fill="{INK}"/>' + f'<rect x="{ix - 22}" y="{iy - 20}" width="44" height="9" rx="3" fill="{INK}"/>'
        if p.get("ice"):
            g += f'<rect x="{ix - 32}" y="{iy - 30}" width="64" height="58" rx="8" fill="none" stroke="{INK}" stroke-width="2.5"/>' + ln(f"M{ix + 18} {iy - 22} L{ix + 26} {iy - 12}", 2.5)
        if p.get("zzz"):
            g += T("z", "osw", ix + 30, iy - 30, 14) + T("Z", "osw", ix + 40, iy - 44, 18)
    S.FAB = old
    lines = p["lines"]; n = len(lines)
    for i, t in enumerate(lines):
        g += T(t, "osw", x + 34, y + (i - (n - 1) / 2) * 26, 22, {"w": 116})
    return g

def under_view():
    """Cap seen from below: the underside of the brim + inside of the crown."""
    FAB = S.FAB; line = S.shade(FAB, .62)
    g = f'<path d="M130 210 Q300 150 470 210 Q470 300 300 312 Q130 300 130 210 Z" fill="{S.shade(FAB, .55)}" stroke="{line}" stroke-width="2"/>'
    brim = "M110 300 Q300 250 490 300 Q520 420 470 470 Q300 540 130 470 Q80 420 110 300 Z"
    g += f'<path d="{brim}" fill="{S.shade(FAB, .9)}" stroke="{line}" stroke-width="2"/>'
    for off in (14, 28):
        g += IT._stitch(f"M{130 + off} {470 - off * .4:.0f} Q300 {530 - off:.0f} {470 - off} {470 - off * .4:.0f}", S.shade(FAB, .8))
    g += T("UNDER THE BRIM", "type", 300, 196, 12, {"fill": S.shade(FAB, 1.3) if IT._lum(FAB) < 300 else S.shade(FAB, .4)})
    return g

def under_text(p):
    g = ""
    for i, t in enumerate(p["lines"]):
        g += T(t, "osw", 300, 380 + i * 50, 46, {"w": 300})
    return g + T("(look down)", "type", 300, 470, 14)

def shovels(p):
    x, y = p["x"], p["y"]
    g = ""
    for a in (-35, 35):
        g += f'<g transform="rotate({a} {x} {y})">' + shovel({"x": x, "y": y - 10}).replace('stroke-width="6"', 'stroke-width="5"') + '</g>'
    return f'<g transform="translate({x} {y}) scale(.6) translate({-x} {-y})">{g}</g>'

def arc(p):
    return S.arctext(p["text"], "osw", 26, 300, p["y"] + 120, 150) and (
        '<path d="' + "" + '"/>') if False else _arc(p)

def _arc(p):
    old = S.INK
    out = S.arctext(p["text"], "osw", 24, 300, p["y"] + 110, 140)
    return out if out else T(p["text"], "osw", 300, p["y"], 24)

def strap_text(p):
    return T(p["text"], "osw", 270, 327, 11, {"w": 84}) + ln("M210 300 L182 270", 0)

def fishbone(p):
    x, y = p["x"], p["y"]
    g = f'<path d="M{x - 60} {y} Q{x - 40} {y - 26} {x - 20} {y} Q{x - 40} {y + 26} {x - 60} {y} Z" fill="{S.INK}"/>'
    g += f'<circle cx="{x - 46}" cy="{y - 4}" r="3" fill="{S.FAB}"/>'
    g += ln(f"M{x - 20} {y} L{x + 50} {y}", 4)
    for i in range(5):
        xx = x - 8 + i * 12
        g += ln(f"M{xx} {y - 16} Q{xx + 4} {y} {xx} {y + 16}", 3)
    g += f'<path d="M{x + 50} {y} L{x + 70} {y - 16} L{x + 66} {y} L{x + 70} {y + 16} Z" fill="{S.INK}"/>'
    return g

def golf_grave(p):
    x, y = p["x"], p["y"]
    g = f'<path d="M{x - 60} {y + 26} Q{x} {y - 6} {x + 60} {y + 26} Z" fill="{S.INK}"/>'
    g += ln(f"M{x + 6} {y + 14} L{x + 6} {y - 50}", 3)
    g += f'<path d="M{x + 6} {y - 50} L{x + 40} {y - 40} L{x + 6} {y - 30} Z" fill="{S.INK}"/>'
    return g

def softball(p):
    x, y = p["x"], p["y"]
    return (f'<circle cx="{x}" cy="{y}" r="28" fill="none" stroke="{S.INK}" stroke-width="4"/>'
            + ln(f"M{x - 16} {y - 22} Q{x - 4} {y} {x - 16} {y + 22}", 2.5, extra='stroke-dasharray="3 3"')
            + ln(f"M{x + 16} {y - 22} Q{x + 4} {y} {x + 16} {y + 22}", 2.5, extra='stroke-dasharray="3 3"'))

def tape(p):
    """Measuring tape (or ruler) down the outer leg (viewer's right leg, x ~404-430)."""
    g = f'<path d="M420 116 L440 240 L420 500 L398 500 L418 240 L398 116 Z" fill="{S.INK}"/>' if not p.get("ruler") else \
        f'<path d="M418 116 L438 240 L418 520 L398 520 L418 240 L398 116 Z" fill="none" stroke="{S.INK}" stroke-width="3"/>'
    col = S.FAB if not p.get("ruler") else S.INK
    for i in range(40):
        y = 124 + i * 9.4
        xr = 418 + (20 * (y - 116) / 124 if y < 240 else 20 - 20 * (y - 240) / 260)
        L = 10 if i % 5 == 0 else 5
        g += ln(f"M{xr - 2:.1f} {y:.1f} L{xr - 2 - L:.1f} {y:.1f}", 1.6, col)
    if p.get("ruler"):
        for i, lab in enumerate(["1 FT", "2", "3", "4", "5", "6 FT"]):
            y = 160 + i * 66
            g += T(lab, "osw", 458 if y < 240 else 452 - (y - 240) * .05, y, 11, {"anchor": "start"})
    return g

def coin(p):
    x, y = p["x"], p["y"]
    return (f'<circle cx="{x}" cy="{y - 18}" r="26" fill="{S.INK}"/><circle cx="{x}" cy="{y - 18}" r="19" fill="none" stroke="{S.FAB}" stroke-width="2"/>'
            + T("OBOL", "cinzel", x, y - 18, 11, {"fill": "fab"}))

def leg_prints(p):
    g = ""
    for i in range(7):
        x = 360 + (i % 2) * 16; y = 190 + i * 40
        g += f'<ellipse cx="{x}" cy="{y}" rx="7" ry="11" fill="{S.INK}"/><circle cx="{x - 1}" cy="{y - 15}" r="3.5" fill="{S.INK}"/>'
    return g

def paper(p):
    x, y = p["x"], p["y"]
    g = f'<g transform="rotate(-10 {x} {y})"><rect x="{x - 26}" y="{y - 70}" width="52" height="84" fill="{S.INK}"/>'
    g += T(p["text"], "cinzel", x, y - 46, 9, {"w": 44, "fill": "fab"})
    for i in range(4): g += ln(f"M{x - 18} {y - 30 + i * 9} L{x + 18} {y - 30 + i * 9}", 1.5, S.FAB)
    return g + '</g>'

def key(p):
    x, y = p["x"], p["y"]
    g = f'<circle cx="{x}" cy="{y - 40}" r="14" fill="none" stroke="{S.INK}" stroke-width="5"/>'
    g += icon("skull", x, y - 40, .1)
    g += ln(f"M{x} {y - 26} L{x} {y + 40}", 6) + ln(f"M{x} {y + 30} L{x + 16} {y + 30} M{x} {y + 18} L{x + 12} {y + 18}", 5)
    return g

def drawer(p):
    """Morgue cooler: wall of small doors, one tray pulled out with a sheeted body and a toe tag."""
    g = ""
    for r in range(2):
        for c in range(3):
            x, y = 196 + c * 70, 168 + r * 52
            g += f'<rect x="{x}" y="{y}" width="62" height="44" rx="4" fill="none" stroke="{S.INK}" stroke-width="3"/>'
            g += f'<rect x="{x + 40}" y="{y + 18}" width="14" height="8" rx="2" fill="{S.INK}"/>'
    g += f'<rect x="190" y="272" width="220" height="16" fill="{S.INK}"/>'                       # pulled tray
    g += f'<path d="M206 272 Q214 244 246 248 Q270 236 300 250 Q340 246 380 256 Q398 258 404 272 Z" fill="{S.INK}"/>'   # sheet over body
    g += ln("M404 262 L424 270", 2.5) + f'<rect x="420" y="264" width="26" height="16" rx="3" fill="{S.INK}"/>'          # toe tag
    g += ln("M200 288 L200 318 M400 288 L400 318", 4)
    return g

def lounger(p):
    """Skeleton lying on a beach towel."""
    g = f'<rect x="170" y="282" width="260" height="34" rx="4" fill="none" stroke="{S.INK}" stroke-width="3"/>'
    g += "".join(ln(f"M{x} 284 L{x} 314", 2) for x in range(186, 430, 16))
    g += f'<g transform="rotate(-90 300 270)">{pose_fig(300, 270, .62, "stand")}</g>'
    return g

def sprout_skull(p):
    x, y = p["x"], p["y"]
    g = icon("skull", x, y, .26)
    g += ln(f"M{x} {y - 15} Q{x - 2} {y - 30} {x} {y - 42}", 3)
    g += f'<path d="M{x} {y - 36} Q{x - 20} {y - 52} {x - 26} {y - 40} Q{x - 14} {y - 30} {x} {y - 36} Z" fill="{S.INK}"/>'
    g += f'<path d="M{x} {y - 40} Q{x + 18} {y - 60} {x + 26} {y - 48} Q{x + 14} {y - 36} {x} {y - 40} Z" fill="{S.INK}"/>'
    return g

CUSTOM = dict(sprout_skull=sprout_skull, drawer=drawer, lounger=lounger, pocket_hand=pocket_hand, pocket_item=pocket_item, neck_label=neck_label, pit_arrows=pit_arrows, cut_y=cut_y,
              hello=hello, tour=tour, stamp=stamp, clock_bar=clock_bar, spine=spine, band=band, pattern=pattern, card=card,
              sign=sign, arrow_down=arrow_down, horseshoe=horseshoe, sock_toetag=sock_toetag, sole_text=sole_text,
              pair_words=pair_words, bucket=bucket, daisies=daisies, pair_grave=pair_grave, footprints=footprints,
              zipper=zipper, poster=poster, dirt=dirt, shoe=shoe, banner=banner2, pointer=pointer, monitor_box=monitor_box,
              heel_tab=heel_tab, mound=mound, shovel=shovel, worms=worms, roots=roots, patch=bpatch, under_text=under_text,
              shovels=shovels, arc=_arc, strap_text=strap_text, fishbone=fishbone, golf_grave=golf_grave, softball=softball,
              tape=tape, coin=coin, leg_prints=leg_prints, paper=paper, key=key)

# ---------------------------------------------------------------- views
KIND_NAME = {"tee": "Tee", "underwear": "Boxers", "socks": "Crew socks", "socks-ankle": "Ankle socks",
             "hats-beanie": "Beanie", "hats-cap": "Dad cap", "sweatpants": "Sweatpants"}
VIEW_LABEL = {"front": "Front", "back": "Back", "side": "Side", "sole": "Sole", "pair": "Pair", "under": "Under the brim"}

def garment(kind, view):
    if kind == "tee": return IT.tee(view)
    if kind == "underwear": return IT.boxers(view)
    if kind == "socks":
        return sole_view() if view == "sole" else ("" if view == "pair" else IT.sock("side", "s"))
    if kind == "socks-ankle":
        return "" if view == "pair" else IT.sock("side", "q", IT.QTOP, IT.QCUFF)
    if kind == "hats-beanie": return IT.beanie(view)
    if kind == "hats-cap": return under_view() if view == "under" else IT.cap(view)
    if kind == "sweatpants": return IT.sweatpants(view)

FIT = {"socks": "translate(-44 0)", "socks-ankle": "translate(300 321) scale(1.22) translate(-380 -408)",
       "underwear": IT.ITEMS["underwear"]["fit"], "hats-beanie": IT.ITEMS["hats-beanie"]["fit"],
       "hats-cap": IT.ITEMS["hats-cap"]["fit"]}

def draw_ops(ops):
    g = ""
    for op in ops:
        if op[0] == "i":
            g += icon(op[1], op[2], op[3], op[4], op[5] if len(op) > 5 else None)
        elif op[0] == "t":
            g += T(op[1], op[2], op[3], op[4], op[5], op[6] if len(op) > 6 else None)
        elif op[0] == "x":
            g += CUSTOM[op[1]](op[2])
    return g

def panel(kind, view, ops):
    body = garment(kind, view) + draw_ops(ops)
    if kind == "socks-ankle" and view == "side" and not any(o[0] == "x" and o[1] == "shoe" for o in ops):
        pass
    tf = FIT.get(kind, "")
    if view in ("pair", "sole", "under"): tf = {"sole": "translate(0 0)", "under": "", "pair": ""}[view]
    return f'<g transform="{tf}">{body}</g>' if tf else body

# where custom art sits (garment coordinates) when its params carry no x/y
CENTER = {"pocket_hand": (372, 200, 70), "pocket_item": (372, 214, 60), "neck_label": (300, 170, 80), "pit_arrows": (300, 248, 150),
          "cut_y": (300, 250, 120), "hello": (372, 236, 70), "tour": (300, 320, 150), "clock_bar": (300, 270, 150),
          "spine": (300, 330, 200), "band": (300, 175, 160), "pattern": (300, 330, 170), "card": (300, 320, 100), "sign": (300, 310, 100),
          "sock_toetag": (480, 500, 70), "sole_text": (300, 330, 160), "daisies": (370, 490, 120), "footprints": (380, 360, 160),
          "zipper": (380, 300, 180), "poster": (296, 260, 110), "dirt": (380, 420, 160), "shoe": (380, 500, 0), "heel_tab": (250, 320, 60),
          "patch": (300, 440, 105), "under_text": (300, 400, 150), "strap_text": (280, 327, 60), "tape": (418, 320, 200),
          "leg_prints": (366, 320, 160), "worms": (300, 372, 70), "roots": (300, 410, 70), "drawer": (300, 250, 120), "lounger": (300, 280, 120),
          "pair_words": (300, 300, 0), "pair_grave": (300, 300, 0), "stamp": (300, 260, 130)}

def art_box(ops):
    xs, ys = [], []
    for op in ops:
        if op[0] == "i":
            ext = op[4] * 110; pts = [(op[2], op[3], ext)]
        elif op[0] == "t":
            o = op[6] if len(op) > 6 else {}
            w = o.get("w") or min(S.measure(op[1], op[2], op[5]), 400)
            if o.get("rot"): pts = [(op[3], op[4], w / 2 + 10)]
            else: pts = [(op[3] - w / 2, op[4], op[5]), (op[3] + w / 2, op[4], op[5])]
        else:
            prm = op[2]
            cx, cy, r = CENTER.get(op[1], (prm.get("x", 300), prm.get("y", 300), 80))
            if "x" in prm and op[1] not in ("pointer",): cx, cy = prm["x"], prm.get("y", cy)
            if op[1] == "pointer": cx, cy, r = prm["x"], prm["y"] - 30, 80
            if op[1] in ("pair_words", "pair_grave"): cx, cy, r = (280, 290, 125) if prm.get("quarter") else (280, 330, 160)
            pts = [(cx, cy, r or 120)]
        for x, y, r in pts:
            xs += [x - r, x + r]; ys += [y - r, y + r]
    if not xs: return None
    x0, x1, y0, y1 = min(xs) - 30, max(xs) + 30, min(ys) - 30, max(ys) + 30
    w, h = x1 - x0, y1 - y0
    side = max(w, h, 220)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return f"{cx - side / 2:.0f} {cy - side / 2:.0f} {side:.0f} {side:.0f}"

def close_panel(kind, view, ops):
    """Close-up of the print, drawn without the fit transform so the crop is in garment coordinates."""
    if view == "pair":   # second sock on its own, full size
        draw_ops(ops); fn, q = LAST_PAIR
        body = (IT.sock("side", "one", IT.QTOP, IT.QCUFF) if q else IT.sock("side", "one")) + fn()
        return ("one", f'<g transform="{FIT[kind]}">{body}</g>', IT.VB)
    vb = art_box(ops) or IT.VB
    return ("close", garment(kind, view) + draw_ops(ops), vb)

def card_svg(idea):
    S.FAB, S.INK = S.PALETTE[idea["c"]][1], S.PALETTE[idea["c"]][2]
    cname = S.PALETTE[idea["c"]][0]
    kind, views = idea["kind"], idea["v"]
    vs = list(views)
    p1 = (vs[0], panel(kind, vs[0], views[vs[0]]))
    if len(vs) > 1:
        p2 = (vs[1], panel(kind, vs[1], views[vs[1]]), IT.VB)
    else:
        p2 = close_panel(kind, vs[0], views[vs[0]])
    W, H = 1160, 760
    bg = "#f3f1ec"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
           f'<title>{idea["id"]} {E(KIND_NAME[kind])}: {E(idea["cap"])}</title>', S.DEFS,
           f'<rect width="{W}" height="{H}" fill="{bg}"/>']
    for i, pn in enumerate((p1, p2)):
        vb = pn[2] if len(pn) > 2 else IT.VB
        x = 20 + i * 570
        out.append(f'<rect x="{x}" y="20" width="550" height="560" rx="14" fill="#e8e2d6"/>')
        out.append(f'<svg x="{x}" y="20" width="550" height="560" viewBox="{vb}" preserveAspectRatio="xMidYMid meet">'
                   f'<g filter="url(#grunge)">{pn[1]}</g></svg>')
        lab = {"close": "Close-up", "one": "One sock"}.get(pn[0]) or VIEW_LABEL[pn[0]]
        out.append(S.tpath(lab.upper(), "osw", 13, x + 18, 46, anchor="start", fill="#6b6357"))
    # footer
    ink = "#1a1714"
    out.append(S.tpath(f'{idea["id"]}  {KIND_NAME[kind].upper()}', "osw", 18, 24, 614, anchor="start", fill="#8f2a25"))
    cap = idea["cap"]
    out.append(S.tpath(cap, "type", S.fitsize(cap, "type", 1110, 30), 24, 652, anchor="start", fill=ink))
    sc = sum(idea["sc"])
    meta = f'{idea["place"]}  ·  score {sc}/12  ·  ad risk {idea["risk"]}  ·  {cname.split(" (")[0]}'
    out.append(S.tpath(meta, "type", S.fitsize(meta, "type", 1110, 15), 24, 684, anchor="start", fill="#4b453d"))
    why = idea["why"]
    out.append(S.tpath(why, "type", S.fitsize(why, "type", 1110, 14), 24, 712, anchor="start", fill="#6b6357"))
    out.append("</svg>")
    return "\n".join(out)

def fname(idea): return f'{idea["id"]}-{idea["slug"]}.svg'

def main(ids):
    n = 0
    for idea in D.IDEAS:
        if ids and idea["id"] not in ids: continue
        d = os.path.join(OUT, idea["kind"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, fname(idea)), "w").write(card_svg(idea))
        n += 1
    print(f"wrote {n} cards to {OUT}")

if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]])
