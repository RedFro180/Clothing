"""Bury Me Softly set 2 (2026-12-04): new brand art in the spirit of the owner's 4 designs
(cotton, soft burial mood, bone/rose ink on dark) but different subjects, tone, layout and style.
Style: carved block print (linocut look): solid ink shapes with carved gouge lines, slightly rough edges,
1-2 inks. Fits natural-dye block printing and mordant-paste screen printing (no plastic inks).
No skulls or bones (Meta ad rule on visible bones), no blood, no religious imagery.
Run: python3 tools/bms_set.py && node tools/svg_sheet.js designs/bms-set
Output: designs/bms-set/set2/NN-slug.svg (card: art + hoodie front/back + notes)."""
import os, sys, math, random, html
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import svgs_dark as sd

sd.FILES.update({"cinzel": "cinzel-latin-700-normal.woff2", "cinzelb": "cinzel-latin-900-normal.woff2",
                 "corm": "cormorant-garamond-latin-700-normal.woff2", "fell": "im-fell-english-sc-latin-400-normal.woff2",
                 "hand": "caveat-latin-600-normal.woff2"})
OUT = os.path.normpath(os.path.join(HERE, "..", "designs", "bms-set", "set2"))
E = html.escape
INK = "#ece4d0"; ACC = INK
R = math.radians

# ---------------------------------------------------------------- drawing kit
class Art:
    """ink = shapes in ink; mask = ordered ops ('cut' black / 'keep' white) applied over all ink."""
    def __init__(self): self.ink = []; self.mask = []
    def add(self, s): self.ink.append(s); return self
    def cut(self, s): self.mask.append(s.replace("FILL", "#000").replace("STROKE", "#000")); return self
    def keep(self, s): self.mask.append(s.replace("FILL", "#fff").replace("STROKE", "#fff")); return self

def P(d, col=None, w=None, cap="round"):
    if w: return f'<path d="{d}" fill="none" stroke="{col or INK}" stroke-width="{w:.2f}" stroke-linecap="{cap}" stroke-linejoin="round"/>'
    return f'<path d="{d}" fill="{col or INK}"/>'
def C(x, y, r, col=None): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{col or INK}"/>'
def CS(x, y, r, w, col): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="none" stroke="{col}" stroke-width="{w:.2f}"/>'
def MC(x, y, r): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="FILL"/>'
def MP(d, w=None):
    if w: return f'<path d="{d}" fill="none" stroke="STROKE" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<path d="{d}" fill="FILL"/>'
def T(text, font, size, x, y, col=None, track=0.0):
    col = col or INK
    ws = [sd.measure(c, font, size) for c in text]
    tot = sum(ws) + track * size * (len(text) - 1)
    cx = x - tot / 2; out = ""
    for c, w in zip(text, ws):
        if c != " ": out += sd.tpath(c, font, size, cx, y, anchor="start", fill=col)
        cx += w + track * size
    return out
def TW(text, font, size, track=0.0):
    return sum(sd.measure(c, font, size) for c in text) + track * size * (len(text) - 1)
def fit(text, font, width, maxs, track=0.0): return min(maxs, width / TW(text, font, 1, track))
def pt(cx, cy, r, a): return cx + r * math.cos(R(a)), cy + r * math.sin(R(a))
def tr(d, x, y, a=0, s=1):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({s:.3f})">{d}</g>'

def leaf_d(L, W):
    return f"M0 0 C{L*.25:.1f} {-W:.1f} {L*.7:.1f} {-W*.9:.1f} {L:.1f} 0 C{L*.7:.1f} {W*.9:.1f} {L*.25:.1f} {W:.1f} 0 0Z"
def leaf(a, x, y, ang, L, W, col=None, veins=True):
    a.add(tr(P(leaf_d(L, W), col), x, y, ang))
    m = MP(f"M{L*.12:.1f} 0 L{L*.88:.1f} 0", max(1.2, W * .16))
    if veins:
        for t in (.3, .5, .7):
            m += MP(f"M{L*t:.1f} 0 L{L*(t+.14):.1f} {-W*.55:.1f} M{L*t:.1f} 0 L{L*(t+.14):.1f} {W*.55:.1f}", max(.8, W * .09))
    a.cut(tr(m, x, y, ang))

def stem(a, d, w, col=None): a.add(P(d, col, w))

