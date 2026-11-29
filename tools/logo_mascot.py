"""Bury Me Softly mascot: a cute cartoon skeleton on / in cotton (100% cotton brand).
Output: designs/logos/mascot/  Run: python3 tools/logo_mascot.py
Each variant is drawn by a function f(c) where c = colors dict: ink, bone (skeleton fill), cot (cotton fill), husk (bract fill), ground.
Fills occlude lines behind them, so shapes are drawn back to front."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import logos as L

OUT = os.path.normpath(os.path.join(HERE, "..", "designs", "logos", "mascot"))
W = 9            # main line weight (200-unit box)
TWO = dict(ink="#1b1a18", bone="#f4efe4", cot="#efe6d2", husk="#1b1a18", ground="#f3efe6")
ONE = dict(ink="#1b1a18", bone="#f3efe6", cot="#f3efe6", husk="#1b1a18", ground="#f3efe6")
TAGC = dict(ink="#1b1a18", bone=L.LABEL, cot=L.LABEL, husk="#1b1a18", ground=L.LABEL)
REV = dict(ink="#ece4d0", bone="#141414", cot="#141414", husk="#ece4d0", ground="#141414")

def path(d, c, w=W, fill="none"):
    return f'<path d="{d}" fill="{fill}" stroke="{c["ink"]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def blob(circles, c, fill, w=W, creases=True):
    """Union of circles with one outline: stroked circles, then the same circles filled on top (hides inner lines)."""
    g = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c["ink"]}" stroke-width="{w}"/>' for x, y, r in circles)
    g += "".join(f'<circle cx="{x}" cy="{y}" r="{r - w/2 + 0.2}" fill="{fill}"/>' for x, y, r in circles)
    if creases:     # short dimple curves where neighbouring lobes meet (cotton puffs)
        for i in range(len(circles) - 1):
            (x1, y1, r1), (x2, y2, r2) = circles[i], circles[i + 1]
            d = math.hypot(x2 - x1, y2 - y1)
            if d < r1 + r2 - 4 and d > abs(r1 - r2):
                a = (r1 * r1 - r2 * r2 + d * d) / (2 * d); h = math.sqrt(max(0, r1 * r1 - a * a))
                mx, my = x1 + a * (x2 - x1) / d, y1 + a * (y2 - y1) / d
                ux, uy = -(y2 - y1) / d, (x2 - x1) / d
                top = (mx + ux * h, my + uy * h) if (my + uy * h) < (my - uy * h) else (mx - ux * h, my - uy * h)
                g += path(f"M{top[0]:.1f} {top[1]:.1f} Q{(top[0]+mx)/2 + 3:.1f} {(top[1]+my)/2:.1f} {mx:.1f} {my:.1f}", c, w * 0.6)
    return g
def husk(cx, cy, c, n=5, r=16, spread=150, start=None, w=W * 0.7):
    """Pointed star bracts (the dry boll husk) fanning out from (cx, cy)."""
    g = ""
    start = start if start is not None else 90 - spread / 2
    for i in range(n):
        a = math.radians(start + spread * i / max(1, n - 1))
        tip = (cx + r * math.cos(a), cy + r * math.sin(a))
        s1 = (cx + r * 0.42 * math.cos(a - 0.5), cy + r * 0.42 * math.sin(a - 0.5))
        s2 = (cx + r * 0.42 * math.cos(a + 0.5), cy + r * 0.42 * math.sin(a + 0.5))
        g += f'<path d="M{s1[0]:.1f} {s1[1]:.1f} L{tip[0]:.1f} {tip[1]:.1f} L{s2[0]:.1f} {s2[1]:.1f} Z" fill="{c["husk"]}" stroke="{c["ink"]}" stroke-width="{w}" stroke-linejoin="round"/>'
    return g
def boll(cx, cy, s, c, lobes=4):
    """One cotton boll: 3-5 round lobes on a husk of pointed bracts."""
    if lobes == 3: cs = [(cx - 14 * s, cy + 2 * s, 15 * s), (cx, cy - 8 * s, 16 * s), (cx + 14 * s, cy + 2 * s, 15 * s)]
    elif lobes == 5: cs = [(cx - 22 * s, cy + 4 * s, 13 * s), (cx - 11 * s, cy - 9 * s, 15 * s), (cx + 4 * s, cy - 12 * s, 15 * s), (cx + 18 * s, cy - 2 * s, 14 * s), (cx + 6 * s, cy + 8 * s, 13 * s)]
    else: cs = [(cx - 15 * s, cy, 15 * s), (cx - 4 * s, cy - 12 * s, 15 * s), (cx + 12 * s, cy - 6 * s, 15 * s), (cx + 6 * s, cy + 8 * s, 14 * s)]
    return husk(cx, cy + 14 * s, c, 5, 20 * s, 140) + blob(cs, c, c["cot"], W * min(1, s + 0.2))
def cloud(x0, x1, y, c, h=22, bolls=True):
    """A long bed of cotton: a row of overlapping puffs with husk points peeking out underneath."""
    n = max(3, int((x1 - x0) / 26)); cs = []
    for i in range(n):
        t = i / (n - 1); x = x0 + (x1 - x0) * t
        r = h * (0.85 + 0.25 * math.sin(i * 1.7 + 0.5))
        cs.append((round(x, 1), round(y - r * 0.35 + (3 if i % 2 else -3), 1), round(r, 1)))
    g = ""
    if bolls:
        for i in range(1, n - 1, 2): g += husk(cs[i][0], y + h * 0.55, c, 3, h * 0.75, 70, 55)
    return g + blob(cs, c, c["cot"])

# ---------- the skeleton (lying on its back, head to the left) ----------
def skull(cx, cy, r, c, eyes="sleep", tilt=0):
    """Big round cartoon skull: dome + short jaw, closed eyes, little nose, three teeth."""
    jaw_y = cy + r * 0.62
    d = (f"M{cx - r*0.98:.1f} {cy + r*0.15:.1f} A{r} {r} 0 1 1 {cx + r*0.98:.1f} {cy + r*0.15:.1f} "
         f"Q{cx + r*0.86:.1f} {cy + r*0.5:.1f} {cx + r*0.52:.1f} {cy + r*0.55:.1f} L{cx + r*0.5:.1f} {jaw_y + r*0.22:.1f} "
         f"Q{cx:.1f} {jaw_y + r*0.36:.1f} {cx - r*0.5:.1f} {jaw_y + r*0.22:.1f} L{cx - r*0.52:.1f} {cy + r*0.55:.1f} "
         f"Q{cx - r*0.86:.1f} {cy + r*0.5:.1f} {cx - r*0.98:.1f} {cy + r*0.15:.1f} Z")
    g = path(d, c, W, c["bone"])
    if eyes == "sleep":
        for s in (-1, 1):
            g += path(f"M{cx + s*r*0.62:.1f} {cy - r*0.02:.1f} Q{cx + s*r*0.38:.1f} {cy + r*0.24:.1f} {cx + s*r*0.14:.1f} {cy - r*0.02:.1f}", c, W * 0.8)
    else:
        for s in (-1, 1): g += f'<ellipse cx="{cx + s*r*0.36:.1f}" cy="{cy + r*0.04:.1f}" rx="{r*0.2:.1f}" ry="{r*0.23:.1f}" fill="{c["ink"]}"/>'
    g += f'<path d="M{cx - r*0.1:.1f} {cy + r*0.42:.1f} L{cx:.1f} {cy + r*0.28:.1f} L{cx + r*0.1:.1f} {cy + r*0.42:.1f} Z" fill="{c["ink"]}"/>'
    g += "".join(path(f"M{cx + u*r:.1f} {cy + r*0.66:.1f} L{cx + u*r:.1f} {jaw_y + r*0.22:.1f}", c, W * 0.55) for u in (-0.2, 0.2))
    return g
def lying(x, y, c, s=1.0, arms="folded", toes=True, legs=True):
    """Skeleton on its back: skull at (x, y-?) facing up, body to the right along y. Returns svg."""
    k = lambda v: v * s
    g = ""
    sx, sy = x + k(46), y                   # spine start (neck) .. end (pelvis)
    ex = x + k(118)
    g += path(f"M{sx:.1f} {sy:.1f} L{ex:.1f} {sy:.1f}", c, W)
    for i, u in enumerate((60, 76, 92)):    # ribs: rounded arches over the spine
        rx = x + k(u); rr = k(13 - i * 1.5)
        g += path(f"M{rx - k(6):.1f} {sy:.1f} Q{rx:.1f} {sy - rr*1.9:.1f} {rx + k(6):.1f} {sy:.1f}", c, W * 0.8, c["bone"])
    g += path(f"M{ex - k(6):.1f} {sy:.1f} Q{ex + k(4):.1f} {sy - k(14):.1f} {ex + k(14):.1f} {sy:.1f}", c, W * 0.8, c["bone"])   # pelvis
    if legs:
        fx = x + k(176)
        g += path(f"M{ex + k(12):.1f} {sy:.1f} L{fx:.1f} {sy:.1f}", c, W)
        g += path(f"M{ex + k(12):.1f} {sy - k(5):.1f} Q{x + k(150):.1f} {sy - k(18):.1f} {fx - k(2):.1f} {sy - k(6):.1f}", c, W * 0.9)
        if toes: g += feet(fx, sy, c, s)
    if arms == "folded":
        g += path(f"M{x + k(52):.1f} {sy:.1f} Q{x + k(66):.1f} {sy - k(30):.1f} {x + k(84):.1f} {sy - k(26):.1f}", c, W * 0.9)
        g += f'<circle cx="{x + k(86):.1f}" cy="{sy - k(26):.1f}" r="{k(5):.1f}" fill="{c["bone"]}" stroke="{c["ink"]}" stroke-width="{W*0.75}"/>'
    g += skull(x + k(22), y - k(8), k(24), c)
    return g
def feet(fx, fy, c, s=1.0):
    """Two bony feet pointing up, toes as little dots."""
    k = lambda v: v * s
    g = ""
    for dx in (0, k(10)):
        g += path(f"M{fx + dx:.1f} {fy:.1f} L{fx + dx + k(4):.1f} {fy - k(18):.1f}", c, W * 0.9)
        g += "".join(f'<circle cx="{fx + dx + k(4) + u:.1f}" cy="{fy - k(20) + abs(u)*0.3:.1f}" r="{k(2.6):.1f}" fill="{c["ink"]}"/>' for u in (k(-4), 0, k(4)))
    return g

# ---------- v2 parts ----------
def star(cx, cy, R, c, n=5, rot=-90, w=W * 0.7):
    """Dry cotton husk: a dark 5-point star drawn BEHIND the lobes so only the pointed tips peek out."""
    pts = []
    for i in range(2 * n):
        a = math.radians(rot + i * 180 / n); r = R if i % 2 == 0 else R * 0.45
        pts.append(f"{cx + r*math.cos(a):.1f} {cy + r*math.sin(a):.1f}")
    return f'<path d="M{" L".join(pts)} Z" fill="{c["husk"]}" stroke="{c["ink"]}" stroke-width="{w}" stroke-linejoin="round"/>'
def cboll(cx, cy, s, c, rot=-54):
    """A single open cotton boll seen from the side/top: 4 lobes over a star husk (tips show between lobes)."""
    cs = [(cx - 13 * s, cy + 3 * s, 13 * s), (cx - 4 * s, cy - 9 * s, 13 * s), (cx + 11 * s, cy - 5 * s, 13 * s), (cx + 7 * s, cy + 9 * s, 12 * s)]
    return star(cx, cy + 2 * s, 27 * s, c, 5, rot, W * 0.6) + blob(cs, c, c["cot"], W * min(1, 0.5 + 0.4 * s), creases=False) + \
        "".join(path(f"M{cx + dx*s:.1f} {cy + dy*s:.1f} q{3*s:.1f} {4*s:.1f} {8*s:.1f} {2*s:.1f}", c, W * 0.5 * min(1.3, s)) for dx, dy in ((-8, -4), (2, 2)))
def bed(x0, x1, top, c, h=22):
    """Cotton mattress: a row of fluffy puffs whose tops sit at `top`, with husk tips peeking out at both ends and between puffs."""
    n = max(3, round((x1 - x0) / 21)); cs = []
    for i in range(n):
        t = i / (n - 1); r = h * (0.92 + 0.12 * math.sin(i * 2.1))
        cs.append((round(x0 + (x1 - x0) * t, 1), round(top + r - (2 if i % 2 else -1), 1), round(r, 1)))
    g = tips(cs[0][0], cs[0][1] + 2, h * 1.7, (125, 165), c) + tips(cs[-1][0], cs[-1][1] + 2, h * 1.7, (15, 55), c)
    g += "".join(tips(x, y + r * 0.6, h * 1.25, (90,), c, 0.55, 14) for x, y, r in cs[2:-2:3])
    return g + blob(cs, c, c["cot"], creases=False)
def skull2(cx, cy, r, c):
    """Round cartoon skull, sleeping: small closed-eye arcs set high and apart, tiny nose, two teeth gaps."""
    jaw_y = cy + r * 0.62
    d = (f"M{cx - r*0.98:.1f} {cy + r*0.15:.1f} A{r} {r} 0 1 1 {cx + r*0.98:.1f} {cy + r*0.15:.1f} "
         f"Q{cx + r*0.86:.1f} {cy + r*0.5:.1f} {cx + r*0.52:.1f} {cy + r*0.55:.1f} L{cx + r*0.5:.1f} {jaw_y + r*0.22:.1f} "
         f"Q{cx:.1f} {jaw_y + r*0.36:.1f} {cx - r*0.5:.1f} {jaw_y + r*0.22:.1f} L{cx - r*0.52:.1f} {cy + r*0.55:.1f} "
         f"Q{cx - r*0.86:.1f} {cy + r*0.5:.1f} {cx - r*0.98:.1f} {cy + r*0.15:.1f} Z")
    g = path(d, c, W, c["bone"])
    for s_ in (-1, 1):
        g += path(f"M{cx + s_*r*0.58:.1f} {cy - r*0.12:.1f} Q{cx + s_*r*0.4:.1f} {cy + r*0.06:.1f} {cx + s_*r*0.2:.1f} {cy - r*0.12:.1f}", c, W * 0.75)
    g += f'<path d="M{cx - r*0.09:.1f} {cy + r*0.4:.1f} L{cx:.1f} {cy + r*0.27:.1f} L{cx + r*0.09:.1f} {cy + r*0.4:.1f} Z" fill="{c["ink"]}"/>'
    g += "".join(path(f"M{cx + u*r:.1f} {cy + r*0.68:.1f} L{cx + u*r:.1f} {jaw_y + r*0.2:.1f}", c, W * 0.55) for u in (-0.18, 0.18))
    return g
skull = skull2
def body(x, y, c, s=1.0, arms=True, legs=True, toes=True):
    """Lying skeleton (on its back), head at left. y = the line it rests on."""
    k = lambda v: v * s
    yb = y - k(8)                                   # spine height
    g = path(f"M{x + k(44):.1f} {yb:.1f} L{x + k(112):.1f} {yb:.1f}", c, W)
    for i, u in enumerate((54, 68, 82, 96)):           # ribs: curved bones springing up from the spine
        hh = k(26 - abs(i - 1.5) * 4)
        g += path(f"M{x + k(u):.1f} {yb:.1f} Q{x + k(u - 2):.1f} {yb - hh:.1f} {x + k(u + 9):.1f} {yb - hh*0.95:.1f}", c, W * 0.75)
    g += path(f"M{x + k(106):.1f} {yb:.1f} Q{x + k(114):.1f} {yb - k(14):.1f} {x + k(124):.1f} {yb:.1f}", c, W * 0.85, c["bone"])
    if legs:
        fx = x + k(176)
        g += path(f"M{x + k(122):.1f} {yb:.1f} L{fx:.1f} {yb:.1f}", c, W)
        if toes: g += feet2(fx, yb, c, s)
    if arms:
        g += path(f"M{x + k(46):.1f} {yb - k(4):.1f} L{x + k(62):.1f} {yb - k(34):.1f} L{x + k(90):.1f} {yb - k(30):.1f}", c, W * 0.85)
        g += f'<circle cx="{x + k(93):.1f}" cy="{yb - k(30):.1f}" r="{k(5.5):.1f}" fill="{c["bone"]}" stroke="{c["ink"]}" stroke-width="{W*0.75}"/>'
    return g + skull(x + k(22), yb - k(14), k(24), c)
def feet2(fx, fy, c, s=1.0):
    k = lambda v: v * s
    return path(f"M{fx:.1f} {fy:.1f} Q{fx + k(4):.1f} {fy - k(4):.1f} {fx + k(6):.1f} {fy - k(18):.1f}", c, W * 0.9) + \
        "".join(f'<circle cx="{fx + k(6) + u:.1f}" cy="{fy - k(21):.1f}" r="{k(3.2):.1f}" fill="{c["ink"]}"/>' for u in (k(-4.5), 0, k(4.5)))
lying = body; feet = feet2

# ---------- variants ----------
def tips(cx, cy, R, angles, c, base=0.55, half=13):
    """Small dark pointed husk bracts peeking out from behind cotton, only at the given angles (degrees, 90 = down)."""
    g = ""
    for ang in angles:
        a = math.radians(ang); h = math.radians(half)
        p1 = (cx + R * base * math.cos(a - h), cy + R * base * math.sin(a - h)); p2 = (cx + R * base * math.cos(a + h), cy + R * base * math.sin(a + h))
        t = (cx + R * math.cos(a), cy + R * math.sin(a))
        g += f'<path d="M{p1[0]:.1f} {p1[1]:.1f} L{t[0]:.1f} {t[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} Z" fill="{c["husk"]}" stroke="{c["ink"]}" stroke-width="{W*0.6}" stroke-linejoin="round"/>'
    return g
def pad_cotton(x0, x1, cy, c, h=34):
    """Top-down cotton pad the skeleton lies on: a lumpy oval of puffs, husk tips at the four corners."""
    cs = []; n = 6
    for i in range(n):
        t = i / (n - 1); x = x0 + (x1 - x0) * t
        for sy in (-1, 1):
            cs.append((round(x, 1), round(cy + sy * h * 0.5, 1), round(h * (0.62 + 0.08 * ((i + (sy > 0)) % 2)), 1)))
    cs.append(((x0 + x1) / 2, cy, h * 0.8))
    g = tips(x0 - 2, cy + h * 0.5, h * 1.25, (125, 160), c) + tips(x1 + 2, cy + h * 0.5, h * 1.25, (20, 55), c)
    g += tips(x0 - 2, cy - h * 0.5, h * 1.2, (200,), c) + tips(x1 + 2, cy - h * 0.5, h * 1.2, (340,), c)
    return g + blob(cs, c, c["cot"], creases=False)
def skel_top(x, y, c, s=1.0, legs=True):
    """Skeleton seen from above, lying on its back: frontal sleepy skull at left, spine with fishbone ribs, arms folded over the ribs, pelvis, legs, feet."""
    k = lambda v: v * s
    g = path(f"M{x + k(30):.1f} {y:.1f} L{x + k(118):.1f} {y:.1f}", c, W * 0.9)                    # spine
    g += f'<ellipse cx="{x + k(68):.1f}" cy="{y:.1f}" rx="{k(30):.1f}" ry="{k(22):.1f}" fill="{c["bone"]}" stroke="{c["ink"]}" stroke-width="{W*0.85}"/>'   # ribcage
    g += path(f"M{x + k(40):.1f} {y:.1f} L{x + k(96):.1f} {y:.1f}", c, W * 0.8)
    for u in (54, 70):
        for sy in (-1, 1):
            g += path(f"M{x + k(u):.1f} {y:.1f} Q{x + k(u + 6):.1f} {y + sy*k(15):.1f} {x + k(u + 14):.1f} {y + sy*k(16):.1f}", c, W * 0.6)
    g += path(f"M{x + k(36):.1f} {y - k(20):.1f} Q{x + k(52):.1f} {y - k(30):.1f} {x + k(66):.1f} {y - k(8):.1f} L{x + k(72):.1f} {y + k(2):.1f}", c, W * 0.85)   # arms folded
    g += path(f"M{x + k(36):.1f} {y + k(20):.1f} Q{x + k(52):.1f} {y + k(30):.1f} {x + k(68):.1f} {y + k(10):.1f} L{x + k(72):.1f} {y:.1f}", c, W * 0.85)
    g += f'<circle cx="{x + k(73):.1f}" cy="{y + k(1):.1f}" r="{k(6):.1f}" fill="{c["bone"]}" stroke="{c["ink"]}" stroke-width="{W*0.75}"/>'
    g += path(f"M{x + k(112):.1f} {y - k(14):.1f} Q{x + k(128):.1f} {y - k(16):.1f} {x + k(130):.1f} {y:.1f} Q{x + k(128):.1f} {y + k(16):.1f} {x + k(112):.1f} {y + k(14):.1f} Q{x + k(120):.1f} {y:.1f} {x + k(112):.1f} {y - k(14):.1f} Z", c, W * 0.75, c["bone"])  # pelvis
    if legs:
        for sy in (-1, 1):
            g += path(f"M{x + k(128):.1f} {y + sy*k(9):.1f} L{x + k(176):.1f} {y + sy*k(11):.1f}", c, W * 0.9)
            g += path(f"M{x + k(176):.1f} {y + sy*k(11):.1f} L{x + k(184):.1f} {y + sy*k(12):.1f}", c, W * 1.3)
            g += "".join(f'<circle cx="{x + k(189):.1f}" cy="{y + sy*k(12) + u:.1f}" r="{k(2.6):.1f}" fill="{c["ink"]}"/>' for u in (k(-4), 0, k(4)))
    return g + skull(x + k(8), y - k(4), k(25), c)
def tag(x, y, text, c, w=58, h=24):
    """Toe tag card with a hole; text in Cinzel, sized to fit."""
    d = f"M{x} {y} L{x + w - 9} {y} L{x + w} {y + h/2} L{x + w - 9} {y + h} L{x} {y + h} Z"
    g = path(d, c, W * 0.7, c["bone"]) + f'<circle cx="{x + w - 10}" cy="{y + h/2}" r="3.2" fill="{c["ink"]}"/>'
    lines = text.split("\n")
    fs = min((h - 6) / (len(lines) * 1.05), (w - 18) / max(L.width(l, "cinzelb", 1, 0.02) for l in lines))
    for i, l in enumerate(lines):
        ty = y + h / 2 + fs * 0.36 + (i - (len(lines) - 1) / 2) * fs * 1.08
        g += L.T(l, "cinzelb", fs, x + (w - 14) / 2 + 2, ty, 0.02, fill=c["ink"])
    return g
def open_boll(cx, cy, c, s=1.0, puffs=None, stem=True):
    """Open cotton boll (side view): solid dark husk with sharp points between 4 round puffs, short stem below.
    puffs: list of 4 (dx, dy, r) offsets; any entry may be replaced by a callable(cx, cy, r, c) drawing a special puff."""
    k = lambda v: v * s
    P4 = puffs or [(-30, 4, 26), (-11, -20, 27), (14, -20, 27), (32, 4, 26)]
    g = path(f"M{cx:.1f} {cy + k(40):.1f} Q{cx + k(3):.1f} {cy + k(56):.1f} {cx - k(4):.1f} {cy + k(66):.1f}", c, W * 1.1) if stem else ""
    # husk: solid ink cup with 5 sharp points (between and below puffs)
    pts = [(-48, -4), (-36, 18), (-24, 30), (0, 46), (24, 30), (36, 18), (48, -4), (30, 24), (0, 30), (-30, 24)]
    g += f'<path d="M{" L".join(f"{cx + k(x):.1f} {cy + k(y):.1f}" for x, y in [(-48,-4),(-30,26),(-12,20),(0,44),(12,20),(30,26),(48,-4),(22,10),(0,16),(-22,10)])} Z" fill="{c["husk"]}" stroke="{c["ink"]}" stroke-width="{W*0.6}" stroke-linejoin="round"/>'
    g += tips(cx, cy - k(2), k(58), (-90,), c, 0.55, 9)                     # one point up between the two top puffs
    plain = [(cx + k(dx), cy + k(dy), k(r)) for (dx, dy, r) in P4 if not callable(r)]
    g += blob(plain, c, c["cot"], creases=False)
    return g
def open_boll(cx, cy, c, s=1.0, skull_puff=False, stem=True):
    """Open cotton boll, side view (cy = top of the husk cup): 3 fluffy puffs on top, a solid dark husk cup in front
    with sharp sepals rising between the puffs, short straight stem."""
    k = lambda v: v * s
    puffs = [(cx - k(30), cy - k(16), k(25)), (cx, cy - k(36), k(27)), (cx + k(30), cy - k(16), k(25))]
    g = tips(cx, cy - k(8), k(58), (160, 20), c, 0.5, 10)           # sharp husk points poking out under the side puffs
    if skull_puff: puffs = puffs[:1] + puffs[2:]
    g += blob(puffs, c, c["cot"], creases=False)
    if skull_puff: g += skull(cx, cy - k(36), k(25), c)
    cup = [(-34, 2), (-20, 6), (-10, -4), (0, 4), (10, -4), (20, 6), (34, 2), (22, 15), (0, 19), (-22, 15)]
    g += f'<path d="M{" L".join(f"{cx + k(x):.1f} {cy + k(y):.1f}" for x, y in cup)} Z" fill="{c["husk"]}" stroke="{c["ink"]}" stroke-width="{W*0.6}" stroke-linejoin="round"/>'
    if stem: g += path(f"M{cx:.1f} {cy + k(19):.1f} L{cx:.1f} {cy + k(36):.1f}", c, W * 1.1)
    return g
def v7_whos_in_there(c, text="BMS", bold=1.0):
    """'Who's in there?': an open cotton boll with just a toe tag on a string poking out of the fluff."""
    g = open_boll(90, 120, c, 1.6)
    g = feet2(84, 74, c, 1.3)[:0] + g
    for fx in (80, 102):                                                              # two bony feet poking up out of the fluff, toes up
        g += path(f"M{fx} 46 L{fx + 2} 14", c, W * 1.1) + "".join(f'<circle cx="{fx + 2 + u}" cy="{9 - abs(u) * 0.2}" r="4.2" fill="{c["ink"]}"/>' for u in (-6, 0, 6))                                                    # bony feet sticking up out of the top of the fluff
    g += path("M106 16 Q134 12 140 46", c, W * 0.5 * bold)
    if text: return g + tag(122, 46, text, c, 64, 30)
    d = "M122 46 L177 46 L186 61 L177 76 L122 76 Z"          # blank tag for tiny sizes (letters would fill in)
    return g + path(d, c, W * 0.7 * bold, c["bone"]) + f'<circle cx="176" cy="61" r="4.5" fill="{c["ink"]}"/>'
