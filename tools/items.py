"""Mockups for the non-hoodie items: tee, boxers, socks, beanie, dad cap, sweatpants, quarter-height ankle socks.
Same look as the hoodie mockups in svgs_dark.py (flat fabric + soft gradient shading, no filters on the garment),
and the same art: tees use the full hoodie layout, small items use the design's icon plus at most one short word.
Used by tools/build_site.py. Each item gets 4 pictures: main, other side, close-up, fabric color."""
import os
import svgs_dark as S

VB = "20 36 560 570"          # same frame as the hoodie pictures, so cards and spin behave the same
E = S.E

# The starter set (same 12 designs on every new item) and the one short word used on small items.
STARTER = [10, 11, 14, 25, 44, 48, 60, 66, 72, 83, 90, 105]
WORD = {10: "TAGGED", 11: "MEAT", 14: "225", 25: "HEAVY", 44: "PATIENT", 48: "DIRT", 60: "GRIEF",
        66: "JUST MEAT", 72: "SHORT TIME", 83: "GYM LOUD", 90: "DEATH", 105: "FLIES"}

def _shade_layers(k, body):
    """Clip + soft side/top shading for any garment outline (same recipe as hoodie())."""
    defs = (f'<defs><clipPath id="{k}c"><path d="{body}"/></clipPath>'
            f'<linearGradient id="{k}x" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".24"/>'
            '<stop offset=".22" stop-color="#000" stop-opacity=".08"/><stop offset=".38" stop-color="#000" stop-opacity="0"/>'
            '<stop offset=".62" stop-color="#000" stop-opacity="0"/><stop offset=".78" stop-color="#000" stop-opacity=".08"/>'
            '<stop offset="1" stop-color="#000" stop-opacity=".24"/></linearGradient>'
            f'<linearGradient id="{k}y" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".12"/>'
            '<stop offset=".4" stop-color="#fff" stop-opacity="0"/><stop offset=".82" stop-color="#000" stop-opacity="0"/>'
            '<stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient></defs>')
    over = (f'<g clip-path="url(#{k}c)"><rect x="20" y="36" width="560" height="570" fill="url(#{k}x)"/>'
            f'<rect x="20" y="36" width="560" height="570" fill="url(#{k}y)"/>')
    return defs, over

def _fold(d, o=.12, w=4): return f'<path d="{d}" stroke="#000" stroke-opacity="{o}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
def _stitch(d, c, w=1.2): return f'<path d="{d}" stroke="{c}" stroke-width="{w}" stroke-dasharray="3 3" fill="none"/>'
def _lum(h): return sum(int(h[i:i + 2], 16) for i in (1, 3, 5))

# ---------------- tee ----------------
TEE = ("M235 112 Q300 128 365 112 L452 136 L548 228 L503 284 L458 244 L462 590 L138 590 "
       "L142 244 L97 284 L52 228 L148 136 Z")
def tee(view):
    FAB = S.FAB; line, seam = S.shade(FAB, .62), S.shade(FAB, .8)
    k = "tf" if view == "front" else "tb"
    defs, over = _shade_layers(k, TEE)
    g = defs + f'<path d="{TEE}" fill="{FAB}"/>' + over
    g += _fold("M148 140 L142 244", .16, 6) + _fold("M452 140 L458 244", .16, 6)
    g += _fold("M110 196 Q96 214 92 238") + _fold("M490 196 Q504 214 508 238")
    g += _fold("M180 330 Q190 430 176 540", .06, 6) + _fold("M420 330 Q410 430 424 540", .06, 6) + '</g>'
    g += f'<path d="{TEE}" fill="none" stroke="{line}" stroke-width="2" stroke-linejoin="round"/>'
    g += _stitch("M144 574 L456 574", seam) + _stitch("M64 222 L108 276", seam) + _stitch("M536 222 L492 276", seam)
    if view == "front":
        g += f'<path d="M235 112 Q300 172 365 112 Q300 128 235 112 Z" fill="{S.shade(FAB, .5)}"/>'
        g += f'<path d="M235 112 Q300 172 365 112" fill="none" stroke="{S.shade(FAB, .82)}" stroke-width="10" stroke-linecap="round"/>'
        g += f'<path d="M235 112 Q300 172 365 112" fill="none" stroke="{line}" stroke-width="1.5"/>'
    else:
        g += f'<path d="M235 112 Q300 128 365 112" fill="none" stroke="{S.shade(FAB, .82)}" stroke-width="9" stroke-linecap="round"/>'
        g += f'<path d="M235 112 Q300 128 365 112" fill="none" stroke="{line}" stroke-width="1.5"/>'
    return g

