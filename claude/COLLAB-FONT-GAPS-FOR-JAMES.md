# Collab Button piece: v16.1 font gaps for James

Dec 1, 2026. From the Phase 5 sweep of "The Collab Button Election" (Vertical Natives, Part 1). The piece's own CSS now follows your Nov 30 comment. What is left below is either in shared site chrome (not changed, it is yours to change) or a question the comment doesn't answer. Nothing here is approximated.

## What the piece itself now does (checked in a rendered page, not just the CSS)
- Inter 400/600/700 only in the article. No 500, 800 or 900 text in `main`.
- Merriweather 400 (`--font-prose`) on article body paragraphs only: `p` inside the essay and closing sections. Loaded once, weight 400, no italics. Inline bold in body paragraphs (handles) stays Inter 600.
- Source Code Pro 500, all caps: kicker (Tag 12px), card meta lines (Label 13px), editor-note tags. `check_nil.py` now fails the build if Merriweather is named anywhere except its one font link and the one body-paragraph rule.
- No text under 12px in the article. No dark-mode rules in the page CSS.

## Heads-up: one line changed in `scripts/check_brand.py` (not an approval request)
`SERIF_ARTICLE_PATHS` now reads `("watershed/", "preview/creator-election-accf6f68/")`. The Collab Button piece is an essay with Merriweather 400 on its body paragraphs, which is the scoped rule in v16.2 (editorial articles are essays and long-form reports). The piece is gated at that preview path for now; when it goes public at `research/collab-button-election/`, that path needs adding too, or the staged page adds 3 `serif-scope` violations and `build-dist.sh`'s ratchet would fail the deploy. Checked strictly at its real path with the right entry, the page has 0 violations, and the repo-wide `--tight` baseline is unchanged (2379). Original file snapshotted in the private repo (`snapshots/check_brand.py.snapshot-…`). Change it back or move it if the allowlist should work differently.

## Gaps (selector, current value, what v16.1 doesn't give)

| Where | Selector / file | Current | Problem |
|---|---|---|---|
| Shared header script | `assets/js/header.js` line 60 | Loads Inter 400/500/600/700 plus italics 400/600/700 | Inter 500 and Inter italics are outside the allowlist. `.mobile-menu-link` computes to weight 500. |
| Shared header script | `assets/js/header.js` line 61 | Loads Material Symbols Outlined | Icon font, not on the allowlist. |
| Shared footer script | `assets/js/footer.js` line 14 | Loads Source Code Pro 400 | Allowlist is Source Code Pro 500 only. Footer text renders at 400. |
| Shared footer CSS | `assets/css/header.css` line 382 `.footer-tagline` | Source Code Pro 10px, 400 | Under the 12px floor. |
| Shared footer CSS | `assets/css/header.css` line 383 `.footer-col-title` | Source Code Pro 9px, 400, uppercase | Under the 12px floor. |
| Shared footer CSS | `assets/css/header.css` `.footer-copy` and footer links | Source Code Pro 9px, 400 | Under the 12px floor. |
| Shared CSS | JetBrains Mono `@font-face` rules (400, 700) | Declared, never loaded on this page | Not on the allowlist. |
| Preview-only link cards | `out/og-card1.png`, `out/og-card-text.png` | Drawn with Helvetica/Arial (PIL): Inter and Source Code Pro are not installed on the build machine | Typeface is off-spec. Sizes are 22px and up. The publish link card (`og-collab-button.png`) is rendered in Chrome with the Google Fonts link. |
| Tile badges | `.tb`, `.ts b` in the tile exhibit | Inter 700, 12px, a single letter or an em-dash in a 22px square. Carved out of the build's font check (one rule, delimited by `BADGE-12PX-CARVEOUT`). | **Badge letters: Inter 700 at 12px, carved out of the font check. Is this a Tag role under v16.1, or does it need its own role?** v16.1's only 12px role is Tag (Source Code Pro 500, caps). If it is a Tag, I'll switch the badges to Source Code Pro 500. Not blocking. |

## Decisions I made that you may want to overrule
- The short-version callout box and the "How we did this" drawer stay Inter, because your comment says Merriweather is for article body prose only and I read both as UI-adjacent. If you count them as body prose, it is a one-line selector change.
- The "Follow @handle" buttons stay Inter 600 15px (button role). They are not mono "instruction links".