def v8_peekaboo(c):
    """'Peekaboo': an open cotton boll where one of the puffs is a tiny sleeping skull."""
    return open_boll(100, 120, c, 1.7, skull_puff=True)
def v1_on_cloud(c):
    """Seen from above: lying on a cotton pad, hands folded, eyes closed."""
    return bed(22, 182, 110, c, 22) + body(4, 112, c)
def v2_buried(c):
    """Buried in cotton up to the chin: skull at one end, toes poking out the other end of a cotton mound."""
    g = skull(40, 84, 28, c) + feet2(170, 110, c, 1.2)
    mound = [(34, 126, 22), (62, 114, 26), (94, 108, 28), (126, 110, 27), (156, 118, 24), (184, 130, 18)]
    g += tips(40, 128, 42, (125, 155), c) + tips(178, 128, 38, (25, 55), c)
    return g + blob(mound, c, c["cot"], creases=False)
def v3_toe_tag(c, text="100%\nCOTTON"):
    """Seen from above on the cotton pad; a toe tag on a short string rests on the cotton beside the feet."""
    g = bed(20, 170, 110, c, 20) + body(0, 112, c, 0.92)
    tx, ty = 0 + 182 * 0.92, 112 - 8 * 0.92 - 21 * 0.92
    g += path(f"M{tx:.1f} {ty:.1f} Q{tx + 16:.1f} {ty - 8:.1f} {tx + 20:.1f} {ty + 18:.1f}", c, W * 0.45)
    return g + tag(tx + 4, ty + 18, text, c, 70, 34)