# ---------------- boxers (woven cotton, natural-rubber waist in a printed cotton casing) ----------------
BOX = "M148 198 L452 198 L488 470 Q402 484 318 470 L300 352 L282 470 Q198 484 112 470 Z"
def boxers(view, word=""):
    FAB, INK = S.FAB, S.INK; line, seam = S.shade(FAB, .62), S.shade(FAB, .8)
    k = "bf" if view == "front" else "bb"
    defs, over = _shade_layers(k, BOX)
    g = defs + f'<path d="{BOX}" fill="{FAB}"/>' + over
    g += _fold("M200 230 Q214 320 196 440", .07, 6) + _fold("M400 230 Q386 320 404 440", .07, 6)
    g += _fold("M286 400 Q296 430 292 466", .1, 3) + _fold("M314 400 Q304 430 308 466", .1, 3) + '</g>'
    g += f'<path d="{BOX}" fill="none" stroke="{line}" stroke-width="2" stroke-linejoin="round"/>'
    g += _stitch("M118 456 Q198 468 278 456", seam) + _stitch("M322 456 Q402 468 482 456", seam)
    if view == "front":
        g += _stitch("M300 202 L300 300", seam) + f'<path d="M302 204 Q336 250 316 312" fill="none" stroke="{seam}" stroke-width="1.5"/>'
    else:
        g += f'<path d="M300 202 Q306 290 300 352" fill="none" stroke="{seam}" stroke-width="1.5"/>'
    # printed cotton waistband with the word repeated
    g += f'<path d="M146 150 L454 150 L452 200 L148 200 Z" fill="{INK}"/>'
    g += f'<path d="M146 150 L454 150 L452 200 L148 200 Z" fill="none" stroke="{S.shade(INK, .7) if _lum(INK) > 300 else S.shade(INK, 1.6)}" stroke-width="1.5"/>'
    if word:
        fs = S.fitsize(word, "osw", 80, 22)
        for x in (196, 300, 404):
            g += S.tpath(word, "osw", fs, x, 183, fill=FAB)
    return g

# ---------------- sock (factory knit, design knitted in) ----------------
def sock_path(top=70):
    return (f"M232 {top} L368 {top} L368 372 Q368 418 412 436 L508 470 Q556 488 548 532 Q540 568 492 566 "
            "L262 566 Q214 566 212 518 L222 372 Z")
SOCK = sock_path()
def sock(view, k="s", top=70, cuff=84):
    """Crew sock (top=70) or quarter sock (top=250, shorter cuff)."""
    FAB = S.FAB; line = S.shade(FAB, .62)
    dark = _lum(FAB) < 300
    knit = S.shade(FAB, 1.35 if dark else .82)
    path = sock_path(top)
    defs, over = _shade_layers(k, path)
    defs = defs.replace("</defs>", f'<pattern id="{k}k" width="7" height="7" patternUnits="userSpaceOnUse">'
                        f'<path d="M0 7 L3.5 1 L7 7" fill="none" stroke="{knit}" stroke-width="1.1" opacity=".55"/></pattern></defs>')
    g = defs + f'<path d="{path}" fill="{FAB}"/>' + over
    g += f'<path d="M212 500 Q214 566 262 566 L304 566 Q264 520 222 462 Z" fill="#000" fill-opacity=".14"/>'   # heel
    g += f'<path d="M492 566 Q540 568 548 532 Q556 488 508 470 L468 456 Q500 512 478 566 Z" fill="#000" fill-opacity=".14"/>'  # toe
    g += f'<rect x="230" y="{top - 4}" width="140" height="{cuff}" fill="#000" fill-opacity=".08"/>'
    g += "".join(f'<line x1="{x}" y1="{top}" x2="{x}" y2="{top + cuff - 6}" stroke="#000" stroke-opacity=".16" stroke-width="2"/>' for x in range(240, 368, 9))
    g += f'<rect x="20" y="36" width="560" height="570" fill="url(#{k}k)"/></g>'
    g += f'<path d="{path}" fill="none" stroke="{line}" stroke-width="2" stroke-linejoin="round"/>'
    return g
