# V163 Working Inventory (pass 1, Nov 30 2026)

For passes 2 and 3 of the v16.3 rollout. Read-only facts gathered from the repo at the end of pass 1. Counts for the new rules come from the real rules in `scripts/check_brand.py` (written to `scripts/brand-baseline.json`), which are text scanners with named approximations, so treat them as the build's count, not as truth about the page.

## 1. JetBrains Mono

**The import:** `assets/css/header.css:1`, `@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap');`. It reaches every page that links `header.css` (44 pages).

**Every file that names the family:**

| File | Line(s) | What |
|---|---|---|
| `index.html` | 35 (own `<link>`), 46 `font-family` declarations | The home page. 49 mentions in total, so the brief's "31" is wrong. It loads the font itself, so it does not depend on the `header.css` import. |
| `assets/css/header.css` | 1 (import), 243 | `.nav-soon-badge` (8px). No page or script emits `.nav-soon-badge`, so this rule is dead today. |
| `partners/index.html` | 44 | `.partners-eyebrow` (9px). No font link of its own: it **depends on the `header.css` import**. |
| `assets/js/header.js`, `assets/js/footer.js` | 63; 9 | Comments only. |

**If the import were removed today:** exactly one page changes appearance, `partners/index.html`: its `.partners-eyebrow` text (9px, uppercase, 0.16em) would render in the browser's default monospace. The home page keeps JetBrains through its own link until Step 8 removes it. Nothing else changes (`.nav-soon-badge` is unused). Removing the import in the same change as the home page's own link and a Label/Tag conversion of `.partners-eyebrow` (Step 8.3 and the Step 4 cleanup) leaves nothing requesting JetBrains.

## 2. `--space-3xl`

Defined at `assets/css/variables.css:235` (`64px`; the v16.3 tokens say `96px`). Uses outside `variables.css`: **one.**

| File | Selector | Declaration | Fixed-height or tight context? |
|---|---|---|---|
| `preview/draft-wm-hiq9khln/index.html:95` | `main` | `padding: var(--space-xl) 16px var(--space-3xl)` | No. Bottom padding of the page column: 32px more empty space below the last paragraph. The Farhi draft. |

No other CSS, HTML or JS file references it (checked `*.css`, `*.html`, `*.js`, excluding `dist/`, `_deprecated/`, archives and N&N).

## 3. The 768px heading block

`assets/css/variables.css:324-332` (`@media (max-width: 768px)`: Display 40, H1 30, H2 24, H3 18). It exists as the brief describes. Pages that use the stepped tokens, and what changes **below 768px** when it goes (they return to the full-size tokens: Display 48, H1 36, H2 28, H3 20):

| Page | Uses | What changes on phones |
|---|---|---|
| `preview/draft-wm-hiq9khln/index.html` (the Farhi draft) | Display (h1, `.beat-num`), H2 (`h2`, `.rs-lag`), H3 (`h3`, `.dek`, `.beat-cap`) | The title and the big beat number grow 40 to 48px; section headings 24 to 28px; H3 and the dek 18 to 20px. Longest-line wrapping changes; the page grows taller. |
| `for-brands.html` | H2 (`.claim`, `.rel-close p`, `.lens-frame`), H3 (`.lens-label`, card `h3`s, `.ladder h3`) | Claim and lens headline 24 to 28px; card headings 18 to 20px. |
| `research.html` and `preview/research/index.html` (via `assets/css/research-hub.css`) | H1 (`.rh-feat-t`, `.rh-h1`), H2 (`.rh-h2`), H3 (`.rh-card-t`, `.rh-talked .rh-h2`) | Featured title 30 to 36px; section heads 24 to 28px; card titles 18 to 20px. |
| `preview/smartnews-d029dc36/index.html` | Display (`.hero h1`, `.stat .n`), H2, H3 | Hero headline and stat numerals 40 to 48px; H2 24 to 28px; H3 18 to 20px. |
| `preview/health-landscape-9ecdeeab/index.html` | H1, H3 | H1 30 to 36px; `h2` (set to H3) 18 to 20px. |

`pulse.html` and `index.html` do not use the heading tokens (literal sizes), so deleting the block does not change them.

## 4. Preview and draft pages served from this repo

`robots.txt` has `Disallow: /preview/`. `_headers` sets only `X-Robots-Tag`, `Referrer-Policy` and frame/cache headers. There is **no** password, Cloudflare Access rule, `wrangler` config or Access config in the repo for any of these. Whether Cloudflare Access sits in front of any of them is not visible from the repo.