def v3b_toe_tag(c): return v3_toe_tag(c, "BMS")
def v4_tucked(c):
    """Tucked in: a cotton blanket pulled up to the chin, skull on a cotton-boll pillow, toes out at the end."""
    g = tips(36, 100, 44, (150, 185), c) + blob([(26, 100, 16), (42, 92, 18), (52, 104, 15)], c, c["cot"], creases=False)
    g += skull(56, 80, 25, c)
    blanket = [(86, 112, 20), (114, 106, 23), (142, 107, 23), (168, 114, 19)]
    g += feet2(178, 118, c, 0.95) + tips(168, 116, 36, (20, 50), c)
    g += blob(blanket, c, c["cot"], creases=False)
    return g + path("M14 128 L192 128", c, W)
def v5_headstone(c):
    """A cotton boll as the headstone; in front, a grave covered in cotton with the sleepy skull peeking out of it."""
    g = open_boll(52, 112, c, 1.25)
    g += skull(118, 118, 22, c)
    g += blob([(96, 150, 18), (122, 144, 20), (150, 146, 20), (176, 152, 16)], c, c["cot"], creases=False)
    return g + path("M4 166 L200 166", c, W) + T_z(160, 92, c)
def T_z(x, y, c):
    return L.T("z", "cinzelb", 26, x, y, fill=c["ink"]) + L.T("z", "cinzelb", 18, x + 16, y - 18, fill=c["ink"])