def sock_art(num, d):
    """Knitted-in: the icon only, flat ink, with the knit texture laid over it."""
    ic = d.get("icon", "none")
    if ic in ("none", "checklist", "obituary", "autopsy_report"): ic = "skull"
    art = S.ICONS[ic](300, 262, .6, **d.get("args", {}))
    knit = S.shade(S.INK, .8 if _lum(S.INK) > 300 else 1.5)
    return (f'<g>{art}</g>'
            f'<defs><pattern id="sk2" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 7 L3.5 1 L7 7" fill="none" stroke="{knit}" stroke-width="1" opacity=".35"/></pattern></defs>'
            f'<rect x="232" y="150" width="136" height="230" fill="url(#sk2)" clip-path="url(#scc)"/>')

QTOP, QCUFF = 250, 50
def quarter_art(num, d, k="qc"):
    """Quarter sock: the knitted-in icon, small, on the outer ankle just under the cuff."""
    ic = d.get("icon", "none")
    if ic in ("none", "checklist", "obituary", "autopsy_report"): ic = "skull"
    art = S.ICONS[ic](300, 352, .36, **d.get("args", {}))
    knit = S.shade(S.INK, .8 if _lum(S.INK) > 300 else 1.5)
    return (f'<g>{art}</g>'
            f'<defs><pattern id="{k}2" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 7 L3.5 1 L7 7" fill="none" stroke="{knit}" stroke-width="1" opacity=".35"/></pattern></defs>'
            f'<rect x="232" y="{QTOP + QCUFF}" width="136" height="120" fill="url(#{k}2)" clip-path="url(#{k}c)"/>')

# ---------------- beanie (cotton or merino rib knit, embroidered cuff patch) ----------------
CROWN = "M168 396 Q156 176 300 150 Q444 176 432 396 Z"
def beanie(view):
    FAB = S.FAB; line = S.shade(FAB, .62)
    defs, over = _shade_layers("bn" + view[0], CROWN)
    g = defs + f'<path d="{CROWN}" fill="{FAB}"/>' + over
    for x in range(176, 428, 13):
        cx = 300 + (x - 300) * .45
        g += f'<path d="M{x} 396 Q{cx:.0f} 220 300 152" stroke="#000" stroke-opacity=".11" stroke-width="2" fill="none"/>'
    g += '</g>' + f'<path d="{CROWN}" fill="none" stroke="{line}" stroke-width="2"/>'
    g += f'<rect x="146" y="380" width="308" height="122" rx="16" fill="{S.shade(FAB, .93)}" stroke="{line}" stroke-width="2"/>'
    g += "".join(f'<line x1="{x}" y1="384" x2="{x}" y2="498" stroke="#000" stroke-opacity=".13" stroke-width="2"/>' for x in range(156, 450, 9))
    g += f'<rect x="146" y="380" width="308" height="20" rx="10" fill="#000" fill-opacity=".1"/>'
    if view == "back":
        g += f'<rect x="288" y="470" width="24" height="16" rx="2" fill="{S.shade(FAB, .7)}"/>'   # small cotton label tab
    return g