# ---- poppy, seen from the front (poppy = sleep in grave symbolism)
def poppy(a, cx, cy, r, col=None, rot=0):
    col = col or ACC
    for k in range(4):
        x, y = pt(cx, cy, r * .44, 45 + 90 * k + rot); a.add(C(x, y, r * .62, col))
    for k in range(4):
        x1, y1 = pt(cx, cy, r * .33, 90 * k + rot); x2, y2 = pt(cx, cy, r * 1.08, 90 * k + rot + 6)
        a.cut(MP(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}", r * .07))
        for da in (-24, -8, 10, 25):
            ang = 45 + 90 * k + rot + da
            x1, y1 = pt(cx, cy, r * .42, ang); xm, ym = pt(cx, cy, r * .66, ang + 4); x2, y2 = pt(cx, cy, r * (.86 - abs(da) * .006), ang + 2)
            a.cut(MP(f"M{x1:.1f} {y1:.1f} Q{xm:.1f} {ym:.1f} {x2:.1f} {y2:.1f}", r * .028))
    a.cut(MC(cx, cy, r * .33)); a.add(C(cx, cy, r * .2, INK)); a.keep(MC(cx, cy, r * .2))
    for k in range(18):
        x, y = pt(cx, cy, r * .265, k * 20); a.add(C(x, y, r * .035, INK)); a.keep(MC(x, y, r * .035))
    for k in range(8):
        x2, y2 = pt(cx, cy, r * .16, k * 45 + rot); a.cut(MP(f"M{cx:.1f} {cy:.1f} L{x2:.1f} {y2:.1f}", r * .03))

def poppy_bud(a, x, y, s, ang=0):
    """drooping bud with hairy neck"""
    d = f"M0 0 C{-9*s:.1f} {6*s:.1f} {-11*s:.1f} {24*s:.1f} 0 {32*s:.1f} C{11*s:.1f} {24*s:.1f} {9*s:.1f} {6*s:.1f} 0 0Z"
    a.add(tr(P(d), x, y, ang)); a.cut(tr(MP(f"M{-2*s:.1f} {8*s:.1f} Q{-4*s:.1f} {18*s:.1f} 0 {27*s:.1f}", 1.6 * s), x, y, ang))

def poppy_pod(a, x, y, s):
    a.add(P(f"M{x-9*s:.1f} {y:.1f} C{x-12*s:.1f} {y-14*s:.1f} {x+12*s:.1f} {y-14*s:.1f} {x+9*s:.1f} {y:.1f} C{x+7*s:.1f} {y+10*s:.1f} {x-7*s:.1f} {y+10*s:.1f} {x-9*s:.1f} {y:.1f}Z"))
    a.add(P(f"M{x-11*s:.1f} {y-11*s:.1f} L{x+11*s:.1f} {y-11*s:.1f} L{x+8*s:.1f} {y-14*s:.1f} L{x-8*s:.1f} {y-14*s:.1f}Z"))
    a.cut(MP(f"M{x-4*s:.1f} {y-7*s:.1f} Q{x-5*s:.1f} {y:.1f} {x-3*s:.1f} {y+5*s:.1f} M{x+4*s:.1f} {y-7*s:.1f} Q{x+5*s:.1f} {y:.1f} {x+3*s:.1f} {y+5*s:.1f}", 1.3 * s))

# ---- cotton boll (the brand's fiber)
def cotton(a, cx, cy, r, bracts=True, col=None):
    col = col or INK
    lobes = [(0, -.42, .48), (-.5, -.12, .44), (.5, -.12, .44), (-.27, .3, .43), (.27, .3, .43)]
    if bracts:
        for ang in (150, 115, 65, 30, 90):
            x, y = pt(cx, cy + r * .1, r * .2, ang)
            leaf(a, x, y, ang, r * 1.05, r * .26, col, veins=False)
    for dx, dy, rr in lobes:
        x, y = cx + dx * r, cy + dy * r
        a.add(C(x, y, rr * r, col))
    for dx, dy, rr in lobes:
        x, y = cx + dx * r, cy + dy * r
        a.cut(MC(x, y, rr * r + r * .055)); a.keep(MC(x, y, rr * r))
        for k, (a0, a1, f) in enumerate(((140, 200, .72), (150, 190, .5), (-40, 10, .7))):
            p0 = pt(x, y, rr * r * f, a0); p1 = pt(x, y, rr * r * f, a1)
            a.cut(MP(f"M{p0[0]:.1f} {p0[1]:.1f} A{rr*r*f:.1f} {rr*r*f:.1f} 0 0 1 {p1[0]:.1f} {p1[1]:.1f}", r * (.045 if k == 0 else .03)))
        a.cut(MC(x + rr * r * .32, y - rr * r * .35, r * .035))

# ---- moth (night, soul, drawn to light)
def moth(a, cx, cy, s, col=None):
    col = col or INK
    fw = "M4 -14 C40 -70 128 -104 182 -82 C196 -50 160 -6 104 12 C64 22 30 14 4 4Z"
    hw = "M4 6 C44 10 114 28 124 66 C120 108 66 120 34 98 C16 78 8 44 4 22Z"
    for sx in (1, -1):
        g = f'<g transform="translate({cx:.1f} {cy:.1f}) scale({sx*s:.3f} {s:.3f})">'
        a.add(g + P(hw, col) + P(fw, col) + "</g>")
        m = MP(hw.replace("M4 6", "M4 6"), 0) if False else ""
        # wing edges between fore and hind wing
        m += MP("M8 9 C50 16 90 15 112 9", 5)
        # veins
        for d in ("M10 -6 C60 -40 120 -66 170 -74", "M12 -2 C70 -20 120 -30 160 -36", "M14 2 C70 0 110 -4 140 -6",
                  "M12 14 C50 30 90 50 110 72", "M10 18 C40 44 60 70 70 96", "M8 20 C22 46 28 70 32 88"):
            m += MP(d, 2.2)
        # margin band
        m += MP("M48 -58 C100 -90 150 -92 170 -78 C178 -56 156 -26 120 -6", 3.2)
        m += MP("M118 34 C122 56 118 86 92 100", 3.2)
        # eyespot on the hind wing
        m += MC(84, 62, 15)
        g2 = f'<g transform="translate({cx:.1f} {cy:.1f}) scale({sx*s:.3f} {s:.3f})">'
        a.cut(g2 + m + "</g>")
        a.keep(g2 + MC(84, 62, 9.5) + "</g>"); a.cut(g2 + MC(84, 62, 4) + "</g>")
        # dots on the forewing edge
        dots = "".join(MC(x, y, 2.6) for x, y in ((150, -74), (162, -66), (168, -54), (164, -40)))
        a.cut(g2 + dots + "</g>")
        # feathered antenna
        ant = f"M6 -46 C20 -80 44 -104 72 -116"
        a.add(g2.replace("FILL", "") + P(ant, col, 3) + "".join(
            P(f"M{x:.1f} {y:.1f} l{8:.1f} {-2:.1f} M{x:.1f} {y:.1f} l{-2:.1f} {-8:.1f}", col, 1.8)
            for x, y in ((24, -78), (34, -88), (44, -97), (54, -104), (63, -110))) + "</g>")
    # body: gap then body
    bd = f"M{cx:.1f} {cy-44*s:.1f} C{cx+16*s:.1f} {cy-40*s:.1f} {cx+16*s:.1f} {cy+60*s:.1f} {cx:.1f} {cy+92*s:.1f} C{cx-16*s:.1f} {cy+60*s:.1f} {cx-16*s:.1f} {cy-40*s:.1f} {cx:.1f} {cy-44*s:.1f}Z"
    a.add(P(bd, col)); a.add(C(cx, cy - 52 * s, 11 * s, col))
    a.cut(MP(bd, 7 * s)); a.keep(MP(bd))
    a.cut(MC(cx, cy - 52 * s, 13.5 * s)); a.keep(MC(cx, cy - 52 * s, 10.5 * s))
    for k in range(6):
        y = cy + (2 + k * 13) * s; w = (13 - k * 1.4) * s
        a.cut(MP(f"M{cx-w:.1f} {y:.1f} Q{cx:.1f} {y+4*s:.1f} {cx+w:.1f} {y:.1f}", 2.2 * s))
    a.cut(MP(f"M{cx:.1f} {cy-38*s:.1f} L{cx:.1f} {cy-8*s:.1f}", 2 * s))

# ---- ivy leaf
def ivy(a, x, y, ang, s, col=None):
    d = ("M0 0 C-6 -3 -15 -1 -18 -9 C-12 -12 -10 -18 -6 -21 L0 -32 L6 -21 C10 -18 12 -12 18 -9 C15 -1 6 -3 0 0Z")
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f}) scale({s:.3f})">'
    a.add(g + P(d, col) + "</g>")
    a.cut(g + MP("M0 -3 L0 -26 M0 -8 L-11 -12 M0 -8 L11 -12", 1.6) + "</g>")

