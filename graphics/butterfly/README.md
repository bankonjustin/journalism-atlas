# Butterfly map: source and build

"It's protocols all the way down." Source of truth: `butterfly.json` (v5.0). Copy round-trip: `copy.md` + `copydeck.py`.
Words are Justin's `copy.md`, exactly. Nothing here adds text.

## Build order

    python3 copydeck.py apply butterfly.json copy.md
    python3 build.py butterfly.json out                 # SVGs (desktop, phone, static, map-only) + alt text
    python3 render.py out/fig1-butterfly-v5.svg out/nieman/fig1-butterfly-v5@2x.png --scale 2
    python3 render.py out/fig1-butterfly-v5-phone.svg out/nieman/fig1-butterfly-v5-phone@2x.png --scale 2
    python3 build_page.py butterfly.json out ../../protocols/butterfly   # builds last; copy the @2x PNG next to index.html

Fonts for the renderer: `@fontsource/inter` and `@fontsource/source-code-pro` in `~/Developer/atlas/butterfly-tools/`
(outside the repo on purpose: `check_brand.py` scans `.js`/`.css` under `graphics/`). Override with `BUTTERFLY_FONTS`.
`render.py` uses Playwright's Chromium and exits non-zero if a font face fails to load.

## Type notes (DESIGN-TOKENS v16.3)

- Canvases: desktop 640 wide, phone 328 wide. A figure renders at 1:1 or larger, so 13px text stays 13px or more.
  The page swaps layouts at 672px, because below 768px the page margins are 16px a side.
- Inter 400 / 600 / 700 only. Sizes on the scale: 28, 16, 13, 12 (and the 20px "?").
- **12px is allowed only for Source Code Pro 500 Tag style.** In the figure that is the root labels, the stub labels
  and, on the phone layout, the zoom header. Verified in every built SVG: every 12px text is Source Code Pro 500, caps, 0.08em.
- Mono caps are applied in the SVG (`text.m`); the words in `butterfly.json` keep their original case.
- Colors are the Cool scale, Dark Olive `#5d7400` and Tier 3 `#b35100`. Acid only as the hover and selected tint on the page.