def patch(x, y, w, h, num, d, word, icon_s=.22):
    """An embroidered cotton patch: contrasting ground, stitched edge, icon + one word."""
    INK, FAB = S.INK, S.FAB
    ground = S.shade(FAB, .78) if _lum(FAB) > 360 else S.shade(FAB, 1.32)
    ic = d.get("icon", "none")
    if ic in ("none", "checklist", "obituary", "autopsy_report"): ic = "skull"
    g = (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="10" fill="{ground}"/>'
         f'<rect x="{x - w / 2 + 5}" y="{y - h / 2 + 5}" width="{w - 10}" height="{h - 10}" rx="7" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    g += S.ICONS[ic](x, y - h * .12, icon_s, **d.get("args", {}))
    if word:
        g += S.tpath(word, "osw", S.fitsize(word, "osw", w - 26, 15), x, y + h / 2 - 12, fill=INK)
    return g

# ---------------- dad cap (unstructured cotton twill, embroidered front) ----------------
CAP = "M138 330 Q132 160 300 142 Q468 160 462 330 Z"
def cap(view):
    FAB = S.FAB; line, seam = S.shade(FAB, .62), S.shade(FAB, .8)
    defs, over = _shade_layers("cp" + view[0], CAP)
    g = defs + f'<path d="{CAP}" fill="{FAB}"/>' + over
    g += _fold("M300 142 Q214 196 186 330", .1, 3) + _fold("M300 142 Q386 196 414 330", .1, 3) + '</g>'
    g += f'<path d="{CAP}" fill="none" stroke="{line}" stroke-width="2"/>'
    g += f'<circle cx="300" cy="146" r="9" fill="{S.shade(FAB, .85)}" stroke="{line}" stroke-width="1.5"/>'
    if view == "front":
        g += f'<path d="M300 152 L300 330" stroke="{seam}" stroke-width="1.5"/>' + _stitch("M292 156 L292 328", seam) + _stitch("M308 156 L308 328", seam)
        for cx in (214, 386):
            g += f'<circle cx="{cx}" cy="212" r="4" fill="{S.shade(FAB, .6)}"/>'
        brim = "M110 322 Q300 296 490 322 Q504 362 470 384 Q300 424 130 384 Q96 362 110 322 Z"
        g += f'<path d="{brim}" fill="{S.shade(FAB, .9)}" stroke="{line}" stroke-width="2"/>'
        g += f'<path d="M118 330 Q300 306 482 330" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="5"/>'
        for off in (14, 26, 38):
            g += _stitch(f"M{130 + off * .4:.0f} {350 + off * .3:.0f} Q300 {384 + off:.0f} {470 - off * .4:.0f} {350 + off * .3:.0f}", seam)
    else:
        g += f'<path d="M232 330 Q300 236 368 330 Z" fill="{S.shade(FAB, .45)}"/>'
        g += f'<path d="M222 318 L378 318 L378 336 L222 336 Z" fill="{S.shade(FAB, .9)}" stroke="{line}" stroke-width="1.5"/>'
        g += '<rect x="318" y="312" width="26" height="30" rx="3" fill="#b08d57" stroke="#7a5f36" stroke-width="2"/>'   # brass buckle
        g += '<rect x="325" y="319" width="12" height="16" rx="2" fill="none" stroke="#7a5f36" stroke-width="2"/>'
        g += _stitch("M300 152 L300 236", seam)
    return g


# ---------------- sweatpants (hoodie fleece, natural-rubber waist in a cotton casing + cotton drawcord, rib cuffs) ----------------
PANTS = "M176 104 L424 104 L442 240 L422 536 L318 536 L304 272 L296 272 L282 536 L178 536 L158 240 Z"
def sweatpants(view):
    FAB = S.FAB; line, seam = S.shade(FAB, .62), S.shade(FAB, .8)
    k = "pf" if view == "front" else "pb"
    defs, over = _shade_layers(k, PANTS)
    g = defs + f'<path d="{PANTS}" fill="{FAB}"/>' + over
    g += _fold("M300 104 L300 272", .1, 3)
    g += _fold("M196 300 Q210 400 198 520", .07, 6) + _fold("M404 300 Q390 400 402 520", .07, 6)
    for y in (470, 496, 520):   # fabric stacking above the cuffs
        g += _fold(f"M186 {y} Q230 {y + 12} 276 {y - 2}", .1, 3) + _fold(f"M324 {y - 2} Q370 {y + 12} 414 {y}", .1, 3)
    g += '</g>' + f'<path d="{PANTS}" fill="none" stroke="{line}" stroke-width="2" stroke-linejoin="round"/>'
    rib = S.shade(FAB, .9)
    for x0, x1 in ((184, 278), (322, 416)):   # rib cuffs
        g += f'<rect x="{x0}" y="530" width="{x1 - x0}" height="52" rx="6" fill="{rib}" stroke="{line}" stroke-width="2"/>'
        g += "".join(f'<line x1="{x}" y1="534" x2="{x}" y2="578" stroke="#000" stroke-opacity=".14" stroke-width="2"/>' for x in range(x0 + 7, x1 - 3, 8))
    g += f'<rect x="172" y="62" width="256" height="46" rx="8" fill="{rib}" stroke="{line}" stroke-width="2"/>'   # waistband casing
    g += _stitch("M178 100 L422 100", seam) + _stitch("M178 70 L422 70", seam)
    if view == "front":
        g += f'<path d="M186 112 Q196 160 166 214" fill="none" stroke="#000" stroke-opacity=".28" stroke-width="3"/>'
        g += f'<path d="M414 112 Q404 160 434 214" fill="none" stroke="#000" stroke-opacity=".28" stroke-width="3"/>'
        cord = S.shade(FAB, 1.4) if _lum(FAB) < 300 else S.shade(FAB, .55)
        g += f'<circle cx="286" cy="90" r="4" fill="{line}"/><circle cx="314" cy="90" r="4" fill="{line}"/>'
        g += f'<path d="M286 92 Q280 130 288 168" fill="none" stroke="{cord}" stroke-width="5" stroke-linecap="round"/>'
        g += f'<path d="M314 92 Q322 128 310 162" fill="none" stroke="{cord}" stroke-width="5" stroke-linecap="round"/>'
        g += f'<circle cx="288" cy="172" r="6" fill="{cord}"/><circle cx="310" cy="166" r="6" fill="{cord}"/>'   # knotted ends
    else:
        g += f'<path d="M332 140 L404 140 L400 214 L336 214 Z" fill="#000" fill-opacity=".05" stroke="{seam}" stroke-width="1.5"/>'
        g += _stitch("M336 146 L400 146", seam)
    return g
def pants_art(num, d, word):
    """Left-thigh print (viewer's right): the icon, then the word running down the leg."""
    ic = d.get("icon", "none")
    if ic in ("none", "checklist", "obituary", "autopsy_report"): ic = "skull"
    g = S.ICONS[ic](366, 196, .3, **d.get("args", {}))
    if word:
        fs = S.fitsize(word, "osw", 200, 30)
        g += f'<g transform="rotate(90 366 360)">' + S.tpath(word, "osw", fs, 366, 360 + fs * .35, fill=S.INK) + '</g>'
    return g

# ---------------- coach jacket (Basics line: nylon taslan shell, water-repellent finish, snap front, plastisol back print) ----------------
JACKET = ("M245 112 Q300 124 355 112 L450 138 Q478 150 488 192 L548 494 L494 516 L452 262 L458 562 L142 562 L148 262 "
          "L106 516 L52 494 L112 192 Q122 150 150 138 Z")
def jacket(view):
    FAB = S.FAB; line, seam = S.shade(FAB, .62) if _lum(FAB) > 300 else S.shade(FAB, 1.28), S.shade(FAB, 1.45)
    k = "jf" if view == "front" else "jb"
    defs, over = _shade_layers(k, JACKET)
    # nylon sheen: a soft diagonal highlight (cotton pictures don't get this)
    defs = defs.replace("</defs>", f'<linearGradient id="{k}s" x1="0" y1="0" x2="1" y2="1"><stop offset=".18" stop-color="#fff" stop-opacity="0"/>'
                        '<stop offset=".34" stop-color="#fff" stop-opacity=".10"/><stop offset=".46" stop-color="#fff" stop-opacity="0"/>'
                        '<stop offset=".7" stop-color="#fff" stop-opacity=".05"/><stop offset=".8" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>')
    g = defs + f'<path d="{JACKET}" fill="{FAB}"/>' + over
    g += f'<rect x="20" y="36" width="560" height="570" fill="url(#{k}s)"/>'
    g += _fold("M150 142 L148 262", .3, 5) + _fold("M450 142 L452 262", .3, 5)
    g += _fold("M118 250 Q104 330 92 420", .25, 4) + _fold("M482 250 Q496 330 508 420", .25, 4)
    g += _fold("M190 300 Q206 420 186 540", .2, 6) + _fold("M410 300 Q394 420 414 540", .2, 6)
    g += '</g>' + f'<path d="{JACKET}" fill="none" stroke="{line}" stroke-width="2" stroke-linejoin="round"/>'
    # hem drawcord channel + cuffs
    g += _stitch("M144 538 L456 538", seam) + _stitch("M60 478 L108 496", seam) + _stitch("M540 478 L492 496", seam)
    cord = S.shade(FAB, 1.7) if _lum(FAB) < 300 else S.shade(FAB, .5)
    if view == "front":
        g += f'<path d="M300 132 L300 562" stroke="{line}" stroke-width="2"/>' + _stitch("M314 140 L314 556", seam)
        for y in (176, 248, 320, 392, 464, 530):   # snaps
            g += f'<circle cx="300" cy="{y}" r="7" fill="{S.shade(FAB, 1.5)}" stroke="{line}" stroke-width="1.5"/><circle cx="300" cy="{y}" r="2.5" fill="{line}"/>'
        g += f'<path d="M186 372 L206 470" stroke="{line}" stroke-width="3" stroke-linecap="round"/>'   # slash pockets
        g += f'<path d="M414 372 L394 470" stroke="{line}" stroke-width="3" stroke-linecap="round"/>'
        col = S.shade(FAB, 1.25)   # turn-down collar
        g += f'<path d="M245 110 L300 140 L272 186 L226 126 Z" fill="{col}" stroke="{line}" stroke-width="2" stroke-linejoin="round"/>'
        g += f'<path d="M355 110 L300 140 L328 186 L374 126 Z" fill="{col}" stroke="{line}" stroke-width="2" stroke-linejoin="round"/>'
        g += f'<path d="M150 548 Q140 572 146 590" fill="none" stroke="{cord}" stroke-width="3"/><rect x="138" y="584" width="14" height="12" rx="3" fill="{cord}"/>'
        g += f'<path d="M450 548 Q460 572 454 590" fill="none" stroke="{cord}" stroke-width="3"/><rect x="448" y="584" width="14" height="12" rx="3" fill="{cord}"/>'
    else:
        g += f'<path d="M240 112 Q300 130 360 112 L358 92 Q300 108 242 92 Z" fill="{S.shade(FAB, 1.25)}" stroke="{line}" stroke-width="2"/>'
        g += _stitch("M152 140 Q300 168 448 140", seam)   # yoke seam
    return g

def nylon(cname):
    FAB = S.FAB
    weave = S.shade(FAB, 1.35) if _lum(FAB) < 300 else S.shade(FAB, .85)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 570" width="560" height="570"><title>{E(cname)} nylon taslan</title>'
            f'<defs><pattern id="k" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M0 2.5 H5" stroke="{weave}" stroke-width="1" opacity=".45"/>'
            f'<path d="M2.5 0 V5" stroke="{weave}" stroke-width=".7" opacity=".3"/></pattern>'
            f'<linearGradient id="s" x1="0" y1="0" x2="1" y2="1"><stop offset=".2" stop-color="#fff" stop-opacity="0"/><stop offset=".42" stop-color="#fff" stop-opacity=".14"/>'
            f'<stop offset=".6" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<radialGradient id="v" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity=".25"/></radialGradient></defs>'
            f'<rect width="560" height="570" fill="{FAB}"/><rect width="560" height="570" fill="url(#k)"/><rect width="560" height="570" fill="url(#s)"/>'
            f'<rect width="560" height="570" fill="url(#v)"/></svg>')