# ---------------------------------------------------------------- the designs (600 x 600 art box)
def d01_willow():
    a = Art()
    # ground
    a.add(P("M60 470 C160 452 230 446 300 446 C380 446 450 452 540 470 L540 480 L60 480Z"))
    for x in range(80, 530, 22):
        a.cut(MP(f"M{x} {474} l{6} {-8}", 2))
    # trunk
    a.add(P("M266 452 C276 400 270 330 282 262 L300 248 L318 262 C324 330 320 400 336 452 C318 446 284 446 266 452Z"))
    for d in ("M286 440 C288 380 286 320 292 268", "M304 442 C306 380 306 330 308 280", "M318 438 C314 396 314 350 312 300"):
        a.cut(MP(d, 2.4))
    # main branches arch up and out, then droop (weeping willow); strands hang from them
    def bez(p, t):
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p; u = 1 - t
        return (u**3*x0 + 3*u*u*t*x1 + 3*u*t*t*x2 + t**3*x3, u**3*y0 + 3*u*u*t*y1 + 3*u*t*t*y2 + t**3*y3)
    brs = [((296, 270), (270, 170), (190, 140), (120, 230)), ((304, 270), (330, 170), (410, 140), (480, 230)),
           ((298, 262), (280, 140), (220, 110), (170, 150)), ((302, 262), (320, 140), (380, 110), (430, 150)),
           ((300, 262), (296, 180), (300, 130), (300, 112))]
    for b in brs:
        stem(a, "M%.0f %.0f C%.0f %.0f %.0f %.0f %.0f %.0f" % tuple(v for q in b for v in q), 8 if b[0][1] == 270 else 6)
    random.seed(4)
    for bi, b in enumerate(brs):
        n = 9 if bi < 4 else 4
        for k in range(n):
            t = .25 + .75 * (k + random.uniform(-.3, .3)) / n
            sx, sy = bez(b, t)
            bottom = random.uniform(395, 432) - abs(sx - 300) * .25
            L = bottom - sy
            if L < 60: continue
            dx = (sx - 300) * .06
            stem(a, f"M{sx:.1f} {sy:.1f} Q{sx+dx:.1f} {sy+L*.55:.1f} {sx+dx*1.6:.1f} {sy+L:.1f}", 2.2)
            for j in range(2, int(L / 13)):
                u = j * 13 / L
                px = sx + dx * (2 * u * (1 - u) * 1 + 1.6 * u * u); py = sy + L * u
                side = 1 if j % 2 else -1
                a.add(tr(P(leaf_d(12, 3)), px, py, 90 + side * 32))
    # three small flowers at the base
    for x, h in ((220, 26), (372, 30), (392, 20)):
        stem(a, f"M{x} 452 L{x+2} {452-h}", 2.2)
        for k in range(5):
            px, py = pt(x + 2, 452 - h - 5, 5, k * 72); a.add(C(px, py, 3.6))
        a.cut(MC(x + 2, 452 - h - 5, 2))
    a.add(T("GRIEF GROWS SLOW.", "cinzel", fit("GRIEF GROWS SLOW.", "cinzel", 400, 34, .12), 300, 532, track=.12))
    a.add(P("M200 552 L270 552 M330 552 L400 552", None, 1.6)); a.add(C(300, 552, 3))
    return a

def d02_poppies():
    a = Art()
    stem(a, "M300 470 C296 400 250 330 210 270", 4.5, INK)
    stem(a, "M300 470 C304 390 330 300 372 236", 4.5, INK)
    stem(a, "M300 470 C300 410 300 360 298 330", 4, INK)
    stem(a, "M300 470 C290 420 220 390 170 384", 3.5, INK)
    for x, y, ang in ((262, 400, -130), (318, 368, -50), (300, 430, -95), (338, 420, -60), (240, 380, 200)):
        leaf(a, x, y, ang, 56, 12, INK)
    poppy(a, 210, 230, 70, ACC, 8)
    poppy(a, 378, 200, 82, ACC, -12)
    poppy_bud(a, 170, 384, 1.4, -30)
    poppy_pod(a, 298, 320, 1.4)
    a.add(T("REST IS NOT", "cinzel", 40, 300, 528, INK, .1))
    a.add(T("GIVING UP.", "cinzel", 40, 300, 576, INK, .1))
    return a

def d03_moth():
    a = Art()
    moth(a, 300, 250, 1.28)
    a.add(T("drawn to the soft light", "corm", fit("drawn to the soft light", "corm", 440, 46), 300, 520))
    a.add(P("M180 548 L420 548", None, 1.4))
    return a

