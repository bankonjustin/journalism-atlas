#!/usr/bin/env python3
"""Render an SVG to a 2x PNG with DM Sans (system) and Space Mono (bundled) baked in.
Usage: python3 render.py in.svg out.png /path/to/space-mono-files
"""
import sys, base64, pathlib
from playwright.sync_api import sync_playwright

svg_path, png_path, font_dir = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
svg = pathlib.Path(svg_path).read_text()
def face(weight):
    b = base64.b64encode((font_dir / f"space-mono-latin-{weight}-normal.woff2").read_bytes()).decode()
    return f"@font-face{{font-family:'Space Mono';font-weight:{weight};src:url(data:font/woff2;base64,{b}) format('woff2')}}"
html = f"<!doctype html><style>{face(400)}{face(700)}body{{margin:0}}svg{{display:block}}</style>{svg}"
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = br.new_page(device_scale_factor=2)
    pg.set_content(html)
    pg.evaluate("document.fonts.ready")
    box = pg.locator("svg").bounding_box()
    pg.set_viewport_size({"width": int(box["width"]), "height": int(box["height"])})
    pg.locator("svg").screenshot(path=png_path)
    br.close()
print("wrote", png_path)