def v6_icon(c):
    """Icon: a sleepy skull peeking out of the middle of one big open cotton boll (husk tips only below and to the sides)."""
    g = tips(100, 130, 86, (55, 90, 125), c, 0.5, 12)
    g += blob([(46, 126, 30), (154, 126, 30), (100, 160, 32), (64, 152, 28), (136, 152, 28)], c, c["cot"], creases=False)
    g += skull(100, 98, 36, c)
    return g + blob([(62, 150, 26), (138, 150, 26), (100, 162, 28)], c, c["cot"], creases=False)

VARIANTS = {"M1": ("On a cotton cloud", v1_on_cloud), "M2": ("Buried in cotton", v2_buried), "M3": ("Toe tag: 100% cotton", v3_toe_tag),
            "M3b": ("Toe tag: BMS", v3b_toe_tag), "M4": ("Tucked in", v4_tucked), "M5": ("Cotton boll headstone", v5_headstone),
            "M6": ("Peeking out of a boll (icon)", v6_icon), "M7": ("Who's in there? (toe tag in a boll)", v7_whos_in_there),
            "M8": ("Peekaboo (one puff is a skull)", v8_peekaboo)}


# ---------- v3 lying poses (coordinator review): one soft mound, bigger cute skeleton, ~2:1 ----------
def mound(puffs, c):
    """One soft cotton mound: a few big round puffs of varied size, no spikes; two soft inner dimples."""
    return blob(puffs, c, c["cot"], creases=False)