| Path | Gate visible in repo | New-rule counts in the baseline (plus older rules) |
|---|---|---|
| `preview/draft-wm-hiq9khln/index.html` **(the Farhi piece, a response to Paul Farhi's Nov. 12 Poynter column)** | `noindex, nofollow` meta; `_headers` lines 41 to 48 (noindex, no-referrer). "Gated" in the comment means unlisted, not password-protected. | font-load 2, font-scale 9, container 2, radius 1, shared-chrome 2. Uses `--space-3xl` and the 768px tokens (see 2 and 3). |
| `preview/creator-election-accf6f68/` (`index.html`, `design-v1/`, `design-v2/`) | `noindex, nofollow` meta | font-scale 3, shared-chrome 2 each |
| `preview/health-landscape-9ecdeeab/index.html` | `noindex`, `_headers` "health landscape preview" block (noindex, no-referrer) | font-load 2, radius 5, shared-chrome 2 |
| `preview/smartnews-d029dc36/index.html` | `noindex, nofollow` meta | acid-on-light 4, font-load 1, font-scale 16, radius 2 (plus font-weight 2, lime-text 1, serif-scope 2) |
| `preview/research/index.html` | `noindex, nofollow` meta | none |
| `atlas-portal/index.html` | `noindex` meta | font-load 1, font-scale 11, container 2, radius 12, shared-chrome 4, weight-by-family 1 (plus older rules) |
| `atlas-portal/google-form-template.html` | `noindex` meta; **not gated.** Exempt in `check_brand.py` (`EXCLUDED`), conditional in v16.3 | Not scanned. The preflight scan estimated font-scale 9, weight-by-family 2, radius 8 if the exemption goes. |
| `preview/nodes-and-networks-*`, `preview/nn-launch-kit*`, `assets/nn5/`, `nn/` | N&N exception (co-branded, by path) | exempt |

## 5. `shared-chrome` failures: 36 public pages

Public pages here are the ones `build-dist.sh` copies as pages. Reasons, by the `header.js` / `footer.js` script tags present:

**Neither script (11):** `atlas_pulse_intelligence.html`, `atlas_wire_intelligence.html`, `atlas_wire_review.html`, `lab/health-field-finder/funder.html`, `lab/health-field-finder/review.html`, `partners/_reviewjames.html`, `preview/creator-election-accf6f68/index.html`, `.../design-v1/index.html`, `.../design-v2/index.html`, `preview/draft-wm-hiq9khln/index.html`, `preview/health-landscape-9ecdeeab/index.html`.

**No header: none.** No page loads a footer without a header.

**Header only, footer missing (25):** `atlas-portal/index.html`, `atlas-signal-brief.html`, `beat-climate.html`, `beat-finance.html`, `beat-tech.html`, `chicago-analysis.html`, `chicago-survey.html`, `co-ops.html`, `mobile.html`, `wire.html`, `partners/index.html`, `partners/_shell.html`, and 13 partner pages (`ahp`, `cillizza`, `emily-atkin`, `icfj`, `iij`, `jessica-stahl`, `joon-lee`, `karen-attiah`, `knowledge-creators`, `natgeo`, `news-creator-corps`, `noah-smith`, `rahim-jessani`). The checked ones (`partners/ahp.html`) build their own `.atlas-footer`, so the fix is to replace it, not just add a script.

The rule also counts chrome selectors (`.top-nav`, `.mobile-menu`, `.atlas-strip`, `.site-footer`) outside `header.css` and any `data-header-theme`: 73 of the 120 baseline hits (the other 47 are the missing script tags), biggest in `assets/css/main.css` (21), `beat-*.html` (13 each), `header.js` (4, all `data-header-theme`), `components.css` (2).

## 6. The seven files: older violations (v16.2 rules) and new-rule counts

Older-rule counts are unchanged by pass 1 (the baseline diff for the older rules is empty). `pill-radius` is gone; its 14 hits live inside `radius`.

| File | Older rules (v16.2) | Older total | New rules (v16.3), measured |
|---|---|---|---|
| `index.html` | color 118, color-func 42, font-family 47, font-literal 52, font-size 45 | **304** | font-scale 64, radius 23, container 17, acid-on-light 6, font-load 1 |
| `assets/css/header.css` | color 5, font-family 4, font-literal 4, font-size 5 | **18** | font-scale 11, weight-by-family 6, shared-chrome 6, acid-on-light 2, radius 2, font-load 1 |
| `assets/css/variables.css` | color 3 | **3** | var-drift 8, font-load 3, font-scale 1 |
| `pulse.html` | none | **0** | font-scale 14, surface-class 8, acid-on-light 5, weight-by-family 5, container 4, radius 3 |
| `assets/js/header.js` | none | 0 | shared-chrome 4 |
| `assets/js/footer.js` | none | 0 | font-load 1 |
| `assets/css/components.css` | none | 0 | shared-chrome 2, acid-on-light 1 |

**Correction to the preflight and pass-1 briefs:** `index.html` carries **304** older violations, not 262 (118 + 42 + 47 + 52 + 45). `header.css` is 18 as stated.

Items that make "zero" hard in pass 3, beyond the brief's steps: `variables.css` has three local-only fallback `@font-face` rules (font-load); `header.css` has 15px `.nav-link`, `.nav-search` and `.nav-search-btn`, an 8px `.nav-soon-badge`, 14px `.nav-search` and `.atlas-strip`, and a 26px icon rule; `components.css` has two chrome selectors and one Acid stroke.