JACKET_COLOR = ("Black", "#151515", "#ece4d0")
def render_jacket(num, d, out):
    """Coach jacket: back print (main), front plain, print close-up, nylon swatch. Returns like render_item."""
    cname, S.FAB, S.INK = JACKET_COLOR
    view, art = S.layout(num, d)
    base = f"jacket-{num:02d}-{d['slug']}"
    main = jacket("back") + f'<g transform="translate(300 300) scale(.92) translate(-300 -290)"><g filter="url(#grunge)">{art}</g></g>'
    files = {"": _svg("Coach jacket, back print", main, defs=S.DEFS), "-b": _svg(f"{cname} coach jacket, front", jacket("front")),
             "-c": _svg("Print close-up", main, vb="125 100 350 420", defs=S.DEFS), "-d": nylon(cname)}
    names = {}
    for suf, svg in files.items():
        n = base + suf + ".svg"
        open(os.path.join(out, n), "w").write(svg)
        names[suf] = n
    return names[""], [names["-b"], names["-c"], names["-d"]], ("Back", "Front"), cname

# ---------------- items table ----------------
# fit: transform that fills the 560x570 frame like the hoodie does; crop: close-up window (after the transform)
ITEMS = {
    "tee":       {"fit": ""},
    "underwear": {"fit": "translate(300 322) scale(1.3) translate(-300 -317)", "crop": "100 80 400 390"},
    "socks":     {"fit": "translate(-44 0)", "crop": "170 60 200 340"},
    "socks-ankle": {"fit": "translate(300 321) scale(1.22) translate(-380 -408)", "crop": "72 123 260 260"},
    "hats-beanie": {"fit": "translate(300 326) scale(1.2) translate(-300 -326)", "crop": "150 370 300 180"},
    "hats-cap":  {"fit": "translate(300 328) scale(1.16) translate(-300 -280)", "crop": "160 180 280 200"},
    "sweatpants": {"fit": "", "crop": "226 150 280 340"},
}
def _fit(kind, body):
    tf = ITEMS[kind]["fit"]
    return f'<g transform="{tf}">{body}</g>' if tf else body