def mini_boll(x, y, c, s=0.5):
    """Small separate cotton boll (puffs + solid husk points, no stem so it doesn't read as a mushroom) tucked at the mound's edge."""
    return open_boll(x, y, c, s, stem=False)
def cute_body(x, y, c, s=1.0, legs=True, arms=True, skull_on=True, ribs=True):
    """Big, simple lying skeleton (side view), head left. y = the surface it lies on."""
    k = lambda v: v * s
    yb = y - k(6)
    g = path(f"M{x + k(50):.1f} {yb:.1f} L{x + k(118):.1f} {yb:.1f}", c, W)                       # spine
    if ribs:                                                                                      # chest: two nested rib arches
        g += path(f"M{x + k(58):.1f} {yb:.1f} Q{x + k(58):.1f} {yb - k(30):.1f} {x + k(80):.1f} {yb - k(30):.1f} Q{x + k(104):.1f} {yb - k(30):.1f} {x + k(104):.1f} {yb:.1f}", c, W, c["bone"])   # ribcage outline
        for v, half in ((10, 20), (20, 14)):                                                      # rib bands: horizontal curves inside the cage
            g += path(f"M{x + k(81 - half):.1f} {yb - k(v) + k(3):.1f} Q{x + k(81):.1f} {yb - k(v) - k(3):.1f} {x + k(81 + half):.1f} {yb - k(v) + k(3):.1f}", c, W * 0.65)
    g += path(f"M{x + k(114):.1f} {yb:.1f} Q{x + k(120):.1f} {yb - k(14):.1f} {x + k(130):.1f} {yb:.1f}", c, W * 0.9, c["bone"])     # pelvis
    if legs:
        g += path(f"M{x + k(128):.1f} {yb:.1f} L{x + k(172):.1f} {yb:.1f}", c, W)
        g += big_feet(x + k(172), yb, c, s)
    if arms:                                                                                      # forearm folded across the chest
        g += path(f"M{x + k(52):.1f} {yb - k(2):.1f} L{x + k(70):.1f} {yb - k(20):.1f} L{x + k(96):.1f} {yb - k(26):.1f}", c, W * 0.85)        # forearm folded across the chest
        g += "".join(f'<circle cx="{x + k(99 + u):.1f}" cy="{yb - k(26) + abs(u)*0.2:.1f}" r="{k(2.8):.1f}" fill="{c["ink"]}"/>' for u in (0, 5))
    if skull_on: g += skull(x + k(28), yb - k(16), k(26), c)
    return g
