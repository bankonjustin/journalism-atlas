#!/usr/bin/env python3
"""Render an SVG to PNG with Inter and Source Code Pro actually loaded (embedded as data URIs).

Usage: python3 render.py in.svg out.png [--width 640] [--scale 2] [--fonts DIR]
  --width  CSS width to render the figure at (default: the SVG's own width)
  --scale  device scale factor (default 2)
  --fonts  the @fontsource directory (default: BUTTERFLY_FONTS or ../../../butterfly-tools/node_modules/@fontsource)
The browser is Playwright's own Chromium (BUTTERFLY_CHROME overrides the path). Exits non-zero if a font face did not load.
"""
import sys, os, re, base64, pathlib, argparse
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("svg"); ap.add_argument("png")
ap.add_argument("--width", type=float); ap.add_argument("--scale", type=float, default=2)
ap.add_argument("--fonts")
a = ap.parse_args()
fonts = pathlib.Path(a.fonts or os.environ.get("BUTTERFLY_FONTS") or
                     pathlib.Path(__file__).resolve().parents[3] / "butterfly-tools/node_modules/@fontsource")

def face(family, weight, f):
    b = base64.b64encode(f.read_bytes()).decode()
    return (f"@font-face{{font-family:'{family}';font-weight:{weight};font-style:normal;"
            f"src:url(data:font/woff2;base64,{b}) format('woff2')}}")
css = "".join([face("Inter", w, fonts / f"inter/files/inter-latin-{w}-normal.woff2") for w in (400, 600, 700)]
              + [face("Source Code Pro", 500, fonts / "source-code-pro/files/source-code-pro-latin-500-normal.woff2")])
svg = pathlib.Path(a.svg).read_text()
if a.width:
    svg = re.sub(r'(<svg[^>]*?) width="[\d.]+" height="[\d.]+"', r'\1 width="%s" style="height:auto"' % a.width, svg, count=1)
html = f"<!doctype html><style>{css}html,body{{margin:0;background:#fff}}svg{{display:block}}</style>{svg}"

launch = {}
if os.environ.get("BUTTERFLY_CHROME"):
    launch["executable_path"] = os.environ["BUTTERFLY_CHROME"]
with sync_playwright() as p:
    br = p.chromium.launch(**launch)
    pg = br.new_page(device_scale_factor=a.scale, viewport={"width": int(a.width or 640), "height": 800})
    pg.set_content(html)
    pg.evaluate("Promise.all(['400 13px Inter','600 13px Inter','700 13px Inter','500 13px \"Source Code Pro\"'].map(f=>document.fonts.load(f)))")
    status = pg.evaluate("[...document.fonts].map(f=>f.family+' '+f.weight+' '+f.status)")
    bad = [s for s in status if not s.endswith("loaded")]
    if bad or len(status) != 4:
        print("FONT FAIL", status); sys.exit(1)
    print("fonts loaded:", ", ".join(status))
    pg.locator("svg").screenshot(path=a.png)
    br.close()
print("wrote", a.png)