CROP_TEE = {"front": "135 120 330 380", "back": "125 80 350 470", "hood": "125 80 350 470", "chest": "292 150 180 200",
            "sleeve": "30 140 540 360", "pocket": "165 160 270 350"}

def _svg(title, body, vb=VB, defs=""):
    w, h = vb.split()[2:]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}"><title>{E(title)}</title>{defs}{body}</svg>'

def fabric(cname):
    FAB = S.FAB
    knit = S.shade(FAB, .86) if _lum(FAB) > 300 else S.shade(FAB, 1.18)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 570" width="560" height="570"><title>{E(cname)} cotton duck</title>'
                f'<defs><pattern id="k" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 1.5 H6 M1.5 0 V6" stroke="{knit}" stroke-width="1.4" opacity=".5"/></pattern>'
                f'<radialGradient id="v" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/>'
                f'<stop offset="1" stop-color="#000" stop-opacity=".22"/></radialGradient></defs>'
                f'<rect width="560" height="570" fill="{FAB}"/><rect width="560" height="570" fill="url(#k)"/><rect width="560" height="570" fill="url(#v)"/></svg>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 570" width="560" height="570"><title>{E(cname)} fabric</title>'
            f'<defs><pattern id="k" width="8" height="8" patternUnits="userSpaceOnUse">'
            f'<path d="M0 8 L4 0 L8 8" fill="none" stroke="{knit}" stroke-width="1.2" opacity=".55"/></pattern>'
            f'<radialGradient id="v" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity=".22"/></radialGradient></defs>'
            f'<rect width="560" height="570" fill="{FAB}"/><rect width="560" height="570" fill="url(#k)"/><rect width="560" height="570" fill="url(#v)"/></svg>')

