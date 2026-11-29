"""Thin-line check for tag artwork rendered at 40 px/mm: ink thinner than 0.5 mm disappears under a 0.5 mm opening.
Usage: python3 tools/logo_check.py <dir of tag PNGs>"""
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage
PXMM = 40
def check(path, minmm=0.5):
    a = np.asarray(Image.open(path).convert("L")).astype(int)
    ink = a < 110
    r = int(minmm * PXMM / 2)
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]; disk = xx * xx + yy * yy <= r * r
    kept = ndimage.binary_opening(ink, structure=disk)
    lost = ink & ~ndimage.binary_dilation(kept, structure=disk, iterations=1)
    lab, n = ndimage.label(lost)
    sizes = ndimage.sum(lost, lab, range(1, n + 1)) if n else []
    big = sum(1 for s in sizes if s > (0.3 * PXMM) ** 2)        # thin bits bigger than 0.3 x 0.3 mm
    # gaps: ground (letter counters, spaces between letters) narrower than 0.3 mm will fill in when woven
    g = int(0.3 * PXMM / 2); yy, xx = np.mgrid[-g:g + 1, -g:g + 1]; gd = xx * xx + yy * yy <= g * g
    ground = ~ink
    gap = ground & ~ndimage.binary_opening(ground, structure=gd)
    gl, gn = ndimage.label(gap); gs = ndimage.sum(gap, gl, range(1, gn + 1)) if gn else []
    gaps = sum(1 for s in gs if s > (0.15 * PXMM) ** 2)
    return round(100 * lost.sum() / max(1, ink.sum()), 1), big, gaps
if __name__ == "__main__":
    d = sys.argv[1]; res = {}
    for f in sorted(os.listdir(d)):
        if f.endswith(".png"): res[f] = check(os.path.join(d, f))
    for f, (pct, big, gaps) in res.items(): print(f"{f:34s} thin ink {pct:5.1f}%  thin pieces {big}  closed gaps {gaps}")
