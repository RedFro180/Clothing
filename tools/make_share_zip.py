"""Make a private, link-only copy of the shop to show a friend.

    python3 tools/make_share_zip.py [output.zip]
    python3 tools/make_share_zip.py [output.zip] --public [--site-url https://yourbrand.com]   (real public deploy)

Builds the hosted copy with tools/build_hosted.py: site/ plus product pages (p/<slug>/), products.json, llms.txt and,
when the shop's address is known, sitemap.xml and feed/google.tsv. Nothing else from the project goes in:
no research, costs, tech pack, designs, tools or notes.
Default (friend copy): every page, header and robots.txt tells search engines and AI crawlers not to index, list or
archive it, so only people with the link find it. --public makes the same files indexable (needs SITE_URL).
Upload the zip at Cloudflare: Workers & Pages > Create > Pages > Upload assets.
Not a lock: anyone who has the link can open and forward it. See docs/owner-guide.md.
"""
import argparse, pathlib, sys, tempfile, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_hosted

ap = argparse.ArgumentParser()
ap.add_argument("out", nargs="?", default=str(ROOT / "site-share.zip"))
ap.add_argument("--public", action="store_true", help="indexable build for the real shop (needs SITE_URL)")
ap.add_argument("--site-url", help="the shop's https:// address (default: SITE_URL in site/config.js)")
a = ap.parse_args()
OUT = pathlib.Path(a.out)

with tempfile.TemporaryDirectory() as tmp:
    dst = pathlib.Path(tmp) / "site"
    r = build_hosted.build(dst, public=a.public, site_url=a.site_url)
    OUT.unlink(missing_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:   # index.html at the top level
        for f in sorted(dst.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(dst).as_posix())
for w in r["warnings"]:
    print("  warning:", w)
print(f"Made {OUT} ({OUT.stat().st_size // 1024} KB, {r['files']} files, {r['pages']} product pages). Only site/ + generated pages are inside; "
      + ("PUBLIC: indexable." if r["public"] else "marked noindex."))