def big_feet(fx, fy, c, s=1.0):
    """Two bony feet sticking straight up at the end of the legs, three toe knobs each."""
    k = lambda v: v * s
    g = ""
    for dx in (0, k(12)):
        g += path(f"M{fx + dx:.1f} {fy:.1f} L{fx + dx + k(3):.1f} {fy - k(22):.1f}", c, W)
        g += "".join(f'<circle cx="{fx + dx + k(3) + u:.1f}" cy="{fy - k(26):.1f}" r="{k(3.4):.1f}" fill="{c["ink"]}"/>' for u in (k(-4.5), 0, k(4.5)))
    return g
BED = [(30, 90 + 20, 20), (52, 85 + 24, 24), (80, 82 + 27, 27), (110, 82 + 27, 27), (138, 84 + 25, 25), (162, 87 + 22, 22), (182, 92 + 17, 17)]
def v1_on_cloud(c):
    """Big cute skeleton asleep on a soft cotton mound, little cotton bolls tucked at both ends."""
    return mound(BED, c) + mini_boll(16, 120, c) + mini_boll(194, 122, c) + cute_body(0, 86, c)
def v2_buried(c):
    """Buried under a drift of cotton: only the skull at one end and two bony feet at the other."""
    g = skull(34, 64, 28, c) + big_feet(166, 84, c, 1.1)
    drift = [(30, 104, 22), (54, 94, 26), (82, 86, 29), (112, 86, 29), (140, 92, 26), (164, 100, 22), (184, 108, 16)]
    return g + mound(drift, c) + mini_boll(14, 118, c) + mini_boll(196, 120, c)
