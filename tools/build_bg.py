"""Crypt background for the storefront hero (owner's reference image, emblem removed).

python3 tools/build_bg.py [source.png]
  -> designs/bg/crypt-clean.png      patched master (source size)
  -> site/img/bg/crypt-2880.webp, crypt-1920.webp, crypt-phone.webp

Emblem removal: texture comes from the plain back-wall strips either side of the emblem
(same rows, mirrored-tiled), lighting from an OpenCV inpaint at low resolution; the
top vault and the drip on the floor are inpainted. Needs opencv-python-headless + numpy.
If the owner later sends an emblem-free render, pass it with --clean to skip patching.
"""
import sys, os
import numpy as np
import cv2
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = "/root/.claude/uploads/45a000a1-1571-5cda-a1b1-b1a721cb4c70/f77c1ec1-image.png"


def emblem_mask(h, w):
    m = np.zeros((h, w), np.uint8)
    cv2.ellipse(m, (842, 400), (338, 355), 0, 0, 360, 255, -1)      # wreath + lettering
    cv2.rectangle(m, (795, 50), (890, 140), 255, -1)                 # cross top
    cv2.ellipse(m, (840, 690), (175, 85), 0, 0, 360, 255, -1)        # lower blooms + drips
    cv2.rectangle(m, (808, 690), (862, 840), 255, -1)                # blood streak to the floor
    return m


def feather(m, r):
    return cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), r)


def patch(img):
    h, w = img.shape[:2]
    m = emblem_mask(h, w)
    f = img.astype(np.float32)

    # 1) low-frequency light: inpaint at 1/4 size, then upsample
    small = cv2.resize(img, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    ms = cv2.resize(m, (w // 4, h // 4), interpolation=cv2.INTER_NEAREST)
    ms = cv2.dilate(ms, np.ones((5, 5), np.uint8))
    low = cv2.inpaint(small, ms, 12, cv2.INPAINT_TELEA)
    low = cv2.GaussianBlur(cv2.resize(low, (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), 6).astype(np.float32)

    # 2) texture: mirrored tiling of the wall strips beside the emblem (same rows)
    L0, L1, R0, R1 = 430, 532, 1158, 1232
    left, right = f[:, L0:L1], f[:, R0:R1]
    def tile(strip, n, flip_first):
        out, k = [], flip_first
        while sum(s.shape[1] for s in out) < n:
            out.append(strip[:, ::-1] if k else strip); k = not k
        return np.concatenate(out, 1)[:, :n]
    span = w
    tl = tile(left, span, False); tr = tile(right, span, True)
    xs = np.linspace(0, 1, w)[None, :, None]
    t = np.clip((xs * w - L1) / (R0 - L1), 0, 1)
    tex = tl * (1 - t) + tr * t
    # keep only the detail of the texture, put it on the inpainted light
    tex_hp = tex - cv2.GaussianBlur(tex, (0, 0), 8)
    fill = low + tex_hp * 0.9

    a = feather(m, 9)[..., None]
    out = f * (1 - a) + fill * a
    return np.clip(out, 0, 255).astype(np.uint8)


def export(img_rgb):
    os.makedirs(os.path.join(ROOT, "designs/bg"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "site/img/bg"), exist_ok=True)
    im = Image.fromarray(img_rgb)
    im.save(os.path.join(ROOT, "designs/bg/crypt-clean.png"))
    rng = np.random.default_rng(7)
    def up(width, name, q):
        r = im.resize((width, round(width * im.height / im.width)), Image.LANCZOS)
        r = r.filter(ImageFilter.UnsharpMask(radius=1.6, percent=40, threshold=2))
        a = np.asarray(r).astype(np.float32)
        a += rng.normal(0, 2.2, a.shape[:2])[..., None]          # fine grain hides the soft upscale
        Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(
            os.path.join(ROOT, "site/img/bg", name), "WEBP", quality=q, method=6)
    up(2880, "crypt-2880.webp", 62)
    up(1920, "crypt-1920.webp", 70)
    # phone: portrait crop around the right arch + light shaft, light kept in frame
    H = im.height; cw = round(H * 0.62)
    x0 = 700   # centre wall + right pillar + edge of the red shaft; keeps the chains out of the headline
    ph = im.crop((x0, 0, x0 + cw, H)).resize((1170, round(1170 * H / cw)), Image.LANCZOS)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=1.4, percent=35, threshold=2))
    a = np.asarray(ph).astype(np.float32) + rng.normal(0, 2.2, (ph.height, ph.width))[..., None]
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(
        os.path.join(ROOT, "site/img/bg/crypt-phone.webp"), "WEBP", quality=66, method=6)


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    src = args[0] if args else SRC
    rgb = np.asarray(Image.open(src).convert("RGB"))
    out = rgb if "--clean" in sys.argv else patch(rgb)
    export(out)
    for n in ("crypt-2880.webp", "crypt-1920.webp", "crypt-phone.webp"):
        p = os.path.join(ROOT, "site/img/bg", n)
        print(n, Image.open(p).size, os.path.getsize(p) // 1024, "KB")