def d04_urn():
    a = Art()
    half = [(0, 112), (16, 112), (16, 120), (34, 124), (36, 132), (18, 140), (26, 152), (60, 168), (96, 196), (112, 236),
            (108, 290), (86, 338), (56, 364), (34, 372), (30, 392), (58, 404), (64, 420), (0, 420)]
    def path(pts):
        right = " ".join(f"L{300+x} {y}" for x, y in pts)
        left = " ".join(f"L{300-x} {y}" for x, y in reversed(pts))
        return f"M300 {pts[0][1]} {right} {left}Z"
    d = path(half)
    a.add(P(d))
    a.add(C(300, 104, 11))
    # carved bands and fluting
    a.cut(MP("M228 196 Q300 214 372 196", 3)); a.cut(MP("M236 186 Q300 204 364 186", 1.6))
    a.cut(MP("M270 140 L330 140", 2.4)); a.cut(MP("M244 372 L356 372", 2.4)); a.cut(MP("M244 404 L356 404", 2.4))
    for k in range(-5, 6):
        x = 300 + k * 17
        a.cut(MP(f"M{x} 300 Q{x+k*2} 326 {x+k*3.5} {352 - abs(k)*2}", 2.6))
    a.cut(MP("M230 232 C226 260 232 286 246 304", 3.2))   # highlight
    # ivy climbing from the base
    stem(a, "M232 440 C170 410 150 360 166 300 C176 256 164 220 180 186", 3.2)
    stem(a, "M368 440 C430 414 450 370 436 320 C428 290 440 266 430 240", 3.2)
    for x, y, ang, sc in ((196, 428, -70, 1.5), (160, 380, -40, 1.5), (176, 340, 50, 1.4), (158, 296, -30, 1.4),
                          (178, 250, 40, 1.3), (168, 208, -30, 1.2), (404, 430, 70, 1.5), (446, 384, 40, 1.5),
                          (424, 340, -50, 1.4), (444, 296, 30, 1.3), (430, 254, -20, 1.2)):
        ivy(a, x, y, ang, sc)
    # steam, like a mug: the joke
    for k, x in enumerate((276, 300, 324)):
        stem(a, f"M{x} 88 C{x-14} 70 {x+14} 54 {x} 36 C{x-12} 22 {x+8} 12 {x+2} 2", 3.6)
    a.add(P("M200 440 L400 440", None, 3))
    a.add(T("KEEP WARM.", "cinzel", 50, 300, 516, track=.14))
    return a

def calla(a, x, y, ang, s):
    """calla lily (funeral flower) lying at an angle; (x,y) = end of the stem"""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f}) scale({s:.3f})">'
    spathe = "M150 0 C170 -26 214 -40 250 -30 C272 -24 286 -10 290 2 C270 0 250 10 236 24 C210 34 176 22 150 0Z"
    a.add(g + P("M0 0 C50 -2 100 -2 152 0", None, 6) + P(spathe) + "</g>")
    a.cut(g + MP("M160 0 C190 -14 228 -18 262 -12", 2.4) + MP("M244 22 C256 8 270 2 286 2", 2.2) + "</g>")
    a.add(g + P("M168 -2 C188 -6 206 -6 222 -2", None, 5) + "</g>")
    a.cut(g + MP("M166 4 C188 0 206 0 226 4", 2) + "</g>")

def d05_lilies():
    a = Art()
    # barbell
    a.add(P("M40 330 L560 330", None, 9, "butt"))
    for x, w, h in ((96, 26, 190), (126, 22, 150), (152, 12, 70), (504, 26, 190), (474, 22, 150), (448, 12, 70)):
        a.add(f'<rect x="{x-w/2}" y="{330-h/2}" width="{w}" height="{h}" rx="6" fill="{INK}"/>')
    for x in (96, 504):
        a.cut(MP(f"M{x-6} 250 L{x-6} 410", 2.4)); a.cut(MC(x, 330, 7))
    for x in (126, 474): a.cut(MP(f"M{x-4} 270 L{x-4} 390", 2))
    # floor
    a.add(P("M40 428 L560 428", None, 3))
    # a bunch of poppies tied with ribbon, laid across the bar
    for ex, ey in ((372, 260), (404, 300), (382, 340)):
        stem(a, f"M196 372 Q{(196+ex)/2:.0f} {(372+ey)/2+18:.0f} {ex} {ey}", 4)
    leaf(a, 270, 340, -30, 62, 12); leaf(a, 290, 356, 10, 58, 11); leaf(a, 250, 348, -60, 50, 10)
    poppy(a, 372, 258, 46, ACC, 12); poppy(a, 414, 306, 40, ACC, -20); poppy(a, 378, 352, 36, ACC, 30)
    a.add(P("M226 344 C232 352 234 370 228 380 L240 380 C246 368 244 350 238 342Z"))
    a.add(P("M232 378 C226 396 214 410 202 418", None, 4)); a.add(P("M236 378 C246 396 258 404 272 410", None, 4))
    a.add(T("REST BETWEEN SETS.", "cinzel", fit("REST BETWEEN SETS.", "cinzel", 460, 38, .1), 300, 506, track=.1))
    return a

def d06_hourglass():
    a = Art()
    for y in (78, 494):
        a.add(f'<rect x="150" y="{y}" width="300" height="28" rx="6" fill="{INK}"/>')
        a.cut(MP(f"M164 {y+14} L436 {y+14}", 2))
    for x in (172, 428):
        a.add(P(f"M{x} 106 L{x} 494", None, 9))
        for y in (150, 300, 450):
            a.add(f'<ellipse cx="{x}" cy="{y}" rx="10" ry="16" fill="{INK}"/>')
            a.cut(MP(f"M{x-6} {y} L{x+6} {y}", 1.6))
    glass = "M206 108 C206 214 290 262 294 300 C290 338 206 386 206 492 M394 108 C394 214 310 262 306 300 C310 338 394 386 394 492"
    a.add(P(glass, None, 5))
    a.add(P("M222 130 C224 190 260 228 276 252", None, 2.2))
    # cotton puffs: top (draining), stream, bottom (heap)
    puff = lambda x, y, r: cotton(a, x, y, r, bracts=False)
    for x, y, r in ((250, 216, 22), (300, 222, 26), (350, 216, 22), (276, 190, 20), (326, 188, 20)):
        puff(x, y, r)
    for y, r in ((278, 7), (300, 6), (322, 7), (346, 8)):
        puff(300, y, r)
    for x, y, r in ((300, 404, 22), (252, 452, 24), (300, 448, 28), (348, 452, 24), (226, 474, 16), (374, 474, 16), (276, 420, 18), (326, 420, 18)):
        puff(x, y, r)
    a.add(T("TIME, BUT SOFTER.", "cinzel", fit("TIME, BUT SOFTER.", "cinzel", 400, 36, .1), 300, 568, track=.1))
    return a