def v3_toe_tag(c, text="100%\nCOTTON"):
    """v1 plus a big toe tag on a string from the big toe, resting on the cotton beside the feet."""
    g = v1_on_cloud(c)
    toe = (175 + 4.5, 80 - 26)
    g += path(f"M{toe[0]:.1f} {toe[1]:.1f} Q{toe[0] + 18:.1f} {toe[1] - 8:.1f} {toe[0] + 24:.1f} {toe[1] + 20:.1f}", c, W * 0.55)
    return g + tag(toe[0] + 8, toe[1] + 20, text, c, 84, 40)
def v3b_toe_tag(c): return v3_toe_tag(c, "BMS")
def v4_tucked(c):
    """Tucked in: cotton blanket pulled up over the chest (fold line), skull on a little cotton-boll pillow, toes poking out."""
    g = open_boll(32, 92, c, 0.62, stem=False) + skull(42, 52, 26, c)
    g += big_feet(170, 82, c, 1.0)
    blanket = [(74, 98, 21), (96, 92, 25), (122, 90, 26), (146, 94, 24), (168, 100, 20), (184, 106, 14)]
    g += mound(blanket, c)
    g += path("M64 84 Q100 74 136 76 Q160 78 172 86", c, W * 0.7)                       # turned-down fold across the chest
    return g + mini_boll(194, 116, c)