def render_item(kind, num, d, out):
    """Write the 4 pictures for one item + design. Returns (main, [other, close-up, fabric], main_side_label, other_label)."""
    cname, S.FAB, S.INK = S.color_for(num)
    base = f"{kind}-{num:02d}-{d['slug']}"
    word = WORD.get(num, "")
    files = {}
    if kind == "tee":
        view, art = S.layout(num, d)
        other = "front" if view == "back" else "back"
        main = tee(view) + f'<g filter="url(#grunge)">{art}</g>'
        files[""] = _svg(" ".join(d["lines"]).capitalize(), main, defs=S.DEFS)
        files["-b"] = _svg(f"{cname}, {other} (plain)", tee(other))
        vb = CROP_TEE.get(d["place"], "125 80 350 470")
        files["-c"] = _svg("Print close-up", main, vb=vb, defs=S.DEFS)
        labels = ("Back" if view == "back" else "Front", "Front" if view == "back" else "Back")
    elif kind == "underwear":
        ic = d.get("icon", "none")
        if ic in ("none", "checklist", "obituary", "autopsy_report"): ic = "skull"
        main = _fit(kind, boxers("front", word) + S.ICONS[ic](212, 392, .42, **d.get("args", {})))
        files[""] = _svg(f"Boxers: {word}", main)
        files["-b"] = _svg(f"{cname} boxers, back", _fit(kind, boxers("back", word)))
        files["-c"] = _svg("Print close-up", main, vb=ITEMS[kind]["crop"])
        labels = ("Front", "Back")
    elif kind == "socks":
        main = _fit(kind, sock("front", "sc") + sock_art(num, d))
        files[""] = _svg("Crew sock", main)
        pair = (f'<g transform="translate(-64 -6) rotate(-6 300 320)" opacity=".92">{sock("back", "sp")}</g>'
                f'<g transform="translate(16 8)">{sock("front", "sc")}{sock_art(num, d)}</g>')
        pair = f'<g transform="translate(-30 0)">{pair}</g>'
        files["-b"] = _svg(f"{cname} socks, pair", pair)
        files["-c"] = _svg("Knit close-up", main, vb=ITEMS[kind]["crop"])
        labels = ("Side", "Pair")
    elif kind == "socks-ankle":
        q = lambda k: sock("front", k, QTOP, QCUFF)
        main = _fit(kind, q("qc") + quarter_art(num, d))
        files[""] = _svg("Ankle sock (quarter height)", main)
        pair = (f'<g transform="translate(-64 -6) rotate(-6 300 420)" opacity=".92">{sock("back", "qp", QTOP, QCUFF)}</g>'
                f'<g transform="translate(16 8)">{q("qc")}{quarter_art(num, d)}</g>')
        files["-b"] = _svg(f"{cname} ankle socks, pair", _fit(kind, f'<g transform="translate(30 0)">{pair}</g>'))
        files["-c"] = _svg("Knit close-up", main, vb=ITEMS[kind]["crop"])
        labels = ("Side", "Pair")
    elif kind == "hats-beanie":
        main = _fit(kind, beanie("front") + patch(300, 440, 176, 96, num, d, word))
        files[""] = _svg("Beanie", main)
        files["-b"] = _svg(f"{cname} beanie, back", _fit(kind, beanie("back")))
        files["-c"] = _svg("Patch close-up", main, vb=ITEMS[kind]["crop"])
        labels = ("Front", "Back")
    elif kind == "hats-cap":
        ic = d.get("icon", "none")
        if ic in ("none", "checklist", "obituary", "autopsy_report"): ic = "skull"
        emb = S.ICONS[ic](300, 232, .34, **d.get("args", {}))
        if word:
            emb += S.tpath(word, "osw", S.fitsize(word, "osw", 150, 24), 300, 304, fill=S.INK)
        main = _fit(kind, cap("front") + emb)
        files[""] = _svg("Dad cap", main)
        files["-b"] = _svg(f"{cname} cap, back", _fit(kind, cap("back")))
        files["-c"] = _svg("Embroidery close-up", main, vb=ITEMS[kind]["crop"])
        labels = ("Front", "Back")
    elif kind == "sweatpants":
        main = sweatpants("front") + f'<g filter="url(#grunge)">{pants_art(num, d, word)}</g>'
        files[""] = _svg(f"Sweatpants: {word}", main, defs=S.DEFS)
        files["-b"] = _svg(f"{cname} sweatpants, back", sweatpants("back"))
        files["-c"] = _svg("Print close-up", main, vb=ITEMS[kind]["crop"], defs=S.DEFS)
        labels = ("Front", "Back")
    files["-d"] = fabric(cname)
    names = {}
    for suf, svg in files.items():
        n = base + suf + ".svg"
        open(os.path.join(out, n), "w").write(svg)
        names[suf] = n
    return names[""], [names["-b"], names["-c"], names["-d"]], labels, cname