def d07_candle():
    a = Art()
    # glow rays
    for k in range(24):
        ang = -90 + (k - 11.5) * 9.5
        if abs(ang + 90) > 100: continue
        x1, y1 = pt(300, 170, 70, ang); x2, y2 = pt(300, 170, 70 + (36 if k % 2 else 22), ang)
        a.add(P(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}", None, 2.4))
    # flame
    fl = "M300 100 C320 136 330 160 324 182 C318 200 282 200 276 182 C270 160 282 136 300 100Z"
    a.add(P(fl, ACC)); a.cut(MP("M300 140 C310 158 312 170 308 182 C304 190 296 190 292 182 C288 170 292 158 300 140Z"))
    a.add(P("M300 196 L300 214", None, 3.4))
    # short candle body
    a.add(P("M238 214 C238 206 362 206 362 214 L362 382 L238 382Z"))
    a.cut(MP("M238 214 C250 224 350 224 362 214", 3))
    for d in ("M262 222 C262 240 266 252 264 268 C262 278 270 280 270 268 L270 226",
              "M330 222 C330 246 334 262 332 290 C330 302 340 304 340 290 L340 224",
              "M300 224 C300 236 302 242 300 250"):
        a.cut(MP(d, 3))
    for x in range(248, 286, 9):
        a.cut(MP(f"M{x} {300+(x-248)*.8:.0f} L{x} 372", 2))
    # dish
    a.add(P("M180 384 C200 410 400 410 420 384 L404 382 L196 382Z"))
    a.add(P("M170 380 L430 380", None, 6))
    a.cut(MP("M200 396 C240 404 360 404 400 396", 2))
    a.add(P("M420 384 C450 372 462 392 448 404 C440 410 428 404 432 396", None, 5))
    a.add(T("LOW FLAME.", "cinzel", 46, 300, 480, track=.12))
    a.add(T("STILL LIT.", "cinzel", 46, 300, 534, track=.12))
    return a

def corner(a, x, y, sx, sy):
    g = f'<g transform="translate({x} {y}) scale({sx} {sy})">'
    a.add(g + P("M0 34 C0 14 14 0 34 0", None, 3) + P("M10 46 C10 26 26 10 46 10", None, 1.6)
          + P("M34 0 C44 0 50 6 50 14 C50 20 44 22 40 18", None, 2.4)
          + P("M0 34 C0 44 6 50 14 50 C20 50 22 44 18 40", None, 2.4) + C(19, 19, 4) + "</g>")

def d08_card():
    a = Art()
    a.add(f'<rect x="96" y="40" width="408" height="520" rx="4" fill="none" stroke="{INK}" stroke-width="5"/>')
    a.add(f'<rect x="112" y="56" width="376" height="488" rx="2" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    for x, y, sx, sy in ((118, 62, 1, 1), (482, 62, -1, 1), (118, 538, 1, -1), (482, 538, -1, -1)):
        corner(a, x, y, sx, sy)
    poppy(a, 300, 152, 44, ACC, 10)
    stem(a, "M300 196 L300 214", 3)
    leaf(a, 300, 206, -150, 40, 9); leaf(a, 300, 206, -30, 40, 9)
    a.add(T("IN LOVING MEMORY OF", "cinzel", 21, 300, 268, track=.16))
    a.add(P("M200 286 L400 286", None, 1.4))
    a.add(T("the old me", "corm", 70, 300, 362))
    a.add(P("M200 394 L270 394 M330 394 L400 394", None, 1.4)); a.add(C(300, 394, 3.4))
    a.add(T("THANK YOU FOR", "cinzel", 22, 300, 438, track=.14))
    a.add(T("GETTING ME HERE.", "cinzel", 22, 300, 470, track=.14))
    return a

def forgetmenot(a, x, y, r, col=None):
    for k in range(5):
        px, py = pt(x, y, r * .55, k * 72 - 90); a.add(C(px, py, r * .5, col))
    for k in range(5):
        x2, y2 = pt(x, y, r * 1.1, k * 72 - 54); a.cut(MP(f"M{x:.1f} {y:.1f} L{x2:.1f} {y2:.1f}", r * .16))
    a.cut(MC(x, y, r * .3)); a.keep(MC(x, y, r * .14))

def d09_wreath():
    a = Art()
    random.seed(9)
    cx, cy, rr = 300, 270, 190
    a.add(CS(cx, cy, rr, 4, INK))
    for k in range(40):
        ang = k * 9 + random.uniform(-2, 2)
        if 75 < ang < 105: continue
        x, y = pt(cx, cy, rr, ang)
        side = 1 if k % 2 else -1
        leaf(a, x, y, ang + 90 + side * 40 + 180 * (k % 2), 34, 8)
    for k in range(18):
        ang = k * 20 + 10
        if 70 < ang < 110: continue
        x, y = pt(cx, cy, rr + random.uniform(-14, 14), ang)
        forgetmenot(a, x, y, 13 + random.uniform(-2, 3))
    # bow at the bottom
    bx, by = pt(cx, cy, rr, 90)
    a.add(P(f"M{bx} {by} C{bx-40} {by-30} {bx-60} {by+10} {bx-44} {by+22} C{bx-30} {by+30} {bx-12} {by+10} {bx} {by}Z"))
    a.add(P(f"M{bx} {by} C{bx+40} {by-30} {bx+60} {by+10} {bx+44} {by+22} C{bx+30} {by+30} {bx+12} {by+10} {bx} {by}Z"))
    a.add(P(f"M{bx-4} {by+4} C{bx-14} {by+40} {bx-26} {by+64} {bx-40} {by+80}", None, 6))
    a.add(P(f"M{bx+4} {by+4} C{bx+14} {by+40} {bx+26} {by+64} {bx+40} {by+80}", None, 6))
    a.cut(MP(f"M{bx-14} {by+2} C{bx-30} {by-6} {bx-42} {by+4} {bx-40} {by+14}", 2.4))
    a.cut(MP(f"M{bx+14} {by+2} C{bx+30} {by-6} {bx+42} {by+4} {bx+40} {by+14}", 2.4))
    a.add(C(bx, by + 2, 9))
    a.add(T("STILL", "cinzel", 64, cx, cy - 6, track=.12))
    a.add(T("HERE.", "cinzel", 64, cx, cy + 66, track=.12))
    return a

def d10_pattern_tile():
    """one 300x300 repeat tile (block-print repeat)"""
    a = Art()
    moth(a, 80, 70, .32); poppy(a, 225, 80, 34, INK, 20)
    cotton(a, 70, 225, 30); poppy(a, 160, 160, 20, INK, -10)
    moth(a, 235, 230, .26)
    for x, y in ((150, 30), (20, 150), (285, 150), (140, 280), (200, 300 - 140)):
        a.add(C(x, y, 3))
    return a

def d10_pattern():
    a = Art()
    for i in range(2):
        for j in range(2):
            t = d10_pattern_tile()
            a.ink.append(f'<g transform="translate({i*300} {j*300})">' + "".join(t.ink) + "</g>")
            a.mask.append(f'<g transform="translate({i*300} {j*300})">' + "".join(t.mask) + "</g>")
    return a

# ---- 11: cross-stitch sampler (cotton embroidery thread on cotton)
def stitched(a, cells, x0, y0, c, col=None):
    col = col or INK
    out = []
    for (i, j) in cells:
        x, y = x0 + i * c, y0 + j * c
        out.append(f"M{x+1:.1f} {y+1:.1f} L{x+c-1:.1f} {y+c-1:.1f} M{x+c-1:.1f} {y+1:.1f} L{x+1:.1f} {y+c-1:.1f}")
    a.add(P(" ".join(out), col, c * .34))

GLYPH = {"H": "10001 10001 10001 11111 10001 10001 10001", "E": "11111 10000 10000 11110 10000 10000 11111",
         "R": "11110 10001 10001 11110 10100 10010 10001", "S": "01111 10000 10000 01110 00001 00001 11110",
         "T": "11111 00100 00100 00100 00100 00100 00100", "A": "01110 10001 10001 11111 10001 10001 10001",
         "O": "01110 10001 10001 10001 10001 10001 01110", "F": "11111 10000 10000 11110 10000 10000 10000",
         ".": "0 0 0 0 0 0 1", " ": "000 000 000 000 000 000 000"}
def text_cells(text, px=None):
    """5x7 stitch alphabet (what real samplers use); returns cells, width, height"""
    cells, x = [], 0
    for ch in text.upper():
        rows = GLYPH[ch].split()
        for j, r in enumerate(rows):
            for i, v in enumerate(r):
                if v == "1": cells.append((x + i, j))
        x += len(rows[0]) + 1
    return cells, x - 1, 7

def d11_sampler():
    a = Art()
    c = 7.0
    W, H = 72, 64
    cells = []
    for i in range(W): cells += [(i, 0), (i, H - 1)]
    for j in range(H): cells += [(0, j), (W - 1, j)]
    for i in range(2, W - 2):
        k = (i % 6); jj = 2 + (k if k <= 3 else 6 - k)
        cells += [(i, jj), (i, H - 1 - jj)]
    x0, y0 = 300 - W * c / 2, 300 - H * c / 2
    stitched(a, cells, x0, y0, c, INK)
    y = 12
    for ln in ("Here rests", "a soft", "heart."):
        cs, w, h = text_cells(ln)
        ox = (W - w) // 2
        stitched(a, [(i + ox, j + y) for i, j in cs], x0, y0, c, ACC); y += h + 4
    heart = [(1,0),(2,0),(4,0),(5,0),(0,1),(1,1),(2,1),(3,1),(4,1),(5,1),(6,1),(0,2),(1,2),(2,2),(3,2),(4,2),(5,2),(6,2),
             (1,3),(2,3),(3,3),(4,3),(5,3),(2,4),(3,4),(4,4),(3,5)]
    y += 3
    stitched(a, [(i + W // 2 - 3, j + y) for i, j in heart], x0, y0, c, ACC)
    vine = [(i, 3) for i in range(11)] + [(1, 2), (3, 4), (5, 2), (7, 4), (9, 2), (2, 1), (6, 1), (4, 5), (8, 5)]
    stitched(a, [(i + W // 2 - 17, j + y) for i, j in vine], x0, y0, c, INK)
    stitched(a, [(i + W // 2 + 6, j + y) for i, j in vine], x0, y0, c, INK)
    return a

def d12_type():
    a = Art()
    a.add(T("bury me", "corm", 60, 300, 210))
    s = fit("SOFTLY", "cinzelb", 520, 170, .06)
    a.add(T("SOFTLY", "cinzelb", s, 300, 340, track=.06))
    # carved inline through the big letters
    a.cut(MP("M30 296 L570 296", 3))
    cotton(a, 300, 420, 34)
    a.add(P("M150 420 L240 420 M360 420 L450 420", None, 1.6))
    return a

def mark_cotton():
    a = Art(); cotton(a, 300, 300, 200); return a
def mark_moth():
    a = Art(); moth(a, 300, 290, 1.3); return a
def mark_poppy():
    a = Art(); poppy(a, 300, 300, 220, ACC); return a
def mark_text(t, font="cinzel"):
    a = Art(); a.add(T(t, font, fit(t, font, 540, 120, .14), 300, 330, track=.14)); return a

# ---------------------------------------------------------------- set data
# fabric, ink, accent; placements: (side, slot, art_fn)
BLACK, OAT, PLUM, INDIGO, OLIVE, ROSE, CHAR, SAND = "#151515", "#e4d9c2", "#3c2742", "#1e2a46", "#4a4a2a", "#cfa39b", "#2d2d2d", "#cdbf9e"
BONE, DARK, OX, MADDER = "#ece4d0", "#1c1714", "#8f2a25", "#c0563a"
SET = [
    dict(n=1, slug="grief-grows-slow", fn=d01_willow, fab=INDIGO, ink=BONE, acc=BONE, fabn="Indigo",
         place=[("back", "big", d01_willow), ("front", "chest", lambda: mark_text("SLOW"))],
         subject="Weeping willow over a low grave, three small flowers.",
         meaning="Willow = mourning in 1800s grave art (some guides also read it as rebirth, because a cut willow sprouts again).",
         line="Sincere. Grief as something that grows, not something you finish."),
    dict(n=2, slug="rest-is-not-giving-up", fn=d02_poppies, fab=OAT, ink=DARK, acc=OX, fabn="Undyed oatmeal",
         place=[("front", "center", d02_poppies)],
         subject="Two open poppies, a drooping bud and a seed pod.",
         meaning="Poppy = sleep, so death, on old headstones. Here it is used for rest.",
         line="Sincere, for lifters and anyone burnt out. 2 inks: oxblood (madder + iron) and dark."),
    dict(n=3, slug="drawn-to-the-soft-light", fn=d03_moth, fab=PLUM, ink=BONE, acc=BONE, fabn="Plum",
         place=[("back", "big", d03_moth), ("front", "chest", mark_moth)],
         subject="Night moth with eyespots, wings spread.",
         meaning="Moth = night and the pull toward light; no skull markings (death's-head moth avoided on purpose).",
         line="Poetic. Soft light = the brand name, and the good things that pull you through."),
    dict(n=4, slug="keep-warm", fn=d04_urn, fab=BLACK, ink=BONE, acc=BONE, fabn="Black",
         place=[("front", "center", d04_urn)],
         subject="Classical urn with ivy, steaming like a coffee mug.",
         meaning="Urn = the body's remains in 1800s grave art; ivy = memory, faithfulness.",
         line="The one dry joke: an urn told to 'keep warm', on the warm garment."),
    dict(n=5, slug="rest-between-sets", fn=d05_lilies, fab=CHAR, ink=BONE, acc=BONE, fabn="Charcoal",
         place=[("back", "big", d05_lilies), ("front", "chest", lambda: mark_text("REST"))],
         subject="A bunch of poppies tied with ribbon, laid across a loaded barbell on the floor.",
         meaning="Poppy = sleep/death on old headstones. 'Rest' read both ways: rest in peace and rest between sets.",
         line="Gentle double meaning for the gym side. No hanging shapes: everything lies flat."),
    dict(n=6, slug="time-but-softer", fn=d06_hourglass, fab=SAND, ink=DARK, acc=DARK, fabn="Sand (undyed hemp)",
         place=[("back", "big", d06_hourglass), ("front", "chest", mark_cotton)],
         subject="Hourglass with cotton bolls draining through instead of sand.",
         meaning="Hourglass = time running out (common grave symbol). Cotton = the fiber the hoodie is made of.",
         line="Poetic. Ties mortality to the product itself."),
    dict(n=7, slug="low-flame-still-lit", fn=d07_candle, fab=BLACK, ink=BONE, acc=MADDER, fabn="Black",
         place=[("front", "center", d07_candle)],
         subject="Burnt-down candle in a dish, flame still going.",
         meaning="Candle = a life; burnt low but lit = still here on a bad stretch.",
         line="Sincere survival line. 2 inks: bone + madder orange flame."),
    dict(n=8, slug="in-loving-memory-old-me", fn=d08_card, fab=OAT, ink=DARK, acc=OX, fabn="Undyed oatmeal",
         place=[("back", "big", d08_card), ("front", "chest", mark_poppy)],
         subject="Funeral memorial card with corner flourishes and a poppy.",
         meaning="Memorial (prayer) cards are handed out at funerals; this one mourns who you used to be.",
         line="Sincere growth line: 'In loving memory of the old me. Thank you for getting me here.'"),
    dict(n=9, slug="still-here", fn=d09_wreath, fab=OLIVE, ink=BONE, acc=BONE, fabn="Olive",
         place=[("front", "center", d09_wreath)],
         subject="Funeral wreath of leaves and forget-me-nots with a ribbon bow.",
         meaning="A wreath is for the dead; the words inside say the wearer is not.",
         line="Survival. 'Still here' is a common phrase, so the wreath carries the originality."),
    dict(n=10, slug="soft-repeat", fn=d10_pattern, fab=ROSE, ink=DARK, acc=DARK, fabn="Dusty rose (light madder)",
         place=[("both", "allover", d10_pattern_tile)],
         subject="All-over repeat: moths, poppies and cotton bolls.",
         meaning="Same symbols as the set, as a small hand-block repeat.",
         line="No words. Block printing by hand suits repeats (one carved block, stamped in a grid)."),
    dict(n=11, slug="here-rests-a-soft-heart", fn=d11_sampler, fab=OAT, ink=DARK, acc=OX, fabn="Undyed oatmeal",
         place=[("front", "center", d11_sampler)],
         subject="Cross-stitch sampler: zigzag border, words, a heart and vines.",
         meaning="1800s 'mourning samplers' were embroidered by hand to remember the dead.",
         line="Poetic. Made to be done as cotton cross-stitch embroidery, not ink."),
    dict(n=12, slug="bury-me-softly-wordmark", fn=d12_type, fab=BLACK, ink="#d9a9a0", acc="#d9a9a0", fabn="Black",
         place=[("back", "shoulders", d12_type), ("front", "chest", mark_cotton)],
         subject="Brand wordmark: small 'bury me', huge carved SOFTLY, cotton boll.",
         meaning="Type-led. Uses the rose ink from your own designs.",
         line="Brand piece. Low ad risk: no skull, no bones."),
]

SLOTS = {"big": (178, 178, 244, 244), "center": (208, 214, 184, 184), "chest": (336, 210, 62, 62),
         "shoulders": (190, 150, 220, 220)}

FILTER = '''<filter id="lino" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="11" result="w"/>
<feDisplacementMap in="SourceGraphic" in2="w" scale="3.2" xChannelSelector="R" yChannelSelector="G" result="d"/>
<feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="2" seed="5" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.3 1.95" result="m"/>
<feComposite in="d" in2="m" operator="in"/></filter>'''

UID = [0]
def place_art(art, x, y, s, clip=None):
    UID[0] += 1; u = UID[0]
    mask = (f'<mask id="m{u}" maskUnits="userSpaceOnUse" x="-100" y="-100" width="800" height="800">'
            f'<rect x="-100" y="-100" width="800" height="800" fill="#fff"/>{"".join(art.mask)}</mask>')
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})"><defs>{mask}</defs>'
            f'<g filter="url(#lino)"><g mask="url(#m{u})">{"".join(art.ink)}</g></g></g>')

def pattern_on_body(tile, side):
    UID[0] += 1; u = UID[0]
    t = tile(); s = .3
    mask = (f'<mask id="m{u}" maskUnits="userSpaceOnUse" x="-10" y="-10" width="320" height="320">'
            f'<rect x="-10" y="-10" width="320" height="320" fill="#fff"/>{"".join(t.mask)}</mask>')
    pat = (f'<pattern id="p{u}" patternUnits="userSpaceOnUse" width="{300*s}" height="{300*s}">'
           f'<g transform="scale({s})"><defs>{mask}</defs><g mask="url(#m{u})">{"".join(t.ink)}</g></g></pattern>')
    return (f'<defs>{pat}<clipPath id="b{u}"><path d="{sd.BODY}"/></clipPath></defs>'
            f'<g clip-path="url(#b{u})"><rect x="30" y="40" width="540" height="560" fill="url(#p{u})" filter="url(#lino)"/></g>')

def mockup(d, side):
    sd.FAB = d["fab"]
    g = sd.hoodie(side)
    for sside, slot, fn in d["place"]:
        if slot == "allover":
            g = sd.hoodie(side).split("<rect x=\"38\"")[0]
            g = sd.hoodie(side)
            g += pattern_on_body(fn, side)
            continue
        if sside != side: continue
        x, y, w, h = SLOTS[slot]
        g += place_art(fn(), x, y, w / 600)
    return g

def wrap(t, n):
    out, cur = [], ""
    for w in t.split():
        if len(cur) + len(w) + 1 > n: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return out + [cur]

def card(d):
    global INK, ACC
    INK, ACC = d["ink"], d["acc"]
    art = d["fn"]()
    if d["n"] == 10:
        art_svg = (f'<rect x="0" y="0" width="680" height="760" fill="{d["fab"]}"/>'
                   + place_art(art, 40, 60, 1.0))
    else:
        art_svg = f'<rect x="0" y="0" width="680" height="760" fill="{d["fab"]}"/>' + place_art(art, 40, 60, 1.0)
    front = f'<g transform="translate(690 14) scale(.385)">{mockup(d, "front")}</g>'
    back = f'<g transform="translate(922 14) scale(.385)">{mockup(d, "back")}</g>'
    cap = {1: "Grief grows slow.", 2: "Rest is not giving up.", 3: "drawn to the soft light", 4: "Keep warm.",
           5: "Rest between sets.", 6: "Time, but softer.", 7: "Low flame. Still lit.", 8: "In loving memory of the old me.",
           9: "Still here.", 10: "(no words: all-over repeat)", 11: "Here rests a soft heart.", 12: "bury me SOFTLY"}[d["n"]]
    lines = [("b", f'{d["n"]:02d} · {cap}')]
    for lab, key, n in (("Art", "subject", 52), ("Why", "meaning", 52), ("Tone", "line", 52)):
        ws = wrap(d[key], n)
        lines.append(("l", lab)); lines += [("t", w) for w in ws]
    places = ", ".join(f'{s} {sl}' for s, sl, _ in d["place"]).replace("both allover", "all over")
    lines += [("l", "Print"), ("t", f'{d["fabn"]} hoodie · {places}')]
    txt, y = "", 270
    for k, v in lines:
        if k == "b": txt += f'<text x="702" y="{y}" font-size="21" font-weight="700" fill="#1a1714">{E(v)}</text>'; y += 30
        elif k == "l": txt += f'<text x="702" y="{y+6}" font-size="12" font-weight="700" letter-spacing="1.5" fill="#8f2a25">{E(v.upper())}</text>'; y += 22
        else: txt += f'<text x="702" y="{y}" font-size="15" fill="#3a332b">{E(v)}</text>'; y += 20
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="760" viewBox="0 0 1160 760" '
            f'font-family="system-ui,-apple-system,Segoe UI,Arial,sans-serif"><defs>{FILTER}</defs>'
            f'<rect width="1160" height="760" fill="#f3f1ec"/>{art_svg}{front}{back}'
            f'<text x="805" y="250" font-size="12" fill="#6b6357" text-anchor="middle">FRONT</text>'
            f'<text x="1037" y="250" font-size="12" fill="#6b6357" text-anchor="middle">BACK</text>{txt}</svg>')

def art_only(d):
    """print-ready-ish art file (vector, outlined type) on transparent background"""
    global INK, ACC
    INK, ACC = d["ink"], d["acc"]
    UID[0] = 0
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600"><defs>{FILTER}</defs>'
            + place_art(d["fn"](), 0, 0, 1) + "</svg>")

def main(only=None):
    os.makedirs(OUT, exist_ok=True); os.makedirs(os.path.join(OUT, "..", "art"), exist_ok=True)
    for d in SET:
        if only and d["n"] not in only: continue
        UID[0] = 0
        open(os.path.join(OUT, f'{d["n"]:02d}-{d["slug"]}.svg'), "w").write(card(d))
        open(os.path.join(OUT, "..", "art", f'{d["n"]:02d}-{d["slug"]}.svg'), "w").write(art_only(d))
    print("ok")

if __name__ == "__main__":
    main([int(x) for x in sys.argv[1:]] or None)