VARIANTS.update({"M1": ("On a cotton cloud", v1_on_cloud), "M2": ("Buried in cotton", v2_buried), "M3": ("Toe tag: 100% cotton", v3_toe_tag),
                 "M3b": ("Toe tag: BMS", v3b_toe_tag), "M4": ("Tucked in", v4_tucked)})

def doc(inner, box, w_px=900, bg=None):
    x, y, w, h = box
    back = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w_px}" height="{w_px*h/w:.0f}">{back}{inner}</svg>'
def box_of(fn):
    return L.pad(L.bbox(fn(ONE)), 12)

def animated():
    """M1, animated: chest rises, cotton drifts, z's float up and fade. SMIL, loops forever."""
    c = TWO
    bx = box_of(v1_on_cloud); bx = (bx[0], bx[1] - 40, bx[2], bx[3] + 40)
    cot = mound(BED, c) + mini_boll(16, 120, c) + mini_boll(194, 122, c); body_ = cute_body(0, 86, c)
    z = lambda dx, sz, beg: (f'<g opacity="0">{L.T("z", "cinzelb", sz, 40 + dx, 60, fill=c["ink"])}'
                             f'<animateTransform attributeName="transform" type="translate" values="0 0; 10 -34" dur="3s" begin="{beg}s" repeatCount="indefinite"/>'
                             f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.2;0.7;1" dur="3s" begin="{beg}s" repeatCount="indefinite"/></g>')
    inner = (f'<g>{cot}<animateTransform attributeName="transform" type="translate" values="0 0; 2 -1; 0 0; -2 1; 0 0" dur="8s" repeatCount="indefinite"/></g>'
             f'<g transform-origin="80 80">{body_}<animateTransform attributeName="transform" type="scale" additive="sum" values="1 1; 1 1.025; 1 1" dur="3.2s" repeatCount="indefinite"/></g>'
             + z(0, 22, 0) + z(10, 16, 1.5))
    return doc(inner, bx, 900, TWO["ground"])

def tags(names):
    L.TAGS.setdefault("square-20x20", (20, 20, 2.5))
    out = []
    for k in names:
        fn = VARIANTS[k][1]; g = v7_whos_in_there(TAGC, "", 1.8) if k == "M7" else fn(TAGC); b = L.bbox(g)
        land, lbox = L.lock_land(lambda g=g, b=b: (g, b))
        s, _ = L.tag_svg("neck-50x20", land, lbox); open(os.path.join(OUT, f"{k}-tag-neck-50x20.svg"), "w").write(s); out.append(f"{k}-tag-neck-50x20.svg")
        s, _ = L.tag_svg("square-20x20", g, b); open(os.path.join(OUT, f"{k}-tag-square-20x20.svg"), "w").write(s); out.append(f"{k}-tag-square-20x20.svg")
    return out

def main():
    os.makedirs(OUT, exist_ok=True)
    for k, (name, fn) in VARIANTS.items():
        bx = box_of(fn)
        open(os.path.join(OUT, f"{k}.svg"), "w").write(doc(fn(ONE), bx))
        open(os.path.join(OUT, f"{k}-two-tone.svg"), "w").write(doc(fn(TWO), bx, bg=None))
        open(os.path.join(OUT, f"{k}-reversed.svg"), "w").write(doc(fn(REV), bx, bg=REV["ground"]))
        # lockup: mascot above the name
        for col, suf, bg in ((TWO, "", None), (REV, "-reversed", REV["ground"])):
            g = fn(col); x, y, w, h = L.bbox(g); s = 220 / max(w, h * 1.4)
            nb, nw = L.name_block(110, h * s + 24, 70, anchor="middle", font="cinzelb")
            lock = f'<g transform="translate({110 - (x + w / 2) * s:.2f} {-y * s:.2f}) scale({s:.4f})">{g}</g>' + nb.replace(L.INK, col["ink"])
            lb = (min(0, 110 - nw / 2) - 18, -18, max(220, nw) + 36, h * s + 24 + 70 + 36)
            open(os.path.join(OUT, f"{k}-lockup{suf}.svg"), "w").write(doc(lock, lb, bg=bg))
    open(os.path.join(OUT, "M1-animated.svg"), "w").write(animated())
    return tags(["M7", "M8", "M6"])

if __name__ == "__main__":
    print(main())
